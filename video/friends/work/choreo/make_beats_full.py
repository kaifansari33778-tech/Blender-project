"""Choreographer: friends FULL video (shotlist_full.json, 52 story shots + end card, frames 0-5246, end card from 5069), 2026-12-11.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json and swaps_full.txt; checks every
landing through build/timeline.py and evaluates the timeline on every frame (check_full.py, exec'd at the end).

Started from video/old_mountain/work/choreo/make_beats_full.py (helpers copied). Method for THIS video (lead, 2026-12-11):
  * HARD LATCHES ONLY. Every drawing change is keyed drawing = A, drawing_b = B, blend 0 on L-1 and blend 1 (or 1 + overshoot) ON L: drawing B is
    on screen from L and on every frame after it (latched). blend is NEVER strictly between 0 and 1 on any frame (no cross-dissolve, no ghost);
    the checker scans every actor on every frame for it. A settle is blend 1.04-1.06 on L easing back to 1 over 4-8 f (draw B; the overshoot
    is a position/size settle of B, never a mix with A).
  * Small moves inside a drawing are LAYERS turned or slid about their joint (`arm.lift`, `hand.in`, `icon.rise`, `mud.fall` ...): eased 8-14 f,
    never a limb in-between, never a dissolve.
  * Gags land 0-3 f BEFORE the stressed vowel: L = min(S, Editor vowel) - 1 (S = the vowel onset read by hand on two bands of the voice, table OV;
    the Editor's vowel from timing.md where the word is a sentence stress). Other beats arrive on S - 1 as well; reactions 2-4 f after the act.
  * QUIET zones (lead): 1080-1945 (12-21), 2279-3285 (25-34), 3962 to the card (42-52): no gag motion, no overshoot, no wind-up; latched swaps
    with blend exactly 1, eased layer moves. 'I'm not okay' (18): no zoom and no push (a constant 1.05 frame with a 0.6 px/f tilt for life).
  * Nothing starts in the first 15 f after a cut or the last 24 f before the next one, except the rows in EXEMPT (motion across the cut, the cut
    is the beat, a ripple whose landing is inside the window).
  * Life: every shot's camera moves >= 0.52 px a frame (mean over the whole frame); breathing 2-3 px over 120-150 f; blinks 3 f shut, never on a
    shocked, eyes-shut, asleep or crying face; mouths flap only on characters who talk (5, 19, 37, 41).
  * No shake anywhere (CONTRACT 8). Hard cuts only.
"""
import json, os, sys, math, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
LO = np.load(os.path.join(HERE, "lo60.npy"))
END = 5069; TOTAL = 5247
QUIET_RANGES = [(1080, 1946), (2279, 3286), (3962, END)]
def quiet_at(f): return any(a <= f < b for a, b in QUIET_RANGES)
QUIET_SHOTS = {sid for sid in ORDER if sid != "end" and quiet_at(SHOT[sid]["f0"])}
# shots outside the lead's quiet zones that the Director plays warm / plain (no overshoot either): 9-11, 35-36
SOFT_SHOTS = {"9", "10", "11", "35", "36"}

# ---------------------------------------------------------------- the Editor's vowel frames (timing.md, sentence stresses)
ED = {}
for m in re.finditer(r"\| \*\*([^*]+)\*\* \((\d+)\) \| (\d+) \| \*\*(\d+)\*\*", open(os.path.join(ROOT, "timing.md"), encoding="utf-8").read()):
    ED[int(m.group(2))] = int(m.group(4))

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read by hand on lo60.npy (150-900 Hz)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = no clear edge.
OV = {
    5: (84, "ROPE: 'the' to 80, r 81-83, o 84 (Editor 82)"),
    9: (186, "SLIPPED: s 173-184, l 185, i 186"),
    11: (229, "LET: hedge: voiced from 'they'; e 229 (lead 229)"),
    12: (248, "GO: g closure 241-246, burst 247, o 248 (Editor 246)"),
    13: (317, "ONE: w 313-316, o 317 (nucleus 320); the word starts on the cut 312"),
    14: (341, "BY: b closure 337-339, burst 340, ai 341"),
    15: (355, "ONE: voiced from 'by'; w dip 352-354, o 355 (nucleus 356.5)"),
    21: (511, "AL-ways: a 511 (Editor 510); 2 f after the cut 509"),
    24: (563, "BILL: b closure 559-561, burst 562, i 563"),
    28: (662, "PICKED: p burst 659, aspiration 660-661, i 662"),
    32: (707, "FOUR: f 698-705, o 707 (Editor 706)"),
    33: (721, "a.m.: hedge: voiced flat from 'four' 716-733, no edge; 'ay' put at 721 (the Director's vowel), the loudest nucleus 'EM' 729.5"),
    40: (866, "BIRTH-day: 'every' to 859, b closure 860-864, burst 865, ir 866"),
    42: (937, "MOVE: hedge: voiced flat from 'every' 925-947; m to 936, oo 937 (onset of the loudest nucleus)"),
    44: (999, "HEART-break: h 995-998, ar 999 (nucleus 1000), t/b closure 1003-1004, 'break' 1005 (Editor 994 = the word start)"),
    47: (1129, "WIN-ter: hedge: voiced from 'one'; w 1125-1128, i 1129"),
    51: (1229, "JOB: j 1226-1228, o 1229 (Editor 1226)"),
    56: (1348, "LOST: hedge: voiced from 'he'; l 1346-1347, o 1348"),
    58: (1383, "a-PART-ment: a 1372, p 1373-1377, burst 1378, aspiration 1379-1382, ar 1383, t closure 1388-1390 (the Director's click 1388)"),
    65: (1528, "GROUP: g closure 1524-1527, r-u 1528"),
    67: (1595, "I'M: ai 1595 (3 f after the cut 1592)"),
    69: (1631, "o-KAY: o 1613-1621, k closure 1623-1625, burst 1626, ay 1631 (Editor 1613 = the first syllable)"),
    72: (1753, "READ: r 1752, ee 1753"),
    76: (1802, "NOTH-ing: n 1799-1801, o 1802 (Editor 1799 = the word start)"),
    80: (1902, "HEART: h 1896-1901, a 1902 (Editor 1901)"),
    83: (1972, "WROTE: r 1969-1971, o 1972"),
    88: (2063, "BRO: b closure 2060, burst 2061, r 2062, o 2063"),
    90: (2175, "NEV-er: n 2172-2174, e 2175 (Editor 2172)"),
    91: (2197, "CAME: k 2191-2195, a 2197"),
    94: (2319, "THE-o: th 2309-2318, ee 2319 (Editor 2318)"),
    96: (2369, "QUI-et: k burst 2367, w 2368, ai 2369"),
    102: (2493, "for-GOT: f 2478-2486, fer 2487-2491, g closure 2492, o 2493"),
    110: (2641, "NIGHT: hedge: voiced from 'same'; n to 2640, ai 2641 (Editor 2640)"),
    116: (2762, "KEY: k 2756-2761, ee 2762"),
    123: (2909, "THREE: th 2899-2908, ee 2909 (Editor 2909)"),
    130: (3061, "IN-ter-view: hedge: voiced from 'every'; i 3061"),
    133: (3132, "ONCE: w 3122-3131, o 3132"),
    138: (3223, "OWE: 'you' to 3218, glottal stop 3219-3222, o 3223 (Editor 3216 = the word start)"),
    148: (3411, "FEET: f 3402-3410, ee 3411"),
    150: (3459, "SUD-den-ly: s 3450-3457, u 3459"),
    154: (3536, "WOKE: w 3531-3535, o 3536 (Editor 3534; the cut 3531 is the word start)"),
    155: (3548, "UP: u 3548"),
    156: (3625, "BRO: b burst 3624, o 3625 (the cut 3623 is the word start)"),
    157: (3658, "PAR-ty: p closure to 3656, burst 3657, a 3658"),
    158: (3677, "SAT-ur-day: s 3671-3676, a 3677 (Editor 3676)"),
    161: (3805, "SMILED: s 3793-3802, m 3803-3804, ai 3805"),
    164: (3884, "THE-o: th 3877-3883, ee 3884 (Editor 3883)"),
    171: (4057, "FUN: f 4048-4056, u 4057 (Editor 4056)"),
    178: (4199, "REAL: r 4194-4198, ee 4199 (Editor 4197)"),
    182: (4303, "HOLD: hedge: voiced from 'only'; o 4303"),
    188: (4403, "SAFE: s 4392-4402, ei 4403 (Editor 4390 = the word start)"),
    193: (4509, "HOLDS: h 4499-4508, o 4509"),
    197: (4561, "FALL-ing: f 4550-4560, aw 4561 (Editor 4560)"),
    205: (4747, "ONE: voiced from 'need'; w dip 4745-4746, o 4747"),
    208: (4810, "LET: l 4808-4809, e 4810"),
    209: (4826, "GO: g closure 4817-4823, burst 4824, o 4826"),
    213: (4927, "ROPE: r 4925-4926, o 4927"),
    220: (5023, "COM-ments: k closure 5018-5019, burst 5020, aspiration 5021-5022, o 5023 (Editor 5022)"),
}
USED = set()
def S(i): return OV[i][0]
def s_(i): USED.add(i); return S(i)
def SV(i):
    """the vowel the landing must beat: the earlier of the hand reading and the Editor's"""
    s = s_(i); return min(s, ED[i]) if i in ED else s
def G(i):
    """gag landing: 1 f before the earlier vowel reading, and inside 0-3 f of both"""
    L = SV(i) - 1; hi_ = max(S(i), ED.get(i, S(i)))
    if L < hi_ - 3: L = hi_ - 3                    # the two readings 3 f apart ('job'): 3 f before the later, on the earlier
    if L > min(S(i), ED.get(i, S(i))): L = S(i) - 1   # more than 3 f apart: the hand reading wins (listed in the report)
    return L
B = G                      # other beats arrive on the same frame (lead: everything lands before the vowel)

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
for m in re.finditer(r"`([a-z0-9_:]+)`", open(os.path.join(ROOT, "artist_requests.md"), encoding="utf-8").read()):
    pass                   # artist_requests.md names the same ids as the shot list (checked); ids are taken from the shot list only
def st(i, who, what=""):
    for x in (i if isinstance(i, list) else [i]):
        STATES.setdefault((CUR["sid"], who, x), dict(shot=CUR["sid"], who=who, id=x, what=what, add=x not in DIRECTOR_IDS))
    return i

def A(f0, keys, blinks=(), mouth=None):
    a = dict(on=1, on_from=f0, keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=int(b), frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    return a
def K(f, ease=None, why=None, **ch):
    d = dict(f=int(f))
    for k, v in ch.items(): d[k.replace("__", ".")] = v
    if ease: d["ease"] = ease
    if why: d["why"] = why
    return d
def hold(f, a, **extra):
    d = dict(f=int(f), drawing=a, drawing_b=a, blend=0.0)
    d.update({k.replace("__", "."): v for k, v in extra.items()}); return d

CHANGES, BEATS, MOVES, EXEMPT = [], [], [], {}
def exempt(sid, actor, why): EXEMPT[(sid, actor)] = why
def calm(sid): return quiet_at(SHOT[sid]["f0"]) or sid in SOFT_SHOTS
def swap(sid, actor, L, a, b, over=0.0, sn=8, why="", kind="swap"):
    """hard latch: blend 0 on L-1 (drawing a), 1 + over ON L (drawing b on screen from L), back to 1 by L + sn (in_out). Never a partial blend."""
    if over: assert not quiet_at(L) and sid not in SOFT_SHOTS, f"overshoot in a calm shot {sid} {actor}"
    ks = [K(L - 1, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L, ease="step", why=why or None, blend=round(1.0 + over, 4))]
    if over: ks.append(K(L + sn, ease="in_out_cubic", blend=1.0))
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - 1, L=L, end=L + (sn if over else 0), over=over, kind=kind, why=why))
    return ks
def seq(sid, actor, frames, ids, why="", kind="swap", over_last=0.0, sn=6):
    """a run of latched drawings: ids[0] is on screen at the start; ids[k] from frames[k-1]"""
    ks = []
    for k, (f, b) in enumerate(zip(frames, ids[1:])):
        last = k == len(frames) - 1
        ks += swap(sid, actor, f, ids[k], b, over=over_last if last else 0.0, sn=sn, why=(why if k == 0 else None) or "", kind=kind if last else "stage")
    return ks
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move"):
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind, why=why))
    return [K(f0, **{ch: float(v0)}), K(f1, ease=ease, why=why or None, **{ch: float(v1)})]
def perframe(sid, actor, ch, f0, f1, fn, why="", kind="path", extra=None):
    """a channel keyed on every frame f0..f1: fn(t) with t = (f - f0) / (f1 - f0); extra(t) -> dict of more channels"""
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind, why=why)); n = max(1, f1 - f0); out = []
    for f in range(f0, f1 + 1):
        t = (f - f0) / n; d = {ch: round(fn(t), 5)}
        if extra: d.update({k: round(v, 5) for k, v in extra(t).items()})
        out.append(K(f, ease="linear", why=why if f == f0 else None, **{k.replace(".", "__"): v for k, v in d.items()}))
    return out
def windup(L, n=6, dy=4.0, why="wind-up"):
    """a small eased counter-move on dy before a big swap: 0 -> dy over n f (out_cubic), held to L-1, back to 0 on L (the swap)"""
    return [K(L - n - 1, dy=0.0), K(L - 1, ease="out_cubic", dy=dy, why=f"{why}: dy {dy:+} px over {n} f"), K(L, ease="step", dy=0.0)]
def beat(sid, word, L, actor, kind, what, rule, target=None, ch=None, v=None, gag=None, act=None):
    """rule: 'gag' / 'beat' (lands 0-3 f before the vowel), 'react' (2-4 f after its act), 'free' (a frame with no word: the Director's or the lead's)"""
    if word: USED.add(word)
    BEATS.append(dict(sid=sid, word=word, S=S(word) if word else None, ED=ED.get(word) if word else None, L=L, actor=actor, kind=kind, what=what,
                      rule=rule, target=target, ch=ch, v=v, gag=gag, act=act))

def loop(t, ch, f0, f1, amp, period, kind="sine", phase=0.0, why="", decay=0.0):
    d = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=int(f0), f1=int(f1), why=why)
    if phase: d["phase"] = phase
    if decay: d["decay"] = decay
    return d
def fit(f0, f1, period):
    """(period, phase) so a sine loop is on a zero wherever it starts or stops INSIDE the shot (crow / old_mountain lesson)"""
    s0, s1 = SHOT[CUR["sid"]]["f0"], SHOT[CUR["sid"]]["f1"]; n_ = f1 - f0
    if f0 > s0 and f1 < s1:
        k = max(1, int(round(n_ / (period / 2.0)))); return round(2.0 * n_ / k, 3), 0.0
    if f0 <= s0 and f1 < s1: return float(period), round(-2 * math.pi * n_ / period, 6)
    return float(period), 0.0
def zloop(t, ch, f0, f1, amp, period, **kw):
    if f1 - f0 < 8: return loop(t, ch, f0, f0, 0.0, period, why="(too short)")
    per, ph = fit(f0, f1, period); kw["phase"] = kw.get("phase", 0.0) + ph
    return loop(t, ch, f0, f1, amp, per, **kw)
def breath(aid, f0, f1, amp=2.5, period=135, phase=0.0):
    if f1 - f0 < 24: return loop("actor:" + aid, "dy", f0, f0, 0.0, period, why="(too short for a breath)")
    per, ph = fit(f0, f1, period)
    return loop("actor:" + aid, "dy", f0, f1, amp, per, phase=round(phase + ph, 6), why=f"breath (smooth px), period {per} f")
def bob(aid, f0, f1, amp, period, why, ch="dy"): return zloop("actor:" + aid, ch, f0, f1, amp, period, why=why)
def saw(t, ch, f0, f1, period, why=""): return loop(t, ch, f0, f1, 1.0, period, kind="saw", why=why)
def flap(f0, f1, shapes=("open", "mid"), every=6, rest="shut"):
    """a pantomime mouth (the character's own line, not the narrator): open / mid every `every` f, a 4 f 'shut' after every 4 shapes"""
    out, f, i = [], f0, 0
    while f < f1:
        m = "shut" if (i % 5 == 4) else shapes[i % 2]; out.append([f, m]); f += 4 if m == "shut" else every; i += 1
    out.append([f1, rest]); return out

