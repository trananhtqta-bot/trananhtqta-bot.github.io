"""7h30 29/12/2026: Dem nam giay de tu tra loi (kieu 8). La 9. Nen xanh troi, vang chanh, chu xanh dam."""
from sang import *
vo=Voice('v6',{0:5.35,1:.4,2:.35,3:.5,4:.35,5:.6,6:.5,7:.35});V=vo;END=vo.end+1.6
XD=(20,52,96);CAM=(236,96,40);VC=(255,214,74);TR=(255,255,255)
A1,B1=(150,212,246),(238,248,250);A2,B2=(255,236,150),(255,250,226)
T=lambda ls,f,s,**k:tx(ls,f,s,col=XD,nhan=CAM,**k)
tu=lambda i,w,n=0:tim(V,i,w,n)
mix=lambda a,b,u:[round((x*(1-u)+y*u)/4)*4 if u not in(0,1) else (y if u else x) for x,y in zip(a,b)]
D0=V[0][1]+.2 # bat dau dem
def may(fr,t,al=.8):
  for x,y,r,s in((160,250,64,9),(930,520,80,-7),(120,1010,72,6)):
    X=x+s*t*2
    if ('m',r) not in PH:
      im=np.zeros((int(r*3),int(r*5),4),'uint8');im[...,:3]=255;m=np.zeros(im.shape[:2],'uint8')
      for dx,dy,q in((0,0,1.),(-1.05,.32,.66),(1.1,.28,.72)):cv2.circle(m,(int(r*2.5+dx*r),int(r*1.5+dy*r)),int(r*q*.95),255,-1,cv2.LINE_AA)
      m[int(r*2.32):]=0;im[...,3]=cv2.GaussianBlur(m,(0,0),5);PH[('m',r)]=prem(im)
    blit(fr,PH[('m',r)],X,y,al=al)
def hook(t,T_):
  fr=nen(A1,B1);sun(fr,930,190-8*t,.95);may(fr,t)
  q=t-D0;c=ss(q,-.25,.15)
  blit(fr,T(['Lần gần nhất bạn','*nổi nóng,*'],'lora',104),540,330,sc=1+.03*(1-eo(t,0,.4)))
  g=tu(0,'chuyện')-.05
  if t>g:blit(fr,T(['là vì chuyện gì?'],'lora',84),540,506,al=ss(t,g,g+.15),sc=.85+.15*back(t,g,g+.35))
  x,y=540,880;p=1-cl(q/5);k=.94+.06*back(t,-.3,.3)
  cv2.circle(fr,(x,y),int(272*k),TR,-1,cv2.LINE_AA);vong(fr,x,y,272*k,p if q>0 else 1,CAM,(214,228,236))
  if q<=0:blit(fr,tx(['5'],'b',150,col=CAM),x,y-140,al=1-c)
  box(fr,x,y+52+(1340-y-52)*c+6*math.sin(t*1.4),410-20*c,ry=-22+22*math.sin(t*.9),rx=-10)
  if q>0:
    n=min(4,int(q));f=q-n;e=back(f,0,.3)
    blit(fr,tx([str(5-n)],'b',330,col=XD if n<3 else CAM),x,y+34,al=ss(f,0,.08)*(1-ss(f,.9,1.) if n<4 else 1),sc=.7+.3*e)
  return fr
