let EPN=12;
const SG='song',DN='dinh',MO='mo',QB='quan',V={d:'vest'};
const hacb=(x,y,s,f=1)=>vohac(x,y,s,f,0);
const hopgo=(x,y,s)=>G(x,y,s,0,()=>{B(-170,-60,340,150,10,'#6a3a1c',6,'#3a1c0a');B(-180,-90,360,40,8,'#8a4a24',6,'#3a1c0a')});
const nhang=(x,y,s)=>G(x,y,s,0,()=>{B(-40,0,80,50,8,'#8a6a3a');for(const d of[-14,0,14]){D(`M${d} 0V-150`,null,5,'#b5482f');O(d,-152,5,5,'#ffb060')}});
const hd2=(x,y,s,r)=>G(x,y,s,r,()=>{B(-340,-440,680,880,8,'#fffdf4',5,'#b8b09a');fitT('HỢP ĐỒNG THUÊ BỐ',0,-340,66,610,'#a02020');D('M-200-290H200',null,4,'#a02020');[['Thời gian:','trọn đời'],['Giá:','mỗi sáng'],['','1 bát bún cá'],['Lưu ý:','không nói dối']].forEach(([a,b],i)=>{T(a,-290,-210+i*96,44,'#55504a',{al:'left',w:700});T(b,290,-210+i*96,48,'#1c2c78',{al:'right'})});T('Bên thuê',-170,190,36,'#55504a',{w:700});T('Bên làm bố',170,190,36,'#55504a',{w:700});D('M-250 290q30-60 50 0t50-14 60 6',null,7,'#1c2c78');D('M80 290q40-70 56 0t60-20 60 10',null,7,'#1c2c78')});
const tdon=(x,y,s,r)=>G(x,y,s,r,()=>{B(-260,-180,520,360,8,'#fffbe8',4,'#c9b890');fitT('CHO THUÊ BỐ',0,-80,70,460,'#c8283c');fitT('hỏi quán trà đá cổng chợ',0,30,40,460,'#33202a')});
EP=[
["R","Long không ném. Kiều đã đứng chắn ngay trước mặt anh, dang hai tay ra.",.5,'q',()=>{S2(SG,'Y',{m:'angry'},'T',{m:'shock'});HK('TẬP CUỐI','HỢP ĐỒNG TRỌN ĐỜI')},'H'],
["Y","Anh ơi. Bố mình nhận cầm để làm ăn, chứ có phải để giữ của đình mãi đâu. Trả về đình đi anh.",.45,'s',()=>S1(SG,'Y',{m:'cry'},{z:1.16}),'M'],
["R","Long đứng rất lâu. Rồi hắn đặt chiếc hộp xuống đất, quay đi, không nói một lời.",.5,'q',()=>Z.S(bg(SG),()=>{long(560,800,1.3,{...Z.o,m:'sad',lx:-.6});hopgo(330,1080,.7)},{z1:1.1}),'B@e'],
["R","Một tháng sau. Đôi hạc bạc, sạch lớp thạch cao, được rước về đình làng.",.5,'w',()=>{PR(DN,()=>{hacb(250,1000,.95,1);hacb(830,1000,.95,-1)},1.08);NH('MỘT THÁNG SAU','#5a6a8a',.2,330)},'H@.3'],
["R","Dưới chân một con là hạt thóc của thầy. Dưới chân con kia, là con chim sẻ của trò.",.5,'q',()=>PR(DN,()=>{hacb(540,980,1.3,-1);NH('THẦY VÀ TRÒ','#8a6a2a',.4,330)},1.16),'B'],
["B","Tôi là người lấy đôi hạc. Tôi đã đổ tội cho Sơn, để thầy Khiêm mang tiếng suốt hai mươi tám năm.",.5,'q',()=>S1(DN,'B',{m:'cry'},{z:1.16}),'M'],
["B","Tôi xin lỗi cả làng. Xin lỗi thầy Khiêm. Và xin lỗi Sơn.",.6,'s',()=>S1(DN,'B',{m:'cry'},{z:1.2}),''],
["R","Chiều ấy, bà Phượng ra thắp hương trước mộ Sơn. Ngân đứng bên cạnh, lặng lẽ.",.5,'q',()=>Z.S(bg(MO),()=>{nhang(540,1150,1.1);phuong(300,830,1.1,{...Z.o,m:'cry',lx:.6});ngan(800,830,1.1,{...Z.o,m:'sad',lx:-.6})},{z1:1.1}),''],
["R","Rồi đến ngày cưới. Ông Khiêm lại mặc bộ vest ấy. Lần này, không còn cái mác nào.",.45,'w',()=>Z.S(bg(QB),()=>{khiem(540,780,1.5,{...Z.o,...V,m:'smile'})},{z1:1.12}),'D@.3'],
["R","Ông dắt tay Ngân, đi giữa hai hàng người của cả chợ.",.4,'w',()=>S2(QB,'P',{...V,m:'smile'},'H',{d:'dai',m:'smile'}),'H@e'],
["H","Bác ơi. Hợp đồng cũ hết hạn rồi. Cháu muốn thuê bác thêm một lần nữa.",.45,'s',()=>S1(QB,'H',{d:'dai',m:'smile'},{z:1.16}),''],
["P","Thuê bao lâu?",.4,'w',()=>S1(QB,'P',{...V,m:'n'},{z:1.2}),''],
["H","Trọn đời ạ. Giá là mỗi sáng một bát bún cá.",.5,'s',()=>PR(QB,()=>{hd2(540,900,.9,-.04);NH('THUÊ BỐ TRỌN ĐỜI','#c8283c',.4,330)},1.12),'B@e'],
["P","Bác nhận. Và như cũ, bác không nói câu nào sai sự thật.",.45,'w',()=>S1(QB,'P',{...V,m:'smile'},{z:1.18}),''],
["P","Thế nên bác nói thật luôn: bún cá của cháu, bác thấy ngon nhất chợ.",.5,'w',()=>S1(QB,'P',{...V,m:'smile'},{z:1.2}),'M'],
["R","Cả nhà cười ầm lên. Ông Cường đứng ở góc sân, lén lau nước mắt.",.45,'s',()=>Z.S(bg(QB),()=>{cuong(540,800,1.5,{...Z.o,m:'cry'})},{z1:1.12}),''],
["G","Mà khoan. Cái tờ rơi cho thuê bố hôm trước, ai dán ở quán bún thế? Tôi có dán đâu!",.45,'t',()=>PR(QB,()=>{tdon(540,820,1,-.06)},1.12),'H@e'],
["R","Không ai trả lời. Chỉ có ông Cường, khẽ quay mặt đi, mỉm cười.",.6,'q',()=>S1(QB,'L',{m:'smile',lx:.7},{z:1.2}),'B@e'],
["R","Theo bạn, ai đã dán tờ rơi cho thuê bố? Hết phim. Cảm ơn bạn đã xem đến tập cuối.",3.6,'e',()=>END('AI DÁN TỜ RƠI?','ÔNG CƯỜNG','CHÍNH ÔNG KHIÊM','HẾT PHIM. CẢM ƠN BẠN ĐÃ XEM',E1('L','smile'),E2('P','smile',V)),'']];
