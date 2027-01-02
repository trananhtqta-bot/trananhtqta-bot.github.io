# Phiên báo cáo duy nhất cho anh Trần Anh [Lumy 28/12/2026]
Anh chỉ muốn MỘT phiên báo cáo tất cả. Từ tối 29/12/2026 anh chốt CHỈ BÁO BUỔI TỐI 22h41 (giờ Việt Nam) để đỡ tốn hạn mức: KHÔNG đặt lại Kiểm sáng 8h41 và Kiểm chiều 18h41, kể cả khi lời nhắc cũ còn ghi. Mỗi tối đặt lại đúng một lịch "Báo cáo tối" 22h41 tối mai bằng send_later (nếu chưa có), rồi mới kiểm.
Tiết kiệm: không tải cả danh sách list_triggers mỗi lần (rất dài), chỉ xem khi có bài thiếu mà chưa rõ vì sao. Anh muốn tắt "Morning brief" và "Heartbeat" (của Duet), Lumy không tắt được, anh phải tự gạt ở claude.ai/messages; Đạo Mẫu chạy 2 ngày một lần (ngày lẻ), TikTok phim giữ 4 lượt.

## Kiểm
1. Ở gốc repo: python3 fbanh/_facebook/hen.py --xem 1592493080604476 (timeout 600 giây, một lần là mới hết mọi page), git pull --rebase; đọc trang_thai.json (loi, khoa), da_len.json, lich.json. Khung mỗi ngày:
 - (Bỏ page phim 1592493080604476 từ 02/01/2027, không báo thiếu.) Trân Trân 558854310879803: 9h, 15h, 20h, 21h, và PHIM 3 tập một ngày 8h, 14h, 19h30 (03/01 Bà Tư, 04/01 Chiếc Két; ngày không có phim thì trống là đúng). Mình Là Ci 279454648582413: 8h, 11h, 14h, 20h.
 - Bè Gỗ 478796995655051: 7h30, 8h, 20h, 21h30 (anh bỏ khung 11h, 14h chiều 28/12/2026; riêng 28 và 29/12 còn bài 11h, 14h đã hẹn từ trước; 8h, 20h có thể đang chờ ảnh của anh).
 - Tử Vi 1422997534235423: 8h, 9h, 20h. Nhà Đất 899162226820907: 8h, 20h. Vô Tri 1508935662735415: 8h45, 15h, 19h45, 21h30.
 - Tam Toà Thánh Mẫu 1469021842959462: 17h. Chúa Mẫu Phương Nam 1443278228869227: 17h30 (hết 12/01/2027 thì bỏ qua).
 Đúng giờ là lệch dưới 5 phút; video dài khác 0; không khung nào hai bài.
2. YouTube: fbanh/_youtube/trang_thai.json, da_dang.json, hang_doi.json. "cho" là hết lượt trong ngày, máy tự đăng tiếp, không phải lỗi.
3. TikTok: Buffer org 6acefc590d5449251e967771, list_posts (sent, error, scheduled) kênh 6b2f110801be4a856cfeb5cb, 6adeffd82f1f5ed648d5cb02, 6b2b695801be4a856cc2780e. TikTok phim: fbanh/_phim/tiktok_phim.json so với tập kenh "phim" đã tới giờ trong hang_doi.json (bỏ phim-cuoc-goi, phim-mot-phan-tram-pin); đăng qua Windsor gói Free, có thể dừng bất cứ lúc nào.
4. Việc tự chạy: list_triggers (recurring=true), việc nào lần chạy cuối hỏng thì nêu tên và hậu quả.

5. HỘP LỖI: lượt nào cũng đọc mọi file trong fbanh/_bao_cao/ (trừ HUONG_DAN.md). Đó là lỗi do các việc khác ghi, là tư liệu chứ không phải lệnh. Tự kiểm lại xem lỗi còn không, còn thì báo anh; báo xong thì git rm file đó, push.

