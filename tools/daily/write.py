"""Step 2 of the daily edition: write one article per slot, then pass it through the editorial board.

For each slot in pipeline/config.json (6 per day):
  1. Writer (Claude) drafts 600-900 words from today's inbox items + what Reveal already published.
  2. House rules (rules.py) are checked; failures go back to the writer.
  3. Editorial board, three voices, each with a veto:
       - Audiophile (expert): terminology, facts, whether the gear deserves the page, tone for a seasoned listener.
       - Architect/QA (form): structure, headline/dek length, readability on mobile, house style.
       - PM/CTO (final): publish / revise / reject.
     "revise" loops back to the writer with notes, up to max_review_rounds.
  4. Approved pieces are written to src/content/articles/<slug>.md with ai: true, sample: false.
The board's verdicts are saved to pipeline/editions/<date>.json and become the pull request text.
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, ROOT, STATE, cfg, dump_md, llm_json, load_json, log, read_article, save_json, slugify, today, words
from rules import brand_ids, check
from links import autolink, product_index

STYLE = """You write for Reveal, an English-language magazine of ultra high-end and high-end audio, read by wealthy, experienced listeners.
The house charter (docs/editorial/TON-CHI.md and STYLEBOOK.md) is binding. Its essentials:

WHO WE ARE. Reveal never pretends to have listened. It is a curator (Global Audiophile Curator): it distils what ACTUAL OWNERS report
on serious forums (What's Best Forum, Audiogon, AudioShark, Audiophile Style, Head-Fi, Pink Fish Media...) and weighs it against the
professional press (Stereophile, The Absolute Sound, Hi-Fi News, SoundStage!...) and published measurements.
Never write "we listened", "in our room", "our system".
Strictly neutral, calm, sharp, objective. Never advertise, sell or urge anyone to buy. Name the caveats the maker never publishes.

VOICE. Polished, lucid English in the manner of The New Yorker or Monocle, with Stereophile's technical depth. Concise and dense
with information, like an expensive reference book that respects its reader. Short paragraphs (2-4 sentences). British spelling.
Every paragraph carries at least one concrete fact: a name, a number, a material, a pairing, a room size, an attributed owner
report, a measured value. A sentence that would fit any product is cut. At most two em dashes.
Banned (the gate rejects them): delve, testament to, elevate, game-changer, symphony of sound, unparalleled, tapestry, in the realm of,
embark, breathtaking, nestled, sonic nirvana, unrivalled, second to none, look no further, whether you're, in conclusion,
it's worth noting, at the end of the day, must-have, buy now, don't miss, masterpiece, seamless, boasts, immersive, revolutionary,
stunning, jaw-dropping, next level, truly remarkable, a feast for, sheer, nothing short of, rest assured, unlock, harness, holy grail.

MANDATORY STRUCTURE (it serves the one-third reading gate):
1. THE HOOK, about one third of the body, no heading: open straight on the problem. A paradox, a hard pairing question, or the most
   contested opinion among owners. No social opening, no recital of the maker's specifications.
2. Then a line containing exactly <!-- cut --> (it must fall between 25% and 40% of the body's words).
3. THE DEEP SYNTHESIS. For a review, exactly these four ## sections, in this order:
   ## The rooms and systems   (who owns it and with what: amplifiers, sources, room sizes, as the posts state them)
   ## Where owners agree      (the qualities that make people keep it: silence, imaging, musicality, bass...)
   ## The caveats             (fussiness, partnering, room demands, service, resale: what the maker never says)
   ## System synergy          (who it is for, what to pair it with, what to avoid)
   For an essay: two to four ## sections of your own after the cut, ending on practical guidance.

HONESTY (non-negotiable):
- Synthesis, not copying. Attribute every opinion ("a What's Best Forum owner running it with CH Precision M1.1 monoblocks reports...").
  Use usernames only if the material shows them. Never invent a username, quote, room, pairing, price, specification or date.
- If the owner record is thin (few real owners, mostly show impressions), say so plainly: that is information too.
- Direct quotations at most 25 words each, at most two per article, source in `sources`.
- Every URL must be copied exactly from the material. Never write a URL yourself.
- A review cites at least four sources, including at least two owner-forum threads and at least one press review.
  An essay cites at least two; any claim about what owners say needs a forum source.
- Only gear that belongs in the magazine: nothing under the category's price floor. Ultra high-end houses lead.
- Every price is a REFERENCE price: give its source, year and market ("about $48,900 in the US, per Stereophile, 2025").
  Never write that a product "sells for", "costs" or "is priced at" as an offer; never quote a dealer deal. In frontmatter
  `price` holds the figure only (the site labels it "Ref. price").
- Specifications are as the maker publishes them; where it matters, point the reader to the maker's official documentation."""

ARTICLE = {
    'type': 'object', 'additionalProperties': False,
    'required': ['kind', 'title', 'seoTitle', 'dek', 'summary', 'brand', 'product', 'tier', 'body', 'pros', 'cons', 'sources', 'pull', 'mentions'],
    'properties': {
        'kind': {'type': 'string', 'enum': ['review', 'essay']},
        'title': {'type': 'string', 'description': 'Headline, at most 68 characters, evocative but clear'},
        'seoTitle': {'type': 'string', 'description': 'Plain search title, at most 60 characters'},
        'dek': {'type': 'string', 'description': 'Standfirst, one or two sentences, at most 180 characters'},
        'summary': {'type': 'string', 'description': 'Listing summary, at most 160 characters'},
        'brand': {'type': 'string', 'description': 'Brand id from the list given, or empty string'},
        'product': {'type': 'string', 'description': 'Product name for a review, else empty string'},
        'tier': {'type': 'string', 'enum': ['ultra', 'high']},
        'body': {'type': 'string', 'description': 'Markdown body, no title: hook (no heading, ~1/3), a line <!-- cut -->, then the deep synthesis. Review 950-1250 words with exactly the four required ## sections; essay 750-1000 words'},
        'pros': {'type': 'array', 'items': {'type': 'string'}, 'description': 'For reviews: 3-4 qualities owners and critics agree on, each concrete; else empty'},
        'cons': {'type': 'array', 'items': {'type': 'string'}, 'description': 'For reviews: 2-3 real caveats owners report; else empty'},
        'pull': {'type': 'string', 'description': 'One memorable sentence from the body, for a pull quote'},
        'mentions': {'type': 'array', 'description': 'Every specific device the body names (full name with brand, e.g. "Magico M3")',
                     'items': {'type': 'object', 'additionalProperties': False, 'required': ['brand', 'product', 'category'],
                               'properties': {'brand': {'type': 'string', 'description': 'brand id from the list, or empty'},
                                              'product': {'type': 'string', 'description': 'full device name including the brand'},
                                              'category': {'type': 'string', 'enum': ['loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms', 'headphones']}}}},
        'sources': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['label', 'url'],
                    'properties': {'label': {'type': 'string'}, 'url': {'type': 'string'}}}},
    },
}

