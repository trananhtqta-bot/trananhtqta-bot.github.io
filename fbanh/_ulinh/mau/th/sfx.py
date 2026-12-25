noise(*sc(1),200,900,.05,.5);whoosh(.4,2,.2)
def xocn(a,b,g=.05,r=5):
    x=a
    while x<b:
        q=np.arange(int(.16*sr))/sr;add(fx,x,sum(np.sin(2*np.pi*f*q) for f in(3150,4270,5380))*np.exp(-q*28)/3,g*rng.uniform(.5,1),rng.uniform(.35,.65));x+=1/r*rng.uniform(.9,1.1)
xocn(*sc(2),.06,6);hoof(sc(2)[0]+.8,sc(2)[1]-.1,2.4,.14);hoof(*sc(3),2.4,.12);whoosh(sc(3)[0],1.8,.2);boom(sc(3)[0]+.05,.4)
xocn(*sc(5),.03,4);whoosh(sc(5)[0]+1,2.4,.2)
for i in range(6): add(mus,sc(6)[0]+.8+i*.5,pl(sca[(i*2)%7],'string'),.12)
hoof(sc(7)[0],sc(7)[1],1.9,.1);xocn(*sc(7),.025,4);noise(*sc(8),500,4000,.035,.5);boom(sc(9)[0]+.05,.55)
for k in(9,10,12): noise(*sc(k),180,900,.06,.5)
x=sc(12)[0]+.2
while x<sc(12)[1]-.3: whoosh(x,.7,.14);x+=1
noise(*sc(13),200,700,.03,.5);rng.random()
for i in range(7): add(mus,sc(14)[0]+.2+i*.13,pl(sca[i]+12,'bell'),.08)
a,b=sc(16);boom(a+(b-a)*.6,.6);thud(a+(b-a)*.6,.5,420);thud(a+(b-a)*.6+.12,.35,520);whoosh(a+(b-a)*.6,1.4,.2)
cricket(*sc(15));cricket(*sc(17));cricket(*sc(18))
flute(sc(4)[0]+.2,76,2.6);flute(sc(9)[0]+.5,71,2);flute(sc(13)[0]+.1,74,2.8);flute(sc(17)[0]+.2,71,2.8);flute(sc(18)[0]+.2,76,3)
