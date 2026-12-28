let EPN=1;
const TD='trada',NK='khach';
const banT=(f)=>()=>{f();bantra()};
EP=[
["R","Cô gái này, đang đi thuê một ông bố.",.5,'h',()=>{Z.S(bg(TD),()=>{ngan(540,740,1.55,{...Z.o,m:'n'});toroi(540,1215,.58,.04*Math.sin(Z.t*2));for(const k of[-1,1])hand2(540+k*192,1240,.85,k*-.4)},{z1:1.12});HK('CẦN THUÊ GẤP','MỘT ÔNG BỐ!')},'H'],
["H","Cháu thuê một ngày thôi. Năm trăm nghìn, bao luôn cơm trưa.",.35,'h',()=>S2(TD,'H',{m:'smile'},'G',{m:'shock'},{f:bantra}),''],
["G","Ối giời, cô bán trà đá, chứ có bán bố đâu!",.4,'h',()=>S1(TD,'G',{m:'shock'},{f:bantra}),'L'],
["R","Nhưng Ngân có tờ rơi hẳn hoi. Ai đó, dán ngay trước cửa quán bún cá nhà cô.",.4,'d',()=>PR('quan',()=>{toroi(540,770,1.12,-.04+.02*Math.sin(Z.t*2))},1.14),'P'],
["R","Chuyện là chiều qua, mẹ của người yêu gọi cô đến nhà.",.35,'t',()=>S2(NK,'B',{m:'cold'},'H',{m:'fear',ly:.3},{f:bankhach}),''],
["B","Chuyện cưới xin, là của bố mẹ hai bên. Bố mẹ cô đâu?",.4,'t',()=>S1(NK,'B',{m:'cold'},{f:bankhach}),'H@e'],
["R","Mẹ Ngân mất hai năm rồi. Còn bố, cô chưa từng được gặp mặt.",.45,'s',()=>S1(NK,'H',{m:'sad',ly:.5},{z:1.16}),''],
["B","Không có người lớn sang nói chuyện, thì thôi, khỏi cưới!",.35,'t',()=>S1(NK,'B',{m:'smirk'},{f:bankhach,z:1.16}),''],
["H","Cháu có bố! Ngày mai, bố cháu sang nhà bác!",.45,'t',()=>S1(NK,'H',{m:'angry'},{z:1.18}),'H@e'],
["R","Nói xong, chính cô cũng giật mình. Đào đâu ra bố bây giờ?",.4,'h',()=>S1(NK,'H',{m:'shock',sweat:1},{z:1.2,s:2}),'L'],
["G","Thôi được, để cô tuyển cho. Ai muốn làm bố, xếp hàng vào đây!",.35,'h',()=>Z.S(bg(TD),()=>{hoi(540,745,1.65,{...op('G',{m:'smile'},0)});bantra();G(870,560,1,.1+.05*Math.sin(Z.t*5),()=>{B(-150,-100,300,190,14,'#fff6d8',7,'#c0202c');T('TUYỂN',0,-46,58,'#c0202c');T('BỐ',0,38,78,'#c0202c');B(-12,90,24,300,6,'#8a5a34')})}),'M'],
["R","Người thứ nhất, vừa ngồi xuống, đã hỏi vay tiền con gái.",.35,'h',()=>Z.S(bg(TD),()=>{uv(330,770,1.4,{...Z.o,m:'smile',lx:.7});ngan(765,780,1.35,{...Z.o,m:'shock',lx:-.6});hand2(545,1090,.85,.35,'#2fa8b8',QUV.skin);bantra()}),'L'],
["R","Người thứ hai, còn trẻ hơn cả con.",.3,'h',()=>S1(TD,'N',{m:'cold',ria:1},{y:800,f:bantra}),'P'],
["N","Con gái ngoan, ra mua cho bố cái kem!",.45,'h',()=>S2(TD,'N',{m:'smirk',ria:1},'H',{m:'shock'},{f:bantra}),'L@e'],
["R","Ngân thất vọng đứng dậy. Đúng lúc ấy, chiếc dép lại đứt mất quai.",.35,'s',()=>PR('goc',()=>{dep(540,800,1.5,.04*Math.sin(Z.t*3),1)},1.14),'K@e-.9'],
["P","Để đấy, tôi khâu cho. Hai phút là xong.",.4,'w',()=>S1('goc','P',{m:'n',ly:.4},{f:()=>{dep(540,1150,.8,-.05,0);hand2(330,1190,.85,.5,'#8f8a6c',QKHIEM.skin);hand2(750,1190,.85,-.5,'#8f8a6c',QKHIEM.skin)}}),''],
["R","Ông Khiêm, ngồi sửa giày ở cổng chợ này, đã hơn hai mươi năm.",.35,'w',()=>PR('goc',()=>{khiem(330,800,1.4,{...Z.o,m:'n',ly:.5});giayb(770,900,.85,Z.t)}),''],
["H","Bác ơi, hay là bác làm bố cháu, một ngày nhé?",.4,'w',()=>S2('goc','H',{m:'smile'},'P',{m:'shock'}),''],
["P","Không được. Cả đời tôi, chưa biết nói dối.",.45,'q',()=>S1('goc','P',{m:'cold'},{z:1.16}),''],
["G","Thế bố đẻ cháu đâu, mà phải đi thuê?",.4,'s',()=>S1(TD,'G',{m:'sad'},{f:bantra}),''],
["H","Bố cháu đi tìm một người. Mãi vẫn chưa về.",.6,'s',()=>S1('goc','H',{m:'sad',ly:.3},{z:1.18}),''],
["R","Cô cúi xuống xỏ dép. Chiếc trâm bạc trên tóc, có hình một con chim sẻ.",.4,'q',()=>PR('goc',()=>{o2(540,760,560,'rgba(255,255,255,.55)');tram(520,800,1.12,.02*Math.sin(Z.t*2));for(let i=0;i<3;i++)star4(640+i*80,690+(i%2)*90,20+14*Math.sin(Z.t*5+i*2),'#fff')},1.2),'B@1.6'],
["R","Tay ông Khiêm bỗng khựng lại.",.5,'q',()=>S1('goc','P',{m:'shock',ly:.2},{z:1.22,s:2}),'Q'],
["P","Thế ngày mai, mấy giờ?",.7,'t',()=>S1('goc','P',{m:'cold'},{z:1.2,s:2}),'H@e'],
["R","Theo bạn, ông Khiêm là ai? Bố ruột của cô, hay một người quen cũ?",3.4,'e',()=>END('ÔNG ẤY LÀ AI?','BỐ RUỘT','NGƯỜI QUEN CŨ','TẬP 2: BỐ THUÊ RA MẮT',E1('P','smile'),E2('P','sad',{kk:1})),'']];
