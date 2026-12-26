def tinh(at,n=76,g=.12): add(mus,at,pl(n,'bell'),g)
def lan(a,b,g=.16):
    x=a
    while x<b: thud(x,g,120);x+=.33
a,b=sc(1);whoosh(a+.15,1.1,.28);thud(a+(b-a)*.4,.3,90);lan(a+(b-a)*.47,b-.3,.2);cricket(a+(b-a)*.42,b)
a,b=sc(2);whoosh(a+(b-a)*.45,1.3,.2);tinh(a+(b-a)*.6,80);cricket(a,b)
a,b=sc(3);boom(a+.1,.4);whoosh(a+.4,2,.16)
crackle(*sc(6),.03);a,b=sc(7)
for q in(.02,.34,.6): whoosh(a+(b-a)*q,.7,.18)
a,b=sc(8);noise(a,b,900,6000,.07,.4);bub(a,b,16,.03)
a,b=sc(9);whoosh(a+.1,2,.24);tinh(a+(b-a)*.4,77);cricket(*sc(10));a,b=sc(10);whoosh(a+(b-a)*.4,1.4,.2);tinh(a+(b-a)*.6,82)
bub(*sc(11),14,.05);a,b=sc(12);crackle(a,b,.03)
for i in range(6): add(fx,a+.9+i*.28,pl(96+(i%3)*2,'bell'),.03)
a,b=sc(13);boom(a+(b-a)*.44,.65);whoosh(a+(b-a)*.4,.9,.3)
tinh(sc(14)[0]+.3,72);a,b=sc(15);x=a+.2
while x<b-.6: thud(x,.12,70);x+=.42
a,b=sc(16);boom(a+.2,.35);tinh(a+(b-a)*.52,77);tinh(a+(b-a)*.6,80)
a,b=sc(17);x=a+.1
while x<b-.2: thud(x,.11,140);x+=.314
cricket(*sc(19));a,b=sc(19);boom(a+(b-a)*.5,.3)
flute(sc(4)[0]+.2,72,3);flute(sc(5)[0]+.2,75,2);flute(sc(11)[0]+.2,77,3);flute(sc(15)[0]+.3,70,2.6);flute(sc(18)[0]+.2,75,3)
