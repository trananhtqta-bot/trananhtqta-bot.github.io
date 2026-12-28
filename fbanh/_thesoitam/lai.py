"""Doc lai vai cau trong vN: v1/bin/python lai.py v4:1 v4:6 (sau khi sua vN.txt), giu ban khop loi nhat"""
import re,json,difflib,sys,numpy as np,soundfile as sf
from vieneu import Vieneu
from faster_whisper import WhisperModel
tts=Vieneu();sr=tts.sample_rate;W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
S={'48':'bốn mươi tám','5':'năm','1':'một','6':'sáu','7':'bảy','9':'chín'}
chu=lambda s:' '.join(S.get(x,x) for x in re.findall(r'\w+',s.lower())).split()
for a in sys.argv[1:]:
  v,i=a.split(':');i=int(i);l=[x.strip() for x in open(v+'.txt') if x.strip()][i];best=None
  for k in range(6):
    w=np.asarray(tts.infer(l,ref_audio='GIONG_ANH_A_mau.wav',denoise=False),dtype='float32').reshape(-1);n=int(len(w)*16000/sr);x=np.interp(np.linspace(0,len(w)-1,n),np.arange(len(w)),w).astype('float32')
    ws=[(b.word.strip(),float(b.start),float(b.end)) for s in W.transcribe(x,language='vi',beam_size=3,word_timestamps=True)[0] for b in s.words];t=' '.join(b[0] for b in ws);r=difflib.SequenceMatcher(None,chu(l),chu(t)).ratio();print(a,k,round(r,2),round(len(w)/sr,2),t,flush=True)
    if best is None or r>best[1]:best=(w,r,t,ws)
    if r>=.99:break
  w,r,t,ws=best;J=json.load(open(v+'.json'));J[i]=dict(loi=l,dur=len(w)/sr,r=r,nghe=t,ws=ws);json.dump(J,open(v+'.json','w'),ensure_ascii=False);sf.write(f'{v}_{i}.wav',w,sr)
