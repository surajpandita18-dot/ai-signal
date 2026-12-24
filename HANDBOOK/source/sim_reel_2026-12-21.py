#!/usr/bin/env python3
"""SIM-1000 adapted to FINISHED reels (pre-preview gate, 21 Dec 2026).

THIS IS A MODEL, NOT REAL USERS. Same 20 archetypes, weights, stop formula,
action formulas, noise and score weights as sim1000.py. What changes for a
finished reel:
  * length-aware finish: sim1000's P(finish 160 s | stop) becomes the anchor of a
    Weibull survival curve (shape K=0.6, falling hazard), so
    S(t) = p160 ** (((t-3)/157) ** K)   (t = seconds into the reel, after the 3 s stop)
  * the hazard is split over the reel's real segments by the curve's own shape,
    then each segment is scaled by a judged multiplier (drop points seen on the
    contact sheet / lines; >1 = weak beat, <1 = strong beat); story pull d moves p160 as before
  * actions scale with length, A(L) = sqrt(L / 160), because sim1000's per-finisher
    rates were tuned on 160 s reels (a 13 s montage gives less to save than 3 min)
  * mid-leaver = left after 50% of the reel; early = stopped but left before 50%
Run: python3 sim_reel_2026-12-21.py   (stdlib only; prints the tables used in each reel's SIM.md)
"""
import math
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sim1000 import ARCH, W_SCORE, LEN_PENALTY, clip, binom, dirichlet, multinomial  # noqa: E402

K = 0.6
IDS = [a[0] for a in ARCH]


def I(**kw):
    """interest dict; unspecified archetypes get the default `_`."""
    d = kw.pop("_")
    return {a: kw.get(a.replace("-", "_"), d) for a in IDS}


