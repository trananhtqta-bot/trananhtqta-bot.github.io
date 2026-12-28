from lib import *
# Két sắt ngân hàng: sổ gốc nằm trong két, ba bên cùng ra lấy
KH="/home/claude/v/kho/";k="nd11";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
XD=(22,40,92,255);TR=(255,255,255,255);DO=(214,46,56,255);XANH=(14,128,98,255);VANG=(255,214,84,255);XAM=(92,108,140,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=XD,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
def moc(s,c=DO,z=96):
    f_=F("BVP-Bold",z);w=int(f_.getlength(s))+80;h=int(z*1.6);im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((4,4,w-5,h-5),22,fill=(255,255,255,250),outline=c,width=12);q.text((w/2,h/2-z*.04),s,font=f_,fill=c,anchor="mm");return np_rgba(im)
def dong(f,o,cx,cy,t,t0,rot):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.08),1+.9*(1-min(1,q/.16))**2,rot)
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV,XX=dau(1),dau(0)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# ---- phòng ngân hàng: tường xanh nhạt, đèn thả, sàn gạch
s=2;im=Image.new("RGB",(W*s,H*s),(196,224,246));q=ImageDraw.Draw(im)
for i,x in enumerate(range(0,W,180)):q.rectangle((x*s,0,(x+90)*s,1560*s),fill=(206,231,249))
q.rectangle((0,1560*s,W*s,H*s),fill=(74,104,162));q.rectangle((0,1560*s,W*s,1580*s),fill=(48,74,130))
for x in range(-600,1700,170):q.line((540*s+(x-540)*s*.55,1580*s,x*s,H*s),fill=(92,124,182),width=4*s)
for y in(1650,1760):q.line((0,y*s,W*s,y*s),fill=(92,124,182),width=4*s)
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
# ---- két sắt
def ket(mo):
    s=2;w,h=760,800;im=Image.new("RGBA",((w+20)*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    for x in(70,w-150):rr(x,730,x+80,800,8,(40,54,92,255))
    rr(0,0,w,750,36,(70,88,132,255));rr(16,16,w-16,734,28,(96,118,166,255))
    if mo:rr(60,60,w-60,690,16,(28,38,70,255));rr(60,560,w-60,576,2,(70,88,132,255));return np_rgba(im.resize((w+20,h),Image.LANCZOS))
    return np_rgba(im.resize((w+20,h),Image.LANCZOS))
def cua(goc):   # cánh cửa két, tay quay xoay góc goc
    s=2;w,h=640,630;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);rr=lambda a,b,c,d,r,col:q.rounded_rectangle((a*s,b*s,c*s,d*s),r*s,fill=col)
    rr(0,0,w,h,20,(124,148,196,255));rr(18,18,w-18,h-18,14,(150,174,218,255))
    for x in(50,w-50):
        for y in(50,h-50):q.ellipse(((x-13)*s,(y-13)*s,(x+13)*s,(y+13)*s),fill=(96,118,166,255))
    cx,cy=w/2,350
    for i in range(3):
        a=goc+i*2.0944;q.line((cx*s,cy*s,(cx+150*math.cos(a))*s,(cy+150*math.sin(a))*s),fill=(70,88,132,255),width=26*s);x,y=cx+150*math.cos(a),cy+150*math.sin(a);q.ellipse(((x-26)*s,(y-26)*s,(x+26)*s,(y+26)*s),fill=VANG)
    q.ellipse(((cx-62)*s,(cy-62)*s,(cx+62)*s,(cy+62)*s),fill=(70,88,132,255));q.ellipse(((cx-36)*s,(cy-36)*s,(cx+36)*s,(cy+36)*s),fill=VANG)
    rr(cx-190,66,cx+190,150,14,XD);q.text((cx*s,106*s),"NGÂN HÀNG",font=F("BVP-Bold",52*s),fill=TR,anchor="mm");return np_rgba(im.resize((w,h),Image.LANCZOS))
KM,KD=ket(1),ket(0);CUA=[cua(i*2.0944/12) for i in range(12)]
def so(w=470,goc=True,ten=True):
    s=2;h=int(w*1.32);im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);c=DO if goc else (140,140,146,255);v_=(255,220,110,255) if goc else (226,226,228,255);u=w/470
    q.rounded_rectangle((0,0,w*s-1,h*s-1),14*s*u,fill=c if goc else (244,244,244,255));q.rounded_rectangle((20*s*u,20*s*u,(w-20*u)*s,(h-20*u)*s),10*s*u,outline=v_ if goc else c,width=int(6*s*u),fill=c)
    q.regular_polygon((w/2*s,h*.27*s,68*u*s),5,fill=v_);q.text((w/2*s,h*.52*s),"SỔ ĐỎ",font=F("BVP-Bold",int(104*u*s)),fill=v_,anchor="mm");q.text((w/2*s,h*.66*s),"(minh hoạ)",font=F("BVP-Medium",int(42*u*s)),fill=v_,anchor="mm")
    if ten:q.rounded_rectangle((50*u*s,h*.77*s,(w-50*u)*s,h*.91*s),12*s*u,fill=v_);q.text((w/2*s,h*.835*s),"SỔ GỐC" if goc else "PHÔ TÔ",font=F("BVP-Bold",int(66*u*s)),fill=c if goc else (70,70,76,255),anchor="mm")
    return np_rgba(im.resize((w,h),Image.LANCZOS))
