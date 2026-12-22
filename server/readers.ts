// The one way an address enters Reveal, shared by the PDF copy (functions/api/pdf.ts) and the reading gate (functions/api/join.ts).
import { DAY, json, keyedHash, mask, token, type Context, type Env } from './env';
import type { Mail } from './letter';

const SECRET = 'reveal_reader';  // HttpOnly: which reader this browser belongs to
const SHOWN = 'reveal_mail';     // readable by the page: the masked address, so it opens the gate and greets without a request
const MAX_AGE = 400 * 86400;     // the longest a browser keeps a cookie; renewed at each use
const PER_READER = 10, PER_IP = 20, NEW_READERS_PER_IP = 10; // in a day
const EMAIL = /^[^\s@<>()",;:\\[\]]{1,64}@(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/;

export const sameSite = (r: Request) => r.headers.get('Origin') === new URL(r.url).origin;
const setCookies = (r: Response, secret: string, shown: string, age: number) => {
  r.headers.append('Set-Cookie', `${SECRET}=${secret}; Path=/api; Max-Age=${age}; HttpOnly; Secure; SameSite=Strict`);
  r.headers.append('Set-Cookie', `${SHOWN}=${encodeURIComponent(shown)}; Path=/; Max-Age=${age}; Secure; SameSite=Lax`);
  return r;
};
export const forget = () => setCookies(json({ ok: true }), '', '', 0);
export const remember = (reader: any, extra: object = {}) => setCookies(json({ ok: true, to: mask(reader.email), ...extra }), reader.device_token, mask(reader.email), MAX_AGE);

// Checks the request, finds or enters the reader and records the answer about the letter. Returns a Response when it must refuse.
export async function admit({ request, env }: Context, body: any, page: string, mails: boolean) {
  const db = env.DB!, now = Date.now(), typed = typeof body.email === 'string' ? body.email.trim().toLowerCase() : '';
  const known = new RegExp(`(?:^|;\\s*)${SECRET}=([0-9a-f]{48})`).exec(request.headers.get('Cookie') ?? '')?.[1];
  if (typed && (typed.length > 254 || !EMAIL.test(typed))) return json({ error: 'Please check the email address.', need: 'email' }, 400);
  let reader = typed ? await db.prepare('SELECT * FROM readers WHERE email = ?').bind(typed).first()
    : known ? await db.prepare('SELECT * FROM readers WHERE device_token = ?').bind(known).first() : null;
  if (!reader && !typed) return json({ error: 'Please enter your email address.', need: 'email' }, 401);

  const ip = await keyedHash(env.RESEND_API_KEY!, request.headers.get('CF-Connecting-IP') ?? 'local');
  const used = await db.prepare(`SELECT COALESCE(SUM(slug != ''), 0) AS mails, COALESCE(SUM(ip = ?1), 0) AS ip, COALESCE(SUM(reader_id = ?2), 0) AS reader,
      COUNT(DISTINCT CASE WHEN ip = ?1 THEN reader_id END) AS readers FROM sends WHERE at > ?3`).bind(ip, reader?.id ?? 0, now - DAY).first();
  if (used.reader >= PER_READER || used.ip >= PER_IP || (!reader && used.readers >= NEW_READERS_PER_IP)) return json({ error: 'That is a full day’s reading. Please ask again tomorrow.' }, 429);
  const full = used.mails >= Number(env.MAIL_DAILY_CAP || 95);
  if (full && mails) return json({ error: 'Today’s post has already gone out. Please ask again tomorrow.' }, 429);

  if (!reader) {
    await db.prepare('INSERT INTO readers (email, device_token, mail_token, created_at, seen_at) VALUES (?, ?, ?, ?, ?) ON CONFLICT (email) DO NOTHING').bind(typed, token(), token(), now, now).run();
    reader = await db.prepare('SELECT * FROM readers WHERE email = ?').bind(typed).first();
  }
  // Ticking the box only opens the question: the list is joined from the mailbox itself (functions/api/letters.ts).
  if (body.letters === true && reader.letters !== 'confirmed') {
    await db.prepare("UPDATE readers SET letters = 'pending', consent_at = ?, consent_text = ?, consent_page = ? WHERE id = ?").bind(now, String(body.consent ?? '').slice(0, 400), page, reader.id).run();
    reader.letters = 'pending';
  }
  return { reader, ip, now, full };
}

// One line in the day's book. slug: the piece sent, 'letter' for the confirmation, '' when nothing is posted.
export async function book(env: Env, reader: any, slug: string, ip: string, now: number) {
  const id = token();
  await env.DB!.prepare('INSERT INTO sends (id, reader_id, slug, ip, at) VALUES (?, ?, ?, ?, ?)').bind(id, reader.id, slug, ip, now).run();
  return id;
}

export async function post(env: Env, id: string, reader: any, origin: string, mail: Mail, attachments?: { filename: string; path: string }[]) {
  const r = await fetch(env.RESEND_URL ?? 'https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json', 'Idempotency-Key': id },
    body: JSON.stringify({
      from: env.MAIL_FROM, to: [reader.email], ...mail, ...(env.MAIL_REPLY_TO ? { reply_to: env.MAIL_REPLY_TO } : {}), attachments,
      headers: { 'List-Unsubscribe': `<${origin}/api/letters?t=${reader.mail_token}>`, 'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click' },
    }),
  }).catch((e) => new Response(String(e), { status: 599 }));
  if (r.ok) return true;
  console.error('mail', r.status, (await r.text()).slice(0, 300));
  await env.DB!.prepare('DELETE FROM sends WHERE id = ?').bind(id).run();
  return false;
}

// Housekeeping promised on /privacy/.
export const tidy = (env: Env, reader: any, now: number) => env.DB!.batch([
  env.DB!.prepare('UPDATE readers SET seen_at = ? WHERE id = ?').bind(now, reader.id),
  env.DB!.prepare("UPDATE sends SET ip = '' WHERE at <= ?").bind(now - DAY),
  env.DB!.prepare('DELETE FROM sends WHERE at <= ?').bind(now - 30 * DAY),
  env.DB!.prepare("DELETE FROM readers WHERE letters != 'confirmed' AND seen_at <= ?").bind(now - 730 * DAY),
]);
export const closed = (env: Env) => !env.DB || !env.RESEND_API_KEY || !env.MAIL_FROM;
export const CLOSED = 'The mail desk is closed for a moment. Please try again later.';
