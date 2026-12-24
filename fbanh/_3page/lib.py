import json,subprocess,sys,wave,os,re,math
import numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import fftconvolve,butter,sosfilt
W,H,FPS,S=1080,1920,30,44100
cv2.setNumThreads(1)
_f={}
def F(n,s):
    if (n,s) not in _f:
        x=ImageFont.truetype(f"f/{n}.ttf",s)
        if n=="Lora":x.set_variation_by_axes([700])
        _f[(n,s)]=x
    return _f[(n,s)]
def rd(f,s=S):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(s),'-f','f32le','-'],capture_output=True).stdout,'float32')
# ---------- giọng ----------
def sang(w):
    w=sosfilt(butter(2,95,'high',fs=S,output='sos'),w);hi=sosfilt(butter(2,[2200,6500],'band',fs=S,output='sos'),w);return (w+.55*hi).astype('float32')
def giong(k,g1=.75,g2=.38,extra={},tail=2.8):
    from loi_all import V
    g,L=V[k];ws=[]
    if g in "AC":
        a=rd(f"gA_{k}.mp3");m=json.load(open(f"gA_{k}.json"))
        ws=[a[int(x['bat_dau']*S):int(x['ket_thuc']*S)] for x in m]
        for i in range(len(ws)):
            if os.path.exists(f"fix_{k}_{i}.mp3"):
                z=rd(f"fix_{k}_{i}.mp3");r=lambda x:np.sqrt((x[np.abs(x)>.02]**2).mean());ws[i]=z*r(a)/r(z)
    else:
        from piper import PiperVoice;from piper.config import SynthesisConfig
        v=PiperVoice.load("tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx");c=SynthesisConfig(length_scale=1.22)
        for x in L:
            a=np.concatenate([np.frombuffer(q.audio_int16_bytes,np.int16) for q in v.synthesize(x[1],syn_config=c)]).astype('float32')/32768
            n=int(len(a)*S/v.config.sample_rate);ws.append(np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a).astype('float32'))
        ws=[sang(w) for w in ws]
    out=[np.zeros(int(.5*S),'float32')];t=.5;seg=[];prev=None
    for i,(w,x) in enumerate(zip(ws,L)):
        nz=np.where(np.abs(w)>.012)[0];w=w[max(0,nz[0]-900):nz[-1]+2600]
        if i:
            gp=extra.get(i,g1 if x[0]!=prev else g2);out.append(np.zeros(int(gp*S),'float32'));t+=gp
        seg.append(dict(c=x[0],sub=x[2] or x[1],a=t,b=t+len(w)/S));out.append(w);t+=len(w)/S;prev=x[0]
    out.append(np.zeros(int(tail*S),'float32'));t+=tail
    return np.concatenate(out),seg,t
def canh(seg,D):
    o=[]
    for s in seg:
        if o and o[-1][0]==s['c']:continue
        o.append([s['c'],max(0,s['a']-.35),0])
    o[0][1]=0
    for i in range(len(o)):o[i][2]=o[i+1][1] if i+1<len(o) else D
    return {c:(a,b) for c,a,b in o}
# ---------- hình ----------
ease=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def back(x):
    x=min(1,max(0,x));c=1.70158;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def cover(p,w=W,h=H,over=1.12):
    im=cv2.imread(p) if isinstance(p,str) else p;s=max(w*over/im.shape[1],h*over/im.shape[0]);return cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
