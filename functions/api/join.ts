// POST /api/join { email, letters?, consent?, page, website? }   the reading gate: enters the reader and opens the sources of every piece on this browser.
// A letter goes out only to those who ticked the box, to confirm it.
import { json, publicOrigin, type Context } from '../../server/env';
import { joinLetter } from '../../server/letter';
import { admit, book, closed, CLOSED, post, remember, sameSite, tidy } from '../../server/readers';

export const onRequestPost = async (ctx: Context) => {
  const { request, env } = ctx, origin = new URL(request.url).origin;
  if (!sameSite(request)) return json({ error: 'Not allowed.' }, 403);
  if (closed(env)) return json({ error: CLOSED }, 503);
  const body: any = await request.json().catch(() => null);
  if (!body) return json({ error: 'Something was missing from the request. Please reload the page.' }, 400);
  if (body.website) return json({ ok: true, to: 'your inbox' });
  const page = /^\/[a-z0-9/-]{0,200}$/.test(body.page ?? '') ? body.page : '/';
  const seat = await admit(ctx, body, page, false);
  if (seat instanceof Response) return seat;
  const { reader, ip, now, full } = seat, ask = body.letters === true && reader.letters === 'pending' && !full;
  const id = await book(env, reader, ask ? 'letter' : '', ip, now);
  // The piece opens whether or not the post goes out: a reader never waits on our mail.
  ctx.waitUntil(Promise.all([tidy(env, reader, now), ask && post(env, id, reader, origin, joinLetter({ origin: publicOrigin(origin), page, token: reader.mail_token, replies: !!env.MAIL_REPLY_TO, postal: env.MAIL_POSTAL }))]));
  return remember(reader, { letters: body.letters === true ? reader.letters : undefined });
};
