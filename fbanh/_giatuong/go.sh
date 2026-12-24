set -e
n=$1; o=$2; python3 rN.py $n s 1 >/dev/null; python3 sndN.py $n
F=$(python3 -c "import json;print(int(json.load(open('$n/meta.json'))['T']*30))"); H=$((F/2))
python3 rN.py $n r 0 $H a.mp4 & A=$!; python3 rN.py $n r $H $F b.mp4; wait $A
printf "file a.mp4\nfile b.mp4\n">$n/l.txt
ffmpeg -v error -y -f concat -i $n/l.txt -i $n/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 44100 -c:a aac -b:a 192k -movflags +faststart $o.mp4
ls -la $o.mp4
