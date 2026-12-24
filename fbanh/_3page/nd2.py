from lib import *
P="/mnt/user-data/uploads/OPENCLAW/video_be_go/ra/ANH/ND_20261224_TOI_HUONG_TAY";k="nd2"
v,seg,D=giong(k,g1=.7,g2=.4,extra={1:.9});T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
I=[cover(f"{P}/0{i}.jpg",over=1.0) for i in range(1,6)]
NAVY=(20,38,66,255);CAM=(255,150,50,255);TR=(255,255,255,255)
sub=Sub(seg,TR,(255,190,90,255),(20,38,66,240),fn="BVP-SemiBold",size=56,y=1650,w=920)
ai={"mo":0,"nong":0,"xem":1,"mat":2,"dong":3,"nen":2,"nghi":4,"hoi":0,"ket":2}
# giờ và độ nóng (0..1) theo cảnh
gio={"mo":(13,14),"nong":(14,17),"xem":(8,15),"mat":(15,16),"dong":(15,16.5),"nen":(16,16.6),"nghi":(14,17),"hoi":(16.6,17.4),"ket":(17.4,18)}
nh={"mo":(.5,.7),"nong":(.7,1),"xem":(.35,.95),"mat":(.95,.4),"dong":(.3,.3),"nen":(.4,.35),"nghi":(.8,1),"hoi":(.6,.5),"ket":(.4,.3)}
def lerp(p,u):return p[0]+(p[1]-p[0])*u
def bang(g,n):
    im=Image.new("RGBA",(1000,250),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,999,249),40,fill=(20,38,66,225))
    x0,x1,y1=60,560,205;P0=[(x0+(x1-x0)*i/40,y1-150*math.sin(math.pi*i/40)) for i in range(41)];d.line(P0,fill=(120,150,190,255),width=5);d.line((x0-20,y1,x1+20,y1),fill=(120,150,190,255),width=4)
    u=min(1,max(0,(g-6)/12));x,y=x0+(x1-x0)*u,y1-150*math.sin(math.pi*u);d.ellipse((x-46,y-46,x+46,y+46),fill=(255,150,50,70));d.ellipse((x-28,y-28,x+28,y+28),fill=(255,190,70,255))
    s=f"{int(g):02d}:{int(g%1*6)*10:02d}";d.text((610,20),s,font=F("BVP-Bold",96),fill=TR)
    d.rounded_rectangle((614,170,944,200),15,fill=(70,92,125,255));c=(int(90+165*n),int(190-120*n),int(230-190*n),255);d.rounded_rectangle((614,170,614+max(30,int(330*n)),200),15,fill=c)
    return np_rgba(im)
