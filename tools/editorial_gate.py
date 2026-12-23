#!/usr/bin/env python3
"""Reveal editorial gate: blocks any published piece that breaks docs/editorial/STYLEBOOK.md.
Usage: python3 tools/editorial_gate.py [--report file.md] [--quiet]
Exit 1 if any published piece fails. Drafts in src/content/drafts are not checked."""
import os, re, sys, json, glob
from urllib.parse import urlparse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
EN = os.path.join(ROOT, 'src/content/articles')
VI = os.path.join(ROOT, 'src/content/vi')  # Vietnamese edition retired 2026-12-19 (archive/vi); checked only if it returns

BANNED_EN = ["delve", "testament to", "elevate", "game-changer", "game changer", "symphony of sound", "unparalleled", "tapestry",
             "in the realm of", "embark", "breathtaking", "nestled", "sonic nirvana", "unrivalled", "unrivaled", "second to none",
             "look no further", "whether you're", "whether you’re", "in conclusion", "it's worth noting", "it’s worth noting",
             "at the end of the day", "must-have", "buy now", "don't miss", "don’t miss", "masterpiece", "seamless", "boasts",
             "immersive", "revolutionary", "stunning", "jaw-dropping", "sonic bliss", "audio nirvana", "next level", "truly remarkable",
             "a feast for", "sheer", "nothing short of", "rest assured", "unlock", "harness", "holy grail", "best in the world",
             "the best speaker", "perfect sound"]
BANNED_VI = ["mua ngay", "đừng bỏ lỡ", "không thể bỏ qua", "đỉnh cao của đỉnh cao", "bản giao hưởng âm thanh", "trải nghiệm tuyệt vời",
             "hoàn hảo tuyệt đối", "siêu phẩm", "thần thánh", "đẳng cấp vượt trội", "hãy sở hữu"]
FORUMS = ["whatsbestforum.com", "audiogon.com", "audioshark.org", "audiophilestyle.com", "head-fi.org", "audioasylum.com",
          "pinkfishmedia.net", "hifiwigwam.com", "stevehoffman.tv", "stereonet.com/forums", "forums.stereonet.com", "avsforum.com",
          "audiosciencereview.com", "superbestaudiofriends.org", "computeraudiophile.com", "lencoheaven.net", "vinylengine.com",
          "audiokarma.org", "forum.headphones.com", "reddit.com/r/audiophile", "hifishark", "audiocircle.com", "diyaudio.com", "stereonet.co.uk/forums",
          "community.naimaudio.com", "analog-forum.de", "hifisentralen.no", "theartofsound.net", "aktives-hoeren.de", "hifivision.com",
          "classicspeakerpages.net"]
PRESS = ["stereophile.com", "theabsolutesound.com", "hifinews.com", "soundstage", "positive-feedback.com", "theaudiobeat.com",
         "parttimeaudiophile.com", "6moons.com", "stereonet.com", "audiophilemagazine", "hifi-advice.com", "hifiplus.com",
         "audiostream.com", "enjoythemusic.com", "monoandstereo.com", "dagogo.com", "audioholics.com", "whathifi.com",
         "hifistatement.net", "ultraaudio", "theaudiophileman.com", "twittering-machines.com", "mono-and-stereo", "hifitrends",
         "audiophilia.com", "hifi-knights.com", "headfonia.com", "audiotechnique", "fidelity-online.de", "image-hifi.com",
         "audioreview", "nextlevelhifi", "hifipig.com", "headfonics.com", "highfidelity.pl", "hometheaterhifi.com", "stereotimes.com",
         "the-ear.net", "audio.com.pl", "hifitest.de", "hifi-voice.com", "avmagazine.it", "u-audio.com.tw", "tnt-audio.com",
         "fidelity-magazine.com", "connect.de", "stereo.ru"]
H_EN = ["The rooms and systems", "Where owners agree", "The caveats", "System synergy"]
H_VI = ["Phòng nghe và hệ thống", "Điều chủ sở hữu đồng thuận", "Mặt trái", "Phối ghép"]
MIN = {'review': (900, 4), 'compare': (700, 3), 'essay': (700, 2), 'philosophy': (700, 2), 'segment': (600, 2), 'profile': (280, 1)}
CUT = '<!-- cut -->'
# Vietnamese edition paused by the owner (2026-12-18): a missing VI file is not an error unless REVEAL_REQUIRE_VI=1.
# VI files that exist are still checked.
REQUIRE_VI = os.environ.get('REVEAL_REQUIRE_VI') == '1'

def imported():
    """Pieces from Cheetah's own folder, number 11 onward, go up word for word (owner's order, 2026-12-23): the rules on
    length, sources, wording, the cut and sections do not apply to them. A photo, the page frame and the calendar still do."""
    try: done = json.load(open(os.path.join(ROOT, 'pipeline', 'imported.json'), encoding='utf-8'))['published']
    except (OSError, KeyError): return set()
    return {slug for n, slug in done.items() if int(n) >= 11}

IMPORTED = imported()

def split(t):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', t, re.S)
    return (m.group(1), m.group(2)) if m else ('', t)

def fmval(fm, key):
    m = re.search(rf'^{key}:\s*(.*)$', fm, re.M)
    if not m: return None
    v = m.group(1).strip()
    try: return json.loads(v)
    except Exception: return v.strip('"')

