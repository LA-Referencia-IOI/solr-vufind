#!/usr/bin/env python3
"""Capture VuFind requests offline, then benchmark local Solr instances."""
import argparse
import csv
from datetime import datetime
import gzip
import hashlib
import json
import math
from pathlib import Path
import platform
import re
import subprocess
import time
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
BASES = {"9.11": "http://127.0.0.1:8984/solr", "10.1": "http://127.0.0.1:8983/solr"}
MODES = {"semantic": "SemanticSearch", "hybrid": "HybridSearch"}
PARSERS = ("knn", "vectorSimilarity")
BLOCKS = [(mode, letter+str(2*i+n), parser, n)
          for mode,letter in zip(MODES,"AB") for i,parser in enumerate(PARSERS) for n in (1,2)]
MODEL = "google/embeddinggemma-2"
PREFIX = "task: search result | query: "
CORE = "biblio"
TZ = ZoneInfo("America/Fortaleza")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())


def stamp():
    return datetime.now(TZ).isoformat(timespec="milliseconds")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def http(url, method="GET", body=None, content_type=None, timeout=30, accept="application/json"):
    headers = {"Accept": accept, "User-Agent": "vufind-solr-benchmark/2"}
    if content_type:
        headers["Content-Type"] = content_type
    req = Request(url, data=body, method=method, headers=headers)
    status, raw, error = None, b"", None
    started = stamp()
    start = time.perf_counter_ns()
    try:
        with HTTP.open(req, timeout=timeout) as res:
            status = res.status
            raw = res.read()
    except HTTPError as exc:
        status, error = exc.code, f"HTTP {exc.code}"
        with exc:
            try:
                raw = exc.read()
            except OSError:
                pass
    except (URLError, OSError) as exc:
        cause = getattr(exc, "reason", exc)
        error = "timeout" if isinstance(cause, TimeoutError) else str(cause)
    elapsed = (time.perf_counter_ns()-start)/1e6
    message = None
    try:
        data = json.loads(raw) if raw else {}
    except ValueError:
        data = {}
        if accept == "application/json" and not error:
            error = "Resposta sem JSON válido"
    if isinstance(data, dict) and data.get("error"):
        detail = data["error"]
        message = str(detail.get("msg", detail) if isinstance(detail,dict) else detail)[:500]
        error = message
    return data, raw, {"http_status":status, "http_ms":round(elapsed,3), "response_bytes":len(raw),
                       "started_at":started, "error":error, "timeout":error=="timeout"}


def admin(base, path):
    data, _, meta = http(base+path)
    return {"unavailable":meta["error"]} if meta["error"] else data


def sanitize(value):
    if isinstance(value, dict):
        return {k:sanitize(v) for k,v in value.items()
                if not re.search(r"password|secret|credential|token|authorization|private.?key",k,re.I)}
    if isinstance(value, list):
        return [sanitize(v) for v in value]
    if isinstance(value, str):
        return re.sub(r"(https?://)[^ /@]+:[^ /@]+@", r"\1[redacted]@", value)
    return value


def docker_info():
    fmt = '{{json .Name}} {{json .Config.Image}} {{json .HostConfig.Memory}} {{json .HostConfig.MemorySwap}} {{json .HostConfig.NanoCpus}} {{json .HostConfig.CpusetCpus}} {{json .State.StartedAt}}'
    fields = ("container","image","memory_limit_bytes","memory_swap_bytes","nano_cpus","cpuset","started_at")
    info = {}
    for version,name in (("9.11","vufind-solr-9-11"),("10.1","vufind-solr-10-1")):
        try:
            s=subprocess.check_output(["docker","inspect","--format",fmt,name],text=True,stderr=subprocess.DEVNULL,timeout=8)
            decoder=json.JSONDecoder()
            values=[]
            for _ in fields:
                value,end=decoder.raw_decode(s.lstrip())
                s=s.lstrip()[end:]
                values.append(value)
            info[version]=dict(zip(fields,values))
        except (OSError,subprocess.SubprocessError,ValueError):
            info[version]={"unavailable":"Docker inspect indisponível"}
    return info


