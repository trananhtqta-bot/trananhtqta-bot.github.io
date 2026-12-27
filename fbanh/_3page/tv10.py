from lib import *
# Cây lộc buổi sớm: cho đi một đồng, đồng ấy nảy thành cây; hạng càng cao cây càng lớn, tiền trĩu cành
K="/home/claude/v/kho/";k="tv10";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
LA=(24,92,58,255);KEM=(255,252,240,255);HONG=(226,62,92,255);VANG=(255,206,62,255);NAU=(92,50,24,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/ngo_ngua.png",h2="con_giap/mao_meo.png",h1="con_giap/hoi_lon.png")
G={"h3":png(P["h3"],500),"h2":png(P["h2"],470),"h1":png(P["h1"],440)};NHO={c:png(p,280) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(58,92,24);return b
BO={c:bong(G[c]) for c in G};BN={c:bong(NHO[c]) for c in G}
DAT=1230
# ---- nền: trời hồng đào sang vàng kem, mặt trời, đồi, đất
s=2;im=Image.new("RGB",(W*s,H*s));q=ImageDraw.Draw(im)
A0,A1=np.array([255,196,176]),np.array([255,240,200])
for y in range(DAT*s):q.line((0,y,W*s,y),fill=tuple(int(x) for x in A0+(A1-A0)*min(1,y/(1000*s))))
for r,c in((330,(255,226,170)),(250,(255,234,160)),(180,(255,244,190))):q.ellipse(((540-r)*s,(760-r)*s,(540+r)*s,(760+r)*s),fill=c)
q.ellipse((-500*s,980*s,640*s,1900*s),fill=(176,214,140));q.ellipse((420*s,1020*s,1600*s,1900*s),fill=(154,202,126))
q.rectangle((0,DAT*s,W*s,H*s),fill=(110,176,92));q.ellipse((-200*s,(DAT-40)*s,1280*s,(DAT+220)*s),fill=(110,176,92))
q.rectangle((0,1640*s,W*s,H*s),fill=(84,150,76));q.ellipse((-300*s,1580*s,1380*s,1800*s),fill=(84,150,76))
R=np.random.default_rng(4)
for _ in range(70):
    x,y=R.uniform(0,W),R.uniform(DAT+40,1600);h=R.uniform(14,30);q.line((x*s,y*s,(x-6)*s,(y-h)*s),fill=(84,150,76),width=7);q.line((x*s,y*s,(x+7)*s,(y-h)*s),fill=(84,150,76),width=7)
for _ in range(16):
    x,y=R.uniform(0,W),R.uniform(DAT+60,1600);c=((255,250,240),(255,150,170),(255,220,90))[int(R.integers(0,3))]
    for a in range(5):q.ellipse(((x+9*math.cos(a*1.257)-7)*s,(y+9*math.sin(a*1.257)-7)*s,(x+9*math.cos(a*1.257)+7)*s,(y+9*math.sin(a*1.257)+7)*s),fill=c)
    q.ellipse(((x-6)*s,(y-6)*s,(x+6)*s,(y+6)*s),fill=(250,170,40))
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
def may(w):
    im=Image.new("RGBA",(w*2,w),(0,0,0,0));q=ImageDraw.Draw(im)
    for x,y,r in((.5,.62,.24),(.85,.45,.34),(1.25,.5,.3),(1.55,.66,.2)):q.ellipse(((x-r)*w,(y-r)*w,(x+r)*w,(y+r)*w),fill=(255,255,255,215))
    q.rounded_rectangle((.4*w,.62*w,1.65*w,.86*w),int(.12*w),fill=(255,255,255,215));return np_rgba(im)
M1,M2=may(150),may(110)
def nen(t):
    f=NEN.copy();blit(f,M1,(60+t*9)%1400-300,500);blit(f,M2,(760+t*6)%1400-250,590);return f
# ---- đồng tiền
def xu(z):
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,0,z*s-1,z*s-1),fill=(206,132,18,255));e=z*s*.07;q.ellipse((e,e,z*s-e,z*s-e),fill=(255,206,62,255));e=z*s*.16;q.ellipse((e,e,z*s-e,z*s-e),outline=(226,156,30,255),width=int(z*s*.045));c=z*s/2;h=z*s*.15;q.rectangle((c-h,c-h,c+h,c+h),fill=(206,132,18,255));return np_rgba(im.resize((z,z),Image.LANCZOS))
X=xu(74);XN=xu(58)
# ---- cây: 3 cỡ. trả về ảnh và toạ độ treo tiền
def cay(w,h,B,th,seed):
    s=2;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);cx=w/2
    q.polygon([((cx-th*.8)*s,h*s),((cx-th*.38)*s,h*.35*s),((cx+th*.38)*s,h*.35*s),((cx+th*.8)*s,h*s)],fill=NAU)
    for a in(-1,1):q.line((cx*s,h*.66*s,(cx+a*w*.24)*s,h*.42*s),fill=NAU,width=int(th*.42*s))
    for d,c in(((0,10),(38,118,66,255)),((0,0),(62,158,84,255))):
        for x,y,r in B:q.ellipse(((x*w-r*w+d[0])*s,(y*h-r*w+d[1])*s,(x*w+r*w+d[0])*s,(y*h+r*w+d[1])*s),fill=c)
    for x,y,r in B:q.ellipse(((x*w-r*w*.62)*s,(y*h-r*w*.74)*s,(x*w+r*w*.3)*s,(y*h+r*w*.1)*s),fill=(98,190,104,255))
    return np_rgba(im.resize((w,h),Image.LANCZOS))
