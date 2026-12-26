from lib import *
# Cánh cửa nhà mới mua: tra chìa mở ra thì bên trong có gia đình đang ăn cơm
KH="/home/claude/v/kho/";k="nd8";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
RUNG=(18,62,54,255);TR=(255,255,255,255);VANG=(255,216,88,255);DO=(214,58,44,255);XANH=(20,132,100,255);TIM=(74,58,140,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
def the(s,bg=TR,c=RUNG,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=18,px=32,py=16)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
X0,X1,Y0,Y1=240,840,470,1330
# ---- tường xanh bạc hà, sàn gạch, khung cửa, trong nhà sáng đèn
s=2;im=Image.new("RGBA",(W*s,H*s),(172,222,204,255));q=ImageDraw.Draw(im)
for x in range(0,W,120):q.rectangle((x*s,0,(x+60)*s,Y1*s),fill=(164,215,197,255))
q.rectangle((0,(Y1-30)*s,W*s,Y1*s),fill=(250,248,238,255));q.rectangle((0,Y1*s,W*s,H*s),fill=(222,150,108,255))
for i,y in enumerate((Y1,1400,1500,1640,1820)):q.line((0,y*s,W*s,y*s),fill=(196,122,84,255),width=5*s)
for x in range(-1200,2300,190):q.line(((540+(x-540)*.45)*s,Y1*s,(540+(x-540)*1.25)*s,H*s),fill=(196,122,84,255),width=4*s)
q.rectangle(((X0-34)*s,(Y0-34)*s,(X1+34)*s,Y1*s),fill=(255,252,242,255));q.rectangle(((X0-10)*s,(Y0-10)*s,(X1+10)*s,Y1*s),fill=(206,196,172,255))
q.rectangle((X0*s,Y0*s,X1*s,Y1*s),fill=(255,226,150,255));q.rectangle((X0*s,1230*s,X1*s,Y1*s),fill=(196,136,84,255))
q.line((540*s,Y0*s,540*s,560*s),fill=(90,70,60,255),width=5*s);q.polygon([(480*s,610*s),(600*s,610*s),(566*s,552*s),(514*s,552*s)],fill=(214,88,60,255));q.ellipse((516*s,594*s,564*s,630*s),fill=(255,250,210,255))
q.rectangle((290*s,600*s,410*s,690*s),fill=(255,255,255,255),outline=(160,104,60,255),width=8*s);q.rectangle((680*s,580*s,790*s,700*s),fill=(170,216,240,255),outline=(255,255,255,255),width=9*s);q.line((735*s,580*s,735*s,700*s),fill=(255,255,255,255),width=7*s)
# chậu cây, thảm
q.rounded_rectangle((900*s,1180*s,1030*s,1330*s),16*s,fill=(214,96,64,255));q.rounded_rectangle((890*s,1165*s,1040*s,1200*s),10*s,fill=(232,118,82,255))
for a,l in((-58,190),(-30,250),(0,280),(30,250),(58,190)):
    r_=math.radians(a);ex,ey=965+l*math.sin(r_),1170-l*math.cos(r_);nx,ny=math.cos(r_)*26,math.sin(r_)*26;mx,my=(965+ex)/2,(1170+ey)/2;q.polygon([(965*s,1170*s),((mx+nx)*s,(my+ny)*s),(ex*s,ey*s),((mx-nx)*s,(my-ny)*s)],fill=(38,132,84,255) if a%60 else (54,156,98,255))
q.polygon([(300*s,1352*s),(780*s,1352*s),(850*s,1440*s),(230*s,1440*s)],fill=(178,52,60,255));q.polygon([(318*s,1362*s),(762*s,1362*s),(818*s,1428*s),(262*s,1428*s)],outline=(255,216,140,255),width=5*s)
NEN=np_rgba(im.resize((W,H),Image.LANCZOS))[...,:3].copy()
def cua():
    w,h=X1-X0,Y1-Y0;s=2;im=Image.new("RGBA",(w*s,h*s),(150,84,44,255));q=ImageDraw.Draw(im)
    for x in range(0,w,24):q.line((x*s,0,x*s,h*s),fill=(143,78,40,255),width=5)
    for a,b,c,d in((60,60,w-60,350),(60,410,w-60,h-60)):q.rounded_rectangle((a*s,b*s,c*s,d*s),12*s,fill=(122,64,32,255));q.rounded_rectangle(((a+22)*s,(b+22)*s,(c-22)*s,(d-22)*s),8*s,fill=(166,96,52,255))
    q.rounded_rectangle(((w-56)*s,330*s,(w-14)*s,470*s),14*s,fill=(240,196,84,255));q.ellipse(((w-54)*s,346*s,(w-16)*s,384*s),fill=(255,226,140,255),outline=(190,140,40,255),width=4*s);q.ellipse(((w-43)*s,420*s,(w-27)*s,436*s),fill=(60,36,20,255));q.rectangle(((w-39)*s,428*s,(w-31)*s,456*s),fill=(60,36,20,255))
    return np_rgba(im.resize((w,h),Image.LANCZOS))
CUA=cua();KX,KY_=X1-35,Y0+434   # lỗ khoá
def chia(z=330):   # chìa khoá, mũi quay trái
    s=3;im=Image.new("RGBA",(z*s,130*s),(0,0,0,0));q=ImageDraw.Draw(im);c=(236,176,40,255);q.ellipse(((z-128)*s,6*s,(z-8)*s,124*s),fill=c);q.ellipse(((z-92)*s,42*s,(z-44)*s,88*s),fill=(0,0,0,0));q.rounded_rectangle((6*s,54*s,(z-116)*s,78*s),6*s,fill=c)
    for x,h in((18,34),(52,24),(82,32)):q.rectangle((x*s,74*s,(x+20)*s,(74+h)*s),fill=c)
    q.line((14*s,60*s,(z-120)*s,60*s),fill=(255,224,130,255),width=5*s);return np_rgba(im.resize((z,130),Image.LANCZOS))
CHIA=chia();TRONG=png("canh_doi_nguoi/sum_hop.png",560)
def mocua(f,u,t):   # u 0 đóng .. 1 mở hẳn (bản lề bên trái)
    if u>0:blit(f,TRONG,540-TRONG.shape[1]/2,1318-TRONG.shape[0]+3*math.sin(t*3))
    w,h=X1-X0,Y1-Y0;x=X0+w*math.cos(u*math.radians(82));e=78*math.sin(u*math.radians(82))
    if u<=0:blit(f,CUA,X0,Y0);return
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[X0,Y0],[x,Y0-e],[x,Y1+e],[X0,Y1]]));o=cv2.warpPerspective(CUA,M,(W,H),flags=cv2.INTER_AREA);o[...,:3]=(o[...,:3]*(1-.28*u)).astype(np.uint8);blit(f,o,0,0)
def dau(ok,s=130):
    im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH if ok else DO,outline=TR,width=12)
    if ok:q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve")
    else:q.line((s*.62,s*.62,s*1.38,s*1.38),fill=TR,width=30);q.line((s*1.38,s*.62,s*.62,s*1.38),fill=TR,width=30)
    return np_rgba(im.resize((s,s),Image.LANCZOS))
