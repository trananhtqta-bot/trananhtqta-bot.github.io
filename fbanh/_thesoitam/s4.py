"""7h30 28/12/2026: Ban vua cam dien thoai len, de lam gi? La 46. Nen kem sang, cam san ho, dien thoai ve bang code."""
from common import *
import eng
vo=Voice('v4',{0:.35,1:.3,2:.45,3:.35,4:.5,5:.4,6:.35});V=vo;END=vo.end+1.6
COR=(214,84,52);DK=(38,52,48)
def tx(ls,font,size,col=DK,sh=0,**k): # chu tren nen sang: *chu* mau cam san ho
  g=eng.GOLD;eng.GOLD=COR;r=text(ls,font,size,col=col,sh=sh,**k);eng.GOLD=g;return r
_n={}
def nen(t,a=(255,246,230),b=(252,214,186)):
  if (a,b) not in _n:
    u=(np.linspace(0,1,480)[:,None]+.25*np.linspace(0,1,270)[None])/1.25;c=np.array(a[::-1])*(1-u[...,None])+np.array(b[::-1])*u[...,None];_n[(a,b)]=cv2.resize(c.astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255).astype('uint8')
  return _n[(a,b)].copy()
_sun=None
def sun(fr,x,y,al=1.):
  global _sun
  if _sun is None:
    s=420;Y,X=np.mgrid[-s:s,-s:s];r=np.sqrt(X*X+Y*Y);a=np.clip(150-r,0,1)+.35*np.exp(-np.clip(r-150,0,None)/90)*(r>150);a*=np.clip((s-r)/80,0,1);a=np.clip(a,0,1)[...,None];c=np.array([92,176,250]);_sun=((c*a).astype('uint8'),np.repeat((a*255).astype('uint8'),3,2))
  blit(fr,_sun,x,y,al=al)
