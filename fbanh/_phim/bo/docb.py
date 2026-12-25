import json,re,difflib,subprocess,sys,os,numpy as np,soundfile as sf
SR=44100;only=[int(x) for x in sys.argv[2:]] if ',' not in sys.argv[1] else []
from vieneu import Vieneu;from faster_whisper import WhisperModel
tts=Vieneu();W=WhisperModel(os.environ.get('NGHE','small'),device='cpu',compute_type='int8')
V=dict(R=dict(ref_audio='ANH.wav',denoise=False),H=dict(ref_audio='CHI.wav',denoise=False),K=dict(voice='Hải Đăng'),Y=dict(voice='Trúc Ly'),T=dict(voice='Phạm Tuyên'),B=dict(voice='Ngọc Linh'),P=dict(voice='Thanh Bình'),A=dict(voice='Đoan Trang'),N=dict(voice='Quỳnh Anh'),L=dict(voice='Quốc Tuấn'));V['M']=V['R']
# giong.json (moi phim mot file): {"K":["Hai Dang",1.03], "R":["ANH",1.0], "H":["CHI",0.98]}
SP=dict(R=1.0,H=.98,K=1.03,Y=1.02,T=1.03,B=1.03,P=.95,A=.95,N=1.0,L=1.0,M=.96)
PI={}  # phan tu thu ba trong giong.json (khong bat buoc): nang cao do, vi du 1.15 cho giong be gai
if os.path.exists('giong.json'):
    for k,(v,tocdo,*cao) in json.load(open('giong.json')).items():PI[k]=cao[0] if cao else 1;V[k]=dict(ref_audio=v+'.wav',denoise=False) if v in('ANH','CHI') else dict(voice=v);SP[k]=tocdo
def chu(s):
    s=s.lower()
    for a,b in(('49','bốn chín'),('100%','một trăm phần trăm'),('30','ba mươi'),('10 năm','mười năm'),('3 năm','ba năm'),('2 tỷ','hai tỷ'),('2 tỉ','hai tỷ'),('tỉ','tỷ'),('10','mười'),('12','mười hai'),('1','một'),('2','hai'),('3','ba'),('4','bốn'),('5','năm'),('6','sáu'),('7','bảy'),('8','tám'),('9','chín'),('0','không'),('tr','ch'),('gi','d'),('r','d'),('s','x')):s=s.replace(a,b)
    return re.findall(r'\w+',s)
for ep in sys.argv[1].split(','):
    L=json.load(open(f'loi{ep}.json'));os.makedirs(f'w/e{ep}',exist_ok=True)
    for i,(who,s,g) in enumerate(L):
        f=f'w/e{ep}/{i:02d}.wav'
        if (only and i not in only) or (not only and os.path.exists(f)):continue
        best=None;dem=globals().get('dem',0)+1
        if dem>int(os.environ.get('MOI','7')):sys.exit()
        for k in range(5):
            x=np.asarray(tts.infer(s,**V[who]),dtype='f4').reshape(-1);sf.write('w/_a2.wav',x,tts.sample_rate);tr='silenceremove=start_periods=1:start_threshold=-45dB'
            subprocess.run(['ffmpeg','-y','-v','error','-i','w/_a2.wav','-af',f'{tr},areverse,{tr},areverse,asetrate={int(tts.sample_rate*PI.get(who,1))},aresample={SR},atempo={SP[who]/PI.get(who,1)},aresample={SR}','-ac','1','w/_b2.wav'],check=True)
            y,_=sf.read('w/_b2.wav',dtype='float32');y=y/np.abs(y).max()*.85
            z=np.interp(np.arange(0,len(y),SR/16000),np.arange(len(y)),y).astype('f4')
            h=' '.join(q.text for q in W.transcribe(np.pad(z,4000),language='vi',beam_size=3)[0]);d=difflib.SequenceMatcher(None,chu(s),chu(h)).ratio()
            if best is None or d>best[0]:best=(d,y,h)
            if d>=float(os.environ.get('DAT','.9')):break
        sf.write(f,best[1],SR);print(f'{i:2d} {who} {len(best[1])/SR:.2f}s {best[0]:.2f} {s} | {best[2]}',flush=True)
    print('XONG',ep,flush=True)
