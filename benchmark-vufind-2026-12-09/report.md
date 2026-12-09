# Benchmark pelo VuFind · Solr 9.11 e 10.1

Foram executadas **240 buscas via VuFind**: 240 sucessos, 0 falhas e 0 timeouts. O log forneceu o QTime principal de 240 buscas bem-sucedidas.

Janela de medição HTTP: 2026-12-09T17:16:46.427-03:00 até o início da última busca, 2026-12-09T17:17:28.649-03:00 (Fortaleza).

## Geração dos embeddings no navegador

- Navegador headless 158.0.8127.108; runtime do VuFind em **webgpu**, precisão **q8**.
- Primeira geração: **4130.40 ms** no total, com 3572.60 ms de carga/preparação e 532.30 ms de inferência.
- As 14 seguintes reutilizaram o modelo em memória: mediana de **20.80 ms** por vetor, incluindo **20.50 ms** de inferência no worker.
- Foi gerado um vetor por texto. Todas as buscas receberam o vetor já produzido. Os tempos de geração associados às linhas são um vínculo com a geração original e não uma nova medição por busca.

| Consulta | Idioma | Carga e preparação (ms) | Inferência (ms) | Geração total (ms) | Motor |
|---|---|---|---|---|---|
| pt01 | pt | 3572.60 | 532.30 | 4130.40 | webgpu |
| pt02 | pt | 0.00 | 45.00 | 45.30 | webgpu |
| pt03 | pt | 0.00 | 20.40 | 20.80 | webgpu |
| pt04 | pt | 0.00 | 20.60 | 20.80 | webgpu |
| pt05 | pt | 0.00 | 22.90 | 23.20 | webgpu |
| en01 | en | 0.00 | 131.90 | 131.90 | webgpu |
| en02 | en | 0.00 | 22.10 | 22.40 | webgpu |
| en03 | en | 0.00 | 19.70 | 19.80 | webgpu |
| en04 | en | 0.00 | 20.00 | 20.10 | webgpu |
| en05 | en | 0.00 | 19.20 | 19.40 | webgpu |
| es01 | es | 0.00 | 21.10 | 21.30 | webgpu |
| es02 | es | 0.00 | 21.70 | 21.70 | webgpu |
| es03 | es | 0.00 | 18.70 | 18.80 | webgpu |
| es04 | es | 0.00 | 18.60 | 18.70 | webgpu |
| es05 | es | 0.00 | 20.30 | 20.40 | webgpu |

![Tempos do worker](charts/embeddings.svg)

## Medianas de latência

Cada célula mostra **primeira execução / repetição**. O tempo HTTP mede o POST ao endpoint de painel do VuFind até a leitura integral do fragmento. O QTime principal é extraído da primeira resposta Solr registrada no log para a chamada. O HTTP não inclui inferência nem carregamento da página inicial ou renderização do fragmento pelo navegador.

### Tempo HTTP do VuFind (ms)

| Busca | Parser | Solr 9.11 | Solr 10.1 |
|---|---|---|---|
| Semântica | knn | 294.70 / 131.84 | 183.67 / 143.56 |
| Semântica | vectorSimilarity | 137.05 / 138.44 | 139.84 / 138.75 |
| Híbrida | knn | 163.67 / 149.40 | 174.18 / 155.33 |
| Híbrida | vectorSimilarity | 149.91 / 166.27 | 154.24 / 164.88 |

### QTime principal do Solr (ms)

| Busca | Parser | Solr 9.11 | Solr 10.1 |
|---|---|---|---|
| Semântica | knn | 116.00 / 6.00 | 18.00 / 8.00 |
| Semântica | vectorSimilarity | 10.00 / 6.00 | 9.00 / 7.00 |
| Híbrida | knn | 29.00 / 18.00 | 33.00 / 19.00 |
| Híbrida | vectorSimilarity | 17.00 / 18.00 | 21.00 / 20.00 |

[Estatísticas e consultas individuais, semântica](semantic.md)

![Latência semântica](charts/semantic.svg)

[Estatísticas e consultas individuais, híbrida](hybrid.md)

![Latência híbrida](charts/hybrid.svg)

## Verificação complementar na interface Apache

Na [URL de exemplo](http://localhost/vufind/Combined/Results?lookfor=aprendizagem+baseada+em+projetos+no+ensino+m%C3%A9dio), o navegador chegou ao estado **ready** em **6519.90 ms** após o início da navegação. É uma única observação em sessão nova e fora das 240 buscas.

| Painel | HTTP | Tempo até receber o HTML (ms) |
|---|---|---|
| SemanticSearch | 200 | 1116.56 |
| HybridSearch | 200 | 1116.40 |

## Ambiente e interpretação

- **Solr 9.11.0**: heap 2 GB, 223040 documentos, 19 → 19 segmentos; tipo ativo solr.DenseVectorField.
- **Solr 10.1.0**: heap 2 GB, 223040 documentos, 14 → 14 segmentos; tipo ativo solr.ScalarQuantizedDenseVectorField.

Os quatro perfis temporários trocaram somente o endpoint Solr, o parser e o destino do log. As requisições passaram pelo front controller e pelo endpoint real Combined/Result do VuFind em PHP com servidor embutido em loopback. Isso isola a configuração habitual do Apache e evita alternar o ambiente em uso entre consultas. As latências HTTP incluem PHP, VuFind, consulta principal, chamadas auxiliares e renderização do fragmento. O tempo Apache/PHP-FPM da instalação normal não foi medido.

As duas modalidades e as combinações Solr/parser seguem a mesma ordem e os mesmos parâmetros do ensaio direto anterior. O ensaio direto usou embeddings da API local; este usa o worker Q8 do navegador. Diferenças entre ensaios também podem refletir os próprios vetores, o estado dos caches e a estrutura dos índices. Não use a subtração dos dois QTimes para estimar custo puro do VuFind.

Houve uma checagem técnica com texto diferente das 15 consultas. O resultado da primeira geração mostra a experiência de uma sessão nova neste computador e com os assets servidos localmente. As gerações seguintes usam o mesmo worker e não simulam uma nova aba por consulta.

As métricas de carga e inferência foram obtidas do worker e o tempo total de geração foi medido com relógio monotônico. O ganho percentual da repetição usa apenas a latência medida naquela fase. Não se soma o tempo de geração a toda requisição repetida.

Os P95 dos grupos por idioma, com cinco observações, são descritivos. Não foram inferidas contagens de resultados quando o fragmento não as expôs. As buscas rejeitadas ficaram contabilizadas, mas foram excluídas das estatísticas de tempo.
