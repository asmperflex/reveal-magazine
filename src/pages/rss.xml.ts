import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { url, byDate } from '../lib';
import { wentUp } from '../lib-dates';
export async function GET(context: { site: URL }) {
  const all = (await getCollection('articles', (e) => e.data.kind !== 'profile')).sort(byDate);
  return rss({
    title: 'Reveal · Acoustic & Reference Journal',
    description: 'The morning edition of Reveal: reviews, comparisons and philosophies of high-end and ultra high-end audio.',
    site: context.site,
    items: all.map((e) => ({ title: e.data.title, description: e.data.summary, pubDate: wentUp(e.data), link: url(e) })),
  });
}