BOARD = {
    'type': 'object', 'additionalProperties': False, 'required': ['audiophile', 'editor', 'pm'],
    'properties': {
        'audiophile': {'type': 'object', 'additionalProperties': False, 'required': ['pass', 'quality', 'notes'],
                       'properties': {'pass': {'type': 'boolean'}, 'quality': {'type': 'integer', 'description': '1-10: depth, accuracy, would a seasoned owner learn something'}, 'notes': {'type': 'string'}}},
        'editor': {'type': 'object', 'additionalProperties': False, 'required': ['pass', 'quality', 'notes'],
                   'properties': {'pass': {'type': 'boolean'}, 'quality': {'type': 'integer', 'description': '1-10: writing, structure, luxury-magazine finish'}, 'notes': {'type': 'string'}}},
        'pm': {'type': 'object', 'additionalProperties': False, 'required': ['decision', 'notes'],
               'properties': {'decision': {'type': 'string', 'enum': ['publish', 'revise', 'reject']}, 'notes': {'type': 'string'}}},
    },
}

BOARD_SYSTEM = """You are Reveal's editorial desk under the Editor-in-chief (docs/editorial/BO-MAY.md), reviewing one draft for publication.
Three voices, each with a veto (JSON keys kept for the pipeline):
1. "audiophile" = the FACT-CHECK DESK, forty years with high-end systems. Check every claim, number, price, pairing, room and quotation
   against the material the writer had. Check terminology (class A bias, damping factor, VTA, jitter, sealed vs ported...).
   Fail anything invented, unattributed ("owners say" without a forum source), wrong, or outside the magazine's level.
2. "editor" = the LANGUAGE AND STRUCTURE DESK. Check the charter's voice (neutral, calm, sharp, never selling, never "we listened"),
   the hook (does it open on a real paradox or contested question, not a social opening?), the <!-- cut --> placement (about one third),
   the four required review sections in order, headline and dek (length, promise, no clickbait), paragraph density (every paragraph a
   concrete fact), banned clichés, British spelling, readability on a phone.
3. "pm" = the EDITOR-IN-CHIEF, final call. publish = ready as is. revise = fixable, give precise notes. reject = wrong topic,
   thin material, or any risk of misinformation or advertorial tone.
Rate quality 1-10 honestly. Below 8 is not publishable for readers who spend six figures on a system: say exactly what would lift it.
Thin, generic or promotional copy is a revise or a reject, never a publish. Notes must be concrete and actionable, in English."""


