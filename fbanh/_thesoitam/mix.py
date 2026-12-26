import numpy as np,soundfile as sf,sys,importlib,subprocess,math
from scipy.signal import fftconvolve,resample_poly
SR=48000;v=sys.argv[1];m=importlib.import_module('s'+v);T=m.END;N=int(T*SR);rg=np.random.default_rng(sum(map(ord,v)))
def piano(f,d,g):
  n=int(min(d+2.2,5)*SR);t=np.arange(n)/SR;x=sum(a*np.sin(2*np.pi*f*k*(1+.0003*k*k)*t+k)*np.exp(-t*(.9+.55*k)*(f/260)**.35) for k,a in((1,1),(2,.36),(3,.14),(4,.06),(5,.025)))
  return x*np.minimum(t/.006,1)*np.minimum((n/SR-t)/.3,1)*g
def pad(f,d,g):
  n=int((d+1.5)*SR);t=np.arange(n)/SR;e=np.minimum(t/1.3,1)*np.minimum((d+1.5-t)/1.5,1);return sum(np.sin(2*np.pi*f*q*t+p)*a for q,a,p in((1,1,0),(1.003,.8,1),(.997,.8,2),(2,.18,0)))*e*g
hz=lambda n:440*2**((n-69)/12)
C={'1':(66,[(57,[64,69,71,76]),(53,[60,65,69,76]),(48,[64,67,72,76]),(55,[62,67,71,74])]),'2':(76,[(50,[62,65,69,74]),(58,[62,65,70,74]),(53,[60,65,69,72]),(48,[64,67,72,74])]),'3':(72,[(48,[64,67,71,74]),(57,[60,64,67,71]),(53,[60,64,69,72]),(55,[62,67,69,74])])}[str((sum(map(ord,v))%3)+1)]
bt=60/C[0];mus=np.zeros((N+SR*7,2))
def add(x,t,p=0.):
  i=int(t*SR)
  if i<len(mus):x=x[:len(mus)-i];mus[i:i+len(x),0]+=x*(1-p)*.7;mus[i:i+len(x),1]+=x*(1+p)*.7
b=0;PT=[[0,1,2,3,2,1],[0,2,1,3,1,2],[1,2,3,2,0,2]]
while b*bt<T:
  root,ch=C[1][(b//4)%4];t=b*bt
  if b%4==0:
    add(pad(hz(root-12),4*bt,.05),t);[add(pad(hz(q-12),4*bt,.018),t,p) for q,p in zip(ch,(-.5,.5,-.2,.3))];add(piano(hz(root-12),3,.10),t)
    pt=PT[(b//4)%3]
    for j,q in enumerate(pt):add(piano(hz(ch[q]),1.5,.085*rg.uniform(.75,1.05)),t+j*bt*(4/6)+rg.uniform(0,.012),(-.35,.1,.35,.5)[q])
    if b%8==4:add(piano(hz(ch[3]+12),2,.04),t+2*bt,.4)
  b+=1
ir=rg.standard_normal((int(2.4*SR),2))*np.exp(-np.arange(int(2.4*SR))/SR*2.6)[:,None];ir=fftconvolve(ir,np.hanning(40)[:,None]/20,'same',axes=0);ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(mus[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1);mus=(mus*.75+wet*.5)[:N]
sfx=np.zeros((N,2))
def fx(kind,t,g=1.):
  i=int(max(t,0)*SR)
  if kind=='lat':
    n=int(.34*SR);q=np.arange(n)/n;x=rg.standard_normal(n);x=x-fftconvolve(x,np.hanning(60)/30,'same');x*=np.sin(np.pi*q)**2.5*.05
  elif kind=='tap':n=int(.12*SR);q=np.arange(n)/SR;x=(np.sin(2*np.pi*(190-500*q)*q)*.25+rg.standard_normal(n)*.03)*np.exp(-q*45)
  elif kind=='bub':n=int(.13*SR);q=np.arange(n)/SR;x=np.sin(2*np.pi*(520*q+1500*q*q))*np.exp(-q*30)*.10*np.minimum(q/.004,1)
  elif kind=='thud':n=int(.5*SR);q=np.arange(n)/SR;x=np.sin(2*np.pi*(70*q-20*q*q))*np.exp(-q*9)*.4
  elif kind=='chuong':n=int(2.4*SR);q=np.arange(n)/SR;x=sum(np.sin(2*np.pi*f*q)*a*np.exp(-q*d) for f,a,d in((880,.05,2),(1320,.03,3),(1760,.015,4)))*np.minimum(q/.004,1)
  elif kind=='but':n=int(.05*SR);q=np.arange(n)/n;x=rg.standard_normal(n);x=x-np.convolve(x,np.ones(8)/8,'same');x*=np.sin(np.pi*q)*.035
  x=x[:max(0,N-i)];sfx[i:i+len(x)]+=(x*g)[:,None]
S=[x[0] for x in m.Q.S];V=m.V
if hasattr(m,'tieng'):m.tieng(fx,S,V) # tung video tu dat tieng dong: def tieng(fx,S,V) trong sN.py; loai: lat tap bub thud chuong but
fx('lat',S[-1]+.1);fx('chuong',S[-1]+.85,.8)
vo=np.zeros(N)
for i,l in enumerate(V.L):
  x,sr=sf.read(f'v{v}_{i}.wav');x=resample_poly(x,SR,sr);k=int(.008*SR);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);r=np.sqrt((x[np.abs(x)>.02]**2).mean());x*=.11/r;j=int(l['a']*SR);x=x[:N-j];vo[j:j+len(x)]+=x
w=int(.25*SR);env=np.sqrt(np.convolve(vo**2,np.ones(w)/w,'same'));duck=1-.55*np.clip(env/.06,0,1)
mus/=np.sqrt((mus**2).mean());mus*=.036;f=np.ones(N);f[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))**1.3
vw=np.stack([fftconvolve(vo,ir[:int(.5*SR),c]*np.exp(-np.arange(int(.5*SR))/SR*8))[:N] for c in(0,1)],1)
o=(vo[:,None]*.98+vw*.05+mus*duck[:,None]+sfx*.55)*f[:,None]
sf.write(f'v{v}_mix.wav',o/max(1,np.abs(o).max()/.97),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{v}_im.mp4','-i',f'v{v}_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',sys.argv[2]],check=True)
