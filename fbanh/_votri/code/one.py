import sys,json,base64,os
from playwright.sync_api import sync_playwright
def page(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);q=b.new_page();q.on('pageerror',lambda e:print('ERR',e,flush=True));q.goto('file://'+os.path.abspath('page.html'));q.evaluate("Promise.all(['900 60px Montserrat','400 100px Anton'].map(f=>document.fonts.load(f,'Đừng mở')))");return q
if __name__=='__main__':
    with sync_playwright() as p:
        q=page(p);q.evaluate('sheet()');q.wait_for_timeout(300);q.evaluate('sheet()');open('sheet.jpg','wb').write(base64.b64decode(q.evaluate("cv.toDataURL('image/jpeg',.9)").split(',')[1]))
