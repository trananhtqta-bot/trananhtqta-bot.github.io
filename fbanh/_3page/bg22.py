from khung31 import *
k="bg22";v,seg,D=giong(k,g1=.55,g2=.55,extra={2:.6,4:.8,5:.7,7:.75,9:.85,11:.9,12:.95,14:.95},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
TR_=Tranh31.__new__(Tranh31);TR_.G=giay_nen("a31/c7.png");R0={i:cv2.imread(f"a31/k{i}.png") for i in range(1,11)}
def dem(im,cao=1500,fa=130):
    h,w=im.shape[:2];g=np.vstack([TR_.G[1300:1500]]*8);g=np.hstack([g,g[:,::-1]])[:cao,:w].copy();z=cv2.resize(np.random.default_rng(6).random((3,12)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((h-np.arange(h)[:,None]-z*70)/fa,0,1);a=(a*a*(3-2*a))[:,:,None];g[:h]=(im*a+g[:h]*(1-a)).astype(np.uint8);return g
TR_.I={i:dem(x) for i,x in R0.items()};XL=(30,120,78,255)
m4,_=mat(TR_.I[4],(1080,480));PM=cv2.getPerspectiveTransform(np.float32([[0,0],[1000,0],[1000,640],[0,640]]),np.float32([[797,291],[1376,293],[1352,688],[775,641]]))
def man(t,dung=None):
    """màn hình máy tính chiếu clip camera tua nhanh"""
    i=int(t/.55)%4;n=(5,8,6,5)[i];x=R0[n];z=t*5%1;u=cv2.resize(x[:983],(1000,640),interpolation=cv2.INTER_AREA)
    im=Image.fromarray(u[:,:,::-1].copy());d=ImageDraw.Draw(im);s=int(22*3600-t*2600)%86400;d.rectangle((24,24,370,112),fill=(18,14,12));d.text((197,68),f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}",font=F("BVP-Bold",62),fill="white",anchor="mm")
    for j in(0,1):d.polygon([(860+j*52,68),(912+j*52,28),(912+j*52,108)],fill=(255,255,255))
    u=np.asarray(im)[:,:,::-1].copy();y=int(z*600);u[y:y+26]=np.clip(u[y:y+26].astype(int)+50,0,255);q=cv2.warpPerspective(u,PM,(TR_.I[4].shape[1],TR_.I[4].shape[0]),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);return (TR_.I[4]*(1-m4)+q*m4).astype(np.uint8)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z7=fr(7,.55);z9=fr(9,.42);V1=T["vi"][0];V2=T["tay"][0]
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def cam_(f,h,m,s,dt,nh=None,x="CAM 01"):
    hud(f,x,h*3600+m*60+s,dt,y1=1000)
    if nh is not None and nh<.3:nhieu(f,1-nh/.3,nh,1000)
    return f
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a)
    if c=="mo":return di(1,(60,0,1100),(330,0,760),q)
    if c=="hoi":return di(2,(20,0,860),(676,0,860),(t-a-.5)/(b-a-1.0))
    if c=="lac":return di(3,(560,0,896),(660,0,730),q)
    if c=="lanh":return di(2,(0,0,820),(60,0,620),q)
    if c=="tua":u=ease(q);return TR_.tam(man(t-a),420+230*u,0+110*u,1060-290*u)
    if c=="vi":return cam_(di(5,(480,0,896),(560,40,780),q),19,0,6,t-a,t-a)
    if c=="tay":return cam_(di(6,(480,0,896),(430,120,690),q),20,15,10,t-a,t-a)
    if c=="dung":
        if t<z7:f=di(6,(430,120,690),(860,20,560),(t-a)/(z7-a));return cam_(f,20,15,10+int(T["dung"][0]-V2),0,None,"TẠM DỪNG")
        f=di(7,(300,0,896),(400,0,720),(t-z7)/(b-z7));g=cam_(di(6,(430,120,690),(860,20,560),1),20,15,10+int(T["dung"][0]-V2),0,None,"TẠM DỪNG") if t-z7<.3 else f;return noi(f,g,t,z7)
    if c=="rau":return nho(di(1,(130,300,900),(180,560,640),q),TR_.G)
    if c=="cuoi":
        if t<z9:return di(7,(380,0,760),(330,0,860),(t-a)/(z9-a))
        return cam_(di(8,(520,0,896),(560,0,860),(t-z9)/(b-z9)),21,40,3,t-z9,t-z9)
    if c=="bu":return cam_(di(8,(560,0,860),(500,300,620),q),21,40,3+int(b-z9),t-a)
    if c=="cong":return di(3,(560,0,896),(690,0,640),q)
    if c=="xin":return di(9,(240,0,1130),(430,0,900),q)
    if c=="nguoi":return di(9,(0,0,800),(736,0,800),q)
    return di(10,(150,0,1230),(210,0,1080),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and c not in("vi","tay","dung","bu") and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":pop(f,vien("Két thiếu 200.000 đ",78,DOB),y,t,.15)
    if c=="hoi":pop(f,bong("Em có cầm không?",66),y,t,fr(1,.6))
    if c=="lac":pop(f,bong("Em không lấy đâu chị.",62,False),y,t,fr(2,.5))
    if c=="lanh":pop(f,bong("Để chị xem lại camera.",60),y,t,fr(3,.62))
    if c=="tua":pop(f,vien("Tua lại từng giờ",70,NAU),y,t,fr(4,.55))
    if c=="vi":pop(f,vien("Chạy theo trả ví cho khách",62,XL),y,t,fr(5,.55))
    if c=="tay":pop(f,vien("Ai lấy 200.000 đ?",72,DOB),y,t,fr(6,.5))
    if c=="dung" and t>z7:pop(f,vien("Tay của chị!",84,DOB),y,t,z7+.25)
    if c=="rau":pop(f,vien("Trả tiền hàng, rồi quên",66,NAU),y,t,fr(8,.55))
    if c=="cuoi" and t>z9:pop(f,vien("Trước khi về",72,NAU),y,t,z9+.4)
    if c=="bu":pop(f,vien("Lấy tiền mình bù vào két",64,DOB),y,t,fr(10,.35))
    if c=="cong":pop(f,vien("Cả một ngày công",72,NAU),y,t,fr(11,.7))
    if c=="xin":pop(f,bong("Chị xin lỗi em.",72),y,t,fr(12,.82))
    if c=="nguoi":pop(f,vien("Trước mặt bấy nhiêu người",62,XL),y,t,fr(13,.68))
    if c=="ket":ket(f,t,A[14]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.5,B[0],A[1]+.6,B[1],B[2],B[3],A[4]+.5,B[4],A[5]+.1,B[5],A[6]+.6,B[6],z7-.1,B[7],B[8],z9-.1,z9+.6,B[9],A[10]+.5,B[10],B[11],A[12]+.6,B[12],A[13]+.3,B[13],A[14]+1.5,D-1]);print(D,T);sys.exit()
    n=Nhac(D,53);n.nen([(40,47,52,55),(43,50,55,58),(38,45,50,54),(45,52,57,60)],[67,70,74,75,79],beat=(0,1.7,3.4),step=6.2,br=.84)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    n.cop(.15,.16)
    for z in(fr(1,.6),fr(2,.5),fr(3,.62),fr(4,.55),fr(5,.55),fr(6,.5),fr(8,.55),z9+.4,fr(10,.35),fr(11,.7),fr(12,.82),fr(13,.68)):n.ting(z,84,.04)
    n.moi(.02,B[3],400,2600,.008);n.moi(T["tua"][0],B[4],900,3800,.008)
    for z in(V1,V2,z9):n.giay(z,.09,.35)
    n.cop(T["dung"][0],.12);n.cop(z7+.25,.15);n.moi(T["xin"][0],B[13],400,2600,.007);n.ting(A[14],76,.05);n.tron(v,"am_bg22.wav");xuat(k,frame,D,"am_bg22.wav");print(D)
