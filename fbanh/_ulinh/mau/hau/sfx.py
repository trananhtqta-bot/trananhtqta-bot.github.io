def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03,f0=400):
    global fx
    f=f0+28*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.3*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);x+=dt
def song(a,b,g=.13):
    x=a
    while x<b-1: whoosh(x,min(3.2,b-x),g);x+=2.6
def bao(a,b,g=.09): noise(a,b,180,1700,g,.4);song(a,b,.22)
a,b=sc(1);noise(a,b,180,900,.04,.4);x=a+.2
while x<b-.4: whoosh(x,.5,.13);x+=1.05
crackle(a,b,.025);a,b=sc(2);x=a+.05
while x<a+(b-a)*.45: thud(x,.17,95);x+=.3
for i in range(5): thud(a+(b-a)*.5+i*.28,.08,150)
boom(sc(3)[0]+(sc(3)[1]-sc(3)[0])*.4,.6);noise(*sc(3),60,300,.07,.5);song(*sc(4),.1);crackle(*sc(5),.02)
for i in range(4): bel(sc(5)[0]+.3+i*.6,[76,79,74,81][i],.07)
bel(sc(6)[0]+.3,69,.15);bao(*sc(7));boom(sc(7)[0]+1,.6);song(*sc(8),.1);bao(*sc(9),.12);boom(sc(9)[0]+.6,.75);whoosh(sc(9)[0]+.8,3,.35)
bao(*sc(10),.05)
for i in range(5): bel(sc(10)[0]+.2+i*.45,[67,70,74,77,79][i],.11)
bao(*sc(11),.05);thud(sc(11)[0]+1,.12,170);thud(sc(11)[0]+2,.12,150);bao(*sc(12),.09);a,b=sc(12);whoosh(a+(b-a)*.55,1.6,.28);boom(a+(b-a)*.78,.6)
a,b=sc(13);boom(a+(b-a)*.5,.65);crackle(a,b,.02);bel(sc(14)[0]+.1,55,.3);bel(sc(14)[0]+.1,62,.18);song(*sc(14),.1);song(*sc(15),.09);boom(sc(15)[0]+(sc(15)[1]-sc(15)[0])*.4,.3)
song(*sc(16),.09);ma(*sc(16),.03,480);song(*sc(17),.13);crackle(*sc(18),.03);bel(sc(18)[0]+.3,55,.28);bel(sc(18)[0]+3,55,.2);song(*sc(19),.12);ma(sc(19)[0]+.5,sc(19)[1],.018,520)
flute(sc(4)[0]+.2,70,3);flute(sc(6)[0]+.8,67,2.2);flute(sc(8)[0]+.3,65,2.8);flute(sc(10)[0]+.4,77,2.6);flute(sc(14)[0]+.3,74,3);flute(sc(17)[0]+.2,72,3);flute(sc(19)[0]+.3,79,3)
