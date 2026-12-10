"""Choreographer: crow_resentment FULL video (shotlist_full.json full-v1, 49 story shots + end card, frames 0-4978, end card from 4804), 2026-12-10.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json; checks every landing through
build/timeline.py and evaluates the timeline on every frame 0-4978.

Started from video/genius_habits/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 24). Method for THIS video (lead's brief, 2026-12-10):
  * Every change is keyed as drawing = A, drawing_b = B, blend 0 -> 1. The shot code reads both: blend >= .5 means drawing B is on screen
    (a SWAP); an Artist who draws parameters may also lerp them by blend (head tilt, membrane, pupils, the gust), and must where the notes say "eased".
  * SWAPS (poses, lock-ons, landings): a 2 f linear ramp keyed so that blend crosses .5 ON the landing frame L; settle = blend overshoot
    (1.04-1.06) easing back to 1 over 6 f (in_out). Outside the quiet zone only. No size keys on actors (no pops), no shake, hard cuts only.
  * EASED moves (glances 10-12 f, the sincere L5 lock-on 20 f, lock-on resets 14 f, quiet-zone changes 12-20 f): in_out_cubic, arrival on L.
  * THE LOCK-ON (L0-L4, G12): one recipe everywhere: 2 f swap on L, blend 1.06 settling 6 f, `crest` 0 -> 1.08 -> 1 (out_cubic 4 f, settle 6 f),
    then dead still (no breath, no blink) 30 f+; reset (16 only) 14 f in_out. L1 (7) steps the head in 2 f snaps every 8 f (`track`).
    L5 (29) eases in over 20 f and trembles 1 px on twos. G12 (48) copies the crow's recipe exactly and never resets.
  * Landing: jokes L = S + 1 (S = onset of the STRESSED VOWEL read by hand on two bands of the voice, table OV); other beats L = S - 1;
    reactions 2-4 f after the act. Where S + 1 falls inside the Director's first-15-f window, L = cut + 15 if that is <= S + 3.
  * Life: every shot's camera drifts linearly (no stop) at >= 0.5 px a frame (mean displacement over the whole frame); breathing 2-3 px over
    120-150 f on living figures (none on the dead, the time-lapse figures, or a lock-on hold); blinks 3 f shut, never on shocked or glaring faces;
    snow / leaves as saw loops. Quiet zone 2402-4611: no overshoot, no wind-up, nothing faster than 8 f.
"""
import json, os, sys, math, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SLJ = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
SHOT = {str(s["id"]): s for s in SLJ["shots"]}
ORDER = [str(s["id"]) for s in SLJ["shots"]]
WORDS = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
END = 4804; TOTAL = 4979; QUIET = (2402, 4611)

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read on lo60.npy (150-900 Hz voicing)
# and hi60.npy (4-9 kHz hiss) with bands.py / auto.py, plus syllables.json (stress.py). "hedge" = two candidates, frame check.
OV = {
    5: (63, "STONE: s hiss 48-58, t burst 62, o 63 (word start 48)"),
    8: (103, "CROW: k 94, r 95-102, o 103"),
    10: (161, "MISSED: m 159-160, i 161 (inside the first 15 f of shot 3: the turn starts at 174)"),
    11: (225, "BUT: b 223-224, u 225"),
    14: (263, "NEV-er: n + e 263 (weak after 'crow'), v 264-273, er 276"),
    15: (306, "for-GOT: for 294-298, g 299-305, o 306"),
    19: (420, "ON: o 420"),
    24: (522, "FOOD: f 512-520, oo 522"),
    28: (630, "ONE: w glide 618-628, o 630"),
    29: (654, "THING: th 646-653, i 654"),
    33: (753, "BOY: b 751-752, oi 753"),
    37: (863, "STEPPED: s 854-859, t 862, e 863"),
    41: (944, "DOVE: d 943, o 944"),
    44: (1001, "SKY: s 989-997, k 1000, ai 1001"),
    46: (1039, "at-TACKED: a 1025, t 1033-1034, a 1039"),
    51: (1164, "in-SIDE: in 1145-1154, s 1155-1162, ai 1164"),
    54: (1261, "SAT: s 1250-1259, a 1261"),
    57: (1289, "FENCE: f 1282-1288, e 1289"),
    59: (1360, "WAIT-ed: w 1352-1359, ei 1360"),
    61: (1461, "PASSED: s of 'Days' 1451-1455, p 1459, a 1461"),
    63: (1495, "THAT: th 1490-1494, a 1495"),
    65: (1550, "WEEKS: hedge: w 1546-1548, ee 1549-1561 at one level (glide); s 1568. Frame check"),
    68: (1651, "CAME: k 1646-1648, ei 1651"),
    73: (1757, "BUS-y: b 1755-1756, u 1757"),
    75: (1811, "SEEDS: s 1800-1810, ee 1811"),
    77: (1871, "SHEL-ter: sh 1862-1869, e 1871"),
    79: (1918, "READ-y: hedge: r 1916-1917, e 1918 (flat level). Frame check"),
    91: (2237, "WAIT-ing: hedge: w 2235-2236, ei 2237 (flat level). Frame check"),
    94: (2306, "re-VENGE: re 2295, v 2301-2305, e 2306"),
    99: (2484, "THIN-ner: th 2472-2482, i 2484"),
    107: (2651, "COLD: k 2646-2648, o 2651"),
    111: (2746, "NEV-er: n 2745, e 2746"),
    117: (2912, "FRO-zen: f 2902-2911, o 2912"),
    120: (3003, "FELL: f 2991-3002, e 3003 (the cut is 2990, the word start: the Director's)"),
    126: (3110, "DID-n't: d 3108, i 3110"),
    131: (3230, "NEV-er: n + e 3229-3231, v 3232-3240"),
    138: (3478, "CALL: k 3467-3477, aw 3478"),
    140: (3527, "rumi-NA-tion: ru 3511, mi 3516, n 3521-3525, a 3527"),
    143: (3643, "SAME: s 3630-3642, ei 3643"),
    146: (3710, "AND: a 3710 (the light pass is a loop, not anchored)"),
    149: (3792, "WOUND: hedge: w 3790-3791, oo 3792 (flat level)"),
    156: (3939, "BRAND: s of 'feels' 3924-3927, b 3928-3934, r 3935-3938, a 3939"),
    159: (4005, "DAY: y of 'every' 3999-4001, d 4002-4004, ei 4005"),
    168: (4188, "HURT: h 4179-4187, ur 4188"),
    172: (4297, "WARM: w 4294-4296, a 4297"),
    181: (4487, "FENCE: f 4478-4485, e 4487"),
    186: (4645, "TO: s of 'this' 4634-4639, t 4642, oo 4645"),
    188: (4663, "FRIEND: f 4654-4661, r 4662, e 4663"),
    192: (4733, "LET: l 4731-4732, e 4733"),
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

SM = ["x", "y", "dx", "dy", "alpha", "rot_add", "blend", "crest", "pupil", "lids", "track", "roll", "fly", "arc", "spin", "crawl", "exit", "reach",
      "bottle", "slide", "push", "travel", "dive", "climb", "cross", "flake", "grains", "fog", "snowfall", "cyc", "shiv", "wind", "glint", "feathers",
      "swing", "tremble", "bob", "cap.rot", "cap.slide", "head.blend", "membrane", "gust", "smear"]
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
    """1-2 f drawing swap: blend 0 on L-1, .5 on L (B on screen from L), 1 + over on L+1, settles to 1 by L+1+sn"""
    if in_quiet(L): over = 0.0
    ks = [K(L - 1, ease="step", drawing=a, drawing_b=b, blend=0.0), K(L + 1, ease="linear", why=why or None, blend=round(1.0 + over, 4))]
    if over: ks.append(K(L + 1 + sn, ease="in_out_cubic", blend=1.0))
    CHANGES.append(dict(sid=sid, actor=actor, a=a, b=b, start=L - 1, L=L, end=L + 1 + (sn if over else 0), n=2, over=over, kind=kind))
    return ks
def steps2(sid, actor, L, a, b, why=""):
    """a 3-drawing turn on twos: blend 0 / .5 / 1, each held 2 f; B (blend 1) from L, the middle drawing L-2..L-1"""
    ks = [K(L - 2, ease="step", drawing=a, drawing_b=b, blend=0.5, why=why or None), K(L, ease="step", blend=1.0)]
    ks.insert(0, K(L - 3, drawing=a, drawing_b=b, blend=0.0))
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
def crest(sid, actor, L):
    """the lock-on crest (or the holder's shoulders): 0 -> 1.08 over 4 f (out_cubic) from L, back to 1 by L + 10"""
    MOVES.append(dict(sid=sid, actor=actor, ch="crest", start=L, L=L + 4, kind="crest"))
    return [K(L, crest=0.0), K(L + 4, ease="out_cubic", crest=1.08), K(L + 10, ease="in_out_cubic", crest=1.0)]
def lockon(sid, actor, L, a, b, why):
    return swap(sid, actor, L, a, b, over=0.06, sn=6, why=why, kind="lockon") + crest(sid, actor, L)
def gravity(ch, f0, n, v0, v1, why=""):
    ks = [K(f0 + i, ease="linear", **{ch: round(v0 + (v1 - v0) * (i / n) ** 2, 4)}) for i in range(n + 1)]
    if why: ks[0]["why"] = why
    return ks

def beat(sid, word, L, actor, kind, what, rule, target=None, ch=None, v=None, gag=None, act=None):
    """rule: 'gag' (S+1), 'beat' (S-1), 'react' (2-4 f after its act, word = the act's word), 'free' (the Director's frame, no word)"""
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
    """breath on dy that starts and ends on a zero: whole half-cycles, the period stretched to fit (a short stretch = one slow half breath)"""
    n_ = f1 - f0
    if n_ < 24: return loop("actor:" + aid, "dy", f0, f0, 0.0, period, why="(too short for a breath)")
    k = max(1, int(round(n_ / (period / 2)))); per = 2.0 * n_ / k
    return loop("actor:" + aid, "dy", f0, f1, amp, round(per, 3), phase=phase, why=f"breath (smooth px), {k} half-cycles of {round(per / 2, 1)} f")
def saw(t, ch, f0, f1, period, why=""): return loop(t, ch, f0, f1, 1.0, period, kind="saw", why=why)
def snow(f0, f1, layers=(("near", 50), ("mid", 90), ("far", 150))):
    return [saw("bg:snow_" + n, "fall", f0, f1, p, why=f"snowfall {n}: phase 0-1 every {p} f") for n, p in layers]
def leaves(f0, f1): return [saw("bg:leaves_near", "fall", f0, f1, 60, why="leaves near: phase 0-1 every 60 f"), saw("bg:leaves_far", "fall", f0, f1, 110, why="leaves far")]

STATIC = dict(kind="static")
def SLIDE(n=10, frm="left"): return {"kind": "slide", "frames": n, "overshoot": 0.0, "from": frm, "ease": "out_cubic"}
def ov(oid, f, typ, text="", kind=STATIC):
    n = kind.get("frames", 0); start = f if kind.get("kind") == "static" else f - n
    return {"id": oid, "type": typ, "text": text, "f_in": start, "in": kind}
def tag_in(sid, oid, L):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, L, "source_tag", o["text"], kind=SLIDE(10))
def tag_carry(sid, oid):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, SHOT[sid]["f0"], "source_tag", o["text"], kind=STATIC)

