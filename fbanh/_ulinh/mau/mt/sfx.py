def ma(a,b,g=.05):
    global fx
    f=520+60*np.sin(2*np.pi*.7*t)+18*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=(np.sin(ph)*np.clip(np.minimum((t-a)/.5,(b-t)/.5),0,1)*g)[:,None]
cricket(*sc(1));ma(*sc(1),.03);whoosh(.3,2,.2)
def chay(a,b,g=.22):
    x=a
    while x<b: thud(x,g,95);x+=.24
chay(*sc(2));whoosh(sc(2)[0],1.6,.2);ma(*sc(2),.035);boom(sc(3)[0]+.05,.55);ma(*sc(3),.04)
cricket(*sc(5));x=sc(5)[0]+.2
while x<sc(5)[1]-.2: thud(x,.1,90);x+=.5
a,b=sc(6)
for q in(.02,.31,.59): whoosh(a+(b-a)*q,.8,.2);add(mus,a+(b-a)*q+.15,pl(79 if q>.1 else 76,'bell'),.12)
cricket(*sc(7));bub(sc(7)[0]+2,sc(7)[1],10,.05);crackle(*sc(9),.03)
whoosh(sc(10)[0]+.1,2,.22);bub(*sc(11),26,.06);a,b=sc(11);whoosh(a+(b-a)*.52,1,.3);boom(a+(b-a)*.54,.35)
boom(sc(12)[0]+.05,.4);chay(*sc(13));noise(*sc(13),400,2200,.05,.4);a,b=sc(14);chay(a,a+(b-a)*.45)
bub(*sc(15),34,.06)
a,b=sc(16);bub(a,b,16,.05);x=a+.15
while x<b-.2:
    q=np.arange(int(.09*sr))/sr;add(fx,x,bp(rng.standard_normal(len(q)),2500,9000)*np.exp(-q*50),.3,rng.uniform(.3,.7));x+=rng.uniform(.18,.4)
bub(*sc(17),14,.05);cricket(*sc(18));cricket(*sc(19))
flute(sc(4)[0]+.2,75,2.6);flute(sc(10)[0]+.3,70,2);flute(sc(18)[0]+.2,72,2.6);flute(sc(19)[0]+.2,77,3)
