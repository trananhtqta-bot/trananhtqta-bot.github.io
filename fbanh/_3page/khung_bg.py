from lib import *
NAU=(74,44,24,255);DO=(172,40,28,255);TR=(255,255,255,255);BG=(18,14,12,205)
_c={}
def nhan(s,sz=38,bg=BG,col=TR,**k):
    key=(s,sz,bg,col)
    if key not in _c:_c[key]=chu(s,"BVP-Bold",sz,col,bg=bg,r=10,px=20,py=10,**k)
    return _c[key]
def hud(f,ten,h0,t,x0=40,y0=60,x1=1040,y1=1130,them=None):
    L=60
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for cc,w in(((20,20,20),9),((255,255,255),5)):cv2.line(f,(x,y),(x+dx*L,y),cc,w,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*L),cc,w,cv2.LINE_AA)
    blit(f,nhan(ten),x0+20,y0+20);s=int(h0+t)%86400;g=nhan(f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}",44);blit(f,g,x1-20-g.shape[1],y0+20)
    if t%1.1<.65:cv2.circle(f,(x1-g.shape[1]-52,y0+20+g.shape[0]//2),13,(40,40,235),-1,cv2.LINE_AA)
    if them:o=nhan(them);blit(f,o,x1-20-o.shape[1],y1-20-o.shape[0])
nh_=np.random.default_rng(2).integers(0,255,(60,54,1),np.uint8)
def nhieu(f,u,t,h=1200):
    k=int(t*30);n=cv2.resize(np.roll(nh_,k*17,0),(W,h),interpolation=cv2.INTER_NEAREST);n=cv2.merge([n]*3);f[:h]=cv2.addWeighted(f[:h],1-.55*u,n,.55*u,0)
    for i in range(6):y=(k*211+i*197)%(h-40);f[y:y+36]=np.roll(f[y:y+36],int(60*u*(-1)**i),1)
def giua(f,o,y,al=1,sc=1,x=W/2):blit(f,o,x-o.shape[1]/2,y-o.shape[0]/2,al,sc)
def pop(f,o,y,t,t0,x=W/2,rot=0):
    q=t-t0
    if q>0:blit(f,o,x-o.shape[1]/2,y-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
def anh(p):return cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_CUBIC)
LOGO=chu("BÈ GỖ TRÊN SÔNG","Lora",70,NAU);LG2=chu("Soi tâm · Sửa mình","Lora",44,DO)
def ket(f,t,t0,y=1390):giua(f,LOGO,y,ease((t-t0)/.6));giua(f,LG2,y+88,ease((t-t0-.3)/.6))
