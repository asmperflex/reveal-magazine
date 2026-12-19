"""Monday-morning report (Vietnamese): traffic of the past 7 days and affiliate activity, plus what was published.

Traffic: Cloudflare Web Analytics (GraphQL API), privacy-friendly, no cookies.
  needs secret  CF_ANALYTICS_TOKEN        (Cloudflare API token: Account > Account Analytics > Read)
  needs variable CF_WEB_ANALYTICS_SITE_TAG (Cloudflare dashboard > Web Analytics > the site > "site tag")
Affiliate: clicks = page loads of /go/<partner>/ redirect pages; earnings typed in pipeline/affiliate.json
  by hand (or by a later connector) until the partner programmes are signed.
Missing credentials never fail the run: that section says what to set up instead.
Prints Markdown to stdout.
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import date, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, load_json, read_article

ACCOUNT = os.environ.get('CLOUDFLARE_ACCOUNT_ID', '0879d305680586a29bb9aee634e404d9')
Q = """query($a:String!,$s:Date!,$e:Date!,$t:String!){viewer{accounts(filter:{accountTag:$a}){
 rumPageloadEventsAdaptiveGroups(limit:5000,filter:{date_geq:$s,date_leq:$e,siteTag:$t}){
  count sum{visits} dimensions{date requestPath countryName refererHost deviceType}}}}}"""


def cf(start, end):
    tok, tag = os.environ.get('CF_ANALYTICS_TOKEN'), os.environ.get('CF_WEB_ANALYTICS_SITE_TAG')
    if not tok or not tag:
        return None, 'Chưa có số liệu truy cập: cần secret `CF_ANALYTICS_TOKEN` và biến `CF_WEB_ANALYTICS_SITE_TAG` (xem docs/DAILY.md).'
    body = json.dumps({'query': Q, 'variables': {'a': ACCOUNT, 's': start, 'e': end, 't': tag}}).encode()
    req = urllib.request.Request('https://api.cloudflare.com/client/v4/graphql', data=body,
                                 headers={'Authorization': f'Bearer {tok}', 'Content-Type': 'application/json'})
    try:
        data = json.load(urllib.request.urlopen(req, timeout=60))
        if data.get('errors'):
            return None, f"Cloudflare trả lỗi: {data['errors'][0].get('message')}"
        return data['data']['viewer']['accounts'][0]['rumPageloadEventsAdaptiveGroups'], None
    except Exception as e:
        return None, f'Không gọi được Cloudflare Analytics: {e}'


def tally(rows):
    views, visits = Counter(), Counter()
    by = {k: Counter() for k in ('requestPath', 'countryName', 'refererHost', 'deviceType', 'date')}
    for r in rows or []:
        d = r['dimensions']
        for k in by:
            by[k][d.get(k) or '(không rõ)'] += r['count']
        views['all'] += r['count']
        visits['all'] += r['sum']['visits']
    return views['all'], visits['all'], by


def pct(a, b):
    return '—' if not b else f'{(a - b) / b * 100:+.0f}%'


def main():
    end = date.fromisoformat(os.environ['REPORT_END']) if os.environ.get('REPORT_END') else date.today() - timedelta(days=1)
    start = end - timedelta(days=6)
    pstart, pend = start - timedelta(days=7), start - timedelta(days=1)
    rows, err = cf(start.isoformat(), end.isoformat())
    prev, _ = cf(pstart.isoformat(), pend.isoformat()) if rows is not None else (None, None)
    L = [f'# Báo cáo tuần Reveal: {start:%d/%m} – {end:%d/%m/%Y}', '']
    L += ['## Truy cập']
    if err:
        L += [f'⚠️ {err}', '']
    else:
        v, vis, by = tally(rows)
        pv, pvis, _ = tally(prev)
        L += [f'- Lượt xem trang: **{v:,}** ({pct(v, pv)} so với tuần trước)', f'- Lượt truy cập: **{vis:,}** ({pct(vis, pvis)})',
              f"- Thiết bị: " + ', '.join(f'{k} {n:,}' for k, n in by['deviceType'].most_common(4)), '',
              '**Bài được đọc nhiều nhất**', '']
        L += [f'{i}. `{p}`: {n:,}' for i, (p, n) in enumerate([(p, n) for p, n in by['requestPath'].most_common(30) if not p.startswith('/go/')][:10], 1)]
        L += ['', '**Quốc gia**: ' + ', '.join(f'{k} {n:,}' for k, n in by['countryName'].most_common(8)),
              '', '**Nguồn giới thiệu**: ' + ', '.join(f'{k} {n:,}' for k, n in by['refererHost'].most_common(8)), '']
        go = Counter({p: n for p, n in by['requestPath'].items() if p.startswith('/go/')})
    L += ['## Affiliate']
    aff = load_json(os.path.join(PIPE, 'affiliate.json'), {})
    if not err:
        L += ['- Lượt bấm sang đối tác (trang /go/): ' + (', '.join(f'`{p}` {n:,}' for p, n in go.most_common(10)) if go else 'chưa có (chưa gắn link affiliate).')]
    wk = [e for e in aff.get('earnings', []) if start.isoformat() <= e.get('date', '') <= end.isoformat()]
    if wk:
        tot = sum(e.get('amount_usd', 0) for e in wk)
        L += [f'- Doanh thu ghi nhận: **{tot:,.2f} USD** từ {len(wk)} giao dịch (' + ', '.join(sorted({e.get('partner', '?') for e in wk})) + ')']
    else:
        L += ['- Doanh thu: chưa có (chưa đăng ký chương trình đối tác nào; nhập tay vào pipeline/affiliate.json khi có).']
    L += ['', '## Nội dung đã đăng']
    pub = []
    for f in sorted(os.listdir(ART)):
        if f.endswith('.md'):
            m, _ = read_article(os.path.join(ART, f))
            if start.isoformat() <= str(m.get('date')) <= end.isoformat():
                pub.append(m)
    cats = Counter(m.get('category') for m in pub)
    L += [f"- **{len(pub)} bài** ({sum(1 for m in pub if m.get('ai'))} bài AI qua tổ biên tập). Theo chuyên mục: " + (', '.join(f'{k} {n}' for k, n in cats.most_common()) or '—')]
    eds = [load_json(os.path.join(PIPE, 'editions', f'{(start + timedelta(days=i)).isoformat()}.json'), None) for i in range(7)]
    eds = [e for e in eds if e]
    tried = sum(len(e['pieces']) for e in eds)
    passed = sum(p['status'] == 'approved' for e in eds for p in e['pieces'])
    L += [f'- Tổ biên tập duyệt {passed}/{tried} bản thảo trong {len(eds)} số báo.', '']
    print('\n'.join(L))


if __name__ == '__main__':
    main()
