"""Choreographer: old_mountain FULL video (shotlist_full.json full-v1, 60 story shots + end card, frames 0-6120, end card from 5935), 2026-12-11.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json and swaps_full.txt; checks every
landing through build/timeline.py and evaluates the timeline on every frame 0-6120 (check_full.py, exec'd at the end).

Started from video/dog_farmer/work/choreo/make_beats_full.py (helpers copied unchanged). Method for THIS video (lead, 2026-12-11):
  * Every change is keyed drawing = A, drawing_b = B, blend 0 -> 1. blend >= .5 means drawing B is on screen (a SWAP); where a row says
    "eased", the Artist lerps the drawing's parameters by blend (lids, pupils, head yaw, arms, beads) or cross-fades.
  * SWAPS (gag stretches 1-4, 21-23, 31-46): 2 f ramp, blend .5 ON the landing frame L, overshoot 1.03-1.05 settling to 1 over 4-6 f.
    G3 (21-23) is deadpan: no overshoot, no blink, eyes on the ceiling, only the hand, the beads and the light move.
  * QUIET (lead): Q1 'and when he sat up' 429 to 'Three years' 1963 (shots 5-20); Q2 'And every day he got weaker' 2348 to 'If falling once'
    3010 (24-30); Q3 'He lived a long, happy life' 4414 to the card (47-60): eased moves only (in_out 10-24 f), no overshoot, no wind-up, no swaps.
  * Landing: jokes L = S + 1 (S = onset of the STRESSED VOWEL read by hand on two bands of the voice, table OV); other beats L = S - 1 (eased
    moves ARRIVE there; light ramps START there); reactions 2-4 f after the act. Nothing starts in the first 15 f after a cut or the last 24 f
    before the next one, except the rows in EXEMPT (in motion across the cut, or the lead's word).
  * One camera jolt: shot 4, he lands flat on 'flat' (S 331): 12 px down, 8 f, peak 1 f after the slap (REFERENCE_MOTION_RULES 6; CHOREOGRAPHER 22). No size keys.
  * Rolls and falls travel on paths keyed EVERY frame: `path` 0-1 along the Artist's drawn path and `roll` degrees about the body's long axis
    (shots 2, 3, 4, 40, 41, 42-44, 46), the jupan's fall in 4 and the quilt's flight in 37 as t^2 / uniform-t parabolas.
  * Latch (dog_farmer lesson): every swap holds on every frame after its landing; the checker runs shotutil.pop_scan on every actor.
  * Life: every shot's camera drifts linearly at >= 0.52 px a frame (mean displacement over the whole frame), locked shots included (the
    top-down lock 4, 21-23, 45, 53, 58 opens on one identical framing at 1.02; the montage 42-44 on one; the tiers 31-33 step in by cut);
    breathing 2-3 px over 120-150 f (frail in bed: 2 px / 150 f); blinks 3 f shut, never on a shocked, staring, deadpan or shut-eyed face.
"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
LO = np.load(os.path.join(HERE, "lo60.npy"))
END = 5935; TOTAL = 6121
QUIET_SHOTS = {str(k) for k in list(range(5, 21)) + list(range(24, 31)) + list(range(47, 61))}
QUIET_RANGES = [(429, 1963), (2348, 3010), (4414, END)]
G3_SHOTS = {"21", "22", "23"}

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read by hand on lo60.npy (150-900 Hz)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = no clear edge.
OV = {
    4: (61, "TRIPPED: t burst 53-54, r 55-60, i 61"),
    12: (209, "GRAS-sy: g 205-208, a 209"),
    16: (331, "FLAT: f 316-330, a 331 (lead: vowel 330)"),
    19: (369, "BACK: b 368, a 369"),
    24: (466, "UP: hedge: 'sat up' voiced; t dip 465, u 466 (loudest onset 466.5)"),
    28: (562, "WHITE: w 553-561, ai 562 (lead/Editor 561)"),
    38: (794, "HILL: h 788-793, i 794"),
    47: (983, "THREE: th 966-977, r 978-982, ee 983 (Editor 964 is the end of 'only')"),
    51: (1045, "LIVE: l 1044, i 1045"),
    55: (1178, "SHA-king: sh 1164-1176, ei 1178"),
    59: (1278, "BED: b closure 1275-1276, burst 1277, e 1278"),
    62: (1342, "DID-n't: d 1340-1341, i 1342"),
    70: (1536, "TALK-ing: t burst 1529, aspiration 1530-1535, aw 1536"),
    73: (1643, "BEG-ged: b 1642, e 1643"),
    76: (1739, "WORKED: hedge: 'nothing worked' voiced; w 1729-1738, or 1739 (loudest onset)"),
    81: (1869, "THERE: th 1864-1868, ea 1869"),
    82: (1906, "COUNT-ing: k 1900-1903 (burst 1902), ou 1906 (the word starts on the cut 1899)"),
    83: (1975, "THREE: th 1964-1968, r 1969-1974, ee 1975 (lead/Editor 1963 = the word start = the cut)"),
    88: (2120, "e-LEV-en: hedge: voiced from 'and'; l dip 2117, e 2120 (nucleus 2122.5) (lead 2113 = the word start)"),
    93: (2270, "TEN: t burst 2266, aspiration 2267-2269, e 2270 (lead 2265 = the word start)"),
    96: (2388, "DAY: d closure 2383-2386, burst 2387, ei 2388"),
    103: (2581, "BOY: b closure 2578-2580, oi 2581"),
    109: (2649, "VIS-it: v 2647-2648, i 2649"),
    113: (2733, "RULE: hedge: 'the rule' voiced flat; u put at 2733 (onset 2732.5)"),
    124: (2950, "QUES-tion: k 2945, w 2946-2949, e 2950"),
    127: (3039, "ONCE: w 3037-3038, o 3039 (lead 3039)"),
    130: (3109, "THREE: th 3096-3108, ee 3109 (the cut 3097 is on the word)"),
    131: (3118, "YEARS: y 3116-3117, ea 3118"),
    132: (3181, "HOW: h 3177-3180, ow 3181 (the cut 3176 is on the word)"),
    136: (3218, "GET: g closure 3213-3215, burst 3216, e 3218"),
    140: (3264, "TWICE: t burst 3257, w 3258-3263, ai 3264 (lead/Editor 3263)"),
    144: (3394, "EYES: z of 'man's' to 3388, glottal dip 3391-3392, ai 3394"),
    146: (3437, "WIDE: w 3430-3436, ai 3437 (lead/Editor 3436; the Director's cut 3430 is the word start)"),
    151: (3542, "BLAN-ket: b 3541, a 3542"),
    157: (3654, "HILL: h 3649-3653, i 3654"),
    161: (3741, "FALL: f 3729-3740, aw 3741"),
    169: (3904, "BOT-tom: b closure 3901-3902, burst 3903, o 3904"),
    172: (3979, "UP: k of 'back' 3978, u 3979"),
    174: (4038, "a-GAIN: a 4026-4031, g closure 4032-4036, burst 4037, ai 4038 (lead 4026 = the word start)"),
    175: (4086, "a-GAIN: a 4074-4077, g closure 4078-4083, burst 4084-4085, ai 4086 (lead 4072 = the word start = the cut)"),
    177: (4139, "a-GAIN: a 4126-4129, g closure 4130-4136, burst 4137-4138, ai 4139 (lead 4125 = the word start = the cut)"),
    179: (4188, "a-GAIN: a 4173-4176, g closure 4177-4185, burst 4186-4187, ai 4188 (lead 4172 = the word start)"),
    180: (4224, "LAUGH-ing: l 4223, au 4224 (the cut 4222 is on the word)"),
    181: (4249, "LOU-der: l 4247-4248, ou 4249"),
    183: (4317, "TIME: t closure 4311-4313, burst 4314, ai 4317"),
    188: (4492, "HAP-py: h 4480-4491 (long breathy h), a 4492"),
    192: (4603, "NEV-er: hedge: 'hill never' voiced; n to 4602, e 4603"),
    193: (4625, "CHANGED: ch 4618-4624, ei 4625"),
    198: (4730, "READ: hedge: 'he read' voiced; r to 4729, ee 4730 (loudest nucleus 4731.5)"),
    206: (4908, "CRUSH: k 4896-4900, r 4901-4907, u 4908"),
    211: (5017, "a-NOTH-er: hedge: voiced from 'free'; n 5013-5016, o 5017 (nucleus 5019.5)"),
    215: (5123, "MAKES: m 5120-5122, ei 5123"),
    219: (5204, "AND: a 5203-5204 (the Director's word)"),
    224: (5311, "MOR-ning: hedge: 'every morning' voiced flat; m to 5310, or 5311"),
    230: (5453, "ca-REER: k 5445-5446, aspiration 5447-5450, a 5451, r, ee put at 5453 (nucleus 5452)"),
    234: (5531, "BUS-iness: b 5529-5530, i 5531"),
    238: (5629, "LIE: l 5627-5628, ai 5629"),
    242: (5696, "COUNT-ing: k 5691-5693, ou 5696"),
    245: (5780, "UP: k of 'back' 5778, u 5780"),
    249: (5850, "RULE: hedge: 'the rule' voiced flat; u put at 5850 (onset 5854 of the loudest nucleus)"),
    250: (5870, "a-GAIN: a 5861-5866, g 5867-5869, ai 5870 (lead 5861 = the word start)"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i): return s_(i) + 1          # a joke lands 1 f after the stressed vowel
def B(i): return s_(i) - 1          # any other beat lands (or an eased move arrives) 1 f early

# ---------------------------------------------------------------- drawings: id -> (shot, actor, what, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = set()
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []:
        d = a.get("drawing"); DIRECTOR_IDS.update(d if isinstance(d, list) else [d])
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []:
            d = x.get("drawing"); DIRECTOR_IDS.update(d if isinstance(d, list) else [d])
def st(i, who, what=""):
    for x in (i if isinstance(i, list) else [i]):
        STATES.setdefault((CUR["sid"], who, x), dict(shot=CUR["sid"], who=who, id=x, what=what, add=x not in DIRECTOR_IDS))
    return i

SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend", "pupil", "arc", "tail", "puff", "drop", "roll", "skid", "slide", "thump", "push", "chew",
      "stir", "scroll", "wag", "down", "exit", "enter", "curl", "fall", "tie", "rise", "steam", "lift"]
def A(f0, keys, blinks=(), mouth=None):
    a = dict(on=1, on_from=f0, smooth=list(SM), keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=int(b), frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    return a
def K(f, ease=None, why=None, **ch):
    d = dict(f=int(f))
    for k, v in ch.items(): d[k.replace("__", ".")] = v
    if ease: d["ease"] = ease
    if why: d["why"] = why
    return d
def hold(f, a, cycle_on=None, **extra):
    """the drawing on from the cut; a list = a drawing cycle (one every cycle_on f), drawing_b = its first drawing (blend 0)"""
    d = dict(f=int(f), drawing=a, drawing_b=a[0] if isinstance(a, list) else a, blend=0.0)
    if cycle_on: d["cycle_on"] = int(cycle_on)
    d.update({k.replace("__", "."): v for k, v in extra.items()}); return d

CHANGES, BEATS, MOVES = [], [], []
def quiet_shot(sid): return sid in QUIET_SHOTS
def swap(sid, actor, L, a, b, over=0.05, sn=6, why="", kind="swap"):
    """2 f drawing swap: blend 0 on L-1, .5 on L (B on screen from L), 1 + over on L+1, settles to 1 by L+1+sn. a None = keep the drawing
    (or the running drawing cycle) that is on screen."""
    assert not quiet_shot(sid), f"swap in quiet shot {sid}"
    k0 = K(L - 1, ease="step", drawing_b=b, blend=0.0)
    if a is not None: k0["drawing"] = a
    ks = [k0, K(L + 1, ease="linear", why=why or None, blend=round(1.0 + over, 4))]
    if over: ks.append(K(L + 1 + sn, ease="in_out_cubic", blend=1.0))
    CHANGES.append(dict(sid=sid, actor=actor, a=a or "(cycle)", b=b, start=L - 1, L=L, end=L + 1 + (sn if over else 0), n=2, over=over, kind=kind))
    return ks
def ease_to(sid, actor, L, a, b, n=12, why="", kind="eased", ease="in_out_cubic"):
    """eased in-between a -> b arriving (blend 1) on L; blend .5 (B for swap readers) at the middle"""
    ks = [K(L - n, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L, ease=ease, why=why or None, blend=1.0)]
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - n, L=L, end=L, n=n, over=0.0, kind=kind))
    return ks
def contact(sid, actor, L, a, b, why=""):
    """a falling thing meets the ground: its lying drawing from L (1 f, no overshoot, no bounce)"""
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - 1, L=L, end=L, n=1, over=0.0, kind="contact"))
    return [K(L - 1, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L, ease="step", why=why or None, blend=1.0)]
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move"):
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind))
    return [K(f0, **{ch: float(v0)}), K(f1, ease=ease, why=why or None, **{ch: float(v1)})]
def steps(sid, actor, ch, L, vals, every=2, why="", kind="move"):
    """a channel stepped through drawings on twos: vals[0] on L, vals[1] on L+every, ... (ease step)"""
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=L - 1, L=L + every * (len(vals) - 1), kind=kind))
    return [K(L - 1, **{ch: 0.0})] + [K(L + every * i, ease="step", why=(why if i == 0 else None) or None, **{ch: float(v)}) for i, v in enumerate(vals)]
def gravity(sid, actor, ch, f0, f1, v0=0.0, v1=1.0, why=""):
    """a fall at uniform gravity: v = v0 + (v1 - v0) * t^2, keyed every frame (the timeline has no in_quad)"""
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind="fall"))
    n = f1 - f0
    return [K(f, ease="linear", why=why if f == f0 else None, **{ch: round(v0 + (v1 - v0) * ((f - f0) / n) ** 2, 5)}) for f in range(f0, f1 + 1)]
def windup(L, n=6, dy=3.0, why="wind-up"):
    """a small eased counter-move on dy before a big swap: 0 -> dy over n f (out_cubic), held to L-1, back to 0 on L+1"""
    return [K(L - n - 1, dy=0.0), K(L - 1, ease="out_cubic", dy=dy, why=f"{why}: dy {dy:+} px over {n} f"), K(L + 1, ease="linear", dy=0.0)]

def beat(sid, word, L, actor, kind, what, rule, target=None, ch=None, v=None, gag=None, act=None):
    """rule: 'gag' (S+1), 'beat' (S-1), 'react' (2-4 f after its act), 'free' (a frame with no word: the Director's or the lead's)"""
    if word: USED.add(word)
    BEATS.append(dict(sid=sid, word=word, S=S(word) if word else None, L=L, actor=actor, kind=kind, what=what, rule=rule, target=target, ch=ch, v=v, gag=gag, act=act))
def loop(t, ch, f0, f1, amp, period, kind="sine", phase=0.0, why="", decay=0.0):
    d = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=int(f0), f1=int(f1), why=why)
    if phase: d["phase"] = phase
    if decay: d["decay"] = decay
    return d
def fit(f0, f1, period):
    """(period, phase) for a sine loop over f0..f1 inside the current shot. A loop may start or end on a cut in any phase; where it starts or stops
    INSIDE the shot it must be on a zero (or the figure jumps). Both ends inside: whole half-cycles, the period stretched (crow lesson);
    starts on the cut, stops inside: the phase chosen so it ends on a zero; otherwise the period as asked, phase 0."""
    s0, s1 = SHOT[CUR["sid"]]["f0"], SHOT[CUR["sid"]]["f1"]; n_ = f1 - f0
    if f0 > s0 and f1 < s1:
        k = max(1, int(round(n_ / (period / 2.0)))); return round(2.0 * n_ / k, 3), 0.0
    if f0 <= s0 and f1 < s1: return float(period), round(-2 * math.pi * n_ / period, 6)
    return float(period), 0.0
def zloop(t, ch, f0, f1, amp, period, **kw):
    """a sine loop that is on a zero wherever it starts or stops inside the shot (fit)"""
    if f1 - f0 < 8: return loop(t, ch, f0, f0, 0.0, period, why="(too short)")
    per, ph = fit(f0, f1, period); kw.setdefault("phase", 0.0); kw["phase"] = kw["phase"] + ph if kw.get("kind") != "saw" else kw["phase"]
    return loop(t, ch, f0, f1, amp, per, **kw)
def breath(aid, f0, f1, amp=2.5, period=135, phase=0.0):
    """breath on dy that starts and ends on a zero: whole half-cycles, the period stretched to fit (crow lesson)"""
    n_ = f1 - f0
    if n_ < 24: return loop("actor:" + aid, "dy", f0, f0, 0.0, period, why="(too short for a breath)")
    per, ph = fit(f0, f1, period)
    return loop("actor:" + aid, "dy", f0, f1, amp, per, phase=round(phase + ph, 6), why=f"breath (smooth px), period {per} f")
def tail(aid, f0, f1, period=80, amp=1.0, why="the dog's tail idle sway (-1..1 = the tail's swing; map to about 8 deg)"):
    return zloop("actor:" + aid, "tail", f0, f1, amp, period, why=why)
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

# ---------------------------------------------------------------- camera: linear drift at >= 0.5 px a frame (mean over the whole frame)
GX, GY = np.meshgrid(np.linspace(0, 1080, 55), np.linspace(0, 1920, 97))
def mean_dist(cx, cy): return float(np.hypot(GX - cx, GY - cy).mean())
DRIFT_PX = 0.52
CAMS = {}
def cam(sid, direction=None, about=None, extra=None, more=None, z_start=None, span=None):
    """direction 'push' (z up) or 'pull' (down to 1, or down from z_start); rate so the mean picture point moves >= DRIFT_PX a frame.
    extra(f) -> added scale; more(f) -> dict of extra camera channels keyed on every frame (pan_x, pan_y, rot, rack).
    z_start: the scale on the cut (a match cut / an overscan for the jolt); span: force the scale change over the shot."""
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]; n = f1 - 1 - f0
    cx, cy = about or c["about"]
    if direction is None: direction = "pull" if c.get("z1", 1.0) < c.get("z0", 1.0) else "push"
    r = DRIFT_PX / mean_dist(cx, cy)
    if span is None: span = max(r * n, abs(c.get("z1", 1.0) - c.get("z0", 1.0)))
    if direction == "push": z0 = 1.0 if z_start is None else z_start; z1 = z0 + span
    else: z1 = 1.0; z0 = (1.0 + span) if z_start is None else z_start; z1 = z0 - span
    if extra is None and more is None:
        ks = [dict(f=f0, scale=round(z0, 6), cx=cx, cy=cy), dict(f=f1 - 1, ease="linear", scale=round(z1, 6), cx=cx, cy=cy)]
    else:
        ks = []
        for f in range(f0, f1):
            t = (f - f0) / n; k = dict(f=f, scale=round(z0 + (z1 - z0) * t + (extra(f) if extra else 0.0), 6), cx=cx, cy=cy)
            if more: k.update({a: round(b, 6) for a, b in more(f).items()})
            if f > f0: k["ease"] = "linear"
            ks.append(k)
    CAMS[sid] = dict(z0=round(ks[0]["scale"], 5), z1=round(ks[-1]["scale"], 5), about=[cx, cy], direction=direction, pct_per_s=round(abs(z1 - z0) / n * 60 * 100, 2))
    return ks
def outc(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ioc(t): t = max(0.0, min(1.0, t)); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

shots, notes, needs = {}, {}, {"A": [], "B": [], "C": []}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def need(sid, what): needs[SHOT[sid].get("batch", "A")].append(f"shot {sid}: {what}")
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    for o in kw.get("overlays", []): o.setdefault("f_out", kw["f1"])
    kw["quiet"] = quiet_shot(sid)
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]


SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend", "pupil", "path", "roll", "arc", "hop", "fall", "slide", "ticks", "swirl", "step", "bob",
      "shiver", "wring", "bat", "braid", "brows", "lift", "exit", "enter", "peddler", "sweep", "flutter", "ribbon", "cheer", "laugh", "stains"]
def quiet_at(f): return any(a <= f < b for a, b in QUIET_RANGES)
EXEMPT = {}
def exempt(sid, actor, why): EXEMPT[(sid, actor)] = why

def path_roll(sid, actor, f0, f1, prof, p0=0.0, p1=1.0, peak=45.0, roll0=0.0, why="", kind="path", stains=None, rot=None, land360=False):
    """per-frame keys of `path` (p0 -> p1 by prof(t), t = (f - f0) / (f1 - f0)) and `roll` (deg about the body's long axis, proportional to the
    distance travelled, scaled so the fastest frame turns `peak` deg: 45 = a quarter turn every 2 f at full speed). rot(f) -> rot_add deg (in-plane)."""
    n = f1 - f0; ps = [p0 + (p1 - p0) * prof(i / n) for i in range(n + 1)]
    dp = [abs(ps[i] - ps[i - 1]) for i in range(1, n + 1)]; k = peak / max(dp) if max(dp) > 0 else 0.0
    if land360 and sum(dp) > 0: k = max(360.0, round(k * sum(dp) / 360.0) * 360.0) / sum(dp)   # the roll ends face up (a whole number of turns) so the lying drawing follows on
    rl = [roll0]; [rl.append(rl[-1] + k * d) for d in dp]
    MOVES.append(dict(sid=sid, actor=actor, ch="path+roll", start=f0, L=f1, kind=kind))
    ks = []
    for i in range(n + 1):
        d = dict(path=round(ps[i], 5), roll=round(rl[i], 2))
        if rot: d["rot_add"] = round(rot(f0 + i), 3)
        ks.append(K(f0 + i, ease="linear", why=why if i == 0 else None, **d))
    return ks, rl[-1]
def arc_keys(sid, actor, f0, f1, prof=lambda t: t, spin=0.0, ch="arc", why=""):
    """an object on a drawn path: `arc` 0-1 by prof (uniform t = gravity on a parabola), `rot_add` 0 -> spin deg linear, every frame"""
    n = f1 - f0; MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind="flight"))
    return [K(f, ease="linear", why=why if f == f0 else None, **{ch: round(prof((f - f0) / n), 5), "rot_add": round(spin * (f - f0) / n, 3)}) for f in range(f0, f1 + 1)]
def flap(f0, f1, shapes=("open", "mid"), every=6, rest=None):
    """a pantomime mouth (not the narrator's voice): open / mid alternating every `every` f, a 'shut' of 4 f after every 4 shapes"""
    out, f, i = [], f0, 0
    while f < f1:
        m = "shut" if (i % 5 == 4) else shapes[i % 2]; out.append([f, m]); f += 4 if m == "shut" else every; i += 1
    if rest is not None: out.append([f1, rest])
    return out
def mouth_track(f0, f1, shapes=("open", "mid"), every=6, thr=-30.0, lag=2):
    """lip flap from the voice (CHOREOGRAPHER 20/26): 'shut' under thr dB (150-900 Hz band), else open/mid alternating every `every` f,
    on a 2 f grid, opening `lag` f early; 2 f dips count as voiced"""
    grid = list(range(f0, f1, 2))
    voiced = [LO[min(len(LO) - 1, f + lag)] >= thr for f in grid]
    i = 0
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
def bob(aid, f0, f1, amp, period, why): return zloop("actor:" + aid, "dy", f0, f1, amp, period, why=why)
TOPDOWN_Z = 1.02          # every top-down lock shot opens here (4's overscan for the jolt): 4, 21, 22, 23, 45, 53, 58
MONT_Z = 1.0

# ====================================================================== HOOK: THE FALL 1-4 (A), gag stretch G1
def s1():
    sid = "1"; f0, f1 = fr(sid); L = G(4)
    a, b = st("walk_hum_34FR_low", "old", "walking up the path, eyes shut, humming; `dy` step bob"), st("trip_34FR_low", "old", "the toe catches: pitched forward, hands out, mouth 'o'")
    s0, s1_ = st("in_hand", "stick", "swinging in his right ball hand (part of the walk)"), st("cartwheel", "stick", "the stick flying: `arc` 0-1 on its parabola (uniform t), `rot_add` deg")
    old = [hold(f0, a)] + swap(sid, "old", L, a, b, over=0.05, sn=6, why="'TRIP-ped': his toe catches")
    stick = [hold(f0, s0)] + swap(sid, "stick", L, s0, s1_, over=0.0, why="the stick leaves his hand with the trip") + arc_keys(sid, "stick", L, f1 - 1, spin=540.0, why="the stick flies up and out of frame on its arc")
    beat(sid, 4, L, "old", "swap", "G1: the trip drawing on 'TRIP-ped' (2 f, 1.05 -> 1 over 6 f)", "gag", target=b, gag="G1")
    beat(sid, 4, L, "stick", "swap", "the stick leaves his hand (same frame), then flies on its arc every frame", "gag", target=s1_)
    exempt(sid, "stick", "the stick's flight runs into the cut (the hook is one continuous fall)")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old), "stone": A(f0, [hold(f0, st("in_path", "stone", "the ONE stone; never moves"))]),
         "stick": A(f0, stick), "jupan": A(f0, [hold(f0, st("in_sash", "jupan", "its wooden end in his sash"))])},
         overlays=[ov("tag_folk", f0, "source_tag", "A Korean folktale")],
         loops=[bob("old", f0, L - 1, 2.0, 30, "walking: step bob 4 px peak to peak, 15 f a step, ends on a zero at the trip")])
    note(sid, f0, "old", f"OPEN mid-walk: step bob 2 px (15 f a step, the stick swings with it) to {L - 1}, ending on a zero; eyes shut, humming: no blink")
    note(sid, L, "old + stick", f"'TRIP-ped' (S {S(4)}) + 1: trip_34FR_low on {L} (2 f, blend 1.05 -> 1 by {L + 7}); the stick swaps to cartwheel on {L} and flies `arc` 0 -> 1 ({L}-{f1 - 1}, uniform t on a parabola up and out of the top right) turning `rot_add` 0 -> 540 deg; then held to the cut")
    need(sid, "old walk_hum_34FR_low -> trip_34FR_low (dy); stick in_hand -> cartwheel reads arc 0-1 (its parabola), rot_add; stone, jupan static; tag_folk static from frame 0")

