a,b=sc(1);thud(a+.4,.35,240);whoosh(a+.5,1.6,.25);h=a+(b-a)*.5;thud(h+.3,.35,260);noise(h+.4,b,3000,7000,.02,.3)
a,b=sc(2);x=a
while x<b-.3: boom(x+.1,.22);boom(x+.38,.14);x+=1.05
whoosh(sc(3)[0]+.1,2,.28);boom(sc(3)[0]+.05,.5);boom(sc(5)[0]+.1,.4);noise(*sc(5),80,300,.07,.5)
a,b=sc(6);noise(a,b,60,260,.12,.6);boom(a+.4,.45);boom(a+(b-a)*.8,.55);whoosh(a+(b-a)*.6,2,.2)
a,b=sc(7);noise(a,a+(b-a)*.6,120,500,.07,.4);whoosh(a+.4,2.4,.25)
a,b=sc(8);noise(a,b,2500,7000,.035,.4);crackle(a+(b-a)*.6,a+(b-a)*.75,.25);boom(a+(b-a)*.62,.5)
a,b=sc(9)
for i in range(3): thud(a+.5+i*(b-a)*.16,.35,85);whoosh(a+i*(b-a)*.16,.7,.16)
def hot(at,f0=2300,g=.03):
    q=np.arange(int(.22*sr))/sr;add(fx,at,np.sin(2*np.pi*(f0*q+900*np.sin(2*np.pi*9*q)/57))*np.sin(np.pi*q/.22),g,rng.uniform(.3,.7))
for k in(10,11,12):
    a,b=sc(k)
    for i in range(7): hot(a+(b-a)*rng.uniform(.3 if k==10 else 0,.95),rng.uniform(1900,2900))
a,b=sc(11);noise(a+(b-a)*.42,b,250,1500,.1,.4);bub(a+(b-a)*.75,b,8,.09)
a,b=sc(12);x=a+.1
while x<a+(b-a)*.5: thud(x,.22,380);x+=.29
a,b=sc(13);thud(a+.4,.3,240);thud(a+(b-a)*.5+.3,.3,240);hoof(a+.8,b,1.3,.1)
a,b=sc(14);thud(a+.3,.3,220);boom(a+(b-a)*.3,.55);whoosh(a+(b-a)*.25,2,.28)
boom(sc(15)[0]+.05,.45);cricket(*sc(15));crackle(*sc(16),.03);whoosh(sc(17)[0]+.4,2.4,.15);crackle(*sc(18),.06)
flute(sc(4)[0]+.2,72,2.6);flute(sc(10)[0]+.6,77,2);flute(sc(14)[0]+1.4,79,2.2);flute(sc(16)[0]+.1,68,3);flute(sc(17)[0]+.4,75,3);flute(sc(18)[0]+.2,72,3)
