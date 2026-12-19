import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Temporary test domain; replace with the real domain once chosen.
export default defineConfig({
  // Each language edition is its own site (REVEAL_LANG=vi builds the Vietnamese one into dist-vi).
  site: process.env.REVEAL_LANG === 'vi' ? 'https://vi.reveal-magazine.pages.dev' : 'https://reveal-magazine.pages.dev',
  outDir: process.env.REVEAL_LANG === 'vi' ? './dist-vi' : './dist',
  trailingSlash: 'always',
  integrations: [sitemap({ xslURL: '/sitemap.xsl' })],
  build: { inlineStylesheets: 'always' },
});
