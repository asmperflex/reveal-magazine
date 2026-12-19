"""Shared helpers for the daily edition pipeline: config, front matter, LLM calls.

Secrets come only from environment variables (GitHub Actions secrets):
  ANTHROPIC_API_KEY  writer + editorial board (Claude). If absent, DeepSeek does everything.
  DEEPSEEK_API_KEY   translation (and fallback writer).
"""
import json, os, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ART = os.path.join(ROOT, 'src', 'content', 'articles')
VI = os.path.join(ROOT, 'src', 'content', 'vi')
PIPE = os.path.join(ROOT, 'pipeline')
STATE = os.path.join(PIPE, 'state')
VN = timezone(timedelta(hours=7))


def cfg():
    return json.load(open(os.path.join(PIPE, 'config.json')))


def today():
    """Edition date in Vietnam time (REVEAL_DATE overrides, for re-runs)."""
    return os.environ.get('REVEAL_DATE') or datetime.now(VN).strftime('%Y-%m-%d')


def load_json(path, default):
    try:
        return json.load(open(path))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')


# ---------- front matter (one `key: <json>` per line, as the site uses) ----------

def split_md(text):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
    if not m:
        raise ValueError('no front matter')
    return m.group(1), m.group(2)


def parse_fm(fm):
    out = {}
    for line in fm.split('\n'):
        m = re.match(r'([A-Za-z]+):\s?(.*)$', line)
        if not m:
            continue
        k, v = m.groups()
        try:
            out[k] = json.loads(v)
        except json.JSONDecodeError:
            out[k] = v.strip().strip('"')
    return out


def dump_md(meta, body):
    lines = [f'{k}: {json.dumps(v, ensure_ascii=False)}' for k, v in meta.items() if v is not None]
    return '---\n' + '\n'.join(lines) + '\n---\n\n' + body.strip() + '\n'


def read_article(path):
    fm, body = split_md(open(path).read())
    return parse_fm(fm), body


def words(text):
    return len(re.findall(r"[\w’'-]+", re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)))


def slugify(s):
    import unicodedata  # 'Göbel Divin Noblesse' -> 'gobel-divin-noblesse', not 'g-bel-...'
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return s[:70].rstrip('-')


# ---------- LLM calls ----------

def log(*a):
    print(*a, file=sys.stderr, flush=True)


def claude_json(system, prompt, schema, effort='high', model=None, max_tokens=32000):
    """One Claude call that must return JSON matching `schema` (structured outputs)."""
    import anthropic  # installed in the workflow: pip install anthropic
    client = anthropic.Anthropic()
    model = model or cfg()['writer_model']
    with client.beta.messages.stream(
        model=model,
        max_tokens=max_tokens,
        betas=['server-side-fallback-2026-07-01'],
        fallbacks='default',
        thinking={'type': 'adaptive'},
        output_config={'effort': effort, 'format': {'type': 'json_schema', 'schema': schema}},
        system=system,
        messages=[{'role': 'user', 'content': prompt}],
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == 'refusal':
        raise RuntimeError(f'model declined: {getattr(msg, "stop_details", None)}')
    if msg.stop_reason == 'max_tokens':
        raise RuntimeError('output truncated (max_tokens)')
    text = ''.join(b.text for b in msg.content if b.type == 'text')
    return json.loads(text)


def deepseek_json(system, prompt, model=None, temperature=1.0, retries=3):
    """DeepSeek chat call in JSON mode (plain HTTPS, no SDK)."""
    key = os.environ['DEEPSEEK_API_KEY']
    body = json.dumps({
        'model': model or cfg()['translator_model'],
        'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': prompt}],
        'response_format': {'type': 'json_object'},
        'temperature': temperature,
        'max_tokens': 8000,
    }).encode()
    for i in range(retries):
        req = urllib.request.Request('https://api.deepseek.com/chat/completions', data=body, headers={
            'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                data = json.load(r)
            return json.loads(data['choices'][0]['message']['content'])
        except (urllib.error.URLError, json.JSONDecodeError, KeyError) as e:
            log(f'deepseek attempt {i + 1} failed: {e}')
            time.sleep(10 * (i + 1))
    raise RuntimeError('DeepSeek failed after retries')


def llm_json(system, prompt, schema, effort='high', model=None):
    """Writer/board call: Claude when its key exists, otherwise DeepSeek."""
    if os.environ.get('ANTHROPIC_API_KEY'):
        return claude_json(system, prompt, schema, effort=effort, model=model)
    return deepseek_json(system + '\n\nReturn only a JSON object matching this JSON Schema:\n' + json.dumps(schema), prompt, model='deepseek-chat')
