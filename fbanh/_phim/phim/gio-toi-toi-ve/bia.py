import base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
H='<!DOCTYPE html><meta charset=utf-8><canvas id=c width=1080 height=1920></canvas>'+''.join(f'<script src={f}.js></script>' for f in 'nv lib lib2 pin pin2 phim'.split())
open('bia.html','w').write(H)
BIA='''c.canvas.width=1440;c.canvas.height=2160;c.setTransform(1.3333,0,0,1.3333,0,-160);c.lineJoin=c.lineCap='round';
BG.bantho(1);
tham(540,1010,1.75,{t:1,k:1,non:1,m:'cry',nb:1});c.fillStyle=lg(0,1180,0,1740,'rgba(10,4,4,0)','rgba(10,4,4,.95)');c.fillRect(0,1180,1080,600);
T('GIỖ TÔI',540,1395,165,'#fff',{st:'#1a0806',lw:26});T('TÔI VỀ',540,1592,165,'#ffd76a',{st:'#1a0806',lw:26});B(330,152,420,60,30,'rgba(10,4,4,.7)');T('PHIM NGẮN 12 TẬP',540,183,36,'#ffe9a8');T('thaibinh.shop',540,1702,36,'#ffd54a')'''
OG='''c.canvas.width=1200;c.canvas.height=630;c.lineJoin=c.lineCap='round';c.setTransform(1.12,0,0,1.12,0,-480);BG.nghiadia(1);c.setTransform(1,0,0,1,0,0);
mo(930,420,1.25);tham(330,290,1.15,{t:1,k:1,non:1,m:'cry',nb:1});c.fillStyle=lg(0,330,0,630,'rgba(5,6,14,0)','rgba(5,6,14,.92)');c.fillRect(0,330,1200,300);
T('GIỖ TÔI, TÔI VỀ',600,520,112,'#ffd76a',{st:'#0a0610',lw:22});T('Phim ngắn 12 tập · thaibinh.shop',600,596,34,'#fff')'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/phim/bia.html')
    g.evaluate('async()=>{await document.fonts.load("900 80px Montserrat");await document.fonts.load("700 80px Montserrat")}')
    for n,k,sz in(('bia',BIA,(720,1080)),('og',OG,(1200,630))):
        d=g.evaluate('k=>{VG=null;eval(k);return document.getElementById("c").toDataURL("image/png")}',k);Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize(sz,Image.LANCZOS).save(f'w/{n}.jpg',quality=84)
