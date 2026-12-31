from khung31 import *
k="bg17";v,seg,D=giong(k,g1=.6,g2=.6,extra={3:.7,5:.85,7:.8,8:.85,9:.8,10:.95,12:.8,13:1.0},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('m',10)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
MUC=(44,58,120,255);CHI=(96,84,78,255)
L27=["Tiết kiệm 50 triệu","Giảm 5 cân","Học xong tiếng Anh","Đọc 12 cuốn sách","Dậy lúc 5 giờ","Chạy bộ mỗi ngày","Học lái ô tô","Tăng lương","Đi du lịch","Ngủ trước 11 giờ"]
L26=["Tiết kiệm 30 triệu","Giảm 3 cân","Học tiếng Anh","Mua máy giặt mới","Dậy lúc 5 giờ","Chạy bộ mỗi ngày","Học lái ô tô","Đọc 10 cuốn sách","Sửa lại bếp","Ngủ sớm"]
CON=["Mẹ ngồi xếp hình","với con một lần"]
def nguech(im,x0,y0,sz,p,nguoc,seed):
    """chữ trẻ con: to nhỏ, nhấp nhô, vài chữ viết ngược"""
    r=np.random.default_rng(seed);tot=sum(len(z) for z in CON);q=0
    for j,z in enumerate(CON):
        x=x0+j*30
        for ch in z:
            s=int(sz*r.uniform(.88,1.16));dy=r.uniform(-9,9);ro=r.uniform(-9,9);f=F("PH",s);w=f.getlength(ch);q+=1
            if ch!=" " and q<=p*tot:
                g=Image.new("RGBA",(int(w)+60,s*2),(0,0,0,0));ImageDraw.Draw(g).text((30,s*.3),ch,font=f,fill=CHI,stroke_width=2,stroke_fill=CHI)
                if nguoc and ch in "ếh" and r.random()<.7:g=g.transpose(Image.FLIP_LEFT_RIGHT)
                g=g.rotate(ro,resample=Image.BICUBIC);im.alpha_composite(g,(max(0,int(x-30)),int(y0+j*sz*1.25+dy)))
            x+=w+4
_pg={}
def trang(nam,ds,p,c=0,tich=(),nguoc=False,xong=False):
    key=(nam,round(p,2),round(c,2),nguoc,xong)
    if key in _pg:return _pg[key]
    im=Image.new("RGBA",(900,1400),(0,0,0,0));d=ImageDraw.Draw(im);d.text((450,70),nam,font=F("PH",92),fill=MUC,anchor="mm")
    for i,s in enumerate(ds):
        u=p-i
        if u<=0:break
        t=Image.new("RGBA",(900,110),(0,0,0,0));e=ImageDraw.Draw(t);e.text((60,50),f"{i+1}.  {s}",font=F("PH",72),fill=MUC,anchor="lm")
        if i in tich:l=F("PH",72).getlength(f"{i+1}.  {s}");e.line((50,58,70+l,48),fill=DOB,width=7)
        if u<1:t=t.crop((0,0,int(60+800*u),110))
        im.alpha_composite(t,(0,130+i*98))
    if c>0:nguech(im,250 if nguoc else 60,1140,84,c,nguoc,5 if nguoc else 8)
    if xong:d.line((50,1212,640,1196),fill=DOB,width=9);d.line((80,1318,560,1300),fill=DOB,width=9)
    if len(_pg)>40:_pg.clear()
    _pg[key]=np_rgba(im);return _pg[key]
Q2=[(512,272),(872,266),(894,832),(506,838)];Q7=[(222,150),(800,150),(888,930),(186,944)]
def so(n,x,y,w,pg):
    f,P,_=TR_.ve(n,x,y,w);dan(f,pg,[P(*q) for q in (Q2 if n==2 else Q7)]);return f
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
z0=fr(0,.56);z2=fr(2,.42);z4=fr(4,.4);z7=fr(7,.6);z9=fr(9,.55);z12=fr(12,.58);zk=fr(13,.0)
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def di(n,P,Q,u):u=ease(u);return TR_.ve(n,*[a+(b-a)*u for a,b in zip(P,Q)])[0]
def hai(t,a,b,z,f1,f2):
    g=lambda t:f1((t-a)/(z-a));return g(t) if t<z else noi(f2((t-z)/(b-z)),g(z),t,z)
def shot(c,t):
    a,b=T[c];q=(t-a)/(b-a);e=ease(q)
    if c=="mo":return hai(t,a,b,z0,lambda u:di(1,(0,0,1024),(100,60,860),u),lambda u:di(3,(120,60,900),(260,130,680),u))
    if c=="viet":
        p=np.interp(t,[a,fr(1,.22),fr(1,.5),fr(1,.72),fr(1,.98),b],[0,0,1,2,3,10]);return so(2,470-20*e,240+8*e,470+90*e,trang("Năm 2027",L27,p))
    if c=="pha":return hai(t,a,b,z2,lambda u:di(3,(0,0,1024),(0,0,640),u),lambda u:di(4,(0,0,1024),(150,40,800),u))
    if c=="dong":u=ease(q*1.4);return so(2,440+20*u,250+190*u,560-60*u,trang("Năm 2027",L27,10,min(1,(t-a)/(b-a)*1.25)))
    if c=="cuoi":return hai(t,a,b,z4,lambda u:di(4,(260,0,560),(290,20,480),u),lambda u:di(5,(0,0,1024),(160,0,820),u))
    if c=="lat":return di(6,(0,0,1024),(110,80,860),q)
    if c=="ngoai":return so(7,40+40*e,60+50*e,960-130*e,trang("Năm 2026",L26,10,1 if t>fr(6,.55) else 0,(1,3) if t>fr(6,.25) else (),True))
    if c=="nguoc":return hai(t,a,b,z7,lambda u:so(7,80+130*ease(u),110+190*ease(u),860-140*ease(u),trang("Năm 2026",L26,10,1,(1,3),True)),lambda u:di(6,(300,60,560),(330,90,470),u))
    if c=="kia":return di(8,(20,20,1000),(150,170,740),q)
    if c=="lang":return hai(t,a,b,z9,lambda u:di(5,(300,0,660),(380,0,520),u),lambda u:di(1,(140,80,780),(90,20,900),u))
    if c=="ngoi":return di(9,(0,0,1024),(0,30,960),q)
    if c=="hoi":return di(9,(480,150,544),(560,180,464),q)
    if c=="xong":return hai(t,a,b,z12,lambda u:di(10,(0,0,1024),(170,170,760),u),lambda u:so(2,445+10*ease(u),330+40*ease(u),540-20*ease(u),trang("Năm 2027",L27,10,1,xong=u>.35)))
    return di(10,(120,20,860),(0,0,1024),q)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385;XL=(30,120,78,255)
    if c=="mo":
        if t<z0:giua(f,vien("10 điều phải làm",76,NAU),y)
        else:pop(f,vien("Điều thứ 11?",84,DOB),y,t,fr(0,.7))
    if c=="pha" and t>z2:pop(f,vien("Ai viết thêm thế này?",66,NAU),y,t,fr(2,.62))
    if c=="cuoi" and t>z4:pop(f,bong("Ngày nào mẹ chẳng ở nhà!",58),y,t,fr(4,.62))
    if c=="lat":pop(f,vien("Trang sổ năm ngoái",70,NAU),y,t,fr(5,.4))
    if c=="ngoai":pop(f,vien("10 điều, gạch được 2",68,DOB),y,t,fr(6,.27))
    if c=="nguoc":
        if t<z7:pop(f,vien("Vẫn là câu ấy",76,DOB),y,t,fr(7,.05))
        else:pop(f,vien("Chưa từng nhìn thấy",70,NAU),y,t,fr(7,.72))
    if c=="kia":pop(f,vien("Con chưa biết chữ, chỉ vẽ",62,NAU),y,t,fr(8,.42))
    if c=="lang" and t<z9:pop(f,vien("3 năm, đúng 1 điều",72,DOB),y,t,fr(9,.12))
    if c=="ngoi":pop(f,bong("Mẹ xếp hình với con nhé!",60),y,t,fr(10,.5))
    if c=="hoi":pop(f,bong("Hôm nay mẹ không bận ạ?",58,False),y,t,fr(11,.4))
    if c=="xong":pop(f,vien("Đúng 20 phút",80,XL) if t<z12 else vien("Điều đầu tiên đã xong",68,XL),y,t,fr(12,.3) if t<z12 else z12+.8)
    if c=="ket":ket(f,t,A[13]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,B[0],A[1]+2.5,fr(1,.95),T["viet"][1]-.1,z2-.1,B[2],A[3]+1.2,B[3],z4-.1,B[4],B[5],A[6]+.6,B[6],z7-.1,B[7],A[8]+.5,B[8],z9-.1,B[9],B[10],B[11],z12-.1,B[12],A[13]+1,D-1]);print(D,T);sys.exit()
    n=Nhac(D,97);n.nen([(43,50,55,59),(48,55,60,64),(45,52,57,60),(41,48,53,57)],[67,72,74,76,79,84],beat=(0,1.6,3.2),step=6.4,br=.86)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    n.but(z0+.3,B[0]-z0,.02);n.but(fr(1,.22),T["viet"][1]-fr(1,.22),.022);n.but(T["dong"][0]+.1,(T["dong"][1]-T["dong"][0])*.8,.03)
    for x in(T["lat"][0]+1,T["ngoai"][0],T["kia"][0]):n.giay(x,.09,.5)
    for i,p in((0,.7),(2,.62),(4,.62),(6,.27),(7,.05),(8,.42),(9,.12),(10,.5),(11,.4),(12,.3)):n.ting(fr(i,p),84,.045)
    n.but(z12+.7,.6,.05);n.ting(z12+1.2,88,.06);n.ting(z12+1.35,91,.05);n.ting(A[13],79,.05);n.tron(v,"am_bg17.wav");xuat(k,frame,D,"am_bg17.wav");print(D)
