def tinh(at,n=76,g=.12): add(mus,at,pl(n,'bell'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03):
    global fx
    f=370+30*np.sin(2*np.pi*.4*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.3*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.7,(b-t)/.6),0,1)*g)[:,None]
gio(*sc(1));ma(*sc(1),.022);a,b=sc(2)
for i in range(4): whoosh(a+(b-a)*.46*.2*i+.05,.5,.2);tinh(a+(b-a)*.46*.2*i+.35,[67,71,74,76][i],.09)
thud(a+(b-a)*.48,.3,140);cricket(a+(b-a)*.5,b)
boom(sc(3)[0]+.05,.55);ma(*sc(3),.045);a,b=sc(5);x=a+.33
while x<b-.2: boom(x,.3);crackle(x,x+.3,.2);x+=1.111
gio(*sc(6),.04);a,b=sc(7);whoosh(a,2,.2);boom(a+.6,.35);cricket(*sc(8))
a,b=sc(8);x=a+.2
while x<b-.2: thud(x,.1,95);x+=.55
a,b=sc(9);x=a+.2
while x<b-.3: thud(x,.17,80);x+=1.43
a,b=sc(10);boom(a+(b-a)*.52,.55);whoosh(a+(b-a)*.5,.9,.3)
for i in range(5): thud(a+(b-a)*.54+i*.35,.12,240)
a,b=sc(11);x=a+.1
while x<b-.2: thud(x,.13,200);x+=1.047
crackle(*sc(12),.025);thud(sc(12)[0]+1.2,.22,130);tinh(sc(13)[0]+.9,79);tinh(sc(13)[0]+1.1,83);crackle(*sc(14),.06)
cricket(*sc(15));a,b=sc(16)
for i in range(3): tinh(a+(b-a)*i/3.4+.1,[69,71,76][i])
gio(*sc(17),.05);cricket(*sc(19));ma(sc(19)[0]+1.2,sc(19)[1],.025)
flute(sc(4)[0]+.2,71,3);flute(sc(6)[0]+.3,74,2.4);flute(sc(14)[0]+.3,67,2.6);flute(sc(18)[0]+.2,76,3)