SG,SP=so(470),so(470,False);SN=so(330);
def vket(f,x,y,mo,t=0,co=True,sc=1.0):   # mo 0..1
    o=np.zeros((800,1100,4),np.uint8)   # vẽ thẳng lên khung cho nhanh
    blit(f,KM if mo>0 else KD,x,y)
    if co:blit(f,SN,x+215,y+120)
    if mo<1:
        u=1-mo;c_=CUA[int(t*0)%12] if mo<=0 else CUA[min(11,int(mo*30))]
        w=max(24,int(640*math.cos(mo*math.pi/2)));z=cv2.resize(c_,(w,630),interpolation=cv2.INTER_AREA);blit(f,z,x+60,y+60)
    else:cv2.rectangle(f,(int(x+34),int(y+60)),(int(x+62),int(y+690)),(196,148,124),-1)
def nguoi(o,ten,w=300,h=430,c=XD):
    im=Image.new("RGBA",(w*2,h*2),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*2-1,h*2-1),56,fill=TR);q.rounded_rectangle((0,(h-92)*2,w*2-1,h*2-1),56,fill=c);q.rectangle((0,(h-92)*2,w*2-1,(h-50)*2),fill=c);q.text((w,(h-48)*2),ten,font=F("BVP-Bold",88 if len(ten)<8 else 78),fill=TR,anchor="mm")
    a=np_rgba(im.resize((w,h),Image.LANCZOS));H_=h-112;sc=min(H_/o.shape[0],(w-24)/o.shape[1]);o=cv2.resize(o,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);y=h-92-o.shape[0];x=(w-o.shape[1])//2;r=a[y:y+o.shape[0],x:x+o.shape[1]];m=o[...,3:]/255.;r[...,:3]=(r[...,:3]*(1-m)+o[...,:3]*m).astype(np.uint8);return a
def nhabank():
    s=2;w,h=420,400;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.polygon([(10*s,130*s),(210*s,10*s),(410*s,130*s)],fill=(70,100,170,255));q.rectangle((24*s,130*s,396*s,162*s),fill=(110,142,206,255))
    for x in(50,140,230,320):q.rectangle((x*s,170*s,(x+50)*s,340*s),fill=(150,178,228,255))
    q.rectangle((10*s,344*s,410*s,396*s),fill=(70,100,170,255));q.ellipse((180*s,56*s,240*s,116*s),fill=VANG);return np_rgba(im.resize((w,h),Image.LANCZOS))
