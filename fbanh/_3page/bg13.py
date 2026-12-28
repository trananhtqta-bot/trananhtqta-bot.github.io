from khung30 import *
_s={}
k="bg13";v,seg,D=giong(k,g1=.65,g2=.5,extra={3:.8,6:.9,7:1.0,8:.8,9:1.1},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh30('a')
fr=lambda i,p:A[i]+(B[i]-A[i])*p
XD=(26,104,214);NEN=(238,236,228)
DUONG=[[(230,900),(230,640),(120,520),(120,330)],[(230,900),(230,640),(360,540),(360,330)],[(230,900),(230,560),(230,330)]]
def noi_diem(P,q):
    L=[math.dist(a,b) for a,b in zip(P,P[1:])];z=sum(L)*q;o=[P[0]]
    for a,b,l in zip(P,P[1:],L):
        if z<=0:break
        u=min(1,z/l);o.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u));z-=l
    return o
def banmap(kieu,q,t=0):
    """màn hình bản đồ 460x980; kieu 'di' chỉ đường, 'tim' đang tìm lại đường (q>.55 hiện đường mới)"""
    im=Image.new("RGB",(460,980),NEN);d=ImageDraw.Draw(im)
    d.rectangle((0,700,150,980),fill=(206,230,198));d.rectangle((300,200,460,470),fill=(206,230,198));d.ellipse((-60,560,90,680),fill=(176,212,238));d.ellipse((330,760,520,900),fill=(176,212,238))
    for P in DUONG+[[(0,640),(460,640)],[(0,430),(460,430)],[(120,330),(120,150)],[(360,330),(360,150)],[(230,330),(230,150)]]:d.line(P,fill=(206,202,192),width=40,joint="curve");d.line(P,fill="white",width=32,joint="curve")
    P=DUONG[1]
    if kieu=="di":d.line(P,fill=XD,width=20,joint="curve");x,y=230,790
    else:
        d.line(P,fill=(170,172,178),width=18,joint="curve")
        for a in range(0,60,24):d.line((230+a*0,900-a,230,900-a-12),fill=(170,172,178),width=18)
        if q>.5:d.line(noi_diem([(120,430),(120,330),(230,330) if 0 else (120,250)] if 0 else [(120,520),(120,430),(360,430),(360,330)],ease((q-.5)/.35)),fill=XD,width=20,joint="curve")
        x,y=120,520
    ex,ey=360,320;d.ellipse((ex-26,ey-70,ex+26,ey-18),fill=(214,52,40));d.polygon([(ex-22,ey-34),(ex+22,ey-34),(ex,ey+4)],fill=(214,52,40));d.ellipse((ex-10,ey-54,ex+10,ey-34),fill="white")
    r=34+5*math.sin(t*4);d.ellipse((x-r,y-r,x+r,y+r),fill=(170,204,246));d.polygon([(x,y-26),(x+19,y+20),(x,y+9),(x-19,y+20)],fill=XD)
    if kieu=="di":
        d.rectangle((0,0,460,190),fill=(22,122,74));d.line([(70,145),(70,95),(118,95)],fill="white",width=14,joint="curve");d.polygon([(112,66),(150,95),(112,124)],fill="white");d.text((185,74),"200 m",font=F("BVP-Bold",54),fill="white",anchor="lm");d.text((185,132),"Rẽ phải",font=F("BVP-Bold",42),fill="white",anchor="lm")
    else:
        d.rectangle((0,0,460,190),fill=XD);d.text((250,74),"Đang tìm",font=F("BVP-Bold",50),fill="white",anchor="mm");d.text((250,132),"lại đường…",font=F("BVP-Bold",50),fill="white",anchor="mm");a=t*320%360;d.arc((28,68,86,126),a,a+270,fill="white",width=10)
    d.rounded_rectangle((20,890,440,960),20,fill="white");d.text((230,925),"Về nhà ông bà",font=F("BVP-Bold",38),fill=(40,40,44),anchor="mm")
    return np.asarray(im)[:,:,::-1].copy()
def mat(n,p,thr):
    im=TR_.I[n];m=(im.min(2)>thr).astype(np.uint8);_,l,s,_2=cv2.connectedComponentsWithStats(m);c=max(cv2.findContours((l==l[p[1],p[0]]).astype(np.uint8),0,2)[0],key=cv2.contourArea);o=np.zeros_like(m);cv2.drawContours(o,[c],-1,1,-1);return cv2.GaussianBlur(cv2.dilate(o,np.ones((3,3),np.uint8)).astype('float32'),(0,0),.8)[:,:,None]
