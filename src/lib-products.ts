import { url, brandName } from './lib';
import { CLASSES, classOf } from './lib-class';
import data from './data/products.json';
import same from './data/product-links.json';
// Every component of a house, for the foot of its page. The rows come from src/data/products.json (tools/brand_products.py);
// a component with a piece on Reveal opens that piece, found here at each build, so a new article takes its place in the list by itself.
interface Row { n: string; k?: string; s?: number; y?: number; u?: string }
interface Made extends Row { a?: string; h?: string }
const DATA = data as unknown as Record<string, { site: string | null; ended: boolean; items: Row[] }>;
export const listedCount = (id: string) => DATA[id]?.items.length ?? 0;
export const host = (u: string) => new URL(u).hostname.replace(/^www\./, '');
// "Accuphase C-3900 Stereo Preamplifier" and "C-3900" are one component; "M9" and "M9 Mk II" are not.
const COMMON = new Set('the a and stereo mono monoblock preamplifier preamp power amplifier amp integrated phono stage loudspeaker loudspeakers speaker speakers floorstanding turntable tonearm cartridge dac cd sacd player transport streamer converter cable model'.split(' '));
const words = (s: string) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\bmark\b/g, 'mk').replace(/(?<=\d)[.,](?=\d)/g, 'p').replace(/['’]/g, '').split(/[^a-z0-9+]+/).filter(Boolean);
export function key(name: string, brand: string) {
  // Pieces and lists shorten the name of a house as they please ("Boulder 1151" by Boulder Amplifiers): whatever of it leads goes.
  const b = new Set(words(brand)), all = words(name), i = all.findIndex((x) => !b.has(x)), w = i > 0 ? all.slice(i) : all;
  const own = w.filter((x) => !COMMON.has(x));
  return (own.length ? own : w).join('');
}
// The headings are those of the comparator, whatever words a source used; a kind it does not know keeps its own.
const cls = (k?: string) => CLASSES.findIndex((c) => c.id === classOf(k));
const NAMES: Record<string, string> = { 'MD deck': 'MiniDisc decks', 'LD player': 'LaserDisc players', Power: 'Mains & power', Amplifier: 'Amplifiers, other', Player: 'Players, other', Accessory: 'Accessories & other units' };
const many = (k: string) => NAMES[k] ?? (/(s|ing|ion|ment)$/i.test(k) ? k : /[^aeiou]y$/i.test(k) ? k.slice(0, -1) + 'ies' : k + 's');
const heading = (k?: string) => CLASSES[cls(k)]?.name ?? (k ? many(k) : '');
const rank = (k?: string) => (!k ? 99 : cls(k) < 0 ? 50 : cls(k));
// A row is shown under its full name, the way people look for it: "Burmester 089", not "089".
// A few houses trade under less than their company name; the rest go by the name on their page.
const TRADE: Record<string, string> = { 'boulder': 'Boulder', 'dan-dagostino': 'Dan D’Agostino', 'gobel': 'Göbel', 'avantgarde': 'Avantgarde', 'rockport': 'Rockport', 'msb-technology': 'MSB', 'lamm': 'Lamm', 'vpi-industries': 'VPI', 'ayre-acoustics': 'Ayre', 'michell-engineering': 'Michell', 'naim-audio': 'Naim', 'cyrus-audio': 'Cyrus', 'manley-laboratories': 'Manley', 'ear-yoshino': 'EAR', 'rel': 'REL' };
export function fullName(id: string, house: string, n: string): [string, string] {
  const h = TRADE[id] ?? house, low = n.toLowerCase(), first = h.split(' ')[0], last = h.split(' ').at(-1)!;
  for (const lead of [house, h]) if (low.startsWith(lead.toLowerCase())) {
    const rest = n.slice(lead.length);
    if (!rest || /^[\s\d]/.test(rest)) return rest.trim() ? [h, rest.trim()] : ['', h]; // "Marantz7", "FOSTEX 1"
    if (/^[-A-Z]/.test(rest)) return ['', n]; // "DALI-2", "NaimUniti"; a Klipschorn is still a Klipsch
  }
  if (` ${low} `.includes(` ${h.toLowerCase()} `)) return ['', n];
  const w = n.split(' ');
  if (w.length > 1 && w[0].toLowerCase() === last.toLowerCase()) return [h, w.slice(1).join(' ')]; // Acoustic Solid, "Solid One"
  if (w.length > 1 && w[0].toLowerCase() === first.toLowerCase() && (first.length > 2 || first === 'Q')) return first === 'Q' ? [h, w.slice(1).join(' ')] : ['', n]; // "Genesis 1.1"
  return [h, n];
}
type Art = { id: string; data: { brand?: string; kind: string; product?: string; type?: string; category: string; date: Date } };
export function range(id: string, arts: Art[]) {
  if (!DATA[id]) return { count: 0, parts: [], site: undefined };
  const name = brandName(id) ?? '', rows: Made[] = (DATA[id]?.items ?? []).map((r) => ({ ...r }));
  const at = new Map(rows.map((r) => [key(r.n, name), r]));
  // A review before a profile, the first piece on a component before the one on its owners.
  const order = (e: Art) => (e.id.endsWith('-owners') ? 2 : 0) + (e.data.kind === 'review' ? 0 : 1);
  const mine = arts.filter((e) => e.data.brand === id && e.data.product && ['review', 'profile'].includes(e.data.kind)).sort((x, y) => order(x) - order(y));
  for (const e of mine) {
    // product-links.json names the row of a piece whose own name differs from the list's.
    const k = key((same as Record<string, string>)[e.id] ?? e.data.product!, name); let r = at.get(k);
    if (!r) {
      const p = e.data.product!;
      r = { n: p.toLowerCase().startsWith(name.toLowerCase()) ? p.slice(name.length).trim() || p : p, k: e.data.type, ...(DATA[id].ended ? { s: 0 } : {}) };
      rows.push(r); at.set(k, r);
    }
    r.a ??= url(e);
    if (/^(amplifier|source component|accessory)?$/i.test(r.k ?? '') && e.data.type) r.k = e.data.type; // the piece knows better
  }
  for (const r of rows) [r.h, r.n] = fullName(id, name, r.n);
  const part = (title: string, list: Made[]) => {
    const kinds = [...new Set([...list].sort((x, y) => rank(x.k) - rank(y.k) || (x.k ?? '').localeCompare(y.k ?? '')).map((r) => heading(r.k)))];
    return { name: title, count: list.length, kinds: kinds.map((k) => ({ name: k, list: list.filter((r) => heading(r.k) === k).sort((x, y) => `${x.h || ''} ${x.n}`.trim().localeCompare(`${y.h || ''} ${y.n}`.trim(), 'en', { numeric: true })) })) };
  };
  const parts = [part('In production', rows.filter((r) => r.s === 1)), part('Previously made', rows.filter((r) => r.s === 0)), part('Other models, status not confirmed', rows.filter((r) => r.s === undefined))].filter((p) => p.count);
  return { site: DATA[id]?.site ?? undefined, count: rows.length, parts };
}
