let EPN=1;
const KN={k:1,non:1},rap=()=>BG.rapco(Z.t);
const ngoi=(o={})=>tham(540,760,1.7,{...Z.o,...KN,...o});
const banan=()=>{B(-60,1240,1200,900,0,lg(0,1240,0,1600,'#8a5230','#4a2816'));mamco(540,1270,1.25,Z.t)};
EP=[
["R","Hôm nay, chị về ăn giỗ của chính mình.",.5,'d',()=>{Z.S(bg('bantho'),()=>{},{z1:1.12});tham(540,1130,1.35,{...Z.o,...KN,ly:-.2,m:'cold'});HK('HÔM NAY GIỖ TÔI','TÔI VỀ ĂN CỖ!')},'H'],
["R","Bảy năm trước, cả làng khóc đưa chị Thắm, cô lái đò trên sông Trà Lý.",.4,'s',()=>PR('benkia',()=>{dona(540,1130,1.1,.02*Math.sin(Z.t*1.4),()=>tham(540-540,-250,.95,{...Z.o,m:'smile',d:'xua',non:1}));NH('CÔ LÁI ĐÒ TRÀ LÝ','#2f6f8a',.5,320)}),'P'],
["R","Vậy mà hôm nay, chị ngồi ngay mâm cuối, đội nón lá, đeo khẩu trang kín mít.",.4,'d',()=>Z.S(rap,()=>{ngoi({m:'n',lx:Math.sin(Z.t*1.3)});banan()},{z1:1.1}),''],
["R","Trên bàn thờ là ảnh chị. Dưới ảnh, là đĩa cá kho chị thích nhất.",.4,'s',()=>PR('bantho',()=>G(540,1020,1.5,0,()=>{B(-260,-40,520,40,8,'#5a2a16');O(0,-46,200,46,'#fff',5,'#8a9ab0');O(0,-52,160,32,'#7a3a1a');for(const k of[-1,1])D(`M${k*70-60}-56Q${k*70}-92 ${k*70+50}-56L${k*70+80}-76V-40L${k*70+50}-54Q${k*70}-24 ${k*70-60}-56Z`,'#c8763c',3,'#5a2a10');khoi(-20,-100,Z.t)}),1.14),''],
["G","Khổ, cái Thắm mất trẻ quá. Đò chìm ngay giữa đêm bão.",.4,'s',()=>S2('sanco','G',{m:'sad'},'H',{m:'cold',...KN}),'M'],
["H","Tôi có chết đâu. Tôi đang ngồi ngay đây này.",.5,'d',()=>S1(rap,'H',{...KN,m:'cold'},{z:1.18}),'H@e'],
["R","Người bưng mâm ra, là Tùng, chồng chị. Mới bảy năm, tóc anh đã bạc hai bên.",.4,'s',()=>S1('sanco','K',{m:'sad',ly:.6},{y:680,s:1.7,f:()=>mamco(540,1140,1.1,Z.t)}),''],
["R","Đi ngay cạnh anh, là Lụa. Em gái ruột của chị.",.45,'d',()=>S2('sanco','Y',{m:'soft'},'K',{m:'n'}),''],
["R","Trong túi áo chị, có một tấm thiệp cưới. Chú rể Tùng. Cô dâu Lụa.",.5,'t',()=>PR('sanco',()=>{grade('#806050',.4);thiep(540,720,1.05,-.03+.02*Math.sin(Z.t*2));}),'P H@e-1.2'],
["H","Chồng tôi, cưới em gái tôi. Đúng ba ngày nữa.",.6,'t',()=>S1(rap,'H',{...KN,m:Z.u>1.6?'cry':'cold'},{z:1.2}),'H@e'],
["R","Nhưng lạ lắm. Cả đám giỗ, không một ai nhắc đến đám cưới.",.5,'d',()=>Z.S(bg('sanco'),()=>{dan(200,700,.95,{...Z.o,m:'n',lx:.6});dan2(880,700,.95,{...Z.o,m:'n',lx:-.6});man(540,680,1.05,{...Z.o,m:'sad'});B(-60,1180,1200,900,0,lg(0,1180,0,1600,'#8a5230','#4a2816'));mamco(540,1200,1.3,Z.t)},{z1:1.06}),'M'],
["R","Rồi một con bé chạy ra, tay xách ấm nước chè.",.35,'w',()=>S1('sanco','N',{m:'smile'},{y:760,s:1.7,f:()=>G(540,1180,1,0,()=>{B(-100,-90,200,170,60,'#e8e2d2',6,'#8a7a5a');D('M96-30L170-90 150-110',null,26,'#e8e2d2');D('M-90-60Q0-230 90-60',null,12,'#8a5a34');O(0,-92,70,18,'#c9bfa4',5,'#8a7a5a')})}),''],
["N","Cô ơi, cô uống nước ạ. Cô là bạn của mẹ cháu à?",.45,'w',()=>S2('sanco','N',{m:'smile'},'H',{...KN,m:'soft'}),''],
["R","Bé Na. Ngày chị đi, con mới hai tuổi.",.5,'s',()=>S1(rap,'H',{...KN,m:'cry'},{z:1.16}),''],
["H","Ừ. Cô là bạn của mẹ cháu. Bạn thân lắm.",.5,'s',()=>S1(rap,'H',{...KN,m:'cry',ly:.4},{z:1.1}),''],
["N","Áo len này đẹp không cô? Sinh nhật năm nào, cũng có người gửi cho cháu.",.45,'w',()=>S1('sanco','N',{m:'smile'},{y:640,s:1.75}),''],
["R","Chị cúi mặt. Từng mũi len ấy, là chính tay chị đan.",.6,'s',()=>PR('nhangoi',()=>{G(540,820,1,0,()=>{D('M-330-200Q0-260 330-200L300 260Q0 330-300 260Z',lg(0,-220,0,300,'#ffcf5a','#e39a2a'),6,'#9a6010');for(let r=0;r<6;r++)for(let i=0;i<9;i++)if(r*9+i<54*cl(.55+Z.u*.14))D(`M${-268+i*62} ${-150+r*66}l20 20 20-20`,null,8,'rgba(255,255,255,.6)')});for(const k of[-1,1])G(540+k*250,1010,1,k*-.35+.05*Math.sin(Z.t*6+k),()=>{B(-10,-330,20,420,10,'#c98a52',3,'#7a4a24');hand2(20*k,110,1.05,k*-.2)})}),''],
["R","Đúng lúc ấy, một cơn gió thốc qua sân. Chiếc nón lá bay đi.",.4,'t',()=>{Z.S(bg('sanco'),()=>{const q=ez((Z.v+1.5)/.7);tham(540,760,1.75,{...Z.o,k:1,m:q>.3?'shock':'n'});if(q<1)nonla(540+760*q,722-420*q,1.75,q*2.4)});for(let i=0;i<14;i++)G((i*197+Z.t*900)%1300-100,300+(i*83)%800+30*Math.sin(Z.t*5+i),1,Z.t*6+i,()=>O(0,0,20,9,i%2?'#7fb85e':'#c9a04a'))},'P P@e-1.4'],
["N","Cô ơi, cô có nốt ruồi, giống hệt mẹ cháu trong ảnh.",.6,'q',()=>Z.S(bg('sanco'),()=>{tham(690,800,1.5,{...Z.o,k:1,m:'fear',lx:-.7});na(280,900,1.35,{...Z.o,m:'shock',lx:.8,o:Z.X('N')});const q=bk((Z.v+1.1)/.3);if(q>0)G(690+93,800+74,Math.max(q,.01),0,()=>O(0,0,46,46,null,8,'#ff4d62'))},{z1:1.16}),'H@e'],
["R","Cả sân cỗ im bặt. Bà Mận, mẹ ruột chị, từ từ đứng dậy.",.7,'q',()=>S1('sanco','B',{m:'shock'},{z:1.2,y:900-180*ez((Z.u-1.6)/1)}),'Q H@e'],
["R","Theo bạn, Thắm nên tháo khẩu trang, hay là bỏ chạy?",3.4,'e',()=>END('CHỊ NÊN LÀM GÌ?','THÁO RA','BỎ CHẠY','TẬP 2: AI TRONG MỘ?',E1('H','cry',{k:1}),E2('H','fear',{k:1,non:1})),'']];