_p={}
def man(gio,kind,lan=0):
  """anh dien thoai (BGR nhan san, alpha) 560x1150"""
  k=(gio,kind,lan)
  if k in _p:return _p[k]
  S=2;w,h=560,1150;im=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(im);R=lambda x0,y0,x1,y1,r,c:d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],r*S,fill=c)
  R(0,0,w-1,h-1,78,(32,38,44,255));R(16,16,w-17,h-17,64,(63,120,128,255) if kind!='luot' else (246,246,244,255))
  T=lambda x,y,s,f,z,c,an='mm':d.text((x*S,y*S),s,font=F(f,z*S),fill=c+(255,),anchor=an)
  wh=(255,255,255)
  if kind!='luot':
    for i in range(90):d.rectangle([16*S,(700+i*4)*S,(w-17)*S,(704+i*4)*S],fill=(63-i//4,120-i//3,128-i//3,255)) if 0 else None
    T(w/2,230,gio,'b',150,wh);T(w/2,345,'Thứ Hai, 28 tháng 12','s',32,(222,238,236))
  R(w/2-58,40,w/2+58,70,15,(20,24,28,255))
  def card_(y,t1,t2,h_=150):
    R(44,y,w-44,y+h_,34,(250,248,243,255));T(76,y+48,t1,'b',30,DK,'lm');T(76,y+100,t2,'s',31,(84,96,92),'lm')
  if kind=='hoi':card_(470,'Bạn vừa cầm máy lên','Để làm gì ấy nhỉ?')
  if kind=='bao':card_(470,'Báo thức','Dậy thôi nào!');R(120,660,w-120,750,45,COR+(255,));T(w/2,705,'Tắt','b',38,wh)
  if kind=='nhan':card_(470,'Nhóm gia đình','Cả nhà dậy chưa?');card_(640,'Nhóm công việc','Sáng nay họp nhé')
  if kind=='trong':T(w/2,620,'?','b',260,(255,226,190));T(w/2,850,'Định tìm gì ấy nhỉ','s',38,wh)
  if kind=='visao':card_(470,'Mình cầm lên vì sao?','Biết rồi, thì cứ dùng thôi.')
  if kind=='luot':
    T(w/2,120,gio,'b',44,DK)
    for i,c in enumerate(((236,196,160),(160,200,190),(228,170,150))):
      y=170+i*320;R(40,y,w-40,y+215,26,c+(255,));R(40,y+232,360,y+254,11,(205,208,204,255));R(40,y+268,260,y+290,11,(222,224,220,255))
  R(w/2-85,h-48,w/2+85,h-40,4,(255,255,255,255) if kind!='luot' else (60,66,64,255))
  im=im.resize((w,h),Image.LANCZOS);_p[k]=prem(im);return _p[k]
_ps={}
def phone(fr,m,cx,cy,w,ry=0,rx=0,rz=0,z=0,al=1.):
  c,a=m;hh,ww=c.shape[:2];h=w*hh/ww;x,y=w/2,h/2
  if 's' not in _ps:_ps['s']=cv2.GaussianBlur(np.pad(cv2.resize(a,None,fx=.25,fy=.25),((25,25),(25,25),(0,0))),(0,0),10)
  s=_ps['s'];e=100*w/560;S=proj([(-x-e,-y-e,0),(x+e,-y-e,0),(x+e,y+e,0),(-x-e,y+e,0)],cx+14,cy+40,z+20,rx,ry,rz);q,p=s.shape[:2];quad(fr,None,s,[(0,0),(p,0),(p,q),(0,q)],S,al*.4)
  quad(fr,c,a,[(0,0),(ww,0),(ww,hh),(0,hh)],proj([(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)],cx,cy,z,rx,ry,rz),al)
def tu(i,w,n=0):
  L=V.L[i];k=0
  for c in V.cap:
    if L['a']-.1<=c[0]<=L['b']:
      for x,y in zip(c[2],c[3]):
        if x.lower().strip('.,?')==w:
          if k==n:return y
          k+=1
  raise KeyError(w)
D0=tu(0,'để')
def hook(t,T):
  fr=nen(t);sun(fr,935,175-10*t,.8)
  e=eo(t,-.35,.5)
  blit(fr,tx(['Bạn vừa cầm','điện thoại lên'],'lora',112),540,372,sc=1+.03*(1-eo(t,0,.4)))
  if t>D0:blit(fr,tx(['*Để làm gì?*'],'lora',132),540,590,al=ss(t,D0,D0+.1),sc=.75+.25*back(t,D0,D0+.35))
  box(fr,745,1130+7*math.sin(t*1.3),500,ry=-26+8*math.sin(t*.9),rx=-10)
  phone(fr,man('6:30','hoi'),330,1390-330*e+6*math.sin(t*1.7),340,ry=16-10*e+4*math.sin(t*1.2),rz=-5+2*math.sin(t))
  return fr
B=V[1][0]
M=[(B-.1,'6:30','bao'),(tu(1,'bảy')-.05,'7:00','nhan'),(tu(1,'chín')-.05,'9:00','luot'),(V[2][0]-.05,'12:00','trong')]
def dem(t,T):
  tt=t+B-.1;i=max(j for j,m in enumerate(M) if m[0]<=tt+1e-6);q=tt-M[i][0]
  pr=(i+min(q/1.2,1))/4;fr=nen(t,(255,250,238),(255,226,196) if i<3 else (250,200,160))
  sun(fr,130+820*pr,400-250*math.sin(math.pi*(.12+.62*pr)),.8)
  blit(fr,tx([['Tắt báo thức','Xem tin nhắn','Lướt mạng một vòng','Ơ, định tìm gì nhỉ?'][i]],'lora',84),540,392,al=ss(q,0,.15),sc=.9+.1*back(q,0,.3))
  u=eo(q,0,.45);phone(fr,man(M[i][1],M[i][2]),540,1010+90*(1-u)-10*math.sin(min(q*3,3.14)),430,ry=(1-u)*(-22 if i%2 else 22)+4*math.sin(tt),rx=(1-u)*14,rz=(1-u)*(5 if i%2 else -5)+(2.5*math.sin(tt*5)*math.exp(-q) if i==3 else 0))
  blit(fr,pill(f'lần thứ {[1,4,11,23][i]}',COR,(255,255,255),50,40,14),840,620,al=ss(q,.1,.25),sc=.6+.4*back(q,.1,.45))
  return fr
def cau(t,T):
  fr=nen(t,(255,249,236),(246,216,190));sun(fr,935,170,.8)
  a=V[4][0]-V[3][0]+.1;h=1-ss(t,a-.35,a-.05)
  blit(fr,tx(['Hôm nay mang theo','*một câu hỏi*'],'lora',94),540,380,al=ss(t,.1,.3)*h,sc=.92+.08*back(t,.1,.5))
  g=eo(t,0,.6);phone(fr,man('12:00','trong'),540-900*g,1010,430,ry=-30*g,rz=-10*g)
  e=eo(t,.15,.95);f=ss(t,a-.35,a+.4);w=430+260*ss(t,a-.35,a+.5)+30*cl((t-a)/6)
  card(fr,'m46',540+800*(1-e),900-110*f,w,ry=180-180*f+7*math.sin(t*1.3)*(1-f)+3*math.sin(t*.9),rz=10*(1-e)+math.sin(t*.8),z=-240*math.sin(math.pi*f),sh=.4)
  return fr
G2=tu(5,'chỉ')
def biet(t,T):
  tt=t+V[5][0]-.1;fr=nen(t,(255,247,232),(250,220,188));sun(fr,150,170,.8)
  k=ss(tt,G2-.1,G2+.2)
  blit(fr,tx(['Không cần bỏ','điện thoại đâu'],'lora',98),540,370,al=ss(t,.05,.25)*(1-k))
  blit(fr,tx(['Mỗi lần cầm lên,','*biết vì sao*'],'lora',98),540,370,al=k)
  phone(fr,man('12:05','visao') if k>.5 else man('12:05','x'),400,1010+6*math.sin(t*1.4),420,ry=-12+5*math.sin(t*.8),rz=-3)
  e=eo(t,.2,.9);card(fr,'m46',800+500*(1-e),1080+6*math.sin(t*1.1+1),330,ry=-14+5*math.sin(t),rz=7,sh=.4,z=-30)
  return fr
def sp(t,T):
  m=T*.36
  if t<m:return shade(cam('box1',t,m+.3,cx=(.54,.54),cy=(.5,.5),zm=(1.02,1.14),dx=(24,-24),warm=.25,br=1.1),0,.3)
  if t<T*.68:return shade(cam('f47',t-m,T*.34+.3,cx=(.62,.64),cy=(.52,.5),zm=(1.12,1.02),dx=(-24,24),warm=.25,br=1.08),0,.3)
  return shade(cam('c48',t-T*.68,T*.34+.3,cx=(.5,.53),cy=(.52,.5),zm=(1.02,1.12),dx=(24,-24),warm=.35,br=1.06),0,.3)
def het(t,T):
  fr=nen(t,(255,248,234),(250,206,172));sun(fr,540,470,al=.9)
  for i,f in enumerate(('35','back','47')):
    e=eo(t,.05+i*.1,.8+i*.1);card(fr,f,540+(i-1)*250*e,1150-575*e+abs(i-1)*36+7*math.sin(t*1.3+i),330,ry=(1-e)*150+6*math.sin(t*.9+i),rz=(i-1)*11*e,z=20,sh=.4)
  e=eo(t,.3,.95);box(fr,540,1480-655*e+8*math.sin(t*1.1),560,ry=18-12*math.sin(t*.8),rx=-9)
  blit(fr,tx(['THẺ SOI TÂM'],'lora',92),540,1140,al=ss(t,.5,.9));blit(fr,tx(['48 câu hỏi · mỗi ngày một lá'],'s',44),540,1210,al=ss(t,.65,1.05))
  if t>.85:blit(fr,pill('Nhắn tin để đặt bộ thẻ',COR,(255,255,255),52),540,1452,al=ss(t,.85,1.05),sc=back(t,.85,1.25)*(1+.025*max(0,math.sin((t-1.2)*4.2))))
  blit(fr,tx(['Bè Gỗ Trên Sông'],'loi',46),540,1562,al=ss(t,1.1,1.5));return fr
Q=Seq([(0,hook),(B-.1,dem),(V[3][0]-.1,cau),(V[5][0]-.1,biet),(V[6][0]-.1,sp),(V[7][0]-.1,het)],END)
def tieng(fx,S,V):
  fx('bub',.05);fx('tap',D0)
  for m in M:fx('lat',m[0]-.05,.7);fx('tap',m[0]+.05,.8)
  fx('lat',S[2]+.1);fx('lat',V[4][0]-.35);fx('chuong',V[4][0]+.1,.5);fx('bub',G2,.8)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
