from khung30 import *
import calendar
_s={}
k="bg14";v,seg,D=giong(k,g1=.7,g2=.6,extra={2:.8,3:.9,5:.8,6:.9,7:1.0,8:1.2},tail=3.8);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh30('b')
fr=lambda i,p:A[i]+(B[i]-A[i])*p
DOM={2:18,5:2,7:5,10:18}                       # ngày anh về, khoanh đỏ
CHI={1:17,3:15,6:14,8:12,9:13,11:8,12:13}      # ngày hứa rồi thôi, bút chì đã tẩy
C=100;VT=1.25
def cho_ngay(m,ng,nam=2026):
    w=calendar.monthrange(nam,m)[0]+ng-1;return w%7,w//7
def to(m,nam=2026,do=None,chi=None):
    """tờ tháng phẳng, ô C px, hàng tiêu đề cao VT ô. do=(ngày,phần vòng) chi=(ngày,đậm,phần vòng)"""
    im=Image.new("RGBA",(7*C,int((6+VT)*C)),(60,40,30,0));d=ImageDraw.Draw(im);y0=VT*C;M=(56,40,34,235)
    d.text((3.5*C,y0-.82*C),f"THÁNG {m} · {nam}",font=F("BVP-Bold",56),fill=(170,36,30,255),anchor="mm")
    for i,x in enumerate(["T2","T3","T4","T5","T6","T7","CN"]):d.text(((i+.5)*C,y0-.24*C),x,font=F("BVP-Bold",32),fill=(170,36,30,255) if i==6 else M,anchor="mm")
    for ng in range(1,calendar.monthrange(nam,m)[1]+1):
        i,j=cho_ngay(m,ng,nam);d.text(((i+.5)*C,y0+(j+.5)*C),str(ng),font=F("BVP-Bold",44),fill=(170,36,30,255) if i==6 else M,anchor="mm")
    def vong(ng,col,q,w,lech=0):
        i,j=cho_ngay(m,ng,nam);cx,cy=(i+.5)*C,y0+(j+.5)*C;P=[]
        for u in np.linspace(0,1.12*q,max(2,int(70*q))):g=math.radians(-160+360*u);r=1+.06*math.sin(u*7)+.05*u;P.append((cx+44*r*math.cos(g),cy+38*r*math.sin(g)+lech))
        d.line(P,fill=col,width=w,joint="curve")
    if chi:
        ng,dam,q=chi
        if dam<1:
            i,j=cho_ngay(m,ng,nam);lop=Image.new("RGBA",im.size,(0,0,0,0));e=ImageDraw.Draw(lop);cx,cy=(i+.5)*C,y0+(j+.5)*C
            for z in range(7):e.line((cx-54,cy-40+z*13,cx+54,cy-52+z*13),fill=(120,112,110,int(46*(1-dam))),width=11)
            im.alpha_composite(lop)
        L2=Image.new("RGBA",im.size,(0,0,0,0));e=ImageDraw.Draw(L2);d0=d;d=e;vong(ng,(84,84,92,int(80+165*dam)),q,6);d=d0;im.alpha_composite(L2)
    if do:vong(do[0],(206,30,26,255),do[1],10)
    return np_rgba(im)
LUOI={1:[(384,277),(867,272),(867,754),(381,754)],4:[(78,309),(733,221),(926,711),(157,820)],5:[(650,279),(939,204),(923,644),(638,635)],8:[(755,228),(997,163),(989,521),(744,534)]}
TRAI=[(597,317),(591,394),(580,462),(566,529),(550,594),(533,656),(514,713)];PHAI=[(889,257),(882,343),(871,418),(856,492),(839,561),(814,626),(784,699)]
def giay(n):
    im=TR_.I[n];h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=((h[:,:,1]<(105 if n!=4 else 118))&(h[:,:,2]>(150 if n!=5 else 140))).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));return cv2.GaussianBlur(m.astype('float32'),(0,0),1)