def s2():
    sid = "2"; f0, f1 = fr(sid)
    o = st("fall_rigid_34F", "old", "ONE rigid falling drawing: `path` 0-1 on the drawn arc down past the stone toward the lens, `rot_add` = extra pitch (deg)")
    jp = st("tipping_out", "jupan", "tumbling out of his sash: `path` 0-1 on its own arc, `rot_add` tumble")
    sk = st("cartwheel", "stick", "high behind him, turning: `arc` 0-1, `rot_add`")
    n = f1 - 1 - f0
    old = [hold(f0, o)] + [K(f, ease="linear", path=round(0.25 * (f - f0) / n + 0.75 * ((f - f0) / n) ** 2, 5), rot_add=round(28.0 * ((f - f0) / n) ** 2, 3)) for f in range(f0, f1)]
    MOVES.append(dict(sid=sid, actor="old", ch="path", start=f0, L=f1 - 1, kind="fall"))
    jup = [hold(f0, jp)] + [K(f, ease="linear", path=round(((f - f0) / n) ** 2, 5), rot_add=round(-200.0 * ((f - f0) / n) ** 1.5, 3)) for f in range(f0, f1)]
    MOVES.append(dict(sid=sid, actor="jupan", ch="path", start=f0, L=f1 - 1, kind="fall"))
    stick = [hold(f0, sk)] + arc_keys(sid, "stick", f0, f1 - 1, spin=780.0)
    for a_ in ("old", "jupan", "stick"): exempt(sid, a_, "falling across both cuts (the Director: no beat, the picture is complete at the cut)")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old), "stone": A(f0, [hold(f0, st("near_ground", "stone", "huge in the near foreground"))]), "jupan": A(f0, jup), "stick": A(f0, stick)},
         overlays=[tag_carry(sid, "tag_folk")])
    note(sid, f0, "old", f"No beat. The fall, keyed every frame {f0}-{f1 - 1}: `path` = 0.25 t + 0.75 t^2 (already moving at the cut, gravity on top) on the Artist's drawn arc over the stone toward the lens; `rot_add` 0 -> 28 deg (t^2, the plank pitching on). One drawing, never bent")
    note(sid, f0, "jupan + stick", f"jupan `path` t^2 (slides out, falls behind him), `rot_add` 0 -> -200 deg; stick `arc` 0 -> 1 uniform t (a high parabola against the sky), `rot_add` 0 -> 780 deg (12 deg a frame). Round eyes: no blink")
    need(sid, "old fall_rigid_34F reads path 0-1 (place on the drawn arc), rot_add; jupan tipping_out reads path, rot_add; stick cartwheel reads arc, rot_add; stone near_ground static; tag_folk static")

def s3():
    sid = "3"; f0, f1 = fr(sid); L = G(12)
    o = st("roll_cycle_4_on2", "old", "the log roll toward the lens: drawing = floor(`roll` / 90) % 4 of the 4 roll drawings; `path` 0-1 down the fall line")
    jp = st("bouncing", "jupan", "bouncing after him: `path` 0-1 on the same fall line (same scale as his), `hop` px above the slope, `rot_add` tumble")
    sk = st("cartwheel", "stick", "cartwheeling beside him: `arc` 0-1 down its own line, `rot_add`")
    prof = lambda t: 0.30 * t + 0.70 * t * t
    ok_, rend = path_roll(sid, "old", f0, f1 - 1, prof, why="he log-rolls toward the lens, gathering speed")
    n = f1 - 1 - f0; tL = (L - f0) / n
    def jpath(f):
        t = (f - f0) / n; p = prof(t)
        return p - 0.10 * (tL - t) / tL if t <= tL else p + 0.12 * (t - tL) / (1 - tL)
    def hop(f):        # bounces of 22 f, 70 px high at first, each 0.8 of the last (gravity parabolas)
        i, r = divmod(f - f0, 22); return 70.0 * (0.8 ** i) * 4 * (r / 22) * (1 - r / 22)
    jup = [hold(f0, jp)] + [K(f, ease="linear", path=round(jpath(f), 5), hop=round(hop(f), 3), rot_add=round(-9.0 * (f - f0), 2)) for f in range(f0, f1)]
    MOVES.append(dict(sid=sid, actor="jupan", ch="path+hop", start=f0, L=f1 - 1, kind="flight"))
    stick = [hold(f0, sk)] + arc_keys(sid, "stick", f0, f1 - 1, prof=prof, spin=1600.0)
    beat(sid, 12, L, "jupan", "cross", "G1: the bouncing jupan overtakes him on 'GRAS-sy' (its path passes his)", "gag", target="old", gag="G1")
    for a_ in ("old", "jupan", "stick"): exempt(sid, a_, "rolling across both cuts")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, o, stains=0)] + ok_), "stick": A(f0, stick), "jupan": A(f0, jup)},
         overlays=[dict(tag_carry(sid, "tag_folk"), f_out=261, out={"kind": "fade", "frames": 10, "ease": "in_cubic"})])
    note(sid, f0, "old", f"The roll, keyed every frame {f0}-{f1 - 1}: `path` = 0.3 t + 0.7 t^2 (rolling at the cut, speeding up), `roll` 0 -> {rend:.0f} deg in step with the distance (45 deg a frame at the end = a quarter turn every 2 f: the Director's 4 drawings on twos at full speed). Pick the roll drawing by floor(roll / 90) % 4. Swirl eyes: no blink")
    note(sid, L, "jupan", f"'GRAS-sy' (S {S(12)}) + 1: the jupan's `path` passes his on {L} (behind him by 0.10 at the cut, ahead by 0.12 at the end); `hop` = gravity bounces of 22 f, 70 px high, each 0.8 of the last; `rot_add` -9 deg a frame. The stick: `arc` on the same profile, 1600 deg")
    note(sid, 251, "tag_folk", "fades out 251-261 (10 f, in_cubic): gone on 261 = the end of 'hill.'")
    need(sid, "old roll_cycle_4_on2 reads path (place on the fall line, scale by depth) and roll (drawing = floor(roll/90) % 4), stains 0; jupan bouncing reads path, hop (px above the slope), rot_add; stick cartwheel reads arc, rot_add; tag_folk fades by its out_p")

