from lib import *
# Lịch bloc và ngăn tủ: cất giấy vào tủ, tờ lịch rơi 3 năm, trên sổ vẫn tên người cũ
KH="/home/claude/v/kho/";k="nd10";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAU=(74,34,30,255);TR=(255,255,255,255);DO=(206,44,52,255);XANH=(26,128,92,255);VANG=(255,212,84,255);KEM=(255,249,234,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=NAU,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
def moc(s,c=DO,z=96):
    f_=F("BVP-Bold",z);w=int(f_.getlength(s))+80;h=int(z*1.6);im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((4,4,w-5,h-5),22,fill=(255,252,244,250),outline=c,width=12);q.text((w/2,h/2-z*.04),s,font=f_,fill=c,anchor="mm");return np_rgba(im)
def dong(f,o,cx,cy,t,t0,rot):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.08),1+.9*(1-min(1,q/.16))**2,rot)
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV=dau(1,110)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# ---- tường giấy vàng mù tạt kẻ sọc, chân tường gỗ
s=2;im=Image.new("RGB",(W*s,H*s),(244,190,92));q=ImageDraw.Draw(im)
for x in range(0,W,108):q.rectangle((x*s,0,(x+54)*s,H*s),fill=(248,200,108))
q.rectangle((0,1520*s,W*s,H*s),fill=(150,74,56));q.rectangle((0,1520*s,W*s,1544*s),fill=(188,100,72))
for x in range(60,W,192):q.rounded_rectangle((x*s,1590*s,(x+150)*s,1890*s),10*s,outline=(128,60,46),width=6*s)
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
# ---- tủ ngăn kéo
def tu():
    s=2;w,h=820,760;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    for x in(70,w-110):rr(x,700,x+40,760,6,(92,44,34,255))
    rr(20,20,w-20,715,16,(166,86,58,255));rr(0,0,w,46,12,(196,110,76,255));rr(60,86,w-60,330,8,(70,32,26,255));rr(60,380,w-60,660,10,(186,100,68,255));rr(82,402,w-82,638,8,(172,88,60,255));q.ellipse(((w/2-28)*s,492*s,(w/2+28)*s,548*s),fill=(250,206,96,255));return np_rgba(im.resize((w,h),Image.LANCZOS))
def ngan():
    s=2;w,h=740,270;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),12*s,fill=(206,118,80,255));q.rounded_rectangle((22*s,22*s,(w-22)*s,(h-22)*s),8*s,fill=(186,100,68,255));q.ellipse(((w/2-28)*s,107*s,(w/2+28)*s,163*s),fill=(250,206,96,255));return np_rgba(im.resize((w,h),Image.LANCZOS))
TU,NG=tu(),ngan()
def hoso():
    s=2;w,h=520,360;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),14*s,fill=(255,252,240,255),outline=(206,190,160,255),width=4*s);q.text((w/2*s,62*s),"HỢP ĐỒNG",font=F("BVP-Bold",58*s),fill=DO,anchor="mm");q.text((w/2*s,124*s),"MUA BÁN ĐẤT",font=F("BVP-Bold",46*s),fill=NAU,anchor="mm")
    for i,a in enumerate((420,380)):q.rounded_rectangle((50*s,(178+i*40)*s,(50+a)*s,(190+i*40)*s),6*s,fill=(222,212,190,255))
    q.ellipse((350*s,220*s,470*s,340*s),outline=DO,width=8*s);q.text((410*s,280*s),"ĐÃ KÝ",font=F("BVP-Bold",30*s),fill=DO,anchor="mm");return np_rgba(im.resize((w,h),Image.LANCZOS))
HS=hoso()
def vetu(f,t,t0):   # hồ sơ rơi vào ngăn, ngăn đóng lại
    x,y=130,770;blit(f,TU,x,y);u=ease((t-t0)/.8);z=ease((t-t0-.9)/.45);yy=430+430*u
    e=(1-z)
    if z<1:
        o=HS;cat=int(max(0,min(o.shape[0],(y+86+90)+e*0+170-yy)));c2=o[:cat] if u>.02 else o
        blit(f,c2,540-o.shape[1]/2,yy)
    blit(f,NG,170,y+70+88*e,1,1+.03*e)
# ---- tờ lịch bloc
def lich(to,nho,tren,w=560,h=640,c=DO):
    s=2;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),24*s,fill=KEM);q.rounded_rectangle((0,0,w*s-1,132*s),24*s,fill=c);q.rectangle((0,90*s,w*s-1,132*s),fill=c);q.text((w/2*s,64*s),tren,font=F("BVP-Bold",(62 if len(tren)<8 else 48)*s),fill=TR,anchor="mm")
    z=300
    while F("BVP-Bold",z).getlength(to)>w-70:z-=10
    q.text((w/2*s,(h*.56)*s),to,font=F("BVP-Bold",z*s),fill=c,anchor="mm")
    if nho:q.text((w/2*s,(h-64)*s),nho,font=F("BVP-Bold",52*s),fill=NAU,anchor="mm")
    return np_rgba(im.resize((w,h),Image.LANCZOS))
