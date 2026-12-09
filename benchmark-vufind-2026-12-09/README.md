# Benchmark pelo VuFind com embeddings do navegador

O [relatório](report.md) compara Solr 9.11 e 10.1 em 240 buscas pelo VuFind. Os dados estão em [results.csv](results.csv), [results.json](results.json) e [embeddings.json](embeddings.json). A matriz tem 15 textos, dois Solr, dois parsers, dois modos e duas rodadas. As rodadas seguem a ordem do benchmark direto anterior, com as versões intercaladas dentro de cada bloco.

## Como a medição foi feita

1. Uma sessão nova do Brave, em modo headless, carregou o cliente real de embeddings do VuFind no Apache local. O worker Q8 gerou um vetor por consulta, em sequência. Os campos loadMs e inferenceMs do worker foram preservados, junto com o tempo monotônico completo de cada chamada ao cliente.
2. Foram criados quatro perfis temporários do VuFind, com cópias privadas da configuração local. As diferenças do perfil foram a URL do Solr, o parser e o destino do log. O PHP embutido rodou em loopback, usando o front controller e o tema existentes. A configuração normal do Apache, o VuFind em uso e os arquivos dos índices não foram alterados. O ajuste PGGSSENCMODE da execução temporária evita o erro local de consulta de credenciais do macOS.
3. As buscas cronometradas foram POSTs reais a Combined/Result, um painel por vez. O corpo continha o vetor medido no navegador e os metadados exigidos por browser_only. As chamadas foram sequenciais e o timer cobre até a leitura integral do HTML. O QTime principal, os QTimes auxiliares e o tempo de chamada Solr reportado pelo VuFind foram extraídos somente do delta do log isolado, em sequência de execução.
4. Os vetores foram reutilizados entre versões, parsers e rodadas. O tempo do embedding é uma medição independente e pode ser analisado separadamente do tempo HTTP. Não se trata de 240 inferências, nem de 240 navegações completas da página. Uma sonda anterior com texto fora da amostra confirmou o funcionamento dos quatro perfis.

O endpoint padrão do Apache era http://localhost/vufind, com os assets locais na mesma origem. O benchmark HTTP usou portas temporárias e os Solr locais 8984 e 8983. Nenhuma consulta de busca foi enviada diretamente ao Solr pelo script de medição, que usou as APIs administrativas apenas para confirmar o ambiente.

## Reproduzir

Requer Node, Playwright Core com Chromium/Brave disponível, Python 3.12+, PHP e o checkout do VuFind com os assets do modelo preparados. O relatório usa Matplotlib. Configure BENCH_PLAYWRIGHT com o caminho da instalação de playwright-core e BENCH_CHROMIUM com o executável, caso os caminhos padrão não coincidam. BENCH_ASSET_ORIGIN permite selecionar a origem do cliente do VuFind.

~~~sh
node browser.mjs
python3.12 benchmark.py --vufind ../../vufind --output ./nova-execucao
python3.12 report.py --output ./nova-execucao
~~~

Execute os comandos deste diretório. Antes de gerar novamente embeddings, arquive o arquivo embeddings.json se quiser preservar os tempos originais. Para repetir com os mesmos vetores, pule browser.mjs. O gerador de relatórios não dispara consultas. O script ui-probe.mjs faz uma verificação complementar da página de exemplo, fora da matriz.
