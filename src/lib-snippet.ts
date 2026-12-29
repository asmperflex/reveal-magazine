// The line under a search result. Many pieces open on a scene and name their component late, so the first 160 characters
// of the summary may not say what the piece is about. Those get a line made of facts the page already carries.
import { amountOf } from './lib-ld';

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
