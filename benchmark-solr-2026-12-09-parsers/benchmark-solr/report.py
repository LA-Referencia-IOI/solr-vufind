#!/usr/bin/env python3
"""Summaries, comparisons and charts for the measured benchmark."""
import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path
from statistics import mean, median, pstdev, quantiles


ROOT = Path(__file__).resolve().parent
MODES = {"semantic":"semântica","hybrid":"híbrida"}
METRICS = {"qtime_ms":"QTime principal","qtime_all_ms":"QTime das chamadas somado",
           "http_ms":"Tempo HTTP das chamadas","num_found":"Documentos encontrados",
           "returned":"Documentos retornados"}
PARSERS = ("knn","vectorSimilarity")
VERSIONS = ("9.11","10.1")


def read(path):
    return json.loads(path.read_text())


def f(v):
    return "—" if v is None else f"{v:.2f}"


def summarize(values):
    if not values:
        return {k:None for k in ("mean","p50","p95","min","max","sd")}
    p95=quantiles(values,n=100,method="inclusive")[94] if len(values)>1 else values[0]
    return dict(mean=mean(values),p50=median(values),p95=p95,min=min(values),max=max(values),sd=pstdev(values))


def table(header,rows):
    return ["| "+" | ".join(header)+" |","|"+"|".join("---" for _ in header)+"|"]+[
        "| "+" | ".join(str(v).replace("|","\\|") for v in row)+" |" for row in rows]


def save(out,name,lines):
    path=out/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text("\n".join(lines)+"\n",encoding="utf-8")


def calc(rows):
    result={"n":len(rows),"ok":sum(r["success"] for r in rows),"failures":sum(not r["success"] for r in rows),
            "timeouts":sum(r["timeout"] for r in rows),"partial":sum(r["partial_results"] for r in rows)}
    for key in METRICS:
        sample=[r[key] for r in rows if r["success"] and r[key] is not None]
        result.update({key+"_"+k:v for k,v in summarize(sample).items()})
    return result


def reduction(a,b):
    return (a-b)/a*100 if a and b is not None else None


def group_table(groups):
    header=["Solr","Parser","Rodada","Idioma","OK","Falhas","Timeouts","Parciais","QTime média","P50","P95","Mín.","Máx.","DP",
            "QTime soma P50","HTTP média","HTTP P50","HTTP P95","HTTP mín.","HTTP máx.","HTTP DP",
            "numFound média","numFound P50","numFound mín.","numFound máx.","Retornados média","Retornados P50","Retornados mín.","Retornados máx."]
    rows=[]
    for (version,parser,round_id,lang),summary in sorted(groups.items()):
        prefix=[version,parser,round_id,lang,f"{summary['ok']}/{summary['n']}",summary["failures"],summary["timeouts"],summary["partial"]]
        keys=["qtime_ms_"+k for k in ("mean","p50","p95","min","max","sd")]+["qtime_all_ms_p50"]
        keys+=["http_ms_"+k for k in ("mean","p50","p95","min","max","sd")]
        keys += [metric+"_"+k for metric in ("num_found","returned") for k in ("mean","p50","min","max")]
        rows.append(prefix+[f(summary[k]) for k in keys])
    return table(header,rows)


