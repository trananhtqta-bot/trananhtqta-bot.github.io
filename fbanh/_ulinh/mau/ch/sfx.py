crackle(0,sc(1)[1],.05);whoosh(.4,1.8,.2);whoosh(1.9,1.6,.15)
a,b=sc(2);x=a+.1
while x<b-.3: noise(x,x+.34,1800,6500,.028,.12);x+=.6
boom(sc(3)[0]+.05,.55);noise(*sc(3),250,1000,.05,.6)
crackle(*sc(5),.04);whoosh(sc(5)[0]+1.6,2,.16)
a,b=sc(6)
for i in range(9): add(mus,a+.75+i*(b-a)*.066,pl(sca[i%7]+12,'bell'),.09)
thud(a+(b-a)*.85,.3,150);cricket(*sc(7));boom(sc(7)[0]+1.2,.35);cricket(*sc(8));whoosh(sc(8)[0]+.2,1.2,.16)
a,b=sc(9)
for i in range(7): whoosh(a+i*(b-a)/7,.6,.1)
a,b=sc(10)
for i in range(20): thud(a+.35+i*(b-a)*.034,.1,320)
for i in range(5): boom(sc(11)[0]+.2+i*.13,.16)
x=sc(12)[0]+.2
while x<sc(12)[1]-.2: thud(x,.13,90);x+=.43
boom(sc(13)[0]+.05,.6);cricket(*sc(13));boom(sc(14)[0]+.05,.3);noise(*sc(14),200,900,.05,.5)
whoosh(sc(15)[0]+.5,2.2,.28);boom(sc(15)[0]+1.8,.6);whoosh(sc(16)[0]+2,2,.2);boom(sc(16)[0]+1.2,.3);cricket(*sc(18))
flute(sc(4)[0]+.2,74,2.6);flute(sc(8)[0]+.6,70,2);flute(sc(16)[0]+2.6,79,2.4);flute(sc(17)[0]+.4,77,3);flute(sc(18)[0]+.3,74,2.8)
