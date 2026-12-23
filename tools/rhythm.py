#!/usr/bin/env python3
"""Reveal's law of form (owner's rule, 2026-12-22): a page layout with its closing frame never repeats within 30 pieces.

Every article states three things in its front matter, chosen for its content:
  layout  how the page is built      ending  how the argument closes      next  where the reader is sent on
Pieces are read in publishing order (date, then slug), the whole site in one line. For each piece:
  1. no other piece among the 30 before it has the same layout + ending                      (the law)
  2. neither of the two pieces just before it has the same layout, or the same ending
  3. the piece just before it does not send the reader on in the same way
  4. the page has the material its frame needs (a "figures" ending needs specs, "house" needs a sister piece, ...)
tools/editorial_gate.py enforces all four, so a build with a repeat cannot be deployed.

Usage: python3 tools/rhythm.py                  check the site
       python3 tools/rhythm.py --assign         give a frame to every article that has none, or whose frame breaks the law
       python3 tools/rhythm.py --assign-all     deal the whole site again (pieces marked framePinned keep theirs)
"""
import json, os, random, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ART = os.path.join(ROOT, 'src', 'content', 'articles')
WINDOW = 30
LAYOUTS = ['poster', 'ledger', 'split', 'noir', 'classic', 'essay', 'gallery', 'folio']
WEIGHED = ['debate', 'checklist', 'balance', 'night', 'columns', 'figures', 'brief']   # pieces with pros and cons
TOLD = ['creed', 'hallmarks', 'figures', 'plaque', 'brief', 'path']                                 # pieces without
DUEL = ['counsel', 'tables', 'traits']                                                  # head to head comparisons
NEXT = ['house', 'price', 'index', 'feature', 'cards']


def load(path):
    text = open(path, encoding='utf-8').read()
    fm, body = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S).groups()
    d = {'_path': path, '_id': os.path.basename(path)[:-3], '_h2': re.findall(r'^## (.+)$', body, re.M)}
    for line in fm.split('\n'):
        m = re.match(r'([A-Za-z]+):\s?(.*)$', line)
        if m:
            try: d[m[1]] = json.loads(m[2])
            except json.JSONDecodeError: d[m[1]] = m[2].strip().strip('"')
    return d


def key(d): return (str(d.get('date'))[:10], d['_id'])
def site(): return sorted((load(os.path.join(ART, f)) for f in os.listdir(ART) if f.endswith('.md')), key=key)
def figures(d):
    """Specs that read as one figure set large, "82 kg" not a sentence (src/components/Ending.astro picks with the same test)."""
    vals = [re.split(r';| \(|, ', v)[0] for _, v in d.get('specs') or []]
    return sum(len(v) <= 18 and bool(re.match(r'[^A-Za-z]*\d', v)) for v in vals)


def photo(d): return d.get('image') or d.get('thumb') or {}


def near(d, all_):
    """Another maker's piece in the same category for similar money, with a photograph (as src/lib-rhythm.ts finds it)."""
    p = d.get('priceUsd')
    return bool(p and d.get('image')) and any(x['_id'] != d['_id'] and x.get('category') == d['category'] and x.get('image') and x.get('priceUsd')
        and x.get('brand') != d.get('brand') and .6 < x['priceUsd'] / p < 1.7 for x in all_)


def kin(d, all_): return sum(1 for x in all_ if d.get('brand') and x.get('brand') == d['brand'] and x['_id'] != d['_id'])


