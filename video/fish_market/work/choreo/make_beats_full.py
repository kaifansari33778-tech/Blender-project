"""Choreographer: fish_market FULL video (shotlist_full.json full-v1, 31 story shots + end card, frames 0-3347, end card from 3189), 2026-12-10.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json and swaps_full.txt; checks every
landing through build/timeline.py and evaluates the timeline on every frame 0-3347 (check_full.py, exec'd at the end).

Started from video/crow_resentment/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 25). Method for THIS video (lead, 2026-12-10):
  * Every change is keyed as drawing = A, drawing_b = B, blend 0 -> 1. blend >= .5 means drawing B is on screen (a SWAP); where the notes say
    "eased", the Artist lerps the drawing's parameters by blend (head turns, hands, pupils) or cross-fades.
  * SWAPS (poses, reactions): 2 f ramp, blend .5 ON the landing frame L, overshoot 1.04-1.06 settling to 1 over 4-6 f (in_out). Hard cuts only,
    no shake, no size keys on actors (no pops).
  * Landing: jokes L = S + 1 (S = onset of the STRESSED VOWEL read by hand on two bands of the voice, table OV); other beats L = S - 1;
    reactions 2-4 f after the act. Nothing starts in the first 15 f after a cut or the last 24 f before the next one.
  * THE PAYOFF (24, G10, 'It just sticks.'): loops freeze 20 f before; the tinkerer's pinch on S + 1 with a 6 f wind-up; the hero's blank
    sniff 15 f later; the shrug-smile settled by 2381, then 60 f of calm (breath, one blink, the lamp) to the cut into the quiet.
  * QUIET 2441-3189 (sincere close): eased moves only (in_out 10-14 f), no overshoot, no wind-up, no gag motion.
  * Life: every shot's camera drifts linearly (never stops) at >= 0.5 px a frame (mean displacement over the whole frame), the Director's locked
    shots (2, 9, 19) included; breathing 2-3 px over 120-150 f on living figures (none on the statue in 1-2); blinks 3 f shut, never on the statue
    or the shocked faces (7 price read, 19 double-take); one loop per figure; at most one background loop.
"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
LO = np.load(os.path.join(HERE, "lo60.npy"))
END = 3189; TOTAL = 3348; QUIET = (2441, 3189)

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read by hand on lo60.npy (150-900 Hz)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = no clear edge, frame check.
OV = {
    4: (44, "FISH: f 36-43, i 44 (Editor 43)"),
    7: (91, "MOR-ning: hedge: 'from morning' is one voiced run 84-111 (m of 'from' into m of 'morning'); o put at 91"),
    9: (126, "NIGHT: n 124-125, ai 126 (the cut is 125, the Gilligan cut)"),
    11: (208, "TOUCH: t burst 202, aspiration 203-206, u 207-208 (lo peak 208)"),
    13: (236, "THING: th 222-235, i 236"),
    18: (341, "STINK: s 330-337, t 339-340, i 341 (Editor 339)"),
    19: (354, "HOME: h 351-353, o 354"),
    21: (378, "YOU (with you): th 372-374, y 376-377, oo 378"),
    25: (468, "SAME: s 460-467, ei 468"),
    29: (533, "SHOP: sh 525-532, o 533 (word start 521 is the tail of 'perfume')"),
    32: (597, "WAL-let: hedge: 'your wallet' voiced through; w dip 593-595, a 597"),
    33: (624, "CLOSED: k 617-618, l 619-623, o 624"),
    35: (670, "DAY: d closure 664-668, burst 669, ei 670"),
    38: (755, "STILL: s 743-751, t 752-753, burst 754, i 755 (Editor 754)"),
    42: (801, "WEAR-ing: hedge: 'you're wearing' voiced through; w 798-800, e 801"),
    45: (903, "CHOOSE: ch 896-902, oo 903"),
    47: (953, "SMELL: s 942-950, m 951-952, e 953"),
    50: (1038, "CHOSE: ch 1032-1037, o 1038"),
    53: (1069, "YOU (for you): hedge: y glide, voiced from 1066; oo 1069"),
    56: (1150, "FRIENDS: f 1140-1148, r 1149, e 1150"),
    59: (1196, "ROOM: hedge: r + oo one level 1195-1206; oo 1196"),
    63: (1301, "THREE: th 1288-1295, r 1296-1300, ee 1301"),
    68: (1403, "DAY: d closure 1398-1400, burst 1401-1402, ei 1403"),
    73: (1523, "FOUR: f 1513-1521, o 1522-1523 (lo peak 1523; Editor 1522)"),
    76: (1617, "THREE: th 1607-1612, r 1613-1616, ee 1617"),
    81: (1694, "SOME-thing: s 1688-1693, o 1694 (word start 1677 is the tail of 'building')"),
    87: (1828, "your-SELF: your 1804-1813, s 1815-1826, e 1828"),
    88: (1847, "BUILD-ing: b closure 1840-1845, burst 1846, i 1847 (Editor 1845)"),
    89: (1874, "TOO: t 1868-1872, oo 1874"),
    95: (1988, "TALK: t burst 1982, aspiration 1983-1987, aw 1988"),
    98: (2047, "WORK: hedge: 'they work' voiced through 2037-2053; o put at 2047"),
    101: (2110, "be-LIEVE: b 2104, l 2105-2109, ee 2110"),
    103: (2153, "POS-sible: p burst 2150, aspiration 2151-2152, o 2153"),
    105: (2245, "FOR-ces: f 2237-2243, o 2245"),
    106: (2260, "YOU: s of 'forces' 2253-2258, y 2259, oo 2260"),
    109: (2345, "STICKS: st of 'just' 2317-2329, s 2331-2340, t 2341-2343, burst 2344, i 2345 (Editor 2344)"),
    113: (2486, "PLAN: p 2479-2480, burst 2481-2483, l 2484-2485, a 2486"),
    120: (2605, "WHO'S: h 2599-2604, oo 2605 (Editor 2604)"),
    127: (2737, "WRI-ting: r 2731-2736, ai 2737"),
    133: (2854, "TEACH: t burst 2846, aspiration 2847-2852, ee 2853-2854 (Editor 2853)"),
    141: (2986, "COM-pany: k 2981-2985, o 2986"),
    146: (3119, "TURN: t burst 3114, aspiration 3115-3118, ur 3119"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i, sid=None):
    """a joke lands 1 f after the stressed vowel; if that is inside the first 15 f of the shot, on cut + 15 when that is <= S + 3"""
    L = s_(i) + 1
    if sid is not None:
        w = SHOT[sid]["f0"] + 15
        if L < w <= S(i) + 3: L = w
    return L
def B(i): return s_(i) - 1          # any other beat lands 0..3 early

# ---------------------------------------------------------------- drawings: id -> (shot, actor, what, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = set()
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []: DIRECTOR_IDS.add(a.get("drawing"))
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []: DIRECTOR_IDS.add(x.get("drawing"))
def st(i, who, what=""):
    STATES.setdefault((CUR["sid"], who, i), dict(shot=CUR["sid"], who=who, id=i, what=what, add=i not in DIRECTOR_IDS)); return i

SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend", "pupil", "cyc", "pass", "flick", "drop", "splash", "slide", "puff", "rise", "feet", "bar",
      "shimmer", "write", "circle", "spark", "smoke", "bob", "sniff", "swing", "step"]
def A(f0, keys, blinks=(), mouth=None, follow=None):
    a = dict(on=1, on_from=f0, smooth=list(SM), keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=int(b), frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    if follow: a["follow"] = follow
    return a
def K(f, ease=None, why=None, **ch):
    d = dict(f=int(f))
    for k, v in ch.items(): d[k.replace("__", ".")] = v
    if ease: d["ease"] = ease
    if why: d["why"] = why
    return d
def hold(f, a, **extra):
    d = dict(f=int(f), drawing=a, drawing_b=a, blend=0.0); d.update({k.replace("__", "."): v for k, v in extra.items()}); return d

CHANGES, BEATS, MOVES = [], [], []
def in_quiet(f): return QUIET[0] <= f < QUIET[1]
def swap(sid, actor, L, a, b, over=0.05, sn=6, why="", kind="swap"):
    """2 f drawing swap: blend 0 on L-1, .5 on L (B on screen from L), 1 + over on L+1, settles to 1 by L+1+sn"""
    if in_quiet(L): over = 0.0
    ks = [K(L - 1, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L + 1, ease="linear", why=why or None, blend=round(1.0 + over, 4))]
    if over: ks.append(K(L + 1 + sn, ease="in_out_cubic", blend=1.0))
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - 1, L=L, end=L + 1 + (sn if over else 0), n=2, over=over, kind=kind))
    return ks
def steps3(sid, actor, L, a, b, why=""):
    """a 3-drawing turn on twos: blend 0 / .5 / 1, the middle drawing (blend .5) on L-2..L-1, B from L"""
    ks = [K(L - 3, drawing=a, drawing_b=b, blend=0.0), K(L - 2, ease="step", blend=0.5, why=why or None), K(L, ease="step", blend=1.0)]
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - 2, L=L, end=L, n=4, over=0.0, kind="twos"))
    return ks
def ease_to(sid, actor, L, a, b, n=12, why="", kind="eased", ease="in_out_cubic"):
    """eased in-between a -> b arriving (blend 1) on L; blend .5 (B for swap readers) at the middle"""
    ks = [K(L - n, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L, ease=ease, why=why or None, blend=1.0)]
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - n, L=L, end=L, n=n, over=0.0, kind=kind))
    return ks
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move"):
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind))
    return [K(f0, **{ch.replace(".", "__"): float(v0)}), K(f1, ease=ease, why=why or None, **{ch.replace(".", "__"): float(v1)})]
def windup(L, n=6, dy=3.0, why="wind-up"):
    """a small eased counter-move on dy before a big swap: 0 -> dy over n f (out_cubic), held to L-1, back to 0 on L"""
    return [K(L - n - 1, dy=0.0), K(L - 1, ease="out_cubic", dy=dy, why=f"{why}: dy {dy:+} px over {n} f"), K(L + 1, ease="linear", dy=0.0)]

def beat(sid, word, L, actor, kind, what, rule, target=None, ch=None, v=None, gag=None, act=None):
    """rule: 'gag' (S+1), 'beat' (S-1), 'react' (2-4 f after its act), 'free' (the Director's frame, no word)"""
    if word: USED.add(word)
    BEATS.append(dict(sid=sid, word=word, S=S(word) if word else None, L=L, actor=actor, kind=kind, what=what, rule=rule, target=target, ch=ch, v=v, gag=gag, act=act))
def loop(t, ch, f0, f1, amp, period, kind="sine", phase=0.0, why="", decay=0.0):
    d = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=int(f0), f1=int(f1), why=why)
    if phase: d["phase"] = phase
    if decay: d["decay"] = decay
    return d
