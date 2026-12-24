#!/usr/bin/env python3
"""ML cut finder for teardown --ml. Runs inside tools/remake-venv (torch + TransNetV2 + PySceneDetect).
  remake-venv/bin/python ml_cuts.py <video>   ->  prints JSON {"transnet": [...], "scenedetect": [...]}
Cut times are in seconds (the first frame of each new shot)."""
import json, sys, warnings
warnings.filterwarnings('ignore')
v = sys.argv[1]
out = {}
try:
    from transnetv2_pytorch import TransNetV2
    import torch
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    r = TransNetV2(device=dev).analyze_video(v)
    out['transnet'] = [round(float(s['start_time']), 3) for s in r['scenes'][1:]]
except Exception as e:
    out['transnet_error'] = str(e)[:200]
try:
    from scenedetect import detect, AdaptiveDetector
    out['scenedetect'] = [round(s[0].get_seconds(), 3) for s in detect(v, AdaptiveDetector())[1:]]
except Exception as e:
    out['scenedetect_error'] = str(e)[:200]
print(json.dumps(out))
