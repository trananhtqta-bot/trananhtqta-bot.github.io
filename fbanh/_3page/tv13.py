from lib import *
# Toà nhà hồng có ô cửa sổ: bóng con giáp sau rèm, kéo rèm ra mới biết ai đang ghen
K="/home/claude/v/kho/";k="tv13";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
DO=(112,18,52,255);KEM=(255,248,234,255);VANG=(255,222,104,255);TR=(255,255,255,255);TIM=(84,46,120,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/thin_rong.png",h2="con_giap/ty_ran.png",h1="con_giap/dan_ho.png")
G={c:png(p,440) for c,p in P.items()};NHO={c:png(p,220) for c,p in P.items()}
def bong(o,c=(92,48,150)):b=o.copy();b[...,:3]=c;return b
def the(s,bg,c,z):return chu(s,"BVP-Bold",z,c,w=1040,bg=bg,r=24,px=36,py=8)
# ---- tường gạch hồng
s=2;im=Image.new("RGB",(W*s,H*s),(246,142,150));q=ImageDraw.Draw(im);R=np.random.default_rng(3)
for j,y in enumerate(range(0,H,64)):
    for x in range(-(j%2)*80,W,160):
        c=[(246,142,150),(243,134,144),(249,150,156)][int(R.integers(0,3))];q.rounded_rectangle(((x+4)*s,(y+4)*s,(x+156)*s,(y+60)*s),6*s,fill=c)
q.rectangle((0,1660*s,W*s,H*s),fill=(170,56,88));q.rectangle((0,1660*s,W*s,1684*s),fill=(200,82,108))
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
WW,WH=900,880   # lòng cửa sổ
def phong(c):
    s=2;im=Image.new("RGB",(WW*s,WH*s),(255,226,164));q=ImageDraw.Draw(im)
    tw={"h3":((255,224,160),(250,212,140)),"h2":((196,232,222),(182,222,212)),"h1":((255,240,206),(250,230,186)),"dan":((255,216,206),(252,204,194))}[c]
    for i,x in enumerate(range(0,WW,75)):q.rectangle((x*s,0,(x+75)*s,WH*s),fill=tw[i%2])
    q.rectangle((0,760*s,WW*s,WH*s),fill=(186,112,74));q.rectangle((0,760*s,WW*s,776*s),fill=(214,140,96))
    if c=="h1":   # kệ bếp
        for y in(250,430):q.rectangle((500*s,y*s,870*s,(y+20)*s),fill=(150,84,54))
        q.rounded_rectangle((470*s,560*s,WW*s,790*s),10*s,fill=(214,92,84));q.rectangle((460*s,548*s,WW*s,574*s),fill=(250,244,232))
        for x in(560,740):q.rounded_rectangle((x*s-60*s,610*s,x*s+70*s,770*s),8*s,outline=(180,64,64),width=6*s)
    if c=="h2":   # ghế sô pha
        q.rounded_rectangle((20*s,500*s,560*s,800*s),50*s,fill=(232,120,96));q.rounded_rectangle((0,620*s,580*s,820*s),40*s,fill=(214,98,80))
    if c=="dan":
        for x,y,r in((450,170,1),(300,120,.55),(610,130,.6)):
            pts=[((x+r*7*16*math.sin(a)**3)*s,(y-r*7*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)))*s) for a in np.linspace(0,6.28,60)];q.polygon(pts,fill=(232,72,100))
    return np.asarray(im.resize((WW,WH),Image.LANCZOS))[:,:,::-1].copy()
PG={c:phong(c) for c in("h3","h2","h1","dan")}
def rem(w,h,n=6,sel=0):   # một cánh rèm
    x=np.linspace(0,n*2*math.pi,w);z=(.5+.5*np.sin(x))[None,:,None];a=np.array((120,80,236),float);b=np.array((168,130,255),float);o=np.zeros((h,w,4),np.uint8);o[...,:3]=(a+(b-a)*z);o[...,3]=255;o[-26:,:,:3]=(104,222,255);return o
