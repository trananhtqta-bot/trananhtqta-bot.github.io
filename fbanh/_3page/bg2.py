from lib import *
P="/mnt/user-data/uploads/OPENCLAW/video_be_go/ra/ANH/BG_20261224_TOI_NAM_MUOI";k="bg2"
v,seg,D=giong(k,g1=.9,g2=.5,extra={1:2.6,3:1.0,5:1.2,10:1.0,11:1.6,12:1.4});T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg]
I=[cover(f"{P}/0{i}.jpg",over=1.0) for i in range(1,7)]
_h=cv2.cvtColor(I[3],cv2.COLOR_BGR2HSV).astype('float32');_h[...,0]=_h[...,0]*.35+72*.65;_h[...,1]*=.52;_h[...,2]=np.clip(_h[...,2]*1.12,0,255);I[3]=cv2.cvtColor(_h.astype(np.uint8),cv2.COLOR_HSV2BGR)
SG=cv2.resize(I[2],(W,H));BM=np.zeros((H,W),np.uint8);cv2.rectangle(BM,(462,520),(596,812),255,-1);BM=(cv2.GaussianBlur(BM,(0,0),9)/255)[...,None].astype('float32')
KEM=(243,237,225,255);sub=Sub(seg,KEM,(240,196,106,255),None,fn="Lora",size=64,y=1620,w=920)
yy=np.linspace(0,1,H)[:,None,None];TOI=(255*(1-.62*np.clip((yy-.68)/.16,0,1))).astype(np.uint8);TOI=np.broadcast_to(TOI,(H,W,3)).copy()
bx,by,br=.49*W,.363*H,.322*W   # tâm chén, bán kính nước
R=np.random.default_rng(4);n=150;ga=R.uniform(0,2*np.pi,n);gr=np.sqrt(R.random(n))*150;gt=np.sort(R.uniform(0,.9,n));gs=R.uniform(4,8.5,n);sh=R.uniform(.7,1.3,(n,5))
def hat(f,x,y,s,al,i):
    p=np.array([[x+s*sh[i][j]*math.cos(j*1.257+ga[i]),y+s*sh[i][j]*math.sin(j*1.257+ga[i])] for j in range(5)],np.int32);x0,y0=max(0,int(x-s*2)),max(0,int(y-s*2));r=f[y0:int(y+s*2),x0:int(x+s*2)]
    if r.size==0:return
    o=r.copy();q=p-[x0,y0];cv2.fillPoly(o,[q],(222,230,232),cv2.LINE_AA);cv2.fillPoly(o,[np.array([q[0],q[1],q.mean(0).astype(int)],np.int32),],(252,254,255),cv2.LINE_AA);cv2.fillPoly(o,[np.array([q[3],q[4],q.mean(0).astype(int)],np.int32),],(190,200,204),cv2.LINE_AA);r[:]=cv2.addWeighted(o,al,r,1-al,0)
def roi(f,t,t0,cx,cy,spread=1,tan=5,s0=2.4):
    for i in range(n):
        q=(t-t0-gt[i])/.55
        if q<0:continue
        x=cx+math.cos(ga[i])*gr[i]*spread;y=cy+math.sin(ga[i])*gr[i]*spread
        if q<1:z=s0-(s0-1)*q*q;hat(f,cx+(x-cx)*z*.8,cy+(y-cy)*z*.8-(1-q)*260,gs[i]*z,min(.92,q*4)*(.55+.45*q),i)
        else:
            a=1-(q-1)*.55/tan
            if a>0:hat(f,x,y+4*math.sin(t*2+i),gs[i]*(.55+.45*a),a*.8,i)
def rg(t0,cx,cy,g):return [(cx+math.cos(ga[i])*gr[i],cy+math.sin(ga[i])*gr[i],t0+gt[i]+.55,g) for i in range(0,n,20)]
yg,xg=np.mgrid[0:H,0:W].astype('float32');MB=np.clip((br-np.hypot(xg-bx,(yg-by)*.985))/14,0,1)[...,None].astype('float32')
t1=A[0]+(B[0]-A[0])*.42;tr=t1+.55  # muối rơi vào chén
def tay(t,a,z0=1.0,z1=1.08,d=4):return cam(I[1],z0+(z1-z0)*ease((t-a)/d),.55,.45)
def chen(t,duc=0,rings=()):
    b=I[0][:H,:W] if I[0].shape[1]>=W else cv2.resize(I[0],(W,H));b=cv2.resize(b,(W,H));w=gon(b,t,rings,amp=3)
    if duc:w=cv2.addWeighted(w,1-duc,np.full_like(w,(226,232,230)),duc,0)
    return (b*(1-MB)+w*MB).astype(np.uint8)
def song(t,a,rings=(),dr=0):
    g=gon(SG,t,rings,amp=6,k=.8);g=(g*(1-BM)+SG*BM).astype(np.uint8);return cam(g,1.0+.06*ease((t-a)/9),.5,.45)
