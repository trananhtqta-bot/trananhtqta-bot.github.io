let EPN=11;
const DT='dongtho',GI='giong';
const mic=(x,y,s)=>G(x,y,s,.12,()=>{B(-16,20,32,190,12,'#22252d');O(0,0,44,52,'#c9ced6',6,'#4a505c');for(let i=-2;i<3;i++)D(`M-40 ${i*16}H40M${i*16}-46V46`,null,2.5,'#7a828e')});
const dam=(k='rgba(44,48,62,.95)')=>{for(let i=0;i<5;i++)bong(80+i*230,1010+(i%2)*36,.66,k)};
EP=[
["R","Người chết bảy năm, đến dự tiệc của kẻ hại mình.",.6,'q',()=>{Z.S(bg(GI),()=>trummu(540,720,1.9-.1*Z.u/Z.d,Z.t),{z1:1.18});HK('NGƯỜI CHẾT 7 NĂM','ĐẾN DỰ TIỆC!')},'H T@.8'],
["R","Rằm tháng Mười. Bến sông cờ hoa đỏ rực, cả làng đến đủ.",.35,'h',()=>Z.S(bg(DT),()=>{dam('rgba(90,70,60,.92)');dan(300,840,1.05,{...Z.o,m:'smile',lx:.4});dan2(780,850,1.05,{...Z.o,m:'smile',lx:-.4})}),'M'],
["L","Bến này mà làm xong, cả làng ta cùng giàu!",.45,'h',()=>S1(DT,'L',{m:'smile'},{f:()=>{mic(720,1000,1)}}),'V'],
["R","Cuối hàng ghế, anh Vinh đã ngồi đó từ sáng sớm.",.35,'d',()=>S1(DT,'T',{m:'cold'}),''],
["G","Ơ, trời đang nắng, sao tự dưng tối sầm thế này?",.4,'d',()=>S1(GI,'G',{m:'shock',ly:-.6}),'T@e-.8'],
["R","Rồi từ dưới bến, có người chậm rãi bước lên. Áo mưa vàng, mũ trùm kín mặt.",.4,'t',()=>Z.S(bg(GI),()=>{const q=Z.u/Z.d;trummu(540,900-150*q,.9+.75*q,Z.t*2)}),'Q T@2'],
["R","Sau lưng áo, vẫn còn ba chữ. Bến đò Thắm.",.45,'t',()=>PR(GI,()=>aomua(540,760,1.3,.015*Math.sin(Z.t*2)),1.16),'H@e'],
["G","Ông Thuần bảo rồi mà. Đêm ấy, người mặc áo này, là cái Duyên!",.4,'t',()=>S1(GI,'G',{m:'fear',sweat:1},{z:1.18}),'M'],
["R","Mặt ông Lực cắt không còn giọt máu. Chiếc micro trên tay, vẫn đang bật.",.4,'q',()=>S1(GI,'L',{m:'fear',sweat:1},{z:1.2,f:()=>mic(730,960+6*Math.sin(Z.t*20),1.05)}),'Q'],
["L","Duyên... Không thể nào! Rõ ràng tao thấy mày chìm xuống sông rồi mà!",.8,'q',()=>S1(GI,'L',{m:'shock',sweat:1},{z:1.26,s:2,f:()=>mic(700,960+6*Math.sin(Z.t*22),1.1)}),'H@e'],
["R","Cả bến sông im phăng phắc. Câu ấy, vừa vang ra từ khắp các loa.",.5,'q',()=>Z.S(bg(GI),()=>{dam();loapt(250,600,1.15,-.12,Z.t);G(830,600,-1,0,()=>{});loapt(250,900,.9,.12,Z.t+.4);man(800,760,1.35,{...Z.o,m:'shock',lx:-.6})}),'M H@e'],
["T","Ông vừa nói gì? Ông nhìn thấy chị ấy chìm, đúng không?",.4,'t',()=>S2(GI,'T',{m:'angry'},'L',{m:'fear',sweat:1}),''],
["P","Bảy năm trời, mày bảo cả làng, là con gái tao bỏ đi theo trai.",.5,'s',()=>S1(GI,'P',{m:'cry'},{z:1.18}),''],
["L","Tôi... tôi nói nhầm! Người kia là ai? Bỏ mũ ra!",.45,'t',()=>S1(GI,'L',{m:'angry',sweat:1}),''],
["R","Người mặc áo vàng, từ từ kéo chiếc mũ xuống.",.5,'q',()=>Z.S(bg(GI),()=>{Z.u<Z.d*.6?trummu(540,720,1.8,Z.t):tham(540,720,1.8,{...Z.o,m:'cold',f:khoacmua})},{z1:1.18}),'P@e-1.4 H@e-1'],
["H","Tôi là Thắm. Người thứ hai, trên con đò ông đâm chìm.",.5,'t',()=>S1(GI,'H',{m:'cold',f:khoacmua},{z:1.2,s:1.95}),'H@e'],
["G","Trời ơi, cái Thắm! Nó còn sống!",.35,'t',()=>Z.S(bg(GI),()=>{dan2(790,790,1.35,{...Z.o,lx:-.6,m:'shock'});dan(340,760,1.45,{...Z.o,lx:.5,m:'cry',o:Z.X('G')})}),'M'],
["R","Lối về đã bị chặn. Ông Lực túm lấy tay Thắm, kéo chị lùi ra mép bến.",.4,'t',()=>Z.S(bg('mepben'),()=>{luc(730,720+6*Math.sin(Z.t*12),1.4,{...Z.o,m:'angry',lx:-.6,sweat:1});tham(350,790,1.35,{...Z.o,m:'fear',lx:.5,f:khoacmua});hand2(520,1080,.9,-1.2,'#742426',PLUC.skin)}),'P Q'],
["L","Đứa nào lại gần, tao cho nó xuống sông cùng tao!",.45,'t',()=>S2('mepben','L',{m:'angry',sweat:1},'H',{m:'fear',f:khoacmua}),''],
["R","Nhưng ông ta quên mất một điều. Chân bến này, chính ông ta đã hút rỗng cát từ lâu.",.4,'d',()=>PR('mepben',()=>{B(-200,800,1500,1400,0,lg(0,800,0,1300,'#5a8494','#24424e'));luc(640,430,.5,{...Z.o,m:'angry'});tham(370,445,.48,{...Z.o,m:'fear',f:khoacmua});D('M-200 660H770V900Q800 1000 760 1300V2100H-200Z',lg(0,660,0,1300,'#b08a5c','#5a4028'),8,'#3a2614');B(-200,628,990,40,4,'#c8283a');D('M790 830Q470 760 250 900Q180 1010 300 1090Q520 1160 790 1100Z','#140d08',8,'#3a2614');D('M790 1010Q560 1030 330 1030Q420 1130 790 1096Z','#2f5462');for(let i=0;i<26;i++){const q=(Z.t*.7+i*.137)%1;O(330+(i*61)%400,840+q*190,8,8,`rgba(226,186,130,${1-q*.7})`)}NH('RỖNG!','#a02020',1.8,960,.95)},1.1),'X'],
["R","Rắc một tiếng. Mặt đất dưới chân hai người, nứt toác.",.4,'t',()=>Z.u<Z.d*.45?PR('mepben',()=>{const q=cl(Z.u/Z.d*2.6);fill(lg(0,0,0,1920,'#c09a68','#6a4c30'));for(let i=0;i<30;i++)O((i*173)%1080,240+(i*71)%1100,22,11,'rgba(70,45,25,.35)');for(const p of['M540 300L480 420 610 600 500 800 620 1000 520 1300','M610 600L800 690 960 640 1100 740','M500 800L320 860 210 800 -40 900','M480 420L300 380 160 460'])D(p,null,(p[1]=='5'&&p[2]=='4'?70:34)*q+4,'#160e08')},1.2):PR('mepben',()=>{const q=cl(Z.u/Z.d*1.4);c.save();c.beginPath();c.rect(-100,0,1300,2000);c.clip();D(`M540 ${1140}L${500} 1200 570 1260 490 1330 560 1420 500 1520`,null,14+60*q,'#160e08');D(`M540 1140L700 1190 760 1290M500 1200L330 1250 260 1360`,null,8+30*q,'#160e08');c.restore();luc(735,740+40*q+6*Math.sin(Z.t*30),1.3,{...Z.o,m:'shock',r:.1*q});tham(345,790+40*q+6*Math.sin(Z.t*28),1.3,{...Z.o,m:'shock',r:-.1*q,f:khoacmua})},1.14),'G@.2 K@.1 H@e'],
["H","Anh Tùng ơi!",.6,'t',()=>{Z.S(bg('mepben'),()=>tham(540,720+120*ez(Z.u/Z.d),1.8,{...op('H',{m:'shock',f:khoacmua},0),r:.12}),{z1:1.2})},'H@e'],
["R","Cả hai rơi xuống sông. Tùng nên cứu cả hai người, hay chỉ cứu vợ mình?",3.4,'e',()=>END('TÙNG NÊN CỨU AI?','CỨU CẢ HAI','CHỈ CỨU VỢ','TẬP CUỐI: AI TRẢ GIÁ?',E1('K','sad'),E2('H','cry',{f:khoacmua})),'']];
