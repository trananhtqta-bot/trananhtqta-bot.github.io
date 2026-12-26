# Đọc lại câu khó bằng nhiều lượt, chấm bằng máy nghe "medium", ưu tiên lượt nghe đủ các từ khoá.
# python3 lai5.py ten so_cau tu1,tu2 [lời đọc thay thế ...]
import numpy as np,soundfile as sf,difflib,re,subprocess,sys
from vieneu import Vieneu
from faster_whisper import WhisperModel
from loi_all import V
k,i,kw=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(',');L=sys.argv[4:] or [V[k][1][i][1]]
t=Vieneu();sr=t.sample_rate;m=WhisperModel('medium',compute_type='int8');w=lambda s:re.findall(r'\w+',s.lower())
ref={'A':'GIONG_ANH_A_mau.wav','C':'GIONG_CHI_mau.wav'}[V[k][0]];b=None
for l in L:
    for n in range(5):
        x=np.asarray(t.infer(l,ref_audio=ref,denoise=False),dtype='float32').reshape(-1)
        y=np.interp(np.linspace(0,len(x)-1,int(len(x)*16000/sr)),np.arange(len(x)),x).astype('float32')
        h=' '.join(q.text for q in m.transcribe(y,language='vi',beam_size=5)[0]);d=difflib.SequenceMatcher(None,w(l),w(h)).ratio()+sum(z in h.lower() for z in kw)
        print(round(d,2),h,flush=True)
        if b is None or d>b[0]:b=(d,x,h,l)
        if d>=len(kw)+.95:break
    if b[0]>=len(kw)+.95:break
print(k,i,'CHON',round(b[0],2),b[3],'|',b[2]);sf.write('z.wav',b[1],sr);subprocess.run(['ffmpeg','-v','error','-y','-i','z.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','192k',f'fix_{k}_{i}.mp3'])
