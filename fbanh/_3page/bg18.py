from khung31 import *
k="bg18";v,seg,D=giong(k,g1=.6,g2=.6,extra={3:.75,5:.85,6:.7,7:.8,10:1.0,11:.95,12:1.0},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
TR_=Tranh31.__new__(Tranh31);TR_.G=giay_nen("a31/m7.png");R0={i:cv2.imread(f"a31/n{i}.png") for i in range(1,11)}
def dem(im,cao=1420,fa=120):
    h,w=im.shape[:2];g=np.vstack([TR_.G[1300:1500]]*8);g=np.hstack([g,g[:,::-1]])[:cao,:w].copy();z=cv2.resize(np.random.default_rng(6).random((3,12)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
    a=np.clip((h-np.arange(h)[:,None]-z*70)/fa,0,1);a=(a*a*(3-2*a))[:,:,None];g[:h]=(im*a+g[:h]*(1-a)).astype(np.uint8);return g
TR_.I={i:(dem(x) if x.shape[0]<1100 else x) for i,x in R0.items()}
M=May(TR_.I[3],(540,600));UH=int(1000*M.h/M.w);XL=(36,140,92);CAM=(214,96,20)
def khoa(d,x,y,r,c):
    d.rounded_rectangle((x-r,y-r*.3,x+r,y+r*1.1),r*.25,fill=c);d.arc((x-r*1.35,y-r*1.5,x+r*.25,y+r*.6),180,20,fill=c,width=int(r*.3))
def bao(gio,ai,p):
    """màn hình chờ có thông báo"""
    y,x=np.mgrid[0:UH,0:1000].astype('float32');u=y/UH;im=Image.fromarray(np.clip(np.stack([22+30*u,30+26*u,62+40*(1-u)],2),0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    d.text((500,330),gio,font=F("BVP-Bold",270),fill="white",anchor="mm");d.text((500,520),"Khoá cửa thông minh",font=F("BVP-Medium",52),fill=(180,192,224),anchor="mm")
    if p>0:
        o=Image.new("RGBA",(920,330),(0,0,0,0));e=ImageDraw.Draw(o);e.rounded_rectangle((0,0,919,329),56,fill=(250,250,252,255));e.rounded_rectangle((44,70,214,240),44,fill=CAM);khoa(e,129,160,42,"white")
        e.text((250,112),"Cửa nhà vừa mở khoá",font=F("BVP-Bold",60),fill=(30,34,46),anchor="lm");e.text((250,208),ai,font=F("BVP-Medium",52),fill=(110,116,130),anchor="lm")
        z=.8+.2*back(p);o=o.resize((int(920*z),int(330*z)),Image.LANCZOS);im.paste(o,(int(500-460*z),int(860-165*z)),o)
    return np.asarray(im)[:,:,::-1].copy()
NG=["Thứ Năm","Thứ Tư","Thứ Ba","Thứ Hai","Chủ nhật","Thứ Bảy","Thứ Sáu"];DI=["22:30","22:31","22:28","22:30","22:33","22:29","22:30"];VE=["23:48","23:50","23:46","23:49","23:47","23:51","23:48"];BO=["22:05","21:50","22:12","21:58","22:10","21:47","22:15"]
def nhat(cua,n,cuon):
    """nhật ký khoá cửa: cua='con' hoặc 'bo'"""
    im=Image.new("RGB",(1000,UH),(243,245,249));d=ImageDraw.Draw(im)
    for i in range(7):
        if i>=n:break
        y=440+i*270-cuon;d.rounded_rectangle((40,y,960,y+240),44,fill="white");d.text((90,y+66),NG[i],font=F("BVP-Bold",58),fill=(40,48,64),anchor="lm")
        if cua=="con":
            d.text((90,y+168),"Đi",font=F("BVP-Medium",56),fill=(110,118,134),anchor="lm");d.text((190,y+168),DI[i],font=F("BVP-Bold",80),fill=(40,90,170),anchor="lm")
            d.text((540,y+168),"Về",font=F("BVP-Medium",56),fill=(110,118,134),anchor="lm");d.text((650,y+168),VE[i],font=F("BVP-Bold",80),fill=(206,46,36),anchor="lm")
        else:d.text((90,y+168),"Bố về",font=F("BVP-Medium",56),fill=(110,118,134),anchor="lm");d.text((910,y+130),BO[i],font=F("BVP-Bold",124),fill=(206,46,36),anchor="rm")
    d.rectangle((0,0,1000,400),fill=(34,44,74));d.text((500,190),"Nhật ký khoá cửa",font=F("BVP-Bold",84),fill="white",anchor="mm");d.text((500,310),"Con trai" if cua=="con" else "Bố",font=F("BVP-Medium",62),fill=(255,206,120),anchor="mm")
    return np.asarray(im)[:,:,::-1].copy()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z0=fr(0,.62);z4=fr(4,.42);z6=fr(6,.36);z7=fr(7,.32);z9=fr(9,.52);z10=fr(10,.2);z11=fr(11,.55)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def ph(ui,P,Q,u):u=ease(u);return TR_.tam(M.dan(ui),*[a+(b-a)*u for a,b in zip(P,Q)])
def hai(t,a,b,z,f1,f2):
    g=lambda t:f1((t-a)/(z-a),t);return g(t) if t<z else noi(f2((t-z)/(b-z),t),g(z),t,z)
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a)
    if c=="mo":return hai(t,a,b,z0,lambda u,t:ph(bao("23:48","23:48, Con trai",(t-.5)/.4),(0,60,1024),(130,90,840),u),lambda u,t:di(1,(0,120,1024),(180,160,720),u))
    if c=="ai":return di(2,(0,60,1024),(110,120,800),q)
    if c=="app":n=1+max(0,(t-fr(2,.3))/.32);return ph(nhat("con",int(n),500*ease((t-fr(2,.62))/1.6)),(60,100,940),(130,110,840),q)
    if c=="mang":return di(4,(0,0,1150),(60,20,1000),q)
    if c=="nghi":return hai(t,a,b,z4,lambda u,t:di(1,(200,170,680),(270,260,540),u),lambda u,t:di(4,(560,0,639),(600,30,560),u))
    if c=="theo":return di(5,(0,0,1150),(150,0,1049),q)
    if c=="phong":return hai(t,a,b,z6,lambda u,t:di(5,(560,130,639),(640,170,559),u),lambda u,t:di(6,(60,60,860),(270,40,1050),u))
    if c=="bac":return hai(t,a,b,z7,lambda u,t:di(9,(0,0,900),(60,0,840),u),lambda u,t:di(7,(330,0,1000),(400,20,780),u))
    if c=="cung":return di(6,(250,60,1050),(80,110,720),q)
    if c=="cau":return hai(t,a,b,z9,lambda u,t:di(7,(400,20,760),(430,40,620),u),lambda u,t:di(8,(60,20,900),(340,40,1080),u))
    if c=="lang":return hai(t,a,b,z10,lambda u,t:di(9,(280,0,1060),(290,0,1050),u),lambda u,t:ph(nhat("bo",7,320*ease((t-z10-.8)/2.6)),(60,100,940),(150,120,800),u) if t<fr(10,.72) else noi(di(9,(260,0,800),(240,60,660),(t-fr(10,.72))/(b-fr(10,.72))),ph(nhat("bo",7,320),(60,100,940),(150,120,800),(fr(10,.72)-z10)/(b-z10)),t,fr(10,.72)))
    if c=="toi":return hai(t,a,b,z11,lambda u,t:ph(bao("19:00","19:00, Bố",(t-a-.7)/.4),(100,90,880),(150,100,800),u),lambda u,t:di(10,(330,0,1070),(700,60,830),u))
    return di(10,(330,0,1060),(295,0,1110),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":giua(f,vien("23:48",104,DOB),y)
    if c=="ai":pop(f,vien("Đêm nào cũng giờ ấy",68,NAU),y,t,fr(1,.6))
    if c=="app":pop(f,vien("7 đêm liền",84,DOB),y,t,fr(2,.78))
    if c=="mang":pop(f,bong("Con đi chơi bời ở đâu?",60),y,t,fr(3,.2))
    if c=="nghi":
        for i,(s,p) in enumerate((("Quán game",.44),("Bạn xấu",.58),("Hư rồi",.76))):pop(f,vien(s,50,DOB),y,t,fr(4,p),x=(190,555,870)[i])
    if c=="theo":pop(f,vien("Đêm thứ 8",80,NAU),y,t,fr(5,.05))
    if c=="phong" and t>z6:pop(f,vien("Phòng bảo vệ",76,NAU),y,t,z6+.4)
    if c=="bac" and t>z7:pop(f,vien("Bác ăn cơm một mình",68,NAU),y,t,fr(7,.72))
    if c=="cung":pop(f,bong("Bác đừng nói với ai nhé!",60,False),y,t,fr(8,.55))
    if c=="cau" and t>z9:pop(f,vien("Vì bố cháu hay về muộn",64,DOB),y,t,fr(9,.72))
    if c=="lang" and t>z10:pop(f,vien("Chưa bao giờ mở ra xem",64,NAU),y,t,fr(10,.72))
    if c=="toi":
        if t<z11:giua(f,vien("19:00",104,XL+(255,)),y)
        else:pop(f,bong("Hôm nay bố về ăn cơm.",62),y,t,z11+.4)
    if c=="ket":ket(f,t,A[12]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.6,B[0],B[1],fr(2,.5),B[2],B[3],z4-.1,B[4],A[5]+.6,B[5],z6-.1,B[6],z7-.1,B[7],B[8],z9-.1,z9+.6,B[9],z10-.1,z10+1.5,fr(10,.71),B[10],z11-.1,B[11],A[12]+1.2,D-1]);print(D,T);sys.exit()
    n=Nhac(D,103);n.nen([(40,47,51,55),(43,50,55,58),(38,45,50,54),(45,52,55,60)],[67,70,72,75,79],beat=(0,1.9,3.8),step=6.8,br=.9)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for z in(.5,T["toi"][0]+.7):n.ting(z,86,.07);n.ting(z+.16,91,.06);n.cop(z+.4,.08)
    for i in range(7):n.ting(fr(2,.3)+i*.32,80,.022)
    for i in(.44,.58,.76):n.cop(fr(4,i),.10)
    n.moi(T["theo"][0],fr(6,.36),250,900,.010)
    for i,p in((1,.6),(2,.78),(3,.2),(5,.05),(7,.72),(8,.55),(9,.72),(10,.72)):n.ting(fr(i,p),82,.04)
    n.ting(z11+.4,84,.05);n.ting(A[12],76,.05);n.tron(v,"am_bg18.wav");xuat(k,frame,D,"am_bg18.wav");print(D)
