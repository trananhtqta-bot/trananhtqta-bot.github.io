# Phim ngắn nhiều tập, page Thái Bình [Lumy]
Anh Trần Anh chốt 13:08 ngày 25/12/2026: mỗi ngày 4 tập, mỗi bộ 12 tập, tròn 3 ngày hết một bộ. Giờ đăng 8h, 14h, 20h, 21h. Đăng đồng bộ: page Facebook "Thái Bình" (1592493080604476), YouTube "Thái Bình Video" (kênh `phim` của máy đăng), web Xem phim. Không cần duyệt, lỗi mới nhắn anh. TikTok (anh chốt 26/12/2026): kênh thaibinh17.shop, xem mục Đăng, số 5.
Nick Facebook cá nhân của anh: không đụng.

## Quy tắc của anh
1. Chữ "thaibinh.shop" trên hình suốt phim (shot.py tự vẽ, cao y=184; đừng đặt chữ hay biển hiệu nào ở vùng y 90 đến 215).
2. Tên, hình gắn với Thái Bình (chùa Keo, biển Đồng Châu, bánh cáy, đồng lúa, sông Trà Lý, chợ, làng nghề...), nhưng tên người, công ty, địa chỉ là bịa. Không dùng chữ "Góc Nhỏ".
3. Mô tả có link https://thaibinh.shop, ghi truyện hư cấu, hình và giọng đọc tạo bằng AI. Không dành cho trẻ em, khai có dùng AI (máy đăng tự khai).
4. Mỗi phim một danh sách phát, tập 1 đứng đầu (máy YouTube tự tạo và tự xếp).
5. Không ai có thật, không tên thương hiệu, không nhân vật có bản quyền, không chép cốt truyện phim đang có. Không máu me, không cảnh tự hại, không cảnh nóng, không hành hạ trẻ em.

## Viết phim
- Ngày 1 của bộ: viết dàn ý đủ 12 tập trước (mỗi tập: mở bằng gì, lật gì, treo gì; ai giấu gì; manh mối gài tập mấy, trả tập mấy), lưu `phim/<ma>/DAN_Y.md`. Xoay thể loại, không trùng 3 bộ gần nhất: phá án, trùng sinh báo ứng, gia đình thừa kế, chuyện làng quê bí ẩn, công sở, tình cảm éo le, khoa học giả tưởng gần gũi, hài lật kèo...
- Tập 1 phải bắt người ta trong 3 giây đầu: một cảnh ngược đời, câu đầu dưới 12 chữ, không giới thiệu. Mỗi 8 đến 12 giây có một điều mới. Cuối tập treo đúng lúc căng, câu hỏi 2 lựa chọn. Tập 4, 8 có cú lật lớn. Tập 12 giải hết điều đã treo, để ngỏ đúng một câu.
- Câu ngắn, lời nói đời thường miền Bắc, không văn vẻ, không giảng đạo lý. Logic phải chặt: kiểm lại tuổi, ngày, ai biết gì lúc nào. Việc pháp lý, y tế nói chừng mực.
- Mỗi tập 20 đến 24 câu, dài 75 đến 100 giây.
- Mỗi bộ phải KHÁC HẲN bộ trước về mặt người, màu, bối cảnh: vẽ nhân vật mới (tóc, áo, tuổi, dáng) và ít nhất 4 bối cảnh mới trong phim.js, không dùng lại nguyên nhân vật Hạ, Khải, bà Lệ, ông Nghĩa.

