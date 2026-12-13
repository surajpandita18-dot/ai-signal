#!/bin/sh
# usage: add_cover.sh in.mp4 cover.jpg out.mp4  -> cover becomes frame 1 (1/30 s) so Instagram shows it
ffmpeg -v error -y -loop 1 -framerate 30 -t 0.0334 -i "$2" -i "$1" -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p,fps=30,trim=end_frame=1[c];[1:v]fps=30,format=yuv420p,setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];[1:a]adelay=33:all=1[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset medium -maxrate 12M -bufsize 24M -r 30 -c:a aac -b:a 256k -movflags +faststart "$3"
