// Opens finished pages on a desktop and a phone screen, photographs the top and every photo, and reports what is broken.
//   node tools/import/shots.mjs section/slug [section/slug ...]      (after: npx astro build)   pictures: .import/shots/
// Uses the installed Google Chrome or Microsoft Edge; set PDF_CHROME to the path of another Chromium.
import { chromium } from 'playwright-core';
import { createServer } from 'node:http';
import { mkdir, readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';

const TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.avif': 'image/avif' };
const server = createServer(async (req, res) => {
  let p = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (/[\\/]$/.test(p)) p += 'index.html';
  try { const b = await readFile(join('dist', p)); res.writeHead(200, { 'Content-Type': TYPE[extname(p)] || 'application/octet-stream' }).end(b); }
  catch { res.writeHead(404).end(); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}/`;
const open = async () => {
  if (process.env.PDF_CHROME) return chromium.launch({ executablePath: process.env.PDF_CHROME });
  return chromium.launch({ channel: 'chrome' }).catch(() => chromium.launch({ channel: 'msedge' }));
};
const browser = await open();
await mkdir('.import/shots', { recursive: true });
let bad = 0;
for (const [screen, width, height] of [['desktop', 1280, 860], ['phone', 390, 800]]) {
  const context = await browser.newContext({ viewport: { width, height } });
  for (const url of process.argv.slice(2)) {
    const page = await context.newPage(), faults = [], name = url.split('/').pop();
    page.on('pageerror', (e) => faults.push(e.message));
    const answer = await page.goto(base + url + '/');
    if (!answer.ok()) faults.push('page not found');
    // Photos load and settle as they come into view: go down the page once, slowly, before judging any of them.
    const tall = await page.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < tall; y += 600) { await page.evaluate((y) => scrollTo(0, y), y); await page.waitForTimeout(40); }
    const wide = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    if (wide > 0) faults.push(`page is ${wide} px too wide`);
    const photos = page.locator('.hero-stage img, .split-stage img, .prose img'), n = await photos.count();
    if (!n) faults.push('no photo on the page');
    for (let i = 0; i < n; i++) {
      const p = photos.nth(i);
      if (!(await p.isVisible())) continue; // behind the reading gate
      await p.evaluate((e) => e.scrollIntoView({ block: 'center' })); await page.waitForTimeout(250);
      if (!(await p.evaluate((e) => e.naturalWidth))) faults.push(`photo ${i + 1} does not load`);
      await page.screenshot({ path: `.import/shots/${name}-${screen}-${i + 1}.jpg`, type: 'jpeg', quality: 80 });
    }
    await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(150);
    await page.screenshot({ path: `.import/shots/${name}-${screen}-0.jpg`, type: 'jpeg', quality: 80 });
    if (faults.length) bad++;
    console.log(`${faults.length ? 'FAIL' : 'PASS'} ${url} (${screen}) ${faults.join('; ')}`);
    await page.close();
  }
  await context.close();
}
await browser.close(); server.close();
process.exitCode = bad ? 1 : 0;