def environment(out, versions):
    docker=docker_info()
    for v in versions:
        base=BASES[v]
        core=f"/{CORE}"
        s=admin(base,"/admin/info/system?wt=json")
        assert s.get("lucene",{}).get("solr-spec-version","").startswith(v+".") , (v,s)
        j=s.get("jvm",{})
        jmx=j.get("jmx",{})
        config=admin(base,core+"/config?wt=json").get("config",{})
        status=admin(base,"/admin/cores?action=STATUS&core=biblio&indexInfo=true&wt=json").get("status",{}).get(CORE,{})
        coverage=admin(base,core+"/select?"+urlencode({"q":"vector:[* TO *]","rows":0,"wt":"json","logParamsList":""}))
        field=admin(base,core+"/schema/fields/vector?wt=json")
        fieldtype=admin(base,core+"/schema/fieldtypes/knn_vector?wt=json")
        assert field.get("field",{}).get("type")=="knn_vector"
        assert str(fieldtype.get("fieldType",{}).get("vectorDimension"))=="512"
        assert fieldtype["fieldType"]["similarityFunction"]=="dot_product"
        response,status_raw,ft=http(base+core+"/admin/file?file=schema.xml",accept="application/xml")
        xml_type=re.search(rb'<fieldType\s+name="knn_vector"[^>]*/>',status_raw,re.S)
        if xml_type:
            attrs=xml_type[0].decode()
            effective=fieldtype["fieldType"]["class"]
            assert re.search(r'\bclass="([^"]+)"',attrs)[1]==effective, "Schema ativo difere do arquivo em disco"
        arr={k:s.get(k) for k in ("lucene","mode","system")}
        arr["docker"]=docker[v]
        arr["core_status"]=status
        arr["vector_coverage"]=coverage.get("response",{}).get("numFound")
        arr["schema_type_on_disk"]=xml_type[0].decode() if xml_type else None
        folder=out/"config"/f"solr-{v}"
        write(folder/"environment.json",sanitize(arr))
        write(folder/"jvm.json",sanitize({**j, "jmx":{**jmx,"commandLineArgs":[x for x in jmx.get("commandLineArgs",[]) if x.startswith(("-Xm","-XX:","--add-modules"))]}}))
        write(folder/"schema.json",{"field":field.get("field"),"fieldType":fieldtype.get("fieldType"),
                                  "similarity":admin(base,core+"/schema/similarity?wt=json")})
        write(folder/"solrconfig.json",sanitize({k:config.get(k) for k in (
            "query","indexConfig","requestHandler","searchComponent","queryParser","updateHandler","luceneMatchVersion")}))
        print(v, "heap", j.get("memory",{}).get("max"), "início do core", status.get("startTime"),
              "docs",status.get("index",{}).get("numDocs"),"com vetor",arr["vector_coverage"], flush=True)


def snapshot(out, versions, label):
    for v in versions:
        base=BASES[v]
        dir=out/"config"/f"solr-{v}"
        core="/biblio"
        segments=admin(base,core+"/admin/segments?wt=json")
        index=admin(base,core+"/admin/luke?numTerms=0&wt=json").get("index",{})
        write(dir/"segments"/f"{label}.json",sanitize({"timestamp":stamp(),"index":index,"segments":segments}))
        if v=="9.11":
            m=admin(base,"/admin/metrics?group=core,jvm&wt=json")
            registries={}
            for registry,metrics in m.get("metrics",{}).items():
                if registry=="solr.jvm":
                    registries[registry]={k:x for k,x in metrics.items()
                                           if k.startswith(("gc.","memory.","buffers.","os.")) and isinstance(x,(int,float,dict))}
                elif registry.endswith(".biblio"):
                    registries[registry]={k:x for k,x in metrics.items() if k.startswith(("CACHE.","INDEX.","TLOG."))}
            write(dir/"metrics"/f"{label}.json",sanitize({"timestamp":stamp(),"metrics":registries,
                                                         "unavailable":m.get("unavailable")}))
        else:
            _, raw, result=http(base+"/admin/metrics?wt=prometheus",accept="text/plain")
            filtered=[x for x in raw.decode(errors="replace").splitlines()
                      if re.search("cache|memory|buffer|gc_|merge|index",x,re.I)
                      and not re.search("password|credential|secret|token",x,re.I)]
            write(dir/"metrics"/f"{label}.json",{"timestamp":stamp(),"format":"prometheus","lines":filtered,
                                               "unavailable":result["error"]})


