from lib import *
K="/home/claude/v/kho/";k="tv5";v,seg,D=giong(k,g1=.9,g2=.45,extra={},tail=4.8);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
VANG=(255,220,140,255);KEM=(250,242,255,255);TIM=(74,40,120,255);SON=(150,40,60,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
G={"h3":png("con_giap/ty_ran.png",520),"h2":png("con_giap/mui_de.png",560),"h1":png("con_giap/tuat_cho.png",560)};BA=png("gia_dinh/ba.png",600);BA2=png("gia_dinh/ba.png",690)
def bong(o):b=o.copy();b[...,:3]=(120,58,72);return b
BO={c:bong(G[c]) for c in G}
def sang(o):  # viền hào quang cho bà
    p=60;h,w=o.shape[:2];z=np.zeros((h+2*p,w+2*p,4),np.uint8);z[p:p+h,p:p+w]=o;a=cv2.GaussianBlur(z[...,3],(0,0),22);r=np.zeros_like(z);r[...,:3]=(170,235,255);r[...,3]=np.clip(a*1.5,0,235).astype(np.uint8);blit3=z[...,3:4]/255.;r[...,:3]=(r[...,:3]*(1-blit3)+z[...,:3]*blit3).astype(np.uint8);r[...,3]=np.maximum(r[...,3],z[...,3]);return r
BA,BA2=sang(BA),sang(BA2)
NEN=cv2.resize(cv2.imread(K+"canh_nen/ban_thay_tu_vi.jpg"),(int(W*1.12),int(H*1.12)),interpolation=cv2.INTER_CUBIC)
def may(w,h,seed):  # đám mây giấc mơ
    im=Image.new("L",(w,h),0);q=ImageDraw.Draw(im);R=np.random.default_rng(seed);cx,cy=w/2,h/2
    for i in range(16):
        a=i/16*2*math.pi;x=cx+math.cos(a)*w*.33;y=cy+math.sin(a)*h*.29;r=R.uniform(.13,.17)*w;q.ellipse((x-r,y-r,x+r,y+r),fill=255)
    q.ellipse((w*.14,h*.18,w*.86,h*.82),fill=255);a=np.asarray(im);d=cv2.GaussianBlur(a,(0,0),9)
    yy=np.linspace(0,1,h)[:,None];o=np.zeros((h,w,4),np.uint8);o[...,0]=255-14*yy;o[...,1]=(248-40*yy);o[...,2]=(250-26*yy);o[...,3]=(d*.95).astype(np.uint8);return o
MAY=may(1020,900,3);g_=np.zeros((1200,1300,4),np.uint8);g_[...,:3]=(255,170,190);yy,xx=np.mgrid[0:1200,0:1300];g_[...,3]=np.clip(150*(1-np.hypot((xx-650)/650,(yy-600)/600)),0,255);HQ=g_
R=np.random.default_rng(5);SAO=[(R.uniform(230,W),R.uniform(0,900),R.uniform(1.5,4),R.uniform(0,6)) for _ in range(46)]
def nen(t,z=0):
    x=int(60+26*math.sin(t*.25));y=int(110-30*ease(t/D));f=NEN[y:y+H,x:x+W].copy()
    for a,b,r,p in SAO:
        q=.5+.5*math.sin(t*1.8+p);cv2.circle(f,(int(a),int(b)),int(r+.5),(int(150+80*q),int(150+90*q),int(160+90*q)),-1,cv2.LINE_AA)
    khoi(f,873-(x-60),1150,t,300,560,(235,225,235),.55);return f
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
C={"h3":("HẠNG 3","TUỔI TỴ","1965 · 1977 · 1989 · 2001","Mơ xong là có tin"),"h2":("HẠNG 2","TUỔI MÙI","1967 · 1979 · 1991 · 2003","Trong mơ hay gặp lại"),"h1":("HẠNG 1","TUỔI TUẤT","1970 · 1982 · 1994 · 2006","Có việc là ông bà về nhắc")}
O={c:(chu(a,"BVP-Bold",58,KEM,bg=SON,r=30,px=38,py=10),chu(b,"Lora",150,VANG,w=1060),chu(d,"BVP-Bold",48,KEM),chu(e,"BVP-Bold",54,TIM,bg=VANG,r=22,px=36,py=14)) for c,(a,b,d,e) in C.items()}
t1=chu("3 CON GIÁP","Lora",136,VANG,w=1060);t2=chu("hay được ông bà báo mộng","Lora",74,KEM,w=1060);HOI=chu("?","Lora",300,KEM)
d1=chu("Mơ thấy ông bà,\nthắp một nén hương","Lora",92,VANG,w=1040,lh=1.3)
kt=[chu("Bạn từng mơ thấy\nông bà chưa?","Lora",96,VANG,w=1060,lh=1.25),chu("Zalo 0348 978 862","BVP-Bold",74,TIM,bg=VANG,r=24),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM,bg=(44,20,76,255),r=16,px=26,py=8),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000,bg=(44,20,76,255),r=16,px=24,py=8)]
sub=Sub(seg,KEM,(255,214,110,255),(44,20,76,255),fn="BVP-Bold",size=54,y=1755,w=930)
LO=.95
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=nen(t);my=430+12*math.sin(t*1.1)
    if c in C:
        s=seg[N.index(c)];r=q-LO;blit(f,HQ,W/2-650,my-150,.8);giua(f,MAY,my,1,1+.012*math.sin(t*1.7))
        for i,(x,y,z) in enumerate(((820,1330,34),(850,1390,20))):cv2.circle(f,(x,int(y+6*math.sin(t*1.5+i))),z,(246,226,240),-1,cv2.LINE_AA)
        g=G[c];w=ease((t-(s['a']+(s['b']-s['a'])*.40))/.8);x=W/2-205*w;y=my+440-g.shape[0]/2+8*math.sin(t*1.5)
        if w>0:giua(f,BA,my+440-BA.shape[0]/2+14*math.sin(t*1.2+1),w,1,W/2+215)
        if r<0:giua(f,BO[c],y);giua(f,HOI,y+g.shape[0]*.5-HOI.shape[0]/2)
        else:giua(f,g,y,1,(.8+.2*back(r/.45) if r<.45 else 1)*(1-.12*w),x)
        giua(f,O[c][0],92,ease(q/.25))
        if r>0:giua(f,O[c][1],178,ease(r/.25));giua(f,O[c][2],360,ease((r-.25)/.3))
        z=t-(s['a']+(s['b']-s['a'])*.62)
        if z>0:giua(f,O[c][3],1420,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        giua(f,t1,120);giua(f,t2,310);blit(f,HQ,W/2-650,my-110,.8);giua(f,MAY,my+20,1);giua(f,BA2,my+470-BA2.shape[0]/2+12*math.sin(t*1.3),.35+.65*ease((t+.4)/1.4))
        for i,(x,y,z) in enumerate(((820,1360,34),(850,1420,20))):cv2.circle(f,(x,int(y+6*math.sin(t*1.5+i))),z,(246,226,240),-1,cv2.LINE_AA)
    elif c=="dan":giua(f,d1,150,ease((q-.1)/.5));LH=1+.03*math.sin(t*2);giua(f,LU,620,ease(q/.5),LH)
    else:
        giua(f,kt[0],120,ease(q/.4));giua(f,MAY,my+10,1,.9)
        for i,h in enumerate(C):o=G[h];giua(f,o,my+460-o.shape[0]/2+10*math.sin(t*2+i),1,.56,(280,540,800)[i])
        for i,(o,y) in enumerate(zip(kt[1:],(1340,1495,1590))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
LU=png("do_vat/lu_huong.png",720)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.45
        if q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.7,T["h3"][0]+1.6,T["h3"][1]-.5,T["h2"][0]+2.5,T["h2"][1]-.5,T["h1"][0]+.7,T["h1"][1]-.4,T["dan"][1]-.7,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,92);n.nen([(38,45,50,57),(43,50,53,60),(41,48,53,57),(36,43,48,55)],[62,65,67,69,72,74,77],beat=(0,2.2,4.1),step=7,br=.5)
    n.ting(.1,57,.12)
    for c in C:n.ting(T[c][0]+.05,57,.09);n.ting(T[c][0]+LO,74,.07);n.ting(T[c][0]+LO+.2,81,.05)
    n.ting(T["dan"][0]+.2,57,.10);n.ting(T["ket"][0]+.2,69);n.tron(v,"am_tv5.wav");xuat(k,frame,D,"am_tv5.wav",crf=22);print(D)