def zloop(t, ch, f0, f1, amp, period, **kw):
    """a sine loop that ends on a zero crossing at or before f1"""
    n = int((f1 - f0) // (period / 2)); return loop(t, ch, f0, f0 + int(round(n * period / 2)), amp, period, **kw)
def breath(aid, f0, f1, amp=2.5, period=135, phase=0.0):
    """breath on dy that starts and ends on a zero: whole half-cycles, the period stretched to fit"""
    n_ = f1 - f0
    if n_ < 24: return loop("actor:" + aid, "dy", f0, f0, 0.0, period, why="(too short for a breath)")
    k = max(1, int(round(n_ / (period / 2)))); per = 2.0 * n_ / k
    return loop("actor:" + aid, "dy", f0, f1, amp, round(per, 3), phase=phase, why=f"breath (smooth px), {k} half-cycles of {round(per / 2, 1)} f")
def saw(t, ch, f0, f1, period, why=""): return loop(t, ch, f0, f1, 1.0, period, kind="saw", why=why)

STATIC = dict(kind="static")
def SLIDE(n=10, frm="left"): return {"kind": "slide", "frames": n, "overshoot": 0.0, "from": frm, "ease": "out_cubic"}
def ov(oid, f, typ, text="", kind=STATIC):
    n = kind.get("frames", 0); start = f if kind.get("kind") == "static" else f - n
    return {"id": oid, "type": typ, "text": text, "f_in": start, "in": kind}
def tag_in(sid, oid):
    """the Director's at_frame is the start of the 10 f slide; it arrives at_frame + 10"""
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); L = o["at_frame"] + 10
    beat(sid, None, L, oid, "overlay", f"source tag '{o['text']}' slides in from the left (10 f, out_cubic) from the Director's {o['at_frame']}", "free")
    return ov(oid, L, "source_tag", o["text"], kind=SLIDE(10)), L
def tag_carry(sid, oid):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, SHOT[sid]["f0"], "source_tag", o["text"], kind=STATIC)

def mouth_track(f0, f1, shapes=("open", "mid"), every=6, thr=-30.0, lag=2):
    """lip flap from the voice (CHOREOGRAPHER 20): 'shut' under thr dB (150-900 Hz band) for 4 f or more, else open/mid alternating every
    `every` f (counted from the start of each voiced run); on a 2 f grid, opening `lag` f early; nothing shorter than 4 f"""
    grid = list(range(f0, f1, 2))
    voiced = [LO[min(len(LO) - 1, f + lag)] >= thr for f in grid]
    i = 0                                   # shut runs of one grid step (2 f) count as voiced
    while i < len(voiced):
        if not voiced[i]:
            j = i
            while j < len(voiced) and not voiced[j]: j += 1
            if j - i < 2 and i > 0 and j < len(voiced): voiced[i:j] = [True] * (j - i)
            i = j
        else: i += 1
    out, run = [], 0
    for f, v in zip(grid, voiced):
        if v: m = shapes[(run // every) % 2]; run += 2
        else: m = "shut"; run = 0
        if not out or out[-1][1] != m: out.append([f, m])
    return out

# ---------------------------------------------------------------- camera: linear drift at >= 0.5 px a frame (mean over the whole frame)
GX, GY = np.meshgrid(np.linspace(0, 1080, 55), np.linspace(0, 1920, 97))
def mean_dist(cx, cy): return float(np.hypot(GX - cx, GY - cy).mean())
DRIFT_PX = 0.52
def cam(sid, direction=None, about=None, extra=None, cx_to=None, more=None):
    """direction 'push' (1 -> up) or 'pull' (down to 1); rate so the mean picture point moves >= DRIFT_PX a frame. extra(f) -> added scale.
    more(f) -> dict of extra camera channels keyed on every frame (pan_x, pan_y, rot, rack)."""
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]; n = f1 - 1 - f0
    cx, cy = about or c["about"]
    if direction is None: direction = "pull" if c.get("z1", 1.0) < c.get("z0", 1.0) else "push"
    r = DRIFT_PX / mean_dist(cx, cy); span = r * n if extra is not None else max(r * n, abs(c.get("z1", 1.0) - c.get("z0", 1.0)))
    z0, z1 = (1.0, 1.0 + span) if direction == "push" else (1.0 + span, 1.0)
    if extra is None and more is None and cx_to is None:
        ks = [dict(f=f0, scale=round(z0, 6), cx=cx, cy=cy), dict(f=f1 - 1, ease="linear", scale=round(z1, 6), cx=cx, cy=cy)]
    else:
        ks = []
        for f in range(f0, f1):
            t = (f - f0) / n; k = dict(f=f, scale=round(z0 + (z1 - z0) * t + (extra(f) if extra else 0.0), 6),
                                       cx=round(cx + ((cx_to - cx) * t if cx_to is not None else 0), 3), cy=cy)
            if more: k.update({a: round(b, 6) for a, b in more(f).items()})
            if f > f0: k["ease"] = "linear"
            ks.append(k)
    CAMS[sid] = dict(z0=round(ks[0]["scale"], 4), z1=round(ks[-1]["scale"], 4), about=[cx, cy], direction=direction, pct_per_s=round(abs(z1 - z0) / n * 60 * 100, 2))
    return ks
CAMS = {}
def outc(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ioc(t): t = max(0.0, min(1.0, t)); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

shots, notes, needs = {}, {}, {"A": [], "B": [], "C": []}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def need(sid, what): needs[SHOT[sid].get("batch", "A")].append(f"shot {sid}: {what}")
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    for o in kw.get("overlays", []): o.setdefault("f_out", kw["f1"])
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]

# ====================================================================== HOOK: THE FISH MARKET 1-4 (A)
def s1():
    sid = "1"; f0, f1 = fr(sid); Lf = G(4); L = B(7)
    h = st("statue_34L_low", "hero", "the rigid clutch; NOTHING moves on him (no breath, no blink): the statue")
    m0, m1 = st("lift_smile", "fishmonger", "far right, lifting a fish, smiling"), st("slap", "fishmonger", "slaps the fish down")
    c0, c1 = st("shoppers_pass", "crowd", "two soft shoppers"), st("squeeze", "crowd", "a shopper squeezing past: `pass` 0-1 = across the aisle")
    fi = st("near_profile_eye", "fish", "the near fish, glassy eye to the lens (softens as `rack` goes 0 -> 1)")
    mon = [hold(f0, m0)] + swap(sid, "fishmonger", L, m0, m1, over=0.05, sn=6, why="'MOR-ning': the slap")
    crowd = [hold(f0, c0, **{"pass": 0.0})] + swap(sid, "crowd", L, c0, c1, over=0.0) + chan(sid, "crowd", "pass", L, L + 30, 0.0, 1.0, "linear", "the shopper squeezes past, 30 f")
    beat(sid, 4, Lf, "camera", "cam", "the rack lands: the fish eye softens, the statue is sharp (end of the eased pull)", "gag", ch="rack", v=1.0, gag="G1")
    beat(sid, 7, L, "fishmonger", "swap", "the market bustles behind him: the fishmonger slaps a fish down, a shopper squeezes past", "beat", target=m1)
    pull = lambda f: 0.04 * (1 - outc((f - f0) / float(Lf - f0)))
    shot(sid, camera=cam(sid, "pull", extra=pull, more=lambda f: dict(rack=ioc((f - f0) / float(Lf - f0)))),
         actors={"hero": A(f0, [hold(f0, h)]), "fishmonger": A(f0, mon), "crowd": A(f0, crowd), "fish": A(f0, [hold(f0, fi)])},
         loops=[breath("fishmonger", f0, L - 6, 2.0, 120), breath("fishmonger", L + 8, f1, 2.0, 120), loop("light", "glitter", f0, f1, 0.1, 47, why="ice glitter +-0.1")])
    MOVES.append(dict(sid=sid, actor="camera", ch="rack", start=f0, L=Lf, kind="camera"))
    note(sid, f0, "camera", f"OPEN on the fish eye: the eased pull-back {CAMS[sid]['z0']} -> 1.0 (out_cubic, +0.04 on top of the linear drift) and the focus rack `rack` 0 -> 1 (in_out) both land on {Lf} ('FISH' S {S(4)} + 1, G1); then the linear drift alone")
    note(sid, f0, "hero", "the STATUE: statue_34L_low all shot, no breath, no blink, no key (pixel-still inside the camera)")
    note(sid, L, "fishmonger + crowd", f"'MOR-ning' (S {S(7)} hedge): slap on {L} (2 f, blend 1.05 -> 1 over 6 f); the shopper swaps to `squeeze` on {L} and crosses `pass` 0 -> 1 linear {L}-{L + 30}")
    need(sid, "camera reads `rack` 0-1 (0 = fish sharp, 1 = hero sharp); hero statue_34L_low static; fishmonger lift_smile -> slap (dy breath); crowd shoppers_pass -> squeeze reads pass 0-1; fish near_profile_eye static; light glitter")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = f0 + 20; bl = L + 12
    h = st("statue_34L_low", "hero", "the same drawing as 1, pixel for pixel; no breath, no blink")
    a, b = st("shutter_pull", "fishmonger", "at the right edge pulling the shutter: `dy` bob"), st("shutter_stare_blink", "fishmonger", "stops, head turned to the hero, small 'o' mouth (blink via st['actors']['fishmonger']['blink'])")
    bu = st("swing", "bulb", "a slow pendulum: `rot_add` degrees")
    mon = [hold(f0, a)] + swap(sid, "fishmonger", L, a, b, over=0.04, sn=4, why="he stops and turns to the hero")
    USED.add(9)
    beat(sid, None, L, "fishmonger", "swap", "the fishmonger stops pulling, turns his head to the hero (cut + 20, the Director's frame; 'night' is the cut)", "free", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"hero": A(f0, [hold(f0, h)]), "fishmonger": A(f0, mon, blinks=[bl]), "bulb": A(f0, [hold(f0, bu)])},
         loops=[loop("actor:fishmonger", "dy", f0, L - 2, 2.0, 18.0, why="shutter pull bob 2 px (ends on a zero)"), loop("actor:bulb", "rot_add", f0, f1, 6.0, 90, phase=math.pi / 2, why="the bulb swings 6 deg, 90 f")])
    note(sid, f0, "all", f"GILLIGAN CUT on 'night' (S {S(9)}): the same framing as the end of 1 (scale 1.0, about [560, 900]); the Director's lock gives way to the lead's drift rule: a slow linear push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}. The hero: the shot-1 drawing, nothing moves on him")
    note(sid, L, "fishmonger", f"stops and turns on {L} (2 f, 1.04 -> 1 over 4 f); one blink {bl}-{bl + 2} (3 f shut); the shutter bob 2 px stops on a zero at {L - 2}; the bulb swings 6 deg on a 90 f sine all shot")
    need(sid, "hero statue_34L_low static; fishmonger shutter_pull (dy) -> shutter_stare_blink, blink; bulb swing reads rot_add (deg, pivot at the flex top)")

