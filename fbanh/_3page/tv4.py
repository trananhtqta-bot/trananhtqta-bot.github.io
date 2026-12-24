from lib import *
K="/home/claude/v/kho/";k="tv4";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
XANH=(16,78,62,255);KEM=(255,249,232,255);DO=(188,48,30,255);VANG=(255,205,84,255);NAU=(84,48,16,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
G={"h3":png("con_giap/ty_chuot.png",640),"h2":png("con_giap/thin_rong.png",690),"h1":png("con_giap/suu_trau.png",650)}
def bong(o):b=o.copy();b[...,:3]=(52,66,24);return b
BO={c:bong(G[c]) for c in G};NHO={c:png(p,390) for c,p in dict(h3="con_giap/ty_chuot.png",h2="con_giap/thin_rong.png",h1="con_giap/suu_trau.png").items()};VT=png("do_vat/vang_tien.png",330);NHA=png("do_vat/nha.png",430)
# nền: trời sớm, đồi, tia nắng
yy=np.linspace(0,1,H)[:,None,None];c0,c1=np.array([150,205,168.]),np.array([214,240,252.]);NEN=np.broadcast_to(c0*(1-np.clip(yy/.62,0,1))+c1*np.clip(yy/.62,0,1),(H,W,3)).astype(np.uint8).copy()
tia=Image.new("L",(2600,2600),0);q=ImageDraw.Draw(tia)
for i in range(18):a=i*20;q.pieslice((0,0,2599,2599),a,a+9,fill=60)
tia=cv2.merge([np.full((2600,2600),255,np.uint8)]*3+[np.asarray(tia)])
doi=Image.new("RGBA",(W*2,H*2),(0,0,0,0));q=ImageDraw.Draw(doi);q.ellipse((-900,2380,1700,5200),fill=(112,176,110,255));q.ellipse((700,2300,3400,5200),fill=(82,152,98,255));q.ellipse((-700,2470,2900,5600),fill=(44,116,82,255));doi=np_rgba(doi.resize((W,H),Image.LANCZOS))
def xu(w=150):  # một đồng xu nằm trong cọc
    s=4;im=Image.new("RGBA",(w*s,64*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,16*s,w*s-1,63*s),fill=(176,112,20,255));q.rectangle((0,24*s,w*s-1,40*s),fill=(214,146,34,255))
    for x in range(0,w*s,11*s):q.line((x,25*s,x,46*s),fill=(182,116,22,255),width=2*s)
    q.ellipse((0,0,w*s-1,48*s),fill=(255,206,82,255),outline=(196,128,26,255),width=2*s);q.ellipse((16*s,6*s,(w-16)*s,42*s),outline=(222,158,44,255),width=2*s);q.polygon([((w/2-14)*s,24*s),(w/2*s,16*s),((w/2+14)*s,24*s),(w/2*s,32*s)],fill=(150,92,16,255));return np_rgba(im.resize((w,64),Image.LANCZOS))
XU=xu();CX=[90,235,390,690,845,990];TL=[.75,1,.62,.7,1,.82]
def coc(f,u,t,y0=1290,mx=20):   # cọc xu cao dần theo tuổi
    for x,l in zip(CX,TL):
        n=u*mx*l
        for i in range(int(n)+1):
            r=min(1,n-i)
            if r<=0:break
            blit(f,XU,x-75+4*math.sin(i*2.1+x),y0-i*22-64-(1-r)*160,min(1,r*3))
def giua(f,o,y,al=1,sc=1,x=W/2):blit(f,o,x-o.shape[1]/2,y,al,sc)
C={"h3":("HẠNG 3","TUỔI TÝ","1960 · 1972 · 1984 · 1996","Tiết kiệm từ hồi còn nghèo",20,52),"h2":("HẠNG 2","TUỔI THÌN","1964 · 1976 · 1988 · 2000","Biết giữ là đi lên",20,42),"h1":("HẠNG 1","TUỔI SỬU","1961 · 1973 · 1985 · 1997","Nhà cửa đâu ra đấy",20,60)}
O={c:(chu(a,"BVP-Bold",66,KEM,bg=DO,r=22,px=40,py=12),chu(b,"BVP-Bold",150,KEM,w=1060,st=0),chu(d,"BVP-Bold",52,VANG),chu(e,"BVP-Bold",54,NAU,bg=VANG,r=22,px=36,py=14)) for c,(a,b,d,e,_,_) in C.items()}
ten=chu("CÀNG VỀ GIÀ\nCÀNG CÓ CỦA","BVP-Bold",124,XANH,w=1060,lh=1.12);ten3=chu("3 CON GIÁP","BVP-Bold",80,KEM,bg=DO,r=24,px=44,py=14);nho=chu("Càng về già càng có của","BVP-Bold",50,XANH);HOI=chu("?","BVP-Bold",340,KEM)
d1=chu("Tiền bền lâu là tiền\nmình gom từng ngày","BVP-Bold",92,XANH,w=1040,lh=1.25)
kt=[chu("Nhà bạn có ai\ntuổi này không?","BVP-Bold",96,XANH,w=1060,lh=1.2),chu("Zalo 0348 978 862","BVP-Bold",78,NAU,bg=VANG,r=24),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",48,KEM),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",36,KEM,w=1000)]
def tuoi(n):
    s=str(int(n));im=Image.new("RGBA",(300,230),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,299,229),40,fill=(255,249,232,245),outline=(16,78,62,255),width=7);q.text((150,42),"TUỔI",font=F("BVP-Bold",40),fill=XANH,anchor="mm");q.text((150,138),s,font=F("BVP-Bold",140),fill=DO,anchor="mm");return np_rgba(im)
