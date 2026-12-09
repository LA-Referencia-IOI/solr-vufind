# Benchmark Solr 9.11 e 10.1 · parsers vetoriais

Ensaio novo com 15 consultas em PT, EN e ES, embeddings únicos e 8 blocos sequenciais. A busca semântica termina antes da híbrida.
Em cada modalidade, os dois blocos KNN antecedem os dois blocos vectorSimilarity, conforme o prompt.
A repetição preserva ordem, parâmetros e hashes das requisições. Não há aquecimento com consultas oficiais.
O restart informado pelo operador antecede este ensaio, porém a cache de páginas do SO não foi controlada.
O QTime principal é a métrica de decisão. A soma dos QTimes, o tempo HTTP total e a ortografia estão separados nos dados.
Os resultados descrevem as instalações medidas, com diferenças de codificação vetorial e segmentos.
Cada grupo por idioma tem somente cinco amostras. P95 é descritivo, com interpolação inclusiva; DP populacional.
Erros, respostas parciais e timeouts são registrados e excluídos apenas das estatísticas de latência.

[Ambiente e configuração](environment.md) · [Metodologia e reprodução](../README.md)

## Mediana do QTime da consulta principal

Valores em milissegundos. Cada célula mostra a primeira execução e a repetição.

| Busca | Parser | Solr 9.11 · primeira / repetição | Solr 10.1 · primeira / repetição |
|---|---|---|---|
| Semântica | `knn` | 63 / 3 | 14 / 4 |
| Semântica | `vectorSimilarity` | 8 / 3 | 7 / 4 |
| Híbrida | `knn` | 33 / 13 | 36 / 13 |
| Híbrida | `vectorSimilarity` | 11 / 10 | 13 / 12 |

## Busca semântica

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 57.33 | 14.00 | 237.30 | 6.00 | 574.00 | 139.68 | 49.00 | 178.60 | 62.86 | 549.05 | 31.41 | 998.49 | 244.86 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 4.93 | 4.00 | 12.20 | 1.00 | 15.00 | 3.55 | 9.00 | 25.74 | 19.89 | 47.73 | 15.57 | 52.72 | 11.16 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 11.93 | 7.00 | 28.00 | 4.00 | 35.00 | 8.69 | 14.00 | 28.77 | 25.66 | 46.40 | 18.02 | 47.39 | 9.01 | 90.40 | 37.00 | 0.00 | 658.00 | 8.47 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 4.33 | 4.00 | 8.00 | 1.00 | 8.00 | 2.18 | 8.00 | 20.06 | 18.88 | 26.83 | 13.10 | 29.86 | 4.71 | 90.40 | 37.00 | 0.00 | 658.00 | 8.47 | 10.00 | 0.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 192.07 | 63.00 | 686.20 | 17.00 | 1116.00 | 279.38 | 121.00 | 276.30 | 136.63 | 952.96 | 38.00 | 1445.77 | 359.38 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 3.60 | 3.00 | 7.30 | 1.00 | 8.00 | 2.09 | 7.00 | 20.53 | 18.63 | 29.72 | 13.55 | 32.42 | 5.37 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 31.27 | 8.00 | 127.70 | 3.00 | 183.00 | 47.86 | 14.00 | 46.79 | 23.67 | 141.48 | 16.77 | 195.46 | 47.20 | 88.20 | 43.00 | 0.00 | 658.00 | 8.67 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 3.47 | 3.00 | 6.30 | 1.00 | 7.00 | 2.06 | 6.00 | 18.08 | 16.51 | 25.22 | 11.50 | 30.54 | 4.92 | 88.20 | 43.00 | 0.00 | 658.00 | 8.67 | 10.00 | 0.00 | 10.00 |

- knn, rodada 1: menor mediana do QTime principal em **Solr 10.1** (63.00 ms no 9.11 e 14.00 ms no 10.1).
- knn, rodada 2: menor mediana do QTime principal em **Solr 9.11** (3.00 ms no 9.11 e 4.00 ms no 10.1).
- vectorSimilarity, rodada 1: menor mediana do QTime principal em **Solr 10.1** (8.00 ms no 9.11 e 7.00 ms no 10.1).
- vectorSimilarity, rodada 2: menor mediana do QTime principal em **Solr 9.11** (3.00 ms no 9.11 e 4.00 ms no 10.1).

**Comparação dos parsers na mesma instalação.**

- Solr 9.11, rodada 1: mediana KNN **63.00 ms**, vectorSimilarity **8.00 ms**. Mediana de encontrados: 50.00 e 43.00, respectivamente.
- Solr 9.11, rodada 2: mediana KNN **3.00 ms**, vectorSimilarity **3.00 ms**. Mediana de encontrados: 50.00 e 43.00, respectivamente.
- Solr 10.1, rodada 1: mediana KNN **14.00 ms**, vectorSimilarity **7.00 ms**. Mediana de encontrados: 50.00 e 37.00, respectivamente.
- Solr 10.1, rodada 2: mediana KNN **4.00 ms**, vectorSimilarity **4.00 ms**. Mediana de encontrados: 50.00 e 37.00, respectivamente.

**Consultas sem resultados na primeira execução.** 9.11 / knn: 0, 9.11 / vectorSimilarity: 1, 10.1 / knn: 0, 10.1 / vectorSimilarity: 2.

