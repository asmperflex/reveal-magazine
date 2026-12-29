import { getCollection } from 'astro:content';
import { getImage } from 'astro:assets';
import { url, brandName } from './lib';
import { CLASSES, classOf } from './lib-class';
import { facts, type Facts } from './lib-facts';
import brands from './data/brands.json';
import catalog from './data/catalog.json';
const COUNTRY = new Map((brands as { id: string; origin?: string }[]).map((b) => {
  const c = b.origin?.split(',').pop()?.trim().replace(/^USA$/, 'United States').replace(/^(England|Scotland)$/, 'United Kingdom');
  return [b.id, c && !/not confirmed|^Asia$| and /.test(c) ? c : undefined];
}));
// Components without an article (src/data/catalog.json): figures only, no photo and no page, each with the list or article its price comes from.
interface Entry { b: string; n: string; k: string; p: number; s: string; per?: string; f?: Facts }
const SIGN: Record<string, string> = { USD: '$', GBP: '£', EUR: '€', CHF: 'CHF ', JPY: '¥' };
const plain = (s: string) => s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '');
function listed(have: Set<string>): Priced[] {
  const { rates, sources, makers } = catalog as unknown as { rates: Record<string, number>; sources: Record<string, { label: string; cur: string; where: string; year: number; url: string }>; makers: Record<string, string>; items: Entry[] };
  const home = new Map(brands.map((b) => [b.name, COUNTRY.get(b.id)]));
  return (catalog.items as Entry[]).filter((e) => !have.has(plain(e.b + e.n))).map((e) => {
    const s = sources[e.s]; if (!s || !rates[s.cur]) throw new Error(`catalog.json: no source or rate for ${e.b} ${e.n}`);
    const usd = Math.round((e.p * rates[s.cur]) / 10) * 10, from = home.get(e.b) ?? makers[e.b];
    return { b: e.b, n: e.n, k: e.k, kn: CLASSES.find((c) => c.id === e.k)!.one, pr: `${SIGN[s.cur]}${e.p.toLocaleString('en-US')} / ${[e.per, s.where, s.year].filter(Boolean).join(', ')}`, usd, band: BANDS.findIndex((x) => usd >= x.min), f: '', facts: { ...e.f, ...(from ? { from } : {}) }, src: { label: s.label, url: s.url } };
  });
}
// The price guide: every component on the site that carries a reference price, and those of the catalogue. The figure is always shown as the article quotes it,
// with its year and market; `priceUsd` only decides the band and the order.
export interface Priced { b: string; n: string; u?: string; k: string; kn: string; pr: string; usd?: number; band: number; i?: string; f: string; facts: Facts; src?: { label: string; url: string } }
export const BANDS = [
  { min: 250000, name: '$250,000 and above', short: '$250k and up' },
  { min: 100000, name: '$100,000 to $250,000', short: '$100k–250k' },
  { min: 50000, name: '$50,000 to $100,000', short: '$50k–100k' },
  { min: 20000, name: '$20,000 to $50,000', short: '$20k–50k' },
  { min: 10000, name: '$10,000 to $20,000', short: '$10k–20k' },
  { min: 5000, name: '$5,000 to $10,000', short: '$5k–10k' },
  { min: 0, name: 'Under $5,000', short: 'Under $5k' },
];
export const NO_USD = BANDS.length; // no dollar figure quoted: listed last
export async function priced(): Promise<Priced[]> {
  const all = await getCollection('articles', (e) => (e.data.kind === 'review' || e.data.kind === 'profile') && !!e.data.price);
  const seen = new Map<string, Priced>();
  for (const e of all.sort((a, b) => +b.data.date - +a.data.date)) {
    const d = e.data; const b = brandName(d.brand) ?? ''; const full = d.product ?? d.title;
    const k = classOf(d.type) ?? 'other'; const usd = d.priceUsd || undefined;
    const p = d.image ?? d.thumb; const fx = /\/(cut|fade|melt)-/.exec(p?.src.src ?? '')?.[1];
    const img = p && (await getImage({ src: p.src, width: Math.min(260, p.src.width), format: 'webp', quality: 76 }));
    const from = d.brand && COUNTRY.get(d.brand);
    const row: Priced = {
      facts: { ...facts(e.id, k, { type: d.type, specs: d.specs, body: e.body ?? '', dek: d.dek }), ...(from ? { from } : {}) },
      b, n: (b && full.toLowerCase().startsWith(b.toLowerCase()) ? full.slice(b.length).trim() : full) || full, u: url(e),
      k, kn: CLASSES.find((c) => c.id === k)?.one ?? d.type ?? '', pr: d.price!, usd, band: usd ? BANDS.findIndex((x) => usd >= x.min) : NO_USD,
      i: img?.src, f: `fit-${p?.fit ?? 'contain'}${fx ? ` fx-${fx}` : ''}${!fx && p && p.tone !== 'studio' ? ` ${p.tone}` : ''}`,
    };
    // Two pieces on one component: one line, the newer unless only the older has a dollar figure.
    const key = full.toLowerCase(); const had = seen.get(key);
    if (!had || (!had.usd && usd)) seen.set(key, row);
  }
  const own = [...seen.values()], have = new Set(own.map((r) => plain(r.b + r.n)));
  return [...own, ...listed(have)].sort((a, b) => (b.usd ?? 0) - (a.usd ?? 0) || a.b.localeCompare(b.b) || a.n.localeCompare(b.n));
}