def s4():
    sid = "4"; f0, f1 = fr(sid); L = G(16); Lj = 381; Le = Lj + 8
    r = st("roll_in_topdown", "old", "ADD: the last stretch of the roll seen top-down (4 drawings, picked by floor(`roll` / 90) % 4), rolling in from the top edge to the lock position: `path` 0-1")
    a, b = st("flat_back_swirl", "old", "flat on his back in TOPDOWN_LOCK, arms out; swirl eyes = `swirl` saw (2 drawings, 8 f each)"), st("flat_back_eyes_down", "old", "the eye dots rolled down to the jupan on his chest")
    jf, jl = st("falling", "jupan", "above the frame, falling: `fall` 0-1 = t^2 from out of the top edge to his chest"), st("landed_chest", "jupan", "flat on his chest; `ticks` 1-2 = two drawn ink ticks; `slide` 0-1 = the beads slide to one side")
    prof = lambda t: 1 - (1 - t) ** 1.6
    rk, rend = path_roll(sid, "old", f0, L - 1, prof, peak=30.0, land360=True, why="the roll slows into the lock and slaps down flat on 'FLAT'")
    old = [hold(f0, r, swirl=0.0, stains=0)] + rk + contact(sid, "old", L, r, a, why="'FLAT': he slaps down flat (with the one jolt)") + \
          [K(L - 1, dy=0.0), K(L, ease="step", dy=4.0), K(L + 6, ease="out_cubic", dy=0.0, why="the body settles 4 px after the slap (position only)")] + \
          swap(sid, "old", Le, a, b, over=0.0, why="8 f after the jupan lands his eye dots roll down to it")
    exempt(sid, "old", "rolling in across the cut from 3; lands on 'FLAT'")
    jup = [hold(f0, jf, fall=0.0, ticks=0.0, slide=0.0)] + gravity(sid, "jupan", "fall", S(19), Lj - 1, 0.0, 1.0, why="dropped on 'BACK', falls t^2 onto his chest") + \
          contact(sid, "jupan", Lj, jf, jl, why="lands flat on his chest") + \
          [K(Lj - 1, ticks=0.0), K(Lj, ease="step", ticks=1.0), K(Lj + 2, ease="step", ticks=2.0), K(Lj + 8, ease="step", ticks=0.0), K(Lj + 1, slide=0.0), K(Lj + 9, ease="out_cubic", slide=1.0, why="the beads slide to one side")]
    USED.add(19)
    beat(sid, 16, L, "old", "contact", "G1: he slaps down flat on 'FLAT' (contact, 1 f) + the one camera jolt", "gag", target=a, gag="G1")
    beat(sid, None, Lj, "jupan", "contact", "G1: the jupan lands flat on his chest a beat late (the Director's 'back' + 14; it starts falling on 'BACK' S 369)", "free", target=jl, gag="G1")
    beat(sid, None, Le, "old", "swap", "his eye dots roll down to it (8 f after the landing: the Director's)", "free", target=b)
    shot(sid, camera=cam(sid, "push", z_start=TOPDOWN_Z), actors={"old": A(f0, old), "stick": A(f0, [hold(f0, st("lying", "stick", "lying beside him"))]), "jupan": A(f0, jup)},
         shake=[dict(f=L, frames=8, amp_px=12, up=1, dir_deg=90.0)],
         loops=[saw("actor:old", "swirl", L + 1, Le - 1, 16, "swirl eyes: 2 drawings, 8 f each"), breath("old", L + 8, f1, 2.5, 120)])
    note(sid, f0, "old", f"He is still rolling at the cut: `path` 0 -> 1 ({f0}-{L - 1}, slowing: 1 - (1 - t)^1.6) from the top edge to the lock, `roll` 0 -> {rend:.0f} deg (a whole number of turns, so the last roll frame is face up like flat_back_swirl; about 27 deg a frame at the cut, slowing) on the ADD drawing roll_in_topdown")
    note(sid, L, "old + camera", f"'FLAT' (S {S(16)}) + 1: flat_back_swirl from {L} (contact, 1 f) with THE ONE JOLT: `shake` 12 px down, 8 f, peak 1 f after the slap then decays (REFERENCE_MOTION_RULES 6 for impacts; the lead's one exception to 'no shake'); the camera opens at {TOPDOWN_Z} so the jolt never shows an edge; dy +4 -> 0 out_cubic {L}-{L + 6}; swirl eyes `swirl` saw 16 f {L + 1}-{Le - 1}")
    note(sid, S(19), "jupan", f"'BACK' (S {S(19)}): the jupan drops from above the frame, `fall` = t^2 {S(19)}-{Lj - 1}; lands flat on his chest {Lj} (1 f contact, no bounce: the Director's 'back' + 14), `ticks` 1 on {Lj}, 2 on {Lj + 2}, gone {Lj + 8}; `slide` 0 -> 1 out_cubic {Lj + 1}-{Lj + 9}")
    note(sid, Le, "old", f"his eye dots roll down to it on {Le} (2 f swap, no overshoot), then held {f1 - Le} f; breath 2.5 px from {L + 8}. Dazed: no blink")
    need(sid, "ADD old roll_in_topdown (4 roll drawings top-down) reads path, roll; old flat_back_swirl reads swirl (saw: 2 eye drawings), dy -> flat_back_eyes_down; jupan falling reads fall (t^2 from above the frame to his chest) -> landed_chest reads ticks (0/1/2) and slide 0-1; stick lying static; shake through scenelib.camera")

# ====================================================================== QUIET Q1: 5-20
def s5():
    sid = "5"; f0, f1 = fr(sid); L = B(24)
    a, b = st("sit_dazed_34FL", "old", "sitting up in the grass, dazed, chest-up"), st("sit_lookback_34R", "old", "the head turned to look back up the slope at the stone (eased 14 f: lerp the head yaw and the eyes by blend)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=14, why="'UP': he looks back up the slope")
    beat(sid, 24, L, "old", "ease", "he turns his head and looks back up the slope at the stone (eased 14 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[f0 + 16]), "jupan": A(f0, [hold(f0, st("lap", "jupan", "in his lap"))])},
         loops=[breath("old", f0, f1, 2.5, 120)])
    note(sid, L - 14, "old", f"QUIET (lead: from 'and when he sat up'). 'UP' (S {S(24)} hedge): the head lerps to look back {L - 14}-{L} (in_out, no overshoot; the Director's 2 f swap becomes eased); blink {f0 + 16} (before the turn); breath 2.5 px")
    need(sid, "old sit_dazed_34FL -> sit_lookback_34R (eased: head yaw by blend), dy, blink; jupan lap static")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = B(28); n = 24
    a, b = st("close_pink_34FR", "old", "close, the pink cheek ovals"), st("close_white_34FR", "old", "cheeks drained, brows lifted, mouth small (eased 24 f: lerp the cheek colour, brows, mouth by blend)")
    old = [hold(f0, a), K(L, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L + n, ease="in_out_cubic", blend=1.0, why="'WHITE': the face drains, slow and plain")]
    CHANGES.append(dict(sid=sid, actor="old", a=a, b=b, start=L, L=L + n, end=L + n, n=n, over=0.0, kind="eased"))
    light = [dict(f=f0, cloud=0.0), dict(f=L, cloud=0.0), dict(f=L + 30, ease="in_out_cubic", cloud=1.0, why="the cloud shadow cools the light, 30 f, then held")]
    MOVES.append(dict(sid=sid, actor="light", ch="cloud", start=L, L=L + 30, kind="light"))
    beat(sid, 28, L, "old", "easestart", "the cheeks start to drain on the vowel of 'WHITE' (24 f, slow and plain, no overshoot)", "beat", target=b)
    beat(sid, 28, L, "light", "lightstart", "the cloud shadow starts to cool the light (30 f, linear light, held at 1)", "beat", ch="cloud")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old)}, light=light, loops=[breath("old", f0, f1, 2.5, 120)])
    note(sid, L, "old + light", f"QUIET. 'WHITE' (S {S(28)}; lead 561): the drain STARTS on {L} and eases to {L + n} (in_out 24 f, slow and plain, no overshoot); light `cloud` 0 -> 1 in_out {L}-{L + 30}, then held (fit in linear light, 45 %+ of the start). Shocked: no blink. Hold {f1 - L - n} f through the 1.1 s beat: breath 2.5 px and the drift only")
    need(sid, "old close_pink_34FR -> close_white_34FR (eased: cheek colour, brows, mouth by blend), dy; st['light']['cloud'] 0-1")

def s7():
    sid = "7"; f0, f1 = fr(sid)
    ga, gb = st("kneel_bat_34FL", "grandma_a", "kneeling at the washing stone, the bat: `bat` -1..1 = the bat's slow beat (about 6 deg)"), st("wring_profile", "grandma_b", "wringing a cloth: `wring` -1..1 (about 4 px of twist)")
    o = st("walk_down_small", "old", "small up the slope, walking down dazed: `step` saw = 2 step drawings + `dy` bob")
    shot(sid, camera=cam(sid, "pull"), actors={"grandma_a": A(f0, [hold(f0, ga)], blinks=[f0 + 30]), "grandma_b": A(f0, [hold(f0, gb)], blinks=[f0 + 66]), "old": A(f0, [hold(f0, o)])},
         loops=[loop("actor:grandma_a", "bat", f0, f1, 1.0, 50, why="the laundry bat, one slow beat each 50 f"), loop("actor:grandma_b", "wring", f0, f1, 1.0, 70, why="slow wring"),
                breath("grandma_a", f0, f1, 2.5, 135), breath("grandma_b", f0, f1, 2.5, 120, phase=math.pi),
                saw("actor:old", "step", f0, f1, 30, "2 step drawings, 15 f each"), loop("actor:old", "dy", f0, f1, 1.5, 15, why="step bob 1.5 px (small, far)"),
                saw("bg:stream", "flow", f0, f1, 90, "the stream's water lines")])
    note(sid, f0, "all", f"QUIET. No beat: the bat (50 f) and the wring (70 f) loop slowly, the old man walks on the spot small (`step` 30 f, bob 1.5 px), the stream flows; blinks A {f0 + 30}, B {f0 + 66}")
    need(sid, "grandma_a kneel_bat_34FL reads bat -1..1, dy, blink; grandma_b wring_profile reads wring -1..1, dy, blink; old walk_down_small reads step (saw), dy; bg stream flow")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = B(38)
    a, b = st("place_stone_34FR", "jige_farmer", "setting the stone on the cairn"), st("bow_34FR", "jige_farmer", "the stone set, head bowed a little, eyes closed (eased 12 f: lerp head and lids by blend)")
    fm = [hold(f0, a)] + ease_to(sid, "jige_farmer", L, a, b, n=12, why="'HILL': he bows")
    beat(sid, 38, L, "jige_farmer", "ease", "the stone set, he bows his head a little, eyes closed (eased 12 f, no overshoot)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"jige_farmer": A(f0, fm, blinks=[f0 + 16]), "cairn": A(f0, [hold(f0, st("straight", "cairn", "the seonangdang cairn and the cloth-tied tree, straight"))])},
         loops=[breath("jige_farmer", f0, f1, 2.5, 135), saw("bg:cloth", "stir", f0, f1, 80, "the cloth strips stir (phase 0-1)")])
    note(sid, L - 12, "jige_farmer", f"QUIET. 'HILL' (S {S(38)}): the bow eases {L - 12}-{L}; blink {f0 + 16}; breath; cloth strips stir (80 f). The shrine is straight: nothing on it moves but the cloth")
    need(sid, "jige_farmer place_stone_34FR -> bow_34FR (eased), dy, blink; cairn straight static; bg cloth stir")

def s9():
    sid = "9"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), actors={"stone": A(f0, [hold(f0, st("near_left", "stone", "big in the near foreground"))]), "old": A(f0, [hold(f0, st("sit_stare_34FL", "old", "sitting in the grass, staring at the stone (no blink: the stare)"))])},
         loops=[breath("old", f0, f1, 2.5, 120), saw("bg:grass", "sway", f0, f1, 100, "grass sway")])
    note(sid, f0, "old", "QUIET. No beat: breath 2.5 px, grass sway (100 f); the stare: no blink")
    need(sid, "old sit_stare_34FL (dy); stone near_left static; bg grass sway")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = B(47)
    a, b = st("held_y0", "jupan", "in both ball hands, nothing counted"), st("y3", "jupan", "three year beads pushed up (eased 12 f: the hand and the three beads slide up together by blend, no clack)")
    jup = [hold(f0, a)] + ease_to(sid, "jupan", L, a, b, n=12, why="'THREE': three year beads up in one sweep")
    beat(sid, 47, L, "jupan", "ease", "one ball hand pushes THREE year beads up the rod (one eased 12 f sweep, no clack overshoot)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("close_hold_jupan_34FL", "old", "close in the cool shadow, the jupan in both hands; his pushing hand moves with the jupan's blend"))], blinks=[f0 + 20]), "jupan": A(f0, jup)},
         loops=[breath("old", f0, f1, 2.5, 120)])
    note(sid, L - 12, "jupan", f"QUIET. 'THREE' (S {S(47)}: th-r 966-982; the Director's 965 was the end of 'only'): the sweep eases {L - 12}-{L}, no clack, no overshoot; then held {f1 - L} f under the red '3'; blink {f0 + 20}")
    need(sid, "old close_hold_jupan_34FL (dy, blink; the pushing hand follows the jupan's blend); jupan held_y0 -> y3 (eased: hand + 3 beads by blend)")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = B(51)
    light = [dict(f=f0, shadow=0.0), dict(f=L, shadow=0.0), dict(f=L + 20, ease="in_out_cubic", shadow=1.0, why="the hill's shadow reaches him, 20 f, then held")]
    MOVES.append(dict(sid=sid, actor="light", ch="shadow", start=L, L=L + 20, kind="light"))
    beat(sid, 51, L, "light", "lightstart", "the hill's long shadow starts to slide over him (eased 20 f; linear light, 45 %+ of the start)", "beat", ch="shadow")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("sit_bowed_34FR_high", "old", "sitting alone in the grass, bowed"))], blinks=[f0 + 64])}, light=light,
         loops=[breath("old", f0, f1, 2.5, 120)])
    note(sid, L, "light", f"QUIET. 'LIVE' (S {S(51)}): `shadow` 0 -> 1 in_out {L}-{L + 20}, then held; blink {f0 + 64}; breath")
    need(sid, "old sit_bowed_34FR_high (dy, blink); st['light']['shadow'] 0-1")

def s12():
    sid = "12"; f0, f1 = fr(sid); L = B(55)
    a, b = st("walk_shaking_34FL", "old", "walking toward the lens, shaking: `step` saw (2 step drawings), `shiver` saw (2 stick-shiver drawings, 4 f each), `dy` bob"), st("walk_lookback_34R", "old", "still walking, the head turned back over his shoulder at the hill (eased 12 f: lerp the head yaw by blend)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=12, why="'SHA-king': he glances back at the hill")
    beat(sid, 55, L, "old", "ease", "he glances back over his shoulder at the hill (eased 12 f, still walking)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old), "jangseung": A(f0, [hold(f0, st("pair_far", "jangseung", "the pair at the village entrance, straight"))])},
         travel=[dict(target="lane_bg", f0=f0, f1=f1 - 1)],
         loops=[saw("actor:old", "step", f0, f1, 30, "2 step drawings, 15 f each"), loop("actor:old", "dy", f0, f1, 2.0, 15, why="step bob 2 px, lowest on each contact"),
                saw("actor:old", "shiver", f0, f1, 8, "the stick's shiver: 2 drawings, 4 f each")])
    note(sid, f0, "old", f"QUIET. Walking at the cut: `step` saw 30 f, bob 2 px on 15 f, the stick shiver `shiver` 8 f (2 drawings); the lane slides with `travel['lane_bg']` 0 -> 1 (the track back). 'SHA-king' (S {S(55)}): the head lerps back {L - 12}-{L}; no blink (afraid)")
    need(sid, "old walk_shaking_34FL -> walk_lookback_34R (eased: head yaw), reads step, shiver (saws), dy; jangseung pair_far static; st['travel']['lane_bg'] 0-1 = the lane sliding toward the lens")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = B(59)
    a, b = st("lie_down_34FR", "old", "lying down on the yo"), st("lie_quilt_chin_34FR", "old", "the quilt pulled up to his chin (eased 12 f: lerp the arms and the quilt edge by blend)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=12, why="'BED': the quilt up to his chin")
    beat(sid, 59, L, "old", "ease", "he pulls the quilt up to his chin (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[L + 24]), "quilt": A(f0, [hold(f0, st("on", "quilt", "on the yo; its top edge follows the old man's blend (drawn with him)"))])},
         loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, L - 12, "old", f"QUIET. 'BED' (S {S(59)}): the quilt pull eases {L - 12}-{L}; weak breath 2 px / 150 f; blink {L + 24}")
    need(sid, "old lie_down_34FR -> lie_quilt_chin_34FR (eased), dy, blink; quilt on (its edge follows old's blend)")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = B(62)
    light = [dict(f=f0, dusk=0.0), dict(f=L, dusk=0.0), dict(f=L + 20, ease="in_out_cubic", dusk=1.0, why="grey day to blue dusk through the door, 20 f, then held")]
    MOVES.append(dict(sid=sid, actor="light", ch="dusk", start=L, L=L + 20, kind="light"))
    beat(sid, 62, L, "light", "lightstart", "the light through the door starts to fall from grey day to blue dusk (eased 20 f)", "beat", ch="dusk")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("lie_eyes_open_34FL", "old", "under the quilt, eyes open"))], blinks=[f0 + 62]), "sandals": A(f0, [hold(f0, st("paired_step", "sandals", "paired on the step stone"))])},
         light=light, loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, L, "light", f"QUIET. 'DID-n't' (S {S(62)}): `dusk` 0 -> 1 in_out {L}-{L + 20}, held; one slow blink {f0 + 62}; weak breath 2 px / 150")
    need(sid, "old lie_eyes_open_34FL (dy, blink); sandals paired_step static; st['light']['dusk'] 0-1")