STATIC = dict(kind="static")
def SLIDE(n=10, frm="left"): return {"kind": "slide", "frames": n, "overshoot": 0.0, "from": frm, "ease": "out_cubic"}
def ov(oid, f, typ, text="", kind=STATIC):
    n = kind.get("frames", 0); start = f if kind.get("kind") == "static" else f - n
    return {"id": oid, "type": typ, "text": text, "f_in": start, "in": kind}
def tag_in(sid, oid):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); L = o["at_frame"] + 10
    beat(sid, None, L, oid, "overlay", f"source tag '{o['text']}' slides in from the left edge (10 f, out_cubic) from the lead's frame {o['at_frame']}", "free")
    return ov(oid, L, "source_tag", o["text"], kind=SLIDE(10))
def tag_carry(sid, oid):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, SHOT[sid]["f0"], "source_tag", o["text"], kind=STATIC)

# ---------------------------------------------------------------- camera: drift >= 0.5 px a frame (mean displacement of a 55 x 97 grid)
GX, GY = np.meshgrid(np.linspace(0, 1080, 55), np.linspace(0, 1920, 97))
def mean_dist(cx, cy): return float(np.hypot(GX - cx, GY - cy).mean())
DRIFT_PX = 0.53
CAMS = {}
def cam(sid, direction=None, about=None, z_start=None, span=None, keys=None):
    """linear zoom drift: 'push' (z up from z_start or 1.0) or 'pull' (down to 1.0); rate so the mean picture point moves >= DRIFT_PX a frame.
    keys: explicit camera keys (special shots)."""
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]; n = f1 - 1 - f0
    if keys is not None:
        CAMS[sid] = dict(z0=keys[0].get("scale"), z1=keys[-1].get("scale"), about=[keys[0].get("cx"), keys[0].get("cy")], direction="special",
                         pct_per_s=None); return keys
    cx, cy = about or c.get("about", [540, 960])
    if direction is None: direction = "pull" if c.get("z1", 1.0) < c.get("z0", 1.0) else "push"
    r = DRIFT_PX / mean_dist(cx, cy)
    if span is None: span = max(r * n, abs(c.get("z1", 1.0) - c.get("z0", 1.0)))
    if direction == "push": z0 = 1.0 if z_start is None else z_start; z1 = z0 + span
    else: z0 = (1.0 + span) if z_start is None else z_start; z1 = z0 - span
    ks = [dict(f=f0, scale=round(z0, 6), cx=cx, cy=cy), dict(f=f1 - 1, ease="linear", scale=round(z1, 6), cx=cx, cy=cy)]
    CAMS[sid] = dict(z0=round(z0, 5), z1=round(z1, 5), about=[cx, cy], direction=direction, pct_per_s=round(abs(z1 - z0) / n * 60 * 100, 2))
    return ks
def outc(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ioc(t): t = max(0.0, min(1.0, t)); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

shots, notes, needs = {}, {}, {"A": [], "B": [], "C": []}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def need(sid, what): needs[SHOT[sid].get("batch", "A")].append(f"shot {sid}: {what}")
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    for o in kw.get("overlays", []): o.setdefault("f_out", kw["f1"])
    kw["quiet"] = quiet_at(s["f0"])
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]
R_ABOUT = [540, 960]      # R_CAM (1, 4, 24, 45, 52) opens on the identical framing 1.0 every visit (scale 1.0 = the lens, whatever the centre)
OV_G = 0.06               # gag overshoot (blend 1.06 on the landing frame), settles over 8 f
OV_S = 0.04               # small gag settle

# ====================================================================== HOOK 1-4 (A): G1
def s1():
    sid = "1"; f0, f1 = fr(sid); L = G(5)
    a, b = st("tug_heroic", "line", "the six + the willow figure leaning back on the rope, jaws set; `shaker.swing` -1..1 = GYM's shaker on its strap"), \
        st("tug_peak", "line", "the heave: the whole line further back, chins up (comic peak)")
    m0, m1 = st("hang_brace_34FR_low", "max", "chest-up lower left, hands on the rope, trusting grin"), st("hang_grin_34FR_low", "max", "ADD: the same, the grin wider, cheek marks lifted")
    line = [hold(f0, a)] + windup(L, 6, 4.0, "the line sinks forward before the heave") + swap(sid, "line", L, a, b, over=OV_G, sn=8, why="'ROPE': the heave")
    mx = [hold(f0, m0)] + swap(sid, "max", L + 3, m0, m1, over=0.0, why="Max's grin widens, 3 f after the heave", kind="react")
    beat(sid, 5, L, "line", "swap", "G1 set-up: the whole line heaves back on 'ROPE' (wind-up 6 f sinking 4 px, latch, blend 1.06 -> 1 over 8 f)", "gag", target=b, gag="G1")
    beat(sid, 5, L + 3, "max", "swap", "Max's grin widens (3 f after the heave)", "react", target=m1, act=L)
    shot(sid, camera=cam(sid, "push", about=R_ABOUT), actors={"max": A(f0, mx, blinks=[f0 + 34]), "line": A(f0, line),
         "theo": A(f0, [hold(f0, st("hidden_willow", "theo", "half behind the willow, branch over the face"))]), "rope": A(f0, [hold(f0, st("taut_f0", "rope", "taut, no tufts"))]),
         "duck": A(f0, [hold(f0, st("stand_ankle_down", "duck", "ankle-deep, head down; `dabble` -1..1 = a slow head dip"))])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("line", f0, L - 8, 2.0, 120), breath("line", L + 9, f1, 2.0, 120),
                loop("actor:line", "shaker.swing", f0, f1, 1.0, 44, why="GYM's shaker swings on its strap (about 10 deg)"),
                loop("actor:duck", "dabble", f0, f1, 1.0, 90, why="the duck's slow head dip"), saw("bg:water", "ripple", f0, f1, 80, "water ripples"),
                saw("bg:willow", "sway", f0, f1, 150, "willow leaves")])
    note(sid, L, "line + max", f"'ROPE' (S {S(5)}, Editor {ED[5]}): wind-up {L - 7}-{L - 1} (dy +4 px out_cubic), tug_peak latched on {L} (blend 1.06 -> 1 by {L + 8}); Max's grin {L + 3}. Hold {f1 - L - 8} f")
    need(sid, "line tug_heroic -> tug_peak (latched, blend >1 = settle), dy, shaker.swing; max hang_brace_34FR_low -> ADD hang_grin_34FR_low, dy, blink; duck dabble; theo, rope static; bg water ripple, willow sway")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = G(9); Lp = L + 14
    a, b = st("braced_on_bank", "feet", "the trainers braced on the muddy bank face; `mud.fall` 0-1 = the clump's drawn path (t^2), `mud.on` 0/1"), st("dangle", "feet", "skidded off, dangling; the clump has left the bank face")
    da, db = st("stand_ankle_profile", "duck", "ankle-deep in the reeds, profile"), st("look_up", "duck", "head turned up at the trainers (latched; pupils already up)")
    feet = [hold(f0, a, **{"mud.on": 0.0, "mud.fall": 0.0, "mud.plop": 0.0})] + swap(sid, "feet", L, a, b, over=OV_G, sn=8, why="'SLIPPED': the trainers skid off") + \
        [K(L - 1, **{"mud.on": 0.0}), K(L, ease="step", **{"mud.on": 1.0})] + \
        perframe(sid, "feet", "mud.fall", L, Lp, lambda t: t * t, why="the mud clump falls on its drawn path (gravity t^2), into the water beside the duck", kind="fall") + \
        [K(Lp - 1, **{"mud.plop": 0.0}), K(Lp, ease="step", **{"mud.plop": 1.0}), K(Lp + 12, ease="out_cubic", **{"mud.plop": 2.0})]
    duck = [hold(f0, da, pupil=0.0)] + chan(sid, "duck", "pupil", L - 1, L + 2, 0.0, 1.0, why="the duck's eye dots go up first (3 f)", kind="eyes") + \
        swap(sid, "duck", L + 3, da, db, over=OV_S, sn=6, why="the duck looks up at the skid (3 f after)", kind="react")
    exempt(sid, "feet", "the mud plop lands 23 f before the cut: it is the end of the fall started on 'slipped' (no new start)")
    beat(sid, 9, L, "feet", "swap", "G1: the trainers skid off the bank face on 'SLIPPED' (latch, 1.06 -> 1 over 8 f); the mud clump starts falling the same frame", "gag", target=b, gag="G1")
    beat(sid, 9, L + 3, "duck", "swap", "the duck looks up (3 f after the skid, small settle)", "react", target=db, act=L)
    shot(sid, camera=cam(sid, "push"), actors={"feet": A(f0, feet), "duck": A(f0, duck), "rope": A(f0, [hold(f0, st("shadow_only", "rope", "only the rope's shadow on the bank face"))])},
         loops=[breath("feet", f0, L - 1, 2.0, 120), bob("duck", f0, L - 2, 1.0, 90, "the duck's slow head dip", ch="dabble"), saw("bg:water", "ripple", f0, f1, 80, "water ripples"),
                saw("bg:reeds", "sway", f0, f1, 120, "reeds sway")])
    note(sid, L, "feet + mud + duck", f"'SLIPPED' (S {S(9)}): dangle latched on {L} (1.06 -> 1 by {L + 8}); `mud.on` 1 and `mud.fall` = t^2 {L}-{Lp} (place the clump on its drawn path from the bank face to the water); `mud.plop` 1 on {Lp} (the splash ring), 1 -> 2 out_cubic {Lp}-{Lp + 12} (ring spreads); duck pupils up {L - 1}-{L + 2}, look_up latched {L + 3}. No blink (startled)")
    need(sid, "feet braced_on_bank -> dangle (latched), reads mud.on, mud.fall (0-1 along the drawn path, t^2 already in the value), mud.plop (0 none, 1 splash, 2 ring gone); duck stand_ankle_profile -> look_up, reads pupil 0-1, dabble; rope shadow_only static")

def s3():
    sid = "3"; f0, f1 = fr(sid); L = G(12)
    a, b = st("tug_34FL_eye", "gym", "tugging, jaw set"), st("shake_shaker", "gym", "hands off the rope round the shaker at his ear, eyes shut, blissful; `shake` -1..1 = the shaker's shake")
    ra, rb = st("taut_f0", "rope", "taut, no tuft"), st("frays1", "rope", "the first fat tuft bursts where GYM's hands were")
    gym = [hold(f0, a)] + windup(L, 6, 3.0, "GYM squeezes in before he lets go") + swap(sid, "gym", L, a, b, over=OV_G, sn=8, why="'GO': GYM lets go for his shaker")
    rope = [hold(f0, ra, dx=0.0)] + swap(sid, "rope", L, ra, rb, why="the tuft appears in the same frame the hands leave", kind="tuft") + \
        chan(sid, "rope", "dx", L, L + 8, 0.0, 8.0, ease="out_cubic", why="the rope slides 8 px past SELFIE's hands", kind="slide")
    sf = [hold(f0, st("tug_back", "selfie", "tugging behind him; `pupil` 0-1 = a sideways glance"), pupil=0.0)] + chan(sid, "selfie", "pupil", L + 3, L + 9, 0.0, 1.0, why="SELFIE's sideways glance (eye dots, 3 f after)", kind="eyes")
    beat(sid, 12, L, "gym", "swap", "G1: GYM lets go on 'GO' (wind-up 6 f, latch, 1.06 -> 1 over 8 f) to shake his shaker", "gag", target=b, gag="G1")
    beat(sid, 12, L, "rope", "swap", "the first fray tuft bursts on the same frame (latched); the rope slides 8 px (out_cubic 8 f)", "gag", target=rb, gag="G1")
    shot(sid, camera=cam(sid, "pull"), actors={"gym": A(f0, gym), "selfie": A(f0, sf, blinks=[f0 + 14]), "rope": A(f0, rope)},
         loops=[breath("gym", f0, L - 8, 2.5, 120), zloop("actor:gym", "shake", L + 9, f1, 1.0, 10, why="the shaker shakes at his ear (5 f a stroke)"),
                breath("selfie", f0, f1, 2.5, 135), saw("bg:willow", "shade", f0, f1, 150, "the willow's moving shade")])
    note(sid, L, "gym + rope", f"'GO' (S {S(12)}, Editor {ED[12]}; the lead's 229 is 'let', 6 f after the cut): wind-up {L - 7}-{L - 1}, shake_shaker + frays1 latched on {L}; rope dx 0 -> 8 out_cubic {L}-{L + 8}; SELFIE glances {L + 3}-{L + 9}; GYM shakes (10 f loop) from {L + 9}; eyes shut: no blink")
    need(sid, "gym tug_34FL_eye -> shake_shaker (latched), dy, shake -1..1; rope taut_f0 -> frays1 (latched), dx px; selfie tug_back reads pupil 0-1, dy, blink; bg willow shade")

def s4():
    sid = "4"; f0, f1 = fr(sid)
    # the ripple of exits, front to back, each on its own frame across 'one by one' and the silence after it; the stop is one frame
    E = [("selfie", 328, None, "tug", "selfie_turn", "SELFIE turns away, phone up at arm's length, the other hand waving"),
         ("suit", G(14), 14, "tug", "call_walk", "SUIT one hand to the earbud, walking off"),
         ("boba", G(15), 15, "tug", "crouch_cup", "BOBA crouched to his cup on the grass"),
         ("gamer", 370, None, "tug", "console", "GAMER both hands on the console"),
         ("beats", 386, None, "tug", "dance", "BEATS headphones on, eyes shut, dancing")]
    LS = 402                  # the stop dead: one frame
    acts, beats_loops = {}, []
    frays = ["frays1", "frays2", "frays3", "frays4", "frays5", "frays6"]
    for k, (aid, L, w, a, b, what) in enumerate(E):
        st(a, aid, "holding the rope in the line"); st(b, aid, what)
        acts[aid] = A(f0, [hold(f0, a)] + swap(sid, aid, L, a, b, over=OV_G, sn=6, why=f"exit {k + 2} of 6: {aid} lets go (hand open, the excuse prop up)"))
        beat(sid, w, L, aid, "swap", f"G1 ripple: {aid.upper()} lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame", "gag" if w else "free", target=b, gag="G1")
    for x in frays: st(x, "rope", "fray tufts: " + x[-1] + (" (ADD: one more tuft)" if x in ("frays2", "frays4") else ""))
    rope = [hold(f0, "frays1", dx=0.0)] + seq(sid, "rope", [e[1] for e in E], frays, why="a fray tuft per exit, latched") + \
        perframe(sid, "rope", "dx", 387, LS, lambda t: 6.0 + 54.0 * t * t, why="the rope RUNS toward the far end after the last exit (accelerating)", kind="run")
    m0, m1 = st("hang_brace_34FR_low", "max", "as 1"), st("drop_oh", "max", "20 px lower on the rope, brows up, a small 'oh' (the stop)")
    mx = [hold(f0, m0, dy=0.0)] + perframe(sid, "max", "dy", 387, LS - 1, lambda t: 18.0 * t * t, why="Max slides down with the running rope (t^2)", kind="fall") + \
        swap(sid, "max", LS, m0, m1, over=0.0, why="the rope STOPS DEAD: one frame, no settle") + [K(LS, ease="step", dy=0.0)]
    exempt(sid, "rope", "the run and the stop are one beat with BEATS's exit (the stop 37 f before the cut)")
    exempt(sid, "max", "the drop is the end of the run")
    beat(sid, None, LS, "max", "swap", "G1: the rope STOPS DEAD in one frame (no overshoot, no settle: the joke is the snap); Max on drop_oh, 20 px lower, 'oh'", "free", target=m1, gag="G1")
    acts.update({"max": A(f0, mx), "rope": A(f0, rope),
                 "gym": A(f0, [hold(f0, st("shake_shaker_far", "gym", "off to the side shaking the shaker, eyes shut"))]),
                 "theo": A(f0, [hold(f0, st("hidden_willow", "theo", "behind the willow: the far end that holds"))]),
                 "duck": A(f0, [hold(f0, st("look_up", "duck", "looking up at Max (from 2)"))])})
    loops = [breath("max", f0, 386, 2.5, 130), breath("max", LS + 1, f1, 2.0, 120),
             loop("actor:gym", "shake", f0, f1, 1.0, 10, why="the shaker shakes"), zloop("actor:beats", "dy", 395, f1, 3.0, 24, why="BEATS dances: bob 3 px, 12 f a step"),
             zloop("actor:suit", "dy", 345, f1, 1.5, 30, why="SUIT's walking bob (on the spot, far)"), saw("bg:water", "ripple", f0, f1, 80, "water ripples"), saw("bg:willow", "sway", f0, f1, 150, "willow leaves")]
    shot(sid, camera=cam(sid, "push", about=R_ABOUT), actors=acts, loops=loops)
    note(sid, f0, "the five", "Exits front to back, each its own frame: SELFIE 328 (16 f after the cut; 'one' S 317 is 5 f after it), SUIT %d ('by' S %d), BOBA %d ('one' S %d), GAMER 370, BEATS 386 (the silence after 'one.'). Each a latch with blend 1.06 -> 1 over 6 f and a tuft on the rope the same frame (frays2..frays6)" % (E[1][1], S(14), E[2][1], S(15)))
    note(sid, 387, "rope + max", f"the rope runs: dx 6 -> 60 px (t^2) 387-{LS}, Max dy 0 -> 18 px (t^2) 387-{LS - 1}; on {LS} the STOP: rope dx frozen, Max drop_oh latched (blend 1, no settle). Hold {f1 - LS} f. No blink on drop_oh; breath resumes {LS + 1}")
    need(sid, "five exits tug -> selfie_turn / call_walk / crouch_cup / console / dance (latched); rope frays1..frays6 (ADD frays2, frays4) reads dx px (the run); max hang_brace_34FR_low -> drop_oh reads dy; gym shake; beats/suit dy bob; theo, duck static")

