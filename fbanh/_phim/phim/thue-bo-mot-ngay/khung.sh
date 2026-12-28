# ./khung.sh N : 20 khung tu file cuoi
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ra/tap-$1.mp4); ffmpeg -y -v error -i ra/tap-$1.mp4 -vf "fps=20/$d,scale=270:-1,tile=10x2" -frames:v 1 w/K$1.jpg
