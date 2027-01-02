from khung31 import *
k="bg21";v,seg,D=giong(k,g1=.55,g2=.55,extra={3:.7,5:.8,7:.7,9:.9,11:.9,12:.95,14:.95},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('c',10)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
M=May(TR_.I[1],(545,500));UH=int(760*M.h/M.w);XL=(30,120,78,255);LAM=(36,90,170,255);CAM=(206,92,20,255)
HOA=TR_.I[9][505:785,757:1024][:,:,::-1];CUC=TR_.I[10][480:780,704:1024][:,:,::-1]
TEN={"b":("Bố",(150,98,40)),"c":("Chị cả",(178,60,110)),"h":("Anh hai",(40,110,170)),"a":("Anh ba",(70,120,70)),"u":("Cô út",(130,80,170))}
def av(d,x,y,r,z):d.ellipse((x-r,y-r,x+r,y+r),fill=TEN[z][1]);d.text((x,y),TEN[z][0].split()[-1][0].upper(),font=F("BVP-Bold",int(r*1.1)),fill="white",anchor="mm")
def nen(gio):
    im=Image.new("RGB",(760,UH),(232,238,246));d=ImageDraw.Draw(im);d.rectangle((0,0,760,196),fill=(38,104,200));d.text((380,112),"Gia đình mình",font=F("BVP-Bold",58),fill="white",anchor="mm");d.text((380,168),"5 thành viên",font=F("BVP-Medium",34),fill=(210,226,250),anchor="mm");d.text((380,234),gio,font=F("BVP-Medium",34),fill=(110,118,130),anchor="mm");return im,d
def xong(im):return np.asarray(im)[:,:,::-1].copy()
def tin(im,y,z,anh,s,u,phai=False,w=470,ha=410):
    """ảnh + chữ trong bong bóng"""
    if u<=0:return
    q=.6+.4*back(u);h=ha+96 if anh is not None else 96;f=F("BVP-Medium",37);tw=int(f.getlength(s))+56;ww=max(w,tw) if anh is not None else tw
    o=Image.new("RGBA",(ww,h+44),(0,0,0,0));d=ImageDraw.Draw(o)
    if not phai:d.text((8,16),TEN[z][0],font=F("BVP-SemiBold",32),fill=TEN[z][1],anchor="lm")
    d.rounded_rectangle((0,40,ww-1,h+42),28,fill=(206,228,255,255) if phai else (255,255,255,255))
    if anh is not None:
        a=Image.fromarray(anh).resize((ww-28,ha-14),Image.LANCZOS);m=Image.new("L",a.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,a.width-1,a.height-1),20,fill=255);o.paste(a,(14,54),m)
    d.text((28,h-8),s,font=f,fill=(34,38,46),anchor="lm");o=o.resize((int(o.width*q),int(o.height*q)),Image.LANCZOS)
    im.paste(o,((730-o.width) if phai else 104,y),o)
    if not phai:av(ImageDraw.Draw(im),54,y+74,38,z)
def ui_hoa(t,gio="06:00",xem=0):
    im,d=nen(gio);tin(im,262,"b",HOA,"Chúc các con ngày mới vui vẻ",t)
    if xem>0:
        d.text((240,856),"Đã xem",font=F("BVP-SemiBold",40),fill=(90,98,112),anchor="lm")
        for i,z in enumerate("chau"):
            if xem>i*.22:av(d,430+i*80,856,int(34*back(min(1,(xem-i*.22)/.2))),z)
    return xong(im)
def ui_xem(p):
    im,d=nen("06:12");d.rounded_rectangle((36,280,724,1000),36,fill="white");d.text((72,346),"Đã xem",font=F("BVP-Bold",56),fill=(34,38,46),anchor="lm")
    for i,z in enumerate("chau"):
        y=460+i*138;q=(p-i*.2)/.16
        if q>0:
            av(d,112,y,46,z);d.text((186,y-22),TEN[z][0],font=F("BVP-Bold",46),fill=(34,38,46),anchor="lm");d.text((186,y+30),"đã dậy, vẫn khoẻ",font=F("BVP-Medium",38),fill=(30,130,80),anchor="lm")
            r=34*back(min(1,q));d.ellipse((650-r,y-r,650+r,y+r),fill=(44,176,98))
            if q>.6:d.line([(634,y+1),(646,y+14),(668,y-13)],fill="white",width=8,joint="curve")
    return xong(im)
def ui_ron(p):
    im,d=nen("06:00");tin(im,250,"a",CUC,"Con dậy rồi, bố ơi!",1,True,ha=300)
    for i,(z,s) in enumerate((("c","Con dậy rồi, bố ạ!"),("h","Con cũng dậy rồi!"),("u","Hoa đẹp quá bố ơi!"))):tin(im,690+i*150,z,None,s,(p-i*.27)/.12)
    return xong(im)
m8,_r8=mat(TR_.I[8],(455,620))
def dan8():
    u=ui_hoa(1,"06:00",1)[:int(760*1.72)];h,w=u.shape[:2];P=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[440,540],[549,553],[474,748],[362,724]]))
    q=cv2.warpPerspective(u,P,(1024,1536),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);return (TR_.I[8]*(1-m8)+q*m8).astype(np.uint8)
