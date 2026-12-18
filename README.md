# Reveal : high-end audio journal

Static site built with Astro. English content lives in `src/content/articles/*.md` (one file per review, comparison or essay; schema in `src/content.config.ts`).

- `npm install` then `npm run dev` (local) or `npm run build` (output in `dist/`).
- Routes: `/` home, `/<section>/` listing, `/<section>/<slug>/` article, `/search/` (reads `/search-index.json`).
- Design system: `src/styles/global.css` (colours, type, grid) and `src/components/Sprites.astro` (SVG drawings until press-kit photos arrive).
- Deploy: Cloudflare Pages, build command `npm run build`, output directory `dist`. Set the real domain in `astro.config.mjs` (`site`) and `public/robots.txt`.
- All article text, consensus scores and percentages are sample content marked as such on the page.

## Deploy (test hosting)

`.github/workflows/deploy.yml` builds both editions and checks links on every push. A push to `main` (or a manual run in the Actions tab) deploys:

- English: https://reveal-magazine.pages.dev (Cloudflare Pages project `reveal-magazine`, production)
- Vietnamese: https://vi.reveal-magazine.pages.dev (branch alias `vi` of the same project)

and tags the commit `release-YYYY-MM-DD-HHMM` (Vietnam time), so every published version stays in git. Cloudflare also keeps every deployment (Pages > reveal-magazine > Deployments > Rollback).

Needs one repository secret: `CLOUDFLARE_API_TOKEN` (Cloudflare API token with Account > Cloudflare Pages > Edit).
