# Benchmark remoto com oito segmentos

Relatórios do teste com os cores `biblio512` dos servidores Solr 9.11 e 10.1, após reinício e uma consulta de aquecimento com vetor aleatório em cada servidor. Ambos tinham 8 segmentos no início.

As [15 consultas](queries.json) foram executadas em português, inglês e espanhol, com busca semântica e híbrida, parsers `knn` e `vectorSimilarity`, duas rodadas e os dois servidores: 240 buscas lógicas e 480 chamadas HTTP. As chamadas foram sequenciais, com timeout de 30 segundos.

Cada vetor de consulta foi gerado antes da medição pela concatenação exata `task: search result | query: ` + texto original, usando o modelo Ollama `embeddinggemma-2:270m` Q8, com 512 dimensões e normalização L2. Os vetores eram idênticos aos da rodada remota anterior. A parte lexical usou o texto original.

Parâmetros: KNN `topK=50`, `earlyTermination=true`, `efSearchScaleFactor=1`; vectorSimilarity `minReturn=0.89`, `minTraverse=0.88`; fusão híbrida RRF `k=60`. O QTime principal e o tempo HTTP foram registrados separadamente. O tempo HTTP inclui a consulta auxiliar de ortografia e a rede, sem incluir geração de embedding ou processamento do VuFind.

O [relatório consolidado](reports/report.md), as [configurações iniciais](reports/environment.md) e a [comparação com a rodada anterior](reports/comparacao-22-8-segmentos.md) apresentam os resultados. O índice do Solr 10.1 tinha 22 segmentos na rodada anterior. Diferenças de cache, reinício, catálogo e configuração impedem atribuir os tempos exclusivamente à mudança de segmentos.

Esta pasta contém somente consultas e documentação. Os dados brutos, vetores, requisições e scripts não estão incluídos.
