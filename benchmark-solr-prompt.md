# Benchmark de desempenho: Solr 9.11 vs. Solr 10.1

## 1. Objetivo

Este é um benchmark novo, independente do ensaio anterior. Use as 15 consultas da seção 4 e gere os embeddings para esse conjunto. Preserve os resultados anteriores e grave esta execução em um diretório próprio.

Realizar um benchmark comparativo de desempenho entre o Apache Solr 9.11 e o Apache Solr 10.1, utilizando os query parsers `knn` e `vectorSimilarity` em consultas em português, inglês e espanhol.

O benchmark possui dois objetivos principais:

- Comparar o desempenho do Solr 9.11 e do Solr 10.1 utilizando o mesmo query parser.
- Comparar o desempenho dos query parsers `knn` e `vectorSimilarity` utilizando a mesma versão do Solr.

Em ambos os casos, avaliar:

- O tempo de resposta na primeira execução das consultas.
- O tempo de resposta na execução repetida das mesmas consultas.
- A quantidade de documentos encontrados e efetivamente retornados.
- A estabilidade dos tempos de resposta.
- A ocorrência de erros e timeouts.
- A possível influência das configurações dos ambientes sobre os resultados.

As buscas semântica e híbrida deverão ser avaliadas de maneira independente, constituindo dois grupos distintos de experimentos.

**Não é objetivo deste benchmark comparar o desempenho da busca semântica com o desempenho da busca híbrida.**

Todas as análises, tabelas, gráficos, métricas consolidadas, rankings e conclusões deverão respeitar essa separação.

A prioridade deste benchmark é avaliar a velocidade de resposta das consultas, e não o desempenho da indexação ou a qualidade da relevância dos resultados.

## 2. Análise da implementação atual do VuFind

Use o core `biblio` no Solr 9.11 em `http://127.0.0.1:8984/solr` e no Solr 10.1 em `http://127.0.0.1:8983/solr`. Confirme as versões nas APIs administrativas antes de executar as consultas.

Antes de executar os testes, analise o código-fonte e as configurações atuais do VuFind para compreender como as buscas semântica e híbrida são implementadas.

Identifique:

- Como o VuFind constrói e envia as consultas ao Solr.
- Os request handlers utilizados.
- Os campos vetoriais consultados.
- Os query parsers utilizados.
- Os parâmetros e filtros aplicados.
- A quantidade de documentos solicitados.
- Os parâmetros de paginação.
- As estratégias de ordenação.
- A estratégia utilizada para combinar os resultados da busca léxica e vetorial na busca híbrida.
- A existência de múltiplas requisições ao Solr para uma mesma busca.
- Os endpoints, collections ou cores correspondentes ao Solr 9.11 e ao Solr 10.1.

Reproduza fielmente a estrutura das consultas realizadas pelo VuFind.

As consultas deverão ser enviadas diretamente ao Solr, sem passar pela interface ou pelo backend do VuFind, evitando que o tempo de processamento do VuFind interfira nas métricas.

Caso a busca híbrida envolva processamento ou combinação de resultados no VuFind, reproduza essa lógica no script do benchmark, registrando separadamente o tempo de processamento do Solr e o tempo necessário para combinar os resultados.

As únicas alterações na estrutura das consultas deverão ser aquelas estritamente necessárias para:

- Alternar entre os parsers `knn` e `vectorSimilarity`.
- Aplicar `topK=50` nas consultas com `knn`.
- Garantir a compatibilidade com cada versão do Solr.

Documente todas as alterações necessárias.

Não modifique o código-fonte nem as configurações do VuFind.

## 3. Caracterização e documentação dos ambientes

Antes de iniciar o benchmark, colete e documente detalhadamente as configurações efetivamente utilizadas nos dois ambientes Solr.

Sempre que possível, utilize as APIs administrativas do Solr, métricas da JVM, informações dos containers e arquivos de configuração para confirmar os valores em execução.

Não presuma que os valores definidos nos arquivos de configuração correspondem necessariamente aos valores efetivamente utilizados.

### 3.1. Versões e infraestrutura

Documente para cada ambiente:

- Versão completa do Apache Solr, incluindo build ou SNAPSHOT, quando aplicável.
- Versão do Apache Lucene.
- Versão e distribuição do Java.
- Sistema operacional.
- Arquitetura e modelo do processador.
- Quantidade de CPUs e núcleos disponíveis.
- Quantidade total de memória RAM.
- Quantidade de memória disponível.
- Existência e utilização de swap.
- Tipo de armazenamento, quando identificável.
- Ambiente de execução: Docker, instalação nativa ou outro.
- Imagem Docker utilizada, quando aplicável.
- Limites de CPU e memória dos containers.
- Modo de execução: standalone ou SolrCloud.
- Quantidade de shards e réplicas, quando aplicável.
- Tempo de atividade do servidor Solr.

### 3.2. Configurações da JVM

Documente:

- Heap inicial (`-Xms`).
- Heap máximo (`-Xmx`).
- Heap efetivamente utilizado.
- Heap disponível.
- Garbage Collector utilizado.
- Parâmetros adicionais da JVM.
- Uso de memória não heap.
- Configurações relevantes de memória direta.
- Quantidade e duração das operações de Garbage Collection.
- Demais configurações relevantes para o desempenho das consultas.

Registre as métricas disponíveis antes e depois de cada grupo de experimentos.

### 3.3. Configuração do campo vetorial

Identifique e documente a configuração completa do campo `vector` e do seu `fieldType` `knn_vector` utilizado em cada versão do Solr.

Registre, quando aplicável:

- Nome do campo.
- Nome do tipo do campo.
- Classe do campo vetorial.
- `vectorDimension`.
- `similarityFunction`.
- `vectorEncoding`.
- `knnAlgorithm`.
- `hnswM`.
- `hnswEfConstruction`.
- `bits`.
- Estratégia de quantização.
- Configurações adicionais de quantização.
- `indexed`.
- `stored`.
- `multiValued`.
- `required`.
- Demais parâmetros relacionados à indexação e recuperação vetorial.

Inclua no relatório a declaração completa do campo e do tipo do campo, em XML ou JSON, para cada versão do Solr.

Diferencie:

- Parâmetros explicitamente configurados.
- Valores padrão utilizados pela versão.
- Parâmetros não suportados pela versão.
- Informações que não puderam ser identificadas.

Identifique diferenças entre as configurações vetoriais dos dois ambientes, especialmente aquelas relacionadas ao algoritmo HNSW, à representação dos vetores e à quantização.

Explique como essas diferenças podem influenciar o desempenho das consultas.

Não altere as configurações dos campos vetoriais.

### 3.4. Características dos índices

Documente para cada core ou collection:

