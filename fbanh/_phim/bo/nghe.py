# python3 nghe.py N : nghe lai moi cau tap N bang large-v3-turbo, in cau lech
import sys,json,re,difflib,numpy as np,soundfile as sf
src=open('docb.py').read();exec("import re\n"+src[src.index('def chu(s)'):src.index('for ep in')])
from faster_whisper import WhisperModel
W=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
for ep in sys.argv[1:]:
    for i,(w,s,g) in enumerate(json.load(open(f'loi{ep}.json'))):
        y,sr=sf.read(f'w/e{ep}/{i:02d}.wav',dtype='float32');z=np.interp(np.arange(0,len(y),sr/16000),np.arange(len(y)),y).astype('f4')
        h=' '.join(q.text for q in W.transcribe(np.pad(z,4000),language='vi',beam_size=3)[0]);d=difflib.SequenceMatcher(None,chu(s),chu(h)).ratio()
        if d<.97:print(ep,i,w,f'{d:.2f} {s} |{h}',flush=True)
    print('HET',ep,flush=True)
