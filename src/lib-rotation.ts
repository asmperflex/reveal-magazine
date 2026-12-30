import { getCollection } from 'astro:content';
// One component may have two articles (a profile and an owners' piece): for the rotation they are the same machine.
const SAME: Record<string, string> = { 'dan-dagostino-momentum-m400': 'dan-dagostino-momentum-m400-mxv', 'mbl-101e-mkii': 'mbl-101-e-mk-ii', 'kharma-enigma-veyron-ev-1d': 'kharma-enigma-veyron-ev-2', 'wilson-audio-wamm-master-chronosonic': 'wilson-wamm-master-chronosonic' };
export const machine = (id: string) => { const k = id.replace(/-owners$/, ''); return SAME[k] ?? k; };

export interface Plan {
  still: string[]; // machines that stay on the page all day whatever the turn
  covers: (string | 0)[]; coverOf: Record<string, string>; fresh?: string; until: number;
  pairs: string[][]; steps: string[][]; guides: string[][]; tiles: Record<string, string[]>; picks: string[];
}
// Everything that changes by day, from the day's number alone. The build calls it for the page as published; the page carries the
// same function and calls it again in the reader's browser, so the turn needs no new build. Keep it free of outside names.
export function dayPlan(today: number, p: Plan) {
  type Day = { cover: string | 0; pair: number; step: number; guides: number[]; tiles: Record<string, number>; rail: number[]; seen: Set<string>; small: Set<string> };
  const cycle = <T>(l: T[], day: number, ok: (x: T, i: number) => boolean) => {
    // The turn of the day; where it can't be shown, the one half a round away stands in (never tomorrow's).
    const n = l.length;
    for (let i = 0; i <= n; i++) { const k = (day + (i && (n >> 1) + i - 1)) % n; if (ok(l[k], k)) return k; }
    return -1;
  };
  const coverAt = (d: number) => p.covers[cycle(p.covers, d, (e) => !!e)] || 0;
  const one = (day: number, past: Day[]): Day => {
    const cover = p.fresh && day <= p.until && day >= p.until - 1 ? p.fresh : coverAt(day);
    const used = new Set(p.still), seen = new Set<string>(), small = new Set<string>(); // seen: shown large; small: on a card or a tile
    if (cover) { used.add(p.coverOf[cover]); seen.add(p.coverOf[cover]); }
    const next = new Set([1, 2].map((d) => p.coverOf[coverAt(day + d)]));
    const before = (m: string, days = 2) => past.slice(-days).some((o) => o.seen.has(m));
    const clear = (l: string[]) => l.every((m) => !used.has(m));
    const pick = (l: string[][], ok: (x: string[], i: number) => boolean) => {
      let k = cycle(l, day, (x, i) => clear(x) && ok(x, i));
      if (k < 0) k = cycle(l, day, clear);
      if (k < 0) k = day % l.length;
      l[k].forEach((m) => used.add(m));
      return k;
    };
    // The guides, two a day.
    const g = p.guides.length >> 1, couples = Array.from({ length: g }, (_, i) => [...p.guides[2 * i], ...p.guides[2 * i + 1]]);
    const two = g ? pick(couples, () => true) : 0, guides = g ? [2 * two, 2 * two + 1] : [];
    const pair = pick(p.pairs, (x) => x.every((m) => !next.has(m) && !before(m)));
    p.pairs[pair].forEach((m) => seen.add(m));
    const step = pick(p.steps, (_, i) => !past.some((o) => o.step === i));
    p.steps[step].forEach((m) => small.add(m));
    const tiles: Record<string, number> = {};
    for (const c in p.tiles) {
      const l = p.tiles[c].map((m) => [m]), again = (i: number) => past.slice(l.length > 4 ? -2 : -1).some((o) => o.tiles[c] === i);
      const fits = l.length > 5 && cycle(l, day, (x, i) => !used.has(x[0]) && !again(i) && !before(x[0])) >= 0;
      tiles[c] = pick(l, (x, i) => !again(i) && !(fits && before(x[0])));
      small.add(p.tiles[c][tiles[c]]);
    }
    // The rail opens with six machines a day, none of them elsewhere on the page today or as large as this in the days beside.
    const rail: number[] = [], n = p.picks.length, soon = new Set([1, 2].flatMap((d) => p.pairs[(day + d) % p.pairs.length]));
    for (let k = 0; k < Math.min(6, n >> 1); k++) {
      const ok = (i: number) => !rail.includes(i) && !used.has(p.picks[i]) && !next.has(p.picks[i]) && !soon.has(p.picks[i]) && !before(p.picks[i]) && !past.some((o) => o.small.has(p.picks[i]));
      let i = (day * 6 + k) % n;
      for (let t = 0; t < n && !ok(i); t++) i = (day * 6 + k + (n >> 1) + t) % n;
      rail.push(i); seen.add(p.picks[i]);
    }
    return { cover, pair, step, guides, tiles, rail, seen, small };
  };
  // Four weeks at a time are played through from their first day, so that each day knows what the two before it showed.
  const past: Day[] = [];
  for (let d = (Math.floor(today / 28) - 1) * 28; d <= today; d++) { past.push(one(d, past)); if (past.length > 2) past.shift(); }
  const { seen, small, ...t } = past[past.length - 1];
  return t;
}

// A card may open a section or the rail only if its own photograph is one of those on the list.
// The rail leaves out what already stands as the picture of a section.
export const listedPhoto = (img: { src: { src: string } } | undefined, tilesToo = true) => !!img && photos.has(img.src.src) && (tilesToo || !tilePhotos.has(img.src.src));

export const rotation = await getCollection('rotation');
export const kindOf = (k: 'pair' | 'step' | 'trio' | 'tile', cat?: string) => rotation.filter((e) => e.data.kind === k && (!cat || e.data.cat === cat));
const photosOf = (l: typeof rotation) => new Set(l.flatMap((r) => r.data.items.map((x) => x.img.src.src)));
const photos = photosOf(rotation), tilePhotos = photosOf(kindOf('tile'));
