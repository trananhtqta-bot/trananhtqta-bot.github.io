from khung9 import *
k="bg9";v,seg,D=giong(k,g1=.7,g2=.5,extra={1:.6,4:.8,5:.9,6:.9,7:1.1,8:1.1,9:1.3},tail=3.6);T=canh(seg,D);A=[s['a'] for s in seg];B=[s['b'] for s in seg];N=list(T);TR_=Tranh('d')
MOC=[(0,90),(A[1]-.1,82),(A[1]+.6,80),(A[2],61),(A[2]+.5,60),(A[3],41),(A[3]+.5,40),(A[8]+.1,11),(A[8]+.5,10),(T['ket'][0]+.2,1)]
def so(t):return int(math.ceil(np.interp(t,[a for a,_ in MOC],[b for _,b in MOC])-1e-6))
BOX={1:[(674,58),(822,58),(822,199),(674,199)],2:[(797,24),(886,26),(885,104),(796,102)],3:[(802,28),(893,28),(893,116),(802,116)],4:[(655,32),(724,32),(722,95),(655,95)]}
O={n:round(s) for n,s in {}.items()}
def den(f,P,n,t):
    if n in BOX:
        o=np.zeros((400,420,4),np.uint8);l=led(f"{so(t):02d}",h=250,pad=20);l=cv2.resize(l,(380,int(l.shape[0]*380/l.shape[1])));y=(400-l.shape[0])//2;o[y:y+l.shape[0],20:400]=l
        dan(f,o,[P(*q) for q in BOX[n]])
sub=Sub(seg,NAU,DO,None,fn="Lora",size=64,y=1660,w=950);sub.c[-1]["b"]=D
GIAY=chu("giây","Lora",64,NAU)
def shot(c,t):
    a,b=T[c];q=ease((t-a)/(b-a));L=lambda u,w:u+(w-u)*q
    if c=="mo":f,P,s=TR_.ve(1,L(0,105),L(0,8),L(992,870));den(f,P,1,t);return f
    if c=="nhin":f,P,s=TR_.ve(2,L(0,110),L(0,0),L(992,880));den(f,P,2,t);return f
    if c=="coi":
        f,P,s=TR_.ve(3,L(110,0),0,L(880,992));den(f,P,3,t)
        for h in COI:
            u=t-h
            if 0<u<.32:f[:HC]=np.roll(f[:HC],int(6*math.sin(u*70)*(1-u/.32)),1)
        return f
    if c=="con":f,P,s=TR_.ve(4,L(0,30),L(0,20),L(990,840));den(f,P,4,t);return f
    if c=="cuoi":return TR_.ve(5,L(80,0),0,L(900,992))[0]
    if c=="vi":return TR_.ve(5,L(0,0),L(150,190),L(800,640))[0]
    if c=="lang":return TR_.ve(6,L(0,190),0,L(990,750))[0]
    if c=="muoi":return TR_.ve(7,L(0,60),L(0,120),L(990,840))[0]
    q=ease((t-a)/7);return TR_.ve(8,L(110,0),L(100,0),L(850,990))[0]
i=2;COI=[A[2]+.32*(B[2]-A[2]),A[2]+.32*(B[2]-A[2])+.35,A[2]+.62*(B[2]-A[2])]
def frame(t):
    c=[x for x in N if T[x][0]<=t][-1];a=T[c][0];f=shot(c,t)
    if c!=N[0] and t-a<.3:u=ease((t-a)/.3);f=cv2.addWeighted(f,u,shot(N[N.index(c)-1],a-.001),1-u,0)
    if c!="ket":
        n=so(t);o=led(f"{n:02d}",h=130,nen=(22,16,14,245),pad=26);s=1
        al=1
        blit(f,o,W/2-o.shape[1]/2-70,1375-o.shape[0]/2);blit(f,GIAY,W/2+o.shape[1]/2-50,1385-GIAY.shape[0]/2)
    else:ket(f,t,A[9]+.5)
    sub.ve(f,t);return f
if __name__=="__main__":
    if len(sys.argv)>1:xuat(k,frame,D,None,[0,T['mo'][1]-.4,A[1]+1,A[1]+3.5,A[2]+1,B[2]-.3,A[3]+1,A[4]+1,A[5]+1.5,A[6]+2,A[7]+1.5,A[7]+4,A[8]+2,A[9]+2.5]);print(D,T);sys.exit()
    n=Nhac(D,41);n.nen([(48,52,55,60),(45,52,57,60),(41,48,53,57),(43,50,55,59)],[72,74,76,79,81,84],beat=(0,2.1,4.3),step=6.4,br=.9)
    n.moi(0,T['con'][0]+1,90,420,.006)
    for h,d in zip(COI,(.2,.3,.45)):
        q=np.arange(int(d*S))/S;n.add(n.x,(np.sign(np.sin(2*np.pi*430*q))*.5+np.sin(2*np.pi*545*q))*np.clip(q/.01,0,1)*np.clip((d-q)/.03,0,1),h,.035)
    for c in N[1:]:n.giay(T[c][0],.035,.3)
    for z in np.arange(.6,A[3],1.0):n.ting(z,96,.012)
    n.ting(A[9],76,.05);n.tron(v,"am_bg9.wav");xuat(k,frame,D,"am_bg9.wav");print(D)
