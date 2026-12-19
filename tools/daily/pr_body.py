"""Builds the approval page for Cheetah (Vietnamese, readable on a phone in the GitHub app).

Rule no. 1: all five daily candidates go to Cheetah, ranked by the editor-in-chief (rank 5 = the piece the EIC drops).
Cheetah ticks the boxes of the pieces he approves (max_publish, normally 3) and either ticks "Đăng ngay" or waits for the
deadline; publish.py reads the ticks. Nothing ticked by the deadline = only the EIC's single best piece goes live.

  python3 pr_body.py            daily body  -> stdout
  python3 pr_body.py monthly    monthly special body (2 candidates, Cheetah picks exactly 1, no fallback)
Each choice line carries a hidden marker <!-- pick:slug --> / <!-- ctl:now --> / <!-- ctl:none --> that publish.py parses.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import PIPE, cfg, load_json, today

PREVIEW = os.environ.get('REVEAL_PREVIEW_URL', 'https://review.reveal-magazine.pages.dev').rstrip('/')
KIND = {'review': 'tổng hợp đánh giá', 'essay': 'tiểu luận', 'philosophy': 'triết lý hãng', 'profile': 'giới thiệu thiết bị', 'compare': 'so sánh'}


def link(e):
    return f"{PREVIEW}/{e.get('category', 'x')}/{e['slug']}/"


def blockers(e):
    b = list(e.get('gate') or []) + list(e.get('rules') or [])
    if e.get('photo') not in ('ok', 'own'):
        b.insert(0, 'chưa có ảnh thật của đúng thiết bị')
    return b


def piece_lines(e, best):
    r = e.get('eic', {})
    tags = []
    if e['slug'] == best:
        tags.append('⭐ bài xuất sắc nhất')
    if r.get('dropped'):
        tags.append('✂️ TBT loại')
    if blockers(e):
        tags.append('⛔ chưa đăng được')
    ed = e.get('editor') or {}
    L = [f"- [ ] **{r.get('rank', '?')}. [{e.get('title', e['slug'])}]({link(e)})** · {KIND.get(e.get('kind'), e.get('kind'))} · "
         f"{e.get('category')} · {e.get('words', '?')} từ · TBT {r.get('score', '?')}/10" + (f" · {' · '.join(tags)}" if tags else '')
         + f" <!-- pick:{e['slug']} -->"]
    if r.get('verdict'):
        L.append(f"  > {r['verdict']}")
    if ed:
        L.append(f"  Biên tập {ed.get('passes', '?')} lượt · hình thức {ed.get('form', '?')}/10 · nội dung {ed.get('content', '?')}/10")
    for b in blockers(e):
        L.append(f"  ⛔ {b}")
    return L


def daily():
    c = cfg()
    date = today()
    ed = load_json(os.path.join(PIPE, 'editions', f'{date}.json'), {'pieces': []})
    cands = sorted((e for e in ed['pieces'] if e.get('slug')), key=lambda e: e.get('eic', {}).get('rank', 99))
    best = ed.get('best')
    mx, dl = c.get('max_publish', 3), c.get('deadline', '12:00')
    L = [f'## Số báo ngày {date}: {len(cands)} bài chờ anh duyệt', '',
         f'Xem thử toàn bộ (bản riêng, không công khai): {PREVIEW}/', '',
         '**Cách duyệt:** tích ô trước các bài anh cho đăng (tối đa ' + str(mx) + ' bài), rồi tích ô **Đăng ngay** ở cuối. '
         f'Nếu đến **{dl}** giờ Việt Nam anh chưa tích bài nào, Tổng biên tập chỉ đăng **1 bài xuất sắc nhất** (⭐). '
         'Muốn hôm nay không đăng gì: tích ô cuối cùng.', '']
    if ed.get('eic_summary'):
        L += ['### Nhận định của Tổng biên tập', ed['eic_summary'], '']
    L += ['### Năm bài, xếp theo Tổng biên tập (bài số 5 là bài TBT loại)']
    for e in cands:
        L += piece_lines(e, best) + ['']
    for e in ed['pieces']:
        if e.get('status') == 'error':
            L.append(f"- ⚠️ {e.get('subject')}: lỗi kỹ thuật, không có bài ({e.get('error', '')[:120]})")
    L += ['### Quyết định',
          f'- [ ] Đăng ngay các bài đã tích (tối đa {mx}) <!-- ctl:now -->',
          '- [ ] Hôm nay không đăng bài nào <!-- ctl:none -->', '']
    dp = ed.get('device_pages', [])
    if dp:
        L += ['<details><summary>Trang giới thiệu thiết bị đi kèm (' + str(len(dp)) + ')</summary>', '',
              'Chỉ trang nào được bài đã duyệt nhắc tới mới đăng cùng bài; trang thiếu ảnh thật ở lại bản nháp.', '']
        L += [f"- {d.get('product')}: {'có ảnh' if d.get('status') == 'candidate' else 'thiếu ảnh, không đăng'}" for d in dp]
        L += ['', '</details>', '']
    qa = load_json('qa-shots/report.json', None)
    if qa is not None:
        L += ['Kiểm thử giao diện bản xem thử (iPhone 390px, desktop 1280px): '
              + ('✅ sạch.' if not qa.get('problems') else '⚠️ ' + '; '.join(qa['problems']))]
    L += ['', f'_Quy tắc số 1: Sonnet thu thập dữ liệu diễn đàn, Opus 5.5 viết, Opus 5.5 biên tập 1-3 lượt, Opus 5.5 Tổng biên tập xếp hạng. '
          'Không bài nào lên trang khi chưa được anh duyệt, trừ 1 bài xuất sắc nhất khi quá hạn._']
    return '\n'.join(L)


def monthly():
    date = today()
    mon = load_json(os.path.join(PIPE, 'editions', f'monthly-{date[:7]}.json'), {'pieces': []})
    cands = sorted((e for e in mon['pieces'] if e.get('slug')), key=lambda e: e.get('eic', {}).get('rank', 99))
    L = [f'## Số đặc biệt tháng {date[:7]}: 2 bài, anh chọn 1', '', f'Xem thử: {PREVIEW}/', '',
         '**Cách duyệt:** tích **đúng 1 bài**, rồi tích ô **Đồng ý đăng**. Không có ô nào được tích thì không đăng gì (số đặc biệt không có phương án tự đăng).', '']
    if mon.get('eic_summary'):
        L += ['### Nhận định của Tổng biên tập', mon['eic_summary'], '']
    for e in cands:
        L += piece_lines(e, mon.get('recommended')) + ['']
    L += ['### Quyết định', '- [ ] Đồng ý đăng bài đã tích <!-- ctl:now -->', '- [ ] Tháng này không đăng <!-- ctl:none -->']
    return '\n'.join(L).replace('⭐ bài xuất sắc nhất', '⭐ TBT đề xuất')


if __name__ == '__main__':
    print(monthly() if 'monthly' in sys.argv[1:] else daily())
