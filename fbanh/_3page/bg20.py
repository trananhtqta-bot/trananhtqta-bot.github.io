from khung31 import *
k="bg20";v,seg,D=giong(k,g1=.6,g2=.6,extra={3:.75,5:.85,7:.8,8:.8,9:.9,11:.95,12:.7,14:.95},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
TR_=Tranh31.__new__(Tranh31);TR_.G=giay_nen("a31/s7.png");R0={i:cv2.imread(f"a31/k{i}.png") for i in range(1,11)}
TIM=(150,60,190)
def dem(im,cao=1420,fa=120):
    """ảnh ngang: nối thêm giấy phía dưới, mép loang"""
    h,w=im.shape[:2];g=np.vstack([TR_.G[1300:1500]]*8);g=np.hstack([g,g[:,::-1]])[:cao,:w].copy();z=cv2.resize(np.random.default_rng(6).random((3,12)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((h-np.arange(h)[:,None]-z*70)/fa,0,1);a=(a*a*(3-2*a))[:,:,None];g[:h]=(im*a+g[:h]*(1-a)).astype(np.uint8);return g
TR_.I={i:(dem(x) if x.shape[0]<1000 else x) for i,x in R0.items()}
M1=May(TR_.I[1],(800,300));M5=May(TR_.I[5],(800,430))
def nen_tv(w,h,t):
    y,x=np.mgrid[0:h:8,0:w:8].astype('float32');u=.5+.5*np.sin(x*.004+y*.003+t*.8);b=np.stack([70+60*u,18+12*u,50+70*(1-u)],2);return cv2.resize(b.astype('float32'),(w,h)).astype(np.uint8)
def sao(d,x,y,r,c):d.polygon([(x+r*(1 if i%2==0 else .42)*math.sin(i*math.pi/5),y-r*(1 if i%2==0 else .42)*math.cos(i*math.pi/5)) for i in range(10)],fill=c)
def tv(so,t,n):
    w=1400;h=int(w*M1.h/M1.w);im=Image.fromarray(nen_tv(w,h,t)[:,:,::-1].copy());d=ImageDraw.Draw(im)
    d.text((700,95),"ĐIỂM CỦA BẠN",font=F("BVP-Bold",84),fill=(255,226,120),anchor="mm");d.text((700,325),str(so),font=F("BVP-Bold",330),fill="white",anchor="mm",stroke_width=8,stroke_fill=(214,50,120))
    for i in range(5):sao(d,440+i*130,h-95,54,(255,206,60) if i<n else (110,80,140))
    return np.asarray(im)[:,:,::-1].copy()
def tv2(t,p):
    w=1400;h=int(w*M1.h/M1.w);im=Image.fromarray(nen_tv(w,h,t)[:,:,::-1].copy());d=ImageDraw.Draw(im);d.text((700,85),"ANH CHẤM CẢ NHÀ",font=F("BVP-Bold",78),fill=(255,226,120),anchor="mm")
    for i,(a,b) in enumerate((("Vợ hát","41"),("Cơm vợ nấu","6"),("Con đi học","9"))):
        if p>i*.22:y=215+i*145;d.rounded_rectangle((110,y-60,1290,y+60),30,fill=(92,44,120));d.text((160,y),a,font=F("BVP-SemiBold",76),fill="white",anchor="lm");d.text((1240,y),b,font=F("BVP-Bold",96),fill=(255,206,60),anchor="rm")
    return np.asarray(im)[:,:,::-1].copy()
def clip(t,chay,x,w):
    """khung video trong điện thoại nằm ngang"""
    W0=1300;H0=int(W0*M5.h/M5.w);h=w*H0/W0;x=min(max(0,x),1670-w);im=cv2.resize(R0[10][20:int(20+h),int(x):int(x+w)],(W0,H0),interpolation=cv2.INTER_CUBIC);im=Image.fromarray(im[:,:,::-1].copy());d=ImageDraw.Draw(im)
    d.line((90,H0-60,W0-90,H0-60),fill=(210,200,215),width=8);z=90+(W0-180)*(.12+.02*max(0,chay));d.line((90,H0-60,z,H0-60),fill=(230,40,60),width=10);d.ellipse((z-17,H0-77,z+17,H0-43),fill=(230,40,60))
    if chay<0:d.ellipse((W0/2-85,H0/2-85,W0/2+85,H0/2+85),fill=(20,16,24));d.polygon([(W0/2-28,H0/2-44),(W0/2-28,H0/2+44),(W0/2+48,H0/2)],fill="white")
    return np.asarray(im)[:,:,::-1].copy()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z3=fr(3,.30);z5=fr(5,.45);z7=fr(7,.52);z9=fr(9,.5);z12=fr(12,.62)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a)
    if c=="mo":
        s=41 if t>1.05 else [87,12,65,30,94,58,23,76,49,18,82,36][int(t*14)%12];u=ease(q);return TR_.tam(M1.dan(tv(s,t,2 if t>1.2 else 0)),325+65*u,0,1030-120*u)
    if c=="ai":return di(2,(330,0,1030),(420,0,860),q)
    if c=="dua":return di(2,(440,0,700),(450,0,600),q)
    if c=="dat":
        f1=lambda t:di(3,(680,20,600),(710,30,540),(t-a)/(z3-a))
        return f1(t) if t<z3 else noi(di(3,(560,340,600),(400,0,900),(t-z3)/(b-z3)),f1(z3),t,z3)
    if c=="ve":return di(4,(300,0,1000),(520,0,740),q)
    if c=="clip":
        u=ease(q);return TR_.tam(M5.dan(clip(t,t-z5 if t>z5 else -1,0,1670)),330+20*u,20,1020-40*u)
    if c=="bai":
        u=ease(q);return TR_.tam(M5.dan(clip(t,t-z5,0,1670-650*u)),350+40*u,20+40*u,980-80*u)
    if c=="nhin":
        f1=lambda t:di(10,(0,0,826),(0,0,740),(t-a)/(z7-a))
        if t<z7:return f1(t)
        u=ease((t-z7)/.9);w=(t-z7)/(b-z7);return TR_.ve(10,930*u-20*w*u,0,740)[0]
    if c=="con":return di(6,(0,40,1024),(130,60,820),q)
    if c=="lang":
        f1=lambda t:di(7,(480,0,1000),(560,0,840),(t-a)/(z9-a))
        return f1(t) if t<z9 else noi(di(7,(680,0,560),(700,20,500),(t-z9)/(b-z9)),f1(z9),t,z9)
    if c=="may":u=ease(q);return TR_.tam(M1.dan(tv2(t,(t-a-.15)/1.8)),325+40*u,0,1030-80*u)
    if c=="sang":return di(9,(820,60,820),(760,0,640),q)
    if c=="cung":
        f1=lambda t:di(9,(400,0,800),(60,0,760),(t-a)/1.6)
        return f1(t) if t<z12 else noi(di(8,(440,0,1000),(480,0,900),(t-z12)/(b-z12)),f1(z12),t,z12)
    if c=="hay":return di(8,(240,0,900),(250,0,1060),q)
    return di(8,(250,0,1060),(330,0,960),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":giua(f,vien("41 điểm" if t>1.05 else "Đang chấm điểm...",84,DOB if t>1.05 else NAU),y)
    if c=="ai":pop(f,vien("Người cười to nhất",68,NAU),y,t,fr(1,.6))
    if c=="dua":pop(f,bong("Hàng xóm chuyển nhà mất!",58),y,t,fr(2,.45))
    if c=="dat" and t>z3:pop(f,vien("Không hát thêm bài nào",64,TIM+(255,)),y,t,fr(3,.66))
    if c=="ve":pop(f,bong("Không, em có sao đâu.",60,False),y,t,fr(4,.62))
    if c=="clip" and t>z5:giua(f,song(t,1,col=TIM,gio=ms(t-z5)),y)
    if c=="bai":
        if t<fr(6,.42):giua(f,song(t,1,col=TIM,gio=ms(t-z5)),y)
        else:pop(f,vien("Bài hát ngày cưới",76,TIM+(255,)),y,t,fr(6,.42))
    if c=="nhin":
        if t<z7:pop(f,vien("Chị nhìn anh",72,TIM+(255,)),y,t,fr(7,.18))
        else:pop(f,vien("Anh nhìn bảng điểm",68,NAU),y,t,z7+.7)
    if c=="con":pop(f,bong("Mẹ tập cả tuần rồi bố ạ!",60),y,t,fr(8,.25))
    if c=="lang" and t>z9:pop(f,vien("9 điểm, sao không được 10?",60,NAU),y,t,fr(9,.68))
    if c=="sang" and t>fr(11,.45):giua(f,song(t,1.1,col=(206,92,20)),y)
    if c=="cung" and t>z12:pop(f,vien("Rồi cả hai cùng hát",66,(206,92,20,255)),y,t,z12+.2)
    if c=="hay":pop(f,vien("Không chấm điểm",74,(30,120,78,255)),y,t,fr(13,.35))
    if c=="ket":ket(f,t,A[14]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.4,1.6,B[0],B[1],B[2],z3-.1,z3+.9,B[3],A[4]+.5,B[4],z5-.1,B[5],B[6],z7-.1,z7+.5,B[7],A[8]+.6,B[8],z9-.1,B[9],B[10],A[11]+.5,B[11],A[12]+1.3,z12+.9,B[12],A[13]+1.6,A[14]+1.5,D-1]);print(D,T);sys.exit()
    n=Nhac(D,91);n.nen([(43,50,55,58),(41,48,53,57),(46,53,58,62),(44,51,56,60)],[70,74,75,77,82],beat=(0,1.7,3.3),step=6.2,br=.86)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for i in range(12):n.ting(.05+i*.083,80+(i*5)%9,.018)
    n.cop(1.05,.14)
    for i,m in enumerate((79,75,70)):n.ting(1.1+i*.14,m,.05)
    n.moi(1.1,B[2],500,2600,.009);n.moi(T["ve"][0],B[4],90,420,.02);n.ting(z5,90,.05)
    for i,p in((1,.6),(2,.45),(4,.62),(6,.42),(7,.18),(8,.25),(9,.68),(13,.35)):n.ting(fr(i,p),86,.04)
    for i in range(3):n.cop(A[10]+.15+i*.4,.07)
    n.moi(A[11]-.3,B[11],1200,5200,.008);n.ting(A[14],76,.05);n.tron(v,"am_bg20.wav");xuat(k,frame,D,"am_bg20.wav");print(D)
