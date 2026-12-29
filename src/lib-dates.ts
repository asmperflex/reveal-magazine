// Two dates live in an article's front matter. `date` is its place in the running order (tools/shelve.py keeps two to four a day);
// `updated` is the day it really went up. Readers and search engines are only ever told the second.
// Pieces that went straight to the front (the daily edition) have no `updated`: there the two are the same day.
type Dated = { date: Date; updated?: Date };
export const wentUp = (d: Dated) => d.updated ?? d.date;
export const isoDay = (d: Date) => d.toISOString().slice(0, 10);
// Newest first, by the true day; pieces of the same day keep their running order.
export const byTrueDay = (a: { data: Dated }, b: { data: Dated }) => isoDay(wentUp(b.data)).localeCompare(isoDay(wentUp(a.data))) || +b.data.date - +a.data.date;
