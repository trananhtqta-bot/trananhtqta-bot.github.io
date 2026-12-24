#!/bin/bash
# Chay 1 lan dau phien, trong thu muc lam viec (da chep ca _ulinh vao day, kem GIONG_ANH_A_mau.wav va doc_giong_anh.py tai tu Drive)
pip install --break-system-packages -q "vieneu==3.9.0" "tokenizers<0.23" soundfile numpy scipy faster-whisper playwright 2>&1 | grep -iv warning | tail -3
sua(){ cd /root/.cache/huggingface/hub 2>/dev/null && find . -path '*snapshots*' -type l | while read -r f; do t=$(readlink -f "$f"); rm "$f"; ln "$t" "$f" 2>/dev/null || cp "$t" "$f"; done; cd - >/dev/null; }
echo "Xin chao." > thu.txt; python3 doc_giong_anh.py thu.txt thu.mp3 >/dev/null 2>&1 || { sua; python3 doc_giong_anh.py thu.txt thu.mp3 2>&1 | tail -2; }; sua
[ -s thu.mp3 ] && echo "GIONG OK" || echo "GIONG LOI"
ls /usr/bin/google-chrome && which ffmpeg
