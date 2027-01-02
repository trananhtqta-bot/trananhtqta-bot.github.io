# 12 tap -> 3 tap dai (1-4, 5-8, 9-12). Bo man cau hoi giua, giu cau hoi cuoi. Ve lai the ten phim va nut tap sau.
import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
b,ten,nut2,nut3,phong=sys.argv[1:6];L=json.load(open(b+'/moc.json'))
def dai(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def font(c):
  if phong=='serif':return ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Liberation Serif:bold'],text=True),c)
  f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',c);f.set_variation_by_axes([800]);return f
def the(chu,w,h,nen,vien,mau,c,ra):
  i=Image.new('RGBA',(w*2,h*2));d=ImageDraw.Draw(i);d.rounded_rectangle((3,3,w*2-4,h*2-4),h-2,fill=nen,outline=vien,width=6)
  while font(c*2).getlength(chu)>w*2-90:c-=1
  d.text((w,h),chu,font=font(c*2),fill=mau,anchor='mm');i.resize((w,h),Image.LANCZOS).save(ra)
for t in range(3):
  S=L[t*4:t*4+4];S[-1][1]=dai(S[-1][0]);i=[];F='';tong=sum(e for _,e in S)
  the(f'{ten} · TẬP {t+1}/3',664,76,(20,18,26,255),(120,190,220,255),'white',27,f'{b}/the{t}.png')
  if t<2:the([nut2,nut3][t],944,148,(255,214,100,255),(20,14,10,255),(20,14,10),44,f'{b}/nut{t}.png')
  for k,(f,e) in enumerate(S):
    i+=['-i',f];F+=f'[{k}:v]trim=0:{e:.3f},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{k}];[{k}:a]atrim=0:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={e-.3:.3f}:d=0.3,aresample=44100[a{k}];'
  i+=['-i',f'{b}/the{t}.png'];F+=''.join(f'[v{k}][a{k}]' for k in range(4))+f'concat=n=4:v=1:a=1[v][a];[v][4:v]overlay=208:90[w];'
  if t<2:i+=['-i',f'{b}/nut{t}.png'];F+=f"[w][5:v]overlay=68:1405:enable='gte(t,{tong-5.9:.2f})'[vo];"
  else:F+='[w]null[vo];'
  F+='[a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[ao]'
  subprocess.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',F,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','24','-maxrate','1400k','-bufsize','4000k','-g','120','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{b}-{t+1}.mp4'],check=True);print(b,t+1,round(tong,1),flush=True)
