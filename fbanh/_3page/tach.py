import cv2,numpy as np,onnxruntime as ort,sys
s=ort.InferenceSession('/home/claude/v/sr/m.onnx',providers=['CPUExecutionProvider']);i=s.get_inputs()[0];print(i.name,i.shape,i.type)
def up(im):
    p=16;st=96;h,w=im.shape[:2];q=cv2.copyMakeBorder(im,p,p+128,p,p+128,cv2.BORDER_REFLECT_101);o=np.zeros((h*4+600,w*4+600,3),np.uint8)
    for y in range(0,h,st):
        for x in range(0,w,st):
            t=q[y:y+128,x:x+128][:,:,::-1].astype('float32').transpose(2,0,1)[None]/255
            r=s.run(None,{i.name:t})[0][0].transpose(1,2,0)[:,:,::-1];r=(np.clip(r,0,1)*255).astype(np.uint8)[p*4:(p+st)*4,p*4:(p+st)*4];o[y*4:(y+st)*4,x*4:(x+st)*4]=r
    return o[:h*4,:w*4]
u='/root/.claude/uploads/9bb9c0bb-afb8-5b48-94c2-a8ca617ca261/'
g=cv2.imread(u+'623bb906-image.png');X=[(4,508),(517,1021)];Y=[(2,379),(387,732),(741,1097),(1105,1531)]
n=0
for a,b in Y:
    for c,d in X:
        n+=1;t=g[a+3:b-3,c+3:d-3];z=up(t);cv2.imwrite(f'a27/o{n}.png',z);print(n,z.shape,flush=True)
