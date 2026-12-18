# Máy đăng bài Bè Gỗ + Tử Vi Trần Gia (Lumy, 18/12/2026)

Anh Trần Anh đã DUYỆT tự đăng, KHÔNG cần duyệt từng bài (18/12/2026 11:38). Mỗi page 6 bài/ngày, đến hết 2027-01-12.

## Mỗi lần chạy
1. Clone repo này. Đọc state.json. Tải font: Be Vietnam Pro (Regular/Medium/SemiBold) từ raw.githubusercontent.com/google/fonts/main/ofl/bevietnampro/ vào ~/.fonts (sửa BVP trong bego_card.py nếu đường dẫn khác). Lora có sẵn ở /usr/share/fonts/truetype/google-fonts/.
2. Gọi Windsor facebook_organic_list_scheduled_posts cho 2 page để biết ngày nào đã đủ 6 bài. Mục tiêu: luôn có sẵn lịch cho HÔM NAY + 2 NGÀY TỚI (giờ VN), không vượt "ket_thuc".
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
