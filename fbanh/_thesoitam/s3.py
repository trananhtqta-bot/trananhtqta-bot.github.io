from common import *
vo=Voice('v3',{0:.2,1:.5,2:.35,3:.35,4:.35,5:.35});V=vo;END=vo.end+1.5
MS=[('Em ơi, báo giá giúp chị',0),('Chiều họp 2 giờ nhé',0),('Vâng, em gửi ngay ạ',1),('Đơn này giao chưa em?',0),('Dạ em kiểm tra liền',1),('Anh ơi gọi lại em nhé',0),('Tối có rảnh không?',0),('Ok em, mai anh gửi',1),('Gấp nhé em!!!',0)]
A1=V[1][0]
def tin(t,T):
  fr=shade(bg('box1',t,.5,(48,40,34)),.35,.1);n=0
  dr=ss(t,A1-.25,A1+.35)
  st=[-.6,-.4,-.2]+[.25+.33*i for i in range(6)]
  cnt=sum(1 for x in st if x<=t);tot=0
  for i,((m,r),s) in enumerate(zip(MS,st)):
    if t<s:continue
    later=sum(eo(t,q,q+.22) for q in st[i+1:]);y=1130-later*122;e=back(t,s,s+.3)
    if y<440:continue
    blit(fr,bubble(m,(126,184,160) if r else (243,237,225),INK,50,bool(r)),(700 if r else 390)+0,y+dr*dr*(900+90*i),al=cl((y-440)/90)*(1-dr*.9),sc=.75+.25*e,rot=dr*(9 if r else -9))
  h=1-ss(t,A1-.2,A1+.05)
  blit(fr,text(['Hôm nay bạn đã','trả lời tin nhắn của'],'lora',78),540,300,al=h)
  if h>0:blit(fr,pill(f'{min(99,int(12+t*27))} người',(205,66,48),(255,255,255),64,44,14),540,428,al=h,sc=1+.06*abs(math.sin(t*9)))
  if t>A1:
    q=t-A1;blit(fr,text(['Còn *chính mình?*'],'lora',112),540,600,al=ss(t,A1+.1,A1+.35),sc=.9+.1*eo(t,A1+.1,A1+.6))
    d='.'*(1+int(q*3)%3);blit(fr,bubble('Hôm nay mình thế nào'+'?',(243,237,225),INK,58),540,800,al=ss(t,A1+.65,A1+.85),sc=.8+.2*back(t,A1+.65,A1+1))
    blit(fr,text(['chưa trả lời'],'loi',46,(214,220,214)),540,910,al=ss(t,A1+1.1,A1+1.4))
  return fr
def hop(t,T):return shade(cam('box1',t,T,cx=(.54,.54),cy=(.5,.5),zm=(1.0,1.16),dx=(-26,26),dy=(8,-8),warm=.2,br=1.03),.25,.35)
def buoc(n,lab):
  def g(fr,t):blit(fr,pill(f'{n}  {lab}',(243,237,225),(33,77,67),62,50,18),540,310,al=ss(t,.1,.25),sc=.8+.2*back(t,.1,.45));return fr
  return g
def rut(t,T):return buoc(1,'Rút một lá')(shade(cam('fan',t,T,cx=(.55,.58),cy=(.48,.5),zm=(1.02,1.14),dx=(26,-26),warm=.3),.3,.35),t)
def doc(t,T):return buoc(2,'Đọc chậm')(shade(cam('c03',t,T,cx=(.54,.54),cy=(.48,.44),zm=(1.02,1.16),dx=(-24,24),warm=.2),.3,.35),t)
def nhin(t,T):return buoc(3,'Nhìn lại hôm nay')(shade(cam('c48',t,T,cx=(.5,.54),cy=(.5,.5),zm=(1.12,1.02),dx=(-24,24),warm=.4),.3,.35),t)
# o danh dau tren nap hop (toa do anh)
UL,UR,DL,DR=np.array([503,688]),np.array([1254,703]),np.array([505,1050]),np.array([1219,1058])
def odot(i):
  r,c=divmod(i,10);u,v=c/9,r/5;v=v*(1.0+.06*(1-v)) ;return (UL*(1-u)+UR*u)*(1-v)+(DL*(1-u)+DR*u)*v
