// Structured data (JSON-LD) of the product an article is about, as Google's product and review snippets read it.
// Google wants a Product to carry a review, a rating or an offer: with none of the three, no Product is declared.
type Piece = { product?: string; summary: string; score?: number; price?: string };
type Around = { canonical: string; image: string; iso: string; brand?: string; outlets: number };

// One plain amount in dollars or euros: "$138,000 / pair, US, 2025". Ranges, other currencies, second-hand prices and
// prices of long ago (at launch, when new, before 2000) give nothing: nobody can buy at them.
const PAST = /\b(used|second-hand|pre-owned|discontinued|launch|when new|original(?:ly)?|1[89]\d\ds?)\b/i;
const AMOUNT = /^(?:(?:about|around|approx\.?|from|c\.)\s+)?(US\$|\$|€)\s?(\d{1,3}(?:[,.]\d{3})+|\d+)(\.\d{2})?(?:\s?(?:USD|EUR))?$/i;
export function amountOf(price = '') {
  const m = price.split(/ \/ |, | \(/)[0].trim().match(AMOUNT);
  if (!m || PAST.test(price)) return undefined;
  return { price: m[2].replace(/[,.]/g, '') + (m[3] ?? ''), priceCurrency: m[1] === '€' ? 'EUR' : 'USD' };
}

export function productOf(d: Piece, a: Around) {
  const amount = amountOf(d.price);
  if (!d.product || (!d.score && !amount)) return undefined;
  const rating = { ratingValue: String(d.score), bestRating: '5' };
  return {
    '@context': 'https://schema.org', '@type': 'Product', '@id': `${a.canonical}#product`,
    name: d.product, description: d.summary, image: a.image,
    ...(a.brand ? { brand: { '@type': 'Brand', name: a.brand } } : {}),
    ...(d.score ? {
      review: {
        '@type': 'Review', url: a.canonical, datePublished: a.iso,
        author: { '@type': 'Organization', name: 'The Reveal Panel' },
        reviewRating: { '@type': 'Rating', ...rating, worstRating: '1' },
      },
      // The count is the one the page shows as "Sources weighed".
      aggregateRating: { '@type': 'AggregateRating', ...rating, worstRating: '1', reviewCount: String(Math.max(1, a.outlets)) },
    } : {}),
    ...(amount ? { offers: { '@type': 'Offer', url: a.canonical, ...amount } } : {}),
  };
}
