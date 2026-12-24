#!/usr/bin/env python3
"""lint.py: the pre-QA lint (PIPELINE-AUDIT C2). Runs on the 540p draft, BEFORE the final render, and blocks it.

    python3 tools/preflight/lint.py <reel-dir>            # lint the draft -> out/LINT.md + out/lint.json; exit 1 on an error
    python3 tools/preflight/lint.py <reel-dir> --gate     # exit 0 only if out/lint.json PASSED on the current inputs (exit 4 otherwise)
    python3 tools/preflight/lint.py <reel-dir> --no-preflight   # skip the preflight --draft pass (layout/timing checks only)

Every threshold comes from series/ig-studio/rules.json (tools/preflight/rules.py); a reel waives a check, with a reason,
in <reel>/rules.local.json "waive" or script.json "waive" ({check id or id:item: reason}).

What it checks (each one was a QC finding at least twice, r19-r28):
  reelkit reels (build/boxes.json at 8 Hz + build/resolved.json):
    L-bottom / L-rail / L-top / L-edge   text boxes outside the safe zones (rules.safe)
    L-px-any / L-px-caption              rendered text px below the floors (rules.text_px)
    L-overlap                            text over text
    L-caption-dup                        the caption shows the same words as on-screen text at the same time (hide it)
    L-read                               must-read text on screen shorter than words x 0.3 s + 0.5 s and not spoken
  every reel (resolved.json cues, or tier-board build/sfx_cues.json + build/words.json):
    L-sfx-onset                          an SFX still sounding within 0.15 s of a line's first word, or starting inside it
    L-soft-start                         a line starting on a soft word (Then/And/The/...) (WARN: give it >= 0.18 s pre-roll)
    L-caption-px                         tier-board caption size below 54 px (script.json captions.size)
  P-*                                    every FAIL of `preflight.py --draft` on out/draft.mp4 (bed, cover, black, holds, ...)

The gate (--gate) is called by reelkit build (non-draft) and by the tier-board --full path. It refuses when lint.json is
missing, failed, or was made from other inputs (timeline/lines/script/words/rules changed since): re-run the draft + lint.
"""
import argparse, collections, hashlib, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
import rules as RULES

AI = os.path.dirname(os.path.dirname(HERE))
EPI = os.path.join(AI, 'assets', 'epidemic', 'library')
SFX_CACHE = os.path.expanduser('~/.cache/reel-lint-sfx.json')


def J(p):
    return json.load(open(p))


def norm(w):
    return re.sub(r"[^a-z0-9$%]", '', w.lower())


def words_of(s):
    return [x for x in (norm(w) for w in re.split(r"[\s/·|]+", s or '')) if x]


# ------------------------------------------------------------------ inputs + hash

HASHED = ['timeline.json', 'lines.json', 'script.json', 'rules.local.json', 'build/voice/words.json', 'build/words.json',
          'build/captions.json', 'build/sfx_cues.json']


def inputs_hash(R):
    h = hashlib.sha1()
    for f in HASHED + [RULES.RULES]:
        p = f if os.path.isabs(f) else os.path.join(R, f)
        if os.path.exists(p):
            h.update(f.encode()); h.update(_canon(p))
    return h.hexdigest()[:16]


VOLATILE = {'acc', 'align_acc', 'heard'}   # written back into words.json by the full build's whisper check, not inputs


def _canon(p):
    """file bytes for the inputs hash; JSON is re-dumped without the keys a full build writes back (whisper acc/heard), so a
    final does not make its own lint stale"""
    b = open(p, 'rb').read()
    if not p.endswith('words.json'):
        return b
    try:
        o = json.loads(b)
    except Exception:
        return b
    def strip(x):
        if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if k not in VOLATILE}
        if isinstance(x, list): return [strip(v) for v in x]
        return x
    return json.dumps(strip(o), sort_keys=True).encode()


