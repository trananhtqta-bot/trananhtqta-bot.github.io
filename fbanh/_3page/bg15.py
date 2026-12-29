from khung31 import *
k="bg15";v,seg,D=giong(k,g1=.65,g2=.7,extra={3:.8,4:.9,7:.9,9:.9,10:.9,12:.9},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh31('a',10)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
M=May(TR_.I[2],(537,450));XL=(46,160,90)
def goi(tt,gio,t,rec=True,het=False,muc=1):
    im=Image.new("RGB",(760,1610));y=np.linspace(0,1,1610)[:,None,None];im=Image.fromarray((np.array([[[30,44,66]]])*(1-y)+np.array([[[16,22,36]]])*y+np.zeros((1610,760,3))).astype(np.uint8));d=ImageDraw.Draw(im)
    d.ellipse((270,190,490,410),fill=(66,92,130));d.ellipse((335,232,425,322),fill=(226,234,246));d.pieslice((295,330,465,500),180,360,fill=(226,234,246))
    d.text((380,490),"Tổng đài",font=F("BVP-Bold",92),fill="white",anchor="mm");d.text((380,590),tt,font=F("BVP-Medium",54),fill=(190,204,226),anchor="mm")
    if gio is not None:d.text((380,730),gio,font=F("BVP-Bold",140),fill=(255,120,108) if het else "white",anchor="mm")
    if rec:
        if t%1.1<.75:d.ellipse((160,882,196,918),fill=(240,60,52))
        d.text((218,900),"Đang ghi âm",font=F("BVP-Bold",60),fill=(255,176,168),anchor="lm")
        for i in range(27):
            q=int(t*13)-i;a=abs(math.sin(q*1.7)+.7*math.sin(q*.6+1)+.5*math.sin(q*2.9))/2.2;z=max(5,a*muc*95);d.rounded_rectangle((90+i*22,1070-z,101+i*22,1070+z),5,fill=(240,92,80))
    c=(120,126,138) if het else (220,48,42);d.ellipse((290,1290,470,1470),fill=c);d.arc((325,1355,435,1455),200,340,fill="white",width=26)
    return np.asarray(im)[:,:,::-1].copy()
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
c0=fr(0,.5);cq=lambda t:int(np.interp(t,[c0,B[1]],[3,240]))
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":
        if t<c0:u=ease(t/c0);return TR_.tam(M.dan(goi("Cuộc gọi đang diễn ra",ms(min(3,t)),t,muc=.35)),90*u,20*u,1024-180*u)
        u=ease((t-c0)/(b-c0));return TR_.ve(1,60*u,0,1024-150*u)[0]
    if c=="quat":return TR_.ve(1,L(60,200),L(0,20),L(874,560))[0]
    if c=="dau":return TR_.ve(3,L(0,70),0,L(1024,760))[0]
    if c=="cup":
        if t<fr(3,.42):u=ease((t-a)/(fr(3,.42)-a));return TR_.tam(M.dan(goi("Cuộc gọi kết thúc","04:00",t,False,True)),100+30*u,30+20*u,850-60*u)
        u=ease((t-fr(3,.42))/(b-fr(3,.42)));return TR_.ve(4,20*u,10*u,1024-160*u)[0]
    if c=="ve":return TR_.ve(5,L(0,130),L(20,0),L(1024,800))[0]
    if c=="com":return TR_.ve(6,L(0,0),L(20,60),L(1024,900))[0]
    if c=="ke":return TR_.ve(6,L(0,10),L(70,110),L(700,560))[0]
    if c=="lang":
        z=fr(7,.55)
        if t<z:u=ease((t-a)/(z-a));return TR_.ve(7,130*u,0,1024-240*u)[0]
        u=ease((t-z)/(b-z));return nho(TR_.ve(1,130+50*u,0,760-120*u)[0],TR_.G)
    if c=="gap":return TR_.ve(8,L(0,110),L(10,60),L(1024,860))[0]
    if c=="dem":return TR_.ve(9,L(0,160),0,L(1024,800))[0]
    if c=="goi":
        z=fr(10,.45)
        if t<z:return TR_.tam(M.dan(goi("Đang gọi" + "."*(1+int(t*2)%3),None,t,False)),60,10,900)
        return TR_.tam(M.dan(goi("Cuộc gọi đang diễn ra",ms(t-z+1),t,muc=.4)),60+80*ease((t-z)/3),10+30*ease((t-z)/3),900-160*ease((t-z)/3))
    if c=="im":return TR_.ve(10,L(40,60),0,L(960,740))[0]
    z=A[13]-.35
    if t<z:u=ease((t-a)/(z-a));return TR_.ve(5,220+30*u,0,620-60*u)[0]
    u=ease((t-z)/(D-z));f=TR_.ve(8,0,30*u,1024-90*u)[0]
    if t-z<.3:f=cv2.addWeighted(f,ease((t-z)/.3),TR_.ve(5,250,0,560)[0],1-ease((t-z)/.3),0)
    return f
TEN=chu("Cuộc gọi được ghi âm","Lora",84,DO,w=1040)
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    y=1385
    if c=="mo":
        if t<c0:giua(f,TEN,y)
        else:giua(f,song(t,.8,gio=ms(cq(t))),y)
    if c=="quat":giua(f,song(t,1.15,gio=ms(cq(t))),y)
    if c=="dau":pop(f,bong("Dạ, cháu xin lỗi chú."),y,t,fr(2,.55))
    if c=="ve":pop(f,vien("Công việc đầu tiên",62,NAU),y,t,fr(4,.5))
    if c=="com":pop(f,bong("Con không sao đâu bố."),y,t,fr(5,.62))
    if c=="ke":giua(f,song(t,1.1),y)
    if c=="lang" and t>=fr(7,.55):giua(f,song(t,1.15,gio="04:00"),y)
    if c=="gap":pop(f,bong("Chắc chú ấy có chuyện buồn.",52),y,t,fr(8,.45))
    if c=="dem":giua(f,vien("02:15",84,NAU),y)
    if c=="goi":pop(f,bong("Chú gọi để xin lỗi.",56,False),y,t,fr(10,.72))
    if c=="im":
        if t<fr(11,.36):giua(f,song(t,.03),y)
        else:pop(f,vien("Người đầu tiên gọi lại",62,(30,120,78,255)),y,t,fr(11,.55))
    if c=="ket":ket(f,t,A[13]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[.1,c0-.1,B[0]-.3,B[1]-.2,B[2],A[3]+.8,B[3]-.3,A[4]+1,B[4],B[5],A[6]+2,fr(7,.4),fr(7,.8),B[8]-.2,A[9]+2,A[10]+1,B[10]-.1,A[11]+.7,B[11]-.2,A[12]+1.5,A[13]+2.6]);print(D,T);sys.exit()
    n=Nhac(D,71);n.nen([(41,48,53,56),(44,51,56,60),(39,46,51,55),(43,50,55,58)],[68,72,75,77,80],beat=(0,1.8,3.7),step=6.6,br=.88)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    n.ting(.15,84,.05);n.ting(.33,84,.045);n.cop(c0,.10);n.cop(A[3]-.1,.12);n.cop(fr(7,.55),.09)
    for z in(0,1.1):n.ting(A[10]+z,79,.05);n.ting(A[10]+z+.15,79,.045)
    for i,p in((2,.55),(5,.62),(8,.45),(10,.72),(11,.55)):n.ting(fr(i,p),86,.045)
    n.ting(A[13],76,.05);n.tron(v,"am_bg15.wav");xuat(k,frame,D,"am_bg15.wav");print(D)