GI={n:giay(n) for n in(1,2,4,5,8)}
def ghep(n,m,**k_):
    key=(n,m,str(k_))
    if key in _s:return _s[key]
    o=to(m,**k_);h=o.shape[0];lop=np.zeros((1536,1024,4),np.float32)
    def dat(M,tren,duoi):
        z=o.copy();z[:tren]=0;z[duoi:]=0;q=cv2.warpPerspective(z.astype('float32')*np.concatenate([z[:,:,3:4]/255.]*3+[np.ones_like(z[:,:,:1],float)],2).astype('float32'),M,(1024*2,1536*2),flags=cv2.INTER_AREA);q=cv2.resize(q,(1024,1536),interpolation=cv2.INTER_AREA);np.add(lop,q,out=lop)
    if n==2:
        for j in range(6):
            s0,s1=(VT+j)*C,(VT+j+1)*C;M=cv2.getPerspectiveTransform(np.float32([[0,s0],[7*C,s0],[7*C,s1],[0,s1]]),np.float32([TRAI[j],PHAI[j],PHAI[j+1],TRAI[j+1]])*2);dat(M,0 if j==0 else int(s0),int(s1))
    else:dat(cv2.getPerspectiveTransform(np.float32([[0,VT*C],[7*C,VT*C],[7*C,h],[0,h]]),np.float32(LUOI[n])*2),0,h)
    a=np.clip(lop[:,:,3:4]/255,0,1)*GI[n][:,:,None];rgb=lop[:,:,:3]/np.maximum(np.clip(lop[:,:,3:4]/255,0,1),1e-3);g=TR_.I[n].astype('float32');muc=rgb*(.45+.55*g/235)
    r=np.clip(g*(1-a*.93)+muc*a*.93,0,255).astype(np.uint8)
    if len(_s)>90:
        for z in [z for z in _s if isinstance(z,tuple) and z[0] in GI][:40]:_s.pop(z)
    _s[key]=r;return r
def do_(m):return (DOM[m],1.) if m in DOM else None
def chi_(m):return (CHI[m],0,1.) if m in CHI else None
# lật 12 tháng ở cảnh mở, dừng lâu hơn ở tháng có vòng đỏ
_w=[1.9 if m in DOM else .8 for m in range(1,13)];_mt=np.concatenate([[0],np.cumsum(_w)/sum(_w)])*(B[0]+.1-.25)+.25
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
def thang(t):return int(np.clip(np.searchsorted(_mt,t,side='right'),1,12))
def lat(f,t,t0,d=.12):return f
_th27=lambda t:int(np.clip(1+(t-fr(7,.42))/((B[7]+.1-fr(7,.42))/12),1,12))
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":m=thang(t);u=min(1,(t-_mt[m-1])/.22) if t>.3 else .01;return TR_.tam(ghep(1,m,do=(DOM[m],round(max(.05,u),1)) if m in DOM else None),L(90,250),L(0,60),L(934,730))
    if c=="doan":return TR_.tam(ghep(2,10,do=do_(10)),L(0,60),L(0,0),L(1024,900))
    if c=="nhan":return TR_.ve(3,L(0,90),L(0,60),L(1024,780))[0]
    if c=="chi":
        m=[3,6,8][min(2,int((t-a)/(b-a)*3))];return TR_.tam(ghep(4,m,chi=chi_(m)),L(0,60),L(60,190),L(1024,820))
    if c=="hua":u=round(ease((t-fr(4,.12))/1.0),1);return TR_.tam(ghep(5,8,chi=(12,1.,max(.03,u)) if u>0 else None),L(0,330),L(0,60),L(1024,690))
    if c=="cong":
        if t<fr(5,.52):u=ease((t-a)/(fr(5,.52)-a));return TR_.ve(6,0,30*u,1024-130*u)[0]
        u=ease((t-fr(5,.52))/(b-fr(5,.52)));im=TR_.I[7].copy();g=cv2.addWeighted(im,1,im,0,0);al=.75*(1-ease((t-fr(5,.6))/1.4))+.12;cv2.ellipse(g,(592,836),(36,17),-8,0,360,(84,78,78),4,cv2.LINE_AA);im=cv2.addWeighted(g,al,im,1-al,0);return TR_.tam(im,60+90*u,70+40*u,960-150*u)
    if c=="trach":return TR_.ve(7,L(200,300),L(100,80),L(760,640))[0]
    if c=="moi":
        if t<fr(7,.42):u=round(ease((t-fr(7,.12))/.8),1);im=ghep(8,1,nam=2027,do=(ngay27(1),max(.03,u)) if u>0 else None)
        else:m=_th27(t);im=ghep(8,m,nam=2027,do=(ngay27(m),1.))
        z=ease((t-a)/2.2);return TR_.tam(im,560*z,0,1024-560*z)
    q=ease((t-a)/7);return TR_.tam(ghep(8,12,nam=2027,do=(ngay27(12),1.)),0,L(40,0),L(900,1024))
