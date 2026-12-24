import re,json,difflib,numpy as np,soundfile as sf,os,sys,hashlib
L=[l.rstrip('\n').split('|') for l in open(sys.argv[1]) if l.strip()]
os.makedirs('clip',exist_ok=True)
H=lambda x:hashlib.md5(x.encode()).hexdigest()[:8]
todo=[l for l in L if not os.path.exists(f'clip/{H(l[0])}.json')]
if todo:
    from vieneu import Vieneu
    from faster_whisper import WhisperModel
    tts=Vieneu();sr=tts.sample_rate;W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1)
    ch=lambda s:re.findall(r'\w+',s.lower())
    for l in todo:
        x=l[0];c=l[1] if len(l)>1 else x;best=None
        for k in range(4):
            w=np.asarray(tts.infer(x,ref_audio='GIONG_ANH_A_mau.wav',denoise=False),dtype='float32').reshape(-1)
            a=np.where(np.abs(w)>.012)[0];w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
            n=int(len(w)*16000/sr);y=np.interp(np.linspace(0,len(w)-1,n),np.arange(len(w)),w).astype('float32')
            sg=list(W.transcribe(y,language='vi',beam_size=2,word_timestamps=True)[0])
            h=' '.join(s.text for s in sg);d=difflib.SequenceMatcher(None,ch(x),ch(h)).ratio();ws=[round(float(q.start),2) for s in sg for q in s.words]
            if best is None or d>best[1]:best=(w,d,h,ws)
            if d>.9:break
        w,d,h,ws=best;dur=len(w)/sr;w=w*(.09/np.sqrt((w[np.abs(w)>.01]**2).mean()));n=len(c.split())
        st=ws if len(ws)==n else [round(dur*.95*k/n,2) for k in range(n)]
        sf.write(f'clip/{H(x)}.wav',w,sr);json.dump(dict(cap=c,dur=dur,w=st,khop=d,nghe=h),open(f'clip/{H(x)}.json','w'),ensure_ascii=False)
        print(round(dur,2),round(d,2),len(ws)==n,x,'=>',h,flush=True)
