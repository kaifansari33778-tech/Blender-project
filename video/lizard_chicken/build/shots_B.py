"""shots_B.py - Artist B: lizard_chicken shots 4-7 (set-down, crowd surf, HERO in the mud, the first night), 9 (LOG_OTS), 11 (the gap),
14-18 (the take, the frog G4b, the asking), 22-23 (the montage on A's R_CAM, played cold), 24-27 (the last chicken and her question)
and 31-32 (the crawl through the forest).

Every drawing state of a shot is painted ONCE from A's lizard_cast (READ ONLY: RiverWorld, the lizard, the hens, the frog, THE ROCK, the
pile), finished with the light pass and the shot's ONE fixed grade (+ toe, black level, neutral darks, keep_mix inside the figures),
kept in build/cache_B/ keyed on lizard_cast.py + depthlight.py + cast_B.py + the shot's functions + this module's constants. Per frame a
shot places the kept picture of the state that is ON (a LATCHED ladder: never a dissolve), inside the camera with a slow drift.
NO noise or mottle anywhere: flat areas are broken with drawn detail (ripples, reeds, hyacinth, bamboo, stars, moon haze, sand strokes).

Preview:  python3 build/shots_B.py still <shot> [<global frame> ...]  -> build/work/B/s<shot>_<f>.png (no caption)"""
import sys, os, math, json, contextlib, re
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, ease, ease_out, ease_in, lerp, C3, box_, PAL
import lizard_cast as LC
import shotutil as U

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
WORK = os.path.join(HERE, "work", "B")

def cast_ready():
    return bool(getattr(LC, "CAST_READY", False))


# ====================================================================== beats: the frame ladder
_BEATS = {}
def _beats():
    pth = os.environ.get("LIZARD_BEATS") or os.path.join(ROOT, "beats_full.json")
    try: mt = os.path.getmtime(pth)
    except OSError: return {}
    if _BEATS.get("mt") != mt:
        try:
            _BEATS["d"] = json.load(open(pth, encoding="utf-8")).get("shots", {}); _BEATS["mt"] = mt
        except Exception:
            return _BEATS.get("d", {})
    return _BEATS.get("d", {})

_SWL = {}
def _swaplist():
    """the Choreographer's swap list (work/choreo/swaps_full.txt) when it exists: the authority for every latch frame"""
    pth = os.path.join(ROOT, "work", "choreo", "swaps_full.txt")
    try: mt = os.path.getmtime(pth)
    except OSError: return {}
    if _SWL.get("mt") != mt:
        d = {}
        for ln in open(pth, encoding="utf-8"):
            m = re.match(r"^(\d+):\s*(.*)$", ln.strip())
            if not m: continue
            for part in m.group(2).split(";"):
                q = re.match(r"\s*(\d+)\s+(\w+):\s*(\w+)\s*->\s*(\w+)", part)
                if q: d[(m.group(1), q.group(2), q.group(4))] = int(q.group(1))
        _SWL["d"] = d; _SWL["mt"] = mt
    return _SWL["d"]

def _list_frame(st, actor, target):
    """the shot list's own swap frame (beats[*].set) for actor -> target"""
    for b in (st.get("shot") or {}).get("beats") or []:
        for s in b.get("set") or []:
            if s.get("id") == actor and s.get("drawing") == target: return int(b["frame"])
    return None

def swap_frame(st, actor, target, default=None):
    """global frame where `target` comes on for an actor: swap list, then beats_full (a stepped key, or the .5 point of a
    drawing -> drawing_b ramp), then the shot list's beats, then default."""
    sid = str(st.get("id"))
    lst = _swaplist().get((sid, actor, target))
    if lst is not None: return lst
    sh = _beats().get(sid)
    if sh:
        keys = ((sh.get("actors") or {}).get(actor) or {}).get("keys") or []
        for i, k in enumerate(keys):
            d = k.get("drawing")
            if isinstance(d, list): d = d[0]
            if d == target and "drawing_b" not in k: return int(k["f"])
            if k.get("drawing_b") == target and d != target:
                b0 = float(k.get("blend", 0) or 0)
                for k2 in keys[i + 1:]:
                    if "blend" in k2:
                        b1 = float(k2["blend"]); f0, f1 = int(k["f"]), int(k2["f"])
                        if b1 > b0 and b0 < .5 <= b1: return int(f0 + math.ceil((f1 - f0) * (.5 - b0) / (b1 - b0) - 1e-9))
                        break
                if b0 >= .5: return int(k["f"])
    lf = _list_frame(st, actor, target)
    if lf is not None: return lf
    return default if default is not None else 10 ** 9

def sw(st, actor, target, f, default=None):
    """latched: True from the swap frame on (never pops back)"""
    return f >= swap_frame(st, actor, target, default)

def drawing_seq(st, actor):
    """[(frame it comes on, drawing)] for an actor, in beats order (each swap at its latch frame), else the shot list's"""
    sid = str(st.get("id")); sh = _beats().get(sid); seq = []
    if sh:
        for k in ((sh.get("actors") or {}).get(actor) or {}).get("keys") or []:
            for n in ("drawing", "drawing_b"):
                x = k.get(n); x = x[0] if isinstance(x, list) else x
                if x and x not in [q[1] for q in seq]: seq.append((None, x))
    else:
        for a in (st.get("shot") or {}).get("actors") or []:
            if a.get("id") == actor: seq.append((None, a.get("drawing")))
        for b in (st.get("shot") or {}).get("beats") or []:
            for x in b.get("set") or []:
                if x.get("id") == actor: seq.append((None, x.get("drawing")))
    out = []
    for i, (_, nm) in enumerate(seq):
        out.append((int(st.get("f0", 0)) if i == 0 else swap_frame(st, actor, nm), nm))
    return out

def cur(st, actor, f, default=None):
    """the drawing ON at frame f for an actor (latched: the last whose swap frame <= f)"""
    seq = drawing_seq(st, actor)
    if not seq: return default
    c_ = seq[0][1]
    for f0, nm in seq:
        if f >= f0: c_ = nm
    return c_

def blink_frames(st, actor):
    sh = _beats().get(str(st.get("id")))
    out = []
    if not sh: return out
    for b in ((sh.get("actors") or {}).get(actor) or {}).get("blinks") or []:
        f0 = int(b.get("f", 0)); out += list(range(f0, f0 + int(b.get("frames", 3))))
    return out

def is_blink(st, actor, f, default=()):
    bf = blink_frames(st, actor)
    if not bf and not _beats().get(str(st.get("id"))):
        bf = [g for s0 in default for g in range(s0, s0 + 3)]
    return f in bf

_EASE = {"linear": lambda t: t, "in_out_cubic": lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2,
         "step": lambda t: 0.0 if t < 1 else 1.0, "out_cubic": lambda t: 1 - (1 - t) ** 3, "in_cubic": lambda t: t ** 3}
def _track(ks, name, f, default):
    ks = [k for k in ks if name in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][name])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[name]) + (float(b[name]) - float(a[name])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][name])

def light_val(st, ch, f, default=0.0):
    return _track((_beats().get(str(st.get("id"))) or {}).get("light") or [], ch, f, default)

def chan(st, actor, name, f, default=0.0):
    sh = _beats().get(str(st.get("id"))) or {}
    return _track(((sh.get("actors") or {}).get(actor) or {}).get("keys") or [], name, f, default)


# ====================================================================== the camera with a living drift
DRIFT = {}
@contextlib.contextmanager
def cam(c, st, depth=1.0):
    import scenelib as L
    sid = str((st or {}).get("id")); v = DRIFT.get(sid)
    c.save()
    if v is not None and st.get("f0") is not None:
        n = max(1, int(st["f1"]) - int(st["f0"])); lf = float(st.get("lf", 0))
        u = lf - (n - 1) / 2.0
        dx, dy = v[0] * u * depth, v[1] * u * depth
        k = 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) * depth + .004
        c.translate(W / 2 + dx, H / 2 + dy); c.scale(k, k); c.translate(-W / 2, -H / 2)
    try:
        with L.camera(c, st):
            yield
    finally:
        c.restore()


# ====================================================================== the engine: states baked once, a ladder per frame
SPEC = {}
HERE_B = os.path.dirname(os.path.abspath(__file__))
_KEYS = []
def key_disc(x, y, r): _KEYS.append(("disc", float(x), float(y), float(r)))
def key_box(x0, y0, x1, y1): _KEYS.append(("box", float(x0), float(y0), float(x1), float(y1)))

_PTS = []   # life anchors of the state being built: ("tail", actor, x, y, s) / ("eye", actor, x, y, r); saved beside the bake
def life_pts(actor, an, tail=False):
    """record an actor's eyes (blinks) and, for the lizard, the tail tip (tail.swing) from its anchors"""
    if not an: return an
    for e in (an.get("eyes") or ([an["eye"]] if an.get("eye") else [])):
        _PTS.append(("eye", actor, float(e[0]), float(e[1]), float(e[2])))
    if tail and an.get("tail") is not None and an.get("box") is not None:
        bx = an["box"]; _PTS.append(("tail", actor, float(an["tail"][0]), float(an["tail"][1]), float(max(bx[2] - bx[0], bx[3] - bx[1]))))
    return an

def keys_plane():
    q = Plane()
    for k in _KEYS:
        if k[0] == "disc": q.flat(ellipse(k[1], k[2], k[3], k[3]), "#ffffff")
        elif k[0] == "box": q.flat(box_(k[1], k[2], k[3], k[4]), "#ffffff")
    return q

def _with_keys(build):
    def wrapped(**kw):
        del _KEYS[:]; del _PTS[:]
        kw = dict(kw); nm = kw.pop("_life_name", None)
        layers, Lp, occl, planes, keep = build(**kw)
        planes = dict(planes); planes["keys"] = keys_plane()
        if nm:
            os.makedirs(os.path.join(HERE_B, "cache_B", "life"), exist_ok=True)
            with open(os.path.join(HERE_B, "cache_B", "life", "%s.json" % nm), "w") as fh: json.dump(list(_PTS), fh)
        return layers, Lp, occl, planes, keep
    wrapped.__wrapped__ = build
    return wrapped

def shot_consts(sid):
    g = globals(); pre = "S%s_" % sid
    return U.consts_key({k: v for k, v in g.items() if k.startswith(pre)})

_BAKED = {}
def shot_states(sid):
    if sid in _BAKED: return _BAKED[sid]
    sp = SPEC[sid]
    jobs = []
    for name, kw in sp["states"]:
        kw = dict(kw); spr = kw.pop("_sprites", {}) or {}
        ex = {name: "full", "k_" + name: ("keys", None, ())}
        for aid, tag in (sp.get("life") or {}).items(): ex["m_%s_%s" % (name, tag)] = (tag, None, ())
        if sp.get("life") is not None: kw["_life_name"] = "s%s_%s" % (sid, name)
        for key, tag in spr.items(): ex[key] = (tag, None, ())
        if spr.pop("_nofull", None) is not None: ex.pop(name)
        jobs.append((kw, ex))
    post = sp.get("post")
    S = B.bake("s%s" % sid, _with_keys(sp["build"]), jobs, median=sp.get("median", 34.0), fixed=sp.get("fixed"),
               toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", .03),
               deps=tuple(sp.get("deps", ())) + (sp["build"],) + ((post,) if post else ()),
               v=(sp.get("v", 1), shot_consts(sid), repr(sp.get("lift")), "life1", repr(sorted((sp.get("life") or {}).items()))), neutral=sp.get("neutral", 1.0), post=post, lift=sp.get("lift"))
    _BAKED[sid] = S
    return S

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

# ====================================================================== LIFE: breath (dy), tail.swing and blinks on the baked drawings
# (critic v1 / Choreographer revision: every figure breathes 5-8 px, the lizard's tail sways, the hens blink). A baked state stays ONE
# drawing; breath and sway are a smooth local warp of that drawing (top of the figure rises, its base stays put; the tail tip swings),
# blinks are drawn lids latched on the blink frames. Never a dissolve.
_NP = {}
def _np_of(item):
    k = id(item[0])
    if k not in _NP:
        a = np.asarray(item[0].toarray(colorType=skia.ColorType.kRGBA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType))
        _NP[k] = (a, item[1])
    return _NP[k]

