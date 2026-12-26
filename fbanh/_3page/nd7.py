from lib import *
# Mặt bàn gỗ: cuốn sổ một tên, tờ giấy bán có hai ô ký, ô của vợ còn trống
KH="/home/claude/v/kho/";k="nd7";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAU=(66,30,24,255);TR=(255,252,244,255);VANG=(255,212,84,255);DO=(206,44,44,255);XANH=(14,124,96,255);MUC=(28,52,150,255);HO=(178,34,52,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=NAU,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# ---- mặt bàn gỗ sáng
R=np.random.default_rng(4);yy,xx=np.mgrid[0:H,0:W].astype("float32");NEN=np.zeros((H,W,3),"float32");NEN[:]=(128,184,226)
for i in range(6):
    y0,y1=i*320,(i+1)*320;ph=R.uniform(0,9);g=np.sin((yy[y0:y1]+26*np.sin(xx[y0:y1]*.0042+ph)+9*np.sin(xx[y0:y1]*.013+ph))*.085+ph)*.5+np.sin((yy[y0:y1]+18*np.sin(xx[y0:y1]*.005+ph))*.21)*.3
    NEN[y0:y1]*=(R.uniform(.95,1.04)+.035*g)[...,None];NEN[y0:y0+5]*=.78
NEN=vet(NEN.clip(0,255).astype(np.uint8),.22)
def bongdo(im,d=14,al=80):   # bóng đổ dưới tờ giấy
    from PIL import ImageFilter
    o=Image.new("RGBA",(im.width+60,im.height+60),(0,0,0,0));m=Image.new("RGBA",im.size,(50,24,10,al));o.paste(m,(30+d//2,30+d),im.getchannel("A"));o=o.filter(ImageFilter.GaussianBlur(10));o.alpha_composite(im,(30,30));return np_rgba(o)
# ---- cuốn sổ (không hình quốc huy, bìa hồng sẫm)
def so(ten2=False):
    im=Image.new("RGBA",(860,560),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,859,559),22,fill=HO);q.rounded_rectangle((18,18,841,541),14,fill=(255,238,232,255))
    q.text((430,74),"SỔ ĐỎ",font=F("BVP-Bold",70),fill=HO,anchor="mm");q.line((120,122,740,122),fill=HO,width=4)
    q.text((60,190),"Người đứng tên:",font=F("BVP-SemiBold",44),fill=NAU,anchor="lm");q.rounded_rectangle((60,232,800,322),14,fill=(255,255,255,255),outline=(226,170,164,255),width=4);q.text((90,277),"CHỒNG",font=F("BVP-Bold",62),fill=MUC,anchor="lm")
    q.rounded_rectangle((60,342,800,432),14,fill=(255,250,248,255),outline=(226,170,164,255),width=4)
    if ten2:q.text((90,387),"VỢ (không ghi, vẫn có phần)",font=F("BVP-Bold",48),fill=XANH,anchor="lm")
    for i,w in enumerate((700,560)):q.rounded_rectangle((60,460+i*30,60+w,472+i*30),6,fill=(236,196,190,255))
    return bongdo(im)
SO,SO2=so(),so(True)
def giay():
    im=Image.new("RGBA",(900,1000),(0,0,0,0));q=ImageDraw.Draw(im);q.rectangle((0,0,899,999),fill=(255,254,250,255));q.text((450,92),"GIẤY BÁN NHÀ ĐẤT",font=F("BVP-Bold",72),fill=NAU,anchor="mm")
    for i,w in enumerate((760,720,768,640,750,500)):q.rounded_rectangle((66,176+i*52,66+w,192+i*52),8,fill=(222,216,206,255))
    for j,x in enumerate(("CHỒNG KÝ","VỢ KÝ")):
        x0=50+j*410;q.text((x0+195,556),x,font=F("BVP-Bold",52),fill=NAU,anchor="mm");q.rounded_rectangle((x0,600,x0+390,890),18,outline=NAU,width=6,fill=(250,246,236,255))
    return bongdo(im)
GI=giay();GX,GY=60,300   # góc giấy (chưa tính lề bóng 30)
def kyten(i):
    im=Image.new("RGBA",(330,190),(0,0,0,0));q=ImageDraw.Draw(im);r=np.random.default_rng(i+9);a=r.uniform(.8,1.3,3);P=[(24+280*u,95+58*math.sin(u*14*a[0]+i)*(1-u*.5)+18*math.sin(u*31*a[1])) for u in np.linspace(0,1,120)];q.line(P,fill=MUC,width=11,joint="curve");return np_rgba(im)
KY=[kyten(0),kyten(4)]
def but():   # cây bút, ngòi ở góc dưới trái
    s=3;im=Image.new("RGBA",(260*s,260*s),(0,0,0,0));q=ImageDraw.Draw(im);L=lambda a,b,w,c:q.line((a[0]*s,a[1]*s,b[0]*s,b[1]*s),fill=c,width=w*s)
    L((46,214),(216,44),34,(24,60,150,255));L((60,200),(84,176),34,(240,200,90,255));q.ellipse(((216-17)*s,(44-17)*s,(216+17)*s,(44+17)*s),fill=(24,60,150,255));q.polygon([(34*s,202*s),(58*s,226*s),(8*s,252*s)],fill=(236,226,206,255));q.polygon([(17*s,234*s),(25*s,242*s),(8*s,252*s)],fill=(20,20,40,255));return np_rgba(im.resize((260,260),Image.LANCZOS))
BUT=but()
def ky(f,j,u,y=0):   # chữ ký hiện theo tỉ lệ u, bút chạy theo
    x0,y0=GX+80+j*410,GY+650+y
    if u<=0:return
    o=KY[j];n=max(2,int(330*min(1,u)));blit(f,o[:,:n],x0,y0)
    if u<1:blit(f,BUT,x0+n-10,y0+95-252+26*math.sin(u*40))
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV,XX=dau(1),dau(0)
def moc(s,c=DO,z=110):   # con dấu viền
    f_=F("BVP-Bold",z);w=int(f_.getlength(s))+90;h=int(z*1.6);im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((4,4,w-5,h-5),22,fill=(255,252,244,245),outline=c,width=12);q.text((w/2,h/2-z*.04),s,font=f_,fill=c,anchor="mm");return np_rgba(im)
def dong(f,o,cx,cy,t,t0,rot):   # đóng dấu rơi xuống
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.08),1+.9*(1-min(1,q/.16))**2,rot)
M1=the("Sổ chỉ ghi tên chồng",VANG,z=78);M2=the("Vợ không ký, bán được không?",DO,TR,60)
C1=the("Mua sau khi cưới",VANG,z=74);CC=moc("CỦA CHUNG",XANH,112);C2=the("Một tên, vẫn là của hai người",TR,NAU,60)
K1=the("Bán nhà đất của chung",VANG,z=72);TH=moc("THIẾU",DO,72);K2=the("Phải thoả thuận bằng văn bản",XANH,TR,58);K3=the("Thiếu một người, dễ ra toà",DO,TR,64)
R0=the("Khi nào là của riêng?",VANG,z=76);RR=moc("CỦA RIÊNG",MUC,104);R3=the("Phải có giấy tờ chứng minh",DO,TR,64)
Q0=the("Sổ một tên? Hỏi 3 câu",VANG,z=80);U1=the("Đủ hai chữ ký",XANH,TR,92);U2=the("Yên tâm xuống tiền",VANG,NAU,78)
k1=the("0974 074 069",HO,(255,224,120,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",XANH,TR,60)
def oth(hinh,s,w=450,h=560):
    im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,h-1),32,fill=TR);o=Image.open(KH+hinh).convert("RGBA");o.thumbnail((w-70,h-210),Image.LANCZOS);im.alpha_composite(o,((w-o.width)//2,34))
    for j,x in enumerate(s.split("\n")):q.text((w/2,h-140+j*62),x,font=F("BVP-Bold",50),fill=NAU,anchor="mm")
    return bongdo(im)
TK1,TK2=oth("gia_dinh/ba.png","Được thừa kế\nriêng"),oth("canh_doi_nguoi/nhan_loc.png","Được cho\nriêng")
def cau(i,s):
    im=Image.new("RGBA",(940,210),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,939,209),30,fill=TR);q.ellipse((30,45,150,165),fill=HO);q.text((90,103),str(i),font=F("BVP-Bold",76),fill=TR,anchor="mm");L=s.split("\n")
    for j,x in enumerate(L):q.text((185,105+(j-(len(L)-1)/2)*66),x,font=F("BVP-Bold",56),fill=NAU,anchor="lm")
    return bongdo(im)
V3=[cau(1,"Đất này có từ năm nào?"),cau(2,"Anh chị cưới năm nào?"),cau(3,"Cả hai có cùng ký không?")]
NC,NL,NV,NU=png("cam_xuc/nam_vui.png",430),png("cam_xuc/nu_lo.png",470),png("cam_xuc/nam_vui.png",400),png("cam_xuc/nu_vui.png",400)
NH,NO,NM=png("do_vat/nhan_cuoi.png",250),png("do_vat/nha.png",330),png("canh_doi_nguoi/mua_nha.png",760)
sub=Sub(seg,TR,VANG,(58,26,20,250),fn="BVP-Bold",size=56,y=1735,w=920)
def canhhinh(c,t):
    i=N.index(c);a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        blit(f,SO,80,330-0*q);pop(f,M1,540,190,t,-1);w=t-fr(0,.45)
        blit(f,NC,90,1060+5*math.sin(t*3));blit(f,NL,590,1020+5*math.sin(t*3+1))
        pop(f,M2,540,1545,t,-1 if t<.05 else fr(0,.42)) if t>=.05 else blit(f,M2,540-M2.shape[1]/2,1545-M2.shape[0]/2)
    if c=="chung":
        pop(f,C1,540,170,t,a+.1);p=ease((q-.3)/1.2);blit(f,NH,110,330);x=int(390+230*p);cv2.arrowedLine(f,(390,450),(max(400,x),450),(60,60,200),14,cv2.LINE_AA,tipLength=.25) if p>0 else 0;pop(f,NO,840,440,t,fr(1,.18))
        z=t-fr(1,.62);blit(f,SO2 if z>0 else SO,80,790);dong(f,CC,540,705,t,fr(1,.44),-6)
        pop(f,C2,540,1510,t,fr(1,.78))
    if c=="ky":
        blit(f,GI,GX,GY);ky(f,0,(t-a-.4)/1.1);w=t-fr(2,.60)
        if w>-.1:
            o=.5+.5*math.sin(t*7);x0,y0=GX+30+460,GY+30+600;cv2.rectangle(f,(x0+6,y0+6),(x0+384,y0+284),(60,60,int(200+50*o)),14)
        dong(f,TH,GX+30+655,GY+775,t,fr(2,.62),8);pop(f,K1,540,150,t,a+.1);pop(f,K2,540,1420,t,fr(2,.28)) if t<fr(2,.70) else pop(f,K3,540,1420,t,fr(2,.70))
    if c=="rieng":
        pop(f,R0,540,170,t,a+.1);pop(f,TK1,290,620,t,fr(3,.06),-2);pop(f,TK2,790,620,t,fr(3,.26),2);dong(f,RR,540,1060,t,fr(3,.48),-5);pop(f,R3,540,1350,t,fr(3,.70))
    if c=="hoi":
        pop(f,Q0,540,220,t,a+.2);tt=[fr(5,.02),fr(5,.36),fr(5,.68)]
        for j,o in enumerate(V3):pop(f,o,540,510+j*280,t,tt[j])
    if c=="du":
        blit(f,GI,GX,GY);ky(f,0,1);ky(f,1,(t-a-.15)/.8);pop(f,U1,540,150,t,a+.15);pop(f,VV,GX+30+215,GY+930,t,a+.2);pop(f,VV,GX+30+625,GY+930,t,a+1);pop(f,U2,540,1440,t,fr(6,.5))
    if c=="ket":
        blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.32
    if i and q<1:g=canhhinh(N[i-1],T[c][0]-.001);x=int(W*ease(q));f=np.hstack([g[:,x:],f[:,:x]])
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.5,fr(1,.35),fr(1,.6),T["chung"][1]-.4,a_:=T["ky"][0]+1,fr(2,.5),T["ky"][1]-.4,fr(3,.4),T["rieng"][1]-.4,fr(5,.5),T["hoi"][1]-.3,T["du"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,77);n.nen([(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)],[69,72,76,79,81,84],beat=(0,1.1,2.2,3.3),step=4.4,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    for p in(fr(1,.44),fr(2,.62),fr(3,.48)):n.cop(p+.1,.28)
    n.but(T["ky"][0]+.4,1.1,.05);n.but(T["du"][0]+.15,.8,.05)
    for p in(fr(0,.42),fr(1,.18),fr(1,.78),fr(2,.28),fr(3,.70),fr(5,.02),fr(5,.36),fr(5,.68),fr(6,.5),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd7.wav");xuat(k,frame,D,"am_nd7.wav");print(D)
