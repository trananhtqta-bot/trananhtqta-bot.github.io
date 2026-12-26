import cv2,numpy as np,onnxruntime as ort
W,H=900,1262
base=cv2.imread('r_c40.png');sf=cv2.SIFT_create(3000);g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
m=np.zeros((H,W),'uint8');m[int(.6*H):,:]=255;m[:260,:]=255
kb,db=sf.detectAndCompute(g(base),m)
def norm(x):
  # chia anh sang tan so thap cua nen giay (nua tren), keo xuong duoi
  s=cv2.resize(x,(225,316));s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((23,23),'uint8'));top=s[:175].astype('float32')
  top=cv2.GaussianBlur(cv2.copyMakeBorder(top,40,40,40,40,cv2.BORDER_REPLICATE),(0,0),18)[40:-40,40:-40]
  il=np.vstack([top,np.repeat(top[-1:]*.5+top[-1:].mean((0,1))*.5,316-175,0)]);il=cv2.GaussianBlur(il,(0,0),8)
  il=cv2.resize(il,(W,H));tgt=np.array([222,236,243],'float32')
  return np.clip(x*(tgt/il)**.92,0,255).astype('uint8')
B=norm(base);r=62
al=np.zeros((H*2,W*2),'uint8');i=5
cv2.rectangle(al,(r*2,i),(W*2-r*2,H*2-i),255,-1);cv2.rectangle(al,(i,r*2),(W*2-i,H*2-r*2),255,-1)
for x in(r*2+i,W*2-r*2-i):
  for y in(r*2+i,H*2-r*2-i):cv2.circle(al,(x,y),r*2,255,-1)
al=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA);cv2.imwrite('card_a.png',al)
S=[]
for k in('c40','c03','c48','c44','f47','f35'):
  x=cv2.imread(f'r_{k}.png')
  if k!='c40':
    ka,da=sf.detectAndCompute(g(x),m);mt=[a for a,b in cv2.BFMatcher().knnMatch(da,db,k=2) if a.distance<.75*b.distance]
    M,inl=cv2.findHomography(np.float32([ka[a.queryIdx].pt for a in mt]),np.float32([kb[a.trainIdx].pt for a in mt]),cv2.RANSAC,4)
    print(k,len(mt),int(inl.sum()));x=cv2.warpPerspective(x,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);x=norm(x)
    p=np.zeros((H,W),'float32')
    # vien + phan tranh tu the 40 (cung mot tranh in); giu chu, so cua chinh la do
    p[int(.605*H):,:]=1;p[:,:26]=1;p[:,-26:]=1;p[:30,:]=1
    if k=='c03':p[:70,:560]=1;p[:200,:40]=1;p[60:135,75:175]=0
    p=cv2.GaussianBlur(p,(0,0),7)[...,None];x=(x*(1-p)+B*p).astype('uint8')
  else:x=B
  cv2.imwrite(f'k_{k[1:]}.png',np.dstack([x,al]));S.append(x)
b=cv2.imread('r_back.png');b=cv2.convertScaleAbs(b,alpha=1.12,beta=2);cv2.imwrite('k_back.png',np.dstack([b,al]));S.append(b)
bx=cv2.imread('r_box.png')[6:-8,8:-8];bx=cv2.convertScaleAbs(cv2.resize(bx,(1200,900)),alpha=1.1);cv2.imwrite('k_box.png',np.dstack([bx,np.full(bx.shape[:2],255,'uint8')]));S.append(cv2.resize(bx,(900,1262)))
cv2.imwrite('s.jpg',np.vstack([np.hstack([cv2.resize(q,(450,631)) for q in S[a:a+4]]) for a in(0,4)]))
# do sau
o=ort.InferenceSession('dm/d.onnx');T=[]
for k in 'c03 f47 box1 sh1 flat c48 c44 f35 c40 back fan open box2 sh1b'.split():
  im=cv2.imread(k+'.jpg');x=cv2.resize(im,(518,686))[:,:,::-1]/255.;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('float32')
  d=o.run(None,{o.get_inputs()[0].name:x})[0].squeeze();d=(d-d.min())/(d.max()-d.min());d=cv2.dilate(d,np.ones((9,9)));d=cv2.GaussianBlur(d,(0,0),7)
  cv2.imwrite(f'd_{k}.png',(cv2.resize(d,(415,553))*255).astype('uint8'));T.append(cv2.resize((d*255).astype('uint8'),(230,306)))
cv2.imwrite('sd.jpg',np.vstack([np.hstack(T[:7]),np.hstack(T[7:])]))
