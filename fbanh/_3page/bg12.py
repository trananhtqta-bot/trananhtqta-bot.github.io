from khung9 import *
_s={}
k="bg12";v,seg,D=giong(k,g1=.7,g2=.6,extra={6:1.0,7:1.1,8:.8,9:1.2},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh('e')
fr=lambda i,p:A[i]+(B[i]-A[i])*p
MOC=[(0,18*60+5),(T['giay'][0]-.01,18*60+9),(T['giay'][0],18*60+12),(T['tiec'][0]-.01,18*60+14),(T['tiec'][0],19*60+40),(T['ban'][0]-.01,20*60+12),(T['ban'][0],20*60+30),(T['ve'][0]-.01,21*60+5),(T['ve'][0],21*60+31),(T['bai'][0]-.01,21*60+48),(T['bai'][0],21*60+55),(T['nhin'][0],21*60+55),(T['mi'][0]-.01,21*60+58),(T['mi'][0],23*60+4),(D,23*60+20)]
def gio(t):m=int(np.interp(t,[a for a,_ in MOC],[b for _,b in MOC]));return f"{m//60:02d}:{m%60:02d}"
def giayto():
    im=Image.new("RGBA",(1000,1424),(0,0,0,0));d=ImageDraw.Draw(im);X=(44,40,60,255);b=lambda s:F("BVP-Bold",s);m=lambda s:F("BVP-Medium",s)
    d.text((500,150),"GIẤY THUÊ XE",font=b(100),fill=X,anchor="mm");d.line((250,230,750,230),fill=X,width=5)
    for y,l,r in((330,"Loại xe:","4 chỗ, màu trắng"),(430,"Nhận xe:","17:30")):d.text((120,y),l,font=m(56),fill=X,anchor="lm");d.text((900,y),r,font=b(56),fill=X,anchor="rm")
    d.rounded_rectangle((120,520,880,790),24,outline=(190,40,30,255),width=8);d.text((500,590),"TRẢ XE TRƯỚC",font=b(58),fill=(190,40,30,255),anchor="mm");d.text((500,700),"22:00",font=b(130),fill=(190,40,30,255),anchor="mm")
    d.text((500,890),"Quá 1 giờ: phạt 200.000đ",font=b(60),fill=X,anchor="mm")
    d.text((290,1090),"Bên cho thuê",font=m(46),fill=X,anchor="mm");d.text((720,1090),"Bên thuê",font=m(46),fill=X,anchor="mm")
    for cx in(290,720):
        P=[(int(cx-110+220*u),int(1190+34*math.sin(u*19+cx)*(1-u*.5))) for u in np.linspace(0,1,60)];d.line(P,fill=(40,60,150,255),width=6)
    return np_rgba(im)
GT=giayto()
def dong(t,do):
    g=gio(t);key=(g,do)
    if key not in _s:
        im=Image.new("RGBA",(640 if do else 330,150),(0,0,0,0));d=ImageDraw.Draw(im);w=im.width;d.rounded_rectangle((2,2,w-2,140),34,fill=(22,16,14,240));d.text((w-24 if 0 else 165,70),g,font=F("BVP-Bold",84),fill=(255,214,150,255),anchor="mm")
        if do:d.line((324,34,324,106),fill=(110,96,86,255),width=4);d.text((482,46),"Trả xe trước",font=F("BVP-Medium",38),fill=(230,220,210,255),anchor="mm");d.text((482,98),"22:00",font=F("BVP-Bold",52),fill=(255,96,80,255),anchor="mm")
        _s[key]=np_rgba(im)
    return _s[key]
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":return TR_.ve(1,L(0,90),L(0,40),L(992,840))[0]
    if c=="giay":
        f,P,s=TR_.ve(2,L(40,190),L(20,130),L(920,630));dan(f,GT,[P(262,163),P(761,163),P(749,877),P(234,867)])
        # trả lại hai ngón cái đè lên giấy
        g,_,_2=TR_.ve(2,L(40,190),L(20,130),L(920,630));hs=cv2.cvtColor(g[:HC],cv2.COLOR_BGR2HSV);m=((hs[:,:,0]<17)&(hs[:,:,1]>62)).astype(np.uint8)*255;vung=np.zeros_like(m)
        for pl in([(225,485),(312,485),(312,600),(262,672),(225,700)],[(696,485),(770,485),(770,800),(745,800),(696,600)]):cv2.fillPoly(vung,[np.int32([P(*z) for z in pl])],255)
        m=cv2.GaussianBlur(cv2.morphologyEx(cv2.bitwise_and(m,vung),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),(0,0),1.5)[:,:,None]/255.;f[:HC]=(f[:HC]*(1-m)+g[:HC]*m).astype(np.uint8);return f
    if c=="tiec":return TR_.ve(3,L(0,280),L(0,90),L(992,680))[0]
    if c=="ban":return TR_.ve(4,L(0,60),L(0,60),L(900,850))[0] if t<fr(3,.62) else TR_.ve(4,L(300,480),L(150,180),L(600,500))[0]
    if c=="ve":return TR_.ve(5,L(0,30),L(0,30),L(992,800))[0]
    if c=="bai":return TR_.ve(6,L(0,350),L(0,160),L(992,640))[0]
    if c=="nhin":
        if t<fr(6,.36):u=ease((t-a)/(fr(6,.36)-a));return TR_.ve(6,390-10*u,210-20*u,440-60*u)[0]
        u=ease((t-fr(6,.36))/(b-fr(6,.36)));return TR_.ve(7,50-50*u,60-60*u,860+132*u)[0]
    if c=="mi":return TR_.ve(8,L(0,60),L(0,60),L(992,860))[0]
    q=ease((t-a)/7);return TR_.ve(8,L(60,0),L(60,0),L(860,992))[0]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    if c!="ket":giua(f,dong(t,c!="mi" and t>T['giay'][0]),1385)
    else:ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,A[0]+3,A[1]+.6,B[1],A[2]+1,B[2],A[3]+1.5,B[3],A[4]+2,A[5]+1,B[5],fr(6,.2),B[6],A[7]+2,A[8]+1,A[9]+2]);print(D,T);sys.exit()
    n=Nhac(D,53);n.nen([(45,52,57,60),(41,48,53,57),(48,52,55,60),(43,50,55,59)],[69,72,74,76,79,81],beat=(0,1.8,3.1,4.9),step=6.2,br=.9)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for z in np.arange(A[1],T['nhin'][0],1.0):n.ting(z,98,.010)
    n.cop(fr(1,.3),.12);n.cop(fr(6,.02),.12);n.ting(fr(6,.4),88,.05);n.ting(A[9],76,.05);n.tron(v,"am_bg12.wav");xuat(k,frame,D,"am_bg12.wav");print(D)
