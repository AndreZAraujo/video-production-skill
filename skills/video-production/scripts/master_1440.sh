#!/usr/bin/env bash
# Upload master for YouTube: 2560x1440, audio at 48 kHz from the original mix, BT.709 tags.
# YouTube gives 1440p uploads its better encode (VP9/AV1, more bitrate), which also improves
# what 1080p viewers see. Do this once, after the final voice, when nothing else will change.
#
# usage: bash master_1440.sh <video.mp4> <mix.wav> <out.mp4>
#   <video.mp4>  the approved video. Best: a fresh render at 2560x1440 (code-drawn scenes can
#                simply be drawn bigger, which is sharper). Otherwise the 1080p file is upscaled
#                with lanczos here, which still gets the better YouTube encode.
#   <mix.wav>    the final mix before AAC encoding (re-encoding the AAC track loses a generation)
set -euo pipefail
VID=$1; MIX=$2; OUT=$3; RAW="${OUT%.mp4}_raw.mp4"
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$VID")
SCALE=""; [ "$W" != "2560" ] && SCALE="-vf scale=2560:1440:flags=lanczos,setsar=1"
ffmpeg -v error -stats -y -i "$VID" -i "$MIX" -map 0:v:0 -map 1:a:0 $SCALE \
  -c:v libx264 -preset slow -crf 16 -tune animation -profile:v high -pix_fmt yuv420p \
  -g 15 -keyint_min 15 -sc_threshold 0 -bf 2 -flags +cgop \
  -af "aresample=48000:resampler=soxr" -c:a aac -b:a 320k -ar 48000 -shortest "$RAW"
# libx264 doesn't always write the colour description from -color_* flags: stamp BT.709 into the
# bitstream (no re-encode), then put the index at the front for fast start
ffmpeg -v error -y -i "$RAW" -map 0 -c copy \
  -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0 \
  -movflags +faststart "$OUT"
rm "$RAW"
ffprobe -v error -show_entries stream=codec_name,width,height,color_primaries,color_transfer,color_space,sample_rate:format=duration,bit_rate -of default=nw=1 "$OUT"
