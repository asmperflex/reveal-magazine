"""Step 2 (rule no. 1, points 3-4): the WRITER and the EDITOR.

  1. Planning: the writer reads today's dossier (dossier.py, Claude Sonnet) and picks 5 topics: the devices owners discuss
     most (reviews) and, at most one, a debate owners are having (essay). At most two per category, no repeat of the last 2 weeks.
  2. Writing: Claude Opus 5.5, the veteran pen, writes each piece (all five in parallel).
  3. Editing: Claude Opus 5.5, the editor, polishes each piece 1-3 times, form AND content, until it is excellent
     (both scores >= editor_bar, house rules clean) or three passes are spent.
  4. Candidates are saved to src/content/drafts/daily/<date>/<slug>.md. Nothing is published here: the editor-in-chief
     (eic.py) ranks them and Cheetah decides (publish.py).
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, ROOT, STATE, cfg, dump_md, llm_json, load_json, log, read_article, save_json, slugify, today, words
from rules import brand_ids, check
from links import autolink, product_index

STYLE = """You are Reveal's veteran pen: decades among high-end systems, owners and makers inform every judgement you make.
Professional, sharp, rich in audiophile experience; sentences that flow, with real feeling and real depth. That experience shows
in what you notice and how you weigh it, never in claims to have listened yourself (the charter forbids that).
You write for Reveal, an English-language magazine of ultra high-end and high-end audio, read by wealthy, experienced listeners.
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

STRUCTURE (rule no. 1 bans copying form: no two pieces may look or read alike, today or across days):
1. THE HOOK, about one third of the body, no heading, opened the way YOUR PEN opens (material.pen): a scene, a measured surprise,
   a buyer's question, a debate, an object. No social opening, no recital of the maker's specifications.
