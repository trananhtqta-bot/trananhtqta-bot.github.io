from lib import *
# Của chìm: đất cắt lớp, con giáp đứng trên mặt đất, dưới chân có chum sành, tiền rơi xuống đầy dần
K="/home/claude/v/kho/";k="tv8";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
NAU=(74,34,18,255);KEM=(255,247,228,255);VANG=(255,206,70,255);DO=(196,48,32,255);LAM=(12,74,104,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/mui_de.png",h2="con_giap/suu_trau.png",h1="con_giap/ty_ran.png")
G={c:png(p,520) for c,p in P.items()};NHO={c:png(p,300) for c,p in P.items()}
def bong(o):b=o.copy();b[...,:3]=(92,66,34);return b
BO={c:bong(G[c]) for c in G};BN={c:bong(NHO[c]) for c in G}
GY=1040   # mặt đất
# ---- nền: trời xanh, đồi, nhà, các lớp đất
s=2;im=Image.new("RGBA",(W*s,H*s),(176,224,244,255));q=ImageDraw.Draw(im)
for i in range(0,GY,8):
    u=i/GY;q.rectangle((0,i*s,W*s,(i+8)*s),fill=(int(150+88*u),int(212+32*u),int(240+4*u),255))
def lop(y,amp,ph,col,buoc=.008):q.polygon([(x*s,(y+amp*math.sin(x*buoc+ph)+amp*.4*math.sin(x*buoc*2.7+ph*2))*s) for x in range(0,W+20,10)]+[(W*s,H*s),(0,H*s)],fill=col)
lop(900,40,1,(150,206,170,255),.006);lop(970,30,3.4,(116,186,132,255),.007)
lop(GY,5,0,(74,142,66,255),.02);lop(GY+34,7,1,(134,78,42,255),.015);lop(1190,16,2.2,(166,100,56,255));lop(1390,18,4,(142,80,46,255));lop(1590,14,.6,(108,58,36,255))
R=np.random.default_rng(3)
for _ in range(60):
    x,y,z=R.uniform(0,W),R.uniform(1110,1900),R.uniform(7,20);q.ellipse([(x-z)*s,(y-z*.65)*s,(x+z)*s,(y+z*.65)*s],fill=((196,140,92,255),(92,50,32,255),(182,122,80,255))[int(R.integers(0,3))])
for x in range(6,W,22):
    h=R.uniform(12,26);q.polygon([((x-6)*s,(GY+8)*s),((x+R.uniform(-6,6))*s,(GY-h)*s),((x+6)*s,(GY+8)*s)],fill=(86,158,72,255))
NEN=np_rgba(im.resize((W,H),Image.LANCZOS))[...,:3].copy()
def may(w):
    im=Image.new("RGBA",(w*2,w),(0,0,0,0));q=ImageDraw.Draw(im)
    for x,y,r in((.45,.6,.24),(.85,.45,.36),(1.25,.5,.3),(1.6,.65,.2)):q.ellipse(((x-r)*w,(y-r)*w,(x+r)*w,(y+r)*w),fill=(255,255,255,235))
    q.rounded_rectangle((.3*w,.6*w,1.75*w,.86*w),int(.13*w),fill=(255,255,255,235));return np_rgba(im.resize((w,w//2),Image.LANCZOS))
M1,M2=may(230),may(160)
def chum(w):   # chum sành cắt đôi, nhìn thấy bên trong; trả về hình sau và viền trước
    h=int(w*.98);s=3;U=np.linspace(0,1,70)
    r=lambda u:.27+.23*math.sin(math.pi*min(1,max(0,(u*1.02))**.85))**.8 if u<.93 else .27+.23*math.sin(math.pi*(.93*1.02)**.85)**.8-(u-.93)*.6
    def ve(col,ng,wd=0):
        im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);p=[((.5+(r(u)-ng))*w*s,(.07+(.90-ng)*u)*h*s) for u in U];p2=[(w*s-x,y) for x,y in p[::-1]]
        q.polygon(p+p2,fill=col);return im
    ng=ve((150,70,40,255),0);sg=ve((178,92,54,255),.014);tr=ve((52,24,18,255),.05);ng.alpha_composite(sg);ng.alpha_composite(tr);q=ImageDraw.Draw(ng)
    a=ng.resize((w,h),Image.LANCZOS);mk=np.asarray(tr.resize((w,h),Image.LANCZOS))[...,3].copy();mk[:int(.07*h)]=0
    m=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(m)
    for x in(.17,.72):q.rounded_rectangle((x*w*s,.03*h*s,(x+.11)*w*s,.12*h*s),int(.03*w*s),fill=(196,106,62,255))
    return np_rgba(a),mk,np_rgba(m.resize((w,h),Image.LANCZOS))
def xu(z):
    s=4;im=Image.new("RGBA",(z*s,z*s),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((s,s,z*s-s,z*s-s),fill=(186,112,14,255));q.ellipse((z*.07*s,z*.05*s,z*.93*s,z*.91*s),fill=(255,206,64,255));q.ellipse((z*.19*s,z*.17*s,z*.81*s,z*.79*s),outline=(214,140,22,255),width=int(z*.05*s));b=z*.13*s;c=z*.48*s;q.rectangle((c-b,c-b,c+b,c+b),fill=(150,84,12,255));return np_rgba(im.resize((z,z),Image.LANCZOS))
class Chum:
    def __init__(s,w,z,seed=1):
        s.w=w;s.im,s.mk,s.mieng=chum(w);s.h=s.im.shape[0];s.xu=xu(z);s.z=z;r=np.random.default_rng(seed);s.p=[]
        y=s.h*.97-z*.8
        while y>s.h*.16:
            o=np.where(s.mk[int(min(s.h-1,y+z*.5))]>120)[0]
            if len(o)>z:
                for x in np.arange(o[0]-z*.1,o[-1]-z*.85,z*.62).tolist()+[o[-1]-z*.92]:s.p.append((x+r.uniform(-6,6),y+r.uniform(-7,7)))
            y-=z*.40
        # trong mỗi hàng trộn thứ tự
        s.n=len(s.p)
    def ve(s,f,cx,y,u,t):   # u 0..1 mức đầy
        x0=int(cx-s.w/2);y=int(y);cv2.rectangle(f,(int(cx-s.w*.17),GY+14),(int(cx+s.w*.17),y+int(s.h*.12)),(18,26,56),-1)
        blit(f,s.im,x0,y);n=int(s.n*u)
        lay=np.zeros((s.h,s.w,4),np.uint8);
        for a,b in s.p[:n]:blit4(lay,s.xu,a,b)
        lay[...,3]=np.minimum(lay[...,3],s.mk);blit(f,lay,x0,y)
        if 0<u<1:
            tg=s.p[min(n,s.n-1)][1]+y;y0=GY-10
            for j in range(4):
                p=(t*1.7+j/4)%1;yy=y0+(tg-y0)*p*p;blit(f,s.xu,cx-s.z/2+s.w*.06*math.sin(j*2.4),yy)
        blit(f,s.mieng,x0,y)
def blit4(d,o,x,y):
    x,y=int(x),int(y);h,w=o.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(d.shape[1],x+w),min(d.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    p=o[y0-y:y1-y,x0-x:x1-x];m=p[...,3]>110;d[y0:y1,x0:x1][m]=p[m]
CL=Chum(430,80,2);CN=Chum(270,54,5)
def giua(f,o,y,al=1,sc=1,x=W/2,rot=0):blit(f,o,x-o.shape[1]/2,y,al,sc,rot)
C={"h3":("HẠNG 3","Tuổi Mùi","1967 · 1979 · 1991 · 2003","Có việc là có ngay"),"h2":("HẠNG 2","Tuổi Sửu","1961 · 1973 · 1985 · 1997","Mua lớn, trả một lần"),"h1":("HẠNG 1","Tuổi Tỵ","1965 · 1977 · 1989 · 2001","Kín tiếng nhất nhà")}
O={c:(chu(a,"BVP-Bold",58,KEM,bg=DO,r=16,px=36,py=8),chu(b,"BVP-Bold",150,NAU,w=1060,st=8,sc=KEM),chu(d,"BVP-Bold",50,KEM,bg=LAM,r=16,px=28,py=8),chu(e,"BVP-Bold",60,NAU,bg=VANG,r=18,px=38,py=12)) for c,(a,b,d,e) in C.items()}
t0=chu("3 CON GIÁP","BVP-Bold",74,KEM,bg=DO,r=18,px=42,py=10);t1=chu("Nhìn giản dị","BVP-Bold",128,NAU,w=1070,st=8,sc=KEM);t2=chu("mà lắm của chìm","BVP-Bold",112,DO,w=1070,st=9,sc=KEM)
HOI=chu("?","BVP-Bold",280,KEM);HN=chu("?","BVP-Bold",150,KEM)
d1=chu("Để dành,\nkhông để khoe","BVP-Bold",112,NAU,w=1050,lh=1.2,st=8,sc=KEM)
kt=[chu("Nhà bạn có ai\ngiống thế này không?","BVP-Bold",92,NAU,w=1070,lh=1.2,st=8,sc=KEM),chu("Zalo 0348 978 862","BVP-Bold",80,NAU,bg=VANG,r=20),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",46,KEM,bg=NAU,r=14,px=26,py=8),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",34,KEM,w=1000,bg=NAU,r=14,px=24,py=8)]
sub=Sub(seg,KEM,VANG,(48,20,12,255),fn="BVP-Bold",size=54,y=1762,w=930)
BOA=png("gia_dinh/bo.png",520)
LO=.95
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();r=q-LO
    blit(f,M1,(t*14+640)%(W+300)-240,430);blit(f,M2,(t*9+90)%(W+300)-240,560)
    if c in C:
        g=G[c];y=GY+22-g.shape[0];u=ease((t-fr(c,.42))/(fr(c,.97)-fr(c,.42)))
        CL.ve(f,540,1098,u,t)
        if r<0:giua(f,BO[c],y);giua(f,HOI,y+g.shape[0]*.52-HOI.shape[0]/2)
        else:giua(f,g,y+(-10*abs(math.sin(t*5)) if 0<u<1 else 0),1,.8+.2*back(r/.45) if r<.45 else 1)
        giua(f,O[c][0],84,ease(q/.25))
        if r>0:giua(f,O[c][1],162,ease(r/.2),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],376,ease((r-.25)/.3))
        z=t-fr(c,.72)
        if z>0:giua(f,O[c][3],1542,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        for i,h in enumerate(("h3","h1","h2")):
            X=(190,540,890)[i];CN.ve(f,X,1210+(0,90,30)[i],min(1,.25+t*.24),t+i*.3);o=BN[h];giua(f,o,GY+18-o.shape[0],1,1,X);giua(f,HN,GY-o.shape[0]*.45-HN.shape[0]/2,1,1,X)
        giua(f,t0,90);giua(f,t1,215);giua(f,t2,385)
    elif c=="dan":
        CL.ve(f,540,1098,1,t);giua(f,BOA,GY+22-BOA.shape[0]);giua(f,d1,120,ease((q-.1)/.4))
    else:
        for i,h in enumerate(("h3","h1","h2")):
            X=(190,540,890)[i];CN.ve(f,X,1100,1,t);o=NHO[h];giua(f,o,GY+18-o.shape[0]-8*abs(math.sin(t*2.4+i)),1,1,X)
        giua(f,kt[0],130,ease(q/.3))
        for o,y,i in zip(kt[1:],(1400,1558,1650),range(3)):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.36
        if q<1:g=canhhinh(N[i-1],T[c][0]-.001);y=int(H*ease(q));f=np.vstack([g[y:],f[:y]]) if y else g
    if not(c in C and t<T[c][0]+LO+.1) and not(c=="ket" and 0):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.4,T["h3"][0]+.7,T["h3"][0]+3,T["h3"][1]-.5,T["h2"][0]+3,T["h2"][1]-.5,T["h1"][0]+.7,T["h1"][0]+3.4,T["h1"][1]-.4,T["dan"][0]+1.2,T["dan"][1]-.5,D-3.8,D-.5]);print(D);sys.exit()
    n=Nhac(D,127);n.nen([(43,55,59,62),(48,55,60,64),(40,52,55,59),(45,57,60,64)],[67,71,74,76,79,83],beat=(0,.75,1.5,2.6,3.4),step=4.8,br=1)
    for c in C:
        n.ting(T[c][0]+LO,79,.08);n.ting(T[c][0]+LO+.15,83,.05);x0,x1=fr(c,.42),fr(c,.97)
        for j in np.arange(x0+.2,x1,.17):n.ting(j,93+int(n.R.integers(0,5)),.022)
        n.cop(fr(c,.72)+.05,.10)
    n.ting(T["ket"][0]+.2,79);n.tron(v,"am_tv8.wav");xuat(k,frame,D,"am_tv8.wav",crf=22);print(D)
