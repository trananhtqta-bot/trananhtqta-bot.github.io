from khung31 import *
k="bg23";v,seg,D=giong(k,g1=.55,g2=.55,extra={2:.7,5:.7,7:.8,8:.9,10:.8,12:.9,14:.95},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('b',10)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
M=May(TR_.I[2],(500,450));XL=(34,150,84,255);CAM=(206,92,20,255)
BT=[("05:00","Nấu cháo cho mẹ"),("06:00","Thuốc của mẹ"),("06:20","Gọi con dậy"),("07:00","Khăn quàng cho con"),("11:30","Nhắc anh ăn trưa"),("16:40","Đón con"),("17:45","Cười một cái, rồi hãy vào nhà"),("20:00","Xem bài cùng con"),("22:00","Sạc điện thoại cho anh")]
UH=int(760*M.h/M.w)
def ds(bat,ten=False,sang=None):
    """danh sách báo thức; bat[i] 0..1 công tắc"""
    im=Image.new("RGB",(760,UH),(248,248,250));d=ImageDraw.Draw(im);d.text((60,160),"Báo thức",font=F("BVP-Bold",72),fill=(30,30,34),anchor="lm")
    for i,(g,s) in enumerate(BT):
        y=236+i*144
        if sang==i:d.rounded_rectangle((24,y+4,736,y+138),26,fill=(255,232,176))
        u=bat[i];c=tuple(int(a+(b-a)*u) for a,b in zip((168,168,174),(30,30,34)))
        if ten:
            d.text((56,y+46),g,font=F("BVP-Bold",54),fill=c,anchor="lm");f=F("BVP-SemiBold",40 if i!=6 else 37);assert f.getlength(s)<570,s;d.text((56,y+102),s,font=f,fill=(172,70,20) if u>.5 else (150,150,156),anchor="lm")
        else:d.text((56,y+70),g,font=F("BVP-Bold",76),fill=c,anchor="lm")
        q=tuple(int(a+(b-a)*u) for a,b in zip((206,206,212),(52,190,104)));d.rounded_rectangle((612,y+38,718,y+100),31,fill=q);x=643+44*u;d.ellipse((x-26,y+43,x+26,y+95),fill="white")
        if i<8:d.line((56,y+143,716,y+143),fill=(226,226,230),width=2)
    return np.asarray(im)[:,:,::-1].copy()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
tt=fr(0,.80);z1=fr(1,.50);m1=fr(3,.27);m2=fr(3,.56);d1=fr(6,.31);d2=fr(6,.62);h1=fr(8,.30);w1=fr(11,.55)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def ui(im,P,Q,u):u=ease(u);return TR_.tam(im,*[a+(b-a)*u for a,b in zip(P,Q)])
yr=lambda i:M.y+(236+72+i*144)*M.h/UH
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a)
    if c=="mo":
        rung=5*math.sin(t*70)*(t%.9<.5) if t<tt else 0;return di(1,(6+rung,60,920),(0+rung,330,760),q)
    if c=="chin":return ui(M.dan(ds([1-ease((t-z1-i*.16)/.14) for i in range(9)])),(150,0,700),(190,10,610),q)
    if c=="day":return di(3,(0,0,941),(90,0,720),q)
    if c=="loan":
        if t<m1:return di(4,(0,210,500),(0,230,470),(t-a)/(m1-a))
        if t<m2:return noi(di(4,(262,270,680),(300,290,642),(t-m1)/(m2-m1)),di(4,(0,210,500),(0,230,470),1),t,m1)
        return noi(di(4,(270,0,520),(0,0,942),(t-m2)/(b-m2)),di(4,(262,270,680),(300,290,642),1),t,m2)
    if c=="em":return di(5,(0,0,941),(130,0,760),q)
    if c=="bat":return di(6,(0,0,942),(50,20,860),q)
    if c=="doc":
        i=1 if t<d1 else 3 if t<d2 else 8;y=lambda j:min(470,max(0,yr(j)-240));p=y(1)
        for z,j,o in((d1,3,1),(d2,8,3)):p+= (y(j)-y(o))*ease((t-z+.2)/.5)
        return TR_.tam(M.dan(ds([1]*9,True,i)),283,p,430)
    if c=="khung":u=ease(q);return TR_.tam(M.dan(ds([1]*9,True,6 if t>fr(7,.22) else None)),283+6*u,yr(6)-245+5*u,430-12*u)
    if c=="hoi":
        if t<h1:return di(6,(290,0,650),(310,0,600),(t-a)/(h1-a))
        return noi(di(6,(0,170,640),(40,190,560),(t-h1)/(b-h1)),di(6,(290,0,650),(310,0,600),1),t,h1)
    if c=="xe":return di(7,(0,0,942),(60,90,620),q)
    if c=="lang":return di(8,(0,0,942),(140,0,780),q)
    if c=="minh":
        if t<w1:return di(9,(0,0,760),(0,0,700),(t-a)/(w1-a))
        return noi(di(9,(482,200,460),(440,150,502),(t-w1)/(b-w1)),di(9,(0,0,760),(0,0,700),1),t,w1)
    if c=="cong":return di(10,(470,200,472),(0,0,942),(t-a-.9)/(b-a-1.2))
    if c=="cuoi":return di(10,(0,0,942),(160,50,760),q)
    return di(10,(160,50,760),(0,0,942),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":
        if t<tt:giua(f,vien("05:00",100,DOB),y,1,1+.05*abs(math.sin(t*22))*(t%.9<.5))
        else:pop(f,vien("Tắt!",84,NAU),y,t,tt)
    if c=="chin":
        n=9-sum(t>z1+i*.16+.07 for i in range(9));giua(f,vien(f"{n} báo thức đang bật" if n else "Đã tắt hết",66,XL if n else DOB),y)
    if c=="day":giua(f,vien("08:00",92,DOB),y)
    if c=="loan":
        s,z=(("Bà chưa ăn sáng",a+.35) if t<m1 else ("Con muộn học vẽ",m1) if t<m2 else ("Tất của anh đâu?",m2));pop(f,vien(s,70,NAU),y,t,z)
    if c=="em":pop(f,bong("Sao mọi hôm nhà mình êm thế?",56),y,t,fr(4,.35))
    if c=="bat":pop(f,vien("Chị bật lại từng cái",66,XL),y,t,fr(5,.3))
    if c=="doc":
        i=1 if t<d1 else 3 if t<d2 else 8;pop(f,vien(("Cho mẹ","Cho con","Cho anh")[(1,3,8).index(i)],76,CAM),y,t,{1:a+.35,3:d1,8:d2}[i])
    if c=="khung":pop(f,vien("17:45",92,CAM),y,t,fr(7,.1))
    if c=="hoi" and t>h1:pop(f,bong("Có hôm mệt quá...",62,False),y,t,h1+.2)
    if c=="xe":pop(f,vien("Thở mấy hơi, rồi vào nhà",62,CAM),y,t,fr(9,.5))
    if c=="lang":pop(f,vien("Hoá ra chị cũng mệt",66,NAU),y,t,fr(10,.55))
    if c=="minh" and t>w1:pop(f,vien("Mang bực về mâm cơm",66,DOB),y,t,w1+.15)
    if c=="cong":
        if t<fr(12,.45):giua(f,vien("17:45",92,CAM),y,1,1+.05*abs(math.sin(t*22))*(t%.9<.5))
        else:pop(f,vien("Anh đợi sẵn ở cổng",66,XL),y,t,fr(12,.6))
    if c=="cuoi":pop(f,vien("Chẳng cần chuông nhắc",66,XL),y,t,fr(13,.55))
    if c=="ket":ket(f,t,A[14]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.5,B[0],A[1]+.6,z1+.8,B[1],B[2],m1-.1,m2-.1,B[3],B[4],B[5],d1-.3,d2-.3,B[6],B[7],h1-.1,B[8],A[9]+.5,B[9],B[10],w1-.1,B[11],A[12]+.6,B[12],B[13],A[14]+1.5,D-1]);print(D,T);sys.exit()
    n=Nhac(D,97);n.nen([(45,52,57,61),(43,50,55,59),(40,47,52,57),(47,54,59,62)],[69,72,76,79,81],beat=(0,1.5,3.1),step=5.8,br=.9)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for z0,z9 in((0.05,tt),(T["cong"][0]+.1,fr(12,.45))):
        z=z0
        while z<z9:
            for j in range(3):
                if z+j*.15<z9:n.ting(z+j*.15,88,.035)
            z+=.9
    n.cop(tt,.13)
    for i in range(9):n.cop(z1+i*.16,.05)
    for z in(m1,m2,d1,d2,fr(7,.22),h1+.2,fr(9,.5),fr(12,.6),fr(13,.55)):n.ting(z,84,.04)
    n.moi(T["xe"][0],B[9],300,1200,.006);n.ting(A[14],76,.05);n.tron(v,"am_bg23.wav");xuat(k,frame,D,"am_bg23.wav");print(D)
