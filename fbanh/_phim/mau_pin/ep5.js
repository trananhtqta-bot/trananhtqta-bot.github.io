let EPN=5;PIN=[70,50,19];
const CAMV=(q)=>{G(0,0,1,0,()=>{c.translate(0,-20);c.scale(.95,.95);c.fillStyle='#1a2230';c.fillRect(-500,-320,1000,640);B(-420,60,840,40,0,'#3a4456');B(-160,-110,280,180,10,'#dff1fb',6,'#0b0d14');T('2 TỶ',-20,-20,64,'#c8283c');thi(250,-60,.8,{...Z.o,m:'smirk',lx:-.9})});B(-450,-290,300,60,8,'rgba(0,0,0,.6)');O(-420,-260,12,12,Math.sin(Z.t*8)>0?'#ff3b3b':'#5a1a1a');T('CAM 01',-300,-258,36,'#fff');T('22:10',360,-250,62,'#fff',{st:'#000',lw:8})};
const gom=()=>{Z.S(bg('kho'),()=>{for(let k=0;k<9;k++)cuc(130+((k*263)%820),1130+(k%3)*80,2,'#f4f7fa','#e4d38a');ngh(540,1080,1.2,{...Z.o,m:'close',r:.5,nb:1})})};
EP=[
["R","Cả nhà đòi gọi công an bắt Hạ. Hạ bảo, gọi đi.",.4,'t',()=>{Z.S(bg('hop'),()=>{thi(180,640,1.05,{...Z.o,m:'angry',lx:.7});le(900,650,1.05,{...Z.o,m:'angry',lx:-.7});ha(540,900,1.45,{...Z.o,m:'smirk'})});HK('GỌI CÔNG AN ĐI!','TÔI CŨNG ĐANG ĐỊNH GỌI')},'H'],
["T","Hai tỷ của công ty bay mất trong đêm. Từ tài khoản của cô!",.35,'t',()=>S1('hop','T',{m:'angry'}),''],
["B","Tôi biết ngay mà! Gọi công an!",.35,'t',()=>S1('hop','B',{m:'angry'}),''],
["H","Vâng, mẹ gọi đi ạ. Con cũng đang định gọi.",.5,'t',()=>S1('hop','H',{m:Z.v>0?'smirk':'cold'}),'H@e'],
["R","Hạ bật ti vi lên, mở một đoạn phim.",.3,'d',()=>PR('hop',()=>tv(()=>{if(Z.u<1)for(let k=0;k<60;k++)B(-460+((k*173+Z.t*900)%920),-300+((k*97)%560),60,6,0,['#fff','#777','#333'][k%3]);else CAMV()})),''],
["R","Mười giờ đêm qua. Thịnh ngồi trước máy của Hạ, gõ lệnh chuyển tiền.",.4,'d',()=>PR('hop',()=>tv(CAMV),1.2),'H'],
["H","Lúc đó con đang ở nhà mẹ Tám. Anh Thịnh làm gì ở máy con thế ạ?",.35,'t',()=>S2('hop','H',{m:'cold'},'T',{m:'fear',sweat:1}),''],
["T","Cái camera ấy, nó hỏng lâu rồi cơ mà!",.9,'q',()=>S1('hop','T',{m:'shock'},{z:1.18}),''],
["H","Sao anh biết nó hỏng?",.9,'q',()=>S1('hop','H',{m:Z.v>0?'smirk':'cold'},{z:1.16}),'H@e'],
["P","Con nói đi Thịnh! Có phải con làm không?",.35,'t',()=>S1('hop','P',{m:'angry'}),''],
["T","Ba ép con! Con làm cho công ty mười lăm năm. Ba lại hứa tiệm hoa cho thằng Khải!",.35,'t',()=>S1('hop','T',{m:'angry'}),''],
["K","Anh ăn cắp, còn lôi em vào?",.3,'t',()=>S1('hop','K',{m:'angry'}),''],
["T","Mày trong sạch à? Mày cưới con Hạ vì cái gì?",.35,'t',()=>S2('hop','T',{m:'smirk'},'K',{m:'fear'}),''],
["R","Hai anh em túm cổ áo nhau, ngay trước mặt cha.",.5,'t',()=>Z.S(bg('hop'),()=>{const q=Math.sin(Z.t*26)*14;ngh(540,560,1,{...Z.o,m:'shock'});thi(310+q,820,1.4,{...Z.o,m:'angry',lx:.9,r:.09});kai(770+q,820,1.4,{...Z.o,m:'angry',lx:-.9,r:-.09});G(520+q,1190,.9,1.4,()=>hand(0,0,1,0));G(560+q,1240,.9,-1.4,()=>hand(0,0,1,0))}),'M H'],
["P","Ba ngày! Trả đủ hai tỷ. Không thì, ba không có đứa con này.",.5,'t',()=>{S1('hop','P',{m:'angry'});NH('3 NGÀY','#c8283c',.1)},'H'],
["R","Trên sân thượng, Vân ôm lấy tay Thịnh. Khải không hề biết.",.4,'d',()=>S2('st','Y',{m:'soft'},'T',{m:'cold'}),''],
["Y","Ba ngày, thì đào đâu ra tiền hả anh?",.35,'d',()=>S1('st','Y',{m:'fear',lx:.7}),''],
["T","Ông ấy già rồi. Biết đâu, chẳng sống nổi ba ngày.",.8,'d',()=>{S1('st','T',{m:'smirk'},{z:1.18});if(Z.v>0)grade('#c03048',.35*ez(Z.v/.5))},'H@e'],
["R","Hạ vừa thở phào, thì điện thoại rung lên dữ dội.",.4,'d',()=>S1('san','H',{m:Z.u>1.4?'shock':'smile',ly:Z.u>1.4?.6:0},{y:640,f:()=>G(540+Math.sin(Z.t*60)*(Z.u>1.4?7:0),1200,.5,0,()=>dt(0,0,1,0,Z.u>1.4?1:0))}),'V@1.4'],
["R","Trong ảnh, bố chồng nằm gục giữa kho lạnh.",.5,'d',()=>DTA(()=>{BG.kho(0);for(let k=0;k<7;k++)cuc(130+((k*263)%820),1180+(k%3)*80,2,'#f4f7fa','#e4d38a');ngh(500,1000,1.35,{t:0,m:'close',r:.7,nb:1})},{p:50}),'H'],
["R","Kiếp trước, ông mất vào cuối tháng. Chị cứ nghĩ, còn hơn hai mươi ngày.",.4,'t',()=>S1('san','H',{m:'fear'}),''],
["R","Nhưng tờ lịch trong ảnh, lại ghi ngày hôm nay.",.9,'t',()=>PR('den',()=>G(540,740,1.9+.12*Z.u/Z.d,0,()=>{B(-170,-230,340,460,12,'#fffdf6',4,'#c9b9a0');B(-170,-230,340,96,12,'#c8283c');T('THÁNG BẢY',0,-182,40,'#fff');T('8',0,20,230,'#c8283c');T('HÔM NAY',0,176,52,'#c8283c')})),'H@1.6'],
["R","Đổi một chuyện, cái chết lại đến sớm hơn. Hạ có kịp cứu ông không?",3.4,'e',()=>END('HẠ CÓ KỊP KHÔNG?','KỊP','KHÔNG KỊP','TẬP 6: 13 CUỘC GỌI',E1('H','angry'),E2('P','sad')),'']];