def layouts(d):
    """Layouts the piece can wear, with how well each suits it."""
    if d['kind'] == 'compare': return {'duel': 0}
    img, quiet = photo(d), d['kind'] in ('essay', 'philosophy')
    dark = img.get('tone') == 'graphite' or '/cut-' in img.get('src', '')
    out = {'classic': 0, 'ledger': 0, 'poster': 0, 'split': 0, 'gallery': 0}
    if dark: out['noir'] = 3                                                  # a photograph made for a dark room
    if quiet: out['essay'] = 3                                                # the writing carries the page
    elif d['kind'] == 'review': out['essay'] = 2 if d.get('pen') == 'Letter from the Forums' else -4  # hides the fact strip
    if img.get('fit') == 'cover': out['poster'] += 3                          # a full-frame photograph can open the page
    else: out['split'] += 2                                                   # an object on a ground stands beside the headline
    if img.get('tone') == 'white': out['gallery'] += 2                        # a white ground hangs well as a framed print
    if d['kind'] == 'profile': out['folio'] = 2                               # short enough to be set in two columns
    if len(d.get('specs') or []) >= 7: out['ledger'] += 2                     # a page of facts
    if d['kind'] == 'segment': out['ledger'] += 2
    if len(d.get('title', '')) > 52: out['poster'] -= 3; out['ledger'] += 1   # long headlines do not fit a poster
    if d.get('layout') in out and d['layout'] != 'classic': out[d['layout']] += 1  # the pen's own art direction
    return out


def endings(d):
    if d['kind'] == 'compare': return dict.fromkeys(DUEL, 0)
    pros, cons = len(d.get('pros') or []), len(d.get('cons') or [])
    out = {}
    if pros and cons:
        out = {'debate': 3 if pros == cons else 0, 'checklist': 2 + ((d.get('priceUsd') or 0) >= 150000) + (cons > pros),
               'balance': 1 + (pros > cons), 'columns': 1, 'brief': 0}
        if d.get('pull'): out['night'] = 3                                    # one sentence strong enough to end on
        if figures(d) >= 3: out['figures'] = 1
    else:
        out = {'brief': 1}
        if d.get('brand'): out['creed'] = out['hallmarks'] = 2
        if figures(d) >= 3: out['figures'] = 2
        if d.get('image'): out['plaque'] = 1 + (d['image'].get('fit') == 'cover')
        if len(d['_h2']) >= 3: out['path'] = 3 if d['kind'] in ('essay', 'philosophy', 'segment') else 0
    return out


def onwards(d, all_):
    out = {'cards': 0, 'index': 1, 'feature': 1}
    if kin(d, all_): out['house'] = 2
    if near(d, all_): out['price'] = 2
    return out


def frame(d): return d.get('layout'), d.get('ending')


def check(pieces=None):
    """{slug: [errors]} for every piece that breaks the law of form."""
    pieces = pieces or site(); bad = {}
    for i, d in enumerate(pieces):
        errs = []
        lay, end, nxt = d.get('layout'), d.get('ending'), d.get('next')
        if not (lay and end and nxt):
            errs.append('no page frame: needs layout, ending and next (python3 tools/rhythm.py --assign)')
        else:
            if lay not in layouts(d): errs.append(f'layout "{lay}" does not suit its photograph or kind')
            if end not in endings(d): errs.append(f'ending "{end}" lacks its material')
            if (end, nxt) == ('creed', 'house'): errs.append('the maker\'s creed would be printed twice (ending "creed", next "house")')
            if nxt not in onwards(d, pieces): errs.append(f'next "{nxt}" lacks its material')
            for back, x in enumerate(reversed(pieces[max(0, i - WINDOW):i]), 1):
                if frame(x) == frame(d): errs.append(f'page frame {lay}/{end} repeats {x["_id"]}, {back} pieces ago (law: never within {WINDOW})')
                elif back <= 2 and lay == x.get('layout') and lay != 'duel': errs.append(f'same layout "{lay}" as its neighbour {x["_id"]}')
                elif back <= 2 and end == x.get('ending'): errs.append(f'same ending "{end}" as its neighbour {x["_id"]}')
            if i and nxt == pieces[i - 1].get('next'): errs.append(f'sends the reader on ("{nxt}") exactly as {pieces[i - 1]["_id"]} does')
        if errs: bad[d['_id']] = errs
    return bad


def save(d):
    text = open(d['_path'], encoding='utf-8').read()
    head, body = text[4:].split('\n---', 1)
    lines = [l for l in head.split('\n') if not re.match(r'(layout|ending|next):', l)]
    at = next((i for i, l in enumerate(lines) if l.startswith('kind:')), len(lines) - 1) + 1
    lines[at:at] = [f'{k}: "{d[k]}"' for k in ('layout', 'ending', 'next')]
    open(d['_path'], 'w', encoding='utf-8').write('---\n' + '\n'.join(lines) + '\n---' + body)


