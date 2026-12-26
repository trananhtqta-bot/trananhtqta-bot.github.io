import cv2,numpy as np
Q=dict(c40=[(347,400),(1291,404),(1315,1737),(332,1737)],c03=[(486,480),(1282,475),(1288,1583),(500,1589)],c48=[(560,696),(1214,696),(1227,1622),(554,1623)],c44=[(484,762),(1215,765),(1234,1853),(421,1836)],
f47=[(912,645),(1609,688),(1537,1637),(862,1600)],f35=[(604,780),(1259,766),(1252,1690),(600,1690)],back=[(676,825),(1249,834),(1266,1685),(630,1672)])
H,Wd=1262,900
for k,q in Q.items():
  M=cv2.getPerspectiveTransform(np.float32(q),np.float32([(0,0),(Wd,0),(Wd,H),(0,H)]))
  cv2.imwrite(f'r_{k}.png',cv2.warpPerspective(cv2.imread(k+'.jpg'),M,(Wd,H),flags=cv2.INTER_AREA))
im=cv2.imread('box1.jpg');M=cv2.getPerspectiveTransform(np.float32([(447,703),(1324,713),(1344,1383),(432,1380)]),np.float32([(0,0),(1200,0),(1200,910),(0,910)]))
cv2.imwrite('r_box.png',cv2.warpPerspective(im,M,(1200,910)))
r=[cv2.resize(cv2.imread(f'r_{k}.png'),(400,561)) for k in Q]+[cv2.resize(cv2.imread('r_box.png'),(400,561))]
r=[cv2.copyMakeBorder(x,4,4,4,4,0,value=(255,0,255)) for x in r]
cv2.imwrite('s.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]))
