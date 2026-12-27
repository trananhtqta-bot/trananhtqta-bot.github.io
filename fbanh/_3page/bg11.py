from khung9 import *
_s={}
k="bg11";v,seg,D=giong(k,g1=.7,g2=.5,extra={2:.9,5:.9,6:.7,7:1.0,8:1.0,9:1.2},tail=3.6)
for i,s in enumerate(seg):
    if i==5:s['c']='app2'
T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh('v')
fr=lambda i,p:A[i]+(B[i]-A[i])*p
XANH=(38,140,92);XD=(38,140,92,255);XAM=(120,116,110,255);DEN=(34,30,28,255)
GIO=[(2,40),(5,1450),(7,1200),(9,1500),(11,3000),(14,1300),(16,1400),(18,1360),(20,750)]  # tổng 12.000
assert sum(x for _,x in GIO)==12000
so=lambda n:f"{int(n):,}".replace(",",".")
def man(n,q,chon=None):
    """màn hình app đếm bước, 460x980"""
    im=Image.new("RGB",(460,980),(252,252,250));d=ImageDraw.Draw(im);d.text((230,70),"Bước chân của mẹ",font=F("BVP-Bold",40),fill=DEN,anchor="mm")
    d.arc((70,130,390,450),0,360,fill=(226,232,226),width=30);d.arc((70,130,390,450),-90,-90+359*q,fill=XANH,width=30)
    d.text((230,276),so(n),font=F("BVP-Bold",62),fill=DEN,anchor="mm");d.text((230,344),"bước",font=F("BVP-Medium",40),fill=XAM,anchor="mm")
    d.text((34,540),"Theo giờ",font=F("BVP-Bold",34),fill=DEN,anchor="lm")
    for h in range(24):
        x=34+h*16.4;z=dict(GIO).get(h,0);y=z/3000*250*min(1,q*1.2);d.rounded_rectangle((x,840-max(5,y),x+11,840),4,fill=(196,44,34) if chon==h else XANH if z else (222,226,220))
    if chon is not None:d.text((34+chon*16.4+6,800),f"{dict(GIO)[chon]}",font=F("BVP-Bold",32),fill=(196,44,34),anchor="mm")
    for h in(0,6,12,18):d.text((34+h*16.4,880),f"{h}h",font=F("BVP-Medium",28),fill=XAM,anchor="lm")
    a=np.asarray(im)[:,:,::-1];return np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
_mk=cv2.imread("a28/v3.png");_m=(_mk.min(2)>246).astype(np.uint8);_n,_l,_s2,_=cv2.connectedComponentsWithStats(_m);_m=cv2.GaussianBlur((_l==1+_s2[1:,4].argmax()).astype('float32'),(0,0),1)
QD=[(500,372),(675,385),(622,768),(446,734)]
_v3=TR_.I[3].copy()
def dien(n,q,x,y,w,chon=None):
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[460,0],[460,980],[0,980]])*1.0,np.float32(QD)*3);big=cv2.warpPerspective(man(n,q,chon)[:,:,:3],M,(993*3,1584*3),flags=cv2.INTER_AREA)
    f,P,b=TR_.ve(3,x,y,w);h=w*HC/W;x=min(max(x,0),993-w);y=max(y,0)
    s=cv2.warpAffine(big,np.float32([[b/3,0,-x*b],[0,b/3,-y*b]]),(W,HC),flags=cv2.INTER_AREA);m=cv2.warpAffine(_m,np.float32([[b,0,-x*b],[0,b,-y*b]]),(W,HC),flags=cv2.INTER_LINEAR)[:,:,None]*MASK
    f[:HC]=(f[:HC]*(1-m)+s*m).astype(np.uint8);return f
def the(gio,buoc,col=XD):
    key=("the",gio,buoc,col)
    if key not in _s:
        g=F("BVP-Bold",62);h=F("BVP-Bold",62);u=F("BVP-Medium",44);w1=g.getlength(gio) if gio else 0;w2=h.getlength(buoc);w3=u.getlength(" bước");w=int((w1+76 if gio else 0)+w2+w3+80)
        im=Image.new("RGBA",(w+10,146),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,10,w+8,144),34,fill=(90,60,30,60));d.rounded_rectangle((2,2,w,134),34,fill=(255,255,255,252));x=40
        if gio:d.text((x,68),gio,font=g,fill=DEN,anchor="lm");x+=w1+36;d.line((x,34,x,102),fill=(214,208,200,255),width=4);x+=40
        d.text((x,68),buoc,font=h,fill=col,anchor="lm");d.text((x+w2,72),"  bước",font=u,fill=XAM,anchor="lm");_s[key]=np_rgba(im)
    return _s[key]
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":return TR_.ve(1,L(0,0),L(0,60),L(992,860))[0]
    if c=="vong":return TR_.ve(2,L(0,240),L(0,340),L(992,640))[0]
    if c=="app":
        z=ease((t-a)/(fr(2,.42)-a));u=ease((t-fr(2,.28))/1.3);return dien(12000*u,.98*u,330*z+15*q,330*z,992-520*z-15*q)
    if c=="sang":return TR_.ve(4,L(0,40),L(0,20),L(992,900))[0]
    if c=="trua":return TR_.ve(5,L(60,90),L(0,20),L(930,820))[0]
    if c=="app2":return dien(12000,.98,L(330,420),L(330,500),L(460,300),2 if t>fr(5,.3) else None)
    if c=="dem":return TR_.ve(6,L(0,0),L(0,90),L(992,900))[0]
    if c=="lang":return TR_.ve(7,L(0,190),L(0,60),L(992,740))[0]
    if c=="bop":return TR_.ve(8,L(0,20),L(30,90),L(992,900))[0]
    q=ease((t-a)/7);return TR_.ve(8,L(110,0),L(20,0),L(870,992))[0]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":giua(f,TEN,y)
    if c=="app" and t>fr(2,.28):giua(f,the(None,so(12000*ease((t-fr(2,.28))/1.3))),y)
    if c=="sang":pop(f,the("05:10",so(1450*ease((t-a-.3)/1.6))),y,t,a+.15)
    if c=="trua":pop(f,the("11:40",so(3000*ease((t-a-.3)/1.6))),y,t,a+.15)
    if c in("app2","dem") and t>fr(5,.3):pop(f,the("02:00","40",(196,44,34,255)),y,t,fr(5,.3))
    if c=="ket":ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
TEN=chu("40 bước lúc 2 giờ đêm","Lora",84,DO,w=1000)
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,A[0]+2.5,A[1]+1,B[1],A[2]+.5,fr(2,.45),B[2],A[3]+3,A[4]+3,fr(5,.2),B[5],A[6]+2,A[7]+2.5,A[8]+2,A[9]+2]);print(D,T);sys.exit()
    n=Nhac(D,47);n.nen([(41,48,53,57),(45,52,57,60),(43,50,55,59),(48,52,55,60)],[72,74,76,79,81],beat=(0,2.1,4.3),step=6.6,br=.85)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for z in np.arange(A[3],B[4],.62):n.cop(z,.03)      # bước chân
    for z in(fr(5,.36),fr(5,.36)+.7,fr(5,.36)+1.4,A[6]+.2,A[6]+.9,A[6]+1.6):n.cop(z,.05)
    n.ting(fr(2,.5),88,.05);n.ting(fr(5,.3),84,.05);n.ting(A[9],76,.05);n.tron(v,"am_bg11.wav");xuat(k,frame,D,"am_bg11.wav");print(D)
