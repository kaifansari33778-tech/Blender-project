"""Choreographer: lizard_chicken FULL video (shotlist_full.json, 55 story shots + end card, frames 0-5440, end card from 5255), 2026-12-13.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json and swaps_full.txt; checks every
landing through build/timeline.py and evaluates the timeline on every frame (check_full.py, exec'd at the end).

Started from video/friends/work/choreo/make_beats_full.py (helpers copied). Method for THIS video (lead, 2026-12-13):
  * HARD LATCHES ONLY. Every drawing change is keyed drawing = A, drawing_b = B, blend 0 on L-1 and blend 1 (or 1 + overshoot) ON L: drawing B is
    on screen from L and on every frame after it. blend is NEVER strictly between 0 and 1 (no cross-dissolve, no ghost). Small moves inside a drawing
    are LAYER channels (`eye.slide`, `garland.drop`, `tail.x`, `pupil`, `membrane`, `tongue`...): eased, never a limb in-between, never a dissolve.
  * Gags land 0-3 f BEFORE the stressed vowel: L = min(S, Editor vowel) - 1 (S = the vowel onset read by hand on two bands of the voice, table OV;
    when the Editor's frame is more than 3 f from S it is the word start, and S rules). The lead's gag beats: G1 the crowd turn on 'hundreds' and the
    eye slide at 261; G2 the daisy chain on 'hero'; G3 the tongue on 'said'; G4b the frog glare on 'blamed'; G5 the three identical rescues on the
    three 'a-NOTH-er's; G6b the scan in 'drowning chicken'.
  * QUIET zones (lead): the nights montage 2076-2265 (22-23), 'The last chicken looked up and asked' through the kill 2399-2860 (25-29), and
    'Psychologists' to the card 3291-5254 (35-55): eased moves only, no overshoot, no wind-up, no gag. The Director's cold shots (7-8, 11-14, 24,
    30-34) take no overshoot either. The lens turn in 55 is slow, plain and held.
  * The kill (29): anticipation drawing 2810, the strike latched 2814 (vowel 2816) with the feather burst and the blood as new drawings latched on
    the same frame (no blend); NO bump (lead: no shake). 30: the golden feather's fall keyed on every frame to the pile.
  * Life: every shot's camera moves >= 0.5 px a frame (mean over the whole frame), R_CAM / NR_CAM / the 'locked' shots too (they open on the same
    lens and creep in); breathing 2-3 px over 120-150 f; blinks 3 f on hens and people, never on shocked, eyes-shut or asleep faces; the lizard
    never blinks 3 f: his slow blink is the nictitating membrane (`membrane` 0-1), twice in the film; tongue flicks as his idle life; ripples, reeds,
    rain on bg loops. No shake anywhere. Hard cuts only.
"""
import json, os, sys, math, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
LO = np.load(os.path.join(HERE, "lo60.npy"))
END = 5255; TOTAL = 5441
QUIET_RANGES = [(2076, 2266), (2399, 2861), (3291, END)]
def quiet_at(f): return any(a <= f < b for a, b in QUIET_RANGES)
QUIET_SHOTS = {sid for sid in ORDER if sid != "end" and quiet_at(SHOT[sid]["f0"])}
# the Director's cold / sincere shots outside the lead's quiet zones: no overshoot, no wind-up either
SOFT_SHOTS = {"7", "8", "11", "12", "13", "14", "24", "30", "31", "32", "33", "34"}

# ---------------------------------------------------------------- the Editor's vowel frames (timing.md: sentence stresses + the lead's word table)
ED = {}
_T = open(os.path.join(ROOT, "timing.md"), encoding="utf-8").read()
for m in re.finditer(r"\| \*\*([^*]+)\*\* \((\d+)\) \| (\d+) \| \*\*(\d+)\*\*", _T): ED[int(m.group(2))] = int(m.group(4))
for m in re.finditer(r"\| [^|\n]+ \| [^|\n]+ \| (\d+) \| [\d.]+ \| \*\*(\d+)\*\* \| (\d+) \| [\d.]+ \| \d+ \|", _T): ED[int(m.group(1))] = int(m.group(3))

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read by hand on lo60.npy (150-900 Hz)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = no clear edge.
OV = {
    3: (42, "PULLED: p closure to 37, burst 38, aspiration 39-41, u 42 (the Director's 37 = word start + 1)"),
    12: (203, "HUN-dreds: 'while' to 189, h 190-202 (hiss fading, near silence 197-202), u 203 (the word start 191 = the h)"),
    15: (267, "WATCHED: 'chickens' s to 261, w 262-266, a 267"),
    20: (381, "SAFE-ly: s 369-380, ei 381 (the Director's 368 = word start + 1)"),
    24: (432, "THEM: hedge: th 428-431, e 432 (weak, unstressed line end)"),
    28: (519, "CALLED: k closure 512-515, burst 516-517, a 519"),
    31: (556, "HE-ro: the Editor and the critic set the vowel = the word frame 556 (the h opens straight into it; my band reading put a breathy onset to 569). The chain lands ON the cut 556"),
    35: (705, "SAW: s 696-704, aw 705"),
    41: (782, "ROCK: 'a' 777-779, r 780-781, o 782 (Editor 779)"),
    49: (969, "SAID: s 961-968, e 969 (the lead's 'about 962' = the word start)"),
    52: (1095, "ONE: w 1090-1094, o 1095"),
    55: (1145, "MISS-ing: m 1142-1144, i 1145 (Editor 1144)"),
    59: (1304, "LI-zard: hedge: voiced from 'the'; l to 1303, i 1304"),
    61: (1346, "ONE: w to 1345, o 1346 (nucleus 1347.5)"),
    65: (1426, "BLAMED: 'one' to 1419, b closure 1420-1422, burst 1423, l 1424-1425, a 1426 (Editor 1418 = the word start)"),
    66: (1441, "HIM: h 1440, i 1441"),
    71: (1557, "ASK-ing: hedge: 'started' d to 1556, a 1557"),
    74: (1614, "FRIENDS: f 1605-1613, r-e 1614"),
    83: (1748, "RIV-er: hedge: voiced from 'the'; r 1745-1747, i 1748"),
    85: (1781, "a-NOTH-er: a 1777-1778, n 1779-1780, o 1781 (Editor 1781)"),
    88: (1875, "a-NOTH-er: a 1872-1873, n 1874, o 1875 (Editor 1877)"),
    90: (1956, "a-NOTH-er: a 1953-1954, n 1955, o 1956 (Editor 1957)"),
    93: (2011, "TRUST: t-r hiss 2006-2010, u 2011 (Editor 2010)"),
    98: (2136, "NIGHT: n 2133-2135, ai 2136"),
    101: (2242, "un-TIL: u 2233-2237, t burst 2238-2240, i 2242 (the stressed syllable; the Director's 2232 = the word start)"),
    106: (2331, "LEFT: 'was' z 2326-2329, l 2330, e 2331"),
    110: (2441, "LOOKED: hedge: voiced from 'chicken'; l to 2440, oo 2441"),
    120: (2603, "WENT: w 2598-2602, e 2603"),
    123: (2726, "DID-n't: d closure 2716-2723, burst 2724-2725, i 2726 (Editor 2724)"),
    126: (2816, "ATE: glottal 2815, ei 2816 (Editor 2816)"),
    132: (2988, "CRAWLED: k-r 2979-2987, aw 2988"),
    141: (3153, "NEXT: hedge: voiced from 'the'; n to 3152, e 3153 (Editor 3152)"),
    142: (3180, "DROWN-ing: d burst 3177-3178, r 3179, ow 3180 (5 f after the cut 3175)"),
    143: (3206, "CHICK-en: ch 3200-3205, i 3206"),
    147: (3352, "NAME: hedge: voiced from 'a'; n to 3351, ei 3352 (Editor 3352)"),
    151: (3468, "BLIND-ness: b closure 3464-3465, burst 3466, l 3466-3467, ai 3468 (Editor 3465)"),
    160: (3651, "SAFE: s 3639-3650, ei 3651"),
    164: (3745, "SEE: s 3733-3744, ee 3745"),
    169: (3815, "HURT-ing: 'one' to 3805, h 3806-3814, ur 3815 (Editor 3805 = the word start)"),
    174: (3919, "HOMES: h 3909-3918, o 3919 (Editor 3909 = the word start)"),
    180: (4077, "COUN-tries: k closure 4066-4069, burst + aspiration 4070-4075, ow 4077 (Editor 4069 = the word start)"),
    185: (4201, "FIGHT: f 4189-4200, ai 4201 (Editor 4200)"),
    192: (4323, "be-LIEVE: hedge: b burst 4315, be 4316-4322, lieve nucleus 4323.8"),
    200: (4509, "SAFE-ty: s 4498-4507, ei 4509 (Editor 4508)"),
    202: (4567, "FREE-dom: f 4554-4566, ee 4567 (Editor 4566)"),
    204: (4635, "self-WORTH: SELF e 4621, w 4630-4634, WORTH 4635 (Editor 4635)"),
    207: (4731, "LOOKS: hedge: l 4728-4730, oo 4731"),
    212: (4815, "RUN: hedge: voiced from 'even'; r to 4814, u 4815 (Editor 4814)"),
    216: (4873, "HELP: h 4867-4872, e 4873"),
    220: (5001, "LOOKED: 'never' r to 4994, l 4995-5000, oo 5001"),
    227: (5084, "ROCK: r 5081-5083, o 5084 (Editor 5081)"),
    229: (5193, "YOU: 'now' ow to 5188, y 5189-5192, oo 5193 (Editor 5183 = the word start)"),
    230: (5207, "WILL: w 5202-5206, i 5207 (Editor 5201 = the word start)"),
}
USED = set()
def S(i): return OV[i][0]
def s_(i): USED.add(i); return S(i)
def G(i):
    """gag landing: 1 f before the earlier vowel reading, and inside 0-3 f of both; an Editor frame more than 3 f from the hand reading is the word
    start and the hand reading rules"""
    s = s_(i); e = ED.get(i, s)
    if abs(e - s) > 3: return s - 1
    L = min(s, e) - 1; hi_ = max(s, e)
    if L < hi_ - 3: L = hi_ - 3
    return L
B = G                      # other beats arrive on the same frame

# ---------------------------------------------------------------- drawings: id -> (shot, actor, what, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = {}
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add(a.get("drawing"))
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add(x.get("drawing"))
ALL_DIRECTOR_IDS = set().union(*DIRECTOR_IDS.values())
def st(i, who, what=""):
    for x in (i if isinstance(i, list) else [i]):
        STATES.setdefault((CUR["sid"], who, x), dict(shot=CUR["sid"], who=who, id=x, what=what, add=x not in DIRECTOR_IDS.get(CUR["sid"], set())))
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
    if over: assert not calm(sid), f"overshoot in a calm shot {sid} {actor}"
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
def flick(sid, f, why="idle tongue flick"):
    """the lizard's idle tongue flick: `tongue` 0 in, 1 out, 2 fork spread; stepped on twos (out, fork, out, in) = 6 f"""
    MOVES.append(dict(sid=sid, actor="lizard", ch="tongue", start=f, L=f + 6, kind="flick", why=why))
    return [K(f, ease="step", tongue=1.0, why=why), K(f + 2, ease="step", tongue=2.0), K(f + 4, ease="step", tongue=1.0), K(f + 6, ease="step", tongue=0.0)]
def membrane(sid, actor, f, why="the slow nictitating-membrane sweep (menace)"):
    """the lizard's slow blink: `membrane` 0 -> 1 over 6 f (in_out), held 3 f, 1 -> 0 over 8 f: the pale lid sweeps across the eye and back"""
    MOVES.append(dict(sid=sid, actor=actor, ch="membrane", start=f - 6, L=f, end=f + 11, kind="membrane", why=why))
    return [K(f - 6, membrane=0.0), K(f, ease="in_out_cubic", membrane=1.0, why=why), K(f + 3, membrane=1.0), K(f + 11, ease="in_out_cubic", membrane=0.0)]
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
def voice_mouth(f0, f1, thr=-30.0):
    """lip sync from the voice (Mouse Jar lesson): voiced frames (150-900 Hz band over thr dB; a 2 f dip counts as voiced) alternate 'mid' / 'open'
    every 6 f, 'shut' in the gaps; runs under 4 f merged into the previous shape; clamped to the shot before merging"""
    v = [LO[f] > thr for f in range(f0, f1)]
    for i in range(1, len(v) - 2):
        if not v[i] and v[i - 1] and (v[i + 1] or v[i + 2]): v[i] = True
    shp, k, run = [], 0, 0
    for i, on in enumerate(v):
        if on: shp.append("mid" if (run // 6) % 2 == 0 else "open"); run += 1
        else: shp.append("shut"); run = 0
    out = []
    for i, s in enumerate(shp):
        if not out or out[-1][1] != s: out.append([f0 + i, s])
    merged = []
    for j, (f, s) in enumerate(out):
        nxt = out[j + 1][0] if j + 1 < len(out) else f1
        if merged and nxt - f < 4: continue
        if merged and merged[-1][1] == s: continue
        merged.append([f, s])
    return merged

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
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); d = ov(oid, SHOT[sid]["f0"], "source_tag", o["text"], kind=STATIC)
    if o.get("out_frame") is not None:
        d["f_out"] = int(o["out_frame"]) + 10; d["out"] = {"kind": "fade", "frames": 10, "ease": "linear"}
    return d

# ---------------------------------------------------------------- camera: drift >= 0.5 px a frame (mean displacement of a 55 x 97 grid)
GX, GY = np.meshgrid(np.linspace(0, 1080, 55), np.linspace(0, 1920, 97))
def mean_dist(cx, cy): return float(np.hypot(GX - cx, GY - cy).mean())
DRIFT_PX = 1.05            # critic v1: >= 1 px a frame (was 0.53)
CAMS = {}
def cam(sid, direction=None, about=None, z_start=None, span=None, keys=None, note_=""):
    """linear zoom drift: 'push' (z up from z_start or 1.0) or 'pull' (down to 1.0); rate so the mean picture point moves >= DRIFT_PX a frame.
    keys: explicit camera keys (special shots)."""
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]; n = f1 - 1 - f0
    if keys is not None:
        CAMS[sid] = dict(z0=keys[0].get("scale"), z1=keys[-1].get("scale"), about=[keys[0].get("cx"), keys[0].get("cy")], direction="special " + note_,
                         pct_per_s=None); return keys
    cx, cy = about or c.get("about", [540, 960])
    if direction is None: direction = "pull" if c.get("z1", 1.0) < c.get("z0", 1.0) else "push"
    r = DRIFT_PX / mean_dist(cx, cy)
    if span is None: span = max(r * n, abs(c.get("z1", 1.0) - c.get("z0", 1.0)))
    if direction == "push": z0 = 1.0 if z_start is None else z_start; z1 = z0 + span
    else: z0 = (1.0 + span) if z_start is None else z_start; z1 = z0 - span
    ks = [dict(f=f0, scale=round(z0, 6), cx=cx, cy=cy), dict(f=f1 - 1, ease="linear", scale=round(z1, 6), cx=cx, cy=cy)]
    CAMS[sid] = dict(z0=round(z0, 5), z1=round(z1, 5), about=[cx, cy], direction=direction + (" " + note_ if note_ else ""),
                     pct_per_s=round(abs(z1 - z0) / n * 60 * 100, 2))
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
OV_G = 0.06               # gag overshoot (blend 1.06 on the landing frame), settles over 8 f
OV_S = 0.04               # small settle
RIVER = lambda f0, f1: [saw("bg:water", "ripple", f0, f1, 80, "river ripples"), saw("bg:reeds", "sway", f0, f1, 130, "reeds sway")]
def rescue_life(f0, f1, hen):
    """THE RESCUE POSE's life, identical from each cut (2, 19, 20, 21): the slow high-walk step bob (one drawing, no cycle), water sheets on their
    drawn paths, the hen swinging in the jaws"""
    return [loop("actor:lizard", "dy", f0, f1, 2.5, 40, why="the slow high-walk step bob (one drawing sliding, no walk cycle), 20 f a step"),
            saw("actor:lizard", "sheets", f0, f1, 24, "water sheets off his jaw and chest on their drawn paths (0-1 = one fall)"),
            loop("actor:" + hen, "swing", f0, f1, 1.0, 40, phase=-0.6, why="the hen swings in his jaws with the step (+-1 = +-3 deg), 4 f behind the bob"),
            saw("bg:water", "ripple", f0, f1, 80, "river ripples")]

