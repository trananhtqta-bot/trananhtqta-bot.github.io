import sys,json,base64,asyncio,subprocess,os
from playwright.sync_api import sync_playwright
ST=os.environ['ST'];T_=json.load(open(''+ST+'/t.json'));DUR=round((T_[-1]['b']+1.5)*30)/30
def page(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('file://'+os.path.abspath('p2.html')+'#'+ST)
    g.evaluate("Promise.all([document.fonts.load('80px Anton'),document.fonts.load('800 80px Bitter')])")
    sc=g.evaluate('([t,d])=>init(t,d)',[json.load(open(ST+'/t.json')),DUR]); json.dump(sc,open(ST+'/sc.json','w')); return g,sc
def fr(g,t): return base64.b64decode(g.evaluate("t=>{render(t);return cv.toDataURL('image/jpeg',.92)}",t).split(',')[1])
os.makedirs(ST,exist_ok=True)
if __name__=='__main__':
  with sync_playwright() as p:
    g,sc=page(p)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            n,f=a.split(':'); s=next(x for x in sc if x[0]==n); t=s[1]+(s[2]-s[1])*float(f); open(f'{ST}/st_{n}_{f}.jpg','wb').write(fr(g,t))
        if len(sys.argv)<4: print(sc)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1','-r','30',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): ff.stdin.write(fr(g,i/30))
        ff.stdin.close()
        if ff.wait()==0: os.rename(out+'.tmp.mp4',out)
