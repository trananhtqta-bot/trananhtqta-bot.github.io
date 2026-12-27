from lib import *
# Mảnh đất 200 m2 nhìn chéo như mô hình: 60 m2 đất ở (cam) sát đường, 140 m2 đất trồng cây (xanh) phía sau
KH="/home/claude/v/kho/";k="nd9";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
TOI=(16,42,86,255);TR=(255,255,255,255);CAM=(255,140,40,255);DO=(214,52,48,255);XANH=(24,140,84,255);VANG=(255,214,74,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=TOI,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV,XX=dau(1),dau(0)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# ---- nền trời xanh, chấm lưới nhẹ
u=np.linspace(0,1,H)[:,None,None];NEN=np.broadcast_to(np.array([250,214,166.])*(1-u)+np.array([252,240,222.])*u,(H,W,3)).astype(np.uint8).copy()
for y in range(40,H,80):
    for x in range(40,W,80):cv2.circle(NEN,(x,y),4,(255,248,236),-1,cv2.LINE_AA)
a_=30;OX,OY=690,760
def I(x,y,z=0,oy=0):return (OX+(x-y)*a_,OY+oy+(x+y)*a_/2-z*a_)
S2=2
def poly(q,P,c,o=None,w=0):
    P=[(x*S2,y*S2) for x,y in P];q.polygon(P,fill=c)
    if o:q.line(P+[P[0]],fill=o,width=w*S2,joint="curve")
def lop():im=Image.new("RGBA",(W*S2,1500*S2),(0,0,0,0));return im,ImageDraw.Draw(im)
def xong(im):return np_rgba(im.resize((W,1500),Image.LANCZOS))
def dat():
    im,q=lop()
    poly(q,[I(-3,20.4),I(13,20.4),I(13,24),I(-3,24)],(92,100,116,255))   # đường
    for x in range(-2,13,3):poly(q,[I(x,22),I(x+1.6,22),I(x+1.6,22.3),I(x,22.3)],(255,255,255,255))
    poly(q,[I(0,20),I(10,20),I(10,20,-1.6),I(0,20,-1.6)],(176,112,62,255));poly(q,[I(10,20),I(10,0),I(10,0,-1.6),I(10,20,-1.6)],(150,92,48,255))
    poly(q,[I(0,0),I(10,0),I(10,14),I(0,14)],(128,196,96,255));poly(q,[I(0,14),I(10,14),I(10,20),I(0,20)],(216,206,176,255))
    for y in range(1,14,2):poly(q,[I(.5,y),I(9.5,y),I(9.5,y+.8),I(.5,y+.8)],(112,180,82,255))
    q.line([tuple(c*S2 for c in p) for p in (I(0,0),I(10,0),I(10,20),I(0,20),I(0,0))],fill=(255,255,255,255),width=7*S2,joint="curve");return xong(im)
def mang(y0,y1,c):
    im,q=lop();poly(q,[I(0,y0),I(10,y0),I(10,y1),I(0,y1)],c,(255,255,255,255),6);return xong(im)
def nha(x0,y0,x1,y1,h,mo=0):
    im,q=lop();al=255
    poly(q,[I(x0,y1),I(x1,y1),I(x1,y1,h),I(x0,y1,h)],(255,246,226,al));poly(q,[I(x1,y1),I(x1,y0),I(x1,y0,h),I(x1,y1,h)],(232,212,180,al))
    d=(x1-x0);poly(q,[I(x0+d*.4,y1),I(x0+d*.6,y1),I(x0+d*.6,y1,h*.62),I(x0+d*.4,y1,h*.62)],(140,80,44,al))
    for a,b in((.1,.3),(.7,.9)):poly(q,[I(x0+d*a,y1,h*.32),I(x0+d*b,y1,h*.32),I(x0+d*b,y1,h*.68),I(x0+d*a,y1,h*.68)],(120,190,230,al),(255,255,255,al),4)
    e=y1-y0
    poly(q,[I(x1,y0+e*.3,h*.35),I(x1,y0+e*.7,h*.35),I(x1,y0+e*.7,h*.7),I(x1,y0+e*.3,h*.7)],(104,170,212,al),(255,255,255,al),4)
    o=.5;m=(y0+y1)/2;R=h+2.4;a,b=I(x0+d*.2,m,R),I(x1-d*.2,m,R)
    poly(q,[I(x0-o,y0-o,h),I(x1+o,y0-o,h),b,a],(170,52,40,al));poly(q,[I(x0-o,y1+o,h),I(x1+o,y1+o,h),b,a],(226,84,60,al));poly(q,[I(x1+o,y1+o,h),I(x1+o,y0-o,h),b],(190,62,46,al))
    return xong(im)
def cay(x,y,z=1.0):
    im,q=lop();p=I(x,y);r=34*z
    q.ellipse(((p[0]-r)*S2,(p[1]-r*.35)*S2,(p[0]+r)*S2,(p[1]+r*.35)*S2),fill=(60,120,50,110));q.line((p[0]*S2,p[1]*S2,p[0]*S2,(p[1]-54*z)*S2),fill=(120,74,40,255),width=int(12*z*S2))
    for dx,dy,k_,c in((0,-84,1.05,(34,128,66,255)),(-8,-92,.72,(66,166,84,255))):q.ellipse(((p[0]+dx-r*k_)*S2,(p[1]+dy*z-r*k_)*S2,(p[0]+dx+r*k_)*S2,(p[1]+dy*z+r*k_)*S2),fill=c)
    for a in range(4):q.ellipse(((p[0]-20+a*13-5)*S2,(p[1]-(96-(a%2)*24)*z-5)*S2,(p[0]-20+a*13+5)*S2,(p[1]-(96-(a%2)*24)*z+5)*S2),fill=(255,170,40,255))
    return xong(im)
DATN=dat();M60=mang(14,20,(255,140,40,235));M140=mang(0,14,(40,160,90,200));NHA=nha(1,14.8,9,19.2,3.6);NHA2=nha(1.5,5,8.5,10,3.6);CAY=[cay(x,y) for y in(2,6,10,12.6) for x in(2,5,8)]
def rot(f,o,t,t0,cao=700):   # rơi xuống, nảy nhẹ
    q=(t-t0)/.55
    if q<=0:return
    p=min(1,q);d=cao*(1-p*p) if p<1 else -14*math.sin(min(1,(q-1)*2)*math.pi) if q<1.5 else 0
    blit(f,o,0,-d)
def nhan(s,c):return the(s,c,TR,60)
N60=nhan("Đất ở 60 m²",CAM);N140=nhan("Đất trồng cây 140 m²",XANH)
M1=the("Mảnh đất 200 m², có sổ đỏ",TOI,TR,68);M2=the("Đất ở chỉ có 60 m²!",DO,TR,92)
H1=the("Một cuốn sổ, hai loại đất",TOI,TR,72);H2=the("Nhà xây trên đất ở",CAM,TR,62);H3=the("Đất trồng cây để trồng cây",XANH,TR,58)
F0=the("Muốn xây sang phần vườn?",VANG,z=66,w=1060)
def buoc(i,s):
    im=Image.new("RGBA",(900,136),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,899,135),28,fill=TR);q.ellipse((20,18,120,118),fill=TOI);q.text((70,64),str(i),font=F("BVP-Bold",66),fill=TR,anchor="mm");q.text((150,64),s,font=F("BVP-Bold",54),fill=TOI,anchor="lm");return np_rgba(im)
