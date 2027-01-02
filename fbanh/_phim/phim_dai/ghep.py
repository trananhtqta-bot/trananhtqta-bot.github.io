import subprocess,sys,json,numpy as np,os
b=sys.argv[1];out=sys.argv[2]
def dai(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def cuoi(f,d):
  # the cau hoi: vach trang doc giua hinh suot tu tren xuong duoi
  s=max(0,d-16);p=subprocess.run(['ffmpeg','-v','error','-ss',f'{s:.3f}','-i',f,'-vf','fps=30,crop=1080:60:0:20,scale=54:3,format=gray','-f','rawvideo','-'],capture_output=True).stdout
  a=np.frombuffer(p,np.uint8).reshape(-1,3,54).astype(float)
  ok=(a[:,:,4:24].mean((1,2))-a[:,:,30:50].mean((1,2))>90)
  i=len(ok)
  while i>0 and ok[i-1]:i-=1
  return s+i/30,int(ok.sum())
L=[];T=0
for i in range(1,13):
  f=f'{b}/{i:02d}.mp4';d=dai(f)
  if i<12:e,n=cuoi(f,d)
  else:e,n=d,0
  L.append((f,e));print(i,round(d,2),'giu',round(e,2),'bo',round(d-e,2),n,'bat dau luc',round(T,1),flush=True);T+=e
print('tong phut',T/60)
json.dump(L,open(f'{b}/moc.json','w'))
