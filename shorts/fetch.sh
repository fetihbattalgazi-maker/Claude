#!/bin/bash
# usage: fetch.sh <short_dir> <idx>=<result_url> ...  -> downloads narration clips as audio/eNN.mp3
d="$1"; shift; mkdir -p "$d/audio"
for kv in "$@"; do i="${kv%%=*}"; u="${kv#*=}"; curl -sSfo "$d/audio/e$(printf %02d $i).mp3" "$u" || echo "FAIL $i"; done
ls "$d/audio" | wc -l
