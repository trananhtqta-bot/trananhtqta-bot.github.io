# VIDEO PAGE TÂM LINH: HƯỚNG DẪN LÀM MỖI NGÀY [Lumy]
Page: "Mình Là Ci" (có thể đổi tên thành U Linh Việt), id 279454648582413. 4 video/ngày: 8h, 11h, 14h, 20h.
Anh chốt 24/12/2026: KHÔNG cần duyệt, cứ làm và đăng; chỉ báo anh khi có lỗi.

## Nội dung
- "Tâm linh" = linh hồn, cõi âm, thần linh, ma quái, tục lạ của người Việt và các dân tộc. KHÔNG phải bài Phật pháp, tu tâm (page Bè Gỗ lo).
- 3 giây đầu phải lạ nhất, vào thẳng, không chào. 3 đến 10 giây: thả câu hỏi. Cứ 10 đến 15 giây hé thêm một chi tiết. Gần cuối mới lộ lời giải. Câu chót là câu hỏi mời bình luận.
- Dài 60 đến 75 giây, 16 đến 20 câu ngắn. Tên dân tộc và tên tục nói ở câu 4 hoặc 5.
- MỖI CHUYỆN PHẢI TRA NGUỒN (báo chính thống, tạp chí, sách). Chi tiết không thấy trong nguồn thì bỏ, không bịa. Tranh cãi thì nói "có nơi", "tương truyền", "theo sử thi". Câu mở giật mình nhưng phải có thật trong chuyện.
- Không gán ma lai, ma gà, bùa ngải cho vùng, họ, nhà nào. Không chế giễu, không vẽ dân tộc như người man rợ. Không nhận cúng, giải hạn, gọi hồn, không doạ để bán hàng. Không máu me, không cách tự hại, không trẻ em bị hại tả kỹ. Truyện cổ kể bằng lời mình, không chép bản dịch.
- 4 chuyện một ngày phải khác kiểu nhau và khác dân tộc nhau. Chuyện rợn nhất để 20h. Không trùng state.json (da_lam).

## Bộ dựng (đã chạy thử, dùng lại)
Chép cả thư mục này ra thư mục làm việc, ví dụ /home/claude/ul. Giọng anh KHÔNG để trong repo vì repo công khai: tải từ Drive hai file GIONG_ANH_A_mau.wav (id 1umCJ7__FlQePhrFJ2NyV1riOEnMHQhiu) và doc_giong_anh.py (id 16DkkIev0iXF7CUpZqwXDrKJSyr4ZRQ6A) vào cùng chỗ. Tuyệt đối không đẩy file giọng lên repo.
1. bash cai_dat.sh  (cài thư viện, tự sửa lỗi "External data path escapes model directory"). Phải ra GIONG OK. Không chạy được thì báo anh, KHÔNG đổi giọng khác.
2. Mỗi chuyện một thư mục <ten>: loi.txt (mỗi dòng một câu).
3. python3 doc_giong_anh.py <ten>/loi.txt <ten>/ra.mp3  (khoảng 4 phút; chạy nền nếu nhiều chuyện). Dòng CẦN NGHE LẠI: đổi cách viết rồi chạy lại.
   Tránh: "đẽo" (nghe thành từ bậy, dùng "tạc"), "chàng" (nghe thành "chẳng", dùng tên riêng hoặc "anh ta").
