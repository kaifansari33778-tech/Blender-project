"""Choreographer: one_year_king FULL video (shotlist_full.json full-v1, 59 story shots + end card, frames 0-6487, end card from 6286), 2026-12-11.
Writes ../../beats_full.json, ../../beats.md (drawings per shot per artist, mapped onto build/cast_king.py), work/choreo/selfcheck_full.json and
swapcount.json; checks every landing through build/timeline.py and evaluates the timeline on every frame 0-6487.

Started from video/two_frogs/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 25). Method for THIS video (lead's brief, 2026-12-11):
  * SMALL changes (faces, glances, hands, a head turn under ~30 deg, a lean, a nod, a prop in the hand) are EASED IN-BETWEENS of named drawings:
    drawing = A, drawing_b = B, blend 0 -> 1 (in_out_cubic 8-14 f; eye slides 6-12 f); wind-up (blend dips below 0) on main gags only; settle
    (blend overshoots 1 and eases back over 8 f). The Artist draws lerp of the drawings' cast_king PARAMETERS (yaw, pitch, look, the arm hand
    points of the two POSES); the expression changes on the frame blend crosses 0.5.
  * BIG changes (a costume change, a stance or view change, a different person) are 1-frame swaps to a new full drawing (with a dy settle, position
    only) or the Director's cuts. Props that travel (the crown, the glass) are rigid and move on progress channels or rot_add.
  * Landing: gags L = S + 1 where S = the onset of the STRESSED VOWEL (read by hand on two bands of the voice: table OV); other beats L = S - 1.
  * The locked throne-room camera (7, 10, 16, 20, 22, 26, 29, 34, 38, 56) has ONE key and never moves. Every other shot has a soft drift.
  * Every actor on ones; mouths on a 2-frame grid from the voice; blinks 3 f only on open eyes (never wide/shocked, crying, happy-shut, asleep);
    breath dy loops 2-3 px; the Year Glass `sand` channel follows each king's year and is 0 on every last day.
  * Quiet shots (44-59): no wind-up, no overshoot, 10-14 f moves, soft settles.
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
END = 6286; TOTAL = 6488
QUIET = {str(k) for k in range(44, 60)} | {"14", "15"}
LOCKED = {"7", "10", "16", "20", "22", "26", "29", "34", "38", "56"}
sys.path.insert(0, os.path.join(ROOT, "build"))
import cast_king as CK
EYES_OPEN = {"dot", "half", "side", "lidded", "kind", "heavy", "down"}      # blinkable eye kinds (cast_king EXPRESSIONS)

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read on lo60/hi60 (vow.py)
OV = {
    3: (31, "KING-dom: k 27-30, i 31"),
    6: (131, "be-COME: b 116, e 121, k 127-130, o 131"),
    11: (245, "EV-er: e 245 (opens on the vowel)"),
    16: (341, "DAY: d 338-340, ay 341"),
    24: (556, "NEW: hedge: n and the vowel at one level 552-567; n taken as 552-555. Frame check"),
    27: (608, "CHO-sen: ch 603-607, o 608"),
    29: (668, "ONE: hedge: w glide 663-667, uh 668 (flat level to 678). Landed S+2 = 16 f after the cut"),
    34: (740, "AN-ything: a 740"),
    38: (868, "FEASTS: f 856-867, ea 868"),
    40: (969, "SER-vants: s 941-953 and 958-968, er 969"),
    45: (1076, "DAY: d 1073-1075, ay 1076"),
    50: (1173, "a-CROSS: a 1161-1164, k 1166-1171, r, o 1173"),
    62: (1397, "a-LONE: a 1388-1393, l, o 1397 (flat level). Frame check"),
    73: (1693, "KING: k 1688-1692, i 1693"),
    76: (1727, "SAME: s 1721-1726, ay 1727"),
    83: (1865, "DRINK-ing: d/r 1862-1864, i 1865"),
    90: (2049, "THINK: th 2041-2048, i 2049"),
    93: (2085, "END: e 2085 (opens on the vowel)"),
    98: (2184, "CAME: k 2179-2183, ay 2184"),
    105: (2318, "CRY-ing: k 2308-2312, r 2313-2317, ai 2318"),
    109: (2406, "STAY: s 2396-2402, t 2404, ay 2406"),
    115: (2576, "YOUNG: y 2571-2575, u 2576"),
    118: (2627, "CROWNED: k 2622-2625, r, ow 2627"),
    123: (2726, "FIRST: f 2718-2724, i 2726"),
    128: (2823, "STRANGE: s 2810-2817, t, r 2821-2822, ay 2823"),
    131: (2951, "TOUCHED: t 2944-2946 (the word list starts 2931, inside 'barely'), u 2951"),
    133: (2982, "FEASTS: f 2974-2980, ea 2982"),
    136: (3106, "MOR-ning: m 3101-3105, o 3106 (hedge: flat level). Frame check"),
    140: (3203, "BUILD-ers: b 3201-3202, i 3203"),
    141: (3245, "FARM-ers: f 3227-3244, a 3245"),
    152: (3489, "under-STOOD: s 3478-3485, t 3486-3488, oo 3489"),
    155: (3590, "YEAR: y 3584-3589, ea 3590"),
    157: (3628, "BY: b 3627, ai 3628"),
    168: (3867, "SHORE: sh 3857-3866, o 3867"),
    173: (3955, "BREAK: b 3953, r 3954, ay 3955"),
    178: (4053, "be-FORE: b 4037, i, f 4046-4052, o 4053"),
    182: (4122, "WALKED: hedge: w glide 4116-4121, a 4122 (flat level). Frame check"),
    185: (4154, "BOAT: b 4153, oa 4154"),
    186: (4213, "SMIL-ing: s 4198-4209, m 4210-4212, ai 4213"),
    192: (4421, "CRIED: k 4410-4419, r, ai 4421"),
    199: (4552, "SMIL-ing: s 4540-4549, m 4550-4551, i 4552"),
    209: (4785, "PAL-ace: p 4782-4784, a 4785"),
    211: (4858, "BUILT: b 4857, i 4858"),
    220: (5043, "any-MORE: hedge: the loudest syllable is AN (5022); the lexical stress MORE: m 5039-5042, o 5043. Frame check"),
    224: (5146, "HOMES: h 5142-5145, o 5146"),
    227: (5218, "WAIT-ing: w 5210-5217, ay 5218"),
    244: (5511, "LIFE: l 5508-5510, ai 5511"),
    250: (5751, "EN-ergy: e 5751"),
    260: (5959, "THRONE: th 5950-5957, r, o 5959"),
    267: (6078, "PAL-ace: p 6074-6077, a 6078 (hedge to 6080)"),
    275: (6233, "LIVE: l 6228-6232, i 6233"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i): return s_(i) + 1          # a gag lands 1 f after the stressed vowel (lead rule)
def B(i): return s_(i) - 1          # any other beat lands 0..3 early

# ---------------------------------------------------------------- named drawings: id -> (shot, actor, what, cast mapping, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = {}
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add((a["id"], a.get("drawing")))
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []: DIRECTOR_IDS.setdefault(str(s["id"]), set()).add((x["id"], x.get("drawing")))
def cm(cast, pose=None, expr=None, yaw=0, pitch=0, look=None, full=False, mirror=False, **kw):
    """the drawing's parameters in build/cast_king.py terms (draw(name, pose, expression, yaw, pitch, look, full, mirror))"""
    m = dict(cast=cast, pose=pose, expression=expr, yaw=yaw, pitch=pitch)
    if look: m["look"] = list(look)
    if full: m["full"] = True
    if mirror: m["mirror"] = True
    m.update(kw); return m
