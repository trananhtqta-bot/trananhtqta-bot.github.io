from khung9 import *
k="bg10";v,seg,D=giong(k,g1=.7,g2=.5,extra={4:1.0,5:.9,6:.9,8:1.0,9:1.1},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh('t')
fr=lambda i,p:A[i]+(B[i]-A[i])*p
v2=np.abs(v);TG3=fr(2,.62)
MOC=[(0,1),(A[2]-.15,2),(TG3-.1,3),(B[2]+.3,4),(A[3]-.05,5),(fr(5,.16),6),(fr(5,.5),7),(fr(5,.85),8),(A[6]-.1,9)]
def so(t):return [n for a,n in MOC if a<=t][-1]
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
TANG=chu("Tầng","Lora",64,NAU)
def bang(f,P,Q,t):
    n=so(t);o=np.zeros((130,430,4),np.uint8);l=led(str(n),h=96,pad=14,mt='len');x=(430-l.shape[1])//2;y=(130-l.shape[0])//2;o[y:y+l.shape[0],x:x+l.shape[1]]=l;dan(f,o,[P(*q) for q in Q])
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":return TR_.ve(1,L(441,470),L(190,230),L(552,520))[0]
    if c=="met":return TR_.ve(2,L(0,60),0,L(990,800))[0]
    if c=="mocua":
        u=ease((t-a-.5)/1.3) if t<TG3-.15 else ease((t-TG3-.35)/1.2)
        f,P,s=TR_.ve(3,379,470*u,614);bang(f,P,[(429,28),(630,28),(630,87),(429,87)],t);return f
    if c=="gat":return TR_.ve(4,L(212,250),L(50,60),L(781,700))[0]
    if c=="khoc":return TR_.ve(5,L(0,250),L(0,20),L(990,740))[0]
    if c=="goi":
        f,P,s=TR_.ve(6,L(0,60),L(0,0),L(992,900));bang(f,P,[(497,38),(692,-6),(694,50),(497,106)],t);return f
    if c=="ba":return TR_.ve(7,L(0,60),L(0,50),L(990,780))[0]
    if c=="om":return TR_.ve(8,L(0,20),L(20,110),L(900,680))[0]
    if c=="ve":return TR_.ve(8,L(562,585),L(130,150),L(430,405))[0]
    q=ease((t-a)/7);return TR_.ve(8,L(100,0),L(80,0),L(880,990))[0]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    if c!="ket":
        n=so(t);up=c not in("ba","om","ve","khoc");o=led(str(n),h=130,nen=(22,16,14,245),pad=26,mt='len' if up else None);w=TANG.shape[1]+20+o.shape[1];x=W/2-w/2
        blit(f,TANG,x,1385-TANG.shape[0]/2);t0=[z for z,_ in MOC if z<=t][-1];p=1+.12*max(0,1-(t-t0)/.25) if t0>0 else 1;blit(f,o,x+TANG.shape[1]+20,1375-o.shape[0]/2,1,p)
    else:ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,A[1]-.6,A[1]+2,A[2]+.1,fr(2,.45),TG3+.2,B[2],A[3]+2,A[4]+3,fr(5,.3),fr(5,.95),A[6]+3,A[7]+2,A[8]+2.5,A[9]+2.5]);print(D,T);sys.exit()
    n=Nhac(D,43);n.nen([(45,52,57,60),(43,50,55,59),(41,48,53,57),(45,52,57,60)],[69,72,74,76,79,81],beat=(0,2.1,4.3),step=6.6,br=.85)
    n.moi(0,T['khoc'][0],60,220,.008)
    for z,_ in MOC[1:]:n.ting(z,88,.06);n.ting(z+.18,84,.05)
    for z in np.arange(.5,A[1]-.5,.28):n.cop(z,.05)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    n.ting(A[9],76,.05);n.tron(v,"am_bg10.wav");xuat(k,frame,D,"am_bg10.wav");print(D)
