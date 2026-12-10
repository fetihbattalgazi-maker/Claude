#!/bin/bash
# usage: ./stills.sh prefix "f1 f2 ..." [scale]   -> out/<prefix><f>.jpg
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
for f in $2; do npx remotion still src/index.ts Inky out/$1$f.jpg --frame $f --scale ${3:-0.5} --jpeg-quality 85 --gl=swangle --browser-executable=$B --log=error >/dev/null 2>&1 || echo "FAIL $f"; done
