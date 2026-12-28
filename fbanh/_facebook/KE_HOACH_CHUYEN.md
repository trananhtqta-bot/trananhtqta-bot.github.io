# Chuyển dần các page từ Windsor sang máy đăng riêng [Lumy, 27/12/2026 13:50]
Anh Trần Anh giao 13:46 ngày 27/12/2026: phiên "Bè Gỗ page video automation" làm việc này. Đọc HUONG_DAN.md và đầu file dang.py trước. Windsor dùng thử dự kiến hết khoảng 12/01/2027.

## Tình trạng lúc giao
- 11 page khoá tốt (trang_thai.json 13:37 27/12). Mới thử 1 bài ẢNH lên page 1592493080604476 (10h 26/12), khách chưa đăng nhập xem được. CHƯA thử video.
- Chưa page nào chuyển. Bài đã hẹn qua Windsor nằm sẵn ở Facebook, Windsor hết hạn vẫn lên: KHÔNG xoá, không hẹn lại.

## Các việc tự chạy đang dùng Windsor để đăng page
| Đợt | Việc | Mã | Page |
|---|---|---|---|
| 1 | Phim 4 tập/ngày | trig_01KBQWu3fzzghKyvN4iFtABL | 1592493080604476 |
| 2 | 2 page Đạo Mẫu (ảnh) | trig_01AmGhsSiRN2kLuC9dSsx5U7 (đang đặt dừng sau 12/01) | 1469021842959462, 1443278228869227 |
| 2 | Trân Trân | trig_018z8Taw5vpBmHmQ9s2VTPCy | 558854310879803 |
| 3 | Mình Là Ci | trig_01SnHR1NwEjcnPkiYhqkD5Vm | 279454648582413 |
| 3 | Bè Gỗ 11h, 14h | trig_01BAAdEmhwnK2DCbiBh1nDWH | 478796995655051 |
| 3 | Bè Gỗ 8h, 20h | trig_01Sr7NR57cTVtfomeHTJQBHb | 478796995655051 |
| 3 | Thẻ Soi Tâm 7h30, 21h30 | trig_018jYqjMS1ZwLL5odax5Qz5c | 478796995655051 |
| 4 | Tử Vi và Nhà đất 8h, 20h | trig_01GupYyPp6jLUGm7amqATYam | 1422997534235423, 899162226820907 (146 nghìn người theo dõi, chuyển SAU CÙNG) |
Vô Tri và phong thuỷ 9h đã hẹn sẵn tới 22-23/01; việc làm loạt tiếp (09/01, 10/01) đã dặn tự đọc HUONG_DAN.md để biết dùng máy nào.

## Lịch
- Đợt 1: bài ngày 29 đến 31/12. Đợt 2: từ 01/01. Đợt 3: từ 04/01. Đợt 4: từ 07/01. Xong trước 10/01.
- Chỉ sang đợt sau khi đợt trước chạy đủ 2 ngày: đúng giờ, video có hình và tiếng, khách chưa đăng nhập xem được, không trùng bài. Lỗi thì quay lại Windsor cho khung đó để không trống bài, tìm nguyên nhân rồi mới đi tiếp.

## Cách chuyển một việc
1. Chuyển bằng cách sửa lời nhắc của việc tự chạy (update_trigger, chỉ sửa phần đăng page, giữ nguyên các phần khác): thay bước gọi Windsor bằng thêm mục vào hang_doi.json (ma, page, video hoặc anh, tieu_de, mo_ta, gio có +07:00), push, đợi máy chạy, đọc da_hen.json và trang_thai.json (loi phải rỗng), xem lich.json có đủ khung.
2. File mp4 dưới 22MB, link https://thaibinh.shop/fbanh/... phải trả 200 trước khi push hang_doi.json. CHỈ gỡ mp4 khi da_hen.json đã có mã đó VÀ Facebook xử lý xong video. Lần đầu mỗi page thì giữ file tới khi bài lên.
3. Nhiều phiên cùng ghi hang_doi.json: chỉ thêm mục của mình, bị từ chối thì fetch rồi rebase, không ép đẩy.
4. Không để cả Windsor lẫn máy riêng cùng hẹn một khung. Máy tự chặn khung lệch dưới 60 giây.
5. Cập nhật bảng "Tiến độ" dưới đây và dòng Trạng thái trong HUONG_DAN.md.

