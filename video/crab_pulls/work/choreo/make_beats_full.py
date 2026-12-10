"""Choreographer: crab_pulls FULL video (shotlist_full.json full-v1, 38 story shots + end card, frames 0-4038, end card from 3846), 2026-12-09.
Writes ../../beats_full.json, ../../motion_notes.md, work/choreo/selfcheck_full.json; checks every landing through build/timeline.py and evaluates
the timeline on every frame 0-4038.

Started from video/army/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 22). Method for THIS video (lead's brief, 2026-12-09):
  * SMALL changes (arms, claws, eye stalks, eyes, mouths, heads under 30 deg, a prop in the hand) are EASED IN-BETWEENS of named states:
    keys drawing = A, drawing_b = B, blend 0 -> 1 (in_out_cubic, 8-14 f; 20 f for the two slow secondary moves), a small wind-up (blend dips
    to -0.06/-0.08 over 6 f) on the bigger gestures and a settle (snap on blend, +0.03..0.06, 6-8 f). The Artist draws lerp(A, B, blend) of the
    state's PARAMETERS (Crab claws/legs/eyes/stalk, head yaw, arm points) so the in-between travels on the rig's own arcs; blend may run
    -0.08..1.06 (extrapolate linearly). Parts use the same three channels with a prefix: eyes.drawing / eyes.drawing_b / eyes.blend.
  * BIG changes (support changes, falls, the hand becoming a claw, the stack levels, the flip of the pose) are a CUT TO A NEW DRAWING on the beat:
    a 1-frame swap of `drawing` (drawing_b = the same, blend 0), the motion in the frames either side: an eased whole-drawing wind-up on dy
    (6 f) and a settle (snap on dy, 10 f). Never a rig bent into it.
  * Actors are on ONES (every frame: the in-betweens are smooth) except: eye / stalk / pupil parts are keyed in 2-frame steps (redrawn every 2 frames,
    the lead's rule), mouths change on a 2-frame grid, crowds and tiny far figures are on threes (twitch only). An 8 f in_out sampled on twos
    jumps 58 % of the move in one drawing (checked), so bodies are not put on twos.
  * Landing: gags L = S + 1 (shown S .. S + 3); other beats L = S - 1 (S - 3 .. S + 1); reactions 2-4 f after the act.
    S = the onset of the stressed vowel, read by hand from the voice energy (table OV; work/choreo/syllables.json + env240.npy from stress.py).
  * Mouths (6 spoken lines: 6, 7, 19, 24, 26, 28) from the voice: shut under -30 dB, else the shape of the syllable's vowel, on the 2-frame grid.
  * Camera: soft in_out_cubic drift on every shot (keys outside the shot), explicit moves where the Director asked (whip 7 -> 8, crane 10, tilt 14,
    crane 22, steps 27, crane reveal 30, deadpan lock 7 and 12/13 locked). Shake only 13 (splash, 10 px 6 f); a 4 f bump on 12 (the clamp).
  * Sincere close 34-38: overshoot 0, no wind-ups, slow in_out moves (12-14 f), fades, a calm 12 f-per-step climb."""
import json, os, sys, math, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
SYL = {s["i"]: s for s in json.load(open(os.path.join(HERE, "syllables.json")))}
ENV = np.load(os.path.join(HERE, "env240.npy")); DB = 20 * np.log10(ENV + 1e-6)
END = 3846; TOTAL = 4039

