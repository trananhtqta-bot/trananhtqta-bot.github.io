import base64,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
H='<!DOCTYPE html><meta charset=utf-8><canvas id=c width=1080 height=1920></canvas>'+''.join(f'<script src={f}.js></script>' for f in 'nv lib lib2 pin pin2 phim'.split())
open('thu.html','w').write(H)
J=open(sys.argv[1]).read().strip().split('\n---\n');S=Image.new('RGB',(5*400,((len(J)+4)//5)*711))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/phim/thu.html');g.evaluate('async()=>{await document.fonts.load("900 80px Montserrat");await document.fonts.load("700 80px Montserrat")}')
    for i,k in enumerate(J):
        d=g.evaluate('k=>{let EPN=1;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;eval(k);return document.getElementById("c").toDataURL("image/jpeg",.9)}',k);S.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((400,711)),(i%5*400,i//5*711))
S.save('w/thu.jpg',quality=88)
