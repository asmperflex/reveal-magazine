"""Rule no. 1, points 6-7: turns Cheetah's ticks on the approval page into what goes live.

Runs on the edition branch (daily/<date> or monthly/<YYYY-MM>) with the pull request body in a file:

  python3 publish.py daily   BODY_FILE  now|deadline
  python3 publish.py monthly BODY_FILE  now

Prints one JSON line {"action": "publish"|"close"|"wait", "slugs": [...], "why": "..."} and, for "publish", moves the chosen
candidates (and the new device profiles they link to) from src/content/drafts/ into src/content/articles/, strips links to
pages that stay unpublished, deletes the rest of the drafts of that edition, and records the outcome in the edition file.

Daily:   ctl:none ticked -> close, nothing goes live.
         pieces ticked   -> publish up to max_publish of them, in the editor-in-chief's order ("now" needs ctl:now ticked,
                            "deadline" publishes the ticked pieces anyway).
         nothing ticked  -> at the deadline, the EIC's single best piece only; before it, wait.
Monthly: exactly one piece ticked AND ctl:now ticked -> publish it. Anything else -> wait. There is never a fallback.
"""
import json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import rhythm
from common import ART, PIPE, ROOT, cfg, dump_md, load_json, read_article, save_json, today

DRAFTS = os.path.join(os.path.dirname(ART), 'drafts')
TICK = re.compile(r'^\s*[-*]\s*\[[xX]\].*?<!--\s*(pick|ctl):([\w.-]+)\s*-->', re.M)


def ticks(body):
    picks, ctl = [], set()
    for kind, val in TICK.findall(body or ''):
        (picks.append(val) if kind == 'pick' else ctl.add(val))
    return picks, ctl


def decide(kind, body, when, entries, best, max_publish):
    picks, ctl = ticks(body)
    known = {e['slug']: e for e in entries if e.get('slug')}
    ok = lambda s: s in known and known[s].get('eic', {}).get('publishable', known[s].get('photo') in ('ok', 'own'))
    picks = [s for s in picks if s in known]
    if 'none' in ctl:
        return 'close', [], 'Cheetah: không đăng'
    if kind == 'monthly':
        if 'now' in ctl and len(picks) == 1 and ok(picks[0]):
            return 'publish', picks, 'Cheetah chọn 1 bài số đặc biệt'
        return 'wait', [], 'số đặc biệt chờ Cheetah tích đúng 1 bài + Đồng ý đăng'
    rank = lambda s: known[s].get('eic', {}).get('rank', 99)
    chosen = sorted((s for s in picks if ok(s)), key=rank)[:max_publish]
    if chosen and ('now' in ctl or when == 'deadline'):
        return 'publish', chosen, f'Cheetah duyệt {len(chosen)} bài'
    if when == 'deadline' and not picks:
        return ('publish', [best], 'quá hạn, chưa duyệt: TBT đăng 1 bài xuất sắc nhất') if best and ok(best) else ('close', [], 'quá hạn, không có bài đăng được')
    return 'wait', [], 'chờ Cheetah'


def apply(kind, date, ed, chosen, edition_path):
    src_dir = os.path.join(DRAFTS, 'daily', date) if kind == 'daily' else os.path.join(DRAFTS, 'monthly', date[:7])
    moved = []
    for e in ed['pieces']:
        if e.get('slug') in chosen:
            d = os.path.join(ROOT, e['dir']) if e.get('dir') else src_dir
            shutil.move(os.path.join(d, e['slug'] + '.md'), os.path.join(ART, e['slug'] + '.md'))
            moved.append(e['slug'])
    # new device profiles go live only when a published piece links to them
    texts = ''.join(open(os.path.join(ART, s + '.md')).read() for s in moved)
    for p in ed.get('device_pages', []):
        if p.get('status') == 'candidate' and f"/{p['slug']}/" in texts:
            shutil.move(os.path.join(ROOT, p['dir'], p['slug'] + '.md'), os.path.join(ART, p['slug'] + '.md'))
            moved.append(p['slug'])
            p['published'] = True
    live = {f[:-3] for f in os.listdir(ART) if f.endswith('.md')}
    dead = re.compile(r'\[([^\]]+)\]\(/[a-z-]+/([\w-]+)/\)')
    for s in moved:  # links to pages that stay in drafts become plain text
        path = os.path.join(ART, s + '.md')
        meta, body = read_article(path)
        body = dead.sub(lambda m: m.group(0) if m.group(2) in live else m.group(1), body)
        open(path, 'w').write(dump_md(meta, body))
    # law of form: the pieces that go live, in their final order, still may not repeat a page frame within 30 pieces
    rhythm.assign([os.path.join(ART, s + '.md') for s in moved])
    rhythm.assign()
    shutil.rmtree(src_dir, ignore_errors=True)  # unchosen candidates are kept only in the edition record and the PR history
    for e in ed['pieces']:
        e['published'] = e.get('slug') in chosen
    save_json(edition_path, ed)
    return moved


def main():
    kind, body_file, when = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else 'now')
    date = today()
    path = os.path.join(PIPE, 'editions', f'{date}.json' if kind == 'daily' else f'monthly-{date[:7]}.json')
    ed = load_json(path, {'pieces': []})
    best = ed.get('best') if kind == 'daily' else None
    action, slugs, why = decide(kind, open(body_file).read(), when, ed['pieces'], best, cfg().get('max_publish', 3))
    moved = apply(kind, date, ed, slugs, path) if action == 'publish' else []
    if action != 'wait':
        ed['decision'] = {'action': action, 'slugs': slugs, 'why': why}
        save_json(path, ed)
    print(json.dumps({'action': action, 'slugs': slugs, 'moved': moved, 'why': why}, ensure_ascii=False))


if __name__ == '__main__':
    main()
