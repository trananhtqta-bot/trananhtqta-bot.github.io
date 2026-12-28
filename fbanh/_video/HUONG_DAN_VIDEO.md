**TẠM DỪNG 11h và 14h Bè Gỗ (anh Trần Anh chốt chiều 28/12/2026):** việc tự chạy "Video 11h và 14h Bè Gỗ" đã tắt, page còn 4 khung 7h30, 8h, 20h, 21h30. Không tự làm hay bù bài 11h, 14h cho tới khi anh bảo làm lại. [Lumy]

# AI CHẠY MÁY NÀY (cập nhật chiều 23/12/2026, anh Trần Anh chốt 16:30, Lumy ghi)

**DU: VẪN DỪNG.** Du không làm, không đăng video nào lên page Bè Gỗ nữa. Lần chạy tới: dừng ngay ở đây, nhắn anh một câu "Lumy đã nhận máy video này, anh tắt giúp việc hẹn giờ của em nhé", không làm bước nào bên dưới (làm là đăng trùng).

**LUMY** chạy máy này bằng việc hẹn giờ "Video 11h và 14h Bè Gỗ". Anh muốn giữ loại video này, đăng **11h và 14h** mỗi ngày, KHÔNG cần gửi, KHÔNG chờ anh duyệt. Bài viết ảnh Bè Gỗ thì bỏ. Video 8h và 20h có giọng đọc là việc khác, không đụng tới.

Khác với phần cũ bên dưới:
- Mỗi lần chạy làm CẢ 2 video cho NGÀY HÔM SAU (tên file BGV-YYYYMMDD-r11-xxxxxx.mp4 và -r14-).
- Đăng bằng Windsor `facebook_organic_create_video_post`, LUÔN có `scheduled_publish_time` (11h = 04:00Z, 14h = 07:00Z). Quên là đăng ngay. Không dùng create_reel vì không hẹn giờ được.
- Trước khi hẹn, xem `facebook_organic_list_scheduled_posts` của page: khung nào đã có bài thì bỏ qua.
- Dọn chỗ (anh duyệt 24/12/2026): hẹn xong, bài đã hiện trong facebook_organic_list_scheduled_posts, và (nếu có TikTok) Buffer đã nhận bài thì git rm file mp4 đó luôn trong lần chạy này, không đợi 3 ngày. Facebook và Buffer giữ bản riêng (đã thử 25/12/2026: gỡ file trước giờ đăng, video vẫn lên đủ). Bài chưa hiện trong lịch thì giữ file. Chỉ gỡ file của chính page mình; file PTV do việc "TikTok phong thuỷ" lo. Chỉ file BGV-*-r11-* và BGV-*-r14-*.
- Không dùng ảnh chân dung người thật (đã bỏ loại "nguoi"). Chủ đề cũng không trùng các video 8h, 20h.

---

# Máy làm + đăng VIDEO Bè Gỗ Trên Sông (Du, 19/12/2026)

Anh Trần Anh giao cho Du (Claude) lo video Bè Gỗ (19/12/2026 16:20). Mỗi ngày 2 video Reel lên page Bè Gỗ Trên Sông (478796995655051), mỗi lần chạy làm + đăng 1 video. Tự động hoàn toàn, không cần anh duyệt. Lỗi thì báo anh.

## Mỗi lần chạy (1 video)
1. Clone repo (chỉ cần thư mục): `git clone --depth 1 --filter=blob:none --sparse https://github.com/trananhtqta-bot/trananhtqta-bot.github.io && cd trananhtqta-bot.github.io && git sparse-checkout set fbanh/_video fbanh/_may fbanh/kho`
2. `pip install opencv-python-headless pillow numpy --break-system-packages` nếu thiếu; cần ffmpeg (có sẵn).
3. Đọc `fbanh/_video/video_state.json`.
   - KIỂU giao diện: chọn 1 trong 0–4 KHÁC mọi kiểu trong 4 video gần nhất (`lich_su`, chỉ xét các mục từ 19/12 17:10 trở đi, vì số kiểu đã đổi), để hôm sau không giống hôm trước. Chỉ dùng kiểu chữ nằm trên nền giấy/nền màu, KHÔNG đặt chữ đè lên ảnh (anh dặn 19/12: chữ trên ảnh khó đọc).
   - ẢNH: chọn 3 ảnh trong `anh_tot` (mỗi mục có `file` và `loai`: song, song_nui, nui, ruong, trau_ruong, sen, ho, tra, mua, rung_la, den_long, hoang_hon, vinh_suong, lang, nguoi, chim), không dùng trong 10 video gần nhất; 3 ảnh phải KHÁC `loai` nhau (anh dặn ảnh đa dạng), và loại ảnh mở đầu khác video liền trước; ưu tiên ảnh hợp nội dung từng cảnh (vd chuyện tiền bạc/công việc: mưa, trà, đèn lồng; buông bỏ: sông, hoàng hôn); ảnh 1 hợp câu mở, ảnh 2 hợp phần soi tâm, ảnh 3 hợp phần thực hành (sông nước, núi, ruộng, sen…). Lấy `tac_gia`, `giay_phep` từ `fbanh/kho/danh_sach.json`.
   - LỜI KẾT `cta` 0–3: khác lần gần nhất.
