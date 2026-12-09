import { readFile, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(import.meta.url)(process.env.BENCH_PLAYWRIGHT
  || '/tmp/vufind-http-benchmark-browser/node_modules/playwright-core');
const executablePath = process.env.BENCH_CHROMIUM
  || '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser';
const origin = process.env.BENCH_ASSET_ORIGIN || 'http://localhost/vufind';
const options = JSON.parse(await readFile(join(here, 'model.json')));
const smoke = process.argv.includes('--smoke');
const rows = smoke ? [{ id: 'probe', text: 'verificação técnica do worker de vetores' }]
  : JSON.parse(await readFile(join(here, 'queries.json')));
const target = join(here, smoke ? 'embedding-probe.json' : 'embeddings.json');
const browser = await chromium.launch({ executablePath, headless: true, args: ['--disable-background-networking'] });
try {
  const page = await browser.newPage();
  const asset = origin + '/browser-embeddings/client.js';
  const res = await page.goto(asset, { waitUntil: 'domcontentloaded' });
  if (!res?.ok()) throw new Error('Arquivo client.js indisponível: ' + res?.status());
  // Warm reuse is allowed within this single visit exactly as on a VuFind results page.
  await page.evaluate(async ({ asset, options }) => {
    const module = await import(asset);
    globalThis.benchEmbedder = module.createEmbedder({ ...options, device: 'auto', precision: 'q8' });
  }, { asset, options });
  const result = { generated_at: new Date().toISOString(), browser: browser.version(),
    application: origin, options, queries: [] };
  for (const row of rows) {
    const query = row.text.trim().normalize('NFC').toLowerCase();
    const data = await page.evaluate(async query => {
      const begin = performance.now();
      const x = await globalThis.benchEmbedder.embed(query);
      return { vector: Array.from(x.vector), device: x.device, precision: x.precision,
        model_load_ms: x.loadMs, inference_ms: x.inferenceMs, generation_ms: performance.now() - begin };
    }, query);
    if (data.vector.length !== 512 || data.vector.some(n => !Number.isFinite(n))) throw new Error('Vetor inválido');
    result.queries.push({ ...row, normalized: query, ...data });
    console.log(row.id, data.device, 'embedding ms', data.generation_ms.toFixed(1));
    await writeFile(target, JSON.stringify(result, null, 2) + '\n');
  }
} finally {
  await browser.close();
}