C3=[(.5,.27,.22),(.28,.38,.18),(.72,.38,.18)];C2=[(.5,.2,.2),(.26,.32,.19),(.74,.32,.19),(.5,.42,.2)];C1=[(.5,.17,.18),(.24,.25,.18),(.76,.25,.18),(.18,.42,.16),(.82,.42,.16),(.5,.4,.22)]
CAY={"h3":(cay(330,430,C3,26,1),[(.3,.42),(.55,.3),(.74,.43)]),"h2":(cay(430,580,C2,36,2),[(.22,.36),(.44,.2),(.62,.44),(.8,.33),(.4,.47)]),"h1":(cay(560,740,C1,50,3),[(.14,.44),(.27,.24),(.43,.14),(.62,.2),(.8,.27),(.86,.45),(.36,.4),(.52,.46),(.66,.4)])}
def vecay(f,c,t,cx,t0,buoc=.12,g=1,y=DAT+26):
    o,L=CAY[c];h,w=o.shape[:2]
    if g<=0:return
    blit(f,o,cx-w/2,y-h*(.5+.5*g)+0,1,g) if g<1 else blit(f,o,cx-w/2,y-h)
    if g<1:return
    for i,(a,b) in enumerate(L):
        r=t-t0-i*buoc
        if r>0:
            e=back(min(1,r/.4));o2=X;xx=cx-w/2+a*w+5*math.sin(t*2+i);yy=y-h+b*h+20;cv2.line(f,(int(cx-w/2+a*w),int(yy-46)),(int(xx),int(yy)),(40,90,40),4,cv2.LINE_AA);blit(f,o2,xx-37,yy-20,1,max(.05,e))
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
def the(s,bg,c,z=52):return chu(s,"BVP-Bold",z,c,w=1000,bg=bg,r=34,px=36,py=10)
def noi(s,w=520):
    n=len(s.split("\n"));h=60+n*62;im=Image.new("RGBA",(w,h+44),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,h),40,fill=(255,255,255,255));q.polygon([(w*.42,h-4),(w*.56,h-4),(w*.46,h+42)],fill=(255,255,255,255))
    for i,x in enumerate(s.split("\n")):q.text((w/2,h/2+(i-(n-1)/2)*62-4),x,font=F("BVP-Bold",50),fill=LA,anchor="mm")
    return np_rgba(im)