def paired_report(out,mode,heading,comparison,rows,groups):
    lookup={(r["version"],r["parser"],r["round"],r["queryId"]):r for r in rows}
    a,b=comparison
    chosen={k:v for k,v in groups.items() if k[:2] in (a,b)}
    detail=[]
    for n in (1,2):
        for q in dict.fromkeys(r["queryId"] for r in rows):
            x,y=(lookup.get((v,p,n,q)) for v,p in (a,b))
            if not x or not y:
                continue
            label=lambda v:"OK" if v["success"] else v["error"] or "falha"
            d=lambda k:(y[k]-x[k]) if x["success"] and y["success"] and None not in (x[k],y[k]) else None
            prefix=[q,x["language"],n,x["text"],label(x),label(y)]
            detail.append(prefix+[f(x["qtime_ms"]),f(y["qtime_ms"]),f(d("qtime_ms")),f(x["http_ms"]),f(y["http_ms"]),
                                  f(d("http_ms")),f(x["num_found"]),f(y["num_found"]),f(d("num_found")),
                                  f(x["returned"]),f(y["returned"]),f(d("returned"))])
    name=lambda t:f"{t[0]} / {t[1]}"
    lines=[f"# {heading} · busca {MODES[mode]}","",
           f"A = **{name(a)}**. B = **{name(b)}**. Diferenças são B − A. Tempos em ms.","",
           *group_table(chosen),"",
           "## Comparação por consulta","",
           *table(["ID","Idioma","Rodada","Consulta","Status A","Status B","QTime A","QTime B","Δ QTime","HTTP A","HTTP B",
                   "Δ HTTP","Encontrados A","Encontrados B","Δ encontrados","Retornados A","Retornados B","Δ retornados"],detail)]
    return lines