RM=rem(WW//2,WH)
def bay(o,x,y):pass
def cuaso(f,x,y,w,h):   # khung cửa + bệ hoa
    c=(236,250,255);d=(190,206,236)
    for a,b,e,g in((x-34,y-34,x+w+34,y),(x-34,y,x,y+h),(x+w,y,x+w+34,y+h)):cv2.rectangle(f,(a,b),(e-1,g),c,-1)
    cv2.rectangle(f,(x-70,y+h),(x+w+70,y+h+44),c,-1);cv2.rectangle(f,(x-70,y+h+36),(x+w+70,y+h+50),d,-1);cv2.rectangle(f,(x-6,y-6),(x+w+5,y+h),d,6)
def cs(f,c,mo,t,ve=None):
    x,y=90,580;p=PG[c].copy()
    if ve:ve(p)
    if mo<1:   # rèm và bóng con giáp sau rèm
        o=RM;w=int(WW//2*(1-.84*mo));z=cv2.resize(o,(w,WH),interpolation=cv2.INTER_AREA);
        blit(p,z,0,0);blit(p,z[:,::-1],WW-w,0)
        if c in G and mo<.25:
            g=G[c];b=bong(g,(70,24,110));al=1-mo*4;blit(p,b,WW/2-g.shape[1]/2,WH-g.shape[0]-90,al*.88,1.25);blit(p,HOI,WW/2-HOI.shape[1]/2,WH-g.shape[0]*.5-HOI.shape[0]/2-110,al)
    else:
        w=int(WW//2*.16);z=REM2;blit(p,z,0,0);blit(p,z[:,::-1],WW-w,0)
    f[y:y+WH,x:x+WW]=p;cuaso(f,x,y,WW,WH)
REM2=cv2.resize(RM,(int(WW//2*.16),WH),interpolation=cv2.INTER_AREA)
HOI=chu("?","BVP-Bold",270,VANG)
def noi(s,w,duoi=.3,c=TR,z=52,col=DO):
    n=len(s.split("\n"));lh=int(z*1.2);h=46+n*lh;im=Image.new("RGBA",(w,h+40),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,h),36,fill=c);q.polygon([(w*duoi-40,h-4),(w*duoi+36,h-4),(w*duoi-10,h+38)],fill=c)
    for i,x in enumerate(s.split("\n")):q.text((w/2,h/2+(i-(n-1)/2)*lh-4),x,font=F("BVP-Bold",z),fill=col,anchor="mm")
    return np_rgba(im)
def dongho():
    s=3;r=110;im=Image.new("RGBA",(r*2*s,r*2*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,0,r*2*s-1,r*2*s-1),fill=DO);q.ellipse((14*s,14*s,(r*2-14)*s,(r*2-14)*s),fill=KEM)
    for i in range(12):
        a=i*math.pi/6;q.line(((r+78*math.sin(a))*s,(r-78*math.cos(a))*s,(r+90*math.sin(a))*s,(r-90*math.cos(a))*s),fill=DO,width=7*s)
    return np_rgba(im.resize((r*2,r*2),Image.LANCZOS))
DH=dongho()
def vdh(p,x,y,ph):   # đồng hồ, ph = phút
    blit(p,DH,x-110,y-110);a=ph*math.pi/30;b=(8+ph/60)*math.pi/6
    cv2.line(p,(x,y),(int(x+44*math.sin(b)),int(y-44*math.cos(b))),(52,18,112),12,cv2.LINE_AA);cv2.line(p,(x,y),(int(x+72*math.sin(a)),int(y-72*math.cos(a))),(60,60,226),8,cv2.LINE_AA);cv2.circle(p,(x,y),9,(52,18,112),-1,cv2.LINE_AA)
def dt():
    s=2;w,h=210,360;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),34*s,fill=(50,20,60,255));q.rounded_rectangle((12*s,12*s,(w-12)*s,(h-12)*s),26*s,fill=(96,196,140,255));q.text((w/2*s,110*s),"Đang gọi",font=F("BVP-Bold",33*s),fill=TR,anchor="mm");q.ellipse(((w/2-50)*s,190*s,(w/2+50)*s,290*s),fill=TR);q.arc(((w/2-26)*s,222*s,(w/2+26)*s,274*s),200,340,fill=(96,196,140,255),width=12*s);return np_rgba(im.resize((w,h),Image.LANCZOS))
DT=dt()
def dia(c,w=110):
    im=Image.new("RGBA",(w*3,w*3),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,0,w*3-1,w*3-1),fill=c);q.ellipse((w*.5,w*.5,w*2.5,w*2.5),fill=(255,255,255,255));return np_rgba(im.resize((w,w),Image.LANCZOS))
def bat(c):
    im=Image.new("RGBA",(330,210),(0,0,0,0));q=ImageDraw.Draw(im);q.pieslice((0,-180,329,180),0,180,fill=c);q.rectangle((110,176,220,204),fill=c);q.rectangle((0,0,329,18),fill=(255,255,255,255));return np_rgba(im.resize((110,70),Image.LANCZOS))
DI=[dia((66,140,200,255)),dia((232,84,96,255)),dia((60,160,120,255))];BA=[bat((232,120,60,255)),bat((66,140,200,255)),bat((120,80,170,255))]
XO=chu("LOẢNG XOẢNG!","BVP-Bold",84,VANG,w=900,st=10,sc=(112,18,52))
LO_=png("cam_xuc/nam_lo.png",440);NV=png("cam_xuc/nam_vui.png",500);NU=png("cam_xuc/nu_vui.png",500)
BB={"h3a":noi("Đi đâu thì đi!",470),"h3b":noi("Bao giờ về?",430),"h2a":noi("…",190,z=90),"h2b":noi("Thôi, để anh\nkhai hết…",440,.6),"h1a":noi("Em bình\nthường mà!",370)}
CC={"h3":("HẠNG 3","Tuổi Thìn","1964 · 1976 · 1988 · 2000","10 phút sau đã gọi"),"h2":("HẠNG 2","Tuổi Tỵ","1965 · 1977 · 1989 · 2001","Im lặng là đủ sợ"),"h1":("HẠNG 1","Tuổi Dần","1962 · 1974 · 1986 · 1998","Cười mà bát đĩa kêu to")}
O={c:(the(a,DO,TR,60),chu(b,"BVP-Bold",176,DO,w=1060),the(d,KEM,DO,54),the(e,VANG,DO,66)) for c,(a,b,d,e) in CC.items()}
DOAN=chu("Ai sau rèm?","BVP-Bold",140,DO,w=1060)
t0=the("3 CON GIÁP",DO,TR,76);t1=chu("Ghen rồi mà","BVP-Bold",150,DO,w=1060);t2=the("“Em có ghen đâu!”",VANG,DO,94)
d1=chu("Ghen một chút","BVP-Bold",140,DO,w=1060);d2=the("là còn thương",VANG,DO,90)
kt=[chu("Nhà bạn, ai ghen\nmà không nhận?","BVP-Bold",116,DO,w=1060,lh=1.18),the("Zalo 0348 978 862",VANG,DO,84),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",50,KEM,bg=DO,r=20,px=28,py=4),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",36,KEM,w=1000,bg=DO,r=18,px=22,py=2)]
sub=Sub(seg,KEM,VANG,DO,fn="BVP-Bold",size=54,y=1762,w=930)
LO=.95;MOC={"h3":.60,"h2":.70,"h1":.62}
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
def hien(p,o,x,y,t,t0,rot=0):
    z=t-t0
    if z>0:blit(p,o,x,y,ease(z/.12),.8+.2*back(z/.3) if z<.3 else 1,rot)
def conho(f,x,y,c,t,mo):   # cửa sổ nhỏ 270x320
    w,h=270,320;p=cv2.resize(PG[c],(w,h),interpolation=cv2.INTER_AREA) if c!="h1" else np.full((h,w,3),(196,236,255),np.uint8)
    if mo:g=NHO[c];blit(p,g,w/2-g.shape[1]/2,h-g.shape[0]-14-6*abs(math.sin(t*2.1+x)))
    else:
        z=cv2.resize(RM,(w//2,h),interpolation=cv2.INTER_AREA);blit(p,z,0,0);blit(p,z[:,::-1],w//2,0);g=NHO[c];blit(p,bong(g,(70,24,110)),w/2-g.shape[1]/2+5*math.sin(t*1.8+x),h-g.shape[0]-36,.9);blit(p,HN,w/2-HN.shape[1]/2,h-g.shape[0]*.5-HN.shape[0]/2-40)
    f[y:y+h,x:x+w]=p;cv2.rectangle(f,(x-12,y-12),(x+w+11,y+h+4),(236,250,255),16);cv2.rectangle(f,(x-30,y+h),(x+w+30,y+h+26),(236,250,255),-1)
HN=chu("?","BVP-Bold",140,VANG)
XW=(75,405,735)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();r=q-LO
    if c in CC:
        g=G[c];tm=fr(c,MOC[c]);z=t-tm
        def ve(p):
            Y=WH-g.shape[0]-50
            if c=="h3":
                u=ease((t-fr(c,.42))/.8);vdh(p,690,190,10*u);blit(p,g,100,Y,1,1,1.2*math.sin(t*2))
                if t<fr(c,.44):hien(p,BB["h3a"],130,Y-160,t,fr(c,.22))
                hien(p,DT,600,460,t,tm,4*math.sin(t*36) if t%1<.6 else 0);hien(p,BB["h3b"],130,Y-160,t,tm+.35)
            if c=="h2":
                blit(p,g,120,Y-60,1,1,.8*math.sin(t*1.3));hien(p,LO_,560,WH-LO_.shape[0]-20,t,fr(c,.30));
                if t<tm:hien(p,BB["h2a"],220,Y-250,t,fr(c,.40))
                hien(p,BB["h2b"],375,170,t,tm)
            if c=="h1":
                e=1 if z>0 else 0
                for i in range(3):
                    j=e*7*math.sin(t*42+i*2);blit(p,DI[i],510+i*122+j,140+e*5*math.sin(t*50+i),1,1,e*8*math.sin(t*38+i));blit(p,BA[i],510+i*122-j,360+e*5*math.sin(t*47+i),1,1,e*6*math.sin(t*40+i))
                blit(p,g,70,Y,1,1,(2.4 if e else 1)*math.sin(t*(6 if e else 2)))
                if z<=0:hien(p,BB["h1a"],95,Y-215,t,fr(c,.22))
        cs(f,c,ease(r/.45) if r>0 else 0,t,ve)
        if c=="h1" and z>0:giua(f,XO,600,ease(z/.12),(.8+.2*back(z/.3) if z<.3 else 1)*(1+.02*math.sin(t*30)),540,-3)
        giua(f,O[c][0],70,ease(q/.25))
        if r<0:giua(f,DOAN,215,ease(q/.3))
        else:giua(f,O[c][1],165,ease(r/.15),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],432,ease((r-.2)/.3))
        z=t-fr(c,.80)
        if z>0:giua(f,O[c][3],1525,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        giua(f,t0,110);giua(f,t1,230);z=t-fr(c,.42);giua(f,t2,460,ease(z/.15),(.75+.25*back(z/.35) if z<.35 else 1)) if z>0 else None
        for i,h in enumerate(("h3","h1","h2")):conho(f,XW[i],(760,1130,760)[i],h,t,0)
    elif c=="dan":
        def ve(p):
            blit(p,NV,120,WH-NV.shape[0]-20+5*math.sin(t*2));blit(p,NU,450,WH-NU.shape[0]-20+5*math.sin(t*2+1))
        giua(f,d1,110);giua(f,d2,320,ease((t-fr(c,.18))/.3));cs(f,"dan",ease((q-.1)/.45),t,ve)
    else:
        giua(f,kt[0],90,ease(q/.3))
        for i,h in enumerate(("h3","h1","h2")):conho(f,XW[i],(480,850,480)[i],h,t,1)
        for i,(o,y) in enumerate(zip(kt[1:],(1290,1450,1545))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.35
        if q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    if not(c in CC and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,3.5,T["h3"][0]+.7,fr("h3",.35),T["h3"][1]-.5,fr("h2",.08),fr("h2",.5),T["h2"][1]-.5,T["h1"][0]+.8,fr("h1",.4),T["h1"][1]-.4,T["dan"][1]-.5,D-4,D-.5]);print(D);sys.exit()
    n=Nhac(D,513);n.nen([(48,55,64,67),(45,57,60,64),(50,57,62,65),(43,55,59,65)],[72,76,79,81,84,86],beat=(0,.6,1.2,1.8,2.7),step=3.8,br=1.1)
    for c in N[1:]:n.giay(T[c][0],.06)
    for c in CC:n.giay(T[c][0]+LO,.14,.5);n.ting(T[c][0]+LO+.2,84,.07);n.ting(fr(c,.80),81,.05)
    for i in range(3):
        for j in range(5):n.ting(fr("h3",MOC["h3"])+i*.9+j*.09,86+3*(j%2),.05)
    for i in range(14):n.ting(fr("h1",MOC["h1"])+i*.11+n.R.uniform(0,.05),(95,98,101,103)[int(n.R.integers(0,4))],.055)
    n.tron(v,"am_tv13.wav");xuat(k,frame,D,"am_tv13.wav",crf=22);print(D)