def d(i, who, what, c=None):
    """register a drawing id used in the current shot (ids are per shot and actor); c = cast_king mapping (cm) or None for props and sets"""
    sid = CUR["sid"]
    STATES.setdefault((sid, who, i), dict(shot=sid, who=who, id=i, what=what, cast=c, add=(who.split(".")[0], i) not in DIRECTOR_IDS.get(sid, set())))
    return i

BASE_SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend"]
def A(f0, keys, blinks=(), on=1, mouth=None):
    keys = sorted(keys, key=lambda k: k["f"])
    sm = list(BASE_SM)
    for k in keys:
        for ch, v in k.items():
            if ch in ("f", "ease", "why", "snap") or ch.endswith("drawing") or ch.endswith("drawing_b"): continue
            if isinstance(v, float) and ch not in sm: sm.append(ch)
    a = dict(on=on, on_from=f0, smooth=sm, keys=keys)
    if blinks: a["blinks"] = [dict(f=b, frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    return a
def K(f, ease=None, why=None, **ch):
    d_ = dict(f=int(f))
    for k, v in ch.items(): d_[k.replace("__", ".")] = v
    if ease: d_["ease"] = ease
    if why: d_["why"] = why
    return d_
def P(part, **ch):
    pre = (part + ".") if part else ""
    return {pre + k: v for k, v in ch.items()}
def hold(f, a, part=None, b=None, **extra):
    d_ = dict(f=int(f)); d_.update(P(part, drawing=a, drawing_b=b or a, blend=0.0)); d_.update(extra); return d_

TWEENS, BEATS, MOVES, SWAPS, FLIPS = [], [], [], [], []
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
    base+settle on L and eases back to base over sn f). Position only, never size."""
    ks = []
    if wind:
        ks.append(K(L - wn, **{ch: base})); ks.append(K(L - 1, ease="out_cubic", **{ch: base + wind}))
    else:
        ks.append(K(L - 1, **{ch: base}))
    k = K(L, ease="step", why=why or None, drawing=b, drawing_b=b, blend=0.0)
    if settle:
        k[ch] = base + settle; ks.append(k); ks.append(K(L + sn, ease=sease, **{ch: base}))
    else:
        k[ch] = base; ks.append(k)
    SWAPS.append(dict(sid=sid, actor=actor, b=b, L=L, start=L - (wn if wind else 0), end=L + (sn if settle else 0)))
    return ks
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move"):
    """a smooth channel move v0 -> v1 from f0 to f1 (progress channels, lifts, slides)"""
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind))
    return [K(f0, **{ch: float(v0)}), K(f1, ease=ease, why=why or None, **{ch: float(v1)})]
def gravity(ch, f0, n, v0, v1, why=""):
    """keyed every frame, t squared (falls from rest)"""
    ks = [K(f0 + i, ease="linear", **{ch: round(v0 + (v1 - v0) * (i / n) ** 2, 4)}) for i in range(n + 1)]
    if why: ks[0]["why"] = why
    return ks
def slowblink(f, down=6, held=2, up=6, part=None, why="slow blink"):
    return [K(f, **P(part, lids=0.0)), K(f + down, ease="in_out_cubic", why=why, **P(part, lids=1.0)), K(f + down + held, **P(part, lids=1.0)),
            K(f + down + held + up, ease="in_out_cubic", **P(part, lids=0.0))]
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
def breath(aid, f0, f1, amp=2.5, period=110, phase=0.0):
    """idle breathing 2-3 px; ends on a zero crossing so it can stop inside a shot without a jump"""
    if f1 - f0 < period / 2: return loop("actor:" + aid, "dy", f0, f0, 0.0, period, why="(no breath)")
    if f1 >= SHOT[CUR["sid"]]["f1"]: return loop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)")
    return zloop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)") if phase == 0.0 else \
        loop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)")
def osc(aid, ch, f0, f_end, lo, hi, period, why="", exact=True):
    """lo <-> hi oscillation from lo at f0 (key mid + sine from -pi/2). exact: the period is stretched so whole periods end exactly on
    f_end (lo); otherwise whole periods of `period` end at or before f_end. Returns (keys, loop)."""
    span = f_end - f0
    if exact:
        n = max(1, int(round(span / period))); per = span / n; e = f_end
    else:
        n = int(span // period); per = period; e = f0 + int(round(n * period))
    mid, amp = (lo + hi) / 2, (hi - lo) / 2
    ks = [K(f0, ease="step", **{ch: mid}), K(e, ease="step", **{ch: lo})]
    return ks, loop("actor:" + aid, ch, f0, e, amp, round(per, 3), phase=-math.pi / 2, why=why)
def oscrun(aid, ch, f0, f1, lo, hi, period, why=""):
    """an oscillation that runs through the cut (no end key)"""
    mid, amp = (lo + hi) / 2, (hi - lo) / 2
    return [K(f0, ease="step", **{ch: mid})], loop("actor:" + aid, ch, f0, f1, amp, period, phase=-math.pi / 2, why=why)

# ---------------------------------------------------------------- camera
def inout(t): return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def soft(f0, f1, chans, margin=0.3):
    n = f1 - f0; Kf = max(4, int(round(margin * n))); T = n + 2 * Kf; u0 = inout(Kf / T); u1 = 1 - u0
    a, b = {}, {}
    for ch, (v0, v1) in chans.items():
        span = (v1 - v0) / (u1 - u0); a[ch] = round(v0 - span * u0, 6); b[ch] = round(v0 - span * u0 + span, 6)
    return [dict(f=f0 - Kf, **a), dict(f=f1 + Kf, ease="in_out_cubic", **b)]
def cam(sid, z=None, about=None, extra=()):
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]
    if sid in LOCKED:
        return [dict(f=f0, cx=540, cy=960, scale=1.0)]          # THE LOCKED CAMERA: one key, never moves
    z0, z1 = z if z else (c.get("z0", 1.0), c.get("z1", 1.0)); cx, cy = about or c["about"]
    ks = [dict(f=f0, cx=cx, cy=cy)] + soft(f0, f1 - 1, {"scale": (z0, z1)}) + list(extra)
    return sorted(ks, key=lambda k: k["f"])

shots, notes = {}, {}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    kw["loops"] = [l for l in kw.get("loops", []) if l["f1"] > l["f0"]]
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
def talk(sid, who, f0, f1, first_word, last_word):
    """mouth track over the words first_word..last_word (indices), clipped to the shot"""
    ws = [i for i in words_in(f0, f1) if first_word <= i <= last_word]
    SPOKEN.setdefault(sid, []).append(dict(who=who, words=ws))
    return mouth_track(ws, f0, f1, f0)

# ---------------------------------------------------------------- blinks placed in free stretches, only on open eyes
def autoblink(sid, aid, n_max=2, first=0.4, gap=130, extra_busy=()):
    f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]
    busy = [(t["start"] - 4, t["L"] + 8) for t in TWEENS if t["sid"] == sid and t["actor"] == aid]
    busy += [(w["start"] - 4, w["end"] + 6) for w in SWAPS if w["sid"] == sid and w["actor"] == aid]
    busy += [(m["start"] - 3, m["L"] + 3) for m in MOVES if m["sid"] == sid and m["actor"] == aid]
    busy += list(extra_busy)
    out = []; f = f0 + max(20, int((f1 - f0) * first))
    while f < f1 - 18 and len(out) < n_max:
        if all(not (a <= f <= b + 3) and not (a <= f + 3 <= b) for a, b in busy) and all(f - o >= gap for o in out) and eyes_open(sid, aid, f):
            out.append(f); f += gap
        else: f += 1
    return out
def drawing_at(sid, aid, f):
    sh = shots[sid]; a = sh["actors"][aid]; cur = None; curb = None; bl = 0.0
    for k in a["keys"]:
        if k["f"] > f: break
        if "drawing" in k: cur = k["drawing"]
        if "drawing_b" in k: curb = k["drawing_b"]
        if "blend" in k: bl = k["blend"]
    return cur, curb
def eyes_open(sid, aid, f):
    for dd in drawing_at(sid, aid, f) + drawing_at(sid, aid, f + 3):
        st = STATES.get((sid, aid, dd))
        if not st or not st["cast"] or not st["cast"].get("expression"): return False
        ex = CK.EXPRESSIONS.get(st["cast"]["expression"])
        eyes = st["cast"].get("eyes") or (ex["eyes"] if ex else None)
        if eyes not in EYES_OPEN: return False
    return True

# ---------------------------------------------------------------- the Year Glass: sand left in the top bulb, 0..1, per king's year
GLASS = []          # (sid, f, sand, why) every key, for the sheet and the never-rises check
def gl(sid, f, v, why=None, ease="linear", flip=False):
    GLASS.append(dict(sid=sid, f=f, v=v, why=why, flip=flip))
    return K(f, ease=ease, why=why, sand=float(v))
def glass_drift(sid, f0, f1, v0, rate=0.00012):
    """the sand runs: a slow linear fall inside the shot (the thread is running)"""
    return [gl(sid, f0, v0), gl(sid, f1 - 1, round(max(0.0, v0 - rate * (f1 - 1 - f0)), 5))]
def flip(sid, aid_glass, L, n=8, why="flip", deg=180.0, ease="in_out_cubic"):
    """the glass turns over: rot_add 0 -> deg about its centre over n f, arriving on L, where the next drawing takes over at 0
    (deg 180 from upright; deg 90 from the 'tilted' drawing, which is the glass already on its side)"""
    FLIPS.append(dict(sid=sid, L=L, start=L - n))
    MOVES.append(dict(sid=sid, actor=aid_glass, ch="rot_add", start=L - n, L=L, kind="flip"))
    u = (n - 1) / n; u = inout(u) if ease == "in_out_cubic" else 1 - (1 - u) ** 3
    return [K(L - n, rot_add=0.0), K(L - 1, ease=ease, why=why, rot_add=round(deg * u, 2))]


exec(open(os.path.join(HERE, "shots_beats.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "checks_beats.py"), encoding="utf-8").read())
