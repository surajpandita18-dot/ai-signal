#!/usr/bin/env python3
"""clips-only-story build: real clips only, no narrator (first reel: r42 "Senator, we run ads", 22 Dec 2026).

    python3 templates/clips-only-story/build.py <reel-dir> --init        # sample sources.json + timeline.json + folders
    python3 templates/clips-only-story/build.py <reel-dir> --stage cut   # cut every source window in sources.json (docclips cut)
    python3 templates/clips-only-story/build.py <reel-dir> --stage words # whisper large-v3 word times per source (cached)
    python3 templates/clips-only-story/build.py <reel-dir> --stage plan  # find each bite by its verified text, print the clock
    python3 templates/clips-only-story/build.py <reel-dir> --stage cover # out/covers/A|B|C.png from cover.json (+ grid crops)
    python3 templates/clips-only-story/build.py <reel-dir> --stage draft # 540p out/draft.mp4 + stems + lines/words/boxes sidecars
    python3 templates/clips-only-story/build.py <reel-dir> --stage final # lint --gate, then 1080p -> out/<reel>-ig.mp4 + -yt hard link
    python3 templates/clips-only-story/build.py <reel-dir> --stage remux --music <track.mp3>   # same picture, another bed

Everything heavy goes through tools/docclips (it takes the mac-guard lock once per command). Encodes go to a scratch file
and are moved into place (never written onto a hard link). See TEMPLATE.md.
"""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
AI = HERE.parents[3]   # ~/Projects/ai-signal
DC = [sys.executable, str(AI / "tools/docclips/docclips.py")]
LINT = AI / "tools/preflight/lint.py"


def run(cmd, **kw):
    print("$", " ".join(map(str, cmd))[:220], flush=True)
    r = subprocess.run(list(map(str, cmd)), **kw)
    if r.returncode:
        raise SystemExit(f"step failed ({r.returncode})")
    return r


def stage_init(R):
    for d in ("assets/src", "build", "out", "taste"):
        (R / d).mkdir(parents=True, exist_ok=True)
    for f in ("sources.json", "timeline.json", "cover.json"):
        if not (R / f).exists():
            shutil.copy(HERE / "sample" / f, R / f)
    print(f"init {R}: edit sources.json (windows), timeline.json (bites by verified text), cover.json")


def stage_cut(R):
    S = json.loads((R / "sources.json").read_text())
    for s in S["windows"]:
        out = R / "assets/src" / f"{s['name']}.mp4"
        if out.exists():
            print("have", out.name)
            continue
        run(DC + ["cut", S["feeds"].get(s["feed"], s["feed"]), s["start"], s["end"], "-o", out, "--fit", "src",
                  "--max", str(s.get("max", 40)), "--raw-audio"])


def stage_words(R):
    clips = sorted((R / "assets/src").glob("*.mp4"))
    todo = [c for c in clips if not c.with_suffix(".whisper.json").exists()]
    if todo:
        run(DC + ["words", *todo, "--model", "large-v3"])


def stage_plan(R):
    run(DC + ["stitch", R / "timeline.json", "--plan-only"])


VENV_PY = AI / "tools/docclips/.venv/bin/python"   # has Pillow + numpy


def stage_cover(R):
    run([VENV_PY, "-c", f"import sys; sys.path.insert(0, {str(HERE)!r}); import cover; cover.build({str(R)!r})"])


def stage_draft(R):
    run(DC + ["stitch", R / "timeline.json", "--draft", "-o", R / "out/draft.mp4"])


def stage_final(R, skip_gate=False):
    if not skip_gate:
        r = subprocess.run([sys.executable, str(LINT), str(R), "--gate"])
        if r.returncode:
            raise SystemExit("lint gate refused the final (run the draft + lint.py first, fix or waive in rules.local.json)")
    name = R.name
    scratch = R / "build" / f"{name}-final.scratch.mp4"
    run(DC + ["stitch", R / "timeline.json", "-o", scratch])
    ig = R / "out" / f"{name}-ig.mp4"
    os.replace(scratch, ig)                  # mv into place: a fresh inode, never encoded onto a hard link
    yt = R / "out" / f"{name}-yt.mp4"
    if yt.exists() or yt.is_symlink():
        yt.rename(R / "build" / f"{name}-yt.prev.mp4")   # moved aside, never deleted
    os.link(ig, yt)
    print(f"final: {ig}\n       {yt} (hard link)")


def stage_remux(R, music, label):
    """Same picture, another bed: re-mix the audio only (the video stream is copied)."""
    tl = json.loads((R / "timeline.json").read_text())
    tl["music"]["file"] = str(Path(music).resolve())
    alt = R / "build" / f"timeline-{label}.json"
    alt.write_text(json.dumps(tl, indent=1))
    run(DC + ["stitch", alt, "--audio-only", "-o", R / "build" / f"mix-{label}.wav"])
    ig = R / "out" / f"{R.name}-ig.mp4"
    scratch = R / "build" / f"alt-{label}.scratch.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", ig, "-i", R / "build" / f"mix-{label}.wav", "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-shortest", scratch])
    os.replace(scratch, R / "out" / f"{R.name}-ig-music-{label}.mp4")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reel")
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--stage", choices=["cut", "words", "plan", "cover", "draft", "final", "remux"])
    ap.add_argument("--music")
    ap.add_argument("--label", default="alt")
    ap.add_argument("--skip-gate", action="store_true")
    a = ap.parse_args()
    R = Path(a.reel).resolve()
    t0 = time.time()
    if a.init:
        return stage_init(R)
    st = a.stage
    if st == "cut": stage_cut(R)
    elif st == "words": stage_words(R)
    elif st == "plan": stage_plan(R)
    elif st == "cover": stage_cover(R)
    elif st == "draft": stage_draft(R)
    elif st == "final": stage_final(R, a.skip_gate)
    elif st == "remux": stage_remux(R, a.music, a.label)
    print(f"[{st}] {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
