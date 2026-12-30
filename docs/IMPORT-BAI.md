# Đưa bài từ máy Cheetah lên Reveal

Bài nháp nằm ở `C:\Setup\Reveal\step5_ready_to_publish`: mỗi bài một tệp `11.md` và một thư mục ảnh `images\11\`.
Số chạy đến 790, thiếu 47, 79, 197, 239, 375, 641, 701, 743. Bài nào đã đưa lên hoặc bỏ qua được ghi trong `pipeline/imported.json`.

Có hai cách chạy, cùng một quy trình và cùng máy kiểm:

- **Trên PowerShell**: máy tự làm từng bài rồi mở một pull request (PR) cho cả đợt.
- **Trong một phiên Claude bất kỳ**: nói "đưa bài 11 đến 30 theo docs/IMPORT-BAI.md".

Cả hai đều **không tự lên site**. Site chỉ đổi khi PR được merge.

> **23/12/2026, lệnh của Cheetah cho mọi bài từ số 11 trở đi:** đưa **nguyên văn**, không kiểm số liệu, không sửa câu chữ và ảnh, **miễn luật nội dung** của cổng kiểm duyệt (nguồn, từ cấm, độ dài, dấu cắt, số mục). `tools/editorial_gate.py` tự miễn cho bài có số từ 11 trong `pipeline/imported.json`. Vẫn giữ: bài có ảnh, khung trang không lặp trong 30 bài, 2 đến 4 bài một ngày, xếp **đúng thứ tự số** (số nhỏ gần ngày mới hơn).
>
> Bài 11 đến 790 đã lên (560 bỏ qua vì là tai nghe) theo cách này. Script: `convert-nguyen-van.py`, `meta.txt`, `new.txt` trong thư mục dự án `anh-thay-the/`. Mỗi bài mới cần một dòng khung (hãng, nước, giá, câu dẫn, câu trích, hai ưu, hai nhược); thân bài và ảnh giữ nguyên. Thư mục dừng ở 790. Có bài mới từ 791: thêm dòng vào `new.txt`, chạy script, rồi `tools/shelve.py` với các slug theo thứ tự số.
> Phần quy trình có kiểm tra và biên tập ở dưới (PowerShell, `PROMPT.md`) chỉ dùng khi Cheetah yêu cầu kiểm bài.

## Chạy trên PowerShell

### Cài đặt lần đầu

Mở PowerShell, dán từng dòng:

```powershell
winget install Git.Git
winget install OpenJS.NodeJS.LTS
winget install Python.Python.3.12
winget install GitHub.cli
irm https://claude.ai/install.ps1 | iex
```

Đóng PowerShell, mở lại, rồi:

```powershell
python -m pip install numpy pillow onnxruntime pyspellchecker
gh auth login
gh auth setup-git
gh repo clone asmperflex/reveal-magazine C:\Setup\Reveal\reveal-magazine
cd C:\Setup\Reveal\reveal-magazine
git config user.name "Reveal"
git config user.email "asmperflex@users.noreply.github.com"
claude
```

Lệnh cuối mở Claude Code để đăng nhập (cần gói Claude trả phí). Đồng ý tin tưởng thư mục khi được hỏi, đăng nhập xong thì gõ `/exit`.

### Mỗi lần chạy

```powershell
cd C:\Setup\Reveal\reveal-magazine
git checkout main
git pull
powershell -ExecutionPolicy Bypass -File tools\import\import.ps1 -From 11 -To 11 -Local
```

Dòng cuối là **chạy thử một bài, chỉ trên máy**, nên làm trước đợt đầu tiên. Xem ảnh chụp trang trong `.import\shots\`.
Ổn thì chạy lại đúng dòng đó, bỏ `-Local`: bài thử thành một PR, merge nó. Sau đó chạy cả đợt (nhớ `git checkout main` và `git pull` trước):

```powershell
powershell -ExecutionPolicy Bypass -File tools\import\import.ps1 -From 12 -To 31
```

- Mỗi đợt tối đa 30 bài, nên để khoảng 20. Merge đợt trước xong mới chạy đợt sau: hai đợt cùng lúc sẽ tranh nhau ngày đăng, nên máy từ chối.
- Lần đầu máy tải mô hình tách nền ảnh, 179 MB.
- **Dừng**: Ctrl+C. **Chạy tiếp**: gõ lại đúng lệnh cũ. Bài xong rồi được giữ, bài đang dở làm lại từ đầu.
- **Hết hạn mức Claude, mất mạng, mất đăng nhập**: máy tự dừng và nói lý do. Sau đó gõ lại lệnh cũ.
- Đừng để máy tính ngủ khi đang chạy.
- Bài không đạt thì bị bỏ qua, lý do nằm trong PR và `pipeline/imported.json`. Làm lại các bài đó: thêm `-RetrySkipped`. Ba bài liền không đạt thì cả đợt dừng.

### Khi xong

Màn hình in link PR. Trong PR có từng bài: đã sửa gì, điều gì **chưa xác minh được**, bài nào bị bỏ qua. Xem qua, xem ảnh trong `.import\shots\`, rồi bấm Merge (khi dấu kiểm đã xanh). Site cập nhật sau vài phút.

## Quy trình cho một phiên Claude

Làm đúng các bước trong [`tools/import/PROMPT.md`](../tools/import/PROMPT.md). Đó là bản chỉ dẫn duy nhất cho một bài; PowerShell cũng dùng chính nó, nên sửa luật thì sửa ở đó. Chỗ `{...}` tự thay: `{py}` là `python` (Windows) hoặc `python3`, `{draft}` là tệp nháp.

1. Đọc `pipeline/imported.json` để biết bài nào còn lại. Mở nhánh mới từ `main` mới nhất.
2. Lấy bài nháp và ảnh về. Nếu không chạy trên máy Cheetah thì chép giữ nguyên cấu trúc (`11.md`, `images/11/`) và đặt `REVEAL_DRAFTS` là thư mục đó.
3. `pip install numpy pillow onnxruntime pyspellchecker`, đặt `PYTHONUTF8=1` nếu là Windows.
4. Từng bài: theo PROMPT.md đến khi `check.py` báo PASS. Thêm số bài vào `pipeline/imported.json`.
5. Cả đợt: `python3 tools/shelve.py SLUG SLUG ...` (ngày đăng và khung trang, xem dưới).
6. `python3 tools/editorial_gate.py`, `npx astro build`, `python3 tools/linkcheck.py dist`, rồi `node tools/import/shots.mjs mục/slug ...` và **nhìn** các ảnh trong `.import/shots/`, cả máy tính lẫn điện thoại.
7. Mở PR, ghi rõ từng bài đã sửa gì và gì chưa xác minh được. Merge chỉ khi Cheetah đồng ý.

## Luật không được phá

- **Ngày**: bài thêm hàng loạt luôn xếp **sau** bài cũ nhất, ngẫu nhiên 2 đến 4 bài một ngày. Bài đã đăng không đổi ngày, không đổi khung.
- **Khung trang**: bố cục và khối kết không lặp trong 30 bài liền nhau. `shelve.py` tự chia; không tự gõ `layout`, `ending`, `next`, `updated`.
- **Không có dòng "Updated"**; người đọc chỉ thấy một ngày, là `date`, rải 2 đến 4 bài một ngày (Cheetah, 30/12/2026). `updated` do `shelve.py` ghi, là ngày bài lên trang, chỉ dùng cho sitemap.
- **Ảnh không bao giờ là khung chữ nhật trơn**: tên tệp phải bắt đầu bằng `cut-`, `fade-` hoặc `melt-`.
- **Giữ ảnh gốc của Cheetah**. Ảnh là đời máy khác thì chú thích nói rõ.
- Chỉ tiếng Anh, kiểu Anh. Không tên người dùng diễn đàn. Tiêu đề không cùng một khuôn. Giá và người nên mua có ngay ở phần mở.
- **Không đăng tai nghe** (Cheetah, 2026-12-23): bài về tai nghe thì bỏ qua. `editorial_gate.py` chặn mọi bài có `type` là tai nghe.

## Lỗi hay gặp trong bài nháp

Cả 10 bài đầu đều phải xem từng bài; 5 bài gần nhất **bài nào cũng có lỗi**. Vì vậy không có lệnh chuyển thẳng hàng loạt.

| Lỗi | Ví dụ đã gặp | Cách xử lý |
|---|---|---|
| "Không có thông tin" nhưng tìm là ra | giá Loricraft PRC-6, cấu tạo dây Cerious, thông số Pilium Hercules | tự tìm trước khi tin |
| Số thiếu đơn vị, rồi lập luận trên số đó | Pilium "gain 36" | tìm đơn vị, không có thì bỏ lập luận |
| Ảnh là máy anh em hoặc đời khác | Final D8000 Pro: hai trong ba ảnh là bản Limited và DC | phóng to bảng tên, ghi trong chú thích |
| Số liệu của đời sau gán cho đời trước | lưu lượng 18 l/phút của PRC6i | bỏ, hoặc nói rõ là của đời sau |
| Ít nguồn, thiếu diễn đàn hay tạp chí | bài 11 chỉ có hai link, cùng một bài của 6moons | tìm thêm, tối thiểu 4 nguồn |
| Đuôi `#1` ở link nguồn | hầu hết các bài | `start.py` tự bỏ |
| Cụm từ sáo lặp giữa các bài | "leading-edge attack", "micro-dynamic shading" | viết lại |

