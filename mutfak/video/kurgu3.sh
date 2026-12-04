#!/bin/zsh
# Bi Tepsi · mini cheesecake sinematik Reels v3 (1080x1920, 30 fps, ~43 sn, 95 BPM; kesmeler 1-2 vuruşta)
# Referans tarzı: karanlık-sıcak renk, derin siyahlar, film greni, güçlü vinyet, yakın detay planları,
# kutusuz zarif başlık, sonda siyaha kararma ve koyu logo kartı. Filigran yok, adım yazısı yok.
# Bilgisayarı yormamak için: tek tek, nice, 2 çekirdek, donanım çözme/kodlama (VideoToolbox).
# Müzik: muzik3.py (+ dosyadaki EQ zinciri) -> katmanlar/muzik_sinema.m4a. Katmanlar: baslik.png, sinema_son.png.
# Kullanım: zsh ~/claude/.video-araclari/kurgu3.sh [çekim_no ...]   (boşsa hepsi)
set -e
A=~/claude/.video-araclari
F=$A/ffmpeg
K=$A/katmanlar
S=~/Downloads/"bi tepsi"
O=$A/parcalar3
mkdir -p $O
B=0.63157895   # vuruş (sn), 95 BPM

# sinematik renk: siyahlar derin, vurgular yumuşak, doygunluk hafif düşük, gölgeler sıcak, film greni, vinyet
RENK="curves=master='0/0 0.12/0.055 0.5/0.46 0.88/0.86 1/0.95',eq=saturation=0.9:contrast=1.04:gamma=0.97,colorbalance=rs=0.05:gs=0.01:bs=-0.04:rm=0.02:bm=-0.02:rh=0.02:bh=-0.03,unsharp=5:5:0.4,vignette=angle=PI/4.2,noise=alls=5:allf=t"
HDR="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"

# cekim <no> <klip> <giriş_sn> <hız> <vuruş> <katman|-> <giriş: none|flash|black> <çıkış: none|black> <zoom> <mx> <my> <itme> [hdr]
cekim() {
  local no=$1 klip=$2 ss=$3 hiz=$4 nb=$5 kat=$6 gir=$7 cik=$8 z=$9 cx=${10} cy=${11} it=${12} hdr=${13:-0}
  local d=$(( nb * B ))
  local kd=$(( d * hiz + 0.3 ))
  local pre=""; [[ $hdr == 1 ]] && pre="$HDR,"
  local g=""
  [[ $gir == flash ]] && g="$g,fade=t=in:st=0:d=0.14:color=white"
  [[ $gir == black ]] && g="$g,fade=t=in:st=0:d=0.45"
  [[ $cik == black ]] && g="$g,fade=t=out:st=$(( d - 0.6 )):d=0.6"
  local v="[0:v]${pre}setpts=(PTS-STARTPTS)/$hiz,fps=30,scale=1080:1920,crop=w=iw/${z}:h=ih/${z}:x='max(0,min(iw-ow,${cx}*iw-ow/2))':y='max(0,min(ih-oh,${cy}*ih-oh/2))',scale=1080:1920:flags=lanczos,scale=w='trunc(1080*(1+${it}*t/${d})/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,$RENK$g,trim=duration=$d,format=yuv420p[v0]"
  local ins=(-hwaccel videotoolbox -ss $ss -t $kd -i "$S/$klip")
  local chain="$v"; local last="v0"
  if [[ $kat != - ]]; then
    ins+=(-loop 1 -t $d -i $K/$kat.png)
    chain="$chain;[1:v]format=rgba,fade=t=in:st=0.35:d=0.5:alpha=1,fade=t=out:st=$(( d - 0.4 )):d=0.35:alpha=1[k1];[v0][k1]overlay=0:0:format=auto[v1]"
    last="v1"
  fi
  nice -n 15 $F -hide_banner -v error -y -threads 2 -filter_threads 1 "${ins[@]}" \
    -filter_complex "$chain" -map "[$last]" -an -r 30 \
    -c:v h264_videotoolbox -b:v 14M -profile:v high -pix_fmt yuv420p -t $d "$O/$no.mp4"
  echo "çekim $no tamam ($klip @$ss x$hiz, ${nb} vuruş)"
}

logo() {
  local d=$(( 6 * B ))
  nice -n 15 $F -hide_banner -v error -y -threads 2 -filter_threads 1 -loop 1 -t $d -i $K/sinema_son.png \
    -filter_complex "[0:v]fps=30,scale=1080:1920,scale=w='trunc(1080*(1+0.03*t/${d})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,noise=alls=4:allf=t,fade=t=in:st=0.15:d=0.7,format=yuv420p[v]" \
    -map "[v]" -an -r 30 -c:v h264_videotoolbox -b:v 8M -profile:v high -pix_fmt yuv420p -t $d "$O/99.mp4"
  echo "çekim 99 tamam (logo)"
}