BANK=nhabank();VUI=png("cam_xuc/nam_vui.png",470);NGAC=png("cam_xuc/nam_ngac_nhien.png",470);LO=png("cam_xuc/nam_lo.png",470);BO=png("gia_dinh/bo.png",620);TIEN=png("do_vat/vang_tien.png",210);NHA=png("do_vat/nha.png",560);NM=png("canh_doi_nguoi/mua_nha.png",760)
N1=nguoi(VUI,"MÌNH",c=XANH);N1L=nguoi(LO,"MÌNH",c=XANH);N2=nguoi(BO,"CHỦ NHÀ",c=(206,110,30,255));N3=nguoi(BANK,"NGÂN HÀNG")
def mui(f,x0,y0,x1,y1,p,c=(92,40,22),net=False):
    if p<=0:return
    x,y=x0+(x1-x0)*p,y0+(y1-y0)*p;n=12
    if net:
        for i in range(int(n*p)):
            a,b=i/n,(i+.55)/n;cv2.line(f,(int(x0+(x1-x0)*a),int(y0+(y1-y0)*a)),(int(x0+(x1-x0)*b),int(y0+(y1-y0)*b)),c,12,cv2.LINE_AA)
    else:cv2.line(f,(int(x0),int(y0)),(int(x),int(y)),c,14,cv2.LINE_AA)
    a=math.atan2(y1-y0,x1-x0);cv2.fillPoly(f,[np.int32([(x+30*math.cos(a),y+30*math.sin(a)),(x+34*math.cos(a+2.3),y+34*math.sin(a+2.3)),(x+34*math.cos(a-2.3),y+34*math.sin(a-2.3))])],c,cv2.LINE_AA)
M1=the("Ưng căn này lắm rồi!",XANH,TR,82);M2=the("Sao chỉ có bản phô tô?",DO,TR,82)
S1=the("Sổ gốc đâu?",XD,TR,100);S2=the("Đang ở ngân hàng, anh ạ",TR,DO,72)
H1=the("Nhà đang thế chấp",XD,TR,86);H2=the("Có mua được không?",TR,XD,74);H3=moc("ĐƯỢC",XANH,130);H4=the("nhưng ngân hàng phải đồng ý",VANG,XD,64);H5=the("Khoản 5 Điều 321 Bộ luật Dân sự 2015",(22,40,92,240),TR,38)
R1=the("Đáng sợ nhất",DO,TR,92);R2=the("Tiền đưa thẳng cho chủ nhà",TR,XD,64);R3=the("Lỡ họ không trả nợ…",TR,DO,64);R4=moc("SỔ VẪN Ở TRONG KÉT",DO,72)
L1=the("Cả 3 bên cùng ra ngân hàng",XANH,TR,68)
def giayno():
    s=2;w,h=780,400;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),20*s,fill=(255,253,244,255),outline=(206,196,170,255),width=5*s);q.text((w/2*s,78*s),"GIẤY THOẢ THUẬN 3 BÊN",font=F("BVP-Bold",54*s),fill=XD,anchor="mm")
    q.text((60*s,196*s),"Còn nợ:",font=F("BVP-Bold",60*s),fill=XAM,anchor="lm");q.rounded_rectangle((320*s,150*s,720*s,240*s),12*s,fill=(255,236,160,255));q.text((520*s,194*s),"ghi rõ số tiền",font=F("BVP-Bold",50*s),fill=DO,anchor="mm")
    for i in range(3):q.line(((60+i*235)*s,340*s,(250+i*235)*s,340*s),fill=XAM,width=5*s)
    return np_rgba(im.resize((w,h),Image.LANCZOS))
GN=giayno()
def buoc(n,s_,c=XD):
    s=2;w,h=960,132;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w*s-1,h*s-1),26*s,fill=TR);q.ellipse((18*s,16*s,118*s,116*s),fill=c);q.text((68*s,64*s),str(n),font=F("BVP-Bold",68*s),fill=TR,anchor="mm");q.text((146*s,64*s),s_,font=F("BVP-Bold",56*s),fill=XD,anchor="lm");return np_rgba(im.resize((w,h),Image.LANCZOS))