class Out:
    def __init__(self, RL):
        self.RL = RL; self.items = []

    def add(self, sev, cid, msg, t0=None, t1=None, item=None):
        key = cid + (f':{item}' if item else '')
        why = RULES.waived(self.RL, key) if sev == 'error' else None
        if why:
            sev, msg = 'warn', f'WAIVED ({why}): {msg}'
        self.items.append({'sev': sev, 'id': cid, 'item': item, 'msg': msg, 't0': t0, 't1': t1, 'waived': why})


def fmt(t0, t1=None):
    if t0 is None:
        return ''
    return f'{t0:.2f}s' if t1 is None or abs(t1 - t0) < 0.01 else f'{t0:.2f}–{t1:.2f}s'


# ------------------------------------------------------------------ voice words / line onsets

def load_voice(R):
    """[(line id, [(word, t0, t1)])] from reelkit build/resolved.json or tier-board build/words.json."""
    rp = os.path.join(R, 'build', 'resolved.json')
    if os.path.exists(rp):
        RT = J(rp)
        return [(l['id'], [(w['w'], w['t0'], w['t1']) for w in l.get('words', [])]) for l in RT['lines']], RT
    wp = os.path.join(R, 'build', 'words.json')
    if os.path.exists(wp):
        W = J(wp)
        if isinstance(W, dict) and 'lines' in W:
            return [(l['id'], [(w['w'], w['s'], w['e']) for w in l.get('words', [])]) for l in W['lines']], None
    return [], None


# ------------------------------------------------------------------ SFX lengths

def sfx_band(path, cache):
    """Speech-band (300 Hz-4 kHz) level of an SFX file, dBFS per 10 ms for its first 4 s. Cached in ~/.cache."""
    k = 'band:' + path
    if k in cache:
        return cache[k]
    f = path if os.path.isabs(path) else os.path.join(EPI, path)
    env = None
    if os.path.exists(f):
        try:
            import array, math
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-t', '4', '-ac', '1', '-af', 'highpass=f=300,lowpass=f=4000',
                                  '-ar', '8000', '-f', 's16le', '-'], capture_output=True, timeout=30).stdout
            x = array.array('h', raw); n = 80
            env = []
            for i in range(0, len(x) - n + 1, n):
                pw = sum(v_ * v_ for v_ in x[i:i + n]) / n / 32768.0 ** 2
                env.append(round(10 * math.log10(pw), 1) if pw > 1e-12 else -120.0)
        except Exception:
            env = None
    cache[k] = env
    return env


def check_sfx(out, RL, voice, cues):
    """Does an SFX mask a line's first word? cues: [{'t', 'dur', 'file'|'type', 'g', 'id'}].
    For an Epidemic file: its speech-band level (300 Hz-4 kHz) over the first word (onset .. +0.15 s), plus the cue gain,
    against the voice (assembled at -16 LUFS, about -18 dBFS in that band). Calibrated 22 Dec on r24-r37: a boom's low
    tail or a whoosh that has died away does not mask; a whoosh/glitch/static/tick within ~10 dB of the voice on the
    onset does (the r25/r26 QC findings), and a soft first word (Then/And/The...) is masked from ~16 dB under.
    Code-made cues (tier-board) have no file: their nominal length + level are used."""
    S_ = RL['sfx']; clear = S_['clear_before_onset_s']; ddef = S_['default_dur_s']
    vref, m_err, m_soft, m_warn = S_.get('voice_band_dbfs', -18), S_.get('mask_db', -10), S_.get('mask_soft_db', -16), S_.get('mask_warn_db', -20)
    soft = {norm(x) for x in RL['voice']['soft_starts']}
    cache = J(SFX_CACHE) if os.path.exists(SFX_CACHE) else {}
    onsets = [(lid, ws[0][0], ws[0][1], ws[0][2]) for lid, ws in voice if ws]
    for k, c in enumerate(cues):
        t = c['t']; d = c.get('dur') or ddef; g = c.get('g') if c.get('g') is not None else -12
        name = os.path.basename(c.get('file') or c.get('type') or '?').replace('ES_', '').split(' - Epidemic')[0][:40]
        cid = c.get('id') or f'c{k}'
        env = sfx_band(c['file'], cache) if c.get('file') else None
        for lid, w, w0, w1 in onsets:
            if not (w0 - 2.0 < t < max(w1, w0 + 0.15)) or t + d <= w0 - clear:
                continue
            sw = norm(w) in soft
            if env is not None:
                i0, i1 = int(max(0, w0 - t) * 100), int(max(0, max(w1, w0 + 0.15) - t) * 100) + 1
                i1 = min(i1, int(d * 100) + 1, len(env))
                lvl = max(env[i0:i1], default=-120) + g
                m = lvl - vref
                if i0 >= i1 or m <= m_warn:
                    continue
                sev = 'error' if (m > m_err or (sw and m > m_soft)) else 'warn'
                out.add(sev, 'L-sfx-onset', f'SFX "{name}" at {t:.2f} s is {-m:.0f} dB under the voice (speech band) on the first word of '
                        f'{lid} ("{w}" {w0:.2f} s{", a soft start" if sw else ""}): masking risk. End it {clear:g} s before the '
                        f'onset, start it after the word, or lower it', t, t + d, cid)
            else:
                loud = g >= -6
                sev = 'error' if (sw or loud) and t + d > w0 else 'warn'
                out.add(sev, 'L-sfx-onset', f'{name} cue at {t:.2f} s ({d:.2f} s, {g} dB) runs over the first word of {lid} '
                        f'("{w}" {w0:.2f} s{", a soft start" if sw else ""}): end it {clear:g} s before the onset', t, t + d, cid)
            break
    try:
        os.makedirs(os.path.dirname(SFX_CACHE), exist_ok=True); json.dump(cache, open(SFX_CACHE, 'w'))
    except Exception:
        pass