# ====================================================================== WHO MAX WAS 5-11 (B, C): G2, G3b
def s5():
    sid = "5"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"max": A(f0, [hold(f0, st("story_arms_wide_34FL", "max", "mid-story, arms wide; `rot_add` rocks 1 deg as he tells it"))], blinks=[f0 + 40], mouth=flap(f0 + 4, f1 - 2)),
         "six": A(f0, [hold(f0, st("booth_laugh", "six", "three each side, laughing"))])},
         loops=[zloop("actor:max", "rot_add", f0, f1, 1.0, 36, why="the story gesture: a 1 deg rock"), breath("max", f0, f1, 2.5, 130),
                loop("actor:six", "dy", f0, f1, 2.0, 16, why="the table's laugh bob, 8 f a bounce"), saw("bg:candle", "flicker", f0, f1, 24, "candle flicker")])
    note(sid, f0, "all", "G2 set-up, no beat. Max talks (pantomime flap every 6 f), rocks 1 deg (36 f), breath; the six laugh-bob 2 px (16 f); candle flicker; blink %d" % (f0 + 40))
    need(sid, "max story_arms_wide_34FL reads rot_add, dy, mouth (open/mid/shut), blink; six booth_laugh dy; bg candle flicker")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = G(24); Lh = 537
    sa, sb = st("booth_laugh_high", "six", "round the table, laughing, from high"), st("dodge_all", "six", "the six dodge drawings: shaker, food selfie, earbud stand, slurp, console under the table, headphones on")
    fa, fb = st("in_hand_top", "folder", "the bill folder in the waiter's hand at the top edge; `lower` 0-1 = hand + folder slide down; `drop` 0-1 = the last drop"), st("landed", "folder", "the folder flat on the table, the hand gone")
    fold = [hold(f0, fa, lower=0.0, drop=0.0)] + chan(sid, "folder", "lower", 525, Lh, 0.0, 1.0, ease="out_cubic", why="'always': the waiter's hand brings the folder down from the top edge (12 f)", kind="slide") + \
        perframe(sid, "folder", "drop", L - 5, L - 1, lambda t: t * t, why="the last drop onto the table (t^2, 4 f)", kind="fall") + swap(sid, "folder", L, fa, fb, why="'BILL': the folder lands", kind="contact")
    six = [hold(f0, sa)] + windup(L, 6, 4.0, "the six lean in") + swap(sid, "six", L, sa, sb, over=OV_G, sn=8, why="'BILL': all six snap to their excuse poses on the SAME frame")
    beat(sid, 24, L, "six", "swap", "G2: the folder lands and all six snap into their excuse poses on the SAME frame (wind-up 6 f, latch, 1.06 -> 1 over 8 f)", "gag", target=sb, gag="G2")
    beat(sid, 24, L, "folder", "swap", "the folder lands (contact, no bounce)", "gag", target=fb, gag="G2")
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, [hold(f0, st("card_up_beam_34F_high", "max", "beaming, card up (holds through the gag)"))], blinks=[f0 + 22, L + 34]),
         "six": A(f0, six), "folder": A(f0, fold)},
         loops=[breath("max", f0, f1, 2.5, 135), zloop("actor:six", "dy", f0, L - 16, 2.0, 16, why="laugh bob, stops on a zero 16 f before the bill"),
                saw("bg:candle", "flicker", f0, f1, 24, "candle flicker")])
    note(sid, 525, "folder", f"'always' (S {S(21)}, 2 f after the cut): `lower` 0 -> 1 out_cubic 525-{Lh} (the Director's frame), held; `drop` t^2 {L - 5}-{L - 1}; landed latched {L}")
    note(sid, L, "six", f"'BILL' (S {S(24)}): the laugh bob stops on a zero {L - 16}; wind-up {L - 7}-{L - 1} (dy +4); dodge_all latched on {L}, 1.06 -> 1 by {L + 8} (all six on ONE frame, lead); Max's beam holds; blinks Max {f0 + 22}, {L + 34}")
    need(sid, "six booth_laugh_high -> dodge_all (latched), dy; folder in_hand_top reads lower 0-1 (hand + folder slide down from the top edge) and drop 0-1 (t^2) -> landed; max card_up_beam_34F_high dy, blink; bg candle")

def s7():
    sid = "7"; f0, f1 = fr(sid); L = G(28); n = 12
    car = [hold(f0, st("arrive", "car", "the small car; `enter` 0-1 = off the right edge -> stopped at the curb (Max framed in the window)"), enter=0.0, dy=0.0)] + \
        chan(sid, "car", "enter", L - n, L, 0.0, 1.0, ease="out_cubic", why="'PICKED': the car glides in and stops", kind="slide") + \
        [K(L, dy=0.0), K(L + 3, ease="out_cubic", dy=3.0), K(L + 10, ease="in_out_cubic", dy=0.0, why="the suspension dips 3 px and settles")]
    beat(sid, 28, L, "car", "chan", "G3b set-up: the car glides in from the right and stops on 'PICKED' (out_cubic 12 f), a 3 px suspension dip", "gag", ch="enter", v=1.0, gag="G3b")
    shot(sid, camera=cam(sid, "push"), actors={"car": A(f0, car), "max": A(f0, [hold(f0, st("pyjamas_window_34FL", "max", "in cloud pyjamas in the driver's window, smiling; rides with the car's `enter` and `dy`"))], blinks=[L + 16])},
         loops=[breath("max", L + 10, f1, 2.0, 120), saw("bg:glow", "pulse", f0, f1, 60, "the club door's pink-purple glow pulse"), saw("bg:rain", "drip", f0, f1, 40, "wet curb shimmer")])
    note(sid, L - n, "car", f"'PICKED' (S {S(28)}): `enter` 0 -> 1 out_cubic {L - n}-{L}; dy 0 -> 3 -> 0 {L}-{L + 10} (position only); Max rides in the window, slow blink {L + 16}")
    need(sid, "car arrive reads enter 0-1 (x from off the right edge to the curb), dy; max pyjamas_window_34FL follows the car's enter/dy, dy breath, blink; bg glow pulse, rain")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = G(33); Lm = L + 4
    ba, bb = st("offscreen", "beats", "not in the frame"), st("flop_seat", "beats", "flopped into the passenger seat, eyes shut, headphones on, her ball hand already round the mug (contact made)")
    ma, mb = st("pyjamas_wheel_34FR", "max", "at the wheel in pyjamas, holding the mug out to the seat"), st("pyjamas_wheel_free", "max", "ADD: his hand back on the wheel, the mug now hers")
    bts = [hold(f0, ba)] + swap(sid, "beats", L, ba, bb, over=OV_S, sn=4, why="'a.m.': BEATS flops in, whole in one drawing")
    mx = [hold(f0, ma)] + swap(sid, "max", Lm, ma, mb, over=0.0, why="Max lets go of the mug (4 f after)", kind="react")
    beat(sid, 33, L, "beats", "swap", "G3b: BEATS flops into the passenger seat on 'a.m.' (latched entrance, 1.04 -> 1 over 4 f), already holding the mug", "gag", target=bb, gag="G3b")
    beat(sid, 33, Lm, "max", "swap", "Max lets go of the mug (4 f after)", "react", target=mb, act=L)
    shot(sid, camera=cam(sid, "pull"), actors={"beats": A(f0, bts), "max": A(f0, mx, blinks=[f0 + 14, Lm + 30]),
         "clock": A(f0, [hold(f0, st("4:00", "clock", "the dashboard clock reads 4:00 for the whole shot (the in-world time)"))])},
         loops=[breath("max", f0, f1, 2.5, 130), zloop("actor:beats", "dy", L + 5, f1, 2.5, 20, why="still dancing in her seat: head bob 2.5 px, 10 f a beat"),
                saw("bg:streetlight", "pass", f0, f1, 90, "street light sliding over the dashboard")])
    note(sid, L, "beats + max", f"'a.m.' (S {S(33)} hedge, Director 721): flop_seat latched {L} (1.04 -> 1 by {L + 4}); Max's hand back on the wheel {Lm}; BEATS bobs from {L + 5} (eyes shut: no blink); Max blinks {f0 + 14}, {Lm + 30}; the clock reads 4:00 throughout")
    need(sid, "beats offscreen -> flop_seat (latched entrance), dy; max pyjamas_wheel_34FR -> ADD pyjamas_wheel_free, dy, blink; clock 4:00 static (readable); bg streetlight")

def s9():
    sid = "9"; f0, f1 = fr(sid); L = B(40); n = 24
    ma, mb = st("offscreen_right", "max", "not in the frame"), st("cake_carry_34FL", "max", "ADD: carrying the lit cake, three-quarter front-left; `enter` 0-1 slides him in from the right edge (one drawing, a 2 px step bob)")
    mx = [hold(f0, ma, enter=0.0)] + swap(sid, "max", L - n, ma, mb, why="the cake drawing latches on off the right edge (enter 0 = outside the frame)", kind="entrance") + \
        chan(sid, "max", "enter", L - n, L, 0.0, 1.0, ease="out_cubic", why="'BIRTH-day': Max carries the cake in from the right", kind="slide")
    light = [dict(f=f0, candle=0.0), dict(f=L - 20, candle=0.0), dict(f=L, ease="in_out_cubic", candle=1.0, why="the candle glow rises on the faces")]
    MOVES.append(dict(sid=sid, actor="light", ch="candle", start=L - 20, L=L, kind="light", why="candle glow"))
    beat(sid, 40, L, "max", "chan", "Max arrives with the lit cake on 'BIRTH-day' (slide 24 f out_cubic, no overshoot); the candle glow arrives with him", "beat", ch="enter", v=1.0)
    shot(sid, camera=cam(sid, "push"), light=light, actors={"max": A(f0, mx, blinks=[L + 22]), "selfie": A(f0, [hold(f0, st("cheeks_gasp", "selfie", "cheek-hands gasp at the cake (no blink: the gasp)"))]),
         "theo": A(f0, [hold(f0, st("plates_back_small", "theo", "small at the back with the plates and the knife"))], blinks=[f0 + 30])},
         loops=[zloop("actor:max", "dy", L - n, L, 2.0, 12, why="carry step bob 2 px, ends on a zero as he stops"), breath("max", L, f1, 2.5, 130), breath("selfie", f0, f1, 2.5, 120),
                breath("theo", f0, f1, 2.0, 140), saw("bg:candles", "flicker", f0, f1, 20, "the candles flicker")])
    note(sid, L - n, "max", f"warm (Director: eased, no overshoot). cake_carry latched on {L - n} off the right edge; `enter` 0 -> 1 out_cubic {L - n}-{L} ('BIRTH-day' S {S(40)}); step bob to {L}; light `candle` 0 -> 1 {L - 20}-{L}; blinks Theo {f0 + 30}, Max {L + 22}")
    need(sid, "max offscreen_right -> ADD cake_carry_34FL reads enter 0-1 (x from off the right edge), dy, blink; selfie cheeks_gasp dy; theo plates_back_small dy, blink; st['light']['candle']; bg candles")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = B(42)
    ma, mb = st("sofa_strain_34F_low", "max", "under the heavy sofa end, straining"), st("heave_step", "max", "the sofa heaved up one step")
    ta, tb = st("sleeve_only", "theo", "the green sleeve and ball hand on the sofa's top end"), st("sleeve_regrip", "theo", "ADD: the hand shifted its grip")
    mx = [hold(f0, ma)] + swap(sid, "max", L, ma, mb, why="'MOVE': the heave (latched; warm: no overshoot)") + \
        [K(L, dy=-4.0), K(L + 6, ease="out_cubic", dy=0.0, why="the 4 px lift settles down in 6 f (position only)")]
    th = [hold(f0, ta)] + swap(sid, "theo", L + 3, ta, tb, why="the sleeve's hand re-grips, 3 f after", kind="react")
    beat(sid, 42, L, "max", "swap", "Max heaves the sofa up one step (latched, a 4 px lift settling in 6 f)", "beat", target=mb)
    beat(sid, 42, L + 3, "theo", "swap", "the green sleeve's hand shifts its grip (3 f after)", "react", target=tb, act=L)
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx, blinks=[f0 + 10]), "theo": A(f0, th), "boba": A(f0, [hold(f0, st("plant_carry_rear", "boba", "ahead, carrying one pot plant"))])},
         loops=[breath("max", f0, L - 2, 2.5, 120), breath("max", L + 7, f1, 2.5, 120), bob("boba", f0, f1, 2.0, 30, "BOBA's climb bob 2 px")])
    note(sid, L, "max + theo", f"'MOVE' (S {S(42)} hedge): heave_step latched {L}, dy -4 -> 0 out_cubic {L}-{L + 6}; Theo's sleeve re-grips {L + 3}; blink {f0 + 10} (before the heave: none on the strain face)")
    need(sid, "max sofa_strain_34F_low -> heave_step (latched), dy, blink; theo sleeve_only -> ADD sleeve_regrip; boba plant_carry_rear dy")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = 1004; n = 12
    th = [hold(f0, st("hand_edge_tissues", "theo", "the green sleeve's ball hand at the left edge on the tissue box; `push` 0-1 slides hand + box in along the floor"), push=0.0)] + \
        chan(sid, "theo", "push", L - n, L, 0.0, 1.0, ease="out_cubic", why="the hand slides the tissue box in, arriving on 'break'", kind="slide")
    exempt(sid, "theo", "the hand is in the opening picture; its push starts 10 f after the cut so it arrives on 'heart-BREAK' (HEART S 999 is 17 f after the cut)")
    beat(sid, None, L, "theo", "chan", "the green-sleeved hand slides the tissue box in from the left edge (12 f out_cubic) arriving on 'break' (1005)", "free", ch="push", v=1.0)
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th), "max": A(f0, [hold(f0, st("floor_spoon_34FR_high", "max", "on the floor offering a spoon"))], blinks=[f0 + 50]),
         "gamer": A(f0, [hold(f0, st("floor_cry", "gamer", "crying with the tub (eyes shut: no blink)"))])},
         loops=[breath("max", f0, f1, 2.5, 130), zloop("actor:gamer", "dy", f0, f1, 2.0, 30, why="a slow sob, 2 px, 15 f a sob"), saw("bg:fridge", "hum", f0, f1, 120, "the fridge light's faint flicker")])
    note(sid, L - n, "theo", f"warm: `push` 0 -> 1 out_cubic {L - n}-{L} (on 'break' 1005; 'HEART' S {S(44)} is too close to the cut); GAMER's sob 30 f; Max blink {f0 + 50}")
    need(sid, "theo hand_edge_tissues reads push 0-1 (hand + box slide along the floor from the left edge); max floor_spoon_34FR_high dy, blink; gamer floor_cry dy; bg fridge")

