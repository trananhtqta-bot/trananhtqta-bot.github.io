import sys,cv2,importlib,numpy as np
o=[cv2.resize(importlib.import_module('s'+a.split(':')[0]).scene(float(a.split(':')[1])),(720,1280),interpolation=cv2.INTER_AREA) for a in sys.argv[1:]]
cv2.imwrite('big.jpg',np.hstack(o),[1,90])
