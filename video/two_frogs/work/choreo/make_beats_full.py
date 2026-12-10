"""Choreographer: two_frogs FULL video (shotlist_full.json full-v1, 47 story shots + end card, frames 0-5086, end card from 4905), 2026-12-10.
Writes ../../beats_full.json, ../../beats.md (summary + drawing list per shot per artist), work/choreo/selfcheck_full.json; checks every
landing through build/timeline.py and evaluates the timeline on every frame 0-5086.

Started from video/genius_habits/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 24). Method for THIS video (lead's brief, 2026-12-10):
  * SMALL changes (glances, faces, smiles, nods, head tilts, a foot-flag, a sac size, a lean) are EASED IN-BETWEENS of named drawings:
    keys drawing = A, drawing_b = B, blend 0 -> 1 (in_out_cubic 8-14 f; eye slides 4-12 f; sacs 4-6 f), a wind-up (blend dips below 0) on the
    bigger gestures and a settle (blend overshoots 1 and eases back over 8 f). The Artist draws lerp(A, B, blend) of the drawings' PARAMETERS.
  * BIG changes (hop/land, launch, splat, fall, flip, climb, rise out) are 1-frame swaps to a new drawing (wide or rigid moves) or the Director's
    cuts; a swap settles on dy only (no size pops). Falls and arcs move ONE rigid drawing (dy t-squared, or an `arc` progress channel).
  * Frogs move like frogs: hops (crouch / stretch / land), clings (splat), slides, crouches; no hands; the foot-flag is the only gesture.
  * Landing: gags L = S + 1 where S = the onset of the STRESSED VOWEL (read by hand on two bands of the voice, table OV); other beats L = S - 1.
  * Every actor on ones; mouths on a 2-frame grid from the voice; blinks 3 f (none on shocked faces); breath dy loops; soft camera drift.
  * Quiet shots (32-47): no wind-up, no overshoot, 10-14 f moves.
"""
import json, os, sys, math, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
SYL = {s["i"]: s for s in json.load(open(os.path.join(HERE, "syllables.json")))}
ENV = np.load(os.path.join(HERE, "env240.npy")); DB = 20 * np.log10(ENV + 1e-6)
END = 4905; TOTAL = 5087
QUIET = {str(k) for k in range(32, 48)}

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read on lo60/hi60 (vow.py)
OV = {
    2: (23, "FROGS: f 11-22, o 23"),
    4: (61, "HOP-ping: h 57-60, o 61"),
    7: (111, "FOR-est: f 103-110, o 111"),
    10: (188, "IN-to: i 188 (word opens on the vowel)"),
    12: (231, "DEEP: d 228-230, ee 231"),
    17: (363, "RAN: r 359-362, a 363"),
    20: (399, "EDGE: e 399 (opens on the vowel)"),
    23: (444, "DOWN: d 441-443, ou 444"),
    26: (514, "DEEP: d 502-513 (weak start), ee 514"),
    27: (556, "WAY: w glide 551-555, ei 556"),
    29: (600, "DEEP: d 596-599, ee 600"),
    33: (672, "SHOUT-ing: sh 662-671, ou 672"),
    35: (727, "NEV-er: n 725-726, e 727, v hiss 732-736"),
    36: (755, "GET: g 751-754, e 755"),
    37: (760, "OUT: ou 760"),
    38: (811, "STOP: s 801-808, t 810, o 811"),
    39: (834, "TRY-ing: tr 825-833, ai 834"),
    41: (887, "WAST-ing: w 885-886, ei 887"),
    43: (930, "STRENGTH: s 916-925, tr 926-929, e 930"),
    45: (996, "O-ver: o 996"),
    48: (1068, "UP: u 1068"),
    52: (1188, "LOOKED: l 1181-1187 (tail of 'frog' before it), oo 1188"),
    58: (1298, "EV-ery: e 1298"),
    59: (1322, "WORD: hedge: w and the vowel run together 1317-1327 at one level. Frame check"),
    62: (1394, "JUMP-ing: j 1391-1393, u 1394"),
    68: (1490, "MUD: m 1484-1489 (nasal), u 1490"),
    71: (1541, "CLOSED: k 1532-1535, l, o 1541"),
    73: (1570, "EYES: ai 1570 (opens on the vowel; z 1585-1590)"),
    76: (1666, "SEC-ond: s 1657-1665, e 1666"),
    79: (1727, "GO-ing: g 1726, o 1727"),
    81: (1787, "JUMPED: j 1782-1786, u 1787"),
    82: (1826, "HIT: h 1823-1825, i 1826"),
    85: (1883, "FELL: f 1872-1882, e 1883"),
    87: (1912, "DOWN: ou 1912"),
    90: (1979, "a-GAIN: a 1971, g 1974-1978, ai 1979"),
    91: (2026, "SLIPPED: s 2011-2022, l 2023-2025, i 2026"),
    92: (2058, "LAND-ed: l 2057, a 2058"),
    95: (2102, "BACK: b 2100-2101, a 2102 (the cut 2100 is the landing)"),
    99: (2208, "LOUD-er: l 2203-2207, ou 2208"),
    100: (2274, "STOP: s 2256-2272, o 2274"),
    103: (2340, "STU-pid: s 2322-2338, t 2339, u 2340"),
    105: (2402, "im-POSS-ible: i 2386-2389, m, p 2397-2401, o 2402"),
    107: (2480, "DID-n't: d 2477-2479, i 2480"),
    108: (2502, "STOP: s 2495-2499, t 2501, o 2502"),
    111: (2568, "HARD-er: h 2557-2567, a 2568"),
    112: (2613, "HIGH-er: h 2605-2612, ai 2613"),
    113: (2649, "a-GAIN: hedge: 'a' 2649, g 2652-2659, 'GAIN' 2661 (11 f before the cut): landed on the 'a' (rule 19: a beat inside the next cut's 30 f moves earlier)"),
    115: (2713, "a-GAIN: a 2699-2701, g 2703-2711, ai 2713"),
    118: (2790, "LAST: l 2789, a 2790"),
    119: (2816, "JUMP: j 2813-2815, u 2816"),
    123: (2894, "OUT: z of 'was' 2881-2885, ou 2894"),
    127: (3032, "SI-lent: s 3020-3030, ai 3032"),
    130: (3139, "be-LIEVE: hedge: b 3126, i 3128, l, ee 3139-3140 (flat level). Frame check"),
    131: (3150, "IT: i 3150"),
    136: (3236, "THAT: th 3233-3235, a 3236"),
    139: (3303, "HEAR: h 3294-3302, ee 3303"),
    144: (3412, "SMILED: s 3399-3409, m 3410-3411, ai 3412"),
    149: (3499, "EARS: ee 3499"),
    152: (3598, "DEAF: d 3597, e 3598"),
    155: (3696, "TIME: t 3690-3691, ai 3696"),
    160: (3782, "CHEER-ing: ch 3773-3781, ee 3782"),
    170: (4011, "GO-ing: g 4010, o 4011"),
    175: (4162, "PEO-ple: p 4157-4161, ee 4162"),
    178: (4197, "EDGE: e 4197"),
    186: (4322, "DEEP: d 4320-4321, ee 4322"),
    188: (4377, "HARD: h 4367-4376, a 4377"),
    190: (4426, "LATE: l 4421-4425, ei 4426"),
    193: (4518, "VOICE: v 4511-4517, oi 4518"),
    196: (4582, "EARS: ee 4581-4584 (strongest 4582)"),
    200: (4674, "STOP: s 4664-4670, t 4672, o 4674"),
    204: (4725, "WRONG: r 4722-4724, o 4725"),
    210: (4842, "CLIMB: k 4834-4836, l, ai 4842"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i): return s_(i) + 1          # a gag lands 1 f after the stressed vowel
def B(i): return s_(i) - 1          # any other beat lands 0..3 early

# ---------------------------------------------------------------- named drawings: id -> (shot, actor/part, what, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = {}
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add((a["id"], a.get("drawing")))
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add((x["id"], x.get("drawing")))
def d(i, who, what):
    """register a drawing id used in the current shot (ids are per shot and actor)"""
    sid = CUR["sid"]; STATES.setdefault((sid, who, i), dict(shot=sid, who=who, id=i, what=what, add=(who.split(".")[0], i) not in DIRECTOR_IDS.get(sid, set())))
    return i

SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend", "lids", "jaw", "sac", "lean", "depth", "arc", "near", "toe", "glint", "shine",
      "bubble", "mudpop", "splash", "drop", "head.yaw", "bag.rot"] + ["c%d.%s" % (k, c) for k in range(1, 7) for c in ("up", "sac", "dy", "blend")]
def A(f0, keys, blinks=(), on=1, mouth=None, follow=None):
    a = dict(on=on, on_from=f0, smooth=list(SM), keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=b, frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    if follow: a["follow"] = follow
    return a
def K(f, ease=None, why=None, snap=None, **ch):
    d_ = dict(f=int(f))
    for k, v in ch.items(): d_[k.replace("__", ".")] = v
    if ease: d_["ease"] = ease
    if snap: d_["snap"] = snap
    if why: d_["why"] = why
    return d_
def P(part, **ch):
    pre = (part + ".") if part else ""
    return {pre + k: v for k, v in ch.items()}
def hold(f, a, part=None, **extra):
    d_ = dict(f=int(f)); d_.update(P(part, drawing=a, drawing_b=a, blend=0.0)); d_.update(extra); return d_

TWEENS, BEATS, MOVES, SWAPS = [], [], [], []
def tw(sid, actor, L, a, b, n=10, part=None, wind=0.0, wn=6, over=0.05, sn=8, ease="in_out_cubic", why="", kind="pose"):
    """SMALL change: eased in-between a -> b arriving on L (blend 1 + over), optional wind-up (blend dips to -wind over wn f) and settle."""
    if sid in QUIET: wind, over = 0.0, 0.0
    s = L - n; ks = []
    if wind:
        ks.append(K(s - wn, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
        ks.append(K(s, ease="in_out_cubic", **P(part, blend=-float(wind))))
    else:
        ks.append(K(s, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
    ks.append(K(L, ease=ease, why=why or None, **P(part, blend=round(1.0 + over, 4))))
    if over: ks.append(K(L + sn, ease="in_out_cubic", **P(part, blend=1.0)))
    TWEENS.append(dict(sid=sid, actor=actor, part=part, a=a, b=b, start=s - (wn if wind else 0), L=L, n=n, wind=wind, over=over, kind=kind))
    return ks
def swap(sid, actor, L, b, settle=None, sn=8, wind=None, wn=6, ch="dy", why="", base=0.0, sease="in_out_cubic"):
    """BIG change: 1-frame swap to drawing b on L; optional wind-up (ch eased to base+wind over wn f before L) and settle (ch lands at
    base+settle on L and eases back to base over sn f, in_out). Position only, never size."""
    ks = []
    if wind:
        ks.append(K(L - wn, **{ch: base})); ks.append(K(L - 1, ease="out_cubic", **{ch: base + wind}))
    k = K(L, ease="step", why=why or None, drawing=b, drawing_b=b, blend=0.0)
    if settle:
        k[ch] = base + settle; ks.append(k); ks.append(K(L + sn, ease=sease, **{ch: base}))
    else:
        if wind: k[ch] = base
        ks.append(k)
    SWAPS.append(dict(sid=sid, actor=actor, b=b, L=L, start=L - (wn if wind else 0), end=L + (sn if settle else 0)))
    return ks
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move"):
    """a smooth channel move v0 -> v1 from f0 to f1 (sacs, leans, lights, slides)"""
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind))
    return [K(f0, **{ch: float(v0)}), K(f1, ease=ease, why=why or None, **{ch: float(v1)})]
def gravity(ch, f0, n, v0, v1, why=""):
    """keyed every frame, t squared (falls from rest)"""
    ks = [K(f0 + i, ease="linear", **{ch: round(v0 + (v1 - v0) * (i / n) ** 2, 4)}) for i in range(n + 1)]
    if why: ks[0]["why"] = why
    return ks
def slowblink(f, down=6, held=2, up=6, why="slow blink"):
    return [K(f, lids=0.0), K(f + down, ease="in_out_cubic", lids=1.0, why=why), K(f + down + held, lids=1.0), K(f + down + held + up, ease="in_out_cubic", lids=0.0)]
def beat(sid, word, L, actor, kind, what, gag=None, part=None, target=None, react=False, ch=None, v=None, minor=False, anchored=True):
    if word: USED.add(word)
    BEATS.append(dict(sid=sid, word=word, S=S(word) if word else None, L=L, actor=actor, part=part, kind=kind, what=what, gag=gag,
                      target=target, react=react, ch=ch, v=v, minor=minor, anchored=anchored))
def loop(t, ch, f0, f1, amp, period, kind="sine", phase=0.0, why="", decay=0.0):
    d_ = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=int(f0), f1=int(f1), why=why)
    if phase: d_["phase"] = phase
    if decay: d_["decay"] = decay
    return d_
def zloop(t, ch, f0, f1, amp, period, **kw):
    """a sine loop that ends on a zero crossing at or before f1"""
    n = int((f1 - f0) // (period / 2)); return loop(t, ch, f0, f0 + int(round(n * period / 2)), amp, period, **kw)
def breath(aid, f0, f1, amp=3.0, period=96, phase=0.0):
    return loop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)")
def osc(aid, ch, f0, f1, lo, hi, period, why="", whole=True):
    """lo <-> hi oscillation from lo at f0 (key mid + sine from -pi/2); whole periods when whole, so it ends on lo with no jump.
    Returns (keys, loop)."""
    n = (f1 - f0) // period if whole else (f1 - f0) / period; e = f0 + int(round(n * period)) if whole else f1
    mid, amp = (lo + hi) / 2, (hi - lo) / 2
    ks = [K(f0, ease="step", **{ch: mid})]
    if whole: ks.append(K(e, ease="step", **{ch: lo}))
    return ks, loop("actor:" + aid, ch, f0, e, amp, period, phase=-math.pi / 2, why=why)
def arc(f0, n, p0, p1, p2, why="", spacing="uniform"):
    """per-frame dx/dy keys on a quadratic Bezier p0 -> p2 (control p1); uniform t = gravity under a launch"""
    ks = []
    for i in range(n + 1):
        t = i / n
        if spacing == "in_out": t = 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]; y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        ks.append(K(f0 + i, ease="linear", dx=round(x, 2), dy=round(y, 2)))
    if why: ks[0]["why"] = why
    return ks

# ---------------------------------------------------------------- camera
def inout(t): return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def soft(f0, f1, chans, margin=0.3):
    n = f1 - f0; Kf = max(4, int(round(margin * n))); T = n + 2 * Kf; u0 = inout(Kf / T); u1 = 1 - u0
    a, b = {}, {}
    for ch, (v0, v1) in chans.items():
        span = (v1 - v0) / (u1 - u0); a[ch] = round(v0 - span * u0, 6); b[ch] = round(v0 - span * u0 + span, 6)
    return [dict(f=f0 - Kf, **a), dict(f=f1 + Kf, ease="in_out_cubic", **b)]
def cam(sid, z=None, about=None, extra=(), kind="soft", chans=None):
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]
    z0, z1 = z if z else (c.get("z0", 1.0), c.get("z1", 1.0)); cx, cy = about or c["about"]
    ks = [dict(f=f0, cx=cx, cy=cy)]
    if kind == "locked": ks.append(dict(f=f0, scale=z0))
    elif kind == "soft": ks += soft(f0, f1 - 1, dict({"scale": (z0, z1)}, **(chans or {})))
    ks += list(extra)
    return sorted(ks, key=lambda k: k["f"])

shots, notes = {}, {}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]

# ---------------------------------------------------------------- mouths from the voice
def vowel_shape(g):
    if "a" in g and not g.startswith("ea"): return "open"
    if "o" in g or "u" in g: return "o"
    return "talk"
