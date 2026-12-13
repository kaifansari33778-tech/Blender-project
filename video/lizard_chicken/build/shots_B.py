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
_KEYS = []
def key_disc(x, y, r): _KEYS.append(("disc", float(x), float(y), float(r)))
def key_box(x0, y0, x1, y1): _KEYS.append(("box", float(x0), float(y0), float(x1), float(y1)))

def keys_plane():
    q = Plane()
    for k in _KEYS:
        if k[0] == "disc": q.flat(ellipse(k[1], k[2], k[3], k[3]), "#ffffff")
        elif k[0] == "box": q.flat(box_(k[1], k[2], k[3], k[4]), "#ffffff")
    return q

def _with_keys(build):
    def wrapped(**kw):
        del _KEYS[:]
        layers, Lp, occl, planes, keep = build(**kw)
        planes = dict(planes); planes["keys"] = keys_plane()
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
    jobs = [(kw, {name: "full", "k_" + name: ("keys", None, ())}) for name, kw in sp["states"]]
    post = sp.get("post")
    S = B.bake("s%s" % sid, _with_keys(sp["build"]), jobs, median=sp.get("median", 34.0), fixed=sp.get("fixed"),
               toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", .03),
               deps=tuple(sp.get("deps", ())) + (sp["build"],) + ((post,) if post else ()),
               v=(sp.get("v", 1), shot_consts(sid), repr(sp.get("lift"))), neutral=sp.get("neutral", 1.0), post=post, lift=sp.get("lift"))
    _BAKED[sid] = S
    return S

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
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