FF=[buoc(1,"Xin chuyển thành đất ở"),buoc(2,"Được cho phép mới xây"),buoc(3,"Thường phải nộp tiền")]
def so():
    s=2;w,h=920,900;im=Image.new("RGBA",(w*s,h*s),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((16*s,18*s,w*s-1,h*s-1),24*s,fill=(20,50,90,80));q.rounded_rectangle((0,0,(w-16)*s,(h-18)*s),24*s,fill=(196,40,52,255));q.rounded_rectangle((26*s,26*s,(w-42)*s,(h-44)*s),14*s,fill=(255,250,238,255))
    q.text((452*s,100*s),"THỬA ĐẤT",font=F("BVP-Bold",70*s),fill=(196,40,52,255),anchor="mm");q.text((452*s,166*s),"(sổ minh hoạ)",font=F("BVP-Medium",38*s),fill=(120,110,100,255),anchor="mm")
    q.text((70*s,250*s),"Diện tích:",font=F("BVP-Bold",52*s),fill=TOI,anchor="lm");q.text((830*s,250*s),"200 m²",font=F("BVP-Bold",62*s),fill=TOI,anchor="rm");q.line((70*s,310*s,830*s,310*s),fill=(210,196,170,255),width=4*s);q.text((70*s,370*s),"Loại đất:",font=F("BVP-Bold",52*s),fill=TOI,anchor="lm");return np_rgba(im.resize((w,h),Image.LANCZOS))
SO=so()
def dongso(a,b,c):
    im=Image.new("RGBA",(800,180),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,799,179),24,fill=c);L=a.split("\n")
    for i,x in enumerate(L):q.text((34,86+(i-(len(L)-1)/2)*62),x,font=F("BVP-Bold",54),fill=TR,anchor="lm")
    q.text((766,86),b,font=F("BVP-Bold",86),fill=TR,anchor="rm");return np_rgba(im)
