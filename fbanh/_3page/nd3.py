from lib import *
k="nd3";v,seg,D=giong(k,g1=.7,g2=.4,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAVY=(20,38,66,255);TR=(255,255,255,255);VANG=(255,214,84,255);DO=(214,52,38,255);XANH=(16,128,84,255)
# ---- bản đồ nhìn từ trên xuống, 1080x1500, vẽ gấp đôi rồi thu nhỏ
MH=1500;s2=2;im=Image.new("RGB",(W*s2,MH*s2),(150,178,128));q=ImageDraw.Draw(im);R=np.random.default_rng(12)
def rec(x0,y0,x1,y1,c,**k_):q.rectangle([a*s2 for a in(x0,y0,x1,y1)],fill=c,**k_)
for _ in range(2600):x,y=R.uniform(0,W*2),R.uniform(0,MH*2);r=R.uniform(2,7);q.ellipse((x-r,y-r,x+r,y+r),fill=tuple(int(c+R.uniform(-10,10)) for c in(144,172,122)))
rec(0,70,W,270,(92,97,106));rec(0,58,W,74,(196,192,180));rec(0,266,W,284,(196,192,180))
for x in range(20,W,120):rec(x,166,x+66,174,(240,236,220))
NG=(188,184,174);PATH=[(540,270),(540,760),(300,760),(300,1240)]   # tim ngõ
rec(478,270,602,820,NG);rec(262,722,602,798,NG);rec(262,722,338,1290,NG)   # đầu ngõ rộng 124, trong chỉ 76
def nha(x0,y0,x1,y1,c,vien=None):
    q.rectangle([a*s2 for a in(x0+14,y0+16,x1+14,y1+16)],fill=(104,124,88));rec(x0,y0,x1,y1,c);d=tuple(int(a*.78) for a in c);w,h=x1-x0,y1-y0;m=min(w,h)*.42
    if w>=h:q.polygon([(x0*s2,y0*s2),(x1*s2,y0*s2),((x1-m)*s2,(y0+h/2)*s2),((x0+m)*s2,(y0+h/2)*s2)],fill=tuple(min(255,int(a*1.12)) for a in c));q.polygon([(x1*s2,y0*s2),(x1*s2,y1*s2),((x1-m)*s2,(y0+h/2)*s2)],fill=d)
    else:q.polygon([(x0*s2,y0*s2),(x0*s2,y1*s2),((x0+w/2)*s2,(y1-m)*s2),((x0+w/2)*s2,(y0+m)*s2)],fill=tuple(min(255,int(a*1.12)) for a in c));q.polygon([(x0*s2,y1*s2),(x1*s2,y1*s2),((x0+w/2)*s2,(y1-m)*s2)],fill=d)
    if vien:q.rectangle([a*s2 for a in(x0-6,y0-6,x1+6,y1+6)],outline=vien,width=12)
g1,g2,g3=(176,120,96),(150,138,130),(164,146,120);NB=(224,86,52)
for a in((40,310,230,500,g2),(250,310,455,500,g3),(40,525,230,700,g1),(250,525,455,700,g2),(840,310,1040,470,g1),(840,495,1040,690,g2),(625,540,820,700,g3),(625,830,830,1010,g1),(850,730,1040,1010,g3),(365,830,600,1010,g2),(365,1040,600,1220,g3),(625,1040,830,1240,g2),(850,1040,1040,1240,g1),(30,830,240,1000,g1),(30,1025,240,1180,g2),(365,1250,600,1420,g1),(625,1270,830,1420,g3),(850,1270,1040,1420,g2)):nha(*a)
NGOAI=(625,310,815,510);TRONG=(205,1268,395,1468);nha(*NGOAI,NB,(255,214,84));nha(*TRONG,NB,(255,214,84))
for x,y in((20,745),(150,760),(700,765),(790,770),(60,1240),(110,1330),(70,1430),(480,1460),(740,1460),(960,1455),(990,715)):
    for r,c in((44,(66,110,62)),(34,(84,134,74)),(20,(112,162,92))):q.ellipse(((x-r)*s2,(y-r)*s2,(x+r)*s2,(y+r)*s2),fill=c)
MAP=np.asarray(im.resize((W,MH),Image.LANCZOS))[...,::-1].copy()
L=[0];
for a,b in zip(PATH,PATH[1:]):L.append(L[-1]+math.dist(a,b))
def tren(d):
    d=min(max(d,0),L[-1])
    for i in range(len(PATH)-1):
        if d<=L[i+1]:u=(d-L[i])/(L[i+1]-L[i]);return PATH[i][0]+(PATH[i+1][0]-PATH[i][0])*u,PATH[i][1]+(PATH[i+1][1]-PATH[i][1])*u
def tulanh():
    im=Image.new("RGBA",(400,440),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((20,10,380,430),50,fill=(40,60,80,90));q.rounded_rectangle((8,0,370,416),50,fill=(236,242,246,255),outline=(90,110,130,255),width=12);q.line((8,150,370,150),fill=(90,110,130,255),width=10);q.rounded_rectangle((300,50,326,120),12,fill=(90,110,130,255));q.rounded_rectangle((300,190,326,310),12,fill=(90,110,130,255));return np_rgba(im.resize((100,110),Image.LANCZOS))
def xecc():
    im=Image.new("RGBA",(1000,480),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((24,40,984,470),70,fill=(30,40,50,110));q.rounded_rectangle((8,10,960,440),70,fill=(250,250,250,255),outline=(120,130,140,255),width=10);q.rounded_rectangle((740,50,880,400),40,fill=(70,110,140,255));q.rectangle((30,205,730,245),fill=(214,52,38,255));q.rectangle((300,120,360,330),fill=(214,52,38,255));q.rectangle((225,195,435,255),fill=(214,52,38,255));q.rounded_rectangle((610,150,670,300),20,fill=(40,120,230,255));return np_rgba(im.resize((250,120),Image.LANCZOS))
TL,XE=tulanh(),xecc()
def the(s,bg=(255,255,255,250),c=NAVY,z=52):return chu(s,"BVP-Bold",z,c,w=1000,bg=bg,r=20,px=32,py=16)
nN=the("CĂN NGOÀI",VANG,z=40);nT=the("CĂN TRONG",VANG,z=40);re=the("Rẻ hơn hẳn. Vì sao?",DO,TR,56)
T1,T2,T3=(the(s,NAVY,TR,56) for s in("THỬ 1: chở tủ lạnh vào","THỬ 2: gọi xe cấp cứu","THỬ 3: mưa to"))
KET=the("KẸT!",DO,TR,96);DUNG=the("Xe chỉ tới đây",DO,TR,50);NGAP=the("Nước dồn về cuối ngõ",(30,96,170,255),TR,54);HEP=the("ĐO CHỖ NÀY",DO,TR,54);KO=the("Đừng đo ở đây",z=44)
h1=the("1. Mưa có ngập không?",z=62);h2=the("2. Ngõ chung hay\nđi nhờ đất nhà ai?",z=62);OK1=the("Yên tĩnh",XANH,TR,64);OK2=the("Giá mềm",XANH,TR,64);OK3=the("Đáng mua",VANG,NAVY,72)
k1=the("0974 074 069",NAVY,(255,190,90,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",(214,92,30,255),TR,60)
sub=Sub(seg,TR,(255,204,84,255),None,fn="BVP-Bold",size=60,y=1690,w=950)
def pop(f,o,cx,cy,t,t0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1)
def cong(m,x,y):  # điểm trên bản đồ -> khung
    b,x0,y0=m;return (x-x0)*b,(y-y0)*b
# góc máy theo cảnh: (zoom, tâm x, tâm y)
CAM={"mo":(1,.5,.5),"tu":(1.35,.45,.50),"xe":(1.45,.55,.22),"mua":(1.35,.35,.78),"do":(1.5,.42,.52),"hoi":(1.12,.45,.6),"tot":(1.0,.5,.5),"ket":(1.0,.5,.5)}
def gm(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];p=CAM[c];u=ease((t-T[c][0])/.9)
    if i:o=CAM[N[i-1]];p=tuple(a+(b-a)*u for a,b in zip(o,p))
    return p
mua=Mua(120,3)
NEN=np.zeros((H,W,3),np.uint8);NEN[:]=(66,38,20)
yy,xx=np.mgrid[0:MH,0:W]
NGM=np.zeros((MH,W),np.uint8);cv2.rectangle(NGM,(262,722),(338,1330),255,-1);cv2.rectangle(NGM,(262,722),(602,798),255,-1);cv2.rectangle(NGM,(185,1250),(415,1490),255,-1);DX=np.where(NGM>0,np.abs(yy-1400)+np.where((yy<800),np.abs(xx-300),0),9999).astype("float32")
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];a,b=T[c];q=t-a;m=MAP.copy()
    if c=="tu":
        t0=A[1]+(B[1]-A[1])*.55;d=(L[2]-160)*ease(q/(t0-a));x,y=tren(d+30);sh=8*math.sin(t*60)*max(0,1-(t-t0)/.7) if t>t0 else 0
        blit(m,TL,x-50+sh,y-55)
    if c=="xe":
        t0=A[2]+(B[2]-A[2])*.32;u=ease(q/(t0-a));x=-260+(690)*u;blit(m,XE,x,112)
        if int(t*6)%2:cv2.circle(m,(int(x+160),170),16,(255,150,60),-1,cv2.LINE_AA)
        w=ease((t-t0-.2)/(B[2]-t0));P=[tren(e) for e in np.arange(0,L[-1]*w,34)][::1]
        for e,(x,y) in enumerate(P):cv2.circle(m,(int(x),int(y)),9,(40,60,230),-1,cv2.LINE_AA)
    if c in("mua","hoi") :
        u=ease((q-.6)/(b-a-1)) if c=="mua" else 1-ease(q/1.2)
        if u>0:
            e=np.clip((u*560-DX+18*np.sin(xx*.05+t*3))/60,0,.82)[...,None].astype("float32");n=np.clip(12*np.sin(yy*.12+xx*.05+t*5),0,12)[...,None];m=(m*(1-e)+(np.array([196,134,66.])+n)*e).astype(np.uint8)
    if c=="do":
        u=ease((q-1.6)/.6);y0=722;cv2.line(m,(420,y0),(420,int(y0+76*u)),(40,60,230),10,cv2.LINE_AA)
        if u>.9:
            for e,s_ in((y0,1),(y0+76,-1)):cv2.line(m,(398,e),(442,e),(40,60,230),10,cv2.LINE_AA)
        if q>.6:cv2.line(m,(478,420),(602,420),(200,200,200),8,cv2.LINE_AA)
    if c=="tot":
        cv2.rectangle(m,(TRONG[0]-14,TRONG[1]-14),(TRONG[2]+14,TRONG[3]+14),(90,230,120),int(8+5*math.sin(t*6)),cv2.LINE_AA)
    z,cx,cy=gm(t);bh=W*1.0;vw,vh=W/z,MH/z;x0=min(max(cx*W-vw/2,0),W-vw);y0=min(max(cy*MH-vh/2,0),MH-vh);g=cv2.warpAffine(m,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,MH),flags=cv2.INTER_LINEAR);M=(z,x0,y0)
    f=NEN.copy();f[:MH]=g
    if c=="mua":f[:MH]=cv2.convertScaleAbs(f[:MH],alpha=.78);full=f.copy();mua.ve(full,t,.7);f[:MH]=full[:MH]
    # khung flycam
    for (x,y,dx,dy) in((36,36,1,1),(1044,36,-1,1),(36,MH-36,1,-1),(1044,MH-36,-1,-1)):
        for cc,w in(((20,20,20),9),((255,255,255),5)):cv2.line(f,(x,y),(x+dx*60,y),cc,w,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*60),cc,w,cv2.LINE_AA)
    P=lambda x,y:cong(M,x,y)
    if c in("mo","tot","hoi"):
        for o,(x,y) in((nN,(720,545)),(nT,(300,1240))):X,Y=P(x,y);blit(f,o,X-o.shape[1]/2,Y-o.shape[0]/2)
    if c=="mo":pop(f,re,540,900,t,A[0]+(B[0]-A[0])*.6 if t>.01 else -1)
    if c=="tu":pop(f,T1,540,130,t,a+.1);X,Y=P(540,700);pop(f,KET,X,Y+190,t,A[1]+(B[1]-A[1])*.72)
    if c=="xe":pop(f,T2,540,MH-130,t,a+.1);X,Y=P(560,60);pop(f,DUNG,X,max(80,Y+20),t,A[2]+(B[2]-A[2])*.4)
    if c=="mua":pop(f,T3,540,130,t,a+.1);X,Y=P(560,1130);pop(f,NGAP,600,Y,t,A[3]+(B[3]-A[3])*.55)
    if c=="do":X,Y=P(540,420);pop(f,KO,X,Y,t,A[4]+(B[4]-A[4])*.82);X,Y=P(420,860);pop(f,HEP,X,Y+20,t,A[4]+(B[4]-A[4])*.55)
    if c=="hoi":pop(f,h1,540,560,t,A[5]+(B[5]-A[5])*.22);pop(f,h2,540,770,t,A[5]+(B[5]-A[5])*.45)
    if c=="tot":pop(f,OK1,540,700,t,A[6]+(B[6]-A[6])*.5);pop(f,OK2,540,830,t,A[6]+(B[6]-A[6])*.68);pop(f,OK3,540,975,t,A[6]+(B[6]-A[6])*.82)
    if c=="ket":f[:MH]=cv2.convertScaleAbs(f[:MH],alpha=.6);pop(f,k2,540,560,t,a+.2);pop(f,k1,540,730,t,a+.5);pop(f,k3,540,900,t,a+.8)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.5,T["tu"][0]+1.4,T["tu"][1]-.3,T["xe"][0]+1.2,T["xe"][1]-.4,T["mua"][1]-.4,T["do"][0]+1.3,T["do"][1]-.4,T["hoi"][0]+2,T["hoi"][1]-.4,T["tot"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,33);n.nen([(50,57,62,66),(47,54,59,62),(55,59,62,67),(45,57,61,64)],[74,78,81,83,86,90],beat=(0,.9,1.9,3.3),step=4.8,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.cop(A[1]+(B[1]-A[1])*.55,.22);n.cop(A[1]+(B[1]-A[1])*.72,.18);n.moi(T["mua"][0],T["mua"][1],900,6500,.03)
    for p in(A[0]+(B[0]-A[0])*.6,A[2]+(B[2]-A[2])*.4,A[3]+(B[3]-A[3])*.55,A[4]+(B[4]-A[4])*.55,A[5]+(B[5]-A[5])*.22,A[5]+(B[5]-A[5])*.45,A[6]+(B[6]-A[6])*.5,A[6]+(B[6]-A[6])*.68,A[6]+(B[6]-A[6])*.82,T["ket"][0]+.5):n.ting(p,79,.06)
    n.tron(v,"am_nd3.wav");xuat(k,frame,D,"am_nd3.wav");print(D)
