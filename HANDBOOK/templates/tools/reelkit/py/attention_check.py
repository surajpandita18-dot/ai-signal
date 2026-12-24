#!/usr/bin/env python3
"""Attention check for a rendered reel (ffmpeg only, no installs).
Usage: python3 -I attention_check.py reel.mp4 [out.json]
Gates (from TOOLS-RESEARCH-2026-12-14.md, calibrate on past reels):
  frame0 not black (YAVG > 25), no black frames, no static stretch > 2.0 s,
  ~>= 10 cuts/min, integrated loudness -14 +/- 1 LUFS, true peak <= -1 dBTP."""
import json, re, subprocess, sys

def ff(args):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *args, "-f", "null", "-"],
                       capture_output=True, text=True)
    return p.stderr

src = sys.argv[1]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())

# One decode for every video gate (black, freeze, cuts) and one for the audio, run at the same time (the old version decoded
# the whole film five times in a row). Same filters and thresholds as before, so the verdicts are unchanged.
import concurrent.futures as cf
with cf.ThreadPoolExecutor(3) as ex:
    j0 = ex.submit(ff, ["-i", src, "-vf", "select=eq(n\\,0),signalstats,metadata=print", "-frames:v", "1"])
    jv = ex.submit(ff, ["-i", src, "-an", "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=0.003:d=2,scdet=threshold=10,metadata=print"])
    ja = ex.submit(ff, ["-i", src, "-vn", "-af", "ebur128=peak=true"])
    v0, vv, lo = j0.result(), jv.result(), ja.result()
y0 = re.findall(r"YAVG[:=]([\d.]+)", v0)
frame0 = float(y0[0]) if y0 else None
blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", vv)
freezes = [(float(a), float(b)) for a, b in zip(re.findall(r"freeze_start: ([\d.]+)", vv), re.findall(r"freeze_end: ([\d.]+)", vv))]
cuts = len(re.findall(r"lavfi\.scd\.time", vv))
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", lo); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)

r = {"file": src, "duration_s": round(dur, 2), "frame0_luma": frame0,
     "black_segments": [[float(a), float(b)] for a, b in blacks],
     "static_over_2s": [[round(a, 2), round(b, 2)] for a, b in freezes],
     "cuts": cuts, "cuts_per_min": round(cuts / dur * 60, 1) if dur else None,
     "lufs": float(I[-1]) if I else None, "true_peak_db": float(TP[-1]) if TP else None}
fails = []
if frame0 is None or frame0 < 25: fails.append("frame 0 too dark")
if r["black_segments"]: fails.append("black frames")
if freezes: fails.append(f"{len(freezes)} static stretch(es) > 2 s")
notes = []
if r["cuts_per_min"] is not None and r["cuts_per_min"] < 10: notes.append("few hard cuts: fine for one-take camera moves, check a change every 3-5 s by eye")
if r["lufs"] is not None and abs(r["lufs"] + 14) > 1: fails.append("loudness off -14 LUFS")
if r["true_peak_db"] is not None and r["true_peak_db"] > -1: fails.append("true peak > -1 dB")
r["verdict"] = "PASS" if not fails else "FIX"; r["fails"] = fails; r["notes"] = notes
out = json.dumps(r, indent=2); print(out)
if len(sys.argv) > 2: open(sys.argv[2], "w").write(out)
