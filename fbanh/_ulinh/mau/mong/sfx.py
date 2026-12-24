crackle(0,st[1],.03);whoosh(.6,2,.22);boom(sc(2)[0]+.2,.4);noise(*sc(3),250,1100,.06,.5);boom(sc(4)[0]+.05,.55)
a,b=sc(7);x=a+.72
while x<b: thud(x,.3,95);x+=1.15
crackle(*sc(6),.05);whoosh(sc(9)[0]+.8,1.6,.2);boom(sc(12)[0]+1.6,.35);whoosh(sc(12)[0]+1.5,1.6,.2);noise(*sc(13),500,3000,.03,.6);boom(sc(14)[0]+2.1,.45);cricket(*sc(16));cricket(*sc(17));crackle(*sc(11),.04)
a,b=sc(11)
for i,n in enumerate([67,70,72,70,74,72,67]): 
    if a+.1+i*.62<b-.4: flute(a+.1+i*.62,n,.85,1,.035)
flute(sc(5)[0]+.2,74,2.6);flute(sc(9)[0]+.8,79,2.2);flute(sc(12)[0]+2.4,77,2.2);flute(sc(16)[0]+.2,70,2.6);flute(sc(17)[0]+.2,74,3.4)