sub=Sub(seg,KEM,(255,214,94,255),(12,60,48,255),fn="BVP-Bold",size=54,y=1755,w=930)
LO=.95
def nen(t):
    f=NEN.copy();blit(f,tia,W/2-1300,620-1300,.5,1,t*4);blit(f,doi,0,0);return f
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=nen(t)
    if c in C:
        i=N.index(c);s=seg[i];u=ease((t-s['a']-.9)/(s['b']-s['a']-1.2));t0,t1=C[c][4:];n=t0+(t1-t0)*u
        coc(f,.04+.96*u,t);giua(f,nho,70);r=q-LO
        bob=8*math.sin(t*2.6);g=G[c];y=1330-g.shape[0]+bob
        if r<0:giua(f,BO[c],y,1,.96+.04*math.sin(t*9));giua(f,HOI,y+g.shape[0]*.5-HOI.shape[0]/2)
        else:giua(f,g,y,1,.8+.2*back(r/.45) if r<.45 else 1)
        blit(f,O[c][0],50,190,ease(q/.25));blit(f,tuoi(n),730,165)
        if r>0:giua(f,O[c][1],1355,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],1545,ease((r-.25)/.3))
        z=t-(s['a']+(s['b']-s['a'])*.62)
        if z>0:giua(f,O[c][3],480,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        coc(f,.12+.88*ease(t/3.2),t,1420);giua(f,ten3,110);giua(f,ten,235)
        for i,h in enumerate(("h3","h1","h2")):o=bong(NHO[h]);giua(f,o,1430-o.shape[0]+10*math.sin(t*3+i),1,1,(200,540,880)[i]);giua(f,HO2,1430-o.shape[0]*.5-90+10*math.sin(t*3+i),1,1,(200,540,880)[i])
    elif c=="dan":
        coc(f,1,t,1420);giua(f,d1,250,ease((q-.1)/.4));giua(f,NHA,1430-430,1,1+.02*math.sin(t*2))
    else:
        coc(f,1,t,1420);giua(f,kt[0],150,ease(q/.3))
        for i,h in enumerate(("h3","h1","h2")):o=NHO[h];giua(f,o,1240-o.shape[0]+10*math.sin(t*3+i),1,1,(200,540,880)[i])
        for i,(o,y) in enumerate(zip(kt[1:],(1290,1450,1530))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
HO2=chu("?","BVP-Bold",170,KEM)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.28
        if q<1:g=canhhinh(N[i-1],T[c][0]-.001);x=int(W*ease(q));f=np.hstack([g[:,x:],f[:,:x]])
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.6,T["h3"][1]-.5,T["h2"][0]+2.5,T["h2"][1]-.5,T["h1"][0]+.7,T["h1"][0]+3,T["h1"][1]-.4,T["dan"][1]-.5,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,81);n.nen([(50,57,62,66),(55,59,62,67),(52,57,60,64),(45,57,61,64)],[69,74,76,78,81,83,86],beat=(0,1.2,2.4,3.6),step=5.2,br=.8)
    R=np.random.default_rng(4)
    for c in C:
        n.giay(T[c][0],.06,.3);n.ting(T[c][0]+LO,78,.08);n.ting(T[c][0]+LO+.15,85,.05);s=seg[N.index(c)]
        for i in range(16):n.ting(s['a']+1+i*(s['b']-s['a']-1.3)/16,98+R.integers(0,7),.012)
    n.ting(T["ket"][0]+.2,81);n.tron(v,"am_tv4.wav");xuat(k,frame,D,"am_tv4.wav",crf=22);print(D)
