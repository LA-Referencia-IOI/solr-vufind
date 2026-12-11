# Benchmark Solr 9.11 e 10.1 · parsers vetoriais

Ensaio novo com 15 consultas em PT, EN e ES, embeddings únicos e 8 blocos sequenciais. A busca semântica termina antes da híbrida.
Em cada modalidade, os dois blocos KNN antecedem os dois blocos vectorSimilarity, conforme o prompt.
A repetição preserva ordem, parâmetros e hashes das requisições. Não há aquecimento com consultas oficiais.
Após o reinício, uma consulta KNN com vetor aleatório foi executada em cada servidor; não houve aquecimento com consultas oficiais. O cache do SO não foi controlado.
O QTime principal é a métrica de decisão. A soma dos QTimes, o tempo HTTP total e a ortografia estão separados nos dados.
Os resultados descrevem as instalações medidas, com diferenças de codificação vetorial e segmentos.
Cada grupo por idioma tem somente cinco amostras. P95 é descritivo, com interpolação inclusiva; DP populacional.
Erros, respostas parciais e timeouts são registrados e excluídos apenas das estatísticas de latência.

[Ambiente e configuração](environment.md) · [Metodologia](../README.md)

## Mediana do QTime da consulta principal

Valores em milissegundos. Cada célula mostra a primeira execução e a repetição.

| Busca | Parser | Solr 9.11 · primeira / repetição | Solr 10.1 · primeira / repetição |
|---|---|---|---|
| Semântica | `knn` | 686 / 102 | 118 / 103 |
| Semântica | `vectorSimilarity` | 373 / 101 | 124 / 103 |
| Híbrida | `knn` | 162 / 121 | 165 / 117 |
| Híbrida | `vectorSimilarity` | 120 / 118 | 116 / 116 |

### Comparação percentual da primeira execução semântica

| Parser | Solr 9.11 · mediana | Solr 10.1 · mediana | Redução da mediana no ambiente 10.1 |
|---|---:|---:|---:|
| `knn` | 686 ms | 118 ms | 82,8% |
| `vectorSimilarity` | 373 ms | 124 ms | 66,8% |

A redução é calculada por `(QTime do Solr 9.11 − QTime do Solr 10.1) / QTime do Solr 9.11`. Ela compara as medianas da primeira execução nos ambientes completos: o servidor do Solr 10.1 tinha 32 GB de RAM e vetores quantizados, enquanto o do Solr 9.11 tinha 16 GB de RAM e vetores densos. Não é possível atribuir o ganho somente à versão. Os caches não foram controlados, e uma consulta aleatória de aquecimento foi executada em cada servidor.

## Mediana do tempo HTTP total

Inclui consulta principal, ortografia e rede; não inclui geração do embedding ou processamento do VuFind. Valores em ms, primeira / repetição.

| Busca | Parser | Solr 9.11 | Solr 10.1 |
|---|---|---|---|
| Semântica | `knn` | 1356.62 / 734.85 | 872.47 / 734.51 |
| Semântica | `vectorSimilarity` | 1001.72 / 729.94 | 761.33 / 732.02 |
| Híbrida | `knn` | 793.21 / 749.05 | 797.42 / 745.38 |
| Híbrida | `vectorSimilarity` | 749.47 / 746.72 | 743.82 / 743.70 |

[Comparação com a rodada anterior de 22 segmentos](comparacao-22-8-segmentos.md)

