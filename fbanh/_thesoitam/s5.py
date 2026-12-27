"""21h30 28/12/2026: Hai vo chong cung rut mot la, tra loi khac nhau. La 43. Man hinh chia doi: ho phach den ngu / xanh dem."""
from common import *
vo=Voice('v5',{0:.3,1:.2,2:.5,3:.4,4:.45,5:.5,6:.45,7:.35});V=vo;END=vo.end+1.7
def tu(i,w,n=0):
  L=V.L[i];k=0
  for c in V.cap:
    if L['a']-.1<=c[0]<=L['b']:
      for x,y in zip(c[2],c[3]):
        if x.lower().strip('.,?')==w:
          if k==n:return y
          k+=1
  raise KeyError(w)
def lop(cx,cy,c1,c0,r=900):
  X,Y=np.meshgrid(np.arange(270)*4.,np.arange(480)*4.);g=np.exp(-((X-cx)**2+(Y-cy)**2)/(2*(r*.5)**2))[...,None];a=np.array(c0[::-1])*(1-g)+np.array(c1[::-1])*g
  return cv2.resize(a.astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255)
AM=lop(150,430,(196,122,58),(58,32,28));XA=lop(930,430,(58,92,150),(16,24,48));MX=lop(540,820,(150,96,84),(34,26,44),1250)
_c={}
def nen(t,mo=0.,hop=0.,fl=0.,fr_=0.):
  """mo: 0 lien, 1 tach khe; hop: 0 chia doi, 1 hoa mau; fl/fr_: sang ben trai/phai"""
  k=(round(hop*30),round(fl*12),round(fr_*12))
  if k not in _c:
    if len(_c)>40:_c.clear()
    X=np.arange(W,dtype='float32')[None,:,None];s=np.clip((X-540)/(2+900*k[0]/30)+.5,0,1);a=AM*(.75+.4*k[1]/12)*(1-s)+XA*(.8+.5*k[2]/12)*s
    if k[0]:a=a*(1-k[0]/30*.75)+MX*(k[0]/30*.75)
    _c[k]=a.clip(0,255).astype('uint8')
  f=_c[k].copy()
  if mo>.01:
    g=int(46*mo);f[:,540-g:540+g]=(14,10,12)
  elif hop<.05:f[:,538:542]=(150,190,220)
  dust(f,t,.45);return f
def ten(fr,al=1.,y=250):
  blit(fr,text(['VỢ'],'b',52),270,y,al=al);blit(fr,text(['CHỒNG'],'b',52),810,y,al=al)
minh=lambda fr,al=1.:blit(fr,text(['tình huống minh hoạ'],'s',30,(226,216,204)),540,1520,al=.75*al)
C0=tu(0,'mà')
def hook(t,T):
  fr=nen(t);ten(fr);e=eo(t,-.4,.5);k=ss(t,C0-.1,C0+.35)
  blit(fr,text(['Cùng rút *một lá*'],'lora',112),540,400,al=1-ss(t,C0-.12,C0+.02),sc=1+.03*(1-eo(t,0,.4)))
  if t>C0:blit(fr,text(['trả lời *khác nhau*'],'lora',108),540,400,al=ss(t,C0,C0+.12),sc=.85+.15*back(t,C0,C0+.35))
  # hai tay cung mot la: hai ban cua la thuan nghich
  card(fr,'back',540-215*k,860+7*math.sin(t*1.3),470-90*k,ry=10*math.sin(t*1.1)-14*k,rz=-3*k,al=1)
  if k>.02:card(fr,'back',540+215*k,860+7*math.sin(t*1.3+1),470-90*k,ry=10*math.sin(t*1.1)+14*k,rz=3*k,al=1)
  minh(fr);return fr
def lat(t,T):
  a=V[2][0]-V[1][0]+.1;fr=nen(t,hop=.35);e=ss(t,0,.6);f=ss(t,a-.5,a+.25)
  for s in(-1,1):
    if e<.98:card(fr,'back',540+215*s*(1-e),860,380+60*e,ry=14*s*(1-e),rz=3*s*(1-e))
  card(fr,'m43',540,860-70*f,440+250*f+30*cl((t-a)/6),ry=180-180*f+3*math.sin(t*.9)*f,rz=math.sin(t*.7),z=-240*math.sin(math.pi*f),al=1 if e>=.98 else 0)
  return fr
