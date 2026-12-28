# xuat.sh ten ra maxk : ghep + nen
python3 mix.py $1 $1.mp4 && ffmpeg -v error -y -i $1.mp4 -c:v libx264 -preset fast -crf 25 -maxrate ${3}k -bufsize $((2*$3))k -pix_fmt yuv420p -c:a copy -movflags +faststart $2 && ls -la $2 && echo XONGXUAT
