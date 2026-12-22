// POST /api/letters { t, action: 'confirm' | 'leave' | 'erase' }  from /letters/, or one-click from the mail client (?t=…).
import { json, type Context } from '../../server/env';

export const onRequestPost = async ({ request, env }: Context) => {
  if (!env.DB) return json({ error: 'The mail desk is closed for a moment. Please try again later.' }, 503);
  const one = new URL(request.url).searchParams.get('t'); // RFC 8058: the mail client's own unsubscribe button
  const { t, action }: any = one ? { t: one, action: 'leave' } : (await request.json().catch(() => null)) ?? {};
  if (!/^[0-9a-f]{48}$/.test(t ?? '')) return json({ error: 'This link is not complete. Please open it again from our letter.' }, 400);
  const now = Date.now();
  if (action === 'erase') {
    await env.DB.batch([
      env.DB.prepare('DELETE FROM sends WHERE reader_id = (SELECT id FROM readers WHERE mail_token = ?)').bind(t),
      env.DB.prepare('DELETE FROM readers WHERE mail_token = ?').bind(t),
    ]);
    return json({ ok: true });
  }
  // Only someone who ticked the box can confirm: an old link never brings back a reader who left.
  const run = action === 'confirm' ? env.DB.prepare("UPDATE readers SET letters = 'confirmed', confirmed_at = COALESCE(confirmed_at, ?) WHERE mail_token = ? AND letters IN ('pending', 'confirmed')")
    : action === 'leave' ? env.DB.prepare("UPDATE readers SET letters = 'left', left_at = ?, confirmed_at = NULL WHERE mail_token = ?") : null;
  if (!run) return json({ error: 'Unknown request.' }, 400);
  const { meta } = await run.bind(now, t).run();
  if (!meta.changes && action === 'confirm') return json({ error: 'This confirmation is no longer open. Ask for any PDF copy again and tick the box.' }, 410);
  return json({ ok: true });
};
