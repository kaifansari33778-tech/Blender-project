"""Shared scene library for "Miyamoto Musashi" (Artist; copied by the Editor on 2026-12-05 from video/emuwar/build/scenelib.py as the Artist's starting point;
the Musashi kit is `L.MS` = agents/artist/kit/musashi.py, imported here so its look upgrades (hard cel shading, bolder lines, 4-digit glove hands) apply). See SCENELIB.md for every function, the anchor conventions and the rules a shot function follows.

Everything slow is drawn once and kept: places (place / place_layer), figures (figure / place_actor), the standard, scrolls, rows of figures, the grain tile.
Kept in memory per process and on disk under build/cache/, keyed by a hash of the arguments and of the kit files' modification times
(so a change in the kit or in this file redraws what it touches). Writes are atomic, so parallel render processes can share the cache.

Per frame a shot function only places images and draws a few small vector things (tags, tickets, counters, drops).
Order in every shot:  place -> camera -> figures -> front layer -> finish -> screen-fixed tags (and the caption, which the renderer adds)."""
import os, sys, math, json, hashlib, random, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
KIT = os.path.join(ROOT, "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import skia
import doodle
import places as _places
import mithridates as M
from mithridates import *                                                   # the cast, props, places and the drawing helpers (C, fillp, strokep, poly, smooth, oval, rect, text, ...)
from doodle import W, H, INK, Group
import musashi as MS                                                        # the Musashi cast, props, big-pose drawings and places (patches the kit's look in place)
if HERE not in sys.path: sys.path.insert(0, HERE)
import grade as _grade                                                      # the colour grade (per frame, after the shot, before the caption): build/grade.py

CACHE = os.path.join(HERE, "cache"); os.makedirs(CACHE, exist_ok=True)
SAFE = (60, 210, 960, 1600)                                                 # x0, y0, x1, y1: faces, hands, props and tags stay inside
CAP_BAND = (1290, 1440)                                                     # caption band: no face, hand or prop in y 1290-1440 (1470 when the caption is enlarged)
CREAM, INKC, PAPER, PAPER_D = "#fbf3dc", "#0c090b", "#efe0b8", "#c9b184"
LETTER_FONT = doodle.CAPTION_FONT                                           # ONE lettering style for titles, tags, counters, tickets, marks: heavy rounded capitals
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)

# ------------------------------------------------------------ easing (the Choreographer's formulas, beats_spec.md section 3)
def back_s(o):
    lo, hi = 0.0, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        if 4 * m ** 3 / (27 * (m + 1) ** 2) < o: lo = m
        else: hi = m
    return (lo + hi) / 2
def ease(name, t):
    """ease("out_cubic", t) etc. Names: step, linear, out_cubic, in_cubic, in_out_cubic, out_back:<overshoot> (e.g. "out_back:0.08")."""
    t = max(0.0, min(1.0, t))
    if name in (None, "linear"): return t
    if name == "step": return 1.0 if t >= 1 else 0.0
    if name == "out_cubic": return 1 - (1 - t) ** 3
    if name == "in_cubic": return t ** 3
    if name == "in_out_cubic": return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
    if name.startswith("out_back"):
        o = float(name.split(":")[1]) if ":" in name else .08; s = back_s(o); return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
    return t
def prog(f, f0, frames, name="out_cubic"):
    """entrance progress of a thing that starts on frame f0 and takes `frames`: 0 before, eased 0..1 (can pass 1 for out_back)"""
    if f < f0: return 0.0
    return ease(name, (f - f0) / max(1, frames))
def lerp(a, b, t): return a + (b - a) * t
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))

# ------------------------------------------------------------ the disk and memory cache
_KIT_FILES = [os.path.join(KIT, n) for n in ("doodle.py", "places.py", "mithridates.py", "musashi.py", "gags.py")]
_STAMPS = {}
def _stamp(with_self=True):
    """the kit files' (and this file's) modification times, read once per process (a render process never sees the files change)"""
    if with_self not in _STAMPS:
        fs = _KIT_FILES + ([os.path.abspath(__file__)] if with_self else [])
        _STAMPS[with_self] = "|".join("%s:%d" % (os.path.basename(f), int(os.path.getmtime(f))) for f in fs)
    return _STAMPS[with_self]
def _key(*parts): return hashlib.sha1(repr(parts).encode("utf-8")).hexdigest()[:20]
def _disk_get(key):
    p = os.path.join(CACHE, key + ".png")
    if not os.path.exists(p): return None, None
    try:
        meta = json.load(open(os.path.join(CACHE, key + ".json"))) if os.path.exists(os.path.join(CACHE, key + ".json")) else {}
        return skia.Image.open(p), meta
    except Exception: return None, None
def _disk_put(key, img, meta=None):
    tmp = os.path.join(CACHE, "%s.%d.tmp" % (key, os.getpid()))
    img.save(tmp + ".png", skia.kPNG); os.replace(tmp + ".png", os.path.join(CACHE, key + ".png"))
    if meta is not None:
        with open(tmp + ".json", "w") as fh: json.dump(meta, fh)
        os.replace(tmp + ".json", os.path.join(CACHE, key + ".json"))
_MEM = {}
def cached_image(name, draw, cw=W, ch=H, disk=True, **args):
    """draw(c) once onto a transparent w x h surface and keep the image. draw may return a dict of numbers (kept as meta). Returns (image, meta)."""
    key = _key("img", name, cw, ch, sorted(args.items()), _stamp())
    if key in _MEM: return _MEM[key]
    img, meta = _disk_get(key) if disk else (None, None)
    if img is None:
        sf = skia.Surface(int(cw), int(ch)); c = sf.getCanvas(); c.clear(0); meta = draw(c) or {}; img = sf.makeImageSnapshot()
        meta = {k: v for k, v in meta.items() if isinstance(v, (int, float, str, list, tuple))}
        if disk: _disk_put(key, img, meta)
    _MEM[key] = (to_raster(img), meta); return _MEM[key]
def trim(img):
    """cut a mostly transparent full-frame image to what it holds: (image, (x, y)). Drawing the empty part of a layer costs as much as the full part."""
    if img is None: return None, (0, 0)
    a = np.frombuffer(img.tobytes(), dtype=np.uint8).reshape(img.height(), img.width(), 4)[:, :, 3]
    ys = np.where(a.any(axis=1))[0]; xs = np.where(a.any(axis=0))[0]
    if not len(xs): return None, (0, 0)
    l, t, r, b = int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1
    if (r - l) * (b - t) > .9 * img.width() * img.height(): return img, (0, 0)
    sub = img.makeSubset(skia.IRect.MakeLTRB(l, t, r, b)); return to_raster(sub), (l, t)
def to_raster(img):
    """a lazily decoded image from disk is decoded once, so drawing it every frame is cheap"""
    """... and is premultiplied: an unpremultiplied image (numpy-backed) costs about 100 times more to draw full-frame"""
    try:
        if img.alphaType() != skia.AlphaType.kPremul_AlphaType and img.alphaType() != skia.AlphaType.kOpaque_AlphaType:
            sf = skia.Surface(img.width(), img.height()); sf.getCanvas().clear(0); sf.getCanvas().drawImage(img, 0, 0); return sf.makeImageSnapshot()
        return img.makeRasterImage() or img
    except Exception: return img

# ------------------------------------------------------------ places: every place and view as one kept image (+ a kept front layer)
class Place:
    """img: the place, W x H (drawn at ss times the size when the shot zooms in, see place()); front: the place's foreground layer image or None; a: numeric anchors in frame pixels."""
    def __init__(s, img, front, a, ss):
        s.img, s.a, s.ss = img, a, ss; s.front, s.front_xy = trim(front) if front is not None else (None, (0, 0))
    def __getitem__(s, k): return s.a[k]
    def get(s, k, d=None): return s.a.get(k, d)
PLACES = {}
def register_place(name):
    def deco(fn): PLACES[name] = fn; return fn
    return deco

def _view_tf(c, view):
    """view = (zoom, cx, cy): the place seen closer, (cx, cy) of the place goes to the middle of the frame. Drawn as vectors, so it stays sharp."""
    if not view: return
    z, cx, cy = view; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)

def place(name, ss=1.0, blur=0, grey=0.0, look=None, wash=None, wash_a=56, clear=True, **args):
    """the place `name` (see PLACES / SCENELIB.md) with its options, drawn once and kept (memory + disk).
    ss: draw at ss times the frame size for a shot that zooms in more than about 10% (1.25 for a 1.24 push), so it stays sharp.
    blur: out of focus behind a close-up (sigma in px). grey: 0..1 drained toward grey-blue. look: (zoom, cx, cy) to crop closer into it, (cx, cy) to the middle of the frame (drawn as vectors, so sharp).
    wash: a colour laid over it (soft light), wash_a its strength. clear=False: a transparent ground (for a mid layer such as the battlefield hill). Returns a Place."""
    fn = PLACES[name]; args = {k: (tuple(v) if isinstance(v, list) else v) for k, v in args.items()}
    key = _key("place", name, ss, blur, round(grey, 3), look, wash, wash_a, clear, sorted(args.items()), _stamp())
    if key in _MEM: return _MEM[key]
    img, meta = _disk_get(key); fimg, _ = _disk_get(key + "_f")
    if img is None:
        w, h = int(W * ss), int(H * ss); sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(C("#000000") if clear else 0); c.save(); c.scale(ss, ss); c.save(); _view_tf(c, look)
        old_light = doodle.LIGHT[0]; P = fn(c, **args) or {}; c.restore(); P = dict(P, light=list(doodle.LIGHT[0])); doodle.LIGHT[0] = old_light
        if wash: c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C(wash, wash_a), BlendMode=skia.BlendMode.kSoftLight)); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C(wash, wash_a // 3), BlendMode=skia.BlendMode.kMultiply))
        c.restore(); img = sf.makeImageSnapshot()
        if grey: img = _drained(img, grey)
        if blur: img = _blurred(img, blur * ss)
        fimg = None
        if P.get("front"):
            sf2 = skia.Surface(w, h); c2 = sf2.getCanvas(); c2.clear(0); c2.save(); c2.scale(ss, ss); _view_tf(c2, look); P["front"](c2); c2.restore(); fimg = sf2.makeImageSnapshot()
            if grey: fimg = _drained(fimg, grey)
        meta = {}
        for k, v in P.items():                                             # anchors move with the view
            if k == "light": meta[k] = list(v)
            elif isinstance(v, (tuple, list)) and len(v) == 2 and all(isinstance(q, (int, float)) for q in v): meta[k] = list(_vpt(look, *v))
            elif isinstance(v, (int, float)) and k in ("floor", "ground", "horizon", "table_y"): meta[k] = _vpt(look, 0, v)[1]
            elif isinstance(v, (int, float, str)): meta[k] = v
        meta["ss"] = ss; _disk_put(key, img, meta)
        if fimg is not None: _disk_put(key + "_f", fimg)
    pl = Place(to_raster(img), to_raster(fimg) if fimg is not None else None, meta, ss); _MEM[key] = pl; return pl
def _vpt(view, x, y):
    if not view: return (x, y)
    z, cx, cy = view; return (W / 2 + (x - cx) * z, H / 2 + (y - cy) * z)
def place_layer(name, fn=None, **args):
    """the plain form the contract names: a skia image of place `name` (or of fn(c, **args) if fn is given), drawn once. Same options as place()."""
    if fn is not None and name not in PLACES: register_place(name)(fn)
    return place(name, **args).img
def draw_place(c, pl, alpha=1.0):
    """draw a Place's image to fill the frame (inside camera()). It also sets the light direction for the figures drawn after it (the place's own light)."""
    if pl.a.get("light"): doodle.LIGHT[0] = tuple(pl.a["light"])
    p = skia.Paint(Alphaf=alpha) if alpha < 1 else None
    if pl.ss == 1: c.drawImage(pl.img, 0, 0, LIN, p)
    else: c.drawImageRect(pl.img, skia.Rect.MakeWH(W, H), LIN, p)
def draw_front(c, pl, alpha=1.0):
    """the place's foreground layer (bench, table, column), drawn after the figures"""
    if pl.front is None: return
    p = skia.Paint(Alphaf=alpha) if alpha < 1 else None
    fx, fy = pl.front_xy
    if pl.ss == 1: c.drawImage(pl.front, fx, fy, LIN, p)
    else: k = 1 / pl.ss; c.drawImageRect(pl.front, skia.Rect.MakeXYWH(fx * k, fy * k, pl.front.width() * k, pl.front.height() * k), LIN, p)
def crossfade(c, pa, pb, t):
    """two Places (or images) one over the other: the light going out, a hard change softened over 12-30 frames"""
    for q, a in ((pa, 1.0), (pb, t)):
        if a <= 0: continue
        if isinstance(q, Place): draw_place(c, q, a)
        else: c.drawImageRect(q, skia.Rect.MakeWH(W, H), LIN, skia.Paint(Alphaf=a) if a < 1 else None)

# ------------------------------------------------------------ colour filters: drain to grey-blue, blur
def _drain_matrix(a, tint=(.86, .92, 1.06)):
    """saturation -> 0 and a cold tint, by a (0..1)"""
    lr, lg, lb = .299, .587, .114; s = 1 - a
    m = []
    for i, tk in enumerate(tint):
        row = [lr * (1 - s), lg * (1 - s), lb * (1 - s), 0, 0]; row[i] += s; k = 1 + (tk - 1) * a; m += [v * k for v in row[:3]] + [0, 0]
    m += [0, 0, 0, 1, 0]; return m
def drain_filter(amount): return skia.ColorFilters.Matrix(_drain_matrix(clamp(amount)))
def _drained(img, a):
    sf = skia.Surface(img.width(), img.height()); c = sf.getCanvas(); c.clear(0); c.drawImage(img, 0, 0, LIN, skia.Paint(ColorFilter=drain_filter(a))); return sf.makeImageSnapshot()
def _blurred(img, sigma):
    sf = skia.Surface(img.width(), img.height()); c = sf.getCanvas(); c.clear(0)
    c.drawImage(img, 0, 0, LIN, skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma, skia.TileMode.kClamp))); return sf.makeImageSnapshot()
@contextlib.contextmanager
def drain(c, amount):
    """with drain(c, 0.85): ...   everything drawn inside goes toward grey-blue by amount (0..1). A full-frame layer: can cost 100+ ms a frame on this machine;
    prefer place(..., grey=) for the place and place_actor(..., grey=) for figures. amount 0 costs nothing."""
    if amount <= 0.001: yield; return
    c.saveLayer(None, skia.Paint(ColorFilter=drain_filter(amount)))
    try: yield
    finally: c.restore()

# ------------------------------------------------------------ figures: each distinct drawing once, then placed, moved, scaled and squashed per frame
class Fig:
    """img: the drawing; ox, oy: its top-left relative to the anchor; head: (x, y, r) of the real head relative to the anchor; hands: [(x, y)] relative to the anchor
    (the leading hand last); k: real scale; at: "head" | "feet" | "rider"; s: the scale it was drawn at."""
    def __init__(s, img, m): s.kh = tuple(m.get("kh") or (0.0, 0.0)); s.img = img; s.ox, s.oy = m["ox"], m["oy"]; s.head = tuple(m["head"]); s.hands = [tuple(h) for h in m["hands"]]; s.k = m["k"]; s.at = m["at"]; s.s = m["s"]; s.foot = m.get("foot")
FIG_KEYS = ("view", "face", "pose", "expr", "hold", "hold_b", "stance", "opt", "eyes", "mouth", "lean", "hip", "drop", "pitch", "head_rot", "seat", "rot", "legs", "halo",
            "pose_b", "stance_b", "expr_b", "blend", "fall_from", "fall_dir", "fall_to", "face_b", "view_b", "legs_b", "hold_to", "hold_b_to", "opt_b")
BLEND_KEYS = ("pose_b", "stance_b", "expr_b", "blend", "fall_from", "fall_dir", "fall_to", "face_b", "view_b", "legs_b", "hold_to", "hold_b_to", "opt_b")
END_KEYS = (("hold", "hold_to"), ("hold_b", "hold_b_to"), ("opt", "opt_b"))       # what a hand holds and the costume at the END of a move ("-" = nothing)
LYING = ("lie_back", "lie_side")
BLEND_STEP = 24                                                             # in-betweens of a pose change: steps of 1/24 (1/12 showed 2-step gaps in the middle of an eased 10-frame move at 30 fps)
BLEND_STEP_BODY = 24                                                        # a stance change, a turn, a walk step or a fall moves the whole body far: steps of 1/24
def blend_step(kw):
    return BLEND_STEP_BODY if (kw.get("stance") == "fall" or kw.get("stance_b") is not None or kw.get("face_b") is not None or kw.get("legs_b") is not None) else BLEND_STEP

def _q(v, step):
    return None if v is None else round(round(v / step) * step, 4)
def figure(who, s=1.0, at="head", rider=None, light=None, **kw):
    """one drawing of one of the cast, kept. kw: the actor() arguments (view, face, pose, expr, hold, hold_b, stance, opt, eyes, mouth, lean, hip, drop, pitch, head_rot, seat).
    rider = dict(hs, horse_pose, col, mane) draws him on a horse with rider() and the anchor is the ground under the horse.
    The anchor (0, 0) of the drawing is: at="head" the REAL head centre (also for sitting, kneeling and slumped figures: the kit's own at="head" puts the standing head there,
    this does not); at="feet" the ground under the feet (lying: under the middle of the body). Returns a Fig."""
    kw = {k: v for k, v in kw.items() if v is not None and k in FIG_KEYS}; kw_in = dict(kw)
    for k, st in (("lean", 1), ("hip", 2), ("drop", .02), ("pitch", 1), ("head_rot", 1)):
        if k in kw: kw[k] = _q(kw[k], st)
    if kw.get("opt") == {}: kw.pop("opt")
    anchor = None
    fallen = kw.get("stance") in LYING and kw.get("fall_from") and kw.get("stance_b") is None     # lying after a fall: drawn as the fall's last step, at the fall's anchor
    if fallen: kw["blend"] = 1.0
    if kw.get("stance") == "fall" or fallen or any(kw.get(k) is not None for k in ("pose_b", "stance_b", "face_b", "view_b", "legs_b", "hold_to", "hold_b_to", "opt_b")):
        n = blend_step(kw); b = round(float(kw.get("blend") or 0) * n) / n; b = max(0.0, min(1.0, b))
        base = {k: v for k, v in kw.items() if k not in BLEND_KEYS}
        if kw.get("stance") == "fall" or fallen: base["stance"] = kw.get("fall_from") or "stand"
        if b <= 0: kw = base                                                # blend 0 is the first drawing itself
        elif b >= 1 and kw.get("stance") != "fall" and not fallen and kw.get("stance_b") in (None, kw.get("stance", "stand")):
            kw = dict(base, pose=kw.get("pose_b") or kw.get("pose", "stand"), expr=kw.get("expr_b") or kw.get("expr", "neutral"))     # a finished pose change is the plain second drawing (the head does not move)
            for k0, k1 in END_KEYS:
                if k1 in kw_in: kw[k0] = None if kw_in[k1] == "-" else kw_in[k1]
            kw = {k: v for k, v in kw.items() if v is not None}
            for k0, k1 in (("face", "face_b"), ("view", "view_b"), ("legs", "legs_b")):
                if k1 in kw_in: kw[k0] = kw_in[k1]
        else:
            kw["blend"] = b
            if at == "head" and not rider:
                anchor = figure(who, s, at, rider, light, **base).kh                # an in-between is anchored where the FIRST drawing's real head is ...
                sb_ = kw.get("stance_b")
                if kw.get("stance") != "fall" and not fallen and sb_ not in (None, kw.get("stance", "stand")) and sb_ not in LYING:
                    end = dict(base, stance=sb_, pose=kw.get("pose_b") or base.get("pose", "stand"))
                    for k0, k1 in (("face", "face_b"), ("view", "view_b"), ("legs", "legs_b")):
                        if k1 in kw_in: end[k0] = kw_in[k1]
                    kb = figure(who, s, at, rider, light, **end).kh                 # ... moving to the second drawing's, so the plain second drawing that follows a stance move lands without a jump
                    anchor = (anchor[0] + (kb[0] - anchor[0]) * b, anchor[1] + (kb[1] - anchor[1]) * b)
    light = tuple(light or doodle.LIGHT[0]); s = round(s, 3)
    key = _key("fig", who, s, at, sorted((k, repr(v)) for k, v in kw.items()), repr(rider and sorted(rider.items())), light, _stamp(False), anchor)
    if key in _MEM: return _MEM[key]
    img, meta = _disk_get(key)
    if img is None: img, meta = _draw_figure(who, s, at, rider, light, kw, anchor); _disk_put(key, img, meta)
    f = Fig(to_raster(img), meta); _MEM[key] = f; return f

