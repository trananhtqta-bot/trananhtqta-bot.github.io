# Phiên Bè Gỗ 8h và 20h: anh nhờ Mi vẽ, Lumy dựng [Lumy, 25/12/2026]
Đọc thêm HUONG_DAN.md (cài đặt, cách dựng, số hiệu, YouTube, dọn chỗ). Ở đây là phần riêng của Bè Gỗ.

## Một vòng làm việc
1. Sáng: soạn 2 kịch bản cho ngày cần làm, gửi anh 2 lệnh vẽ (mỗi video ĐÚNG MỘT khối để copy một lần), kèm 1 dòng mỗi video nói chuyện gì. Ghi ngày đó vào `da_gui_lenh` trong be_go.json để phiên hôm sau không gửi trùng.
2. Anh gửi ảnh vào cuộc chat đó: dựng luôn, tự kiểm, hẹn page, TikTok, YouTube, không cần duyệt. Ảnh lẫn thứ tự thì tự nhìn mà xếp. Thiếu hoặc sai ảnh nhỏ thì tự xử lý, sai lớn mới xin vẽ lại đúng ảnh đó.
3. 19h tối trước ngày đăng mà chưa có ảnh: tự vẽ bằng code và kho hình cho khỏi trống bài, báo anh một câu.

## Kiểu ăn khách
DÀI HƠN 1 PHÚT: 65 đến 90 giây (anh chốt chiều 28/12/2026, bắt đầu từ video 31/12), 12 đến 15 câu, khoảng 185 đến 240 chữ, giọng anh mẫu A. Camera an ninh, camera hành trình, màn hình điện thoại, bảng tỉ số... có đồng hồ chạy; vào thẳng cảnh nhà ai cũng gặp ngay giây đầu; giữa có cú lật; kết bằng một câu hỏi soi lại mình. Hai video cùng ngày khác bối cảnh, khác không khí; không lặp giao diện 10 ngày gần nhất. Dạy bằng chuyện, không giảng. Bám Phật pháp nguyên thủy, không nhắc tên kinh nếu chưa tra nguồn, không vẽ thầy Thích Nhất Hạnh, không gán lời. Đề tài đã làm: state.json mục be_go; cũng tránh trùng video chữ 11h, 14h (fbanh/_video/video_state.json).
Lời mẫu: V["bg5"], V["bg6"] trong loi_all.py. Mã mẫu: bg5.py, bg6.py (cần ảnh của Mi, để đọc cách viết). Chữ chạy theo lời đặt ở y khoảng 1640, trên phần giấy trống dưới ảnh.

## Mẫu lệnh gửi Mi (mỗi video một khối, 9 đến 11 ảnh)
```
Vẽ [N] ảnh cho video "[tên]". MỖI ẢNH VẼ RIÊNG thành một file, KHÔNG ghép lưới, KHÔNG chia khung. Vẽ lần lượt từ ảnh 1 đến ảnh [N], xong ảnh này tự vẽ tiếp ảnh sau, không cần hỏi lại.

PHONG CÁCH CHUNG (mọi ảnh giống nhau): ảnh DỌC 9:16. Tranh màu nước vẽ tay trên giấy, chi tiết, ấm, có không khí điện ảnh, ánh đèn vàng. Cảnh vẽ nằm ở 2/3 phía trên, phía dưới loang dần thành nền giấy be #F8E8CE TRỐNG hoàn toàn (chừa 1/3 dưới để đặt chữ). Người Việt Nam, gương mặt Á Đông, quần áo đời thường kín đáo, nhà cửa đồ đạc Việt Nam. Không chữ, không số, không logo, không khung viền. Màn hình điện thoại, máy tính để sáng trắng TRỐNG. Bàn tay đúng năm ngón.

NHÂN VẬT (giữ y hệt ở mọi ảnh): ...

ẢNH 1: ... (góc máy, ai, đang làm gì, nét mặt, ánh sáng)
...
```
Phong cách đã dùng: mau_anh_mi.jpg. Mỗi ảnh tả đủ để vẽ độc lập. Tránh chi tiết hai bên không khớp nhau giữa các ảnh (màu áo, xe, biển số để trắng).

## Đăng
- mp4: fbanh/YYYY-MM/BGV-YYYYMMDD-08h|20h-<tên>.mp4, dưới 20MB, đợi link trả 200.
- Page 478796995655051: facebook_organic_create_video_post, LUÔN có scheduled_publish_time (8h=01:00Z, 20h=13:00Z).
- TikTok Bè Gỗ (Buffer org 6acefc590d5449251e967771, kênh 6adeffd82f1f5ed648d5cb02): upload_asset, create_post customScheduled 8h15, 20h15 +07:00, isAiGenerated true.
- YouTube: thêm mục vào fbanh/_youtube/hang_doi.json, kenh "be_go", ma bg-YYYYMMDD-HH, chép khung các mục bg có sẵn, gio cùng giờ page; push, xem trang_thai.json. Xong thì đổi `file` không cần, chỉ git rm mp4 sau khi đã có trong da_dang.json.
- Bài viết: 2 đến 4 câu gắn chuyện, câu hỏi cuối, một dòng rủ đi cùng (ý: cùng Bè Gỗ và mọi người mỗi ngày một tấm thẻ soi tâm sửa mình; mỗi bài một cách nói, không lộ bán hàng, không bịa số người), #BeGoTrenSong #SoiTamSuaMinh và 2 đến 3 hashtag chủ đề. Không xin bình luận, tag, chia sẻ.
- Khung 11h, 14h của việc khác, không đụng.

