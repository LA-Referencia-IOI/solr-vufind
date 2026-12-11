# Comparação com a rodada anterior · Solr 10.1

Mesmas 15 consultas, vetores idênticos e mesmos parâmetros. A rodada anterior tinha 22 segmentos; esta, 8. Também houve reinício dos servidores e uma consulta KNN de aquecimento com vetor aleatório antes desta rodada. Os caches não foram controlados, portanto não é possível atribuir as diferenças apenas ao número de segmentos.

| Busca | Parser | Rodada | QTime anterior · 22 seg. (ms) | QTime atual · 8 seg. (ms) | HTTP anterior (ms) | HTTP atual (ms) |
|---|---|---:|---:|---:|---:|---:|
| Semântica | `knn` | 1 | 252.00 | 118.00 | 1092.26 | 872.47 |
| Semântica | `knn` | 2 | 103.00 | 103.00 | 739.29 | 734.51 |
| Semântica | `vectorSimilarity` | 1 | 174.00 | 124.00 | 834.45 | 761.33 |
| Semântica | `vectorSimilarity` | 2 | 103.00 | 103.00 | 825.51 | 732.02 |
| Híbrida | `knn` | 1 | 191.00 | 165.00 | 824.97 | 797.42 |
| Híbrida | `knn` | 2 | 119.00 | 117.00 | 746.56 | 745.38 |
| Híbrida | `vectorSimilarity` | 1 | 118.00 | 116.00 | 745.96 | 743.82 |
| Híbrida | `vectorSimilarity` | 2 | 118.00 | 116.00 | 744.98 | 743.70 |
