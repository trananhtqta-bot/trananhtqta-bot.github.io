from lib import *
# Hiên nhà đêm trăng tím, chuông gió tự rung trước khi có chuyện
K="/home/claude/v/kho/";k="tv11";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
DEM=(44,24,84,255);KEM=(255,246,226,255);VANG=(255,212,96,255);TIM=(196,160,255,255);HONG=(255,142,170,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/than_khi.png",h2="con_giap/dau_ga.png",h1="con_giap/ty_chuot.png")
G={c:png(p,520) for c,p in P.items()};NHO={c:png(p,290) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(52,14,26);return b
def vien(o,c=(255,176,206),z=5):   # viền sáng quanh bóng cho nổi trên nền đêm
    p=16;o=cv2.copyMakeBorder(o,p,p,p,p,cv2.BORDER_CONSTANT);m=cv2.dilate(o[...,3],np.ones((z*2+1,)*2,np.uint8));r=np.zeros_like(o);r[...,:3]=c;r[...,3]=m;a=o[...,3:]/255.;r[...,:3]=(r[...,:3]*(1-a)+o[...,:3]*a).astype(np.uint8);return r
BO={c:vien(bong(G[c])) for c in G};BN={c:vien(bong(NHO[c])) for c in G}
XA,SAN=470,1250   # xà hiên, mép sàn
s=2;im=Image.new("RGB",(W*s,H*s));q=ImageDraw.Draw(im);A0,A1=np.array([40,20,86]),np.array([150,86,168])
for y in range(H*s):q.line((0,y,W*s,y),fill=tuple(int(x) for x in A0+(A1-A0)*min(1,y/(1250*s))))
R=np.random.default_rng(8)
for _ in range(120):x,y,r=R.uniform(0,W),R.uniform(XA,1050),R.uniform(1,3.2);q.ellipse(((x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s),fill=(255,240,220))
for r,c in((215,(122,78,152)),(180,(160,112,176)),(146,(255,236,186))):q.ellipse(((560-r)*s,(690-r)*s,(560+r)*s,(690+r)*s),fill=c)
for x,y,r in((510,650,24),(610,720,34),(570,620,14),(540,770,18)):q.ellipse(((x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s),fill=(246,218,160))
for i,(c,b) in enumerate((((104,58,136),1010),((76,40,112),1100))):
    P_=[(0,1300*s)]+[(x*s,(b+38*math.sin(x*.006+i*2)+22*math.sin(x*.017+i))*s) for x in range(0,W+20,20)]+[(W*s,1300*s)];q.polygon(P_,fill=c)
q.rectangle((0,0,W*s,XA*s),fill=(52,26,82));q.rectangle((0,XA*s,W*s,(XA+34)*s),fill=(130,72,66));q.rectangle((0,(XA+34)*s,W*s,(XA+42)*s),fill=(84,42,56))
for x in(0,W-52):q.rectangle((x*s,XA*s,(x+52)*s,SAN*s),fill=(130,72,66));q.rectangle(((x+38)*s,(XA+34)*s,(x+52)*s,SAN*s),fill=(100,52,58))
q.rectangle((52*s,1130*s,(W-52)*s,1150*s),fill=(118,64,64))
for x in range(110,W-60,86):q.rectangle((x*s,1150*s,(x+16)*s,SAN*s),fill=(104,54,60))
q.rectangle((0,SAN*s,W*s,H*s),fill=(142,80,70));q.rectangle((0,SAN*s,W*s,(SAN+14)*s),fill=(176,104,82))
for y in range(SAN+90,H,100):q.line((0,y*s,W*s,y*s),fill=(118,62,60),width=4*s)
for i,y in enumerate(range(SAN+14,H,100)):
    for x in range((i%2)*220+130,W,440):q.line((x*s,y*s,x*s,(y+80)*s),fill=(118,62,60),width=4*s)
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
DD=[(R.uniform(80,W-80),R.uniform(560,1200),R.uniform(0,6),R.uniform(.5,1.3)) for _ in range(18)]
DOM=np.zeros((60,60,4),np.uint8);yy,xx=np.mgrid[0:60,0:60];DOM[...,:3]=(150,236,255);DOM[...,3]=(np.clip(1-np.hypot(xx-30,yy-30)/30,0,1)**2*255).astype(np.uint8)
def nen(t):
    f=NEN.copy()
    for x,y,p,z in DD:blit(f,DOM,x+40*math.sin(t*.5*z+p)-30,y+30*math.cos(t*.7*z+p)-30,.35+.5*abs(math.sin(t*1.4*z+p)))
    return f
def tron_(z,c,e=None):
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,0,z*s-1,z*s-1),fill=e or c);q.ellipse((z*s*.06,z*s*.06,z*s*.94,z*s*.94),fill=c);return np_rgba(im.resize((z,z),Image.LANCZOS))
def chuong(f,x,t,g,k_=1.0):   # chuông gió treo ở xà; g = độ rung
    y=XA+34;a=(.025+.10*g)*math.sin(t*(2+5*g));L=150*k_;cx=x+L*math.sin(a);cy=y+L*math.cos(a)
    c=lambda *p:tuple(int(v_) for v_ in p);cv2.line(f,c(x,y),c(cx,cy),(226,240,255),4,cv2.LINE_AA);cv2.ellipse(f,c(cx,cy),c(74*k_,20*k_),math.degrees(-a),0,360,(70,120,214),-1,cv2.LINE_AA);cv2.ellipse(f,c(cx,cy-5),c(74*k_,18*k_),math.degrees(-a),0,360,(120,176,246),-1,cv2.LINE_AA)
    for i,(d,l) in enumerate(((-58,190),(-29,240),(0,285),(29,240),(58,190))):
        b=a*1.6+(.02+.12*g)*math.sin(t*(3+6*g)+i*1.3);x0,y0=cx+d*k_,cy+8;x1,y1=x0+40*k_*math.sin(b),y0+40*k_;x2,y2=x1+(l-40)*k_*math.sin(b),y1+(l-40)*k_*math.cos(b)
        cv2.line(f,c(x0,y0),c(x1,y1),(226,240,255),3,cv2.LINE_AA)
        if i==2:
            cv2.line(f,c(x1,y1),c(x2,y2),(226,240,255),3,cv2.LINE_AA);cv2.circle(f,c(x2,y2),int(26*k_),(170,142,255),-1,cv2.LINE_AA);cv2.circle(f,c(x2-8,y2-8),int(8*k_),(235,220,255),-1,cv2.LINE_AA)
        else:cv2.line(f,c(x1,y1),c(x2,y2),(196,196,214),int(17*k_),cv2.LINE_AA);cv2.line(f,c(x1-3,y1),c(x2-3,y2),(246,246,252),int(5*k_),cv2.LINE_AA)
    if g>.15:
        for i in range(3):
            p=(t*1.1+i/3)%1;o=f.copy();cv2.circle(o,c(cx,cy+130*k_),int((110+190*p)*k_),(120,216,255),6,cv2.LINE_AA);w=g*(1-p)*.8;f[:]=cv2.addWeighted(o,w,f,1-w,0)
def dt(goi=1):   # điện thoại đang có người gọi
    s=2;w,h=300,520;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    rr(0,0,w-1,h-1,44,(24,20,40,255));rr(14,14,w-15,h-15,34,(78,56,150,255));q.ellipse((90*s,92*s,210*s,212*s),fill=(255,212,150,255));q.ellipse((128*s,112*s,172*s,156*s),fill=(120,72,60,255));q.pieslice((104*s,160*s,196*s,250*s),180,360,fill=(120,72,60,255))
    q.rectangle((90*s,205*s,210*s,260*s),fill=(78,56,150,255));q.text((150*s,256*s),"Người ấy",font=F("BVP-Bold",48*s),fill=KEM,anchor="mm");q.text((150*s,312*s),"đang gọi…",font=F("BVP-Medium",38*s),fill=(222,208,255,255),anchor="mm")
    for x,c in((90,(232,72,84,255)),(210,(60,190,110,255))):q.ellipse(((x-38)*s,(420-38)*s,(x+38)*s,(420+38)*s),fill=c);q.arc(((x-18)*s,(420-8)*s,(x+18)*s,(420+28)*s),200,340,fill=(255,255,255,255),width=9*s)
    return np_rgba(im.resize((w,h),Image.LANCZOS))
DT=dt()
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
def noi(s,w=540,c=(255,250,238,255)):
    n=len(s.split("\n"));h=56+n*62;im=Image.new("RGBA",(w,h+44),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,h),40,fill=c);q.polygon([(w*.42,h-4),(w*.56,h-4),(w*.46,h+42)],fill=c)
    for i,x in enumerate(s.split("\n")):q.text((w/2,h/2+(i-(n-1)/2)*62-4),x,font=F("BVP-Bold",50),fill=DEM,anchor="mm")
    return np_rgba(im)
def the(s,bg,c,z):return chu(s,"BVP-Bold",z,c,w=1040,bg=bg,r=34,px=38,py=8)
CC={"h3":("HẠNG 3","Tuổi Thân","1968 · 1980 · 1992 · 2004","Vừa nhắc là gọi"),"h2":("HẠNG 2","Tuổi Dậu","1969 · 1981 · 1993 · 2005","Người nhà buồn là biết"),"h1":("HẠNG 1","Tuổi Tý","1960 · 1972 · 1984 · 1996","Nhìn người ít khi sai")}
O={c:(the(a,VANG,DEM,54),chu(b,"BVP-Bold",150,KEM,w=1060),the(d,TIM,DEM,50),the(e,HONG,DEM,60)) for c,(a,b,d,e) in CC.items()}
BB={"h3":(noi("Lâu rồi không\ngặp nó nhỉ?"),noi("Ơ, nó gọi kìa!")),"h2":(noi("Sao tự dưng\nbồn chồn thế?"),noi("Để gọi về nhà")),"h1":(noi("Người này…\nthấy không yên"),noi("Biết ngay mà!"))}
MOC2={"h3":.56,"h2":.74,"h1":.62}
t0=the("3 CON GIÁP",VANG,DEM,70);t1=chu("Linh cảm nhạy","BVP-Bold",128,KEM,w=1070);t2=chu("nghĩ tới là có chuyện","BVP-Bold",88,VANG,w=1070)
HOI=chu("?","BVP-Bold",260,VANG);HN=chu("?","BVP-Bold",150,VANG)
d1=chu("Để cẩn thận hơn","BVP-Bold",112,KEM,w=1070);d2=chu("chứ không phải để lo sợ","BVP-Bold",78,VANG,w=1070)
kt=[chu("Bạn linh cảm đúng\nlần nào chưa?","BVP-Bold",108,KEM,w=1070,lh=1.22),the("Zalo 0348 978 862",VANG,DEM,80),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM,bg=DEM,r=24,px=26,py=2),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000,bg=DEM,r=18,px=20,py=2)]
sub=Sub(seg,KEM,VANG,DEM,fn="BVP-Bold",size=54,y=1745,w=930)
NL=png("cam_xuc/nu_buon.png",400);NG=bong(png("gia_dinh/bo.png",520));NG=vien(NG,(200,150,190),4)
LO=.95;ZX=310;DZ=SAN+130
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def rung(c,t):   # chuông bắt đầu rung ngay trước lúc chuyện xảy ra
    x=t-(fr(c,MOC2[c])-1.1) if c in CC else t-fr("mo",.45) if c=="mo" else -1
    return 0 if x<0 else min(1,x/.3)*max(.12,1-max(0,x-1.8)/1.6)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=nen(t);r=q-LO
    if c in CC:
        g=G[c];y=DZ-g.shape[0];t2_=fr(c,MOC2[c]);t1_=fr(c,.24);z2=t-t2_
        chuong(f,860,t,rung(c,t),.86 if c!="h3" else .86)
        if c=="h3" and z2>0:blit(f,DT,710,DZ-500+300*(1-back(min(1,z2/.4))),1,1,5*math.sin(t*38)*(1 if (t%1.0)<.6 else 0))
        if c=="h2" and t>fr(c,.36):giua(f,NL,DZ-400,ease((t-fr(c,.36))/.4),1,850)
        if c=="h1" and t>t1_:giua(f,NG,DZ-530,ease((t-t1_)/.5),1,850);giua(f,HN,DZ-400,ease((t-t1_)/.5),1,850)
        if r<0:giua(f,BO[c],y-16,1,1,ZX);giua(f,HOI,y+g.shape[0]*.52-HOI.shape[0]/2,1,1,ZX)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1,ZX,1.3*math.sin(t*1.6))
        giua(f,O[c][0],70,ease(q/.25))
        if r>0:
            giua(f,O[c][1],146,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],356,ease((r-.25)/.3))
        if t>t1_:
            i=int(z2>0);z=t-(t2_ if i else t1_);o=BB[c][i];giua(f,o,y-14-o.shape[0],ease(z/.12),.8+.2*back(z/.3) if z<.3 else 1,ZX+26)
        z=t-fr(c,.80)
        if z>0:giua(f,O[c][3],1465,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        chuong(f,540,t,rung(c,t),1.15);giua(f,t0,60);giua(f,t1,172);giua(f,t2,338)
        for i,h in enumerate(("h3","h1","h2")):o=BN[h];x=(190,540,890)[i];Y=(DZ,DZ+90,DZ)[i];giua(f,o,Y-o.shape[0]+5*math.sin(t*2+i),1,1,x);giua(f,HN,Y-o.shape[0]*.48-HN.shape[0]/2,1,1,x)
    else:
        chuong(f,540,t,.1 if c=="dan" else .3*max(0,1-q/3)+.05,1.15)
        if c=="dan":giua(f,d1,130,ease((q-.1)/.4));giua(f,d2,300,ease((t-fr(c,.5))/.4))
        else:giua(f,kt[0],110,ease(q/.3))
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];giua(f,o,(DZ-50,DZ-2,DZ-50)[i]-o.shape[0]-8*abs(math.sin(t*2.2+i)),1,1,(190,540,890)[i])
        if c=="ket":
            for i,(o,y) in enumerate(zip(kt[1:],(1395,1525,1602))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.5
        if q<1:
            g=canhhinh(N[i-1],T[c][0]-.001);u=ease(q);f=cv2.addWeighted(f,u,g,1-u,0)
    if not(c in CC and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.8,T["h3"][0]+.7,fr("h3",.45),T["h3"][1]-.5,fr("h2",.5),T["h2"][1]-.5,fr("h1",.4),fr("h1",.72),T["h1"][1]-.4,T["dan"][0]+1,T["dan"][1]-.5,D-4,D-.5]);print(D);sys.exit()
    n=Nhac(D,311);n.nen([(45,52,57,64),(41,48,57,60),(50,57,62,65),(40,52,56,59)],[69,72,76,77,81,83],beat=(0,1.6,3.0,4.4),step=6,br=.5);n.moi(0,D,3500,6500,.005)
    def leng(t_,m=9):
        for i in range(m):n.ting(t_+i*.13+n.R.uniform(0,.05),(88,91,93,96,98)[int(n.R.integers(0,5))],.05*(1-i/m*.6))
    for c in CC:n.ting(T[c][0]+LO,76,.08);n.ting(T[c][0]+LO+.16,81,.05);leng(fr(c,MOC2[c])-1.1)
    leng(fr("mo",.45));leng(T["ket"][0]+.2,6)
    for i in range(3):
        for j in range(5):n.ting(fr("h3",MOC2["h3"])+i*.9+j*.09,86+3*(j%2),.05)
    n.tron(v,"am_tv11.wav");xuat(k,frame,D,"am_tv11.wav",crf=22);print(D)
