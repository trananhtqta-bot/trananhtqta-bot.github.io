import cv2,numpy as np,json,re,difflib,math,random
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H=1080,1920;FPS=30
import os
HERE=os.path.dirname(os.path.abspath(__file__));AN=HERE+'/anh/';G=HERE+'/phong/'
def F(n,s):
  if n=='lora':f=ImageFont.truetype(G+'Lora-Variable.ttf',s);f.set_variation_by_axes([700]);return f
  if n=='loi':f=ImageFont.truetype(G+'Lora-Italic-Variable.ttf',s);f.set_variation_by_axes([600]);return f
  return ImageFont.truetype(G+{'b':'BVN-B.ttf','s':'BVN-SB.ttf'}[n],s)
CREAM=(250,243,228);GREEN=(33,77,67);GOLD=(246,200,110);INK=(41,44,41)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def eo(t,a,b):x=cl((t-a)/(b-a));return 1-(1-x)**3
def back(t,a,b):x=cl((t-a)/(b-a))-1;return 1+2.2*x**3+1.2*x*x
def prem(im):# PIL RGBA->premult BGR,alpha3
  a=np.array(im);al=a[:,:,3:4].astype('uint16');c=(a[:,:,2::-1]*al//255).astype('uint8');return np.ascontiguousarray(c),np.repeat(a[:,:,3:4],3,2)
def blit(fr,sp,x,y,al=1.,sc=1.,rot=0,anchor='c'):
  if al<=.01:return
  c,a=sp;h,w=c.shape[:2]
  if anchor=='c':x-=w/2;y-=h/2
  if sc!=1 or rot:
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);W2=int(w*max(sc,1)*1.1+20) if sc>1 or rot else w;H2=int(h*max(sc,1)*1.1+20+abs(rot)*w*.02) if sc>1 or rot else h
    M[0,2]+=(W2-w)/2;M[1,2]+=(H2-h)/2;c=cv2.warpAffine(c,M,(W2,H2));a=cv2.warpAffine(a,M,(W2,H2));x-=(W2-w)/2;y-=(H2-h)/2;h,w=H2,W2
  x,y=int(round(x)),int(round(y));x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,W),min(y+h,H)
  if x1<=x0 or y1<=y0:return
  c=c[y0-y:y1-y,x0-x:x1-x];a=a[y0-y:y1-y,x0-x:x1-x]
  if al<.995:c=cv2.convertScaleAbs(c,alpha=al);a=cv2.convertScaleAbs(a,alpha=al)
  r=fr[y0:y1,x0:x1];cv2.add(cv2.multiply(r,cv2.bitwise_not(a),scale=1/255.),c,dst=r)
_tc={}
def text(lines,font,size,col=CREAM,sh=170,lh=1.28,hl={},align='c',sblur=9):
  """lines: list[str]; hl: {word:color}"""
  k=(tuple(lines),font,size,col,sh,align,tuple(hl.items()))
  if k in _tc:return _tc[k]
  f=F(font,size);p=40;w=int(max(f.getlength(l.replace('*','')) for l in lines))+2*p;h=int(len(lines)*size*lh+size*.35)+2*p
  im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
  for i,l in enumerate(lines):
    x=(w-f.getlength(l.replace('*','')))/2 if align=='c' else p;y=p+i*size*lh
    for part in re.split(r'(\*[^*]+\*)',l) if '*' in l else [l]:
      c=GOLD if part.startswith('*') else col;part=part.strip('*');d.text((x,y),part,font=f,fill=c+(255,));x+=f.getlength(part)
  if sh:
    a=np.array(im)[:,:,3];b=cv2.GaussianBlur(a,(0,0),sblur);b=np.clip(b.astype('float32')*1.5*sh/255,0,255).astype('uint8')
    s=np.zeros((h,w,4),'uint8');s[:,:,3]=b;im=Image.alpha_composite(Image.fromarray(s),im)
  _tc[k]=prem(im);return _tc[k]
