#!/bin/zsh
# Bi Tepsi · mini cheesecake Reels v2 (1080x1920, 30 fps, 60 sn, 124 BPM; kesmeler vuruşta)
# - Hikâye tam: her hareket başından sonuna (dökülüşler, soslar, krema).
# - Detay yakınlaşma: önce geniş plan, sonra aynı hareketin sıkı planı (1.4-1.8x) ve ağır çekim.
# - Adım yazıları yok. Kanca başlığı, filigran, "Afiyet olsun" ve logo kapanışı var.
# Bilgisayarı yormamak için: tek tek, nice, 2 çekirdek, donanım çözme/kodlama (VideoToolbox).
# Müzik: muzik2.py (31 ölçü). Katmanlar: render_katmanlar.js. Birleştirme: dosya sonundaki not.
# Kullanım: zsh ~/claude/.video-araclari/kurgu2.sh [çekim_no ...]   (boşsa hepsi)
set -e
A=~/claude/.video-araclari
F=$A/ffmpeg
K=$A/katmanlar
S=~/Downloads/"bi tepsi"
O=$A/parcalar2
mkdir -p $O
B=0.48387097   # vuruş (sn), 124 BPM

RENK="eq=contrast=1.06:saturation=1.15:brightness=0.012,colortemperature=temperature=5700:mix=0.35,unsharp=5:5:0.5,vignette=angle=PI/6"
HDR="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

# cekim <no> <klip> <giriş_sn> <hız> <vuruş> <katman|-> <filigran> <geçiş:none|flash|black> <zoom> <merkez_x> <merkez_y> <itme> [hdr]
#   zoom: sabit detay yakınlaşması (1 = tam kare), merkez: 0-1 kare içinde, itme: çekim boyunca ek yakınlaşma
#   not: zsh'te $z:h bir dosya adı değiştiricisidir, bu yüzden ${z} yazılır.
cekim() {
  local no=$1 klip=$2 ss=$3 hiz=$4 nb=$5 kat=$6 fil=$7 gec=$8 z=$9 cx=${10} cy=${11} it=${12} hdr=${13:-0}
  local d=$(( nb * B ))
  local kd=$(( d * hiz + 0.3 ))
  local pre=""; [[ $hdr == 1 ]] && pre="$HDR,"
  local g=""
  [[ $gec == flash ]] && g=",fade=t=in:st=0:d=0.16:color=white"
  [[ $gec == black ]] && g=",fade=t=in:st=0:d=0.2"
  local v="[0:v]${pre}setpts=(PTS-STARTPTS)/$hiz,fps=30,scale=1080:1920,crop=w=iw/${z}:h=ih/${z}:x='max(0,min(iw-ow,$cx*iw-ow/2))':y='max(0,min(ih-oh,$cy*ih-oh/2))',scale=1080:1920:flags=lanczos,scale=w='trunc(1080*(1+$it*t/$d)/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,$RENK$g,trim=duration=$d,format=yuv420p[v0]"
  local ins=(-hwaccel videotoolbox -ss $ss -t $kd -i "$S/$klip")
  local chain="$v"; local last="v0"; local n=1
  if [[ $kat != - ]]; then
    ins+=(-loop 1 -t $d -i $K/$kat.png)
    chain="$chain;[$n:v]format=rgba,fade=t=in:st=0.1:d=0.25:alpha=1,fade=t=out:st=$(( d - 0.22 )):d=0.2:alpha=1[k$n];[$last][k$n]overlay=0:0:format=auto[v$n]"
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
  echo "çekim $no tamam ($klip @$ss x$hiz, ${nb} vuruş)"
}

kapanis() {
  local d=$(( 8 * B ))
  nice -n 15 $F -hide_banner -v error -y -threads 2 -filter_threads 1 -loop 1 -t $d -i $K/kapanis.png \
    -filter_complex "[0:v]fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.04*t/$d)/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fade=t=in:st=0:d=0.2:color=white,format=yuv420p[v]" \
    -map "[v]" -an -r 30 -c:v h264_videotoolbox -b:v 10M -profile:v high -pix_fmt yuv420p -t $d "$O/99.mp4"
  echo "çekim 99 tamam (logo)"
}