def warm_blend(who, s=1.0, at="head", light=None, **kw):
    """draw and keep every in-between of one move (blend 0, 1/12 .. 1; 1/24 for a stance change, turn, walk step or fall) before the frame loop, so no frame of the move pays for a fresh drawing.
    kw: the same arguments as figure() (pose, pose_b, stance, stance_b, fall_from, fall_dir, ...). Returns the list of Figs."""
    n = blend_step(kw); return [figure(who, s, at, light=light, **dict(kw, blend=i / n)) for i in range(n + 1)]

def _draw_figure(who, s, at, rider, light, kw, anchor=None):
    old = doodle.LIGHT[0]; doodle.LIGHT[0] = light; rec = dict(head=None, hands=[])
    oh, ohd = doodle.draw_head, doodle.draw_hand
    def rh(c, *a, **k):
        if rec["head"] is None: m = c.getTotalMatrix(); p = m.mapXY(0, 0); rec["head"] = (p.x(), p.y(), doodle.R * math.hypot(m.getScaleX(), m.getSkewY()))
        return oh(c, *a, **k)
    def rn(c, x, y, *a, **k):
        p = c.getTotalMatrix().mapXY(x, y); q = (round(p.x(), 1), round(p.y(), 1))
        if q not in rec["hands"]: rec["hands"].append(q)
        return ohd(c, x, y, *a, **k)
    doodle.draw_head, doodle.draw_hand = rh, rn
    try:
        half = int(1150 * s * (1.55 if rider else 1.0)) + 60; sf = skia.Surface(half * 2, half * 2); cc = sf.getCanvas(); cc.clear(0)
        if rider: r = dict(rider); info = M.rider(cc, who, half, half, s, r.pop("hs", 1.0), r.pop("horse_pose", "stand"), **r, **kw); ax, ay = half, half
        else: info = M.actor(cc, who, half, half, s, at=at, **kw); ax, ay = half, half
    finally: doodle.draw_head, doodle.draw_hand = oh, ohd; doodle.LIGHT[0] = old
    hx, hy, hr = rec["head"]
    kh = [hx - ax, hy - ay]                                                 # the real head relative to the kit's own anchor (the standing head)
    if at == "head" and not rider: ax, ay = (hx, hy) if anchor is None else (ax + anchor[0], ay + anchor[1])     # anchor = the real head (of the first drawing, for in-betweens)
    snap = sf.makeImageSnapshot(); arr = np.frombuffer(snap.tobytes(), dtype=np.uint8).reshape(half * 2, half * 2, 4)[:, :, 3]
    ys = np.where(arr.any(axis=1))[0]; xs = np.where(arr.any(axis=0))[0]
    l, t, r_, b = (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1) if len(xs) else (0, 0, 1, 1)
    img = snap.makeSubset(skia.IRect.MakeLTRB(l, t, r_, b)) if hasattr(snap, "makeSubset") else sf.makeImageSnapshot(skia.IRect.MakeLTRB(l, t, r_, b))
    meta = dict(kh=kh, ox=l - ax, oy=t - ay, head=[hx - ax, hy - ay, hr], hands=[[x - ax, y - ay] for x, y in rec["hands"]], k=info.get("k", s), at="rider" if rider else at, s=s,
                foot=(b - ay - 8 * s) if at == "head" else 0.0)                 # the ground line relative to the anchor (bottom of the shoes and shadow)
    img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
    return img, meta

_GREY = {}
def draw_fig(c, fg, x, y, s=None, sx=1.0, sy=1.0, rot=0.0, alpha=1.0, pivot="feet", flipx=False, grey=0.0):
    """place a Fig: anchor at (x, y), scaled to s (default: the scale it was drawn at), squashed by sx, sy and turned by rot degrees about the pivot
    ("feet": the ground line under the figure; "chest": head centre + 300 * s; "head"; or (px, py) relative to the anchor in drawing pixels).
    grey 0..1 drains the figure toward grey-blue (kept per figure; use it instead of drain() around figures, which costs a full-frame layer)."""
    k = 1.0 if s is None else s / fg.s
    if grey > 0:
        gk = (id(fg), round(grey, 2))
        if gk not in _GREY: _GREY[gk] = Fig(_drained(fg.img, grey), dict(ox=fg.ox, oy=fg.oy, head=fg.head, hands=fg.hands, k=fg.k, at=fg.at, s=fg.s, foot=fg.foot))
        fg = _GREY[gk]
    if pivot == "chest": pv = (fg.head[0], fg.head[1] + 300 * fg.s)
    elif pivot == "head": pv = (fg.head[0], fg.head[1])
    elif pivot == "feet": pv = (fg.head[0], 0.0) if fg.at != "head" else (fg.head[0], fg.foot if fg.foot is not None else fg.head[1] + 560 * fg.k)
    else: pv = pivot
    if k == 1 and sx == 1 and sy == 1 and not rot and not flipx:             # unscaled: placed at the float position (sub-pixel, linear sampling: a 2 px breath moves every frame)
        c.drawImage(fg.img, x + fg.ox, y + fg.oy, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None); return (x + fg.head[0], y + fg.head[1])
    c.save(); c.translate(x, y); c.scale(k, k)
    if sx != 1 or sy != 1 or rot:
        c.translate(*pv); c.rotate(rot); c.scale(sx, sy); c.translate(-pv[0], -pv[1])
    if flipx: c.scale(-1, 1)
    c.drawImage(fg.img, fg.ox, fg.oy, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None); c.restore()
    return (x + fg.head[0] * k, y + fg.head[1] * k)

LAST = {}
def last_hands():
    """the hands of the actor place_actor drew last, on the picture (inside the same camera), leading hand last: to hang a drop, a glint or a prop on a hand.
    Ignores sx, sy and rot_add (small squashes move the hands a few pixels)."""
    if not LAST: return []
    fg, x, y, k = LAST["fig"], LAST["x"], LAST["y"], LAST["k"]; return [(x + hx * k, y + hy * k) for hx, hy in fg.hands]
def actor_state(base, st=None):
    """merge a shot-list actor (base) with its evaluated state for this frame (st, channels of beats_spec.md). Missing channels fall back to base, then to the defaults."""
    a = dict(sx=1.0, sy=1.0, dx=0.0, dy=0.0, rot_add=0.0, alpha=1.0, visible=True, lean=0, hip=0, drop=0, pitch=0, head_rot=0)
    a.update({k: v for k, v in (base or {}).items() if v is not None}); a.update({k: v for k, v in (st or {}).items() if v is not None})
    return a
def _apply_to(a):
    """beats.json v3: during a move (blend between 0 and 1) the dict `to` holds the target's other fields. hold, hold_b, eyes, mouth, opt switch at blend 0.5;
    expr becomes expr_b (the kit switches it at 0.5); face and view become face_b / view_b (a face flip turns through the front view); legs become legs_b;
    lean, pitch, head_rot interpolate by the quantised blend; a rider whose horse_pose changes gets a horse in-between, any other rider change switches at 0.5.
    A death: stance "fall" with stance_b "lie_back" | "lie_side" (the end drawing), fall_from, fall_dir. Changes a in place."""
    to = a.get("to") or {}
    if a.get("stance") == "fall" and a.get("stance_b") in LYING: a["fall_to"] = a.pop("stance_b")
    if not to: return
    n = blend_step(dict(a, face_b=to.get("face"), legs_b=to.get("legs"))); b = max(0.0, min(1.0, round(float(a.get("blend") or 0) * n) / n))
    for k in ("eyes", "mouth"):
        if k in to and b >= .5: a[k] = to[k]
    for k0, k1 in END_KEYS:                                                 # props and costume cross-dissolve in the kit over the move (no switch at 0.5)
        if k0 in to and to[k0] != a.get(k0):
            if b >= 1: a[k0] = to[k0]
            elif b > 0: a[k1] = "-" if to[k0] in (None, {}) else to[k0]
    if "expr" in to: a["expr_b"] = to["expr"]
    if "face" in to and to["face"] is not None and to["face"] != a.get("face", 1): a["face_b"] = to["face"]
    if "view" in to and to["view"] is not None and to["view"] != a.get("view"): a["view_b"] = to["view"]
    if to.get("legs") is not None: a["legs_b"] = to["legs"]
    for k in ("lean", "pitch", "head_rot"):
        if to.get(k) is not None: a[k] = lerp(a.get(k) or 0, to[k], b)
    if "rider" in to:
        r0, r1 = a.get("rider"), to["rider"]
        if r0 and r1 and r0.get("horse_pose") != r1.get("horse_pose"): a["rider"] = dict(r0, horse_pose_b=r1.get("horse_pose"), horse_blend=round(b * BLEND_STEP_BODY) / BLEND_STEP_BODY)
        elif b >= .5: a["rider"] = r1
def place_actor(c, st_actor, base=None, s_render=None, light=None, grey=0.0, bake_rot=None):
    """draw one actor from its evaluated state: st_actor = the channels for this frame (x, y, s, dx, dy, sx, sy, rot_add, alpha, who, pose, expr, hold, hold_b, view, face,
    stance, opt, eyes, mouth, visible, lean, hip, drop, pitch, head_rot, blink, pivot, rider), base = the shot-list actor (used for anything st_actor lacks).
    blink True closes the eyes; mouth overrides the expression's mouth. The drawing is kept at the shot list's s (base["s"]) and scaled when s eases within 25 %;
    beyond that it is redrawn at s rounded to 0.05. Returns the head centre on screen (x, y) or None if not visible."""
    a = actor_state(base, st_actor)
    if not a.get("visible", True) or a.get("alpha", 1) <= 0: return None
    s = float(a.get("s", 1.0)); sb = float(s_render or (base or {}).get("s") or s)
    if abs(s / sb - 1) > .25: sb = round(s * 20) / 20
    _apply_to(a)
    eyes = "closed" if a.get("blink") else a.get("eyes"); rider = a.get("rider")
    kw = {k: a.get(k) for k in ("view", "face", "pose", "expr", "hold", "hold_b", "stance", "opt", "mouth", "lean", "hip", "drop", "pitch", "head_rot", "seat", "legs") + BLEND_KEYS}
    kw = {k: v for k, v in kw.items() if v not in (None, 0) or k in ("face",)}
    if rider: kw.pop("stance", None)                                       # rider() sets its own stance
    fg = figure(a["who"], sb, a.get("at", "head"), rider=rider, light=light, eyes=eyes, **kw)
    x, y = a["x"] + a.get("dx", 0), a["y"] + a.get("dy", 0); LAST.update(fig=fg, x=x, y=y, k=s / fg.s)
    if bake_rot:                                                            # a turned shot: the figure is turned once and kept; sx, sy, rot_add are not applied
        fb = fig_baked(fg, bake_rot); bx, by = rk(bake_rot, x, y); LAST.update(fig=fb, x=bx, y=by)
        return draw_fig(c, fb, bx, by, s, alpha=a.get("alpha", 1), grey=grey)
    return draw_fig(c, fg, a["x"] + a.get("dx", 0), a["y"] + a.get("dy", 0), s, a.get("sx", 1), a.get("sy", 1), a.get("rot_add", 0), a.get("alpha", 1), a.get("pivot") or ("chest" if a.get("at", "head") == "head" else "feet"), grey=grey)

# ------------------------------------------------------------ camera, light layer, finish
def cover_scale(rot):
    """how much to enlarge so a frame turned by rot degrees still fills the frame"""
    r = abs(math.radians(rot)); return max(math.cos(r) + H / W * math.sin(r), math.cos(r) + W / H * math.sin(r)) if r else 1.0
@contextlib.contextmanager
def camera(c, st, depth=1.0, cover=True):
    """with camera(c, st): draw the place and the figures.  st["camera"] = dict(scale, cx, cy, rot): the picture is scaled by scale about (cx, cy) and turned by rot degrees
    about the middle of the frame; st["shake"] = (dx, dy) is added. depth > 1 for a foreground layer (1.5 to 2): it zooms and pans faster than the place (parallax).
    cover: a turned frame is enlarged just enough to leave no empty corner."""
    cam = (st or {}).get("camera") or {}; sc = float(cam.get("scale", 1.0)); cx = float(cam.get("cx", W / 2)); cy = float(cam.get("cy", H / 2)); rot = float(cam.get("rot", 0.0))
    sh = (st or {}).get("shake") or (0, 0); sc = 1 + (sc - 1) * depth
    px, py = float(cam.get("pan_x") or 0.0), float(cam.get("pan_y") or 0.0)      # beats.json v4: the whips (pan_x) and the tilt (pan_y), px of the whole picture
    c.save(); c.translate(sh[0] * depth + px, sh[1] * depth + py)
    if rot: k = cover_scale(rot) if cover else 1.0; c.translate(W / 2, H / 2); c.rotate(rot); c.scale(k, k); c.translate(-W / 2, -H / 2)
    c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy)
    try: yield
    finally: c.restore()
# ---- a turned camera (Dutch tilt) at speed. Turning a full-frame image costs about 550 ms per frame here, so for a shot with camera rot the turn is baked once
# into each kept layer and figure (baked(), fig_baked(), place_actor(..., bake_rot=rot)) and camera_baked() then only scales and shifts, which is cheap.
# The algebra: turn-with-cover after a scale about (cx, cy) equals the same scale about the turned point rk(cx, cy) after the turn.
def rk(rot, x, y):
    """a picture point turned by rot degrees (with the cover enlargement) about the middle of the frame"""
    if not rot: return x, y
    k = cover_scale(rot); r = math.radians(rot); dx, dy = (x - W / 2) * k, (y - H / 2) * k
    return W / 2 + dx * math.cos(r) - dy * math.sin(r), H / 2 + dx * math.sin(r) + dy * math.cos(r)
_BAKED = {}
def baked(img, rot, ss=1.0):
    """a full-frame layer (a Place's img/front, a foreground image) turned by rot with the cover enlargement, kept per process"""
    if img is None: return None
    key = (id(img), round(rot, 2))
    if key not in _BAKED:
        sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0); k = cover_scale(rot)
        c.translate(W / 2, H / 2); c.rotate(rot); c.scale(k, k); c.translate(-W / 2, -H / 2); c.drawImageRect(img, skia.Rect.MakeWH(W, H), LIN)
        _BAKED[key] = (sf.makeImageSnapshot(), img)                         # keep img alive so its id is not reused
    return _BAKED[key][0]
def fig_baked(fg, rot):
    """a Fig turned by rot degrees (and enlarged by the cover scale) about its anchor, kept"""
    key = ("fig", id(fg), round(rot, 2))
    if key not in _BAKED:
        k = cover_scale(rot); r = math.radians(rot); cs, sn = math.cos(r), math.sin(r)
        T = lambda x, y: ((x * cs - y * sn) * k, (x * sn + y * cs) * k)
        w, h = fg.img.width(), fg.img.height(); pts = [T(fg.ox + a, fg.oy + b) for a in (0, w) for b in (0, h)]
        x0, y0 = min(p[0] for p in pts) - 2, min(p[1] for p in pts) - 2; x1, y1 = max(p[0] for p in pts) + 2, max(p[1] for p in pts) + 2
        sf = skia.Surface(int(math.ceil(x1 - x0)), int(math.ceil(y1 - y0))); c = sf.getCanvas(); c.clear(0)
        c.translate(-x0, -y0); c.rotate(rot); c.scale(k, k); c.drawImage(fg.img, fg.ox, fg.oy, LIN)
        hx, hy = T(fg.head[0], fg.head[1]); foot = None
        nf = Fig(sf.makeImageSnapshot(), dict(ox=x0, oy=y0, head=[hx, hy, fg.head[2] * k], hands=[list(T(*hh)) for hh in fg.hands], k=fg.k * k, at=fg.at, s=fg.s, foot=foot))
        _BAKED[key] = (nf, fg)
    return _BAKED[key][0]
@contextlib.contextmanager
def camera_baked(c, st, depth=1.0):
    """the camera for a turned shot whose layers are baked (see rk): scale about the turned (cx, cy) plus the shake; no turn per frame"""
    cam = (st or {}).get("camera") or {}; sc = 1 + (float(cam.get("scale", 1.0)) - 1) * depth; rot = float(cam.get("rot", 0.0))
    cx, cy = rk(rot, float(cam.get("cx", W / 2)), float(cam.get("cy", H / 2))); sh = (st or {}).get("shake") or (0, 0)
    px, py = float(cam.get("pan_x") or 0.0), float(cam.get("pan_y") or 0.0)
    c.save(); c.translate(sh[0] * depth + px, sh[1] * depth + py); c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy)
    try: yield
    finally: c.restore()
@contextlib.contextmanager
def turned(c, rot):
    """inside camera_baked(): vectors drawn in picture coordinates get the turn here (turning vector paths is free; only images must be baked)"""
    k = cover_scale(rot); c.save(); c.translate(W / 2, H / 2); c.rotate(rot); c.scale(k, k); c.translate(-W / 2, -H / 2)
    try: yield
    finally: c.restore()
def layer(name, draw, **args):
    """a full-frame composite drawn once and kept in memory (not on disk): several things that do not move in this shot (a place, figures that hold still,
    a hill in front of them) flattened into one image, so the camera scales one image per frame instead of four. draw(c) draws them."""
    return cached_image("layer_" + name, draw, disk=False, **args)[0]
_HELD = {}
def held(name, key, draw, keep=2):
    """a full-frame composite kept while `key` stays the same (a held camera, a freeze): draw(c) is called only when key changes.
    Key it on everything that moves it (camera values, loop offsets). Kept in memory, the last `keep` keys per name. Draw the result with
    c.drawImage(img, dx, dy, LIN) at float offsets (sub-pixel: beats_spec.md section 9, never rounded)."""
    box_ = _HELD.setdefault(name, [])
    for k_, img in box_:
        if k_ == key: return img
    sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(0); draw(cc); img = sf.makeImageSnapshot()
    box_.insert(0, (key, img)); del box_[keep:]; return img
def sprite_fig(img, ax, ay):
    """wrap a kept image as a Fig whose anchor is (ax, ay) in the image, to place it with draw_fig or turn it with fig_baked"""
    return Fig(img, dict(ox=-ax, oy=-ay, head=[0, 0, 0], hands=[], k=1.0, at="feet", s=1.0, foot=0.0))
