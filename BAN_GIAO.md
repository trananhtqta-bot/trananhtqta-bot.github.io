# BÀN GIAO: LÀM 54 VIDEO, ĐĂNG TỪ 30/12/2026 ĐẾN HẾT THỨ SÁU 01/01/2027 [Lumy, 28/12/2026]

Người nhận: Lu2 (hoặc Karan). Em chỉ LÀM VIDEO và viết lời đăng. Lumy lo hẹn page, TikTok, YouTube.
Anh Trần Anh: xưng "em", gọi "anh". Không gửi anh duyệt từng video. Chỉ nhắn anh khi có lỗi.

## 1. Còn thiếu gì
Đếm theo lịch thật của máy đăng lúc 15h54 ngày 28/12/2026. Thiếu tất cả 58 video. 4 video ngày 29/12 (Tử Vi, Nhà đất) Lumy tự làm tối 28/12, còn 54 video dưới đây.

| Loại | 30/12 | 31/12 | 01/01 | Cộng |
|---|---|---|---|---|
| Bè Gỗ, chuyện kể (8h, 20h) | đã có | 2 | 2 | 4 |
| Bè Gỗ, Thẻ Soi Tâm (7h30, 21h30) | 2 | 2 | 2 | 6 |
| Tử Vi (8h, 20h) | 2 | 2 | 2 | 6 |
| Nhà đất (8h, 20h) | 2 | 2 | 2 | 6 |
| Tâm linh, page Mình Là Ci (8h, 11h, 14h, 20h) | đã có | 4 | 4 | 8 |
| Giả tưởng, page Trân Trân (9h, 15h, 20h, 21h) | 4 | 4 | 4 | 12 |
| Phim, page Thaibinh.shop (8h, 14h, 20h, 21h) | 4 | 4 | 4 | 12 |
| **Cộng** | **14** | **20** | **20** | **54** |

KHÔNG làm: Vô Tri (đã hẹn đủ tới 23/01), phong thủy 9h (đủ tới 22/01), Bè Gỗ 11h và 14h (anh cho tạm dừng 28/12).

Thứ tự: làm xong hết ngày 30/12 rồi mới sang 31/12, rồi 01/01. Trong một ngày: Thẻ Soi Tâm, Tử Vi, Nhà đất, Bè Gỗ, Trân Trân, Tâm linh, Phim. Hạn nộp: 18h ngày hôm trước ngày đăng.
Thời gian các lần Lumy chạy gần nhất: Phim 4 tập 87 phút, Tâm linh 4 video 64 phút, Trân Trân 4 video 46 phút, Tử Vi và Nhà đất 4 video 42 phút, Thẻ Soi Tâm 2 video 19 phút. Nên chia nhiều phiên, mỗi phiên một loại.

## 2. Chuẩn bị
1. Repo: trananhtqta-bot/trananhtqta-bot.github.io (cần quyền push). Repo nặng: clone --filter=blob:none --sparse, chỉ lấy thư mục của loại đang làm. Chép bộ dựng ra NGOÀI repo rồi mới làm.
2. Mỗi loại đọc trọn file hướng dẫn của nó trước, đó là quy trình đầy đủ:

| Loại | Hướng dẫn và bộ dựng | Danh sách đề tài đã làm (tránh trùng) |
|---|---|---|
| Bè Gỗ chuyện kể | fbanh/_3page/BE_GO.md, HUONG_DAN.md | fbanh/_3page/state.json mục be_go |
| Thẻ Soi Tâm | fbanh/_thesoitam/HUONG_DAN.md | fbanh/_thesoitam/state.json |
| Tử Vi | fbanh/_3page/HUONG_DAN.md | state.json mục tu_vi |
| Nhà đất | fbanh/_3page/HUONG_DAN.md | state.json mục nha_dat |
| Tâm linh | fbanh/_ulinh/HUONG_DAN.md | fbanh/_ulinh/state.json |
| Trân Trân | fbanh/_giatuong/TIEU_DE_200.md, mẫu nut, dong, nha | dòng "Đã làm" đầu file đó |
| Phim | fbanh/_phim/HUONG_DAN.md và fbanh/_phim/phim/thue-bo-mot-ngay/ | fbanh/_phim/state.json |

