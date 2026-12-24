#!/usr/bin/env python3
"""voicefit.py: word lock for remakes (first used on r13). Each phrase is one lines.json line, placed at the reference phrase's start time
(ref/transcript.json), with its Kokoro speed fitted so the phrase fills the reference slot.
  Needs <reel>/phrases.json: {emo:{id:min_speed}, phrases:[{id,t0,t1,text,say?}]}, t0/t1 = the ref phrase times.
  python3 voicefit.py init <reel>      write lines.json + the voice block of timeline.json (first guess)
  python3 voicefit.py fit       after `reelkit build . --only voice,words`: refit speeds and gaps from the voiced lengths
  python3 voicefit.py report    anchor-word error vs the reference (fails words > 0.12 s off)
Loop: init -> build voice -> fit -> build voice -> fit ... until report passes."""
import json, os, sys, re
import soundfile as sf
D = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.getcwd()
# id, ref t0, ref t1, text (captions), say (TTS respelling), role
_PH = json.load(open(f'{D}/phrases.json'))
P = [(p['id'], p['t0'], p['t1'], p['text'], p.get('say')) for p in _PH['phrases']]
EMO = _PH.get('emo', {})          # per-phrase speed floor (slow, weighted lines)
MIN_SP, MAX_SP = 0.85, 1.45
SP_F = f'{D}/build/voicefit.json'

def load_sp():
    return json.load(open(SP_F)) if os.path.exists(SP_F) else {}

SH_F = f'{D}/build/voicefit_shift.json'
def load_sh():
    return json.load(open(SH_F)) if os.path.exists(SH_F) else {}
def write(sp, dur=None):
    lines = []; sh = load_sh()
    for i, (pid, t0, t1, text, say, *_) in enumerate(P):
        s = sp.get(pid, 1.15)
        if dur and pid in dur and i + 1 < len(P):
            gap = round(max(0.0, P[i + 1][1] + sh.get(P[i + 1][0], 0) - (t0 + sh.get(pid, 0) + dur[pid])), 3)
        else:
            gap = round(P[i + 1][1] - t1, 3) if i + 1 < len(P) else 0.0
        l = {'id': pid, 'text': text, 'speed': round(s, 3), 'gap': gap}
        if say: l['say'] = say
        lines.append(l)
    json.dump({'lines': lines}, open(f'{D}/lines.json', 'w'), indent=1)
    os.makedirs(f'{D}/build', exist_ok=True); json.dump(sp, open(SP_F, 'w'), indent=1)

def voiced():
    """per line: voiced length in s (from the line wavs)."""
    out = {}
    for pid, *_ in P:
        f = f'{D}/build/voice/lines/{pid}.wav'
        if os.path.exists(f):
            i = sf.info(f); out[pid] = i.frames / i.samplerate
    return out

def fit():
    sp, dur = load_sp(), voiced()
    for pid, t0, t1, *_ in P:
        if pid not in dur: continue
        target = (t1 - t0) - 0.04
        s = sp.get(pid, 1.15) * dur[pid] / target
        cap = EMO.get(pid)
        s = max(MIN_SP if not cap else cap, min(MAX_SP, s))
        sp[pid] = round(s, 3)
    write(sp, dur)
    for pid, t0, t1, *_ in P:
        if pid in dur: print(f'{pid} slot {t1 - t0:5.2f}  voiced {dur[pid]:5.2f}  -> speed {sp[pid]}')

def align():
    """shift each line so its anchor words sit on the reference on average (median error), without overlapping neighbours."""
    R = json.load(open(f'{D}/build/resolved.json')); sh = load_sh(); dur = voiced()
    ref = json.load(open(f'{D}/ref/transcript.json'))['transcription']
    rw = [(re.sub(r'[^a-z0-9$]', '', w['text'].lower()), w['from_ms'] / 1000) for s in ref for w in s['words']]
    for i, (pid, t0, t1, *_) in enumerate(P):
        l = next(x for x in R['lines'] if x['id'] == pid); errs = []
        for w in l['words']:
            k = re.sub(r'[^a-z0-9$]', '', w['w'].lower()); c = [rt for a, rt in rw if a == k and abs(rt - w['t0']) < 1.5]
            if c and len(k) > 3: errs.append(w['t0'] - min(c, key=lambda x: abs(x - w['t0'])))
        if not errs: continue
        errs.sort(); m = errs[len(errs) // 2]
        cur = sh.get(pid, 0.0); want = cur - m
        prev_end = (P[i - 1][1] + sh.get(P[i - 1][0], 0) + dur.get(P[i - 1][0], 0) + 0.05) if i else 0.0
        nxt = (P[i + 1][1] + sh.get(P[i + 1][0], 0) - 0.05) if i + 1 < len(P) else 99
        lo = prev_end - t0; hi = nxt - dur.get(pid, 0) - t0
        sh[pid] = round(max(lo, min(hi, want)), 3)
    json.dump(sh, open(SH_F, 'w'), indent=1); write(load_sp(), dur); print('shifts', sh)

def report():
    R = json.load(open(f'{D}/build/resolved.json')) if os.path.exists(f'{D}/build/resolved.json') else None
    if not R: print('no build/resolved.json yet'); return
    ref = json.load(open(f'{D}/ref/transcript.json'))['transcription']
    rw = [(re.sub(r'[^a-z0-9$]', '', w['text'].lower()), w['from_ms'] / 1000) for s in ref for w in s['words']]
    ow = [(re.sub(r'[^a-z0-9$]', '', w['w'].lower()), w['t0']) for l in R['lines'] for w in l['words']]
    bad = 0
    for pid, t0, t1, *_ in P:
        l = next(x for x in R['lines'] if x['id'] == pid)
        e0 = l['t0'] - t0 - load_sh().get(pid, 0)
        print(f'{pid} start {l["t0"]:6.2f} (ref {t0:6.2f}, {e0:+.2f})  end {l["t1"]:6.2f} (ref {t1:6.2f}, {l["t1"] - t1:+.2f})')
        if abs(e0) > 0.12: bad += 1
    # shared anchor words: same word in ref and ours, nearest within 1.5 s
    for w, t in ow:
        c = [rt for rw_, rt in rw if rw_ == w and abs(rt - t) < 1.5]
        if c and len(w) > 4:
            e = t - min(c, key=lambda x: abs(x - t))
            if abs(e) > 0.12: print(f'   anchor "{w}" ours {t:.2f} ref {t - e:.2f} ({e:+.2f})'); bad += 1
    print('PASS' if bad == 0 else f'{bad} off by > 0.12 s')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'report'
    if cmd == 'init': write({p[0]: EMO.get(p[0], 1.15) for p in P})
    elif cmd == 'fit': fit()
    elif cmd == 'gaps': write(load_sp(), voiced())
    elif cmd == 'align': align()
    else: report()