def draw_baked(c, img, rot, alpha=1.0):
    """a full-frame layer, turned once and kept, drawn inside camera_baked()"""
    b = baked(img, rot)
    if b is not None: c.drawImage(b, 0, 0, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None)

def cam_point(st, x, y, depth=1.0):
    """where a point of the picture lands on screen under the camera (to pin a screen-fixed label to something in the picture)"""
    cam = (st or {}).get("camera") or {}; sc = 1 + (float(cam.get("scale", 1)) - 1) * depth; cx = float(cam.get("cx", W / 2)); cy = float(cam.get("cy", H / 2)); rot = float(cam.get("rot", 0))
    x, y = cx + (x - cx) * sc, cy + (y - cy) * sc
    if rot: k = cover_scale(rot); r = math.radians(rot); dx, dy = (x - W / 2) * k, (y - H / 2) * k; x, y = W / 2 + dx * math.cos(r) - dy * math.sin(r), H / 2 + dx * math.sin(r) + dy * math.cos(r)
    sh = (st or {}).get("shake") or (0, 0); return x + sh[0] + float(cam.get("pan_x") or 0.0), y + sh[1] + float(cam.get("pan_y") or 0.0)

# SPEED RULE (measured on this machine's skia build): per frame, only plain source-over drawing of a kept image at its own size is cheap (a full frame: 3 ms).
# A translucent full-frame colour fill costs about 240 ms, any other blend mode (overlay, soft light, screen, multiply, plus) 170-350 ms, a scaled image 10-25 ms.
# So per frame: no wash rects, no blend modes, no saveLayer over the whole frame; glows are kept sprites (glow_s), the wash, vignette and grain are kept images.
GRAIN_ON = False         # the paper grain over the picture: OFF, and finish() no longer reads it (Musashi). The user rejected it on the Emu War rough cut ("it should be smooth"); the reference measures
                         # 0.2 luma of high-frequency noise in flat areas, our grain gave 2-6. Kept as a flag only; never turn it on for a delivered video.
_GRAIN_TILE = {}
def grain_tile(seed=7, n=384):
    """the paper tooth as a source-over tile: light specks white, dark specks black, each with its own alpha (the overlay grain, without the overlay blend)"""
    if seed not in _GRAIN_TILE:
        rng = np.random.default_rng(seed); d = rng.integers(-32, 33, (n, n)).astype(np.int16)
        v = np.where(d > 0, 255, 0).astype(np.uint8); a = (np.abs(d) * 8).clip(0, 255).astype(np.uint8)
        pm = (v.astype(np.uint16) * a // 255).astype(np.uint8); arr = np.dstack([pm, pm, pm, a])                       # premultiplied bytes
        img = skia.Image.fromarray(np.ascontiguousarray(arr), skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)
        sf = skia.Surface(n, n); sf.getCanvas().clear(0); sf.getCanvas().drawImage(img, 0, 0); _GRAIN_TILE[seed] = sf.makeImageSnapshot()
    return _GRAIN_TILE[seed]
_VIG = {}
def _vignette_img(a, col):
    k = (a, col)
    if k not in _VIG:
        sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0)
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(W / 2, H * .46), radius=H * .72, colors=[C(col, 0), C(col, 0), C(col, a)], positions=[0, .55, 1])))
        _VIG[k] = sf.makeImageSnapshot()
    return _VIG[k]
_SOLID = {}
def _solid(col):
    if col not in _SOLID: sf = skia.Surface(W, H); sf.getCanvas().clear(C(col)); _SOLID[col] = sf.makeImageSnapshot()
    return _SOLID[col]
_GLOW = {}
def glow_s(c, x, y, r, col="#ffd9a0", a=150):
    """a soft round light, as a kept sprite (fast per frame; the kit's glow() uses a screen blend and costs 25-40 ms). r is kept in 8 px steps."""
    if a <= 0 or r <= 2: return
    rq = max(8, int(round(r / 8)) * 8); k = (rq, col)
    if k not in _GLOW:
        sf = skia.Surface(2 * rq, 2 * rq); cc = sf.getCanvas(); cc.clear(0)
        cc.drawCircle(rq, rq, rq, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(center=(rq, rq), radius=rq, colors=[C(col, 255), C(col, 110), C(col, 0)], positions=[0, .45, 1])))
        _GLOW[k] = sf.makeImageSnapshot()
    c.drawImage(_GLOW[k], x - rq, y - rq, LIN, skia.Paint(Alphaf=clamp(a / 255)))
def finish(c, grain=7, vignette=90, vig_col="#140a1c", wash=None, wash_a=40, wash_mode="softlight", glows=(), seed=7, frame=0):
    """the light layer over the finished picture, cheap per frame (about 8-10 ms): an optional colour wash, glows ((x, y, r, colour, alpha) each), a vignette
    and NO grain (Musashi: never; the grain arguments are ignored). Draw it outside camera(), before screen-fixed tags.
    All of it is source-over of kept images (see SPEED RULE): the wash is a plain tint at about half wash_a (wash_mode is kept for old calls and ignored)."""
    if wash and wash_a > 0: c.drawImage(_solid(wash), 0, 0, LIN, skia.Paint(Alphaf=clamp(wash_a / 255 * .5)))
    for g in glows: glow_s(c, *g)
    if vignette and _grade.ON: vignette = int(round(vignette * _grade.VIG[0]))       # the grade's lighter vignette (build/grade.py; 1.0 with --nograde)
    if vignette: c.drawImage(_vignette_img(vignette, vig_col), 0, 0, LIN)
    # no grain, ever (Musashi, 2026-12-05: REFERENCE_MOTION_RULES.md 5, 'clean image: no grain or noise'). grain/seed/frame are accepted for old calls and ignored.

_SPRITES = {}
def prop(c, fn, x, y, box=700, alpha=1.0, **args):
    """a kit prop (fn = a function of mithridates/places taking (c, x, y, ...), or its name) drawn once at (box/2, box/2) on a box x box sprite and kept;
    then placed at (x, y) each frame. Use it for any prop that does not change inside the shot (bowls, tables, bottles, the standard)."""
    f_ = getattr(M, fn) if isinstance(fn, str) else fn; nm = f_.__name__
    img, _ = cached_image("prop_" + nm, lambda cc: (doodle.LIGHT.__setitem__(0, tuple(doodle.LIGHT[0])), f_(cc, box / 2, box / 2, **args))[0], box, box, light=tuple(doodle.LIGHT[0]), **args)
    c.drawImage(img, x - box / 2, y - box / 2, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None)

# ============================================================ PLACES and their variants (registered by name; use place(name, **args))
SKIES = {"sunrise": ("#33457e", "#d9806e", "#ffd486"), "morning": ("#3f8fd6", "#9fd0ee", "#e8f4f2"), "day": ("#4a9ad8", "#a8d6ee", "#eef6ee"),
         "dusk": ("#2a2f66", "#9a5f86", "#f0a06a"), "red dusk": ("#4a1a2e", "#c2443a", "#f2a868"), "night": ("#0e1838", "#1f3f66", "#2f6f86")}
def sky3(c, y0, y1, time="day"):
    a, b, d = SKIES[time]; c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, y0), (0, y1)], colors=[C(a), C(b), C(d)], positions=[0, .62, 1])))
def _with_layer(c, fn, blur=0, alpha=1.0):
    p = skia.Paint(Alphaf=alpha)
    if blur: p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kClamp))
    c.saveLayer(None, p); fn(); c.restore()
def _bigger(c, fn, x, y, s):
    """draw a kit prop that has no size argument at s times its size, about (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y); fn(); c.restore()
def _dawn_window(c, x0, y0, x1, y1):
    box(c, rect(x0 - 26, y0 - 26, x1 + 26, y1 + 30, 6), "#6e5c62", dark("#5c4a56", .38), BG * 1.3)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, y0), (0, y1)], colors=[C("#2c4a8c"), C("#7fa8d8"), C("#e9d6c0")], positions=[0, .62, 1])))
    c.drawPath(smooth([(x0, y1 - 40), (x0 + 60, y1 - 64), (x0 + 120, y1 - 50), (x1, y1 - 72), (x1, y1), (x0, y1)], k=.2), fillp(C("#3a4a6e"))); c.restore()
    c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, strokep(C("#2a2026"), 12)); c.drawLine(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, strokep(C("#2a2026"), 12))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), strokep(dark("#5c4a56", .35), BG)); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + 18, y1), fillp(C("#0c0814", 100)))
    box(c, rect(x0 - 40, y1 + 4, x1 + 40, y1 + 30, 5), "#8a7880", dark("#5c4a56", .38), BG)

@register_place("poison_workshop")
def pl_workshop(c, time="night", side="bench"):
    """the king's poison room. time: "night" (the kit's lamp-lit room) or "dawn" (a cold blue window high on the left, a herb bundle dark against it, a cold beam onto the bench,
    the lamp still burning). side: "bench" (as the kit) or "right" (closer on the shelves at the right). front = the bench with mortar, bottles, bowl, herbs, recipe."""
    if side == "right": c.save(); _view_tf(c, (1.3, 700, 860))
    P = M.poison_workshop(c, light=(-0.7, -1.0) if time == "dawn" else (0.7, -1.0))
    if time == "dawn":
        _dawn_window(c, 150, 430, 300, 640)
        herbs(c, 200, 470, .62, "#1e1a1c", hang=True, seed=0); c.drawLine(200, 404, 200, 440, strokep(C("#d9c08f"), 5))
        beam(c, [(150, 430), (300, 430), (760, 1500), (180, 1500)], "#bcd6ff", 46, 22); glow(c, 225, 535, 260, "#9cc2ff", 120)
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#7f9ccc", 46), BlendMode=skia.BlendMode.kSoftLight))
    if side == "right": c.restore()
    return P

@register_place("throne_hall")
def pl_throne_hall(c, view="default", crop=None, time="morning", dressing=None, king=(470, 600, 2.15), seat=280):
    """the Pontic throne hall and its views.
    view: "default" (the kit's hall); "throne_close" (the hall out of focus and the throne big and sharp, fitted under a SEATED king: king = (head x, head y, real scale k);
          draw the actor with stance="sit", seat=280); "door" (the reverse: the hall's tall bright doorway onto the sea, columns either side, the purple runner).
    crop: "colonnade_right" | "colonnade_left": an open portico of the palace, columns down that side with the sky and sea between them; time = "sunrise" | "morning" | "day".
    dressing: "banquet" adds, in front(c), a couch with a purple cover and a low table with bread, grapes and a cup, close to us.
    Anchors: throne (floor point), seat_y (top of the seat), floor, door (centre of the doorway), sun."""
    if crop: return pl_colonnade(c, side=crop.split("_")[-1], time=time)
    if view == "door": return pl_hall_door(c, time=time)
    if view == "throne_close":
        kx, ky, k = king; seat_top = ky + 364 * k; floor = seat_top + seat * k; ts = seat * k / 280
        _with_layer(c, lambda: (c.save(), _view_tf(c, (1.7, 560, 820)), M.throne_hall(c), c.restore()), blur=7)
        tx = kx + 70 * k / 2.15
        doodle.LIGHT[0] = (-0.7, -1.0); c.drawPath(oval(tx, floor + 6, 360 * ts, 40 * ts), fillp(C("#1a1020", 120), 6)); pontic_throne(c, tx, floor, ts)
        glow(c, tx - 260, ky - 200, 520, "#ffe0b0", 70)
        return dict(throne=(tx, floor), seat_y=seat_top, floor=floor)
    P = M.throne_hall(c)
    if dressing == "banquet":
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#ffb060", 40), BlendMode=skia.BlendMode.kSoftLight))
        def front(c):
            _bigger(c, lambda: kline(c, 120, 980, 1640, cloth=PURPLE), 540, 1640, 1.35)
            ty = small_table(c, 560, 1900, 420)
            for (x, y) in ((470, ty + 4), (650, ty)): c.drawPath(oval(x, y, 62, 26), fillp(C("#c8945a"))); c.drawPath(oval(x, y, 62, 26), strokep(INK, 7)); c.drawPath(oval(x - 10, y - 8, 30, 9), fillp(C("#e2b47a")))
            for i in range(9): gx, gy = 580 + (i % 3) * 22, ty - 30 + (i // 3) * 16; c.drawCircle(gx, gy, 13, fillp(C("#6a3a72"))); c.drawCircle(gx, gy, 13, strokep(INK, 4)); c.drawCircle(gx - 4, gy - 4, 3.6, fillp(C("#ffffff", 140)))
            kylix(c, 720, ty + 6, 1.1)
        P = dict(P, front=front)
    return P
def pl_colonnade(c, side="right", time="morning"):
    """an open portico of the palace: tiled floor, a row of columns down one side (side="right" or "left") with the sky and the Black Sea between them, the hall's teal wall
    and purple dado down the other side, a dark coffered ceiling. Anchors: floor (y for standing figures in the middle distance), sun, vp."""
    if side == "left": c.save(); c.translate(W, 0); c.scale(-1, 1)
    doodle.LIGHT[0] = (0.7, -1.0); vx, vy = 360, 1010
    sky3(c, 0, vy + 4, time); sun = (820, 840) if time == "sunrise" else (900, 300)
    if time == "sunrise": glow(c, sun[0], sun[1], 520, "#ffcf7a", 220); c.drawCircle(sun[0], sun[1], 70, fillp(C("#fff1c4")))
    for (cx, cy, s_, sd) in ((620, 330, 1.0, 3), (930, 560, .8, 8), (700, 720, .55, 5)): cloud(c, cx, cy, s_, "#fff4e4" if time == "sunrise" else "#ffffff", "#e8a890" if time == "sunrise" else "#cfe0f2", sd)
    sea_c = ("#d08a72", "#2f6f86") if time == "sunrise" else ("#5fb6c0", TEAL_D)
    c.drawRect(skia.Rect.MakeLTRB(0, vy, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, vy), (0, 1400)], colors=[C(sea_c[0]), C(sea_c[1])])))
    c.drawPath(smooth([(560, vy + 2), (700, vy - 34), (860, vy - 20), (1100, vy - 50), (1100, vy + 4)], k=.2), fillp(C("#6f7f9a" if time != "sunrise" else "#7a5f7a")))
    for i in range(14): r = random.Random(i); x, y = r.uniform(480, 1060), r.uniform(vy + 20, 1300); ink_line(c, [(x - 22, y), (x, y - 5), (x + 22, y)], 4, C("#fff0d8" if time == "sunrise" else "#d8f2f2"))
    D = lambda d, X, Y: (vx + (X - vx) * d, vy + (Y - vy) * d)
    ds = [1.0 / (1 + i * 1.3) for i in range(9)]                            # wide spacing: sky and sea between the columns
    sty = lambda d: D(d, 1120, 1960); wal = lambda d: D(d, -60, 1960)
    fl = poly([wal(1.6), wal(.06), sty(.06), sty(1.6)]); box(c, fl, "#d9c6a0", False)
    c.save(); c.clipPath(fl, doAntiAlias=True)
    for j in range(-10, 18): hand_line(c, vx + (j * 90 - vx) * 0.05, vy + 2, vx + (j * 90 - vx) * 3.2, vy + (1960 - vy) * 3.2, dark("#d9c6a0", .6), BG * .8, seed=j)
    for dd in (1.0, .62, .42, .3, .22, .17, .13, .1, .08): a_, b_ = wal(dd), sty(dd); hand_line(c, a_[0], a_[1], b_[0], b_[1], dark("#d9c6a0", .6), BG * .8)
    c.restore()
    box(c, poly([sty(1.6), sty(.06), (sty(.06)[0], sty(.06)[1] + 14), (sty(1.6)[0], sty(1.6)[1] + 260)]), "#b8a684", dark("#b8a684", .4), BG)
    wtop = lambda d: D(d, -60, -500); wd = poly([wtop(1.6), wtop(.06), wal(.06), wal(1.6)]); box(c, wd, "#2c6f7a", False)
    c.save(); c.clipPath(wd, doAntiAlias=True)
    dado = poly([D(1.6, -60, 1350), D(.06, -60, 1350), wal(.06), wal(1.6)]); c.drawPath(dado, fillp(C("#4b2a5c")))
    for dd in (1.0, .62, .42, .3, .22, .17): a_ = D(dd, -60, 1350); b_ = wal(dd); hand_line(c, a_[0], a_[1], b_[0], b_[1], dark("#4b2a5c", .55), BG * .9)
    band = poly([D(1.6, -60, 1250), D(.06, -60, 1250), D(.06, -60, 1350), D(1.6, -60, 1350)]); c.drawPath(band, fillp(C("#1f4f58")))
    for i in range(60): dd = .06 + i * .025; a_ = D(dd, -60, 1270); b_ = D(dd + .012, -60, 1330); c.drawPath(poly([a_, (b_[0], a_[1]), b_, (a_[0], b_[1])]), strokep(C(GOLD), max(2, 7 * dd)))
    for dd in (1.0, .62, .42, .3):
        q = poly([D(dd, -60, 300), D(dd * .78, -60, 300), D(dd * .78, -60, 1150), D(dd, -60, 1150)]); c.drawPath(q, fillp(C("#34808c"))); c.drawPath(q, strokep(C(GOLD), max(2, 7 * dd)))
    c.restore(); hand_line(c, *wal(1.6), *wal(.06), dark("#2c6f7a", .4), BG * 1.3)
    fe = poly([wtop(.06), D(.06, 1120, -500), sty(.06), wal(.06)]); box(c, fe, "#e2d6bd", dark("#e2d6bd", .42), BG)
    beamtop = lambda d: D(d, 1120, -140); beambot = lambda d: D(d, 1120, -10)
    c.drawPath(poly([wtop(1.6), wtop(.06), beamtop(.06), beamtop(1.6)]), fillp(C("#2a2030")))
    for dd in (1.0, .62, .42, .3, .22, .17, .13): a_, b_ = wtop(dd), beamtop(dd); hand_line(c, a_[0], a_[1] + 30 * dd, b_[0], b_[1] + 30 * dd, C("#18121e"), BG * 1.2)
    ent = poly([beamtop(1.6), beamtop(.06), beambot(.06), beambot(1.6)]); box(c, ent, "#e2d6bd", dark("#e2d6bd", .42), BG * 1.2)
    for dd in reversed(ds):
        bx, by = sty(dd); tx_, ty_ = beambot(dd); column(c, bx - 60 * dd, ty_, by, max(24, 170 * dd), "#e6dccb", 4 if dd > .3 else 2, seed=int(dd * 100))
    wash(c, "#ffd0a0" if time == "sunrise" else "#fff4d8", 40, skia.BlendMode.kSoftLight)
    beam(c, [(1080, 0), (1080, 500), (300, 1900), (-200, 1900)], "#fff0c8" if time != "sunrise" else "#ffc890", 30, 30); vignette(c, 110)
    if side == "left": c.restore(); sun = (W - sun[0], sun[1])
    return dict(floor=1250, sun=sun, vp=(vx if side == "right" else W - vx, vy))

def pl_hall_door(c, time="morning"):
    """the reverse view of the throne hall: from the throne toward the entrance, a tall bright doorway onto the sea (backlight for a figure standing in it),
    columns either side, the purple runner leading to it, a fire tripod. Anchors: door (centre of the doorway), floor."""
    doodle.LIGHT[0] = (0.2, -1.0); vp = (560, 960); l, t, r, b = 120, 260, 960, 1160
    R_ = room(c, vp=vp, back=(l, t, r, b), wall="#2c6f7a", side="#27616b", floor="#d2ba90", floor_kind="tiles", floor2="#a98660", ceiling="#2a2030", pattern="none", wainscot=None, seed=4); ray = R_["ray"]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b)); dy0 = 930; c.drawRect(skia.Rect.MakeLTRB(l, dy0, r, b), fillp(C("#4b2a5c")))
    for x in range(l + 40, r, 132): hand_line(c, x, dy0 + 30, x + 4, b - 12, dark("#4b2a5c", .55), BG * .8)
    c.drawRect(skia.Rect.MakeLTRB(l, dy0 - 62, r, dy0), fillp(C("#1f4f58"))); meander(c, l - 10, r + 40, dy0 - 48, 30, GOLD, 6)
    c.drawRect(skia.Rect.MakeLTRB(l, t, r, t + 64), fillp(C("#e2d6bd")))
    for x in range(l + 12, r, 44): c.drawRect(skia.Rect.MakeLTRB(x, t + 30, x + 22, t + 64), fillp(dark("#e2d6bd", .7)))
    dx0, dx1, dyt = 380, 720, 360
    c.save(); c.clipRect(skia.Rect.MakeLTRB(dx0, dyt, dx1, b)); sky3(c, dyt, 960, time); cloud(c, 560, 560, .7, seed=6)
    c.drawRect(skia.Rect.MakeLTRB(dx0, 940, dx1, b), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 940), (0, b)], colors=[C("#5fb6c0"), C(TEAL_D)])))
    c.drawPath(smooth([(dx0, 946), (470, 918), (560, 934), (dx1, 912), (dx1, 950), (dx0, 950)], k=.2), fillp(C("#7d9a86")))
    for (wx, wy) in ((430, 1000), (520, 1040), (610, 990), (660, 1080)): ink_line(c, [(wx - 18, wy), (wx, wy - 5), (wx + 18, wy)], 4, C("#d8f2f2"))
    c.restore(); c.restore()
    for x in (dx0, dx1): box(c, rect(x - 18 if x == dx0 else x, dyt, x if x == dx0 else x + 18, b), "#e2d6bd", dark("#e2d6bd", .42), BG)
    box(c, rect(dx0 - 40, dyt - 40, dx1 + 40, dyt, 4), "#e2d6bd", dark("#e2d6bd", .42), BG * 1.2); star_crescent(c, (dx0 + dx1) / 2, dyt - 70, 40)
    for i, x in enumerate((l + 30, 290, 810, r - 26)): column(c, x, t + 60, b, 70, "#e6dccb", 3, seed=i + 3)
    rn = poly([(dx0 + 40, b), (dx1 - 40, b), (ray(dx1 - 40, b, H), H), (ray(dx0 + 40, b, H), H)]); box(c, rn, PURPLE, dark(PURPLE, .42), BG * 1.2)
    c.save(); c.clipPath(rn, doAntiAlias=True)
    for kx in (dx0 + 56, dx1 - 56): c.drawLine(kx, b, ray(kx, b, H), H, strokep(C(GOLD), 10))
    c.restore(); brazier(c, 140, 1320, 1.2)
    beam(c, [(dx0, dyt), (dx1, dyt), (980, 1900), (120, 1900)], "#fff4d8", 60, 30); wash(c, "#2a2050", 40); glow(c, 550, 760, 560, "#fff0d0", 170); glow(c, 140, 1060, 300, "#ffb060", 170); vignette(c, 150)
    return dict(door=((dx0 + dx1) / 2, 760), floor=1250)
@register_place("fortress_room")
def pl_fortress(c, side="default", couch_king=(420, 560, 2.085)):
    """the room in the fortress at Panticapaeum, at dusk. side:
    "default" (the kit's view: couch left, dusk window, dark door in the right wall; front = low table and lamp),
    "couch" (closer on the couch, fitted under a SEATED king: couch_king = (head x, head y, real scale k); draw him with stance="sit" and the default seat; the window is up to the right),
    "window" (toward the dusk window, no table: the still life and the daughters), "door" (the shield-and-spears wall left of the window), "table" (closer on the low table and lamp),
    "table_level" (we are at table height: a wide table edge across the frame, top at y 1060; the room soft behind; draw bowls on it at y about 1010-1060; do not add blur).
    Anchors: floor, seat_y, table (x, y), table_y, window."""
    if side == "table_level":
        _with_layer(c, lambda: (c.save(), _view_tf(c, (1.6, 515, 720)), M.fortress_room(c), c.restore()), blur=9)
        doodle.LIGHT[0] = (0.7, -1.0); top = poly([(-60, 1060), (1140, 1060), (1140, 1240), (-60, 1240)])
        c.drawPath(top, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, 1000), (0, 1240)], colors=[C("#9a6e4a"), C("#6e4c34")])))
        for i, y in enumerate((1100, 1145, 1195)): hand_line(c, -40, y, 1120, y + (i - 1) * 6, dark("#7a5236", .55), BG * .8, seed=i)
        box(c, rect(-60, 1240, 1140, 1560, 0), "#5e4030", INK, BG * 1.3)                      # the table's front board fills the low part of the frame
        for i, x in enumerate((-20, 260, 540, 820, 1100)): hand_line(c, x, 1250, x + 4, 1550, dark("#5e4030", .55), BG * .9, seed=i + 9)
        c.drawRect(skia.Rect.MakeLTRB(-60, 1240, 1140, 1300), fillp(C("#1a1020", 90)))
        c.drawRect(skia.Rect.MakeLTRB(0, 1560, W, H), fillp(C("#140e18")))
        for x in (90, 990): box(c, rect(x - 40, 1556, x + 40, H + 20, 8), "#4a3224", INK, BG * 1.2)
        c.drawRect(skia.Rect.MakeLTRB(-60, 1046, 1140, 1066), fillp(C("#b8875a"))); hand_line(c, -60, 1062, 1140, 1062, INK, BG * 1.3)
        glow(c, 980, 1000, 420, "#ffb060", 150); vignette(c, 120, "#0a0a1c")
        return dict(table_y=1060, floor=1300)
    if side == "couch":
        kx, ky, k = couch_king; seat_top = ky + 364 * k; z = 2.0; cx = 265 - (kx - 540) / z; cy = 1058 - (seat_top - 960) / z; v = (z, cx, cy)
        c.save(); _view_tf(c, v); P = M.fortress_room(c); c.restore()
        return dict(floor=_vpt(v, 0, 1230)[1], seat_y=seat_top, window=list(_vpt(v, 515, 665)))
    v = dict(window=(1.35, 515, 960), door=(1.5, 330, 820), table=(1.5, 760, 1000)).get(side)     # window: the wall meets the floor at y 1190, so things stand on the floor above the caption band
    if v: c.save(); _view_tf(c, v)
    P = M.fortress_room(c)
    if v: c.restore()
    if side == "window":
        P = {k: q for k, q in P.items() if k != "front"}
        beam(c, [(250, 905), (830, 905), (1010, 1930), (300, 1930)], "#ffcf98", 64, 40)          # the last light through the window, laid on the floor toward us
    if v:
        P = dict(P, wall_base=_vpt(v, 0, 1130)[1])
        for k in ("table", "couch"):
            if k in P: P[k] = _vpt(v, *P[k])
        if "floor" in P: P["floor"] = _vpt(v, 0, P["floor"])[1]
        if "window" in P and len(P["window"]) == 4: x0, y0 = _vpt(v, *P["window"][:2]); x1, y1 = _vpt(v, *P["window"][2:]); P["window"] = (x0, y0, x1, y1)
    return P

@register_place("night_hills")
def pl_hills(c, time="night", fire=(700, 1210), dressing=None):
    """the wild Pontic hills. time: "night" (the kit's: moon, stars, eyes in the wood) or "dusk" (the last orange light low in the sky). fire: (x, y) or None.
    dressing="camp": an army camp on the rise (tents, two Pontic standards, three fires) for the son's mutiny. Anchors: ground, fire. front = a dark trunk at the left edge."""
    P = M.night_hills(c, fire=None if dressing == "camp" else (tuple(fire) if fire else None))
    if time == "dusk":
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 1100), skia.Paint(BlendMode=skia.BlendMode.kSoftLight, Shader=skia.GradientShader.MakeLinear(points=[(0, 200), (0, 1080)], colors=[C("#6a5aa0", 0), C("#ff9a5a", 220)])))
        glow(c, 380, 980, 640, "#ff9a5a", 120)
    if dressing == "camp":
        for i, (x, y, s_) in enumerate(((150, 1090, .7), (330, 1070, .55), (690, 1074, .6), (860, 1095, .75), (1010, 1080, .5), (470, 1060, .42))):
            tn = poly([(x - 120 * s_, y), (x, y - 150 * s_), (x + 120 * s_, y)]); box(c, tn, "#8a7a5a", dark("#8a7a5a", .4), BG * .9)
            c.save(); c.clipPath(tn, doAntiAlias=True); c.drawPath(poly([(x, y - 150 * s_), (x + 120 * s_, y), (x + 10 * s_, y)]), fillp(dark("#8a7a5a", .7))); c.restore()
            c.drawPath(poly([(x - 22 * s_, y), (x, y - 60 * s_), (x + 22 * s_, y)]), fillp(C("#1a1410")))
        for x in (250, 770): standard(c, x, 1110, .42, pontic=True)
        fx, fy = tuple(fire) if fire else (560, 1150)
        for (x, y) in ((fx, fy), (230, 1180), (900, 1170)): campfire(c, x, y, 1.0 if x == fx else .8); glow(c, x, y - 40, 300, "#ff9a40", 170)
        P = dict(P, fire=(fx, fy))
    return P

def smoke_bank(c, y0=1190, y1=1500, col="#262036", rim="#3e3250", seed=11):
    """a long low bank of battle smoke across the whole width, its puffy top at about y0, solid down to y1 and below: a dark, cool ground for a caption
    over a red or orange sky (Critic RR-09: never red over red). Crisp shapes, no blur: a darker body and a lit rim along the top."""
    r = random.Random(seed); p = skia.Path(); x = -120
    while x < W + 140: rr_ = r.uniform(70, 130); p = union(p, oval(x, y0 + rr_ * .8 + r.uniform(-14, 14), rr_ * 1.25, rr_)); x += r.uniform(90, 150)
    p = union(p, rect(-40, y0 + 90, W + 40, y1 + 400))
    c.drawPath(p, fillp(C(rim))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, 22, 26), fillp(C(col))); c.restore()
    c.drawPath(p, strokep(C("#1a1424", 160), 6))
