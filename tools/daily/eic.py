"""Step 3 (rule no. 1, points 5-7): the EDITOR-IN-CHIEF (Claude Opus 5.5).

Daily: reads all five finished candidates and ranks them 1-5. Rank 5 is the piece the editor-in-chief drops; ranks 1-4 are
recommended; rank 1 is "the single best piece", the only one that goes live if Cheetah does not answer by the deadline.
All five still go to Cheetah. A piece that cannot legally be published (no real photo of the device, fails the charter gate)
is ranked below every publishable one.
Monthly: ranks the two special-issue candidates and recommends one; Cheetah chooses, nothing goes live without his OK.
Writes the verdict into pipeline/editions/<date>.json (and monthly-<YYYY-MM>.json).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import PIPE, ROOT, cfg, llm_json, load_json, log, read_article, save_json, today
import write as W

VERDICT = {
    'type': 'object', 'additionalProperties': False, 'required': ['ranking', 'summary'],
    'properties': {
        'ranking': {'type': 'array', 'items': {
            'type': 'object', 'additionalProperties': False, 'required': ['slug', 'rank', 'score', 'verdict'],
            'properties': {'slug': {'type': 'string'}, 'rank': {'type': 'integer'},
                           'score': {'type': 'integer', 'description': '1-10, the editor-in-chief\'s own mark'},
                           'verdict': {'type': 'string', 'description': 'two sentences in Vietnamese for the owner: strengths, weakness, why this rank'}}}},
        'summary': {'type': 'string', 'description': 'three sentences in Vietnamese for the owner about today\'s edition'},
    },
}

SYSTEM = W.STYLE + """

You are now Reveal's EDITOR-IN-CHIEF. You judge finished pieces against the charter and against each other: accuracy and
attribution, depth for a reader who owns a six-figure system, the hook, the prose, freshness of the subject, and whether the
piece can legally be published (a real photo of the device; the charter gate). Point 8 of rule no. 1 weighs heavily: a piece that praises without balance, lacks real weaknesses, or pastes owners' words
instead of synthesising them ranks low. Rank every candidate; rank 1 is the best.
Be decisive and honest; the owner reads your verdicts on a phone, so write them in clear Vietnamese, two sentences each."""


def candidates(entries, base):
    out = []
    for e in entries:
        if e.get('status') not in ('candidate', 'needs-photo') or not e.get('slug'):
            continue
        path = os.path.join(ROOT, e.get('dir') or base, e['slug'] + '.md')
        if os.path.exists(path):
            meta, body = read_article(path)
            out.append((e, meta, body))
    return out


def judge(cands, what):
    c = cfg()
    payload = [{'slug': e['slug'], 'publishable': e.get('photo') in ('ok', 'own') and not e.get('gate') and not e.get('rules'),
                'blockers': (e.get('gate') or []) + (e.get('rules') or []) + ([] if e.get('photo') in ('ok', 'own') else ['no real photo of the device']),
                'editor': e.get('editor'), 'meta': {k: m.get(k) for k in ('title', 'dek', 'kind', 'category', 'product', 'sources')},
                'body': b} for e, m, b in cands]
    v = llm_json(SYSTEM, f'{what}\n\nCandidates (JSON):\n' + json.dumps(payload, ensure_ascii=False), VERDICT, effort='xhigh', model=c['eic_model'])
    by = {r['slug']: r for r in v['ranking']}
    pub = {p['slug']: p['publishable'] for p in payload}
    # publishable pieces always rank above blocked ones, whatever the model said
    order = sorted((e for e, _, _ in cands), key=lambda e: (not pub[e['slug']], by.get(e['slug'], {}).get('rank', 99)))
    for i, e in enumerate(order, 1):
        r = by.get(e['slug'], {})
        e['eic'] = {'rank': i, 'score': r.get('score'), 'verdict': r.get('verdict', ''), 'publishable': pub[e['slug']]}
    return v.get('summary', '')


def main():
    date = today()
    path = os.path.join(PIPE, 'editions', f'{date}.json')
    ed = load_json(path, {'pieces': []})
    cands = candidates(ed['pieces'], os.path.join('src', 'content', 'drafts', 'daily', date))
    if cands:
        ed['eic_summary'] = judge(cands, f'Today ({date}) there are {len(cands)} candidates. Rank them all. The last one is dropped.')
        ranked = sorted((e for e, _, _ in cands), key=lambda e: e['eic']['rank'])
        ranked[-1]['eic']['dropped'] = True
        best = next((e for e in ranked if e['eic']['publishable']), None)
        ed['best'] = best['slug'] if best else None
        save_json(path, ed)
        log('EIC: ' + ' > '.join(f"{e['slug']}({e['eic']['score']})" for e in ranked) + f" | best: {ed['best']}")
    mpath = os.path.join(PIPE, 'editions', f'monthly-{date[:7]}.json')
    mon = load_json(mpath, None)
    if mon and not mon.get('eic_summary'):
        mc = candidates(mon['pieces'], os.path.join('src', 'content', 'drafts', 'monthly', date[:7]))
        if mc:
            mon['eic_summary'] = judge(mc, 'The two special-issue candidates of the month. Rank both; rank 1 is your recommendation.')
            mon['recommended'] = min((e for e, _, _ in mc), key=lambda e: e['eic']['rank'])['slug']
            save_json(mpath, mon)


if __name__ == '__main__':
    main()