def words_in(f0, f1): return [i for i, w in sorted(WORDS.items()) if w["f0"] < f1 and w["f1"] > f0]
def mouth_track(words, f_beg, f_end, grid0, lag=0):
    per = {}
    for i in words:
        w = WORDS[i]; sy = SYL[i]; txt = re.sub(r"[^a-z]", "", w["w"].lower()) or "a"
        groups = re.findall(r"[aeiouy]+", txt) or ["a"]
        ons = [float(o) for o in sy["onsets"]]; ons = [o for o in ons if o < w["f1"]] or [w["f0"]]
        shapes = [vowel_shape(groups[min(k, len(groups) - 1)]) for k in range(len(ons))]
        if len(groups) == 1: shapes = [vowel_shape(groups[0])] * len(ons)
        for k, o in enumerate(ons):
            a = int(round(o)) - 2; b = int(round(ons[k + 1])) - 2 if k + 1 < len(ons) else w["f1"]
            for f in range(max(a, w["f0"] - 2), b): per[f + lag] = shapes[k]
        if txt[0] in "mbp":
            for f in range(w["f0"] - 2, w["f0"] + 1): per[f + lag] = None
    seq = []
    for f in range(f_beg, f_end):
        loud = DB[(f - lag) * 4: (f - lag) * 4 + 4].max() > -30
        seq.append((f, per.get(f) if loud else None))
    runs = []
    for f, s in seq:
        if runs and runs[-1][1] == s: runs[-1][2] = f + 1
        else: runs.append([f, s, f + 1])
    out = []
    for r in runs:
        if out and r[2] - r[0] < 4: out[-1][2] = r[2]; continue
        out.append(r)
    track = []
    for a, s, b in out:
        if s is not None and b - a > 12:
            k = a; alt = False
            while k < b:
                track.append([k, ("talk" if s != "talk" else "open") if alt else s]); k += 6; alt = not alt
        else: track.append([a, s])
    track = [[max(f_beg, f - ((f - grid0) % 2)), s] for f, s in track]
    clean = []
    for f, s in track:
        if f >= f_end: break
        if clean and clean[-1][1] == s: continue
        if clean and clean[-1][0] == f: clean[-1][1] = s; continue
        clean.append([int(f), s])
    if clean and clean[0][0] > f_beg: clean.insert(0, [f_beg, None])
    return clean
SPOKEN = {}
def talk(sid, who, f0, f1, lag=0, upto=None):
    ws = words_in(f0, f1); SPOKEN.setdefault(sid, []).append(dict(who=who, words=ws, lag=lag))
    tr = mouth_track(ws, f0, upto or f1, f0, lag)
    return tr

# ---------------------------------------------------------------- blinks placed in free stretches
def autoblink(sid, aid, n_max=2, first=0.4, gap=140, extra_busy=()):
    f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]
    busy = [(t["start"] - 4, t["L"] + 8) for t in TWEENS if t["sid"] == sid and t["actor"] == aid]
    busy += [(w["start"] - 4, w["end"] + 6) for w in SWAPS if w["sid"] == sid and w["actor"] == aid]
    busy += [(m["start"] - 3, m["L"] + 3) for m in MOVES if m["sid"] == sid and m["actor"] == aid]
    busy += list(extra_busy)
    out = []; f = f0 + max(20, int((f1 - f0) * first))
    while f < f1 - 18 and len(out) < n_max:
        if all(not (a <= f <= b + 3) and not (a <= f + 3 <= b) for a, b in busy) and all(f - o >= gap for o in out):
            out.append(f); f += gap
        else: f += 1
    return out

# ====================================================================== THE FALL 1-3 (C)
def s1():
    sid = "1"; f0, f1 = fr(sid)
    hop, land = d("hop_34R", "frog2", "mid-hop, legs extended behind, 3/4 right, low side tracking (rigid; moved by dy)"), d("land_34R", "frog2", "landed crouch, legs folded, toes spread on the moss")
    d("hop_34R", "frog1", "same hop drawing for frog 1 (in phase)"); d("land_34R", "frog1", "frog 1 landed crouch")
    L1, L2, L3 = s_(2), G(4), B(7)
    out = {}
    for aid, h1, h3 in (("frog2", -150, -175), ("frog1", -140, -160)):
        ks = [K(f0, drawing=hop, drawing_b=hop, blend=0.0)] + gravity("dy", f0, L1 - f0, -90.0, 0.0, "falls from the apex of a hop to the moss")
        ks += swap(sid, aid, L1, land, settle=6.0, sn=6, why="'FROGS': both land on the same frame, 6 px squash-dip on dy")
        launch = L1 + 16
        ks += [K(launch - 1, dy=0.0)] + swap(sid, aid, launch, hop, why="launch (in sync)")
        n = L2 - launch; ks += [K(launch + i, ease="linear", dy=round(4 * h1 * (i / n) * (1 - i / n), 2)) for i in range(1, n + 1)]
        ks += swap(sid, aid, L2, land, settle=7.0, sn=6, why="'HOP-ping': both land on the same frame (G1)")
        ks += swap(sid, aid, L3, hop, wind=7.0, wn=6, why="'FOR-est': both launch again, frog 2 a hair higher")
        ks += [K(L3, dy=0.0), K(f1 + 14, ease="out_cubic", dy=float(h3))]
        out[aid] = A(f0, ks)
        SWAPS[-1]["end"] = L3 + 10
    beat(sid, 4, L2, "frog2", "swap", "both land on the same frame (mirrored), dip 7 px", gag="G1", minor=True, target=land)
    beat(sid, 7, L3, "frog2", "swap", "both launch again in sync (wind-up 7 px down over 6 f)", target=hop)
    camx = [dict(f=f0, pan_x=0.0), dict(f=L1, ease="out_cubic", pan_x=120.0), dict(f=L1 + 16, pan_x=120.0), dict(f=L2, ease="in_out_cubic", pan_x=300.0),
            dict(f=L3, pan_x=300.0), dict(f=f1 + 30, ease="in_cubic", pan_x=620.0)]
    shot(sid, camera=cam(sid, extra=camx), actors=out, loops=[loop("bg:ferns", "sway", f0, f1, 1.0, 90, why="fern sway (0-1, +-6 px at the tips)")])
    note(sid, f0, "both", f"OPEN mid-hop, falling from the apex (dy -90 -> 0 t-squared); land together on 'FROGS' {L1} (6 px dip, 6 f), launch {L1 + 16}, a 140-150 px hop, land on 'HOP-ping' {L2} (G1)")
    note(sid, L3 - 6, "both", f"'FOR-est' (S {S(7)}): wind-up 7 px down {L3 - 6}-{L3 - 1}, launch swap on {L3}, rising out_cubic to -160/-175 px through the cut (they are airborne at the lip)")
    note(sid, f0, "camera", "tracks the hops: pan_x moves only while they are in the air (0 -> 120 -> 300 -> 620 px through the cut); grounded = camera stops. Ground x = -pan_x, fern foreground x = -1.6 pan_x; soft push 1.00 -> 1.05")

def s2():
    sid = "2"; f0, f1 = fr(sid); L1 = B(10); L2 = G(12)
    a2, b2, c2 = d("hang_profileR", "frog2", "hanging in mid-air over the black, legs still extended, profile right"), d("hang_lookdown", "frog2", "same hang, eyes and head tipped down at the drop"), d("hang_shrug", "frog2", "same hang, looking at frog 1: small shrug-smile")
    a1, b1, c1 = d("hang_34R", "frog1", "frog 1 hanging behind and higher, 3/4 right"), d("hang_lookdown", "frog1", "frog 1 same hang, eyes and head down"), d("hang_wide", "frog1", "frog 1 same hang, looking at frog 2, eyes wide")
    lf = d("hang", "leaf", "the oak leaf (cast_C), turning slowly as it sinks")
    f2 = [hold(f0, a2)] + tw(sid, "frog2", L1, a2, b2, n=10, over=0.03, kind="eyes", why="'IN-to': look down (eyes lead the head: eyes = min(1, 1.4 blend))")
    f2 += tw(sid, "frog2", L2, b2, c2, n=8, over=0.04, why="'DEEP': turns to frog 1, shrug-smile")
    f1_ = [hold(f0, a1)] + tw(sid, "frog1", L1, a1, b1, n=10, over=0.03, kind="eyes") + tw(sid, "frog1", L2, b1, c1, n=8, over=0.04, why="'DEEP': wide-eyed at frog 2")
    leaf = [hold(f0, lf), K(f0, dy=-40.0, rot_add=0.0), K(f1 + 20, ease="linear", dy=160.0)]
    beat(sid, 10, L1, "frog2", "tween", "both look down (10 f)", target=b2)
    beat(sid, 12, L2, "frog2", "tween", "they look at each other: frog 2 shrug-smile, frog 1 wide-eyed", gag="G2", target=c2)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, f2), "frog1": A(f0, f1_), "leaf": A(f0, leaf)},
         loops=[loop("actor:leaf", "rot_add", f0, f1, 14.0, 50, why="leaf rocking +-14 deg"), loop("actor:leaf", "dx", f0, f1, 18.0, 50, phase=1.57, why="leaf side drift")])
    note(sid, f0, "all", "OPEN on the hang: dead still (cartoon hang-time), no breath; only the leaf sinks and rocks; soft pull 1.04 -> 1.00")
    note(sid, L1 - 10, "both", f"'IN-to' (S {S(10)}): both look down {L1 - 10}-{L1} (eyes lead: draw the eyes at min(1, 1.4 x blend))")
    note(sid, L2 - 8, "both", f"'DEEP' (S {S(12)}): look at each other {L2 - 8}-{L2}, settle 4 % 8 f; hold {f1 - L2} f to the cut")

def s3():
    sid = "3"; f0, f1 = fr(sid)
    d("fall_topdown", "frog2", "seen from above, falling away into the dark ring, looking up at us (rigid; `depth` 0-1 shrinks it 1.0 -> 0.6 toward the ring centre)")
    d("fall_topdown", "frog1", "frog 1 the same, a little behind (depth lags 6 f)"); d("spiral", "leaf", "the leaf spiralling down after them")
    f2 = [hold(f0, "fall_topdown")] + gravity("depth", f0, f1 - f0, 0.0, 1.0, "falls away: t squared (faster and faster)")
    f1_ = [hold(f0, "fall_topdown"), K(f0, depth=0.0), K(f0 + 6, depth=0.0)] + gravity("depth", f0 + 6, f1 - f0 - 6, 0.0, 0.93)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, f2), "frog1": A(f0, f1_), "leaf": A(f0, [hold(f0, "spiral"), K(f0, depth=0.0), K(f1, ease="linear", depth=0.45)])},
         loops=[loop("actor:leaf", "rot_add", f0, f1, 360.0, 60, kind="saw", why="leaf spins once a second")])
    note(sid, f0, "all", "NO BEAT: the cut on 'pit' is the drop. depth 0 -> 1 t-squared over the shot (Artist: scale 1.0 -> 0.6 toward the ring centre, rigid drawings); frog 1 starts 6 f later; the leaf spins (saw, 60 f a turn) and sinks slower; push 1.00 -> 1.06")

# ====================================================================== THE CROWD SHOUTS DOWN 4-11 (A)
def s4():
    sid = "4"; f0, f1 = fr(sid)
    d("sit_lookup_34L", "frog2", "sitting on the mud, chin lifted, 3/4 front-left from below"); d("flat_dazed", "frog1", "flat on his belly, dazed")
    R = d("rim_pop_seq", "crowd", "the rim ring with C1, C3, C4, C5 heads (and C2 on C1's head), each raised over the rim by its `cK.up` (0 = hidden below the rim, 1 = up, 1.06 = settle)")
    L1 = G(17); order = [("c1", L1), ("c3", L1 + 6), ("c4", L1 + 12), ("c5", L1 + 18), ("c2", G(20))]
    ks = [hold(f0, R, **{c + ".up": 0.0 for c, _ in order})]
    for c, L in order:
        n = 6 if c == "c2" else 8
        ks += [K(L - n, **{c + ".up": 0.0}), K(L, ease="out_cubic", **{c + ".up": 1.06}), K(L + 6, ease="in_out_cubic", **{c + ".up": 1.0})]
        MOVES.append(dict(sid=sid, actor="crowd", ch=c + ".up", start=L - n, L=L, kind="rise"))
    beat(sid, 17, L1, "crowd", "chan", "C1's head rises over the rim (8 f out_cubic, settles 6 %); C3, C4, C5 follow 6 f apart", gag="G3", ch="c1.up", v=1.06)
    beat(sid, 20, order[-1][1], "crowd", "chan", "C2 pops up on C1's head on 'edge' (6 f)", gag="G3", ch="c2.up", v=1.06)
    f2 = [hold(f0, "sit_lookup_34L")]; f1_ = [hold(f0, "flat_dazed")]
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, f2), "frog1": A(f0, f1_), "crowd": A(f0, ks)},
         loops=[breath("frog2", f0, f1, 3.0, 96), breath("frog1", f0, f1, 2.0, 110)])
    note(sid, f0, "all", "OPEN on the empty gold ring; frog 2 looking up, frog 1 dazed, both breathing; soft pull 1.03 -> 1.00")
    note(sid, L1 - 8, "crowd", f"'RAN' (S {S(17)}): heads rise over the rim like comments loading: C1 {L1}, C3 {L1 + 6}, C4 {L1 + 12}, C5 {L1 + 18} (8 f out_cubic each, 6 % settle over 6 f; position only, no size pop); C2 on C1's head on 'EDGE' {order[-1][1]} (6 f)")

def s5():
    sid = "5"; f0, f1 = fr(sid); L = G(23)
    a, b = d("row_lean_over", "crowd", "the row leaning over the lip from below, pupils centred (C3, C5, C1+C2, C4, an empty spot right)"), d("pupils_down", "crowd", "same, every pupil at the bottom of every eye")
    cr = [hold(f0, a)] + tw(sid, "crowd", L, a, b, n=6, over=0.0, kind="eyes", why="'DOWN': every pupil drops")
    hi, gs = d("hop_in", "c6", "C6 the froglet airborne, legs trailing, from the right edge (rigid)"), d("gasping", "c6", "C6 landed at the right end of the row, gasping, mouth open")
    Lc = L + 10
    c6 = [hold(f0, hi, dx=300.0, dy=-60.0)] + arc(Lc - 8, 8, (300, -60), (150, -110), (0, 0), "hops in from the right edge, 8 f") + swap(sid, "c6", Lc, gs, settle=6.0, sn=6)
    ks, lp = osc("c6", "sac", Lc + 6, f1, 0.0, 0.6, 12, "panting: sac pumps 0 -> 0.6, 12 f")
    c6 += ks
    beat(sid, 23, L, "crowd", "tween", "every pupil drops on the same frame (6 f slide)", gag="G3", target=b)
    beat(sid, 23, Lc, "c6", "swap", "C6 lands at the right end 10 f later, gasping", gag="G3x", minor=True, target=gs, anchored=False)
    shot(sid, camera=cam(sid), actors={"crowd": A(f0, cr), "c6": A(f0, c6)}, loops=[lp, breath("crowd", f0, f1, 2.0, 100)])
    note(sid, f0, "all", "OPEN on the row looking over, pupils centred; breath 2 px; soft push 1.00 -> 1.03")
    note(sid, L - 6, "crowd", f"'DOWN' (S {S(23)}): every pupil slides to the bottom {L - 6}-{L} (one blend, all together)")
    note(sid, Lc - 8, "c6", f"C6 hops in from the right edge {Lc - 8}-{Lc} (dx 300 -> 0 on an arc), lands {Lc} (dip 6 px), pants (sac 0-0.6 every 12 f) to the cut")

