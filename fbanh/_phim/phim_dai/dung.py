import json,subprocess,sys
b,tam=sys.argv[1],float(sys.argv[2]);L=json.load(open(b+'/moc.json'));i=[];F=''
for k,(f,e) in enumerate(L):
  i+=['-i',f];o=e-.3
  F+=f'[{k}:v]trim=0:{e:.3f},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{k}];[{k}:a]atrim=0:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={o:.3f}:d=0.3,aresample=44100[a{k}];'
F+=''.join(f'[v{k}][a{k}]' for k in range(len(L)))+f'concat=n={len(L)}:v=1:a=1[v][a];[v]setpts=PTS/{tam},fps=30[vo];[a]atempo={tam},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[ao]'
subprocess.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',F,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','25','-maxrate','1000k','-bufsize','3000k','-g','120','-c:a','aac','-b:a','112k','-movflags','+faststart',b+'.mp4'],check=True)