def s15():
    sid = "15"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("lie_turned_away_34RL", "old", "on the pillow, turned to the wall (no face to blink)"))]), "soban": A(f0, [hold(f0, st("porridge_steam", "soban", "the bowl of porridge; `steam` saw"))])},
         loops=[breath("old", f0, f1, 2.0, 150), saw("actor:soban", "steam", f0, f1, 60, "porridge steam rising (phase 0-1)")])
    note(sid, f0, "all", "QUIET. No beat: only the steam rises (60 f) and his weak breath (2 px / 150)")
    need(sid, "old lie_turned_away_34RL (dy); soban porridge_steam reads steam (saw)")

def s16():
    sid = "16"; f0, f1 = fr(sid); L = B(70)
    a, b = st("ots_talk", "son", "his cheek in the near corner, talking (mouth track: pantomime flap)"), st("ots_wait", "son", "the mouth stops, he waits (eased 10 f: lerp the jaw and brows by blend)")
    son = [hold(f0, a)] + ease_to(sid, "son", L, a, b, n=10, why="'TALK-ing': he stops and waits")
    beat(sid, 70, L, "son", "ease", "the son's mouth stops and he waits (eased 10 f, no overshoot)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"son": A(f0, son, mouth=flap(f0, L - 10, rest="shut")), "old": A(f0, [hold(f0, st("lie_closed_mouth_34FL", "old", "on the pillow, lips shut (no blink: the Director)"))])},
         loops=[breath("son", f0, f1, 2.5, 120), breath("old", f0, f1, 2.0, 150)])
    note(sid, f0, "son", f"QUIET. The son talks from the cut: a pantomime flap (open / mid every 6 f, a 4 f 'shut' after every 4 shapes; not the narrator's words) to {L - 10}, then 'shut'; 'TALK-ing' (S {S(70)}): the wait eases {L - 10}-{L}. The old man never blinks")
    need(sid, "son ots_talk reads mouth (open/mid/shut) -> ots_wait (eased), dy; old lie_closed_mouth_34FL (dy)")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = B(73)
    sn = [st("kneel_34FL", "son", "kneeling, hands on knees"), st("kneel_lean", "son", "leaning in (eased 12 f)")]
    dl = [st("kneel_spoon_34FR", "dil", "kneeling with a spoon of porridge"), st("kneel_spoon_lean", "dil", "leaning in with the spoon (eased 12 f)")]
    gl = [st("quilt_edge", "girl", "holding the quilt edge"), st("quilt_tug", "girl", "a small tug on the quilt (eased 12 f)")]
    son = [hold(f0, sn[0])] + ease_to(sid, "son", L, *sn, n=12, why="'BEG-ged': the family leans in")
    dil = [hold(f0, dl[0])] + ease_to(sid, "dil", L + 3, *dl, n=12, why="leans in 3 f after the son")
    girl = [hold(f0, gl[0])] + ease_to(sid, "girl", L + 6, *gl, n=12, why="tugs 6 f after the son")
    beat(sid, 73, L, "son", "ease", "the three lean in: the son arrives on the vowel, the daughter-in-law 3 f and the girl 6 f later (eased 12 f each, no overshoot)", "beat", target=sn[1])
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("lie_faceup_high", "old", "face up, blank"))], blinks=[f1 - 26]), "son": A(f0, son, blinks=[f0 + 18]), "dil": A(f0, dil, blinks=[L + 24]), "girl": A(f0, girl, blinks=[f0 + 26])},
         loops=[breath("old", f0, f1, 2.0, 150), breath("son", f0, f1, 2.5, 135), breath("dil", f0, f1, 2.5, 120, phase=math.pi), breath("girl", f0, f1, 2.0, 120, phase=math.pi / 2),
                loop("light", "lamp", f0, f1, 0.03, 47, why="the oil lamp's slow flicker +-0.03")])
    note(sid, L - 12, "family", f"QUIET. 'BEG-ged' (S {S(73)}): son eased {L - 12}-{L}, daughter-in-law {L - 9}-{L + 3}, girl {L - 6}-{L + 6} (staggered so nothing starts or stops on one frame); lamp flicker; blinks son {f0 + 18}, girl {f0 + 26}, dil {L + 24}, old {f1 - 26}")
    need(sid, "son kneel_34FL -> kneel_lean, dil kneel_spoon_34FR -> kneel_spoon_lean, girl quilt_edge -> quilt_tug (all eased), dy, blink; old lie_faceup_high (dy, blink); st['light']['lamp']")

def s18():
    sid = "18"; f0, f1 = fr(sid); L = B(76); nE = 20
    fam = st("leaving_soft", "family", "rising and leaving, soft behind him: `exit` 0-1 = their walk out through the door, `step` saw (2 drawings)")
    a, b = st("open", "door", "the paper door open"), st("shut", "door", "slid shut (eased 14 f: the door slides by blend)")
    door = [hold(f0, a)] + ease_to(sid, "door", L, a, b, n=14, why="'WORKED': the door slides shut")
    fm = [hold(f0, fam), K(f0, exit=0.0), K(f0 + nE, ease="in_out_cubic", exit=1.0, why="the family walk out, gone before the door moves")]
    MOVES.append(dict(sid=sid, actor="family", ch="exit", start=f0, L=f0 + nE, kind="exit"))
    exempt(sid, "family", "already leaving at the cut (the Director: they rise and leave behind him)")
    light = [dict(f=f0, strip=0.0), dict(f=L - 14, strip=0.0), dict(f=L, ease="in_out_cubic", strip=1.0, why="the light narrows to a strip with the door")]
    beat(sid, 76, L, "door", "ease", "the paper door slides shut (eased 14 f, arrives on the vowel); the light narrows to a strip across his eyes", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("lie_close_34FR_low", "old", "his face big in the foreground"))], blinks=[f1 - 24]), "family": A(f0, fm), "door": A(f0, door)}, light=light,
         loops=[breath("old", f0, f1, 2.0, 150), saw("actor:family", "step", f0, f0 + nE, 20, "2 step drawings, 10 f each, while they walk out")])
    note(sid, f0, "family", f"QUIET. The family is already walking out at the cut: `exit` 0 -> 1 in_out {f0}-{f0 + nE}, `step` saw; gone before the door moves")
    note(sid, L - 14, "door + light", f"'WORKED' (S {S(76)} hedge): the door eases shut {L - 14}-{L}, `strip` 0 -> 1 with it (the light narrows to a strip across his eyes), held; blink {f1 - 24}")
    need(sid, "old lie_close_34FR_low (dy, blink); family leaving_soft reads exit 0-1 and step; door open -> shut (eased: slide by blend); st['light']['strip'] 0-1")

def s19():
    sid = "19"; f0, f1 = fr(sid); L = B(81)
    light = [dict(f=f0, sweep=0.0), dict(f=L, sweep=0.0), dict(f=L + 20, ease="linear", sweep=1.0, why="one day-night-day sweep across the floor, 20 f: 0 day, .5 night (the oil lamp), 1 day")]
    MOVES.append(dict(sid=sid, actor="light", ch="sweep", start=L, L=L + 20, kind="light"))
    beat(sid, 81, L, "light", "lightstart", "one day-night-day sweep across the floor starts (20 f, linear; the night kept above 45 % of the day)", "beat", ch="sweep")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("lie_quilt_chin_34FR", "old", "lying still, quilt to the chin"))], blinks=[f0 + 30])}, light=light,
         loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, L, "light", f"QUIET. 'THERE' (S {S(81)}): `sweep` 0 -> 1 linear {L}-{L + 20} (0 = day, .5 = night with the oil lamp, 1 = day again), held at 1; breath on the quilt 2 px / 150; blink {f0 + 30}")
    need(sid, "old lie_quilt_chin_34FR (dy, blink); st['light']['sweep'] 0-1 (day -> night -> day)")

def s20():
    sid = "20"; f0, f1 = fr(sid); L = 1915
    a, b = st("in_hands", "jupan", "lifted in his ball hands"), st("on_chest", "jupan", "laid on his chest (eased: lerp its height and tilt by blend)")
    c, d = st("hands_lift_jupan_high", "old", "the hands lifting the jupan"), st("hands_fold_chest_high", "old", "ADD: both ball hands folded on the jupan on his chest (the end of the lay-down, eased with the jupan)")
    jup = [hold(f0, a), K(f0, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L, ease="out_cubic", blend=1.0, why="the jupan settles on his chest")]
    old = [hold(f0, c), K(f0, ease="step", drawing=c, drawing_b=d, blend=0.0), K(L, ease="out_cubic", blend=1.0, why="the hands fold on it")]
    for a_, x, y in (("jupan", a, b), ("old", c, d)): CHANGES.append(dict(sid=sid, actor=a_, a=x, b=y, start=f0, L=L, end=L, n=L - f0, over=0.0, kind="eased")); exempt(sid, a_, "already lowering at the cut on 'COUNT-ing' (the word starts on the cut)")
    USED.add(82)
    beat(sid, None, L, "jupan", "ease", "the jupan settles on his chest and both hands fold on it (moving at the cut, out_cubic, at rest on the Director's 1915)", "free", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[L + 20]), "jupan": A(f0, jup)}, loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, f0, "old + jupan", f"QUIET. 'COUNT-ing' starts on the cut (S {S(82)}): the lay-down is already moving on {f0} and slows to rest on {L} (out_cubic 16 f; the jupan and the hands on one blend); blink {L + 20}; breath")
    need(sid, "jupan in_hands -> on_chest (eased); old hands_lift_jupan_high -> ADD hands_fold_chest_high (eased with it), dy, blink")

# ====================================================================== G3: THE COUNTDOWN 21-23 (B), strictly deadpan
def g3(sid, word, move, reading, prev_reading, grey, why):
    f0, f1 = fr(sid); L = G(word); back = 12 if move == "bed_topdown_flick" else 14
    a = st("bed_topdown_flat", "old", "TOPDOWN_LOCK in bed: dead straight, quilt to the chin, both hands folded on the jupan, eyes on the ceiling (= the lens), mouth flat. DEADPAN: no blink")
    b = st(move, "old", why)
    c = st("chest", "jupan", f"on his chest, folded hands on it; at the cut it reads the line before ({prev_reading})")
    d = st(reading, "jupan", f"the reading after the move (latched to the cut)")
    old = [hold(f0, a)] + swap(sid, "old", L, a, b, over=0.0, why=f"'{WORDS[word]['w']}': the hand moves the bead(s)") + ease_to(sid, "old", L + back + 10, b, a, n=10, why="the hand refolds (10 f, eased)", kind="refold")
    jup = [hold(f0, c)] + swap(sid, "jupan", L, c, d, over=0.0, why="the bead(s) move with the hand") + [K(L - 1, ticks=0.0), K(L, ease="step", ticks=1.0), K(L + 2, ease="step", ticks=2.0), K(L + 8, ease="step", ticks=0.0)]
    beat(sid, word, L, "old", "swap", f"G3: {why} (2 f, no overshoot: deadpan)", "gag", target=b, gag="G3")
    beat(sid, word, L, "jupan", "swap", f"the jupan reads {reading} from here (latched), two drawn ink ticks", "gag", target=d)
    light = [dict(f=f0, grey=grey[0]), dict(f=f1 - 1, ease="linear", grey=grey[1], why="the grey light drifts slowly (time passing); a step on each cut")]
    shot(sid, camera=cam(sid, "push", z_start=TOPDOWN_Z), actors={"old": A(f0, old), "jupan": A(f0, jup), "soban": A(f0, [hold(f0, st("bowl", "soban", "a fresh porridge bowl each line (straight)"))])},
         light=light, loops=[breath("old", f0, f1, 2.0, 150)])
    if L - 1 - f0 < 15: exempt(sid, "old", f"the lead's word '{WORDS[word]['w']}' (S {S(word)}) is {L - 1 - f0} f after the cut"); exempt(sid, "jupan", "with the hand")
    note(sid, f0, "all", f"DEADPAN (G3, lead): the camera opens on the top-down lock ({TOPDOWN_Z}, identical in 4, 21, 22, 23, 45, 53, 58) and only drifts; slow shallow breath 2 px / 150 f; NO blink, eyes never leave the ceiling; light `grey` {grey[0]} -> {grey[1]} linear across the shot (a step on each cut: each line is another day)")
    note(sid, L, "old + jupan", f"'{WORDS[word]['w']}' (S {S(word)}) + 1: {move} on {L} (2 f, no overshoot), the jupan reads {reading} from {L} (latched), `ticks` 1 on {L}, 2 on {L + 2}, gone {L + 8}; held {back} f; the hand refolds eased {L + back}-{L + back + 10} (back to bed_topdown_flat); then nothing but breath to the cut")
    need(sid, f"old bed_topdown_flat -> {move} -> bed_topdown_flat (refold eased by blend), dy; jupan chest (reads {prev_reading}) -> {reading} reads ticks (0/1/2); soban bowl static; st['light']['grey'] 0-1")

def s21(): g3("21", 83, "bed_topdown_flick", "y3m0", "3+0", (0.0, 0.10), "one hand unfolds and gives the third year bead a small push home")
def s22(): g3("22", 88, "bed_topdown_sweep", "y2m11", "3+0", (0.20, 0.30), "the one arm sweep: one year bead down and eleven month beads up in one move")
def s23(): g3("23", 93, "bed_topdown_flick", "y2m10", "2+11", (0.40, 0.50), "ONE month bead flicked down, the smallest move of the three")

# ====================================================================== QUIET Q2: 24-30
def s24():
    sid = "24"; f0, f1 = fr(sid); L = B(96)
    light = [dict(f=f0, dim=0.0), dict(f=L, dim=0.0), dict(f=L + 20, ease="in_out_cubic", dim=1.0, why="the room dims a step, 20 f, held")]
    MOVES.append(dict(sid=sid, actor="light", ch="dim", start=L, L=L + 20, kind="light"))
    beat(sid, 96, L, "light", "lightstart", "the room starts to dim a step (eased 20 f)", "beat", ch="dim")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("lie_thin_34FL", "old", "thinner face on the pillow"))], blinks=[f0 + 20]), "soban": A(f0, [hold(f0, st("bowl_cold", "soban", "a fresh bowl, untouched"))])},
         light=light, loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, L, "light", f"QUIET (lead: from 'And every day he got weaker'). 'DAY' (S {S(96)}): `dim` 0 -> 1 in_out {L}-{L + 20}, held; slow shallow breath 2 px / 150; blink {f0 + 20}")
    need(sid, "old lie_thin_34FL (dy, blink); soban bowl_cold static; st['light']['dim'] 0-1")

def s25():
    sid = "25"; f0, f1 = fr(sid); bl = (f0 + f1) // 2
    USED.add(99)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("face_frail_high", "old", "hollow cheeks, sunken eyes, limp brows"))], blinks=[bl])}, loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, f0, "old", f"QUIET. No beat: one 3 f blink at mid-shot {bl}; slow shallow breath 2 px / 150 f")
    need(sid, "old face_frail_high (dy, blink)")