## Phải lo trước khi Windsor hết hạn
- Việc "Gom video các page lên YouTube" (trig_01NTRfLZg1EP8u1FgEZwfhrN) đọc lời đăng qua Windsor. lich.json hiện chỉ lưu 70 ký tự đầu: sửa dang.py lưu đủ lời đăng, hoặc cho việc đó đọc hang_doi.json.
- Các việc xem lịch và số liệu qua Windsor: đổi sang lich.json; số lượt xem cần cách lấy khác, kiểm khoá hiện có đọc được không.
- TikTok phim (trig_017ZSzSys3ZLDUSozd3QCYTQ) đăng qua Windsor, máy riêng KHÔNG đăng TikTok. Đề xuất cách thay cho anh trước 10/01, đừng tự mua gói.

## Không đụng
Page của Dũng 451392141396323, 2 page Chuyên hoa 417206038152710 và 1694849154137203 (đã chặn trong dang.py). Không in, không hỏi, không ghi khoá. Không cần anh duyệt từng bài; xong mỗi đợt nhắn anh một tin ngắn, lỗi thì nhắn ngay.

## Tiến độ
- 27/12 14:00: thử video trên page phim đạt (hẹn, xử lý "ready", gỡ sạch). Thêm lệnh dùng chung hen.py; lich.json lưu đủ lời đăng; da_len.json có lượt xem 7 ngày.
- Đợt 1 (phim, 1592493080604476): ĐÃ CHUYỂN lời nhắc, áp dụng từ bài 29/12. Chờ kiểm 2 ngày 29 và 30/12.
- 27/12 14:06: anh đồng ý; đã đặt việc tự kiểm và chuyển đợt trig_01V89rysDCMut5gg6sT9XQoy, chạy 8h41 và 16h41 hằng ngày, lượt đầu 16h41 27/12.
- 27/12 16:45 (kiểm chiều): 11 khoá tốt, loi rỗng. Page phim: bài 8h, 14h hôm nay đã lên, còn 20h, 21h; ngày 28/12 đủ 4 khung 8h, 14h, 20h, 21h, mỗi khung một bài, khớp Windsor (các bài này hẹn bằng Windsor từ trước). Chưa có bài 29/12, đúng kế hoạch: việc phim 10h43 ngày 28/12 sẽ hẹn qua máy riêng. Chưa sửa thêm lời nhắc nào.
- 28/12 08:47 (kiểm sáng): 11 khoá tốt, loi rỗng. Page phim: 4 bài 24 giờ qua lên đúng giờ (27/12 14h, 20h, 21h; 28/12 8h), độ dài 84 đến 91 giây, không trùng khung. Hôm nay còn 14h, 20h, 21h, mỗi khung một bài, khớp Windsor. Link 4 bài chưa tự mở được: công cụ đọc web chờ cấp quyền cho facebook.com, không phải Facebook báo lỗi. Chưa sửa thêm lời nhắc nào. Chiều nay kiểm 4 khung ngày 29/12 (lần đầu qua máy riêng).
- 28/12 15:22: Windsor đã về gói Free. Anh Trần Anh nhắn trực tiếp: "Chuyển hết ngay bây giờ", nên BỎ lịch chia đợt. ĐÃ ĐỔI lời nhắc của cả 7 việc còn lại trong bảng: Bè Gỗ 11h/14h, Bè Gỗ 8h/20h, Thẻ Soi Tâm, Đạo Mẫu (vẫn dừng sau 12/01), Tử Vi và Nhà đất, Trân Trân, Mình Là Ci. Từ nay mọi page trong bảng hẹn bằng hen.py. Bài hẹn bằng Windsor trước 15h22 ngày 28/12 để nguyên. Việc kiểm hằng ngày: kiểm TẤT CẢ các page trong bảng, không còn đợt nào phải chuyển.
- 28/12 15:28: anh cho sửa việc Gom YouTube (trig_01NTRfLZg1EP8u1FgEZwfhrN): lời đăng lấy bằng fbanh/_youtube/lay_bai.py từ lich.json + da_len.json, đối chiếu 25 đến 28/12 khớp 48/48 mục cũ.
- TikTok phim: Buffer đã đầy 3/3 kênh (thaibinh17.shop, begotrensong, tuvikinhdichtrangia) nên chưa chuyển được. Vẫn đăng qua Windsor gói Free khi còn chạy; đã nêu cho anh, chờ anh chọn.
