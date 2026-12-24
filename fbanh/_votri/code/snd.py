import json,numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
from math import gcd
R=44100
F=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x);tt=lambda d:np.arange(int(d*R))/R;M=lambda m:440*2**((m-69)/12)
PENT=[0,2,4,7,9]
CH=[[(48,[64,67,72,76]),(45,[64,69,72,76]),(41,[65,69,72,77]),(43,[62,67,71,74])],[(45,[64,69,72,76]),(41,[65,69,72,77]),(48,[64,67,72,76]),(43,[62,67,71,74])],[(48,[64,67,72,76]),(40,[64,67,71,76]),(41,[65,69,72,76]),(43,[65,67,71,74])],[(41,[65,69,72,76]),(43,[62,67,71,74]),(40,[64,67,71,76]),(45,[64,69,72,76])]]
PT=[[0,None,2,1,3,None,2,None,1,2,None,3,2,None,1,None],[0,2,None,3,None,2,1,None,0,None,3,2,None,1,2,None],[3,None,None,2,1,None,2,None,3,None,1,None,2,None,None,0],[0,1,2,3,None,2,None,1,0,1,2,3,None,None,2,None]]
def mar(m,d=.9):
    x=tt(d);f=M(m);return(np.sin(2*np.pi*f*x)*np.exp(-x*6)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*18))*np.minimum(1,x*400)
def epi(m,d=1.2):
    x=tt(d);f=M(m);return np.sin(2*np.pi*f*x+1.1*np.exp(-x*6)*np.sin(4*np.pi*f*x))*np.exp(-x*3.2)*np.minimum(1,x*250)*.8
def plk(m,d=1.):
    x=tt(d);f=M(m);return sum(np.sin(2*np.pi*f*h*x)/h**1.3*np.exp(-x*(3+h*2.2))for h in range(1,6))*np.minimum(1,x*500)*.75
def bel(m,d=1.4):
    x=tt(d);f=M(m);return(np.sin(2*np.pi*f*x)*np.exp(-x*3)+.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*7))*np.minimum(1,x*500)*.8
def pop(f,d=.16,up=1.6):
    x=tt(d);return np.sin(2*np.pi*np.cumsum(f*(1+(up-1)*x/d))/R)*np.exp(-x*22)*np.minimum(1,x*500)
