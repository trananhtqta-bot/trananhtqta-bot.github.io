from lib import *
# Con đường đỏ trên bản đồ quy hoạch chạy xuyên giữa phòng khách
KH="/home/claude/v/kho/";k="nd12";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
XL=(16,72,56,255);TR=(255,255,255,255);DO=(220,52,40,255);XANH=(20,138,84,255);CAM=(255,178,66,255);XAM=(96,110,104,255);KEM=(255,250,232,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=XL,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
def moc(s,c=DO,z=96):
    f_=F("BVP-Bold",z);w=int(f_.getlength(s))+80;h=int(z*1.6);im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((4,4,w-5,h-5),22,fill=(255,255,255,250),outline=c,width=12);q.text((w/2,h/2-z*.04),s,font=f_,fill=c,anchor="mm");return np_rgba(im)
def dong(f,o,cx,cy,t,t0,rot):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.08),1+.9*(1-min(1,q/.16))**2,rot)
def dau(ok,s=100):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((4,4,s*2-4,s*2-4),fill=XANH if ok else DO)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=26,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=26);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=26)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
fr=lambda i,p:A[i]+(B[i]-A[i])*p
s=2
# ---- nền 1: phố ban ngày, trời xanh lá nhạt
def nenpho():
    im=Image.new("RGB",(W*s,H*s));q=ImageDraw.Draw(im);a,b=np.array((168,222,196)),np.array((248,246,214))
    for y in range(H*s):q.line((0,y,W*s,y),fill=tuple(int(x) for x in a+(b-a)*min(1,y/(1400*s))))
    for x,y in((160,520),(860,600)):
        for d,r in((0,40),(50,58),(108,38)):q.ellipse(((x+d-r)*s,(y-r)*s,(x+d+r)*s,(y+r)*s),fill=(255,255,250))
    q.rectangle((0,1480*s,W*s,1540*s),fill=(214,206,184));q.rectangle((0,1540*s,W*s,H*s),fill=(88,104,104))
    for x in range(-40,W,220):q.rectangle((x*s,1828*s,(x+120)*s,1842*s),fill=(240,236,214))
    return np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
PHO=nenpho()
def nha(w,h,tuong,mai,mo=False):   # nhà 2 tầng nhìn thẳng
    im=Image.new("RGBA",((w+80)*s,(h+170)*s),(0,0,0,0));q=ImageDraw.Draw(im);X=40;Y=170;rr=lambda a,b,c,d,col,r=0:q.rounded_rectangle(((X+a)*s,(Y+b)*s,(X+c)*s,(Y+d)*s),r*s,fill=col)
    q.polygon([((X-36)*s,Y*s),((X+w/2)*s,8*s),((X+w+36)*s,Y*s)],fill=mai);rr(0,0,w,h,tuong)
    rr(0,h*.47,w,h*.47+20,mai)
    for a in(.12,.58):rr(w*a,h*.1,w*(a+.30),h*.37,(255,255,255,255),8);rr(w*a+12,h*.1+12,w*(a+.30)-12,h*.37-12,(146,206,232,255));rr(w*(a+.15)-5,h*.1,w*(a+.15)+5,h*.37,(255,255,255,255))
    if not mo:rr(w*.12,h*.6,w*.46,h*.86,(255,255,255,255),8);rr(w*.12+12,h*.6+12,w*.46-12,h*.86-12,(146,206,232,255));rr(w*.60,h*.58,w*.86,h,(150,84,54,255),8);q.ellipse(((X+w*.80)*s,(Y+h*.79)*s,(X+w*.80+18)*s,(Y+h*.79+18)*s),fill=CAM)
    return np_rgba(im.resize((w+80,h+170),Image.LANCZOS))