TR_.I[8]=dan8()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
i2=fr(4,.38);b2=fr(5,.50);s2=fr(7,.42);h2=fr(8,.48);d2=fr(9,.55);l2=fr(11,.60)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def ui(im,P,Q,u):u=ease(u);return TR_.tam(im,*[a+(b-a)*u for a,b in zip(P,Q)])
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a)
    if c=="mo":
        r=6*math.sin(t*75)*(t<.9);return ui(M.dan(ui_hoa((t-.55)/.35)),(110+r,10,860),(220,40,650),q)
    if c=="ngay":return di(3,(0,0,930),(180,10,740),q)
    if c=="xem":return ui(M.dan(ui_hoa(1,"06:12",(t-fr(2,.12))/.9)),(230,60,620),(262,110,566),q)
    if c=="gat":return di(2,(0,0,930),(210,10,740),q)
    if c=="im":return di(4,(0,0,840),(70,20,700),q)
    if c=="ba":return di(5,(0,0,900),(230,0,640),q)
    if c=="ve":
        r=4*math.sin(t*31);return di(6,(20,0+r,940),(160,0+r,720),q)
    if c=="san":
        if t<s2:return di(7,(0,70,640),(0,60,600),(t-a)/(s2-a))
        return noi(di(7,(60,40,800),(60,0,900),(t-s2)/(b-s2)),di(7,(0,70,640),(0,60,600),1),t,s2)
    if c=="hoi":
        if t<h2:return di(8,(440,20,584),(470,30,540),(t-a)/(h2-a))
        return noi(di(8,(40,40,640),(70,50,580),(t-h2)/(b-h2)),di(8,(440,20,584),(470,30,540),1),t,h2)
    if c=="da":
        if t<d2:return di(8,(0,20,940),(40,60,820),(t-a)/(d2-a))
        return noi(di(8,(150,330,560),(250,440,380),(t-d2)/(b-d2)),di(8,(0,20,940),(40,60,820),1),t,d2)
    if c=="biet":return ui(M.dan(ui_xem((t-a-.3)/3.0)),(200,40,690),(245,80,600),q)
    if c=="lang":
        if t<l2:return di(8,(460,20,564),(520,30,490),(t-a)/(l2-a))
        return noi(di(9,(0,0,930),(300,170,724),(t-l2)/(b-l2)),di(8,(460,20,564),(520,30,490),1),t,l2)
    if c=="gui":return di(10,(0,80,1024),(120,110,860),q)
    if c=="ron":return ui(M.dan(ui_ron((t-a-.5)/3.6)),(200,70,690),(240,90,610),q)
    return di(9,(150,60,860),(0,0,930),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":giua(f,vien("06:00",100,DOB),y,1,1+.05*abs(math.sin(t*24))*(t<.9))
    if c=="ngay":pop(f,bong("Chúc các con ngày mới vui vẻ",56),y,t,fr(1,.52))
    if c=="xem":
        if t<fr(2,.66):pop(f,vien("4 người đã xem",70,LAM),y,t,fr(2,.2))
        else:pop(f,vien("0 người trả lời",76,DOB),y,t,fr(2,.66))
    if c=="gat":pop(f,bong("Bố gửi ít thôi, để con ngủ.",58,False),y,t,fr(3,.62))
    if c=="im":
        if t<i2:pop(f,vien("Ngày 1: im lặng",72,NAU),y,t,a+.35)
        else:pop(f,vien("Ngày 2: im lặng",72,NAU),y,t,i2)
    if c=="ba":
        if t<b2:pop(f,vien("Ngày 3: vẫn im lặng",68,DOB),y,t,a+.35)
        else:pop(f,vien("Bố không nghe máy",70,DOB),y,t,fr(5,.8))
    if c=="ve":pop(f,vien("40 km về quê",76,NAU),y,t,fr(6,.5))
    if c=="san" and t>s2:pop(f,bong("Sao hôm nay lại về?",62),y,t,fr(7,.68))
    if c=="hoi" and t>h2:pop(f,bong("Sợ làm phiền các con.",62),y,t,fr(8,.72))
    if c=="da" and t>d2:pop(f,vien("Đã xem",92,LAM),y,t,fr(9,.72))
    if c=="biet":pop(f,vien("Thế là bố yên tâm",70,XL),y,t,fr(10,.74))
    if c=="lang" and t>l2:pop(f,vien("Sáng nào bố cũng ra vườn",62,CAM),y,t,l2+.5)
    if c=="gui":
        if t<fr(12,.6):giua(f,vien("06:00",92,XL),y)
        else:pop(f,bong("Con dậy rồi, bố ơi!",66,False),y,t,fr(12,.6))
    if c=="ron":pop(f,vien("Ai cũng trả lời",74,XL),y,t,fr(13,.55))
    if c=="ket":ket(f,t,A[14]+.4)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,2,B[0],B[1],fr(2,.5),B[2],B[3],i2-.1,B[4],b2-.1,B[5],B[6],s2-.1,B[7],h2-.1,B[8],d2-.1,B[9],A[10]+1,B[10],l2-.1,B[11],A[12]+.5,B[12],A[13]+.9,B[13],A[14]+1.5,D-1]);print(D,T);sys.exit()
    n=Nhac(D,71);n.nen([(43,50,55,59),(45,52,57,60),(40,47,52,55),(47,54,59,62)],[67,71,74,76,79],beat=(0,1.6,3.3),step=6.0,br=.9)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    n.moi(0.02,1.3,90,260,.03);n.ting(.6,88,.06);n.ting(.72,93,.05)
    for z in(fr(1,.52),fr(2,.2),fr(3,.62),fr(6,.5),fr(7,.68),fr(8,.72),fr(9,.72),l2+.5,fr(12,.6)):n.ting(z,84,.04)
    for i in range(4):n.ting(T["biet"][0]+.3+i*.6,80+i*2,.04)
    for i in range(3):n.ting(T["ron"][0]+.5+i*.97,86+i*2,.045)
    n.moi(T["ba"][0]+.3,B[5],420,480,.008);n.moi(T["ve"][0],B[6],90,420,.02);n.moi(T["san"][0],B[9],2500,6500,.004);n.ting(A[14],76,.05);n.tron(v,"am_bg21.wav");xuat(k,frame,D,"am_bg21.wav");print(D)
