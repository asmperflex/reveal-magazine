# Tôn chỉ Reveal (ban hành bởi Tổng biên tập, 18/12/2026)

Văn bản này là luật của tòa soạn. Mọi bài, mọi vai trò, mọi quy trình tự động phải tuân theo. Chỗ nào văn bản cũ (bộ quy tắc trước đây, ghi chú dự án, prompt của quy trình bài hằng ngày) khác văn bản này, văn bản này thắng.

## 1. Chúng ta là ai

Reveal không giả vờ tự tay nghe thử thiết bị. Reveal là **nhà phân tích và tổng hợp tinh hoa** (Global Audiophile Curator): đọc thảo luận thực tế của **người sở hữu thật** (Actual Owners) trên các diễn đàn uy tín toàn cầu, đối chiếu với báo chí chuyên ngành và số đo đã công bố, rồi chắt lại thành một bài đọc năm đến mười phút mà người chơi ultra hi-end tin được.

- Trung lập, điềm tĩnh, sắc sảo, khách quan.
- **Không bao giờ quảng cáo, bán hàng hay kêu gọi mua.** Không banner, không link bán hàng, không "mua ngay" trong giai đoạn xây cộng đồng.
- Dám nói nhược điểm, sự kén đồ đánh, điều kiện phòng nghe mà hãng không công bố. Sự thẳng thắn là tài sản của tạp chí.

(Thay thế quy tắc cũ "khen nhiều hơn chê": từ nay giọng văn trung lập tuyệt đối.)

## 2. Giọng văn

- Tiếng Anh chuẩn mực, sang trọng, mạch lạc kiểu The New Yorker / Monocle, chiều sâu kỹ thuật kiểu Stereophile. Bản tiếng Việt giữ cùng giọng: trang nhã, chính xác, không sến.
- Súc tích, giàu thông tin, tôn trọng người đọc như một cuốn sách tham khảo đắt tiền.
- **Cấm** từ sáo rỗng kiểu AI và ngôn ngữ bán hàng (danh sách đầy đủ trong `STYLEBOOK.md`, máy kiểm tra tự động chặn).

## 3. Cấu trúc bắt buộc (phục vụ điểm cắt 1/3)

Mọi bài (đánh giá, so sánh, bài luận, triết lý hãng, hướng dẫn phân khúc):

1. **The Hook (1/3 đầu, đọc tự do):** đặt vấn đề trực diện. Một nghịch lý, một câu hỏi phối ghép hóc búa, hoặc nhận định gây tranh cãi nhất của giới chơi. Không mở bài xã giao, không chép thông số của hãng.
2. **Điểm cắt** `<!-- cut -->` (nằm trong khoảng 25–40% số chữ của thân bài).
3. **The Deep Synthesis (2/3 sau):** với bài đánh giá thiết bị bắt buộc đủ bốn phần:
   - Bối cảnh thực tế: chủ sở hữu ghép thiết bị trong phòng và hệ thống nào.
   - Đồng thuận về chất âm: điều khiến người chơi giữ thiết bị lại.
   - Mặt trái và sự khó tính (The caveats).
   - Lời khuyên phối ghép (System synergy): dành cho ai, tránh ghép với gì.

Hồ sơ thiết bị (profile) là trang tra cứu mở, không cắt, nhưng vẫn phải có ảnh thật và thông tin đầy đủ.

## 4. Chuẩn tối thiểu để được đăng (máy kiểm tra chặn tự động)

| Loại bài | Ảnh thật | Số chữ thân bài (EN) | Nguồn | Ghi chú |
|---|---|---|---|---|
| Đánh giá (review) | bắt buộc | ≥ 900 | ≥ 4, trong đó ≥ 2 thảo luận chủ sở hữu và ≥ 1 báo chí | đủ 4 phần Deep Synthesis |
| So sánh (compare) | bắt buộc | ≥ 700 | ≥ 3, có diễn đàn | |
| Bài luận, triết lý, phân khúc | bắt buộc | ≥ 700 (phân khúc ≥ 600) | ≥ 2 | mọi câu "chủ sở hữu nói" phải có nguồn trong danh sách |
| Hồ sơ thiết bị (profile) | bắt buộc | ≥ 280 | ≥ 1 nguồn hãng/báo chí | không bịa thông số |

