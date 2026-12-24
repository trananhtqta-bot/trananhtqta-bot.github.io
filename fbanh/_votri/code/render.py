import sys,json,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
from one import page
import snd
os.makedirs('out',exist_ok=True)
def go(q,n):
    d=json.load(open(f'ep/{n:03d}.json'));o=f'out/VT_{n:03d}.mp4';snd.mix(d,f'ep/{n:03d}.wav');q.evaluate('d=>init(d)',d);q.evaluate('draw(1);draw(1)')
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'ep/{n:03d}.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','23','-preset','veryfast','-threads','1','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    N=int(d['T']*30)
    for i in range(0,N,6):
        for x in q.evaluate("a=>a.map(t=>{draw(t);return cv.toDataURL('image/jpeg',.9).slice(23)})",[k/30 for k in range(i,min(N,i+6))]):e.stdin.write(base64.b64decode(x))
    e.stdin.close();assert e.wait()==0;os.rename(o+'.tmp.mp4',o)
if __name__=='__main__':
    with sync_playwright() as p:
        q=page(p)
        if sys.argv[1]=='s':
            for a in sys.argv[2:]:
                n,ts=a.split(':');d=json.load(open(f'ep/{int(n):03d}.json'));q.evaluate('d=>init(d)',d);q.evaluate('draw(1)')
                for t in ts.split(','):
                    t=float(t)*d['T'];open(f'st/{int(n):03d}_{t:05.1f}.jpg','wb').write(base64.b64decode(q.evaluate("t=>{draw(t);return cv.toDataURL('image/jpeg',.9)}",t).split(',')[1]))
        else:
            for n in map(int,sys.argv[1:]):
                if os.path.exists(f'out/VT_{n:03d}.mp4'):continue
                a=time.time();go(q,n);print(n,round(time.time()-a),round(os.path.getsize(f'out/VT_{n:03d}.mp4')/1e6,1),flush=True)