D1=dongso("Đất ở","60 m²",CAM);D2=dongso("Đất trồng cây\nlâu năm","140 m²",XANH)
S0=the("Mở sổ ra, xem cho kỹ",TOI,TR,76)
G0=the("Lúc trả giá, tính cho đúng",TOI,TR,72)
def thegia(L,ok):
    h=80+100*len(L);im=Image.new("RGBA",(940,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,939,h-1),32,fill=TR,outline=XANH if ok else DO,width=9)
    for i,(x,c) in enumerate(L):q.text((44,h/2+(i-(len(L)-1)/2)*100-4),x,font=F("BVP-Bold",60),fill=c,anchor="lm")
    return np_rgba(im)
G1=thegia([("200 m² × giá đất ở",TOI)],0);G2=thegia([("60 m² × giá đất ở",CAM),("+ 140 m² × giá đất vườn",XANH)],1)
Q0=the("Trước khi đặt cọc",TOI,TR,86)
def cau(i,s):
    im=Image.new("RGBA",(960,230),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,959,229),30,fill=TR);q.ellipse((30,55,150,175),fill=CAM);q.text((90,113),str(i),font=F("BVP-Bold",76),fill=TR,anchor="mm");L=s.split("\n")
    for j,x in enumerate(L):q.text((185,113+(j-(len(L)-1)/2)*70),x,font=F("BVP-Bold",56),fill=TOI,anchor="lm")
    return np_rgba(im)
