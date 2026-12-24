import numpy as np,json,sys,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve
d=sys.argv[1];sr=44100;T=json.load(open(d+'/t.json'));DUR=round((T[-1]['b']+1.5)*30)/30;N=int(DUR*sr);rng=np.random.default_rng(5);t=np.arange(N)/sr
SC=json.load(open(d+'/sc.json'));st=[s[1] for s in SC]+[DUR];sc=lambda k:(st[k-1],st[k])  # sc(1) = canh dau
v=np.fromfile(d+'/voice.f32','float32');v=np.pad(v,(0,max(0,N-len(v))))[:N]
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);hz=lambda k:440*2**((k-69)/12)
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,at,x,g=1,p=.5):
    i=int(max(0,at)*sr);x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.cos(p*np.pi/2);b[i:i+len(x),1]+=x*g*np.sin(p*np.pi/2)
CFG={'ds':([(41,48,56),(41,49,56),(39,46,55),(36,48,55),(41,48,53),(39,46,55),(41,48,56)],[65,68,70,72,75,77,80],9.0),
'dao':([(40,47,55),(38,45,54),(40,47,52),(36,43,55),(40,47,55),(38,45,54),(40,47,52)],[64,67,69,71,74,76,79],8.4),
'mong':([(43,50,58),(41,48,57),(43,50,55),(39,46,55),(41,48,57),(43,50,58),(43,50,55)],[67,70,72,74,77,79,82],9.6)}
MODE=json.load(open(d+'/mix.json'))['nhac'] if os.path.exists(d+'/mix.json') else 'ds'
cfg=CFG[MODE]
ch,sca,bar=cfg;seg=DUR/len(ch)
for k,c in enumerate(ch):
    e=np.clip(np.minimum((t-k*seg+1.5)/3,((k+1)*seg+1.5-t)/3),0,1);e=e*e*(3-2*e)
    for j,n in enumerate(c):
        for dt,p in((-.12,.2),(.12,.8)):
            f=hz(n)*(1+dt/50);x=(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t+1)+.12*np.sin(6*np.pi*f*t))*(1+.25*np.sin(2*np.pi*(.1+.03*j)*t+j))*e
            mus[:,0]+=x*.05*np.cos(p*np.pi/2);mus[:,1]+=x*.05*np.sin(p*np.pi/2)
def pl(n,kind):
    q=np.arange(int(2.4*sr))/sr;f=hz(n)
    if kind=='wood': x=np.sin(2*np.pi*f*q)*np.exp(-q*4)+.3*np.sin(2*np.pi*f*3.9*q)*np.exp(-q*16)
    elif kind=='bell': x=np.sin(2*np.pi*f*q)*np.exp(-q*1.7)+.35*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*3)+.15*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*7)
    else: x=sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*(1.6+h*1.1))/h**1.3 for h in range(1,7))
    return x*np.minimum(1,q/.003)
kind={'ds':'wood','dao':'bell','mong':'string'}[MODE]
pat=[(0,3),(1.2,2),(2.3,0),(4.0,1),(4.6,4),(6.2,3),(7.1,2)]
r=0
while 1+r*bar<DUR-2:
    for a,n in pat: add(mus,1+r*bar+a,pl(sca[(n+r%3)%7],kind),.085,rng.uniform(.25,.75))
    r+=1
def flute(at,n,l,reed=0,g=.05):
    q=np.arange(int(l*sr))/sr;f=hz(n)*(1+.005*np.sin(2*np.pi*4.8*q)*np.minimum(1,q));ph=2*np.pi*np.cumsum(f)/sr
    x=np.sin(ph)+.15*np.sin(2*ph)+.05*bp(rng.standard_normal(len(q)),800,3000)
    if reed: x=sum(np.sin(h*ph)/h for h in(1,2,3,4,5))*.6+sum(np.sin(1.5*h*ph)/h for h in(1,2,3))*.4
    add(mus,at,x*np.minimum(1,np.minimum(q/.25,(l-q)/.6)),g,.6)
def noise(a,b,lo,hi,g,f=.3):
    global fx
    fx+=(bp(rng.standard_normal(N),lo,hi)*np.clip(np.minimum((t-a)/f,(b-t)/f),0,1)*g)[:,None]
def boom(at,g=.5):
    q=np.arange(int(1.8*sr))/sr;add(fx,at,np.sin(2*np.pi*(48*q+22*(1-np.exp(-q*9))/9*2))*np.exp(-q*2.6)*np.minimum(1,q/.004),g)
def whoosh(at,l,g=.2):
    q=np.linspace(0,1,int(l*sr));add(fx,at,bp(rng.standard_normal(len(q)),250,1600)*np.sin(np.pi*q**1.8)**2,g)
def thud(at,g=.2,f=110):
    q=np.arange(int(.25*sr))/sr;add(fx,at,np.sin(2*np.pi*f*q)*np.exp(-q*30)+.4*bp(rng.standard_normal(len(q)),200,1500)*np.exp(-q*50),g,rng.uniform(.4,.6))
def hoof(a,b,rate,g=.14):
    x=a
    while x<b:
        for o in(0,.11,.2): thud(x+o*2.1/rate,g*rng.uniform(.7,1),rng.uniform(90,130))
        x+=1/rate
def crackle(a,b,g):
    x=np.zeros(N)
    for i in rng.integers(int(a*sr),int(b*sr)-900,int((b-a)*16)): x[i:i+700]+=rng.standard_normal(700)*np.exp(-np.arange(700)/rng.uniform(40,180))*rng.uniform(.2,1)
    global fx; fx+=(bp(x,900,7000)*g)[:,None]
def bub(a,b,n,g=.06):
    for i in range(n):
        q=np.arange(int(.12*sr))/sr;f=rng.uniform(150,420);add(fx,rng.uniform(a,b-.2),np.sin(2*np.pi*(f*q+f*3*q*q))*np.sin(np.pi*q/.12),g,rng.uniform(.3,.7))
def cricket(a,b,g=.006):
    global fx; c=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*(np.sin(2*np.pi*1.7*t)>.35)*np.clip(np.minimum(t-a,b-t),0,1);fx+=(c*g)[:,None]
noise(-9,DUR+9,180,700,.018)
boom(.02,.55)
if os.path.exists(d+'/sfx.py'): exec(open(d+'/sfx.py').read())
ir=rng.standard_normal((int(2.6*sr),2))*np.exp(-np.arange(int(2.6*sr))/sr*2.4)[:,None];ir/=np.sqrt((ir**2).sum(0))
mus=mus+.5*np.stack([fftconvolve(mus[:,i],ir[:,i])[:N] for i in(0,1)],1)
k=int(.12*sr);e=np.convolve(np.abs(v),np.ones(k)/k,'same');duck=1-.5*np.clip(e/.05,0,1)
v=sosfilt(butter(2,70,'high',fs=sr,output='sos'),v);v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.17
o=v[:,None]+mus/np.sqrt((mus**2).mean())*.034*duck[:,None]+fx*(.55+.45*duck[:,None])*.75
o*=np.clip((DUR-t)/1,0,1)[:,None];np.tanh(o*1.05).astype('float32').tofile(d+'/mix.f32')
open(d+'/l.txt','w').write('file a.mp4\nfile b.mp4\n');out=sys.argv[2]
subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i {d}/l.txt -f f32le -ar 44100 -ac 2 -i {d}/mix.f32 -map 0:v -map 1:a -vf hqdn3d=3:2:4:4 -c:v libx264 -preset fast -crf 24 -maxrate 4500k -bufsize 9M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart {out}",shell=True,check=True)
print(out,os.path.getsize(out)/1e6,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout)