4. python3 cut.py <ten> 3:.7 6:.6  (cắt lặng; số là giây nghỉ sau câu đó) ra t.json, voice.f32.
5. <ten>/s.js: vẽ cảnh. Đọc lib.js, core.js và 3 mẫu trong mau/ (ds, dao, mong) trước. TABLE = [[tên cảnh, câu bắt đầu, (câu mốc A)]...], 14 đến 17 cảnh, mỗi cảnh 2,5 đến 6 giây; SCN[tên](t,d,A); key('từ cần tô vàng'); title() cho cảnh giới thiệu.
   Có sẵn: person, walk, ghost, horse (mẫu ds), lamp, fire, moon, sun, fog, tree, karst, mount, nhamo, statue, mound, tube, drawScroll, eyes, rays, coat (mẫu mong)...
   Màu riêng cho từng chuyện. Chủ thể ở nửa trên, đất khoảng y=1250; chữ nằm y=1430 đến 1560, đừng để chi tiết quan trọng ở đó. Tránh màu lửa cộng sáng thành vàng xanh. Mỗi video phải có 2, 3 hình lạ làm người ta dừng lại (mặt cắt lòng đất, bóng trên tường, hồn bốc lên).
6. ST=<ten> python3 shot.py still ten_canh:0.6 ...  rồi GHÉP LẠI VÀ NHÌN đủ mọi cảnh: chữ không đè, tay chân không gãy, không trông buồn cười. Sửa xong mới dựng.
7. bash dung.sh <ten>  (khoảng 5 phút, chạy nền, mỗi lúc một video).
8. <ten>/mix.json {"nhac":"ds|dao|mong"} chọn bộ hợp âm; <ten>/sfx.py tiếng động theo cảnh (sc(k) = [đầu, cuối] cảnh thứ k). Nhạc êm, KHÔNG cồng chiêng ồn ào.
   python3 mix.py <ten> <ten>.mp4
9. Trích khung hình cả video ra nhìn, và nghe lại bằng faster-whisper xem lời rõ không.
10. bash nen.sh <ten>.mp4 fbanh/YYYY-MM/ULV-YYYYMMDD-08h-xxxxxx.mp4  (xxxxxx ngẫu nhiên)

## Đăng
- Đẩy lên repo (git pull --rebase trước), đợi https://thaibinh.shop/fbanh/... trả 200.
- Windsor.ai for Social Media: facebook_organic_list_scheduled_posts trước để không trùng khung giờ; facebook_organic_create_video_post LUÔN có scheduled_publish_time. 8h=01:00Z, 11h=04:00Z, 14h=07:00Z, 20h=13:00Z của ngày đăng. Thiếu giờ là đăng ngay: cấm.
- Danh sách hẹn cập nhật chậm 2 đến 3 phút. Trống thì ĐỢI rồi xem lại, đừng hẹn lần hai.
- Bài viết: 2 đến 4 câu ngắn gợi tò mò, không kể hết chuyện, một câu hỏi, 3 đến 5 hashtag có #tamlinh.
- Dọn chỗ (anh duyệt 24/12/2026): hẹn xong, bài đã hiện trong facebook_organic_list_scheduled_posts, và (nếu có TikTok) Buffer đã nhận bài thì git rm file mp4 đó luôn trong lần chạy này, không đợi 3 ngày. Facebook và Buffer giữ bản riêng (đã thử 25/12/2026: gỡ file trước giờ đăng, video vẫn lên đủ). Bài chưa hiện trong lịch thì giữ file. Chỉ gỡ file của chính page mình; file PTV do việc "TikTok phong thuỷ" lo. Chỉ file ULV-*.mp4.
- Cập nhật state.json rồi commit, push.

## Học từ số liệu
Mỗi ngày xem lượt xem các video cũ của page (get_fields rồi get_data). Ghi vào state.json (so_lieu). Kiểu nào hơn hẳn thì làm nhiều hơn kiểu đó.

