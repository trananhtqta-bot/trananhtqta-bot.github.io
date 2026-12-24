#!/bin/bash
# nen.sh <video_goc.mp4> <duong_dan_ra.mp4> : ban nhe ~22-25MB de dua len web
ffmpeg -v error -y -i "$1" -c:v libx264 -preset fast -crf 25 -maxrate 2800k -bufsize 5600k -pix_fmt yuv420p -c:a copy -movflags +faststart "$2" && ls -la "$2"
