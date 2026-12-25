let EPN=7;PIN=[30,20,12];TEN.L=['ÔNG LÂM','#ffb66a'];
const xua=()=>{fill(lg(0,0,0,1920,'#e9cfa0','#c99f68','#7a5430'));B(150,190,780,170,16,'#7a4a24',10,'#f0d79a');T('HOA PHAN LÂM',540,278,86,'#fff3d0');for(let k=0;k<6;k++)bouq(90+k*180,500,1.05,0);B(-60,1230,1200,900,0,'#6a4426')};
const mat=()=>{BG.kho(0);ngh(540,820,2,{...Z.o,m:'soft',o:Z.X('P')})};
EP=[
["R","Con bé bán xôi, hóa ra là chủ một nửa cơ ngơi này.",.4,'t',()=>{Z.S(bg('th'),()=>{le(180,640,1.05,{...Z.o,m:'shock',lx:.7});kai(910,650,1.05,{...Z.o,m:'shock',lx:-.7});ha(540,900,1.5,{...Z.o,m:'smile'})});HK('CON BÉ BÁN XÔI','LÀ CHỦ MỘT NỬA GIA TÀI!')},'H'],
["P","Công ty này không phải của một mình ba. Đất, là của Lâm. Vốn, cũng một nửa của Lâm.",.4,'w',()=>{Z.S(xua,()=>{kai(300,760,1.3,{...Z.o,m:'smile',lx:.8});min(780,760,1.3,{...Z.o,m:'smile',d:'lam',lx:-.8})});grade('#e8c080',.35);NH('HAI NGƯỜI BẠN','#8a5a24',.8,430)},''],
["P","Cách đây hai mươi hai năm, kho hoa bị cháy lớn.",.4,'t',()=>{Z.S(bg('chay'),()=>kai(540,760,1.7,{...Z.o,m:'fear',sweat:1}));grade('#ff9050',.3)},'F H'],
["L","Nghĩa, chạy đi! Nhớ tìm con bé cho tôi!",.5,'t',()=>{S1('chay','L',{m:'angry',sweat:1},{z:1.16});grade('#ff9050',.25)},'F'],
["P","Lâm đẩy ba ra, rồi không ra nữa. Người ta tìm mãi, không thấy cậu ấy.",.45,'s',()=>PR('chay',()=>{bong(540,720,1.5-.1*Z.u,'rgba(30,8,4,.9)');if(Z.v>-2)G(540,150+900*ez((Z.v+2)/.5),1,.12,()=>B(-700,-60,1400,130,0,'#1c0a06'))}),'F H@2'],
["P","Con bé năm tuổi, cũng lạc mất trong đêm đó.",.5,'s',()=>{Z.S(bg('mua'),()=>ha(540,1000,1.0,{...Z.o,m:'cry',d:'ngu'}),{z1:1.2});rain(Z.t,80,.4)},'R'],
["R","Ông đưa cho Hạ lá thư ố vàng. Nét chữ, của mẹ Tám.",.35,'s',()=>PR('pb',()=>{thu(540,680,1.25,-.05);tay(620,1160,1.1,-.2,'#a9d3dc')}),'P'],
["H","Tôi nhặt được một cháu gái, tay đeo vòng bạc. Nếu là cháu nhà ông, xin ông đến đón.",.5,'s',()=>S1('pb','H',{m:Z.v>-2?'cry':'sad',ly:.7},{y:640,f:()=>G(540,1240,1,0,()=>{B(-300,-150,600,420,8,'#f3e3b8',4,'#8a6a34');for(let k=0;k<5;k++)B(-250,-100+k*50,k%2?420:500,9,4,'#b09a6a')})}),''],
["P","Thư gửi mười chín năm trước. Có người bóc ra, rồi giấu đi.",.4,'d',()=>S1('pb','P',{m:'angry'}),'H'],
["H","Con cứ nghĩ, trên đời này, chẳng có ai muốn đến đón con.",.7,'s',()=>S1('pb','H',{m:'cry'},{z:1.16}),''],
["R","Đêm đó, Hạ thử gõ bốn số trên chiếc vòng, vào điện thoại cũ.",.5,'q',()=>PR('pb',()=>dt(540,720,1.2,0,1,()=>{T('NHẬP MẬT MÃ',0,-260,44,'#9fc8ff');const n=Math.floor(cl((Z.u-1.6)/2)*4.01);'1707'.split('').forEach((k,i)=>{B(-168+i*86,-190,74,96,14,'rgba(255,255,255,.14)',4,'#7fd8ff');if(i<n)T(k,-131+i*86,-140,68,'#fff')});for(let k=0;k<9;k++){O(-110+(k%3)*110,-20+((k/3)|0)*110,44,44,'rgba(255,255,255,.12)');T(String(k+1),-110+(k%3)*110,-17+((k/3)|0)*110,46,'#fff')}})),'D@1.9 D@2.4 D@2.9 D@3.4'],
["R","Máy mở khóa. Bên trong, chỉ có một đoạn video.",.4,'q',()=>PR('pb',()=>dt(540,720,1.2,0,1,()=>{c.save();G(0,-10,.372,0,()=>{c.translate(-540,-960);mat()});c.restore();flash;O(0,60,86,86,'rgba(10,14,28,.7)',6,'#fff');D('M-24 24L48 60-24 96Z','#fff')})),'B'],
["P","Hạ ơi, ba nợ cha con một mạng. Một nửa công ty, là của con.",.4,'s',()=>DTA(mat,{b:'pb',s:1.25,p:20}),''],
["P","Tờ di chúc, ba cất ở trong khung ảnh cũ.",.6,'s',()=>{DTA(mat,{b:'pb',s:1.25,p:20})},'H@e'],
["R","Kiếp trước, ông đã kịp nói hết. Chỉ là, không ai mở được để nghe.",.6,'s',()=>S1('pb','H',{m:'cry',ly:.5},{y:660,f:()=>G(540,1220,.5,0,()=>dt(0,0,1,0,1))}),''],
["R","Sáng hôm sau, công chứng viên đến tận giường bệnh.",.35,'w',()=>Z.S(bg('pb'),()=>{ccv(800,740,1.3,{...Z.o,m:'n',lx:-.8});ngh(320,800,1.45,{...Z.o,m:'smile',lx:.8})}),''],
["R","Ông ký trả lại phần của ông Lâm. Và lập di chúc mới.",.45,'w',()=>PR('pb',()=>{giay(540,760,1.15,-.02,'VĂN BẢN CÔNG CHỨNG',['TRẢ LẠI: 1/2 CÔNG TY','NGƯỜI NHẬN: HẠ'],(Z.u-1.2)/1.4)}),'W@1.2 B@e'],
["H","Ba đừng nói với ai vội. Con muốn xem, khi con vẫn là đứa bán xôi, ai thật lòng với con.",.6,'w',()=>S1('pb','H',{m:'cold'},{z:1.14}),''],
["R","Ngoài cửa, có người đánh rơi chiếc túi.",.5,'d',()=>PR('bv',()=>{const q=cl(Z.u/.45);G(540,500+620*q*q,1.2,.25*q,()=>{D('M-100-120C-100-280 100-280 100-120',null,20,'#33123a');D('M-170-120H170L196 160H-196Z',lg(0,-120,0,160,'#6a2f6e','#33123a'),5,'#1a0820');O(0,-60,26,26,'#d9b04c')})}),'H@.45'],
["R","Bà Lệ đứng đó, mặt cắt không còn giọt máu.",.5,'d',()=>S1('bv','B',{m:'fear',sweat:1},{z:1.18}),'Q'],
["B","Nó, nó là con của Lâm sao?",.8,'d',()=>S1('bv','B',{m:'shock'},{z:1.1,s:2.05}),'H@e'],
["R","Vì người giấu lá thư mười chín năm trước, chính là bà. Hạ có nên tha thứ không?",3.4,'e',()=>END('CÓ NÊN THA THỨ?','THA THỨ','KHÔNG BAO GIỜ','TẬP 8: BÁN NHÀ, BỎ MẸ',E1('H','cry'),E2('B','fear')),'']];
