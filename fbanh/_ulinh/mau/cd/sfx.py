def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03,f0=400):
    global fx
    f=f0+28*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.3*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);x+=dt
def gau(at,g=.3):
    q=np.arange(int(.2*sr))/sr;f=420*np.exp(-q*4)+130;ph=2*np.pi*np.cumsum(f)/sr;add(fx,at,(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph)+.25*bp(rng.standard_normal(len(q)),500,2500))*np.sin(np.pi*np.minimum(1,q/.2))**.6,g)
def chim(a,b,n=6):
    for i in range(n):
        q=np.arange(int(.12*sr))/sr;f=rng.uniform(2400,3600);at=rng.uniform(a,b-.3)
        for k in range(2): add(fx,at+k*.15,np.sin(2*np.pi*(f*q+1800*q*q))*np.sin(np.pi*q/.12),.02,rng.uniform(.2,.8))
a,b=sc(1);noise(a,a+.9,60,300,.1,.2);thud(a+.7,.25,90);gau(a+1.2,.12);gau(a+1.5,.12);chim(a,b)
chim(*sc(2));buoc(*sc(2),.09);chim(*sc(3),4);boom(sc(4)[0]+.05,.4);cricket(*sc(4))
for i in range(3): bel(sc(4)[0]+.4+i*.2,[71,74,79][i],.11)
chim(*sc(5));crackle(*sc(6),.025);a,b=sc(7);boom(a+(b-a)*.55,.45);a,b=sc(8);x=a+.1
while x<b-.1: thud(x,.22,70);crackle(x,x+.14,.25);x+=.27
boom(sc(9)[0]+.8,.4);chim(*sc(10),4);buoc(*sc(10),.1);gio(*sc(11),.07);boom(sc(11)[0]+.4,.35)
a,b=sc(12);whoosh(a+(b-a)*.45,.7,.28);boom(a+(b-a)*.68,.5);noise(*sc(13),900,5000,.03,.4);boom(sc(13)[0]+.5,.5)
bub(sc(14)[0]+(sc(14)[1]-sc(14)[0])*.55,sc(14)[1],10,.05)
a,b=sc(15);chim(a,b,4);noise(a+(b-a)*.45,a+(b-a)*.7,60,300,.09,.2);gau(a+(b-a)*.72,.12);gau(a+(b-a)*.72+.3,.12)
a,b=sc(16);cricket(a,a+(b-a)*.55);hoof(a+(b-a)*.58,b-.1,1.5,.12)
for i in range(5): bel(a+(b-a)*.6+i*.13,[67,71,74,79,83][i],.12)
chim(*sc(17),8);a,b=sc(18);cricket(a,b);gau(a+.5,.1);gau(a+.8,.1);ma(a+(b-a)*.5,b,.035);boom(a+(b-a)*.5,.4)
cricket(*sc(19));gio(*sc(19),.04);chim(*sc(20))
flute(sc(5)[0]+.2,76,2.6);flute(sc(10)[0]+.3,72,2.4);flute(sc(14)[0]+.4,71,2.8);flute(sc(17)[0]+.2,74,3);flute(sc(19)[0]+.3,67,2.8);flute(sc(20)[0]+.1,79,2.4)
