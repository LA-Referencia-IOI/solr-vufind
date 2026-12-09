#!/usr/bin/env python3
"""Build the end-to-end VuFind benchmark report and charts from recorded samples."""
import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path
from statistics import mean, median, pstdev, quantiles

ROOT=Path(__file__).resolve().parent
MODES={"semantic":"semântica","hybrid":"híbrida"}
PARSERS=("knn","vectorSimilarity")
VERSIONS=("9.11","10.1")


def read(path):
    return json.loads(path.read_text())


def fmt(x):
    return "—" if x is None else f"{x:.2f}"


def stats(sample):
    if not sample:
        return [None]*6
    p95=quantiles(sample,n=100,method="inclusive")[94] if len(sample)>1 else sample[0]
    return [mean(sample),median(sample),p95,min(sample),max(sample),pstdev(sample)]


def table(head, rows):
    return ["| "+" | ".join(head)+" |","|"+"|".join("---" for _ in head)+"|"]+[
        "| "+" | ".join(str(v).replace("|","\\|") for v in r)+" |" for r in rows]


def draw(out, groups, embeddings):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    plt.rcParams["svg.fonttype"]="none"
    target=out/"charts"
    target.mkdir(exist_ok=True)
    first,*warm=embeddings
    fig,axes=plt.subplots(1,2,figsize=(12,4.7),layout="constrained",width_ratios=(1,2))
    for ax,data in zip(axes,([first],warm)):
        positions=list(range(len(data)))
        ax.bar(positions,[r["generation_ms"] for r in data],color="#28729b",label="Geração total")
        ax.scatter(positions,[r["inference_ms"] for r in data],color="#f16d37",s=16,label="Inferência no worker")
        ax.set_xticks(positions,[r["id"] for r in data],rotation=45)
        ax.set_ylabel("Tempo (ms)")
        ax.legend(frameon=False)
        ax.grid(axis="y",alpha=.25)
    axes[0].set_title("Primeira geração no navegador")
    axes[1].set_title("Consultas seguintes, modelo já carregado")
    fig.savefig(target/"embeddings.svg")
    plt.close(fig)
    for mode,label in MODES.items():
        fig,axes=plt.subplots(1,2,figsize=(12,4.7),layout="constrained",sharey=True)
        for ax,parser in zip(axes,PARSERS):
            for version,offset,color in zip(VERSIONS,(-.14,.14),("#28729b","#b76331")):
                result=[]
                for n in (1,2):
                    rows=groups.get((mode,parser,version,n,"total"),[])
                    sample=[r["http_ms"] for r in rows if r["success"]]
                    result.append(median(sample) if sample else float("nan"))
                ax.bar([1+offset,2+offset],result,.24,color=color,label=f"Solr {version}")
            ax.set_title(parser)
            ax.set_xticks((1,2),("Primeira","Repetição"))
            ax.legend(frameon=False)
            ax.grid(axis="y",alpha=.25)
        axes[0].set_ylabel("Mediana HTTP VuFind (ms)")
        fig.suptitle(f"Busca {label} · tempo até receber o painel")
        fig.savefig(target/f"{mode}.svg")
        plt.close(fig)