def s6():
    sid = "6"; f0, f1 = fr(sid)
    d("sit_lookup_34L", "frog2", "at the bottom, sitting, looking up"); a1 = d("sit_lookup_34R", "frog1", "at the bottom, sitting, looking up")
    b1 = d("sit_lookup_gulp", "frog1", "same, eyes wider, throat tucked (a gulp)")
    w0, w1 = d("out", "worm", "the worm half out of its hole in the wall"), d("in", "worm", "the worm pulled back into the hole (only the tip shows)")
    c0, c1 = d("row_lean_over", "crowd", "the rim row at the top of the tall wall drawing, staring down"), d("eyes_wide", "crowd", "same, every eye wider (C4's widest)")
    Lg = B(26); Lw = G(27); Lc0 = S(27) - 2; Lc1 = Lc0 + 40; Le = G(29)
    fr1 = [hold(f0, a1)] + tw(sid, "frog1", Lg, a1, b1, n=8, over=0.03, why="'DEEP': frog 1 gulps")
    worm = [hold(f0, w0)] + tw(sid, "worm", Lc0 + 20, w0, w1, n=6, over=0.0, kind="eyes", why="pulls in as the camera passes")
    cr = [hold(f0, c0)] + tw(sid, "crowd", Le, c0, c1, n=6, over=0.03, kind="eyes", why="'DEEP': eyes go wider")
    camx = [dict(f=f0, pan_y=0.0), dict(f=Lc0, pan_y=0.0), dict(f=Lc1, ease="in_out_cubic", pan_y=-2600.0)]
    MOVES.append(dict(sid=sid, actor="camera", ch="pan_y", start=Lc0, L=Lc1, kind="crane"))
    beat(sid, 26, Lg, "frog1", "tween", "frog 1 gulps at the depth (minor)", target=b1)
    beat(sid, 27, Lc0, "camera", "cam", "the crane starts on 'WAY' (40 f in_out up the wall)", gag="G4")
    beat(sid, 29, Le, "crowd", "tween", "on the faces: every eye wider", gag="G4", target=c1)
    shot(sid, camera=cam(sid, z=(1.0, 1.02), extra=camx), actors={"frog2": A(f0, [hold(f0, "sit_lookup_34L")]), "frog1": A(f0, fr1), "worm": A(f0, worm), "crowd": A(f0, cr)},
         loops=[breath("frog2", f0, Lc0, 3.0, 96), breath("frog1", f0, Lc0, 2.5, 110)])
    note(sid, f0, "frogs", f"OPEN at the bottom, both looking up, breathing; 'DEEP' (S {S(26)}): frog 1 gulps {Lg - 8}-{Lg}")
    note(sid, Lc0, "camera", f"'WAY' (S {S(27)}): crane pan_y 0 -> -2600 px {Lc0}-{Lc1} (in_out, 40 f) up the tall wall drawing; the worm pulls into its hole {Lc0 + 14}-{Lc0 + 20} as it passes")
    note(sid, Le - 6, "crowd", f"'DEEP' (S {S(29)}): on the faces, every eye goes wider {Le - 6}-{Le}; soft push 1.00 -> 1.02 under it all")

def shout_loops(aid, f0, f1, jaw=(0.25, 1.0), per=12, sacp=0.08, sacper=12, zero_at=None):
    """crowd shouting: jaw oscillates on a 12 f cycle (mouth 0.25 -> 1), the sac pulses +-0.08 with it"""
    ks, lp = osc(aid, "jaw", f0, f1, jaw[0], jaw[1], per, "shouting: jaw 0.25 -> 1 every 12 f", whole=False)
    return ks, [lp, loop("actor:" + aid, "sac", f0, f1, sacp, sacper, why="sac pulses with the shout")]

def s7():
    sid = "7"; f0, f1 = fr(sid); L = G(33)
    a, b = d("row_far_rest", "crowd", "the whole row on the far ledge, sun behind, mouths shut, sacs at rest"), d("shout_round1", "crowd", "same, every mouth open (shout), brows down")
    d("row_far_rest", "c6", "C6 at the right end of the row (rest)"); d("shout_round1", "c6", "C6 shouting with them")
    out, lps = {}, []
    for aid in ("crowd", "c6"):
        ks = [hold(f0, a), K(f0, sac=0.0, jaw=0.0)] + tw(sid, aid, L, a, b, n=4, over=0.0, kind="sac") + chan(sid, aid, "sac", L - 4, L, 0.0, 1.08, "out_cubic", kind="sac") + [K(L + 6, ease="in_out_cubic", sac=1.0)]
        k2, l2 = shout_loops(aid, L + 6, f1); out[aid] = A(f0, ks + k2); lps += l2
    beat(sid, 33, L, "crowd", "tween", "every mouth opens and every sac inflates to shout size (4 f out_cubic, 8 % settle)", gag="G5p", minor=True, target=b)
    shot(sid, camera=cam(sid), actors=out, loops=lps + [breath("crowd", f0, L - 4, 2.0, 100)])
    note(sid, f0, "all", "OPEN on the quiet row across the pit, breathing; soft pull 1.03 -> 1.00")
    note(sid, L - 4, "all", f"'SHOUT-ing' (S {S(33)}): mouths open + sacs 0 -> 1.08 {L - 4}-{L} (out_cubic), settle to 1 by {L + 6}; then the shout loop (jaw 0.25-1 every 12 f, sac +-0.08) to the cut")

def s8():
    sid = "8"; f0, f1 = fr(sid)
    a1, b1 = d("chin_on_rim_34L", "c1", "C1 bullfrog close, chin on the rim, lids half"), d("speak_sac_swell", "c1", "same, lids lower (smug), sac swelling (size = `sac`)")
    a2, n2 = d("on_c1_34", "c2", "C2 sitting on C1's head"), d("nod", "c2", "C2 head down (the 'like' nod)")
    h6, l6, o6 = d("hop_in", "c6", "C6 airborne from the right, mouth already open (rigid)"), d("land_eyes_shut", "c6", "C6 landed on the rim behind, eyes shut, mouth open (shouting)"), d("look_down_open", "c6", "C6 same, eyes open, looking down into the pit")
    Lg = G(36); Ln = G(37); Ls = G(38); Lt = G(39)
    c1 = [hold(f0, a1), K(f0, sac=0.0)] + tw(sid, "c1", Lg, a1, b1, n=12, over=0.03, why="'GET': lids lower, smug") + chan(sid, "c1", "sac", S(35) + 1, Lg + 14, 0.0, 1.4, "in_out_cubic", "the slow bubblegum swell", kind="sac")
    c2 = [hold(f0, a2)]
    ks, lp = osc("c2", "blend", Ln - 8, Ln + 24, 0.0, 1.0, 16, "two hard nods (8 down, 8 up)")
    c2 += [K(Ln - 8, ease="step", drawing=a2, drawing_b=n2)] + ks
    TWEENS.append(dict(sid=sid, actor="c2", part=None, a=a2, b=n2, start=Ln - 8, L=Ln + 24, n=32, wind=0, over=0, kind="nod"))
    c6 = [hold(f0, h6, dx=320.0, dy=-90.0)] + arc(Ls - 8, 8, (320, -90), (160, -150), (0, 0), "hops in from the right") + swap(sid, "c6", Ls, l6, settle=6.0, sn=6)
    c6 += tw(sid, "c6", Lt, l6, o6, n=6, over=0.0, kind="eyes", why="'TRY-ing': eyes open, he finally looks down")
    beat(sid, 36, Lg, "c1", "tween", "C1 smug lids; his sac swells slowly (bubblegum) from 'never'", gag="G5a", target=b1)
    beat(sid, 37, Ln, "c2", "chanb", "C2 nods hard twice (8 f down, 8 f up): the 'like'", gag="G5a")
    beat(sid, 38, Ls, "c6", "swap", "C6 lands on the rim behind, eyes shut, mouth open", gag="G5b", minor=True, target=l6)
    beat(sid, 39, Lt, "c6", "tween", "C6's eyes open: he finally looks down", gag="G5b", minor=True, target=o6)
    shot(sid, camera=cam(sid), actors={"c1": A(f0, c1, mouth=talk(sid, "c1", f0, WORDS[37]["f1"] + 2)),
                                       "c2": A(f0, c2, mouth=talk(sid, "c2 (echo, 4 f late)", f0, WORDS[37]["f1"] + 6, lag=4)),
                                       "c6": A(f0, c6, mouth=talk(sid, "c6", Ls, f1))},
         loops=[lp, breath("c1", f0, f1, 2.0, 120)])
    note(sid, f0, "c1/c2", "OPEN close on C1, chin on the rim, C2 on his head; C1's mouth from the voice ('you'll never get out'), C2 mouths it 4 f late; soft push 1.00 -> 1.04")
    note(sid, S(35) - 2, "c1", f"sac 0 -> 1.4 {S(35) - 2}-{Lg + 14} (in_out, the slow bubble); 'GET' (S {S(36)}): lids lower to smug {Lg - 12}-{Lg}")
    note(sid, Ln - 8, "c2", f"'OUT' (S {S(37)}): two hard nods {Ln - 8}-{Ln + 24}, down on {Ln} and {Ln + 16}")
    note(sid, Ls - 8, "c6", f"'STOP' (S {S(38)}): C6 hops in {Ls - 8}-{Ls}, lands eyes shut, mouth open (dip 6 px); 'TRY-ing' (S {S(39)}): eyes open and look down {Lt - 6}-{Lt}; hold {f1 - Lt} f")

def s9():
    sid = "9"; f0, f1 = fr(sid); L = G(41); Lb = G(43)
    a, b = d("look_down_34R", "c3", "C3 glass frog close, looking down into the pit"), d("tilt_pity", "c3", "head tilted 20 deg, pity brows pinched (`lids` closes the eyes for the slow blink)")
    r0, r1 = d("soft_row", "crowd_bg", "C5 and C1 soft behind"), d("nod", "crowd_bg", "C5 and C1 heads down (nod)")
    c3 = [hold(f0, a), K(f0, lids=0.0)] + tw(sid, "c3", L, a, b, n=12, wind=0.06, wn=6, over=0.05, why="'WAST-ing': the pity tilt") + slowblink(Lb - 6, 6, 2, 6, "'STRENGTH': the slow sympathetic blink")
    ks, lp = osc("crowd_bg", "blend", Lb + 8, f1 - 2, 0.0, 1.0, 16, "two nods: the likes")
    bg = [hold(f0, r0), K(Lb + 8, ease="step", drawing=r0, drawing_b=r1)] + ks
    beat(sid, 41, L, "c3", "tween", "C3's head tilts 20 deg, pity brows (wind-up 6 f)", gag="G5c", target=b)
    beat(sid, 43, Lb, "c3", "lids", "the slow blink: lids shut on 'STRENGTH' (6 down, 2 held, 6 up)", gag="G5c", ch="lids", v=1.0)
    shot(sid, camera=cam(sid), actors={"c3": A(f0, c3, mouth=talk(sid, "c3", f0, f1)), "crowd_bg": A(f0, bg)}, loops=[lp, breath("c3", f0, f1, 2.0, 120)])
    note(sid, f0, "c3", "OPEN close on C3 looking down, mouth from the voice ('You're wasting your strength'); soft pull 1.04 -> 1.00")
    note(sid, L - 18, "c3", f"'WAST-ing' (S {S(41)}): wind-up (head back a touch) {L - 18}-{L - 12}, tilt {L - 12}-{L}, settle 5 % 8 f")
    note(sid, Lb - 6, "c3/bg", f"'STRENGTH' (S {S(43)}): slow blink {Lb - 6}-{Lb + 8}; behind, C5 and C1 nod twice {Lb + 8}-{Lb + 40} (the likes; 3 nods do not fit before the cut)")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = B(45)
    a, b = d("bowed_eyes_shut", "c5", "C5 old toad from above, eyes shut, head bowed"), d("shake_exhale", "c5", "same, cheeks emptied by the long exhale (head turn = `head.yaw` -1..1, +-10 deg)")
    c5 = [hold(f0, a), K(f0, sac=0.5, **{"head.yaw": 0.0})] + tw(sid, "c5", L + 12, a, b, n=12, over=0.0, why="the exhale face")
    c5 += [K(L, **{"head.yaw": 0.0}), K(L + 12, ease="in_out_cubic", **{"head.yaw": -1.0}), K(L + 24, ease="in_out_cubic", **{"head.yaw": 1.0}), K(L + 34, ease="in_out_cubic", **{"head.yaw": 0.0})]
    c5 += chan(sid, "c5", "sac", L, L + 20, 0.5, 0.0, "in_out_cubic", "the sac empties with the breath", kind="sac")
    MOVES.append(dict(sid=sid, actor="c5", ch="head.yaw", start=L, L=L + 34, kind="shake"))
    beat(sid, 45, L, "c5", "start", "the slow head shake starts (2 swings, 12 f each), the long exhale empties his sac over 20 f", gag="G5d", minor=True)
    shot(sid, camera=cam(sid), actors={"c5": A(f0, c5, mouth=talk(sid, "c5", f0, f1))}, loops=[breath("c5", f0, L, 2.0, 120)])
    note(sid, f0, "c5", "OPEN high on C5, eyes shut; mouth from the voice ('It's over. Just'); soft push 1.00 -> 1.04")
    note(sid, L, "c5", f"'O-ver' (S {S(45)}): head.yaw 0 -> -1 -> 1 -> 0 {L}-{L + 34} (12, 12, 10 f in_out); sac 0.5 -> 0 {L}-{L + 20}; the face empties (blend) {L}-{L + 12}")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = S(48) + 2
    a, b = d("shout_34", "c4", "C4 tiny dart frog centred on the rim, shouting, sac at shout size"), d("balloon_round1", "c4", "same, rocked back on his heels, sac ballooned to the size of his head (`sac` 2)")
    r0, r1 = d("row_shout_low", "crowd", "the others on the rim either side, shouting"), d("nod_once", "crowd", "the others, heads down (one nod)")
    c4 = [hold(f0, a), K(f0, sac=1.0)] + tw(sid, "c4", L, a, b, n=4, over=0.06, sn=6, kind="sac", why="'UP': rocks back") + chan(sid, "c4", "sac", L - 4, L, 1.0, 2.1, "out_cubic", "balloons", kind="sac") + [K(L + 6, ease="in_out_cubic", sac=2.0)]
    k2, l2 = shout_loops("crowd", f0, L + 3)
    ks, lp = osc("crowd", "blend", L + 3, L + 19, 0.0, 1.0, 16, "one nod (8 + 8)")
    cr = [hold(f0, r0), K(f0, sac=1.0), K(L + 3, ease="step", drawing=r0, drawing_b=r1)] + k2 + ks
    k4, l4 = osc("c4", "jaw", L + 10, f1, 0.5, 1.0, 10, "still shouting", whole=False)
    beat(sid, 48, L, "c4", "tween", "C4's sac balloons to the size of his head in 4 f, he rocks back", gag="G5e", target=b)
    beat(sid, 48, L + 11, "crowd", "chanb", "the others nod once (start 3 f after, down 8 f later)", react=True, anchored=False)
    shot(sid, camera=cam(sid), actors={"c4": A(f0, c4 + k4, mouth=talk(sid, "c4", f0, L + 10)), "crowd": A(f0, cr)}, loops=l2 + [lp, l4])
    note(sid, f0, "all", "OPEN on the cut ('give'): C4 shouting (mouth from the voice), the row shouting (jaw loop); soft push 1.00 -> 1.03 (the SAME move in 39 and 41)")
    note(sid, L - 4, "c4", f"'UP' (S {S(48)}): sac 1 -> 2.1 {L - 4}-{L} out_cubic, settles to 2 by {L + 6}; rocks back (blend 4 f, 6 % settle) - the first frame of the move is {L - 4}, 15 f after the cut")
    note(sid, L + 3, "crowd", f"the others nod once {L + 3}-{L + 19} (down on {L + 11}); their shout loop stops on a zero at {L + 3}; C4 shouts on (jaw 0.5-1, 10 f) to the cut. KEEP THE LAST FRAME'S POSES for 39 and 41")

