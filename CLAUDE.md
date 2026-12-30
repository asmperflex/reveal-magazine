# Reveal

English-only static magazine (Astro) about hi-end audio. The owner, Cheetah, speaks Vietnamese: answer in Vietnamese.
Pushing to `main` puts the site live, so work on a branch and merge only when Cheetah says so.

- Rules for every article: `docs/editorial/QUY-TAC-SO-1.md`, `docs/editorial/STYLEBOOK.md`.
- Importing Cheetah's drafts ("đưa bài 11 đến 30"): follow `docs/IMPORT-BAI.md`. What is done: `pipeline/imported.json`.
- Daily edition: `docs/DAILY.md`. PDF and mail: `docs/PDF-MAIL.md`.
- Before a pull request: `python3 tools/editorial_gate.py`, `npx astro build`, `python3 tools/linkcheck.py dist`.
- `date` is the day shown everywhere, two to four pieces a day (Cheetah, 2026-12-30). `updated`, the day a batch went on the site, is for the sitemap only (`src/lib-dates.ts`).
- Articles already published keep their date and page frame. New batches go behind the oldest day: `tools/shelve.py`.