def draw(out,mode,rows):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    plt.rcParams["svg.fonttype"]="none"
    path=out/"charts"/mode
    path.mkdir(parents=True,exist_ok=True)
    styles={("9.11","knn"):("#236192","o"),("10.1","knn"):("#ca5b2a","s"),
            ("9.11","vectorSimilarity"):("#33855d","^"),("10.1","vectorSimilarity"):("#8a539e","D")}
    colors={"9.11":"#236192","10.1":"#ca5b2a"}

    def subsets(n,parser,version):
        return [r for r in rows if r["success"] and (n,parser,version)==(r["round"],r["parser"],r["version"])]

    def finish(fig,name,title):
        fig.suptitle(f"Busca {MODES[mode]} · {title}")
        fig.savefig(path/f"{name}.svg")
        plt.close(fig)

    for metric in ("qtime_ms","http_ms"):
        # A common vertical scale makes all four configurations comparable within each modality.
        fig,axes=plt.subplots(1,2,figsize=(13,4.8),sharey=True,layout="constrained")
        for ax,p in zip(axes,PARSERS):
            for v,offset in zip(VERSIONS,(-.13,.13)):
                for n in (1,2):
                    data=[r[metric] for r in subsets(n,p,v)]
                    if not data:
                        continue
                    vals=summarize(data)
                    x=n+offset
                    ax.scatter([x+(i%5-2)*.015 for i in range(len(data))],data,
                               c=colors[v],alpha=.30)
                    ax.plot([x-.035,x,x+.035],[vals["mean"],vals["p50"],vals["p95"]],
                            marker="_",linestyle="none",markersize=12,color=colors[v])
                    ax.vlines(x,vals["p50"],vals["p95"],color=colors[v],alpha=.8)
            ax.set_title(p)
            ax.set_xticks([1,2],["Primeira","Repetição"])
            ax.grid(axis="y",alpha=.2)
            for v in VERSIONS:
                ax.scatter([],[],c=colors[v],label=f"Solr {v}")
            ax.legend(frameon=False)
        axes[0].set_ylabel("Tempo (ms)")
        finish(fig,metric,METRICS[metric] + " · pontos individuais; traços: média, mediana e P95")

        fig,axes=plt.subplots(2,2,figsize=(13,7),sharey=True,layout="constrained")
        for ax,(v,p) in zip(axes.flat,styles):
            for n,offset in zip((1,2),(-.17,.17)):
                data=subsets(n,p,v)
                vals=[statistics_median([r[metric] for r in data if r["language"]==lang]) for lang in ("pt","en","es")]
                ax.bar([i+offset for i in range(3)], [x if x is not None else float("nan") for x in vals], .32,
                       label="Primeira" if n==1 else "Repetição",
                       color=styles[v,p][0],alpha=1 if n==1 else .48)
            ax.set_title(f"Solr {v} · {p}")
            ax.set_xticks(range(3),["PT","EN","ES"])
            ax.set_ylabel("Mediana (ms)")
            ax.legend(frameon=False)
            ax.grid(axis="y",alpha=.2)
        finish(fig,metric+"_idioma",METRICS[metric]+" por idioma")

    fig,axes=plt.subplots(2,2,figsize=(14,8),layout="constrained")
    ids=list(dict.fromkeys(r["queryId"] for r in rows))
    for ax,(v,p) in zip(axes.flat,styles):
        for n,marker in ((1,"o"),(2,"x")):
            data={r["queryId"]:r["qtime_ms"] for r in subsets(n,p,v)}
            ax.plot(range(len(ids)),[data.get(q,float("nan")) for q in ids],
                    marker=marker,label="Primeira" if n==1 else "Repetição")
        ax.set_xticks(range(len(ids)),ids,rotation=45)
        ax.set_title(f"Solr {v} · {p}")
        ax.set_ylabel("QTime principal (ms)")
        ax.legend(frameon=False)
        ax.grid(axis="y",alpha=.2)
    finish(fig,"consultas","latência individual por ID")

    fig,axes=plt.subplots(1,2,figsize=(13,4.7),layout="constrained")
    for ax,key in zip(axes,("num_found","returned")):
        for i,(vp,(color,marker)) in enumerate(styles.items()):
            for n in (1,2):
                y=[r[key] for r in subsets(n,vp[1],vp[0]) if r[key] is not None]
                if y:
                    x=i*2+n
                    ax.scatter([x+(j%5-2)*.04 for j in range(len(y))],y,c=color,marker=marker,alpha=.65)
                    ax.hlines(median(y),x-.25,x+.25,color=color)
        ax.set_xticks(range(1,9),[f"{v}\n{'vs' if p!='knn' else 'knn'} R{n}" for v,p in styles for n in (1,2)])
        ax.set_title(METRICS[key])
        ax.grid(axis="y",alpha=.2)
    finish(fig,"documentos","documentos encontrados e retornados")

    fig,axes=plt.subplots(1,2,figsize=(13,4.5),layout="constrained")
    for ax,metric in zip(axes,("qtime_ms","http_ms")):
        for (v,p),(color,marker) in styles.items():
            group=[r for n in (1,2) for r in subsets(n,p,v) if r["num_found"] is not None]
            if group:
                ax.scatter([r["num_found"] for r in group],[r[metric] for r in group],c=color,marker=marker,
                           alpha=.45,label=f"{v} / {p}")
        ax.set_xscale("symlog",linthresh=10)
        ax.set_xlabel("Documentos encontrados (escala log simétrica)")
        ax.set_ylabel(METRICS[metric]+" (ms)")
        ax.legend(frameon=False)
    finish(fig,"volume_latencia","volume recuperado e latência")

    fig,axes=plt.subplots(1,2,figsize=(13,4.7),layout="constrained")
    for ax,key in zip(axes,("qtime_ms","http_ms")):
        for i,(vp,(color,marker)) in enumerate(styles.items()):
            before={r["queryId"]:r for r in subsets(1,vp[1],vp[0])}
            after={r["queryId"]:r for r in subsets(2,vp[1],vp[0])}
            vals=[reduction(before[q][key],after[q][key]) for q in before.keys()&after.keys()]
            vals=[v for v in vals if v is not None]
            if vals:
                ax.scatter([i+(j%5-2)*.04 for j in range(len(vals))],vals,c=color,marker=marker,alpha=.65)
                ax.hlines(median(vals),i-.25,i+.25,color=color)
        ax.axhline(0,color="grey",linewidth=.7)
        ax.set_xticks(range(4),[v+"\n"+("vs" if p!="knn" else p) for v,p in styles])
        ax.set_ylabel("Redução na repetição (%)")
        ax.set_title(METRICS[key])
    finish(fig,"repeticao","variação percentual por consulta")
    plt.close("all")


def statistics_median(values):
    return median(values) if values else None