# ====================================================================== FROG 1 GIVES UP 12-16 (B)
def s12():
    sid = "12"; f0, f1 = fr(sid); L = B(52)
    a, b = d("crouch_34R", "frog1", "frog 1 in the mud, low 3/4 right"), d("look_up", "frog1", "same, eyes and head lifted to the rim (eyes lead: draw eyes at min(1, 1.4 x blend))")
    d("row_far_small", "crowd", "the crowd small and back-lit at the rim, shouting")
    f1_ = [hold(f0, a)] + tw(sid, "frog1", L, a, b, n=10, over=0.04, why="'LOOKED': eyes lift, the head follows")
    k2, l2 = shout_loops("crowd", f0, f1)
    beat(sid, 52, L, "frog1", "tween", "frog 1 looks up at the rim (eyes lead the head by 3 f)", target=b)
    shot(sid, camera=cam(sid), actors={"frog1": A(f0, f1_), "crowd": A(f0, [hold(f0, "row_far_small"), K(f0, sac=1.0)] + k2)}, loops=l2 + [breath("frog1", f0, f1, 3.0, 96)])
    note(sid, f0, "all", "OPEN on frog 1 in the mud, breathing; the crowd small above, shouting (jaw loop); soft push 1.00 -> 1.04")
    note(sid, L - 10, "frog1", f"'LOOKED' (S {S(52)}): look up {L - 10}-{L}, settle 4 %; hold {f1 - L} f")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = G(58)
    a1, b1 = d("face_up_34", "frog1", "frog 1 small in the mud from the far rim, face up"), d("nod_agree", "frog1", "same, head down (nodding along, earnest)")
    a2, b2 = d("sit_34L", "frog2", "frog 2 beside him, looking up at the crowd"), d("look_at_f1", "frog2", "frog 2's head and eyes turned to frog 1")
    r0, r1 = d("row_far_nod", "crowd", "the row at the top of frame, heads up"), d("row_far_nod_down", "crowd", "the row, heads down (nod)")
    # crowd nods from the cut: down on f0+4+16k, so one down lands on L
    ph = 2 * math.pi * ((L - f0) % 16 - 4) / 16 * -1 + 0.0
    cr = [hold(f0, r0), K(f0, ease="step", drawing=r0, drawing_b=r1, blend=0.5)]
    lps = [loop("actor:crowd", "blend", f0, f1, 0.5, 16, phase=math.pi / 2 - 2 * math.pi * ((L - f0) % 16) / 16, why="nodding from the cut (8 down, 8 up)")]
    ks, lp = osc("frog1", "blend", L - 8, f1, 0.0, 1.0, 16, "nods in the crowd's exact rhythm", whole=False)
    fr1 = [hold(f0, a1), K(L - 8, ease="step", drawing=a1, drawing_b=b1)] + ks
    TWEENS.append(dict(sid=sid, actor="frog1", part=None, a=a1, b=b1, start=L - 8, L=f1, n=16, wind=0, over=0, kind="nod"))
    Lf = L + 30
    fr2 = [hold(f0, a2)] + tw(sid, "frog2", Lf, a2, b2, n=12, over=0.03, why="looks from the crowd to frog 1")
    beat(sid, 58, L, "frog1", "chanb", "frog 1's first nod lands with the crowd's (EV-ery): he nods along in their exact rhythm", gag="G6")
    beat(sid, 58, Lf, "frog2", "tween", "frog 2 looks from the crowd to frog 1 (30 f after)", target=b2, anchored=False)
    shot(sid, camera=cam(sid), actors={"frog1": A(f0, fr1), "frog2": A(f0, fr2), "crowd": A(f0, cr)}, loops=lps + [lp, breath("frog2", f0, f1, 2.0, 100)])
    note(sid, f0, "crowd", f"OPEN with the row nodding from the cut (blend 0..1, 16 f a nod, down on {L - 48}, {L - 32}, {L - 16}, {L} ...); soft pull 1.03 -> 1.00")
    note(sid, L - 8, "frog1", f"'EV-ery' (S {S(58)}): frog 1 starts nodding {L - 8}: his first down lands on {L}, the same frame as the crowd's; on to the cut")
    note(sid, Lf - 12, "frog2", f"frog 2 turns his head to frog 1 {Lf - 12}-{Lf} (30 f after the nod lands); hold {f1 - Lf} f")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = G(62)
    a, b = d("jump_top_profileL", "frog1", "frog 1 at the top of a weak jump along the wall, profile left (rigid, rising by dy)"), d("abort_fold", "frog1", "same height, legs folded up under him (he quits mid-air); falls by dy")
    k = [hold(f0, a), K(f0, dy=40.0), K(L - 4, ease="out_cubic", dy=0.0, why="the last of the rise to the apex")] + swap(sid, "frog1", L, b, why="'JUMP-ing': legs fold at the top")
    k += [K(L + 2, dy=0.0)] + gravity("dy", L + 2, 12, 0.0, 1100.0, "drops straight down out of the frame bottom, t squared")
    k += chan(sid, "frog1", "splash", L + 14, L + 30, 0.0, 1.0, "out_cubic", "mud droplets jump up into the bottom of frame and fall", kind="fx")
    beat(sid, 62, L, "frog1", "swap", "at the top of the arc his legs fold (1 f swap); he drops straight down (12 f t-squared)", gag="G7", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"frog1": A(f0, k)})
    note(sid, f0, "frog1", f"OPEN rising the last 40 px to the apex (out_cubic to {L - 4}); 'JUMP-ing' (S {S(62)}): fold swap {L}; 2 f hang; drop {L + 2}-{L + 14} (dy 0 -> 1100, t-squared, out the bottom); mud splash {L + 14}-{L + 30}; soft push 1.00 -> 1.03")

def s15():
    sid = "15"; f0, f1 = fr(sid); L = G(68)
    a, b = d("sink_belly", "frog1", "frog 1 sunk in the mud to the belly, 3/4 at mud level"), d("sink_chin", "frog1", "sunk to the chin, eyes half shut, content (the hot bath)")
    k = [hold(f0, a), K(f0, bubble=0.0)] + tw(sid, "frog1", L, a, b, n=14, wind=0.06, wn=8, over=0.03, why="'MUD': inhale (rises a touch), then sinks to the chin")
    k += chan(sid, "frog1", "bubble", L + 2, L + 22, 0.0, 1.0, "out_cubic", "a sigh bubble rises from the mud and pops at 1", kind="fx")
    beat(sid, 68, L, "frog1", "tween", "he lowers to the chin like into a hot bath (inhale wind-up 8 f, sink 14 f)", gag="G8", target=b)
    shot(sid, camera=cam(sid), actors={"frog1": A(f0, k)}, loops=[breath("frog1", f0, L - 22, 2.0, 96)])
    note(sid, f0, "frog1", "OPEN sunk to the belly, breathing; soft pull 1.04 -> 1.00")
    note(sid, L - 22, "frog1", f"'MUD' (S {S(68)}): inhale (blend -0.06) {L - 22}-{L - 14}, sinks to the chin {L - 14}-{L}, settle 3 %; the sigh bubble rises {L + 2}-{L + 22} and pops (bubble >= 1)")

def s16():
    sid = "16"; f0, f1 = fr(sid); L = G(71)
    a, b = d("head_topdown_open", "frog1", "top-down macro: his head in the mud, two eye bumps up, eyes open"), d("eyes_retract", "frog1", "the eye bumps sunk flush with the mud, lids closed")
    t1, t2, ld = d("tumble_a", "leaf", "the oak leaf (cast_C) tumbling, face up"), d("tumble_b", "leaf", "the leaf tumbling, edge on"), d("land_on_f1", "leaf", "the leaf lying on his head like a blanket")
    k = [hold(f0, a), K(f0, mudpop=0.0)] + tw(sid, "frog1", L, a, b, n=7, over=0.0, kind="eyes", why="'CLOSED': the eyes sink in")
    Ll = L + 32
    lf = [K(f0, drawing=[t1, t2], cycle_on=6, drawing_b=t1, blend=0.0, dy=-760.0, dx=60.0), K(Ll - 30, dy=-760.0, dx=60.0),
          K(Ll, ease="out_cubic", dy=0.0, dx=0.0, why="drifts down from the top edge")] + swap(sid, "leaf", Ll, ld, settle=4.0, sn=4)
    MOVES.append(dict(sid=sid, actor="leaf", ch="dy", start=Ll - 30, L=Ll, kind="slide"))
    k += chan(sid, "frog1", "mudpop", Ll + 22, Ll + 32, 0.0, 1.0, "out_cubic", "one mud bubble swells and pops", kind="fx")
    beat(sid, 71, L, "frog1", "tween", "the two eye bumps sink flush with the mud, lids close (7 f)", gag="G9", minor=True, target=b)
    beat(sid, 73, Ll, "leaf", "swap", "the leaf lands on his head like a blanket (32 f after the eyes; 'EYES')", gag="G9", minor=True, target=ld, anchored=False)
    shot(sid, camera=cam(sid), actors={"frog1": A(f0, k), "leaf": A(f0, lf)}, loops=[loop("actor:leaf", "rot_add", f0, Ll, 20.0, 36, why="the leaf rocks as it drifts")])
    note(sid, f0, "all", "OPEN top-down on the two eye bumps; soft push 1.00 -> 1.04")
    note(sid, L - 7, "frog1", f"'CLOSED' (S {S(71)}): eyes sink {L - 7}-{L} (blend)")
    note(sid, Ll - 30, "leaf", f"the leaf drifts in from the top edge {Ll - 30}-{Ll} (out_cubic, 2 tumble drawings 6 f each, rocking), lands {Ll} on 'EYES' (S {S(73)}); dip 4 px; a mud bubble pops {Ll + 22}-{Ll + 32}; still into the pause")

# ====================================================================== FROG 2 KEEPS GOING 17-21 (B)
def s17():
    sid = "17"; f0, f1 = fr(sid); Lu = S(76) + 1; L = G(79)
    a, b, c = d("crouch_34R", "frog2", "frog 2 low 3/4 right in a shaft of sun"), d("look_up_smile", "frog2", "same, looking up at the rim, smiling"), d("footflag", "frog2", "one hind leg straight out sideways, orange toes spread (the foot-flag key; `toe` 0-1 = the one small circle of the foot)")
    k = [hold(f0, a), K(f0, toe=0.0)] + tw(sid, "frog2", Lu, a, b, n=8, over=0.03, why="'SEC-ond': looks up and smiles")
    k += tw(sid, "frog2", L, b, c, n=5, over=0.0, kind="flag", why="'GO-ing': the leg goes out") + chan(sid, "frog2", "toe", L, L + 6, 0.0, 1.0, "in_out_cubic", "one small circle", kind="flag")
    k += tw(sid, "frog2", L + 11, c, b, n=5, over=0.0, kind="flag", why="the leg comes back")
    ks, l1 = osc("crowd", "jaw", f0, L, 0.25, 1.0, 12, "shouting", whole=False)
    l1 = zloop("actor:crowd", "jaw", f0, L, 0.375, 12, phase=0.0, why="shouting (to a zero at the stall)"); l2 = loop("actor:crowd", "jaw", L + 8, f1, 0.375, 12, why="shouting resumes")
    cr = [hold(f0, "row_far_small"), K(f0, ease="step", jaw=0.625, sac=1.0)]
    d("row_far_small", "crowd", "the crowd small and back-lit above, shouting (jaw)")
    beat(sid, 76, Lu, "frog2", "tween", "he looks up at the rim and smiles", target=b)
    beat(sid, 79, L, "frog2", "tween", "the foot-flag: leg out (5 f), one circle (6 f), back (5 f)", gag="G10", target=c)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "crowd": A(f0, cr)}, loops=[l1, l2, breath("frog2", f0, Lu - 8, 3.0, 96), breath("frog2", L + 11, f1, 3.0, 96)])
    note(sid, f0, "all", "OPEN on frog 2 crouched in the sun shaft, breathing; the crowd small above shouting; soft push 1.00 -> 1.04")
    note(sid, Lu - 8, "frog2", f"'SEC-ond' (S {S(76)}): looks up and smiles {Lu - 8}-{Lu}")
    note(sid, L - 5, "frog2", f"'GO-ing' (S {S(79)}): THE WAVE (16 f): leg out {L - 5}-{L}, toe circle {L}-{L + 6}, back {L + 6}-{L + 11}; above, every mouth stalls half open {L}-{L + 8} (8 f, so it reads; the 1 f stall of the brief would not show)")

def s18():
    sid = "18"; f0, f1 = fr(sid); Lj = B(81); Lh = G(82)
    c0, lp_, sp, pe = (d("crouch_profileL", "frog2", "crouched at the wall foot, profile left (placed at dx 380, dy 180 from the splat spot)"),
                       d("leap_profileL", "frog2", "the leap: stretched long, legs trailing, profile left (rigid, moved on the arc)"),
                       d("splat_starfish", "frog2", "face-first flat starfish on the wall"), d("splat_peel", "frog2", "same, the belly and legs starting to peel off the wall"))
    k = [hold(f0, c0, dx=380.0, dy=180.0)] + swap(sid, "frog2", Lj, lp_, wind=8.0, wn=4, base=180.0, why="'JUMPED': launch") + [K(Lj, dx=380.0)]
    k += arc(Lj + 1, Lh - 1 - Lj, (380, 172), (210, -260), (0, 0), "the leap arc to the wall")
    k += swap(sid, "frog2", Lh, sp, why="'HIT': splat") + tw(sid, "frog2", Lh + 20, sp, pe, n=10, over=0.0, why="starts to peel")
    k += [K(Lh + 13, dy=0.0), K(f1 + 6, ease="in_cubic", dy=36.0, why="slides down the wall slowly")]
    MOVES.append(dict(sid=sid, actor="frog2", ch="dy", start=Lh + 13, L=f1, kind="slide"))
    beat(sid, 81, Lj, "frog2", "swap", "launch from the crouch (wind-up 8 px down, 6 f)", target=lp_)
    beat(sid, 82, Lh, "frog2", "swap", "splat: face-first starfish on the wall; 1 f 10 px bump; held 8 f still", gag="G11", target=sp)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k)}, shake=[dict(f=Lh, kind="bump", frames=1, dx=-10.0, dy=0.0)], loops=[breath("frog2", f0, Lj - 8, 3.0, 96)])
    note(sid, f0, "frog2", "OPEN crouched at the foot of the wall (dx 380, dy 180 from the splat spot), breathing; soft pull 1.03 -> 1.00")
    note(sid, Lj - 6, "frog2", f"'JUMPED' (S {S(81)}): wind-up dy +8 {Lj - 4}-{Lj - 1} (starts 13 f after the cut: the word is 18 f in); launch swap {Lj}; the rigid leap drawing flies a high arc to the wall {Lj + 1}-{Lh - 1} (per-frame dx/dy, uniform t = gravity)")
    note(sid, Lh, "frog2", f"'HIT' (S {S(82)}): splat swap {Lh} + a 1-frame 10 px bump of the camera; dead still 8 f+; peel {Lh + 10}-{Lh + 20}; slides down 36 px {Lh + 13}-cut (in_cubic)")

def s19():
    sid = "19"; f0, f1 = fr(sid); L = G(87)
    d("fall_back_belly", "frog2", "falling back off the wall toward us, belly to the lens, legs up (rigid; dy down + `near` 0-1 = 1.0 -> 1.25 toward the lens)")
    a, b = d("peer_over_small", "c1", "C1 small at the rim, peering over"), d("nod_told_you", "c1", "C1 head down (the slow 'told you' nod)")
    k = [hold(f0, "fall_back_belly")] + gravity("dy", f0, 32, 0.0, 900.0, "falls toward us and out the bottom, t squared") + gravity("near", f0, 32, 0.0, 1.0)
    c1 = [hold(f0, a)] + tw(sid, "c1", L, a, b, n=14, over=0.0, why="'DOWN': the slow nod") + tw(sid, "c1", L + 14, b, a, n=14, over=0.0)
    beat(sid, 87, L, "c1", "tween", "C1 nods once, slowly ('told you'): 14 f down, 14 up", gag="G11b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "c1": A(f0, c1)})
    note(sid, f0, "frog2", f"OPEN on the cut ('fell', S {S(85)}): the rigid fall drawing drops toward the lens and out the bottom {f0}-{f0 + 32} (dy 0 -> 900, near 0 -> 1, t-squared); the wet print stays on the wall; soft push 1.00 -> 1.03")
    note(sid, L - 14, "c1", f"'DOWN' (S {S(87)}): C1's slow nod {L - 14}-{L} down, {L}-{L + 14} up; hold {f1 - L - 14} f")

def s20():
    sid = "20"; f0, f1 = fr(sid); La = B(90); Ls = G(91); Ll = G(92)
    c0, ls, sk, fl = (d("crouch_puddle_34", "frog2", "crouched in the drip puddle under the wet print, side medium"), d("launch_side", "frog2", "coiled deep to jump: haunches up, eyes on the top of the wall, toes in the drip"),
                      d("skid_tip", "frog2", "the launch foot skidding out in the drip, body tipping backward into the air (rigid)"), d("flip_midair", "frog2", "mid-flip, belly up, legs flailing (rigid; turned by rot_add)"))
    k = [hold(f0, c0), K(f0, rot_add=0.0)] + tw(sid, "frog2", La, c0, ls, n=12, over=0.03, why="'a-GAIN': coils to jump")
    k += swap(sid, "frog2", Ls, sk, why="'SLIPPED': the foot skids") + [K(Ls, dy=0.0, dx=0.0), K(Ll - 1, ease="out_cubic", dy=-260.0, dx=110.0, why="pops up and back, slowing to the top")]
    k += swap(sid, "frog2", Ll, fl, why="'LAND-ed': flips") + [K(Ll, rot_add=0.0), K(Ll + 24, ease="in_cubic", rot_add=-200.0)] + gravity("dy", Ll, 24, -260.0, 1000.0, "drops out of the frame bottom, t squared")
    beat(sid, 90, La, "frog2", "tween", "he coils deep to jump again", target=ls)
    beat(sid, 91, Ls, "frog2", "swap", "the launch foot skids in the drip, he pops up tipping backward", gag="G12", target=sk)
    beat(sid, 92, Ll, "frog2", "swap", "mid-flip, belly up, legs flailing; drops out of the frame bottom (24 f)", gag="G12", target=fl)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k)}, loops=[breath("frog2", f0, La - 14, 3.0, 96), loop("bg:drip", "fall", f0, f1, 1.0, 40, kind="saw", why="a drop falls from the print every 40 f")])
    note(sid, f0, "frog2", f"OPEN crouched in the puddle, breathing; the print drips (saw 40 f); soft pull 1.03 -> 1.00")
    note(sid, La - 12, "frog2", f"'a-GAIN' (S {S(90)}): coils {La - 12}-{La} (blend, settle 3 %); held ready")
    note(sid, Ls, "frog2", f"'SLIPPED' (S {S(91)}): skid swap {Ls}; the rigid drawing pops up and back {Ls}-{Ll - 1} (dy -260, dx +110, out_cubic)")
    note(sid, Ll, "frog2", f"'LAND-ed' (S {S(92)}): flip swap {Ll}; turns -200 deg and drops out the bottom {Ll}-{Ll + 24} (t-squared); {f1 - Ll - 24} f of empty wall and drip before the cut")