2. Then a line containing exactly <!-- cut --> (it must fall between 25% and 40% of the body's words).
3. The rest in YOUR PEN's own structure (material.pen.structure): a review needs at least three ## sections with titles of your
   own (never generic labels such as "The caveats"); it must still cover who owns it and with what, what owners praise, what they
   warn about, and what it suits. An essay: 0-4 sections, ending on practical guidance.
4. MAGAZINE FORM: place the extra photographs in material.photos inside the body where the text discusses them, each as a markdown
   image on its own line followed by an italic caption line (what it shows, why it matters here, "Photo: <credit>."). One markdown
   blockquote as an in-text pull quote (quote line, then a line "> — attribution"). Vary paragraph length. Titles <= 60 characters.
5. Avoid the openings, headings, closing lines and stock phrases listed in material.avoid (from today's and recent pieces).

RULE NO. 1, POINT 8 (the owner's words: this is what sets Reveal apart from every other magazine):
- Fair and balanced: every piece gives real strengths AND real weaknesses, in proportion to the evidence. No hollow praise;
  a compliment without a source, a number or a reason is cut.
- Deep knowledge of the device: design, measurements, history of the model line, how it behaves with real partners and rooms.
- Real owners' reports on forums are the compass. Synthesise and attribute them in your own words; never paste their posts
  (copied text reads crude). Short attributed quotations are allowed (rules below).

HONESTY (non-negotiable):
- Synthesis, not copying. Attribute every opinion ("a What's Best Forum owner running it with CH Precision M1.1 monoblocks reports...").
  NEVER print a forum username or handle (e.g. "Wdh777", "pk_LA", "marty"): readers take them for typos. Describe the person by
  what the material states (location, system, role: "a New York owner", "the owner who returned the first pair"). Never invent a username, quote, room, pairing, price, specification or date.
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


DRAFTS = os.path.join(os.path.dirname(ART), 'drafts')

PLAN = {
    'type': 'object', 'additionalProperties': False, 'required': ['topics'],
    'properties': {'topics': {'type': 'array', 'items': {
        'type': 'object', 'additionalProperties': False,
        'required': ['kind', 'category', 'subject', 'angle', 'device_index', 'theme_index'],
        'properties': {
            'kind': {'type': 'string', 'enum': ['review', 'essay']},
            'category': {'type': 'string', 'enum': ['loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms', 'headphones']},
            'subject': {'type': 'string', 'description': 'the device (full name) or the debate'},
            'angle': {'type': 'string', 'description': 'the hook: the paradox, contested opinion or hard pairing question'},
            'device_index': {'type': 'integer', 'description': 'index in dossier.devices for a review, else -1'},
            'theme_index': {'type': 'integer', 'description': 'index in dossier.themes for an essay, else -1'}}}}},
}

EDIT = {
    'type': 'object', 'additionalProperties': False, 'required': ['article', 'form', 'content', 'notes', 'done'],
    'properties': {
        'article': ARTICLE,
        'form': {'type': 'integer', 'description': '1-10 for the EDITED version: structure, hook, cut, headline, rhythm, phone readability'},
        'content': {'type': 'integer', 'description': '1-10 for the EDITED version: accuracy against the material, depth, attribution, usefulness to a buyer'},
        'notes': {'type': 'string', 'description': 'what you changed and why, and anything still short of excellent'},
        'done': {'type': 'boolean', 'description': 'true when the piece is excellent and needs no further pass'},
    },
}

EDITOR = STYLE + """

You are now Reveal's EDITOR (rule no. 1: "from form to content, excellent"). You receive the writer's piece and the material the
writer had. Return the improved piece in full, not comments: tighten and enrich the hook, sharpen every paragraph, remove generic
or promotional sentences, verify each claim, name, number and quotation against the material (cut or fix anything you cannot verify;
never add facts that are not in the material), keep the charter's structure exactly, keep every URL from the material only.
Then score the EDITED version honestly. Set done=true only when a demanding reader who owns a six-figure system would call it excellent."""


LANGUAGE = STYLE + """

You are now Reveal's LANGUAGE DESK, an independent proofreader who did not write or edit this piece (rule no. 1: no spelling or
junk-text error is acceptable). Read every word a reader sees: title, seoTitle, dek, summary, pull, pros, cons, body.
Fix: forum usernames/handles anywhere (replace with a description built only from facts in the piece); spelling, grammar, typos,
doubled words, stray characters (*, _, unmatched quotes or brackets); British spelling; makers' exact spelling of brand and product
names; sentences a non-native reader would stumble over. Keep quotations inside quotation marks exactly as the source wrote them.
Do not change facts, numbers, sources, the <!-- cut --> line or the ## headings. Return the corrected piece in full."""


def language_problems(meta, body):
    """Machine language check (tools/language_check.py) on the piece as it would be published."""
    import tempfile
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import language_check as LC
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as fh:
        fh.write(dump_md(meta, body))
    try:
        errs, _ = LC.check(fh.name, LC.known_names())
    finally:
        os.remove(fh.name)
    return errs


def language_desk(d, cat, date, brands, allowed, c, log_):
    """Independent proofreading after the editor: up to 2 rounds until the machine language check is clean."""
    for n in range(1, 3):
        lp = language_problems(to_meta(d, cat, date, brands), d['body'])
        if n > 1 and not lp:
            break
        p = llm_json(LANGUAGE, 'The piece (JSON):\n' + json.dumps(d, ensure_ascii=False)
                     + ('\n\nThe machine language check flagged:\n- ' + '\n- '.join(lp) if lp else ''),
                     ARTICLE, effort='high', model=c.get('language_model', c['editor_model']))
        if not check(to_meta(p, cat, date, brands), p['body'], allowed):
            d = p  # never accept a proofread that breaks the house rules
        log_.append({'language_pass': n, 'flagged': lp})
    return d, language_problems(to_meta(d, cat, date, brands), d['body'])


def assign_pens(plan, date):
    """Rule no. 1: every piece its own pen, and the line-up changes every day (rotation by date) like a human staff."""
    import datetime
    pens = load_json(os.path.join(PIPE, 'pens.json'), {'pens': []})['pens']
    k = datetime.date.fromisoformat(date).toordinal()
    out, used = [], {}
    for i, _ in enumerate(plan):
        p = dict(pens[(k * 3 + i) % len(pens)])
        lays = p['layouts'][k % len(p['layouts']):] + p['layouts'][:k % len(p['layouts'])]
        p['layout'] = next((l for l in lays if used.get(l, 0) < 2), lays[0])
        used[p['layout']] = used.get(p['layout'], 0) + 1
        out.append(p)
    return out


def extra_photos(topic, material):
    """Real photographs of THIS device that Reveal holds, for use inside the body (the picture desk adds more)."""
    import re as _re
    stop = {'audio', 'technologies', 'research', 'the', 'and', 'of', 'loudspeaker', 'amplifier', 'speaker'}
    toks = [w for w in _re.findall(r'[a-z0-9]+', topic.get('subject', '').lower()) if w not in stop and len(w) > 1]
    out = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'src', 'assets', 'photos'))):
        ft = set(_re.findall(r'[a-z0-9]+', f.lower()))
        if toks and all(t in ft for t in toks):
            out.append({'src': f'../../assets/photos/{f}', 'file': f})
    return out[:5]


