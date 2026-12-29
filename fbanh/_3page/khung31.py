from khung30 import *
class Tranh31(Tranh30):
    def __init__(s,pre,n):super().__init__(pre,n,"a31")
def mat(im,p,thr=236):
    m=(im.min(2)>thr).astype(np.uint8);_,l,_a,_b=cv2.connectedComponentsWithStats(m);c=max(cv2.findContours((l==l[p[1],p[0]]).astype(np.uint8),0,2)[0],key=cv2.contourArea);o=np.zeros_like(m);cv2.drawContours(o,[c],-1,1,-1);x,y,w,h=cv2.boundingRect(c)
    return cv2.GaussianBlur(cv2.dilate(o,np.ones((3,3),np.uint8)).astype('float32'),(0,0),.8)[:,:,None],(x-1,y-1,w+2,h+2)
class May:
    """ảnh Mi có điện thoại màn trắng nhìn thẳng: dán giao diện ảnh PIL vào màn"""
    def __init__(s,im,p):
        s.im=im;s.m,(s.x,s.y,s.w,s.h)=mat(im,p)
    def dan(s,ui):
        u=cv2.resize(ui,(s.w,s.h),interpolation=cv2.INTER_AREA);o=s.im.copy();r=(slice(s.y,s.y+s.h),slice(s.x,s.x+s.w));m=s.m[r];o[r]=(o[r]*(1-m)+u*m).astype(np.uint8);return o
def song(t,muc=1,col=DOB,gio="",w=940,h=140,nen=(255,255,255,252)):
    """thẻ sóng ghi âm: chấm đỏ nhấp nháy, sóng, đồng hồ"""
    im=Image.new("RGBA",(w+12,h+14),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,12,w+8,h+12),h//2,fill=(90,60,30,60));d.rounded_rectangle((2,2,w,h),h//2,fill=nen)
    if t%1.1<.7:d.ellipse((44,h/2-15,74,h/2+15),fill=(214,40,34,255))
    f=F("BVP-Bold",56);x1=w-44-(f.getlength("00:00")+26 if gio else 0)
    for i,x in enumerate(np.arange(100,x1,18)):
        k=int(t*14)-i;a=abs(math.sin(k*1.7)+.7*math.sin(k*.63+1)+.5*math.sin(k*2.9))/2.2;z=max(4,a*muc*h*.40);d.rounded_rectangle((x,h/2-z,x+9,h/2+z),4,fill=col)
    if gio:d.text((w-44,h/2),gio,font=f,fill=DEN,anchor="rm")
    return np_rgba(im)
def bong(s,sz=54,trai=True):
    key=("bong",s,trai)
    if key not in _t2:
        f=F("BVP-Medium",sz);w=int(f.getlength(s)+88);assert w<1040,(s,w);im=Image.new("RGBA",(w+20,sz*2+44),(0,0,0,0));d=ImageDraw.Draw(im);h=sz*2;col=(255,255,255,252) if trai else (214,236,214,255);d.rounded_rectangle((12,12,w+12,h+12),44,fill=(90,60,30,60));d.rounded_rectangle((6,4,w+6,h+4),44,fill=col);x=60 if trai else w-90;d.polygon([(x,h),(x+44,h),(x+(4 if trai else 40),h+36)],fill=col);d.text((w/2+6,h/2+4),s,font=f,fill=DEN,anchor="mm");_t2[key]=np_rgba(im)
    return _t2[key]
_t2={}
_R=(np.linspace(0,1,230)**1.2)[:,None,None]
def nho(f,G):
    """hồi tưởng: ngả nâu nhạt"""
    g=cv2.cvtColor(cv2.cvtColor(f[:HC],cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f[:HC]=np.clip(f[:HC]*.35+g*np.array([.52,.62,.70]),0,255).astype(np.uint8);f[HC-230:HC]=(f[HC-230:HC]*(1-_R)+G[HC-230:HC]*_R).astype(np.uint8);return f
ms=lambda s:f"{int(s)//60:02d}:{int(s)%60:02d}"