# ---------------------------------------------------------------- camera: linear drift at >= 0.5 px a frame (mean over the whole frame)
GX, GY = np.meshgrid(np.linspace(0, 1080, 55), np.linspace(0, 1920, 97))
def mean_dist(cx, cy): return float(np.hypot(GX - cx, GY - cy).mean())
DRIFT_PX = 0.52
def cam(sid, direction=None, about=None, extra=None, cx_to=None):
    """direction 'push' (1 -> up) or 'pull' (down to 1); rate so the mean picture point moves >= DRIFT_PX a frame. extra(f) -> added scale."""
    s = SHOT[sid]; c = s["camera"]; f0, f1 = s["f0"], s["f1"]; n = f1 - 1 - f0
    cx, cy = about or c["about"]
    if direction is None: direction = "pull" if c.get("z1", 1.0) < c.get("z0", 1.0) else "push"
    r = DRIFT_PX / mean_dist(cx, cy); span = r * n if extra is not None else max(r * n, abs(c.get("z1", 1.0) - c.get("z0", 1.0)))
    z0, z1 = (1.0, 1.0 + span) if direction == "push" else (1.0 + span, 1.0)
    if extra is None:
        ks = [dict(f=f0, scale=round(z0, 6), cx=cx, cy=cy), dict(f=f1 - 1, ease="linear", scale=round(z1, 6), cx=cx_to if cx_to is not None else cx, cy=cy)]
    else:
        ks = []
        for f in range(f0, f1):
            t = (f - f0) / n; k = dict(f=f, scale=round(z0 + (z1 - z0) * t + extra(f), 6), cx=round(cx + ((cx_to - cx) * t if cx_to is not None else 0), 3), cy=cy)
            if f > f0: k["ease"] = "linear"
            ks.append(k)
    CAMS[sid] = dict(z0=round(z0, 4), z1=round(z1, 4), about=[cx, cy], direction=direction, pct_per_s=round(abs(z1 - z0) / n * 60 * 100, 2))
    return ks
CAMS = {}
def outc(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

shots, notes, needs = {}, {}, {"A": [], "B": [], "C": []}
def note(sid, f, who, what): notes.setdefault(sid, []).append((f, who, what))
def need(sid, what): needs[SHOT[sid].get("batch", "A")].append(f"shot {sid}: {what}")
def shot(sid, **kw):
    s = SHOT[sid]; kw.setdefault("f0", s["f0"]); kw.setdefault("f1", s["f1"])
    for o in kw.get("overlays", []): o.setdefault("f_out", kw["f1"])
    shots[sid] = kw
def fr(sid): CUR["sid"] = sid; return SHOT[sid]["f0"], SHOT[sid]["f1"]
def laugh_mouth(f0, f1, a="laugh_open", b="laugh_mid", every=8):
    out = []; f = f0; k = 0
    while f < f1: out.append([f, a if k % 2 == 0 else b]); f += every; k += 1
    return out

# ====================================================================== HOOK 1-4 (A)
def s1():
    sid = "1"; f0, f1 = fr(sid); L = G(5)
    a, b = st("throw_windup_34L", "boy", "arm cocked, stone in the ball hand"), st("throw_follow", "boy", "follow-through: arm forward and down, body twisted, bobble flying")
    c = st("post_calm_34", "crow", "perched calm, small, three-quarter front")
    s0, s1_ = st("in_hand", "stone", "sunk in the ball hand (drawn with the boy)"), st("flying_smear", "stone", "grey smear leaving toward the crow; `fly` 0-1 = across and out of frame left of the crow")
    boy = [hold(f0, a), K(L - 8, dy=0.0, rot_add=0.0), K(L - 2, ease="out_cubic", dy=5.0, rot_add=-2.0, why="wind-up: the cocked arm sinks back 5 px / 2 deg (6 f)"),
           K(L - 1, ease="linear", dy=5.0, rot_add=-2.0), K(L, ease="linear", dy=0.0, rot_add=0.0)] + swap(sid, "boy", L, a, b, over=0.06, sn=6, why="'STONE': the throw")
    stone = [hold(f0, s0, fly=0.0)] + swap(sid, "stone", L, s0, s1_, over=0.0) + chan(sid, "stone", "fly", L, L + 5, 0.0, 1.0, "linear", "smear crosses and leaves frame in 5 f")
    beat(sid, 5, L, "boy", "swap", "THE THROW: wind-up drawing -> follow-through (wind-up 6 f before; settle 6 f)", "gag", target=b, gag="G1")
    shot(sid, camera=cam(sid), actors={"boy": A(f0, boy), "crow": A(f0, [hold(f0, c)]), "stone": A(f0, stone)},
         loops=[breath("boy", f0, L - 9, 2.0, 120)] + leaves(f0, f1))
    note(sid, f0, "all", f"OPEN on the readable wind-up (arm cocked, stone in hand); the crow small and calm on its post. Camera push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} linear. The boy breathes 2 px; the crow does not move one feather (no breath, no blink)")
    note(sid, L - 8, "boy", f"'STONE' (S {S(5)}): wind-up {L - 8}-{L - 2} (dy +5, rot -2, out_cubic), held; SWAP to throw_follow on {L} (blend .5), settle 6 f (blend 1.06 -> 1)")
    note(sid, L, "stone", f"flying_smear on {L}; `fly` 0 -> 1 linear {L}-{L + 5}: crosses and leaves frame left of the crow; then 10 f of hold to the cut. EXCEPTION: the throw is 16 f before the cut (inside the last 24 f) because 'stone' vowel is {S(5)}; the action is a swap + 5 f smear")
    need(sid, "boy throw_windup_34L -> throw_follow (blend >= .5 = B) reads dy, rot_add; stone in_hand -> flying_smear reads fly 0-1 (path across and out); crow post_calm_34 static")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = G(8)
    c = st("post_close_34L", "crow", "close three-quarter left, sleek, calm (blink drawing)")
    s0, s1_ = st("off_left", "stone", "not in frame"), st("smear_past", "stone", "grey smear 40 px above the crown; `fly` 0-1 = left edge to right edge")
    stone = [hold(f0, s0, fly=0.0)] + swap(sid, "stone", L - 2, s0, s1_, over=0.0) + chan(sid, "stone", "fly", L - 2, L + 3, 0.0, 1.0, "linear", "crosses past the crown in 5 f, mid-crossing on L")
    beat(sid, 8, L, "stone", "chan", "the stone whips past the crown (mid-crossing); the crow does NOT move", "gag", ch="fly", v=0.4, gag="G1")
    bl = L + 21
    shot(sid, camera=cam(sid, "push"), actors={"crow": A(f0, [hold(f0, c)], blinks=[bl]), "stone": A(f0, stone)},
         loops=[breath("crow", f0, L - 6, 2.0, 120), breath("crow", L + 6, f1, 2.0, 120)] + leaves(f0, f1))
    note(sid, f0, "all", f"OPEN close on the calm crow. Director had it locked (deadpan); the lead's >= 0.5 px drift rule wins: a slow linear push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    note(sid, L - 3, "stone", f"'CROW' (S {S(8)}): smear_past from {L - 2}, `fly` 0 -> 1 linear {L - 2}-{L + 3} (5 f, 40 % across on {L}). The crow's breath stops {L - 6}-{L + 6} (Memer 4.2: not one feather)")
    note(sid, bl, "crow", f"the deadpan blink 21 f later: {bl}-{bl + 2} shut (3 f)")
    need(sid, "crow post_close_34L (blink via st['actors']['crow']['blink']) + breath dy; stone smear_past reads fly 0-1 (left edge -> right edge)")

def s3():
    sid = "3"; f0, f1 = fr(sid)
    n0 = st("ots_high_neutral", "crow", "high rear three-quarter, head turned toward the throw")
    dn = st("look_down_stone", "crow", "head turned down to the stone (blend .5 = the 30 deg in-between drawing)")
    lk = st("lockon_ots_high", "crow", "LOCK-ON: head tilted 80 deg, one eye on the boy, body sleeked; crest layer reads `crest`")
    b0, b1 = st("far_arm_up", "boy", "far, arm still up"), st("far_smile_drain", "boy", "far, smile drained to unease")
    sl = st("landing", "stone", "in the grass at the post foot; `roll` 0-1 = the last 20 px roll to rest")
    Lt = f0 + 15 + 6; L0 = G(11); Lb = L0 + 4 + 10; Lg = B(14)   # Lb: the drain starts on L0 + 4 (crest up), arrives 10 f later
    crow = [hold(f0, n0)] + steps2(sid, "crow", Lt, n0, dn, "the head turns down to the stone: 3 drawings on twos") + lockon(sid, "crow", L0, dn, lk, "'BUT': LOCK-ON L0")
    boy = [hold(f0, b0)] + ease_to(sid, "boy", Lb, b0, b1, n=10, why="reaction: the smile drains (eased 10 f, after the crest is up)")
    stone = [hold(f0, sl, roll=0.0)] + chan(sid, "stone", "roll", f0, f0 + 14, 0.0, 1.0, "out_cubic", "the stone's last roll to rest (continues the landing on the cut)")
    beat(sid, None, Lt, "crow", "twos", "head turns down to the stone (cut + 15 .. + 21; 'missed' is inside the first 15 f)", "free", target=dn)
    beat(sid, 11, L0, "crow", "swap", "LOCK-ON L0 onto the boy", "gag", target=lk, gag="G1/L0")
    beat(sid, 11, Lb - 10, "boy", "reactstart", "far away, his smile drains (starts as the crest is up)", "react", target=b1, act=L0)
    beat(sid, 14, Lg, "tag_marzluff", "overlay", "source tag slides in from the left (10 f)", "beat")
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, crow, blinks=[Lt + 20]), "boy": A(f0, boy), "stone": A(f0, stone)},
         overlays=[tag_in(sid, "tag_marzluff", Lg)],
         loops=[breath("crow", f0, L0 - 8, 2.5, 120), breath("boy", f0, f1, 1.5, 150)] + leaves(f0, f1))
    note(sid, f0, "all", f"OPEN high over the shoulder: the stone rolling its last 20 px to rest ({f0}-{f0 + 14}, out_cubic; it is still moving from the throw). Camera pull {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} linear")
    note(sid, Lt - 2, "crow", f"head turns down on twos: middle drawing {Lt - 2}-{Lt - 1} (blend .5), look_down_stone from {Lt}; one blink {Lt + 20}")
    note(sid, L0, "crow", f"'BUT' (S {S(11)}): LOCK-ON L0, 2 f swap (.5 on {L0}), blend 1.06 settling to {L0 + 7}; crest 0 -> 1.08 {L0}-{L0 + 4} -> 1 by {L0 + 10}. Breath stops {L0 - 8}: dead still to the cut ({f1 - L0} f)")
    note(sid, Lb - 10, "boy", f"smile drains {Lb - 10}-{Lb} (eased; draw the mouth by blend)")
    note(sid, Lg - 10, "tag_marzluff", f"'NEV-er' (S {S(14)}): the tag slides in {Lg - 10}-{Lg} (out_cubic), on to the cut; carried static in 4")
    need(sid, "crow ots_high_neutral -> look_down_stone (blend .5 = middle drawing) -> lockon_ots_high, reads crest 0-1.08, dy (breath); boy far_arm_up -> far_smile_drain (blend eased); stone landing reads roll 0-1")

def s4():
    sid = "4"; f0, f1 = fr(sid); L = G(15, sid)
    e0, e1 = st("eye_ecu_profile_glare", "crow", "ECU profile eye, the boy reflected"), st("membrane_sweep", "crow", "the nictitating membrane across the eye (blend = how far across)")
    crow = [hold(f0, e0)] + [K(L - 2, ease="step", drawing=e0, drawing_b=e1, blend=0.0), K(L + 2, ease="in_out_cubic", blend=1.0, why="membrane across, 4 f"),
                             K(L + 6, ease="in_out_cubic", blend=0.0, why="and back, 4 f")]
    CHANGES.append(dict(sid=sid, actor="crow", a=e0, b=e1, start=L - 2, L=L, end=L + 6, n=8, over=0.0, kind="membrane"))
    beat(sid, 15, L, "crow", "half", "the membrane shutter (B from the middle of the 4 f sweep)", "gag", target=e1, gag="G2")
    push = lambda f: 0.05 * outc((f - f0) / 30.0)
    shot(sid, camera=cam(sid, "push", extra=push), actors={"crow": A(f0, crow)}, overlays=[tag_carry(sid, "tag_marzluff")],
         loops=[loop("actor:crow", "glint", f0, f1, 0.15, 90, why="catchlight shimmer 0-15 % (the only loop)")])
    note(sid, f0, "camera", f"villain-origin push: + 0.05 out_cubic over 30 f from the cut on top of the linear drift (total {CAMS[sid]['z0']} -> {round(CAMS[sid]["z1"] + 0.05, 4)}); never stops")
    note(sid, L - 2, "crow", f"'for-GOT' (S {S(15)}, first frame allowed {f0 + 15}): membrane sweeps across {L - 2}-{L + 2} and back {L + 2}-{L + 6} (in_out, blend 0 -> 1 -> 0; blend >= .5 {L}-{L + 3}). Draw it by blend (front to back). Then the reflection holds to the cut")
    need(sid, "crow eye_ecu_profile_glare -> membrane_sweep (blend = membrane position 0-1, draw by blend), reads glint (catchlight 0-0.15); tag_marzluff static (from_cut)")

