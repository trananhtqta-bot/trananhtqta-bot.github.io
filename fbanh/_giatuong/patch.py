# đọc lại vài câu: python3 patch.py <chuyện> <số câu,...>  (sửa lines.json trước)
import sys,json,re,difflib,numpy as np,soundfile as sf
from vieneu import Vieneu
from faster_whisper import WhisperModel
N=sys.argv[1];ids=[int(i)-1 for i in sys.argv[2].split(',')];LN=json.load(open(N+'/lines.json'));tl=json.load(open(N+'/tl.json'))
v,sr=sf.read(N+'/voice.wav',dtype='float32');O=tl['L'];seg=[v[int(q['s']*sr):int(q['e']*sr)] for q in O]
tts=Vieneu();W=WhisperModel('small',device='cpu',compute_type='int8');ch=lambda s:re.findall(r'\w+',s.lower());ws={}
for i in ids:
    x=LN[i][0];best=None
    for k in range(7):
        w=np.asarray(tts.infer(x,ref_audio='GIONG_ANH_A_mau.wav',denoise=False),dtype='float32').reshape(-1)
        a=np.where(np.abs(w)>.012)[0];w=w[max(0,a[0]-int(.03*sr)):a[-1]+int(.08*sr)]
        n=int(len(w)*16000/sr);y=np.interp(np.linspace(0,len(w)-1,n),np.arange(len(w)),w).astype('float32')
        g=list(W.transcribe(y,language='vi',beam_size=3,word_timestamps=True)[0]);h=' '.join(s.text for s in g);d=difflib.SequenceMatcher(None,ch(x),ch(h)).ratio()
        if best is None or d>best[1]:best=(w,d,h,[round(q.start,2) for s in g for q in s.words])
        if d>.97:break
    w,d,h,q=best;print(i+1,round(d,2),h,flush=True);seg[i]=w*(.09/np.sqrt((w[np.abs(w)>.01]**2).mean()));ws[i]=q
t=.3;out=[np.zeros(int(t*sr),'float32')];L=[]
for i,(x,c,g) in enumerate(LN):
    w=seg[i];dur=len(w)/sr;cap=c or x;n=len(cap.split());q=ws.get(i,O[i]['w'])
    if len(q)!=n:q=[round(dur*.95*k/n,2) for k in range(n)]
    L.append(dict(s=round(t,3),e=round(t+dur,3),cap=cap,w=q));G=np.zeros(int(g*sr),'float32');out+=[w,G];t+=dur+len(G)/sr
sf.write(N+'/voice.wav',np.concatenate(out),sr);json.dump(dict(L=L,T=round(t,3)),open(N+'/tl.json','w'),ensure_ascii=False);print(t)
