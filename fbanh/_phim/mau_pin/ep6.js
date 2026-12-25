let EPN=6;PIN=[50,30,17];
const goi=(n)=>{T('ĐANG GỌI',0,-240,44,'#9fc8ff');T('THỊNH',0,-130,110,'#fff');O(0,60,96,96,'#c8283c');T(String(n),0,66,110,'#fff');T('CUỘC',0,200,48,'#fff')};
EP=[
["R","Cha gọi con mười ba cuộc. Con đứng ngay ngoài cửa.",.4,'t',()=>{Z.S(()=>BG.kho(Z.t,1),()=>{ngh(300,900,1.3,{...Z.o,m:'fear',lx:.9});B(560,-40,24,2000,0,'#8fb4cc');c.globalAlpha=.2;B(584,-40,600,2000,0,'#cfe8ff');c.globalAlpha=1;thi(830,720,1.3,{...Z.o,m:'cold',lx:-.8})});HK('CHA GỌI 13 CUỘC','CON ĐỨNG NGOÀI CỬA')},'H'],
["R","Tối hôm ấy, ông Nghĩa lục két tìm sổ sách.",.35,'d',()=>S1('kt','P',{m:'n',ly:.6},{y:620,s:1.5,f:()=>{B(190,1010,700,520,20,'#4a5462',10,'#262c36');B(240,1060,600,420,8,'#1a1e26');for(let k=0;k<5;k++)B(270+k*70,1240,54,230,4,['#c8503c','#3f6fa8','#e0a83c'][k%3])}}),''],
["R","Đáy két rơi ra một lá thư, bị giấu suốt mười chín năm.",.45,'d',()=>PR('kt',()=>{const q=ez(Z.u/1);thu(540,300+q*470,1.2,-.4+.34*q);if(Z.u>1.8)G(540,1130,bk((Z.u-1.8)/.3)+.001,-.03,()=>{B(-330,-56,660,112,20,'#c8283c');T('GIẤU 19 NĂM',0,4,66,'#fff')})}),'P@.9 H@1.8'],
["R","Ông đọc xong, ôm ngực, loạng choạng xuống kho lạnh.",.4,'t',()=>S1('kho','P',{m:'fear',sweat:1,r:.05*Math.sin(Z.t*3)},{f:()=>tay(610,1200,.8,-.5,'#7a7f8a')}),'Q'],
["R","Ông khuỵu xuống, bấm gọi cho con trai cả.",.35,'q',()=>PR('kho',()=>{dt(540,720,1.1,.03,1,()=>goi(1));tay(740,1180,1.1,-.4,'#7a7f8a')}),'N@.8 Q'],
["R","Một cuộc. Năm cuộc. Mười ba cuộc.",.5,'q',()=>PR('kho',()=>dt(540,720,1.15,-.02,1,()=>goi(Z.u<1?1:Z.u<1.9?5:13)),1.14),'N N@1 N@1.9'],
["R","Thịnh đứng ngoài cửa kính. Điện thoại sáng trong tay.",.4,'d',()=>S1('kho','T',{m:'cold',ly:.5},{y:640,f:()=>{G(540,1200,.55,0,()=>dt(0,0,1,0,1,()=>{T('BA',0,-120,150,'#fff');T('13 cuộc gọi nhỡ',0,60,48,'#ff8a8a')}));c.globalAlpha=.14;D('M-100 200L500-100 700-100-100 700ZM300 1900L1200 600 1200 900 600 1900Z','#fff');c.globalAlpha=1}}),'N'],
["P","Thịnh ơi, gọi cấp cứu cho ba.",.7,'q',()=>{S1('kho','P',{m:'fear',r:.12},{y:800});grade('#8fa8c8',.3)},'Q'],
["R","Hắn nhìn cha mình. Rồi tắt đèn, khép cửa, bỏ đi.",1,'d',()=>{const off=Z.u>1.7;Z.S(()=>BG.kho(Z.t,off),()=>off?bong(540,760,1.7-.12*(Z.u-1.7)):thi(540,715,1.85,op('T',{m:'cold'})));if(off)flash(cl((Z.u-2.4)/1),'#000')},'K@1.7 H@1.7'],
["R","Cùng lúc đó, tôi chở Hạ lao đi giữa phố.",.35,'t',()=>{Z.S(()=>{c.save();c.translate(-((Z.t*500)%170),0);BG.mua(Z.t);c.restore()},()=>{G(540,1000,1,0,()=>{});c.save();c.beginPath();c.rect(-200,-200,1500,1400);c.clip();min(610,800,.95,{...Z.o,m:'angry',lx:.8});ha(400,830,.9,{...Z.o,m:'fear',lx:.8});c.restore();xem(520,1210,1.5,Z.t)});for(let k=0;k<12;k++)B(1080-((k*271+Z.t*2600)%1400),300+k*110,220,5,3,'rgba(255,255,255,.35)')},'X'],
["H","Cấp cứu ạ? Kho hoa Phan Gia, có người ngừng tim!",.3,'t',()=>S1('mua','H',{m:'fear'},{f:()=>G(750,800,.42,.15,()=>B(-120,-230,240,460,40,'#15151d',8,'#3b3b4a'))}),''],
["R","Tôi phá khóa. Hạ lao vào, ép tim cho ông.",.35,'t',()=>S1('kho','H',{m:'cry',ly:.8},{y:640+14*Math.sin(Z.t*11),f:()=>{const k=14*Math.sin(Z.t*11);G(540,1330+k,1.7,0,()=>{B(-300,40-k*.5,600,500,80,'#6d7480');for(const q of[-1,1])D(`M${q*205} -60Q${q*170} 20 ${q*26} 10`,null,80,'#e4e8f1');B(-80,-30,160,80,36,'#ffe6d8',4,'#c98a74')})}}),'K Q'],
["H","Ba ơi, con về muộn một lần rồi. Lần này, ba đừng bỏ con!",.6,'s',()=>S1('kho','H',{m:'cry'},{z:1.16}),'Q'],
["R","Ba mươi lần ép. Rồi lại, ba mươi lần nữa.",.5,'q',()=>PR('den',()=>{B(90,420,900,560,30,'#0b1a14',10,'#3a4a44');c.beginPath();for(let x=0;x<840;x+=6){const p=(x/210+Z.t*1.2)%1,y=p<.1?-150*Math.sin(p*31):p<.16?90*Math.sin((p-.1)*52):0;c[x?'lineTo':'moveTo'](120+x,700+y*(Z.u>1.6?1:.35))}c.lineWidth=9;c.strokeStyle='#58e08a';c.stroke()}),'Q'],
["R","Và rồi, ngón tay ông khẽ động.",.7,'q',()=>PR('kho',()=>{const q=Z.v>-.7?.16*Math.sin((Z.v+.7)*9)*(Z.v<.3?1:0):0;G(540,760,1.7,1.3+q*.4,()=>tay(0,0,1,q,'#7a7f8a'));cuc(260,1050,2);cuc(860,1120,2)}),'B@e'],
["R","Xe cấp cứu đến kịp. Ông sống.",.6,'h',()=>PR('mua',()=>cg(540-Z.u*20,1050,1.1,Z.t)),'S'],
["R","Đổi một mạng người, pin tụt còn ba mươi. Hạ thấy, quá rẻ.",.45,'w',()=>PR('pb',()=>dt(540,740,1.1,0,1,()=>{pinI(0,-60,2.2,Z.u>.7?30:50);T(Z.u>.7?'30%':'50%',0,110,130,'#ffc93d')})),'D@.7'],
["R","Gần sáng, ông tỉnh lại. Ông nhìn chiếc vòng bạc trên tay Hạ.",.4,'w',()=>S2('pb','P',{m:'soft',ly:.7},'H',{m:'smile'}),''],
["R","Mặt trong khắc bốn số. Mười bảy, tháng bảy.",.5,'w',()=>PR('den',()=>vong(540,720,1.25,.04*Math.sin(Z.t))),'B@.8'],
["P","Chiếc vòng này. Con, là con gái của Lâm?",.6,'w',()=>S1('pb','P',{m:'cry'},{z:1.16}),'H'],
["H","Lâm, là ai hả ba?",.7,'q',()=>S1('pb','H',{m:'shock'}),''],
["R","Hạ lớn lên, không biết cha mẹ mình là ai. Theo bạn, ông Lâm là bạn, hay là kẻ thù?",3.4,'e',()=>END('ÔNG LÂM LÀ AI?','BẠN CŨ','KẺ THÙ','TẬP 7: THÂN PHẬN THẬT',E1('P','sad'),()=>bong(800,730,1.55)),'']];
PIN=[50,30,16];
