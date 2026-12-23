#!/usr/bin/env python3
"""Checks one imported piece, before it has its day and its page frame (tools/shelve.py gives those to the whole batch).
Everything the site's own gates check, plus the mistakes that imported drafts have brought with them.

Usage: python3 tools/import/check.py SLUG [SLUG...]       exit 1 if a piece fails
"""
import json, os, re, sys
from common import ART, BRANDS, PHOTOS, ROOT, front_matter, read

PENS = [p['byline'] for p in json.loads(read(os.path.join(ROOT, 'pipeline', 'pens.json')))['pens']]


def check(slug):
    """(errors, words worth a look)"""
    import editorial_gate, language_check, sameness_check
    path = os.path.join(ART, slug + '.md')
    if not os.path.exists(path): return [f'no such article: {slug}'], []
    text = read(path); fm = front_matter(text); body = text.split('\n---\n', 1)[-1]
    errs = []
    if 'TODO' in text: errs.append('TODO left in: ' + ', '.join(k for k, v in fm.items() if 'TODO' in json.dumps(v)) or 'body')
    errs += editorial_gate.check(slug)[2]
    spelling, look = language_check.check(path, language_check.known_names())
    errs += spelling
    # Against the whole site, not only the last fortnight: a batch is dated months back.
    errs += sameness_check.check([sameness_check.parse(path)], sameness_check.recent(36500, {slug}))[slug][0]
    if fm.get('brand') not in {b['id'] for b in json.loads(read(BRANDS))}: errs.append(f'brand "{fm.get("brand")}" is not in src/data/brands.json')
    if fm.get('pen') not in PENS: errs.append('pen must be one of: ' + ', '.join(PENS))
    if not re.match(r'^(about )?[$£€¥][\d,.]+k?( |$)', str(fm.get('price', ''))): errs.append('price must start with a short sum, then " / " and the detail: "$5,050 / US, Dagogo, 2019"')
    elif len(str(fm['price']).split(' / ')[0]) > 14: errs.append('the first part of price is too long and would print small: keep "$5,050", put the rest after " / "')
    if not isinstance(fm.get('priceUsd'), (int, float)) or fm['priceUsd'] <= 0: errs.append('priceUsd must be a number above 0')
    opening = body.split('<!-- cut -->')[0]
    if not re.search(r'[$£€¥]\s?\d', opening): errs.append('the opening (before the cut) must give the price')
    for s in fm.get('sources') or []:
        if re.search(r'#\d+$', s.get('url', '')): errs.append(f'broken anchor on a source: {s["url"]}')
    used = [(fm.get(k) or {}).get('src', '') for k in ('image', 'thumb')]
    photos = re.findall(r'^!\[([^\]]*)\]\(([^)\s]*)\)[ \t]*\n\n(.*)$', body, re.M)
    if len(photos) != body.count('!['): errs.append('each photo in the text stands alone, with an empty line and then its caption')
    for alt, src, cap in photos:
        used.append(src)
        if len(alt) < 15: errs.append(f'alt text too short: {src}')
        if not re.fullmatch(r'\*[^*].*Photo: .+\.\*', cap): errs.append(f'caption after {os.path.basename(src)} must be *Text. Photo: Source.*')
    for u in used:
        name = os.path.basename(u)
        if not name.startswith(('cut-', 'fade-', 'melt-')): errs.append(f'boxed photo: {name or "none"} (make it with tools/import/photo.py)')
        elif not os.path.exists(os.path.join(PHOTOS, name)): errs.append(f'photo missing: {name}')
    return sorted(set(errs)), look


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    bad = 0
    for slug in sys.argv[1:]:
        errs, look = check(slug); bad += bool(errs)
        print(('FAIL ' if errs else 'PASS ') + slug)
        for e in errs: print('  -', e)
        if look: print('  spelling, only if wrong:', ', '.join(look))
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
