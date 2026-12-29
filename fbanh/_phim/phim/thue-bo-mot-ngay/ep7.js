let EPN=7;
const PT='phong',NK='khach',CG='congp';
const haihac=()=>{hac(170,900,.95);hac(910,900,.95,-1)};
EP=[
["P","Không. Bác không lấy. Bác tìm thấy nó, trong hòm đồ nghề của bố cháu.",.5,'q',()=>{S1(PT,'P',{m:'sad',km:1},{z:1.16});HK('TÌM THẤY TRONG HÒM','CỦA BỐ NGÂN')},'H'],
["R","Đêm đôi hạc mất, ông Khiêm thấy chiếc lông này trong hòm của Sơn, học trò út.",.4,'d',()=>PR(PT,()=>{homdo(540,1100,1.3,1);longvu(540,880,.8,.4,1);grade('#2a3a68',.5);NH('28 NĂM TRƯỚC','#3a4a7a',.3,420)},1.14),'Q'],
["P","Lúc ấy mẹ cháu đang mang bầu. Nhà túng lắm. Bác nghĩ, chắc nó cần tiền.",.4,'s',()=>S1(PT,'P',{m:'sad',km:1,ly:.4}),''],
["P","Nên bác giấu đi, rồi đứng ra nhận là bác làm mất.",.5,'s',()=>S1(PT,'P',{m:'sad',km:1},{z:1.18}),''],
["H","Tức là, hai mươi tám năm nay, bác nghĩ bố cháu là kẻ trộm?",.5,'t',()=>S1(PT,'H',{m:'angry'},{z:1.16}),'H@e'],
["P","Phải. Bác đã nghĩ như thế.",.7,'q',()=>S1(PT,'P',{m:'cold',km:1},{z:1.24,s:2}),''],
["R","Ngân đứng bật dậy. Bát bún đổ tung ra sàn.",.4,'t',()=>PR(PT,()=>{const q=ez(Z.u/.5);G(540+120*q,1000+200*q,.85,2.6*q,()=>bun(0,0,1,Z.t));if(q>.9)for(let i=0;i<8;i++)O(450+i*40,1300+(i%3)*20,30,10,'#e8a040')},1.1),'H@.3'],
["H","Bố cháu đi tìm bác, đến lúc mất vẫn chưa tìm được. Thế mà bác nghĩ bố cháu như thế.",.5,'s',()=>S1(PT,'H',{m:'cry'},{z:1.18}),''],
["R","Cô rút tờ năm trăm nghìn, đặt lên giường.",.4,'q',()=>PR(PT,()=>{const q=ez(Z.u/.8);G(540,lp2(800,1040,q),1.1,.06,()=>{B(-230,-110,460,220,12,lg(-230,0,230,0,'#5a9ab0','#9ad0dc','#4a8aa0'),4,'#2a5a6a');T('500.000',0,20,80,'#1a3a4a')})},1.12),''],
["H","Hợp đồng chấm dứt. Cháu không thuê bác nữa.",.5,'s',()=>S1(PT,'H',{m:'cry'}),''],
["R","Cánh cửa đóng sầm. Ông Khiêm ngồi lặng, tay nắm chặt chiếc lông hạc.",.5,'s',()=>Z.S(bg(PT),()=>{khiem(540,860,1.45,{...Z.o,m:'cry',km:1,ly:.6});longvu(540,1240,.55,-.3,1);grade('#3a2a18',.3)},{z1:1.12}),'C H'],
["R","Cùng lúc ấy, ở nhà bà Phượng, có một vị khách không mời mà đến.",.4,'t',()=>Z.S(bg(NK),()=>{long(540,760,1.7,{...Z.o,m:'smirk'})},{z1:1.14}),'D@.4 D@1'],
["T","Chào bà chủ tiệm bạc. Nợ đến hạn rồi, bà định trả bằng gì?",.4,'t',()=>S1(NK,'T',{m:'smirk'},{z:1.16}),''],
["R","Đây là Long, người cho bà Phượng vay tiền làm ăn. Cũng là anh trai của Kiều.",.4,'d',()=>Z.S(bg(NK),()=>{long(320,780,1.35,{...Z.o,m:'smirk',lx:.6});kieu(780,790,1.25,{...Z.o,m:'n',lx:-.6});NH('LONG, 36 TUỔI, CHỦ NỢ','#2a3a4a',.6,420)}),''],
["B","Cậu Long, cho tôi khất ít hôm. Tôi sắp có thông gia rồi.",.4,'t',()=>S1(NK,'B',{m:'fear',sweat:1}),''],
["T","Được. Tôi cho bà đến đúng ngày ăn hỏi. Hôm ấy không trả, thì cả họ cùng biết.",.45,'d',()=>S1(NK,'T',{m:'cold'},{z:1.2,s:1.95}),'H@e'],
["R","Kiều đứng sau cánh cửa bếp, nghe không sót một câu.",.4,'q',()=>Z.S(bg(NK),()=>{kieu(540,770,1.7,{...Z.o,m:'shock',lx:-.8});grade('#2a2a3a',.35)},{z1:1.14}),''],
["T","Mà bà đừng quên. Con hạc kia, vẫn đang nằm trong két nhà tôi.",.5,'d',()=>S2(NK,'T',{m:'smirk'},'B',{m:'fear',sweat:1}),'Q'],
["Y","Con hạc nào, trong két nhà anh?",.5,'q',()=>S1(NK,'Y',{m:'shock'},{z:1.22}),''],
["R","Kiều nhìn ra cổng. Đôi hạc thạch cao xấu xí vẫn đứng đó, đủ cả hai con.",.5,'q',()=>Z.S(bg(CG),()=>{haihac();kieu(540,800,1.2,{...Z.o,m:'shock'});const q=bk((Z.u-Z.d*.5)/.3);if(q>0){G(170,800,q+.001,0,()=>O(0,0,150,190,null,10,'#ff4d62'));G(910,800,q+.001,0,()=>O(0,0,150,190,null,10,'#ff4d62'))}},{z1:1.1}),'H@e'],
["R","Đôi hạc ở cổng vẫn đủ. Vậy con hạc trong két nhà Long, là hạc thật, hay hạc giả?",3.4,'e',()=>END('CON HẠC TRONG KÉT LÀ GÌ?','HẠC THẬT','HẠC GIẢ','TẬP 8: ÔNG BỐ KHÔNG AI MỜI',E1('T','smirk'),E2('Y','shock')),'']];
function lp2(a,b,q){return a+(b-a)*q}