def caption_shade(c, col="#120e1c", a=150, y0=1240, y1=1490, soft=70):
    """the generic fix for a caption over a busy or same-coloured picture: a horizontal band behind the caption lines (y 1290-1440 inside it), darkened with
    soft top and bottom edges. A kept sprite, so it costs about 1 ms a frame; draw it after the picture and before the caption."""
    img, _ = cached_image("capshade", lambda cc: cc.drawRect(skia.Rect.MakeLTRB(0, 0, W, y1 - y0 + 2 * soft), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 0), (0, y1 - y0 + 2 * soft)],
                          colors=[C(col, 0), C(col, a), C(col, a), C(col, 0)], positions=[0, soft / (y1 - y0 + 2 * soft), 1 - soft / (y1 - y0 + 2 * soft), 1]))), W, int(y1 - y0 + 2 * soft), col=col, a=a, y0=y0, y1=y1, soft=soft)
    c.drawImage(img, 0, y0 - soft, LIN)
@register_place("battlefield")
def pl_battlefield(c, view="default", sky="day", armies=True, layer="all", smoke=False):
    """the field. view "default": the kit's dry plain after the fight (sky "day" or "red dusk"; armies=False for an empty plain).
    view "hill_low": frame_d, the low camera: big sky, smoke, a rise whose crest is at y 1372-1440 for x 420-930. layer="sky" draws only sky and smoke, layer="hill" only the rise
    (transparent above it, use place(..., clear=False)), so men standing behind the crest are drawn between the two. Anchors: horizon, ground, crest (under a rider).
    smoke=True: a low dark bank of battle smoke across the sky at y 1190-1500, behind the caption band (RR-09: a red caption word over the red dusk sky);
    the sun sinks into it. With view "hill_low" it is part of layer "sky", so pass smoke=True to that layer."""
    if view == "hill_low":
        doodle.LIGHT[0] = (-0.7, -1.0)
        hill = smooth([(-40, 1560), (160, 1450), (420, 1380), (700, 1372), (930, 1440), (1120, 1540), (1120, H + 40), (-40, H + 40)], k=.2)
        if layer in ("all", "sky"):
            if sky == "red dusk": sky3(c, 0, H, "red dusk")
            else: vgrad(c, (0, 0, W, H), "#3f7f96", "#f2deb0")
            cc, cu = ("#f6c4a0", "#a8505a") if sky == "red dusk" else ("#fbf3dc", "#cdbfb4")
            for (x, y, s_, sd) in ((230, 330, 1.5, 2), (900, 520, 1.1, 5), (160, 900, 1.2, 9)): cloud(c, x, y, s_, cc, cu, sd)
            if sky == "red dusk": glow(c, 820, 1250, 700, "#ffb070", 150); c.drawCircle(820, 1250, 120, fillp(C("#ffd9a0", 230)))
            if smoke: smoke_bank(c, 1190, H, *(("#2a1e30", "#4a3046") if sky == "red dusk" else ("#3a3a48", "#5a5866")))
            for (x, wd, hg, sd) in ((90, 110, 900, 1), (1010, 90, 700, 2)):
                r = random.Random(sd); p = skia.Path()
                for i in range(9): t_ = i / 8; p = union(p, oval(x + 70 * t_ * t_ + r.uniform(-20, 20), 1300 - hg * t_, wd * (.35 + .9 * t_), wd * (.3 + .6 * t_)))
                c.drawPath(p, fillp(C("#4a3440" if sky == "red dusk" else "#6d6470"))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, -24, -30), fillp(C("#6a4a54" if sky == "red dusk" else "#8a8088"))); c.restore()
            if sky != "red dusk": wash(c, "#ffdfa0", 40, skia.BlendMode.kSoftLight); glow(c, 540, 500, 900, "#fff0c0", 80)
        if layer in ("all", "hill"):
            hc = "#6e4a3a" if sky == "red dusk" else "#9a8250"; box(c, hill, hc, dark(hc, .4), BG * 1.4)
            c.save(); c.clipPath(hill, doAntiAlias=True); c.drawPath(moved(hill, 0, 120), fillp(dark(hc, .78))); c.drawPath(moved(hill, 0, 330), fillp(dark(hc, .56))); grass_marks(c, 1400, H, "#c9ae7a" if sky != "red dusk" else "#b07a62", 26, 5); c.restore()
        return dict(horizon=1380, ground=1420, crest=(640, 1420))
    P = M.battlefield(c, armies=armies)
    if sky == "red dusk": c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#d04a3a", 90), BlendMode=skia.BlendMode.kSoftLight)); glow(c, 540, 1100, 900, "#ff9060", 80)
    if smoke: caption_shade(c, "#1a1424", 140)                                  # the plain view has no sky behind the band: darken it instead
    return P
@register_place("table_top")
def pl_table_top(c, wood="#7a5236", light="warm"):
    """a table top seen from straight above: wide planks of `wood` with grain, knots and joins, lighter in the middle. light: "warm" (golden), "cool" (blue night),
    "lamp" (one warm pool from the top right, dark corners). The three woods of the shot list: #7a5236, #5e4a3a, #6a5038."""
    doodle.LIGHT[0] = (0.6, -1.0); r = random.Random(7); pw = 230; x = -60; i = 0
    while x < W + 60:
        col = lite(wood, .06) if i % 2 else (C(wood) if i % 3 else dark(wood, .92)); c.drawRect(skia.Rect.MakeLTRB(x, 0, x + pw, H), fillp(col))
        for j in range(7): gx = x + r.uniform(16, pw - 16); c.drawPath(smooth([(gx, -20), (gx + r.uniform(-14, 14), 500), (gx + r.uniform(-18, 18), 1000), (gx + r.uniform(-14, 14), 1500), (gx, H + 20)], False), strokep(dark(wood, .74), r.uniform(2.5, 5)))
        for j in range(2): kx, ky = x + r.uniform(40, pw - 40), r.uniform(100, H - 100); c.drawPath(oval(kx, ky, 18, 34), fillp(dark(wood, .6))); c.drawPath(oval(kx, ky, 30, 52), strokep(dark(wood, .7), 4))
        hand_line(c, x, -20, x + r.uniform(-6, 6), H + 20, dark(wood, .38), BG * 1.2, seed=i); x += pw; i += 1
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(W * .5, H * .45), radius=H * .6, colors=[C("#ffffff", 30), C("#ffffff", 0)])))
    if light == "warm": wash(c, "#ffc070", 60, skia.BlendMode.kSoftLight); vignette(c, 110, "#1a0e08")
    elif light == "cool": wash(c, "#4a6a9a", 120, skia.BlendMode.kMultiply); vignette(c, 140, "#060a1c")
    else: wash(c, "#1a1020", 120, skia.BlendMode.kMultiply); glow(c, 900, 260, 1100, "#ffb060", 170); vignette(c, 170, "#0a0608")
    return dict(floor=H)

@register_place("parchment")
def pl_parchment(c, col="#e8d8b0"):
    """a sheet of parchment filling the frame (for diagrams): rough darker edges, a few stains, the dark table at the corners"""
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#2a1c16"))); r = random.Random(3)
    pts = [(40 + r.uniform(-12, 12), y) for y in range(60, H - 40, 120)] + [(x, H - 50 + r.uniform(-10, 10)) for x in range(60, W - 40, 120)] + [(W - 40 + r.uniform(-12, 12), y) for y in range(H - 60, 40, -120)] + [(x, 50 + r.uniform(-10, 10)) for x in range(W - 60, 40, -120)]
    sh = smooth(pts, k=.1); c.drawPath(moved(sh, 10, 16), fillp(C("#000000", 140), 8)); c.drawPath(sh, fillp(C(col)))
    c.save(); c.clipPath(sh, doAntiAlias=True)
    for i in range(46): x, y = r.uniform(0, W), r.uniform(0, H); c.drawPath(oval(x, y, r.uniform(40, 160), r.uniform(10, 40), r.uniform(-30, 30)), fillp(dark(col, .95) if i % 2 else lite(col, .12)))
    for i in range(5): x, y = r.uniform(120, W - 120), r.uniform(200, H - 200); rr = r.uniform(50, 110); c.drawPath(oval(x, y, rr, rr * .8), strokep(C("#a8865a", 60), 8))
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(W / 2, H / 2), radius=H * .62, colors=[C("#8a6a3a", 0), C("#8a6a3a", 0), C("#6a4a2a", 150)], positions=[0, .6, 1])))
    c.restore(); c.drawPath(sh, strokep(C("#7a5a3a"), 5)); return dict()

@register_place("prison_cell")
def pl_cell(c, shaft=True):
    """the stone cell. shaft=False: the same cell with the window's shaft of light gone out (crossfade(c, place("prison_cell"), place("prison_cell", shaft=False), t)).
    Slide the close bars in with bars(c, p)."""
    ob = M.beam
    if not shaft: M.beam = lambda *a, **k: None
    try: P = M.prison_cell(c)
    finally: M.beam = ob
    if not shaft: wash(c, "#0a0c1c", 60); c.drawCircle(394, 514, 22, fillp(C("#0a0c1c", 140)))
    return {k: v for k, v in P.items() if k != "front"}

