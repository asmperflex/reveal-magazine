// What the page knows about the reader: the masked address the server leaves in a cookie (server/readers.ts).
export const known = () => { const m = /(?:^|; )reveal_mail=([^;]+)/.exec(document.cookie); return m ? decodeURIComponent(m[1]) : null; };

export interface Answer { ok: boolean; status: number; to?: string; letters?: string; error?: string; need?: string }
export async function send(path: string, extra: object, fields?: HTMLElement): Promise<Answer> {
  const f = <T extends HTMLElement>(s: string) => fields!.querySelector<T>(s)!, tick = fields?.querySelector<HTMLInputElement>('[name=letters]');
  try {
    const r = await fetch(path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({
      ...extra, ...(fields ? { email: f<HTMLInputElement>('[name=email]').value.trim(), website: f<HTMLInputElement>('[name=website]').value, ...(tick?.checked ? { letters: true, consent: tick.parentElement!.textContent!.trim() } : {}) } : {}) }) });
    return { ...(await r.json()), ok: r.ok, status: r.status };
  } catch { return { ok: false, status: 0, error: 'No connection just now. Please try again.' }; }
}
