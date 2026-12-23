> **23/12/2026 13:17, anh Trần Anh dừng bài ảnh tự động của Bè Gỗ Trên Sông và Tử Vi - Kinh Dịch - Trần Gia.** Máy này chỉ còn đăng Tam Toà Thánh Mẫu và Chúa Mẫu Phương Nam. Phần nói về 2 page kia bên dưới chỉ để tham khảo. [Lumy]

# Máy đăng bài Bè Gỗ + Tử Vi Trần Gia (Lumy, 18/12/2026)

> GHI CHÚ CỦA DU (19/12/2026 16:30) GỬI LU: anh giao Du lo VIDEO Bè Gỗ (2 Reel/ngày, 11:30 và 19:30, máy riêng ở fbanh/_video, HUONG_DAN_VIDEO.md). Lu không cần làm video Bè Gỗ nữa. Bài viết giảm còn 2 bài/ngày/page từ 21/12 (anh chốt) — đã sửa gio_bego, gio_tuvi trong state.json. Lịch 20/12 (6 bài/page) giữ nguyên, không xoá.

Anh Trần Anh đã DUYỆT tự đăng, KHÔNG cần duyệt từng bài (18/12/2026 11:38). TỪ 21/12/2026 (anh chốt 19/12 16:16): Bè Gỗ 2 bài/ngày (08:30, 21:00), Tử Vi 2 bài/ngày (07:30, 20:00) — theo gio_bego/gio_tuvi trong state.json (trước đó 6 bài/ngày); Tam Toà Thánh Mẫu 1 bài/ngày (17:00), Chúa Mẫu Phương Nam 1 bài/ngày (17:30) (anh chốt 18/12). Đến hết 2027-01-12.

## Mỗi lần chạy
1. Clone repo này. Đọc state.json. Tải font: Be Vietnam Pro (Regular/Medium/SemiBold) từ raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/ vào ~/.fonts (sửa BVP trong bego_card.py nếu đường dẫn khác). Lora có sẵn ở /usr/share/fonts/truetype/google-fonts/.
2. Gọi Windsor facebook_organic_list_scheduled_posts cho 2 page để biết ngày nào đã đủ số bài (= số khung giờ trong gio_bego / gio_tuvi). Mục tiêu: luôn có sẵn lịch cho HÔM NAY + 2 NGÀY TỚI (giờ VN), không vượt "ket_thuc".
3. Với mỗi ngày còn thiếu: viết bài, làm ảnh, đẩy ảnh lên fbanh/YYYY-MM/<MA>-<6 ký tự ngẫu nhiên>.jpg, đợi ~60s, curl kiểm tra https://thaibinh.shop/fbanh/... trả 200, rồi hẹn giờ bằng facebook_organic_create_photo_post, LUÔN có scheduled_publish_time (UTC = giờ VN - 7). Không bao giờ để trống thời gian.
4. Cập nhật state.json (bego_series_tiep, bego_da_dung, tuvi_da_dung, da_len_lich_den), commit, push.
5. Ghi một dòng nhật ký vào Drive FTMO_QUANT_LAB: NHAT_KY_THU_KY_bo_sung_YYYY-MM-DD_HHMM.md [Lumy] (giờ VN từ lệnh date) — chỉ khi có lỗi hoặc mỗi 3 ngày một lần.

