from khung_bg import *
_r=np.random.default_rng(4);HC=1230
def giay_nen(p):
    q=cv2.resize(cv2.imread(p),(1100,1757))[1440:1740];return np.vstack([q,q[::-1]]*4)[:H,:W].copy()
_z=cv2.resize(_r.random((3,9)).astype('float32'),(W,HC),interpolation=cv2.INTER_CUBIC);_a=np.clip((HC-np.arange(HC)[:,None]-_z*90)/170,0,1);MASK=(_a*_a*(3-2*_a))[:,:,None]
class Tranh:
    def __init__(s,pre,n=8):s.I={i:cv2.imread(f"a28/{pre}{i}.png") for i in range(1,n+1)};s.G=giay_nen(f"a28/{pre}7.png")
    def ve(s,n,x,y,w):
        """cửa sổ (x,y,rộng w) của ảnh gốc -> 1080x1230, mép dưới loang vào giấy"""
        im=s.I[n];h=w*HC/W;x=min(max(x,0),im.shape[1]-w);y=max(y,0);b=W/w
        o=cv2.warpAffine(im,np.float32([[b,0,-x*b],[0,b,-y*b]]),(W,HC),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if b>1.4:o=cv2.addWeighted(o,1.35,cv2.GaussianBlur(o,(0,0),2.2),-.35,0)
        f=s.G.copy();f[:HC]=(o*MASK+f[:HC]*(1-MASK)).astype(np.uint8);return f,(lambda px,py:((px-x)*b,(py-y)*b)),b
def dan(f,o,Q):
    """dán ảnh rgba o vào tứ giác Q (4 điểm màn hình: trái trên, phải trên, phải dưới, trái dưới)"""
    h,w=o.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(Q));q=cv2.warpPerspective(o,M,(W,HC),flags=cv2.INTER_AREA);a=q[:,:,3:4].astype('float32')/255*MASK
    f[:HC]=(f[:HC]*(1-a)+q[:,:,:3]*a).astype(np.uint8)
_s={}
SEGS={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg',' ':''}
def led(txt,col=(60,60,255),h=240,nen=None,mt=None,pad=34):
    """số đèn đỏ kiểu bảng điện, mt: 'len' thêm mũi tên lên"""
    key=(txt,col,h,nen,mt,pad)
    if key in _s:return _s[key]
    d=int(h*.56);g=int(h*.16);w0=len(txt)*(d+g)-g+(int(h*.62) if mt else 0);o=np.zeros((h+2*pad,w0+2*pad,4),np.uint8);o[:,:,:3]=col
    th=max(4,int(h*.13));ink=np.zeros(o.shape[:2],np.uint8);dim=ink.copy()
    def bar(m,p,q):cv2.line(m,p,q,255,th,cv2.LINE_AA)
    x=pad
    if mt:
        cx=x+int(h*.2);cy=pad+h//2;r=int(h*.2);cv2.fillPoly(ink,[np.int32([(cx,cy-r),(cx+r,cy+r*.7),(cx-r,cy+r*.7)])],255,cv2.LINE_AA);x+=int(h*.62)
    for c in txt:
        a=x+th//2;b=x+d-th//2;t=pad+th//2;m=pad+h//2;u=pad+h-th//2;e=int(th*.62)
        P=dict(a=((a+e,t),(b-e,t)),g=((a+e,m),(b-e,m)),d=((a+e,u),(b-e,u)),f=((a,t+e),(a,m-e)),b=((b,t+e),(b,m-e)),e=((a,m+e),(a,u-e)),c=((b,m+e),(b,u-e)))
        for z,(p,q) in P.items():bar(ink if z in SEGS[c] else dim,p,q)
        x+=d+g
    gl=cv2.GaussianBlur(ink,(0,0),h*.06);al=np.maximum(ink,(gl*.55).astype(np.uint8));al=np.maximum(al,(dim*.10).astype(np.uint8))
    if nen:
        bg=Image.new("RGBA",(o.shape[1],o.shape[0]),(0,0,0,0));ImageDraw.Draw(bg).rounded_rectangle((0,0,o.shape[1]-1,o.shape[0]-1),30,fill=nen);bg=np_rgba(bg);a=al[:,:,None]/255.;bg[:,:,:3]=(bg[:,:,:3]*(1-a)+np.array(col)*a).astype(np.uint8);o=bg
    else:o[:,:,3]=al
    _s[key]=o;return o
def ngang(f,P,x0,y0,x1,y1):return [P(x0,y0),P(x1,y0),P(x1,y1),P(x0,y1)]
