# xuat 1 tap: bash ra.sh N
e=$1; python3 mixn.py $e || exit 1
K=$(python3 -c "import json;print(int(json.load(open('meta$e.json'))['T']*30))"); H=$((K/2))
python3 shot.py full $e 0 $H a$e 2>&1 | grep -E 'ERR|Error' & python3 shot.py full $e $H $K b$e 2>&1 | grep -E 'ERR|Error' & wait
printf "file a$e.mp4\nfile b$e.mp4\n" > d$e.txt
ffmpeg -y -v error -f concat -i d$e.txt -i mix$e.wav -map 0:v -map 1:a -c:v libx264 -crf 25 -preset fast -maxrate 5M -bufsize 10M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5,aresample=44100 -c:a aac -b:a 160k -movflags +faststart -shortest tmp$e.mp4 && mv tmp$e.mp4 cuoc-goi-2-gio-13-tap-$e.mp4 && rm a$e.mp4 b$e.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 cuoc-goi-2-gio-13-tap-$e.mp4
