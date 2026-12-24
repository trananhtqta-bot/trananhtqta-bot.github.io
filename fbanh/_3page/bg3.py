from lib import *
k="bg3";v,seg,D=giong(k,g1=.85,g2=.45,extra={1:.7,4:.55,6:.9,8:1.1,10:1.0},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
S0=1080/941
def ld(i):return cv2.resize(cv2.imread(f"a25/q{i}.png"),(W,H),interpolation=cv2.INTER_CUBIC)
Q={i:ld(i) for i in (1,3,4,5,6)}
# ảnh 2: bỏ phần con gái vẽ thừa, lấy cân và ông chủ
r=cv2.imread("a25/q2.png");p=r[:,379:399];r[560:800,339:379]=np.hstack([p[:,::-1],p])[560:800][:,::-1];r[560:800,339:379]=cv2.GaussianBlur(r[560:800,339:379],(0,0),2)
z2=1080/600;c2=cv2.resize(r[130:1070,341:941],(W,1692),interpolation=cv2.INTER_CUBIC);p=Q[3][1420:];g=np.vstack([p,p[::-1],p,p[::-1]])[:H].copy()
m=np.clip((1690-np.arange(1692))/200,0,1)[:,None,None];g[:1692]=(c2*m+g[:1692]*(1-m)).astype(np.uint8);Q[2]=g
PP=np.vstack([p,p[::-1],p,p[::-1]])[:H].copy();MP=np.clip((1420-np.arange(1270,H))/150,0,1)[:,None,None]
C={2:((546-341)*z2,(647-130)*z2,112*z2),3:(468*S0,629*S0,236*S0),6:(471*S0,589*S0,146*S0)}
NAU=(74,44,24,255);DO=(172,40,28,255)
def mat(rr):  # mặt cân vẽ sẵn
    n=int(rr*2)+4;im=Image.new("RGBA",(n*3,n*3),(0,0,0,0));d=ImageDraw.Draw(im);c=n*1.5;R=rr*3
    for i in range(41):
        a=math.radians(-130+260*i/40);x,y=math.sin(a),-math.cos(a);L=.13 if i%10==0 else .09 if i%5==0 else .055;d.line((c+x*R*.90,c+y*R*.90,c+x*R*(.90-L),c+y*R*(.90-L)),fill=(150,40,30,255) if i>=35 else NAU,width=int(R*(.022 if i%5==0 else .011)))
    f=ImageFont.truetype("f/BVP-SemiBold.ttf",int(R*.13));d.text((c-R*.47,c+R*.70),"nhẹ",font=f,fill=NAU,anchor="mm");d.text((c+R*.45,c+R*.70),"nặng",font=f,fill=(150,40,30,255),anchor="mm")
    return np_rgba(im.resize((n,n),Image.LANCZOS))
MT={i:mat(C[i][2]) for i in C}
def can(i,val):
    f=Q[i].copy();x,y,R=C[i];o=MT[i];blit(f,o,x-o.shape[1]/2,y-o.shape[0]/2)
    a=math.radians(-130+260*val);u=np.array([math.sin(a),-math.cos(a)]);n=np.array([-u[1],u[0]]);c=np.array([x,y])
    P=lambda *q:(np.array(q)*16).astype(np.int32)
    s=np.array([R*.02,R*.03]);cv2.fillPoly(f,[P(c+u*R*.76+s,c+n*R*.045+s,c-u*R*.2+s,c-n*R*.045+s)],(170,190,205),cv2.LINE_AA,4)
    cv2.fillPoly(f,[P(c+u*R*.76,c+n*R*.045,c-u*R*.2,c-n*R*.045)],(28,40,172),cv2.LINE_AA,4);cv2.circle(f,tuple(P(*c)),int(R*.075*16),(24,70,120),-1,cv2.LINE_AA,4);cv2.circle(f,tuple(P(*c)),int(R*.04*16),(120,190,230),-1,cv2.LINE_AA,4);return f
run=lambda t:.004*math.sin(t*23)*math.exp(-((t%3.1)*1.6))
R0=np.random.default_rng(3);tx,ty,tv,ts=R0.uniform(0,W,70),R0.uniform(0,1300,70),R0.uniform(60,130,70),R0.uniform(2,5.5,70)
def tuyet(f,t):
    o=f.copy()
    for x,y,vv,s in zip(tx,ty,tv,ts):
        yy=(y+vv*t)%1300;al=min(1,(1300-yy)/300);cv2.circle(o,(int((x+18*math.sin(t*.8+y))*16),int(yy*16)),int(s*16*al)+8,(250,252,255),-1,cv2.LINE_AA,4)
    return cv2.addWeighted(o,.8,f,.2,0)
TK=T["trang"];K0=TK[0]+(B[8]-A[8])*.55+.35;K1=T["ket"][0]+.5
yy=np.arange(H)[:,None,None];AM=np.broadcast_to((np.clip((1250-yy)/300,0,1)*np.array([10,38,60])).astype(np.uint8),(H,W,3)).copy()
r1=cv2.imread("a25/q4.png");r2=cv2.imread("a25/q1.png");QG=Q[3].copy();QG[:900]=cv2.flip(Q[3][1020:],0)[:900];QG[900:1200]=Q[3][1250:1550]
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a))
    if c=="cho":return cam(Q[4],1.0+.16*q,.40,.36)
    if c=="pho":
        f=QG.copy();y=int(610*back((t-a)/.45))
        f[40:640,30:1050]=cam(r1[330:930],1.0+.04*q,.4,.5,1020,600)
        o=cam(r2[200:900],1.0+.08*q,.55,.45,1020,600)
        h=min(600,max(0,y))
        if h>2:f[660:660+h,30:1050]=o[:h]
        return f
    if c=="tiem":u=ease((t-A[2]-(B[2]-A[2])*.55)/1.2);f=cam(can(2,.03+run(t)),1+.4*u,.5-.14*u,.36+.185*u);f[1270:]=(f[1270:]*MP+PP[1270:]*(1-MP)).astype(np.uint8);return f
    if c=="hoi":return cam(can(3,.02+run(t)),1.0+.07*q,.47,.4)
    if c=="choi":return cam(Q[5],1.12-.12*q,.45,.38)
    if c=="trang" or t<A[10]-.3:
        u=ease((t-K0)/(K1-K0));f=can(6,.97*u+run(t)*(1+u))
        if u<1:f=cv2.multiply(f,np.broadcast_to((255*(1-.25*(1-u)*np.clip((1230-yy)/200,0,1))).astype(np.uint8),(H,W,3)).copy(),scale=1/255)
        f=cv2.scaleAdd(AM,u*(.8+.12*math.sin(t*2.4)),f);return cam(f,1.0+.14*ease((t-TK[0])/(TK[1]-TK[0]+3)),.48,.34)
    return cam(Q[5],1.0+.05*ease((t-A[10])/5),.45,.4)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1500,w=940)
