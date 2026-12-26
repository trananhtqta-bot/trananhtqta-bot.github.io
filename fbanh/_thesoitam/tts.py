import re,json,difflib,numpy as np,soundfile as sf
from vieneu import Vieneu
from faster_whisper import WhisperModel
import sys,os
REF=os.environ.get('GIONG','GIONG_ANH_A_mau.wav')
tts=Vieneu();sr=tts.sample_rate
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
chu=lambda s:re.findall(r'\w+',s.lower())
for v in sys.argv[1:]:
  res=[]
  for i,l in enumerate(x.strip() for x in open(v+'.txt') if x.strip()):
    best=None
    for k in range(3):
      w=np.asarray(tts.infer(l,ref_audio=REF,denoise=False),dtype='float32').reshape(-1)
      n=int(len(w)*16000/sr);x=np.interp(np.linspace(0,len(w)-1,n),np.arange(len(w)),w).astype('float32')
      ws=[(a.word.strip(),float(a.start),float(a.end)) for s in W.transcribe(x,language='vi',beam_size=3,word_timestamps=True)[0] for a in s.words]
      t=' '.join(a[0] for a in ws);r=difflib.SequenceMatcher(None,chu(l),chu(t)).ratio()
      if best is None or r>best[1]:best=(w,r,t,ws)
      if r>=.92:break
    w,r,t,ws=best
    sf.write(f'{v}_{i}.wav',w,sr);res.append(dict(loi=l,dur=len(w)/sr,r=r,nghe=t,ws=ws))
    print(v,i,round(len(w)/sr,2),round(r,2),t if r<.95 else '',flush=True)
  json.dump(res,open(v+'.json','w'),ensure_ascii=False)