REELS = {
    "r33": dict(
        name="r33 CONTACT (13.5 s montage)", L=13.53,
        h=0.97, d=1.10, sv=0.60, se=1.05, fv=0.85,
        interest=I(_=0.45, IN_EngStu=.55, IN_MLlearn=.50, IN_SWE=.50, IN_PM=.45, IN_Film=.75,
                   IN_Binge=.50, IN_Biz=.30, IN_Casual=.40, IN_Parent=.35, IN_AIcurious=.50,
                   IN_School=.55, GL_Tech=.55, GL_Film=.75, GL_Binge=.45, GL_Fin=.25,
                   GL_Casual=.40, GL_STEM=.60, Diaspora=.30, MCU=.35, ITops=.45),
        segs=[(3, 6.0, 0.9, "archive headsets, 'Wow!' printout, Golden Record: new picture every 0.5 s"),
              (6.0, 8.8, 1.5, "'Nobody answered.' 1 s breath shots, then a 1 s hush (-32 dB) and a white negative map flash: the reel goes quiet and looks like it ended"),
              (8.8, 10.0, 0.6, "the drop on 'So we built one.' (payoff, sub boom)"),
              (10.0, 12.5, 1.3, "post-payoff montage: phones, city, cables; the point is already made and nothing shows an AI 'answering'"),
              (12.5, 13.53, 1.0, "loop back to the CONTACT title")],
        tweaks={
            "T1 cover gap line": dict(text="Frame 0: add one serif line under CONTACT: 'We called the stars for 60 years. Someone finally answered.'",
                                      dh=1.10, di=(["IN-Casual", "IN-Parent", "GL-Casual", "Diaspora", "IN-AIcurious", "IN-Biz", "GL-Fin"], .06)),
            "T2 chat 'hello' shot": dict(text="10.01-10.54 s: swap server LEDs + cables for one phone chat screen: 'hello?' typed, reply 'Hello. I'm here.' appears",
                                         dd=1.06, dse=1.18, dsv=1.10, seg=(10.0, 12.5, 0.85),
                                         di=(["IN-EngStu", "IN-MLlearn", "IN-SWE", "IN-PM", "IN-AIcurious", "GL-Tech", "IN-Parent", "IN-Casual"], .05)),
            "T3 hush keeps moving": dict(text="7.5-8.8 s: keep the hush but run a rising static/riser under it and swap the white map negative (8.50-8.76) for a negative of the dish, so it reads as 'something is coming', not 'it ended'",
                                         seg=(6.0, 8.8, 1.1)),
        }),
    "r29": dict(
        name="r29 DUNE EXPLAINED 01 (172.9 s recap)", L=172.87,
        h=1.00, d=1.05, sv=1.10, se=1.15, fv=1.10,
        interest=I(_=0.40, IN_EngStu=.50, IN_MLlearn=.40, IN_SWE=.45, IN_PM=.40, IN_Film=.85,
                   IN_Binge=.70, IN_Biz=.25, IN_Casual=.40, IN_Parent=.20, IN_AIcurious=.35,
                   IN_School=.55, GL_Tech=.45, GL_Film=.85, GL_Binge=.70, GL_Fin=.20,
                   GL_Casual=.40, GL_STEM=.50, Diaspora=.30, MCU=.50, ITops=.35),
        segs=[(3, 20, 1.4, "exposition: Arrakis, spice, the Emperor, Duke Leto Atreides; lore names before any stakes"),
              (20, 45, 0.9, "Paul's dreams, the box test, 'He doesn't.' at 43.5 s (re-hook)"),
              (45, 73, 1.2, "the move to Arrakis: Gurney, Duncan, Harkonnens, the Baron, sandworms, the Fremen: name pile-up"),
              (73, 114, 0.7, "'But it's a trap.' 73 s, betrayal, Leto's poison tooth: the story peak"),
              (114, 131, 1.0, "darkest run: Duncan dies, Kynes"),
              (131, 160, 0.9, "Fremen, Chani, Jamis duel, Paul's first kill"),
              (160, 172.87, 0.8, "verdict + 'Part Two is next' card")],
        tweaks={
            "T1 trap inside 3 s": dict(text="Re-voice l01 only: 'The Emperor gave this family the richest planet in the universe. It was a trap.' ('trap' lands by ~3 s)",
                                       dh=1.08, seg=(3, 20, 1.2),
                                       di=(["IN-Casual", "IN-Parent", "GL-Casual", "Diaspora", "IN-AIcurious", "IN-EngStu", "IN-SWE", "IN-PM", "GL-Tech"], .05)),
            "T2 Part Three peg": dict(text="Frame 0 chip 'BEFORE YOU WATCH PART THREE' + same words in the first caption line",
                                      dh=1.05, dse=1.08, di=(["IN-Film", "GL-Film", "IN-Binge", "GL-Binge", "MCU"], .04)),
        }),
    "r31": dict(
        name="r31 DUNE EXPLAINED 02 (176.7 s recap, post-QA-fix render 22:32)", L=176.67,
        # vs r29: weaker cold hook ('Welcome back... Part Two' = sequel signal, no gap), stronger story
        # (secret at 79 s, messiah, crown over Chani, verdict + music drop), series momentum for follows
        h=0.95, d=1.10, sv=1.10, se=1.15, fv=1.15,
        interest=I(_=0.40, IN_EngStu=.50, IN_MLlearn=.40, IN_SWE=.45, IN_PM=.40, IN_Film=.85,
                   IN_Binge=.72, IN_Biz=.25, IN_Casual=.40, IN_Parent=.20, IN_AIcurious=.35,
                   IN_School=.55, GL_Tech=.45, GL_Film=.85, GL_Binge=.72, GL_Fin=.20,
                   GL_Casual=.40, GL_STEM=.50, Diaspora=.30, MCU=.52, ITops=.35),
        segs=[(3, 20.5, 1.3, "'Last time...' recap + Fremen split, Stilgar, the prophecy: names before a question; 'Chani thinks the prophecy is a lie' at ~19 s is the first gap"),
              (20.5, 42, 1.05, "'And she's right.' re-hook, then Bene Gesserit / Water of Life / Reverend Mother lore"),
              (42, 69, 0.95, "worm ride + love (fixed sync), raids, Feyd, Margot, the sietch destroyed: action but a second name pile"),
              (69, 94, 0.7, "Chani's tears, 'including a secret', 'Paul is part Harkonnen' boom at 79 s, messiah declaration: the peak"),
              (94, 111.5, 0.85, "Chani in horror, the Emperor lands, atomics, worms charge"),
              (111.5, 137, 0.95, "Baron kill, spice threat, duel, kneel, crown over Chani: climax, now brighter + blade/clash/boom SFX, still one red room"),
              (137, 159, 0.8, "holy war begins, Chani leaves, verdict with the music drop"),
              (159, 176.67, 0.9, "'But it's not over' twelve years later + Part Three / Episode Three CTA")],
        tweaks={
            "T1 hook A (prophecy lie)": dict(text="Re-voice l01: 'The prophecy that made him a messiah was a lie. And he used it anyway.' (paradox; paid off at ~19-25 s by l03-l04)",
                                             dh=1.08, seg=(3, 20.5, 1.12),
                                             di=(["IN-Casual", "IN-Parent", "GL-Casual", "Diaspora", "IN-AIcurious", "IN-EngStu", "IN-SWE", "IN-PM", "GL-Tech"], .05)),
            "T2 hook B (won universe, lost her)": dict(text="Re-voice l01: 'He won the whole universe. It cost him the one person who loved him.' (stakes + loss, mirrors l30; gives the ending away)",
                                                       dh=1.07, dd=0.98, dse=1.04, seg=(3, 20.5, 1.2),
                                                       di=(["IN-Casual", "IN-Parent", "GL-Casual", "Diaspora", "IN-EngStu", "IN-PM"], .05)),
        }),
    "r28v5": dict(
        name="r28v5 GUESS THE TIER (45.9 s list)", L=45.93,
        h=1.10, d=1.05, sv=1.20, se=1.20, fv=1.10,
        interest=I(_=0.50, IN_EngStu=.70, IN_MLlearn=.60, IN_SWE=.60, IN_PM=.65, IN_Film=.45,
                   IN_Binge=.55, IN_Biz=.55, IN_Casual=.60, IN_Parent=.50, IN_AIcurious=.65,
                   IN_School=.65, GL_Tech=.45, GL_Film=.35, GL_Binge=.40, GL_Fin=.50,
                   GL_Casual=.45, GL_STEM=.50, Diaspora=.55, MCU=.35, ITops=.45),
        segs=[(3, 12, 1.1, "trap 1 (Rs 400 movie) + first 1.5 s guess pause with no speech at 5.3-6.7 s"),
              (12, 24, 0.9, "sale tag + Ludo 'six is due': the funniest, most local beats"),
              (24, 30.5, 1.0, "ad hominem: 'Says the guy using his ex's Netflix' / 'Everyone saw you lose'"),
              (30.5, 38, 1.3, "lawyer receipt: 7 s of court text to read; the only trap that isn't 'you'; 'A tier' still soft"),
              (38, 43, 0.8, "the twist: 'So what's S tier?' -> 'Not me, though.'"),
              (43, 45.93, 1.0, "'Bias blind spot' + end board")],
        tweaks={
            "T1 shorter receipt": dict(text="30.8-37.7 s: show only the question 'Is Varghese a real case?' + 'Yes,' + one FAKE stamp; cut ~1.5 s; keep 'The judge? Not amused.'",
                                       dd=1.04, seg=(30.5, 38, 1.0)),
            "T2 cover face": dict(text="Cover: swap the generic stock face for the board itself with 4 rows filled and S = '?' as the hero",
                                  dh=1.04),
            "T3 tight first guess": dict(text="5.3-6.7 s: cut the first silent guess pause from 1.5 s to ~0.7 s and put a 3-tick countdown SFX under it",
                                         seg=(3, 12, 0.95)),
        }),
    # r37 PAINTING DECODED 01 (Holbein, The Ambassadors). Final gate 21 Dec 23:50, render 23:39.
    # Hook: famous image + 'There's a SKULL in this painting' + smear on screen (gap, no paradox needed).
    # Story pull: a real on-screen transformation at ~97-102 s, then the 'thought behind it'. Drag: a
    # 20-49 s name/age/noun inventory and a slow Kokoro (0.82-0.88, ~2.0 w/s) over 150 s.
    "r37": dict(
        name="r37 PAINTING DECODED 01 · The Ambassadors (150.1 s decode)", L=150.1,
        h=1.05, d=1.05, sv=1.05, se=1.10, fv=1.10,
        interest=I(_=0.40, IN_EngStu=.40, IN_MLlearn=.30, IN_SWE=.40, IN_PM=.45, IN_Film=.65,
                   IN_Binge=.45, IN_Biz=.25, IN_Casual=.50, IN_Parent=.55, IN_AIcurious=.45,
                   IN_School=.50, GL_Tech=.40, GL_Film=.65, GL_Binge=.40, GL_Fin=.20,
                   GL_Casual=.45, GL_STEM=.45, Diaspora=.40, MCU=.40, ITops=.30),
        segs=[(3, 19.5, 0.95, "two men, treasures, Holbein 1533, 'a portrait about power' -> 'Look again.' on the smear (myth-flip)"),
              (19.5, 36, 1.1, "names + ages: Dinteville, dagger 29, de Selve, 'a bishop', book 25 (small surprises, two French names)"),
              (36, 49, 1.3, "noun list: heavens, star globe, sundials / earth, globe, lute, book of hymns (12 s, no question)"),
              (49, 63.5, 0.95, "Polisy ringed on the globe, 'where this painting would hang', 'Keep that smear in mind' (first re-hook since 19 s)"),
              (63.5, 87, 0.95, "broken lute string, Lutheran hymn book, the Church splitting, crucifix behind the curtain"),
              (87, 103, 0.6, "the smear -> 'walk to the side' -> the painting squeezes and the skull forms on screen: the peak"),
              (103, 119.5, 1.05, "anamorphosis, doorway/staircase over a 3.2 s static hold, 'death looked back at you'"),
              (119.5, 145, 0.95, "'what Holbein actually painted': knew/owned/measured, the hope, 'where you stand', 'your life?'"),
              (145, 150.1, 1.0, "Ep 02 tease on the end card")],
        tweaks={
            "T1 cut the noun list": dict(text="36.4-48.6 s: replace l10+l11 with one line, 'Top shelf, the heavens. Bottom shelf, the earth.' over s16->s20 (~5 s), and move l13b 'Keep that smear in mind' to right after it",
                                         dd=1.03, seg=(36, 49, 1.0)),
            "T2 skull hit": dict(text="~99.8-102.1 s: duck the music bed out as the skull forms, low boom/sub-hit on the frame it resolves, bed back on 'Holbein stretched it' (104.8)",
                                 dse=1.05, dsv=1.03, seg=(87, 103, 0.5)),
            "T3 Polisy + tighter post-payoff": dict(text="re-voice l12 'Polisy' (Poh-lee-ZEE) to clear the preflight FAIL; cut l26 doorway/staircase (108.6-113.6) so 'death looked back' follows anamorphosis",
                                                    seg=(103, 119.5, 0.9)),
        }),
    # r37 with T1+T2+T3 applied and every gap >0.9 s tightened to 0.6 s: ~131 s
    "r37cut": dict(
        name="r37 trimmed cut (~131 s: T1+T2+T3, gaps 0.6 s)", L=131.0,
        h=1.05, d=1.08, sv=1.08, se=1.15, fv=1.10,
        interest=None,  # filled from r37 below
        segs=[(3, 19, 0.95, "same opening"),
              (19, 34, 1.1, "names + ages"),
              (34, 39.5, 1.0, "one-line shelves"),
              (39.5, 53, 0.95, "Polisy + smear re-hook"),
              (53, 75, 0.95, "string, hymn book, Church, crucifix"),
              (75, 90, 0.5, "smear -> squeeze -> skull, with the music drop + hit"),
              (90, 101, 0.9, "anamorphosis -> death looked back"),
              (101, 126, 0.95, "the thought behind it -> your life?"),
              (126, 131, 1.0, "Ep 02 tease")],
        tweaks={}),
}
REELS["r37cut"]["interest"] = REELS["r37"]["interest"]

