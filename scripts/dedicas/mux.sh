#!/usr/bin/env bash
# Une el video mudo con la narración de «¿A qué te dedicas?». Solo voz (regla del canal), a −14 LUFS y pico real −1.5 dB.
# Largo: H.264 en dos pasadas con tamaño objetivo ≈ 90 MB (para que entre en GitHub, límite 100 MB). Shorts: CRF 20.
# Uso: bash scripts/dedicas/mux.sh [largo|shorts|shorts-collage|sonido|todo|audio]
#   sonido: el largo collage y sus 3 shorts con música y efectos de Epidemic Sound (antes: python3 scripts/dedicas/sonido.py).
#   shorts-collage: los 3 shorts en el estilo collage (out/dedicas-cshortN-mudo.mp4).
#   alta: versión del largo en calidad alta (CRF 18) en out/, para entregar fuera de GitHub.
#   audio: rehace solo el audio de los videos ya entregados (copia la imagen sin recodificar).
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=entregas/05-a-que-te-dedicas/video
AUD=audio/05-a-que-te-dedicas
mkdir -p "$OUT"
QUE=${1:-todo}
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }

# Normalización en dos pasadas (mide y luego corrige), para que el volumen quede parejo.
voz() { # voz <entrada> <duración> <salida.m4a>
  local J
  J=$(ffmpeg -hide_banner -i "$1" -af "apad,atrim=0:$2,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
  local mi mtp mlra mth off
  mi=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_i'])")
  mtp=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_tp'])")
  mlra=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_lra'])")
  mth=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['input_thresh'])")
  off=$(echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['target_offset'])")
  ffmpeg -y -hide_banner -loglevel error -i "$1" -af "apad,atrim=0:$2,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$mi:measured_TP=$mtp:measured_LRA=$mlra:measured_thresh=$mth:offset=$off:linear=true,aresample=192000,alimiter=limit=${LIM:-0.55}:level=false:attack=${ATK:-1}:release=60,aresample=48000" -c:a aac -b:a 160k -ar 48000 "$3"
}

# Mezcla de voz + música (baja sola cuando habla la voz) + efectos; después, el mismo −14 LUFS de siempre.
# La voz va +8 dB sobre la música y los efectos (pedido del creador, 1 dic).
# Las pistas de música y efectos las arma scripts/dedicas/sonido.py.
mezcla() { # mezcla <voz.wav> <music.wav> <sfx.wav> <duración> <salida.m4a>
  ffmpeg -y -hide_banner -loglevel error -i "$1" -i "$2" -i "$3" -filter_complex \
    "[0]aresample=48000,aformat=channel_layouts=stereo,apad,asplit=2[v0][k];[v0]volume=${VOZ_DB:-8}dB[v];[1]aresample=48000,aformat=channel_layouts=stereo[m];[m][k]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600:makeup=1[md];[2]aresample=48000,aformat=channel_layouts=stereo[fx];[v][md][fx]amix=inputs=3:normalize=0:duration=shortest,atrim=0:$4[a]" \
    -map "[a]" -c:a pcm_f32le out/dedicas-tmp-mezcla.wav
  voz out/dedicas-tmp-mezcla.wav "$4" "$5"
}

# sonido: video largo collage y sus shorts con música y efectos (Epidemic Sound).
if [[ $QUE == sonido ]]; then
  V=out/dedicas-collage-mudo.mp4; T=$(dur "$V")
  mezcla $AUD/largo_narracion_completa.wav out/dedicas-collage-music.wav out/dedicas-collage-sfx.wav "$T" out/dedicas-collage-mezcla.m4a
  P=$(mktemp -d)
  VB=$(python3 -c "print(int(90e6*8/$T/1000 - 165))")
  ffmpeg -y -hide_banner -loglevel error -i "$V" -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 1 -passlogfile $P/p -an -f mp4 /dev/null
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-collage-mezcla.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 2 -passlogfile $P/p -c:a copy -movflags +faststart -t "$T" "$OUT/a-que-te-dedicas.mp4"
  rm -rf $P
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-collage-mezcla.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart -t "$T" out/a-que-te-dedicas_collage_alta-calidad.mp4
  echo "largo con sonido: $OUT/a-que-te-dedicas.mp4 y out/a-que-te-dedicas_collage_alta-calidad.mp4"
  declare -A NAME=([1]=short_01_los-3-segundos [2]=short_02_ferrari [3]=short_03_meritocracia)
  for n in 1 2 3; do
    V=out/dedicas-cshort$n-mudo.mp4; T=$(dur "$V")
    mezcla $AUD/short_0${n}_narracion.wav out/dedicas-cshort$n-music.wav out/dedicas-cshort$n-sfx.wav "$T" out/dedicas-cshort$n-mezcla.m4a
    ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-cshort$n-mezcla.m4a -map 0:v:0 -map 1:a:0 -t "$T" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT/${NAME[$n]}.mp4"
    echo "short $n con sonido: $OUT/${NAME[$n]}.mp4"
  done
  rm -f out/dedicas-tmp-mezcla.wav
  exit 0
