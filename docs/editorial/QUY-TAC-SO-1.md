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
