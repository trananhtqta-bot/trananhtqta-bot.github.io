# va.py <ten> <ten_sua> so:so_sua[=loi hien chu] ... : thay cau doc hong bang cau doc lai
import sys,json,subprocess,numpy as np
d,e=sys.argv[1:3]
def ld(k):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'/ra.mp3','-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout,dtype='float32')
    return a,json.load(open(k+'/ra.json'))
A,J=ld(d);B,K=ld(e);m={}
for x in sys.argv[3:]:
    p,_,c=x.partition('=');i,k=map(int,p.split(':'));m[i]=(k,c)
def seg(a,l): 
    s=a[int(l['bat_dau']*44100):int(l['ket_thuc']*44100)]; return s
rms=lambda s:np.sqrt((s[np.abs(s)>.02]**2).mean())
ref=np.median([rms(seg(A,l)) for l in J]);out=[];t=0
for i,l in enumerate(J,1):
    s=seg(A,l)
    if i in m:
        k,c=m[i];s=seg(B,K[k-1]);s=s*ref/rms(s);l=dict(l,loi=c or K[k-1]['loi'])
    l=dict(l,bat_dau=round(t/44100,4),ket_thuc=round((t+len(s))/44100,4));J[i-1]=l;z=np.zeros(13230,'float32');out+=[s,z];t+=len(s)+13230
np.clip(np.concatenate(out),-1,1).astype('float32').tofile(d+'/v.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i',d+'/v.f32','-b:a','256k',d+'/ra.mp3'],check=True)
json.dump(J,open(d+'/ra.json','w'),ensure_ascii=False)
