import subprocess,sys
from lib import rd
from faster_whisper import WhisperModel
w=WhisperModel('small',device='cpu',compute_type='int8')
for k in sys.argv[1:]:
    s,_=w.transcribe(rd(k+".mp4",16000),language='vi',beam_size=1);print(k,' '.join(x.text.strip() for x in s))
    print(subprocess.run(f"ffprobe -v error -show_entries format=duration,size -of csv=p=0 {k}.mp4; ffmpeg -hide_banner -i {k}.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'",shell=True,capture_output=True,text=True).stdout.replace("\n"," "))