# ====================================================================== HOOK 1-6
def s1():
    sid = "1"; f0, f1 = fr(sid); L = B(3)
    la, lb = st("surface_jaws_34FL", "lizard", "head and neck breaking the surface, Goldie in his jaws"), st("heave_up_34FL", "lizard", "the heave: head and neck 220 px higher, Goldie clear of the water")
    ga, gb = st("hang_flap_wet", "goldie", "hanging, panic, wings flapping; `wing` > 0 = wings up, < 0 = down (on twos)"), st("hang_relief_wet", "goldie", "hanging clear of the water, relieved, dripping")
    liz = [hold(f0, la, dy=0.0)] + windup(L, 6, 4.0, "the head sinks 4 px before the heave") + swap(sid, "lizard", L, la, lb, over=OV_G, sn=8, why="'PULLED': the heave")
    gol = [hold(f0, ga)] + swap(sid, "goldie", L, ga, gb, over=OV_G, sn=8, why="lifted clear, panic -> relief, the same frame")
    beat(sid, 3, L, "lizard", "swap", "the heave on 'PULLED' (wind-up 6 f sinking 4 px, latch, blend 1.06 -> 1 over 8 f); Goldie panic -> relief on the same frame", "beat", target=lb)
    shot(sid, camera=cam(sid, "push", note_="the hook's faster push"), actors={"lizard": A(f0, liz), "goldie": A(f0, gol),
         "splash": A(f0, [hold(f0, st("ring", "splash", "the ring of splash drawings; `ring` saw 0-1 = one spread"))])},
         loops=[loop("actor:goldie", "wing", f0, L - 1, 1.0, 4, phase=math.pi / 4, why="wings flap on twos (2 f up, 2 f down) until the heave"),
                breath("lizard", L + 9, f1, 2.5, 120), loop("actor:goldie", "swing", L + 9, f1, 1.0, 40, why="she swings gently in his jaws"),
                saw("actor:splash", "ring", f0, f1, 30, "the splash ring spreads"), saw("actor:lizard", "sheets", L, f1, 24, "water sheets fall off the heave on their paths"),
                saw("bg:water", "ripple", f0, f1, 60, "river surface ripples"), saw("bg:hyacinth", "bob", f0, f1, 90, "hyacinth leaves bob")])
    note(sid, L, "lizard + goldie", f"'PULLED' (S {S(3)}): wind-up {L - 7}-{L - 1} (dy +4 out_cubic), heave_up_34FL + hang_relief_wet latched {L} (1.06 -> 1 by {L + 8}); wings flap on twos until {L - 1}; no blinks (panic, then a hook)")
    need(sid, "lizard surface_jaws_34FL -> heave_up_34FL (latched), dy, sheets saw; goldie hang_flap_wet reads wing (sign = up/down) -> hang_relief_wet reads swing; splash ring saw; bg water, hyacinth")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = G(12)
    ca, cb = st("pecking_200", "crowd", "the bank of 200 pecking; `peck` saw = heads bob down and up"), st("awed_turned", "crowd", "every head up and turned to him, beaks open, Pearl's wings half open (no blink)")
    crowd = [hold(f0, ca)] + swap(sid, "crowd", L, ca, cb, over=OV_S, sn=6, why="'HUN-dreds': every head turns in ONE frame")
    beat(sid, 12, L, "crowd", "swap", "G1: every head in the crowd turns up to him in ONE frame on 'HUN-dreds' (latch, 1.04 -> 1 over 6 f)", "gag", target=cb, gag="G1")
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, [hold(f0, st("rescue_pose", "lizard", "THE RESCUE POSE (frozen drawing; the copy in 19-21)"), dy=0.0)]),
         "goldie": A(f0, [hold(f0, st("hang_relief_wet", "goldie", "hanging relieved"))], blinks=[f0 + 30]), "crowd": A(f0, crowd)},
         loops=rescue_life(f0, f1, "goldie") + [saw("actor:crowd", "peck", f0, L - 1, 30, "the crowd pecks (until the turn)"),
                loop("actor:crowd", "dy", L + 7, f1, 2.0, 120, why="the turned crowd breathes")])
    note(sid, L, "crowd", f"G1 'HUN-dreds' (S {S(12)}; the h runs 190-202, the word starts 191): awed_turned latched {L} (1.04 -> 1 by {L + 6}); the crowd pecks until {L - 1}; the rescue pose's step bob, sheets and the hen's swing run from the cut (identical in 19-21); Goldie blink {f0 + 30}")
    need(sid, "lizard rescue_pose reads dy (step bob), sheets saw; goldie hang_relief_wet reads swing, blink; crowd pecking_200 reads peck saw -> awed_turned (latched), dy; bg water")

def s3():
    sid = "3"; f0, f1 = fr(sid); Le = 266; Lc = 294
    la, lb = st("profile_eye_side", "lizard", "profile close; `eye.slide` 0 = the eye forward along the walk, 1 = slid sideways to the crowd (the drawn position)"), \
        st("profile_curl", "lizard", "the mouth corner round the hen curled up a few px, the eye narrowed")
    liz = [hold(f0, la, **{"eye.slide": 0.0})] + chan(sid, "lizard", "eye.slide", f0, Le, 0.0, 1.0, ease="out_cubic", why="the eye slides sideways to the crowd, starting on the cut", kind="eyes") + \
        swap(sid, "lizard", Lc, la, lb, over=OV_S, sn=6, why="the curl")
    USED.add(15)
    exempt(sid, "lizard", "the eye slide starts ON the cut 261 (lead: 'the eye slide at 261') and lands 1 f before 'WATCHED' (267)")
    beat(sid, 15, Le, "lizard", "chan", "G1: his eye slides sideways to the crowd, from the cut 261 to 266 (out_cubic 5 f), 1 f before 'WATCHED' (267)", "gag", ch="eye.slide", v=1.0, gag="G1")
    beat(sid, None, Lc, "lizard", "swap", "the mouth corner curls round the hen and the eye narrows (latch, 1.04 -> 1 over 6 f; the Director's 294, after the word)", "free", target=lb)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz), "goldie": A(f0, [hold(f0, st("hang_feet_edge", "goldie", "her dangling feet and tail at the right edge"))]),
         "crowd": A(f0, [hold(f0, st("front_row_soft", "crowd", "the front row, soft, adoring"))])},
         loops=[breath("lizard", f0, f1, 2.0, 120), loop("actor:goldie", "swing", f0, f1, 1.0, 40, why="her feet swing with his step"),
                saw("actor:lizard", "drips", f0, f1, 20, "drips off the jaw"), loop("actor:crowd", "dy", f0, f1, 2.0, 60, why="the soft crowd sways, adoring")])
    note(sid, f0, "lizard", f"G1 the eye slide: `eye.slide` 0 -> 1 out_cubic {f0}-{Le} (from the cut, the lead's 261; 'WATCHED' S {S(15)}); profile_curl latched {Lc} (1.04 -> 1 by {Lc + 6}); breath 2 px; no blinks")
    need(sid, "lizard profile_eye_side reads eye.slide 0-1 (the pupil slides from forward to sideways), drips saw -> profile_curl (latched), dy; goldie hang_feet_edge swing; crowd dy")

def s4():
    sid = "4"; f0, f1 = fr(sid); L = B(20); Lt = B(24)
    la, lb = st("setdown_hold_34FR_high", "lizard", "chest-high, Goldie in his jaws"), st("setdown_jaws_open", "lizard", "jaws open, the golden feather stuck on his lip")
    t1, t2, t3 = st("tongue_flick_feather", "lizard", "the tongue out, the feather on its tip"), st("tongue_fork_in", "lizard", "ADD: the fork closing, the tongue half in with the feather"), \
        st("setdown_lip_clean", "lizard", "ADD: jaws shut, the lip clean")
    ga, gb = st("hang_relief_wet", "goldie", "hanging"), st("stand_fluff_adore", "goldie", "plopped on her feet, fluffed, staring up adoring; `drops` 0-1 = the drops flying off on their paths")
    liz = [hold(f0, la)] + swap(sid, "lizard", L, la, lb, over=OV_S, sn=6, why="'SAFE-ly': the jaws open") + \
        seq(sid, "lizard", [Lt, Lt + 2, Lt + 4], [lb, t1, t2, t3], why="'THEM': the tongue flicks the feather in, on twos", kind="tongue")
    gol = [hold(f0, ga, drops=0.0)] + swap(sid, "goldie", L, ga, gb, over=OV_G, sn=8, why="'SAFE-ly': Goldie plops onto her feet") + \
        perframe(sid, "goldie", "drops", L, L + 20, outc, why="the drops fly off her on their paths (out_cubic 20 f)", kind="path")
    beat(sid, 20, L, "goldie", "swap", "Goldie plops out onto her feet and fluffs, staring up adoring (latch, 1.06 -> 1 over 8 f); his jaws open on the same frame (1.04)", "beat", target=gb)
    beat(sid, 24, Lt, "lizard", "swap", "the stuck golden feather: the tongue flicks it in, 3 drawings on twos, then the lip clean (the first feather, a plant)", "beat", target=t1)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz), "goldie": A(f0, gol, blinks=[Lt + 14]), "crowd": A(f0, [hold(f0, st("front_rows_awed", "crowd", "the front rows, awed"))])},
         loops=[breath("lizard", f0, L - 2, 2.0, 120), breath("lizard", Lt + 6, f1, 2.5, 130), loop("actor:goldie", "swing", f0, L - 2, 1.0, 40, why="swinging in the jaws"),
                breath("goldie", L + 9, f1, 2.0, 120), loop("actor:crowd", "dy", f0, f1, 2.0, 120, why="the crowd breathes")] + RIVER(f0, f1))
    note(sid, L, "goldie + lizard", f"'SAFE-ly' (S {S(20)}): stand_fluff_adore latched {L} (1.06 -> 1 by {L + 8}), drops 0 -> 1 {L}-{L + 20}; setdown_jaws_open {L} (1.04); 'THEM' (S {S(24)}, hedge): tongue_flick_feather {Lt}, tongue_fork_in {Lt + 2}, setdown_lip_clean {Lt + 4}; Goldie blink {Lt + 14}")
    need(sid, "lizard setdown_hold_34FR_high -> setdown_jaws_open -> tongue_flick_feather -> ADD tongue_fork_in -> ADD setdown_lip_clean (latched, on twos), dy; goldie hang_relief_wet swing -> stand_fluff_adore reads drops 0-1, dy, blink; crowd dy; bg water, reeds")

def s5():
    sid = "5"; f0, f1 = fr(sid); L = B(28)
    la, lb = st("lifted_start", "lizard", "the flock under him, about to lift"), st("crowd_surf", "lizard", "flat on the backs of dozens of hens, legs splayed, PUBLIC, chin up, eyes half shut")
    ca, cb = st("rush_in", "crowd", "the flock rushing in; `rush` saw = the running bob"), st("hoist", "crowd", "the carpet of hens under him")
    liz = [hold(f0, la, dy=0.0)] + windup(L, 6, 4.0, "the flock dips before the hoist") + swap(sid, "lizard", L, la, lb, over=OV_G, sn=8, why="'CALLED': the hoist")
    crd = [hold(f0, ca, dy=0.0)] + windup(L, 6, 4.0, "the flock dips") + swap(sid, "crowd", L, ca, cb, over=OV_G, sn=8, why="'CALLED': the hoist")
    beat(sid, 28, L, "lizard", "swap", "the hoist: the lizard rides the carpet of hens on 'CALLED' (wind-up 6 f, latch, 1.06 -> 1 over 8 f)", "beat", target=lb)
    beat(sid, 28, L, "crowd", "swap", "the carpet of hens, the same frame", "beat", target=cb)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, liz), "crowd": A(f0, crd), "pearl": A(f0, [hold(f0, st("cheer", "pearl", "cheering in front"))], blinks=[f0 + 22])},
         loops=[saw("actor:crowd", "rush", f0, L - 8, 12, "the running bob as they rush in"), loop("actor:crowd", "dy", L + 9, f1, 3.0, 12, why="the carpet bobs (6 f a bounce)"),
                loop("actor:lizard", "dy", L + 9, f1, 3.0, 12, why="he rides the carpet's bob"), bob("pearl", f0, f1, 2.5, 16, "Pearl's cheer bob")] + RIVER(f0, f1))
    note(sid, L, "lizard + crowd", f"'CALLED' (S {S(28)}): wind-up {L - 7}-{L - 1} (dy +4), crowd_surf + hoist latched {L} (1.06 -> 1 by {L + 8}); the carpet bobs 3 px / 12 f from {L + 9}; Pearl blink {f0 + 22}")
    need(sid, "lizard lifted_start -> crowd_surf (latched), dy; crowd rush_in reads rush saw -> hoist (latched), dy; pearl cheer dy, blink; bg water, reeds")

def s6():
    sid = "6"; f0, f1 = fr(sid); s_(31); L = f0; Lb = 600
    la, lb = st("rock_crowned", "lizard", "on top of the rock; `garland.drop` 1 = the daisy chain round his neck (it lands ON the cut); `garland.swing` = its settle (-1..1)"), \
        st("rock_crowned_bliss", "lizard", "chin lifted, eyes shut in bliss, the chain on")
    liz = [hold(f0, la, **{"garland.drop": 1.0, "garland.swing": 1.0}), K(f0 + 2, ease="out_cubic", **{"garland.swing": -0.5}), K(f0 + 4, ease="in_out_cubic", **{"garland.swing": 0.15}),
           K(f0 + 8, ease="in_out_cubic", **{"garland.swing": 0.0})] + swap(sid, "lizard", Lb, la, lb, over=OV_S, sn=6, why="bliss")
    MOVES.append(dict(sid=sid, actor="lizard", ch="garland.swing", start=f0, L=f0 + 8, kind="settle", why="the chain's landing settle"))
    exempt(sid, "lizard", "G2 (critic M4, option a): the chain lands ON the cut 556 = the vowel of 'HE-ro'; the 4-8 f settle starts there")
    beat(sid, 31, L, "lizard", "chan", "G2: the daisy chain lands round his neck ON the cut 556 ('HE-ro', vowel 556), Pearl's beak just empty above him; the chain settles 1 -> -0.5 -> 0.15 -> 0 in 8 f", "gag", ch="garland.drop", v=1.0, gag="G2")
    beat(sid, None, Lb, "lizard", "swap", "he lifts his chin and shuts his eyes in bliss (latch, 1.04 -> 1 over 6 f; the Director's 600, after the word)", "free", target=lb)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz), "pearl": A(f0, [hold(f0, st("scratch_O", "pearl", "beak just open above his head (she has just dropped the chain), then scratching the final O; `scratch` saw = her foot"))], blinks=[f0 + 22]),
         "rock": A(f0, [hold(f0, st("front_letters_fresh", "rock", "the rock's front: HERO fresh in the mud, daisies on top"))])},
         loops=[saw("actor:pearl", "scratch", f0 + 10, f1, 16, "Pearl scratches the O (8 f a stroke)"), breath("lizard", Lb + 7, f1, 2.5, 130),
                saw("bg:dust", "drift", f0, f1, 90, "sunlit dust over the mud")])
    note(sid, f0, "lizard + pearl", f"G2 'HE-ro' (vowel {S(31)} by the Editor and the critic): the chain is ON his neck from the cut {f0} (`garland.drop` 1) and settles `garland.swing` 1 -> -0.5 ({f0 + 2}) -> 0.15 ({f0 + 4}) -> 0 ({f0 + 8}); Pearl's beak just empty above him; rock_crowned_bliss latched {Lb} (1.04); Pearl scratches from {f0 + 10}, blink {f0 + 22}")
    need(sid, "lizard rock_crowned reads garland.drop (1 = round his neck) and garland.swing (-1..1, the landing settle) -> rock_crowned_bliss (latched), dy; pearl scratch_O (beak empty) reads scratch saw, blink; rock static; bg dust")

