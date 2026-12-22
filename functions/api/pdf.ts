// POST /api/pdf   { slug, email?, letters?, consent?, website? }   sends the PDF copy of a piece.
//   A known reader (cookie) needs no address. Answers { ok, to, letters } or { error, need? }.
// DELETE /api/pdf forgets this browser ("use another address").
import { json, type Context } from '../../server/env';
import { pdfLetter, type Piece } from '../../server/letter';
import { admit, book, closed, CLOSED, forget, post, remember, sameSite, tidy } from '../../server/readers';

export const onRequestDelete = async ({ request }: Context) => (sameSite(request) ? forget() : json({ error: 'Not allowed.' }, 403));

export const onRequestPost = async (ctx: Context) => {
  const { request, env } = ctx, origin = new URL(request.url).origin;
  if (!sameSite(request)) return json({ error: 'Not allowed.' }, 403);
  if (closed(env)) return json({ error: CLOSED }, 503);
  const body: any = await request.json().catch(() => null);
  if (typeof body?.slug !== 'string') return json({ error: 'Something was missing from the request. Please reload the page.' }, 400);
  if (body.website) return json({ ok: true, to: 'your inbox' }); // the hidden field only a robot fills in
  const pieces: Record<string, Piece> = await (await env.ASSETS.fetch(new URL('/pdf/index.json', origin))).json();
  const piece = Object.hasOwn(pieces, body.slug) ? pieces[body.slug] : undefined;
  if (!piece) return json({ error: 'There is no PDF copy of this piece yet.' }, 404);

  const seat = await admit(ctx, body, piece.path, true);
  if (seat instanceof Response) return seat;
  const { reader, ip, now } = seat, id = await book(env, reader, piece.slug, ip, now), pdf = `${origin}/pdf/${piece.slug}.pdf?k=${id}`;
  const mail = pdfLetter({ piece, origin, pdf, token: reader.mail_token, confirm: reader.letters === 'pending', replies: !!env.MAIL_REPLY_TO, postal: env.MAIL_POSTAL });
  const filename = `Reveal - ${piece.title.replace(/[^\p{L}\p{N} .,&()-]+/gu, '').slice(0, 90).trim()}.pdf`;
  // The mail service fetches the attachment from the same keyed link the reader gets.
  if (!(await post(env, id, reader, origin, mail, [{ filename, path: pdf }]))) return json({ error: 'The letter could not be sent just now. Please try again in a few minutes.' }, 502);
  ctx.waitUntil(tidy(env, reader, now));
  return remember(reader, { letters: body.letters === true ? reader.letters : undefined });
};
