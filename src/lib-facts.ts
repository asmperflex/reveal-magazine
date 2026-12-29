// Technical facts for the finder (/prices/), read from what an article already states: its type, its specification table, its text.
// Free and automatic, so a new piece gets its facts at the next build. A fact is given only when the article is clear:
// when mentions disagree (rivals and older models are often named) the fact stays unknown. `src/data/facts.json` settles those by hand.
export type Fact = string | number;
export type Facts = Record<string, Fact | Fact[]>;
import SETTLED from './data/facts.json' with { type: 'json' };
export interface Source { type?: string; specs?: [string, string][]; body: string; dek?: string }
export type Hit = { v: Fact; s: string };

const strip = (t: string) => t.replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/\]\([^)]*\)/g, ']').replace(/[*_#]/g, '').replace(/\s+/g, ' ');
const snip = (t: string, i: number, n: number) => t.slice(Math.max(0, i - 80), i + n + 50);
const uniq = <T>(l: T[]) => [...new Set(l)];
const NUM: Record<string, number> = { one: 1, single: 1, two: 2, three: 3, four: 4, five: 5, six: 6, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6 };

const all = (t: string, re: RegExp, f: (m: RegExpMatchArray) => Fact | undefined): Hit[] =>
  [...t.matchAll(re)].flatMap((m) => { const v = f(m); return v === undefined ? [] : [{ v, s: snip(t, m.index!, m[0].length) }]; });

const ways = (t: string) => all(t, /\b(one(?=-)|single(?=-)|two|three|four|five|six|[1-6])(?:[- ](?:and[- ]a[- ]half)|[.,]5|½)?[- ]way\b(?! (?:binding|mitre|crossover unit|unit))/gi, (m) => NUM[m[1].toLowerCase()] + (/half|[.,]5|½/i.test(m[0]) ? 0.5 : 0));
const sens = (t: string) => all(t, /(?<![\d.\-–±+])(\d{2,3}(?:\.\d+)?)\s?dB\b(?!\s*(?:per|\/oct|SPL at|down|A\b))/gi, (m) => { const n = +m[1]; return n >= 78 && n <= 113 ? n : undefined; });
const dsd = (t: string) => all(t, /\bDSD[- ]?(64|128|256|512|1024|2048)\b|\b(\d{1,2})(?:x|×)[- ]?DSD\b|\b(quad|octa|octuple|double)[- ](?:rate )?DSD\b/gi, (m) => m[1] ? +m[1] : m[2] ? 64 * +m[2] : ({ double: 128, quad: 256, octa: 512, octuple: 512 } as Record<string, number>)[m[3].toLowerCase()]);

export function read(k: string, a: Source): Record<string, Hit[]> {
  const spec = (a.specs ?? []).map(([x, y]) => `${x}: ${y}`).join(' ; '), head = `${a.type ?? ''} . ${spec}`, body = strip(`${a.dek ?? ''} . ${a.body}`), t = `${head} . ${body}`;
  const has = (re: RegExp, v: Fact, where = t) => all(where, re, () => v);
  if (k === 'loudspeakers') return {
    form: [...has(/floor-?stand\w*/gi, 'Floorstanding', a.type ?? ''), ...has(/bookshelf|stand-?\s?mount\w*/gi, 'Standmount', a.type ?? '')],
    ways: ways(t), sens: sens(`${spec} . ${body}`),
    horn: has(/\bhorn\b/gi, 'Horn', a.type ?? ''), stat: has(/electrostatic|ribbon|planar|magnetostat/gi, 'Panel or ribbon', a.type ?? ''), open: has(/open[- ]baffle|dipole/gi, 'Open baffle', a.type ?? ''), active: has(/\bactive\b|powered/gi, 'Active', a.type ?? ''),
    load: [...has(/\b(?:bass[- ]reflex|ported|reflex[- ]loaded|vented)\b/gi, 'Ported'), ...has(/\b(?:sealed (?:box|cabinet|enclosure|design)|closed[- ]box|acoustic suspension|infinite baffle)\b/gi, 'Sealed'), ...has(/transmission[- ]line/gi, 'Transmission line'), ...has(/passive radiators?/gi, 'Passive radiator')],
  };
  if (['integrated', 'poweramps', 'preamps'].includes(k)) return {
    tech: [...has(/\bhybrid\b/gi, 'Hybrid', head), ...has(/\b(?:valve|tube)\b/gi, 'Valve', head), ...has(/solid[- ]state|MOSFET|bipolar|transistor/gi, 'Solid state', head)],
    techBody: [...has(/\b(?:KT\d+|EL34|EL84|300B|2A3|845|211|6550|ECC8\d|12AX7|12AU7|6SN7|6922|6H30|E88CC)\b/g, 'Valve', body), ...has(/\b(?:MOSFETs?|bipolar|transistors?|solid[- ]state|JFETs?)\b/gi, 'Solid state', body)],
    cls: all(t, /\bclass[- ](A\/AB|AB|A|D|G|H|T)\b/gi, (m) => `Class ${m[1].toUpperCase()}`),
    se: has(/single-ended (?:triode|pentode|valve|tube|class)|\bSET\b/g, 'Single-ended'),
    watts: all(t, /(?<![\d.,])(\d{1,3}(?:,\d{3})?|\d{1,4}(?:\.\d)?)\s?(?:W|watts)\b(?=[^.;]{0,40}?(?:8\s?(?:Ω|ohms?)|eight ohms|per channel|a channel|a side|each))/g, (m) => +m[1].replace(',', '')),
  };
  if (['dacs', 'streamers', 'players'].includes(k)) return {
    dsd: dsd(t), dsdAny: has(/\bDSD\b/g, 1),
    conv: [...has(/\bR-?2R\b|resistor ladder|ladder DAC|ladder converter|discrete ladder/gi, 'Ladder (R2R)'), ...has(/delta[- ]sigma|\bESS\b|\bSabre\b|\bAKM\b|AK4\d{3}/g, 'Delta-sigma'), ...has(/\bRing DAC\b|\bFPGA\b/g, 'Own design')],
    tube: has(/\b(?:valve|tube)\b/gi, 'Valve'), nos: has(/non-?oversampling|\bNOS\b/g, 'NOS'), sacd: has(/\bSACD\b/g, 'SACD', head),
  };
  if (k === 'turntables') return {
    drive: [...has(/belt[- ]driv\w*/gi, 'Belt drive'), ...has(/direct[- ]driv\w*/gi, 'Direct drive'), ...has(/idler/gi, 'Idler drive'), ...has(/(?:string|thread|tape|rim)[- ]driv\w*/gi, 'Thread, tape or rim drive')],
    susp: [...has(/\b(?:suspended|sprung|air[- ]suspension|spring[- ]suspen\w*)\b/gi, 'Suspended'), ...has(/\b(?:unsuspended|no suspension|without suspension|mass[- ]load\w*|high-mass|rigid plinth)\b/gi, 'Unsuspended')],
    air: has(/air[- ]bearing/gi, 'Air bearing'), vac: has(/vacuum (?:hold|clamp|suction)\w*|vacuum[- ]hold/gi, 'Vacuum hold-down'),
  };
  if (k === 'cartridges') return { gen: [...has(/moving[- ]coil|\bMC\b/g, 'Moving coil'), ...has(/moving[- ]magnet|\bMM\b/g, 'Moving magnet'), ...has(/moving[- ]iron/gi, 'Moving iron'), ...has(/\boptical\b/gi, 'Optical')] };
  return {};
}

const only = (h: Hit[] = []): Fact | undefined => { const u = uniq(h.map((x) => x.v)); return u.length === 1 ? u[0] : undefined; };
// The figure a maker states: the specification table first, then a sentence that says "rated", "quoted", "official".
const stated = (h: Hit[], re: RegExp) => only(h.filter((x) => re.test(x.s))) ?? only(h);

/** The facts of one article. `id` finds the hand-settled ones: a value there wins, `null` means the article does not say. */
export function facts(id: string, k: string, a: Source): Facts {
  const h = read(k, a); const f: Record<string, Fact | Fact[] | undefined> = {};
  const row = (re: RegExp) => (a.specs ?? []).find(([x]) => re.test(x))?.[1];
  const num = (v: string | undefined, re: RegExp) => { const m = v?.match(re); return m ? +m[1].replace(',', '') : undefined; };
  const head = `${a.type ?? ''} . ${(a.specs ?? []).map(([x, y]) => `${x}: ${y}`).join(' ; ')}`;
  if (k === 'loudspeakers') {
    f.form = only(h.form); f.ways = only(ways(head)) ?? only(h.ways);
    f.sens = num(row(/sensitiv|efficien/i), /(\d{2,3}(?:\.\d+)?)\s?dB/) ?? stated(h.sens.filter((x) => /sensitiv|efficien|2\.83|per watt|\/W|one watt/i.test(x.s)), /rated|quoted|official|specified/i);
    f.load = only(h.load); f.design = h.horn.length ? 'Horn' : h.stat.length ? 'Panel or ribbon' : h.open.length ? 'Open baffle' : undefined; f.active = h.active.length ? 'Active' : undefined;
  } else if (['integrated', 'poweramps', 'preamps'].includes(k)) {
    const cls = only(h.cls.map((x) => ({ ...x, v: x.v === 'Class AB' ? 'Class A/AB' : x.v })));
    f.tech = only(h.tech.filter((x) => x.v === 'Hybrid')) ?? only(h.tech) ?? only(h.techBody) ?? (cls === 'Class D' ? 'Solid state' : undefined);
    if (k !== 'preamps') { f.cls = only(all(head, /\bclass[- ](A\/AB|AB|A|D|G|H|T)\b/gi, (m) => `Class ${m[1].toUpperCase().replace(/^AB$/, 'A/AB')}`)) ?? (h.cls.length > 2 ? cls : undefined); f.watts = num(row(/^(rated |output |continuous )?(power|output)\b(?! (stage|valve|tube|device|imped))/i), /([\d,]+(?:\.\d+)?)\s?W/) ?? stated(h.watts, /rated|rating|official|specified/i); }
    if (k !== 'preamps' && h.se.length > 1 && f.tech === 'Valve') f.se = 'Single-ended';
  } else if (['dacs', 'streamers', 'players'].includes(k)) {
    const d = h.dsd.map((x) => +x.v); f.dsd = d.length ? Math.max(...d) : undefined;
    f.conv = only(h.conv.filter((x) => x.v !== 'Own design').map((x) => ({ ...x, v: x.v === 'Delta-sigma' ? 'Delta-sigma chip' : x.v }))); f.sacd = h.sacd.length ? 'Plays SACD' : undefined;
    if (/\b(valve|tube)\b/i.test(`${a.type} ${JSON.stringify(a.specs ?? [])}`)) f.tube = 'Valve output';
  } else if (k === 'turntables') {
    f.drive = only(h.drive); f.susp = only(h.susp); f.air = h.air.length > 1 ? 'Air bearing' : undefined; f.vac = h.vac.length > 1 ? 'Vacuum hold-down' : undefined;
  } else if (k === 'cartridges') f.gen = only(h.gen);
  for (const [x, v] of Object.entries((SETTLED as Record<string, Record<string, Fact | null>>)[id] ?? {})) f[x] = v ?? undefined;
  return Object.fromEntries(Object.entries(f).filter(([, v]) => v !== undefined && v !== '')) as Facts;
}
