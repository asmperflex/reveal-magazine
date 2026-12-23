// GET /pdf/<slug>.pdf?k=…  only opens with the key from a letter, for 30 days. Covers (.jpg) are public; the .b64 twins are for the mail only.
import { DAY, type Context } from '../../server/env';

export const onRequestGet = async ({ request, env, params }: Context) => {
  const url = new URL(request.url), [, slug, ext] = /^([a-z0-9-]+)\.(pdf|jpg)$/.exec(params.file) ?? [];
  if (ext === 'jpg') return env.ASSETS.fetch(request);
  const k = url.searchParams.get('k') ?? '';
  const row = slug && env.DB && /^[0-9a-f]{48}$/.test(k) ? await env.DB.prepare('SELECT 1 FROM sends WHERE id = ? AND slug = ? AND at > ?').bind(k, slug, Date.now() - 30 * DAY).first() : null;
  if (!row) return Response.redirect(`${url.origin}/`, 302);
  const file = await env.ASSETS.fetch(new URL(url.pathname, url.origin));
  const h = new Headers(file.headers);
  h.set('Content-Disposition', `inline; filename="Reveal - ${slug}.pdf"`); h.set('X-Robots-Tag', 'noindex'); h.set('Cache-Control', 'private, no-store');
  return new Response(file.body, { status: file.status, headers: h });
};
