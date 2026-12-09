#!/usr/bin/env python3
"""Measure the Combined/Result VuFind endpoint with real browser-generated vectors."""
import argparse
from collections import Counter
from contextlib import ExitStack
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
from zoneinfo import ZoneInfo
import os

ROOT = Path(__file__).resolve().parent
TZ = ZoneInfo("America/Fortaleza")
TARGETS = {"9.11": 8984, "10.1": 8983}
MODES = {"semantic": "SemanticSearch", "hybrid": "HybridSearch"}
PARSERS = ("knn", "vectorSimilarity")
BLOCKS = [(mode, letter + str(i * 2 + n), parser, n)
          for mode, letter in zip(MODES, "AB") for i, parser in enumerate(PARSERS)
          for n in (1, 2)]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())


def stamp():
    return datetime.now(TZ).isoformat(timespec="milliseconds")


def fetch(url, body=None, timeout=30):
    headers = {"X-VuFind-Disable-Whoops": "1", "User-Agent": "vufind-http-benchmark/1"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request(url, data=body, headers=headers)
    response, data, kind, error = None, b"", None, None
    start = time.perf_counter_ns()
    try:
        with HTTP.open(request, timeout=timeout) as r:
            response, kind = r.status, r.headers.get("X-VuFind-Vector")
            data = r.read()
    except HTTPError as exc:
        response, error = exc.code, f"HTTP {exc.code}"
        with exc:
            data = exc.read()
    except (URLError, OSError) as exc:
        cause = getattr(exc, "reason", exc)
        error = "timeout" if isinstance(cause, TimeoutError) else str(cause)
    return response, kind, data, (time.perf_counter_ns() - start) / 1e6, error


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def set_value(path, section, key, value):
    content = path.read_text()
    region = re.search(r"(?m)^\[" + re.escape(section) + r"\][^\n]*\n([\s\S]*?)(?=^\[|\Z)", content)
    if not region:
        raise RuntimeError(f"Seção ausente: {section}")
    b, e = region.span(1)
    changed, count = re.subn(r"(?m)^\s*" + re.escape(key) + r"\s*=[^\n]*$", f"{key} = {value}", content[b:e])
    if count != 1:
        raise RuntimeError(f"Valor não encontrado de forma inequívoca: {section}.{key}")
    path.write_text(content[:b] + changed + content[e:])


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def start_profile(stack, root, scratch, version, parser):
    profile = scratch / f"{version}-{parser}"
    local = profile / "local"
    etc = local / "config"
    shutil.copytree(root / "local/config", etc, symlinks=False)
    for relative in ("languages", "templates"):
        source = root / "local" / relative
        if source.exists():
            (local / relative).symlink_to(source, target_is_directory=True)
    log = profile / "vufind.log"
    set_value(etc/"vufind/config.ini","Index","url",f"http://127.0.0.1:{TARGETS[version]}/solr")
    set_value(etc/"vufind/config.ini","Logging","file",f"{log}:alert,error,notice,debug")
    set_value(etc/"vufind/embedding.ini","Embedding","query_parser",f'"{parser}"')
    port = free_port()
    url = f"http://127.0.0.1:{port}"
    env = dict(os.environ, VUFIND_LOCAL_DIR=str(local), VUFIND_CACHE_DIR=str(profile/"cache"),
               VUFIND_ENV="development", BENCH_VUFIND_ROOT=str(root), PGGSSENCMODE="disable")
    php_log = stack.enter_context((profile/"php-server.log").open("w+"))
    process = subprocess.Popen(["php", "-S", f"127.0.0.1:{port}", "-t", str(root/"public"), str(ROOT/"router.php")],
                               cwd=root, env=env, stdout=php_log, stderr=php_log)
    def stop():
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
    stack.callback(stop)
    for _ in range(25):
        if fetch(url+"/__benchmark_ready",timeout=1)[0]==200:
            return url,log
        if process.poll() is not None:
            break
        time.sleep(.1)
    raise RuntimeError(f"VuFind de teste não iniciou para {version}/{parser}.")


def metadata():
    configs={}
    for key,port in TARGETS.items():
        base=f"http://127.0.0.1:{port}/solr/"
        def read(path):
            status,_,raw,_,error=fetch(base+path)
            if status!=200:
                raise RuntimeError(f"Solr {key}: falha de verificação ({error})")
            return json.loads(raw)
        s=read("admin/info/system?wt=json")
        version=s["lucene"]["solr-spec-version"]
        if not version.startswith(key+"."):
            raise RuntimeError(f"Porta incorreta: {version}")
        docs=read("biblio/admin/luke?numTerms=0&wt=json")["index"]
        vector=read("biblio/schema/fieldtypes/knn_vector?wt=json")["fieldType"]
        core=read("admin/cores?action=STATUS&core=biblio&indexInfo=false&wt=json")["status"]["biblio"]
        configs[key]={"solr":version,"heap":s.get("jvm",{}).get("memory",{}).get("max"),
                      "segment_count":docs.get("segmentCount"),"documents":docs.get("numDocs"),
                      "deleted_docs":docs.get("deletedDocs"),"segments_file":docs.get("segmentsFile"),
                      "core_started_at":core.get("startTime"),"vector_type":vector,"url":base}
    return configs


def log_tail(path, offset):
    for i in range(5):
        if path.exists() and path.stat().st_size > offset:
            with path.open("rb") as f:
                f.seek(offset)
                return f.read().decode("utf-8",errors="replace")
        if i!=4:
            time.sleep(.02)
    return ""


def measured(url, log, mode, q, identity):
    data=dict(identity,query=q["normalized"],vector=q["vector"],task="retrieval-query",precision="q8")
    body=json.dumps(data,ensure_ascii=False,separators=(",",":")).encode()
    endpoint="/Combined/Result?"+urlencode({"id":MODES[mode],"lookfor":q["text"],"type":"AllFields"})
    offset=log.stat().st_size if log.exists() else 0
    started=stamp()
    status, kind, response, elapsed, err=fetch(url+endpoint,body)
    log_text=log_tail(log,offset)
    qtimes=[int(x) for x in re.findall(r'Deserialized SOLR response\s+\{"qtime":(\d+)\}',log_text)]
    backend=[float(x)*1000 for x in re.findall(r'Solr (?:combined )?search time: ([\d.]+) seconds',log_text)]
    # The Combined result template exposes the hit count for its jump link.
    text=response.decode("utf-8",errors="replace")
    hits=re.search(r"\blet count = (\d+);",text)
    if not err and (status!=200 or kind!="results"):
        err="Resposta sem marcador de resultados do VuFind"
    if err and status:
        try:
            message=json.loads(text).get("error")
            if isinstance(message,str):
                err=err+" "+message
        except ValueError:
            pass
    return {"started_at":started,"request":endpoint,"body_sha256":hashlib.sha256(body).hexdigest(),
        "http_status":status,"result_marker":kind,"http_ms":round(elapsed,3),"response_bytes":len(response),
        "total_hits":int(hits[1]) if hits else None,"qtime_main_ms":qtimes[0] if qtimes else None,
        "qtime_aux_ms":qtimes[1:],"qtime_all_ms":sum(qtimes) if qtimes else None,
        "solr_primary_http_logged_ms":round(backend[0],3) if backend else None,
        "success":not err,"error":err}


def main(args):
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    if (out/"results.json").exists() or (out/"progress.jsonl").exists():
        raise SystemExit("Escolha outro diretório de saída.")
    raw=json.loads((ROOT/"embeddings.json").read_text())
    identity=raw["options"]
    queries=raw["queries"]
    expected=json.loads((ROOT/"queries.json").read_text())
    if [(q["id"],q["text"]) for q in queries] != [(q["id"],q["text"]) for q in expected]:
        raise RuntimeError("O lote do navegador não corresponde às 15 consultas da matriz.")
    initial=metadata()
    print("Ambientes:",[(v,x["heap"],x["core_started_at"],x["documents"]) for v,x in initial.items()],flush=True)
    if args.smoke:
        probe_path=ROOT/"embedding-probe.json"
        if probe_path.exists():
            probe=json.loads(probe_path.read_text())["queries"][0]
        else:
            probe={"text":"sonda técnica de paginação","normalized":"sonda técnica de paginação","vector":[1]+[0]*511}
    run=[]
    with tempfile.TemporaryDirectory(prefix="vufind-search-benchmark-") as temp, ExitStack() as stack:
        profiles={(v,p):start_profile(stack,args.vufind.resolve(),Path(temp),v,p) for v in TARGETS for p in PARSERS}
        print("Quatro perfis HTTP isolados prontos.",flush=True)
        if args.smoke:
            for (v,p),(endpoint,log) in profiles.items():
                for mode in MODES:
                    result=measured(endpoint,log,mode,probe,identity)
                    print(v,p,mode,result["http_status"],result["result_marker"],result["qtime_main_ms"],result["error"],flush=True)
            return
        with (out/"progress.jsonl").open("x",encoding="utf-8") as journal:
            for mode,block,parser,round_id in BLOCKS:
                counts=Counter()
                for i,q in enumerate(queries):
                    versions=list(TARGETS)[::1 if i%2==0 else -1]
                    for version in versions:
                        result=measured(*profiles[version,parser],mode,q,identity)
                        result.update(query_id=q["id"],query=q["text"],language=q["language"],block=block,mode=mode,
                                      parser=parser,round=round_id,version=version,
                                      embedding_generation_ms=round(q["generation_ms"],3),
                                      embedding_inference_ms=round(q["inference_ms"],3),
                                      embedding_model_load_ms=round(q["model_load_ms"],3),
                                      embedding_reused=True,sequence=len(run)+1)
                        run.append(result)
                        journal.write(json.dumps(result,ensure_ascii=False)+"\n")
                        journal.flush()
                        counts["ok" if result["success"] else "fail"]+=1
                print(block,dict(counts),flush=True)
    final=metadata()
    write(out/"results.json",{"environment_before":initial,"environment_after":final,
                              "app_server":"PHP built-in with live VuFind front-controller and isolated profiles",
                              "browser":raw["browser"],"runs":run})
    with (out/"results.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(run[0]))
        writer.writeheader()
        writer.writerows(run)
    (out/"progress.jsonl").unlink()


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT)
    p.add_argument("--vufind",type=Path,default=ROOT.parents[1]/"vufind")
    p.add_argument("--smoke",action="store_true")
    main(p.parse_args())