def embeddings(out, queries, url):
    target=out/"embeddings.json"
    inputs=[PREFIX+unicodedata.normalize("NFC",q["text"].strip().lower()) for q in queries]
    if target.exists():
        saved=json.loads(target.read_text())
        rows=saved["queries"]
        assert saved["model"]==MODEL and saved["dimensions"]==512
        assert [(q["id"],q["text"],q["input"]) for q in rows]==[(q["id"],q["text"],i) for q,i in zip(queries,inputs)]
    else:
        data,_,meta=http(url,"POST",json.dumps({"model":MODEL,"input":inputs,"dimensions":512}).encode(),
                         "application/json",180)
        if meta["error"]:
            raise RuntimeError(meta["error"])
        assert data["model"]==MODEL
        items=sorted(data["data"],key=lambda d:d["index"])
        assert [r["index"] for r in items]==list(range(len(inputs)))
        rows=[]
        for q,i,record in zip(queries,inputs,items,strict=True):
            vec=record["embedding"]
            original=math.hypot(*vec)
            assert len(vec)==512 and math.isfinite(original) and original>0
            rows.append({**q,"input":i,"vector":[x/original for x in vec],"api_l2_norm":original})
        write(target,{"model":MODEL,"dimensions":512,"generated_at":stamp(),"queries":rows})
    assert all(len(q["vector"])==512 and abs(math.hypot(*q["vector"])-1)<1e-8 for q in rows)
    return rows


def checked_capture(rows, root):
    templates={}
    for parser in PARSERS:
        code=subprocess.run(["php",str(ROOT/"capture.php"),str(root),parser],input=json.dumps(rows),
                            capture_output=True,text=True)
        if code.returncode:
            raise RuntimeError(code.stderr)
        templates[parser]=json.loads(code.stdout)
        for q in rows:
            for mode,name in MODES.items():
                calls=templates[parser][q["id"]][name]
                first,*rest=calls
                handler="/solr/biblio/"+("select" if mode=="semantic" else "combined")
                assert urlsplit(first["path"]).path==handler and first["method"]=="POST"
                assert all(urlsplit(r["path"]).path=="/solr/biblio/select" for r in rest)
                if mode=="semantic":
                    p=parse_qs(first["body"])
                    assert p["rows"]==["10"] and p["start"]==["0"]
                    header,vector=p["q"][0].split("}",1)
                    assert header.split()[0]=="{!"+parser
                    opts=dict(x.split("=",1) for x in header.split()[1:])
                    qp=p
                else:
                    query=json.loads(first["body"])
                    assert (query["limit"],query["offset"])==(10,0)
                    assert query["params"]["combiner.algorithm"]=="rrf" and int(query["params"]["combiner.rrf.k"])==60
                    opts=query["queries"]["vector"][parser].copy()
                    vector=opts.pop("query")
                    qp=parse_qs(urlsplit(first["path"]).query)
                assert qp["sort"]==["score desc,id asc"] and qp["hl"]==["false"]
                assert opts["f"]=="vector"
                if parser=="knn":
                    assert int(opts["topK"])==50 and str(opts["earlyTermination"]).lower()=="true"
                    assert float(opts["efSearchScaleFactor"])==1.0
                else:
                    assert float(opts["minReturn"])==.89 and float(opts["minTraverse"])==.88
                assert all(abs(a-b)<1e-12 for a,b in zip(json.loads(vector),q["vector"],strict=True))
    return templates


def sha(wire):
    return hashlib.sha256(json.dumps(wire,sort_keys=True).encode()).hexdigest()


