import sys;ep=sys.argv[1]
import numpy as np,soundfile as sf,json
from scipy.signal import fftconvolve,butter,sosfilt
SR=44100;m=json.load(open(f'meta{ep}.json'));T=m['T'];l=m['lines'];N=int(T*SR);v,_=sf.read(f'voice{ep}.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N]
rng=np.random.default_rng(3);mu=np.zeros(N);fx=np.zeros(N);a=lambda i:l[i]['a'];b=lambda i:l[i]['b']
tt=lambda d:np.arange(int(d*SR))/SR
def add(B,t,x,g):
    p=int(max(t,0)*SR);x=x[:max(0,N-p)];B[p:p+len(x)]+=x*g
hz=lambda n:440*2**((n-69)/12)
def piano(n,d=2.2):
    f=hz(n);t=tt(d);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-(1.4+.9*k)*t)/k**1.3 for k in range(1,7))*np.minimum(1,t/.005)
def pad(n,d):
    f=hz(n);t=tt(d);x=sum(np.sin(2*np.pi*f*k*(1+q)*t+k)/k**1.7 for k in range(1,6) for q in(-.003,0,.0035));return x*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.7)/3
def stac(n,d=.24):
    f=hz(n);t=tt(d);return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))*np.exp(-13*t)*np.minimum(1,t/.006)
def drum(f=62): t=tt(.9);return np.sin(2*np.pi*(f*t+18*(1-np.exp(-14*t))/14*2))*np.exp(-5*t)
def hit(): t=tt(2.6);return drum(48)[:0] if 0 else np.sin(2*np.pi*(44*t+3*(1-np.exp(-9*t))))*np.exp(-2.2*t)+.35*rng.normal(size=len(t))*np.exp(-12*t)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.normal(size=int(d*SR)))
def swell(d): t=tt(d);return noise(d,500,6000)*(t/d)**3
def bell(f=1400,d=1.6): t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-(3+2*k)*t)/k for k in(1,2.76,5.4))
CH=dict(Am=[57,60,64],F=[53,57,60],C=[60,64,67],G=[55,59,62],Em=[52,55,59],Dm=[50,53,57],E=[52,56,59])
def song(t0,t1,seq,bar,arp=.3,pd=.12,low=.25,mel=None):
    k=0
    while t0+k*bar<t1-.2:
        c=CH[seq[k%len(seq)]];s=t0+k*bar;d=min(bar+.7,t1-s+.5)
        if pd:[add(mu,s,pad(n,d),pd) for n in c]; add(mu,s,pad(c[0]-12,d),pd*1.2)
        if arp:
            for j,q in enumerate([0,1,2,3,2,1,2,3]):
                if s+j*bar/8<t1: add(mu,s+j*bar/8,piano((c+[c[0]+12])[q]+12),arp*(.8+.2*(j%4==0)))
        if low: add(mu,s,piano(c[0]-12,3),low)
        if mel and s<t1: add(mu,s+bar/2,piano(mel[k%len(mel)],2.6),.32)
        k+=1