# r39 PAINTING DECODED 02 (Repin, Ivan the Terrible and His Son Ivan). EARLY sim on script v1 (22 Dec,
# independent checker, nothing rendered). Script = 345 words (~148 s at r37's 2.33 w/s); judged at the
# ~140 s asked for, with the script's own ~times. Hook: cover A + H-a. Stronger human stakes than the
# skull (father kills son, meme-famous face, three escalating reveals: WHY ~49 s, dynasty ~78-107 s,
# afterlife ~111-131 s), but a 15 s object inventory (staff/tip/signature/rug/cushion) with no question
# from 13 s to 46 s, a dates-over-a-dark-wall dynasty run, no on-screen transformation, and ~4 s of
# voice after the payoff word.
R39_INTEREST = I(_=0.40, IN_EngStu=.40, IN_MLlearn=.30, IN_SWE=.40, IN_PM=.45, IN_Film=.65,
                 IN_Binge=.50, IN_Biz=.30, IN_Casual=.50, IN_Parent=.62, IN_AIcurious=.40,
                 IN_School=.55, GL_Tech=.40, GL_Film=.65, GL_Binge=.45, GL_Fin=.22,
                 GL_Casual=.50, GL_STEM=.40, Diaspora=.45, MCU=.45, ITops=.30)