def s26():
    sid = "26"; f0, f1 = fr(sid); L = B(103)
    a, b = st("gate_34FR_low", "boy", "chest-up at the gate; `braid` 0-1 = the braid's swing toward the turn"), st("turn_house_34R", "boy", "turned toward the house (eased 12 f: lerp the head and shoulders by blend)")
    boy = [hold(f0, a, braid=0.0)] + ease_to(sid, "boy", L, a, b, n=12, why="'BOY': he turns toward the house") + [K(L - 8, braid=0.0), K(L + 4, ease="in_out_cubic", braid=1.0, why="the braid trails the turn by 4 f")]
    beat(sid, 103, L, "boy", "ease", "he turns toward the house (eased 12 f), the braid trailing 4 f", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"boy": A(f0, boy, blinks=[f0 + 18])}, loops=[breath("boy", f0, f1, 2.5, 120)])
    note(sid, L - 12, "boy", f"QUIET. 'BOY' (S {S(103)}): the turn eases {L - 12}-{L}, `braid` 0 -> 1 {L - 8}-{L + 4} (trails 4 f, no swing past); blink {f0 + 18}; breath 2.5 px")
    need(sid, "boy gate_34FR_low -> turn_house_34R (eased), reads braid 0-1, dy, blink")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = B(109); n = 10
    a, b = st("shut", "door", "the paper door shut"), st("open", "door", "slid open (eased: the door slides by blend)")
    c, d = st("offscreen", "boy", "behind the door (not drawn)"), st("peek_34FL", "boy", "his face in the doorway light, uncovered by the door (eased with it)")
    door = [hold(f0, a)] + ease_to(sid, "door", L, a, b, n=n, why="'VIS-it': the door slides open")
    boy = [hold(f0, c)] + ease_to(sid, "boy", L, c, d, n=n, why="his face appears as the door opens")
    exempt(sid, "door", f"must arrive on 'VIS-it' (S {S(109)}), 20 f after the cut: starts {L - n - f0} f after it"); exempt(sid, "boy", "with the door")
    light = [dict(f=f0, flood=0.0), dict(f=L - n, flood=0.0), dict(f=L + 10, ease="in_out_cubic", flood=1.0, why="warm daylight floods the floor, following the door")]
    beat(sid, 109, L, "door", "ease", "the door slides open and the boy's face appears (eased 10 f, arrives on the vowel); daylight floods the floor", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("lie_frail_34FR", "old", "his face low in the foreground"))], blinks=[L + 26]), "door": A(f0, door), "boy": A(f0, boy)}, light=light,
         loops=[breath("old", f0, f1, 2.0, 150), breath("boy", L, f1, 2.5, 120)])
    note(sid, L - n, "door + boy + light", f"QUIET. 'VIS-it' (S {S(109)}): door and boy eased {L - n}-{L} (10 f, the shortest quiet move: the word is 20 f after the cut), `flood` 0 -> 1 {L - n}-{L + 10}, held; old blink {L + 26}")
    need(sid, "door shut -> open (eased); boy offscreen -> peek_34FL (eased with the door: uncovered), dy; old lie_frail_34FR (dy, blink); st['light']['flood'] 0-1")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = B(113)
    a, b = st("close_34FL", "boy", "close in the doorway light; `pupil` 0-1 = the eye dots slide from the old man to the jupan"), st("close_eyes_jupan", "boy", "eyes on the jupan, one brow lifted (eased 10 f: the brow by blend)")
    boy = [hold(f0, a, pupil=0.0)] + chan(sid, "boy", "pupil", L - 13, L - 6, 0.0, 1.0, why="the eyes lead") + ease_to(sid, "boy", L, a, b, n=10, why="'RULE': one brow lifts")
    beat(sid, 113, L, "boy", "ease", "his eyes slide to the jupan (pupils lead, 7 f) and one brow lifts (eased 10 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"boy": A(f0, boy, blinks=[f1 - 26])}, loops=[breath("boy", f0, f1, 2.5, 120)])
    note(sid, L - 13, "boy", f"QUIET. 'RULE' (S {S(113)} hedge): `pupil` 0 -> 1 in_out {L - 13}-{L - 6} (a pupil slide, never a dissolve), the brow eases {L - 10}-{L}; braid still; blink {f1 - 26}")
    need(sid, "boy close_34FL reads pupil 0-1 -> close_eyes_jupan (eased: brow), dy, blink")

def s29():
    sid = "29"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), actors={"boy": A(f0, [hold(f0, st("sit_cross_34FR_high", "boy", "cross-legged by the mat; `braid` sine = a slow sway"))], blinks=[f0 + 26]),
         "old": A(f0, [hold(f0, st("lie_faceup_high", "old", "lying beside him under the quilt"))], blinks=[f0 + 48])},
         loops=[breath("boy", f0, f1, 2.5, 120), breath("old", f0, f1, 2.0, 150), zloop("actor:boy", "braid", f0, f1, 0.3, 90, why="the braid's slow settle-sway (-.3..+.3)")])
    note(sid, f0, "all", f"QUIET. No beat: breath (boy 2.5 / 120, old 2 / 150), the braid's slow sway; blinks boy {f0 + 26}, old {f0 + 48}")
    need(sid, "boy sit_cross_34FR_high reads braid, dy, blink; old lie_faceup_high (dy, blink)")

def s30():
    sid = "30"; f0, f1 = fr(sid); L = B(124); Lr = L + 3
    a, b = st("sit_tilt_34FL", "boy", "big at the right, head tilted"), st("ask_hand_34FL", "boy", "one ball hand raised by his face, the tilt deeper (eased 12 f)")
    c, d = st("pillow_near_34FR", "old", "his head low on the pillow, near left"), st("pillow_eyes_boy", "old", "his eyes turned to the boy (eased 10 f: pupils by blend)")
    boy = [hold(f0, a, braid=0.0)] + ease_to(sid, "boy", L, a, b, n=12, why="'QUES-tion': the hand rises") + [K(L - 8, braid=0.0), K(L + 4, ease="in_out_cubic", braid=1.0, why="braid trails 4 f")]
    old = [hold(f0, c)] + [K(Lr, ease="step", drawing=c, drawing_b=d, blend=0.0), K(Lr + 10, ease="in_out_cubic", blend=1.0, why="his eyes turn to the boy, 3 f after")]
    CHANGES.append(dict(sid=sid, actor="old", a=c, b=d, start=Lr, L=Lr + 10, end=Lr + 10, n=10, over=0.0, kind="react"))
    beat(sid, 124, L, "boy", "ease", "the boy raises one hand by his face, the tilt deepens (eased 12 f)", "beat", target=b)
    beat(sid, 124, Lr, "old", "reactstart", "the old man's eyes start to turn to him 3 f after the boy arrives (eased 10 f)", "react", target=d, act=L)
    shot(sid, camera=cam(sid, "push"), actors={"boy": A(f0, boy, blinks=[f0 + 20]), "old": A(f0, old, blinks=[f0 + 40])}, loops=[breath("boy", f0, f1, 2.5, 120), breath("old", f0, f1, 2.0, 150)])
    note(sid, L - 12, "boy + old", f"QUIET. 'QUES-tion' (S {S(124)}): the boy eases {L - 12}-{L}, `braid` trails {L - 8}-{L + 4}; the old man's eyes ease {Lr}-{Lr + 10} (react 3 f after); blinks boy {f0 + 20}, old {f0 + 40}")
    need(sid, "boy sit_tilt_34FL -> ask_hand_34FL (eased), reads braid, dy, blink; old pillow_near_34FR -> pillow_eyes_boy (eased: pupils), dy, blink")

# ====================================================================== G4: THE TIERS 31-34 (B)
def tier(sid, word, b_id, b_what, lvl, jup=None, old_swap=None, step_word=None, mouth_until=None):
    f0, f1 = fr(sid); L = G(word)
    a = st("tier_34FL", "boy", "THE BOY_TIER LOCK: chest-up front right, the jupan in his hands; mouth from the voice (his question); `braid` decaying swing")
    b = st(b_id, "boy", b_what)
    boy = [hold(f0, a)] + swap(sid, "boy", L, a, b, over=0.05, sn=6, why=f"'{WORDS[word]['w']}': tier drawing")
    beat(sid, word, L, "boy", "swap", f"G4: {b_what} (2 f, 1.05 -> 1 over 6 f)", "gag", target=b, gag="G4")
    acts = {"boy": None}
    j0 = st("in_boy_hands", "jupan", "in the boy's hands (reads the jupan state)")
    jk = [hold(f0, j0)]
    if jup:
        jk += swap(sid, "jupan", L, j0, st(jup, "jupan", "the boy's sum: three year beads up, the months swept down")) + [K(L - 1, ticks=0.0), K(L, ease="step", ticks=1.0), K(L + 2, ease="step", ticks=2.0), K(L + 8, ease="step", ticks=0.0)]
        beat(sid, word, L, "jupan", "swap", "the beads go to 3+0 with the swap (two ink ticks)", "gag", target=jup)
    o0 = st("pillow_bg_34FR", "old", "lying in the background left; reacts only with his eyes: `pupil` 0-1 toward the boy")
    if old_swap:
        ok = [hold(f0, o0, pupil=0.66)] + swap(sid, "old", L + 3, o0, st(old_swap, "old", "the glow reaches his face, his eyes on the boy"), over=0.0, why="the glow reaches him, 3 f after", kind="react")
        beat(sid, word, L + 3, "old", "swap", "the glow reaches the old man's face (3 f after the boy)", "react", target=old_swap, act=L)
    else:
        p0 = {"31": 0.0, "32": 0.33}[sid]
        ok = [hold(f0, o0, pupil=p0)] + chan(sid, "old", "pupil", L + 3, L + 9, p0, p0 + 0.33, why="his eyes edge toward the boy, 3 f after", kind="react")
    tl = [dict(f=f0, tier=lvl[0])] + ([dict(f=L, tier=lvl[0]), dict(f=L + 10, ease="in_out_cubic", tier=lvl[1], why="the tier's light step, 10 f, held")] if lvl[1] != lvl[0] else [])
    if lvl[1] != lvl[0]: MOVES.append(dict(sid=sid, actor="light", ch="tier", start=L, L=L + 10, kind="light"))
    if step_word: beat(sid, None, f0, "light", "light", f"G4: the tier steps up on the cut on '{step_word}' (closer framing + the light at {lvl[0]})", "free", ch="tier", v=lvl[0])
    mouth = mouth_track(f0, f1)
    if mouth_until: mouth = [m for m in mouth if m[0] < mouth_until] + [[mouth_until, None]]
    shot(sid, camera=cam(sid, "push", z_start={"31": 1.0, "32": 1.05, "33": 1.10}[sid]), actors={"boy": A(f0, boy, blinks=[f0 + 18] if sid == "31" else [], mouth=mouth), "old": A(f0, ok), "jupan": A(f0, jk)},
         light=tl, loops=[breath("boy", f0, f1, 2.5, 120), breath("old", f0, f1, 2.0, 150), loop("actor:boy", "braid", L + 4, L + 28, 1.0, 12, decay=0.12, why="the braid swings after the swap, 2 decaying wiggles")])
    note(sid, f0, "camera", f"G4 tier lock: opens at {CAMS[sid]['z0']} (31 1.0, 32 1.05, 33 1.10: each tier one step closer by the cut) and drifts in at {CAMS[sid]['pct_per_s']} %/s; light `tier` {lvl[0]} at the cut")
    note(sid, L, "boy", f"'{WORDS[word]['w']}' (S {S(word)}) + 1: {b_id} on {L} (2 f, 1.05 -> 1 by {L + 7}); `braid` 2 decaying wiggles {L + 4}-{L + 28}; light `tier` {lvl[0]} -> {lvl[1]} in_out {L}-{L + 10}" + (f"; the jupan reads {jup} from {L}" if jup else ""))
    note(sid, L + 3, "old", ("the glow reaches him: " + old_swap + f" on {L + 3} (2 f, react)") if old_swap else f"his eyes edge toward the boy: `pupil` +.33 eased {L + 3}-{L + 9} (react)")
    note(sid, f0, "boy mouth", "the boy speaks his question: mouth open / mid / shut from the voice (150-900 Hz under -30 dB = shut), on a 2 f grid" + (f", until {mouth_until}; then None (the drawing's closed clever smile while the voice finishes)" if mouth_until else ""))
    need(sid, f"boy tier_34FL -> {b_id} reads mouth, braid, dy, blink; old pillow_bg_34FR reads pupil" + (f" -> {old_swap}" if old_swap else "") + f"; jupan in_boy_hands" + (f" -> {jup} reads ticks" if jup else "") + "; st['light']['tier'] 0-1 (grey -> warm glow -> white-gold)")

def s31(): tier("31", 127, "tier1_beads_up", "on 'ONCE' he pushes the year beads up to THREE and sweeps the months down", (0.0, 0.25), jup="y3m0")
def s32(): tier("32", 131, "tier2_show", "on 'YEARS' he raises the jupan to show it; a soft warm glow round his head", (0.5, 0.6), step_word="three")
def s33(): tier("33", 136, "tier3_clever", "on 'GET' his tilt straightens: chin level, half-lidded clever eyes, a small closed smile", (0.75, 0.85), old_swap="pillow_bg_lit", step_word="how many", mouth_until=G(136))

def s34():
    sid = "34"; f0, f1 = fr(sid); L = G(140); n = 12
    a, b = st("tier3_glow", "door", "the door glowing behind him"), st("tier4_blaze", "door", "white-gold, rays fanning from his head (eased 12 f: cross-fade the light by blend)")
    door = [hold(f0, a), K(L, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L + n, ease="in_out_cubic", blend=1.0, why="'TWICE': the blaze")]
    CHANGES.append(dict(sid=sid, actor="door", a=a, b=b, start=L, L=L + n, end=L + n, n=n, over=0.0, kind="eased"))
    exempt(sid, "door", f"the lead's 'twice' vowel (S {S(140)}) is {L - f0} f after the cut")
    light = [dict(f=f0, tier=0.85), dict(f=L, tier=0.85), dict(f=L + n, ease="in_out_cubic", tier=1.0, why="TIER 4: white-gold")]
    MOVES.append(dict(sid=sid, actor="light", ch="tier", start=L, L=L + n, kind="light"))
    beat(sid, 140, L, "light", "lightstart", "G4 REVEAL: the rays grow and the door goes white-gold, starting on the vowel of 'TWICE' (eased 12 f, held through the pause)", "gag", ch="tier", gag="G4")
    by = st("tier4_arm_out_low", "boy", "the jupan held out at arm's length, six beads up; mouth from the voice ('twice?')")
    shot(sid, camera=cam(sid, "push"), actors={"boy": A(f0, [hold(f0, by)], mouth=mouth_track(f0, f1) ), "jupan": A(f0, [hold(f0, st("held_out_y6", "jupan", "six year beads up, held out to the lens"))]),
         "quilt": A(f0, [hold(f0, st("near_edge", "quilt", "the quilt's edge in the near foreground"))]), "door": A(f0, door)}, light=light,
         loops=[breath("boy", f0, f1, 2.5, 120), saw("bg:rays", "turn", f0, f1, 3600, "the rays turn 6 deg a second (turn 0-1 = 360 deg)")])
    note(sid, L, "door + light", f"'TWICE' (S {S(140)}; lead 3263) + 1: the blaze STARTS on {L}: door tier3_glow -> tier4_blaze eased {L}-{L + n}, `tier` .85 -> 1 with it, then held through the 0.9 s pause (breath, the rays turning, the drift). The boy speaks 'twice?' (mouth from the voice). No blink: the reveal hold")
    need(sid, "boy tier4_arm_out_low reads mouth, dy; jupan held_out_y6, quilt near_edge static; door tier3_glow -> tier4_blaze (eased: cross-fade); st['light']['tier']; bg rays turn (saw 0-1 = 360 deg)")

# ====================================================================== G5b: EYES, WIDE, THE QUILT 35-37 (B)
def s35():
    sid = "35"; f0, f1 = fr(sid); L = B(144); fz = L + 12
    a, b = st("pillow_close_34FR", "old", "close on the pillow, white-gold light on him"), st("pillow_eyes_jupan", "old", "the eye dots slid from the ceiling to the jupan (eased 10 f: pupils by blend)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=10, why="'EYES': the eye dots slide to the jupan")
    beat(sid, 144, L, "old", "ease", "his eye dots slide from the ceiling to the jupan (eased 10 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[f0 + 18]), "jupan": A(f0, [hold(f0, st("corner_end", "jupan", "its end in the corner"))])},
         loops=[breath("old", f0, fz, 2.0, 150)])
    note(sid, L - 10, "old", f"'EYES' (S {S(144)}): the pupils slide {L - 10}-{L}; blink {f0 + 18}. FREEZE before the main turn: his breath ends on a zero at {fz}; from {fz} to the cut {f1} ({f1 - fz} f) nothing moves but the drift")
    need(sid, "old pillow_close_34FR -> pillow_eyes_jupan (eased: pupils), dy, blink; jupan corner_end static")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = G(146)
    o = st("bolt_upright_low_34FL", "old", "bolt upright, eyes wide and round, pink cheeks back; `brows` 0-1 = the long white brows shooting up (lerp)")
    old = [hold(f0, o, brows=0.0), K(L - 1, brows=0.0), K(L, ease="linear", brows=0.6), K(L + 1, ease="linear", brows=1.08), K(L + 7, ease="in_out_cubic", brows=1.0, why="the brows settle")]
    CHANGES.append(dict(sid=sid, actor="old", a=o, b="brows", start=L - 1, L=L, end=L + 7, n=2, over=0.08, kind="swap"))
    exempt(sid, "old", f"the brows land on the vowel of 'WIDE' (S {S(146)}), {L - f0} f after the cut: the cut and the brows are one hit")
    beat(sid, 146, L, "old", "chan", "G5b MAIN TURN: the brows shoot up on the vowel of 'WIDE' (2 f, 1.08 -> 1 over 6 f), the cut 7 f before it is the hit", "gag", ch="brows", v=0.6, gag="G5b")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old), "quilt": A(f0, [hold(f0, st("at_waist", "quilt", "fallen to his waist"))])}, loops=[breath("old", L + 8, f1, 2.5, 120)])
    note(sid, f0, "old", f"THE MAIN TURN is the hard cut on {f0} (the Director's, the start of 'wide'). The lead asked for the cut on the vowel (3436-3437): the cut stays where the shot list puts it and the brows `brows` 0 -> .6 -> 1.08 land on {L} (S {S(146)} + 1), settling to 1 by {L + 7}. Then still: breath 2.5 px from {L + 8}; no blink (shocked)")
    need(sid, "old bolt_upright_low_34FL reads brows 0-1 (brow height), dy; quilt at_waist static")