@register_place("asia_town")
def pl_asia_town(c, time="morning"):
    """a plain street in a Greek town of Roman Asia: whitewashed houses with tiled roofs down the left, a stoa of columns down the right, the street running to green hills,
    morning light. Anchors: floor (y for standing figures), vp. For the grey version: place("asia_town", grey=.6)."""
    doodle.LIGHT[0] = (0.6, -1.0); vx, vy = 520, 930
    sky3(c, 0, vy + 10, "morning"); cloud(c, 300, 300, 1.1, seed=2); cloud(c, 820, 460, .8, seed=7)
    hills(c, vy - 10, "#7f9a86", 60, 3); hills(c, vy + 10, "#6f8a6a", 40, 8)
    D = lambda d, X, Y: (vx + (X - vx) * d, vy + (Y - vy) * d)
    rd = poly([D(3, -300, 1960), D(.05, -300, 1960), D(.05, 1300, 1960), D(3, 1300, 1960)]); c.drawPath(rd, fillp(C("#c9a878")))
    c.save(); c.clipPath(rd, doAntiAlias=True)
    for j in range(-8, 14): hand_line(c, vx, vy, vx + (j * 110 - vx) * 4, vy + (1960 - vy) * 4, dark("#c9a878", .7), BG * .7, seed=j)
    for dd in (1.0, .7, .5, .36, .27, .2, .15, .11, .08): a_, b_ = D(dd, -300, 1960), D(dd, 1300, 1960); hand_line(c, a_[0], a_[1], b_[0], b_[1], dark("#c9a878", .7), BG * .7)
    c.restore()
    cols_ = ("#f1ead8", "#e8d9bc", "#f4eee2", "#e2d2b4"); r = random.Random(5); hs = []; d = 1.6
    while d > .07: hs.append(d); d *= .66
    for d in reversed(hs):                                                  # houses on the left, far to near
        d2 = d * .66; q = poly([D(d, -300, 300), D(d2, -300, 300), D(d2, -300, 1960), D(d, -300, 1960)]); hc = cols_[r.randrange(4)]; box(c, q, hc, dark(hc, .45), max(3, BG * d))
        rf = poly([D(d, -360, 300), D(d2, -360, 300), D(d2, -250, 150), D(d, -250, 150)]); box(c, rf, "#b0503c", dark("#b0503c", .45), max(3, BG * d))
        dm = (d + d2) / 2; door = poly([D(dm * 1.08, -300, 1960), D(dm * .92, -300, 1960), D(dm * .92, -300, 1400), D(dm * 1.08, -300, 1400)]); c.drawPath(door, fillp(C("#5a3a2c"))); c.drawPath(door, strokep(dark("#5a3a2c", .5), max(2, 6 * d)))
        wi = poly([D(d * .97, -300, 760), D(d * .86, -300, 760), D(d * .86, -300, 980), D(d * .97, -300, 980)]); c.drawPath(wi, fillp(C("#3a2a2a")))
    ds = []; d = 1.6
    while d > .07: ds.append(d); d *= .72
    ent = poly([D(1.6, 1180, 140), D(.07, 1180, 140), D(.07, 1180, 260), D(1.6, 1180, 260)]); box(c, ent, "#e2d6bd", dark("#e2d6bd", .42), BG)
    for d in reversed(ds):                                                  # the stoa on the right
        x_, y0_ = D(d, 1250, 260); _, y1_ = D(d, 1250, 1960); column(c, x_, y0_, y1_, max(18, 150 * d), "#ece2cf", 3 if d > .3 else 2, seed=int(d * 50))
    wash(c, "#fff0c8", 40, skia.BlendMode.kSoftLight); glow(c, 760, 300, 700, "#fff4d8", 90); vignette(c, 100)
    return dict(floor=1250, vp=(vx, vy))

@register_place("limbo")
def pl_limbo(c, col="teal", pattern="star", floor=True):
    """the plain ground for jokes and close-ups: teal by default, or a name in M.LIMBO (slate, night, sand, ...); NEVER purple (the kit turns a purple hex to teal)"""
    return M.limbo(c, col=col, pattern=pattern, floor=floor)

@register_place("war_room")
def pl_war_room(c):
    """a rival king's war room, for the inset panel: a red wall with a shield, a spear rack, a table of toy soldiers close to us (front). Put the rival king
    (courtier n=1, pose point) behind the table at about (520, 760) s .9."""
    doodle.LIGHT[0] = (-0.5, -1.0)
    room(c, vp=(600, 900), back=(160, 380, 980, 1160), wall="#8a3a32", side="#74302a", floor="#b98a5a", floor_kind="planks", ceiling="#2e2024", pattern="dots", wainscot="#4a2a26", seed=3)
    c.save(); c.translate(780, 640); round_shield(c, 0, 0, .9); c.restore()
    for i in range(4): spear(c, 240 + i * 46, 1090, 620, -4 + i * 3, .8)
    box(c, rect(200, 1100, 440, 1140, 6), "#6b4a3a", INK, BG)
    wash(c, "#2a1430", 50); glow(c, 600, 700, 700, "#ffc080", 90); vignette(c, 120)
    def front(c):
        table(c, 300, 1060, 1440, 180, "#7a5236", drop=320)
        for row in range(2):
            for i in range(7):
                x = 420 + i * 78 + row * 34; y = 1360 + row * 48; col = (RED if i % 2 else "#3f5fa8")
                c.drawPath(rect(x - 13, y - 36, x + 13, y, 6), fillp(C(col))); c.drawPath(rect(x - 13, y - 36, x + 13, y, 6), strokep(INK, 5)); c.drawCircle(x, y - 46, 13, fillp(C("#f4efe4"))); c.drawCircle(x, y - 46, 13, strokep(INK, 5))
    return dict(floor=1200, front=front)
# ---- the map
def map_P(view="wide", crop=None):
    """the projection numbers of a map view; crop="asia_minor" gives a closer frame on Anatolia (Roman Asia to Pontus)"""
    if crop == "asia_minor": return dict(lon0=32.0, lat0=39.4, k=118.0, ox=540, oy=880)
    return dict(M.MAP_VIEWS[view])
def map_proj(view="wide", crop=None):
    """pr(lon, lat) -> (x, y) on screen for a map view: the same projection black_sea_map draws with. M.PLACES has rome, sinope, fort, athens, ephesus, pergamon."""
    P = map_P(view, crop); tilt = P.pop("tilt", 0); m = skia.Matrix(); m.setRotate(-tilt, P["ox"], P["oy"])
    def pr(lo, la): q = m.mapXY(*project(lo, la, **P)); return q.x(), q.y()
    return pr
def map_region(name, view="wide", crop=None):
    """a region as a screen path (clip it with map_land(view) to keep it off the sea): "pontus" (the kingdom on the south shore), "peak" (88 BC: Anatolia, Colchis, the Bosporus),
    "crimea" (the Bosporan kingdom left at the end), "crimea_west" (Crimea west of the fortress), "asia_minor" (Roman Asia and its neighbours), "rome" (Italy and the west)."""
    pr = map_proj(view, crop); sm = lambda pts: smooth([pr(*p) for p in pts], k=.2)
    if name in ("pontus", "core"): return sm([(34.3, 42.3), (36.5, 41.9), (39.5, 41.4), (41.8, 41.8), (41.6, 40.6), (39.0, 39.9), (36.6, 40.0), (34.5, 40.6)])
    if name == "peak": return union(map_region("pontus", view, crop), map_region("crimea", view, crop), sm([(25.8, 40.8), (34.5, 42.6), (41.9, 41.9), (42.2, 39.0), (37.0, 36.4), (30.0, 35.8), (25.8, 36.3)]))
    if name == "crimea": return union(poly([pr(32.3, 46.04), pr(36.6, 46.04), pr(36.6, 44.2), pr(32.3, 44.2)]), sm([(36.6, 45.5), (38.0, 45.7), (38.5, 44.9), (37.4, 44.5), (36.6, 44.9)]))
    if name == "crimea_west": return poly([pr(32.0, 46.4), pr(36.32, 46.4), pr(36.32, 44.0), pr(32.0, 44.0)])
    if name == "asia_minor": return sm([(26.0, 40.3), (29.6, 40.6), (31.5, 41.1), (34.0, 41.5), (36.0, 40.2), (36.0, 37.0), (31.0, 36.5), (28.0, 36.6), (26.2, 37.6)])
    if name == "rome": return sm([(6.6, 43.6), (7.2, 45.6), (10, 46.4), (13.6, 46.2), (14.2, 45.2), (19.3, 40.2), (18.8, 38.6), (15.6, 36.2), (12, 36.4), (7.6, 38.6), (7.8, 41.6)])
    raise KeyError(name)
_LAND = {}
def map_land(view="wide", crop=None):
    """the land of a map view as a screen path (everything but the seas), for clipping fills and placing dots"""
    k = (view, crop)
    if k not in _LAND:
        P = map_P(view, crop); tilt = P.pop("tilt", 0); m = skia.Matrix(); m.setRotate(-tilt, P["ox"], P["oy"])
        def L_(pts): p = skia.Path(land(pts, **P)); p.transform(m); return p
        _LAND[k] = minus(rect(-1400, -1400, W + 1400, H + 1400), union(L_(M.MED), L_(M.BLACK_SEA), L_(M.AZOV), L_(M.MARMARA), L_(M.RED_SEA)))
    return _LAND[k]

@register_place("black_sea_map")
def pl_map(c, view="wide", crop=None, pontus="core", rome=True, labels=True, dots=("rome", "sinope", "fort"), table=None):
    """the map (kit black_sea_map). view: "wide" | "tall" | "flat" | "sea" | "pontus" | "crimea"; crop="asia_minor" for a closer frame on Anatolia (use with view="sea").
    pontus: "core" | "peak" | "crimea" | None. table: the king's table edge in front(c) (default: yes for "wide"). Anchors: every place in M.PLACES as (x, y), e.g. P["sinope"]."""
    P = M.black_sea_map(c, view=view, pontus=pontus, rome=rome, labels=labels, dots=tuple(dots or ()), P=map_P(view, crop) if crop else None)
    out = {k: v for k, v in P.items() if isinstance(v, tuple)}
    if table or (table is None and view == "wide" and not crop): out["front"] = P["front"]
    return out

# ============================================================ OVERLAYS. Every one takes p (entrance progress 0..1, overshoot already in p, so it may pass 1) and alpha.
# p <= 0 draws nothing. Unless said otherwise p scales the thing up from its own middle (a pop); use p = 1 for "already there from the cut".
RED_INK, GREEN = "#d0282e", POISON
def _alpha_layer(c, alpha):
    if alpha < 1: c.saveLayerAlpha(None, int(255 * clamp(alpha)))
    else: c.save()
_FACES = {}
def _font(size, font=None):
    nm = font or LETTER_FONT
    if nm not in _FACES: _FACES[nm] = doodle.face(nm)
    return skia.Font(_FACES[nm], size)

_LET = {}
def _letters_img(s, size, fill, edge, font, shadow, align):
    """the lettering drawn once as a sprite: (image, ox, oy, width), (ox, oy) = the sprite's corner relative to the text's anchor"""
    k = (s, size, fill, edge, font, shadow, align)
    if k not in _LET:
        f = _font(size, font); w = f.measureText(s); x0 = -w / 2 if align == "c" else 0; by = size * .36; pad = size * .3
        ox, oy = x0 - pad, -size * 1.0; sw, sh = int(w + 2 * pad + size * .1), int(size * 1.95)
        sf = skia.Surface(max(1, sw), max(1, sh)); cc = sf.getCanvas(); cc.clear(0); cc.translate(-ox, -oy)
        if shadow: cc.drawString(s, x0 + size * .05, by + size * .08, f, strokep(C("#000000", 150), size * .2)); cc.drawString(s, x0 + size * .05, by + size * .08, f, fillp(C("#000000", 150)))
        cc.drawString(s, x0, by, f, strokep(C(edge), size * .2)); cc.drawString(s, x0, by, f, fillp(C(fill)))
        _LET[k] = (sf.makeImageSnapshot(), ox, oy, w)
    return _LET[k]
def letters(c, s, x, y, size, fill=CREAM, edge=INKC, rot=0, p=1.0, alpha=1.0, align="c", font=None, shadow=True):
    """THE lettering style of this video (titles, tags, counters, tickets, marks, speech): heavy rounded capitals, a thick dark edge, a hard offset shadow, no glow.
    (x, y) = the middle of the capitals (align "c"), or their left end (align "l"). p pops it from its middle. Returns the width.
    Drawn once per (text, size, colours) as a kept sprite: the thick glyph edge costs 30-50 ms to stroke, the sprite under 1 ms."""
    if p <= 0 or alpha <= 0: return 0
    img, ox, oy, w = _letters_img(s, round(size, 1), fill, edge, font, shadow, align)
    c.save(); c.translate(x, y)
    if rot: c.rotate(rot)
    if p != 1: c.scale(p, p)
    c.drawImage(img, ox, oy, LIN, skia.Paint(Alphaf=clamp(alpha)) if alpha < 1 else None); c.restore(); return w
def text_width(s, size, font=None): return _font(size, font).measureText(s)
SAFE_X = (60, 960)                                                          # the safe box's sides
_INK = {}
def letters_ink(s, size, fill=CREAM, edge=INKC, font=None, shadow=True):
    """the left and right ends of what letters() actually inks (edge and shadow included), relative to its centre anchor"""
    k = (s, round(size, 1), fill, edge, font, shadow)
    if k not in _INK:
        img, ox, oy, w = _letters_img(s, round(size, 1), fill, edge, font, shadow, "c")
        a = np.frombuffer(img.tobytes(), np.uint8).reshape(img.height(), img.width(), 4)[:, :, 3]; xs = np.where(a.any(0))[0]
        _INK[k] = (ox + int(xs[0]), ox + int(xs[-1]) + 1) if len(xs) else (0, 0)
    return _INK[k]
def letters_fit(c, s, x, y, size, fill=CREAM, edge=INKC, alpha=1.0, x0=None, x1=None, font=None, shadow=True):
    """letters() centred on x by its INK (not its advance width) and shrunk until the ink fits inside the safe box around x (x0..x1, default the largest
    span centred on x inside SAFE_X, e.g. 120..960 for x 540). Returns the size used."""
    x0 = SAFE_X[0] if x0 is None else x0; x1 = SAFE_X[1] if x1 is None else x1; half = min(x - x0, x1 - x)
    l, r = letters_ink(s, size, fill, edge, font, shadow)
    if r - l > 2 * half: size = size * 2 * half / (r - l) * .995; size = math.floor(size * 10) / 10; l, r = letters_ink(s, size, fill, edge, font, shadow)
    letters(c, s, x - (l + r) / 2, y, size, fill, edge, alpha=alpha, font=font, shadow=shadow); return size

def stroke_on(c, pts, p, col=RED_INK, w=14, edge=True):
    """a hand-drawn stroke through pts, drawn on up to p (0..1): strikes, arrows, circles, dashed lines use it"""
    if p <= 0: return None
    path = smooth(pts, False) if len(pts) > 2 else poly(pts, False); m = skia.PathMeasure(path, False); L = m.getLength(); seg = skia.Path(); m.getSegment(0, L * clamp(p), seg, True)
    if edge: c.drawPath(seg, strokep(C(INKC), w + 8))
    c.drawPath(seg, strokep(C(col), w)); pos, tan = m.getPosTan(L * clamp(p)); return (pos.x(), pos.y(), math.degrees(math.atan2(tan.y(), tan.x())))
def strike(c, x0, y0, x1, y1, p, col=RED_INK, w=14):
    """a strike-through drawn on (Choreographer: 5 frames, in_cubic, complete on L), a little rising and bowed"""
    return stroke_on(c, [(x0, y0 + 6), ((x0 + x1) / 2, (y0 + y1) / 2 - 4), (x1, y1 - 6)], p, col, w)
def ring_mark(c, cx, cy, rx, ry, p, col=RED_INK, w=12):
    """a circle drawn round something by hand, starting top-left and overlapping its start"""
    pts = [(cx + rx * math.cos(a) * (1 + .04 * math.sin(3 * a)), cy + ry * math.sin(a)) for a in [math.radians(-150 + i * 12) for i in range(33)]]; return stroke_on(c, pts, p, col, w)
def arrow(c, pts, p, col=CREAM, w=12, head=34):
    """a hand-drawn arrow along pts, drawn on up to p, with its head at the current end"""
    r = stroke_on(c, pts, p, col, w)
    if r and p > .15:
        x, y, a = r; hd = poly([(x + math.cos(math.radians(a)) * head * .5, y + math.sin(math.radians(a)) * head * .5), (x + math.cos(math.radians(a + 140)) * head, y + math.sin(math.radians(a + 140)) * head), (x + math.cos(math.radians(a - 140)) * head, y + math.sin(math.radians(a - 140)) * head)])
        c.drawPath(hd, strokep(C(INKC), 8)); c.drawPath(hd, fillp(C(col)))

def title(c, s, x, y, size=100, p=1.0, alpha=1.0, sub=None, sub_size=None, fill=CREAM, rot=0):
    """a title (120 BC, MITHRIDATES, BITUITUS + sub "NAMED BY APPIAN", end-card lines). sub = a small second line under it."""
    letters(c, s, x, y, size, fill, rot=rot, p=p, alpha=alpha)
    if sub: letters(c, sub, x, y + size * .62 + (sub_size or size * .4) * .7, sub_size or size * .4, fill, p=p, alpha=alpha)
def tag(c, s, x, y, size=60, p=1.0, alpha=1.0, strike_p=0.0, strike_col=RED_INK, plate="#2a1e24", fill=CREAM):
    """a label on a dark rounded plate (INTERPRETER). strike_p draws a red line through it (strike_tag)."""
    if p <= 0 or alpha <= 0: return
    w = text_width(s, size) + size * .9; h = size * 1.35
    _alpha_layer(c, alpha); c.translate(x, y); c.scale(p, p)
    pl_ = rect(-w / 2, -h / 2, w / 2, h / 2, h * .3); c.drawPath(moved(pl_, 6, 9), fillp(C("#000000", 140))); c.drawPath(pl_, fillp(C(plate))); c.drawPath(pl_, strokep(C(CREAM), 5))
    letters(c, s, 0, 0, size, fill, shadow=False)
    if strike_p > 0: strike(c, -w / 2 - 10, 8, w / 2 + 10, -8, strike_p, strike_col, size * .13)
    c.restore()
def tag_arrow(c, s, x, y, to, size=56, p=1.0, alpha=1.0):
    """a tag with an arrow drawn from it to `to` (ABOUT 13 pointing at the boy)"""
    if p <= 0 or alpha <= 0: return
    _alpha_layer(c, alpha); sx_ = x + (to[0] - x) * .35; sy_ = y - size * .8 if to[1] < y else y + size * .8
    arrow(c, [(sx_, sy_), ((sx_ + to[0]) / 2 + 20, (sy_ + to[1]) / 2), to], clamp(p), CREAM, 10, 30)
    tag(c, s, x, y, size, min(p, 1.2)); c.restore()
def mark(c, s, x, y, size=170, col=GREEN, p=1.0, alpha=1.0, rot=-8):
    """a big single mark in colour: the green "?" of shot 6"""
    letters(c, s, x, y, size, col, rot=rot, p=p, alpha=alpha)

