import { defineConfig } from 'astro/config';

// The address readers see. The Cloudflare project keeps its own, reveal-magazine.pages.dev (server/env.ts).
export default defineConfig({
  // Each language edition is its own site (REVEAL_LANG=vi builds the Vietnamese one into dist-vi).
  site: process.env.REVEAL_LANG === 'vi' ? 'https://vi.reveal-magazine.pages.dev' : 'https://revealacoustic.com',
  outDir: process.env.REVEAL_LANG === 'vi' ? './dist-vi' : './dist',
  trailingSlash: 'always',
  // Sitemap: src/pages/sitemap.xml.ts (one file, every page).
  build: { inlineStylesheets: 'always' },
});
