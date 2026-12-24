def song(a,b,g=.05):
    x=a
    while x<b-1: whoosh(x,3.2,g);x+=2.6
for k in (1,4,6,7,8,17,18): song(*sc(k),.13)
crackle(*sc(1),.03);boom(sc(2)[0]+.05,.35);crackle(*sc(2),.03);boom(sc(3)[0]+.05,.55);noise(*sc(3),60,300,.09,.6);bub(*sc(3),14)
bub(*sc(5),24);boom(sc(5)[1]-1.1,.5)
a,b=sc(8)
noise(a+.5,b-.4,900,4200,.022,.4);bub(a+.5,b,12,.04)
a,b=sc(9)
for i in range(9): thud(a+.4+i*(b-a-.6)/9,.16,130)
whoosh(sc(10)[0]+.3,2.6,.22);boom(sc(10)[0]+.3,.35);boom(sc(11)[0]+.05,.4);crackle(*sc(11),.03)
whoosh(sc(12)[0]+.3,2.4,.16);bub(*sc(13),26)
for i in range(4): add(mus,sc(13)[0]+.3+i*.4,pl(sca[i+2]+12,'bell'),.09)
noise(*sc(14),200,1800,.1,.4);boom(sc(14)[0]+1.12,.7);song(*sc(14),.25);noise(*sc(15),150,1200,.08,.4);boom(sc(15)[0]+1,.5);bub(*sc(15),18);song(*sc(16),.12)
flute(sc(4)[0]+.2,77,2.8);flute(sc(7)[0]+.2,72,2.4);flute(sc(12)[0]+.6,80,3);flute(sc(16)[0]+.6,75,2.8);flute(sc(17)[0]+.2,72,2.6);flute(sc(18)[0]+.4,77,3)
