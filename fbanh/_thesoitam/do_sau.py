"""Anh moi -> anh/<ten>.jpg + anh/d_<ten>.png (ban do do sau). Chay: python3 do_sau.py ten=duong_dan.jpg ...
Can dm/d.onnx: https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"""
import sys,cv2,numpy as np,onnxruntime as ort
from PIL import Image,ImageOps
o=ort.InferenceSession('dm/d.onnx')
for a in sys.argv[1:]:
  k,f=a.split('=',1);im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');s=2212/im.height;im=im.resize((round(im.width*s),2212),Image.LANCZOS);im.save(f'anh/{k}.jpg',quality=88)
  im=np.array(im)[:,:,::-1];x=cv2.resize(im,(518,686))[:,:,::-1]/255.;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('float32')
  d=o.run(None,{o.get_inputs()[0].name:x})[0].squeeze();d=(d-d.min())/(d.max()-d.min());d=cv2.dilate(d,np.ones((9,9)));d=cv2.GaussianBlur(d,(0,0),7)
  cv2.imwrite(f'anh/d_{k}.png',(cv2.resize(d,(415,553))*255).astype('uint8'));print(k,im.shape)
