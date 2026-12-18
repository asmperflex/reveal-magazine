// Interface strings. English is the key; each edition is a separate build (REVEAL_LANG=vi).
export const LANG = (process.env.REVEAL_LANG === 'vi' ? 'vi' : 'en') as 'en' | 'vi';
export const LOCALE = LANG === 'vi' ? 'vi-VN' : 'en-GB';
export const VI: Record<string, string> = {
  'Hi-End & Ultra Hi-End Review Magazine': 'Tạp chí đánh giá Hi-End & Ultra Hi-End',
  // categories
  'Loudspeakers': 'Loa', 'Amplification': 'Ampli', 'Digital': 'Âm thanh số', 'Analogue': 'Analog', 'Cables': 'Dây dẫn', 'Rooms & power': 'Phòng nghe & nguồn điện', 'Headphones': 'Tai nghe',
  'The last link in the chain, and the first thing you see. Floorstanders and stand-mounts that turn a room into a concert hall.': 'Mắt xích cuối cùng của hệ thống, và là thứ bạn nhìn thấy đầu tiên. Loa cây và loa bookshelf biến căn phòng thành phòng hòa nhạc.',
  'Power with poise. Preamplifiers, power amplifiers and integrateds that grip a loudspeaker and never let go.': 'Sức mạnh đi cùng phong thái. Preamp, ampli công suất và ampli tích hợp ghì chặt cặp loa và không bao giờ buông.',
  'Converters, streamers and clocks for listeners who want their files to breathe like tape.': 'Bộ giải mã, đầu stream và đồng hồ cho người nghe muốn file nhạc thở như băng từ.',
  'Turntables, tonearms, cartridges and phono stages: the slow, tactile ritual of the groove.': 'Mâm đĩa, cần, kim và phono: nghi thức chậm rãi, chạm được của rãnh đĩa.',
  'Interconnects, speaker cables and power cords: the most debated metres in high-end audio, weighed honestly.': 'Dây tín hiệu, dây loa và dây nguồn: những mét dây gây tranh cãi nhất làng hi-end, được cân nhắc trung thực.',
  'Acoustics, power and support: the invisible components every great system stands upon.': 'Âm học, nguồn điện và kệ máy: những thiết bị vô hình mà mọi hệ thống tuyệt vời đứng trên đó.',
  'A private listening room. Occasional notes on flagship headphones for the hours when the main system must rest.': 'Một phòng nghe riêng. Đôi dòng về tai nghe flagship cho những giờ hệ thống chính phải nghỉ.',
  // kinds
  'Review': 'Đánh giá', 'Head to head': 'Đối đầu', 'Essay': 'Bài luận', 'Philosophy': 'Triết lý', 'Across the tiers': 'Qua các phân khúc',
  // header & footer
  'Daily edition': 'Số báo hằng ngày', 'pieces': 'bài', 'every morning': 'mỗi sáng', 'Six new pieces every morning': 'Sáu bài mới mỗi sáng', 'How we listen': 'Cách chúng tôi nghe', 'Daily': 'Hằng ngày', 'Subscribe': 'Đăng ký', 'Compare': 'So sánh', 'Brands': 'Thương hiệu', 'Search': 'Tìm kiếm', 'Sections': 'Chuyên mục', 'Reveal, home': 'Reveal, trang chủ', 'Language': 'Ngôn ngữ',
  'More editions are being translated and will appear here.': 'Các ấn bản khác đang được dịch và sẽ xuất hiện tại đây.',
  'An impartial journal of high-end audio. We distil published reviews and the long experience of owners into one honest verdict.': 'Tạp chí khách quan về âm thanh hi-end. Chúng tôi chắt lọc các bài đánh giá đã công bố và trải nghiệm lâu năm của chủ nhân thành một kết luận trung thực.',
  'Follow Reveal': 'Theo dõi Reveal', 'coming soon': 'sắp ra mắt', 'RSS feed': 'Nguồn tin RSS', 'The journal': 'Tạp chí', 'The daily archive': 'Lưu trữ hằng ngày', 'Compare components': 'So sánh thiết bị', 'Brands & philosophies': 'Thương hiệu & triết lý', 'Sitemap': 'Sơ đồ trang',
  'Some links earn us a small commission from retailers. It never shapes a verdict. Product names, photographs and trademarks belong to their owners and are credited where shown.': 'Một số liên kết mang lại cho chúng tôi khoản hoa hồng nhỏ từ nhà bán lẻ. Điều đó không bao giờ chi phối kết luận. Tên sản phẩm, hình ảnh và nhãn hiệu thuộc về chủ sở hữu và được ghi nguồn khi hiển thị.',
  'Share': 'Chia sẻ', 'Share this piece': 'Chia sẻ bài này', 'Copy link': 'Sao chép link', 'Copied': 'Đã sao chép', 'Photo': 'Ảnh',
  // home
  'Cover story': 'Bài trang bìa', 'Ultra high-end': 'Ultra hi-end', 'High-end': 'Hi-end', 'The Reveal panel': 'Ban biên tập Reveal', 'min read': 'phút đọc', 'Read the review': 'Đọc bài đánh giá', 'LATEST': 'MỚI NHẤT',
  'Today’s edition': 'Số hôm nay', 'The summit, this morning': 'Đỉnh cao, sáng nay',
  'Only the rarest components reach the front page: statement loudspeakers, amplifiers and sources from the houses at the very top of the art.': 'Chỉ những thiết bị hiếm nhất mới lên trang nhất: loa, ampli và nguồn phát tuyên ngôn từ những nhà đứng ở đỉnh cao của nghề.',
  'The brief': 'Điểm tin', 'Sample copy for layout review. Consensus scores are placeholders.': 'Nội dung mẫu để duyệt bố cục. Điểm đồng thuận là số tạm.',
  'Open the comparison': 'Mở bài so sánh', 'Compare side by side': 'So sánh cạnh nhau',
  'The theme of': 'Chủ đề tháng', 'Read the essay': 'Đọc bài luận', 'Each month, Reveal follows a family of houses and the beliefs that shape their sound.': 'Mỗi tháng, Reveal theo chân một nhóm nhà sản xuất và những niềm tin định hình âm thanh của họ.',
  'Compare with ease': 'So sánh thật dễ', 'Form, engineering and price side by side: from the finest hi-end to the summit, and what each step truly buys.': 'Hình thức, kỹ thuật và giá đặt cạnh nhau: từ hi-end hảo hạng đến đỉnh cao, và mỗi bậc thật sự mua được gì.', 'Open the comparator': 'Mở công cụ so sánh',
  'Editors’ choice': 'Lựa chọn của Biên tập', 'Editors’ Choice': 'Lựa chọn của Biên tập', 'The components we would live with': 'Những thiết bị chúng tôi muốn sống cùng', 'The ultra high-end pieces with the highest consensus of owners and reviewers, ranked.': 'Các thiết bị ultra hi-end có mức đồng thuận cao nhất giữa chủ nhân và giới phê bình, xếp hạng.', 'Previous': 'Trước', 'Next': 'Sau',
  'The sections': 'Các chuyên mục', 'Explore every section': 'Khám phá mọi chuyên mục', 'High-end and ultra high-end, side by side, in each section of the magazine.': 'Hi-end và ultra hi-end, cạnh nhau, trong từng chuyên mục của tạp chí.', 'Section': 'Chuyên mục',
  'One verdict, many ears': 'Một kết luận, nhiều đôi tai', 'No single reviewer hears everything. We gather the published press and the long, patient experience of owners, then distil it into one honest page.': 'Không người đánh giá nào nghe được mọi thứ. Chúng tôi gom báo chí đã công bố và trải nghiệm lâu dài, kiên nhẫn của chủ nhân, rồi chắt lọc thành một trang trung thực.',
  'We gather': 'Chúng tôi thu thập', 'Respected journals for measurements and context; owner forums across continents for life with the component, months after the honeymoon.': 'Các tạp chí uy tín cho số đo và bối cảnh; diễn đàn chủ nhân khắp các châu lục cho cuộc sống cùng thiết bị, nhiều tháng sau tuần trăng mật.',
  'We weigh': 'Chúng tôi cân nhắc', 'Every opinion is read, sorted and weighed. Where listeners agree we say so plainly; where they part ways we show you why.': 'Mọi ý kiến đều được đọc, phân loại và cân nhắc. Nơi người nghe đồng ý, chúng tôi nói thẳng; nơi họ chia đôi, chúng tôi cho bạn thấy vì sao.',
  'We edit': 'Chúng tôi biên tập', 'A panel led by veteran audiophiles approves each piece. Quotes stay short and sources are always linked.': 'Một ban biên tập do các audiophile lâu năm dẫn dắt duyệt từng bài. Trích dẫn luôn ngắn và nguồn luôn được dẫn link.',
  'The threshold': 'Ngưỡng cửa', 'We only cover components at or above these prices.': 'Chúng tôi chỉ viết về thiết bị từ mức giá này trở lên.',
  'The morning listen': 'Bài nghe buổi sáng', 'One beautiful email, each morning': 'Một email đẹp, mỗi sáng', 'The day’s pieces, before your first coffee. No noise, ever.': 'Các bài trong ngày, trước ly cà phê đầu tiên. Không bao giờ ồn ào.', 'Email address': 'Địa chỉ email',
  'Thank you. Your first morning listen arrives tomorrow. (Preview: the mailing service is not connected yet.)': 'Cảm ơn bạn. Bài nghe buổi sáng đầu tiên sẽ đến vào ngày mai. (Bản xem trước: dịch vụ email chưa được kết nối.)', 'Please enter a valid email address.': 'Vui lòng nhập địa chỉ email hợp lệ.',
  // article
  'Home': 'Trang chủ', 'Published': 'Đăng ngày', 'Updated': 'Cập nhật', 'Written by Reveal AI · edited by the panel': 'Viết bởi Reveal AI · biên tập bởi ban biên tập',
  'Consensus': 'Đồng thuận', 'Price': 'Giá', 'Category': 'Loại', 'Sources weighed': 'Nguồn đã cân nhắc', 'press and owner communities': 'báo chí và cộng đồng chủ nhân',
  'In this article': 'Trong bài này', 'The tiers': 'Các phân khúc', 'The houses': 'Các nhà sản xuất', 'Praise and caveats': 'Lời khen và lưu ý', 'Sources': 'Nguồn',
  'The Reveal verdict': 'Kết luận của Reveal', 'Praised for': 'Được khen vì', 'Worth knowing': 'Nên biết',
  'This piece was written by Reveal’s AI from the reviews published on this site, then read and approved by the editorial board before publication.': 'Bài này do AI của Reveal viết từ các bài đánh giá đã đăng trên trang, sau đó được ban biên tập đọc và duyệt trước khi đăng.',
  'This text is sample copy written for layout review; the final version is synthesised from the listed sources and approved by the editors.': 'Đây là văn bản mẫu để duyệt bố cục; bản cuối được tổng hợp từ các nguồn đã liệt kê và được ban biên tập duyệt.',
  'At a glance': 'Tóm lược', 'The consensus': 'Mức đồng thuận', 'Share of sources praising each quality.': 'Tỷ lệ nguồn khen từng phẩm chất.', 'Sample values.': 'Số liệu mẫu.', 'Everything on': 'Mọi bài về', 'Within its class': 'Trong cùng hạng',
  'The tiers at a glance': 'Các phân khúc trong nháy mắt', 'Examples.': 'Ví dụ.', 'What the money buys.': 'Tiền mua được gì.', 'Price bands are indicative retail prices in US dollars and vary by market.': 'Khung giá là giá bán lẻ tham khảo bằng đô la Mỹ và thay đổi theo thị trường.', 'The houses in this piece': 'Các nhà sản xuất trong bài',
  'More from': 'Thêm từ', 'Keep listening': 'Nghe tiếp', 'All of': 'Tất cả', 'Character': 'Tính cách', 'How listeners describe them': 'Người nghe mô tả chúng ra sao', 'Share of sources that praise each quality.': 'Tỷ lệ nguồn khen từng phẩm chất.', 'Sample values for layout review.': 'Số liệu mẫu để duyệt bố cục.',
  'Specifications': 'Thông số', 'The numbers, side by side': 'Các con số, đặt cạnh nhau', 'Specification': 'Thông số', 'Our counsel': 'Lời khuyên', 'Which one is yours?': 'Chiếc nào dành cho bạn?', 'EDITORS’ CHOICE': 'LỰA CHỌN CỦA BIÊN TẬP',
  // listing
  'Occasional notes': 'Đôi dòng', 'Filter by kind': 'Lọc theo loại bài', 'Everything': 'Tất cả', 'Reviews': 'Đánh giá', 'Essays': 'Bài luận', 'Order by': 'Sắp xếp', 'Newest first': 'Mới nhất', 'Highest consensus': 'Đồng thuận cao nhất', 'Price, highest first': 'Giá cao nhất',
  'piece': 'bài', 'in': 'trong', 'Nothing here yet': 'Chưa có bài nào', 'New pieces for this section arrive each morning.': 'Bài mới cho chuyên mục này đến mỗi sáng.', 'Sample listing for layout review. Consensus scores are placeholders; prices are published list prices.': 'Danh sách mẫu để duyệt bố cục. Điểm đồng thuận là số tạm; giá là giá niêm yết đã công bố.',
  // brands
  'The makers': 'Các nhà sản xuất', 'Few names, many masterpieces. Every house we cover, the belief that shapes its sound, and everything we have written about it.': 'Ít tên tuổi, nhiều kiệt tác. Mọi nhà chúng tôi viết về, niềm tin định hình âm thanh của họ, và mọi bài chúng tôi đã viết.',
  'The summit': 'Đỉnh cao', 'Ultra high-end houses': 'Các nhà ultra hi-end', 'The foothills': 'Chân núi', 'High-end houses': 'Các nhà hi-end', 'since': 'từ', 'Founded': 'Thành lập', 'Coverage begins soon': 'Sắp có bài',
  'The house of': 'Nhà sản xuất', 'The philosophy': 'Triết lý', 'Read more:': 'Đọc thêm:', 'All': 'Tất cả', 'Our first': 'Những bài đầu tiên về', 'pieces are being prepared by the editors.': 'đang được ban biên tập chuẩn bị.', 'All brands': 'Mọi thương hiệu',
  // compare
  'The comparator': 'Công cụ so sánh', 'Compare, side by side': 'So sánh cạnh nhau', 'Choose up to three components and see them together: the form, the engineering, the consensus and the price.': 'Chọn tối đa ba thiết bị và xem chúng cùng lúc: hình thức, kỹ thuật, mức đồng thuận và giá.',
  'Price on application': 'Giá theo yêu cầu', 'Component': 'Thiết bị', 'None': 'Không chọn', 'Tier': 'Phân khúc', 'Type': 'Kiểu', 'Review ': 'Đánh giá',
  'Specifications are as published by the manufacturers; prices are indicative and vary by market. Consensus scores are sample values for layout review.': 'Thông số theo công bố của nhà sản xuất; giá mang tính tham khảo và thay đổi theo thị trường. Điểm đồng thuận là số liệu mẫu để duyệt bố cục.',
  'Our comparisons': 'Các bài so sánh', 'Head to head and across the tiers': 'Đối đầu và qua các phân khúc', 'Written comparisons between rivals in one class, and guides that follow the money from hi-end to the summit.': 'So sánh giữa các đối thủ cùng hạng, và hướng dẫn lần theo đồng tiền từ hi-end lên đỉnh cao.',
  // daily
  'Every morning': 'Mỗi sáng', 'Each morning brings new pieces. Here is every edition, so that nothing you meant to read is ever lost.': 'Mỗi sáng có bài mới. Đây là mọi số báo, để không bài nào bạn định đọc bị lạc mất.', 'Follow by RSS': 'Theo dõi qua RSS',
  // search & 404
  'Search the journal': 'Tìm trong tạp chí', 'What would you like to hear about?': 'Bạn muốn nghe về điều gì?', 'A brand, a model, a feeling…': 'Một thương hiệu, một mẫu máy, một cảm giác…', 'Try': 'Thử', 'Loading the journal…': 'Đang tải tạp chí…', 'Latest pieces': 'Bài mới nhất', 'result': 'kết quả', 'results': 'kết quả', 'for': 'cho', 'No match for': 'Không tìm thấy', 'Try a brand, a component or a quality, such as “tube” or “neutral”.': 'Hãy thử một thương hiệu, một thiết bị hay một phẩm chất, như “đèn” hoặc “trung tính”.', 'Search is unavailable right now.': 'Tìm kiếm tạm thời không khả dụng.',
  'Page not found': 'Không tìm thấy trang', 'This page has gone quiet': 'Trang này đã lặng tiếng', 'The music you were looking for has moved, or never played here.': 'Bản nhạc bạn tìm đã dời đi, hoặc chưa từng vang lên ở đây.', 'Return to the journal': 'Về tạp chí',
};
export const tr = (s: string) => (LANG === 'vi' ? VI[s] ?? s : s);
// Client scripts get the same table through window.__T.
export const clientTable = () => (LANG === 'vi' ? VI : {});