# ---------------------------------------------------------------- stress: onset of the stressed vowel, read by hand on the energy (frames)
OV = {
    4: (64, "CRABS: vowel after the k burst 57 and the r (auto took the loudest 70)"),
    7: (134, "THEM: vowel after the th"),
    12: (204, "LID: l voiced from 201, vowel 204"),
    19: (350, "PAST: p closure 343-344, burst 345, vowel 350"),
    20: (371, "ASKS: vowel 371"),
    23: (445, "SCARED: s hiss 434-441, k burst 443, vowel 445"),
    25: (473, "CLIMB: the ai after the k-l"),
    29: (566, "SMILES (check word, set by hand): sm 555-564, the ai 565-566 (auto took 570)"),
    30: (614, "JUST: vowel 614"),
    31: (627, "WATCH: w 624-625, vowel 627"),
    35: (764, "CLIMB-ing: k burst 762, ai 764"),
    36: (810, "CLAW (check word): k burst 802 (the word start 801 is right, not 8 f late), closure 806-809, vowel 810"),
    38: (863, "CLAW: k burst 854.5, closure 857-862, vowel 863 (auto took the burst 855): same burst-to-vowel 8.5 f as word 36"),
    39: (895, "AL-most: vowel 895"),
    42: (938, "TOP: t burst 932, aspiration, vowel 938"),
    44: (1016, "a-NOTH-er: second syllable 1016 (auto took 'er' 1025)"),
    46: (1059, "GRABS: vowel 1059"),
    48: (1089, "LEG: l voiced, vowel 1089"),
    50: (1142, "PULLS: p burst 1136, vowel 1142"),
    53: (1181, "DOWN: d burst 1179, vowel 1181"),
    56: (1246, "a-GAIN: second syllable 1246"),
    57: (1280, "HIGH-er: h, ai 1280"),
    59: (1313, "TIME: t 1310, vowel 1313"),
    61: (1373, "CRABS: k 1369, r, vowel 1373"),
    63: (1409, "HIM: after the b of 'grab' (dip 1408), vowel 1409"),
    66: (1470, "GOES: g 1469, vowel 1470"),
    72: (1594, "OUT: vowel 1594"),
    78: (1690, "LET: vowel 1690"),
    80: (1725, "LEAVE: l voiced from 1717, ee 1725"),
    82: (1787, "WHY: w glide 1786, ai 1787"),
    87: (1835, "LID: vowel 1835"),
    90: (1902, "SAYS (check word): s hiss 1896-1901, vowel 1902"),
    93: (1959, "EACH: vowel 1959"),
    96: (2031, "PEO-ple: vowel 2031"),
    99: (2079, "SAME: s hiss 2070-2078, vowel 2079"),
    106: (2186, "GYM: dzh 2184, vowel 2186"),
    110: (2247, "TRY-ing: t 2243, r, ai 2247"),
    112: (2280, "im-PRESS: p closure 2272-2273, r, e 2280"),
    116: (2356, "BUS-iness: b 2354, vowel 2356"),
    118: (2419, "NEV-er: n 2418, e 2419"),
    119: (2446, "WORKS: w glide from 2432, vowel 2446"),
    122: (2516, "READ-ing: ee 2516"),
    123: (2557, "SAV-ing: s hiss 2531-2556, a 2557"),
    124: (2593, "CHANG-ing: ch 2592, ai 2593"),
    128: (2678, "BET-ter: b 2677, e 2678 (auto took 'ter' 2685)"),
    131: (2713, "NOW: n 2711, au 2713"),
    133: (2785, "NOT: n 2784, o 2785"),
    137: (2866, "BUCK-et: b 2865, u 2866"),
    140: (2966, "CLIMB: k 2965, ai 2966"),
    146: (3085, "CLIMB: hedge: k-l 3079-3083, dip 3084, the ai 3085"),
    150: (3165, "HURTS: h, vowel 3165"),
    155: (3247, "FALL: f hiss 3239-3246, vowel 3247"),
    158: (3325, "CLIMB-ing: k 3324, ai 3325"),
    161: (3389, "LEAVE: l voiced, ee 3389"),
    169: (3517, "TOP: t burst 3509, aspiration 3510-3516, o 3517 (auto 3517)"),
    171: (3555, "REAL: r voiced, ee 3555"),
    175: (3638, "PULLS: p 3637, vowel 3638"),
    177: (3659, "LEG: l dip 3657, e 3659"),
    179: (3713, "PULL: vowel 3713"),
    180: (3723, "BACK: b 3722, a 3723"),
    183: (3798, "GO-ing: g 3797, o 3798"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i): return s_(i) + 1          # a gag lands 0..+3 after the stressed vowel
def B(i): return s_(i) - 1          # any other beat lands 0..3 early

# ---------------------------------------------------------------- named states (drawings) the Artists provide: id -> (shot, actor/part, what)
STATES = {}
CUR = {"sid": None}
def st(i, what, who=""):
    STATES.setdefault(i, dict(shot=CUR["sid"], who=who, what=what)); return i

SM = ["x", "y", "dx", "dy", "alpha", "scale", "rot_add", "smear", "fly", "fall", "rise"]
def A(f0, keys, blinks=(), smooth=SM, on=1, lock=None, mouth=None):
    """lock = the frame whose landing must show exactly: on_from is set so (lock - on_from) is odd on twos"""
    of = f0 if (lock is None or on == 1 or (lock - f0) % 2 == 1) else f0 - 1
    a = dict(on=on, on_from=of, smooth=list(smooth), keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=b, frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    return a
def K(f, ease=None, why=None, snap=None, **ch):
    d = dict(f=int(f))
    for k, v in ch.items(): d[k.replace("__", ".")] = v
    if ease: d["ease"] = ease
    if snap: d["snap"] = snap
    if why: d["why"] = why
    return d
def P(part, **ch):
    """channel dict with a part prefix: P('eyes', drawing='x') -> {'eyes.drawing': 'x'}"""
    pre = (part + ".") if part else ""
    return {pre + k: v for k, v in ch.items()}
def hold(f, a, part=None, **extra):
    """the opening (or reset) state of an actor or part: drawing = drawing_b = a, blend 0"""
    d = dict(f=int(f)); d.update(P(part, drawing=a, drawing_b=a, blend=0.0)); d.update(extra); return d

TWEENS, SWAPS, BEATS = [], [], []
TWOS = ("eyes", "stalks", "pupils", "uncle_stalks")
def _ease(name, t):
    t = min(1.0, max(0.0, t))
    if name == "out_cubic": return 1 - (1 - t) ** 3
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def tw(sid, actor, L, a, b, n=10, part=None, wind=0.0, wn=6, over=0.05, sn=8, ease="in_out_cubic", why=""):
    """SMALL change: eased in-between a -> b arriving on L (blend 1), optional wind-up (blend dips to -wind over wn f) and settle (snap on blend).
    Eyes and stalks (parts in TWOS) are redrawn every 2 frames: the same curve keyed in 2-frame steps, arriving on L."""
    s = L - n; ks = []
    if part in TWOS:
        ch = part + ".blend"; s0 = s - (wn if wind else 0)
        def c(f):
            if f < s: return -wind * _ease("in_out_cubic", (f - s0) / wn) if wind else 0.0
            if f < L: v0 = -wind if wind else 0.0; return v0 + (1 - v0) * _ease(ease, (f - s) / n)
            return 1.0 + (over * (1 - (f - L) / sn) ** 3 if over and f - L < sn else 0.0)
        ks.append(K(s0, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
        fs = list(range(L, s0, -2))[::-1] + list(range(L + 2, L + (sn if over else 0) + 1, 2))
        for f in fs: ks.append(K(f, ease="step", **{ch: round(c(f), 4)}))
        if why: ks[-1 if not over else len(ks) - len(range(L + 2, L + sn + 1, 2)) - 1]["why"] = why
        TWEENS.append(dict(sid=sid, actor=actor, part=part, a=a, b=b, start=s0, L=L, n=n, wind=wind, over=over, twos=True))
        return ks
    if wind:
        ks.append(K(s - wn, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
        ks.append(K(s, ease="in_out_cubic", **P(part, blend=-float(wind))))
    else:
        ks.append(K(s, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
    k = K(L, ease=ease, why=why or None, **P(part, blend=1.0))
    if over: k["snap"] = dict(by={(part + "." if part else "") + "blend": over}, frames=sn)
    ks.append(k)
    TWEENS.append(dict(sid=sid, actor=actor, part=part, a=a, b=b, start=s - (wn if wind else 0), L=L, n=n, wind=wind, over=over))
    return ks
def swap(sid, actor, L, new, wind_px=4.0, wn=6, settle_px=-4.0, sn=10, part=None, why=""):
    """BIG change: cut to a new drawing on L; eased dy wind-up before, dy settle after (whole drawing, no size change)"""
    ks = []
    if wind_px: ks += [K(L - wn, dy=0.0), K(L - 1, ease="in_out_cubic", dy=float(wind_px))]
    k = K(L, ease="step", why=why or None, dy=0.0, **P(part, drawing=new, drawing_b=new, blend=0.0))
    if settle_px: k["snap"] = dict(by={"dy": float(settle_px)}, frames=sn)
    ks.append(k)
    SWAPS.append(dict(sid=sid, actor=actor, part=part, new=new, L=L))
    return ks
def beat(sid, word, L, actor, kind, what, gag=False, part=None, target=None, react=False):
    BEATS.append(dict(sid=sid, word=word, S=S(word), L=L, actor=actor, part=part, kind=kind, what=what, gag=gag, target=target, react=react))
def loop(t, ch, f0, f1, amp, period, kind="sine", phase=0.0, why="", decay=0.0):
    d = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=f0, f1=f1, why=why)
    if phase: d["phase"] = phase
    if decay: d["decay"] = decay
    return d
def zloop(t, ch, f0, f1, amp, period, **kw):
    """a sine loop that ends on a zero crossing at or before f1"""
    n = int((f1 - f0) // (period / 2)); return loop(t, ch, f0, f0 + int(round(n * period / 2)), amp, period, **kw)
def breath(aid, f0, f1, amp=3.0, period=170, phase=0.0):
    return loop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)")
def twitch(aid, f0, f1, period=46, phase=0.0, amp=1.0):
    return loop("actor:" + aid, "twitch", f0, f1, amp, period, phase=phase, why="leg twitch (-1..1: leg tips +-0.04 crab units, alternate legs)")
def fall(ch_vals, f0, n, why=""):
    """keyed every frame, t squared (gravity from rest): ch_vals = {channel: (v0, v1)}"""
    ks = []
    for i in range(n + 1):
        t = (i / n) ** 2
        ks.append(K(f0 + i, ease="linear", **{c: round(a + (b - a) * t, 3) for c, (a, b) in ch_vals.items()}))
    if why: ks[0]["why"] = why
    return ks

POP = dict(kind="popin"); SOFT = dict(kind="popin", overshoot=0.04); STATIC = dict(kind="static")
def FADE(n=10): return dict(kind="fade", frames=n, ease="out_cubic")
def FOUT(n=8): return dict(kind="fade", frames=n, ease="in_cubic")
def DRAWON(n): return dict(kind="draw", frames=n, ease="linear")
def SLIDE(n=12, o=0.0, frm="bottom"): return {"kind": "slide", "frames": n, "overshoot": o, "from": frm, "ease": "out_cubic"}
def ov(oid, f, typ, text="", kind=POP, **kw):
    """f = the frame the entrance ARRIVES (popin peaks 4 f after its start; fades, wipes, slides, draw-ons end on f)"""
    n = kind.get("frames", 6); k = kind.get("kind")
    start = f - 4 if k == "popin" else (f if k == "static" else f - n)
    return dict(id=oid, type=typ, text=text, f_in=start, **{"in": kind}, **kw)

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

shots, notes, needs = {}, {}, {"A": [], "B": [], "C": []}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def need(sid, what): needs[SHOT[sid].get("batch", "A")].append(f"shot {sid}: {what}")
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    for o in kw.get("overlays", []): o.setdefault("f_out", kw["f1"])
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]

# ---------------------------------------------------------------- mouths from the voice
def vowel_shape(g):
    if "a" in g and not g.startswith("ea"): return "open"
    if "o" in g: return "o"
    return "talk"
def mouth_track(words, f_end, grid0, on=2):
    """[[f, shape|None], ...] for the words (indices) of one spoken line, on the actor's grid; None = the drawing's own (closed) mouth"""
    per = {}
    for i in words:
        w = WORDS[i]; sy = SYL[i]; txt = re.sub(r"[^a-z]", "", w["w"].lower())
        groups = re.findall(r"[aeiouy]+", txt) or ["a"]
        ons = [float(o) for o in sy["onsets"]]; ons = [o for o in ons if o < w["f1"]] or [w["f0"]]
        shapes = [vowel_shape(groups[min(k, len(groups) - 1)]) for k in range(len(ons))]
        if len(groups) == 1: shapes = [vowel_shape(groups[0])] * len(ons)
        for k, o in enumerate(ons):
            a = int(round(o)) - 2; b = int(round(ons[k + 1])) - 2 if k + 1 < len(ons) else w["f1"]
            for f in range(max(a, w["f0"] - 2), b): per[f] = shapes[k]
        if txt[0] in "mbp":
            for f in range(w["f0"] - 2, w["f0"] + 1): per[f] = None
    f_lo = min(WORDS[i]["f0"] for i in words) - 2; f_hi = min(f_end, max(WORDS[i]["f1"] for i in words) + 2)
    seq = []
    for f in range(f_lo, f_hi):
        loud = DB[f * 4: f * 4 + 4].max() > -30
        seq.append((f, per.get(f) if loud else None))
    # merge runs under 4 f into the previous shape; long open runs alternate with 'talk' every 6 f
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
        else:
            track.append([a, s])
    track.append([f_hi, None])
    track = [[f - ((f - grid0) % 2), s] for f, s in track]          # mouths change every 2 frames (on the shot's even grid)
    clean = []
    for f, s in track:
        if f >= f_end: break
        if clean and clean[-1][1] == s: continue
        if clean and clean[-1][0] == f: clean[-1][1] = s; continue
        clean.append([int(f), s])
    return clean
SPOKEN = {}
def speech(sid, who, words, f_show, kind=STATIC):
    s = SHOT[sid]; sp = s["speech"]
    SPOKEN[sid] = dict(who=who, words=words)
    return ov("line", f_show, "speech_line", sp["text"], kind=kind, who=who, at=sp["at"])

# ====================================================================== HOOK (1-7), batch A except none
def s1():
    sid = "1"; f0, f1 = fr(sid); L = G(4)
    H = st("s01_hero_held_below", "hero crab from below 3/4, held by the back of the shell by the fisherman's ball hand; body only (legs, claws, eyes are parts)", "hero_crab")
    legs = [st(f"s01_legs_{x}", f"air-run legs drawing {x} (A, pass, B, pass: an 8 f run cycle on twos)", "hero_crab.legs") for x in ("a", "pass1", "b", "pass2")]
    ca, cb = st("s01_claws_reach_a", "claws reach drawing a (right up, left forward)", "hero_crab.claws"), st("s01_claws_reach_b", "claws reach drawing b (left up, right forward)", "hero_crab.claws")
    eu, ed = st("s01_stalks_up", "eye stalks up to the sky, determined (lid .45, tilt +18), look up", "hero_crab.eyes"), st("s01_stalks_down", "eye stalks swung down to the bucket below (stalk dy -0.8), look down, same lids", "hero_crab.eyes")
    F = st("s01_fish_hold_34L", "fisherman from hip height, 3/4 left, right ball hand on the crab's shell, bored half lids (soft, behind)", "fisherman")
    hero = [hold(f0, H), K(f0, **P("legs", drawing=legs), cycle_on=2), K(f0, **P("claws", drawing=ca, drawing_b=cb, blend=0.5)), hold(f0, eu, "eyes")]
    hero += tw(sid, "hero_crab", L, eu, ed, n=10, part="eyes", over=0.04, sn=6, why="'CRABS': stalks swing down to the bucket")
    hero += tw(sid, "hero_crab", 81, ed, eu, n=10, part="eyes", over=0.04, sn=6, why="back up: he keeps his plan")
    beat(sid, 4, L, "hero_crab", "tween", "stalks swing down to the bucket (glance)", gag=True, part="eyes", target=ed)
    shot(sid, camera=cam(sid),
         actors={"hero_crab": A(f0, hero, lock=L), "fisherman": A(f0, [hold(f0, F)], blinks=[28])},
         loops=[loop("actor:hero_crab", "claws.blend", f0, f1, 0.5, 16, phase=math.pi, why="claws swing reach a <-> b, opposite phase to the legs"),
                breath("fisherman", f0, f1), loop("bg:sea", "glitter", f0, f1, 1.0, 90, "saw", why="sun glitter phase")])
    note(sid, f0, "all", "OPEN low 3/4 under the held crab: legs run the air (4-drawing cycle on twos, 8 f), claws swing on a 16 f sine (opposite phase); soft push 1.00 -> 1.04")
    note(sid, 28, "fisherman", "one blink (3 f shut) - before the glance so only one thing moves")
    note(sid, L - 10, "hero_crab.eyes", f"'CRABS' (S {S(4)}): stalks swing down {L - 10}-{L} in_out 10 f, settle 4 % 6 f; held to 71; swing back up 71-81 (starts 15 f before the cut); 5 f still before the cut")
    need(sid, "hero_crab: body s01_hero_held_below + parts legs (cycle), claws (blend a<->b), eyes (blend up<->down; stalk dy interpolated on the curve); fisherman s01_fish_hold_34L + blink + breath dy; bg sea glitter phase 0-1")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = B(7)
    H = st("s02_hero_back_held", "hero crab from the back, high camera, held under the ball hand at the top", "hero_crab")
    Hf = st("s02_hero_back_fall", "hero crab from the back, free of the hand, legs splayed up (falling drawing)", "hero_crab")
    la, lb = st("s02_legs_flail_a", "legs flail a", "hero_crab.legs"), st("s02_legs_flail_b", "legs flail b (opposite legs up)", "hero_crab.legs")
    h0, h1 = st("s02_hand_hold", "sleeve + ball hand from the top edge, on the crab's shell", "fisherman_hand"), st("s02_hand_release", "the ball hand rolled up and back off the shell (released)", "fisherman_hand")
    C = st("s02_crowd_top", "4 crabs at the bottom seen from the top, stalks up", "crowd")
    hero = [hold(f0, H), K(f0, **P("legs", drawing=la, drawing_b=lb, blend=0.5), dy=0.0, scale=1.0)]
    hero += swap(sid, "hero_crab", L + 1, Hf, wind_px=0.0, settle_px=0.0, why="free of the hand")
    hero += fall(dict(dy=(0.0, 560.0), scale=(1.0, 0.72)), L + 1, f1 - 1 - (L + 1), why="falls to the water, t squared (gravity), the splash is the cut")
    hand = [hold(f0, h0)] + tw(sid, "fisherman_hand", L + 1, h0, h1, n=8, over=0.0, ease="out_cubic", why="'THEM': lets go")
    beat(sid, 7, L + 1, "fisherman_hand", "tween", "the ball hand lets go; the crab drops (t squared, to the cut)", target=h1)
    shot(sid, camera=cam(sid),
         actors={"fisherman_hand": A(f0, hand, lock=L + 1), "hero_crab": A(f0, hero, lock=L + 1), "crowd": A(f0, [hold(f0, C)], on=3)},
         loops=[loop("actor:hero_crab", "legs.blend", f0, f1, 0.5, 12, why="legs flail a <-> b"), twitch("crowd", f0, f1, 39)])
    note(sid, f0, "all", "OPEN high over the bucket: the hand at the top edge holds the crab, legs flailing (blend loop 12 f); soft push 1.00 -> 1.03")
    note(sid, L - 7, "hand", f"'THEM' (S {S(7)}): the hand rolls off the shell {L - 7}-{L + 1} (8 f, out_cubic)")
    note(sid, L + 1, "hero_crab", f"on {L + 1} the crab is free (swap to s02_hero_back_fall) and falls {L + 1}-{f1 - 1}: dy 0 -> 560 px, scale 1 -> 0.72 (away from the high camera), keyed every frame t squared; it hits the water on the cut")
    need(sid, "fisherman_hand s02_hand_hold/_release (blend); hero_crab s02_hero_back_held, s02_hero_back_fall + part legs (blend loop), reads dy, scale (about its middle); crowd s02_crowd_top + twitch")

def s3():
    sid = "3"; f0, f1 = fr(sid); L = G(12)
    a = st("s03_fish_lid_hip", "fisherman 3/4 rear from the sea side, lid in the right ball hand at the hip, looking down into the bucket", "fisherman")
    b = st("s03_fish_windup", "same, forearm across the body, lid at the left hip (wind-up)", "fisherman")
    c = st("s03_fish_flick", "same, backhand flick: arm fully out behind him (no lid); head and eyes unchanged", "fisherman")
    spins = [st(f"s03_lid_spin_{x}", f"lid spin drawing {x} (galvanised disc + ring handle)", "lid") for x in "abcd"]
    fish = [hold(f0, a)] + tw(sid, "fisherman", 195, a, b, n=10, over=0.0, why="wind-up: forearm across")
    fish += tw(sid, "fisherman", L, b, c, n=8, over=0.06, ease="out_cubic", why="'LID': backhand flick")
    rel = L - 4
    lid = [K(f0, drawing=spins[0], attached=1, fly=0.0, smear=0.0), K(rel, ease="step", attached=0, drawing=spins, cycle_on=1, smear=1.0, why="released mid-flick"),
           K(rel + 2, smear=0.0, ease="linear"), K(rel + 16, fly=1.0, ease="linear", why="flies off left, 16 f, uniform t on a parabola")]
    beat(sid, 12, L, "fisherman", "tween", "backhand flick; the lid flies off left", gag=True, target=c)
    shot(sid, camera=cam(sid),
         actors={"fisherman": A(f0, fish, lock=L), "lid": A(f0, lid, on=1)},
         loops=[loop("bg:sea", "glitter", f0, f1, 1.0, 90, "saw")])
    note(sid, f0, "all", "OPEN rear-side silhouette, lid at the hip; drift 1.00 -> 1.01 only")
    note(sid, 185, "fisherman", "wind-up a -> b 185-195 (10 f in_out, no settle), held 2 f")
    note(sid, L - 8, "fisherman", f"'LID' (S {S(12)}): flick b -> c {L - 8}-{L} (8 f, out_cubic: fast off, slowing), settle 6 % 8 f. His head and eyes never move (the joke).")
    note(sid, rel, "lid", f"released on {rel} (attached 0): 4 spin drawings on ones, smear 1 -> 0 over 2 f, `fly` 0 -> 1 linear {rel}-{rel + 16}: the Artist's arc from the hand point to off-frame left, apex about 180 px above the chord (quadratic Bezier at t = fly)")
    need(sid, "fisherman s03_fish_lid_hip/_windup/_flick (blend; lid drawn in the hand while lid.attached = 1, never in c); lid: attached, fly (arc 0-1), smear, spin cycle s03_lid_spin_a-d")

def s4():
    sid = "4"; f0, f1 = fr(sid)
    Hh = st("s04_hero_top_stalks_up", "hero crab top-down at the bottom, eye stalks pointing up at the lens", "hero_crab")
    C = st("s04_crowd_top", "olive, brown, green crabs + the rust puller half hidden at the wall, top-down", "crowd")
    shot(sid, camera=cam(sid, chans={"rot": (0.0, 2.0)}),
         actors={"hero_crab": A(f0, [hold(f0, Hh)], blinks=[262]), "crowd": A(f0, [hold(f0, C)], on=3)},
         loops=[twitch("crowd", f0, f1, 33), twitch("hero_crab", f0, f1, 52, 1.0), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw", why="caustics drift phase")])
    note(sid, f0, "all", "OPEN top-down into the open bucket, empty rim; soft push 1.00 -> 1.03 with 2 deg of rotation (camera rot, soft)")
    note(sid, 262, "hero_crab", "one blink (3 f shut); crowd legs twitch on threes, the hero's on ones")
    need(sid, "hero_crab s04_hero_top_stalks_up + blink + twitch; crowd s04_crowd_top + twitch (on threes); bg water caustics phase; camera rot (2 deg: bake per layer)")

def s5():
    sid = "5"; f0, f1 = fr(sid); L = G(19)
    N = st("s05_fish_near_back", "fisherman's beanie and shoulder, near, back of the head (OTS shape)", "fisherman")
    walk = [st(f"s05_pb_walk_{x}", f"passer-by 3/4 front walk drawing {x} (contact a, pass, contact b, pass; feet on the boards)", "passerby") for x in ("a", "pass1", "b", "pass2")]
    stop = st("s05_pb_stop", "passer-by standing, feet together (end of the walk), looking down at the lid", "passerby")
    b1, b2 = st("s05_pb_bend_1", "bending in-between 1 (torso 20 deg)", "passerby"), st("s05_pb_bend_2", "bending in-between 2 (torso 45 deg, hands low)", "passerby")
    bp = st("s05_pb_bend_pick", "bent over, both ball hands on the lid (picking it up), eyes on it", "passerby")
    la, lb = st("s05_lid_roll_a", "lid rolling on its rim, wobble left", "lid"), st("s05_lid_roll_b", "lid rolling on its rim, wobble right", "lid")
    pb = [K(f0, drawing=walk, cycle_on=5, dx=-240.0), K(337, dx=-30.0, ease="linear"), K(342, dx=0.0, ease="out_cubic"),
          K(342, drawing=stop, ease="step", why="the walk ends on a whole stride: feet together"), K(L - 6, dy=0.0), K(L - 5, ease="step", drawing=b1),
          K(L - 3, ease="step", drawing=b2), K(L - 1, ease="in_out_cubic", dy=3.0)]
    pb += swap(sid, "passerby", L, bp, wind_px=0.0, settle_px=4.0, sn=10, why="'PAST': bends and picks up the lid")
    for fx, dd in ((342, stop), (L - 5, b1), (L - 3, b2)): SWAPS.append(dict(sid=sid, actor="passerby", part=None, new=dd, L=fx))
    lid = [K(f0, drawing=la, drawing_b=lb, blend=0.5, dx=-300.0, visible=True), K(344, dx=0.0, ease="out_cubic", why="rolls to his feet, slowing"), K(L, ease="step", visible=False, why="in his hands now")]
    beat(sid, 19, L, "passerby", "swap", "bends and picks up the lid", gag=True, target=bp)
    shot(sid, camera=cam(sid),
         actors={"fisherman": A(f0, [hold(f0, N)]), "passerby": A(f0, pb, on=1, smooth=SM), "lid": A(f0, lid, lock=L)},
         loops=[loop("actor:passerby", "dy", f0, 342, -1.5, 10, why="step bob (higher at the passing drawings)"),
                zloop("actor:lid", "blend", f0, 344, 0.5, 12, decay=2.5, why="rim wobble a <-> b, dying out"), breath("fisherman", f0, f1, 2.0),
                loop("bg:sea", "glitter", f0, f1, 1.0, 90, "saw")])
    note(sid, f0, "all", "OPEN over the fisherman's shoulder: the passer-by already walking (on ones: 4 drawings, 5 f each = 10 f a step, dx -240 -> -30 linear, last half step eased to 0 on 342, 1.5 px step bob); the lid rolling in on its rim (dx -300 -> 0 out_cubic by 344, wobble blend loop dying); soft push 1.00 -> 1.03")
    note(sid, 342, "passerby", "the walk ends on a whole stride: s05_pb_stop (feet together)")
    note(sid, L - 5, "passerby", f"'PAST' (S {S(19)}): big change = new drawings: bend_1 on {L - 5}, bend_2 on {L - 3} (drawn in-betweens 2 f apart), s05_pb_bend_pick on {L} (contact already made, the lid hidden on {L}); dy 3 px down into it, settle 4 px 10 f. Held to the cut (64 f) with the camera drift.")
    need(sid, "passerby on ONES: walk a/pass1/b/pass2, stop, bend_1, bend_2, bend_pick; reads dx, dy; lid s05_lid_roll_a/_b (blend), dx, visible; fisherman s05_fish_near_back + breath")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = G(23); Le = B(25)
    a = st("s06_pb_lid_chest", "passer-by high 3/4, the lid at his chest in both ball hands, eyes wide, brows up", "passerby")
    b = st("s06_pb_lean_offer", "same, leaning back 8 deg, lid held out at arm's length toward the fisherman ('you dropped this?')", "passerby")
    e0, e1 = st("s06_pb_eyes_fwd", "eye dots forward (to the fisherman)", "passerby.eyes"), st("s06_pb_eyes_down", "eye dots darted down to the bucket", "passerby.eyes")
    pb = [hold(f0, a), hold(f0, e0, "eyes")] + tw(sid, "passerby", L, a, b, n=12, wind=0.08, wn=6, over=0.05, why="'SCARED': leans back, offers the lid")
    pb += tw(sid, "passerby", Le, e0, e1, n=10, part="eyes", over=0.0, why="'CLIMB': eyes dart down to the bucket")
    beat(sid, 23, L, "passerby", "tween", "leans back, holds the lid out", gag=True, target=b)
    beat(sid, 25, Le, "passerby", "tween", "eye dots dart down", part="eyes", target=e1)
    mouth = mouth_track(range(21, 27), f1, f0)
    shot(sid, camera=cam(sid),
         actors={"passerby": A(f0, pb, lock=L, mouth=mouth)},
         overlays=[speech(sid, "passerby", list(range(21, 27)), f0),
                   dict(ov("sweat", Le + 4, "sweat_drop", kind=FADE(6)), keys=[dict(f=Le + 4, dy=0.0), dict(f=Le + 16, dy=34.0, ease="in_out_cubic", why="slides down 12 f")])],
         loops=[breath("passerby", f0, f1, 3.0, 150)])
    note(sid, f0, "all", "OPEN high 3/4: lid at the chest, eyes wide; the line text AREN'T YOU SCARED? on from the cut (static: the line starts on the cut); mouth on the words 415-504; soft pull 1.04 -> 1.00")
    note(sid, L - 18, "passerby", f"'SCARED' (S {S(23)}): wind-up (blend -0.08, leans in a touch) {L - 18}-{L - 12}, lean back + offer {L - 12}-{L} (12 f in_out), settle 5 % 8 f")
    note(sid, Le - 10, "passerby.eyes + sweat", f"'CLIMB' (S {S(25)}): eye dots dart down {Le - 10}-{Le}; one sweat drop fades in {Le - 2}-{Le + 4} on his far side and slides 34 px {Le + 4}-{Le + 16}")
    need(sid, "passerby s06_pb_lid_chest/_lean_offer (blend) + part eyes (fwd/down) + mouth track + breath dy; overlays line (speech_line at the shot list's 'at'), sweat (p/alpha, dy px)")

def s7():
    sid = "7"; f0, f1 = fr(sid); Ls = B(29); Lw = G(31)
    body = st("s07_fish_fold_lean", "fisherman low 3/4 right, leaning back on the crate, arms folded over the bib, head tipped back 6 deg (head is a part)", "fisherman")
    yaws = [30, 24, 16, 10, 6, 3, 0]
    heads = [st(f"s07_head_y{y}", f"his head redrawn at yaw {y} (30 = toward the crate, 0 = to the lens), beanie, beard", "fisherman.head") for y in yaws]
    f_flat, f_smirk, f_know = (st("s07_face_flat", "face: flat mouth, lids .55 (on the head part, at every yaw)", "fisherman.face"),
                               st("s07_face_smirk", "face: one-sided smirk on the near cheek, beard corner lifted", "fisherman.face"),
                               st("s07_face_knowing", "face: lids .5, near brow up, smirk wider (the knowing look)", "fisherman.face"))
    e0, e1 = st("s07_eyes_crate", "eye dots toward the passer-by/crate side", "fisherman.eyes"), st("s07_eyes_lens", "eye dots to the lens", "fisherman.eyes")
    PB = st("s07_pb_offer_soft", "passer-by soft in the background, still in the offer pose", "passerby")
    T0 = Lw - 12
    fish = [hold(f0, body), K(f0, **{"head.drawing": heads[0]}), hold(f0, f_flat, "face"), hold(f0, e0, "eyes")]
    fish += tw(sid, "fisherman", Ls, f_flat, f_smirk, n=8, part="face", over=0.04, why="'SMILES': one-sided smirk")
    fish += tw(sid, "fisherman", T0 + 7, e0, e1, n=10, part="eyes", over=0.0, why="eyes lead the head by 3 f")
    fish.append(K(T0, ease="step", **{"head.drawing": heads}, cycle_on=2, once=True, why="'JUST' -> 'WATCH': head turn yaw 30 -> 0 in 7 drawings 2 f apart"))
    fish += tw(sid, "fisherman", Lw, f_smirk, f_know, n=8, part="face", over=0.0, why="'WATCH': the knowing look")
    beat(sid, 29, Ls, "fisherman", "tween", "smirk", part="face", target=f_smirk)
    beat(sid, 31, Lw, "fisherman", "tween", "head lands on the lens + knowing look (look to camera #1)", gag=True, part="face", target=f_know)
    mouth = mouth_track([30, 31], f1, f0)
    camk = [dict(f=f0, cx=540, cy=640), dict(f=f0 - 30, scale=0.995), dict(f=Lw, scale=1.04, ease="out_cubic", why="push on his eyes, stops when he looks"),
            dict(f=f1 - 11, pan_y=0.0, blur=0.0), dict(f=f1 - 1, pan_y=-900.0, blur=40.0, ease="in_cubic", why="whip down into the bucket (10 f out)")]
    shot(sid, camera=camk,
         actors={"fisherman": A(f0, fish, lock=Lw, mouth=mouth), "passerby": A(f0, [hold(f0, PB)])},
         overlays=[speech(sid, "fisherman", [30, 31], s_(30), kind=SOFT)],
         loops=[zloop("actor:fisherman", "dy", f0, Lw, 3.0, 136, why="breath, ends on a zero crossing before the deadpan")],
         transition_out=dict(kind="whip_down", frames=[f1 - 11, f1 + 6]))
    note(sid, f0, "all", "OPEN low 3/4: arms folded on the crate, face flat; push 1.00 -> 1.04 out_cubic, stopping on 'WATCH' (then LOCKED: deadpan, everything still)")
    note(sid, Ls - 8, "fisherman.face", f"'SMILES' (S {S(29)}, check word set by hand): smirk {Ls - 8}-{Ls}, settle 4 %")
    note(sid, T0 - 3, "fisherman.eyes", f"eye dots slide to the lens {T0 - 3}-{T0 + 7} (lead the head by 3 f)")
    note(sid, T0, "fisherman.head", f"'JUST' (S {S(30)}) -> 'WATCH' (S {S(31)}): head yaw 30 -> 0 in 7 head drawings 2 f apart, the last (yaw 0) on {Lw}; face smirk -> knowing {Lw - 8}-{Lw}. The line text JUST WATCH. pops 104 % on {S(30)}; mouth on the two words")
    note(sid, Lw, "all", f"HOLD {Lw}-{f1 - 12} with nothing moving (breath ended on a zero crossing, camera stopped): {f1 - 12 - Lw} f of deadpan")
    note(sid, f1 - 11, "camera", f"TRANSITION whip down {f1 - 11}-{f1 - 1}: pan_y 0 -> -900 px in_cubic, blur 0 -> 40; shot 8 continues it")
    need(sid, "fisherman s07_fish_fold_lean + parts head (7 yaw drawings), face (flat/smirk/knowing), eyes (crate/lens) + mouth track + breath dy; passerby s07_pb_offer_soft; overlay line; camera pan_y + blur")

# ====================================================================== THE CLIMB (8-18), batch B except 17
def s8():
    sid = "8"; f0, f1 = fr(sid); L = B(35); Lp = L + 4
    cL, cR = st("s08_hero_climb_L", "hero crab small from below/behind on the wall, left claw up, right down (climb drawing L)", "hero_crab"), st("s08_hero_climb_R", "same, right claw up and reaching, left down (climb drawing R)", "hero_crab")
    PS = st("s08_puller_soft_corner", "the rust puller out of focus in the bottom corner (body)", "puller")
    p0, p1 = st("s08_puller_stalks_wall", "puller's stalks to the wall, flat lids .55", "puller.eyes"), st("s08_puller_stalks_climber", "puller's stalks turned up to follow the climber, flat lids", "puller.eyes")
    hero = [hold(f0, cL, dy=0.0)] + tw(sid, "hero_crab", L, cL, cR, n=12, wind=0.06, over=0.05, why="'CLIMB-ing': first reach") + [K(L - 12, dy=0.0), K(L, dy=-20.0, ease="in_out_cubic", why="body rises 20 px with the reach")]
    pul = [hold(f0, PS), hold(f0, p0, "eyes")] + tw(sid, "puller", Lp, p0, p1, n=12, part="eyes", over=0.03, why="stalks follow the climber (4 f after)")
    beat(sid, 35, L, "hero_crab", "tween", "first reach, body up 20 px", target=cR)
    beat(sid, 35, Lp, "puller", "tween", "the puller's stalks turn to follow (G4b)", gag=True, part="eyes", target=p1, react=True)
    camk = [dict(f=f0, pan_y=900.0, blur=40.0), dict(f=f0 + 6, pan_y=0.0, blur=0.0, ease="out_cubic", why="whip lands (6 f in)")] + cam(sid)
    shot(sid, camera=sorted(camk, key=lambda k: k["f"]),
         actors={"hero_crab": A(f0, hero, lock=L), "puller": A(f0, pul)},
         loops=[twitch("hero_crab", f0, f1, 40), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw")], transition_in=dict(kind="whip_down", frames=[f0 - 11, f0 + 6]))
    note(sid, f0, "all", "OPEN worm's-eye up the wall: whip lands 698-704 (pan_y 900 -> 0 out_cubic, blur 40 -> 0); soft push 1.00 -> 1.05")
    note(sid, L - 18, "hero_crab", f"'CLIMB-ing' (S {S(35)}): wind-up 6 f (blend -0.06), reach L -> R {L - 12}-{L} (12 f), body up 20 px on dy with it, settle 5 %")
    note(sid, Lp - 12, "puller.eyes", f"the puller's flat stalks turn to follow {Lp - 12}-{Lp} (react 4 f after: G4b, S+{Lp - S(35)})")
    need(sid, "hero_crab s08_hero_climb_L/_R (blend) reads dy + twitch; puller s08_puller_soft_corner + part eyes (wall/climber); camera pan_y + blur (whip in); bg caustics")

def s9():
    sid = "9"; f0, f1 = fr(sid); S1 = s_(36); S2 = s_(38)
    rR = st("s09_hero_reachR", "hero crab side close on the wall, right claw high (left low)", "hero_crab")
    rL = st("s09_hero_reachL", "same, left claw high beside the right (both high)", "hero_crab")
    oR, gR = st("s09_clawR_open", "right claw tip open (reaching)", "hero_crab.clawR"), st("s09_clawR_grip", "right claw tip closed on the metal (grip)", "hero_crab.clawR")
    oL, gL = st("s09_clawL_open", "left claw tip open", "hero_crab.clawL"), st("s09_clawL_grip", "left claw tip closed on the metal", "hero_crab.clawL")
    hero = [hold(f0, rR), hold(f0, oR, "clawR"), hold(f0, oL, "clawL")]
    hero += tw(sid, "hero_crab", S1 + 1, oR, gR, n=8, part="clawR", over=0.04, why="'CLAW': right claw grips (the cut is the reach)")
    hero += tw(sid, "hero_crab", S2 - 8, rR, rL, n=12, wind=0.06, over=0.04, why="'over CLAW': left claw reaches high")
    hero += tw(sid, "hero_crab", S2 + 1, oL, gL, n=8, part="clawL", over=0.04, why="left grip, same timing as the right")
    beat(sid, 36, S1 + 1, "hero_crab", "tween", "right claw grips (the reach is the cut)", part="clawR", target=gR)
    beat(sid, 38, S2 + 1, "hero_crab", "tween", "left claw grips (reach arrived on the k burst 855)", part="clawL", target=gL)
    drops = [dict(ov(f"drop{i + 1}", S1 + 3 + 3 * i, "water_drop", kind=FADE(2)), keys=[dict(f=S1 + 3 + 3 * i, fall=0.0), dict(f=S1 + 23 + 3 * i, fall=1.0, ease="in_cubic", why="falls 20 f")]) for i in range(3)]
    shot(sid, camera=cam(sid, chans={"cy": (620.0, 560.0)}),
         actors={"hero_crab": A(f0, hero, lock=S2 + 1)}, overlays=drops,
         loops=[twitch("hero_crab", f0, f1, 44)])
    note(sid, f0, "all", "OPEN side close: the cut on 'claw' (k burst 802) IS the right reach; soft tilt up (scale 1.00 -> 1.04, cy 620 -> 560)")
    note(sid, S1 - 7, "hero_crab.clawR", f"'CLAW' (word 36 checked on the energy: k burst 802, vowel {S1}; the word start is not late): right claw tip closes {S1 - 7}-{S1 + 1}; three water drops flick off, 3 f apart from {S1 + 1}, falling 20 f in_cubic")
    note(sid, S2 - 20, "hero_crab", f"'over CLAW' (S {S2}): wind-up 6 f, left reach {S2 - 20}-{S2 - 8} (arrives on the k burst), grip {S2 - 7}-{S2 + 1}: the same burst-to-grip timing as the right claw")
    need(sid, "hero_crab s09_hero_reachR/_reachL (blend) + parts clawR, clawL (open/grip) + twitch; overlays drop1-3 (`fall` 0-1 = from the shell to below frame)")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = B(42)
    a = st("s10_hero_reach_below", "hero crab low under the rim, claw reaching up toward the rim edge, eyes determined", "hero_crab")
    b = st("s10_hero_rim_hook", "same, claw tip hooked over the rim, eyes wide with glints (pupil 1.2)", "hero_crab")
    hero = [hold(f0, a)] + tw(sid, "hero_crab", L, a, b, n=12, wind=0.06, over=0.05, why="'TOP': claw over the rim, eyes wide")
    beat(sid, 42, L, "hero_crab", "tween", "claw hooks the rim, eyes wide; flare; tally I", target=b)
    camk = [dict(f=f0, pan_y=-240.0), dict(f=f0 + 20, pan_y=0.0, ease="out_cubic", why="crane up to rim level, 20 f")] + cam(sid)
    shot(sid, camera=sorted(camk, key=lambda k: k["f"]),
         actors={"hero_crab": A(f0, hero, lock=L)},
         light=[dict(f=f0, flare=0.0), dict(f=L, flare=0.0), dict(f=L + 12, flare=1.0, ease="out_cubic", why="sun flare 12 f")],
         overlays=[ov("tally1", L + 10, "tally_scratch", "I", kind=DRAWON(8))],
         loops=[twitch("hero_crab", f0, L - 20, 40)])
    note(sid, f0, "all", "OPEN low under the rim: crane up (pan_y -240 -> 0, out_cubic 894-914) on 'AL-most' (S 895), then the soft push 1.00 -> 1.05")
    note(sid, L - 18, "hero_crab", f"'TOP' (S {S(42)}): wind-up 6 f, claw hooks over the rim {L - 12}-{L}, eyes wide in the same in-between; flare 0 -> 1 {L}-{L + 12}; the claw tip scratches tally I {L + 2}-{L + 10} (draw-on 8 f). Hold {f1 - L - 12} f")
    need(sid, "hero_crab s10_hero_reach_below/_rim_hook (blend) + twitch; light flare (0-1); overlay tally1 (p = stroke drawn 0-1, from the claw tip down)")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = G(44); Ll = L + 14
    h, lb = st("s11_puller_hunched", "puller low 3/4 front left, hunched, claws tucked, lids .55, bored", "puller"), st("s11_puller_lean_claw_half", "puller leaning back on the rear legs, big right claw half up and opened (the wind-up)", "puller")
    s0, s1 = st("s11_puller_stalks_fwd", "stalks forward", "puller.stalks"), st("s11_puller_stalks_hero", "stalks swung up-right to the hero (lids stay .55)", "puller.stalks")
    e0, e1 = st("s11_puller_pupils_fwd", "eye dots forward", "puller.pupils"), st("s11_puller_pupils_hero", "eye dots up-right to the hero", "puller.pupils")
    HT = st("s11_hero_rim_tiny", "hero crab tiny at the rim, top right", "hero_crab")
    pul = [hold(f0, h), hold(f0, s0, "stalks"), hold(f0, e0, "pupils")]
    pul += tw(sid, "puller", L - 3, e0, e1, n=10, part="pupils", over=0.0, why="eyes lead the stalks by 3 f")
    pul += tw(sid, "puller", L, s0, s1, n=12, part="stalks", over=0.03, why="'a-NOTH-er': the stalks swing to the hero, lids flat")
    pul += tw(sid, "puller", Ll, h, lb, n=10, wind=0.06, wn=4, over=0.05, why="leans back, claw half up (the wind-up of the grab)")
    beat(sid, 44, L, "puller", "tween", "stalks swing to the hero (G5)", gag=True, part="stalks", target=s1)
    shot(sid, camera=cam(sid),
         actors={"puller": A(f0, pul, lock=L), "hero_crab": A(f0, [hold(f0, HT)], on=3)},
         loops=[twitch("hero_crab", f0, f1, 30), twitch("puller", f0, L - 15, 50)])
    note(sid, f0, "all", "OPEN low 3/4 on the hunched puller, the hero tiny at the rim; soft push 1.00 -> 1.04")
    note(sid, L - 13, "puller", f"'a-NOTH-er' (S {S(44)}): eye dots {L - 13}-{L - 3}, stalks swing {L - 12}-{L} (12 f in_out, redrawn every 2 f), lids stay .55")
    note(sid, Ll - 14, "puller", f"wind-up 4 f then lean back + claw half up {Ll - 10}-{Ll} (14 f after the stalks: one staged beat), settle 5 %; {f1 - Ll} f hold")
    need(sid, "puller s11_puller_hunched/_lean_claw_half (blend) + parts stalks, pupils + twitch; hero_crab s11_hero_rim_tiny (on threes) + twitch")

def s12():
    sid = "12"; f0, f1 = fr(sid); L = B(48)
    sm, up = st("s12_puller_claw_up_smear", "puller from the side, the claw shooting up: smear drawing (2 f, the cut lands mid-move)", "puller"), st("s12_puller_claw_up", "puller, claw fully up the wall", "puller")
    po, pc = st("s12_pincer_open", "pincer open 20 deg round the hero's rear leg", "puller.pincer"), st("s12_pincer_shut", "pincer shut on the leg", "puller.pincer")
    hb = st("s12_hero_rim_back34", "hero crab on the rim, back 3/4", "hero_crab")
    he0, he1 = st("s12_hero_eyes_calm", "hero's eyes determined", "hero_crab.eyes"), st("s12_hero_eyes_wide", "hero's eyes jolted wide", "hero_crab.eyes")
    pul = [hold(f0, sm, dy=0.0), hold(f0, po, "pincer"), K(f0 + 2, ease="step", drawing=up, drawing_b=up, snap=dict(by={"dy": -6.0}, frames=10), dy=0.0, why="claw arrives up, settles 10 f")]
    SWAPS.append(dict(sid=sid, actor="puller", part=None, new=up, L=f0 + 2))
    pul += tw(sid, "puller", L, po, pc, n=8, part="pincer", over=0.0, ease="out_cubic", why="'LEG': the pincer clamps")
    hero = [hold(f0, hb), hold(f0, he0, "eyes")] + tw(sid, "hero_crab", L + 3, he0, he1, n=8, part="eyes", over=0.05, why="eyes jolt wide (3 f after)")
    beat(sid, 48, L, "puller", "tween", "pincer clamps the leg", part="pincer", target=pc)
    shot(sid, camera=cam(sid, kind="locked"), shake=[dict(f=L, kind="bump", frames=4, dx=0.0, dy=10.0)],
         actors={"puller": A(f0, pul, lock=L), "hero_crab": A(f0, hero)},
         loops=[twitch("hero_crab", f0, L - 12, 36), twitch("hero_crab", L + 12, f1, 14, amp=1.0), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw")])
    note(sid, L + 12, "hero_crab", f"after the clamp the hero's free legs struggle: twitch loop 14 f period {L + 12}-{f1} (keeps the locked hold alive)")
    note(sid, f0, "all", "LOCKED whole wall: the cut is 'GRABS' (S 1059): the claw is already shooting up (smear drawing 1049-1050), arrives on 1051 settling 6 px over 10 f")
    note(sid, L - 8, "puller.pincer + hero", f"'LEG' (S {S(48)}): pincer closes {L - 8}-{L} (out_cubic); a 4 f 10 px bump down on {L} (the shot list's bump, decaying); hero's eyes jolt wide {L - 5}-{L + 3}. Hold {f1 - L - 3} f")
    need(sid, "puller s12_puller_claw_up_smear, s12_puller_claw_up + part pincer (open/shut) reads dy; hero_crab s12_hero_rim_back34 + part eyes (calm/wide) + twitch")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = G(50); Ld = s_(53)
    pe, fb, sp = (st("s13_hero_peeling", "hero crab torn off the wall at the rim, high camera looking down", "hero_crab"),
                  st("s13_hero_fall_bellyup", "hero belly-up falling, eye stalks stretched upward (drag drawing), legs splayed", "hero_crab"),
                  st("s13_hero_splashed", "hero at the bottom in the splash, half sunk, tiny", "hero_crab"))
    ly, yk, rs = (st("s13_puller_lookcam_up", "puller at the bottom, face up to the lens, flat lids, claw up holding the leg", "puller"),
                  st("s13_puller_yank", "puller, claw yanked down (2-drawing yank, end drawing)", "puller"),
                  st("s13_puller_claw_rest", "puller, claw set down on the floor, still staring at us", "puller"))
    spl = [st(f"s13_splash_{x}", f"splash drawing {x}", "splash") for x in "abc"]
    hero = [hold(f0, pe, dy=0.0, scale=1.0)] + swap(sid, "hero_crab", L, fb, wind_px=-5.0, wn=6, settle_px=0.0, why="'PULLS': belly-up fall")
    hero += fall(dict(dy=(0.0, 980.0), scale=(1.0, 0.34)), L, Ld - L, why="falls down the wall, t squared, hits the water on 'DOWN'")
    hero += [K(Ld, ease="step", drawing=sp, drawing_b=sp, dy=980.0, scale=0.34, why="in the splash")]
    SWAPS.append(dict(sid=sid, actor="hero_crab", part=None, new=sp, L=Ld))
    pul = [hold(f0, ly)] + tw(sid, "puller", L, ly, yk, n=8, over=0.04, ease="out_cubic", why="'PULLS': the yank")
    pul += tw(sid, "puller", Ld + 14, yk, rs, n=12, over=0.0, why="sets the claw down, still staring (slow secondary)")
    beat(sid, 50, L, "hero_crab", "swap", "belly-up fall begins (G6)", gag=True, target=fb)
    beat(sid, 53, Ld, "hero_crab", "swap", "splash on 'DOWN'", target=sp)
    shot(sid, camera=cam(sid, kind="locked"), shake=[dict(f=Ld, frames=6, amp_px=10, up=2)],
         actors={"hero_crab": A(f0, hero, on=1), "puller": A(f0, pul, lock=L)},
         loops=[loop("bg:water", "rings", Ld, f1, 1.0, 40, "saw", why="splash rings spread on the water after the splash"), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw")],
         overlays=[dict(id="scratches", type="slide_scratches", text="two scratch lines from tally I down", f_in=L, **{"in": STATIC},
                        keys=[K(f, ease="linear", len=round(((f - L) / (Ld - L)) ** 2, 4)) for f in range(L, Ld + 1)]),
                   dict(id="splash", type="splash", f_in=Ld, f_out=Ld + 12, **{"in": STATIC}, out=FOUT(6), keys=[dict(f=Ld, drawing=spl[0]), dict(f=Ld + 2, drawing=spl[1]), dict(f=Ld + 4, drawing=spl[2])])])
    note(sid, f0, "all", "LOCKED high from the rim: the hero peeling off at the top, the puller at the bottom staring up at the lens (look to camera #2)")
    note(sid, L - 6, "hero + puller", f"'PULLS' (S {S(50)}): the hero is tugged UP 5 px {L - 6}-{L - 1} (anticipation), then the new drawing on {L}: belly-up, falling {L}-{Ld} keyed every frame t squared (dy 0 -> 980, scale 1 -> 0.34, on ones); the puller yanks {L - 8}-{L} (out_cubic); two scratch lines draw down behind the fall (`len` = the fall's own t squared)")
    note(sid, Ld, "hero + splash", f"'DOWN' (S {Ld}): swap to s13_hero_splashed; splash drawings a/b/c 2 f each {Ld}-{Ld + 5}, fading out 6 f; shake 10 px down, up in 2 f, back by {Ld + 6}")
    note(sid, Ld + 2, "puller", f"sets the claw down {Ld + 2}-{Ld + 14} (12 f in_out, no settle), staring at us; then still to the cut")
    need(sid, "hero_crab ON ONES: s13_hero_peeling, s13_hero_fall_bellyup, s13_hero_splashed reads dy, scale (about its middle); puller s13_puller_lookcam_up/_yank/_claw_rest (blend); overlays scratches (`len` 0-1 along the two lines), splash (drawing a/b/c, alpha)")

def s14():
    sid = "14"; f0, f1 = fr(sid); Lh = G(57); Lt = s_(59) + 1
    cr, cl = st("s14_hero_climb_back_R", "hero from below and behind, right claw up (climb R)", "hero_crab"), st("s14_hero_climb_back_L", "same, left claw up (climb L)", "hero_crab")
    sc = st("s14_hero_scratch", "hero holding on the wall, near claw scratching tally II", "hero_crab")
    pr, pd = st("s14_puller_bored_small", "puller small at the bottom of frame, flat lids .6, stalks up (eye-roll uses part eyes.roll)", "puller"), st("s14_puller_deflated", "puller deflated: body down 6 px, claws drooped", "puller")
    cyc = 12; c0 = Lh - 9 - cyc * ((Lh - 9 - f0) // cyc)
    hero = [K(f0, drawing=cr, drawing_b=cl, blend=0.0, dy=0.0), K(c0, ease="step", blend=0.5, dy=0.0), K(Lh - 9, dy=-240.0, ease="linear", why="climbs 240 px")]
    hero += [K(Lh - 9, ease="step", drawing=cr, drawing_b=sc, blend=0.0), K(Lh - 1, ease="in_out_cubic", blend=1.0, why="claw to the scratch")]
    TWEENS.append(dict(sid=sid, actor="hero_crab", part=None, a=cr, b=sc, start=Lh - 9, L=Lh - 1, n=8, wind=0, over=0))
    pul = [hold(f0, pr, **{"eyes.roll": 0.0}), K(Lh + 1, **{"eyes.roll": 0.0}), K(Lt - 10, ease="in_out_cubic", **{"eyes.roll": 1.0}, why="slow full eye-roll, 22 f")]
    pul += tw(sid, "puller", Lt, pr, pd, n=10, over=0.0, why="'TIME': deflates")
    beat(sid, 57, Lh, "tally2", "overlay", "tally II scratched (G7)", gag=True)
    beat(sid, 59, Lt, "puller", "tween", "the puller deflates (after a 24 f eye-roll)", target=pd)
    camk = cam(sid) + [dict(f=Lh - 20, pan_y=0.0), dict(f=Lh, pan_y=260.0, ease="in_out_cubic", why="tilt up with him, 20 f")]
    shot(sid, camera=sorted(camk, key=lambda k: k["f"]),
         actors={"hero_crab": A(f0, hero, lock=Lh - 1), "puller": A(f0, pul, lock=Lt)},
         overlays=[ov("tally1", f0, "tally_scratch", "I", kind=STATIC), ov("tally2", Lh, "tally_scratch", "II", kind=DRAWON(8))],
         loops=[loop("actor:hero_crab", "blend", c0, Lh - 9, 0.5, 12, phase=-math.pi / 2, why="climb R <-> L, 6 f a step, starts and ends on R"), twitch("puller", f0, Lh, 48)])
    note(sid, f0, "all", "OPEN below and behind, tally I on the wall; the hero climbs at a faster step: blend loop R <-> L (12 f period = 6 f a step) and dy 0 -> -240 linear, to a whole stride on " + str(Lh - 9))
    note(sid, Lh - 20, "camera + hero + tally2", f"'HIGH-er' (S {S(57)}): tilt up pan_y 0 -> 260 {Lh - 20}-{Lh} in_out; the near claw goes to the wall {Lh - 9}-{Lh - 1}; tally II draws on {Lh - 8}-{Lh} (G7)")
    note(sid, Lh + 1, "puller", f"slow full eye-roll {Lh + 1}-{Lt - 10} (`eyes.roll` 0 -> 1 = one turn of the look, lids .6), then deflates {Lt - 10}-{Lt} on 'TIME' (S {S(59)}); {f1 - Lt} f hold")
    need(sid, "hero_crab s14_hero_climb_back_R/_L/_scratch (blend; dy) ; puller s14_puller_bored_small/_deflated (blend) + eyes.roll (0-1 full circle of the eye dots) + twitch; overlays tally1 (static), tally2 (draw-on p); camera pan_y")

def s15():
    sid = "15"; f0, f1 = fr(sid); L = G(61); Lh = B(63)
    sp, gl = st("s15_hero_back_spread", "hero from behind and below, legs spread on the wall", "hero_crab"), st("s15_hero_grip_lost", "hero, grip lost: claws open and splayed off the wall", "hero_crab")
    cols = ["olive", "brown", "rust"]
    ra = {c: st(f"s15_claw_{c}_reach", f"{c} claw from below, reaching up at a rear leg", f"pullers3.claw_{c}") for c in cols}
    cc = {c: st(f"s15_claw_{c}_clamp", f"{c} claw clamped on the leg", f"pullers3.claw_{c}") for c in cols}
    PB = st("s15_pullers3_below", "the three owners below (olive, brown, rust), lids .55, all looking screen left (body drawing; the claws are parts)", "pullers3")
    hero = [hold(f0, sp)] + swap(sid, "hero_crab", Lh, gl, wind_px=6.0, wn=6, settle_px=-4.0, why="'HIM': grip lost")
    pul = [hold(f0, PB)] + [hold(f0, ra[c], f"claw_{c}") for c in cols]
    for i, c in enumerate(cols): pul += tw(sid, "pullers3", L + 4 * i, ra[c], cc[c], n=8, part=f"claw_{c}", over=0.05, ease="out_cubic", why=f"clamp {i + 1} of 3, 4 f apart")
    beat(sid, 61, L, "pullers3", "tween", "first of three clamps (G8a ripple)", gag=True, part="claw_olive", target=cc["olive"])
    beat(sid, 63, Lh, "hero_crab", "swap", "grip lost", target=gl)
    shot(sid, camera=cam(sid), actors={"hero_crab": A(f0, hero, lock=Lh), "pullers3": A(f0, pul, lock=L)},
         loops=[twitch("hero_crab", f0, L - 10, 30)])
    note(sid, f0, "all", "OPEN behind and below the climber (the composition 28 copies); soft push 1.00 -> 1.03")
    note(sid, L - 8, "pullers3", f"'CRABS' (S {S(61)}): three claws clamp three legs, each 8 f out_cubic, arriving {L}, {L + 4}, {L + 8} (olive, brown, rust), settle 5 %")
    note(sid, Lh - 6, "hero_crab", f"'HIM' (S {S(63)}): tugged down 6 px {Lh - 6}-{Lh - 1}, new drawing grip_lost on {Lh}, settle 4 px 10 f; {f1 - Lh} f hold")
    need(sid, "hero_crab s15_hero_back_spread, s15_hero_grip_lost reads dy + twitch; pullers3 body s15_pullers3_below + parts claw_olive/_brown/_rust (reach/clamp)")

def s16():
    sid = "16"; f0, f1 = fr(sid); L = G(66)
    PT = st("s16_pile_top", "the pile of four crabs top-down (the hero inside, only his stalks out)", "pile")
    su, sd = st("s16_stalks_up", "hero's two eye stalks poking up out of the pile", "hero_crab"), st("s16_stalks_droop", "the stalks drooped sideways", "hero_crab")
    pile = [hold(f0, PT)] + fall(dict(dy=(-80.0, 0.0)), f0, 6, why="the pile lands on the cut ('DOWN'), t squared") + [K(f0 + 6, dy=0.0, snap=dict(by={"dy": -5.0}, frames=10), why="settle 5 px, no squash")]
    hero = [hold(f0, su, dy=-80.0)] + fall(dict(dy=(-80.0, 0.0)), f0, 6) + [K(f0 + 6, dy=0.0, snap=dict(by={"dy": -5.0}, frames=10))]
    hero += tw(sid, "hero_crab", L, su, sd, n=12, over=0.0, why="'GOES': the stalks droop")
    beat(sid, 66, L, "hero_crab", "tween", "the stalks droop (G8)", gag=True, target=sd)
    shot(sid, camera=cam(sid),
         actors={"pile": A(f0, pile), "hero_crab": A(f0, hero, blinks=[1453], lock=L)},
         loops=[twitch("pile", f0 + 16, f1, 40)])
    note(sid, f0, "all", "OPEN top-down: the cut is 'DOWN' (S 1440): the pile lands in 6 f (dy -80 -> 0, t squared) and settles 5 px in 10 f (position only, no squash); soft pull 1.04 -> 1.00")
    note(sid, 1453, "hero_crab", "the stalks blink (3 f shut)")
    note(sid, L - 12, "hero_crab", f"'GOES' (S {S(66)}): the stalks droop sideways {L - 12}-{L} (12 f in_out, no overshoot); then {f1 - L} f of hold (pile legs twitch, camera pull)")
    need(sid, "pile s16_pile_top reads dy + twitch; hero_crab s16_stalks_up/_droop (blend) + blink, reads dy")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = B(72)
    F, Pb, Bk = (st("s17_fish_top_tea_tiny", "fisherman tiny from high, sitting on the crate with a mug", "fisherman"),
                 st("s17_pb_top_offer_tiny", "passer-by tiny, the lid still held out", "passerby"), st("s17_bucket_top_tiny", "the bucket tiny from high, a grey circle", "bucket"))
    shot(sid, camera=cam(sid),
         actors={"fisherman": A(f0, [hold(f0, F)]), "passerby": A(f0, [hold(f0, Pb)]), "bucket": A(f0, [hold(f0, Bk)])},
         overlays=[dict(id="claw_tip", type="claw_tip_rim", text="one tiny claw tip over the rim", f_in=L - 6, **{"in": STATIC},
                        keys=[dict(f=L - 6, rise=0.0), dict(f=L, rise=1.0, ease="out_cubic", why="up 6 f"), dict(f=L + 4, rise=1.0), dict(f=L + 12, rise=0.0, ease="in_cubic", why="drops back 8 f")], f_out=L + 13)],
         loops=[loop("bg:sea", "glitter", f0, f1, 1.0, 90, "saw"), loop("bg:steam", "phase", f0, f1, 1.0, 36, "saw", why="mug steam")])
    note(sid, f0, "all", "OPEN high wide over the pier: tiny fisherman with tea, the passer-by still holding the lid out (G9a); soft pull 1.03 -> 1.00; sea glitter")
    note(sid, L - 6, "claw_tip", f"'OUT' (S {S(72)}): one tiny claw tip rises over the rim {L - 6}-{L} (out_cubic), holds 4 f, drops back {L + 4}-{L + 12} (in_cubic)")
    need(sid, "fisherman/passerby/bucket tiny drawings; overlay claw_tip (`rise` 0-1); bg sea glitter, steam phase")

def s18():
    sid = "18"; f0, f1 = fr(sid); Ll = B(78); L = G(80)
    a, b = st("s18_small_profile_hope", "small olive crab in profile at the waterline, hopeful", "small_crab"), st("s18_small_claw_on_wall", "same, one claw set on the wall", "small_crab")
    e0, e1 = st("s18_small_eyes_hope", "eyes open, hopeful", "small_crab.eyes"), st("s18_small_eyes_flat", "eyes gone flat (lids .55)", "small_crab.eyes")
    sm = [hold(f0, a), hold(f0, e0, "eyes")] + tw(sid, "small_crab", Ll, a, b, n=12, over=0.04, why="'LET': sets one claw on the wall")
    sm += tw(sid, "small_crab", L + 3, e0, e1, n=8, part="eyes", over=0.0, why="its eyes go flat (3 f after)")
    edges = [("claw_n", "top"), ("claw_e", "right"), ("claw_s", "bottom"), ("claw_w", "left")]
    claws = [ov(cid, L, "edge_claw", f"claw from the {e} edge, clamping the small crab", kind=dict(kind="slide", frames=8, overshoot=0.0, ease="in_cubic", **{"from": e})) for cid, e in edges]
    beat(sid, 80, L, "claws", "overlay", "four claws snap on on ONE frame (G9)", gag=True)
    shot(sid, camera=cam(sid), actors={"small_crab": A(f0, sm, blinks=[1655], lock=L + 3)}, overlays=claws,
         loops=[twitch("small_crab", f0, Ll - 14, 34), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw")])
    note(sid, f0, "all", "OPEN waterline low on the small crab; blink 1655; soft push 1.00 -> 1.03")
    note(sid, Ll - 12, "small_crab", f"'LET' (S {S(78)}): one claw onto the wall {Ll - 12}-{Ll}")
    note(sid, L - 8, "claws", f"'LEAVE' (S {S(80)}): four claws strike in from the four edges {L - 8}-{L} (8 f in_cubic: accelerating into the contact, no overshoot), ALL touching on {L}; its eyes go flat {L - 5}-{L + 3}; hold {f1 - L - 3} f")
    need(sid, "small_crab s18_small_profile_hope/_claw_on_wall (blend) + part eyes (hope/flat) + blink + twitch; overlays claw_n/_e/_s/_w (slide p 0-1 from their edge to the clamp, in_cubic; p 1 = contact; rust/olive/brown/green)")

def s19():
    sid = "19"; f0, f1 = fr(sid); Lt = B(82); L = G(87)
    a, b, c = (st("s19_fish_mug", "fisherman low two-shot 3/4 left, mug in the left ball hand", "fisherman"),
               st("s19_fish_take_lid", "same, right arm out, ball hand on the lid (he has it)", "fisherman"),
               st("s19_fish_lid_tray", "same, the lid flipped over as a tray at his chest, the steaming mug set on it", "fisherman"))
    o, oe = st("s19_pb_offer", "passer-by in the EXACT offer pose of shot 6 (lid out)", "passerby"), st("s19_pb_offer_empty", "the same pose, hands up and empty (the lid now in the fisherman's hand)", "passerby")
    fish = [hold(f0, a, **{"steam.phase": 0.0})] + tw(sid, "fisherman", Lt, a, b, n=8, over=0.04, why="'WHY': takes the lid")
    fish += tw(sid, "fisherman", L, b, c, n=12, wind=0.06, over=0.05, why="'LID': flips it into a tea tray (the lid turns 180 deg through the in-betweens)")
    pb = [hold(f0, o), K(Lt, ease="step", drawing=oe, drawing_b=oe, blend=0.0, why="contact: the lid changes hands")]
    SWAPS.append(dict(sid=sid, actor="passerby", part=None, new=oe, L=Lt))
    beat(sid, 82, Lt, "fisherman", "tween", "takes the lid", target=b)
    beat(sid, 87, L, "fisherman", "tween", "lid becomes a tea tray (G10)", gag=True, target=c)
    mouth = mouth_track(range(81, 88), f1, f0)
    shot(sid, camera=cam(sid),
         actors={"fisherman": A(f0, fish, lock=L, mouth=mouth), "passerby": A(f0, pb, lock=Lt)},
         overlays=[speech(sid, "fisherman", list(range(81, 88)), f0)],
         loops=[loop("actor:fisherman", "steam.phase", f0, f1, 1.0, 36, "saw", why="steam wisps rise"), breath("fisherman", f0, f1, 3.0, 160), breath("passerby", f0, f1, 3.0, 140, 1.0)])
    note(sid, f0, "all", "OPEN low two-shot: the passer-by still in the exact offer pose; line THAT'S WHY I DON'T NEED A LID. on from the cut; mouth on 1768-1857; soft push")
    note(sid, Lt - 8, "fisherman + passerby", f"'WHY' (S {S(82)}): his arm out {Lt - 8}-{Lt} (8 f: starts 10 f after the cut); on {Lt} the lid changes hands (passer-by -> s19_pb_offer_empty, same pose)")
    note(sid, L - 18, "fisherman", f"'LID' (S {S(87)}): wind-up 6 f, flip into the tray {L - 12}-{L} (12 f, the lid turning 180 deg, mug set on it), settle 5 %; steam (`steam.phase` saw 36 f)")
    need(sid, "fisherman s19_fish_mug/_take_lid/_lid_tray (blend: lid angle 0 -> 180 deg along the arm's arc) + steam.phase + mouth + breath; passerby s19_pb_offer, s19_pb_offer_empty + breath; overlay line")

def s20():
    sid = "20"; f0, f1 = fr(sid); L = G(90)
    F = st("s20_fish_profile_sip", "fisherman in profile at the crate, mug at his lips, eyes closed happy, the lid tray under it", "fisherman")
    u, d = st("s20_pb_hands_up", "passer-by soft behind, empty hands still up", "passerby"), st("s20_pb_hands_down", "same, hands lowered to his sides", "passerby")
    pb = [hold(f0, u)] + tw(sid, "passerby", L, u, d, n=14, over=0.0, why="'SAYS': the hands finally come down")
    beat(sid, 90, L, "passerby", "tween", "empty hands lower (G10b)", gag=True, target=d)
    shot(sid, camera=cam(sid),
         actors={"fisherman": A(f0, [hold(f0, F, **{"steam.phase": 0.0})]), "passerby": A(f0, pb, lock=L)},
         loops=[loop("actor:fisherman", "steam.phase", f0, f1, 1.0, 36, "saw"), breath("fisherman", f0, f1, 3.0, 170)])
    note(sid, f0, "all", "OPEN profile on the sip; steam; soft pull 1.03 -> 1.00")
    note(sid, L - 14, "passerby", f"'SAYS' (S {S(90)}, check word set by hand): the empty hands lower {L - 14}-{L} (14 f in_out, no settle); {f1 - L} f hold")
    need(sid, "fisherman s20_fish_profile_sip + steam.phase + breath; passerby s20_pb_hands_up/_down (blend)")

# ====================================================================== PEOPLE (21-33), batch C
def s21():
    sid = "21"; f0, f1 = fr(sid); L = G(93)
    R = st("s21_ring_top", "the ring of crabs top-down, each claw on the next crab's rear leg, stalks to the centre, hero at 6 o'clock (one layer that can turn)", "ring4")
    ring = [hold(f0, R, rot_add=0.0), K(L, rot_add=0.0), K(L + 24, ease="in_cubic", rot_add=0.4, why="starts to turn"), K(f1 - 1, ease="linear", rot_add=round(0.4 + 2.0 * (f1 - 1 - L - 24) / 60, 3), why="2 deg a second")]
    beat(sid, 93, L, "ring4", "start", "the ring starts turning (G11a)", gag=True)
    shot(sid, camera=cam(sid, kind="soft", z=(1.0, 1.0)),
         actors={"ring4": A(f0, ring)},
         overlays=[dict(id="xfade_next", type="dissolve_to_next", text="shot 22's first picture (frame 2030) over this one", f_in=f1 - 6, **{"in": STATIC},
                        keys=[dict(f=f1 - 6, mix=0.0), dict(f=f1 - 1, mix=0.5, ease="linear", why="dissolve, first half")])],
         loops=[twitch("ring4", f0, f1, 42), loop("bg:water", "caustics", f0, f1, 1.0, 120, "saw")])
    note(sid, f0, "all", "OPEN top-down on the closed ring (camera still: no zoom, the match needs the size; caustics move)")
    note(sid, L, "ring4", f"'EACH' (S {S(93)}): the ring layer starts to turn (rot_add eases in over 24 f, then 2 deg a second, clockwise)")
    note(sid, f1 - 6, "xfade", f"TRANSITION match dissolve {f1 - 6}-{f1 + 5} (12 f): mix 0 -> 0.5 here, 0.5 -> 0 in 22 (same ring diameter and centre)")
    need(sid, "ring4 s21_ring_top reads rot_add (deg about the bucket centre) + twitch; overlay xfade_next (`mix` 0-0.5 of shot 22's frame-2030 picture); bg caustics")

def s22():
    sid = "22"; f0, f1 = fr(sid); Ls = B(99)
    who = ["friend", "uncle", "aunt"]
    H = st("s22_hero_table", "human hero (teal) at the table, at 6 o'clock (drawn for every `crane` value)", "hero")
    acts = {"hero": A(f0, [hold(f0, H)])}
    for i, w in enumerate(who):
        bd = st(f"s22_{w}_table", f"{w} at the table (drawn for every `crane` value)", w)
        h0, h1 = st(f"s22_{w}_head_plate", f"{w}'s head toward the plate", f"{w}.head"), st(f"s22_{w}_head_hero", f"{w}'s head turned to the hero (yaw redrawn each in-between)", f"{w}.head")
        k = [hold(f0, bd), hold(f0, h0, "head")] + tw(sid, w, Ls + 6 + 4 * i, h0, h1, n=12, part="head", over=0.03, why=f"heads turn to the hero, staggered 4 f ({i + 1}/3)")
        acts[w] = A(f0, k, blinks=[f0 + 20 + 9 * i])
        beat(sid, 99, Ls + 6 + 4 * i, w, "tween", f"{w}'s head turns to the hero (staggered group, 4 f apart)", part="head", target=h1, react="group")
    camk = cam(sid) + [dict(f=f0, crane=0.0), dict(f=Ls - 10, crane=0.0), dict(f=Ls + 50, crane=1.0, ease="in_out_cubic", why="crane down + tilt to high 3/4, 60 f")]
    shot(sid, camera=sorted(camk, key=lambda k: k["f"]), actors=acts,
         overlays=[dict(id="xfade_prev", type="dissolve_from_prev", text="shot 21's last picture (frame 2029) over this one", f_in=f0, **{"in": STATIC}, f_out=f0 + 6,
                        keys=[dict(f=f0, mix=0.5), dict(f=f0 + 5, mix=0.0, ease="linear", why="dissolve, second half")])])
    note(sid, f0, "all", "OPEN top-down on the round table: same diameter and centre as the ring (the match, G11 'PEOPLE' on the cut); dissolve ends 2035")
    note(sid, Ls - 10, "camera", f"'SAME' (S {S(99)}): crane down and tilt (camera `crane` 0 -> 1, in_out_cubic {Ls - 10}-{Ls + 50}) to a high 3/4 view; zoom soft 1.00 -> 1.08")
    note(sid, Ls - 6, "friend, uncle, aunt", f"heads turn to the hero on the crane, 12 f each, arriving {Ls + 6}, {Ls + 10}, {Ls + 14}; one blink each early ({f0 + 20}, {f0 + 29}, {f0 + 38})")
    need(sid, "camera `crane` 0-1 (0 = straight down, 1 = high 3/4; render the table set and figures through the 3D Cam at each value); hero, friend, uncle, aunt table drawings + parts head (plate/hero) + blinks; overlay xfade_prev (`mix`)")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = B(106)
    d, u = st("s23_hero_curl_down", "hero worm's-eye from the gym floor, teal tee, dumbbell down", "hero"), st("s23_hero_curl_up", "same, dumbbell curled up", "hero")
    hero = [hold(f0, d)] + tw(sid, "hero", L, d, u, n=14, wind=0.06, over=0.04, why="'GYM': curl up")
    beat(sid, 106, L, "hero", "tween", "curl up", target=u)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[2155], lock=L)}, loops=[breath("hero", f0, f1, 3.0, 120)])
    note(sid, f0, "all", "OPEN worm's-eye in the gym (rhymes 8); blink 2155; soft push 1.00 -> 1.04")
    note(sid, L - 20, "hero", f"'GYM' (S {S(106)}): wind-up 6 f (the weight dips), curl up {L - 14}-{L} (14 f in_out), settle 4 %; hold {f1 - L} f")
    need(sid, "hero s23_hero_curl_down/_up (blend) + blink + breath dy")

def s24():
    sid = "24"; f0, f1 = fr(sid); Le = B(110); L = G(112)
    F = st("s24_friend_sideeye_34R", "friend (maroon hoodie) low 3/4 right, ball hands down, innocent face", "friend")
    FC = st("s24_friend_claw_pinch", "friend, the same body: his hand is now the rust crab claw pinching the hero's teal sleeve; face still innocent", "friend")
    e0, e1 = st("s24_friend_eyes_fwd", "eyes forward, lids .55", "friend.eyes"), st("s24_friend_eyes_hero", "eye dots slid to the hero (puller side-eye spec)", "friend.eyes")
    h0, h1 = st("s24_friend_hand_down", "ball hand down", "friend.hand"), st("s24_friend_hand_lift", "ball hand lifted toward the hero's sleeve", "friend.hand")
    c0, c1 = st("s24_hero_curl_far_down", "hero far, curl down (teal)", "hero"), st("s24_hero_curl_far_up", "hero far, curl up", "hero")
    fr_ = [hold(f0, F), hold(f0, e0, "eyes"), hold(f0, h0, "hand")]
    fr_ += tw(sid, "friend", Le, e0, e1, n=10, part="eyes", over=0.0, why="'TRY-ing': side-eye")
    fr_ += tw(sid, "friend", L - 2, h0, h1, n=14, part="hand", over=0.0, why="the ball hand lifts toward the sleeve")
    fr_ += swap(sid, "friend", L, FC, wind_px=0.0, settle_px=-3.0, sn=8, why="'im-PRESS': the hand IS the claw (new drawing)")
    hero = [K(f0, drawing=c0, drawing_b=c1, blend=0.5, dy=0.0), K(L + 2, dy=0.0), K(L + 6, dy=10.0, ease="out_cubic", why="the dumbbell arm dips 10 px"), K(L + 16, dy=0.0, ease="in_out_cubic")]
    beat(sid, 110, Le, "friend", "tween", "eyes slide to the hero", part="eyes", target=e1)
    beat(sid, 112, L, "friend", "swap", "the hand is the rust claw (G12)", gag=True, target=FC)
    mouth = mouth_track(range(107, 113), f1, f0)
    shot(sid, camera=cam(sid), actors={"friend": A(f0, fr_, lock=L, mouth=mouth), "hero": A(f0, hero)},
         overlays=[speech(sid, "friend", list(range(107, 113)), f0)],
         loops=[zloop("actor:hero", "blend", f0, L, 0.5, 60, why="slow curl, 30 f each way"), breath("friend", f0, f1, 3.0, 150)])
    note(sid, f0, "all", "OPEN low 3/4 two-shot (lookdev frame 4): the friend near, the hero curling far (blend loop 60 f); line WHO ARE YOU TRYING TO IMPRESS? from the cut; mouth 2219-2307")
    note(sid, Le - 10, "friend.eyes", f"'TRY-ing' (S {S(110)}): eye dots slide to the hero {Le - 10}-{Le}")
    note(sid, L - 16, "friend.hand", f"the ball hand lifts {L - 16}-{L - 2} (14 f in_out)")
    note(sid, L, "friend + hero", f"'im-PRESS' (S {S(112)}): NEW DRAWING s24_friend_claw_pinch on {L} (settle 3 px 8 f); the hero's arm dips 10 px {L + 2}-{L + 6} out_cubic, back by {L + 16}; {f1 - L} f hold")
    need(sid, "friend s24_friend_sideeye_34R, s24_friend_claw_pinch + parts eyes, hand (ball hand only on the first drawing) + mouth + breath; hero s24_hero_curl_far_down/_up (blend loop) reads dy; overlay line")

def s25():
    sid = "25"; f0, f1 = fr(sid); L = B(116)
    r, hh = st("s25_hero_reach_sign", "hero low 3/4 at the stall (white shirt, blue tie), hand flipping the hanging sign", "hero"), st("s25_hero_hands_hips", "same, hands on hips, proud smile", "hero")
    sc, so = st("s25_sign_closed", "hanging sign, CLOSED side out (drawn at any turn angle: blend 0..1 = 0..180 deg)", "sign"), st("s25_sign_open", "the sign, OPEN side out", "sign")
    sign = [hold(f0, sc, swing=0.0)] + tw(sid, "sign", L, sc, so, n=8, over=0.0, why="'BUS-iness': spins to OPEN") + [K(L, swing=0.0), K(L + 3, swing=6.0, ease="out_cubic"), K(L + 8, swing=-2.0, ease="in_out_cubic"), K(L + 13, swing=0.0, ease="in_out_cubic", why="swing settle")]
    hero = [hold(f0, r)] + tw(sid, "hero", L + 12, r, hh, n=12, over=0.04, why="NEW POSE: hands on hips")
    beat(sid, 116, L, "sign", "tween", "sign spins to OPEN", target=so)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[2340]), "sign": A(f0, sign, lock=L, smooth=SM + ["swing"])},
         loops=[breath("hero", f0, f1, 3.0, 140)])
    note(sid, f0, "all", "OPEN low 3/4 at the stall, his hand at the sign; blink 2340; soft push")
    note(sid, L - 8, "sign + hero", f"'BUS-iness' (S {S(116)}): sign spins CLOSED -> OPEN {L - 8}-{L} (8 f), swing 0 -> 6 -> -2 -> 0 deg {L}-{L + 13}; hands to hips {L}-{L + 12}, settle 4 %; {f1 - L - 12} f hold")
    need(sid, "hero s25_hero_reach_sign/_hands_hips (blend) + blink + breath; sign s25_sign_closed/_open (blend = spin angle), `swing` deg (pendulum about the hook)")

def s26():
    sid = "26"; f0, f1 = fr(sid); Ln = B(118); L = G(119)
    U, UC = st("s26_uncle_back34_near", "uncle back 3/4 near (olive coat, flat cap), arms crossed", "uncle"), st("s26_uncle_claw_flip", "uncle, right arm out: a rust claw from the sleeve at the sign", "uncle")
    s0, s1 = st("s26_uncle_stalks_none", "no stalks: eyes in the ball head (stalk length 0)", "uncle.stalks"), st("s26_uncle_stalks_up", "eyes risen out of the head on two stalks, full length, lids .55", "uncle.stalks")
    so, sc = st("s26_sign_open", "the sign far, OPEN", "sign"), st("s26_sign_closed", "the sign, CLOSED (blend = spin angle)", "sign")
    hs, hf = st("s26_hero_hands_hips_far", "hero far, hands on hips (body)", "hero"), st("s26_hero_face_smile", "hero's face smiling", "hero.face")
    hfl = st("s26_hero_face_flat", "hero's face, mouth a flat line", "hero.face")
    Lc = L - 8
    un = [hold(f0, U), hold(f0, s0, "stalks")] + tw(sid, "uncle", Ln, s0, s1, n=8, part="stalks", over=0.0, why="'NEV-er': eyes rise out on stalks")
    un += swap(sid, "uncle", Lc, UC, wind_px=-4.0, wn=6, settle_px=3.0, sn=8, why="the claw from the sleeve takes the sign")
    sign = [hold(f0, so, swing=0.0)] + tw(sid, "sign", L, so, sc, n=8, over=0.0, why="'WORKS': flipped to CLOSED") + [K(L, swing=0.0), K(L + 3, swing=-6.0, ease="out_cubic"), K(L + 8, swing=2.0, ease="in_out_cubic"), K(L + 13, swing=0.0, ease="in_out_cubic")]
    hero = [hold(f0, hs), hold(f0, hf, "face")] + tw(sid, "hero", L + 3, hf, hfl, n=8, part="face", over=0.0, why="the smile drops (3 f after)")
    beat(sid, 118, Ln, "uncle", "tween", "eyes rise out on stalks", part="stalks", target=s1)
    beat(sid, 119, L, "sign", "tween", "the sign reads CLOSED (G13)", gag=True, target=sc)
    mouth = mouth_track(range(117, 120), f1, f0)
    shot(sid, camera=cam(sid), actors={"uncle": A(f0, un, mouth=mouth, lock=Ln), "sign": A(f0, sign, lock=L, smooth=SM + ["swing"]), "hero": A(f0, hero)},
         overlays=[speech(sid, "uncle", list(range(117, 120)), f0)], loops=[breath("uncle", f0, f1, 3.0, 160)])
    note(sid, f0, "all", "OPEN over the uncle's shoulder on the stall, sign OPEN; line THAT NEVER WORKS. from the cut; his moustache moves 2400-2466")
    note(sid, Ln - 8, "uncle.stalks", f"'NEV-er' (S {S(118)}): the eyes rise out of the ball head on two stalks {Ln - 8}-{Ln} (length 0 -> full, in_out 8 f, redrawn every 2 f)")
    note(sid, Lc - 6, "uncle", f"wind-up 4 px up {Lc - 6}-{Lc - 1}; NEW DRAWING claw at the sign on {Lc}, settle 3 px")
    note(sid, L - 8, "sign + hero", f"'WORKS' (S {S(119)}): the sign spins OPEN -> CLOSED {L - 8}-{L} (8 f), swing -6 -> 2 -> 0 deg; the hero's smile drops {L - 5}-{L + 3}; {f1 - L - 3} f hold")
    need(sid, "uncle s26_uncle_back34_near, s26_uncle_claw_flip + part stalks (none/up, length eased) + mouth (moustache) + breath; sign s26_sign_open/_closed (blend = spin) + swing; hero s26_hero_hands_hips_far + part face (smile/flat); overlay line")

def s27():
    sid = "27"; f0, f1 = fr(sid); L1, L2, L3 = B(122), B(123), B(124)
    fl = st("s27_hero_stack_floor", "hero in profile (green jumper) at the foot of a book stack, a book in hand", "hero")
    rd = st("s27_hero_stack_read", "level 1: sitting on the stack of books, reading", "hero")
    sv = st("s27_hero_stack_save", "level 2: standing on the books + a big coin jar, dropping a coin in", "hero")
    tl = st("s27_hero_stack_tall", "level 3: standing tall on top in new running shoes, chin up", "hero")
    hero = [hold(f0, fl, dy=0.0, **{"coin.fall": 0.0})]
    hero += swap(sid, "hero", L1, rd, wind_px=5.0, settle_px=-4.0, why="'READ-ing'")
    hero += swap(sid, "hero", L2, sv, wind_px=5.0, settle_px=-4.0, why="'SAV-ing'") + [K(L2 + 2, **{"coin.fall": 0.0}), K(L2 + 12, ease="in_cubic", **{"coin.fall": 1.0}, why="the coin drops into the jar")]
    hero += swap(sid, "hero", L3, tl, wind_px=5.0, settle_px=-4.0, why="'CHANG-ing'")
    for w, Lx, d in ((122, L1, rd), (123, L2, sv), (124, L3, tl)): beat(sid, w, Lx, "hero", "swap", "new stack level", target=d)
    camk = cam(sid, z=(1.0, 1.02)) + [dict(f=f0, pan_y=0.0)] + sum(([dict(f=Lx - 14, pan_y=float(180 * k)), dict(f=Lx, pan_y=float(180 * (k + 1)), ease="in_out_cubic", why="tilt up one level, 14 f")] for k, Lx in enumerate((L1, L2, L3))), [])
    shot(sid, camera=sorted(camk, key=lambda k: k["f"]), actors={"hero": A(f0, hero, on=1, blinks=[2620])}, loops=[breath("hero", L3 + 12, f1, 3.0, 150)])
    note(sid, f0, "all", "OPEN low profile in the living room (faint rivet rows: G14a), the hero at the foot of the stack; soft drift 1.00 -> 1.02")
    note(sid, L1 - 14, "camera + hero", f"three levels, each: camera pan_y +180 px in 14 f (in_out) ending on the word, the hero dips 5 px over the last 6 f, NEW DRAWING on the word, settle 4 px 10 f: 'READ-ing' {L1} (S {S(122)}), 'SAV-ing' {L2} (S {S(123)}), 'CHANG-ing' {L3} (S {S(124)}); the coin drops {L2 + 2}-{L2 + 12}")
    note(sid, L3, "hero", f"hold {f1 - L3} f on the tall pose; blink 2620; breath")
    need(sid, "hero ON ONES: s27_hero_stack_floor/_read/_save/_tall reads dy + `coin.fall` (0-1 from the hand into the jar) + blink + breath; camera pan_y (picture px; the set is one tall layer)")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = G(128); Ln = B(131)
    tb, wm = st("s28_hero_stack_top_back", "hero from behind and below on the stack top (the composition of 15)", "hero"), st("s28_hero_windmill_back", "hero tugged: knee bent, arms windmilling (arms are part arms a/b)", "hero")
    aa, ab = st("s28_arms_a", "windmill arms a", "hero.arms"), st("s28_arms_b", "windmill arms b", "hero.arms")
    DB_ = st("s28_doubters3_below", "friend (claw), uncle (claw + stalks), aunt (two claws + stalks) below, reaching up; faces deadpan up", "doubters3")
    who = ["friend", "uncle", "aunt"]
    ra = {w: st(f"s28_claw_{w}_reach", f"{w}'s rust claw reaching up at the ankle", f"doubters3.claw_{w}") for w in who}
    cc = {w: st(f"s28_claw_{w}_clamp", f"{w}'s claw clamped on the ankle", f"doubters3.claw_{w}") for w in who}
    hero = [hold(f0, tb, **{"stack.rot": 0.0}), hold(f0, aa, "arms")] + swap(sid, "hero", Ln, wm, wind_px=6.0, settle_px=-4.0, why="'NOW': the tug")
    hero += [K(Ln, **{"stack.rot": 0.0}), K(Ln + 4, ease="out_cubic", **{"stack.rot": 2.0}), K(Ln + 10, ease="in_out_cubic", **{"stack.rot": -0.8}), K(Ln + 16, ease="in_out_cubic", **{"stack.rot": 0.0}, why="stack wobble settles")]
    hero += [K(Ln, ease="step", **P("arms", drawing=aa, drawing_b=ab, blend=0.5))]
    dbt = [hold(f0, DB_)] + [hold(f0, ra[w], f"claw_{w}") for w in who]
    for i, w in enumerate(who): dbt += tw(sid, "doubters3", L + 4 * i, ra[w], cc[w], n=8, part=f"claw_{w}", over=0.05, ease="out_cubic", why=f"clamp {i + 1} of 3 (15's ripple)")
    beat(sid, 128, L, "doubters3", "tween", "first of three clamps (G14, 15's ripple)", gag=True, part="claw_friend", target=cc["friend"])
    beat(sid, 131, Ln, "hero", "swap", "the tug: windmill", target=wm)
    mouth = mouth_track(range(125, 132), f1, f0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, lock=Ln, smooth=SM + ["stack.rot"]), "doubters3": A(f0, dbt, lock=L, mouth=mouth)},
         overlays=[speech(sid, "aunt", list(range(125, 132)), f0)],
         loops=[zloop("actor:hero", "arms.blend", Ln, f1 - 20, 0.5, 16, decay=1.2, why="arms windmill, dying out")])
    note(sid, f0, "all", "OPEN behind and below (15's camera and composition, side by side on the sheet); line BETTER THAN US NOW? (the aunt) from the cut; her mouth 2644-2731")
    note(sid, L - 8, "doubters3", f"'BET-ter' (S {S(128)}): three rust claws clamp the ankle {L}, {L + 4}, {L + 8} (8 f out_cubic each: 15's ripple)")
    note(sid, Ln - 6, "hero", f"'NOW' (S {S(131)}): tugged down 6 px {Ln - 6}-{Ln - 1}, NEW DRAWING windmill on {Ln}, settle 4 px; stack.rot 0 -> 2 -> -0.8 -> 0 deg {Ln}-{Ln + 16}; arms windmill (blend loop 16 f, decaying) to {f1 - 20}")
    need(sid, "hero s28_hero_stack_top_back, s28_hero_windmill_back + part arms (a/b blend) + `stack.rot` deg (the stack about its base) reads dy; doubters3 s28_doubters3_below + parts claw_friend/_uncle/_aunt (reach/clamp) + mouth (the aunt's); overlay line")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = G(133)
    up, hid = st("s29_doubters_claws_up", "the three doubters waist-up in depth, claws up (aunt near)", "doubters3"), st("s29_doubters_claws_hidden", "all three: claws whipped behind their backs, chests out, eyes up-left lids .3; the aunt's mouth a small 'o'", "doubters3")
    us0, us1 = st("s29_uncle_stalks_full", "uncle's stalks full", "doubters3.uncle_stalks"), st("s29_uncle_stalks_half", "uncle's stalks half retracted", "doubters3.uncle_stalks")
    d = [hold(f0, up), hold(f0, us0, "uncle_stalks")] + swap(sid, "doubters3", L, hid, wind_px=4.0, wn=6, settle_px=-3.0, why="'NOT': claws behind backs, one shared frame")
    d += tw(sid, "doubters3", L + 12, us0, us1, n=8, part="uncle_stalks", over=0.0, why="the uncle's stalks half-retract")
    notes_ = [dict(ov(f"note{i + 1}", L + 6 + 8 * i, "whistle_note", "a drawn music note from the aunt's 'o' mouth", kind=FADE(6)), out=FOUT(8), f_out=min(f1, L + 56 + 8 * i),
                   keys=[dict(f=L + 6 + 8 * i, dy=0.0), dict(f=L + 56 + 8 * i, dy=-40.0, ease="linear", why="drifts up 40 px over 50 f")]) for i in range(3)]
    beat(sid, 133, L, "doubters3", "swap", "claws behind their backs (G15)", gag=True, target=hid)
    shot(sid, camera=cam(sid), actors={"doubters3": A(f0, d, lock=L)}, overlays=notes_)
    note(sid, f0, "all", "OPEN low 3/4 on the three, claws up; soft push")
    note(sid, L - 6, "doubters3", f"'NOT' (S {S(133)}): a 4 px flinch down {L - 6}-{L - 1}, ONE shared NEW DRAWING on {L} (claws hidden, innocent), settle 3 px; the uncle's stalks half-retract {L + 4}-{L + 12}; three whistle notes fade in {L}, {L + 8}, {L + 16} and drift up 40 px over 50 f (fading out at the cut)")
    need(sid, "doubters3 s29_doubters_claws_up/_hidden reads dy + part uncle_stalks (full/half); overlays note1-3 (alpha, dy px)")

def s30():
    sid = "30"; f0, f1 = fr(sid); L = s_(137) + 1
    T, Rg = st("s30_hero_stack_tall_tiny", "hero tiny on the stack top, near the rim", "hero"), st("s30_doubters_rug_tiny", "the doubters tiny on the rug, looking up", "doubters3")
    n = 68
    camk = [dict(f=f0, cx=540, cy=860)] + [dict(f=f0 + i, scale=round(1.4 - 0.4 * (1 - (1 - i / n) ** 3), 6), ease="linear") for i in range(0, n + 1, 2)]
    camk += [dict(f=f1 - 1, scale=0.995, ease="linear", why="after the stop: a very slow creep, never dead")]
    zb = 1.4 - 0.4 * (1 - (1 - (L - f0) / n) ** 3)
    beat(sid, 137, L, "camera", "camera", f"the rim and the sky ring fully in frame (scale {zb:.3f})", gag=True)
    shot(sid, camera=camk, actors={"hero": A(f0, [hold(f0, T)]), "doubters3": A(f0, [hold(f0, Rg)])}, loops=[loop("bg:sky", "drift", f0, f1, 1.0, 400, "saw", why="cloud drift in the sky ring")])
    note(sid, f0, "all", f"REVEAL crane up and back: scale 1.40 -> 1.00 out_cubic over {f0}-{f0 + n} (fast off the cut, slowing to a stop), then a creep to 0.995 by the cut")
    note(sid, L, "camera", f"'BUCK-et' (S {S(137)}): on {L} the camera is at scale {zb:.3f} about (540, 860): lay the set out so the rim and the sky ring are FULLY in frame at that scale (G16); after it nothing new; {f1 - f0 - n} f rest after the crane stops")
    need(sid, f"set: the living room inside the riveted bucket wall with tallies I and II, the rim and sky ring fully in frame at camera scale {zb:.3f}; hero, doubters tiny; bg sky drift")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(140)
    a, b = st("s31_hero_climb_reach", "hero from the rim straight down: climbing up toward us, hand reaching", "hero"), st("s31_hero_hand_rim", "same, his hand on the rim (near the lens)", "hero")
    d0, d1 = st("s31_doubters_heads_mid", "doubters small below, heads tipped up a little", "doubters3"), st("s31_doubters_heads_up", "doubters, heads tipped right up following him", "doubters3")
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=12, over=0.03, why="'CLIMB': hand reaches the rim")
    dbt = [hold(f0, d0)] + tw(sid, "doubters3", L + 4, d0, d1, n=12, over=0.0, why="heads tip up together (4 f after)")
    beat(sid, 140, L, "hero", "tween", "hand to the rim", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, lock=L, blinks=[3010]), "doubters3": A(f0, dbt, blinks=[3025])}, loops=[breath("hero", f0, f1, 3.0, 160)])
    note(sid, f0, "all", "OPEN high from the rim straight down; soft push")
    note(sid, L - 12, "hero + doubters3", f"'CLIMB' (S {S(140)}): hand to the rim {L - 12}-{L} (12 f in_out, settle 3 %); the doubters' heads tip up {L - 8}-{L + 4}; blinks 3010 (hero), 3025 (one doubter)")
    need(sid, "hero s31_hero_climb_reach/_hand_rim (blend) + blink + breath; doubters3 s31_doubters_heads_mid/_up (blend) + blink")

def s32():
    sid = "32"; f0, f1 = fr(sid); L = B(146)
    a, b = st("s32_uncle_profile_lookup", "uncle profile close, stalks up toward the hero", "uncle"), st("s32_uncle_claw_look", "same, the rust claw raised before his face, stalks bent down to look at it", "uncle")
    un = [hold(f0, a)] + tw(sid, "uncle", L, a, b, n=14, over=0.0, why="'CLIMB': he looks at his own claw (quiet)")
    beat(sid, 146, L, "uncle", "tween", "claw raised before his face", target=b)
    shot(sid, camera=cam(sid), actors={"uncle": A(f0, un, lock=L, blinks=[3118])}, loops=[breath("uncle", f0, f1, 3.0, 170)])
    note(sid, f0, "all", "OPEN profile close, quiet; soft push")
    note(sid, L - 14, "uncle", f"'CLIMB' (S {S(146)}, hedged between the k-l and the ai): claw up before his face, stalks bend to it {L - 14}-{L} (14 f in_out, no overshoot); blink 3118 (34 f after); hold")
    need(sid, "uncle s32_uncle_profile_lookup/_claw_look (blend) + blink (the stalk eyes) + breath")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = G(150); Lf = B(155)
    w, so = st("s33_row_watching", "the three seated on the floor like a cinema row, watching up; aunt with a striped popcorn bucket at her chest; uncle chewing", "doubters3"), st("s33_row_sour", "the same row: mouths pained flat, brows down; the uncle frozen mid-bite (kernel at his mouth)", "doubters3")
    t0, t1 = st("s33_tub_chest", "the aunt's tub at her chest", "doubters3.tub"), st("s33_tub_lap", "the tub lowered to her lap", "doubters3.tub")
    d = [hold(f0, w), hold(f0, t0, "tub"), K(f0, **{"chew": 0.0})] + tw(sid, "doubters3", L, w, so, n=10, over=0.0, why="'HURTS': faces go sour")
    d += tw(sid, "doubters3", Lf, t0, t1, n=20, part="tub", over=0.0, why="'FALL': the tub lowers slowly")
    beat(sid, 150, L, "doubters3", "tween", "faces sour, uncle frozen mid-bite (G17)", gag=True, target=so)
    beat(sid, 155, Lf, "doubters3", "tween", "the tub lowered to the lap", part="tub", target=t1)
    shot(sid, camera=cam(sid), actors={"doubters3": A(f0, d, lock=L, blinks=[3200])},
         light=[dict(f=f0, shadow=1.0), dict(f=L - 16, shadow=1.0), dict(f=L + 4, shadow=0.0, ease="in_out_cubic", why="the hero's shadow slides up and off their faces, 20 f")],
         loops=[zloop("actor:doubters3", "chew", f0, L - 10, 1.0, 14, why="the uncle chews (0 = shut, +-1 = jaw)")])
    note(sid, f0, "all", "OPEN low on the floor: the cinema row in the hero's shadow (light `shadow` 1), the uncle chewing (`chew` sine 14 f); soft push")
    note(sid, L - 16, "light + doubters3", f"'HURTS' (S {S(150)}): the shadow slides up and off {L - 16}-{L + 4} (20 f in_out); faces sour {L - 10}-{L} (10 f, no overshoot), the chew ends on a zero just before; blink 3200")
    note(sid, Lf - 20, "doubters3.tub", f"'FALL' (S {S(155)}): the aunt lowers the tub {Lf - 20}-{Lf} (20 f in_out); {f1 - Lf} f hold (the last joke)")
    need(sid, "doubters3 s33_row_watching/_sour (blend) + part tub (chest/lap) + `chew` (uncle jaw) + blink; light `shadow` 0-1 (the hero's shadow across their faces, sliding up)")

# ====================================================================== THE CLOSE (34-38): sincere, slow, no overshoot
def s34():
    sid = "34"; f0, f1 = fr(sid); Sc = s_(158)
    cr, cl = st("s34_hero_climb_back_dawn_R", "hero climbing at dawn, right claw up (gold light)", "hero_crab"), st("s34_hero_climb_back_dawn_L", "same, left claw up", "hero_crab")
    v = lambda f: round(-300.0 * (f - f0) / (f1 - 1 - f0), 1)
    hero = [K(f0, drawing=cr, drawing_b=cl, blend=0.5, dy=0.0), K(f1 - 1, dy=-300.0, ease="linear", why="climbs 300 px, steady")]
    beat(sid, 158, Sc, "hero_crab", "position", f"passes tally II (dy {v(Sc)})")
    shot(sid, camera=cam(sid, chans={"cy": (620.0, 580.0)}), actors={"hero_crab": A(f0, hero)},
         overlays=[ov("tally1", f0, "tally_scratch", "I", kind=STATIC), ov("tally2", f0, "tally_scratch", "II", kind=STATIC)],
         loops=[loop("actor:hero_crab", "blend", f0, f1, 0.5, 24, why="calm climb, 12 f a step")])
    note(sid, f0, "all", "OPEN low full wall at dawn, tallies I and II on the wall; the hero climbs steadily (blend loop 24 f = 12 f a step, dy 0 -> -300 linear); soft tilt 1.00 -> 1.03")
    note(sid, Sc, "hero_crab", f"'CLIMB-ing' (S {Sc}): he passes tally II: place tally II at his claw height when dy = {v(Sc)} px (frame {Sc})")
    need(sid, f"hero_crab s34_hero_climb_back_dawn_R/_L (blend loop) reads dy; overlays tally1, tally2 static (tally II at the hero's claw when dy = {v(Sc)})")

def s35():
    sid = "35"; f0, f1 = fr(sid); L = s_(161) + 1
    H = st("s35_hero_wall_front34_below", "hero worm's-eye from the bottom, on the wall, front 3/4", "hero_crab")
    p0, p1 = st("s35_hero_pupils_fwd", "eye dots forward/up", "hero_crab.pupils"), st("s35_hero_pupils_down", "eye dots down to the crabs below", "hero_crab.pupils")
    s0, s1 = st("s35_hero_stalks_up", "stalks up, lid .45", "hero_crab.stalks"), st("s35_hero_stalks_kind_down", "stalks bent down to them, kind eyes (lid .2, tilt 0)", "hero_crab.stalks")
    C = st("s35_crowd_fg_stalks", "foreground stalks of the crabs below, from behind (soft)", "crowd")
    hero = [hold(f0, H), hold(f0, p0, "pupils"), hold(f0, s0, "stalks")] + tw(sid, "hero_crab", L - 3, p0, p1, n=8, part="pupils", over=0.0) + tw(sid, "hero_crab", L, s0, s1, n=12, part="stalks", over=0.0, why="'LEAVE': he glances down, kind")
    beat(sid, 161, L, "hero_crab", "tween", "kind glance down", part="stalks", target=s1)
    shot(sid, camera=cam(sid), actors={"hero_crab": A(f0, hero, lock=L), "crowd": A(f0, [hold(f0, C)], on=3)}, loops=[twitch("crowd", f0, f1, 51), twitch("hero_crab", L + 20, f1, 60)])
    note(sid, f0, "all", "OPEN worm's-eye from the bottom, the crowd's stalks soft in front; soft push")
    note(sid, L - 11, "hero_crab", f"'LEAVE' (S {S(161)}): eye dots {L - 11}-{L - 3}, stalks bend down kind {L - 12}-{L} (12 f in_out, no overshoot); hold")
    need(sid, "hero_crab s35_hero_wall_front34_below + parts pupils, stalks + twitch; crowd s35_crowd_fg_stalks + twitch (on threes)")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = B(169); Lr = s_(171) + 1
    a, b = st("s36_hero_rim_reach", "hero near, over his shoulder at the rim, claw below the edge", "hero_crab"), st("s36_hero_rim_over", "same, claw over the rim", "hero_crab")
    pf, pl, pw = (st("s36_puller_small_flat", "the puller small at the bottom, flat, stalks level", "puller"), st("s36_puller_lookup", "puller's stalks risen, looking up at the hero", "puller"),
                  st("s36_puller_claw_wall", "puller, big claw set on the wall, about to scratch", "puller"))
    hero = [hold(f0, a)] + tw(sid, "hero_crab", L, a, b, n=14, over=0.0, why="'TOP': the claw goes over the rim (slow)")
    pul = [hold(f0, pf)] + tw(sid, "puller", Lr + 12, pf, pl, n=14, over=0.0, why="his stalks rise to look up") + tw(sid, "puller", Lr + 24, pl, pw, n=12, over=0.0, why="sets his claw on the wall")
    beat(sid, 169, L, "hero_crab", "tween", "claw over the rim", target=b)
    beat(sid, 171, Lr, "light", "light", "the sun flares")
    shot(sid, camera=cam(sid), actors={"hero_crab": A(f0, hero, lock=L), "puller": A(f0, pul)},
         light=[dict(f=f0, flare=0.0), dict(f=Lr - 14, flare=0.0), dict(f=Lr, flare=1.0, ease="in_out_cubic", why="the sun flares, 14 f")],
         overlays=[ov("tally_puller", Lr + 34, "tally_scratch", "the puller's own I, at the bottom", kind=DRAWON(10))],
         loops=[twitch("puller", f0, Lr - 2, 50), twitch("hero_crab", f0, L - 20, 55)])
    note(sid, f0, "all", "OPEN over his shoulder at the rim, looking down: the puller small at the bottom; soft push; slow and sincere")
    note(sid, L - 14, "hero_crab", f"'TOP' (S {S(169)}): the claw over the rim {L - 14}-{L} (14 f in_out, no overshoot)")
    note(sid, Lr - 14, "light + puller", f"'REAL' (S {S(171)}): flare 0 -> 1 {Lr - 14}-{Lr}; the puller's stalks rise {Lr - 2}-{Lr + 12}; claw to the wall {Lr + 12}-{Lr + 24}; his own tally I draws on {Lr + 24}-{Lr + 34} (10 f), {f1 - Lr - 34} f before the cut")
    need(sid, "hero_crab s36_hero_rim_reach/_rim_over (blend) + twitch; puller s36_puller_small_flat/_lookup/_claw_wall (blend) + twitch; light flare; overlay tally_puller (draw-on p)")

def s37():
    sid = "37"; f0, f1 = fr(sid); L = B(177); Lb = s_(180)
    H = st("s37_hero_profile_rim_calm", "hero in profile at the rim, claws on the rim, eyes forward and calm", "hero_crab")
    r, c, sl = (st("s37_claw_rising", "olive claw rising from the bottom edge, open", "olive_claw"), st("s37_claw_clamped", "olive claw clamped on the hero's rear leg", "olive_claw"),
                st("s37_claw_slipping", "olive claw opened, slipping off the leg", "olive_claw"))
    cl = [hold(f0, r, dy=120.0, alpha=1.0), K(L - 10, dy=0.0, ease="out_cubic", why="rises slowly from the bottom edge")]
    cl += tw(sid, "olive_claw", L, r, c, n=10, over=0.0, why="'LEG': clamps the rear leg")
    cl += tw(sid, "olive_claw", Lb, c, sl, n=10, over=0.0, why="'BACK': slips off by itself")
    cl += [K(Lb, dy=0.0), K(Lb + 12, dy=260.0, ease="in_cubic", why="falls away, 12 f"), K(Lb + 6, alpha=1.0), K(Lb + 12, alpha=0.0, ease="in_cubic")]
    beat(sid, 177, L, "olive_claw", "tween", "clamps the rear leg", target=c)
    beat(sid, 180, Lb, "olive_claw", "tween", "slips off by itself", target=sl)
    shot(sid, camera=cam(sid), actors={"hero_crab": A(f0, [hold(f0, H)], blinks=[3626]), "olive_claw": A(f0, cl, lock=L)})
    note(sid, f0, "all", "OPEN profile at the rim at dawn; the olive claw already rising at the cut (dy 120 -> 0 out_cubic, slow); calm drift 1.00 -> 1.02")
    note(sid, L - 10, "olive_claw", f"'LEG' (S {S(177)}): clamps {L - 10}-{L} (10 f in_out, no overshoot); the hero does not move (one slow blink at 3626, before)")
    note(sid, Lb - 10, "olive_claw", f"'BACK' (S {S(180)}): opens {Lb - 10}-{Lb}, falls away {Lb}-{Lb + 12} (dy +260 in_cubic, alpha out over the last 6 f); {f1 - Lb - 12} f still")
    need(sid, "hero_crab s37_hero_profile_rim_calm + blink; olive_claw s37_claw_rising/_clamped/_slipping (blend) reads dy, alpha")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = B(183)
    a, b = st("s38_hero_rim_stand_below34", "hero on the rim from below 3/4 (frame 1's camera at dawn)", "hero_crab"), st("s38_hero_rim_step_over", "hero stepping over the rim, a silhouette against the sun", "hero_crab")
    hero = [hold(f0, a)] + swap(sid, "hero_crab", L, b, wind_px=2.0, wn=8, settle_px=-2.0, sn=12, why="'GO-ing': steps over the rim (new drawing)")
    beat(sid, 183, L, "hero_crab", "swap", "steps over the rim", target=b)
    shot(sid, camera=cam(sid), actors={"hero_crab": A(f0, hero, lock=L, blinks=[3772])})
    note(sid, f0, "all", "OPEN frame 1's camera at dawn: the hero on the rim; soft push 1.00 -> 1.04 into the end card")
    note(sid, L - 8, "hero_crab", f"'GO-ing' (S {S(183)}): a 2 px sink over 8 f, NEW DRAWING step over on {L}, settle 2 px over 12 f; then still to the end card ({f1 - L} f)")
    need(sid, "hero_crab s38_hero_rim_stand_below34, s38_hero_rim_step_over reads dy + blink")

FUNCS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20,
         s21, s22, s23, s24, s25, s26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38]
for fn in FUNCS: fn()

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-09",
            rules="small changes = eased in-betweens of named states (drawing -> drawing_b, blend 0 -> 1 in_out_cubic 8-14 f, wind-up = blend dips "
                  "below 0, settle = snap on blend); big changes = 1-f swap to a new drawing with an eased dy wind-up and dy settle; "
                  "actors on ones (smooth), eyes/stalks and mouths redrawn every 2 frames, crowds on threes; gags land S+1, other beats S-1; mouths on the 6 spoken lines; "
                  "sincere close 34-38 without overshoot; shake only 13 (+ a 4 f bump on 12); end = the standard end card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- checks through the real timeline, every frame
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = [w for w in tl.warn if "not in the shot list" not in w]
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
# 1. landings
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None
    if b["kind"] in ("tween", "swap") and b["actor"] in SH[sid].actors:
        pre = (b["part"] + ".") if b["part"] else ""
        for f in range(max(f0, b["L"] - 6), f1):
            a = ast(sid, b["actor"], f)
            if b["kind"] == "tween" and a.get(pre + "drawing_b") == b["target"] and (a.get(pre + "blend") or 0) >= 0.999: got = f; break
            if b["kind"] == "swap" and a.get(pre + "drawing") == b["target"]: got = f; break
    elif b["kind"] == "overlay":
        oids = ["claw_n", "claw_e", "claw_s", "claw_w"] if b["actor"] == "claws" else [b["actor"]]
        ends = []
        for oid in oids:
            ends.append(next((f for f in range(max(f0, b["L"] - 14), f1) if tl.state(f)["overlays"][oid].get("p", 0) >= 0.999), None))
        got = ends[0] if len(set(ends)) == 1 else None
    else: got = b["L"]
    lo, hi = (b["S"], b["S"] + 3) if b["gag"] else ((b["S"] - 3, b["S"] + 14) if b["react"] == "group" else ((b["S"] - 3, b["S"] + 4) if b["react"] else (b["S"] - 3, b["S"] + 1)))
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"], S=b["S"], planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"], what=b["what"], ok=got is not None and lo <= got <= hi))
bad_land = [x for x in land if not x["ok"]]
# 2. every frame evaluates; pose continuity (no un-declared jumps); blend steps; stills
swapset = {(s["sid"], s["actor"], s["part"], s["L"]) for s in SWAPS}
cycles = {(sid, aid, ch[:-len("drawing")]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] for ch, v in k.items() if ch.endswith("drawing") and isinstance(v, list)}
def rest(a, pre):
    d, db, bl = a.get(pre + "drawing"), a.get(pre + "drawing_b"), a.get(pre + "blend")
    if isinstance(d, list) or d is None: return None
    bl = 0.0 if bl is None else bl
    if bl <= 0.0 + 1e-9 and d is not None: return ("rest", d, round(bl, 3))
    if bl >= 1.0 - 1e-9: return ("rest", db, round(bl, 3))
    return ("mid", d, db)
errors, jumps, bigsteps, stills = [], [], [], []
prev = None; run = 0; pid = None
def sig(st_):
    cm = st_["camera"]; parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in cm.items())), st_["shake"]]
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    for oid, o in sorted(st_["overlays"].items()): parts.append((oid, tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(o.items()) if k not in ("since_in",) and not isinstance(v, dict))))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str(st_["bg"]))
    return parts
