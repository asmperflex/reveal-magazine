# Quy trình số báo hằng ngày của Reveal

> **Quy tắc số 1 của dự án** (anh Cheetah, 19/12/2026, không có ngoại lệ). Chi tiết: [editorial/QUY-TAC-SO-1.md](editorial/QUY-TAC-SO-1.md).

## Một ngày của tòa soạn (giờ Việt Nam)

| Giờ | Ai | Làm gì |
|---|---|---|
| 04:00 | `daily-edition.yml` | Bắt đầu. |
| | **Claude Sonnet 5.5** (người thu thập, `dossier.py`) | Tìm trên diễn đàn khắp thế giới (Anh, Đức, Nhật, Trung, Pháp, Việt...) xem thiết bị hi-end nào được chủ sở hữu bàn luận nhiều nhất; gom thành hồ sơ: phòng nghe, hệ thống, khen, chê, trích dẫn ngắn có link, bài báo uy tín. |
| | **Claude Opus 5.5, cây bút kỳ cựu** (`write.py`) | Viết **5 bài** từ hồ sơ: thiết bị được bàn nhiều nhất trước, tối đa 1 tiểu luận. Văn phong chuyên nghiệp, sắc nét, giàu trải nghiệm audiophile, trung lập theo tôn chỉ. |
| | **Claude Opus 5.5, biên tập viên** (`write.py`) | Chau chuốt từng bài **1-3 lượt**, chấm hình thức và nội dung; chỉ dừng khi cả hai đạt ≥ 9/10 hoặc hết 3 lượt. Bản sửa nào làm hỏng quy tắc tòa soạn thì bị bỏ. |
| | **Bàn soát ngôn ngữ** (Opus, độc lập) + máy kiểm `tools/language_check.py` | Soát từng chữ: không tên tài khoản diễn đàn, không lỗi chính tả, ký tự lạ. Còn lỗi = bài bị chặn. |
| | `products.py`, `stage.py check` | Trang giới thiệu cho thiết bị được nhắc mà chưa có trang (ảnh thật của đúng máy, thiếu ảnh thì không đăng). Máy kiểm duyệt tôn chỉ chạy trên từng bài. |
| | **Claude Opus 5.5, Tổng biên tập** (`eic.py`) | Xếp hạng cả 5 bài, **loại 1** (hạng 5), chọn **bài xuất sắc nhất** (⭐). Bài không đăng được (thiếu ảnh, trượt tôn chỉ) luôn xếp dưới. |
| ~06:00 | Bot | Dựng **bản xem thử riêng** https://review.reveal-magazine.pages.dev (không index, site chính không đổi) và mở PR "Số báo ngày ... (chờ duyệt)" gửi **cả 5 bài** cho anh. |
| trước 12:00 | **Anh Cheetah** (điện thoại, app GitHub) | Mở PR, bấm link xem từng bài, **tích ô** các bài cho đăng (1-3 bài) rồi tích **Đăng ngay**. Bài lên site trong vài phút. Không muốn đăng gì: tích "Hôm nay không đăng". |
| 12:00 | `publish.yml` | Nếu anh chưa tích bài nào: Tổng biên tập chỉ đăng **1 bài ⭐**. Bài được đăng chuyển từ `src/content/drafts/` sang `src/content/articles/`, gắn tag `edition-NGÀY`, deploy. Bài không được chọn không lên site. |

**Số đặc biệt hằng tháng** (ngày 1): viết **2 bài** về một thiết bị "khủng long" (hàng đợi trong `pipeline/config.json` > `monthly_specials`), Tổng biên tập đề xuất 1, PR riêng "Số đặc biệt tháng ..." gửi cả 2 cho anh. Anh tích **đúng 1 bài** + **Đồng ý đăng** thì mới đăng. Không có phương án tự đăng.

### Duyệt trên điện thoại
1. Cài app GitHub, bật thông báo cho repo `reveal-magazine` (PR mới sẽ báo về máy).
2. Mở PR > bấm `...` > *Edit* phần mô tả (hoặc chạm trực tiếp vào ô vuông trên GitHub web), tích ô, lưu.
3. Tích "Đăng ngay" là bot chạy ngay. Kết quả được bot ghi bình luận dưới PR.