# ====================================================================== THE ROCK, NIGHTS 7-13 (cold: no overshoot)
def s7():
    sid = "7"; f0, f1 = fr(sid); L = B(35)
    fa, fb = st("log_row_settle", "flock", "the row settling on the log"), st("log_row_look_left", "flock", "every head lifted, turned left toward the rock")
    flk = [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, why="'SAW': every head lifts toward the rock")
    beat(sid, 35, L, "flock", "swap", "every head lifts and turns left toward the rock on 'SAW' (one latched frame, no overshoot)", "beat", target=fb)
    shot(sid, camera=cam(sid, "pull"), actors={"flock": A(f0, flk), "goldie": A(f0, [hold(f0, st("roost_34FL", "goldie", "roosting, nearest the lens"))], blinks=[f0 + 20])},
         loops=[breath("goldie", f0, f1, 2.0, 130), zloop("actor:flock", "dy", f0, L - 2, 2.0, 40, why="the row settles (fluff bob), stops on a zero"),
                breath("flock", L + 1, f1, 2.0, 120), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, L, "flock", f"COLD. 'SAW' (S {S(35)}): log_row_look_left latched {L}; Goldie blink {f0 + 20}")
    need(sid, "flock log_row_settle -> log_row_look_left (latched), dy; goldie roost_34FL dy, blink; bg stars")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = B(41)
    la, lb = st("rock_climb_top", "lizard", "climbing onto the top"), st("rock_sit_public", "lizard", "settled flat on the rock, belly down, chin up, PUBLIC")
    liz = [hold(f0, la, tongue=0.0, membrane=0.0)] + swap(sid, "lizard", L, la, lb, why="'ROCK': he settles") + flick(sid, L + 30) + membrane(sid, "lizard", L + 62)
    beat(sid, 41, L, "lizard", "swap", "he settles flat on the rock on 'ROCK' (latched, no overshoot)", "beat", target=lb)
    shot(sid, camera=cam(sid, "push", note_="R_CAM opens at 1.0 every visit and creeps in"), actors={"lizard": A(f0, liz), "flock": A(f0, [hold(f0, st("log_row_facing", "flock", "the row on the log facing the rock"))]),
         "rock": A(f0, [hold(f0, st("back_pile0", "rock", "the hollow empty and clean"))])},
         loops=[breath("lizard", L + 1, f1, 2.5, 140), breath("flock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "lizard", f"COLD. 'ROCK' (S {S(41)}, Editor {ED[41]}): rock_sit_public latched {L}; tongue flick {L + 30}-{L + 36}; the first membrane sweep (menace) {L + 56}-{L + 73}")
    need(sid, "lizard rock_climb_top -> rock_sit_public (latched), dy, tongue (0 in, 1 out, 2 fork), membrane 0-1; flock dy; rock back_pile0; bg water, reeds")

def s9():
    sid = "9"; f0, f1 = fr(sid)
    pe = [hold(f0, st("roost_ots_lean", "pearl", "over the shoulder, leaning on Dot; `lids` 0-1 = the slow contented eye close"), lids=0.0)] + \
        chan(sid, "pearl", "lids", 885, 897, 0.0, 0.7, why="a slow contented eye close (12 f)", kind="eyes")
    shot(sid, camera=cam(sid, "push"), actors={"pearl": A(f0, pe), "dot": A(f0, [hold(f0, st("roost_ots_lean", "dot", "leaning on Pearl"))]),
         "lizard": A(f0, [hold(f0, st("rock_sit_public_far", "lizard", "far on the rock in moonlight"))])},
         loops=[breath("pearl", f0, f1, 2.0, 120), breath("dot", f0, f1, 2.0, 130, phase=math.pi), breath("lizard", f0, f1, 2.0, 140), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, f0, "pearl", "No beat (0.87 s). Pearl's slow eye close `lids` 0 -> 0.7 885-897; breaths")
    need(sid, "pearl roost_ots_lean reads lids 0-1, dy; dot dy; lizard rock_sit_public_far dy; bg stars")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = G(49); Ls = 1000
    la, t1, t2, t3, lb = st("rock_close_public", "lizard", "PUBLIC face, garland on"), st("private_tongue_out", "lizard", "PRIVATE face: head level, lids to slits, the long tongue out toward the log"), \
        st("private_tongue_fork", "lizard", "ADD: the same, the fork spread wide"), st("private_tongue_flick", "lizard", "ADD: the same, the tongue tip flicked up (slow flick)"), \
        st("public_snap", "lizard", "PUBLIC again: eyes round and kind, the tongue gone")
    liz = [hold(f0, la)] + seq(sid, "lizard", [L, L + 2, L + 4, L + 12, L + 18, L + 24], [la, t1, t2, t3, t2, t3, t2], why="'SAID': the tongue slides out (on twos), then a slow flick", kind="tongue") + \
        swap(sid, "lizard", Ls, t2, lb, why="the snap back to PUBLIC: 1 f, the joke is the snap", kind="snap")
    da, db = st("corner_asleep", "dot", "asleep in the lower left corner (no blink)"), st("one_eye_open", "dot", "one eye half open")
    dot = [hold(f0, da)] + swap(sid, "dot", Ls, da, db, why="Dot opens one eye") + swap(sid, "dot", Ls + 8, db, da, why="and shuts it again", kind="react")
    beat(sid, 49, L, "lizard", "swap", "G3: the PRIVATE face latched and the tongue slides out toward the log on 'SAID' (out, fork, flick on twos; then a slow fork/flick on sixes)", "gag", target=t1, gag="G3")
    beat(sid, None, Ls, "lizard", "swap", "G3 snap: Dot opens one eye and in that same frame he is PUBLIC again, tongue gone (1 f latch, no settle)", "free", target=lb, gag="G3")
    beat(sid, None, Ls, "dot", "swap", "Dot opens one eye (the same frame); shuts it 8 f later", "free", target=db)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, liz), "dot": A(f0, dot)},
         loops=[breath("lizard", f0, L - 2, 2.5, 130), breath("lizard", Ls + 1, f1, 2.5, 130), breath("dot", f0, f1, 2.0, 120), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, L, "lizard + dot", f"G3 'SAID' (S {S(49)}; the lead's 'about 962' is the s): private_tongue_out {L}, fork {L + 2}, flick {L + 4}, fork {L + 12}, flick {L + 18}, fork {L + 24}; {Ls}: public_snap + Dot one_eye_open on ONE frame (no settle); Dot shuts it {Ls + 8}. No lizard blinks; Dot asleep: no blink")
    need(sid, "lizard rock_close_public -> private_tongue_out -> ADD private_tongue_fork -> ADD private_tongue_flick (latched, alternating) -> public_snap, dy; dot corner_asleep -> one_eye_open -> corner_asleep, dy; bg stars")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = B(52)
    da, db = st("wake_34F_high", "dot", "waking, from high; `pupil` 0-1 = her eyes slide to the gap"), st("turn_to_gap", "dot", "her head turned to the empty place beside her")
    dot = [hold(f0, da, pupil=0.0)] + chan(sid, "dot", "pupil", L - 4, L - 1, 0.0, 1.0, why="her eyes lead the turn by 3 f", kind="eyes") + swap(sid, "dot", L, da, db, why="'ONE': she turns to the gap")
    beat(sid, 52, L, "dot", "swap", "Dot turns her head to the empty place on 'ONE' (eyes lead 3 f, latched, no overshoot)", "beat", target=db)
    shot(sid, camera=cam(sid, "push"), actors={"dot": A(f0, dot, blinks=[f0 + 20]), "flock": A(f0, [hold(f0, st("log_row_wake_gap", "flock", "the row waking, one gap"))])},
         loops=[breath("dot", f0, f1, 2.0, 120), loop("actor:flock", "stretch", f0, f1, 1.0, 70, why="the waking row stretches (wing stretch layer -1..1)"),
                saw("bg:mist", "drift", f0, f1, 150, "dawn mist drifts over the river")])
    note(sid, L, "dot", f"COLD. 'ONE' (S {S(52)}): pupil {L - 4}-{L - 1}, turn_to_gap latched {L}; blink {f0 + 20}")
    need(sid, "dot wake_34F_high reads pupil 0-1 -> turn_to_gap (latched), dy, blink; flock stretch; bg mist")

def s12():
    sid = "12"; f0, f1 = fr(sid); Lf = 1166
    rock = [hold(f0, st("back_pile1", "rock", "ONE white feather in the hollow; `feather.rock` -1..1 = the feather's rock in the breeze"), **{"feather.rock": 0.0}),
            K(Lf - 8, **{"feather.rock": 0.0}), K(Lf, ease="out_cubic", **{"feather.rock": 1.0}), K(Lf + 7, ease="in_out_cubic", **{"feather.rock": -0.4}), K(Lf + 14, ease="in_out_cubic", **{"feather.rock": 0.0})]
    MOVES.append(dict(sid=sid, actor="rock", ch="feather.rock", start=Lf - 8, L=Lf, kind="layer", why="the feather rocks once"))
    beat(sid, None, Lf, "rock", "chan", "the single white feather rocks once in the breeze and settles (1 -> -0.4 -> 0, 22 f; the Director's 1166)", "free", ch="feather.rock", v=1.0)
    USED.add(55)
    liz = [hold(f0, st("rock_bask_eyes_shut", "lizard", "basking, eyes shut, belly 1"), tongue=0.0)] + flick(sid, 1200)
    shot(sid, camera=cam(sid, "push", note_="R_CAM creeps in from 1.0"), actors={"lizard": A(f0, liz), "rock": A(f0, rock), "flock": A(f0, [hold(f0, st("log_row_facing_gap", "flock", "the row with a gap"))])},
         loops=[breath("lizard", f0, f1, 2.5, 140), breath("flock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, Lf, "rock + lizard", f"COLD. 'MISS-ing' S {S(55)} is on the cut: the picture is complete there. `feather.rock` 0 -> 1 {Lf - 8}-{Lf}, -0.4 {Lf + 7}, 0 {Lf + 14}; tongue flick 1200 (eyes shut); hold through the beat")
    need(sid, "rock back_pile1 reads feather.rock (-1..1, the one feather's rock about its quill); lizard rock_bask_eyes_shut dy, tongue; flock dy; bg water, reeds")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = B(59)
    la, lb = st("rock_sit_private", "lizard", "rim-lit silhouette, PRIVATE"), st("rock_lower_far", "lizard", "head lowered off the far side toward the log")
    liz = [hold(f0, la, tongue=0.0)] + flick(sid, 1262) + swap(sid, "lizard", L, la, lb, why="'LI-zard': he lowers his head (slow, level)")
    beat(sid, 59, L, "lizard", "swap", "he lowers his head off the far side of the rock toward the log (one latched drawing, no overshoot)", "beat", target=lb)
    shot(sid, camera=cam(sid, "push", note_="R_CAM creeps in from 1.0"), actors={"lizard": A(f0, liz), "flock": A(f0, [hold(f0, st("log_row_asleep", "flock", "the row asleep, heads tucked (no blink)"))]),
         "rock": A(f0, [hold(f0, st("back_pile1", "rock", "one feather"))])},
         loops=[breath("lizard", f0, L - 2, 2.5, 140), breath("flock", f0, f1, 2.0, 140)] + RIVER(f0, f1))
    note(sid, L, "lizard", f"COLD. 'LI-zard' (S {S(59)} hedge): rock_lower_far latched {L}; tongue flick 1262; the lowered head holds still (no breath) to the cut")
    need(sid, "lizard rock_sit_private reads tongue -> rock_lower_far (latched), dy; flock dy; rock back_pile1; bg water, reeds")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = B(61)
    ha, hb = st("speckled_asleep", "hen", "asleep big in the foreground (no blink); after the take `feather.fall` 0-1 = one speckled feather turning down on its path"), st("gone", "hen", "the empty log end")
    sa, sb = st("snout_profile_edge", "snout", "the long dark snout at the right edge; `enter` 0-1 = its slow creep in from the dark"), st("gone", "snout", "gone")
    hen = [hold(f0, ha, **{"feather.fall": 0.0})] + swap(sid, "hen", L, ha, hb, why="'took ONE': the hen is gone") + \
        perframe(sid, "hen", "feather.fall", L, L + 30, lambda t: t, extra=lambda t: {"feather.turn": math.sin(2 * math.pi * 1.5 * t) * (1 - t)},
                 why="one speckled feather turns down through the air on its drawn path (30 f, swinging)", kind="fall")
    sn = [hold(f0, sa, enter=0.0)] + chan(sid, "snout", "enter", f0, L - 2, 0.0, 1.0, why="the snout creeps in from the dark behind her", kind="slide") + swap(sid, "snout", L, sa, sb, why="gone")
    exempt(sid, "snout", "the creep runs from the cut to the take: it is the set-up of 'took ONE' (S 1346)")
    beat(sid, 61, L, "hen", "swap", "the hen and the snout are gone in one frame on 'took ONE' (latched); a speckled feather turns down on a drawn path (30 f)", "beat", target=hb)
    shot(sid, camera=cam(sid, "push"), actors={"hen": A(f0, hen), "snout": A(f0, sn)}, loops=[breath("hen", f0, L - 1, 2.0, 120, phase=0.0), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    USED.add(60)
    note(sid, L, "hen + snout", f"COLD. The snout creeps in `enter` 0 -> 1 {f0}-{L - 2}; 'took ONE' (S {S(61)}): hen + snout gone latched {L}; `feather.fall` 0 -> 1 linear {L}-{L + 30} with `feather.turn` (a 1.5-swing, damped)")
    need(sid, "hen speckled_asleep (dy) -> gone, which reads feather.fall 0-1 + feather.turn -1..1 (the feather's drawn path); snout snout_profile_edge reads enter 0-1 -> gone; bg stars")

# ====================================================================== FROG, ASKING 15-18 (comic)
def s15():
    sid = "15"; f0, f1 = fr(sid); L = G(65); Lk = L + 20
    fa, fb = st("edge_search_150", "flock", "searching at the water's edge, beaks low; `peck` saw"), st("glare_frog", "flock", "every head swung to glare at the frog, feathers puffed")
    ga, gb, gs = st("pad_sit", "frog", "on the lily pad; `throat` saw = its throat pulse"), st("eyes_round", "frog", "eyes gone round (holds dead still)"), \
        st("sink", "frog", "sinking straight down, eyes last; `sink` 0-1 = the drawn path")
    la, lb = st("rock_bask_eyes_shut_far", "lizard", "basking far behind, eyes shut, belly 1"), st("bask_tail_sweep", "lizard", "one lazy tail sweep")
    flk = [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, over=OV_G, sn=8, why="'BLAMED': the glare")
    frog = [hold(f0, ga, sink=0.0)] + swap(sid, "frog", L, ga, gb, why="the frog's eyes go round, the same frame") + swap(sid, "frog", Lk, gb, gs, why="after 20 f still, it sinks", kind="react") + \
        chan(sid, "frog", "sink", Lk, Lk + 24, 0.0, 1.0, ease="in_out_cubic", why="sinks straight down, slowly, eyes last (24 f)", kind="slide")
    liz = [hold(f0, la)] + swap(sid, "lizard", Lk, la, lb, why="one lazy tail sweep behind them")
    beat(sid, 65, L, "flock", "swap", "G4b: every head swings to glare at the frog in ONE frame on 'BLAMED' (latch, 1.06 -> 1 over 8 f); the frog's eyes go round the same frame", "gag", target=fb, gag="G4b")
    beat(sid, 65, L, "frog", "swap", "the frog's eyes go round (latched; holds dead still 20 f)", "gag", target=gb, gag="G4b")
    beat(sid, None, Lk, "frog", "swap", "the frog sinks, eyes last (latched sink drawing + `sink` 0 -> 1 in_out 24 f); the lizard's lazy tail sweep the same frame", "free", target=gs)
    shot(sid, camera=cam(sid, "push"), actors={"flock": A(f0, flk), "frog": A(f0, frog), "lizard": A(f0, liz)},
         loops=[saw("actor:flock", "peck", f0, L - 1, 30, "searching pecks"), breath("flock", L + 9, f1, 2.0, 120), saw("actor:frog", "throat", f0, L - 1, 20, "the frog's throat pulse"),
                breath("lizard", f0, f1, 2.0, 140)] + RIVER(f0, f1))
    note(sid, L, "flock + frog + lizard", f"G4b 'BLAMED' (S {S(65)}: b burst 1423, a 1426; Editor and the lead 1418 = the word start): glare_frog + eyes_round latched {L} (flock 1.06 -> 1 by {L + 8}); frog still {L}-{Lk - 1}; sink latched {Lk}, `sink` 0 -> 1 {Lk}-{Lk + 24}; bask_tail_sweep {Lk}; no blinks (glare, round eyes)")
    need(sid, "flock edge_search_150 reads peck saw -> glare_frog (latched), dy; frog pad_sit reads throat saw -> eyes_round -> sink (latched) reads sink 0-1; lizard rock_bask_eyes_shut_far -> bask_tail_sweep, dy; bg water, reeds")

def s16():
    sid = "16"; f0, f1 = fr(sid); L = B(71)
    da, db = st("stand_34FR", "dot", "standing near; `pupil` 0-1 = her eyes slide toward the rock"), st("turn_to_rock", "dot", "her head turned toward the rock")
    dot = [hold(f0, da, pupil=0.0)] + chan(sid, "dot", "pupil", L - 4, L - 1, 0.0, 1.0, why="eyes lead 3 f", kind="eyes") + swap(sid, "dot", L, da, db, over=OV_S, sn=6, why="'ASK-ing': she turns to the rock")
    exempt(sid, "dot", "'ASK-ing' (1557) is 22 f before the cut 1579: the turn sits on the word")
    beat(sid, 71, L, "dot", "swap", "Dot turns her head toward the rock on 'ASK-ing' (eyes lead 3 f, latch, 1.04 -> 1 over 6 f)", "beat", target=db)
    shot(sid, camera=cam(sid, "pull"), actors={"dot": A(f0, dot, blinks=[f0 + 25]), "flock": A(f0, [hold(f0, st("yard_120_gaps", "flock", "the thinned flock"))])},
         loops=[breath("dot", f0, f1, 2.0, 120), saw("actor:flock", "peck", f0, f1, 34, "pecking"), saw("bg:clouds", "drift", f0, f1, 200, "overcast clouds")])
    note(sid, L, "dot", f"'ASK-ing' (S {S(71)} hedge): pupil {L - 4}-{L - 1}, turn_to_rock latched {L} (1.04); blink {f0 + 25}")
    need(sid, "dot stand_34FR reads pupil 0-1 -> turn_to_rock (latched), dy, blink; flock peck saw; bg clouds")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = B(74)
    fa, fb = st("yard_120_gaps_high", "flock", "the thinned flock from high"), st("yard_turning", "flock", "two more hens' faces turned up to the rock")
    la, lb = st("edge_head_eyes_shut", "lizard", "his head at the top edge, eyes shut"), st("eye_open_slit", "lizard", "one eye opened to a slit")
    flk = [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, why="'FRIENDS': two more faces turn up")
    liz = [hold(f0, la)] + swap(sid, "lizard", L, la, lb, why="his eye opens a little (menace: no settle)")
    beat(sid, 74, L, "flock", "swap", "two more hens turn their faces up to the rock on 'FRIENDS'; the lizard's eye opens to a slit the same frame (latched, no overshoot)", "beat", target=fb)
    beat(sid, 74, L, "lizard", "swap", "the eye slit opens", "beat", target=lb)
    shot(sid, camera=cam(sid, "push"), actors={"flock": A(f0, flk), "dot": A(f0, [hold(f0, st("high_turned", "dot", "Dot from high, turned to the rock"))], blinks=[f0 + 18]), "lizard": A(f0, liz)},
         loops=[saw("actor:flock", "peck", f0, L - 1, 34, "pecking"), breath("flock", L + 1, f1, 2.0, 120), breath("dot", f0, f1, 2.0, 130), breath("lizard", f0, f1, 2.0, 140),
                saw("bg:clouds", "drift", f0, f1, 200, "clouds")])
    note(sid, L, "flock + lizard", f"'FRIENDS' (S {S(74)}): yard_turning + eye_open_slit latched {L} (no overshoot: the eye is menace); Dot blink {f0 + 18}")
    need(sid, "flock yard_120_gaps_high reads peck -> yard_turning (latched), dy; dot high_turned dy, blink; lizard edge_head_eyes_shut -> eye_open_slit (latched), dy; bg clouds")

def s18():
    sid = "18"; f0, f1 = fr(sid); L = B(83); Lsp = L - 4
    fa, fb = st("ots_four_to_rock", "flock", "four hens over the shoulder, looking at the rock"), st("whip_to_river", "flock", "every head whipped to the river")
    flk = [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, over=OV_G, sn=8, why="'RIV-er': the whip")
    spl = [hold(f0, st("reeds_burst", "splash", "the splash in the reeds; `burst` 0 = calm reeds, 0-1 = the splash rising on its drawn frames"), burst=0.0)] + \
        perframe(sid, "splash", "burst", Lsp, Lsp + 24, outc, why="the splash bursts up out of the reeds (drawn frames, out_cubic 24 f)", kind="path")
    beat(sid, 83, L, "flock", "swap", "every head whips to the river on 'RIV-er' (1 f latch, 1.06 -> 1 over 8 f), 4 f after the splash starts", "beat", target=fb)
    shot(sid, camera=cam(sid, "push"), actors={"flock": A(f0, flk), "splash": A(f0, spl)},
         loops=[breath("flock", f0, L - 2, 2.0, 120), breath("flock", L + 9, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "splash + flock", f"'RIV-er' (S {S(83)} hedge): splash `burst` 0 -> 1 {Lsp}-{Lsp + 24}; whip_to_river latched {L} (1.06 -> 1 by {L + 8}); no blinks (startled)")
    need(sid, "flock ots_four_to_rock -> whip_to_river (latched), dy; splash reeds_burst reads burst 0-1; bg water, reeds")

# ====================================================================== THE THREE RESCUES 19-21 (G5)
def rescue(sid, word, hen, hen_draw, hen_what, watch, cheer, n):
    f0, f1 = fr(sid); L = G(word)
    ca, cb = st(watch, "crowd", f"ADD: the crowd of {n} on the bank, every head up and turned to him, beaks shut, wings folded (the opening picture)"), \
        st(cheer, "crowd", f"the crowd of {n} cheering: wings up, beaks open")
    crowd = [hold(f0, ca)] + swap(sid, "crowd", L, ca, cb, over=OV_S, sn=6, why="'a-NOTH-er': the cheer erupts")
    exempt(sid, "crowd", "G5 (lead): the cheer lands 1 f before the vowel of 'a-NOTH-er', 3-4 f after the cut; the cut and the cheer read as one beat")
    beat(sid, word, L, "crowd", "swap", f"G5: THE RESCUE POSE again (pixel-identical, from the cut {f0}) and the crowd of {n} erupts into its cheer 1 f before the vowel of 'a-NOTH-er' (latch, 1.04 -> 1 over 6 f)", "gag", target=cb, gag="G5")
    acts = {"lizard": A(f0, [hold(f0, "rescue_pose", dy=0.0)]), hen: A(f0, [hold(f0, st(hen_draw, hen, hen_what))]), "crowd": A(f0, crowd)}
    st("rescue_pose", "lizard", "THE RESCUE POSE, pixel-identical to 2")
    loops = rescue_life(f0, f1, hen) + [loop("actor:crowd", "dy", L + 7, f1, 3.0, 14, why="the cheer bob (7 f a bounce)")]
    return f0, f1, L, acts, loops

def s19():
    sid = "19"; f0, f1, L, acts, loops = rescue("19", 85, "rusty", "hang_wet_furious", "soaked, half-sized, furious; `drip` saw", "watch_120", "cheer_120", 120)
    loops.append(saw("actor:rusty", "drip", f0, f1, 18, "drips off her"))
    shot(sid, camera=cam(sid, "pull"), actors=acts, loops=loops)
    note(sid, L, "crowd", f"G5 copy 1 (dawn). 'a-NOTH-er' (S {S(85)}, Editor {ED[85]}): the cut {f0} is the copy; watch_120 -> cheer_120 latched {L} (1.04 -> 1 by {L + 6}); the rescue life identical to 2 from the cut")
    need(sid, "lizard rescue_pose (identical to 2: dy step bob, sheets saw); rusty hang_wet_furious reads swing, drip saw; crowd ADD watch_120 -> cheer_120 (latched), dy; bg water")

def s20():
    sid = "20"; f0, f1, L, acts, loops = rescue("20", 88, "blackhen", "hang_wet_dazed", "soaked black hen, dazed (no blink)", "watch_80", "cheer_80", 80)
    shot(sid, camera=cam(sid, "push"), actors=acts, loops=loops)
    note(sid, L, "crowd", f"G5 copy 2 (dusk). 'a-NOTH-er' (S {S(88)}, Editor {ED[88]}): watch_80 -> cheer_80 latched {L} (1.04 -> 1 by {L + 6})")
    need(sid, "lizard rescue_pose (identical); blackhen hang_wet_dazed reads swing; crowd ADD watch_80 -> cheer_80 (latched), dy; bg water")

def s21():
    sid = "21"; f0, f1, L, acts, loops = rescue("21", 90, "speckled", "hang_wet", "soaked speckled hen", "watch_25", "cheer_25", 25)
    Lh = G(93)
    hb = st("hoist_four_wobble", "crowd", "four hens squeezed under his belly, legs trembling; `wobble` sign = the two leg drawings (on twos)")
    acts["crowd"]["keys"] += windup(Lh, 6, 3.0, "the four crouch") + swap(sid, "crowd", Lh, "cheer_25", hb, over=OV_G, sn=8, why="'TRUST': the hoist")
    acts["crowd"]["keys"].sort(key=lambda k: k["f"]); acts["lizard"]["keys"].sort(key=lambda k: k["f"])
    acts["lizard"]["keys"] += [K(Lh - 1, lift=0.0), K(Lh, ease="step", lift=-6.0, why="he barely leaves the ground: 6 px up (the same drawing)")]
    beat(sid, 93, Lh, "crowd", "swap", "four hens rush under his belly and hoist on 'TRUST': he barely leaves the ground (wind-up 6 f, latch, 1.06 -> 1 over 8 f; legs wobble on twos)", "gag", target=hb, gag="G5")
    loops = [x for x in loops if not (x["target"] == "actor:crowd" and x["channel"] == "dy")] + \
        [zloop("actor:crowd", "dy", L + 7, Lh - 8, 3.0, 14, why="the cheer bob, stops on a zero before the crouch"),
         loop("actor:crowd", "wobble", Lh + 1, f1, 1.0, 4, phase=math.pi / 4, why="legs tremble: 2 f / 2 f (on twos)"),
         loop("actor:lizard", "wobble", Lh + 1, f1, 1.5, 4, phase=math.pi / 4, why="he wobbles 1.5 px with the four")]
    shot(sid, camera=cam(sid, "pull"), actors=acts, loops=loops)
    note(sid, L, "crowd + lizard", f"G5 copy 3 (moon). 'a-NOTH-er' (S {S(90)}, Editor {ED[90]}): watch_25 -> cheer_25 latched {L}; 'TRUST' (S {S(93)}, Editor {ED[93]}): wind-up {Lh - 7}-{Lh - 1} (dy +3), hoist_four_wobble latched {Lh} (1.06 -> 1 by {Lh + 8}); lizard `lift` -6 px from {Lh}; `wobble` on twos from {Lh + 1}")
    need(sid, "lizard rescue_pose (identical) reads lift px (-6 = 6 px up on the hoist) and wobble px; speckled hang_wet swing; crowd ADD watch_25 -> cheer_25 -> hoist_four_wobble (latched), dy, wobble sign; bg water")

# ====================================================================== MONTAGE 22-23 (QUIET), THE LAST CHICKEN 24-30
def s22():
    sid = "22"; f0, f1 = fr(sid); L = B(98)
    na, nb = st("n1", "night", "night 1 of the montage (moon, light state)"), st("n2", "night", "the next night: the moon moved")
    ra, rb = st("back_pile6", "rock", "pile 6"), st("back_pile7", "rock", "pile 7, DOT'S BARRED feather on top")
    fa, fb = st("log_row_handful", "flock", "a handful on the log"), st("log_row_12", "flock", "one thinner: 12")
    acts = {"night": A(f0, [hold(f0, na)] + swap(sid, "night", L, na, nb, why="'NIGHT': a new night in one frame")),
            "rock": A(f0, [hold(f0, ra)] + swap(sid, "rock", L, ra, rb, why="the pile + Dot's barred feather")),
            "flock": A(f0, [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, why="the row one thinner")),
            "lizard": A(f0, [hold(f0, st("rock_sit_public", "lizard", "on the rock, belly 2, garland brown"))])}
    for a_, t_ in (("night", nb), ("rock", rb), ("flock", fb)): beat(sid, 98, L, a_, "swap", f"a new night in one frame on 'NIGHT' (latched, no overshoot): {t_}", "beat", target=t_)
    shot(sid, camera=cam(sid, "push", note_="R_CAM creeps in from 1.0"), actors=acts, loops=[breath("lizard", f0, f1, 2.5, 140), breath("flock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "night + rock + flock", f"QUIET. 'NIGHT' (S {S(98)}): n2 + back_pile7 + log_row_12 latched on ONE frame {L}")
    need(sid, "night n1 -> n2 (latched light state); rock back_pile6 -> back_pile7; flock log_row_handful -> log_row_12 (dy); lizard rock_sit_public dy; bg water, reeds")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = B(101)
    na, nb = st("n3", "night", "night 3"), st("n4", "night", "night 4")
    ra, rb = st("back_pile9", "rock", "pile 9"), st("back_pile11", "rock", "pile 11, RUSTY'S RED-BROWN feather on top")
    fa, fb = st("log_row_4", "flock", "four on the log"), st("log_row_2", "flock", "two left, Goldie at the end")
    acts = {"night": A(f0, [hold(f0, na)] + swap(sid, "night", L, na, nb, why="un-TIL: one more night")),
            "rock": A(f0, [hold(f0, ra)] + swap(sid, "rock", L, ra, rb, why="the pile + Rusty's feather")),
            "flock": A(f0, [hold(f0, fa)] + swap(sid, "flock", L, fa, fb, why="two left")),
            "lizard": A(f0, [hold(f0, st("rock_sit_public", "lizard", "on the rock"))])}
    for a_, t_ in (("night", nb), ("rock", rb), ("flock", fb)): beat(sid, 101, L, a_, "swap", f"one more night on 'un-TIL' (latched): {t_}", "beat", target=t_)
    USED.add(100)
    shot(sid, camera=cam(sid, "push", note_="R_CAM creeps in from 1.0"), actors=acts, loops=[breath("lizard", f0, f1, 2.5, 140), breath("flock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "night + rock + flock", f"QUIET. 'un-TIL' (S {S(101)}: the stressed TIL; the Director's 2232 = the word start): n4 + back_pile11 + log_row_2 latched {L}")
    need(sid, "night n3 -> n4; rock back_pile9 -> back_pile11; flock log_row_4 -> log_row_2 (dy); lizard rock_sit_public dy; bg water, reeds")

def s24():
    sid = "24"; f0, f1 = fr(sid); L = B(106)
    ga, gb = st("roost_alone_34FR", "goldie", "alone at the near end; `pupil` 0-1 = her eyes slide along the log"), st("turn_along_log", "goldie", "her head turned along the empty log")
    gol = [hold(f0, ga, pupil=0.0)] + chan(sid, "goldie", "pupil", L - 10, L - 2, 0.0, 1.0, why="her eyes go first (8 f in_out)", kind="eyes") + swap(sid, "goldie", L, ga, gb, why="'LEFT': she looks along the log")
    beat(sid, 106, L, "goldie", "swap", "Goldie turns her head to look along the empty log on 'LEFT' (eyes first 8 f, latched, no overshoot)", "beat", target=gb)
    shot(sid, camera=cam(sid, "push"), actors={"goldie": A(f0, gol, blinks=[f0 + 30, L + 36]), "lizard": A(f0, [hold(f0, st("rock_sit_public_far", "lizard", "small on the rock at the log's far end"))])},
         loops=[breath("goldie", f0, f1, 2.0, 130), breath("lizard", f0, f1, 2.0, 140), saw("bg:stars", "twinkle", f0, f1, 100, "stars")] + RIVER(f0, f1))
    note(sid, L, "goldie", f"COLD. 'LEFT' (S {S(106)}): pupil {L - 10}-{L - 2}, turn_along_log latched {L}; blinks {f0 + 30}, {L + 36}")
    need(sid, "goldie roost_alone_34FR reads pupil 0-1 -> turn_along_log (latched), dy, blink; lizard rock_sit_public_far dy; bg stars, water")

def s25():
    sid = "25"; f0, f1 = fr(sid); L = B(110)
    ga, gb = st("roost_34FL_low", "goldie", "close from low; `pupil` 0-1 = her eyes lift to the rock"), st("look_up_rock", "goldie", "her head raised to the rock")
    gol = [hold(f0, ga, pupil=0.0)] + chan(sid, "goldie", "pupil", L - 10, L - 2, 0.0, 1.0, why="eyes first", kind="eyes") + swap(sid, "goldie", L, ga, gb, why="'LOOKED up'")
    beat(sid, 110, L, "goldie", "swap", "she raises her head to the rock on 'LOOKED' (eyes first 8 f, latched, no overshoot)", "beat", target=gb)
    shot(sid, camera=cam(sid, "pull"), actors={"goldie": A(f0, gol, blinks=[f0 + 18, L + 40])},
         loops=[breath("goldie", f0, f1, 2.0, 130), saw("bg:stars", "twinkle", f0, f1, 100, "stars"), saw("bg:moon", "haze", f0, f1, 150, "moon haze drifts")])
    note(sid, L, "goldie", f"QUIET. 'LOOKED' (S {S(110)} hedge): pupil {L - 10}-{L - 2}, look_up_rock latched {L}; blinks {f0 + 18}, {L + 40}")
    need(sid, "goldie roost_34FL_low reads pupil 0-1 -> look_up_rock (latched), dy, blink; bg stars, moon haze")

def s26():
    sid = "26"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"goldie": A(f0, [hold(f0, st("ots_ask", "goldie", "over her shoulder, asking (beak opens slightly with the words: `mouth`)"))], blinks=[f0 + 16], mouth=voice_mouth(f0, f1)),
         "lizard": A(f0, [hold(f0, st("rock_look_down_public", "lizard", "on the rock, looking down at her, PUBLIC"))])},
         loops=[breath("goldie", f0, f1, 2.0, 130), breath("lizard", f0, f1, 2.5, 140), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, f0, "goldie", f"QUIET. No beat. Goldie's beak moves with her question (`mouth` from the voice: mid / open every 6 f, shut in the gaps); blink {f0 + 16}")
    need(sid, "goldie ots_ask reads mouth (mid / open / shut: a small beak opening), dy, blink; lizard rock_look_down_public dy; bg stars")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = 2640
    ga, gb = st("close_34FR_up", "goldie", "close, waiting for the answer"), st("tilt_wait", "goldie", "her head tilted a little, still looking up")
    gol = [hold(f0, ga)] + swap(sid, "goldie", L, ga, gb, why="the tilt in the silence")
    beat(sid, None, L, "goldie", "swap", "she tilts her head a little in the silence, still looking up (latched, no overshoot; the Director's 2640)", "free", target=gb)
    USED.add(120)
    shot(sid, camera=cam(sid, "push", note_="'locked' for the silence: the slowest creep"), actors={"goldie": A(f0, gol, blinks=[L + 22], mouth=voice_mouth(f0, 2626))},
         loops=[breath("goldie", f0, f1, 2.0, 140), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, L, "goldie", f"QUIET. 'WENT?' (S {S(120)}) beak with the voice to 2626; tilt_wait latched {L}; no blink until after the tilt ({L + 22})")
    need(sid, "goldie close_34FR_up reads mouth -> tilt_wait (latched), dy, blink; bg stars")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = B(123)
    la, lb = st("rock_close_public", "lizard", "PUBLIC, a different night"), st("private_still", "lizard", "PRIVATE: lids at half, catchlight out, still (garland brown, belly 2)")
    liz = [hold(f0, la)] + swap(sid, "lizard", L, la, lb, why="'DID-n't': the public face is simply gone")
    beat(sid, 123, L, "lizard", "swap", "PRIVATE face latched on 'DID-n't' (no overshoot); then nothing but breathing", "beat", target=lb)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz)}, loops=[breath("lizard", f0, f1, 2.0, 140), saw("bg:stars", "twinkle", f0, f1, 120, "stars")])
    note(sid, L, "lizard", f"QUIET. 'DID-n't' (S {S(123)}, Editor {ED[123]}): private_still latched {L}; breath 2 px only; no blink, no tongue")
    need(sid, "lizard rock_close_public -> private_still (latched), dy; bg stars")

def s29():
    sid = "29"; f0, f1 = fr(sid); La = 2810; L = 2814
    s_(126)
    la, lw, lb = st("loom_jaws_open", "lizard", "looming over her, jaws open (the wind-up drawing, held from the cut)"), \
        st("anticip_jaws_wide", "lizard", "ADD: the anticipation: jaws widest, head drawn back"), st("strike_clamp", "lizard", "THE STRIKE: jaws clamped on her")
    ga, gb = st("rock_look_up", "goldie", "on the rock top looking up at him (no blink)"), st("in_jaws", "goldie", "in his jaws")
    ba, bb = st("none", "burst", "nothing"), st("feathers_blood", "burst", "the golden feather burst + flat red blood spatter on the rock, whole on the strike frame; `burst.t` 0-1 = the feathers' outward drawn paths")
    liz = [hold(f0, la)] + seq(sid, "lizard", [La, L], [la, lw, lb], why="the anticipation, then the strike on 'ATE'")
    gol = [hold(f0, ga)] + swap(sid, "goldie", L, ga, gb, why="the strike")
    bst = [hold(f0, ba, **{"burst.t": 0.0})] + swap(sid, "burst", L, ba, bb, why="the burst and the blood appear whole on the strike frame") + \
        perframe(sid, "burst", "burst.t", L, f1 - 1, lambda t: 1 - (1 - t) ** 2, why="the feathers fly out and drift on their drawn paths to the cut (out_quad)", kind="path")
    exempt(sid, "lizard", "the anticipation drawing 12 f after the cut is the Director's 2810 (4 f before the strike)")
    beat(sid, None, La, "lizard", "swap", "the anticipation: jaws widest, head back (latched, 4 f before the strike)", "free", target=lw)
    beat(sid, 126, L, "lizard", "swap", "THE STRIKE latched on 'ATE' (2 f before the vowel 2816): jaws clamped on her; no overshoot, no bump, no shake", "beat", target=lb)
    beat(sid, 126, L, "goldie", "swap", "Goldie in his jaws, the same frame", "beat", target=gb)
    beat(sid, 126, L, "burst", "swap", "the feather burst + the blood spatter, new drawings latched on the strike frame (no blend, no growing)", "beat", target=bb)
    shot(sid, camera=cam(sid, "push", note_="'locked' for the kill: the slowest creep"), actors={"lizard": A(f0, liz), "goldie": A(f0, gol), "burst": A(f0, bst)},
         loops=[saw("bg:stars", "twinkle", f0, f1, 120, "stars")])
    note(sid, L, "lizard + goldie + burst", f"QUIET (the kill). loom_jaws_open from the cut; every loop frozen before the strike (only the camera creeps); anticip_jaws_wide latched {La}; strike_clamp + in_jaws + feathers_blood latched {L} ('ATE' S {S(126)}); `burst.t` 0 -> 1 {L}-{f1 - 1}; NO bump (lead: no shake); hold to the hard cut {f1}")
    need(sid, "lizard loom_jaws_open -> ADD anticip_jaws_wide -> strike_clamp (latched, no settle); goldie rock_look_up -> in_jaws; burst none -> feathers_blood (blood whole on the strike frame) reads burst.t 0-1 for the feathers' drawn outward paths; bg stars")

def s30():
    sid = "30"; f0, f1 = fr(sid); L = 2891
    fa, fb = st("golden_fall", "feather", "her golden feather; `fall` 0-1 = its drawn path from high in the frame to the top of the pile, `sway` -1..1 = its side swing"), \
        st("none", "feather", "ADD: nothing (the feather is now part of back_pile13)")
    ra, rb = st("back_pile12_close", "rock", "the pile close, stage 12"), st("back_pile13", "rock", "stage 13: her golden feather on top")
    fea = [hold(f0, fa)] + perframe(sid, "feather", "fall", f0, L - 1, lambda t: 1 - (1 - t) ** 1.6, extra=lambda t: {"sway": math.sin(2 * math.pi * 1.25 * t) * (1 - t) ** 0.7},
                                    why="the golden feather drifts down to the pile, keyed on every frame (slowing as it lands)", kind="fall") + \
        swap(sid, "feather", L, fa, fb, why="landed: the pile drawing takes it over", kind="contact")
    rock = [hold(f0, ra)] + swap(sid, "rock", L, ra, rb, why="the feather lands on top", kind="contact")
    exempt(sid, "feather", "the feather is falling at the cut (it left the burst in 29): one fall across the opening")
    beat(sid, None, L, "rock", "swap", "her golden feather lands on top of the pile (drawn path keyed every frame, no pop); back_pile13 latched on the landing frame", "free", target=rb)
    USED.add(129)
    shot(sid, camera=cam(sid, "pull"), actors={"feather": A(f0, fea), "rock": A(f0, rock), "lizard": A(f0, [hold(f0, st("chin_edge", "lizard", "his chin and the brown garland at the top edge"))])},
         loops=[breath("lizard", f0, f1, 2.0, 140), saw("bg:water", "ripple", f0, f1, 80, "the river at the hollow's edge")])
    note(sid, f0, "feather + rock", f"COLD. `fall` 0 -> 1 (1-(1-t)^1.6) and `sway` on every frame {f0}-{L - 1}; feather none + back_pile13 latched {L}; then the hold through the lead's beat")
    need(sid, "feather golden_fall reads fall 0-1 + sway -1..1 (its drawn path, keyed every frame) -> ADD none; rock back_pile12_close -> back_pile13 (latched); lizard chin_edge dy; bg water")

# ====================================================================== THE FOREST, THE NEW BEND 31-34 (cold)
def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(132)
    la, lb = st("crawl_stride_a", "lizard", "the PRIVATE gait, belly low; `adv` 0-1 = he slides toward the lens (one drawing, no cycle); `fern` 0-1 = the fern bending over the garland"), \
        st("crawl_stride_b", "lizard", "the next stride")
    liz = [hold(f0, la, fern=0.0)] + perframe(sid, "lizard", "adv", f0, f1 - 1, lambda t: t, why="he comes toward the lens (linear slide)", kind="travel") + \
        swap(sid, "lizard", L, la, lb, why="'CRAWLED': the next stride") + chan(sid, "lizard", "fern", L, L + 12, 0.0, 1.0, why="a fern bends over the dead garland", kind="layer")
    exempt(sid, "lizard", "the slide toward the lens runs from the cut (travel, not a beat)")
    beat(sid, 132, L, "lizard", "swap", "the next stride latched on 'CRAWLED' (no overshoot); a fern bends over the dead garland (12 f)", "beat", target=lb)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, liz)},
         loops=[zloop("actor:lizard", "dy", f0, L - 1, 2.0, 30, why="the low step bob"), zloop("actor:lizard", "dy", L + 1, f1, 2.0, 30, why="the low step bob"),
                saw("bg:ferns", "sway", f0, f1, 110, "ferns sway")])
    note(sid, L, "lizard", f"COLD. `adv` 0 -> 1 linear over the shot; 'CRAWLED' (S {S(132)}): crawl_stride_b latched {L}; `fern` 0 -> 1 {L}-{L + 12}")
    need(sid, "lizard crawl_stride_a reads adv 0-1 (slide toward the lens), dy, fern 0-1 -> crawl_stride_b (latched); bg ferns")

def s32():
    sid = "32"; f0, f1 = fr(sid)
    liz = [hold(f0, st("crawl_top", "lizard", "from high, crossing the roots; `cross` 0-1 = his slide along the diagonal; `tail.swing` -1..1"), cross=0.0)] + \
        perframe(sid, "lizard", "cross", f0, f1 - 1, lambda t: t, why="he crosses the frame on the diagonal, tail last (linear)", kind="travel")
    exempt(sid, "lizard", "the crossing runs the whole shot (travel)")
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz)},
         loops=[loop("actor:lizard", "tail.swing", f0, f1, 1.0, 36, why="the tail swings (the artist may hold it on threes)"), bob("lizard", f0, f1, 2.0, 30, "the low step bob"),
                saw("bg:shaft", "dust", f0, f1, 120, "dust in the cold light shaft")])
    note(sid, f0, "lizard", "COLD. No beat: `cross` 0 -> 1 linear over the shot, tail swing 36 f, step bob 2 px")
    need(sid, "lizard crawl_top reads cross 0-1 (the diagonal slide), tail.swing, dy; bg shaft dust")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = 3150; s_(141)
    na, nb = st("peck", "newhen", "the speckled grey hen pecking"), st("admire_fluff", "newhen", "looking up at him, feathers fluffed, admiring")
    nh = [hold(f0, na)] + swap(sid, "newhen", L, na, nb, why="'NEXT': she looks up and fluffs")
    liz = [hold(f0, st("rock_sit_public_front", "lizard", "settled on the new rock, PUBLIC (the rock-sit of 8, from the front)"), tongue=0.0)] + flick(sid, 3122)
    beat(sid, 141, L, "newhen", "swap", "the new speckled grey hen looks up and fluffs, admiring, on 'NEXT' (latched, no overshoot)", "beat", target=nb)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, liz), "newhen": A(f0, nh, blinks=[f0 + 16]), "newflock": A(f0, [hold(f0, st("peck_bank", "newflock", "the new flock pecking on the bank"))])},
         loops=[breath("lizard", f0, f1, 2.5, 140), saw("actor:newhen", "peck", f0, L - 1, 30, "pecking"), breath("newhen", L + 1, f1, 2.0, 120),
                saw("actor:newflock", "peck", f0, f1, 34, "pecking")] + RIVER(f0, f1))
    note(sid, L, "newhen + lizard", f"COLD. 'NEXT' (S {S(141)} hedge, Editor {ED.get(141)}): admire_fluff latched {L} (2 f before the Editor's vowel, 3 before the hand reading); tongue flick 3122; newhen blink {f0 + 16}")
    need(sid, "lizard rock_sit_public_front dy, tongue; newhen peck (peck saw) -> admire_fluff (latched), dy, blink; newflock peck saw; bg water, reeds")

def s34():
    sid = "34"; f0, f1 = fr(sid); L = G(143); Lr = L + 36
    liz = [hold(f0, st("scan_centre", "lizard", "looking out over the river like a lifeguard; the BODY stays put; `head_yaw` -1 = the head turned left across the water (the scan_left head), +1 = right (the scan_right head), 0 = centre"), head_yaw=0.0)] + \
        chan(sid, "lizard", "head_yaw", L - 12, L, 0.0, -1.0, ease="in_out_cubic", why="the head alone scans left (12 f), eyes first", kind="scan") + \
        chan(sid, "lizard", "head_yaw", Lr - 24, Lr, -1.0, 1.0, ease="in_out_cubic", why="after a 12 f hold, the head scans across to the right (24 f)", kind="scan")
    beat(sid, 143, L, "lizard", "chan", f"G6b: the head alone scans left (`head_yaw` 0 -> -1 in_out {L - 12}-{L}; the body stays put), fully left 1 f before 'CHICK-en' (3206); no overshoot", "gag", ch="head_yaw", v=-1.0, gag="G6b")
    beat(sid, None, Lr, "lizard", "chan", f"after 12 f at the left, the head scans across to the right (`head_yaw` -1 -> 1 in_out {Lr - 24}-{Lr}); held into the breath before 'Psychologists'", "free", ch="head_yaw", v=1.0)
    USED.add(142)
    shot(sid, camera=cam(sid, "push", note_="'locked': the slow creep, the scan is the move"), actors={"lizard": A(f0, liz),
         "newhen": A(f0, [hold(f0, st("ots_look_up", "newhen", "lower left, looking up at him"))], blinks=[f0 + 30, 3262])},
         loops=[breath("lizard", f0, f1, 2.5, 140), breath("newhen", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L - 12, "lizard", f"COLD. G6b, head only (critic): `head_yaw` 0 -> -1 {L - 12}-{L} ('CHICK-en' S {S(143)}), hold 12 f, -1 -> 1 {Lr - 24}-{Lr}, hold {f1 - Lr} f to the cut. The body drawing never changes")
    need(sid, "lizard scan_centre: the BODY fixed, the head layer reads head_yaw -1..1 (draw the scan_left / scan_right heads as the extremes; rotate / swap the head layer only), dy; newhen ots_look_up dy, blink; bg water, reeds")

# ====================================================================== THE LESSON 35-43 (QUIET)
def lamp(sid, L, name, why):
    """a latched light state (0 -> 1 on L, stepped) with a 14 f glow (in_out) in linear light; it arrives and holds"""
    MOVES.append(dict(sid=sid, actor="light", ch=name, start=L, L=L, kind="light", why=why))
    return [K(SHOT[sid]["f0"], **{name: 0.0, name + "_glow": 0.0}), K(L - 1, **{name: 0.0, name + "_glow": 0.0}), K(L, ease="step", why=why, **{name: 1.0}),
            K(L + 14, ease="in_out_cubic", **{name + "_glow": 1.0})]

def s35():
    sid = "35"; f0, f1 = fr(sid); L = B(147)
    beat(sid, 147, L, "light", "lightstep", "the street lamp behind the wall comes on (latched state, warm pool eased 14 f)", "beat", ch="lamp")
    shot(sid, camera=cam(sid, "push"), light=lamp(sid, L, "lamp", "the street lamp comes on"),
         actors={"protector": A(f0, [hold(f0, st("wall_sit_34FL", "protector", "on the low wall, upper right"))], blinks=[f0 + 40]),
                 "you": A(f0, [hold(f0, st("stand_look_up_34BR", "you", "lower left, looking up at him"))], blinks=[f0 + 70])},
         loops=[breath("protector", f0, f1, 2.5, 140), breath("you", f0, f1, 2.0, 125, phase=math.pi), saw("bg:leaves", "sway", f0, f1, 140, "hedge leaves")])
    note(sid, L, "light", f"QUIET. 'NAME' (S {S(147)} hedge, Editor {ED.get(147)}): `lamp` 0 -> 1 latched {L}, `lamp_glow` 0 -> 1 in_out {L}-{L + 14}; blinks protector {f0 + 40}, you {f0 + 70}")
    need(sid, "protector wall_sit_34FL dy, blink; you stand_look_up_34BR dy, blink; st['light']['lamp'] (0/1 state), ['lamp_glow'] 0-1; bg leaves")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = G(151)
    ya, yb = st("stand_look_up_34FL", "you", "looking up at him"), st("lean_eyes_closed", "you", "eyes closed, head leaned on his arm (no blink)")
    you = [hold(f0, ya)] + swap(sid, "you", L, ya, yb, why="'BLIND-ness': she leans in")
    beat(sid, 151, L, "you", "swap", "YOU closes her eyes and leans her head on his arm on 'BLIND-ness' (latched, no overshoot)", "beat", target=yb)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_in(sid, "tag_freyd96")],
         actors={"protector": A(f0, [hold(f0, st("wall_sit_34FR", "protector", "on the wall, from the lamp's side"))], blinks=[f0 + 20, L + 30]), "you": A(f0, you, blinks=[f0 + 18]),
                 "shadow": A(f0, [hold(f0, st("lizard_shadow_wall", "shadow", "his shadow on the wall: the lizard's silhouette, perfectly still"))])},
         loops=[breath("protector", f0, f1, 2.5, 140), breath("you", f0, f1, 2.0, 125), saw("bg:leaves", "sway", f0, f1, 140, "hedge leaves in the lamp light")])
    note(sid, L, "you", f"QUIET. Tag 'Freyd, 1996' slides in {f0}-{f0 + 10}; 'BLIND-ness' (S {S(151)}, Editor {ED[151]}): lean_eyes_closed latched {L}; the shadow never moves; blinks you {f0 + 18}, protector {f0 + 20}, {L + 30}")
    need(sid, "protector wall_sit_34FR dy, blink; you stand_look_up_34FL -> lean_eyes_closed (latched), dy, blink; shadow lizard_shadow_wall STILL; tag via shotutil.tag; bg leaves")

def s37():
    sid = "37"; f0, f1 = fr(sid)
    pr = [hold(f0, st("walk_34FL", "protector", "walking (one drawing sliding; `walk` 0-1 = along the pavement, no cycle)"), walk=0.0)] + \
        perframe(sid, "protector", "walk", f0, f1 - 1, lambda t: t, why="the pair slides along the far pavement (linear)", kind="travel")
    yo = [hold(f0, st("walk_hold_sleeve_34FL", "you", "walking, holding his sleeve"), walk=0.0)] + \
        perframe(sid, "you", "walk", f0, f1 - 1, lambda t: t, why="with him (the same slide)", kind="travel")
    exempt(sid, "protector", "travel"); exempt(sid, "you", "travel")
    shot(sid, camera=cam(sid, "push"), overlays=[tag_in(sid, "tag_freyd13")], actors={"protector": A(f0, pr), "you": A(f0, yo, blinks=[f0 + 30])},
         loops=[bob("protector", f0, f1, 2.5, 34, "step bob (17 f a step)"), bob("you", f0, f1, 2.0, 30, "step bob (15 f a step)"),
                saw("bg:rain", "fall", f0, f1, 20, "rain streaks"), saw("bg:puddles", "shimmer", f0, f1, 60, "wet street shimmer")])
    note(sid, f0, "pair", f"QUIET. No beat. Tag 'Freyd & Birrell, 2013' slides in {f0}-{f0 + 10}; the pair slides along (`walk` 0 -> 1 linear, one drawing each, step bobs; no walk cycle); you blink {f0 + 30}")
    need(sid, "protector walk_34FL and you walk_hold_sleeve_34FL read walk 0-1 (slide along the pavement) + dy bob, blink; tag; bg rain, puddles")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = B(160)
    ya, yb = st("under_umbrella", "you", "under his umbrella"), st("tuck_smile", "you", "tucked closer under it, smiling up")
    you = [hold(f0, ya)] + swap(sid, "you", L, ya, yb, why="'SAFE'")
    beat(sid, 160, L, "you", "swap", "she tucks closer under the umbrella, smiling up, on 'SAFE' (latched, no overshoot)", "beat", target=yb)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_carry(sid, "tag_freyd13")],
         actors={"protector": A(f0, [hold(f0, st("umbrella_hold", "protector", "holding the umbrella over her"))], blinks=[f0 + 22]), "you": A(f0, you, blinks=[L + 20])},
         loops=[breath("protector", f0, f1, 2.5, 140), breath("you", f0, f1, 2.0, 125), saw("bg:rain", "fall", f0, f1, 20, "rain"), saw("bg:drops", "bounce", f0, f1, 16, "drops bounce off the umbrella")])
    note(sid, L, "you", f"QUIET. 'SAFE' (S {S(160)}): tuck_smile latched {L}; blinks protector {f0 + 22}, you {L + 20}")
    need(sid, "protector umbrella_hold dy, blink; you under_umbrella -> tuck_smile (latched), dy, blink; tag carried; bg rain, drops")

def s39():
    sid = "39"; f0, f1 = fr(sid); L = B(164)
    sa, sb = st("none", "shadow", "nothing on the wall"), st("tail_on_wall", "shadow", "the lizard shadow's tail; `tail.x` 0 = its tip just in at the left edge, 1 = gone off the right")
    sh = [hold(f0, sa, **{"tail.x": 0.0})] + swap(sid, "shadow", L, sa, sb, why="'SEE': the tail enters") + chan(sid, "shadow", "tail.x", L, L + 30, 0.0, 1.0, why="the tail slides past behind her (30 f in_out)", kind="slide")
    beat(sid, 164, L, "shadow", "swap", "the lizard shadow's tail enters the lit wall behind her on 'SEE' and slides past (30 f in_out); she does not turn", "beat", target=sb)
    shot(sid, camera=cam(sid, "push"), overlays=[tag_carry(sid, "tag_freyd13")], actors={"you": A(f0, [hold(f0, st("umbrella_close_34FR", "you", "under the umbrella, looking up at his face"))], blinks=[f0 + 20]),
         "shadow": A(f0, sh)}, loops=[breath("you", f0, f1, 2.0, 125), saw("bg:rain", "fall", f0, f1, 20, "rain"), saw("bg:wall", "shimmer", f0, f1, 60, "wet wall shimmer")])
    note(sid, L, "shadow", f"QUIET. 'SEE' (S {S(164)}): tail_on_wall latched {L} with `tail.x` 0 (tip at the edge), 0 -> 1 in_out {L}-{L + 30}; you blink {f0 + 20} (not during the tail)")
    need(sid, "you umbrella_close_34FR dy, blink; shadow none -> tail_on_wall (latched) reads tail.x 0-1; tag carried; bg rain, wall")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = B(169)
    sa, sb = st("lizard_shadow_ground", "shadow", "his long shadow on the wet pavement is the lizard"), st("lizard_shadow_lower", "shadow", "its head lowered over her shadow (no jaws)")
    sh = [hold(f0, sa)] + swap(sid, "shadow", L, sa, sb, why="'HURT-ing'")
    beat(sid, 169, L, "shadow", "swap", "the lizard shadow's head lowers over her shadow on 'HURT-ing' (latched, no overshoot)", "beat", target=sb)
    shot(sid, camera=cam(sid, "push"), overlays=[tag_carry(sid, "tag_freyd13")],
         actors={"protector": A(f0, [hold(f0, st("umbrella_high_view", "protector", "the pair from high"))]), "you": A(f0, [hold(f0, st("umbrella_high_view", "you", "the pair from high"))]), "shadow": A(f0, sh)},
         loops=[breath("protector", f0, f1, 2.0, 140), breath("you", f0, f1, 2.0, 125, phase=math.pi), saw("bg:rain", "fall", f0, f1, 20, "rain"), saw("bg:puddles", "ripple", f0, f1, 40, "rain rings in the puddles")])
    note(sid, L, "shadow", f"QUIET. 'HURT-ing' (S {S(169)}: h 3806-3814; Editor 3805 = the word start): lizard_shadow_lower latched {L}; the tag fades out 3849-3859 (shotutil.tag)")
    need(sid, "protector, you umbrella_high_view dy; shadow lizard_shadow_ground -> lizard_shadow_lower (latched); tag fades from 3849; bg rain, puddles")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = B(174)
    sa, sb = st("none", "shadow", "no shadow"), st("lizard_shadow_curtain", "shadow", "the lizard's shadow on the curtain beside her")
    sh = [hold(f0, sa)] + swap(sid, "shadow", L, sa, sb, why="'HOMES': the lamp inside comes on and throws it")
    beat(sid, 174, L, "shadow", "swap", "the lamp inside comes on and the lizard's shadow lands on the curtain on 'HOMES' (latched light state + shadow drawing, glow 14 f)", "beat", target=sb)
    shot(sid, camera=cam(sid, "push"), overlays=[tag_in(sid, "tag_smith14")], light=lamp(sid, L, "lamp", "the lamp inside comes on"),
         actors={"you": A(f0, [hold(f0, st("window_34FL", "you", "at the window, face at the glass, looking up"))], blinks=[f0 + 16]), "shadow": A(f0, sh)},
         loops=[breath("you", f0, f1, 2.0, 125), saw("bg:curtain", "sway", f0, f1, 150, "the curtain stirs"), saw("bg:street", "shimmer", f0, f1, 60, "wet street shimmer")])
    note(sid, L, "light + shadow", f"QUIET. Tag 'Smith & Freyd, 2014' slides in 3909-3919; 'HOMES' (S {S(174)}: h 3909-3918): `lamp` latched {L}, `lamp_glow` {L}-{L + 14}, lizard_shadow_curtain latched {L}; you blink {f0 + 16}")
    need(sid, "you window_34FL dy, blink; shadow none -> lizard_shadow_curtain (latched); st['light']['lamp'], ['lamp_glow']; tag; bg curtain, street")

def s42():
    sid = "42"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_carry(sid, "tag_smith14")],
         actors={"you": A(f0, [hold(f0, st("desk_look_up_34FR", "you", "at the desk, looking up (through the clear strip)"))], blinks=[f0 + 24]),
                 "shadow": A(f0, [hold(f0, st("lizard_shadow_frosted", "shadow", "the lizard's shadow on the frosted glass"))])},
         loops=[breath("you", f0, f1, 2.0, 125), saw("bg:lanyard", "sway", f0, f1, 90, "the blank lanyard sways on the handle"), saw("bg:light", "flicker", f0, f1, 240, "the corridor strip light's slow hum (no flicker)")])
    note(sid, f0, "you", f"QUIET. No beat (1.15 s): a slow pull; the lanyard sways; you blink {f0 + 24}")
    need(sid, "you desk_look_up_34FR dy, blink; shadow lizard_shadow_frosted static; tag carried; bg lanyard, light")

def s43():
    sid = "43"; f0, f1 = fr(sid); L = B(180)
    sa, sb = st("none", "shadow", "no shadow"), st("lizard_shadow_building", "shadow", "the lizard's shadow stretched up the columns")
    sh = [hold(f0, sa)] + swap(sid, "shadow", L, sa, sb, why="'COUN-tries': the floodlights throw it")
    beat(sid, 180, L, "shadow", "swap", "the floodlights below come on and the lizard's shadow stretches up the columns on 'COUN-tries' (latched light state + shadow, glow 14 f)", "beat", target=sb)
    shot(sid, camera=cam(sid, "push"), light=lamp(sid, L, "flood", "the floodlights come on"),
         actors={"crowd": A(f0, [hold(f0, st("steps_look_up", "crowd", "small ball-head people on the steps looking up"))]), "shadow": A(f0, sh)},
         loops=[breath("crowd", f0, f1, 2.0, 120), saw("bg:sky", "drift", f0, f1, 200, "dusk clouds"), saw("bg:birds", "drift", f0, f1, 160, "far birds over the roof")])
    note(sid, L, "light + shadow", f"QUIET. 'COUN-tries' (S {S(180)}: k burst 4070; Editor 4069 = the word start): `flood` latched {L}, `flood_glow` {L}-{L + 14}, lizard_shadow_building latched {L}")
    need(sid, "crowd steps_look_up dy; shadow none -> lizard_shadow_building (latched); st['light']['flood'], ['flood_glow']; bg sky, birds")

# ====================================================================== THE NEW ROCK 44-55 (QUIET)
def s44():
    sid = "44"; f0, f1 = fr(sid); L = B(185)
    liz = [hold(f0, st("rock_lie_public_34FR", "lizard", "lying still on the new rock, PUBLIC, a fresh daisy chain; `membrane` 0-1 = the slow nictitating-membrane sweep (1 = what 'still_blink' shows)"), membrane=0.0)] + \
        membrane(sid, "lizard", L, why="'FIGHT': one slow membrane sweep, nothing else moves")
    beat(sid, 185, L, "lizard", "chan", "one slow blink on 'FIGHT': the nictitating membrane sweeps across the eye (6 f in, 3 held, 8 f out); nothing else moves", "beat", ch="membrane", v=1.0)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz), "newflock": A(f0, [hold(f0, st("peck_round_rock", "newflock", "the new flock pecking close round the rock, unafraid"))])},
         loops=[breath("lizard", f0, f1, 2.0, 145), saw("actor:newflock", "peck", f0, f1, 32, "pecking round the rock")] + RIVER(f0, f1))
    note(sid, L, "lizard", f"QUIET. 'FIGHT' (S {S(185)}, Editor {ED[185]}): `membrane` 0 -> 1 {L - 6}-{L}, held to {L + 3}, 0 by {L + 11} (the Director's still_blink drawing = membrane 1: use either, but sweep it)")
    need(sid, "lizard rock_lie_public_34FR reads membrane 0-1 (the pale lid sliding across the eye from the front corner), dy; newflock peck saw; bg water, reeds")

