# Như lai5 nhưng: nạp máy một lần cho nhiều câu, từ khoá là biểu thức khớp trọn từ, dừng khi đủ từ khoá và khớp >= .9
# python3 lai6.py ten "so|tu1,tu2|lời 1|lời 2" "so|..."
import numpy as np,soundfile as sf,difflib,re,subprocess,sys
from vieneu import Vieneu
from faster_whisper import WhisperModel
from loi_all import V
k=sys.argv[1];t=Vieneu();sr=t.sample_rate;m=WhisperModel('medium',compute_type='int8');w=lambda s:re.findall(r'\w+',s.lower())
ref={'A':'GIONG_ANH_A_mau.wav','C':'GIONG_CHI_mau.wav'}[V[k][0]]
for a in sys.argv[2:]:
    p=a.split('|');i=int(p[0]);kw=[x for x in p[1].split(',') if x];L=p[2:] or [V[k][1][i][1]];b=None;xong=0
    for l in L:
        for n in range(8):
            x=np.asarray(t.infer(l,ref_audio=ref,denoise=False),dtype='float32').reshape(-1)
            y=np.interp(np.linspace(0,len(x)-1,int(len(x)*16000/sr)),np.arange(len(x)),x).astype('float32')
            h=' '.join(q.text for q in m.transcribe(y,language='vi',beam_size=5)[0]);r=difflib.SequenceMatcher(None,w(l),w(h)).ratio();c=sum(bool(re.search(r'\b'+z+r'\b',h.lower())) for z in kw);d=r+c
            print(i,round(r,2),c,h,flush=True)
            if b is None or d>b[0]:b=(d,x,h,l)
            if c==len(kw) and r>=.9:xong=1;break
        if xong:break
    print('CHON',k,i,round(b[0],2),'|',b[2],flush=True);sf.write('z.wav',b[1],sr);subprocess.run(['ffmpeg','-v','error','-y','-i','z.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','192k',f'fix_{k}_{i}.mp3'])
