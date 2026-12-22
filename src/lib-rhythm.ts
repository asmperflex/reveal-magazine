import { getCollection } from 'astro:content';
// The page frame of every piece: layout, ending and next live in its front matter, chosen for its content by tools/rhythm.py
// and checked by tools/editorial_gate.py (owner's rule: layout + ending never repeats within 30 pieces).
// This file only finds the pieces each frame points to.
export type Next = 'cards' | 'feature' | 'index' | 'price' | 'house';
export interface Rhythm { layout: string; ending: string; next: Next; kin: any[]; more: any[] }

let memo: Promise<Map<string, Rhythm>> | undefined;
export const rhythms = () => (memo ??= lay());
async function lay() {
  const all = await getCollection('articles');
  const out = new Map<string, Rhythm>();
  const order = (a: any, b: any) => +b.data.date - +a.data.date || a.id.localeCompare(b.id);
  const seen = new Map<string, number>(); // how often each piece has been suggested, to spread readers around
  for (const e of [...all].sort(order)) {
    const d = e.data;
    const same = all.filter((x) => x.id !== e.id && x.data.category === d.category);
    const fresh = (a: any, b: any) => (seen.get(a.id) ?? 0) - (seen.get(b.id) ?? 0) || (a.data.kind === 'profile' ? 1 : 0) - (b.data.kind === 'profile' ? 1 : 0) || order(a, b);
    const more = [...same].sort(fresh);
    const kin = d.brand ? all.filter((x) => x.id !== e.id && x.data.brand === d.brand).sort(order).slice(0, 4) : [];
    const ratio = (x: any) => Math.abs(Math.log(x.data.priceUsd / d.priceUsd!));
    const near = d.priceUsd && d.image ? same.filter((x) => x.data.priceUsd && x.data.image && x.data.brand !== d.brand && x.data.priceUsd / d.priceUsd! > .6 && x.data.priceUsd / d.priceUsd! < 1.7).sort((a, b) => ratio(a) - ratio(b))[0] : undefined;
    const want = d.next ?? 'cards';
    const next: Next = (want === 'price' && !near) || (want === 'house' && !kin.length) ? 'cards' : want;
    const shown = next === 'feature' ? [more.find((x) => x.data.image) ?? more[0]] : next === 'cards' ? more.slice(0, 3) : next === 'index' ? more.slice(0, 5) : next === 'price' ? [near] : kin;
    shown.forEach((x: any) => x && seen.set(x.id, (seen.get(x.id) ?? 0) + 1));
    out.set(e.id, { layout: d.layout, ending: d.ending ?? (d.pros ? 'columns' : 'brief'), next, kin, more: shown.filter(Boolean) });
  }
  return out;
}