Q1=cau(1,"Mở sổ, xem mục\nloại đất");Q2=cau(2,"Ra uỷ ban xã hỏi: phần\nvườn chuyển được không?")
k1=the("0974 074 069",TOI,VANG,118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",DO,TR,60)
NM=png("canh_doi_nguoi/mua_nha.png",760);LOA=png("cam_xuc/nam_ngac_nhien.png",420);SUY=png("canh_doi_nguoi/thi_phi.png",460)
sub=Sub(seg,TR,VANG,(16,42,86,250),fn="BVP-Bold",size=56,y=1735,w=920)
def canhhinh(c,t):
    i=N.index(c);a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        tm=fr(0,.60);blit(f,DATN,0,0)
        for j,o in enumerate(CAY):blit(f,o,0,0)
        if t<tm:pop(f,M1,540,250,t,-1)
        else:
            blit(f,M60,0,0,.62+.38*abs(math.cos((t-tm)*4)));pop(f,M2,540,250,t,tm);pop(f,N60,330,1400,t,tm+.4);blit(f,LOA,650,1240+4*math.sin(t*3),ease((t-tm)/.3))
    if c=="so":
        pop(f,S0,540,230,t,a+.1);e=1-ease(q/.45);blit(f,SO,80,370+700*e,1-e);pop(f,D1,532,870,t,fr(1,.30));pop(f,D2,532,1085,t,fr(1,.55))
        z=ease((t-fr(1,.30))/.5);w=ease((t-fr(1,.55))/.8)
        if z>0:cv2.rectangle(f,(90,1370),(int(90+270*z),1470),(40,140,255),-1)
        if w>0:cv2.rectangle(f,(360,1370),(int(360+630*w),1470),(84,140,24),-1)
        if z>0:cv2.rectangle(f,(90,1370),(990,1470),(86,42,16),6);
        if w>=1:blit(f,PT1,225-PT1.shape[1]/2,1420-PT1.shape[0]/2);blit(f,PT2,675-PT2.shape[1]/2,1420-PT2.shape[0]/2)
    if c=="hai":
        blit(f,DATN,0,0);blit(f,M60,0,0,.8);t2=fr(2,.38);t3=fr(2,.68)
        for j,o in enumerate(CAY):rot(f,o,t,t3+j*.05,500)
        rot(f,NHA,t,t2);pop(f,H1,540,210,t,a+.1);pop(f,H2,540,1400,t,t2+.1);pop(f,H3,540,1530,t,t3+.1);pop(f,VV,130,1120,t,t2+.6)
    if c=="phep":
        dy=-170;blit(f,DATN,0,dy);blit(f,M60,0,dy,.8);blit(f,NHA2,0,dy-60+10*math.sin(t*3),ease(q/.4)*.72);blit(f,NHA,0,dy)
        t2=fr(3,.55)
        pop(f,XX,700,620,t,a+.6);pop(f,F0,540,190,t,a+.1)
        for j,p in enumerate((.18,.52,.78)):pop(f,FF[j],540,1215+j*152,t,fr(3,p))
    if c=="gia":
        pop(f,G0,540,230,t,a+.1);pop(f,G1,540,520,t,fr(4,.25));pop(f,XX,930,440,t,fr(4,.6));pop(f,G2,540,840,t,fr(4,.72));pop(f,VV,930,710,t,fr(4,.72)+.35);blit(f,SUY,540-SUY.shape[1]/2,1090+4*math.sin(t*2))
    if c=="xem":
        pop(f,Q0,540,230,t,a+.1);pop(f,Q1,540,500,t,fr(5,.22));pop(f,Q2,540,770,t,fr(5,.52));blit(f,SOB,540-SOB.shape[1]/2,960+4*math.sin(t*2))
    if c=="ket":
        blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
PT1=chu("60 m²","BVP-Bold",56,TR);PT2=chu("140 m²","BVP-Bold",56,TR);SOB=png("canh_doi_nguoi/di_lam.png",560)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,fr(0,.4),T["mo"][1]-.4,fr(1,.4),T["so"][1]-.4,fr(2,.38)+.3,T["hai"][1]-.4,fr(3,.3),T["phep"][1]-.4,fr(4,.5),T["gia"][1]-.4,fr(5,.4),T["xem"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,93);n.nen([(48,55,59,64),(50,57,60,65),(43,55,59,62),(45,52,60,64)],[72,74,76,79,83,84],beat=(0,.75,1.5,2.25,3),step=4,br=1)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.cop(fr(0,.60),.24)
    for p in(fr(2,.38)+.5,):n.cop(p,.3)
    for j in range(12):n.cop(fr(2,.68)+j*.05+.5,.05)
    n.cop(a:=T["phep"][0]+.6,.2);n.cop(fr(4,.6),.2)
    for p in(fr(1,.30),fr(1,.55),fr(3,.18),fr(3,.52),fr(3,.78),fr(4,.25),fr(4,.72),fr(5,.22),fr(5,.52),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd9.wav");xuat(k,frame,D,"am_nd9.wav");print(D)
