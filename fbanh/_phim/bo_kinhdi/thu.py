import json,sys,base64,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking'])
    for ep in sys.argv[1:]:
        L=json.load(open(f'loi{ep}.json'));pos=.9;M=[]
        for w,s,g in L:n=len(s)*.058;M.append(dict(w=w,s=s,a=pos,b=pos+n));pos+=n+g
        m=dict(T=pos,lines=M,env=[.4]*int(pos*30+9))
        g=b.new_page();g.on('pageerror',lambda e:print('ERR',ep,e));g.goto(f'file://{os.getcwd()}/tap{ep}.html')
        g.evaluate('''async m=>{M=m;L=m.lines;N=L.length;for(const f of ["900 80px Montserrat","700 80px Montserrat"])await document.fonts.load(f);await document.fonts.load("400 80px 'Patrick Hand'","Thịnh ơi Đ")}''',m)
        print(ep,g.evaluate('EPS.length'),len(L))
        ts=[]
        for i,(x,(w,s,gp)) in enumerate(zip(M,L)):
            ts.append(x['a']+(x['b']-x['a'])*.8)
            if gp>=1.2:ts+=[x['b']+gp*.62]
        im=Image.new('RGB',(240*12,427*3))
        for k,t in enumerate(ts[:36]):
            try:d=g.evaluate('t=>{draw(t);return document.getElementById("c").toDataURL("image/jpeg",.85)}',t)
            except Exception as e:print('LOI',ep,k,t,str(e)[:300]);continue
            im.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((240,427)),(240*(k%12),427*(k//12)))
        im.save(f'thu{ep}.jpg',quality=85);g.close()
