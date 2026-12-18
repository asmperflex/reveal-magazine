"""Deterministic checks every daily article must pass before (and after) the editorial board.
Used by write.py and by validate.py (CI). Returns a list of problems; empty = clean."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, cfg, words

CLICHES = ['delve', 'tapestry', 'testament to', 'in conclusion', 'game-changer', 'game changer', 'sonic nirvana', 'elevate your',
           'unleash', 'look no further', 'whether you\'re', 'in today\'s', 'it is worth noting', 'it\'s worth noting', 'embark',
           'symphony of', 'audio nirvana', 'jaw-dropping', 'mind-blowing', 'next level', 'next-level', 'boasts', 'as an ai']
KINDS = {'review', 'essay', 'profile'}
CATS = {'loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms', 'headphones'}


def brand_ids():
    return {b['id'] for b in json.load(open(os.path.join(ROOT, 'src', 'data', 'brands.json')))}


def check(meta, body, allowed_urls=None, word_range=None):
    p = []
    lo, hi = word_range or cfg()['words']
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
    need = 3 if meta.get('kind') == 'review' else 2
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
    return p
