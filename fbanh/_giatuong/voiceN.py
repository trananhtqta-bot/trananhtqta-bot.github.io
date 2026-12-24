import re,json,difflib,numpy as np,soundfile as sf,os
from vieneu import Vieneu
from faster_whisper import WhisperModel
import sys
N=sys.argv[1];L=[(x[0],x[1] or None,x[2]) for x in json.load(open(N+'/lines.json'))]
tts=Vieneu();sr=tts.sample_rate;W=WhisperModel('small',device='cpu',compute_type='int8')
ch=lambda s:re.findall(r'\w+',s.lower())
t=.3;out=[];tl=[]
out.append(np.zeros(int(t*sr),'float32'))
for i,(x,c,g) in enumerate(L):
    best=None
    for k in range(5):
        w=np.asarray(tts.infer(x,ref_audio='GIONG_ANH_A_mau.wav',denoise=False),dtype='float32').reshape(-1)
        a=np.where(np.abs(w)>.012)[0]; w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
        n=int(len(w)*16000/sr);y=np.interp(np.linspace(0,len(w)-1,n),np.arange(len(w)),w).astype('float32')
        segs=list(W.transcribe(y,language='vi',beam_size=3,word_timestamps=True)[0])
        h=' '.join(s.text for s in segs);d=difflib.SequenceMatcher(None,ch(x),ch(h)).ratio()
        ws=[(q.word,round(q.start,2)) for s in segs for q in s.words]
        if best is None or d>best[1]:best=(w,d,h,ws)
        if d>.97:break
    if len(x)<2:pass
    w,d,h,ws=best;dur=len(w)/sr
    w=w*(.09/np.sqrt((w[np.abs(w)>.01]**2).mean()))
    cap=c or x;n=len(cap.split())
    st=[q[1] for q in ws] if len(ws)==n else [round(dur*.95*k/n,2) for k in range(n)]
    tl.append(dict(s=round(t,3),e=round(t+dur,3),cap=cap,w=st));print(i+1,round(t,2),round(t+dur,2),round(d,2),len(ws)==n,h,flush=True)
    G=np.zeros(int(g*sr),'float32');out+=[w,G];t+=dur+len(G)/sr
sf.write(N+'/voice.wav',np.concatenate(out),sr);json.dump(dict(L=tl,T=round(t,3)),open(N+'/tl.json','w'),ensure_ascii=False);print(t)
