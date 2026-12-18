"""Step 2b: device introduction pages for devices today's pieces mention but Reveal has no page for yet.

For each missing device (at most `max_product_pages_per_day`), Claude researches it on the web
(manufacturer site first, then established press and owner forums), and writes an introduction page:
what the maker says, key specifications, price where published, what owners and critics praise,
and the honest caveats. Same house rules and the same three-voice editorial board as the daily pieces.
Afterwards today's pieces are re-linked so every mention points to its page.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, cfg, dump_md, load_json, log, read_article, save_json, slugify, today, words
from links import has_page, product_index, relink
from rules import brand_ids, check
import write as W

RESEARCH = W.STYLE + """

You are writing a device introduction page: the page a reader lands on when they search Reveal for this device.
Research it with the web tools. Start with the manufacturer's own product page and press material, then
reputable reviews (Stereophile, The Absolute Sound, SoundStage, Hi-Fi News, 6moons, Positive Feedback...) and owner
forums (What's Best Forum, Audiogon, Head-Fi...). Take specifications and prices only from what you actually read.
Readers are wealthy buyers comparing six-figure systems: be specific and complete (topology, drivers or circuits, materials,
power, dimensions and weight, finishes, price by region where published, notable rivals at the same level, partnering advice).
Present the device at its best, as the maker and its admirers see it, while staying truthful.

When you are done, answer with ONE JSON object only (no prose around it) with these keys:
title (<= 68 chars), seoTitle (<= 60), dek (<= 180), summary (<= 160), tier ("ultra" or "high"), type (e.g. "Floorstanding loudspeaker"),
typeNote (short), price (as published, with currency and year, or "" if not found), priceUsd (number or null),
specs (list of [label, value], 5-8 rows, only verified), specSource (one line naming where the specs come from),
pros (3-5), cons (1-2, framed as considerations), pull (one sentence from the body),
body (Markdown, 650-850 words, at least three ## sections: the maker's idea, the engineering, how it sounds by consensus, who it is for),
sources (list of {label, url}, only pages you actually opened or found in search results),
maker (the manufacturer's name as it styles itself),
image_url (direct URL of the manufacturer's own product photograph of THIS device, from its site or press kit; "" if none; never a forum or dealer photo),
skip (true if the device is below the magazine's level, discontinued without a following, or you found too little to write truthfully)."""


SPECIAL = RESEARCH.replace('650-850 words, at least three ## sections: the maker\'s idea, the engineering, how it sounds by consensus, who it is for',
    '1500-2000 words, six to eight ## sections: the legend and the people behind it, the idea, the engineering in depth, '
    'the materials and the craft, the system and room it demands, how it sounds by the consensus of owners and critics, '
    'living with it, and the verdict') + """

This is Reveal's MONTHLY SPECIAL ISSUE: one statement "dinosaur", a flagship at the very summit of the art, presented as
the event of the month. Long-form, cinematic, reverent and richly detailed, like a cover story in a luxury magazine.
Celebrate it fully while staying truthful; every fact still comes only from what you read."""


def research(name, brand, cat, floor, system=RESEARCH):
    import anthropic
    client = anthropic.Anthropic()
    c = cfg()
    tools = [{'type': 'web_search_20260318', 'name': 'web_search', 'max_uses': 12},
             {'type': 'web_fetch_20260318', 'name': 'web_fetch', 'max_uses': 12}]
    messages = [{'role': 'user', 'content': f'Device: {name}\nBrand id: {brand or "unknown"}\nReveal category: {cat}\n'
                                             f'Price floor for this category: ${floor}\nDate: {today()}'}]
    urls = set()
    for _ in range(6):  # continue while the server pauses a long research turn
        with client.beta.messages.stream(model=c['writer_model'], max_tokens=64000, betas=['server-side-fallback-2026-07-01'],
                                         fallbacks='default', thinking={'type': 'adaptive'}, output_config={'effort': 'high'},
                                         system=system, tools=tools, messages=messages) as s:
            msg = s.get_final_message()
        for b in msg.content:
            content = getattr(b, 'content', None)
            if b.type == 'web_search_tool_result' and isinstance(content, list):
                urls |= {getattr(r, 'url', None) for r in content} - {None}
            elif b.type == 'web_fetch_tool_result' and content is not None and getattr(content, 'url', None):
                urls.add(content.url)
        if msg.stop_reason != 'pause_turn':
            break
        messages.append({'role': 'assistant', 'content': msg.content})
    if msg.stop_reason == 'refusal':
        raise RuntimeError('model declined')
    text = ''.join(b.text for b in msg.content if b.type == 'text')
    m = re.search(r'\{.*\}', text, re.S)
    if not m:
        raise RuntimeError('no JSON in research answer')
    return json.loads(m.group(0)), urls


def fetch_photo(url, slug, seen_urls):
    """Download the maker's product photo into src/assets/photos (Astro resizes it at build)."""
    import urllib.request
    if not url or not url.startswith('https://'):
        return None
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; RevealMagazineBot/1.0)'})
        with urllib.request.urlopen(req, timeout=30) as r:
            kind = r.headers.get('Content-Type', '')
            data = r.read(8_000_001)
        ext = {'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp'}.get(kind.split(';')[0].strip())
        if not ext or len(data) > 8_000_000 or len(data) < 15_000:
            return None
        name = f'{slug}.{ext}'
        path = os.path.join(W.ROOT, 'src', 'assets', 'photos', name)
        open(path, 'wb').write(data)
        try:  # keep the repository light: at most 1600px, ~150 KB
            from PIL import Image
            im = Image.open(path)
            im.thumbnail((1600, 1600))
            if ext == 'png' and im.mode in ('RGBA', 'LA', 'P'):
                im.save(path, optimize=True)
            else:
                os.remove(path)
                name = f'{slug}.jpg'
                path = os.path.join(W.ROOT, 'src', 'assets', 'photos', name)
                im.convert('RGB').save(path, quality=82, optimize=True, progressive=True)
        except ImportError:
            pass
        return name
    except Exception as e:
        log(f'photo {url}: {e}')
        return None


REVISE = {'type': 'object', 'additionalProperties': False, 'required': ['title', 'dek', 'summary', 'body'],
          'properties': {k: {'type': 'string'} for k in ('title', 'dek', 'summary', 'body')}}


def make_page(name, brand, cat, date, system=RESEARCH, word_range=None, extra=None, label='device', kind='profile'):
    """Research one device and write its page if it passes the house rules and the editorial board."""
    c = cfg()
    floor = c['price_floor_usd'].get(cat)
    brands = brand_ids()
    r, urls = research(name, brand, cat, floor, system)
    if r.get('skip'):
        return {'product': name, 'status': 'skipped'}
    meta = {'title': r['title'], 'seoTitle': r.get('seoTitle'), 'kind': kind, 'category': cat, 'tier': r.get('tier', 'high'),
            'brand': brand if brand in brands else None, 'product': name, 'dek': r['dek'],
            'summary': r['summary'], 'date': date, 'ai': True, 'sample': False, 'price': r.get('price') or None,
            'priceUsd': r.get('priceUsd'), 'type': r.get('type') or None, 'typeNote': r.get('typeNote') or None,
            'specs': r.get('specs') or None, 'specSource': r.get('specSource') or None, 'pros': r.get('pros') or None,
            'cons': r.get('cons') or None, 'pull': r.get('pull') or None, 'sources': r.get('sources', []), **(extra or {})}
    for rnd in range(1 + c['max_review_rounds']):
        problems = check(meta, r['body'], urls, word_range)
        verdict = None
        if not problems:
            verdict = W.llm_json(W.BOARD_SYSTEM, f'{label} page for {name} ({cat}, floor ${floor}).\n'
                                 'The writer researched the web; check claims for plausibility and consistency, tone and form.\n\n'
                                 'Draft (JSON):\n' + json.dumps({**r, 'sources_opened': sorted(urls)[:40]}, ensure_ascii=False),
                                 W.BOARD, effort='high', model=c['reviewer_model'])
            if W.board_ok(verdict):
                break
            if verdict['pm']['decision'] == 'reject':
                return {'product': name, 'status': 'rejected', 'board': verdict}
        if rnd == c['max_review_rounds']:
            return {'product': name, 'status': 'rejected', 'rules': problems, 'board': verdict}
        notes = ('House rules failed:\n- ' + '\n- '.join(problems)) if problems else '\n'.join(f"{w}: {verdict[w]['notes']}" for w in ('audiophile', 'editor', 'pm'))
        lo, hi = word_range or c['words']
        fix = W.llm_json(system, f'Revise this {label} page for {name}. Keep every fact; add nothing you did not research; body {lo}-{hi} words.\n'
                         f'Notes:\n{notes}\n\nDraft (JSON):\n' + json.dumps(r, ensure_ascii=False), REVISE, effort='high')
        r.update(fix)
        meta.update({k: fix[k] for k in ('title', 'dek', 'summary')})
    slug = slugify(name)
    if os.path.exists(os.path.join(ART, slug + '.md')):
        slug = f'{slug}-{date}'
    own = fetch_photo(r.get('image_url'), slug, urls)
    if own:
        img = {'src': f'../../assets/photos/{own}', 'alt': f'{name}, manufacturer photograph', 'credit': r.get('maker') or 'Manufacturer'}
    else:  # never show another maker's product on this device's page: same brand's press photo, or none
        pool = c['photos']['by_brand'].get(meta['brand'] or '', [])
        credit = next((v for k, v in c['photos']['credit_by_file_prefix'].items() if pool and pool[0].startswith(k)), None)
        img = {'src': f'../../assets/photos/{pool[0]}', 'alt': f'{credit}, manufacturer photograph', 'credit': credit} if pool and credit else None
    if img:
        meta = {'image': {**img, 'fit': 'contain', 'tone': 'studio'}, **meta}
    meta['readMinutes'] = max(3, round(words(r['body']) / 220))
    open(os.path.join(ART, slug + '.md'), 'w').write(dump_md({k: v for k, v in meta.items() if v not in (None, [], '')}, r['body']))
    return {'product': name, 'status': 'approved', 'slug': slug, 'category': cat, 'title': meta['title'], 'rounds': rnd + 1, 'board': verdict,
            'photo': 'own' if own else ('brand' if img else 'missing')}


def monthly_special(date, idx):
    """1st of the month (or REVEAL_SPECIAL=1): the special issue on the next flagship in the queue."""
    if not (date.endswith('-01') or os.environ.get('REVEAL_SPECIAL') == '1'):
        return None
    c = cfg()
    name = next((n for n in c['monthly_specials']['queue'] if not has_page(idx, n)), None)
    if not name:
        log('Monthly special: the queue is empty; add flagships to pipeline/config.json.')
        return None
    q = W.llm_json('You classify high-end audio devices.', f'Device: {name}. Brand ids: {sorted(brand_ids())}',
                   {'type': 'object', 'additionalProperties': False, 'required': ['brand', 'category'],
                    'properties': {'brand': {'type': 'string', 'description': 'brand id from the list or empty'},
                                   'category': {'type': 'string', 'enum': sorted(W.ARTICLE['properties']['mentions']['items']['properties']['category']['enum'])}}},
                   effort='low')
    res = make_page(name, q['brand'], q['category'], date, SPECIAL, tuple(c['special_words']),
                    {'featured': True, 'award': 'Monthly special'}, 'MONTHLY SPECIAL ISSUE', kind='review')
    log(f"[special] {name}: {res['status']}")
    return res


def main():
    c = cfg()
    if not os.environ.get('ANTHROPIC_API_KEY'):
        log('No ANTHROPIC_API_KEY: device pages need Claude web research; skipped.')
        return
    date = today()
    ed_path = os.path.join(PIPE, 'editions', f'{date}.json')
    ed = load_json(ed_path, {'pieces': []})
    idx = product_index()
    made = []
    try:
        sp = monthly_special(date, idx)
    except Exception as e:
        sp = {'status': 'error', 'error': str(e)}
    if sp:
        ed['special'] = sp
        idx = product_index()
    want, seen = [], set()
    for p in ed['pieces']:
        for d in p.get('mentions', []):
            key = d['product'].lower()
            if key not in seen and not has_page(idx, d['product']):
                seen.add(key)
                want.append(d)
    for d in want[:c.get('max_product_pages_per_day', 4)]:
        try:
            made.append(make_page(d['product'], d.get('brand'), d.get('category') or 'loudspeakers', date))
        except Exception as e:
            made.append({'product': d['product'], 'status': 'error', 'error': str(e)})
        log(f"[device] {d['product']}: {made[-1]['status']}")
    ed['device_pages'] = made
    save_json(ed_path, ed)
    extra = [m['slug'] for m in made + [sp or {}] if m.get('slug')]
    relink([p['slug'] for p in ed['pieces'] if p.get('slug')] + extra)


if __name__ == '__main__':
    main()