NAM=[lich(str(y),"","NĂM") for y in(2023,2024,2025,2026)]
NGAY=[lich(str(i),"ngày","SAU CÔNG CHỨNG",c=DO if i>24 else XANH) for i in range(1,31)]
DE=np_rgba(Image.new("RGBA",(560,640),(226,206,170,255)))
def bloc(f,L,x,y,t,T0,sc=1):   # L tờ; T0 thời điểm xé từng tờ
    for d in(24,12):cv2.rectangle(f,(int(x-280+d*.6),int(y+d)),(int(x+280+d*.6),int(y+640+d)),(150-d*2,190-d*2,216-d*2),-1)
    i=sum(t>=z for z in T0);blit(f,L[min(i,len(L)-1)],x-280,y)
    for j,z in enumerate(T0):
        p=(t-z)/.75
        if 0<=p<1:blit(f,L[j],x-280-520*p*(1 if j%2 else -1),y-260*math.sin(p*2.4)+900*p*p,1-p**3,1-.25*p,(-1 if j%2 else 1)*70*p)
    for a in(-150,150):cv2.circle(f,(int(x+a),int(y+4)),20,(40,60,80),-1,cv2.LINE_AA)
def so(ten,mau,soat=False):
    s=2;w,h=860,860;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((14*s,18*s,w*s-1,h*s-1),24*s,fill=(110,50,30,80));q.rounded_rectangle((0,0,(w-16)*s,(h-18)*s),24*s,fill=(200,40,54,255));q.rounded_rectangle((26*s,26*s,(w-42)*s,(h-44)*s),14*s,fill=(255,250,236,255))
    q.text((422*s,104*s),"SỔ ĐỎ",font=F("BVP-Bold",84*s),fill=(200,40,54,255),anchor="mm");q.text((422*s,176*s),"(sổ minh hoạ)",font=F("BVP-Medium",38*s),fill=(120,104,96,255),anchor="mm")
    for i,(a,b) in enumerate((("Người sử dụng đất",ten),("Thửa đất số","123"),("Diện tích","80 m²"))):
        y=270+i*182;q.text((70*s,y*s),a,font=F("BVP-Medium",42*s),fill=(120,84,74,255),anchor="lm");q.text((70*s,(y+66)*s),b,font=F("BVP-Bold",66*s),fill=mau if i==0 else NAU,anchor="lm")
        if i<2:q.line((70*s,(y+122)*s,770*s,(y+122)*s),fill=(222,206,176,255),width=4*s)
    return np_rgba(im.resize((w,h),Image.LANCZOS))
S1,S2_=so("Chủ cũ",DO),so("Tên của mình",XANH)
M1=the("Công chứng xong rồi!",XANH,TR,84);M2=the("Quên sang tên…",DO,TR,100)
Y1=the("3 năm sau, mang ra bán",NAU,TR,74);Y2=moc("VẪN TÊN NGƯỜI CŨ",DO,84)
L1=the("Trong vòng 30 ngày",NAU,TR,88);L2=the("phải đi đăng ký sang tên",TR,NAU,66);L3=the("Quá hạn: có thể bị phạt",DO,TR,64);L4=moc("2 đến 3 triệu đồng",DO,82);L5=the("Điều 133 Luật Đất đai 2024 · Nghị định 123/2024",(74,34,30,240),TR,34)
E0=the("Đáng lo hơn tiền phạt",NAU,TR,80);E1=the("Cần bán",TR,DO,66);E2=the("Cần vay",TR,DO,66);E3=the("Phải đi tìm chủ cũ!",DO,TR,80)
def dt():
    s=2;w,h=420,640;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    rr(0,0,w-1,h-1,52,(50,26,24,255));rr(16,16,w-17,h-17,40,(255,246,226,255));q.ellipse((140*s,80*s,280*s,220*s),fill=(244,190,92,255));q.text((210*s,146*s),"?",font=F("BVP-Bold",100*s),fill=NAU,anchor="mm");q.text((210*s,280*s),"Chủ cũ",font=F("BVP-Bold",64*s),fill=NAU,anchor="mm");q.text((210*s,352*s),"Không liên lạc",font=F("BVP-Bold",44*s),fill=DO,anchor="mm");q.text((210*s,404*s),"được",font=F("BVP-Bold",44*s),fill=DO,anchor="mm")
    q.ellipse((155*s,470*s,265*s,580*s),fill=DO);q.arc((178*s,506*s,242*s,566*s),200,340,fill=TR,width=14*s);return np_rgba(im.resize((w,h),Image.LANCZOS))
DT=dt()
LA0=the("Làm luôn cho xong",NAU,TR,88)
def tuan():
    s=2;w,h=960,470;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),28*s,fill=KEM);q.rounded_rectangle((0,0,w*s-1,110*s),28*s,fill=DO);q.rectangle((0,80*s,w*s-1,110*s),fill=DO);q.text((w/2*s,54*s),"TUẦN NÀY",font=F("BVP-Bold",60*s),fill=TR,anchor="mm")
    for i,x in enumerate(("T2","T3","T4","T5","T6","T7")):
        a=24+i*153;q.rounded_rectangle((a*s,140*s,(a+140)*s,440*s),18*s,fill=(255,236,200,255));q.text(((a+70)*s,190*s),x,font=F("BVP-Bold",56*s),fill=NAU,anchor="mm")
    return np_rgba(im.resize((w,h),Image.LANCZOS))
