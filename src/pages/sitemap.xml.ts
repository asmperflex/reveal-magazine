// One sitemap file with every page (no index file in between), readable in a browser through /sitemap.css.
// robots.txt points here; the old /sitemap-index.xml and /sitemap-0.xml redirect here (public/_redirects).
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { MAIN, url } from '../lib';
import { archive } from '../lib-archive';

export const GET: APIRoute = async ({ site }) => {
  const base = (site?.href ?? 'https://reveal-magazine.pages.dev/').replace(/\/$/, '');
  const arts = await getCollection('articles');
  const brands = await getCollection('brands');
  const months = [...(await archive()).months.keys()].sort().reverse();
  const day = (d?: Date) => (d ? d.toISOString().slice(0, 10) : undefined);
  const newest = day(arts.map((e) => e.data.updated ?? e.data.date).sort((a, b) => +b - +a)[0]);
  const rows: [string, string | undefined][] = [
    ['/', newest],
    ...MAIN.map(([id]) => [`/${id}/`, newest] as [string, string | undefined]),
    ...arts.sort((a, b) => url(a).localeCompare(url(b))).map((e) => [url(e), day(e.data.updated ?? e.data.date)] as [string, string | undefined]),
    ['/compare/', newest], ['/brands/', undefined],
    ...brands.sort((a, b) => a.id.localeCompare(b.id)).map((b) => [`/brands/${b.id}/`, undefined] as [string, string | undefined]),
    ['/daily/', newest], ...months.map((m) => [`/daily/${m}/`, undefined] as [string, string | undefined]),
    ['/search/', undefined], ['/legal/', undefined], ...(process.env.REVEAL_MAIL === '1' ? [['/privacy/', undefined] as [string, undefined]] : []), ['/sitemap/', undefined],
  ];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/css" href="/sitemap.css"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n`
    + rows.map(([p, m]) => `  <url><loc>${base}${p}</loc>${m ? `<lastmod>${m}</lastmod>` : ''}</url>`).join('\n') + '\n</urlset>\n';
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