REELS["r39s"] = dict(
    name="r39s PAINTING DECODED 02 · Ivan (script v1, early sim, ~140 s)", L=140.0,
    h=1.10, d=1.06, sv=1.00, se=1.15, fv=1.05,
    interest=R39_INTEREST,
    segs=[(3, 16, 0.95, "l02-l04: Ivan the Terrible, Repin 1885, 'didn't paint the blow. He painted the second after.'"),
          (16, 31, 0.95, "l05-l07: eyes, hand pressed to the wound, lips on his son's hair (emotional, but no new question)"),
          (31, 46, 1.25, "l08-l10: staff, iron tip, signature, twisted rug, cushion: object inventory, no question 13 s -> 46 s"),
          (46, 63, 0.75, "l11-l14: 'what could make a father do this?' -> pregnant wife -> 'And the Tsar swung.' (bed drops)"),
          (63, 78, 0.85, "l15-l17: lost the baby, son dead at 27, son's face 'No anger', hand still on his father"),
          (78, 92, 1.10, "l18-l21: heir, Feodor 'gentle, not fit to rule', 1598 no heir: dates over a dark wall"),
          (92, 111, 1.00, "l22-l25: 700-year dynasty over (drop), famine/fake tsars/invasion, 'Time of Troubles', one swing"),
          (111, 131, 0.80, "l26-l30: the painting banned 1885, slashed 1913, smashed 2018, 'he said it lied': new twist"),
          (131, 140, 0.95, "l31-l33: 'still swinging at it', eyes, 'never be undone', then a 4 s question after the payoff")],
    tweaks={
        "T1 hook says SON by ~2 s": dict(
            text="l01 -> 'He just struck his son. It will kill him. Look at his eyes.' ('son' word 5 ~2.1 s, was word 11 ~4.7 s)",
            dh=1.03, di=(["IN-Casual", "GL-Casual", "IN-Parent", "Diaspora"], .03)),
        "T2 cut the inventory": dict(
            text="l08-l10 -> 'On the floor, the staff he swung. The rug kicked up. It all took one second.' (cut signature + cushion; l11 re-hook moves to ~38 s)",
            dd=1.02, seg=(31, 46, 0.95)),
        "T3 dynasty as a live timeline": dict(
            text="l19-l24: dim the painting, draw a bar 862 -> 1581 (red X) -> 1598 END as the lines land; cut l24 'They call it the Time of Troubles'",
            dsv=1.04, seg=(78, 92, 0.95)),
        "T4 end on the payoff word": dict(
            text="l32 -> 'Not rage. The second you know it can never be undone.' hard cut on the eyes; l33 moves to caption/pinned comment",
            dse=1.03, seg=(131, 140, 0.85)),
    })