def s37():
    sid = "37"; f0, f1 = fr(sid); L = G(151)
    qa, qb = st("flying", "quilt", "flung up and off: `arc` 0-1 on its parabola (uniform t), `rot_add`, `flutter` -1..1"), st("on_boy", "quilt", "landed over the boy: the lump")
    ba, bb = st("seated_surprised_34FL", "boy", "seated, surprised (no blink)"), st("under_quilt_hand_up", "boy", "under the quilt: one ball hand up holding the jupan; `ribbon` wiggle")
    oa, ob = st("fling_quilt_34FR", "old", "the fling follow-through (held)"), st("rise_one_knee_34FR", "old", "up on one knee, eager")
    quilt = [hold(f0, qa)] + arc_keys(sid, "quilt", f0, L - 1, spin=-25.0, why="the quilt flies from his hands to the boy") + swap(sid, "quilt", L, qa, qb, over=0.04, sn=4, why="'BLAN-ket': it lands on the boy")
    boy = [hold(f0, ba)] + swap(sid, "boy", L, ba, bb, over=0.05, sn=6, why="under the quilt, hand up")
    old = [hold(f0, oa)] + swap(sid, "old", L, oa, ob, over=0.05, sn=6, why="up on one knee")
    exempt(sid, "quilt", "flung at the cut (the Director: the fling is the cut)")
    for a_, t in (("quilt", qb), ("boy", bb), ("old", ob)): beat(sid, 151, L, a_, "swap", f"G5b: {t} on 'BLAN-ket' (all three on one frame)", "gag", target=t, gag="G5b" if a_ == "quilt" else None)
    shot(sid, camera=cam(sid, "pull"), actors={"quilt": A(f0, quilt), "boy": A(f0, boy), "old": A(f0, old)},
         loops=[zloop("actor:quilt", "flutter", f0, L - 1, 1.0, 18, why="the cloth flutters in flight"), loop("actor:boy", "ribbon", L + 2, L + 22, 1.0, 10, decay=0.15, why="the ribbon wiggles twice"),
                breath("old", L + 8, f1, 2.5, 120)])
    note(sid, f0, "quilt", f"Flung at the cut: `arc` 0 -> 1 every frame {f0}-{L - 1} (uniform t on the Artist's parabola from his hands up and over onto the boy), `rot_add` 0 -> -25 deg, `flutter` sine 18 f")
    note(sid, L, "quilt + boy + old", f"'BLAN-ket' (S {S(151)}) + 1: on {L} the quilt lands on the boy (1.04 -> 1 over 4 f), the boy becomes the lump with one hand up holding the jupan (1.05 -> 1), the old man is up on one knee (1.05 -> 1): one frame, one hit; the ribbon wiggles twice {L + 2}-{L + 22}; then held {f1 - L} f")
    need(sid, "quilt flying reads arc (parabola), rot_add, flutter -> on_boy; boy seated_surprised_34FL -> under_quilt_hand_up reads ribbon; old fling_quilt_34FR -> rise_one_knee_34FR (dy)")

# ====================================================================== G6: THE ROLLS 38-46
def s38():
    sid = "38"; f0, f1 = fr(sid); L = G(157)
    a, b = st("midword_bg", "son", "behind him, mid-sentence (mouth flap)"), st("turn_watch_34L", "son", "his whole body turned to watch him go, mouth open")
    son = [hold(f0, a)] + swap(sid, "son", L, a, b, over=0.05, sn=6, why="'HILL': the son turns to watch")
    beat(sid, 157, L, "son", "swap", "G6: the son turns his whole body to watch him go (2 f, 1.05 -> 1)", "gag", target=b, gag="G6")
    o = st("stride_34FR_low", "old", "striding toward the lens in white bed clothes, barefoot, chin up: `step` saw (2 stride drawings), `dy` bob")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, o, stains=0)]), "son": A(f0, son, mouth=flap(f0, L, rest="open"))}, travel=[dict(target="lane_bg", f0=f0, f1=f1 - 1)],
         loops=[saw("actor:old", "step", f0, f1, 24, "2 stride drawings, 12 f each"), loop("actor:old", "dy", f0, f1, 3.0, 12, why="stride bob 3 px, lowest on each contact"), breath("son", f0, f1, 2.5, 120)])
    note(sid, f0, "old", f"Striding at the cut: `step` saw 24 f (12 f a stride), bob 3 px on 12 f, the lane slides with `travel['lane_bg']`; eager: no blink")
    note(sid, L, "son", f"'HILL' (S {S(157)}) + 1: turn_watch_34L on {L} (2 f, 1.05 -> 1); his mouth flaps (pantomime) to {L}, then held 'open'")
    need(sid, "old stride_34FR_low reads step (saw), dy, stains 0; son midword_bg reads mouth -> turn_watch_34L (dy); st['travel']['lane_bg']")

def s39():
    sid = "39"; f0, f1 = fr(sid); L = G(161); L1 = L - 6
    a = st("trust_stand_34FL_low", "old", "arms crossed on his chest, eyes shut, a serene smile, backlit")
    m = st("trust_fall_30", "old", "ADD: the same plank tipped back 30 degrees (the middle of the Director's three drawings)")
    b = st("trust_fall_70", "old", "the plank at 70 degrees, held through the pause")
    old = [hold(f0, a)] + windup(L1, n=6, dy=-3.0, why="a tiny rise onto the heels before the tip") + swap(sid, "old", L1, a, m, over=0.0, why="the tip: 30 deg") + \
          swap(sid, "old", L, m, b, over=0.04, sn=4, why="'FALL': 70 deg, held")
    beat(sid, None, L1, "old", "swap", "the stiff tip starts: 30 degrees (6 f before the vowel; the Director's 3 drawings over 12 f)", "free", target=m)
    beat(sid, 161, L, "old", "swap", "G6 TRUST FALL: the plank at 70 degrees on 'FALL' (1.04 -> 1 over 4 f), held through the pause", "gag", target=b, gag="G6")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old), "stone": A(f0, [hold(f0, st("at_heel", "stone", "at his heel"))])},
         loops=[breath("old", f0, L1 - 8, 2.5, 120), zloop("actor:old", "flutter", L + 6, f1, 1.0, 40, why="the bed clothes stir in the breeze while he hangs at 70 (the only life in the hold)")])
    note(sid, L1 - 7, "old", f"Serene stand, breath ending on a zero at {L1 - 8}; wind-up dy 0 -> -3 px out_cubic {L1 - 7}-{L1 - 1} (onto the heels); trust_fall_30 (ADD) on {L1}; trust_fall_70 on {L} ('FALL' S {S(161)} + 1; 1.04 -> 1 over 4 f); the three drawings stepped, no in-betweens")
    note(sid, L + 6, "old", f"held at 70 degrees {L}-{f1 - 1} ({f1 - L} f, through the pause): only `flutter` (the clothes, 40 f) and the drift; eyes shut: no blink")
    need(sid, "old trust_stand_34FL_low -> ADD trust_fall_30 -> trust_fall_70 reads dy, flutter; stone at_heel static")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = G(169)
    a, b = st("roll_laugh_cycle", "old", "log-rolling toward the lens, laughing: drawing = floor(`roll` / 90) % 4; `path` 0-1; `stains` 1"), st("roll_land_bounce", "old", "landed flat at the bottom of the frame, laughing; one bounce on `dy`")
    rk, rend = path_roll(sid, "old", f0, L - 1, lambda t: 0.3 * t + 0.7 * t * t, land360=True, why="the second roll, laughing")
    old = [hold(f0, a, stains=1)] + rk + contact(sid, "old", L, a, b, why="'BOT-tom': he lands") + [K(L - 1, dy=0.0), K(L + 3, ease="out_cubic", dy=-10.0), K(L + 8, ease="in_cubic", dy=0.0, why="one bounce, 8 f")]
    exempt(sid, "old", "rolling at the cut")
    beat(sid, 169, L, "old", "contact", "G6: he lands flat at the bottom of the frame on 'BOT-tom' and bounces once (8 f), the stain clear", "gag", target=b, gag="G6")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old, mouth=flap(L + 8, f1, ("open", "mid"), every=6))},
         loops=[zloop("actor:old", "bob", L + 10, f1, 1.0, 12, why="the laugh bob (-1..1 = 1.5 px)")])
    note(sid, f0, "old", f"Rolling at the cut: `path` 0.3 t + 0.7 t^2 {f0}-{L - 1}, `roll` 0 -> {rend:.0f} deg (45 deg a frame at the end), stains 1")
    note(sid, L, "old", f"'BOT-tom' (S {S(169)}) + 1: roll_land_bounce on {L} (contact), dy 0 -> -10 ({L + 3}, out_cubic) -> 0 ({L + 8}, in_cubic): one bounce; laughing: mouth open / mid every 6 f from {L + 8}, `bob` from {L + 10}; held {f1 - L} f")
    need(sid, "old roll_laugh_cycle reads path, roll, stains -> roll_land_bounce reads dy, mouth (open/mid/shut), bob")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = G(172)
    o = st("climb_all_fours_cycle", "old", "scrambling up on all fours, grinning: `step` saw = 4 drawings on twos; `path` 0-1 up-left")
    a, b = st("walk_up_34FL", "jige_farmer", "walking up the path with the jige: `step` saw, dy bob"), st("turn_watch_34FR", "jige_farmer", "his whole body turned to watch")
    fm = [hold(f0, a)] + swap(sid, "jige_farmer", L, a, b, over=0.05, sn=6, why="'UP': the farmer turns to watch")
    beat(sid, 172, L, "jige_farmer", "swap", "G6: the jige farmer turns his whole body to watch (2 f, 1.05 -> 1)", "gag", target=b, gag="G6")
    old = [hold(f0, o, stains=1)] + chan(sid, "old", "path", f0, f1 - 1, 0.0, 1.0, ease="linear", why="he scrambles up-left past the farmer", kind="path")
    exempt(sid, "old", "climbing at the cut")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old), "jige_farmer": A(f0, fm)},
         loops=[saw("actor:old", "step", f0, f1, 8, "climb: 4 drawings on twos"), saw("actor:jige_farmer", "step", f0, L - 1, 30, "2 step drawings"), zloop("actor:jige_farmer", "dy", f0, L - 1, 2.0, 15, why="step bob, ends on a zero at the turn"),
                breath("jige_farmer", L + 8, f1, 2.5, 135)])
    note(sid, f0, "old", f"Climbing at the cut: `step` saw 8 f (4 drawings on twos), `path` 0 -> 1 linear {f0}-{f1 - 1} (up-left, overtaking the farmer), stains 1")
    note(sid, L, "jige_farmer", f"walks (`step` 30 f, bob 2 px ending on a zero) until {L - 1}; 'UP' (S {S(172)}) + 1: turn_watch_34FR on {L}")
    need(sid, "old climb_all_fours_cycle reads step (saw: 4 drawings), path 0-1, stains; jige_farmer walk_up_34FL reads step, dy -> turn_watch_34FR")

ROLLKIND = {"42": "roll 2: a straight log roll", "43": "roll 3: a forward somersault (roll = the tumble angle)", "44": "roll 4: a cartwheel, arms and legs out like a star"}
def montage(sid, word, b_id, j_id=None, extra=None):
    f0, f1 = fr(sid); L = G(word)
    a, b = st("mont_jupan_34FL", "boy", "THE MONTAGE LOCK: chest-up big in the foreground right by the stone, the jupan in both hands"), st(b_id, "boy", {"mont_clack": "clacks three beads up (2 drawn ink ticks on the jupan)", "mont_full_look": "goes to clack and finds the rod full; looks at it"}[b_id])
    boy = [hold(f0, a, peddler=0.0)] + swap(sid, "boy", L, a, b, over=0.05, sn=6, why=f"'a-GAIN': {b_id}")
    beat(sid, word, L, "boy", "swap", f"G6: {b_id} on 'a-GAIN' (2 f, 1.05 -> 1 over 6 f)", "gag", target=b, gag="G6")
    j0 = st("boy_hands", "jupan", "in the boy's hands (reads the jupan state of the cut)")
    jup = [hold(f0, j0)]
    if j_id:
        jup += swap(sid, "jupan", L, j0, st(j_id, "jupan", "three more year beads up"), over=0.0) + [K(L - 1, ticks=0.0), K(L, ease="step", ticks=1.0), K(L + 2, ease="step", ticks=2.0), K(L + 8, ease="step", ticks=0.0)]
        beat(sid, word, L, "jupan", "swap", f"the jupan reads {j_id} (two ink ticks)", "gag", target=j_id)
    stn = SHOT[sid]["state"]["stains"]
    o = st("roll_far", "old", "small, rolling down the slope behind the boy: `path` 0-1 from the lower-left frame edge (0 = still below the edge) to the foot among the villagers (1 = behind their front row); `roll` deg = the body's turn (drawing by floor(roll / 90) % 4); `stains`")
    if sid == "44":
        r1, e1 = path_roll(sid, "old", f0, 4180, lambda t: t * t * (3 - 2 * t), why="roll 4: the cartwheel")
        r2, e2 = path_roll(sid, "old", 4189, f1 - 1, lambda t: 0.85 * t * t, roll0=0.0, why="roll 5 enters from the lower-left edge on 'a-GAIN'")
        ok_ = r1 + [K(4188, ease="step", path=1.0, roll=round(e1, 2))] + r2
    else:
        ok_, e1 = path_roll(sid, "old", f0, f1 - 1, lambda t: t * t * (3 - 2 * t), why=ROLLKIND[sid])
    exempt(sid, "old", "the rolls run across the jump cuts")
    if L - 1 - f0 < 15: exempt(sid, "boy", f"a jump cut on the same locked framing (nothing to re-read): 'a-GAIN' (S {S(word)}) is {L - 1 - f0} f after it"); exempt(sid, "jupan", "with the boy")
    acts = {"boy": A(f0, boy + (extra or []), blinks=[]), "old": A(f0, [hold(f0, o, stains=stn)] + ok_), "jupan": A(f0, jup)}
    shot(sid, camera=cam(sid, "push", z_start=MONT_Z, about=[540, 760]), actors=acts,
         loops=[breath("boy", f0, f1, 2.5, 120), saw("bg:villagers", "cheer", f0, f1, 12, "the villagers at the foot: 2 cheer drawings, 6 f each (small)")])
    note(sid, f0, "all", f"THE MONTAGE LOCK: every jump cut opens on the same framing ({MONT_Z} about [540, 760]) and drifts the same; {ROLLKIND[sid]}: `path` smoothstep 0 -> 1, `roll` 0 -> {e1:.0f} deg, keyed every frame; stains {stn}; villagers' cheer saw 12 f")
    note(sid, L, "boy", f"'a-GAIN' (S {S(word)}; lead {WORDS[word]['f0']} = the word start) + 1: {b_id} on {L} (1.05 -> 1 by {L + 7})" + (f"; the jupan reads {j_id}, `ticks` 1 / 2 / gone {L}/{L + 2}/{L + 8}" if j_id else ""))
    need(sid, f"boy mont_jupan_34FL -> {b_id} (dy); jupan boy_hands" + (f" -> {j_id} reads ticks" if j_id else "") + f"; old roll_far reads path, roll, stains {stn}; bg villagers cheer")
    return L

