let EPN=8;
const NK='khach',CG='congp',V={d:'vest'};
const mams=()=>{B(-40,1260,1160,60,10,'#7a3a22');mamqua(240,1230,.55);mamqua(540,1240,.58);mamqua(840,1230,.55)};
EP=[
["R","Ngày ăn hỏi. Nhà trai đông đủ. Nhà gái, chỉ có mỗi cô dâu.",.5,'d',()=>{Z.S(bg(NK),()=>{ngan(540,770,1.6,{...Z.o,d:'dai',m:'sad'});mams()},{z1:1.12});HK('NGÀY ĂN HỎI','NHÀ GÁI CHỈ CÓ MỘT NGƯỜI')},'H'],
["R","Quán bún chật, bà Phượng bảo làm luôn ở nhà bà. Ngân đi bộ sang, một mình.",.4,'s',()=>Z.S(bg(CG),()=>{hac(170,900,.95);hac(910,900,.95,-1);ngan(540,820,1.2,{...Z.o,d:'dai',m:'sad'})},{z1:1.1}),'D@.4 D@1.2'],
["G","Con bé tội thật. Không có lấy một người lớn đứng cạnh.",.4,'s',()=>S1(NK,'G',{m:'sad'}),'M'],
["B","Không có bố thì thôi. Ta làm nhanh cho xong.",.4,'t',()=>S1(NK,'B',{m:'cold'}),''],
["R","Đúng lúc ấy, ngoài cổng có tiếng dép lẹp xẹp.",.4,'q',()=>PR(CG,()=>{hac(170,900,.95);hac(910,900,.95,-1);bong(540,860,1.1,'rgba(20,18,30,.9)')},1.1),'D@.3 D@.9 D@1.5'],
["R","Ông Khiêm. Áo vest cũ, tay xách một gói giấy đỏ.",.4,'w',()=>Z.S(bg(CG),()=>{hac(170,900,.95);hac(910,900,.95,-1);khiem(540,780,1.5,{...Z.o,...V,m:'n'});G(780,1120,.5,.1,()=>{B(-120,-90,240,180,12,'#d42a3a',4,'#8a1020');T('HỶ',0,20,70,'#f6d060')})},{z1:1.12}),'H@.2'],
["H","Bác. Cháu trả tiền, chấm dứt hợp đồng rồi mà.",.4,'s',()=>S1(NK,'H',{d:'dai',m:'cry'},{z:1.14}),''],
["P","Hợp đồng ghi thuê bố một ngày. Có ghi là ngày nào đâu.",.45,'w',()=>S1(NK,'P',{...V,m:'soft'},{z:1.16}),''],
["P","Hôm nay, bác dùng nốt ngày ấy.",.5,'w',()=>S1(NK,'P',{...V,m:'smile'}),'B@e'],
["R","Ngân cắn môi, mắt đỏ hoe. Cô gật đầu.",.5,'w',()=>S2(NK,'H',{d:'dai',m:'cry'},'P',{...V,m:'smile'},{f:mams}),''],
["R","Lễ vừa bắt đầu, thì Long bước vào. Không ai mời hắn.",.4,'t',()=>Z.S(bg(NK),()=>{long(540,760,1.7,{...Z.o,m:'smirk'})},{z1:1.14}),'H@.2'],
["T","Đến hạn rồi bà Phượng. Tiền đâu?",.4,'t',()=>S2(NK,'T',{m:'cold'},'B',{m:'fear',sweat:1}),''],
["R","Rồi hắn nhìn thấy ông Khiêm. Hắn bật cười.",.35,'t',()=>S2(NK,'T',{m:'smirk'},'P',{...V,m:'cold'}),'L@.8'],
["T","Ông này mà làm bố cô dâu à? Cả tỉnh ai chẳng biết, ông ta làm mất đôi hạc bạc của đình!",.4,'t',()=>S1(NK,'T',{m:'angry'},{z:1.18,s:1.95}),'H@e'],
["T","Mất hay lấy, ai mà biết được. Nhà gái thế này, nhà trai cưới làm gì!",.4,'t',()=>S1(NK,'T',{m:'smirk'}),'M'],
["R","Cả nhà xôn xao. Ông Khiêm đứng im. Ông không cãi một câu.",.45,'q',()=>Z.S(bg(NK),()=>{dat(180,840,1.0,{...Z.o,m:'shock',lx:.6});cuong(900,840,1.0,{...Z.o,m:'fear',sweat:1,lx:-.6});khiem(540,780,1.5,{...Z.o,...V,m:'cold'})},{z1:1.12}),'M'],
["R","Chỉ có ông Cường, bỗng đứng phắt dậy, đi thẳng ra cổng.",.4,'t',()=>Z.S(bg(CG),()=>{hac(170,900,.95);hac(910,900,.95,-1);const q=ez(Z.u/Z.d);cuong(540+260*q,800,1.3,{...Z.o,m:'angry',lx:.8})},{z1:1.1}),'D@.2 D@.7 D@1.2'],
["L","Hai mươi tám năm rồi. Đủ rồi.",.4,'d',()=>S1(CG,'L',{m:'angry',sweat:1},{z:1.22,s:1.95}),''],
["R","Ông cầm lấy cái búa, đập thẳng vào con hạc thạch cao.",.3,'t',()=>PR(CG,()=>{const v=Z.u-Z.d*.65;if(v<0)hac(620,900,1.3,-1);else vohac(620,900,1.3,-1,ez(v/.5));bua(380+160*ez((Z.u-Z.d*.4)/.25),700,1.1,-.8+1.4*ez((Z.u-Z.d*.4)/.25));flash(1-Math.abs(v)*6)},1.12),'T@e-.3'],
["R","Thạch cao vỡ vụn. Bên trong, sáng loá lên màu bạc.",.5,'q',()=>PR(CG,()=>{vohac(540,900,1.6,-1,1);NH('BẠC CỦA ĐÌNH!','#5a6a8a',.6,420)},1.16),'B'],
["B","Ông. Ông bảo tôi là ông nấu chảy rồi cơ mà!",.6,'t',()=>S1(CG,'B',{m:'fear',sweat:1},{z:1.22,s:1.95}),'H@e'],
["R","Bạc của đình, sao lại nằm ở cổng nhà ông Cường? Ông Cường lấy, hay đang giấu cho ai?",3.4,'e',()=>END('VÌ SAO BẠC NẰM Ở ĐÂY?','ÔNG CƯỜNG LẤY','GIẤU CHO AI ĐÓ','TẬP 9: TRÒ NHẬN TỘI THAY',E1('L','angry'),E2('B','fear')),'']];
