def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03):
    global fx
    f=350+28*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.35*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);crackle(x,x+.09,.1);x+=dt
crackle(*sc(1),.04);ma(*sc(1),.02);boom(sc(1)[0]+1.2,.3);gio(*sc(2),.06);ma(*sc(2),.03);boom(sc(2)[0]+.05,.45)
a,b=sc(3);x=a+.2
while x<b-.2: thud(x,.16,70);x+=.6
boom(a+.05,.5);cricket(*sc(5));whoosh(sc(5)[0]+.2,2,.15);a,b=sc(6)
for i in range(13): bel(a+.1+(b-a)*.75*i/13,[65,67,70,72,74][i%5],.055)
a,b=sc(7)
for i in range(3): thud(a+(b-a)*.48+i*.16,.18,150)
ma(*sc(8),.03);cricket(*sc(8));crackle(*sc(8),.025)
global_m=np.zeros(N)
a,b=sc(9);m=np.sin(2*np.pi*(560*t+4*np.sin(2*np.pi*.9*t)))*(.6+.4*np.sin(2*np.pi*1.3*t))*np.clip(np.minimum((t-a)/.4,(b-t)/.4),0,1);fx+=(m*.012)[:,None]
x=a+.3
while x<b-.4: whoosh(x,.5,.14);x+=1.496
buoc(*sc(10),.17,.5);crackle(*sc(10),.05);buoc(*sc(11),.16,.55);a,b=sc(11)
for i in range(3): bel(a+(b-a)*i/3.2+.1,[65,70,74][i],.12)
whoosh(sc(12)[0]+.1,.8,.18);whoosh(sc(12)[0]+(sc(12)[1]-sc(12)[0])*.42,.8,.18);gio(*sc(12))
ma(*sc(13),.045);boom(sc(13)[0]+.5,.5);a,b=sc(14);whoosh(a+.3,1.6,.18);thud(a+(b-a)*.55,.3,110);boom(a+(b-a)*.55,.35)
gio(*sc(15),.05);bub(*sc(15),14,.04);ma(*sc(16),.022);crackle(*sc(17),.025);buoc(*sc(18),.1,.55);cricket(*sc(18));gio(*sc(19),.04);ma(sc(19)[0]+1,sc(19)[1],.025)
flute(sc(4)[0]+.2,70,3);flute(sc(8)[0]+.4,67,2.6);flute(sc(15)[0]+.3,74,3);flute(sc(16)[0]+.4,72,2.6);flute(sc(17)[0]+.2,70,2.8);flute(sc(19)[0]+.2,77,3)