def s45():
    sid = "45"; f0, f1 = fr(sid); L = B(192)
    na, nb = st("ring_roost", "newflock", "the new flock settling to roost round the rock's foot"), st("ring_roost_tuck", "newflock", "one hen tucked in against his tail, asleep")
    nf = [hold(f0, na)] + swap(sid, "newflock", L, na, nb, why="'be-LIEVE'")
    beat(sid, 192, L, "newflock", "swap", "one hen tucks in against his tail to sleep on 'be-LIEVE' (latched, no overshoot)", "beat", target=nb)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, [hold(f0, st("rock_lie_top_view", "lizard", "on the rock from high"))]), "newflock": A(f0, nf)},
         loops=[breath("lizard", f0, f1, 2.0, 145), loop("actor:newflock", "dy", f0, f1, 2.0, 120, why="the roosting ring breathes")] + RIVER(f0, f1))
    note(sid, L, "newflock", f"QUIET. 'be-LIEVE' (S {S(192)} hedge): ring_roost_tuck latched {L}")
    need(sid, "lizard rock_lie_top_view dy; newflock ring_roost -> ring_roost_tuck (latched), dy; bg water, reeds")

def s46():
    sid = "46"; f0, f1 = fr(sid)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, [hold(f0, st("rock_sit_public_low", "lizard", "sitting up chin high against the moon, a guardian"))]),
         "newflock": A(f0, [hold(f0, st("asleep_heap", "newflock", "asleep round his feet (no blink)"))])},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newflock", f0, f1, 2.0, 130), saw("bg:moon", "haze", f0, f1, 150, "moon haze drifts"), saw("bg:stars", "twinkle", f0, f1, 100, "stars")])
    note(sid, f0, "lizard", "QUIET. No beat: stillness, breathing, a slow push; no tongue, no membrane")
    need(sid, "lizard rock_sit_public_low dy; newflock asleep_heap dy; bg moon, stars")

