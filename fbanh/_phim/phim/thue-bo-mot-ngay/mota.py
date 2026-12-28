# python3 mota.py YYYY-MM-DD 1 2 3 4 : ra bai.json (YouTube, cho xep.py) va muc-N.json (page, cho hen.py)
import json,sys
TEN="Thuê Bố Một Ngày";MA="thue-bo-mot-ngay";HT="#ThueBoMotNgay";TL="#haihuoc #phimgiadinh"
T={1:("Cháu muốn thuê một ông bố, một ngày","Không có bố thì khỏi cưới. Ngân đành cầm năm trăm nghìn ra quán trà đá, tuyển gấp một ông bố.","Ông Khiêm là ai: 1 là bố ruột của cô, 2 là người quen cũ?"),
2:("Thuê phải ông bố không biết nói dối","Bố thuê ra mắt nhà trai bằng bộ vest mượn của ông hàng phở. Ông không nói sai câu nào, mà cả nhà lại tưởng gặp đại gia.","Vì sao ông Cường đánh rơi khay trà: 1 là vì sợ, 2 là vì mừng?"),
3:("Khách lần đầu đến, mà thuộc nhà như nhà mình","Cầu dao nhảy, cả nhà tối om. Ông khách lần đầu đến chơi, lại đi thẳng tới sau cái tủ bạc.","Ông Cường xin lỗi vì: 1 là cướp nhà của thầy, 2 là giấu một bí mật?"),
4:("Bố thuê bị bắt quả tang giữa chợ","Đại gia ngành giày hoá ra ngồi khâu dép ở cổng chợ. Bà Phượng huỷ cưới, cho tới khi ông bỏ kính ra và hỏi đúng một câu.","Vì sao bà đổi ý nhanh thế: 1 là hối hận, 2 là sợ chuyện cũ?")}
TOM="Nhà trai bảo không có bố thì khỏi cưới. Ngân, cô chủ quán bún cá, liền ra cổng chợ thuê ông sửa giày đóng vai bố một ngày. Ông nhận lời với đúng một điều kiện: không nói câu nào sai sự thật."
def page(n):
    a,b,q=T[n];return f"{TEN.upper()} · Tập {n}/12: {a}\n\n{b}\n\n{q}\n\nBấm {HT} để xem đủ các tập. Phim mới ở https://thaibinh.shop\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n\n{HT} #phimngan {TL}"
def yt(n):
    a,b,q=T[n];return f"{b}\n{q}\n\nXem đủ các tập: https://thaibinh.shop/gocnho/xemphim/{MA}/\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.\n{HT} #phimngan {TL}"
if __name__=='__main__':
    ns=[int(x) for x in sys.argv[2:]];ngay=sys.argv[1];gio={1:'08',2:'14',3:'20',0:'21'};f=lambda n:f"fbanh/{ngay[:7]}/PHIM-{MA}-{n:02d}.mp4";g=lambda n:f"{ngay}T{gio[n%4]}:00:00+07:00"
    json.dump({"ten":TEN,"ma":MA,"mo_ta_phim":TOM+"\n\nPhim ngắn 12 tập của Thái Bình Video. Xem từ tập 1.\nXem thêm: https://thaibinh.shop\n\nTruyện hư cấu, hình và giọng đọc tạo bằng AI.","the":["phim ngắn","phim hài","phim gia đình","thuê bố","thuê bố một ngày","phim ngắn nhiều tập","thái bình video"],"tap":[{"n":n,"file":f(n),"tieu_de":T[n][0],"mo_ta":yt(n),"gio":g(n)} for n in ns]},open('bai.json','w'),ensure_ascii=False,indent=1)
    for n in ns:json.dump({"ma":f"phim-{MA}-{n:02d}","page":"1592493080604476","video":f(n),"tieu_de":f"{TEN} - Tập {n}: {T[n][0]}","mo_ta":page(n),"gio":g(n)},open(f'muc-{n}.json','w'),ensure_ascii=False,indent=1)