VV,XX=dau(1),dau(0)
def moc(s,c=DO,z=96):
    f_=F("BVP-Bold",z);w=int(f_.getlength(s))+80;h=int(z*1.6);im=Image.new("RGBA",(w,h),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((4,4,w-5,h-5),22,fill=(255,252,244,248),outline=c,width=12);q.text((w/2,h/2-z*.04),s,font=f_,fill=c,anchor="mm");return np_rgba(im)
def dong(f,o,cx,cy,t,t0,rot):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.08),1+.9*(1-min(1,q/.16))**2,rot)
def bongnoi(s,w=860):   # lời nói, đuôi chỉ xuống
    o=Image.new("RGBA",(w,190),(0,0,0,0));q=ImageDraw.Draw(o);q.rounded_rectangle((0,0,w-1,146),44,fill=TR);q.polygon([(w/2-34,140),(w/2+34,140),(w/2,188)],fill=TR);q.text((w/2,72),s,font=F("BVP-Bold",62),fill=RUNG,anchor="mm");return np_rgba(o)
M1=the("Mua nhà xong, mở cửa ra…",VANG,z=70);M2=the("Có người đang ở!",DO,TR,96)
B1=bongnoi("“Tôi thuê nhà này”",760);B2=moc("CÒN 2 NĂM",TIM,100)
E1=the("Bắt họ dọn đi ngay?",VANG,z=80);E2=moc("THƯỜNG LÀ KHÔNG",DO,88)
L0=the("Nhà đổi chủ, hợp đồng thuê vẫn còn",VANG,z=52);L1=the("Người thuê ở tiếp tới hết hạn",XANH,TR,60);L2=the("Chủ mới làm theo hợp đồng cũ",TR,RUNG,60);L3=the("Trừ khi hai bên thoả thuận khác",TIM,TR,54);L4=the("Điều 173 Luật Nhà ở 2023",(18,62,54,235),TR,40)
Q0=the("Hỏi trước khi đặt cọc",VANG,z=82);G0=the("Muốn nhận nhà trống?",VANG,z=80);G2=the("Ghi rõ ngày giao nhà",XANH,TR,78)
k1=the("0974 074 069",RUNG,VANG,118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",DO,TR,60)
def cau(i,s):
    im=Image.new("RGBA",(960,210),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,959,209),30,fill=TR);q.ellipse((30,45,150,165),fill=XANH);q.text((90,103),str(i),font=F("BVP-Bold",76),fill=TR,anchor="mm");L=s.split("\n")
    for j,x in enumerate(L):q.text((185,105+(j-(len(L)-1)/2)*66),x,font=F("BVP-Bold",54),fill=RUNG,anchor="lm")
    return np_rgba(im)