TUAN=tuan();W1=the("T2: ký công chứng",TR,NAU,62);W2=the("T4: nộp hồ sơ sang tên",XANH,TR,66)
R0=the("Nhận sổ, soát lại 3 thứ",NAU,TR,80)
k1=the("0974 074 069",NAU,VANG,118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",DO,TR,60)
NM=png("canh_doi_nguoi/mua_nha.png",760);VUI=png("cam_xuc/nam_vui.png",400);NGAC=png("cam_xuc/nam_ngac_nhien.png",400);LOA=png("cam_xuc/nam_lo.png",430);BUON=png("cam_xuc/nam_buon.png",400)
sub=Sub(seg,TR,VANG,(74,34,30,250),fn="BVP-Bold",size=56,y=1735,w=920)
def canhhinh(c,t):
    i=N.index(c);a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        tm=fr(0,.40);vetu(f,t,tm)
        if t<fr(0,.72):pop(f,M1,540,230,t,-1)
        else:pop(f,M2,540,230,t,fr(0,.72))
        blit(f,VUI if t<fr(0,.72) else NGAC,650,380+4*math.sin(t*3)) if t>tm+1.2 else None
    if c=="nam":
        ts=[a+.35+j*.42 for j in range(3)];tb=fr(1,.42)
        if t<tb:pop(f,Y1,540,230,t,a);bloc(f,NAM,540,480,t,ts)
        else:
            z=ease((t-tb)/.4);pop(f,Y1,540,230,t,a);blit(f,S1,110,370+500*(1-z),z);dong(f,Y2,540,1330,t,fr(1,.74),-4)
    if c=="luat":
        t0_=fr(2,.12);t1_=fr(2,.52);bloc(f,NGAY,540,420,t,[t0_+(t1_-t0_)*j/29 for j in range(29)]);pop(f,L1,540,170,t,fr(2,.16));pop(f,L2,540,316,t,fr(2,.34));pop(f,L3,540,1170,t,fr(2,.60));dong(f,L4,540,1320,t,fr(2,.78),-3);pop(f,L5,540,1468,t,a+.4)
    if c=="lo":
        pop(f,E0,540,210,t,a+.1);(pop(f,L4,540,700,t,a+.3) if t<fr(3,.5) else None);pop(f,E1,300,400,t,fr(3,.52));pop(f,E2,780,400,t,fr(3,.64));pop(f,E3,540,560,t,fr(3,.76));e=ease((t-fr(3,.76))/.5);blit(f,DT,120+(6*math.sin(t*40) if t%1.2<.5 and e==1 else 0),690+600*(1-e),e);blit(f,LOA,600,1060+4*math.sin(t*2),ease(q/.4))
    if c=="lam":
        pop(f,LA0,540,190,t,a+.1);blit(f,TUAN,60,320+300*(1-ease(q/.4)),ease(q/.4));pop(f,VV,60+24+70,660,t,fr(5,.18));pop(f,VV,60+24+306+70,660,t,fr(5,.55));pop(f,W1,540,890,t,fr(5,.18));pop(f,W2,540,1030,t,fr(5,.55));blit(f,VUI,540-VUI.shape[1]/2,1120,ease((t-fr(5,.6))/.3))
    if c=="nhan":
        pop(f,R0,540,210,t,a+.1);z=ease(q/.45);blit(f,S2_,110,350+500*(1-z),z)
        for j,p in enumerate((.52,.70,.86)):pop(f,VV,850,350+300+j*182,t,fr(6,p))
    if c=="ket":
        blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,fr(0,.40)+.5,fr(0,.40)+.85,T["mo"][1]-.4,fr(1,.2),T["nam"][1]-.4,fr(2,.35),T["luat"][1]-.4,fr(3,.6),T["lo"][1]-.4,fr(5,.4),T["lam"][1]-.4,T["nhan"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,142);n.nen([(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)],[69,72,74,76,79,81],beat=(0,.8,1.6,2.4,3.2),step=4.4,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.giay(fr(0,.4),.1);n.cop(fr(0,.4)+1.25,.3)
    for j in range(3):n.giay(T["nam"][0]+.35+j*.42,.13)
    for j in range(0,29,2):n.giay(fr(2,.12)+(fr(2,.52)-fr(2,.12))*j/29,.05,.2)
    for p in(fr(1,.74),fr(2,.78)):n.cop(p+.1,.28)
    for p in(fr(2,.16),fr(2,.60),fr(3,.52),fr(3,.64),fr(3,.76),fr(5,.18),fr(5,.55),fr(6,.52),fr(6,.70),fr(6,.86),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd10.wav");xuat(k,frame,D,"am_nd10.wav");print(D)
