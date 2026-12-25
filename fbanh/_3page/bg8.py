from khung_bg import *
k="bg8";v,seg,D=giong(k,g1=.7,g2=.45,extra={1:.6,2:.8,3:.9,4:.8,5:.6,6:1.2,7:1.0,8:.8,9:1.0,10:1.0},tail=3.4);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
v=np.array(v,dtype='float32')
def lang(i,lo=.15,hi=.85):   # giữa quãng lặng dài nhất trong câu i
    a,b=int(fr(i,lo)*S),int(fr(i,hi)*S);e=np.convolve(np.abs(v[a:b]),np.ones(900)/900,'same')<.012;best=(0,0);c=0
    for j,x in enumerate(e):
        c=c+1 if x else 0
        if c>best[0]:best=(c,j)
    return (a+best[1]-best[0]/2)/S
G1,G2,G4=lang(2,.22,.52),lang(3,.2,.6),lang(9,.2,.65)
NHAI=[(A[2]-.05,G1),(G2,B[3]+.05),(A[5]-.05,B[5]+.05),(G4,B[9]+.05)]   # những đoạn gấu nói
for a,b in NHAI:   # nghe như qua cái loa nhỏ
    i,j=int(a*S),int(b*S);w=v[i:j];z=sosfilt(butter(3,[380,3600],'band',fs=S,output='sos'),w);z=np.tanh(z*2.2)/2.2;m=(.25*w+.95*z);m*=np.sqrt((w**2).mean()/((m**2).mean()+1e-9));v[i:j]=m