# r39 with all must-fixes applied (T1-T4 + l02 myth-flip, l03/l04 merged, l23 compressed): ~125 s, ~290 words
REELS["r39cut"] = dict(
    name="r39 script v2 forecast (~125 s, must-fixes applied)", L=125.0,
    h=1.13, d=1.10, sv=1.04, se=1.18, fv=1.05,
    interest=R39_INTEREST,
    segs=[(3, 14, 0.95, "'the most feared man in Russia. Right now, just a father.' + 'He painted the second after.'"),
          (14, 26, 0.95, "eyes, hand on the wound, lips on his hair"),
          (26, 33, 0.95, "staff, rug kicked up, 'one second' -> 'what could make a father do this?' ~31 s"),
          (33, 50, 0.75, "pregnant wife -> 'And the Tsar swung.'"),
          (50, 64, 0.85, "baby lost, son dead at 27, son's face"),
          (64, 74, 0.95, "heir / Feodor / 1598 on a live timeline bar"),
          (74, 90, 0.95, "dynasty over (drop), one line of chaos, one swing"),
          (90, 113, 0.80, "another Tsar bans it, knife 1913, pole 2018, 'lied'"),
          (113, 125, 0.90, "still swinging, eyes, 'never be undone' -> hard cut")],
    tweaks={})


