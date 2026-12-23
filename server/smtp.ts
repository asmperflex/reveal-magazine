// A small SMTP client on Cloudflare's TCP sockets: one letter, one connection, TLS from the first byte (port 465).
// Works with any mailbox that offers SMTP; Gmail needs an app password (docs/PDF-MAIL.md).
// @ts-ignore: provided by the Workers runtime
import { connect } from 'cloudflare:sockets';
import type { Env } from './env';
import type { Mail } from './letter';

const enc = new TextEncoder(), dec = new TextDecoder();
export const b64 = (s: string) => { let r = ''; for (const b of enc.encode(s)) r += String.fromCharCode(b); return btoa(r); };
const lines = (s: string) => s.replace(/.{76}(?=.)/g, '$&\r\n');
// RFC 2047: a header with anything but plain ASCII travels in encoded words of at most 75 characters.
export const header = (s: string) => (/^[\x20-\x7e]*$/.test(s) ? s : [...s].reduce<string[]>((a, c) => { if (enc.encode(a.at(-1)! + c).length > 42) a.push(c); else a[a.length - 1] += c; return a; }, ['']).map((w) => `=?UTF-8?B?${b64(w)}?=`).join('\r\n '));
export const sender = (env: Env) => env.MAIL_FROM || env.SMTP_USER!;

export interface Letter { id: string; to: string; mail: Mail; headers: Record<string, string>; attachment?: { filename: string; body: ReadableStream<Uint8Array> } } // body: base64 in lines, as tools/pdf/make.mjs writes it

export function compose(env: Env, l: Letter) {
  const from = sender(env), alt = `alt-${l.id}`, mix = `mix-${l.id}`, part = (type: string, s: string) => `--${alt}\r\nContent-Type: ${type}; charset=utf-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${lines(b64(s))}\r\n`;
  const head = [`From: ${header('Reveal Magazine')} <${from}>`, `To: <${l.to}>`, ...(env.MAIL_REPLY_TO ? [`Reply-To: <${env.MAIL_REPLY_TO}>`] : []), `Subject: ${header(l.mail.subject)}`,
    `Date: ${new Date().toUTCString().replace('GMT', '+0000')}`, `Message-ID: <${l.id}@${from.split('@')[1]}>`, ...Object.entries(l.headers).map(([k, v]) => `${k}: ${v}`), 'MIME-Version: 1.0'];
  const both = `Content-Type: multipart/alternative; boundary="${alt}"\r\n\r\n${part('text/plain', l.mail.text)}${part('text/html', l.mail.html)}--${alt}--\r\n`;
  if (!l.attachment) return { start: `${head.join('\r\n')}\r\n${both}`, end: '' };
  return {
    start: `${head.join('\r\n')}\r\nContent-Type: multipart/mixed; boundary="${mix}"\r\n\r\n--${mix}\r\n${both}--${mix}\r\nContent-Type: application/pdf\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename="${l.attachment.filename}"\r\n\r\n`,
    end: `\r\n--${mix}--\r\n`,
  };
}

export async function deliver(env: Env, l: Letter) {
  const socket = connect({ hostname: env.SMTP_HOST || 'smtp.gmail.com', port: Number(env.SMTP_PORT || 465) }, { secureTransport: env.SMTP_PLAIN === '1' ? 'off' : 'on', allowHalfOpen: false });
  const talk = async () => {
    const reader = socket.readable.getReader(), out = socket.writable.getWriter();
    let got = '';
    // Reads one whole reply ("250-…" continues, "250 …" ends) and insists on the expected code.
    const expect = async (code: string, at: string) => {
      for (;;) {
        const end = /^(\d{3})(?: .*)?\r\n/m.exec(got);
        if (end) { const all = got.slice(0, end.index + end[0].length); got = got.slice(all.length); if (!end[1].startsWith(code)) throw new Error(`SMTP ${at}: ${all.trim().slice(0, 200)}`); return; }
        const { value, done } = await reader.read();
        if (done) throw new Error(`SMTP ${at}: connection closed`);
        got += dec.decode(value, { stream: true });
      }
    };
    const say = async (line: string, code: string, at = line.split(' ')[0]) => { await out.write(enc.encode(`${line}\r\n`)); await expect(code, at); };
    await expect('220', 'greeting');
    await say(`EHLO ${sender(env).split('@')[1]}`, '250');
    await say(`AUTH PLAIN ${b64(`\0${env.SMTP_USER}\0${env.SMTP_PASSWORD!.replace(/\s/g, '')}`)}`, '235', 'AUTH'); // Google shows the app password in groups of four
    await say(`MAIL FROM:<${sender(env)}>`, '250', 'MAIL FROM');
    await say(`RCPT TO:<${l.to}>`, '25', 'RCPT TO');
    await say('DATA', '354');
    const { start, end } = compose(env, l);
    await out.write(enc.encode(start));
    if (l.attachment) for (const r = l.attachment.body.getReader(); ; ) { const { value, done } = await r.read(); if (done) break; await out.write(value); }
    await say(`${end}.`, '250', 'message'); // every body is base64, so no line can begin with a dot
    await out.write(enc.encode('QUIT\r\n')).catch(() => {});
  };
  try { await Promise.race([talk(), new Promise((_, no) => setTimeout(() => no(new Error('SMTP: no answer in 25 s')), 25_000))]); } finally { await Promise.resolve(socket.close()).catch(() => {}); }
}