QM={2:([(473,182),(705,193),(652,679),(421,662)],mat(2,(560,400),225)),4:([(493,349),(532,351),(519,419),(479,416)],None),7:([(552,527),(610,541),(533,655),(466,637)],mat(7,(540,590),225)),8:([(388,376),(442,386),(384,503),(328,490)],mat(8,(385,440),225))}
def man(n,kieu,q=0,t=0):
    """ảnh n, màn hình điện thoại đã có bản đồ"""
    Q,m=QM[n];M=cv2.getPerspectiveTransform(np.float32([[0,0],[460,0],[460,980],[0,980]]),np.float32(Q));s=cv2.warpPerspective(banmap(kieu,q,t),M,(1024,1536),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if m is None:m=np.zeros((1536,1024),np.float32);cv2.fillPoly(m,[np.int32(Q)],1);m=cv2.GaussianBlur(m,(0,0),.7)[:,:,None]
    return (TR_.I[n]*(1-m)+s*m).astype(np.uint8)
TINH={n:man(n,"di") for n in(4,7,8)}
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
XV=(26,104,214,255)
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":return TR_.ve(1,L(0,20),L(0,110),L(1024,800))[0]
    if c=="gan":return TR_.tam(man(2,"di",0,t),L(0,130),L(0,110),L(1024,820))
    if c=="im":return TR_.ve(3,L(120,0),L(0,0),L(900,820))[0]
    if c=="sai1":return TR_.tam(TINH[4],L(200,0),L(120,0),L(800,1024))
    if c=="sai2":return TR_.tam(man(2,"tim",(t-a-.6)/(b-a),t),L(200,300),L(90,130),L(760,560))
    if c=="sai3":return TR_.ve(5,L(0,190),L(0,70),L(1024,640))[0]
    if c=="vo":return TR_.ve(6,L(0,0),L(0,30),L(1024,860))[0]
    if c=="dung":
        if t<fr(7,.42):u=ease((t-a)/(fr(7,.42)-a));return TR_.tam(TINH[7],560-30*u,0,440+20*u)
        u=ease((t-fr(7,.42))/(b-fr(7,.42)));f=TR_.ve(1,20+10*u,110+20*u,820-80*u)[0];g=cv2.cvtColor(cv2.cvtColor(f[:HC],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f[:HC]=np.clip((f[:HC]*.35+g*np.array([.52,.62,.70])),0,255).astype(np.uint8);f[HC-230:HC]=(f[HC-230:HC]*(1-R_)+TR_.G[HC-230:HC]*R_).astype(np.uint8);return f
    if c=="dua":return TR_.tam(TINH[7],L(0,90),L(0,0),L(1024,900))
    q=ease((t-a)/7);return TR_.tam(TINH[8],0,L(40,0),L(860,1024))
R_=(np.linspace(0,1,230)**1.2)[:,None,None]
def bang():
    if "bang" not in _s:
        im=Image.new("RGBA",(960,236),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,10,958,234),36,fill=(90,60,30,60));d.rounded_rectangle((2,2,950,226),36,fill=(255,255,255,252));d.line((40,114,912,114),fill=(224,218,210,255),width=3)
        for y,l,r,c in((60,"Vợ nhầm 1 lần","bị gắt",DOB),(170,"Anh nhầm 3 lần","không ai trách",(30,120,78,255))):d.text((44,y),l,font=F("BVP-Medium",50),fill=DEN,anchor="lm");d.text((908,y),r,font=F("BVP-Bold",50),fill=c,anchor="rm")
        _s["bang"]=np_rgba(im)
    return _s["bang"]
TEN=chu("Cái máy không biết mắng","Lora",80,DO,w=1040)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":giua(f,TEN,y)
    for i,n in((3,"sai1"),(4,"sai2"),(5,"sai3")):
        if c==n:pop(f,vien(f"Anh rẽ nhầm: lần {i-2}",58,DOB),y-62,t,a+.2);pop(f,vien("Đang tìm lại đường…",54,(255,255,255,255),XV,icon="loa"),y+66,t,fr(i,[0,0,0,.6,.72,.5][i]))
    if c=="dung" and t>fr(7,.42):pop(f,bang(),y,t,fr(7,.45))
    if c=="ket":ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,A[0]+3,A[1]+.6,B[1],A[2]+1,A[3]+.6,B[3],A[4]+1,fr(4,.75),B[4],A[5]+3,A[6]+2,A[7]+1,A[7]+3.6,A[8]+2,A[9]+1,A[9]+5]);print(D,T);sys.exit()
    n=Nhac(D,61);n.nen([(43,50,55,59),(40,47,52,55),(48,52,55,60),(45,50,54,57)],[71,74,76,79,83],beat=(0,1.6,3.3,4.9),step=6.4,br=.85)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for i,p in((3,.6),(4,.72),(5,.5)):n.ting(fr(i,p),86,.05);n.ting(fr(i,p)+.16,91,.045)
    n.cop(fr(1,.45),.10);n.cop(fr(7,.45),.08);n.ting(A[9],76,.05);n.tron(v,"am_bg13.wav");xuat(k,frame,D,"am_bg13.wav");print(D)
