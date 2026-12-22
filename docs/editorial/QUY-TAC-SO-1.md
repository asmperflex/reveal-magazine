# Quy tắc số 1 (không có ngoại lệ)

Nguyên văn của chủ báo, anh Cheetah, ngày 19/12/2026:

> 1. Một ngày tổng biên tập yêu cầu làm 5 bài viết, kiểm tra kỹ đưa lên. Tôi sẽ kiểm tra hàng ngày. Sẽ chỉ còn lại 2-3 bài đưa lên thôi.
> 2. Mô hình Sonnet lấy dữ liệu từ các diễn đàn khắp thế giới làm tư liệu, thiết bị hi-end nào mọi người đề cập bàn luận nhiều nhất thì tập hợp làm số liệu.
> 3. Mô hình Opus 5.5 làm cây bút kỳ cựu, sẽ viết bài, yêu cầu văn phong chuyên nghiệp, sắc nét, giàu trải nghiệm audiophile. Câu văn mượt mà, cảm xúc sâu sắc và có chiều sâu.
> 4. Một biên tập dùng mô hình Opus 5.5 để chau chuốt bài viết 1-3 lần. Yêu cầu từ hình thức đến nội dung phải xuất sắc.
> 5. Mô hình Opus 5.5 làm tổng biên tập, đưa lên cả 5 nhưng phải loại một bài, chỉ còn 4, nhưng đưa cả 5 cho tôi duyệt.
> 6. Sau khi tôi duyệt, chỉ còn 1-3 bài để đưa lên. Nếu hôm nào tôi không duyệt, tổng biên tập lọc chỉ còn 1 bài xuất sắc nhất đưa lên.
> 7. Bài hàng tháng thì làm 2 bài, TBT lọc lấy 1, đưa cả 2 bài cho tôi xem, tôi sẽ quyết 1 bài. Tôi OK mới đăng.
>
> Bổ sung (cùng ngày, 09:52):
> 8. Bài viết phải công tâm, có đủ ưu và nhược, có tham khảo hiểu biết sâu sắc về thiết bị đó. Không được khen sáo rỗng. Lấy đánh giá người dùng thực tế trên diễn đàn làm kim chỉ nam (không được copy y nguyên vì sẽ thô thiển, được trích dẫn). Cái này AI tổng hợp và là điểm đặc sắc khác biệt của tạp chí mình so với tạp chí khác.

## Cách tòa soạn thực hiện

| Điểm | Thực hiện | Ở đâu |
|---|---|---|
| 1 | 5 bài/ngày (`daily_pieces`), tối đa 3 bài lên site (`max_publish`) | `pipeline/config.json` |
| 2 | Claude Sonnet 5.5 tìm kiếm diễn đàn đa ngôn ngữ, xếp hạng thiết bị theo mức độ được bàn luận; chỉ giữ nguồn có URL đã thực sự mở | `tools/daily/dossier.py` |
| 3 | Claude Opus 5.5, mức suy nghĩ xhigh, giọng "cây bút kỳ cựu": kinh nghiệm thể hiện qua nhận định, không bao giờ giả vờ đã nghe | `tools/daily/write.py` |
| 4 | Biên tập Opus 5.5: 1-3 lượt, chấm hình thức + nội dung, ngưỡng 9/10 | `tools/daily/write.py` (`editor_passes`, `editor_bar`) |
| 4b | **Bàn soát ngôn ngữ độc lập** (Opus, người chưa viết/biên tập bài): soát từng chữ, xóa mọi tên tài khoản diễn đàn (vd "Wdh777") thay bằng mô tả người đọc hiểu được, sửa chính tả, ký tự lạ, tiếng Anh Anh, tên hãng đúng chuẩn. Sau đó **máy kiểm ngôn ngữ** `tools/language_check.py` chạy; bài còn lỗi bị chặn, không lên site. Thêm sau phản hồi của anh Cheetah ngày 19/12 | `tools/daily/write.py` (LANGUAGE, `language_desk`), `tools/language_check.py`, `tools/daily/stage.py` |
| 5 | Tổng biên tập Opus 5.5 xếp hạng 5 bài, hạng 5 = bị loại, ⭐ = bài xuất sắc nhất; cả 5 vào PR chờ duyệt | `tools/daily/eic.py`, `tools/daily/pr_body.py` |
| 6 | Anh tích 1-3 bài; quá 12:00 chưa tích = chỉ đăng bài ⭐; tích "không đăng" = không đăng | `tools/daily/publish.py`, `.github/workflows/publish.yml` |
| 8 | Câu lệnh của cây bút, biên tập và Tổng biên tập đều có mục "Rule no. 1, point 8": đủ ưu và nhược, không khen rỗng, hiểu sâu thiết bị, tổng hợp lời chủ sở hữu bằng lời mình (trích ngắn ≤ 25 từ, tối đa 2 câu/bài, có nguồn); TBT xếp hạng thấp bài thiếu cân bằng | `tools/daily/write.py` (STYLE), `tools/daily/eic.py` |
| 7 | Ngày 1 hằng tháng: 2 bài số đặc biệt, PR riêng, anh chọn đúng 1 mới đăng; không tự đăng | `tools/daily/products.py` (`monthly_specials`), `publish.py` |

