from khung31 import *
k="bg19";v,seg,D=giong(k,g1=.6,g2=.6,extra={3:.75,4:.85,7:.9,8:.85,11:.9,12:.85,13:1.0},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('s',12)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
# máy sưởi ở ảnh 8 đang cuộn dây: tắt ánh lửa
im=TR_.I[8];m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(832,588),(944,600),(926,828),(810,806)])],255);m=(cv2.GaussianBlur(m,(0,0),3)/255.)[:,:,None]
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[:,:,None].astype('float32');lo=cv2.GaussianBlur(g[:,:,0],(0,0),14)[:,:,None];g=np.clip((g-lo)*.9+70,0,255);TR_.I[8]=(im*(1-m)+g*np.array([1.06,.98,.92])*m).astype(np.uint8)
M=May(TR_.I[3],(550,450));R_=np.random.default_rng(3)
GIO=np.array([2,2,2,2,9.6,4.2,3.4,2.4,1.6,1.5,1.7,3.2,2.9,1.7,1.5,1.6,2.2,3.8,5.6,6.0,5.4,4.4,3.2,2.4])
NG=[GIO*np.where(np.arange(24)==4,1,R_.uniform(.75,1.2,24)) for _ in range(4)];TH=["Thứ Hai","Thứ Ba","Thứ Tư","Thứ Năm"]
def bieu(ng,p,do,t):
    w,h=760,int(760*M.h/M.w);im=Image.new("RGB",(w,h),(247,248,250));d=ImageDraw.Draw(im)
    d.text((380,170),"Điện dùng theo giờ",font=F("BVP-Bold",64),fill=(34,44,60),anchor="mm");d.rounded_rectangle((210,235,550,330),47,fill=(226,236,250));d.text((380,282),TH[ng],font=F("BVP-Bold",54),fill=(36,90,170),anchor="mm")
    y0=h-330;hh=y0-560
    for i in range(5):d.line((50,y0-hh*i/4,710,y0-hh*i/4),fill=(222,226,232),width=3)
    for i,z in enumerate(NG[ng]):
        q=back(min(1,max(0,p*1.7-i*.028)));x=54+i*27.4;c=(222,48,40) if i==4 and do else (112,164,226);d.rounded_rectangle((x,y0-hh*z/10*max(.01,q),x+20,y0),6,fill=c)
    d.line((50,y0,710,y0),fill=(150,158,170),width=4)
    for i in(0,8,12,18,23):d.text((64+i*27.4,y0+42),f"{i}h",font=F("BVP-Medium",38),fill=(110,118,130),anchor="mm")
    if do:
        x=54+4*27.4+10;d.rounded_rectangle((x-90,430,x+100,530),24,fill=(222,48,40));d.polygon([(x-18,526),(x+18,526),(x,552)],fill=(222,48,40));d.text((x+5,480),"4 giờ",font=F("BVP-Bold",58),fill="white",anchor="mm")
    return np.asarray(im)[:,:,::-1].copy()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
tk=fr(1,.42)   # lúc bấm công tắc
z1=fr(2,.50);z7=fr(7,.42);z12=fr(12,.45);z13=A[13]-.35
def noi(f,g,t,z,d=.3):
    u=ease((t-z)/d);return f if u>=1 else cv2.addWeighted(f,u,g,1-u,0)
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":return TR_.ve(1,L(0,150),L(0,40),L(1024,800))[0]
    if c=="tat":
        if t<tk:u=ease((t-a)/(tk-a));f=TR_.ve(2,300+34*u,0,724-34*u)[0]
        else:u=ease((t-tk)/(b-tk));f=TR_.ve(2,0,10*u,1024-130*u)[0]
        if t>=tk-.25:
            u=ease((t-tk+.25)/.12)*.42;f[:HC]=(f[:HC]*(1-MASK*u)).astype(np.uint8)+(TR_.G[:HC]*0*MASK).astype(np.uint8)
        return f
    if c=="app":
        n=min(3,int((t-z1)/.62)+1) if t>=z1 else 0;p=(t-a-.3)/1.6 if n==0 else .55+(t-z1-(n-1)*.62)/.6 if n<3 else .55+(t-z1-1.24)/.6
        return TR_.tam(M.dan(bieu(n,min(1,p),t>fr(2,.36),t)),L(130,215),L(20,55),L(840,690))
    if c=="rinh":return TR_.ve(4,L(0,120),L(0,30),L(1024,880))[0]
    if c=="bep":return TR_.ve(5,L(160,0),L(60,0),L(800,1024))[0]
    if c=="gat":return TR_.ve(6,L(0,20),L(0,10),L(1024,860))[0]
    if c=="dap":return TR_.ve(6,L(350,380),L(70,100),L(620,540))[0]
    if c=="nho":
        f7=lambda t:TR_.ve(7,60*ease((t-a)/(z7-a)),60*ease((t-a)/(z7-a)),1024-160*ease((t-a)/(z7-a)))[0]
        if t<z7:return f7(t)
        u=ease((t-z7)/(b-z7));return noi(nho(TR_.ve(5,150+90*u,60,760-110*u)[0],TR_.G),f7(z7),t,z7)
    if c=="giuong":return TR_.ve(8,L(60,190),L(0,340),L(860,560))[0]
    if c=="suoi":return TR_.ve(8,L(420,560),L(440,480),L(600,464))[0]
    if c=="noi":return TR_.ve(9,L(0,110),L(0,20),L(1024,840))[0]
    if c=="lang":return TR_.ve(8,L(120,170),L(0,0),L(600,480))[0]
    if c=="bat":
        f10=lambda t:TR_.ve(10,470-430*ease((t-a)/(z12-a)),560-560*ease((t-a)/(z12-a)),554+470*ease((t-a)/(z12-a)))[0]
        if t<z12:return f10(t)
        u=ease((t-z12)/(b-z12));return noi(TR_.ve(10,60*u,20*u,1024-130*u)[0],f10(z12),t,z12)
    m1=fr(13,.62);f11=lambda t:TR_.ve(11,40*ease((t-a)/(m1-a)),40*ease((t-a)/(m1-a)),1024-110*ease((t-a)/(m1-a)))[0]
    if t<m1:return f11(t)
    u=ease((t-m1)/(D-m1));return noi(TR_.ve(12,0,40-40*u,960+64*u)[0],f11(m1),t,m1)