- Nome do core ou collection.
- Quantidade total de documentos ativos.
- Quantidade de documentos excluídos.
- Quantidade de documentos com vetores indexados, quando possível.
- Tamanho total do índice em disco.
- Quantidade de segmentos.
- Tamanho de cada segmento.
- Quantidade de documentos por segmento.
- Quantidade de documentos excluídos por segmento.
- Versão do Lucene utilizada na criação dos segmentos, quando disponível.
- Codec utilizado, quando identificável.
- Configuração de Merge Policy.
- Configuração de Merge Scheduler.
- Existência de operações de merge em andamento.
- Existência de operações de indexação em andamento.

Registre a quantidade de segmentos antes e depois de cada grupo de experimentos.

Identifique eventuais alterações na estrutura dos índices durante o benchmark e documente seus possíveis impactos.

Verifique, sempre que possível, se os dois índices possuem conjuntos de documentos equivalentes.

### 3.5. Configurações de cache

Documente:

- Configuração do `filterCache`.
- Configuração do `queryResultCache`.
- Configuração do `documentCache`.
- Outros caches relevantes.
- Classe de implementação de cada cache.
- Tamanho máximo.
- Tamanho atual.
- Configurações de autowarming.
- Hits.
- Misses.
- Hit ratio.
- Evictions.
- Demais métricas disponíveis.

Colete as métricas dos caches antes e depois de cada bloco de execução.

O objetivo é identificar possíveis relações entre a utilização dos caches e as diferenças de desempenho entre a primeira execução e as consultas repetidas.

Não limpe nem altere os caches.

### 3.6. Configurações de busca

Documente:

- Request handlers utilizados.
- Query parsers disponíveis.
- Parâmetros padrão dos request handlers.
- Configurações de timeout.
- Configurações de similaridade da busca léxica, como BM25.
- Configurações relevantes do `solrconfig.xml`.
- Configurações relacionadas à execução das consultas vetoriais.
- Demais parâmetros que possam influenciar o desempenho das consultas.

### 3.7. Comparativo das configurações

Crie uma tabela comparativa das configurações dos dois ambientes.

Utilize uma estrutura semelhante à seguinte:

| Configuração | Solr 9.11 | Solr 10.1 |
|---|---|---|
| Versão completa do Solr | | |
| Versão do Lucene | | |
| Versão do Java | | |
| CPUs disponíveis | | |
| Memória RAM | | |
| Heap inicial | | |
| Heap máximo | | |
| Garbage Collector | | |
| Quantidade de documentos | | |
| Documentos com vetores | | |
| Tamanho do índice | | |
| Quantidade de segmentos | | |
| Classe do campo vetorial | | |
| Dimensão dos vetores | | |
| Função de similaridade | | |
| Codificação dos vetores | | |
| Algoritmo vetorial | | |
| hnswM | | |
| hnswEfConstruction | | |
| Quantização | | |
| bits | | |
| filterCache | | |
| queryResultCache | | |
| documentCache | | |

Acrescente outras configurações relevantes identificadas durante a análise.

Destaque as diferenças que possam influenciar os resultados.

Caso alguma informação não esteja disponível, registre-a como não disponível. Não invente valores.

Não modifique os ambientes para torná-los equivalentes.

## 4. Conjunto de consultas

Utilize exatamente as 15 consultas textuais abaixo, distribuídas em cinco tópicos, com versões equivalentes em português, inglês e espanhol.

Não altere, substitua ou acrescente consultas.

```json
[
  {"id":"pt01","language":"pt","text":"aprendizagem baseada em projetos no ensino médio"},
  {"id":"pt02","language":"pt","text":"habitação social e segregação urbana nas metrópoles brasileiras"},
  {"id":"pt03","language":"pt","text":"ciência aberta"},
  {"id":"pt04","language":"pt","text":"alfabetização no ensino fundamental"},
  {"id":"pt05","language":"pt","text":"restauração florestal no bioma amazônico"},

  {"id":"en01","language":"en","text":"project-based learning in high school"},
  {"id":"en02","language":"en","text":"social housing and urban segregation in Brazilian metropolitan areas"},
  {"id":"en03","language":"en","text":"open science"},
  {"id":"en04","language":"en","text":"literacy in elementary education"},
  {"id":"en05","language":"en","text":"forest restoration in the Amazon biome"},

  {"id":"es01","language":"es","text":"aprendizaje basado en proyectos en la educación secundaria"},
  {"id":"es02","language":"es","text":"vivienda social y segregación urbana en las metrópolis brasileñas"},
  {"id":"es03","language":"es","text":"ciencia abierta"},
  {"id":"es04","language":"es","text":"alfabetización en la educación primaria"},
  {"id":"es05","language":"es","text":"restauración forestal en el bioma amazónico"}
]
```

Cada consulta deverá ser executada:

- Nas duas versões do Solr.
- Com os dois query parsers.
- Nas duas modalidades de busca.
- Em duas rodadas: primeira execução e repetição.

Preserve os identificadores das consultas para permitir comparações individuais entre os resultados.

## 5. Geração dos embeddings

Utilize a API local de embeddings para gerar os vetores das consultas.

Configurações:

- Endpoint: `http://127.0.0.1:8000/v1/embeddings`
- Modelo: `google/embeddinggemma-2`
- Dimensões: `512`
- Entrada: prefixo `task: search result | query: ` seguido do texto normalizado pelo VuFind.

Exemplo de requisição:

```bash
curl -fsS http://127.0.0.1:8000/v1/embeddings \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "google/embeddinggemma-2",
    "input": ["task: search result | query: ciencia abierta", "task: search result | query: datos públicos"],
    "dimensions": 512
  }'
```

Gere os embeddings das 15 consultas antes de iniciar o benchmark, preferencialmente em lote.

Armazene os vetores localmente e valide:

- A correspondência entre cada consulta e seu vetor.
- A quantidade de dimensões.
- A ausência de valores inválidos.
- A compatibilidade com os campos vetoriais dos índices.
- A compatibilidade do modelo de embeddings com os vetores previamente indexados, quando essa informação estiver disponível.

Utilize exatamente os mesmos vetores em todas as versões, modalidades, parsers e rodadas.

Não gere novamente os embeddings durante o benchmark.

Não normalize, quantize ou transforme os vetores de maneira diferente entre os ambientes.

O tempo de geração dos embeddings não deverá ser contabilizado no tempo de resposta do Solr.

## 6. Configuração das consultas vetoriais

Use os parâmetros observados em `local/config/vufind/embedding.ini`, os limites dos painéis em `local/config/vufind/combined.ini` e a estrutura gerada pelos backends do VuFind. Confirme esses parâmetros e a compatibilidade com as duas instâncias antes de medir. Registre qualquer divergência ou incompatibilidade em vez de ajustar valores silenciosamente.

