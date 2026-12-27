let EPN=12;
const SN='songngay',HD='nhangoi',CB='chieuben';
const denlu=(x,y,s)=>nlua(x,y,s,Z.t);
EP=[
["R","Anh cứu vợ. Rồi quay lại, cứu luôn kẻ thù.",.6,'t',()=>{Z.S(bg(SN),()=>{tung(330,650,1.35,{...Z.o,m:'angry',lx:.6});luc(790,930,1.05,{...Z.o,m:'fear',lx:-.6,r:-.18,f:uot2});songk(Z.t,1190,['#7ea8b4','#6d98a6']);G(300,1130,1.05,.03*Math.sin(Z.t*2),()=>dona(0,0,1));hand2(610,1000,.95,1.35,'#5d7a4a',PTUNG.skin)},{z1:1.12});HK('CỨU VỢ XONG','ANH CỨU LUÔN KẺ THÙ!')},'W W@1.2'],
["R","Con đò cũ này, anh ghép lại từng mảnh suốt bảy năm. Hôm nay, nó mới chạy lại lần đầu.",.45,'w',()=>PR(SN,()=>{songk(Z.t,1010,['#7ea8b4','#6d98a6']);G(540,960,1.15,.03*Math.sin(Z.t*2),()=>dova(0,0,1));chao(880,800,.8,.4+.12*Math.sin(Z.t*2))},1.12),'W'],
["L","Sao mày... còn cứu tao?",.5,'q',()=>S1(SN,'L',{m:'cry',f:uot2},{z:1.16}),''],
["K","Để ông còn sống, mà trả lời bác Thuần.",.6,'t',()=>S1(SN,'K',{m:'cold'},{z:1.18}),'H@e'],
["R","Ông Lực bị đưa đi, ngay trên chính bến của mình.",.4,'d',()=>S2('mepben','T',{m:'cold'},'L',{m:'sad',ly:.6,f:uot2}),'S'],
["R","Chiều hôm ấy, bé Na chạy ra bến, tay xách chiếc đèn của bố.",.35,'w',()=>Z.S(bg(CB),()=>{na(540,820+Math.abs(Math.sin(Z.t*7))*-24,1.5,{...Z.o,m:'smile'});denlu(800,1080,.75);hand2(800,985,.62,.9,'#e8a836',PNA.skin)}),'P'],
["N","Cô ơi, tối nay bố cháu, không phải thắp đèn nữa à?",.45,'w',()=>S1(CB,'N',{m:'n'},{y:790,f:()=>{denlu(890,1080,.65);hand2(890,996,.62,.9,'#e8a836',PNA.skin)}}),''],
["H","Không cần nữa con ạ. Mẹ về tới nơi rồi.",.8,'w',()=>S1(CB,'H',{m:'cry'},{z:1.18}),''],
["N","Thế hôm ở xưởng, mẹ nhận ra con rồi, đúng không?",.4,'s',()=>S1(CB,'N',{m:'cry'},{y:790,z:1.16}),''],
["H","Mẹ nhận ra con, từ lúc con xách ấm chè ra sân.",.5,'s',()=>Z.S(bg(CB),()=>{na(720,960,1.25,{...Z.o,m:'cry',lx:-.6,ly:-.4});tham(370,790,1.5,{...op('H',{m:'cry',ly:.4},.7)})},{z1:1.12}),''],
["N","Mẹ ơi!",.9,'w',()=>Z.S(bg(CB),()=>{gold(Z.t,16);tham(470,740,1.6,{...Z.o,m:'cry',ly:.5});na(650,960,1.35,{...op('N',{m:'cry'},-.5),r:-.12})},{z1:1.16}),'B@.2'],
["R","Lụa tự mình đến công an xã, kể lại hết chuyện lỡ lời năm xưa.",.4,'s',()=>S2('trucban','Y',{m:'sad'},'T',{m:'soft'}),''],
["R","Ba tháng sau, toà huỷ quyết định tuyên bố Thắm đã mất.",.4,'w',()=>PR('xuongs',()=>{G(540,760,1.1,-.03,()=>{B(-330,-400,660,800,10,'#fffdf4',5,'#b8b09a');T('QUYẾT ĐỊNH',0,-310,72,'#a02020');D('M-200-262H200',null,4,'#a02020');T('Huỷ tuyên bố',0,-190,50,'#33333f',{w:700});T('đã mất, đối với',0,-126,50,'#33333f',{w:700});fitT('ĐỖ THỊ THẮM',0,-30,80,560,'#1c2c78');for(let i=0;i<3;i++)B(-250,50+i*46,i%2?380:500,13,5,'#d8d2c6')});const q=bk((Z.u-Z.d*.5)/.3);if(q>0)G(640,1050,q+.001,-.16,()=>{B(-210,-62,420,124,14,'#fffdf4',9,'#1f7a3c');T('CÒN SỐNG',0,4,72,'#1f7a3c')})},1.1),'K@e-1.6'],
["R","Việc đầu tiên chị làm, là hạ tấm ảnh của mình, trên bàn thờ xuống.",.4,'w',()=>PR(()=>{fill(lg(0,0,0,1920,'#5a2a1c','#7e3f28','#2e140c'));for(let i=0;i<8;i++)B(i*150-20,-40,8,1300,0,'rgba(0,0,0,.22)');o2(540,520,640,'rgba(255,200,110,.5)');B(-60,900,1200,50,0,'#9a4a26');B(-60,944,1200,1000,0,lg(0,944,0,1500,'#6a321a','#24100a'))},()=>{const q=ez(Z.u/Z.d);anhtho(540,560+150*q,1.1);for(const k of[-1,1])hand2(540+k*215,760+150*q,1.05,k*-.35)},1.1),''],
["B","Bảy năm nay, mẹ toàn thắp hương cho đứa còn sống.",.5,'h',()=>S2(HD,'B',{m:'smile'},'H',{m:'smile'}),''],
["R","Dưới gốc bưởi, Duyên đã có tấm bia, mang đúng tên mình.",.4,'s',()=>PR('vuonngay',()=>bia2(540,970,1.25,'PHẠM THỊ DUYÊN','Con gái ông Thuần'),1.12),''],
["G","Bác Thuần ơi. Cả làng xin lỗi bác, xin lỗi cái Duyên.",.4,'s',()=>S2('vuonngay','G',{m:'cry'},'P',{m:'sad'}),''],
["P","Con gái ơi. Hôm nay đi chợ, bố ngẩng được mặt lên rồi.",.6,'s',()=>S1('vuonngay','P',{m:'cry'},{z:1.18}),''],
["K","Tấm thiệp in rồi, bỏ đi thì phí. Anh chữa lại tên cô dâu nhé?",.5,'w',()=>Z.S(bg(CB),()=>{tung(330,760,1.35,{...op('K',{m:'smile'},.5)});G(775,800,1,0,()=>{thiep(0,0,.62,.05);G(0,0,.62,.05,()=>{D('M-110 140H110',null,16,'#ffd76a');const q=bk((Z.u-Z.d*.6)/.3);if(q>0)G(0,140,q+.001,-.04,()=>{B(-230,-60,460,134,16,'#ffe39a',6,'#8c0f1c');T('THẮM',0,4,96,'#8c0f1c')})})})}),'B@e-1'],
["R","Tối ấy, bà Mận bê ra một hộp tiền. Tháng nào cũng có người gửi, không ghi tên.",.4,'d',()=>PR(HD,()=>{B(-60,1090,1200,900,0,lg(0,1090,0,1600,'#8a5230','#4a2818'));B(-60,1076,1200,26,0,'#b8763f');tien(540,940,1.25,9);phongbi(540,990,.62,-.04)},1.1),''],
["H","Không phải con. Vậy bảy năm qua, ai gửi tiền cho mẹ?",.5,'q',()=>S1(HD,'H',{m:'shock'},{z:1.16}),'H@e'],
["T","Trên tàu cát đêm ấy, có ba người. Mà mới có hai người ra khai.",.6,'t',()=>Z.S(bg('song2'),()=>{taucat(420,1010,.9,1);for(let i=0;i<3;i++)bong(250+i*290,640,.62,i==2?'rgba(120,20,30,.95)':'rgba(14,18,30,.95)');B(-200,1330,1500,900,0,lg(0,1330,0,1620,'rgba(9,13,24,0)','#090d18'));T('?',830,650,120,'#ffd76a')},{z1:1.12}),'H@e'],
["R","Theo bạn, ai đã gửi tiền? Người thứ ba trên tàu, hay một người khác trong làng?",3.4,'e',()=>END('AI GỬI TIỀN 7 NĂM?','NGƯỜI THỨ BA','NGƯỜI TRONG LÀNG','PHIM MỚI MỖI NGÀY 8 GIỜ',()=>bong(280,760,1.3,'rgba(120,20,30,.95)'),E2('G','smile')),'']];