def source_tag(c, text, p=1.0, alpha=1.0, x=64, y=226, w=470, h=78):
    """the source badge: a small parchment scroll top-left inside the safe box, naming who says so (SAYS PLINY ...). p unrolls it from the left (9 frames, out_cubic);
    p = 1 is simply there. Screen-fixed: draw it after finish(), outside camera()."""
    if p <= 0 or alpha <= 0: return
    p = clamp(p); ww = max(30, w * p); r_ = h * .5
    _alpha_layer(c, alpha)
    body = rect(x + 10, y + 6, x + ww - 10, y + h - 6, 6); c.drawPath(moved(body, 6, 9), fillp(C("#000000", 120))); c.drawPath(body, fillp(C(PAPER)))
    c.save(); c.clipPath(body, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x, y + h * .62, x + ww, y + h), fillp(C(PAPER_D, 160)))
    f = _font(min(h * .54, (w - 70) / max(1, len(text)) * 1.75)); tw = f.measureText(text); tx = x + w / 2 - tw / 2; c.drawString(text, tx, y + h * .5 + h * .16, f, fillp(C("#4a2a1e"))); c.restore()
    c.drawPath(body, strokep(C(INKC), 5))
    for xx in (x, x + ww - 20):                                             # the two rollers
        rl = rect(xx, y - 4, xx + 20, y + h + 4, 9); c.drawPath(rl, fillp(C("#c49a5a"))); c.drawPath(rl, strokep(C(INKC), 5)); c.drawRect(skia.Rect.MakeLTRB(xx + 11, y, xx + 17, y + h), fillp(C("#8a6234")))
    c.restore()

def counter(c, value, x, y, size=100, label=None, label_pos="right", pulse=0.0, glow_a=0.0, prev=None, flip=1.0, alpha=1.0, p=1.0, fill=CREAM):
    """a running counter in the lettering style: value (number or text) big, label small beside it ("right"), above it ("above") or before it ("left").
    Counter run: value = round(v0 + (v1 - v0) * (f - f0) / (f1 - f0)), no easing. pulse: 0..0.12 extra scale on the landing; glow_a: the landing glow (0..255).
    flip: 0..1 for a flip from prev to value (the old number slides up and out, the new comes up from below), no bounce."""
    if p <= 0 or alpha <= 0: return
    s_ = str(value); sz = size * (1 + pulse); f = _font(sz)
    if glow_a: glow_s(c, x, y, size * 1.6, "#fff0b0", int(glow_a))
    _alpha_layer(c, alpha); c.translate(x, y); c.scale(p, p)
    if flip < 1 and prev is not None:
        t = ease("out_cubic", flip); c.save(); c.clipRect(skia.Rect.MakeLTRB(-2000, -sz * .75, 2000, sz * .75))
        letters(c, str(prev), 0, -sz * 1.1 * t, sz, fill, alpha=1 - t, shadow=False); letters(c, s_, 0, sz * 1.1 * (1 - t), sz, fill, shadow=False); c.restore()
    else: letters(c, s_, 0, 0, sz, fill)
    if label:
        ls = size * .36; w = f.measureText(s_)
        if label_pos == "right": letters(c, label, w / 2 + 20 + text_width(label, ls) / 2, sz * .2, ls, fill)
        elif label_pos == "left": letters(c, label, -w / 2 - 20 - text_width(label, ls) / 2, sz * .2, ls, fill)
        else: letters(c, label, 0, -sz * .72 - ls * .3, ls, fill)
    c.restore()

def ticket(c, x, y, s, size=100, state="plain", strike_p=0.0, p=1.0, rot=-4, alpha=1.0):
    """a numbered queue ticket (paper, notched sides, a perforated stub, a red number). size = the number's height. state: "plain", "struck" (a red cross line, strike_p draws it),
    "crushed" (squeezed into a ball). (x, y) = its middle."""
    if p <= 0 or alpha <= 0: return
    if state == "crushed": _alpha_layer(c, alpha); c.translate(x, y); c.scale(p, p); M.ticket_crushed(c, 0, 0, size / 70, s); c.restore(); return
    w, h = size * 1.5, size * 1.6
    _alpha_layer(c, alpha); c.translate(x, y); c.rotate(rot); c.scale(p, p)
    tk = minus(rect(-w / 2, -h / 2, w / 2, h / 2, 10), union(oval(-w / 2, 0, h * .13, h * .13), oval(w / 2, 0, h * .13, h * .13)))
    c.drawPath(moved(tk, 8, 12), fillp(C("#000000", 130))); c.drawPath(tk, fillp(C("#f3e6c4"))); c.save(); c.clipPath(tk, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(-w / 2, h * .26, w / 2, h / 2), fillp(C("#e0cc9e"))); c.drawRect(skia.Rect.MakeLTRB(w / 2 - w * .16, -h / 2, w / 2, h / 2), fillp(C("#000000", 26))); c.restore()
    for i in range(9): c.drawCircle(-w / 2 + w * (i + .5) / 9, h * .26, 3.2, fillp(C("#8a7448")))
    c.drawPath(tk, strokep(C(INKC), max(5, size * .06)))
    letters(c, "No.", -w * .2, -h * .3, size * .22, "#4a2a1e", edge="#f3e6c4", shadow=False); letters(c, s, 0, -h * .02, size, RED_INK, shadow=False)
    if state == "struck" or strike_p > 0: strike(c, -w * .55, h * .3, w * .55, -h * .3, strike_p if strike_p > 0 else 1.0, RED_INK, size * .14)
    c.restore()
def ticket_row(c, texts, x, y, size=100, gap=150, struck=(), strike_p=None, crushed=(), p=1.0, alpha=1.0):
    """a row of tickets centred on x: struck = indexes already crossed out; strike_p = {index: p} for one being crossed now; crushed = indexes shown crushed"""
    n = len(texts); strike_p = strike_p or {}
    for i, s in enumerate(texts):
        xx = x + (i - (n - 1) / 2) * gap * (size / 100) * 1.4
        ticket(c, xx, y, s, size, "crushed" if i in crushed else ("struck" if i in struck else "plain"), strike_p.get(i, 1.0 if i in struck else 0.0), p, rot=(-4, 3, -2, 4)[i % 4], alpha=alpha)
def hanging_sign(c, x0, y0, x1, y1, text, plate=None, angle=0.0, p=1.0, alpha=1.0):
    """a board hanging on two ropes from the top edge (NOW SERVING) with a small number plate hung under it. angle: the swing in degrees about the top middle
    (the shot gives a decaying loop). p drops it in (0 = above the frame)."""
    if p <= 0: return
    cx = (x0 + x1) / 2; w, h = x1 - x0, y1 - y0; drop = (1 - clamp(p)) * -(y1 + 40)
    _alpha_layer(c, alpha); c.translate(cx, drop); c.rotate(angle)
    for q in (-1, 1): c.drawLine(q * w * .36, -20, q * w * .36, y0 + 20, strokep(C(INKC), 11)); c.drawLine(q * w * .36, -20, q * w * .36, y0 + 20, strokep(C("#c9a86a"), 5))
    bd = rect(-w / 2, y0, w / 2, y1, 16); c.drawPath(moved(bd, 8, 12), fillp(C("#000000", 130))); box(c, bd, "#8a5a36", C(INKC), 9)
    c.save(); c.clipPath(bd, doAntiAlias=True)
    for i in range(1, 4): hand_line(c, -w / 2, y0 + h * i / 4, w / 2, y0 + h * i / 4, dark("#8a5a36", .6), 5, seed=i)
    c.restore(); fs = min(h * .42, w / max(1, len(text)) * 1.5); letters(c, text, 0, (y0 + y1) / 2, fs, CREAM)
    if plate is not None:
        py = y1 + 30; c.drawLine(0, y1 - 6, 0, py, strokep(C(INKC), 8)); pb = rect(-h * .4, py, h * .4, py + h * .7, 12); c.drawPath(moved(pb, 6, 9), fillp(C("#000000", 120))); box(c, pb, "#f3e6c4", C(INKC), 8); letters(c, str(plate), 0, py + h * .35, h * .5, RED_INK, shadow=False)
    c.restore()

# ---- hands, bowls, drops
def bowl_top(c, x, y, s=1.0, liquid=None, level=1.0, col=GOLD):
    """the phiale seen from straight above (table tops, diagrams): a gold ring, the hollow, the liquid as a disc sized by level (0..1), a highlight. (x, y) = its centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(oval(8, 12, 70, 70), fillp(C("#000000", 110), 6)); g = Group(out=7, inn=4)
    g.part(oval(0, 0, 66, 66), C(col), dark(col, .66), amount=12, after=lambda c: (c.drawPath(oval(0, 0, 52, 52), fillp(dark(col, .78))), c.drawPath(oval(0, 0, 52, 52), strokep(dark(col, .5), 4)),
           c.drawPath(oval(0, 0, 50 * math.sqrt(clamp(level)), 50 * math.sqrt(clamp(level))), fillp(C(liquid))) if liquid and level > 0 else None,
           [c.drawLine(52 * math.cos(math.radians(a)), 52 * math.sin(math.radians(a)), 64 * math.cos(math.radians(a)), 64 * math.sin(math.radians(a)), strokep(dark(col, .55), 3)) for a in range(0, 360, 30)],
           c.drawPath(oval(-22, -24, 16, 7, -40), fillp(C("#ffffff", 140)))))
    g.draw(c); c.restore()
    if liquid == POISON and level > 0: glow_s(c, x, y, 120 * s, POISON, 110)
def bowl_tipped(c, x, y, s=1.0, spill=None, tilt=100):
    """the phiale lying on its side (still life, shot 47), (x, y) = where it rests; spill = a liquid colour for a small pool beside it (wine), None for none"""
    if spill: c.drawPath(smooth([(x - 40 * s, y + 6 * s), (x + 40 * s, y - 4 * s), (x + 150 * s, y + 2 * s), (x + 170 * s, y + 18 * s), (x + 60 * s, y + 26 * s), (x - 30 * s, y + 22 * s)], k=.2), fillp(C(spill)))
    c.drawPath(oval(x + 10 * s, y + 14 * s, 80 * s, 12 * s), fillp(C("#000000", 110), 4)); phiale(c, x, y - 34 * s, s, liquid=None, tilt=tilt)
def drop(c, x, y, s=1.0, col=POISON, splash=0.0, alpha=1.0):
    """one falling drop (x, y = its tip... the round bottom); splash 0..1 turns it into two rings spreading where it landed (and fades)"""
    if alpha <= 0: return
    _alpha_layer(c, alpha)
    if splash <= 0:
        d = smooth([(x, y - 46 * s), (x + 17 * s, y - 8 * s), (x + 14 * s, y + 12 * s), (x, y + 20 * s), (x - 14 * s, y + 12 * s), (x - 17 * s, y - 8 * s)], k=.2)
        c.drawPath(d, strokep(C(INKC), 6 * s)); c.drawPath(d, fillp(C(col))); c.drawPath(oval(x - 6 * s, y + 2 * s, 4 * s, 7 * s), fillp(C("#ffffff", 180)))
        if col == POISON: glow_s(c, x, y, 60 * s, POISON, 120)
    else:
        for k_ in (1.0, .55):
            r = (20 + 70 * splash * k_) * s; c.drawPath(oval(x, y, r, r * .3), strokep(C(col, int(255 * (1 - splash))), 6 * s))
        for q in (-1, 1): c.drawCircle(x + q * 30 * s * (.5 + splash), y - 40 * s * math.sin(math.pi * min(1, splash * 1.4)), 6 * s, fillp(C(col, int(255 * (1 - splash)))))
    c.restore()
def hand_edge(c, edge, at, to, p=1.0, sleeve="#5b2d86", cuff=None, holds=None, hand="grip", alpha=1.0, w=78, s=1.0):
    """a hand and forearm entering from an edge of the frame ("top", "left", "right", "bottom"): at = its position along that edge (x for top/bottom, y for left/right),
    to = (x, y) where the hand stops; p slides it in (0 = off the frame, 1 = at `to`; 12 frames out_cubic, stops dead). sleeve / cuff colours (purple with a gold cuff
    for the king's seal hand; lilac #b79adf and peach #f0a888 for the daughters). holds: "seal", "bowl_empty", "poison_bowl", "bowl_top", "bowl_top_poison", or a function(c, hx, hy)."""
    if p <= 0 or alpha <= 0: return
    ex, ey = dict(top=(at, -200), bottom=(at, H + 200), left=(-200, at), right=(W + 200, at))[edge]
    hx, hy = ex + (to[0] - ex) * p, ey + (to[1] - ey) * p; ang = math.degrees(math.atan2(hy - ey, hx - ex)) + 90
    _alpha_layer(c, alpha)
    arm_ = tube([(ex, ey), (hx, hy)], w * s); c.drawPath(arm_, strokep(C(INKC), 12 * s)); c.drawPath(arm_, fillp(C(sleeve)))
    c.save(); c.clipPath(arm_, doAntiAlias=True); nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang)); c.drawPath(moved(arm_, nx * w * .45 * s, ny * w * .45 * s), fillp(shade_of(sleeve, .7))); c.restore()
    ux, uy = (hx - ex), (hy - ey); L_ = math.hypot(ux, uy) or 1; ux, uy = ux / L_, uy / L_
    if cuff: cp = capsule(hx - uy * w * .55 * s - ux * 18 * s, hy + ux * w * .55 * s - uy * 18 * s, hx + uy * w * .55 * s - ux * 18 * s, hy - ux * w * .55 * s - uy * 18 * s, 22 * s); c.drawPath(cp, strokep(C(INKC), 10)); c.drawPath(cp, fillp(C(cuff)))
    mo = oval(hx, hy, w * .42 * s, 10 * s, ang); c.drawPath(mo, fillp(shade_of(sleeve, .42))); c.drawPath(mo, strokep(C(INKC), 4))
    hpx, hpy = hx + ux * 10 * s, hy + uy * 10 * s
    doodle.draw_hand(c, hpx, hpy, ang, hand, scale=s * 1.25, layer="back")
    if holds:
        if callable(holds): holds(c, hpx + ux * 60 * s, hpy + uy * 60 * s)
        elif holds == "seal": seal_stamp(c, hpx + ux * 40 * s, hpy + uy * 40 * s, s * 1.2)
        elif holds in ("bowl_top", "bowl_top_poison"): bowl_top(c, hpx + ux * 70 * s, hpy + uy * 70 * s, s, POISON if holds.endswith("poison") else None)
        else: phiale(c, hpx + ux * 50 * s, hpy + uy * 50 * s, s * 1.1, liquid=POISON if "poison" in holds else None)
    doodle.draw_hand(c, hpx, hpy, ang, hand, scale=s * 1.25, layer="front"); c.restore()
    return hx, hy

# ---- cards, tablets, bubbles, speech
def menu_tablet(c, x, y, w=560, h=820, heading="MENU", lines=("THE KING", "HIS SON"), strike_p=None, ring_p=None, p=1.0, alpha=1.0, topdown=True):
    """a wax writing tablet seen from above: a wooden frame, dark wax, the heading and lines scratched pale into it. (x, y) = top-left.
    strike_p = {line: p} draws a red line through a line; ring_p = {line: p} circles one. No hand. Returns the middle (x, y) of each line."""
    if p <= 0 or alpha <= 0: return []
    strike_p = strike_p or {}; ring_p = ring_p or {}; cx, cy = x + w / 2, y + h / 2
    _alpha_layer(c, alpha); c.translate(cx, cy); c.scale(p, p); c.translate(-cx, -cy)
    fr = rect(x, y, x + w, y + h, 22); c.drawPath(moved(fr, 12, 18), fillp(C("#000000", 140), 4)); box(c, fr, "#a8743e", C(INKC), 9)
    wx = rect(x + 44, y + 44, x + w - 44, y + h - 44, 10); box(c, wx, "#3c3424", C(INKC), 6)
    c.save(); c.clipPath(wx, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x, y + h * .55, x + w, y + h), fillp(C("#000000", 40))); c.restore()
    for q in (y + h * .3, y + h * .7): c.drawCircle(x + 22, q, 8, fillp(C("#5a3a20"))); c.drawLine(x - 10, q, x + 18, q, strokep(C("#c9a86a"), 6))
    letters(c, heading, cx, y + 150, 92, "#e8dcb8", edge="#1e1a12", shadow=False); hand_line(c, x + 110, y + 220, x + w - 110, y + 216, C("#e8dcb8"), 6)
    pos = []
    for i, s in enumerate(lines):
        ly = y + 360 + i * 190; letters(c, s, cx, ly, 70, "#e8dcb8", edge="#1e1a12", shadow=False); tw = text_width(s, 70); pos.append((cx, ly))
        if strike_p.get(i, 0) > 0: strike(c, cx - tw / 2 - 20, ly, cx + tw / 2 + 20, ly, strike_p[i], RED_INK, 16)
        if ring_p.get(i, 0) > 0: ring_mark(c, cx, ly, tw / 2 + 50, 70, ring_p[i], RED_INK, 13)
    c.restore(); return pos
def checklist(c, x0, y0, x1, y1, heading="MORNING ROUTINE", items=(), ticks=None, tick_cols=None, p=1.0, alpha=1.0):
    """a paper card with a heading and a list of lines, each with a box; ticks = {index: p} draws each tick on (p 1 = ticked). tick_cols = colour of each tick."""
    if p <= 0 or alpha <= 0: return
    ticks = ticks or {}; tick_cols = tick_cols or [CREAM] * len(items); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    _alpha_layer(c, alpha); c.translate(cx, cy); c.rotate(2); c.scale(p, p); c.translate(-cx, -cy)
    cd = rect(x0, y0, x1, y1, 14); c.drawPath(moved(cd, 10, 16), fillp(C("#000000", 130), 3)); box(c, cd, PAPER, C(INKC), 8)
    c.save(); c.clipPath(cd, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 150), fillp(C(PURPLE))); c.restore()
    hs = min(52, (x1 - x0 - 60) / max(1, len(heading)) * 1.55); letters(c, heading, cx, y0 + 76, hs, CREAM)
    n = max(1, len(items)); dy = (y1 - y0 - 200) / n
    for i, s in enumerate(items):
        ly = y0 + 200 + dy * (i + .5) - dy * .2; bx = x0 + 44; bs = 52
        c.drawPath(rect(bx, ly - bs / 2, bx + bs, ly + bs / 2, 8), strokep(C(INKC), 7)); letters(c, s, bx + bs + 26, ly, min(46, (x1 - bx - bs - 50) / max(1, len(s)) * 1.6), "#2a1e24", edge=PAPER, align="l", shadow=False)
        tp = ticks.get(i, 0)
        if tp > 0: stroke_on(c, [(bx + 6, ly), (bx + bs * .42, ly + bs * .42), (bx + bs + 22, ly - bs * .9)], tp, tick_cols[i] if i < len(tick_cols) else CREAM, 15)
    c.restore()
