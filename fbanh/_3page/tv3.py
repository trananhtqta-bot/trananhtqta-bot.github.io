from lib import *
P="/mnt/user-data/uploads/OPENCLAW/video_be_go/ra/ANH/TV_20261224_SANG_BE_TREN";k="tv3"
v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=5.0);T=canh(seg,D);A=[s['a'] for s in seg];N=list(T)
VANG=(246,205,112,255);KEM=(250,240,218,255);SON=(176,34,28,255);DEN=(14,10,10)
sub=Sub(seg,KEM,(255,204,84,255),(58,14,14,250),fn="BVP-Bold",size=52,y=1745,w=930)
IW,IH=1080,1290
def anh(i):
    im=cv2.imread(f"{P}/0{i}.jpg");s=1.16*IW/im.shape[1];return cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
G={"mo":anh(1),"h3":anh(2),"h2":anh(3),"h1":anh(4),"dan":anh(1),"ket":anh(1)}
MO={c:cv2.convertScaleAbs(cv2.GaussianBlur(G[c],(0,0),38),alpha=.42) for c in("h3","h2","h1")}
m=np.zeros((IH,IW),np.uint8);m[:]=255;q=np.linspace(0,1,330);m[-330:]=(255*(1-q*q*(3-2*q)))[:,None];MASK=cv2.merge([m]*3)
def nen(im,z,cy=.40):
    f=np.full((H,W,3),DEN[::-1],np.uint8);p=cam(im,z,.5,cy,IW,IH);p=cv2.multiply(p,MASK,scale=1/255);f[:IH]=cv2.add(p,cv2.multiply(np.full((IH,IW,3),DEN[::-1],np.uint8),255-MASK,scale=1/255));return f
def vong(r):   # vòng 12 chi
    im=Image.new("RGBA",(2*r+20,2*r+20),(0,0,0,0));d=ImageDraw.Draw(im);c=r+10
    for a,w in((r,5),(r-96,3)):d.ellipse((c-a,c-a,c+a,c+a),outline=VANG,width=w)
    return np_rgba(im)
CHI="TÝ SỬU DẦN MÃO THÌN TỴ NGỌ MÙI THÂN DẬU TUẤT HỢI".split()
def vongchi(r=330):
    o=Image.fromarray(vong(r)[:,:,[2,1,0,3]]);c=r+10
    for i,x in enumerate(CHI):
        f=F("BVP-Bold",40);t=Image.new("RGBA",(150,60),(0,0,0,0));ImageDraw.Draw(t).text((75-f.getlength(x)/2,2),x,font=f,fill=VANG);t=t.rotate(-i*30,expand=True,resample=Image.BICUBIC);a=math.radians(i*30-90);o.alpha_composite(t,(int(c+(r-48)*math.cos(a)-t.width/2),int(c+(r-48)*math.sin(a)-t.height/2)))
    return np_rgba(o)
