from lib import *
# Bản vẽ trích đo: nền xanh bản vẽ, nét phấn trắng. Sổ 5 x 20 = 100, đo được 5,4 x 20 = 108
KH="/home/claude/v/kho/";k="nd5";v,seg,D=giong(k,g1=.7,g2=.45,extra={},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
NAVY=(12,40,84,255);TR=(255,255,255,255);VANG=(255,212,74,255);DO=(222,54,44,255);XANH=(22,140,92,255);NHAT=(214,232,250,255)
def png(p,h):
    im=Image.open(KH+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);return np_rgba(im)
NEN=np.zeros((H,W,3),np.uint8);NEN[:]=(112,62,22)
for i in range(0,W,40):cv2.line(NEN,(i,0),(i,H),(124,74,32) if i%200 else (146,96,52),1 if i%200 else 2)
for i in range(0,H,40):cv2.line(NEN,(0,i),(W,i),(124,74,32) if i%200 else (146,96,52),1 if i%200 else 2)
NEN=vet(NEN,.25)
def the(s,bg=(255,255,255,250),c=NAVY,z=52,w=1000):return chu(s,"BVP-Bold",z,c,w=w,bg=bg,r=20,px=32,py=16)
X0,X1,X2,Y0,Y1=350,730,790,560,1340
def line(f,p,q,u=1,c=(255,255,255),w=6):
    p,q=np.array(p,float),np.array(q,float);e=p+(q-p)*min(1,max(0,u));u>0 and cv2.line(f,tuple(p.astype(int)),tuple(e.astype(int)),c,w,cv2.LINE_AA)
def vung(f,x0,y0,x1,y1,c,al):
    if al<=0:return
    r=f[y0:y1,x0:x1];r[:]=cv2.addWeighted(r,1-al,np.full_like(r,c),al,0)
def pop(f,o,cx,cy,t,t0,rot=0):
    q=t-t0
    if q>0:blit(f,o,cx-o.shape[1]/2,cy-o.shape[0]/2,min(1,q/.15),.7+.3*back(q/.35) if q<.35 else 1,rot)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
NHA=png("do_vat/nha.png",230)
def coc(f,x,y,t,t0,col=(60,60,230)):   # cọc mốc đỏ trắng
    q=t-t0
    if q<=0:return
    y=int(y-160*(1-back(min(1,q/.35))) if q<.35 else y);cv2.rectangle(f,(x-13,y-64),(x+13,y),(250,250,250),-1);cv2.rectangle(f,(x-13,y-64),(x+13,y-40),col,-1);cv2.ellipse(f,(x,y+2),(24,8),0,0,360,(60,34,14),-1,cv2.LINE_AA)
def so(n,c=TR,z=120):return chu(n,"BVP-Bold",z,c,w=700)
S100,S5,S20,S54=so("100 m²",TR,92),so("5 m",TR,54),so("20 m",TR,54),so("5,4 m",VANG,58);S8=the("+8 m²",VANG,NAVY,56);HOI=so("?",VANG,190)
M1=the("SỔ GHI",(255,226,222,255),(126,34,40,255),46);M1b=the("100 m²",(255,226,222,255),(126,34,40,255),104);M2=the("ĐO THỰC TẾ",VANG,NAVY,46);M2b=the("108 m²",VANG,NAVY,104)
Y1t=the("Ranh vẫn như lúc cấp sổ",TR,NAVY,60);Y2t=the("Hàng xóm không tranh chấp",TR,NAVY,60);Y3t=the("Tính theo số đo thực tế",XANH,TR,68)
L1=the("Ranh đã xê dịch?",VANG,NAVY,76);L2=the("Chưa chắc được công nhận",DO,TR,66);LM=the("Mương nước",(28,110,170,255),TR,44);LN=the("Nhà bên",(96,70,50,255),TR,44)
B1=the("Người bán đòi tiền cả 8 m² thừa",TR,NAVY,56);B2=the("KHOAN TRẢ VỘI",DO,TR,100)
K0=the("Trước khi trả tiền",VANG,NAVY,72);K4=the("Rồi hãy chốt giá",VANG,NAVY,76)
k1=the("0974 074 069",VANG,NAVY,118);k2=the("Mua, bán nhà đất Thái Bình",z=56);k3=the("Nhà Đất Trần Anh",(214,92,30,255),TR,60)
sub=Sub(seg,TR,(255,212,74,255),(8,24,54,250),fn="BVP-Bold",size=56,y=1720,w=920)
def dongviec(i,s):
    im=Image.new("RGBA",(940,210),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,939,209),30,fill=(255,255,255,250));q.ellipse((30,45,150,165),fill=NAVY);q.text((90,103),str(i),font=F("BVP-Bold",76),fill=TR,anchor="mm");L=s.split("\n")
    for j,x in enumerate(L):q.text((185,105+(j-(len(L)-1)/2)*66),x,font=F("BVP-Bold",54),fill=NAVY,anchor="lm")
    return np_rgba(im)