fi

if [[ $QUE == audio ]]; then
  declare -A SRC=([a-que-te-dedicas]=largo_narracion_completa [short_01_los-3-segundos]=short_01_narracion [short_02_ferrari]=short_02_narracion [short_03_meritocracia]=short_03_narracion)
  for b in "${!SRC[@]}"; do
    F=$OUT/$b.mp4; T=$(dur "$F")
    voz $AUD/${SRC[$b]}.wav "$T" out/dedicas-tmp-voz.m4a
    ffmpeg -y -hide_banner -loglevel error -i "$F" -i out/dedicas-tmp-voz.m4a -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart -t "$T" out/dedicas-tmp.mp4
    mv out/dedicas-tmp.mp4 "$F"; echo "audio: $F"
  done
  exit 0
fi

# collage: la versión nueva del video en el estilo collage (GitHub ≈ 90 MB y copia en alta calidad en out/).
if [[ $QUE == collage ]]; then
  V=out/dedicas-collage-mudo.mp4; T=$(dur "$V")
  voz $AUD/largo_narracion_completa.wav "$T" out/dedicas-collage-voz.m4a
  P=$(mktemp -d)
  VB=$(python3 -c "print(int(90e6*8/$T/1000 - 165))")
  ffmpeg -y -hide_banner -loglevel error -i "$V" -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 1 -passlogfile $P/p -an -f mp4 /dev/null
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-collage-voz.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 2 -passlogfile $P/p -c:a copy -movflags +faststart -t "$T" "$OUT/a-que-te-dedicas.mp4"
  rm -rf $P
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-collage-voz.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart -t "$T" out/a-que-te-dedicas_collage_alta-calidad.mp4
  echo "collage: $OUT/a-que-te-dedicas.mp4 (video ${VB} kbps) y out/a-que-te-dedicas_collage_alta-calidad.mp4"
  exit 0
fi

if [[ $QUE == alta ]]; then
  V=out/dedicas-mudo.mp4; T=$(dur "$V")
  [ -s out/dedicas-voz.m4a ] || voz $AUD/largo_narracion_completa.wav "$T" out/dedicas-voz.m4a
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-voz.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart -t "$T" out/a-que-te-dedicas_alta-calidad.mp4
  echo "alta: out/a-que-te-dedicas_alta-calidad.mp4"
  exit 0
fi

if [[ $QUE == largo || $QUE == todo ]]; then
  V=out/dedicas-mudo.mp4
  T=$(dur "$V")
  voz $AUD/largo_narracion_completa.wav "$T" out/dedicas-voz.m4a
  P=$(mktemp -d)
  VB=$(python3 -c "print(int(90e6*8/$T/1000 - 165))")
  ffmpeg -y -hide_banner -loglevel error -i "$V" -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 1 -passlogfile $P/p -an -f mp4 /dev/null
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-voz.m4a -map 0:v:0 -map 1:a:0 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 2 -passlogfile $P/p -c:a copy -movflags +faststart -t "$T" "$OUT/a-que-te-dedicas.mp4"
  rm -rf $P
  echo "largo: $OUT/a-que-te-dedicas.mp4 (video ${VB} kbps)"
fi

if [[ $QUE == shorts || $QUE == todo || $QUE == shorts-collage ]]; then
  declare -A NAME=([1]=short_01_los-3-segundos [2]=short_02_ferrari [3]=short_03_meritocracia)
  for n in 1 2 3; do
    V=out/dedicas-short$n-mudo.mp4
    [[ $QUE == shorts-collage ]] && V=out/dedicas-cshort$n-mudo.mp4
    T=$(dur "$V")
    voz $AUD/short_0${n}_narracion.wav "$T" out/dedicas-short$n-voz.m4a
    ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/dedicas-short$n-voz.m4a -map 0:v:0 -map 1:a:0 -t "$T" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT/${NAME[$n]}.mp4"
    echo "short $n: $OUT/${NAME[$n]}.mp4"
  done
fi