def s3():
    sid = "3"; f0, f1 = fr(sid); Lt = G(11); Ld = G(13); Ll = Ld + 22
    a, b = st("handsup_34R", "hero", "hands up, palms out; `pupil` 0-1 = eyes straight -> down (lead the head)"), st("handsup_lookdown", "hero", "hands still up, head tipped down to the drop (eased 12 f: lerp the head by blend)")
    f_a, f_b = st("held_by_monger", "fish", "the fish held up by the fishmonger's ball hands"), st("slap_flick", "fish", "slapped on the ice; `cyc` saw = 3 tail-flick drawings on twos; `drop` 0-1 = the fat drop's flight (uniform t on a parabola = gravity) to the cover")
    n0, n1 = st("clean_under_arm", "notebook", "clean, pinned under one arm"), st("drop", "notebook", "the drop dead centre on MY 5-YEAR PLAN; `splash` 0-1 = the tiny splash ring")
    fish = [hold(f0, f_a, drop=0.0)] + swap(sid, "fish", Lt, f_a, f_b, over=0.0) + chan(sid, "fish", "drop", Ld - 18, Ld, 0.0, 1.0, "linear", "the drop arcs up and lands, 18 f (uniform t on the parabola)")
    nb = [hold(f0, n0, splash=0.0)] + swap(sid, "notebook", Ld, n0, n1, over=0.0, why="'THING': the drop lands") + chan(sid, "notebook", "splash", Ld, Ld + 12, 0.0, 1.0, "out_cubic", "splash ring")
    hero = [hold(f0, a, pupil=0.0)] + chan(sid, "hero", "pupil", Ll - 3, Ll + 3, 0.0, 1.0, "in_out_cubic", "eyes lead 3 f") + ease_to(sid, "hero", Ll + 12, a, b, n=12, why="the slow look down at the drop", kind="react")
    beat(sid, 11, Lt, "fish", "swap", "the fishmonger's slap: the fish lands on the ice, tail flicks (3 drawings on twos)", "gag", target=f_b, gag="G2")
    beat(sid, 13, Ld, "notebook", "swap", "R1: one fat drop lands dead centre on MY 5-YEAR PLAN", "gag", target=n1, gag="G2")
    tag, Ltag = tag_in(sid, "tag_proverb")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[f0 + 40]), "fish": A(f0, fish), "notebook": A(f0, nb)}, overlays=[tag],
         loops=[breath("hero", f0, f1, 2.5, 135), saw("actor:fish", "cyc", Lt, Lt + 12, 6, "3 flick drawings on twos, twice, then still")])
    note(sid, f0, "hero", f"OPEN on the readable hands-up pose; breath 2.5 px; one blink {f0 + 40} (wary, not shocked)")
    note(sid, Lt, "fish", f"'TOUCH' (S {S(11)}): slap_flick on {Lt}; `cyc` saw 6 f (3 drawings on twos) {Lt}-{Lt + 12}")
    note(sid, Ld - 18, "fish (drop)", f"the drop leaves the flicking tail on {Ld - 18}: `drop` 0 -> 1 linear (uniform t on a parabola = gravity), lands {Ld}")
    note(sid, Ld, "notebook", f"'THING' (S {S(13)}): notebook -> drop on {Ld} (2 f, no overshoot: it is a splash, not a pose); `splash` 0 -> 1 out_cubic {Ld}-{Ld + 12}")
    note(sid, Ll - 3, "hero", f"the slow look down: pupils {Ll - 3}-{Ll + 3}, the head eases {Ll}-{Ll + 12} (in_out; mid {Ll + 6}); held {f1 - Ll - 12} f to the cut")
    note(sid, Ltag - 10, "tag_proverb", f"slides in {Ltag - 10}-{Ltag} (the Director's 200)")
    need(sid, "hero handsup_34R (pupil 0-1, dy, blink) -> handsup_lookdown (eased); fish held_by_monger -> slap_flick reads cyc (saw, 3 drawings) and drop 0-1 (the drop's flight); notebook clean_under_arm -> drop reads splash 0-1; tag_proverb slide")

def s4():
    sid = "4"; f0, f1 = fr(sid); Ls = G(18); Lh = Ls + 15; Lsh = 389
    a, b, c = st("enter_34R_high", "hero", "entering, notebook under the arm"), st("sleeve_sniff", "hero", "sleeve to the nose, eyes shut, chin up"), st("shrug_blank", "hero", "the blank shrug (returns in 24)")
    d0, d1 = st("rug_lift_head", "dog", "on the rug, head lifting"), st("jumpup_sniff", "dog", "up on its hind legs, front paws on his thigh, nose to the pocket; `cyc` saw = 4 tail drawings on twos")
    m0, m1 = st("sofa_phone", "mum", "on the sofa, eyes on the phone"), st("nosepinch_phone", "mum", "pinches her nose, eyes still on the phone")
    mum = [hold(f0, m0)] + swap(sid, "mum", Ls, m0, m1, over=0.05, why="'STINK': the casual pinch")
    dog = [hold(f0, d0)] + swap(sid, "dog", Ls, d0, d1, over=0.05, why="'STINK': up on its hind legs")
    hero = [hold(f0, a)] + swap(sid, "hero", Lh, a, b, over=0.05, why="'HOME': the sleeve sniff") + swap(sid, "hero", Lsh, b, c, over=0.06, why="the blank shrug, in the pause")
    beat(sid, 18, Ls, "mum", "swap", "mum pinches her nose without looking up; the dog jumps up nose-to-pocket (same frame)", "gag", target=m1, gag="G3")
    beat(sid, 19, Lh, "hero", "swap", "the hero sniffs his own sleeve (S+3: 15 f after 'stink', the closest the two beats may be)", "gag", target=b, gag="G3")
    beat(sid, None, Lsh, "hero", "swap", "the blank shrug, on the first frame of silence after 'you.' (388)", "free", target=c)
    USED.add(21)
    shot(sid, camera=cam(sid, "pull"), actors={"hero": A(f0, hero, blinks=[f0 + 30]), "dog": A(f0, dog), "mum": A(f0, mum, blinks=[f0 + 22])}, overlays=[tag_carry(sid, "tag_proverb")],
         loops=[breath("hero", f0, Lsh - 2, 2.5, 135), breath("mum", f0, f1, 2.0, 135), saw("actor:dog", "cyc", Ls, f1, 8, "tail wag: 4 drawings on twos"),
                breath("dog", f0, Ls - 4, 2.0, 90)])
    note(sid, f0, "all", f"OPEN: the hero entering under the evening lamp, the dog's head lifting on the rug, mum on her phone. Blinks: mum {f0 + 22}, hero {f0 + 30}")
    note(sid, Ls, "mum + dog", f"'STINK' (S {S(18)}): mum's pinch and the dog's jump on the same frame {Ls} (2 f, 1.05 -> 1 over 6 f); the tail wags on twos (`cyc` 8 f) to the cut")
    note(sid, Lh, "hero", f"'HOME' (S {S(19)}): the sleeve sniff on {Lh} = S + 3 (15 f after 'stink': the vowels are only 13 f apart)")
    note(sid, Lsh, "hero", f"the blank SHRUG on {Lsh}, the first silent frame after 'you.' (S {S(21)}; the Director had 380 = 23 f after the sniff, under one accent a second); 1.06 -> 1 over 6 f, then held still {f1 - Lsh - 7} f to the cut (breath stops {Lsh - 2})")
    need(sid, "hero enter_34R_high -> sleeve_sniff -> shrug_blank (dy, blink); dog rug_lift_head -> jumpup_sniff (cyc saw = 4 tail drawings, dy); mum sofa_phone -> nosepinch_phone (dy, blink); tag_proverb static")

# ====================================================================== THE PERFUME SHOP AND THE OFFICE 5-15 (B)
def s5():
    sid = "5"; f0, f1 = fr(sid); L = G(25)
    h = st("walk_in_34L", "hero", "walking in place: `cyc` saw = 2 step drawings (15 f a step), bob dy")
    a, b = st("hidden", "assistants", "behind the pillars"), st("peek", "assistants", "one eye each round the pillar edge, tester tips raised; `slide` 0-1 = out from behind the pillars")
    asg = [hold(f0, a, slide=0.0)] + swap(sid, "assistants", L - 10, a, b, over=0.0) + chan(sid, "assistants", "slide", L - 10, L, 0.0, 1.0, "out_cubic", "the heads slide out, 10 f")
    beat(sid, 25, L, "assistants", "chan", "the two assistants' heads slide out from behind the pillars (10 f, out_cubic)", "gag", ch="slide", v=1.0, gag="G4")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)]), "assistants": A(f0, asg)},
         loops=[saw("actor:hero", "cyc", f0, f1, 30, "walk in place: 2 step drawings, 15 f a step"), loop("actor:hero", "dy", f0, f1, 2.5, 15, why="step bob 2.5 px, lowest at each contact")])
    note(sid, f0, "hero", "walks in place: `cyc` saw 30 f (2 step drawings), bob 2.5 px on 15 f; no blink (1 s shot)")
    note(sid, L - 10, "assistants", f"'SAME' (S {S(25)}): `peek` from {L - 10} (hidden behind the pillar edge), `slide` 0 -> 1 out_cubic {L - 10}-{L}; then still")
    need(sid, "hero walk_in_34L (cyc saw: 2 step drawings, dy bob); assistants hidden -> peek reads slide 0-1 (0 = behind the pillar)")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = G(29)
    h = st("shield_notebook_34L_low", "hero", "turned shoulder, shielding the notebook, squinting")
    asg = st("aim_both", "assistants", "bottles level like pistols; `puff` 0-1 = the last puff of mist")
    a, b = st("drop_in_arms", "notebook", "the drop-stained notebook in his arms"), st("spritz_strip", "notebook", "the blotter strip tucked in the elastic (eased: slide the strip in by blend)")
    nb = [hold(f0, a)] + ease_to(sid, "notebook", L, a, b, n=10, why="'SHOP': the strip slides into the elastic")
    ag = [hold(f0, asg, puff=0.0)] + chan(sid, "assistants", "puff", L - 6, L + 14, 0.0, 1.0, "out_cubic", "the last puff of mist")
    beat(sid, 29, L, "notebook", "ease", "R2: a blotter strip slides into the notebook's elastic like a bookmark (10 f ease)", "gag", target=b, gag="G4")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)]), "assistants": A(f0, ag), "notebook": A(f0, nb)},
         loops=[breath("hero", f0, f1, 2.5, 120), loop("bg:mist", "drift", f0, f1, 1.0, 60, kind="saw", why="mist puffs drift: phase 0-1 every 60 f")])
    note(sid, f0, "all", "the AMBUSH drawing is the cut (the cut on 'perfume' is the gag); mist drifts (bg mist saw 60 f); the hero breathes 2.5 px")
    note(sid, L - 10, "notebook + assistants", f"'SHOP' (S {S(29)}): the strip slides in {L - 10}-{L} (eased; lerp the strip by blend); the last puff {L - 6}-{L + 14}")
    need(sid, "hero shield_notebook_34L_low (dy); assistants aim_both reads puff 0-1; notebook drop_in_arms -> spritz_strip (eased: the strip slides by blend); bg mist drift (saw)")

