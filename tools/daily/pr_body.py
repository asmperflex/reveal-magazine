"""Builds the daily pull request text (in Vietnamese, for the owner) and decides the gate.
Prints the body to stdout; writes 'approved' or 'needs-human' to $GATE_FILE (default gate.txt, not committed)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import PIPE, STATE, load_json, today

date = today()
ed = load_json(os.path.join(PIPE, 'editions', f'{date}.json'), {'pieces': []})
tr = load_json(os.path.join(STATE, 'last-translation.json'), {})
qa = load_json('qa-shots/report.json', {'problems': ['visual QA did not run']})
build_ok = os.environ.get('BUILD_OK') == '1'
ok = [p for p in ed['pieces'] if p['status'] == 'approved']
L = [f'## Số báo sáng {date}', '',
     f'**{len(ok)}/{len(ed["pieces"])} bài** được tòa soạn (Ban kiểm chứng · Biên tập ngôn ngữ · Tổng biên tập) duyệt. '
     'Tự động đăng lúc **09:00** giờ Việt Nam nếu mọi cổng kiểm tra đều đạt. '
     'Muốn giữ lại: gắn nhãn `hold` hoặc đóng PR này.', '', '| Chuyên mục | Bài | Loại | Số từ | Vòng duyệt | Kết quả |', '|---|---|---|---|---|---|']
for p in ed['pieces']:
    L.append(f"| {p.get('category', '?')} | {p.get('title', '—')} | {p.get('kind', '')} | {p.get('words', '')} | {p.get('rounds', '')} | {p['status']} |")
L += ['', '### Ý kiến tổ biên tập (vòng cuối)']
for p in ed['pieces']:
    last = (p.get('board') or [{}])[-1] or {}
    if 'pm' in last:
        L.append(f"- **{p.get('category', '?')}**: Kiểm chứng ({last['audiophile'].get('quality', '?')}/10): {last['audiophile']['notes']} · Biên tập ngôn ngữ ({last['editor'].get('quality', '?')}/10): {last['editor']['notes']} · Tổng biên tập: {last['pm']['decision']}, {last['pm']['notes']}")
    elif p.get('error'):
        L.append(f"- **{p.get('category', '?')}**: lỗi kỹ thuật: {p['error']}")
    elif last.get('rules'):
        L.append(f"- **{p.get('category', '?')}**: không qua quy tắc tòa soạn: {'; '.join(last['rules'])}")
sp = ed.get('special')
photo_missing = False
if sp:
    L += ['', '### Số đặc biệt của tháng', f"- **{sp.get('product', '?')}**: {sp['status']}" + (f" · [{sp.get('title')}]" if sp.get('title') else '')
          + (' · ⚠️ chưa có ảnh của hãng, cần người thêm ảnh trước khi đăng' if sp.get('photo') == 'missing' else '')]
    photo_missing |= sp.get('photo') == 'missing'
dp = ed.get('device_pages', [])
if dp:
    L += ['', '### Trang giới thiệu thiết bị mới (thiết bị được nhắc trong bài nhưng chưa có trang)']
    for d in dp:
        L.append(f"- {d['product']}: {d['status']}" + (' · ⚠️ chưa có ảnh hãng' if d.get('photo') == 'missing' else '')
                 + (f" ({'; '.join(d.get('rules') or [])})" if d.get('rules') else ''))
nophoto = [p for p in ed['pieces'] if p.get('photo') == 'missing']
if nophoto:
    L += ['', '### ⚠️ Bài chưa có ảnh thật của đúng thiết bị (tôn chỉ: không ảnh, không đăng)']
    L += [f"- {p.get('title')} (`{p.get('slug')}`): cần thêm ảnh trước khi đăng" for p in nophoto]
    photo_missing = True
linked = sorted({n for p in ed['pieces'] for n in p.get('linked', [])})
if linked:
    L += ['', 'Bài trong số này đã gắn link tới trang thiết bị: ' + ', '.join(linked) + '.']
L += ['', '### Bản dịch và kiểm tra hình thức từng ngôn ngữ']
bad_tr = False
for lang, res in tr.items():
    for r in res:
        mark = '✅' if r['status'] == 'ok' else '⚠️'
        bad_tr |= r['status'] != 'ok'
        L.append(f"- {mark} {lang} · {r['slug']}: {r['status']}" + (f" ({'; '.join(r.get('problems', []))})" if r.get('problems') else ''))
L += ['', '### Kiểm thử giao diện (iPhone 390px và desktop 1280px, EN + VI)']
L += [f'- ⚠️ {x}' for x in qa['problems']] or ['- ✅ Không tràn ngang, tiêu đề không quá 4 dòng, ảnh và font tải đủ, không lỗi script.']
gate_ok = os.environ.get('EDITORIAL_OK') == '1'
L += ['', '### Máy kiểm duyệt tôn chỉ (tools/editorial_gate.py)',
      '- ✅ Mọi bài đang đăng và bài mới đều đạt.' if gate_ok else '- ❌ Có bài chưa đạt tôn chỉ (ảnh, độ dài, cấu trúc cắt 1/3, nguồn diễn đàn, từ cấm, bản tiếng Việt). Chi tiết: tệp gate-report.md trong artifact qa-shots.']
L += ['', 'Ảnh chụp màn hình: tab Actions của lần chạy này, mục *qa-shots*.', '',
      f"- Build + kiểm tra link: {'✅' if build_ok else '❌'}"]
gate = 'approved' if ok and build_ok and gate_ok and not bad_tr and not qa['problems'] and not photo_missing else 'needs-human'
L += [f"- Cổng tự động: **{'đạt, sẽ tự đăng 09:00' if gate == 'approved' else 'chưa đạt, cần người xem trước khi đăng'}**"]
open(os.environ.get('GATE_FILE', 'gate.txt'), 'w').write(gate)
print('\n'.join(L))
