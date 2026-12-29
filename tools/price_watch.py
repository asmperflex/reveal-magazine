#!/usr/bin/env python3
"""Keep the catalogue's reference prices current (src/data/catalog.json). Plain text matching: no AI, no paid search.

A source with a `page` is a price list that gets replaced: the page always links to the newest file.
When that file is a new one, both lists are read. The line that carried a component's price in the old list
is looked for in the new one, word for word; the figure that stands there now is the new price.
A line that is missing, doubled, or more than 40% off changes nothing: those are only reported.

  python3 tools/price_watch.py            report
  python3 tools/price_watch.py --write    report and update catalog.json
  python3 tools/price_watch.py --try rega OLD_LIST_URL    compare an older list with the present one, changing nothing
  --data FILE    another catalog.json
A list that cannot be reached is skipped.
"""
import io, json, re, shutil, subprocess, sys, tempfile, unicodedata, urllib.request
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
    pdf = get(url)
    if shutil.which('pdftotext'):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d, 'list.pdf'); f.write_bytes(pdf)
            return subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(f), '-'], capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
    from pypdf import PdfReader  # pip install pypdf
    return '\n'.join(p.extract_text(extraction_mode='layout') for p in PdfReader(io.BytesIO(pdf)).pages)

def words(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.findall(r'[a-z0-9]+', ''.join(c for c in s if not unicodedata.combining(c)))

def lines(doc):
    """anchor (the line's words without the figure) -> the figures found with it"""
    out = defaultdict(list)
    for l in doc.splitlines():
        for m in MONEY.finditer(l):
            rest = ' '.join(words(l[:m.start()] + ' # ' + l[m.end():]))
            if re.search('[a-z]', rest): out[rest].append(int(re.sub(r'\D', '', m[1])))
    return out

def compare(items, old, new):
    """[(item, new price or None, why)]"""
    a, b, res = lines(old), lines(new), []
    for i in items:
        need = set(words(i['n']))
        at = [k for k, v in a.items() if v == [i['p']] and need & set(k.split())]
        full = [k for k in at if need <= set(k.split())]
        at = min([full], key=len) if full else at
        # of several lines, the one with the fewest further words names the component itself
        at = sorted(at, key=lambda k: len(k.split()))
        if not at or (len(at) > 1 and len(at[0].split()) == len(at[1].split())): res.append((i, None, 'not found in the old list')); continue
        p = b.get(at[0], [])
        if len(p) != 1: res.append((i, None, 'not found in the new list')); continue
        if abs(p[0] - i['p']) > .4 * i['p']: res.append((i, None, f'{p[0]} is too far off')); continue
        res.append((i, p[0], ''))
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
        res = compare([i for i in cat['items'] if i['s'] == key], a, b)
        print(f'{key}: {len(a)} and {len(b)} characters, {sum(1 for r in res if r[1])} of {len(res)} read')
        for i, p, why in res: print(f"   {i['n']}: {i['p']} -> {p} {why}")
        return
    added = {}
    for key, src in cat['sources'].items():
        if not src.get('page'): continue
        try:
            url = newest(src)
            if not url or url == src['url']: print(f"{key}: {'no list found on its page' if not url else 'same list'}"); continue
            res = compare([i for i in cat['items'] if i['s'] == key], text(src['url']), text(url))
        except Exception as e: print(f'{key}: skipped, {e}'); continue
        ok = [r for r in res if r[1]]; moved = [r for r in ok if r[1] != r[0]['p']]
        print(f"{key}: new list {url}: {len(ok)} of {len(res)} read, {len(moved)} changed")
        for i, p, why in res:
            if why or p != i['p']: print(f"   {i['b']} {i['n']}: {i['p']} -> {p}" if p else f"   {i['b']} {i['n']}: {why}")
        for i, p, _ in moved: i['p'] = p
        if not ok: continue
        # What was read moves to the new list, so that each price cites the list it stands in. The rest stays with the old one, no longer watched.
        y = re.findall(r'20\d\d', url.rsplit('/', 1)[-1])
        fresh = {**src, 'url': url, 'year': int(y[-1]) if y else date.today().year, 'checked': str(date.today())}
        if len(ok) == len(res): src.update(fresh)
        else:
            name = f"{key.split('-')[0]}-{date.today():%Y%m%d}"; added[name] = fresh; src.pop('page'); src.pop('file', None)
            for i, _, _ in ok: i['s'] = name
    cat['sources'].update(added)
    if write:
        j = lambda v: json.dumps(v, ensure_ascii=False)
        s = '{\n "rates": ' + j(cat['rates']) + ',\n "makers": ' + j(cat['makers']) + ',\n "sources": {\n' + ',\n'.join(f'  {j(k)}: {j(v)}' for k, v in cat['sources'].items()) + '\n },\n "items": [\n' + ',\n'.join('  ' + j(i) for i in cat['items']) + '\n ]\n}\n'
        if s != raw: DATA.write_text(s, encoding='utf-8', newline='\n')

if __name__ == '__main__': main()
