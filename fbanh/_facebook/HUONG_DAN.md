# Máy hẹn bài Facebook riêng [Lumy, 26/12/2026]
Thay Windsor (dùng thử dự kiến hết giữa tháng 1/2027). Cách dùng: đọc đầu file dang.py. Chạy: .github/workflows/facebook.yml, khi hang_doi.json thay đổi và 6 giờ một lần.
App Meta "Heo Dang Bai" (3178113589060633), chính sách https://thaibinh.shop/gocnho/chinh-sach-ung-dung/. App phải ở chế độ công khai (Live), nếu không khách không thấy bài.
Khoá: GitHub Secret FB_PAGES = nguyên kết quả me/accounts?fields=name,id,access_token&limit=100 gọi bằng khoá người dùng ĐÃ GIA HẠN (Extend). Khoá page kiểu này không có ngày hết hạn, chỉ chết khi anh đổi mật khẩu Facebook, gỡ app hoặc mất quyền page. Không hỏi, không in, không ghi khoá ra chat hay file.
Trạng thái (27/12/2026 14:00): khoá FB_PAGES tốt với 11 page. Đã thử ảnh (lên thật, khách xem được) và video (hẹn được, Facebook xử lý khoảng 1 phút, gỡ được). Page nào đã chuyển: xem mục "Tiến độ" cuối KE_HOACH_CHUYEN.md. Page chưa chuyển thì vẫn hẹn bằng Windsor.

## Hẹn một bài (mọi phiên làm như nhau, chạy ở gốc repo, sparse phải có fbanh/_facebook)
1. Đẩy mp4 (dưới 22MB) hoặc ảnh lên repo trước.
2. Viết muc.json để NGOÀI repo: {"ma":"<mã duy nhất, vd phim-ten-01>","page":"<id>","video":"fbanh/2026-12/x.mp4" (hoặc "anh"),"tieu_de":"...","mo_ta":"<lời đăng đủ>","gio":"2026-12-29T08:00:00+07:00"}. Nhiều bài thì để thành danh sách.
3. `python3 fbanh/_facebook/hen.py muc.json` (đặt timeout 600 giây): tự đợi link, thêm vào hang_doi.json, push, chờ máy hẹn. In "ĐÃ HẸN ... ready" và thoát 0 là xong. Không ghi tay vào da_hen.json, lich.json, trang_thai.json, da_len.json.
4. In "CHƯA HẸN": đọc lý do. "khung giờ đã có bài" nghĩa là khung đó có bài rồi, KHÔNG hẹn thêm bằng Windsor. Lỗi khác mà không sửa được: chạy `hen.py --xem PAGE NGÀY`, chắc chắn khung đó TRỐNG thì gỡ mục hỏng khỏi hang_doi.json, push, rồi mới hẹn khung đó bằng Windsor (còn dùng thử tới khoảng 12/01/2027), và báo anh.
- Xem lịch: `hen.py --xem PAGE [YYYY-MM-DD]`. lich.json và da_len.json chỉ mới bằng lần máy chạy cuối, cần chắc thì dùng --xem.
- Số liệu: da_len.json (bài 7 ngày qua: giờ, lời đăng, link, lượt xem, độ dài). Thích và bình luận khoá này chưa đọc được.
- Gỡ bài do máy này hẹn, chưa lên: `hen.py --huy MA`.
- Chỉ git rm mp4 khi bài đã có trong da_len.json (đã lên).
Không đụng page Chuyên hoa (của vợ anh) và page "Bất Động Sản Thái Bình" 451392141396323 (của Dũng, anh lỡ tick khi lấy khoá). Cả ba đã chặn trong dang.py (CAM), không gỡ chặn.
