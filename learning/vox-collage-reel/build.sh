#!/usr/bin/env bash
# Rebuild the reel from scratch. Free: no paid APIs.
# Needs: python3, node + playwright (Chromium), ffmpeg, and network access to
# huggingface.co (+ its CDN hosts) for the voice and cut-out models.
set -euo pipefail
cd "$(dirname "$0")"

# 1. Python tools (voice, cut-outs, audio)
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q kokoro-onnx soundfile pillow scipy

# 2. Models (free, open source) - ignored by git
mkdir -p kmodel
HF=https://huggingface.co
# Full-precision model (325 MB). The fp16 one randomly returns empty audio.
[ -f kmodel/model.onnx ] || curl -sL -o kmodel/model.onnx "$HF/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/onnx/model.onnx"
for v in af_heart am_michael bf_emma am_fenrir af_bella bm_george; do
  [ -f kmodel/$v.bin ] || curl -sL -o kmodel/$v.bin "$HF/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/voices/$v.bin"
done
# Only needed when cutting out new archive images:
# curl -sL -o kmodel/birefnet_lite.onnx "$HF/onnx-community/BiRefNet_lite-ONNX/resolve/main/onnx/model.onnx"
# .venv/bin/python cutout.py input.jpg src/output.png

# 3. Voiceover -> vo_af_heart.wav + segs_af_heart.json (line timings for captions)
.venv/bin/python voice.py af_heart

# 4. Frames (30 fps) -> f/0000.jpg ...
mkdir -p f && rm -f f/*.jpg
REEL=reel.html DUR=27.2 NODE_PATH="$(npm root -g)" node render.js "$PWD" 30

# 5. Music + sound effects -> music.wav, sfx2.wav
.venv/bin/python audio.py

# 6. Mix (music ducks under the voice) and encode
ffmpeg -v error -y -i vo_af_heart.wav -i music.wav -i sfx2.wav -filter_complex \
 "[0]aresample=44100,apad=whole_dur=27.2,asplit=2[vo][sc];[1]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=350[md];[2]volume=0.35[s];[vo][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map "[a]" -ar 44100 mix.wav
ffmpeg -v error -y -framerate 30 -i f/%04d.jpg -i mix.wav -c:v libx264 -preset slow -crf 24 \
 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -shortest -movflags +faststart output/hallucination-reel.mp4
echo "Done: output/hallucination-reel.mp4"