# ====================================================================== THE OBSESSION 5-14
def s5():
    sid = "5"; f0, f1 = fr(sid); L = B(19)
    a, b = st("stakeout_perched", "crow", "upright, head toward the door"), st("stakeout_hunch", "crow", "the STAKE-OUT HUNCH: shoulders up, head low, leaning forward")
    d = st("shut", "door", "")
    crow = [hold(f0, a)] + swap(sid, "crow", L, a, b, over=0.05, why="'ON': into the hunch")
    beat(sid, 19, L, "crow", "swap", "the crow shuffles into the stake-out hunch; the head trails 3 f (head.blend)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, crow, follow={"head.blend": {"from": "blend", "lag": 3}}), "door": A(f0, [hold(f0, d)])},
         loops=[breath("crow", f0, L - 6, 2.5, 120), breath("crow", L + 10, f1, 2.5, 120)] + leaves(f0, f1))
    note(sid, L, "crow", f"'ON' (S {S(19)}): swap to the hunch on {L}, settle to {L + 8}; `head.blend` = the body's blend 3 f later (the head turn trails). Breath pauses {L - 6}-{L + 10}")
    need(sid, "crow stakeout_perched -> stakeout_hunch reads head.blend (the head's own blend, 3 f behind) and dy; door shut static (STAKEOUT_CAM)")

def s6():
    sid = "6"; f0, f1 = fr(sid); L = G(24); Ll = L + 28
    c = st("feet_low_glare", "crow", "from below at the feet, head glaring off-frame (never moves)")
    w0, w1, w2 = st("worm_crawl", "worm", "crawling over the toes: `cyc` 0-1 saw = 3 crawl drawings on twos, `crawl` 0-1 = along the toes"), st("worm_lookup", "worm", "stopped on the toe, front end up"), st("worm_leave", "worm", "crawling off the far side (`crawl2` 0-1)")
    worm = [hold(f0, w0, crawl=0.0)] + chan(sid, "worm", "crawl", f0, L - 1, 0.0, 1.0, "linear", "crawls along the toes from the cut") + swap(sid, "worm", L, w0, w1, over=0.05, why="'FOOD': stops, looks up")
    worm += swap(sid, "worm", Ll, w1, w2, over=0.0) + chan(sid, "worm", "exit", Ll, Ll + 14, 0.0, 1.0, "in_cubic", "gives up, crawls off the far side (14 f)")
    beat(sid, 24, L, "worm", "swap", "the worm stops on the toe and looks up at the crow", "gag", target=w1, gag="G3")
    beat(sid, None, Ll, "worm", "swap", "the worm gives up and crawls off (28 f after the look-up)", "free", target=w2)
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, [hold(f0, c)]), "worm": A(f0, worm)},
         loops=[breath("crow", f0, f1, 2.5, 135), loop("actor:crow", "feathers", f0, f1, 1.0, 70, why="wind in the belly feathers 0-1"),
                saw("actor:worm", "cyc", f0, L - 1, 6, "crawl cycle: 3 drawings on twos"), saw("actor:worm", "cyc", Ll, Ll + 14, 6, "crawl cycle")])
    note(sid, f0, "worm", f"crawls from the cut (`crawl` 0 -> 1 linear to {L - 1}; cycle on twos); 'FOOD' (S {S(24)}): worm_lookup on {L}, settle 6 f; hold {Ll - L} f; worm_leave on {Ll}, `exit` 0 -> 1 in_cubic {Ll}-{Ll + 14}")
    note(sid, f0, "crow", "never moves: breath 2.5 px + wind in the feathers only")
    need(sid, "crow feet_low_glare reads dy, feathers; worm worm_crawl/-lookup/-leave reads cyc (saw 0-1: drawing = floor(cyc*3)), crawl, exit (0-1 paths)")

def s7():
    sid = "7"; f0, f1 = fr(sid); L1 = G(28); L2 = G(29)
    c0, c1, c2 = st("ots_lockon_left", "crow", "OTS lock-on at the cut"), st("lockon_step_track", "crow", "tracking: `track` 0-4 = the 5 stepped head angles"), st("lockon_hold", "crow", "stopped dead on the boy")
    b0, b1 = st("dribble_34R", "boy", "dribbling left to right: `cyc` saw = 3 drawings on twos, `travel` 0-1 across"), st("stop_ball", "boy", "stopped, foot on the ball")
    steps = [L1, L1 + 8, L1 + 16]
    crow = [hold(f0, c0, track=0.0)] + swap(sid, "crow", L1, c0, c1, over=0.0, why="'ONE': L1 tracking starts")
    for k, f in enumerate(steps): crow += [K(f - 1, track=float(k)), K(f + 1, ease="linear", track=float(k + 1), why="2 f snap, dead stop" if k == 0 else None)]
    crow += swap(sid, "crow", L2, c1, c2, over=0.0, why="'THING': the head stops dead with the boy")
    boy = [hold(f0, b0, travel=0.0)] + chan(sid, "boy", "travel", f0, L2, 0.0, 1.0, "linear", "dribbles across") + swap(sid, "boy", L2, b0, b1, over=0.04, why="'THING': stops")
    beat(sid, 28, L1, "crow", "swap", "LOCK-ON L1: tracking in hard 2 f steps every 8 f", "gag", target=c1, gag="G4b")
    beat(sid, 29, L2, "boy", "swap", "the boy stops; the head stops dead on the same frame", "gag", target=b1, gag="G4b")
    shot(sid, camera=cam(sid, "push", cx_to=SHOT[sid]["camera"]["about"][0] + 30), actors={"crow": A(f0, crow), "boy": A(f0, boy)},
         loops=[saw("actor:boy", "cyc", f0, L2 - 1, 6, "dribble on twos"), breath("boy", L2 + 10, f1, 2.0, 120)] + leaves(f0, f1))
    note(sid, L1, "crow", f"'ONE' (S {S(28)}): lockon_step_track from {L1}; `track` steps 0->1->2->3 in 2 f snaps at {steps} (linear over 2 f, then dead still 6 f); 'THING' (S {S(29)}): lockon_hold on {L2}, with the boy's stop")
    note(sid, f0, "boy", f"dribbles across from the cut (`travel` 0 -> 1 linear to {L2}); stop_ball on {L2}, settle 6 f; breath after")
    need(sid, "crow ots_lockon_left -> lockon_step_track (reads track 0-3, round or lerp over its 2 f) -> lockon_hold; boy dribble_34R (cyc, travel) -> stop_ball")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = G(33)
    b0, b1 = st("lawn_rear34R_ball", "boy", "rear three-quarter with the ball, unaware"), st("look_up_uneasy", "boy", "turned, looking straight up at the crow, hands drawn in (blend .5 = the middle turn drawing)")
    e = st("beak_corner", "crow_edge", "the crow's beak and head edge in the corner")
    boy = [hold(f0, b0, pupil=0.0)] + chan(sid, "boy", "pupil", L - 5, L - 2, 0.0, 1.0, "out_cubic", "eyes lead the head by 3 f") + steps2(sid, "boy", L, b0, b1, "'BOY': the slow turn, 3 drawings on twos")
    beat(sid, 33, L, "boy", "twos", "the boy turns and looks straight up at the crow (eyes lead by 3 f)", "gag", target=b1, gag="G4b")
    shot(sid, camera=cam(sid), actors={"boy": A(f0, boy, blinks=[L + 32]), "crow_edge": A(f0, [hold(f0, e)])},
         loops=[breath("boy", f0, L - 6, 2.0, 120), breath("boy", L + 8, f1, 2.0, 120), breath("crow_edge", f0, f1, 1.5, 135)] + leaves(f0, f1))
    note(sid, L - 5, "boy", f"'BOY' (S {S(33)}): pupils slide {L - 5}-{L - 2}; middle drawing {L - 2}-{L - 1}; look_up_uneasy from {L}; hold; one uneasy blink {L + 32}")
    need(sid, "boy lawn_rear34R_ball -> look_up_uneasy (blend .5 = middle) reads pupil (0-1, eyes to the crow), blink; crow_edge beak_corner reads dy")

def s9():
    sid = "9"; f0, f1 = fr(sid); L = B(37)
    a, b = st("umbrella_tiptoe_34R", "boy", "tiptoe under the umbrella, peering left; `cyc` saw = 2 tiptoe drawings, `travel` 0-1"), st("umbrella_peer_R", "boy", "eyes darted right, umbrella twitched with them (eased: draw pupils + umbrella by blend)")
    d = st("open", "door", "")
    boy = [hold(f0, a, travel=0.0)] + chan(sid, "boy", "travel", f0, L - 12, 0.0, 1.0, "linear", "tiptoes 2 steps") + ease_to(sid, "boy", L, a, b, n=10, why="'STEPPED': the eye dart right, umbrella with it")
    beat(sid, 37, L, "boy", "ease", "eyes dart right, the umbrella twitches with them (eased 10 f)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"boy": A(f0, boy, blinks=[f0 + 20]), "door": A(f0, [hold(f0, d)])},
         loops=[saw("actor:boy", "cyc", f0, L - 12, 30, "tiptoe: 2 drawings, a step every 15 f"), loop("actor:boy", "bob", f0, L - 12, 2.0, 15, why="step bob 2 px"),
                breath("boy", L + 2, f1, 2.0, 120)] + leaves(f0, f1))
    note(sid, f0, "boy", f"tiptoes from the cut: 2 steps ({f0}-{L - 12}, `cyc` saw 30 f, `travel` 0 -> 1, bob 2 px); one nervous blink {f0 + 20}")
    note(sid, L - 10, "boy", f"'STEPPED' (S {S(37)}): eye dart right {L - 10}-{L} (eased; 'out-SIDE' {OV.get(38, ('', ''))[0] or 892} is inside the last 24 f, so the dart goes on 'stepped'); hold to the cut")
    need(sid, "boy umbrella_tiptoe_34R (cyc, travel, bob) -> umbrella_peer_R (blend = pupils + umbrella twitch, eased), blink; door open static")

def s10():
    sid = "10"; f0, f1 = fr(sid); Ld = G(41); Lf = G(44)
    a, b, c = st("dive_tucked_small", "crow", "small, tucked, entering at the top"), st("dive_cycle", "crow", "the dive: `cyc` saw = 3 drawings on twos (tucked, wings back, flaring); `dive` 0-1 = drop + growth along the path"), st("dive_flare_scold", "crow", "wings flared at the bottom, beak wide open (mouth track)")
    u = st("rim_from_below", "umbrella", "")
    crow = [hold(f0, a, dive=0.0), K(Ld - 1, ease="linear", dive=0.06, why="glides at the top until 'dove'")] + swap(sid, "crow", Ld, a, b, over=0.0, why="'DOVE'")
    crow += gravity("dive", Ld - 1, Lf - Ld, 0.06, 1.0, "the drop, t squared (gravity), bottom on " + str(Lf - 1)) + swap(sid, "crow", Lf, b, c, over=0.05, sn=4, why="'SKY': flare + scold")
    mouth = [[f0, None], [Lf, "open"], [Lf + 6, "wide"], [Lf + 12, "open"], [Lf + 18, "wide"]]
    beat(sid, 41, Ld, "crow", "swap", "the DIVE starts (3-drawing cycle on twos, drop t squared)", "gag", target=b, gag="G5")
    beat(sid, 44, Lf, "crow", "swap", "wings flare wide at the bottom, beak open: the scold", "gag", target=c, gag="G5")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, crow, mouth=mouth), "umbrella": A(f0, [hold(f0, u)])},
         loops=[saw("actor:crow", "cyc", Ld, Lf - 1, 6, "dive cycle on twos"), loop("actor:umbrella", "rot_add", f0, f1, 0.6, 50, why="the dome trembles 0.6 deg")] + leaves(f0, f1))
    note(sid, Ld, "crow", f"'DOVE' (S {S(41)}): dive_cycle from {Ld}; `dive` 0.06 -> 1 keyed every frame, t squared (gravity) {Ld - 1}-{Lf - 1}; 'SKY' (S {S(44)}): dive_flare_scold on {Lf} (settle 4 f); mouth open/wide every 6 f from {Lf}")
    need(sid, "crow dive_tucked_small -> dive_cycle (cyc, dive 0-1 = drop and growth) -> dive_flare_scold (mouth 'open'/'wide'); umbrella rim_from_below reads rot_add")

