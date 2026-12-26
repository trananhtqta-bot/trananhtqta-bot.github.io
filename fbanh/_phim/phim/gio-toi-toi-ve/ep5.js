let EPN=5;
const TOI=()=>grade('#5a6690',.5),XG=()=>BG.xuong(Z.t),am=()=>o2(540,1000,900,'rgba(255,180,90,.3)');
const SX=(k,o,q={})=>S1(()=>{XG();am()},k,o,{...q,f:()=>{q.nl!==0&&nlua(885,1225,.9,Z.t);q.f&&q.f()}});
EP=[
["R","Tấm thiệp cưới này, chỉ in đúng một bản.",.5,'d',()=>{Z.S(bg('nghiadia'),()=>{thiep(540,800,1.05,-.04+.02*Math.sin(Z.t*2))},{z1:1.14});HK('THIỆP CƯỚI CHỒNG TÔI','CHỈ IN MỘT BẢN!')},'H'],
["R","Bà Mận không biết. Cả làng cũng không ai biết. Vậy ai đã gửi nó, đến tận tay chị?",.4,'d',()=>S2('nghiadia','H',{m:'shock'},'B',{m:'fear'}),''],
["H","Mẹ ơi, chuyện thiệp để sau. Con phải tìm bằng được cái hộp thiếc của chị Duyên.",.4,'t',()=>S1('nghiadia','H',{m:'angry'},{z:1.14}),''],
["R","Đêm ấy, Duyên giấu cuốn sổ trong một hộp bánh cáy, ngay dưới ván đò của Thắm.",.45,'d',()=>PR('song2',()=>{o2(540,820,560,'rgba(255,210,120,.4)');hopthiec(540,800,1.35,.03*Math.sin(Z.t*2));NH('CUỐN SỔ Ở TRONG NÀY','#8a1a1c',1.2,340)}),'H@1.2'],
["R","Nghe nhắc đến cái hộp, ông Thuần bỗng quay mặt đi.",.5,'q',()=>S1('nghiadia','P',{m:'cold',lx:.95,ly:.3,r:.05},{z:1.16}),'Q'],
["B","Cái đò vỡ, thằng Tùng vớt lên rồi. Nó để ở xưởng, không cho ai đụng vào.",.4,'d',()=>S1('nghiadia','B',{m:'sad'}),''],
["R","Hai giờ sáng. Thắm lẻn vào xưởng đóng thuyền của chồng.",.4,'d',()=>{Z.S(bg('xuong'),()=>tham(200+340*ez(Z.u/2),760,1.55,{...Z.o,m:'fear',lx:.8}));TOI()},'C@.3'],
["R","Con đò cũ vẫn nằm đó. Nó đã vỡ đôi, mà được ai ghép lại, từng mảnh một.",.5,'s',()=>{PR('xuong',()=>{o2(540,900,560,'rgba(200,215,255,.22)');dova(540,960,1.15,-.02);for(const x of[260,820])D(`M${x-60} 1240L${x} 1080 ${x+60} 1240`,null,20,'#6a4628')},1.16);grade('#6a78a0',.35)},''],
["R","Chị vừa quỳ xuống cạy tấm ván, thì trong góc tối, một que diêm loé lên.",.45,'t',()=>{const q=Z.u>Z.d-1.7;Z.S(bg('xuong'),()=>{bong(540,760,1.55);if(q){diem(760,1100,1.1,Z.t);hand2(768,1310,.95,-.1,'#141420',['#6a4a38','#4a3226'])}},{z1:1.12});if(!q)grade('#0a0c18',.8)},'C@.8 H@e-1.2'],
["K","Em về rồi à.",.9,'q',()=>SX('K',{m:'sad'},{z:1.16,nl:0,f:()=>{diem(850,1120,.9,Z.t);hand2(858,1300,.85,-.12,'#46603a',PTUNG.skin)}}),'Q'],
["R","Tùng ngồi đó, trên đống gỗ. Hình như, anh đã ngồi chờ từ lâu lắm rồi.",.4,'s',()=>SX('K',{m:'soft',ly:.3}),''],
["H","Anh... anh biết là em sao?",.4,'s',()=>SX('H',{m:'shock'},{z:1.18}),''],
["K","Anh biết từ lúc bưng mâm. Em bịt mặt, nhưng đôi mắt em, anh quên làm sao được.",.45,'s',()=>SX('K',{m:'cry'}),''],
["H","Biết em còn sống, sao anh vẫn cưới cái Lụa?",.5,'t',()=>SX('H',{m:'cry'},{z:1.16}),''],
["K","Anh có cưới ai đâu. Cái thiệp ấy, là do anh làm ra.",.8,'q',()=>Z.S(()=>{XG();am()},()=>{tung(350,740,1.5,{...op('K',{m:'sad'},.4)});thiep(815,880,.6,.07);nlua(120,1240,.7,Z.t)},{z1:1.12}),'H@e'],
["K","Áo len gửi cho cái Na, cổ áo nào cũng lỡ mất một mũi. Chỉ có em đan như thế.",.45,'w',()=>PR(()=>{XG();am()},()=>{D('M200 560Q540 480 880 560L850 1120Q540 1200 230 1120Z',lg(0,520,0,1160,'#ffcf5a','#e39a2a'),6,'#9a6010');for(let r=0;r<7;r++)for(let i=0;i<9;i++)if(!(r==1&&i==5))D(`M${274+i*62} ${640+r*68}l20 20 20-20`,null,8,'rgba(255,255,255,.6)');if(Z.u>2.2)G(604,720,bk((Z.u-2.2)/.3)+.001,0,()=>{O(0,0,62,62,null,9,'#ff4d62')})}),'B@2.2'],
["R","Anh lần theo dấu bưu điện, ra tận làng chài. Rồi đứng từ xa, nhìn chị ngồi vá lưới.",.45,'s',()=>PR('song',()=>{G(660,1010,.8,0,()=>{tham(0,-120,1,{...Z.o,m:'soft',ly:.7,nb:1});D('M-330 150Q-120 40 60 170Q230 60 350 200L300 470H-320Z','rgba(210,235,225,.5)',4,'#5f8a80');for(let i=0;i<9;i++)D(`M${-300+i*70} 160L${-250+i*62} 470M${-250+i*62} 160L${-300+i*70} 470`,null,3,'rgba(60,100,90,.6)')});bong(150,1080,1.15,'rgba(50,34,36,.93)')},1.12),''],
["H","Anh tìm thấy em rồi, sao không gọi em?",.4,'s',()=>SX('H',{m:'cry'}),''],
["K","Em bỏ đi, chắc phải có lý do. Anh sợ gọi, em lại đi mất.",.45,'s',()=>SX('K',{m:'sad',ly:.4}),''],
["K","Nên anh mới gửi tấm thiệp. Nếu còn thương anh, thì thể nào em cũng về.",.6,'w',()=>S2(()=>{XG();am()},'K',{m:'smile'},'H',{m:'cry'},{f:()=>nlua(540,1270,.75,Z.t)}),''],
["R","Bảy năm rồi, Thắm mới lại được khóc trên vai chồng.",.6,'w',()=>Z.S(()=>{XG();o2(540,800,800,'rgba(255,190,100,.45)')},()=>{tung(640,690,1.6,{...Z.o,m:'close',r:-.07});tham(425,840,1.45,{...Z.o,m:'cry',lx:.5,r:.15});nlua(910,1240,.9,Z.t)},{z1:1.12}),''],
["R","Nhưng ngoài cửa xưởng, có một người đang đứng nghe hết. Là Lụa.",.8,'t',()=>{Z.S(bg('ngo'),()=>{lua(540,750,1.7,{...Z.o,m:'cry'});},{z1:1.14});grade('#38447a',.72)},'Q H@e'],
["R","Lụa thầm thương anh rể, đã bảy năm nay. Cô sẽ mừng cho chị, hay là hận chị?",3.4,'e',()=>END('LỤA SẼ LÀM GÌ?','MỪNG CHO CHỊ','HẬN CHỊ','TẬP 6: ĐỨA CON HỎI MẸ',E1('Y','soft'),E2('Y','cry')),'']];
