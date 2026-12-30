// Structured data (JSON-LD) shared by pages.
// Owner's rule (30 December 2026): never declare a Product, an offer or a rating. Reveal sells nothing; a piece is an Article about a thing.
export const trail = (steps: [string, string][], site: URL) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: steps.map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: new URL(path, site).href })),
});