## Kinh nghiệm phiên 24/12/2026 (làm 4 video mất khoảng 2 giờ)
- Máy có 8 GB: CHỈ chạy một tiến trình đọc giọng mỗi lúc. Chạy hai là bị tắt giữa chừng. Đọc giọng chạy cùng dung.sh thì được.
- python3 luu_tung_cau.py tạo doc2.py: lưu từng câu, bị ngắt chạy lại đọc tiếp. Dùng doc2.py thay doc_giong_anh.py, nhớ PYTHONHASHSEED=0.
- Câu hỏng: đọc lại riêng các câu đó ở thư mục khác rồi python3 va.py <ten> <ten_sua> 11:3="chữ hiện" 12:4. Dùng khi chữ hiện khác chữ đọc (Kút phải viết "cút" cho giọng đọc đúng).
- Máy nghe nhầm tr/ch, r/d, thanh hỏi/ngã là thường. Chỉ đọc lại khi khớp dưới 0,75 hoặc sai hẳn từ.
- bash nhin.sh <ten> 0.7 chụp mọi cảnh ghép thành nhin_1.jpg, nhin_2.jpg. bash xem.sh <ten> a1:0.02 a5:0.9 ... chụp vài cảnh thành x.jpg. python3 nghe.py <ten>.mp4 nghe lại.
- Vẽ xong s.js trước khi có giọng cũng được: tạo t.json tạm (0,27 giây mỗi chữ) để xem hình.
- Link thaibinh.shop ra 404 lâu: xem lượt "Deploy to Cloudflare" trong Actions. Một file trên 25 MB của bất kỳ page nào cũng làm hỏng cả lượt đưa lên. File mình luôn phải dưới 24 MB. File của page khác thì không sửa, chờ hoặc báo anh.
- Hình mẫu mới trong mau/: ca (cá voi, thuyền, biển, bộ xương), lo (áo cỏ, mặt nạ, trống đồng), pa (than hồng, lửa không củi), ch (hộp klong, bia Kút, tháp Chăm, đồi cát).

## Kinh nghiệm phiên 25/12/2026 (làm cho 27/12, 4 video mất khoảng 1 giờ)
- Hình mẫu mới trong mau/: qt (vách đá, quan tài thuyền, cung tên, cửa hang), th (thầy Then ngồi đàn tính, nhạc xóc, thuyền nhiều người chèo, đoàn binh mã cầm cờ, cung trời), mt (ngọn lửa ma trơi, bãi tha ma, mặt cắt lòng đất, bong bóng tia sét), mu (trứng nứt, đôi chim, cây si, trâu bò, thầy mo).
- Tạo lớp có lỗ (destination-out): đặt fillStyle đặc trước khi khoét, không thì lỗ bị mờ.
- mix.py, nen.sh và nghe.py chạy cùng dung.sh dễ quá 10 phút: tách ra từng lệnh.
- key() so từ đã bỏ dấu câu, đừng để dấu chấm phẩy trong key.

## Kinh nghiệm phiên 26/12/2026 (làm cho 28/12, 4 video mất khoảng 1 giờ)
- CẤM đẩy file từ 25 MB trở lên: bản 26 MB đã làm nghẽn cả lượt đưa lên web. nen.sh nay để 2200k, ra khoảng 23 đến 24,6 MB cho video 75 đến 82 giây. Luôn xem dung lượng trước khi git add.
- chung.js: hàm dùng chung (sea, non, incense, rain, cattle, qm, big, trunks rừng thân thẳng, canopy tán lá, leaf, hand bàn tay, sit, dust). Viết cảnh vào <ten>/_s.js rồi cat chung.js <ten>/_s.js > <ten>/s.js.
- tam.py <ten>: tạo t.json tạm để xem hình khi chưa có giọng.
- Đừng đặt tên hàm là top (trùng tên của trình duyệt). ghost() chỉ vẽ được cỡ tối đa khoảng 11, muốn to hơn thì phóng bằng cam(). Lớp trunks phải kéo cao tới y=-220 kẻo lộ mép trên.
- Hình mẫu mới trong mau/: km (rừng ma, nến sáp ong, ba hồn, nắm lá), nt (hòn đá, miếu nhỏ, cây thốt nốt, ông lão hiền), hn (dây chăng, ta leo, nhà nấm, thần rừng, ma cỏ ma củi), tv (ngôi đền cháy, tướng giặc mũ sắt, Diêm Vương, quỷ, sông âm phủ, xe trong sương).
- Câu quá ngắn 4, 5 chữ máy đọc dễ sai ("Họ đang chặn ai?"): viết dài thêm vài chữ.

