let EPN=4;
const GC='goc',TD='trada';
const giuhd=()=>{hopdong(760,900,.55,.06);hand2(900,1130,.8,-.35,'#ffffff',QKIEU.skin)};
EP=[
["R","Sáng chủ nhật, ông bố thuê bị bắt quả tang, ngay giữa chợ.",.5,'t',()=>{Z.S(bg(GC),()=>{khiem(540,760,1.7,{...Z.o,m:'shock',f:()=>{}});dep(540,1190,.75,-.05,1);for(const k of[-1,1])hand2(540+k*215,1220,.85,k*-.5,'#8f8a6c',QKHIEM.skin)},{z1:1.14});HK('BỐ THUÊ 500 NGHÌN','BỊ BẮT QUẢ TANG!')},'H C@1.2'],
["Y","Bác Phượng nhìn đi. Đại gia ngành giày của bác đấy!",.4,'t',()=>S2(GC,'Y',{m:'smirk'},'B',{m:'shock'}),''],
["R","Ông Khiêm ngồi trên ghế nhựa, tay đang khâu dở chiếc dép rách.",.4,'d',()=>S1(GC,'P',{m:'n',ly:.3},{f:()=>{dep(540,1150,.85,.04*Math.sin(Z.t*3),0);for(const k of[-1,1])hand2(540+k*225,1190+Math.sin(Z.t*4+k)*8,.85,k*-.5,'#8f8a6c',QKHIEM.skin)}}),''],
["B","Ông... ông dám lừa cả tôi à?",.4,'t',()=>S1(GC,'B',{m:'angry'},{z:1.18}),'H@e'],
["P","Bà hỏi gì, tôi trả lời đúng thế. Có câu nào sai đâu?",.4,'h',()=>S1(GC,'P',{m:'n'}),''],
["P","Cả chợ này, ai muốn đi xa, chẳng phải qua tay tôi.",.35,'h',()=>PR(GC,()=>{dep(330,700,.8,-.1,0);giayb(760,720,.75,Z.t);dep(760,1010,.8,.08,0);giayb(320,1030,.75,Z.t+1);NH('KHÂU XONG MỚI ĐI ĐƯỢC!','#2f6f8a',1.2,1130)}),''],
["G","Đúng rồi! Mặt tiền cổng chợ, vỉa hè, lấy đâu ra tiền thuê!",.4,'h',()=>S1(TD,'G',{m:'smile'},{f:bantra}),'L@e'],
["R","Cả khu chợ cười ầm lên. Mặt bà Phượng, đỏ như gấc chín.",.35,'h',()=>Z.S(bg(TD),()=>{uv(170,820,1,{...Z.o,m:'smile',lx:.6});tom(920,900,1,{...Z.o,m:'smile',lx:-.6});phuong(540,760,1.55,{...Z.o,m:'angry'});G(540,760,1.55,0,()=>{for(const k of[-1,1])O(k*50,60,36,24,'rgba(230,30,40,.45)')});if(Math.sin(Z.t*6)>-2)for(let i=0;i<4;i++)T('HA HA',[190,860,330,770][i],[560,600,450,430][i]+10*Math.sin(Z.t*8+i),[60,54,46,50][i],'#fff',{st:'#7a2a1a',lw:12})}),'M'],
["Y","Còn đây nữa ạ. Hợp đồng thuê bố, một ngày, năm trăm nghìn!",.4,'t',()=>Z.S(bg(GC),()=>{kieu(300,770,1.4,{...op('Y',{m:'smirk'},.6)});hopdong(760,830,.72,.05+.02*Math.sin(Z.t*3));hand2(900,1160,.9,-.2,'#ffffff',QKIEU.skin,900)},{z1:1.12}),'P H@e'],
["R","Ngân vừa bê bát bún cá ra tới nơi. Cô đứng chết lặng.",.4,'q',()=>S1(TD,'H',{m:'shock'},{f:()=>{bun(540,1150,.85,Z.t);for(const k of[-1,1])hand2(540+k*225,1190,.85,k*-.6)}}),'Q'],
["H","Cháu xin lỗi bác. Cháu không có bố. Cháu sợ bác không cho cưới.",.45,'s',()=>S1(TD,'H',{m:'cry',ly:.3},{z:1.16}),''],
["B","Không bố không mẹ, lại còn nói dối. Thôi, không cưới xin gì nữa!",.4,'t',()=>S2(TD,'B',{m:'angry'},'H',{m:'cry',ly:.4}),'H@e'],
["K","Mẹ ơi, con biết từ hôm ấy rồi. Cái mác trên áo vest, là con cắt hộ bác ấy.",.45,'h',()=>Z.S(bg(TD),()=>{dat(400,760,1.6,{...op('K',{m:'n'},.4)});G(800,860,1.3,.1*Math.sin(Z.t*3),()=>{D('M0-90V-10',null,5,'#fff');B(-66,0,132,170,12,'#fff6dc',5,'#c9a04a');T('MỚI',0,58,46,'#c23a34');T('100%',0,118,36,'#5a4a3a')});hand2(830,1120,.8,-.15,'#8fa3c4',QDAT.skin,900)}),'B@e-1'],
["K","Con cưới Ngân, chứ con có cưới cái hợp đồng đâu.",.5,'w',()=>S2(TD,'K',{m:'soft'},'H',{m:'cry'}),''],
["B","Anh im ngay! Từ giờ, cấm nó bước chân vào nhà tôi!",.45,'t',()=>S1(TD,'B',{m:'angry'},{z:1.18}),''],
["P","Này cô Phượng. Tôi hỏi cô một câu.",.6,'q',()=>S1(GC,'P',{m:'cold'},{z:1.16}),'H@e'],
["R","Ông Khiêm đặt chiếc dép xuống. Từ từ bỏ mũ, bỏ kính ra.",.4,'q',()=>S1(GC,'P',{m:'cold',km:Z.u>Z.d*.5,kk:Z.u>Z.d*.72},{z:1.22,s:1.95}),''],
["P","Góc mái phía đông nhà cô, cứ mưa to, là vẫn dột, đúng không?",.5,'q',()=>S1(GC,'P',{m:'cold',km:1,kk:1},{z:1.18,s:2}),'H@e'],
["R","Bà Phượng nhìn thật kỹ. Bên lông mày ông, có một vết bỏng cũ.",.4,'q',()=>Z.S(bg(GC),()=>{khiem(420,900,2.7,{...Z.o,m:'cold',km:1,kk:1,nb:1});const q=bk((Z.u-Z.d*.5)/.3);if(q>0)G(420+72*2.7,900-22*2.7,q+.001,0,()=>O(0,0,84,70,null,10,'#ff4d62'))},{z1:1.14}),'Q'],
["B","Anh Khiêm? Có phải là anh Khiêm không?",.6,'q',()=>S1(GC,'B',{m:'fear',sweat:1},{z:1.24,s:2}),'H H@e'],
["R","Phải. Hai mươi tám năm trước, ngôi nhà ấy, là của chính ông.",.5,'d',()=>PR('congp',()=>{hac(170,900,.95);hac(910,900,.95,-1);khiem(540,800,1.35,{...Z.o,m:'sad',km:1,kk:1});grade('#d8a868',.5);NH('CHỦ CŨ NGÔI NHÀ','#8a4a26',.9,400)},1.14),'H@.9'],
["R","Ngân tưởng thế là hết. Nào ngờ, bà Phượng nắm chặt lấy tay cô.",.4,'t',()=>S2(TD,'B',{m:'fear',sweat:1},'H',{m:'shock'},{f:()=>{hand2(500,1150,.95,1.35,'#8a1f3c',QPHUONG.skin);hand2(690,1150,.9,-1.35)}}),''],
["B","Cưới! Cưới ngay tuần sau cũng được!",.7,'t',()=>S1(TD,'B',{m:'smile',sweat:1},{z:1.2}),'H@e'],
["R","Vì sao bà đổi ý nhanh thế? Vì hối hận, hay vì sợ ông nói ra chuyện cũ?",3.4,'e',()=>END('SAO ĐỔI Ý NHANH THẾ?','HỐI HẬN','SỢ CHUYỆN CŨ','TẬP 5: BỐ CHÁU ĐÂU?',E1('B','cry'),E2('B','fear')),'']];