| Parâmetro | Semântica | Híbrida |
|---|---|---|
| Core e campo vetorial | `biblio`, campo `vector` do tipo `knn_vector` | `biblio`, campo `vector` do tipo `knn_vector` |
| Request handler principal | `POST /solr/biblio/select`, formulário URL-encoded | `POST /solr/biblio/combined`, corpo JSON |
| Paginação | `rows=10`, `start=0` | `limit=10`, `offset=0` |
| Ordenação enviada | `score desc,id asc` | `score desc,id asc` |
| Destaques | `hl=false` | `hl=false` |
| Combinação | — | Consulta léxica padrão AllFields (eDisMax) + consulta vetorial, RRF com `combiner.rrf.k=60` |

O campo vetorial está configurado como não multivalorado. Use dimensão 512 e `dot_product`. Envie os mesmos vetores de norma L2 unitária a todos os cenários, com uma única normalização antes da medição. Preserve os filtros padrão, os parâmetros do handler e as chamadas auxiliares geradas pelo VuFind. Não selecione facetas adicionais.

### 6.1. Query parser knn

Utilize `topK=50`, `earlyTermination=true` e `efSearchScaleFactor=1.0` nas buscas semânticas e híbridas, nas duas versões. Preserve a representação de cada handler. Na semântica, use o parser local em `q`; na híbrida, use os parâmetros equivalentes no nó `knn` da subconsulta vetorial JSON.

Exemplo da consulta semântica:

```text
{!knn f=vector topK=50 earlyTermination=true efSearchScaleFactor=1.0}[VECTOR]
```

Documente todos os parâmetros adicionais utilizados pelo parser, incluindo filtros e parâmetros de exploração do grafo, quando aplicáveis.

### 6.2. Query parser vectorSimilarity

Utilize o parser `vectorSimilarity`, preservando, tanto quanto possível, a estrutura das consultas realizadas com `knn`.

Fixe `minReturn=0.89` e `minTraverse=0.88` para todas as consultas e versões, conforme `min_score` e `min_traverse` no VuFind. Na híbrida, use os mesmos valores no nó `vectorSimilarity` da subconsulta vetorial JSON.

Exemplo da consulta semântica:

```text
{!vectorSimilarity f=vector minReturn=0.89 minTraverse=0.88}[VECTOR]
```

Não ajuste os limiares individualmente para cada consulta ou versão.

Não utilize as consultas oficiais do benchmark para calibrar os limiares antes da primeira execução.

Caso seja necessário realizar testes preliminares de compatibilidade, utilize consultas diferentes das 15 consultas oficiais e documente esses testes.

Considere que os parsers possuem comportamentos distintos:

- `knn` busca os vizinhos mais próximos até o limite definido por `topK`.
- `vectorSimilarity` recupera documentos de acordo com um limiar de similaridade, sujeito ao comportamento do algoritmo de busca.

Portanto, não presuma que os dois parsers encontrarão a mesma quantidade de documentos.

As diferenças na quantidade de documentos recuperados deverão ser consideradas na interpretação dos resultados de desempenho.

### 6.3. Compatibilidade entre versões

Verifique se todos os parâmetros utilizados são suportados pelas respectivas versões do Solr.

Não utilize parâmetros exclusivos de uma versão sem documentar essa diferença.

Caso algum parâmetro não seja suportado, utilize uma alternativa equivalente, quando possível, e documente a alteração.

Caso não seja possível reproduzir determinado cenário de maneira tecnicamente válida, registre a incompatibilidade e não apresente resultados artificiais.

### 6.4. Paginação e quantidade de resultados

Mantenha os parâmetros de paginação e a quantidade de documentos solicitados equivalentes dentro de cada modalidade de busca, seguindo a implementação do VuFind.

Diferencie explicitamente:

- `topK`: quantidade de vizinhos solicitados ao parser `knn`.
- `rows`: quantidade máxima de documentos solicitados na resposta.
- `numFound`: quantidade de documentos encontrados, conforme informada pelo Solr.
- Quantidade efetiva de documentos retornados em `response.docs`.

Não confunda a quantidade de documentos encontrados com a quantidade de documentos retornados.

Registre também o indicador `numFoundExact`, quando disponível.

Na busca híbrida, registre separadamente a quantidade de documentos recuperados em cada etapa e a quantidade final após a combinação dos resultados.

## 7. Estratégia e ordem de execução

Organize o benchmark em dois grupos independentes de experimentos:

- Grupo A: busca semântica.
- Grupo B: busca híbrida.

Conclua integralmente o Grupo A antes de iniciar o Grupo B.

Em cada grupo, execute todas as consultas com `knn`, repita essas consultas e, somente depois, execute as mesmas consultas com `vectorSimilarity` e suas respectivas repetições.

### 7.1. Grupo A: busca semântica

#### Bloco A1: knn, primeira execução

Execute as 15 consultas utilizando busca semântica com `knn` e `topK=50`:

- 15 consultas no Solr 9.11.
- 15 consultas no Solr 10.1.

Total: 30 execuções.

#### Bloco A2: knn, execução repetida

Repita integralmente todas as consultas do Bloco A1, preservando os mesmos textos, vetores, parâmetros e ordem de execução.

Total: 30 execuções.

#### Bloco A3: vectorSimilarity, primeira execução

Execute as mesmas 15 consultas utilizando busca semântica com `vectorSimilarity`:

- 15 consultas no Solr 9.11.
- 15 consultas no Solr 10.1.

Total: 30 execuções.

#### Bloco A4: vectorSimilarity, execução repetida

Repita integralmente todas as consultas do Bloco A3, preservando os mesmos textos, vetores, parâmetros e ordem de execução.

Total: 30 execuções.

#### Resumo do Grupo A

| Bloco | Parser | Rodada | Solr 9.11 | Solr 10.1 | Total |
|---|---|---|---:|---:|---:|
| A1 | knn | Primeira | 15 | 15 | 30 |
| A2 | knn | Repetição | 15 | 15 | 30 |
| A3 | vectorSimilarity | Primeira | 15 | 15 | 30 |
| A4 | vectorSimilarity | Repetição | 15 | 15 | 30 |
| Total | | | 60 | 60 | 120 |

### 7.2. Grupo B: busca híbrida

#### Bloco B1: knn, primeira execução

Execute as 15 consultas utilizando busca híbrida com `knn` e `topK=50`:

- 15 consultas no Solr 9.11.
- 15 consultas no Solr 10.1.

Total: 30 execuções.

#### Bloco B2: knn, execução repetida

Repita integralmente todas as consultas do Bloco B1, preservando os mesmos textos, vetores, parâmetros e ordem de execução.

Total: 30 execuções.

#### Bloco B3: vectorSimilarity, primeira execução

Execute as mesmas 15 consultas utilizando busca híbrida com `vectorSimilarity`:

- 15 consultas no Solr 9.11.
- 15 consultas no Solr 10.1.

Total: 30 execuções.

#### Bloco B4: vectorSimilarity, execução repetida

Repita integralmente todas as consultas do Bloco B3, preservando os mesmos textos, vetores, parâmetros e ordem de execução.

Total: 30 execuções.

#### Resumo do Grupo B

