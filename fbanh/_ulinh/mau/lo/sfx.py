def trong(at,g=.3): boom(at,g);add(fx,at,pl(52,'bell')*.6+pl(59,'bell')*.3,g*.4)
cricket(*sc(1));x=sc(1)[0]+.3
while x<sc(1)[1]-.3: thud(x,.16,80);noise(x,x+.3,2500,7000,.02,.1);x+=.78
boom(sc(2)[0]+.05,.55);noise(*sc(2),2500,7000,.012,.5);whoosh(sc(3)[0]+.1,1.8,.24);cricket(*sc(5));boom(sc(5)[0]+.3,.35)
a,b=sc(6);crackle(a,b,.03)
for i in range(3): thud(a+(i+.5)*(b-a)/3,.22,90)
a,b=sc(7);x=a+.1
while x<b-.3: trong(x,.3);trong(x+.42,.16);x+=.95
trong(sc(8)[0]+.4,.3);trong(sc(8)[0]+1.6,.36);whoosh(sc(8)[0]+(sc(8)[1]-sc(8)[0])*.45,1.6,.2)
thud(sc(9)[0]+(sc(9)[1]-sc(9)[0])*.6,.35,100);boom(sc(10)[0]+.05,.5);noise(*sc(11),900,5000,.03,.5);boom(sc(11)[0]+1.35,.7)
whoosh(sc(12)[0]+.2,2.4,.26);cricket(*sc(13));noise(*sc(13),2500,7000,.012,.5);noise(*sc(14),300,2000,.02,.6);whoosh(sc(15)[0]+2,1.8,.22);whoosh(sc(16)[0]+2,2.2,.2);cricket(*sc(17));whoosh(sc(17)[0]+.2,1,.18)
flute(sc(4)[0]+.2,71,2.6);flute(sc(5)[0]+.5,76,2.4);flute(sc(14)[0]+.3,74,2.8);flute(sc(15)[0]+2.4,79,2.6);flute(sc(16)[0]+.5,71,2.6);flute(sc(17)[0]+.6,74,3)