def execute(q, mode, version, parser, block, round_id, seq, wires, timeout, full_version):
    calls,raw_calls=[],[]
    for wire in wires:
        u=urlsplit(wire["path"])
        url=BASES[version].removesuffix("/solr")+wire["path"]
        body=wire["body"].encode() if wire["method"]=="POST" else None
        data,raw,m=http(url,wire["method"],body,wire["content_type"],timeout)
        head,docs=data.get("responseHeader",{}),data.get("response",{})
        partial=head.get("partialResults",False)
        if not m["error"] and (partial not in (False,None) or data.get("partialResults")):
            m["error"]="Resposta parcial"
        if not m["error"] and (head.get("status")!=0 or not isinstance(head.get("QTime"),int)):
            m["error"]="Status Solr ou QTime ausente/inválido"
        m.update(qtime_ms=head.get("QTime"),handler=u.path, request_sha256=sha(wire),partial_results=partial,
                 num_found=docs.get("numFound"),num_found_exact=docs.get("numFoundExact"),
                 returned=len(docs["docs"]) if "docs" in docs else None,
                 documents=[{k:d[k] for k in ("id","score") if k in d} for d in docs.get("docs",[])])
        calls.append(m)
        raw_calls.append({"request_sha256":m["request_sha256"],"response":raw.decode("utf-8",errors="replace"),
                          "http_status":m["http_status"],"error":m["error"]})
        if m["error"]:
            break
    primary=calls[0]
    errors=[c["error"] for c in calls if c["error"]]
    success=not errors and len(calls)==len(wires)
    row={"executionId":f"{block}-{version}-{q['id']}","sequence":seq,"queryId":q["id"],"text":q["text"],
         "language":q["language"],"version":version,"solrVersion":full_version,"core":CORE,"mode":mode,
         "parser":parser,"block":block,"round":round_id,"topK":50 if parser=="knn" else None,
         "minReturn":.89 if parser!="knn" else None,"minTraverse":.88 if parser!="knn" else None,
         "rows":10,"start":0,"started_at":primary["started_at"],"qtime_ms":primary["qtime_ms"],
         "qtime_all_ms":sum(c["qtime_ms"] for c in calls) if success else None,
         "primary_http_ms":primary["http_ms"],"http_ms":round(sum(c["http_ms"] for c in calls),3),
         "num_found":primary["num_found"],"num_found_exact":primary["num_found_exact"],
         "returned":primary["returned"],"response_bytes":sum(c["response_bytes"] for c in calls),
         "http_status":primary["http_status"],"partial_results":any(c["partial_results"] not in (False,None) for c in calls),
         "success":success,"timeout":any(c["timeout"] for c in calls),"error":"; ".join(errors) or None,
         "request_sha256s":[sha(r) for r in wires],"num_found_subqueries":None,
         "returned_ids":[d.get("id") for d in primary["documents"]],"calls":calls}
    return row,raw_calls


def verify_corpus(out,versions):
    checks={}
    for version in versions:
        cursor,count="*",0
        digest=hashlib.sha256()
        while True:
            p=urlencode({"q":"*:*","fl":"id","rows":5000,"sort":"id asc","cursorMark":cursor,"wt":"json","logParamsList":""})
            page=admin(BASES[version],"/biblio/select?"+p)
            if "unavailable" in page:
                checks[version]=page
                break
            for doc in page["response"]["docs"]:
                digest.update(json.dumps(doc["id"],ensure_ascii=False).encode()+b"\n")
                count+=1
            token=page["nextCursorMark"]
            if token==cursor:
                checks[version]={"count":count,"ordered_ids_sha256":digest.hexdigest()}
                break
            cursor=token
    write(out/"config"/"corpus.json",checks)


