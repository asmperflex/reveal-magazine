// The PDF engine: prints every /print/<slug>/ page of a finished build to dist/pdf/<slug>.pdf,
// a base64 twin for the mail (.b64), its cover (.jpg), the list to dist/pdf/index.json (read by functions/api/pdf.ts), and removes dist/print/ so it is never published.
//   npm run pdf    (or: REVEAL_PDF=1 astro build && node tools/pdf/make.mjs [dist] [slug ...])
// Uses the installed Google Chrome; set PDF_CHROME to the path of another Chromium.
import { chromium } from 'playwright-core';
import { createServer } from 'node:http';
import { mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { availableParallelism } from 'node:os';
import { extname, join, normalize, resolve } from 'node:path';
import sharp from 'sharp';

const [dir = 'dist', ...only] = process.argv.slice(2);
const root = resolve(dir), out = join(root, 'pdf');
const MAX_MB = 8; // mailboxes refuse heavy attachments
const all = await readdir(join(root, 'print')).catch(() => []);
const slugs = all.filter((s) => !only.length || only.includes(s)).sort();
if (!slugs.length) { console.error('No /print/ pages: build with REVEAL_PDF=1 first.'); process.exit(1); }
await mkdir(out, { recursive: true });

const TYPE = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const server = createServer(async (req, res) => {
  let p = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (p.endsWith('/')) p += 'index.html';
  try {
    let b = await readFile(join(root, p));
    // Chrome stores a JPEG in the PDF as it is but unpacks a WebP: photographs without transparency travel as JPEG.
    if (extname(p) === '.webp' && !(await sharp(b).metadata()).hasAlpha) {
      b = await sharp(b).jpeg({ quality: 84, mozjpeg: true }).toBuffer();
      return res.writeHead(200, { 'Content-Type': 'image/jpeg' }).end(b);
    }
    res.writeHead(200, { 'Content-Type': TYPE[extname(p)] ?? 'application/octet-stream' }).end(b);
  } catch { res.writeHead(404).end(); }
}).listen(0, '127.0.0.1');
await new Promise((r) => server.once('listening', r));
const base = `http://127.0.0.1:${server.address().port}`;

// Runs in the page. A rectangular photograph on the dark cover reads as a pasted box, so its own ground is
// carried out to the edges of the cover band: the outermost pixels are stretched and softened around it.
const bleed = async () => {
  for (const img of document.querySelectorAll('.cover:not(.fit-cover) .shot img')) {
    const box = img.parentElement.getBoundingClientRect(), k = 2;
    const W = Math.round(box.width * k), H = Math.round(box.height * k), iw = img.naturalWidth, ih = img.naturalHeight;
    const probe = new OffscreenCanvas(iw, ih).getContext('2d'); probe.drawImage(img, 0, 0);
    const corners = [[0, 0], [iw - 1, 0], [0, ih - 1], [iw - 1, ih - 1]].map(([x, y]) => [...probe.getImageData(x, y, 1, 1).data]);
    if (corners.some((c) => c[3] < 250)) continue; // a cut-out: it floats
    if (img.closest('.line')) { // side by side, a photograph with a scene behind the product fills its half instead
      const col = [...probe.getImageData(1, 0, 1, ih).data].filter((_, i) => i % 4 === 1);
      if (Math.max(...col) - Math.min(...col) > 60) continue;
    }
    const c = document.createElement('canvas'); c.width = W; c.height = H;
    const g = c.getContext('2d'), s = Math.min((W * (iw / ih > W / H ? 1 : 0.9)) / iw, H / ih), w = iw * s, h = ih * s, x = (W - w) / 2, y = (H - h) / 2;
    // White studio paper: one flat ground. Anything else: stretch what is there.
    if (corners.every((c) => Math.min(c[0], c[1], c[2]) > 238)) { g.fillStyle = `rgb(${corners[0].slice(0, 3)})`; g.fillRect(0, 0, W, H); }
    else for (const f of ['none', 'blur(6px)']) { // sharp first, so the blur never fades into an empty canvas
      g.filter = f;
      g.drawImage(img, 1, 0, 2, ih, -40, y, x + 80, h); g.drawImage(img, iw - 3, 0, 2, ih, x + w - 40, y, x + 80, h);
      g.drawImage(img, x, y, w, h);
      if (y > 1) { // then the rows above and below, taken from the full width just painted
        g.drawImage(c, 0, y + 4, W, 2, -40, -40, W + 80, y + 44); g.drawImage(c, 0, y + h - 6, W, 2, -40, y + h - 4, W + 80, y + 44);
      }
    }
    g.filter = 'none'; g.drawImage(img, x, y, w, h);
    img.src = c.toDataURL('image/jpeg', 0.86); img.className = 'bled'; await img.decode();
  }
};

const browser = await chromium.launch(process.env.PDF_CHROME ? { executablePath: process.env.PDF_CHROME } : { channel: 'chrome' });
const index = [], problems = [], queue = [...slugs];
const worker = async () => {
  const page = await browser.newPage();
  const bad = [];
  page.on('response', (r) => { if (r.status() >= 400) bad.push(new URL(r.url()).pathname); });
  for (let slug; (slug = queue.shift()); ) {
    bad.length = 0;
    await page.goto(`${base}/print/${slug}/`, { waitUntil: 'load' });
    await page.evaluate(async () => { document.querySelectorAll('img').forEach((i) => (i.loading = 'eager')); await Promise.all([...document.images].map((i) => i.decode().catch(() => {}))); await document.fonts.ready; });
    await page.evaluate(bleed);
    const piece = JSON.parse(await page.locator('#piece').textContent());
    // Links to other pieces lead to the magazine, not to the little server this page is printed from.
    await page.evaluate((site) => document.querySelectorAll('a[href^="/"]').forEach((a) => (a.href = site + a.getAttribute('href'))), piece.site);
    const broken = await page.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).length);
    if (bad.length || broken) problems.push(`${slug}: ${broken} broken images, missing ${bad.join(', ')}`);
    // A fixed date keeps an unchanged piece byte-identical, so a deploy only uploads what changed.
    const pdf = Buffer.from((await page.pdf({ preferCSSPageSize: true, printBackground: true, tagged: true, outline: true })).toString('latin1')
      .replace(/\/(CreationDate|ModDate) \(D:\d{14}/g, '/$1 (D:20260101000000'), 'latin1');
    if (pdf.length > MAX_MB * 1048576) problems.push(`${slug}: ${(pdf.length / 1048576).toFixed(1)} MB, over ${MAX_MB} MB`);
    await writeFile(join(out, `${slug}.pdf`), pdf);
    await writeFile(join(out, `${slug}.b64`), pdf.toString('base64').replace(/.{76}(?=.)/g, '$&\r\n')); // ready to attach (server/smtp.ts)
    await writeFile(join(out, `${slug}.jpg`), await sharp(await page.locator('.cover').screenshot()).resize(480).jpeg({ quality: 82, mozjpeg: true }).toBuffer());
    index.push({ ...piece, kb: Math.round(pdf.length / 1024) });
  }
  await page.close();
};
await Promise.all(Array.from({ length: Math.max(2, availableParallelism()) }, worker));
await browser.close(); server.close();
index.sort((a, b) => a.slug.localeCompare(b.slug));
await writeFile(join(out, 'index.json'), JSON.stringify(Object.fromEntries(index.map((p) => [p.slug, p]))));
if (!process.env.PDF_KEEP_PRINT) await rm(join(root, 'print'), { recursive: true, force: true });
const kb = index.map((p) => p.kb).sort((a, b) => b - a);
console.log(`${index.length} PDFs, ${(kb.reduce((a, b) => a + b, 0) / 1024).toFixed(0)} MB in all, largest ${(kb[0] / 1024).toFixed(1)} MB`);
if (problems.length) { console.error(problems.join('\n')); process.exit(1); }
