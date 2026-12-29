let EPN=9;
const NK='khach',CG='congp',V={d:'vest'};
const cong2=(a,b)=>{vohac(190,900,.95,1,1);if(b<1)hac(890,900,.95,-1);else vohac(890,900,.95,-1,1,1)};
EP=[
["R","Cả nhà lặng đi. Con hạc vỡ toác, nằm giữa cổng, sáng lên màu bạc.",.5,'q',()=>{PR(CG,()=>{vohac(540,900,1.5,-1,1);NH('BẠC CỦA ĐÌNH','#5a6a8a',.4,420)},1.12);HK('AI ĐÃ LẤY','ĐÔI HẠC BẠC?')},'B'],
["T","Bạc của đình đây rồi. Ông Cường, ông giải thích thế nào?",.4,'t',()=>S1(CG,'T',{m:'smirk'},{z:1.16}),''],
["R","Ông Cường buông cái búa. Ông nhìn vợ một cái, rồi quay ra trước mọi người.",.45,'q',()=>S2(CG,'L',{m:'sad',sweat:1},'B',{m:'fear',sweat:1},{}),'D@.3'],
["L","Là tôi. Hai mươi tám năm trước, chính tôi lấy đôi hạc.",.5,'d',()=>S1(CG,'L',{m:'angry',sweat:1},{z:1.22,s:1.95}),'H@e'],
["B","Ông. Ông nói cái gì thế?",.4,'t',()=>S1(CG,'B',{m:'fear',sweat:1},{z:1.2}),''],
["L","Tôi lấy, tôi giấu. Thầy tôi phải mang tiếng thay. Mọi người cứ trách tôi đây này.",.45,'s',()=>S1(CG,'L',{m:'cry'}),'M'],
["R","Bà Phượng mặt trắng bệch. Bà há miệng, mà không nói thêm được câu nào.",.45,'q',()=>Z.S(bg(CG),()=>{phuong(540,780,1.6,{...Z.o,m:'fear',sweat:1})},{z1:1.14}),''],
["R","Ông Khiêm bước tới. Ông cúi xuống, nhặt một mảnh thạch cao, ngắm rất lâu.",.4,'w',()=>Z.S(bg(CG),()=>{vohac(760,920,1.1,-1,1);khiem(400,790,1.5,{...Z.o,...V,m:'cold',lx:.7})},{z1:1.12}),''],
["P","Cường. Con đang nói dối, phải không?",.6,'q',()=>S1(CG,'P',{...V,m:'cold'},{z:1.22,s:1.95}),'H@e'],
["L","Thầy. Thầy đừng hỏi nữa.",.4,'s',()=>S1(CG,'L',{m:'cry',sweat:1}),''],
["P","Thầy nghe giọng con là biết. Hai mươi tám năm trước, thầy cũng đứng giữa sân này, nhận một việc thay người khác.",.45,'w',()=>S1(CG,'P',{...V,m:'sad'},{z:1.16}),'M'],
["P","Và thầy đã nhận nhầm người.",.6,'q',()=>S1(CG,'P',{...V,m:'sad'},{z:1.24,s:2}),'B@e'],
["R","Ngân đứng sững. Người mà ông Khiêm nhận tội thay ngày ấy, chính là bố cô.",.45,'q',()=>Z.S(bg(CG),()=>{ngan(540,770,1.6,{...Z.o,d:'dai',m:'shock'})},{z1:1.14}),''],
["H","Ngày xưa bác nhận thay bố cháu. Hôm nay ông Cường lại nhận thay cho ai?",.45,'t',()=>S2(CG,'H',{d:'dai',m:'angry'},'L',{m:'cry'}),''],
["R","Không ai trả lời. Nhưng mọi ánh mắt, cứ lần lượt quay về phía bà Phượng.",.45,'q',()=>Z.S(bg(CG),()=>{phuong(540,780,1.5,{...Z.o,m:'fear',sweat:1})},{z1:1.16}),'D@.3 D@.9'],
["T","Nhà các người tự xử với nhau. Còn nợ của tôi, vẫn là nợ.",.4,'t',()=>S1(CG,'T',{m:'cold'}),''],
["R","Đạt nhặt cái búa lên. Con hạc thứ hai, cũng phải xem cho rõ.",.3,'t',()=>Z.S(bg(CG),()=>{hac(890,900,.95,-1);vohac(190,900,.95,1,1);dat(500,800,1.4,{...Z.o,m:'angry',lx:.8});bua(660,640,1,-.6)},{z1:1.1}),'D@.4'],
["R","Choang. Chỉ toàn thạch cao, đặc từ đầu đến chân.",.5,'q',()=>PR(CG,()=>{const v=Z.u-Z.d*.2;if(v<0)hac(540,900,1.5,-1);else vohac(540,900,1.5,-1,ez(v/.5),1);flash(1-Math.abs(v)*6);NH('TOÀN THẠCH CAO','#8a6a4a',.5,420)},1.14),'T@.2'],
["K","Sao lại thế? Đôi hạc bạc, phải có hai con chứ?",.4,'s',()=>S1(CG,'K',{m:'shock'}),''],
["P","Đúng. Đình đặt hai con. Thầy làm đủ cả hai con.",.5,'w',()=>S1(CG,'P',{...V,m:'cold'},{z:1.18}),''],
["R","Chỉ có Kiều, lặng lẽ quay sang nhìn anh trai mình.",.5,'q',()=>S2(CG,'Y',{m:'shock'},'T',{m:'smirk'}),'B@e'],
["R","Một con hạc bạc đã ở đây. Vậy con còn lại, giờ đang nằm trong tay ai?",3.4,'e',()=>END('CON HẠC KIA Ở ĐÂU?','TRONG TAY LONG','ĐÃ BỊ NẤU CHẢY','TẬP 10: TỜ GIẤY CẦM ĐỒ',E1('T','smirk'),E2('B','fear')),'']];