ENV=np.convolve(np.abs(v),np.ones(1500)/1500,'same')[::S//60];ENV/=np.percentile(ENV,99)
_p=cv2.resize(cv2.imread("a28/8.png"),(1100,1650))[1240:1620];GIAY=np.vstack([_p,_p[::-1]]*3)[:H];_r=np.random.default_rng(4)
def tranh(n,cat=1120,h=1230,mep=80):
    im=cv2.imread(f"a28/{n}.png")[:cat];s=h/cat;im=cv2.resize(im,(max(1080,round(1024*s)),h),interpolation=cv2.INTER_CUBIC);w=im.shape[1];o=np.hstack([GIAY,GIAY])[:,:w].astype('float32')
    z=cv2.resize(_r.random((6,24)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC);a=np.clip((h-np.arange(h)[:,None]-z*70)/mep,0,1);a=(a*a*(3-2*a))[:,:,None];o[:h]=im*a+o[:h]*(1-a);return o.astype(np.uint8)
Q={n:tranh(n) for n in range(1,9)};SC=1230/1120
def cam2(n,z,cx,cy):
    im=Q[n];b=max(W/im.shape[1],H/im.shape[0])*z;x=min(max(cx*im.shape[1]-W/b/2,0),im.shape[1]-W/b);y=min(max(cy*H-H/b/2,0),H-H/b)
    return cam(im,z,cx,cy),lambda px,py:((px*SC-x)*b,(py*SC-y)*b,b)
NUT={1:(601,725),2:(537,703),4:(541,712),8:(602,707)}
def song(f,P,n,t,t0,dai=1.6):   # vòng sóng toả từ nút đỏ
    x,y,b=P(*NUT[n])
    for j in range(3):
        q=(t-t0-j*.28)/dai
        if 0<q<1:
            g=f.copy();cv2.circle(g,(int(x),int(y)),int((60+230*q)*b),(60,60,235),10,cv2.LINE_AA);al=.75*(1-q);f[:1200]=cv2.addWeighted(g[:1200],al,f[:1200],1-al,0)
_cl={}
def the(nh,phai,col):
    key=(nh,phai)
    if key not in _cl:
        im=Image.new("RGBA",(904,230),(0,0,0,0));q=ImageDraw.Draw(im);q.rounded_rectangle((12,14,898,226),36,fill=(90,60,30,60));q.rounded_rectangle((6,6,890,216),36,fill=(255,255,255,250));q.ellipse((34,46,164,176),fill=col);q.polygon([(84,80),(84,142),(134,111)],fill=TR)
        q.text((196,48),nh,font=F("BVP-Bold",46),fill=(34,30,28,255),anchor="lm");q.text((866,48),phai,font=F("BVP-Bold",40),fill=(140,130,120,255),anchor="rm");_cl[key]=np_rgba(im)
    return _cl[key]
def may(f,t,nh,phai,a,b,col=(196,44,34,255),y=1400,hien=None):
    u=ease((t-(hien or a-.25))/.25)
    if u<=0:return
    o=the(nh,phai,col).copy();n=44;x0,x1=196,864
    for i in range(n):
        s=a+(b-a)*i/n;e=ENV[min(len(ENV)-1,int(s*60))];hh=int(8+62*min(1,max(0,e)));x=int(x0+(x1-x0)*i/n);da=t>=s;c=col[:3][::-1] if da else (214,208,200)
        cv2.rectangle(o,(x,142-hh//2-4),(x+8,142+hh//2+4),(*c,255),-1)
    giua(f,o,y,u)
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
ten=chu("Con gấu biết nhại","Lora",108,DO,w=1000);GIO=nhan("23:04",54,(18,14,12,215));SG=nhan("06:40",54,(18,14,12,215));TD=nhan("Tối hôm ấy",50,(18,14,12,215))
C1,C2,C3=NHAI[0],NHAI[1],NHAI[2]
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a))
    if c=="mo":
        f,P=cam2(1,1.0+.12*q,.56,.30);song(f,P,1,t,fr(0,.52));return f
    if c=="dem":
        f,P=cam2(2,1.0+.16*q,.52,.33);song(f,P,2,t,fr(1,.72));return f
    if c=="c1":
        if t<G1+.05:f,P=cam2(4,1.04+.05*(t-a),.53,.33);song(f,P,4,t,a+.1);return f
        return cam2(3,1.0+.10*ease((t-G1)/(b-G1)),.48,.24)[0]
    if c=="c2":f,P=cam2(4,1.12+.05*(t-a),.53,.36);song(f,P,4,t,fr(3,.12));song(f,P,4,t,G2);return f
    if c=="c3":
        if t<A[5]-.3:f,P=cam2(4,1.13+.03*(t-a),.53,.36);song(f,P,4,t,fr(4,.1));return f
        return cam2(1,1.06+.10*ease((t-A[5]+.3)/3),.45,.26)[0]
    if c=="ngoi":return cam2(5,1.0+.10*q,.46,.28)[0]
    if c=="giay":return cam2(6,1.0+.13*q,.38,.32)[0]
    if c=="giay2":return cam2(7,1.0+.07*q,.52,.28)[0]
    if c=="toi":
        f,P=cam2(8,1.0+.07*q,.52,.28);song(f,P,8,t,G4-.1);return f
    return cam2(8,1.07+.05*ease((t-a)/6),.52,.28)[0]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c not in(N[0],"ket") and t-a<.28:u=ease((t-a)/.28);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    if c=="mo":giua(f,ten,1390)
    if c=="dem":pop(f,GIO,100,t,a+.2,x=150)
    if c=="c1":may(f,t,"Gấu nhại","1/3",*C1,hien=a+.05)
    if c=="c2":may(f,t,"Gấu nhại","2/3",*C2,hien=a+.05)
    if c=="c3":may(f,t,"Gấu nhại","3/3",*C3,col=(222,140,30,255),hien=a+.05)
    if c=="giay":pop(f,SG,100,t,a+.2,x=150)
    if c=="toi":pop(f,TD,100,t,a+.2,x=190);may(f,t,"Gấu nhại","mới",*NHAI[3],col=(40,150,80,255),hien=a+.05)
    if c=="ket":ket(f,t,A[10]+.4)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,fr(0,.75),T["dem"][0]+1.5,fr(1,.95),A[2]+1,G1+1,G2+.8,fr(4,.6),fr(5,.6),T["ngoi"][0]+2,T["giay"][0]+2,T["giay2"][0]+2,G4+.8,A[10]+2,D-.5]);print(D,T,NHAI);sys.exit()
    n=Nhac(D,37);n.nen([(45,52,57,60),(41,48,53,57),(43,50,55,59),(45,52,57,60)],[69,72,74,76,79,81],beat=(0,2.1,4.3),step=6.6,br=.85)
    for c in N[1:9]:n.giay(T[c][0],.04,.3)
    for z in(fr(1,.72),T["c1"][0]+.05,fr(3,.12),fr(4,.1),G4-.15):n.cop(z,.14);n.ting(z+.06,88,.05);n.ting(z+.16,93,.04)
    n.ting(A[10],76,.05);n.tron(v,"am_bg8.wav");xuat(k,frame,D,"am_bg8.wav");print(D)
