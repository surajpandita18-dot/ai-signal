"""rules.py: load series/ig-studio/rules.json (the ONE rules file) plus a reel's rules.local.json.

    import rules; R = rules.load(reel_dir)          # merged dict; R['_waive'] = {check id: reason}
    rules.get(R, 'bed.under_db')                     # dotted lookup
    rules.waived(R, 'K9-bed')                        # reason or None

Stdlib only, so preflight.py, lint.py, reelkit (lemo venv), the template builders and tier-board can all import it:
    sys.path.insert(0, '<ai-signal>/tools/preflight'); import rules
"""
import copy, json, os

HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RULES = os.environ.get('REEL_RULES') or os.path.join(ROOT, 'series', 'ig-studio', 'rules.json')


def _merge(a, b):
    for k, v in (b or {}).items():
        if isinstance(v, dict) and isinstance(a.get(k), dict):
            _merge(a[k], v)
        else:
            a[k] = copy.deepcopy(v)
    return a


_base = None


def base():
    global _base
    if _base is None:
        _base = json.load(open(RULES))
    return copy.deepcopy(_base)


def local_path(reel_dir):
    return os.path.join(reel_dir, 'rules.local.json') if reel_dir else None


def load(reel_dir=None):
    R = base()
    R['_waive'] = {}
    R['_local'] = None
    lp = local_path(reel_dir)
    if lp and os.path.exists(lp):
        L = json.load(open(lp))
        _merge(R, L.get('override') or {})
        R['_waive'] = dict(L.get('waive') or {})
        R['_local'] = lp
    # script.json may carry waivers too ("waive": {id: reason}), so a template reel needs no extra file
    sp = os.path.join(reel_dir, 'script.json') if reel_dir else None
    if sp and os.path.exists(sp):
        try:
            W = (json.load(open(sp)).get('waive') or {})
            for k, v in W.items():
                R['_waive'].setdefault(k, v)
        except Exception:
            pass
    return R


def get(R, dotted, default=None):
    o = R
    for k in dotted.split('.'):
        if not isinstance(o, dict) or k not in o:
            return default
        o = o[k]
    return o


def waived(R, cid):
    """A waiver key matches the check id exactly, or its prefix before ':' (e.g. 'L-sfx-onset' waives every cue)."""
    W = R.get('_waive') or {}
    if cid in W:
        return W[cid]
    if ':' in cid and cid.split(':', 1)[0] in W:
        return W[cid.split(':', 1)[0]]
    return None


def find_reel_root(path):
    """True if path sits under a folder tree that has series/ig-studio/rules.json (i.e. the gate applies)."""
    p = os.path.abspath(path)
    return p.startswith(os.path.join(ROOT, 'series', 'ig-studio') + os.sep)
