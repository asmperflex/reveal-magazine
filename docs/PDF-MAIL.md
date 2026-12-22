# Cổng đọc 1/3, nút PDF và danh sách email

Một cơ chế duy nhất: khách để lại email ở **cổng đọc** hoặc ở **nút PDF**, máy chủ ghi vào cùng một bảng, trình duyệt nhớ 400 ngày (tự gia hạn mỗi lần dùng). Sau đó mọi bài mở hết và nút PDF chỉ cần một lần bấm.

## Bật lên (làm một lần)
Khi chưa đủ hai mục đánh dấu (*), trang chạy như cũ: không cổng, không nút.

1. Tên miền đã mua và trỏ về Cloudflare.
2. Tài khoản [Resend](https://resend.com), xác minh tên miền gửi thư.
3. Cloudflare: thêm quyền **Account > D1 > Edit** cho API token đang dùng.
4. GitHub > Settings > Secrets and variables > Actions:
   - Secret `RESEND_API_KEY` (*)
   - Variable `MAIL_FROM` (*), ví dụ `Reveal <editors@ten-mien.com>`
   - Variable `MAIL_REPLY_TO`: hộp thư nhận trả lời, cũng là địa chỉ liên hệ trên trang Privacy
   - Variable `MAIL_POSTAL`: địa chỉ bưu chính ở chân thư (luật Mỹ, CAN-SPAM, bắt buộc với thư quảng cáo)
   - Variable `MAIL_DAILY_CAP`: số thư tối đa một ngày, mặc định 95 (gói miễn phí của Resend là 100)
5. Chạy lại workflow **Build & deploy**. Nó tự tạo cơ sở dữ liệu D1 `reveal-readers`, bảng, khóa và liên kết.

## Lấy danh sách để gửi quảng cáo
Cloudflare > D1 > `reveal-readers` > Console: `SELECT * FROM mailing_list;`

Chỉ gửi quảng cáo cho danh sách này: người đã **tự đánh dấu ô nhận thư** và **bấm xác nhận từ hộp thư của mình**. Bảng `readers` chứa mọi email, nhưng email chưa đồng ý không được dùng cho quảng cáo (trang Privacy cam kết như vậy). Mỗi thư phải có link hủy: `https://<tên miền>/letters/#<mail_token>`.

## Mã nguồn
| Việc | Tệp |
|---|---|
| Trang in A4 của mỗi bài, engine PDF | `src/pages/print/[slug].astro`, `src/styles/print.css`, `tools/pdf/make.mjs` |
| Cổng đọc, nút PDF, ô email chung | `src/components/Gate.astro`, `PdfCopy.astro`, `MailFields.astro`, `src/scripts/mail.ts` |
| Nhận email, gửi PDF, hủy và xóa | `functions/api/join.ts`, `pdf.ts`, `letters.ts`, `functions/pdf/[file].ts` |
| Quy tắc lưu, giới hạn, mẫu thư | `server/readers.ts`, `server/letter.ts`, `server/schema.sql` |
| Chuẩn bị khi deploy, kiểm thử trọn vòng | `tools/mail/setup.mjs`, `tools/mail/test.mjs` |

- Cổng cắt tại `<!-- cut -->`; bài không có dấu cắt thì cắt sau khoảng 1/3 số chữ.
- Toàn văn vẫn nằm trong HTML và khai báo `isAccessibleForFree: false`, nên Google đọc đủ. Đây là cổng lịch sự, không phải khóa: người rành kỹ thuật vẫn xem được.
- Máy chủ lỗi hoặc quá tải thì cổng tự mở, khách không bị kẹt.
- PDF không mở được bằng cách đoán link; link trong thư sống 30 ngày.
- Giới hạn một ngày: 10 lượt mỗi khách, 20 lượt và 10 email mới mỗi mạng.
- Đổi thời hạn lưu ở `server/readers.ts` thì sửa cả `src/pages/privacy.astro`.

Chạy thử trên máy: `REVEAL_MAIL=1 npm run pdf && node tools/mail/test.mjs shots`.