def _script_marks(c, kind, x0, y0, x1, y1, text=None):
    r = random.Random(dict(greek=1, wedges=2, curls=3, angles=4).get(kind, 5)); cy = (y0 + y1) / 2; ink = C("#2a1e24")
    if kind == "greek" and text:
        f = skia.Font(doodle.face("arialbd.ttf"), min((y1 - y0) * .5, (x1 - x0) / max(1, len(text)) * 1.5)); w = f.measureText(text); c.drawString(text, (x0 + x1) / 2 - w / 2, cy + f.getSize() * .36, f, fillp(ink)); return
    x = x0 + 8
    while x < x1 - 24:
        if kind == "wedges":
            for j in range(r.randint(1, 3)): a = r.choice((0, 90, 45)); c.save(); c.translate(x + j * 6, cy + r.uniform(-14, 14)); c.rotate(a); c.drawPath(poly([(0, -10), (16, 0), (0, 10)]), fillp(ink)); c.drawLine(12, 0, 30, 0, strokep(ink, 3.5)); c.restore()
            x += 34
        elif kind == "curls":
            c.drawPath(smooth([(x, cy + 8), (x + 6, cy - 12), (x + 14, cy - 4), (x + 8, cy + 6), (x + 18, cy + 10), (x + 24, cy - 6)], False), strokep(ink, 4.5)); x += 30
        else:
            c.drawPath(poly([(x, cy + 14), (x + 6, cy - 14), (x + 14, cy + 6), (x + 22, cy - 12)], False), strokep(ink, 4.5)); x += 30
def bubble(c, x, y, w, h, script="greek", text=None, tail_to=None, p=1.0, alpha=1.0):
    """a speech bubble (x, y = top-left) with writing in one of four scripts: "greek" (shows `text` in Greek letters), "wedges", "curls", "angles" (invented marks,
    no readable words). tail_to = the point the tail aims at. p pops it from the tail's root (9 frames, out_cubic, 6 %)."""
    if p <= 0 or alpha <= 0: return
    cx, cy = x + w / 2, y + h / 2; tx, ty = tail_to or (cx, y + h + 60)
    _alpha_layer(c, alpha); ax_ = cx + (tx - cx) * .25; ay_ = cy + (ty - cy) * .25; c.translate(ax_, ay_); c.scale(p, p); c.translate(-ax_, -ay_)
    b = rect(x, y, x + w, y + h, h * .4); dx_, dy_ = tx - cx, ty - cy; L_ = math.hypot(dx_, dy_) or 1; nx, ny = -dy_ / L_, dx_ / L_
    tl = poly([(cx + nx * 26, cy + ny * 26), (cx + dx_ * .62, cy + dy_ * .62), (cx - nx * 26, cy - ny * 26)]); sh = union(b, tl)
    c.drawPath(moved(sh, 7, 11), fillp(C("#000000", 120))); c.drawPath(sh, fillp(C("#fbf7ee"))); c.drawPath(sh, strokep(C(INKC), 8))
    _script_marks(c, script, x + 24, y + 18, x + w - 24, y + h - 18, text); c.restore()
def speech_text(c, lines, shown, x0, y0, size=50, pitch=84, tail_to=None, alpha=1.0, fill=CREAM):
    """a spoken line written beside the speaker, in the lettering style: lines = [["I'LL", "DO"], ["MY", "OWN"], ["TRANSLATING."]]; shown = how many words are visible
    (each appears plainly on its word frame) or a list of per-word p (0..1, 2 frames 0.9 -> 1). x0, y0 = left end and middle of the first line. tail_to: a small tick toward the mouth."""
    if alpha <= 0: return
    words = [w for ln in lines for w in ln]; ps = shown if isinstance(shown, (list, tuple)) else [1.0 if i < shown else 0.0 for i in range(len(words))]
    if not any(q > 0 for q in ps): return
    _alpha_layer(c, alpha); k = 0
    if tail_to and ps[0] > 0: stroke_on(c, [(x0 - 20, y0 + 10), ((x0 + tail_to[0]) / 2, (y0 + tail_to[1]) / 2 - 10), tail_to], 1.0, fill, 8)
    for li, ln in enumerate(lines):
        x = x0
        for wd in ln:
            q = ps[k] if k < len(ps) else 0; w = text_width(wd, size)
            if q > 0: letters(c, wd, x + w / 2, y0 + li * pitch, size, fill, p=.9 + .1 * clamp(q))
            x += w + size * .35; k += 1
    c.restore()

# ---- panels, scrolls, letters, crowds
def inset_panel(c, x0, y0, x1, y1, p=1.0, content=None, alpha=1.0, border=CREAM, icon_=None):
    """an inset picture in a frame (a thought or a "meanwhile"): grows from its middle (p: 12-18 frames out_back 8 %). content = a skia image (e.g. inset_war_room()) fitted
    to cover the panel, or a function(c, x0, y0, x1, y1) drawn clipped inside it."""
    if p <= 0 or alpha <= 0: return
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; _alpha_layer(c, alpha); c.translate(cx, cy); c.rotate(-2); c.scale(p, p); c.translate(-cx, -cy)
    pn = rect(x0, y0, x1, y1, 18); c.drawPath(moved(pn, 12, 18), fillp(C("#000000", 150), 4)); c.save(); c.clipPath(pn, doAntiAlias=True)
    if isinstance(content, skia.Image):
        iw, ih = content.width(), content.height(); k = max((x1 - x0) / iw, (y1 - y0) / ih); c.drawImageRect(content, skia.Rect.MakeXYWH(cx - iw * k / 2, cy - ih * k / 2, iw * k, ih * k), LIN)
    elif content: content(c, x0, y0, x1, y1)
    c.restore(); c.drawPath(pn, strokep(C(INKC), 18)); c.drawPath(pn, strokep(C(border), 8)); c.restore()
def inset_war_room():
    """the content of the shot 18 inset: a rival king (a Persian-capped courtier) leaning over a table of toy soldiers, pointing, in his war room. A kept image (1080 x 1920)."""
    def draw(c):
        pl = place("war_room"); draw_place(c, pl)
        place_actor(c, dict(who="courtier", x=520, y=700, s=1.05, view="34", face=1, pose="point", expr="grin", stance="lean_in", opt=dict(n=1)))
        draw_front(c, pl)
    return cached_image("inset_war_room", draw)[0]
def icon(c, name, x, y, size=110, p=1.0, alpha=1.0, col=CREAM):
    """small flat icons in the lettering style: "crossed_swords", "fortress" (a walled tower with a gate), "skull"-free by design. size = its height."""
    if p <= 0 or alpha <= 0: return
    _alpha_layer(c, alpha); c.translate(x, y); c.scale(p * size / 110, p * size / 110)
    if name == "crossed_swords":
        for a in (-40, 40):
            c.save(); c.rotate(a); b = union(poly([(-9, -70), (0, -86), (9, -70), (9, 30), (-9, 30)]), rect(-30, 26, 30, 38, 6), rect(-7, 36, 7, 66, 4), oval(0, 70, 10, 10))
            c.drawPath(b, strokep(C(INKC), 14)); c.drawPath(b, fillp(C(col))); c.restore()
    elif name == "fortress":
        b = union(rect(-70, -20, 70, 50), rect(-40, -70, 40, -10), *[rect(-70 + i * 36, -38, -48 + i * 36, -18) for i in range(5)], *[rect(-40 + i * 30, -88, -22 + i * 30, -68) for i in range(3)])
        c.drawPath(b, strokep(C(INKC), 14)); c.drawPath(b, fillp(C(col))); g_ = union(rect(-16, 14, 16, 50), oval(0, 14, 16, 16)); c.drawPath(g_, fillp(C(INKC)))
        c.drawPath(rect(-8, -50, 8, -30, 3), fillp(C(INKC)))
    c.restore()
def scroll_unroll(c, x, y, w=600, h=1700, n=36, p=1.0, heading=None, sub=None, alpha=1.0):
    """the antidote recipe (kit recipe_scroll) unrolling downward: (x, y) = top middle, h = its full length; p = how much is unrolled (0..1). heading / sub: written at the top.
    The full scroll is kept as one image, so a long travelling scroll costs one image draw a frame."""
    def draw(c):
        doodle.LIGHT[0] = (-0.5, -1.0); recipe_scroll(c, w / 2 + 40, 40, w, h, n, roll_bottom=False)
        if heading: letters(c, heading, w / 2 + 40, 40 + 140, 76, "#5a2a1e", edge=PAPER, shadow=False)
        if sub: letters(c, sub, w / 2 + 40, 40 + 240, 56, "#5a2a1e", edge=PAPER, shadow=False)
    img, _ = cached_image("scroll", draw, int(w + 80), int(h + 100), w=w, h=h, n=n, heading=heading, sub=sub)
    if p <= 0 or alpha <= 0: return
    shown = 60 + h * clamp(p); _alpha_layer(c, alpha)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w, y - 200, x + w, y - 40 + shown)); c.drawImage(img, x - w / 2 - 40, y - 40, LIN); c.restore()
    by = y - 40 + shown; rl = rect(x - w / 2 - 22, by - 18, x + w / 2 + 22, by + 22, 18); box(c, rl, "#e3cf9f", C(INKC), 7); c.drawRect(skia.Rect.MakeLTRB(x - w / 2 - 22, by + 4, x + w / 2 + 22, by + 20), fillp(C("#b99f6c")))
    c.restore()
def sealed_letters(c, x, y, n=5, sealed=4, spread=620, stamp_p=None, p=1.0, alpha=1.0, seal_col="#6a2a8a"):
    """letters on the table from above: n rolled papyrus letters tied with cord, fanned over `spread` px round (x, y); the first `sealed` carry a purple wax seal with the star;
    stamp_p (0..1) stamps the next one (the seal grows from 160 % and lands)."""
    if p <= 0 or alpha <= 0: return
    _alpha_layer(c, alpha)
    for i in range(n):
        t = i / max(1, n - 1) - .5; lx = x + t * spread; ly = y + (abs(t) * 160 if n > 1 else 0) + (i % 2) * 40; a = t * 40
        c.save(); c.translate(lx, ly); c.rotate(a + 90); c.scale(p, p); g = Group(out=7, inn=4)
        g.part(rect(-170, -46, 170, 46, 40), C("#efe0b8"), C("#c9b184"), amount=16, after=lambda c: [c.drawLine(k_, -44, k_ + 6, 44, strokep(C("#c9b184"), 3)) for k_ in (-120, -40, 60, 130)])
        g.part(oval(-170, 0, 22, 46), C("#e3cf9f"), None); g.draw(c); c.drawLine(10, -50, 16, 50, strokep(C(INKC), 11)); c.drawLine(10, -50, 16, 50, strokep(C("#b0784a"), 6))
        sp = 1.0 if i < sealed else (stamp_p if (stamp_p is not None and i == sealed) else 0)
        if sp > 0: k_ = 1 + .6 * (1 - ease("in_cubic", sp)); c.save(); c.translate(14, 0); c.scale(k_, k_); c.drawPath(oval(0, 0, 40, 38), fillp(C(INKC))); c.drawPath(oval(0, 0, 34, 32), fillp(C(seal_col))); star_crescent(c, 0, 6, 22, "#c9a0e0", line=False); c.restore()
        c.restore()
    c.restore()
ROW_CLOTHES = ("#7d6f86", "#8f7f66", "#6f8790", "#94705f", "#6f7a5f", "#857a8c")
def _mixc(a, b, t):
    ca, cb = [[int(h.lstrip("#")[k:k + 2], 16) for k in (0, 2, 4)] for h in (a, b)]; return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ca, cb))
def _row_person(cc, x, yb, u, kind, cloth, head, ink, lw, rr):
    """one crowd figure, feet at yb, scale u: sloped shoulders wider than the head, a head with its own outline, and one of six head shapes"""
    yt = yb - 175 * u; hx, hy, hr = x + rr.uniform(-4, 4) * u, yt - 30 * u, 40 * u
    bd = smooth([(x - 38 * u, yt - 2 * u), (x - 60 * u, yt + 26 * u), (x - 55 * u, yt + 110 * u), (x - 58 * u, yb), (x + 58 * u, yb), (x + 55 * u, yt + 110 * u), (x + 60 * u, yt + 26 * u), (x + 38 * u, yt - 2 * u)], k=.2)
    def part(p, col, sh=True):
        cc.drawPath(p, strokep(ink, lw)); cc.drawPath(p, fillp(C(col)))
        if sh: cc.save(); cc.clipPath(p, doAntiAlias=True); cc.drawPath(minus(p, moved(p, -16 * u, -8 * u)), fillp(C("#1a1424", 60))); cc.restore()
    hd = oval(hx, hy, hr, hr * .98)
    if kind == "veil":                                                     # a woman's mantle over the head, down onto the shoulders
        part(bd, cloth); part(union(oval(hx, hy - 4 * u, hr + 9 * u, hr + 8 * u), smooth([(hx - hr - 9 * u, hy), (x - 62 * u, yt + 40 * u), (x + 62 * u, yt + 40 * u), (hx + hr + 9 * u, hy)], k=.2)), _mixc(cloth, "#e8dcc4", .45))
        part(oval(hx + 3 * u, hy + 6 * u, hr * .74, hr * .78), head, False); return
    part(bd, cloth); part(hd, head, False)
    crown = minus(oval(hx, hy - 3 * u, hr + 5 * u, hr + 5 * u), oval(hx + rr.uniform(-3, 3) * u, hy + hr * .42, hr * .92, hr * .9))      # hair with a curved hairline, lower at the temples
    if kind == "hair": part(crown, rr.choice(("#3a3038", "#4a3a30", "#2e2a34")), False)
    elif kind == "bun": part(union(crown, oval(hx, hy - hr - 6 * u, 17 * u, 15 * u)), "#5a4034", False)
    elif kind == "cap": part(union(minus(oval(hx, hy - 6 * u, hr + 6 * u, hr + 8 * u), rect(hx - 80 * u, hy - 10 * u, hx + 80 * u, hy + 80 * u)), oval(hx + hr * .55, hy - hr - 2 * u, 18 * u, 13 * u, -20)), _mixc(cloth, "#2a2430", .35), False)
    elif kind == "grey": part(crown, "#b8b4be", False)
def figure_rows(c, rows=8, y_near=1180, y_far=420, per_row=(9, 12, 15, 18, 22, 26, 30, 34), col="#8a8f9c", alphas=None):
    """rows of anonymous people (no faces: the shot names no one), near to far, each row smaller and paler; alphas = per-row alpha (fade them in near to far).
    Redrawn after the Critic's RR-05 (identical grey rounded shapes read as gravestones): every figure has sloped shoulders wider than its head, a separate outlined head,
    one of six head shapes (bare, hair, bun, Phrygian cap, grey hair, a woman's mantle), its own height (children among them) and one of six muted clothes colours
    pulled toward `col` and paler with distance; neighbours overlap. Each row is one kept image (same arguments and placing as before)."""
    alphas = alphas if alphas is not None else [1.0] * rows
    for r_ in reversed(range(rows)):
        a = alphas[r_] if r_ < len(alphas) else 1
        if a <= 0: continue
        t = r_ / max(1, rows - 1); y = y_near + (y_far - y_near) * (1 - (1 - t) ** 1.6); k = 1.0 * (1 - t) + .22 * t; n = per_row[r_] if r_ < len(per_row) else per_row[-1]
        def draw(cc, n=n, k=k, r_=r_, t=t):
            rr = random.Random(r_ * 7 + 3); far = .25 + .45 * t                 # far rows sink toward the ground colour
            ink = dark(col, .45); people = []
            for i in range(n):
                xx = (i + .5 + (r_ % 2) * .5) * W / n + rr.uniform(-18, 18) * k; ch = rr.random() < .12
                h = rr.uniform(.72, .8) if ch else rr.uniform(.88, 1.1); kind = rr.choice(("bare", "hair", "hair", "bun", "cap", "grey", "veil", "hair"))
                cloth = _mixc(_mixc(rr.choice(ROW_CLOTHES), col, .25), col, far * .5); cloth = _mixc(cloth, "#c8ccd6", .3 * t)
                head = _mixc("#ece8f0", col, .2 + .35 * t)
                people.append((rr.random(), xx, h, kind, cloth, head))
            for (_, xx, h, kind, cloth, head) in sorted(people):            # drawn in a shuffled order, so who overlaps whom varies along the row
                _row_person(cc, xx, 400 + 190 * k, k * h, kind, cloth, head, ink, 7 * k, rr)
        img, _ = cached_image("rows2", draw, W, 700, n=n, k=round(k, 3), r=r_, col=col)
        c.drawImage(img, 0, y - 400 - 190 * k, LIN, skia.Paint(Alphaf=a) if a < 1 else None)          # the feet of the row stand on y

# ---- effects
def puff(c, x, y, t, col=POISON, size=1.0):
    """a cartoon puff from the mortar: round lumps that swell, rise and fade over t (0..1; 24 frames)"""
    if t <= 0 or t >= 1: return
    r = random.Random(17); a = 1 - ease("in_cubic", t); g = ease("out_cubic", t)
    for i in range(7):
        ang = math.radians(-90 + r.uniform(-70, 70)); d = 60 + 120 * g * r.uniform(.6, 1.2); rr = (40 + 50 * g) * r.uniform(.7, 1.2) * size
        px, py = x + math.cos(ang) * d * size, y + math.sin(ang) * d * size - 60 * g * size; cl = lite(col, .25 * (i % 3) / 2) if isinstance(col, str) else col
        c.drawCircle(px, py, rr, strokep(C(INKC, int(200 * a)), 7)); c.drawCircle(px, py, rr, skia.Paint(AntiAlias=True, Color=cl, Alphaf=a * .92))
    glow_s(c, x, y - 60 * size, 220 * size, col, int(140 * a))
def glow_in(c, x, y, r, col=POISON, alpha=130, t=1.0, grow=1.0):
    """a glow that fades in (9 frames, out_cubic) and keeps growing slowly (grow: 1 -> 1.15 over 18 more frames)"""
    if t <= 0: return
    glow_s(c, x, y, r * grow, col, int(alpha * clamp(t)))
def dashed_line(c, x0, y0, x1, y1, p=1.0, col="#5a3a2c", w=8, dash=26, gap=18):
    """a dashed line drawn on from (x0, y0) toward (x1, y1) up to p (diagrams)"""
    if p <= 0: return
    L_ = math.hypot(x1 - x0, y1 - y0); n = L_ * clamp(p); d = 0.0; ux, uy = (x1 - x0) / (L_ or 1), (y1 - y0) / (L_ or 1)
    while d < n: e = min(n, d + dash); c.drawLine(x0 + ux * d, y0 + uy * d, x0 + ux * e, y0 + uy * e, strokep(C(col), w)); d += dash + gap
def magnifier(c, x, y, r=160, p=1.0, inner=None, zoom=1.8, alpha=1.0):
    """a magnifying glass over (x, y): a lens of radius r with a dark rim and a handle down to the right. inner(c) = what to draw magnified (it is drawn scaled by zoom about
    (x, y), clipped to the lens). p pops it in."""
    if p <= 0 or alpha <= 0: return
    _alpha_layer(c, alpha); c.translate(x, y); c.scale(p, p); c.translate(-x, -y)
    hd = capsule(x + r * .72, y + r * .72, x + r * 1.55, y + r * 1.55, 34); c.drawPath(hd, strokep(C(INKC), 10)); c.drawPath(hd, fillp(C("#6b4a3a")))
    lens = oval(x, y, r, r); c.save(); c.clipPath(lens, doAntiAlias=True); c.drawPaint(fillp(C("#e8f2f0", 90)))
    if inner: c.save(); c.translate(x, y); c.scale(zoom, zoom); c.translate(-x, -y); inner(c); c.restore()
    c.drawPath(oval(x - r * .35, y - r * .4, r * .32, r * .14, -40), fillp(C("#ffffff", 150))); c.restore()
    c.drawPath(lens, strokep(C(INKC), 30)); c.drawPath(lens, strokep(C("#8a8f9c"), 18)); c.drawPath(lens, strokep(C("#c9cfd6"), 6)); c.restore()
