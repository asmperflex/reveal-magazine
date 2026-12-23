"""Step 1b (rule no. 1, point 2): the RESEARCHER. Claude Sonnet reads owner forums around the world and builds today's dossier:
the high-end devices people are discussing most, with what owners actually report (rooms, pairings, praise, complaints),
and the links it read. The writer may use ONLY these links (plus Reveal's own published sources).

Input: pipeline/inbox/<date>.json (RSS items from collect.py) as leads.
Output: pipeline/dossier/<date>.json  {devices: [...ranked...], themes: [...], urls: [...]}
Without ANTHROPIC_API_KEY the dossier is built from the RSS leads alone (no web research).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import PIPE, ROOT, cfg, load_json, log, save_json, today

FORUMS = """English: What's Best Forum (whatsbestforum.com), Audiogon forum, AudioShark, Audiophile Style, Head-Fi, Audio Asylum,
Pink Fish Media, hifi-wigwam, Steve Hoffman Forums (hardware), StereoNET forums, AVS Forum (2-channel), Audio Science Review.
Other languages (read them, report in English): hifi-forum.de and Analog-Forum (German), Phile-web / Kakaku / Audio Accessory
communities (Japanese), erji.net (Chinese), Head-Fi regional threads, VNAV and Tinhte audio (Vietnamese), forum-hifi.fr (French)."""

SYSTEM = f"""You are Reveal's researcher. Reveal is a journal of high-end and ultra high-end audio that synthesises what ACTUAL OWNERS
report on serious forums, weighed against the professional press. Your job today: find which high-end devices owners around the
world are discussing MOST right now (the last few weeks), and collect the evidence a senior writer needs.

Search widely with the web tools. Forums to cover:
{FORUMS}
Also check the press for each device (Stereophile, The Absolute Sound, Hi-Fi News, SoundStage!, 6moons, Positive Feedback,
The Audio Beat, Part-Time Audiophile, StereoNET) and the maker's own page.

Rules: only gear above the price floors given. Ultra high-end first. Count real owner discussion, not dealer posts or show reports.
Record only what you actually read: never invent a username, a room, a pairing, a price or a quote. Quotes at most 25 words.
Every URL you list must be one you opened or saw in search results.

Answer with ONE JSON object only (no prose around it):
{{"devices": [  // 8-12, ranked by how much owners are discussing them
   {{"product": "full name with brand", "brand": "brand id from the list or empty", "category": "loudspeakers|amplification|digital|analogue|cables|rooms",  // never headphones or earphones
     "tier": "ultra|high", "buzz": "why it is being discussed now, one sentence", "threads_seen": <int>, "regions": ["us","de","jp",...],
     "owner_reports": [{{"forum": "...", "url": "...", "title": "...", "rooms_and_systems": "...", "praise": "...", "complaints": "...", "quote": "<= 25 words or empty"}}],
     "press": [{{"outlet": "...", "url": "...", "finding": "..."}}],
     "maker_url": "..." , "reference_price": "figure, source, year, market, or empty"}}
 ],
 "themes": [  // 2-4 debates owners are having (for essays)
   {{"theme": "...", "why_now": "...", "threads": [{{"forum": "...", "url": "...", "gist": "..."}}]}}
 ]}}"""


def research(leads, floors, brands):
    import anthropic
    c = cfg()
    client = anthropic.Anthropic()
    tools = [{'type': 'web_search_20260318', 'name': 'web_search', 'max_uses': 30},
             {'type': 'web_fetch_20260318', 'name': 'web_fetch', 'max_uses': 30}]
    messages = [{'role': 'user', 'content': f'Date: {today()}\nPrice floors (USD): {json.dumps(floors)}\nBrand ids: {brands}\n'
                                             'Leads from RSS feeds (may be thin; go beyond them):\n' + json.dumps(leads, ensure_ascii=False)[:60000]}]
    urls = set()
    msg = None
    for _ in range(8):  # continue while the server pauses a long research turn
        with client.beta.messages.stream(model=c['collector_model'], max_tokens=64000, betas=['server-side-fallback-2026-07-01'],
                                         fallbacks='default', thinking={'type': 'adaptive'}, output_config={'effort': 'high'},
                                         system=SYSTEM, tools=tools, messages=messages) as s:
            msg = s.get_final_message()
        for b in msg.content:
            content = getattr(b, 'content', None)
            if b.type == 'web_search_tool_result' and isinstance(content, list):
                urls |= {getattr(r, 'url', None) for r in content} - {None}
            elif b.type == 'web_fetch_tool_result' and content is not None and getattr(content, 'url', None):
                urls.add(content.url)
        if msg.stop_reason != 'pause_turn':
            break
        messages.append({'role': 'assistant', 'content': msg.content})
    if msg.stop_reason == 'refusal':
        raise RuntimeError('researcher declined')
    text = ''.join(b.text for b in msg.content if b.type == 'text')
    m = re.search(r'\{.*\}', text, re.S)
    if not m:
        raise RuntimeError('no JSON in the researcher answer')
    d = json.loads(re.sub(r'//[^\n"]*\n', '\n', m.group(0)))
    return d, urls


def from_leads(inbox):
    """No API key: a plain dossier from RSS leads, grouped by device-like brand mentions."""
    devices = {}
    for cat, items in inbox.items():
        for i in items:
            for b in i.get('brands', [])[:1]:
                d = devices.setdefault(b, {'product': b, 'brand': (i.get('brand_ids') or [''])[0], 'category': cat, 'tier': 'high',
                                           'buzz': i['title'], 'threads_seen': 0, 'regions': [], 'owner_reports': [], 'press': []})
                d['threads_seen'] += 1
                (d['owner_reports'] if i['role'] == 'forum' else d['press']).append(
                    {'forum' if i['role'] == 'forum' else 'outlet': i['source'], 'url': i['url'], 'title': i['title'], 'finding': i['excerpt'][:300]})
    ranked = sorted(devices.values(), key=lambda d: -d['threads_seen'])
    return {'devices': ranked[:12], 'themes': []}


def main():
    c = cfg()
    date = today()
    inbox = load_json(os.path.join(PIPE, 'inbox', f'{date}.json'), {}).get('items', {})
    leads = [{k: i[k] for k in ('source', 'role', 'title', 'url', 'date', 'brands')} for v in inbox.values() for i in v]
    brands = sorted(b['id'] for b in json.load(open(os.path.join(ROOT, 'src', 'data', 'brands.json'))))
    urls = {i['url'] for i in leads}
    if os.environ.get('ANTHROPIC_API_KEY'):
        try:
            d, seen = research(leads, c['price_floor_usd'], brands)
            urls |= seen
        except Exception as e:
            log(f'researcher failed ({e}); falling back to RSS leads')
            d = from_leads(inbox)
    else:
        d = from_leads(inbox)
    # keep only URLs the researcher really saw (or RSS gave us)
    for dev in d.get('devices', []):
        dev['owner_reports'] = [r for r in dev.get('owner_reports', []) if r.get('url') in urls]
        dev['press'] = [p for p in dev.get('press', []) if p.get('url') in urls]
    d['urls'] = sorted(urls)
    d['date'] = date
    save_json(os.path.join(PIPE, 'dossier', f'{date}.json'), d)
    log(f"dossier {date}: {len(d.get('devices', []))} devices, {len(d.get('themes', []))} themes, {len(urls)} urls")
    for i, dev in enumerate(d.get('devices', [])[:12], 1):
        log(f"  {i}. {dev['product']} ({dev.get('category')}): {dev.get('threads_seen')} threads, {len(dev['owner_reports'])} owner reports kept")


if __name__ == '__main__':
    main()