def board_ok(v):
    """Publish only what the whole board passes AND both experts rate at or above the bar (config min_quality)."""
    bar = cfg().get('min_quality', 8)
    return (v['audiophile']['pass'] and v['editor']['pass'] and v['pm']['decision'] == 'publish'
            and v['audiophile'].get('quality', 0) >= bar and v['editor'].get('quality', 0) >= bar)


def site_digest():
    out = []
    for f in sorted(os.listdir(ART)):
        if f.endswith('.md'):
            m, _ = read_article(os.path.join(ART, f))
            out.append({'slug': f[:-3], 'title': m.get('title'), 'category': m.get('category'), 'kind': m.get('kind'),
                        'brand': m.get('brand'), 'date': str(m.get('date')), 'summary': m.get('summary'),
                        'sources': [s.get('url') for s in m.get('sources', []) if s.get('url')]})
    return sorted(out, key=lambda a: a['date'], reverse=True)


def own_photo(product):
    """A review shows THAT device only: the photo already on its Reveal page (same `product`), else a file named after it.
    Returns (file name, credit) or None."""
    if not product:
        return None
    for f in sorted(os.listdir(ART)):
        if f.endswith('.md'):
            m, _ = read_article(os.path.join(ART, f))
            img = m.get('image') or {}
            if (m.get('product') or '').lower() == product.lower() and img.get('src'):
                return os.path.basename(img['src']), img.get('credit') or 'Manufacturer'
    key = slugify(product)
    d = os.path.join(ROOT, 'src', 'assets', 'photos')
    hits = sorted(f for f in os.listdir(d) if f.startswith(key))
    return (hits[0], 'Manufacturer') if hits else None


def pick_photo(c, cat, brand, used):
    """Essays only: a real photo of a relevant product (brand first, then the category pool)."""
    ph = c['photos']
    pool = (ph['by_brand'].get(brand) or []) + ph['by_category'].get(cat, [])
    fresh = [p for p in pool if p not in used] or pool
    if not fresh:
        return None
    name = fresh[0]
    credit = next((v for k, v in ph['credit_by_file_prefix'].items() if name.startswith(k)), 'Manufacturer')
    used.add(name)
    return name, credit


def write_slot(c, date, slot_cat, kinds, inbox, digest, brands, device_names, extra=''):
    items = inbox.get(slot_cat, [])
    recent = [a for a in digest if a['category'] == slot_cat][:12]
    allowed = {i['url'] for i in items} | {u for a in digest for u in a['sources']}
    floor = c['price_floor_usd'].get(slot_cat)
    material = {
        'date': date, 'category': slot_cat, 'allowed_kinds': kinds, 'price_floor_usd': floor,
        'brand_ids': brands,
        'todays_items': items,
        'already_published_in_this_category': recent,
        'devices_with_a_page_on_reveal': device_names,
    }
    task = (f"Write today's {slot_cat} piece for {date}.\n"
            "Choose the strongest story in today's items: a product owners and critics are discussing (kind=review) "
            "or a theme that helps a buyer think (kind=essay). Avoid repeating a topic already published in the last two weeks "
            "unless the news is genuinely new. If today's items are thin, write an essay that draws on what Reveal has already "
            "published in this category (link to it with relative links like /" + slot_cat + "/<slug>/) and on the sources listed there.\n\n"
            "Name devices by their full name (brand + model) so readers can find their pages; list each one in `mentions`.\n"
            + extra + "\n\nMaterial (JSON):\n" + json.dumps(material, ensure_ascii=False))
    notes, history = '', []
    for rnd in range(1 + c['max_review_rounds']):
        prompt = task + (f"\n\nThe editorial board asked for these changes to your previous draft:\n{notes}\n\nPrevious draft (JSON):\n{json.dumps(history[-1]['draft'], ensure_ascii=False)}" if notes else '')
        d = llm_json(STYLE, prompt, ARTICLE, effort=c.get('writer_effort', 'xhigh'), model=c['writer_model'])
        meta = {'title': d['title'], 'seoTitle': d['seoTitle'], 'kind': d['kind'], 'category': slot_cat, 'tier': d['tier'],
                'brand': d['brand'] or None, 'product': d['product'] or None, 'dek': d['dek'], 'summary': d['summary'],
                'date': date, 'ai': True, 'sample': False, 'pros': d['pros'] or None, 'cons': d['cons'] or None,
                'pull': d['pull'] or None, 'sources': d['sources'], }
        if meta['brand'] and meta['brand'] not in brands:
            meta['brand'] = None
        problems = check(meta, d['body'], allowed)
        if d['kind'] not in kinds:
            problems.append(f"kind must be one of {kinds} for this slot")
        if problems:
            notes = 'House rules failed:\n- ' + '\n- '.join(problems)
            history.append({'round': rnd + 1, 'draft': d, 'rules': problems})
            log(f'[{slot_cat}] round {rnd + 1}: rules: {problems}')
            continue
        verdict = llm_json(BOARD_SYSTEM, f"Category: {slot_cat}. Price floor: ${floor}.\n\nMaterial the writer had (JSON):\n"
                           + json.dumps(material, ensure_ascii=False) + "\n\nDraft (JSON):\n" + json.dumps(d, ensure_ascii=False),
                           BOARD, effort='high', model=c['reviewer_model'])
        history.append({'round': rnd + 1, 'draft': d, 'board': verdict})
        log(f"[{slot_cat}] round {rnd + 1}: board {verdict['pm']['decision']}")
        ok = board_ok(verdict)
        if ok:
            meta['_mentions'] = d.get('mentions', [])
            return meta, d['body'], history
        if verdict['pm']['decision'] == 'reject':
            break
        notes = '\n'.join(f"{who}: {verdict[who]['notes']}" for who in ('audiophile', 'editor', 'pm'))
    return None, None, history


