import json,sys,os,numpy as np,soundfile as sf
ep=sys.argv[1];thu='thu' in sys.argv;SR=44100;L=json.load(open(f'loi{ep}.json'));pos=.15;out=[];M=[]
for i,(w,s,g) in enumerate(L):
    f=f'w/e{ep}/{i:02d}.wav'
    if thu and not os.path.exists(f):y=np.sin(np.arange(int(SR*len(s)*.055))*.05).astype('f4')*.5
    else:y,_=sf.read(f,dtype='float32')
    n=len(y)/SR;M.append(dict(w=w,s=s,a=round(pos,3),b=round(pos+n,3)));out.append((pos,y));pos+=n+g
T=pos;v=np.zeros(int((T+.1)*SR),'f4')
for p,y in out:q=int(p*SR);v[q:q+len(y)]+=y
sf.write(f'voice{ep}.wav',v,SR)
env=[float(np.sqrt((v[int(k*SR/30):int((k+1)*SR/30)]**2).mean())) for k in range(int(T*30))]
json.dump(dict(T=T,lines=M,env=[round(min(1,e/.25),3) for e in env]),open(f'meta{ep}.json','w'),ensure_ascii=False);print('T',T,int(T*30))
