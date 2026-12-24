import json,hashlib,datetime as D,os,shutil
from posts import post
R='/home/claude/trananhtqta-bot.github.io/';T=[('0845','01:45'),('1500','08:00'),('1945','12:45'),('2130','14:30')]
L=[]
for n in range(1,121):
    day=D.date(2026,12,25)+D.timedelta((n-1)//4);g,u=T[(n-1)%4];h=hashlib.sha1(f'vt{n}lumy'.encode()).hexdigest()[:6]
    L.append(dict(n=n,ngay=str(day),gio=g,utc=f'{day}T{u}:00Z',path=f'fbanh/{day:%Y-%m}/VTV-{day:%Y%m%d}-{g}-{h}.mp4',bai=post(n)))
json.dump(L,open('lich.json','w'),ensure_ascii=False,indent=1)
