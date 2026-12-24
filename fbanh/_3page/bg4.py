from lib import *
k="bg4";v,seg,D=giong(k,g1=.85,g2=.45,extra={1:.9,5:1.2,6:.6,7:1.0,9:1.0,10:1.3},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
def ld(i):
    r=cv2.resize(cv2.imread(f"a25/c{i}.png"),(W,1620),interpolation=cv2.INTER_CUBIC);f=np.empty((H,W,3),np.uint8);f[:1620]=r;f[1620:]=r[1319:1619][::-1];return f
Q={i:ld(i) for i in range(1,7)}
NAU=(74,44,24,255);DO=(172,40,28,255);TR=(255,255,255,255);BG=(18,14,12,205)
fr_=lambda i,p:A[i]+(B[i]-A[i])*p
# các mốc bàn thắng: (giờ, điểm)
DI=[(fr_(2,.42),1),(fr_(2,.64),2),(fr_(2,.86),3),(fr_(2,.97),4),(A[3]+.1,5),(A[4]-.75,6),(A[4]-.5,7),(A[4]-.25,8),(A[4]+.1,9),(A[4]+.5,10)]
T0=fr_(9,.12)   # về 0-0
def diem(t):
    if t<T["com"][0]:return 10,9
    d=0;u=9
    for x,n in DI:
        if t>=x:d=n;u=t-x
    if t>=T0:d=max(0,10-int((t-T0)/.075));u=(t-T0)%.075 if d else 9
    return d,u
f1,f2=F("BVP-Bold",150),F("BVP-Bold",40)
def bang(t):
    d,u=diem(t);im=Image.new("RGBA",(760,250),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,759,249),30,fill=(30,26,24,255),outline=(196,150,80,255),width=6)
    for x,n,s in((190,"ANH",d),(570,"EM GÁI",0)):
        q.text((x,42),n,font=f2,fill=(240,214,150,255),anchor="mm");q.text((x,148),str(s),font=f1,fill=(255,90,70,255) if x==190 and u<.35 and d else TR,anchor="mm")
    q.text((380,140),":",font=f1,fill=(196,150,80,255),anchor="mm");return np_rgba(im),1+.12*max(0,1-u/.3)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=62,y=1640,w=960)
sub.c[-1]["b"]=D
logo=chu("BÈ GỖ TRÊN SÔNG","Lora",74,NAU);lg2=chu("Soi tâm · Sửa mình","Lora",46,DO);kn=chu("Kinh Pháp Cú, câu 201","Lora",50,NAU)
LB={x:chu(x,"BVP-Bold",38,TR,bg=BG,r=10,px=20,py=10) for x in("CAM BẾP","CAM HÀNH LANG","CAM BẾP · TUA LẠI")}
CL=dict(mo=("CAM BẾP",19*3600+4*60),com=("CAM BẾP · TUA LẠI",18*3600+45*60),cai=("CAM BẾP",18*3600+47*60),bo=("CAM BẾP",18*3600+52*60),mot=("CAM BẾP",19*3600+30*60),kinh=("CAM BẾP",19*3600+30*60),cua=("CAM HÀNH LANG",19*3600+41*60),sang=("CAM BẾP",19*3600+55*60))
def hud(f,ten,h0,t,x0=40,y0=60,x1=1040,y1=1130):
    L=60
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for cc,w in(((20,20,20),9),((255,255,255),5)):cv2.line(f,(x,y),(x+dx*L,y),cc,w,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*L),cc,w,cv2.LINE_AA)
    blit(f,LB[ten],x0+20,y0+20);s=int(h0+t);g=chu(f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}","BVP-Bold",44,TR,bg=BG,r=10,px=20,py=6);blit(f,g,x1-20-g.shape[1],y0+20)
    if t%1.1<.65:cv2.circle(f,(x1-g.shape[1]-52,y0+20+g.shape[0]//2),13,(40,40,235),-1,cv2.LINE_AA)
nh_=np.random.default_rng(2).integers(0,255,(60,54,1),np.uint8)
def nhieu(f,u,t):
    k=int(t*30);n=cv2.resize(np.roll(nh_,k*17,0),(W,1160),interpolation=cv2.INTER_NEAREST);n=cv2.merge([n]*3);f[:1160]=cv2.addWeighted(f[:1160],1-.55*u,n,.55*u,0)
    for i in range(6):y=(k*211+i*197)%1100;f[y:y+36]=np.roll(f[y:y+36],int(60*u*(-1)**i),1)
yy=np.arange(H)[:,None,None];MA=np.clip((1230-yy)/120,0,1).astype('float32')
def toi(f,g):
    m=((1-(1-g)*MA)*255).astype(np.uint8);return cv2.multiply(f,np.broadcast_to(m,(H,W,3)).copy(),scale=1/255)
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a))
    if c=="mo":return cam(Q[4],1.0+.10*q,.38,.36)
    if c=="com":return cam(Q[1],1.0+.05*q,.5,.36)
    if c=="cai":
        d,u=diem(t);s=max(0,1-u/.3)*8 if d else 0;f=cam(Q[2],1.03+.08*q,.5+s*.0006*math.sin(t*70),.36+s*.0006*math.cos(t*83));return toi(f,1-.05*d)
    if c=="bo":return toi(cam(Q[3],1.0+.08*q,.6,.36),.86)
    if c=="mot":return toi(cam(Q[4],1.0+.12*q,.4,.36),1-.25*q)
    if c=="kinh":return toi(cam(Q[4],1.12+.05*q,.4,.36),.75)
    if c=="cua":return cam(Q[5],1.05+.08*q,.47,.36)
    u=ease((t-T0)/1.2);return toi(cam(Q[6],1.06-.06*ease((t-T["sang"][0])/8),.5,.36),.35+.65*u)