_op={}
def mo(t,T):
  im,d=photo('open',warm=.2,br=1.05)
  if 'o' not in _op:_op['o']=im.copy()
  n=60*ss(t,.75,T-.5);w=_op['o'].copy()
  for i in range(int(math.ceil(n))):
    q=cl(n-i);p=odot(i);P=[p+[-17,-2],p+[-5,13],p+[24,-22]]
    k=[P[0]];k+= [P[0]+(P[1]-P[0])*cl(q*2.5)];
    if q>.4:k.append(P[1]+(P[2]-P[1])*cl((q-.4)/.6))
    cv2.polylines(w,[np.int32(np.array(k)*8)],False,(46,58,196),7,cv2.LINE_AA,3)
  PH[('open',False)][0]=w
  fr=shade(cam('open',t,T,cx=(.53,.53),cy=(.44,.4),zm=(1.02,1.24),dx=(-14,14),dy=(4,-4),warm=.2,br=1.05),.55,.35)
  blit(fr,text([f'*{int(n)}* / 60 tối'],'lora',96),540,225,al=ss(t,.3,.5));return fr
def gia(t,T):
  fr=shade(bg('box1',t+3,.72,(33,77,67)),.2,.15);dust(fr,t)
  e=eo(t,0,.7);u=t/T
  for i,f in enumerate(('48','40','44')):
    q=eo(t,.15+.1*i,.8+.1*i);card(fr,f,540+(i-1)*215*q,900-420*q+abs(i-1)*26,290,rz=(i-1)*10*q,ry=6*math.sin(t+i),z=60)
  box(fr,540,640+30*(1-e)+7*math.sin(t*1.2),620,ry=24-46*u,rx=-10,al=1)
  blit(fr,text(['*148.000đ*'],'lora',150),540,1000,al=ss(t,.7,.85),sc=.7+.3*back(t,.7,1.1) if t>.7 else 1)
  k=V.L[5]['dur']*.42
  if t>k:blit(fr,text(['÷ 60 tối ≈ 2.467đ mỗi tối'],'b',52),540,1130,al=ss(t,k,k+.25),sc=.9+.1*back(t,k,k+.4))
  return fr
def tang(t,T):
  if t<T*.42:return shade(cam('sh1b',t,T*.42+.3,cx=(.54,.54),cy=(.42,.5),zm=(1.0,1.08),dx=(-20,20),warm=.4),0,.35)
  t-=T*.42;return shade(cam('back',t,T*.58+.3,cx=(.56,.56),cy=(.54,.52),zm=(1.05,1.2),dx=(24,-24),warm=.4,br=1.05),0,.35)
a3=V.L[3]['a'];d3=V.L[3]['dur']
def tu(i,w):  # gio bat dau cua tu
  L=V.L[i];ws=[c for c in V.cap if L['a']-.1<=c[0]<=L['b']]
  for c in ws:
    for x,y in zip(c[2],c[3]):
      if w in x.lower():return y
  return L['a']+L['dur']*.5
Q=Seq([(0,tin),(V[2][0]-.15,hop),(V[3][0]-.1,rut),(tu(3,'đọc')-.1,doc),(tu(3,'rồi')-.05,nhin),(V[4][0]-.1,mo),(V[5][0]-.1,gia),(V[6][0]-.1,tang),(V[7][0]-.1,lambda t,T:ket(t,T,('44','48','40'),'flat' if 0 else 'c44',(70,56,38),gia='148.000đ · hộp 48 lá kèm tờ hướng dẫn',cta='Nhắn tin để đặt bộ thẻ'))],END)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