## Bộ dựng
`bo/` khung chung; `mau_pin/ep2..ep10.js` mẫu cách viết tập (đọc kỹ ep7 và ep10); `bo_kinhdi/` khung tối, rùng rợn (đường dẫn, cách chạy ở DOC_TRUOC.md trong đó; loi.py, tapN.js là mẫu); `phim/<ma>/` là phim đang làm (phim.js, giong.json, epN.js, DAN_Y.md, THOAI.md).
Cài: `mkdir -p /home/claude/phim && cp bo/* phim/<ma>/* /home/claude/phim/` (đường dẫn này cố định trong mã). pip install --break-system-packages "vieneu==3.9.0" "tokenizers<0.23" soundfile faster-whisper scipy pillow playwright. HF_HUB_DISABLE_XET=1. Lỗi "External data path escapes": thay symlink trong ~/.cache/huggingface/hub/*/snapshots bằng hardlink. Cần chữ Montserrat (fc-list | grep -i montserrat; thiếu thì lấy qua npm @fontsource/montserrat, cài bản 700 và 900 có tiếng Việt vào ~/.fonts).
Giọng mẫu trên Google Drive, KHÔNG đưa lên repo: anh 1umCJ7__FlQePhrFJ2NyV1riOEnMHQhiu lưu ANH.wav, chị 1qs4DJLb8OiaF748x2MoB-g-bD7B36wDv lưu CHI.wav, đặt ở /home/claude/phim. Lời kể (R) luôn giọng anh, nữ chính giọng chị. Vai khác VieNeu có sẵn: Hải Đăng, Phạm Tuyên, Thanh Bình, Quốc Tuấn (nam); Trúc Ly, Ngọc Linh, Đoan Trang, Quỳnh Anh (nữ).
Nhạc và tiếng động do mixa.py tự tạo, không dùng nhạc ngoài.

phim.js (mỗi bộ một file, nạp sau pin2.js): `globalThis.TENPHIM='TÊN PHIM'` (hiện trên đầu hình); `globalThis.GOC=(x,y,t,i)=>{...}` nếu muốn biểu tượng nhỏ góc thanh tên; nhân vật mới (hàm (x,y,s,o)); `Object.assign(CH,{...})` gán chữ cái vai với hàm vẽ; `for(const k in TEN)delete TEN[k];Object.assign(TEN,{H:['TÊN','#màu']})` tên hiện khi nói; `Object.assign(BG,{...})` bối cảnh mới.
giong.json: {"R":["ANH",1.0],"H":["CHI",0.98],"K":["Hải Đăng",1.03]}.
epN.js: `let EPN=N; EP=[ [vai, lời, giây nghỉ, nhạc, ()=>cảnh, 'tiếng động'], ... ]`. Dòng cuối là câu hỏi: vai R, nghỉ khoảng 3.4, nhạc 'e', cảnh END(...). Nhạc t căng, d tối, s buồn, w ấm, h vui, q lặng. Mã tiếng động xem hàm fxs trong mixa.py. Hàm dựng cảnh S1, S2, PR, DTA, HK, NH, END ở cuối pin2.js.

Làm tập N:
1. node gen.js N ; ./doc.sh N (đọc giọng, dòng nào khớp dưới 0.85 thì xoá w/eN/số.wav chạy lại, vẫn kém thì viết lại câu).
2. python3 ghep.py N ; python3 shot.py k N ra lưới w/s0.jpg, w/s1.jpg... mở ra NHÌN từng cảnh: chữ không tràn, không đè mặt, không đè thaibinh.shop, đúng chính tả, đúng nhân vật, tay và đồ vật không lơ lửng.
3. ./lam.sh N ra ra/tap-N.mp4 (khoảng 3 phút). python3 kiem.py ra/tap-N.mp4 phải ĐẠT (Cloudflare từ chối file trên 25MB và hỏng cả web, nên tối đa 22MB). Trích vài khung cuối cùng nhìn lại.

## Đăng
Tên file trên repo: `fbanh/YYYY-MM/PHIM-<ma>-NN.mp4`. Commit, push, đợi https://thaibinh.shop/... trả 200.
1. **Page**: facebook_organic_create_video_post, account 1592493080604476, LUÔN có scheduled_publish_time (8h=01:00Z, 14h=07:00Z, 20h=13:00Z, 21h=14:00Z). title "Tên phim - Tập N: tên tập". description theo khung:
   TÊN PHIM · Tập N/12: tên tập / (dòng trống) / 2 câu móc / (trống) / câu hỏi "1 là..., 2 là...?" / (trống) / Bấm #TenPhim để xem đủ các tập. Phim mới ở https://thaibinh.shop / Truyện hư cấu, hình và giọng đọc tạo bằng AI. / (trống) / #TenPhim #phimngan và 2 hashtag thể loại. Hashtag tên phim thay cho album vì công cụ không tạo được danh sách phát trên page.
2. **YouTube**: viết bai.json, chạy `python3 fbanh/_phim/xep.py bai.json` (đọc đầu file), commit, push. Mô tả YouTube: móc, câu hỏi, link https://thaibinh.shop/gocnho/xemphim/<mã web>/, dòng truyện hư cấu và AI, hashtag. Vài phút sau pull, xem fbanh/_youtube/trang_thai.json: báo "chưa có khoá YT_REFRESH_PHIM" nghĩa là anh chưa dán mã, tập nằm chờ, không phải lỗi mới, không nhắc anh mỗi ngày.
3. **Web** (repo gocnho): ngày 1 thêm phim vào ĐẦU xemphim/phim.json theo mẫu có sẵn, đủ 12 tập, mã YouTube để "", "ds":"", kèm bia.jpg (2:3, khoảng 720x1080, có tên phim), og.jpg (1200x630), t1..t12.jpg (cắt từ phim; tập chưa làm thì dùng ảnh bìa, ngày sau thay). Tập chưa làm không để lộ tên tập có kết cục, ghi "Tập N". Ngày sau sửa tên tập cho đúng. Chạy node xemphim/tools/dung.mjs, commit, push. Mã YouTube và danh sách phát web tự điền sau khi tập lên.
4. Bài đã hiện trong danh sách hẹn của page và đã vào hang_doi.json (xep.py ghi link theo commit) thì git rm file PHIM-*.mp4 ngay trong lần chạy.
5. **TikTok thaibinh17.shop** (Buffer org 6acefc590d5449251e967771, kênh 6b2f110801be4a856cfeb5cb): làm TRƯỚC khi git rm mp4. upload_asset bằng link mp4 (link raw theo commit cũng được), create_post schedulingType automatic, mode customScheduled, dueAt 08:20, 14:15, 20:15, 21:15 +07:00 cùng ngày với page, metadata tiktok isAiGenerated true. Lời: "Tên phim | Tập N/12: tên tập", 1 đến 2 câu móc, câu hỏi 1/2, "Truyện hư cấu.", hashtag tên phim + #phimngan + 2 thể loại, KHÔNG để link. Không dùng shareNow. Khung 11:20 và 17:20 là của việc "Gom video các page lên YouTube" (video tổng hợp), không đụng. Kênh giữ tối đa 10 bài chờ. TikTok chưa cho công cụ tạo danh sách phát, dùng hashtag tên phim.
