#!/bin/zsh
# Bi Tepsi · mini cheesecake Reels kurgusu (1080x1920, 30 fps, 40 sn, 108 BPM, kesmeler müzik vuruşunda)
# Bilgisayarı yormamak için: klipler tek tek işlenir, düşük öncelik (nice), 2 çekirdek,
# çözme ve kodlama Mac'in donanımında (VideoToolbox).
# Kaynak: ~/Downloads/bi tepsi/*.MOV · katmanlar: mutfak/video/katmanlar (render_katmanlar.js) · müzik: muzik.py
# Kullanım: zsh ~/claude/.video-araclari/kurgu.sh [segment_no ...]   (boşsa hepsi), sonra birlestir.sh
set -e
A=~/claude/.video-araclari
F=$A/ffmpeg
K=$A/katmanlar
S=~/Downloads/"bi tepsi"
O=$A/parcalar
mkdir -p $O
U=1.1111111   # yarım ölçü (sn)

# renk: hafif sıcak, canlı ama doğal; hafif vinyet ve netlik
RENK="eq=contrast=1.05:saturation=1.14:brightness=0.012,colortemperature=temperature=5700:mix=0.35,unsharp=5:5:0.45,vignette=angle=PI/6"
# 13.MOV HDR (HLG) -> SDR
HDR="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

# parca <no> <klip> <kaynak_bas> <hiz> <uzunluk_U> <katman|-> <filigran 1/0> <giris: none|flash|black> <zoom> [hdr]
parca() {
  local no=$1 klip=$2 ss=$3 hiz=$4 nU=$5 kat=$6 fil=$7 giris=$8 zoom=$9 hdr=${10:-0}
  local d=$(( nU * U ))
  local kd=$(( d * hiz + 0.2 ))
  local pre=""; [[ $hdr == 1 ]] && pre="$HDR,"
  local gir=""
  [[ $giris == flash ]] && gir=",fade=t=in:st=0:d=0.18:color=white"
  [[ $giris == black ]] && gir=",fade=t=in:st=0:d=0.25"
  # yavaş zoom (Ken Burns): kare başına büyütme, sonra ortadan 1080x1920
  local v="[0:v]${pre}setpts=(PTS-STARTPTS)/$hiz,fps=30,scale=1080:1920,scale=w='trunc(1080*(1+$zoom*t/$d)/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,$RENK$gir,trim=duration=$d,format=yuv420p[v0]"
  local ins=(-hwaccel videotoolbox -ss $ss -t $kd -i "$S/$klip")
  local chain="$v"; local last="v0"; local n=1
  if [[ $kat != - ]]; then
    ins+=(-loop 1 -t $d -i $K/$kat.png)
    chain="$chain;[$n:v]format=rgba,fade=t=in:st=0.12:d=0.22:alpha=1,fade=t=out:st=$(( d - 0.2 )):d=0.18:alpha=1[k$n];[$last][k$n]overlay=0:0:format=auto[v$n]"
    last="v$n"; n=$(( n + 1 ))
  fi
  if [[ $fil == 1 ]]; then
    ins+=(-loop 1 -t $d -i $K/filigran.png)
    chain="$chain;[$last][$n:v]overlay=0:0:format=auto[v$n]"
    last="v$n"
  fi
  nice -n 15 $F -hide_banner -v error -y -threads 2 -filter_threads 1 "${ins[@]}" \
    -filter_complex "$chain" -map "[$last]" -an -r 30 \
    -c:v h264_videotoolbox -b:v 14M -profile:v high -pix_fmt yuv420p -t $d "$O/$no.mp4"
  echo "parça $no tamam ($klip, ${d}s)"
}

kapanis() {
  local d=$(( 4 * U ))
  nice -n 15 $F -hide_banner -v error -y -threads 2 -filter_threads 1 -loop 1 -t $d -i $K/kapanis.png \
    -filter_complex "[0:v]fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.04*t/$d)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fade=t=in:st=0:d=0.22:color=white,format=yuv420p[v]" \
    -map "[v]" -an -r 30 -c:v h264_videotoolbox -b:v 10M -profile:v high -pix_fmt yuv420p -t $d "$O/13.mp4"
  echo "parça 13 tamam (kapanış)"
}

# no  klip       kaynak  hız   uzunluk  katman  filigran  giriş  zoom  hdr
hepsi=(00 01 02 03 04 05 06 07 08 09 10 11 12 13)
secim=(${@:-$hepsi})
for p in $secim; do
  case $p in
    00) parca 00 13.MOV    0.6  1.0  2 kanca   0 black 0.05 1 ;;   # kanca: final ürün ilk karede
    01) parca 01 1.MOV     3.0  3.0  2 adim01  1 flash 0.06 ;;     # hızlandırılmış
    02) parca 02 2.MOV     0.5  1.5  2 adim02  1 none  0.06 ;;
    03) parca 03 3..MOV    4.0  0.75 3 adim03  1 none  0.08 ;;     # tereyağı dökülüşü, ağır çekim
    04) parca 04 5..MOV    6.2  0.6  2 adim04  1 none  0.08 ;;     # şeker dökülüşü, ağır çekim
    05) parca 05 6.MOV     1.5  1.5  2 adim05  1 none  0.05 ;;
    06) parca 06 7.MOV     0.9  0.75 2 adim06  1 none  0.07 ;;
    07) parca 07 8.MOV     15.0 1.5  2 adim07  1 none  0.05 ;;
    08) parca 08 9...MOV   46.0 2.0  3 adim08  1 none  0.06 ;;
    09) parca 09 10.MOV    35.5 0.5  4 adim09  1 none  0.10 ;;     # krema dökülüşü, ağır çekim
    10) parca 10 11.MOV    4.2  0.6  2 adim10  1 none  0.08 ;;
    11) parca 11 12.MOV    6.0  0.6  2 adim11  1 none  0.08 ;;
    12) parca 12 13.MOV    4.8  0.8  4 afiyet  1 flash 0.07 1 ;;   # final, müzikteki yükselişle
    13) kapanis ;;                                                   # logo, müzikteki vuruşla
  esac
done
