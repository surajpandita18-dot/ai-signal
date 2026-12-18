# conv.sh src id [start] [dur]
ffmpeg -v error -y -ss ${3:-0} -i "$1" -t ${4:-8} -an -vf "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)',fps=30" -c:v libvpx-vp9 -crf 34 -b:v 0 -g 6 -deadline good -cpu-used 5 -row-mt 1 assets/wv/$2.webm && echo "$2 ok"