_MASK = {}
def _mask(S, name, tag):
    key = (id(S), name, tag)
    if key not in _MASK:
        it = S.get("m_%s_%s" % (name, tag))
        m = np.zeros((H, W), np.float32)
        if it is not None:
            a, (x0, y0) = _np_of(it); al = a[..., 3].astype(np.float32) / 255.0
            h_, w_ = al.shape; x1, y1 = min(W, x0 + w_), min(H, y0 + h_)
            if x0 < x1 and y0 < y1: m[y0:y1, x0:x1] = al[:y1 - y0, :x1 - x0]
        _MASK[key + ("raw",)] = m.copy()
        ys = np.nonzero(m.max(axis=1) > .3)[0]
        if len(ys):   # breath: the top of the figure rises, its base stays (weight 0 at the lowest row, 1 at the top)
            yt, yb = ys.min(), ys.max(); wy = np.clip((yb - np.arange(H, dtype=np.float32)) / max(1.0, yb - yt), 0, 1)[:, None]
            m = cv2.GaussianBlur(cv2.dilate(m, np.ones((15, 15), np.uint8)), (0, 0), 6) * wy
        _MASK[key] = m
    return _MASK[key]

_PTJ = {}
def _pts(sid, name):
    k = (sid, name)
    if k not in _PTJ:
        try: _PTJ[k] = json.load(open(os.path.join(HERE_B, "cache_B", "life", "s%s_%s.json" % (sid, name))))
        except (OSError, ValueError): _PTJ[k] = []
    return _PTJ[k]

def _act(st, aid):
    return ((st or {}).get("actors") or {}).get(aid) or {}