hepsi=(01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 99)
secim=(${@:-$hepsi})
for p in $secim; do
  case $p in
    #     no klip      giriş hız   vuruş katman  giriş çıkış zoom  mx   my   itme hdr
    01) cekim 01 13.MOV   0.3  0.8  4  baslik black none  1.3  0.45 0.5  0.06 1 ;;  # kanca: orman meyveli tabak + başlık
    02) cekim 02 1.MOV    2.0  1.0  2  -      none  none  1.5  0.55 0.5  0.06 ;;    # kalıp konuyor
    03) cekim 03 1.MOV    3.0  14.0 2  -      none  none  1.15 0.5  0.5  0.04 ;;    # tepsi dolar (zaman atlaması)
    04) cekim 04 2.MOV    9.6  1.5  2  -      none  none  1.7  0.5  0.6  0.08 ;;    # bisküvi ezilir
    05) cekim 05 3..MOV   4.6  1.0  2  -      none  none  1.3  0.5  0.55 0.05 ;;    # tereyağı gelir
    06) cekim 06 3..MOV   5.9  0.7  4  -      none  none  1.8  0.52 0.6  0.10 ;;    # tereyağı akar (ağır çekim)
    07) cekim 07 5..MOV   1.5  1.0  2  -      none  none  1.4  0.5  0.5  0.05 ;;    # krem peynir
    08) cekim 08 5..MOV   7.9  1.0  2  -      none  none  1.6  0.52 0.48 0.08 ;;    # şeker akar
    09) cekim 09 6.MOV    2.0  1.5  2  -      none  none  1.6  0.5  0.6  0.06 ;;    # çırpma
    10) cekim 10 6.MOV    8.0  1.0  2  -      none  none  1.3  0.5  0.5  0.05 ;;    # krema eklenir
    11) cekim 11 7.MOV    1.3  1.0  2  -      none  none  1.5  0.55 0.52 0.06 ;;    # toz eklenir
    12) cekim 12 8.MOV    36.0 1.0  2  -      none  none  1.8  0.55 0.6  0.08 ;;    # ipek kıvam
    13) cekim 13 9...MOV  10.7 1.0  2  -      none  none  1.3  0.5  0.5  0.05 ;;    # taban kalıba
    14) cekim 14 9...MOV  49.0 1.0  2  -      none  none  1.6  0.45 0.65 0.06 ;;    # bardakla bastırma
    15) cekim 15 10.MOV   3.9  1.0  2  -      flash none  1.2  0.5  0.5  0.05 ;;    # DROP: krema kepçeyle
    16) cekim 16 10.MOV   5.16 0.65 6  -      none  none  1.7  0.55 0.6  0.12 ;;    # krema akar, kalıp dolar (ağır çekim)
    17) cekim 17 10.MOV   8.0  60.0 2  -      none  none  1.1  0.5  0.5  0.04 ;;    # bütün kalıplar dolar
    18) cekim 18 11.MOV   2.2  1.0  2  -      none  none  1.3  0.5  0.5  0.05 ;;    # limon sosu gelir
    19) cekim 19 11.MOV   4.0  0.6  4  -      none  none  1.8  0.55 0.62 0.12 ;;    # limon sosu yayılır (ağır çekim)
    20) cekim 20 12.MOV   3.0  1.0  2  -      none  none  1.4  0.35 0.45 0.05 ;;    # orman meyvesi sosu gelir
    21) cekim 21 12.MOV   5.0  0.6  4  -      none  none  1.8  0.3  0.47 0.12 ;;    # orman meyvesi sosu akar (ağır çekim)
    22) cekim 22 12.MOV   7.0  55.0 2  -      none  none  1.1  0.5  0.5  0.04 ;;    # bütün kalıplar soslanır
    23) cekim 23 13.MOV   1.0  0.8  3  -      none  none  1.35 0.45 0.55 0.08 1 ;;  # final: orman meyveli yakın
    24) cekim 24 13.MOV   5.6  0.8  3  -      none  black 1.3  0.5  0.55 0.08 1 ;;  # final: limonlu, siyaha kararır
    99) logo ;;                                                                        # koyu logo kartı (boom)
  esac
done
# Birleştirme: parcalar3 sırayla concat + muzik_sinema.m4a, -t 42.95, ses sonda 1 sn kararır (afade).