def environment(out,cfg):
    rows=[]
    corpus=out/"config/corpus.json"
    ids=read(corpus) if corpus.exists() else {}
    for v in cfg["endpoints"]:
        path=out/"config"/f"solr-{v}"
        e=read(path/"environment.json"); j=read(path/"jvm.json"); s=read(path/"schema.json")
        c=read(path/"solrconfig.json"); ix=e["core_status"].get("index",{}); d=e["docker"]
        size=e["core_status"].get("sizeInBytes",ix.get("sizeInBytes","—"))
        spec=s["fieldType"]
        system=e.get("system") or {}
        rows.append([v,e["lucene"]["solr-spec-version"],e["lucene"]["lucene-spec-version"],j.get("version"),
                     e["mode"],system.get("name"),system.get("arch"),system.get("availableProcessors"),
                     j.get("memory",{}).get("max"),d.get("memory_limit_bytes"),d.get("nano_cpus"),
                     e["core_status"].get("startTime"),ix.get("numDocs"),e["vector_coverage"],
                     ix.get("deletedDocs"),ix.get("segmentCount"),size,spec["class"]])
    lines=["# Caracterização das instâncias","",
           *table(["Alvo","Solr","Lucene","JVM","Modo","SO","Arquitetura","CPUs","Heap máx.","Limite Docker (bytes)",
                   "NanoCPUs Docker","Início do core","Docs ativos","Com vetor","Excluídos","Segmentos","Bytes do índice","Classe vetorial"],rows),"",
           "Zero no limite Docker indica que não foi configurado um limite explícito por contêiner. As instâncias compartilham o host Docker.",
           "O JSON de ambiente contém dados da JVM, memória, swap quando disponível, imagem e identificação completa do build.",
           "O Solr 10.1 é quantizado em 7 bits. O Solr 9.11 usa o campo denso tradicional. Os parâmetros não expostos pelo schema efetivo",
           "foram mantidos como não informados; não se inferiu a codificação física de segmentos antigos a partir da declaração do schema.",""]
    for v in cfg["endpoints"]:
        path=out/"config"/f"solr-{v}"
        lines.extend([f"## Solr {v}","", "Campo, tipo e similaridade ativos:", "", "~~~json",
                     json.dumps(read(path/"schema.json"),ensure_ascii=False,indent=2),"~~~","",
                     "Configuração de cache disponível no Solr:","", "~~~json",
                     json.dumps({k:v for k,v in (read(path/"solrconfig.json").get("query") or {}).items() if "cache" in k.lower()},
                                ensure_ascii=False,indent=2),"~~~",""])
        snapshots=[]
        for p in sorted((path/"segments").glob("*.json")):
            rec=read(p)
            ix=rec["index"]
            snapshots.append([p.stem,ix.get("numDocs"),ix.get("segmentCount"),ix.get("deletedDocs"),ix.get("segmentsFile")])
        lines.extend(table(["Snapshot","Docs","Segmentos","Excluídos","Commit"],snapshots)+[""])
    lines.extend(["## Contadores de cache por bloco","",
                  "Os deltas são agregados para o core. Incluem tanto o handler principal quanto a ortografia. "
                  "Uma linha sem contadores suficientes fica indisponível.",""])
    cache_rows=[]
    for v in cfg["endpoints"]:
        folder=out/"config"/f"solr-{v}"/"metrics"
        def counters(record,cache):
            if v=="9.11":
                raw=record.get("metrics",{}).get("solr.core.biblio",{}).get("CACHE.searcher."+cache,{})
                if "hits" not in raw or "lookups" not in raw:
                    return None
                return raw["hits"],raw["lookups"],raw.get("evictions",0),raw.get("size")
            lines=[x for x in record.get("lines",[]) if 'core="biblio"' in x and f'name="{cache}"' in x]
            def value(name,label=""):
                return next((float(x.split()[-1]) for x in lines if x.startswith(name+"{") and label in x),None)
            hits=value("solr_core_indexsearcher_cache_lookups_total",'result="hit"')
            miss=value("solr_core_indexsearcher_cache_lookups_total",'result="miss"')
            if hits is None or miss is None:
                return None
            return hits,hits+miss,value("solr_core_indexsearcher_cache_ops_total",'ops="evictions"') or 0,value("solr_core_indexsearcher_cache_size")
        for p in sorted(folder.glob("*-before.json")):
            block=p.stem.split("-")[0]
            before,after=read(p),read(folder/f"{block}-after.json")
            for cache in ("queryResultCache","filterCache","documentCache"):
                a,b=counters(before,cache),counters(after,cache)
                if not a or not b:
                    cache_rows.append([v,block,cache,"—","—","—","—","—"])
                else:
                    h,n,e=(int(b[i]-a[i]) for i in range(3))
                    cache_rows.append([v,block,cache,h,n,f(100*h/n if n>0 else None),e,b[3]])
    lines.extend(table(["Solr","Bloco","Cache","Δ hits","Δ lookups","Acertos %","Δ evictions","Tamanho final"],cache_rows)+[""])
    if ids:
        lines.extend(["## Equivalência do catálogo","","Verificação após a janela cronometrada, ordenando pelo campo id:","",
                      *table(["Solr","Quantidade","SHA-256 ou erro"],
                             [[v,d.get("count"),d.get("ordered_ids_sha256",d.get("unavailable"))] for v,d in ids.items()]),""])
        if len(ids)==2 and all("ordered_ids_sha256" in d for d in ids.values()):
            lines.append("Conjunto de IDs idêntico." if len({d["ordered_ids_sha256"] for d in ids.values()})==1
                         else "Os conjuntos de IDs diferem.")
    lines.extend(["", "Foram coletados snapshots de segmentos e métricas de cache, JVM e índice antes e depois de cada bloco.",
                  "Consulte config/solr-*/segments e config/solr-*/metrics. Sem cálculo de hit ratio quando os contadores não são expostos.",
                  "O hash de IDs não compara valores dos vetores, que não estão disponíveis como campos armazenados."])
    save(out,"reports/environment.md",lines)


