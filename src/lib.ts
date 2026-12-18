import brandList from './data/brands.json';
import { tr, LOCALE } from './i18n';
export { tr, LANG } from './i18n';
export const SITE_NAME = 'Reveal';
export const TAGLINE = tr('Hi-End & Ultra Hi-End Magazine');
// main: shown in the navigation and on the home page. Headphones stay a minor section (footer and search only).
export const CATS = {
  loudspeakers: { name: tr('Loudspeakers'), art: 'spk', main: true, dek: tr('The last link in the chain, and the first thing you see. Floorstanders and stand-mounts that turn a room into a concert hall.') },
  amplification: { name: tr('Amplification'), art: 'amp', main: true, dek: tr('Power with poise. Preamplifiers, power amplifiers and integrateds that grip a loudspeaker and never let go.') },
  digital: { name: tr('Digital'), art: 'dac', main: true, dek: tr('Converters, streamers and clocks for listeners who want their files to breathe like tape.') },
  analogue: { name: tr('Analogue'), art: 'tt', main: true, dek: tr('Turntables, tonearms, cartridges and phono stages: the slow, tactile ritual of the groove.') },
  cables: { name: tr('Cables'), art: 'cbl', main: true, dek: tr('Interconnects, speaker cables and power cords: the most debated metres in high-end audio, weighed honestly.') },
  rooms: { name: tr('Rooms & power'), art: 'room', main: true, dek: tr('Acoustics, power and support: the invisible components every great system stands upon.') },
  headphones: { name: tr('Headphones'), art: 'hp', main: false, dek: tr('A private listening room. Occasional notes on flagship headphones for the hours when the main system must rest.') },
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
export const dayOfYear = (d = TODAY) => Math.floor((+d - Date.UTC(d.getUTCFullYear(), 0, 0)) / 864e5);
export const fmtDay = (d: Date) => d.toLocaleDateString(LOCALE, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Asia/Ho_Chi_Minh' });
export const isComparison = (k: string) => k === 'compare' || k === 'segment';