| Bloco | Parser | Rodada | Solr 9.11 | Solr 10.1 | Total |
|---|---|---|---:|---:|---:|
| B1 | knn | Primeira | 15 | 15 | 30 |
| B2 | knn | Repetição | 15 | 15 | 30 |
| B3 | vectorSimilarity | Primeira | 15 | 15 | 30 |
| B4 | vectorSimilarity | Repetição | 15 | 15 | 30 |
| Total | | | 60 | 60 | 120 |

### 7.3. Quantidade total de execuções

| Grupo | Solr 9.11 | Solr 10.1 | Total |
|---|---:|---:|---:|
| Busca semântica | 60 | 60 | 120 |
| Busca híbrida | 60 | 60 | 120 |
| Total | 120 | 120 | 240 |

Cada consulta textual deverá ser executada 16 vezes ao longo do benchmark.

Esses totais representam execuções lógicas de busca. Caso uma busca híbrida envolva múltiplas requisições ao Solr, a quantidade de requisições HTTP poderá ser superior.

## 8. Controle das condições do benchmark

Para garantir uma comparação consistente:

- Execute as consultas sequencialmente, sem paralelismo.
- Utilize o mesmo cliente HTTP para ambos os ambientes.
- Utilize a mesma política de reutilização de conexões HTTP.
- Utilize a mesma configuração de timeout.
- Preserve a ordem das consultas entre as rodadas equivalentes.
- Alterne as versões do Solr de maneira consistente dentro de cada bloco, executando a mesma consulta em ambos os ambientes antes de passar para a próxima.
- Utilize os mesmos textos e vetores em todos os cenários.
- Preserve os mesmos parâmetros de busca dentro de cada modalidade, exceto aqueles específicos dos parsers.
- Não realize consultas de aquecimento utilizando os textos oficiais do benchmark.
- Não reinicie os servidores entre os blocos ou grupos.
- Não limpe os caches.
- Não execute operações de commit, optimize, force merge ou reindexação.
- Não altere as configurações dos servidores.
- Evite operações concorrentes que possam interferir no desempenho.
- Registre o horário de início e término de cada bloco.
- Registre erros e timeouts.
- Não repita automaticamente consultas que apresentarem erros ou timeouts.

Sempre que possível, monitore durante os testes:

- Uso de CPU.
- Uso de memória RAM.
- Utilização do heap.
- Garbage Collection.
- Operações de merge.
- Operações de indexação.
- Atividade de disco.
- Métricas dos caches.

Colete as métricas administrativas antes e depois de cada bloco, evitando requisições administrativas concorrentes que possam interferir nas medições.

### 8.1. Primeira execução e consultas repetidas

O objetivo é avaliar a diferença de desempenho entre a primeira execução de uma determinada consulta durante o benchmark e sua repetição.

Não classifique automaticamente a primeira execução como uma execução com cache frio.

Os servidores podem possuir caches previamente preenchidos, e estruturas internas podem estar aquecidas por outras consultas.

Considere também que:

- Os testes com `vectorSimilarity` serão realizados após os testes com `knn`.
- Os testes de busca híbrida serão realizados após os testes de busca semântica.
- Caches do sistema operacional, estruturas vetoriais, segmentos e componentes da JVM poderão estar previamente aquecidos.
- Consultas semanticamente relacionadas poderão compartilhar filtros ou outras estruturas internas.

Documente essas limitações ao interpretar os resultados.

Não atribua automaticamente qualquer redução no tempo de resposta exclusivamente ao cache de consultas do Solr.

## 9. Métricas individuais de cada consulta

Para cada execução, registre:

- Identificador único da execução.
- Identificador da consulta.
- Texto da consulta.
- Idioma.
- Versão completa do Solr.
- Core ou collection.
- Modalidade de busca.
- Query parser.
- Grupo de experimentos.
- Bloco de execução.
- Rodada: primeira execução ou repetição.
- Valor de `topK`, quando aplicável.
- Valor de `minReturn`, quando aplicável.
- Valor de `minTraverse`, quando aplicável.
- Valor de `rows`.
- Valor de `start`.
- `QTime` retornado pelo Solr, em milissegundos.
- Tempo total da requisição HTTP, em milissegundos.
- Quantidade de documentos encontrados (`numFound`).
- Indicador `numFoundExact`, quando disponível.
- Quantidade efetiva de documentos retornados.
- Tamanho da resposta HTTP.
- Status HTTP.
- Data e horário da execução.
- Ocorrência de erros ou timeouts.
- Mensagem de erro, quando aplicável.
- Indicadores de resultados parciais, quando disponíveis.

Utilize um relógio monotônico de alta resolução para medir o tempo total das requisições HTTP.

Armazene também os identificadores e scores dos documentos retornados, quando disponíveis, para permitir auditoria dos resultados.

### 9.1. Métrica principal: QTime

Utilize o `QTime` retornado pelo Solr como principal indicador do tempo de processamento reportado pelo servidor.

Exemplo:

```json
{
  "responseHeader": {
    "status": 0,
    "QTime": 125
  },
  "response": {
    "numFound": 50,
    "start": 0,
    "docs": []
  }
}
```

Nesse exemplo:

- `QTime`: 125 milissegundos.
- `numFound`: 50 documentos encontrados.
- Quantidade efetivamente retornada: quantidade de elementos presentes em `response.docs`.

Não confunda `QTime` com o tempo total da requisição HTTP.

### 9.2. Métrica complementar: tempo HTTP

Registre o tempo total necessário para enviar a requisição e receber integralmente a resposta do Solr.

Essa métrica inclui custos adicionais, como comunicação, transferência e serialização da resposta.

Não inclua:

- Tempo de geração dos embeddings.
- Tempo de preparação dos vetores.
- Tempo de geração dos relatórios.
- Tempo de gravação dos resultados em disco.

### 9.3. Buscas híbridas com múltiplas requisições

Caso a busca híbrida do VuFind envolva múltiplas requisições ao Solr, registre:

- Quantidade de requisições necessárias.
- `QTime` individual de cada requisição.
- Tempo HTTP individual de cada requisição.
- Soma dos valores de `QTime`.
- Tempo total decorrido durante a execução das requisições.
- Tempo de processamento necessário para combinar os resultados, quando aplicável.
- Quantidade de documentos encontrados em cada etapa.
- Quantidade de documentos retornados em cada etapa.
- Quantidade final de documentos após a combinação dos resultados.

Diferencie a soma dos valores de `QTime` do tempo total decorrido.

Não apresente a soma dos valores de `QTime` como se fosse o tempo de uma única requisição.

Caso o VuFind execute requisições internas em paralelo, documente que a execução sequencial adotada pelo benchmark não representa integralmente a latência percebida pelo usuário.

### 9.4. Exemplo de registro individual

Utilize uma estrutura semelhante à seguinte:

