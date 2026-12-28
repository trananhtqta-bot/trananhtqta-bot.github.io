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
gao(*sc(1),.03);bel(sc(1)[0]+.1,79,.1)
for i in range(5): thud(sc(2)[0]+.2+i*L_(2)*.08,.14,200);bel(sc(2)[0]+.2+i*L_(2)*.08,[72,74,76,79,81][i],.07)
for i in range(7): bel(sc(2)[0]+L_(2)*(.54+i*.045),[72,74,76,79,81,84,86][i],.07)
gao(*sc(3),.045);flute(sc(4)[0]+.2,76,3);gio(*sc(4),.04);bel(sc(5)[0]+.4,71,.08);gao(*sc(6),.05);buoc(*sc(7),.14,.55);noise(*sc(7),1500,5000,.012,.5)
whoosh(sc(8)[0]+.2,1.6,.2);thud(sc(8)[0]+L_(8)*.6,.3,110);bel(sc(8)[0]+L_(8)*.62,83,.1);bel(sc(9)[0]+.3,76,.08)
gio(*sc(10),.07);boom(sc(10)[0]+.2,.5);bel(sc(10)[0]+L_(10)*.6,88,.09)
for i in range(16): thud(sc(11)[0]+.2+i*L_(11)*.024,.08,240);thud(sc(11)[0]+L_(11)*(.56+i*.022),.08,300)
flute(sc(12)[0]+.2,79,3);boom(sc(12)[0]+.1,.3);ma(*sc(13),.016,392);bel(sc(13)[0]+L_(13)*.25,74,.1);bel(sc(13)[0]+L_(13)*.6,71,.1);ma(*sc(14),.018,392);crackle(*sc(14),.03)
crackle(sc(15)[0]+L_(15)*.3,sc(15)[1],.12);boom(sc(15)[0]+L_(15)*.85,.7);gio(*sc(15),.07)
for i in range(3): boom(sc(16)[0]+.2+i*L_(16)*.3,.35)
whoosh(sc(17)[0],1.6,.25)
for i in range(7): bel(sc(17)[0]+L_(17)*.3+i*.14,[74,76,79,81,83,86,88][i],.08)
gao(*sc(18),.02);flute(sc(18)[0]+.4,74,2.6);flute(sc(19)[0]+.2,79,2.8);noise(*sc(19),2500,6000,.006,.5)
