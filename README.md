# Reveal : high-end audio journal

Static site built with Astro. English content lives in `src/content/articles/*.md` (one file per review, comparison or essay; schema in `src/content.config.ts`).

- `npm install` then `npm run dev` (local) or `npm run build` (output in `dist/`).
- Routes: `/` home, `/<section>/` listing, `/<section>/<slug>/` article, `/search/` (reads `/search-index.json`).
- Design system: `src/styles/global.css` (colours, type, grid) and `src/components/Sprites.astro` (SVG drawings until press-kit photos arrive).
- Deploy: Cloudflare Pages, build command `npm run build`, output directory `dist`. Set the real domain in `astro.config.mjs` (`site`) and `public/robots.txt`.
- All article text, consensus scores and percentages are sample content marked as such on the page.

## Deploy (test hosting)

`.github/workflows/deploy.yml` builds the site and checks links once per pull request (a branch without one builds nothing). A push to `main` (or a manual run in the Actions tab) deploys:

- English: https://revealacoustic.com (also at https://reveal-magazine.pages.dev; Cloudflare Pages project `reveal-magazine`, production)
- Vietnamese: https://vi.reveal-magazine.pages.dev (branch alias `vi` of the same project)

and tags the commit `release-YYYY-MM-DD-HHMM` (Vietnam time), so every published version stays in git. Cloudflare also keeps every deployment (Pages > reveal-magazine > Deployments > Rollback).

Needs one repository secret: `CLOUDFLARE_API_TOKEN` (Cloudflare API token with Account > Cloudflare Pages > Edit).

## Daily edition

Every morning GitHub Actions gathers owner reports from forums worldwide, has Claude write five candidate pieces under Rule no. 1 (docs/editorial/QUY-TAC-SO-1.md), runs the language, sameness and editorial checks, and opens a pull request for the owner; two or more pieces go live each morning (`daily-edition.yml`, ~05:00 Vietnam time). `publish.yml` merges approved editions at 09:00 and deploys; `weekly-report.yml` posts a traffic and affiliate report every Monday. Setup and runbook (Vietnamese): [docs/DAILY.md](docs/DAILY.md).
