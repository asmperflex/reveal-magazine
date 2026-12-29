#!/usr/bin/env python3
"""Daily on Cheetah's PC: look for changed price lists and put changed prices on the site. No AI, no paid service.

Works in a clone of its own (never the one script_daily.py uses). Nothing changed: nothing is pushed.
Changed: branch prices/auto-…, a pull request listing old and new prices, merged only when its checks are green.

  python price_publish.py CLONE            the daily run
  python price_publish.py CLONE --dry      stops before anything is pushed
"""
import json, os, subprocess, sys, time
from datetime import datetime
from pathlib import Path

os.environ.update(GIT_TERMINAL_PROMPT='0', GH_PROMPT_DISABLED='1') # a lost sign-in must fail, not wait
REPO, DRY = Path(sys.argv[1]), '--dry' in sys.argv
if (REPO / '.git').exists() is False: sys.exit(f'{REPO} is not a clone')
if not (REPO / 'tools/price_watch.py').exists() and not DRY: sys.exit('price_watch.py is not on main yet')

def run(*a, check=True):
    r = subprocess.run(a, cwd=REPO, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if check and r.returncode: sys.exit(f"{' '.join(a[:3])} failed: {(r.stderr or r.stdout).strip()[:400]}")
    return r.stdout.strip()

print(datetime.now().isoformat(timespec='minutes'))
run('git', 'fetch', '-q', 'origin', 'main')
if run('git', 'status', '--porcelain'): sys.exit('this clone has changes of its own: look at it first')
if any(p['headRefName'].startswith('prices/') for p in json.loads(run('gh', 'pr', 'list', '--state', 'open', '--json', 'headRefName'))):
    sys.exit('an earlier price pull request is still open')
run('git', 'checkout', '-q', '-B', 'prices-main', 'origin/main')
report = run(sys.executable, 'tools/price_watch.py', '--write'); print(report)
if not run('git', 'status', '--porcelain', 'src/data/catalog.json'): sys.exit(0)
if DRY:
    print(run('git', 'diff', '--stat')); run('git', 'checkout', '-q', '--', 'src/data/catalog.json'); sys.exit(0)
branch = f'prices/auto-{datetime.now():%Y%m%d-%H%M}'
run('git', 'checkout', '-q', '-b', branch); run('git', 'add', 'src/data/catalog.json')
run('git', '-c', 'user.name=Reveal', '-c', 'user.email=asmperflex@users.noreply.github.com', 'commit', '-q', '-m', "Reference prices: changes from the makers' lists"); run('git', 'push', '-q', '-u', 'origin', branch)
run('gh', 'pr', 'create', '--head', branch, '--base', 'main', '--title', "Reference prices: changes from the makers' lists", '--body', f'Found by tools/price_watch.py.\n\n```\n{report}\n```')
head = run('git', 'rev-parse', 'HEAD')
for _ in range(45): # the checks take about 8 minutes
    time.sleep(60)
    c = json.loads(run('gh', 'pr', 'view', branch, '--json', 'statusCheckRollup'))['statusCheckRollup']
    build = [x for x in c if x.get('name') == 'build']
    if not build or any(x.get('status') != 'COMPLETED' for x in c): continue
    if any(x.get('conclusion') != 'SUCCESS' for x in build) or any(x.get('conclusion') not in ('SUCCESS', 'SKIPPED', 'NEUTRAL') for x in c):
        # its own pull request only: left open, it would stop every later run
        run('gh', 'pr', 'close', branch, '--delete-branch'); sys.exit(f'checks failed, {branch} closed, nothing published')
    run('gh', 'pr', 'merge', branch, '--squash', '--delete-branch', '--match-head-commit', head); print('merged'); sys.exit(0)
sys.exit(f'checks not finished, {branch} left open')
