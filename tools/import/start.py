#!/usr/bin/env python3
"""Turns a draft from Cheetah's PC into a Reveal article skeleton to be edited: the body as it stands, its photos taken
out, and every front-matter field the site needs, with TODO where somebody has to think. check.py refuses a TODO.

Usage: python3 tools/import/start.py NUMBER SLUG      (drafts folder: REVEAL_DRAFTS or the usual one on Cheetah's PC)
"""
import datetime, json, os, re, sys
from common import ART, SECTIONS, draft, write


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', sys.argv[2]):
        sys.exit(__doc__)
    n, slug = sys.argv[1:]
    out = os.path.join(ART, slug + '.md')
    if os.path.exists(out): sys.exit(f'{slug}.md exists already: edit it, or choose another slug if it is another piece')
    front, body, photos = draft(n)
    captions = re.findall(r'!\[([^\]]*)\]\(([^)]*)\)\s*\n+\*(.*?)\*(?=\n|$)', body)
    body = re.sub(r'!\[[^\]]*\]\([^)]*\)(\s*\n+\*[^\n]*\*(?=\n|$))?', '', body)
    pic = {'src': '../../assets/photos/TODO.webp', 'alt': 'TODO', 'fit': 'contain', 'tone': 'studio'}
    sources = [{'label': 'TODO', 'url': re.sub(r'#\d+$', '', u)} for u in front.get('sources') or []]
    seen = set(); sources = [s for s in sources if not (s['url'] in seen or seen.add(s['url']))]
    section = front.get('section')
    fm = dict(title=front.get('title', 'TODO'), seoTitle='TODO', brand='TODO', kind='review', tier='high',
              category=section if section in SECTIONS else 'TODO', product='TODO', dek='TODO', summary='TODO',
              date=datetime.date.today().isoformat(), readMinutes=max(1, round(len(body.split()) / 230)), price='TODO',
              priceUsd=0, type=front.get('category', 'TODO'), typeNote='TODO', specs=[['TODO', 'TODO']], specSource='TODO',
              pros=['TODO', 'TODO'], cons=['TODO', 'TODO'], pull='TODO', sources=sources,
              image={**pic, 'credit': 'TODO'}, thumb=pic, pen='TODO', ask='TODO')
    text = '\n'.join(f'{k}: {json.dumps(v, ensure_ascii=False)}' for k, v in fm.items())
    write(out, f'---\n{text}\n---\n\n{re.sub(chr(10) + "{3,}", chr(10) * 2, body).strip()}\n')
    print(f'{os.path.relpath(out)}: {len(body.split())} words. Draft says: {front.get("brand")} / {front.get("model")}')
    for i, p in enumerate(photos, 1): print(f'photo {i}: {os.path.basename(p)}')
    for alt, f, cap in captions: print(f'caption in the draft, {os.path.basename(f)}: {cap}')


if __name__ == '__main__': main()
