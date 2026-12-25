from lib import *
# Bản đồ khu đất nhìn từ trên xuống, màu tươi: mảnh vàng ở giữa bị vây, không có đường vào
KH="/home/claude/v/kho/";k="nd6";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAVY=(24,44,56,255);TR=(255,255,255,255);VANG=(255,214,70,255);DO=(218,52,40,255);XANH=(20,132,88,255);CAM=(236,116,30,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=(255,255,255,250),c=NAVY,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=20,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# ---- bản đồ vẽ sẵn (1080x1920), đường cái nằm ngang phía dưới
Z=2
def mai(q,x,y,w,h,col):   # mái nhà nhìn từ trên
    d=tuple(int(c*.78) for c in col);l=tuple(min(255,int(c*1.12)) for c in col)
    q.rectangle([Z*(x+10),Z*(y+12),Z*(x+w+10),Z*(y+h+12)],fill=(96,134,84,255));m=min(w,h)*.42
    A_,B_=(x,y),(x+w,y);C_,D_=(x+w,y+h),(x,y+h)
    if w>=h:P,Q=(x+m,y+h/2),(x+w-m,y+h/2);F_=[([A_,B_,Q,P],l),([D_,C_,Q,P],d),([A_,D_,P],col),([B_,C_,Q],col)]
    else:P,Q=(x+w/2,y+m),(x+w/2,y+h-m);F_=[([A_,D_,Q,P],l),([B_,C_,Q,P],d),([A_,B_,P],col),([D_,C_,Q],col)]
    for p,c in F_:q.polygon([(a*Z,b*Z) for a,b in p],fill=c+(255,))
    q.line([(P[0]*Z,P[1]*Z),(Q[0]*Z,Q[1]*Z)],fill=(255,240,220,255),width=4*Z)
def cay(q,x,y,r):q.ellipse([Z*(x-r+6),Z*(y-r+8),Z*(x+r+6),Z*(y+r+8)],fill=(96,134,84,255));q.ellipse([Z*(x-r),Z*(y-r),Z*(x+r),Z*(y+r)],fill=(70,142,72,255));q.ellipse([Z*(x-r*.6),Z*(y-r*.7),Z*(x+r*.2),Z*(y+r*.1)],fill=(108,176,96,255))
MX0,MY0,MX1,MY1=390,660,700,960   # mảnh đất rao bán
def bando():
    im=Image.new("RGBA",(W*Z,H*Z),(166,206,134,255));q=ImageDraw.Draw(im)
    lo=[(20,330,378,648),(390,330,700,648),(712,330,1060,648),(20,660,378,960),(712,660,1060,960),(20,972,378,1290),(390,972,700,1290),(712,972,1060,1290)]
    for i,(a,b,c,d) in enumerate(lo):q.rounded_rectangle([a*Z,b*Z,c*Z,d*Z],10*Z,fill=((188,220,152,255),(178,212,146,255))[i%2],outline=(250,250,236,255),width=6*Z)
    H_=[(60,390,250,170,(206,84,60)),(440,380,210,190,(70,122,176)),(770,400,240,160,(214,142,60)),(70,710,190,200,(84,130,150)),(800,700,190,210,(196,78,72)),(60,1040,250,170,(222,150,70)),(408,1060,196,170,(188,86,66)),(770,1030,220,190,(76,126,170))]
    for h in H_:mai(q,*h)
    for x,y,r in((340,360,24),(345,610,20),(735,600,22),(1030,370,24),(330,930,24),(300,690,20),(740,930,22),(1035,690,20),(345,1250,24),(420,1265,18),(670,1010,20),(1030,1255,24),(745,1260,20),(420,610,18)):cay(q,x,y,r)
    q.rounded_rectangle([MX0*Z,MY0*Z,MX1*Z,MY1*Z],6*Z,fill=(255,216,84,255),outline=(255,255,255,255),width=8*Z)
    q.rectangle([0,1330*Z,W*Z,1500*Z],fill=(98,104,112,255));q.rectangle([0,1316*Z,W*Z,1330*Z],fill=(222,222,214,255));q.rectangle([0,1500*Z,W*Z,1514*Z],fill=(222,222,214,255))
    for x in range(20,W,130):q.rectangle([x*Z,1411*Z,(x+72)*Z,1420*Z],fill=(250,246,226,255))
    return np_rgba(im.resize((W,H),Image.LANCZOS))[...,:3].copy()
MAP=bando()
def xe(col=(40,90,220)):   # ô tô nhìn từ trên, đầu quay phải
    s=4;im=Image.new("RGBA",(170*s,90*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((6*s,10*s,164*s,84*s),22*s,fill=(50,54,60,120));q.rounded_rectangle((2*s,4*s,160*s,78*s),22*s,fill=(226,60,46,255));q.rounded_rectangle((42*s,12*s,122*s,70*s),12*s,fill=(250,120,96,255));q.polygon([(104*s,14*s),(126*s,20*s),(126*s,62*s),(104*s,68*s)],fill=(40,60,80,255));q.polygon([(52*s,14*s),(36*s,20*s),(36*s,62*s),(52*s,68*s)],fill=(40,60,80,255))
    for y in(14,60):q.ellipse((148*s,y*s,160*s,(y+10)*s),fill=(255,240,160,255))
    return np_rgba(im.resize((170,90),Image.LANCZOS))
XE=xe();XEU=cv2.rotate(XE,cv2.ROTATE_90_COUNTERCLOCKWISE)
M1=the("Đẹp, vuông, rẻ hơn hẳn",VANG,z=70);M2=the("Thiếu một thứ. Thứ gì?",DO,TR,72);GR=the("BÁN RẺ",DO,TR,58)
H1=the("KHÔNG CÓ ĐƯỜNG VÀO",DO,TR,78);DC=the("Đường cái",NAVY,TR,40)
E1=the("“Cứ đi nhờ, xưa nay vẫn thế”",TR,NAVY,58);E2=the("Mai đổi chủ là đổi ý",DO,TR,74)
L1=the("Được yêu cầu mở lối đi hợp lý",XANH,TR,60);L2=the("Thường phải đền bù",VANG,NAVY,60);L3=the("Rộng bao nhiêu: hai bên thoả thuận",TR,NAVY,52)
Q0=the("Trước khi đặt cọc",VANG,z=76);S1=the("Có lối đi trên giấy",XANH,TR,76);S2=the("Đất rẻ mới là rẻ thật",VANG,NAVY,70)
k1=the("0974 074 069",NAVY,(255,214,70,255),118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",CAM,TR,60)
sub=Sub(seg,TR,(255,214,70,255),(18,38,46,250),fn="BVP-Bold",size=56,y=1735,w=920)
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV,XX=dau(1),dau(0)
def tham(f,x0,y0,x1,y1,c,al):
    x0,y0,x1,y1=[int(z) for z in(x0,y0,x1,y1)]
    if al>0 and x1>x0 and y1>y0:r=f[y0:y1,x0:x1];r[:]=cv2.addWeighted(r,1-al,np.full_like(r,c),al,0)
LX0,LX1=640,694   # lối đi chạy dọc mép phải lô dưới
def loi(f,u,t,nhat=False):   # lối đi mở từ đường cái lên mảnh đất
    if u<=0:return
    y=1322-(1322-952)*min(1,u)
    if nhat:
        for yy in range(1300,int(y),-46):cv2.rectangle(f,(LX0+18,yy-24),(LX1-18,yy),(255,255,255),-1)
    else:cv2.rectangle(f,(LX0,int(y)),(LX1+6,1334),(168,176,184),-1);cv2.line(f,(LX0,int(y)),(LX0,1330),(255,255,255),5);cv2.line(f,(LX1+6,int(y)),(LX1+6,1330),(255,255,255),5)
def mup(f,x,y,z=1):cv2.rectangle(f,(int(x-62*z),int(y-9*z)),(int(x+62*z),int(y+9*z)),(50,60,220),-1);[cv2.rectangle(f,(int(x+a*z),int(y-9*z)),(int(x+(a+18)*z),int(y+9*z)),(250,250,250),-1) for a in(-44,-8,28)]
def nen(t,dy=0):
    f=MAP.copy();u=.12*(.5+.5*math.sin(t*4));tham(f,MX0+8,MY0+8,MX1-8,MY1-8,(255,255,255),u);return f
def giay():
    im=Image.new("RGBA",(880,820),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((14,16,879,819),26,fill=(20,40,30,80));q.rounded_rectangle((0,0,864,802),26,fill=(255,252,240,255),outline=(206,190,150,255),width=5)
    q.text((432,86),"THOẢ THUẬN LỐI ĐI",font=F("BVP-Bold",62),fill=NAVY,anchor="mm")
    for i,x in enumerate(("Vị trí, chiều dài, chiều rộng","Đền bù bao nhiêu","Chữ ký hai bên")):
        y=200+i*120;q.rounded_rectangle((60,y-32,124,y+32),12,outline=NAVY,width=6);q.text((156,y),x,font=F("BVP-SemiBold",50),fill=NAVY,anchor="lm")
    q.line((60,550,804,550),fill=(206,190,150,255),width=4);return np_rgba(im)
GI=giay();GD=the("Đăng ký với\nVP đăng ký đất đai",XANH,TR,58)
def kyten(i):
    im=Image.new("RGBA",(260,130),(0,0,0,0));q=ImageDraw.Draw(im);r=np.random.default_rng(i+9);a=r.uniform(.8,1.3,3);P=[(20+210*u,65+38*math.sin(u*14*a[0]+i)*(1-u*.5)+12*math.sin(u*31*a[1])) for u in np.linspace(0,1,90)];q.line(P,fill=(30,60,170,255),width=8,joint="curve");return np_rgba(im)
KY=[kyten(0),kyten(4)]
NV,NL,NM=png("cam_xuc/nam_vui.png",350),png("cam_xuc/nam_lo.png",350),png("canh_doi_nguoi/mua_nha.png",760)
def chay(f,x,y=1364):blit(f,XE,x-85,y-45)
def canhhinh(c,t):
    i=N.index(c);a,b=T[c];q=t-a
    if c=="mo":
        f=nen(t);chay(f,-100+330*t%1400);f=cam(f,1.0+.10*ease(q/5),.5,.45);pop(f,M1,540,150,t,-1);pop(f,GR,540,770+6*math.sin(t*3),t,-1,-4);pop(f,M2,540,1590,t,fr(0,.62))
    if c=="thieu":
        f=nen(t);w=t-fr(1,.45);x=min(545,-120+q*620);chay(f,x)
        if w>0:
            for j,(x0,y0,x1,y1) in enumerate(((20,330,378,648),(390,330,700,648),(712,330,1060,648),(712,660,1060,960),(712,972,1060,1290),(390,972,700,1290),(20,972,378,1290),(20,660,378,960))):tham(f,x0,y0,x1,y1,(60,60,226),.45*ease((w-j*.11)/.2))
            for j,(x,y) in enumerate(((545,652),(706,810),(545,966),(384,810))):pop(f,XX,x,y,t,fr(1,.45)+.25+j*.18)
        blit(f,DC,1050-DC.shape[1],1530,1);pop(f,H1,540,170,t,fr(1,.02))
    if c=="mieng":
        f=nen(t);w=t-fr(2,.62);loi(f,ease(q/1),t,True);y=max(1010,1364-max(0,q-1)*160) if w<0 else min(1240,1010+w*400)
        if q>.9:blit(f,XEU,667-45,y-85)
        else:chay(f,min(667,300+q*430))
        if w>0:mup(f,667,975,min(1.4,back(w/.35)*1.4));pop(f,XX,667,860,t,fr(2,.62)+.1)
        o=NV if w<0 else NL;blit(f,o,120,1040);pop(f,E1,540,150,t,a+.2);pop(f,E2,540,300,t,fr(2,.62))
    if c=="luat":
        f=nen(t);u=ease((t-fr(3,.12))/1.3);loi(f,u,t);
        if t>fr(3,.12)+1.2:
            y=max(860,1364-(t-fr(3,.12)-1.2)*190);blit(f,XEU,670-45,y-85)
        z=t-fr(3,.66)
        if z>0:
            e=ease(z/.4)*26;cv2.arrowedLine(f,(667,1150),(int(LX0-14-e),1150),(60,60,226),9,cv2.LINE_AA,tipLength=.4);cv2.arrowedLine(f,(667,1150),(int(LX1+20+e),1150),(60,60,226),9,cv2.LINE_AA,tipLength=.4)
        pop(f,L1,540,120,t,a+.2);pop(f,L2,540,255,t,fr(3,.44));pop(f,L3,540,1590,t,fr(3,.66))
    if c=="giay":
        f=cv2.convertScaleAbs(cv2.GaussianBlur(MAP,(0,0),9),alpha=.72);pop(f,Q0,540,170,t,a+.1);y0=330;e=1-ease(q/.4);blit(f,GI,108,y0+500*e,1-e)
        for j,p in enumerate((.36,.46,.56)):pop(f,VV,200,y0+200+j*120,t,fr(4,p)) if 0 else (t>fr(4,p) and blit(f,TK,166,y0+162+j*120,min(1,(t-fr(4,p))/.15)))
        for j in(0,1):
            u=ease((t-fr(4,.5)-j*.35)/.35)
            if u>0:o=KY[j];blit(f,o[:,:max(2,int(260*u))],190+j*400,y0+610)
        pop(f,GD,540,1330,t,fr(4,.66));pop(f,VV,870,1260,t,fr(4,.9))
    if c=="that":
        f=nen(t);loi(f,1,t);tham(f,MX0+8,MY0+8,MX1-8,MY1-8,(120,210,120),.5);y=max(850,1364-q*420);blit(f,XEU,620,y-85);pop(f,VV,490,800,t,a+1.1);pop(f,S1,540,140,t,a+.15);pop(f,S2,540,1590,t,fr(5,.5))
    if c=="ket":
        f=cv2.convertScaleAbs(cv2.GaussianBlur(MAP,(0,0),9),alpha=.62);blit(f,NM,540-NM.shape[1]/2,120,ease(q/.4));pop(f,k2,540,1010,t,a+.2);pop(f,k1,540,1190,t,a+.5);pop(f,k3,540,1370,t,a+.8)
    return f
im=Image.new("RGBA",(150,150),(0,0,0,0));ImageDraw.Draw(im).line((24,76,62,114,130,30),fill=XANH,width=22,joint="curve");TK=np_rgba(im.resize((75,75),Image.LANCZOS))
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["mo"][1]-.5,fr(1,.4),T["thieu"][1]-.4,fr(2,.5),T["mieng"][1]-.4,fr(3,.3),fr(3,.6),T["luat"][1]-.4,fr(4,.45),T["giay"][1]-.3,T["that"][0]+.9,T["that"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,66);n.nen([(48,55,60,64),(53,57,60,65),(45,52,57,60),(55,59,62,67)],[72,76,79,81,84,88],beat=(0,.9,1.8,2.7,3.6),step=4.6,br=1)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.cop(fr(1,.02)+.1,.22);[n.cop(fr(1,.45)+.3+j*.18,.14) for j in range(4)];n.cop(fr(2,.62)+.1,.28);[n.but(fr(4,.5)+j*.35,.3,.05) for j in(0,1)];n.cop(fr(4,.9)+.05,.2)
    for p in(fr(0,.62),fr(3,.12)+.2,fr(3,.44),fr(3,.66),fr(4,.66),fr(5,.5),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd6.wav");xuat(k,frame,D,"am_nd6.wav");print(D)
