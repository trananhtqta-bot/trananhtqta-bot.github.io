if(typeof _cl!="undefined"){globalThis.chutiem=_cl(uv,'chutiem',[['#2fa8b8','#6a5a8a'],['#176a78','#3a2a5a'],['#48c0cf','#8a7aaa'],['#ffe07a','#d8c8f0']]);CH.T=chutiem;TEN.T=['CHỦ TIỆM ĐỒ CŨ','#d0c0ff'];}
globalThis.bienlai2=(x,y,s,r)=>G(x,y,s,r,()=>{B(-300,-380,600,760,6,'#fdf8e8',4,'#b8a888');fitT('BIÊN NHẬN',0,-280,64,520,'#7a2a1a');D('M-220-220H220',null,4,'#7a2a1a');[['Hàng:','Đèn kéo quân'],['Ngày:','27 tháng Chạp'],['Người bán:','Hạnh, A4']].forEach(([a,b],i)=>{T(a,-150,-130+i*110,40,'#5a4a3a');T(b,90,-130+i*110,40,'#2a2a3a')});D('M40 230q30-60 50 0t50-14 60 6',null,7,'#1c2c78');T('ký tên',100,300,30,'#5a4a3a')});
let EPN=10;
EP=[
["R","Đêm giao thừa. Bà Tư và Bin theo bà Hạnh ra tận tiệm đồ cũ ngoài chợ.",.4,'t',()=>{Z.S(bg('tiem'),()=>{batuK(380,780,1.35,{...Z.o,m:'cold'});bin(760,860,1.2,{...Z.o,m:'shock'})},{z1:1.1});HK('TỜ','BIÊN NHẬN')},''],
["B","Ông chủ ơi. Tờ giấy hôm trước tôi ký, ông trả lại tôi được không? Tôi trả thêm tiền.",.4,'t',()=>S1('tiem','B',{m:'fear',sweat:1}),''],
["T","Không được bà ơi. Mua bán phải có giấy tờ. Đồ đã bán, giấy tôi phải giữ.",.4,'q',()=>S1('tiem','T',{m:'n'}),''],
["G","Bà Hạnh. Tối nay ra đây, là vì tờ giấy ấy phải không?",.45,'q',()=>S2('tiem','G',{m:'cold'},'B',{m:'shock'}),'L'],
["R","Bà Hạnh quay lại. Mặt bà tái đi.",.5,'t',()=>S1('tiem','B',{m:'shock'},{z:1.2}),''],
["G","Ông chủ cho tôi xem tờ biên nhận, được không?",.4,'q',()=>S1('tiem','G',{m:'n'}),''],
["T","Bà Tư hỏi thì tôi cho xem. Bà ấy dạy con tôi đọc sách từ ngày bé.",.4,'w',()=>S1('tiem','T',{m:'smile'}),''],
["R","Tờ biên nhận ghi rõ: một đèn kéo quân khung đồng. Ngày hai mươi bảy tháng Chạp. Người bán ký tên: Hạnh.",.45,'q',()=>PR('tiem',()=>{bienlai2(540,720,1.0,-.03)},1.14),'P'],
["N","Bác Hạnh bán đèn của khu ạ?",.4,'q',()=>S1('tiem','N',{m:'shock'},{y:820}),''],
["B","Bác xin lỗi. Bác không định lấy luôn đâu. Tết xong bác chuộc lại, rồi treo lên như cũ.",.45,'s',()=>S1('tiem','B',{m:'cry'},{z:1.16}),''],
["G","Bà thấy ông Thịnh giấu đèn trong kho, nên bà mượn chìa của Hưng, phải không?",.45,'q',()=>S2('tiem','G',{m:'soft'},'B',{m:'cry'}),''],
["B","Phải. Đêm hai mươi bảy, tôi thấy ông ấy khiêng đèn vào kho. Tôi nghĩ, đằng nào nó cũng đang bị giấu.",.45,'s',()=>S1('tiem','B',{m:'sad'}),''],
["B","Thằng con tôi nợ người ta, cuối năm họ đòi gấp. Tôi xấu hổ, không dám vay ai trong khu.",.5,'s',()=>S1('tiem','B',{m:'cry'},{z:1.18}),''],
["G","Đôi hoa tai mới, cũng là để mọi người không nghi, phải không?",.45,'q',()=>PR('tiem',()=>{hoatai(540,860,1.2)},1.12),''],
["B","Đôi hoa tai này giả đấy bà ạ. Mua ngoài chợ năm mươi nghìn. Tôi chỉ muốn trông như nhà vẫn ổn.",.5,'s',()=>S1('tiem','B',{m:'cry'}),''],
["R","Bà Hạnh khóc. Bà kể, suốt mấy ngày qua, bà nhìn cả khu đổ tội cho Hưng mà không dám nói.",.45,'s',()=>S2('tiem','B',{m:'cry'},'G',{m:'sad'}),''],
["B","Tôi sai rồi. Tôi để một đứa trẻ tốt bị đuổi đi, chỉ vì tôi sợ mất mặt.",.5,'s',()=>S1('tiem','B',{m:'cry'},{z:1.2}),''],
["R","Đúng lúc ấy, cửa tiệm mở. Hưng đứng đó. Anh đã nghe hết.",.5,'t',()=>S1('tiem','K',{m:'n'},{z:1.16}),'L'],
["B","Hưng. Bác xin lỗi cháu. Bác sẽ nói với cả khu.",.45,'s',()=>S2('tiem','B',{m:'cry'},'K',{m:'sad'}),''],
["K","Cháu không cần ai xin lỗi đâu bác. Cháu chỉ cần chiếc đèn sáng lại thôi.",.6,'w',()=>S1('tiem','K',{m:'soft'},{z:1.18}),'H@e'],
["R","Theo bạn, cả khu có nên tha thứ cho bà Hạnh không? Một là tha, vì bà có cái khó. Hai là chưa, vì bà để người khác chịu oan.",3.4,'e',()=>END('CÓ NÊN THA CHO BÀ HẠNH?','NÊN THA','CHƯA THA','TẬP 11: SỬA KHUNG ĐỒNG',E1('B','cry'),E2('K','soft')),'']];
