import numpy as np,soundfile as sf,difflib,re,subprocess,sys
from vieneu import Vieneu
from faster_whisper import WhisperModel
from loi_all import V
t=Vieneu();sr=t.sample_rate;m=WhisperModel('small',compute_type='int8');w=lambda s:re.findall(r'\w+',s.lower())
k=sys.argv[1];ref={'A':'GIONG_ANH_A_mau.wav','C':'GIONG_CHI_mau.wav'}[V[k][0]]
for i in map(int,sys.argv[2:]):
    l=V[k][1][i][1];b=None
    for n in range(7):
        x=np.asarray(t.infer(l,ref_audio=ref,denoise=False),dtype='float32').reshape(-1)
        y=np.interp(np.linspace(0,len(x)-1,int(len(x)*16000/sr)),np.arange(len(x)),x).astype('float32')
        h=' '.join(q.text for q in m.transcribe(y,language='vi',beam_size=3)[0]);d=difflib.SequenceMatcher(None,w(l),w(h)).ratio()
        if b is None or d>b[0]:b=(d,x,h)
        if d>=.97:break
    print(k,i,n+1,round(b[0],2),round(len(b[1])/sr,1),b[2],flush=True);sf.write('z.wav',b[1],sr);subprocess.run(['ffmpeg','-v','error','-y','-i','z.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','192k',f'fix_{k}_{i}.mp3'])
