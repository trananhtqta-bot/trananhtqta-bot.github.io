# Video 8h và 20h cho 3 page: Bè Gỗ, Tử Vi, Nhà đất [Lumy]
Anh Trần Anh chốt 22:08 ngày 24/12/2026: không cần anh duyệt nữa, có lỗi mới nhắn. Mỗi page 2 video/ngày.
Sáng 25/12 anh chốt thêm: Bè Gỗ để anh nhờ Mi vẽ ảnh, Lumy dựng ở cuộc chat riêng. Việc tự chạy hằng ngày chỉ làm Tử Vi và Nhà đất.

## Số hiệu
| Page | id Facebook | TikTok (Buffer) | giờ TikTok |
|---|---|---|---|
| Bè Gỗ Trên Sông | 478796995655051 | 6adeffd82f1f5ed648d5cb02 | 8h15, 20h15 |
| Tử Vi - Kinh Dịch - Trần Gia | 1422997534235423 | 6b2b695801be4a856cc2780e | 8h15, 20h15 |
| Nhà Đất Trần Anh | 899162226820907 | 6b2b695801be4a856cc2780e | 8h45, 20h45 |

Buffer organizationId 6acefc590d5449251e967771. KHÔNG nhầm với page Trân Trân 558854310879803 (tên cũ cũng là Nhà Đất Trần Anh).
Bài 11h, 14h Bè Gỗ và 9h Tử Vi là của việc khác: không đụng.