```json
{
  "executionId": "A1-solr911-pt01",
  "queryId": "pt01",
  "language": "pt",
  "query": "aprendizagem baseada em projetos no ensino médio",
  "solrVersion": "9.11",
  "searchMode": "semantic",
  "queryParser": "knn",
  "block": "A1",
  "round": "first",
  "topK": 50,
  "minReturn": null,
  "minTraverse": null,
  "rows": 10,
  "start": 0,
  "qTimeMs": null,
  "httpTimeMs": null,
  "numFound": null,
  "numFoundExact": null,
  "returnedDocuments": null,
  "httpStatus": null,
  "success": null,
  "timeout": null,
  "partialResults": null,
  "error": null,
  "timestamp": null
}
```

Os valores acima são apenas um exemplo da estrutura esperada. Preencha os campos com os valores efetivamente obtidos durante o benchmark.

## 10. Análise estatística

Realize todas as análises estatísticas separadamente para a busca semântica e para a busca híbrida.

As comparações entre versões do Solr deverão manter fixos:

- Modalidade de busca.
- Query parser.
- Consulta.
- Rodada de execução.

As comparações entre query parsers deverão manter fixos:

- Modalidade de busca.
- Versão do Solr.
- Consulta.
- Rodada de execução.

Não calcule métricas agregando resultados de busca semântica e híbrida.

### 10.1. Métricas de tempo de resposta

Calcule para cada combinação de versão, parser, idioma e rodada, dentro de cada modalidade:

- Tempo médio.
- Mediana (P50).
- Percentil 95 (P95).
- Tempo mínimo.
- Tempo máximo.
- Desvio padrão.
- Tempo total acumulado.
- Quantidade de execuções bem-sucedidas.
- Quantidade de erros.
- Quantidade de timeouts.
- Quantidade de respostas parciais.

Calcule essas métricas separadamente para o `QTime` e para o tempo total HTTP.

Documente o método utilizado para calcular os percentis e o desvio padrão.

Considere o tamanho reduzido das amostras ao interpretar os resultados, especialmente o P95 das análises por idioma, que possuem apenas cinco consultas por rodada.

### 10.2. Métricas de quantidade de documentos

Calcule:

- Média de documentos encontrados.
- Mediana de documentos encontrados.
- Quantidade mínima de documentos encontrados.
- Quantidade máxima de documentos encontrados.
- Média de documentos efetivamente retornados.
- Mediana de documentos efetivamente retornados.
- Quantidade mínima de documentos retornados.
- Quantidade máxima de documentos retornados.
- Quantidade de consultas sem resultados.

Identifique diferenças relevantes na quantidade de documentos encontrados pelos parsers `knn` e `vectorSimilarity`.

Não considere automaticamente a recuperação de uma quantidade maior de documentos como evidência de maior qualidade ou relevância da busca.

### 10.3. Comparação entre primeira execução e repetição

Calcule, para cada consulta, a variação absoluta e percentual do tempo de resposta entre a primeira execução e sua repetição.

Utilize a seguinte fórmula:

```text
Redução (%) =
    ((tempo_primeira - tempo_repetida) / tempo_primeira) × 100
```

Valores positivos indicam redução do tempo de resposta.

Valores negativos indicam aumento do tempo de resposta.

Caso o tempo inicial seja zero, registre a redução percentual como não aplicável.

Calcule também:

- Redução percentual da média dos tempos.
- Média das reduções percentuais individuais.
- Mediana das reduções percentuais individuais.
- Quantidade de consultas que apresentaram redução de tempo.
- Quantidade de consultas que apresentaram aumento de tempo.
- Quantidade de consultas que mantiveram o mesmo tempo.
- Diferenças na quantidade de documentos encontrados e retornados entre as rodadas.

Diferencie a redução percentual da média dos tempos da média das reduções percentuais individuais.

### 10.4. Comparação entre versões do Solr

Compare individualmente as consultas equivalentes executadas no Solr 9.11 e no Solr 10.1, mantendo fixos a modalidade, o parser e a rodada.

Utilize o Solr 9.11 como referência.

Calcule:

```text
Diferença absoluta (ms) =
    tempo_solr_9_11 - tempo_solr_10_1
```

```text
Redução (%) =
    ((tempo_solr_9_11 - tempo_solr_10_1) / tempo_solr_9_11) × 100
```

```text
Speedup =
    tempo_solr_9_11 / tempo_solr_10_1
```

Valores positivos de redução indicam que o Solr 10.1 foi mais rápido.

Um speedup superior a 1 indica que o Solr 10.1 foi mais rápido.

Registre também:

- Quantidade de consultas em que o Solr 9.11 foi mais rápido.
- Quantidade de consultas em que o Solr 10.1 foi mais rápido.
- Quantidade de empates.
- Diferença na quantidade de documentos encontrados.
- Diferença na quantidade de documentos retornados.

### 10.5. Comparação entre query parsers

Compare individualmente as consultas equivalentes executadas com `knn` e `vectorSimilarity`, mantendo fixos a modalidade, a versão do Solr e a rodada.

Utilize `knn` como referência.

Calcule:

```text
Diferença absoluta (ms) =
    tempo_knn - tempo_vectorSimilarity
```

```text
Redução (%) =
    ((tempo_knn - tempo_vectorSimilarity) / tempo_knn) × 100
```

```text
Speedup =
    tempo_knn / tempo_vectorSimilarity
```

Valores positivos de redução indicam que `vectorSimilarity` foi mais rápido.

Um speedup superior a 1 indica que `vectorSimilarity` foi mais rápido.

Registre também:

- Quantidade de consultas em que `knn` foi mais rápido.
- Quantidade de consultas em que `vectorSimilarity` foi mais rápido.
- Quantidade de empates.
- Diferença na quantidade de documentos encontrados.
- Diferença na quantidade de documentos retornados.

### 10.6. Tratamento de erros e valores atípicos

Não trate erros, timeouts, respostas parciais ou métricas ausentes como tempos iguais a zero.

Não descarte silenciosamente consultas com tempos elevados.

Mantenha todas as execuções nos arquivos de resultados.

Calcule as estatísticas de latência das execuções completas e bem-sucedidas, apresentando separadamente as falhas e respostas parciais.

Para comparações individuais, utilize somente pares de execuções válidas e equivalentes, informando a quantidade de pares considerados.

Caso algum denominador seja zero, registre o cálculo como não aplicável.

Identifique consultas com tempos de resposta significativamente superiores às demais e investigue possíveis causas, sem realizar alterações nos ambientes.

## 11. Estrutura dos relatórios comparativos

Organize os relatórios em duas partes independentes, cada uma contendo quatro análises comparativas.

### Parte I: busca semântica

#### 11.1. Solr 9.11 vs. Solr 10.1 com knn

Compare o desempenho das duas versões utilizando exclusivamente busca semântica com `knn` e `topK=50`.

#### 11.2. Solr 9.11 vs. Solr 10.1 com vectorSimilarity

