#!/bin/bash
# re-render, rescore, remix and re-cover a list of shorts: render_all.sh name:final.mp4 ...
cd "$(dirname "$0")"
for item in "$@"; do
  v="${item%%:*}"; out="${item#*:}"
  (cd "$v" && python3 video.py render > out/render.log 2>&1 && python3 score.py && python3 cover.py && python3 -c "
import sys,os; sys.path.insert(0,'..'); sys.argv=['x','info']
import video as V
from engine import mix
mix(os.path.abspath('.'), V.T, V.TOTAL, '$out')") && echo "DONE $v" || echo "FAIL $v"
done
echo ALL_DONE
