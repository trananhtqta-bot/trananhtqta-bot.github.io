from khung_bg import *
k="bg7";v,seg,D=giong(k,g1=.7,g2=.4,extra={1:.45,2:.7,3:.8,5:.6,6:.8,7:1.0,8:1.0,9:.9},tail=3.4);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
A1=anh("a27/a1.png");A8=anh("a27/a8.png")
_p=A8[1540:1900,:];GIAY=np.vstack([_p,_p[::-1]]*3)[:H];GIAY=np.hstack([GIAY,GIAY[:,::-1]]*2)
_r=np.random.default_rng(3)
def tranh(n,h=1190,mep=170,ch=0):
    """ô tranh ngang -> tranh dọc, chân loang vào giấy; rộng hơn khung để lia máy"""
    im=n if not isinstance(n,int) else cv2.imread(f"a27/o{n}.png")[:-30];s=h/im.shape[0];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);w=im.shape[1]
    o=GIAY[:,:w].astype('float32').copy();z=cv2.resize(_r.random((6,24)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip(((ch or h)-np.arange(h)[:,None]-z*90)/mep,0,1);a=(a*a*(3-2*a))[:,:,None];o[:h]=im*a+o[:h]*(1-a);return o.astype(np.uint8)
Q={n:tranh(n) for n in(2,3,4,7)}
Q[6]=tranh(6,1400,150)
A1=tranh(cv2.imread("a27/a1.png")[:1165],1240,60);A8=tranh(cv2.imread("a27/a8.png")[:1125],1230,60)
# ---------- màn hình đơn hàng ----------
UW,UH=560,1218;f_=lambda s,b="Bold":F("BVP-"+b,s)
def bieu(q,x,y,t,c):
    z=lambda *p:[(x+a,y+b) for a,b in p]
    if t=="ao":q.polygon(z((22,18),(38,14),(52,24),(66,14),(82,18),(98,44),(82,54),(78,46),(78,92),(26,92),(26,46),(22,54),(6,44)),fill=c)
    if t=="giay":q.polygon(z((10,38),(44,38),(56,58),(88,64),(96,82),(10,82)),fill=c);q.rectangle((x+8,y+82,x+98,y+91),fill=(255,255,255,255))
    if t=="dai":q.rounded_rectangle((x+4,y+34,x+100,y+72),8,fill=c);q.rounded_rectangle((x+40,y+28,x+66,y+78),6,outline=(255,255,255,255),width=6)
    if t=="cap":q.rounded_rectangle((x+16,y+30,x+88,y+92),12,fill=c);q.arc((x+34,y+10,x+70,y+48),180,360,fill=c,width=8);q.rectangle((x+16,y+56,x+88,y+62),fill=(255,255,255,255))
    if t=="tat":q.polygon(z((36,10),(66,10),(66,52),(90,74),(80,92),(58,90),(36,66)),fill=c);q.rectangle((x+36,y+20,x+66,y+27),fill=(255,255,255,255))
    if t=="vo":q.rounded_rectangle((x+22,y+12,x+84,y+92),6,fill=c);q.rectangle((x+34,y+28,x+72,y+44),fill=(255,255,255,255))
HANG=[("ao","Áo ấm","Cho mẹ",(178,74,60,255)),("giay","Giày thể thao","Cho con",(52,120,190,255)),("dai","Đai lưng","Cho anh",(52,52,58,255)),("cap","Cặp sách","Cho con",(206,120,30,255)),("tat","Tất len","Cho mẹ",(130,88,160,255)),("vo","Vở viết","Cho con",(40,140,100,255)),("ao","Áo sơ mi","Cho anh",(70,100,140,255)),("giay","Dép đi nhà","Cho mẹ",(150,96,60,255))]
MAU={"Cho mẹ":(178,74,60,255),"Cho con":(36,110,190,255),"Cho anh":(52,52,58,255)}
RH=172;L0=20;MS=L0+8*RH+30;DH=MS+900
def dai(sang=-1):
    im=Image.new("RGBA",(UW,DH),(244,241,236,255));q=ImageDraw.Draw(im)
    for i,(t,s,c,m) in enumerate(HANG):
        y=L0+i*RH;q.rounded_rectangle((16,y,UW-16,y+RH-16),20,fill=(255,247,214,255) if i==sang else (255,255,255,255),outline=(226,150,30,255) if i==sang else None,width=6)
        q.rounded_rectangle((32,y+18,152,y+138),16,fill=(240,235,226,255));bieu(q,40,y+26,t,m);q.text((172,y+20),s,font=f_(44),fill=(34,30,28,255))
        w=f_(40).getlength(c)+36;q.rounded_rectangle((170,y+82,170+w,y+138),14,fill=MAU[c]);q.text((170+w/2,y+110),c,font=f_(40),fill=TR,anchor="mm")
    q.text((24,MS),"MUA SAU",font=f_(50),fill=DO);q.rounded_rectangle((16,MS+74,UW-16,MS+760),24,fill=TR)
    g=cv2.imread("a27/o6.png")[60:1380,960:1560];g=Image.fromarray(cv2.resize(g,(260,572),interpolation=cv2.INTER_AREA)[:,:,::-1]);im.paste(g,(150,MS+92))
    q.text((UW/2,MS+712),"Đã lưu 200 ngày",font=f_(48),fill=DO,anchor="mm");return np_rgba(im)[:,:,:3]
DAI={i:dai(i) for i in(-1,0,1,2)}
def dau():
    im=Image.new("RGBA",(UW,130),(172,40,28,255));q=ImageDraw.Draw(im);q.text((UW/2,72),"Đơn hàng của tôi",font=f_(50),fill=TR,anchor="mm");return np_rgba(im)[:,:,:3]
DAU=dau()
o5=cv2.imread("a27/o5.png");_m=(o5.min(2)>225).astype(np.uint8)*255;_m=cv2.morphologyEx(_m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));n_,lb,st,_=cv2.connectedComponentsWithStats(_m);_m=np.where(lb==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
_m=cv2.GaussianBlur(cv2.erode(_m,np.ones((3,3),np.uint8)),(0,0),1.6)
P5=cv2.getPerspectiveTransform(np.float32([[0,0],[0,UH],[UW,UH],[UW,0]]),np.float32([[1040,92],[874,1090],[1353,1157],[1506,150]]))
_t5=tranh(o5,1500,130,1410);s5=1500/o5.shape[0];S5=np.float32([[s5,0,0],[0,s5,0],[0,0,1]])
_x0=560;MK5=cv2.warpAffine(_m,S5[:2],(_t5.shape[1],H))[:,_x0:_x0+1300];NEN5=_t5[:,_x0:_x0+1300];M5=np.float32([[1,0,-_x0],[0,1,0],[0,0,1]])@S5@P5
def dt(sc,sang,z=1.12,cx=.56):
    ui=np.empty((UH,UW,3),np.uint8);sc=int(min(max(sc,0),DH-UH+130));ui[:130]=DAU;ui[130:]=DAI[sang][sc:sc+UH-130]
    g=cv2.warpPerspective(ui,M5,(1300,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);a=MK5[:,:,None].astype(np.uint16);f=((NEN5*(255-a)+g*a)//255).astype(np.uint8);return cam(f,z,cx,.36)
# ---------- chữ, thẻ ----------
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
ten=chu("Vợ mua gì mà lắm thế?","Lora",104,DO,w=860,lh=1.12)
def the(tr,ph,col=(40,150,80,255),ic=None):
    im=Image.new("RGBA",(904,200),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((12,14,898,196),34,fill=(90,60,30,60));q.rounded_rectangle((6,6,890,186),34,fill=(255,255,255,250));q.rounded_rectangle((34,34,158,158),22,fill=(240,235,226,255) if ic else (200,150,96,255));bieu(q,44,42,ic,(52,52,58,255)) if ic else q.rectangle((88,34,104,158),fill=(236,206,160,255))
    q.text((186,66),tr,font=F("BVP-Bold",52),fill=(34,30,28,255),anchor="lm");q.text((186,130),ph,font=F("BVP-Bold",44),fill=col,anchor="lm");return np_rgba(im)
TH1=the("Đơn thứ 8 trong tháng","Đã giao thành công");TH2=the("Đai lưng","Cho anh",(172,40,28,255),"dai")
KH=nhan("8 đơn  ·  Cho chị: 0",66,(172,40,28,250))
SO=[nhan(f"Tháng này: {i} đơn",54,(18,14,12,215)) for i in range(1,9)]
Y1,Y2,Y3=0,40,2*RH-30
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a))
    if c=="mo":return cam(A1,1.0+.10*q,.56,.32)
    if c=="cau":return cam(Q[2],1.0+.04*q,.36+.17*ease((t-fr(1,.45))/1.6),.2)
    if c=="bep":return cam(Q[3],1.0+.07*q,.42,.25)
    if c=="don":
        t0=fr(3,.55)
        if t<t0:return cam(Q[4],1.0+.08*ease((t-a)/(t0-a)),.60,.2)
        if t<A[4]-.1:return dt(620*ease((t-t0-.2)/max(.5,A[4]-t0-.5)),-1)
        if t<A[5]-.1:
            i=0 if t<fr(4,.36) else 1 if t<fr(4,.64) else 2
            return dt(620*(1-ease((t-A[4]+.1)/.45)),i,1.12+.03*q)
        return dt(330+720*ease((t-A[5])/(B[5]-A[5])),-1,1.15)
    if c=="vay":
        t0=fr(6,.42)
        if t<t0:return dt(1050+600*ease((t-a)/1.0),-1,1.15)
        return cam(Q[6],1.0+.09*ease((t-t0)/(b-t0)),.80,.25)
    if c=="lung":return cam(Q[7],1.0+.16*ease((t-a-.3)/(b-a-.6)),.44,.42)
    if c=="rua":return cam(A8,1.0+.08*q,.5,.30)
    return cam(A8,1.08+.05*ease((t-a)/6),.5,.30)
def cat(f,c,t):   # chuyển cảnh mềm
    a=T[c][0]
    if c not in(N[0],"ket","vay") and t-a<.28:
        p=N[N.index(c)-1];g=shot(p,a-.001);u=ease((t-a)/.28);return cv2.addWeighted(f,u,g,1-u,0)
    return f
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];f=cat(shot(c,t),c,t)
    if c=="mo":
        giua(f,ten,1400,1-ease((t-fr(0,.52))/.25));pop(f,TH1,1390,t,fr(0,.60))
        i=min(7,int(max(0,(t-.15)/1.5)*8));giua(f,SO[i],96)
    if c=="don" and t>A[5]:pop(f,KH,1465,t,fr(5,.45),rot=-2)
    if c=="lung":pop(f,TH2,1400,t,fr(7,.35))
    if c=="ket":ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.4,T["cau"][0]+.8,T["cau"][1]-.3,T["bep"][0]+2,T["don"][0]+1.2,A[4]-.7,fr(4,.2),fr(4,.5),fr(4,.9),fr(5,.8),A[6]+.9,fr(6,.8),T["lung"][1]-.5,T["rua"][0]+2,D-.5]);print(D,T);sys.exit()
    n=Nhac(D,31);n.nen([(45,52,57,60),(43,50,55,59),(41,48,53,57),(43,50,55,60)],[67,69,72,74,76,79],beat=(0,2.0,4.0),step=6.4,br=.8)
    for c in N[1:8]:n.giay(T[c][0],.05,.3)
    for i in range(8):n.but(.15+i*.19,.05,.05)
    n.ting(fr(0,.60),84,.06)
    for p in(0,.36,.64):n.ting(fr(4,p),76+int(p*8),.05)
    n.cop(fr(5,.45),.16);n.ting(fr(6,.42),79,.07);n.ting(fr(7,.35),72,.05);n.ting(A[9],76,.05);n.tron(v,"am_bg7.wav");xuat(k,frame,D,"am_bg7.wav");print(D)