SQ={'da':210,'gach':230,'dua':260,'xu':900,'nap':820,'cucao':760,'xucxac':640,'dalanh':880,'len':150,'bao':170,'xoi':165,'giay':180,'tay':190}
def mix(d,out):
    no=d['no'];rs=np.random.RandomState(no);T=d['T'];N=int(T*R);T0=d['T0'];v=np.zeros(N);fx=np.zeros((N,2));mu=np.zeros((N,2));cache={}
    def add(B,x,at,g,pan=0):
        i=int(at*R)
        if i<0 or i>=N:return
        x=x[:N-i];B[i:i+len(x),0]+=x*g*(1-max(0,pan));B[i:i+len(x),1]+=x*g*(1+min(0,pan))
    def C(k,f):
        if k not in cache:cache[k]=f()
        return cache[k]
    for l in d['L']:
        w,sr=sf.read(l['f']);q=gcd(R,sr);w=resample_poly(w,R//q,sr//q);i=int(l['s']*R);w=w[:max(0,N-i)];v[i:i+len(w)]+=w
    ty=d['type'];key=no%5-2;pen=lambda n:60+key+12*(n//5)+PENT[n%5]
    def tok(f,g):
        def mk():
            z=tt(.14);return np.sin(2*np.pi*f*z)*np.exp(-z*36)+.3*F(rs.randn(len(z)),500,3000)*np.exp(-z*120)
        return C(('t',f),mk)*g
    P=[SQ.get(c,300+(sum(map(ord,c))%8)*45)for c in d['ch']]
    if ty in('race','elim'):
        for t,i,imp,x,_ in d['ev']:add(fx,tok(P[i],min(1,imp/900)**.6),T0+t,.12,(x-540)/900)
        if ty=='race':
            for t,j in d['bump']:add(fx,C(('b',j%3),lambda:pop(480+90*(j%3),.22,2.1)),T0+t,.09)
            for j in range(5):add(fx,pop(M(72+key+PENT[j]),.2,1.5),.35+j*.42,.12,(j-2)*.2)
            x=tt(.3);add(fx,F(rs.randn(len(x)),600,4000)*np.sin(np.pi*x/.3),T0-.05,.10)
        else:
            for j,(i,k)in enumerate(d['out']):
                x=tt(.5);add(fx,np.sin(2*np.pi*np.cumsum(620*np.exp(-x*2.4))/R)*np.exp(-x*5)*np.minimum(1,x*200),k/30,.11)
    elif ty=='esc':
        for n,(t,c,imp,x,_)in enumerate(d['ev']):add(fx,C(('n',n%4,c),lambda:mar(pen(c*2+n%4)+12,.6)),t,.085,(x-540)/900)
        for c,k in d['brk']:
            x=tt(.35);add(fx,F(rs.randn(len(x)),1500,9000)*np.exp(-x*13),k/30,.13);[add(fx,bel(pen(c+j*2)+12,.9),k/30+j*.06,.07)for j in range(3)]
    elif ty=='mul':
        for t,n,_,x,_2 in d['ev']:m=min(14,int(n/12));add(fx,C(('m',m,n%3),lambda:pop(M(pen(m+n%3)+12),.13,1.35)),t,.10 if n<40 else .05,(x-540)/900)
    elif ty=='grow':
        for t,n,_,x,_2 in d['ev']:m=min(17,n//4);add(fx,C(('g',m),lambda:mar(pen(m)+7,.5)),t,.085,(x-540)/900)
    elif ty=='pour':
        f=SQ.get(d['ch'][0],380)
        for n,(t,_,imp,x,_2)in enumerate(d['ev']):add(fx,tok(f*(1+.08*(n%5)),min(1,imp/1100)**.7),t,.075,(x-540)/900)
    elif ty=='plinko':
        for q in d['drops']:
            for n,(t,_,imp,x,_2)in enumerate(q['ev']):add(fx,mar(pen(9-min(9,n))+12,.6),q['t']+t,.09,(x-540)/900)
            add(fx,pop(330,.25,.6),q['t']+q['land']/30,.14)
    w=d['wt']
    if ty in('race','elim','mul','grow','pour','esc','plinko'):
        for k,m in enumerate((0,4,7,12)):add(fx,(mar,bel)[no%2](72+key+m,1.2),w+.05+k*.09,.09)
    if ty in('race','elim')and no%2:
        x=tt(.7);f=233*(1-.18*np.maximum(0,x-.25));add(fx,F(np.sign(np.sin(2*np.pi*np.cumsum(f+5*np.sin(38*x))/R)),250,1800)*np.minimum(1,x*30)*np.minimum(1,(.7-x)*9),w+1.05,.05)
    ins=(mar,epi,plk,bel)[no%4];ch=CH[(no//2)%4];pat=PT[(no//3)%4];b=60/[96,104,88,100,92][no%5]
    for k in range(int(T/(b/2))+1):
        t=k*b/2
        if t>T-1.3:break
        root,c=ch[(k//8)%4];p=pat[k%16]
        if p is not None:o=12 if(k//32)%2 and k%16==4 else 0;add(mu,C(('i',c[p]+o),lambda:ins(c[p]+key+o)),t+(.03 if k%2 else 0),.052,.35 if k%2 else -.3)
        if k%4==0 or k%8==6:
            def bs():
                x=tt(.6);f=M(root+key);return(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*5)*np.minimum(1,x*200)
            add(mu,C(('r',root),bs),t,.10)
        if k%2:
            def hh():x=tt(.05);return F(rs.randn(len(x)),5000,11000)*np.exp(-x*90)
            add(mu,C('h',hh),t,.015)
    ir=rs.randn(int(.8*R),2)*np.exp(-np.arange(int(.8*R))/R*7)[:,None];ir/=np.sqrt((ir**2).sum(0));mu+=.22*np.stack([fftconvolve(mu[:,c],ir[:,c])[:N]for c in(0,1)],1)
    cs=np.cumsum(np.pad(np.abs(v),(2500,2500)));e=(cs[5000:]-cs[:-5000])/5000;e=np.pad(e,(0,N-len(e)),'edge')[:N];duck=1-.45*np.clip(e/.03,0,1)
    o=v[:,None]*1.3+fx*(.55+.45*duck[:,None])+mu*duck[:,None]*.85;k=int(.4*R);o[-k:]*=np.linspace(1,0,k)[:,None]
    rms=np.sqrt((v[np.abs(v)>.01]**2).mean());o*=.225/(rms*1.3);sf.write(out,np.clip(np.tanh(o*1.02),-.98,.98),R)
if __name__=='__main__':
    for n in sys.argv[1:]:mix(json.load(open(f'ep/{int(n):03d}.json')),f'ep/{int(n):03d}.wav')
