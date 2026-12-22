// Prepares the mailing functions before a deploy: finds or creates the D1 database, applies server/schema.sql,
// stores the mail key as a Pages secret and writes wrangler.toml with the bindings. Safe to run every time.
//   --local   only writes a wrangler.toml for `wrangler pages dev` (docs/PDF-MAIL.md)
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';

const local = process.argv.includes('--local'), NAME = 'reveal-readers', PROJECT = process.env.PAGES_PROJECT ?? 'reveal-magazine';
const wrangler = (args, input) => execFileSync('npx', ['--yes', 'wrangler@4', ...args], { encoding: 'utf8', input, stdio: ['pipe', 'pipe', 'inherit'] });
const stop = (m) => { console.error(`::error::${m}`); process.exit(1); };
const e = process.env;

let id = '00000000-0000-0000-0000-000000000000';
if (!local) {
  if (!e.RESEND_API_KEY || !e.MAIL_FROM) stop('PDF mail needs the secret RESEND_API_KEY and the variable MAIL_FROM.');
  const find = () => JSON.parse(wrangler(['d1', 'list', '--json'])).find((d) => d.name === NAME)?.uuid;
  try {
    id = find();
    if (!id) { wrangler(['d1', 'create', NAME]); id = find(); }
  } catch { stop('Cloudflare refused access to D1: give the API token the permission "Account > D1 > Edit".'); }
  if (!id) stop('The D1 database could not be created.');
}
const vars = Object.fromEntries(['MAIL_FROM', 'MAIL_REPLY_TO', 'MAIL_POSTAL', 'MAIL_DAILY_CAP'].filter((k) => e[k]).map((k) => [k, e[k]]));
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
  wrangler(['pages', 'secret', 'put', 'RESEND_API_KEY', '--project-name', PROJECT], e.RESEND_API_KEY);
}
console.log(`PDF mail ready (${local ? 'local' : 'production'}).`);