def s47():
    sid = "47"; f0, f1 = fr(sid); L = B(200)
    ra, rb = st("back_newpile0", "newrock", "the new hollow empty; `feather.fall` 0-1 = a red-brown feather drifting down into it, `feather.sway`"), st("back_newpile1", "newrock", "the first feather in the new hollow")
    nr = [hold(f0, ra, **{"feather.fall": 0.0})] + perframe(sid, "newrock", "feather.fall", L - 20, L - 1, lambda t: 1 - (1 - t) ** 1.5,
                                                             extra=lambda t: {"feather.sway": math.sin(2 * math.pi * 1.0 * t) * (1 - t)}, why="the feather drifts down into the new hollow (keyed every frame)", kind="fall") + \
        swap(sid, "newrock", L, ra, rb, why="'SAFE-ty': it settles: the first of a new pile", kind="contact")
    beat(sid, 200, L, "newrock", "swap", "a red-brown feather drifts down (20 f path) and settles in the new hollow on 'SAFE-ty' (latched pile 1)", "beat", target=rb)
    shot(sid, camera=cam(sid, "push", note_="NR_CAM creeps in from 1.0"), overlays=[tag_in(sid, "tag_stark07")],
         actors={"lizard": A(f0, [hold(f0, st("rock_sit_public", "lizard", "on the new rock, three-quarter back, head in profile"))]),
                 "newflock": A(f0, [hold(f0, st("behind_asleep", "newflock", "asleep behind (no blink)"))]), "newrock": A(f0, nr)},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newflock", f0, f1, 2.0, 130)] + RIVER(f0, f1))
    note(sid, L, "newrock", f"QUIET. Tag 'Stark, 2007' slides in {f0}-{f0 + 10}; 'SAFE-ty' (S {S(200)}, Editor {ED[200]}): `feather.fall` {L - 20}-{L - 1}, back_newpile1 latched {L}")
    need(sid, "lizard rock_sit_public dy; newflock behind_asleep dy; newrock back_newpile0 reads feather.fall 0-1 + feather.sway -> back_newpile1 (latched); tag; bg water, reeds")

def s48():
    sid = "48"; f0, f1 = fr(sid); L = B(202)
    ga, gs, gb = st("ajar", "gate", "the woven gate ajar"), st("swinging", "gate", "ADD: the gate half shut, swinging"), st("shut", "gate", "shut, the latch dropped")
    gt = [hold(f0, ga)] + seq(sid, "gate", [L - 4, L], [ga, gs, gb], why="'FREE-dom': the gate swings shut on its own")
    exempt(sid, "gate", "'FREE-dom' (4567) is 21 f after the cut 4546: the swing starts 4 f before it")
    beat(sid, 202, L, "gate", "swap", "the gate swings shut on its own and the latch drops on 'FREE-dom' (swinging 4 f before, shut on the beat; latched, no bounce)", "beat", target=gb)
    shot(sid, camera=cam(sid, "push"), overlays=[tag_carry(sid, "tag_stark07")],
         actors={"gate": A(f0, gt), "newhen": A(f0, [hold(f0, st("gate_peek", "newhen", "her face through a gap in the weave"))], blinks=[f0 + 16])},
         loops=[breath("newhen", f0, f1, 2.0, 120), saw("bg:bamboo", "sway", f0, f1, 120, "bamboo leaves")])
    note(sid, L, "gate", f"QUIET. 'FREE-dom' (S {S(202)}, Editor {ED[202]}): swinging {L - 4}, shut {L} (latched); newhen blink {f0 + 16}")
    need(sid, "gate ajar -> ADD swinging -> shut (latched); newhen gate_peek dy, blink; tag carried; bg bamboo")

def s49():
    sid = "49"; f0, f1 = fr(sid); L1 = G(204) - 14; L = G(204)
    ra, rm, rb = st("clear", "reflection", "her reflection clear in the still water"), st("broken", "reflection", "ADD: ripples break the reflection"), st("gone", "reflection", "the water holds no hen")
    rf = [hold(f0, ra)] + seq(sid, "reflection", [L1, L], [ra, rm, rb], why="'SELF-WORTH': two latched water states")
    beat(sid, 204, L, "reflection", "swap", "ripples break the reflection on 'SELF' (4620) and on 'WORTH' it is gone while she still drinks (two latched water states, no fade)", "beat", target=rb)
    shot(sid, camera=cam(sid, "pull"), overlays=[tag_carry(sid, "tag_stark07")],
         actors={"newhen2": A(f0, [hold(f0, st("drink_profile", "newhen2", "drinking in profile; `drink` -1..1 = the beak dip"))], blinks=[f0 + 18]), "reflection": A(f0, rf)},
         loops=[loop("actor:newhen2", "drink", f0, f1, 1.0, 36, why="she keeps drinking (beak dip 18 f)"), saw("bg:water", "ripple", f0, f1, 60, "slow ripples")])
    note(sid, L1, "reflection", f"QUIET. 'SELF' (e 4621): broken latched {L1}; 'WORTH' (S {S(204)}, Editor {ED[204]}): gone latched {L}; the hen drinks on; blink {f0 + 18}")
    need(sid, "newhen2 drink_profile reads drink, blink; reflection clear -> ADD broken -> gone (latched, never faded); tag carried; bg water")

def s50():
    sid = "50"; f0, f1 = fr(sid); L = B(207)
    la, lb = st("rock_sit_public_eyes_half", "lizard", "on the new rock, eyes half"), st("eye_slide_flock", "lizard", "the eye open; `pupil` 0-1 = it slides across the flock")
    liz = [hold(f0, la, pupil=0.0)] + swap(sid, "lizard", L, la, lb, why="'LOOKS': his eye opens") + chan(sid, "lizard", "pupil", L, L + 10, 0.0, 1.0, why="and slides across the flock (10 f in_out)", kind="eyes")
    beat(sid, 207, L, "lizard", "swap", "his eye opens on 'LOOKS' (latched) and slides across the flock (10 f in_out); nobody looks back", "beat", target=lb)
    shot(sid, camera=cam(sid, "push", note_="NR_CAM creeps in from 1.0"),
         actors={"lizard": A(f0, liz), "newflock": A(f0, [hold(f0, st("log_facing_river", "newflock", "on the log, all facing the river and the lens"))]),
                 "newrock": A(f0, [hold(f0, st("back_newpile2", "newrock", "new pile 2"))])},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newflock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "lizard", f"QUIET. 'LOOKS' (S {S(207)} hedge): eye_slide_flock latched {L}, `pupil` 0 -> 1 {L}-{L + 10}")
    need(sid, "lizard rock_sit_public_eyes_half -> eye_slide_flock (latched) reads pupil 0-1, dy; newflock log_facing_river dy; newrock back_newpile2; bg water, reeds")

def s51():
    sid = "51"; f0, f1 = fr(sid); L = B(212)
    na, nb = st("startle", "newhen", "startled by the splash (no blink)"), st("run_right", "newhen", "running toward the rock; `run` 0-1 = her slide off frame right")
    nh = [hold(f0, na, run=0.0)] + swap(sid, "newhen", L, na, nb, why="'RUN'") + chan(sid, "newhen", "run", L, L + 30, 0.0, 1.0, ease="in_cubic", why="she runs off frame right (30 f ease-in)", kind="slide")
    sp = [hold(f0, st("fish_jump", "splash", "the fish's jump; `jump` 0-1 = its arc out and back into the water"), jump=0.0)] + \
        perframe(sid, "splash", "jump", f0, f0 + 16, lambda t: t, why="the fish's arc, from the cut (the cause of the startle)", kind="path")
    exempt(sid, "splash", "the fish is mid-jump at the cut: the cause of her startle")
    beat(sid, 212, L, "newhen", "swap", "she runs toward the rock on 'RUN' (latched run drawing, then an ease-in slide off frame right)", "beat", target=nb)
    shot(sid, camera=cam(sid, "push"), actors={"newhen": A(f0, nh), "splash": A(f0, sp)},
         loops=[saw("actor:splash", "rings", f0 + 16, f1, 30, "the rings spread after the fish"), bob("newhen", L + 1, f1, 3.0, 10, "the run bob")] + RIVER(f0, f1))
    note(sid, L, "newhen", f"QUIET. Fish `jump` 0 -> 1 {f0}-{f0 + 16}; 'RUN' (S {S(212)} hedge): run_right latched {L}, `run` 0 -> 1 in_cubic {L}-{L + 30}")
    need(sid, "newhen startle -> run_right (latched) reads run 0-1, dy; splash fish_jump reads jump 0-1 (the arc), rings saw; bg water, reeds")

def s52():
    sid = "52"; f0, f1 = fr(sid); L = B(216)
    la, lb = st("rock_foot_close_public", "lizard", "close at the rock's foot"), st("chin_up_over_hen", "lizard", "his head lifted over her, chin up, kindly")
    liz = [hold(f0, la)] + swap(sid, "lizard", L, la, lb, why="'HELP'")
    beat(sid, 216, L, "lizard", "swap", "he lifts his head over her, chin up, on 'HELP' (latched, no overshoot)", "beat", target=lb)
    shot(sid, camera=cam(sid, "pull"), actors={"lizard": A(f0, liz), "newhen": A(f0, [hold(f0, st("tucked_under_chin", "newhen", "tucked in under his chin"))], blinks=[f0 + 20])},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newhen", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "lizard", f"QUIET. 'HELP' (S {S(216)}): chin_up_over_hen latched {L}; newhen blink {f0 + 20}")
    need(sid, "lizard rock_foot_close_public -> chin_up_over_hen (latched), dy; newhen tucked_under_chin dy, blink; bg water, reeds")

def s53():
    sid = "53"; f0, f1 = fr(sid); L = B(220)
    la, lb = st("rock_sit_public_front", "lizard", "on the new rock behind the flock"), st("rock_sit_public_chin_high", "lizard", "chin high")
    liz = [hold(f0, la)] + swap(sid, "lizard", L, la, lb, why="'LOOKED'")
    beat(sid, 220, L, "lizard", "swap", "he raises his head on the rock, chin high, on 'LOOKED' (latched, no overshoot)", "beat", target=lb)
    shot(sid, camera=cam(sid, "push"), actors={"lizard": A(f0, liz), "newflock": A(f0, [hold(f0, st("front_facing_river", "newflock", "in front on the sand, facing the river and the lens, backs to the rock"))])},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newflock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "lizard", f"QUIET. 'LOOKED' (S {S(220)}: l 4995-5000; the Director's 4994 = the word start): rock_sit_public_chin_high latched {L}")
    need(sid, "lizard rock_sit_public_front -> rock_sit_public_chin_high (latched), dy; newflock front_facing_river dy; bg water, reeds")

def s54():
    sid = "54"; f0, f1 = fr(sid); L = B(227); fs = f1 - 31
    cx, cy = 540, 700; n = f1 - 1 - f0; r = DRIFT_PX / mean_dist(cx, cy)
    keys = [dict(f=f, ease="linear", scale=round(1.0 + r * (f - f0) + 0.08 * ioc((f - f0) / (fs - f0)), 6), cx=cx, cy=cy) for f in range(f0, f1)]
    keys[0].pop("ease")
    beat(sid, 227, L, "light", "lightstep", "the first cold light catches the pile's feather edges on 'ROCK' (latched state, glint eased 14 f)", "beat", ch="glint")
    shot(sid, camera=cam(sid, keys=keys, note_=f"the payoff push: +0.08 in_out {f0}-{fs} (still 30 f before the cut) on top of a linear creep"), light=lamp(sid, L, "glint", "the cold light catches the pile"),
         actors={"lizard": A(f0, [hold(f0, st("rock_sit_public_look_down", "lizard", "on the rock, looking down"))]),
                 "newflock": A(f0, [hold(f0, st("heads_bottom_edge", "newflock", "the hens' heads at the bottom edge"))]),
                 "newrock": A(f0, [hold(f0, st("front_newpile3", "newrock", "the new pile in the hollow, stage 3"))])},
         loops=[breath("lizard", f0, f1, 2.5, 145), breath("newflock", f0, f1, 2.0, 120)] + RIVER(f0, f1))
    note(sid, L, "camera + light", f"QUIET. The payoff push 1.00 -> about {round(1 + r * n + 0.08, 3)} (an in_out +0.08 that settles at {fs}, 30 f before the cut, on a linear creep that never stops); 'ROCK' (S {S(227)}, Editor {ED[227]}): `glint` latched {L}, `glint_glow` {L}-{L + 14}")
    need(sid, "lizard rock_sit_public_look_down dy; newflock heads_bottom_edge dy; newrock front_newpile3; st['light']['glint'], ['glint_glow']; camera keyed every frame; bg water, reeds")

def s55():
    sid = "55"; f0, f1 = fr(sid); Le = G(229); Lw = G(230)
    la, le = st("close_34FL_look_flock", "lizard", "close three-quarter, looking at the flock off left; `eye.look` 0-1 = the eyes slide from the flock to the lens"), st("eyes_to_lens", "lizard", "the head still, the eyes on the lens")
    turns = [st(f"turn_{k}", "lizard", f"ADD: the head turning to the lens, drawing {k} of 4 (the eyes stay on the lens)") for k in (1, 2, 3, 4)]
    lb = st("look_at_lens", "lizard", "FRONT: both eyes, pupils centred ON the lens (looking into the camera), the public smile not quite forming")
    FT = [Le + 2, Le + 4, Le + 7, Le + 10, Lw]; YAW = [0.2, 0.4, 0.6, 0.8, 1.0]
    liz = [hold(f0, la, **{"eye.look": 0.0, "head_yaw": 0.0})] + chan(sid, "lizard", "eye.look", Le - 10, Le, 0.0, 1.0, why="his eyes slide to the lens, slowly (10 f in_out)", kind="eyes") + \
        swap(sid, "lizard", Le, la, le, why="'YOU': the eyes on the lens") + seq(sid, "lizard", FT, [le] + turns + [lb], why="'WILL': the head turns, slowing into the look", kind="turn") + \
        [K(f, ease="step", head_yaw=y) for f, y in zip(FT, YAW)] + [K(Lw, **{"eye.look": 1.0})]
    beat(sid, 229, Le, "lizard", "swap", "his eyes slide slowly to the lens (`eye.look` 10 f in_out) and rest there 1 f before 'YOU' (5193); the head still", "beat", target=le)
    beat(sid, 230, Lw, "lizard", "swap", "the head turn lands FRONT 1 f before 'WILL' (5207): `head_yaw` 0.2-0.4-0.6-0.8-1.0 with the 4 turn drawings spaced 2-2-3-3-4 f (slowing); `eye.look` 1 = pupils centred on the lens, both eyes; then held: no blink, no tongue, breath and drift only", "beat", target=lb)
    shot(sid, camera=cam(sid, "push", note_="the slow creep toward his eyes"), actors={"lizard": A(f0, liz)}, loops=[breath("lizard", f0, f1, 2.0, 140)])
    note(sid, Le, "lizard", f"QUIET. 'YOU' (S {S(229)}): `eye.look` {Le - 10}-{Le}, eyes_to_lens latched {Le}; 'WILL' (S {S(230)}): turn_1 {FT[0]}, turn_2 {FT[1]}, turn_3 {FT[2]}, turn_4 {FT[3]}, look_at_lens {FT[4]} with `head_yaw` stepped 0.2/0.4/0.6/0.8/1.0 on the same frames and `eye.look` 1 held: a FRONT drawing, both eyes, pupils on the lens (critic M3); held {f1 - Lw} f to the card: breath and the camera creep only")
    need(sid, "lizard close_34FL_look_flock reads eye.look 0-1 (pupils from the flock to the lens) -> eyes_to_lens -> ADD turn_1..turn_4 -> look_at_lens (latched; FRONT, both eyes, pupils centred on the lens); head_yaw 0-1 (1 = full front) and eye.look 1 held to the card; dy")

FUNCS = [globals()["s%d" % k] for k in range(1, 56)]
for fn in FUNCS: fn()

# ---------------------------------------------------------------- LIFE PASS (critic v1: 64.6% still frames, breath invisible at phone size)
# 1) every dy loop (breath, bobs) at least 5 px, at most 8 px at 1080 wide (rescue bob identical in 2/19-21 since all get the same factor);
# 2) the lizard's tail sways on every lizard drawing (`tail.swing` -1..1, 150 f); groups shuffle (`shuffle` saw, 90 f);
# 3) no stretch over 60 f in any shot without an event: a tongue flick (lizard), a 3 f blink (hens, people), or a group shuffle pulse.
NO_TONGUE = {"surface_jaws_34FL", "heave_up_34FL", "rescue_pose", "setdown_hold_34FR_high", "loom_jaws_open", "anticip_jaws_wide", "strike_clamp", "chin_edge",
             "rock_bask_eyes_shut", "rock_bask_eyes_shut_far", "bask_tail_sweep", "edge_head_eyes_shut", "private_tongue_out", "private_tongue_fork", "private_tongue_flick",
             "tongue_flick_feather", "tongue_fork_in", "rock_crowned_bliss", "profile_eye_side", "profile_curl", "lifted_start", "crowd_surf"}
NOBLINK_L = {"hang_flap_wet", "awed_turned", "glare_frog", "eyes_round", "sink", "corner_asleep", "speckled_asleep", "log_row_asleep", "lean_eyes_closed", "asleep_heap",
             "behind_asleep", "hang_wet_dazed", "startle", "run_right", "whip_to_river", "rock_look_up", "in_jaws", "ring_roost_tuck", "cheer_120", "cheer_80", "cheer_25",
             "hoist_four_wobble", "hoist", "rush_in", "one_eye_open", "gone", "pecking_200", "front_row_soft", "front_rows_awed", "watch_120", "watch_80", "watch_25",
             "log_row_wake_gap", "yard_120_gaps", "yard_120_gaps_high", "yard_turning", "ots_four_to_rock", "edge_search_150", "glare_frog", "log_row_facing", "log_row_facing_gap",
             "log_row_settle", "log_row_look_left", "log_row_handful", "log_row_12", "log_row_4", "log_row_2", "peck_bank", "peck_round_rock", "ring_roost", "log_facing_river",
             "front_facing_river", "heads_bottom_edge", "steps_look_up", "umbrella_high_view", "cheer"}
GROUPS = {"crowd", "flock", "newflock"}
NOLIFE = {"shadow", "rock", "newrock", "night", "burst", "feather", "splash", "gate", "reflection", "snout", "frog"}
LIFE_ADDED = []
for sid, sh in shots.items():
    for L_ in sh.get("loops", []):
        if L_["channel"] == "dy" and L_["amp"] > 0: L_["amp"] = round(min(8.0, max(5.0, L_["amp"] * 2.4)), 2)
    f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]
    if sid == "29": continue                        # the kill: every loop frozen before the strike, by design
    for aid in sh["actors"]:
        if aid == "lizard" and not any(L_["target"] == "actor:lizard" and L_["channel"] == "tail.swing" for L_ in sh["loops"]):
            sh["loops"].append(loop("actor:lizard", "tail.swing", f0, f1, 1.0, 150, phase=1.1 * int(sid), why="the lizard's slow tail sway (idle life)"))
        if aid in GROUPS: sh["loops"].append(saw("actor:" + aid, "shuffle", f0, f1, 90, "the group shuffles: heads bob, a wing fluffs (idle life)"))
def drawing_at(sid, aid, f):
    d = shots[sid]["actors"][aid]["keys"][0].get("drawing")
    for t_ in sorted([c for c in CHANGES if c["sid"] == sid and c["actor"] == aid], key=lambda c: c["L"]):
        if t_["L"] <= f: d = t_["b"]
    return d
def events(sid):
    ev = {SHOT[sid]["f0"], SHOT[sid]["f1"]}
    ev |= {c["L"] for c in CHANGES if c["sid"] == sid}
    for m in MOVES:
        if m["sid"] == sid and m.get("kind") != "travel": ev |= set(range(m["start"], m.get("end", m["L"]) + 1, 1))
    for aid, A_ in shots[sid]["actors"].items(): ev |= {b_["f"] for b_ in A_.get("blinks", [])}
    return sorted(ev)
def busy(sid, aid, f):
    return any(m["sid"] == sid and m["actor"] == aid and m.get("kind") != "travel" and m["start"] - 4 <= f <= m.get("end", m["L"]) + 4 for m in MOVES + CHANGES) or \
        any(abs(b_["f"] - f) < 20 for b_ in shots[sid]["actors"][aid].get("blinks", []))
for sid in ORDER:
    if sid not in shots or sid in ("29",): continue
    hold_end = 5206 if sid == "55" else None
    for _ in range(12):
        ev = events(sid); gaps = [(a_, b_) for a_, b_ in zip(ev, ev[1:]) if b_ - a_ > 60 and not (hold_end and a_ >= hold_end)]
        if not gaps: break
        a_, b_ = max(gaps, key=lambda g: g[1] - g[0]); f = (a_ + b_) // 2; done = False
        acts = shots[sid]["actors"]
        if "lizard" in acts and drawing_at(sid, "lizard", f) not in NO_TONGUE and not busy(sid, "lizard", f) and sid != "55":
            ks = acts["lizard"]["keys"]; ks[0].setdefault("tongue", 0.0)
            ks += flick(sid, f - 3, why="idle tongue flick (life pass)"); ks.sort(key=lambda k: k["f"]); LIFE_ADDED.append((sid, "lizard", "tongue flick", f - 3)); done = True
        if not done:
            for aid in acts:
                if aid in ("lizard",) or aid in GROUPS or aid in NOLIFE: continue
                if drawing_at(sid, aid, f) in NOBLINK_L or busy(sid, aid, f): continue
                acts[aid].setdefault("blinks", []).append(dict(f=int(f), frames=3, half=False)); acts[aid]["blinks"].sort(key=lambda b: b["f"])
                LIFE_ADDED.append((sid, aid, "blink", f)); done = True; break
        if not done:
            g = next((x for x in acts if x in GROUPS), None) or next((x for x in acts if x not in NOLIFE and x != "lizard"), None) or next(iter(acts))
            ch = "pulse"
            acts[g]["keys"][0].setdefault(ch, 0.0)
            acts[g]["keys"] += [K(f - 8, **{ch: 0.0}), K(f, ease="in_out_cubic", why="idle pulse: a head bob / fluff / settle (life pass)", **{ch: 1.0}), K(f + 10, ease="in_out_cubic", **{ch: 0.0})]
            acts[g]["keys"].sort(key=lambda k: k["f"])
            MOVES.append(dict(sid=sid, actor=g, ch=ch, start=f - 8, L=f, end=f + 10, kind="idle", why="idle pulse (life pass)")); LIFE_ADDED.append((sid, g, "pulse", f))

for b in BEATS:
    shots[b["sid"]].setdefault("marks", []).append({k: v for k, v in dict(f=b["L"], actor=b["actor"], to=b["target"], ch=b["ch"], word=WORDS[b["word"]]["w"] if b["word"] else None,
                                                                            S=b["S"], editor_vowel=b["ED"], rule=b["rule"], gag=b["gag"], what=b["what"]).items() if v is not None})
for sid in shots: shots[sid].get("marks", []).sort(key=lambda m: m["f"])
ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-13",
            quiet_shots=sorted(QUIET_SHOTS, key=int), quiet_frames=[list(x) for x in QUIET_RANGES], cold_shots=sorted(SOFT_SHOTS, key=int),
            rules="every drawing change is a HARD LATCH: drawing -> drawing_b with blend 0 on L-1 and 1 (or 1.04-1.06 settling to 1 over 6-8 f) ON L; "
                  "blend is never strictly between 0 and 1 (no dissolve, no ghost); B holds on every frame after L. Small moves are eased layer channels "
                  "(`part.channel` 0-1) or per-frame paths. Gags land 1 f before the stressed vowel (0-3 f before both readings); quiet zones "
                  "2076-2265, 2399-2860, 3291-5254 and the cold shots 7-8, 11-14, 24, 30-34: no overshoot, no wind-up. No shake, no bump. Linear camera "
                  "drift >= 0.5 px a frame on every shot; breath 2-3 px / 120-150 f; blinks 3 f (hens, people); the lizard's slow blink is `membrane`; "
                  "each shot's `marks` lists its exact landing frames")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
