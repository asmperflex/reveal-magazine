#!/usr/bin/env python3
"""Tells Bing and the other IndexNow engines (not Google) which pages are new. Free, no account; the key is public by design:
it is the name and the content of the 32-letter .txt file in public/. Run by deploy.yml once the site is live.

Usage: python3 tools/indexnow.py          pages whose day in the live sitemap is today or yesterday (Vietnam)
       python3 tools/indexnow.py --all    every page in the live sitemap (after a large change)
       add --dry to print the count and send nothing"""
import datetime, glob, json, os, re, sys, urllib.request

HOST = 'revealacoustic.com'
key = next(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', 'public', '*.txt')) if re.fullmatch(r'[0-9a-f]{32}', os.path.basename(f)[:-4]))
AGENT = {'User-Agent': 'Mozilla/5.0 (compatible; site-deploy)'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=AGENT), timeout=30).read().decode()
assert get(f'https://{HOST}/{key}.txt').strip() == key, 'the key file is not live yet'
rows = re.findall(r'<url><loc>([^<]+)</loc>(?:<lastmod>([^<]+)</lastmod>)?</url>', get(f'https://{HOST}/sitemap.xml'))
now = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)
since = (now - datetime.timedelta(days=1)).date().isoformat()
urls = [u for u, day in rows if '--all' in sys.argv or day >= since][:10000]
print(len(urls), 'of', len(rows), 'pages')
if urls and '--dry' not in sys.argv:
    body = json.dumps({'host': HOST, 'key': key, 'urlList': urls}).encode()
    r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={**AGENT, 'Content-Type': 'application/json; charset=utf-8'}), timeout=30)
    print('IndexNow answered', r.status)