def s11():
    sid = "11"; f0, f1 = fr(sid); Lb = f0 + 37; Ld = Lb + 8
    b0, b1 = st("shock_O_inside_out", "boy", "shocked O, hands up, umbrella inside out (no blink)"), st("gone_in", "boy", "gone inside (blend .5 = the sprint drawing)")
    c0, c1 = st("flying", "cap", "the red cap tugged off by the bobble: `arc` 0-1 along its eased arc to the step"), st("spin_on_step", "cap", "on the step: `spin` 0-1 decaying spin, dy = the 3 bounces")
    cr = st("tail_exit", "crow", "tail and feet exiting top (`exit` 0-1)")
    d0, d1 = st("open", "door", ""), st("slammed", "door", "")
    cap = [hold(f0, c0, arc=0.0, spin=0.0)] + chan(sid, "cap", "arc", f0, f0 + 20, 0.0, 1.0, "in_out_cubic", "eased 20 f arc to the step") + swap(sid, "cap", f0 + 21, c0, c1, over=0.0)
    bounce = []
    for (a_, n_, h_) in ((f0 + 21, 10, 14.0), (f0 + 31, 7, 7.0), (f0 + 38, 5, 3.0)):
        for i in range(n_ + 1): bounce.append(K(a_ + i, ease="linear", dy=round(-h_ * 4 * (i / n_) * (1 - i / n_), 3)))
    cap += bounce + chan(sid, "cap", "spin", f0 + 21, f0 + 55, 0.0, 1.0, "out_cubic", "spins to rest")
    boy = [hold(f0, b0)] + steps2(sid, "boy", Lb, b0, b1, "bolts inside: 2 sprint drawings on twos")
    door = [hold(f0, d0)] + swap(sid, "door", Ld, d0, d1, over=0.0, why="SLAM (2 f)")
    crow = [hold(f0, cr, exit=0.0)] + chan(sid, "crow", "exit", f0, f0 + 20, 0.0, 1.0, "in_cubic", "rises out of frame")
    beat(sid, None, Lb, "boy", "twos", "he bolts inside (2 sprint drawings)", "free", target=b1)
    beat(sid, None, Ld, "door", "swap", "the door SLAMS", "free", target=d1)
    shot(sid, camera=cam(sid, "push"), actors={"boy": A(f0, boy), "cap": A(f0, cap), "crow": A(f0, crow), "door": A(f0, door)},
         loops=[loop("actor:boy", "dx", f0, Lb - 3, 2.0, 6, decay=1.5, why="panic tremble 2 px, dying (under 0.5 s)"),
                loop("actor:door", "rot_add", Ld + 2, Ld + 26, 0.8, 8, decay=4.0, why="the slammed door shudders, 0.8 deg dying over 24 f")] + leaves(f0, f1))
    note(sid, f0, "all", f"OPEN on the shock (the cut on 'attacked' is the gag). The cap is in flight on the cut: `arc` 0 -> 1 in_out {f0}-{f0 + 20}; lands, 3 bounces (14 / 7 / 3 px) {f0 + 21}-{f0 + 43}, spins to rest by {f0 + 55}. The crow's tail rises out {f0}-{f0 + 20}. Camera: Director locked; slow push for the drift rule")
    note(sid, Lb - 2, "boy", f"bolts in on twos: sprint drawing {Lb - 2}-{Lb - 1}, gone_in from {Lb}; the door SLAMS on {Ld} (2 f swap); all still from {f0 + 55} to the cut")
    need(sid, "boy shock_O_inside_out -> gone_in (blend .5 = sprint), reads dx tremble; cap flying (arc) -> spin_on_step (spin, dy); crow tail_exit reads exit; door open -> slammed")

def s12():
    sid = "12"; f0, f1 = fr(sid); Le = G(51); Lp = Le - 2; Lr = Le + 20
    w, pk, rc = st("wall_breath_rear34", "boy", "back to the wall, catching his breath"), st("peek_gap", "boy", "curtain hooked aside, eye to the gap (eased: lean by blend)"), st("recoil_flat", "boy", "snapped flat against the wall")
    e0, e1, e2 = st("curtain_closed", "eye", ""), st("eye_in_gap", "eye", "the crow's lock-on eye filling the gap behind the glass"), st("curtain_shut", "eye", "curtain snapped shut")
    boy = [hold(f0, w)] + ease_to(sid, "boy", Lp, w, pk, n=12, why="the slow peek") + swap(sid, "boy", Lr, pk, rc, over=0.06, why="RECOIL")
    eye = [hold(f0, e0)] + swap(sid, "eye", Le, e0, e1, over=0.0, why="'in-SIDE': RIGHT THERE") + swap(sid, "eye", Lr + 1, e1, e2, over=0.0, why="the curtain snaps shut")
    beat(sid, 51, Lp, "boy", "ease", "he hooks the curtain aside and leans his eye to the gap", "free", target=pk)
    beat(sid, 51, Le, "eye", "swap", "the crow's lock-on eye is RIGHT THERE in the gap", "gag", target=e1, gag="G6")
    beat(sid, None, Lr, "boy", "swap", "RECOIL flat against the wall (20 f after the reveal)", "free", target=rc)
    shot(sid, camera=cam(sid), actors={"boy": A(f0, boy, blinks=[f0 + 18]), "eye": A(f0, eye)},
         loops=[zloop("actor:boy", "dy", f0, Lp - 12, 3.0, 50, why="catching his breath: 3 px on 50 f"), zloop("actor:boy", "dy", Lr + 9, f1, 1.5, 24, why="after the recoil: quick shallow panting")])
    note(sid, f0, "boy", f"panting 3 px / 50 f to {Lp - 12}; one blink {f0 + 18}; the peek eases {Lp - 12}-{Lp}")
    note(sid, Le, "eye", f"'in-SIDE' (S {S(51)}): eye_in_gap on {Le} (the reveal); RECOIL on {Lr} (boy, settle 6 f) and the curtain shuts on {Lr + 1}; then hold {f1 - Lr} f (shocked: no blink)")
    need(sid, "boy wall_breath_rear34 -> peek_gap (eased) -> recoil_flat, reads dy, blink; eye curtain_closed -> eye_in_gap -> curtain_shut")

def s13():
    sid = "13"; f0, f1 = fr(sid); Ls = B(54); Lk = G(57)
    a, b, c = st("stakeout_landing", "crow", "landing on the post (wings half folded)"), st("stakeout_hunch", "crow", ""), st("stakeout_lockon", "crow", "stake-out LOCK-ON, crest layer reads `crest`, body sleek")
    d0, d1 = st("shut", "door", ""), st("handle_down", "door", "the handle turned down")
    crow = [hold(f0, a, dy=0.0), K(f0 + 5, ease="out_cubic", dy=6.0, why="the landing dips 6 px"), K(f0 + 16, ease="in_out_cubic", dy=0.0)]
    crow += swap(sid, "crow", Ls, a, b, over=0.04, why="'SAT': folds into the hunch") + lockon(sid, "crow", Lk, b, c, "'FENCE': LOCK-ON L2")
    door = [hold(f0, d0)] + swap(sid, "door", Lk - 2, d0, d1, over=0.0, why="the handle turns (the trigger, 2 f before the snap)")
    beat(sid, 54, Ls, "crow", "swap", "folds its wings and settles into the stake-out hunch", "beat", target=b)
    beat(sid, 57, Lk - 2, "door", "swap", "the door handle turns (the trigger)", "beat", target=d1)
    beat(sid, 57, Lk, "crow", "swap", "LOCK-ON L2 snap, crest up, body sleeks", "gag", target=c, gag="G7b/L2")
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, crow), "door": A(f0, door)},
         loops=[breath("crow", Ls + 8, Lk - 4, 2.5, 120)] + leaves(f0, f1))
    note(sid, f0, "crow", f"lands on the cut: dy dips 6 px {f0}-{f0 + 5} and recovers by {f0 + 16} (the landing's end, not an entrance); 'SAT' (S {S(54)}): hunch on {Ls}")
    note(sid, Lk - 2, "door + crow", f"'FENCE' (S {S(57)}): the handle turns on {Lk - 2}; LOCK-ON L2 on {Lk} (2 f swap, blend 1.06 -> 1, crest {Lk}-{Lk + 4}); dead still {f1 - Lk} f to the cut")
    need(sid, "crow stakeout_landing (dy) -> stakeout_hunch -> stakeout_lockon (crest); door shut -> handle_down")

def s14():
    sid = "14"; f0, f1 = fr(sid); L = G(59, sid); Lh = L + 15; Lw = Lh + 14; Ls = Lw + 6
    c = st("lockon_head_edge", "crow", "lock-on head at the frame edge, crest up: never moves")
    d0, d1 = st("shut", "door", ""), st("crack_bottle", "door", "the door open a crack")
    h0, h1 = st("none", "hand", "not in frame"), st("bottle_set", "hand", "sleeve + ball hand with the empty bottle: `reach` 0-1 = from the crack down to the step; `bottle` 1 = the bottle left standing")
    door = [hold(f0, d0)] + swap(sid, "door", L, d0, d1, over=0.0, why="'WAIT-ed': the door opens a crack") + swap(sid, "door", Ls, d1, d0, over=0.0, why="and shuts")
    hand = [hold(f0, h0, reach=0.0, bottle=0.0)] + swap(sid, "hand", L + 4, h0, h1, over=0.0) + chan(sid, "hand", "reach", L + 4, Lh, 0.0, 1.0, "in_out_cubic", "the hand sets the bottle down (eased)")
    hand += [K(Lh + 2, bottle=1.0, ease="step", why="the bottle stays on the step")] + chan(sid, "hand", "reach", Lh + 2, Lw, 1.0, 0.0, "in_out_cubic", "the empty hand withdraws")
    beat(sid, 59, L, "door", "swap", "the door opens a crack...", "gag", target=d1, gag="G7b")
    beat(sid, None, Lh, "hand", "chan", "...a ball hand sets down an empty milk bottle", "free", ch="reach", v=1.0)
    beat(sid, None, Ls, "door", "swap", "the hand withdraws, the door shuts", "free", target=d0)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c, crest=1.0)]), "door": A(f0, door), "hand": A(f0, hand)}, loops=leaves(f0, f1))
    note(sid, L, "door + hand", f"'WAIT-ed' (S {S(59)}, first frame allowed {f0 + 15}): crack on {L}; the hand comes in {L + 4} and sets the bottle down {L + 4}-{Lh}; lets go {Lh + 2} (`bottle` 1); withdraws {Lh + 2}-{Lw}; the door shuts on {Ls}. The crow does not move (crest stays up: it lowers only by the cut to 15)")
    need(sid, "crow lockon_head_edge (crest 1, static: no breath); door shut <-> crack_bottle; hand none -> bottle_set reads reach 0-1 and bottle (0 in hand, 1 left on the step)")

