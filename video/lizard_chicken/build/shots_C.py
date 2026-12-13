"""shots_C.py - Artist C, lizard_chicken: shots 33-52 (frames 3100-4935).
33-34 and 44-52 at the new bend (A's RiverWorld site 'new', A's lizard, hens and gate, read-only); 35-43 the people at a distance in C's own
places (cast_C.py: the street, the home, the office, the building) with A's person() and lizard_shadow() (read-only).
Tone: sincere from 'Psychologists' (35) on, no gags; G6b (the scan in 34) is cold, not funny.
Method (friends C): every drawing state is one finished picture (set planes + figure planes + the set's light pass + ONE fixed grade per
shot fitted on its reference state; neutral darks; one per-channel black level measured where the camera shows; edge rows lifted in the
shot's own shade colour), kept in build/cache_C/ (cutil_C.ShotBake). Per frame: the state from a LATCHED ladder (never a pop-back, never a
dissolve), whole sprites moved on eased paths, live rain inside the camera, the shot camera with a slow drift, the source tag outside it."""
import sys, os, math
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as LC
import shotutil as U
import cast_C as C
import cutil_C as CU
from lizard_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
PAL = LC.PAL


# ====================================================================================== shared helpers
_SETS = {}
def set_of(fn, *a, **k):
    key = (fn.__name__, a, tuple(sorted(k.items())))
    if key not in _SETS: _SETS[key] = fn(*a, **k)
    return _SETS[key]

def fig(fn):
    p = Plane(); p.ink_k = 1.2; a = fn(p) or {}
    return p, a

def layers_of(*items):
    out = []
    for it in items:
        if it is None: continue
        if isinstance(it, list): out += it
        elif isinstance(it, tuple): out.append(it)
        else: out.append((it, {}))
    return out

def build(layers, L, figs=(), occl_extra=None, keep=None, lift=None, shade=None, cut=None, expo=None):
    occ = np.zeros((H, W), np.float32)
    for p in figs: occ = np.maximum(occ, p.a)
    occ = cv2.GaussianBlur(occ, (0, 0), 6)
    if occl_extra is not None: occ = np.maximum(occ, occl_extra)
    return dict(layers=layers, L=L, occl=occ, keep=keep, lift=lift, shade=shade, cut=cut, expo=expo)

def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def ladder(f, steps, first):
    """the state at frame f: steps = [(frame, state)] in order; latched (held from its frame on, never back)"""
    cur = first
    for fr, s in steps:
        if f >= fr: cur = s
    return cur

def blinking(f, starts):
    return any(s <= f < s + 3 for s in starts)

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.tag(c, st, f, ov["id"])

def rain(c, f, n=110, seed=0, box=(-40, -40, W + 40, H + 40), speed=(34, 52), ln=(26, 48), alpha=.42, ang=.1, col=(.8, .86, .96)):
    """live falling rain inside the camera: streaks on fixed paths (never grain), the same streak never jumps back"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box; hh = y1 - y0
    for k in range(n):
        x, yo, v, l, w = r_.uniform(x0, x1), r_.uniform(0, hh), r_.uniform(*speed), r_.uniform(*ln), r_.uniform(1.6, 3.0)
        y = y0 + (yo + v * f) % hh; xx = x - ang * (y - y0)
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], alpha * r_.uniform(.5, 1)), StrokeWidth=w,
                        StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(xx, y, xx - ang * l, y + l, pt)

def bg_draw(c, st, item, drift=(0, -3)):
    with U.cam(c, st, drift):
        LC.put(c, item)


# ====================================================================================== 35-43: the people (C's places, A's people)
def _bg_shot(name, setfn, kw, fixed, shade=None, lift=None, rain_n=0, median=34.0):
    def b():
        s = set_of(setfn, **kw)
        return build(layers_of(s["back"], s.get("mid", []), s["front"]), s["L"], shade=shade, lift=lift)
    return CU.ShotBake(name, {"bg": b}, ref="bg", fixed=fixed, median=median)

COOL_BAND = (1250, 1480, (.55, .58, .74), .5, .4)

B35 = _bg_shot("s35", C.street_wall, dict(lamp=True), None, shade=COOL_BAND)
B36 = _bg_shot("s36", C.wall_lit, {}, None, shade=COOL_BAND)
B37 = _bg_shot("s37", C.rain_street, {}, None)
B38 = _bg_shot("s38", C.umbrella_ground, {}, None)
B39 = _bg_shot("s39", C.rain_wall, {}, None)
B40 = _bg_shot("s40", C.street_high, {}, None)
B41 = _bg_shot("s41", C.home, dict(lamp=True), None)
B42 = _bg_shot("s42", C.office, {}, None)
B43 = _bg_shot("s43", C.building, dict(flood=True), None)

def _people(B, rain_n=0):
    def shot(c, f, st):
        with U.cam(c, st, (0, -3)):
            LC.put(c, B.item("bg"))
            if rain_n: rain(c, f, rain_n, seed=int(st["id"]))
        tag(c, st, f)
    return shot

SHOTS = {35: _people(B35), 36: _people(B36), 37: _people(B37, 120), 38: _people(B38, 120), 39: _people(B39, 90), 40: _people(B40, 110),
         41: _people(B41), 42: _people(B42), 43: _people(B43)}

# shots not drawn yet keep the Director's card (never ships: a part for export stops on it)
import placeholder as _PH
for _k, _v in _PH.shots_for("C").items():
    SHOTS.setdefault(int(_k) if str(_k).isdigit() else _k, _v)
