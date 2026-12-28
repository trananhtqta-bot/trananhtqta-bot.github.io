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
a,b=sc(1);whoosh(a,.8,.22);boom(a+.35,.5);ma(a+.6,b,.03);crackle(a,b,.03)
bel(sc(2)[0]+.2,79);gio(*sc(2),.04);boom(sc(3)[0]+.05,.45);ma(*sc(3),.035,300);gio(*sc(4),.05);nuoc(*sc(5));bub(*sc(5),8,.03)
for i,n in enumerate([62,69,65,72,70,69,65,62,67,69]): dan(sc(6)[0]+.2+i*.42,n+3,.16)
cricket(*sc(6));cricket(*sc(7));dan(sc(7)[0]+.2,65,.12);dan(sc(7)[0]+1,72,.12);buoc(sc(7)[0]+.8,sc(7)[1]-1,.1)
nuoc(*sc(8));flute(sc(8)[0]+.3,74,2.6);cricket(*sc(9));crackle(*sc(9),.02);ma(sc(9)[0]+L_(9)*.5,sc(9)[1],.025)
buoc(*sc(10),.12,.62);cricket(*sc(10));gio(*sc(10),.06);cricket(*sc(11));buoc(sc(11)[0]+L_(11)*.4,sc(11)[0]+L_(11)*.66,.1,.5);bel(sc(11)[0]+L_(11)*.75,70,.08)
boom(sc(12)[0]+.1,.45);ma(*sc(12),.03,280);dan(sc(12)[0]+L_(12)*.8,63,.16)
buoc(*sc(13),.2,.24);noise(sc(13)[0]+L_(13)*.62,sc(13)[0]+L_(13)*.7,1500,7000,.16,.03);gio(*sc(13),.08)
gio(*sc(14),.04);boom(sc(14)[0]+L_(14)*.7,.5);bel(sc(15)[0]+.3,67,.1);ma(*sc(15),.02,260);gio(*sc(16),.06);ma(*sc(16),.028)
thud(sc(16)[0]+L_(16)*.56,.45,150);bel(sc(16)[0]+L_(16)*.56,86,.1)
a,b=sc(17);thud(a+L_(17)*.32,.3,200);bub(a+L_(17)*.5,a+L_(17)*.7,12,.06);crackle(a+L_(17)*.72,b,.12);whoosh(a+L_(17)*.7,.6,.2)
a,b=sc(18);noise(a,b,300,3000,.06,.4);boom(a+.1,.7);boom(a+L_(18)*.38,.8);crackle(a+L_(18)*.15,a+L_(18)*.42,.25);buoc(a+L_(18)*.5,b,.16,.45)
gio(*sc(19),.04);cricket(*sc(19));flute(sc(19)[0]+.4,72,2.8);flute(sc(4)[0]+.3,70,2.8);flute(sc(14)[0]+.3,67,2.4)