last = {}
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); continue
    if f >= END: continue
    sid = str(st_["id"])
    for aid, a in st_["actors"].items():
        pres = {""} | {k[:-len("drawing")] for k in a if k.endswith(".drawing")}
        for pre in pres:
            if (sid, aid, pre) in cycles: continue
            key = (sid, aid, pre); r = rest(a, pre); bl = a.get(pre + "blend")
            if key in last and last[key][0] == f - 1:
                pr, pbl = last[key][1], last[key][2]
                if r and pr and r[0] == "rest" and pr[0] == "rest" and r[1] != pr[1]:
                    if not any((sid, aid, pre[:-1] if pre else None, g) in swapset for g in (f, f + 1)): jumps.append((sid, aid, pre or "-", f, pr[1], r[1]))
                same_pair = pr and r and a.get(pre + "drawing_b") == last[key][3] and a.get(pre + "drawing") == last[key][4]
                if same_pair and isinstance(bl, float) and isinstance(pbl, float) and abs(bl - pbl) > 0.5: bigsteps.append((sid, aid, pre or "-", f, round(pbl, 3), round(bl, 3)))
            last[key] = (f, r, bl, a.get(pre + "drawing_b"), a.get(pre + "drawing"))
    s = sig(st_)
    if prev is not None and s == prev and sid == pid: run += 1
    else:
        if run >= 20: stills.append((pid, f - run - 1, f - 1, run + 1))
        run = 0
    prev, pid = s, sid