**Leitura por parser:** compare os tempos junto com os totais recuperados. KNN limita a lista de vizinhos em 50. VectorSimilarity usa o limiar fixo, então pode devolver volumes diferentes ou zero resultados.

[Resumo e consultas individuais](semantic/summary.md)

## Busca híbrida

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 48.20 | 36.00 | 97.00 | 25.00 | 188.00 | 38.57 | 46.00 | 69.06 | 57.57 | 124.13 | 40.85 | 208.06 | 39.36 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 13.00 | 13.00 | 16.90 | 7.00 | 19.00 | 2.97 | 16.00 | 29.64 | 28.34 | 37.11 | 19.50 | 38.17 | 5.43 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 15.80 | 13.00 | 30.60 | 8.00 | 39.00 | 7.61 | 19.00 | 38.13 | 32.77 | 71.00 | 21.62 | 82.62 | 16.13 | 652.87 | 80.00 | 0.00 | 6477.00 | 9.13 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 11.67 | 12.00 | 15.30 | 8.00 | 16.00 | 2.41 | 16.00 | 26.73 | 26.12 | 31.81 | 21.25 | 33.16 | 3.53 | 652.87 | 80.00 | 0.00 | 6477.00 | 9.13 | 10.00 | 0.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 47.67 | 33.00 | 107.20 | 23.00 | 180.00 | 38.50 | 39.00 | 64.99 | 50.12 | 128.97 | 34.53 | 208.11 | 41.75 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 13.27 | 13.00 | 18.00 | 8.00 | 18.00 | 3.26 | 20.00 | 28.01 | 29.42 | 34.57 | 19.58 | 35.90 | 4.97 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 12.53 | 11.00 | 18.90 | 8.00 | 21.00 | 3.81 | 19.00 | 30.26 | 29.36 | 42.06 | 20.28 | 45.54 | 7.47 | 651.13 | 73.00 | 0.00 | 6477.00 | 9.20 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 10.00 | 10.00 | 14.00 | 7.00 | 14.00 | 2.28 | 13.00 | 23.22 | 22.41 | 28.86 | 17.65 | 29.19 | 3.77 | 651.13 | 73.00 | 0.00 | 6477.00 | 9.20 | 10.00 | 0.00 | 10.00 |

- knn, rodada 1: menor mediana do QTime principal em **Solr 9.11** (33.00 ms no 9.11 e 36.00 ms no 10.1).
- knn, rodada 2: menor mediana do QTime principal em **empate** (13.00 ms no 9.11 e 13.00 ms no 10.1).
- vectorSimilarity, rodada 1: menor mediana do QTime principal em **Solr 9.11** (11.00 ms no 9.11 e 13.00 ms no 10.1).
- vectorSimilarity, rodada 2: menor mediana do QTime principal em **Solr 9.11** (10.00 ms no 9.11 e 12.00 ms no 10.1).

**Comparação dos parsers na mesma instalação.**

- Solr 9.11, rodada 1: mediana KNN **33.00 ms**, vectorSimilarity **11.00 ms**. Mediana de encontrados: 50.00 e 73.00, respectivamente.
- Solr 9.11, rodada 2: mediana KNN **13.00 ms**, vectorSimilarity **10.00 ms**. Mediana de encontrados: 50.00 e 73.00, respectivamente.
- Solr 10.1, rodada 1: mediana KNN **36.00 ms**, vectorSimilarity **13.00 ms**. Mediana de encontrados: 50.00 e 80.00, respectivamente.
- Solr 10.1, rodada 2: mediana KNN **13.00 ms**, vectorSimilarity **12.00 ms**. Mediana de encontrados: 50.00 e 80.00, respectivamente.

**Consultas sem resultados na primeira execução.** 9.11 / knn: 0, 9.11 / vectorSimilarity: 1, 10.1 / knn: 0, 10.1 / vectorSimilarity: 1.

**Leitura por parser:** compare os tempos junto com os totais recuperados. KNN limita a lista de vizinhos em 50. VectorSimilarity usa o limiar fixo, então pode devolver volumes diferentes ou zero resultados.

[Resumo e consultas individuais](hybrid/summary.md)

## Limitações e interpretação

- RRF é executado no Solr no handler /combined. O payload retorna a contagem combinada. As contagens isoladas das subconsultas e o tempo isolado da fusão não foram expostos; nenhuma chamada extra foi adicionada às buscas.
- O ganho com repetição pode envolver caches de consulta, filtros, páginas do índice e JVM. A ordem fixa entre parsers e modalidades pode influenciar os tempos.
- Os embeddings da API foram reutilizados nos dois Solr. A captura preserva o formato do VuFind e as chamadas auxiliares de ortografia.
- A mesma dimensão e função de similaridade não garantem equivalência do esforço de recuperação entre um índice denso e outro quantizado.
- Para investigar os gargalos, compare primeiro o QTime principal e a contagem de documentos por consulta. Use os snapshots de segmentos e caches para formular hipóteses, sem atribuir causalidade a contadores agregados.
- Para separar o efeito da versão do efeito do índice, um ensaio futuro pode controlar a codificação vetorial, a composição dos segmentos e a ordem dos parsers.
