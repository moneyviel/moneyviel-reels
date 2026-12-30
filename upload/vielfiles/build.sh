R=$1; W=$2; H=$3; T=$4; OUT=$5
ffmpeg -v error -y -i raw.mp4 -i fix.mp4 -i music.mp3 -loop 1 -i $T -filter_complex "\
[0:v]trim=0.3:4.70,setpts=PTS-STARTPTS,fps=24,scale=$W:$H:flags=lanczos,setsar=1[a];\
[1:v]trim=0.0417:4.25,setpts=PTS-STARTPTS,fps=24,scale=$W:$H:flags=lanczos,setsar=1[b];\
[0:v]trim=6.4:8.04,setpts=PTS-STARTPTS,fps=24,tpad=stop_mode=clone:stop_duration=1.5,scale=w='trunc($W*(1+0.05*max(0\,t-1.6)/1.5)/2)*2':h='trunc($H*(1+0.05*max(0\,t-1.6)/1.5)/2)*2':eval=frame:flags=lanczos,crop=$W:$H:'(iw-$W)*0.72':'(ih-$H)*0.6',setsar=1,settb=1/24[c];\
[a][b]concat=n=2:v=1,settb=1/24,fps=24[ab];\
[ab][c]xfade=transition=fadewhite:duration=0.4:offset=8.21,unsharp=5:5:0.5:5:5:0,fade=t=in:st=0:d=0.4[v];\
[3:v]format=rgba,fade=t=in:st=8.7:d=0.9:alpha=1,trim=0:11.6,setpts=PTS-STARTPTS[t];\
[v][t]overlay=0:0:shortest=1,fade=t=out:st=11.1:d=0.5,format=yuv420p[vo];\
[2:a]adelay=500|500,atrim=0:11.6,afade=t=out:st=11.0:d=0.6,loudnorm=I=-16:TP=-1.5[ao]" \
-map "[vo]" -map "[ao]" -t 11.6 -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$OUT"