def main(out,charts_enabled=True):
    cfg=read(out/"config/benchmark-config.json")
    environment(out,cfg)
    top=["# Benchmark Solr 9.11 e 10.1 · parsers vetoriais","",
         "Ensaio novo com 15 consultas em PT, EN e ES, embeddings únicos e 8 blocos sequenciais. A busca semântica termina antes da híbrida.",
         "Em cada modalidade, os dois blocos KNN antecedem os dois blocos vectorSimilarity, conforme o prompt.",
         "A repetição preserva ordem, parâmetros e hashes das requisições. Não há aquecimento com consultas oficiais.",
         "O restart informado pelo operador antecede este ensaio, porém a cache de páginas do SO não foi controlada.",
         "O QTime principal é a métrica de decisão. A soma dos QTimes, o tempo HTTP total e a ortografia estão separados nos dados.",
         "Os resultados descrevem as instalações medidas, com diferenças de codificação vetorial e segmentos.",
         "Cada grupo por idioma tem somente cinco amostras. P95 é descritivo, com interpolação inclusiva; DP populacional.",
         "Erros, respostas parciais e timeouts são registrados e excluídos apenas das estatísticas de latência.",
         "","[Ambiente e configuração](environment.md) · [Metodologia e reprodução](../README.md)",""]
    overview_at = len(top)
    overview_rows = []
    for mode,label in MODES.items():
        path=out/"results"/mode/"results.json"
        if not path.exists():
            continue
        rows=read(path)
        key=lambda r:(r["version"],r["parser"],r["round"])
        grouped=defaultdict(list)
        for r in rows:
            grouped[(*key(r),"todos")].append(r)
            grouped[(*key(r),r["language"])].append(r)
        groupstats={k:calc(v) for k,v in grouped.items()}
        for parser in PARSERS:
            if not any(r["parser"] == parser for r in rows):
                continue
            def display(v, n):
                value = groupstats.get((v, parser, n, "todos"), {}).get("qtime_ms_p50")
                return "—" if value is None else f"{value:g}"
            overview_rows.append([label.capitalize(), f"`{parser}`",
                                  *[" / ".join(display(v, n) for n in (1, 2)) for v in VERSIONS]])
        with (path.parent/"summary.csv").open("w",encoding="utf-8",newline="") as file:
            writer=csv.writer(file)
            writer.writerow(["version","parser","round","language"]+list(next(iter(groupstats.values()))))
            for group,values in sorted(groupstats.items()):
                writer.writerow([*group,*values.values()])
        comparisons=[
            ("01-knn-solr-comparison","Solr 9.11 vs. 10.1 com knn",(("9.11","knn"),("10.1","knn"))),
            ("02-vector-similarity-solr-comparison","Solr 9.11 vs. 10.1 com vectorSimilarity",(("9.11","vectorSimilarity"),("10.1","vectorSimilarity"))),
            ("03-solr-9.11-parser-comparison","knn vs. vectorSimilarity no Solr 9.11",(("9.11","knn"),("9.11","vectorSimilarity"))),
            ("04-solr-10.1-parser-comparison","knn vs. vectorSimilarity no Solr 10.1",(("10.1","knn"),("10.1","vectorSimilarity")))]
        for file,title,pair in comparisons:
            save(out,f"reports/{mode}/{file}.md",paired_report(out,mode,title,pair,rows,groupstats))
        headline=f"{sum(r['success'] for r in rows)}/{len(rows)} buscas bem-sucedidas, {sum(r['timeout'] for r in rows)} timeouts e {sum(len(r['calls']) for r in rows)} chamadas HTTP."
        summary=[f"# Busca {label}","",headline,"",
                 *group_table(groupstats),"","## Repetição por consulta",""]
        pair_lookup={(r["version"],r["parser"],r["queryId"],r["round"]):r for r in rows}
        deltas=[]
        for (v,p,q,n),a in pair_lookup.items():
            b=pair_lookup.get((v,p,q,2))
            if n!=1 or not b:
                continue
            valid=a["success"] and b["success"]
            deltas.append([v,p,q,a["language"],a["text"],f(a["qtime_ms"]),f(b["qtime_ms"]),
                           f(b["qtime_ms"]-a["qtime_ms"] if valid else None),
                           f(reduction(a["qtime_ms"],b["qtime_ms"]) if valid else None),
                           f(a["http_ms"]),f(b["http_ms"]),f(b["http_ms"]-a["http_ms"] if valid else None),
                           f(reduction(a["http_ms"],b["http_ms"]) if valid else None),
                           a["num_found"],b["num_found"],a["returned"],b["returned"]])
        summary.extend(table(["Solr","Parser","ID","Idioma","Consulta","QTime R1","QTime R2","Δ QTime","Redução %",
                              "HTTP R1","HTTP R2","Δ HTTP","Redução %","Encontrados R1","Encontrados R2","Retornados R1","Retornados R2"],deltas))
        failures=[r for r in rows if not r["success"]]
        if failures:
            summary.extend(["","## Falhas e respostas parciais",""]+[
                f"- {r['executionId']}: {r['http_status']} {r['error']}" for r in failures])
        top.extend([f"## Busca {label}","",headline,"",
                    *group_table({k:v for k,v in groupstats.items() if k[3]=="todos"}),""])
        for parser in PARSERS:
            for n in (1,2):
                a,b = (groupstats.get((v,parser,n,"todos"),{}).get("qtime_ms_p50") for v in VERSIONS)
                if a is not None and b is not None:
                    who="empate" if a==b else "Solr 9.11" if a<b else "Solr 10.1"
                    top.append(f"- {parser}, rodada {n}: menor mediana do QTime principal em **{who}** ({f(a)} ms no 9.11 e {f(b)} ms no 10.1).")
        top.extend(["","**Comparação dos parsers na mesma instalação.**", ""])
        for v in VERSIONS:
            for n in (1,2):
                a,b=[groupstats.get((v,p,n,"todos"),{}) for p in PARSERS]
                if None in (a.get("qtime_ms_p50"),b.get("qtime_ms_p50")):
                    continue
                top.append(f"- Solr {v}, rodada {n}: mediana KNN **{f(a['qtime_ms_p50'])} ms**, "
                           f"vectorSimilarity **{f(b['qtime_ms_p50'])} ms**. "
                           f"Mediana de encontrados: {f(a['num_found_p50'])} e {f(b['num_found_p50'])}, respectivamente.")
        slow=sorted((r for r in rows if r["success"]),key=lambda r:r["qtime_ms"],reverse=True)[:6]
        summary.extend(["","## Casos mais lentos pelo QTime principal","",
                        *table(["ID","Bloco","Solr","Parser","QTime principal","QTime auxiliar","HTTP","Encontrados"],
                               [[r["queryId"],r["block"],r["version"],r["parser"],r["qtime_ms"],
                                 r["qtime_all_ms"]-r["qtime_ms"],r["http_ms"],r["num_found"]] for r in slow]),
                        "","Casos no começo dos primeiros blocos podem combinar carga do índice, JVM e a consulta em si. "
                        "O QTime auxiliar distingue o custo adicional da ortografia. Métricas agregadas não atribuem causalidade."])
        top.extend(["","**Consultas sem resultados na primeira execução.** "
                    + ", ".join(f"{v} / {p}: {sum(r['num_found']==0 for r in grouped.get((v,p,1,'todos'),[]))}"
                                for v in VERSIONS for p in PARSERS)+"."])
        top.extend(["","**Leitura por parser:** compare os tempos junto com os totais recuperados. KNN limita a lista de vizinhos em 50. "
                    "VectorSimilarity usa o limiar fixo, então pode devolver volumes diferentes ou zero resultados.",
                    "","[Resumo e consultas individuais]("+mode+"/summary.md)",""])
        summary.extend(["","## Comparações",""]+[f"- [{title}]({name}.md)" for name,title,_ in comparisons])
        summary.extend(["","## Gráficos",""]+[f"- [{name}](../../charts/{mode}/{name}.svg)" for name in
              ("qtime_ms","http_ms","qtime_ms_idioma","http_ms_idioma","documentos","volume_latencia","repeticao","consultas")])
        save(out,f"reports/{mode}/summary.md",summary)
        if charts_enabled:
            draw(out,mode,rows)
    top.extend(["## Limitações e interpretação","",
                "- RRF é executado no Solr no handler /combined. O payload retorna a contagem combinada. "
                "As contagens isoladas das subconsultas e o tempo isolado da fusão não foram expostos; nenhuma chamada extra foi adicionada às buscas.",
                "- O ganho com repetição pode envolver caches de consulta, filtros, páginas do índice e JVM. A ordem fixa entre parsers e modalidades pode influenciar os tempos.",
                "- Os embeddings da API foram reutilizados nos dois Solr. A captura preserva o formato do VuFind e as chamadas auxiliares de ortografia.",
                "- A mesma dimensão e função de similaridade não garantem equivalência do esforço de recuperação entre um índice denso e outro quantizado.",
                "- Para investigar os gargalos, compare primeiro o QTime principal e a contagem de documentos por consulta. "
                "Use os snapshots de segmentos e caches para formular hipóteses, sem atribuir causalidade a contadores agregados.",
                "- Para separar o efeito da versão do efeito do índice, um ensaio futuro pode controlar a codificação vetorial, a composição dos segmentos e a ordem dos parsers."])
    if overview_rows:
        top[overview_at:overview_at] = [
            "## Mediana do QTime da consulta principal", "",
            "Valores em milissegundos. Cada célula mostra a primeira execução e a repetição.", "",
            *table(["Busca", "Parser", "Solr 9.11 · primeira / repetição", "Solr 10.1 · primeira / repetição"],
                   overview_rows),
            "",
        ]
    save(out,"reports/report.md",top)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT)
    parser.add_argument("--no-charts",action="store_true")
    args=parser.parse_args()
    main(args.output.resolve(),not args.no_charts)
