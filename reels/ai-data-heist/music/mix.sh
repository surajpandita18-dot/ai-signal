#!/bin/bash
# Final audio: voice (clean) on top, music bed EQ-carved and ducked under the voice, SFX track from the Remotion render.
# usage: ./mix.sh [sfx.wav]  -> mix-pre.wav (unnormalised) ; loudness to -14 LUFS happens at mux time
set -e
V=../audio/voice-clean.wav; B=bed.wav; S=${1:-}
BED=${BED:--9}
if [ -n "$S" ]; then SIN="-i $S"; SMIX="[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${SFX:-0}dB[fx];[vm][bd][fx]amix=inputs=3"; else SIN=""; SMIX="[vm][bd]amix=inputs=2"; fi
ffmpeg -v error -y -i $V -i $B $SIN -filter_complex \
 "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=656.2,asplit=2[vk][vm];\
  [1:a]volume=${BED}dB,equalizer=f=3000:t=q:w=1.0:g=-4,equalizer=f=900:t=q:w=1.2:g=-2[b];\
  [b][vk]sidechaincompress=threshold=0.025:ratio=4:attack=30:release=600:makeup=1[bd];\
  ${SMIX}:duration=first:normalize=0,atrim=0:656.2[m]" -map "[m]" -ar 48000 mix-pre.wav