def s21():
    sid = "21"; f0, f1 = fr(sid); L = f0 + 21
    a, b = d("bellyup_topdown", "frog2", "top-down: belly-up in the mud, all four legs in the air"), d("bellyup_footflag", "frog2", "same, one hind leg out sideways, toes spread (`toe` = the circle)")
    k = [hold(f0, a), K(f0, toe=0.0)] + tw(sid, "frog2", L, a, b, n=5, over=0.0, kind="flag", why="the upside-down wave") + chan(sid, "frog2", "toe", L, L + 6, 0.0, 1.0, kind="flag") + tw(sid, "frog2", L + 11, b, a, n=5, over=0.0, kind="flag")
    beat(sid, 95, L, "frog2", "tween", "from his back he foot-flags at the crowd (16 f), 21 f after the cut ('BACK' is the cut)", gag="G12b", minor=True, target=b, anchored=False)
    shot(sid, camera=cam(sid, kind="locked"), actors={"frog2": A(f0, k)})
    note(sid, f0, "frog2", f"OPEN belly-up (the cut on 'BACK', S {S(95)}, is the landing); LOCKED camera, nothing moves (deadpan) except the wave: leg out {L - 5}-{L}, circle {L}-{L + 6}, back {L + 6}-{L + 11}; hold {f1 - L - 11} f")

# ====================================================================== THE CROWD GETS LOUDER 22-24 (A)
def s22():
    sid = "22"; f0, f1 = fr(sid); L = G(99)
    a, b = d("row_shout_low_red", "crowd", "the whole rim from low, the sun lower and redder, shouting"), d("balloon_round2", "crowd", "same, every sac ballooned (C1's like a beach ball); bodies lean back a touch")
    c0, c1, c2 = d("shout_34", "c4", "C4 shouting on the rim"), d("lifted", "c4", "C4's sac bigger than his whole body, lifting him off the rim, feet down (paddle A)"), d("lifted_b", "c4", "same, feet paddling (paddle B)")
    k2, l2 = shout_loops("crowd", f0, L - 8)
    cr = [hold(f0, a), K(f0, sac=1.0)] + k2 + tw(sid, "crowd", L, a, b, n=4, wind=0.06, wn=6, over=0.05, sn=6, kind="sac")
    cr += [K(L - 10, sac=1.0), K(L - 4, ease="in_out_cubic", sac=0.85, why="inhale"), K(L, ease="out_cubic", sac=2.15), K(L + 6, ease="in_out_cubic", sac=2.0)]
    MOVES.append(dict(sid=sid, actor="crowd", ch="sac", start=L - 10, L=L, kind="sac"))
    k3, l3 = shout_loops("crowd", L + 6, f1, jaw=(0.5, 1.0), sacp=0.05)
    cr += k3
    c4 = [hold(f0, c0), K(f0, sac=1.0, dy=0.0)] + tw(sid, "c4", L, c0, c1, n=4, wind=0.06, wn=6, over=0.04, sn=6, kind="sac")
    c4 += [K(L - 10, sac=1.0), K(L - 4, ease="in_out_cubic", sac=0.85), K(L, ease="out_cubic", sac=2.7), K(L + 6, ease="in_out_cubic", sac=2.6)]
    c4 += [K(L + 8, ease="step", drawing=[c1, c2], cycle_on=4, drawing_b=c1, blend=0.0)] + chan(sid, "c4", "dy", L + 2, L + 22, 0.0, -60.0, "in_out_cubic", "rises 60 px off the rim", kind="rise")
    beat(sid, 99, L, "crowd", "tween", "every sac balloons on the same frame (inhale wind-up 6 f, 4 f out_cubic, settle)", gag="G13", target=b)
    beat(sid, 99, L, "c4", "tween", "C4's sac outgrows his body; he lifts 60 px over 20 f, feet paddling (4 f a drawing)", gag="G13", target=c1)
    shot(sid, camera=cam(sid), actors={"crowd": A(f0, cr), "c4": A(f0, c4)}, loops=l2 + l3)
    note(sid, f0, "all", "OPEN on the whole rim shouting (jaw loop, sac +-0.08); soft push 1.00 -> 1.03")
    note(sid, L - 10, "all", f"'LOUD-er' (S {S(99)}): loops stop on a zero at {L - 8}; inhale (sac 1 -> 0.85, blend -0.06) {L - 10}-{L - 4}; balloon {L - 4}-{L} (sac 2.15 / C4 2.7, out_cubic), settle by {L + 6}; C4 paddles (lifted / lifted_b, 4 f each) and rises 60 px {L + 2}-{L + 22}; the shout resumes on the balloons")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = G(103)
    a, b, c = d("shout_on_c1", "c2", "C2 on C1's head, shouting down into the pit"), d("look_down_c1", "c2", "same, eyes and head turned down to C1 (waiting for the nod)"), d("sac_deflate_slow", "c2", "same, face falling (no like)")
    d("still_lids_half", "c1", "C1 under him, lids half, dead still")
    Ls = S(100) + 1
    k = [hold(f0, a), K(f0, sac=0.6)] + chan(sid, "c2", "sac", Ls - 4, Ls, 0.6, 1.2, "out_cubic", "'STOP!': the sac pumps", kind="sac")
    k += tw(sid, "c2", L, a, b, n=10, over=0.03, kind="eyes", why="'STU-pid': looks down at C1 for the like")
    k += [K(L + 9, sac=1.2), K(L + 29, ease="in_out_cubic", sac=0.1, why="the sac slowly deflates")] + tw(sid, "c2", L + 23, b, c, n=14, over=0.0, why="the face falls")
    MOVES.append(dict(sid=sid, actor="c2", ch="sac", start=L + 9, L=L + 29, kind="sac"))
    beat(sid, 103, L, "c2", "tween", "C2 looks down at C1, waiting for the nod; C1 does not move", gag="G13b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"c2": A(f0, k, mouth=talk(sid, "c2", f0, f1)), "c1": A(f0, [hold(f0, "still_lids_half")])},
         loops=[zloop("actor:c2", "sac", Ls + 4, L - 10, 0.08, 12, why="sac pulses while he shouts")])
    note(sid, f0, "all", "OPEN close: C2 shouting (mouth from the voice), C1 under him DEAD STILL the whole shot (no breath, no blink); soft pull 1.04 -> 1.00")
    note(sid, Ls - 4, "c2", f"'STOP!' (S {S(100)}): sac pumps 0.6 -> 1.2 {Ls - 4}-{Ls}, pulses to {L - 10}")
    note(sid, L - 10, "c2", f"'STU-pid' (S {S(103)}): eyes and head turn down to C1 {L - 10}-{L}; nothing; sac deflates 1.2 -> 0.1 {L + 9}-{L + 29} (in_out, 20 f) as the face falls {L + 9}-{L + 23}")

def s24():
    sid = "24"; f0, f1 = fr(sid); L = G(105)
    a, b = d("ring_balloon", "crowd", "the whole rim from high over the pit, a ring of ballooned sacs, shouting"), d("lean_in", "crowd", "the whole rim leaning in, sacs pressing out over the lip")
    c0, c1 = d("crouch_small_34", "frog2", "frog 2 small and calm at the bottom"), d("look_up_calm", "frog2", "same, looking up at them, calm")
    k2, l2 = shout_loops("crowd", f0, L - 8, jaw=(0.5, 1.0), sacp=0.05)
    cr = [hold(f0, a), K(f0, sac=2.0)] + k2 + tw(sid, "crowd", L, a, b, n=8, over=0.03, why="'im-POSS-ible': the rim leans in")
    k3, l3 = shout_loops("crowd", L + 8, f1, jaw=(0.5, 1.0), sacp=0.05)
    Lf = L + 30
    fr2 = [hold(f0, c0)] + tw(sid, "frog2", Lf, c0, c1, n=10, over=0.0, why="looks up, calm")
    beat(sid, 105, L, "crowd", "tween", "the whole rim leans in at once (8 f, settle 3 %)", gag="G13c", minor=True, target=b)
    beat(sid, 105, Lf, "frog2", "tween", "frog 2 looks up at them, calm (30 f later)", target=c1, anchored=False)
    shot(sid, camera=cam(sid), actors={"crowd": A(f0, cr + k3), "frog2": A(f0, fr2)}, loops=l2 + l3 + [breath("frog2", f0, f1, 2.0, 96)])
    note(sid, f0, "all", "OPEN high over the pit: the ring of balloons shouting, frog 2 small and breathing; soft push 1.00 -> 1.04 toward him")
    note(sid, L - 8, "crowd", f"'im-POSS-ible' (S {S(105)}): the rim leans in {L - 8}-{L} (blend, settle 3 %); frog 2 looks up {Lf - 10}-{Lf}; hold {f1 - Lf} f")

# ====================================================================== THE ESCAPE 25-29 (B)
def s25():
    sid = "25"; f0, f1 = fr(sid); L = G(108)
    a, b = d("lockin_crouch_34L", "frog2", "extreme close, low: tight low crouch, back legs coiled, chin down"), d("lockin_slits", "frog2", "same, pupils narrowed to slits, brows flat (`glint` 0-1 = one eye glint)")
    k = [hold(f0, a), K(f0, glint=0.0, dy=0.0)] + chan(sid, "frog2", "dy", S(107), S(107) + 14, 0.0, 5.0, "in_out_cubic", "'DID-n't': coils 5 px lower", kind="coil")
    k += tw(sid, "frog2", L, a, b, n=6, over=0.0, kind="eyes", why="'STOP': pupils to slits") + chan(sid, "frog2", "glint", L + 2, L + 8, 0.0, 1.0, "out_cubic", "the eye glint", kind="fx")
    beat(sid, 108, L, "frog2", "tween", "pupils narrow to slits, brows flatten; a glint 2 f later", gag="G14", target=b)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k)}, loops=[breath("frog2", f0, f1, 1.5, 80)])
    note(sid, f0, "frog2", "OPEN on the lock-in crouch, breath 1.5 px; soft push 1.00 -> 1.02")
    note(sid, S(107), "frog2", f"'DID-n't' (S {S(107)}): coils 5 px lower {S(107)}-{S(107) + 14}; 'STOP' (S {S(108)}): slits {L - 6}-{L}, glint {L + 2}-{L + 8}; still {f1 - L - 8} f")

def s26():
    sid = "26"; f0, f1 = fr(sid)
    c0 = d("coil_below", "frog2", "at the bottom edge, coiled, face up (worm's-eye up the wall)")
    hs = [d("jump_h1", "frog2", "in flight a third of the way up the wall, stretched"), d("jump_h2", "frog2", "in flight half way up, stretched further"), d("jump_h3", "frog2", "in flight two-thirds up; the crowd's faces at the top edge")]
    Ls = [G(111), G(112), G(113)]
    k = [hold(f0, c0)]
    for h, L in zip(hs, Ls):
        k += swap(sid, "frog2", L, h, settle=30.0, sn=10, sease="out_cubic") + [K(L + 10, dy=0.0), K(L + 30, ease="out_cubic", dy=-12.0), K(L + 31, ease="step", dy=0.0)]
        SWAPS[-1]["end"] = L + 10
    k[-1] = K(f1 + 10, ease="out_cubic", dy=-14.0)
    beat(sid, 111, Ls[0], "frog2", "swap", "jump 1: a third of the way up (swap; arrives 30 px low and rises into place, 10 f)", gag="G15", minor=True, target=hs[0])
    beat(sid, 112, Ls[1], "frog2", "swap", "jump 2: half way", gag="G15", minor=True, target=hs[1])
    beat(sid, 113, Ls[2], "frog2", "swap", "jump 3: two-thirds (on the 'a' of 'again': 'GAIN' is 11 f before the cut)", gag="G15", minor=True, target=hs[2])
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k)}, loops=[breath("frog2", f0, Ls[0] - 6, 2.0, 80)])
    note(sid, f0, "frog2", "OPEN coiled at the bottom edge; soft push 1.00 -> 1.03")
    note(sid, Ls[0], "frog2", f"three swaps up the wall: {Ls[0]} ('HARD-er' S {S(111)}), {Ls[1]} ('HIGH-er' S {S(112)}), {Ls[2]} ('a-gain' {S(113)}); each lands 30 px low and rises into place over 10 f (out_cubic), then drifts 12 px higher (the hang) until the next")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = G(115)
    lv, up, dn = d("row_balloon_tele", "crowd", "the row on a long lens, sacs ballooned, heads level"), d("heads_up", "crowd", "every head tilted up (following his rise)"), d("heads_down", "crowd", "every head tilted down (following his fall)")
    seq = [(L - 18, lv, up, 9), (L - 9, up, dn, 9), (L, dn, up, 9), (L + 10, up, dn, 10)]
    k = [hold(f0, lv), hold(f0, lv, part="c2"), K(f0, sac=2.0)]
    for Lx, a, b, n in seq:
        k += tw(sid, "crowd", Lx, a, b, n=n, over=0.0, kind="eyes") + tw(sid, "crowd", Lx + 4, a, b, n=n, over=0.0, part="c2", kind="eyes")
    beat(sid, 115, L, "crowd", "tween", "every head tracks his arc: up, down, UP on 'a-GAIN', down (9-10 f each); C2 4 f late", gag="G15b", minor=True, target=up)
    shot(sid, camera=cam(sid), actors={"crowd": A(f0, k)}, loops=[loop("actor:crowd", "sac", f0, f1, 0.04, 30, why="sacs breathe")])
    note(sid, f0, "crowd", "OPEN on the row (long lens), heads level, sacs ballooned and silent; soft pull 1.03 -> 1.00")
    note(sid, L - 27, "crowd", f"heads up {L - 27}-{L - 18}, down {L - 18}-{L - 9}, up {L - 9}-{L} ('a-GAIN' S {S(115)}), down {L}-{L + 10}; the part `c2` follows the same chain 4 f late; hold {f1 - L - 14} f")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = G(119)
    a, b = d("head_up_lit_34L", "frog2", "at the bottom edge, head up into the sun, rim-lit"), d("silhouette_stretch", "frog2", "his stretched silhouette, rigid; placed on the arc by `arc` 0-1 (from the bottom edge, across the sun disc, to the rim)")
    r0, r1 = d("rim_silhouettes", "crowd", "the crowd as silhouettes on the rim line"), d("heads_back", "crowd", "the silhouettes, every head tilted back")
    k = [hold(f0, a), K(f0, arc=0.0, dy=0.0)] + [K(L - 19, dy=0.0), K(L - 1, ease="in_out_cubic", dy=14.0, why="the 18 f wind-up: coils 14 px")]
    k += swap(sid, "frog2", L, b, why="'JUMP': the arc") + [K(L, dy=0.0)]
    pa = [0.4 * (1 - (1 - i / 40) ** 3) + 0.6 * inout(i / 40) for i in range(41)]
    k += [K(L + i, ease="linear", arc=round(v, 4)) for i, v in enumerate(pa)]
    k[-41]["why"] = "one slow arc across the sun (40 f): a launch, slow over the disc, easing onto the rim (0.4 out_cubic + 0.6 in_out, keyed every frame)"
    MOVES.append(dict(sid=sid, actor="frog2", ch="arc", start=L, L=L + 40, kind="arc"))
    MOVES.append(dict(sid=sid, actor="frog2", ch="dy", start=L - 19, L=L - 1, kind="windup"))
    Lh = L + next(i for i, v in enumerate(pa) if v >= 0.5) + 2
    k2, l2 = shout_loops("crowd", f0, L - 30, jaw=(0.5, 1.0), sacp=0.05)
    cr = [hold(f0, r0), K(f0, sac=2.0)] + k2 + tw(sid, "crowd", Lh, r0, r1, n=8, over=0.03, why="every head tilts back as he crosses the sun")
    beat(sid, 119, L, "frog2", "swap", "MAIN TURN: the silhouette leaves the bottom edge and crosses the sun in one slow arc (40 f in_out); 18 f wind-up; crowd loops frozen 30 f before", gag="G16a", target=b)
    beat(sid, 119, Lh, "crowd", "tween", "every head tilts back in sync as he crosses the disc", target=r1, anchored=False)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "crowd": A(f0, cr)}, loops=l2 + [breath("frog2", f0, L - 20, 2.0, 80)])
    note(sid, f0, "all", "OPEN low into the sun: frog 2 at the bottom edge, head up; the silhouettes shouting; soft push 1.00 -> 1.05 into the sun")
    note(sid, L - 30, "all", f"FREEZE before the main turn: the crowd's loops end on a zero at {L - 30}; frog 2's breath ends {L - 20}; 'LAST' (S {S(118)}) .. the wind-up coils him 14 px {L - 19}-{L - 1}")
    note(sid, L, "frog2", f"'JUMP' (S {S(119)}): swap to the silhouette {L}; arc 0 -> 1 {L}-{L + 40} (keyed every frame: off the edge with a push, slow across the disc, easing onto the rim on the cut); heads tilt back {Lh - 8}-{Lh}, 2 f after he crosses the middle of the disc")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = G(123)
    di, ld = d("drop_in", "frog2", "falling in from above the frame, legs reaching down (rigid)"), d("land_still_aura", "frog2", "landed on the rim between C1 and C4, chin up, lids half: dead still (the aura); `drop` 0-1 = the drop sliding off his toe")
    a1, b1 = d("heads_back_openmouth", "c1", "C1 head back, mouth hanging open (watching the sky)"), d("stare_down", "c1", "C1 mouth open, eyes dropped to frog 2 beside him")
    a4, b4 = d("heads_back_openmouth", "c4", "C4 the same"), d("stare_down", "c4", "C4 eyes dropped to frog 2")
    k = [hold(f0, di), K(f0, dy=-900.0, drop=0.0), K(L - 12, dy=-900.0)] + gravity("dy", L - 12, 12, -900.0, 0.0, "drops in from the top, t squared")
    k += swap(sid, "frog2", L, ld, settle=10.0, sn=9, why="'OUT': lands; 3 f squash-dip, 6 f settle") + chan(sid, "frog2", "drop", L + 26, L + 46, 0.0, 1.0, "in_cubic", "one drop slides off his toe", kind="fx")
    c1 = [hold(f0, a1)] + tw(sid, "c1", L + 11, a1, b1, n=8, over=0.0, kind="eyes"); c4 = [hold(f0, a4)] + tw(sid, "c4", L + 11, a4, b4, n=8, over=0.0, kind="eyes")
    beat(sid, 123, L, "frog2", "swap", "he lands between them and goes dead still", gag="G16a2", minor=True, target=ld)
    beat(sid, 123, L + 11, "c1", "tween", "C1 and C4's eyes drop to him, mouths hanging open (react 3 f after)", target=b1, react=True, anchored=False)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "c1": A(f0, c1), "c4": A(f0, c4)},
         loops=[breath("frog2", L + 20, f1, 1.5, 120), loop("bg:grass", "sway", f0, f1, 1.0, 70, why="the breeze in the grass")])
    note(sid, f0, "all", "OPEN on the rim: C1 and C4 heads back, mouths open (no blinks: shocked); the grass sways; soft pull 1.03 -> 1.00")
    note(sid, L - 12, "frog2", f"'OUT' (S {S(123)}): drops in from above {L - 12}-{L} (t-squared), lands {L} (dip 10 px, back over 9 f); then nothing but a 1.5 px breath from {L + 20}; the drop slides off his toe {L + 26}-{L + 46}")
    note(sid, L + 3, "c1/c4", f"their eyes drop to him {L + 3}-{L + 11} (together)")

