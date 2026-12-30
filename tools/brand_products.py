#!/usr/bin/env python3
"""Every component of every house, for the foot of its page: src/data/products.json.

  python3 tools/brand_products.py FOLDER MAP    FOLDER holds one <ID>.json per house, MAP says which page each ID belongs to.

`site` is the maker's own address. A row is n (name), k (kind), s (1 in production, 0 made before, absent when the source does not say), y (year), u (one link).
Links to Reveal's own pieces are not stored: src/lib-products.ts finds them at each build. Headphones and prices are left out."""
import glob, json, os, re, sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'data', 'products.json')
SKIP = re.compile(r'head-?phone|earphone|in-ear|\biems?\b|earbud|headset', re.I)
# Stax: the SR earspeakers and the units that only drive them.
EARS = {'stax': re.compile(r'(SR|SRD|SRM)-')}
norm = lambda s: re.sub(r'[^a-z0-9+]', '', s.lower())


def main(folder, mapping):
    pages, sites, dropped = {}, {}, []
    ids = json.load(open(mapping, encoding='utf-8'))
    names = {b['id']: b['name'] for b in json.load(open(os.path.join(os.path.dirname(OUT), 'brands.json'), encoding='utf-8'))}
    houses = set(names)
    for f in sorted(glob.glob(os.path.join(folder, '*.json')), key=lambda p: int(re.sub(r'\D', '', os.path.basename(p)) or 0)):
        d = json.load(open(f, encoding='utf-8'))
        own = os.path.basename(f)[:-5]  # a house outside the owner's list has a file named after its page
        page = ids[str(d.get('id'))]['page'] if str(d.get('id')) in ids else own if own in houses else None
        if not page: dropped.append(f'{f}: id not in the map'); continue
        rows = pages.setdefault(page, {})
        if re.match(r'https?://[^\s"<>]+$', d.get('site') or ''): sites.setdefault(page, d['site'])
        for p in d.get('products') or []:
            name, kind = re.sub(r' (Lautsprechersystem|Schallplattenspieler)$', '', ' '.join((p.get('name') or '').split())), ' '.join((p.get('kind') or '').split())
            if page in EARS and EARS[page].match(name): dropped.append(f'{page}: {name}'); continue
            if not name or SKIP.search(f'{name} {kind}') and 'amplifier' not in kind.lower(): dropped.append(f"{d['brand']}: {name} ({kind})"); continue
            u = (p.get('url') or '').strip().replace(' ', '%20')
            if u and not re.match(r'https?://[^\s"<>]+$', u): dropped.append(f"{d['brand']}: {name}, link left out: {u}"); u = ''
            row = {'n': name}
            if kind: row['k'] = kind
            if p.get('status') in ('current', 'discontinued'): row['s'] = int(p['status'] == 'current')
            if isinstance(p.get('year'), int) and 1900 < p['year'] < 2028: row['y'] = p['year']
            if u: row['u'] = u
            rows.setdefault(norm(name), row)
    # "Magnepan 3.7i" and "3.7i" are one component: the short name stays, with the status and link of whichever row knows the status.
    for page, rows in pages.items():
        lead = {norm(w) for w in names[page].split()}
        for k, r in list(rows.items()):
            w = r['n'].split()
            while len(w) > 1 and norm(w[0]) in lead: w = w[1:]
            short = rows.get(norm(' '.join(w)))
            if short is None or short is r: continue
            if 's' in r and 's' not in short: short.update({x: r[x] for x in ('s', 'u', 'y') if x in r})
            del rows[k]
    # Of a house that has closed nothing is still in production, so an unknown status is settled.
    alive = {x['page'] for x in ids.values() if x['active']} | (houses - {x['page'] for x in ids.values()})
    for page, rows in pages.items():
        if page not in alive:
            for r in rows.values(): r.setdefault('s', 0)
    data = {k: sorted(v.values(), key=lambda r: (r.get('k', '~'), r['n'].lower())) for k, v in sorted(pages.items()) if v}
    with open(OUT, 'w', encoding='utf-8') as o:
        o.write('{\n' + ',\n'.join(f' {json.dumps(k)}: {{"site": {json.dumps(sites.get(k))}, "ended": {json.dumps(k not in alive)}, "items": [\n' + ',\n'.join('  ' + json.dumps(r, ensure_ascii=False) for r in v) + '\n ]}' for k, v in data.items()) + '\n}\n')
    print(len(data), 'houses,', sum(map(len, data.values())), 'components;', len(dropped), 'left out'); print('\n'.join(dropped))


if __name__ == '__main__':
    main(*sys.argv[1:3])
