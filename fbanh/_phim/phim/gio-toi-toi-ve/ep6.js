let EPN=6;
const XD=()=>{BG.xuong(Z.t);o2(540,1000,900,'rgba(255,180,90,.3)')},XS='xuongs';
const den1=()=>nlua(885,1225,.9,Z.t);
EP=[
["R","Bảy năm, đêm nào anh cũng thắp đèn, chờ người vợ đã chết.",.5,'s',()=>{Z.S(bg('bendem'),()=>{tung(470,800,1.45,{...Z.o,m:'sad',lx:.6});nlua(850,1090,1.1,Z.t)},{z1:1.12});HK('ĐÊM NÀO CŨNG THẮP ĐÈN','CHỜ VỢ ĐÃ CHẾT!')},'H'],
["R","Cả làng đều cười anh khờ. Mưa bão thế nào, anh cũng xách đèn ra bến.",.4,'s',()=>PR('bendem',()=>{bong(540,900,1.05,'rgba(10,12,22,.95)');nlua(760,1130,.85,Z.t);rain(Z.t,110,.45)},1.12),'R'],
["K","Ai cũng bảo, người nằm dưới mộ là em. Chỉ có anh là không tin.",.45,'s',()=>S1(XD,'K',{m:'sad'},{f:den1}),''],
["H","Sao anh không hỏi mẹ?",.35,'s',()=>S1(XD,'H',{m:'sad'},{f:den1}),''],
["K","Anh hỏi rồi. Mẹ chỉ bảo, thôi quên nó đi, mà nuôi con cho tốt.",.45,'s',()=>S2(XD,'K',{m:'sad'},'H',{m:'cry'}),''],
["R","Thắm lật tấm ván đáy đò lên. Ở đó có cái hốc nhỏ, nơi Duyên giấu hộp thiếc.",.4,'t',()=>PR(XD,()=>{B(130,560,820,560,10,'#6a4426',8,'#2c180c');for(let i=0;i<4;i++)D(`M130 ${670+i*112}H950`,null,5,'rgba(30,14,6,.6)');B(330,690,420,280,8,'#0c0704',8,'#2c180c');G(540,650-190*ez(Z.u/1.6),1,-.12*ez(Z.u/1.6),()=>B(-230,-60,460,130,6,'#a8703e',6,'#4a2a14'));hand2(860,1130,1,-.5)}),'C@.4 K@1'],
["R","Nhưng bên trong, trống không.",.8,'q',()=>PR(XD,()=>{B(130,560,820,560,10,'#6a4426',8,'#2c180c');for(let i=0;i<4;i++)D(`M130 ${670+i*112}H950`,null,5,'rgba(30,14,6,.6)');B(290,640,500,370,8,'#0c0704',8,'#2c180c');T('TRỐNG KHÔNG!',540,826,64,'#ff5a5a')},1.2),'H'],
["H","Mất rồi. Không có cuốn sổ ấy, thì lấy gì mà tố cáo lão Lực?",.4,'t',()=>S1(XD,'H',{m:'fear'},{z:1.16,f:den1}),''],
["H","Hôm anh kéo đò lên, có ai ở đó không?",.35,'d',()=>S1(XD,'H',{m:'cold'},{f:den1}),''],
["K","Chỉ có mỗi ông Thuần, ra phụ anh một tay.",.6,'d',()=>Z.S(XD,()=>{tung(330,760,1.4,{...op('K',{m:'n'},.4)});G(790,700,.001+bk((Z.u-.5)/.3),.03,()=>{B(-200,-250,400,500,10,'#fffaf0',5,'#b8a888');c.save();c.beginPath();c.rect(-176,-226,352,390);c.clip();B(-180,-230,360,400,0,'#4a5a70');thuan(0,-20,.9,{t:0,m:'cold',nb:1});c.restore();T('ÔNG THUẦN',0,208,42,'#5a4a3a')})}),'H@e'],
["R","Trời vừa sáng, ngoài sân đã có tiếng chân chạy lạch bạch.",.35,'w',()=>S1(XS,'H',{m:'shock',lx:.8},{}),'K K@.4'],
["N","Bố ơi, cơm bà nấu này! Ơ, cô có nốt ruồi!",.4,'w',()=>S1(XS,'N',{m:'smile'},{y:760,s:1.7,f:()=>G(540,1200,1,0,()=>{B(-120,-70,240,130,26,'#c9ced6',5,'#7a828c');B(-130,-96,260,40,16,'#e6eaee',5,'#7a828c');D('M-100-90Q0-210 100-90',null,12,'#8a929c')})}),''],
["H","Cô... cô đến nhờ bố cháu, sửa hộ cái thuyền.",.45,'s',()=>S2(XS,'H',{m:'fear'},'N',{m:'smile'}),''],
["N","Đêm nào bố cháu cũng ra bến thắp đèn. Bố bảo, để mẹ nhìn thấy đường mà về.",.5,'s',()=>S1(XS,'N',{m:'soft'},{y:700,s:1.75}),''],
["N","Nhưng mà lỡ mẹ cháu về thật, mẹ có nhận ra cháu không hả cô?",.6,'s',()=>S1(XS,'N',{m:'sad'},{y:690,s:1.8,z:1.16}),''],
["H","Có chứ. Mẹ nào, cũng nhận ra con mình.",.6,'s',()=>S1(XS,'H',{m:'cry'},{z:1.16}),''],
["R","Con bé cười toe, rồi chạy đi. Nó không biết, người vừa trả lời, chính là mẹ nó.",.6,'s',()=>Z.S(bg(XS),()=>{na(800+260*ez((Z.u-1.4)/1.6),860,1.2,{...Z.o,m:'smile'});tham(340,760,1.5,{...Z.o,m:'cry',lx:.8})}),''],
["R","Tối hôm ấy, Lụa đứng chặn ngay trước cửa xưởng.",.4,'t',()=>S1(XD,'Y',{m:'angry'},{z:1.14}),'H'],
["Y","Anh mượn tên em, để gọi chị ấy về. Anh có hỏi em một câu nào không?",.4,'t',()=>S2(XD,'Y',{m:'cry'},'K',{m:'sad'}),''],
["K","Anh xin lỗi. Trước giờ, anh chỉ coi em là em gái.",.45,'s',()=>S1(XD,'K',{m:'sad',ly:.5},{f:den1}),''],
["Y","Bảy năm em chăm con cho chị ấy. Bảy năm đấy, anh biết không?",.5,'s',()=>S1(XD,'Y',{m:'cry'},{z:1.18}),''],
["R","Lụa bỏ chạy giữa đêm. Rồi cô dừng lại, trước cổng nhà ông Lực.",.8,'t',()=>PR('nhaluc',()=>{lua(540,1010,1.15,{...Z.o,m:'cold'});},1.14),'Q H@e'],
["R","Lụa đến đó để làm gì? Để tố cáo chị gái, hay để trả một món nợ?",3.4,'e',()=>END('LỤA ĐẾN LÀM GÌ?','TRẢ NỢ CŨ','TỐ CÁO CHỊ','TẬP 7: MÁY XÚC MỞ MỘ',E1('Y','sad'),E2('Y','angry')),'']];