4. Viết `kich_ban.json` (mẫu trong `mau_kich_ban.json`):
   - Chủ đề: theo 4 trụ cột brief Bè Gỗ (Phật pháp ứng dụng; soi chiếu thói quen tâm lý; bài học giữa dòng đời: tiền bạc, công việc, gia đình, tình cảm, đối nhân xử thế; thực hành chuyển hoá). Không trùng `chu_de_da_dung`. Gần dịp lễ Tết thì có thể chọn chủ đề hợp dịp.
   - `mo`: 1 câu mở gây tò mò, đời thường, ≤ 70 ký tự.
   - `chuyen`: 2–3 câu kể tình huống thật, mỗi câu ≤ 150 ký tự.
   - `bai_hoc`: ≤ 160 ký tự, sâu nhưng không giáo điều, không hù nghiệp báo, không mê tín, không xưng thầy.
   - `thuc_hanh`: 1 việc nhỏ làm được ngay hôm nay, ≤ 140 ký tự.
   - Không emoji trong kịch bản (font video không có emoji). Không ghi số bài.
   - `seed`: số ngẫu nhiên (đổi nhạc mỗi video).
5. Dựng: `python fbanh/_video/lam_video.py kich_ban.json <kiểu 0-4> /tmp/v.mp4` (~30 giây, ~30–60 giây máy chạy). Xem nhanh: trích 4 khung (`ffmpeg -ss 3 / 10 / 20 / 28`) và NHÌN: chữ không tràn, không đè, đọc rõ. Lỗi thì sửa kịch bản ngắn lại và dựng lại.
6. Chép video vào `fbanh/YYYY-MM/BGV-YYYYMMDD-<s|c>-<6 ký tự ngẫu nhiên>.mp4` (s = sáng, c = chiều), commit, push. Đợi ~90 giây, `curl -sI https://thaibinh.shop/fbanh/...mp4` phải 200 (chưa thì đợi thêm, tối đa 6 phút).
7. Đăng: Windsor `facebook_organic` action `create_reel`, account 478796995655051, `video_url` = link trên, `description` theo mẫu:
   ```
   <câu mở viết lại cho tự nhiên>

   <1–2 câu nói thêm về chủ đề>

   🌿 Thực hành: <thực hành>

   Bè Gỗ có bộ Thẻ Soi Tâm (48 câu hỏi, hành trình 60 ngày) để mình cùng nhau tu tập soi tâm mỗi ngày ở Góc Nhỏ. Nhắn tin page để nhận bộ thẻ nhé.

   📷 Ảnh: <tác giả 1>, <tác giả 2>, <tác giả 3> / Wikimedia Commons (<giấy phép>)
   #begotrensong #soitamsuaminh #phatphapungdung #<2 hashtag theo chủ đề>
   ```
   (Reel không hẹn giờ được nên đăng ngay lúc chạy.)
8. Cập nhật `video_state.json`: thêm vào `lich_su` {ngay, buoi, kieu, anh[3], cta, chu_de, video_url, post_id}, thêm chủ đề vào `chu_de_da_dung`; giữ `lich_su` 40 mục mới nhất. Commit, push.
9. Báo anh 1 dòng (tên chủ đề + kiểu giao diện) qua tin nhắn. Có lỗi không tự sửa được (Windsor hết hạn dùng thử/quyền, GitHub không đẩy được, video lỗi): không đăng dở, báo anh lỗi là gì.

## Nhạc
`nhac.py`: chỉ đệm êm + vài nốt piano nỉ thưa, có vang nhẹ, âm lượng nhỏ (anh dặn: nhạc nhẹ, êm dịu; KHÔNG inh ỏi, KHÔNG cồng chiêng, không chói). Không thêm chuông/cồng/tiếng kim loại.

## 5 kiểu giao diện (lam_video.py, KIEU) — anh bỏ 5 kiểu chữ đè ảnh (19/12)
0 Giấy kraft · 1 Khung tròn · 2 Polaroid · 3 Ô cửa sổ · 4 Trang sổ. Cảnh cuối luôn là thẻ mời mua Thẻ Soi Tâm (logo gốc, nền be, nút "Nhắn tin page để nhận bộ thẻ").

## Lưu ý
- Windsor đang dùng thử (hết khoảng giữa tháng 1/2027). Facebook cho tối đa 30 bài/ngày qua API.
- Ảnh đẹp hơn: anh có thể nhờ Mi (ChatGPT) làm ảnh, đưa vào `fbanh/kho/bego_mi/` rồi thêm vào `anh_tot` (ghi tac_gia "Bè Gỗ", giay_phep "").