## Lỗi hay gặp ở ảnh

| Thấy gì | Làm gì |
|---|---|
| Khung hoặc hoa văn in sẵn quanh ảnh | `--crop` vào hẳn bên trong khung rồi mới tách |
| Mặt máy đen hoặc xám bị trong suốt (máy có cảnh báo) | vẽ viền tay bằng `--poly`, hoặc dùng `fade` |
| Còn bóng phản chiếu trên sàn | `--no-below Y` hoặc `--poly` |
| Mô hình không nhận ra vật, hay ảnh chụp trong cửa hàng nhiều đồ | `fade` |
| `melt` làm ảnh chính hiện hình chữ nhật | ảnh chính dùng `cut` hoặc `fade`; `melt` chỉ trong bài |
| Ảnh `fade` trống khi chụp màn hình | ảnh chưa tải: phải cuộn hết trang trước (`shots.mjs` tự làm) |

## Trong thư mục `tools/import/`

| Tệp | Việc |
|---|---|
| `import.ps1` | lệnh PowerShell, gọi `run.py` |
| `run.py` | chạy cả đợt, kiểm lại từng bài, chia ngày, dựng site, mở PR |
| `PROMPT.md` | chỉ dẫn cho một bài |
| `start.py` | tạo khung bài từ bản nháp |
| `photo.py` | xem, tách nền, làm mờ viền ảnh |
| `check.py` | máy kiểm một bài |
| `shots.mjs` | chụp trang trên máy tính và điện thoại |

Khi chạy tự động, Claude chỉ được sửa tệp trong thư mục dự án, tra web, và chạy ba công cụ `start.py`, `photo.py`, `check.py`. Nó không chạm vào thư mục bài gốc, không dùng git, và `run.py` từ chối bài nào sửa ra ngoài phần của mình.