def s7():
    sid = "7"; f0, f1 = fr(sid); Lw = B(32); Lc = G(33); Ld = B(35)
    a, b, c = st("bottle_tip_profile", "hero", "profile tipping a bottle to read the underside"), st("price_read", "hero", "pupils shrunk to dots, brows up"), st("wallet_clam", "hero", "the CLAM: arms crossed over notebook and wallet, chin down")
    asg = st("far_soft", "assistants", "assistant 2 far behind, soft")
    hero = [hold(f0, a)] + swap(sid, "hero", Lw, a, b, over=0.04, sn=4, why="'WAL-let': the price") + windup(Lc, 6, 3.0, "the clam sinks in first") + swap(sid, "hero", Lc, b, c, over=0.06, why="'CLOSED': the clam")
    light = [dict(f=f0, warm=0.0), dict(f=Ld, warm=0.0), dict(f=Ld + 30, ease="in_out_cubic", warm=1.0, why="the window light warms to evening gold, 30 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="warm", start=Ld, L=Ld + 30, kind="light"))
    beat(sid, 32, Lw, "hero", "swap", "pupils shrink to dots, brows up as he reads the price", "beat", target=b)
    beat(sid, 33, Lc, "hero", "swap", "the CLAM: arms crossed over notebook and wallet, chin down (6 f wind-up)", "gag", target=c, gag="G4")
    beat(sid, 35, Ld, "light", "lightstart", "the window light starts to warm toward evening gold (30 f)", "beat", ch="warm")
    shot(sid, camera=cam(sid, "pull"), actors={"hero": A(f0, hero, blinks=[Lc + 24]), "assistants": A(f0, [hold(f0, asg)])}, light=light,
         loops=[breath("hero", f0, Lw - 4, 2.0, 120), breath("hero", Lc + 8, f1, 2.5, 135), breath("assistants", f0, f1, 1.5, 150)])
    note(sid, Lw, "hero", f"'WAL-let' (S {S(32)} hedge): price_read on {Lw} (2 f, 1.04 -> 1 over 4 f); no blink on the shocked dots")
    note(sid, Lc - 7, "hero", f"'CLOSED' (S {S(33)}): wind-up {Lc - 7}-{Lc - 1} (dy +3, out_cubic), CLAM on {Lc} (1.06 -> 1 over 6 f); one blink {Lc + 24}; the clam holds {Ld - Lc} f before the light moves")
    note(sid, Ld, "light", f"'DAY' (S {S(35)}): `warm` 0 -> 1 in_out {Ld}-{Ld + 30} (fit in linear light, no flash)")
    need(sid, "hero bottle_tip_profile -> price_read -> wallet_clam (dy, blink); assistants far_soft (dy); st['light']['warm'] 0-1 = daylight -> evening gold")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = G(38)
    h = st("desk_upright_34", "hero", "seated upright, puzzled, still")
    a, b = st("lean_in_two", "colleagues", "1 left, 2 right, leaning 30 deg, eyes shut, sniffing (`sniff` = shoulders rise)"), st("third_rises", "colleagues", "colleague 3's head over the far partition; `rise` 0-1 = up from behind it")
    col = [hold(f0, a, rise=0.0)] + swap(sid, "colleagues", L - 10, a, b, over=0.0) + chan(sid, "colleagues", "rise", L - 10, L, 0.0, 1.0, "out_cubic", "the third head rises, 10 f")
    beat(sid, 38, L, "colleagues", "chan", "colleague 3's head rises over the far partition, eyes shut, nose up", "gag", ch="rise", v=1.0, gag="G5")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f0 + 16]), "colleagues": A(f0, col)},
         loops=[breath("hero", f0, f1, 2.0, 120), loop("actor:colleagues", "sniff", f0, f1, 1.0, 40, why="the slow sniff: shoulders rise 0-1 (map to 3 px)")])
    note(sid, f0, "all", f"the leaning colleagues sniff on a 40 f sine (`sniff`, shoulders 3 px); the hero breathes, one blink {f0 + 16}")
    note(sid, L - 10, "colleagues", f"'STILL' (S {S(38)}): third_rises from {L - 10}, `rise` 0 -> 1 out_cubic {L - 10}-{L}")
    need(sid, "hero desk_upright_34 (dy, blink); colleagues lean_in_two -> third_rises reads rise 0-1 and sniff (-1..1 shoulders)")

def s9():
    sid = "9"; f0, f1 = fr(sid); Lg = G(42); Lt = 830
    a, b, c = st("close_34R", "hero", "close three-quarter right; `pupil` 0-1 = eyes down to the hoodie"), st("glance_down", "hero", "eyes and head down at his plain hoodie"), st("smug_to_lens", "hero", "front, to the lens: tiny smug half-smile, one brow up (blend .5 = the quarter-view turn drawing)")
    col = st("soft_edges", "colleagues", "two blissful faces, soft, still sniffing")
    hero = [hold(f0, a, pupil=0.0)] + chan(sid, "hero", "pupil", Lg - 3, Lg, 0.0, 1.0, "in_out_cubic", "dots lead 3 f") + swap(sid, "hero", Lg, a, b, over=0.04, sn=4, why="'WEAR-ing': the glance down") + \
           [K(Lt - 4, pupil=1.0), K(Lt - 2, ease="linear", pupil=0.0)] + steps3(sid, "hero", Lt, b, c, why="the turn to the lens on twos: three-quarter, quarter, front")
    beat(sid, 42, Lg, "hero", "swap", "eyes drop to his plain hoodie (dots lead 3 f)", "gag", target=b, gag="G5")
    beat(sid, None, Lt, "hero", "twos", "THE LOOK TO CAMERA: three-quarter, quarter, front on twos, landing on the smug half-smile (in the silence after 'wearing.' ends 828)", "free", target=c)
    shot(sid, camera=cam(sid, "push"), actors={"hero": A(f0, hero), "colleagues": A(f0, [hold(f0, col)])},
         loops=[breath("hero", f0, Lg - 4, 2.0, 120), loop("actor:colleagues", "sniff", f0, f1, 1.0, 40, why="they keep sniffing")])
    note(sid, f0, "camera", f"the Director's lock gives way to the lead's drift: a slow linear push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    note(sid, Lg - 3, "hero", f"'WEAR-ing' (S {S(42)} hedge): pupils down {Lg - 3}-{Lg}, glance_down on {Lg} (1.04 -> 1 over 4 f)")
    note(sid, Lt - 4, "hero", f"pupils back up {Lt - 4}-{Lt - 2}; the turn on twos: the quarter drawing (blend .5) {Lt - 2}-{Lt - 1}, smug_to_lens from {Lt}; then DEAD STILL on him {f1 - Lt} f to the cut (no breath, no blink); only the drift and the soft colleagues' sniff move")
    need(sid, "hero close_34R (pupil 0-1) -> glance_down -> smug_to_lens: blend .5 = the quarter-view turn drawing (on twos); colleagues soft_edges (sniff)")

def s10():
    sid = "10"; f0, f1 = fr(sid); L1 = G(45); L2 = G(47)
    a, b, c = st("between_doors_34", "hero", "between the two doors, notebook at the chest"), st("sniff_left", "hero", "left sleeve to the nose; the fly (`cyc` saw = 6 drawings) circles it"), st("sniff_right_frown", "hero", "right sleeve to the nose, frowning; `shimmer` 0-1 = the faint pink shimmer rising")
    hero = [hold(f0, a, shimmer=0.0)] + swap(sid, "hero", L1, a, b, over=0.04, sn=4, why="'CHOOSE': left sleeve") + swap(sid, "hero", L2, b, c, over=0.04, sn=4, why="'SMELL': right sleeve, frown") + \
           chan(sid, "hero", "shimmer", L2, L2 + 20, 0.0, 1.0, "out_cubic", "the pink shimmer rises, 20 f")
    beat(sid, 45, L1, "hero", "swap", "left sleeve to the nose; a fly circles it", "gag", target=b, gag="G6b")
    beat(sid, 47, L2, "hero", "swap", "right sleeve to the nose; a faint pink shimmer rises; he frowns", "gag", target=c, gag="G6b")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[f0 + 18])},
         loops=[breath("hero", f0, f1, 2.5, 135), saw("actor:hero", "cyc", L1, f1, 12, "the fly: 6 drawings on twos")])
    note(sid, L1, "hero", f"'CHOOSE' (S {S(45)}): sniff_left on {L1} (1.04 -> 1 over 4 f); the fly `cyc` saw 12 f from {L1} to the cut; blink {f0 + 18}")
    note(sid, L2, "hero", f"'SMELL' (S {S(47)}): sniff_right_frown on {L2}; `shimmer` 0 -> 1 out_cubic {L2}-{L2 + 20}")
    need(sid, "hero between_doors_34 -> sniff_left -> sniff_right_frown (dy, blink); cyc saw = the fly's 6 drawings (keep circling the left sleeve); shimmer 0-1")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = G(50); Ly = B(53)
    a, b = st("grabbed_both", "hero", "just taken by both arms; `feet` = px the feet slide (negative = toward the left door)"), st("tug_stretched", "hero", "stretched in the tug, notebook under the chin")
    m0, m1 = st("reach_from_door", "fishmonger", ""), st("tug_pull", "fishmonger", "pulling: `cyc` saw = 2 lean drawings")
    s0, s1_ = st("reach_from_door", "assistants", "assistant 1"), st("tug_pull", "assistants", "assistant 1 pulling: `cyc` saw = 2 lean drawings")
    hero = [hold(f0, a, feet=0.0)] + swap(sid, "hero", L, a, b, over=0.05, why="'CHOSE': the tug") + chan(sid, "hero", "feet", L, L + 12, 0.0, -30.0, "out_cubic", "feet slide 30 px") + \
           chan(sid, "hero", "feet", Ly - 12, Ly, -30.0, -48.0, "in_out_cubic", "a second small slide toward the left door") + chan(sid, "hero", "feet", Ly, Ly + 12, -48.0, -30.0, "in_out_cubic", "and back")
    mon = [hold(f0, m0)] + swap(sid, "fishmonger", L, m0, m1, over=0.04)
    asg = [hold(f0, s0)] + swap(sid, "assistants", L, s0, s1_, over=0.04)
    beat(sid, 50, L, "hero", "swap", "THE TUG: both pull, he stretches (three swaps on one frame), feet slide 30 px", "gag", target=b, gag="G6b")
    beat(sid, 53, Ly, "hero", "chan", "a second small slide of his feet toward the left door, then back", "beat", ch="feet", v=-48.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "fishmonger": A(f0, mon), "assistants": A(f0, asg)},
         loops=[breath("hero", f0, L - 4, 2.0, 120), saw("actor:fishmonger", "cyc", L + 8, f1, 40, "the slow 2-drawing pull"), saw("actor:assistants", "cyc", L + 28, f1, 40, "the slow 2-drawing pull, 20 f out of step")])
    note(sid, L, "hero + pullers", f"'CHOSE' (S {S(50)}): all three swap on {L} (hero 1.05 -> 1 over 6 f); feet 0 -> -30 px out_cubic {L}-{L + 12}; the pullers' lean cycles start {L + 8} and {L + 28} (40 f each, out of step)")
    note(sid, Ly - 12, "hero", f"'YOU' (S {S(53)} hedge): feet -30 -> -48 {Ly - 12}-{Ly}, back to -30 {Ly}-{Ly + 12} (in_out)")
    need(sid, "hero grabbed_both -> tug_stretched reads feet (px, the feet only); fishmonger and assistants reach_from_door -> tug_pull read cyc (saw, 2 lean drawings)")

