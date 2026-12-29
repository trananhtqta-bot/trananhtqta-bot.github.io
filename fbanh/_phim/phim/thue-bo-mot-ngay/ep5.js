let EPN=5;
const NK='khach',CG='congp',QB='quan';
const mam=()=>{B(180,1180,720,40,14,'#6a3a22');O(540,1170,300,40,'#d8c8a8',4,'#8a7a5a');for(const[a,b]of[[400,1140],[540,1130],[680,1140]])O(a,b,62,26,'#f4efe2',4,'#b8a888');O(400,1132,40,14,'#c84a2a');O(540,1122,40,14,'#6a8a3a');O(680,1132,40,14,'#e0a040')};
const haihac=()=>{hac(170,900,.95);hac(910,900,.95,-1)};
EP=[
["R","Tối chủ nhật, nhà bà Phượng dọn cơm thịnh soạn, mời ông Khiêm như mời khách quý.",.5,'d',()=>{Z.S(bg(NK),()=>{phuong(300,780,1.3,{...Z.o,m:'smile',sweat:1,lx:.6});khiem(780,770,1.3,{...Z.o,m:'cold',lx:-.6});mam()},{z1:1.12});HK('MỜI CƠM TỐI','HAY MỜI ĐỂ BỊT MIỆNG?')},'H'],
["B","Anh Khiêm, chuyện cũ qua rồi. Giờ mình là thông gia, người một nhà cả.",.4,'w',()=>S1(NK,'B',{m:'smile',sweat:1},{f:mam}),''],
["P","Tôi đến vì con bé. Chuyện cũ, tôi không đến để nói.",.45,'q',()=>S1(NK,'P',{m:'cold'},{z:1.16}),''],
["R","Bà Phượng thở phào. Ông Cường thì cứ cúi mặt, không dám nhìn ai.",.4,'q',()=>S2(NK,'B',{m:'smile'},'L',{m:'fear',sweat:1,ly:.6},{f:mam}),''],
["K","Bố ơi, sao hôm trước bố gọi bác Khiêm là thầy?",.4,'t',()=>S2(NK,'K',{m:'n'},'L',{m:'fear',sweat:1}),'H@e'],
["L","Ngày xưa, bố học nghề bạc ở xưởng của thầy. Ngay trong ngôi nhà này.",.4,'d',()=>S1(NK,'L',{m:'sad'},{z:1.14}),''],
["R","Đạt và Ngân nhìn nhau. Ông Cường kể tiếp, giọng nhỏ dần.",.35,'d',()=>S2(NK,'K',{m:'shock'},'H',{d:'dai',m:'shock'}),''],
["L","Năm ấy, xưởng nhận làm đôi hạc bạc cho đình làng. Đêm trước hôm giao, đôi hạc biến mất.",.4,'d',()=>PR(CG,()=>{const q=ez((Z.u-Z.d*.8)/.5);c.save();c.globalAlpha=1-q;hac(300,880,1.05);hac(780,880,1.05,-1);c.restore();grade('#2a3a68',.55);NH('ĐÔI HẠC BẠC CỦA ĐÌNH','#3a4a7a',.4,420)},1.12),'Q'],
["L","Thầy đứng ra nhận: tôi làm mất, tôi đền. Rồi thầy bán cả nhà, cả xưởng để đền làng.",.45,'s',()=>PR(CG,()=>{khiem(540,820,1.35,{...Z.o,m:'sad',km:1,ly:.5});grade('#d8a868',.45);NH('BÁN NHÀ ĐỀN LÀNG','#8a4a26',.6,420)},1.12),''],
["B","Thôi ông kể làm gì chuyện mấy chục năm rồi! Ăn đi cho nóng.",.4,'t',()=>S1(NK,'B',{m:'angry',sweat:1},{f:mam}),'H@e'],
["R","Bà gắp vội một miếng thịt, đặt vào bát ông Khiêm. Tay bà hơi run.",.4,'q',()=>PR(NK,()=>{mam();O(540,1050,110,46,'#f4efe2',5,'#b8a888');hand2(560+Math.sin(Z.t*30)*6,980,.95,-.3,'#8a1f3c',QPHUONG.skin)},1.18),''],
["H","Bác bán nhà đền làng. Thế bác có lấy đôi hạc ấy không ạ?",.45,'t',()=>S1(NK,'H',{d:'dai',m:'cold'},{z:1.14}),'H@e'],
["P","Tôi chưa bao giờ lấy của ai cái gì.",.5,'q',()=>S1(NK,'P',{m:'cold'},{z:1.22,s:1.95}),''],
["R","Ông nói chắc nịch. Nhưng mắt ông, cứ nhìn mãi vào chiếc trâm chim sẻ trên tóc Ngân.",.4,'q',()=>Z.S(bg(NK),()=>{ngan(540,760,1.75,{...Z.o,d:'dai',m:'n'});const q=bk((Z.u-Z.d*.55)/.3);if(q>0)G(540+60*1.75,760-170*1.75,q+.001,0,()=>O(0,0,90,70,null,10,'#ff4d62'))},{z1:1.14}),'Q'],
["R","Tiễn khách ra cổng, ông Khiêm đi cạnh Ngân. Cạnh đôi hạc thạch cao xấu xí.",.4,'q',()=>Z.S(bg(CG),()=>{haihac();khiem(380,800,1.2,{...Z.o,m:'n',lx:.6});ngan(700,810,1.15,{...Z.o,d:'dai',m:'n',lx:-.6});grade('#2a3a68',.35)},{z1:1.1}),'D@.3 D@1.1'],
["P","Chiếc trâm cài tóc ấy, ai làm cho cháu?",.35,'q',()=>S2(CG,'P',{m:'soft'},'H',{d:'dai',m:'n'},{f:()=>grade('#2a3a68',.3)}),''],
["H","Bố cháu làm cho mẹ cháu. Mẹ để lại cho cháu.",.35,'w',()=>S1(CG,'H',{d:'dai',m:'soft'},{f:()=>grade('#2a3a68',.3)}),''],
["P","Bố cháu, có phải tên là Sơn không?",.4,'q',()=>S1(CG,'P',{m:'cold'},{z:1.2,s:1.95,f:()=>grade('#2a3a68',.3)}),'H@e'],
["H","Sao bác biết tên bố cháu?",.4,'t',()=>S1(CG,'H',{d:'dai',m:'shock'},{z:1.18,f:()=>grade('#2a3a68',.3)}),''],
["P","Bố cháu dạo này, có khoẻ không?",.6,'q',()=>S1(CG,'P',{m:'soft'},{f:()=>grade('#2a3a68',.3)}),''],
["H","Bố cháu mất rồi bác ạ. Mất từ trước khi cháu ra đời.",.4,'s',()=>S1(CG,'H',{d:'dai',m:'sad',ly:.3},{f:()=>grade('#2a3a68',.3)}),''],
["H","Mẹ bảo, bố đi tìm thầy của bố. Đi mãi, không về nữa.",.5,'s',()=>S1(CG,'H',{d:'dai',m:'cry',ly:.3},{z:1.16,f:()=>grade('#2a3a68',.3)}),''],
["R","Ông Khiêm ngồi sụp xuống trước cổng. Hai tay ông run lên.",.5,'s',()=>Z.S(bg(CG),()=>{hac(170,900,.95);khiem(560,860+100*ez(Z.u/.8),1.45,{...Z.o,m:'cry',ly:.6});grade('#2a3a68',.4)},{z1:1.12}),'H Q'],
["P","Sơn ơi. Sao con lại đi tìm thầy?",.6,'s',()=>S1(CG,'P',{m:'cry',ly:.5},{z:1.24,s:2,f:()=>grade('#2a3a68',.35)}),''],
["R","Sơn đi tìm thầy để làm gì? Để xin lỗi, hay để nói ra một sự thật?",3.4,'e',()=>END('SƠN ĐI TÌM THẦY ĐỂ LÀM GÌ?','XIN LỖI','NÓI SỰ THẬT','TẬP 6: CHIẾC LÔNG HẠC',E1('P','cry'),E2('H','sad',{d:'dai'})),'']];