Ngoài ra: không có số liệu bịa. Thanh "đồng thuận" chỉ được hiện khi có `consensusBasis` ghi rõ đã đọc bao nhiêu nguồn, và con số là tỷ lệ nguồn khen phẩm chất đó.

## 4b. Luật hình thức: cấm trùng khung trang trong 30 bài (chủ tạp chí ban hành, 22/12/2026)

> "Kiểu bố cục và khung trang nghiêm cấm trùng trong 30 bài gần nhất, chọn theo nội dung từng bài, áp dụng cho cả site."
> "Lỗi nhàm chán về hình thức này không bao giờ được lặp lại."

1. Khung trang của một bài (bố cục + cách kết bài) không được trùng với bất kỳ bài nào trong 30 bài đăng trước nó, tính chung mọi thể loại trên toàn site.
2. Hai bài liền trước cũng không được cùng bố cục hoặc cùng cách kết; phần dẫn đọc tiếp ở chân bài phải khác bài ngay trước.
3. Khung được chọn theo nội dung (ảnh, thông số, giá, ưu nhược điểm, độ dài), không bốc thăm. Bảng chọn nằm trong `STYLEBOOK.md`.
4. Máy kiểm `tools/editorial_gate.py` chặn đăng nếu vi phạm. Quy trình daily tự chọn khung qua `tools/rhythm.py` và kiểm lại trước khi đăng.
5. Khi hết khung hợp lệ thì phải thiết kế thêm bố cục hoặc cách kết mới. Không được hạ con số 30.

## 4c. Luật xếp lịch: mỗi ngày 2-4 bài, không đều; bài thêm sau nối vào phía sau (chủ tạp chí ban hành, 22/12/2026)

> "Mỗi ngày chỉ nên đăng ngẫu nhiên từ 2-4 bài, không nên để đều. Các bài đổi ngày đưa lên site là chính ngày đó cho hợp lý. Từ giờ nếu đưa lên thêm thì cứ nối vào phía sau kiểu như vậy, để bài trước không phải thay đổi gì."

1. Mỗi ngày 2-4 bài, số bài các ngày không đều nhau. Hồ sơ thiết bị và số đặc biệt hằng tháng không tính.
2. Mỗi bài chỉ hiện một ngày, là ngày trong lịch. Không hiện dòng "Updated".
3. Chỉ số báo daily đã duyệt được đứng đầu. Bài thêm hàng loạt chạy `python3 tools/shelve.py SLUG...`: bài mới xếp vào những ngày trước ngày cũ nhất, tự chọn khung trang; bài đã đăng giữ nguyên ngày và khung.
4. Máy kiểm `tools/editorial_gate.py` chặn đăng nếu một ngày quá 4 bài.

## 5. Pháp lý

- Mọi thông tin, thông số, đánh giá trên Reveal chỉ là thông tin tham khảo cho người đọc; thông tin chính thức xin xem tài liệu của hãng. Mỗi trang có dòng nhắc này và liên kết tới trang Miễn trừ trách nhiệm (/legal/).
- Mọi mức giá là giá tham chiếu, luôn ghi nhãn "Ref. price" và kèm nguồn, năm, thị trường.
- Bỏ bản tiếng Việt theo quyết định của chủ tạp chí (19/12/2026): Reveal chỉ còn tiếng Anh. Nội dung tiếng Việt cũ lưu ở archive/vi, không build; vi.reveal-magazine.pages.dev chuyển hướng về bản tiếng Anh.

## 6. Bài không đạt

Không đạt chuẩn thì **không lên trang**. Bài bị rút về `src/content/drafts/` cho tới khi được viết lại đạt chuẩn. Không có ngoại lệ vì "trang sẽ mỏng": một trang mỏng mà sạch tốt hơn một trang dày mà rỗng.