def main(args):
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    if (out/"config"/"benchmark-config.json").exists():
        raise SystemExit("Escolha outro --output: já contém uma execução.")
    versions=[v for v in BASES if args.version in (None,v)]
    blocks=[b for b in BLOCKS if args.mode in (None,b[0]) and args.parser in (None,b[2]) and args.block in (None,b[1])]
    if not blocks:
        raise SystemExit("Nenhum bloco corresponde aos filtros.")
    queries=json.loads((ROOT/"queries.json").read_text())
    assert len(queries)==15 and len({q["id"] for q in queries})==15
    environment(out,versions)
    rows=embeddings(out,queries,args.embeddings_url)
    templates=checked_capture(rows,args.vufind.resolve())
    if out!=ROOT:
        write(out/"queries.json",queries)
    versions_full={v:json.loads((out/"config"/f"solr-{v}"/"environment.json").read_text())["lucene"]["solr-spec-version"] for v in versions}
    write(out/"config"/"benchmark-config.json",{"generated_at":stamp(),"runner":platform.platform(),"endpoints":{v:BASES[v] for v in versions},
        "vufind":str(args.vufind.resolve()),"blocks":blocks,"timeout_seconds":args.timeout,"model":MODEL,"dimension":512,
        "knn":{"topK":50,"earlyTermination":True,"efSearchScaleFactor":1.0},
        "vectorSimilarity":{"minReturn":.89,"minTraverse":.88},"rrf_k":60,"rows":10,"start":0,
        "order":"Blocos do prompt; Solr 9.11 inicia consultas em posições pares a partir de zero, 10.1 as demais; repetição idêntica.",
        "warmup":"Sem consultas oficiais de aquecimento; servidores reiniciados pelo operador antes da execução original."})
    for p in PARSERS:
        for mode,name in MODES.items():
            write(out/"requests"/mode/p/"templates.json",{q["id"]:templates[p][q["id"]][name] for q in rows})
    print("Vetores e requisições validados. Iniciando medições.",flush=True)
    seq=0
    all_rows=[]
    for mode,block,parser,round_id in blocks:
        snapshot(out,versions,block+"-before")
        measured,raw_rows=[],[]
        started=stamp()
        for i,q in enumerate(rows):
            order=versions if i%2==0 else versions[::-1]
            for version in order:
                seq+=1
                row,raw=execute(q,mode,version,parser,block,round_id,seq,templates[parser][q["id"]][MODES[mode]],
                                args.timeout,versions_full[version])
                measured.append(row)
                raw_rows.append({"executionId":row["executionId"],"calls":raw})
        ended=stamp()
        snapshot(out,versions,block+"-after")
        dest=out/"results"/mode/"raw"
        dest.mkdir(parents=True,exist_ok=True)
        with gzip.open(dest/f"{block}.jsonl.gz","wt",encoding="utf-8") as fp:
            for entry in raw_rows:
                fp.write(json.dumps(entry,ensure_ascii=False)+"\n")
        write(out/"results"/mode/"blocks"/f"{block}.json",{"started_at":started,"ended_at":ended,"rows":measured})
        all_rows.extend(measured)
        print(block,"ok",sum(r["success"] for r in measured),"/",len(measured),flush=True)
    for mode in MODES:
        runs=[r for r in all_rows if r["mode"]==mode]
        if not runs:
            continue
        base=out/"results"/mode
        write(base/"results.json",runs)
        fields=[k for k in runs[0] if k not in ("calls","returned_ids","request_sha256s")]
        with (base/"results.csv").open("w",newline="",encoding="utf-8") as f:
            writer=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
            writer.writeheader()
            writer.writerows(runs)
    if not args.skip_corpus:
        verify_corpus(out,versions)
    print(f"{len(all_rows)} buscas, {sum(len(r['calls']) for r in all_rows)} chamadas.",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT)
    parser.add_argument("--vufind",type=Path,default=ROOT.parents[2]/"vufind")
    parser.add_argument("--embeddings-url",default="http://127.0.0.1:8000/v1/embeddings")
    parser.add_argument("--timeout",type=float,default=30)
    parser.add_argument("--mode",choices=MODES)
    parser.add_argument("--parser",choices=PARSERS)
    parser.add_argument("--version",choices=BASES)
    parser.add_argument("--block",choices=[b[1] for b in BLOCKS])
    parser.add_argument("--skip-corpus",action="store_true")
    main(parser.parse_args())
