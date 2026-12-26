from common import *
vo=Voice('v1',{0:.2,2:.45,3:.15,4:.5,5:.35});V=vo;END=vo.end+1.5
def hook(t,T):
  fr=shade(cam('back',t+.3,T+.3,cx=(.56,.56),cy=(.5,.5),zm=(1.02,1.2),dx=(-26,26),dy=(10,-10),warm=.3,br=.82),.75,.3)
  blit(fr,text(['Có một giọng nói'],'lora',98),540,352,al=1,sc=1+.04*(1-eo(t,0,.35)))
  e=back(t,.55,.95) if t>.55 else 0
  if e:blit(fr,text(['mình *CHỈ* dùng với'],'lora',84),540,476,al=ss(t,.55,.7),sc=.8+.2*e)
  a=V.L[0]['a']+1.75
  if t>a:blit(fr,text(['*NGƯỜI NHÀ*'],'lora',136),540,618,al=ss(t,a,a+.12),sc=.7+.3*back(t,a,a+.4))
  return fr
def bub(t,T):
  fr=shade(bg('c44',t,.5),0,.1);a1=0;h=V[2][0]-V[1][0]
  k=ss(t,h-.05,h+.25);sh=0
  if t>h+.25:
    q=t-h-.25;sh=16*math.exp(-q*2.2)*math.sin(q*46)
  y0=-60*k
  r=1-.62*k
  blit(fr,text(['Với khách'],'s',44),290,322+y0,al=ss(t,.1,.3)*r)
  blit(fr,bubble('Dạ, em nghe đây ạ!',(243,237,225),INK,64),445,432+y0,al=ss(t,.15,.3)*r,sc=.7+.3*back(t,.15,.5))
  b=1.55
  if t>b:
    blit(fr,text(['Với người lạ'],'s',44),790,610+y0,al=ss(t,b,b+.2)*r)
    blit(fr,bubble('Không sao đâu bác ơi',(214,232,222),INK,64,True),610,722+y0,al=ss(t,b,b+.15)*r,sc=.7+.3*back(t,b,b+.35))
  if t>h:
    ov=fr.copy();ov[:]=(30,30,120);fr=cv2.addWeighted(fr,1-.28*k,ov,.28*k,0)
    blit(fr,text(['Về tới nhà'],'lora',72),540,900,al=ss(t,h,h+.2))
    c=h+.55
    if t>c:blit(fr,bubble('Nói rồi mà,\nsao cứ hỏi mãi thế?!',(176,52,40),(255,255,255),70),540+sh,1070,al=ss(t,c,c+.08),sc=1.35-.35*eo(t,c,c+.22))
  return fr
def lat(t,T):
  fr=shade(bg('c40',t+4,.55,(33,77,67)),0,.15);dust(fr,t)
  L4=V[4][0]-V[3][0];fl=1.35
  e=eo(t,0,.8);u=ss(t,fl,fl+.75);w=560+170*ss(t,fl,fl+.8)+45*cl((t-L4)/6)
  card(fr,'40',540,1700-1010*e,w,ry=180+180*u+(8*math.sin(t*1.5))*(1-u)+4*math.sin(t*.9),rx=6*(1-u),rz=-8*(1-e)+1.2*math.sin(t*.8),z=-260*math.sin(math.pi*u))
  return fr
def thuong(t,T):return shade(cam('c40',t,T,cx=(.5,.5),cy=(.5,.46),zm=(1.12,1.0),dx=(24,-24),dy=(-6,8),warm=.3,br=.95),0,.35)
def sp1(t,T):
  fr=shade(cam('box2',t,T,cx=(.55,.55),cy=(.52,.5),zm=(1.0,1.12),dx=(-24,20),warm=.5,br=1.04),.35,.35);return fr
def sp2(t,T):return shade(cam('fan',t,T,cx=(.55,.57),cy=(.5,.52),zm=(1.02,1.14),dx=(26,-22),dy=(8,-8),warm=.4,br=1.),0,.35)
def nhe(t,T):return shade(cam('c44',t,T,cx=(.5,.5),cy=(.55,.52),zm=(1.02,1.12),dx=(-26,26),dy=(8,-8),warm=.6),0,.35)
m6=V.L[6]['a']+V.L[6]['dur']*.47
Q=Seq([(0,hook),(V[1][0]-.1,bub),(V[3][0]-.12,lat),(V[5][0]-.12,thuong),(V[6][0]-.12,sp1),(m6,sp2),(V[7][0]-.12,nhe),(V[8][0]-.12,ket)],END)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
