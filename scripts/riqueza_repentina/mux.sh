#!/usr/bin/env bash
# Mezcla final del video 8 «¿Y si te haces rico de golpe?» (reglas de audio desde el 8.º video):
#  · la voz al frente, un poco comprimida para que las partes suaves no se pierdan (sin subirla aparte);
#  · la música baja sola cuando hay voz (ducking) y sube un poco en las pausas: queda de 18 a 22 dB por debajo;
#  · los efectos ya vienen limitados por sonido.py (6 dB o más por debajo de la voz);
#  · la mezcla final a −14 LUFS integrados y pico real −1 dB (normalización en dos pasadas).
# Antes: python3 scripts/riqueza_repentina/sonido.py y el render mudo de Remotion (src/editorial/index.ts).
# Largo: H.264 en dos pasadas (≈ 90 MB, para GitHub) y copia en alta calidad (CRF 18) en out/. Shorts: CRF 20.
# Uso: bash scripts/riqueza_repentina/mux.sh [largo|shorts|audio|todo]
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=entregas/08-si-te-haces-rico-de-golpe/video
AUD=audio/08-si-te-haces-rico-de-golpe
mkdir -p "$OUT"
QUE=${1:-todo}
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }

norm() { # norm <entrada> <duración> <salida.m4a>: −14 LUFS integrados y pico real por debajo de −1 dB
  # Se mide el volumen, se sube o baja de una vez (lineal, sin cambiar la dinámica) y un limitador muy rápido
  # (con sobremuestreo) frena solo los picos. El techo va en −2.9 dB porque el AAC agrega casi 1 dB en los picos.
  local I G
  I=$(ffmpeg -hide_banner -i "$1" -af "apad,atrim=0:$2,loudnorm=I=-14:TP=-1:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p' | python3 -c "import sys,json;print(json.load(sys.stdin)['input_i'])")
  G=$(python3 -c "print(round(-14.0 - float('$I'), 2))")
  # Después de comprimir se vuelve a medir: si algún pico pasa de −1.5 dB, se baja el techo y se repite.
  local TECHO PICO
  for TECHO in 0.72 0.67 0.62 0.57; do
    ffmpeg -y -hide_banner -loglevel error -i "$1" -af "apad,atrim=0:$2,aresample=48000,aformat=channel_layouts=stereo,volume=${G}dB,aresample=192000,alimiter=limit=$TECHO:level=false:attack=1:release=60,aresample=48000" -c:a aac -b:a 256k -ar 48000 "$3"
    PICO=$(ffmpeg -hide_banner -nostats -i "$3" -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | awk '/Peak:/{print $2}')
    echo "  techo $TECHO: pico real $PICO dB"
    python3 -c "import sys; sys.exit(0 if float('$PICO') <= -1.5 else 1)" && return 0
  done
  echo "el pico real no bajó de −1.5 dB: revisar la mezcla"; return 1
}

mezcla() { # mezcla <voz.wav> <music.wav> <sfx.wav> <duración> <salida.m4a>
  ffmpeg -y -hide_banner -loglevel error -i "$1" -i "$2" -i "$3" -filter_complex \
    "[0]aresample=48000,aformat=channel_layouts=stereo,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=150:makeup=2,apad,asplit=2[v][k];[1]aresample=48000,aformat=channel_layouts=stereo[m];[m][k]sidechaincompress=threshold=0.06:ratio=2:attack=40:release=700:makeup=1[md];[2]aresample=48000,aformat=channel_layouts=stereo[fx];[v][md][fx]amix=inputs=3:normalize=0:duration=shortest,atrim=0:$4[a]" \
    -map "[a]" -c:a pcm_f32le out/rico8-tmp-mezcla.wav
  norm out/rico8-tmp-mezcla.wav "$4" "$5"
  rm -f out/rico8-tmp-mezcla.wav
}

# Parches: si se corrigió alguna escena después del render completo, se renderiza solo ese pedazo y se pega
# encima al codificar. out/rico8-parches.txt tiene una línea por parche: «archivo cuadro_inicial».
# vf <primer índice de entrada de los parches>: arma las entradas y el filtro.
vf() {
  VF=(-map 0:v:0)
  [[ -f out/rico8-parches.txt ]] || return 0
  # todo pasa antes al mismo rango de color: si no, los parches salen más apagados que el resto
  local R="scale=in_range=pc:out_range=tv,format=yuv420p" k=$1 fc="" prev="base" i=0 f f0
  VF=(); fc="[0:v]$R[base];"
  while read -r f f0; do
    [[ -z $f ]] && continue
    VF+=(-i "$f")
    fc+="[$((k + i)):v]$R,setpts=PTS-STARTPTS+$f0/30/TB[p$i];[$prev][p$i]overlay=eof_action=pass:repeatlast=0[o$i];"
    prev="o$i"; i=$((i + 1))
  done < out/rico8-parches.txt
  VF+=(-filter_complex "${fc%;}" -map "[$prev]")
}

if [[ $QUE == largo || $QUE == todo ]]; then
  V=out/rico8-mudo.mp4; T=$(dur "$V")
  mezcla $AUD/largo_narracion_completa.wav out/rico8-music.wav out/rico8-sfx.wav "$T" out/rico8-mezcla.m4a
  vf 1; VF1=("${VF[@]}"); vf 2; VF2=("${VF[@]}")
  P=$(mktemp -d)
  VB=$(python3 -c "print(int(90e6*8/$T/1000 - 265))")
  ffmpeg -y -hide_banner -loglevel error -i "$V" "${VF1[@]}" -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 1 -passlogfile $P/p -an -f mp4 /dev/null
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/rico8-mezcla.m4a "${VF2[@]}" -map 1:a:0 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB * 3))k -bufsize $((VB * 4))k -pix_fmt yuv420p -pass 2 -passlogfile $P/p -c:a copy -movflags +faststart -t "$T" "$OUT/si-te-haces-rico-de-golpe.mp4"
  rm -rf $P
  ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/rico8-mezcla.m4a "${VF2[@]}" -map 1:a:0 -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart -t "$T" out/si-te-haces-rico-de-golpe_alta-calidad.mp4
  echo "largo: $OUT/si-te-haces-rico-de-golpe.mp4 (video ${VB} kbps) y out/si-te-haces-rico-de-golpe_alta-calidad.mp4"