def bubble(t,bg,fg,size=46,right=False,name=None):
  k=('bb',t,bg,right,size)
  if k in _tc:return _tc[k]
  f=F('s',size);ls=t.split('\n');w=int(max(f.getlength(l) for l in ls))+84;h=int(len(ls)*size*1.35)+52
  S=2;im=Image.new('RGBA',((w+40)*S,(h+40)*S),(0,0,0,0));d=ImageDraw.Draw(im)
  d.rounded_rectangle([20*S,14*S,(20+w)*S,(14+h)*S],38*S,fill=bg+(255,))
  if right:d.polygon([((w-22)*S,(h-10)*S),((w+30)*S,(h+22)*S),((w+18)*S,(h-34)*S)],fill=bg+(255,))
  else:d.polygon([((62)*S,(h-10)*S),((10)*S,(h+22)*S),((22)*S,(h-34)*S)],fill=bg+(255,))
  im=im.resize((w+40,h+40),Image.LANCZOS);d=ImageDraw.Draw(im)
  for i,l in enumerate(ls):d.text((62,14+22+i*size*1.35),l,font=f,fill=fg+(255,))
  a=np.array(im);p=30;a=np.pad(a,((p,p),(p,p),(0,0)));b=cv2.GaussianBlur(a[:,:,3],(0,0),12);s=np.zeros_like(a);s[8:,:,3]=(b[:-8]*.4).astype('uint8')
  _tc[k]=prem(Image.alpha_composite(Image.fromarray(s),Image.fromarray(a)));return _tc[k]
def pill(t,bg,fg,size,padx=56,pady=26,font='b'):
  k=('pl',t,bg,size)
  if k in _tc:return _tc[k]
  f=F(font,size);w=int(f.getlength(t))+2*padx;h=int(size*1.3)+2*pady;im=Image.new('RGBA',(2*w,2*h),(0,0,0,0));ImageDraw.Draw(im).rounded_rectangle([0,0,2*w-1,2*h-1],h,fill=bg+(255,))
  im=im.resize((w,h),Image.LANCZOS);ImageDraw.Draw(im).text((padx,h/2),t,font=f,fill=fg+(255,),anchor='lm')
  a=np.pad(np.array(im),((30,30),(30,30),(0,0)));b=cv2.GaussianBlur(a[:,:,3],(0,0),12);s=np.zeros_like(a);s[10:,:,3]=(b[:-10]*.5).astype('uint8')
  _tc[k]=prem(Image.alpha_composite(Image.fromarray(s),Image.fromarray(a)));return _tc[k]
# ---- the 3D
TX={}
def tex(n):
  if n not in TX:
    a=np.dstack([cv2.imread(f'{AN}{n}.jpg'),cv2.imread(AN+'m_a.png',0)]) if n[0]=='m' else cv2.imread(f'{AN}k_{n}.png',-1) # 'm36' = the minh hoa so 36
    h,w=a.shape[:2]
    if n not in('box','side') and n[0]!='m':
      c=a[:,:,:3];q=int(.6*h);c[:q,:18]=c[:q,20:38][:,::-1];c[:q,-18:]=c[:q,-38:-20][:,::-1];c[:16]=c[18:34][::-1];c[-14:]=c[-30:-16][::-1]
      # canh giay sang nhe
    al=np.repeat(a[:,:,3:4],3,2);c=cv2.multiply(a[:,:,:3],al,scale=1/255.)
    L=[(c,al)]
    for _ in range(3):c,al=cv2.resize(c,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.resize(al,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);L.append((c,al))
    s=np.pad(L[3][1],((30,30),(30,30),(0,0)));s=cv2.GaussianBlur(s,(0,0),9)
    TX[n]=(L,s,w,h)
  return TX[n]
FOC=2400.
def proj(pts,cx,cy,z,rx,ry,rz):
  a,b,c=np.radians([rx,ry,rz]);Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Ry=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Rz=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]])
  P=np.asarray(pts,'float64')@(Rz@Rx@Ry).T;d=FOC/(FOC+P[:,2]+z);return np.stack([540+(P[:,0]+cx-540)*d,960+(P[:,1]+cy-960)*d],1).astype('float32')