def check_soft_starts(out, RL, R, voice):
    soft = set(RL['voice']['soft_starts'])
    lp = os.path.join(R, 'lines.json')
    L = J(lp) if os.path.exists(lp) else []
    L = L.get('lines', L) if isinstance(L, dict) else L
    first = {}
    for l in L:
        txt = re.sub(r'\[\[[^\]]*\]\]|[*\[\]]', '', l.get('say') or l.get('text') or '').strip()
        if txt:
            first[l.get('id')] = txt.split()[0]
    if not first:
        first = {lid: ws[0][0] for lid, ws in voice if ws}
    for lid, w in first.items():
        if norm(w).replace('$', '') in {norm(x) for x in soft}:
            out.add('warn', 'L-soft-start', f'line {lid} starts on "{w}": Kokoro softens/clips it. Reword, or give it '
                    f'>= {RL["voice"]["soft_start_preroll_s"]:g} s pre-roll and check the take alone with large-v3', item=lid)


# ------------------------------------------------------------------ boxes (reelkit)

def runs_of(samples, step):
    """samples: sorted [(t, payload)] -> [[t0, t1, n, payload0]] contiguous runs."""
    rr = []
    for t, p in samples:
        if rr and t - rr[-1][1] <= step * 1.5:
            rr[-1][1] = t; rr[-1][2] += 1
        else:
            rr.append([t, t, 1, p])
    return rr