# ====================================================================== WEEKS INTO WINTER 15-25
def s15():
    sid = "15"; f0, f1 = fr(sid); Ll = B(61); Ls = G(63)
    c = st("stakeout_hunch_frozen", "crow", "the hunch, pixel-identical every frame (no breath, no blink)")
    n0, n1 = st("snail_on_post", "snail", "climbing the post: `climb` 0-1 (on twos)"), st("snail_on_tail", "snail", "crossing the tail: `cross` 0-1 (on twos)")
    snail = [hold(f0, n0, climb=0.0)] + [K(f, ease="step", climb=round((f - f0) / (Ls - 1 - f0), 4)) for f in range(f0 + 2, Ls - 1, 2)] + swap(sid, "snail", Ls, n0, n1, over=0.0)
    snail += [K(f, ease="step", cross=round((f - Ls) / 30, 4)) for f in range(Ls, Ls + 31, 2)]
    light = [dict(f=f0, days=0.0), dict(f=Ll, days=0.0), dict(f=Ll + 60, ease="in_out_cubic", days=3.0, why="day, night, day ... 3 cycles in 60 f (light only)")]
    MOVES.append(dict(sid=sid, actor="light", ch="days", start=Ll, L=Ll + 60, kind="light"))
    beat(sid, 61, Ll, "light", "lightstart", "the light starts to cycle (days 0 -> 3 over 60 f)", "beat", ch="days")
    beat(sid, 63, Ls, "snail", "swap", "the snail reaches the tail and crosses it (on twos, 30 f)", "gag", target=n1, gag="G8")
    shot(sid, camera=cam(sid, "push"), actors={"crow": A(f0, [hold(f0, c)]), "snail": A(f0, snail)}, light=light)
    note(sid, f0, "all", f"TIME-LAPSE: the crow pixel-identical (no loop on it). Director locked; slow push for the drift rule ({CAMS[sid]['z0']} -> {CAMS[sid]['z1']})")
    note(sid, Ll, "light", f"'PASSED' (S {S(61)}): light `days` 0 -> 3 in_out {Ll}-{Ll + 60}: frac(days) = time of day (0 noon, .5 midnight with the window warm); 3 cycles. Snail on twos: climbs to {Ls - 1}, onto the tail {Ls} ('THAT' S {S(63)}), crosses {Ls}-{Ls + 30}")
    need(sid, "crow stakeout_hunch_frozen static; snail climb / cross (0-1, already stepped on twos); st['light']['days'] (frac = time of day)")

def s16():
    sid = "16"; f0, f1 = fr(sid); L = G(65, sid); Lr = f1 - 25
    a, b = st("profile_leaves_frozen", "crow", "right profile, leaves on its back and crown"), st("profile_lockon_leaves", "crow", "profile LOCK-ON, crest via `crest`")
    l0, l1 = st("on_crown", "leaf", "the dry leaf on its crown"), st("slide_off", "leaf", "sliding off: `slide` 0-1 (eased)")
    crow = [hold(f0, a)] + lockon(sid, "crow", L, a, b, "'WEEKS': LOCK-ON L3 (a leaf taps the door)")
    crow += [K(Lr, ease="step", drawing=b, drawing_b=a, blend=0.0, crest=1.0), K(Lr + 14, ease="in_out_cubic", blend=1.0, crest=0.0, why="slow reset, 14 f")]
    CHANGES.append(dict(sid=sid, actor="crow", a=b, b=a, start=Lr, L=Lr + 14, end=Lr + 14, n=14, over=0.0, kind="reset"))
    leaf = [hold(f0, l0, slide=0.0)] + swap(sid, "leaf", L + 2, l0, l1, over=0.0) + chan(sid, "leaf", "slide", L + 2, L + 14, 0.0, 1.0, "in_out_cubic", "the crown leaf slides off, 12 f")
    beat(sid, 65, L, "crow", "swap", "LOCK-ON L3: a dry leaf taps the door; the head snaps", "gag", target=b, gag="G8/L3")
    shot(sid, camera=cam(sid, "push", cx_to=SHOT[sid]["camera"]["about"][0] + 40), actors={"crow": A(f0, crow), "leaf": A(f0, leaf)},
         loops=[loop("bg:door_leaf", "tap", L - 4, L + 2, 1.0, 12, why="the tapping leaf at the door: 0 -> 1 -> 0 hits on L-1"), ] + leaves(f0, f1))
    note(sid, L - 4, "door leaf", f"'WEEKS' (S {S(65)} hedge, first frame allowed {f0 + 15}): the leaf at the door taps {L - 4}-{L + 2} (bg:door_leaf tap, peak {L - 1}); LOCK-ON L3 on {L}, crest {L}-{L + 4}; the crown leaf slides off {L + 2}-{L + 14}")
    note(sid, Lr, "crow", f"hold dead still {Lr - L} f, then the slow reset {Lr}-{Lr + 14} (blend back, crest 1 -> 0, in_out); still 11 f to the cut")
    need(sid, "crow profile_leaves_frozen <-> profile_lockon_leaves (crest; the reset is eased: lerp by blend if you can); leaf on_crown -> slide_off (slide 0-1); bg door_leaf tap 0-1")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = B(68)
    a, b = st("high_34_hunch", "crow", "from high three-quarter, head to the door"), st("snowcap_small", "crow", "the same with a small snow cap (dissolve by blend)")
    s0, s1_ = st("in_grass", "stone", ""), st("under_snow", "stone", "covered (dissolve by blend: the last edge fills in)")
    stone = [hold(f0, s0)] + ease_to(sid, "stone", L, s0, s1_, n=20, why="'CAME': the snow covers the stone (20 f)", kind="dissolve")
    crow = [hold(f0, a)] + ease_to(sid, "crow", L + 16, a, b, n=14, why="the snow cap stands", kind="dissolve")
    light = [dict(f=f0, snow=0.0), dict(f=f0 + 40, ease="in_out_cubic", snow=1.0, why="the yard whitens over 40 f from the cut")]
    beat(sid, 68, L, "stone", "ease", "the stone disappears under the snow (dissolve 20 f)", "beat", target=s1_)
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, crow), "stone": A(f0, stone)}, light=light,
         loops=[breath("crow", f0, f1, 2.0, 135)] + snow(f0, f1))
    note(sid, f0, "all", f"the yard whitens: light `snow` 0 -> 1 in_out {f0}-{f0 + 40}; 3 snow layers (saw loops)")
    note(sid, L - 20, "stone + crow", f"'CAME' (S {S(68)}): stone in_grass -> under_snow dissolve {L - 20}-{L}; the crow's cap {L + 2}-{L + 16} (dissolve)")
    need(sid, "crow high_34_hunch -> snowcap_small (cross-fade by blend); stone in_grass -> under_snow (cross-fade by blend); light snow 0-1; bg snow_near/mid/far fall phase")

def s18():
    sid = "18"; f0, f1 = fr(sid); Lj = G(73); Ld = G(75); Lg = Lj + 26
    c = st("rail_34R_puffed_cap", "crow", "on the rail, puffed, snow cap, glaring off-frame at the door (no blink)")
    j0, j1, j2 = st("jay_incoming", "jay", "flying in from the right: `fly` 0-1"), st("jay_land_acorn", "jay", "landed with the acorn; `head` -1..0: the glance at the door"), st("jay_doubletake_hold", "jay", "square on the crow, acorn in beak (the double-take)")
    jay = [hold(f0, j0, fly=0.0, pupil=0.0)] + chan(sid, "jay", "fly", Lj - 14, Lj - 1, 0.0, 1.0, "out_cubic", "flies in from the right edge, 13 f") + swap(sid, "jay", Lj, j0, j1, over=0.05, why="'BUS-y': lands")
    jay += [K(Lj, dy=0.0), K(Lj + 3, ease="out_cubic", dy=5.0, why="landing dip 5 px"), K(Lj + 10, ease="in_out_cubic", dy=0.0)]
    jay += chan(sid, "jay", "pupil", Lg - 3, Lg, 0.0, -1.0, "out_cubic", "eyes lead to the door") + chan(sid, "jay", "head.blend", Lg - 3 + 3, Lg + 7, 0.0, 1.0, "in_out_cubic", "the head follows to the door (10 f)")
    jay += [K(Ld - 1, pupil=-1.0, head__blend=1.0), K(Ld, ease="linear", pupil=0.0, head__blend=0.0, why="eyes and head go with the new drawing")] + swap(sid, "jay", Ld, j1, j2, over=0.04, why="'SEEDS': snaps square onto the crow")
    beat(sid, 73, Lj, "jay", "swap", "the jay lands with the acorn", "gag", target=j1, gag="G9")
    beat(sid, 75, Ld, "jay", "swap", "DOUBLE-TAKE: from the door square back onto the crow, acorn in beak", "gag", target=j2, gag="G9")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c)]), "jay": A(f0, jay)},
         loops=[breath("crow", f0, f1, 2.0, 135)] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, Lj - 14, "jay", f"'BUS-y' (S {S(73)}): flies in {Lj - 14}-{Lj - 1} (out_cubic from the right edge), lands {Lj} (dip 5 px, settle)")
    note(sid, Lg - 3, "jay", f"looks at the door: eyes {Lg - 3}-{Lg}, head {Lg}-{Lg + 7} (`head.blend`); 'SEEDS' (S {S(75)}): jay_doubletake_hold on {Ld}. The stare holds {f1 - Ld} f to the cut (CONFLICT: 'seeds' is 15 f before the cut; the Memer's 30 f hold does not fit)")
    need(sid, "crow rail_34R_puffed_cap (dy); jay jay_incoming (fly 0-1 from the right) -> jay_land_acorn (pupil -1..0 to the door, head.blend 0-1 head to the door, dy) -> jay_doubletake_hold")

def s19():
    sid = "19"; f0, f1 = fr(sid); L = G(77)
    a, b = st("box_busy", "sparrows", "three at the box, one with a feather: `push` 0-1 = the feather into the hole"), st("stuff_pop", "sparrows", "the feather in; the third sparrow's head popped out")
    c = st("tiny_far_post", "crow", "")
    sp = [hold(f0, a, push=0.0)] + chan(sid, "sparrows", "push", L - 10, L - 2, 0.0, 1.0, "in_out_cubic", "feather push 8 f") + swap(sid, "sparrows", L, a, b, over=0.05, sn=4, why="'SHEL-ter': pop-out")
    beat(sid, 77, L, "sparrows", "swap", "a sparrow pushes the feather in and the third sparrow's head pops out", "gag", target=b, gag="G9")
    shot(sid, camera=cam(sid, "push"), actors={"sparrows": A(f0, sp), "crow": A(f0, [hold(f0, c)])},
         loops=[loop("actor:sparrows", "bob", f0, L - 12, 1.5, 20, why="busy bob 1.5 px")] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, L - 10, "sparrows", f"'SHEL-ter' (S {S(77)}): feather push {L - 10}-{L - 2}; pop-out on {L} (settle 4 f)")
    need(sid, "sparrows box_busy (bob, push 0-1) -> stuff_pop; crow tiny_far_post static")

def s20():
    sid = "20"; f0, f1 = fr(sid); L = G(79, sid)
    c = st("from_below_level", "crow", "from below the chin, puffed, unmoved")
    a, b = st("line_streaming", "flock", "14-20 crows: `travel` 0-1 across to the upper right, `cyc` = 3 wing drawings on twos"), st("caller_beak_open", "flock", "the low crow calling down")
    fl = [hold(f0, a, travel=0.0)] + chan(sid, "flock", "travel", f0, f1 - 6, 0.0, 1.0, "linear", "streams across, clear by " + str(f1 - 6)) + swap(sid, "flock", L, a, b, over=0.0, why="'READ-y': the caller")
    beat(sid, 79, L, "flock", "swap", "the low crow calls down at ours; ours does not move", "gag", target=b, gag="G9")
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, [hold(f0, c)]), "flock": A(f0, fl)},
         loops=[breath("crow", f0, f1, 2.0, 135), saw("actor:flock", "cyc", f0, f1, 6, "wing beats on twos")] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, L, "flock", f"streams across from the cut (`travel` linear, clear by {f1 - 6}); 'READ-y' (S {S(79)} hedge, first frame allowed {f0 + 15}): caller_beak_open on {L}")
    need(sid, "crow from_below_level (dy); flock line_streaming (travel, cyc) -> caller_beak_open")

