"""The minh hoa (file thiet ke cua anh) -> anh/mNN.jpg + anh/m_a.png. Chay: python3 nap_the.py 30=duong_dan.png ..."""
import sys,cv2,numpy as np
W,H=900,1306
a=np.zeros((H*2,W*2),'uint8');r=118
cv2.rectangle(a,(r,2),(W*2-r,H*2-3),255,-1);cv2.rectangle(a,(2,r),(W*2-3,H*2-r),255,-1)
for x in(r+2,W*2-r-3):
  for y in(r+2,H*2-r-3):cv2.circle(a,(x,y),r,255,-1)
cv2.imwrite('anh/m_a.png',cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA))
for s in sys.argv[1:]:
  n,f=s.split('=',1);im=cv2.imread(f);h,w=im.shape[:2];z=w/1060
  c=im[int(24*z):int(1434*z),int(46*z):int(1012*z)];cv2.imwrite(f'anh/m{int(n):02d}.jpg',cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA),[1,90])
