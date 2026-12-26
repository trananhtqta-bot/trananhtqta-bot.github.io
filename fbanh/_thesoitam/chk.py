from faster_whisper import WhisperModel;import glob,soundfile as sf,subprocess
W=WhisperModel('small',device='cpu',compute_type='int8')
for f in sorted(glob.glob('*_xong.mp4')):
  subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1','c.wav']);print('##',' '.join(s.text for s in W.transcribe(sf.read('c.wav',dtype='float32')[0],language='vi',beam_size=3)[0]))
