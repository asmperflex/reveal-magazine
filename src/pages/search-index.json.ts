import { getCollection } from 'astro:content';
import { getImage } from 'astro:assets';
import { CATS, KIND, url, plate, pic, tierFirst } from '../lib';
export async function GET() {
  const all = (await getCollection('articles')).sort(tierFirst);
  const rows = await Promise.all(all.map(async (e) => {
    const p = pic(e.data);
    const img = p ? await getImage({ src: p.src, width: 240, format: 'webp', quality: 75 }) : undefined;
    const pl = plate(e.data);
    return {
      t: e.data.title, x: e.data.summary, u: url(e), k: KIND[e.data.kind], c: CATS[e.data.category].name,
      i: img?.src, f: p?.fit ?? 'cover', w: p?.tone === 'white' ? 1 : 0, p1: pl.top ?? '', p2: pl.name,
      s: [e.data.product, e.data.dek, ...(e.data.pros ?? []), ...(e.data.specs ?? []).map((r) => r.join(' '))].filter(Boolean).join(' '),
    };
  }));
  return new Response(JSON.stringify(rows), { headers: { 'Content-Type': 'application/json' } });
}
