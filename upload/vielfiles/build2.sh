W=$1; H=$2; T=$3; OUT=$4
ffmpeg -v error -y -i raw.mp4 -i fix.mp4 -i fix2.mp4 -framerate 24 -i s4/f_%03d.png -i fix3.mp4 -i music.mp3 -loop 1 -i $T -filter_complex "\
[0:v]trim=0.3:4.70,setpts=(PTS-STARTPTS)/1.2,fps=24,scale=$W:$H:flags=lanczos,setsar=1,settb=1/24[s1];\
[1:v]trim=0.0417:2.2,setpts=(PTS-STARTPTS)/1.1,fps=24,scale=$W:$H:flags=lanczos,setsar=1,settb=1/24[s2];\
[2:v]trim=0.0417:1.2,setpts=PTS-STARTPTS,fps=24,scale=$W:$H:flags=lanczos,setsar=1,settb=1/24[s3];\
[3:v]setpts=PTS-STARTPTS,fps=24,scale=$W:$H:flags=lanczos,setsar=1,settb=1/24[s4];\
[4:v]trim=0.0417:4.04,setpts=PTS-STARTPTS,fps=24,tpad=stop_mode=clone:stop_duration=1.0,scale=w='trunc($W*(1+0.04*max(0\,t-3.0)/2.0)/2)*2':h='trunc($H*(1+0.04*max(0\,t-3.0)/2.0)/2)*2':eval=frame:flags=lanczos,crop=$W:$H:'(iw-$W)*0.72':'(ih-$H)*0.6',setsar=1,settb=1/24[s5];\
[s1][s2]concat=n=2:v=1,settb=1/24,fps=24[a];\
[s3][s4]xfade=transition=fade:duration=0.125:offset=1.035,settb=1/24,fps=24[b];\
[b][s5]xfade=transition=fade:duration=0.125:offset=1.71,settb=1/24,fps=24[c];\
[a][c]concat=n=2:v=1,settb=1/24,fps=24,unsharp=5:5:0.5:5:5:0,fade=t=in:st=0:d=0.4[v];\
[6:v]format=rgba,fade=t=in:st=9.2:d=0.9:alpha=1,trim=0:12.5,setpts=PTS-STARTPTS[t];\
[v][t]overlay=0:0:shortest=1,fade=t=out:st=12.0:d=0.5,format=yuv420p[vo];\
[5:a]adelay=900|900,apad,atrim=0:12.5,afade=t=out:st=11.6:d=0.9,loudnorm=I=-16:TP=-1.5[ao]" \
-map "[vo]" -map "[ao]" -t 12.5 -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$OUT"
