def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03,f0=400):
    global fx
    f=f0+28*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.3*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);x+=dt
a,b=sc(1)
for i in range(16): bel(a+.05+i*.11,[67,69,71,74,76,79][i%6]+(12 if i%3==0 else 0),.07)
whoosh(a,1.2,.2);a,b=sc(2)
for i in range(6): bel(a+.1+i*.13,[67,71,74,76,79,83][i],.07);bel(a+(b-a)*.45+i*.13,[64,67,69,71,74,76][i],.07)
boom(sc(3)[0]+.05,.5);gio(*sc(3),.06);ma(*sc(3),.022,520);cricket(*sc(3))
a,b=sc(5)
for i in range(8): bel(a+.3+i*.4,[83,81,79,76,74,71,69,67][i],.08)
a,b=sc(6);cricket(*sc(6));x=a+.2
while x<b-.2: thud(x,.08,260);x+=(b-a)/7.5
bub(a+(b-a)*.33,a+(b-a)*.67,16,.05)
ma(*sc(7),.035,340);gio(*sc(7),.05);boom(sc(7)[0]+.1,.35)
for i in range(3): bel(sc(8)[0]+.2+i*.25,[74,76,79][i],.1)
crackle(*sc(9),.03);a,b=sc(9)
for i in range(4): whoosh(a+(b-a)*(.3+.1*i),.5,.12)
whoosh(sc(10)[0]+.1,.9,.2);crackle(*sc(10),.03);crackle(*sc(11),.09);whoosh(sc(11)[0]+1.2,.9,.16)
buoc(sc(12)[0],sc(12)[0]+2,.12);crackle(*sc(12),.05);cricket(*sc(12));gio(*sc(12),.05);noise(*sc(13),300,1300,.08,.4);crackle(*sc(13),.07)
crackle(*sc(14),.05);cricket(*sc(14));crackle(*sc(16),.02);a,b=sc(15)
for i in range(4): bel(a+.4+i*.7,[79,76,81,83][i],.07)
a,b=sc(17);thud(a+(b-a)*.42+.1,.2,320);boom(a+(b-a)*.7,.4)
gio(*sc(18),.05);cricket(*sc(18));cricket(*sc(19))
flute(sc(4)[0]+.2,71,3);flute(sc(8)[0]+.6,74,2.4);flute(sc(12)[0]+2,76,2);flute(sc(14)[0]+1.6,76,2.4);flute(sc(16)[0]+.3,69,2.6);flute(sc(18)[0]+.2,74,3);flute(sc(19)[0]+.2,79,2.6)
