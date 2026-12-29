// Structured data (JSON-LD) of the product an article is about, as Google's product and review snippets read it.
// Google wants a Product to carry a review, a rating or an offer: with none of the three, no Product is declared.
// Our score is never declared: it is drawn from other outlets' reviews, and Google forbids declaring ratings gathered elsewhere.
// What is ours is the editorial reading: what a piece finds in favour and against, declared only where the page prints both lists.
type Piece = { product?: string; price?: string; pros?: string[]; cons?: string[] };
type Around = { canonical: string; image: string; iso: string; brand?: string; description: string; ending: string };
const PRINTS_BOTH = ['columns', 'debate', 'checklist', 'night', 'balance', 'figures', 'brief']; // components/Ending.astro

// One plain amount in dollars or euros: "$138,000 / pair, US, 2025". Ranges, other currencies, second-hand prices and
// prices of long ago (at launch, when new, before 2000) give nothing: nobody can buy at them.
const PAST = /\b(used|second-hand|pre-owned|discontinued|launch|when new|original(?:ly)?|1[89]\d\ds?)\b/i;
const AMOUNT = /^(?:(?:about|around|approx\.?|from|c\.)\s+)?(US\$|\$|€)\s?(\d{1,3}(?:[,.]\d{3})+|\d+)(\.\d{2})?(?:\s?(?:USD|EUR))?$/i;
export function amountOf(price = '') {
  const m = price.split(/ \/ |, | \(/)[0].trim().match(AMOUNT);
  if (!m || PAST.test(price)) return undefined;
  return { price: m[2].replace(/[,.]/g, '') + (m[3] ?? ''), priceCurrency: m[1] === '€' ? 'EUR' : 'USD' };
}

const notes = (xs: string[]) => ({ '@type': 'ItemList', itemListElement: xs.map((name, i) => ({ '@type': 'ListItem', position: i + 1, name })) });

export function productOf(d: Piece, a: Around) {
  const amount = amountOf(d.price);
  const pros = d.pros ?? [], cons = d.cons ?? [];
  const reads = pros.length > 0 && cons.length > 0 && PRINTS_BOTH.includes(a.ending);
  if (!d.product || (!reads && !amount)) return undefined;
  return {
    '@context': 'https://schema.org', '@type': 'Product', '@id': `${a.canonical}#product`,
    name: d.product, description: a.description, image: a.image,
    ...(a.brand ? { brand: { '@type': 'Brand', name: a.brand } } : {}),
    ...(reads ? {
      review: {
        '@type': 'Review', name: `${d.product} review`, url: a.canonical, datePublished: a.iso,
        author: { '@type': 'Organization', name: 'Reveal editorial panel' },
        positiveNotes: notes(pros), negativeNotes: notes(cons),
      },
    } : {}),
    ...(amount ? { offers: { '@type': 'Offer', url: a.canonical, ...amount } } : {}),
  };
}

export const trail = (steps: [string, string][], site: URL) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: steps.map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: new URL(path, site).href })),
});
