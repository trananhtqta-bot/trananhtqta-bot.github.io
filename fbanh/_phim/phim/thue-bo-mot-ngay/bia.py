import base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
H='<!DOCTYPE html><meta charset=utf-8><canvas id=c width=1080 height=1920></canvas>'+''.join(f'<script src={f}.js></script>' for f in 'nv lib lib2 pin pin2 phim'.split())
open('bia.html','w').write(H)
BIA='''c.canvas.width=1440;c.canvas.height=2160;c.setTransform(1.3333,0,0,1.3333,0,-160);c.lineJoin=c.lineCap='round';
BG.trada(1);khiem(730,800,1.35,{t:1,m:'n',nb:1,d:'vest',lx:-.3});ngan(310,860,1.35,{t:1,m:'smile',nb:1,lx:.4});
c.fillStyle=lg(0,1120,0,1740,'rgba(40,16,6,0)','rgba(40,16,6,.96)');c.fillRect(0,1120,1080,620);
T('THUÊ BỐ',540,1390,185,'#fff',{st:'#3a1608',lw:28});T('MỘT NGÀY',540,1585,150,'#ffd76a',{st:'#3a1608',lw:26});B(330,152,420,60,30,'rgba(40,16,6,.75)');T('PHIM NGẮN 12 TẬP',540,183,36,'#ffe9a8');T('thaibinh.shop',540,1702,36,'#ffd54a')'''
OG='''c.canvas.width=1200;c.canvas.height=630;c.lineJoin=c.lineCap='round';c.setTransform(1.12,0,0,1.12,0,-420);BG.trada(1);c.setTransform(1,0,0,1,0,0);
khiem(860,290,1,{t:1,m:'n',nb:1,d:'vest',mac:1});ngan(330,320,1,{t:1,m:'smile',nb:1});toroi(600,250,.4,-.05);c.fillStyle=lg(0,350,0,630,'rgba(40,16,6,0)','rgba(40,16,6,.94)');c.fillRect(0,350,1200,280);
T('THUÊ BỐ MỘT NGÀY',600,500,104,'#ffd76a',{st:'#2a1006',lw:22});T('Phim ngắn 12 tập · thaibinh.shop',600,596,34,'#fff')'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/phim/bia.html')
    g.evaluate('async()=>{await document.fonts.load("900 80px Montserrat");await document.fonts.load("700 80px Montserrat")}')
    for n,k,sz in(('bia',BIA,(720,1080)),('og',OG,(1200,630))):
        d=g.evaluate('k=>{VG=null;eval(k);return document.getElementById("c").toDataURL("image/png")}',k);Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize(sz,Image.LANCZOS).save(f'w/{n}.jpg',quality=84)
