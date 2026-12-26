def tinh(at,n=79,g=.12): add(mus,at,pl(n,'bell'),g)
def ma(a,b,g=.03):
    global fx
    f=311+20*np.sin(2*np.pi*.4*t)+5*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.4*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.6,(b-t)/.5),0,1)*g)[:,None]
a,b=sc(1);crackle(a,b,.16);noise(a,b,120,600,.05,.3);boom(a+(b-a)*.44,.55);ma(a+(b-a)*.42,b,.035)
boom(sc(2)[0]+.05,.5);ma(*sc(2),.045);crackle(*sc(3),.03);boom(sc(3)[0]+.3,.35);whoosh(sc(4)[0]+.1,1.4,.2)
a,b=sc(6);boom(a+.1,.35);x=a+(b-a)*.5
while x<b: thud(x,.13,100);x+=.19
a,b=sc(7);bub(a,a+(b-a)*.33,10,.06);tinh(a+(b-a)*.4);whoosh(a+(b-a)*.58,.6,.2);crackle(a+(b-a)*.62,b,.14)
a,b=sc(8);boom(a+(b-a)*.35,.5);ma(a+(b-a)*.3,b,.035);a,b=sc(9);cricket(a,b);thud(a+.2,.25,150);thud(a+.5,.25,150)
a,b=sc(10);tinh(a+.2,74);noise(a+(b-a)*.42,b,900,6000,.05,.4);boom(a+(b-a)*.45,.4)
a,b=sc(11);boom(a+(b-a)*.55,.5);cricket(a,a+(b-a)*.5)
a,b=sc(12);bub(a,b,24,.05);noise(a,b,150,500,.05,.5);x=a+.2
while x<b-.2: thud(x,.15,80);x+=.5
boom(sc(13)[0]+.05,.6);crackle(*sc(13),.06);thud(sc(14)[0]+(sc(14)[1]-sc(14)[0])*.45,.2,160);tinh(sc(14)[0]+(sc(14)[1]-sc(14)[0])*.48,77)
a,b=sc(15);hoof(a,a+(b-a)*.44,2.1);boom(a+(b-a)*.79,.6)
a,b=sc(16);whoosh(a,(b-a)*.5,.3);tinh(a+(b-a)*.56,74);tinh(a+(b-a)*.6,79)
a,b=sc(17);whoosh(a+(b-a)*.35,1.4,.18);tinh(a+(b-a)*.5,77);a,b=sc(18);whoosh(a+(b-a)*.52,1,.16)
a,b=sc(19);hoof(a,b,1.3,.07);noise(a,b,220,760,.04,.7);boom(sc(20)[0]+.1,.3)
flute(sc(5)[0]+.2,74,2.8);flute(sc(9)[0]+.8,70,2.4);flute(sc(17)[0]+.2,72,2.4);flute(sc(18)[0]+.2,67,2.6);flute(sc(19)[0]+.3,74,3)
