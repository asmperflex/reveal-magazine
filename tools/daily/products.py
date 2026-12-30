"""Step 2b: device introduction pages for devices today's pieces mention but Reveal has no page for yet.

For each missing device (at most `max_product_pages_per_day`), Claude researches it on the web
(manufacturer site first, then established press and owner forums), and writes an introduction page:
what the maker says, key specifications, price where published, what owners report and the caveats,
in the neutral curator's voice of docs/editorial/TON-CHI.md. No real photo of THIS device = the page goes to
src/content/drafts (not published) and the pull request asks a human for a photo. Same house rules and the same three-voice editorial board as the daily pieces.
Afterwards today's pieces are re-linked so every mention points to its page.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, ROOT, cfg, dump_md, load_json, log, read_article, save_json, slugify, today, words
from links import autolink, has_page, norm, product_index
from rules import brand_ids, check, word_range_for
import write as W

RESEARCH = W.STYLE + """

You are writing a device introduction page: the page a reader lands on when they search Reveal for this device.
Research it with the web tools. Start with the manufacturer's own product page and press material, then
reputable reviews (Stereophile, The Absolute Sound, SoundStage, Hi-Fi News, 6moons, Positive Feedback...) and owner
forums (What's Best Forum, Audiogon, Head-Fi...). Take specifications and prices only from what you actually read.
Readers are wealthy buyers comparing six-figure systems: be specific and complete (topology, drivers or circuits, materials,
power, dimensions and weight, finishes, price by region where published, notable rivals at the same level, partnering advice).
Stay strictly neutral: describe, attribute, never promote. A device page is an open reference page with no cut marker.

When you are done, answer with ONE JSON object only (no prose around it) with these keys:
title (<= 68 chars), seoTitle (<= 60), dek (<= 180), summary (<= 160), tier ("ultra" or "high", the tier of the house, not of the price), type (e.g. "Floorstanding loudspeaker"),
typeNote (short), price (reference price as published, with currency, year and market, or "" if not found; never phrased as an offer), priceUsd (number or null),
specs (list of [label, value], 5-8 rows, only verified), specSource (one line naming where the specs come from),
pros (3-5, concrete), cons (1-3, real caveats), pull (one sentence from the body),
body (Markdown, 320-550 words, sections exactly "## The design", "## Where it sits" and, only if you actually read owner threads,
"## What owners report" with the forum named; no hook, no cut marker),
sources (list of {label, url}, only pages you actually opened or found in search results),
maker (the manufacturer's name as it styles itself),
image_url (direct URL of a real photograph of THIS exact device: the maker's own press photo first; if the maker has none reachable,
a photo of the same model from a press review, a show report or an owner's forum post; "" if none; never a render of another model,
never a different product),
image_credit (who took or published it, e.g. "Magico" or "Gryphon, via Stereophile" or "Stereophile, High End Munich 2025"),
skip (true if the device is below the magazine's level, discontinued without a following, or you found too little to write truthfully)."""


SPECIAL = RESEARCH.replace("""body (Markdown, 320-550 words, sections exactly "## The design", "## Where it sits" and, only if you actually read owner threads,
"## What owners report" with the forum named; no hook, no cut marker),""",
    """body (Markdown, 1300-2000 words: THE HOOK with no heading, about one third of the body, opening on the paradox or the most contested
owner opinion about this flagship; then a line containing exactly <!-- cut --> (between 25% and 40% of the words); then exactly these
four ## sections in order: "## The rooms and systems", "## Where owners agree", "## The caveats", "## System synergy".
At least two owner-forum threads and one press review in sources. If almost nobody owns it, say so plainly.),""") + """

This is Reveal's MONTHLY SPECIAL ISSUE: one statement "dinosaur", a flagship at the very summit of the art, the long read of the month.
Long-form and richly detailed, yet in the same neutral curator's voice as every other page: the scale of the subject comes from facts,
history and owner testimony, never from adjectives. Every fact still comes only from what you read."""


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


def make_page(name, brand, cat, date, system=RESEARCH, word_range=None, extra=None, label='device', kind='profile', dest=None):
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
        lo, hi = word_range or word_range_for(kind)
        fix = W.llm_json(system, f'Revise this {label} page for {name}. Keep every fact; add nothing you did not research; body {lo}-{hi} words.\n'
                         f'Notes:\n{notes}\n\nDraft (JSON):\n' + json.dumps(r, ensure_ascii=False), REVISE, effort='high')
        r.update(fix)
        meta.update({k: fix[k] for k in ('title', 'dek', 'summary')})
    slug = slugify(name)
    if os.path.exists(os.path.join(ART, slug + '.md')):
        slug = f'{slug}-{date}'
    dest = dest or os.path.join(os.path.dirname(ART), 'drafts', 'daily', date, 'profiles')
    own = fetch_photo(r.get('image_url'), slug, urls)
    if own:  # only a photo of THIS device; never another product of the brand
        meta = {'image': {'src': f'../../assets/photos/{own}', 'alt': name, 'credit': r.get('image_credit') or r.get('maker') or 'Manufacturer',
                          'fit': 'contain', 'tone': 'studio'}, **meta}
    meta['readMinutes'] = max(2, round(words(r['body']) / 220))
    # Rule no. 1: nothing goes live from here. Pages wait in drafts; publish.py moves a profile only together with a piece
    # Cheetah approved that links to it. Charter: no real photo of THIS device, never publishable (status needs-photo).
    os.makedirs(dest, exist_ok=True)
    open(os.path.join(dest, slug + '.md'), 'w').write(dump_md({k: v for k, v in meta.items() if v not in (None, [], '')}, r['body']))
    return {'product': name, 'status': 'candidate' if own else 'needs-photo', 'slug': slug, 'dir': os.path.relpath(dest, ROOT),
            'category': cat, 'title': meta['title'], 'rounds': rnd + 1, 'board': verdict, 'photo': 'own' if own else 'missing'}


def monthly_specials(date, idx):
    """1st of the month (or REVEAL_SPECIAL=1): rule no. 1, point 7: TWO special-issue candidates on the next two flagships
    in the queue. The editor-in-chief recommends one; Cheetah chooses; nothing goes live without his OK."""
    if not (date.endswith('-01') or os.environ.get('REVEAL_SPECIAL') == '1'):
        return []
    c = cfg()
    names = [n for n in c['monthly_specials']['queue'] if not has_page(idx, n)][:c.get('monthly_pieces', 2)]
    if not names:
        log('Monthly special: the queue is empty; add flagships to pipeline/config.json.')
        return []
    out = []
    for name in names:
        q = W.llm_json('You classify high-end audio devices.', f'Device: {name}. Brand ids: {sorted(brand_ids())}',
                       {'type': 'object', 'additionalProperties': False, 'required': ['brand', 'category'],
                        'properties': {'brand': {'type': 'string', 'description': 'brand id from the list or empty'},
                                       'category': {'type': 'string', 'enum': sorted(W.ARTICLE['properties']['mentions']['items']['properties']['category']['enum'])}}},
                       effort='low')
        try:
            res = make_page(name, q['brand'], q['category'], date, SPECIAL, tuple(c['special_words']),
                            {'featured': True, 'award': 'Monthly special'}, 'MONTHLY SPECIAL ISSUE', kind='review',
                            dest=os.path.join(os.path.dirname(ART), 'drafts', 'monthly', date[:7]))
        except Exception as e:
            res = {'product': name, 'status': 'error', 'error': str(e)}
        log(f"[special] {name}: {res['status']}")
        out.append(res)
    return out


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
    specials = monthly_specials(date, idx)
    if specials:
        save_json(os.path.join(PIPE, 'editions', f'monthly-{date[:7]}.json'), {'month': date[:7], 'pieces': specials})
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
    # link today's candidates to the new profiles too (their URLs exist once both are published together)
    cand_dir = os.path.join(os.path.dirname(ART), 'drafts', 'daily', date)
    new = {m['product']: {'url': f"/{m['category']}/{m['slug']}/", 'slug': m['slug']} for m in made if m.get('status') == 'candidate'}
    for p in ed['pieces']:
        path = os.path.join(cand_dir, (p.get('slug') or '_') + '.md')
        if os.path.exists(path):
            meta, body = read_article(path)
            body, linked = autolink(body, {**product_index(), **new}, p['slug'])
            if meta.get('kind') == 'review' and not meta.get('image'):
                prof = next((m for m in made if m.get('status') == 'candidate' and norm(m['product']) == norm(meta.get('product') or '')), None)
                if prof:  # the review shows THIS device: the photo its new profile found
                    pm, _ = read_article(os.path.join(ROOT, prof['dir'], prof['slug'] + '.md'))
                    if pm.get('image'):
                        meta = {'image': pm['image'], **meta}
                        p['photo'] = 'ok'
            open(path, 'w').write(dump_md(meta, body))
            p['linked'] = sorted(set(p.get('linked', [])) | set(linked))


if __name__ == '__main__':
    main()
