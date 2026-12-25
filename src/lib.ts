import brandList from './data/brands.json';
import { tr, LOCALE } from './i18n';
export { tr, LANG } from './i18n';
export const SITE_NAME = 'Reveal';
export const TAGLINE = tr('Acoustic & Reference Journal');
// main: shown in the navigation and on the home page. Headphones were dropped as a section (2026-12-19).
export const CATS = {
  loudspeakers: { name: tr('Loudspeakers'), art: 'spk', main: true, dek: tr('The last link in the chain, and the first thing you see. Floorstanders and stand-mounts that turn a room into a concert hall.') },
  amplification: { name: tr('Amplification'), art: 'amp', main: true, dek: tr('Power with poise. Preamplifiers, power amplifiers and integrateds that grip a loudspeaker and never let go.') },
  digital: { name: tr('Digital'), art: 'dac', main: true, dek: tr('Converters, streamers and clocks for listeners who want their files to breathe like tape.') },
  analogue: { name: tr('Analogue'), art: 'tt', main: true, dek: tr('Turntables, tonearms, cartridges and phono stages: the slow, tactile ritual of the groove.') },
  cables: { name: tr('Cables'), art: 'cbl', main: true, dek: tr('Interconnects, speaker cables and power cords: the most debated metres in high-end audio, weighed honestly.') },
  rooms: { name: tr('Rooms & power'), art: 'room', main: true, dek: tr('Acoustics, power and support: the invisible components every great system stands upon.') },
} as const;
export type Cat = keyof typeof CATS;
export const MAIN = Object.entries(CATS).filter(([, c]) => c.main) as [Cat, (typeof CATS)[Cat]][];
export const KIND = { review: tr('Review'), profile: tr('Profile'), compare: tr('Head to head'), essay: tr('Essay'), philosophy: tr('Philosophy'), segment: tr('Across the tiers') } as const;
export const VIEWBOX: Record<string, string> = { spk: '0 0 120 300', spkF: '0 0 120 300', spkM: '0 0 120 300', amp: '0 0 300 150', dac: '0 0 300 110', tt: '0 0 300 190', hp: '0 0 220 220', room: '0 0 260 200', cbl: '0 0 300 160' };
export const TALL = (a: string) => a.startsWith('spk') || a === 'hp';
export const url = (e: { id: string; data: { category: string } }) => `/${e.data.category}/${e.id}/`;
export const fmtDate = (d: Date) => d.toLocaleDateString(LOCALE, { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
export const byDate = (a: any, b: any) => +b.data.date - +a.data.date;

const BN: Record<string, string> = Object.fromEntries(brandList.map((b: any) => [b.id, b.name]));
export const brandName = (id?: string) => (id ? BN[id] : undefined);
// Text for the typographic nameplate shown when a piece has no photograph.
export function plate(d: any): { top?: string; name: string } {
  if (d.kind === 'review' || d.kind === 'profile') { const b = brandName(d.brand) ?? ''; return { top: b, name: (d.product ?? d.title).replace(b, '').trim() || d.title }; }
  if (d.kind === 'compare') return { top: tr('Head to head'), name: (d.products ?? []).map((p: any) => p.short).join(' · ') };
  if (d.kind === 'philosophy') return { top: tr('Philosophy'), name: (d.houses ?? []).map((h: string) => BN[h]).join(' · ') || d.title.split(':')[0] };
  if (d.kind === 'segment') return { top: tr('Across the tiers'), name: CATS[d.category as Cat].name };
  return { top: tr('Essay'), name: CATS[d.category as Cat].name };
}
export const pic = (d: any) => d.thumb ?? d.image;
export const tierFirst = (a: any, b: any) => (a.data.tier === b.data.tier ? +b.data.date - +a.data.date : a.data.tier === 'ultra' ? -1 : 1);

// The build runs every morning; these pick what changes by day and by month.
// REVEAL_TODAY (YYYY-MM-DD) lets QA build the site as of another day, e.g. to check every rotating cover.
export const TODAY = process.env.REVEAL_TODAY ? new Date(process.env.REVEAL_TODAY) : new Date();
// The calendar day in Vietnam (UTC+7), as a running number: it turns at midnight there, whatever the hour of the build.
export const dayNumber = (d: Date) => Math.floor((+d + 7 * 36e5) / 864e5);
// Which cover today. A piece that came out today or yesterday takes it at once; otherwise all covers take turns, one a day.
// Turns follow a scrambled but fixed order, so that two pieces of one maker (neighbours by name) do not follow each other.
export function coverOf<T extends { id: string; data: { date: Date } }>(covers: T[], today = TODAY): T | undefined {
  const now = dayNumber(today);
  const fresh = covers.filter((e) => now - dayNumber(e.data.date) <= 1).sort((a, b) => byDate(a, b) || a.id.localeCompare(b.id))[0];
  const mix = (s: string) => [...s].reduce((h, c) => Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0, 2166136261);
  return fresh ?? [...covers].sort((a, b) => mix(a.id) - mix(b.id))[now % covers.length];
}
export const fmtDay = (d: Date) => d.toLocaleDateString(LOCALE, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Asia/Ho_Chi_Minh' });
export const isComparison = (k: string) => k === 'compare' || k === 'segment';
