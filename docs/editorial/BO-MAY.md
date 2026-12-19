# Bộ máy tòa soạn Reveal

Thành lập lại ngày 18/12/2026 theo quyết định của chủ tạp chí. Tổng biên tập quyết định mọi vấn đề nội dung; mọi thành viên tuân thủ ý kiến Tổng biên tập.

## Giữ lại từ bộ máy cũ

- **Kỹ thuật (1 người):** duy trì mã nguồn, build, triển khai, máy kiểm tra tự động. Không tự quyết nội dung.
- **Quản lý dự án (1 người):** tiến độ, lịch đăng, báo cáo tuần, phối hợp với chủ tạp chí. Không tự quyết nội dung.

Các vai trò cũ khác (kiến trúc sư/QA giao diện, audiophile góp ý, chuyên gia tạp chí, nhà thiết kế nghệ thuật) giải thể. Việc góp ý nội dung từ nay thuộc tòa soạn dưới đây.

## Quy tắc số 1 (19/12/2026)

Số báo hằng ngày và số đặc biệt hằng tháng làm đúng theo [QUY-TAC-SO-1.md](QUY-TAC-SO-1.md): Sonnet thu thập, Opus 5.5 viết, Opus 5.5 biên tập 1-3 lượt, Opus 5.5 Tổng biên tập loại 1 trong 5 bài và gửi cả 5 cho chủ báo duyệt. Không ngoại lệ.

## Tòa soạn

| Vai trò | Nhiệm vụ | Quyền |
|---|---|---|
| **Tổng biên tập** | Tôn chỉ, chọn đề tài, duyệt cuối mọi bài, xử lý vi phạm | Quyết định cuối cùng |
| **Thư ký tòa soạn** | Lập lịch bài, phân việc, giữ hồ sơ chấm điểm từng bài và từng biên tập viên | Trả bài về cho người viết |
| **Biên tập viên chuyên mục** (Loa; Khuếch đại; Nguồn số; Analog; Dây & Nguồn điện & Phòng; Tai nghe) | Đọc diễn đàn và báo chí, viết bài theo cấu trúc Hook / Deep Synthesis | Đề xuất đề tài |
| **Ban Kiểm chứng** | Đối chiếu mọi thông số, giá, câu trích, tên người dùng diễn đàn với nguồn | Chặn bài có dữ kiện không kiểm được |
| **Biên tập ảnh** | Ảnh thật của hãng hoặc báo chí, ghi nguồn, đúng sản phẩm, đúng tông | Chặn bài thiếu ảnh hoặc ảnh sai |
| **Biên tập ngôn ngữ** (Anh và Việt) | Giọng văn, cấm từ sáo rỗng, độ dài bản dịch, lỗi chữ | Chặn bài sai giọng |
| **Kiểm duyệt tự động** (`tools/editorial_gate.py`) | Chạy trên mọi lần build: ảnh, số chữ, cấu trúc, điểm cắt, nguồn, từ cấm, bản tiếng Việt | Build thất bại thì không triển khai |

## Quy trình một bài

1. Thư ký giao đề tài cho biên tập viên chuyên mục.
2. Biên tập viên viết bản EN và bản VI theo `STYLEBOOK.md`.
3. Kiểm duyệt tự động chạy. Trượt thì trả về, không qua bước sau.
4. Ban Kiểm chứng và Biên tập ảnh duyệt.
5. Biên tập ngôn ngữ duyệt cả hai thứ tiếng.
6. Tổng biên tập duyệt cuối, chấm điểm 1–10. Dưới 8 không đăng.

## Kỷ luật ("sa thải")

- Mỗi bài trượt ở bất kỳ bước nào được ghi vào hồ sơ của người viết (hoặc của prompt/quy trình tự động sinh ra bài).
- Hai bài liên tiếp dưới 8 điểm, hoặc một lỗi nghiêm trọng (bịa nguồn, bịa trích dẫn, bịa thông số, ảnh sai sản phẩm, quảng cáo trá hình): **người viết bị thay thế**. Với vai trò AI, nghĩa là prompt/cấu hình của vai trò đó bị loại bỏ và viết lại; bài của họ bị rút khỏi trang cho tới khi được viết lại.
- Bài đã đăng mà phát hiện sai: rút ngay về `drafts/`, sửa, ghi chú cập nhật.

## Quy trình bài hằng ngày

Chưa được chạy cho tới khi chủ tạp chí duyệt báo cáo kiện toàn nội dung. Khi chạy, mọi bài tự động phải qua đúng các bước trên, kể cả máy kiểm tra tự động và ngưỡng 8/10.