def quad(fr,c,a,src,dst,al=1.,br=1.):
  x0,y0=np.floor(dst.min(0)).astype(int)-1;x1,y1=np.ceil(dst.max(0)).astype(int)+2;x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
  if x1-x0<2 or y1-y0<2:return
  M=cv2.getPerspectiveTransform(np.float32(src),np.float32(dst-[x0,y0]));sz=(int(x1-x0),int(y1-y0))
  if abs(cv2.contourArea(dst))<30:return
  A=cv2.warpPerspective(a,M,sz,flags=cv2.INTER_LINEAR);r=fr[y0:y1,x0:x1]
  if al<.995:A=cv2.convertScaleAbs(A,alpha=al)
  if c is None:cv2.multiply(r,cv2.bitwise_not(A),dst=r,scale=1/255.);return
  C=cv2.warpPerspective(c,M,sz,flags=cv2.INTER_LINEAR);br*=al
  if abs(br-1)>.005:C=cv2.convertScaleAbs(C,alpha=br)
  cv2.add(cv2.multiply(r,cv2.bitwise_not(A),scale=1/255.),C,dst=r)
def card(fr,face,cx,cy,w,ry=0,rx=0,rz=0,z=0,al=1.,sh=.55,br=1.,back='back',lift=1.):
  """ry=0 thay mat truoc; ry=180 thay lung"""
  front=math.cos(math.radians(ry))*math.cos(math.radians(rx))>0
  L,s,tw,th=tex(face if front else back);h=w*th/tw;x,y=w/2,h/2
  pts=[(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)]
  if sh:
    e=30*8/tw*w;q=[(-x-e,-y-e,0),(x+e,-y-e,0),(x+e,y+e,0),(-x-e,y+e,0)];S=proj(q,cx+16*lift,cy+34*lift,z+30,rx,ry,rz);hh,ww=s.shape[:2];quad(fr,None,s,[(0,0),(ww,0),(ww,hh),(0,hh)],S,al*sh)
  D=proj(pts,cx,cy,z,rx,ry,rz)
  if not front:D=D[[1,0,3,2]]
  lv=0;ww=w
  while lv<3 and L[lv][0].shape[1]>ww*1.9:lv+=1
  c,a=L[lv];hh,ww=c.shape[:2];b=br*(.62+.38*abs(math.cos(math.radians(ry))))
  quad(fr,c,a,[(0,0),(ww,0),(ww,hh),(0,hh)],D,al,b);return D
_side=np.zeros((60,60,3),'uint8');_side[:]=(56,74,40);_side=(np.linspace(1.1,.75,60)[:,None,None]*_side).astype('uint8');_full=np.full((60,60,3),255,'uint8')
def box(fr,cx,cy,w,ry=0,rx=0,rz=0,z=0,al=1.):
  L,s,tw,th=tex('box');h=w*.76;d=w*.3;x,y=w/2,h/2
  e=30*8/tw*w;S=proj([(-x-e,-y-e,d),(x+e,-y-e,d),(x+e,y+e,d),(-x-e,y+e,d)],cx+20,cy+60,z,rx,ry,rz);hh,ww=s.shape[:2];quad(fr,None,s,[(0,0),(ww,0),(ww,hh),(0,hh)],S,al*.8)
  V=lambda *p:proj(p,cx,cy,z,rx,ry,rz);sq=[(0,0),(60,0),(60,60),(0,60)]
  def face(p,b):
    D=V(*p)
    if cv2.contourArea(D,True)>0:quad(fr,_side,_full,sq,D,al,b)
  face([(x,-y,0),(x,-y,d),(x,y,d),(x,y,0)],.85);face([(-x,-y,d),(-x,-y,0),(-x,y,0),(-x,y,d)],.7);face([(-x,y,0),(x,y,0),(x,y,d),(-x,y,d)],.55);face([(-x,-y,d),(x,-y,d),(x,-y,0),(-x,-y,0)],1.15)
  D=V((-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0));lv=0 if w>560 else 1;c,a=L[lv];hh,ww=c.shape[:2];quad(fr,c,a,[(0,0),(ww,0),(ww,hh),(0,hh)],D,al);return D
