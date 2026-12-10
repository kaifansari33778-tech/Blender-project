"""Choreographer: dog_farmer FULL video (shotlist_full.json full-v1, 52 story shots + end card, frames 0-5698, end card from 5516), 2026-12-10.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json and swaps_full.txt; checks every
landing through build/timeline.py and evaluates the timeline on every frame 0-5698 (check_full.py, exec'd at the end).

Started from video/fish_market/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 26). Method for THIS video (lead, 2026-12-10):
  * Every change is keyed drawing = A, drawing_b = B, blend 0 -> 1. blend >= .5 means drawing B is on screen (a SWAP); where a row says
    "eased", the Artist lerps the drawing's parameters by blend (lids, ears, eyes, arms, the basin) or cross-fades.
  * SWAPS (gag stretches 1-5, 16-21, 37-43): 2 f ramp, blend .5 ON the landing frame L, overshoot 1.03-1.06 settling to 1 over 4-6 f.
  * QUIET (lead: the rescue 7-15, the one-bone reveal 24, the bite stretch 25-27, 'didn't remember' 28-31, and 4593-5515 = 44-52; plus the
    Director's sincere flags 6, 22-23, 32-36): eased moves only (in_out 10-26 f), no overshoot, no wind-up, no gag motion, no swaps (the one
    exception is a falling bone's contact in 27, listed).
  * Landing: jokes L = S + 1 (S = onset of the STRESSED VOWEL read by hand on two bands of the voice, table OV); other beats L = S - 1 (eased
    moves ARRIVE there); reactions 2-4 f after the act. Nothing starts in the first 15 f after a cut or the last 24 f before the next one,
    except where a row says why (the opening freeze 10 f before the snap cut is the lead's call).
  * The opening: the dog freezes and stiffens 10 f before the snap cut on 'bit' (224); the snap cut carries the one camera jolt of the video
    (12 px down, 8 f, out in 3: REFERENCE_MOTION_RULES 6, CHOREOGRAPHER 22). No other shake. No size keys on actors. Hard cuts.
  * On/off states (fish lesson): every light or state change is a ramp that ARRIVES and then holds on its own key; the start key of every
    in-between carries ease 'step', so no state eases back between two changes.
  * Life: every shot's camera drifts linearly at >= 0.52 px a frame (mean displacement over the whole frame), locked shots included (matched
    groups 16-18 + 24, the mornings 37 + 41-43, the match cut 35 -> 36 and the bookend 1 / 52 open on identical framings); breathing 2-3 px
    over 120-150 f; the dog's breath and tail are idle loops; blinks 3 f shut, never on a shocked face or a snapping / snarling / staring dog.
"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
LO = np.load(os.path.join(HERE, "lo60.npy"))
END = 5516; TOTAL = 5699
QUIET_SHOTS = {str(k) for k in list(range(6, 16)) + list(range(22, 37)) + list(range(44, 53))}
LEAD_QUIET = {str(k) for k in list(range(7, 16)) + [24, 25, 26, 27, 28, 29, 30, 31] + list(range(44, 53))}

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read by hand on lo60.npy (150-900 Hz)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = no clear edge; "UNCERTAIN" = the Editor flagged it.
OV = {
    5: (64, "BONE: b closure 61-63, o 64"),
    12: (201, "DOG: d burst 199-200, o 201"),
    13: (226, "BIT: b 224, burst 225, i 226 (the snap is the cut on 224)"),
    17: (313, "WAR-ning: hedge: 'a warning' voiced through 303-323; w dip 307-309, ar put at 313 (energy onset 313.5)"),
    24: (463, "HAND: s of 'his' 454-456, h 457-462, a 463"),
    30: (599, "HURTS: h 591-598 (low voicing), ur 599"),
    35: (760, "SAME: s 747-759, ei 760"),
    42: (945, "LY-ing: l 940-944, ai 945"),
    51: (1045, "ROAD: r 1041-1044, o 1045"),
    63: (1284, "BREAD: m of 'him' to 1280, b closure 1281, burst 1282, r 1283, e 1284 (Editor vowel 1281)"),
    67: (1385, "LIFE: s of 'his' to 1381, l 1383-1384, ai 1385"),
    72: (1524, "EV-ery: e 1524"),
    76: (1621, "FAR-mer: f 1612-1619, a 1621 (Editor 1613 is the f)"),
    86: (1833, "WAG-ged: hedge: 'dog wagged' voiced; g / w dip 1828-1832, a 1833"),
    92: (1933, "ALL: hedge: 'it all' voiced; t of 'it' 1929, aw 1931-1933 (energy onset 1933)"),
    95: (2057, "BAD: b closure 2054-2055, burst 2056, a 2057"),
    100: (2148, "OUT: hedge: 'ran out' voiced through; ou put at 2148 (energy onset 2147.8)"),
    106: (2307, "any-MORE: hedge: 'meat anymore' voiced flat 2290-2317, no m dip; 'more' put at 2307 (frame check)"),
    110: (2397, "FOUND: f 2388-2396, ou 2397"),
    112: (2476, "ONE: w 2475, o 2476"),
    113: (2507, "BONE: b closure 2502-2505, burst 2506, o 2507 (Editor vowel 2505)"),
    120: (2637, "SMILE: s 2626-2634, m 2635-2636, ai 2637"),
    124: (2750, "BIT: b 2748-2749, i 2750 (the cut is 2748)"),
    128: (2814, "SAVED: s 2802-2812, ei 2814"),
    134: (2962, "DOG: d 2960-2961, o 2962"),
    143: (3118, "BREAD: b 3115, r 3116-3117, e 3118"),
    151: (3277, "MEAT: m 3275-3276, ee 3277"),
    154: (3380, "THOUGHT: th 3370-3379, ou 3380"),
    158: (3424, "HEAD: h 3420-3423, e 3424 (the word starts on the cut)"),
    163: (3533, "MEAT: m 3532, ee 3533"),
    166: (3689, "CALL: s of 'Psychologists' to 3681, k closure 3682-3683, aspiration 3684-3688, aw 3689"),
    169: (3779, "a-dap-TA-tion: a 3750, d 3752-3754, a 3755, p 3761, t closure 3767-3772, burst + aspiration 3773-3778, ei 3779"),
    173: (3886, "EV-ery: e 3886"),
    180: (3995, "GIFT: g closure 3991-3994, i 3995"),
    182: (4070, "EF-fort: UNCERTAIN (Editor flag): 'extra' voiced to 4065, glottal dip 4066-4069, e 4070 (Editor vowel 4068)"),
    184: (4122, "LOVE: hedge: 'extra love' voiced flat from 4119; l 4120-4121, o put at 4122"),
    189: (4327, "GIFTS: g closure 4324-4326, i 4327"),
    193: (4434, "NOR-mal: hedge: 'and normal' voiced; n 4430-4433, o 4434"),
    195: (4500, "ex-PEC-ted: UNCERTAIN (Editor flag): 'becomes' to 4473, e 4474-4480, k 4481-4484, closure 4486-4488, s 4489-4495, p closure 4496-4499, e 4500 (the loudest nucleus 4501.5)"),
    199: (4649, "YOU: y 4647-4648, oo 4649"),
    209: (4823, "EIGH-ty (80%): hedge: th of 'the' to 4821, ei 4823 (Editor moved the word by hand)"),
    218: (5032, "DID-n't: d 5027-5031, i 5032"),
    222: (5159, "MORE: hedge: 'and more' voiced; m 5152-5158, o 5159 (energy onset 5159)"),
    227: (5247, "VAL-ue: v 5241-5246, a 5247"),
    231: (5372, "RAI-ses: hedge: 'only raises' voiced flat; r to 5371, ei 5372 (energy onset 5372)"),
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

# ====================================================================== HOOK: THE BITE 1-6 (A)
def s1():
    sid = "1"; f0, f1 = fr(sid); L = B(5); Le = L + 3
    d0, d1 = st("lying_34rear_plump", "dog", "plump, lying, three-quarter rear-left; `tail` idle sway"), st("lying_34rear_ears_fwd", "dog", "the same, ears twitched forward (reaction)")
    fm = st("toss_follow_34F_low", "farmer", "the underarm toss follow-through, held (the cut drawing)")
    b0, b1 = st("in_air", "bone", "the raw knuckle bone in flight: `arc` 0-1 = position on its parabola (uniform t = gravity)"), st("landed", "bone", "on the straw between the dog's front paws (the settle drawing: blend 1.05 -> 1 = a tiny squash)")
    sk = st("set_stacked", "stack", "crate, cloth, basin, bowl against the kennel wall; never moves")
    bone = [hold(f0, b0, arc=0.45), K(L, ease="linear", arc=1.0, why="the bone falls from just past its apex to the straw (uniform t on the parabola)")] + swap(sid, "bone", L, b0, b1, over=0.05, sn=6, why="'BONE': it lands")
    MOVES.append(dict(sid=sid, actor="bone", ch="arc", start=f0, L=L, kind="flight"))
    dog = [hold(f0, d0)] + swap(sid, "dog", Le, d0, d1, over=0.03, sn=4, why="his ears twitch forward (3 f after the landing)", kind="react")
    beat(sid, 5, L, "bone", "swap", "the raw bone lands on the straw between the dog's front paws (end of its arc)", "beat", target=b1)
    beat(sid, 5, Le, "dog", "swap", "his ears twitch forward (3 f after the bone lands)", "react", target=d1, act=L)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[f0 + 82]), "farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 40]), "bone": A(f0, bone), "stack": A(f0, [hold(f0, sk)])},
         overlays=[ov("tag_parable", f0, "source_tag", "A parable")],
         loops=[breath("dog", f0, f1, 2.5, 120), tail("dog", f0, f1, 90), breath("farmer", f0, f1, 2.5, 135),
                loop("light", "lamp", f0, f1, 0.03, 47, why="the house lamp's soft flicker +-0.03"), saw("bg:dust", "drift", f0, f1, 90, "straw dust drifting in the lamp light")])
    note(sid, f0, "bone", f"OPEN mid-toss: the bone is already falling from just past its apex: `arc` .45 -> 1 linear (uniform t on the parabola = gravity) {f0}-{L}; it lands on {L} ('BONE' S {S(5)} - 1; not a joke: the hook is played straight), blend 1.05 -> 1 over 6 f = its one small settle")
    note(sid, Le, "dog", f"ears forward on {Le} (2 f, 1.03 -> 1 over 4 f); breath 2.5 px, tail sway (90 f), blink {f0 + 82}; farmer blink {f0 + 40}")
    note(sid, f0, "tag_parable", "on from frame 0, static (no slide: frame 1 stays clean); carried static over 2 and 3")
    need(sid, "dog lying_34rear_plump -> lying_34rear_ears_fwd (dy, tail, blink); farmer toss_follow_34F_low (dy, blink); bone in_air reads arc 0-1 -> landed; stack set_stacked static; st['light']['lamp'] flicker; bg dust drift; tag_parable static")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = 214; bl = f0 + 30
    a, b = st("lying_34F_close", "dog", "close at the mesh, the bone under his chin; breath and tail until 194"), st("guard_freeze_34F", "dog", "THE FREEZE: ears pinned, head over the bone, whale eye, lip crack; rigid")
    bo = st("landed", "bone", "under his chin, still")
    dog = [hold(f0, a), K(L - 4, dy=0.0), K(L, ease="in_out_cubic", dy=-3.0, why="he stiffens: rises 3 px with the freeze (no overshoot)")] + swap(sid, "dog", L, a, b, over=0.0, why="THE FREEZE, 10 f before the snap cut")
    MOVES.append(dict(sid=sid, actor="dog", ch="dy", start=L - 4, L=L, kind="stiffen"))
    beat(sid, None, L, "dog", "swap", "THE FREEZE: the dog stiffens and freezes 10 f before the snap cut on 'bit' (lead: 8-12 f)", "free", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[bl]), "bone": A(f0, [hold(f0, bo)])}, overlays=[tag_carry(sid, "tag_parable")],
         loops=[breath("dog", f0, 208, 2.0, 120), tail("dog", f0, 208, 60)])
    note(sid, f0, "dog", f"breath 2 px and the tail sway, both ending on a zero at 208, as the stiffen starts (lead: the freeze is 8-12 f before the snap, so the Director's 30 f of no breath shrinks to 16); one blink {bl} (calm, before the freeze)")
    note(sid, L - 4, "dog", f"FREEZE: dy 0 -> -3 px in_out {L - 4}-{L} (he stiffens), the swap to guard_freeze_34F on {L} (2 f, no overshoot) = 10 f before the snap cut 224 (lead: 8-12 f). Then nothing moves on him; the camera drift goes on (lead: every shot drifts)")
    need(sid, "dog lying_34F_close -> guard_freeze_34F (dy, tail, blink); bone landed static; tag_parable static")

def s3():
    sid = "3"; f0, f1 = fr(sid); Lb = f0 + 20
    d = st("snap_profile_R", "dog", "the strike drawing: jaws closed on the ball hand (no blink: he is biting)")
    fm = st("bitten_34FL_high", "farmer", "bitten, cut by the top edge, eyes round (no blink: shocked)")
    USED.add(13)
    shot(sid, camera=cam(sid, "push", z_start=1.025), actors={"dog": A(f0, [hold(f0, d)]), "farmer": A(f0, [hold(f0, fm)])}, overlays=[tag_carry(sid, "tag_parable")],
         shake=[dict(f=f0, frames=8, amp_px=12, up=3, dir_deg=90.0)],
         loops=[breath("dog", Lb, f1, 2.0, 120), breath("farmer", Lb, f1, 2.5, 135)])
    note(sid, f0, "camera", f"THE SNAP is the cut on 'bit' (S {S(13)}). The one jolt of the video: 12 px straight down out in 3 f, back over 5 f (shake f {f0}, 8 f; REFERENCE_MOTION_RULES 6 allows 10-15 px for 3-8 f on an impact; lead: only here). The camera opens at 1.025 (overscan: the jolt never shows an edge) and drifts in {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    note(sid, Lb, "dog + farmer", f"held still 20 f ({f0}-{Lb - 1}: only the jolt and the drift), then breath only from {Lb}; no blink on either (he snaps, the farmer is shocked)")
    need(sid, "dog snap_profile_R (dy); farmer bitten_34FL_high (dy); shake through scenelib.camera (overscan 1.025); tag_parable static")

def s4():
    sid = "4"; f0, f1 = fr(sid); L = G(17)
    a, b = st("halfbent_34FL_smile", "farmer", "half-bent, hand to chest, the toss smile still on"), st("halfbent_34FL_roundeyes", "farmer", "only the eyes go round; the smile stays (no blink after)")
    dg = st("guard_lying_34FR_mid", "dog", "behind the mesh, ears pinned, staring (no blink, no tail)")
    fm = [hold(f0, a)] + swap(sid, "farmer", L, a, b, over=0.0, why="'WAR-ning': the eyes go round (no overshoot: tiny, lead G1)")
    beat(sid, 17, L, "farmer", "swap", "G1: the farmer's eyes go round, the smile stays (2 f swap, no overshoot)", "gag", target=b, gag="G1")
    shot(sid, camera=cam(sid, "pull"), actors={"farmer": A(f0, fm), "dog": A(f0, [hold(f0, dg)])}, overlays=[],
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 2.0, 120)])
    note(sid, L, "farmer", f"'WAR-ning' (S {S(17)} hedge) + 1: round eyes on {L} (2 f, no overshoot), then nothing new for {f1 - L} f (Director: 40 f still; only breath and the drift). No blink on him (shocked), none on the guarding dog")
    need(sid, "farmer halfbent_34FL_smile -> halfbent_34FL_roundeyes (dy); dog guard_lying_34FR_mid (dy)")

def s5():
    sid = "5"; f0, f1 = fr(sid); L = G(24); Lr = L
    a, b = st("hand_insert_34FL", "farmer", "the bitten ball hand turned to the lens, the dent ring; face soft behind"), st("blow_34FL", "farmer", "pursed, blowing on the hand, brows up a notch; `puff` 0-1 = one drawn breath puff (6 drawings on twos)")
    fm = [hold(f0, a, puff=0.0)] + swap(sid, "farmer", L, a, b, over=0.04, sn=4, why="'HAND': he blows") + \
         [K(L, puff=0.0), K(L + 12, ease="linear", puff=1.0), K(L + 13, ease="step", puff=0.0), K(L + 16, puff=0.0), K(L + 28, ease="linear", puff=1.0), K(L + 29, ease="step", puff=0.0)]
    MOVES.append(dict(sid=sid, actor="farmer", ch="puff", start=L, L=L + 29, kind="puff"))
    beat(sid, 24, L, "farmer", "swap", "G1: he blows on the bitten hand, 2 puffs on twos (brows up a notch)", "gag", target=b, gag="G1")
    mouth = [[f0, "shut"], [L, "o"], [L + 13, "shut"], [L + 16, "o"], [L + 29, "shut"]]
    shot(sid, camera=cam(sid, "push", more=lambda f: dict(rack=round(ioc((f - (Lr - 28)) / 28.0), 6))), actors={"farmer": A(f0, fm, blinks=[f0 + 18], mouth=mouth)},
         loops=[breath("farmer", f0, f1, 2.5, 135)])
    MOVES.append(dict(sid=sid, actor="camera", ch="rack", start=Lr - 28, L=Lr, kind="camera"))
    note(sid, f0, "farmer", f"OPEN on the hand insert; one blink {f0 + 18} (before the blow); breath 2.5 px")
    note(sid, Lr - 28, "camera", f"rack `rack` 0 -> 1 in_out {Lr - 28}-{Lr} (0 = the hand sharp, 1 = his face sharp), landing with the blow (two things on one frame)")
    note(sid, L, "farmer", f"'HAND' (S {S(24)}) + 1: blow_34FL on {L} (1.04 -> 1 over 4 f); `puff` 0 -> 1 linear {L}-{L + 12} and {L + 16}-{L + 28} (6 puff drawings on twos each, then 0); mouth 'o' with each puff, 'shut' between; then held {f1 - L - 29} f")
    need(sid, "farmer hand_insert_34FL -> blow_34FL reads puff 0-1 (the puff drawing) and mouth ('o'/'shut'), dy, blink; camera reads rack 0-1")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = B(30)
    fm = st("stand_hand_chest_upturned_wide", "farmer", "small by the gate, face turned up")
    dg = st("run_dark_far", "dog", "far, in the dark run")
    yd = st("dusk_violet", "yard", "the yard's light state (the drain is st['light']['drain'] 0-1 toward rain_dusk)")
    st("rain_dusk", "yard", "the end of the drain (light, not a drawing swap)")
    light = [dict(f=f0, drain=0.0, rain=0.0), dict(f=L, drain=0.0, rain=0.0), dict(f=L + 40, ease="in_out_cubic", drain=1.0, rain=1.0, why="dusk drains to cold blue, rain streaks in, 40 f; then held")]
    MOVES.append(dict(sid=sid, actor="light", ch="drain", start=L, L=L + 40, kind="light"))
    beat(sid, 30, L, "light", "lightstart", "the dusk starts to drain to cold blue and the first rain streaks fade in (40 f, in_out, held at 1)", "beat", ch="drain")
    shot(sid, camera=cam(sid, "pull"), actors={"farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 24]), "dog": A(f0, [hold(f0, dg)]), "yard": A(f0, [hold(f0, yd)])}, light=light,
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 2.0, 120)])
    note(sid, L, "light", f"QUIET (Director). 'HURTS' (S {S(30)}) - 1: `drain` and `rain` 0 -> 1 in_out {L}-{L + 40} (fit in linear light, the end keeps 45 %+ of the start brightness), then HELD at 1 to the cut (a key, never eased back); farmer blink {f0 + 24}")
    need(sid, "farmer stand_hand_chest_upturned_wide (dy, blink); dog run_dark_far (dy); yard dusk_violet with st['light']['drain'] 0-1 (-> rain_dusk) and st['light']['rain'] 0-1 (rain streak alpha)")

# ====================================================================== THE RESCUE 7-15 (B), QUIET
def s7():
    sid = "7"; f0, f1 = fr(sid); L = B(35)
    a, b = st("thin_wet_head_34FR_road", "dog", "thin, soaked, eye shut at asphalt level"), st("thin_wet_head_eye_open", "dog", "the eye opens a crack, one catchlight (eased 12 f: lerp the lid by blend)")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'SAME': his eye opens a crack: alive")
    beat(sid, 35, L, "dog", "ease", "his eye opens a crack, one catchlight (eased 12 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog)}, loops=[breath("dog", f0, f1, 2.0, 135), saw("bg:rain", "fall", f0, f1, 40, "rain streaks falling (layer phase 0-1)")])
    note(sid, L - 12, "dog", f"QUIET. 'SAME' (S {S(35)}): the lid lerps open {L - 12}-{L} (in_out, no overshoot); breath 2 px (weak, 135 f); no blink (the eye opening is the beat)")
    need(sid, "dog thin_wet_head_34FR_road -> thin_wet_head_eye_open (eased: the lid by blend), dy; bg rain fall (saw)")

def s8():
    sid = "8"; f0, f1 = fr(sid)
    d = st("thin_wet_eye_ecu_high", "dog", "one half-shut amber eye, rain beading")
    bl = f0 + 34
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, [hold(f0, d)], blinks=[bl])}, loops=[breath("dog", f0, f1, 2.0, 135), saw("bg:beads", "slide", f0, f1, 60, "rain beads slide down the fur")])
    note(sid, f0, "dog", f"QUIET. No beat: one slow blink {bl}-{bl + 2} (3 f shut: lead rule; the Director's 6 f half blink is shortened), rain beads slide (bg beads, 60 f), breath 2 px")
    need(sid, "dog thin_wet_eye_ecu_high (dy, blink); bg beads slide (saw)")

def s9():
    sid = "9"; f0, f1 = fr(sid); L = B(42)
    a, b = st("thin_wet_side_top_a", "dog", "curled on his side, top-down"), st("thin_wet_side_top_b", "dog", "the shiver's second drawing (a 2-drawing cycle on twos)")
    dog = [hold(f0, a), K(L, ease="step", drawing=[b, a], drawing_b=b, blend=0.0, cycle_on=2, why="'LY-ing': the shiver starts: b/a on twos")]
    MOVES.append(dict(sid=sid, actor="dog", ch="drawing cycle", start=L, L=L, kind="cycle"))
    beat(sid, 42, L, "dog", "cycle", "the shiver starts: thin_wet_side_top_a / _b on twos (a 4 f cycle, small)", "beat", target=b)
    n = f1 - 1 - f0
    shot(sid, camera=cam(sid, "push", more=lambda f: dict(rot=round(2.0 * (f - f0) / n, 5))), actors={"dog": A(f0, dog)},
         loops=[breath("dog", f0, f1, 2.0, 135), saw("bg:rain", "rings", f0, f1, 50, "rain rings spread in the puddle")])
    note(sid, f0, "camera", f"QUIET. Slow push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} with a 2 deg turn: `rot` 0 -> 2 linear")
    note(sid, L, "dog", f"'LY-ing' (S {S(42)}): the shiver cycle from {L} (timeline drawing cycle, cycle_on 2: a, b, a, b...) to the cut; breath 2 px; rain rings (bg, 50 f)")
    need(sid, "dog thin_wet_side_top_a / _b (the drawing cycles itself in st; dy); camera rot (deg); bg rain rings (saw)")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = B(51)
    a, b = st("ots_34rear_walk", "farmer", "over the shoulder, walking (`dy` step bob)"), st("ots_profile_worried", "farmer", "stopped, head further to profile, brows up in the middle (eased 12 f: lerp the head by blend)")
    dg = st("thin_wet_curl_mid", "dog", "a dark curl on the verge ahead")
    fm = [hold(f0, a)] + ease_to(sid, "farmer", L, a, b, n=12, why="'ROAD': he stops and turns to profile, worried")
    beat(sid, 51, L, "farmer", "ease", "he stops; his head turns to profile, worried (eased 12 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, fm), "dog": A(f0, [hold(f0, dg)])},
         loops=[zloop("actor:farmer", "dy", f0, L - 12, 2.5, 30, why="walking: step bob 2.5 px, 15 f a step, ends on a zero as he stops"), breath("farmer", L, f1, 2.5, 135),
                breath("dog", f0, f1, 1.5, 135), saw("bg:rain", "fall", f0, f1, 40, "rain")])
    note(sid, f0, "farmer", f"QUIET. He is walking at the cut: step bob 2.5 px (15 f a step) until {L - 12}, ending on a zero. The Director's 12 f step-in from out of frame is dropped (an entrance inside the first 15 f; the push carries the walk forward)")
    note(sid, L - 12, "farmer", f"'ROAD' (S {S(51)}): he stops and the head lerps to profile {L - 12}-{L} (in_out, no overshoot); breath from {L}; no blink (worried, 1.9 s)")
    need(sid, "farmer ots_34rear_walk (dy) -> ots_profile_worried (eased: the head by blend); dog thin_wet_curl_mid (dy); bg rain")

def s11():
    sid = "11"; f0, f1 = fr(sid)
    fm = st("kneel_lift_34FR_low", "farmer", "kneeling, lifting the dog to his chest"); dg = st("wrapped_thin_wet", "dog", "wrapped in the red-check scarf")
    shot(sid, camera=cam(sid, "pull"), actors={"farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 44]), "dog": A(f0, [hold(f0, dg)])},
         loops=[breath("farmer", f0, f1, 2.5, 120), breath("dog", f0, f1, 1.5, 120, phase=math.pi), saw("bg:rain", "fall", f0, f1, 40, "rain")])
    note(sid, f0, "all", f"QUIET. No beat: one breath cycle on the farmer (2.5 px), the dog's weak breath against it (1.5 px, opposite phase), rain; farmer blink {f0 + 44}")
    need(sid, "farmer kneel_lift_34FR_low (dy, blink); dog wrapped_thin_wet (dy); bg rain")

def s12():
    sid = "12"; f0, f1 = fr(sid)
    fm = st("walk_carry_profile_R", "farmer", "walking screen-right with the bundle: `step` saw = 2 step drawings (15 f each, floor(step x 2)) + dy bob")
    dg = st("wrapped_thin_wet_peek", "dog", "the face peeking from the scarf (moves with the farmer)")
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, [hold(f0, fm)]), "dog": A(f0, [hold(f0, dg)])}, travel=[dict(target="road_bg", f0=f0, f1=f1 - 1)],
         loops=[saw("actor:farmer", "step", f0, f1, 30, "2 step drawings, 15 f each (floor(step x 2))"), loop("actor:farmer", "dy", f0, f1, 2.5, 15, why="step bob 2.5 px, lowest at each contact"),
                loop("actor:dog", "dy", f0, f1, 2.5, 15, why="rides the same bob"), saw("bg:rain", "fall", f0, f1, 40, "rain")])
    note(sid, f0, "all", f"QUIET. The track: the background slides with `travel['road_bg']` 0 -> 1 = 0 -> -{3 * (f1 - 1 - f0)} px (3 px a frame, linear); the farmer walks on the spot: `step` saw 30 f (2 drawings, 15 f each) and a 2.5 px bob on 15 f; the dog rides it")
    need(sid, "farmer walk_carry_profile_R reads step (saw: 2 step drawings) + dy; dog wrapped_thin_wet_peek (dy, follows him); st['travel']['road_bg'] 0-1 = background pan 3 px a frame; bg rain")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = B(63)
    a, b = st("thin_wet_lying_bowl_34FL", "dog", "lying at the bowl"), st("thin_wet_eat_lying", "dog", "the first bite of bread (eased 12 f); then `chew` saw = 2 chew drawings")
    bw = st("bread", "bowl", "the chipped bowl of torn bread"); hd = st("on_rim_R", "farmer_hand", "the farmer's hand on the rim")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'BREAD': the first bite")
    beat(sid, 63, L, "dog", "ease", "the dog's first bite of bread (eased 12 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[f0 + 14]), "bowl": A(f0, [hold(f0, bw)]), "farmer_hand": A(f0, [hold(f0, hd)])},
         loops=[breath("dog", f0, f1, 2.0, 120), saw("actor:dog", "chew", L + 4, f1, 24, "slow chew: 2 drawings, 12 f each"), breath("farmer_hand", f0, f1, 1.5, 135),
                loop("light", "lamp", f0, f1, 0.03, 47, why="lamp flicker")])
    note(sid, L - 12, "dog", f"QUIET. 'BREAD' (S {S(63)}): eat drawing eased {L - 12}-{L}; slow chew `chew` 24 f from {L + 4}; blink {f0 + 14} (before the bite); the hand on the rim breathes 1.5 px; lamp flicker")
    need(sid, "dog thin_wet_lying_bowl_34FL -> thin_wet_eat_lying (eased), chew saw (2 drawings), dy, blink; bowl bread; farmer_hand on_rim_R (dy); st['light']['lamp']")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = B(67)
    a, b = st("thin_wet_head_up_34FR", "dog", "eyes lifting to his face"), st("thin_collar_ears_lift", "dog", "collared, ears lift a little (eased 14 f); `wag` = one weak wag in the shoulders")
    c, d = st("tie_collar_34FL_high", "farmer", "tying the strip: `tie` -1..1 = the hands working the knot"), st("kind_smile_hands_away", "farmer", "the knot done, hands leave, a kind smile (eased 14 f)")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=14, why="'LIFE': ears lift")
    fm = [hold(f0, c)] + ease_to(sid, "farmer", L, c, d, n=14, why="'LIFE': the knot is done, hands leave")
    beat(sid, 67, L, "dog", "ease", "the knot is done: the farmer's hands leave, the dog's ears lift (both eased 14 f, same arrival)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[L + 30]), "farmer": A(f0, fm, blinks=[f0 + 18])},
         loops=[zloop("actor:farmer", "tie", f0, L - 14, 1.0, 30, why="the knot: hands work (-1..1 = 3 px), ends on a zero as the move starts"), breath("farmer", f0, f1, 2.5, 135),
                breath("dog", f0, f1, 2.0, 120), loop("actor:dog", "wag", L, L + 30, 1.0, 30, why="ONE weak wag in the shoulders (-1..1 = 4 px), one sine, then still")])
    note(sid, L - 14, "dog + farmer", f"QUIET. 'LIFE' (S {S(67)}): both eased {L - 14}-{L}; the knot `tie` loop stops on a zero at {L - 14}; the one weak wag `wag` {L}-{L + 30}; blinks farmer {f0 + 18}, dog {L + 30}")
    need(sid, "dog thin_wet_head_up_34FR -> thin_collar_ears_lift (eased) reads wag, dy, blink; farmer tie_collar_34FL_high (tie -1..1) -> kind_smile_hands_away (eased), dy, blink")

def s15():
    sid = "15"; f0, f1 = fr(sid); L = B(72)
    a, b = st("mesh_face_34F_recovering", "dog", "pressed to the mesh"), st("mesh_face_ears_up", "dog", "ears shot up (eased 10 f); `tail` saw = the 2-drawing tail blur behind the mesh")
    pc = st("open", "parcel", "the paper parcel of raw meat opening in his ball hands")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=10, why="'EV-ery': the ears shoot up")
    beat(sid, 72, L, "dog", "ease", "the dog's ears shoot up (eased 10 f: quiet zone, no overshoot), the tail blur starts", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"dog": A(f0, dog, blinks=[f0 + 22]), "parcel": A(f0, [hold(f0, pc)])},
         loops=[breath("dog", f0, f1, 2.0, 120), saw("actor:dog", "tail", L, f1, 4, "the tail blur: 2 drawings on twos"), breath("parcel", f0, f1, 1.5, 135)])
    note(sid, L - 10, "dog", f"QUIET (lead: the rescue runs to 15). 'EV-ery' (S {S(72)}): ears eased {L - 10}-{L} (no overshoot); `tail` saw 4 f (2 blur drawings on twos) from {L}; blink {f0 + 22}; the parcel in his hands breathes 1.5 px")
    need(sid, "dog mesh_face_34F_recovering -> mesh_face_ears_up (eased: the ears by blend) reads tail (saw, 2 blur drawings), dy, blink; parcel open (dy)")

# ====================================================================== EVERY EVENING 16-19 (A)
def s16():
    sid = "16"; f0, f1 = fr(sid); L = G(76)
    spin = st(["spin_a", "spin_b", "spin_c", "spin_d"], "dog", "the joy spin: 4 drawings, one every 4 f (the timeline cycles `drawing`)")
    b = st("lick_skid", "dog", "licking the bowl, skidding with it; `skid` 0-1 = the 40 px skid (3 drawings on twos)")
    fm = st("kneel_host_34FL", "farmer", "kneeling host"); b0, b1 = st("plain_strip", "bowl", "one strip of meat"), st("skid", "bowl", "skidding 40 px across the boards: `skid` 0-1")
    yd = st("dusk_amber", "yard", "evening 1 light")
    dog = [hold(f0, spin, cycle_on=4, skid=0.0)] + swap(sid, "dog", L, None, b, over=0.05, sn=6, why="'FAR-mer': he licks the bowl and skids") + steps(sid, "dog", "skid", L, [0.33, 0.67, 1.0], 2, "the skid, 3 drawings on twos")
    bowl = [hold(f0, b0, skid=0.0)] + swap(sid, "bowl", L, b0, b1, over=0.0) + steps(sid, "bowl", "skid", L, [0.33, 0.67, 1.0], 2)
    beat(sid, 76, L, "dog", "swap", "G2: he licks the bowl and it skids 40 px across the boards with him (3 drawings on twos)", "gag", target=b, gag="G2")
    shot(sid, camera=cam(sid, "push", about=[540, 860]), actors={"farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 20, L + 22]), "dog": A(f0, dog), "bowl": A(f0, bowl), "yard": A(f0, [hold(f0, yd)])},
         loops=[breath("farmer", f0, f1, 2.5, 135)])
    note(sid, f0, "dog", f"the joy spin from the cut: spin_a..d, one every 4 f (16 f a turn; the Director's 'on twos' = 8 f a turn, 7.5 turns a second, would read as a flicker)")
    note(sid, L, "dog + bowl", f"'FAR-mer' (S {S(76)}) + 1: lick_skid and the bowl's skid drawing on {L} (dog 1.05 -> 1 over 6 f); `skid` .33 / .67 / 1 on {L}, {L + 2}, {L + 4} (40 px in 3 drawings on twos), then still; farmer blinks {f0 + 20}, {L + 22}")
    note(sid, f0, "camera", "EVENING_LOCK: the same drift as 17, 18 and 24 (each opens on 1.0 about [540, 860], same rate), so the three evenings match on their first frames")
    need(sid, "dog spin cycle (st gives spin_a..d) -> lick_skid reads skid 0-1 (3 drawings, 40 px); bowl plain_strip -> skid reads skid; farmer kneel_host_34FL (dy, blink); yard dusk_amber")

def s17():
    sid = "17"; f0, f1 = fr(sid)
    fm = st("present_both_hands_34FL", "farmer", "presenting with both hands"); wag = st(["sit_wag_a", "sit_wag_b"], "dog", "sitting politely, the tail wag on a 2-drawing cycle (6 f each)")
    bw = st("crate_chop", "bowl", "on the crate, the chop with a sprig"); yd = st("dusk_rose", "yard", "evening 2 light")
    shot(sid, camera=cam(sid, "push", about=[540, 860]), actors={"farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 26]), "dog": A(f0, [hold(f0, wag, cycle_on=6)], blinks=[f0 + 60]), "bowl": A(f0, [hold(f0, bw)]), "yard": A(f0, [hold(f0, yd)])},
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 2.0, 120)])
    note(sid, f0, "all", f"No beat (the cut on 'fresh' is the gag): the polite wag sit_wag_a/b every 6 f (12 f a wag), breath, blinks farmer {f0 + 26}, dog {f0 + 60}")
    need(sid, "farmer present_both_hands_34FL (dy, blink); dog sit_wag cycle (st gives a/b), dy, blink; bowl crate_chop; yard dusk_rose")

def s18():
    sid = "18"; f0, f1 = fr(sid); L = G(86); Lr = L + 3; Lb = Lr + 22
    a, b = st("lying_chin_paws_eyes_up", "dog", "lying chin on paws, eyes up; NO tail motion before or after the thump"), st("lying_thump_once", "dog", "ONE thump: `thump` 0-1 = 3 drawings (up, hit, rest) on twos; `puff` 0-1 = the dust puff")
    c, d = st("waiter_flourish_34FL", "farmer", "the waiter flourish, eyes shut in pride (no blink)"), st("waiter_look_tail", "farmer", "eyes open, looking down: `pupil` 0 = at the dog, 1 = at the tail")
    bw = st("cloth_steak_steam", "bowl", "cloth, steak, steam"); yd = st("dusk_violet", "yard", "evening 3 light")
    dog = [hold(f0, a, thump=0.0, puff=0.0)] + swap(sid, "dog", L, a, b, over=0.04, sn=4, why="'WAG-ged': ONE thump") + steps(sid, "dog", "thump", L, [0.34, 0.67, 1.0], 2, "the thump: 3 drawings on twos") + \
          chan(sid, "dog", "puff", L + 2, L + 18, 0.0, 1.0, "out_cubic", "dust puff from the boards")
    fm = [hold(f0, c, pupil=0.0)] + swap(sid, "farmer", Lr, c, d, over=0.03, sn=4, why="he opens his eyes and looks at the tail", kind="react") + \
         chan(sid, "farmer", "pupil", Lr, Lr + 10, 0.0, 1.0, "in_out_cubic", "to the tail, 10 f") + chan(sid, "farmer", "pupil", Lb, Lb + 10, 1.0, 0.0, "in_out_cubic", "back to the dog, 10 f")
    beat(sid, 86, L, "dog", "swap", "G3: ONE tail thump (3 drawings on twos, a dust puff), then dead still", "gag", target=b, gag="G3")
    beat(sid, 86, Lr, "farmer", "swap", "the farmer opens his eyes, looks at the tail (10 f), then back at the dog (10 f)", "react", target=d, act=L)
    shot(sid, camera=cam(sid, "push", about=[540, 860]), actors={"dog": A(f0, dog), "farmer": A(f0, fm), "bowl": A(f0, [hold(f0, bw)]), "yard": A(f0, [hold(f0, yd)])},
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 2.0, 120), saw("bg:steam", "rise", f0, f1, 60, "steam off the steak")])
    note(sid, f0, "dog", "the flourish is the cut drawing; the dog lies still (breath only: no tail motion at all, before or after the thump)")
    note(sid, L, "dog", f"'WAG-ged' (S {S(86)} hedge) + 1: lying_thump_once on {L} (1.04 -> 1 over 4 f); `thump` .34 / .67 / 1 on {L}, {L + 2}, {L + 4}; `puff` 0 -> 1 out_cubic {L + 2}-{L + 18}; then DEAD STILL (breath only)")
    note(sid, Lr, "farmer", f"waiter_look_tail on {Lr} (3 f after the thump); `pupil` 0 -> 1 {Lr}-{Lr + 10} (the tail), held, 1 -> 0 {Lb}-{Lb + 10} (back to the dog); no blink (eyes shut, then the look)")
    need(sid, "dog lying_chin_paws_eyes_up -> lying_thump_once reads thump 0-1 (3 drawings) and puff 0-1, dy (no tail loop); farmer waiter_flourish_34FL -> waiter_look_tail reads pupil 0-1, dy; bowl cloth_steak_steam; bg steam rise; yard dusk_violet")

def s19():
    sid = "19"; f0, f1 = fr(sid); L = G(92); Lf = 1960; Lback = Lf + 8
    a, b = st("eat_last_34FR_floor", "dog", "eating the last: `chew` saw = 4 quick eat drawings"), st("nose_push_eyes_up", "dog", "nose to the rim, pushing; `pupil` 0-1 = the eyes lift to the farmer")
    c, d = st("knee_face_corner_34L", "farmer", "knee and napkin arm, face in the corner, smiling"), st("smile_falter_return", "farmer", "the smile falters (ONE drawing, 8 f), then the smile drawing returns")
    b0, b1 = st("empty_clean", "bowl", "clean, empty"), st("pushed", "bowl", "pushed: `push` 0-1 = 30 px toward his knee (3 drawings on twos)")
    dog = [hold(f0, a, pupil=0.0)] + swap(sid, "dog", L, a, b, over=0.05, sn=6, why="'ALL': the NOSE-PUSH") + chan(sid, "dog", "pupil", L + 6, L + 12, 0.0, 1.0, "in_out_cubic", "his eyes lift to him: more?")
    bowl = [hold(f0, b0, push=0.0)] + swap(sid, "bowl", L, b0, b1, over=0.0) + steps(sid, "bowl", "push", L, [0.33, 0.67, 1.0], 2, "30 px in 3 drawings on twos")
    fm = [hold(f0, c)] + swap(sid, "farmer", Lf, c, d, over=0.0, why="the smile falters") + swap(sid, "farmer", Lback, d, c, over=0.0, why="and returns", kind="swapback")
    beat(sid, 92, L, "dog", "swap", "G3: the NOSE-PUSH: the empty bowl slides 30 px toward the farmer's knee (3 drawings on twos)", "gag", target=b, gag="G3")
    beat(sid, None, L + 12, "dog", "chan", "his eyes lift to the farmer: more? (eased 6 f)", "free", ch="pupil", v=1.0)
    beat(sid, None, Lf, "farmer", "swap", "the farmer's smile falters for one drawing (8 f)", "free", target=d, gag="G3b")
    beat(sid, None, Lback, "farmer", "swap", "and the smile returns", "free", target=c)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog), "farmer": A(f0, fm, blinks=[f0 + 18]), "bowl": A(f0, bowl)},
         loops=[saw("actor:dog", "chew", f0, L - 6, 16, "4 quick eat drawings, 4 f each ('ate')"), breath("dog", f0, f1, 2.0, 120), tail("dog", L + 14, f1, 70), breath("farmer", f0, f1, 2.5, 135)])
    note(sid, f0, "dog", f"eating at the cut: `chew` saw 16 f (4 drawings) to {L - 6}; farmer blink {f0 + 18}")
    note(sid, L, "dog + bowl", f"'ALL' (S {S(92)} hedge) + 1: nose_push_eyes_up and the bowl's pushed drawing on {L}; `push` .33 / .67 / 1 on {L}, {L + 2}, {L + 4}; eyes lift `pupil` {L + 6}-{L + 12}; tail sway from {L + 14}")
    note(sid, Lf, "farmer", f"the falter on {Lf} (the Director's 'all' + 27; 26 f after the push: >= 24 f from the main gag), held 8 f, the smile drawing back on {Lback} (both 2 f, no overshoot)")
    need(sid, "dog eat_last_34FR_floor (chew saw: 4 drawings) -> nose_push_eyes_up reads pupil 0-1, dy, tail; bowl empty_clean -> pushed reads push 0-1 (30 px); farmer knee_face_corner_34L -> smile_falter_return -> knee_face_corner_34L (dy, blink)")

# ====================================================================== THE MONEY RUNS OUT 20-23 (B)
def s20():
    sid = "20"; f0, f1 = fr(sid); L = G(95)
    a, b = st("supper_bread_34FR", "farmer", "alone at supper; `pupil` 0-1 = eyes up to the tin (lead the head 3 f)"), st("look_up_tin", "farmer", "head up to the round tin on the shelf")
    dg = st("far_door_lying", "dog", "far, through the door, lying by his empty bowl")
    fm = [hold(f0, a, pupil=0.0)] + chan(sid, "farmer", "pupil", L - 3, L, 0.0, 1.0, "in_out_cubic", "eyes lead 3 f") + swap(sid, "farmer", L, a, b, over=0.04, sn=4, why="'BAD': he looks up at the tin")
    beat(sid, 95, L, "farmer", "swap", "G4b: he looks from his bread up to the round tin on the shelf (eyes lead 3 f)", "gag", target=b, gag="G4b")
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, fm, blinks=[f0 + 20, L + 30]), "dog": A(f0, [hold(f0, dg)])},
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 1.5, 120), tail("dog", f0, f1, 100), loop("light", "flame", f0, f1, 0.05, 37, why="oil lamp flame flicker +-0.05")])
    note(sid, L - 3, "farmer", f"'BAD' (S {S(95)}) + 1: pupils up {L - 3}-{L}, look_up_tin on {L} (1.04 -> 1 over 4 f); blinks {f0 + 20}, {L + 30}; the far dog breathes, tail sways slowly; flame flicker")
    need(sid, "farmer supper_bread_34FR (pupil 0-1) -> look_up_tin (dy, blink); dog far_door_lying (dy, tail); st['light']['flame']")

def s21():
    sid = "21"; f0, f1 = fr(sid); L = G(100); Ld = L - 8; Lp = 2180
    a, b = st("tin_upside_down_34FL", "farmer", "the tin upside down over the table"), st("tin_peer_one_eye", "farmer", "the tin raised to his face, one eye at the rim, the other shut (no blink)")
    c0, c1 = st("in_tin", "coin", "inside the tin"), st("drop_roll", "coin", "falling then rolling: `drop` 0-1 = the fall (t^2, 8 f), `roll` 0-1 = the wide circle, settling flat at 1")
    coin = [hold(f0, c0, drop=0.0, roll=0.0)] + swap(sid, "coin", Ld, c0, c1, over=0.0, why="the coin leaves the tin") + gravity(sid, "coin", "drop", Ld, L, why="the fall") + \
           chan(sid, "coin", "roll", L, L + 30, 0.0, 1.0, "out_cubic", "rolls a wide circle and settles flat (eased 30 f)")
    fm = [hold(f0, a)] + swap(sid, "farmer", Lp, a, b, over=0.05, sn=6, why="the one-eye peer")
    beat(sid, 100, L, "coin", "chan", "G4b: ONE coin hits the table (t^2 fall from the tin) and rolls a wide circle (eased 30 f), settles flat", "gag", ch="drop", v=1.0, gag="G4b")
    beat(sid, None, Lp, "farmer", "swap", "the one-eye peer into the tin (the Director's 'out' + 35, in the P3 pause)", "free", target=b, gag="G4b")
    USED.add(98)
    shot(sid, camera=cam(sid, "pull"), actors={"farmer": A(f0, fm, blinks=[f0 + 18]), "coin": A(f0, coin)},
         loops=[breath("farmer", f0, f1, 2.5, 135), loop("light", "flame", f0, f1, 0.05, 37, why="oil lamp flame flicker")])
    note(sid, Ld, "coin", f"'OUT' (S {S(100)} hedge) + 1: drop_roll from {Ld}, `drop` 0 -> 1 as t^2 {Ld}-{L} (keyed every frame), hits the table on {L}; `roll` 0 -> 1 out_cubic {L}-{L + 30}, flat at 1")
    note(sid, Lp, "farmer", f"the one-eye peer on {Lp} (1.05 -> 1 over 6 f; {Lp - L} f after the coin), held {f1 - Lp} f through the P3 pause; blink {f0 + 18} only (before)")
    need(sid, "farmer tin_upside_down_34FL -> tin_peer_one_eye (dy, blink); coin in_tin -> drop_roll reads drop 0-1 (fall) and roll 0-1 (circle, flat at 1); st['light']['flame']")

def s22():
    sid = "22"; f0, f1 = fr(sid); L = B(106)
    a, b = st("sit_expectant_34profR", "dog", "sitting up, expectant; `tail` hopeful sway"), st("sit_head_tilt", "dog", "head tilted (eased 12 f)")
    c, d = st("doorway_empty_hands", "farmer", "far, in the lit doorway, empty hands"), st("doorway_hands_open", "farmer", "the empty hands open a little (eased 12 f)")
    se = st("waiting", "set", "the plated set waiting on the crate")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'any-MORE': the head tilts")
    fm = [hold(f0, c)] + ease_to(sid, "farmer", L, c, d, n=12, why="'any-MORE': the hands open")
    beat(sid, 106, L, "farmer", "ease", "the farmer's empty hands open a little; the dog's head tilts (both eased 12 f, same arrival)", "beat", target=d)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[f0 + 30, L + 26]), "farmer": A(f0, fm, blinks=[f0 + 50]), "set": A(f0, [hold(f0, se)])},
         loops=[breath("dog", f0, f1, 2.0, 120), tail("dog", f0, L - 12, 60, why="the hopeful tail sway, stops on a zero as the head tilts"), breath("farmer", f0, f1, 2.5, 135)])
    note(sid, L - 12, "dog + farmer", f"QUIET (Director). 'any-MORE' (S {S(106)}, UNCERTAIN: no m dip in the voice; frame check): both eased {L - 12}-{L}; the tail sways until {L - 12}; blinks dog {f0 + 30}, {L + 26}, farmer {f0 + 50}")
    need(sid, "dog sit_expectant_34profR (tail) -> sit_head_tilt (eased), dy, blink; farmer doorway_empty_hands -> doorway_hands_open (eased), dy, blink; set waiting static")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = B(110)
    a, b = st("larder_kneel_34FL", "farmer", "on one knee, lifting the crock's cloth"), st("larder_hope_smile", "farmer", "a small hopeful smile (eased 12 f)")
    fm = [hold(f0, a)] + ease_to(sid, "farmer", L, a, b, n=12, why="'FOUND': the small hope")
    beat(sid, 110, L, "farmer", "ease", "a small hopeful smile (eased 12 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, fm, blinks=[L + 30])}, loops=[breath("farmer", f0, f1, 2.5, 135), loop("light", "flame", f0, f1, 0.04, 41, why="candle / lamp flicker in the larder")])
    note(sid, L - 12, "farmer", f"QUIET (Director). 'FOUND' (S {S(110)}): the smile eased {L - 12}-{L}; blink {L + 30}")
    need(sid, "farmer larder_kneel_34FL -> larder_hope_smile (eased), dy, blink; st['light']['flame']")

# ====================================================================== ONE BONE AND THE BITE 24-27 (C), QUIET
def s24():
    sid = "24"; f0, f1 = fr(sid); Ls = f0 + 15; L = Ls + 26; Le = L + 18
    a, b = st("kneel_basin_down_34FL", "farmer", "kneeling, the basin covering the bowl"), st("plain_lift_hope_smile", "farmer", "the basin lifted plainly, a small hopeful smile (eased 26 f: lerp the basin up by blend; NO flourish)")
    c, d = st("covered", "bowl", "under the basin"), st("one_bone", "bowl", "one raw bone in the chipped bowl (shown as the basin clears it: same blend)")
    e, g = st("sit_34F_night", "dog", "sitting, eyes on the bowl"), st("inspector_ears_flat", "dog", "ears flatten slowly (eased 14 f), eyes stay on the bone")
    yd = st("night_moon", "yard", "cool night light, dimmer than the evenings")
    fm = [hold(f0, a)] + ease_to(sid, "farmer", L, a, b, n=26, why="the plain lift: slow, no flourish")
    bowl = [hold(f0, c)] + ease_to(sid, "bowl", L, c, d, n=26, why="the bone is seen as the basin clears it")
    dog = [hold(f0, e)] + ease_to(sid, "dog", Le, e, g, n=14, why="his ears flatten slowly")
    beat(sid, 113, Ls + 13, "farmer", "half", "R6: the basin lifts slowly and plainly (eased 26 f, from cut + 15); blend .5 (the bone shows) on 'BONE'", "free", target=b)
    beat(sid, None, L, "farmer", "ease", "the lift arrives: basin up, the small hopeful smile, one raw bone in the bowl", "free", target=b)
    beat(sid, None, Le, "dog", "ease", "the dog's ears flatten slowly (eased 14 f), eyes on the bone", "free", target=g)
    USED.add(112)
    shot(sid, camera=cam(sid, "push", about=[540, 860]), actors={"farmer": A(f0, fm, blinks=[Le + 18]), "bowl": A(f0, bowl), "dog": A(f0, dog), "yard": A(f0, [hold(f0, yd)])},
         loops=[breath("farmer", f0, f1, 2.5, 150), breath("dog", f0, f1, 2.0, 135)])
    note(sid, Ls, "farmer + bowl", f"QUIET (lead: slow and plain). The lift eased in_out {Ls}-{L} (26 f, no overshoot, no flourish); blend .5 on {Ls + 13} = 'BONE' S {S(113)} - 1 (the bone is seen on the word); bowl covered -> one_bone on the same blend")
    note(sid, Le - 14, "dog", f"ears flatten eased {Le - 14}-{Le} (no overshoot), eyes stay on the bone; no tail; then the J6 pause holds bone and smile {Le}-{f1 - 1} ({f1 - Le} f): breath only, farmer blink {Le + 18}")
    note(sid, f0, "camera", "EVENING_LOCK (as 16-18): opens on 1.0 about [540, 860] with the same drift rate")
    need(sid, "farmer kneel_basin_down_34FL -> plain_lift_hope_smile (eased: the basin rises by blend), dy, blink; bowl covered -> one_bone (same blend); dog sit_34F_night -> inspector_ears_flat (eased: ears by blend), dy; yard night_moon")

def s25():
    sid = "25"; f0, f1 = fr(sid); L = B(120)
    a, b = st("ots_34rear_night", "dog", "his cheek and folded ear big at the lower left"), st("ots_ears_flat", "dog", "ears flat, the eye hardens (eased 12 f)")
    fm = st("kneel_hold_bone_smile", "farmer", "kneeling, the raw bone held out, smiling")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'SMILE': ears flat, the eye hardens")
    beat(sid, 120, L, "dog", "ease", "the dog's ears go flat and his eye hardens (eased 12 f); the smile stays", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog), "farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 20, L + 28])},
         loops=[breath("dog", f0, f1, 2.0, 120), breath("farmer", f0, f1, 2.5, 135)])
    note(sid, L - 12, "dog", f"QUIET. 'SMILE' (S {S(120)}): ears flat eased {L - 12}-{L}; no blink and no tail on the dog from here to 2896; farmer blinks {f0 + 20}, {L + 28} (smiling, unaware)")
    need(sid, "dog ots_34rear_night -> ots_ears_flat (eased), dy; farmer kneel_hold_bone_smile (dy, blink)")

def s26():
    sid = "26"; f0, f1 = fr(sid)
    d = st("lip_lift_profile_R", "dog", "the lip already lifted off a tooth, the white at the eye corner (no blink)")
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, [hold(f0, d)])}, loops=[breath("dog", f0, f1, 2.0, 108)])
    note(sid, f0, "dog", "QUIET. No beat: the snarl is the cut drawing, held; breath 2 px (one cycle, the dog's idle loop); no blink; the drift (lead) instead of the Director's lock")
    need(sid, "dog lip_lift_profile_R (dy)")

def s27():
    sid = "27"; f0, f1 = fr(sid); Lc = f0 + 18; L = B(128)
    a, b = st("ots_high_reach", "farmer", "the cheek, moustache and cap at the top edge; his ball hand in the jaws"), st("ots_high_hand_back", "farmer", "the hand pulled back to his chest (eased 14 f)")
    c, d = st("snap_up_34F", "dog", "the snap: jaws on the hand (no blink)"), st("backed_in_shadow", "dog", "backed into the kennel's shadow (eased 14 f: slide him back and darken by blend)")
    e, g = st("falling", "bone", "tumbling: `fall` 0-1 = the drop to the straw (t^2), `rot_add` the tumble"), st("in_straw", "bone", "lying in the straw")
    bone = [hold(f0, e, fall=0.0, rot_add=0.0)] + gravity(sid, "bone", "fall", f0, Lc, why="the bone falls (t^2) from the jaws to the straw") + chan(sid, "bone", "rot_add", f0, Lc, 0.0, 150.0, "linear", "tumble 150 deg") + \
           contact(sid, "bone", Lc, e, g, why="it lies in the straw (no bounce)")
    fm = [hold(f0, a)] + ease_to(sid, "farmer", L, a, b, n=14, why="'SAVED': the hand back to his chest")
    dog = [hold(f0, c)] + ease_to(sid, "dog", L, c, d, n=14, why="'SAVED': he backs into the shadow")
    beat(sid, None, Lc, "bone", "contact", "the bone lands in the straw (t^2 fall from the cut, no bounce)", "free", target=g)
    beat(sid, 128, L, "farmer", "ease", "the hand is pulled back to his chest; the dog backs into the shadow (both eased 14 f, same arrival)", "beat", target=b)
    USED.add(124)
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, fm), "dog": A(f0, dog), "bone": A(f0, bone)},
         loops=[breath("farmer", f0, f1, 2.5, 135), breath("dog", f0, f1, 2.0, 120)])
    note(sid, f0, "bone", f"QUIET. The cut on 'bit' (S {S(124)}) is the bite (no shake: the one jolt is the opening snap). The bone is already falling: `fall` 0 -> 1 as t^2 {f0}-{Lc} (every frame), tumbling `rot_add` 0 -> 150 deg; in_straw from {Lc} (1 f contact, no bounce: the one drawing change in the quiet zone that is not eased)")
    note(sid, L - 14, "farmer + dog", f"'SAVED' (S {S(128)}): both eased {L - 14}-{L}; then the pause holds to the cut ({f1 - L} f): breath on both all shot; no blink on either (hurt / backed off)")
    need(sid, "farmer ots_high_reach -> ots_high_hand_back (eased), dy; dog snap_up_34F -> backed_in_shadow (eased: back and darken by blend), dy; bone falling reads fall 0-1 + rot_add -> in_straw")

# ====================================================================== HE DIDN'T REMEMBER 28-34 (B), QUIET
def s28():
    sid = "28"; f0, f1 = fr(sid); Lh = f0 + 15; L = B(134)
    a, b = st("stare_34FL_night", "dog", "alone in the dark run, staring out hard (no blink)"), st("stare_eyes_to_bone", "dog", "the eyes slide to the bone, not to the farmer (eased 12 f: the pupils by blend)")
    h = st("bandaged_exit", "farmer_hand", "the scarf-bandaged hand at the top right edge: `exit` 0-1 = out of frame")
    hand = [hold(f0, h, exit=0.0)] + chan(sid, "farmer_hand", "exit", Lh, Lh + 24, 0.0, 1.0, "in_cubic", "the bandaged hand slides out top right (ease-in exit, 24 f)")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'DOG': the eyes to the bone")
    beat(sid, None, Lh + 24, "farmer_hand", "chan", "the bandaged hand is out of frame top right", "free", ch="exit", v=1.0)
    beat(sid, 134, L, "dog", "ease", "the dog's eyes slide to the bone, not to the farmer (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog), "farmer_hand": A(f0, hand)}, loops=[breath("dog", f0, f1, 2.0, 120)])
    note(sid, Lh, "farmer_hand", f"QUIET. The hand leaves {Lh}-{Lh + 24} (`exit` in_cubic, out of frame by {Lh + 24}); one thing at a time: then the eyes")
    note(sid, L - 12, "dog", f"'DOG' (S {S(134)}): the eyes eased to the bone {L - 12}-{L}; the stare holds to the cut; no blink, no tail")
    need(sid, "dog stare_34FL_night -> stare_eyes_to_bone (eased: pupils by blend), dy; farmer_hand bandaged_exit reads exit 0-1")

def s29():
    sid = "29"; f0, f1 = fr(sid)
    fm = st("kneel_lift_34FR_low", "farmer", "the memory of shot 11 (soft-edged)"); dg = st("wrapped_thin_wet", "dog", "the memory of shot 11")
    light = [dict(f=f0, grey=0.0), dict(f=f0 + 40, ease="in_out_cubic", grey=1.0, why="the memory drains to grey, 40 f, then held")]
    MOVES.append(dict(sid=sid, actor="light", ch="grey", start=f0, L=f0 + 40, kind="light-from-cut"))
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, [hold(f0, fm)]), "dog": A(f0, [hold(f0, dg)])}, light=light,
         loops=[breath("farmer", f0, f1, 2.5, 110), saw("bg:rain", "fall", f0, f1, 40, "rain (the memory)")])
    USED.add(138)
    note(sid, f0, "light", f"QUIET. The drain starts AT the cut (Director: the shot is only 55 f): `grey` 0 -> 1 in_out {f0}-{f0 + 40} (fit in linear light, 45 %+ of the start brightness, never a flash), held at 1 to the cut; breath, rain; no blink")
    need(sid, "farmer kneel_lift_34FR_low (dy); dog wrapped_thin_wet; st['light']['grey'] 0-1 = the memory drain; bg rain")

def s30():
    sid = "30"; f0, f1 = fr(sid); L = B(143)
    dg = st("thin_wet_eat_lying", "dog", "the memory of shot 13: `chew` until the drain"); bw = st("bread", "bowl", ""); hd = st("on_rim_R", "farmer_hand", "")
    mem = st("vivid", "memory", "the drain state: st['light']['grey'] 0-1"); st("drain", "memory", "(the end of the light ramp, not a swap)")
    light = [dict(f=f0, grey=0.0), dict(f=L, grey=0.0), dict(f=L + 40, ease="in_out_cubic", grey=1.0, why="drain to grey, 40 f, held")]
    MOVES.append(dict(sid=sid, actor="light", ch="grey", start=L, L=L + 40, kind="light"))
    beat(sid, 143, L, "light", "lightstart", "the drain to grey begins on 'BREAD' (40 f, in_out, held)", "beat", ch="grey")
    shot(sid, camera=cam(sid, "pull"), actors={"dog": A(f0, [hold(f0, dg)]), "bowl": A(f0, [hold(f0, bw)]), "farmer_hand": A(f0, [hold(f0, hd)]), "memory": A(f0, [hold(f0, mem)])}, light=light,
         loops=[zloop("actor:dog", "chew", f0, L, 1.0, 24, kind="saw", why="the slow chew of 13, stops as the memory drains"), breath("dog", f0, f1, 2.0, 120),
                breath("farmer_hand", f0, f1, 1.5, 135), loop("light", "lamp", f0, L, 0.03, 47, why="lamp flicker until the drain")])
    note(sid, L, "light", f"QUIET. 'BREAD' (S {S(143)}) - 1: `grey` 0 -> 1 in_out {L}-{L + 40}, held; the chew and the lamp flicker run until {L} (the memory freezes as it drains); breath stays")
    need(sid, "dog thin_wet_eat_lying (chew saw, dy); bowl bread; farmer_hand on_rim_R (dy); memory vivid: st['light']['grey'] 0-1; st['light']['lamp']")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(151)
    fm = st("pov_lean_offer_smile", "farmer", "the dog's POV: leaning in with the meat strip, smiling")
    mem = st("vivid", "memory", "the drain state: st['light']['grey'] 0-1"); st("drain", "memory", "(the end of the light ramp)")
    light = [dict(f=f0, grey=0.0), dict(f=L, grey=0.0), dict(f=L + 40, ease="in_out_cubic", grey=1.0, why="drain to grey, 40 f, held")]
    MOVES.append(dict(sid=sid, actor="light", ch="grey", start=L, L=L + 40, kind="light"))
    beat(sid, 151, L, "light", "lightstart", "the drain to grey begins on 'MEAT' (40 f, in_out, held)", "beat", ch="grey")
    USED.add(148)
    shot(sid, camera=cam(sid, "push"), actors={"farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 24]), "memory": A(f0, [hold(f0, mem)])}, light=light,
         loops=[breath("farmer", f0, f1, 2.5, 135), loop("light", "lamp", f0, L, 0.03, 47, why="the warm evening lamp flicker until the drain")])
    note(sid, L, "light", f"QUIET. 'MEAT' (S {S(151)}) - 1: `grey` 0 -> 1 in_out {L}-{L + 40} (ends {f1 - L - 40} f before the cut), held; farmer blink {f0 + 24}")
    need(sid, "farmer pov_lean_offer_smile (dy, blink); memory vivid: st['light']['grey'] 0-1; st['light']['lamp']")

def s32():
    sid = "32"; f0, f1 = fr(sid); L = B(154)
    a, b = st("lying_chin_paws_night", "dog", "chin on paws in the dark run"), st("lying_eyes_up_night", "dog", "the eyes slide up, the head still (eased 12 f: pupils by blend)")
    bw = st("bone_untouched", "bowl", "the untouched bone")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'THOUGHT': the eyes slide up")
    beat(sid, 154, L, "dog", "ease", "his eyes slide up, head still (eased 12 f)", "beat", target=b)
    USED.add(153)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[f0 + 16]), "bowl": A(f0, [hold(f0, bw)])}, loops=[breath("dog", f0, f1, 2.0, 135)])
    note(sid, L - 12, "dog", f"QUIET (Director). 'THOUGHT' (S {S(154)}): eyes eased {L - 12}-{L}; blink {f0 + 16} (before); breath; no tail")
    need(sid, "dog lying_chin_paws_night -> lying_eyes_up_night (eased), dy, blink; bowl bone_untouched")

def s33():
    sid = "33"; f0, f1 = fr(sid); Ls = f0 + 16; L = Ls + 10
    d = st("head_top_eyes_up", "dog", "top-down on his crown, eyes rolled up to the lens")
    a, b = st("none", "thought", "nothing yet"), st("dot1", "thought", "the first small thought dot grows off his crown (eased 10 f: grow by blend, no overshoot)")
    th = [hold(f0, a, rise=0.0)] + ease_to(sid, "thought", L, a, b, n=10, why="the first dot grows, gently") + chan(sid, "thought", "rise", L, f1 - 1, 0.0, 1.0, "linear", "the dot drifts up slowly (1 = 30 px)")
    beat(sid, None, L, "thought", "ease", "the first small thought dot grows off his crown (eased 10 f from cut + 16)", "free", target=b)
    USED.add(158)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, [hold(f0, d)]), "thought": A(f0, th)}, loops=[breath("dog", f0, f1, 2.0, 120)])
    note(sid, Ls, "thought", f"QUIET. 'HEAD' is the cut (3420, S {S(158)}): the dot grows eased {Ls}-{L} (blend = size, no pop), then `rise` 0 -> 1 linear to the cut; the dog breathes; no blink (eyes rolled up)")
    need(sid, "dog head_top_eyes_up (dy); thought none -> dot1 (eased: grow by blend) reads rise 0-1")

def s34():
    sid = "34"; f0, f1 = fr(sid); L = B(163)
    d = st("lying_eyes_up_right_night", "dog", "lying in the cold run, eyes up right")
    a, b = st("dots", "thought", "the rising dots (`rise` loop)"), st("bubble_steak", "thought", "the warm bubble, full: the evening-3 steak (eased 10 f: bloom by blend, no overshoot); `steam` saw inside")
    bw = st("bone_untouched", "bowl", "")
    th = [hold(f0, a)] + ease_to(sid, "thought", L, a, b, n=10, why="'MEAT': the bubble blooms full")
    beat(sid, 163, L, "thought", "ease", "the bubble blooms full: the steaming steak (eased 10 f, arrives on the vowel)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"dog": A(f0, [hold(f0, d)], blinks=[L + 40]), "thought": A(f0, th), "bowl": A(f0, [hold(f0, bw)])},
         loops=[breath("dog", f0, f1, 2.0, 135), zloop("actor:thought", "rise", f0, L - 10, 1.0, 40, why="the dots bob up (-1..1 = 6 px), stop on a zero as the bubble blooms"), saw("actor:thought", "steam", L, f1, 50, "steam curls inside the bubble")])
    note(sid, L - 10, "thought", f"QUIET (Director). 'MEAT' (S {S(163)}): the bubble blooms eased {L - 10}-{L} (no overshoot); steam inside `steam` saw 50 f; dog blink {L + 40}")
    need(sid, "dog lying_eyes_up_right_night (dy, blink); thought dots (rise) -> bubble_steak (eased: bloom by blend) reads steam saw; bowl bone_untouched")

# ====================================================================== THE LESSON 35-43 (C)
MATCH = {}
def s35():
    sid = "35"; f0, f1 = fr(sid); L = B(166)
    h = st("bandaged_set_bowl_side", "farmer_hand", "the bandaged hand holding the bowl: `down` 0-1 = lowered to the cloth (with the bowl)")
    a, b = st("bone_untouched", "bowl", "held above the crate"), st("down", "bowl", "set down on the cloth (eased 14 f: lower by blend)")
    dg = st("soft_behind_mesh", "dog", "soft behind the mesh")
    hand = [hold(f0, h, down=0.0)] + chan(sid, "farmer_hand", "down", L - 14, L, 0.0, 1.0, "in_out_cubic", "the hand sets the bowl down (with the bowl's blend)")
    bowl = [hold(f0, a)] + ease_to(sid, "bowl", L, a, b, n=14, why="'CALL': the bowl touches down")
    beat(sid, 166, L, "bowl", "ease", "the bowl touches down on the cloth (eased 14 f; quiet: no settle bounce)", "beat", target=b)
    tag, Lt = tag_in(sid, "tag_fl")
    ks = cam(sid, "push", about=[420, 900]); MATCH["35"] = ks[-1]["scale"]
    shot(sid, camera=ks, actors={"farmer_hand": A(f0, hand), "bowl": A(f0, bowl), "dog": A(f0, [hold(f0, dg)], blinks=[f0 + 20])}, overlays=[tag],
         loops=[breath("dog", f0, f1, 2.0, 120), loop("light", "lamp", f0, f1, 0.03, 47, why="the lamp at the left")])
    note(sid, Lt - 10, "tag_fl", f"QUIET (Director). Slides in {Lt - 10}-{Lt}; then the set-down: one thing at a time")
    note(sid, L - 14, "farmer_hand + bowl", f"'CALL' (S {S(166)}): the hand and bowl lower {L - 14}-{L} (in_out, no overshoot), at rest {f1 - L} f; the match cut to 36 on {f1}: same spot, same framing ({CAMS[sid]['z1']})")
    need(sid, "farmer_hand bandaged_set_bowl_side reads down 0-1; bowl bone_untouched -> down (eased); dog soft_behind_mesh (dy, blink); st['light']['lamp']; tag_fl slide")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = B(169)
    m = st("set_tiffin_side_34FL", "mother", "her hand setting the 1-tier tiffin down at the same spot (already down at the cut: the match)")
    a, b = st("far_phone_34FR", "son", "far end, on his phone"), st("look_up_curious", "son", "looks up, curious (eased 12 f)")
    tf = st("tiers1", "tiffin", "one tier")
    son = [hold(f0, a)] + ease_to(sid, "son", L, a, b, n=12, why="'a-dap-TA-tion': he looks up")
    beat(sid, 169, L, "camera", "cam", "rack focus from the tiffin to the son's face (eased 14 f, arrives on the vowel)", "beat", ch="rack", v=1.0)
    beat(sid, 169, L, "son", "ease", "the son looks up, curious (eased 12 f, same arrival as the rack)", "beat", target=b)
    rack = lambda f: dict(rack=round(ioc((f - (L - 14)) / 14.0), 6))
    shot(sid, camera=cam(sid, "push", about=[420, 900], z_start=MATCH["35"], more=rack), actors={"mother": A(f0, [hold(f0, m)]), "son": A(f0, son, blinks=[L + 26]), "tiffin": A(f0, [hold(f0, tf)])},
         overlays=[tag_carry(sid, "tag_fl")], loops=[breath("mother", f0, f1, 1.5, 135), breath("son", f0, f1, 2.0, 120)])
    MOVES.append(dict(sid=sid, actor="camera", ch="rack", start=L - 14, L=L, kind="camera"))
    note(sid, f0, "camera", f"QUIET (Director). MATCH CUT: opens on 35's last framing ({MATCH['35']} about [420, 900]) and keeps drifting in; `rack` 0 -> 1 in_out {L - 14}-{L} ('a-dap-TA-tion' S {S(169)})")
    note(sid, L - 12, "son", f"looks up eased {L - 12}-{L}; blink {L + 26}; the mother's hand breathes 1.5 px")
    need(sid, "mother set_tiffin_side_34FL (dy); son far_phone_34FR -> look_up_curious (eased), dy, blink; tiffin tiers1; camera reads rack 0-1 (0 = tiffin sharp, 1 = the son); tag_fl static")

MORNING = [540, 800]
def s37():
    sid = "37"; f0, f1 = fr(sid); L = B(173)
    a, b = st("table_34FR_morning1", "son", "big at the table, phone in hand"), st("phone_down_reach", "son", "the phone face down, reaching for the tiffin")
    m = st("counter_slide_34FL", "mother", "behind the counter, sliding the tiffin: `slide` 0-1 = her arm with the tiffin")
    t0, t1 = st("tiers1", "tiffin", "at her side of the counter"), st("slid", "tiffin", "slid to him (eased 14 f: slide by blend)")
    tif = [hold(f0, t0)] + ease_to(sid, "tiffin", L, t0, t1, n=14, why="'EV-ery': the tiffin slides to him")
    mom = [hold(f0, m, slide=0.0)] + chan(sid, "mother", "slide", L - 14, L, 0.0, 1.0, "in_out_cubic", "her arm with the tiffin")
    son = [hold(f0, a)] + swap(sid, "son", L, a, b, over=0.04, sn=4, why="'EV-ery': phone down, reach")
    beat(sid, 173, L, "tiffin", "ease", "the tiffin slides to him (eased 14 f)", "beat", target=t1)
    beat(sid, 173, L, "son", "swap", "he puts the phone face down and reaches (2 f, 1.04 -> 1)", "beat", target=b)
    shot(sid, camera=cam(sid, "push", about=MORNING), actors={"son": A(f0, son, blinks=[f0 + 18]), "mother": A(f0, mom, blinks=[L + 20]), "tiffin": A(f0, tif)}, overlays=[tag_carry(sid, "tag_fl")],
         loops=[breath("son", f0, f1, 2.0, 120), breath("mother", f0, f1, 2.5, 150), loop("actor:son", "scroll", f0, L - 16, 1.0, 30, why="thumb scroll on the phone (-1..1 = 2 px)")])
    note(sid, L - 14, "tiffin + mother + son", f"'EV-ery' (S {S(173)}) - 1: the tiffin and her arm slide {L - 14}-{L} (in_out); the son's swap lands on {L} (two things on one frame); blinks son {f0 + 18}, mother {L + 20}")
    note(sid, f0, "camera", "KT_TABLE: the mornings 37, 41, 42, 43 open on 1.0 about [540, 800] with the same drift rate")
    need(sid, "son table_34FR_morning1 (scroll) -> phone_down_reach (dy, blink); mother counter_slide_34FL reads slide 0-1 (dy, blink); tiffin tiers1 -> slid (eased); tag_fl static")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = G(180)
    a, b = st("open_lid_34FL", "son", "opening the lid"), st("cheek_hands_bliss", "son", "both ball hands at the cheeks, eyes shut in bliss, shoulders up (no blink)")
    m = st("soft_proud", "mother", "soft behind, a small proud smile")
    son = [hold(f0, a)] + windup(L, 6, 3.0, "he sinks in first") + swap(sid, "son", L, a, b, over=0.06, sn=6, why="'GIFT': the gasp of delight")
    beat(sid, 180, L, "son", "swap", "G5b: both ball hands fly to his cheeks, eyes shut in bliss (6 f wind-up, 2 f swap, 1.06 settle)", "gag", target=b, gag="G5b")
    shot(sid, camera=cam(sid, "push"), actors={"son": A(f0, son, blinks=[f0 + 20]), "mother": A(f0, [hold(f0, m)], blinks=[L + 24])}, overlays=[tag_carry(sid, "tag_fl")],
         loops=[breath("son", f0, L - 8, 2.0, 120), breath("son", L + 8, f1, 2.5, 120), breath("mother", f0, f1, 2.0, 150), saw("bg:steam", "rise", f0, f1, 50, "steam curling up from the open tiffin")])
    note(sid, L - 7, "son", f"'GIFT' (S {S(180)}) + 1: wind-up {L - 7}-{L - 1} (dy +3, out_cubic), the swap on {L} (1.06 -> 1 over 6 f), held {f1 - L} f with the steam; blink {f0 + 20} (before); mother blink {L + 24}")
    need(sid, "son open_lid_34FL -> cheek_hands_bliss (dy, blink); mother soft_proud (dy, blink); bg steam rise")

def s39():
    sid = "39"; f0, f1 = fr(sid); L1 = G(182); L2 = G(184)
    a, b, c = st("counter_34FR_apron", "mother", "at the counter"), st("knife_squint", "mother", "squinting over the knife (no blink)"), st("heart_soft_smile", "mother", "setting the heart paratha in with both hands, soft smile")
    t0, t1, t2 = st("tiers1_open", "tiffin", "one tier, open"), st("tiers2_carrot", "tiffin", "tier 2: carrot flowers"), st("tiers3_heart", "tiffin", "tier 3: the heart paratha")
    mom = [hold(f0, a)] + swap(sid, "mother", L1, a, b, over=0.05, why="'EF-fort': the knife squint") + swap(sid, "mother", L2, b, c, over=0.05, why="'LOVE': the heart")
    tif = [hold(f0, t0)] + swap(sid, "tiffin", L1, t0, t1, over=0.04, sn=4, why="tier 2 set on") + swap(sid, "tiffin", L2, t1, t2, over=0.04, sn=4, why="tier 3 set on")
    beat(sid, 182, L1, "mother", "swap", "G6: tier 2, carrot flowers set on; her knife squint", "gag", target=b, gag="G6")
    beat(sid, 184, L2, "mother", "swap", "G6: tier 3, the heart paratha set on with both hands; soft smile", "gag", target=c, gag="G6")
    shot(sid, camera=cam(sid, "push"), actors={"mother": A(f0, mom, blinks=[f0 + 14, L2 + 30]), "tiffin": A(f0, tif)}, overlays=[tag_carry(sid, "tag_fl")],
         loops=[breath("mother", f0, f1, 2.5, 135)])
    note(sid, L1, "mother + tiffin", f"'EF-fort' (S {S(182)}, UNCERTAIN: Editor flag; the vowel read after the glottal dip) + 1: knife_squint and tier 2 on {L1}; 'LOVE' (S {S(184)} hedge) + 1: heart_soft_smile and tier 3 on {L2} (each 2 f, 1.05 / 1.04 settles); {L2 - L1} f apart (one accent a second is broken by the words: listed); blinks {f0 + 14}, {L2 + 30}")
    need(sid, "mother counter_34FR_apron -> knife_squint -> heart_soft_smile (dy, blink); tiffin tiers1_open -> tiers2_carrot -> tiers3_heart; tag_fl static")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = 4225
    sl = st(["asleep_stir_a", "asleep_stir_b"], "mother", "asleep on her feet, the stir on a 2-drawing cycle (12 f each); mouth open")
    b = st("jolt_awake_stir", "mother", "the head-jolt awake, eyes open; then `stir` saw = she stirs on (no blink)")
    tf = st("tiers4", "tiffin", "four tiers on the counter")
    mom = [hold(f0, sl, cycle_on=12, stir=0.0)] + swap(sid, "mother", L, None, b, over=0.06, sn=6, why="the 2 f head-jolt awake")
    beat(sid, None, L, "mother", "swap", "G6: the 2 f head-jolt awake (the Director's 'time' + 37, after the time-jump reads)", "free", target=b, gag="G6")
    USED.add(186)
    shot(sid, camera=cam(sid, "push"), actors={"mother": A(f0, mom, mouth=[[f0, "open"], [L, "shut"]]), "tiffin": A(f0, [hold(f0, tf)])}, overlays=[tag_carry(sid, "tag_fl")],
         loops=[breath("mother", f0, L - 2, 3.0, 150), saw("actor:mother", "stir", L + 8, f1, 24, "she stirs on: the spoon round the pot, 24 f a turn"), breath("mother", L + 8, f1, 2.5, 120)])
    note(sid, f0, "mother", f"the HARD CUT on 'time' (S of 'time' 4197 is inside the shot; the time-jump is the cut): asleep_stir_a/b every 12 f (24 f a stir; the Director's 'on twos' = 4 f a stir would read as a judder); slow sleep breath 3 px / 150 f; mouth 'open'")
    note(sid, L, "mother", f"the head-jolt on {L} (1.06 -> 1 over 6 f; mouth 'shut'), then `stir` saw 24 f from {L + 8}; no blink (asleep, then wide awake); deadpan: the drift is the only camera move")
    need(sid, "mother asleep_stir cycle (st gives a/b) -> jolt_awake_stir reads stir (saw) and mouth ('open'/'shut'), dy; tiffin tiers4; tag_fl static")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = G(189)
    a, b = st("table_phone_up", "son", "phone up in one hand"), st("nod_glance_phone", "son", "glances up, smiles, nods once (`dy` = the nod)")
    m = st("counter_slide_34FL", "mother", "behind the counter")
    tf = st("tiers4", "tiffin", "")
    son = [hold(f0, a)] + swap(sid, "son", L, a, b, over=0.04, sn=4, why="'GIFTS': the glance and nod") + [K(L + 2, dy=0.0), K(L + 8, ease="in_out_cubic", dy=4.0, why="the nod down 4 px"), K(L + 16, ease="in_out_cubic", dy=0.0)]
    MOVES.append(dict(sid=sid, actor="son", ch="dy", start=L + 2, L=L + 16, kind="nod"))
    beat(sid, 189, L, "son", "swap", "G7b: he glances up, smiles and nods once (2 f swap, 1.04; the nod dy 4 px over 14 f)", "gag", target=b, gag="G7b")
    tag, Lt = tag_in(sid, "tag_lucas")
    shot(sid, camera=cam(sid, "push", about=MORNING), actors={"son": A(f0, son, blinks=[L + 24]), "mother": A(f0, [hold(f0, m)], blinks=[f0 + 40]), "tiffin": A(f0, [hold(f0, tf)])}, overlays=[tag],
         loops=[breath("son", L + 18, f1, 2.0, 120), loop("actor:son", "scroll", f0, L - 2, 1.0, 30, why="thumb scroll"), breath("mother", f0, f1, 2.5, 150)])
    note(sid, Lt - 10, "tag_lucas", f"slides in {Lt - 10}-{Lt}")
    note(sid, L, "son", f"'GIFTS' (S {S(189)}) + 1: nod_glance_phone on {L} (1.04 -> 1 over 4 f), the nod dy 0 -> 4 -> 0 px {L + 2}-{L + 16} (in_out); scroll until {L - 2}; breath from {L + 18}; blink {L + 24}; mother blink {f0 + 40}")
    need(sid, "son table_phone_up (scroll) -> nod_glance_phone (dy = the nod, blink); mother counter_slide_34FL (dy, blink); tiffin tiers4; tag_lucas slide")

def s42():
    sid = "42"; f0, f1 = fr(sid); L = G(193)
    s = st("take_no_look", "son", "takes it without looking up; `scroll` thumb")
    a, b = st("counter_watch", "mother", "watching him"), st("smile_fade", "mother", "her smile fades a notch")
    tf = st("tiers4", "tiffin", "")
    mom = [hold(f0, a)] + swap(sid, "mother", L, a, b, over=0.0, why="'NOR-mal': the smile fades a notch (no overshoot: a small loss)")
    beat(sid, 193, L, "mother", "swap", "G7b: her smile fades a notch (2 f, no overshoot)", "gag", target=b, gag="G7b")
    USED.add(191)
    shot(sid, camera=cam(sid, "push", about=MORNING), actors={"son": A(f0, [hold(f0, s)], blinks=[f0 + 30]), "mother": A(f0, mom, blinks=[f0 + 18]), "tiffin": A(f0, [hold(f0, tf)])}, overlays=[tag_carry(sid, "tag_lucas")],
         loops=[breath("son", f0, f1, 2.0, 120), loop("actor:son", "scroll", f0, f1, 1.0, 30, why="thumb scroll, never looks up"), breath("mother", f0, f1, 2.5, 150)])
    note(sid, L, "mother", f"'NOR-mal' (S {S(193)} hedge) + 1: smile_fade on {L} (2 f, no overshoot); the son scrolls the whole shot; blinks son {f0 + 30}, mother {f0 + 18} (none after the fade)")
    need(sid, "son take_no_look (scroll, dy, blink); mother counter_watch -> smile_fade (dy, blink); tiffin tiers4; tag_lucas static")

def s43():
    sid = "43"; f0, f1 = fr(sid); L = G(195); Ls = 4530; Lk = 4560
    a, b, c = st("palm_out_scroll", "son", "palm held out sideways, eyes on the phone (`scroll`)"), st("palm_out_full", "son", "the full tiffin in his open palm"), st("slide_back_no_look", "son", "slides yesterday's empty tiffin back without looking")
    m0, m1, m2 = st("counter_hold_tiffin", "mother", "holding the full tiffin"), st("place_in_palm", "mother", "sets it in his palm"), st("flat_look_down", "mother", "a flat small look down at the empty one")
    tf = st("tiers4", "tiffin", "the full tiffin (in her hands, then his)")
    e0, e1 = st("yesterday", "tiffin_empty", "yesterday's empty tiffin by his elbow"), st("slid_back", "tiffin_empty", "slid back across the table: `slide` 0-1 = 30 px in 3 drawings on twos (as the bowl push in 19)")
    son = [hold(f0, a)] + swap(sid, "son", L, a, b, over=0.04, sn=4, why="'ex-PEC-ted': the tiffin lands in his palm") + swap(sid, "son", Ls, b, c, over=0.04, sn=4, why="the slide back")
    mom = [hold(f0, m0)] + swap(sid, "mother", L, m0, m1, over=0.04, sn=4, why="she sets it in his palm") + swap(sid, "mother", Lk, m1, m2, over=0.0, why="the flat look (settled at once)")
    emp = [hold(f0, e0, slide=0.0)] + swap(sid, "tiffin_empty", Ls, e0, e1, over=0.0) + steps(sid, "tiffin_empty", "slide", Ls, [0.33, 0.67, 1.0], 2, "30 px in 3 drawings on twos")
    beat(sid, 195, L, "mother", "swap", "G7b: she sets the full tiffin in his open palm (he is still scrolling)", "gag", target=m1, gag="G7b")
    beat(sid, None, Ls, "son", "swap", "he slides yesterday's empty tiffin back without looking (30 px, 3 drawings: the bowl push of 19)", "free", target=c, gag="G7b")
    beat(sid, None, Lk, "mother", "swap", "she looks down at it: a flat small look; at rest by 4569", "free", target=m2)
    shot(sid, camera=cam(sid, "push", about=MORNING), actors={"son": A(f0, son), "mother": A(f0, mom, blinks=[f0 + 14]), "tiffin": A(f0, [hold(f0, tf)]), "tiffin_empty": A(f0, emp)},
         overlays=[tag_carry(sid, "tag_lucas")],
         loops=[breath("son", f0, f1, 2.0, 120), zloop("actor:son", "scroll", f0, Lk, 1.0, 30, why="thumb scroll; stops on a zero as she looks down"), breath("mother", f0, f1, 2.5, 150)])
    note(sid, L, "mother + son", f"'ex-PEC-ted' (S {S(195)}, UNCERTAIN: Editor flag; the PEC vowel read after s 4489-4495 and the p closure) + 1: place_in_palm and palm_out_full on {L} (1.04 -> 1 over 4 f); the Director had 4493 on 'expected' + 16")
    note(sid, Ls, "son + tiffin_empty", f"the slide back on {Ls}: slide_back_no_look, `slide` .33 / .67 / 1 on {Ls}, {Ls + 2}, {Ls + 4} (30 px); {Ls - L} f after the palm (>= 24)")
    note(sid, Lk, "mother", f"flat_look_down on {Lk} (2 f, no overshoot: at rest on {Lk + 1}, before 4569); then the 1.2 s beat holds: breath only, the son's scroll stops on a zero at {Lk}; mother blink {f0 + 14} only (none on the flat look)")
    need(sid, "son palm_out_scroll -> palm_out_full -> slide_back_no_look (scroll, dy); mother counter_hold_tiffin -> place_in_palm -> flat_look_down (dy, blink); tiffin tiers4 (drawn in whichever hand the mother's / son's drawing holds); tiffin_empty yesterday -> slid_back reads slide 0-1; tag_lucas static")

# ====================================================================== THE 80 AND THE 20, THE MORAL 44-52 (C, A), QUIET
def s44():
    sid = "44"; f0, f1 = fr(sid); L = B(199)
    a, b = st("night_hold_empty_tier", "mother", "tired, holding the empty fifth tier"), st("set_empty_on_top", "mother", "sets it on the stack anyway (eased 14 f)")
    t0, t1 = st("tiers4_full", "tiffin", "four tiers packed"), st("tiers5_top_empty", "tiffin", "the empty fifth on top (same blend)")
    mom = [hold(f0, a)] + ease_to(sid, "mother", L, a, b, n=14, why="'YOU': the empty tier goes on top")
    tif = [hold(f0, t0)] + ease_to(sid, "tiffin", L, t0, t1, n=14, why="(with her hands)")
    beat(sid, 199, L, "mother", "ease", "she sets the empty tier on top of the stack (eased 14 f)", "beat", target=b)
    tag, Lt = tag_in(sid, "tag_kt")
    shot(sid, camera=cam(sid, "push"), actors={"mother": A(f0, mom, blinks=[f0 + 30]), "tiffin": A(f0, tif)}, overlays=[tag], loops=[breath("mother", f0, f1, 3.0, 150)])
    note(sid, L - 14, "mother + tiffin", f"QUIET (lead: from 'Then one day'). Tag slides in {Lt - 10}-{Lt}; 'YOU' (S {S(199)}): the tier set on top eased {L - 14}-{L}; tired breath 3 px / 150 f; blink {f0 + 30}")
    need(sid, "mother night_hold_empty_tier -> set_empty_on_top (eased), dy, blink; tiffin tiers4_full -> tiers5_top_empty (eased, with her hands); tag_kt slide")

def s45():
    sid = "45"; f0, f1 = fr(sid); Ls = 4700; L = 4720
    s = st("far_phone_head_down", "son", "far end, eyes on the phone"); tf = st("row5_four_full", "tiffin", "the five tiers in a row, four full and steaming, the fifth bare")
    stm = st("loop", "steam", "steam over the four full tiers (`rise` saw)"); st("swell", "steam", "(the swell is st['light']['steam'] 0 -> 1 -> 0)")
    light = [dict(f=f0, steam=0.0), dict(f=Ls, steam=0.0), dict(f=L, ease="in_out_cubic", steam=1.0, why="the steam lifts in one breath"), dict(f=L + 40, ease="in_out_cubic", steam=0.0, why="and settles back")]
    MOVES.append(dict(sid=sid, actor="light", ch="steam", start=Ls, L=L, kind="light"))
    beat(sid, None, L, "light", "light", "the four tiers' steam lifts in one breath (the Director's frame, in the gap before 'and they'); the empty one stays bare", "free", ch="steam", v=1.0)
    USED.add(203)
    shot(sid, camera=cam(sid, "push"), actors={"son": A(f0, [hold(f0, s)], blinks=[f0 + 24]), "tiffin": A(f0, [hold(f0, tf)]), "steam": A(f0, [hold(f0, stm)])}, overlays=[tag_carry(sid, "tag_kt")], light=light,
         loops=[breath("son", f0, f1, 2.0, 120), loop("actor:son", "scroll", f0, f1, 1.0, 30, why="thumb scroll"), saw("actor:steam", "rise", f0, f1, 60, "steam rising off the four full tiers")])
    note(sid, Ls, "light", f"QUIET. The swell: `steam` 0 -> 1 in_out {Ls}-{L}, back to 0 {L}-{L + 40} (one breath of steam, a designed rise and fall); steam `rise` saw all shot; son blink {f0 + 24}")
    need(sid, "son far_phone_head_down (scroll, dy, blink); tiffin row5_four_full; steam loop reads rise (saw) and st['light']['steam'] 0-1 (the swell: denser, taller)")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = B(209)
    s = st("close_phone_34FR", "son", "the phone's glow on his face, eyes stay on the phone"); stm = st("loop", "steam", "soft foreground steam (`rise` saw)"); st("curl_past", "steam", "(the curl is `curl` 0-1 on the steam actor)")
    sk = [hold(f0, stm, curl=0.0)] + chan(sid, "steam", "curl", L, L + 60, 0.0, 1.0, "linear", "a curl of steam rises past his face (smooth, 60 f)")
    beat(sid, 209, L, "steam", "chanstart", "the steam curl starts rising past his face (smooth, 60 f); his eyes stay on the phone", "free", ch="curl", v=0.0)
    shot(sid, camera=cam(sid, "pull"), actors={"son": A(f0, [hold(f0, s)], blinks=[f0 + 16, L + 70]), "steam": A(f0, sk)}, overlays=[tag_carry(sid, "tag_kt")],
         loops=[breath("son", f0, f1, 2.0, 120), loop("light", "glow", f0, f1, 0.04, 53, why="the phone glow flickers softly on his face"), saw("actor:steam", "rise", f0, f1, 60, "foreground steam")])
    note(sid, L, "steam", f"QUIET. 'EIGH-ty' (S {S(209)} hedge) - 1: `curl` 0 -> 1 linear {L}-{L + 60}; blinks {f0 + 16}, {L + 70}; phone glow flicker")
    need(sid, "son close_phone_34FR (dy, blink); steam loop reads rise (saw) and curl 0-1 (the curl past his face); st['light']['glow']; tag_kt static")

def s47():
    sid = "47"; f0, f1 = fr(sid)
    e = st("eyes_ecu_slide_up", "son", "his eyes leave the phone: `pupil` 0-1 = down at the phone -> up to the right")
    son = [hold(f0, e, pupil=0.3), K(f0 + 30, ease="out_cubic", pupil=1.0, why="the eyes are already moving at the cut and slow to a stop")]
    MOVES.append(dict(sid=sid, actor="son", ch="pupil", start=f0, L=f0 + 30, kind="in-progress"))
    beat(sid, None, f0 + 30, "son", "chan", "the eyes arrive up right (already moving at the cut, out_cubic)", "free", ch="pupil", v=1.0)
    USED.add(214)
    shot(sid, camera=cam(sid, "push"), actors={"son": A(f0, son)}, loops=[breath("son", f0, f1, 2.0, 110)])
    note(sid, f0, "son", f"QUIET. Drawn moving (Director): `pupil` .3 -> 1 out_cubic {f0}-{f0 + 30}, then held; no blink (the first look away from the phone)")
    need(sid, "son eyes_ecu_slide_up reads pupil 0-1 (dy)")

def s48():
    sid = "48"; f0, f1 = fr(sid); L = B(218)
    a, b = st("lift_empty_tier_34FL", "son", "lifting only the empty top tier"), st("tilt_empty_look", "son", "tilts it toward him and looks in (eased 14 f, no comic face)")
    m = st("doorway_soft", "mother", "soft in the doorway"); tf = st("four_full_one_lifted", "tiffin", "")
    son = [hold(f0, a)] + ease_to(sid, "son", L, a, b, n=14, why="'DID-n't': he looks into the empty tier")
    beat(sid, 218, L, "son", "ease", "he tilts the empty tier toward him and looks in (eased 14 f)", "beat", target=b)
    USED.add(216)
    shot(sid, camera=cam(sid, "push"), actors={"son": A(f0, son, blinks=[L + 40]), "mother": A(f0, [hold(f0, m)], blinks=[f0 + 26]), "tiffin": A(f0, [hold(f0, tf)])},
         loops=[breath("son", f0, f1, 2.0, 120), breath("mother", f0, f1, 2.5, 150), saw("bg:steam", "rise", f0, f1, 60, "steam off the four full tiers")])
    note(sid, L - 14, "son", f"QUIET. 'DID-n't' (S {S(218)}): the tilt eased {L - 14}-{L}; blinks son {L + 40}, mother {f0 + 26}")
    need(sid, "son lift_empty_tier_34FL -> tilt_empty_look (eased), dy, blink; mother doorway_soft (dy, blink); tiffin four_full_one_lifted; bg steam")

def s49():
    sid = "49"; f0, f1 = fr(sid); L = B(222)
    a, b = st("crate_cloth", "stack", "crate and cloth"), st("basin_on_top", "stack", "the basin set on top (eased 20 f, with the hand)")
    h = st("bandaged_basin_in", "farmer_hand", "the bandaged hand with the basin: `enter` 0-1 = in from the top right edge to the stack")
    dg = st("mesh_face_34F_dusk", "dog", "beside the stack behind the mesh")
    hand = [hold(f0, h, enter=0.0)] + chan(sid, "farmer_hand", "enter", L - 20, L, 0.0, 1.0, "in_out_cubic", "the hand brings the basin in from the edge and sets it down")
    stack = [hold(f0, a)] + ease_to(sid, "stack", L, a, b, n=20, why="'MORE': the basin on top")
    beat(sid, 222, L, "stack", "ease", "the bandaged hand sets the basin on top of the stack (in from the top right, eased 20 f)", "beat", target=b)
    USED.add(220)
    shot(sid, camera=cam(sid, "push"), actors={"stack": A(f0, stack), "farmer_hand": A(f0, hand), "dog": A(f0, [hold(f0, dg)], blinks=[f0 + 16, L + 24])},
         loops=[breath("dog", f0, f1, 2.0, 120)])
    note(sid, L - 20, "farmer_hand + stack", f"QUIET. 'MORE' (S {S(222)} hedge): the hand enters and sets the basin {L - 20}-{L} (in_out, one move; 14 f would cross the frame at 2x the ladder's hand speed), the hand rests on it to the cut; dog blinks {f0 + 16}, {L + 24}")
    need(sid, "stack crate_cloth -> basin_on_top (eased, with the hand); farmer_hand bandaged_basin_in reads enter 0-1; dog mesh_face_34F_dusk (dy, blink)")

def s50():
    sid = "50"; f0, f1 = fr(sid); L = B(227)
    a, b = st("step_sit_34FR_bandage", "farmer", "sitting on the step, looking toward the kennel"), st("step_look_bandage", "farmer", "eyes down to the bandaged hand (eased 12 f)")
    fm = [hold(f0, a)] + ease_to(sid, "farmer", L, a, b, n=12, why="'VAL-ue': eyes to the bandage")
    beat(sid, 227, L, "farmer", "ease", "his eyes go down to the bandaged hand (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"farmer": A(f0, fm, blinks=[f0 + 20])}, loops=[breath("farmer", f0, f1, 2.5, 150), loop("light", "lamp", f0, f1, 0.03, 47, why="the lamp behind him")])
    note(sid, L - 12, "farmer", f"QUIET. 'VAL-ue' (S {S(227)}): eyes eased {L - 12}-{L}; blink {f0 + 20} (before); lamp flicker")
    need(sid, "farmer step_sit_34FR_bandage -> step_look_bandage (eased), dy, blink; st['light']['lamp']")

def s51():
    sid = "51"; f0, f1 = fr(sid); L = B(231)
    a, b = st("bowl_close_34FL_dusk", "dog", "chin on paws, eyes on the bowl"), st("eyes_to_step", "dog", "the eyes slide toward the house step, head still (eased 12 f)")
    bw = st("bone_untouched", "bowl", "")
    dog = [hold(f0, a)] + ease_to(sid, "dog", L, a, b, n=12, why="'RAI-ses': the eyes to the step")
    beat(sid, 231, L, "dog", "ease", "his eyes slide from the bone toward the step (eased 12 f)", "beat", target=b)
    shot(sid, camera=cam(sid, "push"), actors={"dog": A(f0, dog, blinks=[f0 + 24]), "bowl": A(f0, [hold(f0, bw)])}, loops=[breath("dog", f0, f1, 2.0, 135)])
    note(sid, L - 12, "dog", f"QUIET. 'RAI-ses' (S {S(231)} hedge): eyes eased {L - 12}-{L}; blink {f0 + 24}; breath; no tail")
    need(sid, "dog bowl_close_34FL_dusk -> eyes_to_step (eased), dy, blink; bowl bone_untouched")

def s52():
    sid = "52"; f0, f1 = fr(sid)
    d = st("lying_34FR_toward_bowl_dusk", "dog", "lying by the bowl, face toward it"); bw = st("bone_untouched", "bowl", "big in the foreground where frame 1's bone landed")
    fm = st("step_sit_far_bandage", "farmer", "far on the step, the bandaged hand"); sk = st("set_stacked", "stack", "as frame 1")
    USED.add(233)
    shot(sid, camera=cam(sid, "push", about=[540, 760]), actors={"dog": A(f0, [hold(f0, d)], blinks=[f0 + 40]), "bowl": A(f0, [hold(f0, bw)]), "farmer": A(f0, [hold(f0, fm)], blinks=[f0 + 70]), "stack": A(f0, [hold(f0, sk)])},
         loops=[breath("dog", f0, f1, 2.0, 135), breath("farmer", f0, f1, 2.0, 150), loop("light", "lamp", f0, f1, 0.03, 47, why="the house lamp")])
    note(sid, f0, "all", f"QUIET. No beat: KEN_IN_LOW again, opening on frame 1's framing (1.0 about [540, 760], same drift rate); breath, lamp flicker, blinks dog {f0 + 40}, farmer {f0 + 70}; hard cut to the card on {f1}")
    need(sid, "dog lying_34FR_toward_bowl_dusk (dy, blink); bowl bone_untouched; farmer step_sit_far_bandage (dy, blink); stack set_stacked; st['light']['lamp']")

FUNCS = [globals()["s%d" % k] for k in range(1, 53)]
for fn in FUNCS: fn()

# exact landing frames per shot, written into beats (fish lesson: the artists' code and the beats agree)
for b in BEATS:
    shots[b["sid"]].setdefault("marks", []).append({k: v for k, v in dict(f=b["L"], actor=b["actor"], to=b["target"], ch=b["ch"], word=WORDS[b["word"]]["w"] if b["word"] else None,
                                                                            S=b["S"], rule=b["rule"], gag=b["gag"], what=b["what"]).items() if v is not None})
for sid in shots: shots[sid].get("marks", []).sort(key=lambda m: m["f"])

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-10",
            quiet_shots=sorted(QUIET_SHOTS, key=int),
            rules="every change keyed drawing -> drawing_b with blend 0 -> 1 (blend >= .5 = drawing B on screen); swaps 2 f with .5 on the landing frame and a blend settle "
                  "1.03-1.06 -> 1 over 4-6 f (gag stretches only); eased moves in_out 10-26 f where the notes say 'eased' (lerp by blend); jokes S+1 on the stressed vowel, "
                  "other beats S-1; quiet shots (6-15, 22-36, 44-52): eased only, no overshoot, no gag; the dog freezes 10 f before the snap cut (214); one camera jolt "
                  "(shot 3, 224, 12 px, 8 f); linear camera drift >= 0.5 px a frame on every shot; breath 2-3 px / 108-150 f; blinks 3 f; no size keys; hard cuts; "
                  "each shot's `marks` lists its exact landing frames; end = the standard card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
