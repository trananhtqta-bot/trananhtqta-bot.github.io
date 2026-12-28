# Video Thẻ Soi Tâm 7h30 và 21h30, page Bè Gỗ Trên Sông [Lumy, 26/12/2026]
Anh Trần Anh giao 15h47 ngày 26/12/2026: anh cung cấp ảnh, Lumy tự thiết kế; mỗi ngày 2 bài, 7h30 sáng và 21h30 tối, dùng để tự kiếm khách khi chưa có tiền chạy quảng cáo. Mẫu anh ưng: 3 video đầu (s1.py, s2.py, s3.py).

## Mục tiêu
Người lạ dừng lại trong 3 giây đầu, xem hết, rồi nhắn tin hỏi bộ thẻ. Sản phẩm hiện trong khoảng 5 giây đầu. DÀI HƠN 1 PHÚT: 65 đến 90 giây (anh chốt 28/12/2026); thêm tình tiết và câu hỏi, không kéo dài bằng lời mời mua. File quá 22MB thì nén lại (ffmpeg -c:v libx264 -b:v 1700k -maxrate 2200k -bufsize 4400k -c:a copy) rồi nhìn lại hình.

## Sự thật được nói (không nói quá)
48 lá câu hỏi, hộp, tờ hướng dẫn, bảng 60 ô ở nắp hộp; 148.000đ (60 tối, chưa tới 2.500đ một tối). KHÔNG bịa: số người mua, lời khen của khách, giảm giá, quà tặng, số lượng còn lại, phí ship, thời gian giao. Không hứa chữa lành, chữa bệnh, đổi vận. Không hù doạ, không xưng thầy, không mê tín. Không nói thẳng người xem đang có bệnh hay khổ. Câu hỏi trên thẻ lấy đúng từng chữ trong the_soi_tam_48.json (thẻ đã in, không sửa); lệch với chữ trên ảnh thẻ thật thì theo ảnh.

## Hai khung giờ
- 7h30: nhẹ, sáng, "mang một câu hỏi theo suốt hôm nay". Tối đa 2 bài/tuần nói giá.
- 21h30: lắng, tối, "trước khi ngủ nhìn lại một ngày". 
- Lời kêu gọi luân phiên: nhắn tin cho Bè Gỗ Trên Sông / tặng người thương / rút tiếp lá khác. Đừng video nào cũng một câu kết.

## Kiểu hook luân phiên (không lặp kiểu trong 4 bài, không lặp lá trong 10 ngày)
1. Chuyện nhà ai cũng gặp, có lời thoại bong bóng (s1). 2. Chọn một trong ba lá (s2). 3. Cả ngày bận, chưa hỏi mình (s3). 4. Hai người cùng rút một lá, trả lời khác nhau. 5. Một lá, một ngày: đồng hồ chạy từ sáng tới tối. 6. Câu hỏi khó nhất trong hộp là câu nào. 7. Mở hộp, từng món một. 8. Đếm ngược 5 giây để tự trả lời. 9. Tặng ai lá này (vợ, chồng, bố mẹ, bạn). 10. 60 ô đánh dấu, ngày 1 khác ngày 60 (nói về việc đánh dấu, không hứa kết quả). Tự nghĩ thêm. Xem lượt xem, tin nhắn để dồn vào kiểu ăn khách.
Mỗi ngày đổi màu nền, cách bày chữ, nhịp cắt.