def nha(t,z=1):return cam(I[0],z,.5,.45)
def shot(c,t):
    a,b=T[c];u=ease((t-a)/(b-a));f=cam(I[ai[c]],1.02+.12*u if c!="nong" else 1.14+.08*u,.5,.42) if c!='xem' else cam(I[1],1.0+.05*u,.5,.2)
    if c=="mat":  # gạt từ nóng sang mát
        x=int(W*ease((t-a-.6)/1.6))
        if x<W:g=cam(I[0],1.02+.12*u,.5,.42);g[:,:x]=f[:,:x];f=g;cv2.line(f,(x,0),(x,H),(255,255,255),8)
    if c in("nong","nghi","mo"):  # hơi nóng bốc
        k_=3.4 if c!="mo" else 2;q=(_yy*.10+t*5);dx=np.sin(q)*np.sin(_xx*.05+t*1.3)*k_/4;f=cv2.remap(f,cv2.resize((_xx+dx).astype("float32"),(W,H))*4,cv2.resize(_yy,(W,H))*4,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        p=.10+.08*math.sin(t*2);f=cv2.addWeighted(f,1,np.full_like(f,(20,90,200)),p,0)
    return f
from lib import _xx,_yy
ten=chu("NHÀ HƯỚNG TÂY","BVP-Bold",100,TR,bg=(214,92,30,255),r=22);ten2=chu("Rẻ hơn, có nên mua?","BVP-Bold",64,NAVY,bg=(255,214,120,255),r=18)
def the(s,bg=(255,255,255,245),c=NAVY,z=52):return chu(s,"BVP-Bold",z,c,w=1000,bg=bg,r=20,px=32,py=18)
gia=the("Dễ thương lượng giá hơn",(255,214,120,255),z=60);b3=the("Đi xem lúc 3 GIỜ CHIỀU",(214,92,30,255),TR,64)
mt=[the(s,(224,246,232,250),(16,86,60,255),54) for s in("Giàn cây","Lam chắn nắng","Rèm","Sơn màu sáng")]
ok=[the(s,(224,246,232,250),(16,86,60,255),54) for s in("Giá tốt","Sổ rõ ràng","Trước nhà có bóng che")]
no=[the(s,(255,228,220,250),(170,40,20,255),54) for s in("Mặt nhà trống, không che được","Có người già, trẻ nhỏ ở cả ngày")]
nn=the("NÊN MUA KHI",(16,120,80,255),TR,64);ng=the("NGHĨ LẠI KHI",(190,50,30,255),TR,64);am=the("Mùa đông: ấm và khô ráo",(255,214,120,255),z=60);hh=the("Nhà anh chị\nhướng nào?",z=88)
k1=the("0974 074 069",NAVY,(255,190,90,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",(214,92,30,255),TR,60)
def giua(f,o,y,t,t0,al=1):
    q=t-t0
    if q>0:blit(f,o,W/2-o.shape[1]/2,y,min(1,q/.15)*al,.7+.3*back(q/.35) if q<.35 else 1)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a,b=T[c];f=shot(c,t);j=N.index(c)
    if j and t-a<.4 and c!="mat":f=cv2.addWeighted(f,ease((t-a)/.4),shot(N[j-1],T[N[j-1]][1]-.01),1-ease((t-a)/.4),0)
    u=min(1,(t-a)/max(1,(b-a)*.75))
    if c!="ket":blit(f,bang(lerp(gio[c],ease(u)),lerp(nh[c],ease(u))),40,110)
    if c=="mo":giua(f,ten,1150,t,.05);giua(f,ten2,1340,t,.6)
    if c=="nong":giua(f,gia,1330,t,A[2]+(B[2]-A[2])*.5)
    if c=="xem":giua(f,b3,1330,t,A[3]+(B[3]-A[3])*.6)
    if c=="mat":
        p=[.28,.45,.68,.8]
        for i,o in enumerate(mt):
            t0=A[5]+(B[5]-A[5])*p[i];q=t-t0
            if q>0:blit(f,o,70 if i%2==0 else 1010-o.shape[1],1180+(i//2)*135,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1)
    if c=="dong":giua(f,am,1330,t,a+.8)
    if c=="nen":
        giua(f,nn,940,t,a+.3)
        for i,o in enumerate(ok):giua(f,o,1080+i*125,t,A[7]+(B[7]-A[7])*(.15,.4,.65)[i])
    if c=="nghi":
        giua(f,ng,1050,t,a+.3)
        for i,o in enumerate(no):giua(f,o,1195+i*125,t,A[8]+(B[8]-A[8])*(.2,.6)[i])
    if c=="hoi":giua(f,hh,1130,t,a+.3)
    if c=="ket":f=(f*.8).astype(np.uint8);giua(f,k2,760,t,a+.2);giua(f,k1,890,t,a+.5);giua(f,k3,1100,t,a+.8)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[1.4]+[T[c][1]-.6 for c in N]+[T["nong"][0]+2,T["xem"][0]+2,T["mat"][0]+1.3]);print(D);sys.exit()
    n=Nhac(D,21);n.nen([(50,57,62,66),(55,59,62,67),(47,54,59,62),(45,57,61,64)],[74,78,81,83,86,90],beat=(0,1.0,2.0,3.5),step=5,br=.9)
    n.moi(0,T["xem"][0],4200,6500,.003);n.moi(T["mat"][0]+1,T["dong"][0],300,2500,.006)
    for c in N[1:]:n.giay(T[c][0],.05)
    for q in(A[2]+(B[2]-A[2])*.5,A[3]+(B[3]-A[3])*.6,T["dong"][0]+.8,T["nen"][0]+.3,T["nghi"][0]+.3,T["hoi"][0]+.3,T["ket"][0]+.5):n.ting(q,78,.06)
    n.tron(v,"am_nd2.wav");xuat(k,frame,D,"am_nd2.wav");print(D)