Mọi bài vẫn phải qua [TON-CHI.md](TON-CHI.md), [STYLEBOOK.md](STYLEBOOK.md) và máy kiểm duyệt `tools/editorial_gate.py`: ảnh thật của đúng thiết bị, đủ nguồn diễn đàn + báo, cấu trúc Hook / cắt 1/3 / phân tích, không từ cấm, giá là giá tham chiếu, không link bán hàng.
Bài chưa được duyệt nằm ở `src/content/drafts/` và chỉ hiện trên bản xem thử riêng, không bao giờ lên site chính.

## Bổ sung ngày 19/12/2026 (sau góp ý của anh Cheetah về số mẫu đầu tiên)

> 9. "Mỗi người viết bài phải là một cây bút khác nhau." "Phong cách viết cũng phải mỗi hôm một khác mới là con người."
> 10. "Hãng không cho lấy thì lấy từ cửa hàng web, từ đại lý... ảnh đưa lên cũng chau chuốt để cho đẹp."

| Điểm | Thực hiện | Ở đâu |
|---|---|---|
| 9 | **Bộ 8 cây bút** (The Long Read, The Bench, Owners' Dossier, Crossfire, Letter from the Forums, Portrait, The Ledger, The Column), mỗi cây bút một giọng văn, cách mở bài, cấu trúc và kiểu trình bày riêng. Mỗi ngày đội hình xoay vòng theo ngày; trong một ngày không cây bút nào viết hai bài. Byline: tên cây bút, dòng dưới "Written for Reveal · refined at the editors’ desk" (chủ tạp chí đổi ngày 22/12/2026). Bỏ khuôn 4 mục cố định. | `pipeline/pens.json`, `tools/daily/write.py` (`assign_pens`) |
| 9 | **4 kiểu bố cục bài**: noir (ảnh tối toàn khổ, tít trên nền tối), split (tít trái, ảnh phải), classic, essay (một cột đọc). Ảnh xen giữa bài có chú thích, trích dẫn nổi trong bài, khung thông số. | `src/pages/[category]/[slug].astro`, `src/styles/global.css` |
| 10 | **Bàn ảnh**: thiếu ảnh từ hãng thì bắt buộc tìm tiếp ở cửa hàng web, đại lý, tạp chí, diễn đàn (ghi nguồn) trước khi được loại bài vì thiếu ảnh. Ảnh phải đúng thiết bị, được chọn, cắt và chú thích, không thả trơ trọi. | `tools/daily/write.py` (`extra_photos`), bàn ảnh |

## Điều cấm (máy kiểm chặn, Tổng biên tập loại hoặc trả bài)

1. **Cấm lỗi chữ**: không tên tài khoản diễn đàn (vd "Wdh777", "pk_LA") ở bất cứ chỗ nào người đọc thấy; không lỗi chính tả, ký tự lạ, chữ lặp. Mọi bài qua **bàn soát ngôn ngữ độc lập** và máy kiểm `tools/language_check.py`.
2. **Cấm lặp khuôn**: không giống bài cùng ngày hoặc bài 14 ngày gần nhất về tiêu đề mục, cách mở bài, cách kết bài, câu chữ (từ 6% chuỗi 6 từ trùng), cùng cây bút hai bài một ngày, quá 2 bài cùng bố cục. Máy kiểm `tools/sameness_check.py`.
3. **Cấm trùng khung trang trong 30 bài gần nhất** (chủ tạp chí, 22/12/2026): bố cục + cách kết bài chọn theo nội dung, không lặp trong 30 bài đăng liền trước, áp dụng toàn site. Xem mục 4b của `TON-CHI.md`. Máy kiểm `tools/rhythm.py`, chặn trong `tools/editorial_gate.py`.
4. **Cấm loại bài vì "không tìm được ảnh"** khi bàn ảnh chưa thử đủ hãng, cửa hàng, đại lý, tạp chí, diễn đàn.

Ghi nhận: người viết bài Soulution 717 trong bản mẫu đầu đã bị thay. Bài đó nay do cây bút "Owners' Dossier" viết, và việc tìm ảnh giao cho bàn ảnh.
