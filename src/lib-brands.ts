import { getCollection } from 'astro:content';
// A house known here from a single piece, with no philosophy written up, has a page that only repeats that piece's card.
// Readers keep the page; search engines are asked to leave it out, and it is not in sitemap.xml.
// It comes back by itself with a second piece or a written philosophy.
type Piece = { data: { brand?: string; products?: { brand?: string }[]; houses?: string[] } };
export const about = (e: Piece, id: string) => e.data.brand === id || !!e.data.products?.some((p) => p.brand === id) || !!e.data.houses?.includes(id);
export const isThin = (b: { data: { hallmarks: string[] } }, pieces: number) => !b.data.hallmarks.length && pieces < 2;
let memo: Promise<Set<string>> | undefined;
export const thinBrands = () => (memo ??= (async () => {
  const arts = await getCollection('articles');
  return new Set((await getCollection('brands')).filter((b) => isThin(b, arts.filter((e) => about(e, b.id)).length)).map((b) => b.id));
})());
