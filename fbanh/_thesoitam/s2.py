from common import *
vo=Voice('v2',{0:.25,1:.35,2:.45,3:.45,4:.45,5:.3});V=vo;END=vo.end+1.5
NM=['03','47','35']
def ban(t):fr=shade(bg('c03',t,.6,(33,77,67)),.2,.15);dust(fr,t);return fr
def num(fr,i,x,y,al=1.,sc=1.):blit(fr,pill(str(i+1),(246,200,110),(30,48,42),70,44,12),x,y,al=al,sc=sc)
R0=V[2][0]-.1
def chon(t):
  fr=ban(t)
  blit(fr,text(['CHỌN MỘT LÁ'],'lora',128),540,360,sc=1+.05*(1-eo(t,0,.3)))
  q=text(['đừng nghĩ lâu'],'loi',62)
  blit(fr,q,540,480,al=ss(t,.3,.6)*(1-ss(t,V[1][0]-.1,V[1][0]+.1)))
  if t>V[1][0]:blit(fr,text(['chọn rồi thì *đừng đổi*'],'loi',66),540,480,al=ss(t,V[1][0],V[1][0]+.2))
  for i in range(3):
    e=eo(t,-.35+i*.09,.32+i*.09);n=[1.02,1.52,2.25][i];hop=max(0,1-abs(t-n-.15)/.22)
    x=540+(i-1)*325;card(fr,NM[i],540+(x-540)*e,830-34*hop+7*math.sin(t*1.6+i*2),300+22*hop,ry=180+9*math.sin(t*1.2+i*1.7),rx=4,rz=(i-1)*3+20*(1-e),z=0,br=1.1)
    if t>n:num(fr,i,x,1108,al=ss(t,n,n+.1),sc=back(t,n,n+.35))
  return fr
def la(i):
  a=V[2+i][0]-.1
  def f(t,T):
    tt=t+a;fr=ban(tt);u=eo(t,0,.6)
    for j in range(3):
      if j==i:continue
      # la da mo nam ben duoi/mep
      x=540+(j-1)*325;y=830
      opened=j<i;xs=540+(j-1)*470;card(fr,NM[j],x+(xs-x)*u if i==0 else xs,y,300-30*u,ry=(0 if opened else 180)+6*math.sin(tt+j),rz=(j-1)*7,z=220*u,br=.55,al=.9)
    x0=540+(i-1)*(325 if i==0 else 470);fl=ss(t,.35,1.05);w=300+405*ss(t,.1,1.0)+40*cl(t/T)
    card(fr,NM[i],x0+(540-x0)*u,830-70*u-20*u,w,ry=180-180*fl+4*math.sin(tt*.9),rx=0,rz=(i-1)*3*(1-u)+math.sin(tt*.7),z=-240*math.sin(math.pi*fl))
    num(fr,i,540,236,al=ss(t,.2,.4),sc=back(t,.2,.55));return fr
  return f
def ba(t,T):
  fr=ban(t+9)
  blit(fr,text(['Lá nào làm bạn','*chững lại?*'],'lora',96),540,370,al=ss(t,.1,.3),sc=.9+.1*back(t,.1,.45))
  for i in range(3):
    e=eo(t,i*.08,.6+i*.08);n=int((t-.8)/.7)%3 if t>.8 else -1;hop=.5-.5*math.cos(2*math.pi*cl(((t-.8)%.7)/.7)) if n==i and t<2.9 else 0
    card(fr,NM[i],540+(i-1)*335,1500-630*e-30*hop,322+26*hop,ry=(1-e)*70+6*math.sin(t+i),rz=(i-1)*3,z=-40*hop)
  return fr
def con45(t,T):
  fr=shade(cam('f35',t,T,cx=(.52,.52),cy=(.5,.52),zm=(1.02,1.14),dx=(-28,26),warm=.5),.72,.35)
  n=int(45*eo(t,.15,1.2));blit(fr,text([f'còn *{n}* câu nữa'],'lora',104),540,350,al=ss(t,.05,.2));return fr
def moi(t,T):
  if t<T*.5:return shade(cam('flat',t,T*.5+.3,cx=(.6,.42),cy=(.42,.55),zm=(1.12,1.2),dx=(16,-16),warm=.3),0,.35)
  t-=T*.5;fr=shade(cam('f47',t,T*.5+.3,cx=(.64,.65),cy=(.5,.5),zm=(1.12,1.02),dx=(24,-24),warm=.3),0,.35);return fr
Q=Seq([(0,lambda t,T:chon(t)),(R0,la(0)),(V[3][0]-.1,la(1)),(V[4][0]-.1,la(2)),(V[5][0]-.1,ba),(V[6][0]-.1,con45),(V[7][0]-.1,moi),(V[8][0]-.1,lambda t,T:ket(t,T,('47','03','35'),'c03',(60,52,38),cta='Nhắn tin để đặt bộ thẻ'))],END)
def scene(t):
  fr=Q(t);caption(fr,vo,t);return fr