Compare o desempenho das duas versões utilizando exclusivamente busca semântica com `vectorSimilarity`.

#### 11.3. knn vs. vectorSimilarity no Solr 9.11

Compare o desempenho dos dois query parsers na busca semântica utilizando exclusivamente o Solr 9.11.

#### 11.4. knn vs. vectorSimilarity no Solr 10.1

Compare o desempenho dos dois query parsers na busca semântica utilizando exclusivamente o Solr 10.1.

### Parte II: busca híbrida

#### 11.5. Solr 9.11 vs. Solr 10.1 com knn

Compare o desempenho das duas versões utilizando exclusivamente busca híbrida com `knn` e `topK=50`.

#### 11.6. Solr 9.11 vs. Solr 10.1 com vectorSimilarity

Compare o desempenho das duas versões utilizando exclusivamente busca híbrida com `vectorSimilarity`.

#### 11.7. knn vs. vectorSimilarity no Solr 9.11

Compare o desempenho dos dois query parsers na busca híbrida utilizando exclusivamente o Solr 9.11.

#### 11.8. knn vs. vectorSimilarity no Solr 10.1

Compare o desempenho dos dois query parsers na busca híbrida utilizando exclusivamente o Solr 10.1.

### 11.9. Conteúdo obrigatório de cada análise

Cada uma das oito análises deverá apresentar:

- Descrição do cenário avaliado.
- Configurações relevantes dos ambientes.
- Parâmetros dos query parsers.
- Tabela com os resultados individuais das 15 consultas.
- Tempos da primeira execução.
- Tempos da execução repetida.
- Quantidade de documentos encontrados em cada execução.
- Quantidade de documentos efetivamente retornados em cada execução.
- Diferenças absolutas e percentuais de desempenho.
- Fatores de aceleração (speedup).
- Tabelas consolidadas de métricas estatísticas.
- Resultados agrupados por idioma.
- Gráficos comparativos.
- Análise de erros, timeouts e valores atípicos.
- Conclusão específica do cenário.

Não inclua comparações diretas entre busca semântica e busca híbrida.

### 11.10. Formato das tabelas comparativas

Para as comparações entre versões do Solr, utilize tabelas semelhantes à seguinte:

| Consulta | Idioma | Solr 9.11 primeira (ms) | Solr 10.1 primeira (ms) | Solr 9.11 repetida (ms) | Solr 10.1 repetida (ms) |
|---|---|---:|---:|---:|---:|
| pt01 | PT | | | | |
| pt02 | PT | | | | |
| ... | ... | | | | |
| Média | | | | | |
| Mediana | | | | | |
| P95 | | | | | |

Para as comparações entre query parsers, utilize tabelas semelhantes à seguinte:

| Consulta | Idioma | knn primeira (ms) | vectorSimilarity primeira (ms) | knn repetida (ms) | vectorSimilarity repetida (ms) |
|---|---|---:|---:|---:|---:|
| pt01 | PT | | | | |
| pt02 | PT | | | | |
| ... | ... | | | | |
| Média | | | | | |
| Mediana | | | | | |
| P95 | | | | | |

Crie tabelas equivalentes para:

- `QTime`.
- Tempo total HTTP.
- Quantidade de documentos encontrados.
- Quantidade de documentos efetivamente retornados.
- Redução percentual de tempo.
- Speedup.

Apresente os textos completos das consultas ou disponibilize uma referência clara aos respectivos identificadores.

Utilize tabelas separadas quando necessário para facilitar a leitura.

## 12. Comparativo geral

Ao final do relatório, apresente dois comparativos consolidados independentes.

### 12.1. Comparativo geral da busca semântica

Consolide os resultados dos quatro cenários:

| Versão | Query parser |
|---|---|
| Solr 9.11 | knn |
| Solr 9.11 | vectorSimilarity |
| Solr 10.1 | knn |
| Solr 10.1 | vectorSimilarity |

Apresente tabelas consolidadas separadas para a primeira execução e para a execução repetida.

Identifique:

- Qual versão do Solr apresentou melhor desempenho utilizando `knn`.
- Qual versão do Solr apresentou melhor desempenho utilizando `vectorSimilarity`.
- Qual query parser apresentou melhor desempenho no Solr 9.11.
- Qual query parser apresentou melhor desempenho no Solr 10.1.
- Qual combinação de versão e parser apresentou menor tempo de resposta.
- Qual combinação apresentou maior estabilidade.
- Qual combinação apresentou maior redução de tempo nas consultas repetidas.
- Quais diferenças foram observadas na quantidade de documentos recuperados.
- Se existem diferenças relevantes de desempenho entre os idiomas.
- Quais configurações dos ambientes podem estar associadas às diferenças observadas.

Apresente uma conclusão específica para a busca semântica.

### 12.2. Comparativo geral da busca híbrida

Consolide os resultados dos quatro cenários:

| Versão | Query parser |
|---|---|
| Solr 9.11 | knn |
| Solr 9.11 | vectorSimilarity |
| Solr 10.1 | knn |
| Solr 10.1 | vectorSimilarity |

Apresente tabelas consolidadas separadas para a primeira execução e para a execução repetida.

Identifique:

- Qual versão do Solr apresentou melhor desempenho utilizando `knn`.
- Qual versão do Solr apresentou melhor desempenho utilizando `vectorSimilarity`.
- Qual query parser apresentou melhor desempenho no Solr 9.11.
- Qual query parser apresentou melhor desempenho no Solr 10.1.
- Qual combinação de versão e parser apresentou menor tempo de resposta.
- Qual combinação apresentou maior estabilidade.
- Qual combinação apresentou maior redução de tempo nas consultas repetidas.
- Quais diferenças foram observadas na quantidade de documentos recuperados.
- Se existem diferenças relevantes de desempenho entre os idiomas.
- Quais configurações dos ambientes podem estar associadas às diferenças observadas.

Apresente uma conclusão específica para a busca híbrida.

### 12.3. Métricas consolidadas

Para cada modalidade, apresente separadamente os resultados da primeira execução e da execução repetida, incluindo:

- QTime médio.
- QTime mediano.
- QTime P95.
- QTime mínimo e máximo.
- Desvio padrão do QTime.
- Tempo HTTP médio.
- Tempo HTTP mediano.
- Tempo HTTP P95.
- Tempo HTTP mínimo e máximo.
- Desvio padrão do tempo HTTP.
- Quantidade média de documentos encontrados.
- Quantidade média de documentos retornados.
- Redução percentual média do tempo nas consultas repetidas.
- Quantidade de execuções bem-sucedidas.
- Quantidade de erros e timeouts.

Utilize uma tabela consolidada semelhante à seguinte, separadamente para cada modalidade e rodada:

