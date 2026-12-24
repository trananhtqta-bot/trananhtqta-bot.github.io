from lib import *
KH="/home/claude/v/kho/";k="nd4";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAVY=(20,38,66,255);TR=(255,255,255,255);VANG=(255,214,84,255);DO=(214,52,38,255);XANH=(16,128,84,255);NAU=(110,40,48,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
P4=[("cam_xuc/nam_vui.png","Anh cả"),("cam_xuc/nu_vui.png","Chị hai"),("gia_dinh/con_trai.png","Chú ba"),("cam_xuc/nu_lo.png","Cô út")]
AV=[png(p,360) for p,_ in P4];AVk=png("cam_xuc/nam_lo.png",430);BUON=png("cam_xuc/nam_buon.png",430)
# bàn gỗ
yy,xx=np.mgrid[0:H,0:W].astype("float32");R=np.random.default_rng(3);van=np.sin(xx*.018+6*np.sin(yy*.0021)+cv2.GaussianBlur(R.random((H,W)).astype("float32"),(0,0),14)*60)*.5+.5
NEN=(np.array([214,226,238.])*(.95+.05*van[...,None])).astype(np.uint8)
for y in(480,960,1440):cv2.line(NEN,(0,y),(W,y),(190,206,222),5)
NEN=vet(NEN,.18)
def so():   # cuốn sổ, không dùng quốc huy
    w,h=980,860;im=Image.new("RGBA",(w+40,h+40),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((26,30,w+34,h+36),30,fill=(90,80,70,90));q.rounded_rectangle((10,10,w+10,h+10),30,fill=(246,214,212,255),outline=(196,110,120,255),width=10);q.rounded_rectangle((34,34,w-14,h-14),18,outline=(214,150,156,255),width=4)
    q.text((w/2+10,92),"GIẤY CHỨNG NHẬN",font=F("Lora",62),fill=NAU,anchor="mm");q.text((w/2+10,158),"quyền sử dụng đất · 4 người đứng tên",font=F("BVP-SemiBold",36),fill=NAU,anchor="mm")
    for i,(_,n) in enumerate(P4):
        x=60+i*228;q.rounded_rectangle((x,560,x+206,840),20,fill=(255,246,244,255),outline=(196,110,120,255),width=4);q.text((x+103,600),n,font=F("BVP-Bold",38),fill=NAU,anchor="mm")
    return np_rgba(im)
SO=so();SX,SY=30,300
def chuky(i):
    im=Image.new("RGBA",(200,130),(0,0,0,0));q=ImageDraw.Draw(im);r=np.random.default_rng(i+3);a=r.uniform(.8,1.3,4);P=[(20+160*u,65+38*math.sin(u*14*a[0]+i)*(1-u*.5)+12*math.sin(u*31*a[1])) for u in np.linspace(0,1,90)];q.line(P,fill=(30,60,170,255),width=8,joint="curve");q.line((24,112,176,100),fill=(30,60,170,255),width=6);return np_rgba(im)
KY=[chuky(i) for i in range(4)]
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
V_,X_=dau(1),dau(0)
def the(s,bg=(255,255,255,250),c=NAVY,z=52):return chu(s,"BVP-Bold",z,c,w=1000,bg=bg,r=20,px=32,py=16)
ten=the("3 người muốn bán",VANG,z=68);ten2=the("Bán được không?",DO,TR,92);TIEN=the("Khách ưng · Tiền sẵn",XANH,TR,60);LAC=the("Cô út: chưa bán",DO,TR,64)
DU=the("Phải đủ cả 4",VANG,z=84);DUNG=the("Thiếu 1 là đứng lại",DO,TR,64);T1=the("Muốn bán riêng phần mình?",VANG,z=62);T2=the("Phải tách thửa được đã",TR,NAVY,62);T3=the("Không phải mảnh nào cũng tách được",DO,TR,50)
R1=the("Sổ chung: hay rẻ hơn",VANG,z=68);R2=the("Nhưng bán lại cũng khó y như thế",DO,TR,54);LM=the("LÚC MUA",XANH,TR,56);LB=the("LÚC BÁN",DO,TR,56)
H0=the("Hỏi VP đăng ký đất đai",NAVY,TR,66);H1=the("Thửa này có\ntách được không?",z=88);H2=the("Hỏi xong rồi hãy đặt cọc",VANG,z=64)
k1=the("0974 074 069",NAVY,(255,190,90,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",(214,92,30,255),TR,60)
sub=Sub(seg,TR,(255,204,84,255),(20,32,54,245),fn="BVP-Bold",size=56,y=1720,w=920)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
TK=[fr(0,.50),fr(0,.57),fr(0,.64)]   # ba người ký
def cuon(t,lac=False,xoa=0):
    f=NEN.copy();blit(f,SO,SX,SY)
    for i in range(4):
        x=SX+60+i*228+103;a=AV[i];sx=10*math.sin(t*16) if (lac and i==3) else 0
        blit(f,a,x-a.shape[1]/2+sx,SY+545-a.shape[0]+(5*math.sin(t*2.2+i)))
        if i<3 and t>TK[i]:
            u=ease((t-TK[i])/.35);o=KY[i];w=max(2,int(o.shape[1]*u));blit(f,o[:,:w],x-100,SY+640);pop(f,V_,x+66,SY+815,t,TK[i]+.3)
        if i==3 and t>fr(1,.62):pop(f,X_,x,SY+720,t,fr(1,.62))
    return f
def manh(f,t,a):   # thửa đất chia 4
    x0,y0,x1,y1=150,560,930,1240;P=np.array([[x0,y0],[x1,y0+40],[x1-20,y1],[x0+30,y1-50]],np.int32);cv2.fillPoly(f,[P+[14,18]],(170,184,198),cv2.LINE_AA);cv2.fillPoly(f,[P],(112,176,124),cv2.LINE_AA)
    tops=[P[0]+(P[1]-P[0])*i/4 for i in range(5)];bots=[P[3]+(P[2]-P[3])*i/4 for i in range(5)]
    q=t-fr(3,.72)
    if q>0:g=f.copy();cv2.fillPoly(g,[np.array([tops[3],tops[4],bots[4],bots[3]],np.int32)],(60,60,226),cv2.LINE_AA);u=min(1,q/.3)*(.75+.2*math.sin(t*7));f[:]=cv2.addWeighted(g,u,f,1-u,0)
    cv2.polylines(f,[P],True,(255,255,255),9,cv2.LINE_AA);u=ease((t-fr(3,.42))/.9)
    for i in(1,2,3):
        p,s=tops[i],bots[i]
        for e in np.arange(0,u,.07):cv2.line(f,tuple((p+(s-p)*e).astype(int)),tuple((p+(s-p)*min(u,e+.04)).astype(int)),(255,255,255),8,cv2.LINE_AA)
    cv2.rectangle(f,(120,1258),(960,1330),(104,100,96),-1)
    for x in range(140,940,110):cv2.line(f,(x,1294),(x+60,1294),(220,236,240),6,cv2.LINE_AA)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];a,b=T[c];q=t-a
    if c=="mo":f=cuon(t);f=cam(f,1.0+.03*ease(q/4),.5,.4);pop(f,ten,540,185,t,-1);pop(f,ten2,540,1330,t,fr(0,.72));sub.ve(f,t);return f
    if c=="lac":f=cuon(t,t>fr(1,.55));z=1+.5*ease((t-fr(1,.5))/.7);f=cam(f,z,.5+.32*(z-1)/.5,.40);pop(f,TIEN,540,175,t,a+.2);pop(f,LAC,540,1600,t,fr(1,.68))
    if c=="ky":
        z=1.5-.5*ease(q/.7);f=cam(cuon(t),z,.5+.32*(z-1)/.5,.40);pop(f,DU,540,175,t,fr(2,.36));pop(f,DUNG,540,1330,t,fr(2,.74))
    if c=="tach":f=NEN.copy();manh(f,t,a);pop(f,T1,540,200,t,a+.15);pop(f,T2,540,350,t,fr(3,.42));pop(f,T3,540,1420,t,fr(3,.72))
    if c=="re":
        f=NEN.copy();pop(f,R1,540,200,t,a+.15);w=t-fr(4,.42)
        blit(f,V2,40,430,ease(q/.3));giua(f,AVv,290,1040-AVv.shape[0]);pop(f,LM,290,520,t,a+.2)
        if w>0:blit(f,V3,550,430,ease(w/.3));giua(f,BUON,790,1040-BUON.shape[0]+4*math.sin(t*3),ease(w/.3));pop(f,LB,790,520,t,fr(4,.42)+.1);pop(f,R2,540,1330,t,fr(4,.6))
    if c=="hoi":f=NEN.copy();pop(f,H0,540,230,t,a+.15);giua(f,AVh,540,1100-AVh.shape[0]);pop(f,H1,540,1230,t,fr(5,.62));pop(f,H2,540,1480,t,A[6]+.1)
    if c=="ket":f=cv2.convertScaleAbs(NEN,alpha=.55);pop(f,k2,540,640,t,a+.2);pop(f,k1,540,820,t,a+.5);pop(f,k3,540,1000,t,a+.8)
    if q<.3:f=cv2.addWeighted(f,ease(q/.3),LAST[c] if c in LAST else LAST.setdefault(c,nho(a-.02)),1-ease(q/.3),0) if c not in("lac","ky") else f
    sub.ve(f,t);return f
LAST={}
def nho(t):
    s=sub.ve;sub.ve=lambda f,t:None
    try:return frame(t)
    finally:sub.ve=s
def giua(f,o,x,y,al=1):blit(f,o,x-o.shape[1]/2,y,al)
def o_(c):im=Image.new("RGBA",(490,680),(0,0,0,0));ImageDraw.Draw(im).rounded_rectangle((0,0,489,679),36,fill=c);return np_rgba(im)
V2,V3=o_((214,240,222,245)),o_((250,218,210,245));AVv=png("cam_xuc/nam_vui.png",430);AVh=png("cam_xuc/nam_ngac_nhien.png",740)
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.5,T["lac"][0]+1.2,T["lac"][1]-.4,T["ky"][0]+2,T["ky"][1]-.4,fr(3,.6),T["tach"][1]-.4,T["re"][0]+1.4,T["re"][1]-.4,T["hoi"][0]+1.2,T["hoi"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,44);n.nen([(45,57,60,64),(50,57,62,65),(43,55,59,62),(48,55,60,64)],[72,74,76,79,81,84],beat=(0,1.1,2.2,3.4),step=5,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    for x in TK:n.but(x,.3,.05);n.cop(x+.3,.14)
    n.cop(fr(1,.62),.24)
    for p in(fr(0,.72),fr(2,.36),fr(2,.74),fr(3,.42),fr(3,.72),fr(4,.42),fr(4,.6),fr(5,.62),A[6]+.1,T["ket"][0]+.5):n.ting(p,78,.06)
    n.tron(v,"am_nd4.wav");xuat(k,frame,D,"am_nd4.wav");print(D)