def pulse(t0,t1,seq,bpm,g=.2,dr=.5):
    q=60/bpm/2;k=0
    while t0+k*q<t1:
        c=CH[seq[(k//8)%len(seq)]];add(mu,t0+k*q,stac(c[[0,0,2,0,1,0,2,0][k%8]]-12),g)
        if dr and k%4==0:add(mu,t0+k*q,drum(),dr)
        k+=1

def rn(t0,t1,g): t=tt(t1-t0);add(fx,t0,noise(t1-t0,900,9000)[:len(t)]*np.minimum(1,np.minimum(t/.3,(t1-t0-t)/.3)),g)
def thunder(t0,g): t=tt(2.4);add(fx,t0,noise(2.4,30,220)*np.exp(-1.6*t)*np.minimum(1,t/.05),g)
H=lambda t0,g=.5:add(fx,t0,hit(),g)
def wh(t0,g=.35): add(fx,t0,noise(.4,300,2500)*np.hanning(int(.4*SR)),g)
def ring(t0,n=2):
    for k in range(n):
        for z in range(8): q=tt(.045);add(fx,t0+k*.6+z*.045,np.sin(2*np.pi*(1000+250*(z%2))*q)*np.hanning(len(q)),.1)
def murmur(t0,t1,g): t=tt(t1-t0);add(fx,t0,noise(t1-t0,250,1000)[:len(t)]*np.minimum(1,np.minimum(t/.4,(t1-t0-t)/.4)),g)
def sting(t0,n=(45,46,57)): [add(mu,t0,pad(k,2.6),.22) for k in n]
def heart(t0,k):
    for z in range(k):
        for o in(0,.22): q=tt(.3);add(fx,t0+z*.95+o,np.sin(2*np.pi*52*q)*np.exp(-14*q),.5)
def horn(t0,d,g):
    t=tt(d);x=sum(np.sin(2*np.pi*f*q*t)/q for f in(311,392) for q in range(1,7));add(fx,t0,x*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.08)*(.35+.65*t/d),g)
MU=json.load(open(f'mus{ep}.json'));n0=len(l)
SG=dict(s=(['Am','F','Dm','E'],3.1,.2,.11,.22,[76,72,74,71]),w=(['C','G','Am','F'],2.8,.22,.1,.22,[79,83,81,84]),h=(['F','G','C','Am'],2.3,.28,.12,.28,[84,83,88,81]))
i=0;sd=int(ep)
while i<n0-1:
    j=i
    while j+1<n0-1 and MU[j+1][0]==MU[i][0]:j+=1
    k,t0,t1=MU[i][0],max(0,a(i)-.1),a(j+1)-.15
    if k=='t':pulse(t0,t1,[['Am','F','Dm','E'],['Dm','Am','F','E'],['Am','C','F','E']][(sd+i)%3],[100,108,96][(sd+i)%3],.16,.3)
    elif k=='d':pulse(t0,t1,['Am','Dm','F','E'],80,.1,.14);[add(mu,t0,pad(q,t1-t0+.4),.1) for q in (45,57)]
    elif k=='q':add(mu,t0,pad(57,t1-t0+.3),.06)
    elif k in SG:
        q=SG[k];r=(sd+i)%2;song(t0,t1,q[0][r*2:]+q[0][:r*2],*q[1:])
    i=j+1
def fxs(i,tok):
    c,_,p=tok.partition('@');L0,L1=max(0,a(i)-.12),(a(i+1)-.12 if i+1<n0 else T)
    t=L0 if not p else (b(i)+float(p[1:] or 0)+.03 if p[0]=='e' else L0+float(p));d=L1-L0;R=lambda x,g:add(fx,L0,x[:int(d*SR)]*np.minimum(1,np.minimum(tt(d)[:len(x)]/.25,np.maximum(0,(d-tt(d)[:len(x)]))/.25)),g)
    if c=='H':H(t,.55)
    elif c=='G':
        x=rng.normal(size=int(.12*SR))*np.exp(-50*tt(.12));add(fx,t,x,.6)
        for z in range(14):f=2200+rng.random()*4200;q=tt(.5);add(fx,t+rng.random()*.28,np.sin(2*np.pi*f*q)*np.exp(-(9+rng.random()*9)*q),.09)
    elif c=='M':murmur(L0,L1,.08)
    elif c=='V':
        for z in range(2):q=tt(.4);add(fx,t+z*.6,np.sin(2*np.pi*155*q)*(np.sin(2*np.pi*28*q)>0)*.8,.25)
    elif c=='D':q=tt(.09);add(fx,t,np.sin(2*np.pi*900*q)*np.hanning(len(q)),.2);add(fx,t+.11,np.sin(2*np.pi*620*q)*np.hanning(len(q)),.2)
    elif c=='B':add(fx,t,bell(1318),.25)
    elif c=='C':q=tt(.05);add(fx,t,rng.normal(size=len(q))*np.exp(-90*q),.6);add(fx,t+.09,rng.normal(size=len(q))*np.exp(-70*q),.4)
    elif c=='T':thunder(t,1.2)
    elif c=='R':R(noise(d,900,9000),.11)
    elif c=='N':ring(t,1)
    elif c=='Q':
        for z in np.arange(0,max(.5,d-.4),.9):
            for o in(0,.22):q=tt(.3);add(fx,L0+z+o,np.sin(2*np.pi*52*q)*np.exp(-14*q),.45)
    elif c=='K':
        for z in(0,.13):q=tt(.12);add(fx,t+z,(rng.normal(size=len(q))*.5+np.sin(2*np.pi*210*q))*np.exp(-40*q),.5)
    elif c=='P':wh(t,.4)
    elif c=='S':q=tt(d);R(np.sin(2*np.pi*np.cumsum(np.where((q*1.6)%1<.5,740,560))/SR)*.6,.16)
    elif c=='F':
        R(noise(d,80,900),.22)
        for z in range(int(d*9)):q=tt(.04);add(fx,L0+rng.random()*d,rng.normal(size=len(q))*np.exp(-120*q),.3)
    elif c=='X':q=tt(d);R(sum(np.sin(2*np.pi*(92+5*np.sin(5*q))*z*q)/z for z in range(1,7))*(.7+.3*np.sin(2*np.pi*23*q)),.16)
    elif c=='W':
        for z in range(9):add(fx,t+z*.13,noise(.1,2500,8000)*np.hanning(int(.1*SR)),.16)
    elif c=='L':q=tt(.6);add(fx,t,np.sin(2*np.pi*(700*q-480*q*q))*np.exp(-3*q),.2)
    elif c=='Y':
        q=tt(1.1);x=sum(np.sin(2*np.pi*f*z*q)/z for f in(311,392) for z in range(1,7))*np.minimum(1,q/.05)*np.minimum(1,(1.1-q)/.08);add(fx,t-.5,x,.12);add(fx,t-.6,swell(1.5),.6);H(t+.9,1.0)
H(0,.5);sting(.05)
for i,(k,f) in enumerate(MU):
    for tok in f.split():fxs(i,tok)
n=len(l);pulse(a(n-1)-.2,T-.5,['Am','E'],92,.13,.45);H(a(n-1)+.9,.3);H(a(n-1)+2,.35);add(fx,b(n-1),bell(880),.2)
ir=rng.normal(size=int(1.6*SR))*np.exp(-3.6*tt(1.6));ir/=np.sqrt((ir**2).sum());mu=mu+.35*fftconvolve(mu,ir)[:N]
e=np.convolve(np.abs(v),np.ones(8820)/8820,'same');duck=1-.62*np.clip(e/.06,0,1)
mu*=.16/np.sqrt((mu**2).mean()+1e-9)*.62
# giong noi: tieng vang nhe cho loi trong dau
vr=v+.07*fftconvolve(v,ir)[:N]
X=vr+mu*duck+fx*.42*(1-.45*np.clip(e/.06,0,1));X[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR));X/=max(1,np.abs(X).max()/1.4);sf.write(f'mix{ep}.wav',np.tanh(X*.9),SR)