def tien(t):
    n=int((900000+900000*ease((t-.15)/1.5))/1000)*1000;return f"{n:,}".replace(",",".")+" đ"
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":
        if t<fr(0,.62):giua(f,vien(tien(t),104,DOB),y)
        else:pop(f,vien("Ai là thủ phạm?",80,NAU),y,t,fr(0,.62))
    if c=="tat":pop(f,bong("Tiền chứ có phải lá đâu!",60),y,t,fr(1,.62))
    if c=="app" and t>z1+.3:pop(f,vien("Ngày nào cũng 4 giờ sáng",62,DOB),y,t,z1+.3)
    if c=="rinh":pop(f,vien("Ai đang dùng điện?",68,NAU),y,t,fr(3,.3))
    if c=="bep":giua(f,vien("04:00",92,DOB),y)
    if c=="gat":pop(f,bong("Vừa lạnh, vừa tốn điện!",60),y,t,fr(5,.45))
    if c=="dap":pop(f,bong("5 giờ con đi làm rồi.",60,False),y,t,fr(6,.2))
    if c=="nho" and t>=z7:pop(f,vien("Sáng nào cũng có nước ấm",60,NAU),y,t,z7+.2)
    if c=="giuong":pop(f,vien("Lạnh ngắt",80,(40,92,150,255)),y,t,fr(8,.72))
    if c=="suoi":pop(f,vien("Còn nguyên dây buộc",66,NAU),y,t,fr(9,.62))
    if c=="noi":pop(f,bong("Bố đắp thêm cái chăn là được.",56,False),y,t,fr(10,.55))
    if c=="bat":pop(f,vien("Máy sưởi đã bật",70,(206,92,20,255)),y,t,fr(12,.3))
    if c=="ket":ket(f,t,A[13]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,1.6,B[0]-.2,A[1]+1,tk+.3,B[1]-.2,A[2]+1.4,z1-.1,z1+.9,B[2],B[3],A[4]+1,B[5],B[6],A[7]+1.5,B[7],B[8],B[9],B[10],B[11],A[12]+1,z12+1,A[13]+1.5,D-3.6,D-1]);print(D,T);sys.exit()
    n=Nhac(D,83);n.nen([(40,47,52,55),(45,52,57,60),(38,45,50,54),(43,50,55,59)],[67,71,74,76,79],beat=(0,1.6,3.4),step=6.4,br=.9)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for i in range(9):n.ting(.2+i*.16,76+i,.018)
    n.cop(tk-.25,.13)
    for i in range(3):n.ting(z1+i*.62,81,.04)
    for z in(0,.35,.7):n.ting(fr(3,.72)+z,88,.04)
    n.moi(A[4]-.3,B[6],300,1400,.006)
    for i,p in((5,.45),(6,.2),(8,.72),(9,.62),(10,.55)):n.ting(fr(i,p),84,.045)
    n.cop(fr(12,.3),.11);n.ting(A[13],76,.05);n.tron(v,"am_bg19.wav");xuat(k,frame,D,"am_bg19.wav");print(D)
