#!/usr/bin/env python3
"""Check every external source link in published content.

Dead  = 404/410, DNS failure or connection refused: fix the link or remove it.
Blocked = 401/403/429/503 (sites that refuse robots): listed, not counted as dead.
Usage: python3 tools/extlinkcheck.py [--report ext-links.md]
"""
import glob, http.client, json, re, sys, urllib.parse, urllib.request, urllib.error, concurrent.futures as cf, socket

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
files = sorted(glob.glob('src/content/articles/*.md')) + ['src/data/brands.json', 'src/data/site.json']
where = {}
for f in files:
    for u in re.findall(r'https?://[^\s"\)\]<>]+', open(f, encoding='utf-8').read()):
        u = u.rstrip('.,;')
        if 'reveal-magazine.pages.dev' in u or 'revealacoustic.com' in u: continue
        where.setdefault(u, set()).add(f.split('/')[-1])

def check(u):
    ascii_url = urllib.parse.quote(u, safe="%/:=&?~#+!$,;'@()*[]")  # sources may carry accents or Chinese characters
    for method in ('HEAD', 'GET'):
        try:
            r = urllib.request.urlopen(urllib.request.Request(ascii_url, method=method, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'}), timeout=25)
            return u, r.status
        except urllib.error.HTTPError as e:
            if method == 'HEAD' and e.code in (403, 405, 400, 404, 429, 500, 501, 503): continue
            return u, e.code
        except (urllib.error.URLError, http.client.HTTPException, socket.timeout, ConnectionError, ValueError) as e:
            if method == 'HEAD': continue
            return u, f'error: {getattr(e, "reason", e)}'
    return u, 'error'

with cf.ThreadPoolExecutor(12) as ex:
    res = dict(ex.map(check, sorted(where)))
dead = {u: c for u, c in res.items() if c in (404, 410) or (isinstance(c, str) and ('Name or service' in c or 'refused' in c or 'nodename' in c))}
blocked = {u: c for u, c in res.items() if u not in dead and not (isinstance(c, int) and c < 400)}
lines = [f'# External links: {len(res)} checked, {len(dead)} dead, {len(blocked)} unverified (site refuses robots or timed out)', '']
for title, group in (('Dead', dead), ('Unverified', blocked)):
    lines.append(f'## {title}')
    for u, c in sorted(group.items()):
        lines.append(f'- {c} {u}  ({", ".join(sorted(where[u]))})')
    lines.append('')
out = '\n'.join(lines)
print(out)
if '--report' in sys.argv:
    open(sys.argv[sys.argv.index('--report') + 1], 'w').write(out)
sys.exit(1 if dead and '--strict' in sys.argv else 0)