sub.c[-1]["b"]=D
ten=chu("Món quà nặng nhất","Lora",96,DO,w=1000)
logo=chu("BÈ GỖ TRÊN SÔNG","Lora",70,NAU);lg2=chu("Soi tâm · Sửa mình","Lora",44,DO)
def giua(f,o,y,al):blit(f,o,W/2-o.shape[1]/2,y-o.shape[0]/2,al)
TR=(255,255,255,255);BG=(18,14,12,205)
LB={x:chu(x,"BVP-Bold",38,TR,bg=BG,r=10,px=20,py=10) for x in("CAM 1 · PHÒNG KHÁCH","CAM 2 · TIỆM QUÀ")}
def hud(f,ten,h0,t,x0,y0,x1,y1):
    L=60
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for k,(cc,w) in enumerate((((20,20,20),9),((255,255,255),5))):cv2.line(f,(x,y),(x+dx*L,y),cc,w,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*L),cc,w,cv2.LINE_AA)
    blit(f,LB[ten],x0+20,y0+20)
    s=int(h0+t);g=chu(f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}","BVP-Bold",44,TR,bg=BG,r=10,px=20,py=6);blit(f,g,x1-20-g.shape[1],y0+20)
    if t%1.1<.65:cv2.circle(f,(x1-g.shape[1]-52,y0+20+g.shape[0]//2),13,(40,40,235),-1,cv2.LINE_AA)
CL=dict(cho=("CAM 1 · PHÒNG KHÁCH",19*3600+2),tiem=("CAM 2 · TIỆM QUÀ",19*3600+14*60),hoi=("CAM 2 · TIỆM QUÀ",19*3600+14*60),choi=("CAM 1 · PHÒNG KHÁCH",19*3600+41*60),trang=("CAM 2 · TIỆM QUÀ",20*3600+30*60))
nh_=np.random.default_rng(2).integers(0,255,(60,54,1),np.uint8)
def nhieu(f,u,t):  # chuyển camera: vệt nhiễu
    k=int(t*30);n=cv2.resize(np.roll(nh_,k*17,0),(W,1200),interpolation=cv2.INTER_NEAREST);n=cv2.merge([n]*3);f[:1200]=cv2.addWeighted(f[:1200],1-.55*u,n,.55*u,0)
    for i in range(6):y=(k*211+i*197)%1100;f[y:y+36]=np.roll(f[y:y+36],int(60*u*(-1)**i),1)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c=="ket" and 0<=t-(A[10]-.3)<.7:u=ease((t-A[10]+.3)/.7);f=cv2.addWeighted(f,u,cam(can(6,.97),1.14,.48,.34),1-u,0)
    if c in("cho","tiem","choi","trang") and t-a<.3 and t>.3:nhieu(f,1-(t-a)/.3,t)
    if c=="pho":hud(f,"CAM 1 · PHÒNG KHÁCH",19*3600+2,t,50,80,1030,650);(hud(f,"CAM 2 · TIỆM QUÀ",19*3600+2,t,50,680,1030,1240) if t-a>.45 else None)
    elif c in CL:hud(f,*CL[c],t,40,60,1040,1190)
    if t<T["pho"][1]:giua(f,ten,1690,1-ease((t-T["pho"][1]+.3)/.3))
    if c=="ket":giua(f,logo,1690,ease((t-A[10]-.8)/.6));giua(f,lg2,1775,ease((t-A[10]-1.1)/.6))
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["cho"][1]-.5,T["pho"][0]+.2,T["pho"][1]-.4,T["tiem"][0]+.1,T["tiem"][0]+2,T["tiem"][1]-.6,T["hoi"][0]+1,A[5]+1.5,T["choi"][0]+1,TK[0]+1.4,(K0+K1)/2,K1+.8,D-.5]);print(D,T);sys.exit()
    nh=Nhac(D,11);nh.nen([(50,57,62,66),(47,54,59,62),(43,50,59,62),(45,52,61,64)],[74,78,81,83,86,90],beat=(0,1.7,3.3,5.0),step=6.8,br=.9)
    for c in("cho","pho","tiem","choi","trang"):nh.giay(T[c][0],.07,.3);nh.ting(T[c][0]+.02,95,.02)
    nh.moi(T["pho"][0],T["pho"][1],200,900,.008);nh.cop(A[2]+(B[2]-A[2])*.42,.14);nh.ting(A[5]+.2,78,.05)
    for i in range(3):nh.cop(A[7]+(B[7]-A[7])*.72+i*.12,.13)
    for i in range(9):nh.ting(K0+(K1-K0)*(i/9)**.8,74+[0,4,7,12,16,19,24,28,31][i]//2,.035)
    nh.ting(K1,86,.08);nh.ting(K1+.15,93,.05);nh.ting(A[10],81,.05)
    nh.tron(v,"am_bg3.wav");xuat(k,frame,D,"am_bg3.wav");print(D)
