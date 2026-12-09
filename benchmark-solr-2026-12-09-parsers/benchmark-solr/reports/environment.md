# Caracterização das instâncias

| Alvo | Solr | Lucene | JVM | Modo | SO | Arquitetura | CPUs | Heap máx. | Limite Docker (bytes) | NanoCPUs Docker | Início do core | Docs ativos | Com vetor | Excluídos | Segmentos | Bytes do índice | Classe vetorial |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.11 | 9.11.0 | 9.12.3 | 21.0.13.1 21.0.13.1+2-LTS | std | Linux | aarch64 | 10 | 2 GB | 0 | 0 | 2026-12-09T19:53:22.861Z | 223040 | 223039 | 42 | 19 | 3856337527 | solr.DenseVectorField |
| 10.1 | 10.1.0 | 10.4.0 | 21.0.13.1 21.0.13.1+2-LTS | std | Linux | aarch64 | 10 | 2 GB | 0 | 0 | 2026-12-09T19:53:00.997Z | 223040 | 223039 | 9193 | 14 | 4154308688 | solr.ScalarQuantizedDenseVectorField |

Zero no limite Docker indica que não foi configurado um limite explícito por contêiner. As instâncias compartilham o host Docker.
O JSON de ambiente contém dados da JVM, memória, swap quando disponível, imagem e identificação completa do build.
O Solr 10.1 é quantizado em 7 bits. O Solr 9.11 usa o campo denso tradicional. Os parâmetros não expostos pelo schema efetivo
foram mantidos como não informados; não se inferiu a codificação física de segmentos antigos a partir da declaração do schema.

## Solr 9.11

Campo, tipo e similaridade ativos:

~~~json
{
  "field": {
    "name": "vector",
    "type": "knn_vector",
    "indexed": true,
    "stored": false
  },
  "fieldType": {
    "name": "knn_vector",
    "class": "solr.DenseVectorField",
    "vectorDimension": "512",
    "similarityFunction": "dot_product"
  },
  "similarity": {
    "responseHeader": {
      "status": 0,
      "QTime": 3
    },
    "similarity": {
      "class": "org.apache.solr.search.similarities.SchemaSimilarityFactory"
    }
  }
}
~~~

Configuração de cache disponível no Solr:

~~~json
{
  "queryResultMaxDocsCached": 200,
  "filterCache": {
    "autowarmCount": "256",
    "name": "filterCache",
    "size": "512",
    "class": "solr.search.CaffeineCache",
    "initialSize": "512"
  },
  "queryResultCache": {
    "autowarmCount": "256",
    "name": "queryResultCache",
    "size": "512",
    "class": "solr.search.CaffeineCache",
    "initialSize": "512"
  },
  "documentCache": {
    "name": "documentCache",
    "size": "16384",
    "class": "solr.search.CaffeineCache",
    "initialSize": "16384"
  },
  "fieldValueCache": {
    "size": "10000",
    "name": "fieldValueCache",
    "initialSize": "10"
  }
}
~~~

| Snapshot | Docs | Segmentos | Excluídos | Commit |
|---|---|---|---|---|
| A1-after | 223040 | 19 | 42 | segments_23 |
| A1-before | 223040 | 19 | 42 | segments_23 |
| A2-after | 223040 | 19 | 42 | segments_23 |
| A2-before | 223040 | 19 | 42 | segments_23 |
| A3-after | 223040 | 19 | 42 | segments_23 |
| A3-before | 223040 | 19 | 42 | segments_23 |
| A4-after | 223040 | 19 | 42 | segments_23 |
| A4-before | 223040 | 19 | 42 | segments_23 |
| B1-after | 223040 | 19 | 42 | segments_23 |
| B1-before | 223040 | 19 | 42 | segments_23 |
| B2-after | 223040 | 19 | 42 | segments_23 |
| B2-before | 223040 | 19 | 42 | segments_23 |
| B3-after | 223040 | 19 | 42 | segments_23 |
| B3-before | 223040 | 19 | 42 | segments_23 |
| B4-after | 223040 | 19 | 42 | segments_23 |
| B4-before | 223040 | 19 | 42 | segments_23 |