def seg_hazards(L, segs, total_H):
    """Split total cumulative hazard over segments by Weibull base share x multiplier."""
    base, mult = [], []
    for t0, t1, m, _ in segs:
        a = ((max(t0, 3) - 3) / 157) ** K
        b = ((t1 - 3) / 157) ** K
        base.append(b - a)
        mult.append(m)
    s = sum(base)
    # not renormalised: a judged weak segment (m > 1) adds drop, a strong one (m < 1) saves viewers
    return [total_H * x / s * m for x, m in zip(base, mult)]


def cell(arch, i, p, L, segs):
    _, _, _, bs, attn, lk, sv, sd, fw, _ = arch
    p_stop = clip(bs * (0.35 + 1.0 * i) * p["h"], 0.02, 0.75)
    p160 = clip(attn * (0.30 + 1.4 * i) * p["d"] * LEN_PENALTY, 0.01, 0.6)
    H = -math.log(p160) * ((L - 3) / 157) ** K
    hz = seg_hazards(L, segs, H)
    leave = []  # P(leave in segment | reached it)
    for h in hz:
        leave.append(1 - math.exp(-h))
    A = math.sqrt(L / 160)
    eng = {
        "like": (min(.5, lk * 6 * (.5 + i)) * A, lk * 1.5 * (.5 + i) * A, lk * 0.2 * A),
        "save": (sv * 8 * p["sv"] * (.5 + i) * A, sv * 1.5 * p["sv"] * (.5 + i) * A, 0.0),
        "send": (sd * 6 * p["se"] * (.4 + i) * A, sd * 1.2 * p["se"] * (.4 + i) * A, 0.0),
        "follow": (fw * 8 * p["fv"] * (.3 + i) * A, fw * 0.5 * p["fv"] * (.3 + i) * A, 0.0),
    }
    eng = {k: tuple(clip(x, 0, 0.6) for x in v) for k, v in eng.items()}
    return p_stop, leave, eng


def apply_tweak(R, tw):
    p = dict(h=R["h"], d=R["d"], sv=R["sv"], se=R["se"], fv=R["fv"])
    p["h"] *= tw.get("dh", 1)
    p["d"] *= tw.get("dd", 1)
    p["se"] *= tw.get("dse", 1)
    p["sv"] *= tw.get("dsv", 1)
    inter = dict(R["interest"])
    if "di" in tw:
        g, add = tw["di"]
        for a in g:
            inter[a] = min(1.0, inter[a] + add)
    segs = list(R["segs"])
    if "seg" in tw:
        t0, t1, m = tw["seg"]
        segs = [(a, b, (m if (a, b) == (t0, t1) else mm), r) for a, b, mm, r in segs]
    return p, inter, segs


def simulate(R, runs=3000, seed=20261221, tweak=None):
    random.seed(seed)
    L = R["L"]
    if tweak:
        params0, inter0, segs = apply_tweak(R, tweak)
    else:
        params0 = dict(h=R["h"], d=R["d"], sv=R["sv"], se=R["se"], fv=R["fv"])
        inter0, segs = R["interest"], R["segs"]
    base_w = [a[2] / 1000 for a in ARCH]
    keys = ["stops", "finish", "likes", "saves", "sends", "follows", "watch_s", "score"]
    out = {k: [] for k in keys}
    seg_leave = [0.0] * len(segs)
    for _ in range(runs):
        w = dirichlet([x * 200 for x in base_w])
        counts = multinomial(1000, w)
        an_all = [math.exp(random.gauss(0, .15)) for _ in ARCH]
        params = {k: v * math.exp(random.gauss(0, .15)) for k, v in params0.items()}
        tot = dict.fromkeys(keys, 0.0)
        for ai, arch in enumerate(ARCH):
            n = counts[ai]
            if n == 0:
                continue
            an = an_all[ai]
            aj = arch[:3] + (arch[3] * an, arch[4] * an) + tuple(x * an for x in arch[5:9]) + arch[9:]
            i = clip(inter0[arch[0]] + random.gauss(0, .08), 0, 1)
            ps, leave, eng = cell(aj, i, params, L, segs)
            st = binom(n, ps)
            tot["stops"] += st
            tot["watch_s"] += (n - st) * 1.5  # non-stoppers: ~1.5 s on average
            alive = st
            early = mid = 0
            for k, (t0, t1, _, _) in enumerate(segs):
                gone = binom(alive, leave[k])
                seg_leave[k] += gone
                tot["watch_s"] += gone * (t0 + t1) / 2
                if (t0 + t1) / 2 < L / 2:
                    early += gone
                else:
                    mid += gone
                alive -= gone
            fin = alive
            tot["watch_s"] += fin * L
            # stoppers lost before the first segment (none by construction)
            tot["finish"] += fin
            for k, key in (("like", "likes"), ("save", "saves"), ("send", "sends"), ("follow", "follows")):
                a, b, c = eng[k]
                tot[key] += binom(fin, a) + binom(mid, b) + binom(early, c)
        tot["score"] = (W_SCORE["sends"] * tot["sends"] + W_SCORE["saves"] * tot["saves"]
                        + W_SCORE["completions"] * tot["finish"] + W_SCORE["follows"] * tot["follows"]
                        + W_SCORE["likes"] * tot["likes"])
        for k in keys:
            out[k].append(tot[k])
    stops_total = sum(out["stops"])
    seg_share = [x / stops_total for x in seg_leave]
    return out, seg_share, segs


