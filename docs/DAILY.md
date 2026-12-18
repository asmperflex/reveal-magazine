# Quy trình số báo hằng ngày của Reveal

## Một ngày của tòa soạn (giờ Việt Nam)

**Quy trình đang TẮT.** Chỉ chạy tự động khi chủ repo đặt biến `REVEAL_DAILY_ENABLED = true` (Settings > Secrets and variables > Actions > Variables). Chạy tay (Run workflow) luôn được, để thử.

Mọi bài tuân theo tôn chỉ của Tổng biên tập (`docs/editorial/TON-CHI.md`, `STYLEBOOK.md`): Reveal tổng hợp trải nghiệm của chủ sở hữu thật trên diễn đàn, đối chiếu báo chí; trung lập tuyệt đối, không quảng cáo; cấu trúc Hook (1/3, đọc tự do) / `<!-- cut -->` / phần tổng hợp chuyên sâu (bài đánh giá có đủ 4 phần: Phòng nghe và hệ thống, Điều chủ sở hữu đồng thuận, Mặt trái, Phối ghép). Không có ảnh thật của đúng thiết bị thì không đăng. Mọi bài phải qua máy kiểm duyệt `tools/editorial_gate.py`.

| Giờ | Việc | Ai làm | File |
|---|---|---|---|
| 04:15 | Gom tin mới từ báo uy tín và diễn đàn (RSS), chỉ giữ tin có hãng hi-end | GitHub Actions | `tools/daily/collect.py`, nguồn ở `pipeline/sources.json` |
| 04:20 | AI viết 6 bài, mỗi chuyên mục 1 bài (đánh giá 950-1300 từ, bài luận 750-1050 từ) (Chủ nhật: mục Phòng nghe nhường cho Tai nghe) | Claude | `tools/daily/write.py` |
| | Kiểm tra quy tắc tòa soạn và tôn chỉ: độ dài, cấu trúc cắt 1/3, 4 phần bắt buộc, ≥ 2 nguồn diễn đàn + ≥ 1 báo cho bài đánh giá, trích dẫn ≤ 25 từ có nguồn, cấm URL bịa, cấm từ sáo rỗng và ngôn ngữ bán hàng, cấm "we listened" | máy | `tools/daily/rules.py` |
| | **Tòa soạn** duyệt từng bài: Ban kiểm chứng (dữ kiện, nguồn, thuật ngữ), Biên tập ngôn ngữ (giọng trung lập, hook, điểm cắt, cấu trúc), Tổng biên tập (đăng / sửa / loại, chấm điểm; dưới 8/10 không đăng). Sửa tối đa 2 vòng | Claude | trong `write.py` |
| | **Trang giới thiệu thiết bị**: mọi thiết bị bài nhắc tới đều được gắn link tới trang của nó. Thiết bị chưa có trang thì Claude tra web (trang hãng trước, rồi báo uy tín và diễn đàn), viết trang giới thiệu 320-550 từ (Thiết kế, Vị trí trong dòng sản phẩm, Chủ sở hữu nói gì nếu có) có thông số, giá; qua cùng tòa soạn. Không tìm được ảnh thật của đúng thiết bị (ảnh hãng, hoặc ảnh từ báo, triển lãm, diễn đàn có ghi nguồn) thì trang nằm ở `src/content/drafts`, chờ người thêm ảnh. Tối đa 4 trang/ngày | Claude | `tools/daily/products.py`, `tools/daily/links.py` |
| Ngày 1 hằng tháng | **Số đặc biệt**: một thiết bị "khủng long" đỉnh nhất, bài dài 1300-2000 từ cùng cấu trúc Hook / cắt / 4 phần, giọng trung lập, gắn nhãn *Monthly special*. Lấy lần lượt trong danh sách `monthly_specials` (bắt đầu: Living Voice Vox Olympian), bỏ qua thiết bị đã có trang. Thiếu ảnh của hãng thì không tự đăng, chờ người thêm ảnh | Claude | `products.py`, danh sách ở `pipeline/config.json` |
| | Bản EN đã duyệt mới được dịch sang tiếng Việt (DeepSeek), chỉ bài mới hoặc bài đổi | DeepSeek | `tools/daily/translate.py`, thuật ngữ ở `pipeline/glossary-vi.json` |
| | **Review hình thức từng ngôn ngữ**: độ dài tiêu đề so với bản gốc, giữ nguyên đề mục và link, không sót tiếng Anh, không lỗi ký tự | máy | `translate.py` |
| | Build cả 2 bản, kiểm tra link, kiểm thử giao diện iPhone 390px + desktop 1280px cho từng ngôn ngữ (tràn ngang, tiêu đề > 4 dòng, ảnh/font hỏng), chụp màn hình | máy | `tools/daily/visual-check.mjs` |
| | **Máy kiểm duyệt tôn chỉ** chạy trên toàn bộ site (bài cũ và bài mới, EN + VI) | máy | `tools/editorial_gate.py` |
| ~05:00 | Mở pull request "Số báo sáng YYYY-MM-DD" kèm ý kiến tòa soạn. Đạt mọi cổng: nhãn `board-approved`. Chưa đạt: nhãn `needs-human` | máy | `.github/workflows/daily-edition.yml` |
| 09:00 | Merge các PR `board-approved` (không có `hold`), gắn tag `edition-YYYY-MM-DD`, chạy deploy (deploy gắn thêm tag `release-…`) | máy | `.github/workflows/publish.yml` |
| Thứ Hai 08:00 | Báo cáo tuần (truy cập, affiliate, nội dung) đăng thành issue trên GitHub | máy | `.github/workflows/weekly-report.yml` |