## Bìa trang nhất
- Hạng ultra hay hi-end của bài đi theo hạng của hãng trong `src/data/brands.json`, không theo giá (Cheetah, 2026-12-30). Dòng `tier` trong bài chỉ dùng cho bài không thuộc một hãng nào.
- Bài ultra (loại review) có ảnh tách nền trong trường `cover` thì được lên bìa. Bài vừa đăng lên bìa ngay hôm đó và hôm sau, những ngày khác các bìa thay phiên nhau, mỗi ngày một bài.
- Trang tự đổi bìa lúc 0 giờ Việt Nam ngay trong trình duyệt người đọc (`src/pages/index.astro`), không cần dựng lại, không cần lịch GitHub.
- Trước khi thêm `cover`: xem ảnh trên nền tối, viền phải sạch, máy không chìm vào nền, rộng từ 760 px hoặc cao từ 1000 px. Thử một ngày bất kỳ: `REVEAL_TODAY=2027-01-15 npx astro build`.

## Cài đặt một lần (chủ repo làm)

0. **Bật quy trình** (bước cuối, sau khi làm xong 1-4): thêm variable `REVEAL_DAILY_ENABLED` = `true` ở Settings > Secrets and variables > Actions > Variables.

1. **Đặt `main` làm nhánh mặc định**: Settings > General > Default branch > `main`. Lịch chạy (cron) của GitHub chỉ chạy trên nhánh mặc định.
2. **Cho phép Actions mở PR**: Settings > Actions > General > Workflow permissions: chọn *Read and write permissions* và tick *Allow GitHub Actions to create and approve pull requests*.
3. **Thêm secret** (Settings > Secrets and variables > Actions > New repository secret). Không dán key vào chat:
   - `ANTHROPIC_API_KEY`: key Claude API (console.anthropic.com > API Keys). Bắt buộc: Sonnet thu thập, Opus viết, biên tập, Tổng biên tập.
   - `DEEPSEEK_API_KEY`: chỉ cần khi mở lại bản dịch (hiện chỉ có tiếng Anh).
   - `CF_ANALYTICS_TOKEN` (cho báo cáo tuần): Cloudflare > My Profile > API Tokens > Create token > quyền *Account > Account Analytics > Read*.
4. **Bật Web Analytics** cho site: Cloudflare > Workers & Pages > reveal-magazine > Metrics > Web Analytics > Enable. Sau đó vào Cloudflare > Web Analytics, mở site, copy *site tag* và lưu thành **variable** (không phải secret) `CF_WEB_ANALYTICS_SITE_TAG` ở tab Variables.

Thiếu key nào thì quy trình vẫn chạy phần còn lại và ghi rõ trong PR hoặc báo cáo.

## Chi phí ước tính

Mỗi ngày: 1 lượt Sonnet tìm kiếm web + 5 bài × (viết + 1-3 lượt biên tập) + Tổng biên tập, đều ở mức suy nghĩ cao nhất (xhigh) với Opus 5.5: ước khoảng 5-12 USD/ngày (tùy độ dài và số lượt). Số đặc biệt: thêm 2-4 USD/tháng. GitHub Actions và Cloudflare Pages: trong hạn mức miễn phí.

## Chỉnh mà không cần sửa code

- `pipeline/config.json`: danh sách thiết bị cho số đặc biệt hằng tháng, số trang thiết bị tối đa mỗi ngày, giờ, số từ, model, số vòng duyệt, ngôn ngữ, giá sàn từng chuyên mục, ảnh dùng cho từng hãng/chuyên mục.
- `pipeline/sources.json`: thêm/bớt nguồn RSS (báo: được trích ngắn; diễn đàn: chỉ diễn giải, không lấy ảnh).
- `pipeline/glossary-vi.json`: thuật ngữ tiếng Việt.
- `pipeline/affiliate.json`: đối tác và doanh thu affiliate cho báo cáo tuần.

Site chỉ có tiếng Anh (bản tiếng Việt đã bỏ ngày 19/12/2026, lưu ở `archive/vi`, không build). `translate.py` giữ lại nhưng không chạy.

## Cập nhật 19/12/2026
- Mọi mức giá là giá tham chiếu (nhãn "Ref. price"), ghi nguồn, năm, thị trường; không viết như lời chào bán.
- Tiếng Việt tạm dừng theo quyết định của chủ báo: `pipeline/config.json` để `"languages": []` (lưu `"languages_paused": ["vi"]`). Khi mở lại, đưa "vi" về `languages` và chạy gate với `REVEAL_REQUIRE_VI=1`.
