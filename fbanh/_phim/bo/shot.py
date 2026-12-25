import sys,json,base64,subprocess,time,io
from playwright.sync_api import sync_playwright
ep=sys.argv[2];m=json.load(open(f'meta{ep}.json'))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file:///home/claude/phim/ep{ep}.html')
    g.evaluate('async m=>{M=m;L=m.lines;N=L.length;await document.fonts.load("900 80px Montserrat");await document.fonts.load("700 80px Montserrat")}',m)
    fr=lambda t:base64.b64decode(g.evaluate('t=>{draw(t);const c=document.getElementById("c"),x=c.getContext("2d");x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=.95;x.font="700 34px Montserrat";x.textAlign="center";x.textBaseline="middle";x.lineWidth=6;x.lineJoin="round";x.strokeStyle="rgba(0,0,0,.55)";x.strokeText("thaibinh.shop",540,184);x.fillStyle="#ffd54a";x.fillText("thaibinh.shop",540,184);x.restore();return document.getElementById("c").toDataURL("image/jpeg",.92)}',t).split(',')[1])
    if sys.argv[1]=='full':
        k0,k1,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
        ff=subprocess.Popen(f'ffmpeg -y -v error -f mjpeg -framerate 30 -i - -vf format=yuv420p -c:v libx264 -crf 24 -maxrate 1500k -bufsize 3000k -preset veryfast -threads 1 {o}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(k0,k1):ff.stdin.write(fr(k/30))
        ff.stdin.close();assert ff.wait()==0;subprocess.run(['mv',f'{o}.tmp.mp4',f'{o}.mp4'])
    else:
        from PIL import Image
        l=m['lines'];ts=[(i,x['a']+(x['b']-x['a'])*.8) for i,x in enumerate(l)]+[(i,x['b']+min(1.2,y['a']-x['b']-.2)) for i,(x,y) in enumerate(zip(l,l[1:])) if y['a']-x['b']>.85]+[(len(l)-1,m['T']-.3)]
        if len(sys.argv)>3:ts=[(0,float(x)) for x in sys.argv[3:]]
        s=time.time();im=[Image.open(io.BytesIO(fr(t))).resize((360,640)) for _,t in ts];print((time.time()-s)/len(ts))
        for q in range(0,len(im),10):
            S=Image.new('RGB',(1800,1280))
            for j,x in enumerate(im[q:q+10]):S.paste(x,(j%5*360,j//5*640))
            S.save(f'w/s{q//10}.jpg',quality=85)
        print([(i,round(t,1)) for i,t in ts])