def glint(c, x, y, size=40, t=1.0):
    """a four-pointed sparkle (t 0..1 grows and fades it)"""
    if t <= 0 or t >= 1: return
    k = math.sin(math.pi * t) * size; st = poly([(x, y - k), (x + k * .18, y - k * .18), (x + k, y), (x + k * .18, y + k * .18), (x, y + k), (x - k * .18, y + k * .18), (x - k, y), (x - k * .18, y - k * .18)])
    glow_s(c, x, y, k * 2.2, "#fff4d0", int(200 * math.sin(math.pi * t))); c.drawPath(st, fillp(C("#ffffff")))
def rays(c, x, y, t=1.0, col="#ffd870", n=14, r0=160, r1=1500, turn=0.0, alpha=1.0):
    """a fan of light rays behind a figure (the crowning): t 0..1 grows them, turn rotates them slowly (6 degrees a second)"""
    if t <= 0 or alpha <= 0: return
    p = skia.Path()
    for i in range(n):
        a0 = math.radians(turn + i * 360 / n); a1 = a0 + math.radians(360 / n * .45); rr = r0 + (r1 - r0) * clamp(t)
        p.addPath(poly([(x + r0 * math.cos(a0), y + r0 * math.sin(a0)), (x + rr * math.cos(a0), y + rr * math.sin(a0)), (x + rr * math.cos(a1), y + rr * math.sin(a1)), (x + r0 * math.cos(a1), y + r0 * math.sin(a1))]))
    c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial(center=(x, y), radius=r1, colors=[C(col, int(150 * alpha)), C(col, 0)])))
def sun_ray(c, x, y, t=1.0, col="#fff0c0", width=380, length=1700, ang=24):
    """a broad shaft of sunlight from (x, y) falling down-left at ang degrees from vertical, fading in with t"""
    if t <= 0: return
    a = math.radians(ang); dx, dy = -math.sin(a) * length, math.cos(a) * length; nx, ny = math.cos(a) * width / 2, math.sin(a) * width / 2
    beam(c, [(x - nx * .4, y - ny * .4), (x + nx * .4, y + ny * .4), (x + dx + nx, y + dy + ny), (x + dx - nx, y + dy - ny)], col, int(90 * clamp(t)), 26)
def zzz(c, pts, f, period=40, alpha=1.0):
    """sleeping Zs at pts [(x, y, size)], rising and fading in a 40-frame cycle, three staggered"""
    for i, (x, y, sz) in enumerate(pts):
        ph = ((f + i * period / 3) % period) / period; a = math.sin(math.pi * ph) * alpha
        letters(c, "Z", x + 10 * ph, y - 40 * ph, sz, "#dfe8ff", edge="#0c1030", rot=-12 + i * 5, alpha=a, shadow=False)
def bars(c, p=1.0, side=-1, col="#0c0a14", from_="left"):
    """close cell bars in front of everything, sliding in from an edge with p (10 frames)"""
    if p <= 0: return
    c.save(); c.translate(-(1 - clamp(p)) * W * (1 if from_ == "left" else -1), 0); foreground(c, "bars", col, 2, side); c.restore()
def moon_at(c, x, y, r=98):
    """the moon alone, to move across a night sky (draw the sky place without... the kit's night_hills moon stays; use this over a dusk sky)"""
    glow_s(c, x, y, r * 4, "#9fc0ff", 70); moon(c, x, y, r)

# ---- the map pieces
def map_fill(c, region, col, t=1.0, view="wide", crop=None, alpha=200):
    """fill a map region (name or path) clipped to the land, fading in with t (20 frames, in_out_cubic, half on L)"""
    if t <= 0: return
    p = inter(map_region(region, view, crop) if isinstance(region, str) else region, map_land(view, crop)); c.drawPath(p, fillp(C(col, int(alpha * clamp(t))))); c.drawPath(p, strokep(C("#2a1e24", int(220 * clamp(t))), 5))
def map_spread(c, region, col, origin, t, stop=None, view="crimea", crop=None, alpha=220):
    """a colour spreading over a region from origin (x, y): t 0..1 grows a circle over it; stop = (cx, cy, r): it never enters that circle and a ring of the colour is drawn there
    once it arrives (the son's teal stopping round the fortress)"""
    if t <= 0: return
    reg = inter(map_region(region, view, crop) if isinstance(region, str) else region, map_land(view, crop)); R_ = 1400 * ease("in_out_cubic", t)
    p = inter(reg, oval(origin[0], origin[1], R_, R_))
    if stop: p = minus(p, oval(stop[0], stop[1], stop[2], stop[2]))
    c.drawPath(p, fillp(C(col, alpha)))
    if stop and math.hypot(stop[0] - origin[0], stop[1] - origin[1]) - stop[2] < R_:
        c.drawPath(oval(stop[0], stop[1], stop[2], stop[2]), strokep(C(INKC), 16)); c.drawPath(oval(stop[0], stop[1], stop[2], stop[2]), strokep(C(col), 9))
def map_arrow(c, pts, p, col=RED_INK, w=16):
    """an arrow along map points (from map_proj or the place's anchors), drawn on up to p; a long one at steady speed (linear) from one word to the next"""
    arrow(c, pts, p, col, w, 46)
def map_points(region, n, view="sea", crop=None, seed=3, margin=24):
    """n points spread inside a region on the land (towns for the red dots), always the same for the same arguments"""
    reg = inter(map_region(region, view, crop), map_land(view, crop)); b = reg.getBounds(); r = random.Random(seed); out = []; tries = 0
    while len(out) < n and tries < 5000:
        tries += 1; x, y = r.uniform(b.left(), b.right()), r.uniform(b.top(), b.bottom())
        if reg.contains(x, y) and all(math.hypot(x - a, y - b_) > margin * 2.4 for a, b_ in out) and SAFE[0] < x < SAFE[2] and SAFE[1] < y < SAFE[3]: out.append((x, y))
    return out
def map_dots(c, pts, col=RED_INK, ring=0.0, r=17, p=1.0):
    """red dots on the map; ring 0..1 turns each filled dot into a hollow ring (the towns emptied of Romans), staggered a little along the list"""
    for i, (x, y) in enumerate(pts):
        q = clamp(ring * 1.4 - i * .4 / max(1, len(pts))); rr = r * p
        if rr <= 0: continue
        c.drawCircle(x, y, rr + 6, fillp(C(INKC))); c.drawCircle(x, y, rr, fillp(C(col)))
        if q > 0: c.drawCircle(x, y, rr * .72 * q, fillp(C("#d8c79c")))

# ---- the peak props
def snap_standard(c, x, y, s=1.5, break_y=900, t=-1, fall_frames=18, pontic=True, dark_=False, rot=0.0, sy=1.0, fall_ang=None, fall_p=None, vector=False):
    """the Pontic standard in the foreground ((x, y) = foot of the pole). t = frames since the snap (negative: whole). On the snap the top half above break_y tips over and
    falls out of the frame (in_cubic, turning about the break) and the broken stump shows splinters. dark_=True draws it as a dark foreground silhouette with a lit edge.
    Whole, rot (degrees) and sy bend it about its foot (the strain before the snap). fall_ang (degrees, positive = over to the left) and fall_p (0..1 of the drop) take the
    fall from the beat sheet instead of the built-in 18-frame fall. vector=True draws the kit's standard() each frame instead of the kept image
    (use it under a turned camera: turning vectors is free, turning an image is not)."""
    if t < 0 and (rot or sy != 1):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, sy); c.translate(-x, -y); snap_standard(c, x, y, s, break_y, -1, fall_frames, pontic, dark_, vector=vector); c.restore(); return
    if t >= 0 and fall_ang is not None:
        u = clamp(fall_p or 0.0); return _snap_draw(c, x, y, s, break_y, pontic, dark_, -fall_ang, 900 * ease("in_cubic", u), -120 * ease("in_cubic", u), vector)
    if t < 0: return _snap_draw(c, x, y, s, break_y, pontic, dark_, None, 0, 0, vector)
    u = clamp(t / max(1, fall_frames)); return _snap_draw(c, x, y, s, break_y, pontic, dark_, -70 * ease("in_cubic", u), 900 * ease("in_cubic", u), -120 * ease("in_cubic", u), vector)
def standard_img(s=1.5, pontic=True):
    """the kept image of the standard (600 x 1500, the foot of the pole at (300, 1400))"""
    def draw(cc):
        doodle.LIGHT[0] = (-0.7, -1.0); standard(cc, 300, 1400, s, pontic=pontic)
    return cached_image("standard", draw, 600, 1500, s=s, pontic=pontic)[0]
def _snap_draw(c, x, y, s, break_y, pontic, dark_, ang, dy, dx, vector=False):
    def draw(cc):
        doodle.LIGHT[0] = (-0.7, -1.0); standard(cc, 300, 1400, s, pontic=pontic)
    img, _ = cached_image("standard", draw, 600, 1500, s=s, pontic=pontic)
    ox, oy = x - 300, y - 1400
    paint = skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.55, 0, 0, 0, 0, 0, .5, 0, 0, 0, 0, 0, .55, 0, 0, 0, 0, 0, 1, 0])) if dark_ else None
    def art():
        if vector: old = doodle.LIGHT[0]; doodle.LIGHT[0] = (-0.7, -1.0); standard(c, x, y, s, pontic=pontic); doodle.LIGHT[0] = old
        else: c.drawImage(img, ox, oy, LIN, paint)
    if ang is None: art(); return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(ox, break_y, ox + 600, oy + 1500)); art(); c.restore()
    for q in (-1, 1): c.drawPath(poly([(x + q * 12 * s, break_y + 2), (x + q * 4 * s, break_y - 26 * s), (x, break_y + 4)]), fillp(C("#c9a070"))); c.drawPath(poly([(x + q * 12 * s, break_y + 2), (x + q * 4 * s, break_y - 26 * s), (x, break_y + 4)]), strokep(C(INKC), 4))
    c.save(); c.translate(x + dx, break_y + dy); c.rotate(ang); c.translate(-x, -break_y); c.clipRect(skia.Rect.MakeLTRB(ox, oy, ox + 600, break_y)); art(); c.restore()
def sword_diadem(c, px, py, s=1.25, drop=1.0, swing=0.0, glint_t=0.0, diadem=True, kind="celtic", from_y=-100, dy=None):
    """the last picture: a long sword standing point-down with its point at (px, py), the hilt up; the white diadem hung on the hilt (a loop round the grip resting on the
    guard, its two ends hanging). drop 0..1 brings the diadem down from from_y to the hilt (10 frames, in_cubic, it lands on 1); swing = the ends' swing in degrees
    (the shot gives a decaying loop); glint_t 0..1 runs one glint down the blade. Returns (hilt x, guard y)."""
    L_ = {"celtic": 440, "gladius": 286, "xiphos": 292}[kind] * s; gx, gy = px, py - L_            # gy: the middle of the grip; the guard's top is at gy + 22 s
    blade(c, gx, gy, 180, s, kind)
    if glint_t > 0 and glint_t < 1:
        yy = gy + 60 * s + (py - gy - 120 * s) * ease("in_out_cubic", glint_t); glint(c, gx, yy, 46 * s, min(1, glint_t * 3) if glint_t < .33 else (1 - glint_t) * 1.5 if glint_t > .66 else .5)
    if not diadem or drop <= 0: return gx, gy
    rest = gy + 8 * s                                                       # the loop's middle when it rests on the guard
    yy = rest + dy if dy is not None else from_y + (rest - from_y) * ease("in_cubic", clamp(drop)); col = "#fbf7ee"; sd = shade_of(col, .78)
    rx, ry, bw = 46 * s, 15 * s, 11 * s                                      # a cloth band, not a hoop: a narrow loop, a flat ribbon
    ring = lambda: minus(oval(0, 0, rx, ry), oval(0, -1.5 * s, rx - bw, ry - bw * .55))
    c.save(); c.translate(gx, yy); c.rotate(-6)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-300, -200, 300, 0)); c.drawPath(ring(), strokep(C(INKC), 7)); c.drawPath(ring(), fillp(sd)); c.restore()
    c.restore()
    grip = rect(gx - 12 * s, gy - 46 * s, gx + 12 * s, gy + 20 * s, 6 * s)
    if yy > gy - 90 * s: c.drawPath(grip, fillp(C("#6b4a3a"))); c.drawPath(grip, strokep(C(INKC), 6))
    c.save(); c.translate(gx, yy); c.rotate(-6)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-300, -1, 300, 200)); c.drawPath(ring(), strokep(C(INKC), 7)); c.drawPath(ring(), fillp(C(col))); c.restore()
    kx, ky = rx * .78, ry * .55                                             # the knot on the right side of the loop; the two ends hang from it and swing
    for i, (ln, off, ph) in enumerate(((175, -5, 0.0), (148, 8, 1.3))):
        c.save(); c.translate(kx + off * s * .4, ky); c.rotate(swing * (1.0 if i == 0 else .75))
        L2 = ln * s; tp = [(0, 0), (off * s * .5 + 6 * s, L2 * .33), (off * s * .2 - 4 * s, L2 * .66), (off * s + 5 * s, L2)]
        tt = tube(tp, 13 * s); c.drawPath(tt, strokep(C(INKC), 6)); c.drawPath(tt, fillp(C(col) if i == 0 else sd))
        c.restore()
    k_ = oval(kx, ky, 11 * s, 10 * s); c.drawPath(k_, strokep(C(INKC), 6)); c.drawPath(k_, fillp(C(col))); c.drawPath(oval(kx + 2 * s, ky + 3 * s, 6 * s, 4 * s), fillp(sd))
    c.restore(); return gx, gy

# ---- figures as dark shapes, the end card
def silhouette(c, fg, x, y, s=None, col="#141018", alpha=1.0, edge=None):
    """a Fig drawn as one dark shape (someone against the light until a frame); edge = a lit rim colour"""
    k = 1.0 if s is None else s / fg.s; c.save(); c.translate(x, y); c.scale(k, k)
    if edge: c.drawImage(fg.img, fg.ox - 6, fg.oy - 4, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(edge), skia.BlendMode.kSrcIn), Alphaf=alpha))
    c.drawImage(fg.img, fg.ox, fg.oy, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C(col), skia.BlendMode.kSrcIn), Alphaf=alpha)); c.restore()
HOST_PHOTO = os.path.join(ROOT, "assets", "unlearn_host_cta.jpg")     # two_frogs (lead brief, 2026-12-10): the CTA host photo
if not os.path.exists(HOST_PHOTO): HOST_PHOTO = os.path.join(ROOT, "assets", "unlearn_host_suit.jpg")   # this checkout has only the suit picture (2026-12-05); used until unlearn_host_cta.jpg is added
def _host_circle(r):
    def draw(c):
        img = skia.Image.open(HOST_PHOTO); iw, ih = img.width(), img.height(); side = min(iw, ih); sx, sy = (iw - side) / 2, (ih - side) * .3
        c.save(); c.clipPath(oval(r, r, r, r), doAntiAlias=True); c.drawImageRect(img, skia.Rect.MakeXYWH(sx, sy, side, side), skia.Rect.MakeWH(2 * r, 2 * r), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); c.restore()
    return cached_image("host", draw, 2 * r, 2 * r, r=r, mt=int(os.path.getmtime(HOST_PHOTO)))[0]
def end_card(c, p=1.0, bg=None, f=0, follow_alpha=1.0, x=540, y=620, r=230, ring=GOLD):
    """the end card, whole on its first frame: a dark teal ground (or bg = the last picture, blurred 18 px, darkened 60 %, washed #0f2a30), the host photo in a gold ring,
    UNLEARN HISTORY, "FOLLOW FOR MORE STORIES LIKE THIS". f = frames since the card started, for the one slow loop (a glint round the ring every 90 frames).
    The card is kept as one image (per bg image and follow_alpha step); only the glint is drawn each frame."""
    if p <= 0:
        if bg is not None: _end_card_draw(c, 0, bg, x, y, r, ring, 0)
        else: _end_card_draw(c, 0, None, x, y, r, ring, 0)
        return
    fa = round(clamp(follow_alpha), 2); key = ("end", id(bg) if bg is not None else None, fa, x, y, r, ring)
    if key not in _HELD_CARD:
        sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(0); _end_card_draw(cc, 1.0, bg, x, y, r, ring, fa); _HELD_CARD.clear(); _HELD_CARD[key] = (sf.makeImageSnapshot(), bg)
    c.drawImage(_HELD_CARD[key][0], 0, 0)
    ph = (f % 90) / 90.0; a_ = math.radians(-90 + 360 * ph); glint(c, x + (r + 8) * math.cos(a_), y + (r + 8) * math.sin(a_), 34, min(.999, ph * 3))         # one sparkle that runs round the ring
_HELD_CARD = {}
def _end_card_draw(c, p, bg, x, y, r, ring, follow_alpha):
    if bg is not None:
        c.drawImage(bg, 0, 0, LIN, skia.Paint(ImageFilter=skia.ImageFilters.Blur(18, 18, skia.TileMode.kClamp))); c.drawPaint(fillp(C("#000000", 153))); c.drawPaint(fillp(C("#0f2a30", 150)))
    else:
        c.drawPaint(fillp(C("#0f2a30"))); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(x, y + 200), radius=1100, colors=[C("#1f4a52"), C("#0f2a30"), C("#071518")], positions=[0, .5, 1])))
        star_crescent(c, x, 1560, 70, "#1f4a52", line=False)
    if p <= 0: return
    glow(c, x, y, r * 1.8, "#3f8a98", 120)
    c.drawCircle(x + 8, y + 14, r + 16, fillp(C("#000000", 140))); c.drawImage(_host_circle(r), x - r, y - r, LIN)
    c.drawCircle(x, y, r + 8, strokep(C(INKC), 26)); c.drawCircle(x, y, r + 8, strokep(C(ring), 14))
    letters_fit(c, "UNLEARN", x, 960, 120, CREAM)                         # 2026-12-05: the user renamed the card to just UNLEARN
    if follow_alpha > 0: letters_fit(c, "FOLLOW FOR MORE STORIES LIKE THIS", x, 1100, 44, CREAM, alpha=follow_alpha)

# ---- captions for test drivers and stills (the Editor's captions.py is the one the renderer uses)
_CAPS = {}
def caption_for_frame(c, f, root=None):
    """draw the caption line for frame f from captions.json (with the shot list's overrides: hidden phrases, red words, enlarged phrases), using the kit's caption()"""
    vd = root or os.path.abspath(os.path.join(HERE, ".."))
    if vd not in _CAPS:
        cj = json.load(open(os.path.join(vd, "captions.json"), encoding="utf-8")); sl = json.load(open(os.path.join(vd, "shotlist.json"), encoding="utf-8"))["captions"]
        _CAPS[vd] = (cj["phrases"], {o["phrase"]: o for o in sl["overrides"]}, set(sl.get("enlarged_after_overrides", [])))
    phrases, ov, big = _CAPS[vd]
    for ph in phrases:
        if ph["in"] <= f < ph["out"]:
            o = ov.get(ph["n"], {})
            if o.get("hide"): return
            lines, hot = [], []
            for ln in ph["lines"]:
                ws = [w for w in ln["words"] if w["frame"] <= f]
                if ws: lines.append([w["text"] for w in ws])
                hot += [w["text"] for w in ws if (w["red"] and "set_emphasis" not in o)]
            hot += o.get("add_red", [])
            if lines: doodle.caption(c, lines, hot=hot, big=ph["n"] in big)
            return