# ====================================================================== QUIET 12-21 (B)
def s12():
    sid = "12"; f0, f1 = fr(sid); L = B(47)
    light = [dict(f=f0, winter=0.0, snow=0.2), dict(f=L, winter=0.0, snow=0.2), dict(f=L + 20, ease="in_out_cubic", winter=1.0, why="late warm -> blue-grey (linear light, >= 45 %)"),
             dict(f=L + 40, ease="in_out_cubic", snow=1.0, why="the snow thickens")]
    MOVES.append(dict(sid=sid, actor="light", ch="winter", start=L, L=L + 20, kind="light", why=""))
    beat(sid, 47, L, "light", "lightstart", "the light starts to go from late warm to blue-grey (20 f) and the snow thickens (40 f)", "beat", ch="winter")
    shot(sid, camera=cam(sid, "push"), light=light, actors={"max": A(f0, [hold(f0, st("window_profile", "max", "profile at the window with a coffee"))], blinks=[f0 + 20])},
         loops=[breath("max", f0, f1, 2.5, 135), saw("bg:snow", "fall", f0, f1, 120, "snow falling")])
    note(sid, L, "light", f"QUIET. 'WIN-ter' (S {S(47)}): `winter` 0 -> 1 in_out {L}-{L + 20}, `snow` .2 -> 1 {L}-{L + 40}, held; blink {f0 + 20}")
    need(sid, "max window_profile dy, blink; st['light']['winter'] 0-1, ['snow'] 0-1; bg snow")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = B(51)
    da, dh, db = st("open", "door", "the glass door open behind him"), st("swing_half", "door", "ADD: the door half way round (latched stage)"), st("shut", "door", "shut")
    door = [hold(f0, da)] + seq(sid, "door", [L - 6, L], [da, dh, db], why="'JOB': the door swings shut in latched drawings")
    light = [dict(f=f0, lobby_off=0.0), dict(f=L, lobby_off=0.0), dict(f=L + 12, ease="in_out_cubic", lobby_off=1.0, why="the lobby's warm light goes out")]
    MOVES.append(dict(sid=sid, actor="light", ch="lobby_off", start=L, L=L + 12, kind="light", why=""))
    beat(sid, 51, L, "door", "swap", "the glass door swings shut (open -> swing_half 6 f before -> shut on the vowel, latched); the lobby light goes out (12 f)", "beat", target=db)
    shot(sid, camera=cam(sid, "pull"), light=light, actors={"door": A(f0, door), "max": A(f0, [hold(f0, st("box_walk_34FL_low", "max", "walking toward the lens with the box; `step` saw = 2 step drawings"))], blinks=[f0 + 18])},
         loops=[bob("max", f0, f1, 2.0, 30, "slow walk bob 2 px, 15 f a step"), saw("actor:max", "step", f0, f1, 30, "2 step drawings, 15 f each"), saw("bg:snow", "fall", f0, f1, 120, "snow")])
    note(sid, L, "door + light", f"QUIET. 'JOB' (S {S(51)}, Editor {ED[51]}): door swing_half {L - 6}, shut {L} (latched); `lobby_off` 0 -> 1 {L}-{L + 12}; blink {f0 + 18}")
    need(sid, "door open -> ADD swing_half -> shut (latched); max box_walk_34FL_low reads step (saw), dy, blink; st['light']['lobby_off']; bg snow")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = B(56); n = 12
    ma, mb = st("box_sit_photo_high", "max", "on a taped box holding the framed photo; `photo.lay` 0-1 = the forearm + photo layer turns down into the open box"), st("box_sit_photo_down", "max", "ADD: the photo lying face down in the box, his hands in his lap")
    mx = [hold(f0, ma, **{"photo.lay": 0.0})] + chan(sid, "max", "photo.lay", L - n, L, 0.0, 1.0, why="he lays the photo face down", kind="layer") + swap(sid, "max", L, ma, mb, why="the photo at rest face down (latched)")
    light = [dict(f=f0, night=0.0), dict(f=f0 + 15, night=0.0), dict(f=L, ease="in_out_cubic", night=1.0, why="the window patch reaches night blue as the photo goes down")]
    MOVES.append(dict(sid=sid, actor="light", ch="night", start=f0 + 15, L=L, kind="light", why=""))
    beat(sid, 56, L, "max", "swap", "he lays the photo face down into the box (forearm layer eased 12 f, at rest latched on the vowel); the light patch reaches night blue", "beat", target=mb)
    shot(sid, camera=cam(sid, "push"), light=light, actors={"max": A(f0, mx, blinks=[f0 + 20])}, loops=[breath("max", f0, f1, 2.5, 135)])
    note(sid, L - n, "max + light", f"QUIET. 'LOST' (S {S(56)} hedge): `photo.lay` 0 -> 1 in_out {L - n}-{L}, box_sit_photo_down latched {L}; `night` 0 -> 1 {f0 + 15}-{L} (linear light, >= 45 %); blink {f0 + 20}")
    need(sid, "max box_sit_photo_high reads photo.lay 0-1 (forearm + photo layer turned about the elbow) -> ADD box_sit_photo_down, dy, blink; st['light']['night']")

def s15():
    sid = "15"; f0, f1 = fr(sid); L = 1387
    door = [hold(f0, st("ajar", "door", "ajar behind him"))] + swap(sid, "door", L, "ajar", st("shut", "door", "clicked shut"), why="the door clicks shut on the t of 'a-par-Tment'")
    light = [dict(f=f0, hall_off=0.0), dict(f=L, hall_off=0.0), dict(f=L + 12, ease="in_out_cubic", hall_off=1.0, why="the warm hall light is gone")]
    MOVES.append(dict(sid=sid, actor="light", ch="hall_off", start=L, L=L + 12, kind="light", why=""))
    beat(sid, None, L, "door", "swap", "the door clicks shut (latched) on the t of a-PAR-tment (S 1383 is 12 f after the cut); the hall light goes (12 f)", "free", target="shut")
    USED.add(58)
    shot(sid, camera=cam(sid, "pull"), light=light, actors={"door": A(f0, door), "max": A(f0, [hold(f0, st("steps_duffel_34FL_low", "max", "on the steps with the duffel, hood up"))], blinks=[L + 20])},
         loops=[breath("max", f0, f1, 2.5, 130), saw("bg:breath_cloud", "puff", f0, f1, 70, "breath clouds"), saw("bg:snow", "fall", f0, f1, 120, "snow")])
    note(sid, L, "door + light", f"QUIET. Door shut latched {L} (the 't' after the stressed 'PAR' S {S(58)}; the Director's 1388); `hall_off` 0 -> 1 {L}-{L + 12}; blink {L + 20}")
    need(sid, "door ajar -> shut (latched); max steps_duffel_34FL_low dy, blink; st['light']['hall_off']; bg breath clouds, snow")

def s16():
    sid = "16"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"max": A(f0, [hold(f0, st("bench_phone_34FL_high", "max", "alone on the bench, the phone's glow on his face"))], blinks=[f0 + 30])},
         loops=[breath("max", f0, f1, 2.5, 135), saw("bg:snow", "fall", f0, f1, 120, "snow drift"), saw("bg:glow", "pulse", f0, f1, 90, "the phone glow breathes")])
    note(sid, f0, "max", f"QUIET. No beat: snow drift, breath, blink {f0 + 30}")
    need(sid, "max bench_phone_34FL_high dy, blink; bg snow, glow")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = B(65)
    mx = [hold(f0, st("ots_phone_rear_right", "max", "over the shoulder, the phone in his ball hand; `thumb.tap` 0-1 = the thumb layer dips to the screen"), **{"thumb.tap": 0.0})] + \
        chan(sid, "max", "thumb.tap", L - 5, L, 0.0, 1.0, why="'GROUP': one tap", kind="layer") + chan(sid, "max", "thumb.tap", L, L + 6, 1.0, 0.0, why="and up again", kind="layer")
    ph = [hold(f0, st("glow", "phone", "blank glow; `pulse` 0-1 = the glow pulse on the tap"), pulse=0.0)] + chan(sid, "phone", "pulse", L, L + 4, 0.0, 1.0, kind="glow") + chan(sid, "phone", "pulse", L + 4, L + 16, 1.0, 0.0, kind="glow")
    beat(sid, 65, L, "max", "chan", "his thumb taps the screen once (5 f down, 6 f up); the glow pulses (4 f up, 12 f down)", "beat", ch="thumb.tap", v=1.0)
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx), "phone": A(f0, ph)}, loops=[breath("max", f0, f1, 2.5, 135), saw("bg:snow", "fall", f0, f1, 120, "snow drift")])
    note(sid, L - 5, "max + phone", f"QUIET. 'GROUP' (S {S(65)}): `thumb.tap` 0 -> 1 {L - 5}-{L}, back {L}-{L + 6}; `pulse` up {L}-{L + 4}, down to {L + 16}. Rear view: no blink")
    need(sid, "max ots_phone_rear_right reads thumb.tap 0-1 (thumb layer), dy; phone glow reads pulse 0-1; bg snow")

def s18():
    sid = "18"; f0, f1 = fr(sid); L0 = 1608; L = L0 + 12
    bb = [hold(f0, st("hidden", "bubble", "not drawn"), rise=0.0)] + swap(sid, "bubble", L0, "hidden", st("shown", "bubble", "THE ONE plain bubble 'I'm not okay' (readable), tucked behind the phone at rise 0"), why="the bubble latches on behind the phone", kind="entrance") + \
        chan(sid, "bubble", "rise", L0, L, 0.0, 1.0, why="it eases up from behind the phone and rests (no pop, no bounce)", kind="slide")
    beat(sid, None, L, "bubble", "chan", "ONE plain bubble eases up from behind the phone and rests (12 f in_out, no pop, no bounce); then nothing new", "free", ch="rise", v=1.0)
    USED.add(67)
    n = f1 - 1 - f0
    keys = [dict(f=f0, scale=1.05, cx=540, cy=960, pan_y=40.0), dict(f=f1 - 1, ease="linear", scale=1.05, cx=540, cy=960, pan_y=-40.0)]
    shot(sid, camera=cam(sid, keys=keys), actors={"max": A(f0, [hold(f0, st("face_glow_34FL", "max", "face close, eyes down, lit from below by the phone"))], blinks=[1650]), "bubble": A(f0, bb)},
         loops=[breath("max", f0, f1, 2.0, 150)])
    note(sid, L0, "bubble", f"QUIET. 'I'm' (S {S(67)}) is 3 f after the cut: the bubble latches on behind the phone {L0} (15 f after the cut) and `rise` 0 -> 1 in_out {L0}-{L} (rests before o-KAY's 'kay' {S(69)}); one slow blink 1650 (the Director's); hold through the 1.1 s beat")
    note(sid, f0, "camera", f"NO zoom, NO push (lead): a constant 1.05 frame with a linear tilt `pan_y` +40 -> -40 px over the shot ({80 / n:.2f} px a frame, the drift rule); the 1.05 margin (48 px each side) covers it")
    need(sid, "max face_glow_34FL dy, blink; bubble hidden -> shown reads rise 0-1 (slides up from behind the phone); camera pan_y through scenelib.camera")

def s19():
    sid = "19"; f0, f1 = fr(sid); L = B(72)
    sa = st("desk_call_34FR", "suit", "at the desk on a call; `icon.rise` 0-1 = the small blank glance icon floats up from the watch; `pupil` 0-1 = eyes down to the watch")
    su = [hold(f0, sa, **{"icon.rise": 0.0, "icon.on": 0.0}, pupil=0.0), K(L - 11, **{"icon.on": 0.0}), K(L - 10, ease="step", **{"icon.on": 1.0})] + \
        chan(sid, "suit", "icon.rise", L - 10, L, 0.0, 1.0, why="the glance icon floats up from the watch (10 f)", kind="layer") + \
        chan(sid, "suit", "pupil", L + 1, L + 4, 0.0, 1.0, why="his eyes flick down to it", kind="eyes") + chan(sid, "suit", "pupil", L + 10, L + 14, 1.0, 0.0, why="and back to the call", kind="eyes")
    light = [dict(f=f0, watch=0.0), dict(f=L - 10, watch=0.0), dict(f=L - 6, ease="in_out_cubic", watch=1.0, why="the watch lights")]
    MOVES.append(dict(sid=sid, actor="light", ch="watch", start=L - 10, L=L - 6, kind="light", why=""))
    exempt(sid, "suit", "the eyes' return (4 f) completes the one glance and starts 17 f before the cut")
    beat(sid, 72, L, "suit", "chan", "the watch lights and the glance icon arrives on 'READ' (10 f in_out); his eyes flick down 2 f after and back 10 f later (pupil slides)", "beat", ch="icon.rise", v=1.0)
    shot(sid, camera=cam(sid, "push"), light=light, actors={"suit": A(f0, su, blinks=[f0 + 12], mouth=flap(f0 + 2, f1 - 2))},
         loops=[breath("suit", f0, f1, 2.5, 120), saw("bg:screen", "flicker", f0, f1, 50, "monitor glow")])
    note(sid, L - 10, "suit", f"QUIET. 'READ' (S {S(72)}): watch light {L - 10}-{L - 6}; `icon.on` 1 and `icon.rise` 0 -> 1 in_out {L - 10}-{L}; pupil down {L + 1}-{L + 4}, back {L + 10}-{L + 14}; he talks on the call throughout (flap 6 f); blink {f0 + 12}")
    need(sid, "suit desk_call_34FR reads icon.on, icon.rise 0-1, pupil 0-1, mouth, dy, blink; st['light']['watch']; bg screen")

def s20():
    sid = "20"; f0, f1 = fr(sid); L = B(76)
    ga = st("floor_console_34FL_high", "gamer", "cross-legged with the console; `pupil` 0-1 = eyes to the phone")
    gm = [hold(f0, ga, pupil=0.0)] + chan(sid, "gamer", "pupil", L - 3, L - 1, 0.0, 1.0, why="she glances at the phone (eye dots 3 f before the swap)", kind="eyes") + \
        chan(sid, "gamer", "pupil", L + 6, L + 10, 1.0, 0.0, why="and back to the console", kind="eyes")
    ph = [hold(f0, st("glow_floor", "phone", "lit on the floor beside her"))] + swap(sid, "phone", L, "glow_floor", st("face_down", "phone", "turned face down under her ball hand (the hand drawn with the phone)"), why="'NOTH-ing': face down")
    beat(sid, 76, L, "phone", "swap", "she turns the phone face down with one ball hand (latched); eyes to the phone 3 f before, back to the console after", "beat", target="face_down")
    shot(sid, camera=cam(sid, "pull"), actors={"gamer": A(f0, gm, blinks=[L + 28]), "phone": A(f0, ph)},
         loops=[breath("gamer", f0, f1, 2.5, 130), saw("bg:tv", "flicker", f0, f1, 40, "the screen's violet flicker")])
    note(sid, L, "phone + gamer", f"QUIET. 'NOTH-ing' (S {S(76)}, Editor {ED[76]}): pupil {L - 4}-{L - 1}, face_down latched {L}, pupil back {L + 6}-{L + 10}; blink {L + 28}")
    need(sid, "gamer floor_console_34FL_high reads pupil 0-1, dy, blink; phone glow_floor -> face_down (latched); bg tv")