def s12():
    sid = "12"; f0, f1 = fr(sid); L = G(59)
    h = st("landing_slump_34R", "hero", "just landed in the chair (drawn landed: no bounce on the cut)")
    a, b = st("slumped_inward", "complainers", "three grey heads slumped inward"), st("unison_turn", "complainers", "all three heads turned to him in one movement, flat stare")
    com = [hold(f0, a)] + swap(sid, "complainers", L, a, b, over=0.04, sn=4, why="'ROOM': the unison turn")
    beat(sid, 59, L, "complainers", "swap", "the three complainers turn their heads to him in one movement (one swap)", "gag", target=b, gag="G12b")
    tag, Lt = tag_in(sid, "tag_hatfield")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f0 + 48, L + 30]), "complainers": A(f0, com, blinks=[f0 + 30])}, overlays=[tag],
         loops=[breath("hero", f0, f1, 2.5, 135), breath("complainers", f0, L - 4, 1.5, 150), loop("bg:rain", "fall", f0, f1, 1.0, 50, kind="saw", why="rain on the glass")])
    note(sid, f0, "hero", f"lands ON the cut as a drawing; the Director's 6 f shoulder bounce is dropped (user rule: nothing moves in the first 10 f after a cut); breath 2.5 px; blinks {f0 + 48}, {L + 30}")
    note(sid, L, "complainers", f"'ROOM' (S {S(59)} hedge): unison_turn on {L} (1.04 -> 1 over 4 f); then they stare, no breath; blink {f0 + 30} before")
    note(sid, Lt - 10, "tag_hatfield", f"slides in {Lt - 10}-{Lt}")
    need(sid, "hero landing_slump_34R (dy, blink); complainers slumped_inward -> unison_turn (dy, blink); bg rain fall (saw); tag_hatfield slide")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = B(63)
    a, b = st("moan_trio", "complainers", "eye-roller, sigher, doom-scroller, mouths moving; `puff` 0-1 = the sigher's breath puff"), st("phone_show", "complainers", "the doom-scroller turns his phone round (eased 10 f: rotate the phone/arm by blend)")
    h = st("edge_shoulder", "hero", "near-left edge, shoulder and cheek")
    com = [hold(f0, a, puff=0.0)] + ease_to(sid, "complainers", L, a, b, n=10, why="'THREE': the phone turn") + chan(sid, "complainers", "puff", L, L + 20, 0.0, 1.0, "out_cubic", "the sigher's breath puff")
    beat(sid, 63, L, "complainers", "ease", "the doom-scroller turns his phone round to show the others; the sigher's breath puff", "beat", target=b)
    tag, Lt = tag_in(sid, "tag_smr")
    shot(sid, camera=cam(sid, "pull"), actors={"complainers": A(f0, com, mouth=mouth_track(f0, f1)), "hero": A(f0, [hold(f0, h)])}, overlays=[tag],
         loops=[breath("hero", f0, f1, 2.5, 135), loop("bg:rain", "fall", f0, f1, 1.0, 50, kind="saw", why="rain on the glass")])
    note(sid, f0, "complainers", "mouths moving on the voice (`mouth` 'open'/'mid'/'shut' on a 2 f grid: the moaning)")
    note(sid, L - 10, "complainers", f"'THREE' (S {S(63)}): the phone turn {L - 10}-{L} (eased), the puff {L}-{L + 20}")
    note(sid, Lt - 10, "tag_smr", f"slides in {Lt - 10}-{Lt}")
    need(sid, "complainers moan_trio -> phone_show (eased: the phone arm by blend), mouth, puff 0-1; hero edge_shoulder (dy); bg rain; tag_smr slide")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = G(68); Lr = L - 12 + 3; Lb = 1428
    a, b, c = st("table_from_high", "complainers", ""), st("squint_up", "complainers", "all three turned up to the sunbeam, squinting (one 12 f turn: lerp by blend)"), st("blind_tug", "complainers", "the eye-roller tugs the blind down, arms still folded (blend .5 = the middle tug drawing, on twos); `bar` 0-1 = the blind bar dropping through the top band")
    h = st("upright_lap_notebook", "hero", "upright, notebook open on his lap, mustard and bright")
    com = [hold(f0, a, bar=0.0)] + ease_to(sid, "complainers", Lr + 12, a, b, n=12, why="they turn to the light (reaction, 12 f)", kind="react") + steps3(sid, "complainers", Lb, b, c, why="the blind tug, 3 drawings on twos") + \
          chan(sid, "complainers", "bar", Lb - 2, Lb + 4, 0.0, 1.0, "in_cubic", "the blind bar drops")
    light = [dict(f=f0, sun=0.0), dict(f=L - 12, sun=0.0), dict(f=L, ease="in_out_cubic", sun=1.0, why="the SUNBEAM, 12 f"), dict(f=Lb + 2, sun=1.0), dict(f=Lb + 12, ease="in_out_cubic", sun=0.0, why="grey again, 10 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L - 12, L=L, kind="light")); MOVES.append(dict(sid=sid, actor="light", ch="sun", start=Lb + 2, L=Lb + 12, kind="light"))
    beat(sid, 68, L, "light", "light", "the SUNBEAM: a warm gold shaft and bounce on the faces (eased 12 f)", "gag", ch="sun", v=1.0, gag="G7b")
    beat(sid, 68, Lr, "complainers", "reactstart", "all three start to turn up to it, 3 f after the beam starts", "react", target=b, act=L - 12)
    beat(sid, None, Lb, "complainers", "twos", "the eye-roller tugs the blind down (in the pause after 'day.'), the light goes grey (10 f)", "free", target=c)
    shot(sid, camera=cam(sid), actors={"complainers": A(f0, com), "hero": A(f0, [hold(f0, h)], blinks=[f0 + 26])}, light=light, overlays=[tag_carry(sid, "tag_smr")],
         loops=[breath("hero", f0, f1, 2.5, 135), breath("complainers", f0, L - 14, 1.5, 150)])
    note(sid, L - 12, "light", f"'DAY' (S {S(68)}): `sun` 0 -> 1 in_out {L - 12}-{L}")
    note(sid, Lr, "complainers", f"the 12 f turn to the light {Lr}-{Lr + 12} (reaction, eased; starts 3 f after the beam starts, lands 3 f after it is full)")
    note(sid, Lb - 2, "complainers + light", f"the blind tug on twos: middle drawing {Lb - 2}-{Lb - 1}, blind_tug from {Lb} (24 f after the beam: {f1 - Lb + 2} f before the cut is the latest it may start); bar drops {Lb - 2}-{Lb + 4} (in_cubic); `sun` 1 -> 0 {Lb + 2}-{Lb + 12}")
    need(sid, "complainers table_from_high -> squint_up (eased) -> blind_tug (blend .5 = middle tug drawing) reads bar 0-1; hero upright_lap_notebook (dy, blink); st['light']['sun'] 0-1 (fit in linear light); tag_smr static")

PAN_PX = -1512.0     # a 2.4x wide panorama (2592 px): pan_x 0 shows its left end, -1512 its right end (scenelib: pan_x is px of the whole picture)
def s15():
    sid = "15"; f0, f1 = fr(sid); L = G(73); Ls = L + 30
    c = st("slump_row", "complainers", "slump 1, 2, 3 along the panorama; the sigher's `puff` 0-1")
    a, b = st("slump_copy", "hero", "the 4th slump: the sigher's drawing line for line, recoloured, borrowed scarf"), st("slump_copy_sigh", "hero", "the same with a tiny sigh-puff (`puff` 0-1)")
    hero = [hold(f0, a, puff=0.0)] + swap(sid, "hero", Ls, a, b, over=0.0, why="the sigh, in sync with the sigher") + chan(sid, "hero", "puff", Ls, Ls + 20, 0.0, 1.0, "out_cubic", "sigh puff")
    com = [hold(f0, c, puff=0.0)] + chan(sid, "complainers", "puff", Ls, Ls + 20, 0.0, 1.0, "out_cubic", "the sigher's puff, same frames")
    beat(sid, 73, L, "camera", "cam", "THE PAN SETTLES on the 4th slump: him (in_out_cubic from the cut)", "gag", ch="pan_x", v=PAN_PX, gag="G8")
    beat(sid, None, Ls, "hero", "swap", "a tiny sigh-puff from him in sync with the sigher's (30 f after the reveal)", "free", target=b)
    MOVES.append(dict(sid=sid, actor="camera", ch="pan_x", start=f0, L=L, kind="camera-pan"))
    shot(sid, camera=cam(sid, "push", more=lambda f: dict(pan_x=PAN_PX * ioc((f - f0) / float(L - f0)), blur=abs(PAN_PX) * (ioc((f + 1 - f0) / float(L - f0)) - ioc((f - f0) / float(L - f0))))), actors={"complainers": A(f0, com), "hero": A(f0, hero)},
         loops=[breath("complainers", f0, f1, 1.5, 150)])
    note(sid, f0, "camera", f"ONE continuous pan: `pan_x` 0 -> {PAN_PX} px (in_out_cubic, keyed every frame) from the cut to {L} ('FOUR' S {S(73)} + 1), on top of a slow linear push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}; then only the push. Peak speed 33 px a frame at the middle: `blur` = the pan's px a frame (apply a horizontal motion blur of that length, or none under 8)")
    note(sid, Ls, "hero + complainers", f"the sigh swap on {Ls} (no overshoot); both puffs 0 -> 1 out_cubic {Ls}-{Ls + 20}; the rest is still (P8 pause)")
    need(sid, "panorama 2.4x wide (2592 px): st['camera']['pan_x'] 0 .. -1512 px; complainers slump_row (dy, puff); hero slump_copy -> slump_copy_sigh reads puff 0-1; notebook under the mug (ring) drawn with the hero")

# ====================================================================== THE BUILDERS 16-23 (C)
def s16():
    sid = "16"; f0, f1 = fr(sid); L = B(76)
    h = st("stiff_clutch_34L_bench", "hero", "stiff clutch at the bench end, unsure")
    a, b = st("lean_in_bench", "builders", "three builders leaning in (`cyc` saw = slow work cycle)"), st("work_beat", "builders", "the tinkerer's iron sparks, the planner turned to the board; `smoke` 0-1 = the solder curl")
    bld = [hold(f0, a, smoke=0.0)] + swap(sid, "builders", L, a, b, over=0.04, sn=4, why="'THREE': the spark") + chan(sid, "builders", "smoke", L, L + 30, 0.0, 1.0, "out_cubic", "a curl of solder smoke")
    light = [dict(f=f0, spark=0.0), dict(f=L - 1, spark=0.0), dict(f=L, ease="linear", spark=1.0, why="the spark (4 f)"), dict(f=L + 4, ease="in_cubic", spark=0.0)]
    beat(sid, 76, L, "builders", "swap", "a small spark at the tinkerer's iron, a curl of solder smoke; the planner turns to the board", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f1 - 18]), "builders": A(f0, bld)}, light=light,
         loops=[breath("hero", f0, f1, 2.0, 120), saw("actor:builders", "cyc", f0, L - 2, 40, "slow work cycle (2 drawings)"), breath("builders", f0, f1, 2.0, 135)])
    note(sid, L, "builders + light", f"'THREE' (S {S(76)}): work_beat on {L} (1.04 -> 1 over 4 f); `spark` light 0 -> 1 on {L}, out by {L + 4}; smoke {L}-{L + 30}; hero blink {f1 - 18}")
    need(sid, "hero stiff_clutch_34L_bench (dy, blink); builders lean_in_bench (cyc saw, dy) -> work_beat reads smoke 0-1; st['light']['spark'] 0-1 (4 f, on the iron only, never full-frame)")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = G(81); Lr = L + 3
    p = st("sketching_high", "planner", "sketching, seen from above; `slide` 0-1 = hands sliding the notebook back to the hero (same values as the notebook)")
    a, b = st("watching_down", "hero", "looking down from above"), st("brows_up", "hero", "brows up (reaction)")
    nb = st("open_sketching", "notebook", "open; `write` 0-1 = the diagram drawing on; `slide` 0-1 = slid back across to the hero")
    note_k = [hold(f0, nb, write=0.3, slide=0.0), K(L - 12, ease="linear", write=1.0)] + chan(sid, "notebook", "slide", L - 12, L, 0.0, 1.0, "in_out_cubic", "slid back to the hero (12 f)")
    plan = [hold(f0, p, slide=0.0), K(L - 12, slide=0.0), K(L, ease="in_out_cubic", slide=1.0)]
    hero = [hold(f0, a)] + swap(sid, "hero", Lr, a, b, over=0.04, sn=4, why="brows up")
    beat(sid, 81, L, "notebook", "chan", "R4: the planner slides the notebook back across to the hero (12 f)", "gag", ch="slide", v=1.0, gag="G9")
    beat(sid, 81, Lr, "hero", "swap", "the hero's brows go up (3 f after the notebook arrives)", "react", target=b, act=L)
    shot(sid, camera=cam(sid), actors={"planner": A(f0, plan), "hero": A(f0, hero, blinks=[f0 + 16]), "notebook": A(f0, note_k)},
         loops=[breath("planner", f0, f1, 2.0, 135), breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "notebook", f"the diagram is already drawing on at the cut: `write` .3 -> 1 linear {f0}-{L - 12} (slow travel, like a loop)")
    note(sid, L - 12, "planner + notebook", f"'SOME-thing' (S {S(81)}): the slide back {L - 12}-{L} (in_out; hands and notebook keyed with the same values)")
    note(sid, Lr, "hero", f"brows_up on {Lr} (reaction, 1.04 -> 1 over 4 f); blink {f0 + 16}")
    need(sid, "planner sketching_high reads slide 0-1 (with the notebook); hero watching_down -> brows_up (dy, blink); notebook open_sketching reads write 0-1 and slide 0-1")

def s18():
    sid = "18"; f0, f1 = fr(sid)
    h = st("builder_gluing_34L", "hero", "the builder look: hunched gluing, goggles, pencil; `cyc` saw = 2 glue-dab drawings")
    bl = st("lean_in_bench", "builders", "as 16, later light")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f0 + 28]), "builders": A(f0, [hold(f0, bl)])},
         loops=[saw("actor:hero", "cyc", f0, f1, 30, "glue dab: 2 drawings, 15 f each"), breath("hero", f0, f1, 2.0, 120), breath("builders", f0, f1, 2.0, 135)])
    note(sid, f0, "all", f"no beat (the cut on 'And one day' is the time jump): glue dab `cyc` 30 f, breathing, one blink {f0 + 28}")
    need(sid, "hero builder_gluing_34L (cyc saw: 2 dab drawings, dy, blink); builders lean_in_bench (dy)")

