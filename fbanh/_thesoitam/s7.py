"""21h30 29/12/2026: Cau nao kho tra loi nhat (kieu 6). La 36. Tim than, anh den vang; tuong 48 la, den roi di tim."""
from sang import *
vo=Voice('v7',{0:.45,1:.35,2:.35,3:.55,4:.6,5:.35,6:.55,7:.5,8:.45});V=vo;END=vo.end+1.7
tu=lambda i,w,n=0:tim(V,i,w,n)
X4,Y4=np.meshgrid(np.arange(270,dtype='float32')*4,np.arange(480,dtype='float32')*4)
_b={}
def nen(t,x=540,y=780,r=620,m=1.,c1=(112,74,118),c0=(20,14,34)):
  k=(int(x)//12,int(y)//12,int(r)//20,int(m*20),c1)
  if k not in _b:
    if len(_b)>50:_b.clear()
    g=m*np.exp(-((X4-x)**2+(Y4-y)**2)/(2*(r*.62)**2))[...,None];_b[k]=cv2.resize((np.array(c0[::-1])*(1-g)+np.array(c1[::-1])*g).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255).astype('uint8')
  f=_b[k].copy();dust(f,t,.5);return f
# tuong 48 la: 8 cot x 6 hang
CW,CH=236,342;GW,GH=CW+22,CH+22;WL=None;C36=(3.5*GW-GW*0+0,4.5*GH) # la 36: hang 5, cot 4
def tuong():
  global WL
  if WL is None:
    WL=np.zeros((6*GH,8*GW,3),'uint8');WL[:]=(30,14,22)
    for i in range(48):
      a=cv2.imread(f'{AN}m{i+1:02d}.jpg');m=cv2.imread(AN+'m_a.png',0);m=cv2.resize(m,(a.shape[1],a.shape[0]))
      if i==2:
        a=cv2.imread(AN+'k_03.png',-1);m=a[...,3];a=a[...,:3]
      a=cv2.resize(a,(CW,CH),interpolation=cv2.INTER_AREA);m=(cv2.resize(m,(CW,CH),interpolation=cv2.INTER_AREA)/255.)[...,None]
      y,x=(i//8)*GH+11,(i%8)*GW+11;WL[y:y+CH,x:x+CW]=(a*m+WL[y:y+CH,x:x+CW]*(1-m)).astype('uint8')
  return WL
def spot(fr,x,y,r,nen_=.16,mau=(1.,.9,.72)):
  g=np.clip(nen_+(1.05-nen_)*np.exp(-((X4-x)**2+(Y4-y)**2)/(2*(r*.6)**2)),0,1);M=cv2.resize(np.dstack([g*(mau[2]+.12*(1-g)),g*mau[1],g*mau[0]]).astype('float32'),(W,H));return cv2.convertScaleAbs(fr.astype('float32')*M)
G=tu(0,'câu',1)
def hook(t,T):
  w=tuong();z=.98+.10*cl(t/T);u=cl(t/T);u=u*u*(3-2*u)
  cx=GW*(3.0+1.1*u)+GW*.5*math.sin(t*.9);cy=GH*(2.55+.75*u)
  M=np.float32([[z,0,540-cx*z],[0,z,960-cy*z]]);fr=cv2.warpAffine(w,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
  sx=540+330*math.sin(t*1.9+.4);sy=905+190*math.sin(t*2.7);fr=spot(fr,sx,sy,390,.2)
  d=np.clip((640-yy[:,:1])/260,0,1)[...,None]*.86;fr=(fr*(1-d)+np.array([34,14,20])*d).astype('uint8')
  k=ss(t,G-.1,G+.05)
  blit(fr,text(['*48* câu hỏi'],'lora',138),540,360,al=1-k,sc=1+.04*(1-eo(t,0,.35)))
  blit(fr,text(['Câu nào','*khó trả lời nhất?*'],'lora',112),540,372,al=k,sc=.88+.12*back(t,G-.1,G+.25))
  box(fr,540,1030+6*math.sin(t*1.3),430,ry=-24+17*t/1.5*.6,rx=-10,al=1)
  return fr
def gat(t,T):
  tt=t+V[1][0]-.1;g=tu(1,'gật');q=tt-g;fr=nen(t,540,800);e=eo(t,0,.45)
  rx=24*math.sin(q*2*math.pi*1.7)*math.exp(-q*.7) if q>0 else 0
  card(fr,'m02',540+760*(1-e),800,560,rx=rx,ry=5*math.sin(t)+30*(1-e),rz=6*(1-e),sh=.5)
  if q>0:blit(fr,pill('gật đầu liền',(246,200,110),(44,26,50),60,50,16),540,300,al=ss(q,0,.12),sc=.7+.3*back(q,0,.35))
  return fr
def nghi(t,T):
  tt=t+V[2][0]-.1;g=tu(2,'ngồi');fr=nen(t,540,800,c1=(70,76,124));e=eo(t,0,.45)
  card(fr,'m25',540-760*(1-e),800,560,rz=-6*(1-e)+4*math.sin(t*1.1),ry=-30*(1-e)+6*math.sin(t*.8),z=60*t,sh=.5)
  if tt>g:blit(fr,pill('ngồi nghĩ'+'.'*(1+int((tt-g)*3)%3),(206,214,244),(30,28,58),60,50,16),540,300,al=ss(tt,g,g+.12),sc=.7+.3*back(tt,g,g+.35))
  return fr
U=tu(3,'úp');DX=tu(3,'đọc')
def up(t,T):
  tt=t+V[3][0]-.1;f=ss(tt,DX-.65,DX-.1);h=ss(tt,U-.05,U+.35);fr=nen(t,540,820,m=1-.55*h);e=eo(t,0,.4)
  jit=4*math.sin(tt*38)*ss(tt,U-.4,U-.1)*(1-h)
  card(fr,'m36',540+jit,820+700*(1-e),580-60*h,ry=180-180*f+180*h,rz=2*math.sin(t)-5*h,z=-240*math.sin(math.pi*max(f*(f<1),h*(h<1))),sh=.5,br=.86)
  if h>.5:blit(fr,text(['úp lại'],'loi',96),540,330,al=ss(tt,U+.15,U+.35))
  return fr
def la36(t,T):
  f=ss(t,.0,.65);fr=nen(t,540,760,760,m=.6+.6*f,c1=(150,104,84));e=ss(t,0,.8)
  card(fr,'m36',540,820-55*e,520+190*e+30*cl(t/T),ry=360-180*(1+f)+3*math.sin(t*.9),rz=-5*(1-f)+math.sin(t*.7),z=-240*math.sin(math.pi*f),sh=.55);return fr
XL=tu(6,'xin')
def hai(t,T):
  tt=t+V[5][0]-.1;fr=nen(t,540,700,c1=(104,62,92));n=tu(5,'nhanh');b=V[6][0]
  def thanh(y,ten,p,mau,al):
    if al<=.01:return
    blit(fr,text([ten],'b',58),540,y,al=al);x0,x1,h=170,910,40
    o=fr.copy();cv2.rectangle(o,(x0,y+70),(x1,y+70+h),(74,52,64),-1,cv2.LINE_AA);cv2.circle(o,(x0,y+90),20,(74,52,64),-1,cv2.LINE_AA);cv2.circle(o,(x1,y+90),20,(74,52,64),-1,cv2.LINE_AA)
    if p>0:
      xe=int(x0+(x1-x0)*p);c=mau[::-1];cv2.rectangle(o,(x0,y+70),(xe,y+70+h),c,-1);cv2.circle(o,(x0,y+90),20,c,-1,cv2.LINE_AA);cv2.circle(o,(xe,y+90),20,c,-1,cv2.LINE_AA)
    cv2.addWeighted(o,al,fr,1-al,0,dst=fr)
  thanh(360,'Biết mình sai',eo(tt,n-.1,n+.35),(246,200,110),ss(t,.05,.25))
  pl=.34*cl((tt-XL)/(V[6][1]-XL+.3));thanh(620,'Nói ra hai chữ',pl,(226,112,92),ss(tt,b,b+.25))
  if tt>n+.2:blit(fr,text(['xong'],'loi',60,(246,200,110)),540,530,al=ss(tt,n+.2,n+.32)*(1-ss(tt,b-.05,b+.1)))
  if tt>XL-.1:
    k=cl((tt-XL)/1.3);blit(fr,text(['xin lỗi...'],'loi',200),540,980,al=.25+.6*k,sc=.72+.28*k)
  return fr
CU=tu(7,'cứ')
def nham(t,T):
  tt=t+V[7][0]-.1;k=ss(tt,CU-.1,CU+.15);fr=nen(t,540,960,680,m=.95,c1=(140,96,66),c0=(16,14,38))
  sun(fr,890,225,ss(t,0,.5)*.9,r=62,c=(246,232,196))
  blit(fr,text(['Tối nay chưa nói,','*cũng không sao*'],'lora',88),540,440,al=ss(t,.05,.3)*(1-k))
  blit(fr,text(['Cứ *nghĩ sẵn*','trong đầu'],'lora',100),540,440,al=k,sc=.94+.06*back(tt,CU-.1,CU+.3))
  e=eo(t,0,.8);card(fr,'m36',540,960+300*(1-e),470,rx=-46+3*math.sin(t*.8),rz=-9+10*cl(t/T),ry=4*math.sin(t*.7),sh=.7,br=1.1);return fr
MO=tu(8,'mở');RU=tu(8,'rút')
def sp(t,T):
  tt=t+V[8][0]-.05
  if tt<MO-.05:
    fr=shade(cam('sh2',t,MO-V[8][0]+.3,cx=(.5,.5),cy=(.36,.44),zm=(1.1,1.24),dx=(-18,18),warm=.4,br=.72),.85,.4)
    blit(fr,text(['Còn với bạn?'],'lora',112),540,330,al=ss(t,.05,.25));return fr
  if tt<RU-.05:return shade(cam('open',tt-MO+.05,RU-MO+.3,cx=(.54,.54),cy=(.42,.62),zm=(1.12,1.3),dx=(20,-20),warm=.5,br=.95),.1,.35)
  return shade(cam('fan',tt-RU+.05,V[9][0]-RU+.3,cx=(.6,.56),cy=(.54,.5),zm=(1.3,1.1),dx=(-24,24),warm=.5,br=.95),0,.35)
def het(t,T):
  return ket(t,T,('35','48','47'),'open',(74,48,92),gia='148.000đ · 48 lá kèm tờ hướng dẫn',cta='Nhắn tin để đặt bộ thẻ')
Q=Seq([(0,hook),(V[1][0]-.1,gat),(V[2][0]-.1,nghi),(V[3][0]-.1,up),(V[4][0]-.35,la36),(V[5][0]-.1,hai),(V[7][0]-.1,nham),(V[8][0]-.05,sp),(V[9][0]-.1,het)],END)
def tieng(fx,S,V):
  fx('thud',.02,.6);fx('lat',G-.1);fx('lat',S[1]);fx('bub',tu(1,'gật'));fx('lat',S[2]);fx('bub',tu(2,'ngồi'),.7);fx('lat',DX-.6);fx('lat',U);fx('thud',U+.3,.6);fx('lat',S[4]);fx('chuong',V[4][0]+.1,.5);fx('tap',tu(5,'nhanh')+.2);fx('chuong',CU,.4);fx('lat',MO-.05);fx('lat',RU-.05)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
