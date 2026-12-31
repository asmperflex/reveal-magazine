// One sitemap file with every page meant for search engines (no index file in between), readable in a browser through /sitemap.css.
// robots.txt points here; the old /sitemap-index.xml and /sitemap-0.xml redirect here (public/_redirects).
import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { MAIN, url } from '../lib';
import { archive } from '../lib-archive';
import { wentUp } from '../lib-dates';
import { listedCount } from '../lib-products';

// Days on which pages really changed after they went up, for search engines only: readers keep the day a piece went up.
// Google trusts lastmod as long as it is true: a new day here needs a real change to those pages (text, links or structured data).
const REWORKED = '2026-12-30'; // every piece and the archive months: the day shown on the page (#97); reviews also lost Product in the structured data (#94)
const LISTED = '2026-12-31'; // house pages: the list of models, under full names since that day (#91 to #93, #99)

export const GET: APIRoute = async ({ site }) => {
  const base = (site?.href ?? 'https://revealacoustic.com/').replace(/\/$/, '');
  const arts = await getCollection('articles');
  const brands = await getCollection('brands');
  const months = [...(await archive()).months].sort(([a], [b]) => b.localeCompare(a));
  const day = (d?: Date) => (d ? d.toISOString().slice(0, 10) : undefined);
  const since = (up: string) => (up < REWORKED ? REWORKED : up);
  const changed = (e: (typeof arts)[number]) => since(day(wentUp(e.data))!);
  const newest = day(arts.map((e) => wentUp(e.data)).sort((a, b) => +b - +a)[0]);
  const rows: [string, string | undefined][] = [
    ['/', newest],
    ...MAIN.map(([id]) => [`/${id}/`, newest] as [string, string | undefined]),
    ...arts.sort((a, b) => url(a).localeCompare(url(b))).map((e) => [url(e), changed(e)] as [string, string | undefined]),
    ['/compare/', newest], ['/prices/', newest], ['/brands/', undefined],
    ...brands.sort((a, b) => a.id.localeCompare(b.id)).map((b) => [`/brands/${b.id}/`, listedCount(b.id) ? LISTED : undefined] as [string, string | undefined]),
    ['/daily/', newest], ...months.map(([m, list]) => [`/daily/${m}/`, since(list.map((e) => day(wentUp(e.data))!).sort().at(-1)!)] as [string, string | undefined]),
    ['/search/', undefined], ['/legal/', undefined], ...(process.env.REVEAL_MAIL === '1' ? [['/privacy/', undefined] as [string, undefined]] : []), ['/sitemap/', undefined],
  ];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<?xml-stylesheet type="text/css" href="/sitemap.css"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n`
    + rows.map(([p, m]) => `  <url><loc>${base}${p}</loc>${m ? `<lastmod>${m}</lastmod>` : ''}</url>`).join('\n') + '\n</urlset>\n';
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
