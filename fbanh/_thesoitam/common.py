from eng import *
def xf(f1,f2,u):return cv2.addWeighted(f1,1-u,f2,u,0)
class Seq:
  """shots: [(bat dau, ham(t_noi_bo,dai), kieu)], chong 0.27s"""
  def __init__(s,shots,end):s.S=shots;s.E=end
  def __call__(s,t):
    i=max(j for j,x in enumerate(s.S) if x[0]<=t+1e-6 or j==0);a,f=s.S[i][:2];b=s.S[i+1][0] if i+1<len(s.S) else s.E
    fr=f(t-a,b-a)
    if i and t-a<.27:
      p,g=s.S[i-1][:2];fr=xf(g(t-p,a-p),fr,ss(t-a,0,.27))
    return fr
def ket(t,T,faces=('40','03','44'),bgn='c48',tint=(33,77,67),head='THẺ SOI TÂM',sub='48 câu hỏi · mỗi tối một lá',gia=None,cta='Nhắn tin để đặt bộ thẻ'):
  fr=shade(bg(bgn,t,.62,tint),0,.2);dust(fr,t)
  for i,f in enumerate(faces):
    e=eo(t,.05+i*.1,.75+i*.1);x=(i-1)*245*e;card(fr,f,540+x,1200-590*e+abs(i-1)*34+8*math.sin(t*1.3+i),350,ry=(1-e)*160+7*math.sin(t*.9+i),rz=(i-1)*11*e,z=20)
  e=eo(t,.3,.95);box(fr,540,1500-660*e+8*math.sin(t*1.1),560,ry=-20+13*math.sin(t*.8),rx=-9+2*math.sin(t*.7),al=1)
  e=eo(t,.5,.95);blit(fr,text([head],'lora',92),540,1112+30*(1-e),al=e)
  e=eo(t,.65,1.1);blit(fr,text([gia or sub],'s',44),540,1196+20*(1-e),al=e)
  if t>.85:blit(fr,pill(cta,(246,200,110),(30,48,42),52),540,1452,al=ss(t,.85,1.05),sc=back(t,.85,1.25)*(1+.025*max(0,math.sin((t-1.2)*4.2))))
  e=ss(t,1.1,1.5);blit(fr,text(['Bè Gỗ Trên Sông'],'loi',46),540,1562,al=e)
  return fr