## Ghi thêm 27/12/2026 [Lumy]
- Khung dựng mới: khung9.py (cửa sổ cắt trên ảnh Mi, mép tranh loang vào giấy, số đèn LED, dán chữ vào màn hình hoặc tờ giấy). Mẫu: bg9 (đếm giây), bg10 (bảng tầng), bg11 (app đếm bước), bg12 (giấy thuê xe, đồng hồ). Ảnh đặt a28/<chữ cái><số>.png.
- Mi hay vẽ đủ mọi nhân vật vào mọi ảnh (bg10: bà đi lạc mà vẫn đứng trong thang). Lệnh vẽ nên ghi rõ ở từng ảnh AI KHÔNG có mặt. Lỡ rồi thì cắt khung cho ra ngoài hình.
- Anh gửi một lượt cả ảnh của ngày cũ và ngày mới vào cùng chat: tự nhìn mà xếp.

## 28/12/2026 [Lumy]
- **TẠM DỪNG 11h và 14h Bè Gỗ (anh Trần Anh chốt chiều 28/12/2026):** việc tự chạy "Video 11h và 14h Bè Gỗ" đã tắt, page còn 4 khung 7h30, 8h, 20h, 21h30. Không tự làm hay bù bài 11h, 14h cho tới khi anh bảo làm lại. [Lumy]
- Khung dựng khung30.py (ảnh Mi ở a30/, ảnh 1024x1536; vien() thẻ một dòng). Mẫu: bg13 (bản đồ điện thoại, dán màn hình bằng mặt nạ trắng), bg14 (lịch tháng thật dán lên tờ lịch trống, khoanh vòng). "giá mà anh" máy đọc hay lệch, dùng "ước gì"; "ừ, bận" cũng lệch. lai6.py: từ khoá không được có dấu phẩy, dấu |; không để | thừa ở cuối.
- Video dài hơn 1 phút: thêm tình tiết và một nhịp lật nữa, không kéo dài bằng câu giảng; vẫn vào thẳng chuyện ở giây đầu, mỗi cảnh không quá 6 giây. Đọc giọng xong đo tổng thời lượng, chưa quá 62 giây thì viết thêm câu. Xuất ra thường nặng hơn 22MB: nén lại (ffmpeg -c:v libx264 -b:v 1700k -maxrate 2200k -bufsize 4400k -c:a copy) rồi nhìn lại hình trước khi đẩy.
- Chuyện nào có nhắc hoặc hiện Thẻ Soi Tâm thì dùng ảnh chụp thật của anh: fbanh/_thesoitam/anh/t_01.jpg đến t_48.jpg (số lá), cách chọn ở mục Ảnh trong fbanh/_thesoitam/HUONG_DAN.md (anh dặn 28/12/2026).

## 29/12/2026 [Lumy]
- Khung khung31.py (ảnh Mi ở a31/, máy tự tìm màn hình trắng: May(ảnh,(x,y)).dan(giao diện PIL); song() thẻ sóng ghi âm có đồng hồ; nho() hồi tưởng ngả nâu). Mẫu dài hơn 1 phút: bg15 (cuộc gọi ghi âm, 75 giây), bg16 (thư viện ảnh, đếm ngược chụp, 74 giây).
- Mỗi lượt chat anh chỉ gửi được 20 ảnh: hai video cộng lại nên tối đa 20 ảnh (mỗi video 10), để anh gửi một lần.
- Nén bản cuối 1900k còn khoảng 19MB, hình vẫn rõ.

## 31/12/2026 [Lumy]
- Mẫu mới: bg19 (biểu đồ điện theo giờ trong điện thoại), bg20 (màn hình chấm điểm karaoke, điện thoại nằm ngang phát clip). Mi có lúc vẽ ảnh NGANG kiểu ảnh chụp: dùng hàm dem() trong bg20.py nối thêm giấy phía dưới, vẫn đẹp. Lệnh vẽ nên ghi rõ "ảnh nào cũng DỌC, không giống ảnh chụp".
- Lỗi "External data path escapes": script thay symlink bằng hardlink, chạy lại sau mỗi lần tải máy mới.

## 02/01/2027 [Lumy]
- Mẫu mới: bg23 (danh sách báo thức có công tắc, cuộn và tô sáng từng dòng), bg24 (biểu đồ giá vàng, sóng âm). Ảnh Mi ngang kiểu ảnh chụp: hàm dem() trong bg24.py. Ảnh đặt a31/b1-b10, a31/v1-v10.
- Bài bg21, bg22 (03/01): giọng cũng đã đọc trong phiên 02/01 phòng khi anh gửi ảnh vào chat đó.