V3=[cau(1,"Nhà có ai đang thuê không?"),cau(2,"Hợp đồng thuê\ncòn bao lâu?"),cau(3,"Tiền cọc của khách\nai đang giữ?")]
def giay():
    im=Image.new("RGBA",(860,800),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((12,14,859,799),20,fill=(20,60,50,70));q.rounded_rectangle((0,0,846,784),20,fill=(255,254,248,255));q.text((423,86),"GIẤY ĐẶT CỌC",font=F("BVP-Bold",76),fill=RUNG,anchor="mm")
    for i,w in enumerate((720,680,730,560)):q.rounded_rectangle((60,180+i*50,60+w,196+i*50),8,fill=(218,224,216,255))
    q.rounded_rectangle((46,410,800,640),22,outline=DO,width=7,fill=(255,248,232,255));q.text((80,466),"Ngày giao nhà trống:",font=F("BVP-Bold",52),fill=RUNG,anchor="lm");q.line((84,600,760,600),fill=(170,180,170,255),width=4)
    for i,w in enumerate((640,420)):q.rounded_rectangle((60,686+i*44,60+w,700+i*44),8,fill=(218,224,216,255))
    return np_rgba(im)
GI=giay()
def net():
    im=Image.new("RGBA",(700,110),(0,0,0,0));q=ImageDraw.Draw(im);q.text((10,55),"ngày … tháng … năm …",font=F("BVP-Bold",60),fill=(28,52,170,255),anchor="lm");return np_rgba(im)
NET=net();ANH=png("cam_xuc/nam_ngac_nhien.png",440);LO_=png("cam_xuc/nam_lo.png",420);NM=png("canh_doi_nguoi/mua_nha.png",760)
sub=Sub(seg,TR,VANG,(12,44,38,250),fn="BVP-Bold",size=56,y=1735,w=920)
MO=cv2.convertScaleAbs(cv2.GaussianBlur(NEN,(0,0),12),alpha=.86)
def bar(f,t,t0):   # dải thời hạn thuê, mốc đổi chủ ở giữa
    u=ease((t-t0)/1.6);x0,x1,y=90,990,560;cv2.rectangle(f,(x0,y),(x1,y+90),(236,244,240),-1);cv2.rectangle(f,(x0,y),(int(x0+(x1-x0)*u),y+90),(100,152,30),-1);cv2.rectangle(f,(x0,y),(x1,y+90),(54,62,18),6)
    pop(f,HD,540,y+45,t,t0+.2);blit(f,BD,x0,y+106);blit(f,HH,x1-HH.shape[1],y+106)
    q=t-t0-.5
    if q>0:cv2.line(f,(255,y-46),(255,y+90),(44,58,214),9,cv2.LINE_AA);pop(f,DC,255,y-86,t,t0+.5)
HD=chu("HỢP ĐỒNG THUÊ","BVP-Bold",54,RUNG,bg=TR,r=14,px=22,py=2);BD=chu("Bắt đầu","BVP-Bold",44,RUNG);HH=chu("Hết hạn","BVP-Bold",44,RUNG);DC=the("Đổi chủ",DO,TR,50)
def canhhinh(c,t):
    i=N.index(c);a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        tm=fr(0,.60);u=ease((t-tm)/.8);x=KX-14+max(0,200*(1-ease(t/1.3)));mocua(f,u,t)
        if u<=0:blit(f,CHIA,x,KY_-66,1,1,0) if t<1.6 else blit(f,CHIA,KX-14,KY_-66,1,1+.0,0)
        if t<tm+.05:pop(f,M1,540,220,t,-1)
        else:pop(f,M2,540,220,t,tm+.35)
    if c=="thue":mocua(f,1,t);pop(f,B1,560,330,t,a+.35);dong(f,B2,560,770-20,t,fr(1,.62),-6)
    if c=="duoi":mocua(f,1,t);blit(f,ANH if t<fr(2,.68) else LO_,40,1480-440+4*math.sin(t*3));pop(f,E1,540,170,t,a+.1);dong(f,E2,540,345,t,fr(2,.70),-3)
    if c=="luat":
        f=MO.copy();pop(f,L0,540,230,t,a+.1);bar(f,t,a+.4);pop(f,L1,540,900,t,fr(3,.22));pop(f,L2,540,1050,t,fr(3,.50));pop(f,L3,540,1200,t,fr(3,.76));pop(f,L4,540,1400,t,a+.6)
    if c=="xem":
        f=MO.copy();pop(f,Q0,540,220,t,a+.1);tt=[fr(4,.45),fr(5,.05),fr(5,.55)]
        for j,o in enumerate(V3):pop(f,o,540,510+j*270,t,tt[j])
    if c=="ngay":
        f=MO.copy();pop(f,G0,540,170,t,a+.1);e=1-ease(q/.4);blit(f,GI,110,330+500*e,1-e);u=ease((t-fr(6,.5))/1.1)
        if u>0:blit(f,NET[:,:max(2,int(700*u))],190,330+494)
        pop(f,G2,540,1270,t,fr(6,.42));pop(f,VV,900,740,t,fr(6,.5)+1.1)
    if c=="ket":
        f=MO.copy();blit(f,NM,540-NM.shape[1]/2,140,ease(q/.4));pop(f,k2,540,1020,t,a+.2);pop(f,k1,540,1200,t,a+.5);pop(f,k3,540,1380,t,a+.8)
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t);q=(t-T[c][0])/.3
    if i and q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,1.5,fr(0,.60)+.3,T["mo"][1]-.4,fr(1,.3),T["thue"][1]-.4,fr(2,.4),T["duoi"][1]-.4,fr(3,.3),T["luat"][1]-.4,fr(5,.3),T["xem"][1]-.4,T["ngay"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,88);n.nen([(50,57,62,66),(43,55,59,62),(47,54,59,62),(45,57,61,64)],[69,74,76,78,81,86],beat=(0,.8,1.6,2.4,3.2),step=4.2,br=1)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.cop(1.35,.12);n.ting(1.35,96,.03);n.giay(fr(0,.60),.12,.8);n.cop(fr(0,.60)+.35,.22)
    for p in(fr(1,.62),fr(2,.70)):n.cop(p+.1,.28)
    n.but(fr(6,.5),1.1,.05)
    for p in(fr(3,.22),fr(3,.50),fr(3,.76),fr(4,.45),fr(5,.05),fr(5,.55),fr(6,.42),T["ket"][0]+.5):n.ting(p,81,.06)
    n.tron(v,"am_nd8.wav");xuat(k,frame,D,"am_nd8.wav");print(D)
