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
def cg(at,g=.3,f=98):
    q=np.arange(int(4*sr))/sr;x=sum(np.sin(2*np.pi*f*h*q+i)*np.exp(-q*(.8+i*.45))*a for i,(h,a) in enumerate([(1,1),(1.51,.5),(2.02,.45),(2.74,.3),(3.4,.16),(4.1,.1)]))*np.minimum(1,q/.02)
    add(mus,at,x,g*.32)
cg(sc(1)[0]+.05,.5,98);crackle(*sc(1),.03);noise(sc(2)[0]+.1,sc(2)[0]+L_(2)*.42,500,2500,.03,.2);noise(sc(2)[0]+L_(2)*.5,sc(2)[1],2500,8000,.03,.2);cg(sc(2)[0]+.1,.25,131)
boom(sc(3)[0]+.05,.4);cg(sc(4)[0]+.2,.55,98);cg(sc(4)[0]+2.2,.35,131);ma(*sc(5),.03,196);boom(sc(5)[0]+.1,.5);boom(sc(5)[0]+L_(5)*.5,.4)
buoc(*sc(6),.13,.53);noise(*sc(6),1500,5000,.012,.5);cricket(*sc(6));noise(*sc(7),300,5000,.06,.5);boom(sc(7)[0]+L_(7)*.6,.3)
a,b=sc(8);q0=np.arange(int(L_(8)*sr))/sr;add(fx,a,(np.sign(np.sin(2*np.pi*(190+14*np.sin(2*np.pi*3*q0))*q0))*.4+np.sin(2*np.pi*380*q0))*np.clip(np.minimum(q0/.3,(L_(8)-q0)/.4),0,1)*(.6+.4*np.sin(2*np.pi*.7*q0)),.022)
buoc(a+L_(8)*.5,b,.1);bub(*sc(9),10,.05);cg(sc(9)[0]+.6,.4,98);cg(sc(9)[0]+1.0,.25,147)
thud(sc(10)[0]+.5,.25,90);thud(sc(10)[0]+1.2,.25,90);bel(sc(10)[0]+L_(10)*.45,74,.09);buoc(sc(10)[0]+L_(10)*.65,sc(10)[1],.13)
cg(sc(11)[0]+.3,.35,147);cg(sc(11)[0]+L_(11)*.52,.45,98);noise(sc(12)[0]+.1,sc(12)[0]+L_(12)*.42,500,2500,.03,.2);cg(sc(12)[0]+L_(12)*.52,.45,147);cg(sc(12)[0]+L_(12)*.78,.4,98)
for i in range(15): thud(sc(13)[0]+.2+i*L_(13)*.046,.16,95+i%4*8)
boom(sc(14)[0]+L_(14)*.42,.5);bel(sc(14)[0]+L_(14)*.42,62,.1);ma(*sc(14),.02,220)
for i in range(6): cg(sc(15)[0]+.2+i*.55,.35,[98,147][i%2])
crackle(sc(15)[0],sc(15)[0]+L_(15)*.5,.06);boom(sc(15)[0]+L_(15)*.53,.6);ma(sc(15)[0]+L_(15)*.55,sc(15)[1],.03,196)
buoc(*sc(16),.13,.58);cricket(*sc(16));gio(*sc(16),.06);bel(sc(17)[0]+L_(17)*.3,76,.09);buoc(sc(17)[0]+L_(17)*.62,sc(17)[1],.12)
for i in range(5): cg(sc(18)[0]+L_(18)*.42+i*.6,.4,[147,98][i%2])
x=sc(19)[0]+.3
while x<sc(19)[1]-.2: thud(x,.08,900);x+=.5
cg(sc(19)[0]+L_(19)*.65,.4,98);flute(sc(6)[0]+.3,72,2.6);flute(sc(11)[0]+.3,75,2.6);flute(sc(17)[0]+.2,77,2.6)