def deal(pieces, todo, tries=400):
    """Choose a frame for each piece in `todo`: the best fit for its content that the law allows, the least seen first.
    A crowded stretch can run out of frames; then deal again with a little chance (fixed seed, so the result is repeatable).
    Every other turn deals from the newest piece back, so that a long batch behind the shelf meets the settled pieces first."""
    asked = {d['_id']: (d.get('layout'), d.get('ending'), d.get('next')) for d in todo}
    for turn in range(tries):
        stuck = _deal(pieces, todo, random.Random(turn), 0 if turn == 0 else 1 + turn / 40, back=turn % 2 == 1)
        if not stuck: return
        for d in todo: d['layout'], d['ending'], d['next'] = asked[d['_id']]
    raise SystemExit(f'{stuck}: no page frame left that has not been used within {WINDOW} pieces. Design a new layout or ending; do not lower the law.')


def _deal(pieces, todo, rnd, chance, back=False):
    waiting = {d['_id'] for d in todo}
    for i, d in reversed(list(enumerate(pieces))) if back else enumerate(pieces):
        if d['_id'] not in waiting: continue
        settled = lambda x: x['_id'] not in waiting
        around = [x for x in pieces[max(0, i - WINDOW):i] + pieces[i + 1:i + 1 + WINDOW] if settled(x)]
        close = [x for x in pieces[max(0, i - 2):i] + pieces[i + 1:i + 3] if settled(x)]
        beside = [x for x in pieces[max(0, i - 1):i] + pieces[i + 1:i + 2] if settled(x)]
        taken = {frame(x) for x in around}
        n = lambda k, v, xs: sum(x.get(k) == v for x in xs)
        recent = [x for x in (pieces[i + 1:i + 11] if back else pieces[max(0, i - 10):i]) if settled(x)]
        best = None
        for lay, a in layouts(d).items():
            for end, b in endings(d).items():
                if (lay, end) in taken or (lay != 'duel' and n('layout', lay, close)) or n('ending', end, close): continue
                s = a + b - 1.6 * n('layout', lay, recent) - 1.6 * n('ending', end, recent) + chance * rnd.random()
                if best is None or s > best[0]: best = (s, lay, end)
        if best is None: return d['_id']
        ways = {k: v - .9 * n('next', k, recent) for k, v in onwards(d, pieces).items() if not n('next', k, beside) and (best[2], k) != ('creed', 'house')}
        d['layout'], d['ending'], d['next'] = best[1], best[2], max(ways, key=ways.get)
        waiting.discard(d['_id'])


def assign(paths=(), redo=False):
    """Frame candidates outside the site (paths) or articles in it. Returns {slug: (layout, ending, next)} for what changed."""
    extra = [load(p) for p in paths]; ids = {d['_id'] for d in extra}
    pieces = sorted([d for d in site() if d['_id'] not in ids] + extra, key=key)
    bad = check(pieces)
    todo = [d for d in pieces if (d['_id'] in ids if extra else not d.get('framePinned') if redo else d['_id'] in bad)
            and (redo or not extra or d['_id'] in bad)]
    before = {d['_id']: (d.get('layout'), d.get('ending'), d.get('next')) for d in todo}
    deal(pieces, todo)
    changed = {}
    for d in todo:
        now = (d['layout'], d['ending'], d['next'])
        if now != before[d['_id']]: save(d); changed[d['_id']] = now
    return changed


def main():
    if '--assign' in sys.argv or '--assign-all' in sys.argv:
        for s, f in assign(redo='--assign-all' in sys.argv).items(): print(f'{s}: {" / ".join(f)}')
    bad = check()
    for s, errs in bad.items(): print(f'FAIL {s}: ' + ' | '.join(errs))
    print(f'law of form: {len(site()) - len(bad)}/{len(site())} pieces, no page frame repeated within {WINDOW}' if not bad else f'law of form: {len(bad)} pieces break it')
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
