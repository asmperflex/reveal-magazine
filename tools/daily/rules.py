"""Deterministic checks every daily article must pass before (and after) the editorial board.
Used by write.py and by validate.py (CI). Returns a list of problems; empty = clean."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, cfg, words
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import editorial_gate as G  # the charter's own gate (docs/editorial/STYLEBOOK.md): one source of truth

CLICHES = ['delve', 'tapestry', 'testament to', 'in conclusion', 'game-changer', 'game changer', 'sonic nirvana', 'elevate your',
           'unleash', 'look no further', 'whether you\'re', 'in today\'s', 'it is worth noting', 'it\'s worth noting', 'embark',
           'symphony of', 'audio nirvana', 'jaw-dropping', 'mind-blowing', 'next level', 'next-level', 'boasts', 'as an ai']
KINDS = {'review', 'essay', 'profile'}
CATS = {'loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms'}  # no headphones (owner's rule, 2026-12-23)


def brand_ids():
    return {b['id'] for b in json.load(open(os.path.join(ROOT, 'src', 'data', 'brands.json')))}


def word_range_for(kind):
    w = cfg()['words']
    return tuple(w.get(kind, w.get('essay'))) if isinstance(w, dict) else tuple(w)


def charter(meta, body):
    """The editor-in-chief's rules (TON-CHI.md / STYLEBOOK.md), same thresholds as tools/editorial_gate.py."""
    p = []
    kind = meta.get('kind')
    minw, mins = G.MIN.get(kind, (600, 2))
    n = len(G.words(body))
    if n < minw:
        p.append(f'too thin: {n} words, the charter requires at least {minw} for a {kind}')
    urls = [s.get('url', '') for s in meta.get('sources') or []]
    if len(urls) < mins:
        p.append(f'needs at least {mins} sources')
    nf = sum(any(f in u for f in G.FORUMS) for u in urls)
    npress = sum(any(x in u for x in G.PRESS) and not any(f in u for f in G.FORUMS) for u in urls)
    if kind == 'review' and nf < 2:
        p.append(f'a review needs at least two owner-forum threads in sources (has {nf}): Reveal synthesises actual owners')
    if kind == 'review' and npress < 1:
        p.append('a review needs at least one professional press review in sources')
    if kind != 'profile' and re.search(r'\bowners?\b[^.]{0,40}\b(say|report|describe|tell)', body, re.I) and nf == 0:
        p.append('says what owners report but cites no forum source')
    text = json.dumps({k: meta.get(k) for k in ('title', 'dek', 'summary', 'pros', 'cons', 'pull', 'scoreNote')}, ensure_ascii=False) + '\n' + body
    b = G.banned(text, G.BANNED_EN)
    if b:
        p.append('banned words (STYLEBOOK): ' + ', '.join(b))
    if kind != 'profile':
        if G.CUT not in body:
            p.append(f'missing the cut marker {G.CUT} after the hook (about one third of the body)')
        else:
            r = len(G.words(body.split(G.CUT)[0])) / max(n, 1)
            if not 0.25 <= r <= 0.40:
                p.append(f'the cut marker sits at {r:.0%} of the body; it must be between 25% and 40%')
    if kind == 'review':
        hs = re.findall(r'^## (.+?)\s*$', body.split(G.CUT)[-1], re.M)
        if hs != G.H_EN:
            p.append(f'after the cut a review must have exactly these ## sections in order: {G.H_EN} (has {hs})')
    if re.search(r'\b(we|our) (listened|heard|auditioned|system|room)\b', body, re.I):
        p.append('Reveal never claims its own listening: write as a curator of owners and critics')
    return p


def check(meta, body, allowed_urls=None, word_range=None):
    p = []
    lo, hi = word_range or word_range_for(meta.get('kind'))
    n = words(body)
    if not lo <= n <= hi + 100:
        p.append(f'length {n} words (target {lo}-{hi})')
    for k in ('title', 'dek', 'summary', 'kind', 'category', 'date'):
        if not meta.get(k):
            p.append(f'missing {k}')
    if meta.get('kind') not in KINDS:
        p.append(f'kind must be one of {sorted(KINDS)}')
    if meta.get('category') not in CATS:
        p.append('unknown category')
    if len(meta.get('title', '')) > 72:
        p.append('title longer than 72 characters (breaks the headline layout)')
    if len(meta.get('dek', '')) > 190:
        p.append('dek longer than 190 characters')
    if len(meta.get('summary', '')) > 170:
        p.append('summary longer than 170 characters')
    if meta.get('brand') and meta['brand'] not in brand_ids():
        p.append(f"brand '{meta['brand']}' is not in brands.json")
    if body.count('\n## ') + body.startswith('## ') < 2:
        p.append('needs at least two ## section headings')
    if re.search(r'^#\s', body, re.M):
        p.append('no level-1 headings in the body (the page has the title)')
    if re.search(r'!\[', body):
        p.append('no images in the body (photos come only from manufacturer press kits in front matter)')
    low = body.lower() + ' ' + meta.get('title', '').lower() + ' ' + meta.get('dek', '').lower()
    for c in CLICHES:
        if c in low:
            p.append(f'cliché: "{c}"')
    if body.count('—') > 2:
        p.append('too many em dashes (house style: at most two)')
    for q in re.findall(r'[“"]([^”"]{3,})[”"]', body):
        if len(q.split()) > 30:
            p.append(f'quotation over 30 words: "{q[:50]}…" (quote briefly, paraphrase the rest)')
    srcs = meta.get('sources') or []
    need = {'review': 4, 'profile': 1}.get(meta.get('kind'), 2)
    if len({s.get('url') or s.get('label') for s in srcs}) < need:
        p.append(f'needs at least {need} distinct sources (has {len(srcs)})')
    for s in srcs:
        u = s.get('url')
        if u and allowed_urls is not None and u not in allowed_urls:
            p.append(f'source URL not from today\'s inbox or the site: {u}')
    for u in re.findall(r'\]\((https?://[^)]+)\)', body):
        if allowed_urls is not None and u not in allowed_urls:
            p.append(f'link in body not from today\'s inbox: {u}')
    if meta.get('kind') == 'philosophy' and not meta.get('houses'):
        p.append('a philosophy piece needs its houses')
    if meta.get('kind') == 'review':
        for k in ('pros', 'cons'):
            if not meta.get(k):
                p.append(f'review needs {k} (from owner and press opinion)')
    p += charter(meta, body)
    return p
