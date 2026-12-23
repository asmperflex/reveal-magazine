#!/usr/bin/env python3
"""Language desk machine check (rule no. 1: every piece passes an independent language check after editing).

Fails (exit 1) on text a reader sees (title, dek, summary, pull, pros, cons, image alt, body outside quotations):
  - forum usernames / handles: lowercase+digits (mxk116), Capital+lowercase+digits (Wdh777), underscores (pk_LA),
    asterisks inside words (RUIN*ish), camelCase not in the known-names list (FatChinchilla)
  - names the piece itself marks as a poster ("X writes", "posting as X") when X is not a known name
  - doubled words, stray characters, unbalanced quotes/brackets, American spellings from a short list
Reports (does not fail) words unknown to an English dictionary and to Reveal's known names, for a human/LLM to review.

Usage: python3 tools/language_check.py FILE.md [...]     (--json for machine output)
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
US_UK = {'color': 'colour', 'colors': 'colours', 'analyze': 'analyse', 'analyzed': 'analysed', 'center': 'centre',
         'centered': 'centred', 'favorite': 'favourite', 'behavior': 'behaviour',
         'flavor': 'flavour', 'program': 'programme', 'aluminum': 'aluminium', 'defense': 'defence', 'catalog': 'catalogue',
         'gray': 'grey', 'fiber': 'fibre', 'realize': 'realise', 'realized': 'realised', 'organize': 'organise', 'recognize': 'recognise',
         'traveled': 'travelled', 'modeled': 'modelled', 'labeled': 'labelled', 'honor': 'honour', 'neighbor': 'neighbour', 'humor': 'humour'}
VERBS = r'(?:writes|wrote|reports|reported|says|said|calls|called|judges|judged|asks|asked|replies|replied|answers|answered|recalls|posted|posts|lists|concedes|hopes|notes|adds|argues|counters|suggests)'


def known_names():
    names = set()
    try:
        for b in json.load(open(os.path.join(ROOT, 'src', 'data', 'brands.json'))):
            names |= set(re.findall(r"[\w'’.-]+", b.get('name', '') + ' ' + b.get('id', '')))
    except Exception:
        pass
    art = os.path.join(ROOT, 'src', 'content', 'articles')
    for f in os.listdir(art) if os.path.isdir(art) else []:
        for line in open(os.path.join(art, f)):
            if line.startswith(('product:', 'title:', 'specs:', 'type:', 'typeNote:')):
                names |= set(re.findall(r"[\w'’.-]+", line))
    extra = os.path.join(ROOT, 'pipeline', 'known-words.txt')
    if os.path.exists(extra):
        names |= {w.strip() for w in open(extra) if w.strip() and not w.startswith('#')}
    return {n.strip(".-'’") for n in names}


def visible(text):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
    fm, body = (m.group(1), m.group(2)) if m else ('', text)
    parts = []
    for line in fm.split('\n'):
        k = line.split(':', 1)[0]
        if k in ('title', 'seoTitle', 'dek', 'summary', 'pull', 'pros', 'cons', 'scoreNote', 'typeNote', 'type', 'image', 'thumb'):
            v = line.split(':', 1)[1]
            if k in ('image', 'thumb'):
                v = ' '.join(re.findall(r'"alt":\s*"([^"]*)"', v))
            parts.append(v)
    body = re.sub(r'<!--.*?-->', ' ', body)
    body = re.sub(r'\]\([^)]*\)', ']', body)  # link targets are not visible
    return '\n'.join(parts) + '\n' + body


def unquoted(s):
    return re.sub(r'[“"][^”"\n]{0,400}[”"]', ' … ', s)  # a mark, or the words around a quotation would look doubled


def check(path, names):
    text = open(path).read()
    vis = visible(text)
    free = unquoted(vis)
    errs, review = [], []
    toks = set(re.findall(r"[A-Za-z0-9_*’'-]+", free))
    for t in sorted(toks):
        w = t.strip("'’-")
        if not w or w in names:
            continue
        if re.fullmatch(r'(mk|v|f|sme|ii)\d+[a-z]?', w, re.I):
            continue  # model marks (mk2, v0, f113)
        if re.fullmatch(r'[a-z]+[a-z_]*\d+[a-z0-9_]*', w) and not re.fullmatch(r'\d*(st|nd|rd|th|s|mm|cm|kg|lb|hz|khz|db|w|v|a)', w):
            errs.append(f'forum handle? "{w}"')
        elif re.fullmatch(r'[A-Z][a-z]{2,}\d{2,}[a-z]*', w):
            errs.append(f'forum handle? "{w}"')
        elif '_' in w or re.search(r'\w\*\w', w):
            errs.append(f'forum handle / stray character "{w}"')
        elif re.fullmatch(r'[A-Z]?[a-z]{2,}[A-Z][a-z]+\w*', w) and w not in names:
            errs.append(f'camelCase name (forum handle?) "{w}"')
    try:
        from spellchecker import SpellChecker
        sp = SpellChecker()
    except ImportError:
        sp = None
    for m in re.finditer(r"(?:posting as|member|user)\s+([A-Za-z][\w*’'-]{2,})\b|\b([A-Za-z][\w*’'-]{2,})\s+" + VERBS + r'\b', free):
        n = (m.group(1) or m.group(2)).rstrip("’'s") if (m.group(1) or m.group(2)).endswith(("’s", "'s")) else (m.group(1) or m.group(2))
        if n in names or '-' in n or n[0].isupper() and not re.search(r'\d|_|\*', n):
            continue  # capitalised names are checked by the patterns above and the LLM desk
        if re.search(r'\d|_|\*', n) or (sp is not None and n.lower() in sp.unknown([n.lower()])):
            errs.append(f'named poster "{n}" (describe the owner instead of using a forum name)')
    for m in re.finditer(r'\b([a-z]+)\s+\1\b', free, re.I):
        if m.group(1)[0].isupper() and m.group(0) != m.group(0).lower() and m.group(1) == m.group(0).split()[1]:
            continue  # names such as "Mola Mola"
        if m.group(1).lower() not in {'that', 'had', 'very'}:
            errs.append(f'doubled word "{m.group(0)}"')
    for us, uk in US_UK.items():
        if re.search(rf'\b{us}\b', free, re.I):
            errs.append(f'American spelling "{us}" (use "{uk}")')
    if vis.count('(') != vis.count(')'):
        errs.append('unbalanced brackets')
    if (vis.count('“') != vis.count('”')) or (vis.count('"') % 2):
        errs.append('unbalanced quotation marks')
    if sp is not None:
        words = {w for w in re.findall(r"\b[a-z][a-z’'-]{3,}\b", free) if w not in names}
        review = sorted(w for w in sp.unknown(words) if w.replace('’', "'") not in sp and not re.search(r'[’\'-]', w))
    else:
        review = ['(pip install pyspellchecker for a spelling review)']
    return sorted(set(errs)), review


def main():
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    names = known_names()
    out, bad = {}, 0
    for f in files:
        errs, review = check(f, names)
        out[f] = {'errors': errs, 'review': review}
        bad += bool(errs)
        if '--json' not in sys.argv:
            print(f"{'FAIL' if errs else 'PASS'} {os.path.basename(f)}" + (': ' + ' | '.join(errs) if errs else ''))
            if review:
                print('   check spelling: ' + ', '.join(review))
    if '--json' in sys.argv:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