## Kinh nghiệm phiên 27/12/2026 (làm cho 29/12, 4 video mất khoảng 1 giờ)
- Phiên này repo có sẵn ở /home/claude/trananhtqta-bot.github.io và không có tool add_repo; git push origin main vẫn chạy.
- Hình mẫu mới trong mau/: lc (sọ trâu trên cọc, mộ, củ gừng, trâu hồn, khăn xếp), tt (hồn nhỏ h(), nhà sàn sanT, thanh củi cháy, áo, buộc chỉ), cd (chó đá cho(), cổng làng, tre, ruộng lúa, sổ Thiên tào), hau (phòng cửa sổ tròn, thuyền buồm ghe(), bão, Bà trên điện baT, thần mắt sáng, thần tai to).
- Người mặc áo màu tươi mà mặt cùng màu trông như ma đỏ: gọi da(j,s,mau) tô mặt và tay trước khi vẽ tóc, mũ.
- Khăn đội đầu có băng trắng trông như mũ công an, mũ đỏ trơn trông như mũ bảo hộ: dùng khăn quấn có sọc (kv trong tt, lc() trong lc).
- Ảnh cuộn cả video có khung đen thường là trúng lúc chuyển cảnh, dùng blackdetect kiểm lại.

## Kinh nghiệm phiên 28/12/2026 (làm cho 30/12, 4 video)
- Windsor đã về gói Free từ 28/12: get_data báo khoá vì có 15 tài khoản nối (gói Free chỉ 1), nên KHÔNG đọc được số liệu. Hẹn bài và xem danh sách hẹn vẫn chạy.
- e.js = chung.js cộng các hàm hay dùng (tinh, da, ghe, denL, river, panel, vong, sanT, thang, si, thaymo, bird, kv). Viết <ten>/_s.js rồi sh lam.sh <ten>. sfxh.py: hàm tiếng động chung, ghép đầu mỗi sfx.py.
- bash xuat.sh <ten> <file ra> <maxrate>: ghép nhạc rồi nén một mạch. Video 92 giây dùng 1850, khoảng 83 giây dùng 2000 để dưới 24 MB. Chạy nền bằng setsid nohup, lệnh quá 2 phút bị ngắt giữa chừng thì file ra bị cụt (kiểm thời lượng bằng ffprobe).
- export HF_HUB_OFFLINE=1 trước khi đọc giọng, không thì bị giới hạn tải chờ 100 giây.
- Chữ máy đọc sai: "mồng" thành "một" (viết "Vào ngày mùng năm"), "Brâu" viết "Bờ Râu", "Gươl" viết "Gươn", rồi dùng va.py để chữ hiện vẫn đúng.
- Đừng vẽ mặt có miệng lên đồ thờ, trông như hình vui: chỉ vẽ đôi mắt sáng. Dùng tay() (trong mau/tha) cho cánh tay thò từ mép vào, hand() trơn bị lộ khúc cụt.
- Người ngồi (sit): ghế cao khoảng 21 lần cỡ người so với bàn chân, xem ghe2 trong mau/ks.
- Hình mẫu mới trong mau/: cg (cây gạo hoa đỏ gao(), quan tài, cô gái áo tím nk(), cầu gỗ, lều dây leo, lính đầu trâu, lá bùa), ks (cành si nh(), nia gạo, người Mường nu() na(), thầy mo mo(), cụ già cu()), tha (chiêng chg(), hang đá, nhà rông, ghè rượu, thác nước, con ruồi), tr (quả trứng cắt vỏ và trào trung(), gà trống gatr(), nhà Gươl, già làng Cơ Tu ct(), ma quỷ quy()).
