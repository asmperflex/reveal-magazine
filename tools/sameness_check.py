#!/usr/bin/env python3
"""Rule no. 1, ban on copying form: a piece must not look or read like today's other pieces or Reveal's recent ones.

Compares each candidate with the other candidates of the day and with articles published in the last N days (default 14):
  - same pen twice in one day, or the same layout on more than two pieces of the day            -> error
  - same ## heading sequence as another piece, or >= 50% of its ## headings shared                 -> error
  - the same opening move (first 5 words) or the same closing sentence shape (last 6 words)        -> error
  - shared wording: >= 6% of the piece's 6-word sequences appear in one other piece                -> error
  - stock phrases: any 6-word sequence that also appears in 2+ other pieces                         -> listed
Usage: python3 tools/sameness_check.py CANDIDATE.md [...] [--days 14]
"""
import os, re, sys, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ART = os.path.join(ROOT, 'src', 'content', 'articles')
CUT = '<!-- cut -->'


def parse(path):
    t = open(path).read()
    m = re.match(r'---\n(.*?)\n---\n?(.*)', t, re.S)
    fm, body = m.group(1), m.group(2)
    get = lambda k: (re.search(rf'^{k}:\s*"?([^"\n]*)"?', fm, re.M) or [None, ''])[1]
    text = re.sub(r'<!--.*?-->|!\[[^\]]*\]\([^)]*\)|\]\([^)]*\)', ' ', body)
    words = re.findall(r"[a-z0-9’']+", text.lower())
    paras = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip() and not p.strip().startswith(('#', '>', '*', '-', '|'))]
    first = re.findall(r"[a-z0-9’']+", paras[0].lower())[:5] if paras else []
    last = re.findall(r"[a-z0-9’']+", paras[-1].lower())[-6:] if paras else []
    return {'path': path, 'slug': os.path.basename(path)[:-3], 'pen': get('pen'), 'layout': get('layout') or 'classic',
            'date': get('date'), 'h2': [h.strip().lower() for h in re.findall(r'^## (.+)$', body, re.M)],
            'first': ' '.join(first), 'last': ' '.join(last), 'grams': {' '.join(words[i:i + 6]) for i in range(len(words) - 5)}}


def recent(days, exclude):
    out = []
    cutoff = datetime.date.today() - datetime.timedelta(days=days)
    for f in sorted(os.listdir(ART)):
        if not f.endswith('.md') or f[:-3] in exclude:
            continue
        p = parse(os.path.join(ART, f))
        try:
            if datetime.date.fromisoformat(p['date'][:10]) < cutoff:
                continue
        except ValueError:
            continue
        out.append(p)
    return out


def check(cands, others):
    res = {}
    pool = cands + others
    for c in cands:
        errs, stock = [], set()
        same_day = [x for x in cands if x is not c]
        if c['pen'] and any(x['pen'] == c['pen'] for x in same_day):
            errs.append(f"pen '{c['pen']}' writes two pieces today")
        if sum(x['layout'] == c['layout'] for x in cands) > 2:
            errs.append(f"layout '{c['layout']}' used by more than two pieces today")
        for x in pool:
            if x is c:
                continue
            if c['h2'] and c['h2'] == x['h2']:
                errs.append(f"same headings as {x['slug']}")
            elif c['h2'] and len(set(c['h2']) & set(x['h2'])) >= max(2, len(c['h2']) / 2):
                errs.append(f"shares most headings with {x['slug']}")
            if c['first'] and c['first'] == x['first']:
                errs.append(f"opens like {x['slug']}: '{c['first']}...'")
            if c['last'] and c['last'] == x['last']:
                errs.append(f"ends like {x['slug']}")
            if c['grams']:
                share = len(c['grams'] & x['grams']) / len(c['grams'])
                if share >= 0.06:
                    errs.append(f"{share:.0%} of its wording also in {x['slug']}")
        for g in c['grams']:
            if sum(g in x['grams'] for x in pool if x is not c) >= 2:
                stock.add(g)
        res[c['slug']] = (errs, sorted(stock)[:12])
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    days = int(sys.argv[sys.argv.index('--days') + 1]) if '--days' in sys.argv else 14
    args = [a for a in args if not a.isdigit()]
    cands = [parse(a) for a in args]
    res = check(cands, recent(days, {c['slug'] for c in cands}))
    bad = 0
    for s, (errs, stock) in res.items():
        bad += bool(errs)
        print(f"{'FAIL' if errs else 'PASS'} {s}" + (': ' + ' | '.join(errs) if errs else ''))
        if stock:
            print('   stock phrases: ' + ' / '.join(stock))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