V3=[dongviec(1,"Đo lại thửa đất"),dongviec(2,"Nhà bên chỉ ranh,\ncùng ký giấy"),dongviec(3,"Hỏi VP đăng ký đất:\nphần thừa vào sổ không?")]
s=130;im=Image.new("RGBA",(s*2,s*2),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((6,6,s*2-6,s*2-6),fill=XANH,outline=TR,width=12);q.line((s*.55,s*1.02,s*.88,s*1.36,s*1.46,s*.68),fill=TR,width=30,joint="curve");TICK=np_rgba(im.resize((96,96),Image.LANCZOS))
def thuoc(f,x0,x1,y,u,t):   # thước cuộn vàng
    x=int(x0+(x1-x0)*u);cv2.rectangle(f,(x0,y-17),(x,y+17),(40,196,250),-1)
    for a in range(x0,x,19):cv2.line(f,(a,y-17),(a,y-(2 if (a-x0)%95 else -8)),(40,40,40),2)
    cv2.rectangle(f,(x-6,y-42),(x+64,y+34),(44,60,210),-1);cv2.circle(f,(x+29,y-4),22,(240,240,250),-1,cv2.LINE_AA);cv2.circle(f,(x+29,y-4),8,(44,60,210),-1,cv2.LINE_AA)
def thua(f,u=1,du=0,x2=X2,col=(80,150,84)):
    vung(f,X0,Y0,X1,Y1,col,.75*min(1,u))
    if du>0:vung(f,X1,Y0,x2,Y1,(60,190,250),du)
    P=[(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1),(X0,Y0)]
    for i in range(4):line(f,P[i],P[i+1],u*4-i)
def hangxom(f,al=1):
    for x in(40,840):
        cv2.rectangle(f,(x if x==40 else X2+12,Y0),(X0-12 if x==40 else 1050,Y1),(190,150,110),3)
        blit(f,NHA,(X0-28)/2+20-NHA.shape[1]/2 if x==40 else (X2+1062)/2-NHA.shape[1]/2,860,al)
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];a,b=T[c];q=t-a;f=NEN.copy()
    if c=="mo":
        m=fr(0,.27);h=fr(0,.62);w=ease((t-m)/1.5);thua(f,1,0 if t<h-.3 else .55+.35*math.sin(t*7));blit(f,S20,X0-190,930);blit(f,S100,(X0+X1)/2-S100.shape[1]/2,900)
        if t<m:blit(f,S5,(X0+X1)/2-S5.shape[1]/2,Y0-100)
        else:thuoc(f,X0,X2,Y0-45,w,t)
        if w>=1:pop(f,S54,560,Y0-125,t,m+1.5)
        pop(f,M1,265,120,t,-1);pop(f,M1b,265,255,t,-1);pop(f,M2,800,120,t,m+.1);pop(f,M2b,800,255,t,fr(0,.42))
        if t>h:pop(f,S8,900,800,t,h);pop(f,HOI,900,990,t,h+.3,6*math.sin(t*5))
        if t>h:cv2.arrowedLine(f,(870,850),(800,900),(60,212,255),8,cv2.LINE_AA,tipLength=.35)
    if c=="yen":
        hangxom(f);thua(f,1,.85);
        for j,(x,y) in enumerate(((X0,Y0),(X2,Y0),(X2,Y1),(X0,Y1))):coc(f,x,y,t,a+.4+j*.22)
        line(f,(X2,Y0),(X2,Y1),1,(255,255,255),6);line(f,(X1,Y0),(X2,Y0));line(f,(X1,Y1),(X2,Y1))
        pop(f,Y1t,540,150,t,a+.5);pop(f,Y2t,540,290,t,fr(1,.36))
        if t>fr(1,.40):[pop(f,TICK,x,820,t,fr(1,.40)) for x in((X0-28)/2+20,(X2+1062)/2)]
        pop(f,Y3t,540,1480,t,fr(1,.74));pop(f,M2b,570,950,t,fr(1,.78)) if t>fr(1,.78) else blit(f,S100,(X0+X1)/2-S100.shape[1]/2,900)
    if c=="lan":
        z=ease((t-fr(2,.22))/1.6);xm=930
        vung(f,xm-60,Y0-60,1080,Y1+60,(190,130,40),1)
        for j in range(9):
            y=Y0-30+j*98;P=np.array([[x,y+8*math.sin(x*.05+t*3+j)] for x in range(xm-50,1080,8)],np.int32);cv2.polylines(f,[P],False,(236,206,150),4,cv2.LINE_AA)
        cv2.rectangle(f,(40,Y0),(X0-12,Y1),(190,150,110),3);blit(f,NHA,(X0-28)/2+20-NHA.shape[1]/2,860);thua(f,1,0)
        e=int(X1+(xm+60-X1)*z);g=int(X0-90*ease((t-fr(2,.45))/1.2));fl=.6+.25*math.sin(t*7)
        if e>X1+2:vung(f,X1,Y0,e,Y1,(60,60,235),fl);line(f,(e,Y0),(e,Y1),1,(255,255,255),6)
        if g<X0-2:vung(f,g,Y0,X0,Y1,(60,60,235),fl);line(f,(g,Y0),(g,Y1),1,(255,255,255),6)
        blit(f,S100,(X0+X1)/2-S100.shape[1]/2,900);coc(f,e,Y0,t,a-1);coc(f,e,Y1,t,a-1);coc(f,g,Y0,t,a-1);coc(f,g,Y1,t,a-1)
        pop(f,L1,540,170,t,a+.15);pop(f,LM,1056-LM.shape[1]//2,440,t,fr(2,.30));pop(f,LN,190,440,t,fr(2,.46));pop(f,L2,540,1490,t,fr(2,.72))
    if c=="ban":
        for o,x,l,g in((AVb,280,V2,0),(AVk,800,V4,1)):blit(f,l,x-l.shape[1]/2,480);blit(f,o,x-o.shape[1]/2,1130-o.shape[0]+5*math.sin(t*3+g))
        pop(f,NB,280,560,t,a+.1);pop(f,NM,800,560,t,a+.2);pop(f,B1,540,230,t,a+.2);pop(f,B2,540,1330,t,fr(3,.62),-3)
    if c=="do":
        pop(f,K0,540,200,t,a+.1);tt=[fr(4,.03),fr(4,.45),fr(5,.03)]
        for j,o in enumerate(V3):
            y=450+j*270;pop(f,o,540,y,t,tt[j]);pop(f,TICK,970,y-80,t,[fr(4,.38),fr(4,.95),fr(5,.68)][j])
        pop(f,K4,540,1330,t,fr(5,.78))
    if c=="ket":pop(f,k2,540,640,t,a+.2);pop(f,k1,540,820,t,a+.5);pop(f,k3,540,1000,t,a+.8)
    if q<.3 and i:f=cv2.addWeighted(f,ease(q/.3),LAST[c] if c in LAST else LAST.setdefault(c,nho(a-.02)),1-ease(q/.3),0)
    sub.ve(f,t);return f
LAST={}
def nho(t):
    s=sub.ve;sub.ve=lambda f,t:None
    try:return frame(t)
    finally:sub.ve=s
def o_(c):im=Image.new("RGBA",(480,680),(0,0,0,0));ImageDraw.Draw(im).rounded_rectangle((0,0,479,679),36,fill=c);return np_rgba(im)
V2,V4=o_((255,232,190,250)),o_((214,232,250,250));AVb=png("cam_xuc/nam_vui.png",470);AVk=png("cam_xuc/nu_lo.png",470);NB=the("NGƯỜI BÁN",NAVY,TR,46);NM=the("NGƯỜI MUA",NAVY,TR,46)
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,fr(0,.4),T["mo"][1]-.5,fr(1,.3),fr(1,.6),T["yen"][1]-.4,fr(2,.3),T["lan"][1]-.4,T["ban"][0]+1.3,T["ban"][1]-.4,fr(4,.6),fr(5,.5),T["do"][1]-.4,D-2]);print(D,T);sys.exit()
    n=Nhac(D,55);n.nen([(43,55,59,62),(48,55,60,64),(45,57,60,64),(50,57,62,65)],[71,74,76,79,83,86],beat=(0,1.25,2.5,3.75),step=5,br=.9)
    for c in N[1:]:n.giay(T[c][0],.05)
    n.giay(fr(0,.27),.05,1.5);[n.cop(T["yen"][0]+.65+j*.22,.12) for j in range(4)];n.nuoc(fr(2,.3),.10);n.cop(fr(3,.62)+.1,.26);n.cop(fr(2,.72)+.05,.2)
    for p in(fr(0,.42),fr(0,.62),fr(1,.36),fr(1,.74),fr(4,.38),fr(4,.95),fr(5,.68),fr(5,.78),T["ket"][0]+.5):n.ting(p,79,.06)
    n.tron(v,"am_nd5.wav");xuat(k,frame,D,"am_nd5.wav");print(D)