def s21():
    sid = "21"; f0, f1 = fr(sid)
    c = st("tiny_high_hunch", "crow", "")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c)])}, loops=snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, f0, "all", f"no beat: only snow (2 layers) and the push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    need(sid, "crow tiny_high_hunch static; bg snow")

def rule3(sid, d):
    f0, f1 = fr(sid); c = st(d, "crow", "rule-of-three crow (same framing and drift as 22)")
    shot(sid, camera=cam(sid, "push", about=SHOT["22"]["camera"]["about"]), actors={"crow": A(f0, [hold(f0, c)])},
         loops=[breath("crow", f0, f1, 2.5, 120)] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, f0, "all", f"RULE OF THREE: identical framing on the cut (scale 1.0 about {SHOT['22']['camera']['about']}), the same push rate in 22-24; only snow and a slow breath; no blink")
    need(sid, f"crow {d} (dy breath); bg snow")
def s22(): rule3("22", "rule3_cap15")
def s23(): rule3("23", "rule3_cap40")

def s24():
    sid = "24"; f0, f1 = fr(sid); L = G(91)
    a, b = st("rule3_cap70_tilt", "crow", "tottering cap (`cap.rot` deg, `cap.slide` 0-1 = off)"), st("rule3_lockon_epic", "crow", "mock-epic LOCK-ON, crest full, under the backlight")
    crow = [hold(f0, a, cap__rot=0.0, cap__slide=0.0)]
    for k, f in enumerate(range(f0 + 6, L - 4, 12)):
        crow += [K(f, cap__rot=0.0 if k == 0 else (3.0 if k % 2 else -3.0)), K(f + 2, ease="linear", cap__rot=(-3.0 if k % 2 else 3.0), why="the cap totters: a 2 f rock every 12 f" if k == 0 else None)]
    crow += [K(L - 3, cap__rot=crow[-1]["cap.rot"]), K(L - 1, ease="linear", cap__rot=0.0)]
    crow += lockon(sid, "crow", L, a, b, "'WAIT-ing': LOCK-ON L4 (the window opens)") + chan(sid, "crow", "cap.slide", L + 2, L + 12, 0.0, 1.0, "in_cubic", "the cap slides off")
    light = [dict(f=f0, backlight=0.0), dict(f=L + 2, backlight=0.0), dict(f=L + 18, ease="in_out_cubic", backlight=1.0, why="the hard backlight blazes up, 16 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="backlight", start=L + 2, L=L + 18, kind="light"))
    push = lambda f: 0.05 * outc((f - L) / 18.0) if f >= L else 0.0
    beat(sid, 91, L, "crow", "swap", "LOCK-ON L4, mock-epic: snap, crest full, the cap slides off, the backlight blazes", "gag", target=b, gag="G11/L4")
    shot(sid, camera=cam(sid, "push", about=SHOT["22"]["camera"]["about"], extra=push), actors={"crow": A(f0, crow)}, light=light,
         loops=[breath("crow", f0, L - 6, 2.5, 120)] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, f0, "crow", f"opens identical to 22/23 (scale 1.0); the cap totters in 2 f rocks every 12 f from {f0 + 6}; breath stops {L - 6}")
    note(sid, L, "crow + light + camera", f"'WAIT-ing' (S {S(91)} hedge): LOCK-ON L4 on {L}, crest {L}-{L + 4}; cap slides off {L + 2}-{L + 12} (in_cubic); backlight 0 -> 1 {L + 2}-{L + 18}; the camera push + 0.05 out_cubic {L}-{L + 18} on top of the drift (the one fast push). Still from {L + 18} to the cut ({f1 - L - 18} f)")
    need(sid, "crow rule3_cap70_tilt (cap.rot deg, cap.slide 0-1) -> rule3_lockon_epic (crest); st['light']['backlight'] 0-1")

def s25():
    sid = "25"; f0, f1 = fr(sid); Lw = f0 + 31; Lb = f0 + 55
    c = st("ots_lockon_head_door", "crow", "lock-on head over the shoulder, eye on the door: never moves")
    b0, b1 = st("hang_feeder_smile", "boy", "at the open window, hanging the feeder, smiling"), st("window_shut_gone", "boy", "window shut, boy gone, warm light stays")
    r0, r1 = st("none", "birds", "no birds"), st("feeder_eating", "birds", "jay + 3 sparrows on the feeder: `fly` 0-1 = flying in, `cyc` = 2 peck drawings on twos")
    boy = [hold(f0, b0)] + swap(sid, "boy", Lw, b0, b1, over=0.0, why="shuts the window and goes")
    birds = [hold(f0, r0, fly=0.0)] + swap(sid, "birds", Lb - 12, r0, r1, over=0.0) + chan(sid, "birds", "fly", Lb - 12, Lb, 0.0, 1.0, "out_cubic", "fly in, 12 f")
    beat(sid, None, Lw, "boy", "swap", "the boy shuts the window and goes (+30 after 'revenge' starts; the feeder is the undercut on the cut)", "free", target=b1)
    beat(sid, None, Lb, "birds", "chan", "the jay and three sparrows land on the feeder and peck", "free", ch="fly", v=1.0)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c, crest=1.0)]), "boy": A(f0, boy, blinks=[f0 + 14]), "birds": A(f0, birds)},
         loops=[saw("actor:birds", "cyc", Lb, 2360, 4, "pecking on twos, stops at 2360")] + snow(f0, f1, (("near", 60), ("far", 140))))
    note(sid, f0, "all", f"OPEN on the undercut: the boy smiling, hanging the feeder (the cut on 'revenge' carries the gag); one blink {f0 + 14}. The crow never moves (no breath)")
    note(sid, Lw, "boy + birds", f"the window shuts / boy gone on {Lw}; birds fly in {Lb - 12}-{Lb} and peck on twos to 2360; then ALL STILL to the cut (the 1.2 s beat, {f1 - 2360} f of camera drift only)")
    need(sid, "crow ots_lockon_head_door static (crest 1); boy hang_feeder_smile -> window_shut_gone, blink; birds none -> feeder_eating (fly 0-1, cyc 0-1 = 2 pecks)")

# ====================================================================== QUIET: THE CROW WASTES AWAY 26-31, THE FALL 32-35
def s26():
    sid = "26"; f0, f1 = fr(sid); L = B(99)
    a, b = st("profile_thin", "crow", "thin, left profile close, neck showing, frost tips, silver rim"), st("profile_thin_gust", "crow", "the breast feathers parted by the gust (eased: draw by blend)")
    crow = [hold(f0, a)] + ease_to(sid, "crow", L, a, b, n=14, why="'THIN-ner': a cold gust parts the breast feathers") + [K(L + 10, ease="step", drawing=b, drawing_b=a, blend=0.0), K(L + 30, ease="in_out_cubic", blend=1.0, why="and they settle back (20 f)")]
    CHANGES.append(dict(sid=sid, actor="crow", a=b, b=a, start=L + 10, L=L + 30, end=L + 30, n=20, over=0.0, kind="eased"))
    beat(sid, 99, L, "crow", "ease", "a cold gust parts the breast feathers, eased 14 f (not a joke)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, crow, blinks=[f0 + 40])}, loops=[breath("crow", f0, L - 16, 2.0, 150), breath("crow", L + 32, f1, 2.0, 150)])
    note(sid, f0, "crow", f"QUIET. Breath 2 px / 150 f (slower, shallower); one blink {f0 + 40} (3 f)")
    note(sid, L - 14, "crow", f"'THIN-ner' (S {S(99)}): gust {L - 14}-{L} (in_out), held 10 f, settles back {L + 10}-{L + 30}")
    need(sid, "crow profile_thin <-> profile_thin_gust (eased: lerp the feathers by blend), dy, blink")

def s27():
    sid = "27"; f0, f1 = fr(sid)
    c = st("tiny_night_rear", "crow", "")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c)])}, loops=snow(f0, f1, (("near", 70), ("far", 150))) + [loop("light", "window", f0, f1, 0.04, 37, why="the warm window flickers 4 %")])
    note(sid, f0, "all", "QUIET. No beat: falling snow and the window's slight flicker (light `window` +-0.04)")
    need(sid, "crow tiny_night_rear static; bg snow; st['light']['window'] (+-0.04 flicker)")

def s28():
    sid = "28"; f0, f1 = fr(sid); L = B(107)
    a, b = st("shiver_low_34R", "crow", "frost-thin, shivering: `shiv` saw 0-1 -> offset +2 px if shiv < .5 else -2 px"), st("shiver_tight", "crow", "pulled tighter, smaller and rounder (eased 12 f)")
    crow = [hold(f0, a)] + ease_to(sid, "crow", L, a, b, n=12, why="'COLD': pulls itself tighter")
    beat(sid, 107, L, "crow", "ease", "it pulls itself tighter (a smaller, rounder drawing); the shiver gets faster", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, crow, blinks=[f0 + 26])},
         loops=[saw("actor:crow", "shiv", f0, L - 12, 8, "shiver: 4 f each side (2 px)"), saw("actor:crow", "shiv", L - 12, f1, 4, "faster: 2 f each side, on twos")] + snow(f0, f1, (("near", 70), ("far", 150))))
    note(sid, f0, "crow", f"QUIET. The shiver is a drawing offset, not a camera shake: `shiv` saw, 8 f period (4 f each side) to {L - 12}, then 4 f (on twos); one blink {f0 + 26}")
    note(sid, L - 12, "crow", f"'COLD' (S {S(107)}): pulls tighter {L - 12}-{L} (eased)")
    need(sid, "crow shiver_low_34R -> shiver_tight (eased), reads shiv (saw: +2 px when < .5, -2 px when >= .5), blink")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = B(111)
    a, b = st("eye_ecu_frost", "crow", "ECU profile eye, dull and frosted"), st("eye_ecu_lockon_frost", "crow", "the same tilted into the lock-on (SINCERE: lerp the tilt by blend, never a snap)")
    crow = [hold(f0, a)] + ease_to(sid, "crow", L, a, b, n=20, why="'NEV-er': L5, eased in over 20 f", kind="sincere")
    beat(sid, 111, L, "crow", "ease", "L5 SINCERE: the head eases into the lock-on over 20 f and trembles", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, crow)}, loops=[saw("actor:crow", "tremble", L - 10, f1, 4, "1 px tremble on twos: +1 px if < .5 else -1 px")] + snow(f0, f1, (("near", 70),)))
    note(sid, L - 20, "crow", f"QUIET. 'NEV-er' (S {S(111)}): L5 eases in {L - 20}-{L} (in_out_cubic; draw the tilt by blend: B is NOT swapped in at .5); the tremble (1 px on twos) starts at {L - 10} and runs to the cut. No blink. NOT a joke")
    need(sid, "crow eye_ecu_frost -> eye_ecu_lockon_frost: LERP the tilt by blend (no threshold swap); tremble saw (+-1 px on twos)")

def s30():
    sid = "30"; f0, f1 = fr(sid)
    c = st("stakeout_lockon_frost", "crow", "frost-thin lock-on from the stake-out camera")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c, crest=1.0)])}, loops=[breath("crow", f0, f1, 1.5, 150)] + snow(f0, f1))
    note(sid, f0, "all", "QUIET. Only snow and a slow, shallow breath (1.5 px / 150 f)")
    need(sid, "crow stakeout_lockon_frost (dy); bg snow")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = B(117)
    c = st("tiny_high_frozen", "crow", "motionless (no breath)")
    light = [dict(f=f0, sun=0.0), dict(f=L, sun=0.0), dict(f=L + 30, ease="in_out_cubic", sun=1.0, why="the first weak sunlight creeps over the fence and the crow, 30 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L, L=L + 30, kind="light"))
    beat(sid, 117, L, "light", "lightstart", "the first weak sunlight starts to creep onto the fence and the crow (30 f)", "beat", ch="sun")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c)])}, light=light, loops=[loop("light", "glitter", f0, f1, 0.1, 47, why="hoarfrost glitter")])
    note(sid, L, "light", f"QUIET. 'FRO-zen' (S {S(117)}): light `sun` 0 -> 1 in_out {L}-{L + 30}; frost glitter loop; the crow still")
    need(sid, "crow tiny_high_frozen static; st['light']['sun'] 0-1, ['glitter'] +-0.1")

