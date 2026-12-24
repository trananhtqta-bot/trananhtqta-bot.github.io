#!/bin/bash
# nhin.sh <ten> f1 [f2]: chup moi canh o cac thoi diem f, ghep thanh <ten>/nhin_*.jpg
d=$1; shift; rm -f $d/st_*; L=$(python3 -c "
import re;s=open('$d/s.js').read();T=eval(re.search(r'TABLE=(\[\[.*?\]\]);',s).group(1));print(' '.join(f'{x[0]}:{f}' for x in T for f in '$*'.split()))")
ST=$d python3 shot.py still $L | grep -v '^\[\['; i=0; for x in $L; do cp $d/st_${x/:/_}.jpg $d/k_$(printf %03d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i $d/k_%03d.jpg -vf scale=400:-1,tile=6x${ROWS:-2} $d/nhin_%d.jpg; rm $d/k_*; ls $d/nhin*
