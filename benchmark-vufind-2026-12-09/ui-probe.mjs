import { writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(import.meta.url)(process.env.BENCH_PLAYWRIGHT
  || '/tmp/vufind-http-benchmark-browser/node_modules/playwright-core');
const browser = await chromium.launch({
  executablePath: process.env.BENCH_CHROMIUM || '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
  headless: true, args: ['--disable-background-networking'],
});
const url = process.env.BENCH_EXAMPLE_URL
  || 'http://localhost/vufind/Combined/Results?lookfor=aprendizagem+baseada+em+projetos+no+ensino+m%C3%A9dio';
try {
  const page = await browser.newPage();
  const panels = [];
  const pending = [];
  page.on('response', response => {
    const target = new URL(response.url());
    if (response.request().method() === 'POST' && target.pathname.endsWith('/Combined/Result')) {
      pending.push(response.finished().then(() => {
        const timing = response.request().timing();
        panels.push({ id: target.searchParams.get('id'), status: response.status(),
          headers_ms: timing.responseStart >= 0 ? timing.responseStart : null,
          total_ms: timing.responseEnd >= 0 ? timing.responseEnd : null });
      }));
    }
  });
  const res = await page.goto(url, { waitUntil: 'domcontentloaded' });
  const pageStatus = res?.status() ?? null;
  let error = null;
  if (res?.ok()) {
    try {
      await page.waitForFunction(() => {
        const e = document.querySelector('[data-vector-status]');
        return e && ['ready','error'].includes(e.dataset.stage);
      }, null, { timeout: 30000 });
    } catch {
      error = 'O indicador não chegou ao estado final dentro do tempo previsto.';
    }
  }
  await Promise.allSettled(pending);
  const stage = await page.locator('[data-vector-status]').getAttribute('data-stage', { timeout: 1500 }).catch(() => null);
  const navigationElapsed = await page.evaluate(() => performance.now());
  const result = { supplemental: true, measured_at: new Date().toISOString(), url,
    page_status: pageStatus, stage, navigation_to_terminal_ms: navigationElapsed,
    panels, error };
  await writeFile(join(here,'ui-probe.json'),JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify(result));
} finally {
  await browser.close();
}