CC={"h3":("HẠNG 3","Tuổi Ngọ","1966 · 1978 · 1990 · 2002","Rút ví ngay"),"h2":("HẠNG 2","Tuổi Mão","1963 · 1975 · 1987 · 1999","Nhớ rõ mà ngại đòi"),"h1":("HẠNG 1","Tuổi Hợi","1971 · 1983 · 1995 · 2007","Giúp người, người giúp")}
O={c:(the(a,HONG,KEM,54),chu(b,"BVP-Bold",150,LA,w=1060),chu(d,"BVP-Bold",50,KEM,bg=LA,r=30,px=30,py=6),chu(e,"BVP-Bold",62,NAU,bg=VANG,r=40,px=42,py=12)) for c,(a,b,d,e) in CC.items()}
BB={"h3":(noi("Cầm lấy mà dùng!"),noi("Ơ, mình cũng\nhết tiền rồi")),"h2":(noi("Tháng trước\nmình cho vay…"),noi("Thôi, kệ vậy")),"h1":(noi("Khỏi ghi sổ!"),noi("Để tôi giúp lại!"))}
t0=the("3 CON GIÁP",HONG,KEM,70);t1=chu("Hay cho vay","BVP-Bold",128,LA,w=1070);t2=chu("mà ngại đòi","BVP-Bold",128,HONG,w=1070)
HOI=chu("?","BVP-Bold",250,VANG);HN=chu("?","BVP-Bold",140,VANG)
d1=chu("Cho vay thì\nnên có tờ giấy","BVP-Bold",118,LA,w=1050,lh=1.22)
kt=[chu("Món nào bạn\nvẫn ngại đòi?","BVP-Bold",112,LA,w=1070,lh=1.2),chu("Zalo 0348 978 862","BVP-Bold",80,KEM,bg=HONG,r=40,px=44),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM,bg=LA,r=24,px=26,py=2),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000,bg=LA,r=18,px=20,py=2)]
sub=Sub(seg,LA,HONG,(255,252,240,255),fn="BVP-Bold",size=54,y=1735,w=930)
QN=png("canh_doi_nguoi/quy_nhan.png",330)
def giay():
    s=2;w,h=640,560;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((14*s,16*s,w*s-1,h*s-1),18*s,fill=(60,110,50,90));q.rounded_rectangle((0,0,(w-14)*s,(h-14)*s),18*s,fill=(255,253,244,255));q.text((313*s,74*s),"GIẤY VAY TIỀN",font=F("BVP-Bold",64*s),fill=LA,anchor="mm")
    for i,x in enumerate(("Số tiền","Ngày trả")):
        y=170+i*90;q.text((50*s,y*s),x,font=F("BVP-Bold",46*s),fill=NAU,anchor="lm");q.line((270*s,(y+20)*s,570*s,(y+20)*s),fill=(190,196,180,255),width=5*s)
    for x,z in((160,"Bên cho vay"),(460,"Bên vay")):q.text((x*s,360*s),z,font=F("BVP-Bold",38*s),fill=(120,120,100,255),anchor="mm")
    return np_rgba(im.resize((w,h),Image.LANCZOS))
GI=giay()
def ky(f,x,y,u):   # nét chữ ký chạy
    n=int(60*min(1,max(0,u)));p=[(x+i*3.1,y+22*math.sin(i*.42)*math.cos(i*.13)-i*.25) for i in range(n)]
    if n>1:cv2.polylines(f,[np.int32(p)],False,(170,60,30),6,cv2.LINE_AA)
