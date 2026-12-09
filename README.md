# Solr 10.1.0 para VuFind 11

Ambiente Docker para os cores `biblio`, `authority`, `reserves` e `website`.
Requer Docker Engine e Docker Compose. Execute `./solr.sh start`, `./solr.sh restart` ou `./solr.sh stop`. O serviço fica em `http://localhost:8983/solr`. As variáveis `SOLR_PORT` e `SOLR_HEAP` podem ser ajustadas; o heap padrão é 4 GB. Reserve memória adicional para o cache de páginas do sistema operacional.

Use um número em `SOLR_PORT`. O Compose publica essa porta no host e inicia o Solr na mesma porta dentro do contêiner.

## Migração e índice vetorial

Antes de iniciar a nova versão, faça backup consistente de `volume/solr` com o Solr parado e teste a migração em uma cópia. O Solr 10 consegue ler índices criados pelo Lucene 9, mas não índices criados pelo Lucene 8 ou anteriores. Confirme a origem dos índices e faça a reindexação a partir dos dados originais quando necessário. Não é seguro retornar ao Solr 9 usando índices modificados pelo Solr 10: restaure o backup.

O campo `vector` do core `biblio` usa HNSW com quantização escalar de 7 bits, vetores de entrada FLOAT32 com 512 dimensões e produto escalar. Os vetores de documentos e consultas devem ser normalizados para comprimento unitário. A quantização reduz o conjunto de dados acessado durante a busca, mas conserva também vetores originais e pode alterar a precisão dos resultados; não pressupõe redução de quatro vezes do índice total. Os valores HNSW 16/100 são um ponto de partida, não uma otimização comprovada para este acervo.

A alteração do tipo de vetor não converte segmentos existentes. Para que todo o índice use a quantização, recrie o índice `biblio` e reindexe os documentos **e embeddings** a partir da fonte. Os vetores não são armazenados como campos retornáveis (`stored=false`), portanto não dependa do próprio índice como fonte dos embeddings. Não execute UPGRADEINDEX para recuperar esses vetores. Enquanto houver segmentos antigos, não suponha que eles estejam quantizados. A configuração mantém `luceneMatchVersion=9.11` para evitar alterações inesperadas nos analisadores; qualquer mudança posterior exige avaliação e reindexação.

Para consultas interativas prefira `{!knn f=vector topK=50}` e avalie `topK`, filtros, recall e latência com consultas reais; a aplicação precisa enviar o parser e o vetor, pois o schema não altera suas consultas. `vectorSimilarity` com limites pouco seletivos pode percorrer muitos candidatos. Compare a qualidade dos resultados com o índice anterior e meça tempos de consulta com cache frio e quente antes de implantar. Se necessário, ajuste o heap e a memória disponível para o cache de páginas conforme medições.

Os JARs de `vufind/jars` são copiados para `volume/solr/data/jars` e carregados por `sharedLib`; o Solr 10 removeu `<lib>` de `solrconfig.xml`. Confirme em ambiente de teste que `MarcImporter.jar` e `browse-handler.jar` são compatíveis com Solr 10: mudar o caminho de carregamento não garante compatibilidade binária.

## Verificação

```sh
./solr.sh start
docker logs --tail 100 solr-vufind
curl 'http://localhost:8983/solr/admin/cores?action=STATUS&wt=json'
```

Verifique se os quatro cores carregaram, teste `/browse` e a importação MARC, indexe embeddings de teste normalizados e execute uma busca kNN de 512 dimensões. O script preserva os índices e logs de transação do volume; não os substitui por arquivos de `vufind/`.

Referências: [busca vetorial](https://solr.apache.org/guide/solr/10_1/query-guide/dense-vector-search.html), [mudanças no Solr 10](https://solr.apache.org/guide/solr/10_1/upgrade-notes/major-changes-in-solr-10.html).