## Cài đặt
1. Chép cả thư mục này ra ngoài repo, vd /home/claude/v/w, làm việc ở đó.
2. pip install --break-system-packages "vieneu==3.9.0" "tokenizers<0.23" faster-whisper soundfile opencv-python-headless pillow numpy scipy. Lỗi "External data path escapes" thì thay symlink trong ~/.cache/huggingface/hub/*/snapshots bằng hardlink.
3. Tải từ Google Drive (KHÔNG đưa file giọng lên repo): GIONG_ANH_A_mau.wav fileId 1umCJ7__FlQePhrFJ2NyV1riOEnMHQhiu; GIONG_CHI_mau.wav fileId 1qs4DJLb8OiaF748x2MoB-g-bD7B36wDv. Đặt cạnh các file py.
4. Kho hình, giải nén vào /home/claude/v/kho: 1R2GqMnQCtrzl4eVhUrD1ImYZt2CTgeGc (12 con giáp), 1pUDmt_uM600xNyur9TDPEtEMQYJeCug6, 19cF1BbJ_mW_YQ--bCbsDYF6wXois9nAU, 1jmWQJ9J1gglj-ETrYc3CYEnQWvHwK0Cc (cảnh nền, gia đình, cảm xúc nam nữ, đồ vật).

## Dựng một video
1. Thêm vào loi_all.py: V["tên"]=("A" giọng anh | "C" giọng chị, [(cảnh, lời đọc, phụ đề hoặc None), ...]).
2. Ghi l_ten.txt mỗi dòng một lời; python3 doc_giong_anh.py (hoặc doc_giong_chi.py) l_ten.txt gA_ten.mp3
3. Câu khớp dưới 0.85: python3 lai4.py ten 0 3 (số thứ tự từ 0) đọc lại nhiều lượt. Vẫn kém thì viết lại câu cho dễ đọc. Noel viết "Nô en".
4. Viết ten.py theo mẫu: bg3, bg4 (camera, tỉ số), tv4, tv5, tv6, tv7, tv8, tv9 (xếp hạng), nd3, nd4, nd5, nd6, nd7, nd8 (bản đồ, sổ, bản vẽ, giấy ký, cánh cửa). python3 ten.py x ra lưới khung hình x_ten.jpg, phải NHÌN. Đạt thì python3 ten.py xuất mp4.
   Câu mở đầu nghe "giáp" ra "sáp" thì dùng lai5.py: python3 lai5.py ten so_cau "từ khoá" ["lời thay thế"] (chấm bằng máy nghe medium). "Ba con giáp này, ..." đọc rõ hơn "Ba con giáp, ...". ng.py file.mp4 nghe lại cả video bằng máy medium.
   lai6.py (28/12) thay lai5: nạp máy một lần cho nhiều câu, từ khoá khớp trọn từ ("tuổi ngọ" không nhầm "tuổi ngọt"). python3 lai6.py ten "so_cau|tu1,tu2|lời thay thế" ... Đừng chạy cùng lúc hai việc đọc giọng, thiếu bộ nhớ là bị ngắt. Giọng chị đọc "Sửu" máy nghe ra "xỉu", viết "Hạng nhất là con trâu, tuổi Sửu" cho rõ; "bát đĩa" hay bị nghe sai, dùng "rửa bát".
5. python3 kt.py ten: nghe lại và đo âm. Máy hay tự bịa câu "subscribe" ở cuối, bỏ qua.
bg3, bg4 cần ảnh a25/ của Mi, không có trong này: chỉ đọc để học cách viết.

## Nội dung
**Bè Gỗ** (giọng anh, 65 đến 90 giây, anh chốt 28/12/2026: dài hơn 1 phút). Ăn khách: camera an ninh, màn hình điện thoại, có giờ chạy, vào thẳng cảnh nhà ai cũng gặp ngay giây đầu, có cú lật, dạy bằng câu chuyện. Kể ví von chậm thì người ta lướt. Bám Phật pháp nguyên thủy và tinh thần Thích Nhất Hạnh, không mê tín, không xưng thầy; trích kinh phải tra nguồn. Không có ảnh Mi thì dùng nhân vật trong kho và vẽ bằng code. Kết: logo BÈ GỖ TRÊN SÔNG, Soi tâm · Sửa mình. Bài viết có một dòng ý cùng Bè Gỗ và mọi người mỗi ngày một tấm thẻ soi tâm sửa mình, không lộ bán hàng. Hashtag #BeGoTrenSong #SoiTamSuaMinh.
**Tử Vi** (giọng chị, 28 đến 36 giây). Xếp hạng 3 → 1 hoặc gây tò mò; chủ đề tâm linh, tiền, tình yêu; bỏ chuyện ai cũng biết. Hiện bóng hình dấu hỏi trước rồi mới lộ con giáp, phụ đề cũng chờ lúc lộ. Luân phiên con giáp cho đều. Khung, màu, cách bày KHÁC hẳn hôm trước. Không doạ, không hứa hẹn. Tránh trùng video phong thuỷ 9h. Bài viết: hạng, tuổi, năm sinh, một câu hỏi, "Xem lá số riêng: Zalo 0348 978 862." và "Theo quan niệm dân gian, mang tính tham khảo."
**Nhà đất** (giọng anh, 35 đến 48 giây). Mở bằng câu đố hoặc tình huống, vẽ bằng code. Pháp lý, thuế phí phải tra nguồn mới, nói chừng mực, không bịa giá, không bịa tin bán. Kết 0348 978 862.
Chung: chữ chạy theo lời, nhạc nền nhẹ. Bài viết chỉ hỏi tự nhiên, KHÔNG xin bình luận, tag, chia sẻ. Không dùng nhân vật có bản quyền, không dùng ảnh người thật.

## Dọn chỗ (anh duyệt 24/12/2026)
hẹn xong, bài đã hiện trong facebook_organic_list_scheduled_posts, và (nếu có TikTok) Buffer đã nhận bài thì git rm file mp4 đó luôn trong lần chạy này, không đợi 3 ngày. Facebook và Buffer giữ bản riêng (đã thử 25/12/2026: gỡ file trước giờ đăng, video vẫn lên đủ). Bài chưa hiện trong lịch thì giữ file. Chỉ gỡ file của chính page mình; file PTV do việc "TikTok phong thuỷ" lo. Chỉ file BGV-*-08h/20h, TVV-*, NDV-*.

## YouTube kênh Bè Gỗ (máy đăng riêng, chạy từ 25/12/2026)
Sau khi đẩy mp4 Bè Gỗ lên repo và hẹn page, thêm một mục vào `fbanh/_youtube/hang_doi.json` (ma, kenh "be_go", file, tieu_de tối đa 100 ký tự, mo_ta, the, gio cùng giờ page dạng 2026-12-26T08:00:00+07:00, che_do "public") rồi push. GitHub tự tải lên và hẹn giờ, 1 phút sau xem `trang_thai.json` (loi phải rỗng) và `da_dang.json` (len_luc là giờ UTC). `ma` không được trùng. Không gỡ mp4 trước khi có trong da_dang. Khoá nằm trong GitHub Secrets, không in ra, không ghi vào file. Kênh "Thái Bình Video" là của phim, không đụng.

Mỗi mục trong hang_doi.json thêm: `tom` (1 đến 2 câu, hiện trên web), `bia_giay` (giây nào lấy làm ảnh bìa, mặc định 3), `ma` dạng `bg-YYYYMMDD-HH` theo giờ lên page. Tiêu đề kiểu "Tên chuyện | Chủ đề người ta hay tìm". Mô tả chép khung của các mục có sẵn (link Bến Bè Gỗ, page, TikTok, ghi có dùng AI). `file` có thể là link raw GitHub theo commit cũ nếu mp4 đã gỡ. File đã có trong da_dang.json thì gỡ khỏi fbanh được.
Đăng xong máy tự ghi video.json và ảnh bìa; mục Video trên web (thaibinh.shop/gocnho/xemvideo/, repo gocnho, thư mục xemvideo) tự hiện video mới đúng giờ, dựng lại lúc khoảng 8h19 và 20h19. Kênh mới (Tử Vi): thêm vào kenh.json của máy đăng; web đã có sẵn mục tu_vi. Mục này khác Xem phim (xemphim), không trộn.
Khoá hiện chỉ có quyền đăng và đọc, không sửa được mô tả kênh hay video đã đăng.

Kênh YouTube Tử Vi Kinh Dịch Phong Thủy Trần Gia (tu_vi) nhận TVV, PTV, NDV; kênh Video Thái Bình (tong_hop, khác kênh phim Thái Bình Video) nhận VTV, TTT, ULV (anh chốt 12h06 25/12/2026). Gom bằng `fbanh/_youtube/gom.py` (đọc phần đầu file). Các việc làm video không phải tự thêm vào hang_doi.json, trừ Bè Gỗ.

Kênh mới bị YouTube giới hạn khoảng 10 video/ngày/kênh. Hết lượt thì trang_thai.json có mục `cho`, máy tự đăng tiếp ở lần chạy sau (3 giờ một lần), bài sắp tới giờ được ưu tiên. Không phải lỗi. File TVV-20261224-s-... là bản "Không có 30 Tết" anh đã bỏ, không đăng.
