import sys,json,base64,subprocess,os
from playwright.sync_api import sync_playwright
n=sys.argv.pop(1);m=sys.argv[1]
h='<!DOCTYPE html><meta charset=utf-8><body style="margin:0;background:#000"><canvas id=c width=1080 height=1920></canvas><script>'+open('common.js').read().replace('__TL__',open(n+'/tl.json').read())+open(n+'/story.js').read()+open('main.js').read()+'</script>'
open(n+'/p.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);q=b.new_page()
    q.on('pageerror',lambda e:print('ERR',e));q.goto('file://'+os.path.abspath(n+'/p.html'));q.evaluate("Promise.all(['800 60px Inter','italic 40px Lora','700 40px Lora','600 40px Inter','100px Anton'].map(f=>document.fonts.load(f,'Đừng mở')))")
    q.evaluate('draw(1)');q.evaluate('draw(1)')
    f=lambda t:base64.b64decode(q.evaluate("t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.92)}",t).split(',')[1])
    if m=='s':
        json.dump(q.evaluate('META'),open(n+'/meta.json','w'))
        import time;a=time.time()
        for i,t in enumerate(map(float,sys.argv[2:])):open(f'{n}/s{i:02d}.jpg','wb').write(f(t))
        print('per frame',(time.time()-a)/len(sys.argv[2:]))
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),n+'/'+sys.argv[4]
        e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,z):e.stdin.write(f(i/30))
        e.stdin.close();assert e.wait()==0;os.rename(o+'.tmp.mp4',o)