def quen(t,T_):
  tt=t+V[1][0]-.1;a=tu(2,'qua')-.1;b=tu(2,'quên');u=math.sin(math.pi*cl((tt-a)/(b-a+.5)))
  fr=nen(mix(A1,(44,62,118),u),mix(B1,(120,132,186),u))
  s=cl((tt-a)/(b-a+.5));may(fr,t,.8*(1-u*.7))
  if tt<a or s>=1:sun(fr,930,190,.95)
  else:
    sun(fr,930+260*min(1,s*2.4),190+700*min(1,s*2.4)**2,.95*(1-ss(s,.2,.45)));sun(fr,150+780*s,330-170*math.sin(math.pi*s),ss(u,.35,.7),r=70,c=(250,244,214))
  h=V[2][0]-.1;k=ss(tt,h-.1,h+.15)
  blit(fr,T(['Vì chuyện gì','*ấy nhỉ?*'],'lora',112),540,370,al=ss(t,.05,.2)*(1-k),sc=.9+.1*back(t,.05,.35))
  col=(255,255,255) if u>.45 else XD
  if tt>h:blit(fr,tx(['Chuyện *nhỏ quá,*' if tt<b-.05 else 'Qua đêm là *quên mất*'],'lora',88,col=col,nhan=(255,214,74) if u>.45 else CAM),540,350,al=k)
  # bong bong chuyen cu, nho dan roi tan
  r=1-.86*ss(tt,h+.3,b+.1);pop=ss(tt,b+.15,b+.4)
  if pop<1:
    sc=max(.12,r)*(1+.5*pop)*(.75+.25*back(t,.1,.45))
    R=int(290*sc);cv2.circle(fr,(540,int(840+8*math.sin(t*2))),R,VC[::-1],-1,cv2.LINE_AA) if pop<.05 else cv2.circle(fr,(540,840),int(R*(1+1.6*pop)),VC[::-1],max(1,int(9*(1-pop))),cv2.LINE_AA)
    if pop<.05:blit(fr,tx(['chuyện','hôm đó'],'b',104,col=XD),540,840+8*math.sin(t*2),sc=sc*1.0)
  return fr
def nho(t,T_):
  tt=t+V[3][0]-.1;fr=nen((255,214,170),(255,240,214));g=tu(3,'gắt');v=tu(3,'vẫn')
  blit(fr,T(['Người bị mình gắt'],'lora',88),540,330,al=ss(t,.05,.25))
  if tt>v:blit(fr,T(['*vẫn còn nhớ*'],'lora',120),540,470,al=ss(tt,v,v+.12),sc=.8+.2*back(tt,v,v+.35))
  e=back(tt,g-.15,g+.2);j=8*math.exp(-max(0,tt-g)*4)*math.sin(tt*60)
  if tt>g-.15:
    P=[]
    for i in range(36):
      a=2*math.pi*i/36;r=(1.13 if i%2 else .93);P.append((540+j+390*r*math.cos(a)*e,800+225*r*math.sin(a)*e))
    cv2.fillPoly(fr,[np.int32(np.array(P)*8)],CAM[::-1],cv2.LINE_AA,3);blit(fr,text(['Sao chậm thế!'],'b',84,TR,sh=0),540+j,800,al=ss(tt,g-.1,g),sc=.75+.25*e)
    blit(fr,tx(['câu nói mất một giây'],'s',46,col=XD),540,1110,al=ss(tt,g+.3,g+.55))
  return fr
def cau(t,T_):
  a=V[5][0]-V[4][0]+.1;fr=nen(A2,B2);sun(fr,930,190,.9);f=ss(t,a-.4,a+.3);h=1-ss(t,a-.4,a-.05)
  blit(fr,T(['Mang theo','*một câu hỏi*'],'lora',104),540,360,al=ss(t,.05,.25)*h,sc=.92+.08*back(t,.05,.4))
  w=400+290*ss(t,a-.4,a+.45)+26*cl((t-a)/5);e=eo(t,0,.6)
  card(fr,'m09',540-700*(1-e),900-170*f,w,ry=180-180*f+7*math.sin(t*1.3)*(1-f)+3*math.sin(t*.9),rz=-9*(1-e)+math.sin(t*.8),z=-240*math.sin(math.pi*f),sh=.4)
  return fr
