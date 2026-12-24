# Score cloned takes: how much they sound like Suraj (speaker similarity to his real recordings),
# whether the words come out right (whisper), and how expressive they are (pitch range).
# usage: uv run --python 3.12 --with resemblyzer --with webrtcvad-wheels --with 'setuptools<81' --with faster-whisper
#            --with praat-parselmouth --with soundfile python score.py "out/sweep/*/*.wav" [--texts texts.json] [--calib]
import sys, glob, json, os, re, difflib, subprocess, numpy as np, soundfile as sf, parselmouth
from resemblyzer import VoiceEncoder, preprocess_wav
HERE = os.path.dirname(os.path.abspath(__file__))
REAL = [os.path.expanduser(p) for p in [
    '~/Projects/ai-signal/scripts/ai-data-heist/audio/voice-clean.wav',
    '~/Documents/projects/ai_signal-blueprint/reels/reward-hacking/data/voice-clean.wav',
    '~/Documents/projects/ai_signal-blueprint/reels/tales-of-kashmir/data/voice-clean.wav',
    '~/Documents/projects/ai_signal-blueprint/reels/blueprint/data/voice-clean.m4a']]
enc = VoiceEncoder('cpu')

def load16(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def target():
    cache = f'{HERE}/target_embed.npy'
    if os.path.exists(cache): return np.load(cache)
    embs = []
    for f in REAL:
        a = load16(f)
        # chunks of 6 s every 20 s, skipping the first 0-10 s (often reused as refs)
        for s in range(20, int(len(a) / 16000) - 6, 20):
            w = preprocess_wav(a[s * 16000:(s + 6) * 16000], source_sr=16000)
            if len(w) > 16000 * 3: embs.append(enc.embed_utterance(w))
    e = np.mean(embs, 0); e /= np.linalg.norm(e); np.save(cache, e)
    print(f'target from {len(embs)} chunks of real voice')
    return e

T = target()
def sim(path):
    w = preprocess_wav(load16(path), source_sr=16000)
    return float(np.dot(enc.embed_utterance(w), T))

def pitch_range(path):
    a, sr = sf.read(path, dtype='float32')
    if a.ndim > 1: a = a.mean(1)
    f0 = parselmouth.Sound(a.astype(np.float64), sr).to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=300).selected_array['frequency']
    f0 = f0[f0 > 0]
    if len(f0) < 20: return 0.0
    st = 12 * np.log2(f0 / np.median(f0)); return float(np.percentile(st, 95) - np.percentile(st, 5))

if '--calib' in sys.argv:
    # held-out real chunks (first 10 s of each file, not used in the target) and a few other voices
    print('calibration: real Suraj chunks vs target')
    for f in REAL:
        a = load16(f)[:10 * 16000]; tmp = '/private/tmp/claude-501/calib.wav'; sf.write(tmp, a, 16000)
        print(f'  {sim(tmp):.3f}  real: {os.path.basename(os.path.dirname(os.path.dirname(f)))}/{os.path.basename(f)}')
    for f in sorted(glob.glob(os.path.expanduser('~/Projects/ai-signal/series/ai-eng-handbook/ep01-what-an-ai-engineer-is/voice/cast/*_hook.wav'))):
        print(f'  {sim(f):.3f}  other voice: {os.path.basename(f)}')
    sys.exit()

texts = json.load(open(sys.argv[sys.argv.index('--texts') + 1])) if '--texts' in sys.argv else {}
from faster_whisper import WhisperModel
wm = WhisperModel('small', device='cpu', compute_type='int8')
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def words(n):
    # whisper writes "86" or "5,000" where the script says "eighty-six" / "five thousand"; compare as words
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    for div, name in ((10**6, 'million'), (1000, 'thousand'), (100, 'hundred')):
        if n >= div: return words(n // div) + ' ' + name + ('' if n % div == 0 else ' ' + words(n % div))
def year(m):
    n = int(m.group()); return words(n // 100) + ' ' + words(n % 100) if 1900 < n < 2100 and n % 100 else words(n)
def norm(x):
    x = re.sub(r'(?<=\d),(?=\d{3})', '', x.lower())
    x = re.sub(r'\d+', year, x)
    return re.sub(r'[^a-z0-9 ]', '', x.replace('-', ' ').replace('.', '')).split()
rows = []
for f in sorted(glob.glob(sys.argv[1])):
    key = os.path.basename(f).rsplit('_t', 1)[0]
    seg, _ = wm.transcribe(load16(f), language='en'); heard = ' '.join(s.text for s in seg).strip()
    acc = difflib.SequenceMatcher(None, norm(texts.get(key, heard)), norm(heard)).ratio() if key in texts else None
    d = sf.info(f).duration
    rows.append({'file': os.path.relpath(f, HERE), 'sim': round(sim(f), 3), 'acc': None if acc is None else round(acc, 2),
                 'pitch_st': round(pitch_range(f), 1), 'dur': round(d, 2), 'heard': heard})
json.dump(rows, open(f'{HERE}/out/last-score.json', 'w'), indent=1)
for r in sorted(rows, key=lambda r: r['file']):
    print(f"{r['sim']:.3f}  acc {r['acc']}  pitch {r['pitch_st']:4.1f}st  {r['dur']:4.1f}s  {r['file']}  | {r['heard'][:70]}")
