"""Puts candidates on stage. Candidates live in src/content/drafts/ until Cheetah approves them; this copies them into
src/content/articles in the working tree only (never committed by the daily run), for two uses:

  python3 stage.py check     run the newsroom's charter gate (tools/editorial_gate.py) on every candidate and profile,
                             record the result in the edition file, then remove the copies.
  python3 stage.py preview   stage every candidate, profile and monthly special for the private preview build
                             (deployed to https://review.reveal-magazine.pages.dev, never to the public site).
"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import editorial_gate as G
import language_check as LC
import rhythm
from common import ART, PIPE, ROOT, load_json, log, save_json, today

DRAFTS = os.path.join(os.path.dirname(ART), 'drafts')


def entries(date):
    ed = load_json(os.path.join(PIPE, 'editions', f'{date}.json'), {'pieces': []})
    mon = load_json(os.path.join(PIPE, 'editions', f'monthly-{date[:7]}.json'), {'pieces': []})
    out = []
    for e in ed['pieces']:
        if e.get('slug'):
            out.append((e, os.path.join(DRAFTS, 'daily', date)))
    for e in ed.get('device_pages', []):
        if e.get('slug') and e.get('dir'):
            out.append((e, os.path.join(ROOT, e['dir'])))
    for e in mon['pieces']:
        if e.get('slug') and e.get('dir'):
            out.append((e, os.path.join(ROOT, e['dir'])))
    return ed, mon, out


def copy_in(items):
    placed = []
    for e, d in items:
        src = os.path.join(d, e['slug'] + '.md')
        dst = os.path.join(ART, e['slug'] + '.md')
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copy(src, dst)
            placed.append(dst)
    return placed


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    date = today()
    ed, mon, items = entries(date)
    if mode == 'check':
        # law of form (owner's rule, 2026-12-22): each candidate gets a page frame unused in the last 30 pieces, chosen for its content
        paths = [os.path.join(d, e['slug'] + '.md') for e, d in items]
        for slug, frame in rhythm.assign([p for p in paths if os.path.exists(p)]).items():
            log(f"[form] {slug}: {' / '.join(frame)}")
    placed = copy_in(items)
    if mode == 'preview':
        log(f'preview: {len(placed)} candidate pages staged')
        return
    try:
        for e, _ in items:
            if os.path.join(ART, e['slug'] + '.md') in placed:
                kind, w, errs = G.check(e['slug'])
                lang, _ = LC.check(os.path.join(ART, e['slug'] + '.md'), LC.known_names())
                e['gate'] = errs + [f'language: {x}' for x in lang]
                log(f"[gate] {e['slug']}: {'PASS' if not errs else 'FAIL ' + '; '.join(errs)}")
    finally:
        for p in placed:
            os.remove(p)
    # rule no. 1: no copying of form, within the day or against recent pieces
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import sameness_check as S
    daily = [(e, os.path.join(DRAFTS, 'daily', date, e['slug'] + '.md')) for e in ed['pieces'] if e.get('slug')]
    daily = [(e, p) for e, p in daily if os.path.exists(p)]
    res = S.check([S.parse(p) for _, p in daily], S.recent(14, {e['slug'] for e, _ in daily}))
    for e, _ in daily:
        errs, stock = res.get(e['slug'], ([], []))
        e['gate'] = (e.get('gate') or []) + [f'same form: {x}' for x in errs]
        e['stock_phrases'] = stock
    save_json(os.path.join(PIPE, 'editions', f'{date}.json'), ed)
    if mon['pieces']:
        save_json(os.path.join(PIPE, 'editions', f'monthly-{date[:7]}.json'), mon)


if __name__ == '__main__':
    main()
