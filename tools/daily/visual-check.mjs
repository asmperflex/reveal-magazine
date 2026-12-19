// Visual/format QA for today's pieces on the private preview build (run after `npm run build` with candidates staged).
// For each page and each width (iPhone 390px, desktop 1280px) it fails on:
//   horizontal overflow, a headline taller than 4 lines, broken images, missing fonts, console errors.
// It saves screenshots to qa-shots/ for the human reviewer (uploaded as a workflow artifact).
// Usage: node tools/daily/visual-check.mjs <edition.json>
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';

const edition = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const pieces = [...edition.pieces, ...(edition.device_pages || [])].filter((p) => ['candidate', 'needs-photo', 'approved'].includes(p.status) && p.slug && p.category);
const sites = [['en', 'dist', 4321]];  // English only (Vietnamese edition dropped 2026-12-19)
const servers = sites.map(([, dir, port]) => spawn('python3', ['-m', 'http.server', String(port), '-d', dir], { stdio: 'ignore' }));
await new Promise((r) => setTimeout(r, 1500));
mkdirSync('qa-shots', { recursive: true });
const browser = await chromium.launch();
const problems = [];
const paths = ['/', ...pieces.map((p) => `/${p.category}/${p.slug}/`)];
for (const [lang, , port] of sites) {
  for (const width of [390, 1280]) {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    const errors = [];
    page.on('pageerror', (e) => errors.push(e.message));
    for (const path of paths) {
      const res = await page.goto(`http://localhost:${port}${path}`, { waitUntil: 'networkidle' });
      if (!res || res.status() !== 200) { problems.push(`${lang} ${width}px ${path}: HTTP ${res && res.status()}`); continue; }
      const r = await page.evaluate(async () => {
        await document.fonts.ready;
        const h1 = document.querySelector('h1');
        const lh = h1 ? parseFloat(getComputedStyle(h1).lineHeight) || 1 : 1;
        return {
          overflow: document.documentElement.scrollWidth - window.innerWidth,
          h1Lines: h1 ? Math.round(h1.getBoundingClientRect().height / lh) : 0,
          broken: [...document.images].filter((i) => i.complete && i.naturalWidth === 0 && i.loading !== 'lazy').map((i) => i.src),
          fonts: [...document.fonts].filter((f) => f.status === 'error').map((f) => f.family),
        };
      });
      if (r.overflow > 1) problems.push(`${lang} ${width}px ${path}: page scrolls sideways by ${r.overflow}px`);
      if (path !== '/' && r.h1Lines > 4) problems.push(`${lang} ${width}px ${path}: headline runs to ${r.h1Lines} lines`);
      if (r.broken.length) problems.push(`${lang} ${width}px ${path}: broken images ${r.broken.join(', ')}`);
      if (r.fonts.length) problems.push(`${lang} ${width}px ${path}: fonts failed ${r.fonts.join(', ')}`);
      const name = `${lang}-${width}-${path.replace(/\W+/g, '_') || 'home'}.png`;
      await page.screenshot({ path: `qa-shots/${name}`, fullPage: false });
    }
    for (const e of errors) problems.push(`${lang} ${width}px: script error ${e}`);
    await page.close();
  }
}
await browser.close();
servers.forEach((s) => s.kill());
writeFileSync('qa-shots/report.json', JSON.stringify({ problems }, null, 1));
console.log(problems.length ? problems.join('\n') : `visual QA: ${paths.length} pages x 2 widths clean`);
process.exit(problems.length ? 1 : 0);
