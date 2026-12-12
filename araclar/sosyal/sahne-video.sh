#!/usr/bin/env bash
# Sahne (C) hareketli kare: distribütör videosu (9:16) galeri çerçevesinin içine yerleşir. 1080x1350, 15 sn.
# Kullanım: sahne-video.sh <cerceve.png (c_kampanya bos:true)> <video.mp4> <cikti.mp4> [sure=15]
set -e
SURE=${4:-15}
ffmpeg -loglevel error -y -loop 1 -i "$1" -i "$2" -filter_complex \
 "[1:v]scale=708:-2,crop=708:1062,setsar=1,fps=30[v];[0:v][v]overlay=186:132:shortest=1,format=yuv420p[o]" \
 -map "[o]" -map 1:a? -t "$SURE" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 160k -movflags +faststart "$3"
