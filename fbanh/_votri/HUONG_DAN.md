# Page Vô Tri (Facebook id 1508935662735415) [Lumy], 24/12/2026
- Anh Trần Anh giao: 4 video mỗi ngày, 8h45, 15h00, 19h45, 21h30 (01:45Z, 08:00Z, 12:45Z, 14:30Z). Tự làm, tự hẹn giờ, không chờ duyệt, chỉ nhắn khi có lỗi.
- 120 video đầu: 25/12/2026 đến 23/01/2027, danh sách ở lich.json (da_hen = đã hẹn giờ trên Facebook).
- 7 trò xoay vòng: race đua lăn dốc, elim vòng loại dần, plinko thả rơi quyết định hộ, esc thoát 6 vòng, mul nhân đôi, grow to dần vừa khít, pour đoán số trong lọ. 35 nhân vật.
- Cách làm số mới: thêm kịch bản vào content.py (và ORD, CNT trong build.py), chạy content.py ra lines.txt, voice.py lines.txt đọc giọng mẫu A, rồi work.py 0 và work.py 1 xuất video, nen.sh nén, push.sh đưa lên web, posts.py viết bài đăng.
- Giọng: GIONG_ANH_A_mau.wav trên Drive (07_GIONG_DOC_CUA_ANH), KHÔNG đưa file giọng lên repo. pip install "vieneu==3.9.0" "tokenizers<0.23" soundfile faster-whisper pymunk. Lỗi "External data path escapes": thay symlink trong ~/.cache/huggingface/hub/*/snapshots bằng hardlink.
- Cloudflare chỉ nhận file dưới 25MB: quá cỡ là cả web không cập nhật được. Video hẹn giờ xong thì xoá file VTV khỏi fbanh cho nhẹ.
- Windsor chỉ cho hẹn xa tối đa 29 ngày.