hepsi=(00 01 02 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 99)
secim=(${@:-$hepsi})
for p in $secim; do
  case $p in
    #     no klip      giriş hız   vuruş katman filigran geçiş  zoom merkez_x merkez_y itme  hdr
    00) cekim 00 13.MOV   0.3  1.0  4  kanca  0 black 1.0 0.5  0.5  0.06 1 ;;  # kanca: böğürtlenli tabak
    01) cekim 01 1.MOV    2.0  1.0  2  -      1 flash 1.0 0.5  0.5  0.05 ;;    # ilk kalıp konuyor
    02) cekim 02 1.MOV    3.0  11.6 4  -      1 none  1.0 0.5  0.5  0.06 ;;    # tepsi doluyor (zaman atlaması, 25.5 sn'ye kadar)
    04) cekim 04 2.MOV    9.6  1.5  4  -      1 none  1.6 0.5  0.62 0.08 ;;   # bisküvi ezilir, detay
    05) cekim 05 3..MOV   4.0  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # tereyağı tavası girer, dökmeye başlar
    06) cekim 06 3..MOV   5.94 0.8  6  -      1 none  1.7 0.52 0.6  0.10 ;;   # tereyağı dökülüşü, detay ağır çekim (8.3'e kadar)
    07) cekim 07 3..MOV   12.0 2.0  2  -      1 none  1.3 0.5  0.65 0.05 ;;   # karıştırılır
    08) cekim 08 5..MOV   1.4  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # krem peynir kaseye
    09) cekim 09 5..MOV   7.8  0.75 6  -      1 none  1.5 0.52 0.48 0.10 ;;   # şeker dökülüşü, detay ağır çekim (10'a kadar)
    10) cekim 10 5..MOV   16.0 2.5  2  -      1 none  1.2 0.5  0.62 0.04 ;;   # çırpılır
    11) cekim 11 6.MOV    2.0  2.0  2  -      1 none  1.2 0.5  0.6  0.04 ;;    # çırpma devam
    12) cekim 12 6.MOV    7.9  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # krema eklenir (8-10)
    13) cekim 13 7.MOV    1.25 0.75 4  -      1 none  1.4 0.55 0.52 0.08 ;;   # toz eklenir, detay (2.7'ye kadar)
    14) cekim 14 8.MOV    1.8  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # toz dökülüşü (2-3.5)
    15) cekim 15 8.MOV    18.0 3.0  2  -      1 none  1.2 0.5  0.6  0.04 ;;   # çırpılır
    16) cekim 16 8.MOV    36.0 1.0  4  -      1 none  1.6 0.55 0.6  0.08 ;;   # ipek gibi kıvam, detay
    17) cekim 17 9...MOV  10.6 1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # taban kaşıkla kalıba (10.6-12.5)
    18) cekim 18 9...MOV  20.5 13.0 4  -      1 none  1.0 0.5  0.5  0.05 ;;   # bütün kalıplara taban (zaman atlaması)
    19) cekim 19 9...MOV  49.0 1.0  2  -      1 none  1.5 0.45 0.65 0.06 ;;   # bardakla bastırma, detay
    20) cekim 20 10.MOV   3.9  1.0  4  -      1 flash 1.0 0.5  0.5  0.05 ;;    # DROP: krema (muhallebi) kepçeyle gelir
    21) cekim 21 10.MOV   5.84 0.6  8  -      1 none  1.6 0.55 0.6  0.12 ;;   # krema dökülüşü, detay ağır çekim (8.2'ye kadar, tam dolum)
    22) cekim 22 10.MOV   8.0  39.5 4  -      1 none  1.0 0.5  0.5  0.05 ;;   # bütün kalıplar dolar (zaman atlaması, 84'e kadar)
    23) cekim 23 11.MOV   2.0  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # limon sosu kaşıkla gelir
    24) cekim 24 11.MOV   3.94 0.6  6  -      1 none  1.7 0.55 0.62 0.12 ;;   # limon sosu yayılır, detay ağır çekim
    25) cekim 25 12.MOV   3.0  1.0  4  -      1 none  1.0 0.5  0.5  0.05 ;;    # böğürtlen sosu kaşıkla gelir
    26) cekim 26 12.MOV   4.94 0.6  6  -      1 none  1.7 0.3  0.47 0.12 ;;   # böğürtlen sosu dökülür, detay ağır çekim
    27) cekim 27 12.MOV   7.0  36.0 4  -      1 none  1.0 0.5  0.5  0.05 ;;   # bütün kalıplar soslanır (zaman atlaması)
    28) cekim 28 13.MOV   4.6  0.85 8  afiyet 1 flash 1.0 0.5  0.5  0.08 1 ;;  # final: limonlu tabak, "Afiyet olsun"
    99) kapanis ;;
  esac
done
# Birleştirme: parcalar2 içindeki mp4'ler sırayla concat + muzik3.m4a, -t 60.0 (bkz. 02_reels_cheesecake.md)
