"""Choreographer: genius_habits FULL video (shotlist_full.json full-v1, 42 story shots + end card, frames 0-4382, end card from 4233), 2026-12-09.
Writes ../../beats_full.json, the Choreographer section of ../../motion_notes.md, work/choreo/selfcheck_full.json; checks every landing through
build/timeline.py and evaluates the timeline on every frame 0-4382.

Started from video/crab_pulls/work/choreo/make_beats_full.py (CHOREOGRAPHER.md 23). Method for THIS video (lead's brief, 2026-12-09):
  * SMALL changes (arms, paws, heads, eyes, faces, a prop in the hand, a light) are EASED IN-BETWEENS of named states: keys drawing = A,
    drawing_b = B, blend 0 -> 1 (in_out_cubic 8-14 f; eye slides 4-12 f; paw strikes 6 f in_cubic; lights 3-6 f), a wind-up (blend dips to
    -0.06/-0.08 over 6 f) on the bigger gestures and a settle (snap on blend, +0.03..0.06, 8 f). The Artist draws lerp(A, B, blend) of the
    state's PARAMETERS so the in-between follows the rig's arcs; blend runs about -0.08..1.06 (extrapolate, do not clamp).
  * BIG changes are the Director's cuts to new drawings (3, 11, 20, 27, 39 ...); no key here bends a figure across one.
  * Every actor is on ONES (smooth); drawing cycles (walk, scrub, chatter, scribble, writing) hold each drawing 3-8 f; mouths on a 2-frame grid.
  * Landing: gags L = S + 1 (shown S .. S + 3) where S = the onset of the STRESSED VOWEL (read by hand on the voice, table OV; the Director's
    frames were word start + 1); other beats L = S - 1 (S - 3 .. S + 1); reactions 2-4 f after the act.
  * Minor gags (the meme plan's 'a'/'b' gags: G6a G8b G12b G15b G19b G20b G21b G25a G25b) are subtle: no wind-up, overshoot <= 0.03, and at
    least 24 f from any main gag landing (checked).
  * No size pops on figures (no sx/sy/scale keys on actors), no camera shake, hard cuts only. Clones (26) appear by an alpha fade + a 14 px rise,
    not the Director's 110 % pop (lead rule: no size pops).
  * Mouths (4, 5, 6 talking to himself; 39-41 the address to the lens) from the voice: shut under -30 dB, else the vowel's shape, 2-frame grid.
  * Camera: soft in_out_cubic drift on every shot (keys outside the shot), locked in 9 and 22, explicit moves 12 (tilt), 16 (push into the ear),
    17 (pull out, then rest), 42 (push that stops before the blink: dead still to the card).
  * Quiet shots 28, 29, 37, 38: no wind-up, no overshoot, 12 f moves, slow blinks.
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
END = 4233; TOTAL = 4383

# ---------------------------------------------------------------- stress: onset of the stressed vowel (frames), read on two bands of the voice
# (150-900 Hz voicing and 4-9 kHz hiss, lo60.npy / hi60.npy, plus syllables.json). "check" = the Editor flagged the word (check: true).
OV = {
    3: (61, "HAB-its: h breath 52-60, a 61 (word start 47 is the end of 'weird')"),
    4: (88, "THAT: th 79-86, a 88"),
    8: (153, "SE-cretly: s hiss 146-152, e 153"),
    10: (189, "GE-nius: dzh 188, e 189 (the cut 188 is the gag)"),
    12: (273, "FIVE: f hiss 265-272, ai 273"),
    16: (363, "your-SELF: s hiss 356-362, e 363"),
    20: (465, "STRANGE: s 456-460, t 463-464, ei 465"),
    23: (548, "SHOW: sh 540-547, o 548"),
    24: (569, "TALK-ing: t burst 566, a 569"),
    30: (674, "FO-cus: f 664-673, o 674"),
    34: (752, "FAST-er: f 744-751, a 752"),
    39: (873, "THINK-ing: th 867-872, i 873"),
    41: (919, "STE-reo: s 906-914, t 918, e 919-920"),
    43: (998, "FOUR: f 989-997, o 998"),
    48: (1099, "MESS: m 1093-1098 (nasal), e 1099"),
    52: (1204, "CHAIR: ch 1196-1203, ai 1204"),
    53: (1243, "PA-pers: p 1237, a 1243"),
    54: (1273, "EV-erywhere: 's' of papers 1262-1264, gap, e 1273 (the loudest nucleus is 'where' 1295)"),
    57: (1377, "FOUND: f 1371-1376, ou 1377"),
    60: (1428, "MES-sy: hedge: m and e run together 1423-1431 at one level; s hiss from 1432. Frame check"),
    66: (1535, "cre-A-tive: hedge: k 1525, r, ee 1532, the 'ay' glides 1532-1542, t 1543. Frame check"),
    70: (1688, "i-DE-as: ai 1683, d 1687, ee 1688"),
    73: (1809, "THREE: th 1800-1808, ee 1809"),
    77: (1877, "LATE: l 1875-1876, ei 1877"),
    80: (1986, "a-SLEEP (check word): a 1970, s 1974-1984, l 1985, ee 1986"),
    82: (2031, "BRAIN: b 2029, r, ei 2031"),
    83: (2063, "FI-nally: f 2050-2062, ai 2063"),
    87: (2164, "HAS (check word): h 2160-2163, a 2164"),
    89: (2191, "NIGHT: t of 'linked' 2185-2187, n 2188-2190, ai 2191"),
    93: (2274, "SCORES: s 2262-2268, k 2272, o 2274"),
    95: (2310, "in-TEL-ligence: t burst 2306, e 2310"),
    96: (2339, "TESTS: 's' of -gence 2330-2334, t 2337, e 2339"),
    98: (2414, "TWO: t burst + aspiration 2408-2413, oo 2414"),
    101: (2511, "EV-erything: e 2511"),
    103: (2603, "TEXT: t 2599-2602, e 2603"),
    108: (2686, "TEN ('10'): t burst 2677, long aspiration, e 2686"),
    110: (2714, "EN-dings: e 2714"),
    112: (2786, "ex-HAUST-ing: e 2769, gz 2775-2784, aw 2786"),
    121: (2950, "MISS: hedge: m 2946-2949 (weak), i 2950"),
    124: (3034, "ONE: w glide, o 3034"),
    128: (3137, "a-LONE: a 3126, l, o 3137"),
    130: (3232, "DRAIN: 's' of parties 3223, d 3229, r, ei 3232"),
    134: (3331, "CHAR-ges: hedge: ch 3323-3329, a 3330-3332. Frame check"),
    135: (3356, "YOU (check word): z of 'charges' 3350-3354, y 3355, u 3356"),
    138: (3425, "STUD-y: s 3415-3421, t 3424, u 3425"),
    141: (3476, "SMART-er: s 3465-3473, m 3474, a 3476"),
    145: (3553, "HAP-pier: h 3542-3552, a 3553"),
    147: (3597, "FEW-er: f 3585-3596, ew 3597"),
    149: (3637, "a-ROUND: a 3626, r, ou 3637"),
    158: (3817, "SI-lence: s 3811-3816, ai 3817"),
    161: (3912, "MAN-y (check word): m 3909-3911, e 3912"),
    171: (4027, "COM-ments: k 4024-4026, o 4027"),
    177: (4124, "FRIEND: f 4119-4123, r, e 4124"),
    181: (4189, "FIVE: f 4180-4188, ai 4189"),
}
def S(i): return OV[i][0]
USED = set()
def s_(i): USED.add(i); return S(i)
def G(i): return s_(i) + 1          # a gag lands 1 f after the stressed vowel (shown S .. S+3)
def B(i): return s_(i) - 1          # any other beat lands 0..3 early

# ---------------------------------------------------------------- named states (drawings): id -> (shot, actor/part, what, ADD?)
STATES = {}
CUR = {"sid": None}
DIRECTOR_IDS = set()
for s in SLJ["shots"]:
    for a in s.get("actors", []) or []: DIRECTOR_IDS.add(a.get("drawing"))
    for b in s.get("beats", []) or []:
        for x in b.get("set", []) or []: DIRECTOR_IDS.add(x.get("drawing"))
def st(i, what, who=""):
    STATES.setdefault(i, dict(shot=CUR["sid"], who=who, what=what, add=i not in DIRECTOR_IDS)); return i

SM = ["x", "y", "dx", "dy", "alpha", "scale", "rot_add", "blend", "lids", "curtain", "slide", "fly", "fall1", "fall2", "fall3", "charge",
      "win_a", "win_b", "win_c", "glint", "eyes_on", "buzz", "sweat", "rays"] + ["c%d" % k for k in range(1, 11)]
def A(f0, keys, blinks=(), on=1, mouth=None, follow=None):
    a = dict(on=on, on_from=f0, smooth=list(SM), keys=sorted(keys, key=lambda k: k["f"]))
    if blinks: a["blinks"] = [dict(f=b, frames=3, half=False) for b in blinks]
    if mouth: a["mouth"] = mouth
    if follow: a["follow"] = follow
    return a
def K(f, ease=None, why=None, snap=None, **ch):
    d = dict(f=int(f))
    for k, v in ch.items(): d[k.replace("__", ".")] = v
    if ease: d["ease"] = ease
    if snap: d["snap"] = snap
    if why: d["why"] = why
    return d
def P(part, **ch):
    pre = (part + ".") if part else ""
    return {pre + k: v for k, v in ch.items()}
def hold(f, a, part=None, **extra):
    d = dict(f=int(f)); d.update(P(part, drawing=a, drawing_b=a, blend=0.0)); d.update(extra); return d

TWEENS, BEATS, MOVES = [], [], []
def tw(sid, actor, L, a, b, n=10, part=None, wind=0.0, wn=6, over=0.05, sn=8, ease="in_out_cubic", why="", kind="pose"):
    """SMALL change: eased in-between a -> b arriving on L (blend 1), optional wind-up (blend dips to -wind over wn f) and settle (snap on blend)."""
    s = L - n; ks = []
    if wind:
        ks.append(K(s - wn, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
        ks.append(K(s, ease="in_out_cubic", **P(part, blend=-float(wind))))
    else:
        ks.append(K(s, ease="step", **P(part, drawing=a, drawing_b=b, blend=0.0)))
    ks.append(K(L, ease=ease, why=why or None, **P(part, blend=round(1.0 + over, 4))))
    if over: ks.append(K(L + sn, ease="in_out_cubic", **P(part, blend=1.0)))      # settle: eases back from the overshoot (no one-frame kick)
    TWEENS.append(dict(sid=sid, actor=actor, part=part, a=a, b=b, start=s - (wn if wind else 0), L=L, n=n, wind=wind, over=over, kind=kind))
    return ks
def chan(sid, actor, ch, f0, f1, v0, v1, ease="in_out_cubic", why="", kind="move", over=0.0, sn=8):
    """a smooth channel move v0 -> v1 from f0 to f1 (props, lights, slides)"""
    k = K(f1, ease=ease, why=why or None, **{ch: float(v1)})
    if over: k["snap"] = dict(by={ch: over}, frames=sn)
    MOVES.append(dict(sid=sid, actor=actor, ch=ch, start=f0, L=f1, kind=kind))
    return [K(f0, **{ch: float(v0)}), k]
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
    d = dict(target=t, channel=ch, kind=kind, amp=amp, period=period, f0=int(f0), f1=int(f1), why=why)
    if phase: d["phase"] = phase
    if decay: d["decay"] = decay
    return d
def zloop(t, ch, f0, f1, amp, period, **kw):
    """a sine loop that ends on a zero crossing at or before f1"""
    n = int((f1 - f0) // (period / 2)); return loop(t, ch, f0, f0 + int(round(n * period / 2)), amp, period, **kw)
def breath(aid, f0, f1, amp=3.0, period=120, phase=0.0):
    return loop("actor:" + aid, "dy", f0, f1, amp, period, phase=phase, why="breath (smooth px)")

STATIC = dict(kind="static")
def FADE(n=10): return dict(kind="fade", frames=n, ease="out_cubic")
def FOUT(n=8): return dict(kind="fade", frames=n, ease="in_cubic")
def SLIDE(n=10, frm="left"): return {"kind": "slide", "frames": n, "overshoot": 0.0, "from": frm, "ease": "out_cubic"}
def GROW(n=10): return {"kind": "popin", "frames": n, "ease": "out_cubic"}
def ov(oid, f, typ, text="", kind=STATIC, **kw):
    """f = the frame the entrance ARRIVES (p = 1); static: on from f"""
    n = kind.get("frames", 0); start = f if kind.get("kind") == "static" else f - n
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
def tag_in(sid, oid, L):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, L, "source_tag", o["text"], kind=SLIDE(10))
def tag_carry(sid, oid):
    o = next(x for x in SHOT[sid]["overlays"] if x["id"] == oid); return ov(oid, SHOT[sid]["f0"], "source_tag", o["text"], kind=STATIC)

# ---------------------------------------------------------------- mouths from the voice
def vowel_shape(g):
    if "a" in g and not g.startswith("ea"): return "open"
    if "o" in g or "u" in g: return "o"
    return "talk"
def words_in(f0, f1): return [i for i, w in sorted(WORDS.items()) if w["f0"] < f1 and w["f1"] > f0]
def mouth_track(words, f_beg, f_end, grid0):
    per = {}
    for i in words:
        w = WORDS[i]; sy = SYL[i]; txt = re.sub(r"[^a-z]", "", w["w"].lower()) or "a"
        groups = re.findall(r"[aeiouy]+", txt) or ["a"]
        ons = [float(o) for o in sy["onsets"]]; ons = [o for o in ons if o < w["f1"]] or [w["f0"]]
        shapes = [vowel_shape(groups[min(k, len(groups) - 1)]) for k in range(len(ons))]
        if len(groups) == 1: shapes = [vowel_shape(groups[0])] * len(ons)
        for k, o in enumerate(ons):
            a = int(round(o)) - 2; b = int(round(ons[k + 1])) - 2 if k + 1 < len(ons) else w["f1"]
            for f in range(max(a, w["f0"] - 2), b): per[f] = shapes[k]
        if txt[0] in "mbp":
            for f in range(w["f0"] - 2, w["f0"] + 1): per[f] = None
    seq = []
    for f in range(f_beg, f_end):
        loud = DB[f * 4: f * 4 + 4].max() > -30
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
def talk(sid, who, f0, f1):
    ws = words_in(f0, f1); SPOKEN[sid] = dict(who=who, words=ws)
    return mouth_track(ws, f0, f1, f0)

# ====================================================================== HOOK 1-3 (A)
def s1():
    sid = "1"; f0, f1 = fr(sid); L1 = G(3); L2 = G(4)
    H = st("facedown_desk_34L", "hero face-down asleep on the maths sheet (desk-height 3/4 front-left)", "hero")
    c1, c2, c3 = (st("pen_push_1", "cat on the desk, square to the lens, paw resting on the pen at the desk edge", "cat"),
                  st("pen_push_2", "same, paw pushed 30 px further (the pen rolled to the lip); eyes unchanged on the lens", "cat"),
                  st("pen_push_3", "same, paw out past the edge (the pen gone over); eyes unchanged", "cat"))
    pen = st("on_edge", "pen lying on the desk edge (reads roll 0-1, tip 0-1, fall 0-1)", "pen")
    cat = [hold(f0, c1)] + tw(sid, "cat", L1, c1, c2, n=10, over=0.04, why="'HAB-its': nudge 1") + tw(sid, "cat", L2, c2, c3, n=8, over=0.04, why="'THAT': nudge 2")
    pk = [K(f0, slide=0.0, rot_add=0.0, fall1=0.0)] + chan(sid, "pen", "slide", L1 - 2, L1 + 8, 0.0, 1.0, "out_cubic", "rolls 30 px to the lip with the paw")
    pk += chan(sid, "pen", "rot_add", L2 - 1, L2 + 6, 0.0, -35.0, "in_cubic", "tips over the edge, 6 f")
    pk += gravity("fall1", L2 + 6, 10, 0.0, 1.0, "falls out of frame bottom-left, t squared, gone by %d" % (L2 + 16))
    beat(sid, 3, L1, "cat", "tween", "paw nudges the pen 1 (eyes never leave the lens)", gag="G1", target=c2)
    beat(sid, 4, L2, "cat", "tween", "nudge 2: the pen tips over and falls out of frame", gag="G1", target=c3)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)]), "cat": A(f0, cat), "pen": A(f0, pk)},
         loops=[breath("hero", f0, f1, 3.0, 120), loop("actor:hero", "drool", f0, f1, 1.0, 120, why="drool line stretch 0-1 (4 px), with the breath")])
    note(sid, f0, "all", "OPEN on the readable pose: asleep hero front right, cat staring down the lens with its paw on the pen; soft push 1.00 -> 1.04 about (520, 720)")
    note(sid, L1 - 10, "cat", f"'HAB-its' (S {S(3)}): paw nudge 1 {L1 - 10}-{L1} (10 f in_out, settle 4 % 8 f); the pen rolls 30 px {L1 - 2}-{L1 + 8} out_cubic. The eyes never move, no blink in this shot")
    note(sid, L2 - 8, "cat + pen", f"'THAT' (S {S(4)}): nudge 2 {L2 - 8}-{L2}; the pen tips {L2 - 1}-{L2 + 6} (rot -35, in_cubic) and falls {L2 + 6}-{L2 + 16} (fall1 0 -> 1, t squared) out of frame bottom-left. Nothing new after; 4 f still before the cut")
    need(sid, "hero facedown_desk_34L + breath dy + drool (0-1); cat pen_push_1/_2/_3 (blend: only the paw and shoulder move); pen on_edge reads slide (0-1 = 30 px to the lip), rot_add (deg, about its tip on the edge), fall1 (0-1 down out of frame, t squared already)")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = G(8)
    H = st("profile_squash_desk", "hero left profile, cheek squashed on the desk, drool (extreme close)", "hero")
    p0 = st("above_frame", "cat foreleg + round paw, drawn at the landing position (on_head); slid up out of frame by dy", "cat_paw")
    p1 = st("on_head", "the paw resting on his head (contact made, pads flat)", "cat_paw")
    paw = [K(f0, drawing=p1, drawing_b=p1, blend=0.0, dy=-420.0, why="the landing drawing, held above the frame")] + chan(sid, "cat_paw", "dy", L - 12, L, -420.0, 0.0, "out_cubic", "'SE-cretly': the paw comes down from the top edge, 12 f")
    hero = [hold(f0, H), K(L, dx=0.0, dy=0.0), K(L + 3, ease="out_cubic", dy=6.0, why="the head dents 6 px under the paw"), K(L + 9, ease="in_out_cubic", dy=0.0, why="springs back 6 f")]
    STATES[p0]["what"] += " (not drawn as its own picture: the paw is placed out of frame by dy)"
    beat(sid, 8, L, "cat_paw", "chan", "the paw lands on his head", gag="G2", ch="dy", v=0.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "cat_paw": A(f0, paw)},
         loops=[loop("actor:hero", "drool", f0, f1, 1.0, 120, why="drool stretch 0-1")])
    note(sid, f0, "all", "OPEN extreme close on the squashed cheek; soft push 1.00 -> 1.03 about (560, 700). No breath on the hero here (the dent must read): the drool stretches on a 2 s loop")
    note(sid, L - 12, "cat_paw", f"'SE-cretly' (S {S(8)}): the paw slides down from above the frame {L - 12}-{L} (dy -420 -> 0, out_cubic: fast in, soft landing)")
    note(sid, L, "hero", f"contact on {L}: the head dents 6 px {L}-{L + 3} (out_cubic) and springs back {L + 3}-{L + 9}; then still to the cut ({f1 - L - 9} f)")
    need(sid, "hero profile_squash_desk reads dy (whole head, about the desk contact) + drool; cat_paw on_head reads dy (px, the paw and foreleg only, from the top edge)")

def s3():
    sid = "3"; f0, f1 = fr(sid)
    H = st("lift_paper_cheek", "hero raised on one elbow, paper stuck to the cheek, eyes half open (low 3/4 right)", "hero")
    C = st("sit_desk_halflids", "cat sitting on the desk, half-lids", "cat")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H), K(f0, lids=0.0)] + slowblink(f0 + 30, 5, 2, 6)), "cat": A(f0, [hold(f0, C)])},
         loops=[loop("actor:hero", "paper.rot", f0, f1, 7.0, 22, decay=1.6, why="the hanging sheet swings (follow-through of the lift), dying out"),
                breath("cat", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "NO BEAT: the cut on 'genius' (S 189, cut 188) is the gag (G3). Readable from frame 1: hero up on the elbow, the sheet stuck to his cheek; soft pull 1.04 -> 1.00")
    note(sid, f0, "hero.paper", "the hanging sheet swings from the cut: paper.rot 7 deg on a 22 f sine dying out (decay 1.6): follow-through of the head lift that happened on the cut")
    note(sid, f0 + 30, "hero", f"one slow blink {f0 + 30}-{f0 + 43} (lids 0 -> 1 in 5 f, held 2, open 6)")
    need(sid, "hero lift_paper_cheek reads lids (0 open .. 1 shut, over the half-open lids) and paper.rot (deg, the hanging part of the sheet about its stuck corner); cat sit_desk_halflids + breath")

# ====================================================================== #5 TALKS TO YOURSELF 4-9 (A)
def s4():
    sid = "4"; f0, f1 = fr(sid); Lb = G(12); Le = G(16)
    walk = [st(x, f"hero right-profile pacing, hand raised lecturing: walk drawing {x[-6:]} (feet on the floor line)", "hero") for x in ("pace_walk_a", "pace_pass_1", "pace_walk_b", "pace_pass_2")]
    STATES[walk[0]]["what"] += " (= pace_lecture_profile, the Director's id)"
    c0, c1 = st("loaf_bed_34", "cat loaf on the bed, 3/4 front, eyes ahead", "cat"), st("loaf_sideeye", "same loaf, only the pupils slid to the hero (head still)", "cat")
    b0, b1 = st("lit_0", "the 5-bulb string, all dark", "bulbs"), st("lit_1", "bulb 1 lit, warm pool on the wall round it", "bulbs")
    hero = [K(f0, drawing=walk, cycle_on=8, dx=0.0), K(f1 - 1, ease="linear", dx=-120.0, why="crosses 120 px to the left over the shot")]
    bulbs = [hold(f0, b0)] + tw(sid, "bulbs", Lb, b0, b1, n=4, over=0.08, ease="in_out_cubic", why="'FIVE': bulb 1 on", kind="light")
    cat = [hold(f0, c0)] + tw(sid, "cat", Le, c0, c1, n=10, over=0.0, why="'your-SELF': the long side-eye")
    beat(sid, 12, Lb, "bulbs", "tween", "BULB 1 on (4 f out_cubic, glow settles 8 %)", gag="bulb", target=b1)
    beat(sid, 16, Le, "cat", "tween", "the cat's eyes slide to him and hold (side-eye)", gag="G4", target=c1)
    shot(sid, camera=cam(sid, chans={"cx": (560.0, 530.0)}), actors={"hero": A(f0, hero, mouth=talk(sid, "hero", f0, f1)), "cat": A(f0, cat), "bulbs": A(f0, bulbs)},
         loops=[loop("actor:hero", "dy", f0, f1, 1.5, 16, why="step bob: down on the contact drawings, up on the passing ones")])
    note(sid, f0, "all", "OPEN mid-stride: walk cycle a/pass/b/pass, 8 f each (a step every 16 f), dx 0 -> -120 linear, 1.5 px step bob; mouth from the voice; soft drift 1.00 -> 1.03 with cx 560 -> 530 (the camera follows the walk)")
    note(sid, Lb - 4, "bulbs", f"'FIVE' (S {S(12)}): bulb 1 lights {Lb - 4}-{Lb} (blend lit_0 -> lit_1 out_cubic), glow overshoots 8 % and settles over 8 f; the wall pool rises with it")
    note(sid, Le - 10, "cat", f"'your-SELF' (S {S(16)}): pupils slide to him {Le - 10}-{Le} (10 f in_out), then DEAD STILL to the cut ({f1 - Le} f): no blink, no breath on the cat")
    need(sid, "hero walk cycle pace_walk_a/pace_pass_1/pace_walk_b/pace_pass_2 (cycle, 8 f each) reads dx, dy + mouth; cat loaf_bed_34 -> loaf_sideeye (blend = pupil slide only); bulbs lit_0 -> lit_1 (blend = bulb 1 glow 0 -> 1, may exceed 1 by 0.08: brighter)")

def s5():
    sid = "5"; f0, f1 = fr(sid); L = G(20)
    H = st("ots_rear34_talking", "hero 3/4 rear over the right shoulder: cheek, ear with pencil, mouth corner talking", "hero")
    br = [st("brushing_a", "neighbour chest-up in his window brushing, brush to the left", "neighbour"), st("brushing_b", "same, brush to the right", "neighbour")]
    fz = st("frozen_stare", "neighbour frozen mid-brush (= brushing_a), only the pupils slid to the hero", "neighbour")
    cu = st("curtain_draw", "neighbour, one hand up holding the curtain edge (reads curtain 0-1: the curtain drawn across him, his hand at its edge)", "neighbour")
    nb = [K(f0, drawing=br, cycle_on=3, curtain=0.0), K(L, ease="step", drawing=br[0], drawing_b=fz, blend=0.0, why="'STRANGE': the scrub stops dead on brushing_a")]
    nb += tw(sid, "neighbour", L + 10, br[0], fz, n=10, over=0.0, why="eyes slide to the hero (10 f) and hold", kind="eyes")
    Lc = L + 20
    nb += tw(sid, "neighbour", Lc + 8, fz, cu, n=8, over=0.0, why="hand up to the curtain edge")
    nb += chan(sid, "neighbour", "curtain", Lc, Lc + 18, 0.0, 1.0, "in_out_cubic", "the curtain slides across him, 18 f, hand leading")
    beat(sid, 20, L, "neighbour", "stop", "the brushing stops dead (the scrub cycle ends on brushing_a)", gag="G5")
    beat(sid, 20, L + 10, "neighbour", "tween", "eyes slide to the hero, hold", target=fz, react=True, anchored=False)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)], mouth=talk(sid, "hero", f0, f1)), "neighbour": A(f0, nb)},
         loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN over his shoulder (mouth corner moving with the voice) onto the neighbour scrubbing: 2 drawings, 3 f each; soft push 1.00 -> 1.04 about (650, 600)")
    note(sid, L, "neighbour", f"'STRANGE' (S {S(20)}): the scrub stops dead on {L} (held on brushing_a: no jump), the pupils slide to the hero {L}-{L + 10} and hold 10 f")
    note(sid, Lc, "neighbour", f"{Lc}-{Lc + 8} the hand comes up to the curtain edge (8 f), the curtain slides across {Lc}-{Lc + 18} (curtain 0 -> 1, 18 f in_out, the hand rising with it); closed {f1 - Lc - 18} f before the cut")
    need(sid, "hero ots_rear34_talking + mouth + breath; neighbour brushing_a/brushing_b (cycle) -> frozen_stare (blend = pupils) -> curtain_draw (blend = arm up) + channel curtain (0-1, the curtain's leading edge in his hand)")

def s6():
    sid = "6"; f0, f1 = fr(sid); Lt = B(23); Lb = B(24)
    H = st("kneel_drawer_high34", "hero kneeling at the heaped drawer, high 3/4 front-left, one ball hand conducting", "hero")
    beat(sid, 23, Lt, "tag_lupyan", "overlay", "source tag slides in from the left edge (10 f)")
    beat(sid, 24, Lb, "bubble_key", "overlay", "the key bubble grows from his mouth (10 f, no bounce)")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)], blinks=[600], mouth=talk(sid, "hero", f0, f1))},
         overlays=[tag_in(sid, "tag_lupyan", Lt), ov("bubble_key", Lb, "speech_bubble_icon", "", kind=GROW(10), icon="key")],
         loops=[breath("hero", f0, f1, 3.0, 120), zloop("actor:hero", "hand.rot", f0 + 16, Lt - 10, 3.0, 40, why="conducting hand rock, stops before the tag")])
    note(sid, f0, "all", "OPEN high over the heap, mouth with the voice; the conducting hand rocks 3 deg (40 f) from 526 to the tag; soft push 1.00 -> 1.04")
    note(sid, Lt - 10, "tag_lupyan", f"'SHOW' (S {S(23)}): the tag slides in from the left edge {Lt - 10}-{Lt} (out_cubic, no overshoot); screen-fixed, carried through 7-8 with no new entrance")
    note(sid, Lb - 10, "bubble_key", f"'TALK-ing' (S {S(24)}): the key bubble grows from his mouth {Lb - 10}-{Lb} (p 0 -> 1 out_cubic, no bounce); held to the cut ({f1 - Lb} f). Tag and bubble are {Lb - Lt} f apart (the Director's two words)")
    note(sid, 600, "hero", "one blink (3 f)")
    need(sid, "hero kneel_drawer_high34 + mouth + breath + hand.rot (deg, the raised ball hand about the wrist); overlays tag_lupyan (slide from the left, p 0-1), bubble_key (grow from the mouth, p 0-1, scale about the tail)")

def s7():
    sid = "7"; f0, f1 = fr(sid); L = G(30)
    a, b = st("arm_in_heap", "hero arm in the heap to the elbow, 3/4 front-right", "hero"), st("arm_in_heap_squint", "same, eyes narrowed to a focus squint, the arm 30 px deeper", "hero")
    ch = [st("sill_chatter_a", "cat on the sill, right profile, jaw shut", "cat"), st("sill_chatter_b", "same, jaw open (chatter)", "cat")]
    STATES[ch[0]]["what"] += " (= sill_chatter)"
    pg = st("ledge_profile", "pigeon on the outside ledge, profile (bob via dy)", "pigeon")
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=8, over=0.03, why="'FO-cus': the squint, arm sinks 30 px")
    beat(sid, 30, L, "hero", "tween", "eyes narrow to a focus squint, the arm sinks 30 px (minor gag: subtle)", gag="G6a", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "cat": A(f0, [K(f0, drawing=ch, cycle_on=3)]), "pigeon": A(f0, [hold(f0, pg)], on=3)},
         overlays=[tag_carry(sid, "tag_lupyan")],
         loops=[breath("hero", f0, f1, 2.0, 120), loop("actor:pigeon", "dy", f0, f1, 2.0, 30, why="head bob (held on threes)")])
    note(sid, f0, "all", "OPEN behind the heap: arm in, cat chattering on the sill (2 drawings, 3 f each, the whole shot), pigeon bob 2 px on threes; tag carried (static); soft push 1.00 -> 1.03")
    note(sid, L - 8, "hero", f"'FO-cus' (S {S(30)}): squint + arm 30 px deeper {L - 8}-{L} (8 f in_out, settle 3 %); minor gag, small")
    need(sid, "hero arm_in_heap -> arm_in_heap_squint (blend: lids and the arm depth); cat sill_chatter_a/_b cycle; pigeon ledge_profile reads dy (on threes); tag_lupyan static")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = G(34)
    a, b = st("reach_heap_low", "hero from below in the heap, arm in, face searching", "hero"), st("keys_up_smug", "same camera, the ball hand up holding the key ring, smug face", "hero")
    hero = [hold(f0, a), K(f0, **{"keys.rot": 0.0})] + tw(sid, "hero", L, a, b, n=8, wind=0.08, wn=6, over=0.06, why="'FAST-er': hand bursts up with the keys, face to smug")
    beat(sid, 34, L, "hero", "tween", "the hand bursts up holding the keys, face to smug", gag="G6", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[L + 22])}, overlays=[tag_carry(sid, "tag_lupyan")],
         loops=[loop("actor:hero", "keys.rot", L, f1, 14.0, 18, decay=2.2, why="the key ring swings from the hand and settles (decaying)")])
    note(sid, f0, "all", "OPEN from inside the heap: reaching, face searching; tag carried; soft push 1.00 -> 1.04 about (540, 680)")
    note(sid, L - 14, "hero", f"'FAST-er' (S {S(34)}): wind-up (arm sinks, blend -0.08) {L - 14}-{L - 8}, burst up {L - 8}-{L} (8 f in_out), settle 6 % 8 f; the keys swing from {L} (14 deg, 18 f period, dying out by the cut)")
    note(sid, L + 22, "hero", "one blink (smug)")
    need(sid, "hero reach_heap_low -> keys_up_smug (blend: the arm on its arc from the heap to up, face lerp) + keys.rot (deg, about the ring in the hand); tag_lupyan static")

def s9():
    sid = "9"; f0, f1 = fr(sid); Ls = B(39); Lp = G(41)
    a0, ap = st("easy_pocket_34", "hero A waist-up 3/4 toward the centre, hand in pocket, easy smile", "hero"), st("point_mirror", "hero pointing straight-armed at the other (ball hand), brows up, mouth open", "hero")
    b_off = st("offscreen_left", "hero B, not drawn (placed off the left edge)", "hero_b")
    b0 = st("mirror_idle", "hero B = A's mirror image, idle (pencil on the other ear)", "hero_b")
    ch0, chL, chR = (st("cat_head_front", "cat head front (body sit_bed_front34 fixed)", "cat.head"), st("cat_head_left", "cat head 3/4 left (to hero B)", "cat.head"),
                     st("cat_head_right", "cat head 3/4 right (to hero A)", "cat.head"))
    C = st("sit_bed_front34", "cat sitting on the bed end, 3/4 front (body)", "cat")
    STATES[C]["what"] += "; 'tennis_heads' = the head part below"
    hero = [hold(f0, a0)] + tw(sid, "hero", Lp, a0, ap, n=10, wind=0.06, wn=6, over=0.06, why="'STE-reo': points at B")
    STATES[b_off]["what"] += " (not used: B is drawn as mirror_idle placed off the left edge by dx from the cut)"
    hb = [K(f0, drawing=b0, drawing_b=b0, blend=0.0, dx=-760.0)] + chan(sid, "hero_b", "dx", Ls - 22, Ls, -760.0, 0.0, "out_cubic", "'THINK-ing': B slides in from the left edge, 22 f")
    hb += tw(sid, "hero_b", Lp, b0, ap, n=10, wind=0.06, wn=6, over=0.06, why="points at A (same frame)")
    cat = [hold(f0, C), hold(f0, ch0, "head")] + tw(sid, "cat", Lp + 14, ch0, chL, n=10, part="head", over=0.0, why="tennis: head to B", kind="eyes")
    cat += tw(sid, "cat", Lp + 34, chL, chR, n=12, part="head", over=0.0, why="tennis: head to A", kind="eyes")
    beat(sid, 39, Ls, "hero_b", "chan", "hero B slides in from the left edge into the mirror place", ch="dx", v=0.0)
    beat(sid, 41, Lp, "hero", "tween", "both point at each other (same frame)", gag="G7", target=ap)
    beat(sid, 41, Lp + 14, "cat", "tween", "the cat's head to B, then to A (tennis spectator)", part="head", target=chL, react=True, anchored=False)
    shot(sid, camera=cam(sid, kind="locked"), actors={"hero": A(f0, hero, blinks=[835]), "hero_b": A(f0, hb), "cat": A(f0, cat)},
         loops=[breath("hero", f0, f1, 3.0, 120), breath("hero_b", Ls + 10, f1, 3.0, 120), breath("cat", f0, f1, 2.0, 120, phase=1.0)])
    note(sid, f0, "all", "OPEN locked (symmetry is the joke): A on the right, easy; B off the left edge; the cat between them. No camera move in this shot")
    note(sid, Ls - 18, "hero_b", f"'THINK-ing' (S {S(39)}): B slides in {Ls - 22}-{Ls} (dx -760 -> 0, out_cubic: the Director's 12 f moved 190 px on its first frame; 22 f moves 99 px, still off screen, then slows into place)")
    note(sid, Lp - 16, "hero + hero_b", f"'STE-reo' (S {S(41)}): both wind up (blend -0.06) {Lp - 16}-{Lp - 10} and point {Lp - 10}-{Lp} on the SAME frames, settle 6 % 8 f")
    note(sid, Lp + 4, "cat.head", f"the cat reacts: head to B {Lp + 4}-{Lp + 14}, holds 8 f, to A {Lp + 22}-{Lp + 34} (12 f through front); then held {f1 - Lp - 34} f to the cut")
    need(sid, "hero easy_pocket_34 -> point_mirror (blend: arm out on its arc, brows); hero_b offscreen_left/mirror_idle -> point_mirror (mirror of A) reads dx; cat sit_bed_front34 + head part cat_head_front/left/right (head.blend = yaw lerp)")

# ====================================================================== #4 MESSY ROOM 10-13 (A)
def s10():
    sid = "10"; f0, f1 = fr(sid); L = G(43)
    a, b = st("lit_1_sock_on_2", "string from below along the wire: bulb 1 lit, the sock over dark bulb 2", "bulbs"), st("lit_2_sock", "bulb 2 lit inside the sock: the sock glows orange from within", "bulbs")
    bulbs = [hold(f0, a)] + tw(sid, "bulbs", L, a, b, n=4, over=0.03, ease="in_out_cubic", why="'FOUR': bulb 2 glows through the sock", kind="light")
    beat(sid, 43, L, "bulbs", "tween", "bulb 2 lights behind the sock (minor gag: soft glow)", gag="G8b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"bulbs": A(f0, bulbs)}, loops=[loop("actor:bulbs", "sock.dx", f0, f1, 2.0, 60, why="the sock sways 2 px")])
    note(sid, f0, "all", "OPEN low along the wire; the sock sways 2 px (60 f); soft push 1.00 -> 1.03")
    note(sid, L - 4, "bulbs", f"'FOUR' (S {S(43)}): bulb 2 lights {L - 4}-{L} out_cubic, glow settles 4 % over 8 f (minor gag: soft); held {f1 - L} f")
    need(sid, "bulbs lit_1_sock_on_2 -> lit_2_sock (blend = the sock's inner glow 0-1) + sock.dx (px)")

def s11():
    sid = "11"; f0, f1 = fr(sid); L = G(48)
    H = st("starfish_top", "hero starfished on his back, top-down, flat eyes at the ceiling", "hero")
    c0, c1 = st("basket_hidden", "laundry basket from above, the cat hidden (only the ear tips in the clothes)", "cat"), st("basket_peek", "the cat's head and front paws up over the rim", "cat")
    cat = [hold(f0, c0)] + tw(sid, "cat", L, c0, c1, n=10, over=0.03, ease="out_cubic", why="'MESS': pops up out of the laundry")
    beat(sid, 48, L, "cat", "tween", "the cat's head and paws rise out of the laundry pile", gag="G9", target=c1)
    shot(sid, camera=cam(sid, chans={"rot": (0.0, 2.0)}), actors={"hero": A(f0, [hold(f0, H)], blinks=[f0 + 40]), "cat": A(f0, cat, follow={"ears.lift": {"from": "blend", "lag": 4, "gain": 1.0}})},
         loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN top-down: the clean patch shaped like him is the joke, readable at once; soft push 1.00 -> 1.03 with 2 deg of rotation")
    note(sid, f0 + 40, "hero", "one blink (flat face)")
    note(sid, L - 10, "cat", f"'MESS' (S {S(48)}): the head and paws rise {L - 10}-{L} (out_cubic, settle 3 %); the ears trail by 4 f (follow: ears.lift = blend 4 f late)")
    need(sid, "hero starfish_top + blink + breath; cat basket_hidden -> basket_peek (blend: rise out of the clothes) + ears.lift (0-1, ears up, trails the blend by 4 f); camera rot")

def s12():
    sid = "12"; f0, f1 = fr(sid); L = G(52)
    C = st("summit_loaf_proud", "cat summit loaf, chin up, rim-lit, from far below", "cat")
    H = st("small_lookup_rear34", "hero head small from below-behind, looking up", "hero")
    extra = [dict(f=f0, pan_y=0.0), dict(f=f0 + 22, pan_y=160.0, ease="in_out_cubic")]
    beat(sid, 52, L, "light", "light", "the window flares behind the cat: rays 0 -> 1 (12 f)", gag="G10", ch="rays", v=1.08)
    shot(sid, camera=cam(sid, z=(1.0, 1.015), extra=extra), actors={"cat": A(f0, [hold(f0, C)]), "hero": A(f0, [hold(f0, H)])},
         light=[dict(f=f0, rays=0.0), dict(f=L - 12, rays=0.0), dict(f=L, rays=1.08, ease="out_cubic"), dict(f=L + 8, rays=1.0, ease="in_out_cubic")],
         loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", f"OPEN at the chair legs; the camera TILTS UP {f0}-{f0 + 22} (pan_y 0 -> +160 px, in_out_cubic: the picture slides down, the summit comes in), then the soft drift 1.00 -> 1.00 only")
    note(sid, L - 12, "light", f"'CHAIR' (S {S(52)}): rays 0 -> 1.08 {L - 12}-{L} (out_cubic), back to 1.0 by {L + 8}: the mock-epic glory")
    note(sid, L, "cat", f"the cat holds DEAD STILL (no breath, no ear twitch: the Director's ear twitch at +40 falls after the cut, and the gag needs {f1 - L} f of stillness)")
    need(sid, "camera pan_y (px: the whole picture moves down by pan_y; draw the mountain 160 px taller than the frame); light rays (0-1, may reach 1.08); cat summit_loaf_proud static; hero small_lookup_rear34 + breath")

def s13():
    sid = "13"; f0, f1 = fr(sid)
    L1 = f0 + 21; L2 = G(54); L3 = 1296
    r = st("desk_paw_ready", "cat on the desk 3/4 front, paw raised over the stack, eyes on him", "cat")
    w1, w2, w3 = (st("swipe_1", "paw swept out: ONE sheet off (eyes still on him)", "cat"), st("swipe_2", "paw swept further: THREE sheets off", "cat"),
                  st("swipe_3", "full sweep: the whole stack sliding off (eyes on him)", "cat"))
    H = st("ots_rear34_desk", "hero 3/4 rear-right at the desk (cheek, ear with pencil)", "hero")
    cat = [hold(f0, r), K(f0, fall1=0.0, fall2=0.0, fall3=0.0)]
    cat += tw(sid, "cat", L1, r, w1, n=6, over=0.0, ease="in_cubic", why="swipe 1", kind="strike")
    cat += tw(sid, "cat", L2 - 6, w1, r, n=6, over=0.0, why="paw back up", kind="strike")
    cat += tw(sid, "cat", L2, r, w2, n=6, over=0.0, ease="in_cubic", why="'EV-erywhere': swipe 2", kind="strike")
    cat += tw(sid, "cat", L3 - 8, w2, r, n=8, over=0.0, why="paw back up", kind="pose")
    cat += tw(sid, "cat", L3, r, w3, n=6, over=0.0, ease="in_cubic", why="'-WHERE': swipe 3, the whole stack", kind="strike")
    cat += gravity("fall1", L1, 18, 0.0, 1.0, "one sheet falls (t squared, flutters on its own drawing)")
    cat += gravity("fall2", L2, 18, 0.0, 1.0, "three sheets fall")
    cat += gravity("fall3", L3, 22, 0.0, 1.0, "the avalanche slides off and falls")
    beat(sid, 53, L1, "cat", "tween", "swipe 1: ONE sheet (after 'papers', 21 f after the cut)", gag="G11", target=w1, anchored=False)
    beat(sid, 54, L2, "cat", "tween", "swipe 2: THREE sheets", gag="G11", target=w2)
    beat(sid, 54, L3, "cat", "tween", "swipe 3: the WHOLE stack (on 'where', the loudest nucleus 1295)", gag="G11", target=w3, anchored=False)
    shot(sid, camera=cam(sid), actors={"cat": A(f0, cat), "hero": A(f0, [hold(f0, H)])}, loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN over his shoulder at the cat, paw raised, staring at him; soft push 1.00 -> 1.03 about (500, 700). The eyes never leave him")
    note(sid, L1 - 6, "cat", f"swipe 1 {L1 - 6}-{L1} (6 f strike, in_cubic; no earlier: 'PA-pers' S {S(53)} is 8 f after the cut); 1 sheet falls {L1}-{L1 + 18} (fall1, t squared)")
    note(sid, L2 - 12, "cat", f"paw back up {L2 - 12}-{L2 - 6}, swipe 2 {L2 - 6}-{L2} on 'EV-erywhere' (S {S(54)}); 3 sheets fall {L2}-{L2 + 18}")
    note(sid, L3 - 14, "cat", f"paw back up {L3 - 16}-{L3 - 8} (8 f), hold 2, swipe 3 {L3 - 6}-{L3} on '-WHERE' (loudest nucleus 1295); the stack slides off {L3}-{L3 + 22}; held {f1 - L3} f to the cut")
    need(sid, "cat desk_paw_ready <-> swipe_1/_2/_3 (blend: the paw on its arc; strikes are in_cubic: fast at contact) + fall1/fall2/fall3 (0-1 sheet groups falling below the desk edge, t squared already); hero ots_rear34_desk + breath")

# ====================================================================== #4 cont. 14-17 (B)
def s14():
    sid = "14"; f0, f1 = fr(sid); Lt = B(57); L = G(60)
    a, b = st("sketch_profile", "hero sunk in the heap, left profile, sketching on the pad (pencil in hand, ear empty)", "hero"), st("sketch_flick", "same, elbow flicked out sideways, eyes still down on the pad", "hero")
    sc = [st("scribble_a", "pencil hand scribble drawing a", "hero.hand"), st("scribble_b", "pencil hand scribble drawing b", "hero.hand")]
    so = st("on_pile", "a sock on the pile top above the pad (reads slide 0-1 onto the pad, fly 0-1 flicked away)", "sock")
    Lf = L + 14
    hero = [hold(f0, a), K(f0, **{"hand.drawing": sc}, cycle_on=4), K(Lf - 8, ease="step", **{"hand.drawing": sc[0]})]
    hero += tw(sid, "hero", Lf, a, b, n=8, over=0.0, ease="out_cubic", why="the elbow flicks the sock away (eyes stay down)")
    hero += tw(sid, "hero", Lf + 12, b, a, n=8, over=0.0, why="back to sketching")
    hero += [K(Lf + 12, ease="step", **{"hand.drawing": sc}, cycle_on=4)]
    sock = [hold(f0, so), K(f0, slide=0.0, fly=0.0)] + chan(sid, "sock", "slide", L - 10, L, 0.0, 1.0, "in_out_cubic", "'MES-sy': the sock slides off the pile onto the pad")
    sock += gravity("fly", Lf - 2, 14, 0.0, 1.0, "knocked off by the elbow: flies out right and down")
    beat(sid, 57, Lt, "tag_vohs", "overlay", "source tag slides in (10 f)")
    beat(sid, 60, L, "sock", "chan", "a sock lands on his pad (minor gag: he does not look)", gag="G12b", minor=True, ch="slide", v=1.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[1352 + 50]), "sock": A(f0, sock)}, overlays=[tag_in(sid, "tag_vohs", Lt)],
         loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN in the heap: scribble 2 drawings 4 f each (hand part); soft push 1.00 -> 1.03 about (500, 800)")
    note(sid, Lt - 10, "tag_vohs", f"'FOUND' (S {S(57)}): the tag slides in {Lt - 10}-{Lt}; screen-fixed, carried through 15")
    note(sid, L - 10, "sock", f"'MES-sy' (S {S(60)}, hedge: frame check): the sock slides onto the pad {L - 10}-{L} (in_out)")
    note(sid, Lf - 8, "hero", f"the scribble stops {Lf - 8}; the elbow flicks {Lf - 8}-{Lf} (out_cubic), the sock flies off {Lf - 2}-{Lf + 12} (t squared); back to sketching {Lf + 4}-{Lf + 12}, scribble restarts {Lf + 12}. Eyes never leave the pad")
    need(sid, "hero sketch_profile <-> sketch_flick (blend: the elbow on its arc) + hand part scribble_a/_b (cycle) + blink + breath; sock on_pile reads slide (0-1 pile -> pad), fly (0-1 off the pad to the right, out of frame)")

def s15():
    sid = "15"; f0, f1 = fr(sid); L = B(66)
    H = st("sketch_high_rear34", "hero high 3/4 rear-right, sketching", "hero")
    sc = [st("pencil_a", "pencil hand drawing a", "hero.hand"), st("pencil_b", "pencil hand drawing b", "hero.hand")]
    a, b = st("mid", "page stack, mid height", "stack"), st("tall", "page stack two inches taller (more pages, same base)", "stack")
    stack = [hold(f0, a)] + tw(sid, "stack", L, a, b, n=10, over=0.03, ease="out_cubic", why="'cre-A-tive': the stack grows by a sheaf")
    beat(sid, 66, L, "stack", "tween", "the stack grows taller (pages added, no size pop)", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H), K(f0, **{"hand.drawing": sc}, cycle_on=4)]), "stack": A(f0, stack)},
         overlays=[tag_carry(sid, "tag_vohs")], loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN high over his shoulder; pencil hand on a 2-drawing cycle (4 f); tag carried; soft pull 1.03 -> 1.00")
    note(sid, L - 10, "stack", f"'cre-A-tive' (S {S(66)}, hedge: frame check): the stack grows {L - 10}-{L} (the top sheaf rises onto it, out_cubic, settle 3 %), no size pop")
    need(sid, "hero sketch_high_rear34 + hand part pencil_a/_b cycle + breath; stack mid -> tall (blend = stack height, the top pages move, the base never)")

def s16():
    sid = "16"; f0, f1 = fr(sid); P0 = 1682; P1 = P0 + 20
    H = st("calm_34_ear", "hero close 3/4 front-left, ear to the lens, sock on the tuft, eyes half-down", "hero")
    extra = [dict(f=f0, scale=1.0), dict(f=P0, scale=1.012, ease="linear"), dict(f=P1, scale=6.0, ease="in_cubic")]
    beat(sid, 70, P1, "camera", "camera", "the push into the ear ends dark (20 f in_cubic from 1682)", anchored=False)
    shot(sid, camera=cam(sid, kind="none", extra=extra), actors={"hero": A(f0, [hold(f0, H)], blinks=[1640])},
         loops=[zloop("actor:hero", "dy", f0, P0, 2.0, 120, why="breath, ends on a zero before the push"), loop("bg:paper", "slide", f0, f1, 1.0, 160, "saw", why="a paper slides off a heap behind, 0-1 every 160 f")],
         light=[dict(f=f0, dark=0.0), dict(f=P1 - 6, dark=0.0), dict(f=P1, dark=1.0, ease="in_out_cubic")])
    note(sid, f0, "all", "OPEN close on the calm face in the mess; a paper slides off a heap behind (bg paper slide 0-1, 160 f); camera creeps 1.00 -> 1.012 linear to 1682 (never dead)")
    note(sid, 1640, "hero", "one blink")
    note(sid, P0, "camera", f"'i-DE-as' (S {S(70)}): the push into the ear {P0}-{P1}: scale 1.012 -> 6.0 about (700, 740), in_cubic (the Director's frames kept: it lands as the vowel ends); light dark 0 -> 1 {P1 - 6}-{P1}; held dark {f1 - P1} f to the cut")
    need(sid, "hero calm_34_ear + breath; bg paper slide (0-1); light dark (0-1: the inside of the ear goes black, the whole frame at 1)")

def s17():
    sid = "17"; f0, f1 = fr(sid)
    Ht = st("write_calm_34", "tiny hero writing at the desk in the head-room", "hero_tiny")
    wr = [st("write_tiny_a", "tiny hero writing drawing a", "hero_tiny"), st("write_tiny_b", "tiny hero writing drawing b", "hero_tiny")]
    STATES[wr[0]]["what"] += " (= write_calm_34)"
    Ct = st("loaf_side", "tiny cat loaf, side", "cat_tiny")
    extra = [dict(f=f0, scale=1.06), dict(f=f0 + 33, scale=1.003, ease="out_cubic"), dict(f=f1 - 1, scale=1.0, ease="linear")]
    shot(sid, camera=cam(sid, kind="none", extra=extra), actors={"hero_tiny": A(f0, [K(f0, drawing=wr, cycle_on=6)]), "cat_tiny": A(f0, [hold(f0, Ct)])},
         loops=[breath("cat_tiny", f0, f1, 1.0, 120)])
    note(sid, f0, "all", f"NO BEAT: the cut is the reveal (G13; 'in-SIDE' S about 1725, the cut 1712 is the Director's). Camera pulls 1.06 -> 1.003 {f0}-{f0 + 33} out_cubic (fast off the cut), then rests on a slow creep to 1.00 ({f1 - f0 - 33} f): the reveal stops and is read")
    note(sid, f0, "hero_tiny", "writing 2 drawings, 6 f each, the whole shot; the tiny cat breathes 1 px")
    need(sid, "hero_tiny write_tiny_a/_b cycle; cat_tiny loaf_side + breath dy")

# ====================================================================== #3 UP LATE 18-22 (B)
def s18():
    sid = "18"; f0, f1 = fr(sid); Lb = G(73); Lc = G(77)
    H = st("bed_awake_high", "hero in bed from above the foot, eyes wide, phone up, blanket to the chin", "hero")
    C = st("bedfoot_rear34_pupils", "cat at the bed's foot, rear 3/4, huge pupils", "cat")
    a, b = st("lit_2", "bulbs 1-2 lit", "bulbs"), st("lit_3", "bulb 3 lit, warming the wall", "bulbs")
    bulbs = [hold(f0, a)] + tw(sid, "bulbs", Lb, a, b, n=4, over=0.08, ease="in_out_cubic", why="'THREE': bulb 3", kind="light")
    beat(sid, 73, Lb, "bulbs", "tween", "BULB 3 on", gag="bulb", target=b)
    beat(sid, 77, Lc, "time_card", "overlay", "time card 1:07 AM fades/eases in (10 f)", gag="G14")
    card = ov("time_card", Lc, "time_card", "1:07 AM", kind=FADE(10)); card["out"] = FOUT(8); card["f_out"] = f1 - 2
    card["keys"] = [dict(f=Lc - 10, dy=-24.0), dict(f=Lc, dy=0.0, ease="out_cubic")]
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)], blinks=[1833]), "cat": A(f0, [hold(f0, C)]), "bulbs": A(f0, bulbs)},
         overlays=[card], loops=[breath("hero", f0, f1, 2.0, 120), loop("actor:cat", "tail.rot", f0, f1, 4.0, 70, why="tail tip sway")])
    note(sid, f0, "all", "OPEN high over the bed's foot: wide eyes, phone glow, the cat's huge pupils; soft push 1.00 -> 1.03")
    note(sid, Lb - 4, "bulbs", f"'THREE' (S {S(73)}): bulb 3 lights {Lb - 4}-{Lb}, glow settle 8 % over 8 f")
    note(sid, 1833, "hero", "one blink (3 f)")
    note(sid, Lc - 10, "time_card", f"'LATE' (S {S(77)}): the card fades in and drops 24 px into place {Lc - 10}-{Lc} (out_cubic); at rest {f1 - 10 - Lc} f; fades out {f1 - 10}-{f1 - 2} (in_cubic), gone 2 f before the cut")
    need(sid, "hero bed_awake_high + blink + breath; cat bedfoot_rear34_pupils + tail.rot (deg); bulbs lit_2 -> lit_3 (blend = bulb 3 glow); overlay time_card (alpha, dy px)")

def s19():
    sid = "19"; f0, f1 = fr(sid); Ls = G(80); Le = G(82)
    BL = st("four_lit", "apartment block from the alley, 12 windows; 3 other windows lit (win_a/b/c) + his (always lit, eyes_on 0-1)", "block")
    STATES[BL]["what"] += "; one_lit / one_lit_eyes = the same drawing with win_* 0 and eyes_on 1"
    blk = [hold(f0, BL), K(f0, win_a=1.0, win_b=1.0, win_c=1.0, eyes_on=0.0)]
    blk += chan(sid, "block", "win_a", Ls - 14, Ls - 8, 1.0, 0.0, "in_out_cubic", "first window off")
    blk += chan(sid, "block", "win_b", Ls - 10, Ls - 4, 1.0, 0.0, "in_out_cubic", "second window off")
    blk += chan(sid, "block", "win_c", Ls - 6, Ls, 1.0, 0.0, "in_out_cubic", "'a-SLEEP': last other window off")
    blk += chan(sid, "block", "eyes_on", Le - 4, Le, 0.0, 1.0, "out_cubic", "'BRAIN': two eyes glint open in his window")
    beat(sid, 80, Ls, "block", "chan", "the other windows go dark one by one (4 f apart, 6 f fades), the last on the stress", ch="win_c", v=0.0)
    beat(sid, 82, Le, "block", "chan", "two eyes glint open in his window (minor gag; moved from 'finally' to 'brain')", gag="G15b", minor=True, ch="eyes_on", v=1.0)
    shot(sid, camera=cam(sid), actors={"block": A(f0, blk)}, loops=[loop("bg:sky", "drift", f0, f1, 1.0, 600, "saw", why="clouds across the moon, slow")])
    note(sid, f0, "all", "OPEN low up the facade, four windows lit; soft push 1.00 -> 1.05 toward his window; clouds drift (bg sky 0-1 per 600 f)")
    note(sid, Ls - 14, "block", f"'a-SLEEP' (S {S(80)}, check word): windows off {Ls - 14}-{Ls - 8}, {Ls - 10}-{Ls - 4}, {Ls - 6}-{Ls} (6 f in_out each, 4 f apart); only his stays lit")
    note(sid, Le - 4, "block", f"'BRAIN' (S {S(82)}): two eye dots glint open in his window {Le - 4}-{Le} (out_cubic). Moved from 'finally' (S {S(83)}): there it was 18 f before the G16 cut at 2082; minor gags keep 24 f+ from a main gag. Held {f1 - Le} f")
    need(sid, "block four_lit reads win_a, win_b, win_c (lit 1 -> 0, three of the other windows), eyes_on (0-1, two eye glints in his window); bg sky drift")

def s20():
    sid = "20"; f0, f1 = fr(sid)
    H = st("bolt_upright_notebook", "hero bolt upright holding a notebook, eyes wide, tuft standing (low from the bed's foot)", "hero")
    lp = [st("zoomie_leap_a", "cat mid-leap side view: take-off stretch", "cat"), st("zoomie_leap_b", "mid-leap: tucked", "cat"), st("zoomie_leap_c", "mid-leap: reaching forward", "cat")]
    cat = [K(f0, drawing=lp, cycle_on=4, fly=0.3)] + [K(f0 + 34, ease="linear", fly=1.0, why="crosses left to right on a flat arc and leaves the frame right")]
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)]), "cat": A(f0, cat)},
         loops=[loop("actor:hero", "tuft.rot", f0, f0 + 40, 8.0, 10, decay=3.0, why="tuft wobble from the bolt (dying out)")])
    note(sid, f0, "all", "NO BEAT: the cut on 'wakes' is the gag (G16; S about 2086, the cut 2082). Readable at once: he is already upright, the cat already mid-air; soft push 1.00 -> 1.03")
    note(sid, f0, "cat", f"leap drawings a/b/c 4 f each; fly 0.3 -> 1.0 linear {f0}-{f0 + 34} (uniform t on the Artist's arc = gravity), off frame right by {f0 + 34}; {f1 - f0 - 34} f still at the end")
    note(sid, f0, "hero", "tuft wobble 8 deg, 10 f period, decaying over 40 f (follow-through); no blink (shocked)")
    need(sid, "hero bolt_upright_notebook + tuft.rot (deg, about the tuft root); cat zoomie_leap_a/_b/_c cycle + fly (0-1 along a flat parabola from the left edge to past the right edge; at 0.3 the cat is left of centre)")

def s21():
    sid = "21"; f0, f1 = fr(sid); Lt = B(87); Lo = B(89)
    a, b = st("landing_wings", "tawny owl on the sill, wings open (just touching down), rear 3/4", "owl"), st("perched_rear34", "owl perched, wings folded, rear 3/4", "owl")
    H = st("desk_lookup_34_glass", "hero at the desk through the glass, looking up at the owl", "hero")
    owl = [hold(f0, a), K(f0, dy=-30.0)] + chan(sid, "owl", "dy", f0 + 16, Lo - 6, -30.0, 0.0, "out_cubic", "settles onto the sill")
    owl += tw(sid, "owl", Lo, a, b, n=12, over=0.04, why="'NIGHT': wings fold")
    beat(sid, 87, Lt, "tag_kanazawa", "overlay", "source tag slides in (10 f)")
    beat(sid, 89, Lo, "owl", "tween", "the owl's wings fold: perched", target=b)
    shot(sid, camera=cam(sid), actors={"owl": A(f0, owl), "hero": A(f0, [hold(f0, H)], blinks=[2208])}, overlays=[tag_in(sid, "tag_kanazawa", Lt)],
         loops=[breath("hero", f0, f1, 2.0, 120), loop("actor:owl", "feathers", Lo, f1, 1.0, 12, decay=2.5, why="feathers ruffle and settle after the fold")])
    note(sid, f0, "all", "OPEN over the owl just touching down, wings open; soft push 1.00 -> 1.03 about (520, 760)")
    note(sid, f0 + 16, "owl", f"the owl sinks 30 px onto the sill {f0 + 16}-{Lo - 6} (out_cubic)")
    note(sid, Lt - 10, "tag_kanazawa", f"'HAS' (S {S(87)}, check word): tag slides in {Lt - 10}-{Lt}; carried through 22")
    note(sid, Lo - 12, "owl", f"'NIGHT' (S {S(89)}): wings fold {Lo - 12}-{Lo} (12 f in_out on the wing arcs, settle 4 %), feathers ruffle (decaying) after")
    note(sid, 2208, "hero", "one blink")
    need(sid, "owl landing_wings -> perched_rear34 (blend: wings fold on their arcs) reads dy + feathers (-1..1 small ruffle); hero desk_lookup_34_glass + blink + breath; tag_kanazawa slide")

def s22():
    sid = "22"; f0, f1 = fr(sid); Ln = B(93); Lp = B(95); Lh = G(96)
    h0, hn, hp = (st("profile_L_glass", "hero left profile at the glass", "hero"), st("nod", "hero nod-down (head pitched 15 deg)", "hero"), st("page_up", "hero raising the finished puzzle page to the glass", "hero"))
    o0, on_ = st("profile_R_sill", "owl right profile on the sill", "owl"), st("owl_nod", "owl nod-down (head bobbed)", "owl")
    STATES[on_]["what"] += " (the Director's 'nod')"
    oh0, oh1 = st("owl_head_0", "owl head yaw 0 (profile, body fixed)", "owl.head"), st("head_170", "owl head turned 170 deg to the page (drawn at 45/90/135/170; pick the nearest to blend x 170)", "owl.head")
    hero = [hold(f0, h0)] + tw(sid, "hero", Ln, h0, hn, n=14, over=0.0, why="'SCORES': slow nod down")
    hero += tw(sid, "hero", Ln + 14, hn, h0, n=14, over=0.0, why="and up")
    hero += tw(sid, "hero", Lp, h0, hp, n=10, wind=0.06, wn=6, over=0.05, why="'in-TEL-ligence': page up to the glass")
    owl = [hold(f0, o0), hold(f0, oh0, "head")] + tw(sid, "owl", Ln + 2, o0, on_, n=14, over=0.0, why="the owl's nod, 2 f behind")
    owl += tw(sid, "owl", Ln + 16, on_, o0, n=14, over=0.0, why="and up")
    owl += tw(sid, "owl", Lh, oh0, oh1, n=10, part="head", over=0.03, ease="out_cubic", why="'TESTS': the head swivels round to the page")
    beat(sid, 93, Ln, "hero", "tween", "the slow mutual nod (owl 2 f behind)", target=hn)
    beat(sid, 95, Lp, "hero", "tween", "he raises the finished page to the glass", target=hp)
    beat(sid, 96, Lh, "owl", "tween", "the owl's head turns 170 deg to the page, body still", gag="G17", part="head", target=oh1)
    shot(sid, camera=cam(sid, kind="locked"), actors={"hero": A(f0, hero, blinks=[2242]), "owl": A(f0, owl)}, overlays=[tag_carry(sid, "tag_kanazawa")],
         loops=[zloop("actor:hero", "dy", f0, Ln - 14, 2.0, 120, why="breath, ends on a zero before the nod"), breath("owl", f0, f1, 1.5, 150, phase=2.0)])
    note(sid, f0, "all", "OPEN locked (deadpan exchange): hero inside right, owl outside left, profiles; tag carried")
    note(sid, Ln - 14, "hero + owl", f"'SCORES' (S {S(93)}): nod down {Ln - 14}-{Ln}, up {Ln}-{Ln + 14} (14 f in_out each, no overshoot: solemn); the owl the same 2 f behind")
    note(sid, Lp - 16, "hero", f"'in-TEL-ligence' (S {S(95)}): wind-up {Lp - 16}-{Lp - 10}, page up to the glass {Lp - 10}-{Lp}, settle 5 %")
    note(sid, Lh - 10, "owl.head", f"'TESTS' (S {S(96)}): the head swivels 0 -> 170 deg {Lh - 10}-{Lh} (out_cubic: fast then slowing, so the drawn yaws 45/90/135/170 step about 2 f apart like the Director's plan); body never moves; held {f1 - Lh} f to the cut")
    need(sid, "hero profile_L_glass <-> nod, -> page_up (blend: head pitch / arm on its arc); owl profile_R_sill <-> owl_nod (blend) + head part owl_head_0 -> head_170 (head.blend x 170 = yaw deg; draw the nearest drawn yaw); tag_kanazawa static")

# ====================================================================== #2 OVERTHINKS 23-29 (B)
def s23():
    sid = "23"; f0, f1 = fr(sid); L = G(98)
    a, b = st("lit_3", "bulbs 1-3 lit; bulb 4 close, dark", "bulbs"), st("lit_4_flicker", "bulb 4 lit (the flicker's 'on' state)", "bulbs")
    C = st("doorway_paw_up", "cat frozen half through the door, side view, one paw up", "cat")
    bulbs = [hold(f0, a)] + tw(sid, "bulbs", L, a, b, n=4, over=0.0, ease="in_out_cubic", why="'TWO': bulb 4 on", kind="light")
    bulbs += tw(sid, "bulbs", L + 10, b, a, n=4, over=0.0, ease="in_out_cubic", why="off", kind="light")
    bulbs += tw(sid, "bulbs", L + 16, a, b, n=4, over=0.08, ease="in_out_cubic", why="on, and stays", kind="light")
    beat(sid, 98, L, "bulbs", "tween", "BULB 4: on (6 f), off (6 f), on", gag="G18", target=b)
    shot(sid, camera=cam(sid), actors={"bulbs": A(f0, bulbs), "cat": A(f0, [hold(f0, C)])})
    note(sid, f0, "all", "OPEN high from the string down to the doorway; the cat DEAD STILL the whole shot (no breath, no whisker twitch: frozen is the joke); soft push 1.00 -> 1.03")
    note(sid, L - 3, "bulbs", f"'TWO' (S {S(98)}): bulb 4 on {L - 4}-{L} (4 f in_out), held 6, off {L + 6}-{L + 10}, held off 2, on {L + 12}-{L + 16} and settles 8 % over 8 f; held {f1 - L - 16} f")
    need(sid, "bulbs lit_3 <-> lit_4_flicker (blend = bulb 4 glow, fast 3 f ramps); cat doorway_paw_up static")

def s24():
    sid = "24"; f0, f1 = fr(sid); L = B(101)
    a, b = st("phone_hover_34", "hero cross-legged on the bed, ball hand hovering over the phone, eyes on it", "hero"), st("phone_hover_dart", "same, the hovering hand pulled back toward the chest", "hero")
    e0, eL, eR = st("eyes_phone", "eye dots on the phone", "hero.eyes"), st("eyes_left", "eye dots darted left", "hero.eyes"), st("eyes_right", "eye dots darted right", "hero.eyes")
    C = st("doorway_paw_up_small", "cat in the doorway behind, small, paw still up", "cat")
    hero = [hold(f0, a), hold(f0, e0, "eyes")] + tw(sid, "hero", L, e0, eL, n=5, part="eyes", over=0.0, ease="in_out_cubic", why="'EV-erything': dart left", kind="eyes")
    hero += tw(sid, "hero", L + 10, eL, eR, n=6, part="eyes", over=0.0, ease="in_out_cubic", why="dart right", kind="eyes")
    hero += tw(sid, "hero", L + 22, a, b, n=10, over=0.03, why="the hovering hand pulls back")
    hero += tw(sid, "hero", L + 40, eR, e0, n=6, part="eyes", over=0.0, why="eyes back to the phone", kind="eyes")
    beat(sid, 101, L, "hero", "tween", "eyes dart left, then right; the hand pulls back", part="eyes", target=eL)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[2475, L + 48]), "cat": A(f0, [hold(f0, C)])},
         loops=[breath("hero", f0, f1, 3.0, 120)])
    note(sid, f0, "all", "OPEN eye-level 3/4: hand hovering over the phone; breath; one blink at 2475; the cat behind frozen; soft push 1.00 -> 1.04")
    note(sid, L - 4, "hero.eyes", f"'EV-erything' (S {S(101)}): eyes dart left {L - 5}-{L} (5 f in_out: a quick pupil slide), right {L + 4}-{L + 10}; the hand pulls back {L + 12}-{L + 22} (10 f in_out); eyes back to the phone {L + 34}-{L + 40}; blink {L + 60}")
    need(sid, "hero phone_hover_34 -> phone_hover_dart (blend: the hand back on its arc) + eyes part eyes_phone/left/right (eyes.blend = pupil slide) + blinks + breath; cat doorway_paw_up_small static")

def s25():
    sid = "25"; f0, f1 = fr(sid); L = G(103)
    a, b = st("send_determined", "hero close, phone-glow from below, thumb over the phone, determined", "hero"), st("regret", "same, the hand dipped (pressed), face to regret", "hero")
    hero = [hold(f0, a), K(f0, sweat=0.0)] + tw(sid, "hero", L, a, b, n=8, over=0.03, ease="out_cubic", why="'TEXT': press, then regret")
    hero += chan(sid, "hero", "sweat", L + 6, L + 18, 0.0, 1.0, "in_out_cubic", "one sweat drop eases on and slides 20 px")
    beat(sid, 103, L, "hero", "tween", "press: the hand dips, the face swaps to regret (minor gag)", gag="G19b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero)}, loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN close, lit from below, determined; soft push 1.00 -> 1.04; no blink (shock)")
    note(sid, L - 8, "hero", f"'TEXT' (S {S(103)}): press + regret {L - 8}-{L} (8 f out_cubic, settle 3 %); a sweat drop eases on and slides 20 px {L + 6}-{L + 18}; held {f1 - L - 18} f")
    need(sid, "hero send_determined -> regret (blend: hand dip, face) + sweat (0-1: drop alpha and 20 px slide down the temple)")

def s26():
    sid = "26"; f0, f1 = fr(sid); Lc = G(108); Lk = G(110)
    H = st("phone_center_high", "hero cross-legged with the phone, from high above", "hero")
    hc, hl, hr = st("head_center", "his head looking at the phone", "hero.head"), st("head_left", "his head turned to the ring's left side", "hero.head"), st("head_right", "his head turned to the bottom right (the skeleton)", "hero.head")
    R = st("ring", "the ten clone endings around the bed, each drawn at its place (c1..c9 clockwise, c10 the skeleton bottom right)", "clones")
    STATES[R]["what"] += " (shot list 'none' at the cut = all c* 0)"
    cl = [K(f0, drawing=R, drawing_b=R, blend=0.0, **{"c%d" % k: 0.0 for k in range(1, 11)})]
    for k in range(1, 10):
        Lk_ = Lc + 3 * (k - 1); cl += chan(sid, "clones", "c%d" % k, Lk_ - 6, Lk_, 0.0, 1.0, "in_out_cubic", f"clone {k} appears (alpha + 14 px rise)", kind="appear")
    cl += chan(sid, "clones", "c10", Lk - 8, Lk, 0.0, 1.0, "in_out_cubic", "clone 10, the SKELETON, appears last", kind="appear")
    hero = [hold(f0, H), hold(f0, hc, "head")] + tw(sid, "hero", Lc + 14, hc, hl, n=10, part="head", over=0.0, why="looks round at the clones", kind="eyes")
    hero += tw(sid, "hero", Lk + 3, hl, hr, n=10, part="head", over=0.0, why="and to the skeleton (react 3 f)", kind="eyes")
    beat(sid, 108, Lc, "clones", "chan", "clones 1-9 appear clockwise, 3 f apart, first on 'TEN'", gag="G20", ch="c1", v=1.0)
    beat(sid, 110, Lk, "clones", "chan", "clone 10, the skeleton, appears last", gag="G20", ch="c10", v=1.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "clones": A(f0, cl)}, loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN almost top-down: the hero alone with the phone; soft pull 1.03 -> 1.00 as the ring fills; no blink (dread)")
    note(sid, Lc - 6, "clones", f"'TEN' (S {S(108)}): clones 1-9 appear clockwise, landing {Lc}, {Lc + 3} ... {Lc + 24} (each c_k 0 -> 1 over 6 f in_out = alpha 0 -> 1 and a 14 px rise; NO size pop, lead rule; the Director's 4 f spacing became 3 f so the ring is full before 'endings')")
    note(sid, Lk - 8, "clones", f"'EN-dings' (S {S(110)}): the skeleton appears {Lk - 8}-{Lk} (8 f, the slowest, alone after a 4 f gap); held {f1 - Lk} f")
    note(sid, Lc + 4, "hero.head", f"his head turns to the ring {Lc + 4}-{Lc + 14}, and to the skeleton {Lk - 7}-{Lk + 3}")
    need(sid, "hero phone_center_high + head part head_center/left/right (head.blend = yaw) + breath; clones ring reads c1..c10 (0-1 each: alpha = c, dy = (1 - c) x 14 px upward rise, no scale)")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = G(112)
    H = st("facedown_pillow_profile", "hero face-down in the pillow, mattress-level right profile", "hero")
    Ph = st("facedown", "phone face-down on the mattress (reads buzz 0-1: lines and a 2 px jitter)", "phone")
    ph = [hold(f0, Ph), K(f0, buzz=0.0)] + chan(sid, "phone", "buzz", L - 2, L, 0.0, 1.0, "out_cubic", "'ex-HAUST-ing': buzz on", kind="appear")
    ph += chan(sid, "phone", "buzz", L + 10, L + 14, 1.0, 0.0, "in_cubic", "buzz off", kind="appear")
    beat(sid, 112, L, "phone", "chan", "the phone buzzes 12 f beside him; he does not move (minor gag)", gag="G20b", minor=True, ch="buzz", v=1.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)]), "phone": A(f0, ph)},
         loops=[breath("hero", f0, f1, 3.0, 120), loop("actor:phone", "dx", L - 2, L + 14, 2.0, 4, why="buzz jitter 2 px, 4 f period (a sine, not random)")])
    note(sid, f0, "all", "OPEN mattress-level: face in the pillow; breath only; soft pull 1.03 -> 1.00")
    note(sid, L - 2, "phone", f"'ex-HAUST-ing' (S {S(112)}): buzz lines on {L - 2}-{L}, the phone jitters 2 px on a 4 f sine {L - 2}-{L + 14}, lines off {L + 10}-{L + 14}; he never moves; held {f1 - L - 14} f")
    need(sid, "hero facedown_pillow_profile + breath; phone facedown reads buzz (0-1 buzz lines) and dx (px jitter)")

def s28():
    sid = "28"; f0, f1 = fr(sid)
    H = st("window_profile_calm", "hero calm left profile at the night window", "hero")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H), K(f0, lids=0.0)] + slowblink(f0 + 26, 6, 2, 6, "one slow blink"))},
         loops=[breath("hero", f0, f1, 3.0, 150)])
    note(sid, f0, "all", "QUIET. OPEN calm profile at the window; breath 3 px (150 f); soft push 1.00 -> 1.02")
    note(sid, f0 + 26, "hero", f"one slow blink {f0 + 26}-{f0 + 40} (6 down, 2 shut, 6 up)")
    need(sid, "hero window_profile_calm reads lids (0-1) + breath")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = B(121)
    H = st("soft_behind_glass", "window corner insert: spider thread with a dew drop, his soft face beyond the glass", "hero")
    beat(sid, 121, L, "light", "light", "the drop catches the light: a small glint grows (12 f)", ch="glint", v=1.0)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [hold(f0, H)])}, light=[dict(f=f0, glint=0.0), dict(f=L - 12, glint=0.0), dict(f=L, glint=1.0, ease="in_out_cubic")],
         loops=[breath("hero", f0, f1, 2.0, 150), loop("bg:thread", "sway", f0, f1, 1.0, 180, why="the thread and drop sway 1-2 px")])
    note(sid, f0, "all", "QUIET. OPEN on the drop; the thread sways (180 f); his face breathes softly; soft push 1.00 -> 1.03")
    note(sid, L - 12, "light", f"'MISS' (S {S(121)}, hedge): glint 0 -> 1 {L - 12}-{L} (in_out, no overshoot); held {f1 - L} f")
    need(sid, "hero soft_behind_glass + breath; light glint (0-1); bg thread sway (-1..1)")

# ====================================================================== #1 ALONE 30-38 (C)
def s30():
    sid = "30"; f0, f1 = fr(sid); L = G(124)
    a, b = st("rear34_lookup", "cat on the bed from behind 3/4, head up at the bulbs, tilted right", "cat"), st("tilt_confused", "same, head tilted the other way (confused)", "cat")
    Bu = st("lit_4", "bulbs 1-4 lit, bulb 5 dark", "bulbs")
    cat = [hold(f0, a)] + tw(sid, "cat", L, a, b, n=10, over=0.03, why="'ONE': the head tilts the other way")
    beat(sid, 124, L, "cat", "tween", "the cat's head tilts the other way: bulb 5 stayed dark (minor gag)", gag="G21b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"cat": A(f0, cat), "bulbs": A(f0, [hold(f0, Bu)])},
         loops=[breath("cat", f0, f1, 2.0, 120), loop("actor:cat", "tail.rot", f0, f1, 6.0, 48, why="tail flick")])
    note(sid, f0, "all", "OPEN low behind the cat, head up at the string (bulb 5 dark); tail flick 6 deg (48 f); soft push 1.00 -> 1.03 up toward bulb 5")
    note(sid, L - 10, "cat", f"'ONE' (S {S(124)}): head tilts the other way {L - 10}-{L} (10 f in_out, settle 3 %: minor gag, small); held {f1 - L} f")
    need(sid, "cat rear34_lookup -> tilt_confused (blend = head roll) + tail.rot + breath; bulbs lit_4 static")

def s31():
    sid = "31"; f0, f1 = fr(sid); L = G(128)
    h0, h1 = st("party_cup_34", "hero squeezed in the middle with a cup, polite smile", "hero"), st("smile_strain", "same, the smile strained wider", "hero")
    f10, f11 = st("laugh_34", "friend 1 (curly red, coral) laughing, 3/4", "friend1"), st("lean_laugh", "friend 1 leaning in right next to his face, laughing", "friend1")
    F2, F3, F4 = st("chat_profile", "friend 2 (green beanie) chatting, profile", "friend2"), st("chat_34", "friend 3 (high bun) chatting, 3/4", "friend3"), st("shoulder_cut", "friend 4 shoulder, cut by the frame edge... as a soft near shape only", "friend4")
    mo = [st("chat_mouth_a", "friend mouth shut", "friend*.mouth"), st("chat_mouth_b", "friend mouth open", "friend*.mouth")]
    fr1 = [hold(f0, f10)] + tw(sid, "friend1", L, f10, f11, n=12, wind=0.06, wn=6, over=0.04, why="'a-LONE': leans in laughing")
    hero = [hold(f0, h0)] + tw(sid, "hero", L + 2, h0, h1, n=8, over=0.03, why="his smile strains (react 2 f)")
    beat(sid, 128, L, "friend1", "tween", "friend 1 leans in laughing right next to his face", gag="G22", target=f11)
    beat(sid, 128, L + 2, "hero", "tween", "his smile strains wider (react)", target=h1, react=True, anchored=False)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[3100]), "friend1": A(f0, fr1),
                                       "friend2": A(f0, [hold(f0, F2), K(f0, **{"mouth.drawing": mo}, cycle_on=6)], on=3),
                                       "friend3": A(f0, [hold(f0, F3), K(f0 + 9, **{"mouth.drawing": mo}, cycle_on=6)], on=3), "friend4": A(f0, [hold(f0, F4)], on=3)},
         loops=[breath("hero", f0, f1, 2.0, 120), zloop("actor:friend1", "dy", f0, L - 18, 3.0, 16, why="laugh bob"), loop("actor:friend1", "dy", L + 8, f1, 3.0, 16, why="laugh bob")])
    note(sid, f0, "all", "OPEN squeezed in the middle; friends 2 and 3 chat (mouth 2 drawings, 6 f each, on threes), friend 1 laughs (3 px bob, 16 f); soft push 1.00 -> 1.04 (the walls closing)")
    note(sid, L - 18, "friend1", f"'a-LONE' (S {S(128)}): wind-up {L - 18}-{L - 12}, leans in {L - 12}-{L} (12 f in_out), settle 4 %; laugh bob resumes {L + 8}")
    note(sid, L - 6, "hero", f"his smile strains {L - 6}-{L + 2} (react, 8 f); one blink at 3100; held {f1 - L - 2} f")
    need(sid, "hero party_cup_34 -> smile_strain (blend: mouth corners, brows) + blink + breath; friend1 laugh_34 -> lean_laugh (blend: lean on the hip arc) + dy; friend2/3 mouth part chat_mouth_a/_b cycle (on threes); friend4 static")

def s32():
    sid = "32"; f0, f1 = fr(sid); L = G(130)
    h1, h2, h3 = (st("hood_open_close", "hood stage 1: hood up, open, ball hands on the mustard drawstrings", "hero"),
                  st("hood_half", "hood stage 2: drawstrings half pulled, hood closing round the face", "hero"),
                  st("hood_shut", "hood stage 3: pulled shut, only the nose shows", "hero"))
    hero = [hold(f0, h1)] + tw(sid, "hero", L - 8, h1, h2, n=8, over=0.0, why="pull 1") + tw(sid, "hero", L, h2, h3, n=8, over=0.04, why="'DRAIN': pull 2, shut")
    beat(sid, 130, L, "hero", "tween", "the hood pulled shut: only the nose shows", gag="G23", target=h3)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero)}, loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN close low 3/4, hands on the drawstrings; soft push 1.00 -> 1.04")
    note(sid, L - 16, "hero", f"'DRAIN' (S {S(130)}): stage 1 -> 2 {L - 16}-{L - 8}, 2 -> 3 {L - 8}-{L} (8 f each, one continuous pull; the Director's three stages 8 f apart, landing the SHUT on the stress), settle 4 %; nose-only held {f1 - L} f")
    need(sid, "hero hood_open_close -> hood_half -> hood_shut (blend: drawstrings and hood edge; hands on the strings at every blend) + breath")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = G(134); Lb = S(135); USED.add(135)
    H = st("sofa_blanket_high34", "hero reclined under a blanket on the sofa, high 3/4", "hero")
    C = st("cushion_curl", "cat curled on its own cushion", "cat")
    a, b = st("lit_4_home", "bulbs 1-4 lit, bulb 5 dark (sofa corner view)", "bulbs"), st("charge_5", "bulb 5 at full charge (blend = charge level)", "bulbs")
    STATES[a]["what"] += " (shot list id lit_4)"
    bulbs = [hold(f0, a)] + tw(sid, "bulbs", L + 22, a, b, n=36, over=0.06, ease="linear", why="'CHAR-ges': bulb 5 fills from dark to full, steadily", kind="light")
    cat = [hold(f0, C), K(f0, lids=0.0)] + slowblink(Lb, 6, 2, 6, "'YOU': the cat's slow blink")
    hero = [hold(f0, H), K(f0, lids=0.0)] + slowblink(Lb + 4, 6, 2, 6, "his slow blink, 4 f behind the cat")
    beat(sid, 134, L, "bulbs", "chanb", "bulb 5 starts to charge (linear 36 f: visible from the vowel, full on the hold)", gag="G24")
    beat(sid, 135, Lb + 6, "cat", "chan", "shared slow blink: the cat shut 6 f after the vowel, the hero 4 f behind", ch="lids", v=1.0, anchored=False)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "cat": A(f0, cat), "bulbs": A(f0, bulbs)},
         loops=[breath("hero", f0, f1, 3.0, 150), breath("cat", f0, f1, 2.0, 150, phase=1.5)])
    note(sid, f0, "all", "OPEN high over the sofa: home, blanket, the cat on its cushion, bulb 5 dark; soft pull 1.03 -> 1.00")
    note(sid, L - 14, "bulbs", f"'CHAR-ges' (S {S(134)}, hedge): bulb 5 fills {L - 14}-{L + 22} (blend 0 -> 1 LINEAR over 36 f, steady like a battery: already visible on the vowel; the Director's ease-in would sit dark for 15 f), glow settles 6 % 8 f")
    note(sid, Lb, "cat + hero", f"'YOU' (S {Lb}, check word): the cat's slow blink {Lb}-{Lb + 14} (6 down, 2 shut, 6 up), his {Lb + 4}-{Lb + 18}; nothing after, {f1 - Lb - 18} f to the cut")
    need(sid, "hero sofa_blanket_high34 reads lids + breath; cat cushion_curl reads lids + breath; bulbs lit_4_home -> charge_5 (blend = bulb 5 charge 0-1, may reach 1.06)")

def s34():
    sid = "34"; f0, f1 = fr(sid); Lt = B(138); L = G(141)
    H = st("party_high_cup", "hero with a cup, the party from high", "hero")
    fc = st("high_chat", "a friend chatting, from high (each friend in their own colours)", "friend*")
    wv = st("wave_leave", "friend 4 turned toward the door, waving back", "friend4")
    wk = [st("f4_walk_a", "friend 4 walking to the door from high: contact a", "friend4"), st("f4_walk_b", "friend 4 walking: contact b", "friend4")]
    f4 = [hold(f0, fc), K(f0, dx=0.0)] + tw(sid, "friend4", L, fc, wv, n=10, over=0.03, why="'SMART-er': waves and turns to go")
    f4 += [K(L + 8, ease="step", drawing=wk, cycle_on=8)] + chan(sid, "friend4", "dx", L + 8, f1 - 1, 0.0, -110.0, "linear", "walks toward the door")
    beat(sid, 138, Lt, "tag_li", "overlay", "source tag slides in (10 f)")
    beat(sid, 141, L, "friend4", "tween", "friend 4 waves and starts for the door (minor gag)", gag="G25a", minor=True, target=wv)
    acts = {"hero": A(f0, [hold(f0, H)]), "friend4": A(f0, f4)}
    for k in (1, 2, 3): acts["friend%d" % k] = A(f0, [hold(f0, fc)], on=3)
    shot(sid, camera=cam(sid), actors=acts, overlays=[tag_in(sid, "tag_li", Lt)],
         loops=[breath("hero", f0, f1, 1.5, 120)] + [loop("actor:friend%d" % k, "dy", f0, f1, 1.5, 24 + 6 * k, phase=k, why="chat bob (on threes)") for k in (1, 2, 3)])
    note(sid, f0, "all", "OPEN high wide: the party, five figures; friends 1-3 chat (1.5 px bob on threes); soft push 1.00 -> 1.03")
    note(sid, Lt - 10, "tag_li", f"'STUD-y' (S {S(138)}): tag slides in {Lt - 10}-{Lt}; carried through 36")
    note(sid, L - 10, "friend4", f"'SMART-er' (S {S(141)}): waves and turns {L - 10}-{L} (minor gag), walks from {L + 8}: 2 drawings 8 f each, dx 0 -> -110 linear to the cut")
    need(sid, "hero party_high_cup + breath; friends 1-3 high_chat + dy (on threes); friend4 high_chat -> wave_leave (blend), then f4_walk_a/_b cycle + dx; tag_li slide")

def s35():
    sid = "35"; f0, f1 = fr(sid); L = G(145)
    a, b = st("smile_2_34L", "hero 3/4 front-left at the party, smile size 2", "hero"), st("smile_3", "same, smile size 3", "hero")
    ex = [st("f2_exit_a", "friend 2 walking past the lens, profile, waving: contact a", "friend2"), st("f2_exit_b", "contact b", "friend2")]
    STATES[ex[0]]["what"] += " (= exit_past_lens)"
    f2 = [K(f0, drawing=ex, cycle_on=8, dx=0.0), K(L - 9, ease="in_cubic", dx=-900.0, why="walks out past the lens to the left, clear as the smile starts")]
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=8, over=0.03, why="'HAP-pier': the smile steps up a size")
    beat(sid, 145, L, "hero", "tween", "as friend 2 clears the frame, his smile steps up (minor gag)", gag="G25b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[3522]), "friend2": A(f0, f2)}, overlays=[tag_carry(sid, "tag_li")],
         loops=[breath("hero", f0, f1, 2.0, 120), loop("actor:friend2", "dy", f0, L - 9, 2.0, 16, why="step bob")])
    note(sid, f0, "all", "OPEN medium: friend 2 already walking past the lens (2 drawings 8 f, dx 0 -> -900 in_cubic: speeding up as he passes close); tag carried; soft push 1.00 -> 1.03")
    note(sid, L - 8, "hero", f"'HAP-pier' (S {S(145)}): smile 2 -> 3 {L - 8}-{L} (8 f, settle 3 %), the friend out of frame from {L - 9}; held {f1 - L} f")
    need(sid, "hero smile_2_34L -> smile_3 (blend: mouth size) + blink + breath; friend2 f2_exit_a/_b cycle + dx, dy (a soft dark near shape)")

def s36():
    sid = "36"; f0, f1 = fr(sid); Lf = B(147); L = G(149)
    a, b = st("high_smile_3", "hero alone-ish from high, smile 3", "hero"), st("beam_cup_up", "beaming (smile 4), cup raised to no one", "hero")
    fc = "high_chat"; ed = st("exit_door", "friend turned to the door at the left, waving back", "friend*")
    wk = [st("door_walk_a", "friend walking to the door from high: contact a", "friend*"), st("door_walk_b", "contact b", "friend*")]
    def walker(aid, d):
        k = [hold(f0, fc), K(f0, dx=0.0, alpha=1.0)] + tw(sid, aid, Lf + d, fc, ed, n=10, over=0.0, why="turns to the door, waving")
        k += [K(Lf + d + 6, ease="step", drawing=wk, cycle_on=8)] + chan(sid, aid, "dx", Lf + d + 6, Lf + d + 30, 0.0, -160.0, "linear", "walks out of the door")
        k += chan(sid, aid, "alpha", Lf + d + 26, Lf + d + 30, 1.0, 0.0, "linear", "through the door (the door frame hides him)", kind="appear")
        return k
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=8, wind=0.06, wn=6, over=0.05, why="'a-ROUND': alone, beaming, cup up")
    beat(sid, 147, Lf, "friend1", "tween", "friends 1 and 3 turn and walk out of the door, waving", target=ed)
    beat(sid, 149, L, "hero", "tween", "alone: smile 4, the cup raised", gag="G25", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero), "friend1": A(f0, walker("friend1", 0)), "friend3": A(f0, walker("friend3", 4))},
         overlays=[tag_carry(sid, "tag_li")], loops=[breath("hero", f0, f1, 1.5, 120)])
    note(sid, f0, "all", "OPEN 34's camera: two friends left chatting, the hero smiling; tag carried; soft pull 1.03 -> 1.00 (the empty room)")
    note(sid, Lf - 10, "friend1 + friend3", f"'FEW-er' (S {S(147)}): friend 1 turns {Lf - 10}-{Lf}, friend 3 4 f later; each walks 160 px to the door (2 drawings 8 f) and is gone by {Lf + 30} / {Lf + 34}")
    note(sid, L - 14, "hero", f"'a-ROUND' (S {S(149)}): wind-up {L - 14}-{L - 8}, beam + cup up {L - 8}-{L}, settle 5 %; held {f1 - L} f")
    need(sid, "hero high_smile_3 -> beam_cup_up (blend: cup arm on its arc, mouth) + breath; friend1/friend3 high_chat -> exit_door (blend), door_walk_a/_b cycle, dx, alpha (0 = through the door)")

def s37():
    sid = "37"; f0, f1 = fr(sid)
    wr = [st("desk_write_34R_window", "hero at the desk through the window, writing: drawing a", "hero"), st("desk_write_b", "writing drawing b", "hero")]
    C = st("sill_asleep", "cat asleep on the inside sill, side", "cat")
    shot(sid, camera=cam(sid), actors={"hero": A(f0, [K(f0, drawing=wr, cycle_on=6)]), "cat": A(f0, [hold(f0, C)])},
         loops=[breath("hero", f0, f1, 2.0, 150), breath("cat", f0, f1, 2.0, 150, phase=2.0)])
    note(sid, f0, "all", "QUIET. OPEN from the neighbour's side at blue hour; writing 2 drawings 6 f each (on threes); breaths; soft push 1.00 -> 1.03. No beat")
    need(sid, "hero desk_write_34R_window / desk_write_b cycle + breath; cat sill_asleep + breath")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = B(158)
    wr = [st("write_profile_R", "hero close right profile writing: drawing a", "hero"), st("write_profile_R_b", "writing drawing b", "hero")]
    sm = st("smile_small", "pencil stopped, a small smile", "hero")
    hero = [K(f0, drawing=wr, cycle_on=4, drawing_b=wr[0], blend=0.0), K(L - 12, ease="step", drawing=wr[0])] + tw(sid, "hero", L, wr[0], sm, n=12, over=0.0, why="'SI-lence': the pencil stops, a small smile")
    beat(sid, 158, L, "hero", "tween", "the pencil stops and a small smile comes (quiet)", target=sm)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[3780])}, loops=[breath("hero", f0, f1, 2.0, 150)])
    note(sid, f0, "all", "QUIET. OPEN close profile writing (2 drawings 4 f), the five bulbs soft behind; soft push 1.00 -> 1.02")
    note(sid, L - 12, "hero", f"'SI-lence' (S {S(158)}): writing stops on drawing a {L - 12}; smile {L - 12}-{L} (12 f in_out, no overshoot); held {f1 - L} f")
    need(sid, "hero write_profile_R / write_profile_R_b cycle -> smile_small (blend: pencil lifts, mouth) + blink + breath")

# ====================================================================== OUTRO 39-42
def s39():
    sid = "39"; f0, f1 = fr(sid); L = B(161)
    a, b = st("address_turn_34R", "hero on the chair turned to the lens, 3/4 front-right", "hero"), st("address_bulbs", "same, ball hand lifted up at the bulbs", "hero")
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=10, wind=0.05, wn=6, over=0.04, why="'MAN-y': hand up at the bulbs")
    beat(sid, 161, L, "hero", "tween", "the ball hand lifts up at the bulbs", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[3944], mouth=talk(sid, "hero", f0, f1))}, loops=[breath("hero", f0, f1, 3.0, 120)])
    note(sid, f0, "all", "OPEN turned to the lens (the turn is the cut); mouth with the voice (the address); soft push 1.00 -> 1.03 about (600, 600)")
    note(sid, L - 16, "hero", f"'MAN-y' (S {S(161)}, check word): wind-up {L - 16}-{L - 10}, hand up {L - 10}-{L}, settle 4 %; one blink 3944")
    need(sid, "hero address_turn_34R -> address_bulbs (blend: arm on its arc) + mouth + blink + breath")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = B(171)
    a, b = st("lookup_high_34L", "hero from above looking up at the lens", "hero"), st("gesture_down", "same, ball hand gesturing down (stops at y 1200), eyes on the lens", "hero")
    hero = [hold(f0, a)] + tw(sid, "hero", L, a, b, n=10, over=0.04, why="'COM-ments': gestures down to the comments")
    beat(sid, 171, L, "hero", "tween", "the ball hand gestures down to the comments", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[3996], mouth=talk(sid, "hero", f0, f1))}, loops=[breath("hero", f0, f1, 3.0, 120)])
    note(sid, f0, "all", "OPEN from above, looking up; mouth with the voice; soft push 1.00 -> 1.03")
    note(sid, L - 10, "hero", f"'COM-ments' (S {S(171)}): hand down {L - 10}-{L} (10 f in_out, settle 4 %); eyes stay on the lens; blink 3996")
    need(sid, "hero lookup_high_34L -> gesture_down (blend: arm on its arc; the hand must stop at y 1200, above the caption band's lower half) + mouth + blink + breath")

def s41():
    sid = "41"; f0, f1 = fr(sid); L = B(177)
    a, b = st("close_34R_lens", "hero close 3/4 front-right, eyes to the lens", "hero"), st("turn_left", "same, head turned to screen left (about 40 deg yaw)", "hero")
    e0, e1 = st("eyes_lens", "eye dots to the lens", "hero.eyes"), st("eyes_screen_left", "eye dots slid to screen left", "hero.eyes")
    hero = [hold(f0, a), hold(f0, e0, "eyes")] + tw(sid, "hero", L - 7, e0, e1, n=6, part="eyes", over=0.0, why="eyes lead", kind="eyes")
    hero += tw(sid, "hero", L, a, b, n=10, over=0.03, why="'FRIEND': the head follows the eyes")
    beat(sid, 177, L, "hero", "tween", "eyes slide left (3 f lead), the head turns to screen left", target=b)
    shot(sid, camera=cam(sid), actors={"hero": A(f0, hero, blinks=[4086], mouth=talk(sid, "hero", f0, f1))}, loops=[breath("hero", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN close, eyes to the lens; mouth with the voice; soft push 1.00 -> 1.02; blink 4086")
    note(sid, L - 13, "hero", f"'FRIEND' (S {S(177)}): eyes slide left {L - 13}-{L - 7} (start 3 f before the head), head turns {L - 10}-{L} (10 f in_out, settle 3 %); held {f1 - L} f")
    need(sid, "hero close_34R_lens -> turn_left (blend = head yaw) + eyes part eyes_lens -> eyes_screen_left + mouth + blink + breath")

def s42():
    sid = "42"; f0, f1 = fr(sid); L = G(181)
    ch = [st("throne_chatter_34L", "cat on the clothes summit at night, 3/4 front-left, jaw shut, eyes on the owl", "cat"), st("throne_chatter_open", "same, jaw open (chatter)", "cat")]
    el = st("eyes_lens_blink", "same cat, jaw shut, pupils slid to the lens (blinks via lids)", "cat")
    O = st("sill_front34", "owl on the outside sill, front 3/4, small through the glass", "owl")
    cat = [K(f0, drawing=ch, cycle_on=3, lids=0.0), K(L - 10, ease="step", drawing=ch[0], drawing_b=ch[0], blend=0.0, why="the chatter stops, jaw shut")]
    cat += tw(sid, "cat", L, ch[0], el, n=10, over=0.0, why="'FIVE': eyes slide to the lens", kind="eyes") + slowblink(L + 4, 6, 2, 6, "the slow blink at us")
    extra = []
    beat(sid, 181, L, "cat", "tween", "the cat's eyes slide to the lens, then the slow blink; dead still to the card", gag="G26", target=el)
    cm = [dict(f=f0, cx=480, cy=700, scale=1.0), dict(f=L + 18, scale=1.025, ease="out_cubic")]
    shot(sid, camera=cm, actors={"cat": A(f0, cat), "owl": A(f0, [hold(f0, O)], blinks=[4170])})
    note(sid, f0, "all", f"OPEN low up at the throne: the cat chattering at the owl (2 drawings 3 f); camera push 1.00 -> 1.025 out_cubic {f0}-{L + 18}, then LOCKED (deadpan): nothing moves from {L + 18} to the card ({END - L - 18} f)")
    note(sid, L - 10, "cat", f"'FIVE' (S {S(181)}): the chatter stops (jaw shut) {L - 10}; eyes slide to the lens {L - 10}-{L}; slow blink {L + 4}-{L + 18} (6 down, 2 shut, 6 up); then dead still")
    note(sid, 4170, "owl", "one blink (before the beat)")
    need(sid, "cat throne_chatter_34L / throne_chatter_open cycle -> eyes_lens_blink (blend = pupils to the lens) + lids (0-1); owl sill_front34 + blink")

FUNCS = [globals()["s%d" % k] for k in range(1, 43)]
for fn in FUNCS: fn()

ALL = {k: shots[k] for k in ORDER if k in shots}
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-09",
            rules="small changes = eased in-betweens of named states (drawing -> drawing_b, blend 0 -> 1, in_out_cubic 8-14 f; eye slides 4-12 f; "
                  "paw strikes 6 f in_cubic; lights 3-6 f; wind-up = blend dips below 0; settle = snap on blend 3-8 %); big changes = the Director's cuts; "
                  "all actors on ones; cycles 3-8 f a drawing; mouths on a 2-frame grid; gags land S+1 on the stressed vowel, other beats S-1; "
                  "minor gags subtle and 24 f+ from main gags; no size pops, no shake, hard cuts only; end = the standard end card (no beats)")
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- checks through the real timeline, every frame
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = [w for w in tl.warn if "not in the shot list" not in w]
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
def rest(a, pre):
    d, db, bl = a.get(pre + "drawing"), a.get(pre + "drawing_b"), a.get(pre + "blend")
    if isinstance(d, list) or d is None: return None
    bl = 0.0 if bl is None else bl
    if bl <= 1e-9: return ("rest", d)
    if bl >= 1 - 1e-9: return ("rest", db)
    return ("mid", d, db)
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None
    if b["kind"] == "tween":
        pre = (b["part"] + ".") if b["part"] else ""
        for f in range(max(f0, b["L"] - 8), f1):
            a = ast(sid, b["actor"], f)
            ov_ = next((t["over"] for t in TWEENS if t["sid"] == sid and t["actor"] == b["actor"] and t["part"] == b["part"] and t["b"] == b["target"] and t["L"] == b["L"]), 0.0)
            r_ = rest(a, pre)
            if ov_ and a.get(pre + "drawing_b") == b["target"] and (a.get(pre + "blend") or 0) >= 1 + ov_ - 0.002: got = f; break      # the overshoot peak = the arrival
            if not ov_ and r_ and r_[0] == "rest" and r_[1] == b["target"]: got = f; break
    elif b["kind"] == "chan":
        for f in range(max(f0, b["L"] - 14), f1):
            v = ast(sid, b["actor"], f).get(b["ch"])
            if v is not None and abs(v - b["v"]) < 1e-3: got = f; break
    elif b["kind"] == "chanb":
        for f in range(max(f0, b["L"] - 14), f1):
            if (ast(sid, b["actor"], f).get("blend") or 0) >= 0.38: got = f; break
    elif b["kind"] == "light":
        for f in range(max(f0, b["L"] - 14), f1):
            if tl.state(f)["light"].get(b["ch"], 0) >= 0.999 * (b["v"] or 1): got = f; break
    elif b["kind"] == "overlay":
        got = next((f for f in range(max(f0, b["L"] - 14), f1) if tl.state(f)["overlays"][b["actor"]].get("p", 0) >= 0.999), None)
    else: got = b["L"]
    S_ = b["S"]
    if not b["anchored"]: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["gag"]: lo, hi = S_, S_ + 3
    elif b["react"]: lo, hi = S_ - 3, S_ + 4
    else: lo, hi = S_ - 3, S_ + 1
    if b["kind"] == "chanb": lo, hi = S_, S_ + 3
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"], minor=b["minor"],
                     what=b["what"], anchored=b["anchored"], ok=got is not None and lo <= got <= hi))
bad_land = [x for x in land if not x["ok"]]
# minor gags vs main gags
gl = [x for x in land if x["gag"] and x["gag"] != "bulb"]
minor_close = [(m["shot"], m["gag"], m["shown"], g["shot"], g["gag"], g["shown"]) for m in gl if m["minor"] for g in gl if not g["minor"] and m["shown"] and g["shown"] and abs(m["shown"] - g["shown"]) < 24]
cut_gags = {"G3": 188, "G13": 1712, "G16": 2082}
minor_close += [(m["shot"], m["gag"], m["shown"], "cut", k, v) for m in gl if m["minor"] and m["shown"] for k, v in cut_gags.items() if abs(m["shown"] - v) < 24]
# every frame: evaluation, rest-state continuity, blend steps, still runs, size keys
errors, jumps, bigsteps, stills = [], [], [], []
cycles = {(sid, aid, ch[:-len("drawing")]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] for ch, v in k.items() if ch.endswith("drawing") and isinstance(v, list)}
last = {}; prev = None; run = 0; pid = None; px_steps = []
def sig(st_):
    cm = st_["camera"]; parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in cm.items()))]
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    for oid, o in sorted(st_["overlays"].items()): parts.append((oid, tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(o.items()) if k != "since_in" and not isinstance(v, dict))))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str(st_["bg"]))
    return parts
prevst = None
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); continue
    if f >= END: continue
    sid = str(st_["id"])
    for aid, a in st_["actors"].items():
        pres = {""} | {k[:-len("drawing")] for k in a if k.endswith(".drawing")}
        for pre in pres:
            key = (sid, aid, pre); r = rest(a, pre); bl = a.get(pre + "blend")
            if key in last and last[key][0] == f - 1 and (sid, aid, pre) not in cycles:
                pr = last[key][1]
                if r and pr and r[0] == "rest" and pr[0] == "rest" and r[1] != pr[1]: jumps.append((sid, aid, pre or "-", f, pr[1], r[1]))
                if r and pr and r[0] == "mid" and pr[0] == "rest" and pr[1] not in (r[1], r[2]): jumps.append((sid, aid, pre or "-", f, pr[1], r[1:]))
                pbl = last[key][2]
                if isinstance(bl, float) and isinstance(pbl, float) and abs(bl - pbl) > 0.5 and a.get(pre + "drawing_b") == last[key][3]: bigsteps.append((sid, aid, pre or "-", f, round(pbl, 3), round(bl, 3)))
            last[key] = (f, r, bl, a.get(pre + "drawing_b"))
        if prevst and str(prevst["id"]) == sid and aid in prevst["actors"]:
            pa = prevst["actors"][aid]
            for ch in ("dx", "dy"):
                d = abs((a.get(ch) or 0) - (pa.get(ch) or 0))
                if d > 70: px_steps.append((sid, aid, ch, f, round(d, 1)))
    s = sig(st_)
    if prev is not None and s == prev and sid == pid: run += 1
    else:
        if run >= 20: stills.append((pid, f - run - 1, f - 1, run + 1))
        run = 0
    prev, pid, prevst = s, sid, st_
LAD = dict(pose=(8, 14), eyes=(4, 12), strike=(4, 8), light=(3, 40))
tw_len = [(t["sid"], t["actor"], t["part"], t["kind"], t["n"]) for t in TWEENS if not (LAD[t["kind"]][0] <= t["n"] <= LAD[t["kind"]][1])]
edge = []
for t in TWEENS + MOVES:
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] < 24: edge.append((t["sid"], t["actor"], t.get("part") or t.get("ch") or "-", t["start"], "starts lf %d / %d before the cut" % (t["start"] - f0, f1 - t["start"])))
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
mouth_shots = sorted({sid for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() if Aa.get("mouth")}, key=int)
quiet_over = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS if t["sid"] in ("28", "29", "37", "38") and (t["over"] or t["wind"])]
minor_loud = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS for b in BEATS if b["minor"] and b["sid"] == t["sid"] and b["L"] == t["L"] and (t["wind"] or t["over"] > 0.03)]
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"]))
            for t in TWEENS:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["L"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), gags=len([b for b in BEATS if b["gag"] and b["gag"] != "bulb"]), tweens=len(TWEENS), moves=len(MOVES),
              states=len(STATES), states_added=sorted(i for i, d in STATES.items() if d["add"]), landing_problems=bad_land, minor_gag_within_24f_of_main=minor_close,
              minor_gags_not_subtle=minor_loud, frames_evaluated=TOTAL, evaluation_errors=errors[:5], undeclared_jumps=jumps[:40], blend_steps_over_0_5=bigsteps[:40],
              px_steps_over_70=px_steps[:40], tween_lengths_off_ladder=tw_len, edge_moves=edge, size_keys_on_actors=size_keys, shake_shots=shake_shots,
              mouth_shots=mouth_shots, overshoot_in_quiet=quiet_over, blinks_badly_placed=blink_bad, still_runs_20f=stills, timeline_warnings=warns, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "states_added")}, indent=0, default=str, ensure_ascii=False))
print("ADD states:", len(report["states_added"]))

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for i, d in STATES.items(): by_shot.setdefault(d["shot"], []).append((d["who"], i, d["what"], d["add"]))
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-09", "",
      "From `work/choreo/make_beats_full.py`, which writes `beats_full.json` (read by `build/timeline.py`; set `GENIUS_BEATS` to it or leave the default) and "
      f"`work/choreo/selfcheck_full.json`. Shot list `shotlist_full.json` ({SLJ.get('version')}), voice v2, 4383 frames, end card from {END}. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **Named states.** Every pose is a named state (ids per shot below; ids the Director gave are kept, new ones are marked ADD). `st['actors'][id]` carries `drawing`, "
      "`drawing_b`, `blend`; parts carry the same with a prefix (`eyes.drawing`, `head.blend`, `hand.drawing`). **Draw the state's PARAMETERS interpolated:** "
      "`params = lerp(state[drawing], state[drawing_b], blend)` (arm shoulder/elbow/hand points, head yaw/pitch, lids, pupils, mouth corners, paw, hood edge, glow), "
      "so every in-between travels on the rig's own arcs. `blend` runs about -0.08 (wind-up: past A, away from B) to 1.08 (settle: past B); extrapolate, do not clamp. "
      "When `drawing == drawing_b`, draw it as is. A list in `drawing` is a cycle the timeline already resolves to one id per frame.",
      "- **Small changes** are these eased in-betweens: poses 8-14 f, eye slides and saccades 4-12 f, paw strikes 6 f (in_cubic), lights 3-6 f (bulb 5's charge 36 f). "
      "**Big changes** are the Director's cuts to new drawings; nothing here bends a figure across one.",
      "- **Ones.** Every actor is on ones (`on` 1): blend and every channel change every frame; draw at sub-pixel positions. Cycles (walks, scrub, chatter, scribble, writing) "
      "hold each drawing 3-8 f; mouths change on a 2-frame grid; background friends are on threes. If a parametric redraw is slow, cache each state pair at blend quantised to 1/48.",
      "- **dx, dy** are screen px added to the placed actor; there are NO size keys on any actor (no pops). `lids` 0 open .. 1 shut (slow blinks). `blink` True = shut (3 f). "
      "Loops are already added into their channels (`dy` breath 2-3 px on 120-150 f, `drool`, `paper.rot`, `keys.rot`, `tuft.rot`, `tail.rot`, `hand.rot`, `sock.dx`, `feathers`).",
      "- **Mouths** (4, 5, 6, 39, 40, 41): `mouth` is 'talk', 'open', 'o' or None (None = the drawing's own closed mouth), from the voice.",
      "- **Overlays**: draw when `on`; `p` = entrance progress 0-1 (slide from the left edge for tags, grow from the mouth for the bubble, fade for the time card), times `alpha`. "
      "Carried tags are static from the cut (no new entrance); every tag is off on the cut that ends its claim.",
      "- **Camera** through `scenelib.camera(c, st)`: soft drift on every shot; `pan_y` in 12 (tilt), the push to scale 6 in 16, the pull + rest in 17, the stop in 42; locked in 9 and 22. "
      "Light channels: `rays` (12), `dark` (16), `glint` (29). No shake anywhere.", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-13"), ("B", "Batch B - Artist B: shots 14-27 and 42"), ("C", "Batch C - Artist C: shots 28-41")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s['words']}\"   ({s['cam']})", "", "| actor / part | state id | what |", "|---|---|---|"]
        for who, i, what, add in by_shot.get(sid, []): MD.append(f"| {who} | `{i}`{' ADD' if add else ''} | {what} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Reads:** " + "; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## Changes from the Director's plan", "",
       "- Every beat moved from word start + 1 to the stressed vowel (+1 for gags, -1 for the rest); the table below gives both.",
       "- Swaps became eased in-betweens (lead rule: 8-14 f, no one-frame jumps); bulb snaps are 3-4 f glow ramps with an 8 f settle.",
       "- 9: hero B's slide 12 -> 18 f (63 px a frame at 12). 13: swipes at 1256 / 1274 / 1296 (vowel of 'EV-erywhere' and the loud 'where'), not 1250 / 1262 / 1281.",
       "- 12: the cat's ear twitch dropped (it fell after the cut and broke the hold). 23: the whisker twitch dropped (frozen is the joke).",
       "- 19: the eye glint moved from 'finally' to 'brain' (on 'finally' it was 18 f before the G16 cut; minor gags keep 24 f from main ones).",
       "- 26: clones appear by alpha + a 14 px rise, 3 f apart from 'TEN', not a 110 % pop 4 f apart (lead: no size pops; the ring must be full before 'endings').",
       "- 33: bulb 5 charges linearly over 36 f from 14 f before the vowel (the ease-in sat dark through the word). 42: the camera stops 18 f after the beat (dead still to the card).",
       "- Mouths added on the address to the lens (39-41).", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | Director's frame - 1 | how read |", "|---|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {WORDS[i]['f0']} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {(x['gag'] or '') + (' minor' if x['minor'] else '')} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section;", len(BEATS), "beats,", len(STATES), "states")
