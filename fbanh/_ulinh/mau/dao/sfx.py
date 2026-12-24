crackle(0,st[1],.07);boom(1.3,.4);boom(sc(2)[0]+2.6,.75);whoosh(sc(2)[0]+1.2,1.6,.2);whoosh(sc(3)[0],.8,.15);cricket(*sc(5))
x=sc(6)[0]+.1
while x<sc(6)[1]-.4: whoosh(x,.6,.3);x+=1.5
a,b=sc(7)
for i in range(3):add(mus,a+.35+i*.42,pl(sca[i+2]+12,'bell'),.12);whoosh(a+.3+i*.42,.4,.12)
for i in range(4):add(mus,a+(b-a)*.62+i*.2,pl(sca[i+2]+12,'bell'),.1)
x=sc(8)[0]+.5
while x<sc(8)[1]: thud(x,.10,900);x+=.8
a,b=sc(9);whoosh(a+(b-a)*.3,1.2,.3);boom(a+(b-a)*.6,.5)
x=sc(10)[0]
while x<sc(10)[1]-.6: boom(x,.28);boom(x+.28,.18);x+=1.1
crackle(*sc(12),.05);whoosh(sc(11)[0]+2,1.6,.2);whoosh(sc(13)[0]+.1,1.6,.25);noise(*sc(14),200,900,.05,.7)
flute(sc(4)[0]+.2,71,2.6);flute(sc(11)[0]+2.4,76,2.6);flute(sc(13)[0]+.3,74,2.8);flute(sc(14)[0]+.2,67,2.4);flute(sc(15)[0]+.5,71,3)