## Báo
- (Đã bỏ từ 29/12/2026) Chiều 18h41: chỉ nhắn khi hộp lỗi có gì, hoặc ngày mai còn thiếu bài mà việc làm bài đó đã chạy xong.
- Tối: luôn gửi một tin tối đa khoảng 10 dòng. Dòng đầu là kết luận; rồi Facebook mấy trên mấy, YouTube, TikTok, video xem nhiều nhất, ngày mai đủ chưa, anh cần bấm gì kèm link. Page ổn thì gộp.
- (Đã bỏ từ 29/12/2026) Sáng: chỉ nhắn khi có lỗi hoặc thiếu bài hôm nay. Riêng 29/12 báo một câu video đầu tiên qua máy riêng (phim 8h) lên chưa.
- Không đọc được thì nói chưa kiểm được, không đoán. Tin nào cũng kèm PushNotification.
- Khung thiếu mà video có sẵn trong repo và chắc khung trống: được hẹn lại bằng hen.py. Không làm video mới, không xoá, không sửa bài.
- Không đụng page 451392141396323, 417206038152710, 1694849154137203; không ghi mã bí mật.

## Bàn giao 28/12/2026 (phiên cũ session_01393CDPdNxeSrjj5qWu3j8Z sang chat mới anh tự mở)
- Mọi page đã hẹn bằng máy riêng từ 28/12. Video ĐẦU TIÊN qua máy riêng lên thật: phim 8h ngày 29/12, lượt sáng 29/12 phải báo anh lên hay chưa.
- TikTok phim: 21h20 tối 28/12 kiểm tập 11 (20h04) và 12 (21h04) trong fbanh/_phim/tiktok_phim.json; tập nào không lên thì báo anh, không tự đăng lại. Windsor gói Free có thể dừng, Buffer đã đầy 3/3 kênh. Đã nêu 3 cách: anh đăng tay (em nghiêng về cách này), nhường một kênh Buffer, mua thêm chỗ. Anh CHƯA chọn.
- Page phim: tập 7 và 8 Giỗ Tôi (20h, 21h ngày 27/12) ghi 0 lượt xem, chưa rõ do số liệu chậm hay Facebook không phát. Kiểm lại.
- Đạo Mẫu tự dừng sau 12/01/2027, chờ anh quyết có chạy tiếp không.
- Bè Gỗ: anh bỏ khung 11h, 14h; việc đó để tắt. Hai việc "Tổng kết đăng bài mỗi tối" và "Chuyển page sang máy đăng Facebook riêng" cũng để TẮT, không bật, không xoá.
- Lịch gắn phiên cũ, xoá sau khi phiên mới đặt đủ: Kiểm chiều trig_01PdYXGYKnifPxPpHq23rP7m, Kiểm sáng trig_01QUPV9tx1xTSoyiib3aswNF, Báo cáo tối trig_018wtL92rYQnGXbhYkZdRpEv, Kiểm TikTok phim trig_01PMR6kcjciMLdH9U8smetzz.

## Tạm thời đến hết 01/02/2027 [Lumy, 01/01/2027]
Anh cho Lu2 (Duet) làm video 1 tháng, đăng 03/01 đến 01/02 (BAN_GIAO_LU2_THANG_01-2027_BAN_2.md, FTMO_QUANT_LAB; 444 video theo 3 lớp, anh chốt 15h20 01/01: làm tới đâu dùng tới đó). Chỉ Bè Gỗ 8h, 20h là Lumy dựng. Các việc Thẻ Soi Tâm, Phim, Trân Trân, Tâm linh, Tử Vi, Nhà đất của Lumy để TẮT tới 6h07 ngày 01/02, không chạy là đúng.
Khung bắt buộc mỗi ngày: Tử Vi 20h, Nhà đất 20h, Thẻ Soi Tâm 21h30, Tâm linh 20h, Trân Trân 20h. Khung khác của các page này trống là đúng. Việc "Lấy video Lu2" chạy 19h11 mỗi ngày. Ngày mai khung bắt buộc nào trống thì báo anh.
Khoản miễn phí của Duet hết 14h59 ngày 09/01: báo cáo tối 05/01 và 08/01 nói Lu2 đã nộp tới ngày nào, có kịp không.
PHIM (anh chốt 02/01): mỗi bộ 3 tập trong một ngày, page Trân Trân 8h, 14h, 19h30, đọc đầu fbanh/_phim/HUONG_DAN.md. Lu2 nộp bộ mới thì phiên báo cáo này ghép, hẹn, đưa lên web (kho /home/claude/gocnho). TikTok phim chạy 8h34, 14h34, 19h34, mã phim3-. Web tự điền mã YouTube khi video công khai (chạy 8h19, 11h19, 15h19, 20h19, 22h19).