Bạn có thể can thiệp bất cứ lúc nào trước 9h: gắn nhãn `hold` hoặc đóng PR để giữ bài lại; sửa thẳng file trong PR; với PR `needs-human`, xem xong thì gắn `board-approved` rồi bấm *Actions > Publish daily edition > Run workflow*.

Mọi bản đã đăng đều còn trong git (tag `edition-…` và `release-…`) và trong Cloudflare Pages (Deployments > Rollback).

## Cài đặt một lần (chủ repo làm)

0. **Bật quy trình** (bước cuối, sau khi làm xong 1-4): thêm variable `REVEAL_DAILY_ENABLED` = `true` ở Settings > Secrets and variables > Actions > Variables.

1. **Đặt `main` làm nhánh mặc định**: Settings > General > Default branch > `main`. Lịch chạy (cron) của GitHub chỉ chạy trên nhánh mặc định.
2. **Cho phép Actions mở PR**: Settings > Actions > General > Workflow permissions: chọn *Read and write permissions* và tick *Allow GitHub Actions to create and approve pull requests*.
3. **Thêm secret** (Settings > Secrets and variables > Actions > New repository secret). Không dán key vào chat:
   - `ANTHROPIC_API_KEY`: key Claude API (console.anthropic.com > API Keys). Dùng để viết bài và chạy tổ biên tập.
   - `DEEPSEEK_API_KEY`: key DeepSeek (platform.deepseek.com > API keys). Dùng để dịch.
   - `CF_ANALYTICS_TOKEN` (cho báo cáo tuần): Cloudflare > My Profile > API Tokens > Create token > quyền *Account > Account Analytics > Read*.
4. **Bật Web Analytics** cho site: Cloudflare > Workers & Pages > reveal-magazine > Metrics > Web Analytics > Enable. Sau đó vào Cloudflare > Web Analytics, mở site, copy *site tag* và lưu thành **variable** (không phải secret) `CF_WEB_ANALYTICS_SITE_TAG` ở tab Variables.

Thiếu key nào thì quy trình vẫn chạy phần còn lại và ghi rõ trong PR hoặc báo cáo.

## Chi phí ước tính

Mỗi ngày 6 bài × (1-3 lần viết + 1-3 lần duyệt) với Claude Opus 5.5: khoảng 1-3 USD/ngày. DeepSeek dịch: vài cent/ngày. GitHub Actions và Cloudflare Pages: trong hạn mức miễn phí.

## Chỉnh mà không cần sửa code

- `pipeline/config.json`: danh sách thiết bị cho số đặc biệt hằng tháng, số trang thiết bị tối đa mỗi ngày, giờ, số từ, model, số vòng duyệt, ngôn ngữ, giá sàn từng chuyên mục, ảnh dùng cho từng hãng/chuyên mục.
- `pipeline/sources.json`: thêm/bớt nguồn RSS (báo: được trích ngắn; diễn đàn: chỉ diễn giải, không lấy ảnh).
- `pipeline/glossary-vi.json`: thuật ngữ tiếng Việt.
- `pipeline/affiliate.json`: đối tác và doanh thu affiliate cho báo cáo tuần.

Thêm ngôn ngữ mới: thêm mã vào `languages`, thêm thư mục nội dung và bảng thuật ngữ, và bổ sung tên ngôn ngữ trong `translate.py` (LANG, OUT). Mỗi ngôn ngữ đi qua cùng bước review hình thức trước khi lên site.

## Cập nhật 19/12/2026
- Mọi mức giá là giá tham chiếu (nhãn "Ref. price"), ghi nguồn, năm, thị trường; không viết như lời chào bán.
- Tiếng Việt tạm dừng theo quyết định của chủ báo: `pipeline/config.json` để `"languages": []` (lưu `"languages_paused": ["vi"]`). Khi mở lại, đưa "vi" về `languages` và chạy gate với `REVEAL_REQUIRE_VI=1`.
