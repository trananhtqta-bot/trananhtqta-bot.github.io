from lib import *
# Cuốn album ảnh: tấm ảnh nâu "ngày đó" lật sang ảnh màu "bây giờ"
K="/home/claude/v/kho/";k="tv12";v,seg,D=giong(k,g1=.85,g2=.4,extra={},tail=4.6);T=canh(seg,D);N=list(T)
XD=(4,66,70,255);KEM=(255,248,230,255);CAM=(255,132,84,255);VANG=(255,214,102,255);NAU=(84,52,34,255);TRG=(255,255,252,255)
def png(p,h):
    im=Image.open(K+p).convert("RGBA");im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS);a=np_rgba(im);b=cv2.GaussianBlur(a[...,:3],(0,0),2);a[...,:3]=cv2.addWeighted(a[...,:3],1.5,b,-.5,0);return a
P=dict(h3="con_giap/tuat_cho.png",h2="con_giap/mui_de.png",h1="con_giap/suu_trau.png")
G={c:png(p,440) for c,p in P.items()};NHO={c:png(p,235) for c,p in P.items()}
PR=dict(h3=png("canh_doi_nguoi/quy_nhan.png",430),h2=png("canh_doi_nguoi/khai_truong.png",470),h1=png("do_vat/nha.png",450))
def bong(o):b=o.copy();b[...,:3]=(34,46,66);return b
def the(s,bg,c,z):return chu(s,"BVP-Bold",z,c,w=1040,bg=bg,r=22,px=36,py=8)
def nau(im):   # đổi sang màu ảnh cũ
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype("float32")/255;g=.16+.74*g;return np.clip(np.dstack([g*176,g*212,g*240]),0,255).astype(np.uint8)
# ---- trang album
s=2;im=Image.new("RGB",(W*s,H*s),(10,104,106));q=ImageDraw.Draw(im)
for x in range(0,W+1,27):q.line((x*s,0,x*s,H*s),fill=(14,112,113),width=2*s)
for y in range(0,H+1,27):q.line((0,y*s,W*s,y*s),fill=(7,97,99),width=2*s)
q.rectangle((0,0,46*s,H*s),fill=(4,66,70))
for y in range(90,H,150):q.ellipse((10*s,y*s,38*s,(y+28)*s),fill=(214,190,130))
R=np.random.default_rng(4)
def la(x,y,a,l,c):
    pts=[(x*s,y*s)];
    for u in np.linspace(0,1,14):pts.append(((x+l*u*math.cos(a)-l*.2*math.sin(math.pi*u)*math.sin(a))*s,(y+l*u*math.sin(a)+l*.2*math.sin(math.pi*u)*math.cos(a))*s))
    for u in np.linspace(1,0,14):pts.append(((x+l*u*math.cos(a)+l*.2*math.sin(math.pi*u)*math.sin(a))*s,(y+l*u*math.sin(a)-l*.2*math.sin(math.pi*u)*math.cos(a))*s))
    q.polygon(pts,fill=c)
for cx,cy,d in((1080,0,2.3),(1080,1920,-2.3),(46,1920,-.8)):
    for i in range(6):la(cx,cy,d+(i-2.5)*.27,250+30*(i%3),((22,140,122),(240,150,104),(12,124,112))[i%3])
