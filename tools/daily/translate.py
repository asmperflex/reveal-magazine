"""Step 3 of the daily edition: translate new or changed English articles (DeepSeek), only after the
English text passed the editorial board, then run the per-language FORMAT review.

Incremental: pipeline/state/translations-<lang>.json keeps a hash of the English file each translation
was made from. Only articles whose English changed (or that have no translation) are sent.

Format review (rule: every language must be checked for form before going live):
  - headline, dek and summary length against the English (overlong strings break the layout)
  - same section headings and same links as the English
  - text really is in the target language, no stray English paragraphs, no broken characters
A translation that fails twice is NOT written; the English stays, and the PR is marked for a human.
Usage: python3 translate.py [slug ...]   (no slug = all English articles that need it)
"""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ART, PIPE, ROOT, STATE, cfg, deepseek_json, dump_md, load_json, log, read_article, save_json, split_md, parse_fm
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import editorial_gate as G

FIELDS = ['title', 'seoTitle', 'dek', 'summary', 'pull', 'pros', 'cons', 'scoreLabel', 'scoreNote', 'type', 'typeNote', 'price', 'rivals', 'specs', 'specSource', 'award']
LIMITS = {'title': (1.45, 80), 'seoTitle': (1.5, 75), 'dek': (1.5, 230), 'summary': (1.5, 200)}
LANG = {'vi': ('Vietnamese', re.compile(r'[ăâđêôơưàảãáạằẳẵắặầẩẫấậèẻẽéẹềểễếệìỉĩíịòỏõóọồổỗốộờởỡớợùủũúụừửữứựỳỷỹýỵ]', re.I))}
OUT = {'vi': os.path.join(ROOT, 'src', 'content', 'vi')}


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]


def format_review(lang, en_meta, en_body, tr):
    p = []
    name, marks = LANG[lang]
    for k, (ratio, cap) in LIMITS.items():
        if k in tr and en_meta.get(k):
            if len(tr[k]) > max(cap, 0) or len(tr[k]) > ratio * len(en_meta[k]) + 12:
                p.append(f'{k} too long ({len(tr[k])} chars vs English {len(en_meta[k])}); shorten it, keep the meaning')
    body = tr.get('body', '')
    if len(re.findall(r'^## ', body, re.M)) != len(re.findall(r'^## ', en_body, re.M)):
        p.append('section headings (##) must match the English one-for-one')
    if sorted(re.findall(r'\]\(([^)]+)\)', body)) != sorted(re.findall(r'\]\(([^)]+)\)', en_body)):
        p.append('links must be kept exactly, same URLs, same count')
    if '\ufffd' in body or re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', body):
        p.append('broken or foreign (CJK) characters in the text')
    for para in [x for x in body.split('\n\n') if len(x) > 160 and not x.startswith('#')]:
        if len(marks.findall(para)) < len(para) / 60:
            p.append(f'paragraph left in English: "{para[:60]}…"')
            break
    if ('<!-- cut -->' in en_body) != ('<!-- cut -->' in body):
        p.append('keep the line <!-- cut --> exactly where it is in the English')
    if lang == 'vi':
        heads = dict(zip(G.H_EN, G.H_VI))
        for en_h, vi_h in heads.items():
            if f'## {en_h}' in en_body and f'## {vi_h}' not in body:
                p.append(f'translate the heading "## {en_h}" exactly as "## {vi_h}"')
        b = G.banned(json.dumps(tr, ensure_ascii=False), G.BANNED_VI)
        if b:
            p.append('banned Vietnamese phrases (sales or hype): ' + ', '.join(b))
    if len(body) > 1.6 * len(en_body):
        p.append('translation far longer than the original; tighten')
    for k in ('pros', 'cons'):
        if en_meta.get(k) and len(tr.get(k) or []) != len(en_meta[k]):
            p.append(f'{k} must have the same number of items as the English')
    return p


