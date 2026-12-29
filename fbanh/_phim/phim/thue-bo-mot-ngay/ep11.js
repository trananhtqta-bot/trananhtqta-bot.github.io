let EPN=11;
const TD='trada',SG='song',QB='quan',V={d:'vest'};
const hopgo=(x,y,s,mo=0)=>G(x,y,s,0,()=>{B(-170,-60,340,150,10,'#6a3a1c',6,'#3a1c0a');if(mo)D('M-170-60L-150-200L190-200L170-60Z','#8a4a24',6,'#3a1c0a');else B(-180,-90,360,40,8,'#8a4a24',6,'#3a1c0a');B(-20,-10,40,30,4,'#d9a640')});
const hacb=(x,y,s,f=1)=>vohac(x,y,s,f,0);
EP=[
["R","Ba hôm sau. Bà Phượng đã kể hết với Ngân: chính bà lấy đôi hạc, chính bà bỏ chiếc lông vào hòm của Sơn.",.5,'q',()=>{S2(TD,'B',{m:'cry'},'H',{m:'sad'});HK('BA HÔM SAU','CẢ CHỢ BÀY KẾ')},'H'],
["R","Giờ chỉ còn một việc: đưa con hạc thứ hai, từ két nhà Long, trở về đình.",.45,'w',()=>PR(TD,()=>{hacb(540,900,1.4,-1);NH('CON HẠC THỨ HAI','#5a6a8a',.3,420)},1.12),''],
["G","Để đấy cho tôi. Ngày trẻ tôi đi hát chèo, đóng vai bà nhà giàu là sở trường đấy nhé.",.4,'s',()=>S1(TD,'G',{m:'smile'},{z:1.16}),'M'],
["R","Kế hoạch thế này. Cô Hợi đóng vai một bà khách giàu, mê đồ cổ bằng bạc.",.4,'s',()=>Z.S(bg(TD),()=>{hoi(540,780,1.5,{...Z.o,m:'smirk'})},{z1:1.12}),''],
["R","Thằng Tôm đóng vai cháu của bà khách. Vai này thì khỏi phải tập.",.4,'s',()=>Z.S(bg(TD),()=>{tom(540,860,1.5,{...Z.o,m:'smile'})},{z1:1.12}),''],
["N","Cháu là cháu thật mà! Bà ơi, đóng phim thì bà trả cháu bao nhiêu?",.4,'s',()=>S1(TD,'N',{m:'smile'},{z:1.2}),'B@e'],
["R","Còn ông Khiêm, lại được thuê. Lần này, thuê làm thợ xem bạc.",.4,'w',()=>Z.S(bg(TD),()=>{khiem(540,780,1.5,{...Z.o,...V,m:'smile'})},{z1:1.12}),''],
["P","Tôi nhận. Nhưng vẫn như cũ: tôi không nói câu nào sai sự thật.",.5,'w',()=>S1(TD,'P',{...V,m:'n'},{z:1.18}),''],
["R","Long mắc bẫy rồi. Hắn hẹn gặp ở quán trà đá, tay ôm một chiếc hộp gỗ.",.4,'t',()=>Z.S(bg(TD),()=>{long(540,770,1.6,{...Z.o,m:'smirk'});hopgo(560,1120,.9)},{z1:1.12}),'D@.3 D@.9'],
["T","Hạc bạc thời xưa, cả tỉnh này chỉ còn một con. Bà trả được bao nhiêu?",.4,'t',()=>S1(TD,'T',{m:'smirk'}),''],
["G","Phải có thợ xem đã chứ. Ông thợ, ông xem giúp tôi.",.4,'s',()=>S2(TD,'G',{m:'smirk'},'P',{...V,m:'n'}),''],
["R","Ông Khiêm lật con hạc lên. Dưới chân nó, có khắc một hạt thóc nhỏ xíu.",.5,'q',()=>PR(TD,()=>{hopgo(540,1160,1.1,1);hacb(540,960,1.25,-1);NH('DẤU HẠT THÓC','#8a6a2a',.5,420)},1.16),'B'],
["P","Bạc thật. Con hạc này, chính tay tôi làm ra.",.5,'w',()=>S1(TD,'P',{...V,m:'cold'},{z:1.2,s:1.95}),'H@e'],
["T","Ông nói cái gì? Ông là ai?",.4,'t',()=>S1(TD,'T',{m:'shock'},{z:1.18}),''],
["P","Tôi là Khiêm. Người thợ chính của xưởng bạc, hai mươi tám năm trước.",.5,'q',()=>S1(TD,'P',{...V,m:'cold'},{z:1.22,s:2}),'B@e'],
["R","Long biết mình bị lừa. Hắn ôm cái hộp, chạy một mạch ra bờ sông.",.35,'t',()=>Z.S(bg(SG),()=>{const q=ez(Z.u/Z.d);long(300+360*q,800,1.3,{...Z.o,m:'angry',lx:.8});hopgo(360+360*q,1040,.6)},{z1:1.1}),'D@.2 D@.5 D@.8 D@1.1'],
["T","Đứng lại! Ai bước thêm một bước, tôi ném nó xuống sông!",.4,'t',()=>S1(SG,'T',{m:'angry'},{z:1.2,s:1.95}),'H@e'],
["R","Cả chợ đứng sững. Con hạc bạc, chơi vơi trên tay Long, ngay trên dòng nước.",.5,'q',()=>PR(SG,()=>{hacb(540,820,1.1,-1);NH('NGAY TRÊN MẶT SÔNG','#2a5a8a',.4,330)},1.14),'M'],
["R","Long có dám ném con hạc xuống sông không? Và ai sẽ là người giữ được nó?",3.4,'e',()=>END('LONG CÓ NÉM KHÔNG?','NÉM THẬT','KHÔNG DÁM NÉM','TẬP 12: HỢP ĐỒNG TRỌN ĐỜI',E1('T','angry'),E2('P','cold')),'']];
