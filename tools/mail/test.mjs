// End-to-end check of the reading gate and the PDF mail: real functions and a local D1 (wrangler pages dev), a real browser, a stand-in for the SMTP server.
//   REVEAL_PDF=1 REVEAL_MAIL=1 astro build && node tools/pdf/make.mjs && node tools/mail/test.mjs [folder for screenshots]
import { chromium } from 'playwright-core';
import { execFileSync, spawn } from 'node:child_process';
import { createServer } from 'node:net';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import assert from 'node:assert/strict';

const shots = process.argv[2], PORT = 8799, BASE = `http://localhost:${PORT}`, state = mkdtempSync(join(tmpdir(), 'reveal-'));
const inbox = []; let refuse = false;
// The stand-in speaks just enough SMTP, then unpacks the message the way a mail client would.
const open = (raw) => {
  const cut = raw.indexOf('\r\n\r\n'), headers = Object.fromEntries(raw.slice(0, cut).replace(/\r\n[ \t]+/g, ' ').split('\r\n').map((l) => [l.slice(0, l.indexOf(':')), l.slice(l.indexOf(':') + 2)])), body = raw.slice(cut + 4);
  const b = /boundary="([^"]+)"/.exec(headers['Content-Type'])?.[1];
  return b ? { headers, parts: body.split(`--${b}`).slice(1, -1).flatMap((x) => { const q = open(x.replace(/^\r\n/, '')); return q.parts ?? [q]; }) } : { headers, data: Buffer.from(body, 'base64') };
};
const words = (s) => s.replace(/=\?UTF-8\?B\?([^?]*)\?= ?/g, (_, x) => Buffer.from(x, 'base64').toString());
const post = createServer((c) => {
  let buf = '', data = false; const m = { to: [] };
  c.write('220-stand-in\r\n220 ready\r\n'); c.on('error', () => {});
  c.on('data', (d) => {
    buf += d.toString('latin1');
    for (;;) {
      if (data) {
        const end = buf.indexOf('\r\n.\r\n'); if (end < 0) return;
        const { headers, parts } = open(buf.slice(0, end + 2)); buf = buf.slice(end + 5); data = false;
        assert.ok(parts.every((p) => p.data.length)); const by = (t) => parts.find((p) => p.headers['Content-Type'].startsWith(t));
        inbox.push({ ...m, from: headers.From, headers, subject: words(headers.Subject), text: by('text/plain').data.toString(), html: by('text/html').data.toString(), pdf: by('application/pdf') }); c.write('250 queued\r\n'); continue;
      }
      const end = buf.indexOf('\r\n'); if (end < 0) return;
      const l = buf.slice(0, end); buf = buf.slice(end + 2);
      if (/^EHLO/.test(l)) c.write('250-stand-in\r\n250-SIZE 35882577\r\n250 AUTH PLAIN\r\n');
      else if (/^AUTH/.test(l)) { m.auth = Buffer.from(l.slice(11), 'base64').toString(); c.write(refuse ? '535 5.7.8 not accepted\r\n' : '235 ok\r\n'); }
      else if (/^RCPT/.test(l)) { m.to.push(/<(.*)>/.exec(l)[1]); c.write('250 ok\r\n'); }
      else if (l === 'DATA') { data = true; c.write('354 go\r\n'); }
      else if (l === 'QUIT') { c.end('221 bye\r\n'); return; } else c.write('250 ok\r\n');
    }
  });
}).listen(8798);
const env = { ...process.env, SMTP_USER: 'post@example.net', SMTP_HOST: '127.0.0.1', SMTP_PORT: '8798', MAIL_FROM: 'editors@example.com', MAIL_REPLY_TO: 'editors@example.com', MAIL_DAILY_CAP: '20', WRANGLER_SEND_METRICS: 'false' };
execFileSync('node', ['tools/mail/setup.mjs', '--local'], { env, stdio: 'inherit' });
const wr = (a, o) => execFileSync('npx', ['--yes', 'wrangler@4', ...a], { env, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], ...o });
wr(['d1', 'execute', 'reveal-readers', '--local', '--persist-to', state, '--yes', '--file', 'server/schema.sql']);
const sql = (q) => JSON.parse(wr(['d1', 'execute', 'reveal-readers', '--local', '--persist-to', state, '--json', '--command', q]))[0].results;
const dev = spawn('npx', ['--yes', 'wrangler@4', 'pages', 'dev', '--port', PORT, '--persist-to', state, '-b', 'SMTP_PASSWORD=abcd efgh', '-b', 'SMTP_PLAIN=1'], { env, stdio: ['ignore', 'pipe', 'pipe'], detached: true });
let log = ''; dev.stdout.on('data', (d) => (log += d)); dev.stderr.on('data', (d) => (log += d));
let browser, step = 'start';
try {
  for (let i = 0; ; i++) { if (await fetch(BASE).then((r) => r.ok, () => 0)) break; if (i > 60) throw new Error('wrangler did not start'); await new Promise((r) => setTimeout(r, 1000)); }
  const pieces = Object.values(await (await fetch(`${BASE}/pdf/index.json`)).json().catch(() => ({})));
  step = 'the PDFs are locked without a key';
  assert.equal(pieces.length, 0);
  const slug = 'dartzeel-nhb-468', PIECE = `${BASE}/amplification/${slug}/`;
  assert.equal((await fetch(`${BASE}/pdf/${slug}.pdf`, { redirect: 'manual' })).status, 302);
  assert.equal((await fetch(`${BASE}/pdf/${slug}.jpg`)).headers.get('content-type'), 'image/jpeg');

  browser = await chromium.launch(process.env.PDF_CHROME ? { executablePath: process.env.PDF_CHROME } : { channel: 'chrome' });
  const page = await (await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 })).newPage();
  const shot = async (n) => { if (!shots) return; const b = page.locator('.pdfcopy'); await b.scrollIntoViewIfNeeded(); await page.waitForTimeout(700); await page.screenshot({ path: join(shots, `${n}.png`) }); };
  const msg = page.locator('.pdfcopy .msg'), ask = page.locator('.ask-pdf'), go = page.locator('.pdfcopy .go');

  step = 'the gate: the piece is open, its sources closed to a new reader, open for ever once an address is given';
  const visitor = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 }), v = await visitor.newPage();
  const gated = () => v.evaluate(() => [document.documentElement.classList.contains('gated'), !document.querySelector('.held').inert, !!document.querySelector('.pdfcopy').offsetParent]);
  await v.goto(PIECE); assert.deepEqual(await gated(), [true, false, false]);
  const ld = JSON.parse(await v.locator('script[type="application/ld+json"]').first().textContent()); assert.deepEqual([ld.isAccessibleForFree, ld.hasPart.cssSelector], [true, '.held']);
  const free = () => v.evaluate(() => { const held = document.querySelector('.held'), text = [...document.querySelectorAll('.prose>p, .prose>h2, .duel>section h2')]; return [held.querySelectorAll('li').length > 0, [...held.querySelectorAll('h2, p')].map((x) => x.id).join(), text.length > 5 && text.every((x) => x.offsetHeight > 0)]; });
  assert.deepEqual(await free(), [true, 'sources', true]); // everything but the sources can be read
  await v.locator('.gate').scrollIntoViewIfNeeded(); if (shots) await v.screenshot({ path: join(shots, '0-gate.png') });
  await v.click('.toc a[href="#sources"]'); await v.waitForTimeout(900); assert.ok(await v.locator('#sources').isVisible() && await v.locator('#gate-email').isVisible());
  await v.fill('#gate-email', 'nope'); await v.click('.gate .go'); assert.match(await v.locator('.gate .msg').textContent(), /check the email/);
  await v.fill('#gate-email', 'henri@example.com'); await v.keyboard.press('Enter'); await v.waitForFunction(() => !document.documentElement.classList.contains('gated'));
  assert.deepEqual(await gated(), [false, true, true]); assert.equal(inbox.length, 0); // nothing ticked, nothing sent
  assert.match(await v.locator('.pdfcopy .msg').textContent(), /to h•••@example\.com/);
  await v.goto(`${BASE}/amplification/dartzeel-vs-ch-precision/`); assert.deepEqual(await gated(), [false, true, true]);
  await v.click('.ask-pdf'); await v.waitForFunction(() => /On its way to h/.test(document.querySelector('.pdfcopy .msg').textContent)); assert.equal(inbox.pop().to[0], 'henri@example.com');
  assert.equal(sql("SELECT letters FROM readers WHERE email = 'henri@example.com'")[0].letters, 'none');
  await visitor.close();

  step = 'the gate with the box ticked: a letter to confirm'; {
    const c = await browser.newContext(), q = await c.newPage(); await q.goto(`${BASE}/loudspeakers/magico-a5/`);
    await q.fill('#gate-email', 'ines@example.com'); await q.check('.gate [name=letters]'); await q.click('.gate .go'); await q.waitForFunction(() => !document.documentElement.classList.contains('gated'));
    for (let i = 0; i < 30 && !inbox.length; i++) await q.waitForTimeout(100);
    const w = inbox.pop(); assert.equal(w.subject, 'Please confirm: news from Reveal'); assert.match(w.headers['List-Unsubscribe'], /^<https?:.*\/api\/letters\?t=[0-9a-f]{48}>$/); assert.ok(!w.pdf); assert.ok(w.html.includes('Dear reader,') && w.html.includes('With kind regards,'));
    if (shots) writeFileSync(join(shots, 'join.html'), w.html);
    assert.deepEqual(sql("SELECT letters, consent_page FROM readers WHERE email = 'ines@example.com'")[0], { letters: 'pending', consent_page: '/loudspeakers/magico-a5/' });
    step = 'the gate opens even when our own server fails'; await c.clearCookies(); await q.route('**/api/join', (r) => r.fulfill({ status: 503, body: '{"error":"x"}' }));
    await q.goto(PIECE); await q.fill('#gate-email', 'x@example.com'); await q.click('.gate .go'); await q.waitForFunction(() => !document.documentElement.classList.contains('gated'));
    await c.close();
    const nojs = await browser.newContext({ javaScriptEnabled: false }), z = await nojs.newPage(); await z.goto(PIECE); assert.ok(await z.locator('#sources').isVisible()); await nojs.close();
  }

  step = 'first request: the field appears, focused, ready for autofill';
  const pass = () => page.evaluate(() => { document.documentElement.classList.remove('gated'); document.querySelector('.held').inert = false; }); // the gate is checked above
  await page.goto(PIECE); await pass(); await shot('1-closed'); await ask.click();
  assert.equal(await page.evaluate(() => document.activeElement.id + '|' + document.activeElement.autocomplete), 'pdf-email|email');
  assert.equal(await page.locator('.pdfcopy form :is(input:not(.trap), button, a)').count(), 2); // the address and Send, nothing else
  await page.fill('#pdf-email', 'clara@'); await go.click(); assert.match(await msg.textContent(), /check the email/); assert.equal(inbox.length, 0);
  await page.fill('#pdf-email', 'Clara@Example.com'); await shot('2-open'); await go.click();
  await page.waitForFunction(() => /On its way/.test(document.querySelector('.pdfcopy .msg').textContent)); await shot('3-sent');
  assert.match(await msg.textContent(), /c•••@example\.com/);

  step = 'the letter';
  const m = inbox[0];
  assert.deepEqual([m.to, m.auth, m.from], [['clara@example.com'], '\0post@example.net\0abcdefgh', 'Reveal Magazine <editors@example.com>']);
  for (const w of ['Dear reader,', 'With kind regards,', 'Reveal Magazine Team', 'unsubscribe or erase my address', 'Yes, please']) { assert.ok(m.html.includes(w), w); assert.ok(m.text.includes(w), w); }
  assert.ok(!/undefined|\[object/.test(m.html + m.text));
  assert.ok(!m.headers['List-Unsubscribe'] && !/<(img|table|style)|offers/.test(m.html), 'the letter stays plain'); assert.equal(m.html.match(/<a /g).length, 3);
  const link = m.text.match(/the same copy is here \((.*?)\)/)[1], pdf = await fetch(link), file = Buffer.from(await pdf.clone().arrayBuffer());
  assert.ok(m.pdf.data.equals(file), 'the attachment is the PDF, byte for byte'); assert.match(m.pdf.headers['Content-Disposition'], /filename="Reveal - darTZeel NHB-468.*\.pdf"/); assert.match(m.subject, /^The darTZeel NHB-468 piece you asked for$/);
  assert.equal((await fetch(`${BASE}/pdf/${slug}.b64`, { redirect: 'manual' })).status, 302);
  assert.equal(pdf.status, 200); assert.equal(Buffer.from(await pdf.arrayBuffer()).subarray(0, 5).toString(), '%PDF-');
  assert.equal((await fetch(link.replace(slug, 'magico-m9'), { redirect: 'manual' })).status, 302);
  if (shots) writeFileSync(join(shots, 'letter.html'), m.html), writeFileSync(join(shots, 'letter.txt'), m.text);

  step = 'on another piece the reader is remembered: one press';
  await page.goto(`${BASE}/loudspeakers/magico-m9/`); assert.match(await msg.textContent(), /to c•••@example\.com/); await shot('4-returning');
  await ask.click(); await page.waitForFunction(() => /On its way/.test(document.querySelector('.pdfcopy .msg').textContent));
  assert.deepEqual([inbox.length, inbox[1].to[0]], [2, 'clara@example.com']);

  step = 'the list is joined only from the mailbox';
  assert.equal(sql('SELECT * FROM mailing_list').length, 0);
  await page.goto(m.text.match(/Yes, please \((.*?)\)/)[1]); await page.click('[data-do=confirm]'); await page.waitForFunction(() => /Thank you/.test(document.querySelector('[role=status]').textContent));
  const [row] = sql('SELECT * FROM mailing_list'); assert.equal(row.email, 'clara@example.com'); assert.match(sql("SELECT consent_text FROM readers WHERE email = 'clara@example.com'")[0].consent_text, /^News and occasional offers/);

  step = 'one-click unsubscribe, and an old confirmation cannot undo it';
  const t = m.text.match(/\/letters\/#([0-9a-f]{48})/)[1], leave = `${BASE}/api/letters?t=${t}`;
  assert.equal((await fetch(leave, { method: 'POST', body: 'List-Unsubscribe=One-Click', headers: { 'Content-Type': 'application/x-www-form-urlencoded' } })).status, 200);
  const act = (action) => fetch(`${BASE}/api/letters`, { method: 'POST', body: JSON.stringify({ t, action }) });
  assert.equal(sql('SELECT * FROM mailing_list').length, 0); assert.equal((await act('confirm')).status, 410);

  step = 'erase';
  await page.goto(`${BASE}/letters/#${t}`); if (shots) await page.screenshot({ path: join(shots, '5-letters.png') });
  await page.click('[data-do=erase]'); await page.waitForFunction(() => /erased/.test(document.querySelector('[role=status]').textContent));
  assert.deepEqual(sql("SELECT (SELECT COUNT(*) FROM readers WHERE email = 'clara@example.com') + (SELECT COUNT(*) FROM sends WHERE reader_id NOT IN (SELECT id FROM readers)) AS n")[0].n, 0);
  assert.equal((await fetch(link, { redirect: 'manual' })).status, 302);
  await page.goto(PIECE); assert.ok(await page.evaluate(() => document.documentElement.classList.contains('gated'))); await pass(); await ask.click(); assert.equal(await page.locator('#pdf-email').isVisible(), true);

  step = 'refusals: other sites, robots, unknown pieces, a failing mail service, too many requests';
  const request = (b, h = {}) => fetch(`${BASE}/api/pdf`, { method: 'POST', headers: { Origin: BASE, 'Content-Type': 'application/json', ...h }, body: JSON.stringify({ slug, ...b }) });
  const n = inbox.length;
  assert.equal((await request({ email: 'a@example.com' }, { Origin: 'https://evil.example' })).status, 403);
  assert.equal((await request({ email: 'a@example.com', website: 'x' })).status, 200);
  assert.equal((await request({ email: 'a@example.com', slug: 'constructor' })).status, 404);
  assert.equal((await request({ email: 'a@b.com\r\nBcc: c@d.com' })).status, 400);
  assert.equal((await request({})).status, 401);
  refuse = true; assert.equal((await request({ email: 'a@example.com' })).status, 502); refuse = false;
  assert.equal(inbox.length, n);
  for (let i = 0; i < 10; i++) assert.equal((await request({ email: 'a@example.com' })).status, 200);
  assert.equal((await request({ email: 'a@example.com' })).status, 429);
  for (const x of 'bcdefgh') assert.equal((await request({ email: `${x}@example.com` })).status, 200);
  assert.equal((await request({ email: 'k@example.com' })).status, 429);
  assert.equal((await request({ email: 'b@example.com' })).status, 429); // this network's share

  step = 'no page scrolls sideways on a phone';
  await page.setViewportSize({ width: 390, height: 844 });
  for (const u of [PIECE, `${BASE}/amplification/dartzeel-vs-ch-precision/`, `${BASE}/privacy/`]) {
    await page.goto(u); if (await ask.count()) { assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), u); await page.locator('.gate').scrollIntoViewIfNeeded(); if (shots) await page.screenshot({ path: join(shots, `8-phone-gate-${u.split('/').at(-2)}.png`) }); await pass(); await shot(`6-phone-${u.split('/').at(-2)}`); await ask.click(); await shot(`7-phone-open-${u.split('/').at(-2)}`); }
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), u);
  }
  console.log(`Gate and PDF mail: every check passed, ${inbox.length} letters.`);
} catch (e) { console.error(`FAILED at: ${step}\n`, e, '\n', log.split('\n').filter((l) => /api|rror/.test(l)).slice(-12).join('\n')); process.exitCode = 1; } finally {
  await browser?.close(); post.close(); try { process.kill(-dev.pid); } catch { /* already gone */ } rmSync(state, { recursive: true, force: true });
}
