"""Do nghe dung chung cho video nen sang (tach tu s4) + tu() tim gio cua mot chu. [Lumy 28/12/2026]"""
from common import *
import eng
def tx(ls,font,size,col=(38,52,48),nhan=(214,84,52),sh=0,**k): # chu tren nen sang: *chu* mau nhan
  g=eng.GOLD;eng.GOLD=nhan;kk=('tx',nhan,tuple(ls),font,size,col,sh)
  if kk not in eng._tc:
    r=text(ls,font,size,col=col,sh=sh,**k);eng._tc.pop((tuple(ls),font,size,col,sh,'c',()),None);eng._tc[kk]=r
  eng.GOLD=g;return eng._tc[kk]
_n={}
def nen(a,b):
  a,b=tuple(int(x) for x in a),tuple(int(x) for x in b)
  if (a,b) not in _n:
    if len(_n)>60:_n.clear()
    u=(np.linspace(0,1,480)[:,None]+.18*np.linspace(0,1,270)[None])/1.18;c=np.array(a[::-1])*(1-u[...,None])+np.array(b[::-1])*u[...,None];_n[(a,b)]=cv2.resize(c.astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC).clip(0,255).astype('uint8')
  return _n[(a,b)].copy()
_sun={}
def sun(fr,x,y,al=1.,r=150,c=(250,196,72)):
  if (r,c) not in _sun:
    s=int(r*2.8);Y,X=np.mgrid[-s:s,-s:s];q=np.sqrt(X*X+Y*Y);a=np.clip(r-q,0,1)+.35*np.exp(-np.clip(q-r,0,None)/(r*.6))*(q>r);a*=np.clip((s-q)/80,0,1);a=np.clip(a,0,1)[...,None];_sun[(r,c)]=((np.array(c[::-1])*a).astype('uint8'),np.repeat((a*255).astype('uint8'),3,2))
  blit(fr,_sun[(r,c)],x,y,al=al)
def tim(V,i,w,n=0):
  L=V.L[i];k=0
  for c in V.cap:
    if L['a']-.1<=c[0]<=L['b']:
      for x,y in zip(c[2],c[3]):
        if x.lower().strip('.,?')==w:
          if k==n:return y
          k+=1
  raise KeyError(w)
def vong(fr,x,y,r,p,mau,nenm,day=26):
  """vong tron dem gio: p 0..1 phan con lai"""
  cv2.circle(fr,(int(x*8),int(y*8)),int(r*8),nenm[::-1],day,cv2.LINE_AA,3)
  if p>.002:
    A=np.radians(-90+360*np.linspace(0,p,max(3,int(160*p))));P=np.stack([x+r*np.cos(A),y+r*np.sin(A)],1);cv2.polylines(fr,[np.int32(P*8)],False,mau[::-1],day,cv2.LINE_AA,3)