def shot(c,t):
    a,b=T[c]
    if c=="chen":
        if t<t1:return tay(t,0)
        f=chen(t,.55*ease((t-tr-1)/4),rg(tr,bx,by,1.1));roi(f,t,tr,bx,by,1,6);z=1+.10*ease((t-t1)/6);f=cam(f,z,.49,.38)
        if t<t1+.35:q=ease((t-t1)/.35);f=np.vstack([tay(t,0),f])[int(q*H):int(q*H)+H]
        return f
    if c=="song":
        ts=a+1.5;f=song(t,a,rg(ts,540,1060,1.3))
        roi(f,t,ts,540,1060,.8,1.0,2.6);return f
    if c=="nuoc":return cam(gon(cv2.resize(I[3],(W,H)),t,[(540,820,a+.6,1.6),(540,820,a+1.5,1.2),(540,820,a+2.4,.9)],amp=9),1.05)
    if c=="nguoi":return cam(I[4],1.0+.14*ease((t-a)/(b-a)),.5,.42)
    if c=="chen2":f=chen(t,.55,[(bx,by,a+.5+1.6*i,.9) for i in range(4)]);return cam(f,1.12+.2*ease((t-a)/(b-a)),.49,.37)
    if c=="rot":return cam(I[5],1.02+.13*ease((t-a)/(b-a)),.52,.45)
    if c=="rong":
        f=cam(chen(t,.0,[(bx,by,a+.2,1),(bx,by,a+1.2,1)]),1);q=ease((t-a-.3)/2.4);r=br*(1+q*6)
        g=gon(cv2.resize(I[3],(W,H)),t,[(bx,by,a+.4,1.2),(bx,by,a+1.5,1.2)],amp=9)
        m=np.clip((r-np.hypot(xg-bx,yg-by))/30,0,1)[...,None]*ease((t-a)/.7);f=(f*(1-m)+g*m).astype(np.uint8)
        if t>a+2.3:u=ease((t-a-2.3)/1.2);f=cv2.addWeighted(f,1-u,song(t,a+2.3),u,0)
        return f
    if c=="hoi":return tay(t,a,1.18,1.0,b-a)
    return song(t,a)
ten=chu("NẮM MUỐI","Lora",150,KEM,st=0);ten2=chu("bỏ vào đâu thì mặn?","Lora",62,KEM)
def cc(s,z=60):return chu(s,"Lora",z,(50,62,54,255))
man=cc("mặn chát",96);cu=cc("một chuyện cũ",74);hoi=chu("Nắm muối nào\nmình vẫn còn ngậm?","Lora",82,KEM)
ng=chu("Tăng Chi Bộ, chương Ba Pháp","Lora",40,KEM);logo=chu("BÈ GỖ TRÊN SÔNG","Lora",84,KEM);lg2=chu("Soi tâm · Sửa mình","Lora",50,(240,214,150,255))
N=list(T)
def giua(f,o,y,al,x=W/2):blit(f,o,x-o.shape[1]/2,y-o.shape[0]/2,al)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a,b=T[c];f=shot(c,t)
    if t-a<.6 and c not in(N[0],"rong"):f=cv2.addWeighted(f,ease((t-a)/.6),shot(N[N.index(c)-1],t),1-ease((t-a)/.6),0)
    f=cv2.multiply(vet(f,.35),TOI,scale=1/255)
    if t<t1:giua(f,ten,1405,min(1,ease((t+.15)/.3)));giua(f,ten2,1525,ease((t-.5)/.4)) if t<A[0]-.02 else None
    if c=="chen":giua(f,man,by*1.02,ease((t-(A[1]+(B[1]-A[1])*.5))/.4),bx)
    if c=="nuoc":giua(f,ng,1290,ease((t-a-.5)/.5))
    if c=="chen2":giua(f,cu,by*1.02+8*math.sin(t*1.3),ease((t-a-.5)/.6),bx)
    if c=="ket":
        q=ease((t-a)/.8);f=(f*(1-.35*q)).astype(np.uint8);giua(f,logo,1130,ease((t-a-.3)/.6));giua(f,lg2,1240,ease((t-a-.7)/.6));return f
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.3,t1+.15,tr+.5,tr+1.4,T["chen"][1]-.4,T["song"][0]+2.0,T["song"][0]+3.5]+[(T[c][0]+T[c][1])/2 for c in N[2:]]+[T["rong"][0]+.9,T["rong"][1]-.3,D-1]);print(D,T);sys.exit()
    nh=Nhac(D,8);nh.nen([(50,57,62,66),(47,54,59,62),(43,55,59,62),(45,57,61,64)],[74,76,78,81,83,86],beat=(0,2.4,4.6),step=7.2,br=.5)
    nh.muoi(tr+.4,1.1,.10);nh.nuoc(tr+.6,.10);nh.nuoc(tr+1.0,.06);ts=T["song"][0];nh.moi(ts,T["nguoi"][0]+1,250,2600,.012);nh.muoi(ts+1.9,1,.05);nh.moi(T["nguoi"][0],T["rot"][1],250,1800,.006);nh.moi(T["rong"][0]+.8,D,250,2600,.011)
    for i in range(7):nh.nuoc(T["rot"][0]+1+i*.55,.05)
    nh.ting(T["hoi"][0]+.5,78);nh.ting(T["ket"][0]+.4,81)
    nh.tron(v,"am_bg2.wav");xuat(k,frame,D,"am_bg2.wav");print(D)
