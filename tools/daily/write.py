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

STYLE = """You write for Reveal, an English-language magazine of high-end and ultra high-end audio read by wealthy, experienced listeners.
Voice: lavish, elegant and persuasive, like a fine watch or wine magazine, yet every sentence carries information. Florid but never vague.
Short paragraphs (2-4 sentences). British spelling. Plain section headings that promise something (## heading). No lists in the body unless comparing.
Stance: Reveal celebrates the finest work in the art. Lead with what owners and critics love and why; let admiration carry the piece.
Caveats are few, fair and framed as considerations for the right buyer (room size, partnering, price), never as a takedown.
Generous, never dishonest: praise only what the sources support, and never hide a well-documented flaw.
Never use clichés such as delve, tapestry, testament to, game-changer, sonic nirvana, boasts, embark, unleash. At most two em dashes.

Editorial rules (non-negotiable):
- Synthesis, not copying. Paraphrase owners' and critics' opinions and say whose they are ("owners on What's Best Forum report...", "Stereophile's reviewer found...").
- Direct quotations only from press items, at most 25 words each, at most two per article, and the source must be in `sources`.
- Never invent facts, prices, specifications, dates, measurements or reviewer names. If a fact is not in the material, leave it out.
- Only gear that belongs in the magazine: no budget products, nothing under the category's price floor. Ultra high-end houses lead.
- Every URL you use must be copied exactly from the material provided. Never write a URL yourself.
- Reveal's readers are wealthy and discerning: they do not read thin or generic copy. Every paragraph must give them something
  concrete: a fact (topology, materials, driver complement, power, price), a named comparison with a rival, an attributed listening
  impression, or system and room advice. No filler, no throat-clearing introductions, no restating the obvious.
- Cite at least three distinct sources for a review and two for an essay, drawn from the material.
- The reader is deciding what to buy: end with practical guidance (what to audition, what to pair it with, who it suits)."""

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
        'body': {'type': 'string', 'description': 'Markdown body, 650-850 words, at least three ## sections, no title'},
        'pros': {'type': 'array', 'items': {'type': 'string'}, 'description': 'For reviews: 3-4 strengths owners and critics agree on; else empty'},
        'cons': {'type': 'array', 'items': {'type': 'string'}, 'description': 'For reviews: 2-3 caveats; else empty'},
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

BOARD_SYSTEM = """You are Reveal's editorial board, three people reviewing one draft for publication this morning.
1. The audiophile: forty years with high-end systems. Checks every claim against the material, technical terms (class A bias, damping factor, VTA, jitter, sealed vs ported...), whether the product deserves the page, and whether a seasoned owner would nod or wince. Fails anything invented, wrong, or above/below the magazine's level.
   The magazine's stance is warm and admiring (it celebrates great gear) but must stay truthful: fail invented praise as firmly as invented facts.
2. The editor (architect/QA): checks structure, headline and dek (length, promise, no clickbait), rhythm, paragraph length, readability on a phone, that the tone is generous and persuasive for a wealthy buyer without becoming an advert, house rules (quotes <= 25 words with source, no invented URLs, British spelling, no clichés).
3. The PM/CTO: makes the final call. publish = ready as is. revise = fixable, give precise notes. reject = wrong topic, thin material or risk of misinformation.
Rate quality 1-10 honestly. Below 8 is not good enough for readers who spend six figures on a system: say exactly what would lift it
(missing facts, a comparison a buyer would expect, vague praise, weak opening, generic sentences). Thin or generic copy is a revise, never a publish.
Be strict: the magazine's reputation and its affiliate income depend on it. Notes must be concrete and actionable, in English."""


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


def pick_photo(c, cat, brand, used):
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
        photo = pick_photo(c, cat, meta.get('brand'), used_photos)
        if photo:
            name, credit = photo
            alt = f"{credit}, manufacturer photograph"
            meta = {'image': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio', 'credit': credit},
                    'thumb': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio'}, **meta}
        body, linked = autolink(body, idx, slug)
        meta['readMinutes'] = max(3, round(words(body) / 220))
        with open(os.path.join(ART, slug + '.md'), 'w') as f:
            f.write(dump_md(meta, body))
        entry.update({'status': 'approved', 'slug': slug, 'title': meta['title'], 'kind': meta['kind'], 'words': words(body),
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