CHANGES_FROM_PLAN = [
    "Every beat moved from the Director's word-start frames to 1 f before the stressed vowel read on the voice. Vowels later than the frames the plan or the lead gave: 'pulled' 42 (37), 'HUN-dreds' 203 (191), 'safely' 381 (368), 'called' 519 (513), 'HE-ro' 570 (556), 'saw' 705 (699), 'said' 969 (962), 'BLAMED' 1426 (1418), 'friends' 1614 (1605), 'un-TIL' 2242 (2232), 'crawled' 2988 (2980), 'HURT-ing' 3815 (3803), 'HOMES' 3919 (3907), 'COUN-tries' 4077 (4067), 'LOOKED' 5001 (4994), 'YOU' 5193 (5183), 'WILL' 5207 (5199).",
    "G1: the eye slide in 3 starts ON the cut 261 (the lead's frame) as a pupil slide (`eye.slide` 0 -> 1, 5 f) and lands 266, 1 f before 'WATCHED' (267).",
    "G2 (critic v1): the daisy chain is round his neck ON the cut 556 (the Editor's and the critic's vowel of 'HE-ro') and settles in 8 f; the giver Pearl is in frame, beak just empty.",
    "G5: the rescue pose is complete at each cut (1776, 1871, 1951: the copy); the beat the lead asked for 0-3 f before the three vowels of 'a-NOTH-er' is the crowd's cheer erupting (ADD watch_120/80/25 -> cheer_120/80/25) at 1780, 1874, 1955.",
    "G6b (critic v1): the head alone scans (`head_yaw` 0 -> -1 in_out 3193-3205, 1 f before 'CHICK-en' 3206; -1 -> 1 3217-3241); the body drawing never changes.",
    "55 (critic v1): look_at_lens is a FRONT drawing, both eyes; `eye.look` 1 (pupils on the lens) from 5192 and `head_yaw` 0.2-1.0 stepped with the turn drawings.",
    "Life pass (critic v1): dy loops 5-8 px, camera >= 1.05 px a frame, tail sway on every lizard drawing, group shuffle, and an idle flick / blink / pulse in every stretch over 60 f (29 excepted: the frozen kill).",
    "29: NO 1 f bump on the strike (the lead: no shake); the feather burst and the blood are latched on 2814 with the strike.",
    "44: the slow blink is the nictitating-membrane sweep (`membrane` channel), not a 3 f blink; the lizard has no 3 f blinks anywhere. A second sweep in 8 (the first night).",
    "R_CAM (8, 12, 13, 22, 23), NR_CAM (47, 50) and the Director's locked shots (14, 27, 29, 34, 55) creep in from 1.0 at >= 0.5 px a frame (the lead's drift rule).",
    "37: the pair slides along with step bobs (one drawing each), not a 2-drawing walk cycle.",
]
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
