#!/usr/bin/env python3
"""tastegate.py: the owner's taste gate BEFORE any full build (PIPELINE-AUDIT P1). Target: under 10 minutes.

    python3 tools/tastegate/tastegate.py <reel-dir>                    # 3 style frames + a voiced 540p animatic -> <reel>/taste/
    python3 tools/tastegate/tastegate.py <reel-dir> --frames 0,21.5,48  # pick the style-frame seconds yourself
    python3 tools/tastegate/tastegate.py <reel-dir> --approve "Suraj 22 Dec 10:14: haan, look sahi hai"   # record his OK
    python3 tools/tastegate/tastegate.py <reel-dir> --status            # approved? (exit 0 yes, 5 no)

What it makes, in <reel>/taste/:
  style_1.jpg style_2.jpg style_3.jpg   full-size frames from the REAL template with the real assets (cover, a proof beat, the turn)
  animatic.mp4                          540x960: one still per shot on the real voice timings + the reel's voice (no motion)
  sheet.jpg                             the 3 style frames side by side, labelled with the line under each
  TASTE-GATE.md                         what to send Suraj + the one question: "Look + story OK?"
  APPROVED.json                         written only by --approve (his words + time). The first full build is refused without it
                                        (tools/preflight/lint.py --gate), unless rules.local.json waives "T-taste".

How it gets the frames (no live code is edited; it only calls each format's own stages):
  reelkit formats (script.json "format": money-ladder, deal-breakdown, scandal-explainer, notebook-doc, attention-doc, and any
      reel with a timeline.json): build.py --stage inputs/voice/gen --no-render -> `reelkit check` (resolves the timeline,
      assembles build/voice.wav) -> engine/render.mjs still (Chrome stills; stills never wait in the render queue).
  tier-board: build.py --stage words, then --stage frame --t T per still (voice = its picked takes; make them first).
  painting-decode: build.py voice + timing, then `stills T,T,...`.
  anything else (a new format): a storyboard animatic: one card per line (the line, its shot note from the direction sheet)
      on a Kokoro take of the lines. Story + pace are judged; the look needs the 3 frames drawn by hand.
The direction sheet (direction.json "style_frames": [{"t": 12.3 | "@line" , "why": ...}], else DIRECTION.md /
DIRECTOR-TABLE.md) picks the style frames; otherwise: the cover, the line nearest 45% and the turn (role twist/turn/reveal, or 80%).
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.realpath(__file__))
AI = os.path.dirname(os.path.dirname(HERE))
IG = os.path.join(AI, 'series', 'ig-studio')
TPL = os.path.join(IG, 'templates')
KIT = os.path.join(AI, 'tools', 'reelkit')
LEMO_PY = os.path.expanduser('~/lemo-opuscar/.venv/bin/python')
TK_FORMATS = {'money-ladder', 'deal-breakdown', 'scandal-explainer', 'notebook-doc', 'attention-doc'}
TURN_ROLES = ('twist', 'turn', 'reveal', 'payoff', 'mirror', 'punch')


def J(p):
    return json.load(open(p))


def sh(cmd, log, cwd=None, ok=(0,), timeout=900):
    t = time.time()
    log.write('$ ' + ' '.join(map(str, cmd)) + '\n'); log.flush()
    p = subprocess.run(list(map(str, cmd)), cwd=cwd, capture_output=True, text=True, timeout=timeout)
    log.write((p.stdout or '')[-3000:] + (p.stderr or '')[-3000:] + f'\n[{time.time() - t:.1f} s, exit {p.returncode}]\n'); log.flush()
    if p.returncode not in ok:
        raise SystemExit(f'step failed ({p.returncode}): {" ".join(map(str, cmd))[:160]}\n' + ((p.stderr or p.stdout) or '')[-800:])
    return p


def py_for(fmt):
    return LEMO_PY if os.path.exists(LEMO_PY) else sys.executable


# ------------------------------------------------------------------ lines + direction

def load_lines(R):
    for p in (os.path.join(R, 'lines.json'), os.path.join(R, 'script.json')):
        if os.path.exists(p):
            L = J(p)
            L = L.get('lines', L) if isinstance(L, dict) else L
            if isinstance(L, list) and L and isinstance(L[0], dict):
                return [{'id': l.get('id', f'l{i:02d}'), 'text': re.sub(r'\[\[[^\]]*\]\]|[*\[\]]', '', l.get('text') or l.get('say') or ''),
                         'role': l.get('role', '')} for i, l in enumerate(L)]
    return []


def load_direction(R):
    """(style frame picks [{'t' or 'line', 'why'}], shot note per line id, direction file name)."""
    picks, notes, name = [], {}, None
    dj = os.path.join(R, 'direction.json')
    if os.path.exists(dj):
        D = J(dj); name = 'direction.json'
        for f in D.get('style_frames', []):
            picks.append(f if isinstance(f, dict) else {'t': f})
        for b in D.get('beats', []):
            if b.get('line'):
                notes[b['line']] = b.get('shot') or b.get('visual') or ''
    for pat in ('DIRECTION*.md', 'DIRECTOR-TABLE*.md', '*DIRECTION*.md'):
        for p in sorted(glob.glob(os.path.join(R, pat))):
            name = name or os.path.basename(p)
            for row in open(p).read().splitlines():   # | id | line | ... | shot | ...  tables: keep the shot/visual cell
                cells = [c.strip() for c in row.strip().strip('|').split('|')]
                if len(cells) >= 3 and re.match(r'^[a-z]{0,3}\d{1,3}[a-z]?$', cells[0], re.I):
                    notes.setdefault(cells[0], max(cells[2:], key=len)[:140])
        if name:
            break
    return picks, notes, name


# ------------------------------------------------------------------ frame sources

class ReelkitSource:
    """Any reel whose look is a reelkit timeline (the 5 tk formats, explained-illustrated, raw reelkit reels)."""
    kind = 'reelkit'

    def __init__(s, R, fmt, log):
        s.R, s.fmt, s.log = R, fmt, log

    def prepare(s, skip_voice=False):
        R, fmt = s.R, s.fmt
        if fmt in TK_FORMATS:
            b = os.path.join(TPL, fmt, 'build.py')
            sh([py_for(fmt), b, R, '--stage', 'inputs'], s.log)
            if not skip_voice:   # Kokoro, cached per line, mac-guard queued; its retime writes build/resolved.json (gen needs it)
                sh([py_for(fmt), b, R, '--stage', 'voice'], s.log, timeout=1500)
            else:                # reuse the voice: word times + retime only
                sh([os.path.join(KIT, 'reelkit'), 'build', R, '--only', 'words', '--no-voice-check'], s.log, timeout=600)
            sh([py_for(fmt), b, R, '--stage', 'cover'], s.log, ok=(0, 1))
            sh([py_for(fmt), b, R, '--stage', 'gen', '--no-render'], s.log)
        elif fmt == 'explained-illustrated':
            b = os.path.join(TPL, fmt, 'build.py')
            if not skip_voice:
                sh([sys.executable, b, R, '--stage', 'voice'], s.log, timeout=1500)
            sh([sys.executable, b, R, '--stage', 'gen'], s.log)
        elif not skip_voice and os.path.exists(os.path.join(R, 'lines.json')):
            sh([os.path.join(KIT, 'reelkit'), 'build', R, '--only', 'voice,words', '--no-voice-check'], s.log, timeout=1500)
        # resolve the timeline + assemble build/voice.wav + boxes (no pixel render): `reelkit check` (exit 3 = layout errors, fine here)
        sh([os.path.join(KIT, 'reelkit'), 'check', R], s.log, ok=(0, 3), timeout=600)
        RT = J(os.path.join(R, 'build', 'resolved.json'))
        s.dur = RT['dur']
        s.lines = [(l['id'], l['t0'], l['t1'], l.get('text', '')) for l in RT['lines']]
        s.scenes = [(sc['t0'], sc['t1'], sc['id']) for sc in RT['scenes'] if not sc.get('cover') and not sc.get('hud')]
        s.voice = os.path.join(R, 'build', 'voice.wav')
        s.cover_at = (J(os.path.join(R, 'timeline.json')).get('cover_at', 0) if os.path.exists(os.path.join(R, 'timeline.json')) else 0)

    def stills(s, ts, out, scale, prefix):
        os.makedirs(out, exist_ok=True)
        ts = [round(min(max(0.0, t), s.dur - 0.05), 2) for t in ts]
        sh(['node', os.path.join(KIT, 'engine', 'render.mjs'), 'still', s.R, '--t', ','.join(f'{t:g}' for t in ts), '--out', out,
            '--prefix', prefix, '--scale', str(scale)], s.log, timeout=900)
        got = []
        for t in ts:
            c = [p for p in glob.glob(os.path.join(out, f'{prefix}*')) if re.search(rf'{prefix}0*{re.escape(f"{t:g}")}(\.0+)?\.(jpe?g|png)$', os.path.basename(p))]
            got.append(c[0] if c else None)
        if any(g is None for g in got):     # render.mjs names files <prefix><t>.jpg; fall back to sorted order
            allf = sorted(glob.glob(os.path.join(out, f'{prefix}*')), key=os.path.getmtime)[-len(ts):]
            got = [g or (allf[i] if i < len(allf) else None) for i, g in enumerate(got)]
        return got


class TierBoardSource:
    kind = 'tier-board'

    def __init__(s, R, fmt, log):
        s.R, s.log = R, log
        s.b = os.path.join(TPL, 'tier-board', 'build.py')

    def prepare(s, skip_voice=False):
        if not glob.glob(os.path.join(s.R, 'build', 'pick.json')):
            raise SystemExit('tier-board: no picked voice takes yet (build/pick.json). Run `build.py <reel> --stage voice` first, '
                             'or make the taste gate on a Kokoro storyboard with --storyboard')
        sh([LEMO_PY, s.b, s.R, '--stage', 'words'], s.log)
        W = J(os.path.join(s.R, 'build', 'words.json'))
        s.lines = [(l['id'], l['start'], l['end'], ' '.join(w['w'] for w in l['words'])) for l in W['lines']]
        s.dur = max(l[2] for l in s.lines) + 1.0
        s.scenes = [(a, b, i) for i, a, b, _ in s.lines]
        s.voice = os.path.join(s.R, 'build', 'voice.wav')
        s.cover_at = 0

    def stills(s, ts, out, scale, prefix):   # one process: the scene loads once (~15 s), then ~0.3 s a frame
        os.makedirs(out, exist_ok=True)
        sh([LEMO_PY, os.path.join(HERE, 'tb_stills.py'), s.R, out, prefix, scale, ','.join(f'{t:.2f}' for t in ts)], s.log, timeout=900)
        return [os.path.join(out, f'{prefix}{t:.2f}.jpg') if os.path.exists(os.path.join(out, f'{prefix}{t:.2f}.jpg')) else None for t in ts]


class PaintingSource:
    kind = 'painting-decode'

    def __init__(s, R, fmt, log):
        s.R, s.log = R, log
        s.b = os.path.join(TPL, 'painting-decode', 'build.py')

    def prepare(s, skip_voice=False):
        if not skip_voice:
            sh([sys.executable, s.b, s.R, 'voice'], s.log, timeout=1500)
        sh([sys.executable, s.b, s.R, 'timing'], s.log)
        L = J(os.path.join(s.R, 'lines.json')); L = L.get('lines', L) if isinstance(L, dict) else L
        s.lines = [(l['id'], l.get('t0', l.get('start', 0)), l.get('t1', l.get('end', 0)), l.get('text', '')) for l in L]
        s.dur = max(l[2] for l in s.lines) + 1.0
        s.scenes = [(a, b, i) for i, a, b, _ in s.lines]
        v = [p for p in (os.path.join(s.R, 'build', 'voice.wav'), os.path.join(s.R, 'out', 'stem_voice.wav')) if os.path.exists(p)]
        s.voice = v[0] if v else None
        s.cover_at = 0

    def stills(s, ts, out, scale, prefix):
        os.makedirs(out, exist_ok=True)
        before = set(glob.glob(os.path.join(s.R, 'build', '**', '*.jpg'), recursive=True) + glob.glob(os.path.join(s.R, 'build', '**', '*.png'), recursive=True))
        sh([sys.executable, s.b, s.R, 'stills', ','.join(f'{t:.2f}' for t in ts)], s.log)
        new = sorted(set(glob.glob(os.path.join(s.R, 'build', '**', '*.jpg'), recursive=True) + glob.glob(os.path.join(s.R, 'build', '**', '*.png'), recursive=True)) - before, key=os.path.getmtime)
        got = []
        for k, t in enumerate(ts):
            src = new[k] if k < len(new) else None
            if not src:
                got.append(None); continue
            dst = os.path.join(out, f'{prefix}{t:.2f}.jpg')
            sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale={int(1080 * scale)}:-2', '-q:v', '3', dst], s.log)
            got.append(dst)
        return got


class StoryboardSource:
    """No template yet: cards with the line + its shot note, on a Kokoro take (reelkit voice in a scratch copy)."""
    kind = 'storyboard'

    def __init__(s, R, fmt, log, notes=None):
        s.R, s.log, s.notes = R, log, notes or {}

    def prepare(s, skip_voice=False):
        L = load_lines(s.R)
        if not L:
            raise SystemExit('no lines.json / script.json lines in ' + s.R)
        T = os.path.join(s.R, 'taste', 'kokoro')
        os.makedirs(T, exist_ok=True)
        json.dump([{'id': l['id'], 'text': l['text']} for l in L], open(os.path.join(T, 'lines.json'), 'w'), indent=1)
        if not os.path.exists(os.path.join(T, 'timeline.json')):
            json.dump({'style': 'graduate_ml', 'fps': 30, 'scenes': [], 'voice': {'voice': 'am_michael'}}, open(os.path.join(T, 'timeline.json'), 'w'))
        sh([os.path.join(KIT, 'reelkit'), 'build', T, '--only', 'voice,words', '--no-voice-check'], s.log, timeout=1500)
        sh([os.path.join(KIT, 'reelkit'), 'check', T], s.log, ok=(0, 3), timeout=600)
        RT = J(os.path.join(T, 'build', 'resolved.json'))
        s.dur = RT['dur']; s.lines = [(l['id'], l['t0'], l['t1'], l.get('text', '')) for l in RT['lines']]
        s.scenes = [(a, b, i) for i, a, b, _ in s.lines]; s.voice = os.path.join(T, 'build', 'voice.wav'); s.cover_at = 0

    def stills(s, ts, out, scale, prefix):
        os.makedirs(out, exist_ok=True); got = []
        W, H = int(1080 * scale), int(1920 * scale)
        for t in ts:
            ln = next((l for l in s.lines if l[1] <= t <= l[2] + 0.4), s.lines[-1])
            card = os.path.join(out, f'{prefix}{t:.2f}.jpg')
            sh([LEMO_PY, os.path.join(HERE, 'cards.py'), 'card', card, W, H, ln[0], ln[3] or '', s.notes.get(ln[0], '') or ''], s.log)
            got.append(card)
        return got


def source_for(R, fmt, log, notes, force_storyboard):
    if force_storyboard:
        return StoryboardSource(R, fmt, log, notes)
    if fmt in TK_FORMATS or fmt == 'explained-illustrated' or (not fmt and os.path.exists(os.path.join(R, 'timeline.json'))):
        return ReelkitSource(R, fmt, log)
    if fmt == 'tier-board':
        return TierBoardSource(R, fmt, log)
    if fmt == 'painting-decode' or os.path.exists(os.path.join(R, 'episode.json')):
        return PaintingSource(R, fmt, log)
    return StoryboardSource(R, fmt, log, notes)


# ------------------------------------------------------------------ picks, animatic, sheet

def pick_frames(src, picks, roles):
    out = []
    by_id = {i: (a, b, t) for i, a, b, t in src.lines}
    for p in picks[:3]:
        t = p.get('t')
        if isinstance(t, str) and t.startswith('@') and t[1:] in by_id:
            a, b, _ = by_id[t[1:]]; t = (a + b) / 2
        if isinstance(t, (int, float)):
            out.append((float(t), p.get('why', 'direction sheet')))
    if len(out) < 3:
        auto = [(max(src.cover_at, 0.4), 'the cover / opening shot')]
        mid = min(src.lines, key=lambda l: abs((l[1] + l[2]) / 2 - 0.45 * src.dur))
        auto.append(((mid[1] + mid[2]) / 2, f'a proof beat ({mid[0]})'))
        turn = [l for l in src.lines if any(r in (roles.get(l[0]) or '') for r in TURN_ROLES)]
        tl = turn[0] if turn else min(src.lines, key=lambda l: abs((l[1] + l[2]) / 2 - 0.8 * src.dur))
        auto.append(((tl[1] + tl[2]) / 2, f'the turn ({tl[0]})'))
        out += auto[len(out):]
    return out[:3]


def animatic_times(src, cap=60):
    """one still per shot (scene) >= 0.5 s, else per line; capped; returns [(t, hold seconds)]."""
    segs = sorted([(a, b) for a, b, _ in src.scenes if b - a >= 0.5]) or sorted((a, b) for _, a, b, _ in src.lines)
    cuts = sorted({0.0} | {round(a, 2) for a, _ in segs if a > 0.05})
    if len(cuts) > cap:
        cuts = [cuts[round(i * (len(cuts) - 1) / (cap - 1))] for i in range(cap)]
    cuts.append(src.dur)
    return [(round(min((a + b) / 2, a + 0.6), 2), b - a) for a, b in zip(cuts, cuts[1:]) if b > a]


def make_animatic(stills, holds, voice, out, log, tmp):
    lst = os.path.join(tmp, 'concat.txt')
    with open(lst, 'w') as f:
        for p, d in zip(stills, holds):
            if p:
                f.write(f"file '{p}'\nduration {max(d, 0.04):.3f}\n")
        f.write(f"file '{[p for p in stills if p][-1]}'\n")
    part = out + '.part.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst]
    if voice and os.path.exists(voice):
        cmd += ['-i', voice, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '128k', '-shortest']
    cmd += ['-vf', 'scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-movflags', '+faststart', part]
    sh(cmd, log, timeout=600)
    os.replace(part, out)


def make_sheet(frames, labels, out, log):
    args = []
    for p, l in zip(frames, labels):
        args += [p, l]
    sh([LEMO_PY, os.path.join(HERE, 'cards.py'), 'sheet', out, *args], log)


# ------------------------------------------------------------------ approval

def approved(R):
    p = os.path.join(R, 'taste', 'APPROVED.json')
    return J(p) if os.path.exists(p) else None


def main():
    ap = argparse.ArgumentParser(description='taste gate: 3 style frames + a voiced animatic before the full build')
    ap.add_argument('reel')
    ap.add_argument('--frames', help='style-frame seconds, e.g. 0,21.5,48 (default: direction sheet, else auto)')
    ap.add_argument('--storyboard', action='store_true', help='cards + a Kokoro take, even if the format could draw frames')
    ap.add_argument('--skip-voice', action='store_true', help='reuse the voice already made (no voice stage)')
    ap.add_argument('--approve', metavar='WORDS', help="record the owner's OK, in his words, with the time")
    ap.add_argument('--status', action='store_true')
    a = ap.parse_args()
    R = os.path.abspath(a.reel); T = os.path.join(R, 'taste'); os.makedirs(T, exist_ok=True)
    if a.status:
        A = approved(R)
        print(f"APPROVED: {A['words']} ({A['at']})" if A else 'not approved yet'); sys.exit(0 if A else 5)
    if a.approve:
        rec = {'words': a.approve, 'at': time.strftime('%Y-%m-%dT%H:%M:%S'),
               'animatic': os.path.exists(os.path.join(T, 'animatic.mp4')),
               'lines_hash': hashlib.sha1(json.dumps(load_lines(R)).encode()).hexdigest()[:12]}
        json.dump(rec, open(os.path.join(T, 'APPROVED.json'), 'w'), indent=1)
        print(f'taste gate approved: {rec}'); return
    t_start = time.time()
    fmt = None
    if os.path.exists(os.path.join(R, 'script.json')):
        fmt = (J(os.path.join(R, 'script.json')).get('format') or '').strip() or None
    picks, notes, dname = load_direction(R)
    roles = {l['id']: l['role'] for l in load_lines(R)}
    log = open(os.path.join(T, 'tastegate.log'), 'w')
    src = source_for(R, fmt, log, notes, a.storyboard)
    t0 = time.time(); src.prepare(a.skip_voice); t_prep = time.time() - t0
    if a.frames:
        picks = [{'t': float(x), 'why': 'picked'} for x in a.frames.split(',')]
    fr = pick_frames(src, picks, roles)
    t0 = time.time()
    style = src.stills([t for t, _ in fr], os.path.join(T, 'frames_full'), 1, 'sf_')
    for k, p in enumerate(style):
        if p:
            shutil.copyfile(p, os.path.join(T, f'style_{k + 1}.jpg'))
    at = animatic_times(src)
    st = src.stills([t for t, _ in at], os.path.join(T, 'frames_540'), 0.5, 'an_')
    t_frames = time.time() - t0
    t0 = time.time()
    make_animatic(st, [d for _, d in at], src.voice, os.path.join(T, 'animatic.mp4'), log, T)
    def line_at(t):
        return next((l for l in src.lines if l[1] - 0.2 <= t <= l[2] + 0.4), None)
    labels = []
    for (t, why) in fr:
        l = line_at(t)
        labels.append((f'{t:.1f}s · {why}' + (f' · {l[0]}: "{l[3][:70]}"' if l else ''))[:160])
    ok = [p for p in [os.path.join(T, f'style_{k + 1}.jpg') for k in range(len(fr))] if os.path.exists(p)]
    if ok:
        make_sheet(ok, labels, os.path.join(T, 'sheet.jpg'), log)
    t_anim = time.time() - t0
    total = time.time() - t_start
    A = approved(R)
    md = [f'# TASTE GATE · {os.path.basename(R)}', '',
          f'Made in **{total / 60:.1f} min** ({src.kind}: prepare {t_prep:.0f} s, {len(at) + len(fr)} stills {t_frames:.0f} s, '
          f'animatic {t_anim:.0f} s) · {time.strftime("%d %b %Y %H:%M")} · {"APPROVED: " + A["words"] if A else "waiting for the OK"}', '',
          '## Send Suraj (in this order)', '',
          '1. `taste/sheet.jpg`: the 3 style frames (the look)',
          f'2. `taste/animatic.mp4`: {src.dur:.0f} s, the real voice over one still per shot (the story and the pace; no motion yet)',
          '', '**One question:** "Look + story OK? Haan, ya kya badlein?"', '',
          'Only after his yes: `python3 tools/tastegate/tastegate.py <reel> --approve "<his words, time>"`, then assets lanes, '
          'Chatterbox takes, craft pass, the full build. The first full build is refused without APPROVED.json (lint gate).', '',
          '## Style frames', '']
    for k, ((t, why), p) in enumerate(zip(fr, style)):
        l = line_at(t)
        md.append(f'- `style_{k + 1}.jpg` at {t:.2f} s: {why}' + (f' · line {l[0]}: "{l[3][:90]}"' if l else ''))
    md += ['', f'Direction sheet: {dname or "none found (auto picks)"} · voice: `{os.path.relpath(src.voice, R) if src.voice else "none"}`',
           '', '## Lines on the clock', '', '| line | from | to | text |', '|---|---|---|---|']
    md += [f'| {i} | {a_:.2f} | {b_:.2f} | {t_[:80]} |' for i, a_, b_, t_ in src.lines]
    if src.kind == 'storyboard':
        md += ['', '_Storyboard mode: the cards show story + pace only. The look needs real frames (a template, or 3 frames drawn by hand)._']
    open(os.path.join(T, 'TASTE-GATE.md'), 'w').write('\n'.join(md) + '\n')
    print(f'taste gate ready in {total / 60:.1f} min ({src.kind}): {T}/sheet.jpg + {T}/animatic.mp4 → {T}/TASTE-GATE.md')


if __name__ == '__main__':
    main()