def s32():
    sid = "32"; f0, f1 = fr(sid)
    c = st("dead_topdown", "crow", "lying on its side, eyes closed; NOTHING moves on the body")
    shot(sid, camera=cam(sid, "pull"), actors={"crow": A(f0, [hold(f0, c)])}, loops=snow(f0, f1, (("sparse", 160),)))
    note(sid, f0, "all", f"THE DEATH is this cut on 'fell' (word start {f0}; the vowel is {S(120)}): a new drawing, never a bend. Nothing on the body moves; a few flakes drift (one sparse layer); camera pull {CAMS[sid]['z0']} -> {CAMS[sid]['z1']}")
    USED.add(120)
    need(sid, "crow dead_topdown static (no loop); bg snow_sparse")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = B(126)
    c = st("dead_ground_34", "crow", "lying, from snow level; nothing moves")
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c, flake=0.0)] + chan(sid, "crow", "flake", f0, L, 0.0, 1.0, "out_cubic", "one snowflake drifts down and settles on the folded wing"))})
    beat(sid, 126, L, "crow", "chan", "a snowflake settles on the folded wing", "beat", ch="flake", v=1.0)
    note(sid, f0, "crow", f"QUIET. One flake drifts down from the cut and settles on the wing on {L} ('DID-n't' S {S(126)}; out_cubic, it is a falling flake already in the air); nothing else moves. Director locked: slow push for the drift rule")
    need(sid, "crow dead_ground_34 static, reads flake 0-1 (top of frame -> on the wing)")

def s34():
    sid = "34"; f0, f1 = fr(sid); L0 = s_(131)
    c = st("dead_head_wing_top", "crow", "dead head and wing tip, top-down")
    s0, s1_ = st("under_mound", "stone", "under a small snow mound"), st("revealed_clean", "stone", "clean (the mound blown off: dissolve by blend)")
    stone = [hold(f0, s0, grains=0.0)] + ease_to(sid, "stone", L0 + 20, s0, s1_, n=20, why="the wind brushes the snow off (20 f)", kind="dissolve") + chan(sid, "stone", "grains", L0, L0 + 40, 0.0, 1.0, "out_cubic", "snow grains drift away")
    beat(sid, 131, L0 + 20, "stone", "ease", "a breath of wind brushes the snow off the stone (starts on 'never', clean by 'touched')", "free", target=s1_)
    shot(sid, camera=cam(sid), actors={"crow": A(f0, [hold(f0, c)]), "stone": A(f0, stone)})
    note(sid, L0, "stone", f"QUIET. The wind starts on 'NEV-er' (S {S(131)}) and the stone is clean on {L0 + 20} (just before 'touched' {WORDS[132]['f0']}): dissolve {L0}-{L0 + 20} in_out; grains drift {L0}-{L0 + 40}; then hold")
    need(sid, "crow dead_head_wing_top static; stone under_mound -> revealed_clean (cross-fade by blend), grains 0-1")

def s35():
    sid = "35"; f0, f1 = fr(sid)
    p = st("grooves_empty", "post", "the empty post cap with the worn grooves, door beyond")
    c = st("dead_eye_corner", "crow", "LEAD 2026-12-10: the crow's closed eye at the lower left (from 34's drawing), so the shot has a face; never moves")
    shot(sid, camera=cam(sid), actors={"post": A(f0, [hold(f0, p)]), "crow": A(f0, [hold(f0, c)])}, loops=[loop("light", "glitter", f0, f1, 0.1, 53, why="frost sparkle")])
    note(sid, f0, "all", f"QUIET. Only the push {CAMS[sid]['z0']} -> {CAMS[sid]['z1']} and the frost sparkle; the crow's closed eye at the lower left (actor `crow`, drawing dead_eye_corner, ADD) never moves")
    need(sid, "post grooves_empty static; NEW actor crow = dead_eye_corner (closed eye, lower left, from 34's drawing; not in the shot list: read it from st['actors'].get('crow')); light glitter")

# ====================================================================== THE LESSON 36-47 (quiet)
def s36():
    sid = "36"; f0, f1 = fr(sid); Lt = B(138); Ls = B(140)
    a, b = st("table_hunch_34R", "holder", "hunched at the table staring at the stone"), st("turn_stone", "holder", "rolling the stone over with one ball hand (eased 16 f: lerp the hand by blend)")
    s0 = st("on_table", "stone", "`roll` 0-1 = turned over with the hand")
    hol = [hold(f0, a)] + ease_to(sid, "holder", Ls, a, b, n=16, why="'rumi-NA-tion': he rolls the stone over")
    stone = [hold(f0, s0, roll=0.0)] + chan(sid, "stone", "roll", Ls - 14, Ls, 0.0, 1.0, "in_out_cubic", "turned with the hand")
    beat(sid, 138, Lt, "tag_nolen", "overlay", "source tag slides in", "beat")
    beat(sid, 140, Ls, "holder", "ease", "he rolls the stone over with one ball hand (16 f)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol, blinks=[f0 + 60]), "stone": A(f0, stone)}, overlays=[tag_in(sid, "tag_nolen", Lt)],
         loops=[breath("holder", f0, Ls - 18, 2.5, 135), breath("holder", Ls + 4, f1, 2.5, 135)])
    note(sid, f0, "holder", f"QUIET. Breath 2.5 px / 135 f; one blink {f0 + 60}")
    note(sid, Lt - 10, "tag_nolen", f"'CALL' (S {S(138)}): tag slides in {Lt - 10}-{Lt}")
    note(sid, Ls - 16, "holder + stone", f"'rumi-NA-tion' (S {S(140)}): the stone turn {Ls - 16}-{Ls} (eased), stone roll {Ls - 14}-{Ls}")
    need(sid, "holder table_hunch_34R -> turn_stone (eased), dy, blink; stone on_table roll 0-1; tag_nolen slide")

def s37():
    sid = "37"; f0, f1 = fr(sid); L = B(143)
    h = st("ots_rear34R_window", "holder", "over his shoulder at the window (breathing only)")
    a, b = st("throw_follow_grey", "replay", "grey replay in the glass, follow-through"), st("throw_cycle", "replay", "the replay looping: `cyc` saw = wind-up / throw, on threes")
    rep = [hold(f0, a)] + ease_to(sid, "replay", L, a, b, n=8, why="'SAME': the replay snaps back and throws again")
    beat(sid, 143, L, "replay", "ease", "the replay snaps back to the wind-up and throws again (cycle)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"holder": A(f0, [hold(f0, h)]), "replay": A(f0, rep)}, overlays=[tag_carry(sid, "tag_nolen")],
         loops=[breath("holder", f0, f1, 2.5, 135), saw("actor:replay", "cyc", L, f1, 6, "2 drawings on threes")])
    note(sid, L - 8, "replay", f"QUIET. 'SAME' (S {S(143)}): the grey replay eases to the loop {L - 8}-{L}, then cycles (2 drawings on threes) to the cut")
    need(sid, "holder ots_rear34R_window (dy); replay throw_follow_grey -> throw_cycle (cyc saw: drawing = floor(cyc*2)); tag_nolen static")

def s38():
    sid = "38"; f0, f1 = fr(sid)
    h = st("close_34L_tracking", "holder", "close, eyes following the light band: `pupil` 0-1 = left to right")
    ph = 2 * math.pi * (f0 - (3728 - 72)) / 36
    shot(sid, camera=cam(sid, "pull"), actors={"holder": A(f0, [hold(f0, h)], blinks=[f1 - 20])}, overlays=[tag_carry(sid, "tag_nolen")],
         loops=[loop("light", "band", f0, f1, 1.0, 36, kind="saw", phase=ph, why="the grey light band crosses every 36 f; a crossing starts on 3728"),
                loop("actor:holder", "pupil", f0, f1, 1.0, 36, kind="saw", phase=ph - 2 * math.pi * 3 / 36, why="his eyes follow the band 3 f behind"),
                breath("holder", f0, f1, 2.0, 135)])
    USED.add(146)
    note(sid, f0, "light + holder", f"QUIET. light `band` saw 0-1 every 36 f (crossings start 3692, 3728, 3764); `pupil` the same 3 f later; one blink {f1 - 20}")
    need(sid, "holder close_34L_tracking reads pupil (saw 0-1), dy, blink; st['light']['band'] (saw 0-1 = the band's position across his face)")

def s39():
    sid = "39"; f0, f1 = fr(sid); Lt = f0 + 15 + 10
    h = st("soft_behind_34", "holder", "soft behind")
    s0 = st("dusty_sill", "stone", "the dusty stone on the sill + cobweb (`wind` = cobweb sway)")
    beat(sid, 149, Lt, "tag_witvliet", "overlay", "source tag slides in (starts cut + 15: 'wound' is in the first 15 f)", "free")
    shot(sid, camera=cam(sid), actors={"holder": A(f0, [hold(f0, h)], blinks=[f0 + 50]), "stone": A(f0, [hold(f0, s0)])}, overlays=[tag_in(sid, "tag_witvliet", Lt)],
         loops=[breath("holder", f0, f1, 2.0, 135), loop("actor:stone", "wind", f0, f1, 1.0, 70, why="cobweb sway 1 px")])
    note(sid, Lt - 10, "tag_witvliet", f"QUIET. 'WOUND' (S {S(149)}) is inside the first 15 f: the tag starts at {Lt - 10} (cut + 15) and arrives {Lt}; cobweb sway; one blink {f0 + 50}")
    need(sid, "holder soft_behind_34 (dy, blink); stone dusty_sill (wind = cobweb sway px); tag_witvliet slide")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = G(156); Lfl = L - 2
    a, b = st("eyes_ecu_34L", "holder", "ECU eyes"), st("eyes_flinch_flare", "holder", "brows knit, eyes squeezed (eased 8 f)")
    hol = [hold(f0, a)] + ease_to(sid, "holder", L, a, b, n=8, why="the flinch (reaction to the flare)")
    light = [dict(f=f0, flare=0.0), dict(f=Lfl - 10, flare=0.0), dict(f=Lfl, ease="in_out_cubic", flare=1.0, why="the replay in his eyes flares warm and bright (10 f)")]
    MOVES.append(dict(sid=sid, actor="light", ch="flare", start=Lfl - 10, L=Lfl, kind="light"))
    beat(sid, 156, Lfl, "light", "light", "the replay in his eyes flares warm and bright", "beat", ch="flare", v=1.0)
    beat(sid, 156, L - 8, "holder", "reactstart", "he flinches (brows knit, eyes squeeze), starting 4 f into the flare", "react", target=b, act=Lfl - 10)
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol)}, light=light, overlays=[tag_carry(sid, "tag_witvliet")], loops=[breath("holder", f0, f1, 1.5, 135)])
    note(sid, Lfl - 10, "light + holder", f"QUIET. 'BRAND' (S {S(156)}): flare 0 -> 1 {Lfl - 10}-{Lfl}; the flinch {L - 8}-{L} (eased, no overshoot)")
    need(sid, "holder eyes_ecu_34L -> eyes_flinch_flare (eased), dy 1.5; st['light']['flare'] 0-1; tag_witvliet static")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = B(159)
    h = st("table_hunch_through_glass", "holder", "pixel-identical (no breath)")
    light = [dict(f=f0, days=0.0), dict(f=L, days=0.0), dict(f=L + 40, ease="in_out_cubic", days=2.0, why="day, night, day: 2 cycles in 40 f")]
    MOVES.append(dict(sid=sid, actor="light", ch="days", start=L, L=L + 40, kind="light"))
    beat(sid, 159, L, "light", "lightstart", "the light swings day, night, day (2 cycles in 40 f)", "beat", ch="days")
    shot(sid, camera=cam(sid), actors={"holder": A(f0, [hold(f0, h)])}, light=light, overlays=[tag_carry(sid, "tag_witvliet")])
    note(sid, L, "light", f"QUIET. TIME-LAPSE (rhyme of 15): 'DAY' (S {S(159)}): light `days` 0 -> 2 in_out {L}-{L + 40}; the holder pixel-identical. Director locked: slow push for the drift rule")
    need(sid, "holder table_hunch_through_glass static; st['light']['days'] (frac = time of day); tag_witvliet static")

