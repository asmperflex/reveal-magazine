#!/usr/bin/env python3
"""Imports a batch of drafts from Cheetah's PC, one Claude Code run per piece, and opens one pull request.
Nothing goes live from here: the site changes when that pull request is merged. Guide: docs/IMPORT-BAI.md

  python tools/import/run.py --from 11 --to 30         a batch (the same command again goes on where it stopped)
  python tools/import/run.py --from 11 --to 11 --local  one piece, kept on this computer: no push, no pull request
Options: --src FOLDER   --model NAME   --retry-skipped   --minutes N (per piece)
"""
import argparse, json, os, platform, random, re, shutil, subprocess, sys, time
from common import ART, BRANDS, DEFAULT_SRC, ROOT, STATE, WORK, draft, front_matter, read, save_state, state, write

REPO = 'asmperflex/reveal-magazine'
PY = 'python' if platform.system() == 'Windows' else 'python3'
MARK = os.path.join(WORK, 'working')          # there while a piece is half done
RESULT = os.path.join(WORK, 'result.json')
CONTENT = ['src/content/articles', 'src/assets/photos', 'src/data/brands.json', 'pipeline/known-words.txt']
MAX_BATCH, SKIPS_IN_A_ROW = 30, 3


def say(text): print(time.strftime('%H:%M:%S'), text, flush=True)


def run(*cmd, ok=False, show=False, env=None):
    """Runs a program; its output, or None if it failed and ok is set."""
    exe = shutil.which(cmd[0])
    if not exe: stop(f'{cmd[0]} is not installed (docs/IMPORT-BAI.md, "Cài đặt lần đầu")')
    p = subprocess.run([exe, *cmd[1:]], cwd=ROOT, text=True, encoding='utf-8', errors='replace', env=env,
                       stdout=None if show else subprocess.PIPE, stderr=None if show else subprocess.STDOUT)
    if p.returncode and not ok: stop(f'"{" ".join(cmd[:4])}" failed:\n{(p.stdout or "")[-2500:]}')
    return None if p.returncode else (p.stdout or '').strip()


def git(*a, **k): return run('git', *a, **k)


def stop(text): sys.exit(f'\nSTOPPED: {text}')


