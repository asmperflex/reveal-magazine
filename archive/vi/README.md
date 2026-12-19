# Vietnamese edition (archived)

The owner retired the Vietnamese edition on 2026-12-19: Reveal is English only.
Everything here is kept for reference and is **not built or deployed**.

- `content/vi`: hand translations that overrode English keys
- `content/articles-vi`: merged Vietnamese articles (output of `tools/merge-vi.py`)
- `content/drafts-vi`: Vietnamese drafts
- `data/`: Vietnamese brand data
- `tools/`: the merge scripts

To revive it: move these back to their old paths (`src/content/vi`, `src/content/articles-vi`,
`src/content/drafts/vi`, `src/data/`, `tools/`), restore the `build:vi` script, the language menu in
`src/components/Header.astro`, the `vi` entry in `src/data/site.json` editions and the VI deploy step.
The i18n dictionary (`src/i18n.ts`) and `REVEAL_LANG=vi` switches were left in the code.