def s42(): montage("42", 174, "mont_clack", "y9")
def s43(): montage("43", 175, "mont_clack", "y12")
def s44():
    sid = "44"; CUR["sid"] = sid; L2 = G(179); Lp = L2 - 6
    ex = chan(sid, "boy", "peddler", Lp - 12, Lp, 0.0, 1.0, ease="out_cubic", why="the peddler's ball hand (sleeve and pack strap) slides in from the right edge with the second jupan", kind="enter") + \
         swap(sid, "boy", L2, "mont_full_look", st("mont_second_jupan", "boy", "the second jupan in his hands, clacking three up on it; the peddler's hand still at the edge"), over=0.05, sn=6, why="'a-GAIN': the second jupan") + \
         chan(sid, "boy", "peddler", L2 + 6, L2 + 20, 1.0, 0.0, ease="in_cubic", why="the hand leaves (slow, then quicker)", kind="exit")
    CUR["sid"] = sid
    L1 = montage("44", 177, "mont_full_look", None, extra=ex)
    jup = shots[sid]["actors"]["jupan"]["keys"]
    jup += swap(sid, "jupan", L2, "boy_hands", st("y12_second3", "jupan", "the full jupan + the second one with three beads up"), over=0.0) + [K(L2 - 1, ticks=0.0), K(L2, ease="step", ticks=1.0), K(L2 + 2, ease="step", ticks=2.0), K(L2 + 8, ease="step", ticks=0.0)]
    jup.sort(key=lambda k: k["f"])
    beat(sid, 179, L2, "boy", "swap", "G6: the peddler's hand hands him a second jupan; he clacks three up on it", "gag", target="mont_second_jupan", gag="G6")
    beat(sid, 179, L2, "jupan", "swap", "the jupan reads 12 + 3 (two ink ticks)", "gag", target="y12_second3")
    note(sid, Lp - 12, "boy", f"`peddler` 0 -> 1 out_cubic {Lp - 12}-{Lp} (the hand enters from the right edge, sleeve and pack strap); 'a-GAIN' (S {S(179)}) + 1: mont_second_jupan on {L2}; `peddler` 1 -> 0 in_cubic {L2 + 6}-{L2 + 20} (it leaves). Roll 4 (cartwheel) ends behind the crowd at 4180; roll 5 (a log roll) enters from the lower-left edge on {L2} (`path` 0 on 4189 = still below the edge)")
    need(sid, "boy reads peddler 0-1 (the peddler's hand from the right edge), mont_full_look -> mont_second_jupan; jupan -> y12_second3")

def s45():
    sid = "45"; f0, f1 = fr(sid); L = G(181)
    a, b = st("angel_cycle_2", "old", "TOPDOWN_LOCK on the grass, laughing, the snow angel: `sweep` saw = 2 drawings (8 f each); mouth open / mid"), st("angel_laugh_louder", "old", "the laugh wider, head back a little (2 sweep drawings too)")
    old = [hold(f0, a, stains=3)] + swap(sid, "old", L, a, b, over=0.05, sn=6, why="'LOU-der': the laugh opens wider")
    USED.add(180)
    beat(sid, None, f0, "old", "cut", "G6: the cut on 'LAUGH-ing' (S 4224) lands him flat in the countdown pose, laughing (the lead's 4222)", "free", target=a, gag="G6")
    beat(sid, 181, L, "old", "swap", "G6: the louder laugh on 'LOU-der' (2 f, 1.05 -> 1)", "gag", target=b, gag="G6")
    mouth = flap(f0, L, ("open", "mid"), every=6) + flap(L, f1, ("wide", "open"), every=6)
    shot(sid, camera=cam(sid, "push", z_start=TOPDOWN_Z), actors={"old": A(f0, old, mouth=mouth)},
         loops=[saw("actor:old", "sweep", f0, f1, 16, "the snow angel: 2 drawings, 8 f each"), loop("actor:old", "bob", f0, f1, 1.0, 12, why="the laugh bob (-1..1 = 1.5 px)"), saw("bg:grass", "flick", f0, f1, 24, "grass blades flick")])
    note(sid, f0, "old", f"The cut on 'LAUGH-ing' is the beat: flat in the countdown's top-down lock ({TOPDOWN_Z}, the same framing as 4 and 21-23), laughing: `sweep` saw 16 f (2 drawings), mouth open / mid every 6 f, `bob` 12 f; eyes crescents: no blink")
    note(sid, L, "old", f"'LOU-der' (S {S(181)}) + 1: angel_laugh_louder on {L} (1.05 -> 1 by {L + 7}); mouth wide / open from {L}")
    need(sid, "old angel_cycle_2 -> angel_laugh_louder reads sweep (saw), mouth (open/mid/wide/shut), bob, stains 3; bg grass flick")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = 4338
    o = st("roll_in_far", "old", "small, rolling in to the bottom: `path` 0-1, `roll` deg; at rest from 4356, laughing (`bob`)")
    rk, e1 = path_roll(sid, "old", f0, 4356, lambda t: 1 - (1 - t) ** 2, peak=40.0, land360=True, why="he rolls in to the foot and stops")
    exempt(sid, "old", "rolling at the cut")
    light = [dict(f=f0, sunset=0.0), dict(f=L, sunset=0.0), dict(f=L + 30, ease="in_out_cubic", sunset=1.0, why="sunset amber, 30 f, held: the comedy ends")]
    MOVES.append(dict(sid=sid, actor="light", ch="sunset", start=L, L=L + 30, kind="light"))
    USED.add(183)
    beat(sid, None, L, "light", "lightstart", "the light starts to warm to sunset amber ('TIME' + 21 = the Director's 4338; eased 30 f; held through the pause)", "free", ch="sunset")
    shot(sid, camera=cam(sid, "pull"), actors={"boy": A(f0, [hold(f0, st("cheer_two_jupans_34FL", "boy", "at the front holding up TWO jupans, cheering: `cheer` saw (2 arm drawings)"))], blinks=[f0 + 22]),
         "villagers": A(f0, [hold(f0, st("rows_cheering", "villagers", "the village in rows, cheering: `cheer` saw"))]), "old": A(f0, [hold(f0, o, stains=3)] + rk)}, light=light,
         loops=[saw("actor:boy", "cheer", f0, f1, 12, "2 cheer drawings, 6 f each"), saw("actor:villagers", "cheer", f0, f1, 18, "2 cheer drawings, 9 f each (out of step with the boy)"),
                zloop("actor:old", "bob", 4360, f1, 1.0, 12, why="laughing at rest")])
    note(sid, f0, "old", f"Rolling in at the cut: `path` 1 - (1 - t)^2 {f0}-4356 (slowing to rest at the foot), `roll` 0 -> {e1:.0f} deg; then laughing (`bob`)")
    note(sid, L, "light", f"`sunset` 0 -> 1 in_out {L}-{L + 30} (the Director's frame, 'TIME' S {S(183)} + 21; fit in linear light), held; the cheering loops on 12 / 18 f; boy blink {f0 + 22}")
    need(sid, "boy cheer_two_jupans_34FL reads cheer (saw), dy, blink; villagers rows_cheering reads cheer; old roll_in_far reads path, roll, bob, stains 3; st['light']['sunset']")

# ====================================================================== QUIET Q3: 47-60, sincere
def s47():
    sid = "47"; f0, f1 = fr(sid); L = B(188); npull = 110
    cx, cy = SHOT[sid]["camera"]["about"]; span = DRIFT_PX / mean_dist(cx, cy) * (f1 - 1 - f0); amp = 1.35 - (1.0 + span)
    a, b = st("grown_sit_34FL", "boy", "the grown boy on the maru"), st("grown_turn_smile", "boy", "turned to him, smiling (eased 14 f)")
    boy = [hold(f0, a)] + ease_to(sid, "boy", L, a, b, n=14, why="'HAP-py': he turns and smiles")
    beat(sid, 188, L, "boy", "ease", "the grown boy turns to him and smiles (eased 14 f, no overshoot)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull", extra=lambda f: amp * (1 - outc((f - f0) / npull))),
         actors={"old": A(f0, [hold(f0, st("porch_sit_later_34FR", "old", "whiter, smiling on the porch"))], blinks=[f0 + 30]), "boy": A(f0, boy, blinks=[f0 + 44]),
                 "jupan": A(f0, [hold(f0, st("knee_full", "jupan", "on his knee, every bead up"))])},
         loops=[breath("old", f0, f1, 2.5, 135), breath("boy", f0, f1, 2.5, 120, phase=math.pi)])
    note(sid, f0, "camera", f"QUIET (lead: from 'He lived a long, happy life'). The sincere pull: {CAMS[sid]['z0']} -> 1.0, an out_cubic pull of {amp:.3f} over {npull} f (fast off the cut, slowing) on top of a linear drift; it never stops (>= 0.5 px a frame), and the last {f1 - f0 - npull} f are drift only")
    note(sid, L - 14, "boy", f"'HAP-py' (S {S(188)}): the turn eases {L - 14}-{L}; blinks old {f0 + 30}, {f1 - 30}, boy {f0 + 44}; breath both")
    need(sid, "old porch_sit_later_34FR (dy, blink); boy grown_sit_34FL -> grown_turn_smile (eased), dy, blink; jupan knee_full static")

def s48():
    sid = "48"; f0, f1 = fr(sid); La, Lw = B(192), B(193); Ls = Lw + 21
    light = [dict(f=f0, season=0.0), dict(f=La, season=0.0), dict(f=La + 14, ease="in_out_cubic", season=1.0, why="autumn"), dict(f=Lw, season=1.0), dict(f=Lw + 14, ease="in_out_cubic", season=2.0, why="winter"),
             dict(f=Ls, season=2.0), dict(f=Ls + 14, ease="in_out_cubic", season=3.0, why="spring")]
    for s0 in (La, Lw, Ls): MOVES.append(dict(sid=sid, actor="light", ch="season", start=s0, L=s0 + 14, kind="light"))
    beat(sid, 192, La, "light", "lightstart", "autumn: the slope starts to turn red-gold (eased 14 f)", "beat", ch="season")
    beat(sid, 193, Lw, "light", "lightfrom", "winter: snow on the slope starts (eased 14 f; season 1 -> 2)", "beat", ch="season", v=1.0)
    tag, Lt = tag_in(sid, "tag_gross")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("stand_look_hill_34RR_later", "old", "chest-up at the stream, looking at the hill (stays)"))], blinks=[f0 + 30])}, light=light,
         overlays=[tag], loops=[breath("old", f0, f1, 2.5, 135), saw("bg:stream", "flow", f0, f1, 90, "the stream")])
    note(sid, La, "light", f"QUIET. `season` 0 summer -> 1 autumn in_out {La}-{La + 14} ('NEV-er' S {S(192)} hedge), -> 2 winter {Lw}-{Lw + 14} ('CHANGED' S {S(193)}), -> 3 spring {Ls}-{Ls + 14} (21 f later; the Director's +30 would start 20 f before the cut); each season keeps 45 %+ of summer's brightness; he stays (breath, blinks {f0 + 30})")
    note(sid, f0, "tag_gross", f"slides in from the left {f0}-{Lt} (10 f, out_cubic)")
    need(sid, "old stand_look_hill_34RR_later (dy, blink); st['light']['season'] 0-3 (summer, autumn, winter, spring; lerp between); tag_gross p 0-1 slide; bg stream")

def s49():
    sid = "49"; f0, f1 = fr(sid); L = B(198)
    a, b = st("stone_stand_later_34FL", "old", "standing by the stone, looking down the slope"), st("stone_smile_later", "old", "a small calm smile (eased 14 f)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=14, why="'READ': a small calm smile")
    beat(sid, 198, L, "old", "ease", "a small calm smile (eased 14 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[L + 50]), "stone": A(f0, [hold(f0, st("at_feet", "stone", "at his feet"))])},
         overlays=[dict(tag_carry(sid, "tag_gross"), f_out=4797, out={"kind": "fade", "frames": 10, "ease": "in_cubic"})], loops=[breath("old", f0, f1, 2.5, 135)])
    note(sid, L - 14, "old", f"QUIET. 'READ' (S {S(198)} hedge): the smile eases {L - 14}-{L}; blink {L + 50}; tag_gross fades out 4787-4797")
    need(sid, "old stone_stand_later_34FL -> stone_smile_later (eased), dy, blink; stone at_feet static; tag_gross static, out_p fade")

def s50():
    sid = "50"; f0, f1 = fr(sid); L = B(206)
    light = [dict(f=f0, dark=0.0), dict(f=L, dark=0.0), dict(f=L + 20, ease="in_out_cubic", dark=1.0, why="the door's last light goes out (cool dark, mean kept above 30)")]
    MOVES.append(dict(sid=sid, actor="light", ch="dark", start=L, L=L + 20, kind="light"))
    beat(sid, 206, L, "light", "lightstart", "the door's light starts to fade to cool dark (eased 20 f)", "beat", ch="dark")
    tag, Lt = tag_in(sid, "tag_crum")
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, [hold(f0, st("past_lie_frail_34FL", "old", "his past self under the quilt"))], blinks=[f0 + 30]), "door": A(f0, [hold(f0, st("shut", "door", "shut"))])},
         light=light, overlays=[tag], loops=[breath("old", f0, f1, 2.0, 150)])
    note(sid, L, "light", f"QUIET. 'CRUSH' (S {S(206)}): `dark` 0 -> 1 in_out {L}-{L + 20}, held; frail breath 2 px / 150; blink {f0 + 30}; tag_crum slides in {f0}-{Lt}")
    need(sid, "old past_lie_frail_34FL (dy, blink); door shut static; st['light']['dark'] 0-1; tag_crum slide")

def s51():
    sid = "51"; f0, f1 = fr(sid); L = B(211)
    a, b = st("half", "door", "half open"), st("open_full", "door", "slid fully open onto the sunlit hill (eased 14 f)")
    door = [hold(f0, a)] + ease_to(sid, "door", L, a, b, n=14, why="'a-NOTH-er': the door slides fully open")
    light = [dict(f=f0, day=0.0), dict(f=L - 14, day=0.0), dict(f=L + 6, ease="in_out_cubic", day=1.0, why="daylight runs up the wall; the floor stays cool")]
    beat(sid, 211, L, "door", "ease", "the door slides fully open (eased 14 f); daylight runs up the wall", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, [hold(f0, st("doorway_stand_34RR", "old", "standing in the doorway, strong, looking out"))], blinks=[f0 + 18]), "door": A(f0, door)}, light=light,
         overlays=[dict(tag_carry(sid, "tag_crum"), f_out=5038, out={"kind": "fade", "frames": 10, "ease": "in_cubic"})], loops=[breath("old", f0, f1, 2.5, 120)])
    note(sid, L - 14, "door + light", f"QUIET. 'a-NOTH-er' (S {S(211)} hedge): the door eases {L - 14}-{L}, `day` 0 -> 1 {L - 14}-{L + 6}, held; blink {f0 + 18}; tag_crum fades out 5028-5038")
    need(sid, "old doorway_stand_34RR (dy, blink); door half -> open_full (eased); st['light']['day'] 0-1; tag_crum out_p fade")

def s52():
    sid = "52"; f0, f1 = fr(sid); L = B(215)
    ma, mb = st("hold_letter_34FR", "diag_man", "near, holding the blank letter"), st("letter_down", "diag_man", "the letter lowered, shoulders dropped (eased 12 f)")
    wa, wb = st("hold_letter_34FL", "diag_woman", "far, holding the same letter"), st("letter_pocket", "diag_woman", "folding it into her pocket (eased 14 f)")
    man = [hold(f0, ma)] + ease_to(sid, "diag_man", L, ma, mb, n=12, why="'MAKES': he lowers it")
    wom = [hold(f0, wa)] + ease_to(sid, "diag_woman", L, wa, wb, n=14, why="she pockets hers (starts 2 f earlier, lands with him)")
    beat(sid, 215, L, "diag_man", "ease", "he lowers the letter, shoulders drop; she folds hers into her pocket (both eased, landing together: the same news, two readings)", "beat", target=mb)
    shot(sid, camera=cam(sid, "push"), actors={"diag_man": A(f0, man, blinks=[f0 + 22]), "diag_woman": A(f0, wom, blinks=[f0 + 17])},
         loops=[breath("diag_man", f0, f1, 2.5, 135), breath("diag_woman", f0, f1, 2.5, 120, phase=math.pi)])
    note(sid, L - 14, "both", f"QUIET. 'MAKES' (S {S(215)}): the woman eases {L - 14}-{L}, the man {L - 12}-{L} (different starts, one landing); blinks man {f0 + 22}, woman {f0 + 17}")
    need(sid, "diag_man hold_letter_34FR -> letter_down, diag_woman hold_letter_34FL -> letter_pocket (both eased), dy, blink")

