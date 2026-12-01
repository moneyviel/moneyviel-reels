#!/usr/bin/env bash
# RUNBOOK 0t smoothness gate. usage: tools/smooth_check.sh video.mp4 [still_ranges]
# still_ranges = optional "start-end,start-end" seconds where the picture is MEANT to hold still (e.g. pause-and-guess countdown text).
# Fails (exit 1) if: fps < 59, resolution below 2160 on the long side, or any freeze > 2 frames outside still_ranges.
set -euo pipefail
v="$1"; still="${2:-}"
read -r w h fps <<<"$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate -of csv=p=0 "$v" | tr ',' ' ')"
f=$(python3 -c "n,d='$fps'.split('/');print(float(n)/float(d))")
fail=0
python3 -c "import sys;sys.exit(0 if $f>=59 else 1)" || { echo "FAIL fps=$f (need 60)"; fail=1; }
python3 -c "import sys;sys.exit(0 if max($w,$h)>=3840 or min($w,$h)>=2160 else 1)" || { echo "FAIL size=${w}x${h} (need 2160x3840 / 3840x2160)"; fail=1; }
ffmpeg -nostats -i "$v" -vf "mpdecimate=hi=64:lo=32:frac=0.05,showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*" | cut -d: -f2 > /tmp/sc_u.txt
python3 - "$f" "$still" <<'P' || fail=1
import sys
fps=float(sys.argv[1]); still=[tuple(map(float,r.split('-'))) for r in sys.argv[2].split(',') if r]
t=[float(x) for x in open('/tmp/sc_u.txt')]
bad=[]
for a,b in zip(t,t[1:]):
    gap=b-a
    if gap>2.5/fps and not any(s<=a and b<=e+1/fps for s,e in still): bad.append((round(a,2),round(gap,2)))
print(f"unique frames {len(t)}; freezes outside still ranges: {len(bad)}")
for a,g in bad[:20]: print(f"  freeze at {a}s for {g}s")
sys.exit(1 if bad else 0)
P
[ $fail -eq 0 ] && echo "PASS smooth" || { echo "FAIL smooth - re-render, never upload"; exit 1; }
