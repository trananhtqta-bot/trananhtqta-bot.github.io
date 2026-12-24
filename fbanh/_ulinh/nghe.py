import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,dtype='float32').copy()
m=WhisperModel('small',device='cpu',compute_type='int8')
print(' '.join(s.text for s in m.transcribe(a,language='vi')[0]))
