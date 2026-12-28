from khung9 import *
import khung9
class Tranh30(khung9.Tranh):
    """như Tranh nhưng ảnh ở thư mục a30, tên <chữ><số>.png"""
    def __init__(s,pre,n=8,d="a30"):s.I={i:cv2.imread(f"{d}/{pre}{i}.png") for i in range(1,n+1)};s.G=giay_nen(f"{d}/{pre}7.png")
    def tam(s,im,x,y,w):  # cắt cửa sổ từ một ảnh đã ghép sẵn
        o=s.I.get(0);s.I[0]=im;r=s.ve(0,x,y,w)[0];s.I[0]=o;return r
DEN=(34,30,28,255);XAM=(120,116,110,255);DOB=(196,44,34,255)
_t={}
def vien(s,sz=60,col=DEN,bg=(255,255,255,252),fn="BVP-Bold",icon=None,w=960):
    """thẻ trắng bo tròn một dòng, icon: 'loa','do','chi' """
    key=(s,sz,col,bg,icon)
    if key not in _t:
        f=F(fn,sz);l=f.getlength(s);ic=int(sz*1.35) if icon else 0;W0=int(l+ic+84);h=int(sz*2.1);assert W0<1040,(s,W0)
        im=Image.new("RGBA",((W0+10)*2,(h+12)*2),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((16,20,W0*2+16,h*2+20),h*.5,fill=(90,60,30,60));d.rounded_rectangle((4,4,W0*2,h*2),h*.5,fill=bg)
        d.text(((42+ic)*2,h),s,font=F(fn,sz*2),fill=col,anchor="lm");cx=(42+sz*.42)*2;cy=h;r=sz*.8
        if icon=="loa":
            d.rectangle((cx-r*.85,cy-r*.3,cx-r*.4,cy+r*.3),fill=col);d.polygon([(cx-r*.5,cy-r*.3),(cx+r*.05,cy-r*.75),(cx+r*.05,cy+r*.75),(cx-r*.5,cy+r*.3)],fill=col)
            for k in(.45,.85):d.arc((cx-r*k,cy-r*k,cx+r*k,cy+r*k),-48,48,fill=col,width=int(sz*.17))
        if icon in("do","chi"):d.arc((cx-r,cy-r*.85,cx+r,cy+r*.85),0,360,fill=DOB if icon=="do" else (120,120,124,255),width=int(sz*.2))
        _t[key]=np_rgba(im.resize((W0+10,h+12),Image.LANCZOS))
    return _t[key]
