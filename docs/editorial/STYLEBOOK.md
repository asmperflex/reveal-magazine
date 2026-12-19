# Reveal stylebook (binding on every writer, human or AI)

Read `TON-CHI.md` first. `tools/editorial_gate.py` enforces everything marked **[gate]**; the build fails otherwise.

## Who we are on the page
Reveal is a curator, not a reviewer with a listening room. We read what **actual owners** report on serious forums (What's Best Forum, Audiogon, AudioShark, Audiophile Style, Head-Fi, Audio Asylum, Pink Fish Media, hifi-wigwam, Steve Hoffman, StereoNET forums) and weigh it against the professional press (Stereophile, The Absolute Sound, Hi-Fi News, SoundStage!, Positive Feedback, The Audio Beat, Part-Time Audiophile, 6moons, StereoNET) and published measurements. We never write "we listened", "in our room", "our system". Neutral, calm, sharp. No selling, no calls to buy, no superlatives without evidence.

## Voice
English: New Yorker / Monocle poise, Stereophile depth. Short paragraphs of real information. Every paragraph must carry at least one concrete fact: a name, a number, a material, a pairing, a room size, a quoted owner, a measured value. A sentence that would fit any product is cut.

**Banned [gate]** (case-insensitive, also in frontmatter): delve, testament to, elevate, game-changer, game changer, symphony of sound, unparalleled, tapestry, in the realm of, embark, breathtaking, nestled, sonic nirvana, unrivalled, unrivaled, second to none, look no further, whether you're, in conclusion, it's worth noting, at the end of the day, must-have, buy now, don't miss, masterpiece, seamless, seamlessly, boasts, immersive, revolutionary, stunning, jaw-dropping, sonic bliss, audio nirvana, next level, take it to the next level, truly remarkable, a feast for, sheer, nothing short of, rest assured, unlock, harness, holy grail, best in the world, the best speaker, perfect sound.
Vietnamese banned [gate]: mua ngay, đừng bỏ lỡ, không thể bỏ qua, đỉnh cao của đỉnh cao, bản giao hưởng âm thanh, trải nghiệm tuyệt vời, hoàn hảo tuyệt đối, siêu phẩm, thần thánh, đẳng cấp vượt trội, hãy sở hữu.

## Structure [gate]
Body (after frontmatter) for review, compare, essay, philosophy, segment:

```
Hook paragraphs (no heading, or one heading). About one third of the body.

<!-- cut -->

## ...the deep synthesis...
```
The `<!-- cut -->` marker must sit between 25% and 40% of the body's words. The Hook opens on the problem: a paradox, a hard pairing question, the most contested owner opinion. No "In the world of high-end audio…", no spec recital.

Reviews must contain exactly these four H2 sections after the cut, in this order **[gate]**:
- `## The rooms and systems` — who owns it and with what: amplifiers, sources, room sizes, named where the forum post names them ("a WBF member running it with CH Precision M1.1 monos in a 7 × 11 m room").
- `## Where owners agree` — the qualities that make people keep it.
- `## The caveats` — what the maker never says: load, set-up, room, reliability, service, resale, fussiness.
- `## System synergy` — who it is for, what to pair, what to avoid.

Vietnamese equivalents (same order): `## Phòng nghe và hệ thống`, `## Điều chủ sở hữu đồng thuận`, `## Mặt trái`, `## Phối ghép`.

Profiles (kind profile): open reference page, no cut. Sections `## The design`, `## Where it sits` and, where owner reports exist, `## What owners report` (with sources). VI: `## Thiết kế`, `## Vị trí trong dòng sản phẩm`, `## Chủ sở hữu nói gì`.

## Minimums [gate]
| kind | body words (EN) | sources | photo |
|---|---|---|---|
| review | 900 | 4, incl. ≥2 owner forum threads and ≥1 press review | image required |
| compare | 700 | 3, incl. ≥1 forum | image or thumb required |
| essay, philosophy | 700 | 2 | image required |
| segment | 600 | 2 | image required |
| profile | 280 | 1 | image required |

## Sourcing and honesty
- Every claim of the form "owners say / report / describe" must be traceable to a forum source in `sources`. Name the forum ("on What's Best Forum…"). Quote usernames only if the page shows them; never invent a username, a quote, a room size or a pairing.
- Prices are **reference prices** only (owner's rule, 2026-12-18): give the source, year and market ("$48,900 / pair (US, Stereophile 2024)"). The site labels every price "Ref. price"; never write that a product "sells for" or invite a purchase. Specs: maker or press, and the page reminds readers that official information is the manufacturer's. If unknown, leave it out.
- Every page carries the reference-only notice (template) and links to /legal/.
- Source labels say what the source is: `"What's Best Forum: Sasha V owners' thread"`, `"Stereophile: Sasha V review (2024)"`.
- `consensus` bars are allowed only with `consensusBasis` (e.g. "14 owner posts and 5 reviews read, Dec 2026"); each number = share of those sources praising the quality, rounded.
- No affiliate links, no dealer promotion, no "where to buy".

## Photos
Real photographs of the actual product from the maker's press material or a press review, credited in `credit`. Never another product, never a drawing. Detail crops are welcome. Dark-ground photos `tone: graphite`; light-ground `studio`/`white`.

## Vietnamese edition (retired by the owner on 2026-12-19: Reveal is English only; old VI files kept in archive/vi, not built. Rules below apply only if it returns)
Each piece has `src/content/vi/<slug>.md` overriding title, dek, summary, scoreNote, pros, cons, specs labels, image alt, and the full body in Vietnamese with the same structure and cut marker. Natural, elegant Vietnamese; product names, brand names and technical terms (class A, DAC, jitter, crossover) stay in their usual form. Length roughly matches the English (Vietnamese runs 1.1–1.5 × the English word count). Never machine-literal.
