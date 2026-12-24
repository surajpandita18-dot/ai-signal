# Make a Chatterbox job from a reel's directed script (SCRIPT-*.json: lines with id, text/say, ex, cfg).
# Voice = "Voice 3" (Suraj's pick, 19 Dec 2026): original Chatterbox + Kokoro am_michael reference, per-line emotion.
# usage: python3 script_job.py <SCRIPT.json> <job-name> [takes=3]  -> jobs/<job-name>.json ; then clone.py + pick
import sys, json, re
S, name = sys.argv[1], sys.argv[2]; takes = int(sys.argv[3]) if len(sys.argv) > 3 else 3
L = json.load(open(S))['lines']
plain = lambda s: re.sub(r'[*]', '', s)
items = [{"id": l['id'], "text": plain(l.get('say') or l['text']), "takes": takes,
          "params": {"exaggeration": l.get('ex', 0.6), "cfg_weight": l.get('cfg', 0.35 if l.get('ex', 0.6) >= 0.7 else 0.42)}} for l in L]
J = {"engine": "cb", "ref": "refs/kokoro_michael_ref.wav", "speaker_avg": False, "out": f"out/{name}",
     "params": {"exaggeration": 0.6, "cfg_weight": 0.42, "temperature": 0.8}, "items": items}
json.dump(J, open(f"jobs/{name}.json", "w"), indent=1); print(f"jobs/{name}.json", len(items), "lines x", takes)
