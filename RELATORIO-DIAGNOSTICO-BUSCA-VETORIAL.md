# Diagnóstico de desempenho – busca semântica/híbrida (core `biblio512`)

Data: 2026-12-01 · Solr `http://100.64.0.6:8983/solr` · medições feitas diretamente no Solr (sem VuFind no meio).

## 1. Ambiente observado

| Item | Valor |
|---|---|
| Solr / Lucene | 9.11.0 / 9.12.3, Java 21, `--add-modules=jdk.incubator.vector` ativo (SIMD OK) |
| Máquina | Linux aarch64 (AWS), **4 vCPU, 15,4 GB RAM**, sem swap |
| Heap | 4 GB (≈50 % usado) → sobram ≈11 GB para page cache |
| Core | 6.436.238 docs, 34 segmentos, 0 deletados |
| **Tamanho do índice em disco** | **46,1 GiB** (≈ 4× a RAM livre) |
| Campo vetorial | `knn_vector` = `DenseVectorField`, 512 dims, `dot_product`, float32, **HNSW default** (maxConn=16, beamWidth=100) |
| Vetores (só os floats) | 6,44 M × 512 × 4 B ≈ **13,2 GB** + grafo HNSW |
| RAM física livre na máquina | **≈ 330 MB** (page cache totalmente ocupado) |
| Caches Solr | `queryResultCache` 512 entradas (53 evictions), `filterCache` ok, `documentCache` 4100 |
| Embedding (Ollama `100.64.0.27`) | 1ª chamada **2,2 s** (modelo frio), seguintes 0,15–0,27 s |

## 2. Medições (Solr direto, `rows=20`, vetor real gerado pelo mesmo modelo)

| Consulta | `{!knn topK=100}` | `{!vectorSimilarity minReturn=0.89 minTraverse=0.88}` | Hits do vectorSimilarity |
|---|---|---|---|
| "educação inclusiva" | 6,3 s | **46,9 s** | 4.641 |
| "mudanças climáticas no semiárido" | 6,4 s | 5,1 s | 403 |
| "machine learning diagnosis cancer" | 8,0 s | 14,5 s | 794 |
| "ensino de matemática" | 3,7 s | **35,8 s** | 9.789 |
| mesma consulta repetida | 1 ms (queryResultCache) | 1 ms | – |
| `vectorSimilarity minReturn=0.89` **sem** minTraverse | – | **> 170 s (timeout)** | – |
| `knn topK=10` (após aquecimento) | 5 ms | – | – |

Conclusões das medições:

1. Mesmo o `knn` com topK=100 leva 4–8 s em consulta nova, mas **5 ms** quando o grafo já está em memória (topK=10 logo após) → o gargalo é **I/O de disco / page cache frio**, não CPU.
2. `vectorSimilarity` é pior e **imprevisível**: o custo cresce com o número de vizinhos acima de `minTraverse` (consultas genéricas em português como "ensino de matemática" têm milhares de vizinhos ≥ 0,88 e o Solr percorre todos). Sem `minTraverse` ele explora praticamente o grafo inteiro.
3. Repetições são rápidas só por causa do `queryResultCache`; o usuário real quase sempre faz consultas novas.

## 3. Causas raiz (por ordem de impacto)

1. **Memória insuficiente para o índice vetorial.** O HNSW acessa nós de forma aleatória; cada salto é um page-fault em disco (EBS/NVMe de nuvem, latência de 0,1–1 ms) quando os arquivos `.vec/.vex` (~13 GB+) não cabem no page cache (≈11 GB, compartilhado com os 33 GB restantes do índice textual, stored fields etc.). Com `free ≈ 330 MB` o cache está sendo constantemente disputado.
2. **`vectorSimilarity` com `minTraverse` baixo (0,88) e `minReturn` 0,89**: busca sem limite de resultados; o `topK=100` do `embedding.ini` **não é usado** por esse parser. O threshold fica muito próximo da distribuição de similaridade típica do embeddinggemma → milhares de candidatos.
3. **34 segmentos** → cada segmento tem seu próprio grafo HNSW; a busca é repetida em 34 grafos (mais I/O e mais overhead). Menos segmentos = menos grafos, e grafos maiores e mais eficientes.
4. **Vetores float32 sem quantização**, 512 dims (13 GB). Quanto maior o vetor, menos cabe no cache.
5. **Híbrido (`Hybrid/Backend.php`)**: o ramo vetorial do RRF paga o mesmo custo acima; o tempo total = max(lexical, vetorial) + combiner.
6. **Embedding no caminho crítico** (Ollama, 0,15–2,2 s; frio ao ocioso) e sem cache de embeddings por consulta no VuFind.
7. Secundários: `NRTCachingDirectory` (padrão, sem problema), `queryResultCache` pequeno (512), 4 vCPU compartilhados entre Solr, indexação e (?) outros serviços.

## 4. Recomendações

### 4.1 Imediatas (código VuFind / parâmetros, sem reindexar)

