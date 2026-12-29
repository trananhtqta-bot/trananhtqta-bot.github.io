let EPN=10;
const NK='khach',V={d:'vest'};
const CGT=()=>{BG.congp(Z.t);grade('#2a3460',.8)};
const KHT=()=>{BG.khach(Z.t);grade('#2a3460',.78)};
const anhgiay=()=>giay(0,-20,.72,0,'GIẤY CẦM ĐỒ',['1 CON HẠC BẠC','NGƯỜI CẦM: PHƯỢNG'],1);
EP=[
["R","Đêm ấy, khách về hết. Ngân ngồi một mình ở bậc cổng, cạnh con hạc vỡ.",.5,'q',()=>{Z.S(bg(CGT),()=>{vohac(820,940,.9,-1,1);ngan(430,820,1.3,{...Z.o,d:'dai',m:'sad'})},{z1:1.1});HK('ĐÊM ĂN HỎI','CHƯA AI ĐI NGỦ')},'H'],
["R","Kiều bước ra, tay cầm điện thoại, giọng run run.",.4,'s',()=>Z.S(bg(CGT),()=>{kieu(540,780,1.5,{...Z.o,m:'sad'})},{z1:1.12}),''],
["Y","Chị Ngân. Em biết, nói ra thì anh em sẽ giận em lắm.",.4,'s',()=>S1(CGT,'Y',{m:'sad'}),''],
["Y","Đây là ảnh em chụp trong két nhà em. Một tờ giấy cầm đồ, từ hai mươi tám năm trước.",.45,'w',()=>PR(CGT,()=>{phone(540,860,.95,anhgiay)},1.1),'B@e'],
["R","Trên tờ giấy ghi rõ: cầm một con hạc bạc. Người đem cầm, ký tên là Phượng.",.5,'q',()=>PR(CGT,()=>{phone(540,880,1.08,anhgiay);NH('KÝ TÊN: PHƯỢNG','#a02036',.5,330)},1.16),'H@e'],
["H","Bà Phượng? Vậy con hạc thứ hai, là chính bà ấy đem đi cầm?",.4,'t',()=>S1(CGT,'H',{d:'dai',m:'shock'},{z:1.18}),''],
["Y","Người nhận cầm là bố em. Đây là cuốn sổ của bố, ghi rõ từng ngày.",.45,'w',()=>S2(CGT,'Y',{m:'sad'},'H',{d:'dai',m:'shock'}),''],
["R","Ngân lật cuốn sổ. Ngày cầm hạc, đúng hai hôm sau cái đêm đôi hạc biến mất.",.5,'q',()=>PR(CGT,()=>{giay(540,860,1,-.04,'SỔ CẦM ĐỒ',['HAI NGÀY SAU','ĐÊM MẤT HẠC'])},1.14),'B'],
["R","Ông Khiêm ngồi ngoài hiên, nghe hết. Ông không nói gì.",.45,'q',()=>Z.S(bg(CGT),()=>{khiem(540,800,1.5,{...Z.o,...V,m:'sad'})},{z1:1.14}),''],
["R","Đúng lúc ấy, bà Phượng bước ra. Bà nhìn chằm chằm vào chiếc trâm trên tóc Ngân.",.4,'t',()=>Z.S(bg(CGT),()=>{phuong(540,780,1.6,{...Z.o,m:'shock'})},{z1:1.14}),'D@.2 D@.7'],
["B","Cái trâm ấy. Con chim sẻ khắc dưới chân. Cô là con của Sơn?",.5,'t',()=>PR(CGT,()=>{tram(560,880,1.1,-.15);NH('DẤU CHIM SẺ','#5a6a8a',.4,420)},1.18),'H@e'],
["H","Vâng. Bố cháu tên là Sơn.",.5,'s',()=>S1(CGT,'H',{d:'dai',m:'n'},{z:1.2}),''],
["R","Bà Phượng chao đảo, phải vịn tay vào cột cổng.",.4,'q',()=>Z.S(bg(CGT),()=>{phuong(540,800,1.5,{...Z.o,m:'fear',sweat:1})},{z1:1.18}),'T@.3'],
["B","Thằng Sơn có con gái rồi cơ à? Thế nó đâu?",.4,'t',()=>S1(CGT,'B',{m:'fear',sweat:1}),''],
["H","Bố cháu mất rồi. Mất từ trước khi cháu ra đời.",.6,'q',()=>S1(CGT,'H',{d:'dai',m:'cry'},{z:1.2}),'M'],
["R","Bà Phượng ngồi thụp xuống. Cả đêm nay, đây là lần đầu bà không cãi một lời.",.5,'q',()=>Z.S(bg(CGT),()=>{phuong(540,880,1.4,{...Z.o,m:'cry'})},{z1:1.12}),''],
["P","Cô có điều gì muốn nói với con bé, thì nói đi.",.5,'w',()=>S1(CGT,'P',{...V,m:'cold'},{z:1.18}),''],
["B","Mọi người vào nhà đi. Tôi muốn nói chuyện riêng, với một mình con bé.",.45,'s',()=>S2(CGT,'B',{m:'cry'},'H',{d:'dai',m:'sad'}),''],
["R","Cánh cửa khép lại. Bên ngoài, ông Khiêm vẫn ngồi đó, cạnh con hạc vỡ.",.5,'q',()=>Z.S(bg(CGT),()=>{vohac(820,940,.9,-1,1);khiem(400,820,1.3,{...Z.o,...V,m:'sad'})},{z1:1.1}),'B@e'],
["R","Bà Phượng sẽ nói gì với Ngân? Một lời xin lỗi thật lòng, hay lại là một cái bẫy?",3.4,'e',()=>END('BÀ PHƯỢNG SẼ NÓI GÌ?','XIN LỖI THẬT LÒNG','LẠI LÀ CÁI BẪY','TẬP 11: CẢ CHỢ ĐI ĐÓNG PHIM',E1('B','cry'),E2('H','sad')),'']];
