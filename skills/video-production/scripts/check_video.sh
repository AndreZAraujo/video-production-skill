#!/usr/bin/env bash
# Automatic checks for a finished video (review step and upload master).
# usage: bash check_video.sh <video.mp4> [still_seconds=2.5]
#   - streams: codec, size, frame rate, pixel format, colour tags, audio rate
#   - loudness: integrated LUFS, true peak, loudness range (YouTube plays at about -14 LUFS)
#   - stills: every stretch where the picture doesn't change for <still_seconds> or more
#     (freezedetect on a 480p copy, noise 0.002); an explainer should never sit still that long
#   - black: stretches of black (fades and dark transitions show up here; check they're intended)
set -euo pipefail
V=$1; D=${2:-2.5}
echo "== streams"
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,color_space,color_primaries,color_transfer,sample_rate,channels:format=duration,bit_rate -of default=nw=1 "$V"
echo "== loudness"
ffmpeg -hide_banner -nostats -i "$V" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I|LRA|Peak):' || echo "(no audio)"
echo "== still stretches of ${D}s or more"
ffmpeg -hide_banner -nostats -i "$V" -map 0:v:0 -vf "scale=-2:480,freezedetect=n=0.002:d=${D}" -f null - 2>&1 \
  | grep -oE 'freeze_(start|end): [0-9.]+' | paste - - | sed 's/freeze_start: //; s/freeze_end: / -> /' || true
echo "== black stretches (0.5 s or more)"
ffmpeg -hide_banner -nostats -i "$V" -map 0:v:0 -vf "scale=-2:480,blackdetect=d=0.5:pix_th=0.06" -f null - 2>&1 \
  | grep -oE 'black_start:[0-9.]+ black_end:[0-9.]+' || true