def q(xs, p):
    xs = sorted(xs)
    k = (len(xs) - 1) * p
    f, c = math.floor(k), math.ceil(k)
    return xs[f] if f == c else xs[f] + (xs[c] - xs[f]) * (k - f)


def f(xs, d=0):
    return f"{statistics.fmean(xs):.{d}f} ({q(xs, .1):.{d}f}-{q(xs, .9):.{d}f})"


def report(key):
    R = REELS[key]
    L = R["L"]
    out, share, segs = simulate(R)
    print(f"\n### {R['name']}")
    print("| metric per 1,000 viewers | mean (10th-90th) |\n|---|---|")
    print(f"| 3 s hold (stops) | {f(out['stops'])} -> {statistics.fmean(out['stops'])/10:.1f}% |")
    fr = [a / b if b else 0 for a, b in zip(out["finish"], out["stops"])]
    print(f"| completions | {f(out['finish'])} ({statistics.fmean(fr)*100:.0f}% of stoppers) |")
    aw = [w / 1000 / L * 100 for w in out["watch_s"]]
    aws = [(w - (1000 - s) * 1.5) / s / L * 100 if s else 0 for w, s in zip(out["watch_s"], out["stops"])]
    print(f"| avg watch % (all plays, one pass) | {f(aw, 1)} |")
    print(f"| avg watch % (stoppers only) | {f(aws, 1)} |")
    for m in ("likes", "saves", "sends", "follows"):
        print(f"| {m} | {f(out[m], 1)} |")
    print(f"| score | {f(out['score'])} |")
    print("\nDrop-off (share of stoppers leaving in each segment):")
    for (t0, t1, m, why), s in zip(segs, share):
        print(f"| {t0:g}-{t1:g} s | x{m} | {s*100:.1f}% | {why} |")
    base = statistics.fmean(out["score"])
    for name, tw in R["tweaks"].items():
        o2, _, _ = simulate(R, tweak=tw)
        sc = statistics.fmean(o2["score"])
        print(f"tweak {name}: score {sc:.0f} ({(sc/base-1)*100:+.0f}%) | stops {statistics.fmean(o2['stops']):.0f} "
              f"| completions {statistics.fmean(o2['finish']):.0f} | saves {statistics.fmean(o2['saves']):.1f} "
              f"| sends {statistics.fmean(o2['sends']):.1f} | follows {statistics.fmean(o2['follows']):.1f}")




# ---------------------------------------------------------------------------
# Single-image post mode (r34 one-page list). No watch time: a "stop" is a
# dwell of ~2 s+, a "read" is reading the list (Weibull survival at 15 s, the
# time to scan 10 rows), actions come mostly from readers. Action scale fixed at
# A_IMG = 0.5 so a strong teach list lands near our own anchors (lists 26-36
# saves/1k; handbook photo posts ~57 saves/1k on 562 views).
# ---------------------------------------------------------------------------
A_IMG = 0.5
R34_INTEREST = I(_=0.40, IN_EngStu=.85, IN_MLlearn=.90, IN_SWE=.75, IN_PM=.60, IN_Film=.25,
                 IN_Binge=.20, IN_Biz=.45, IN_Casual=.25, IN_Parent=.30, IN_AIcurious=.65,
                 IN_School=.55, GL_Tech=.65, GL_Film=.20, GL_Binge=.15, GL_Fin=.40,
                 GL_Casual=.20, GL_STEM=.75, Diaspora=.35, MCU=.20, ITops=.60)
