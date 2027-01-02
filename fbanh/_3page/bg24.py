from khung31 import *
k="bg24";v,seg,D=giong(k,g1=.6,g2=.6,extra={5:.8,7:.8,8:.95,9:.9,10:.9,12:.95,14:.95},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
TR_=Tranh31.__new__(Tranh31);TR_.G=giay_nen("a31/b7.png")
def dem(im,cao=1560,fa=130):
    h,w=im.shape[:2];g=np.vstack([TR_.G[1300:1500]]*8);g=np.hstack([g,g[:,::-1]])[:cao,:w].copy();z=cv2.resize(np.random.default_rng(6).random((3,12)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((h-np.arange(h)[:,None]-z*70)/fa,0,1);a=(a*a*(3-2*a))[:,:,None];g[:h]=(im*a+g[:h]*(1-a)).astype(np.uint8);return g
TR_.I={i:cv2.imread(f"a31/v{i}.png") for i in range(1,11)};TR_.I={i:(dem(x) if x.shape[0]<1200 else x) for i,x in TR_.I.items()}
M=May(TR_.I[1],(500,600));UH=int(760*M.h/M.w);VANG=(176,116,10,255);XL=(34,140,84,255);LAM=(40,92,150,255)
R_=np.random.default_rng(8);X=np.linspace(0,1,60);Y=.16+.05*np.sin(X*9)+np.cumsum(R_.normal(0,.012,60))*.5;Y=Y+.62*np.clip((X-.45)/.55,0,1)**1.25;Y=np.clip(Y,.05,.95)
def gia(p,toi=0,nhan_="Cập nhật sáng nay"):
    im=Image.new("RGB",(760,UH),(255,252,244));d=ImageDraw.Draw(im);d.text((380,190),"Giá vàng",font=F("BVP-Bold",84),fill=(150,98,8),anchor="mm");d.text((380,285),nhan_,font=F("BVP-Medium",44),fill=(130,124,112),anchor="mm")
    y1=1120;y0=480
    for i in range(5):d.line((50,y0+(y1-y0)*i/4,710,y0+(y1-y0)*i/4),fill=(234,226,206),width=3)
    n=max(2,int(60*min(1,p)));P=[(60+640*X[i],y1-(y1-y0)*Y[i]) for i in range(n)];d.polygon(P+[(P[-1][0],y1),(P[0][0],y1)],fill=(252,232,178));d.line(P,fill=(206,142,20),width=11,joint="curve")
    xb=60+640*.45;jb=int(.45*59);yb=y1-(y1-y0)*Y[jb]
    if p>.45:
        d.line((xb,y0,xb,y1),fill=(120,112,100),width=4);d.ellipse((xb-17,yb-17,xb+17,yb+17),fill=(90,84,74));d.rounded_rectangle((xb-165,y0-66,xb+125,y0+6),24,fill=(90,84,74));d.text((xb-20,y0-30),"Anh bán",font=F("BVP-Bold",46),fill="white",anchor="mm")
    a,b=P[-1];d.ellipse((a-19,b-19,a+19,b+19),fill=(206,40,34))
    d.text((xb-20,y1+48),"hôm qua",font=F("BVP-Medium",42),fill=(120,112,100),anchor="mm");d.text((632,y1+48),"hôm nay",font=F("BVP-Medium",42),fill=(120,112,100),anchor="mm")
    return (np.asarray(im)[:,:,::-1]*(1-toi)+np.array([22,18,16])*toi).astype(np.uint8)
DEM_=May(TR_.I[1],(500,600));DEM_.im=np.clip(TR_.I[1]*np.array([.62,.46,.40]),0,255).astype(np.uint8)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z3=fr(3,.42);z7=fr(7,.36);z13=fr(13,.50)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a);u=ease(q)
    if c=="mo":return TR_.tam(M.dan(gia(.35+.65*ease((t-.2)/2.2))),40+110*u,90+60*u,880-170*u)
    if c=="tinh":return di(2,(330,0,953),(470,0,760),q)
    if c=="may":return di(3,(300,0,953),(390,30,800),q)
    if c=="keu":
        if t<z3:return di(2,(560,0,640),(590,0,580),(t-a)/(z3-a))
        return noi(di(4,(60,0,953),(150,0,800),(t-z3)/(b-z3)),di(2,(560,0,640),(590,0,580),1),t,z3)
    if c=="to":return di(4,(360,0,953),(880,230,560),q)
    if c=="hop":return di(5,(150,0,1060),(330,60,700),q)
    if c=="tra":return di(6,(0,20,953),(20,100,820),q)
    if c=="nho":
        if t<z7:return di(6,(780,0,668),(800,0,620),(t-a)/(z7-a))
        return noi(di(6,(0,140,700),(40,170,600),(t-z7)/(b-z7)),di(6,(780,0,668),(800,0,620),1),t,z7)
    if c=="lang":return di(7,(160,0,953),(320,40,760),q)
    if c=="khuyen":return nho(di(8,(480,0,953),(330,330,640),(t-a-1)/(b-a-1.4)),TR_.G)
    if c=="deo":return di(9,(748,140,700),(495,0,953),q)
    if c=="khe":return di(9,(60,0,953),(130,0,820),q)
    if c=="mua":return di(10,(130,100,700),(150,0,1100),q)
    if c=="tat":f=TR_.tam(DEM_.dan(gia(1,ease((t-z13)/.5)*.97,"Cập nhật tối nay")),60+20*u,100+20*u,860-40*u);return f
    return di(10,(200,0,1150),(190,0,980),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":
        if t<fr(0,.8):giua(f,vien("Vừa bán hôm qua...",70,NAU),y)
        else:pop(f,vien("Giá lại lên!",80,DOB),y,t,fr(0,.8))
    if c=="tinh":pop(f,vien("Hụt 2.000.000 đ",80,DOB),y,t,fr(1,.72))
    if c=="may":pop(f,vien("Mẹ nặng tai 6 năm",70,NAU),y,t,fr(2,.62))
    if c=="keu":
        if t<z3:pop(f,bong("Tiếc thật!",66),y,t,fr(3,.2))
        else:pop(f,bong("Tiếc đứt cả ruột!",66),y,t,fr(3,.72))
    if c=="to":giua(f,song(t,1.25,col=DOB),y)
    if c=="hop":pop(f,vien("Mẹ tháo máy ra rồi",68,NAU),y,t,fr(5,.5))
    if c=="tra":pop(f,bong("Mẹ nghe kém quen rồi.",60,False),y,t,fr(6,.45))
    if c=="nho" and t>z7:pop(f,bong("Cả ngày nay, mẹ nghe con tiếc.",54,False),y,t,z7+.35)
    if c=="lang":pop(f,vien("Chỉ nghe con kêu lỗ",68,DOB),y,t,fr(8,.66))
    if c=="khuyen":pop(f,vien("Mẹ chưa từng kêu tiếc",66,VANG),y,t,fr(9,.66))
    if c=="khe":pop(f,bong("Mẹ ơi, con không lỗ đâu.",60),y,t,fr(11,.5))
    if c=="mua" and t>fr(12,.3):giua(f,song(t,.55,col=LAM),y)
    if c=="tat" and t>z13:pop(f,vien("Không xem giá nữa",68,XL),y,t,z13+.3)
    if c=="ket":ket(f,t,A[14]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.6,B[0],A[1]+.5,B[1],B[2],z3-.1,z3+.5,B[3],A[4]+.5,B[4],B[5],B[6],z7-.1,B[7],B[8],A[9]+.6,B[9],A[10]+.5,B[10],B[11],A[12]+.5,B[12],z13-.1,B[13],A[14]+1.5,D-1]);print(D,T);sys.exit()
    n=Nhac(D,61);n.nen([(41,48,53,56),(44,51,56,60),(39,46,51,55),(43,50,55,58)],[68,72,75,77,80],beat=(0,1.8,3.5),step=6.6,br=.86)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for i in range(8):n.ting(.3+i*.24,74+i,.018)
    for z in(fr(0,.8),fr(1,.72),fr(2,.62),fr(3,.72),fr(5,.5),fr(6,.45),z7+.35,fr(8,.66),fr(9,.66),fr(11,.5)):n.ting(z,84,.04)
    n.moi(T["keu"][0]+(z3-T["keu"][0]),B[4],700,3800,.007);n.moi(T["mua"][0],D,700,4200,.014);n.cop(z13,.1);n.ting(A[14],76,.05);n.tron(v,"am_bg24.wav");xuat(k,frame,D,"am_bg24.wav");print(D)
