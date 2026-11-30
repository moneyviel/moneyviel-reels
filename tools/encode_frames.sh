#!/usr/bin/env bash
# usage: encode_frames.sh <framesdir> <out.mp4> <seed> [fps]   (RUNBOOK 0s: PNG frames -> x264 slow crf16, AAC 192k, loudnorm)
set -e
D="$(cd "$(dirname "$0")" && pwd)"; F="$1"; FPS="${4:-60}"
n=$(ls "$F"/f*.png | wc -l); dur=$(python3 -c "print($n/$FPS)")
python3 "$D/make_audio.py" "$F/events.json" "$dur" /tmp/_aud_$$.wav "$3" >/dev/null
ffmpeg -y -loglevel error -framerate "$FPS" -i "$F/f%05d.png" -i /tmp/_aud_$$.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$2"
rm -f /tmp/_aud_$$.wav