# 3. tween lengths, edges, close beats, rules
tw_len = [(t["sid"], t["actor"], t["part"], t["n"]) for t in TWEENS if not (8 <= t["n"] <= 14 or t["n"] == 20)]
edge = []
for t in TWEENS:
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 10 or f1 - t["start"] < 15: edge.append((t["sid"], t["actor"], t["part"] or "-", t["start"], "lf %d / %d before the cut" % (t["start"] - f0, f1 - t["start"])))
for s in SWAPS:
    f0, f1 = SHOT[s["sid"]]["f0"], SHOT[s["sid"]]["f1"]
    if s["L"] - f0 < 10 or f1 - s["L"] < 15: edge.append((s["sid"], s["actor"], s["part"] or "-", s["L"], "swap lf %d / %d before the cut" % (s["L"] - f0, f1 - s["L"])))
acc = {}
for t in TWEENS: acc.setdefault((t["sid"], t["actor"]), []).append(t["L"])
for s in SWAPS: acc.setdefault((s["sid"], s["actor"]), []).append(s["L"])
close = [(k[0], k[1], sorted(v)) for k, v in acc.items() if any(0 < b - a < 30 for a, b in zip(sorted(v), sorted(v)[1:]))]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy"))]
scale_keys = sorted({(sid, aid) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if "scale" in k})
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
mouth_shots = sorted({sid for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() if Aa.get("mouth")}, key=int)
close_over = [(t["sid"], t["actor"], t["part"], t["over"], t["wind"]) for t in TWEENS if int(t["sid"]) >= 34 and (t["over"] or t["wind"])]
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
dead_loops = []
for sid, sh in ALL.items():
    for L_ in sh.get("loops", []):
        if not L_["channel"].endswith("blend") or not L_["target"].startswith("actor:") or abs(L_["amp"]) < 1e-9 or L_["period"] > 1e6: continue
        aid = L_["target"][6:]; pre = L_["channel"][:-len("blend")]
        for f in range(int(L_["f0"]), int(L_["f1"]), 7):
            a_ = ast(sid, aid, f)
            if a_.get(pre + "drawing") == a_.get(pre + "drawing_b"): dead_loops.append((sid, aid, pre, f)); break
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), tweens=len(TWEENS), swaps=len(SWAPS), states=len(STATES),
              landings=land, landing_problems=bad_land, frames_evaluated=TOTAL, evaluation_errors=errors[:5], undeclared_jumps=jumps[:40],
              blend_steps_over_0_5=bigsteps[:40], tween_lengths_off_ladder=tw_len, edge_moves=edge, one_actor_two_changes_under_30f=close,
              sx_sy_keys=size_keys, scale_keyed_on=scale_keys, shake_shots=shake_shots, mouth_shots=mouth_shots, overshoot_in_close=close_over,
              still_runs_20f=stills, dead_blend_loops=dead_loops, timeline_warnings=warns)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k != "landings"}, indent=0, default=str, ensure_ascii=False))

