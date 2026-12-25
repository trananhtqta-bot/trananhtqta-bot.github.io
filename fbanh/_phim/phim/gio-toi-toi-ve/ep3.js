let EPN=3;
const mua=(n=90)=>rain(Z.t,n,.45),lac=()=>.06*Math.sin(Z.t*2.6);
const SG=(k,o,q={})=>{Z.S(()=>BG.song2(Z.t,0),()=>{CH[k](540,q.y||740,q.s||1.75,{...op(k,o,0),r:lac()});q.f&&q.f()},{z1:q.z||1.1});mua()};
EP=[
["H","Cả làng khóc trước mộ tôi. Khóc nhầm người.",.5,'d',()=>{Z.S(bg('nghiadia'),()=>{mo(540,560,1.25);tham(540,1130,1.35,{...Z.o,m:'cold'})});HK('CẢ LÀNG KHÓC MỘ TÔI','KHÓC NHẦM NGƯỜI!')},'H'],
["R","Người ngồi bên mộ, là ông Thuần. Ông lão trông nghĩa trang của làng.",.4,'d',()=>S1('nghiadia','P',{m:'soft'},{f:()=>{nlua(860,1200,1,Z.t);NH('NGƯỜI TRÔNG NGHĨA TRANG','#4a5a62',.5,370)}}),''],
["P","Cô Thắm. Đêm đó, trên đò có mấy người?",.5,'d',()=>S1('nghiadia','P',{m:'cold'},{z:1.16}),''],
["H","Hai người ạ. Cháu, và chị Duyên.",.5,'d',()=>S1('nghiadia','H',{m:'sad'}),'H@e'],
["R","Duyên, là vợ ông Lực. Cũng là người giữ sổ sách cho bãi cát.",.4,'d',()=>S2('cabin','L',{m:'smirk'},'D',{m:'sad'},{f:()=>NH('VỢ CHỒNG ÔNG LỰC','#8a1a1c',.4,330)}),''],
["R","Bảy năm trước, giữa đêm bão, Duyên đập cửa nhà Thắm.",.35,'t',()=>{Z.S(bg('song2'),()=>duyen(540,760,1.75,{...Z.o,m:'fear',d:'',sweat:1}));NH('7 NĂM TRƯỚC','#4a5462',.1,330)},'T K@.6 K@1'],
["D","Thắm ơi, em chở chị qua sông ngay đi. Lão biết chị lấy cuốn sổ rồi.",.45,'t',()=>S2('nhangoi','D',{m:'fear',sweat:1},'H',{m:'shock',d:'xua'}),'R'],
["R","Ra tới giữa sông, Duyên lạnh run cầm cập. Thắm cởi áo mưa của mình, khoác cho chị ấy.",.4,'s',()=>{Z.S(()=>BG.song2(Z.t,0),()=>{G(540,1210,1,lac(),()=>{duyen(180,-420,1.15,{...Z.o,m:'sad',d:Z.u>2.6?'mua':'',lx:-.6});tham(-190,-430,1.15,{...Z.o,m:'soft',d:Z.u>2.6?'uot':'mua',lx:.6});dona(0,60,1.25)})});mua()},'R'],
["H","Chị mặc vào đi. Em quen sông nước rồi.",.45,'s',()=>SG('H',{m:'smile',d:'uot'}),'R'],
["R","Chiếc áo mưa vàng ấy, sau lưng có in dòng chữ, Bến đò Thắm.",.5,'d',()=>{PR(()=>BG.song2(Z.t,0),()=>aomua(540,760,1.35,lac()));mua(60)},'H@e'],
["R","Rồi, một con tàu chở cát lao thẳng tới. Không bật một ngọn đèn nào.",.4,'t',()=>{BG.song2(Z.t,0);const q=ez(Z.u/Z.d);taucat(1050-420*q,760,.8+.35*q,0);dona(230,1130,.62,2*lac());mua(120)},'X R'],
["H","Tàu kia, dừng lại! Có người!",.35,'t',()=>SG('H',{m:'fear',d:'uot'},{z:1.2}),'R'],
["L","Cho chìm luôn. Không để đứa nào qua được sông.",.5,'t',()=>S1('cabin','L',{m:'angry'},{z:1.16}),'H@e X'],
["R","Con đò vỡ đôi. Dòng nước cuốn cả hai người đi.",.6,'q',()=>{BG.song2(Z.t,0);const q=ez(Z.u/1.2);G(-60*q,0,1,0,()=>{c.save();c.beginPath();c.rect(-400,0,940,1920);c.clip();dona(540,960+90*q,1.1,.35*q);c.restore()});G(60*q,0,1,0,()=>{c.save();c.beginPath();c.rect(540,0,940,1920);c.clip();dona(540,960+90*q,1.1,-.35*q);c.restore()});for(let i=0;i<9;i++)G(540+(i-4)*110*q,900-260*Math.sin(Math.PI*cl(q))*(1-Math.abs(i-4)*.15)+140*q,1,i+Z.t*2,()=>B(-50,-10,100,20,3,'#a86e40',3,'#2c180c'));mua(130);if(Z.u<.2)flash(1-Z.u*5)},'H@.05 T R'],
["R","Thắm bám được mảnh ván, trôi ra tận cửa biển. Trời sáng, một tàu cá vớt chị lên.",.45,'s',()=>PR(()=>{BG.song(Z.t)},()=>{G(700,850,.62,.03*Math.sin(Z.t*1.5),()=>{dona(0,0,1.1);B(-60,-190,210,190,10,'#3f7a8a',6,'#1c3a44');B(-20,-160,60,70,6,'#dff1fb');B(60,-160,60,70,6,'#dff1fb');B(-250,-330,12,330,4,'#5a3a24');D('M-244-330L-90-200H-244Z','#c8202f')});G(300,1120+10*Math.sin(Z.t*2),1,-.05,()=>{tham(0,-70,.8,{...Z.o,m:'close',d:'uot',nb:1});B(-240,60,480,46,8,'#a86e40',5,'#4a2a14')});D('M-80 1206Q40 1176 160 1206T400 1206T640 1206T880 1206T1160 1206V2000H-80Z',lg(0,1190,0,1700,'#8aa0ac','#3f6480'))}),''],
["H","Cháu cứ tưởng chị Duyên thoát rồi. Cả làng bảo chị ấy ôm tiền, bỏ đi theo trai.",.45,'d',()=>S1('nghiadia','H',{m:'sad'}),''],
["P","Người ta nói thế. Bảy năm nay ra chợ, tôi chưa dám ngẩng mặt lần nào.",.5,'s',()=>S1('nghiadia','P',{m:'sad',ly:.6},{f:()=>nlua(860,1200,1,Z.t)}),''],
["R","Bởi vì Duyên, là con gái duy nhất của ông.",.6,'s',()=>PR('nghiadia',()=>{G(540,700,1,-.03,()=>{B(-330,-360,660,720,10,'#fffaf0',4,'#b8a888');c.save();c.beginPath();c.rect(-296,-326,592,560);c.clip();B(-300,-330,600,570,0,'#dcc9a0');thuan(-120,20,1,{t:0,m:'smile',nb:1});duyen(150,60,.92,{t:0,m:'smile',nb:1});c.restore();T('Bố và Duyên',0,296,52,'#5a4a3a',{w:700})})}),'B'],
["H","Người trong mộ không phải cháu. Chẳng lẽ...",.6,'q',()=>S1('nghiadia','H',{m:'shock'},{z:1.2}),'Q'],
["R","Sau lưng, có tiếng cành khô gãy. Bà Mận bước ra từ bóng tối.",.5,'d',()=>{Z.S(bg('nghiadia'),()=>man(540,730,1.4+.35*ez(Z.u/Z.d),{...Z.o,m:'sad'}));grade('#30406a',.75*(1-ez((Z.u-1.6)/1.2)))},'C@.4 H@2'],
["H","Mẹ ơi. Con đây. Con chưa chết.",.6,'s',()=>S1('nghiadia','H',{m:'cry'},{z:1.16}),''],
["B","Mẹ biết. Mẹ biết từ bảy năm trước rồi.",.9,'q',()=>S1('nghiadia','B',{m:'cry'},{z:1.2,s:2}),'H@e'],
["R","Biết con còn sống, sao mẹ vẫn làm đám tang? Vì thương con, hay để giấu tội?",3.4,'e',()=>END('VÌ SAO MẸ GIẤU?','THƯƠNG CON','GIẤU TỘI','TẬP 4: MẸ ĐÃ BIẾT',E1('H','cry'),E2('B','cold')),'']];
