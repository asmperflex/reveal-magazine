// Bindings of the mailing functions; tools/mail/setup.mjs provides them at deploy time (docs/PDF-MAIL.md).
interface Statement { bind(...v: unknown[]): Statement; first<T = any>(): Promise<T | null>; run(): Promise<{ meta: { changes: number } }>; }
export interface Env {
  DB?: { prepare(sql: string): Statement; batch(s: Statement[]): Promise<{ results: any[] }[]> };
  ASSETS: { fetch(r: Request | URL | string): Promise<Response> };
  RESEND_API_KEY?: string;
  MAIL_FROM?: string;     // Reveal <editors@…>
  MAIL_REPLY_TO?: string;
  MAIL_POSTAL?: string;   // postal address, required by law on promotional mail in several countries
  MAIL_DAILY_CAP?: string;
  RESEND_URL?: string;    // tests only
}
export interface Context { request: Request; env: Env; params: Record<string, string>; waitUntil(p: Promise<unknown>): void }

export const DAY = 864e5;
export const token = () => [...crypto.getRandomValues(new Uint8Array(24))].map((b) => b.toString(16).padStart(2, '0')).join('');
export const json = (body: unknown, status = 200, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers } });
export const mask = (email: string) => { const [a, b] = email.split('@'); return `${a[0]}•••@${b}`; };
export async function keyedHash(key: string, text: string) {
  const e = new TextEncoder(), k = await crypto.subtle.importKey('raw', e.encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, e.encode(text)))].slice(0, 12).map((b) => b.toString(16).padStart(2, '0')).join('');
}
