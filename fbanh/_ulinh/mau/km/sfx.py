def buoc(a,b,g=.16,dt=.5):
    x=a+.1
    while x<b-.1: thud(x,g,85);crackle(x,x+.09,.12);x+=dt
def tho(a,b,g=.03):
    global fx
    f=392+25*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*4.5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.4*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
buoc(*sc(1),.18,.52);tho(*sc(1),.022);cricket(*sc(1))
buoc(*sc(2),.2,.55);boom(sc(2)[0]+.4,.45);tho(*sc(2),.04)
boom(sc(3)[0]+.05,.55);noise(*sc(3),150,600,.05,.6);cricket(*sc(5));boom(sc(5)[0]+.1,.3)
cricket(*sc(6));tho(sc(6)[0]+1.2,sc(6)[1],.02);a,b=sc(7);whoosh(a+(b-a)*.4,2.4,.18)
a,b=sc(8)
for q in(.36,.63): add(mus,a+(b-a)*q,pl(74,'bell'),.13);thud(a+(b-a)*q+.1,.12,180)
crackle(*sc(9),.03);a,b=sc(10);buoc(a+1,b,.1,.42);add(mus,a+.4,pl(79,'bell'),.12)
crackle(*sc(11),.05);whoosh(sc(11)[0],.8,.16);a,b=sc(12)
for i,n in enumerate((70,74,77)): add(mus,a+(b-a)*(.3+.15*i),pl(n,'bell'),.13)
whoosh(sc(13)[0]+.1,2,.2);tho(*sc(15),.03);whoosh(sc(15)[0]+.4,2.4,.2);buoc(*sc(15),.12,.53)
a,b=sc(16);crackle(a+(b-a)*.45,a+(b-a)*.62,.3)
a,b=sc(17)
for i in range(5): add(mus,a+.28*i+.15,pl([67,70,72,74,77][i],'bell'),.12)
buoc(*sc(18),.09,.53);cricket(*sc(18))
a,b=sc(19);x=a+.1
while x<b-1: thud(x,.24,80);crackle(x,x+.1,.18);x+=.4
tho(a+.8,b,.04)
flute(sc(4)[0]+.2,70,3);flute(sc(7)[0]+.3,74,2.6);flute(sc(14)[0]+.2,72,2.6);flute(sc(18)[0]+.2,77,3)