N0=nha(520,720,(255,240,206,255),(222,92,62,255));NL=nha(330,560,(206,222,214,255),(140,160,152,255));NR=nha(330,620,(216,214,226,255),(150,146,170,255))
def cat():   # nhà cắt ngang: phòng ngủ trên, phòng khách dưới
    w,h=820,800;im=Image.new("RGBA",((w+100)*s,(h+210)*s),(0,0,0,0));q=ImageDraw.Draw(im);X=50;Y=210;rr=lambda a,b,c,d,col,r=0:q.rounded_rectangle(((X+a)*s,(Y+b)*s,(X+c)*s,(Y+d)*s),r*s,fill=col)
    q.polygon([((X-46)*s,Y*s),((X+w/2)*s,8*s),((X+w+46)*s,Y*s)],fill=(222,92,62,255));rr(0,0,w,h,(244,222,178,255));rr(24,24,w-24,330,(186,220,236,255));rr(24,362,w-24,h-24,(255,240,206,255))
    rr(60,200,360,310,(120,150,214,255),18);rr(60,170,150,240,(255,255,255,255),16);rr(40,130,64,320,(150,84,54,255));rr(500,60,700,220,(255,255,255,255),8);rr(514,74,686,206,(150,206,240,255))
    rr(24,h-60,w-24,h-24,(190,124,80,255));rr(90,540,420,700,(232,120,84,255),30);rr(60,620,450,745,(214,98,66,255),26)
    rr(560,600,770,740,(150,84,54,255),10);rr(575,470,755,590,(40,56,60,255),10);rr(150,410,350,510,(255,255,255,255),6);rr(164,424,336,496,(140,196,150,255))
    q.line(((X+500)*s,(Y+362)*s,(X+500)*s,(Y+420)*s),fill=(90,70,50,255),width=6*s);q.pieslice(((X+455)*s,(Y+400)*s,(X+545)*s,(Y+490)*s),180,360,fill=CAM)
    return np_rgba(im.resize((w+100,h+210),Image.LANCZOS))
