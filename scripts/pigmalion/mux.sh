#!/usr/bin/env bash
# Mezcla final del video 7 «El efecto Pigmalión»: voz (+8 dB) + música (baja sola cuando habla la voz)
# + efectos, todo de Epidemic Sound. La voz va comprimida (las partes suaves suben) y la mezcla final a −12 LUFS,
# pico real −1 dB: el creador pidió la narración más fuerte (dic 2026). Antes: python3 scripts/pigmalion/sonido.py
# Largo: H.264 en dos pasadas (≈ 90 MB, para GitHub) y una copia en alta calidad (CRF 18) en out/. Shorts: CRF 20.
# Uso: bash scripts/pigmalion/mux.sh [largo|shorts|todo]
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=entregas/07-el-efecto-pigmalion/video
AUD=audio/07-el-efecto-pigmalion
mkdir -p "$OUT"
QUE=${1:-todo}
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }

voz() { # voz <entrada> <duración> <salida.m4a>: normalización en dos pasadas
  local J
  J=$(ffmpeg -hide_banner -i "$1" -af "apad,atrim=0:$2,loudnorm=I=-12:TP=-1:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
  local mi mtp mlra mth off
  mi=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_i'])")
  mtp=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_tp'])")
  mlra=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_lra'])")
  mth=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_thresh'])")
  off=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['target_offset'])")
  ffmpeg -y -hide_banner -loglevel error -i "$1" -af "apad,atrim=0:$2,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-12:TP=-1:LRA=9:measured_I=$mi:measured_TP=$mtp:measured_LRA=$mlra:measured_thresh=$mth:offset=$off:linear=true,aresample=192000,alimiter=limit=0.76:level=false:attack=1:release=60,aresample=48000" -c:a aac -b:a 256k -ar 48000 "$3"
}

mezcla() { # mezcla <voz.wav> <music.wav> <sfx.wav> <duración> <salida.m4a>
  ffmpeg -y -hide_banner -loglevel error -i "$1" -i "$2" -i "$3" -filter_complex \
    "[0]aresample=48000,aformat=channel_layouts=stereo,acompressor=threshold=-26dB:ratio=3:attack=8:release=150:makeup=2,apad,asplit=2[v0][k];[v0]volume=${VOZ_DB:-8}dB[v];[1]aresample=48000,aformat=channel_layouts=stereo[m];[m][k]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600:makeup=1[md];[2]aresample=48000,aformat=channel_layouts=stereo[fx];[v][md][fx]amix=inputs=3:normalize=0:duration=shortest,atrim=0:$4[a]" \
    -map "[a]" -c:a pcm_f32le out/pigmalion-tmp-mezcla.wav
  voz out/pigmalion-tmp-mezcla.wav "$4" "$5"
  rm -f out/pigmalion-tmp-mezcla.wav
}

if [[ $QUE == largo || $QUE == todo ]]; then
  V=out/pigmalion-collage-mudo.mp4; T=$(dur "$V")
  mezcla $AUD/largo_narracion_completa.wav out/pigmalion-collage-music.wav out/pigmalion-collage-sfx.wav "$T" out/pigmalion-collage-mezcla.m4a
  P=$(mktemp -d)
  VB=$(python3 -c "print(int(90e6*8/$T/1000 - 165))")
  ffmpeg -y -hide_banner -loglevel error -i "$V" -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 1 -passlogfile $P/p -an -f mp4 /dev/null
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/pigmalion-collage-mezcla.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 2 -passlogfile $P/p -c:a copy -movflags +faststart -t "$T" "$OUT/el-efecto-pigmalion.mp4"
  rm -rf $P
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/pigmalion-collage-mezcla.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart -t "$T" out/el-efecto-pigmalion_alta-calidad.mp4
  echo "largo: $OUT/el-efecto-pigmalion.mp4 (video ${VB} kbps) y out/el-efecto-pigmalion_alta-calidad.mp4"
fi

if [[ $QUE == audio ]]; then  # solo vuelve a mezclar el audio y lo cambia en los videos ya hechos (sin recodificar la imagen)
  V=out/pigmalion-collage-mudo.mp4; T=$(dur "$V")
  mezcla $AUD/largo_narracion_completa.wav out/pigmalion-collage-music.wav out/pigmalion-collage-sfx.wav "$T" out/pigmalion-collage-mezcla.m4a
  for f in "$OUT/el-efecto-pigmalion.mp4" out/el-efecto-pigmalion_alta-calidad.mp4; do
    ffmpeg -y -hide_banner -loglevel error -i "$f" -i out/pigmalion-collage-mezcla.m4a -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart -t "$T" out/pigmalion-tmp-remux.mp4 && mv out/pigmalion-tmp-remux.mp4 "$f"
  done
  echo "audio cambiado en el largo"
fi

if [[ $QUE == shorts || $QUE == todo ]]; then
  declare -A NAME=([1]=short_01_lo-que-esperan-de-ti [2]=short_02_el-entrenador-que-ya-sabia [3]=short_03_las-ratas-listas)
  for n in 1 2 3; do
    V=out/pigmalion-cshort$n-mudo.mp4; T=$(dur "$V")
    mezcla $AUD/short_0${n}_narracion.wav out/pigmalion-cshort$n-music.wav out/pigmalion-cshort$n-sfx.wav "$T" out/pigmalion-cshort$n-mezcla.m4a
    ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/pigmalion-cshort$n-mezcla.m4a -map 0:v:0 -map 1:a:0 -t "$T" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT/${NAME[$n]}.mp4"
    echo "short $n: $OUT/${NAME[$n]}.mp4"
  done
fi
