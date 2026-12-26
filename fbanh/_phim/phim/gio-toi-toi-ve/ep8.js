let EPN=8;
const NS='mongay';
const dam=(k='rgba(58,66,56,.9)')=>{for(let i=0;i<5;i++)bong(80+i*230,800+(i%2)*36,.66,k)};
const retre=()=>{for(let i=0;i<9;i++){const x=[20,90,170,250,830,900,970,1040,1100][i];B(x-18,-40,36,2000,10,i%2?'#4f7a3c':'#6a9a4e',4,'#2c4a22');for(let r=0;r<7;r++)B(x-22,120+r*250+(i%3)*60,44,12,4,'#2c4a22')}};
EP=[
["R","Ngôi mộ mở ra. Bên trong, không có ai.",.6,'q',()=>{Z.S(bg(NS),()=>{homo(540,900,1.15);},{z1:1.2});HK('MỞ NGÔI MỘ RA','BÊN TRONG KHÔNG CÓ AI!')},'H H@1.3'],
["R","Cả làng đứng chết lặng. Bao năm nay, họ thắp hương cho một nấm đất rỗng.",.45,'d',()=>Z.S(bg(NS),()=>{dan2(800,770,1.3,{...Z.o,m:'shock',lx:-.4});dan(300,770,1.35,{...Z.o,m:'shock',lx:.4});homo(540,1230,.85)}),'M'],
["L","Người đâu? Người nằm dưới này, đâu rồi?",.5,'t',()=>S1(NS,'L',{m:'shock',sweat:1},{z:1.16}),'H@e'],
["P","Con gái tôi, tôi đưa nó về nhà lâu rồi.",.7,'q',()=>S1(NS,'P',{m:'cold'},{z:1.2}),'H@e'],
["R","Cả nghĩa trang ồ lên. Con gái ông Thuần là Duyên, vợ của ông Lực.",.4,'d',()=>Z.S(bg(NS),()=>{luc(790,720,1.3,{...Z.o,m:'fear',lx:-.6});G(320,740,1,-.03,()=>{B(-230,-290,460,600,10,'#fffaf0',5,'#b8a888');c.save();c.beginPath();c.rect(-204,-264,408,470);c.clip();B(-210,-270,420,480,0,'#a9bccc');duyen(0,-20,1.05,{t:0,m:'smile',nb:1});c.restore();T('DUYÊN',0,256,56,'#5a4a3a')})}),'M'],
["G","Ơ, cái Duyên ôm tiền, bỏ đi theo trai cơ mà?",.4,'d',()=>S1(NS,'G',{m:'shock'}),''],
["P","Nó chưa từng bỏ đi đâu cả. Nó mất, ngay trong đêm đò chìm.",.45,'s',()=>S1(NS,'P',{m:'sad'},{z:1.14}),''],
["P","Bảy năm trước, cả làng đi đưa con gái tôi. Mà lại khóc nhầm tên người khác.",.6,'s',()=>S1(NS,'P',{m:'cry'},{z:1.2,s:1.95}),''],
["R","Bốn năm trước, hai người già đã lặng lẽ đưa Duyên về, nằm dưới gốc bưởi vườn nhà.",.5,'s',()=>PR('vuon',()=>{G(540,1130,.8,0,()=>{D('M-330 60Q-300-40 0-46Q300-40 330 60Z','#3f5a3a',5,'#1c2c1a');for(let i=0;i<9;i++)cuc(-240+i*60,20-(i%2)*18,.8)});thuan(190,900,.85,{...Z.o,m:'sad',lx:.7,ly:.6});man(890,910,.82,{...Z.o,m:'sad',lx:-.7,ly:.6});nlua(540,1240,.5,Z.t)},1.12),''],
["P","Tôi đợi mãi ngày này. Để chính tay nó, đào lên cho cả làng thấy.",.55,'t',()=>S2(NS,'P',{m:'angry'},'L',{m:'fear',sweat:1}),'H@e'],
["R","Có người chợt hỏi, thế còn cái Thắm đâu? Không một ai trả lời.",.45,'q',()=>Z.S(bg(NS),()=>{dam();man(540,800,1.45,{...Z.o,m:'fear',ly:.4})}),'M'],
["R","Nấp sau rặng tre, Thắm bịt chặt miệng, để khỏi bật khóc.",.5,'s',()=>{Z.S(bg(NS),()=>{tham(540,740,1.7,{...Z.o,m:'cry'});hand2(556,925,1.05,-1.25);retre()},{z1:1.12})},''],
["R","Rồi, một người thợ kêu lên. Ngay dưới chân bia, chỗ đất vẫn còn mới, có một vật lấp lánh.",.4,'t',()=>PR(NS,()=>{G(540,760,1.5,0,()=>{D('M-130 160V-190Q0-280 130-190V160Z',lg(-130,0,130,0,'#cfd6d9','#f2f5f6','#a3adb2'),6,'#5a666c');fitT('ĐỖ THỊ THẮM',0,-110,50,232,'#a02020')});D('M150 1010Q540 940 930 1010L980 1240H100Z','#6a4a2c',5,'#3a2614');for(let i=0;i<14;i++)O(170+(i*173)%740,1040+(i*61)%150,30,16,i%2?'#8a6844':'#573c22');B(430,1050,220,60,8,'#e0bd5a',5,'#5a3e10');for(let i=0;i<3;i++)star4(450+i*90,1040-(i%2)*30,20+14*Math.sin(Z.t*5+i*2),'#fff6c8')},1.18),'B@1.4 B@2.6'],
["R","Một chiếc hộp thiếc, khoá kín.",.5,'d',()=>PR(NS,()=>{o2(540,820,560,'rgba(255,230,140,.6)');hopthiec(540,820,1.45,.03*Math.sin(Z.t*2))},1.14),'H'],
["H","Hộp của chị Duyên!",.4,'t',()=>Z.S(bg(NS),()=>{tham(540,740,1.75,{...op('H',{m:'shock'},0)});retre()},{z1:1.14}),''],
["R","Mặt ông Lực trắng bệch. Vì ông ta cũng nhận ra nó.",.4,'t',()=>{S1(NS,'L',{m:'fear',sweat:1},{z:1.22,s:2});},'Q'],
["L","Đây là đồ của vợ tôi. Tôi là chồng, thì tôi giữ!",.4,'t',()=>S1(NS,'L',{m:'angry'},{f:()=>{hopthiec(540,1120,.95);for(const k of[-1,1])hand2(540+k*225,1140,1,k*-.5,'#742426',PLUC.skin)}}),'P'],
["K","Không được! Phải chờ anh Vinh đến đã!",.35,'t',()=>S2(NS,'K',{m:'angry'},'L',{m:'smirk'}),''],
["R","Nhưng anh Vinh không đến. Có người báo tin giả, lừa anh sang tận đầu xã bên kia.",.45,'d',()=>Z.S(bg('benkia'),()=>{vinh(540,740,1.7,{...Z.o,m:'shock',lx:Math.sin(Z.t*2)});NH('BỊ LỪA!','#a02020',1.8,340)}),'N H@1.8'],
["R","Ông Lực ôm chiếc hộp lên xe, phóng thẳng về nhà.",.4,'t',()=>Z.S(bg('cong2'),()=>{const q=ez((Z.u-Z.d+1.5)/1.8);xeden(540+1200*q,1090,1.2,q>0?Z.t*2:0);if(q>0)for(let i=0;i<6;i++)O(300-i*60+500*q,1210-(i%2)*24,60+i*8,36,'rgba(200,170,130,.4)')}),'C@.3 P@e-1'],
["P","Cái hộp ấy, là tôi giấu. Tôi định để nó đào lên, trước mặt công an. Ai ngờ, nó cao tay hơn.",.5,'s',()=>S2(NS,'P',{m:'sad'},'H',{m:'cry'}),''],
["R","Trong sân nhà ông Lực, một đống lửa đã cháy sẵn.",.4,'t',()=>PR('sanluc',()=>{lua3(540,1090,1.5,Z.t)},1.14),'F'],
["L","Đốt đi, là hết.",.9,'q',()=>Z.S(bg('sanluc'),()=>{luc(540,700,1.7,{...op('L',{m:'smirk'},0)});lua3(540,1420,1.25,Z.t);hopthiec(540,1130-20*Z.u,.8);for(const k of[-1,1])hand2(540+k*190,1150-20*Z.u,.9,k*-.5,'#742426',PLUC.skin);grade('#ffb070',.35)},{z1:1.14}),'F H@e'],
["R","Cuốn sổ sắp cháy thành tro. Thắm nên liều đến cướp lại, hay là chờ anh Vinh?",3.4,'e',()=>END('THẮM NÊN LÀM GÌ?','CHỜ ANH VINH','LIỀU CƯỚP LẠI','TẬP 9: TRONG HỘP CÓ GÌ?',E1('T','cold'),E2('H','angry')),'']];