CAT=cat();XE=png("do_vat/xe_may.png",250)
def duongngang(f,x1,y,h=210):   # con đường quy hoạch kéo từ trái tới x1
    x1=int(x1)
    if x1<=0:return
    r=f[y:y+h,:x1];r[:]=(r*.12+np.array((104,96,92))*.88).astype(np.uint8);r[:12]=(40,52,220);r[-12:]=(40,52,220)
    for x in range(30,W,170):
        if x<x1:cv2.rectangle(f,(x,y+h//2-8),(min(x1,x+96),y+h//2+8),(235,246,255),-1)
# ---- nền 2: bản đồ giấy
def bando():
    im=Image.new("RGB",(W*s,H*s),(250,246,226));q=ImageDraw.Draw(im);R=np.random.default_rng(6);C=((204,232,190),(236,226,188),(216,236,206),(244,214,186),(196,222,226))
    for y in range(-40,H,250):
        for x in range(-60,W,215):
            q.rounded_rectangle((x*s,y*s,(x+188)*s,(y+210)*s),8*s,fill=C[int(R.integers(0,5))])
            for i in range(1,3):q.line(((x+i*63)*s,y*s,(x+i*63)*s,(y+210)*s),fill=(250,246,226),width=3*s)
            q.line((x*s,(y+105)*s,(x+188)*s,(y+105)*s),fill=(250,246,226),width=3*s)
    return np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
BD=bando();BDM=cv2.addWeighted(BD,.45,np.full_like(BD,(226,246,240)),.55,0)
def bdduong(f,p,y0=800):   # đường đỏ chéo trên bản đồ
    if p<=0:return
    a,b=np.array((-60,y0+260.)),np.array((1140,y0-40.));e=a+(b-a)*p;d=(b-a)/np.hypot(*(b-a));n_=np.array((-d[1],d[0]))*52
    o=f.copy();cv2.fillPoly(o,[np.int32([a+n_,e+n_,e-n_,a-n_])],(92,104,240),cv2.LINE_AA);f[:]=cv2.addWeighted(o,.78,f,.22,0)
    L=np.hypot(*(e-a));i=0
    while i<L:
        for g in(n_,-n_):cv2.line(f,tuple(np.int32(a+d*i+g)),tuple(np.int32(a+d*min(L,i+34)+g)),(30,30,200),8,cv2.LINE_AA)
        i+=58
def thua(f,x,y,t,w=230,h=230):
    cv2.rectangle(f,(x-w//2,y-h//2),(x+w//2,y+h//2),(120,214,255),-1);cv2.rectangle(f,(x-w//2,y-h//2),(x+w//2,y+h//2),(56,72,16),9+int(3*math.sin(t*5)))
G_=cv2.resize(N0,None,fx=.24,fy=.24,interpolation=cv2.INTER_AREA)
def ropeda():   # rào chắn công trường
    w,h=760,250;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im)
    for x in(90,w-120):q.rectangle((x*s,20*s,(x+30)*s,h*s),fill=(90,90,90,255))
    for y in(30,130):
        q.rounded_rectangle((0,y*s,w*s-1,(y+66)*s),10*s,fill=TR)
        for x in range(-20,w,100):q.polygon([((x+30)*s,y*s),((x+80)*s,y*s),((x+50)*s,(y+66)*s),(x*s,(y+66)*s)],fill=(236,84,48,255))
    a=im.resize((w,h),Image.LANCZOS);return np_rgba(a)
RAO=ropeda()
def dong_(ok,t,w=940):
    im=Image.new("RGBA",(w*s,130*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,130*s-1),26*s,fill=TR);q.text((140*s,62*s),t,font=F("BVP-Bold",58*s),fill=XL,anchor="lm");o=np_rgba(im.resize((w,130),Image.LANCZOS));blit(o[:,:,:3],dau(ok),22,15);return o
def so_(n,t,w=960):
    im=Image.new("RGBA",(w*s,130*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,130*s-1),26*s,fill=TR);q.ellipse((18*s,15*s,118*s,115*s),fill=XL);q.text((68*s,63*s),str(n),font=F("BVP-Bold",68*s),fill=TR,anchor="mm");q.text((144*s,62*s),t,font=F("BVP-Bold",56*s),fill=XL,anchor="lm");return np_rgba(im.resize((w,130),Image.LANCZOS))
def kinh():
    im=Image.new("RGBA",(520*s,520*s),(0,0,0,0));q=ImageDraw.Draw(im);q.line((330*s,330*s,480*s,480*s),fill=(150,84,54,255),width=52*s);q.ellipse((10*s,10*s,380*s,380*s),fill=(255,255,255,70),outline=XL,width=30*s);return np_rgba(im.resize((520,520),Image.LANCZOS))
KI=kinh()
G1=the("RẺ HƠN HẲN",DO,TR,72);T1=the("Nhà đẹp, giá rẻ",XL,TR,96);T2=the("Vì sao vậy?",CAM,XL,96)
Q1=the("Trên bản đồ quy hoạch",XL,TR,80);Q2=moc("ĐƯỜNG QUA GIỮA NHÀ",DO,78)
H1=the("Nhà trong quy hoạch",XL,TR,86);H2=the("Có mua bán được không?",TR,XL,72);H3=moc("CÒN TUỲ",(214,116,10,255),130);H4=the("Đã tới kế hoạch làm đường chưa?",TR,DO,56)
C1=the("Mới là quy hoạch",XANH,TR,96);C2=the("chưa tới kế hoạch làm",TR,XANH,66);C3=[dong_(1,"Vẫn được ở"),dong_(1,"Vẫn được mua bán")];C4=the("Khoản 4 Điều 76 Luật Đất đai 2024",XL,TR,38)
K1=the("Đã có kế hoạch làm",DO,TR,90);K3=[dong_(0,"Thường không được xây mới",1010),dong_(0,"Sau này còn bị thu hồi",1010)]
X1=the("Trước khi đặt cọc",XL,TR,92);X2=[so_(1,"Uỷ ban xã"),so_(2,"Văn phòng đăng ký đất đai")];X3=the("Hỏi đúng thửa đất đó",CAM,XL,80)
k1=the("0974 074 069",XL,(255,214,84,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",DO,TR,60)
NM=png("canh_doi_nguoi/mua_nha.png",760);NGAC=png("cam_xuc/nam_ngac_nhien.png",380);VUI=png("cam_xuc/nam_vui.png",380);LOA=png("cam_xuc/nam_lo.png",380)
sub=Sub(seg,TR,(255,214,84,255),(16,72,56,250),fn="BVP-Bold",size=56,y=1735,w=920)
def nhao(f,sc=1.0,x=540,day=1490,o=None):
    o=N0 if o is None else o;h,w=o.shape[:2];blit(f,o,x-w/2,day-h/2-h*sc/2,1,sc)
def canhhinh(c,t):
    a,b=T[c];q=t-a
    if c=="mo":
        f=PHO.copy();blit(f,NL,-120,1490-NL.shape[0]);blit(f,NR,790,1490-NR.shape[0]);nhao(f);tm=fr(0,.58)
        pop(f,T1,540,220,t,-1);pop(f,G1,420,1180,t,.35,-6);pop(f,T2,540,400,t,tm);blit(f,NGAC if t>tm else VUI,690,1130+4*math.sin(t*3))
    if c=="duong":
        f=PHO.copy();blit(f,CAT,540-CAT.shape[1]/2,1490-CAT.shape[0]);t1=fr(1,.38);u=ease((t-t1)/1.0);duongngang(f,1080*u,1190)
        if u>.9:x=-300+ (t-t1-.9)*560;blit(f,XE,x,1120+4*math.sin(t*20)) if x<1100 else None
        pop(f,Q1,540,180,t,a+.1);dong(f,Q2,540,350,t,fr(1,.66),-3)
    if c=="hoi":
        f=BDM.copy();thua(f,540,935,t);bdduong(f,ease((t-a)/.7),830);blit(f,G_,540-G_.shape[1]/2,935-G_.shape[0]/2);pop(f,H1,540,190,t,a+.1);pop(f,H2,540,340,t,fr(2,.22));dong(f,H3,540,1240,t,fr(2,.50),-4);pop(f,H4,540,1440,t,fr(2,.64))
    if c=="chua":
        f=PHO.copy();nhao(f,.86);o=f.copy()
        for i in range(0,W,70):cv2.line(o,(i,1290),(i+40,1290),(40,52,220),9);cv2.line(o,(i,1440),(i+40,1440),(40,52,220),9)
        f=cv2.addWeighted(o,.8,f,.2,0);blit(f,VUI,720,1130+4*math.sin(t*3));pop(f,C1,540,170,t,a+.1);pop(f,C2,540,310,t,fr(3,.30));pop(f,C3[0],540,460,t,fr(3,.56));pop(f,C3[1],540,610,t,fr(3,.78));pop(f,C4,540,1560,t,fr(3,.56)+.3)
    if c=="co":
        f=PHO.copy();nhao(f,.86);duongngang(f,1080*ease((t-a)/.8),1290,170);blit(f,LOA,735,960);z=t-fr(4,.12);blit(f,RAO,160,1300-400*(1-back(min(1,z/.5))),ease(z/.2)) if z>0 else None
        pop(f,K1,540,180,t,a+.1);pop(f,K3[0],540,350,t,fr(4,.42));pop(f,K3[1],540,500,t,fr(4,.80))
    if c=="xem":
        f=BDM.copy();thua(f,540,1010,t);bdduong(f,1,905);blit(f,G_,540-G_.shape[1]/2,1010-G_.shape[0]/2);pop(f,X1,540,180,t,a+.1);pop(f,X2[0],540,360,t,fr(5,.24));pop(f,X2[1],540,510,t,fr(5,.42));z=ease((t-fr(5,.62))/.6);blit(f,KI,345+520*(1-z),815+300*(1-z),z);pop(f,X3,540,1420,t,fr(5,.80))
    if c=="ket":
        f=PHO.copy();blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,1.2,T["mo"][1]-.4,fr(1,.2),fr(1,.60),T["duong"][1]-.4,fr(2,.4),T["hoi"][1]-.4,fr(3,.5),T["chua"][1]-.4,fr(4,.5),T["co"][1]-.4,fr(5,.5),T["xem"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,144);n.nen([(45,57,60,64),(48,55,60,64),(43,55,59,62),(41,53,57,60)],[69,72,74,76,79,81],beat=(0,.7,1.4,2.1,2.8),step=4.0,br=.95)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.giay(fr(1,.38),.16,1.0);n.cop(fr(1,.66)+.1,.3);n.cop(fr(2,.50)+.1,.3);n.cop(fr(4,.12)+.3,.3)
    for p in(.35,fr(0,.58),fr(2,.22),fr(2,.64),fr(3,.56),fr(3,.78),fr(4,.42),fr(4,.80),fr(5,.24),fr(5,.42),fr(5,.80),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd12.wav");xuat(k,frame,D,"am_nd12.wav");print(D)