def giua(f,o,y,al,sc=1):blit(f,o,W/2-o.shape[1]/2,y-o.shape[0]/2,al,sc)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c in("com","cai","bo","mot","cua","sang") and t-a<.3:nhieu(f,1-(t-a)/.3,t)
    if c=="com":  # tua lại
        u=(t-a)/.9;h=CL["mo"][1]+(CL["com"][1]-CL["mo"][1])*ease(u);hud(f,CL[c][0],h if u<1 else CL[c][1],t)
    elif c in CL:hud(f,*CL[c],t)
    if c!="ket":
        al=1
        if c=="kinh":al=1-ease((t-a)/.5);giua(f,kn,1390,ease((t-a-.3)/.5))
        if c=="cua":al=0
        if c=="sang":al=ease((t-a)/.4)
        if al>0:o,s=bang(t);giua(f,o,1370,al,s)
    else:giua(f,logo,1370,ease((t-A[10]-.5)/.6));giua(f,lg2,1465,ease((t-A[10]-.8)/.6))
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,A[0]+1,T["com"][0]+.15,T["com"][1]-1,DI[0][0]+.1,DI[1][0]+.8,T["bo"][0]+1,A[4]-.3,A[4]+2,T["kinh"][0]+2,T["cua"][0]+1.5,T0-.1,T0+1.5,D-.5]);print(D,T);sys.exit()
    nh=Nhac(D,14);nh.nen([(45,52,57,60),(41,48,57,60),(43,50,55,59),(40,47,55,59)],[69,72,74,76,79,81],beat=(0,2.2,4.4),step=7,br=.7)
    for c in("com","cai","bo","mot","cua","sang"):nh.giay(T[c][0],.07,.3)
    for x,n in DI:nh.cop(x,.17);nh.ting(x,69+n%3,.03)
    nh.ting(T["kinh"][0]+.3,76,.05)
    for i in range(3):nh.cop(A[7]+(B[7]-A[7])*.9+i*.2,.10)
    for i in range(10):nh.cop(T0+i*.075,.06)
    nh.ting(T0+.8,81,.08);nh.ting(T0+.95,88,.05);nh.ting(A[10],76,.05)
    nh.tron(v,"am_bg4.wav");xuat(k,frame,D,"am_bg4.wav");print(D)