## Solr 10.1

Campo, tipo e similaridade ativos:

~~~json
{
  "field": {
    "name": "vector",
    "type": "knn_vector",
    "indexed": true,
    "stored": false
  },
  "fieldType": {
    "name": "knn_vector",
    "class": "solr.ScalarQuantizedDenseVectorField",
    "knnAlgorithm": "hnsw",
    "bits": "7",
    "hnswEfConstruction": "100",
    "vectorDimension": "512",
    "similarityFunction": "dot_product",
    "vectorEncoding": "FLOAT32",
    "hnswM": "16"
  },
  "similarity": {
    "responseHeader": {
      "status": 0,
      "QTime": 0
    },
    "similarity": {
      "class": "org.apache.solr.search.similarities.SchemaSimilarityFactory"
    }
  }
}
~~~

Configuração de cache disponível no Solr:

~~~json
{
  "queryResultMaxDocsCached": 200,
  "filterCache": {
    "autowarmCount": "256",
    "size": "512",
    "initialSize": "512",
    "class": "solr.search.CaffeineCache",
    "name": "filterCache"
  },
  "queryResultCache": {
    "autowarmCount": "32",
    "size": "2048",
    "initialSize": "512",
    "class": "solr.search.CaffeineCache",
    "name": "queryResultCache"
  },
  "documentCache": {
    "size": "16384",
    "initialSize": "16384",
    "class": "solr.search.CaffeineCache",
    "name": "documentCache"
  },
  "fieldValueCache": {
    "size": "10000",
    "initialSize": "10",
    "name": "fieldValueCache"
  }
}
~~~

| Snapshot | Docs | Segmentos | Excluídos | Commit |
|---|---|---|---|---|
| A1-after | 223040 | 14 | 9193 | segments_22b |
| A1-before | 223040 | 14 | 9193 | segments_22b |
| A2-after | 223040 | 14 | 9193 | segments_22b |
| A2-before | 223040 | 14 | 9193 | segments_22b |
| A3-after | 223040 | 14 | 9193 | segments_22b |
| A3-before | 223040 | 14 | 9193 | segments_22b |
| A4-after | 223040 | 14 | 9193 | segments_22b |
| A4-before | 223040 | 14 | 9193 | segments_22b |
| B1-after | 223040 | 14 | 9193 | segments_22b |
| B1-before | 223040 | 14 | 9193 | segments_22b |
| B2-after | 223040 | 14 | 9193 | segments_22b |
| B2-before | 223040 | 14 | 9193 | segments_22b |
| B3-after | 223040 | 14 | 9193 | segments_22b |
| B3-before | 223040 | 14 | 9193 | segments_22b |
| B4-after | 223040 | 14 | 9193 | segments_22b |
| B4-before | 223040 | 14 | 9193 | segments_22b |

## Contadores de cache por bloco

Os deltas são agregados para o core. Incluem tanto o handler principal quanto a ortografia. Uma linha sem contadores suficientes fica indisponível.

