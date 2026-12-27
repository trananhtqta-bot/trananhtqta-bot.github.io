let EPN=10;
const XU='xuong',HD='nhangoi';
const bando=()=>{B(-60,1150,1200,900,0,lg(0,1150,0,1600,'#8a5230','#4a2818'));B(-60,1136,1200,26,0,'#b8763f')};
EP=[
["Y","Đêm ấy, chính em là người đã mách.",.7,'q',()=>{Z.S(bg(XU),()=>lua(540,730,1.85,{...op('Y',{m:'cry'},0)}),{z1:1.18});HK('CHÍNH EM GÁI','LÀ NGƯỜI ĐÃ MÁCH!')},'H H@e'],
["R","Cả nhà lặng đi. Con cá vàng trên tay Thắm, dừng lại ngay trước ổ khoá.",.4,'d',()=>PR(XU,()=>{o2(540,820,520,'rgba(255,230,140,.4)');hopthiec(540,900,1.25);hand2(900,620,1.1,-1.2);cacang(690,700,.75,.1+.05*Math.sin(Z.t*9))},1.14),'Q'],
["Y","Hồi đó em nợ lão Lực một món tiền. Lão hỏi, vợ lão đi đâu.",.35,'s',()=>S2('nhaluc','Y',{m:'fear'},'L',{m:'smirk'}),''],
["Y","Em cứ tưởng vợ chồng cãi nhau. Nên em bảo, chị ấy nhờ chị em chở đò.",.5,'s',()=>S1('nhaluc','Y',{m:'sad'},{z:1.16}),''],
["R","Chỉ một câu lỡ miệng. Nửa tiếng sau, tàu cát rời bến, không bật đèn.",.5,'t',()=>Z.S(bg('song2'),()=>taucat(300+240*Z.u/Z.d,900,.95,0),{z1:1.1}),'X R'],
["H","Sao bảy năm trời, em không nói với ai?",.4,'s',()=>S1(XU,'H',{m:'cry'},{z:1.14}),''],
["Y","Em sợ. Em sợ mẹ nhìn em, đúng như chị đang nhìn em bây giờ.",.6,'s',()=>S2(XU,'Y',{m:'cry'},'H',{m:'cry'}),''],
["Y","Em chăm cái Na bảy năm, là em trả nợ. Chứ em có tốt đẹp gì đâu.",.5,'s',()=>Z.S(bg('ngo'),()=>{lua(660,740,1.45,{...op('Y',{m:'sad',ly:.5},-.4)});na(350,960,1.15,{...Z.o,m:'smile',lx:.4})}),''],
["K","Thế ai đã mách lão, là Thắm còn sống?",.35,'d',()=>S1(XU,'K',{m:'angry'}),''],
["Y","Không phải em. Bà hàng xóm kể chuyện nốt ruồi ngoài chợ, lão nghe được.",.4,'h',()=>Z.S(bg('ngo'),()=>{dan(350,760,1.4,{...Z.o,m:Math.sin(Z.t*7)>0?'shock':'smile',lx:.7});dan2(790,790,1.35,{...Z.o,m:'shock',lx:-.7})}),'M'],
["Y","Đêm qua em nghe mẹ nói, dưới mộ giấu một thứ. Nên em ra đào trước.",.45,'t',()=>Z.S(bg('nghiadia'),()=>{mo(730,960,1.05);lua(320,800,1.35,{...op('Y',{m:'fear',ly:.5},.6)});G(520,1090,.8,.35+.12*Math.sin(Z.t*5),()=>{B(-10,-330,20,380,6,'#8a5a30');D('M-50 40H50L40 150Q0 190-40 150Z','#9aa4ae',5,'#3a4250')});nlua(180,1130,.6,Z.t)}),'C@1 C@2'],
["R","Năm xưa, Duyên mua hai chiếc hộp giống hệt nhau, tặng Thắm một chiếc. Lụa đổ đầy bánh cáy vào đó, rồi tráo.",.5,'h',()=>PR(HD,()=>{bando();for(const k of[-1,1])hopthiec(540+k*245,960,.92);if(Z.u>Z.d*.55){banhcay(295,790+10*Math.sin(Z.t*2),.8,0,5);NH('HỘP TRÁO','#a06a1c',Z.d*.55,560,.8)}},1.08),'B@e-1.4'],
["R","Thắm xoay con cá vàng. Tách một tiếng, ổ khoá bật mở.",.6,'q',()=>PR(XU,()=>{o2(540,760,600,'rgba(255,235,150,.6)');const q=Z.u>Z.d*.62;okhoa(540,820,1.35,q);cacang(540-15,875,.95,q?.35:0)},1.18),'C@e-1.2 B@e-.6'],
["H","Đây rồi. Từng chuyến cát hút trộm, ngay sát chân đê.",.45,'t',()=>PR(XU,()=>soghi(540,790,1.2,-.03+.01*Math.sin(Z.t)),1.12),'H@e'],
["R","Dưới cuốn sổ, còn một cuộn băng nhỏ. Tùng lắp nó vào chiếc đài cũ.",.4,'d',()=>PR(XU,()=>{if(Z.u<Z.d*.5)bangcat(540,780,1.5,-.06,0);else{bando();daibang(540,900,1.05,Z.t)}},1.1),'C@e-1.6'],
["L","Đê sạt thì kệ nó. Tao có tiền, là xong hết.",.6,'t',()=>{Z.S(bg(XU),()=>{bando();daibang(540,900,1.05,Z.t)},{z1:1.14});NH('GIỌNG TRONG BĂNG','#a02020',.2,470)},'H@e'],
["R","Nửa đêm, anh Vinh nghe đi nghe lại cuộn băng, tới ba lần.",.35,'d',()=>S1('trucban','T',{m:'angry'},{f:()=>{bando();daibang(540,1085,.5,Z.t)}}),''],
["T","Vụ hút cát, thế này là đủ. Nhưng vụ đâm chìm đò, thì lão sẽ chối đến cùng.",.45,'d',()=>S2('trucban','T',{m:'sad'},'H',{m:'sad'}),''],
["H","Vậy thì phải để chính miệng lão nói ra.",.5,'t',()=>S1('trucban','H',{m:'cold'},{z:1.2}),'H@e'],
["R","Về đến nhà, Thắm cởi chiếc áo khoác, choàng lên vai em gái.",.35,'w',()=>S2(HD,'H',{m:'soft'},'Y',{m:'cry'}),''],
["H","Em có lỗi. Nhưng người đâm chìm đò, không phải là em.",.6,'w',()=>S1(HD,'H',{m:'cry'},{z:1.14}),''],
["R","Trên bàn có tờ giấy mời. Ngày mai, ông Lực làm lễ động thổ. Đúng rằm tháng Mười.",.45,'t',()=>PR(HD,()=>giaymoi(540,780,1.15,-.04),1.12),'P H@e'],
["H","Mẹ ơi. Chiếc áo mưa vàng năm ấy, mẹ còn giữ không?",.5,'q',()=>PR(HD,()=>{if(Z.u<Z.d*.5)tham(540,730,1.8,{...op('H',{m:'cold'},0)});else{o2(540,720,560,'rgba(255,225,120,.5)');aomua(540,760,1.15,.02*Math.sin(Z.t*2))}},1.14),'H@e-1.4'],
["R","Thắm định làm gì với chiếc áo mưa? Đem nộp làm chứng, hay mặc đến dự lễ?",3.4,'e',()=>END('CHIẾC ÁO ĐỂ LÀM GÌ?','NỘP LÀM CHỨNG','MẶC ĐẾN DỰ LỄ','TẬP 11: NGƯỜI CHẾT DỰ TIỆC',E1('H','sad'),()=>trummu(800,760,1.45,Z.t)),'']];