VC=vongchi();HOI=chu("?","Lora",330,VANG)
R=np.random.default_rng(9);HT=[(R.uniform(0,W),R.uniform(0,H),R.uniform(26,85),R.uniform(2,5),R.uniform(0,6)) for _ in range(60)]
def bui(f,t):
    o=np.zeros((H//2,W//2,3),np.uint8)
    for x,y,vv,r,p in HT:
        yy=(y-vv*t)%H;xx=x+22*math.sin(t*.7+p);b=.35+.65*(.5+.5*math.sin(t*2+p));cv2.circle(o,(int(xx/2),int(yy/2)),max(1,int(r/2)),(int(90*b),int(180*b),int(245*b)),-1,cv2.LINE_AA)
    o=cv2.add(o,cv2.GaussianBlur(o,(0,0),4));return cv2.add(f,cv2.resize(o,(W,H)))
def giua(f,o,y,al=1,sc=1):blit(f,o,W/2-o.shape[1]/2,y,al,sc)
t1=chu("3 CON GIÁP","Lora",150,VANG,w=1060);t2=chu("như có bề trên che chở","Lora",82,KEM,w=1060);t3=chu("Có tuổi bạn trong này không?","BVP-Bold",50,KEM,bg=SON,r=20,px=36,py=14)
C={"h3":("HẠNG 3","TUỔI MÃO","1963 · 1975 · 1987 · 1999","Linh cảm rất nhạy"),"h2":("HẠNG 2","TUỔI HỢI","1971 · 1983 · 1995 · 2007","Lúc khó lại có người giúp"),"h1":("HẠNG 1","TUỔI DẦN","1962 · 1974 · 1986 · 1998","Ngã đau mấy cũng đứng dậy")}
O={c:(chu(a,"BVP-Bold",62,KEM,bg=SON,r=18,px=40,py=12),chu(b,"Lora",150,VANG,w=1060),chu(d,"BVP-Bold",50,KEM),chu(e,"BVP-Bold",54,(40,16,10,255),bg=VANG,r=20,px=36,py=14)) for c,(a,b,d,e) in C.items()}
d1=chu("Phúc lớn nhất\nlà phúc mình tự gieo","Lora",96,VANG,w=1040,lh=1.35)
kt=[chu("Nhà bạn có ai không?","Lora",90,VANG,w=1060),chu("Bình luận năm sinh nhé","BVP-Bold",58,KEM),chu("Zalo 0348 978 862","BVP-Bold",78,(40,16,10,255),bg=VANG,r=24),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",48,KEM),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",36,(214,200,176,255),w=1000)]
LO=.95  # giây lộ mặt sau khi vào cảnh
def canhhinh(c,t):
    a,b=T[c];u=(t-a)/max(.1,b-a);z=1.0+.09*u
    if c in C:
        s=ease((t-a-LO)/.7);f=nen(G[c],z+.12*(1-s)) if s>0 else nen(MO[c],1.12)
        if 0<s<1:f=cv2.addWeighted(f,s,nen(MO[c],1.12),1-s,0)
        al=1-ease((t-a-LO)/.45)
        if al>0:
            blit(f,VC,W/2-VC.shape[1]/2,270,al,1+.25*(1-al),-40*(t-a)-(1-al)*60);blit(f,HOI,W/2-HOI.shape[1]/2,600-HOI.shape[0]/2,al)
        en=ease((t-a)/.3);giua(f,O[c][0],1085,en)
        q=t-a-LO
        if q>0:giua(f,O[c][1],1180,ease(q/.2),.75+.25*back(q/.4) if q<.4 else 1);giua(f,O[c][2],1390,ease((q-.25)/.3))
        i=N.index(c);sg=seg[i];q=t-(sg['a']+(sg['b']-sg['a'])*.45)
        if q>0:giua(f,O[c][3],1490,ease(q/.15),.75+.25*back(q/.35) if q<.35 else 1)
        return f
    f=nen(G[c],z)
    if c=="mo":giua(f,t1,1080);giua(f,t2,1275);giua(f,t3,1430,ease((t-1.0)/.3))
    elif c=="dan":giua(f,d1,1160,ease((t-a-.2)/.5))
    else:
        for i,(o,y) in enumerate(zip(kt,(1040,1180,1300,1450,1530))):giua(f,o,y,ease((t-a-.1-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.35
        if q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    f=bui(f,t)
    if not(c in C and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.5,T["h3"][0]+.7,T["h3"][0]+1.2,T["h3"][1]-.4,T["h2"][0]+.7,T["h2"][1]-.4,T["h1"][0]+.6,T["h1"][1]-.4,T["dan"][1]-.4,D-2,D-4.8]);print(D,T);sys.exit()
    n=Nhac(D,71);n.nen([(38,45,50,57),(41,48,53,60),(36,43,48,55),(38,45,50,53)],[62,65,67,69,72,74,77],beat=(0,2.0,3.6,5.2),step=6.8,br=.7)
    for c in C:n.ting(T[c][0]+LO,74,.10);n.ting(T[c][0]+LO+.18,81,.07)
    n.ting(T["dan"][0]+.3,69);n.ting(T["ket"][0]+.2,74);n.tron(v,"am_tv3.wav");xuat(k,frame,D,"am_tv3.wav",crf=22);print(D)