def s21():
    sid = "21"; f0, f1 = fr(sid); L = B(80); Lt = L + 11
    sa, sb = st("mirror_pose_rear", "selfie", "over the shoulder at the mirror, eyes on the phone"), st("mirror_turn_back", "selfie", "ADD: her head turned back to her reflection (latched head drawing)")
    sf = [hold(f0, sa)] + swap(sid, "selfie", Lt, sa, sb, why="she turns back to the mirror", kind="react")
    ph = [hold(f0, st("in_hand", "phone", "in her hand; `tap` 0-1 thumb dip; `heart.rise` 0-1 the small heart icon floats up; `heart.alpha` its fade"), tap=0.0, **{"heart.rise": 0.0, "heart.alpha": 0.0})] + \
        chan(sid, "phone", "tap", L - 10, L - 6, 0.0, 1.0, kind="layer") + chan(sid, "phone", "tap", L - 6, L - 2, 1.0, 0.0, kind="layer") + \
        [K(L - 11, **{"heart.alpha": 0.0}), K(L - 10, ease="step", **{"heart.alpha": 1.0})] + \
        chan(sid, "phone", "heart.rise", L - 10, L, 0.0, 1.0, why="the heart floats up (10 f)", kind="layer") + chan(sid, "phone", "heart.alpha", L + 14, L + 26, 1.0, 0.0, ease="in_cubic", why="and fades (12 f)", kind="layer")
    beat(sid, 80, L, "phone", "chan", "one tap; the small heart floats up and arrives on 'HEART' (10 f in_out), fades 12 f later", "beat", ch="heart.rise", v=1.0)
    beat(sid, 80, Lt, "selfie", "swap", "she turns back to her reflection (latched head drawing, 11 f after)", "free", target=sb)
    shot(sid, camera=cam(sid, "push"), actors={"selfie": A(f0, sf, blinks=[f0 + 14]), "phone": A(f0, ph)}, loops=[breath("selfie", f0, f1, 2.5, 120), saw("bg:ringlight", "shimmer", f0, f1, 60, "ring light shimmer")])
    note(sid, L - 10, "phone + selfie", f"QUIET. 'HEART' (S {S(80)}, Editor {ED[80]}): tap {L - 10}-{L - 2}; heart on {L - 10}, rise 0 -> 1 {L - 10}-{L}, fade {L + 14}-{L + 26}; mirror_turn_back latched {Lt}; blink {f0 + 14}")
    need(sid, "selfie mirror_pose_rear -> ADD mirror_turn_back (latched), dy, blink; phone in_hand reads tap 0-1, heart.rise 0-1, heart.alpha; bg ring light")

# ====================================================================== G4 22-24
def s22():
    sid = "22"; f0, f1 = fr(sid); L = G(83)
    # curl loop peaks (dy -) on the jab: sine with the peak on L
    per = 36.0; ph = math.pi / 2 - 2 * math.pi * (L - f0) / per
    gy = [hold(f0, st("curl_phone_34FR_low", "gym", "mid-curl, eyes on his own arm; `curl` -1..1 = the curling arm layer about the elbow; `jab` 0-1 = the phone thumb layer"), jab=0.0)] + \
        chan(sid, "gym", "jab", L - 3, L, 0.0, 1.0, ease="out_cubic", why="'WROTE': one jab without a look", kind="layer") + chan(sid, "gym", "jab", L, L + 6, 1.0, 0.0, kind="layer")
    beat(sid, 83, L, "gym", "chan", "G4 set-up: the curl reaches its top and the phone thumb jabs once without a look (3 f out_cubic)", "gag", ch="jab", v=1.0, gag="G4")
    shot(sid, camera=cam(sid, "pull"), actors={"gym": A(f0, gy, blinks=[f0 + 42])},
         loops=[loop("actor:gym", "curl", f0, f1, 1.0, per, phase=round(ph, 6), why="the curl: one rep each 36 f (the arm layer about the elbow), the top on the jab"), breath("gym", f0, f1, 2.5, 120)])
    note(sid, L, "gym", f"'WROTE' (S {S(83)}): `curl` sine 36 f peaking on {L}; `jab` 0 -> 1 out_cubic {L - 3}-{L}, back {L}-{L + 6}; blink {f0 + 42}")
    need(sid, "gym curl_phone_34FR_low reads curl -1..1 (arm layer), jab 0-1 (thumb layer), dy, blink")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = G(88); Lp = 2108
    acts, loops = {}, []
    for aid, a, what in (("gym", "panel_curl", "top panel: curling at the gym, phone low"), ("beats", "panel_dance", "middle panel: dancing, phone low"), ("boba", "panel_cafe", "bottom panel: straw in mouth at the café, phone low")):
        st(a, aid, what); st("jab", aid, "THE ONE jab drawing (mirrored the same in all three panels); `bubble.rise` 0-1 = its blank bubble rises"); st("pocket", aid, "ADD: phone pocketed, eyes on their own thing (the same drawing x3)")
        ks = [hold(f0, a, **{"bubble.rise": 0.0, "bubble.on": 0.0})] + windup(L, 6, 3.0, "the thumbs lift") + swap(sid, aid, L, a, "jab", over=OV_G, sn=8, why="'BRO': all three jab send on the SAME frame") + \
            [K(L - 1, **{"bubble.on": 0.0}), K(L, ease="step", **{"bubble.on": 1.0})] + chan(sid, aid, "bubble.rise", L, L + 8, 0.0, 1.0, ease="out_cubic", why="three identical blank bubbles rise (8 f)", kind="layer") + \
            swap(sid, aid, Lp, "jab", "pocket", why="all three pocket the phones together, no glance")
        acts[aid] = A(f0, ks)
        loops += [zloop("actor:" + aid, "loop", f0, L - 12, 1.0, 24, why="each panel's own loop (curl / dance / sip), identical phase in all three, stops on a zero 12 f before the jab"),
                  zloop("actor:" + aid, "loop", Lp + 6, f1, 1.0, 24, why="the loops again after the pocket"),
                  bob(aid, L + 9, Lp - 2, 1.5, 70, "the held jab sinks 1.5 px and comes back while the bubble waits (one slow dip, on zeros)")]
        beat(sid, 88, L, aid, "swap", f"G4: {aid.upper()} jabs send on 'BRO' (the same frame in all three panels; wind-up 6 f, latch, 1.06 -> 1 over 8 f)", "gag", target="jab", gag="G4")
        beat(sid, None, Lp, aid, "swap", f"{aid.upper()} pockets the phone (synced, 46 f after the jab)", "free", target="pocket")
    shot(sid, camera=cam(sid, "push", about=[540, 960]), actors=acts, loops=loops)
    note(sid, L, "all three", f"'BRO' (S {S(88)}): loops stop on a zero {L - 12}; wind-up {L - 7}-{L - 1} (dy +3); jab latched on {L} in ALL THREE panels (1.06 -> 1 by {L + 8}); `bubble.on` 1 and `bubble.rise` 0 -> 1 out_cubic {L}-{L + 8}; pocket latched {Lp} (46 f later: one accent a second; the Director's +8 f would be a second accent 16 f after the first); loops again from {Lp + 6}. No blinks (eyes on their own things)")
    need(sid, "gym/beats/boba panel_* -> jab -> ADD pocket (latched, same frames), read loop -1..1 (the panel's curl/dance/sip layer), bubble.on, bubble.rise 0-1, dy; the split's gutters fixed (the camera drift applies inside each panel)")

def s24():
    sid = "24"; f0, f1 = fr(sid); L = G(90); Ld = G(91)
    stages = [L - 12, L - 6, L]
    rope = [hold(f0, st("frays6", "rope", "six tufts"))] + seq(sid, "rope", stages, ["frays6", st("cobweb1", "rope", "ADD: the first threads between two tufts"), st("cobweb2", "rope", "ADD: webs on four tufts"),
                                                                                      st("cobwebs", "rope", "cobwebs between all the tufts, a spider settled on GYM's tuft")], why="cobwebs spin in 3 latched stages")
    da, db = st("offscreen_reeds", "ducklings", "hidden in the reeds"), st("look_up", "ducklings", "three ducklings paddled in behind the duck, all looking up at Max")
    dk = [hold(f0, da)] + swap(sid, "ducklings", Ld, da, db, over=OV_S, sn=6, why="'CAME': the ducklings are there (latched entrance)")
    light = [dict(f=f0, lapse=0.0, snow=0.0), dict(f=L - 18, lapse=0.0, snow=0.0), dict(f=L + 12, ease="in_out_cubic", lapse=1.0, why="the time-lapse light swings once (day - dusk - day phase 0-1)"),
             dict(f=L + 30, ease="in_out_cubic", snow=0.4, why="snow begins")]
    MOVES.append(dict(sid=sid, actor="light", ch="lapse", start=L - 18, L=L + 12, kind="light", why=""))
    beat(sid, 90, L, "rope", "swap", "G4 payoff: the cobwebs complete on 'NEV-er' (stages latched 12 f and 6 f before); the light swings once (30 f); snow begins", "gag", target="cobwebs", gag="G4")
    beat(sid, 91, Ld, "ducklings", "swap", "three ducklings paddle in (latched entrance, 1.04 -> 1 over 6 f) and look up at Max on 'CAME'", "gag", target=db, gag="G4")
    shot(sid, camera=cam(sid, "push", about=R_ABOUT), light=light, actors={"rope": A(f0, rope), "ducklings": A(f0, dk),
         "max": A(f0, [hold(f0, st("hang_calm_34FR_low", "max", "hanging calm, face up"))], blinks=[f0 + 22, Ld + 40]),
         "theo": A(f0, [hold(f0, st("hidden_willow", "theo", "behind the willow"))]), "duck": A(f0, [hold(f0, st("look_up", "duck", "looking up"))])},
         loops=[breath("max", f0, f1, 2.5, 140), zloop("actor:ducklings", "dy", Ld + 7, f1, 1.0, 40, why="paddling bob"), saw("bg:water", "ripple", f0, f1, 80, "ripples"), saw("bg:snowfall", "fall", L, f1, 120, "snow")])
    note(sid, L - 12, "rope + light", f"'Soon' is the cut (2133). 'NEV-er' (S {S(90)}, Editor {ED[90]}): cobweb1 {L - 12}, cobweb2 {L - 6}, cobwebs {L} (latched); `lapse` 0 -> 1 in_out {L - 18}-{L + 12}; `snow` 0 -> .4 to {L + 30}")
    note(sid, Ld, "ducklings", f"'CAME' (S {S(91)}): look_up latched {Ld} (1.04 -> 1 by {Ld + 6}); paddle bob from {Ld + 7}; Max blinks {f0 + 22}, {Ld + 40}")
    need(sid, "rope frays6 -> ADD cobweb1 -> ADD cobweb2 -> cobwebs (latched); ducklings offscreen_reeds -> look_up, dy; max hang_calm_34FR_low dy, blink; st['light']['lapse'] 0-1 (one day-dusk-day swing, linear light), ['snow']; theo, duck static")

# ====================================================================== QUIET 25-34
def s25():
    sid = "25"; f0, f1 = fr(sid); L = B(94); Lq = B(96)
    br = [hold(f0, st("over_face", "branch", "the willow branch across his face"))] + seq(sid, "branch", [L - 8, L - 4, L], ["over_face", st("swing1", "branch", "ADD: lifting"), st("swing2", "branch", "ADD: half aside"), st("aside", "branch", "swung aside")],
                                                                                         why="'THE-o': the branch swings aside in latched drawings")
    ta, tb = st("brace_rope_34FL_low", "theo", "braced, the rope over his shoulder, snow on the beanie"), st("brace_face_light", "theo", "ADD: the face turned a little into the light (latched)")
    th = [hold(f0, ta, dy=0.0)] + chan(sid, "theo", "dy", Lq - 12, Lq, 0.0, -3.0, why="his head lifts 3 px into the light (eased)", kind="lift") + swap(sid, "theo", Lq, ta, tb, why="'QUI-et': the face into the light")
    light = [dict(f=f0, face_gold=0.0), dict(f=L, face_gold=0.0), dict(f=L + 14, ease="in_out_cubic", face_gold=1.0, why="the gold light finds his face")]
    MOVES.append(dict(sid=sid, actor="light", ch="face_gold", start=L, L=L + 14, kind="light", why=""))
    beat(sid, 94, L, "branch", "swap", "the willow branch swings aside (3 latched drawings, 4 f apart) and the gold light finds his face (14 f)", "beat", target="aside")
    beat(sid, 96, Lq, "theo", "swap", "he turns his face a little into the light (a 3 px eased lift 12 f, then the latched drawing; no overshoot)", "beat", target=tb)
    shot(sid, camera=cam(sid, "push"), light=light, actors={"branch": A(f0, br), "theo": A(f0, th, blinks=[Lq + 30]), "rope": A(f0, [hold(f0, st("frays6", "rope", "six tufts, cobwebs, snow"))])},
         loops=[breath("theo", f0, Lq - 14, 2.5, 135), breath("theo", Lq + 1, f1, 2.5, 135), saw("bg:snowfall", "fall", f0, f1, 120, "snow"), saw("bg:willow", "sway", f0, f1, 150, "willow")])
    note(sid, L - 8, "branch + light", f"QUIET. 'THE-o' (S {S(94)}, Editor {ED[94]}): swing1 {L - 8}, swing2 {L - 4}, aside {L} (latched); `face_gold` 0 -> 1 {L}-{L + 14}")
    note(sid, Lq - 12, "theo", f"'QUI-et' (S {S(96)}): dy 0 -> -3 in_out {Lq - 12}-{Lq}, brace_face_light latched {Lq}; blink {Lq + 30}")
    need(sid, "branch over_face -> ADD swing1 -> ADD swing2 -> aside (latched); theo brace_rope_34FL_low -> ADD brace_face_light, dy, blink; rope frays6 (cobwebs, snow per state); st['light']['face_gold']")

def s26():
    sid = "26"; f0, f1 = fr(sid); L = B(102)
    ta, tb = st("ots_rear_left_high", "theo", "over his shoulder (cheek, ear, beanie), hands on the rope"), st("ots_regrip", "theo", "ADD: his hands reset their grip, steady")
    th = [hold(f0, ta)] + swap(sid, "theo", L, ta, tb, why="'for-GOT': one grip reset")
    rope = [hold(f0, st("frays6", "rope", "six tufts with cobwebs; `snow.slide` 0-1 = the snow near his hands slides off"), **{"snow.slide": 0.0})] + chan(sid, "rope", "snow.slide", L, L + 16, 0.0, 1.0, ease="in_cubic", why="snow slides off the rope near his hands", kind="fall")
    beat(sid, 102, L, "theo", "swap", "he resets his grip once (latched hand drawing); the snow slides off the rope (in_cubic 16 f)", "beat", target=tb)
    shot(sid, camera=cam(sid, "pull"), actors={"theo": A(f0, th), "rope": A(f0, rope), "max": A(f0, [hold(f0, st("far_head_hands", "max", "small at the far edge, head and hands"))])},
         loops=[breath("theo", f0, f1, 2.5, 135), breath("max", f0, f1, 2.0, 140, phase=math.pi), saw("bg:snowfall", "fall", f0, f1, 120, "snow")])
    note(sid, L, "theo + rope", f"QUIET. 'for-GOT' (S {S(102)}): ots_regrip latched {L}; `snow.slide` 0 -> 1 in_cubic {L}-{L + 16}. Rear view: no blink")
    need(sid, "theo ots_rear_left_high -> ADD ots_regrip, dy; rope frays6 reads snow.slide 0-1; max far_head_hands dy")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = B(110)
    th = [hold(f0, st("offscreen", "theo", "not there"))] + swap(sid, "theo", L, "offscreen", st("arrive_bags", "theo", "there at the right edge in the snow with two grocery bags (whole, one drawing)"), why="'NIGHT': Theo is there", kind="entrance")
    ma, mb = st("bench_alone_34FR", "max", "alone on the bench"), st("look_up", "max", "his head lifted toward Theo")
    mx = [hold(f0, ma)] + swap(sid, "max", L + 3, ma, mb, why="Max's head lifts (3 f after)", kind="react")
    beat(sid, 110, L, "theo", "swap", "THEO is there at the right edge (latched entrance, whole, no slide)", "beat", target="arrive_bags")
    beat(sid, 110, L + 3, "max", "swap", "Max's head lifts toward him (latched, 3 f after)", "react", target=mb, act=L)
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th, blinks=[L + 8]), "max": A(f0, mx, blinks=[f0 + 20])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("theo", L + 1, f1, 2.5, 135), saw("bg:snowfall", "fall", f0, f1, 120, "snow drift")])
    note(sid, L, "theo + max", f"QUIET. 'NIGHT' (S {S(110)} hedge, Editor {ED[110]}): arrive_bags latched {L}; Max look_up {L + 3}; blinks Max {f0 + 20}, Theo {L + 8}")
    need(sid, "theo offscreen -> arrive_bags (latched entrance), dy, blink; max bench_alone_34FR -> look_up, dy, blink; bg snow")

