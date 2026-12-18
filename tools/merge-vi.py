# Builds src/content/articles-vi: every English article, with Vietnamese overrides from src/content/vi.
# A vi file replaces the frontmatter keys it contains and, if it has a body, the body.
import os, re, shutil, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from vi_essays import E, BODY
root = os.path.join(os.path.dirname(__file__), '..', 'src', 'content')
src, vi, out = (os.path.join(root, d) for d in ('articles', 'vi', 'articles-vi'))
shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
def split(t):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', t, re.S); return m.group(1), m.group(2)
def keys(fm):
    d = {}
    for line in fm.split('\n'):
        k = re.match(r'([A-Za-z]+):', line)
        if k: d[k.group(1)] = line
    return d
done = 0
for f in sorted(os.listdir(src)):
    if not f.endswith('.md'): continue
    fm, body = split(open(os.path.join(src, f)).read())
    slug = f[:-3]; over, vbody = {}, ''
    p = os.path.join(vi, f)
    if os.path.exists(p):
        vfm, vbody = split(open(p).read()); over = keys(vfm)
    elif slug in E:
        t, d, s = E[slug]
        over = {k: f'{k}: {json.dumps(v, ensure_ascii=False)}' for k, v in (('title', t), ('dek', d), ('summary', s))}
        vbody = BODY.format(s=s)
    if over: done += 1
    lines = [over.pop(k, line) if (k := (re.match(r'([A-Za-z]+):', line) or [None, None])[1]) else line for line in fm.split('\n')]
    lines += list(over.values())
    open(os.path.join(out, f), 'w').write('---\n' + '\n'.join(lines) + '\n---\n' + (vbody if vbody.strip() else body))
print(f'articles-vi: {done} translated')
# Brands: Vietnamese creed, description, philosophy and hallmarks; country names in Vietnamese.
data = os.path.join(root, '..', 'data')
b = json.load(open(os.path.join(data, 'brands.json'))); v = json.load(open(os.path.join(data, 'brands-vi.json')))
C = {'Switzerland': 'Thụy Sĩ', 'USA': 'Mỹ', 'England': 'Anh', 'Netherlands': 'Hà Lan', 'Denmark': 'Đan Mạch', 'Germany': 'Đức', 'Japan': 'Nhật Bản', 'France': 'Pháp', 'Spain': 'Tây Ban Nha', 'Scotland': 'Scotland', 'Canada': 'Canada'}
for x in b:
    x.update(v.get(x['id'], {}))
    for en, vn in C.items(): x['origin'] = x['origin'].replace(en, vn)
json.dump(b, open(os.path.join(data, 'brands-merged-vi.json'), 'w'), ensure_ascii=False, indent=1)
print('brands-vi:', len(b))