def check_boxes(out, RL, R, voice):
    bp = os.path.join(R, 'build', 'boxes.json')
    if not os.path.exists(bp):
        return False
    B = J(bp); hz = B.get('hz', 8); step = 1.0 / hz
    trans = max(1, int(round(0.25 * hz)))
    S, TP = RL['safe'], RL['text_px']
    minA = (B.get('safe') or {}).get('minAlpha', 0.35)
    pad = 24   # a text line box includes leading below the glyphs
    hits = collections.defaultdict(list)
    seen = collections.defaultdict(list)       # comp -> [(t, label, box)]
    vw = [(norm(w), a, b) for _, ws in voice for w, a, b in ws]
    for smp in B['samples']:
        t = smp['t']
        bx = [b for b in smp['boxes'] if b.get('px') and b.get('a', 1) >= minA]
        for b in bx:
            who = f"{b['scene']}/{b['type']} \"{(b.get('label') or '')[:40]}\""
            cap = b['type'] == 'captions'
            if b['y1'] > S['bottom_y'] + pad:
                hits[('L-bottom', who, b['comp'])].append((t, f"y1 {b['y1']:.0f} > {S['bottom_y']}"))
            if b['x1'] > S['rail_x'] and b['y1'] > S['rail_y']:
                hits[('L-rail', who, b['comp'])].append((t, f"x1 {b['x1']:.0f} > {S['rail_x']} below y {S['rail_y']}"))
            if b['y0'] < S['top_y'] - 4:
                hits[('L-top', who, b['comp'])].append((t, f"y0 {b['y0']:.0f} < {S['top_y']}"))
            if b['x0'] < S['edge_x'][0] - 24 or b['x1'] > S['edge_x'][1] + 24:
                hits[('L-edge', who, b['comp'])].append((t, f"x {b['x0']:.0f}–{b['x1']:.0f} past the {S['edge_x']} edges"))
            floor = TP['caption'] if cap else TP['any']
            if b['px'] < floor - 0.05:
                hits[('L-px-caption' if cap else 'L-px-any', who, b['comp'])].append((t, f"{b['px']} px < {floor}"))
            if not cap:
                seen[b['comp']].append((t, b.get('label') or '', b['type'], b['scene']))
        # text over text, caption = on-screen text
        caps = [b for b in bx if b['type'] == 'captions']
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                a, c = bx[i], bx[j]
                if a['comp'] == c['comp'] or a.get('overlap') or c.get('overlap'):
                    continue
                ix = max(0, min(a['x1'], c['x1']) - max(a['x0'], c['x0'])); iy = max(0, min(a['y1'], c['y1']) - max(a['y0'], c['y0']))
                if ix * iy <= 0:
                    continue
                small = min((a['x1'] - a['x0']) * (a['y1'] - a['y0']), (c['x1'] - c['x0']) * (c['y1'] - c['y0'])) or 1
                if ix * iy / small >= 0.2:
                    who = f"{a['scene']}/{a['type']} \"{(a.get('label') or '')[:24]}\" × {c['scene']}/{c['type']} \"{(c.get('label') or '')[:24]}\""
                    hits[('L-overlap', who, a['comp'] + '|' + c['comp'])].append((t, 'text over text'))
        for cb in caps:
            cw = words_of(re.sub(r'^caption:\s*', '', cb.get('label') or ''))
            if len(cw) < 2:
                continue
            for b in bx:
                if b is cb or b['type'] == 'captions':
                    continue
                ow = set(words_of(b.get('label') or ''))
                if ow and sum(1 for w in cw if w in ow) >= max(2, int(0.8 * len(cw))):
                    hits[('L-caption-dup', f"caption \"{' '.join(cw)}\" = {b['scene']}/{b['type']} \"{(b.get('label') or '')[:30]}\"",
                          cb['comp'] + '|' + b['comp'])].append((t, 'same words'))
    for (cid, who, comp), lst in hits.items():
        for t0, t1, n, why in runs_of(lst, step):
            sev = 'error' if n > trans else 'warn'
            out.add(sev, cid, f"{who}: {why}" + ('' if sev == 'error' else f' ({n} sample, a transition)'), t0, t1 + step,
                    comp.split('|')[0].split('#')[0])
    # read time: must-read on-screen text shorter than words x per_word + base, unless the voice says it
    RT_ = RL['read_time']
    for comp, lst in seen.items():
        for t0, t1, n, (label, typ, scene) in runs_of([(s_[0], (s_[1], s_[2], s_[3])) for s_ in lst], step):
            ws = words_of(label)
            # must-read = a phrase (>= min_words). Counter ticks ($0.5M -> $0.8M), source chips ("S&P GLOBAL · 18 DEC")
            # and placeholders are not read; QC never asked for them to be (r24-r36 calibration, 22 Dec).
            if (len(ws) < RT_.get('min_words', 3) or '·' in label or label.lower() in ('sentence', 'word', 'text')
                    or typ.startswith('kin.') or re.match(r'^(chip|src|source|tag)', comp)):
                continue
            dur = t1 - t0 + step
            need = max(RT_['min_s'], len(ws) * RT_['per_word_s'] + RT_['base_s'])
            if dur + 1e-6 >= need or n <= trans:
                continue
            if RT_.get('skip_if_spoken'):
                near = {w for w, a, b in vw if a >= t0 - 1.0 and b <= t1 + 1.0}
                if sum(1 for w in ws if w in near) >= max(1, int(0.6 * len(ws))):
                    continue
            out.add('error' if dur < 0.7 * need else 'warn', 'L-read', f'{scene}/{typ} "{label[:40]}" ({len(ws)} words) is on screen {dur:.2f} s, '
                    f'needs {need:.2f} s to read (rules.read_time) and the voice does not say it', t0, t1 + step, comp.split('#')[0])
    return True