def s28():
    sid = "28"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), actors={"theo": A(f0, [hold(f0, st("sit_bags_34FL_low", "theo", "sitting down beside Max, setting the bags down"))], blinks=[f0 + 36]),
         "max": A(f0, [hold(f0, st("sit_look_34FR", "max", "looking at him"))], blinks=[f0 + 18])},
         loops=[breath("theo", f0, f1, 2.5, 135), breath("max", f0, f1, 2.5, 120, phase=math.pi), saw("bg:snowfall", "fall", f0, f1, 120, "snow")])
    note(sid, f0, "both", f"QUIET. No beat (the sit is the cut). Breath; blinks Max {f0 + 18}, Theo {f0 + 36}")
    need(sid, "theo sit_bags_34FL_low, max sit_look_34FR: dy, blink; bg snow")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = B(116); n = 12
    th = [hold(f0, st("hand_key", "theo", "his ball hand holding the key on its loop; `hand.reach` 0-1 slides the hand layer to Max's palm and back"), **{"hand.reach": 0.0})] + \
        chan(sid, "theo", "hand.reach", L - n, L, 0.0, 1.0, why="the hand sets the key into Max's palm", kind="layer") + chan(sid, "theo", "hand.reach", L + 12, L + 24, 1.0, 0.0, why="and withdraws, empty", kind="layer")
    ka, kb = st("loop", "key", "the spare key on its tan-and-green rope-cord loop, carried by Theo's hand layer"), st("in_palm", "key", "ADD: the key lying in Max's palm")
    key = [hold(f0, ka)] + swap(sid, "key", L, ka, kb, why="the key is in Max's palm (contact)", kind="contact")
    ma, mb = st("look_down_key_34F", "max", "looking down at his open hand"), st("hand_closed", "max", "ADD: his ball hand closed round the key")
    mx = [hold(f0, ma)] + swap(sid, "max", L + 4, ma, mb, why="his hand closes round it (4 f after)", kind="react")
    beat(sid, 116, L, "theo", "chan", "Theo's hand sets the key into Max's palm (12 f in_out) and withdraws 12 f later", "beat", ch="hand.reach", v=1.0)
    beat(sid, 116, L + 4, "max", "swap", "Max's hand closes round the key (latched, 4 f after)", "react", target=mb, act=L)
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th), "key": A(f0, key), "max": A(f0, mx, blinks=[f0 + 10])}, loops=[breath("max", f0, f1, 2.5, 130)])
    note(sid, L - n, "theo + key + max", f"QUIET. 'KEY' (S {S(116)}): `hand.reach` 0 -> 1 {L - n}-{L}, key in_palm latched {L}, Max hand_closed {L + 4}, the hand withdraws {L + 12}-{L + 24}; blink {f0 + 10}")
    need(sid, "theo hand_key reads hand.reach 0-1 (the hand + key layer slides to the palm); key loop -> ADD in_palm (latched); max look_down_key_34F -> ADD hand_closed, dy, blink")

def s30():
    sid = "30"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"max": A(f0, [hold(f0, st("asleep_couch_side", "max", "asleep on his side under the blanket (eyes shut: no blink)"))]),
         "theo": A(f0, [hold(f0, st("lamp_stand_34FL", "theo", "behind, at the lamp"))], blinks=[f0 + 24])},
         loops=[breath("max", f0, f1, 3.0, 150), breath("theo", f0, f1, 2.0, 135, phase=math.pi), saw("bg:lamp", "glow", f0, f1, 120, "the lamp's warm glow breathes")])
    note(sid, f0, "both", f"QUIET. No beat: Max's slow sleep breath 3 px / 150 f; Theo still with breath and one blink {f0 + 24}")
    need(sid, "max asleep_couch_side dy; theo lamp_stand_34FL dy, blink; bg lamp glow")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(123); fl = [L, L + 6, L + 12]
    cal = [hold(f0, "page1")] + seq(sid, "calendar", fl, ["page1", st("flip1", "calendar", "ADD: one month on"), st("flip2", "calendar", "ADD: two months on"), st("flip3", "calendar", "three months on")], why="'THREE': three latched flips 6 f apart")
    st("page1", "calendar", "the wall calendar, first page")
    stk = [hold(f0, st("short", "stack", "a short pile of job printouts"))] + seq(sid, "stack", fl, ["short", st("step1", "stack", "ADD: taller"), st("step2", "stack", "ADD: taller still"), st("tall", "stack", "tall pile")], why="the stack grows with the flips")
    light = [dict(f=f0, cycle=0.0), dict(f=L - 6, cycle=0.0), dict(f=L + 18, ease="linear", cycle=3.0, why="three day-night cycles in the window, 8 f each (artist: brightness by the fraction; >= 45 % at night)")]
    MOVES.append(dict(sid=sid, actor="light", ch="cycle", start=L - 6, L=L + 18, kind="light", why=""))
    beat(sid, 123, L, "calendar", "swap", "the first of three calendar flips lands on 'THREE' (latched, 6 f apart), the stack grows in step, the window goes day-night three times", "beat", target="flip1")
    shot(sid, camera=cam(sid, "pull"), light=light, actors={"calendar": A(f0, cal), "stack": A(f0, stk),
         "max": A(f0, [hold(f0, st("table_write_34F_high", "max", "writing at the coffee table; `write` -1..1 = the pen hand layer"))], blinks=[L + 34])},
         loops=[loop("actor:max", "write", f0, f1, 1.0, 18, why="writing: the pen hand layer wiggles (9 f a stroke)"), breath("max", f0, f1, 2.5, 130)])
    note(sid, L, "calendar + stack + light", f"QUIET. 'THREE' (S {S(123)}, Editor {ED[123]}): flips latched {fl[0]}, {fl[1]}, {fl[2]} (calendar flip1/flip2/flip3, stack step1/step2/tall); `cycle` 0 -> 3 linear {L - 6}-{L + 18}; writing loop; blink {L + 34}")
    need(sid, "calendar page1 -> ADD flip1 -> ADD flip2 -> flip3; stack short -> ADD step1 -> ADD step2 -> tall (latched); max table_write_34F_high reads write -1..1, dy, blink; st['light']['cycle'] 0-3 (day-night by the fraction, the plant grows by floor)")

def s32():
    sid = "32"; f0, f1 = fr(sid); L = B(130); n = 10
    mx = [hold(f0, st("passenger_tie_34FL", "max", "in the passenger seat in a borrowed tie; `tie.fix` 0-1 = his hand layer straightens the knot"), **{"tie.fix": 0.0})] + chan(sid, "max", "tie.fix", L - n, L, 0.0, 1.0, why="'IN-ter-view': he straightens the tie", kind="layer")
    beat(sid, 130, L, "max", "chan", "Max straightens his borrowed tie (hand layer, 10 f in_out) as an office building slides past", "beat", ch="tie.fix", v=1.0)
    shot(sid, camera=cam(sid, "push"), travel=[dict(target="street", f0=f0, f1=f1 - 1)], actors={"max": A(f0, mx, blinks=[f0 + 30]), "theo": A(f0, [hold(f0, st("drive_34FR", "theo", "driving"))], blinks=[L + 20])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("theo", f0, f1, 2.5, 135, phase=math.pi), loop("actor:theo", "rot_add", f0, f1, 0.5, 120, why="the wheel's small corrections (0.5 deg)")])
    note(sid, L - n, "max", f"QUIET. 'IN-ter-view' (S {S(130)} hedge): `tie.fix` 0 -> 1 {L - n}-{L}; buildings slide past (`travel['street']` 0 -> 1 over the shot); blinks Max {f0 + 30}, Theo {L + 20}")
    need(sid, "max passenger_tie_34FL reads tie.fix 0-1, dy, blink; theo drive_34FR dy, rot_add, blink; st['travel']['street']")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = B(133); n = 10
    mx = [hold(f0, st("hand_wallet_offscreen", "max", "his ball hand with the open wallet; `hand.in` 0-1 slides it in from the near right"), **{"hand.in": 0.0})] + chan(sid, "max", "hand.in", L - n, L, 0.0, 1.0, why="'ONCE': the wallet comes in", kind="slide")
    beat(sid, 133, L, "max", "chan", "Max's hand with the open wallet comes in from the near right (10 f in_out)", "beat", ch="hand.in", v=1.0)
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx), "theo": A(f0, [hold(f0, st("drive_profile_L", "theo", "profile, eyes on the road"))], blinks=[L + 30])},
         loops=[breath("theo", f0, f1, 2.5, 135), saw("bg:road", "pass", f0, f1, 60, "road light passing")])
    note(sid, L - n, "max", f"QUIET. 'ONCE' (S {S(133)}): `hand.in` 0 -> 1 {L - n}-{L}; Theo only blinks ({L + 30}) and breathes")
    need(sid, "max hand_wallet_offscreen reads hand.in 0-1; theo drive_profile_L dy, blink; bg road")

def s34():
    sid = "34"; f0, f1 = fr(sid); L = B(138)
    th = [hold(f0, st("edge_smile", "theo", "his hand and small smile at the edge; `hand.push` 0-1 = the hand layer pushes on after the latch"), **{"hand.push": 0.0})] + \
        swap(sid, "theo", L, "edge_smile", st("coffee_give", "theo", "his hand pushing the wallet back, the coffee given"), why="'OWE': the wallet back, the coffee given") + \
        chan(sid, "theo", "hand.push", L, L + 10, 0.0, 1.0, why="the push follows through (eased 10 f)", kind="layer")
    mx = [hold(f0, st("wallet_lap_34FL_high", "max", "the wallet in his lap"))] + swap(sid, "max", L + 3, "wallet_lap_34FL_high", st("coffee_hold", "max", "holding the coffee"), why="Max holds the coffee (3 f after)", kind="react")
    beat(sid, 138, L, "theo", "swap", "Theo's hand pushes the wallet back and gives the coffee (latched hand drawing, a 10 f eased follow-through)", "beat", target="coffee_give")
    beat(sid, 138, L + 3, "max", "swap", "Max holds the coffee (latched, 3 f after)", "react", target="coffee_hold", act=L)
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th), "max": A(f0, mx, blinks=[L + 30])}, loops=[breath("max", f0, f1, 2.5, 130)])
    note(sid, L, "theo + max", f"QUIET. 'OWE' (S {S(138)}; Editor {ED[138]} = the word start, 'you' runs to 3218): coffee_give latched {L}, `hand.push` 0 -> 1 {L}-{L + 10}; coffee_hold {L + 3}; hold the small smile; blink {L + 30}")
    need(sid, "theo edge_smile -> coffee_give (latched) reads hand.push 0-1; max wallet_lap_34FL_high -> coffee_hold (latched), dy, blink")

# ====================================================================== BACK ON HIS FEET 35-41 (C): G5, G6b
def s35():
    sid = "35"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), travel=[dict(target="steps", f0=f0, f1=f1 - 1)], actors={"max": A(f0, [hold(f0, st("steps_up_34FR_low", "max", "climbing toward the lens in summer gold; `step` saw = 2 climb drawings"))], blinks=[f0 + 44])},
         loops=[bob("max", f0, f1, 2.0, 30, "climb bob 2 px, 15 f a step"), saw("actor:max", "step", f0, f1, 30, "2 climb drawings, 15 f each"), saw("bg:leaves", "dapple", f0, f1, 100, "leaf dapple")])
    note(sid, f0, "max", f"Plain: climb bob (30 f), `travel['steps']` 0 -> 1; blink {f0 + 44}")
    need(sid, "max steps_up_34FR_low reads step (saw), dy, blink; st['travel']['steps']; bg leaves")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = B(148)
    ma, mb = st("door_key_34FL", "max", "turning his key in his own lock"), st("door_key_turned", "max", "ADD: the key turned, smiling")
    mx = [hold(f0, ma)] + swap(sid, "max", L - 6, ma, mb, why="the key turns")
    door = [hold(f0, "shut")] + seq(sid, "door", [L - 3, L], ["shut", st("ajar", "door", "ADD (NewFlat): opening"), st("open", "door", "swung open")], why="'FEET': the door swings open (latched)")
    st("shut", "door", "his own door, shut")
    light = [dict(f=f0, warm=0.0), dict(f=L, warm=0.0), dict(f=L + 14, ease="in_out_cubic", warm=1.0, why="warm light across his face")]
    MOVES.append(dict(sid=sid, actor="light", ch="warm", start=L, L=L + 14, kind="light", why=""))
    beat(sid, None, L - 6, "max", "swap", "the key turns (latched, 6 f before the door: the lead-in, the door is the beat)", "free", target=mb)
    beat(sid, 148, L, "door", "swap", "the door swings open (ajar 3 f before, open on the vowel, latched); warm light across his face (14 f)", "beat", target="open")
    shot(sid, camera=cam(sid, "push"), light=light, actors={"max": A(f0, mx, blinks=[L + 24]), "door": A(f0, door),
         "key": A(f0, [hold(f0, st("ring_swing", "key", "the rope-loop key on his ring; `swing` deg = its pendulum angle"))])},
         loops=[breath("max", f0, f1, 2.5, 130), loop("actor:key", "swing", f0, f1, 6.0, 44, why="the rope-loop key's small pendulum (+-6 deg, 44 f)")])
    note(sid, L - 6, "max + door + light", f"plain. 'FEET' (S {S(148)}): key turned {L - 6}, door ajar {L - 3}, open {L} (latched); `warm` 0 -> 1 {L}-{L + 14}; key pendulum loop; blink {L + 24}")
    need(sid, "max door_key_34FL -> ADD door_key_turned, dy, blink; door shut -> ADD ajar -> open (latched); key ring_swing reads swing deg; st['light']['warm']")

def s37():
    sid = "37"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"phone": A(f0, [hold(f0, st("face_down_dust_cobweb", "phone", "face down, dust, a cobweb to the fruit bowl; `spider.bob` = the spider's tiny loop"))]),
         "max": A(f0, [hold(f0, st("coffee_hum_34FR", "max", "behind at the window making coffee, humming"))], blinks=[f0 + 30], mouth=flap(f0 + 6, f1 - 4, shapes=("mid", "shut"), every=8))},
         loops=[loop("actor:phone", "spider.bob", f0, f1, 1.0, 50, why="the spider's tiny bob on its thread"), bob("max", f0, f1, 2.0, 40, "Max's hum bob 2 px"), saw("bg:steam", "rise", f0, f1, 50, "coffee steam")])
    note(sid, f0, "all", f"G5 set-up, no beat: the phone still, the spider bobs (50 f); Max hums (mid/shut every 8 f), bob 2 px / 40 f; blink {f0 + 30}")
    need(sid, "phone face_down_dust_cobweb reads spider.bob; max coffee_hum_34FR reads mouth, dy, blink; bg steam")

ACROSS_38_39 = {}
def s38():
    sid = "38"; f0, f1 = fr(sid); L = G(154); Lm = G(155)
    pa = st("hop_cycle_on2", "phone", "buzzing in the cobweb: `hop` px = the hop height (keyed every frame: gravity arcs), `buzz` -1..1 a fast 1.5 deg rattle; the hop drawings on twos by `hop`")
    pb = st("web_torn", "phone", "the web torn through, the spider out on its thread: `spider.drop` 0-1 (t^2), then `spider.swing`")
    def hop(f):           # hops of 10 f (gravity parabolas), 16 px, decaying; one lands (hop 0) on 3533 (the tear)
        d = f - (L - 10)
        if d < -10 or f > 3590: return 0.0
        i, r = divmod(d + 10, 10); a = 16.0 * (0.85 ** max(0, i - 1)); return a * 4 * (r / 10) * (1 - r / 10)
    ph = [hold(f0, pa, hop=hop(f0), **{"spider.drop": 0.0})] + [K(f, ease="linear", hop=round(hop(f), 3)) for f in range(f0, 3592)] + \
        swap(sid, "phone", L, pa, pb, over=OV_G, sn=6, why="'WOKE': the phone hops through its cobweb") + \
        perframe(sid, "phone", "spider.drop", L, L + 12, lambda t: t * t, why="the spider drops out on its thread (t^2)", kind="fall")
    MOVES.append(dict(sid=sid, actor="phone", ch="hop", start=f0, L=3591, kind="path", why="hops"))
    ma, mb = st("mug_34FL", "max", "with his mug, humming"), st("turn_look", "max", "head turned to the phone, brows up (latched)")
    mx = [hold(f0, ma)] + swap(sid, "max", Lm, ma, mb, over=OV_S, sn=6, why="'UP': Max turns to the phone")
    exempt(sid, "phone", "the cut is on 'woke' (lead): the phone is hopping across the cut and tears the web 2 f after it")
    beat(sid, 154, L, "phone", "swap", "G5: the phone hops THROUGH its cobweb on 'WOKE' (latched, 1.06 -> 1 over 6 f; hopping across the cut), the spider drops", "gag", target=pb, gag="G5")
    beat(sid, 155, Lm, "max", "swap", "Max's head turns to it on 'UP' (latched, 1.04 -> 1 over 6 f)", "gag", target=mb, gag="G5")
    cm = cam(sid, "push", about=[540, 700]); ACROSS_38_39["z"] = cm[-1]["scale"]; ACROSS_38_39["rate"] = (cm[-1]["scale"] - cm[0]["scale"]) / (f1 - 1 - f0)
    shot(sid, camera=cm, actors={"phone": A(f0, ph), "max": A(f0, mx)},
         loops=[loop("actor:phone", "buzz", f0, 3592, 1.0, 4, why="the buzz rattle, 4 f"), zloop("actor:phone", "spider.swing", L + 13, f1, 1.0, 40, why="the spider swings on its thread"),
                breath("max", f0, f1, 2.5, 130)])
    note(sid, f0, "phone", f"'WOKE' is the cut (lead 3531/3534; S {S(154)}): the phone is mid-hop at the cut (`hop` keyed every frame: 10 f gravity arcs, 16 px decaying, until 3591) and tears through the web on {L} (web_torn latched, 1.06 -> 1 by {L + 6}); `spider.drop` t^2 {L}-{L + 12}, then swings; `buzz` 4 f rattle to 3591")
    note(sid, Lm, "max", f"'UP' (S {S(155)}): turn_look latched {Lm} (1.04 -> 1 by {Lm + 6}), 15 f after the tear; brows up: no blink")
    need(sid, "phone hop_cycle_on2 (reads hop px: pick the hop drawing on twos, squash at hop 0; buzz) -> web_torn reads hop, spider.drop 0-1, spider.swing; max mug_34FL -> turn_look, dy")