def s19():
    sid = "19"; f0, f1 = fr(sid); Le = f0 + 18; Lu = B(87); Ld = G(88); Lt = G(89)
    a, b = st("close_34R_builder", "hero", "close three-quarter right, builder look; `pupil`: 0 ahead, -1 down to the glue gun, +1 up to the goggles"), st("eyes_down_up", "hero", "eyes on his own glue gun, then up to the goggles (eased: the eyes by `pupil`)")
    c, d = st("doubletake_lens", "hero", "DOUBLE-TAKE to the lens: round eyes (the only round eyes; no blink)"), st("shrug_smile_glue", "hero", "a shrug and a small smile, back to gluing, eyes off the lens")
    hero = [hold(f0, a, pupil=0.0)] + chan(sid, "hero", "pupil", Le - 3, Le, 0.0, -1.0, "in_out_cubic", "dots lead 3 f") + swap(sid, "hero", Le, a, b, over=0.0, why="eyes down to the glue gun") + \
           chan(sid, "hero", "pupil", Lu - 6, Lu, -1.0, 1.0, "in_out_cubic", "your-SELF: up to the goggles on his brow") + windup(Ld, 6, 4.0, "the double-take sinks first") + \
           swap(sid, "hero", Ld, b, c, over=0.06, why="'BUILD-ing': the DOUBLE-TAKE") + [K(Ld - 1, pupil=1.0), K(Ld, ease="linear", pupil=0.0)] + swap(sid, "hero", Lt, c, d, over=0.04, why="'TOO': shrug and smile")
    beat(sid, 87, Lu, "hero", "chan", "the eyes slide up to the goggles on his brow", "beat", ch="pupil", v=1.0)
    beat(sid, 88, Ld, "hero", "swap", "THE DOUBLE-TAKE to the lens: round eyes (2 f, 6 f wind-up, 1.06 settle)", "gag", target=c, gag="G9")
    beat(sid, 89, Lt, "hero", "swap", "a shrug and a small smile, back to gluing", "gag", target=d, gag="G9")
    tag, Ltg = tag_in(sid, "tag_nanda")
    shot(sid, camera=cam(sid, "push"), actors={"hero": A(f0, hero, blinks=[Lt + 30])}, overlays=[tag],
         loops=[breath("hero", f0, Le - 6, 2.0, 120), breath("hero", Lt + 8, f1, 2.5, 135)])
    note(sid, f0, "camera", f"the Director's lock gives way to the lead's drift: a slow linear push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    note(sid, Le - 3, "hero", f"the eyes: pupils down {Le - 3}-{Le} (cut + 15 .. 18: 'yourself' starts in the first 15 f), eyes_down_up from {Le}; up to the goggles {Lu - 6}-{Lu} ('your-SELF' S {S(87)})")
    note(sid, Ld - 7, "hero", f"'BUILD-ing' (S {S(88)}): wind-up {Ld - 7}-{Ld - 1} (dy +4), DOUBLE-TAKE on {Ld} (1.06 -> 1 over 6 f), held {Lt - Ld} f; no blink, no breath through it")
    note(sid, Lt, "hero", f"'TOO' (S {S(89)}): shrug_smile_glue on {Lt}; breath from {Lt + 8}; one blink {Lt + 30}")
    note(sid, Ltg - 10, "tag_nanda", f"slides in {Ltg - 10}-{Ltg}")
    need(sid, "hero close_34R_builder (pupil -1..1) -> eyes_down_up -> doubletake_lens -> shrug_smile_glue (dy, blink); tag_nanda slide")

def s20():
    sid = "20"; f0, f1 = fr(sid); L = G(95)
    a, b = st("explaining_34R", "hero", "explaining to the maker, mouth on the voice"), st("gesture_copy", "hero", "his hand in the planner's exact gesture")
    p0, p1 = st("at_board", "planner", "at the board, explaining"), st("gesture", "planner", "the gesture (the mirror pair)")
    hero = [hold(f0, a)] + swap(sid, "hero", L, a, b, over=0.04, why="'TALK': the copied gesture")
    plan = [hold(f0, p0)] + swap(sid, "planner", L, p0, p1, over=0.04, why="'TALK': the gesture")
    beat(sid, 95, L, "hero", "swap", "the hero's hand lands in the planner's exact gesture on the same frame as the planner's", "gag", target=b, gag="G11b")
    tag, Lt = tag_in(sid, "tag_mas")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, mouth=mouth_track(f0, f1), blinks=[f0 + 20]), "planner": A(f0, plan, mouth=mouth_track(f0 + 4, f1, shapes=("mid", "open")))}, overlays=[tag],
         loops=[breath("hero", f0, f1, 2.0, 120), breath("planner", f0, f1, 2.0, 135)])
    note(sid, f0, "hero + planner", "mouths on the voice ('open'/'mid'/'shut', 2 f grid; the planner 4 f behind and starting on 'mid')")
    note(sid, L, "hero + planner", f"'TALK' (S {S(95)}): both gestures on {L} (1.04 -> 1 over 6 f)")
    note(sid, Lt - 10, "tag_mas", f"slides in {Lt - 10}-{Lt}; static over 21 and 22 (the one tag over 30.0-34.3 s)")
    need(sid, "hero explaining_34R -> gesture_copy (mouth, dy, blink); planner at_board -> gesture (mouth, dy); tag_mas slide")