## Busca semântica

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 129.47 | 118.00 | 165.90 | 115.00 | 196.00 | 21.11 | 178.00 | 872.93 | 872.47 | 971.76 | 768.98 | 1065.37 | 77.12 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 102.87 | 103.00 | 104.00 | 101.00 | 104.00 | 0.88 | 107.00 | 780.34 | 734.51 | 836.70 | 730.80 | 838.12 | 50.89 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 124.67 | 124.00 | 142.10 | 105.00 | 154.00 | 12.16 | 127.00 | 787.07 | 761.33 | 872.72 | 734.41 | 886.71 | 55.96 | 420.60 | 231.00 | 7.00 | 1261.00 | 9.80 | 10.00 | 7.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 103.27 | 103.00 | 106.30 | 101.00 | 107.00 | 1.53 | 106.00 | 765.68 | 732.02 | 832.45 | 726.20 | 834.28 | 47.21 | 420.60 | 231.00 | 7.00 | 1261.00 | 9.80 | 10.00 | 7.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 1064.00 | 686.00 | 3254.40 | 169.00 | 3372.00 | 1070.39 | 728.00 | 1787.37 | 1356.62 | 4073.72 | 847.74 | 4303.68 | 1131.60 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 102.93 | 102.00 | 107.60 | 98.00 | 109.00 | 2.54 | 105.00 | 760.05 | 734.85 | 834.46 | 728.97 | 836.74 | 44.40 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 606.67 | 373.00 | 2108.90 | 129.00 | 2370.00 | 645.09 | 375.00 | 1250.72 | 1001.72 | 2838.45 | 756.98 | 3102.82 | 677.84 | 423.47 | 237.00 | 7.00 | 1338.00 | 9.80 | 10.00 | 7.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 101.33 | 101.00 | 102.90 | 99.00 | 105.00 | 1.25 | 103.00 | 743.86 | 729.94 | 830.33 | 727.17 | 833.35 | 34.42 | 423.47 | 237.00 | 7.00 | 1338.00 | 9.80 | 10.00 | 7.00 | 10.00 |

- knn, rodada 1: menor mediana do QTime principal em **Solr 10.1** (686.00 ms no 9.11 e 118.00 ms no 10.1).
- knn, rodada 2: menor mediana do QTime principal em **Solr 9.11** (102.00 ms no 9.11 e 103.00 ms no 10.1).
- vectorSimilarity, rodada 1: menor mediana do QTime principal em **Solr 10.1** (373.00 ms no 9.11 e 124.00 ms no 10.1).
- vectorSimilarity, rodada 2: menor mediana do QTime principal em **Solr 9.11** (101.00 ms no 9.11 e 103.00 ms no 10.1).

**Comparação dos parsers na mesma instalação.**

- Solr 9.11, rodada 1: mediana KNN **686.00 ms**, vectorSimilarity **373.00 ms**. Mediana de encontrados: 50.00 e 237.00, respectivamente.
- Solr 9.11, rodada 2: mediana KNN **102.00 ms**, vectorSimilarity **101.00 ms**. Mediana de encontrados: 50.00 e 237.00, respectivamente.
- Solr 10.1, rodada 1: mediana KNN **118.00 ms**, vectorSimilarity **124.00 ms**. Mediana de encontrados: 50.00 e 231.00, respectivamente.
- Solr 10.1, rodada 2: mediana KNN **103.00 ms**, vectorSimilarity **103.00 ms**. Mediana de encontrados: 50.00 e 231.00, respectivamente.

**Consultas sem resultados na primeira execução.** 9.11 / knn: 0, 9.11 / vectorSimilarity: 0, 10.1 / knn: 0, 10.1 / vectorSimilarity: 0.

**Leitura por parser:** compare os tempos junto com os totais recuperados. KNN limita a lista de vizinhos em 50. VectorSimilarity usa o limiar fixo, então pode devolver volumes diferentes ou zero resultados.

[Resumo e consultas individuais](semantic/summary.md)