def s39():
    sid = "39"; f0, f1 = fr(sid); L = G(157); Ls = G(158)
    sa, sh, sb = st("window_hats_grin", "six", "all six crammed in the window in party hats, grinning (from the first frame: the hard cut on 'Bro')"), \
        st("blowers_half", "six", "ADD: the six blowers half unrolled (latched stage)"), st("blowers_out", "six", "six blowers unrolled toward Max")
    six = [hold(f0, sa)] + windup(L - 3, 6, 4.0, "the six suck in a breath") + seq(sid, "six", [L - 3, L], [sa, sh, sb], why="'PAR-ty': six blowers unroll in sync", over_last=OV_G, sn=8)
    pa, pb = st("window_popper_ready", "selfie", "SELFIE's popper ready; `confetti` 0-1 = the confetti on its drawn paths (gravity)"), st("popper", "selfie", "the popper fired")
    sf = [hold(f0, pa, confetti=0.0)] + swap(sid, "selfie", Ls, pa, pb, over=OV_S, sn=6, why="'SAT-ur-day': the popper fires") + \
        perframe(sid, "selfie", "confetti", Ls, Ls + 54, lambda t: 0.35 * t + 0.65 * t * t, why="confetti falls on drawn paths", kind="fall")
    z0 = ACROSS_38_39["z"] + ACROSS_38_39["rate"]
    beat(sid, 157, L, "six", "swap", "G5: six blowers unroll in sync, landed on 'PAR-ty' (half 3 f before, out on L; 1.06 -> 1 over 8 f)", "gag", target=sb, gag="G5")
    beat(sid, 158, Ls, "selfie", "swap", "G5: SELFIE fires the confetti popper on 'SAT-ur-day' (1.04 -> 1 over 6 f); confetti falls 54 f", "gag", target=pb, gag="G5")
    shot(sid, camera=cam(sid, "push", about=[540, 700], z_start=z0), actors={"six": A(f0, six), "selfie": A(f0, sf),
         "max": A(f0, [hold(f0, st("mug_turned_34FL", "max", "turned to the window, brows up (no blink: shocked)"))])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("six", f0, L - 12, 2.0, 120), zloop("actor:six", "dy", L + 9, f1, 1.5, 30, why="the six bounce a little with the blowers")])
    note(sid, f0, "six", f"HARD CUT on 'Bro' ({f0}, S {S(156)}): all six in the window from the first frame, the same lens as 38 (opens at 38's last scale + one frame of its drift)")
    note(sid, L, "six + selfie", f"'PAR-ty' (S {S(157)}): wind-up {L - 10}-{L - 4}, blowers_half {L - 3}, blowers_out {L} (1.06 -> 1 by {L + 8}); 'SAT-ur-day' (S {S(158)}, Editor {ED[158]}): popper {Ls}, `confetti` 0 -> 1 {Ls}-{Ls + 54} (0.35 t + 0.65 t^2: drawn paths with gravity)")
    need(sid, "six window_hats_grin -> ADD blowers_half -> blowers_out (latched), dy; selfie window_popper_ready -> popper reads confetti 0-1; max mug_turned_34FL dy")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = G(161)
    ma, mh, mb = st("close_polite_34FR_low", "max", "close, polite"), st("smile_half", "max", "ADD: the smile starting (lids soften)"), st("warm_smile", "max", "the small closed warm smile, cheek marks lifted; `mug.lift` 0-1 = the mug layer lifts toward the window")
    mx = [hold(f0, ma, **{"mug.lift": 0.0})] + seq(sid, "max", [L - 6, L], [ma, mh, mb], why="'SMILED': the smile over two latched drawings", over_last=0.0) + \
        chan(sid, "max", "mug.lift", L, L + 10, 0.0, 1.0, why="the mug lifts a little toward the window", kind="layer")
    beat(sid, 161, L, "max", "swap", "G6b set-up: the small warm smile lands on 'SMILED' (smile_half 6 f before, warm_smile on L, latched, no overshoot); the mug lifts 10 f", "gag", target=mb, gag="G6b")
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx, blinks=[f0 + 16]), "six": A(f0, [hold(f0, st("window_soft", "six", "the window party soft behind"))])},
         loops=[breath("max", f0, f1, 2.5, 130), loop("actor:six", "dy", f0, f1, 1.5, 30, why="the soft party bounce behind")])
    note(sid, L - 6, "max", f"'SMILED' (S {S(161)}): smile_half {L - 6}, warm_smile {L} (latched, no blend, no overshoot); `mug.lift` 0 -> 1 {L}-{L + 10}; blink {f0 + 16} (before the smile)")
    need(sid, "max close_polite_34FR_low -> ADD smile_half -> warm_smile reads mug.lift 0-1, dy, blink; six window_soft dy")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = G(164); steps_ = [L - 15, L - 12, L - 9, L - 6, L - 3, L]
    sa, sb = st("window_blowers_out_soft", "six", "the six blowers out, soft behind"), st("blowers_droop", "six", "the blowers drooped (`droop` 1-6 = how many, left to right); `hat.slide` 0-1 = one hat over BOBA's glasses")
    six = [hold(f0, sa, droop=0.0, **{"hat.slide": 0.0})] + swap(sid, "six", steps_[0], sa, sb, why="the droop ripple starts (the first blower)", kind="stage") + \
        [K(steps_[0] - 1, droop=0.0)] + [K(f, ease="step", droop=float(i + 1)) for i, f in enumerate(steps_)] + \
        chan(sid, "six", "hat.slide", L + 4, L + 10, 0.0, 1.0, ease="in_cubic", why="one hat slides over BOBA's glasses", kind="slide")
    MOVES.append(dict(sid=sid, actor="six", ch="droop", start=steps_[0], L=L, kind="ripple", why=""))
    exempt(sid, "six", "the droop ripple (3 f a blower) starts 14 f after the cut so its last blower lands on 'THE-o'")
    beat(sid, 164, L, "six", "chanstep", "G6b: the six blowers droop in a ripple left to right, 3 f apart, the last one landing on 'THE-o'; one hat slides over BOBA's glasses", "gag", ch="droop", v=6.0, gag="G6b")
    mx = [hold(f0, st("phone_walk_34FL", "max", "walking toward the lens, the phone at his ear; `step` saw = 2 step drawings"))]
    shot(sid, camera=cam(sid, "push"), actors={"six": A(f0, six), "max": A(f0, mx, blinks=[f0 + 50], mouth=flap(3906, f1 - 6))},
         loops=[bob("max", f0, f1, 2.0, 30, "walk bob 2 px, 15 f a step (on threes)"), saw("actor:max", "step", f0, f1, 30, "2 step drawings, 15 f each")])
    note(sid, steps_[0], "six", f"'THE-o' (S {S(164)}, Editor {ED[164]}; the lead's 3877 = the word start): blowers_droop latched {steps_[0]} with `droop` 1, then 2..6 stepped {steps_[1:]} (the last on {L}); `hat.slide` 0 -> 1 in_cubic {L + 4}-{L + 10}. The gag is over by {L + 10}, 52 f before the lesson")
    note(sid, 3906, "max", f"walk bob 30 f; he talks on the phone from 3906 (flap); blink {f0 + 50}")
    need(sid, "six window_blowers_out_soft -> blowers_droop reads droop 1-6 (blowers drooped left to right), hat.slide 0-1; max phone_walk_34FL reads step, dy, mouth, blink")

# ====================================================================== THE LESSON 42-52 (quiet, sincere)
def s42():
    sid = "42"; f0, f1 = fr(sid); L = B(171)
    six = [hold(f0, st("cake_laugh", "six", "round the cake laughing"))] + swap(sid, "six", L, "cake_laugh", st("cheer", "six", "cheering (latched, no overshoot)"), why="'FUN': the table cheers")
    light = [dict(f=f0, candles_out=0.0), dict(f=L - 4, candles_out=0.0), dict(f=L, ease="in_out_cubic", candles_out=1.0, why="the candles go out in a puff (4 f)")]
    MOVES.append(dict(sid=sid, actor="light", ch="candles_out", start=L - 4, L=L, kind="light", why=""))
    beat(sid, 171, L, "six", "swap", "the candles go out in a puff (4 f) and the table cheers on 'FUN' (latched, no overshoot)", "beat", target="cheer")
    shot(sid, camera=cam(sid, "push"), light=light, actors={"six": A(f0, six), "max": A(f0, [hold(f0, st("blow_candles_34F_low", "max", "blowing out the candles"))], blinks=[f0 + 30])},
         loops=[breath("max", f0, f1, 2.5, 130), zloop("actor:six", "dy", f0, L - 10, 2.0, 16, why="laugh bob, stops on a zero before the cheer"), saw("bg:smoke", "curl", L, f1, 60, "candle smoke curls")])
    note(sid, L, "six + light", f"QUIET (sincere). 'FUN' (S {S(171)}, Editor {ED[171]}): `candles_out` 0 -> 1 {L - 4}-{L}, cheer latched {L} (no overshoot); smoke from {L}; blink {f0 + 30}")
    need(sid, "six cake_laugh -> cheer (latched), dy; max blow_candles_34F_low dy, blink; st['light']['candles_out']; bg smoke")

def s43():
    sid = "43"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), overlays=[tag_in(sid, "tag_rozer")], actors={"max": A(f0, [hold(f0, st("bench_phone_34FL_high", "max", "alone on the bench (the lens of 16)"))], blinks=[f0 + 24])},
         loops=[breath("max", f0, f1, 2.5, 135), saw("bg:snow", "fall", f0, f1, 120, "snow drift")])
    note(sid, f0, "tag + max", f"QUIET. tag_rozer slides in 10 f from the cut (the lead's frame {f0}), screen-fixed; opens on 16's framing; blink {f0 + 24}")
    need(sid, "max bench_phone_34FL_high dy, blink; tag_rozer through shotutil.tag (slide p); bg snow")

def s44():
    sid = "44"; f0, f1 = fr(sid); L = B(178); n = 10
    th = [hold(f0, st("ots_rear_right_bench", "theo", "over his shoulder (cheek, ear, beanie); `hand.pass` 0-1 = his hand + orange layer passes it over"), **{"hand.pass": 0.0})] + \
        chan(sid, "theo", "hand.pass", L - n, L, 0.0, 1.0, why="'REAL': he passes Max an orange", kind="layer") + \
        swap(sid, "theo", L, "ots_rear_right_bench", st("ots_orange_given", "theo", "ADD: his hand open, the orange given"), why="the orange leaves his hand")
    mx = [hold(f0, st("sit_look_34FL", "max", "beside him, looking at him"))] + swap(sid, "max", L + 3, "sit_look_34FL", st("orange_hold", "max", "ADD: holding the orange"), why="Max takes it (3 f after)", kind="react")
    beat(sid, 178, L, "theo", "swap", "Theo's hand passes Max an orange (hand layer 10 f in_out, then the latched open hand); Max takes it 3 f after", "beat", target="ots_orange_given")
    beat(sid, 178, L + 3, "max", "swap", "Max holds the orange (latched)", "react", target="orange_hold", act=L)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_carry(sid, "tag_rozer")], actors={"theo": A(f0, th), "max": A(f0, mx, blinks=[f0 + 16])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("theo", f0, f1, 2.5, 135, phase=math.pi), saw("bg:snow", "fall", f0, f1, 120, "snow")])
    note(sid, L - n, "theo + max", f"QUIET. 'REAL' (S {S(178)}, Editor {ED[178]}): `hand.pass` 0 -> 1 {L - n}-{L}, ots_orange_given latched {L}, orange_hold {L + 3}; blink {f0 + 16}; tag carried")
    need(sid, "theo ots_rear_right_bench reads hand.pass 0-1 -> ADD ots_orange_given; max sit_look_34FL -> ADD orange_hold, dy, blink; tag_rozer static")

def s45():
    sid = "45"; f0, f1 = fr(sid); L = B(182); n = 12
    six = [hold(f0, st("slack_photo_row", "six", "the six holding the slack rope, photo smiles; `lift` 0-1 = the rope lifted a little"), lift=0.0)] + chan(sid, "six", "lift", L - n, L, 0.0, 1.0, why="'HOLD': they lift the slack rope a little, together", kind="lift")
    rope = [hold(f0, st("slack", "rope", "lying slack on the grass; follows six's `lift`"), lift=0.0)] + chan(sid, "rope", "lift", L - n, L, 0.0, 1.0, kind="lift")
    beat(sid, 182, L, "six", "chan", "the six lift the slack rope a little together (12 f in_out), smiling for a photo", "beat", ch="lift", v=1.0)
    shot(sid, camera=cam(sid, "push", about=R_ABOUT), actors={"six": A(f0, six), "rope": A(f0, rope), "max": A(f0, [hold(f0, st("stand_bank_34FR_low", "max", "standing dry on the bank top"))], blinks=[f0 + 20, L + 24])},
         loops=[breath("max", f0, f1, 2.5, 130), breath("six", f0, f1, 2.0, 120, phase=math.pi), saw("bg:water", "ripple", f0, f1, 80, "ripples")])
    note(sid, L - n, "six + rope", f"QUIET. R_CAM (opens at 1.0). 'HOLD' (S {S(182)} hedge): `lift` 0 -> 1 {L - n}-{L} on six and rope; blinks Max {f0 + 20}, {L + 24}")
    need(sid, "six slack_photo_row reads lift 0-1, dy; rope slack reads lift; max stand_bank_34FR_low dy, blink; bg water")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = B(188); n = 10
    mx = [hold(f0, st("far_stand_shade", "max", "far, standing dry; `hand.lift` 0-1 = his arm layer rises to shade his eyes"), **{"hand.lift": 0.0})] + chan(sid, "max", "hand.lift", L - n, L, 0.0, 1.0, why="'SAFE': he shades his eyes", kind="layer")
    beat(sid, 188, L, "max", "chan", "Max lifts his hand to shade his eyes (arm layer 10 f in_out)", "beat", ch="hand.lift", v=1.0)
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx), "six": A(f0, [hold(f0, st("slack_high_row", "six", "holding the slack rope, photo smiles"))], blinks=[f0 + 26]),
         "rope": A(f0, [hold(f0, st("slack", "rope", "S-curves on the grass"))])},
         loops=[breath("six", f0, f1, 2.0, 120), breath("max", f0, f1, 2.0, 140, phase=math.pi), saw("bg:grass", "sway", f0, f1, 100, "grass")])
    note(sid, L - n, "max", f"QUIET. 'SAFE' (S {S(188)}; Editor {ED[188]} = the word start): `hand.lift` 0 -> 1 {L - n}-{L}; the six hold their smiles (blink {f0 + 26})")
    need(sid, "max far_stand_shade reads hand.lift 0-1, dy; six slack_high_row dy, blink; rope slack static; bg grass")

