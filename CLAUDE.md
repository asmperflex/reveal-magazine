# Reveal

English-only static magazine (Astro) about hi-end audio. The owner, Cheetah, speaks Vietnamese: answer in Vietnamese.
Pushing to `main` puts the site live, so work on a branch and merge only when Cheetah says so.

- Rules for every article: `docs/editorial/QUY-TAC-SO-1.md`, `docs/editorial/STYLEBOOK.md`.
- Importing Cheetah's drafts ("đưa bài 11 đến 30"): follow `docs/IMPORT-BAI.md`. What is done: `pipeline/imported.json`.
- Daily edition: `docs/DAILY.md`. PDF and mail: `docs/PDF-MAIL.md`.
- Before a pull request: `python3 tools/editorial_gate.py`, `npx astro build`, `python3 tools/linkcheck.py dist`.
- `date` is the running order only; the date shown to readers and search engines is `updated`, the day the piece really went up (`src/lib-dates.ts`). Never set it to another day.
- Articles already published keep their date and page frame. New batches go behind the oldest day: `tools/shelve.py`.