A3=tu(3,'em');A4=tu(4,'anh')
def dap(t,T):
  tt=t+V[3][0]-.15;h=ss(tt,V[4][0]-.2,V[4][0]+.1);fr=nen(t,fl=1-h,fr_=h);ten(fr)
  card(fr,'m43',540,480,250,ry=5*math.sin(t),rz=0,z=60)
  c1,c2=V[3][0]+.05,V[4][0]+.05
  blit(fr,text(['*Có*'],'lora',150),270,470 if 0 else 760,al=ss(tt,c1+.25,c1+.4)*(1-.45*h),sc=.7+.3*back(tt,c1+.25,c1+.6))
  if tt>A3:blit(fr,bubble('Em im cả buổi,\nchờ anh hỏi.',(250,232,208),INK,50),300,985,al=ss(tt,A3,A3+.15)*(1-.45*h),sc=.75+.25*back(tt,A3,A3+.35))
  q=tu(4,'có')
  if tt>q:blit(fr,text(['*Có*'],'lora',150),810,760,al=ss(tt,q,q+.15),sc=.7+.3*back(tt,q,q+.35))
  if tt>A4:blit(fr,bubble('Anh thấy em im,\nmà ngại hỏi.',(206,222,244),INK,50,True),752,1130,al=ss(tt,A4,A4+.15),sc=.75+.25*back(tt,A4,A4+.35))
  minh(fr);return fr
_mg=tu(5,'ngại');_tl=tu(5,'thế')
def im(t,T):
  tt=t+V[5][0]-.1;m=ss(tt,V[5][0],_tl+.4);fr=nen(t,mo=m,fl=0,fr_=0);dx=26*m
  blit(fr,text(['chờ'],'lora',120),270-dx,640,al=ss(t,.15,.35));blit(fr,text(['ngại'],'lora',120),810+dx,640,al=ss(tt,_mg,_mg+.2))
  d='.'*(1+int(t*2.2)%3)
  for x,r,c,s in((270-dx,False,(250,232,208),.0),(810+dx,True,(206,222,244),.4)):blit(fr,bubble(' '+d.ljust(3)+' ',c,INK,80,r),x,850,al=ss(t,.5+s,.7+s))
  if tt>_tl-.1:
    u=ss(tt,_tl,V[5][1]);mn=int(20*60+15+u*135);blit(fr,pill(f'{mn//60}:{mn%60:02d}',(20,18,26),(250,236,210),84,50,16),540,370,al=ss(tt,_tl-.1,_tl+.15))
  sh=shade(fr,0,0);minh(sh);return sh
def giua(t,T):
  u=ss(t,.7,2.2);fr=nen(t,mo=1-ss(t,.3,1.),hop=u,fl=u,fr_=u);e=eo(t,.35,1.2)
  blit(fr,text(['*Một câu hỏi*','đặt ở giữa hai người'],'lora',84),540,380,al=ss(t,1.,1.4))
  card(fr,'back',540,-420+1290*e+7*math.sin(t*1.2),470+40*cl(t/T),ry=(1-e)*200+7*math.sin(t*.9),rz=2*math.sin(t*.8));return fr
S7=tu(7,'trước')
def sp(t,T):
  m=S7-V[7][0]+.05
  if t<m:return shade(cam('box2',t,m+.3,cx=(.55,.55),cy=(.52,.5),zm=(1.16,1.02),dx=(24,-20),warm=.5,br=.98),.2,.35)
  t-=m;R=(T-m)/2
  if t<R:return shade(cam('open',t,R+.3,cx=(.52,.52),cy=(.56,.52),zm=(1.02,1.14),dx=(-20,20),warm=.45,br=.98),.15,.35)
  return shade(cam('back',t-R,R+.3,cx=(.56,.56),cy=(.54,.5),zm=(1.18,1.04),dx=(-24,24),warm=.45,br=.98),0,.35)
K8=[c for c in V.cap if c[0]>=V[8][0]-.1][1][0]
def het(t,T):
  fr=ket(t,T,('48','back','44'),'box2',(74,44,52),sub=' ',cta='Nhắn tin để đặt bộ thẻ');k=K8-V[8][0]+.1
  blit(fr,text(['48 câu hỏi · mỗi tối một lá, hai người'],'s',44),540,1196,al=ss(t,k,k+.3));return fr
Q=Seq([(0,hook),(V[1][0]-.1,lat),(V[3][0]-.15,dap),(V[5][0]-.1,im),(V[6][0]-.1,giua),(V[7][0]-.05,sp),(V[8][0]-.1,het)],END)
def tieng(fx,S,V):
  fx('lat',C0-.05);fx('lat',V[2][0]-.45);fx('chuong',V[2][0]+.1,.5);fx('bub',A3);fx('bub',A4);fx('thud',_tl,.5);fx('lat',S[4]+.4);fx('chuong',S[4]+1.1,.6)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
