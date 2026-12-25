from lib import *
# Thuyền trên sông buổi sớm: thuyền chở túi tiền trôi đi mất, rồi thuyền khác chở vàng quay về
K="/home/claude/v/kho/";k="tv6";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
NAVY=(16,46,78,255);KEM=(255,246,226,255);CAM=(222,84,36,255);VANG=(255,208,92,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/hoi_lon.png",h2="con_giap/ty_chuot.png",h1="con_giap/than_khi.png")
G={c:png(p,520) for c,p in P.items()};NHO={c:png(p,300) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(96,58,26);return b
BO={c:bong(G[c]) for c in G};BN={c:bong(NHO[c]) for c in G};VT=png("do_vat/vang_tien.png",250);VT2=png("do_vat/vang_tien.png",190)
# trời sớm + mặt trời
yy=np.linspace(0,1,H)[:,None,None];c0,c1=np.array([128,186,250.]),np.array([206,236,255.]);NEN=np.broadcast_to(c0*(1-np.clip(yy/.6,0,1))+c1*np.clip(yy/.6,0,1),(H,W,3)).astype(np.uint8).copy()
SX,SY=540,800
for r,cl in((470,(150,205,252)),(400,(138,192,250)),(330,(104,160,248))):cv2.circle(NEN,(SX,SY),r,cl,-1,cv2.LINE_AA)
def nui(pts,col):cv2.fillPoly(NEN,[np.array(pts+[[W,1400],[0,1400]],np.int32)],col,cv2.LINE_AA)
x=np.arange(0,W+20,20)
nui([[a,int(1010+46*math.sin(a*.007+1)+22*math.sin(a*.019))] for a in x],(178,176,196));nui([[a,int(1080+38*math.sin(a*.009+3)+16*math.sin(a*.023+1))] for a in x],(150,140,150))
# sóng giấy: mỗi lớp vẽ sẵn, dài gấp đôi để trôi
def song(col,vien,amp,bc,h):
    s=2;w=bc*(W//bc+3);im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);X=np.arange(0,w*s+4,4);Y=(amp*(1-np.abs(np.sin(np.pi*X/s/bc))**.8)*1.0+8)*s;Y=(amp+8)*s-Y+8*s
    q.polygon([(int(a),int(b)) for a,b in zip(X,Y)]+[(w*s,h*s),(0,h*s)],fill=col);q.line([(int(a),int(b)) for a,b in zip(X,Y)],fill=vien,width=7*s,joint="curve")
    q.line([(int(a),int(b)+26*s) for a,b in zip(X,Y)],fill=vien[:3]+(90,),width=3*s,joint="curve");return np_rgba(im.resize((w,h),Image.LANCZOS)),bc
S1=song((70,150,176,255),(206,236,236,255),44,216,900);S2=song((34,104,142,255),(150,208,220,255),50,270,800);S3=song((18,66,104,255),(96,164,190,255),54,360,700)
def ve_song(f,S_,y,t,v):o,bc=S_;blit(f,o,-(t*v)%bc-bc,y+7*math.sin(t*1.3+v))
def thuyen():
    s=3;w,h=760,230;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im)
    U=np.linspace(0,1,60);top=[(20+720*u,20+105*(1-(2*u-1)**2)) for u in U];bot=[(20+720*u,24+190*(1-(2*u-1)**4)*1.0) for u in U[::-1]]
    q.polygon([(a*s,b*s) for a,b in top+bot],fill=(150,82,36,255));mid=[(20+720*u,22+142*(1-(2*u-1)**2)) for u in U];q.line([(a*s,b*s) for a,b in mid],fill=(110,56,22,255),width=6*s);q.line([(a*s,b*s) for a,b in top],fill=(206,132,62,255),width=15*s,joint="curve")
    return np_rgba(im.resize((w,h),Image.LANCZOS))
TH=thuyen();TN=cv2.resize(TH,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)
def tui(z=170):   # túi vải buộc dây
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((14*s,52*s,156*s,166*s),fill=(196,70,48,255));q.polygon([(52*s,70*s),(118*s,70*s),(132*s,16*s),(108*s,28*s),(85*s,12*s),(62*s,28*s),(38*s,16*s)],fill=(196,70,48,255));q.rounded_rectangle((48*s,54*s,122*s,72*s),8*s,fill=(255,206,82,255));q.ellipse((58*s,88*s,112*s,142*s),fill=(255,206,82,255));q.rectangle((78*s,108*s,92*s,122*s),fill=(196,70,48,255));return np_rgba(im.resize((z,z),Image.LANCZOS))
TUI=tui()
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
C={"h3":("HẠNG 3","TUỔI HỢI","1971 · 1983 · 1995 · 2007","Hụt chỗ này, bù chỗ khác"),"h2":("HẠNG 2","TUỔI TÝ","1960 · 1972 · 1984 · 1996","Lần sau giữ chắc hơn"),"h1":("HẠNG 1","TUỔI THÂN","1968 · 1980 · 1992 · 2004","Ngã đâu, đứng lên ở đó")}
O={c:(chu(a,"BVP-Bold",62,KEM,bg=CAM,r=20,px=40,py=10),chu(b,"BVP-Bold",150,NAVY,w=1060),chu(d,"BVP-Bold",50,KEM,bg=NAVY,r=18,px=30,py=8),chu(e,"BVP-Bold",56,NAVY,bg=VANG,r=22,px=36,py=14)) for c,(a,b,d,e) in C.items()}
t0=chu("3 CON GIÁP","BVP-Bold",78,KEM,bg=CAM,r=22,px=42,py=12);t1=chu("MẤT CỦA RỒI","BVP-Bold",128,NAVY,w=1060);t2=chu("CỦA LẠI VỀ","BVP-Bold",128,(190,48,14,255),w=1060,st=9,sc=KEM)
HOI=chu("?","BVP-Bold",280,KEM);HN=chu("?","BVP-Bold",150,KEM)
d1=chu("Còn sức khoẻ,\ncòn làm lại được","BVP-Bold",98,NAVY,w=1040,lh=1.25)
kt=[chu("Bạn từng mất của\nrồi lại có chưa?","BVP-Bold",100,NAVY,w=1060,lh=1.2),chu("Zalo 0348 978 862","BVP-Bold",78,NAVY,bg=VANG,r=24),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",48,KEM),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",36,KEM,w=1000)]
sub=Sub(seg,KEM,(255,214,94,255),(10,34,60,255),fn="BVP-Bold",size=54,y=1760,w=930)
LO=.95;WY=1330
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def chim(f,t):
    for i,(x0,y,s) in enumerate(((100,560,1),(260,620,.8),(700,500,.7))):
        x=(x0+t*26)%(W+160)-80;w=(10+16*abs(math.sin(t*5+i)))*s
        cv2.polylines(f,[np.array([[x-34*s,y-w],[x-10*s,y],[x,y+4],[x+10*s,y],[x+34*s,y-w]],np.int32)],False,(70,60,80),5,cv2.LINE_AA)
def xa(f,t,p,co):   # thuyền nhỏ phía xa: p 0..1, trôi ra bên phải (mất) hoặc về từ phải (có vàng)
    x=790+470*p if not co else 1240-500*p;y=1150+5*math.sin(t*2)
    blit(f,(VT2 if co else TUI),x-(VT2 if co else TUI).shape[1]/2,y-(128 if co else 122),1,.8);blit(f,TN,x-TN.shape[1]/2,y-22)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();c in ("mo","ket") or chim(f,t);ve_song(f,S1,1120,t,30);r=q-LO
    if c in C:
        if r>.2 and t<fr(c,.66):xa(f,t,max(0,(t-a-LO-.2)/(fr(c,.66)-a-LO-.2)),0)
        ve_song(f,S2,1215,t,-44);dy=9*math.sin(t*1.7);ro=1.6*math.sin(t*1.25);g=G[c];y=WY-g.shape[0]+dy+40
        back_=fr(c,.66);w=ease((t-back_)/.7)
        gx=W/2-120*w
        if r<0:giua(f,BO[c],y,1,1,gx);giua(f,HOI,y+g.shape[0]*.52-HOI.shape[0]/2)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1,gx,ro)
        if w>0:z=t-back_;blit(f,VT,W/2+90,WY-175+dy-500*(1-back(min(1,z/.6))) if z<.6 else WY-175+dy,min(1,z/.15))
        blit(f,TH,W/2-380,WY-40+dy,1,1,ro*.6);ve_song(f,S3,1420,t,62)
        giua(f,O[c][0],90,ease(q/.25))
        if r>0:giua(f,O[c][1],206,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],418,ease((r-.25)/.3))
        if w>0:z=t-back_;giua(f,O[c][3],560,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        ve_song(f,S2,1215,t,-44)
        for i,h in enumerate(("h3","h1","h2")):
            dy=9*math.sin(t*1.7+i);X=(190,540,890)[i];o=BN[h];giua(f,o,1290-o.shape[0]+dy+24+(i==1)*50,1,1,X);giua(f,HN,1290-o.shape[0]*.5-60+dy+(i==1)*50,1,1,X);blit(f,TN,X-TN.shape[1]/2,1290+dy-16+(i==1)*50)
        ve_song(f,S3,1420,t,62);giua(f,t0,120);giua(f,t1,255);u=ease((t-fr("mo",.5)+.2)/.3);giua(f,t2,420,max(u,.0) if t>.05 else 1,1)
        if t<=.05 or u<1:giua(f,t2,420,1)
    elif c=="dan":
        dy=9*math.sin(t*1.7);ve_song(f,S2,1215,t,-44);o=NG;giua(f,o,WY-o.shape[0]+dy+44);blit(f,TH,W/2-380,WY-40+dy,1,1,1.2*math.sin(t*1.2));ve_song(f,S3,1420,t,62);giua(f,d1,150,ease((q-.1)/.4))
    else:
        ve_song(f,S2,1175,t,-44)
        for i,h in enumerate(("h3","h1","h2")):
            dy=9*math.sin(t*1.7+i);X=(190,540,890)[i];o=NHO[h];giua(f,o,1190-o.shape[0]+dy+24,1,1,X);blit(f,TN,X-TN.shape[1]/2,1190+dy-16)
        ve_song(f,S3,1275,t,62);giua(f,kt[0],180,ease(q/.3))
        for o,y,i in zip(kt[1:],(1390,1540,1620),range(3)):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
NG=png("gia_dinh/bo.png",560)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.32
        if q<1:g=canhhinh(N[i-1],T[c][0]-.001);x=int(W*ease(q));f=np.hstack([f[:,W-x:],g[:,:W-x]])
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.7,T["h3"][0]+3,T["h3"][1]-.5,T["h2"][0]+3,T["h2"][1]-.5,T["h1"][0]+.7,T["h1"][0]+1.6,T["h1"][1]-.4,T["dan"][1]-.5,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,103);n.nen([(48,55,60,64),(45,52,57,60),(41,48,53,57),(43,50,55,59)],[72,74,76,79,81,84],beat=(0,1.3,2.6,3.9),step=5.4,br=.7);n.moi(0,D,300,900,.012)
    for c in C:n.nuoc(T[c][0]+.05,.12);n.ting(T[c][0]+LO,79,.08);n.ting(T[c][0]+LO+.15,84,.05);z=fr(c,.66)+.25;[n.ting(z+i*.07,91+i*2,.035) for i in range(5)]
    n.ting(T["ket"][0]+.2,81);n.tron(v,"am_tv6.wav");xuat(k,frame,D,"am_tv6.wav",crf=22);print(D)
