from khung31 import *
from khung31 import _t2
k="bg16";v,seg,D=giong(k,g1=.65,g2=.7,extra={1:.8,4:.8,7:.9,9:.9,10:.9,11:.9,13:1.3},tail=3.8);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('b',11)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
M=May(TR_.I[2],(525,450));XL=(26,104,214)
def o_(n,x,y,w,s=250):return Image.fromarray(cv2.cvtColor(cv2.resize(TR_.I[n][y:y+w,x:x+w],(s,s),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB))
# ảnh nhỏ trong thư viện: con gái, mèo (không có vợ)
AN=[(3,120,0,640),(4,0,150,640),(3,430,370,460),(5,230,40,560),(3,60,100,900),(7,470,330,540),(4,300,340,520),(5,60,240,760),(3,200,160,420)]
AN=[o_(*a) for a in AN];BO=[o_(*a) for a in[(8,0,60,700),(9,300,0,440),(9,0,0,1000),(8,300,280,560),(9,80,0,760),(8,0,40,480)]]
AV=lambda n,x,y,w:(lambda im:(im,(lambda m:(ImageDraw.Draw(m).ellipse((0,0,219,219),fill=255),m)[1])(Image.new("L",(220,220),0))))(o_(n,x,y,w,220))
CON,MEO,VO=AV(3,250,60,420),AV(3,530,400,320),AV(6,330,90,560)
def nen_ui(tieu,phu):
    im=Image.new("RGB",(760,1620),(250,250,252));d=ImageDraw.Draw(im);d.text((44,150),tieu,font=F("BVP-Bold",84),fill=(28,28,34),anchor="lm");d.text((44,238),phu,font=F("BVP-Medium",48),fill=(120,120,130),anchor="lm");return im,d
def luoi(tieu,phu,L,cuon):
    im,d=nen_ui(tieu,phu);l=Image.new("RGB",(760,1320),(250,250,252));z=int(cuon)
    for j in range(z//254,z//254+7):
        for i in range(3):l.paste(L[(j*4+i*(1 if j%2 else 2))%len(L)],(2+i*253,j*254-z))
    im.paste(l,(0,300));return np.asarray(im)[:,:,::-1].copy()
def nguoi(q,t,dem=False):
    """danh sách khuôn mặt, q: số hàng đã hiện (số thực)"""
    im,d=nen_ui("Khuôn mặt","Máy tự xếp")
    for i,(a,ten,so) in enumerate(((CON,"Con gái",900),(MEO,"Con mèo",200),(VO,"Vợ",3))):
        u=ease(q-i)
        if u<=0:continue
        y=330+i*400
        if i==2:d.rounded_rectangle((20,y-20,740,y+340),40,fill=(255,232,228))
        im.paste(a[0],(50,y+48),a[1]);d.text((310,y+100),ten,font=F("BVP-Bold",72),fill=(28,28,34),anchor="lm");d.text((310,y+215),f"{int(so*u+.5)} ảnh",font=F("BVP-Bold",78),fill=(206,40,32) if i==2 else XL,anchor="lm")
    return np.asarray(im)[:,:,::-1].copy()
def day_():
    if "day" not in _t2:
        im=Image.new("RGBA",(912,216),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,10,910,214),40,fill=(90,60,30,60));d.rounded_rectangle((2,2,902,206),40,fill=(255,255,255,252));d.text((44,64),"Bộ nhớ đầy",font=F("BVP-Bold",60),fill=DOB,anchor="lm");d.text((860,64),"99%",font=F("BVP-Bold",60),fill=DOB,anchor="rm");d.rounded_rectangle((44,128,860,162),17,fill=(232,226,220));d.rounded_rectangle((44,128,850,162),17,fill=DOB);_t2["day"]=np_rgba(im)
    return _t2["day"]
def ngam(f,so=None,x0=50,y0=50,x1=1030,y1=1050):
    for (x,y,dx,dy) in((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        for cc,w in(((40,40,40),14),((255,255,255),8)):cv2.line(f,(x,y),(x+dx*90,y),cc,w,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*90),cc,w,cv2.LINE_AA)
def dem(n):
    if ("dem",n) not in _t2:
        im=Image.new("RGBA",(200,200),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((4,4,196,196),fill=(255,255,255,252),outline=(172,40,28,255),width=10);d.text((100,98),str(n),font=F("BVP-Bold",104),fill=(172,40,28,255),anchor="mm");_t2[("dem",n)]=np_rgba(im)
    return _t2[("dem",n)]
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z0=fr(0,.52);h0=fr(11,.42);CH=A[13]-.55   # giây chụp
giay_=lambda t:int(np.clip(math.ceil((CH-t)/(CH-h0)*10),1,10))
def tam_anh(im,t):
    """ảnh chụp cả nhà in giấy trắng, đặt trên nền giấy"""
    if "polo" not in _t2:
        s=cv2.resize(im[0:1130,:],(860,949),interpolation=cv2.INTER_AREA);p=np.full((1090,920,3),252,np.uint8);p[30:979,30:890]=s;o=Image.new("RGBA",(960,1130),(0,0,0,0));ImageDraw.Draw(o).rounded_rectangle((26,30,946,1122),10,fill=(80,50,24,90));q=cv2.GaussianBlur(np_rgba(o),(0,0),9);q[10:1100,14:934,:3]=p;q[10:1100,14:934,3]=255;_t2["polo"]=q
    f=TR_.G.copy();u=ease((t-CH)/7);blit(f,_t2["polo"],540-480,60,1,.98+.04*u,-1.6+1.6*u);return f
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":
        if t<z0:return TR_.tam(M.dan(luoi("Thư viện",f"2.100 ảnh",AN,60+t*520)),60,30,920)
        return TR_.tam(M.dan(nguoi(3,t)),60+90*ease((t-z0)/2),30+240*ease((t-z0)/2),920-190*ease((t-z0)/2))
    if c=="day":return TR_.ve(1,L(0,90),0,L(1024,830))[0]
    if c=="nhom":
        w=0
        if t<fr(2,.38):return TR_.tam(M.dan(luoi("Thư viện","Đang xếp ảnh…",AN,60+(t-a)*700)),L(60,120),L(20,50),L(920,800))
        for i,p in((0,.44),(1,.76)):w=max(w,i+min(1,max(0,(t-fr(2,p))/.7))) if t>fr(2,p) else w
        return TR_.tam(M.dan(nguoi(w,t)),L(60,120),L(20,50),L(920,800))
    if c=="ba":
        u=2+min(1,max(0,(t-fr(3,.25))/.5));return TR_.tam(M.dan(nguoi(u,t)),L(120,170),L(50,230),L(800,700))
    if c=="t1":return TR_.ve(4,L(0,470),L(20,0),L(1024,554))[0]
    if c=="t2":return TR_.ve(5,L(0,400),L(0,0),L(1024,624))[0]
    if c=="t3":return TR_.ve(6,L(0,130),L(0,20),L(1024,860))[0]
    if c=="hoi":return TR_.ve(7,L(0,0),L(20,0),L(1024,880))[0]
    if c=="con":return TR_.ve(7,L(330,440),L(230,260),L(690,560))[0]
    if c=="may":
        p=[fr(9,.46),fr(9,.70),fr(9,.87)]
        if t<p[0]:return TR_.tam(M.dan(luoi("Máy của vợ","Album: Anh",BO,40+(t-a)*330)),60,30,900)
        if t<p[1]:u=ease((t-p[0])/(p[1]-p[0]));return TR_.ve(8,40*u,30,1000-120*u)[0]
        if t<p[2]:u=ease((t-p[1])/(p[2]-p[1]));return TR_.ve(9,0,0,1024-60*u)[0]
        u=ease((t-p[2])/(b-p[2]));return TR_.ve(9,280,0,500-40*u)[0]
    if c=="lang":return TR_.ve(10,L(0,0),L(20,0),L(1024,900))[0]
    if c=="hen":
        if t<h0:u=ease((t-a)/(h0-a));return TR_.ve(10,470-10*u,0,554-40*u)[0]
        u=ease((t-h0)/(b-h0));f=TR_.ve(11,0,30,1024-20*u)[0];ngam(f);return f
    if c=="dep":
        if t<CH:u=ease((t-a)/(CH-a));f=TR_.ve(11,30*u,30+50*u,1004-330*u)[0];ngam(f);return f
    return tam_anh(TR_.I[11],t)
TEN=chu("Ba tấm ảnh của vợ","Lora",88,DO,w=1040)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c not in(N[0],"ket") and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    if CH<=t<CH+.35:f=cv2.addWeighted(f,1,np.full_like(f,255),1-(t-CH)/.35,0)
    y=1385
    if c=="mo":giua(f,TEN,y)
    if c=="day":pop(f,day_(),y,t,fr(1,.35))
    if c=="ba" and t>fr(3,.6):pop(f,vien("Máy bị lỗi à?",62,DOB),y,t,fr(3,.62))
    for i,n in((4,"t1"),(5,"t2"),(6,"t3")):
        if c==n and not(c=="t3" and t>fr(6,.5)):pop(f,vien(f"Ảnh của vợ: {i-3}/3",64,DOB),y,t,a+.2)
    if c=="t3" and t>fr(6,.5):pop(f,bong("Thôi, em đang xấu lắm!",56),y,t,fr(6,.5))
    if c=="hoi":pop(f,bong("Sao chẳng tấm nào có mẹ?",56,False),y,t,fr(7,.6))
    if c=="con":pop(f,bong("Vì mẹ là người chụp mà bố!",54),y,t,fr(8,.4))
    if c in("hen","dep") and h0<=t<CH and not(c=="dep" and t>fr(12,.72)):giua(f,dem(giay_(t)),y)
    if c=="dep" and fr(12,.72)<t<CH:pop(f,bong("Đẹp rồi!",62,False),y,t,fr(12,.76))
    if t>=CH:
        if t<B[13]-.2:pop(f,vien("Ảnh của vợ: 4",68,(30,120,78,255)),y,t,CH+.4)
        else:ket(f,t,B[13]-.1)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.6,B[0],B[1],fr(2,.65),B[2],B[3],B[4],B[5],A[6]+.8,B[6],B[7],B[8],A[9]+1.5,fr(9,.6),fr(9,.8),B[9],B[10]-.3,fr(11,.35),fr(11,.8),fr(12,.4),CH-.1,A[13]+.6,B[13]-.5,D-1.2][:28]);print(D,T,CH);sys.exit()
    n=Nhac(D,73);n.nen([(43,50,55,59),(40,47,52,55),(45,52,57,60),(38,45,50,54)],[71,74,76,79,83],beat=(0,1.7,3.4,5.0),step=6.4,br=.85)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for i,p in((1,.35),(2,.44),(2,.76),(3,.25),(6,.5),(7,.6),(8,.4),(12,.76)):n.ting(fr(i,p),86,.045)
    for i in(4,5,6):n.cop(T[N[i]][0]+.2,.07)
    for j in range(10):n.ting(h0+(CH-h0)*j/10,81,.04)
    n.cop(CH,.12);n.giay(CH,.12,.16);n.giay(CH+.14,.09,.12);n.ting(CH+.4,88,.05);n.tron(v,"am_bg16.wav");xuat(k,frame,D,"am_bg16.wav");print(D)