LO=.95;ZX=300;TX=790
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def bay(f,t,t0,x0,y0,x1,y1,n=4):   # tiền bay vòng cung
    for i in range(n):
        p=(t-t0-i*.14)/.8
        if 0<p<1:blit(f,XN,x0+(x1-x0)*p-29,y0+(y1-y0)*p-230*math.sin(p*math.pi)-29,1,1,p*300)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=nen(t);r=q-LO
    if c in CC:
        g=G[c];y=DAT+30-g.shape[0];t2_=fr(c,{"h3":.62,"h2":.68,"h1":.62}[c])
        vecay(f,c,t,TX,t2_+.55 if c!="h2" else fr(c,.4),.12,ease((q-.1)/.8))
        if r<0:giua(f,BO[c],y,1,1,ZX);giua(f,HOI,y+g.shape[0]*.55-HOI.shape[0]/2,1,1,ZX)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1,ZX,1.3*math.sin(t*1.6))
        giua(f,O[c][0],80,ease(q/.25))
        if r>0:
            giua(f,O[c][1],160,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],372,ease((r-.25)/.3))
        t1_=fr(c,.24)
        if t>t1_:
            i=int(t>t2_);z=t-(t2_ if i else t1_);o=BB[c][i];giua(f,o,(696 if c!="h1" else 756)-o.shape[0],ease(z/.12),.8+.2*back(z/.3) if z<.3 else 1,ZX+10)
        if c=="h3":bay(f,t,fr(c,.36),ZX+90,900,1120,900,6)
        if c=="h1":bay(f,t,fr(c,.30),ZX+90,960,1120,900,5);bay(f,t,t2_,1120,820,TX,800,5)
        z=t-fr(c,.70)
        if z>0:giua(f,O[c][3],1400,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        vecay(f,"h1",t,540,fr("mo",.62),.1,1,DAT+48);giua(f,t0,80);giua(f,t1,196);giua(f,t2,340)
        for i,h in enumerate(("h3","h1","h2")):o=BN[h];x=(180,540,900)[i];Y=(DAT+110,DAT+190,DAT+110)[i];giua(f,o,Y-o.shape[0]+5*math.sin(t*2+i),1,1,x);giua(f,HN,Y-o.shape[0]*.46-HN.shape[0]/2,1,1,x)
    elif c=="dan":
        giua(f,d1,110,ease((q-.1)/.4));e=1-ease(q/.4);giua(f,GI,520+300*e,1-e)
        if e==0:ky(f,280,968,(t-fr(c,.45))/.7);ky(f,585,968,(t-fr(c,.72))/.7)
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];giua(f,o,1470-o.shape[0]-8*abs(math.sin(t*2.2+i)),1,1,(190,540,890)[i])
    else:
        vecay(f,"h1",t,540,a+.2,.1,1,DAT-10);giua(f,kt[0],110,ease(q/.3))
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];giua(f,o,(DAT+60,DAT+120,DAT+60)[i]-o.shape[0]-8*abs(math.sin(t*2.2+i)),1,1,(180,540,900)[i])
        for i,(o,y) in enumerate(zip(kt[1:],(1360,1492,1572))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.45
        if q<1:
            g=canhhinh(N[i-1],T[c][0]-.001);d=int(W*ease(q));o=np.empty_like(f);o[:,:W-d]=g[:,d:];o[:,W-d:]=f[:,:d];f=o
    if not(c in CC and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.8,T["h3"][0]+.7,fr("h3",.45),T["h3"][1]-.5,fr("h2",.4),T["h2"][1]-.5,fr("h1",.4),fr("h1",.72),T["h1"][1]-.4,T["dan"][0]+1.2,T["dan"][1]-.5,D-4,D-.5]);print(D);sys.exit()
    n=Nhac(D,210);n.nen([(48,55,60,64),(45,52,60,64),(41,53,57,60),(43,55,59,62)],[72,74,76,79,81,84],beat=(0,.7,1.4,2.1,2.8,3.5),step=4.4,br=1);n.moi(0,D,2500,7000,.006)
    for c in CC:
        n.ting(T[c][0]+LO,76,.08);n.ting(T[c][0]+LO+.16,81,.05)
        for p in(.24,{"h3":.62,"h2":.68,"h1":.62}[c]):n.nuoc(fr(c,p),.10)
    for c,p,m in(("h3",.36,6),("h1",.30,5),("h1",.62,5)):
        for i in range(m):n.ting(fr(c,p)+i*.14,88+i%3,.035)
    for c,t_ in(("h3",fr("h3",.62)+.55),("h2",fr("h2",.4)),("h1",fr("h1",.62)+.55),("mo",fr("mo",.62)),("ket",T["ket"][0]+.2)):
        for i in range(len(CAY[c if c in CC else "h1"][1])):n.ting(t_+i*.12,79+2*(i%5),.035)
    n.but(fr("dan",.45),.7);n.but(fr("dan",.72),.7)
    n.tron(v,"am_tv10.wav");xuat(k,frame,D,"am_tv10.wav",crf=22);print(D)
