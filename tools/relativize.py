# Make a copy of the Astro build whose links work when served from any sub-path (for the claude.ai preview).
import os, re, shutil, sys, json
src, dst = sys.argv[1], sys.argv[2]
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst)
def fix_url(u, prefix):
    if u.startswith('//'): return u
    path, frag = (u.split('#', 1) + [''])[:2]
    p = path.lstrip('/')
    if p == '' or p.endswith('/'): p += 'index.html'
    return prefix + p + (('#' + frag) if frag else '')
for dp, _, fs in os.walk(dst):
    for f in fs:
        fp = os.path.join(dp, f); rel = os.path.relpath(fp, dst)
        depth = rel.count('/'); prefix = '../' * depth or './'
        if f.endswith('.html'):
            s = open(fp).read()
            s = re.sub(r'(href|src)="(/[^"]*)"', lambda m: f'{m.group(1)}="{fix_url(m.group(2), prefix)}"', s)
            s = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + ', '.join((prefix + c.strip().lstrip('/')) if c.strip().startswith('/') else c.strip() for c in m.group(1).split(',')) + '"', s)
            s = s.replace("fetch('/search-index.json')", f"fetch('{prefix}search-index.json')").replace('fetch(`/search-index.json`)', f'fetch(`{prefix}search-index.json`)').replace('fetch("/search-index.json")', f'fetch("{prefix}search-index.json")')
            open(fp, 'w').write(s)
        elif f.endswith('.js'):
            s = open(fp).read()
            s = s.replace('"/search-index.json"', '"../search-index.json"').replace("'/search-index.json'", "'../search-index.json'")
            open(fp, 'w').write(s)
# claude.ai reserves names starting with "_": move Astro's hashed assets to img-a/
if os.path.isdir(os.path.join(dst, '_astro')):
    os.rename(os.path.join(dst, '_astro'), os.path.join(dst, 'img-a'))
    for dp, _, fs in os.walk(dst):
        for f in fs:
            if f.endswith(('.html', '.js', '.json', '.css')):
                fp = os.path.join(dp, f); s2 = open(fp).read()
                if '_astro/' in s2: open(fp, 'w').write(s2.replace('_astro/', 'img-a/'))
rows = json.load(open(os.path.join(dst, 'search-index.json')))
for r in rows:
    r['u'] = '../' + r['u'].lstrip('/') + 'index.html'
    if r.get('i'): r['i'] = '../' + r['i'].lstrip('/')
json.dump(rows, open(os.path.join(dst, 'search-index.json'), 'w'))
print('ok')