def cam(im,z=1,cx=.5,cy=.5,w=W,h=H):
    b=max(w/im.shape[1],h/im.shape[0])*z;vw,vh=w/b,h/b
    x=min(max(cx*im.shape[1]-vw/2,0),im.shape[1]-vw);y=min(max(cy*im.shape[0]-vh/2,0),im.shape[0]-vh)
    return cv2.warpAffine(im,np.float32([[b,0,-x*b],[0,b,-y*b]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def np_rgba(im):
    a=np.asarray(im.convert("RGBA"));return a[:,:,[2,1,0,3]].copy()
def blit(fr,o,x,y,al=1,sc=1,rot=0,sx=1):
    if al<=0.004:return
    if sc!=1 or rot or sx!=1:
        h,w=o.shape[:2]
        if rot:
            d=int(math.hypot(w,h)*sc)+4;M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M[0]*=1;M[0,2]+=d/2-w/2;M[1,2]+=d/2-h/2
            o=cv2.warpAffine(o,M,(d,d),flags=cv2.INTER_LINEAR);x=x+w/2-d/2;y=y+h/2-d/2
        else:
            nw,nh=max(1,int(w*sc*sx)),max(1,int(h*sc));o=cv2.resize(o,(nw,nh),interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);x=x+w/2-nw/2;y=y+h/2-nh/2
    x,y=int(round(x)),int(round(y));h,w=o.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(fr.shape[1],x+w),min(fr.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    p=o[y0-y:y1-y,x0-x:x1-x];r=fr[y0:y1,x0:x1];a=(p[:,:,3:4].astype(np.uint16)*int(al*256))>>8
    r[:]=((r.astype(np.uint16)*(255-a)+p[:,:,:3].astype(np.uint16)*a)//255).astype(np.uint8)
def wrap(t,f,w):
    o=[];c=""
    for x in t.split():
        if f.getlength((c+" "+x).strip())>w and c:o.append(c);c=x
        else:c=(c+" "+x).strip()
    return o+[c]
def chu(t,fn,size,col,w=960,al="c",lh=1.22,st=0,sc=(0,0,0),pad=16,bg=None,r=26,px=34,py=22,dy=0):
    f=F(fn,size);L=[]
    for q in t.split("\n"):L+=wrap(q,f,w)
    lw=max(f.getlength(x) for x in L);h=int(size*lh);X=px if bg else pad;Y=py if bg else pad
    im=Image.new("RGBA",(int(lw)+2*X,h*len(L)+2*Y),(0,0,0,0));d=ImageDraw.Draw(im)
    if bg:d.rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=bg)
    for i,x in enumerate(L):
        xx=X+(0 if al=="l" else (lw-f.getlength(x))/2);d.text((xx,Y+dy+i*h+(h-size*1.25)/2),x,font=f,fill=col,stroke_width=st,stroke_fill=sc)
    return np_rgba(im)
class Sub:
    """chữ chạy theo từng từ, trong khung nền đặc"""
    def __init__(s,seg,col,hi,bg,fn="BVP-SemiBold",size=58,y=1545,w=900,maxw=9):
        s.c=[];s.y=y
        for q in seg:
            ws=q['sub'].split();wt=[len(x)+1.6+(4.5 if x[-1] in ".?!:" else 2.2 if x[-1]=="," else 0) for x in ws];tot=sum(wt)-(wt[-1]-len(ws[-1])-1.6);t=q['a'];tm=[]
            for a in wt:tm.append(t);t+=a/tot*(q['b']-q['a'])
            ch=[];cur=[]
            for i,x in enumerate(ws):
                cur.append(i)
                if (len(cur)>=4 and x[-1] in ".?!,:" and len(ws)-i-1!=1) or len(cur)>=maxw and len(ws)-i-1>2:ch.append(cur);cur=[]
            if cur:ch.append(cur)
            for n,c in enumerate(ch):s.c.append(s.mk([ws[i] for i in c],[tm[i] for i in c],tm[ch[n+1][0]] if n+1<len(ch) else q['b']+.3,col,hi,bg,fn,size,w))
    def mk(s,ws,tm,end,col,hi,bg,fn,size,w):
        f=F(fn,size);sp=f.getlength(" ");L=[[]];x=0;tw=f.getlength(' '.join(ws));nl=math.ceil(tw/w);w=min(w,tw/nl*1.0+max(f.getlength(q) for q in ws)*.62) if nl>1 else w
        for i,q in enumerate(ws):
            l=f.getlength(q)
            if x+l>w and L[-1]:L.append([]);x=0
            L[-1].append((i,x,l));x+=l+sp
        lw=max(l[-1][1]+l[-1][2] for l in L);h=int(size*1.3);px,py=34,18;IM=[]
        for c in (col,hi):
            im=Image.new("RGBA",(int(lw)+2*px,h*len(L)+2*py),(0,0,0,0));d=ImageDraw.Draw(im)
            if bg:d.rounded_rectangle((0,0,im.width-1,im.height-1),24,fill=bg)
            R=[]
            for j,l in enumerate(L):
                o=(lw-(l[-1][1]+l[-1][2]))/2
                for i,a,b in l:d.text((px+o+a,py+j*h-size*.02),ws[i],font=f,fill=c);R.append((int(px+o+a)-3,py+j*h,int(px+o+a+b)+3,py+j*h+h))
            IM.append(np_rgba(im))
        return dict(a=tm[0]-.05,b=end,tm=tm,im=IM,R=R)
    def ve(s,fr,t):
        for c in s.c:
            if c['a']<=t<c['b']:
                o=c['im'][0].copy()
                for i,x in enumerate(c['tm']):
                    if t>=x:a,b,e,g=c['R'][i];o[b:g,a:e]=c['im'][1][b:g,a:e]
                blit(fr,o,W/2-o.shape[1]/2,s.y-o.shape[0]/2,min(1,(t-c['a'])/.12));return
# hiệu ứng
class Mua:
    def __init__(s,n=110,seed=1):
        r=np.random.default_rng(seed);s.x=r.uniform(-100,W+200,n);s.y=r.uniform(0,H,n);s.v=r.uniform(1500,2400,n);s.l=r.uniform(26,60,n)
    def ve(s,fr,t,g=.5):
        o=np.zeros((H//2,W//2),np.uint8)
        for x,y,v,l in zip(s.x,s.y,s.v,s.l):
            yy=(y+v*t)%(H+100)-50;xx=x-(yy*.12);cv2.line(o,(int(xx/2),int(yy/2)),(int((xx-l*.12)/2),int((yy+l)/2)),150,1,cv2.LINE_AA)
        o=cv2.resize(o,(W,H));fr[:]=cv2.add(fr,cv2.merge([(o*g).astype(np.uint8)]*3))
_rn=np.random.default_rng(5);_nz=cv2.GaussianBlur(np.tile(cv2.resize(_rn.random((40,20)).astype('float32'),(160,320),interpolation=cv2.INTER_CUBIC),(2,1)),(0,0),3)
_n2=cv2.GaussianBlur(np.tile(cv2.resize(_rn.random((90,40)).astype('float32'),(160,320),interpolation=cv2.INTER_CUBIC),(2,1)),(0,0),1.5)
def khoi(fr,x,y,t,w=340,h=620,col=(60,60,225),g=.8):
    """khói bốc lên từ điểm (x,y)"""
    yy,xx=np.mgrid[0:160,0:80].astype('float32');u=1-yy/160
    sway=8*np.sin(u*5+t*1.7)*u+5*np.sin(u*11-t*2.3)*u;d=np.abs(xx-40-sway)/(3+17*u)
    o1=int(t*46)%320;o2=int(t*78)%320
    n=_nz[o1:o1+160,20:100]*.6+_n2[o2:o2+160,40:120]*.7
    a=np.clip(1-d,0,1)**1.3*np.clip(n*1.9-.35,0,1)*np.clip(u*14,0,1)*np.clip((1-u)*1.7,0,1)
    a=cv2.resize((np.clip(a*g,0,1)*255).astype(np.uint8),(w,h),interpolation=cv2.INTER_CUBIC);o=np.dstack([np.full_like(a,c) for c in col]+[a]);blit(fr,o,x-w/2,y-h)
def vet(fr,k=.45):
    global _vg
    try:_vg
    except NameError:
        yy,xx=np.mgrid[0:H//8,0:W//8];r=np.hypot((xx-W/16)/(W/16),(yy-H/16)/(H/16));_vg=cv2.resize((255*(1-k*np.clip(r-.55,0,1))).astype(np.uint8),(W,H));_vg=cv2.merge([_vg]*3)
    return cv2.multiply(fr,_vg,scale=1/255)
_yy,_xx=np.mgrid[0:H//4,0:W//4].astype('float32')
def gon(im,t,rings=(),amp=5,k=1):
    """mặt nước: gợn lăn tăn + vòng sóng (x,y,t0,sức)"""
    dx=np.sin(_yy*.11*k+t*1.5)*.6+np.sin(_xx*.07*k+_yy*.05*k-t*1.1)*.7;dy=np.sin(_xx*.09*k+t*1.3)*.6+np.sin(_yy*.13*k-_xx*.04*k+t*.9)*.6
    dx*=amp/4;dy*=amp/4;L=0
    for x,y,t0,g in rings:
        q=t-t0
        if 0<q<3.5:
            r=np.hypot(_xx-x/4,_yy-y/4)+1e-3;w=r-q*62;e=np.exp(-(w/9)**2)*g*np.exp(-q*.9);v=np.sin(w*.55)*e;dx=dx+v*(_xx-x/4)/r*2.2;dy=dy+v*(_yy-y/4)/r*2.2;L=L+v
    mx=cv2.resize((_xx+dx).astype("float32"),(W,H))*4;my=cv2.resize((_yy+dy).astype("float32"),(W,H))*4;o=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if not np.isscalar(L):
        l=cv2.resize(np.asarray(L,"float32"),(W,H));o=cv2.add(o,cv2.merge([(np.clip(l,0,1)*70).astype(np.uint8)]*3))
    return o
# ---------- âm ----------
hz=lambda m:440*2**((m-69)/12)
class Nhac:
    def __init__(s,D,seed=1):s.D=D;s.N=int(S*D);s.R=np.random.default_rng(seed);s.m=np.zeros((s.N,2));s.x=np.zeros((s.N,2))
    def add(s,b,x,t,g=1,p=0):
        i=int(t*S)
        if i<0 or i>=s.N:return
        x=x[:s.N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
    def pad(s,m,d):
        t=np.arange(int(d*S))/S;return sum(np.sin(2*np.pi*hz(m)*(1+e)*t+q)*a for e,q,a in((0,0,1),(.0025,1,.7),(-.0022,2,.7)))*(np.clip(t/2.8,0,1)*np.clip((d-t)/3.2,0,1))**1.3
    def pl(s,m,d=3.2,br=.8):
        t=np.arange(int(d*S))/S;f=hz(m);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.0+br*k))/k**1.5 for k in range(1,7))*np.clip(t/.006,0,1)
    def nen(s,CH,PEN,beat=(0,1.8,3.1,4.9),step=6.6,br=.8,g=1):
        T=0;k=0
        while T<s.D:
            for m in CH[k%len(CH)]:s.add(s.m,s.pad(m,step+2.8),T,.05*g,s.R.uniform(-.4,.4))
            for b in beat:
                if s.R.random()<.82:s.add(s.m,s.pl(PEN[(k*2+int(b*2)+s.R.integers(0,2))%len(PEN)],br=br),T+b+s.R.uniform(0,.04),.055*g,s.R.uniform(-.5,.5))
            T+=step;k+=1
    def noi(s,d,lo,hi):return sosfilt(butter(3,[lo,hi],'band',fs=S,output='sos'),s.R.normal(0,1,int(d*S)))
    def cop(s,t,g=.25):  # đóng dấu
        d=.35;q=np.arange(int(d*S))/S;s.add(s.x,(np.sin(2*np.pi*(70*q))*np.exp(-q*22)+.25*s.noi(d,200,2500)*np.exp(-q*60)),t,g)
    def giay(s,t,g=.10,d=.45):q=np.arange(int(d*S))/S;s.add(s.x,s.noi(d,1500,8000)*np.sin(np.pi*q/d)**1.5,t,g)
    def ting(s,t,m=81,g=.07):s.add(s.x,s.pl(m,1.8,1.2),t,g)
    def but(s,t,d,g=.035):  # tiếng bút
        q=np.arange(int(d*S))/S;s.add(s.x,s.noi(d,2500,9000)*(.45+.55*np.abs(np.sin(q*19+2*np.sin(q*5))))*np.clip(q/.05,0,1)*np.clip((d-q)/.05,0,1),t,g)
    def nuoc(s,t,g=.12):
        d=.5;q=np.arange(int(d*S))/S;f=480+900*q;s.add(s.x,np.sin(2*np.pi*np.cumsum(f)/S)*np.exp(-q*13)*np.clip(q/.004,0,1),t,g)
    def muoi(s,t,d,g=.05):
        n=int(d*90)
        for _ in range(n):
            q=np.arange(int(.02*S))/S;s.add(s.x,s.R.normal(0,1,len(q))*np.exp(-q*350),t+s.R.uniform(0,d),g*s.R.uniform(.3,1),s.R.uniform(-.4,.4))
    def moi(s,t0,t1,lo,hi,g):  # tiếng môi trường
        d=t1-t0;q=np.arange(int(d*S))/S;e=np.clip(q/1.2,0,1)*np.clip((d-q)/1.2,0,1)
        for p in(-.8,.8):x=s.noi(d,lo,hi);s.add(s.x,x/x.std()*e*(1+.25*np.sin(q*.9+p)),t0,g,p)
    def tron(s,v,out,mg=1):
        n=int(2.2*S);ir=s.R.normal(0,1,(n,2))*np.exp(-np.arange(n)/S*2.5)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:s.N] for c in(0,1)],1)
        v=np.pad(v,(0,max(0,s.N-len(v))))[:s.N];v=v/np.sqrt((v[np.abs(v)>.02]**2).mean())*.13
        fd=np.clip((s.D-np.arange(s.N)/S)/2,0,1)[:,None];b=wet(s.m*mg,.5);act=np.convolve(np.abs(v),np.ones(8000)/8000,'same')
        r=lambda x:np.sqrt((x**2).mean());b*=.13*10**(-13/20)/r(b);b*=(1-.35*np.clip(act/.05,0,1))[:,None];b=(b+wet(s.x,.2))*fd
        T_=out+".tmp.wav";sf.write(T_,np.tanh((b+v[:,None])*.95),S);subprocess.run(['ffmpeg','-v','error','-y','-i',T_,'-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','44100',out],check=True)
def xuat(k,frame,D,am,only=None,crf=23):
    if only is not None:
        T=[]
        for t in only:T.append(cv2.resize(frame(t),(270,480),interpolation=cv2.INTER_AREA))
        c=min(7,len(T))
        while len(T)%c:T.append(np.zeros_like(T[0]))
        cv2.imwrite(f"x_{k}.jpg",np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]));return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',am,'-c:v','libx264','-preset','fast','-crf',str(crf),'-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(D*FPS)):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait()