def recent_forms():
    """Openings, headings and closings of recent pieces, so the pen does not copy their form."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import sameness_check as S
    return [{'slug': p['slug'], 'opening': p['first'], 'headings': p['h2'], 'closing': p['last']} for p in S.recent(14, set())][-30:]


def material_for(topic, dossier, digest, c, brands, device_names):
    dev = dossier['devices'][topic['device_index']] if 0 <= topic['device_index'] < len(dossier.get('devices', [])) else None
    theme = dossier['themes'][topic['theme_index']] if 0 <= topic['theme_index'] < len(dossier.get('themes', [])) else None
    cat = topic['category']
    return {
        'date': today(), 'category': cat, 'kind': topic['kind'], 'subject': topic['subject'], 'angle': topic['angle'],
        'price_floor_usd': c['price_floor_usd'].get(cat), 'brand_ids': brands,
        'device_dossier': dev, 'theme_dossier': theme,
        'other_devices_discussed_today': [d['product'] for d in dossier.get('devices', [])],
        'already_published_in_this_category': [a for a in digest if a['category'] == cat][:12],
        'devices_with_a_page_on_reveal': device_names,
    }


def to_meta(d, cat, date, brands):
    meta = {'title': d['title'], 'seoTitle': d['seoTitle'], 'kind': d['kind'], 'category': cat, 'tier': d['tier'],
            'brand': d['brand'] if d['brand'] in brands else None, 'product': d['product'] or None, 'dek': d['dek'],
            'summary': d['summary'], 'date': date, 'ai': True, 'sample': False, 'pros': d['pros'] or None,
            'cons': d['cons'] or None, 'pull': d['pull'] or None, 'sources': d['sources']}
    return meta


def write_and_edit(topic, material, allowed, c, brands):
    """Writer drafts (fixing house-rule failures itself), then the editor polishes 1-3 passes."""
    cat, date = topic['category'], material['date']
    task = (f"Write today's piece. Kind: {topic['kind']}. Subject: {topic['subject']}. Angle for the hook: {topic['angle']}.\n"
            "Use only the material below; name devices by their full name and list each one (including the subject) in `mentions`.\n\n"
            "Material (JSON):\n" + json.dumps(material, ensure_ascii=False))
    log_ = []
    d = llm_json(STYLE, task, ARTICLE, effort=c.get('writer_effort', 'xhigh'), model=c['writer_model'])
    for _ in range(2):  # the writer fixes mechanical rule failures before the editor sees the piece
        problems = check(to_meta(d, cat, date, brands), d['body'], allowed)
        if not problems:
            break
        log_.append({'writer_fix': problems})
        d = llm_json(STYLE, task + '\n\nYour draft broke these house rules; return the corrected piece in full:\n- ' + '\n- '.join(problems)
                     + '\n\nYour draft (JSON):\n' + json.dumps(d, ensure_ascii=False), ARTICLE, effort=c.get('writer_effort', 'xhigh'), model=c['writer_model'])
    lo, hi = c.get('editor_passes', [1, 3])
    bar = c.get('editor_bar', 9)
    for n in range(1, hi + 1):
        e = llm_json(EDITOR, 'Material the writer had (JSON):\n' + json.dumps(material, ensure_ascii=False)
                     + '\n\nThe piece (JSON):\n' + json.dumps(d, ensure_ascii=False)
                     + (f"\n\nYour notes from the previous pass:\n{log_[-1].get('notes', '')}" if log_ and 'notes' in log_[-1] else ''),
                     EDIT, effort='xhigh', model=c['editor_model'])
        problems = check(to_meta(e['article'], cat, date, brands), e['article']['body'], allowed)
        log_.append({'pass': n, 'form': e['form'], 'content': e['content'], 'notes': e['notes'], 'rules': problems})
        log(f"[{topic['subject']}] editor pass {n}: form {e['form']}, content {e['content']}, rules {len(problems)}")
        if not problems:
            d = e['article']  # never accept an edit that breaks the house rules
        if n >= lo and not problems and e['done'] and e['form'] >= bar and e['content'] >= bar:
            break
    d, lang = language_desk(d, cat, date, brands, allowed, c, log_)
    final_problems = check(to_meta(d, cat, date, brands), d['body'], allowed) + [f'language: {x}' for x in lang]
    return d, log_, final_problems


def main():
    from concurrent.futures import ThreadPoolExecutor
    c = cfg()
    date = today()
    dossier = load_json(os.path.join(PIPE, 'dossier', f'{date}.json'), {'devices': [], 'themes': [], 'urls': []})
    digest = site_digest()
    brands = sorted(brand_ids())
    idx = product_index()
    device_names = sorted(idx)
    allowed = set(dossier.get('urls', [])) | {u for a in digest for u in a['sources']}
    n = c.get('daily_pieces', 5)
    plan = llm_json(STYLE, f"Plan today's {n} pieces for {date}. Rule: the devices owners discuss most come first (kind=review, one per device); "
                    "at most one essay, on a debate from dossier.themes; at most two pieces per category; ultra high-end leads; do not repeat a "
                    "device or topic Reveal published in the last two weeks unless the news is genuinely new. A review needs at least two owner "
                    "threads and one press review in its dossier entry; if a device lacks them, pick another.\n\n"
                    "Dossier (JSON):\n" + json.dumps({k: dossier.get(k) for k in ('devices', 'themes')}, ensure_ascii=False)
                    + "\n\nRecently published (JSON):\n" + json.dumps(digest[:40], ensure_ascii=False),
                    PLAN, effort='high', model=c['writer_model'])['topics'][:n]
    log('plan: ' + ' | '.join(f"{t['kind']}:{t['subject']}" for t in plan))
    pens = assign_pens(plan, date)
    jobs = []
    for t, pen in zip(plan, pens):
        m = material_for(t, dossier, digest, c, brands, device_names)
        m['pen'] = pen
        m['photos'] = extra_photos(t, m)
        m['avoid'] = recent_forms()
        jobs.append((t, m))
    with ThreadPoolExecutor(max_workers=n) as ex:
        futs = [ex.submit(write_and_edit, t, m, allowed, c, brands) for t, m in jobs]
    out_dir = os.path.join(DRAFTS, 'daily', date)
    os.makedirs(out_dir, exist_ok=True)
    edition, used_photos = {'date': date, 'pieces': []}, set()
    for (t, m), f in zip(jobs, futs):
        entry = {'category': t['category'], 'subject': t['subject'], 'angle': t['angle']}
        try:
            d, history, problems = f.result()
        except Exception as e:
            log(f"[{t['subject']}] failed: {e}")
            edition['pieces'].append({**entry, 'status': 'error', 'error': str(e)})
            continue
        meta = to_meta(d, t['category'], date, brands)
        slug = slugify(meta['product'] or meta['title'])
        if os.path.exists(os.path.join(ART, slug + '.md')) or os.path.exists(os.path.join(out_dir, slug + '.md')):
            slug = slugify(meta['title'])
        photo = own_photo(meta.get('product')) if meta['kind'] == 'review' else pick_photo(c, t['category'], meta.get('brand'), used_photos)
        if photo:
            name, credit = photo
            alt = f"{meta.get('product') or meta['title']}" + (f", photograph: {credit}" if credit else '')
            meta = {'image': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio', 'credit': credit},
                    'thumb': {'src': f'../../assets/photos/{name}', 'alt': alt, 'fit': 'cover', 'tone': 'studio'}, **meta}
        body, linked = autolink(d['body'], idx, slug)
        meta['readMinutes'] = max(3, round(words(body) / 220))
        meta['pen'], meta['layout'] = m['pen']['byline'], m['pen']['layout']
        with open(os.path.join(out_dir, slug + '.md'), 'w') as fh:
            fh.write(dump_md(meta, body))
        last = next((h for h in reversed(history) if 'form' in h), {})
        edition['pieces'].append({**entry, 'status': 'candidate', 'slug': slug, 'title': meta['title'], 'kind': meta['kind'],
                                  'words': words(body), 'photo': 'ok' if photo else 'missing', 'rules': problems,
                                  'editor': {'passes': sum('pass' in h for h in history), 'form': last.get('form'), 'content': last.get('content'),
                                             'notes': last.get('notes', '')},
                                  'mentions': d.get('mentions', []), 'linked': linked})
    save_json(os.path.join(PIPE, 'editions', f'{date}.json'), edition)
    seen = set(load_json(os.path.join(STATE, 'seen.json'), []))
    for p in edition['pieces']:
        if p.get('slug'):
            mm, _ = read_article(os.path.join(out_dir, p['slug'] + '.md'))
            seen |= {x['url'] for x in mm.get('sources', []) if x.get('url')}
    save_json(os.path.join(STATE, 'seen.json'), sorted(seen)[-5000:])
    log(f"edition {date}: {sum(p['status'] == 'candidate' for p in edition['pieces'])} candidates")


if __name__ == '__main__':
    main()