# ---- anh co chieu sau
PH={}
gx,gy=np.meshgrid(np.arange(W,dtype='float32'),np.arange(H,dtype='float32'))
def grade(im,warm=0,br=1.,ct=1.06):
  l=np.arange(256,dtype='float32');l=((l/255-.5)*ct+.5)*255*br;L=np.stack([l*(1-.05*warm),l,l*(1+.04*warm)],1);return cv2.LUT(im,np.clip(L,0,255).astype('uint8')[None])
def photo(n,fx=.5,warm=.5,br=1.,edit=None):
  k=(n,edit is not None)
  if k not in PH:
    im=cv2.imread(AN+n+'.jpg')
    d=cv2.resize(cv2.imread(f'{AN}d_{n}.png',0),(im.shape[1],im.shape[0])).astype('float32')/255-.55
    PH[k]=[grade(im,warm,br),cv2.resize(d,(W//4,H//4)) if 0 else d]
  return PH[k]
def cam(n,t,T,cx=(.5,.5),cy=(.5,.5),zm=(1.,1.08),dx=(-14,14),dy=(6,-6),seed=0,**k):
  """cx,cy: tam khung theo ti le anh; zm: 1= vua chieu cao"""
  im,d=photo(n,**k);h,w=im.shape[:2];u=cl(t/T);u=u*u*(3-2*u)*.5+u*.5;m=lambda p:p[0]+(p[1]-p[0])*u
  z=m(zm)*H/h;hw,hh=W/2/z,H/2/z
  px=cl(m(cx)*w+5*math.sin(t*1.3+seed)+3*math.sin(t*2.3),hw+18,w-hw-18) if w>2*hw+36 else w/2;py=m(cy)*h+4*math.sin(t*1.1+seed*2)+2*math.sin(t*2.7);py=cl(py,hh+14,h-hh-14) if h>2*hh+28 else h/2
  x0,y0=px-hw,py-hh;M=np.float32([[1/z,0,x0],[0,1/z,y0]])
  # do sau o khung dich, 1/4 do phan giai
  sm=cv2.warpAffine(d,np.float32([[4/z,0,x0],[0,4/z,y0]]),(W//4,H//4),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);dd=cv2.resize(sm,(W,H))
  sx,sy=m(dx)+3*math.sin(t*1.7),m(dy)
  mx=(gx*float(1/z)+float(x0)).astype('float32');my=(gy*float(1/z)+float(y0)).astype('float32');dd=dd.astype('float32');cv2.scaleAdd(dd,-sx/z*2,mx,mx);cv2.scaleAdd(dd,-sy/z*2,my,my)
  return cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
BG={}
def bg(n,t,br=.5,tint=None,sat=1.):
  k=(n,br,tint)
  if k not in BG:
    im=cv2.resize(cv2.imread(AN+n+'.jpg'),(415,553)).astype('float32');d=cv2.imread(f'{AN}d_{n}.png',0)
    m=(d<{'flat':300,'sh1':300}.get(n,115)).astype('float32')
    m=cv2.erode(m,np.ones((15,15)))+1e-4;a=im*0;ww=m*0;
    for s in(9,40,120):
      g=cv2.GaussianBlur(m,(0,0),s);c=cv2.GaussianBlur(im*m[...,None],(0,0),s)/(g[...,None]+1e-6);q=np.clip((g-.12)/.3,0,1) if s<120 else np.ones_like(g);q=q*(1-ww);a+=c*q[...,None];ww+=q
    a=cv2.GaussianBlur(a,(0,0),7)*br
    if tint:a=a*.45+np.array(tint[::-1],'float32')*.55*(a.mean(2,keepdims=True)/max(a.mean(),1))**.6
    BG[k]=np.clip(a,0,255).astype('uint8')
  b=BG[k];z=(H/553)*(1.12+.03*math.sin(t*.35));M=np.float32([[z,0,540-207*z+22*math.sin(t*.3)],[0,z,960-276*z+16*math.cos(t*.27)]]);return cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype('float32');_v=1-.42*np.clip(((xx-540)/760)**2+((yy-900)/1250)**2,0,1.3)**1.5
def msk(top=0,bot=0,mid=0):
  v=_v.copy()
  if top:v*=1-top*np.clip(1-(yy/760),0,1)**.8
  if bot:v*=1-bot*np.exp(-((yy-1290)/210)**2)
  return cv2.merge([np.clip(v*255,0,255).astype('uint8')]*3)
MK={}
def shade(fr,top=0,bot=0):
  if(top,bot) not in MK:MK[(top,bot)]=msk(top,bot)
  return cv2.multiply(fr,MK[(top,bot)],scale=1/255.)
rng=random.Random(4);DU=[(rng.random()*1080,rng.random()*1920,rng.uniform(4,13),rng.random()*6,rng.uniform(8,26)) for _ in range(26)]
def _dot(r):
  s=int(r*3);y,x=np.mgrid[-s:s+1,-s:s+1];g=np.exp(-(x*x+y*y)/(r*r*.8));return (g[...,None]*np.array([120,190,235])).astype('uint8')
DS=[_dot(d[2]) for d in DU]
def dust(fr,t,k=.6):
  for (x,y,r,p,v),s in zip(DU,DS):
    n=s.shape[0];X=int(x+30*math.sin(t*.4+p))-n//2;Y=int((y-v*t)%1960-20)-n//2
    if X<0 or Y<0 or X+n>W or Y+n>H:continue
    q=fr[Y:Y+n,X:X+n];cv2.add(q,cv2.convertScaleAbs(s,alpha=k*(.5+.5*math.sin(t*1.2+p))),dst=q)
def shout(im,a):return cv2.convertScaleAbs(im,alpha=a)
# ---- loi + phu de
GL={'bè gỗ','gỗ trên','trên sông','bốn mươi','mươi lăm','mươi tám','tin nhắn','nhắn tin','trả lời','đáng nghĩ','nghĩ nhất','người thân','người ngoài','tâm trạng','chứng minh','ảnh hưởng','một trăm','trăm bốn','hành trình','nắp hộp','chính mình','còn lại','trong đó','khó chịu','một câu','một lá','một ngày','cho bè','lý do','câu đáng','sáu mươi','người khác'}
class Voice:
  def __init__(s,v,gaps,t0=.12):
    s.L=json.load(open(v+'.json'));t=t0;s.v=v
    for i,l in enumerate(s.L):l['a']=t;l['b']=t+l['dur'];t=l['b']+gaps.get(i,.32)
    s.cap=[]
    for l in s.L:
      tk=l['loi'].split();n=lambda x:re.sub(r'\W','',x.lower());A=[n(x) for x in tk];B=[n(x[0]) for x in l['ws']];T=[None]*len(tk)
      for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B).get_opcodes():
        if o=='delete' or j2==j1:continue
        a,b=l['ws'][j1][1],l['ws'][j2-1][2]
        if o=='equal':
          for q in range(i2-i1):T[i1+q]=l['ws'][j1+q][1]
        else:
          for q in range(i2-i1):T[i1+q]=a+(b-a)*q/(i2-i1)
      last=0
      for q in range(len(T)):
        if T[q] is None:T[q]=last+.18
        last=T[q]=max(T[q],last)
      # ngat cum theo dau cau, toi da 7 chu
      cur=[];gr=[]
      for q,w in enumerate(tk):
        cur.append(q)
        if w[-1] in ',.?!' and len(cur)>=3 or q==len(tk)-1:gr.append(cur);cur=[]
      out=[]
      for g in gr:
        k=max(1,math.ceil(len(g)/8));p0=0
        for c in range(1,k+1):
          if c==k:out.append(g[p0:]);break
          idl=round(len(g)*c/k);jn=' '.join(tk[q].lower() for q in g)
          def pen(i):
            pr=(tk[g[i-1]]+' '+tk[g[i]]).lower().strip('.,?!')
            return abs(i-idl)+(9 if pr in GL else 0)
          c2=min(range(max(p0+2,idl-3),min(len(g)-1,idl+4)),key=pen);out.append(g[p0:c2]);p0=c2
      for j,g in enumerate(out):
        st=l['a']+T[g[0]]-.06;en=l['a']+T[out[j+1][0]]-.06 if j+1<len(out) else l['b']+.2
        s.cap.append((max(st,l['a']-.05),en,[tk[q] for q in g],[l['a']+T[q] for q in g]))
    s.end=s.L[-1]['b']
  def __getitem__(s,i):return s.L[i]['a'],s.L[i]['b']
CF=F('b',54);CC={}
def caption(fr,vo,t,y=1300):
  for a,b,ws,ts in vo.cap:
    if a<=t<b:
      k=sum(1 for x in ts if x<=t+.03)-1;k=max(k,0);key=(id(ws),k)
      if key not in CC:
        sp=CF.getlength(' ');lens=[CF.getlength(w) for w in ws];tot=sum(lens)+sp*(len(ws)-1);rows=[list(range(len(ws)))]
        if tot>860:
          acc=0;best=min(range(1,len(ws)),key=lambda c:abs(sum(lens[:c])+sp*(c-1)-(sum(lens[c:])+sp*(len(ws)-c-1))));rows=[list(range(best)),list(range(best,len(ws)))]
        rw=[sum(lens[q] for q in r)+sp*(len(r)-1) for r in rows];w=int(max(rw))+88;h=len(rows)*74+44
        im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,h-1],30,fill=(16,30,26,178))
        for i,r in enumerate(rows):
          x=(w-rw[i])/2
          for q in r:d.text((x,22+i*74+37),ws[q],font=CF,fill=(GOLD if q==k else (255,255,255) if q<k else (214,220,214))+(255,),anchor='lm');x+=lens[q]+sp
        CC[key]=prem(im)
      blit(fr,CC[key],540,y,al=ss(t,a,a+.1),sc=.94+.06*eo(t,a,a+.16));return
def render(name,scene,vo,T,only=None):
  import subprocess
  if only is not None:
    r=[]
    for t in only:r.append(cv2.resize(scene(t),(360,640),interpolation=cv2.INTER_AREA));cv2.putText(r[-1],f'{t:.2f}',(6,20),0,.6,(0,0,255),2)
    while len(r)%6:r.append(r[0]*0)
    cv2.imwrite(f'p_{name}.jpg',np.vstack([np.hstack(r[i:i+6]) for i in range(0,len(r),6)]),[1,88]);return
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',f'{name}.tmp.mp4'],stdin=subprocess.PIPE)
  for i in range(int(T*FPS)):
    p.stdin.write(cv2.cvtColor(scene(i/FPS),cv2.COLOR_BGR2RGB).tobytes())
    if i%150==0:print(name,i,flush=True)
  p.stdin.close();assert p.wait()==0;import os;os.rename(f'{name}.tmp.mp4',f'{name}_im.mp4')