def translate_one(lang, slug, glossary):
    en_meta, en_body = read_article(os.path.join(ART, slug + '.md'))
    src = {k: en_meta[k] for k in FIELDS if en_meta.get(k)}
    src['body'] = en_body.strip()
    if en_meta.get('image'):
        src['image_alt'] = en_meta['image'].get('alt')
    name = LANG[lang][0]
    system = (f"You are the {name} editor of Reveal, a luxury magazine of high-end audio. Translate the JSON values into {name} "
              f"for wealthy, experienced audiophiles. {glossary.get('tone', '')}\n"
              f"Terms to keep in English: {', '.join(glossary.get('keep', []))}.\n"
              f"Preferred renderings: {json.dumps(glossary.get('use', {}), ensure_ascii=False)}.\n"
              "Never translate brand names, product names, people, publications or forum names. Keep Markdown, headings (##), links and URLs exactly. "
              "Keep headlines as short as the English. Keep the line <!-- cut --> exactly where it is. "
              "Reveal's voice is neutral, calm and precise: never add praise, hype or sales language. "
              + ("Translate these review headings exactly: " + "; ".join(f"'{e}' -> '{v}'" for e, v in zip(G.H_EN, G.H_VI)) + ". " if lang == 'vi' else '')
              + "Return a JSON object with exactly the same keys.")
    notes = ''
    for attempt in range(2):
        tr = deepseek_json(system, (f'Fix these problems from the format review:\n{notes}\n\n' if notes else '') + json.dumps(src, ensure_ascii=False))
        problems = format_review(lang, en_meta, en_body, tr)
        if not problems:
            meta = {k: tr[k] for k in FIELDS if k in tr and k in src}
            for k in ('image', 'thumb'):
                if en_meta.get(k) and tr.get('image_alt'):
                    meta[k] = {**en_meta[k], 'alt': tr['image_alt']}
            return meta, tr['body'], []
        notes = '\n'.join(f'- {x}' for x in problems)
        log(f'[{lang}/{slug}] format review attempt {attempt + 1}: {problems}')
    return None, None, problems


def main():
    c = cfg()
    want = sys.argv[1:]
    report = {}
    for lang in c['languages']:
        glossary = load_json(os.path.join(PIPE, f'glossary-{lang}.json'), {})
        state_path = os.path.join(STATE, f'translations-{lang}.json')
        state = load_json(state_path, {})
        out = OUT[lang]
        todo = []
        for f in sorted(os.listdir(ART)):
            slug = f[:-3]
            if not f.endswith('.md') or (want and slug not in want):
                continue
            meta, _ = read_article(os.path.join(ART, f))
            # Only AI daily pieces are machine-translated.
            if not meta.get('ai'):
                continue
            has_vi = os.path.exists(os.path.join(out, f))
            if has_vi and slug not in state:
                continue  # translated by hand before the pipeline existed: never overwrite
            if not has_vi or state[slug] != sha(os.path.join(ART, f)):
                todo.append(slug)
        res = []
        for slug in todo:
            try:
                meta, body, problems = translate_one(lang, slug, glossary)
            except Exception as e:
                res.append({'slug': slug, 'status': 'error', 'problems': [str(e)]})
                continue
            if meta is None:
                res.append({'slug': slug, 'status': 'needs-human', 'problems': problems})
                continue
            with open(os.path.join(out, slug + '.md'), 'w') as fh:
                fh.write(dump_md(meta, body))
            state[slug] = sha(os.path.join(ART, slug + '.md'))
            res.append({'slug': slug, 'status': 'ok'})
        save_json(state_path, state)
        report[lang] = res
        log(f'{lang}: ' + ', '.join(f"{r['slug']}={r['status']}" for r in res) if res else f'{lang}: nothing to translate')
    save_json(os.path.join(PIPE, 'state', 'last-translation.json'), report)


if __name__ == '__main__':
    main()
