// The line under a search result. Many pieces open on a scene and name their component late, so the first 160 characters
// of the summary may not say what the piece is about. Those get a line made of facts the page already carries.
// One plain amount in dollars or euros: "$138,000 / pair, US, 2025". Ranges, other currencies, second-hand prices and
// prices of long ago (at launch, when new, before 2000) give nothing: nobody can buy at them.
const PAST = /\b(used|second-hand|pre-owned|discontinued|launch|when new|original(?:ly)?|1[89]\d\ds?)\b/i;
const AMOUNT = /^(?:(?:about|around|approx\.?|from|c\.)\s+)?(US\$|\$|€)\s?(\d{1,3}(?:[,.]\d{3})+|\d+)(\.\d{2})?(?:\s?(?:USD|EUR))?$/i;
function amountOf(price = '') {
  const m = price.split(/ \/ |, | \(/)[0].trim().match(AMOUNT);
  if (!m || PAST.test(price)) return undefined;
  return { price: m[2].replace(/[,.]/g, '') + (m[3] ?? ''), priceCurrency: m[1] === '€' ? 'EUR' : 'USD' };
}

type Piece = { product?: string; summary: string; dek: string; price?: string; pros?: string[]; cons?: string[] };
const ROOM = 157; // Base.astro cuts there
const flat = (s: string) => s.normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g, '');
const stop = (s: string) => (/[.!?…]$/.test(s) ? s : `${s}.`);

export function snippetOf(d: Piece): string {
  // The model is the last words of the name ("Gibbon X" of "DeVore Fidelity Gibbon X"); the maker alone is not enough.
  const model = d.product?.split(' ').slice(-2).join(' ');
  if (!d.product || flat(d.summary.slice(0, ROOM)).includes(flat(model!))) return d.summary;
  const first = d.dek.match(/^.+?[.!?](?=\s|$)/)?.[0] ?? d.dek;
  // Only a price of today (amountOf leaves out second-hand and launch prices), with what it buys: "$15,700 per pair".
  const [sum, buys = ''] = (d.price ?? '').split(' / ');
  const unit = buys.match(/^(pair|each)\b/)?.[1];
  const price = amountOf(d.price) && sum.trim() + (unit === 'pair' ? ' per pair' : unit ? ' each' : '');
  let line = `${d.product}: ${stop(`${d.product}: ${d.dek}`.length <= ROOM ? d.dek : first)}`;
  for (const more of [price && `Ref. price ${stop(price)}`, d.pros?.[0] && `In favour: ${stop(d.pros[0])}`, d.cons?.[0] && `Against: ${stop(d.cons[0])}`])
    if (more && line.length + 1 + more.length <= ROOM) line += ` ${more}`;
  return line;
}