## Ảnh
- **LUẬT ẢNH (anh Trần Anh dặn tối 28/12/2026): mọi video, bài viết nói về thẻ đều dùng ẢNH CHỤP THẬT của anh: anh/t_01.jpg đến anh/t_48.jpg, đủ 48 lá, số trong tên là số lá.** Hình minh hoạ mNN chỉ dùng khi ảnh thật không làm được cảnh đó (vd tường 48 lá lật cùng lúc).
- anh/: ảnh thật đã xử lý. c03 c40 c44 c48 (cầm 1 lá), f35 f47 fan (xoè), back (mặt sau), box1 box2 (hộp), open (hộp mở, bảng 60 ô), sh1 sh1b sh2 (tờ hướng dẫn), flat (bày bàn cà phê). d_*.png là bản đồ độ sâu. k_03 40 44 48 35 47 back box: mặt phẳng để dựng 3D.
- Ảnh mới của anh: Drive, thư mục id 1bOu9SW7Cm3V8aB7G7v4csfqedjKx2l74 (anh thả vào) và anh gửi trong chat. Còn thư mục "Ảnh lá bài" id 1j-utMGZ6JT1dLcQl0R2AI6MqLS_phf8B (ảnh cũ tháng 11, 12). Tải bằng download_file_content, chạy do_sau.py, NHÌN ảnh trước khi dùng, ghi id đã lấy vào state.json. Ảnh có mặt người khác, trẻ em, biển số, giấy tờ thì không dùng.
- Thẻ minh hoạ (anh gửi chiều 26/12/2026): anh/mNN.jpg, đủ lá 1 đến 48, tên hai chữ số: 'm01', gọi card(fr,'m36',...). Dùng để người xem đọc câu hỏi, lật, chọn lá. NHƯNG kiểu chữ và chỗ đặt số khác thẻ in thật (thẻ thật: số trong vòng tròn góc trái), nên không gọi đây là ảnh sản phẩm; mỗi video vẫn phải có ảnh thật (hộp, xoè bài, thẻ cầm tay) và cảnh kết dùng thẻ thật k_*. Không để m và k của cùng một lá cạnh nhau.
- ẢNH CHỤP THẬT anh gửi trong chat tối 28/12/2026: anh/t_NN.jpg (1500x2000, tay cầm một lá, đọc rõ chữ), 20 lá: 01 02 05 06 07 08 09 10 11 19 20 21 23 24 25 28 29 30 35 41. Ưu tiên dùng thay lá minh hoạ mNN cùng số. Nền tối có đèn vàng (hợp 21h30): 01 07 08 19 20 21 23; nền sáng, bàn gỗ (hợp 7h30): 02 05 06 09 11 24 25 28 29 30 35 41; 10 nền tối nhạt. Chưa có bản đồ độ sâu (chạy do_sau.py) và chưa làm mặt phẳng k_NN.
- Lượt hai cùng tối 28/12: thêm t_ của 18 lá 03 04 12 13 14 15 16 22 26 27 31 32 33 34 36 37 38 39 . Nền có đèn vàng (hợp 21h30): 04 13 14 22 26 27 32 33 34 38; nền sáng, gỗ (hợp 7h30): 03 15 16 31 36 37 39; 12 nền tối. Ảnh 04 13 27 34 có người ngồi quay lưng mờ phía sau: khi dùng nên cắt sát lá thẻ.
- Lượt ba: thêm 17 18 40 42 43 44 45 46 47 48. ĐÃ ĐỦ ẢNH THẬT CẢ 48 LÁ (t_01 đến t_48), từ nay không cần hình minh hoạ mNN. Đèn vàng, tối: 42 43 46; nền sáng, gỗ: 17 18 40 44 45 47 48. Có người quay lưng mờ phía sau: 43 44 48, cắt sát lá thẻ. Lá 05, 12, 22 trên ảnh có chấm đen nhỏ cạnh chữ (dễ nhìn nhầm thành dấu), đã báo anh; quay gần thì xoá chấm hoặc chọn lá khác.
- m03 KHÁC chữ thẻ in thật (hình: "thấy khó chịu khi người khác giỏi hơn"; thẻ in: "khó chịu chỉ vì người khác giỏi hơn"). Lá 3 luôn dùng k_03, không dùng m03.
- mback: mặt sau minh hoạ, logo bị kéo thành hình bầu dục, khác logo chính thức. Ưu tiên mặt sau thật ('back'); không cắt mback ra làm logo.
- anh/bang60.jpg (1024x1536): bảng HÀNH TRÌNH 60 NGÀY minh hoạ, 6 cột 10 hàng. Tâm ô i (0 đến 59): x=[210,333,455,576,696,818][i%6], y=295+(i//6)*92.8, bán kính 40. Dùng cho cảnh đánh dấu động. Bảng thật ở nắp hộp là 10 cột 6 hàng (ảnh 'open'), nên không nói đây là tờ có trong hộp.
- Có ảnh chụp thẳng một lá mới: làm mặt phẳng như rect.py (4 góc) và prep.py (chỉnh sáng, vá chỗ ngón tay che bằng tranh giống hệt của lá 40), ra k_NN.png. Hai file này viết cho 6 lá đầu, đọc để làm theo, sửa đường dẫn.

## Dựng (làm ở bản chép NGOÀI repo)
1. `cp -r fbanh/_thesoitam ~/lam && cd ~/lam && bash cai_dat.sh`.
2. Giọng mẫu A: tải Drive id 1umCJ7__FlQePhrFJ2NyV1riOEnMHQhiu, lưu GIONG_ANH_A_mau.wav trong thư mục làm. KHÔNG đưa file giọng lên repo (repo công khai). Giọng không chạy được thì báo anh, không đổi giọng.
3. Lời: vN.txt, mỗi dòng một câu, câu ngắn. `v1/bin/python tts.py vN` ra vN_i.wav và vN.json. Dòng khớp dưới 0.85 mà không phải do máy ghi số thì đổi cách viết. Từ hay bị đọc lệch: "rút trúng", "rút tiếp", "soi xong", "khựng lại".
4. Cảnh: sN.py, import common, có vo, END, Q (Seq), scene(t); chép s1/s2/s3 mà sửa. Công cụ trong eng.py: cam() ảnh có chiều sâu, card() thẻ 3D lật, box() hộp 3D, bg() nền mờ, text() (*chữ vàng*), bubble(), pill(), caption() chữ chạy. common.ket() là cảnh kết. Tiếng động: thêm `def tieng(fx,S,V)` trong sN.py.
5. Xem thử: `python3 run.py N 24` ra p_vN.jpg, `python3 big.py N:giây ...` ra big.jpg. NHÌN hết: không tràn, không đè, đúng chính tả, chữ nằm trong khoảng y 220 đến 1500.
6. `python3 run.py N`, `python3 mix.py N vN_xong.mp4`, `v1/bin/python chk.py` nghe lại. File dưới 20MB, đủ hình và tiếng.

## Đăng
- mp4: fbanh/YYYY-MM/BGV-YYYYMMDD-0730|2130-<tên>.mp4, đợi https://thaibinh.shop/fbanh/... trả 200.
- Page 478796995655051: Windsor.ai for Social Media, facebook_organic_create_video_post, LUÔN có scheduled_publish_time (7h30 = 00:30Z, 21h30 = 14:30Z). Thiếu giờ là đăng ngay. Khi page này đã chuyển sang máy đăng riêng thì theo fbanh/_facebook/HUONG_DAN.md.
- TikTok Bè Gỗ (Buffer org 6acefc590d5449251e967771, kênh 6adeffd82f1f5ed648d5cb02): 7h45, 21h45 +07:00, customScheduled, isAiGenerated true, isBrandOrganic true (video quảng bá hàng của mình, TikTok bắt buộc khai). Buffer miễn phí giữ tối đa 10 bài chờ: hết chỗ thì bỏ TikTok, vẫn đăng page.
- YouTube: thêm mục vào fbanh/_youtube/hang_doi.json, kenh "be_go", ma bg-YYYYMMDD-0730|2130.
- BẮT BUỘC trên page (anh dặn 16h03 ngày 26/12/2026: phải có chỗ cho khách bấm nhắn tin): ngay sau câu mở đầu, một dòng riêng "💬 Bấm vào đây để nhắn tin đặt bộ thẻ: https://m.me/begotrensong" (đổi lời được, giữ nguyên link, luôn nằm trong 3 dòng đầu để không bị ẩn sau "Xem thêm"). Bài đăng thường không gắn được nút Gửi tin nhắn thật, chỉ quảng cáo mới có, nên dùng link này. Thiếu link thì chưa coi là xong; quên thì sửa bằng facebook_organic_update_post, sửa được cả bài đang hẹn.
- Trong video: cảnh kết hiện nút vẽ thì không bấm được, nên chữ và lời nói chỉ khách tới chỗ bấm, vd "Bấm link nhắn tin ở đầu bài". TikTok không bấm được link trong lời đăng: bản TikTok dùng lời "nhắn tin cho Bè Gỗ Trên Sông", không để link. YouTube: thêm link m.me vào mô tả.
- Video dùng chung nhiều nơi thì lời đọc vẫn nói "nhắn tin cho Bè Gỗ Trên Sông", còn chữ "bấm link ở đầu bài" để trong bài viết trên page.
- Bài viết: 2 đến 4 câu gắn chuyện, một câu hỏi, một dòng ý "cùng Bè Gỗ và mọi người đi cùng nhau tu soi tâm sửa mình" (mỗi bài một cách nói, không bịa số người), một câu mời nhắn tin nhẹ nhàng, #BeGoTrenSong #TheSoiTam #SoiTamSuaMinh và 1 đến 2 hashtag. Không xin bình luận, tag, chia sẻ.
- Dọn mp4: khi bài đã trong lịch page, đã lên Buffer và mã đã có trong fbanh/_youtube/da_dang.json.
- Không đụng khung 8h, 11h, 14h, 20h của việc khác.
- Số liệu (từ 28/12/2026): Windsor khoá get_data vì hết dùng thử. Lấy lượt xem page ở fbanh/_facebook/da_len.json (khoá 478796995655051), TikTok ở Buffer list_posts includeMetrics. Hẹn page: thử Windsor trước, Windsor báo lỗi thì xem lịch, chắc khung còn trống rồi hẹn bằng fbanh/_facebook/hen.py, không hẹn cả hai nơi.
- mp4: gỡ của ngày hôm trước, giữ của ngày mai tới lần chạy sau (phòng phải hẹn lại).
- sang.py: đồ nghề nền sáng (nen, sun, tx, vong) và tim() tìm giờ của một chữ.
