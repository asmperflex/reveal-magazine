// Prepares the mailing functions before a deploy: finds or creates the D1 database, applies server/schema.sql,
// stores the mailbox password as a Pages secret and writes wrangler.toml with the bindings. Safe to run every time.
//   --local   only writes a wrangler.toml for `wrangler pages dev` (docs/PDF-MAIL.md)
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { connect } from 'node:tls';

const local = process.argv.includes('--local'), NAME = 'reveal-readers', PROJECT = process.env.PAGES_PROJECT ?? 'reveal-magazine';
const wrangler = (args, input) => execFileSync('npx', ['--yes', 'wrangler@4', ...args], { encoding: 'utf8', input, stdio: ['pipe', 'pipe', 'inherit'] });
const stop = (m) => { console.error(`::error::${m}`); process.exit(1); };
const e = process.env;

let id = '00000000-0000-0000-0000-000000000000';
if (!local) {
  if (!e.SMTP_USER || !e.SMTP_PASSWORD) stop('PDF mail needs SMTP_USER and the secret SMTP_PASSWORD.');
  // Sign in to the mailbox first: a wrong password should stop the deploy, not the first reader.
  await new Promise((ok) => {
    const host = e.SMTP_HOST || 'smtp.gmail.com', c = connect({ host, port: Number(e.SMTP_PORT || 465), servername: host }); let step = 0;
    c.setTimeout(20000, () => stop(`${host} does not answer.`)); c.on('error', (x) => stop(`${host}: ${x.message}`));
    c.on('data', (d) => {
      if (!/^\d{3} .*\r\n$/m.test(String(d))) return;
      if (step === 0) c.write('EHLO reveal\r\n'); else if (step === 1) c.write(`AUTH PLAIN ${Buffer.from(`\0${e.SMTP_USER}\0${e.SMTP_PASSWORD.replace(/\s/g, '')}`).toString('base64')}\r\n`);
      else { if (!String(d).startsWith('235')) stop(`${host} refused ${e.SMTP_USER}: check the address, and that SMTP_PASSWORD is an app password. (${String(d).trim().slice(0, 120)})`); c.removeAllListeners('data'); c.removeAllListeners('error'); c.on('error', () => {}); c.setTimeout(0); c.resume(); c.end('QUIT\r\n'); ok(); } // signed in: its goodbye (221) is not an answer
      step++;
    });
  });
  const find = () => JSON.parse(wrangler(['d1', 'list', '--json'])).find((d) => d.name === NAME)?.uuid;
  try {
    id = find();
    if (!id) { wrangler(['d1', 'create', NAME]); id = find(); }
  } catch { stop('Cloudflare refused access to D1: give the API token the permission Account, D1, Edit.'); }
  if (!id) stop('The D1 database could not be created.');
}
const vars = Object.fromEntries(['SMTP_USER', 'SMTP_HOST', 'SMTP_PORT', 'MAIL_FROM', 'MAIL_REPLY_TO', 'MAIL_POSTAL', 'MAIL_DAILY_CAP'].filter((k) => e[k]).map((k) => [k, e[k]]));
writeFileSync('wrangler.toml', `name = "${PROJECT}"
pages_build_output_dir = "dist"
compatibility_date = "2026-12-01"

[[d1_databases]]
binding = "DB"
database_name = "${NAME}"
database_id = "${id}"

[vars]
${Object.entries(vars).map(([k, v]) => `${k} = ${JSON.stringify(v)}`).join('\n')}
`);
if (!local) {
  wrangler(['d1', 'execute', NAME, '--remote', '--yes', '--file', 'server/schema.sql']);
  wrangler(['pages', 'secret', 'put', 'SMTP_PASSWORD', '--project-name', PROJECT], e.SMTP_PASSWORD);
}
console.log(`PDF mail ready (${local ? 'local' : 'production'}).`);