R34_VARIANTS = {
    "v2 (rejected)": dict(h=1.00, d=0.95, sv=1.25, se=1.10, fv=0.95),
    "v3 A editorial dark": dict(h=1.05, d=1.05, sv=1.15, se=1.15, fv=1.10),
    "v3 B light": dict(h=1.02, d=1.08, sv=1.15, se=1.10, fv=1.05),
    "v3 C glass gradient": dict(h=1.03, d=1.00, sv=1.15, se=1.05, fv=0.95),
    "v3 A + fix (API-key/level marks back as small text)": dict(h=1.05, d=1.05, sv=1.25, se=1.17, fv=1.10),
}


def image_sim(p0, runs=3000, seed=20261221, L=15.0):
    random.seed(seed)
    base_w = [a[2] / 1000 for a in ARCH]
    keys = ["stops", "reads", "likes", "saves", "sends", "follows", "score"]
    out = {k: [] for k in keys}
    for _ in range(runs):
        w = dirichlet([x * 200 for x in base_w])
        counts = multinomial(1000, w)
        an_all = [math.exp(random.gauss(0, .15)) for _ in ARCH]
        p = {k: v * math.exp(random.gauss(0, .15)) for k, v in p0.items()}
        tot = dict.fromkeys(keys, 0.0)
        for ai, arch in enumerate(ARCH):
            n = counts[ai]
            if not n:
                continue
            an = an_all[ai]
            _, _, _, bs, attn, lk, sv, sd, fw, _ = arch
            bs, attn, lk, sv, sd, fw = (x * an for x in (bs, attn, lk, sv, sd, fw))
            i = clip(R34_INTEREST[arch[0]] + random.gauss(0, .08), 0, 1)
            ps = clip(bs * (0.35 + i) * p["h"], 0.02, 0.75)
            p160 = clip(attn * (0.30 + 1.4 * i) * p["d"] * LEN_PENALTY, 0.01, 0.6)
            pr = p160 ** (((L - 3) / 157) ** K)
            st = binom(n, ps)
            rd = binom(st, pr)
            sk = st - rd
            rates = {
                "likes": (min(.5, lk * 6 * (.5 + i)), lk * 1.5 * (.5 + i)),
                "saves": (sv * 8 * p["sv"] * (.5 + i), sv * 1.5 * p["sv"] * (.5 + i)),
                "sends": (sd * 6 * p["se"] * (.4 + i), sd * 1.2 * p["se"] * (.4 + i)),
                "follows": (fw * 8 * p["fv"] * (.3 + i), fw * 0.5 * p["fv"] * (.3 + i)),
            }
            tot["stops"] += st
            tot["reads"] += rd
            for k, (a, b) in rates.items():
                tot[k] += binom(rd, clip(a * A_IMG, 0, .6)) + binom(sk, clip(b * A_IMG, 0, .6))
        tot["score"] = 3 * tot["sends"] + 2 * tot["saves"] + 2 * tot["reads"] + 3 * tot["follows"] + tot["likes"]
        for k in keys:
            out[k].append(tot[k])
    return out


def report_r34():
    print("\n### r34 one-page list, single image post")
    print("| variant | stops (2 s dwell) | reads | likes | saves | sends | follows | score |\n|---|---|---|---|---|---|---|---|")
    for name, p in R34_VARIANTS.items():
        o = image_sim(p)
        print(f"| {name} | {f(o['stops'])} | {f(o['reads'])} | {f(o['likes'], 1)} | {f(o['saves'], 1)} | "
              f"{f(o['sends'], 1)} | {f(o['follows'], 1)} | {f(o['score'])} |")


if __name__ == "__main__":
    for k in (sys.argv[1:] or list(REELS) + ["r34"]):
        report_r34() if k == "r34" else report(k)