NEN=np.asarray(im.resize((W,H),Image.LANCZOS))[:,:,::-1].copy()
# ---- cảnh trong ảnh 820x700
PW,PH=820,700
def canhanh(c,moi):
    s=2;im=Image.new("RGB",(PW*s,PH*s));q=ImageDraw.Draw(im);a,b=(np.array((120,206,240)),np.array((255,240,206))) if moi else (np.array((170,176,180)),np.array((214,214,210)))
    for y in range(PH*s):q.line((0,y,PW*s,y),fill=tuple(int(z) for z in a+(b-a)*min(1,y/(430*s))))
    if moi:q.ellipse((610*s,50*s,730*s,170*s),fill=(255,222,110))
    for x,y in((120,90),(430,60)) if moi else ((90,80),(330,60),(590,100)):
        for d,r in((0,38),(46,52),(98,36)):q.ellipse(((x+d-r)*s,(y-r)*s,(x+d+r)*s,(y+r)*s),fill=(255,255,255) if moi else (150,154,158))
    pts=[(0,PH*s)]+[(x*s,(400+34*math.sin(x*.009+1))*s) for x in range(0,PW+20,20)]+[(PW*s,PH*s)];q.polygon(pts,fill=(124,196,110) if moi else (150,150,130))
    q.rectangle((0,500*s,PW*s,PH*s),fill=(88,168,86) if moi else (128,122,100))
    q.polygon([(300*s,PH*s),(620*s,PH*s),(500*s,500*s),(440*s,500*s)],fill=(236,206,150) if moi else (168,158,132))
    if not moi:   # mái lều nhỏ, hàng rào xiêu
        q.polygon([(520*s,390*s),(650*s,300*s),(780*s,390*s)],fill=(110,100,84));q.rectangle((545*s,390*s,755*s,540*s),fill=(156,146,122));q.rectangle((620*s,430*s,690*s,540*s),fill=(90,82,70))
        for x in range(20,400,62):q.line((x*s,480*s,(x+8)*s,570*s),fill=(96,88,72),width=9*s)
        q.line((10*s,510*s,400*s,526*s),fill=(96,88,72),width=8*s)
    f=np.asarray(im.resize((PW,PH),Image.LANCZOS))[:,:,::-1].copy()
    if moi:o=PR[c];blit(f,o,PW-o.shape[1]-20,PH-o.shape[0]-(40 if c!="h1" else 70))
    return f
def anh(pic,cap,mau):   # tấm ảnh viền trắng, dòng ghi chú dưới
    s=1;w,h=PW+56,PH+168;im=Image.new("RGBA",(w+16,h+16),(0,0,0,0));q=ImageDraw.Draw(im);q.rectangle((12,14,w+14,h+14),fill=(0,30,32,110));q.rectangle((0,0,w,h),fill=(255,253,246,255));q.text((w/2,PH+92),cap,font=F("BVP-Bold",84),fill=mau,anchor="mm");o=np_rgba(im);o[28:28+PH,28:28+PW,:3]=pic;return o
