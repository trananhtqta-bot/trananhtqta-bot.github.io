for k in (1,2,3,4,8,12,13): crackle(*sc(k),.09)
crackle(*sc(6),.04);crackle(*sc(17),.07);noise(*sc(2),120,700,.06,.4);whoosh(sc(2)[0]+.2,1.1,.28);boom(sc(2)[0]+(sc(2)[1]-sc(2)[0])*.55,.6);boom(sc(3)[0]+.05,.4)
a,b=sc(6);x=a+.2
while x<b-.2: add(mus,x,pl(55,'string'),.16);thud(x,.13,220);noise(x+.22,x+.36,4000,9000,.03,.05);x+=.45
whoosh(sc(7)[0]+.7,2,.25);whoosh(sc(7)[0]+3,2.2,.2)
a,b=sc(9);x=a+(b-a)*.45
while x<b: thud(x,.12,150);x+=.11
a,b=sc(10);x=a
while x<b-.1: thud(x,.2,100);noise(x+.1,x+.22,4000,9000,.03,.04);x+=.2
boom(sc(11)[0]+.1,.8);whoosh(sc(11)[0],1.4,.3)
for k in (12,13):
    a,b=sc(k);x=a+.1
    while x<b-.2: boom(x,.3);thud(x+.3,.2,130);x+=.6
whoosh(sc(13)[0]+(sc(13)[1]-sc(13)[0])*.42,1,.35);whoosh(sc(14)[0]+.8,2.4,.24);cricket(*sc(15));boom(sc(16)[0]+(sc(16)[1]-sc(16)[0])*.57,.4)
flute(sc(4)[0]+.2,74,2.6);flute(sc(5)[0]+.3,79,2.6);flute(sc(14)[0]+1,77,2.4);flute(sc(15)[0]+.3,72,2.8);flute(sc(17)[0]+.4,74,2.8)
