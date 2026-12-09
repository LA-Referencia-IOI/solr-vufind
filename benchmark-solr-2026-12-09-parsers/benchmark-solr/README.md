# Benchmark Solr 9.11 × 10.1 com KNN e VectorSimilarity

Esta execução é independente da rodada anterior. O [relatório consolidado](reports/report.md) separa as duas modalidades. O [relatório de ambiente](reports/environment.md) registra schema, heap, segmentos e cache por bloco.

## Metodologia

- 15 consultas do [prompt](prompt.md), cinco por idioma. Os embeddings da API local têm 512 dimensões, prefixo de consulta do VuFind e norma L2 unitária. O lote foi gerado e salvo antes da medição.
- capture.php usa o SearchRunner, listeners, backends e conector reais do VuFind CLI. O parser é selecionado apenas no processo de captura, e o transporte em memória não envia nada aos servidores. benchmark.py valida e reenvia ao Solr as requisições capturadas.
- A busca semântica usa POST para /solr/biblio/select. A híbrida usa POST JSON para /solr/biblio/combined com RRF k=60. Ambas mantêm o GET auxiliar de ortografia, os filtros e a ordem score desc,id asc. Foram solicitados 10 resultados com offset 0 e sem destaques.
- KNN usa vector, topK=50, earlyTermination=true e efSearchScaleFactor=1.0. VectorSimilarity usa minReturn=0.89 e minTraverse=0.88. O handler combinado não forneceu métricas isoladas de fusão nem contagens por subconsulta.
- Ordem do prompt: A1–A4 semântica, B1–B4 híbrida, em cada grupo KNN primeira e repetição, seguidos de VectorSimilarity primeira e repetição. As duas versões são alternadas dentro de cada bloco e a sequência é repetida. As chamadas HTTP são sequenciais, sem retry e com timeout de socket de 30 s.
- QTime principal, QTime somado e tempo HTTP estão separados. A latência HTTP soma os intervalos monotônicos de cada chamada. Não inclui a geração dos embeddings, processamento do VuFind ou gravação dos relatórios.
- Configurações, schemas e índices foram preservados. Não houve limpeza de caches durante o ensaio. O restart informado pelo operador aconteceu antes da medição. A primeira execução dentro do benchmark não estabelece cache de páginas frio. O hash de IDs foi calculado após as rodadas.

## Reexecutar

Requisitos: Python 3.10+, PHP, VuFind com dependências Composer e configuração browser_only, Docker e a API de embeddings local. Instale Matplotlib em um ambiente virtual para gerar gráficos.

~~~sh
python3 -m pip install -r requirements.txt
python3 benchmark.py --vufind /Users/jesiel/dev/ioi/vufind --output ./nova-execucao
python3 report.py --output ./nova-execucao
~~~

Para usar os mesmos vetores, copie embeddings.json para o diretório de saída antes de iniciar. O script recusa sobrescrever uma execução. Use --mode, --parser, --version ou --block para medir um subconjunto. --skip-corpus pula a verificação paginada de IDs que ocorre após a medição.

Os payloads em requests são ligados às respostas brutas compactadas por SHA-256. Cada modalidade tem CSV e JSON de resultados, summary.csv com estatísticas, oito gráficos SVG e quatro relatórios comparativos. Relatórios por idioma têm apenas cinco observações por grupo.
