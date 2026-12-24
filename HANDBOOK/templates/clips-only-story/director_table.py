#!/usr/bin/env python3
"""Write <reel>/DIRECTOR-TABLE.md from timeline.json + build/resolved_items.json + build/words.json (after a stitch run).
One row per item: reel time | who says what (verbatim) | our on-screen text (beats/cards, with the anchor word and time) |
the cut | SFX. Usage: python3 director_table.py <reel-dir>"""
import json, sys
from pathlib import Path

R = Path(sys.argv[1]).resolve()
tl = json.loads((R / "timeline.json").read_text())
res = {i["id"]: i for i in json.loads((R / "build/resolved_items.json").read_text())["items"]}
words = {l["id"]: l["words"] for l in json.loads((R / "build/words.json").read_text())["lines"]}


def at(it, a):
    import re
    r = res[it["id"]]
    if isinstance(a, (int, float)):
        return r["t0"] + a
    m = re.fullmatch(r"(end|w:[^+\-#]+(?:#\d+)?|[\d.]+)([+-][\d.]+)?", str(a).strip())
    base, off = m[1], float(m[2] or 0)
    if base == "end":
        return r["t1"] + off
    if base.startswith("w:"):
        w, _, n = base[2:].partition("#")
        key = re.sub(r"[^a-z0-9']", "", w.lower())
        hits = [x for x in words.get(it["id"], []) if re.sub(r"[^a-z0-9']", "", x["w"].lower()) == key]
        return (hits[int(n or 1) - 1]["s"] if len(hits) >= int(n or 1) else r["t0"]) + off
    return r["t0"] + float(base) + off


rows = ["# DIRECTOR-TABLE · " + R.name, "",
        "Generated from timeline.json + the stitch run (reel clock, seconds). Sync rule (LEARNINGS §14): each beat lands on its "
        "anchor word within ±0.1 s because it is placed BY that word's time.", "",
        "| # | time | type | who / the line (verbatim) | on-screen text (anchor @ time) | cut | SFX |", "|---|---|---|---|---|---|---|"]
prev = None
for k, it in enumerate(tl["items"], 1):
    r = res[it["id"]]
    who = " → ".join(s["name"] for s in it.get("speakers", [])) or ""
    line = (it.get("text") or it.get("title") or " / ".join(x[0] for x in it.get("lines", []))).replace("|", "/")
    beats = "; ".join(f"\"{b['text'].replace(chr(10), ' ')}\" @ {b['at']} = {at(it, b['at']):.2f}s" for b in it.get("beats", []))
    cut = "cover dissolve" if k == 1 else ("room-tone gap %.2fs" % it.get("gap", 0) if it.get("gap") else "hard cut")
    if it["type"] == "hold":
        cut = "freeze + room tone"
    sfx = "; ".join(f"{c['name']} @ {at(it, c['at']):.2f}s" for c in it.get("sfx", []))
    rows.append(f"| {k} | {r['t0']:.2f}–{r['t1']:.2f} | {it['type']} | {('**' + who + '**: ') if who else ''}{line} | {beats} | {cut} | {sfx} |")
(R / "DIRECTOR-TABLE.md").write_text("\n".join(rows) + "\n")
print(f"wrote {R / 'DIRECTOR-TABLE.md'}")