# ---------------------------------------------------------------- motion_notes.md (the Artists' list of named states, per shot)
by_shot = {}
for i, d in STATES.items(): by_shot.setdefault(d["shot"], []).append((d["who"], i, d["what"]))
MD = ["# crab_pulls: motion notes for the Artists (Choreographer, 2026-12-09)", "",
      "From `work/choreo/make_beats_full.py`, which also writes `beats_full.json` (read by `build/timeline.py`) and `work/choreo/selfcheck_full.json`. "
      f"Shot list `shotlist_full.json` ({SLJ.get('version')}), voice v2 (4039 frames, end card from {END}). 60 fps, global frame numbers.", "",
      "## How to read the beats (every shot)", "",
      "- **Named states.** Every pose an actor or part takes is a named state (ids below, per shot). `st['actors'][id]` carries `drawing`, `drawing_b` and `blend`; "
      "parts carry the same three with a prefix (`eyes.drawing`, `eyes.drawing_b`, `eyes.blend`). **Draw the state's parameters interpolated:** "
      "`params = lerp(state[drawing], state[drawing_b], blend)` - Crab claws, legs, eye look, lid and stalk; head yaw/pitch; arm shoulder/hand points - "
      "so every in-between travels on the rig's own arcs. `blend` runs from about -0.08 (the wind-up: lerp past A, away from B) to 1.06 (the settle: past B), "
      "so extrapolate linearly; do not clamp. When `drawing == drawing_b`, just draw it.",
      "- **Small changes** (arms, claws, stalks, eyes, faces, heads under 30 deg, props in the hand) are these eased in-betweens, 8-14 f (two slow ones 20 f). "
      "**Big changes** (support changes, the fall, a hand becoming a claw, a stack level, a whole-pose flip) are a 1-frame swap of `drawing` to a NEW drawing; "
      "the motion is in the frames either side as whole-drawing `dy` (an eased wind-up before, a settle after). Never bend one drawing into another.",
      "- **Ones and twos.** Bodies, claws, heads and props are on ONES: `blend` and every channel change every frame (smooth in-betweens; draw at sub-pixel positions). "
      "Eye, stalk and pupil parts are keyed in 2-frame steps (they are redrawn every 2 frames) and mouths change on a 2-frame grid. Crowds and tiny far figures are on threes. "
      "If a full parametric redraw is slow, cache each state pair at blend quantised to 1/48 (the in-betweens repeat across a move).",
      "- **dy, dx** are screen px added to the actor's placed position; `scale` (only 2, 13: the falls) is about the actor's middle; `rot_add` (21) degrees.",
      "- **Loops** are already added into the channels: `twitch` (-1..1: crab leg tips +-0.04 crab units, alternate legs opposite), breath on `dy`, "
      "`claws.blend` / `legs.blend` / `blend` swings, `steam.phase`, `chew`, `eyes.roll`. `blink` True = eyes shut (3 f).",
      "- **Mouths** (shots 6, 7, 19, 24, 26, 28): `mouth` is 'talk', 'open', 'o' or None (None = the state's own closed mouth). Use crab_cast mouth types of the same names.",
      "- **Overlays** (`st['overlays']`): draw when `on`; `p` = entrance progress (draw-on: stroke drawn 0-1; slide: from its edge 0 -> 1.04 -> 1; popin 0 -> 1.04 -> 1), "
      "times `alpha`. Keyed values (`dy`, `fall`, `len`, `rise`, `mix`, `drawing`) are in the dict. Speech lines (`line`): the shot list's `speech.text` at `at`, ARLRDBD, static from the cut except 7 (pops on 'JUST').",
      "- **Camera**: through `scenelib.camera(c, st)`; extra channels `pan_y` + `blur` (whip 7 -> 8, crane 10, tilt 14, steps 27), `crane` (22: 0 top-down -> 1 high 3/4, render through the 3D Cam), "
      "`rot` (4: 2 deg). Light: `flare` (10, 36), `shadow` (33). Shake only 13 (10 px, 6 f) and a 4 f bump on 12.", ""]
for batch, title in (("A", "Batch A - Artist 1 (pier, people on it, the held crab, first and last frames): shots 1-7, 17, 19, 20, 38"),
                     ("B", "Batch B - Artist 2 (inside the bucket): shots 8-16, 18, 34-37"),
                     ("C", "Batch C - Artist 3 (the people section): shots 21-33")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s['words']}\"   ({s['cam']})", "", "**Named states**", "", "| actor / part | state id | what |", "|---|---|---|"]
        for who, i, what in by_shot.get(sid, []): MD.append(f"| {who} | `{i}` | {what} |")
        MD += ["", "**Timing**", "", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Reads:** " + "; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: render.py's standard UNLEARN card; no beats.", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {'yes' if x['gag'] else ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
open(os.path.join(ROOT, "motion_notes.md"), "w", encoding="utf-8").write("\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md;", len(BEATS), "beats,", len(STATES), "states")
