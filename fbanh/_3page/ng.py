import sys
from lib import rd
from faster_whisper import WhisperModel
w=WhisperModel('medium',device='cpu',compute_type='int8')
for k in sys.argv[1:]:
    s,_=w.transcribe(rd(k,16000),language='vi',beam_size=5);print(k,' '.join(x.text.strip() for x in s),flush=True)
