import { getCollection } from 'astro:content';
import { classOf } from './lib-class';
// The components closest to the one just read: the other piece on it, its siblings from the same maker, then its class at a similar price.
// Links are spread, so that every component is linked from several pages.
const MANY = 6, KIN = 2;
const name = (e: any) => (e.data.product as string).toLowerCase().replace(/[^a-z0-9]/g, '');

let memo: Promise<Map<string, any[]>> | undefined;
export const nearby = () => (memo ??= find());
async function find() {
  const all = (await getCollection('articles', (e) => !!e.data.product)).sort((a, b) => a.id.localeCompare(b.id));
  const cls = new Map(all.map((e) => [e.id, classOf(e.data.type) ?? e.data.category]));
  const seen = new Map<string, number>();
  const out = new Map<string, any[]>();
  for (const e of all) {
    const gap = (x: any) => (x.data.priceUsd && e.data.priceUsd ? Math.abs(Math.log(x.data.priceUsd / e.data.priceUsd)) : 1.5) + (seen.get(x.id) ?? 0) * .35;
    const by = (a: any, b: any) => gap(a) - gap(b) || a.id.localeCompare(b.id);
    const twins = all.filter((x) => x.id !== e.id && name(x) === name(e));
    const pick = [...twins], took = new Set([name(e)]);
    const take = (from: any[], n: number) => { for (const x of from) { if (n < 1 || pick.length >= MANY) break; if (took.has(name(x))) continue; took.add(name(x)); pick.push(x); n--; } };
    take(all.filter((x) => e.data.brand && x.data.brand === e.data.brand).sort(by), KIN);
    take(all.filter((x) => x.data.brand !== e.data.brand && cls.get(x.id) === cls.get(e.id)).sort(by), MANY);
    take(all.filter((x) => x.data.category === e.data.category).sort(by), MANY);
    pick.forEach((x) => seen.set(x.id, (seen.get(x.id) ?? 0) + 1));
    out.set(e.id, pick);
  }
  return out;
}
