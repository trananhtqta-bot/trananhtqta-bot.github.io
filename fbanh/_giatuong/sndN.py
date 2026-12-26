import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from math import gcd
D=sys.argv[1];R=44100;M=json.load(open(D+'/meta.json'));T=M['T'];N=int(T*R);E=M['EV'];rs=np.random.RandomState(7)
def F(x,a,b=None,k='band'):return sosfilt(butter(2,[a,b] if k=='band' else a,k,fs=R,output='sos'),x)
v,sr=sf.read(D+'/voice.wav');q=gcd(R,sr);v=resample_poly(v,R//q,sr//q);v=np.pad(v,(0,max(0,N-len(v))))[:N]
fx=np.zeros((N,2));tt=lambda d:np.arange(int(d*R))/R;S=np.sin;P=2*np.pi
def add(x,at,g,pan=0):
    i=int(at*R)
    if i>=N or i<0:return
    x=x[:N-i];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
nz=lambda x:rs.randn(len(x))
def thump(a,g=.3,f=48):
    x=tt(.4);add(S(P*(f*x+4*(1-np.exp(-x*30))))*np.exp(-x*12),a,g)
def bell(a,f,g=.05,d=3,pan=0):
    x=tt(1.6);add(sum(S(P*f*h*x)*w*np.exp(-x*(d+h)) for h,w in((1,1),(2.01,.4),(3.9,.18)))*np.minimum(1,x*300),a,g,pan)
def press(a):
    x=tt(.12);add(F(nz(x),900,4500)*np.exp(-x*60),a,.35);thump(a,.5,70);thump(a+.12,.15,90)
def cash(a):
    x=tt(.08);add(F(nz(x),2500,8000)*np.exp(-x*60),a,.14);[bell(a+.07+i*.05,f,.045,4,(-1)**i*.3) for i,f in enumerate((1568,2093,2637))]
def pop(a):
    x=tt(.12);add(S(P*(420*x+2400*x*x))*np.exp(-x*32),a,.2)
def horn(a):
    for o in(0,.28):
        x=tt(.2);add(F(np.sign(S(P*415*x))+np.sign(S(P*523*x)),300,2400)*np.minimum(1,x*80)*np.minimum(1,(.2-x)*60),a+o,.07)
def whoosh(a):
    x=tt(.6);n=nz(x);y=np.zeros(len(x));y=F(n,300,1200)*(1-x/.6)+F(n,1200,4500)*(x/.6);add(y*S(np.pi*x/.6)**2,a,.09)
def boom(a):
    x=tt(1.4);add(S(P*(42*x+6*(1-np.exp(-x*12))))*np.exp(-x*3.2),a,.38)
def tick(a):
    x=tt(.05);add(F(nz(x),1800,5000)*np.exp(-x*110),a,.16);add(S(P*1250*x)*np.exp(-x*90),a,.04)
def chime(a):[bell(a+i*.09,f,.06,1.6,(-1)**i*.35) for i,f in enumerate((784,988,1175,1568,1976))]
def step(a):
    x=tt(.08);add(F(nz(x),200,1400)*np.exp(-x*55),a,.12)
def paper(a):
    x=tt(.5);e=np.abs(F(nz(x),6,30))*3;add(F(nz(x),1800,8000)*np.minimum(1,e)*S(np.pi*x/.5),a,.12)
def ball(a):
    x=tt(.2);add(S(P*(150*x+4*(1-np.exp(-x*50))))*np.exp(-x*26),a,.22,-.1);add(S(P*(150*x))*np.exp(-x*20),a+.13,.04,.5)
def musicbox(a):[bell(a+i*.30,f,.035,3.2,.3) for i,f in enumerate((1319,1175,1319,988,1047,880,1047,831))]
def whisper(a):
    for i in range(4):
        x=tt(.32);add(F(nz(x),1500+300*(i%2),5200)*S(np.pi*x/.32)**2,a+i*.42,.06,(-1)**i*.7)
def creak(a):
    x=tt(1.2);add(F(np.sign(S(P*np.cumsum(55+60*x+18*S(8*x))/R)),600,2400)*S(np.pi*x/1.2),a,.03,.3)
def slam(a):
    x=tt(.5);add(F(nz(x),60,1500)*np.exp(-x*18),a,.6);thump(a,.75,60);add(F(nz(x),80,700)*np.exp(-x*9),a+.12,.10,-.4)
def low(a):
    x=tt(2.4);add((S(P*55*x)+S(P*58.3*x)+.5*S(P*82*x))*S(np.pi*x/2.4)**2,a,.08)
def clap(a):
    for i in range(34):
        x=tt(.05);add(F(nz(x),900,3800)*np.exp(-x*90),a+rs.rand()*1.5,.07*(.5+rs.rand()*.6),rs.rand()*1.4-.7)
def knock(a):
    for o in(0,.26,.52):
        x=tt(.2);add((S(P*165*x)+.6*S(P*310*x))*np.exp(-x*38)+F(nz(x),200,1800)*np.exp(-x*90)*.5,a+o,.3)
def ding(a):bell(a,1318,.09,1.3);bell(a+.32,1046,.09,1.3)
def splash(a):
    x=tt(.7);add(F(nz(x),700,5000)*np.minimum(1,x*60)*np.exp(-x*7),a,.08)
def crowd(a):
    x=tt(3.2);n=F(nz(x),250,1100);e=np.abs(F(nz(x),3,9))*4;add(n*np.minimum(1.5,e)*S(np.pi*x/3.2),a,.05)
def bellr(a):bell(a,1047,.05,2.2);bell(a+.12,1568,.05,2.2)
def noise(a):
    x=tt(.55);add(F(nz(x),900,5200)*(np.abs(F(nz(x),4,22))*3)*S(np.pi*x/.55),a,.10)
def hum(a):
    x=tt(1.8);add((S(P*100*x)+.5*S(P*200*x)+F(nz(x),2000,5000)*.25)*S(np.pi*x/1.8),a,.035)
def key(a):
    x=tt(.04);add(F(nz(x),1500,6000)*np.exp(-x*130),a,.13)
def glitch(a):
    for i in range(5):
        x=tt(.05);add(np.sign(S(P*(180+rs.rand()*900)*x))*np.exp(-x*20),a+i*.06,.035,rs.rand()*1.2-.6)
def laugh(a):[bell(a+i*.13,f,.03,5,(-1)**i*.5) for i,f in enumerate((1760,2093,1760,2349,1976,2637))]
fn=dict(bellr=bellr,noise=noise,hum=hum,key=key,glitch=glitch,laugh=laugh,clap=clap,knock=knock,ding=ding,splash=splash,crowd=crowd,press=press,cash=cash,pop=pop,horn=horn,whoosh=whoosh,boom=boom,tick=tick,chime=chime,step=step,paper=paper,ball=ball,musicbox=musicbox,whisper=whisper,creak=creak,slam=slam,low=low,thump=lambda a:thump(a,.42),thumpl=lambda a:(thump(a,.32),thump(a+.26,.2)))
for k,l in E.items():
    for a in l:fn[k](a)
if M['RAIN']:
    r=np.stack([F(nz(np.zeros(N)),500,7000)for _ in range(2)],1);r/=r.std();lv=np.zeros(N)
    for a,b,g in M['RAIN']:lv[int(a*R):int(b*R)]=g
    lv=np.convolve(np.pad(lv,2000,'edge'),np.ones(4001)/4001,'valid')[:N];fx+=r*lv[:,None]
mu=np.zeros((N,2));mode=M['MUSIC'];mid=lambda n:440*2**((n-69)/12)
def note(a,f,g,d,pan,dec=1.4):
    i=int(a*R)
    if i>=N:return
    x=tt(d);s=sum(S(P*f*h*x)*w*np.exp(-x*(dec+h*.9)) for h,w in((1,1),(2,.35),(3,.12)))*np.minimum(1,x*180);s=s[:N-i];mu[i:i+len(s),0]+=s*g*(1-pan);mu[i:i+len(s),1]+=s*g*(1+pan)
def pad(a,d,fs,g):
    i=int(a*R)
    if i>=N:return
    x=tt(d+2);e=np.minimum(1,x/1.6)*np.minimum(1,(d+2-x)/2)
    for c,w in((0,1),(1,1.004)):
        s=(sum(S(P*f*w*x+j)+.2*S(2*P*f*w*x) for j,f in enumerate(fs))*e)[:N-i];mu[i:i+len(s),c]+=s*g
if mode=='dark':
    ch=[[45,52,57,60],[41,48,53,60],[38,50,57,62],[40,52,55,59]];b=6.8
    for k in range(int(T/b)+1):
        c=ch[k%4];pad(k*b,b,[mid(n) for n in c],.013)
        for o,j in((0,2),(1.7,3),(3.4,1),(5.1,3)):note(k*b+o,mid(c[j]+12),.028,3,(-1)**j*.25)
elif mode=='mys':
    ch=[[45,57,64,68,71],[41,57,60,64,71],[43,55,62,66,69],[40,56,59,64,71]];b=5.4
    for k in range(int(T/b)+1):
        c=ch[k%4];pad(k*b,b,[mid(n) for n in c[:4]],.010);note(k*b,mid(c[0]),.04,3,0,1)
        for i,j in enumerate((1,3,4,2,4,3)):note(k*b+i*.9,mid(c[j]+12),.024,3,(-1)**i*.4,.9)
elif mode=='cold':
    b=4.0
    for k in range(int(T/b)+1):
        r=(33,33,32,34)[k%4];pad(k*b,b,[mid(r+12),mid(r+19),mid(r+27)],.013)
        for o in(0,.42):i0=k*b+o;note(i0,mid(r+12),.05 if o==0 else .03,.7,0,5)
        note(k*b+2.4,mid(r+51+(k%3)*1),.014,3,.5,1.2)
elif mode=='love':
    ch=[[48,55,60,64,71],[45,52,60,64,67],[41,48,57,60,64],[43,50,59,62,67]];b=4.8
    for k in range(int(T/b)+1):
        c=ch[k%4];pad(k*b,b,[mid(n) for n in c[:4]],.010)
        for i,j in enumerate((0,2,3,4,3,2,3,4)):note(k*b+i*.6,mid(c[j]+(12 if j else 0)),.026,2.4,(-1)**i*.25)
else:
    ch=[[48,60,64,67],[45,60,64,69],[41,57,60,65],[43,59,62,67]];b=2.4
    for k in range(int(T/b)+1):
        c=ch[k%4];note(k*b,mid(c[0]),.05,1.2,0,2);note(k*b+1.2,mid(c[0]+7),.04,1.2,0,2)
        for i,j in enumerate((1,3,2,3,1,3,2,1)):note(k*b+i*.3,mid(c[j]+12),.022,.7,(-1)**i*.3,5)
for a in E.get('slam',[]):mu[int((a-.5)*R):int((a+1.2)*R)]*=.1
o=v[:,None]*1.25+fx+mu;k=int(.35*R);o[-k:]*=np.linspace(1,0,k)[:,None];print(D,'peak',round(np.abs(o).max(),2));sf.write(D+'/mix.wav',np.tanh(o)*.95,R)