def s53():
    sid = "53"; f0, f1 = fr(sid); L = B(219)
    a, b = st("topdown_bed_letter", "diag_man", "TOPDOWN_LOCK in a modern bed, the letter on his chest"), st("topdown_turn_away", "diag_man", "his face turned to the wall (eased 12 f: head yaw by blend)")
    man = [hold(f0, a)] + ease_to(sid, "diag_man", L, a, b, n=12, why="'AND': he turns his face to the wall")
    beat(sid, 219, L, "diag_man", "ease", "he turns his face to the wall (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "push", z_start=TOPDOWN_Z), actors={"diag_man": A(f0, man, blinks=[f0 + 18])}, loops=[breath("diag_man", f0, f1, 2.0, 150)])
    note(sid, L - 12, "diag_man", f"QUIET. Opens on the top-down lock ({TOPDOWN_Z}). 'AND' (S {S(219)}): the turn eases {L - 12}-{L}; blink {f0 + 18}; breath 2 px / 150")
    need(sid, "diag_man topdown_bed_letter -> topdown_turn_away (eased), dy, blink")

def s54():
    sid = "54"; f0, f1 = fr(sid); L = B(224)
    light = [dict(f=f0, sun=0.0), dict(f=L, sun=0.0), dict(f=L + 20, ease="in_out_cubic", sun=1.0, why="the sun's edge clears the crest")]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L, L=L + 20, kind="light"))
    beat(sid, 224, L, "light", "lightstart", "the sun's edge starts to clear the crest behind her (eased 20 f)", "beat", ch="sun")
    shot(sid, camera=cam(sid, "push"), actors={"diag_woman": A(f0, [hold(f0, st("walk_up_34FL_low", "diag_woman", "walking up the slope toward the lens: `step` saw, dy bob"))], blinks=[f0 + 31])},
         light=light, travel=[dict(target="park_bg", f0=f0, f1=f1 - 1)],
         loops=[saw("actor:diag_woman", "step", f0, f1, 30, "2 step drawings, 15 f each"), loop("actor:diag_woman", "dy", f0, f1, 2.0, 15, why="step bob 2 px")])
    note(sid, L, "light", f"QUIET. A steady walk (`step` 30 f, bob 2 px, `travel['park_bg']`); 'MOR-ning' (S {S(224)} hedge): `sun` 0 -> 1 in_out {L}-{L + 20}, held; blink {f0 + 31}")
    need(sid, "diag_woman walk_up_34FL_low reads step, dy, blink; st['light']['sun']; st['travel']['park_bg']")

def s55():
    sid = "55"; f0, f1 = fr(sid); L = B(230)
    a, b = st("sit_step_blouse_34FR", "layoff_woman", "on the step with the box, staring"), st("lamp_lift", "layoff_woman", "the desk lamp lifted out, looking at it (eased 12 f)")
    w = [hold(f0, a)] + ease_to(sid, "layoff_woman", L, a, b, n=12, why="'ca-REER': she lifts the lamp")
    beat(sid, 230, L, "layoff_woman", "ease", "she lifts the desk lamp out of the box and looks at it (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull", about=[560, 800]), actors={"layoff_woman": A(f0, w, blinks=[f0 + 30]), "box": A(f0, [hold(f0, st("desk_things", "box", "the box of desk things"))])},
         loops=[breath("layoff_woman", f0, f1, 2.5, 135)])
    note(sid, L - 12, "layoff_woman", f"QUIET. 'ca-REER' (S {S(230)} hedge): the lift eases {L - 12}-{L}; blink {f0 + 30}. Ends on 1.0 about [560, 800] = 56's first framing (the match on the box)")
    need(sid, "layoff_woman sit_step_blouse_34FR -> lamp_lift (eased), dy, blink; box desk_things static")

def s56():
    sid = "56"; f0, f1 = fr(sid); L = B(234); Lr = L + 3
    a, b = st("stand_apron_34FR", "layoff_woman", "behind the box-counter in a rust apron"), st("apron_hand_tray", "layoff_woman", "handing the paper tray across, smiling (eased 12 f)")
    c, d = st("edge_34RL", "customer", "at the edge"), st("take_tray", "customer", "taking the tray (eased 12 f, 3 f after)")
    w = [hold(f0, a)] + ease_to(sid, "layoff_woman", L, a, b, n=12, why="'BUS-iness': she hands the tray across")
    cu = [hold(f0, c), K(Lr, ease="step", drawing=c, drawing_b=d, blend=0.0), K(Lr + 12, ease="in_out_cubic", blend=1.0, why="the customer takes it")]
    CHANGES.append(dict(sid=sid, actor="customer", a=c, b=d, start=Lr, L=Lr + 12, end=Lr + 12, n=12, over=0.0, kind="react"))
    beat(sid, 234, L, "layoff_woman", "ease", "she hands her first order across and smiles (eased 12 f)", "beat", target=b)
    beat(sid, 234, Lr, "customer", "reactstart", "the customer starts to take the tray 3 f after (eased 12 f)", "react", target=d, act=L)
    shot(sid, camera=cam(sid, "push", about=[560, 800]), actors={"layoff_woman": A(f0, w, blinks=[f0 + 16]), "customer": A(f0, cu, blinks=[f1 - 22]), "box": A(f0, [hold(f0, st("counter", "box", "the box as the stall counter"))])},
         loops=[breath("layoff_woman", f0, f1, 2.5, 135), breath("customer", f0, f1, 2.5, 120, phase=math.pi), saw("bg:steam", "rise", f0, f1, 50, "the pan's steam")])
    note(sid, L - 12, "layoff_woman + customer", f"QUIET. Opens on 55's framing (1.0 about [560, 800]). 'BUS-iness' (S {S(234)}): she eases {L - 12}-{L}; the customer {Lr}-{Lr + 12} (react 3 f after); steam 50 f; blinks {f0 + 16}, {f1 - 22}")
    need(sid, "layoff_woman stand_apron_34FR -> apron_hand_tray, customer edge_34RL -> take_tray (eased), dy, blink; box counter static; bg steam")

def s57():
    sid = "57"; f0, f1 = fr(sid); L = B(238)
    a, b = st("doorway_ots_later", "old", "his cheek and shoulder big in the near right, looking into the room"), st("doorway_eyes_down", "old", "his eyes dropped to the mat (eased 10 f)")
    old = [hold(f0, a)] + ease_to(sid, "old", L, a, b, n=10, why="'LIE': his eyes drop to the mat")
    beat(sid, 238, L, "old", "ease", "his eyes drop to the empty mat (eased 10 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old, blinks=[f0 + 14]), "mat": A(f0, [hold(f0, st("empty_jupan", "mat", "the empty mat with the jupan"))])}, loops=[breath("old", f0, f1, 2.5, 135)])
    note(sid, L - 10, "old", f"QUIET. 'LIE' (S {S(238)}): the eyes ease down {L - 10}-{L}; blink {f0 + 14}; breath")
    need(sid, "old doorway_ots_later -> doorway_eyes_down (eased), dy, blink; mat empty_jupan static")

def s58():
    sid = "58"; f0, f1 = fr(sid); L = B(242)
    light = [dict(f=f0, dim=0.0), dict(f=L, dim=0.0), dict(f=L + 20, ease="in_out_cubic", dim=1.0, why="the grey light dims a step")]
    MOVES.append(dict(sid=sid, actor="light", ch="dim", start=L, L=L + 20, kind="light"))
    beat(sid, 242, L, "light", "lightstart", "the grey light starts to dim a step (eased 20 f)", "beat", ch="dim")
    shot(sid, camera=cam(sid, "push", z_start=TOPDOWN_Z), actors={"mat": A(f0, [hold(f0, st("empty_topdown", "mat", "TOPDOWN_LOCK: the yo and the folded-back quilt, empty"))]), "jupan": A(f0, [hold(f0, st("on_quilt_y2m10", "jupan", "alone where his chest was, 2+10"))])},
         light=light, loops=[saw("bg:dust", "drift", f0, f1, 120, "dust in the beam")])
    note(sid, L, "light", f"QUIET. The empty top-down lock ({TOPDOWN_Z}). 'COUNT-ing' (S {S(242)}): `dim` 0 -> 1 in_out {L}-{L + 20}, held; dust drifts (120 f)")
    need(sid, "mat empty_topdown, jupan on_quilt_y2m10 static; st['light']['dim']; bg dust drift")

def s59():
    sid = "59"; f0, f1 = fr(sid); L = B(245)
    o = st("climb_later_34FL", "old", "climbing back up toward the stone, stick in hand: `step` saw (2 drawings), dy bob, `path` 0-1")
    old = [hold(f0, o)] + chan(sid, "old", "path", f0, L, 0.0, 1.0, ease="out_cubic", why="he climbs and reaches the stone on 'UP'", kind="path")
    exempt(sid, "old", "climbing at the cut")
    light = [dict(f=f0, sun=0.0), dict(f=L, sun=0.0), dict(f=L + 20, ease="in_out_cubic", sun=1.0, why="the sun's edge breaks over the ridge; the gold rim grows")]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L, L=L + 20, kind="light"))
    beat(sid, 245, L, "light", "lightstart", "the sun's edge starts to break over the ridge as he reaches the stone (eased 20 f)", "beat", ch="sun")
    shot(sid, camera=cam(sid, "pull"), actors={"old": A(f0, old, blinks=[f1 - 18]), "jupan": A(f0, [hold(f0, st("in_hand", "jupan", "in his hand"))]), "stone": A(f0, [hold(f0, st("ahead", "stone", "ahead on the path"))])},
         light=light, loops=[saw("actor:old", "step", f0, L, 30, "2 climb drawings, 15 f each"), zloop("actor:old", "dy", f0, L, 2.0, 15, why="climb bob, ends on a zero as he arrives"), breath("old", L, f1, 2.5, 135)])
    note(sid, f0, "old", f"QUIET. Climbing at the cut: `step` saw 30 f and bob 2 px to {L} (ending on a zero), `path` 0 -> 1 out_cubic {f0}-{L} (slowing as he reaches the stone); 'UP' (S {S(245)}): `sun` 0 -> 1 in_out {L}-{L + 20}, held; breath from {L}; blink {f1 - 18}")
    need(sid, "old climb_later_34FL reads step, dy, path, blink; jupan in_hand, stone ahead static; st['light']['sun']")

def s60():
    sid = "60"; f0, f1 = fr(sid); Ll = B(249); L = B(250); n = 16
    a, b = st("stone_hold_jupan_later_34FR", "old", "chest-up at the stone, the jupan in his hands; `lift` 0-1 = the hands raise it into the light"), st("flick_up_later", "old", "ONE year bead flicked UP, a small smile (eased 16 f: slow and sincere)")
    c, d = st("held_y2m10", "jupan", "2+10"), st("y3m10", "jupan", "3+10: one year bead up (eased with the hand)")
    old = [hold(f0, a, lift=0.0)] + chan(sid, "old", "lift", Ll - 12, Ll, 0.0, 1.0, why="'RULE': he lifts the jupan into the light", kind="lift") + ease_to(sid, "old", L, a, b, n=n, why="'a-GAIN': one bead up, slow and sincere")
    jup = [hold(f0, c)] + ease_to(sid, "jupan", L, c, d, n=n, why="the bead slides up with the hand")
    light = [dict(f=f0, warm=0.0), dict(f=L, warm=0.0), dict(f=L + 20, ease="in_out_cubic", warm=1.0, why="the light warms a step")]
    MOVES.append(dict(sid=sid, actor="light", ch="warm", start=L, L=L + 20, kind="light"))
    beat(sid, 249, Ll, "old", "chan", "he lifts the jupan into the light (eased 12 f)", "beat", ch="lift", v=1.0)
    beat(sid, 250, L, "old", "ease", "ONE year bead flicked UP, slow and sincere (eased 16 f, no overshoot), a small smile", "beat", target=b)
    beat(sid, 250, L, "jupan", "ease", "the jupan reads 3+10", "beat", target=d)
    shot(sid, camera=cam(sid, "push"), actors={"old": A(f0, old, blinks=[f0 + 16]), "jupan": A(f0, jup), "stone": A(f0, [hold(f0, st("in_path", "stone", "the stone in the path (frame 1's)"))])}, light=light,
         loops=[breath("old", f0, f1, 2.5, 135)])
    note(sid, Ll - 12, "old", f"QUIET. 'RULE' (S {S(249)} hedge): `lift` 0 -> 1 in_out {Ll - 12}-{Ll}; 'a-GAIN' (S {S(250)}; lead 5861 = the word start): the bead goes up eased {L - n}-{L} (16 f, slow, no snap, no overshoot) with the small smile; `warm` 0 -> 1 {L}-{L + 20}; blink {f0 + 16}; held to the card ({f1 - L} f)")
    need(sid, "old stone_hold_jupan_later_34FR reads lift 0-1 -> flick_up_later (eased), dy, blink; jupan held_y2m10 -> y3m10 (eased, follows old's lift); stone in_path static; st['light']['warm']")

FUNCS = [globals()["s%d" % k] for k in range(1, 61)]
for fn in FUNCS: fn()

for b in BEATS:
    shots[b["sid"]].setdefault("marks", []).append({k: v for k, v in dict(f=b["L"], actor=b["actor"], to=b["target"], ch=b["ch"], word=WORDS[b["word"]]["w"] if b["word"] else None,
                                                                            S=b["S"], rule=b["rule"], gag=b["gag"], what=b["what"]).items() if v is not None})
for sid in shots: shots[sid].get("marks", []).sort(key=lambda m: m["f"])

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-11",
            quiet_shots=sorted(QUIET_SHOTS, key=int), quiet_frames=[list(x) for x in QUIET_RANGES],
            rules="every change keyed drawing -> drawing_b with blend 0 -> 1 (blend >= .5 = drawing B on screen; latched: B holds on every frame after its landing); "
                  "swaps 2 f with .5 on the landing frame and a blend settle 1.04-1.05 -> 1 over 4-6 f (gag stretches 1-4, 31-46; G3 21-23 deadpan: no overshoot); "
                  "eased moves in_out 10-24 f (lerp by blend); jokes S+1 on the stressed vowel, other beats S-1; quiet zones 429-1962, 2348-3009, 4414-5934 "
                  "(shots 5-20, 24-30, 47-60): eased only, no overshoot, no gag; one camera jolt (shot 4, 332, 12 px, 8 f); rolls and falls keyed every frame "
                  "(`path` 0-1, `roll` deg); linear camera drift >= 0.5 px a frame on every shot; breath 2-3 px / 120-150 f; blinks 3 f; no size keys; hard cuts; "
                  "each shot's `marks` lists its exact landing frames; end = the standard card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
CHANGES_FROM_PLAN = [
    "Every beat moved from the word start to the stressed vowel S (jokes land S+1, other beats arrive S-1, reactions 2-4 f after). Vowels late against the Director's frames: 'three' 983 (965), 'shaking' 1178, 'eleven' 2120, 'ten' 2270, the four 'again's 4038/4086/4139/4188 (+12-16).",
    "4: he rolls in (ADD `roll_in_topdown`) and lands `flat_back_swirl` on 'flat' 332 with the one jolt (12 px, 8 f, down), instead of lying flat at the cut.",
    "20: the hands rise to the chest on an out_cubic 1899-1915 (ADD `hands_fold_chest_high`).",
    "21: the lead's 'Three' at 1963 is the cut; the vowel is 1975, so the flick lands 1976, 13 f after the cut (edge exempt). 22/23 likewise on 'eleven' 2121 and 'ten' 2271.",
    "27: the door must start 9 f after the cut (2638) to arrive on 'visit' 2648 (edge exempt).",
    "31-33: 'once', 'three' and 'how many' are cuts; the tier steps are the cuts plus the light, the drawings land on the next stressed words.",
    "34: the blaze starts 10 f after the cut on 'twice' (3265) (edge exempt).",
    "36: the Director's cut is 3430 (word start of 'wide'); the lead wants the bolt-upright on the vowel 3436. Kept the cut, added a brow hit at 3438. Recommend moving the cut to 3436-3437.",
    "39: ADD `trust_fall_30` between the stand and `trust_fall_70` (a 2-drawing fall: 30 deg at 3736, 70 deg at 3742).",
    "43/44: the boy's beats are 14 f after the jump cuts (edge exempt); accents in 44 are 49 f apart (the lead's words).",
    "48: spring starts at 4645 (Director's +30 would have started 20 f before the cut).",
    "Every locked shot drifts (lead: >= 0.5 px a frame everywhere).",
]
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
