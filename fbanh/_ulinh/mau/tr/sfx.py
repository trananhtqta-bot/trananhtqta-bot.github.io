def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def dan(at,n=69,g=.14): add(mus,at,pl(n,'string'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03,f0=330):
    global fx
    f=f0+24*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.35*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);x+=dt
def gao(a,b,g=.03): noise(a,b,3000,8000,g,.2)
def nuoc(a,b,g=.03): noise(a,b,300,1400,g,.6)
def L_(k): return sc(k)[1]-sc(k)[0]
def ga(at,g=.05):
    for d,l,f0,f1 in((0,.16,520,700),(.2,.16,600,760),(.42,.75,720,560)):
        q=np.arange(int(l*sr))/sr;f=np.linspace(f0,f1,len(q));ph=2*np.pi*np.cumsum(f)/sr;add(fx,at+d,sum(np.sin(h*ph)/h for h in(1,2,3,4))*np.sin(np.pi*np.minimum(1,q/l))**.5,g)
def soi(a,b,g=.05): bub(a,b,int((b-a)*9),g);noise(a,b,400,2000,.02,.3)
crackle(*sc(1),.1);soi(*sc(1));ma(*sc(1),.025);boom(sc(1)[0]+.05,.5);crackle(*sc(2),.05);soi(*sc(2));noise(sc(2)[0]+L_(2)*.3,sc(2)[0]+L_(2)*.55,900,6000,.07,.15);ma(sc(2)[0]+L_(2)*.45,sc(2)[1],.03)
soi(*sc(3),.04);boom(sc(3)[0]+.3,.4);flute(sc(4)[0]+.2,74,3);ga(sc(4)[0]+1.2,.02);gio(*sc(4),.05);noise(*sc(5),2500,6000,.008,.5);bel(sc(5)[0]+.4,79,.1)
noise(sc(6)[0]+L_(6)*.16,sc(6)[0]+L_(6)*.3,2000,8000,.06,.05);thud(sc(6)[0]+L_(6)*.4,.2,500);thud(sc(6)[0]+L_(6)*.52,.2,130);bel(sc(6)[0]+L_(6)*.85,83,.07)
gio(*sc(7),.05);boom(sc(7)[0]+L_(7)*.4,.4);ma(sc(7)[0]+L_(7)*.42,sc(7)[1],.03);boom(sc(7)[0]+L_(7)*.74,.35)
whoosh(sc(8)[0]+.1,.9,.2);crackle(*sc(8),.12);cricket(*sc(8));bel(sc(9)[0]+.3,74,.08);cricket(*sc(9))
a,b=sc(10);l=L_(10);ga(a+.05,.03);noise(a+l*.25,a+l*.5,900,7000,.05,.1);ga(a+l*.52,.05);cricket(a+l*.75,b)
ga(sc(11)[0]+.5,.045);flute(sc(11)[0]+1.4,76,2.4);boom(sc(12)[0]+.1,.35);bel(sc(12)[0]+.4,72,.09);bel(sc(12)[0]+.8,76,.09)
soi(*sc(13),.1);crackle(*sc(13),.14);boom(sc(13)[0]+.05,.5)
soi(sc(14)[0],sc(14)[0]+L_(14)*.5);ma(sc(14)[0],sc(14)[0]+L_(14)*.6,.03);noise(sc(14)[0]+.2,sc(14)[0]+L_(14)*.4,900,6000,.05,.15)
for i in range(5): bel(sc(14)[0]+L_(14)*.6+i*.13,[74,77,81,84,86][i],.08)
soi(sc(15)[0],sc(15)[0]+L_(15)*.42);boom(sc(15)[0]+L_(15)*.2,.45);noise(sc(15)[0]+.2,sc(15)[0]+L_(15)*.3,900,6000,.05,.15);buoc(sc(15)[0]+L_(15)*.42,sc(15)[1],.12,.5);gio(sc(15)[0]+L_(15)*.42,sc(15)[1],.07)
ma(*sc(16),.045,260);gio(*sc(16),.08);boom(sc(16)[0]+.1,.55);noise(*sc(17),2500,6000,.01,.5);flute(sc(17)[0]+.4,77,3);noise(*sc(18),2500,6000,.01,.5);flute(sc(18)[0]+.4,74,2.6)
soi(*sc(19));crackle(*sc(19),.08);ma(sc(19)[0]+L_(19)*.4,sc(19)[1],.025);cricket(*sc(19))