def s21():
    sid = "21"; f0, f1 = fr(sid); L = B(98)
    a, b = st("sleeve_fold1", "hero", "first fold (high)"), st("sleeve_fold2", "hero", "second fold")
    t0, t1 = st("sleeve_fold1", "tinkerer", "first fold (high)"), st("sleeve_fold2", "tinkerer", "second fold")
    hero = [hold(f0, a)] + swap(sid, "hero", L, a, b, over=0.04, sn=4)
    tink = [hold(f0, t0)] + swap(sid, "tinkerer", L, t0, t1, over=0.04, sn=4)
    beat(sid, 98, L, "hero", "swap", "both second folds land together (two swaps)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "tinkerer": A(f0, tink, blinks=[L + 22])}, overlays=[tag_carry(sid, "tag_mas")],
         loops=[breath("hero", f0, f1, 2.0, 120), breath("tinkerer", f0, f1, 2.0, 135)])
    note(sid, L, "hero + tinkerer", f"'WORK' (S {S(98)} hedge): both folds on {L} (1.04 -> 1 over 4 f); tinkerer blink {L + 22}")
    need(sid, "hero and tinkerer sleeve_fold1 -> sleeve_fold2 (dy, blink); tag_mas static")

def s22():
    sid = "22"; f0, f1 = fr(sid); Lm = B(101); Lp = B(103); Lw = Lp + 22
    a, b, c = st("look_up_board", "hero", "looking up at the board (low)"), st("marker_up", "hero", "the marker raised to the board; `circle` 0-1 = the big circle drawing on round his box"), st("eyes_widen", "hero", "eyes widen softly (eased 8 f)")
    hero = [hold(f0, a, circle=0.0)] + swap(sid, "hero", Lm, a, b, over=0.04, why="'be-LIEVE': the marker goes up") + chan(sid, "hero", "circle", Lp, Lp + 14, 0.0, 1.0, "in_out_cubic", "the circle draws on, 14 f") + \
           ease_to(sid, "hero", Lw, b, c, n=8, why="his eyes widen softly", kind="react")
    beat(sid, 101, Lm, "hero", "swap", "he raises the marker to the board", "beat", target=b)
    beat(sid, 103, Lp + 14, "hero", "chan", "the big circle draws on round his own box (write-on 14 f from 'POS-sible')", "free", ch="circle", v=1.0)
    shot(sid, camera=cam(sid, more=lambda f: dict(pan_y=40.0 * (f - f0) / (f1 - 1 - f0))), actors={"hero": A(f0, hero, blinks=[f0 + 60])}, overlays=[tag_carry(sid, "tag_mas")],
         loops=[breath("hero", f0, f1, 2.5, 135)])
    note(sid, f0, "camera", f"slow push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} with a tilt up: `pan_y` 0 -> +40 px linear (the picture slides down)")
    note(sid, Lm, "hero", f"'be-LIEVE' (S {S(101)}): marker_up on {Lm} (1.04 -> 1 over 6 f); blink {f0 + 60}")
    note(sid, Lp, "hero", f"'POS-sible' (S {S(103)}): `circle` 0 -> 1 in_out {Lp}-{Lp + 14}; eyes_widen eased {Lw - 8}-{Lw}; held {f1 - Lw} f")
    need(sid, "hero look_up_board -> marker_up (reads circle 0-1 = the write-on along its path) -> eyes_widen (eased: lids by blend), dy, blink; camera pan_y; tag_mas static")

def s23():
    sid = "23"; f0, f1 = fr(sid); Lp = B(105); Lh = G(106)
    h0, h1 = st("top_working", "hero", "from above, working"), st("chin_rub_copy", "hero", "rubs his chin the same way, not looking")
    p0, p1 = st("top_working", "planner", "from above, working"), st("chin_rub", "planner", "rubs his chin with a ball hand")
    bl = st("top_working", "builders", "tinkerer and maker from above, working (`cyc` saw)")
    plan = [hold(f0, p0)] + swap(sid, "planner", Lp, p0, p1, over=0.04, sn=4, why="'FOR-ces': the chin rub")
    hero = [hold(f0, h0)] + swap(sid, "hero", Lh, h0, h1, over=0.04, sn=4, why="'YOU': the copy")
    beat(sid, 105, Lp, "planner", "swap", "the planner rubs his chin with a ball hand", "beat", target=p1)
    beat(sid, 106, Lh, "hero", "swap", "the hero, not looking, rubs his chin the same way (17 f later)", "gag", target=h1, gag="G13b")
    tag, Lt = tag_in(sid, "tag_chartrand")
    shot(sid, camera=cam(sid, more=lambda f: dict(rot=2.0 * (f - f0) / (f1 - 1 - f0))), actors={"hero": A(f0, hero), "planner": A(f0, plan), "builders": A(f0, [hold(f0, bl)])}, overlays=[tag],
         loops=[saw("actor:builders", "cyc", f0, f1, 40, "slow work cycle"), breath("hero", f0, f1, 2.0, 120), breath("planner", f0, f1, 2.0, 135)])
    note(sid, f0, "camera", f"slow push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} with a 2 deg turn (`rot` 0 -> 2 linear: bake the turn, scenelib.rk)")
    note(sid, Lp, "planner", f"'FOR-ces' (S {S(105)}): chin_rub on {Lp}; hero's copy on {Lh} ('YOU' S {S(106)} + 1): only 17 f apart on the measured vowels (the Director had 25 on word starts)")
    note(sid, Lt - 10, "tag_chartrand", f"slides in {Lt - 10}-{Lt}")
    need(sid, "hero top_working -> chin_rub_copy; planner top_working -> chin_rub; builders top_working (cyc); camera rot (deg); tag_chartrand slide")

# ====================================================================== THE PAYOFF 24 (A)
def s24():
    sid = "24"; f0, f1 = fr(sid); L = G(109); Ls = L + 15; Lm = 2376; calm = Lm + 1 + 4
    a, b, c = st("cover_up_34L", "hero", "the notebook closed, cover to us (all the marks)"), st("cover_sniff", "hero", "sniffs the cover himself, eyes shut, chin up: nothing"), st("shrug_smile", "hero", "the shrug from 4 and a small warm smile")
    t0, t1 = st("lean_in_sniff", "tinkerer", "leaning in to the cover"), st("nosepinch", "tinkerer", "pinches her nose (mum's drawing, mirrored), lids shut")
    tink = [hold(f0, t0)] + windup(L, 6, -3.0, "the sniff in: chin up") + swap(sid, "tinkerer", L, t0, t1, over=0.06, why="'STICKS': THE PAYOFF pinch")
    hero = [hold(f0, a)] + swap(sid, "hero", Ls, a, b, over=0.04, sn=4, why="his own sniff: nothing") + swap(sid, "hero", Lm, b, c, over=0.05, sn=4, why="the shrug-smile, settled by %d" % calm)
    beat(sid, 109, L, "tinkerer", "swap", "THE PAYOFF: the tinkerer sniffs the cover once and pinches her nose (6 f wind-up; loops frozen 20 f before)", "gag", target=t1, gag="G10")
    beat(sid, None, Ls, "hero", "swap", "the hero sniffs the cover himself: nothing (15 f after the pinch)", "free", target=b)
    beat(sid, None, Lm, "hero", "swap", f"the shrug-smile, settled by {calm}: {f1 - calm} f of calm to the cut (the voice's 1.2 s beat)", "free", target=c)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[calm + 28]), "tinkerer": A(f0, tink)}, overlays=[tag_carry(sid, "tag_chartrand")],
         loops=[breath("hero", f0, L - 20, 2.5, 135), breath("tinkerer", f0, L - 20, 2.0, 135), breath("hero", calm, f1, 2.5, 135),
                loop("light", "lamp", calm, f1, 0.03, 47, why="the lamp's soft flicker, calm part only")])
    note(sid, f0, "all", f"OPEN on the cover held up to us; both breathe until {L - 20}, then the FREEZE (20 f, only the camera drift) before the payoff")
    note(sid, L - 7, "tinkerer", f"'STICKS' (S {S(109)}): the sniff in {L - 7}-{L - 1} (dy -3, out_cubic), the PINCH on {L} (1.06 -> 1 over 6 f), then held (lids shut: no blink)")
    note(sid, Ls, "hero", f"cover_sniff on {Ls} (1.04 -> 1 over 4 f), held {Lm - Ls} f; shrug_smile on {Lm} (1.05 -> 1 over 4 f), at rest from {calm}")
    note(sid, calm, "hero + light", f"CALM {calm}-{f1 - 1} ({f1 - calm} f, the voice's 1.2 s beat): breath 2.5 px, one blink {calm + 28}, the lamp flicker +-0.03; the cut to the quiet zone on {f1}")
    need(sid, "hero cover_up_34L -> cover_sniff -> shrug_smile (dy, blink); tinkerer lean_in_sniff -> nosepinch (dy); st['light']['lamp'] flicker; tag_chartrand static")

