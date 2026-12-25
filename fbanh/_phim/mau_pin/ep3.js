let EPN=3;PIN=[90,80,19];TEN.M=['THỢ SỬA MÁY','#86d0ff'];
const treo=()=>G(850,520,.62,0,()=>{D('M-150-120Q0-190 150-120',null,14,'#caa06a');D('M0-170V-230',null,10,'#caa06a');D('M-60-120L-200-60-190 420H190L200-60 60-120 0-60Z',lg(0,-120,0,420,'#7f9cc0','#52719a'),4,'#2a3f66');D('M0-60V420',null,5,'#2a3f66');B(-130,60,80,84,8,null,5,'#ffe9b8');B(50,60,80,84,8,null,5,'#ffe9b8')});
const vien=()=>{BG.bv(0);B(640,760,420,500,10,'#dfeef0',8,'#9fbcc0');T('THU VIỆN PHÍ',850,820,44,'#2f8a88');G(430,760,1.6,0,()=>{D('M-98 40C-120-176 120-176 98 40C80 90-80 90-98 40Z','#1c1616');D('M-60 70H60V190H-60Z','#dca888');D('M-70 170C-190 200-230 260-250 400L-290 1300H290L250 400C230 260 190 200 70 170Z',lg(0,170,0,900,'#7f9cc0','#52719a'),5,'#2a3f66');D('M-150 330Q0 380 150 330M0 200V900',null,5,'#2a3f66')})};
EP=[
["R","Người chồng này, chưa bao giờ là chồng của Hạ.",.4,'t',()=>{Z.S(bg('phong'),()=>{K1();ha(330,860,1.45,{...Z.o,m:'shock',lx:.8})});HK('CƯỚI 2 NĂM MỚI BIẾT','MÌNH KHÔNG CÓ CHỒNG!')},'H'],
["K","Nó đòi ra phường đăng ký. Em cất tờ giấy kia cho kỹ vào.",.4,'d',()=>S1('st','K',{m:'fear',lx:.9},{f:()=>G(745,800,.42,.15,()=>B(-120,-230,240,460,40,'#15151d',8,'#3b3b4a'))}),''],
["R","Hai năm nay, cứ nhắc đăng ký, là anh ta kêu bận.",.35,'d',()=>{S1('toi','H',{m:'cold',lx:.9});},''],
["R","Hóa ra không phải bận. Mà là, không thể.",.6,'d',()=>S1('toi','H',{m:'cold'},{z:1.2,s:2}),'H@1.6'],
["R","Sáng hôm sau, Hạ ôm một bó hồng đến tìm Vân.",.35,'t',()=>S1('kt','H',{m:'smile'},{y:640,f:()=>bouq(540,1200,2.6,0,['#e0334f','#ff5f78','#c4203a'])}),''],
["H","Tao sắp đăng ký kết hôn rồi. Mày làm chứng cho tao nhé?",.35,'t',()=>S2('kt','H',{m:'smile'},'Y',{m:'shock'}),''],
["Y","Vội gì. Đàn ông bị ép, là họ chán đấy.",.35,'t',()=>S1('kt','Y',{m:'smile',lx:.6,sweat:1}),''],
["H","Anh ấy bảo, cả đời này chỉ đứng tên với một người thôi.",.6,'t',()=>S1('kt','H',{m:Z.v>0?'smirk':'smile'}),'H@e'],
["R","Mặt Vân đổi sắc. Hạ đi ra, cố ý để cửa hé.",.4,'d',()=>S1('kt','Y',{m:'angry'},{z:1.16}),''],
["R","Qua khe cửa, Vân rút tờ giấy ra, vuốt lên tên Khải.",.35,'d',()=>{Z.S(bg('kt'),()=>{vy(560,640,1.5,{...Z.o,m:'soft',ly:.8});cert(560,1190,.62,-.04,(Z.u-1)/1,0)});for(const[a,b]of[[-40,300],[820,400]])B(a,-40,b,2000,0,lg(a,0,a+b,0,'#1a0f0a','#3a2418'))},''],
["R","Hạ chụp liền ba tấm.",.5,'d',()=>{S1('hl','H',{m:'cold'},{y:640,f:()=>G(540,1180,.72,0,()=>{B(-220,-330,440,660,50,'#15151d',8,'#3b3b4a');O(-130,-240,46,46,'#0b0d14',8,'#5a6470')})});for(const k of[.3,.75,1.2])flash(.8-Math.abs(Z.u-k-.06)*8)},'C@.3 C@.75 C@1.2'],
["R","Người ta hay giấu bí mật. Nhưng khi ghen, lại lôi ra ngắm.",.45,'d',()=>S1('hl','H',{m:'smirk'}),''],
["R","Ngày đăng ký, là ba năm trước. Trước đám cưới của Hạ một năm.",.45,'d',()=>PR('den',()=>{cert(540,740,1.12,-.02,1,1);if(Z.u>1)G(540,1130,bk((Z.u-1)/.3)+.001,-.03,()=>{B(-430,-60,860,120,20,'#c8283c');T('TRƯỚC ĐÁM CƯỚI 1 NĂM',0,4,58,'#fff')})}),'H@1'],
["R","Vì bố chồng từng hứa, ai cưới Hạ, ông giao cho tiệm hoa.",.35,'s',()=>S2('th','P',{m:'smile'},'H',{m:'smile'}),''],
["R","Họ cần tiệm hoa. Nên họ cần, một cô dâu.",.6,'s',()=>{S2('sanh','K',{m:'smirk',lx:.9},'Y',{m:'smirk'});},'H@e'],
["H","Kiếp trước mình khóc vì mất chồng. Hóa ra, mình chưa từng có chồng.",.6,'s',()=>S1('song','H',{m:Z.v>-1.4?'cold':'cry'}),''],
["R","Chiều muộn, Hạ mang điện thoại cũ đến một tiệm sửa máy.",.35,'w',()=>S2('tiem','H',{m:'n'},'M',{m:'n',d:'ao'},{f:()=>{}}),''],
["H","Anh xem giúp em. Máy này, sạc mãi không vào pin.",.35,'w',()=>S1('tiem','H',{m:'soft'},{y:660,f:()=>G(540,1190,.5,0,()=>dt(0,0,1,.1,0))}),''],
["M","Máy này lạ thật. Để anh xem.",.45,'w',()=>S1('tiem','M',{m:Z.v>-.9?'n':'soft',d:'ao'}),''],
["R","Ngón tay anh vừa chạm vào, màn hình bỗng sáng.",.45,'d',()=>PR('tiem',()=>{dt(540,720,1.05,0,Z.u>1.3?1:0);tay(700,1130,1.1,-.5,'#8d99a6')}),'V@1.3 H@1.3'],
["R","Bệnh viện, năm năm trước. Có người đang đóng viện phí cho mẹ Hạ.",.4,'d',()=>DTA(vien,{p:80}),''],
["R","Không phải Khải. Người ấy mặc áo khoác bò bạc màu.",.4,'d',()=>{BG.den();G(0,0,1,0,()=>{c.translate(540,800);c.scale(1.25+.1*Z.u/Z.d,1.25+.1*Z.u/Z.d);c.translate(-470,-800);vien()});NH('KHÔNG PHẢI KHẢI!','#c8283c',.2)},'H'],
["R","Hạ nhìn lên. Chiếc áo ấy, đang treo sau lưng người thợ.",.9,'w',()=>S1(()=>{BG.tiem(Z.t);},'M',{m:'soft',d:'ao',ly:.3},{x:380,y:760,s:1.5,f:()=>{treo();if(Z.u>1.4)O(850,560,190,250,null,12,'#ffd23a')}}),'B@1.4'],
["R","Năm năm trước, ai mới là người cứu mẹ Hạ? Bạn đoán đi.",3.4,'e',()=>END('AI ĐÃ CỨU MẸ HẠ?','KHẢI','ANH THỢ','TẬP 4: YÊU NHẦM NGƯỜI',E1('K','smirk'),E2('M','soft',{d:'ao'})),'']];
function K1(){kai(770,730,1.45,{...Z.o,m:'smirk',lx:-.6})}