3. Trong các file đó, bỏ qua mọi phần nói về ĐĂNG (Windsor, hen.py, Buffer, YouTube, web xemphim, gỡ mp4). Phần đó Lumy làm.
4. Giọng (Google Drive, tuyệt đối KHÔNG đưa file giọng lên repo vì repo công khai):
   - Giọng anh, mẫu A: fileId 1umCJ7__FlQePhrFJ2NyV1riOEnMHQhiu. Dùng cho Bè Gỗ, Thẻ Soi Tâm, Nhà đất, Tâm linh, Trân Trân, lời kể phim.
   - Giọng chị: fileId 1qs4DJLb8OiaF748x2MoB-g-bD7B36wDv. Dùng cho Tử Vi và nữ chính phim.
   - Cài: pip install --break-system-packages "vieneu==3.9.0" "tokenizers<0.23" soundfile numpy scipy faster-whisper. Lỗi "External data path escapes": thay symlink trong ~/.cache/huggingface/hub/*/snapshots bằng hardlink.
   - Mỗi lúc chỉ chạy MỘT việc đọc giọng, chạy hai là hết bộ nhớ. Giọng không chạy được thì dừng và báo anh, KHÔNG đổi giọng khác.

THỬ TRƯỚC: đọc thử một câu bằng giọng mẫu A và đẩy thử một file nhỏ lên nhánh cho-dang. Một trong hai không được thì báo anh ngay, đừng làm tiếp.

## 3. Chuẩn chung
- Dọc 1080x1920, có chữ chạy theo lời đọc, nhạc nền nhẹ (không cồng chiêng ồn ào), hình chuyển động thật.
- 3 giây đầu phải gây tò mò. Mỗi video khác giao diện, khác màu so với hôm trước.
- Không nhân vật có bản quyền, không người thật, không máu me, không cảnh tự hại.
- Tự kiểm từng video: NHÌN khung hình mọi cảnh (chữ không tràn, không đè, đúng chính tả), máy nghe lại khớp lời, đủ hình và tiếng. Không đạt thì sửa, không sửa được thì KHÔNG nộp và ghi rõ thiếu.
- Mỗi file dưới 20 MB. Từ 25 MB là hỏng cả lượt đưa web lên.

## 4. Đề tài từng video
Đề tài là gợi ý để khỏi mất công nghĩ. Đổi được nếu thấy kém hoặc không đủ nguồn, miễn không trùng danh sách đã làm.

### Tử Vi (28 đến 36 giây, xếp hạng 3 lên 1, giọng chị)
Con giáp đã chia đều, không trùng bộ ba cũ.
- 30/12 8h: 3 con giáp bề ngoài lạnh mà thương ai là thương thật (Tý, Ngọ, Mão)
- 30/12 20h: 3 con giáp tiền đến muộn mà bền (Thân, Dậu, Hợi)
- 31/12 8h: 3 con giáp năm cũ vất vả, nay được thở (Sửu, Dần, Mùi)
- 31/12 20h: 3 con giáp hay nằm mơ thấy người đã khuất (Tỵ, Thìn, Tuất)
- 01/01 8h: 3 con giáp ra đường hay gặp người giúp (Thân, Hợi, Mão)
- 01/01 20h: 3 con giáp yêu một người là nhớ cả đời (Tý, Ngọ, Dậu)
Bài viết: hạng, tuổi, năm sinh, một câu hỏi, "Xem lá số riêng: Zalo 0348 978 862.", "Theo quan niệm dân gian, mang tính tham khảo." Không doạ, không hứa hẹn.

### Nhà đất (35 đến 48 giây, giọng anh)
Pháp lý, thuế phí PHẢI tra nguồn mới trước khi viết. Không bịa giá, không bịa tin bán. Luật Đất đai 2026 (47/2026/QH16) hiệu lực từ 01/7/2027, trước đó vẫn theo Luật Đất đai 2024.
- 30/12 8h: Sổ ghi "hộ ông", "hộ bà": một mình ông ấy ký bán có đủ không?
- 30/12 20h: Đất đẹp, giá rẻ bất ngờ: xem quy hoạch ở đâu trước khi cọc?
- 31/12 8h: Mua bán nhà: khoản thuế, phí nào bên nào thường trả?
- 31/12 20h: Nhà 3 tầng mà sổ chỉ ghi có đất: thiếu gì?
- 01/01 8h: Mua bằng giấy viết tay: rủi ro nằm ở đâu?
- 01/01 20h: Đi xem nhà lần hai, nên đi buổi tối: 3 thứ ban ngày không thấy
Cuối video luôn có: "Bạn cần mua hay bán nhà hoặc đất tại Thái Bình thì liên hệ 0974074069".

### Bè Gỗ chuyện kể (45 đến 60 giây, giọng anh)
Anh nhờ Mi vẽ ảnh: gửi anh ĐÚNG MỘT khối lệnh cho mỗi video, theo mẫu trong BE_GO.md, thẳng vào kênh chat. Chờ tới 15h hôm trước mà chưa có ảnh thì tự vẽ bằng code.
- 31/12 8h: Điện thoại báo đầy bộ nhớ. Ngồi xoá ảnh, thấy cả nghìn tấm con, mà không có tấm nào của bố.
- 31/12 20h: Cả nhà đếm ngược đón năm mới, năm người năm màn hình. Rồi mất điện.
- 01/01 8h: Camera cửa 5h40 sáng: cái sân ngày nào cũng tự sạch. Hôm nay mới biết ai quét.
- 01/01 20h: Tờ giấy 10 điều sẽ làm năm mới. Con hỏi: "Sao không có tên con?"
Bài viết: 2 đến 4 câu, câu hỏi, một dòng khéo rủ cùng Bè Gỗ soi tâm sửa mình (không lộ bán hàng), #BeGoTrenSong #SoiTamSuaMinh.

### Thẻ Soi Tâm (25 đến 50 giây, giọng anh)
Đừng dùng lại các lá: 2, 3, 9, 25, 35, 36, 40, 43, 44, 46, 47, 48 (làm trong mấy ngày qua). Câu hỏi lấy đúng từng chữ trong the_soi_tam_48.json. Cảnh kết và ảnh hộp, thẻ cầm tay thật vẫn dùng như hướng dẫn.
- 30/12 7h30: kiểu 9, tặng ai lá này. 21h30: kiểu 7, mở hộp từng món.
- 31/12 7h30: kiểu 2, chọn một trong ba lá, cho ngày cuối năm. 21h30: kiểu 10, 60 ô đánh dấu (được nói giá).
- 01/01 7h30: câu hỏi đầu tiên của năm mới. 21h30: kiểu 1, chuyện nhà ai cũng gặp.
Bản cho page: 3 dòng đầu phải có "💬 Bấm vào đây để nhắn tin đặt bộ thẻ: https://m.me/begotrensong". Bản TikTok KHÔNG để link, viết "nhắn tin cho Bè Gỗ Trên Sông". Không bịa số người mua, lời khen, giảm giá.

### Tâm linh (60 đến 75 giây, giọng anh)
Mỗi chuyện PHẢI tra nguồn (báo chính thống, tạp chí, sách). Không đủ nguồn thì đổi chuyện khác trong state.json mục goi_y_chua_lam_phai_tra_nguon.
- 31/12: 8h tượng nhà mồ (Ba Na). 11h vì sao che gương khi nhà có tang (Kinh). 14h nữ thần Po Nagar (Chăm). 20h thần giữ của canh kho báu (Kinh).
- 01/01: 8h chuyện quả bầu mẹ (Thái). 11h Từ Thức gặp tiên (Kinh). 14h Cao Lan hoặc Sán Dìu. 20h ma da dưới nước (Kinh).

### Trân Trân (45 đến 60 giây, giọng anh, số theo TIEU_DE_200.md)
- 30/12: 9h số 7 nói chuyện được với chó mèo. 15h số 29 gặp bố mẹ lúc chưa quen nhau. 20h số 42 nhà mọc thêm một cánh cửa. 21h số 50 căn phòng giống hệt, trừ một chi tiết.
- 31/12: 9h số 123 nút Lưu trong đời. 15h số 24 gặp mình lúc 70 tuổi. 20h số 31 tờ báo tuần sau có tên mình. 21h số 101 thành phố trống, đèn nhà đối diện vừa bật.
- 01/01: 9h số 77 mỗi người một điều ước cùng lúc. 15h số 40 gặp lại người đã mất, đúng 10 phút. 20h số 52 chiếc hộp "mở ra là biết tất cả". 21h số 57 hàng xóm nói nhà bạn bỏ hoang 20 năm.
Bài viết: 1 đến 2 câu móc, câu hỏi 2 lựa chọn viết HOA, #giatuong #neubanla.

### Phim (mỗi tập 75 đến 100 giây)
- 30/12: "Thuê Bố Một Ngày" tập 5, 6, 7, 8.
- 31/12: tập 9, 10, 11, 12 (hết bộ).
- 01/01: mở bộ MỚI, tập 1, 2, 3, 4. Khác thể loại, khác nhân vật, khác bối cảnh so với các bộ trong state.json. Viết dàn ý đủ 12 tập trước.
Đọc kỹ DAN_Y.md và THOAI.md để khớp cốt truyện. Ông Khiêm không bao giờ nói dối: kiểm từng câu. Tập nhỏ vào khung sớm. Chữ "thaibinh.shop" trên hình suốt phim. kiem.py phải ĐẠT.
Bộ mới nộp thêm bia.jpg (2:3), og.jpg (1200x630) để Lumy đưa lên web.

## 5. Nộp ở đâu, dạng gì
Nhánh **cho-dang** của repo trên. Nhánh này KHÔNG đưa lên web, nên không lo đầy chỗ. KHÔNG đẩy mp4 lên nhánh main.

    git clone --depth 1 --single-branch -b cho-dang https://github.com/trananhtqta-bot/trananhtqta-bot.github.io nop

Mỗi video một thư mục: `<YYYY-MM-DD>/<ma>/` gồm `video.mp4` và `bai.json`.

Mã (ma):
- bego-YYYYMMDD-08h | 20h
- thesoitam-YYYYMMDD-0730 | 2130
- tuvi-YYYYMMDD-08h | 20h
- nhadat-YYYYMMDD-08h | 20h
- ulinh-YYYYMMDD-08h | 11h | 14h | 20h
- trantran-YYYYMMDD-09h | 15h | 20h | 21h
- phim-<mã phim>-NN

bai.json:

    {
      "ma": "tuvi-20261230-08h",
      "page": "1422997534235423",
      "gio": "2026-12-30T08:00:00+07:00",
      "tieu_de": "tiêu đề ngắn trên page",
      "mo_ta": "lời đăng đủ cho page",
      "tiktok": "lời ngắn, 1 đến 2 câu móc, một câu hỏi, 4 hashtag, không link",
      "youtube_tieu_de": "dưới 90 ký tự, gây tò mò, đúng nội dung",
      "da_kiem": "đã nhìn khung hình, đã nghe lại, dài mấy giây, mấy MB",
      "nguon": ["link nguồn, bắt buộc với Nhà đất và Tâm linh"]
    }

id page: Bè Gỗ và Thẻ Soi Tâm 478796995655051 | Tử Vi 1422997534235423 | Nhà đất 899162226820907 | Tâm linh 279454648582413 | Trân Trân 558854310879803 | Phim 1592493080604476. Trân Trân và Nhà đất từng trùng tên, soát kỹ id.

Xong video nào commit, push ngay video đó lên cho-dang (bị từ chối thì fetch rồi rebase, không ép đẩy). Thêm một dòng vào DA_NOP.md: mã, đề tài, giờ nộp.
Hết một loại: trên nhánh main chỉ cập nhật file danh sách đề tài đã làm và mã dựng mới (với phim: epN.js, THOAI.md, state.json). Không động tới fbanh/_facebook và fbanh/_youtube.

## 6. Không được làm
- Không tự hẹn, không tự đăng, không sửa hay xoá bài ở bất kỳ page, TikTok, YouTube nào.
- Không in, không hỏi, không ghi mã bí mật.
- Không động tới page Chuyên hoa (của vợ anh) và page của anh Dũng.

## 7. Phần của Lumy
Lấy video từ nhánh cho-dang theo từng ngày, soát nhanh, hẹn page, TikTok, YouTube, đưa phim lên web, dọn file sau khi bài đã lên.
