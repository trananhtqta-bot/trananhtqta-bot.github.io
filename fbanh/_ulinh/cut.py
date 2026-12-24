import json,subprocess,numpy as np,sys
d=sys.argv[1];gap={int(k):float(v) for k,v in (x.split(':') for x in sys.argv[2:])}
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/ra.mp3','-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout,dtype='float32')
out=[np.zeros(2205,'float32')];t=.05;r=[]
for i,l in enumerate(json.load(open(d+'/ra.json')),1):
    s=a[int(l['bat_dau']*44100):int(l['ket_thuc']*44100)];ix=np.where(np.abs(s)>.012)[0];s=s[max(0,ix[0]-900):ix[-1]+2600].copy()
    s[:300]*=np.linspace(0,1,300);s[-300:]*=np.linspace(1,0,300);r.append(dict(i=i,loi=l['loi'],a=round(t,3),b=round(t+len(s)/44100,3)))
    z=int(gap.get(i,.32)*44100);out+=[s,np.zeros(z,'float32')];t+=(len(s)+z)/44100
np.concatenate(out).tofile(d+'/voice.f32');json.dump(r,open(d+'/t.json','w'),ensure_ascii=False)
for x in r: print(x['i'],x['a'],x['b'],x['loi'][:40])