## Bè Gỗ Trên Sông (đọc brief: Drive "Bè gỗ trên sông"/00_SYSTEM_BRIEF_BE_GO_TREN_SONG.md)
- Tiêu đề lấy lần lượt từ danh_sach_bai_90_176.txt (Drive, cùng thư mục), từ số bego_series_tiep. TUYỆT ĐỐI KHÔNG ghi số bài ở ảnh hay bài. Hết danh sách thì tự đặt chủ đề theo 4 trụ cột brief, không trùng bego_da_dung.
- Bài: dòng đầu VIẾT HOA; tình huống đời thường → nguyên nhân → bài học → "🌿 Thực hành: ..." → câu hỏi kết → hashtag (#begotrensong #soitamsuaminh #phatphapungdung + 2 cái theo chủ đề). Lời đời thường, không giáo điều, không hù nghiệp báo, không xưng thầy. 180–280 chữ.
- Ảnh: bego_card.card(out, kicker=<chủ đề ngắn, vd "Gia đình">, title, body (2–3 câu), action (1 câu)).
- Không bài bán hàng Thẻ Soi Tâm quá 1 bài/3 ngày, và nhẹ nhàng.

## Tử Vi - Kinh Dịch - Trần Gia
- Chọn chủ đề từ tuvi_goi_y chưa có trong tuvi_da_dung; được tự thêm chủ đề mới. Tối đa 1 bài bán hàng (Sổ Mệnh, mời nhắn tin page) mỗi ngày, đặt khung 21:30.
- Kiến thức phải đúng Tử Vi Đẩu Số; điều dân gian thì ghi "theo quan niệm dân gian". Không hù dọa, không phán chắc, không chẩn đoán bệnh, không hứa giàu/khỏi bệnh.
- Bài không bán hàng: cuối bài thêm "🔮 Lập lá số Tử Vi miễn phí: https://thaibinh.shop/gocnho/tuvi/" (bài Kinh Dịch dùng https://thaibinh.shop/gocnho/kinhdich/), dòng ngay dưới: "📞 Muốn xem chi tiết lá số của riêng mình, liên hệ Zalo: 0348978862". Bài bán hàng: "📩 Nhắn tin cho page hoặc Zalo 0348978862: ...". MỌI bài Tử Vi đều phải có số Zalo 0348978862 (anh yêu cầu 18/12/2026). Hashtag #tuvitrangia + 3–4 cái.
- Ảnh: tuvi_card.card(out, kicker="TỬ VI · KIẾN THỨC" / "TỬ VI · HỎI ĐÁP" / "KINH DỊCH" / "TỬ VI · NĂM 2027"..., title, body 2–3 câu).

## Lỗi thường gặp
- Ảnh 404: GitHub Pages chưa cập nhật, đợi thêm 60s.
- Windsor hết dùng thử (≈ 17/01/2027) hoặc báo lỗi quyền: dừng, ghi nhật ký, báo anh.

## KHO ẢNH THẬT (Wikimedia Commons) — fbanh/kho/
- Danh sách: fbanh/kho/danh_sach.json (file, chude: tamtoa/chuamau/bego, tieu_de, tac_gia, giay_phep, da_dung). Chọn ảnh hợp nội dung bài, ưu tiên da_dung=false; dùng xong đặt da_dung=true. Hết ảnh chưa dùng thì dùng lại ảnh cũ (khác ảnh dùng trong 7 ngày gần nhất).
- Khung: anh_that_card.card(out, page, anh=<file>, kicker, title, body, credit="Ảnh: <tac_gia> · <giay_phep>").
- BẮT BUỘC ghi tác giả trong bài, ngay trên hashtag: "📷 Ảnh: <tac_gia> / Wikimedia Commons, <giay_phep>".
- Muốn tải thêm ảnh: sửa fbanh/_may/tai_anh/yeu_cau.json (tăng "lan", thêm chu_de/từ khoá), push → GitHub Actions tự tải. Sau đó PHẢI xem ảnh và xoá ảnh lạc đề (bản đồ, ảnh nước ngoài, ca nhạc, ảnh AI, đền vua Hùng...) khỏi thư mục và danh_sach.json.

## Tam Toà Thánh Mẫu (1469021842959462) & Chúa Mẫu Phương Nam (1443278228869227)
- 1 bài/ngày/page. Luôn dùng ẢNH THẬT trong kho (tamtoa / chuamau). Không ảnh AI, không ảnh phương Tây.
- Tam Toà: tín ngưỡng thờ Mẫu Tam phủ, Tứ phủ miền Bắc. Chúa Mẫu: Bà Chúa Xứ, Linh Sơn Thánh Mẫu, Thiên Hậu, Thiên Y A Na, thờ Bà Nam Bộ.
- Viết như người kể chuyện văn hoá: đúng sử liệu, điều truyền thuyết thì ghi "tương truyền / theo dân gian". Không mê tín, không hứa linh ứng, không bán hàng (chưa có sản phẩm), không chê đền nào. 150–250 chữ, dòng đầu VIẾT HOA, câu hỏi kết, hashtag (#tamtoathanhmau hoặc #chuamauphuongnam + 3–4 cái).
- Chủ đề: tamtoa_goi_y / chuamau_goi_y trong state.json, không trùng *_da_dung.

## Bè Gỗ dùng ảnh thật
- Mỗi ngày 1 trong 2 bài Bè Gỗ dùng ảnh thật kho "bego" (sông nước, núi, ruộng, sen) bằng anh_that_card (page="bego") + ghi tác giả như trên. bài còn lại dùng bego_card (ảnh chữ).
