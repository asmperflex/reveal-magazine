#!/usr/bin/env python3
"""Reveal's calendar (owner's rule, 2026-12-22): two or three pieces a day, and bulk additions go behind, never in front.

The site is ordered by date everywhere (front page, archive, sections, RSS). So a batch of pieces added by hand is dated
onto the shelf: the free places on the oldest day first, then the days before it, three to a day. Only the daily edition
(tools/daily/publish.py) puts a piece at the front.
Product profiles are the reference library, not daily reading, and do not count. Nor does a monthly special.
tools/editorial_gate.py enforces the daily limit, so a build with a crowded day cannot be deployed.

Usage: python3 tools/shelve.py                 check the calendar
       python3 tools/shelve.py SLUG [SLUG...]  put these articles behind the rest, the first slug nearest the front
Then run python3 tools/rhythm.py --assign, because the page frames follow the publishing order.
"""
import collections, datetime, glob, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ART = os.path.join(ROOT, 'src', 'content', 'articles')
MAX_A_DAY = 3
DATE = re.compile(r'^date: "?(\d{4}-\d{2}-\d{2})"?$', re.M)


def path(slug): return os.path.join(ART, slug + '.md')


def specials():
    out = set()
    for f in glob.glob(os.path.join(ROOT, 'pipeline', 'editions', 'monthly-*.json')):
        out |= {p.get('slug') for p in json.load(open(f, encoding='utf-8')).get('pieces', []) if p.get('published')}
    return out


def days():
    """{date: [slug, ...]} for everything that counts as daily reading."""
    out, skip = collections.defaultdict(list), specials()
    for f in sorted(os.listdir(ART)):
        if not f.endswith('.md') or f[:-3] in skip: continue
        front = open(os.path.join(ART, f), encoding='utf-8').read().split('\n---', 1)[0]
        if not re.search(r'^kind: "?profile"?$', front, re.M): out[DATE.search(front)[1]].append(f[:-3])
    return out


def check():
    """{slug: error} for every piece on a crowded day."""
    return {s: f'{len(v)} pieces dated {d}, at most {MAX_A_DAY} a day (python3 tools/shelve.py puts a batch behind)'
            for d, v in days().items() if len(v) > MAX_A_DAY for s in v}


def set_date(slug, date):
    text = open(path(slug), encoding='utf-8').read()
    open(path(slug), 'w', encoding='utf-8').write(DATE.sub(f'date: "{date}"', text, count=1))


def mark_added(slug, today):
    """The shelf date is a place in the running order; "updated" keeps the day the piece really went up."""
    text = open(path(slug), encoding='utf-8').read()
    if not re.search(r'^updated:', text.split('\n---', 1)[0], re.M):
        open(path(slug), 'w', encoding='utf-8').write(DATE.sub(lambda m: f'{m[0]}\nupdated: "{today}"', text, count=1))


def shelve(slugs):
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)).date().isoformat()  # Vietnam
    load = {d: len([s for s in v if s not in slugs]) for d, v in days().items()}
    load = {d: n for d, n in load.items() if n}
    day = min(load) if load else today
    for s in slugs:
        while load.get(day, 0) >= MAX_A_DAY: day = (datetime.date.fromisoformat(day) - datetime.timedelta(days=1)).isoformat()
        set_date(s, day); mark_added(s, today); load[day] = load.get(day, 0) + 1
        print(f'{s}: {day}')


def main():
    slugs = list(dict.fromkeys(sys.argv[1:]))
    missing = [s for s in slugs if not os.path.exists(path(s))]
    if missing: sys.exit('no such article: ' + ', '.join(missing))
    if slugs: shelve(slugs)
    bad = check()
    for s, e in bad.items(): print(f'FAIL {s}: {e}')
    if not bad: print(f'calendar: {len(days())} days, never more than {MAX_A_DAY} pieces a day')
    sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