def main(out, chart):
    data=read(out/"results.json")
    embeddings=read(ROOT/"embeddings.json")["queries"]
    rows=data["runs"]
    assert len(rows)==240
    groups=defaultdict(list)
    for r in rows:
        key=(r["mode"],r["parser"],r["version"],r["round"])
        groups[(*key,"total")].append(r)
        groups[(*key,r["language"])].append(r)
    errs=[r for r in rows if not r["success"]]
    first=embeddings[0]
    warm=embeddings[1:]
    valid_main=sum(r["qtime_main_ms"] is not None for r in rows if r["success"])
    lines=["# Benchmark pelo VuFind · Solr 9.11 e 10.1","",
      f"Foram executadas **{len(rows)} buscas via VuFind**: {len(rows)-len(errs)} sucessos, {len(errs)} falhas "
      f"e {sum(r['error']=='timeout' for r in rows)} timeouts. O log forneceu o QTime principal de {valid_main} buscas bem-sucedidas.","",
      f"Janela de medição HTTP: {rows[0]['started_at']} até o início da última busca, {rows[-1]['started_at']} (Fortaleza).","",
      "## Geração dos embeddings no navegador","",
      f"- Navegador headless {data['browser']}; runtime do VuFind em **{first['device']}**, precisão **{first['precision']}**.",
      f"- Primeira geração: **{fmt(first['generation_ms'])} ms** no total, "
      f"com {fmt(first['model_load_ms'])} ms de carga/preparação e {fmt(first['inference_ms'])} ms de inferência.",
      f"- As 14 seguintes reutilizaram o modelo em memória: mediana de **{fmt(median(r['generation_ms'] for r in warm))} ms** "
      f"por vetor, incluindo **{fmt(median(r['inference_ms'] for r in warm))} ms** de inferência no worker.",
      "- Foi gerado um vetor por texto. Todas as buscas receberam o vetor já produzido. "
      "Os tempos de geração associados às linhas são um vínculo com a geração original e não uma nova medição por busca.","",
      *table(["Consulta","Idioma","Carga e preparação (ms)","Inferência (ms)","Geração total (ms)","Motor"],
            [[r["id"],r["language"],fmt(r["model_load_ms"]),fmt(r["inference_ms"]),fmt(r["generation_ms"]),r["device"]] for r in embeddings]),"",
      "![Tempos do worker](charts/embeddings.svg)","",
      "## Medianas de latência","",
      "Cada célula mostra **primeira execução / repetição**. O tempo HTTP mede o POST ao endpoint de painel "
      "do VuFind até a leitura integral do fragmento. O QTime principal é extraído da primeira resposta Solr registrada no log para a chamada. "
      "O HTTP não inclui inferência nem carregamento da página inicial ou renderização do fragmento pelo navegador.",""]
    out_header=["Busca","Parser","Solr 9.11","Solr 10.1"]
    def paired(metric):
        for mode,label in MODES.items():
            for parser in PARSERS:
                cells=[]
                for version in VERSIONS:
                    values=[]
                    for n in (1,2):
                        sample=[r[metric] for r in groups[mode,parser,version,n,"total"] if r["success"] and r[metric] is not None]
                        values.append(fmt(median(sample) if sample else None))
                    cells.append(" / ".join(values))
                yield [label.capitalize(),parser,*cells]
    lines.extend(["### Tempo HTTP do VuFind (ms)","",*table(out_header,paired("http_ms")),"",
                  "### QTime principal do Solr (ms)","",*table(out_header,paired("qtime_main_ms")),""])
    fields=["modality","parser","version","round","language","metric","ok","failures","valid_samples","mean","p50","p95","min","max","sd"]
    summary=[]
    for mode,label in MODES.items():
        report=[f"# Busca {label}","","Latência e documentos recuperados, por versão, parser, rodada e idioma.",""]
        for metric,measure in (("http_ms","HTTP VuFind (ms)"),("qtime_main_ms","QTime principal (ms)"),
            ("qtime_all_ms","QTime de todas as chamadas somado (ms)"),("total_hits","Total encontrado")):
            block=[]
            for k,sample in sorted(groups.items()):
                if k[0]!=mode:
                    continue
                vals=[r[metric] for r in sample if r["success"] and r[metric] is not None]
                ok=sum(r["success"] for r in sample)
                row=[*k,metric,ok,len(sample)-ok,len(vals),*stats(vals)]
                summary.append(row)
                block.append([*k[1:],f"{ok}/{len(sample)}",len(vals),*[fmt(x) for x in row[-6:]]])
            report.extend([f"## {measure}","",*table(["Parser","Solr","Rodada","Idioma","Sucessos","Amostras","Média","P50","P95","Mín.","Máx.","DP"],block),""])
        keyed={(r["version"],r["parser"],r["query_id"],r["round"]):r for r in rows if r["mode"]==mode}
        individual=[]
        for r in rows:
            if r["mode"]!=mode or r["round"]!=1:
                continue
            v,p,q=(r["version"],r["parser"],r["query_id"])
            b=keyed[v,p,q,2]
            gain=lambda k:((r[k]-b[k])/r[k]*100 if r["success"] and b["success"] and r[k] and b[k] is not None else None)
            individual.append([q,r["language"],v,p,fmt(r["http_ms"]),fmt(b["http_ms"]),fmt(gain("http_ms")),
                fmt(r["qtime_main_ms"]),fmt(b["qtime_main_ms"]),fmt(gain("qtime_main_ms")),
                r["total_hits"],b["total_hits"]])
        report.extend(["## Repetição por consulta","",
          *table(["ID","Idioma","Solr","Parser","HTTP 1","HTTP 2","Redução HTTP %","QTime 1","QTime 2","Redução QTime %",
                  "Encontrados 1","Encontrados 2"],individual),""])
        (out/f"{mode}.md").write_text("\n".join(report),encoding="utf-8")
        lines.extend([f"[Estatísticas e consultas individuais, {label}]({mode}.md)","",
                      f"![Latência {label}](charts/{mode}.svg)",""])
    probe_path=out/"ui-probe.json"
    if probe_path.exists():
        probe=read(probe_path)
        lines.extend(["## Verificação complementar na interface Apache","",
                      f"Na [URL de exemplo]({probe['url']}), o navegador chegou ao estado "
                      f"**{probe['stage']}** em **{fmt(probe['navigation_to_terminal_ms'])} ms** após o início da navegação. "
                      "É uma única observação em sessão nova e fora das 240 buscas.", "",
                      *table(["Painel", "HTTP", "Tempo até receber o HTML (ms)"],
                             [[p["id"],p["status"],fmt(p["total_ms"])] for p in probe["panels"]]),""])
        if probe["error"]:
            lines.extend([probe["error"],""])
    lines.extend(["## Ambiente e interpretação",""])
    for v in VERSIONS:
        a,b=data["environment_before"][v],data["environment_after"][v]
        lines.append(f"- **Solr {a['solr']}**: heap {a['heap']}, {a['documents']} documentos, "
                     f"{a['segment_count']} → {b['segment_count']} segmentos; tipo ativo {a['vector_type']['class']}.")
    lines.extend(["",
      "Os quatro perfis temporários trocaram somente o endpoint Solr, o parser e o destino do log. "
      "As requisições passaram pelo front controller e pelo endpoint real Combined/Result do VuFind em PHP com servidor embutido em loopback. "
      "Isso isola a configuração habitual do Apache e evita alternar o ambiente em uso entre consultas. As latências HTTP incluem PHP, VuFind, "
      "consulta principal, chamadas auxiliares e renderização do fragmento. O tempo Apache/PHP-FPM da instalação normal não foi medido.", "",
      "As duas modalidades e as combinações Solr/parser seguem a mesma ordem e os mesmos parâmetros do ensaio direto anterior. "
      "O ensaio direto usou embeddings da API local; este usa o worker Q8 do navegador. Diferenças entre ensaios também podem refletir os próprios vetores, "
      "o estado dos caches e a estrutura dos índices. Não use a subtração dos dois QTimes para estimar custo puro do VuFind.", "",
      "Houve uma checagem técnica com texto diferente das 15 consultas. O resultado da primeira geração mostra a experiência de uma sessão nova "
      "neste computador e com os assets servidos localmente. As gerações seguintes usam o mesmo worker e não simulam uma nova aba por consulta.", "",
      "As métricas de carga e inferência foram obtidas do worker e o tempo total de geração foi medido com relógio monotônico. "
      "O ganho percentual da repetição usa apenas a latência medida naquela fase. Não se soma o tempo de geração a toda requisição repetida.", "",
      "Os P95 dos grupos por idioma, com cinco observações, são descritivos. Não foram inferidas contagens de resultados "
      "quando o fragmento não as expôs. As buscas rejeitadas ficaram contabilizadas, mas foram excluídas das estatísticas de tempo."])
    if errs:
        lines.extend(["","## Falhas",""]+[f"- {r['block']} {r['version']} {r['query_id']}: {r['error']}" for r in errs])
    (out/"report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    with (out/"summary.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(fields)
        writer.writerows(summary)
    if chart:
        draw(out,groups,embeddings)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT)
    parser.add_argument("--no-charts",action="store_true")
    args=parser.parse_args()
    main(args.output.resolve(),not args.no_charts)