1. **Trocar `query_parser` para `knn`** em `embedding.ini` (já suportado em `SemanticSearch/Backend.php` e `HybridSearch/Backend.php`) e reduzir `topK` (ex.: 50, ou o suficiente para `limit`+margem; `combined_limit=10` no híbrido não precisa de 100). Custo ≈ O(topK·log N), limitado e previsível. Mantenha o corte por `min_score` no pós-processamento ou via `{!frange}`/`fq` se necessário.
2. Se precisar manter `vectorSimilarity`: **`minTraverse` ≈ `minReturn`** (ex.: 0,89/0,89 ou 0,90/0,90), subir os dois (0,92+) e definir timeout (`timeAllowed=3000` + `partialResults`) para nunca travar 40 s+. Observe que sem `minTraverse` a consulta estourou 170 s.
3. **Evitar `fq` pesados junto do knn** (em Solr 9.x os `fq` são pré-filtro do knn; filtros muito seletivos geram busca exata lenta). Para facetas, aplique filtros no ramo lexical/pós-filtro quando possível.
4. **Cache de embeddings** no VuFind (APCu/Redis/arquivo, chave = hash do texto normalizado, TTL longo); `keep_alive` do Ollama (`OLLAMA_KEEP_ALIVE=-1`) e *warm-up* do modelo para eliminar os 2,2 s do primeiro uso; timeout curto com fallback à busca lexical.
5. No híbrido, executar lexical e vetorial **em paralelo** (ou limitar vetorial a `topK` baixo) e usar `timeAllowed` para degradar graciosamente para só lexical.
6. Retornar menos campos (`fl` enxuto, sem `fullrecord` na listagem se não for necessário) e `hl=false` (já feito).

### 4.2 Solr (configuração / schema)

1. **Garantir que o índice vetorial caiba na RAM**: reduzir heap de 4 g para 2–3 g (uso real ≈2 GB; HNSW do Lucene fica off-heap, em mmap) e remover `-XX:+AlwaysPreTouch`/`UseLargePages` se não houver HugePages configuradas (ver `docker-compose.solr-9-11.yml`; as flags G1 aparecem duplicadas por `SOLR_OPTS` + padrão do `solr.in.sh`, inofensivo mas confuso).
2. **`forceMerge`/`optimize` para poucos segmentos** (ex.: `maxSegments=4` ou 1 em janela de manutenção, `.../update?optimize=true&maxSegments=4`). Para novos índices, ajustar `TieredMergePolicy` (`segmentsPerTier` menor, `maxMergedSegmentMB` maior) para menos grafos HNSW.
3. **Aquecer o page cache** após reinício/commit: `firstSearcher`/`newSearcher` com consultas `knn` típicas (em `solrconfig.xml`) e/ou `vmtouch -t` nos arquivos `*.vec *.vex *.vem` do índice. Não aumente `readahead` do disco (acesso aleatório); no AWS verifique IOPS/throughput provisionados do volume (gp3 3000 IOPS é pouco para HNSW frio).
4. **Reindexar o campo vetorial com menor footprint** (requer reindexação):
   - `vectorEncoding="BYTE"` (quantização int8 feita no cliente) → ~4× menor (≈3,3 GB), cabe inteiro em cache; perda de recall pequena com normalização adequada.
   - Reduzir dimensão (Matryoshka: embeddinggemma suporta 256/128 dims) → 512→256 corta pela metade.
   - Ajustar `hnswMaxConnections`/`hnswBeamWidth` (defaults 16/100) conforme recall desejado. Verificar no Ref Guide do 9.11 as opções de quantização escalar do `DenseVectorField` (disponibilidade varia por versão; não verificado aqui).
5. **Core separado só para vetores** (`id` + `vector`, ~14 GB+grafo, ou ~4 GB em BYTE): o page cache deixa de competir com os 46 GB do índice textual; o VuFind faz a busca vetorial neste core e depois busca os documentos por `id` no core principal (ou RRF no próprio PHP). É a mudança estrutural de maior ganho sem trocar hardware.
6. Aumentar `queryResultCache` (size/autowarm) – ajuda só para repetições; efeito marginal.
7. Habilitar/validar nos parâmetros do `knn` (Solr 9.11): `earlyTermination=true` (+ `saturationThreshold`/`patience`) para parar a travessia quando o top-K satura – reduz visitas a nós em índices com muitos segmentos.

### 4.3 Máquina

1. **RAM é o fator decisivo**: para o índice completo, 32–64 GB (ideal: RAM ≥ tamanho dos vetores + grafo + parte quente do índice textual). Alternativa: instância com NVMe local (ex.: família `*d`/`i4g`) – reduz muito a latência de page-fault.
2. Mais vCPUs (8+): o Lucene pesquisa segmentos em paralelo (`executor` de busca) e o SIMD ajuda; hoje 4 vCPU são divididos com indexação e embedding.
3. Isolar o Ollama (`100.64.0.27`) com GPU ou ao menos `keep_alive` e mesma região de rede; medir latência de rede Solr↔VuFind↔Ollama.
4. `vm.swappiness`/`vm.max_map_count` (≥ 262144) e ausência de outros processos consumindo page cache na mesma máquina.

## 5. Plano sugerido (ordem de custo/benefício)

1. `query_parser=knn`, `topK=50` (híbrido: 30–50), `timeAllowed`, cache de embedding e keep-alive do Ollama. **Hoje, sem reindexar.**
2. Heap → 2–3 g; warm-up de page cache (vmtouch + `newSearcher`); `forceMerge` para ≤4 segmentos.
3. Medir novamente (mesmo script: `knn` frio < 1 s é a meta; 5 ms quando quente).
4. Se ainda lento: core vetorial dedicado + vetores BYTE/256 dims, e/ou instância com mais RAM/NVMe.

## 6. Observações de segurança

- `local/config/vufind/embedding.ini` contém uma **chave de API do OpenRouter em texto claro (comentada)**. Revogue-a e remova do repositório/histórico.
- O Solr (`:8983`) está acessível sem autenticação na rede VPN; restrinja o acesso.