def noi(s,w,c=(255,255,255,255)):
    n=len(s.split("\n"));h=48+n*60;im=Image.new("RGBA",(w,h+40),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((0,0,w-1,h),36,fill=c);q.polygon([(w*.62,h-4),(w*.78,h-4),(w*.84,h+38)],fill=c)
    for i,x in enumerate(s.split("\n")):q.text((w/2,h/2+(i-(n-1)/2)*60-4),x,font=F("BVP-Bold",50),fill=NAU,anchor="mm")
    return np_rgba(im)
CHE=dict(h3="Thật thà thế,\nsao giàu được!",h2="Hiền quá,\ndễ bắt nạt!",h1="Làm thế bao giờ\nmới khá?")
CU,CUB,MOI={},{},{}
HOI=chu("?","BVP-Bold",250,VANG)
for c in G:
    g=G[c];f=canhanh(c,0);b=f.copy();blit(f,g,60,PH-g.shape[0]-34);CU[c]=anh(nau(f),"NGÀY ĐÓ",NAU)
    b=nau(b);blit(b,bong(g),60,PH-g.shape[0]-34);blit(b,HOI,60+g.shape[1]/2-HOI.shape[1]/2,PH-g.shape[0]*.52-HOI.shape[0]/2-34);CUB[c]=anh(b,"NGÀY ĐÓ",NAU)
    f=canhanh(c,1);blit(f,g,30,PH-g.shape[0]-34);MOI[c]=anh(f,"BÂY GIỜ",(224,84,40,255))
CB={c:noi(x,470) for c,x in CHE.items()}
CC={"h3":("HẠNG 3","Tuổi Tuất","1970 · 1982 · 1994 · 2006","Khách tin, khách tìm về"),"h2":("HẠNG 2","Tuổi Mùi","1967 · 1979 · 1991 · 2003","Tự mở được cửa hàng"),"h1":("HẠNG 1","Tuổi Sửu","1961 · 1973 · 1985 · 1997","Mua đất, xây nhà")}
O={c:(the(a,CAM,TRG,60),chu(b,"BVP-Bold",150,KEM,w=1060),chu(d,"BVP-Bold",56,VANG,w=1060),the(e,VANG,XD,64)) for c,(a,b,d,e) in CC.items()}
DOAN=chu("Tuổi nào đây?","BVP-Bold",110,KEM,w=1060)
MOC={"h3":.62,"h2":.60,"h1":.60}   # lúc lật ảnh
def nhoanh(c,mau,hoi):
    w,h=300,370;f=np.full((270,260,3),(236,214,180)[::1],np.uint8);f[:]=((150,196,226) if not mau else (190,226,150));o=NHO[c];x=130-o.shape[1]/2;blit(f,bong(o) if hoi else o,x,262-o.shape[0])
    if hoi:z=chu("?","BVP-Bold",130,VANG);blit(f,z,130-z.shape[1]/2,150-z.shape[0]/2)
    im=Image.new("RGBA",(w+10,h+10),(0,0,0,0));q=ImageDraw.Draw(im);q.rectangle((8,10,w+8,h+8),fill=(0,30,32,110));q.rectangle((0,0,w,h),fill=(255,253,246,255))
    if not hoi:q.text((w/2,325),CC[c][1],font=F("BVP-Bold",48),fill=NAU,anchor="mm")
    a=np_rgba(im);a[20:290,20:280,:3]=f;return a
AH={c:nhoanh(c,0,1) for c in G};AM={c:nhoanh(c,1,0) for c in G}
t0=the("3 CON GIÁP",CAM,TRG,76);t1=chu("Từng bị\ncoi thường","BVP-Bold",150,KEM,w=1040,lh=1.12);t2=chu("sau này ai cũng nể","BVP-Bold",96,VANG,w=1040)
d1=chu("Nhớ ơn người","BVP-Bold",136,KEM,w=1040);d2=chu("đã tin mình lúc khó","BVP-Bold",92,VANG,w=1040)
def anhdan():
    f=canhanh("h3",0);o=png("cam_xuc/nam_buon.png",430);blit(f,o,60,PH-455);b=png("gia_dinh/ba.png",520);blit(f,b,520,PH-545);return anh(cv2.addWeighted(nau(f),.45,f,.55,0),"Vẫn tin con",NAU)
AD=anhdan()
kt=[chu("Lúc khó khăn nhất,\nai vẫn tin bạn?","BVP-Bold",97,KEM,w=1040,lh=1.22),the("Zalo 0348 978 862",VANG,XD,82),chu("Tử Vi · Kinh Dịch · Trần Gia","BVP-Bold",50,KEM),chu("Theo quan niệm dân gian, mang tính tham khảo","BVP-Medium",36,KEM,w=1000)]
sub=Sub(seg,KEM,VANG,XD,fn="BVP-Bold",size=54,y=1752,w=930)
LO=.95;CX=562
fr=lambda c,p:seg[N.index(c)]['a']+(seg[N.index(c)]['b']-seg[N.index(c)]['a'])*p
def giua(f,o,y,al=1,sc=1,x=CX,rot=0,sx=1):blit(f,o,x-o.shape[1]/2,y,al,sc,rot,sx)
def ghim(f,x,y,r=0):   # miếng băng dính
    o=np.zeros((54,190,4),np.uint8);o[...,:3]=(120,190,250);o[...,3]=215;blit(f,o,x-95,y-27,1,1,r)
def canhhinh(c,t):
    a,b=T[c];q=t-a;f=NEN.copy();r=q-LO
    if c in CC:
        tm=fr(c,MOC[c]);z=(t-tm)/.55;rot=-1.6 if c!="h2" else 1.6;vao=ease(q/.35)
        o=CUB[c] if r<0 else CU[c]
        if z>=.5:o=MOI[c];rot=-rot*.6
        sx=1 if z<=0 or z>=1 else max(.03,abs(math.cos(math.pi*z)))
        y=70+1100*0+ (1-vao)*-300
        if sx<1:giua(f,o,y,1,1,CX,0,sx)
        else:giua(f,o,y,1,1,CX,rot)
        if sx==1:ghim(f,CX,y+4,rot+3)
        x=t-fr(c,.24)
        if x>0 and z<=0:blit(f,CB[c],520,y+95,ease(x/.12),.8+.2*back(x/.3) if x<.3 else 1)
        giua(f,O[c][0],960+20,ease(q/.25),1,CX)
        if r<0:giua(f,DOAN,1090+20,ease(q/.3))
        else:giua(f,O[c][1],1062+20,ease(r/.15),.75+.25*back(r/.4) if r<.4 else 1);giua(f,O[c][2],1290,ease((r-.2)/.3))
        z=t-fr(c,.76)
        if z>0:giua(f,O[c][3],1435,ease(z/.15),.75+.25*back(z/.35) if z<.35 else 1)
    elif c=="mo":
        giua(f,t0,130);giua(f,t1,270);giua(f,t2,650,ease((t-fr("mo",.62))/.3) if t<fr("mo",.62)+.4 else 1)
        for i,h in enumerate(("h3","h1","h2")):
            x=(230,562,894)[i];y=(900,1010,900)[i];giua(f,AH[h],y,1,1.05,x,(5,-2,-5)[i]+1.5*math.sin(t*1.7+i));ghim(f,x,y-6,(5,-2,-5)[i])
    elif c=="dan":
        giua(f,d1,110,ease((q-.1)/.4));giua(f,d2,300,ease((t-fr(c,.5))/.4));giua(f,AD,480+200*(1-ease(q/.5)),ease(q/.4),1,CX,-1.5);ghim(f,CX,488+200*(1-ease(q/.5)),2)
    else:
        giua(f,kt[0],130,ease(q/.3))
        for i,h in enumerate(("h3","h1","h2")):
            x=(230,562,894)[i];y=(500,700,500)[i];giua(f,AM[h],y-6*abs(math.sin(t*2+i)),ease((q-.1*i)/.3),1.05,x,(5,-2,-5)[i])
        for i,(o,y) in enumerate(zip(kt[1:],(1220,1380,1465))):giua(f,o,y,ease((q-.3-.2*i)/.3))
    return f
def frame(t):
    i=max(j for j,x in enumerate(N) if T[x][0]<=t);c=N[i];f=canhhinh(c,t)
    if i:
        q=(t-T[c][0])/.35
        if q<1:f=cv2.addWeighted(f,ease(q),canhhinh(N[i-1],T[c][0]-.001),1-ease(q),0)
    if not(c in CC and t<T[c][0]+LO+.1):sub.ve(f,t)
    return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,2.8,T["h3"][0]+.7,fr("h3",.45),fr("h3",MOC["h3"])+.15,T["h3"][1]-.5,fr("h2",.45),T["h2"][1]-.5,T["h1"][0]+.8,fr("h1",.5),T["h1"][1]-.4,T["dan"][1]-.5,D-4,D-.5]);print(D);sys.exit()
    n=Nhac(D,412);n.nen([(48,55,60,64),(45,52,57,60),(41,48,57,60),(43,50,55,59)],[72,74,76,79,81,84],beat=(0,.9,1.8,2.7,3.6),step=4.8,br=.8)
    for c in N[1:]:n.giay(T[c][0],.09)
    for c in CC:n.ting(T[c][0]+LO,79,.08);n.ting(T[c][0]+LO+.14,84,.05);n.giay(fr(c,MOC[c]),.16,.5);n.ting(fr(c,MOC[c])+.35,88,.05);n.ting(fr(c,.76),81,.05)
    n.tron(v,"am_tv12.wav");xuat(k,frame,D,"am_tv12.wav",crf=22);print(D)