def changed():
    """[(status, path)] of everything that differs from the last commit."""
    out = subprocess.run(['git', 'status', '--porcelain', '-z', '-uall', '--no-renames'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8').stdout
    return [(e[:2], e[3:]) for e in out.split('\0') if e]


def undo():
    """Back to the last finished piece. Only the places a piece may touch; the tree was clean when it began."""
    git('reset', '-q')
    git('checkout', '-q', '--', *CONTENT, 'pipeline/imported.json')
    git('clean', '-fdq', '--', 'src/content/articles', 'src/assets/photos')
    if os.path.exists(MARK): os.remove(MARK)


def alone():
    """Two windows in one folder would undo each other's work. The system lets go of the lock when this run ends, however it ends."""
    os.makedirs(WORK, exist_ok=True); f = open(os.path.join(WORK, 'lock'), 'a+'); f.seek(0)
    try:
        if platform.system() == 'Windows': import msvcrt; msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else: import fcntl; fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: stop('a batch is already running in another window')
    return f


def prepare(a, branch):
    """Tools, a clean tree, the right branch."""
    for m in ('numpy', 'PIL', 'onnxruntime', 'spellchecker'):
        try: __import__(m)
        except ImportError: stop('Python packages are missing: ' + PY + ' -m pip install numpy pillow onnxruntime pyspellchecker')
    for t in ('git', 'node', 'claude') + (() if a.local else ('gh',)):
        if not shutil.which(t): stop(f'{t} is not installed (docs/IMPORT-BAI.md, "Cài đặt lần đầu")')
    if os.path.exists(MARK): say(f'clearing the half-done piece {read(MARK).strip()}'); undo()
    left = changed()
    if left: stop('there are changes here that are not committed:\n  ' + '\n  '.join(p for _, p in left[:10]))
    git('fetch', '-q', 'origin', 'main')
    if not a.local:
        prs = run('gh', 'api', f'repos/{REPO}/pulls?state=open&per_page=100', '--jq', '.[]|[.head.ref,.html_url]|@tsv', ok=True)
        if prs is None: stop('GitHub does not answer: run "gh auth login"')
        for line in prs.splitlines():
            ref, url = line.split('\t')
            if ref.startswith('import/') and ref != branch: stop(f'an earlier batch still waits to be merged: {url}\nTwo batches at once would collide on the calendar.')
    if git('rev-parse', '-q', '--verify', f'refs/heads/{branch}', ok=True):
        git('checkout', '-q', branch); say(f'going on with {branch}')
    elif not a.local and git('ls-remote', '--exit-code', 'origin', f'refs/heads/{branch}', ok=True):
        git('fetch', '-q', 'origin', f'{branch}:{branch}'); git('checkout', '-q', branch); say(f'going on with {branch} from GitHub')
    else: git('checkout', '-q', '--no-track', '-b', branch, 'origin/main'); say(f'new branch {branch}')
    if git('merge', '-q', '--no-edit', 'origin/main', ok=True) is None:
        git('merge', '--abort', ok=True); stop('the site has changed in the same places since this batch began. Ask Claude to merge origin/main into ' + branch)
    if not os.path.isdir(os.path.join(ROOT, 'node_modules')): say('npm ci (once)'); run('npm', 'ci')


def claude(prompt, a, resume=None):
    """One run of Claude Code, shut in: it reads and edits inside the project only, and runs two scripts."""
    tools = ['WebSearch', 'WebFetch'] + [f'{sh}({PY} tools/import/{s} *)' for sh in ('Bash', 'PowerShell') for s in ('start.py', 'photo.py', 'check.py')]
    cmd = [shutil.which('claude'), '-p', '--model', a.model, '--output-format', 'json', '--permission-mode', 'acceptEdits']
    if resume: cmd += ['--resume', resume]
    # It may edit articles, not the scripts it is allowed to run.
    cmd += ['--allowedTools', *tools, '--disallowedTools', 'Edit(tools/**)', 'Edit(.github/**)']
    p = subprocess.Popen(cmd, cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='replace')
    try: out, err = p.communicate(prompt, timeout=a.minutes * 60)
    except subprocess.TimeoutExpired: p.kill(); p.communicate(); return {'late': True}
    except KeyboardInterrupt: p.kill(); raise
    try: r = json.loads(out[out.index('{'):])
    except ValueError: r = {'is_error': True, 'result': (err or out)[-600:]}
    if r.get('is_error') or p.returncode:
        # The plan's limit, a lost login, no network: the same for the next piece, so the batch waits.
        undo(); stop(f'Claude Code could not go on: {r.get("result") or r.get("terminal_reason") or err[-600:]}\nPieces already finished are kept. Run the same command again later.')
    return r


def faults(slug):
    """What is wrong with the piece that Claude calls finished; [] if nothing."""
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug or ''): return ['result.json has no proper slug']
    out = []
    for st, p in changed():
        new = '?' in st or 'A' in st
        if p == f'src/content/articles/{slug}.md' and new: continue
        if re.fullmatch(r'src/assets/photos/(cut|fade|melt)-[a-z0-9-]+\.webp', p) and new: continue
        if p in ('src/data/brands.json', 'pipeline/known-words.txt') and 'D' not in st: continue
        out.append(f'changed a file that is not part of this piece: {p}')
    try:
        before = json.loads(git('show', 'HEAD:src/data/brands.json')); now = json.loads(read(BRANDS))
        if now[:len(before)] != before or len(now) > len(before) + 1: out.append('brands.json: add one maker at the end, change nothing else')
    except ValueError as e: out.append(f'brands.json is not valid JSON: {e}')
    if out: return out
    c = subprocess.run([sys.executable, 'tools/import/check.py', slug], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    if c.returncode: return [(c.stdout + c.stderr)[-3000:]]
    text = read(os.path.join(ART, slug + '.md'))
    unused = [p for st, p in changed() if p.startswith('src/assets/photos/') and os.path.basename(p) not in text]
    for p in unused: os.remove(os.path.join(ROOT, p))  # attempts that were not chosen
    return []


def result():
    try: return json.loads(read(RESULT))
    except (OSError, ValueError): return {}


def prompt(n):
    from check import PENS
    arts = [front_matter(read(os.path.join(ART, f))) for f in os.listdir(ART) if f.endswith('.md')]
    # Pieces of this batch have today's date until the end, so they come first.
    last = sorted((x for x in arts if x.get('kind') == 'review'), key=lambda x: str(x.get('updated') or x.get('date')), reverse=True)
    values = dict(n=n, py=PY, draft=f'.import/draft/{n}.md', pens=', '.join(PENS),
                  titles='; '.join(f'"{x["title"]}"' for x in last[:8]), recent_pens=', '.join(x.get('pen', '') for x in last[:4]))
    return re.sub(r'\{(' + '|'.join(values) + r')\}', lambda m: str(values[m[1]]), read(os.path.join(ROOT, 'tools', 'import', 'PROMPT.md')))


def skip(n, reason):
    undo(); s = state(); s['skipped'][str(n)] = reason; save_state(s)
    git('add', 'pipeline/imported.json')
    if changed(): git('commit', '-qm', f'Import {n}: skipped')  # nothing to record if it was skipped before for the same reason
    say(f'  {n} skipped: {reason[:200]}')


def piece(n, a):
    """True if the piece is in."""
    if os.path.exists(RESULT): os.remove(RESULT)
    write(os.path.join(WORK, 'draft', f'{n}.md'), read(os.path.join(a.src, f'{n}.md')))  # a copy: the original is never within reach
    write(MARK, f'{n}\n'); began = time.time()
    r = claude(prompt(n), a); res = result()
    if r.get('late'): skip(n, f'quá {a.minutes} phút'); return False
    wrong = [] if res.get('status') == 'skip' else faults(res.get('slug'))
    if wrong and r.get('session_id'):
        say('  sent back: ' + wrong[0][:160].replace('\n', ' '))
        r = claude('The machine check refuses this piece. Correct it, run check.py until it says PASS, and write .import/result.json again.\n\n' + '\n'.join(wrong), a, resume=r['session_id'])
        if r.get('late'): skip(n, f'quá {a.minutes} phút'); return False
        res = result(); wrong = [] if res.get('status') == 'skip' else faults(res.get('slug'))
    if res.get('status') == 'skip' or wrong: skip(n, str(res.get('reason') or 'không qua máy kiểm: ' + wrong[0][:300])); return False
    slug = res['slug']; s = state(); s['published'][str(n)] = slug; s['skipped'].pop(str(n), None); save_state(s)
    write(os.path.join(WORK, 'notes', f'{n}.json'), json.dumps(res, ensure_ascii=False, indent=1))
    git('add', '--', *CONTENT, 'pipeline/imported.json')
    git('commit', '-qm', f'Import {n}: {res.get("product") or slug}'); os.remove(MARK)
    say(f'  {n} done: {slug}, {(time.time() - began) / 60:.0f} min'); return True


def finish(a, branch):
    """The calendar, the page frames, every gate, a build, pictures of the pages; then the pull request."""
    new = [os.path.basename(p)[:-3] for p in git('diff', '--name-only', '--diff-filter=A', 'origin/main', '--', 'src/content/articles').splitlines()]
    if not new: say('no piece in this batch passed; nothing to publish'); return
    todo = [s for s in new if 'updated' not in front_matter(read(os.path.join(ART, s + '.md')))]
    if todo:
        write(MARK, 'calendar\n'); random.shuffle(todo)  # so that one kind of product does not fill a week
        run(sys.executable, 'tools/shelve.py', *todo)
        git('add', 'src/content/articles'); git('commit', '-qm', f'Calendar and page frames for {len(todo)} imported pieces'); os.remove(MARK)
    say('checking the whole site'); run(sys.executable, 'tools/editorial_gate.py', '--quiet')
    run('npx', 'astro', 'build'); run(sys.executable, 'tools/linkcheck.py', 'dist')
    pages = [f'{front_matter(read(os.path.join(ART, s + ".md")))["category"]}/{s}' for s in new]
    seen = subprocess.run([shutil.which('node'), 'tools/import/shots.mjs', *pages], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    bad = [x for x in seen.stdout.splitlines() if x.startswith('FAIL')] or ([] if seen.returncode == 0 else ['chưa chụp được trang: ' + (seen.stderr.strip().splitlines() or ['?'])[0]])
    for b in bad: say('  ' + b)
    say(f'pictures of the pages: {os.path.join(WORK, "shots")}')
    if a.local: say(f'finished on this computer, branch {branch}. Look with: npx astro preview'); return
    git('push', '-q', '-u', 'origin', branch)
    write(os.path.join(WORK, 'pr.json'), json.dumps({'title': f'Đưa bài {a.first} đến {a.last}: {len(new)} bài', 'head': branch, 'base': 'main', 'body': body(new, bad, a)}, ensure_ascii=False))
    owner = REPO.split('/')[0]
    old = run('gh', 'api', f'repos/{REPO}/pulls?state=open&head={owner}:{branch}', '--jq', '.[0].number // empty')
    where = ('-X', 'PATCH', f'repos/{REPO}/pulls/{old}') if old else (f'repos/{REPO}/pulls',)
    url = run('gh', 'api', *where, '--input', os.path.join(WORK, 'pr.json'), '--jq', '.html_url')
    say(f'pull request: {url}\nThe pieces go live when it is merged.')


def body(new, bad, a):
    s = state(); out = [f'{len(new)} bài từ `step5_ready_to_publish`. Site chỉ đổi khi merge PR này.', '']
    for n, slug in s['published'].items():
        if slug not in new: continue
        f = os.path.join(WORK, 'notes', f'{n}.json'); note = json.loads(read(f)) if os.path.exists(f) else {}
        fm = front_matter(read(os.path.join(ART, slug + '.md')))
        out.append(f'### {n}. {fm["product"]} ({fm["date"]})\n{fm["title"]}\n')
        for k, label in (('fixed', 'Đã sửa'), ('unverified', '**Chưa xác minh được**')):
            if note.get(k): out.append(f'- {label}: ' + '; '.join(map(str, note[k])))
        out.append('')
    skipped = [f'- {n}: {r}' for n, r in s['skipped'].items() if a.first <= int(n) <= a.last]
    if skipped: out += ['### Bỏ qua', *skipped, '']
    if bad: out += ['### Trang cần xem lại', *(f'- {b}' for b in bad), '']
    return '\n'.join(out)[:60000]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--from', dest='first', type=int, required=True); ap.add_argument('--to', dest='last', type=int, required=True)
    ap.add_argument('--src', default=os.environ.get('REVEAL_DRAFTS') or DEFAULT_SRC); ap.add_argument('--model', default='opus')
    ap.add_argument('--minutes', type=int, default=30); ap.add_argument('--retry-skipped', action='store_true'); ap.add_argument('--local', action='store_true')
    a = ap.parse_args(); a.src = os.path.abspath(a.src)
    if not 0 <= a.last - a.first < MAX_BATCH: stop(f'a batch is 1 to {MAX_BATCH} pieces: more is too much to look through before it goes live')
    if not os.path.isdir(a.src): stop(f'no such folder: {a.src}')
    os.environ['REVEAL_DRAFTS'] = a.src; branch = f'import/{a.first}-{a.last}'
    lock = alone(); prepare(a, branch)  # held in a variable: closing the file would release it
    s, todo = state(), []
    for n in range(a.first, a.last + 1):
        if str(n) in s['published']: continue
        if str(n) in s['skipped'] and not a.retry_skipped: continue
        if not os.path.exists(os.path.join(a.src, f'{n}.md')): say(f'{n}.md does not exist, passed over'); continue
        todo.append(n)
    say(f'{len(todo)} pieces to do: {", ".join(map(str, todo)) or "none"}')
    row = 0
    try:
        for i, n in enumerate(todo, 1):
            try: front, _, photos = draft(n)
            except ValueError as e: skip(n, str(e)); continue
            say(f'[{i}/{len(todo)}] {n}: {front.get("brand")} {front.get("model")}')
            if not photos: skip(n, 'bản nháp không có ảnh'); continue
            row = 0 if piece(n, a) else row + 1
            if row == SKIPS_IN_A_ROW: stop(f'{row} pieces in a row did not pass; something is wrong. Reasons: pipeline/imported.json')
        finish(a, branch)
    except KeyboardInterrupt: stop('by you. Finished pieces are kept; the same command goes on from here.')


if __name__ == '__main__':
    if not os.environ.get('PYTHONUTF8'):  # the older tools open files without naming an encoding; Windows would guess wrong
        try: sys.exit(subprocess.run([sys.executable, *sys.argv], env={**os.environ, 'PYTHONUTF8': '1'}).returncode)
        except KeyboardInterrupt: sys.exit(130)
    main()