| Versão | Parser | QTime médio | P50 | P95 | HTTP médio | Média numFound | Média retornados | Falhas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Solr 9.11 | knn | | | | | | | |
| Solr 9.11 | vectorSimilarity | | | | | | | |
| Solr 10.1 | knn | | | | | | | |
| Solr 10.1 | vectorSimilarity | | | | | | | |

Apresente rankings independentes para cada modalidade, considerando:

- Tempo médio.
- Mediana.
- P95.

Apresente rankings separados para a primeira execução e para as consultas repetidas.

Não favoreça cenários com menor latência média obtida à custa de uma quantidade elevada de falhas ou timeouts.

### 12.4. Conclusão geral

Apresente uma síntese das conclusões obtidas nos dois grupos de experimentos, destacando os resultados relativos às versões do Solr e aos query parsers.

Identifique se as conclusões sobre o desempenho das versões e dos parsers são consistentes nos dois grupos.

Diferencie claramente:

- Resultados efetivamente observados.
- Possíveis explicações técnicas.
- Hipóteses que necessitam de experimentos adicionais.

Apresente recomendações para futuras otimizações, priorizando a redução do tempo de resposta das consultas.

Considere especialmente:

- Configurações dos campos vetoriais.
- Configurações do HNSW.
- Quantização dos vetores.
- Quantidade de segmentos.
- Configurações de heap.
- Configurações de cache.
- Escolha do query parser.
- Parâmetros dos query parsers.
- Características dos índices.

Não aplique as otimizações recomendadas.

Não estabeleça um ranking único que combine busca semântica e híbrida.

Não calcule métricas de desempenho agregando as duas modalidades.

Não conclua que uma modalidade de busca é superior à outra.

Não atribua diferenças de desempenho exclusivamente à versão do Solr quando existirem diferenças relevantes nas configurações, infraestrutura ou características dos índices.

Não considere automaticamente o parser mais rápido como o melhor quando houver diferenças significativas na quantidade de documentos recuperados.

## 13. Gráficos comparativos

Gere dois conjuntos independentes de gráficos:

- `charts/semantic/`: gráficos exclusivos da busca semântica.
- `charts/hybrid/`: gráficos exclusivos da busca híbrida.

Para cada modalidade, gere gráficos que permitam visualizar:

- Solr 9.11 vs. Solr 10.1 utilizando `knn`.
- Solr 9.11 vs. Solr 10.1 utilizando `vectorSimilarity`.
- `knn` vs. `vectorSimilarity` no Solr 9.11.
- `knn` vs. `vectorSimilarity` no Solr 10.1.
- Primeira execução vs. execução repetida.
- Tempo médio.
- Mediana.
- P95.
- Desempenho por idioma.
- Tempo individual de cada consulta.
- Distribuição dos tempos de resposta.
- Redução percentual de tempo nas consultas repetidas.
- Quantidade de documentos encontrados.
- Quantidade de documentos efetivamente retornados.
- Relação entre quantidade de documentos encontrados e tempo de resposta.

Utilize gráficos de barras, boxplots, gráficos de dispersão ou outros formatos adequados à análise.

Utilize unidades, escalas, legendas e títulos consistentes.

Identifique claramente os gráficos baseados em `QTime` e aqueles baseados no tempo HTTP.

Caso seja necessário utilizar escala logarítmica devido a grandes diferenças de latência, identifique explicitamente essa escala.

Não gere gráficos comparando diretamente busca semântica e busca híbrida.

## 14. Documentação e entregáveis

Crie um diretório `benchmark-solr` dentro de uma pasta exclusiva desta nova execução, com a estrutura a seguir. Preserve os artefatos do benchmark anterior.

```text
benchmark-solr/
├── README.md
├── benchmark.py
├── requirements.txt
├── queries.json
├── embeddings.json
├── config/
│   ├── benchmark-config.json
│   ├── solr-9.11/
│   │   ├── environment.json
│   │   ├── jvm.json
│   │   ├── schema.json
│   │   ├── solrconfig.json
│   │   ├── segments/
│   │   └── metrics/
│   └── solr-10.1/
│       ├── environment.json
│       ├── jvm.json
│       ├── schema.json
│       ├── solrconfig.json
│       ├── segments/
│       └── metrics/
├── requests/
│   ├── semantic/
│   │   ├── knn/
│   │   └── vectorSimilarity/
│   └── hybrid/
│       ├── knn/
│       └── vectorSimilarity/
├── results/
│   ├── semantic/
│   │   ├── raw/
│   │   ├── results.csv
│   │   ├── results.json
│   │   └── summary.csv
│   └── hybrid/
│       ├── raw/
│       ├── results.csv
│       ├── results.json
│       └── summary.csv
├── charts/
│   ├── semantic/
│   └── hybrid/
└── reports/
    ├── environment.md
    ├── semantic/
    │   ├── 01-knn-solr-comparison.md
    │   ├── 02-vector-similarity-solr-comparison.md
    │   ├── 03-solr-9.11-parser-comparison.md
    │   ├── 04-solr-10.1-parser-comparison.md
    │   └── summary.md
    ├── hybrid/
    │   ├── 01-knn-solr-comparison.md
    │   ├── 02-vector-similarity-solr-comparison.md
    │   ├── 03-solr-9.11-parser-comparison.md
    │   ├── 04-solr-10.1-parser-comparison.md
    │   └── summary.md
    └── report.md
```

A estrutura poderá ser complementada com outros arquivos necessários, preservando a separação entre os resultados das duas modalidades.

### 14.1. README.md

Documente:

- Objetivos do benchmark.
- Metodologia.
- Pré-requisitos.
- Dependências.
- Configuração dos endpoints.
- Parâmetros utilizados.
- Instruções para execução.
- Instruções para reprodução dos resultados.
- Organização dos arquivos.
- Limitações do benchmark.

### 14.2. Script de execução

Implemente um script Python reutilizável para:

- Carregar as configurações.
- Carregar as consultas.
- Gerar ou reutilizar os embeddings.
- Coletar informações dos ambientes.
- Construir as consultas.
- Executar os blocos na ordem definida.
- Medir os tempos.
- Registrar os resultados.
- Calcular as métricas estatísticas.
- Gerar os gráficos.
- Gerar os relatórios.

Permita executar o benchmark completo ou selecionar uma modalidade, versão do Solr, parser ou bloco específico.

A execução padrão deverá seguir integralmente a metodologia definida neste documento.

Registre a configuração efetivamente utilizada em cada execução.

Evite sobrescrever resultados anteriores de maneira silenciosa.

### 14.3. Arquivos de configuração

Armazene:

- Configurações efetivamente utilizadas pelo benchmark.
- Endpoints dos ambientes.
- Cores ou collections.
- Parâmetros dos parsers.
- Configurações de timeout.
- Configurações dos campos vetoriais.
- Informações dos índices.
- Métricas administrativas.
- Informações da JVM.
- Métricas dos caches.
- Informações dos segmentos.

Não armazene credenciais, tokens ou outros segredos.

### 14.4. Arquivos de consultas e requisições

