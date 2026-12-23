"""Shared by the import tools: where things are, and what a draft looks like."""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ART = os.path.join(ROOT, 'src', 'content', 'articles')
PHOTOS = os.path.join(ROOT, 'src', 'assets', 'photos')
BRANDS = os.path.join(ROOT, 'src', 'data', 'brands.json')
STATE = os.path.join(ROOT, 'pipeline', 'imported.json')
WORK = os.path.join(ROOT, '.import')
DEFAULT_SRC = r'C:\Setup\Reveal\step5_ready_to_publish'
SECTIONS = ('loudspeakers', 'amplification', 'digital', 'analogue', 'cables', 'rooms')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
for s in (sys.stdout, sys.stderr):
    if hasattr(s, 'reconfigure'): s.reconfigure(encoding='utf-8', errors='replace')


def source():
    """The drafts folder: REVEAL_DRAFTS (set by run.py --src) or Cheetah's usual one."""
    return os.environ.get('REVEAL_DRAFTS') or DEFAULT_SRC


def read(path):
    with open(path, encoding='utf-8-sig') as f: return f.read().replace('\r\n', '\n')


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f: f.write(text)


def draft(n):
    """(front matter as a dict, body, [photo paths]) of draft number n."""
    m = re.match(r'---\n(.*?)\n---\n(.*)', read(os.path.join(source(), f'{n}.md')), re.S)
    if not m: raise ValueError(f'{n}.md has no front matter')
    front = {}
    for line in m[1].split('\n'):
        k, _, v = line.partition(':')
        try: front[k.strip()] = json.loads(v.strip())
        except ValueError: front[k.strip()] = v.strip().strip('"')
    folder = os.path.join(source(), 'images', str(n))
    names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
    return front, re.sub(r'\n{3,}', '\n\n', m[2]).strip(), \
        [os.path.join(folder, f) for f in names if f.lower().endswith(('.webp', '.jpg', '.jpeg', '.png'))]


def state():
    return json.loads(read(STATE)) if os.path.exists(STATE) else {'published': {}, 'skipped': {}}


def save_state(s):
    for k in s: s[k] = dict(sorted(s[k].items(), key=lambda x: int(x[0])))
    write(STATE, json.dumps(s, ensure_ascii=False, indent=1) + '\n')


def front_matter(text):
    """{key: value} of a published article; every value is one line of JSON."""
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    out = {}
    for line in (m[1] if m else '').split('\n'):
        k, _, v = line.partition(':')
        try: out[k] = json.loads(v)
        except ValueError: out[k] = v.strip()
    return out