fi

if [[ $QUE == audio ]]; then  # solo vuelve a mezclar el audio y lo cambia en los videos ya hechos
  V=out/rico8-mudo.mp4; T=$(dur "$V")
  mezcla $AUD/largo_narracion_completa.wav out/rico8-music.wav out/rico8-sfx.wav "$T" out/rico8-mezcla.m4a
  for f in "$OUT/si-te-haces-rico-de-golpe.mp4" out/si-te-haces-rico-de-golpe_alta-calidad.mp4; do
    ffmpeg -y -hide_banner -loglevel error -i "$f" -i out/rico8-mezcla.m4a -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart -t "$T" out/rico8-tmp-remux.mp4 && mv out/rico8-tmp-remux.mp4 "$f"
  done
  echo "audio cambiado en el largo"
fi

if [[ $QUE == shorts || $QUE == todo ]]; then
  declare -A NAME=([1]=short_01_gano-dos-veces [2]=short_02_compro-todos-los-boletos [3]=short_03_cobro-disfrazado)
  for n in 1 2 3; do
    V=out/rico8-short$n-mudo.mp4; T=$(dur "$V")
    mezcla $AUD/short_0${n}_narracion.wav out/rico8-short$n-music.wav out/rico8-short$n-sfx.wav "$T" out/rico8-short$n-mezcla.m4a
    ffmpeg -y -hide_banner -loglevel error -i "$V" -i out/rico8-short$n-mezcla.m4a -map 0:v:0 -map 1:a:0 -t "$T" -c:v libx264 -preset slow -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT/${NAME[$n]}.mp4"
    echo "short $n: $OUT/${NAME[$n]}.mp4"
  done
fi
