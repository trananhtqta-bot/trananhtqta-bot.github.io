from lib import *
# Sợi chỉ hồng dưới trăng: mỗi tuổi giữ một đầu chỉ, chỉ đi vòng vèo rồi mới gặp người, thắt thành trái tim
K="/home/claude/v/kho/";k="tv7";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
RUOU=(92,18,40,255);KEM=(255,244,228,255);HONG=(255,176,176,255);VANG=(255,216,130,255);CHI=(80,70,240)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/ngo_ngua.png",h2="con_giap/mao_meo.png",h1="con_giap/dau_ga.png")
G={c:png(p,560) for c,p in P.items()};NHO={c:png(p,330) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(52,20,96);return b
BO={c:bong(G[c]) for c in G};BN={c:bong(NHO[c]) for c in G}
# nền rượu vang, trăng lớn, cành hoa
yy,xx=np.mgrid[0:H,0:W].astype("float32");MX,MY=540,930
r=np.hypot(xx-MX,yy-MY);g=np.clip(1-(r-400)/900,0,1)[...,None];NEN=np.array([34,10,58.])*(1-g*.75)+np.array([84,44,176.])*g*.75
moon=np.clip((432-r)/3,0,1)[...,None];sh=(1-.10*np.clip((xx-MX+yy-MY)/700,0,1))[...,None]
NEN=(NEN*(1-moon)+np.array([206,232,255.])*sh*moon)
for cx,cy,cr in((400,760,60),(680,690,38),(720,1090,72),(380,1120,44),(560,640,26)):
    q=np.clip((cr-np.hypot(xx-cx,yy-cy))/6,0,1)[...,None]*.10;NEN=NEN*(1-q)+np.array([150,190,226.])*q
NEN=NEN.clip(0,255).astype(np.uint8).copy()
def hoa(z,op=1):
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);c=z*s/2;R=z*s*.25
    for i in range(5):
        a=i*2*math.pi/5-math.pi/2;x,y=c+math.cos(a)*R,c+math.sin(a)*R;q.ellipse((x-R*.86,y-R*.86,x+R*.86,y+R*.86),fill=(255,184,196,255),outline=(240,142,164,255),width=s)
    q.ellipse((c-R*.45,c-R*.45,c+R*.45,c+R*.45),fill=(255,226,140,255))
    for i in range(5):a=i*2*math.pi/5;q.line((c,c,c+math.cos(a)*R*.8,c+math.sin(a)*R*.8),fill=(214,90,110,255),width=s)
    return np_rgba(im.resize((z,z),Image.LANCZOS))
def canhcay(sx):
    im=Image.new("RGBA",(W*2,H*2),(0,0,0,0));q=ImageDraw.Draw(im);X=lambda x:(x if sx>0 else W-x)*2
    def br(p,w):q.line([(X(a),b*2) for a,b in p],fill=(66,30,34,255),width=w*2,joint="curve")
    br([(-20,1560),(70,1500),(130,1410),(210,1370)],16);br([(70,1500),(60,1400),(100,1320)],10);br([(130,1410),(180,1440),(250,1450)],8);return np_rgba(im.resize((W,H),Image.LANCZOS))
for sx in(1,-1):blit(NEN,canhcay(sx),0,0)
for x,y,z in((210,1368,84),(100,1318,74),(250,1450,62),(62,1402,56),(135,1412,70),(30,1530,66)):
    o=hoa(z)
    for X in(x,W-x):blit(NEN,o,X-z/2,y-z/2)
canh_=hoa(34);R=np.random.default_rng(8);ROI=[(R.uniform(0,W),R.uniform(0,H),R.uniform(40,90),R.uniform(0,6)) for _ in range(16)]
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
def rai(f,t):
    for x,y,v_,p in ROI:blit(f,canh_,(x+40*math.sin(t*.8+p))%W-17,(y+v_*t)%(H+60)-50,.75,1,(t*40+p*60)%360)
