"""Product index and automatic links: every device a piece names links to that device's page on Reveal.

A device page = any article with a `product` (its introduction/review), plus devices named in comparison
pieces that carry a slug. Matching is on the full product name ("Magico M3"), case-insensitive,
first mention only, never inside headings, existing links, or the article's own page.
Usage: python3 links.py [slug ...]   (re-links today's pieces after new device pages were created)
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, dump_md, load_json, read_article, today


def product_index():
    idx = {}
    for f in sorted(os.listdir(ART)):
        if not f.endswith('.md'):
            continue
        m, _ = read_article(os.path.join(ART, f))
        url = f"/{m.get('category')}/{f[:-3]}/"
        if m.get('product'):
            info = {'url': url, 'slug': f[:-3], 'brand': m.get('brand'), 'category': m.get('category')}
            for alias in aliases(m['product']):
                idx.setdefault(alias, info)
    return idx


def aliases(name):
    """'Magico S3 (2023)' -> also 'Magico S3'; 'dCS Vivaldi Apex DAC' -> also 'dCS Vivaldi Apex'."""
    out = [name.strip()]
    short = re.sub(r'\s*\([^)]*\)\s*$', '', name).strip()
    short = re.sub(r'\s+(DAC|amplifier|power amplifier|preamplifier|loudspeakers?|turntable|cable|power cord)$', '', short, flags=re.I).strip()
    if short != out[0] and len(short.split()) >= 2:
        out.append(short)
    return out


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def has_page(idx, name):
    n = norm(name)
    return any(norm(k) == n for k in idx)


def autolink(body, idx, self_slug=None):
    """Link the first plain mention of each known product. Returns (body, linked names)."""
    linked = []
    # protect headings and existing links from replacement
    for name, info in sorted(idx.items(), key=lambda kv: -len(kv[0])):
        if info['slug'] == self_slug or len(name) < 4:
            continue
        pat = re.compile(r'(?<![\w\[/])(' + re.escape(name) + r')(?![\w\]])', re.I)
        out, done, pos = [], False, 0
        for line in body.split('\n'):
            if done or line.startswith('#'):
                out.append(line)
                continue
            # skip text already inside [..](..)
            spans = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', line)]
            for m in pat.finditer(line):
                if any(a <= m.start() < b for a, b in spans):
                    continue
                line = line[:m.start()] + f'[{m.group(1)}]({info["url"]})' + line[m.end():]
                done = True
                linked.append(name)
                break
            out.append(line)
        body = '\n'.join(out)
    return body, linked


def relink(slugs):
    idx = product_index()
    for slug in slugs:
        p = os.path.join(ART, slug + '.md')
        if not os.path.exists(p):
            continue
        meta, body = read_article(p)
        new, linked = autolink(body, idx, slug)
        if new != body:
            open(p, 'w').write(dump_md(meta, new))
            print(f'{slug}: linked {", ".join(linked)}')


if __name__ == '__main__':
    slugs = sys.argv[1:] or [p['slug'] for p in load_json(os.path.join(PIPE, 'editions', f'{today()}.json'), {'pieces': []})['pieces'] if p.get('slug')]
    relink(slugs)