| Solr | Bloco | Cache | Δ hits | Δ lookups | Acertos % | Δ evictions | Tamanho final |
|---|---|---|---|---|---|---|---|
| 9.11 | A1 | queryResultCache | 0 | 30 | 0.00 | 0 | 32 |
| 9.11 | A1 | filterCache | 14 | 15 | 93.33 | 0 | 2 |
| 9.11 | A1 | documentCache | 68 | 150 | 45.33 | 0 | 82 |
| 9.11 | A2 | queryResultCache | 30 | 30 | 100.00 | 0 | 32 |
| 9.11 | A2 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | A2 | documentCache | 150 | 150 | 100.00 | 0 | 82 |
| 9.11 | A3 | queryResultCache | 15 | 30 | 50.00 | 0 | 47 |
| 9.11 | A3 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | A3 | documentCache | 119 | 130 | 91.54 | 0 | 93 |
| 9.11 | A4 | queryResultCache | 30 | 30 | 100.00 | 0 | 47 |
| 9.11 | A4 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | A4 | documentCache | 130 | 130 | 100.00 | 0 | 93 |
| 9.11 | B1 | queryResultCache | 30 | 45 | 66.67 | 0 | 62 |
| 9.11 | B1 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | B1 | documentCache | 406 | 450 | 90.22 | 0 | 137 |
| 9.11 | B2 | queryResultCache | 45 | 45 | 100.00 | 0 | 62 |
| 9.11 | B2 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | B2 | documentCache | 450 | 450 | 100.00 | 0 | 137 |
| 9.11 | B3 | queryResultCache | 45 | 45 | 100.00 | 0 | 62 |
| 9.11 | B3 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | B3 | documentCache | 411 | 414 | 99.28 | 0 | 140 |
| 9.11 | B4 | queryResultCache | 45 | 45 | 100.00 | 0 | 62 |
| 9.11 | B4 | filterCache | 0 | 0 | — | 0 | 2 |
| 9.11 | B4 | documentCache | 414 | 414 | 100.00 | 0 | 140 |
| 10.1 | A1 | queryResultCache | 0 | 30 | 0.00 | 0 | 32.0 |
| 10.1 | A1 | filterCache | 14 | 15 | 93.33 | 0 | 2.0 |
| 10.1 | A1 | documentCache | 67 | 150 | 44.67 | 0 | 83.0 |
| 10.1 | A2 | queryResultCache | 30 | 30 | 100.00 | 0 | 32.0 |
| 10.1 | A2 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | A2 | documentCache | 150 | 150 | 100.00 | 0 | 83.0 |
| 10.1 | A3 | queryResultCache | 15 | 30 | 50.00 | 0 | 47.0 |
| 10.1 | A3 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | A3 | documentCache | 119 | 127 | 93.70 | 0 | 91.0 |
| 10.1 | A4 | queryResultCache | 30 | 30 | 100.00 | 0 | 47.0 |
| 10.1 | A4 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | A4 | documentCache | 127 | 127 | 100.00 | 0 | 91.0 |
| 10.1 | B1 | queryResultCache | 30 | 45 | 66.67 | 0 | 62.0 |
| 10.1 | B1 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | B1 | documentCache | 406 | 450 | 90.22 | 0 | 135.0 |
| 10.1 | B2 | queryResultCache | 45 | 45 | 100.00 | 0 | 62.0 |
| 10.1 | B2 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | B2 | documentCache | 450 | 450 | 100.00 | 0 | 135.0 |
| 10.1 | B3 | queryResultCache | 45 | 45 | 100.00 | 0 | 62.0 |
| 10.1 | B3 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | B3 | documentCache | 406 | 411 | 98.78 | 0 | 140.0 |
| 10.1 | B4 | queryResultCache | 45 | 45 | 100.00 | 0 | 62.0 |
| 10.1 | B4 | filterCache | 0 | 0 | — | 0 | 2.0 |
| 10.1 | B4 | documentCache | 411 | 411 | 100.00 | 0 | 140.0 |

## Equivalência do catálogo

Verificação após a janela cronometrada, ordenando pelo campo id:

| Solr | Quantidade | SHA-256 ou erro |
|---|---|---|
| 9.11 | 223040 | b39ecceb50df5cc24d74ecf63697e6465e6414334a23b4db40a06eff8d201313 |
| 10.1 | 223040 | b39ecceb50df5cc24d74ecf63697e6465e6414334a23b4db40a06eff8d201313 |

Conjunto de IDs idêntico.

Foram coletados snapshots de segmentos e métricas de cache, JVM e índice antes e depois de cada bloco.
Consulte config/solr-*/segments e config/solr-*/metrics. Sem cálculo de hit ratio quando os contadores não são expostos.
O hash de IDs não compara valores dos vetores, que não estão disponíveis como campos armazenados.
