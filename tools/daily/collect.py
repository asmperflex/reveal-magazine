"""Step 1 of the daily edition: gather fresh press and forum items from pipeline/sources.json.

Writes pipeline/inbox/<date>.json: candidate items per category, newest first, each with
source name, role (press/forum), link, date and a short plain-text excerpt.
Only items that mention a high-end brand we follow are kept. Feeds that fail are skipped.
"""
import html, json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
sys.path.insert(0, os.path.dirname(__file__))
from common import PIPE, ROOT, STATE, cfg, load_json, log, save_json, today

UA = 'Mozilla/5.0 (compatible; RevealMagazineBot/1.0; daily digest of high-end audio news)'

# Brands beyond brands.json that still belong in a high-end magazine (matched case-insensitively).
EXTRA = ['Vivid Audio', 'Sonus faber', 'B&W 800', 'Bowers & Wilkins', 'Estelon', 'Marten', 'Børresen', 'Borresen', 'Raidho',
         'Tidal Audio', 'Von Schweikert', 'Verity Audio', 'Lumenwerx', 'Pass Labs', 'Constellation Audio', 'Esoteric', 'Luxman',
         'Mola Mola', 'Ypsilon', 'Lamm', 'VAC ', 'Audionet', 'Burmester', 'Viola Labs', 'Absolare', 'Aesthetix', 'Ayre',
         'T+A', 'Taiko', 'Grimm Audio', 'Weiss', 'Emm Labs', 'EMM Labs', 'Playback Designs', 'Lampizator', 'Aqua Acoustic',
         'Clearaudio', 'Brinkmann', 'Kuzma', 'SAT ', 'AMG Viella', 'Lyra', 'Koetsu', 'Ortofon MC Anna', 'Air Tight', 'Transrotor',
         'Transparent Audio', 'Transparent Cable', 'Kubala-Sosna', 'Kubala Sosna', 'Crystal Cable', 'AudioQuest Dragon', 'Audience',
         'Stillpoints', 'Grand Prix Audio', 'Synergistic Research', 'Vibex', 'Isotek', 'PS Audio P20', 'Taiko Audio',
         'Focal Utopia', 'Stax', 'HiFiMan Susvara', 'Abyss', 'Sennheiser HE 1', 'Meze Elite', 'Audeze CRBN', 'RAAL']

CAT_WORDS = {
    'loudspeakers': r'loudspeaker|speaker|tweeter|woofer|subwoofer|horn|cabinet|crossover',
    'amplification': r'amplifier|preamp|pre-amp|power amp|integrated|monoblock|mono block|phono stage|class a|class d|tube amp|valve',
    'digital': r'\bdac\b|streamer|digital|converter|clock|server|transport|network|roon|tidal|qobuz|mqa|dsd',
    'analogue': r'turntable|tonearm|cartridge|vinyl|phono|analog|analogue|record|reel|tape',
    'cables': r'cable|interconnect|power cord|power conditioner|conditioner|grounding|ground box|isolation|rack|footer',
    'rooms': r'room|acoustic|treatment|diffuser|absorber|listening space|placement|bass trap',
    'headphones': r'headphone|earphone|iem|electrostatic|planar|headamp|head-amp',
}


def text_of(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None and (x.text or '').strip():
            return x.text.strip()
        for c in el:
            if c.tag.split('}')[-1] == n and (c.text or '').strip():
                return c.text.strip()
    return ''


def link_of(el):
    for c in el:
        if c.tag.split('}')[-1] == 'link':
            return (c.get('href') or c.text or '').strip()
    return ''


def when(s):
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace('Z', '+00:00'))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def plain(s, n=700):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s or '', flags=re.S | re.I)
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\s+', ' ', s).strip()[:n]


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/rss+xml, application/atom+xml, text/xml;q=0.9, */*;q=0.5'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    c = cfg()
    brands = load_json(os.path.join(ROOT, 'src', 'data', 'brands.json'), [])
    names = {b['name']: b['id'] for b in brands}
    names.update({'Wilson': 'wilson-audio', 'dCS': 'dcs', 'D\u2019Agostino': 'dan-dagostino', "D'Agostino": 'dan-dagostino', 'MSB': 'msb-technology', 'Göbel': 'gobel', 'Gobel': 'gobel', 'Avantgarde': 'avantgarde', 'Rockport': 'rockport', 'YG Acoustics': 'yg-acoustics', 'Boulder': 'boulder', 'Vitus': 'vitus-audio'})
    for e in EXTRA:
        names.setdefault(e.strip(), None)
    pat = re.compile('|'.join(sorted((re.escape(n) for n in names), key=len, reverse=True)), re.I)
    seen = set(load_json(os.path.join(STATE, 'seen.json'), []))
    now = datetime.now(timezone.utc)
    items, report = [], []
    for f in load_json(os.path.join(PIPE, 'sources.json'), {}).get('feeds', []):
        try:
            root = ET.fromstring(fetch(f['url']))
        except Exception as e:  # one broken feed never stops the edition
            report.append(f"skip {f['name']}: {e}")
            continue
        entries = [x for x in root.iter() if x.tag.split('}')[-1] in ('item', 'entry')]
        kept = 0
        for x in entries[:80]:
            title = plain(text_of(x, 'title'), 200)
            link = link_of(x)
            d = when(text_of(x, 'pubDate', 'published', 'updated', 'date'))
            age = 10 if f['role'] == 'press' else 4
            if not link or link in seen or (d and now - d > timedelta(days=age)):
                continue
            body = plain(text_of(x, 'encoded', 'description', 'summary', 'content'))
            hay = f'{title} {body}'
            hits = sorted({m.group(0) for m in pat.finditer(hay)}, key=str.lower)
            if not hits:
                continue
            cats = [k for k, w in CAT_WORDS.items() if re.search(w, hay, re.I)]
            brand_ids = sorted({names.get(next((n for n in names if n.lower() == h.lower()), h)) for h in hits} - {None})
            items.append({'source': f['name'], 'role': f['role'], 'region': f['region'], 'title': title, 'url': link,
                          'date': d.date().isoformat() if d else None, 'excerpt': body, 'brands': hits, 'brand_ids': brand_ids, 'cats': cats})
            kept += 1
        report.append(f"{f['name']}: {kept} of {len(entries)}")
    items.sort(key=lambda i: (i['date'] or ''), reverse=True)
    by_cat = {}
    for s in c['slots']:
        for cat in {s['category'], s.get('sunday')} - {None}:
            by_cat[cat] = [i for i in items if cat in i['cats']][:14]
    out = {'date': today(), 'feeds': report, 'items': by_cat}
    save_json(os.path.join(PIPE, 'inbox', f'{today()}.json'), out)
    log('\n'.join(report))
    log(f'{len(items)} items kept; ' + ', '.join(f'{k}: {len(v)}' for k, v in by_cat.items()))


if __name__ == '__main__':
    main()
