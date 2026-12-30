import { getCollection } from 'astro:content';
import { getImage } from 'astro:assets';
import { url, brandName } from './lib';
import { rotation } from './lib-rotation';
import { CLASSES, classOf, specs } from './lib-class';
// One row per component the comparator can offer. Keys are short: the whole list travels to the reader's browser.
export interface Row { id: string; c: string; b: string; n: string; u: string; pr?: string; usd?: number; s?: number; t?: string; x?: 1; i?: string; f: string; sp?: [string, string][]; p?: string[]; q?: string[] }
export async function rows(): Promise<Row[]> {
  // A machine on the closed list of the rotation stands here with the photograph chosen for it.
  const best = new Map(rotation.filter((r) => r.data.kind === 'trio' || r.data.kind === 'pair').flatMap((r) => r.data.items.map((x) => [x.id, x.img] as const)));
  const all = await getCollection('articles', (e) => e.data.kind === 'review' || e.data.kind === 'profile');
  const list = await Promise.all(all.map(async (e): Promise<Row | undefined> => {
    const d = e.data; const c = classOf(d.type); const p = best.get(e.id) ?? d.image ?? d.thumb;
    if (!c) return;
    const img = p && (await getImage({ src: p.src, width: Math.min(520, p.src.width), format: 'webp', quality: 78 }));
    const fx = /\/(cut|fade|melt)-/.exec(p?.src.src ?? '')?.[1] ?? (best.has(e.id) && p?.src.format === 'png' ? 'cut' : undefined);
    const b = brandName(d.brand) ?? ''; const full = d.product ?? d.title;
    return {
      id: e.id, c, b, n: (b && full.startsWith(b) ? full.slice(b.length).trim() : full) || full, u: url(e),
      pr: d.price, usd: d.priceUsd, s: d.score, t: d.type, x: d.tier === 'ultra' ? 1 : undefined, i: img?.src,
      f: `fit-${p?.fit ?? 'contain'}${fx ? ` fx-${fx}` : ''}${!fx && p && p.tone !== 'studio' ? ` ${p.tone}` : ''}`,
      sp: d.specs && specs(d.specs), p: d.pros?.slice(0, 3), q: d.cons?.slice(0, 3),
    };
  }));
  const kept = list.filter((r) => !!r) as Row[];
  // A class of one has nothing to stand beside.
  return kept.filter((r) => kept.some((o) => o !== r && o.c === r.c)).sort((a, b) => (a.b || a.n).localeCompare(b.b || b.n) || a.n.localeCompare(b.n));
}
// The classes on offer, in the order of lib-class.ts.
export const classes = (list: Row[]) => CLASSES.map(({ id, name, one }) => ({ id, name, one, n: list.filter((r) => r.c === id).length })).filter((c) => c.n > 1);
