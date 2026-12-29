globalThis.phongbi=(x,y,s,r=0,cu=1)=>G(x,y,s,r,()=>{B(-300,-190,600,380,10,cu?lg(0,-190,0,190,'#e8d8b0','#c8b080'):'#f4ecd8',5,'#8a7050');D('M-300-190L0 40 300-190',null,5,'#8a7050');fitT('QUỸ KHU A4',0,90,56,520,'#7a2a1a');T('Năm 1990',0,150,38,'#4a3a2a');if(cu)for(let i=0;i<6;i++)O(-240+i*96,-150+(i%3)*30,18,12,'rgba(120,90,40,.25)')});
globalThis.sosach=(x,y,s,r=0)=>G(x,y,s,r,()=>{B(-260,-340,520,680,12,lg(0,-340,0,340,'#6a2a1a','#3a1408'),6,'#2a0a04');B(-200,-240,400,120,8,'#e8d8a0');fitT('SỔ MƯỢN SÁCH',0,-170,44,360,'#3a1408');T('Thư viện khu A4',0,40,36,'#e8d8a0');D('M-200 260H200',null,4,'#e8d8a0')});
let EPN=9;
EP=[
["R","Tối ba mươi Tết. Ông Thịnh ngồi một mình ở góc sân, cạnh ấm chè của bà Tư.",.4,'d',()=>{Z.S(bg('sand'),()=>{thinh(360,800,1.3,{...Z.o,m:'sad'});batuK(760,800,1.3,{...Z.o,m:'n'})},{z1:1.1});HK('CHUYỆN','NĂM 1990')},''],
["L","Bà Tư. Có chuyện này, tôi giấu ba mươi sáu năm rồi.",.45,'s',()=>S1('sand','L',{m:'sad'},{z:1.16}),''],
["L","Năm chín mươi, ông Toàn giữ quỹ khu. Tiền cả khu góp để sửa mái nhà.",.4,'s',()=>PR('sand',()=>{phongbi(540,790,1.2,.04)},1.12),''],
["L","Một sáng, phong bì tiền biến mất. Tôi là người đứng giữa sân, nói ông ấy lấy.",.45,'t',()=>S1('sand','L',{m:'fear',sweat:1},{z:1.18}),'L'],
["N","Sao ông lại nghĩ thế ạ?",.35,'q',()=>S1('sand','N',{m:'sad'},{y:820}),''],
["L","Vì đêm trước, tôi thấy ông ấy cầm phong bì đi ra phía thư viện. Thế là tôi nghĩ, chắc chắn rồi.",.45,'s',()=>S1('sand','L',{m:'sad'}),''],
["L","Cả khu tin tôi. Không ai nói chuyện với nhà ông ấy nữa. Một tuần sau, họ dọn đi trong đêm.",.5,'s',()=>S2('sand','L',{m:'sad'},'G',{m:'sad'}),''],
["R","Bà Tư đặt chén chè xuống. Tay bà run lên.",.6,'q',()=>S1('sand','G',{m:'shock'},{z:1.2}),'L'],
["G","Ông Thịnh. Ông nói lại xem. Ông Toàn cầm phong bì đi ra thư viện?",.45,'q',()=>S1('sand','G',{m:'shock'},{z:1.16}),''],
["L","Phải. Bà hỏi làm gì?",.4,'q',()=>S1('sand','L',{m:'shock'}),''],
["R","Ba mươi sáu năm trước, bà Tư là thủ thư của khu.",.4,'w',()=>PR('sand',()=>{sosach(540,860,1.2,-.04)},1.12),''],
["G","Mùa hè năm ấy, tôi dọn kệ sách. Trong cuốn sách dạy gò đồng, có kẹp một phong bì. Ghi chữ: quỹ khu.",.45,'s',()=>PR('sand',()=>{phongbi(540,790,1.2,-.06)},1.16),'P'],
["G","Ông Toàn hay mượn cuốn ấy. Chắc ông kẹp tiền vào cho khỏi rơi, rồi trả sách mà quên mất.",.45,'s',()=>S1('sand','G',{m:'sad'},{z:1.14}),''],
["L","Vậy là ông ấy không lấy. Thế mà tôi...",.6,'s',()=>S1('sand','L',{m:'cry'},{z:1.2}),'L'],
["G","Tôi mang tiền nộp lại cho tổ. Nhưng nhà ông Toàn đã đi rồi. Không ai biết đi đâu mà báo.",.45,'s',()=>S1('sand','G',{m:'cry'}),''],
["G","Tôi cứ nghĩ người ta quên chuyện cũ. Hoá ra có một người, bị oan suốt cả đời.",.5,'s',()=>S2('sand','G',{m:'cry'},'L',{m:'cry'}),''],
["N","Bà ơi, vậy anh Hưng có biết không ạ?",.4,'q',()=>S1('sand','N',{m:'sad'},{y:820}),''],
["G","Chắc là không. Ngày ấy cháu Hưng còn chưa ra đời.",.45,'s',()=>S1('sand','G',{m:'sad'}),''],
["L","Mai tôi sẽ nói với nó. Nói với cả khu. Tôi nợ nhà ông Toàn một lời xin lỗi.",.5,'w',()=>S1('sand','L',{m:'sad'},{z:1.16}),''],
["R","Đúng lúc ấy, Bin chỉ tay ra cổng. Một bóng người đang lén đi về phía chợ.",.45,'t',()=>S1('sand','N',{m:'shock'},{y:820,z:1.16}),'H@e'],
["N","Bà ơi! Bác Hạnh! Bác ấy đi về phía tiệm đồ cũ!",.5,'t',()=>S2('sand','N',{m:'shock'},'B',{m:'fear'}),'L'],
["R","Theo bạn, đêm giao thừa bà Hạnh ra tiệm đồ cũ để làm gì? Đi chuộc đồ, hay đi xoá dấu vết?",3.4,'e',()=>END('BÀ HẠNH ĐI ĐÂU?','ĐI CHUỘC ĐỒ','XOÁ DẤU VẾT','TẬP 10: TỜ BIÊN NHẬN',E1('B','fear'),E2('B','sad')),'']];
