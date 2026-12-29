// Structured data (JSON-LD) shared by pages.
// No Product with offers, scores or pros and cons on articles: it was declared from 27 to 29 December 2026 and taken back
// at the owner's word after Google cut the site's impressions. Reveal sells nothing; the article is declared as it was before.
export const trail = (steps: [string, string][], site: URL) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: steps.map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: new URL(path, site).href })),
});
