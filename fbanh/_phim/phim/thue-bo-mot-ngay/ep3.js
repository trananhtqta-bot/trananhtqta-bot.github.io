let EPN=3;
const NK='khach',KT='khacht',CG='congp',NT='ngotro',V={d:'vest'};
const haihac=()=>{hac(170,900,.95);hac(910,900,.95,-1)};
EP=[
["R","Khách lần đầu đến nhà, mà biết rõ từng cái cầu dao.",.55,'d',()=>{Z.S(bg(KT),()=>{khiem(540,760,1.7,{...Z.o,...V,m:'cold',lx:Math.sin(Z.t)*.7});grade('#2a3a68',.5)},{z1:1.14});HK('LẦN ĐẦU ĐẾN NHÀ','MÀ THUỘC NHƯ NHÀ MÌNH!')},'H'],
["B","Ông vừa gọi ông ấy là gì đấy?",.4,'t',()=>S2(NK,'B',{m:'cold'},'L',{m:'fear',sweat:1},{f:bankhach}),''],
["L","Thấy... tôi thấy khay trà trơn quá, nên đánh rơi thôi mà.",.4,'h',()=>S1(NK,'L',{m:'fear',sweat:1,lx:-.7}),'L@e'],
["R","Ông Cường cúi xuống nhặt mảnh vỡ. Hai bàn tay, run bần bật.",.4,'d',()=>PR(NK,()=>{vobat(540,1130,1.25,1);for(const k of[-1,1])hand2(540+k*300+Math.sin(Z.t*38+k)*6,1130,1.1,k*-.75,'#f2efe8',QCUONG.skin)},1.14),'Q'],
["R","Đúng lúc ấy, ngoài trời nổ một tiếng sét. Cầu dao nhảy, cả nhà tối om.",.4,'t',()=>{const v=Z.u-Z.d*.42,D2=v>0;Z.S(()=>D2?BG.khacht(Z.t):BG.khach(Z.t),()=>{phuong(320,780,1.35,{...Z.o,m:D2?'shock':'n'});dat(765,770,1.35,{...Z.o,m:D2?'shock':'n'});bankhach();if(D2)grade('#1c2648',.88)});flash(1-Math.abs(v)*5)},'T@1.7'],
["P","Cái cầu dao, nằm sau tủ bạc. Để tôi đi.",.4,'q',()=>Z.S(bg(KT),()=>{khiem(540,730,1.75,{...op('P',{...V,m:'cold'},0)});grade('#2a3868',.72)},{z1:1.14}),''],
["R","Ông bước đi trong bóng tối, mà không va phải một cái ghế nào.",.35,'q',()=>Z.S(bg(KT),()=>{const q=Z.u/Z.d;khiem(900-560*q,790+Math.abs(Math.sin(Z.t*5))*-14,1.35,{...Z.o,...V,m:'n',lx:-.8});grade('#1c2850',.82)}),'D@.4 D@1.2 D@2 D@2.8'],
["R","Một lát sau, đèn sáng trở lại. Cả nhà nhìn ông, không ai nói câu nào.",.45,'d',()=>{const v=Z.u-1.1,s=v>0;Z.S(()=>s?BG.khach(Z.t):BG.khacht(Z.t),()=>{phuong(190,820,1.05,{...Z.o,m:'shock',lx:.7});dat(540,800,1.1,{...Z.o,m:'shock'});ngan(890,820,1.05,{...Z.o,d:'dai',m:'shock',lx:-.7});bankhach();if(!s)grade('#1c2648',.88)});flash(.7-Math.abs(v)*5)},'K@1'],
["Y","Bác đến đây lần đầu, sao bác biết cầu dao ở chỗ ấy?",.4,'t',()=>S1(NK,'Y',{m:'smirk'},{z:1.16}),'H@e'],
["R","Người vừa hỏi là Kiều, cô gái bà Phượng muốn lấy làm con dâu.",.35,'d',()=>S2(NK,'B',{m:'smile'},'Y',{m:'smirk'},{f:bankhach}),''],
["P","Nhà xây kiểu cũ, cầu dao hay để sau tủ lắm.",.4,'d',()=>S1(NK,'P',{...V,m:'n'}),''],
["R","Câu ấy không sai. Nhưng Ngân để ý. Ông chưa hề trả lời câu hỏi.",.45,'q',()=>S2(NK,'H',{d:'dai',m:'cold'},'P',{...V,m:'n'}),'H@e'],
["R","Lúc ra về, ông Khiêm dừng trước cổng, đưa tay định sờ vào con hạc.",.3,'q',()=>PR(CG,()=>{hac(650,840,1.6,-1);const q=ez(Z.u/Z.d);hand2(150+190*q,860,1.1,1.45,'#33436a',QKHIEM.skin)},1.12),''],
["L","Đừng! Không ai được động vào nó!",.35,'t',()=>S1(CG,'L',{m:'angry',sweat:1},{z:1.2,s:2}),'H'],
["B","Đôi hạc xấu xí ấy, tôi bảo vứt mấy chục năm nay, ông ấy có cho đâu.",.35,'h',()=>Z.S(bg(CG),()=>{haihac();phuong(540,760,1.6,{...op('B',{m:'smirk'},0)})}),''],
["B","À, ông thông gia này. Mười ngày nữa, ta làm lễ ăn hỏi luôn nhé!",.4,'h',()=>S2(CG,'B',{m:'smile'},'H',{d:'dai',m:'shock'}),'B@e-.3'],
["H","Chết rồi bác ơi. Hợp đồng, có mỗi một ngày thôi mà.",.35,'h',()=>S2(CG,'H',{d:'dai',m:'fear',sweat:1},'P',{...V,m:'n'}),''],
["P","Thì làm tiếp. Mỗi ngày, trả tôi một bát bún cá.",.4,'w',()=>Z.S(bg(CG),()=>{khiem(330,770,1.4,{...op('P',{...V,m:'smile'},.4)});bun(780,930,.95,Z.t)}),''],
["R","Ngân cười. Cô không biết, phía sau lưng, Kiều đang giơ điện thoại lên chụp.",.4,'t',()=>Z.S(bg(CG),()=>{kieu(540,740,1.7,{...Z.o,m:'smirk'});G(700,1060,.42,-.08,()=>{B(-150,-280,300,560,40,'#15151d',10,'#3b3b4a');O(-80,-210,34,34,'#3a5a9a',8,'#0a0a10')});hand2(745,1150,.8,-.3,'#ffffff',QKIEU.skin,900)},{z1:1.12})||flash(.9-Math.abs(Z.u-Z.d*.8)*6),'C@e-.8'],
["R","Đêm ấy mưa to. Có người đứng đợi ông Khiêm ở đầu ngõ, ướt như chuột lột.",.35,'d',()=>PR(NT,()=>{bong(700,820,1.05,'rgba(10,12,22,.96)');rain(Z.t,60,.5)},1.16),'R'],
["R","Là ông Cường. Ông chủ tiệm bạc giàu nhất phố, quỳ sụp xuống giữa mưa.",.4,'q',()=>Z.S(bg(NT),()=>{khiem(270,640,1.3,{...Z.o,m:'sad',lx:.6,ly:.6});cuong(770,860+90*ez((Z.u-1.4)/.6),1.25,{...Z.o,m:'cry',lx:-.6,ly:-.5,f:uot2});B(-200,1330,1500,900,0,lg(0,1330,0,1600,'rgba(9,13,24,0)','#0a0e1a'));rain(Z.t,80,.5)},{z1:1.12}),'R H@1.7'],
["L","Thầy ơi. Hai mươi tám năm rồi, con nợ thầy một lời xin lỗi.",.7,'s',()=>{S1(NT,'L',{m:'cry',ly:-.4,f:uot2},{z:1.2,s:1.95})},'R'],
["R","Ông Cường xin lỗi vì chuyện gì? Cướp nhà của thầy, hay đang giấu một bí mật?",3.4,'e',()=>END('XIN LỖI VÌ GÌ?','CƯỚP NHÀ','GIẤU BÍ MẬT','TẬP 4: BỊ BẮT QUẢ TANG',E1('L','cry'),E2('L','fear')),'']];