# ------------------------------------------------------------------ tier-board extras

def check_tier_board(out, RL, R):
    sp = os.path.join(R, 'script.json')
    if not os.path.exists(sp):
        return
    S = J(sp); C = S.get('captions') or {}
    size = C.get('size') or C.get('px')
    if size and size < RL['text_px']['caption']:
        out.add('error', 'L-caption-px', f'captions.size {size} px < {RL["text_px"]["caption"]} (rules.text_px.caption)')
    y = C.get('y') or C.get('baseline')
    lo, hi = RL['safe']['caption_baseline_y']
    if y and not (lo - 60 <= y <= hi + 40):
        out.add('warn', 'L-caption-y', f'captions.y {y} is off the {lo}–{hi} baseline')


# ------------------------------------------------------------------ preflight --draft

def run_preflight(out, R, draft, od):
    if not draft:
        out.add('error', 'P-draft', 'no out/draft.mp4: render the 540p draft first')
        return None
    p = subprocess.run([sys.executable, os.path.join(HERE, 'preflight.py'), draft, '--draft', '--max-dur', '180', '--outdir', od],
                       capture_output=True, text=True)
    pj = os.path.join(od, 'preflight.json')
    if not os.path.exists(pj) or os.path.getmtime(pj) < time.time() - 600:
        out.add('error', 'P-run', 'preflight --draft did not write preflight.json: ' + (p.stderr or p.stdout)[-300:])
        return None
    P = J(pj)
    for it in P['items']:
        if it['status'] == 'FAIL':
            out.add('error', 'P-' + it['id'], f"preflight {it['id']}: {it['summary']}" +
                    (' · ' + ' · '.join(it['evidence'][:3]) if it['evidence'] else ''))
        elif it['status'] == 'WARN' and it['id'] in ('K9-bed', 'K3-captions', 'K5-holds', 'K4-blank'):
            out.add('warn', 'P-' + it['id'], f"preflight {it['id']}: {it['summary']}")
    return P['verdict']


# ------------------------------------------------------------------ main

def find_draft(R):
    for c in ('out/draft.mp4', 'out/draft-540p.mp4'):
        if os.path.exists(os.path.join(R, c)):
            return os.path.join(R, c)
    return None


def gate(R, quiet=False):
    """0 = the final may render; 4 = refused (message on stderr)."""
    RL = RULES.load(R)
    if not RULES.get(RL, 'gate.lint_blocks_final', True):
        return 0
    lp = os.path.join(R, RL['gate']['lint_file'])
    msg = None
    if not os.path.exists(lp):
        msg = 'no out/lint.json: run the 540p draft, then `python3 tools/preflight/lint.py <reel>`'
    else:
        Lj = J(lp)
        if Lj.get('errors'):
            msg = f"the pre-QA lint has {Lj['errors']} error(s) (out/LINT.md): fix them, or waive with a reason in rules.local.json"
        elif Lj.get('inputs') != inputs_hash(R):
            msg = 'the inputs changed since the lint ran (timeline/lines/script/words/rules): re-run the draft + lint'
    if msg:
        if not quiet:
            print(f'[lint-gate] final render REFUSED: {msg}', file=sys.stderr)
        return 4
    if not quiet:
        print(f'[lint-gate] OK: lint passed on these inputs ({J(lp).get("at")})', file=sys.stderr)
    return 0