# ====================================================================== THE RIM AFTER 30-38 (C)
def s30():
    sid = "30"; f0, f1 = fr(sid); L = G(127)
    a1, b1 = d("profileR_balloon", "c1", "C1 in profile, sac ballooned"), d("empty_bag", "c1", "C1 face fallen, sac hanging like an empty bag (`sac` -0.5; `bag.rot` swings it)")
    a, b = d("row_profile_balloon", "crowd", "the row in profile, every sac ballooned (C4 lifted 60 px)"), d("deflate", "crowd", "the row, sacs empty, mouths still open (C2's too)")
    c1 = [hold(f0, a1), K(f0, sac=2.0)] + tw(sid, "c1", L, a1, b1, n=6, over=0.0, kind="sac", ease="in_cubic") + chan(sid, "c1", "sac", L - 6, L, 2.0, -0.5, "in_cubic", "deflates", kind="sac")
    cr = [hold(f0, a), K(f0, sac=2.0, **{"c4.dy": -60.0})] + tw(sid, "crowd", L, a, b, n=6, over=0.0, kind="sac", ease="in_cubic") + chan(sid, "crowd", "sac", L - 6, L, 2.0, 0.0, "in_cubic", "every sac deflates", kind="sac")
    cr += [K(L + 2, **{"c4.dy": -60.0})] + gravity("c4.dy", L + 2, 6, -60.0, 0.0, "C4 drops back onto his feet")
    beat(sid, 127, L, "crowd", "tween", "every sac deflates on the same frame (6 f in_cubic); C4 drops back onto his feet; C1's sac hangs like an empty bag", gag="G16b", target=b)
    shot(sid, camera=cam(sid), actors={"c1": A(f0, c1), "crowd": A(f0, cr)},
         loops=[zloop("actor:crowd", "sac", f0, L - 10, 0.04, 40, why="balloons breathe"), zloop("actor:c1", "sac", f0, L - 10, 0.04, 40), loop("actor:c1", "bag.rot", L, f1, 9.0, 22, decay=3.0, why="the empty bag swings twice and settles")])
    note(sid, f0, "all", "OPEN on the row in profile, balloons still up and silent (sac breathing +-0.04 on 40 f); soft push 1.00 -> 1.03")
    note(sid, L - 6, "all", f"'SI-lent' (S {S(127)}): every sac 2 -> 0 (C1 -> -0.5) {L - 6}-{L} in_cubic; C4 falls 60 px {L + 2}-{L + 8}; C1's bag swings (9 deg, 22 f, dying) from {L}; hold {f1 - L} f")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = G(130)
    a, b = d("crouch_34L_rim", "frog2", "frog 2 near on the rim, low 3/4 left, nose to nose with C1"), d("footflag_34L", "frog2", "the foot-flag at C1, point-blank, smiling (`toe` = the circle)")
    d("frozen_empty_sac", "c1", "C1 behind, frozen, empty sac")
    h6, p6, f6 = d("hop_in", "c6", "C6 airborne from the left edge (rigid)"), d("double_take", "c6", "C6 landed behind them, looking into the empty pit"), d("double_take_f2", "c6", "C6 same, eyes on frog 2")
    Lc = f0 + 24
    c6 = [hold(f0, h6, dx=-320.0, dy=-80.0)] + arc(Lc - 8, 8, (-320, -80), (-160, -140), (0, 0), "hops in late from the left") + swap(sid, "c6", Lc, p6, settle=5.0, sn=6)
    Le = G(131) + 2
    c6 += tw(sid, "c6", Le, p6, f6, n=6, over=0.0, kind="eyes", why="looks at frog 2") + tw(sid, "c6", Le + 11, f6, p6, n=6, over=0.0, kind="eyes", why="and at the pit again (double take)")
    k = [hold(f0, a), K(f0, toe=0.0)] + tw(sid, "frog2", L, a, b, n=6, over=0.0, kind="flag", why="the wave at point-blank") + chan(sid, "frog2", "toe", L, L + 5, 0.0, 1.0, kind="flag") + tw(sid, "frog2", L + 10, b, a, n=5, over=0.0, kind="flag")
    beat(sid, 130, L, "frog2", "tween", "frog 2 foot-flags at C1, point-blank; C1 does not wave back", gag="G16c", target=b)
    beat(sid, 131, Le, "c6", "tween", "C6 (who hopped in late) looks at frog 2, then at the pit again (double take, 6 f a look)", gag="G16c", minor=True, target=f6)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "c1": A(f0, [hold(f0, "frozen_empty_sac")]), "c6": A(f0, c6)}, loops=[breath("frog2", f0, L - 8, 2.5, 96)])
    note(sid, f0, "all", "OPEN near on frog 2, C1 frozen behind (dead still, no blink); soft pull 1.03 -> 1.00")
    note(sid, Lc - 8, "c6", f"C6 hops in late from the left {Lc - 8}-{Lc}, lands looking into the pit (dip 5 px)")
    note(sid, L - 6, "frog2", f"'be-LIEVE' (S {S(130)}): THE WAVE: leg out {L - 6}-{L}, circle {L}-{L + 5}, back {L + 5}-{L + 10}")
    note(sid, Le - 6, "c6", f"'IT' (S {S(131)}): C6's eyes to frog 2 {Le - 6}-{Le}, back to the pit {Le + 5}-{Le + 11}; hold {f1 - Le - 11} f")

def s32():
    sid = "32"; f0, f1 = fr(sid); L = B(136)
    a, b = d("open_eyes_34R", "c1", "C1 close, slightly high, eyes open now, asking straight"), d("lean_curious", "c1", "same, leaning in, brows up (curious, not angry)")
    k = [hold(f0, a)] + tw(sid, "c1", L, a, b, n=12, why="'THAT': leans in, brows up")
    beat(sid, 136, L, "c1", "tween", "he leans in, brows up (12 f, no overshoot)", target=b)
    shot(sid, camera=cam(sid), actors={"c1": A(f0, k, mouth=talk(sid, "c1", f0, f1))}, loops=[breath("c1", f0, f1, 2.0, 120)])
    note(sid, f0, "c1", "QUIET. OPEN close on C1, mouth from the voice ('How did you do that?'); soft push 1.00 -> 1.03")
    note(sid, L - 12, "c1", f"'THAT' (S {S(136)}): leans in {L - 12}-{L}")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = B(139)
    d("calm_up_34L", "frog2", "frog 2 low close, calm, looking up"); ln = d("lean_in_curious", "crowd", "the crowd's faces leaning in from the top and right edges, curious (`lean` 0 = out of frame, 1 = in)")
    cr = [hold(f0, ln), K(f0, lean=0.0)] + chan(sid, "crowd", "lean", L - 12, L, 0.0, 1.0, "in_out_cubic", "'HEAR': they lean in from the edges", kind="lean")
    beat(sid, 139, L, "crowd", "chan", "the crowd's heads lean in from the top and right edges (12 f)", ch="lean", v=1.0)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, [hold(f0, "calm_up_34L")]), "crowd": A(f0, cr, mouth=talk(sid, "crowd", L - 2, f1))}, loops=[breath("frog2", f0, f1, 2.0, 110)])
    note(sid, f0, "frog2", "QUIET. OPEN low close on frog 2, calm, breathing; soft pull 1.03 -> 1.00")
    note(sid, L - 12, "crowd", f"'HEAR' (S {S(139)}): the faces lean in {L - 12}-{L}; their mouths move with 'hear us?'")

def s34():
    sid = "34"; f0, f1 = fr(sid); L = B(144)
    a, b = d("calm_34R", "frog2", "eye level 3/4 close, calm"), d("smile_warm", "frog2", "a slow warm smile, lids soften")
    beat(sid, 144, L, "frog2", "tween", "a slow warm smile (12 f)", target=b)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, [hold(f0, a)] + tw(sid, "frog2", L, a, b, n=12))}, loops=[breath("frog2", f0, f1, 2.0, 110)])
    note(sid, L - 12, "frog2", f"QUIET. 'SMILED' (S {S(144)}): smile {L - 12}-{L}; breath; soft push 1.00 -> 1.03")

def s35():
    sid = "35"; f0, f1 = fr(sid); L = B(149)
    a, b = d("profileL_foot_lifting", "frog2", "low profile close, front foot just lifting"), d("foot_to_tympanum", "frog2", "the front foot resting gently on his round eardrum")
    beat(sid, 149, L, "frog2", "tween", "his front foot rises and rests on the eardrum (12 f)", target=b)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, [hold(f0, a)] + tw(sid, "frog2", L, a, b, n=12))}, loops=[breath("frog2", f0, f1, 2.0, 110)])
    note(sid, L - 12, "frog2", f"QUIET. 'EARS' (S {S(149)}): the foot rises to the eardrum {L - 12}-{L}; then still into the pause; soft pull 1.03 -> 1.00")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = B(152)
    a, b = d("face_up_34L", "frog2", "slightly high 3/4, face up, smiling"), d("head_shake_warm", "frog2", "same, warm eyes (head turn = `head.yaw` -1..1, +-10 deg)")
    c0, c1 = d("soft_behind", "c3", "C3 soft behind him, pity face"), d("wonder", "c3", "C3 brows lifted: wonder")
    k = [hold(f0, a), K(f0, **{"head.yaw": 0.0})] + tw(sid, "frog2", L, a, b, n=10)
    k += [K(L, **{"head.yaw": 0.0}), K(L + 10, ease="in_out_cubic", **{"head.yaw": -1.0}), K(L + 20, ease="in_out_cubic", **{"head.yaw": 0.8}), K(L + 30, ease="in_out_cubic", **{"head.yaw": 0.0})]
    MOVES.append(dict(sid=sid, actor="frog2", ch="head.yaw", start=L, L=L + 30, kind="shake"))
    Lc = L + 30
    beat(sid, 152, L, "frog2", "tween", "a small warm head shake (2 swings, 10 f each), still smiling", target=b)
    beat(sid, 152, Lc, "c3", "tween", "behind, C3's pity turns to wonder (30 f later)", target=c1, anchored=False)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k), "c3": A(f0, [hold(f0, c0)] + tw(sid, "c3", Lc, c0, c1, n=10))}, loops=[breath("frog2", f0, L - 10, 2.0, 110)])
    note(sid, L - 10, "frog2", f"QUIET. 'DEAF' (S {S(152)}): warm eyes {L - 10}-{L}; head.yaw 0 -> -1 -> 0.8 -> 0 {L}-{L + 30}; C3 brows lift {Lc - 10}-{Lc}; soft push 1.00 -> 1.03")

def s37():
    sid = "37"; f0, f1 = fr(sid); L = B(155)
    d("sit_lookup_smile_34L", "frog2", "worm's-eye: frog 2 sitting, looking up, smiling (memory)"); d("row_shout_memory", "crowd", "the row as he saw it, mid-shout (silent: jaws move)")
    k2, l2 = shout_loops("crowd", f0, f1, jaw=(0.4, 1.0), per=16, sacp=0.05, sacper=16)
    light = [dict(f=f0, shaft=0.0), dict(f=L, shaft=0.0), dict(f=L + 40, ease="in_out_cubic", shaft=1.0)]
    beat(sid, 155, L, "light", "light", "the gold shaft starts its slow sweep across the wall (40 f)", ch="shaft", v=0.0)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, [hold(f0, "sit_lookup_smile_34L")]), "crowd": A(f0, [hold(f0, "row_shout_memory"), K(f0, sac=1.0)] + k2)},
         light=light, loops=l2 + [breath("frog2", f0, f1, 2.0, 110)])
    note(sid, f0, "all", "QUIET (memory). OPEN worm's-eye: frog 2 smiling up, the row mid-shout (slower jaw loop, 16 f); soft pull 1.03 -> 1.00")
    note(sid, L, "light", f"'TIME' (S {S(155)}): light `shaft` 0 -> 1 {L}-{L + 40} (in_out): the gold shaft slides across the wall behind him")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = B(160)
    a, b = d("face_up_34", "frog2", "high from the rim: his face shining up"), d("smile_shine", "frog2", "the smile widens (`shine` 0-1 = the catch-lights growing)")
    k = [hold(f0, a), K(f0, shine=0.0)] + tw(sid, "frog2", L, a, b, n=11) + chan(sid, "frog2", "shine", L - 4, L + 6, 0.0, 1.0, "in_out_cubic", "catch-lights grow", kind="fx")
    beat(sid, 160, L, "frog2", "tween", "his smile widens, catch-lights grow", target=b)
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, k)}, loops=[breath("frog2", f0, f1, 2.0, 110)])
    note(sid, L - 12, "frog2", f"QUIET (memory). 'CHEER-ing' (S {S(160)}): smile widens {L - 12}-{L}, catch-lights {L - 4}-{L + 6}; soft push 1.00 -> 1.03")