def words(s):
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    return re.findall(r"[^\W\d_][\w’'\-]*", s)

def banned(text, lst):
    low = text.lower()
    return [b for b in lst if re.search(r'(?<![\w])' + re.escape(b), low)]

def check(slug):
    errs = []
    fm, body = split(open(os.path.join(EN, slug + '.md')).read())
    body = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', body)  # image alt text is not reading text
    kind = fmval(fm, 'kind')
    minw, mins = MIN.get(kind, (600, 2))
    has_img = re.search(r'^image:', fm, re.M) or (kind == 'compare' and re.search(r'^thumb:', fm, re.M))
    if not has_img: errs.append('no photo')
    w = len(words(body))
    # Reveal does not cover headphones (owner's rule, 2026-12-23); amplifiers and DACs with a headphone socket are fine.
    if re.search(r'\b(head|ear)phones?$|\bearspeakers?$', str(fmval(fm, 'type') or ''), re.I): errs.append('headphones are not covered')
    if slug in IMPORTED: return kind, w, errs
    if w < minw: errs.append(f'thin: {w} words < {minw}')
    src = fmval(fm, 'sources') or []
    urls = [s.get('url', '') for s in src if isinstance(s, dict)]
    if len(src) < mins: errs.append(f'sources {len(src)} < {mins}')
    nf = sum(any(f in u for f in FORUMS) for u in urls)
    np_ = sum(any(p in u for p in PRESS) and not any(f in u for f in FORUMS) for u in urls)
    if kind == 'review':
        if nf < 2: errs.append(f'owner forum sources {nf} < 2')
        if np_ < 1: errs.append('no press review source')
    if kind == 'compare' and nf < 1: errs.append('no forum source')
    if re.search(r'\bowners?\b[^.]{0,40}\b(say|report|describe|tell)', body, re.I) and nf == 0 and kind != 'profile':
        errs.append('"owners say" without any forum source')
    b = banned(fm + '\n' + body, BANNED_EN)
    if b: errs.append('banned: ' + ', '.join(b))
    if re.search(r'^consensus:', fm, re.M) and not re.search(r'^consensusBasis:', fm, re.M):
        errs.append('consensus bars without consensusBasis')
    if kind != 'profile':
        if CUT not in body: errs.append('no cut marker')
        else:
            pre = len(words(body.split(CUT)[0])); r = pre / max(w, 1)
            if not 0.25 <= r <= 0.40: errs.append(f'cut at {r:.0%} (needs 25–40%)')
    if kind == 'review':
        hs = re.findall(r'^## (.+?)\s*$', body.split(CUT)[-1], re.M)
        # Rule no. 1 (2026-12-19): no fixed template. A review needs at least three sections of its own after the cut,
        # and must weigh both sides: at least two praised points and two caveats (pros/cons).
        if len(hs) < 3: errs.append(f'review needs >= 3 ## sections after the cut, has {len(hs)}')
        if len(fmval(fm, 'pros') or []) < 2 or len(fmval(fm, 'cons') or []) < 2: errs.append('review needs >= 2 pros and >= 2 cons')
    # Vietnamese edition
    vp = os.path.join(VI, slug + '.md')
    if not os.path.exists(vp):
        if REQUIRE_VI: errs.append('VI: missing')
    else:
        vfm, vbody = split(open(vp).read())
        if not vbody.strip(): errs.append('VI: no body')
        else:
            vw = len(words(vbody)); ratio = vw / max(w, 1)
            if not 0.9 <= ratio <= 1.9: errs.append(f'VI: length ratio {ratio:.2f}')
            if (CUT in body) != (CUT in vbody): errs.append('VI: cut marker mismatch')
            if kind == 'review':
                hs = re.findall(r'^## (.+?)\s*$', vbody.split(CUT)[-1], re.M)
                if hs != H_VI: errs.append(f'VI: review sections {hs}')
        vb = banned(vfm + '\n' + vbody, BANNED_VI + ['lorem', 'văn bản mẫu'])
        if vb: errs.append('VI banned: ' + ', '.join(vb))
    return kind, w, errs

def main():
    report = None
    if '--report' in sys.argv: report = sys.argv[sys.argv.index('--report') + 1]
    only = [a for a in sys.argv[1:] if not a.startswith('--') and a != report]
    slugs = only or sorted(f[:-3] for f in os.listdir(EN) if f.endswith('.md'))
    import rhythm  # the law of form: layout + ending never repeat within 30 pieces (owner's rule, 2026-12-22)
    form = rhythm.check()
    import shelve  # the calendar: at most four pieces a day, batches go behind (owner's rule, 2026-12-22)
    crowded = shelve.check()
    bad = 0; lines = ['| Slug | Kind | Words | Result |', '|---|---|---|---|']
    for s in slugs:
        kind, w, errs = check(s)
        errs += [f'form: {x}' for x in form.get(s, [])]
        if s in crowded: errs.append(f'calendar: {crowded[s]}')
        if errs: bad += 1
        lines.append(f'| {s} | {kind} | {w} | {"PASS" if not errs else "FAIL: " + "; ".join(errs)} |')
        if errs and '--quiet' not in sys.argv: print(f'FAIL {s} ({kind}, {w}w): ' + ' | '.join(errs))
    print(f'editorial gate: {len(slugs) - bad}/{len(slugs)} published pieces pass')
    if report: open(report, 'w').write('\n'.join(lines) + '\n')
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
