let EPN=9;
const HD='nhangoi',SL='sanluc',XU='xuong';
const vongban=(y=1010,s=.62)=>{B(-60,1150,1200,900,0,lg(0,1150,0,1600,'#8a5230','#4a2818'));B(-60,1136,1200,26,0,'#b8763f');vongngoc(540,y-60,s,.04*Math.sin(Z.t*2))};
EP=[
["R","Chiếc hộp cháy đen. Bên trong, toàn là bánh cáy.",.6,'q',()=>{Z.S(bg(SL),()=>{o2(540,800,620,'rgba(255,140,50,.45)');hopmo(540,800,1.35,1,()=>banhcay(0,-94,1,1))},{z1:1.18});HK('CUỐN SỔ ĐÂU RỒI?','TOÀN LÀ BÁNH CÁY!')},'H H@1.6'],
["L","Sổ đâu? Cuốn sổ của tao đâu rồi?",.4,'t',()=>S1(SL,'L',{m:'shock',sweat:1},{z:1.18}),'H@e'],
["R","Ông Lực cầm gậy, bới tung cả đống lửa. Không có lấy một trang giấy nào.",.4,'t',()=>Z.S(bg(SL),()=>{luc(540,660,1.5,{...Z.o,m:'fear',sweat:1,ly:.6});lua3(540,1230,.9,Z.t);G(690,1010,1,.7+.16*Math.sin(Z.t*8),()=>B(-12,-260,24,500,8,'#8a5a30',4,'#3a2010'))},{z1:1.12}),'F'],
["R","Đúng lúc ấy, anh Vinh chạy tới cổng. Ông ta vội nặn ra một nụ cười.",.35,'d',()=>S2(SL,'T',{m:'angry'},'L',{m:'smile',sweat:1}),'P'],
["L","Tôi đốt mấy cái bánh hỏng ấy mà. Chú vào làm miếng không?",.5,'h',()=>S1(SL,'L',{m:'smirk',sweat:1}),''],
["R","Không có chứng cứ, anh Vinh đành quay về.",.4,'s',()=>S1('cong2','T',{m:'sad',ly:.4}),''],
["P","Chiếc hộp mà tôi giấu, lắc lên nghe lộc cộc. Trong ấy là sổ, chứ không phải bánh.",.4,'d',()=>S1(XU,'P',{m:'cold'}),''],
["H","Vậy là có người đã đánh tráo nó, ngay trong đêm qua.",.45,'t',()=>S2(XU,'H',{m:'shock'},'P',{m:'n'}),'H@e'],
["K","Sao bác không đưa nó cho công an, từ ngày ấy?",.35,'d',()=>S2(XU,'K',{m:'sad'},'P',{m:'sad'}),''],
["P","Hộp khoá chặt, tôi không mở được. Lão mà biết, tôi sợ lại mất thêm người.",.5,'s',()=>S1(XU,'P',{m:'sad'},{z:1.16}),''],
["R","Trên bàn, là chiếc vòng ngọc của Duyên. Con cá vàng, khẽ đung đưa.",.4,'q',()=>PR(XU,()=>{o2(540,760,560,'rgba(255,240,170,.6)');vongngoc(540,720,1.5,.07*Math.sin(Z.t*2.4))},1.16),'B@.6'],
["H","Đêm ấy, chị Duyên cứ dặn đi dặn lại. Có chuyện gì, thì nhớ giữ lấy con cá.",.45,'s',()=>Z.S(bg('song2'),()=>{tham(300,820,1.35,{...op('H',{m:'n',d:'xua'},.8)});duyen(770,770,1.45,{...Z.o,m:'fear',lx:-.8,d:'mua'});dona(540,1330,1.4,.03*Math.sin(Z.t*2))},{z1:1.1}),'R'],
["H","Con cá vàng này, chính là cái chìa khoá!",.6,'t',()=>PR(XU,()=>{o2(540,760,600,'rgba(255,235,150,.65)');const q=ez(Z.u/1.6);cacang(540-(1-q)*330,560,1.35,-.1*(1-q));okhoa(540,900,.95,0)},1.14),'H@e B@1.2'],
["R","Có chìa khoá rồi. Nhưng chiếc hộp thật, đang ở đâu?",.4,'d',()=>S2(XU,'K',{m:'sad'},'H',{m:'sad'}),''],
["B","Hay là lấy tiền con gửi mẹ mỗi tháng, nhờ người ta đi tìm?",.4,'w',()=>S1(XU,'B',{m:'soft'},{f:()=>{tien(540,1100,.95,6);for(const k of[-1,1])hand2(540+k*200,1110,.95,k*-.5,'#57466e',PMAN.skin)}}),''],
["H","Tiền nào hả mẹ? Con chưa gửi cho mẹ đồng nào cả.",.6,'q',()=>S2(XU,'H',{m:'shock'},'B',{m:'shock'}),'H@e'],
["R","Chưa ai kịp hỏi thêm, thì cánh cửa bật mở.",.35,'t',()=>{Z.S(bg('xuong'),()=>{const q=ez((Z.u-.9)/.5);B(290,300,500,960,4,'#31457c',18,'#5a3a20');c.save();c.beginPath();c.rect(300,310,480,940);c.clip();bong(540,760,1.05,'rgba(8,9,18,.97)');c.restore();G(290,300,1,0,()=>D(`M0 0L${500-420*q} ${40*q}V${960-30*q}L0 960Z`,'#6a4228',8,'#3a2010'))},{z1:1.14})},'K@.9'],
["R","Lụa đứng đó. Từ đầu đến chân, lấm đầy bùn đất.",.4,'t',()=>Z.S(bg('xuong'),()=>{lua(540,730,1.8,{...Z.o,m:'cry',f:()=>{for(const[a,b,r]of[[-60,70,15],[66,20,12],[40,96,10],[-150,330,44],[120,300,36],[60,430,50],[-90,470,38],[170,440,30]])O(a,b,r,r*.7,'rgba(94,62,36,.8)')}})},{z1:1.16}),'H'],
["K","Kìa, Lụa! Cả đêm qua, em đi đâu thế?",.35,'t',()=>S2('xuong','K',{m:'shock'},'Y',{m:'cry'}),''],
["R","Cô đặt lên bàn một chiếc hộp thiếc. Ổ khoá, vẫn còn nguyên.",.5,'q',()=>PR('xuong',()=>{o2(540,820,600,'rgba(255,230,140,.6)');hopthiec(540,850-40*(1-ez(Z.u/.8)),1.45);for(const k of[-1,1])hand2(540+k*330,900,1.25,k*-.5,'#c98aa8',PLUA.skin);for(const[a,b,r]of[[400,900,26],[690,800,22],[600,960,30]])O(a,b,r,r*.6,'rgba(94,62,36,.7)')},1.14),'K@.8 H@e'],
["Y","Chị mở đi. Mở ra rồi, chị sẽ hận em cả đời.",.7,'q',()=>S1('xuong','Y',{m:'cry'},{z:1.22,s:1.95}),'H@e'],
["R","Trong hộp có gì, mà Lụa sợ đến thế? Tội của ông Lực, hay tội của chính Lụa?",3.4,'e',()=>END('HỘP GIẤU TỘI AI?','ÔNG LỰC','CHÍNH LỤA','TẬP 10: NGƯỜI MÁCH ĐÊM ĐÓ',E1('L','smirk'),E2('Y','cry')),'']];
