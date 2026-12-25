# Cổng đọc 1/3, nút PDF và danh sách email

Một cơ chế duy nhất: khách để lại email ở **cổng đọc** hoặc ở **nút PDF**, máy chủ ghi vào cùng một bảng, trình duyệt nhớ 400 ngày (tự gia hạn mỗi lần dùng). Sau đó mọi bài mở hết và nút PDF chỉ cần một lần bấm.

## Bật lên (làm một lần)
Khi chưa có mật khẩu gửi thư, trang chạy như cũ: không cổng, không nút. Không cần tên miền riêng: chạy được cả trên địa chỉ pages.dev. Thư và link trong thư luôn ghi tên miền chính https://revealacoustic.com (`HOME` trong `server/env.ts`); đổi tên miền thì sửa ở đó và ở `astro.config.mjs`.

1. **Mật khẩu ứng dụng của Gmail.** Bật xác minh 2 bước cho hộp thư gửi, rồi tạo tại https://myaccount.google.com/apppasswords. Lưu vào GitHub > Settings > Secrets and variables > Actions > New repository secret, tên `SMTP_PASSWORD`.
2. **Quyền D1.** Cloudflare > My Profile > API Tokens > token đang dùng > Edit > Add more: `Account`, `D1`, `Edit` > lưu. Mã token không đổi.
3. Chạy lại workflow **Build & deploy**. Nó đăng nhập thử hộp thư, tự tạo cơ sở dữ liệu D1 `reveal-readers`, bảng và liên kết.

Tùy chọn (GitHub Variables): `SMTP_USER` (tài khoản Gmail dùng để đăng nhập gửi thư, mặc định ghi trong `deploy.yml`), `SMTP_HOST` (`smtp.gmail.com`), `SMTP_PORT` (465, TLS ngay từ đầu; cổng 25 bị Cloudflare chặn), `MAIL_FROM` (người gửi, mặc định là `SMTP_USER`), `MAIL_REPLY_TO` (mặc định `editor@revealacoustic.com`), `MAIL_DAILY_CAP` (400), `MAIL_POSTAL` (địa chỉ bưu chính, cần cho thư quảng cáo gửi sang Mỹ).

## Địa chỉ của tạp chí: editor@revealacoustic.com
Đây là địa chỉ duy nhất khách nhìn thấy (trang Privacy, trang Legal, nơi nhận trả lời của thư PDF; người gửi thì xem mục Gửi).

- **Nhận:** Cloudflare > Email Routing chuyển mọi thư gửi tới editor@ về hộp thư Gmail của tạp chí. Đổi nơi nhận: Email Routing > Routing rules.
- **Gửi:** thư đi qua chính Gmail đó. Gmail chỉ giữ tên người gửi editor@ khi địa chỉ này đã được thêm và xác minh tại Gmail > Settings > Accounts and Import > Send mail as (máy chủ `smtp.gmail.com`, cổng 465, SSL, đăng nhập bằng địa chỉ Gmail và một mật khẩu ứng dụng). Xác minh xong mới đặt biến `MAIL_FROM` = `editor@revealacoustic.com` rồi chạy lại **Build & deploy**. Đặt sớm hơn thì Gmail tự đổi người gửi thành địa chỉ mặc định trong Send mail as, có thể là một địa chỉ không liên quan tới tạp chí. Trong lúc chờ, thư đi từ địa chỉ Gmail và thư trả lời vẫn về editor@.
- **SPF** của tên miền phải có cả `include:_spf.mx.cloudflare.net` và `include:_spf.google.com`.
- Muốn bỏ hẳn Gmail khi gửi: Cloudflare Email Sending (cần gói Workers Paid): `SMTP_HOST=smtp.mx.cloudflare.net`, `SMTP_USER=api_token`, `SMTP_PASSWORD` là API token có quyền Email Sending: Edit.

Gmail cá nhân cho khoảng 500 người nhận một ngày và Google có thể chặn đăng nhập từ nơi lạ. Hợp với thư PDF gửi từng người; không dùng để gửi quảng cáo hàng loạt. Đổi sang máy chủ SMTP khác chỉ cần đổi các biến trên, và sửa tên bên gửi thư ở `src/pages/privacy.astro`.

## Lấy danh sách để gửi quảng cáo
Cloudflare > D1 > `reveal-readers` > Console: `SELECT * FROM mailing_list;`

Chỉ gửi quảng cáo cho danh sách này: người đã **tự đồng ý** (ô nhỏ ở cổng đọc, hoặc dòng "Yes, please" trong thư gửi PDF) và **bấm xác nhận từ hộp thư của mình**. Bảng `readers` chứa mọi email, nhưng email chưa đồng ý không được dùng cho quảng cáo (trang Privacy cam kết như vậy). Mỗi thư phải có link hủy: `https://<tên miền>/letters/#<mail_token>`.

## Mã nguồn
| Việc | Tệp |
|---|---|
| Trang in A4 của mỗi bài, engine PDF | `src/pages/print/[slug].astro`, `src/styles/print.css`, `tools/pdf/make.mjs` |
| Cổng đọc, nút PDF, ô email chung | `src/components/Gate.astro`, `PdfCopy.astro`, `MailFields.astro`, `src/scripts/mail.ts` |
| Nhận email, gửi PDF, hủy và xóa | `functions/api/join.ts`, `pdf.ts`, `letters.ts`, `functions/pdf/[file].ts` |
| Quy tắc lưu, giới hạn, mẫu thư | `server/readers.ts`, `server/letter.ts`, `server/smtp.ts`, `server/schema.sql` |
| Chuẩn bị khi deploy, kiểm thử trọn vòng | `tools/mail/setup.mjs`, `tools/mail/test.mjs` |

- Cổng cắt tại `<!-- cut -->`; bài không có dấu cắt thì cắt sau khoảng 1/3 số chữ.
- Toàn văn vẫn nằm trong HTML và khai báo `isAccessibleForFree: false`, nên Google đọc đủ. Đây là cổng lịch sự, không phải khóa: người rành kỹ thuật vẫn xem được.
- Máy chủ lỗi hoặc quá tải thì cổng tự mở, khách không bị kẹt.
- PDF không mở được bằng cách đoán link; link trong thư sống 30 ngày.
- Giới hạn một ngày: 10 lượt mỗi khách, 20 lượt và 10 email mới mỗi mạng.
- Đổi thời hạn lưu ở `server/readers.ts` thì sửa cả `src/pages/privacy.astro`.

Chạy thử trên máy: `REVEAL_MAIL=1 npm run pdf && node tools/mail/test.mjs shots`.
