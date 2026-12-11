# Configurações iniciais dos servidores

Metadados coletados no início do benchmark, após reinício e aquecimento com uma consulta de vetor aleatório em cada servidor.

| Configuração | Solr 9.11 | Solr 10.1 |
|---|---|---|
| Instância | 9.11 | 10.1 |
| Endereço | 100.64.0.6:8983 | 100.64.0.38:8983 |
| Versão Solr | 9.11.0 | 10.1.0 |
| Versão Lucene | 9.12.3 | 10.4.0 |
| Versão Java | 21.0.13.1 21.0.13.1+2-LTS | 21.0.13.1 21.0.13.1+2-LTS |
| Heap máximo | 4 GB | 4 GB |
| Documentos ativos | 6436238 | 6436306 |
| Documentos com vetor | 6436217 | 6436215 |
| Segmentos | 8 | 8 |
| Tamanho do índice | 45.9 GB | 49.16 GB |
| Tipo do campo vetorial | solr.DenseVectorField | solr.ScalarQuantizedDenseVectorField |
| Tamanho de queryResultCache | 512 | 2048 |
| Autowarm queryResultCache | 256 | 32 |

Ambos: core `biblio512`; 4 CPUs disponíveis; campo `vector` indexado e não armazenado; 512 dimensões; similaridade `dot_product`; `filterCache` com 512 entradas e `documentCache` com 16.384 entradas; handler `/combined` disponível.

O tipo do Solr 10.1 é quantizado em 7 bits, com `vectorEncoding=FLOAT32`, `knnAlgorithm=hnsw`, `hnswM=16` e `hnswEfConstruction=100`. Os catálogos diferem em 68 documentos.