# ====================================================================== QUIET: THE SINCERE CLOSE 25-31 (C)
def s25():
    sid = "25"; f0, f1 = fr(sid); L = B(113)
    a, b = st("profile_bench_dusk", "hero", "profile at the bench holding the closed notebook"), st("lay_down", "hero", "lays it flat on the bench, both ball hands on it (eased 12 f: lerp the arms by blend)")
    hero = [hold(f0, a)] + ease_to(sid, "hero", L, a, b, n=12, why="'PLAN': he lays the notebook down")
    light = [dict(f=f0, dusk=0.0), dict(f=f1 - 1, ease="linear", dusk=0.02, why="the window light deepens 2 % over the shot")]
    beat(sid, 113, L, "hero", "ease", "he lays the notebook down flat on the bench (quiet, eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[f0 + 18])}, light=light, loops=[breath("hero", f0, f1, 2.5, 150)])
    note(sid, f0, "hero", f"QUIET. Breath 2.5 px / 150 f; one blink {f0 + 18}; light `dusk` 0 -> .02 linear")
    note(sid, L - 12, "hero", f"'PLAN' (S {S(113)}): lay_down eased {L - 12}-{L} (no overshoot)")
    need(sid, "hero profile_bench_dusk -> lay_down (eased), dy, blink; st['light']['dusk'] 0-.02")

def s26():
    sid = "26"; f0, f1 = fr(sid)
    h = st("top_face_down", "hero", "his face above, looking down at the cover")
    nb = st("cover_all_marks_top", "notebook", "the cover top-down with every mark, under his ball hands")
    light = [dict(f=f0, warm=0.0), dict(f=f1 - 1, ease="linear", warm=0.01, why="the light rakes 1 % warmer")]
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f0 + 30]), "notebook": A(f0, [hold(f0, nb)])}, light=light, loops=[breath("hero", f0, f1, 2.0, 150)])
    note(sid, f0, "all", f"QUIET. No beat: the push, breath 2 px, one blink {f0 + 30}; `warm` 0 -> .01")
    need(sid, "hero top_face_down (dy, blink); notebook cover_all_marks_top static; st['light']['warm'] 0-.01")

def s27():
    sid = "27"; f0, f1 = fr(sid); Lp = f0 + 15; L = Lp + 11
    a, b = st("look_up_34R", "hero", "looking up; `pupil` 0-1 = eyes toward them"), st("turn_to_them", "hero", "head turned to the people beside him (eased 10 f)")
    bl = st("dusk_working", "builders", "planner and tinkerer working at dusk")
    hero = [hold(f0, a, pupil=0.0)] + chan(sid, "hero", "pupil", Lp, Lp + 4, 0.0, 1.0, "in_out_cubic", "eyes first") + ease_to(sid, "hero", L, a, b, n=10, why="'WHO'S': he turns his head to them")
    beat(sid, 120, L - 5, "hero", "half", "he turns his head to them (eased 10 f from cut + 16; mid of the turn on the vowel)", "free", target=b)
    USED.add(120)
    reveal = lambda f: 0.05 * (1 - ioc((f - f0) / float(f1 - 31 - f0))) if f < f1 - 31 else 0.0
    shot(sid, camera=cam(sid, "pull", extra=reveal, cx_to=SHOT[sid]["camera"]["about"][0] + 40), actors={"hero": A(f0, hero, blinks=[L + 30]), "builders": A(f0, [hold(f0, bl)], blinks=[f0 + 50])},
         loops=[breath("hero", f0, f1, 2.5, 150), breath("builders", f0, f1, 2.0, 135), saw("actor:builders", "cyc", f0, f1, 60, "slow work cycle")])
    note(sid, f0, "camera", f"QUIET. The reveal pull: linear drift plus +0.05 in_out that ends {f1 - 31} (30 f of drift alone before the cut); `cx` slides +40 px (pull back and right); {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    note(sid, Lp, "hero", f"'WHO'S' (S {S(120)}) is 20 f after the cut: eyes first {Lp}-{Lp + 4}, the head eases {L - 10}-{L} (mid {L - 5} = S); blink {L + 30}")
    need(sid, "hero look_up_34R (pupil) -> turn_to_them (eased: lerp the head by blend), dy, blink; builders dusk_working (cyc, dy, blink)")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = B(127)
    h = st("high_face_down", "hero", "face from above, dusk"); p = st("high_face_down", "planner", "face from above, dusk")
    a, b = st("spread_all_rooms", "notebook", "every room in its pages"), st("spread_writing", "notebook", "three ball hands adding lines to the newest page; `write` 0-1 = the lines growing")
    nb = [hold(f0, a, write=0.0)] + ease_to(sid, "notebook", L, a, b, n=12, why="'WRI-ting': the three pencils come down to the page") + chan(sid, "notebook", "write", L, L + 36, 0.0, 1.0, "linear", "lines write on (steady)")
    light = [dict(f=f0, lamp=0.0), dict(f=f1 - 1, ease="linear", lamp=0.05, why="the lamp warms the page edges")]
    beat(sid, 127, L, "notebook", "ease", "R5 (sincere): the three pencils add lines to the newest page together", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, h)], blinks=[f0 + 20]), "planner": A(f0, [hold(f0, p)], blinks=[f1 - 20]), "notebook": A(f0, nb)}, light=light,
         loops=[breath("hero", f0, f1, 2.0, 150), breath("planner", f0, f1, 2.0, 135)])
    note(sid, L - 12, "notebook", f"QUIET. 'WRI-ting' (S {S(127)}): spread_writing eased {L - 12}-{L}; `write` 0 -> 1 linear {L}-{L + 36}; lamp 0 -> .05; blinks hero {f0 + 20}, planner {f1 - 20}")
    need(sid, "hero and planner high_face_down (dy, blink); notebook spread_all_rooms -> spread_writing (eased) reads write 0-1; st['light']['lamp'] 0-.05")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = B(133); Ls = L + 6
    t = st("ots_guide", "tinkerer", "over the shoulder, guiding his ball hand on the iron")
    a, b = st("solder_learn", "hero", "at the iron, lit from below"), st("gets_it_smile", "hero", "his small smile (eased 12 f)")
    hero = [hold(f0, a)] + ease_to(sid, "hero", Ls, a, b, n=12, why="his small smile as the glow lights his face", kind="react")
    light = [dict(f=f0, glow=0.0), dict(f=L - 12, glow=0.0), dict(f=L, ease="in_out_cubic", glow=1.0, why="the solder glow brightens, 12 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="glow", start=L - 12, L=L, kind="light"))
    beat(sid, 133, L, "light", "light", "the solder glow brightens and lights his face (eased 12 f)", "beat", ch="glow", v=1.0)
    shot(sid, camera=cam(sid), actors={"tinkerer": A(f0, [hold(f0, t)]), "hero": A(f0, hero, blinks=[f0 + 22, Ls + 34])}, light=light,
         loops=[breath("hero", f0, f1, 2.0, 135), breath("tinkerer", f0, f1, 2.0, 150), loop("bg:smoke", "rise", f0, f1, 1.0, 70, kind="saw", why="solder smoke rises")])
    note(sid, L - 12, "light + hero", f"QUIET. 'TEACH' (S {S(133)}): `glow` 0 -> 1 in_out {L - 12}-{L}; the smile eases {Ls - 12}-{Ls}; blinks {f0 + 22}, {Ls + 34}")
    need(sid, "tinkerer ots_guide (dy); hero solder_learn -> gets_it_smile (eased), dy, blink; st['light']['glow'] 0-1; bg smoke rise (saw)")

def s30():
    sid = "30"; f0, f1 = fr(sid); L = B(141) + 1
    a, b = st("door_look_out", "hero", "holding the warm door, looking out; `pupil` 0-1 = eyes back toward the workshop"), st("turn_back_in", "hero", "head turned back toward the warm workshop, calm (eased 12 f)")
    hero = [hold(f0, a, pupil=0.0)] + chan(sid, "hero", "pupil", L - 15, L - 11, 0.0, 1.0, "in_out_cubic", "eyes first") + ease_to(sid, "hero", L, a, b, n=12, why="'COM-pany': he turns back in")
    beat(sid, 141, L, "hero", "ease", "he turns his head back toward the warm workshop (eyes first), calm (eased 12 f, lands on the vowel)", "free", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[f0 + 22, L + 30])}, loops=[breath("hero", f0, f1, 2.5, 150)])
    note(sid, L - 15, "hero", f"QUIET. 'COM-pany' (S {S(141)}): eyes {L - 15}-{L - 11}, the head eases {L - 12}-{L}; blinks {f0 + 22}, {L + 30}; the far cafe figures never move")
    need(sid, "hero door_look_out (pupil) -> turn_back_in (eased), dy, blink")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(146)
    a, b = st("statue_clutch_34R_low", "newcomer", "frame 1's clutch, mirrored"), st("reach_pencil", "newcomer", "one ball hand leaves the notebook toward the pencil (eased 12 f, sincere)")
    h = st("offer_pencil_lean", "hero", "leaning on the bench, offering the pencil")
    new = [hold(f0, a)] + ease_to(sid, "newcomer", L, a, b, n=12, why="'TURN': she reaches for the pencil")
    beat(sid, 146, L, "newcomer", "ease", "one of her ball hands leaves the notebook and reaches toward the pencil (eased 12 f, no snap)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"newcomer": A(f0, new, blinks=[L + 24]), "hero": A(f0, [hold(f0, h)], blinks=[f0 + 28, f1 - 30])},
         loops=[breath("newcomer", f0, f1, 2.0, 150), breath("hero", f0, f1, 2.5, 150)])
    note(sid, f0, "all", f"QUIET. Both breathe; hero blinks {f0 + 28}, {f1 - 30}; the newcomer is stiff, but alive (breath 2 px)")
    note(sid, L - 12, "newcomer", f"'TURN' (S {S(146)}): reach_pencil eased {L - 12}-{L}; her blink {L + 24}; the shot runs to the card at {f1} (hard cut)")
    need(sid, "newcomer statue_clutch_34R_low -> reach_pencil (eased), dy, blink; hero offer_pencil_lean (dy, blink)")

FUNCS = [globals()["s%d" % k] for k in range(1, 32)]
for fn in FUNCS: fn()

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-10",
            rules="every change keyed drawing -> drawing_b with blend 0 -> 1 (blend >= .5 = drawing B on screen); swaps 2 f with .5 on the landing frame and a "
                  "blend settle 1.04-1.06 -> 1 over 4-6 f; eased moves in_out 8-14 f where the notes say 'eased' (lerp by blend); jokes S+1 on the stressed vowel, "
                  "other beats S-1; the payoff (24) on 'sticks' S+1, settled to the calm smile by 2381; quiet 2441-3188: eased only, no overshoot, no gag; linear camera "
                  "drift >= 0.5 px a frame on every shot; breath 2-3 px / 120-150 f; blinks 3 f; no size keys, no shake, hard cuts; end = the standard card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