def main():
    ap = argparse.ArgumentParser(description='pre-QA lint (see the module doc)')
    ap.add_argument('reel')
    ap.add_argument('--gate', action='store_true')
    ap.add_argument('--no-preflight', action='store_true')
    ap.add_argument('--outdir', help='write LINT.md/lint.json here (a reel someone else is building)')
    a = ap.parse_args()
    R = os.path.abspath(a.reel)
    if a.gate:
        sys.exit(gate(R))
    t_start = time.time()
    RL = RULES.load(R)
    out = Out(RL)
    voice, RT = load_voice(R)
    if not voice:
        out.add('warn', 'L-voice', 'no word times (build/resolved.json or build/words.json): SFX/read-time checks skipped')
    cues = []
    if RT:
        cues = [{'t': c.get('t', c.get('at')), 'dur': c.get('dur'), 'file': c.get('file'), 'type': c.get('type'), 'id': c.get('id'),
                 'g': c.get('g')}
                for c in RT.get('cues', []) if isinstance(c.get('t', c.get('at')), (int, float))]
    elif os.path.exists(os.path.join(R, 'build', 'sfx_cues.json')):
        cues = [{'t': c['t'], 'dur': c.get('dur', 0.35), 'type': c.get('type'), 'id': c.get('why'), 'g': c.get('db')}
                for c in J(os.path.join(R, 'build', 'sfx_cues.json'))]
    if voice:
        check_sfx(out, RL, voice, cues)
        check_soft_starts(out, RL, R, voice)
    had_boxes = check_boxes(out, RL, R, voice)
    if not had_boxes:
        check_tier_board(out, RL, R)
        out.add('warn', 'L-boxes', 'no build/boxes.json (not a reelkit reel): zones/text size/overlap only by preflight pixels + QC')
    od = os.path.abspath(a.outdir) if a.outdir else os.path.join(R, 'out')
    os.makedirs(od, exist_ok=True)
    pf = None
    if not a.no_preflight:
        pf = run_preflight(out, R, find_draft(R), od)
    E = [i for i in out.items if i['sev'] == 'error']; Wn = [i for i in out.items if i['sev'] == 'warn']
    verdict = 'FAIL' if E else 'PASS'
    res = {'reel': R, 'verdict': verdict, 'errors': len(E), 'warns': len(Wn), 'inputs': inputs_hash(R),
           'preflight_draft': pf, 'at': time.strftime('%Y-%m-%dT%H:%M:%S'), 'seconds': round(time.time() - t_start, 1),
           'rules_local': RL.get('_local'), 'items': out.items}
    json.dump(res, open(os.path.join(od, 'lint.json'), 'w'), indent=1)
    by = collections.Counter(i['id'] for i in E)
    L = [f'# LINT · {os.path.basename(R)}', '',
         f'**{verdict}** · {len(E)} error(s) · {len(Wn)} warning(s) · {time.strftime("%d %b %Y %H:%M")} · {res["seconds"]} s · '
         f'preflight --draft: {pf or "not run"}', '',
         'Rules: `series/ig-studio/rules.json`' + (f' + `{os.path.relpath(RL["_local"], R)}`' if RL.get('_local') else '') +
         '. The final render is refused until this PASSES on the current inputs (`lint.py --gate`).', '']
    if by:
        L += ['| Check | Errors |', '|---|---|'] + [f'| {k} | {v} |' for k, v in by.most_common()] + ['']
    for sev, lst in (('ERROR', E), ('WARN', Wn)):
        if lst:
            L += [f'## {sev}', '']
            for i in sorted(lst, key=lambda i: (i['id'], i['t0'] or 0)):
                L.append(f"- `{i['id']}` {fmt(i['t0'], i['t1'])} {i['msg']}")
            L.append('')
    open(os.path.join(od, 'LINT.md'), 'w').write('\n'.join(L))
    print(f'lint {verdict}: {len(E)} error(s), {len(Wn)} warning(s) · {res["seconds"]} s')
    for k, v in by.most_common():
        print(f'  {v:3d} × {k}')
    print('→ ' + os.path.join(od, 'LINT.md'))
    sys.exit(1 if E else 0)


if __name__ == '__main__':
    main()
