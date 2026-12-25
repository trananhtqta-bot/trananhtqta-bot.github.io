# lời mô tả 4 tập: page và YouTube
import json,sys
TEN="Giỗ Tôi, Tôi Về";MA="gio-toi-toi-ve";HT="#GioToiToiVe"
T={1:("Hôm nay giỗ tôi, tôi về ăn cỗ","Cả làng tưởng chị đã mất bảy năm. Hôm nay, chị đeo khẩu trang, ngồi ngay mâm cuối trong đám giỗ của chính mình.","Thắm nên: 1 là tháo khẩu trang, 2 là bỏ chạy?"),
2:("Mẹ nhìn mặt con, rồi đuổi đi","Mẹ ruột nhìn thẳng mặt con gái rồi bảo đuổi nó đi. Nhưng trong nắm xôi bà đưa, có một mẩu giấy.","Người ngồi chờ bên mộ là ai: 1 là người giúp chị, 2 là kẻ hại chị?"),
3:("Cả làng khóc trước mộ, khóc nhầm người","Đêm bão ấy, trên con đò có hai người. Một chiếc áo mưa vàng đã làm cả làng nhận nhầm.","Vì sao mẹ giấu: 1 là thương con, 2 là giấu tội?"),
4:("Không phải con tôi, nhưng tôi vẫn nhận","Nhìn bàn tay người dưới sông, bà biết ngay không phải con mình. Nhưng có một kẻ đang đứng sau lưng, chờ bà trả lời.","Ai gửi tấm thiệp để dụ chị về: 1 là người chồng, 2 là kẻ thù?")}
def page(n):
    a,b,q=T[n];return f"{TEN.upper()} · Tập {n}/12: {a}\n\n{b}\n\n{q}\n\nBấm {HT} để xem đủ các tập. Phim mới ở https://thaibinh.shop\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n\n{HT} #phimngan #chuyenlangque #phimgiadinh"
def yt(n):
    a,b,q=T[n];return f"{b}\n{q}\n\nXem đủ các tập: https://thaibinh.shop/gocnho/xemphim/{MA}/\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n{HT} #phimngan #chuyenlangque #phimgiadinh"
if __name__=='__main__':
    ns=[int(x) for x in sys.argv[2:]];ngay=sys.argv[1];gio={1:'08',2:'14',3:'20',0:'21'}
    json.dump({"ten":TEN,"ma":MA,"mo_ta_phim":"Bảy năm trước, cô lái đò trên sông Trà Lý mất tích giữa đêm bão, cả làng đã làm đám tang. Đúng ngày giỗ, chị trở về, bịt khẩu trang ngồi ăn cỗ của chính mình. Vậy ai đang nằm trong ngôi mộ mang tên chị?\n\nPhim ngắn 12 tập của Thái Bình Video. Xem từ tập 1.\nXem thêm: https://thaibinh.shop\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.","the":["phim ngắn","phim gia đình","chuyện làng quê","phim bí ẩn","giỗ tôi tôi về","phim ngắn nhiều tập","thái bình video"],"tap":[{"n":n,"file":f"fbanh/{ngay[:7]}/PHIM-{MA}-{n:02d}.mp4","tieu_de":T[n][0],"mo_ta":yt(n),"gio":f"{ngay}T{gio[n%4]}:00:00+07:00"} for n in ns]},open('bai.json','w'),ensure_ascii=False,indent=1)
