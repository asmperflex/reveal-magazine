// Two dates live in an article's front matter. `date` is the day shown everywhere: on the page, in the archive, in RSS and in the
// structured data. tools/shelve.py keeps it to two to four pieces a day (owner's word, 2026-12-30).
// `updated` is the day a piece from a bulk batch went on the site; only the sitemap's lastmod uses it.
// The daily edition has no `updated`: there the two are the same day.
type Dated = { date: Date; updated?: Date };
export const wentUp = (d: Dated) => d.updated ?? d.date;
export const isoDay = (d: Date) => d.toISOString().slice(0, 10);