def s47():
    sid = "47"; f0, f1 = fr(sid); L = B(193)
    th = [hold(f0, st("brace_rope_34FL_low", "theo", "braced (the lens of 25, no snow)"), dx=0.0)] + chan(sid, "theo", "dx", L - 10, L, 0.0, -4.0, why="he sinks back 4 px (eased)", kind="lean") + \
        swap(sid, "theo", L, "brace_rope_34FL_low", st("brace_deep", "theo", "heels set, leaning back (latched, no snap)"), why="'HOLDS': the deep brace")
    rope = [hold(f0, st("taut", "rope", "over his shoulder; `pull` 0-1 = it straightens taut"), pull=0.0)] + chan(sid, "rope", "pull", L - 8, L, 0.0, 1.0, why="the rope comes taut over his shoulder", kind="pull")
    exempt(sid, "theo", "'HOLDS' (S 4509) is 20 f before the cut: the brace is the word; its lean starts 31 f before the cut")
    beat(sid, 193, L, "theo", "swap", "the rope comes taut (8 f) and he sets his heels and leans back (eased 4 px, then the latched brace, no snap)", "beat", target="brace_deep")
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th, blinks=[f0 + 18]), "rope": A(f0, rope)},
         loops=[breath("theo", f0, L - 12, 2.5, 120), breath("theo", L + 1, f1, 2.5, 120), saw("bg:willow", "sway", f0, f1, 150, "willow")])
    note(sid, L - 10, "theo + rope", f"QUIET. 'HOLDS' (S {S(193)}): dx 0 -> -4 {L - 10}-{L}, `pull` 0 -> 1 {L - 8}-{L}, brace_deep latched {L}; blink {f0 + 18}; opens on 25's framing")
    need(sid, "theo brace_rope_34FL_low -> brace_deep (latched), dx, dy, blink; rope taut reads pull 0-1; bg willow")

def s48():
    sid = "48"; f0, f1 = fr(sid); L = B(197); Ls = L - 6
    ma, ms, mb = st("hang_34FL_from_water", "max", "hanging, seen from the water"), st("slip_drop", "max", "ADD: ONE rigid drawing, feet slipped off the bank face (moves down `dy` as a whole)"), st("caught", "max", "40 px lower, the rope taut, trainers 3 cm above the water")
    mx = [hold(f0, ma, dy=0.0)] + swap(sid, "max", Ls, ma, ms, why="his feet slip: the rigid drop drawing") + \
        perframe(sid, "max", "dy", Ls, L - 1, lambda t: 40.0 * t * t, why="drops 40 px down its path (t^2, 6 f)", kind="fall") + \
        swap(sid, "max", L, ms, mb, why="'FALL-ing': the rope catches him; he stops (no bounce)", kind="contact") + [K(L, ease="step", dy=0.0)]
    duck = [hold(f0, st("stand_ankle_profile", "duck", "in the reeds"))] + swap(sid, "duck", L + 4, "stand_ankle_profile", st("look_up", "duck", "looks up (latched)"), why="the duck looks up", kind="react")
    beat(sid, 197, L, "max", "swap", "the drop: one rigid drawing 40 px down in 6 f (t^2), the rope catches him on 'FALL-ing' (caught, no settle); the duck looks up 4 f after", "beat", target=mb)
    beat(sid, 197, L + 4, "duck", "swap", "the duck looks up (latched)", "react", target="look_up", act=L)
    shot(sid, camera=cam(sid, "pull"), actors={"max": A(f0, mx, blinks=[f0 + 14]), "duck": A(f0, duck), "rope": A(f0, [hold(f0, st("taut", "rope", "taut from his hands"))])},
         loops=[breath("max", f0, Ls - 2, 2.5, 120), breath("max", L + 1, f1, 2.0, 120), saw("bg:water", "ripple", f0, f1, 80, "ripples")])
    note(sid, Ls, "max + duck", f"QUIET. 'FALL-ing' (S {S(197)}, Editor {ED[197]}): slip_drop latched {Ls}, dy t^2 0 -> 40 px {Ls}-{L - 1}, caught latched {L} (dy back to 0: the drawing is drawn 40 px lower), no settle; duck look_up {L + 4}; blink {f0 + 14}")
    need(sid, "max hang_34FL_from_water -> ADD slip_drop (reads dy, rigid) -> caught (latched); duck stand_ankle_profile -> look_up; rope taut static; bg water")

def s49():
    sid = "49"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_in(sid, "tag_dunbar")], actors={"theo": A(f0, [hold(f0, st("brace_high_near", "theo", "braced, near the bottom"))], blinks=[f0 + 40]),
         "max": A(f0, [hold(f0, st("far_hang", "max", "far at the bank edge"))]), "rope": A(f0, [hold(f0, st("frays6", "rope", "the long rope, six fat tufts"))])},
         loops=[breath("theo", f0, f1, 2.5, 135), breath("max", f0, f1, 2.0, 140, phase=math.pi), saw("bg:grass", "sway", f0, f1, 100, "grass")])
    note(sid, f0, "tag + all", f"QUIET. The slow crane = the pull; tag_dunbar slides in 10 f from the cut ({f0}); blink Theo {f0 + 40}")
    need(sid, "theo brace_high_near dy, blink; max far_hang dy; rope frays6 static; tag_dunbar (slide p); bg grass")

def s50():
    sid = "50"; f0, f1 = fr(sid); L = B(205)
    th = [hold(f0, st("low_rope_34FR", "theo", "the rope over his shoulder against the gold sky"))] + swap(sid, "theo", L, "low_rope_34FR", st("plant_lean", "theo", "boots planted, leaning back (latched)"), why="'ONE': plant and lean")
    beat(sid, 205, L, "theo", "swap", "he plants his boots and leans back (latched, no overshoot)", "beat", target="plant_lean")
    shot(sid, camera=cam(sid, "push"), actors={"theo": A(f0, th, blinks=[L + 20]), "rope": A(f0, [hold(f0, st("taut", "rope", "taut over his shoulder"))])},
         loops=[breath("theo", f0, L - 2, 2.5, 120), breath("theo", L + 1, f1, 2.5, 120), saw("bg:clouds", "drift", f0, f1, 200, "the gold clouds' slow drift")])
    note(sid, L, "theo", f"QUIET. 'ONE' (S {S(205)}): plant_lean latched {L}; blink {L + 20}; bg clouds drift (200 f saw)")
    need(sid, "theo low_rope_34FR -> plant_lean (latched), dy, blink; rope taut static")

def s51():
    sid = "51"; f0, f1 = fr(sid); Lp = B(208); Lh = B(209)
    ta, tp, tb = st("knot_waist_34FL", "theo", "his waist, the knot, hands beside it; face above"), st("pat_knot", "theo", "ADD: one ball hand patting the knot (beside it, never over it)"), st("haul", "theo", "ADD: both hands haul once on the rope; a small closed smile above")
    th = [hold(f0, ta)] + swap(sid, "theo", Lp, ta, tp, why="'LET': he pats the knot") + swap(sid, "theo", Lh, tp, tb, why="'GO': he hauls once")
    kn = [hold(f0, st("tied", "knot", "the big knot round his waist"))] + swap(sid, "knot", Lh, "tied", st("cinched", "knot", "cinched tight (latched, no overshoot)"), why="the knot cinches with the haul")
    # the spare key on its loop: a damped pendulum keyed EVERY frame, kicked by the haul, at rest before the last 24 f
    T, tau, A0 = 30.0, 16.0, 14.0
    def swing(t_):
        f = Lh + t_ * (f1 - 26 - Lh); d = f - Lh
        return A0 * math.exp(-d / tau) * math.sin(2 * math.pi * d / T) if d > 0 else 0.0
    key = [hold(f0, st("carabiner_swing", "key", "his own key on the same rope-cord loop at the carabiner; `swing` deg = the pendulum angle about the carabiner"), swing=0.0)] + \
        perframe(sid, "key", "swing", Lh, f1 - 26, swing, why="the key swings into the light on its loop: a damped pendulum (30 f period, 14 deg, decay 16 f), every frame", kind="pendulum") + [K(f1 - 25, ease="step", swing=0.0)]
    beat(sid, 208, Lp, "theo", "swap", "on 'LET' Theo pats the knot (latched, no overshoot)", "beat", target=tp)
    beat(sid, 209, Lh, "theo", "swap", "on 'GO' he hauls once and the knot cinches (latched, no overshoot); the key starts its pendulum", "beat", target=tb)
    beat(sid, 209, Lh, "knot", "swap", "the knot cinches", "beat", target="cinched")
    exempt(sid, "theo", "'won't let go' is 'won't' 6 f after the cut; the pat ('let') and the haul ('go') are 16 f apart: the lead's two actions")
    shot(sid, camera=[dict(f=f0, scale=1.0, cx=540, cy=880), dict(f=f1 - 1, ease="linear", scale=1.12, cx=540, cy=880)], actors={"theo": A(f0, th, blinks=[f0 + 12]), "knot": A(f0, kn), "key": A(f0, key)},
         loops=[breath("theo", f0, f1, 2.5, 130)])
    CAMS[sid] = dict(z0=1.0, z1=1.12, about=[540, 880], direction="push", pct_per_s=round(0.12 / (f1 - 1 - f0) * 6000, 2))
    note(sid, f0, "camera", "the payoff push-in to the knot, continuous: 1.0 -> 1.12 linear (the knot 60 %+ of the width by the end)")
    note(sid, Lp, "theo + knot + key", f"'LET' (S {S(208)}): pat_knot latched {Lp}; 'GO' (S {S(209)}): haul + cinched latched {Lh}; the key `swing` keyed every frame {Lh}-{f1 - 26} (damped pendulum, 0 at rest by {f1 - 25}); blink {f0 + 12} (before the pat)")
    need(sid, "theo knot_waist_34FL -> ADD pat_knot -> ADD haul (latched), dy, blink; knot tied -> cinched; key carabiner_swing reads swing deg (rotate the key + loop about the carabiner)")

def s52():
    sid = "52"; f0, f1 = fr(sid); Lr = B(213); Lc = B(220); n = 12
    mx = [hold(f0, st("offer_rope_34F_low", "max", "standing on the bank, the rope's end in his hand; `arm.lift` 0-1 = the forearm + rope-end layer lifts toward the lens"), **{"arm.lift": 0.0})] + \
        chan(sid, "max", "arm.lift", Lr - n, Lr, 0.0, 1.0, why="'ROPE': he lifts the rope's end toward the lens", kind="layer")
    th = [hold(f0, st("stand_knot_34FR", "theo", "beside him with the knot; `hand.rest` 0-1 = his arm layer to Max's shoulder"), **{"hand.rest": 0.0})] + \
        chan(sid, "theo", "hand.rest", Lc - n, Lc, 0.0, 1.0, why="'COM-ments': his hand rests on Max's shoulder", kind="layer")
    beat(sid, 213, Lr, "max", "chan", "Max lifts the rope's end toward the lens (arm layer 12 f in_out, no overshoot)", "beat", ch="arm.lift", v=1.0)
    beat(sid, 220, Lc, "theo", "chan", "Theo's hand rests on Max's shoulder (arm layer 12 f in_out); both hold to the card", "beat", ch="hand.rest", v=1.0)
    shot(sid, camera=cam(sid, "push", about=R_ABOUT), actors={"max": A(f0, mx, blinks=[f0 + 60]), "theo": A(f0, th, blinks=[f0 + 82]), "rope": A(f0, [hold(f0, st("end_in_hand", "rope", "its end in Max's hand, the knot at Theo"))])},
         loops=[breath("max", f0, f1, 2.5, 135), breath("theo", f0, f1, 2.5, 130, phase=math.pi), saw("bg:water", "ripple", f0, f1, 80, "ripples"), saw("bg:willow", "sway", f0, f1, 150, "willow")])
    note(sid, Lr - n, "max + theo", f"QUIET. R_CAM opens at 1.0 (frame 0's lens) and drifts in. 'ROPE' (S {S(213)}): `arm.lift` {Lr - n}-{Lr}; 'COM-ments' (S {S(220)}, Editor {ED[220]}): `hand.rest` {Lc - n}-{Lc}; held to the card; blinks Max {f0 + 60}, Theo {f0 + 82}")
    need(sid, "max offer_rope_34F_low reads arm.lift 0-1, dy, blink; theo stand_knot_34FR reads hand.rest 0-1, dy, blink; rope end_in_hand follows Max's arm.lift; bg water, willow")

FUNCS = [globals()["s%d" % k] for k in range(1, 53)]
for fn in FUNCS: fn()

for b in BEATS:
    shots[b["sid"]].setdefault("marks", []).append({k: v for k, v in dict(f=b["L"], actor=b["actor"], to=b["target"], ch=b["ch"], word=WORDS[b["word"]]["w"] if b["word"] else None,
                                                                            S=b["S"], editor_vowel=b["ED"], rule=b["rule"], gag=b["gag"], what=b["what"]).items() if v is not None})
for sid in shots: shots[sid].get("marks", []).sort(key=lambda m: m["f"])
ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-11",
            quiet_shots=sorted(QUIET_SHOTS, key=int), quiet_frames=[list(x) for x in QUIET_RANGES],
            rules="every drawing change is a HARD LATCH: drawing -> drawing_b with blend 0 on L-1 and 1 (or 1.04-1.06 settling to 1 over 4-8 f) ON L; "
                  "blend is never strictly between 0 and 1 (no dissolve, no ghost); B holds on every frame after L. Small moves are eased layer channels "
                  "(`part.channel` 0-1). Gags land 1 f before the earlier of the hand-read vowel and the Editor's vowel (0-3 f before both); quiet zones "
                  "1080-1945, 2279-3285, 3962-5068: no overshoot, no wind-up, no gag. No shake. Linear camera drift >= 0.5 px a frame on every shot "
                  "(18: no zoom, a 1.05 tilt); breath 2-3 px / 120-150 f; blinks 3 f; each shot's `marks` lists its exact landing frames")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
CHANGES_FROM_PLAN = [
    "Every beat moved from the Director's word-start frames to 1 f before the stressed vowel (the earlier of the hand reading and the Editor's). Vowels later than the Director's frames: 'go' 248 (lead 229 = 'let'), 'heartbreak' HEART 999, 'move' 937, 'winter' 1129, 'job' 1229, 'nothing' 1802, 'wrote' 1972, 'never' 2175, 'came' 2197, 'Theo' 2319, 'owe' 3223, 'woke' 3536, 'smiled' 3805, 'Theo' 3884.",
    "3: GYM's exit on 'GO' (245), not 229: 229 is 'let', 6 f after the cut.",
    "4: the five exits each on their own frame (327, 340, 354, 370, 386) with their own tuft (ADD frays2, frays4); the rope runs 387-401 and STOPS DEAD on 402 (one frame), Max drop_oh the same frame.",
    "6: all six snap on ONE frame (lead), not the Director's 1 f stagger.",
    "8: BEATS flops in already holding the mug; Max's hand back on the wheel 4 f later (ADD pyjamas_wheel_free).",
    "11: the tissue push arrives on 'break' (1004) because HEART (999) is 17 f after the cut.",
    "15: the door click on the t of 'apartment' (1387); the stressed vowel 1383 is 12 f after the cut.",
    "18: no zoom and no push (lead): a constant 1.05 frame with a slow tilt for the drift rule.",
    "23: the pocket 46 f after the jab (2108), not 8 f (one accent a second, nothing new 30 f after the punch).",
    "24: the cobweb stages land 12 f / 6 f before 'never' and complete on it.",
    "38: the web tears on 'WOKE' (3533, lead), Max turns on 'UP' (3547).",
    "41: the droop ripple is 3 f a blower (not 4) so it starts 14 f after the cut and ends on 'Theo' (3882).",
    "51: the lead's pat on 'let' (4809) and haul on 'go' (4825); the key's swing is a damped pendulum keyed every frame.",
    "52: Theo's hand on the shoulder is an arm layer (no limb in-between).",
    "No camera shake anywhere (the 30 px / 30 f warning came from test_timeline.py's own fixture, not from this video).",
]
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