# ====================================================================== THE PAYOFF 39-41 (A)
def s39():
    sid = "39"; f0, f1 = fr(sid)
    d("balloon_round1", "c4", "11's last frame, re-lit cold: C4 ballooned, shouting"); d("row_shout_low", "crowd", "11's row, re-lit cold, shouting")
    k2, l2 = shout_loops("crowd", f0, f1)
    k4, l4 = osc("c4", "jaw", f0, f1, 0.5, 1.0, 10, "shouting", whole=False)
    shot(sid, camera=cam(sid), actors={"c4": A(f0, [hold(f0, "balloon_round1"), K(f0, sac=2.0)] + k4), "crowd": A(f0, [hold(f0, "row_shout_low"), K(f0, sac=1.0)] + k2)},
         loops=l2 + [l4, loop("actor:c4", "sac", f0, f1, 0.05, 10)])
    note(sid, f0, "all", "NO BEAT: 11's frame, cold, complete at the cut; the same shout loops as 11 (row jaw 12 f, C4 jaw 10 f, sacs pulse); the same soft push 1.00 -> 1.03 about (540, 660)")

def s40():
    sid = "40"; f0, f1 = fr(sid)
    d("watch_up_34R", "frog2", "low close in the cold light, watching their mouths")
    shot(sid, camera=cam(sid), actors={"frog2": A(f0, [hold(f0, "watch_up_34R")], blinks=[f0 + 26])}, loops=[breath("frog2", f0, f1, 2.0, 110)])
    note(sid, f0, "frog2", f"QUIET. NO BEAT: complete at the cut; one blink {f0 + 26}; breath; soft pull 1.02 -> 1.00")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = G(170)
    d("balloon_round1_cheer", "c4", "11's frame re-lit stadium gold: C4 brows and mouth corners UP (cheering)"); d("row_cheer_low", "crowd", "11's row re-lit gold, brows and mouth corners up (no waving legs: lead decision 2)")
    k2, l2 = shout_loops("crowd", f0, f1)
    k4, l4 = osc("c4", "jaw", f0, f1, 0.5, 1.0, 10, "cheering", whole=False)
    light = [dict(f=f0, bloom=0.0), dict(f=L - 12, bloom=0.0), dict(f=L, ease="in_out_cubic", bloom=1.0)]
    beat(sid, 170, L, "light", "light", "the gold rises a step more and the sun bloom swells behind the row (12 f)", gag="PAY", ch="bloom", v=1.0)
    shot(sid, camera=cam(sid), actors={"c4": A(f0, [hold(f0, "balloon_round1_cheer"), K(f0, sac=2.0)] + k4), "crowd": A(f0, [hold(f0, "row_cheer_low"), K(f0, sac=1.0)] + k2)},
         light=light, loops=l2 + [l4, loop("actor:c4", "sac", f0, f1, 0.05, 10)])
    note(sid, f0, "all", "The cut on 'KEEP' is the flip (same poses as 39, brows/mouths up, gold); the same loops and the same soft push as 11 and 39")
    note(sid, L - 12, "light", f"'GO-ing' (S {S(170)}): light `bloom` 0 -> 1 {L - 12}-{L} (in_out); hold into the 1.15 s pause")

# ====================================================================== THE MORAL 42-47 (C)
def s42():
    sid = "42"; f0, f1 = fr(sid); Lm = B(175); Le = B(178)
    d("lookup_34L", "climber", "the climber at the bottom of her pit, looking up, 3/4 left")
    acts = {"climber": A(f0, [hold(f0, "lookup_34L")])}
    for aid, L in (("man", Lm), ("woman", Le), ("grey", Le + 4)):
        d("lean_over", aid, f"the {aid} leaning over the rim, from below (`lean` 0 = hidden behind the rim, 1 = leaning over)")
        acts[aid] = A(f0, [hold(f0, "lean_over"), K(f0, lean=0.0)] + chan(sid, aid, "lean", L - 12, L, 0.0, 1.0, "in_out_cubic", "leans over the rim (12 f)", kind="lean"))
    beat(sid, 175, Lm, "man", "chan", "the big man leans over the rim first (12 f)", ch="lean", v=1.0)
    beat(sid, 178, Le, "woman", "chan", "the woman and (4 f later) the grey man lean over on either side", ch="lean", v=1.0)
    shot(sid, camera=cam(sid), actors=acts, loops=[breath("climber", f0, f1, 2.5, 120), breath("man", Lm + 10, f1, 2.0, 130), breath("woman", Le + 10, f1, 2.0, 120, 1.0)])
    note(sid, f0, "climber", "QUIET. OPEN worm's-eye beside the climber, the rim empty; breath; soft pull 1.03 -> 1.00")
    note(sid, Lm - 12, "people", f"'PEO-ple' (S {S(175)}): the man leans over {Lm - 12}-{Lm}; 'EDGE' (S {S(178)}): the woman {Le - 12}-{Le}, the grey man {Le - 8}-{Le + 4}")

def s43():
    sid = "43"; f0, f1 = fr(sid); L = B(186)
    a, b = d("chin_on_arms_34R", "man", "the big man at the rim, chin on his crossed forearms"), d("slow_say", "man", "same, head heavier, eyes half shut")
    k = [hold(f0, a), K(f0, lids=0.0)] + tw(sid, "man", L, a, b, n=12) + slowblink(L + 10, 6, 2, 6)
    beat(sid, 186, L, "man", "tween", "he says it slowly: head heavy, eyes half shut", target=b)
    shot(sid, camera=cam(sid), actors={"man": A(f0, k, mouth=talk(sid, "man", f0, f1))}, loops=[breath("man", f0, f1, 2.0, 130)])
    note(sid, f0, "man", f"QUIET. mouth from the voice ('telling you it's too deep'); 'DEEP' (S {S(186)}): head heavier {L - 12}-{L}; slow blink {L + 10}-{L + 24}; soft push 1.00 -> 1.03")

def s44():
    sid = "44"; f0, f1 = fr(sid); L = B(190)
    d("tilt_pity_34R", "woman", "the woman near, head tilted, pity"); a, b = d("eyes_shut_34L", "grey", "the grey man behind, eyes shut"), d("shake_head", "grey", "same, mouth set (head turn = `head.yaw`)")
    g = [hold(f0, a), K(f0, **{"head.yaw": 0.0})] + tw(sid, "grey", L, a, b, n=10)
    g += [K(L, **{"head.yaw": 0.0}), K(L + 12, ease="in_out_cubic", **{"head.yaw": -1.0}), K(L + 24, ease="in_out_cubic", **{"head.yaw": 1.0}), K(L + 34, ease="in_out_cubic", **{"head.yaw": 0.0})]
    MOVES.append(dict(sid=sid, actor="grey", ch="head.yaw", start=L, L=L + 34, kind="shake"))
    beat(sid, 190, L, "grey", "tween", "the grey man's slow head shake (2 swings, 12 f), eyes shut", target=b)
    shot(sid, camera=cam(sid), actors={"woman": A(f0, [hold(f0, "tilt_pity_34R")], mouth=talk(sid, "woman", f0, WORDS[188]["f1"] + 2)),
                                       "grey": A(f0, g, mouth=talk(sid, "grey", WORDS[189]["f0"] - 2, f1))}, loops=[breath("woman", f0, f1, 2.0, 120), breath("grey", f0, L - 10, 2.0, 130)])
    note(sid, f0, "both", "QUIET. the woman's mouth on 'too hard', the grey man's on 'too late'; soft pull 1.03 -> 1.00")
    note(sid, L - 10, "grey", f"'LATE' (S {S(190)}): mouth sets {L - 10}-{L}; head.yaw 0 -> -1 -> 1 -> 0 {L}-{L + 34}")

def s45():
    sid = "45"; f0, f1 = fr(sid); L1 = B(193); L2 = B(196)
    a, b, c = d("profileL_face_up", "climber", "low profile close at the wall, face up to the voices"), d("eyes_to_wall", "climber", "same, eyes (then head) turned to the wall"), d("hands_on_wall", "climber", "both ball hands flat on the wall: the first hold")
    k = [hold(f0, a)] + tw(sid, "climber", L1, a, b, n=10, kind="eyes") + tw(sid, "climber", L2, b, c, n=12)
    beat(sid, 193, L1, "climber", "tween", "she looks away from the rim to the wall (10 f)", target=b)
    beat(sid, 196, L2, "climber", "tween", "both ball hands go flat on the wall (12 f)", target=c)
    shot(sid, camera=cam(sid), actors={"climber": A(f0, k)}, loops=[breath("climber", f0, f1, 2.5, 120)])
    note(sid, L1 - 10, "climber", f"QUIET. 'VOICE' (S {S(193)}): eyes to the wall {L1 - 10}-{L1}; 'EARS' (S {S(196)}): hands flat on the wall {L2 - 12}-{L2}; soft push 1.00 -> 1.03")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = B(200); Ll = B(204)
    d("climb_1_34", "climber", "high from the rim: climbing toward us, one hold"); d("climb_2", "climber", "one hold higher (new drawing)")
    k = [hold(f0, "climb_1_34"), K(f0, dy=0.0)] + swap(sid, "climber", L, "climb_2", settle=18.0, sn=10, sease="out_cubic", why="'STOP': pulls up a hold")
    light = [dict(f=f0, sunline=0.0), dict(f=Ll - 16, sunline=0.0), dict(f=Ll, ease="in_out_cubic", sunline=1.0)]
    beat(sid, 200, L, "climber", "swap", "she pulls up one hold higher (swap; the body arrives 18 px low and rises into place over 10 f)", target="climb_2")
    beat(sid, 204, Ll, "light", "light", "the sunrise line slides down the wall onto her face (16 f)", ch="sunline", v=1.0)
    shot(sid, camera=cam(sid), actors={"climber": A(f0, k)}, light=light, loops=[breath("climber", f0, f1, 2.5, 110)])
    note(sid, L, "climber", f"QUIET. 'STOP' (S {S(200)}): swap to climb_2 {L}, dy +18 -> 0 over 10 f; 'WRONG' (S {S(204)}): light `sunline` 0 -> 1 {Ll - 16}-{Ll}; soft pull 1.03 -> 1.00")

def s47():
    sid = "47"; f0, f1 = fr(sid); L = B(210)
    d("elbows_on_rim", "climber", "low at fern height: her elbows on the rim, face in the dawn"); d("rise_out", "climber", "rising chest-up out of the pit into the sun, smiling (new drawing)")
    d("still_34L_small", "frog2", "frog 2 small and still on the rim, watching (`lids` = his one slow blink)")
    k = [hold(f0, "elbows_on_rim"), K(f0, dy=0.0)] + swap(sid, "climber", L, "rise_out", settle=30.0, sn=12, sease="out_cubic", why="'CLIMB': she rises out")
    fr2 = [hold(f0, "still_34L_small"), K(f0, lids=0.0)] + slowblink(L + 20, 6, 2, 6)
    beat(sid, 210, L, "climber", "swap", "she rises chest-up out of the pit (swap; arrives 30 px low, rises into place over 12 f)", target="rise_out")
    shot(sid, camera=cam(sid), actors={"climber": A(f0, k), "frog2": A(f0, fr2)}, loops=[breath("climber", f0, f1, 2.5, 120), breath("frog2", f0, f1, 1.5, 110)])
    note(sid, L, "all", f"QUIET. 'CLIMB' (S {S(210)}): swap to rise_out {L}, dy +30 -> 0 over 12 f; frog 2's one slow blink {L + 20}-{L + 34}; then still to the card (push 1.00 -> 1.04 runs to the cut)")

FUNCS = [globals()["s%d" % k] for k in range(1, 48)]
for fn in FUNCS: fn()

# ---------------------------------------------------------------- blinks (3 f shut), none on shocked or shut faces
NO_BLINK = {("2", "frog2"), ("2", "frog1"), ("3", "frog2"), ("3", "frog1"), ("5", "crowd"), ("6", "crowd"), ("8", "c1"), ("8", "c6"), ("9", "c3"), ("9", "crowd_bg"),
            ("10", "c5"), ("11", "c4"), ("13", "crowd"), ("14", "frog1"), ("15", "frog1"), ("16", "frog1"), ("18", "frog2"), ("19", "frog2"), ("20", "frog2"),
            ("21", "frog2"), ("23", "c1"), ("25", "frog2"), ("26", "frog2"), ("27", "crowd"), ("28", "frog2"), ("28", "crowd"), ("29", "c1"), ("29", "c4"),
            ("29", "frog2"), ("30", "c1"), ("30", "crowd"), ("31", "c1"), ("31", "c6"), ("43", "man"), ("44", "grey"), ("46", "climber"), ("47", "frog2"), ("47", "climber"), ("40", "frog2")}
BLINK_ACT = {"frog1", "frog2", "c1", "c2", "c3", "c4", "c6", "man", "woman", "climber", "worm"} - {"worm"}
for sid, sh in shots.items():
    for aid, Aa in sh["actors"].items():
        if aid not in BLINK_ACT or (sid, aid) in NO_BLINK or Aa.get("blinks"): continue
        if SHOT[sid]["f1"] - SHOT[sid]["f0"] < 70: continue
        bl = autoblink(sid, aid, first=0.4 if aid in ("frog2", "c1", "climber", "man", "c4") else 0.62)
        if bl: Aa["blinks"] = [dict(f=b, frames=3, half=False) for b in bl]; note(sid, bl[0], aid, "blink (3 f shut)" + ("" if len(bl) == 1 else f" and {bl[1:]}"))

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-10",
            rules="small changes = eased in-betweens of named drawings (drawing -> drawing_b, blend 0 -> 1, in_out_cubic 8-14 f; eye slides 4-12 f; "
                  "sacs 4-6 f; wind-up = blend dips below 0; settle = blend overshoots 1 and eases back over 8 f); big changes = 1-frame swaps with a dy "
                  "wind-up/settle (position only) or the Director's cuts; falls and arcs move one rigid drawing; all actors on ones; mouths on a 2-frame grid; "
                  "gags land S+1 on the stressed vowel, other beats S-1; no size pops, no shake (one 1 f bump in 18), hard cuts only; end = the standard end card")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- checks through the real timeline, every frame
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = [w for w in tl.warn if "not in the shot list" not in w]
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
def rest(a, pre):
    d_, db, bl = a.get(pre + "drawing"), a.get(pre + "drawing_b"), a.get(pre + "blend")
    if isinstance(d_, list) or d_ is None: return None
    bl = 0.0 if bl is None else bl
    if bl <= 1e-9: return ("rest", d_)
    if bl >= 1 - 1e-9: return ("rest", db)
    return ("mid", d_, db)
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None
    if b["kind"] == "tween":
        pre = (b["part"] + ".") if b["part"] else ""
        ov_ = next((t["over"] for t in TWEENS if t["sid"] == sid and t["actor"] == b["actor"] and t["part"] == b["part"] and t["b"] == b["target"] and t["L"] == b["L"]), 0.0)
        for f in range(max(f0, b["L"] - 14), f1):
            a = ast(sid, b["actor"], f); r_ = rest(a, pre)
            if ov_ and a.get(pre + "drawing_b") == b["target"] and (a.get(pre + "blend") or 0) >= 1 + ov_ - 0.002: got = f; break
            if not ov_ and r_ and r_[0] == "rest" and r_[1] == b["target"]: got = f; break
    elif b["kind"] == "swap":
        for f in range(max(f0 + 1, b["L"] - 14), f1):
            if ast(sid, b["actor"], f).get("drawing") == b["target"] and ast(sid, b["actor"], f - 1).get("drawing") != b["target"]: got = f; break
    elif b["kind"] in ("chan", "lids"):
        for f in range(max(f0, b["L"] - 14), f1):
            v = ast(sid, b["actor"], f).get(b["ch"])
            if v is not None and abs(v - b["v"]) < 1e-3: got = f; break
    elif b["kind"] == "chanb":
        for f in range(max(f0, b["L"] - 14), f1):
            if (ast(sid, b["actor"], f).get("blend") or 0) >= 0.995: got = f; break
    elif b["kind"] == "light":
        for f in range(max(f0, b["L"] - 14), f1):
            v = tl.state(f)["light"].get(b["ch"], 0)
            if (b["v"] and v >= 0.999 * b["v"]) or (not b["v"] and f >= b["L"] and tl.state(f + 1)["light"].get(b["ch"], 0) > v): got = f; break
    elif b["kind"] == "cam":
        for f in range(max(f0, b["L"] - 14), f1):
            if abs(tl.state(f + 1)["camera"].get("pan_y", 0) - tl.state(f)["camera"].get("pan_y", 0)) > 1e-6: got = f; break
    else: got = b["L"]
    S_ = b["S"]
    if not b["anchored"]: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["gag"] and b["gag"] != "PAY": lo, hi = S_, S_ + 3
    elif b["react"]: lo, hi = S_ - 3, S_ + 4
    else: lo, hi = S_ - 3, S_ + 1
    if b["kind"] in ("cam", "start"): lo, hi = S_ - 3, S_ + 1
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"], minor=b["minor"],
                     what=b["what"], anchored=b["anchored"], ok=got is not None and lo <= got <= hi))
