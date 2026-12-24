#!/bin/bash
# xem.sh <ten> canh:giay ... -> <ten>/x.jpg
d=$1; shift; ST=$d python3 shot.py still "$@" c:0 2>/dev/null | grep ERR; i=0; for x in "$@"; do cp $d/st_${x/:/_}.jpg $d/k_$(printf %03d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i $d/k_%03d.jpg -vf scale=330:-1,tile=6x$(((i+5)/6)) -frames:v 1 $d/x.jpg; rm $d/k_*
