globalThis.hanque=(x,y,s,t)=>G(x,y,s,0,()=>{B(-30,-260,60,320,10,'#5a5a66',4,'#2a2a30');O(0,80,36,36,'#ff8a2a');for(let i=0;i<10;i++){const a=t*9+i*.63,r=40+((t*120+i*37)%90);O(Math.cos(a)*r,80+Math.sin(a)*r*.6,6,6,i%2?'#ffd76a':'#fff2c0')}});
globalThis.trangve=(x,y,s,r)=>G(x,y,s,r,()=>{B(-260,-200,520,400,10,'#fff6e0',5,'#c8a060');D('M-60 40Q0-30 80 40Q0 100-60 40Z','#ff7a3a',6,'#c0401a');D('M-60 40L-120 0V80Z','#ff7a3a',6,'#c0401a');O(50,30,8,8,'#2a1a10');O(-120,-80,40,40,'#ffd23a');for(let i=0;i<5;i++)D(`M${-200+i*90} 150l30-30`,null,8,'#3a8a5a');T('Bin vẽ',150,170,30,'#5a4a3a')});
let EPN=11;
EP=[
["R","Mùng một Tết. Từ sáng sớm, cả khu tập thể đã kéo ra sân.",.4,'h',()=>{PR('san',()=>{denkq(540,820,1.15,Z.t,1)},1.1);HK('SỬA LẠI','KHUNG ĐỒNG')},''],
["L","Mọi người ơi. Tôi có mấy lời phải nói trước, rồi mới sửa đèn.",.4,'w',()=>S1('san','L',{m:'sad'},{z:1.14}),''],
["L","Đêm hai mươi sáu, chính tôi làm nứt khung đèn, rồi giấu vào kho. Tôi đổ cho Hưng. Tôi sai.",.45,'s',()=>S1('san','L',{m:'cry'},{z:1.18}),'L'],
["B","Còn tôi là người mang đèn ra tiệm. Tôi xin lỗi cả khu, và xin lỗi cháu Hưng.",.45,'s',()=>S2('san','B',{m:'cry'},'L',{m:'sad'}),''],
["R","Cả sân im phăng phắc. Rồi bà Tư đặt ấm chè xuống.",.45,'q',()=>S1('san','G',{m:'n'},{f:nuocche}),''],
["G","Tết rồi. Ai sai thì đã nhận. Bây giờ, mình làm cho đèn sáng lại đã.",.45,'w',()=>S1('san','G',{m:'smile'},{f:nuocche,z:1.14}),'B'],
["R","Hưng mở túi đồ nghề. Toàn là dụng cụ cũ của bố anh.",.4,'w',()=>S1('san','K',{m:'soft'}),''],
["K","Bác Thịnh ơi. Bố cháu dạy, hàn đồng thì đừng vội. Để mối hàn nguội từ từ, khung mới không cong.",.45,'w',()=>S2('san','K',{m:'soft'},'L',{m:'n'}),''],
["L","Cháu chỉ đi. Tôi làm theo.",.4,'w',()=>S1('san','L',{m:'smile'}),''],
["R","Ông Thịnh cầm mỏ hàn, tay run run. Hưng đứng bên cạnh, chỉ từng chỗ.",.45,'w',()=>PR('san',()=>{denkq(540,820,1.2,Z.t,1);hanque(640,760,1.1,Z.t)},1.14),'G'],
["Y","Cháu mang giấy bóng kính đỏ đây. Đúng loại giấy hôm trước cháu cắt cho lớp đấy ạ.",.4,'h',()=>S1('san','Y',{m:'smile'},{f:()=>giaykinh(800,1160,.8,.2)}),''],
["N","Còn cháu vẽ hình cho đèn! Có con cá, có ông mặt trời, có cả cây lúa nữa!",.35,'h',()=>PR('san',()=>{trangve(540,880,1.3,.04)},1.12),'P'],
["G","Đẹp lắm. Ngày xưa ông Toàn cũng vẽ cá chép đầu tiên.",.4,'w',()=>S1('san','G',{m:'smile'},{z:1.14}),''],
["R","Cả buổi chiều, sân chung rộn tiếng cười. Người cắt giấy, người dán, người pha chè.",.4,'h',()=>Z.S(bg('san'),()=>{lan(260,820,1.1,{...Z.o,m:'smile'});bin(540,880,1.0,{...Z.o,m:'smile'});hanh(820,820,1.1,{...Z.o,m:'smile'})},{z1:1.06}),'M'],
["B","Bà Tư ơi, tôi mang bánh cáy ra cho cả khu. Coi như tôi chuộc lỗi.",.4,'w',()=>S1('san','B',{m:'smile'}),''],
["R","Đến tối, chiếc đèn đã liền khung, dán giấy mới, treo lại giữa sân.",.45,'w',()=>PR('sand',()=>{denkq(540,820,1.2,0,0)},1.12),''],
["L","Nào. Hưng, cháu thắp đi. Đèn của bố cháu mà.",.45,'w',()=>S2('sand','L',{m:'smile'},'K',{m:'soft'}),''],
["R","Hưng châm nến. Ánh sáng đỏ lên rực rỡ. Cả khu vỗ tay.",.45,'h',()=>PR('sand',()=>{denkq(540,820,1.25,0,0)},1.16),'B'],
["N","Ơ. Sao đèn không quay hả bà?",.5,'q',()=>S1('sand','N',{m:'shock'},{y:820,z:1.16}),'L'],
["R","Đèn sáng. Nhưng những hình vẽ cứ đứng im, không nhúc nhích.",.6,'t',()=>PR('sand',()=>{denkq(540,820,1.25,0,0)},1.2),'H@e'],
["R","Theo bạn, vì sao chiếc đèn không quay? Do mối hàn lệch, hay có thứ gì mắc vào bên trong?",3.4,'e',()=>END('VÌ SAO ĐÈN KHÔNG QUAY?','MỐI HÀN LỆCH','CÓ VẬT MẮC','TẬP 12: ĐÈN QUAY',E1('L','fear'),E2('G','cold')),'']];
