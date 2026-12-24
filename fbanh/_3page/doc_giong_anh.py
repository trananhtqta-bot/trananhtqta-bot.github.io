#!/usr/bin/env python3
"""Đọc lời bằng giọng anh Trần Anh (mẫu A).
Cài:  pip install "vieneu==3.9.0" "tokenizers<0.23" soundfile numpy faster-whisper   (và có ffmpeg)
Chạy: python3 doc_giong_anh.py loi.txt ra.mp3 [--khong-do]
Mỗi dòng trong loi.txt là một câu/đoạn ngắn. Ra: ra.mp3 và ra.json (giờ bắt đầu, kết thúc từng dòng để khớp hình).
Câu nào máy nghe lại lệch lời nhiều thì tự đọc lại, tối đa 3 lần, giữ lần tốt nhất."""
import sys, os, re, json, difflib, subprocess, tempfile
import numpy as np, soundfile as sf
from vieneu import Vieneu
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, 'GIONG_ANH_A_mau.wav')
NGHI = 0.45   # giây nghỉ giữa hai dòng
NGUONG = 0.85

def chu(s): return re.findall(r'\w+', s.lower())

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2: sys.exit(__doc__)
    do = '--khong-do' not in sys.argv
    dong = [l.strip() for l in open(args[0], encoding='utf-8') if l.strip()]
    tts = Vieneu(); sr = tts.sample_rate
    if do:
        from faster_whisper import WhisperModel
        tai = WhisperModel('small', device='cpu', compute_type='int8')
    def khop(w, loi):
        n = int(len(w) * 16000 / sr)
        x = np.interp(np.linspace(0, len(w) - 1, n), np.arange(len(w)), w).astype('float32')
        nghe = ' '.join(s.text for s in tai.transcribe(x, language='vi', beam_size=3)[0])
        return difflib.SequenceMatcher(None, chu(loi), chu(nghe)).ratio(), nghe.strip()
    out, moc, t = [], [], 0.0
    for i, loi in enumerate(dong, 1):
        best = None
        for lan in range(3 if do else 1):
            w = np.asarray(tts.infer(loi, ref_audio=REF, denoise=False), dtype='float32').reshape(-1)
            d, nghe = khop(w, loi) if do else (1.0, '')
            if best is None or d > best[1]: best = (w, d, nghe)
            if d >= NGUONG: break
        w, d, nghe = best
        moc.append(dict(dong=i, loi=loi, bat_dau=round(t, 3), ket_thuc=round(t + len(w) / sr, 3), khop=round(d, 2)))
        print(f'{i}/{len(dong)} khớp {d:.2f}' + (f'  CẦN NGHE LẠI, máy nghe: {nghe}' if d < NGUONG else ''), flush=True)
        out += [w, np.zeros(int(NGHI * sr), 'float32')]; t += len(w) / sr + int(NGHI * sr) / sr
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, 'a.wav'); sf.write(p, np.concatenate(out), sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', args[1]], check=True)
    json.dump(moc, open(os.path.splitext(args[1])[0] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
main()