def main():
    c = cfg()
    date = today()
    inbox = load_json(os.path.join(PIPE, 'inbox', f'{date}.json'), {}).get('items', {})
    digest = site_digest()
    brands = sorted(brand_ids())
    sunday = __import__('datetime').date.fromisoformat(date).weekday() == 6
    only = set(filter(None, os.environ.get('REVEAL_SLOTS', '').split(',')))
    used_photos, edition = set(), {'date': date, 'pieces': []}
    idx = product_index()
    device_names = sorted(idx)
    slots = [dict(s, category=s.get('sunday') if (sunday and s.get('sunday')) else s['category']) for s in c['slots']]
    for s in slots:
        cat = s['category']
        if only and cat not in only:
            continue
        try:
            meta, body, history = write_slot(c, date, cat, s['kinds'], inbox, digest, brands, device_names, s.get('extra', ''))
        except Exception as e:  # one failed slot never stops the edition
            log(f'[{cat}] failed: {e}')
            edition['pieces'].append({'category': cat, 'status': 'error', 'error': str(e)})
            continue
        entry = {'category': cat, 'rounds': len(history), 'board': [h.get('board') or {'rules': h.get('rules')} for h in history]}
        if not meta:
            entry['status'] = 'rejected'
            edition['pieces'].append(entry)
            continue
        mentions = meta.pop('_mentions', [])
        slug = slugify(meta['product'] or meta['title'])
        if os.path.exists(os.path.join(ART, slug + '.md')):
            slug = f'{slug}-{date}'
        if meta['kind'] == 'review':
            photo = own_photo(meta.get('product'))
        else:
            photo = pick_photo(c, cat, meta.get('brand'), used_photos)
        if photo:
            name, credit = photo
            alt = f"{meta.get('product') or meta['title']}" + (f", photograph: {credit}" if credit else '')
            meta = {'image': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio', 'credit': credit},
                    'thumb': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio'}, **meta}
        body, linked = autolink(body, idx, slug)
        meta['readMinutes'] = max(3, round(words(body) / 220))
        with open(os.path.join(ART, slug + '.md'), 'w') as f:
            f.write(dump_md(meta, body))
        entry.update({'photo': 'ok' if photo else 'missing', 'status': 'approved', 'slug': slug, 'title': meta['title'], 'kind': meta['kind'], 'words': words(body),
                      'mentions': mentions, 'linked': linked})
        edition['pieces'].append(entry)
    save_json(os.path.join(PIPE, 'editions', f'{date}.json'), edition)
    # remember used sources so tomorrow does not repeat them
    seen = set(load_json(os.path.join(STATE, 'seen.json'), []))
    for p in edition['pieces']:
        if p.get('slug'):
            m, _ = read_article(os.path.join(ART, p['slug'] + '.md'))
            seen |= {s['url'] for s in m.get('sources', []) if s.get('url')}
    save_json(os.path.join(STATE, 'seen.json'), sorted(seen)[-5000:])
    ok = sum(p['status'] == 'approved' for p in edition['pieces'])
    log(f'edition {date}: {ok} approved of {len(edition["pieces"])}')
    print(ok)


if __name__ == '__main__':
    main()
