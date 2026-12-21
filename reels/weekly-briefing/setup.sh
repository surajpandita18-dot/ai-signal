#!/bin/sh
# one-time setup in a fresh container (run from reels/weekly-briefing)
set -e
cd .. && npm install --no-audit --no-fund && cd weekly-briefing
python3 -m venv ../.cbenv && ../.cbenv/bin/pip install -q chatterbox-tts==0.1.7 'setuptools<81'  # perth watermarker needs pkg_resources
python3 -m venv ../.wenv && ../.wenv/bin/pip install -q faster-whisper==1.2.1 librosa noisereduce==3.0.3 pedalboard==0.9.26 soxr soundfile scipy
