W=$1; H=$2; S=$3; VOICE=$4; OUT=$5; VD=$6
V=/home/claude/vf_open
HH=$((H*62/100))
FW=$((1200*S)); FH=$((675*S)); FX=$(((W-FW)/2)); FY=$((H*17/100))
ffmpeg -v error -y -i $V/raw.mp4 -i $V/fix3.mp4 -i $V/fix2.mp4 -loop 1 -i A_$S.png -loop 1 -i B_$S.png -loop 1 -i C_$S.png -loop 1 -i hoot_cut.png -i $V/music.mp3 -i $VOICE -filter_complex "\
[0:v]trim=start=2.0:duration=0.05,setpts=PTS-STARTPTS,fps=24,tpad=stop_mode=clone:stop_duration=4,trim=0:4,scale=w='trunc($W*(1.06+0.04*t/4)/2)*2':h='trunc($H*(1.06+0.04*t/4)/2)*2':eval=frame,crop=$W:$H,setsar=1,settb=1/24[abg];\
[3:v]format=rgba,trim=0:4,setpts=PTS-STARTPTS,fade=t=in:st=0.3:d=0.6:alpha=1[aov];\
[abg][aov]overlay=0:0,format=yuv420p,setsar=1,settb=1/24,fps=24[A];\
[0:v]trim=0.3:3.3,setpts=PTS-STARTPTS,fps=24,scale=$FW:$FH,setsar=1[bclip];\
[4:v]format=rgba,trim=0:3,setpts=PTS-STARTPTS[bov];\
color=c=black:s=${W}x${H}:r=24:d=3[bbase];[bbase][bclip]overlay=$FX:$FY[bb];[bb][bov]overlay=0:0,format=yuv420p,setsar=1,settb=1/24,fps=24[B];\
[0:v]trim=6.4:8.04,setpts=PTS-STARTPTS,reverse,fps=24,scale=$W:$H,setsar=1,settb=1/24[c1];\
[0:v]trim=start=6.4:duration=0.05,setpts=PTS-STARTPTS,fps=24,scale=$W:$H,setsar=1,tpad=stop_mode=clone:stop_duration=6.6,settb=1/24[c2];\
[c1][c2]concat=n=2:v=1,trim=0:8.2,scale=w='trunc($W*(1+0.05*max(0\,t-1.6)/6.6)/2)*2':h='trunc($H*(1+0.05*max(0\,t-1.6)/6.6)/2)*2':eval=frame,crop=$W:$H:'(iw-$W)*0.6':'(ih-$H)*0.6',setsar=1,settb=1/24,fps=24[cbg];\
[6:v]scale=-1:$HH:flags=lanczos,format=rgba[hoot];\
[cbg][hoot]overlay=x='-w+min(1\,max(0\,(t-0.6)/0.7))*(w+$W*0.10)':y='$H*0.30+12*$S*sin(2*PI*(t-0.6)/2.2)':eval=frame[ch];\
[5:v]format=rgba,trim=0:8.2,setpts=PTS-STARTPTS,fade=t=in:st=1.6:d=0.7:alpha=1[cov];\
[ch][cov]overlay=0:0,format=yuv420p,setsar=1,settb=1/24,fps=24[C];\
[A][B]xfade=transition=fadeblack:duration=0.4:offset=3.6[ab];[ab][C]xfade=transition=fade:duration=0.4:offset=6.2,fade=t=out:st=13.8:d=0.6[vo];\
[7:a]asplit=2[m1][m2];\
[m1]atrim=0:7,afade=t=in:d=0.4,afade=t=out:st=6.2:d=0.8,volume=0.5[ma];\
[m2]atrim=4.5:11.04,asetpts=PTS-STARTPTS,adelay=7700|7700,volume=0.45[mb];\
[8:a]adelay=$VD|$VD,volume=1.6[vo1];\
[ma][mb][vo1]amix=inputs=3:normalize=0,atrim=0:14.4,afade=t=out:st=13.7:d=0.7,loudnorm=I=-16:TP=-1.5[ao]" \
-map "[vo]" -map "[ao]" -t 14.4 -c:v libx264 -crf 15 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$OUT"
