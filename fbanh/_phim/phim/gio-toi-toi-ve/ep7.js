let EPN=7;
const HD=()=>{BG.nhangoi(Z.t)},TR='trucban',NS='mongay';
const banT=()=>{B(-60,1190,1200,900,0,lg(0,1190,0,1600,'#a87c50','#5a3c22'));B(-60,1176,1200,28,0,'#c89a66')};
const hoso=(x,y,s,r)=>G(x,y,s,r,()=>{B(-330,-400,660,800,10,'#fffdf4',5,'#b8b09a');T('GIẤY CHỨNG TỬ',0,-320,64,'#2a3a5a');D('M-220-270H220',null,4,'#2a3a5a');B(-280,-230,220,280,6,'#c3ced6',4,'#8a949c');c.save();c.beginPath();c.rect(-276,-226,212,272);c.clip();tham(-170,-90,.72,{t:0,m:'smile',nb:1,d:'xua'});c.restore();T('ĐỖ THỊ',120,-160,56,'#1c2c78');T('THẮM',120,-90,66,'#1c2c78');T('27 tuổi',120,-14,42,'#555',{w:700});for(let i=0;i<4;i++)B(-280,96+i*52,i%2?420:560,13,5,'#d8d2c6');G(170,300,1,-.18,()=>{B(-130,-46,260,92,10,null,7,'#c0303a');T('ĐÃ MẤT',0,3,52,'#c0303a')})});
EP=[
["L","Nhắn với cái Thắm. Giỗ năm sau, sẽ là giỗ thật.",.6,'t',()=>{Z.S(HD,()=>luc(540,730,1.8,{...op('L',{m:'smirk'},0)}),{z1:1.14});HK('GIỖ NĂM SAU','SẼ LÀ GIỖ THẬT!')},'H'],
["R","Mười một giờ đêm. Ông Lực đến tận nhà bà Mận. Ông ta đã biết, Thắm còn sống.",.4,'t',()=>S2(HD,'L',{m:'smirk'},'B',{m:'fear'}),'H@e'],
["B","Con tôi mất bảy năm rồi. Ông say à?",.35,'d',()=>S1(HD,'B',{m:'angry'}),''],
["L","Có người mách tôi cả rồi. Nốt ruồi dưới mắt ấy, lẫn vào đâu được.",.45,'t',()=>S1(HD,'L',{m:'smirk'},{z:1.18}),''],
["L","Đúng sáu giờ sáng mai, máy xúc của tôi sẽ dời ngôi mộ ấy. Giấy tờ, tôi có đủ.",.5,'t',()=>Z.S(HD,()=>{luc(340,740,1.45,{...op('L',{m:'cold'},.4)});G(815,850,.6,.06,()=>{B(-300,-390,600,780,10,'#fffdf4',5,'#b8b09a');T('THÔNG BÁO',0,-300,76,'#a02020');T('DI DỜI MỘ',0,-210,76,'#a02020');for(let i=0;i<4;i++)B(-240,-120+i*56,i%3?480:400,14,5,'#d8d2c6');B(-240,140,480,130,12,'#ffe39a');T('6 GIỜ SÁNG',0,208,72,'#8c0f1c')})}),'P H@e'],
["R","Ông ta đi rồi, Thắm mới dám bước ra. Chị cùng Tùng, chạy thẳng đến công an xã.",.4,'t',()=>{Z.S(bg('ngo'),()=>{const q=Math.sin(Z.t*9)*10;tung(730,740+q,1.35,{...Z.o,m:'fear',lx:-.4});tham(350,790-q,1.4,{...Z.o,m:'fear',lx:.4})});grade('#38447a',.7)},'P'],
["R","Trực đêm hôm ấy là anh Vinh, vừa chuyển về xã được ba tháng.",.4,'d',()=>S1(TR,'T',{m:'n'},{f:()=>{banT();NH('CÔNG AN XÃ MỚI VỀ','#a06a1c',.4,470)}}),''],
["H","Tôi là Đỗ Thị Thắm. Tôi đến để trình báo.",.45,'d',()=>S1(TR,'H',{m:'cold'},{f:banT}),''],
["T","Theo giấy tờ, thì chị Thắm, đã mất bảy năm rồi.",.6,'q',()=>PR(TR,()=>{hoso(540,835,1.05,-.03)},1.14),'H@e'],
["H","Nhưng tôi đang ngồi ngay trước mặt anh đây.",.5,'d',()=>S1(TR,'H',{m:'cry'},{z:1.18,f:banT}),''],
["R","Anh Vinh nhìn tấm ảnh trong hồ sơ. Rồi nhìn lên, nốt ruồi dưới mắt chị.",.5,'q',()=>S2(TR,'T',{m:'shock'},'H',{m:'sad'},{f:banT}),'Q'],
["T","Tôi tin chị. Nhưng muốn bắt người, thì phải có chứng cứ.",.4,'d',()=>S1(TR,'T',{m:'soft'},{f:banT}),''],
["H","Có một cuốn sổ. Nhưng mà, mất rồi.",.5,'s',()=>S1(TR,'H',{m:'sad',ly:.5},{f:banT}),''],
["R","Cùng lúc ấy ở nhà, bà Mận nắm chặt lấy tay ông Thuần.",.35,'d',()=>S2(HD,'B',{m:'fear'},'P',{m:'cold'}),''],
["B","Bác ơi. Cái thứ ở dưới ngôi mộ ấy, không thể để nó lấy được.",.5,'t',()=>S1(HD,'B',{m:'fear'},{z:1.16}),''],
["P","Bà cứ để cho nó đào.",.7,'q',()=>S1(HD,'P',{m:'cold'},{z:1.2,s:1.95}),'H@e'],
["R","Hai người không biết, sau cánh cửa, có một bóng người đứng nghe.",.5,'d',()=>PR(HD,()=>{B(300,330,480,960,4,'#0c0a12',16,'#7a5236');c.save();c.beginPath();c.rect(300,330,480,900);c.clip();bong(610,860,1.05,'rgba(52,44,66,.98)');O(585,872,8,8,'#fff');O(640,872,8,8,'#fff');c.restore();G(300,330,1,0,()=>D('M0 0L190 60V900L0 960Z','#6a4228',8,'#3a2010'))},1.16),'C@.5 Q'],
["R","Sáu giờ sáng. Cả làng kéo nhau ra nghĩa trang.",.4,'t',()=>{Z.S(bg(NS),()=>{for(let i=0;i<4;i++)bong(140+i*265,850+(i%2)*40,.75,'rgba(58,66,56,.9)');mayxuc(480,1110,.85,0)})},'X'],
["G","Mộ người ta mà cũng xúc. Ác quá đi mất!",.35,'t',()=>Z.S(bg(NS),()=>{dan2(780,790,1.35,{...Z.o,lx:-.6,m:'sad'});dan(340,770,1.45,{...Z.o,lx:.5,m:'angry',o:Z.X('G')})}),'M'],
["B","Tôi xin ông. Đừng động vào mộ con tôi!",.4,'s',()=>Z.S(bg(NS),()=>{mo(760,1000,1);man(330,770,1.45,{...op('B',{m:'cry'},.5)})},{z1:1.12}),''],
["L","Xúc đi.",.6,'t',()=>S1(NS,'L',{m:'cold'},{z:1.2,s:2}),'H@e'],
["R","Chiếc gầu sắt cắm phập xuống đất. Đúng lúc ấy, ông Thuần mỉm cười.",.9,'t',()=>{if(Z.u<Z.d*.45)Z.S(bg(NS),()=>{const q=ez(Z.u/.9);mo(800,1110,.8);mayxuc(330,1010,.9,q);if(q>.9)for(let i=0;i<9;i++)O(790+(i-4)*46,1150-70*Math.sin(cl((Z.u-.8)/.6)*3.14)*(1+i%3*.4),20,16,'#7a5a38')});else S1(NS,'P',{m:'smile'},{z:1.2})},'X H@.8 Q@2'],
["R","Vì sao ông Thuần lại cười? Vì ông đã bỏ cuộc, hay vì ông chờ ngày này lâu rồi?",3.4,'e',()=>END('VÌ SAO ÔNG CƯỜI?','CHỜ NGÀY NÀY','ĐÃ BỎ CUỘC','TẬP 8: DƯỚI MỘ CÓ GÌ?',E1('P','smile'),E2('P','sad')),'']];
