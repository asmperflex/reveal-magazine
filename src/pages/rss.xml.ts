import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { url, byDate } from '../lib';
export async function GET(context: { site: URL }) {
  const all = (await getCollection('articles', (e) => e.data.kind !== 'profile')).sort(byDate);
  return rss({
    title: 'Reveal · Journal of Acoustic & Reference Audio',
    description: 'The morning edition of Reveal: reviews, comparisons and philosophies of high-end and ultra high-end audio.',
    site: context.site,
    items: all.map((e) => ({ title: e.data.title, description: e.data.summary, pubDate: e.data.date, link: url(e) })),
  });
}