def day(f,P_,u,w=10):   # vẽ sợi chỉ tới tỉ lệ u
    n=max(2,int(len(P_)*min(1,max(0,u))));p=np.array(P_[:n],np.int32)
    if u<=0:return
    cv2.polylines(f,[p+[0,5]],False,(40,10,60),w+4,cv2.LINE_AA);cv2.polylines(f,[p],False,(70,52,226),w,cv2.LINE_AA);cv2.polylines(f,[p-[0,2]],False,(150,140,255),max(2,w//3),cv2.LINE_AA)
def tron(pts,n=400):   # đường cong mượt qua các điểm
    from scipy.interpolate import CubicSpline
    p=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=CubicSpline(d,p);return s(np.linspace(0,d[-1],n))
def tim(cx,cy,z,n=160):
    a=np.linspace(math.pi,-math.pi,n);return np.stack([cx+z*np.sin(a)**3,cy-z*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16],1)
# mỗi tuổi một kiểu đường vòng vèo
D1=[(-20,1500),(180,1560),(330,1470),(520,1560),(700,1480),(860,1570),(990,1450),(960,1290),(1000,1130),(930,1010)]
D2=[(-20,1240),(110,1180),(60,1050),(170,960),(90,820),(210,720),(170,640),(330,590),(520,640),(720,590),(900,680),(950,840),(925,990)]
D3=[(-20,1470),(140,1540),(290,1440),(180,1380),(120,1490),(300,1560),(480,1470),(420,1560),(640,1540),(780,1450),(700,1410),(860,1540),(1000,1430),(960,1250),(930,1010)]
CH={c:np.vstack([tron(d),tim(925,925,95)+[0,0]]) for c,d in dict(h3=D1,h2=D2,h1=D3).items()}
C={"h3":("HẠNG 3","Tuổi Ngọ","1966 · 1978 · 1990 · 2002","Dừng chân là dừng hẳn"),"h2":("HẠNG 2","Tuổi Mão","1963 · 1975 · 1987 · 1999","Chậm gật, ít hối hận"),"h1":("HẠNG 1","Tuổi Dậu","1969 · 1981 · 1993 · 2005","Kén nhất, lo cho nhà nhất")}
O={c:(chu(a,"BVP-Bold",56,RUOU,bg=VANG,r=30,px=38,py=10),chu(b,"Lora",168,KEM,w=1060),chu(d,"BVP-Bold",50,HONG),chu(e,"BVP-Bold",56,RUOU,bg=KEM,r=30,px=40,py=14)) for c,(a,b,d,e) in C.items()}
t0=chu("3 CON GIÁP","BVP-Bold",70,RUOU,bg=VANG,r=34,px=44,py=12);t1=chu("Duyên muộn","Lora",150,KEM,w=1060);t2=chu("mà bền","Lora",150,VANG,w=1060)
HOI=chu("?","Lora",300,KEM);HN=chu("?","Lora",170,KEM)
d1=chu("Đến muộn,\ncòn hơn sai người","Lora",106,KEM,w=1040,lh=1.28)
kt=[chu("Nhà bạn có ai đang\nbị giục cưới không?","Lora",92,KEM,w=1060,lh=1.28),chu("Zalo 0348 978 862","BVP-Bold",76,RUOU,bg=VANG,r=34),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM,bg=(58,12,30,255),r=16,px=26,py=8),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000,bg=(58,12,30,255),r=16,px=24,py=8)]
sub=Sub(seg,KEM,(255,196,120,255),(58,12,30,255),fn="BVP-Bold",size=54,y=1755,w=930)
CUOI=png("canh_doi_nguoi/cuoi_hoi.png",640)
LO=.95
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
DAT=1330
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();rai(f,t);r=q-LO
    if c in C:
        u=(t-a)/(fr(c,.86)-a);g=G[c];y=DAT-g.shape[0]+10*math.sin(t*1.8);day(f,CH[c],u)
        if r<0:giua(f,BO[c],y);giua(f,HOI,y+g.shape[0]*.52-HOI.shape[0]/2)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1)
        if u>1:z=t-fr(c,.86);s_=1+.06*math.sin(z*7);p=tim(925,925,95*s_*.86).astype(np.int32);cv2.fillPoly(f,[p],(92,72,240),cv2.LINE_AA);day(f,tim(925,925,95*s_),1)
        giua(f,O[c][0],90,ease(q/.25))
        if r>0:giua(f,O[c][1],170,ease(r/.25));giua(f,O[c][2],395,ease((r-.25)/.3))
        z=t-fr(c,.64)
        if z>0:giua(f,O[c][3],1540,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        giua(f,t0,44);giua(f,t1,132);giua(f,t2,292)
        p=tron([(-20,1330),(120,1390),(240,1330),(400,1420),(560,1350),(720,1430),(880,1340),(980,1400),(1100,1340)]);day(f,p,.3+.7*ease(t/2.6))
        for i,h in enumerate(("h3","h1","h2")):o=BN[h];X=(195,540,885)[i];Y=1290-(0,60,0)[i]+10*math.sin(t*2+i);giua(f,o,Y-o.shape[0],1,1,X);giua(f,HN,Y-o.shape[0]*.48-HN.shape[0]/2,1,1,X)
    elif c=="dan":
        giua(f,d1,130,ease((q-.1)/.5));day(f,np.vstack([tron([(-20,1500),(200,1450),(400,1540),(540,1400)]),tim(540,960,470)+[0,-20]]),q/1.7);giua(f,CUOI,650+8*math.sin(t*1.6),ease((q-.3)/.5))
    else:
        giua(f,kt[0],130,ease(q/.4));day(f,tron([(-20,1190),(150,1250),(360,1180),(540,1250),(720,1180),(930,1250),(1100,1190)]),q/1.5)
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];X=(195,540,885)[i];giua(f,o,1160-(0,60,0)[i]-o.shape[0]+10*math.sin(t*2+i),1,1,X)
        for i,(o,y) in enumerate(zip(kt[1:],(1330,1490,1585))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.45
        if q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.7,T["h3"][0]+3,T["h3"][1]-.5,T["h2"][0]+3,T["h2"][1]-.5,T["h1"][0]+.7,T["h1"][0]+3.4,T["h1"][1]-.4,T["dan"][0]+1.2,T["dan"][1]-.5,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,117);n.nen([(41,48,57,60),(45,52,55,60),(46,53,58,62),(48,55,58,64)],[69,72,74,77,79,81,84],beat=(0,1.5,3.0,4.5),step=6,br=.6)
    for c in C:n.ting(T[c][0]+LO,77,.08);n.ting(T[c][0]+LO+.18,81,.05);z=fr(c,.86);n.ting(z,84,.06);n.ting(z+.14,89,.05)
    n.ting(T["dan"][0]+.3,72,.08);n.ting(T["ket"][0]+.2,81);n.tron(v,"am_tv7.wav");xuat(k,frame,D,"am_tv7.wav",crf=22);print(D)