def s42():
    sid = "42"; f0, f1 = fr(sid)
    h = st("hand_over_stone", "holder", "ball hand pressed over the stone, face beyond")
    shot(sid, camera=cam(sid), actors={"holder": A(f0, [hold(f0, h)], blinks=[f0 + 40])}, loops=[breath("holder", f0, f1, 2.0, 120)])
    note(sid, f0, "holder", f"QUIET. No beat: the hand presses 2 px on a slow breath; one blink {f0 + 40} (face beyond)")
    need(sid, "holder hand_over_stone (dy 2 px: the hand and shoulders), blink")

def s43():
    sid = "43"; f0, f1 = fr(sid); L = B(168)
    a, b = st("asleep_34_pillow", "boy", "asleep, smiling"), st("sleep_turn", "boy", "turned over, quilt pulled up (eased 12 f)")
    boy = [hold(f0, a)] + ease_to(sid, "boy", L, a, b, n=12, why="'HURT': turns over in his sleep")
    beat(sid, 168, L, "boy", "ease", "he turns over in his sleep, smiling, pulling the quilt up", "beat", target=b)
    shot(sid, camera=cam(sid, "pull"), actors={"boy": A(f0, boy)}, loops=[breath("boy", f0, L - 14, 3.0, 135), breath("boy", L + 4, f1, 3.0, 135)])
    note(sid, L - 12, "boy", f"QUIET. 'HURT' (S {S(168)}): the turn {L - 12}-{L} (eased, no overshoot); breathing 3 px / 135 f either side")
    need(sid, "boy asleep_34_pillow -> sleep_turn (eased), dy")

def s44():
    sid = "44"; f0, f1 = fr(sid); L = B(172)
    a, b = st("table_window", "family", "the family at the table in the warm window"), st("laugh_lean", "family", "all three lean back laughing (eased 12 f)")
    fam = [hold(f0, a)] + ease_to(sid, "family", L, a, b, n=12, why="'WARM': they laugh")
    beat(sid, 172, L, "family", "ease", "the family laughs (lean-back laugh drawing)", "beat", target=b)
    shot(sid, camera=cam(sid), actors={"family": A(f0, fam, mouth=[[f0, None]] + laugh_mouth(L - 6, f1))},
         loops=[breath("family", f0, L - 14, 1.5, 120), loop("actor:family", "bob", L, f1, 1.5, 16, why="laugh bob 1.5 px"), loop("light", "window", f0, f1, 0.03, 41, why="window flicker")])
    note(sid, L - 12, "family", f"QUIET. 'WARM' (S {S(172)}): laugh_lean {L - 12}-{L} (eased); laugh mouths open/mid every 8 f from {L - 6}; laugh bob 1.5 px / 16 f")
    need(sid, "family table_window -> laugh_lean (eased), mouth 'laugh_open'/'laugh_mid', bob, dy; light window flicker")

def s45():
    sid = "45"; f0, f1 = fr(sid)
    b = st("table_cocoa_laugh", "boy", "laughing with cocoa"); fm = st("laugh_behind", "family", "mum and dad laughing behind")
    shot(sid, camera=cam(sid, "push", cx_to=SHOT[sid]["camera"]["about"][0] - 30),
         actors={"boy": A(f0, [hold(f0, b)], mouth=laugh_mouth(f0, f1, every=8)), "family": A(f0, [hold(f0, fm)], mouth=laugh_mouth(f0 + 4, f1, every=8))},
         loops=[loop("actor:boy", "bob", f0, f1, 1.5, 16, why="laugh bob on twos-ish 1.5 px"), loop("actor:family", "bob", f0, f1, 1.0, 18, phase=1.3, why="laugh bob 1 px")])
    note(sid, f0, "all", "QUIET. No beat: laugh loops, small (boy bob 1.5 px / 16 f, family 1 px / 18 f); laugh mouths every 8 f, the family 4 f behind the boy")
    need(sid, "boy table_cocoa_laugh (mouth, bob); family laugh_behind (mouth, bob)")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = B(181)
    h = st("fence_crow_hunch", "holder", "on the fence post in the crow's hunch, frosted; `fog` 0-1 = breath cloud, `snow` 0-1 = snow on the shoulders")
    hol = [hold(f0, h, fog=0.0)] + chan(sid, "holder", "snowfall", L - 20, L, 0.0, 1.0, "in_out_cubic", "snow settles on his shoulders (20 f)")
    for fo in (f0 + 16, L - 10, L + 80):
        if fo + 40 < f1: hol += [K(fo, fog=0.0), K(fo + 12, ease="out_cubic", fog=1.0), K(fo + 40, ease="in_cubic", fog=0.0)]
    beat(sid, 181, L, "holder", "chan", "his breath fogs and snow settles on his shoulders; he does not move", "beat", ch="snowfall", v=1.0)
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol, blinks=[f0 + 46])}, loops=[breath("holder", f0, f1, 2.0, 135)] + snow(f0, f1))
    note(sid, f0, "holder", f"QUIET. Breath fog clouds at {f0 + 16}, {L - 10} (12 f up, 28 f fading); snow settles on the shoulders {L - 20}-{L} ('FENCE' S {S(181)}); one blink {f0 + 46}")
    need(sid, "holder fence_crow_hunch reads fog 0-1, snowfall 0-1 (shoulder snow), dy, blink; bg snow")

def s47():
    sid = "47"; f0, f1 = fr(sid); Lf = f0 + 16
    h = st("fence_close_frost", "holder", "close, frosted, the window reflected in the eye")
    hol = [hold(f0, h, fog=0.0), K(Lf, fog=0.0), K(Lf + 12, ease="out_cubic", fog=1.0), K(Lf + 40, ease="in_cubic", fog=0.0)]
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol)}, loops=[breath("holder", f0, f1, 1.5, 135)] + snow(f0, f1, (("near", 70),)))
    note(sid, Lf, "holder", f"QUIET. One breath fog {Lf}-{Lf + 40} (over 'is YOU'); nothing else; no blink")
    need(sid, "holder fence_close_frost reads fog 0-1, dy")

# ====================================================================== PAYOFF 48-49
def s48():
    sid = "48"; f0, f1 = fr(sid); Lb = B(186); L = G(188)
    a, b = st("cafe_34L_relaxed", "holder", "laughing a little"), st("human_lockon", "holder", "HUMAN LOCK-ON: the crow's tilt, one eye wide; shoulders (`crest`) up to the ears over 4 f")
    fr_ = st("laugh_overlap", "friends", "three friends laughing (keep laughing)")
    b0, b1 = st("still", "bell", ""), st("swing", "bell", "mid-swing: `cyc` saw = 3 swing drawings on twos")
    hol = [hold(f0, a)] + lockon(sid, "holder", L, a, b, "'FRIEND': the PAYOFF lock-on (the crow's recipe exactly)")
    bell = [hold(f0, b0)] + swap(sid, "bell", Lb, b0, b1, over=0.0, why="the door opens a crack, the bell swings")
    beat(sid, 186, Lb, "bell", "swap", "the door opens a crack and the bell swings (3 drawings on twos)", "beat", target=b1)
    beat(sid, 188, L, "holder", "swap", "PAYOFF: his head snaps to the crow's lock-on; shoulders rise over 4 f", "gag", target=b, gag="G12")
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol, mouth=[[f0, "laugh_mid"], [f0 + 8, "laugh_open"], [f0 + 16, "laugh_mid"], [L - 1, None]]),
                                        "friends": A(f0, [hold(f0, fr_)], mouth=laugh_mouth(f0, f1, every=8)), "bell": A(f0, bell)},
         loops=[breath("holder", f0, L - 8, 2.0, 120), loop("actor:friends", "bob", f0, f1, 1.5, 16, why="laugh bob"), saw("actor:bell", "cyc", Lb, Lb + 36, 6, "swing on twos, then hangs")])
    note(sid, Lb, "bell", f"'TO' (S {S(186)}): the bell swings from {Lb} (3 drawings on twos to {Lb + 36})")
    note(sid, L, "holder", f"'FRIEND' (S {S(188)}): human_lockon on {L} (2 f swap, blend 1.06 -> 1, shoulders `crest` {L}-{L + 4}); his laugh mouth shuts on {L - 1}; no reset, held across the cut into 49. EXCEPTION: the snap starts {f1 - L + 1} f before the cut (inside the last 24 f): the payoff is on the word and the pose carries over the cut")
    need(sid, "holder cafe_34L_relaxed -> human_lockon (crest = shoulders 0-1.08), mouth; friends laugh_overlap (mouth, bob); bell still -> swing (cyc)")

def s49():
    sid = "49"; f0, f1 = fr(sid); Ln = G(192); Lh = Ln + 3
    a, b = st("human_lockon_close", "holder", "close lock-on, one eye on the door"), st("lockon_narrow", "holder", "the narrowed eye narrowed a little more (eased 6 f)")
    f_a, f_b = st("soft_laugh", "friends", "laughing soft behind"), st("nudge", "friends", "a friend nudges his arm, laughing")
    hol = [hold(f0, a, crest=1.0)] + ease_to(sid, "holder", Lh + 6, a, b, n=6, why="the eye narrows a little more (reaction)", kind="react")
    fri = [hold(f0, f_a)] + swap(sid, "friends", Ln, f_a, f_b, over=0.04, why="'LET': the nudge")
    beat(sid, 192, Ln, "friends", "swap", "a friend nudges his arm, laughing", "gag", target=f_b, gag="G12")
    beat(sid, 192, Lh, "holder", "reactstart", "he does not move; only the narrowed eye narrows a little more (starts 3 f after the nudge)", "react", target=b, act=Ln)
    shot(sid, camera=cam(sid), actors={"holder": A(f0, hol), "friends": A(f0, fri, mouth=laugh_mouth(f0, f1, every=8))},
         loops=[breath("holder", Lh + 10, f1, 2.0, 60 * 2), loop("actor:friends", "bob", f0, f1, 1.0, 18, why="laugh bob, soft")])
    note(sid, f0, "holder", f"opens on the held lock-on (crest 1); no reset to the card; one slow breath from {Lh + 10}")
    note(sid, Ln, "friends + holder", f"'LET' (S {S(192)}): the nudge on {Ln} (settle 6 f); his eye narrows {Lh}-{Lh + 6} (eased); then held {f1 - Lh - 6} f to the card")
    need(sid, "holder human_lockon_close -> lockon_narrow (eased), crest 1, dy; friends soft_laugh -> nudge (mouth, bob)")

FUNCS = [globals()["s%d" % k] for k in range(1, 50)]
for fn in FUNCS: fn()

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-10",
            rules="every change keyed drawing -> drawing_b with blend 0 -> 1 (blend >= .5 = drawing B on screen); swaps 2 f with .5 on the landing frame and a "
                  "blend settle 1.04-1.06 -> 1 over 6 f; eased moves in_out 8-20 f where the notes say 'eased' (lerp by blend); the lock-on = 2 f swap + crest 0 -> 1.08 -> 1 "
                  "(4 f + 6 f) + dead still; jokes S+1 on the stressed vowel, other beats S-1; quiet zone 2402-4611 no overshoot / wind-up / gag; linear camera drift "
                  ">= 0.5 px a frame on every shot; breath 2-3 px / 120-150 f; blinks 3 f; no size keys, no shake, hard cuts; end = the standard end card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
exec(open(os.path.join(HERE, "check_full.py"), encoding="utf-8").read())
