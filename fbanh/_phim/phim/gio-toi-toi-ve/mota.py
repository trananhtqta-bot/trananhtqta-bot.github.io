# lời mô tả 4 tập: page và YouTube
import json,sys
TEN="Giỗ Tôi, Tôi Về";MA="gio-toi-toi-ve";HT="#GioToiToiVe"
T={1:("Hôm nay giỗ tôi, tôi về ăn cỗ","Cả làng tưởng chị đã mất bảy năm. Hôm nay, chị đeo khẩu trang, ngồi ngay mâm cuối trong đám giỗ của chính mình.","Thắm nên: 1 là tháo khẩu trang, 2 là bỏ chạy?"),
2:("Mẹ nhìn mặt con, rồi đuổi đi","Mẹ ruột nhìn thẳng mặt con gái rồi bảo đuổi nó đi. Nhưng trong nắm xôi bà đưa, có một mẩu giấy.","Người ngồi chờ bên mộ là ai: 1 là người giúp chị, 2 là kẻ hại chị?"),
3:("Cả làng khóc trước mộ, khóc nhầm người","Đêm bão ấy, trên con đò có hai người. Một chiếc áo mưa vàng đã làm cả làng nhận nhầm.","Vì sao mẹ giấu: 1 là thương con, 2 là giấu tội?"),
4:("Không phải con tôi, nhưng tôi vẫn nhận","Nhìn bàn tay người dưới sông, bà biết ngay không phải con mình. Nhưng có một kẻ đang đứng sau lưng, chờ bà trả lời.","Ai gửi tấm thiệp để dụ chị về: 1 là người chồng, 2 là kẻ thù?"),
5:("Tấm thiệp cưới chỉ in đúng một bản","Hai giờ sáng, Thắm lẻn vào xưởng thuyền của chồng. Trong góc tối, một que diêm loé lên, có người đã ngồi chờ sẵn.","Lụa sẽ: 1 là mừng cho chị, 2 là hận chị?"),
6:("Mẹ cháu về, có nhận ra cháu không cô?","Bảy năm, đêm nào anh cũng thắp đèn chờ vợ. Sáng hôm ấy, con gái hỏi chính mẹ mình một câu mà không hề biết.","Lụa đến nhà ông Lực làm gì: 1 là trả nợ cũ, 2 là tố cáo chị gái?"),
7:("Giỗ năm sau, sẽ là giỗ thật","Kẻ thù đã biết chị còn sống. Sáu giờ sáng, máy xúc sẽ ra tận mộ. Còn trên giấy tờ, chị đã mất bảy năm.","Vì sao ông Thuần cười: 1 là chờ ngày này lâu rồi, 2 là đã bỏ cuộc?"),
8:("Mở ngôi mộ ra, bên trong không có ai","Cả làng đứng chết lặng trước ngôi mộ. Ông lão trông nghĩa trang chỉ nói đúng một câu, và mặt ông Lực trắng bệch.","Thắm nên: 1 là chờ anh Vinh, 2 là liều cướp lại chiếc hộp?"),
9:("Đốt hộp ra, bên trong toàn bánh cáy","Ông Lực bới tung đống lửa mà không thấy cuốn sổ đâu. Có người đã tráo chiếc hộp, ngay trong đêm qua.","Trong hộp là tội của ai: 1 là ông Lực, 2 là chính Lụa?"),
10:("Đêm ấy, chính em là người đã mách","Bảy năm Lụa chăm con cho chị, không phải vì tốt, mà vì một câu lỡ miệng trong đêm bão. Ổ khoá bật mở, trong hộp có một cuộn băng.","Chiếc áo mưa vàng để làm gì: 1 là nộp làm chứng, 2 là mặc đến dự lễ?"),
11:("Người chết bảy năm đến dự tiệc","Giữa buổi lễ, một người mặc áo mưa vàng bước lên từ dưới bến. Chiếc micro trên tay ông Lực vẫn đang bật.","Tùng nên: 1 là cứu cả hai, 2 là chỉ cứu vợ?"),
12:("Cứu vợ xong, anh cứu luôn kẻ thù (cuối)","Con đò cũ chạy lại sau bảy năm. Bé Na xách đèn ra bến, hỏi một câu làm Thắm bật khóc. Và còn một phong bì không ghi tên.","Ai gửi tiền suốt bảy năm: 1 là người thứ ba trên tàu, 2 là một người trong làng?")}
def page(n):
    a,b,q=T[n];return f"{TEN.upper()} · Tập {n}/12: {a}\n\n{b}\n\n{q}\n\nBấm {HT} để xem đủ các tập. Phim mới ở https://thaibinh.shop\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n\n{HT} #phimngan #chuyenlangque #phimgiadinh"
def yt(n):
    a,b,q=T[n];return f"{b}\n{q}\n\nXem đủ các tập: https://thaibinh.shop/gocnho/xemphim/{MA}/\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n{HT} #phimngan #chuyenlangque #phimgiadinh"
if __name__=='__main__':
    ns=[int(x) for x in sys.argv[2:]];ngay=sys.argv[1];gio={1:'08',2:'14',3:'20',0:'21'}
    json.dump({"ten":TEN,"ma":MA,"mo_ta_phim":"Bảy năm trước, cô lái đò trên sông Trà Lý mất tích giữa đêm bão, cả làng đã làm đám tang. Đúng ngày giỗ, chị trở về, bịt khẩu trang ngồi ăn cỗ của chính mình. Vậy ai đang nằm trong ngôi mộ mang tên chị?\n\nPhim ngắn 12 tập của Thái Bình Video. Xem từ tập 1.\nXem thêm: https://thaibinh.shop\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.","the":["phim ngắn","phim gia đình","chuyện làng quê","phim bí ẩn","giỗ tôi tôi về","phim ngắn nhiều tập","thái bình video"],"tap":[{"n":n,"file":f"fbanh/{ngay[:7]}/PHIM-{MA}-{n:02d}.mp4","tieu_de":T[n][0],"mo_ta":yt(n),"gio":f"{ngay}T{gio[n%4]}:00:00+07:00"} for n in ns]},open('bai.json','w'),ensure_ascii=False,indent=1)