_nn=tu(6,'đếm');_ng=tu(6,'rồi')
def dem(t,T_):
  tt=t+V[6][0]-.1;n=cl((tt-_nn)/(_ng-_nn-.1))*5;k=n/5
  fr=nen(mix((255,176,140),A1,k),mix((255,228,204),B1,k));may(fr,t,.8*k)
  blit(fr,T(['Sắp nóng lên?'],'lora',104),540,340,al=ss(t,.05,.2)*(1-ss(tt,_nn-.1,_nn+.05)))
  blit(fr,T(['*Đếm* đủ năm giây'],'lora',98),540,340,al=ss(tt,_nn-.05,_nn+.1)*(1-ss(tt,_ng-.1,_ng)))
  blit(fr,T(['*Rồi* hãy nói'],'lora',112),540,340,al=ss(tt,_ng,_ng+.12),sc=.85+.15*back(tt,_ng,_ng+.3))
  for i in range(5):
    x=540+(i-2)*184;q=cl(n-i);cv2.circle(fr,(x*8,600*8),70*8,TR[::-1],-1,cv2.LINE_AA,3)
    if q>0:cv2.circle(fr,(x*8,600*8),int(70*8*eo(q,0,.6)),(CAM if i<2 else (244,160,60) if i<4 else (46,132,196))[::-1],-1,cv2.LINE_AA,3)
    blit(fr,text([str(i+1)],'b',72,TR if q>.2 else (170,190,206),sh=0),x,608)
  if tt>_ng+.1:blit(fr,bubble('Mình nói lại nhé.',TR,XD,62,True),540,850,al=ss(tt,_ng+.1,_ng+.25),sc=.75+.25*back(tt,_ng+.1,_ng+.45))
  card(fr,'m09',540,985+6*math.sin(t*1.2),230,ry=8*math.sin(t),rz=-4,sh=.35,al=ss(t,.1,.3)*(1-ss(tt,_ng,_ng+.15)))
  return fr
def sp(t,T_):
  m=tu(7,'mỗi')-V[7][0]+.05
  if t<m:return shade(cam('f35',t,m+.3,cx=(.5,.56),cy=(.46,.5),zm=(1.2,1.04),dx=(-26,26),warm=.2,br=1.08),0,.25)
  return shade(cam('flat',t-m,T_-m+.3,cx=(.56,.62),cy=(.42,.5),zm=(1.32,1.12),dx=(20,-20),warm=.2,br=1.1),0,.25)
def het(t,T_):
  fr=nen(A1,(255,246,206));sun(fr,540,450,.9,r=250)
  for i,f in enumerate(('44','back','35')):
    e=eo(t,.05+i*.1,.8+i*.1);card(fr,f,540+(i-1)*262*e,1150-640*e+abs(i-1)*40+7*math.sin(t*1.3+i),335,ry=(1-e)*150+6*math.sin(t*.9+i),rz=(i-1)*12*e,z=20,sh=.4)
  e=eo(t,.3,.95);box(fr,540,1480-700*e+8*math.sin(t*1.1),540,ry=-18+12*math.sin(t*.8),rx=-9)
  blit(fr,T(['THẺ SOI TÂM'],'lora',96),540,1118,al=ss(t,.5,.9));blit(fr,T(['48 câu hỏi · mỗi ngày một lá'],'s',44),540,1204,al=ss(t,.65,1.05))
  if t>.85:blit(fr,pill('Nhắn tin để đặt bộ thẻ',CAM,TR,52),540,1452,al=ss(t,.85,1.05),sc=back(t,.85,1.25)*(1+.025*max(0,math.sin((t-1.2)*4.2))))
  blit(fr,T(['Bè Gỗ Trên Sông'],'loi',46),540,1562,al=ss(t,1.1,1.5));return fr
Q=Seq([(0,hook),(V[1][0]-.1,quen),(V[3][0]-.1,nho),(V[4][0]-.1,cau),(V[6][0]-.1,dem),(V[7][0]-.1,sp),(V[8][0]-.1,het)],END)
def tieng(fx,S,V):
  fx('bub',tu(0,'chuyện'))
  for i in range(5):fx('tap',D0+i,1.1)
  fx('chuong',D0+5,.6);fx('bub',tu(2,'quên')+.2);fx('thud',tu(3,'gắt')-.05,.7);fx('lat',S[3]+.05);fx('lat',V[5][0]-.4);fx('chuong',V[5][0]+.1,.5)
  for i in range(5):fx('bub',_nn+i*(_ng-_nn-.1)/5,.6)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
