#!/bin/bash
# ./lam.sh N : giong da co trong w/eN -> ra/tap-N.mp4 (khoang 3 phut)
set -e; cd /home/claude/phim; e=$1; [ -s ra/tap-$e.mp4 ] && exit 0; mkdir -p ra w
python3 ghep.py $e; python3 mixa.py $e
K=$(python3 -c "import json;print(int(json.load(open('meta$e.json'))['T']*30))"); h=$((K/2))
python3 shot.py full $e 0 $h w/a$e & p=$!; python3 shot.py full $e $h $K w/b$e; wait $p
printf "file 'a$e.mp4'\nfile 'b$e.mp4'\n" > w/l$e.txt
ffmpeg -y -v error -f concat -i w/l$e.txt -i mix$e.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14.5:TP=-1.2:LRA=11" -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart w/x$e.mp4 && mv w/x$e.mp4 ra/tap-$e.mp4; rm -f w/a$e.mp4 w/b$e.mp4; ls -la ra/tap-$e.mp4