def ngay27(m):w=calendar.monthrange(2027,m)[0];return 7+5-w+1
def bong(s,sz=56,trai=True):
    key=("bong",s)
    if key not in _s:
        f=F("BVP-Medium",sz);w=int(f.getlength(s)+88);im=Image.new("RGBA",(w+20,sz*2+44),(0,0,0,0));d=ImageDraw.Draw(im);h=sz*2;col=(255,255,255,252) if trai else (214,236,214,255);d.rounded_rectangle((12,12,w+12,h+12),44,fill=(90,60,30,60));d.rounded_rectangle((6,4,w+6,h+4),44,fill=col);x=60 if trai else w-90;d.polygon([(x,h),(x+44,h),(x+(4 if trai else 40),h+36)],fill=col);d.text((w/2+6,h/2+4),s,font=f,fill=DEN,anchor="mm");_s[key]=np_rgba(im)
    return _s[key]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":n=sum(m<=thang(t) for m in DOM);giua(f,vien(f"Khoanh đỏ cả năm: {n} ngày",62,DOB,icon="do"),y)
    if c=="doan" and t>fr(1,.62):pop(f,vien("Ngày giỗ?",64,DEN,icon="do"),y,t,fr(1,.66))
    if c=="nhan" and t>fr(2,.5):pop(f,vien("4 ngày anh về nhà",66,DOB,icon="do"),y,t,fr(2,.5))
    if c=="chi":pop(f,vien("Khoanh bút chì, rồi tẩy đi",56,(92,90,94,255),icon="chi"),y,t,fr(3,.35))
    if c=="hua":
        if t<fr(4,.72):pop(f,bong("Bố ơi, tuần này con về!",56),y,t,fr(4,.34))
        else:pop(f,bong("Con bận quá, bố ạ.",56),y,t,fr(4,.72))
    if c=="cong":
        if t<fr(5,.52):m=int(np.interp(t,[a,fr(5,.5)],[8*60+10,17*60+45]));giua(f,vien(f"{m//60:02d}:{m%60:02d}",84,NAU),y)
        else:giua(f,vien("18:40",84,NAU),y)
    if c=="trach":pop(f,bong("Bận thì thôi con.",60,False),y,t,fr(6,.5))
    if c=="moi" and t>fr(7,.42):n=_th27(t);giua(f,vien(f"Năm 2027: {n} ngày về nhà",62,DOB,icon="do"),y)
    if c=="ket":ket(f,t,A[8]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,_mt[1]+.3,B[0],A[1]+.5,B[1],B[2],A[3]+.8,B[3],fr(4,.5),B[4],A[5]+1.5,fr(5,.62),B[5],B[6],fr(7,.38),fr(7,.7),B[7],A[8]+1,A[8]+4.5]);print(D,T);sys.exit()
    n=Nhac(D,67);n.nen([(41,48,53,57),(43,50,55,58),(45,52,57,60),(41,46,50,58)],[69,72,74,77,81],beat=(0,2.0,4.1),step=6.8,br=.9)
    for z in _mt[1:-1]:n.giay(z,.05,.18)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for m in DOM:n.but(_mt[m-1],.22,.04)
    n.but(fr(4,.12),1.0,.035);n.but(fr(5,.6),1.3,.03);n.but(fr(7,.12),.8,.04);n.ting(fr(2,.5),84,.05);n.ting(fr(4,.34),88,.045);n.ting(fr(4,.72),79,.045)
    for z in np.linspace(fr(7,.42),B[7],12):n.giay(z,.03,.14)
    n.ting(A[8],76,.05);n.tron(v,"am_bg14.wav");xuat(k,frame,D,"am_bg14.wav");print(D)
