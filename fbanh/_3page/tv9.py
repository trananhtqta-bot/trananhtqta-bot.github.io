from lib import *
# Đêm mưa bên cửa kính, băng cát-xét quay, ô tin nhắn gõ rồi lại xoá
K="/home/claude/v/kho/";k="tv9";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
DEM=(12,44,58,255);KEM=(255,246,230,255);CAM=(255,150,104,255);NGOC=(142,232,206,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/dan_ho.png",h2="con_giap/thin_rong.png",h1="con_giap/tuat_cho.png")
G={c:png(p,480) for c,p in P.items()};NHO={c:png(p,300) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(44,30,6);return b
BO={c:bong(G[c]) for c in G};BN={c:bong(NHO[c]) for c in G}
# ---- cửa kính: trời đêm xanh ngọc, đèn phố nhoè, giọt nước
R=np.random.default_rng(11);u=np.linspace(0,1,H)[:,None,None];NEN=np.broadcast_to(np.array([92,66,18.])*(1-u)+np.array([128,112,46.])*u,(H,W,3)).copy()
lop=np.zeros((H,W,3),"float32")
for _ in range(34):
    x,y,z=int(R.uniform(0,W)),int(R.uniform(420,1250)),int(R.uniform(26,74));c=((70,140,255),(110,200,255),(150,220,180),(120,120,240))[int(R.integers(0,4))];o=np.zeros_like(lop);cv2.circle(o,(x,y),z,c,-1,cv2.LINE_AA);lop+=o*R.uniform(.10,.26)
NEN=(NEN+cv2.GaussianBlur(lop,(0,0),4)).clip(0,255)
NEN=NEN.astype(np.uint8)
for _ in range(240):
    x,y,z=int(R.uniform(0,W)),int(R.uniform(0,1130)),int(R.uniform(3,9));cv2.ellipse(NEN,(x,y),(z,int(z*1.25)),0,0,360,tuple(int(c) for c in np.clip(NEN[y,x].astype(int)+34,0,255)),-1,cv2.LINE_AA);cv2.circle(NEN,(x-z//3,y-z//3),max(1,z//3),(235,240,235),-1,cv2.LINE_AA)
BAN=1130   # mép bàn
cv2.rectangle(NEN,(0,BAN),(W,H),(40,56,96),-1);cv2.rectangle(NEN,(0,BAN),(W,BAN+16),(70,96,150),-1)
for y in range(BAN+60,H,90):cv2.line(NEN,(0,y),(W,y+10),(34,48,84),3,cv2.LINE_AA)
NEN=vet(NEN,.22)
DR=[(R.uniform(20,W-20),R.uniform(0,BAN),R.uniform(60,190),R.uniform(3,6)) for _ in range(20)]
def mua(f,t):   # giọt chảy trên kính
    for x,y,v_,z in DR:
        yy=(y+v_*t)%(BAN+120)-60;xx=x+7*math.sin(yy*.03+x)
        if yy<BAN-14:
            y0=int(max(0,yy-70));r=f[y0:int(max(1,yy)),int(xx)-2:int(xx)+2];r[:]=cv2.add(r,np.full_like(r,22)) if r.size else r;cv2.ellipse(f,(int(xx),int(yy)),(int(z),int(z*1.5)),0,0,360,(214,214,190),-1,cv2.LINE_AA);cv2.circle(f,(int(xx-1),int(yy-2)),2,(255,255,255),-1)
# ---- băng cát-xét
CW,CH_=620,372
def bang():
    s=2;im=Image.new("RGBA",(CW*s,CH_*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    rr(0,0,CW-1,CH_-1,26,(255,138,92,255));rr(10,10,CW-11,CH_-11,20,(238,112,70,255));rr(44,34,CW-45,250,18,(255,244,222,255));rr(44,34,CW-45,96,18,(20,88,96,255));q.rectangle((44*s,70*s,(CW-45)*s,96*s),fill=(20,88,96,255))
    q.text((CW/2*s,64*s),"BÀI HÁT CŨ",font=F("BVP-Bold",40*s),fill=(255,244,222,255),anchor="mm")
    for i in range(3):rr(44,212+i*13,CW-45,219+i*13,2,((255,138,92,255),(255,206,96,255),(86,178,164,255))[i])
    rr(130,116,CW-131,204,44,(30,36,48,255));rr(250,126,CW-251,194,8,(66,78,96,255))
    q.polygon([(130*s,CH_*s-10*s),(160*s,290*s),((CW-160)*s,290*s),((CW-130)*s,CH_*s-10*s)],fill=(206,86,52,255))
    for x in(210,CW-210):q.ellipse(((x-13)*s,(326-13)*s,(x+13)*s,(326+13)*s),fill=(60,30,30,255))
    return np_rgba(im.resize((CW,CH_),Image.LANCZOS))
def loi_():
    s=4;im=Image.new("RGBA",(76*s,76*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((2*s,2*s,74*s,74*s),fill=(255,250,238,255));q.ellipse((18*s,18*s,58*s,58*s),fill=(30,36,48,255))
    for i in range(6):a=i*math.pi/3;q.line(((38+11*math.cos(a))*s,(38+11*math.sin(a))*s,(38+22*math.cos(a))*s,(38+22*math.sin(a))*s),fill=(255,250,238,255),width=7*s)
    return np_rgba(im.resize((76,76),Image.LANCZOS))
BG,LOI=bang(),loi_()
def nhac_(z,c):
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((z*.14*s,z*.62*s,z*.5*s,z*.9*s),fill=c);q.line((z*.46*s,z*.76*s,z*.46*s,z*.12*s),fill=c,width=int(z*.09*s));q.line((z*.46*s,z*.14*s,z*.8*s,z*.36*s),fill=c,width=int(z*.13*s));return np_rgba(im.resize((z,z),Image.LANCZOS))
NT=[nhac_(74,NGOC),nhac_(60,CAM),nhac_(66,(255,222,130,255))]
def cat(f,t,quay=1,cx=540,y=1160,not_=1):
    x=cx-CW/2;blit(f,BG,x,y)
    for a in(184,CW-184):blit(f,LOI,x+a-38,y+160-38,1,1,-(t*quay*110)%360)
    if not_:
        for i in range(4):
            p=(t*.42+i/4)%1;o=NT[i%3];xx=(cx-420 if i%2 else cx+350)+26*math.sin(p*7+i);blit(f,o,xx,y+190-430*p,min(1,p*5,(1-p)*3),1,14*math.sin(p*9+i))
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
def tin(f,s,t,ghi=None):   # ô tin nhắn có con trỏ nháy
    fo=F("BVP-SemiBold",50);w=700;im=Image.new("RGBA",(w,140),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,106),50,fill=(255,255,255,255));q.polygon([(w/2-26,100),(w/2+26,100),(w/2,138)],fill=(255,255,255,255))
    if s:q.text((44,50),s,font=fo,fill=(24,50,64,255),anchor="lm")
    x=46+(fo.getlength(s) if s else 0)
    if t%.8<.5:q.rectangle((x+4,24,x+9,80),fill=(238,112,70,255))
    if ghi and not s:q.text((74,50),ghi,font=fo,fill=(168,176,182,255),anchor="lm")
    blit(f,np_rgba(im),540-w/2,500)
C={"h3":("HẠNG 3","Tuổi Dần","1962 · 1974 · 1986 · 1998","Nghe lại là ngồi im"),"h2":("HẠNG 2","Tuổi Thìn","1964 · 1976 · 1988 · 2000","Soạn rồi lại xoá"),"h1":("HẠNG 1","Tuổi Tuất","1970 · 1982 · 1994 · 2006","Xa rồi vẫn mong tốt")}
O={c:(chu(a,"BVP-Bold",54,DEM,bg=NGOC,r=32,px=38,py=8),chu(b,"BVP-Bold",150,KEM,w=1060),chu(d,"BVP-Bold",50,CAM,bg=(8,30,42,255),r=30,px=30,py=6),chu(e,"BVP-Bold",58,DEM,bg=CAM,r=40,px=42,py=12)) for c,(a,b,d,e) in C.items()}
t0=chu("3 CON GIÁP","BVP-Bold",70,DEM,bg=NGOC,r=40,px=44,py=10);t1=chu("Miệng bảo quên","BVP-Bold",120,KEM,w=1070);t2=chu("lòng nhớ rất lâu","BVP-Bold",120,CAM,w=1070)
HOI=chu("?","BVP-Bold",260,NGOC);HN=chu("?","BVP-Bold",150,NGOC)
d1=chu("Đừng bỏ lỡ\nngười bên cạnh","BVP-Bold",118,KEM,w=1050,lh=1.22)
kt=[chu("Bài hát nào làm bạn\nnhớ một người?","BVP-Bold",96,KEM,w=1070,lh=1.24),chu("Zalo 0348 978 862","BVP-Bold",80,DEM,bg=NGOC,r=40,px=44),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000)]
sub=Sub(seg,KEM,CAM,(8,30,42,255),fn="BVP-Bold",size=54,y=1757,w=930)
HEN=png("canh_doi_nguoi/hen_ho.png",700)
LO=.95;DAT=1146
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
go=lambda s,x:s[:int(round(len(s)*min(1,max(0,x))))]
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();mua(f,t);r=q-LO
    if c in C:
        g=G[c];y=DAT-g.shape[0]
        if c=="h3":cat(f,t,1 if t>fr(c,.58) else 0,not_=t>fr(c,.58))
        else:cat(f,t)
        if r<0:giua(f,BO[c],y);giua(f,HOI,y+g.shape[0]*.52-HOI.shape[0]/2)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1,W/2,1.3*math.sin(t*1.5))
        giua(f,O[c][0],80,ease(q/.25))
        if r>0:
            giua(f,O[c][1],160,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],372,ease((r-.25)/.3))
            if r>.4:
                if c=="h3":x=(t-fr(c,.24))/(fr(c,.48)-fr(c,.24));s="Quên lâu rồi!" if t<fr(c,.66) else "";tin(f,go(s,x) if s else "",t,"..." if not s else None)
                if c=="h2":
                    s="Dạo này khoẻ không?";x=(t-fr(c,.22))/(fr(c,.44)-fr(c,.22));z=(t-fr(c,.48))/(fr(c,.62)-fr(c,.48));tin(f,go(s,1-z) if z>0 else go(s,x),t,"Chưa gửi" if z>1 else None)
                if c=="h1":s="Mong người ấy sống tốt";tin(f,go(s,(t-fr(c,.62))/(fr(c,.92)-fr(c,.62))),t)
        z=t-fr(c,.70)
        if z>0:giua(f,O[c][3],1548,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        cat(f,t);giua(f,t0,96);giua(f,t1,216);giua(f,t2,370)
        for i,h in enumerate(("h3","h1","h2")):o=BN[h];X=(190,540,890)[i];Y=DAT-6;giua(f,o,Y-o.shape[0]+5*math.sin(t*2+i),1,1,X);giua(f,HN,Y-o.shape[0]*.48-HN.shape[0]/2,1,1,X)
    elif c=="dan":
        giua(f,d1,130,ease((q-.1)/.4));giua(f,HEN,520+8*math.sin(t*1.6),ease(q/.4));cat(f,t,1,540,1265,0)
    else:
        giua(f,kt[0],150,ease(q/.3));cat(f,t,1,540,1010+0,1)
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];X=(190,540,890)[i];giua(f,o,(DAT+8,1018,DAT+8)[i]-o.shape[0]-8*abs(math.sin(t*2.2+i)),1,1,X)
        for i,(o,y) in enumerate(zip(kt[1:],(1412,1560,1640))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.4
        if q<1:
            g=canhhinh(N[i-1],T[c][0]-.001);m=np.zeros((H,W),np.uint8);cv2.circle(m,(540,1300),int(2000*ease(q)),255,-1);f=np.where(m[...,None]>0,f,g)
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.7,fr("h3",.5),T["h3"][1]-.5,fr("h2",.45),fr("h2",.55),T["h2"][1]-.5,T["h1"][0]+3,T["h1"][1]-.4,T["dan"][0]+1.2,T["dan"][1]-.5,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,137);n.nen([(45,52,57,60),(41,48,57,60),(48,55,60,64),(43,50,59,62)],[69,72,76,79,81,84],beat=(0,1.4,2.8,4.2),step=5.8,br=.6);n.moi(0,D,900,6000,.010)
    for c in C:n.ting(T[c][0]+LO,76,.08);n.ting(T[c][0]+LO+.16,81,.05)
    for x0,x1 in((fr("h3",.24),fr("h3",.48)),(fr("h2",.22),fr("h2",.44)),(fr("h2",.48),fr("h2",.62)),(fr("h1",.62),fr("h1",.92))):
        for j in np.arange(x0,x1,.11):n.cop(j,.03)
    n.ting(T["ket"][0]+.2,76);n.tron(v,"am_tv9.wav");xuat(k,frame,D,"am_tv9.wav",crf=22);print(D)
