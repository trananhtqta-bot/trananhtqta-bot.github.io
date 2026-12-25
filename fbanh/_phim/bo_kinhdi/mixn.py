import sys,re
src=open('mix.py').read();ep=sys.argv[1]
pre=src[:src.index('# --- hook')].replace("'meta1.json'",f"'meta{ep}.json'").replace("'voice1.wav'",f"'voice{ep}.wav'").replace("default_rng(13)",f"default_rng({ep}7)")
post=src[src.index('ir=rng.normal'):].replace("'mix1.wav'",f"'mix{ep}.wav'")
exec(pre)
C=json.load(open(f'cue{ep}.json'));ed=int(ep)
ton=[26,25,28,24][ed%4]
def knock(t0,g):
    for k in range(3):
        for r in(0,1.05):t=tt(.25);add(fx,t0+k*.24+r,(np.sin(P*(95*t+2*(1-np.exp(-30*t))))+.4*nz(.25,200,1400))*np.exp(-24*t),g)
def bang(t0,g):t=tt(1.2);add(fx,t0,nz(1.2,60,2600)*np.exp(-8*t),g);hit(t0,g)
def splash(t0,g):t=tt(1.1);add(fx,t0,nz(1.1,400,5000)*np.exp(-4*t)*np.minimum(1,t/.02),g)
def drip(t0,t1,g):
    p=t0+.2
    while p<t1:
        t=tt(.35);add(fx,p,np.sin(P*np.cumsum(900+1400*np.minimum(1,t/.05))/SR)*np.exp(-22*t),g);p+=.55+rng.random()*.6
def siren(t0,t1,g):t=tt(t1-t0);add(fx,t0,fade(np.sin(P*np.cumsum(760+240*np.sin(P*.8*t))/SR),.3,.6),g)
def jump(t0):swell(t0,.35,.3);hit(t0,1.6);scream(t0,.11);cum(t0,.028)
SOFT=[(57,60,64),(53,57,60),(48,52,55),(55,59,62)]
def soft(t0,t1):
    k=0
    while t0+k*2.2<t1:
        for n in SOFT[k%4]:t=tt(2.8);add(mu,t0+k*2.2,fade(np.sin(P*hz(n)*t)+.4*np.sin(P*hz(n+12)*t),.4,1.0),.10)
        for j,n in enumerate(SOFT[k%4]):t=tt(1.8);add(mu,t0+k*2.2+j*.5,np.sin(P*hz(n+12)*t)*np.exp(-2.6*t),.2)
        k+=1
n=len(l);mem=[i for i,c in enumerate(C) if 'soft' in c]
# nen tram doi cao do theo tung chang, chua cho cho canh song
i=0
while i<n:
    j=min(n-1,i+5);t0=max(0,a(i)-.4);t1=(a(j+1) if j+1<n else T)+.5
    if not any(i<=k<=j for k in mem):drone(t0,t1,ton+[0,2,-1,3,1][(i//6)%5],.32)
    i=j+1
for k in mem:soft(a(k)-.3,(a(k+1) if k+1<n else T))
MEL=[[81,80,81,76],[76,75,76,71,74,72,69],[69,0,68,69,64]]
for i,c in enumerate(C):
    nx=a(i+1) if i+1<n else T
    for tk in c.split():
        m_=re.match(r'([a-z]+)(\d*)(?:@([se]))?([+-][\d.]+)?$',tk);nm,k,at,off=m_[1],int(m_[2] or 0),m_[3],float(m_[4] or 0)
        s=(b(i)+.05 if at=='e' else a(i)-.1)+off
        if nm=='hit':hit(s,.6 if at!='e' else .85)
        elif nm=='title':x=b(i)+.35;swell(x,.35,.4);hit(x,1.2);scream(x,.05);box(x+.5,[81,80,81,76,0],.16)
        elif nm=='cum':cum(s,.022)
        elif nm=='heart':heart(s,k or 3,.45,.85)
        elif nm=='vio':vio(a(i)-.1,b(i)-a(i)+.6,[79,82,77,84][i%4],.032,.05)
        elif nm=='tick':tick(a(i)-.1,nx-.2,.13)
        elif nm=='ring':
            if ed in(4,):ring(s,k,.14)
            else:buzz(s,k,.2);[add(fx,s+z*.95,fade(np.sin(P*1320*tt(.4))*np.sin(P*20*tt(.4)),.02,.05),.07) for z in range(k)]
        elif nm=='swell':swell(s,.7,.35)
        elif nm=='jump':jump(s)
        elif nm=='box':box(s,MEL[i%3],.15,.4)
        elif nm=='bang':bang(s,.7)
        elif nm=='knock':knock(s,.7)
        elif nm=='creak':creak(s,1.1,.45)
        elif nm=='steps':[step(s+z*.42,.6) for z in range(4)]
        elif nm=='rip':add(fx,b(i)-.8,nz(.5,1500,9000)*np.hanning(int(.5*SR)),.5)
        elif nm=='scratch':[add(fx,a(i)+.4+z*.14,nz(.12,2500,7000)*np.hanning(int(.12*SR)),.13) for z in range(int((nx-a(i)-1)/.14))]
        elif nm=='scream':hit(s,1.0);scream(s,.055)
        elif nm=='rainin':rain(a(i)-.2,nx,.11);thun(a(i)+.5,.9) if i%2 else None
        elif nm=='scrape':t=tt(1.2);add(fx,s,fade(nz(1.2,90,900)*(.6+.4*np.sin(P*11*t)),.1,.3),.8)
        elif nm=='drip':drip(a(i),nx,.10)
        elif nm=='splash':splash(s,.4)
        elif nm=='tape':add(fx,a(i)-.1,fade(nz(nx-a(i),1800,6000),.1,.1),.05)
        elif nm=='water':add(fx,a(i)-.2,fade(nz(nx-a(i)+.4,200,900),.3,.4),.12)
        elif nm=='engine':t=tt(nx-a(i)+.4);f=60+70*(t/t[-1])**2;add(fx,a(i)-.1,sosfilt(butter(2,[60,900],'band',fs=SR,output='sos'),np.sign(np.sin(P*np.cumsum(f)/SR)))*(t/t[-1])**1.5,.5)
        elif nm=='brake':t=tt(.5);add(fx,s,fade(np.sin(P*np.cumsum(2300-500*t+60*np.sin(P*37*t))/SR),.02,.05),.16)
        elif nm=='siren':siren(a(i)-.1,nx+1.0,.07)
        elif nm=='click':t=tt(.05);add(fx,s+.05,rng.normal(size=len(t))*np.exp(-90*t),.7)
        elif nm=='end':
            hit(s,.5);S=l[i]['s'];d=b(i)-a(i)
            for w,g in(('Một,',.5),('Hai,',.7)):
                if w in S:hit(a(i)+d*S.index(w)/len(S),g)
            box(b(i)+.2,[81,80,81,76,79,77],.17,.38)
        elif nm=='soft':pass
        else:print('??',tk)
if ed==4: buzz(b(17)-.1,2,.18)
exec(post)
