#!/usr/bin/env python3
"""Keep the catalogue's reference prices current (src/data/catalog.json). Plain text matching: no AI, no paid search.

A source with a `page` is a price list that gets replaced: the page always links to the newest file.
When that file is a new one, both lists are read. The name that carried a component's price in the old list
is looked for in the new one; the figure that stands beside it now is the new price.
A name that is missing, doubled, or more than 15% off changes nothing: those are only reported.

  python3 tools/price_watch.py            report
  python3 tools/price_watch.py --write    report and update catalog.json
  python3 tools/price_watch.py --try rega OLD_LIST_URL    compare an older list with the present one, changing nothing
  --data FILE    another catalog.json
A list that cannot be reached is skipped.
"""
import io, json, re, sys, unicodedata, urllib.request
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urljoin

DATA = Path(sys.argv[sys.argv.index('--data') + 1]) if '--data' in sys.argv else Path(__file__).resolve().parent.parent / 'src/data/catalog.json'
sys.stdout.reconfigure(encoding='utf-8')
MONEY = re.compile(r"(?<![\d.,])(?:£|€|CHF|\$)?\s?(\d{1,3}(?:[,'’]\d{3})+|\d{2,6})(?:[.,](?:00|-|–))?(?![\d.,]*\d)")

def get(url):
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (price list check, once a day)'})
    return urllib.request.urlopen(r, timeout=20).read()

def text(url):
    # pypdf keeps a price on the line of its component; pdftotext shifted whole columns and gave wrong prices.
    from pypdf import PdfReader  # pip install pypdf
    return '\n'.join(p.extract_text(extraction_mode='layout') for p in PdfReader(io.BytesIO(get(url))).pages)

def words(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = re.sub(r'pre[- ]amp', 'preamp', ''.join(c for c in s if not unicodedata.combining(c)))
    return [w for w in re.findall(r'[a-z0-9]+', s) if w != 'new']

def lines(doc):
    """name -> the figures printed after it, in order, each with its distance in cells.
    Every cell between two figures may be the name; `compare` decides which one is. The distance must stay the same:
    when a price is missing from its line, the figure of the next column stands further away and is not taken for it."""
    out = defaultdict(list)
    for l in doc.splitlines():
        at = 0
        for m in MONEY.finditer(l):
            # A number inside a name or a description ("Planar 3", "168w", "10XA") is no price: without a sign, comma or decimals it must stand alone.
            if not re.search(r"[£€$,.'’]|CHF", m[0]) and not (re.search(r'\s{2}$', l[:m.start(1)]) and re.match(r'\s{2}|$', l[m.end():])): continue
            cells = [c for c in (' '.join(words(c)) for c in re.split(r'\s{2,}', l[at:m.start()])) if c]
            for n, c in enumerate(cells): out[c].append((int(re.sub(r'\D', '', m[1])), len(cells) - n))
            at = m.end()
    return out

def compare(items, old, new, until=None):
    """[(item, new price or None, why)]. A row's `l` is its name as the list prints it, where that differs from ours."""
    if until: old, new = (re.split(until, d, maxsplit=1, flags=re.I)[0] for d in (old, new))
    a, b, res = lines(old), lines(new), []
    for i in items:
        name = words(i.get('l') or i['n']); at = [' '.join(name)]; maker = words(i['b'])[:1]
        if at[0] not in a and 'l' not in i: # the name with a few more words, such as "Titan 606 floorstanding loudspeaker"
            at = sorted((k for k, v in a.items() if i['p'] in [x for x, _ in v] and name in (k.split()[:len(name)], k.split()[1:len(name) + 1] if k.split()[:1] == maker else None) and len(k.split()) <= len(name) + 7), key=lambda k: len(k.split()))
            if len(at) > 1 and len(at[0].split()) == len(at[1].split()): at = []
        was = a.get(at[0], []) if at else []
        if i['p'] not in [x for x, _ in was]: res.append((i, None, 'not found in the old list')); continue
        now = b.get(at[0], [])
        if len(set(was)) == 1 and len(set(now)) == 1 and was[0][1] == now[0][1]: p = now[0][0]
        # one name with several figures (two finishes): the same place in the row of figures, if there are as many now
        elif [d for _, d in now] == [d for _, d in was] and [x for x, _ in was].count(i['p']) == 1: p = now[[x for x, _ in was].index(i['p'])][0]
        else: res.append((i, None, 'not found in the new list')); continue
        if abs(p - i['p']) > .15 * i['p']: res.append((i, None, f'{p} is too far off')); continue
        res.append((i, p, ''))
    return res

def newest(src):
    page = get(src['page']).decode('utf-8', 'replace')
    for h in re.findall(r'''(?:href|data-downloadurl)=["']([^"']+)''', page):
        h = urljoin(src['page'], h)
        if re.search(src.get('file', r'\.pdf$'), h, re.I): return h

def main():
    cat, write = json.loads(DATA.read_text(encoding='utf-8')), '--write' in sys.argv
    raw = DATA.read_text(encoding='utf-8')
    if '--try' in sys.argv:
        key, old = sys.argv[sys.argv.index('--try') + 1:][:2]; a, b = text(old), text(cat['sources'][key]['url'])
        res = compare([i for i in cat['items'] if i['s'] == key], a, b, cat['sources'][key].get('until'))
        print(f'{key}: {len(a)} and {len(b)} characters, {sum(1 for r in res if r[1])} of {len(res)} read')
        for i, p, why in res: print(f"   {i['n']}: {i['p']} -> {p} {why}")
        return
    added = {}
    for key, src in cat['sources'].items():
        if not src.get('page'): continue
        try:
            url = newest(src)
            if not url or url == src['url']: print(f"{key}: {'no list found on its page' if not url else 'same list'}"); continue
            res = compare([i for i in cat['items'] if i['s'] == key], text(src['url']), text(url), src.get('until'))
        except Exception as e: print(f'{key}: skipped, {e}'); continue
        ok = [r for r in res if r[1]]; moved = [r for r in ok if r[1] != r[0]['p']]
        print(f"{key}: new list {url}: {len(ok)} of {len(res)} read, {len(moved)} changed")
        for i, p, why in res:
            if why or p != i['p']: print(f"   {i['b']} {i['n']}: {i['p']} -> {p}" if p else f"   {i['b']} {i['n']}: {why}")
        for i, p, _ in moved: i['p'] = p
        if not ok: continue
        # What was read moves to the new list, so that each price cites the list it stands in. The rest stays with the old one and is reported on every run.
        y = re.findall(r'20\d\d', url.rsplit('/', 1)[-1])
        fresh = {**src, 'url': url, 'year': int(y[-1]) if y else date.today().year, 'checked': str(date.today())}
        if len(ok) == len(res): src.update(fresh)
        else:
            name = f"{key.split('-')[0]}-{date.today():%Y%m%d}"; added[name] = fresh
            for i, _, _ in ok: i['s'] = name
    cat['sources'].update(added)
    if write:
        j = lambda v: json.dumps(v, ensure_ascii=False)
        s = '{\n "rates": ' + j(cat['rates']) + ',\n "makers": ' + j(cat['makers']) + ',\n "sources": {\n' + ',\n'.join(f'  {j(k)}: {j(v)}' for k, v in cat['sources'].items()) + '\n },\n "items": [\n' + ',\n'.join('  ' + j(i) for i in cat['items']) + '\n ]\n}\n'
        if s != raw: DATA.write_text(s, encoding='utf-8', newline='\n')

if __name__ == '__main__': main()
