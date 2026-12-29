globalThis.soilen=(x,y,s,r)=>G(x,y,s,r,()=>{O(0,0,60,60,'#c8504a',4,'#7a2a24');D('M40 20Q160 -40 260 40T460 0',null,9,'#c8504a');D('M-30-20Q0-50 30-20M-40 10Q0-24 40 10',null,4,'rgba(255,200,190,.5)')});
globalThis.sosach2=(x,y,s,r=0,mo=0)=>G(x,y,s,r,()=>{if(!mo){B(-260,-340,520,680,12,lg(0,-340,0,340,'#6a2a1a','#3a1408'),6,'#2a0a04');B(-200,-240,400,120,8,'#e8d8a0');fitT('SỔ GHI CHÉP',0,-170,44,360,'#3a1408');T('Thủ thư khu A4',0,40,36,'#e8d8a0')}else{B(-420,-300,840,600,10,'#f6eed8',5,'#8a7050');D('M0-300V300',null,4,'#8a7050');fitT('Vụ chưa giải:',-210,-170,44,360,'#7a2a1a');fitT('năm 1979',-210,-100,54,360,'#7a2a1a');for(let i=0;i<5;i++)D(`M-370 ${-20+i*60}H-50M50 ${-200+i*80}H370`,null,4,'rgba(90,70,50,.35)')}});
let EPN=12;
EP=[
["R","Ai cũng đứng nhìn chiếc đèn. Sáng rực, mà không quay.",.4,'q',()=>{PR('sand',()=>{denkq(540,820,1.2,0,0)},1.12);HK('ĐÊM ĐÈN','KHÔNG QUAY')},''],
["L","Chắc tại tôi hàn lệch. Tôi vụng quá, lại làm hỏng của ông Toàn lần nữa.",.4,'s',()=>S1('sand','L',{m:'sad'},{z:1.16}),''],
["K","Không phải đâu bác. Mối hàn thẳng lắm. Cháu kiểm tra rồi.",.4,'q',()=>S2('sand','K',{m:'n'},'L',{m:'sad'}),''],
["R","Bà Tư không nói gì. Bà ghé sát vào đèn, nhìn rất lâu, như ngày xưa nhìn từng gáy sách.",.45,'q',()=>S1('sand','G',{m:'cold'},{z:1.2}),''],
["G","Bin. Lấy cho bà cái kẹp tóc.",.4,'q',()=>S1('sand','G',{m:'n'}),''],
["R","Bà luồn chiếc kẹp vào trục đèn, khẽ kéo ra một sợi len đỏ, quấn chặt mấy vòng.",.45,'q',()=>PR('sand',()=>{soilen(500,880,1.3,.1)},1.16),'P'],
["N","Len của bà mà! Chiều nay bà ngồi đan ngay cạnh đèn!",.35,'h',()=>S1('sand','N',{m:'shock'},{y:820}),''],
["G","Ừ. Bà phá án cả đời, hoá ra vụ cuối cùng, thủ phạm lại là bà.",.45,'h',()=>S1('sand','G',{m:'smile'},{z:1.14}),''],
["R","Cả khu cười ồ. Ngọn nến bùng lên. Và chiếc đèn kéo quân, từ từ quay.",.5,'h',()=>PR('sand',()=>{denkq(540,820,1.25,Z.t,0)},1.14),'B'],
["R","Con cá chép của Bin, ông mặt trời, cây lúa. Lần lượt chạy vòng quanh, như bốn mươi năm trước.",.45,'w',()=>PR('sand',()=>{denkq(540,820,1.3,Z.t,0)},1.18),''],
["L","Hưng à. Năm một nghìn chín trăm chín mươi, chính bác đã tố bố cháu lấy tiền quỹ. Bác đã sai. Bác xin lỗi cháu.",.5,'s',()=>S2('sand','L',{m:'cry'},'K',{m:'sad'}),''],
["K","Bố cháu mất ba năm rồi bác ạ. Trước khi mất, bố chỉ dặn: có dịp về khu cũ, xem cái đèn còn không.",.45,'s',()=>S1('sand','K',{m:'cry'},{z:1.16}),''],
["L","Còn. Còn mãi. Mai tôi xin khắc tên ông Toàn lên cột đèn, cho cả khu nhớ.",.45,'w',()=>S1('sand','L',{m:'sad'}),''],
["L","Và nếu cháu không chê, về khu này ở. Làm tổ phó với bác. Bác già rồi, cần người khéo tay.",.45,'h',()=>S2('sand','L',{m:'smile'},'K',{m:'smile'}),''],
["K","Dạ. Cháu về.",.6,'h',()=>S1('sand','K',{m:'smile'},{z:1.2}),'B'],
["B","Còn tôi, ra Tết tôi sẽ kể cho cả khu chuyện nhà mình. Không giấu nữa.",.4,'w',()=>S1('sand','B',{m:'smile'}),''],
["Y","Lớp cháu sẽ vẽ tranh chiếc đèn này. Cho bọn trẻ biết chuyện ông Toàn.",.4,'w',()=>S1('sand','Y',{m:'smile'}),''],
["R","Khuya. Khi mọi người đã về, bà Tư mở cuốn sổ ghi chép cũ của mình.",.45,'q',()=>PR('sand',()=>{sosach2(540,860,1.2,-.03,0)},1.12),''],
["N","Bà ơi, ở trang này bà ghi gì thế?",.4,'q',()=>S1('sand','N',{m:'n'},{y:820}),''],
["R","Ở trang cuối, nét chữ đã bạc màu: vụ chưa giải, năm một nghìn chín trăm bảy mươi chín.",.5,'t',()=>PR('sand',()=>{sosach2(540,860,1.15,0,1)},1.16),'L'],
["G","Bin này. Ra Tết, hai bà cháu mình lại có việc rồi.",.6,'w',()=>S1('sand','G',{m:'smile'},{z:1.18}),'H@e'],
["R","Theo bạn, phim có nên làm phần hai về vụ án năm 1979 không? Một là có, hai là thôi?",3.4,'e',()=>END('LÀM PHẦN HAI KHÔNG?','CÓ, LÀM ĐI','THÔI, ĐỦ RỒI','HẾT PHIM',E1('G','smile'),E2('N','smile')),'']];
