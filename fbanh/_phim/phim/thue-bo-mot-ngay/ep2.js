let EPN=2;
const NK='khach',CG='congp',V={d:'vest'};
const haihac=()=>{hac(170,900,.95);hac(910,900,.95,-1)};
EP=[
["R","Bố thuê đến rồi. Bộ vest, vẫn còn nguyên cái mác.",.5,'h',()=>{Z.S(bg(CG),()=>khiem(540,720,1.7,{...Z.o,...V,mac:1,m:'n'}),{z1:1.12});HK('BỐ THUÊ 500 NGHÌN','VEST CÒN NGUYÊN MÁC!')},'H'],
["H","Bác ơi, bộ vest này, bác mượn ở đâu thế?",.35,'h',()=>S2(CG,'H',{m:'shock',d:'dai'},'P',{...V,mac:1,m:'n'}),''],
["P","Của ông hàng phở. Dặn rồi, chiều nay phải trả, cấm dính nước mắm.",.4,'h',()=>S1(CG,'P',{...V,mac:1,m:'n'}),'L@e'],
["R","Ông nhận lời, với đúng một điều kiện. Hôm nay, ông không nói câu nào sai sự thật.",.4,'d',()=>PR(CG,()=>hopdong(540,760,1.02,-.03+.015*Math.sin(Z.t*2)),1.16),'P'],
["H","Nhỡ người ta hỏi, bác làm nghề gì, thì sao ạ?",.35,'h',()=>S1(CG,'H',{m:'fear',d:'dai',sweat:1}),''],
["P","Thì tôi cứ nói thật. Cháu yên tâm.",.4,'h',()=>S1(CG,'P',{...V,mac:1,m:'smile'}),''],
["R","Trước cổng nhà trai, có một đôi hạc thạch cao, vừa cũ, vừa xấu.",.35,'d',()=>PR(CG,()=>{hac(235,880,1.15);hac(845,880,1.15,-1)},1.12),''],
["R","Ông Khiêm đứng nhìn ngôi nhà rất lâu. Lâu đến mức, Ngân phải kéo tay áo.",.45,'q',()=>Z.S(bg(CG),()=>{haihac();khiem(400,780,1.45,{...Z.o,...V,mac:1,m:'sad',ly:-.5});ngan(780,860,1.25,{...Z.o,d:'dai',m:'n',lx:-.7})},{z1:1.12}),''],
["R","Bà Phượng giàu nhất phố, nhờ buôn đồ bạc. Bà nhìn khách, từ đầu xuống đến chân.",.35,'t',()=>S1(NK,'B',{m:'cold',ly:1.2*Math.sin(Math.min(1,Z.u/Z.d)*2.6)-.3},{f:bankhach}),''],
["R","Nhìn đến đôi giày, bà sững lại. Bóng loáng, soi được cả mặt.",.4,'h',()=>PR(NK,()=>{giayb(540,860,1.45,Z.t)},1.18),'B@1.4'],
["B","Dạ thưa ông, ông làm trong ngành nào ạ?",.35,'h',()=>S2(NK,'B',{m:'smile'},'P',{...V,m:'n'},{f:bankhach}),''],
["P","Tôi làm ngành giày. Cả chợ tỉnh này, ai muốn đi xa, cũng phải qua tay tôi.",.4,'h',()=>S1(NK,'P',{...V,m:'cold'},{f:bankhach,z:1.16}),'H@e'],
["B","Ôi, thế ông có mấy cơ sở ạ?",.3,'h',()=>S1(NK,'B',{m:'shock'},{f:bankhach}),''],
["P","Tôi có một thôi. Nhưng ngay mặt tiền cổng chợ. Hơn hai mươi năm, chưa mất đồng thuê nào.",.4,'h',()=>S1(NK,'P',{...V,m:'n'},{f:bankhach}),''],
["B","Thế thì nhân viên của ông, chắc phải đông lắm?",.3,'h',()=>S2(NK,'B',{m:'smile'},'P',{...V,m:'n'},{f:bankhach}),''],
["P","Tôi không thuê ai cả. Khách đến, tự tay tôi làm.",.4,'h',()=>S1(NK,'P',{...V,m:'smile'},{f:bankhach}),''],
["R","Bà Phượng gật gù nể phục. Còn Ngân, thì toát hết mồ hôi.",.35,'h',()=>S2(NK,'H',{d:'dai',m:'fear',sweat:1},'B',{m:'smile'},{f:bankhach}),''],
["K","Em ơi, bố em ngầu thật đấy!",.35,'h',()=>S2(NK,'K',{m:'smile'},'H',{d:'dai',m:'shock',sweat:1},{f:bankhach}),'L@e'],
["B","Ông Cường ơi, ra mà chào ông thông gia này!",.35,'h',()=>S1(NK,'B',{m:'smile',lx:-.9},{f:bankhach}),''],
["R","Từ nhà trong, ông Cường, bố của Đạt, bưng khay trà bước ra.",.3,'d',()=>S1(NK,'L',{m:'smile',ly:.4},{f:()=>{khaytra(540,1130,1.1);for(const k of[-1,1])hand2(540+k*300,1170,.8,k*-1.1,'#f2efe8',QCUONG.skin)}}),''],
["R","Ông nhìn thấy khách. Choang một tiếng, cả khay trà vỡ tan.",.5,'q',()=>{const v=Z.u-Z.d*.42;Z.S(bg(NK),()=>{cuong(540,715,1.85,{...Z.o,m:v>-.4?'shock':'smile'});if(v<0){khaytra(540,1130,1.1);for(const k of[-1,1])hand2(540+k*300,1170,.8,k*-1.1,'#f2efe8',QCUONG.skin)}else vobat(540,1130+850*Math.max(0,v-.1)**2,1.5,v)},{z1:1.14});flash(.6-Math.abs(v)*4)},'G@1.6'],
["L","Thầy... thầy đấy ạ?",1.1,'q',()=>S1(NK,'L',{m:'fear',sweat:1},{z:1.24,s:2}),'Q H@e'],
["R","Vì sao ông Cường đánh rơi khay trà? Vì sợ, hay là vì mừng?",3.4,'e',()=>END('VÌ SAO RƠI TRÀ?','VÌ SỢ','VÌ MỪNG','TẬP 3: ÔNG ẤY LÀ AI?',E1('L','fear'),E2('P','cold',{d:'vest'})),'']];
