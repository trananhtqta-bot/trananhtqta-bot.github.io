import sys,json,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
ep=sys.argv[2];m=json.load(open(f'meta{ep}.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file://{os.getcwd()}/tap{ep}.html')
    g.evaluate('async m=>{M=m;L=m.lines;N=L.length;await document.fonts.load("900 80px Montserrat");await document.fonts.load("700 80px Montserrat");await document.fonts.load("400 80px Patrick Hand","Thịnh ơi Đ")}',m)
    fr=lambda t:base64.b64decode(g.evaluate('t=>{draw(t);return document.getElementById("c").toDataURL("image/jpeg",.92)}',t).split(',')[1])
    if sys.argv[1]=='full':
        k0,k1,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
        ff=subprocess.Popen(f'ffmpeg -y -v error -f mjpeg -framerate 30 -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast -threads 1 {o}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(k0,k1):ff.stdin.write(fr(k/30))
        ff.stdin.close();assert ff.wait()==0;os.rename(f'{o}.tmp.mp4',f'{o}.mp4')
    else:
        l=m['lines'];ts=[(x['a']+(x['b']-x['a'])*.85,i) for i,x in enumerate(l)]+[(x['b']+f*(y['a']-x['b']),i) for i,(x,y) in enumerate(zip(l,l[1:])) if y['a']-x['b']>1.2 for f in(.35,.68)]+[(m['T']-.7,len(l)-1)]
        ts.sort();s=time.time()
        for k,(t,i) in enumerate(ts):open(f'k_{k:02d}.jpg','wb').write(fr(t))
        print((time.time()-s)/len(ts),len(ts))