B_=[buoc(1,"Tiền trả thẳng vào khoản nợ"),buoc(2,"Lấy sổ ra, xoá thế chấp"),buoc(3,"Công chứng, sang tên",XANH)]
D1=the("Trước khi đặt cọc",XD,TR,84);D2=the("Xin xem SỔ GỐC",VANG,XD,96)
k1=the("0974 074 069",XD,VANG,118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",DO,TR,60)
sub=Sub(seg,TR,VANG,(22,40,92,250),fn="BVP-Bold",size=56,y=1735,w=920)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        tm=fr(0,.72);blit(f,NHA,540-NHA.shape[1]/2,400)
        if t<tm:pop(f,M1,540,240,t,-1);blit(f,VUI,560,1090+5*math.sin(t*3))
        else:
            pop(f,M2,540,240,t,tm);blit(f,NGAC,560,1090);z=back(min(1,(t-tm)/.4));blit(f,SP,90,1700-1000*z*.98,1,1,-5)
    if c=="ket_sat":
        tm=fr(1,.42);pop(f,S1,540,200,t,a+.15);u=ease((t-tm)/.8);vket(f,160,560,u,t);pop(f,S2,540,390,t,fr(1,.55))
    if c=="hoi":
        vket(f,160,700,0,t);pop(f,H1,540,190,t,a+.1);pop(f,H2,540,340,t,fr(2,.32));dong(f,H3,540,520,t,fr(2,.60),-5);pop(f,H4,540,1290,t,fr(2,.72));pop(f,H5,540,1470,t,fr(2,.72)+.3)
    if c=="so":
        pop(f,R1,540,180,t,a+.1);t1=fr(3,.18);t2=fr(3,.62)
        blit(f,N1 if t<t2 else N1L,60,480);blit(f,N2,720,480);u=ease((t-t1)/1.0);mui(f,385,700,670,700,u,(60,120,20));pop(f,R2,540,370,t,t1)
        if t>t1:blit(f,TIEN,60+150-TIEN.shape[1]/2+660*u,620-150*math.sin(math.pi*u),1 if u<1 else max(0,1-(t-t1-1)/.4),.8)
        blit(f,N3,390,1080);mui(f,860,940,730,1230,ease((t-fr(3,.42))/.5),(60,50,210),True);blit(f,SN,60,1070,1,.92)
        if t>t2:pop(f,XX,810,1080,t,t2);pop(f,R3,540,990,t,t2) if 0 else None
        dong(f,R4,540,1588,t,fr(3,.80),-2)
    if c=="lam":
        if t<A[5]-.2:
            pop(f,L1,540,200,t,a+.1)
            for i,(o,p) in enumerate(((N1,.30),(N2,.38),(N3,.46))):
                z=ease((t-fr(4,p))/.35);blit(f,o,50+i*340,360+260*(1-z),z)
            pop(f,GN,540,1060,t,fr(4,.62));[pop(f,VV,240+i*235,1370,t,fr(4,.80)+i*.2) for i in range(3)]
        else:
            u=ease((t-fr(5,.36))/.7);vket(f,160,760,u,t,t<fr(5,.46));z=ease((t-fr(5,.46))/.5)
            for o,y,p in zip(B_,(190,345,500),(-.05,.32,.70)):pop(f,o,540,y,t,fr(5,p))
            if z>0:blit(f,SN,160+215+0*z,880-40*z+0,1,1+.45*z,-4*z)
            if t<fr(5,.36):blit(f,TIEN,540-TIEN.shape[1]/2,640+520*ease((t-fr(5,.05))/.8),1-ease((t-fr(5,.05)-.7)/.3))
            pop(f,VV,780,1230,t,fr(5,.82))
    if c=="dan":
        pop(f,D1,540,190,t,a+.1);pop(f,D2,540,350,t,fr(6,.40));z=ease((t-a)/.4);blit(f,SG,50,620+300*(1-z),z,1,2);z=ease((t-a-.15)/.4);blit(f,SP,560,620+300*(1-z),z,.94,-3)
        pop(f,VV,285,1330,t,fr(6,.52));pop(f,XX,795,1330,t,fr(6,.84))
    if c=="ket":
        blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.4,fr(1,.3),fr(1,.42)+.35,T["ket_sat"][1]-.4,fr(2,.5),T["hoi"][1]-.4,fr(3,.3),fr(3,.55),T["so"][1]-.4,fr(4,.55),A[5]-.5,fr(5,.12),fr(5,.42),B[5]-.1,T["dan"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,143);n.nen([(43,55,59,62),(48,55,60,64),(45,57,60,64),(41,53,57,60)],[67,71,72,74,76,79],beat=(0,.75,1.5,2.25,3.0),step=4.2,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.giay(fr(0,.72),.14);n.cop(fr(1,.42),.25);n.giay(fr(1,.42)+.1,.1,.8);n.cop(fr(2,.60)+.1,.3);n.cop(fr(3,.80)+.1,.3);n.cop(fr(5,.36),.25)
    for p in(fr(1,.55),fr(2,.72),fr(3,.18),fr(4,.30),fr(4,.38),fr(4,.46),fr(4,.62),fr(4,.80),fr(5,.32),fr(5,.70),fr(5,.82),fr(6,.40),fr(6,.52),fr(6,.84),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd11.wav");xuat(k,frame,D,"am_nd11.wav");print(D)
