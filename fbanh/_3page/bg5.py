from khung_bg import *
k="bg5";v,seg,D=giong(k,g1=.8,g2=.45,extra={1:.5,2:.4,3:.6,4:.9,6:1.2,7:1.0,8:.9},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
Q={x:anh(f"a26/{x}.png") for x in("van","com","tay","ngu","bc","cuoi")}
def the(w,h,fill=(255,255,255,250),r=36):
    im=Image.new("RGBA",(w+24,h+24),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((12,16,w+20,h+22),r,fill=(90,60,30,60));q.rounded_rectangle((6,6,w+12,h+12),r,fill=fill);return im,q
def nho():   # thẻ cuộc gọi nhỡ
    im,q=the(900,230);q.ellipse((44,58,166,180),fill=(214,52,38,255));q.text((105,117),"3",font=F("BVP-Bold",84),fill=TR,anchor="mm")
    q.text((206,52),"Mẹ",font=F("BVP-Bold",64),fill=(30,30,34,255));q.text((206,136),"3 cuộc gọi nhỡ",font=F("BVP-Bold",50),fill=(214,52,38,255));q.text((880,60),"19:10",font=F("BVP-Medium",38),fill=(130,130,136,255),anchor="ra");return np_rgba(im)
def bong(s,xanh=True,ph=None):
    f=F("BVP-Bold",54);w=int(f.getlength(s))+90;im,q=the(w,112,(24,120,242,255) if xanh else (255,255,255,250),54);q.text((w/2+9,64),s,font=f,fill=TR if xanh else (30,30,34,255),anchor="mm");return np_rgba(im)
def go(s,con):  # ô soạn tin
    im,q=the(900,130,r=60);f=F("BVP-Bold",54)
    if s:q.text((60,71),s,font=f,fill=(30,30,34,255),anchor="lm")
    else:q.text((60,71),"Nhắn tin...",font=f,fill=(190,190,196,255),anchor="lm")
    if con:x=64+(f.getlength(s) if s else 0);q.rectangle((x,40,x+5,102),fill=(24,120,242,255))
    return np_rgba(im)
def goi(s,col,nut):
    im,q=the(900,170);q.text((60,58),"Mẹ" if nut!="con" else "Con trai",font=F("BVP-Bold",56),fill=(30,30,34,255),anchor="lm");q.text((60,122),s,font=F("BVP-SemiBold",42),fill=col,anchor="lm");q.ellipse((760,32,876,148),fill=(40,170,90,255) if nut!="do" else (214,52,38,255))
    im2=im;a=ImageDraw.Draw(im2);a.arc((790,62,846,128),200,340,fill=TR,width=16);a.rounded_rectangle((784,84,806,110),6,fill=TR);a.rounded_rectangle((830,84,852,110),6,fill=TR);return np_rgba(im)
NHO=nho();BAN=bong("Con đang bận.");BAN2=bong("Con đang bận.",False);CAU="Con ăn cơm chưa?"
G1=goi("Đang gọi...",(120,120,126,255),"");G2=goi("Không trả lời",(214,52,38,255),"do");G3=goi("Đã kết nối · 00:01",(40,150,80,255),"con");G4=bong("Con ăn cơm chưa?",False)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1650,w=950);sub.c[-1]["b"]=D
CL=dict(van=("ĐIỆN THOẠI CỦA CON",19*3600+12*60),com=("CAM · NHÀ MẸ",19*3600+13*60),tay=("CAM · NHÀ MẸ",19*3600+20*60),ngu=("CAM · NHÀ MẸ",22*3600+48*60),bc=("BAN CÔNG",23*3600+41*60),cuoi=("CAM · NHÀ MẸ",6*3600+5*60))
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a))
    if c=="van":return cam(Q["van"],1.0+.10*q,.62,.45)
    if c=="com":return cam(Q["com"],1.0+.10*q,.45,.38)
    if c=="tay":return cam(Q["tay"],1.0+.08*q,.62,.36)
    if c=="ngu":
        f=cam(Q["ngu"],1.0+.10*q,.55,.38);return f
    if c=="bc":return cam(Q["bc"],1.0+.14*ease((t-a)/(b-a)),.45,.24)
    return cam(Q["cuoi"],1.08-.08*ease((t-T["cuoi"][0])/6),.45,.3)
CH=1425
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c in CL and c!=N[0] and t-a<.3:nhieu(f,1-(t-a)/.3,t)
    if c in CL:hud(f,*CL[c],t-a)
    if c=="van":
        u=ease((t-fr(0,.45))/.3);giua(f,NHO,CH-150*0-120*u*0,1-u*0 if u<1 else 0) if u<1 else None
        if u>0:pop(f,BAN,CH,t,fr(0,.62),700)
    if c=="com":pop(f,BAN2,CH,t,a+.3,380)
    if c=="tay":
        t1,t2,t3=fr(2,.05),fr(2,.45),fr(2,.60);n=int(len(CAU)*min(1,max(0,(t-t1)/(t2-t1))))
        if t>t3:n=int(len(CAU)*max(0,1-(t-t3)/.7))
        giua(f,go(CAU[:n],t%.9<.55),CH)
    if c=="bc":o=G1 if t<fr(4,.62) else G2;sh=5*math.sin(t*50) if (t<fr(4,.62) and t%1.4<.5) else 0;giua(f,o,CH,ease((t-a)/.25),1,W/2+sh)
    if c=="cuoi":
        z=fr(6,.40)
        if t<fr(6,.62):giua(f,G1 if t<z else G3,CH,ease((t-a)/.25))
        else:pop(f,G4,CH,t,fr(6,.62),420)
    if c=="ket":ket(f,t,A[8]-.2)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T["van"][1]-.4,T["com"][0]+1.5,fr(2,.4),T["tay"][1]-.4,T["ngu"][0]+2,T["bc"][0]+1.5,fr(5,.5),fr(6,.3),fr(6,.55),T["cuoi"][1]-.4,A[7]+1.5,D-.5]);print(D,T);sys.exit()
    n=Nhac(D,21);n.nen([(45,52,57,60),(41,48,57,60),(48,55,60,64),(43,50,59,62)],[69,72,74,76,79,81],beat=(0,2.0,4.2),step=6.6,br=.8)
    for c in N[1:7-1]:n.giay(T[c][0],.06,.3)
    n.ting(.15,76,.06);n.ting(fr(0,.62),84,.06);n.ting(T["com"][0]+.3,84,.05)
    for i in range(12):n.but(fr(2,.05)+i*(fr(2,.45)-fr(2,.05))/12,.05,.05)
    for z in (T["bc"][0]+.3,T["bc"][0]+1.7,T["bc"][0]+3.1,T["cuoi"][0]+.3):
        for i in range(8):n.ting(z+i*.06,69+7*(i%2),.022)
    n.ting(fr(6,.40),81,.08);n.ting(A[8],76,.05);n.tron(v,"am_bg5.wav");xuat(k,frame,D,"am_bg5.wav");print(D)
