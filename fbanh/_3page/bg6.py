from khung_bg import *
k="bg6";v,seg,D=giong(k,g1=.8,g2=.45,extra={1:.5,2:.5,4:1.0,5:1.3,6:.9,7:.9,8:1.0},tail=3.2);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T)
fr=lambda i,p:A[i]+(B[i]-A[i])*p
Q={x:anh(f"a26/{x}.png") for x in("t1","t2","t3","t4","duoi","duoi2","gian","vien","sung","dung")}
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1640,w=950);sub.c[-1]["b"]=D
ten=chu("Vừa bị tạt đầu xe","Lora",92,DO,w=1000)
S1,S2=nhan("ĐỒ ẨU",70,(196,34,28,240)),nhan("COI THƯỜNG NGƯỜI KHÁC",60,(196,34,28,240));S3=nhan("Lúc nãy mình không thấy",52,(255,214,84,250),(60,34,12,255))
TH=nhan("MẮT THẤY: một chiếc xe",54,(18,120,84,245));NG=nhan("TỰ NGHĨ RA: đồ ẩu, coi thường",54,(196,34,28,240))
CT="CAMERA HÀNH TRÌNH";h0=19*3600+12*60
CL=dict(tat=(CT,h0),gian=("CAM TRONG XE",h0+6),duoi=(CT,h0+25),vien=(CT,h0+9*60),tua=(CT+" · TUA LẠI",h0),sung=("CAM TRONG XE",h0+9*60+20),dung=("CAM CỔNG VIỆN",h0+11*60))
mua=Mua(110,5);p_=Q['t1'][1500:1900];GP=np.vstack([p_,p_[::-1]])[:H-1130].astype('float32');GM=np.clip((1270-np.arange(1130,H))/130,0,1)[:,None,None].astype('float32')
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));z=t-a
    if c=="tat":
        i=0 if t<fr(0,.45) else 1;s=.010*math.sin(t*60)*max(0,1-(t-fr(0,.45))/.5) if i else 0
        return cam(Q["t2" if i else "duoi"],(1.10+.12*ease((t-fr(0,.45))/2)) if i else 1.12+.05*q,.55+s,.30+s*.6)
    if c=="gian":s=.004*math.sin(t*37)*(1-q);return cam(Q["gian"],1.02+.14*q,.5+s,.28)
    if c=="duoi":
        m=[(a,"duoi"),(fr(2,.42),"t4"),(fr(2,.72),"duoi2"),(A[3]-.1,"t3")];i=max(j for j,x in enumerate(m) if x[0]<=t);return cam(Q[m[i][1]],1.05+.05*(t-m[i][0]),.58+.004*math.sin(t*9),.28)
    if c=="vien":return cam(Q["vien"],1.0+.14*q,.62,.30)
    if c=="tua":
        u=ease((t-fr(5,.35))/1.3);g=cam(Q["t1"],1.0+.75*u,.5+.17*u,.30-.02*u);g[1130:]=(g[1130:]*GM+GP*(1-GM)).astype(np.uint8);return g
    if c=="sung":return cam(Q["sung"],1.0+.10*q,.35,.28)
    if c=="dung":return cam(Q["dung"],1.0+.08*q,.45,.36)
    return cam(Q["dung"],1.08+.04*ease((t-a)/6),.45,.36)
yy=np.arange(H)[:,None,None];MK=np.clip((1080-yy)/120,0,1).astype("float32")
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c in("tat","duoi","vien","tua"):
        g=f.copy();mua.ve(g,-t if (c=="tua" and t-a<1) else t,.55);f=np.where(MK>=1,g,np.where(MK<=0,f,(g*MK+f*(1-MK)).astype(np.uint8)))
    if c in CL and c!=N[0] and t-a<(.9 if c=="tua" else .3):nhieu(f,1-(t-a)/(.9 if c=="tua" else .3),t)
    if c=="tua":
        u=ease((t-fr(5,.62))/.5)
        if u>0:
            m=f.copy();f[:1200]=cv2.convertScaleAbs(f[:1200],alpha=1-.45*u) if 0 else m[:1200];d=np.clip((1200-np.arange(H))/80,0,1)[:,None,None]*.45*u;f[:]=(m*(1-d)).astype(np.uint8);z=np.zeros((H,W),np.uint8);cv2.circle(z,(520,560),int(290*u),255,-1,cv2.LINE_AA);f[z>127]=m[z>127];cv2.circle(f,(520,560),int(290*u),(84,214,255),10,cv2.LINE_AA)
    if c in CL:
        h=CL[c][1]
        if c=="tua" and t-a<.9:hud(f,CL[c][0],h+9*60*(1-ease((t-a)/.9)),0)
        elif c=="tua":hud(f,CL[c][0],h,0)
        else:hud(f,*CL[c],t-a)
    if c=="tat":giua(f,ten,1360,1-ease((t-T["tat"][1]+.3)/.3))
    if c=="duoi":pop(f,S1,1330,t,fr(2,.52),rot=-3);pop(f,S2,1460,t,fr(2,.74),rot=2)
    if c=="tua":pop(f,S3,1340,t,fr(5,.68))
    if c=="sung":pop(f,TH,1300,t,fr(6,.18));pop(f,NG,1430,t,fr(6,.62))
    if c=="ket":ket(f,t,A[8]+.4)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,fr(0,.6),T["gian"][0]+2,T["duoi"][0]+.6,fr(2,.6),T["duoi"][1]-.5,T["vien"][0]+2,T["tua"][0]+.4,fr(5,.8),T["sung"][0]+1,T["sung"][1]-.4,T["dung"][0]+2,D-3,D-.5]);print(D,T);sys.exit()
    n=Nhac(D,26);n.nen([(43,50,55,58),(41,48,53,57),(46,53,58,62),(41,48,57,60)],[67,70,72,74,77,79],beat=(0,2.0,4.0),step=6.6,br=.75)
    n.moi(0,T["sung"][0],700,6000,.022)
    for c in N[1:8]:n.giay(T[c][0],.06,.3)
    n.moi(fr(0,.45),fr(0,.45)+.7,1200,3200,.05);n.cop(fr(2,.52),.2);n.cop(fr(2,.74),.2)
    for i in range(7):n.ting(T["tua"][0]+i*.11,90-i*3,.03)
    n.ting(fr(5,.66),81,.08);n.ting(fr(6,.18),76,.05);n.ting(fr(6,.62),72,.05);n.ting(A[8],76,.05);n.tron(v,"am_bg6.wav");xuat(k,frame,D,"am_bg6.wav");print(D)
