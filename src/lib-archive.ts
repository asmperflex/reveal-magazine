import { getCollection } from 'astro:content';
import { LANG } from './lib';
import { wentUp, isoDay, byTrueDay } from './lib-dates';
import { LOCALE } from './i18n';
import site from './data/site.json';
// The archive, month by month: every published piece, grouped by month and then by morning.
export type Entry = Awaited<ReturnType<typeof getCollection<'articles'>>>[number];
export async function archive() {
  // Product profiles are the reference library, not daily reading.
  const all = (await getCollection('articles', (e) => e.data.kind !== 'profile')).sort(byTrueDay);
  const months = new Map<string, Entry[]>();
  all.forEach((e) => { const k = isoDay(wentUp(e.data)).slice(0, 7); months.set(k, [...(months.get(k) ?? []), e]); });
  return { all, months };
}
export const byDay = (list: Entry[]) => {
  const days = new Map<string, Entry[]>();
  list.forEach((e) => { const k = isoDay(wentUp(e.data)); days.set(k, [...(days.get(k) ?? []), e]); });
  return days;
};
const cap = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);
export const monthName = (k: string, withYear = true) => cap(new Date(k + '-01T00:00:00Z').toLocaleDateString(LOCALE, { month: 'long', ...(withYear ? { year: 'numeric' } : {}), timeZone: 'UTC' }));
export const dayName = (k: string) => new Date(k + 'T00:00:00Z').toLocaleDateString(LOCALE, { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' });
export const theme = (k: string) => {
  const m = (site as any).months?.[Number(k.slice(5, 7)) - 1];
  return m ? { title: LANG === 'vi' ? m.vi_title : m.title, dek: LANG === 'vi' ? m.vi_dek : m.dek, piece: m.piece as string | undefined } : undefined;
};