Armazene:

- As 15 consultas textuais em `queries.json`.
- Os embeddings utilizados em `embeddings.json`.
- A estrutura completa das requisições enviadas ao Solr.
- Os parâmetros utilizados em cada cenário.
- A associação entre as requisições e os respectivos resultados.

As informações armazenadas deverão permitir reproduzir exatamente as consultas executadas.

### 14.5. Arquivos de resultados

Mantenha os resultados da busca semântica e da busca híbrida em diretórios separados.

Para cada modalidade, gere:

- `results.csv`: resultados individuais das 120 execuções planejadas.
- `results.json`: resultados completos em formato estruturado.
- `summary.csv`: métricas estatísticas consolidadas.
- `raw/`: respostas originais das requisições e registros de erros.

Caso uma busca envolva múltiplas requisições, mantenha a associação entre a execução lógica e todas as requisições correspondentes.

Registre também as execuções que falharam.

### 14.6. Relatórios

O arquivo `environment.md` deverá apresentar a caracterização detalhada e a comparação das configurações dos ambientes.

Gere quatro relatórios comparativos específicos para a busca semântica e quatro para a busca híbrida.

Gere também:

- `reports/semantic/summary.md`: comparativo geral da busca semântica.
- `reports/hybrid/summary.md`: comparativo geral da busca híbrida.
- `reports/report.md`: relatório completo consolidado.

O relatório completo deverá conter:

1. Objetivos.
2. Metodologia.
3. Caracterização dos ambientes.
4. Comparação das configurações.
5. Conjunto de consultas.
6. Configuração dos query parsers.
7. Resultados da busca semântica.
8. Quatro análises comparativas da busca semântica.
9. Comparativo geral da busca semântica.
10. Resultados da busca híbrida.
11. Quatro análises comparativas da busca híbrida.
12. Comparativo geral da busca híbrida.
13. Limitações do benchmark.
14. Conclusão geral.
15. Recomendações para futuras otimizações.

O relatório consolidado deverá preservar a independência das análises das duas modalidades.

## 15. Restrições

- Não altere o código-fonte do VuFind.
- Não altere as configurações do VuFind.
- Não altere as configurações do Solr.
- Não altere os schemas dos índices.
- Não realize reindexação.
- Não execute operações de commit, optimize ou force merge.
- Não reinicie os servidores.
- Não limpe os caches.
- Não altere o conjunto de consultas.
- Não altere os embeddings entre as execuções.
- Não utilize um valor de `topK` diferente de 50.
- Não ajuste dinamicamente os limiares do `vectorSimilarity`.
- Não inclua o tempo de geração dos embeddings nas métricas do Solr.
- Não simplifique indevidamente as consultas em relação à implementação do VuFind.
- Não execute as consultas do benchmark em paralelo.
- Não invente resultados ou configurações.
- Não descarte silenciosamente erros, timeouts ou resultados desfavoráveis.
- Não compare diretamente o desempenho da busca semântica com o desempenho da busca híbrida.
- Não agregue métricas de desempenho das duas modalidades.
- Não atribua diferenças de desempenho exclusivamente à versão do Solr quando existirem outras diferenças relevantes entre os ambientes.
- Não armazene credenciais ou informações sensíveis nos arquivos gerados.
- Não aplique as otimizações identificadas durante a análise.

## 16. Validação dos resultados

Antes de finalizar o benchmark, valide:

- Se as 15 consultas foram preservadas integralmente.
- Se os embeddings possuem 512 dimensões.
- Se os mesmos embeddings foram utilizados em todos os cenários.
- Se todas as consultas com `knn` utilizaram `topK=50`.
- Se todas as consultas com `vectorSimilarity` utilizaram `minReturn=0.89` e `minTraverse=0.88`.
- Se as buscas solicitaram 10 resultados com deslocamento inicial zero e se a híbrida usou RRF com `k=60`.
- Se as consultas repetidas possuem os mesmos parâmetros das primeiras execuções.
- Se os resultados foram associados à versão correta do Solr.
- Se as 120 execuções planejadas da busca semântica foram registradas.
- Se as 120 execuções planejadas da busca híbrida foram registradas.
- Se todas as 240 execuções planejadas possuem registros, incluindo eventuais falhas ou impedimentos.
- Se os valores de `QTime` correspondem aos valores retornados pelo Solr.
- Se a quantidade de documentos encontrados foi registrada corretamente.
- Se a quantidade de documentos efetivamente retornados foi registrada corretamente.
- Se as métricas estatísticas foram calculadas corretamente.
- Se os resultados dos relatórios correspondem aos arquivos CSV e JSON.
- Se os gráficos correspondem aos resultados efetivamente obtidos.
- Se todas as análises mantêm a separação entre busca semântica e híbrida.

Documente eventuais inconsistências, incompatibilidades ou informações indisponíveis.

Não apresente um cenário não executado como concluído.

## 17. Execução da tarefa

Execute a tarefa na seguinte ordem:

1. Analise a implementação atual das buscas no VuFind.
2. Identifique os ambientes Solr 9.11 e Solr 10.1.
3. Colete e documente as configurações dos ambientes.
4. Verifique a compatibilidade dos query parsers e dos campos vetoriais.
5. Defina e documente os parâmetros do benchmark.
6. Implemente o script de execução.
7. Gere e armazene os embeddings das 15 consultas.
8. Execute todas as buscas semânticas com `knn`.
9. Repita todas as buscas semânticas com `knn`.
10. Execute todas as buscas semânticas com `vectorSimilarity`.
11. Repita todas as buscas semânticas com `vectorSimilarity`.
12. Colete as métricas dos ambientes após o Grupo A.
13. Execute todas as buscas híbridas com `knn`.
14. Repita todas as buscas híbridas com `knn`.
15. Execute todas as buscas híbridas com `vectorSimilarity`.
16. Repita todas as buscas híbridas com `vectorSimilarity`.
17. Colete as métricas dos ambientes após o Grupo B.
18. Valide a integridade dos resultados.
19. Calcule as métricas estatísticas separadamente para cada modalidade.
20. Gere os gráficos.
21. Produza os quatro relatórios comparativos da busca semântica.
22. Produza o comparativo geral da busca semântica.
23. Produza os quatro relatórios comparativos da busca híbrida.
24. Produza o comparativo geral da busca híbrida.
25. Produza o relatório completo consolidado.

Caso exista algum impedimento técnico, documente-o explicitamente e prossiga com os cenários que puderem ser executados com segurança.

Não se limite a propor um plano ou implementar o script. Execute efetivamente o benchmark e apresente os resultados obtidos.

Ao finalizar, apresente um resumo das atividades realizadas, a localização dos arquivos gerados, a quantidade de execuções bem-sucedidas, os erros encontrados e as principais conclusões sobre o desempenho das versões do Solr e dos query parsers, mantendo a separação entre busca semântica e busca híbrida.