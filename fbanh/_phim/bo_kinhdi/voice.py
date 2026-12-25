import json,re,difflib,subprocess,sys,numpy as np,soundfile as sf
from vieneu import Vieneu
from faster_whisper import WhisperModel
SR=44100;tts=Vieneu();w=WhisperModel('small',device='cpu',compute_type='int8')
A=dict(ref_audio='GIONG_ANH.wav',denoise=False);C=dict(ref_audio='GIONG_CHI.wav',denoise=False)
V=dict(G=C,E=C,P=dict(voice='Thanh Bình'),Q=dict(voice='Phạm Tuyên'),B=dict(voice='Ngọc Linh'),Z=dict(voice='Trúc Ly'),N=A,K=A,L=C,C=C,T=dict(voice='Hải Đăng'),D=dict(voice='Thanh Bình'))
SP=dict(G=.92,E=1.0,P=.97,Q=1.0,B=1.0,Z=1.0,N=.95,K=1.03,L=.98,T=1.03,D=1.0,C=1.0)
SO={'hai mươi năm':'20 năm','mười bảy':'17','năm cái':'5 cái','năm người':'5 người','hai người':'2 người','bốn người':'4 người','hai giờ mười ba':'2 giờ 13','hai giờ':'2 giờ','mười hai':'12','ba ngày':'3 ngày','giọng':'dọng'}
def chu(s):
    s=s.lower()
    for a,b in SO.items():s=s.replace(a,b)
    return re.findall(r'\w+',s)
def nghe(y):
    z=np.interp(np.arange(0,len(y),SR/16000),np.arange(len(y)),y).astype('f4');return ' '.join(q.text for q in w.transcribe(np.pad(z,4000),language='vi',beam_size=3)[0])
ph='highpass=f=380,highpass=f=380,lowpass=f=3000,lowpass=f=3000,acompressor=threshold=0.1:ratio=5:makeup=2'
tr='silenceremove=start_periods=1:start_threshold=-45dB'
def run(a,b,af):subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af',af,'-ac','1','-ar',str(SR),b],check=True)
for ep in sys.argv[1:]:
  print('TAP',ep,flush=True);L=json.load(open(f'loi{ep}.json'));pos=.9;out=[];M=[]
  for i,(who,s,g) in enumerate(L):
      import hashlib,os;cf='cache_'+hashlib.md5((who+s).encode()).hexdigest()[:10]+'.wav'
      best=(1,sf.read(cf,dtype='float32')[0],'(cache)') if os.path.exists(cf) else None
      for k in range(0 if best else 4):
          x=np.asarray(tts.infer(s,**V[who]),dtype='f4').reshape(-1);sf.write('_a.wav',x,tts.sample_rate)
          run('_a.wav','_b.wav',f'{tr},areverse,{tr},areverse,atempo={SP[who]}')
          y,_=sf.read('_b.wav',dtype='float32');h=nghe(y);d=difflib.SequenceMatcher(None,chu(s),chu(h)).ratio()
          if best is None or d>best[0]:best=(d,y,h)
          if d>=.92:break
      d,y,h=best;sf.write('_c.wav',y,SR);sf.write(cf,y,SR)
      if who in'CZ':run('_c.wav','_d.wav',f'asetrate={int(SR*1.27)},aresample={SR},atempo=0.80,'+ph)
      elif who=='E':run('_c.wav','_d.wav',f'asetrate={int(SR*1.27)},aresample={SR},atempo=0.80,aecho=0.8:0.6:60|130:0.3|0.2')
      elif who in'DG':run('_c.wav','_d.wav',ph)
      else:run('_c.wav','_d.wav','anull')
      y,_=sf.read('_d.wav',dtype='float32');y=y/np.abs(y).max()*(.7 if who in'CDZG' else .85);n=len(y)/SR
      print(f'{i:2d} {who} {n:.2f}s {d:.2f} {s} | {h}',flush=True)
      M.append(dict(w=who,s=s,a=round(pos,3),b=round(pos+n,3)));out.append((pos,y));pos+=n+g
  T=pos;v=np.zeros(int((T+.1)*SR),'f4')
  for p,y in out:q=int(p*SR);v[q:q+len(y)]+=y
  sf.write(f'voice{ep}.wav',v,SR)
  env=[float(np.sqrt((v[int(k*SR/30):int((k+1)*SR/30)]**2).mean())) for k in range(int(T*30))]
  json.dump(dict(T=T,lines=M,env=[round(min(1,e/.25),3) for e in env]),open(f'meta{ep}.json','w'),ensure_ascii=False);print('T',T)
  