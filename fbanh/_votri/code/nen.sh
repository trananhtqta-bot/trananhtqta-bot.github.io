cd /home/claude/v120
for f in $(find out -name 'VT_???.mp4' -size +9M); do ffmpeg -v error -y -i $f -c:v libx264 -crf 27 -preset veryfast -maxrate 2300k -bufsize 4600k -c:a copy -movflags +faststart /tmp/n.mp4 && mv /tmp/n.mp4 $f; echo $f $(($(stat -c%s $f)/1000000)); done