_GX, _GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
def _life_item(sid, S, name, st):
    """the state's drawing warped by the actors' breath and the lizard's tail sway; None when nothing moves"""
    sp = SPEC[sid]; life = sp.get("life") or {}
    fy = None; fx = None
    for aid, tag in life.items():
        dy = float(_act(st, aid).get("dy", 0.0) or 0.0)
        if abs(dy) > .05:
            m = _mask(S, name, tag); fy = (m * dy) if fy is None else fy + m * dy
    for kind, aid, x, y, sz in [p_ for p_ in _pts(sid, name) if p_[0] == "tail"]:
        sw = float(_act(st, aid).get("tail.swing", 0.0) or 0.0)
        if abs(sw) > .01:
            sg = max(40.0, sz * .14); amp = max(10.0, sz * .045) * sw
            g = np.exp(-((_GX - x) ** 2 + (_GY - y) ** 2) / (2 * sg * sg)).astype(np.float32)
            fy = (g * amp * .6) if fy is None else fy + g * amp * .6
            fx = (g * amp) if fx is None else fx + g * amp
    for kind, aid, x, y, sz in [p_ for p_ in _pts(sid, name) if p_[0] == "garland"]:
        sw = float(_act(st, aid).get("garland.swing", 0.0) or 0.0)
        if abs(sw) > .01:   # G2: the chain lands and settles (1 -> -0.5 -> 0.15 -> 0): it bounces on his neck, drawn by a local warp
            sg = max(30.0, sz * .45); g = np.exp(-((_GX - x) ** 2 + (_GY - y) ** 2) / (2 * sg * sg)).astype(np.float32)
            fy = (g * sw * 22.0) if fy is None else fy + g * sw * 22.0
    if fy is None and fx is None: return None
    a, off = _np_of(S[name])
    if off != (0, 0) or a.shape[:2] != (H, W): return None
    mx = _GX - (fx if fx is not None else 0.0); my = _GY - (fy if fy is not None else 0.0)
    w = cv2.remap(a, np.asarray(mx, np.float32), np.asarray(my, np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (skia.Image.fromarray(np.ascontiguousarray(w), colorType=skia.ColorType.kRGBA_8888_ColorType,
                                 alphaType=skia.AlphaType.kPremul_AlphaType), (0, 0)), fy

def _blinks(c, sid, S, name, st, fy):
    """a shut eye drawn over each eye of an actor on its blink frames: a lid in the colour just above the eye and a closed-eye line"""
    pts = [p_ for p_ in _pts(sid, name) if p_[0] == "eye" and _act(st, p_[1]).get("blink")]
    if not pts: return
    a, off = _np_of(S[name])
    tag = (SPEC[sid].get("life") or {})
    for kind, aid, x, y, r in pts:
        if off != (0, 0): continue
        dyv = float(fy[int(min(H - 1, max(0, y))), int(min(W - 1, max(0, x)))]) if fy is not None else 0.0
        yy = y + dyv
        _mask(S, name, tag.get(aid, "")) if aid in tag else None
        raw = _MASK.get((id(S), name, tag.get(aid, ""), "raw"))
        cs = []   # the lid takes the head's own colour: samples on a ring above the eye, on the figure, off the ink
        for ang in np.linspace(0, 360, 24, endpoint=False):
            for rr in (1.5, 1.85, 2.2):
                px = int(x + math.cos(math.radians(ang)) * r * rr); py = int(y + math.sin(math.radians(ang)) * r * rr)
                if 0 <= px < W and 0 <= py < H and (raw is None or raw[py, px] > .9):
                    cs.append(a[py, px, :3].astype(float))
        if not cs: continue
        cs = np.array(cs); lu = cs @ np.array([.299, .587, .114])
        ok = (lu > 45) & (cs[:, 0] - cs[:, 1] < 70) & (lu < 235)          # off the ink, off the comb / wattle red, off the white eye
        br = cs[ok] if ok.sum() >= 4 else cs[lu > 25] if (lu > 25).sum() >= 4 else cs
        lb = br @ np.array([.299, .587, .114]); lo_, hi_ = np.percentile(lb, 25), np.percentile(lb, 65)
        mid = br[(lb >= lo_) & (lb <= hi_)]; col = np.median(mid if len(mid) else br, axis=0).astype(int)   # the plain skin, not the rim
        p1 = skia.Paint(AntiAlias=True, Color=skia.Color(int(col[0]), int(col[1]), int(col[2])))
        c.drawCircle(x, yy, r * 1.18, p1)
        p2 = skia.Paint(AntiAlias=True, Color=skia.Color(40, 28, 26), Style=skia.Paint.kStroke_Style, StrokeWidth=max(2.5, r * .28),
                        StrokeCap=skia.Paint.kRound_Cap)
        pa = skia.Path(); pa.moveTo(x - r * 1.0, yy + r * .05); pa.quadTo(x, yy + r * .75, x + r * 1.0, yy + r * .05); c.drawPath(pa, p2)

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    fy = None
    if sp.get("life") is not None and name in S:
        r = _life_item(sid, S, name, st)
        if r is not None:
            S = dict(S); S[name], fy = r
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
        if sp.get("life") is not None and name in S: _blinks(c, sid, SPEC and shot_states(sid), name, st, fy)
        if sp.get("live"): sp["live"](c, f, st)
    if sp.get("screen"): sp["screen"](c, f, st)

SHOTS = {}
def register(sid, build, states, pick=None, live=None, draw=None, screen=None, drift=(0.0, -.3), **kw):
    SPEC[sid] = dict(build=build, states=list(states or []), live=live, screen=screen, **kw)
    if pick: SPEC[sid]["pick"] = pick
    if draw: SPEC[sid]["draw"] = draw
    DRIFT[str(sid)] = drift
    def fn(c, f, st, sid=sid): run(sid, c, f, st)
    fn.__name__ = "shot%s" % sid
    SHOTS[sid] = fn
    return fn

_GB = cv2.GaussianBlur
def _fast_gb(src, ksize, sigmaX, *a, **k):
    s_ = float(sigmaX)
    if ksize in ((0, 0), None) and s_ > 48 and not a and not k and src.ndim in (2, 3) and min(src.shape[:2]) > 16:
        q = max(2, int(s_ // 16)); h_, w_ = src.shape[:2]
        sm = cv2.resize(src, (max(1, w_ // q), max(1, h_ // q)), interpolation=cv2.INTER_AREA)
        sm = _GB(sm, (0, 0), s_ / q)
        return cv2.resize(sm, (w_, h_), interpolation=cv2.INTER_LINEAR).astype(src.dtype)
    return _GB(src, ksize, sigmaX, *a, **k)

@contextlib.contextmanager
def fast_blur():
    cv2.GaussianBlur = _fast_gb
    try: yield
    finally: cv2.GaussianBlur = _GB

def ladder(steps, f):
    """a latched ladder: steps [(from frame, state)], the last whose frame <= f (never a dissolve)"""
    cur = steps[0][1]
    for f0, nm in steps:
        if f >= f0: cur = nm
    return cur


# ====================================================================== SHOTS (filled once A's cast is ready)
# (builders below)

# ====================================================================== shared scene pieces
RW = LC.RiverWorld()
_PLATE = {}
def plate(cam_, tod, **opt):
    """A's RiverWorld seen through a lens (memoised per process): dict(img, occl, L, pts, ...)"""
    key = (getattr(cam_, "name", ""), repr(getattr(cam_, "e", None)), repr(getattr(cam_, "fwd", None)), getattr(cam_, "cy", 0),
           getattr(cam_, "f", 0), tod, repr(sorted(opt.items(), key=lambda kv: kv[0])))
    if key not in _PLATE: _PLATE[key] = RW.render(cam_, tod, **opt)
    return _PLATE[key]

def lens(name, cy=960.0, zoom=1.0, cx=540.0):
    return RW.cam(name, cx=cx, cy=cy, zoom=zoom)

def Lsun(R):
    """the cast light vector and rim direction from a plate"""
    Lc = R["cam"].light(LC.unit(LC.v3(*R["S"]["sun"]))) if "S" in R and hasattr(R["cam"], "light") else (-.4, -.5, .75)
    return tuple(float(v) for v in Lc), (float(Lc[0]), float(Lc[1]))

FILL_L = (-.3, -.45, .84)       # the warm FRONT fill the figures are formed with (the sun behind gives the rims: rd)
def figL(R, at=(540.0, 900.0)):
    """figures: formed by the front fill (A's LF), rimmed toward the source behind (a dark lizard lit from behind is a black hole)"""
    sx, sy = R.get("sun_xy", (540.0, 300.0)); d = np.array([sx - at[0], sy - at[1]], float); n = np.linalg.norm(d)
    return FILL_L, ((float(d[0] / n), float(d[1] / n)) if n > 1e-6 else (1.0, -.3))

def water_detail(pl, R, seed=0, col=None, n=90, hy=True):
    """drawn ripples (and a few hyacinth rosettes) on the plate's water, so the river is never one flat field"""
    wm = R.get("water_mask")
    if wm is None: return
    wm = np.asarray(wm, np.float32)
    ys, xs = np.nonzero(wm[::8, ::8] > .5)
    if len(ys) < 10: return
    y0, y1 = ys.min() * 8, ys.max() * 8 + 8
    base = pl.rgb[min(H - 1, (y0 + y1) // 2), W // 2]
    lite = tuple(float(v) for v in np.clip(base * 1.45 + .06, 0, 1)); dark = tuple(float(v) for v in np.clip(base * .6, 0, 1))
    B.ripples(pl, (0, y0, W, y1), n, col or lite, seed=seed, clip=wm, w=(3, 7), ln=(50, 190))
    B.ripples(pl, (0, y0, W, y1), n // 2, dark, seed=seed + 1, clip=wm, w=(3, 6), ln=(60, 200))
    if hy:
        g = np.random.default_rng(seed)
        for i in range(5):
            y = g.uniform(y0 + (y1 - y0) * .25, y1 - 20); x = g.uniform(40, 1040)
            if wm[int(min(H - 1, y)), int(x)] > .5: B.hyacinth(pl, x, y, 26 + 60 * (y - y0) / max(1, y1 - y0), seed=seed + i)

def furrows(pl, y0, y1, base, seed=0, clip=None, step=(46, 80)):
    """long drawn scratch / ridge lines across the ground (rake of hens' feet, wet mud ridges), alternating a darker and a lighter tone,
    spaced wider toward the lens: real marks that cut a big dark field into bands (never noise)"""
    g = np.random.default_rng(seed); y = float(y0) + g.uniform(10, 30)
    base = np.asarray(base, np.float32)
    dk = tuple(float(v) for v in np.clip(base * .4, 0, 1)); lt = tuple(float(v) for v in np.clip(base * 1.6 + .075, 0, 1))
    i = 0
    while y < y1:
        t = (y - y0) / max(1.0, y1 - y0); x = -40.0
        while x < W + 40:
            L_ = g.uniform(260, 620); n = 6
            pts = [(x + L_ * k / n, y + 7 * math.sin((x + L_ * k / n) * .012 + i) + g.uniform(-3, 3)) for k in range(n + 1)]
            pl.stroke(pts, 3 + 4 * t, 2 + 2 * t, dk if i % 2 == 0 else lt, alpha=.85, clip=clip, taper=(.15, .15))
            x += L_ - g.uniform(5, 30)
        y += g.uniform(*step) * (.75 + .3 * t); i += 1

def night_ground(pl, R, seed=0, top=None):
    """drawn marks on a dark ground (pebbles, scratches, grass tufts), never noise"""
    mat = R.get("mat")
    m = (np.isin(np.asarray(mat), (2, 3))).astype(np.float32) if mat is not None else None
    ys = np.nonzero(m.any(axis=1))[0] if m is not None else np.array([1100])
    y0 = int(ys.min()) if len(ys) else 1100
    base = pl.rgb[min(H - 1, (y0 + H) // 2), W // 2]
    B.sand_strokes(pl, (0, y0, W, H), 220, tuple(float(v) for v in np.clip(base * .55, 0, 1)), seed=seed, clip=m, alpha=(.35, .7))
    B.sand_strokes(pl, (0, y0, W, H), 120, tuple(float(v) for v in np.clip(base * 1.5 + .04, 0, 1)), seed=seed + 1, clip=m, alpha=(.25, .5))
    furrows(pl, max(y0, 1000), H, base, seed=seed + 5, clip=m)
    g = np.random.default_rng(seed)
    for i in range(26):
        x, y = g.uniform(0, W), g.uniform(y0 + 30, H); h = 20 + (y - y0) * .09
        for k in range(4):
            B.reed(pl, x + k * 5, y, h * g.uniform(.6, 1.1), g.uniform(-h * .5, h * .5), tuple(float(v) for v in np.clip(base * 1.3, 0, 1)),
                   w=2 + h * .04, seed=i * 4 + k, clip=m, head=False)

def back_plane(R):
    q = Plane(); q.rgb[:] = R["img"]; q.a[:] = 1; return q

@contextlib.contextmanager
def wilting():
    """(critic m2) 'wilting' must read at phone size: B's wilting shots draw the chain with the cast's 'brown' droop (.6) in a
    yellowed-brown between fresh and brown; the cast's table is swapped only for the length of B's own call, then restored"""
    old = LC.GARLAND_COL["brown"]; LC.GARLAND_COL["brown"] = ("#cdb070", "#9a7428", "#76783a", .86)
    try: yield "brown"
    finally: LC.GARLAND_COL["brown"] = old

def wlizard(*a, **k):
    """LC.lizard with the wilting chain drawn readable (see wilting())"""
    k.pop("garland", None)
    with wilting(): return LC.lizard(*a, garland="brown", **k)

LIZ_LIFT = .72   # (critic M: one lizard) his painted olive lifted so every shot reads the target brown-grey with big pale rings
def shade_band(pl, y0, y1, k=.55, col=(.62, .68, 1.0)):
    """(critic m5) a figure's lower body turned away from the moon, cool and dark from y0 (none) to y1 (full k), so the white caption
    sits on a mid-dark field (luma under ~90), one smooth light change, drawn into the figure before the bake"""
    r = np.clip((np.arange(H, dtype=np.float32) - y0) / max(1.0, y1 - y0), 0, 1)[:, None, None]
    pl.rgb[:] = pl.rgb * (1 - r * k * (1 - np.float32(col) * .35)); return pl

def lift_fig(pl, g=.6, lo=.1, hi=.2):
    """a dark figure the shot's toe would crush (5's lizard went black): its painted colours lifted by a gamma (s ** g), the ink
    (straight colour below lo) left alone, so the line stays dark and the spots and face read"""
    a = np.maximum(pl.a, 1e-4)[..., None]; st = np.clip(pl.rgb / a, 0, 1)
    y = st @ np.float32([.299, .587, .114]); w = np.clip((y - lo) / (hi - lo), 0, 1)[..., None]
    pl.rgb[:] = (st * (1 - w) + st ** g * w) * np.clip(pl.a, 0, 1)[..., None]; return pl

def tinted(pl, tint):
    pl.rgb *= np.array(tint, np.float32)[None, None, :]; return pl

def scene(R, figs, front=(), glows=(), core=(), haze=None, vig=None, keep=(), extra_back=None, sat=None):
    """the layers of one state: the plate, B's back extras, figures (Plane, opts, tag), the front; the plate's light dict + extras.
    Returns the builder's (layers, Lp, occl, planes, keep)."""
    back = back_plane(R)
    if extra_back: extra_back(back)
    layers = [(back, {})]; planes = {"back": back}
    occl = np.array(R.get("occl"), np.float32) if R.get("occl") is not None else np.zeros((H, W), np.float32)
    for pl_, o, tag in figs:
        layers.append((pl_, o)); planes[tag] = pl_; occl = np.maximum(occl, np.clip(pl_.a, 0, 1))
    for pl_, o, tag in front:
        layers.append((pl_, o)); planes[tag] = pl_
    Lp = dict(R["L"]); Lp["glow"] = list(Lp.get("glow", [])) + list(glows); Lp["core"] = list(Lp.get("core", [])) + list(core)
    if haze is not None: Lp["haze"] = list(haze)
    if vig is not None: Lp["vig"] = vig
    if sat is not None: Lp["sat"] = sat
    return layers, Lp, occl, planes, list(keep)

def hen_key(an, k=1.0, actor=None):
    if actor: life_pts(actor, an)
    if an and "head" in an:
        hx, hy, hr = an["head"]; key_disc(hx, hy, hr * 1.3 * k)

def liz_key(an):
    life_pts("lizard", an, tail=True)
    if an and an.get("neck_ring"):
        xy = np.asarray(an["neck_ring"], float); _PTS.append(("garland", "lizard", float(xy[:, 0].mean()), float(xy[:, 1].mean()),
                                                              float(max(30.0, np.ptp(xy[:, 0])))))
    if an and "head" in an:
        hx, hy, hr = an["head"]; key_disc(hx, hy, hr * 1.1)
    if an and "snout" in an: key_disc(an["snout"][0], an["snout"][1], 30)



# ============================================================================================================================
# 4 SETDOWN: three-quarter high over the bank; the lizard (head 330 px) at the left lowers his head and sets Goldie on her feet; she
# fluffs up adoring him (368, 'safely'); a golden feather stuck on his lower lip is tongued in (430, 'them': 3 drawings on twos)
# ============================================================================================================================
S4_LIZ = (330.0, 700.0, 330.0, 52.0, 24.0)       # head x, y, length, yaw (facing screen right), pitch (seen from above)
S4_GOL = (650.0, 985.0, 300.0)
S4_FEATHER = 96.0
def _s4_lip(an):
    hx, hy = an["hinge"][:2]; sx, sy = an["snout"][:2]
    return hx + (sx - hx) * .66, hy + (sy - hy) * .66 + 30

def _s4_build(st="hold"):
    R = plate(lens("SETDOWN", cy=1180.0), "golden", flock=0, rock=False)
    Lc, rd = figL(R)
    crowd = Plane()
    LC.flock(crowd, 200, (-40, 215, 1120, 640), Lc, rd, seed=4, golden=False, pose="awed", look_at=(S4_LIZ[0], S4_LIZ[1]),
             s_far=46.0, s_near=135.0)
    liz = Plane(); gol = Plane(); fx = Plane()
    x, y, s_, yaw, pitch = S4_LIZ
    jaw = {"hold": .3, "open": .75, "flick": .5, "fork": .45, "clean": .12}[st]
    tongue = {"flick": 2, "fork": 1}.get(st, 0)
    gx, gy, gs = S4_GOL
    def holds(p_, an):
        jx, jy = an["jaw_hold"][:2]
        a2 = LC.goldie(p_, jx + 30, jy + gs * .42, gs * 1.05, yaw=-25, pitch=10, L=Lc, rd=rd, pose="hang", face="relief", wet=1.0)
        hen_key(a2, actor="goldie")
    an = LC.lizard(liz, x, y, s_, yaw=yaw, pitch=pitch, L=Lc, rd=rd, pose="set_down", face="public", jaw=jaw, tongue=tongue,
                   garland="none", wet=.5, holds=holds if st == "hold" else None)
    liz_key(an); lift_fig(liz, LIZ_LIFT)
    if st != "hold":
        a2 = LC.goldie(gol, gx, gy, gs, yaw=-40, pitch=12, L=Lc, rd=rd, pose="stand", face="awed", wet=.6, look=(-.8, -.6))
        hen_key(a2, actor="goldie")
    if st in ("open", "flick", "fork"):   # the golden feather on his lower lip, then on the flicking tongue
        px, py = _s4_lip(an) if st == "open" else an["tongue_tip"][:2]
        LC.feather(fx, px, py, S4_FEATHER * (1 if st == "open" else .9), ang=-25 if st == "open" else 10, col="goldie_ruff", L=Lc, rd=rd,
                   lace=True, rim_k=1.4)
        key_disc(px, py, S4_FEATHER * .6)
    return scene(R, [(crowd, {"blur": 1.2}, "crowd"), (gol, {}, "gol"), (liz, {}, "liz"), (fx, {}, "fx")], keep=[("liz", .85)],
                 extra_back=lambda q: water_detail(q, R, 4))

S4_ST = dict(setdown_hold_34FR_high="hold", setdown_jaws_open="open", tongue_flick_feather="flick", tongue_fork_in="fork",
             setdown_lip_clean="clean")
def _s4_pick(st, f): return S4_ST.get(cur(st, "lizard", f), "hold")

def _s4_live(c, f, st):
    """the drops fly off Goldie on drawn paths for 20 f after she lands (out_cubic)"""
    f0 = swap_frame(st, "goldie", "stand_fluff_adore")
    t = (f - f0) / 20.0
    if not (0 <= t <= 1): return
    u = 1 - (1 - t) ** 3; g = np.random.default_rng(4); gx, gy, gs = S4_GOL
    pt = skia.Paint(AntiAlias=True, Color=skia.Color(214, 234, 248)); ik = skia.Paint(AntiAlias=True, Color=skia.Color(70, 86, 110), Style=skia.Paint.kStroke_Style, StrokeWidth=3)
    for i in range(10):
        a = g.uniform(-2.9, -.25); d0 = gs * .3; d1 = gs * g.uniform(.7, 1.05)
        d = d0 + (d1 - d0) * u; x_ = gx + math.cos(a) * d; y_ = gy - gs * .15 + math.sin(a) * d + 160 * t * t
        r = skia.Rect(x_ - 7, y_ - 10, x_ + 7, y_ + 10)
        c.drawOval(r, pt); c.drawOval(r, ik)

register(4, _s4_build, [(k, dict(st=k)) for k in ("hold", "open", "flick", "fork", "clean")], pick=_s4_pick, live=_s4_live,
         median=40.0, toe=(.07, .8, .03), drift=(.0, -.2))


# ============================================================================================================================
# 5 SURF_LOW: low across the bank; the flock rushes in (rush_in) and on 'called' (517) he rides spread on the backs of dozens of hens,
# chin up, eyes half shut in bliss; Pearl cheering big at the front left
# ============================================================================================================================
S5_LIZ_A = (520.0, 900.0, 360.0)     # low on the sand as they rush in
S5_LIZ_B = (330.0, 610.0, 380.0)     # hoisted on their backs
def _s5_build(st="rush"):
    R = plate(lens("SURF_LOW", cy=1150.0), "golden", flock=0, rock=False)
    Lc, rd = figL(R)
    far = Plane(); liz = Plane(); front = Plane(); pearl = Plane()
    hoist = st != "rush"
    x, y, s_ = S5_LIZ_B if hoist else S5_LIZ_A
    LC.flock(far, 120, (-60, 640 if hoist else 700, 1140, 1000 if hoist else 1060), Lc, rd, seed=51, golden=False, pose="cheer",
             look_at=(x, y), s_far=80, s_near=150)
    an = LC.lizard(liz, x, y, s_, yaw=-70 if hoist else -40, pitch=16 if hoist else 12, L=Lc, rd=rd, pose="crowd_surf", face="public", lid=.62 if hoist else .45,
                   smile=1.0, garland="none", head_pitch=22 if hoist else 0, head_yaw=-25 if hoist else 0, rim="#ffd890")
    liz_key(an); lift_fig(liz, .55)
    if hoist:   # the carpet: a dense front row of hens' backs and raised heads under his belly
        LC.flock(front, 40, (-80, 960, 1160, 1240), Lc, rd, seed=53, golden=False, pose="cheer", look_at=(x, y - 300), s_far=150, s_near=200)
    else:       # hens converging from both sides
        LC.flock(front, 25, (-80, 1020, 1160, 1240), Lc, rd, seed=52, golden=False, pose="cheer", look_at=(x, y), s_far=160, s_near=200)
    a2 = LC.hen("pearl", pearl, 175, 1130, 300, yaw=55, L=Lc, rd=rd, pose="cheer", face="cheer", look=(.6, -.8)); hen_key(a2, actor="pearl")
    def eb(q):
        water_detail(q, R, 5); night_ground(q, R, 55)
    return scene(R, [(far, {"blur": 1.0}, "far"), (liz, {}, "liz"), (front, {}, "front"), (pearl, {}, "pearl")], keep=[("liz", .95)],
                 extra_back=eb)

def _s5_pick(st, f): return "surf" if cur(st, "lizard", f) == "crowd_surf" else "rush"
register(5, _s5_build, [("rush", dict(st="rush")), ("surf", dict(st="surf"))], pick=_s5_pick, median=40.0, toe=(.07, .8, .03), drift=(.25, 0.0))


# ============================================================================================================================
# 6 HERO_MUD: low over the mud at THE ROCK's front: HERO scratched big across the middle, the lizard on the rock top, crowned: the
# daisy chain drops onto his neck (garland.drop 556 -> 569, G2 lands 569), bliss on 'hero' (599); Pearl at the right looking up; the
# mud in front in the rock's COOL DARK shadow (red HERO 556-642 over a cool dark band)
# ============================================================================================================================
S6_LIZ = (520.0, 520.0, 300.0)
def _s6_shade(q):
    """the rock's cool shadow over the near mud, footprints and scratch marks in it (drawn), the band cool and dark"""
    yy = np.arange(H, dtype=np.float32)[:, None]
    k = np.clip((yy - 985) / 90.0, 0, 1)[..., None] * .92
    q.rgb[:] = q.rgb * (1 - k) + q.rgb * k * C3("#34487e") * .85
    g = np.random.default_rng(6)
    for i in range(40):
        x, y = g.uniform(40, 1040), g.uniform(1180, 1900)
        B.footprint(q, x, y, 26 + (y - 1180) * .05, g.uniform(60, 120), "#141a2a", alpha=.55)
    B.sand_strokes(q, (0, 1150, W, H), 260, "#2a3448", seed=6, alpha=(.3, .6))
    B.sand_strokes(q, (0, 1150, W, H), 160, "#56627e", seed=61, alpha=(.25, .5))
    furrows(q, 1180, H, q.rgb[1600, 540], seed=66, step=(32, 52))

def _s6_build(st="crown"):
    R = plate(lens("HERO_MUD", cy=760.0, cx=500.0, zoom=1.14), "golden_shade", flock=0, letters="fresh")
    Lc, rd = figL(R)
    liz = Plane(); hens = Plane()
    tp = R["rock"]["top"]
    x, y, s_ = S6_LIZ[0], tp[1] - 150, S6_LIZ[2]
    bliss = st == "bliss"
    an = LC.lizard(liz, x, y, s_, yaw=-32, pitch=16, L=Lc, rd=rd, pose="rock_sit", face="public", garland="fresh" if st != "pre" else "none",
                   lid=.8 if bliss else None, smile=1.0 if bliss else None, head_pitch=14 if bliss else 0)
    liz_key(an); lift_fig(liz, LIZ_LIFT)
    # G2 (Choreographer rev.): the chain is round his neck on the cut; Pearl stands beside him, head up, beak just open and EMPTY
    a2 = LC.hen("pearl", hens, 975, 1110, 220, yaw=-60, L=Lc, rd=rd, pose="cheer", face="cheer", look=(-.7, -1.0), beak=.55,
                head_dy=-.05); hen_key(a2, actor="pearl")
    for i, (hx, hy, hs, k) in enumerate([(75, 1110, 180, "brown"), (190, 1170, 160, "rusty")]):
        a3 = LC.hen(k, hens, hx, hy, hs, yaw=55, L=Lc, rd=rd, pose="stand", face="happy", look=(.6, -1)); hen_key(a3, actor=(k if k in ("dot", "pearl") else None))
    return scene(R, [(liz, {}, "liz"), (hens, {}, "hens")], keep=[("liz", .85)], extra_back=_s6_shade)

def _s6_pick(st, f):
    return "bliss" if cur(st, "lizard", f) == "rock_crowned_bliss" else "crown"

def _s6_live(c, f, st):
    """(withdrawn by the Choreographer's G2 revision: the chain is on his neck from the cut 556; kept for reference)"""
    return
    t = max(0.0, (f - 556) / 13.0); u = t * t
    cx, cy = S6_LIZ[0] - 40, 620 * u + 200 * (1 - u)
    p_w = skia.Paint(AntiAlias=True, Color=skia.Color(246, 242, 232)); p_y = skia.Paint(AntiAlias=True, Color=skia.Color(240, 192, 48))
    p_i = skia.Paint(AntiAlias=True, Color=skia.Color(60, 44, 40), Style=skia.Paint.kStroke_Style, StrokeWidth=3)
    p_s = skia.Paint(AntiAlias=True, Color=skia.Color(90, 130, 60), Style=skia.Paint.kStroke_Style, StrokeWidth=6)
    c.drawOval(skia.Rect(cx - 120, cy - 40, cx + 120, cy + 40), p_s)
    for i in range(12):
        a = i / 12 * 6.283; dx, dy = math.cos(a) * 120, math.sin(a) * 40
        for j in range(8):
            b = j / 8 * 6.283
            c.drawCircle(cx + dx + math.cos(b) * 13, cy + dy + math.sin(b) * 13, 9, p_w)
        c.drawCircle(cx + dx, cy + dy, 8, p_y); c.drawCircle(cx + dx, cy + dy, 20, p_i)

register(6, _s6_build, [("crown", dict(st="crown")), ("bliss", dict(st="bliss"))], pick=_s6_pick, median=36.0, toe=(.07, .8, .03), drift=(0.0, -.15), post=lambda kw, img, occl, planes: B.sun_streaks(img, occl, seed=6))


# ============================================================================================================================
# 7 LOG_SIDE: night, eye level along the roost log (drawn in screen space, receding right); the hens perched in a row toward the lens,
# Goldie nearest; on 'saw' (703) every head lifts and turns left toward the rock off frame
# ============================================================================================================================
S7_ROCK = (340.0, 900.0, 540.0)
S7_ROW = ("goldie", "pearl", "dot", "rusty", "brown", "speckled", "gold", "blackhen", "brown", "gold")
def log_tube(p, a, b, ra, rb, L, rd, seed=0, col="#5e4a36"):
    """a fallen log from a (near, radius ra) to b (far, rb): one form, the bark drawn, a cut end disc at the near end"""
    n = 24; pts = []
    for i in range(n + 1):
        t = i / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t; r = ra + (rb - ra) * t
        pts.append((x, y, r))
    top = [(x, y - r) for x, y, r in pts]; bot = [(x, y + r) for x, y, r in pts][::-1]
    sh = poly(top + bot)
    B.form(p, sh, col, light=L, shade="#241a14", core=.14, rim=LC.RIM, rim_dir=rd, rim_px=4, ink=7, R=ra)
    m = rast(sh)
    B.bark(p, m.full() if hasattr(m, "full") else None, (min(a[0], b[0]), min(a[1], b[1]) - ra, max(a[0], b[0]), max(a[1], b[1]) + ra), 70, "#2a1e16", seed=seed)
    g = np.random.default_rng(seed + 700)
    cm = np.zeros((H, W), np.float32); x0_, y0_, x1_, y1_ = m.box
    fx0, fy0, fx1, fy1 = max(0, x0_), max(0, y0_), min(W, x1_), min(H, y1_)
    if fx0 < fx1 and fy0 < fy1: cm[fy0:fy1, fx0:fx1] = m.a[fy0 - y0_:fy1 - y0_, fx0 - x0_:fx1 - x0_]
    for k in range(46):   # (flat gate) bark grain drawn along the log: long thin strokes, light on the top half, dark below
        v = g.uniform(-.85, .85); t0 = g.uniform(-.1, .9); t1 = min(1.0, t0 + g.uniform(.12, .4)); pp = []
        for j in range(7):
            t = t0 + (t1 - t0) * j / 6; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t; r = ra + (rb - ra) * t
            pp.append((x, y + v * r * .92 + math.sin(t * 19 + k) * r * .03))
        p.stroke(pp, g.uniform(2.5, 6) * ra / 200, None, mix(col, "#e8d6b8", .45) if v < 0 else "#1c140e", alpha=g.uniform(.4, .75), clip=cm,
                 taper=(.3, .3))
    B.form(p, ellipse(a[0], a[1], ra * .45, ra * .98), "#9a7a58", light=L, shade="#4a3626", core=.1, ink=6, R=ra)
    for k in range(3): p.ink(ellipse(a[0], a[1], ra * .12 * (k + 1), ra * .26 * (k + 1)), 2.5, "#5a4030")
    return pts

def row_on_log(p, pts, kinds, L, rd, s0, s1, pose="roost", face="calm", yaw=-40, look=None, skip=(), goldie_first=True, head_dy=0.0):
    """hens perched along a log's top, big at the near end; returns anchors (near to far), drawn far to near"""
    out = []; n = len(kinds)
    for j in range(n - 1, -1, -1):
        if j in skip or not kinds[j]: continue
        t = (j + .4) / n; i = min(len(pts) - 1, int(t * (len(pts) - 1)))
        x, y, r = pts[i]; s_ = s0 + (s1 - s0) * t
        fn = LC.goldie if kinds[j] == "goldie" else (lambda q, *a, **k: LC.hen(kinds[j], q, *a, **k))
        an = fn(p, x, y - r * .55 - s_ * .22, s_, yaw=yaw, pitch=4, L=L, rd=rd, pose=pose, face=face, look=look, head_dy=head_dy)
        out.append(an); hen_key(an, actor=("goldie" if kinds[j] == "goldie" else None))
    return out

def _s7_build(st="settle"):
    R = plate(lens("LOG_SIDE"), "night", flock=0, log=False, rock=False)
    Lc, rd = figL(R)
    lg = Plane(); hens = Plane(); rk = Plane(); liz = Plane()
    # THE ROCK behind the log, upper left, the lizard sitting on it in the moonlight, still, PUBLIC, facing the row
    rka = LC.rock(rk, "old", L=Lc, rd=(.3, -1.0), letters="none", daisies=True, x=S7_ROCK[0], y=S7_ROCK[1], w=S7_ROCK[2], view="front",
                  rim="#cfdcff")
    top = rka.get("top", S7_ROCK[:2]) if isinstance(rka, dict) else S7_ROCK[:2]
    an = LC.lizard(liz, top[0] + 40, top[1] - 150, 300, yaw=42, pitch=4, L=FILL_L, rd=(.3, -1.0), pose="rock_sit", face="public",
                   garland="fresh", rim="#dfe8ff")
    liz_key(an)
    pts = log_tube(lg, (320, 1340), (1180, 820), 260, 40, Lc, rd, seed=7)
    if st == "settle":
        row_on_log(hens, pts, S7_ROW, Lc, rd, 420, 90, face="sleep", yaw=-30, look=(.2, .3), head_dy=.04)
    else:
        row_on_log(hens, pts, S7_ROW, Lc, rd, 420, 90, face="awed", yaw=-82, look=(-1.0, -.8), head_dy=-.08)
    tint = RW.tint("night"); tinted(lg, tint); tinted(hens, [min(1, v * 1.35) for v in tint]); tinted(rk, [min(1, v * 1.2) for v in tint])
    lift_fig(liz, LIZ_LIFT); tinted(liz, [min(1, v * 1.15) for v in tint])
    return scene(R, [(rk, {}, "rock"), (liz, {}, "liz"), (lg, {}, "log"), (hens, {}, "hens")], keep=[("hens", .55), ("liz", .7)],
                 extra_back=lambda q: night_ground(q, R, 7))

def _s7_pick(st, f): return "look" if cur(st, "flock", f) == "log_row_look_left" else "settle"
register(7, _s7_build, [("settle", dict(st="settle")), ("look", dict(st="look"))], pick=_s7_pick, median=34.0, drift=(-.15, 0.0))


# ============================================================================================================================
# 9 LOG_OTS: behind the log, Pearl and Dot big in the lower foreground (profile, cheek, eye and comb toward the rock), leaning their heads
# together, eyes heavy; up the frame THE ROCK's front with the daisies and the lizard on top in his PUBLIC pose, the moon behind him
# ============================================================================================================================
def _s9_build(st="a"):
    R = plate(lens("LOG_OTS", cy=600.0), "night", flock=0, letters="fresh")
    Lc, rd = figL(R)
    liz = Plane(); hens = Plane()
    tp = R["rock"]["top"]
    an = LC.lizard(liz, tp[0] + 10, tp[1] - 125, 230, yaw=-12, pitch=-4, L=Lc, rd=rd, pose="rock_sit", face="public", garland="fresh"); lift_fig(liz, LIZ_LIFT)
    liz_key(an)
    lg = Plane(); lp = log_tube(lg, (-120, 1330), (1200, 1290), 190, 170, Lc, rd, seed=9)
    a1 = LC.hen("pearl", hens, 330, 1060, 520, yaw=62, L=Lc, rd=rd, pose="roost", face="trust", look=(.3, -1.0), head_dx=.05, head_dy=-.04)
    a2 = LC.hen("dot", hens, 760, 1080, 500, yaw=-62, L=Lc, rd=rd, pose="roost", face="trust", look=(-.3, -1.0), head_dx=-.05, head_dy=-.04)
    hen_key(a1, actor="pearl"); hen_key(a2, actor="dot")
    tint = RW.tint("night"); tinted(liz, [min(1, v * 1.3) for v in tint]); tinted(hens, [min(1, v * 1.3) for v in tint]); tinted(lg, tint)
    return scene(R, [(liz, {}, "liz"), (lg, {}, "log"), (hens, {}, "hens")], keep=[("liz", .5), ("hens", .45)],
                 extra_back=lambda q: night_ground(q, R, 9))
register(9, _s9_build, [("a", dict(st="a"))], median=34.0, drift=(0.0, -.2))

# ============================================================================================================================
# 11 LOG_HIGH: high over the roost log at grey-blue dawn: the log runs diagonally up the frame, the row waking; one GAP where Pearl slept
# (a pressed hollow in the moss, one white down tuft); Dot beside it turns her head to the empty place on 'one' (1093)
# ============================================================================================================================
S11_ROW = ("brown", "rusty", "dot", None, "gold", "black", "white", "speckle", "brown")
def _s11_build(st="wake"):
    R = plate(RW.cam_at((1.6, 5.6, 8.6), (.0, LC.YARD + .2, 4.4), f=900.0), "dawn", flock=0, log=False, rock=False, house=False)
    Lc, rd = figL(R)
    lg = Plane(); hens = Plane(); fx = Plane()
    pts = log_tube(lg, (40, 1370), (980, 300), 150, 55, Lc, rd, seed=11, col="#6a5a48")
    # the moss on its top, and the gap: a pressed hollow and one white tuft
    n = len(S11_ROW); tg = (3 + .4) / n; i = int(tg * (len(pts) - 1)); gx, gy, gr = pts[i]
    for x, y, r in pts[::2]: lg.flat(ellipse(x, y - r * .55, r * .7, r * .28), "#6a7a4a", alpha=.8)
    lg.flat(ellipse(gx, gy - gr * .55, gr * .62, gr * .22), "#3e4a2e"); lg.ink(ellipse(gx, gy - gr * .55, gr * .62, gr * .22), 3, "#2a2a1e")
    LC.feather(fx, gx + 10, gy - gr * .6, 56, ang=-30, col="feather_white", L=Lc, rd=rd, rim_k=1.4); key_disc(gx, gy - gr * .6, 40)
    turn = st == "turn"
    for j in range(n - 1, -1, -1):
        k = S11_ROW[j]
        if not k: continue
        t = (j + .4) / n; i = min(len(pts) - 1, int(t * (len(pts) - 1))); x, y, r = pts[i]; s_ = 330 - 210 * t
        if k == "dot":
            an = LC.hen("dot", hens, x, y - r * .5 - s_ * .2, s_ * 1.08, yaw=(70 if turn else -35), pitch=30, L=Lc, rd=rd, pose="stand",
                        face=("awed" if turn else "calm"), look=((1.0, -.6) if turn else (0, .3)))
        else:
            an = LC.hen(k, hens, x, y - r * .5 - s_ * .2, s_, yaw=(-40 if j % 2 else 40), pitch=30, L=Lc, rd=rd,
                        pose=("flap_up" if j in (5,) else "roost"), face=("sleep" if j in (1, 7) else "calm"))
        hen_key(an, actor=(k if k in ("dot", "pearl") else None))
    def eb(q):
        q.rgb *= np.array([.8, .88, 1.02], np.float32)[None, None, :]; night_ground(q, R, 11)
        B.ripples(q, (0, 0, W, 330), 110, "#d4cce8", seed=11, ln=(90, 260), persp=False, alpha=(.4, .8))
        B.ripples(q, (0, 0, W, 330), 70, "#5a5478", seed=111, ln=(90, 260), persp=False, alpha=(.3, .6))
    return scene(R, [(lg, {}, "log"), (hens, {}, "hens"), (fx, {}, "fx")], keep=[("hens", .4)], extra_back=eb)
def _s11_pick(st, f): return "turn" if cur(st, "dot", f) == "turn_to_gap" else "wake"
register(11, _s11_build, [("wake", dict(st="wake")), ("turn", dict(st="turn"))], pick=_s11_pick, median=40.0, deep=.01, neutral=3.0, drift=(0.0, -.2))


# ============================================================================================================================
# 14 LOG_END: low at the end of the log at night: a speckled hen asleep big at the left; the lizard's long snout slides in from the dark
# at the right edge (enter 1328 -> 1343), rim-lit silver; on 'took' (1344) the place is empty, a dent in the moss, ONE speckled feather
# falling on a drawn path (feather.fall 1345 -> 1375), latched on twos
# ============================================================================================================================
S14_FALL = [(380.0, 760.0), (430.0, 860.0), (350.0, 960.0), (420.0, 1060.0), (380.0, 1120.0)]
S14_FALL_N = 16
def _s14_build(st="hen", fall=-1):
    R = plate(lens("LOG_END", cx=300.0), "night", flock=0, log=False, rock=False)
    Lc, rd = figL(R)
    lg = Plane(); hen_ = Plane(); liz = Plane(); fx = Plane()
    pts = log_tube(lg, (300, 1230), (-400, 1100), 210, 140, Lc, rd, seed=14)
    far = Plane()   # (critic m3) a second hen further along the log, asleep; once the place is empty she opens ONE eye at the gap
    a0 = LC.hen("brown", far, 130, 870, 330, yaw=55, L=Lc, rd=rd, pose="roost", face=("one_eye" if st == "gone" else "sleep"),
                look=((1.0, .1) if st == "gone" else None), head_dy=.06); hen_key(a0)
    if st != "gone":
        an = LC.hen("speckled", hen_, 390, 905, 500, yaw=60, L=Lc, rd=rd, pose="roost", face="sleep", head_dy=.08); hen_key(an)
    else:
        lg.flat(ellipse(380, 1040, 150, 34), "#2e3426"); lg.ink(ellipse(380, 1040, 150, 34), 3, "#20241a")
        if fall >= 0:
            t = fall / float(S14_FALL_N - 1); P = D.sample_spline(S14_FALL, 120, closed=False); x_, y_ = P[min(119, int(t * 119))][:2]
            LC.feather(fx, x_, y_, 120, ang=-14 + (1 - t) * 34 * math.sin(t * 9.0), col="#f4f2ec", L=Lc, rd=rd, curl=.25, rim_k=1.4)
            key_disc(x_, y_, 50)
    if st == "liz":
        a = wlizard(liz, 1060, 800, 560, yaw=-90, pitch=0, L=Lc, rd=(-.35, -1.0), pose="rock_settle", face="private", garland="wilting",
                      belly=1, draw=("head",))
        liz_key(a)
    tint = RW.tint("night")
    for q in (lg, hen_, liz, fx): tinted(q, [min(1, v * 1.3) for v in tint])
    tinted(far, [min(1, v * 1.4) for v in tint])
    return scene(R, [(lg, {}, "log"), (far, {}, "far"), (hen_, {}, "hen"), (liz, {}, "liz"), (fx, {}, "fx")], keep=[("hen", .45), ("far", .5), ("fx", .5)],
                 extra_back=lambda q: night_ground(q, R, 14))

def _s14_draw(c, f, st, S, name):
    if name == "hen":
        B.put(c, S["hen"])
        e = chan(st, "snout", "enter", f, 1.0)
        B.put(c, S["snout"], dx=(1 - e) * 420)
    else:
        B.put(c, S[name])
def _s14_pick(st, f):
    if cur(st, "hen", f) != "gone": return "hen"
    u = chan(st, "hen", "feather.fall", f, 0.0)
    return "g%d" % min(S14_FALL_N - 1, int(u * (S14_FALL_N - 1) / 2) * 2) if u > 0 else "g0"
register(14, _s14_build, [("hen", dict(st="hen")), ("liz", dict(st="liz", _sprites={"snout": "liz"}))] +
         [("g%d" % k, dict(st="gone", fall=k)) for k in range(0, S14_FALL_N, 2)], pick=_s14_pick, draw=_s14_draw, median=30.0, drift=(0.0, 0.0))


# ============================================================================================================================
# 15 FROG_EDGE (G4b): low at the river's edge at dawn: the frog big on its lily pad in the near water; the thinned flock at the edge
# above, searching; on 'blamed' (1424) every head swings to glare at the frog, the frog's eyes go round; on 'him' (1444) he sinks slowly,
# eyes last (sink 1445 -> 1469, latched drawings); behind them on THE ROCK the lizard basks, eyes shut, belly rounder, and sweeps his tail
# ============================================================================================================================
S15_FROG = (560.0, 1030.0, 230.0)
S15_SINK = (0.0, .3, .55, .8, 1.0)
def lily_pad(p, x, y, s, L, rd):
    lp = D.path_diff(ellipse(x, y + s * .28, s * .85, s * .25), poly([(x, y + s * .28), (x + s * .9, y + s * .1), (x + s * .9, y + s * .32)]))
    form(p, lp, PAL["lily_pad"], light=L, shade="#24502a", core=.1, rim=LC.RIM, rim_dir=rd, rim_px=2, ink=max(2, s * .03), R=s * .3)
    for j in range(5):
        a = math.radians(170 + j * 38)
        p.stroke([(x, y + s * .28), (x + math.cos(a) * s * .7, y + s * .28 + math.sin(a) * s * .2)], 3, 2, "#2a5a2a", alpha=.6)

def _s15_build(st="search", sink=0.0, tail=0):
    R = plate(lens("FROG_EDGE", cy=820.0), "dawn", flock=0, letters="fresh")
    Lc, rd = figL(R)
    liz = Plane(); far = Plane(); near = Plane(); pad = Plane(); frog_ = Plane()
    tp = R["rock"]["top"]
    a = wlizard(liz, tp[0] - 30, tp[1] - 60, 150, yaw=-60, pitch=10, L=Lc, rd=rd, pose="rock_bask", face="shut", belly=1,
                  garland="wilting", tail_k=(1.0 if not tail else -.6)); lift_fig(liz, LIZ_LIFT)
    liz_key(a)
    glare = st != "search"
    fx_, fy_, fs = S15_FROG
    LC.flock(far, 150, (-40, 640, 1120, 900), Lc, rd, seed=15, golden=True, pose=("stand" if glare else "peck"),
             face=("glare" if glare else "calm"), look_at=(fx_, fy_), s_far=60, s_near=120)
    for k, x, y, s_, yaw in (("dot", 330, 860, 250, 40), ("rusty", 760, 880, 240, -40)):
        an = LC.hen(k, near, x, y, s_, yaw=yaw, L=Lc, rd=rd, pose="stand" if glare else "peck", face="glare" if glare else "calm",
                    look=((fx_ - x) / 400, 1.0) if glare else None, head_dy=.06 if glare else .0)
        hen_key(an, actor=(k if k in ("dot", "pearl") else None))
    lily_pad(pad, fx_, fy_, fs, Lc, rd)
    LC.frog(frog_, fx_, fy_ + sink * fs * .62, fs, L=Lc, rd=rd, face=("side_eye" if not glare else "calm"), pad=False)
    if sink > 0:   # the water closes over him: keep only what is above the pad's waterline
        yy = np.arange(H, dtype=np.float32)[:, None]; cutm = np.clip((fy_ + fs * .18 - yy) / 3.0, 0, 1)
        frog_.rgb *= cutm[..., None]; frog_.a *= cutm
        for k in range(3):
            r_ = fs * (.55 + .25 * k) * (.6 + .4 * sink)
            pad.ink(ellipse(fx_, fy_ + fs * .2, r_, r_ * .22), 4, "#d8e0e8", alpha=.75 - .2 * k)
    key_disc(fx_, fy_ - fs * .05 + sink * fs * .3, fs * .4)
    return scene(R, [(liz, {}, "liz"), (far, {"blur": .8}, "far"), (near, {}, "near"), (pad, {}, "pad"), (frog_, {}, "frog")],
                 keep=[("liz", .7), ("frog", .7)], extra_back=lambda q: (water_detail(q, R, 15),
                 B.ripples(q, (0, 1380, W, H), 260, "#8a8ea8", seed=151, ln=(70, 240), alpha=(.35, .7)),
                 B.ripples(q, (0, 1380, W, H), 160, "#0e1018", seed=152, ln=(70, 240))))

def _s15_pick(st, f):
    d = cur(st, "frog", f)
    if d == "pad_sit": return "search"
    if d == "eyes_round": return "glare"
    u = chan(st, "frog", "sink", f, 0.0); k = 0
    for i, v in enumerate(S15_SINK):
        if u >= v - 1e-6: k = i
    return "sink%d" % k
register(15, _s15_build, [("search", dict(st="search")), ("glare", dict(st="glare"))] +
         [("sink%d" % i, dict(st="sink", sink=v, tail=1)) for i, v in enumerate(S15_SINK)], pick=_s15_pick, median=40.0, drift=(0.0, -.2), neutral=2.0, deep=.005)


# ============================================================================================================================
# 16 DOT_TURN: eye level, Dot big chest-up in the near foreground on the bare earth by the chicken house, the thinned flock behind; on
# 'asking' (1555) she turns her head to profile left toward the rock, eyes narrowed
# ============================================================================================================================
def _s16_build(st="stand"):
    R = plate(lens("DOT_TURN"), "overcast", flock=0)
    Lc, rd = figL(R)
    far = Plane(); dot = Plane(); fx = Plane()
    LC.flock(far, 120, (-40, 760, 1120, 1080), Lc, rd, seed=16, golden=True, pose="peck", s_far=60, s_near=130)
    turn = st == "turn"
    an = LC.hen("dot", dot, 560, 1130, 900, yaw=(-88 if turn else 38), L=Lc, rd=rd, pose="stand", face=("side" if turn else "calm"),
                look=((-1.0, 0) if turn else (.2, .1)))
    hen_key(an, actor="dot")
    return scene(R, [(far, {"blur": 1.2}, "far"), (dot, {}, "dot")], keep=[("dot", .4)], extra_back=lambda q: night_ground(q, R, 16))
def _s16_pick(st, f): return "turn" if cur(st, "dot", f) == "turn_to_rock" else "stand"
register(16, _s16_build, [("stand", dict(st="stand")), ("turn", dict(st="turn"))], pick=_s16_pick, median=40.0, drift=(.15, 0.0))

# ============================================================================================================================
# 17 FLOCK_HIGH: high over the yard looking down at the thinned flock (gaps, a few dropped feathers); on 'friends' (1612) heads turn up to
# the top edge, where THE ROCK's front edge and the lizard's head lie; his one eye opens a slit, the catchlight on
# ============================================================================================================================
def _s17_build(st="a"):
    R = plate(lens("FLOCK_HIGH", cy=1060.0), "overcast", flock=0, rock=False, house=False)
    Lc, rd = figL(R)
    rk = Plane(); liz = Plane(); fl = Plane(); fx = Plane()
    turned = st == "b"
    LC.rock(rk, "old", L=Lc, rd=rd, letters="fresh", daisies=True, x=560.0, y=670.0, w=1250.0, view="front", top_only=False)
    a = wlizard(liz, 560, 430, 400, yaw=-8, pitch=35, L=Lc, rd=rd, pose="rock_bask", face="private", belly=1, garland="wilting",
                  lid=(.72 if turned else 1.0), catch=turned, head_pitch=-10); lift_fig(liz, LIZ_LIFT)
    liz_key(a)
    LC.flock(fl, 120, (-140, 700, 1220, 1280), Lc, rd, seed=17, golden=True, pose=("awed" if turned else "peck"), look_at=(560, 360),
             s_far=110, s_near=170)
    an = LC.hen("dot", fl, 520, 900, 340, yaw=(-20 if turned else 50), pitch=30, L=Lc, rd=rd, pose="stand",
                face=("look_up" if turned else "calm"), look=((0, -1.0) if turned else None)); hen_key(an, actor="dot")
    g = np.random.default_rng(17)
    for i in range(6):
        LC.feather(fx, g.uniform(80, 1000), g.uniform(700, 1250), 64, ang=g.uniform(-60, 60), col=("feather_white" if i % 2 else "dot_black"), L=Lc, rd=rd)
    return scene(R, [(rk, {}, "rock"), (liz, {}, "liz"), (fx, {}, "fx"), (fl, {}, "flock")], keep=[("liz", .7)],
                 extra_back=lambda q: night_ground(q, R, 17))
def _s17_pick(st, f): return "b" if cur(st, "lizard", f) == "eye_open_slit" else "a"
register(17, _s17_build, [("a", dict(st="a")), ("b", dict(st="b"))], pick=_s17_pick, median=40.0, drift=(0.0, -.15))


# ============================================================================================================================
# 18 SPLASH_OTS: low behind four hens big in the lower foreground (cheeks, eyes, combs; half-turned toward the rock at the left), the river
# beyond with reeds and hyacinth; a white splash bursts up in the reeds (burst 1743 -> 1767); on 'river' (1746) every head whips to it
# ============================================================================================================================
S18_SPLASH = (640.0, 640.0)
S18_BURST = (0.0, .12, .3, .5, .7, .88, 1.0)
def splash(p, x, y, u, s=1.0):
    """a drawn white splash crown at stage u 0..1: a column and droplets rising, then falling and spreading rings"""
    if u <= 0: return
    up = min(1.0, u / .5); dn = max(0.0, (u - .5) / .5)
    h = 260 * s * up * (1 - .6 * dn)
    col = "#eef4f8"; ink = "#5a7088"
    crown = poly([(x - 70 * s, y), (x - 40 * s, y - h * .6), (x - 15 * s, y - h), (x + 5 * s, y - h * .7), (x + 25 * s, y - h * .95),
                  (x + 45 * s, y - h * .5), (x + 75 * s, y)])
    if h > 8:
        p.flat(spline([(x - 70 * s, y), (x - 40 * s, y - h * .6), (x - 15 * s, y - h), (x + 5 * s, y - h * .72), (x + 25 * s, y - h * .95),
                       (x + 45 * s, y - h * .5), (x + 75 * s, y), (x, y + 10)], t=.7), col)
        p.ink(spline([(x - 70 * s, y), (x - 40 * s, y - h * .6), (x - 15 * s, y - h), (x + 5 * s, y - h * .72), (x + 25 * s, y - h * .95),
                      (x + 45 * s, y - h * .5), (x + 75 * s, y), (x, y + 10)], t=.7), 4, ink)
    g = np.random.default_rng(18)
    for i in range(14):
        a = g.uniform(-2.7, -.45); v = g.uniform(.6, 1.2) * 300 * s
        tt = u * 1.3; dx = math.cos(a) * v * tt; dy = math.sin(a) * v * tt + 520 * s * tt * tt * .5
        r_ = g.uniform(7, 15) * s
        if dy < 40: p.flat(ellipse(x + dx, y + dy, r_, r_ * 1.2), col); p.ink(ellipse(x + dx, y + dy, r_, r_ * 1.2), 2.5, ink)
    for k in range(3):
        rr = (60 + 70 * k) * s * (.4 + u)
        p.ink(ellipse(x, y + 8, rr, rr * .2), 4, "#dfe8f0", alpha=max(0, .8 - .25 * k))

def _s18_build(st="rock", burst=0.0):
    R = plate(lens("SPLASH_OTS", cy=900.0), "overcast", flock=0, rock=False)
    Lc, rd = figL(R)
    rd_ = Plane(); sp = Plane(); hens = Plane()
    g = np.random.default_rng(18)
    for i in range(30):
        x = S18_SPLASH[0] + g.uniform(-260, 260); y = S18_SPLASH[1] + g.uniform(-10, 60)
        B.reed(rd_, x, y, g.uniform(120, 260), g.uniform(-40, 40), ("#7a8a40", "#5a6a30", "#8a9a50")[i % 3], g.uniform(5, 9), seed=i)
    splash(sp, S18_SPLASH[0], S18_SPLASH[1] + 20, burst, 1.3)
    whip = st == "river"
    for k, x, y, s_ in (("dot", 330, 1170, 380), ("brown", 740, 1175, 380), ("gold", 470, 1300, 430), ("rusty", 650, 1310, 420)):
        an = LC.hen(k, hens, x, y, s_, yaw=(70 if whip else -70), L=Lc, rd=rd, pose="stand", face=("awed" if whip else "calm"),
                    look=((.5, -1.0) if whip else (-1.0, -.4)), head_dy=(-.08 if whip else .0))
        hen_key(an, actor=(k if k in ("dot", "pearl") else None))
    def eb(q):
        water_detail(q, R, 18); night_ground(q, R, 18)
    return scene(R, [(rd_, {}, "reeds"), (sp, {}, "splash"), (hens, {}, "hens")], keep=[("hens", .3)], extra_back=eb)
def _s18_pick(st, f):
    u = chan(st, "splash", "burst", f, 0.0); k = 0
    for i, v in enumerate(S18_BURST):
        if u >= v - 1e-6: k = i
    return ("river" if cur(st, "flock", f) == "whip_to_river" else "rock") + "%d" % k
register(18, _s18_build, [(("river" if i >= 3 else "rock") + "%d" % i, dict(st=("river" if i >= 3 else "rock"), burst=v)) for i, v in enumerate(S18_BURST)] +
         [("rock%d" % i, dict(st="rock", burst=v)) for i, v in enumerate(S18_BURST) if i >= 3] +
         [("river%d" % i, dict(st="river", burst=v)) for i, v in enumerate(S18_BURST) if i < 3],
         pick=_s18_pick, median=40.0, drift=(0.0, -.15), post=lambda kw, img, occl, planes: B.ink_moon(B.sun_streaks(img, occl, seed=18, col=(.8, .8, .78), n=15, alpha=.6, thr=.9), planes["hens"].a, col=(.22, .22, .24), k=.45, axis=1), neutral=2.5)


# ============================================================================================================================
# 22-23 R_CAM (A's frozen lens and designed back row): the nights montage, played cold, LOCKED: each 'night' a latched new night (the
# moon moved, the row thinner, the pile taller with a new colour on top). The lizard on top as A draws him in 8 (PR), PUBLIC to the flock.
# ============================================================================================================================
PR = dict(x=575.0, y=595.0, s=215.0, yaw=118.0, pitch=8.0, head_yaw=-38.0)
R_ROWS = {"handful": ("brown", None, None, "dot", "goldie", None, "white", None, "rusty", None, "brown", "speckle"),
          "12":      ("brown", None, None, None, "goldie", None, "white", None, "rusty", None, None, "speckle"),
          "4":       (None, None, None, None, "goldie", None, "white", None, "rusty", None, None, None),
          "2":       (None, None, None, None, "goldie", None, None, None, None, None, None, None)}
R_NIGHTS = {"n1": (-.35, .32, 1.0), "n2": (.25, .38, 1.0), "n3": (-.15, .22, 1.0), "n4": (.4, .12, 1.0)}
def _r_build(night="n1", row="handful", pile=6, letters="faint"):
    R = plate(lens("R_CAM"), "night", sun=R_NIGHTS[night], row=R_ROWS[row], row_pose="look", pile=pile, letters=letters)
    _, rd = figL(R, (PR["x"], PR["y"]))
    liz = Plane()
    a = LC.lizard(liz, L=FILL_L, rd=rd, pose="rock_sit", face="public", garland="brown", belly=2, **PR); liz_key(a)
    tinted(liz, R["tint"])
    def eb(q):   # (flat gate) the near water under the lens' dark foot: drawn moonlit ripples and long reflection lines
        B.ripples(q, (0, 1480, W, H), 150, "#7a8ac0", seed=22, ln=(80, 260), alpha=(.45, .85), w=(3, 7))
        B.ripples(q, (0, 1480, W, H), 90, "#04060c", seed=221, ln=(80, 260))
    return scene(R, [(liz, {}, "liz")], keep=[("liz", .6)], extra_back=eb)
def _r_pick(st, f): return cur(st, "night", f)
register(22, _r_build, [("n1", dict(night="n1", row="handful", pile=6)), ("n2", dict(night="n2", row="12", pile=7))], pick=_r_pick,
         median=32.0, drift=(0.0, 0.0))
register(23, _r_build, [("n3", dict(night="n3", row="4", pile=9, letters="washed")), ("n4", dict(night="n4", row="2", pile=11, letters="washed"))],
         pick=_r_pick, median=32.0, drift=(0.0, 0.0), neutral=1.6)

# ============================================================================================================================
# 24 LAST_LOG: night, low along the empty roost log: Goldie alone and big at the near end; the log runs away into the dark with the dents
# of the missing hens in its moss; at its far end THE ROCK in moonlight with the lizard small on it; on 'left' (2329) she turns her head
# to look down the empty log
# ============================================================================================================================
def _s24_build(st="a"):
    R = plate(lens("LAST_LOG"), "night", flock=0, log=False, rock=False, moon=False)
    Lc, rd = figL(R)
    lg = Plane(); gol = Plane(); liz = Plane(); rk = Plane()
    tp = (840.0, 690.0)
    rka = LC.rock(rk, "old", L=Lc, rd=(-.2, -1.0), letters="washed", daisies=True, x=tp[0], y=tp[1] + 70, w=300.0, view="front")
    top = rka.get("top", tp) if isinstance(rka, dict) else tp
    a = LC.lizard(liz, top[0] - 10, top[1] - 42, 80, yaw=-55, pitch=4, L=Lc, rd=(-.2, -1.0), pose="rock_sit", face="public", garland="brown", belly=2)
    pts = log_tube(lg, (160, 1330), (tp[0] - 160, tp[1] + 120), 250, 22, Lc, rd, seed=24)
    for k in range(3, 22, 3):
        x, y, r = pts[k]; lg.flat(ellipse(x, y - r * .6, r * .55, r * .2), "#2e3826"); lg.ink(ellipse(x, y - r * .6, r * .55, r * .2), 2, "#1e2418")
    x, y, r = pts[2]
    turn = st == "b"
    an = LC.goldie(gol, x + 90, y - r * .55 - 120, 560, yaw=(65 if turn else -40), L=Lc, rd=rd, pose="roost", face=("calm" if turn else "trust"),
                   look=((1.0, -.3) if turn else (0, .2)))
    hen_key(an, actor="goldie")
    tint = RW.tint("night")
    for q in (lg, gol, liz): tinted(q, [min(1, v * 1.3) for v in tint])
    for q in (rk,): tinted(q, [min(1, v * 1.3) for v in tint])
    def eb(q):
        night_ground(q, R, 24); B.moon(q, 860, 420, 70)
    return scene(R, [(rk, {}, "rock"), (liz, {}, "liz"), (lg, {}, "log"), (gol, {}, "gol")], keep=[("gol", .5)], extra_back=eb,
                 glows=[(860, 420, 480, (.7, .78, 1.0), .35)])
def _s24_pick(st, f): return "b" if cur(st, "goldie", f) == "turn_along_log" else "a"
register(24, _s24_build, [("a", dict(st="a")), ("b", dict(st="b"))], pick=_s24_pick, median=32.0, drift=(0.0, -.15))


# ============================================================================================================================
# 25 GOLDIE_LOW: a low close of Goldie on the log at night, the moon behind her (a silver-gold rim on ruff and comb); on 'looked up' (2439)
# she raises her head toward the rock above the frame, eyes catching the moon, beak a little open
# 26 GOLDIE_OTS: over her shoulder (ruff, cheek, eye, comb lower left) up at the lizard on THE ROCK's front (letters washed, daisies brown),
# head and chest three-quarter front looking DOWN at her, PUBLIC, the brown garland, the moon behind him
# 27 GOLDIE_CLOSE: a close front three-quarter of Goldie waiting; on the beat (2639) she tilts her head 12 degrees, eyes still up
# ============================================================================================================================
def moon_sky(pl, R, mx, my, mr=95, seed=0):
    """a painted night sky for the closes (allowed for close shots): blue ramp, the moon with haze rings, stars, thin cloud bars"""
    B.night_sky(pl, (mx, my), mr, seed=seed, box=(0, 0, W, H))
    g = np.random.default_rng(seed)
    for i in range(16):
        y = 230 + i * 105 + g.uniform(-20, 20); x = g.uniform(-300, 300); w_ = g.uniform(900, 1500)
        pl.flat(ellipse(x + w_ / 2, y, w_ / 2, g.uniform(12, 26)), ("#4a5478", "#2a3456")[i % 2], alpha=.6)

def _s25_build(st="a"):
    R = plate(lens("GOLDIE_LOW"), "night", flock=0, log=False)
    Lc, rd = figL(R, (520, 700))
    rd = (-.2, -1.0)
    sky = Plane(); moon_sky(sky, R, 640, 420, 110, seed=25)
    B.ripples(sky, (0, 1400, W, H), 220, "#8a9ad0", seed=25, alpha=(.35, .7), ln=(70, 220))   # the river under the log, drawn
    B.ripples(sky, (0, 1400, W, H), 140, "#141c34", seed=251, ln=(70, 220))
    lg = Plane(); gol = Plane()
    log_tube(lg, (-200, 1220), (1300, 1130), 260, 240, Lc, rd, seed=25)   # (critic m5) she and the log raised: the band on the dark log
    up = st == "b"
    an = LC.goldie(gol, 560, 840, 900, yaw=-40, L=Lc, rd=rd, pose="roost", face=("look_up" if up else "trust"),
                   look=((-.5, -1.0) if up else (0, .1)), head_dy=(-.06 if up else .02), beak=(.35 if up else None))
    hen_key(an, actor="goldie")
    tint = [min(1, v * 1.45) for v in RW.tint("night")]
    tinted(lg, RW.tint("night")); tinted(gol, tint)
    return scene(R, [(sky, {}, "sky"), (lg, {}, "log"), (gol, {}, "gol")], keep=[("gol", .55)],
                 glows=[(640, 420, 520, (.7, .78, 1.0), .35)], extra_back=lambda q: (night_ground(q, R, 25),
                 B.ripples(q, (0, 1380, W, H), 220, "#8a9ad0", seed=25, alpha=(.35, .7), ln=(70, 220)), B.ripples(q, (0, 1380, W, H), 140, "#141c34", seed=251, ln=(70, 220))))
def _s25_pick(st, f): return "b" if cur(st, "goldie", f) == "look_up_rock" else "a"
register(25, _s25_build, [("a", dict(st="a")), ("b", dict(st="b"))], pick=_s25_pick, median=34.0, drift=(0.0, -.1))

def _s26_build(st="a"):
    R = plate(lens("GOLDIE_OTS", cy=700.0, zoom=1.25), "night", flock=0, log=False, letters="washed")
    Lc, rd = figL(R)
    liz = Plane(); gol = Plane(); lg = Plane()
    tp = R["rock"]["top"]
    a = LC.lizard(liz, tp[0] + 110, tp[1] - 230, 400, yaw=24, pitch=-6, L=Lc, rd=(0.2, -1.0), pose="rock_sit", face="public",
                  garland="brown", belly=2, head_pitch=-22, look=(-.5, .7))
    liz_key(a)
    log_tube(lg, (-200, 1470), (1300, 1430), 230, 220, Lc, rd, seed=26)
    an = LC.goldie(gol, 150, 1330, 640, yaw=60, L=Lc, rd=(.4, -1.0), pose="roost", face="look_up", look=(.7, -1.0), head_dy=-.05, beak=.3)
    hen_key(an, actor="goldie")
    tint = RW.tint("night")
    tinted(liz, [min(1, v * 1.35) for v in tint]); tinted(gol, [min(1, v * 1.4) for v in tint]); tinted(lg, tint); shade_band(gol, 1200, 1320, k=.6)
    return scene(R, [(liz, {}, "liz"), (lg, {}, "log"), (gol, {}, "gol")], keep=[("liz", .65), ("gol", .5)],
                 extra_back=lambda q: night_ground(q, R, 26))
register(26, _s26_build, [("a", dict(st="a"))], median=34.0, drift=(0.0, -.15))

def _s27_build(st="a"):
    R = plate(lens("GOLDIE_CLOSE"), "night", flock=0, log=False)
    Lc, rd = figL(R, (500, 700))
    sky = Plane(); moon_sky(sky, R, 260, 330, 80, seed=27)
    gol = Plane()
    tilt = st == "b"
    an = LC.goldie(gol, 540, 1380, 1500, yaw=32, L=Lc, rd=(-.6, -.8), pose="stand", face="look_up", look=(-.8, -1.0))
    cl = np.clip(gol.a, 0, 1).copy()
    for k in range(7):   # (flat gate) the wing's covert feather edges, drawn: long curved strokes over the wing's shade side
        y0 = 1150 + k * 36; pp = [(-20 + k * 30, y0 + 40), (220 + k * 20, y0 - 10), (470 + k * 10, y0 + 10), (640, y0 + 70)]
        gol.stroke(pp, 5 + k * .6, 3, "#5a3a1c" if k % 2 == 0 else "#d9a860", alpha=.55, clip=cl, taper=(.2, .4))
    for j, yy in enumerate(range(1500, 2060, 56)):   # the belly's soft feather scallops, rows of small arcs
        for xx in range(-40 + (j % 2) * 40, 1000, 80):
            gol.stroke([(xx - 34, yy - 10), (xx, yy + 14), (xx + 34, yy - 10)], 6, 2.5, "#6a4422", alpha=.6, clip=cl, taper=(.3, .3))
    shade_band(gol, 1050, 1300, k=.62)   # the belly turns away from the moon; the caption band on her shade side
    if tilt:   # the head (and chest) tilted 12 degrees about the breast
        hx, hy, hr = an["head"]
        M = cv2.getRotationMatrix2D((hx, hy + hr * 2.2), 12, 1.0)
        gol.rgb[:] = cv2.warpAffine(gol.rgb, M, (W, H)); gol.a[:] = cv2.warpAffine(gol.a, M, (W, H))
        an = dict(an); an["eyes"] = [tuple(list(M @ np.array([e[0], e[1], 1.0])) + [e[2]]) for e in an["eyes"]]; an.pop("eye", None)
        hx2, hy2 = M @ np.array([hx, hy, 1.0]); an["head"] = (hx2, hy2, hr)
    hen_key(an, actor="goldie")
    tinted(gol, [min(1, v * 1.45) for v in RW.tint("night")])
    return scene(R, [(sky, {}, "sky"), (gol, {}, "gol")], keep=[("gol", .55)], glows=[(260, 330, 420, (.7, .78, 1.0), .3)])
def _s27_pick(st, f): return "b" if cur(st, "goldie", f) == "tilt_wait" else "a"
def _s27_post(kw, img, occl, planes): return B.ink_moon(img, planes["gol"].a)
register(27, _s27_build, [("a", dict(st="a")), ("b", dict(st="b"))], pick=_s27_pick, median=34.0, drift=(0.0, -.1), post=_s27_post,
         deep=.015, neutral=2.0)


# ============================================================================================================================
# 31 FERN_LOW: ground level in the ferns at the forest edge: the lizard crawls toward the lens in his PRIVATE gait, belly low, the DEAD
# daisy chain; stride b on 'crawled' (2986); he advances (adv) and a fern bends over the garland (fern 2987 -> 2999)
# 32 ROOTS_HIGH: high over fig roots: his whole body crossing on the diagonal through a shaft of cold light, tail last (cross 0..1)
# ============================================================================================================================
def fern_front(pl, seed, L, k=0.0):
    g = np.random.default_rng(seed)
    for i, (x, y, ln, ang) in enumerate(((-20, 1500, 520, 40), (60, 1700, 600, 60), (1100, 1520, 520, 140), (1040, 1760, 620, 120),
                                        (200, 1900, 560, 75), (900, 1920, 560, 105))):
        B.fern(pl, x, y, ln, ang - (k * 18 if x > 540 else -k * 18), "#3e6a30", lit="#9ac060", w=14, seed=seed + i, n=13)

def forest_floor(q, y0=1040, seed=31):
    """the leaf litter under the ferns, drawn: a dark ramp, fallen leaves, twigs and litter strokes (the plate's pale ground covered)"""
    q.grad(box_(0, y0 - 40, W, H), [(0, "#2c3a22"), (.3, "#26301c"), (1, "#1a2014")], (0, y0 - 40), (0, H), blur=12)
    g = np.random.default_rng(seed)
    for i in range(90):
        x, y = g.uniform(0, W), g.uniform(y0, H); s_ = 14 + (y - y0) * .05; a = g.uniform(0, 180)
        q.flat(ellipse(x, y, s_, s_ * .45, rot=a), ("#4a4a26", "#5a4a2a", "#3a4a26", "#6a5a30")[i % 4], alpha=.85)
        q.stroke([(x - s_ * .8 * math.cos(math.radians(a)), y - s_ * .8 * math.sin(math.radians(a))),
                  (x + s_ * .8 * math.cos(math.radians(a)), y + s_ * .8 * math.sin(math.radians(a)))], 2, 1, "#20200f", alpha=.6)
    B.sand_strokes(q, (0, y0, W, H), 160, "#121a0c", seed=seed, alpha=(.4, .7))

def _s31_build(st="a", fk=0.0):
    R = plate(lens("FERN_LOW"), "forest", flock=0)
    Lc, rd = figL(R)
    liz = Plane(); fr = Plane()
    a = LC.lizard(liz, 520, 800, 400, yaw=(-24 if st == "a" else -14), pitch=6, L=Lc, rd=rd, pose="crawl", face="private", garland="dead",
                  belly=2, head_yaw=(0 if st == "a" else -8))
    liz_key(a)
    fern_front(fr, 31, Lc, fk)
    if fk > 0:
        B.fern(fr, 820, 700, 420, 170, "#4a7a38", lit="#a8d070", w=13, seed=99, n=12, droop=.6)
    return scene(R, [(liz, {}, "liz"), (fr, {"blur": 1.5}, "front")], keep=[("liz", .7)], extra_back=forest_floor,
                 glows=[(760, 250, 700, (.78, .86, .9), .3)])
def _s31_draw(c, f, st, S, name):
    adv = chan(st, "lizard", "adv", f, 0.0)
    B.put(c, S[name], scale=1.0 + .07 * adv, about=(540, 1000))
def _s31_pick(st, f):
    if cur(st, "lizard", f) != "crawl_stride_b": return "a"
    return "b2" if chan(st, "lizard", "fern", f, 0.0) >= .5 else "b"
register(31, _s31_build, [("a", dict(st="a")), ("b", dict(st="b")), ("b2", dict(st="b", fk=1.0))], pick=_s31_pick, draw=_s31_draw,
         median=36.0, drift=(0.0, 0.0), deep=.005, neutral=2.5)

def _s32_build(st="a"):
    R = plate(lens("ROOTS_HIGH"), "forest", flock=0)
    Lc, rd = figL(R)
    liz = Plane()
    a = LC.lizard(liz, 420, 600, 240, yaw=-135, pitch=62, L=Lc, rd=rd, pose="crawl", face="private", garland="dead", belly=2,
                  head_yaw=(30 if st == "a" else 34), tail_k=(1.0 if st == "a" else -1.0))
    liz_key(a)
    def shaft(q):
        q.add(poly([(250, 0), (620, 0), (1080, 1500), (620, 1920)]), "#c8d8e0", alpha=.22, blur=40)
        furrows(q, 900, H, q.rgb[1500, 300], seed=32)
        for i in range(5): B.fern(q, (80, 980, 160, 1020, 520)[i], (1500, 1300, 300, 900, 1700)[i], 260, (60, 120, 40, 130, 90)[i], "#3a6030", w=10, seed=40 + i)
    return scene(R, [(liz, {}, "liz")], keep=[("liz", .7)], extra_back=shaft, glows=[(430, 200, 600, (.78, .86, .9), .3)])
def _s32_draw(c, f, st, S, name):
    u = chan(st, "lizard", "cross", f, 0.0)
    B.put(c, S[name], dx=-60 + 140 * u, dy=60 - 160 * u, scale=1.24, about=(540, 960))
def _s32_pick(st, f): return "a" if (f - int(st.get("f0", 0))) % 24 < 12 else "b"
register(32, _s32_build, [("a", dict(st="a")), ("b", dict(st="b"))], pick=_s32_pick, draw=_s32_draw, median=36.0, drift=(0.0, 0.0), neutral=3.0, deep=.005)

# ====================================================================== LIFE: which baked plane each beats actor breathes with
LIFE = {4: {"lizard": "liz", "goldie": "gol"}, 5: {"lizard": "liz", "pearl": "pearl", "crowd": "front"}, 6: {"lizard": "liz", "pearl": "hens"},
        7: {"flock": "hens", "lizard": "liz"}, 9: {"lizard": "liz", "pearl": "hens"}, 11: {"dot": "hens"}, 14: {"hen": "hen"},
        15: {"lizard": "liz", "flock": "near", "frog": "frog"}, 16: {"dot": "dot", "flock": "far"}, 17: {"lizard": "liz", "flock": "flock"},
        18: {"flock": "hens"}, 22: {"lizard": "liz"}, 23: {"lizard": "liz"}, 24: {"lizard": "liz", "goldie": "gol"}, 25: {"goldie": "gol"},
        26: {"lizard": "liz", "goldie": "gol"}, 27: {"goldie": "gol"}, 31: {"lizard": "liz"}, 32: {"lizard": "liz"}}
for _sid, _lf in LIFE.items():
    if _sid in SPEC: SPEC[_sid]["life"] = _lf

# ====================================================================== END OF SHOTS


# ====================================================================== preview
def _still(sid, frames):
    import timeline as T
    os.makedirs(WORK, exist_ok=True)
    tl = T.Timeline()
    for f in frames:
        st = tl.state(f)
        surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[sid](c, f, st)
        out = os.path.join(WORK, "s%s_%d.png" % (sid, f))
        surf.makeImageSnapshot().save(out); print(out)

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "still":
    _still(int(sys.argv[2]), [int(x) for x in sys.argv[3:]])

def _look(sid, names, out=None):
    """quick look without the cache: the states finished with the shot's grade (the first state is the reference), a strip at 360x640
    plus the band (red) and safe box (green) drawn on it; prints flat gate / blacks per state"""
    sys.path.insert(0, WORK); from gate import flat_gate, darks
    sp = SPEC[sid]; tiles = []; prm = None; bk = None
    sts = dict(sp["states"])
    for nm in names:
        del _KEYS[:]
        kw_ = dict(sts[nm]); kw_.pop("_sprites", None)
        layers, Lp, occl, planes, keep = sp["build"](**kw_)
        img, prm = B.finish(layers, Lp, prm, median=sp.get("median", 34.0), occl=occl, toe=sp.get("toe", (.16, 1.2, .03)),
                            keep=[(planes[t], k) for t, k in keep if t in planes])
        if bk is None: bk = B.black_level(img, sp.get("deep", .03))
        img = B.neutral_darks(B.apply_black(img, bk), sp.get("neutral", 1.0))
        if sp.get("post"): img = sp["post"](kw_, img, occl, planes)
        if sp.get("lift"): img = B.lift_rows(img, sp["lift"])
        u8 = (np.clip(img, 0, 1) * 255).astype(np.uint8)
        g, _ = flat_gate(u8); l05, c2, mean, dm = darks(u8)
        kp = keys_plane().a; band = int((kp[1290:1440] > .5).sum())
        print("s%s %s prm %s flat %.2f%% p0.5 %d ch2 %s d2mean %s mean %d keys-in-band %d" % (sid, nm, [round(float(v), 3) for v in prm], g, l05,
              [round(v) for v in c2], [round(v) for v in dm], mean, band))
        t = cv2.resize(u8, (360, 640), interpolation=cv2.INTER_AREA)
        cv2.rectangle(t, (0, int(1290 / 3)), (359, int(1440 / 3)), (255, 0, 0), 1); cv2.rectangle(t, (20, 70), (320, 533), (0, 255, 0), 1)
        tiles.append(t)
        if nm == names[0]: cv2.imwrite(os.path.join(WORK, "look_%s_full.png" % sid), u8[..., ::-1])
    out = out or os.path.join(WORK, "look_%s.png" % sid)
    cv2.imwrite(out, np.hstack(tiles)[..., ::-1]); print(out)

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "look":
    sid = int(sys.argv[2]); names = sys.argv[3:] or [n for n, _ in SPEC[sid]["states"]]
    with fast_blur(): _look(sid, names)