bad_land = [x for x in land if not x["ok"]]
errors, jumps, bigsteps, stills, px_steps = [], [], [], [], []
cycles = {(sid, aid, ch[:-len("drawing")]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] for ch, v in k.items() if ch.endswith("drawing") and isinstance(v, list)}
swapf = {(w["sid"], w["actor"], w["L"]) for w in SWAPS}
last = {}; prev = None; run = 0; pid = None; prevst = None
def sig(st_):
    cm = st_["camera"]; parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in cm.items()))]
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str(st_["bg"]))
    return parts
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); continue
    if f >= END: continue
    sid = str(st_["id"])
    for aid, a in st_["actors"].items():
        pres = {""} | {k[:-len("drawing")] for k in a if k.endswith(".drawing")}
        for pre in pres:
            key = (sid, aid, pre); r = rest(a, pre); bl = a.get(pre + "blend")
            if key in last and last[key][0] == f - 1 and (sid, aid, pre) not in cycles and (sid, aid, f) not in swapf:
                pr = last[key][1]
                if r and pr and r[0] == "rest" and pr[0] == "rest" and r[1] != pr[1]: jumps.append((sid, aid, pre or "-", f, pr[1], r[1]))
                if r and pr and r[0] == "mid" and pr[0] == "rest" and pr[1] not in (r[1], r[2]): jumps.append((sid, aid, pre or "-", f, pr[1], r[1:]))
                pbl = last[key][2]
                if isinstance(bl, float) and isinstance(pbl, float) and abs(bl - pbl) > 0.5 and a.get(pre + "drawing_b") == last[key][3]: bigsteps.append((sid, aid, pre or "-", f, round(pbl, 3), round(bl, 3)))
            last[key] = (f, r, bl, a.get(pre + "drawing_b"))
        if prevst and str(prevst["id"]) == sid and aid in prevst["actors"]:
            pa = prevst["actors"][aid]
            for ch in ("dx", "dy"):
                dd = abs((a.get(ch) or 0) - (pa.get(ch) or 0))
                if dd > 80: px_steps.append((sid, aid, ch, f, round(dd, 1)))
    s = sig(st_)
    if prev is not None and s == prev and sid == pid: run += 1
    else:
        if run >= 20: stills.append((pid, f - run - 1, f - 1, run + 1))
        run = 0
    prev, pid, prevst = s, sid, st_
LAD = dict(pose=(8, 14), eyes=(4, 12), sac=(4, 8), nod=(16, 64), flag=(5, 6))
tw_len = [(t["sid"], t["actor"], t["part"], t["kind"], t["n"]) for t in TWEENS if t["kind"] in LAD and not (LAD[t["kind"]][0] <= t["n"] <= LAD[t["kind"]][1])]
edge = []
for t in TWEENS + MOVES + SWAPS:
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]; st0 = t["start"]
    if st0 <= f0 + 1: continue                      # continuing from the cut (falls, slides, loops) or drawn into the opening picture
    if st0 - f0 < 15 or f1 - st0 < 24: edge.append((t["sid"], t["actor"], t.get("part") or t.get("ch") or t.get("b") or "-", st0, "starts lf %d / %d before the cut" % (st0 - f0, f1 - st0)))
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
quiet_over = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS if t["sid"] in QUIET and (t["over"] or t["wind"])]
minor_loud = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS for b in BEATS if b["minor"] and b["sid"] == t["sid"] and b["L"] == t["L"] and b["actor"] == t["actor"] and (t["wind"] or t["over"] > 0.03)]
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"]))
            for t in TWEENS:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["L"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
gl = sorted([x for x in land if x["gag"] and x["shown"]], key=lambda x: x["shown"])
gag_close = [(a["shot"], a["gag"], a["shown"], b["shot"], b["gag"], b["shown"]) for a, b in zip(gl, gl[1:]) if 0 < b["shown"] - a["shown"] < 15 and a["shot"] == b["shot"] and a["gag"] != b["gag"]]
mouth_shots = sorted({sid for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() if Aa.get("mouth")}, key=int)
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), tweens=len(TWEENS), swaps=len(SWAPS), moves=len(MOVES), drawings=len(STATES),
              drawings_added=sorted("%s:%s:%s" % (k[0], k[1], k[2]) for k, v in STATES.items() if v["add"]), landing_problems=bad_land,
              minor_gags_not_subtle=minor_loud, frames_evaluated=TOTAL, evaluation_errors=errors[:5], undeclared_jumps=jumps[:40], blend_steps_over_0_5=bigsteps[:40],
              px_steps_over_80=px_steps[:40], tween_lengths_off_ladder=tw_len, edge_moves=edge, size_keys_on_actors=size_keys, overshoot_in_quiet=quiet_over,
              blinks_badly_placed=blink_bad, still_runs_20f=stills, gags_within_15f=gag_close, mouth_shots=mouth_shots, timeline_warnings=warns, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "drawings_added")}, indent=0, default=str, ensure_ascii=False))
print("ADD drawings:", len(report["drawings_added"]))

# ---------------------------------------------------------------- swaps per artist: every drawing change a viewer sees
SWAPCOUNT = {"A": 0, "B": 0, "C": 0}; PERSHOT = {}; SPLIT = {}
by_shot_ids = {}
for (sid_, who_, i_) in STATES: by_shot_ids.setdefault(sid_, set()).add((who_, i_))
for sid in ORDER:
    if sid not in ALL: continue
    s = SH[sid]; n = 0; lastd = {}
    for f in range(s.f0, s.f1):
        for aid, A_ in s.actors.items():
            a = s.actor_state(A_, f)
            for k, v in a.items():
                if not (k == "drawing" or k.endswith(".drawing") or k == "drawing_b" or k.endswith(".drawing_b")): continue
                bl = a.get(k.replace("drawing_b", "blend").replace("drawing", "blend"), 0) or 0
                shown = v if not k.endswith("drawing_b") else (v if bl > 0 else None)
                kk = (aid, k)
                if kk in lastd and shown is not None and lastd[kk] is not None and shown != lastd[kk] and not k.endswith("drawing_b"): n += 1
                if shown is not None: lastd[kk] = shown
    tws = sum(1 for t in TWEENS if t["sid"] == sid and t["kind"] != "nod"); sws = sum(1 for w in SWAPS if w["sid"] == sid)
    PERSHOT[sid] = (sws, tws); SWAPCOUNT[SHOT[sid]["batch"]] += sws + tws; SPLIT.setdefault(SHOT[sid]["batch"], [0, 0, 0]); SPLIT[SHOT[sid]["batch"]][0] += sws; SPLIT[SHOT[sid]["batch"]][1] += tws
for sid in ORDER:
    if sid in ALL: SPLIT[SHOT[sid]["batch"]][2] += len(by_shot_ids.get(sid, ()))
json.dump(dict(per_artist=SWAPCOUNT, split_swaps_inbetweens_drawings=SPLIT, per_shot=PERSHOT), open(os.path.join(HERE, "swapcount.json"), "w"), indent=1)
print("drawing changes (swaps + eased in-betweens) per artist:", SWAPCOUNT, "split [1-frame swaps, eased in-betweens, drawings]:", SPLIT)

# ---------------------------------------------------------------- beats.md
by_shot = {}
for (sid, who, i), v in STATES.items(): by_shot.setdefault(sid, []).append((who, i, v["what"], v["add"]))
MD = ["# two_frogs: beats (Choreographer, 2026-12-10)", "",
      "Written by `work/choreo/make_beats_full.py` -> `beats_full.json` (read by `build/timeline.py`: default for `shotlist_full.json`, or `TWOFROGS_BEATS`). "
      f"Shot list {SLJ.get('version')}; voice v1; 5087 frames; end card from {END} (no beats: the standard card). Frames are global, 60 fps. Self-check: `work/choreo/selfcheck_full.json`.", "",
      "## How to read st['actors'][id] (all three Artists)", "",
      "- **Drawings.** `drawing` = the drawing to show; `drawing_b` + `blend` = an eased in-between: draw `lerp(params(drawing), params(drawing_b), blend)` "
      "(eyes, lids, pupils, brows, mouth corners, head yaw/pitch, a leg out, the sac). `blend` runs about -0.08 (wind-up, away from B) to 1.06 (settle, past B): "
      "extrapolate, do not clamp. `drawing == drawing_b` or `blend == 0`: draw `drawing` as it is. Ids are per shot and actor (the same id in two shots = the same pose redrawn for that camera).",
      "- **Big changes** (hops, landings, launch, splat, skid, flip, falls, the climb, the rise out) are a 1-frame change of `drawing` (no blend). "
      "Each swap may come with a wind-up and a settle on `dy` (px, position only: no size keys anywhere).",
      "- **dx, dy** = screen px added to the actor's placed position (whole rigid drawing). Arcs (1, 5, 8, 18, 31) are keyed every frame.",
      "- **Eyes lead the head**: in a glance (`kind` eyes, or the look-ups in 2, 12, 17), draw the pupils at `min(1, 1.4 x blend)` and the head at `blend`.",
      "- **Channels**: `sac` (crowd vocal sac: 0 rest, 1 shout, 2 balloon, C4 2.6-2.7 = bigger than his body, -0.5 = C1's empty bag; a row actor may carry `cK.sac` for one frog); "
      "`jaw` 0..1 (shouting mouth opening, crowd rows, looped); `mouth` 'talk' / 'open' / 'o' / None (None = the drawing's own mouth; speakers only); `lids` 0 open .. 1 shut (slow blinks); "
      "`blink` True = shut (3 f, `eyes` = 'closed'); `head.yaw` -1..1 (+-10 deg head turn: shakes in 10, 36, 44); `cK.up` 0..1.06 (shot 4: head K raised over the rim); "
      "`cK.dy` px (shot 30: C4 dropping); `lean` 0..1 (33, 42: hidden -> leaning in); `depth` 0..1 (3: fall into the pit, draw scale 1.0 -> 0.6 toward the ring centre); "
      "`near` 0..1 (19: toward the lens, scale 1.0 -> 1.25); `arc` 0..1 (28: progress along the silhouette's arc, bottom edge -> across the sun disc -> the rim); "
      "`toe` 0..1 (the foot-flag's one small circle of the toes, while the leg is out); `rot_add` deg (20 flip, leaves); `bag.rot` deg (30 C1's bag swing); "
      "`glint` (25), `shine` (38), `bubble` (15: rises, pops at 1), `mudpop` (16), `splash` (14), `drop` (29) all 0..1.",
      "- **Light** (`st['light']`): `shaft` (37), `bloom` (41), `sunline` (46), 0..1. **bg** loops: `ferns.sway` (1), `drip.fall` (20, saw), `grass.sway` (29).",
      "- **Camera** through `scenelib.camera(c, st)`: soft drift on every shot (keys outside the shot, so it moves on the cut); `pan_x` tracking in 1 (ground x = -pan_x, foreground ferns -1.6 pan_x); "
      "`pan_y` crane in 6 (0 -> -2600 over the tall wall drawing); locked in 21; one 1-frame 10 px bump in 18 (`st['shake']`).",
      "- **Breath** is a dy loop (1.5-3 px, 80-130 f) already added into `dy`; blinks are 3 frames shut, never on shocked or shut faces.", ""]
for batch, title in (("A", "Artist A: shots 4-11, 22-24, 39-41"), ("B", "Artist B: shots 12-21, 25-29"), ("C", "Artist C: shots 1-3, 30-38, 42-47")):
    MD += [f"## {title}  ({SPLIT[batch][2]} drawings; {SPLIT[batch][0]} one-frame swaps + {SPLIT[batch][1]} eased in-betweens)", ""]
    for sid in ORDER:
        if sid not in ALL or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]
        MD += [f"### Shot {sid}  f{s['f0']}-{s['f1'] - 1}  \"{s['words']}\"", "", "| actor | drawing id | what |", "|---|---|---|"]
        for who, i, what, add in by_shot.get(sid, []): MD.append(f"| {who} | `{i}`{' (NEW)' if add else ''} | {what} |")
        MD += [""] + [f"- f{f} {who}: {what}" for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0])] + [""]
MD += ["## Where the shot list's timing was not honoured", "",
       "- Every beat moved from the Director's word start + 1 to the stressed vowel (S + 1 for gags, S - 1 for the rest): table below.",
       "- 1: an extra land/launch on 'FROGS' (24) so they are not in the air for 62 f; the camera tracks only while they fly.",
       "- 4, 5: heads rise over the rim (8 f out_cubic + 6 % settle on position), not 0 -> 110 % size pops (no size pops on figures).",
       "- 6: the crowd's eyes widen on the second 'DEEP' (600), after the crane, not on the first 'deep' (503) when the crowd is not in frame; frog 1 gulps on the first.",
       "- 9: two background nods, not three (three do not fit between the blink and the cut).",
       "- 12-13: frog 1 nods from 'EV-ery' (1299; 'believed' is 2 f after the cut); frog 2's look is 30 f after the nod lands, not on the same frame.",
       "- 16: the eye sink is on 'CLOSED' (1542), not 'his'; the leaf lands 32 f later (1574).",
       "- 17: look-up and smile on 'SEC-ond' (1667), the wave on 'GO-ing' (1728); the crowd's mouths stall 8 f (a 1 f stall does not read).",
       "- 18: a crouch drawing opens the shot (`crouch_profileL`, NEW) so the leap launches on 'JUMPED' and flies 39 f to the wall.",
       "- 20: on 'a-GAIN' he coils (`launch_side` = the ready pose); the skid and pop-up on 'SLIPPED'; the flip on 'LAND-ed', out of frame by 2083.",
       "- 23: C2's look lands on 'STU-pid' (2341), the deflate starts 9 f later and ends 5 f before the cut.",
       "- 26: jump 3 lands on the 'a' of 'again' (2650): the stressed 'GAIN' (2661) is 11 f before the cut.",
       "- 27: four head moves of 9-10 f (up, down, UP on 'a-GAIN' 2714, down), not 12 f, to clear the cut.",
       "- 29: C1 and C4 look down at him (NEW `stare_down`) 3-11 f after the landing; frog 2 falls in on a NEW `drop_in` drawing.",
       "- 31: C6 hops in 24 f after the cut (`hop_in`), the double take is 6 f a look ('IT' 3153 and back), the last look starts 24 f before the cut.",
       "- 41: the bloom lands on 'GO-ing' S+1 (4012).", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {(x['gag'] or '') + (' minor' if x['minor'] else '')} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
open(os.path.join(ROOT, "beats.md"), "w", encoding="utf-8").write("\n".join(MD) + "\n")
print("wrote beats_full.json + beats.md;", len(BEATS), "beats,", len(STATES), "drawings")
