#!/usr/bin/env python3
"""Every component of every house, for the foot of its page: src/data/products.json.

  python3 tools/brand_products.py FOLDER MAP    FOLDER holds one <ID>.json per house, MAP says which page each ID belongs to.

`site` is the maker's own address. A row is n (name), k (kind), s (1 in production, 0 made before, absent when the source does not say), y (year), u (one link).
Links to Reveal's own pieces are not stored: src/lib-products.ts finds them at each build. Headphones and prices are left out."""
import glob, json, os, re, sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'data', 'products.json')
SKIP = re.compile(r'head-?phone|earphone|in-ear|\biems?\b|earbud|headset', re.I)
norm = lambda s: re.sub(r'[^a-z0-9+]', '', s.lower())


def main(folder, mapping):
    pages, sites, dropped = {}, {}, []
    ids = json.load(open(mapping, encoding='utf-8'))
    for f in sorted(glob.glob(os.path.join(folder, '*.json')), key=lambda p: int(re.sub(r'\D', '', os.path.basename(p)) or 0)):
        d = json.load(open(f, encoding='utf-8'))
        if str(d.get('id')) not in ids: dropped.append(f'{f}: id not in the map'); continue
        page = ids[str(d['id'])]['page']
        rows = pages.setdefault(page, {})
        if re.match(r'https?://[^\s"<>]+$', d.get('site') or ''): sites.setdefault(page, d['site'])
        for p in d.get('products') or []:
            name, kind = ' '.join((p.get('name') or '').split()), ' '.join((p.get('kind') or '').split())
            if not name or SKIP.search(f'{name} {kind}') and 'amplifier' not in kind.lower(): dropped.append(f"{d['brand']}: {name} ({kind})"); continue
            u = p.get('url') or ''
            if u and not re.match(r'https?://[^\s"<>]+$', u): dropped.append(f"{d['brand']}: {name}, link left out: {u}"); u = ''
            row = {'n': name}
            if kind: row['k'] = kind
            if p.get('status') in ('current', 'discontinued'): row['s'] = int(p['status'] == 'current')
            if isinstance(p.get('year'), int) and 1900 < p['year'] < 2028: row['y'] = p['year']
            if u: row['u'] = u
            rows.setdefault(norm(name), row)
    data = {k: sorted(v.values(), key=lambda r: (r.get('k', '~'), r['n'].lower())) for k, v in sorted(pages.items()) if v}
    with open(OUT, 'w', encoding='utf-8') as o:
        o.write('{\n' + ',\n'.join(f' {json.dumps(k)}: {{"site": {json.dumps(sites.get(k))}, "items": [\n' + ',\n'.join('  ' + json.dumps(r, ensure_ascii=False) for r in v) + '\n ]}' for k, v in data.items()) + '\n}\n')
    print(len(data), 'houses,', sum(map(len, data.values())), 'components;', len(dropped), 'left out'); print('\n'.join(dropped))


if __name__ == '__main__':
    main(*sys.argv[1:3])
