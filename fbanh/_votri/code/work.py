import sys,os,json,time,traceback
from playwright.sync_api import sync_playwright
import build,render
from one import page
w=int(sys.argv[1])
with sync_playwright() as p:
    q=page(p)
    for n in range(2,121):
        if n%2!=w or os.path.exists(f'out/VT_{n:03d}.mp4'):continue
        try:
            a=time.time();build.DUMMY.clear();d=build.ep(n);assert not build.DUMMY,build.DUMMY
            json.dump(d,open(f'ep/{n:03d}.json','w'),ensure_ascii=False);b=time.time();render.go(q,n)
            print(n,d['type'],round(d['T'],1),'dung',round(b-a),'xuat',round(time.time()-b),round(os.path.getsize(f'out/VT_{n:03d}.mp4')/1e6,1),flush=True)
        except Exception:print('LOI',n,traceback.format_exc()[-600:],flush=True)
