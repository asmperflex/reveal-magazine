# Cổng ở phần nguồn, nút PDF và danh sách email

Một cơ chế duy nhất: khách để lại email ở **cổng đọc** hoặc ở **nút PDF**, máy chủ ghi vào cùng một bảng, trình duyệt nhớ 400 ngày (tự gia hạn mỗi lần dùng). Sau đó phần nguồn của mọi bài mở hết và nút PDF chỉ cần một lần bấm.

## Bật lên (làm một lần)
Khi chưa có mật khẩu gửi thư, trang chạy như cũ: không cổng, không nút. Không cần tên miền riêng: chạy được cả trên địa chỉ pages.dev. Thư và link trong thư luôn ghi tên miền chính https://revealacoustic.com (`HOME` trong `server/env.ts`); đổi tên miền thì sửa ở đó và ở `astro.config.mjs`.

1. **Khóa gửi thư của Resend.** Tài khoản tại https://resend.com, tên miền `revealacoustic.com` đã xác minh ở mục Domains (các bản ghi DNS nằm trên Cloudflare). Tạo ở API Keys một khóa chỉ có quyền gửi (Sending access), lưu vào GitHub > Settings > Secrets and variables > Actions > New repository secret, tên `RESEND_API_KEY`.
2. **Quyền D1.** Cloudflare > My Profile > API Tokens > token đang dùng > Edit > Add more: `Account`, `D1`, `Edit` > lưu. Mã token không đổi.
3. Chạy lại workflow **Build & deploy**. Nó đăng nhập thử máy chủ gửi thư, tự tạo cơ sở dữ liệu D1 `reveal-readers`, bảng và liên kết.

Tùy chọn (GitHub Variables): `SMTP_USER` (`resend`), `SMTP_HOST` (`smtp.resend.com`), `SMTP_PORT` (465, TLS ngay từ đầu; cổng 25 bị Cloudflare chặn), `MAIL_FROM` và `MAIL_REPLY_TO` (`editor@revealacoustic.com`), `MAIL_DAILY_CAP` (90), `MAIL_POSTAL` (địa chỉ bưu chính, cần cho thư quảng cáo gửi sang Mỹ).

## Địa chỉ của tạp chí: editor@revealacoustic.com
Đây là địa chỉ duy nhất khách nhìn thấy (trang Privacy, trang Legal, người gửi và nơi nhận trả lời của thư PDF).

- **Nhận:** Cloudflare > Email Routing chuyển mọi thư gửi tới editor@ về hộp thư Gmail của tạp chí. Đổi nơi nhận: Email Routing > Routing rules.
- **Gửi:** Resend, qua SMTP, ký DKIM bằng tên miền của mình. Không đi qua Gmail.
- Không xóa các bản ghi DNS của Cloudflare Email Routing (MX, `cf2024-1._domainkey`) và của Resend (mục Domains của Resend liệt kê).

Gói miễn phí của Resend cho 3.000 thư một tháng, 100 thư một ngày. Đổi sang máy chủ SMTP khác chỉ cần đổi các biến trên và khóa, rồi sửa tên bên gửi thư ở `src/pages/privacy.astro`.

## Mẫu thư PDF: viết như thư tay
Ngày 25/12/2026 gửi thử hai mẫu tới cùng một hộp Gmail: mẫu có băng tên, ảnh bìa, nút và câu mời "offers" vào tab Quảng cáo, mẫu vài dòng chữ vào mục Chính. Vì vậy thư PDF (`pdfLetter`) chỉ có chữ và ba link (PDF, nhận tin, hủy hoặc xóa), không ảnh, không nút, không nhắc ưu đãi, không có tiêu đề `List-Unsubscribe`. Thêm lại những thứ đó dễ đẩy thư về tab Quảng cáo. Thư tin tức và thư xác nhận vẫn phải có `List-Unsubscribe`.

## Lấy danh sách để gửi quảng cáo
Cloudflare > D1 > `reveal-readers` > Console: `SELECT * FROM mailing_list;`

Chỉ gửi quảng cáo cho danh sách này: người đã **tự đồng ý** (ô nhỏ ở cổng đọc, hoặc dòng "Yes, please" trong thư gửi PDF, nội dung đầy đủ hiện ở trang xác nhận) và **bấm xác nhận từ hộp thư của mình**. Bảng `readers` chứa mọi email, nhưng email chưa đồng ý không được dùng cho quảng cáo (trang Privacy cam kết như vậy). Mỗi thư phải có link hủy: `https://<tên miền>/letters/#<mail_token>`.

## Mã nguồn
| Việc | Tệp |
|---|---|
| Trang in A4 của mỗi bài, engine PDF | `src/pages/print/[slug].astro`, `src/styles/print.css`, `tools/pdf/make.mjs` |
| Cổng đọc, nút PDF, ô email chung | `src/components/Gate.astro`, `PdfCopy.astro`, `MailFields.astro`, `src/scripts/mail.ts` |
| Nhận email, gửi PDF, hủy và xóa | `functions/api/join.ts`, `pdf.ts`, `letters.ts`, `functions/pdf/[file].ts` |
| Quy tắc lưu, giới hạn, mẫu thư | `server/readers.ts`, `server/letter.ts`, `server/smtp.ts`, `server/schema.sql` |
| Chuẩn bị khi deploy, kiểm thử trọn vòng | `tools/mail/setup.mjs`, `tools/mail/test.mjs` |

- Từ 26/12/2026 bài viết đọc được trọn vẹn, chỉ danh sách nguồn (Sources) mờ dần: cổng cắt ở 1/3 bài làm độc giả bỏ đi vì chưa tin. Dấu `<!-- cut -->` trong bài chỉ còn là quy tắc viết, trang không dùng nữa.
- Danh sách nguồn vẫn nằm trong HTML; bài khai báo `isAccessibleForFree: true`, riêng phần `.held` là `false`. Đây là cổng lịch sự, không phải khóa: người rành kỹ thuật vẫn xem được.
- Máy chủ lỗi hoặc quá tải thì cổng tự mở, khách không bị kẹt.
- PDF không mở được bằng cách đoán link; link trong thư sống 30 ngày.
- Giới hạn một ngày: 10 lượt mỗi khách, 20 lượt và 10 email mới mỗi mạng.
- Đổi thời hạn lưu ở `server/readers.ts` thì sửa cả `src/pages/privacy.astro`.

Chạy thử trên máy: `REVEAL_MAIL=1 npm run pdf && node tools/mail/test.mjs shots`.
