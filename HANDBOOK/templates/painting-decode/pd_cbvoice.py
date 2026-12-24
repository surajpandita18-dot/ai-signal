# painting-decode: "Voice 3" narration (Suraj's pick, 19 Dec 2026) = original Chatterbox + a 10 s Kokoro am_michael reference,
# with emotion set per line (episode.json line keys "ex" = exaggeration, "cfg" = cfg_weight). Writes the same
# build/voice/lines/<id>.wav + build/voice/manifest.json that the Kokoro path writes, so timing/mix/render are unchanged.
#   python3 pd_cbvoice.py <reel> job     -> tools/voice-clone/jobs/<name>-cb.json  (takes into build/cb_takes)
#   (HEAVY, under the mac-guard lock)      tools/voice-clone/run_until_done.sh <job>
#   python3 pd_cbvoice.py <reel> pick    -> best take per line (whisper word check first) -> build/cb_pick/<id>.wav
#   python3 pd_cbvoice.py <reel> align   -> whisper word times (onsets snapped to the voice energy) -> manifest.json
# Line text: "tts" is the respelling Chatterbox reads (names: "Hole-bine", "Poh-lee-zee"); captions and the word check use "text".
# build.py <reel> voice runs all of it when episode.json voice.engine == "chatterbox".
import json, os, re, subprocess, sys

R = os.path.abspath(sys.argv[1]); ST = sys.argv[2]
E = json.load(open(f'{R}/episode.json')); V = E.get('voice', {})
VC = os.path.expanduser('~/Projects/ai-signal/tools/voice-clone')
name = E.get('name', os.path.basename(R)); JOB = f'{VC}/jobs/{name}-cb.json'
plain = lambda s: re.sub(r'\s+', ' ', s.replace('|', ' ')).strip()
TAKES, PICK = f'{R}/build/cb_takes', f'{R}/build/cb_pick'

if ST == 'job':
    items = []
    for l in E['lines']:
        ex = float(l.get('ex', 0.6)); cfg = float(l.get('cfg', 0.35 if ex >= 0.7 else 0.42))
        items.append({'id': l['id'], 'text': plain(l.get('tts', l['text'])), 'takes': int(l.get('takes', V.get('takes', 2))),
                      'params': {'exaggeration': ex, 'cfg_weight': cfg}})
    J = {'engine': 'cb', 'ref': 'refs/kokoro_michael_ref.wav', 'speaker_avg': False, 'out': TAKES,
         'params': {'exaggeration': 0.6, 'cfg_weight': 0.42, 'temperature': 0.8}, 'items': items}
    json.dump(J, open(JOB, 'w'), indent=1); print(JOB, len(items), 'lines'); sys.exit(0)

if ST == 'pick':
    lj = f'{R}/build/cb_lines.json'
    json.dump([{'id': l['id'], 'text': plain(l['text']), 'say': plain(l['text'])} for l in E['lines']], open(lj, 'w'))
    sys.exit(subprocess.call(['python3', f'{VC}/pick.py', TAKES, lj, PICK]))

if ST == 'align':
    code = r'''
import json, sys, os, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
R, PICK, lines = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
wm = WhisperModel('small.en', device='cpu', compute_type='int8')
os.makedirs(f'{R}/build/voice/lines', exist_ok=True); man = {}
for l in lines:
    a, sr = sf.read(f"{PICK}/{l['id']}.wav", dtype='float32')
    if a.ndim > 1: a = a.mean(1)
    pre = np.zeros(int(l['pre'] * sr), np.float32); a = np.concatenate([pre, a, np.zeros(int(0.05 * sr), np.float32)])
    sf.write(f"{R}/build/voice/lines/{l['id']}.wav", a, sr)
    # faster-whisper takes a numpy array as 16 kHz: hand it 24 kHz and every time comes back x1.5 (r37 v2 bug: shots and
    # captions trailed the voice by up to 3.3 s), so resample first
    a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32) if sr != 16000 else a
    segs, _ = wm.transcribe(a16, language='en', word_timestamps=True, initial_prompt=l['text'], beam_size=5)
    kw = [{'w': w.word.strip(), 't0': float(w.start), 't1': float(w.end)} for s in segs for w in s.words]
    # whisper lets a word after a pause start inside the silence: move each onset to where the voice really starts
    h = int(0.01 * sr); env = np.array([np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(0, len(a) - h, h)])
    thr = max(1e-4, env.max() * 10 ** (-32 / 20))
    for x in kw:
        i0, i1 = int(x['t0'] / 0.01), max(int(x['t0'] / 0.01) + 1, int((x['t1'] - 0.04) / 0.01))
        on = next((i for i in range(i0, min(i1, len(env))) if env[i] > thr), None)
        if on is not None: x['t0'] = round(on * 0.01, 3)
    assert not kw or kw[-1]['t1'] <= len(a) / sr + 0.1, f"{l['id']}: word times run past the clip"
    man[l['id']] = {'dur': round(len(a) / sr, 3), 'kw': kw, 'heard': ' '.join(x['w'] for x in kw)}
    print(l['id'], round(len(a) / sr, 2), '|', man[l['id']]['heard'], flush=True)
json.dump(man, open(f'{R}/build/voice/manifest.json', 'w'), indent=1)
'''
    lines = [{'id': l['id'], 'text': plain(l['text']), 'pre': float(l.get('pre', 0.05))} for l in E['lines']]
    sys.exit(subprocess.call(['uv', 'run', '-q', '--offline', '--python', '3.12', '--with', 'faster-whisper', '--with', 'soundfile',
                              'python', '-c', code, R, PICK, json.dumps(lines)]))
sys.exit(f'unknown stage {ST}')