## Busca híbrida

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 175.47 | 165.00 | 226.80 | 151.00 | 301.00 | 35.41 | 168.00 | 836.31 | 797.42 | 954.38 | 779.63 | 1029.80 | 72.51 | 505.80 | 301.00 | 50.00 | 2420.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 117.00 | 117.00 | 119.00 | 115.00 | 119.00 | 1.32 | 119.00 | 777.61 | 745.38 | 848.93 | 740.47 | 850.18 | 48.66 | 505.80 | 301.00 | 50.00 | 2420.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 109.47 | 116.00 | 118.00 | 15.00 | 118.00 | 25.28 | 118.00 | 769.79 | 743.82 | 846.26 | 642.13 | 847.61 | 58.50 | 595.20 | 385.00 | 126.00 | 2420.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 109.13 | 116.00 | 117.60 | 15.00 | 119.00 | 25.20 | 118.00 | 769.21 | 743.70 | 846.63 | 638.30 | 847.26 | 58.51 | 595.20 | 385.00 | 126.00 | 2420.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 176.67 | 162.00 | 246.90 | 148.00 | 389.00 | 57.72 | 164.00 | 833.96 | 793.21 | 981.37 | 775.74 | 1143.45 | 93.88 | 505.73 | 301.00 | 50.00 | 2419.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 121.20 | 121.00 | 124.00 | 118.00 | 124.00 | 1.83 | 123.00 | 770.45 | 749.05 | 852.46 | 743.71 | 854.11 | 41.45 | 505.73 | 301.00 | 50.00 | 2419.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 114.73 | 120.00 | 128.50 | 20.00 | 132.00 | 25.61 | 122.00 | 763.26 | 749.47 | 857.71 | 651.30 | 862.12 | 52.42 | 596.07 | 383.00 | 126.00 | 2419.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 112.20 | 118.00 | 123.90 | 18.00 | 126.00 | 25.30 | 120.00 | 759.82 | 746.72 | 852.72 | 642.28 | 853.76 | 52.18 | 596.07 | 383.00 | 126.00 | 2419.00 | 10.00 | 10.00 | 10.00 | 10.00 |

- knn, rodada 1: menor mediana do QTime principal em **Solr 9.11** (162.00 ms no 9.11 e 165.00 ms no 10.1).
- knn, rodada 2: menor mediana do QTime principal em **Solr 10.1** (121.00 ms no 9.11 e 117.00 ms no 10.1).
- vectorSimilarity, rodada 1: menor mediana do QTime principal em **Solr 10.1** (120.00 ms no 9.11 e 116.00 ms no 10.1).
- vectorSimilarity, rodada 2: menor mediana do QTime principal em **Solr 10.1** (118.00 ms no 9.11 e 116.00 ms no 10.1).

**Comparação dos parsers na mesma instalação.**

- Solr 9.11, rodada 1: mediana KNN **162.00 ms**, vectorSimilarity **120.00 ms**. Mediana de encontrados: 301.00 e 383.00, respectivamente.
- Solr 9.11, rodada 2: mediana KNN **121.00 ms**, vectorSimilarity **118.00 ms**. Mediana de encontrados: 301.00 e 383.00, respectivamente.
- Solr 10.1, rodada 1: mediana KNN **165.00 ms**, vectorSimilarity **116.00 ms**. Mediana de encontrados: 301.00 e 385.00, respectivamente.
- Solr 10.1, rodada 2: mediana KNN **117.00 ms**, vectorSimilarity **116.00 ms**. Mediana de encontrados: 301.00 e 385.00, respectivamente.

**Consultas sem resultados na primeira execução.** 9.11 / knn: 0, 9.11 / vectorSimilarity: 0, 10.1 / knn: 0, 10.1 / vectorSimilarity: 0.

**Leitura por parser:** compare os tempos junto com os totais recuperados. KNN limita a lista de vizinhos em 50. VectorSimilarity usa o limiar fixo, então pode devolver volumes diferentes ou zero resultados.

[Resumo e consultas individuais](hybrid/summary.md)

## Limitações e interpretação

- RRF é executado no Solr no handler /combined. O payload retorna a contagem combinada. As contagens isoladas das subconsultas e o tempo isolado da fusão não foram expostos; nenhuma chamada extra foi adicionada às buscas.
- O ganho com repetição pode envolver caches de consulta, filtros, páginas do índice e JVM. A ordem fixa entre parsers e modalidades pode influenciar os tempos.
- Os embeddings da API foram reutilizados nos dois Solr. Os modelos de requisição preservam o formato capturado do VuFind e as chamadas auxiliares de ortografia.
- A mesma dimensão e função de similaridade não garantem equivalência do esforço de recuperação entre um índice denso e outro quantizado.
- Para investigar os gargalos, compare primeiro o QTime principal e a contagem de documentos por consulta. Use os snapshots de segmentos e caches para formular hipóteses, sem atribuir causalidade a contadores agregados.
- Para separar o efeito da versão do efeito do índice, um ensaio futuro pode controlar a codificação vetorial, a composição dos segmentos e a ordem dos parsers.
