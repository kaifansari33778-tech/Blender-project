"""shots_B.py - Artist B: friends shots 5-6 (the bill, G2), 9-11 (the good days with Theo planted at the edge), 12-18 (the winter, played
quiet: the job, the box, the steps, the shelter, the ONE message), 19-23 (the neutral replies, icons only, and G4 the split) and 42 (the
birthday reverse).

Every drawing state of a shot is painted ONCE: B's sets from cast_B (QWorld layouts seen through the shot's lens: Shelter, Office,
OfficeDoor, Stairwell, GamerFlat, Mirror, Gym, Dance, Cafe, Bistro, MaxFlat, Steps) and the people and props from A's friends_cast (READ
ONLY), finished with the light pass and the shot's ONE fixed grade (+ toe, black level, neutral darks, keep_mix inside the figures), kept
in build/cache_B/ keyed on friends_cast.py + depthlight.py + cast_B.py + the shot's own functions + this module's constants. Per frame a
shot places the kept picture of the state that is ON (a LATCHED ladder: no dissolve between drawings, ever), inside the camera with a slow
drift, and draws live snow and blinks.

Timing: every gag / swap lands 0-3 f BEFORE the stressed vowel (VOWEL below). The beats' swap frame is used when it falls in that window,
otherwise the vowel rule overrides it (each override is listed in OVERRIDES at import).

Preview:  B_PREVIEW=1 python3 build/shots_B.py still <shot> [<global frame> ...]  -> build/work/B/s<shot>_<f>.png (no caption)"""
import sys, os, math, json, contextlib, re
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, ease, ease_out, ease_in, lerp, C3, Mask, box_, PAL
import friends_cast as FC
import shotutil as U

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
PREVIEW = bool(os.environ.get("B_PREVIEW"))

def cast_ready():
    """A's cast is used once CAST_READY; B_USECAST=1 tries A's work-in-progress figures in a preview (never in a render)"""
    return bool(getattr(FC, "CAST_READY", False)) or (PREVIEW and bool(os.environ.get("B_USECAST")))


# ====================================================================== beats: the frame ladder
_BEATS = {}
def _beats():
    pth = os.environ.get("FRIENDS_BEATS") or os.path.join(ROOT, "beats_full.json")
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
    """the Choreographer's swap list (work/choreo/swaps_full.txt): the authority for every latch frame (lead, 2026-12-11)"""
    import re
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

def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

def swap_frame(st, actor, target, default):
    """global frame where `target` comes on screen for an actor in the beats: a stepped key {'drawing': target}, or the .5 point of a
    drawing -> drawing_b = target blend ramp. Falls back to `default`."""
    lst = _swaplist().get((str(st.get("id")), actor, target))
    if lst is not None: return lst
    sh = _beats().get(str(st.get("id")))
    if not sh: return default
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
    return default

# the stressed vowel of each gag word (word onset + its onset consonants, words.json): a gag lands 0-3 f BEFORE it
VOWEL = {6: 563, 9: 859, 10: 931, 11: 996, 12: 1127, 13: 1228, 14: 1347, 15: 1379, 17: 1527, 18: 1594, 19: 1754, 20: 1801, 21: 1897,
         22: 1970, 23: 2063, 42: 4053}
OVERRIDES = []
def gag_frame(st, actor, target, sid=None):
    """the swap frame: the beats' if it lands 0-3 f before the vowel, else vowel - 1 (logged)"""
    sid = int(sid if sid is not None else st.get("id")); v = VOWEL[sid]
    f = swap_frame(st, actor, target, v - 1)
    if not (v - 3 <= f <= v):
        key = (sid, actor, target)
        if key not in [o[:3] for o in OVERRIDES]: OVERRIDES.append((sid, actor, target, f, v - 1))
        f = v - 1
    return f

def blink_frames(st, actor):
    sh = _beats().get(str(st.get("id")))
    out = []
    if not sh: return out
    for b in ((sh.get("actors") or {}).get(actor) or {}).get("blinks") or []:
        f0 = int(b.get("f", 0)); out += list(range(f0, f0 + int(b.get("frames", 3))))
    return out

def is_blink(st, actor, f, default=()):
    if act(st, actor).get("blink"): return True
    bf = blink_frames(st, actor)
    if not bf and not _beats().get(str(st.get("id"))):
        bf = [g for s0 in default for g in range(s0, s0 + 3)]
    return f in bf

_EASE = {"linear": lambda t: t, "in_out_cubic": lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2, "step": lambda t: 0.0 if t < 1 else 1.0}
def light_val(st, chan, f, default=0.0):
    sh = _beats().get(str(st.get("id"))) or {}
    ks = [k for k in sh.get("light") or [] if chan in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][chan])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[chan]) + (float(b[chan]) - float(a[chan])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][chan])


def chan(st, actor, name, f, default=0.0):
    """an eased layer channel of an actor's keys in the beats (e.g. max 'thumb.tap', bubble 'rise'), 0-1"""
    sh = _beats().get(str(st.get("id"))) or {}
    ks = [k for k in ((sh.get("actors") or {}).get(actor) or {}).get("keys") or [] if name in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][name])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[name]) + (float(b[name]) - float(a[name])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][name])

_EASE.update(out_cubic=lambda t: 1 - (1 - t) ** 3, in_cubic=lambda t: t ** 3)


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

def cam_scale_max(sid, st):
    """the largest scale the shot's camera reaches (push end) times the drift's over-scan: for the band test"""
    cm = (st.get("shot") or {}).get("camera") or {}
    return max(float(cm.get("zoom_from", 1.0)), float(cm.get("zoom_to", 1.0)))


# ====================================================================== the engine: states baked once, a ladder per frame
SPEC = {}
_KEYS = []; _NOLOG = [0]
def _log(kind, *g):
    if not _NOLOG[0]: _KEYS.append((kind,) + tuple(float(v) for v in g))

def _log_fig(an, hr_k=1.0):
    if not an: return
    hx, hy, r = an["head"]; _log("disc", hx, hy, r)
    for h_ in an.get("hands") or []: _log("disc", h_[0], h_[1], h_[2] * hr_k)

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

def shot_states(sid):
    sp = SPEC[sid]
    jobs = sp.get("jobs") or [(kw, {name: "full"}) for name, kw in sp["states"]]
    jobs = [(kw, dict(ex, **{"k_" + k_: ("keys", None, ()) for k_ in ex if not k_.startswith("k_")})) for kw, ex in jobs]
    tag = "" if getattr(FC, "CAST_READY", False) else ("wip" if cast_ready() else "pv")
    return B.bake("s%s%s" % (sid, tag), _with_keys(sp["build"]), jobs, median=sp.get("median", 34.0), fixed=sp.get("fixed"),
                  toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", .03), deps=tuple(sp.get("deps", ())) + (sp["build"],) + FIG_FNS + (field_paint, _mott, _post_bake, _apply_detail) + ((DETAIL[sid],) if sid in DETAIL else ()),
                  v=(sp.get("v", 1), shot_consts(sid), repr(FIELD_PAINT.get(sid))), neutral=sp.get("neutral", 1.0), deep_each=sp.get("deep_each", False))

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

_DARKPAINT = {}
def dark_paint(sid, k):
    """k: amplitude, or (k, y0, y1, k2): k2 more between y0 and y1 (soft edges), for one big dark field (16's shelter back panel)"""
    """a soft low-frequency paint variation (blobs of ~50-140 px, 0..k/255) screened over the picture, attached to it inside the
    camera: big near-black areas (night sky, black jeans, dark doorways) stop being one flat tone (flat gate < 4%), while the brights
    barely move (screen) and the inks rise by about k/2 only. Not grain: nothing finer than ~50 px, and it never changes per frame."""
    if sid not in _DARKPAINT:
        if isinstance(k, (tuple, list)):
            k0, y0, y1, k2 = k; yy = np.arange(H, dtype=np.float32)[:, None]
            kk = k0 + k2 * np.clip(np.minimum(yy - y0, y1 - yy) / 60.0 + .5, 0, 1)
        else: kk = float(k)
        rng = np.random.default_rng(abs(int(sid)) * 7 + 3); acc = np.zeros((H, W), np.float32)
        for sc, w_ in ((28, .45), (12, .35), (5, .2)):
            g = rng.random((H // sc + 2, W // sc + 2)).astype(np.float32)
            acc += w_ * cv2.resize(cv2.GaussianBlur(g, (0, 0), 1.0), (W, H), interpolation=cv2.INTER_CUBIC)
        acc = (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
        v = np.clip(acc * kk, 0, 255).astype(np.uint8)
        rgba = np.dstack([v, v, (np.clip(acc * kk * 1.15, 0, 255)).astype(np.uint8), np.full((H, W), 255, np.uint8)])
        _DARKPAINT[sid] = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType)
    return _DARKPAINT[sid]

def _levels_paint(off):
    """per-channel black point (0-255 offsets): out = in * (1 + o) - o, whites kept"""
    o = [x / 255.0 for x in off]
    m = [1 + o[0], 0, 0, 0, -o[0], 0, 1 + o[1], 0, 0, -o[1], 0, 0, 1 + o[2], 0, -o[2], 0, 0, 0, 1, 0]
    return skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    if sp.get("cam_lock"): st = dict(st, camera=dict(scale=float(sp["cam_lock"]), cx=540, cy=960))
    lv = sp.get("levels")
    if callable(lv): lv = lv(st, f)
    if lv and max(lv) > 0: c.saveLayer(None, _levels_paint(lv))
    else: lv = None
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: put_any(c, S, name)
        if sp.get("live"): sp["live"](c, f, st)
        if sp.get("bottom_shade"):    # (y0, k): a multiply ramp from y0 to the frame bottom (down to 1-k): no flat tone in a low body
            y0, k = sp["bottom_shade"]; g = int(255 * (1 - k))
            sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, H)], [skia.Color(255, 255, 255), skia.Color(g, g, min(255, g + 12))])
            c.drawRect(skia.Rect(-200, y0, W + 200, H + 200), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kMultiply))
        if sp.get("dark_paint"): c.drawImage(dark_paint(sid, sp["dark_paint"]), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kScreen))
    if sp.get("screen"): sp["screen"](c, f, st)
    if lv: c.restore()

def put_any(c, S, name):
    """a state name, or (a, b, u): a light change between two baked lightings of the SAME drawing (never two drawings)"""
    if isinstance(name, tuple):
        a, b, u = name
        B.put(c, S[a])
        if u > .002: B.put(c, S[b], alpha=float(min(1.0, u)))
    else: B.put(c, S[name])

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

def seq(c, S, steps, f):
    """a latched ladder of drawings: steps [(from frame, state)], the last whose frame <= f is drawn (never a dissolve)"""
    cur = steps[0][1]
    for f0, nm in steps:
        if f >= f0: cur = nm
    B.put(c, S[cur]); return cur


# ====================================================================== people: A's cast only (stand-ins only in a preview before CAST_READY)
_STATE = {}
def shot_state(sid):
    if not _STATE:
        d = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
        for s_ in d["shots"]: _STATE[str(s_.get("id"))] = s_.get("state") or {}
    return _STATE.get(str(sid), {})

def _need(name):
    if not PREVIEW: raise RuntimeError("friends_cast.%s: Artist A's cast is not ready (CAST_READY = False)" % name)

def _standin(p, hx, hy, r, L, col="#e0614f", bottom=6.5):
    form(p, ellipse(hx, hy + r * (1 + bottom / 2), r * 1.3, r * bottom / 2 + r * .3), col, light=L, ink=10, R=r)
    form(p, ellipse(hx, hy, r, r), "#f6f1ea", light=L, ink=10, R=r)
    for sx in (-.34, .34): p.flat(ellipse(hx + sx * r, hy - r * .02, r * .08, r * .13), "#1a1014")
    return dict(head=(hx, hy, r), hands=[], mask=p.a.copy())

def MAXF(p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    """Max from A's cast with the shot's continuity look (shot list state.look), never improvised"""
    kw.setdefault("look", shot_state(sid).get("look", "warm"))
    if cast_ready(): an = FC.max_hero(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else: _need("max_hero"); an = _standin(p, hx, hy, r, L, PAL["max_coral"], kw.get("bottom") or 6.5)
    _log_fig(an); return an

def THEOF(p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    if cast_ready(): an = FC.theo(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else: _need("theo"); an = _standin(p, hx, hy, r, L, PAL["theo_green"], kw.get("bottom") or 6.5)
    _log_fig(an); return an

def SIXF(kind, p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    if cast_ready(): an = FC.friend(kind, p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else:
        _need("friend"); col = dict(gym="#9a9ca0", selfie="#c4b0de", suit="#26324e", boba="#d8c8a8", gamer="#6a4aa0", beats="#c8ccd4")[kind]
        an = _standin(p, hx, hy, r, L, col, kw.get("bottom") or 6.5)
    _log_fig(an); return an

FIG_FNS = (MAXF, THEOF, SIXF, _standin)

def spec(**kw): return FC.HSPEC(**kw)

def lap(p, hx, hy, r, yaw, L, rd, col=None, knee_y=4.75, foot_y=6.6, spread=.62, hip_y=3.55, shoes=True, feet_k=1.0, ink=13):
    """a seated lap seen from the front and a little above (my own drawing, the knees toward the lens): two fat foreshortened thighs
    from under the jacket hem to round knees, short shins down to the trainers. Drawn BEFORE the torso (max_hero back_fn)."""
    col = col or PAL["max_jeans"]; sh = mix(col, "#0c0a14", .45)
    s = math.sin(math.radians(yaw)); out = []
    for k_ in (-1, 1):
        x0 = hx + k_ * r * .45 - s * r * .2; kx = hx + k_ * r * spread + s * r * .25; ky = hy + r * knee_y
        th = D.path_union(D.taper_poly([(x0, hy + r * hip_y), (kx, ky - r * .2)], r * 1.05, r * 1.0, taper=(0, 0)), ellipse(kx, ky - r * .12, r * .52, r * .46))
        m = form(p, th, col, light=L, shade=sh, core=.1, grad=.8, rim=FC.RIM, rim_dir=rd, rim_px=6, ink=ink, R=r * .45, bounce="#8a96b0", bounce_k=.25)
        p.add(ellipse(kx - r * .1, ky - r * .25, r * .28, r * .18), "#ffffff", alpha=.14, blur=r * .1, clip=m.full())
        fy = hy + r * foot_y
        sn = D.taper_poly([(kx, ky + r * .1), (kx + k_ * r * .05, fy - r * .3)], r * .78, r * .62, taper=(0, 0))
        form(p, sn, mix(col, "#05040a", .2), light=L, shade=sh, core=.1, grad=.6, rim=FC.RIM, rim_dir=rd, rim_px=4, ink=ink, R=r * .3)
        if shoes: FC.shoe(p, kx + k_ * r * .05, fy, r * .95 * feet_k, kind="trainer", L=L, rd=rd, ink=ink, front=True)
        out.append((kx, ky))
    return out

def LENS(S, head, d):
    return S.frame(head, d.get("xy", (540, 700)), d.get("r", 140), d.get("yaw", 0.0), d.get("pitch", 0.0), d.get("f", 1300.0), roll=d.get("roll", 0.0))

def contact_from(back, a, dy=14, sx=1.0, blur=10, k=.7, col=(.2, .2, .26), y_min=None):
    """a contact shadow from the figure's own alpha: a tight dark core and a wide soft pool, shifted down"""
    a = np.clip(a, 0, 1).astype(np.float32)
    if y_min is not None: a = a * (np.arange(H)[:, None] >= y_min)
    M = np.float32([[sx, 0, (1 - sx) * W / 2], [0, 1, dy]])
    sh = cv2.warpAffine(a, M, (W, H))
    core = cv2.GaussianBlur(sh, (0, 0), blur * .35); pool = cv2.GaussianBlur(sh, (0, 0), blur * 2.5)
    m = np.clip(core * .7 + pool * .6, 0, 1) * k
    back.rgb[:] = back.rgb * (1 - m[..., None] + m[..., None] * np.float32(col))

def finish_planes(back, figs, Lp, front=None, back_blur=0.0, keep_k=.8, front_blur=6.0):
    """layers + occluder + keep list for B.bake builders"""
    layers = [(back, dict(blur=back_blur))] + [(q, {}) for q in figs] + ([(front, dict(blur=front_blur))] if front is not None else [])
    occl = np.zeros((H, W), np.float32)
    for q in figs: occl = np.maximum(occl, q.a)
    planes = dict(back=back, **{"fig%d" % i: q for i, q in enumerate(figs)})
    if front is not None: planes["front"] = front
    # the keep list restores each figure's own colours: each one only where no later figure or the front layer covers it
    # (a keep on the full alpha painted a covered figure back through the one in front of it: Theo through Max, shot 9)
    keep = []
    cover = np.zeros((H, W), np.float32) if front is None else np.clip(front.a, 0, 1).astype(np.float32).copy()
    for i in range(len(figs) - 1, -1, -1):
        q = figs[i]; vis = 1 - cover
        kq = Plane(); kq.rgb = q.rgb * vis[..., None]; kq.a = q.a * vis
        planes["keep%d" % i] = kq; keep.append(("keep%d" % i, keep_k))
        cover = np.maximum(cover, np.clip(q.a, 0, 1))
    return layers, Lp, occl, planes, keep

_SETMEMO = {}
def set_render(S, cam_, tod, focus=None, k=1.0, **opt):
    """render a cast_B set through a lens -> back Plane (depth of field on), front Plane, Lp, the result dict (memoised per process:
    the states of a shot share one set render; copies are handed out)"""
    import copy
    key = (type(S).__name__, repr(np.round(np.asarray(cam_.e), 5)), repr(np.round(np.asarray(cam_.fwd), 5)), float(cam_.f),
           float(cam_.cx), float(cam_.cy), tod, repr(sorted(opt.items())))
    if key not in _SETMEMO:
        if len(_SETMEMO) > 6: _SETMEMO.clear()
        _SETMEMO[key] = S.render(cam_, tod, **opt)
    r0 = _SETMEMO[key]
    r = dict(r0); r["back"] = copy.deepcopy(r0["back"]); r["front"] = copy.deepcopy(r0["front"]); r["Lp"] = copy.deepcopy(r0["Lp"])
    back = r["back"]
    if focus: B.dof(back, r["zbuf"], focus, k=k)
    return back, r["front"], r["Lp"], r



# ============================================================================================================================
# 16 SHELTER_HIGH: high through falling snow past the shelter roof's front edge: Max alone on the bench, hood up, the phone in both
# hands, its cold glow the only light on his face; the duffel beside him; the street empty
# ============================================================================================================================
SH = B.Shelter()
S16_HEAD = (-.42, 1.03, 2.74)
S16_LENS = dict(xy=(520, 690), r=150, yaw=14, pitch=-30, f=2000.0)
S16_L = (.25, -.35, .9); S16_RD = (.5, -1, 0)
def phone_glow_face(fig, hx, hy, r, k=.42, below=True):
    """the phone's cold glow on a face from below: a cool add on the lower half of the head, inside the figure"""
    m = Plane(); m.flat(ellipse(hx, hy, r * .98, r * .98), "#ffffff")
    fig.add(ellipse(hx, hy + r * .75, r * 1.0, r * .75), PAL["phone_glow"], alpha=k, blur=r * .3, clip=m.a * fig.a)

def bench_phone_arms(hx, hy, r, yaw, glow=1.0, face="down", tap=False):
    """both ball hands at chest height round the phone (from the front we see its back); tap: the near hand's ball lifts and pokes"""
    s = 1 if yaw >= 0 else -1
    px, py = hx + s * r * .05, hy + r * 2.45
    ph = lambda p, h: FC.phone(p, px, py, r * .42, ang=-8 * s, L=S16_L, rd=S16_RD, face=face, glow=glow)
    near = dict(sh="near", hand=(px + s * r * .42, py + r * .18 - (r * .25 if tap else 0)), hr=r * .3, bend=.3 * s, hand_under=None)
    far = dict(sh="far", hand=(px - s * r * .4, py + r * .22), hr=r * .3, bend=-.3 * s, hold=ph)
    return [far, near], (px, py)

def _s16_build(blink=None):
    lens = LENS(SH, S16_HEAD, S16_LENS)
    hx, hy = S16_LENS["xy"]; r = S16_LENS["r"]
    pw = lens.e + (np.array(S16_HEAD) - lens.e) * 1.0 + np.array([0, -.3, -.12])
    back, front, Lp, res = set_render(SH, lens, "night", focus=lens.depth(S16_HEAD), k=.8, extra_lights=[((-.42, .95, 2.55), PAL["phone_glow"], .9, .3)])
    fig = Plane(); fig.ink_k = 1.1
    # the duffel on the bench beside him (his right, screen right), then Max
    dx, dy = SH.pt(lens, (.25, .62, 2.74)); ds = lens.rad((.25, .62, 2.74), .2)
    FC.duffel(fig, dx, dy, ds, L=S16_L, rd=S16_RD)
    arms, (px, py) = bench_phone_arms(hx, hy, r, 14)
    sp = spec(eyes="closed" if blink else "half", look=(0, .7), mouth="flat", brows="sad", lid=.45)
    an = MAXF(fig, hx, hy, r, 14, -12, sp, S16_L, S16_RD, 16, hood=True, arms=arms, bottom=4.3, snow=.5)
    lap(fig, hx, hy, r, 14, S16_L, S16_RD, hip_y=3.55, knee_y=4.55, spread=.68, foot_y=6.1)
    phone_glow_face(fig, hx, hy, r)
    Lp["glow"].append((px, py - r * .2, r * 1.2, (.66, .78, 1.0), .35))
    _log("box", px - r * .3, py - r * .5, px + r * .3, py + r * .5)
    return finish_planes(back, [fig], Lp, front)

SNOW16 = None
def _s16_live(c, f, st):
    global SNOW16
    if SNOW16 is None: SNOW16 = B.snow_items("s16", alpha=.9)
    B.draw_snow(c, SNOW16, f, speed=(1.6, 2.6, 4.0), alpha=(.55, .7, .5))

def blink_pick(actor, base="a"):
    """state name: base, or base + '_k' on the beats' blink frames"""
    def pick(st, f):
        return base + ("_k" if is_blink(st, actor, f) else "")
    return pick

register(16, _s16_build, [("a", {}), ("a_k", dict(blink=True))], pick=blink_pick("max"), live=_s16_live, median=26, drift=(0.0, .25))


# ============================================================================================================================
# 17 PHONE_OTS: past Max's near shoulder: his cheek, eye and hood edge big at the near left, turned to the phone; the phone in his
# ball hand big at the right, its blank cold glow; one tap of the other ball on 'group' (an eased channel), the screen pulses
# (A's heads do not turn past 3/4, so the 'over the shoulder' is a near profile: the face stays in the shot)
# ============================================================================================================================
S17_HEAD = (150, 640, 250); S17_PH = (735, 890, 250)
S17_L = (.7, .25, .65); S17_RD = (-.8, -.6, 0)
def _s17_build(blink=None, tap=False, only=None):
    lens = SH.cam("PHONE_OTS")
    back, front, Lp, res = set_render(SH, lens, "night", focus=lens.depth((-.6, .98, 2.2)) * 3.0, k=1.6, lamp=.7)
    back.multiply(box_(0, 0, W, H), (.62, .66, .78))
    hx, hy, r = S17_HEAD; px, py, pw = S17_PH
    fig = Plane(); fig.ink_k = 1.1; tapl = Plane()
    ph = lambda p_, h_: FC.phone(p_, px, py, pw, ang=-6, L=S17_L, rd=S17_RD, face="up", glow=1.0)
    hold = dict(sh="near", hand=(px + pw * .05, py + pw * .95), hr=r * .34, bend=-.25, hold=ph)
    sp = spec(eyes="closed" if blink else "half", look=(.8, .5), mouth="flat", brows="sad", lid=.45)
    an = MAXF(fig, hx, hy, r, 62, -4, sp, S17_L, S17_RD, 17, hood=True, arms=[hold], bottom=4.5)
    phone_glow_face(fig, hx, hy, r, k=.5)
    fig.add(ellipse(hx + r * .55, hy + r * .2, r * .7, r * .9), PAL["phone_glow"], alpha=.35, blur=r * .3, clip=fig.a)
    # the tapping ball (the far hand) over the screen's lower half; tap=True draws it pressed in
    tx, ty = px - pw * .2 + (pw * .06 if tap else 0), py + pw * .3 - (pw * .12 if tap else 0)
    form(tapl, ellipse(tx, ty, r * .3, r * .3), "#f6f1ea", light=S17_L, ink=11, R=r * .3, rim=FC.RIM, rim_dir=S17_RD, rim_px=5)
    _log("disc", tx, ty, r * .3); _log("box", px - pw * .5, py - pw, px + pw * .5, py + pw)
    Lp["glow"].append((px, py, pw * 1.4, (.66, .78, 1.0), .5))
    if only == "notap": tapl = Plane()
    return finish_planes(back, [fig, tapl], Lp, front)

def _s17_pick(st, f):
    tap = chan(st, "max", "thumb.tap", f) >= .5
    return ("t" if tap else "a") + ("_k" if is_blink(st, "max", f) else "")

def _s17_screen(c, f, st): pass

def _s17_live(c, f, st):
    pu = chan(st, "phone", "pulse", f)
    if pu > .01:
        px, py, pw = S17_PH
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.8, .9, 1.0, .22 * pu), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))
        c.drawRoundRect(skia.Rect(px - pw * .45, py - pw * .9, px + pw * .45, py + pw * .9), 30, 30, pt)
    B.draw_snow(c, SNOW16 or _snow16(), f, speed=(1.4, 2.2, 3.4), alpha=(.25, .35, .3))

def _snow16():
    global SNOW16
    SNOW16 = SNOW16 or B.snow_items("s16", alpha=.9); return SNOW16

register(17, _s17_build, [("a", {}), ("a_k", dict(blink=True)), ("t", dict(tap=True)), ("t_k", dict(tap=True, blink=True))], pick=_s17_pick,
         live=_s17_live, median=24, drift=(-.35, 0.0))


# ============================================================================================================================
# 18 FACE_GLOW: Max's face close, three-quarter front-left, hood up, eyes down, lids heavy, lit ONLY by the phone from below; the
# night black-blue with soft flakes; the phone's top edge low right; ONE plain bubble "I'm not okay" eases up from the phone to rest at
# (680, 560). The camera does not move. The band 1290-1440 holds the dark night and his dark jacket (red OKAY 1609-1674).
# ============================================================================================================================
S18_HEAD = (380, 760, 228); S18_PH = (790, 1050, 130); S18_BUB = (782, 838, 350)   # face close (lead): r 228; the bubble rests by the phone
S18_L = (.2, .85, .5); S18_RD = (.6, .8, 0)
def _s18_build(blink=None, part="all"):
    lens = SH.cam("FACE_GLOW")
    back, front, Lp, res = set_render(SH, lens, "night", focus=.4, k=2.2, lamp=0.0)
    back.multiply(box_(0, 0, W, H), (.34, .37, .48))
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    back.rgb[:] = back.rgb * (1 - .35 * np.clip((yy - .55) * 2.5, 0, 1))[..., None]
    hx, hy, r = S18_HEAD; px, py, pw = S18_PH
    fig = Plane(); fig.ink_k = 1.0
    sp = spec(eyes="half", look=(.35, .9), mouth="flat", brows="sad", lid=.93 if blink else .55)
    arm = dict(sh="near", hand=(px - pw * .1, py + pw * .42), hr=r * .3, bend=-.2, hold=lambda p_, h_: FC.phone(p_, px, py, pw, ang=-10, L=S18_L, rd=S18_RD, face="up", glow=1.0))
    an = MAXF(fig, hx, hy, r, 24, -6, sp, S18_L, S18_RD, 18, hood=True, arms=[arm], bottom=9.0)
    phone_glow_face(fig, hx, hy, r, k=.55)
    # everything above the face's middle falls into the dark (lit only from below)
    up = np.clip((hy + r * .1 - np.arange(H, dtype=np.float32)[:, None]) / (r * 1.6), 0, 1) * np.ones((1, W), np.float32)
    fig.rgb[:] = fig.rgb * (1 - .55 * up[..., None])
    # lit ONLY by the phone (lead): the face and hood darken with distance from the phone (low right), cool in the far side
    xx_ = np.arange(W, dtype=np.float32)[None, :]; yy0 = np.arange(H, dtype=np.float32)[:, None]
    dph = np.sqrt((xx_ - px) ** 2 + (yy0 - (py - pw)) ** 2) / (r * 3.0)
    ks = (.5 * np.clip(dph - .45, 0, 1))[..., None] * (yy0 < 1020)[..., None]
    fig.rgb[:] = fig.rgb * (1 - ks) + fig.a[..., None] * ks * np.float32([.05, .07, .13])
    # and the jacket falls off into the night away from the phone: dark under y 1200 (the band under the red OKAY stays < 40)
    yy_ = np.arange(H, dtype=np.float32)[:, None]
    dn = np.clip((yy_ - 1020) / 260.0, 0, 1) * np.ones((1, W), np.float32)
    ph_ = np.exp(-(((np.arange(W, dtype=np.float32)[None, :] - px) / 260.0) ** 2 + ((yy_ - py) / 220.0) ** 2))
    ph_ = ph_ * np.clip((1250 - yy_) / 80.0, 0, 1)      # the phone's warmth on the jacket stops above the band (the red OKAY field)
    kd = (.96 * dn * (1 - .45 * ph_))[..., None]
    fig.rgb[:] = fig.rgb * (1 - kd) + fig.a[..., None] * kd * np.float32([.035, .045, .08]) * 1.6
    Lp["glow"].append((px, py - pw * .6, pw * 1.6, (.62, .76, 1.0), .55))
    _log("box", px - pw * .5, py - pw, px + pw * .5, py + pw)
    bub = Plane()
    if part != "nobub": del _KEYS[:]
    bx, by, bw = S18_BUB
    FC.bubble(bub, bx, by, bw, L=(.1, .6, .8), rd=S18_RD, kind="plain", tail=-1)
    _log("box", bx - bw / 2, by - bw * .2, bx + bw / 2, by + bw * .2)
    if part == "nobub": bub = Plane()
    return finish_planes(back, [fig, bub], Lp, front)

def _s18_draw(c, f, st, S, name):
    B.put(c, S[name])
    fs = swap_frame(st, "bubble", "shown", 1608)
    if True:
        if f >= fs:
            u = chan(st, "bubble", "rise", f - (fs - 1607), 1.0)     # the rise runs from the swap (lead: shown 1608, rests 1620)
            # it eases up from behind the phone (clipped above the phone's top edge) to rest
            dy = (1 - u) * (S18_PH[1] - S18_PH[2] - S18_BUB[1])
            c.save(); c.clipRect(skia.Rect(0, 0, W, S18_PH[1] - S18_PH[2] + 4))
            B.put(c, S["bub"], dy=dy); c.restore()

def _s18_pick(st, f): return "a" + ("_k" if is_blink(st, "max", f) else "")

def _s18_live(c, f, st):
    B.draw_snow(c, _snow16(), f, speed=(.9, 1.5, 2.4), alpha=(.18, .25, .2))

register(18, _s18_build, None, pick=_s18_pick, draw=_s18_draw, live=_s18_live, median=16, drift=(0.0, 0.0), toe=(.2, 1.3, .03),
         jobs=[(dict(part="nobub"), {"a": "full"}), (dict(part="nobub", blink=True), {"a_k": "full"}),
               (dict(), {"bub": ("fig1", None, ())})])

# ============================================================================================================================
# shared: the Bistro and helpers for crowds
# ============================================================================================================================
BI = B.Bistro()
def CU(hy, r, extra=0.0): return U.chest_up(hy, r) + extra
LAUGH = dict(eyes="happy", mouth="laugh", brows="up")
def six_at(fig, S, lens, kind, P, yaw, L, rd, sid, sp=None, dy=0, **kw):
    x, y, r = S.head_at(lens, P)
    an = SIXF(kind, fig, x, y + dy, r, yaw, kw.pop("pitch", -4), sp or spec(**LAUGH), L, rd, sid, bottom=CU(y + dy, r), **kw)
    return an

# ============================================================================================================================
# 5 BOOTH_EYE: across the candle at seated eye height: Max big in the middle of the booth mid-story, arms wide, laughing; three of the
# six overlapping on each side, laughing; the table and candle in front (the front layer)
# ============================================================================================================================
S5_HEAD = (0.0, 1.03, 2.55); S5_LENS = dict(xy=(540, 760), r=150, yaw=0, pitch=-6, f=1300.0)
S5_L = (-.25, -.45, .85); S5_RD = (.8, -.5, 0)
# lead: the table at most the bottom quarter (a lower table pulled toward the lens: far edge y ~1468), the heroes chest-up, all six faces
# in the frame (the outer two cut by the edges). The six are placed in screen space in two overlapping rows: back row first.
S5_TABLE = dict(table_y=.5, table_z=(1.7, 2.15))
S5_SIX = (("gym", (70, 600, 112), 24), ("suit", (290, 545, 104), 16), ("boba", (790, 545, 104), -16), ("beats", (1010, 600, 112), -24),
          ("selfie", (185, 725, 128), 20), ("gamer", (895, 725, 128), -20))
def _s5_build(blink=None):
    lens = LENS(BI, S5_HEAD, S5_LENS)
    back, front, Lp, res = set_render(BI, lens, "warm", focus=lens.depth(S5_HEAD), k=.9, table_tag="front", **S5_TABLE)
    fig = Plane(); fig.ink_k = 1.05
    for kind, (x, y, r), yaw in S5_SIX:
        cup = dict(gym="shaker", boba="boba").get(kind, "mug")     # Critic v1: no floating hands: each holds a drink
        SIXF(kind, fig, x, y, r, yaw, -4, spec(**LAUGH), S5_L, S5_RD, 5, pose="hold", bottom=CU(y, r),
             holds=(FC.prop_hold(cup, 0, -r * .35, r * (.75 if cup == "shaker" else .6)), None))
    hx, hy = S5_LENS["xy"]; r = S5_LENS["r"]
    sp = spec(eyes="closed" if blink else "happy", mouth="talk", brows="up", look=(.2, 0))
    MAXF(fig, hx, hy, r, -12, -2, sp, S5_L, S5_RD, 5, pose="wide", bottom=CU(hy, r))
    x, y = lens.pt(BI.candle_at(**S5_TABLE)); Lp["glow"].append((x, y, 220, (1.0, .8, .5), .45))
    return finish_planes(back, [fig], Lp, front)

register(5, _s5_build, [("a", {}), ("a_k", dict(blink=True))], pick=blink_pick("max"), median=40, drift=(.25, 0.0))


# ============================================================================================================================
# 6 TABLE_HIGH (G2, the bill): from the waiter's side and above: the six round Max in the booth laughing, Max chest-up beaming with his
# blank card already up; the waiter's dark sleeve brings the bill folder down from the top edge ('always'), it drops and LANDS on 562
# and on that same frame all six snap into their dodges (GYM drinks eyes on the ceiling, SELFIE turns for a food selfie, SUIT a hand
# to his earbud, BOBA slurps eyes shut, GAMER bends over her console, BEATS pulls her headphones on). Max keeps beaming.
# ============================================================================================================================
S6_HEAD = (0.0, 1.03, 2.55); S6_LENS = dict(xy=(540, 700), r=145, yaw=0, pitch=-18, f=1250.0)
S6_L = (-.2, -.6, .75); S6_RD = (.8, -.5, 0)
# lead: the table at most the bottom quarter (far edge y ~1464), the heroes chest-up, all six faces in, all six dodge on 562
S6_TABLE = dict(table_y=.45, table_z=(1.65, 2.1))
S6_SIX = (("gym", (75, 575, 106), 24), ("suit", (295, 520, 100), 14), ("boba", (785, 520, 100), -14), ("beats", (1005, 575, 106), -24),
          ("selfie", (180, 715, 124), 20), ("gamer", (900, 715, 124), -20))
S6_FOLD = (-.24, .46, 1.95)     # the folder lands on the table below the band (its top at y ~1500)
def _s6_dodge(kind, fig, x, y, r, yaw, sid):
    L, rd = S6_L, S6_RD; cu = CU(y, r)
    if kind == "gym":
        return SIXF(kind, fig, x, y, r, yaw, -18, spec(eyes="open", look=(0, -1), mouth="o", brows="raised"), L, rd, sid, pose="mug",
                    holds=(FC.prop_hold("shaker", 0, -r * .5, r * .9), None), bottom=cu)
    if kind == "selfie":
        return SIXF(kind, fig, x, y, r, -60, 0, spec(eyes="open", mouth="smirk", look=(-.6, -.2)), L, rd, sid, pose="phone",
                    holds=(FC.prop_hold("ringlight_phone", 0, -r * .3, r * .55), None), bottom=cu)
    if kind == "suit":
        return SIXF(kind, fig, x, y - r * .45, r, yaw + 30, -4, spec(eyes="open", look=(.8, 0), mouth="talk", brows="raised"), L, rd, sid, pose="phone_ear",
                    bottom=CU(y - r * .45, r))
    if kind == "boba":
        return SIXF(kind, fig, x, y, r, yaw, -6, spec(eyes="closed", mouth="o", brows="calm"), L, rd, sid, pose="mug",
                    holds=(FC.prop_hold("boba", 0, -r * .4, r * .7), None), bottom=cu)
    if kind == "gamer":
        return SIXF(kind, fig, x, y + r * .25, r, yaw, -28, spec(eyes="open", look=(0, 1), mouth="flat", brows="angry"), L, rd, sid, pose="hold",
                    holds=(FC.prop_hold("console", 0, 0, r * .9), None), bottom=cu, hunch=.6)
    if kind == "beats":
        s = 1 if yaw >= 0 else -1
        arms = [dict(sh="near", hand=(x + s * r * 1.05, y - r * .1), hr=r * .3, bend=.4 * s, front=False),
                dict(sh="far", hand=(x - s * r * 1.05, y - r * .1), hr=r * .3, bend=-.4 * s, front=False)]
        return SIXF(kind, fig, x, y, r, yaw, -4, spec(eyes="closed", mouth="hum", brows="calm"), L, rd, sid, arms=arms, phones_on=True, bottom=cu)

def _s6_build(blink=None, dodge=False, folder="none"):
    lens = LENS(BI, S6_HEAD, S6_LENS)
    back, front, Lp, res = set_render(BI, lens, "warm", focus=lens.depth(S6_HEAD), k=.8, table_tag="front", **S6_TABLE)
    fig = Plane(); fig.ink_k = 1.05
    for kind, (x, y, r), yaw in S6_SIX:
        if dodge: _s6_dodge(kind, fig, x, y, r, yaw, 6)
        else: SIXF(kind, fig, x, y, r, yaw, -10, spec(**LAUGH), S6_L, S6_RD, 6, pose="hold", bottom=CU(y, r))
    hx, hy = S6_LENS["xy"]; r = S6_LENS["r"]
    sp = spec(eyes="closed" if blink else "happy", mouth="smile", brows="up")
    card = FC.prop_hold("blank_card", 0, -r * .35, r * .8)
    arms = [dict(sh="near", hand=(hx + r * 1.15, hy + r * .55), hr=r * .3, bend=-.2, front=True, hold=card),
            dict(sh="far", hand=(hx - r * 1.1, hy + r * 2.95), hr=r * .3, bend=.1, front=False)]
    MAXF(fig, hx, hy, r, 8, -14, sp, S6_L, S6_RD, 6, arms=arms, bottom=CU(hy, r))
    fp = Plane()
    fx, fy = lens.pt(S6_FOLD); fs = lens.rad(S6_FOLD, .16) * 1.2
    if folder == "landed":
        FC.bill_folder(front, fx, fy, fs, ang=-6, L=S6_L, rd=S6_RD)
    elif folder == "hand":     # the waiter's dark sleeve (a sprite job: only its own keys)
        del _KEYS[:]     # the folder rides in from the top edge in his ball hand (moved per frame)
        hx2, hy2 = fx + fs * .2, fy - fs * .1
        # Critic v1: a proper black sleeve with a white cuff and the waiter's ball hand gripping the bill folder's near edge; the sprite is
        # cut with NO front layer over it (the table front was baked into it and slid with it: a block with stepped planks)
        FC.bill_folder(fp, fx, fy, fs, ang=-6, L=S6_L, rd=S6_RD)
        hx2, hy2 = fx + fs * .5, fy + fs * .05
        FC.sleeve(fp, (fx + 1250, fy - 200), (hx2 + fs * .28, hy2 - fs * .06), S6_L, S6_RD, fs * .2, w=fs * .3, bend=0.04, col="#24242c", shade="#121218")
        cuff = (hx2 + fs * .3, hy2 - fs * .05)
        form(fp, ellipse(cuff[0], cuff[1], fs * .1, fs * .16, rot=-20), "#f2efe8", light=S6_L, ink=9, R=fs * .12)
        form(fp, ellipse(hx2, hy2, fs * .17, fs * .17), "#f6f1ea", light=S6_L, ink=11, R=fs * .17, rim=FC.RIM, rim_dir=S6_RD, rim_px=4)
        fp.stroke([(hx2 - fs * .12, hy2 - fs * .02), (hx2 - fs * .2, hy2 + fs * .02)], fs * .05, fs * .03)    # the thumb over the folder
    _log("box", fx - fs * .6, fy - fs * .5, fx + fs * .6, fy + fs * .5)
    x, y = lens.pt(BI.candle_at(**S6_TABLE)); Lp["glow"].append((x, y, 200, (1.0, .8, .5), .4))
    return finish_planes(back, [fig, fp], Lp, None if folder == "hand" else front)

S6_UP = -520    # the folder sprite's start offset (above the top edge) and its hover before the drop
def _s6_draw(c, f, st, S, name):
    put_any(c, S, name)
    fl = swap_frame(st, "folder", "landed", 562)
    if f < fl:
        lo = chan(st, "folder", "lower", f); dr = chan(st, "folder", "drop", f)
        # the waiter's arm slides the folder in from the right edge at table height, lifts it a touch and drops it on 562 (lead: the six
        # must read, and the folder never crosses the caption band: a sleeve from the top crossed their faces and the band)
        dx = 760 * (1 - lo); dy = -36 * (1 - dr) * (1 if lo >= 1 else 0)
        if lo > 0: B.put(c, S["hand"], dx=dx, dy=dy)

def _s6_pick(st, f):
    d = f >= swap_frame(st, "six", "dodge_all", 562)
    return ("b" if d else "a") + ("_k" if is_blink(st, "max", f) else "")

register(6, _s6_build, None, pick=_s6_pick, draw=_s6_draw, median=38, drift=(0.0, -.3),
         jobs=[(dict(), {"a": "full"}), (dict(blink=True), {"a_k": "full"}), (dict(dodge=True, folder="landed"), {"b": "full"}),
               (dict(dodge=True, folder="landed", blink=True), {"b_k": "full"}), (dict(folder="hand"), {"hand": ("fig1", None, ())})])

# ============================================================================================================================
# 9 CAKE_SIDE: the bistro's birthday corner at eye level: SELFIE big at the left, both ball hands on her cheeks, gasping; Theo small at
# the back by the booth with a stack of paper plates and the cake knife (planted at the edge); on 'birthday' Max latches on off the
# right edge with the lit cake and carries it in (the 'enter' channel) to SELFIE; the candle glow rises on the faces as he arrives
# ============================================================================================================================
S9_HEAD = (-.32, 1.42, 1.9); S9_LENS = dict(xy=(330, 760), r=150, yaw=8, pitch=-4, f=1300.0)
S9_L = (.5, -.35, .8); S9_RD = (-.8, -.5, 0)
S9_MAX = (740, 700, 160); S9_THEO_XY = (95, 600, 82)
def plates_knife(p, x, y, s, L, rd):
    for i in range(6):
        form(p, ellipse(x, y - i * s * .05, s * .5, s * .16), PAL["plate"], light=L, ink=5, R=s * .2, rim=FC.RIM, rim_dir=rd, rim_px=2)
    form(p, poly([(x + s * .3, y - s * .5), (x + s * .38, y - s * 1.1), (x + s * .44, y - s * .5)]), "#c8ccd4", light=L, ink=4, R=s * .1)

def _s9_build(candle=0.0, blink_theo=None, part="bg", blink=None):
    lens = LENS(BI, S9_HEAD, S9_LENS)
    back, front, Lp, res = set_render(BI, lens, "warm", focus=lens.depth(S9_HEAD), k=.9, table=False, candle=0.0)
    fig = Plane(); fig.ink_k = 1.05; mx = Plane()
    tx, ty, tr = S9_THEO_XY
    hold = lambda p_, h_: plates_knife(p_, h_[0], h_[1] - tr * .1, tr * 1.1, S9_L, S9_RD)
    THEOF(fig, tx, ty, tr, 18, -2, spec(eyes="closed" if blink_theo else "open", mouth="smile", brows="calm"), S9_L, S9_RD, 9,
          arms=[dict(sh="near", hand=(tx + tr * .5, ty + tr * 2.7), hr=tr * .3, bend=.2, front=True, hold=hold),
                dict(sh="far", hand=(tx - tr * .3, ty + tr * 2.8), hr=tr * .3, bend=-.2, front=True)], bottom=CU(ty, tr))
    hx, hy = S9_LENS["xy"]; r = S9_LENS["r"]
    arms = [dict(sh="near", hand=(hx + r * .78, hy + r * .55), hr=r * .3, bend=.5, front=True),
            dict(sh="far", hand=(hx - r * .78, hy + r * .55), hr=r * .3, bend=-.5, front=True)]
    SIXF("selfie", fig, hx, hy, r, 30, -2, spec(eyes="wide", mouth="o", brows="raised", look=(.6, 0)), S9_L, S9_RD, 9, arms=arms, bottom=CU(hy, r))
    # her navy trousers: a drawn inseam and two folds (clean line, no paint), so the plain navy is not one flat block
    for pts in (((hx - r * .12, hy + r * 3.85), (hx - r * .16, 1940)), ((hx - r * 1.2, hy + r * 4.6), (hx - r * 1.0, hy + r * 5.5)),
                ((hx + r * .55, hy + r * 4.7), (hx + r * .7, hy + r * 5.7))):
        fig.stroke(list(pts), 5, 3, col="#1c1c34", alpha=.85, taper=(0, .3))
    if candle > 0:   # the candle glow on the faces (from the cake at the right)
        fig.add(ellipse(hx + r * .6, hy + r * .3, r * 1.6, r * 1.8), PAL["candle"], alpha=.3 * candle, blur=r * .5, clip=fig.a)
    # Max carrying the lit cake (a sprite that slides in; its job keeps only his keys)
    if part != "bg": del _KEYS[:]
    mxh, myh, mr = S9_MAX
    ck = lambda p_, h_: FC.cake(p_, mxh - mr * .35, myh + mr * 2.85, mr * 1.9, L=S9_L, rd=S9_RD, lit=True, candles=5)
    marms = [dict(sh="near", hand=(mxh + r * .45, myh + mr * 2.7), hr=mr * .3, bend=.2, front=True),
             dict(sh="far", hand=(mxh - mr * 1.25, myh + mr * 2.7), hr=mr * .3, bend=-.2, front=True, hold=ck)]
    MAXF(mx, mxh, myh, mr, -30, -4, spec(eyes="closed" if blink else "happy", mouth="laugh", brows="up"), S9_L, S9_RD, 9, arms=marms, bottom=CU(myh, mr))
    mx.add(ellipse(mxh - mr * .5, myh + mr * 1.2, mr * 1.4, mr * 1.6), PAL["candle"], alpha=.15, blur=mr * .5, clip=mx.a)
    _log("box", mxh - mr * 1.4, myh + mr * 1.6, mxh + mr * .6, myh + mr * 3.0)
    if part == "bg": mx = Plane()
    else: Lp["glow"].append((mxh - mr * .35, myh + mr * 1.9, 260, (1.0, .8, .5), .5))
    return finish_planes(back, [fig, mx], Lp, front)

S9_IN = 760
def _s9_draw(c, f, st, S, name):
    put_any(c, S, name)
    if f >= swap_frame(st, "max", "cake_carry_34FL", 841):
        e = chan(st, "max", "enter", f, 1.0)
        B.put(c, S["mk" if is_blink(st, "max", f) else "m"], dx=S9_IN * (1 - e))

def _s9_pick(st, f):
    u = light_val(st, "candle", f)
    if u <= .002: return "c0" + ("_k" if is_blink(st, "theo", f) else "")
    return ("c0", "c1", u)

register(9, _s9_build, None, pick=_s9_pick, draw=_s9_draw, median=40, drift=(-.3, 0.0),
         jobs=[(dict(), {"c0": "full"}), (dict(blink_theo=True), {"c0_k": "full"}), (dict(candle=1.0), {"c1": "full"}),
               (dict(candle=1.0, part="max"), {"m": ("fig1", None, ())}), (dict(candle=1.0, part="max", blink=True), {"mk": ("fig1", None, ())})])


# ============================================================================================================================
# 42 CAKE_REVERSE LOW: the birthday from the other side of the table, low across the cake: Max behind it, cheeks puffed, blowing;
# the six round it in party hats laughing; on 'fun' the candles go out (a 4 f light change) and all six cheer on the same frame
# ============================================================================================================================
S42_HEAD = (0.0, 1.0, 1.45); S42_LENS = dict(xy=(540, 640), r=150, yaw=180, pitch=2, f=1300.0)
S42_L = (.3, -.45, .85); S42_RD = (-.8, -.5, 0)
S42_SIX = (("gym", (.98, 1.06, 1.55), -24), ("selfie", (.64, 1.0, 1.4), -18), ("suit", (.35, 1.04, 1.6), -12),
           ("beats", (-.98, 1.05, 1.55), 24), ("gamer", (-.64, .98, 1.4), 18), ("boba", (-.35, 1.03, 1.6), 12))
def _s42_build(out=False, cheer=False, blink=None):
    lens = LENS(BI, S42_HEAD, S42_LENS)
    back, front, Lp, res = set_render(BI, lens, "warm" if not out else "candle_out", focus=lens.depth(S42_HEAD), k=.9, table_tag="front",
                                      floor_front=False, candle=0.0)
    fig = Plane(); fig.ink_k = 1.05
    for kind, P, yaw in sorted(S42_SIX, key=lambda t: -abs(t[1][0])):
        x, y, r = BI.head_at(lens, P)
        if cheer:
            SIXF(kind, fig, x, y, r, yaw, 0, spec(eyes="happy", mouth="laugh", brows="up"), S42_L, S42_RD, 42, pose="cheer", hat=True, bottom=CU(y, r))
        else:
            SIXF(kind, fig, x, y, r, yaw, 0, spec(**LAUGH), S42_L, S42_RD, 42, pose="hold", hat=True, bottom=CU(y, r))
    hx, hy = S42_LENS["xy"]; r = S42_LENS["r"]
    sp = spec(eyes="closed", mouth="o" if not out else "smile", brows="up") if not blink else spec(eyes="closed", mouth="o", brows="up")
    MAXF(fig, hx, hy, r, 0, 0, sp, S42_L, S42_RD, 42, pose="stand", bottom=CU(hy, r))
    if not out:   # puffed cheeks: two round bulges
        for sx in (-1, 1): fig.add(ellipse(hx + sx * r * .55, hy + r * .3, r * .3, r * .26), "#ffd8d0", alpha=.45, blur=r * .05, clip=fig.a)
        fig.add(ellipse(hx, hy + r * .3, r * 1.4, r * 1.2), PAL["candle"], alpha=.25, blur=r * .4, clip=fig.a)
    # the cake on the table in the foreground, centre low; lit or out with smoke curls
    cx_, cy_ = lens.pt((0.0, .62, 1.95)); cs = lens.rad((0.0, .62, 1.95), .16) * 1.5
    ckp = front
    FC.cake(ckp, cx_, cy_, cs, L=S42_L, rd=S42_RD, lit=not out, candles=5)
    if out:
        for i in range(5):
            x0 = cx_ + (i - 2) * cs * .14
            ckp.stroke([(x0, cy_ - cs * .62), (x0 + 12, cy_ - cs * .75), (x0 - 8, cy_ - cs * .9), (x0 + 6, cy_ - cs * 1.05)], 6, 2, col="#d8d4dc", alpha=.5, blur=2)
    else:
        Lp["glow"].append((cx_, cy_ - cs * .62, 300, (1.0, .78, .45), .6))
    _log("box", cx_ - cs * .55, cy_ - cs * .7, cx_ + cs * .55, cy_ + cs * .1)
    return finish_planes(back, [fig], Lp, front, front_blur=0.0)

def _s42_pick(st, f):
    if f >= swap_frame(st, "six", "cheer", 4055): return "b"
    u = light_val(st, "candles_out", f)
    if u > .002: return ("a", "o", u)
    return "a" + ("_k" if is_blink(st, "max", f) else "")

register(42, _s42_build, [("a", {}), ("a_k", dict(blink=True)), ("o", dict(out=True)), ("b", dict(out=True, cheer=True))], pick=_s42_pick,
         median=40, drift=(0.0, -.3))

# ============================================================================================================================
# 12 WINDOW_SNOW: Max in profile at the tall office window at dusk, a coffee cup at his chest; snow starting outside; the warm room
# cools to blue-grey (a light change of the same drawing, kept >= 45 % in linear light) and the snow thickens
# ============================================================================================================================
OF = B.Office()
S12_LENS = dict(xy=(640, 720), r=165, yaw=28, pitch=-4, f=1300.0)
S12_L = (-.75, -.3, .6); S12_RD = (.8, -.5, 0)
def _s12_build(tod="dusk_warm", blink=None):
    lens = LENS(OF, OF.MAX_HEAD, S12_LENS)
    back, front, Lp, res = set_render(OF, lens, tod, focus=lens.depth(OF.MAX_HEAD), k=1.0)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = S12_LENS["xy"]; r = S12_LENS["r"]
    cup = FC.prop_hold("coffee_cup", 0, -r * .35, r * .8)
    sp = spec(eyes="closed" if blink else "half", look=(-1, 0), mouth="flat", brows="calm", lid=.35)
    arms = [dict(sh="near", hand=(hx - r * .75, hy + r * 2.15), hr=r * .3, bend=.45, front=True, hold=cup),
            dict(sh="far", hand=(hx - r * .45, hy + r * 2.35), hr=r * .3, bend=.3, front=True)]     # both hands round the cup
    MAXF(fig, hx, hy, r, -78, -2, sp, S12_L, S12_RD, 12, arms=arms, bottom=CU(hy, r))
    if tod != "dusk_warm": fig.multiply(box_(0, 0, W, H), (.86, .9, 1.0), clip=fig.a)
    else: fig.add(ellipse(hx - r * 1.2, hy, r * 2, r * 3), "#ffc890", alpha=.12, blur=r * .6, clip=fig.a)
    return finish_planes(back, [fig], Lp, front)

SNOW12 = []
def _s12_live(c, f, st):
    if not SNOW12: SNOW12.append(B.snow_items("s12", alpha=.8))
    k = light_val(st, "snow", f, .2)
    c.save(); c.clipRect(skia.Rect(0, 0, 520, 1250))      # the snow is outside, in the window (left of Max)
    B.draw_snow(c, SNOW12[0], f, speed=(1.2, 1.9, 2.8), alpha=(.5 * k, .6 * k, .4 * k)); c.restore()

def _s12_pick(st, f):
    u = light_val(st, "winter", f)
    if u <= .002: return "w" + ("_k" if is_blink(st, "max", f) else "")
    return ("w", "b", u)

register(12, _s12_build, [("w", {}), ("w_k", dict(blink=True)), ("b", dict(tod="dusk_blue"))], pick=_s12_pick, live=_s12_live,
         median=36, drift=(-.3, 0.0), fixed=None)


# ============================================================================================================================
# 13 DOOR_OUT LOW: outside the office's glass door in the snow: Max walks out toward the lens with the box of desk things at his
# chest; behind him the door swings half (1220) and shut (1226) as latched drawings; the lobby's warm light goes out after
# ============================================================================================================================
OD = B.OfficeDoor()
S13_LENS = dict(xy=(540, 630), r=160, yaw=-6, pitch=10, f=1300.0)
S13_L = (-.3, -.5, .8); S13_RD = (.8, -.5, 0)
S13_BOXTOP = .3      # the box's open top, as a share of its width above its centre
def _s13_build(door=1.0, tod="lobby_on", blink=None):
    lens = LENS(OD, OD.MAX_HEAD, S13_LENS)
    back, front, Lp, res = set_render(OD, lens, tod, focus=lens.depth(OD.MAX_HEAD), k=1.0, door=door)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = S13_LENS["xy"]; r = S13_LENS["r"]
    bx = FC.prop_hold("office_box", 0, -r * .2, r * 2.0)
    arms = [dict(sh="near", hand=(hx + r * .95, hy + r * 2.75), hr=r * .3, bend=.2, front=True),
            dict(sh="far", hand=(hx - r * .95, hy + r * 2.75), hr=r * .3, bend=-.2, front=True, hold=lambda p_, h_: FC.office_box(p_, hx, hy + r * 2.85, r * 2.1, L=S13_L, rd=S13_RD))]
    sp = spec(eyes="closed" if blink else "half", look=(0, .3), mouth="flat", brows="sad", lid=.4)
    MAXF(fig, hx, hy, r, -22, 6, sp, S13_L, S13_RD, 13, arms=arms, bottom=CU(hy, r), snow=.3)
    # Critic v1 (FIN-14): the box read as a blank white cube: desk things stick out of its open top (papers, a plant, a mug, a frame)
    w = r * 2.1; ty = hy + r * 2.85 - w * S13_BOXTOP
    for i, (dx, ang, hh) in enumerate(((-.34, -14, .36), (-.26, -4, .3))):
        cx_, a_ = hx + dx * w, math.radians(ang); pw, ph_ = w * .2, w * hh
        ca, sa = math.cos(a_), math.sin(a_)
        pts = [(cx_ + u * ca - v * sa, ty + u * sa + v * ca) for u, v in ((-pw / 2, 0), (pw / 2, 0), (pw / 2, -ph_), (-pw / 2, -ph_))]
        form(fig, poly(pts), "#f2eee4", light=S13_L, ink=8, R=w * .2)
        for k in range(3): fig.stroke([(cx_ - pw * .3 + (-ph_ * (.3 + .2 * k)) * -sa, ty - ph_ * (.3 + .2 * k) * ca), (cx_ + pw * .3 + (-ph_ * (.3 + .2 * k)) * -sa, ty - ph_ * (.3 + .2 * k) * ca)], 3, 3, col="#9aa0aa")
    for a_ in (-55, -25, 5, 35, 60):     # the desk plant's leaves
        t = math.radians(a_ - 90); c0 = (hx + w * .24, ty - w * .02)
        tip = (c0[0] + math.cos(t) * w * .26, c0[1] + math.sin(t) * w * .26)
        form(fig, poly([c0, ((c0[0] + tip[0]) / 2 + math.sin(t) * w * .05, (c0[1] + tip[1]) / 2 - math.cos(t) * w * .05), tip,
                        ((c0[0] + tip[0]) / 2 - math.sin(t) * w * .05, (c0[1] + tip[1]) / 2 + math.cos(t) * w * .05)]), "#4a8a4a", light=S13_L, ink=7, R=w * .1)
    FC.mug(fig, hx + w * .02, ty - w * .06, w * .2, 0, S13_L, S13_RD)
    _log("box", hx - r * 1.1, hy + r * 2.2, hx + r * 1.1, hy + r * 3.4)
    return finish_planes(back, [fig], Lp, front)

def _s13_pick(st, f):
    if f < swap_frame(st, "door", "swing_half", 1220): return "o" + ("_k" if is_blink(st, "max", f) else "")
    if f < swap_frame(st, "door", "shut", 1226): return "h"
    u = light_val(st, "lobby_off", f)
    return ("s", "x", u) if u > .002 else "s"

def _s13_live(c, f, st): B.draw_snow(c, _snow16(), f, speed=(1.6, 2.6, 4.0), alpha=(.5, .65, .5))

register(13, _s13_build, [("o", {}), ("o_k", dict(blink=True)), ("h", dict(door=.5)), ("s", dict(door=0.0)), ("x", dict(door=0.0, tod="lobby_off"))],
         pick=_s13_pick, live=_s13_live, median=30, drift=(0.0, -.3))


# ============================================================================================================================
# 14 BOX_SIT HIGH: the bare studio from above: Max on a taped box among others, a framed photo (a blurred warm group) in both hands;
# the window light crosses from day to night in the fixed frame; as it reaches night blue the photo goes down onto his knees
# ============================================================================================================================
MF = B.MaxFlat()
S14_L = (.5, -.55, .65); S14_RD = (-.8, -.5, 0)
def framed_photo(p, x, y, w, ang, L, rd):
    h = w * .78; a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    T_ = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    fr = poly([T_(-w / 2, -h / 2), T_(w / 2, -h / 2), T_(w / 2, h / 2), T_(-w / 2, h / 2)])
    m = form(p, fr, "#5a3a26", light=L, ink=6, R=w * .1, rim=FC.RIM, rim_dir=rd, rim_px=3)
    inn = poly([T_(-w * .4, -h * .38), T_(w * .4, -h * .38), T_(w * .4, h * .38), T_(-w * .4, h * .38)])
    p.flat(inn, "#e8b878", clip=m.full())
    for i, col in enumerate(("#c86a4a", "#3a5a7a", "#e89a5a", "#7a4a8a", "#5a8a5a")):
        cx_, cy_ = T_((i - 2) * w * .15, h * .05)
        p.flat(ellipse(cx_, cy_ - h * .08, w * .06, w * .06), "#fff0e0", clip=rast(inn).full())
        p.flat(ellipse(cx_, cy_ + h * .15, w * .08, h * .18), col, clip=rast(inn).full())
    return m

def _s14_build(tod="day", down=False, blink=None):
    cm = dict(B.MaxFlat.CAMS["BOX_SIT"]); lens = MF.cam("BOX_SIT")
    back, front, Lp, res = set_render(MF, lens, tod, focus=lens.depth(cm["head"]), k=.9)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = cm["xy"]; r = cm["r"]
    if down: hy += r * .12
    py = hy + (r * 2.4 if not down else r * 3.5)
    ph = lambda p_, h_: framed_photo(p_, hx, py, r * 1.3, 0 if not down else -12, S14_L, S14_RD)
    arms = [dict(sh="near", hand=(hx + r * .62, py + r * .3), hr=r * .3, bend=.25, front=True),
            dict(sh="far", hand=(hx - r * .62, py + r * .3), hr=r * .3, bend=-.25, front=True, hold=ph)]
    sp = spec(eyes="half", look=(0, 1), mouth="flat", brows="sad", lid=.93 if blink else (.5 if not down else .7))
    MAXF(fig, hx, hy, r, -8, -30 if not down else -40, sp, S14_L, S14_RD, 14, arms=arms, bottom=4.3)
    lap(fig, hx, hy, r, -8, S14_L, S14_RD, hip_y=3.55, knee_y=4.6, spread=.66, foot_y=6.3)
    if down:   # the photo lies on his knees in front of the lap
        framed_photo(fig, hx, py, r * 1.3, -12, S14_L, S14_RD)
        for sx in (-1, 1): form(fig, ellipse(hx + sx * r * .62, py + r * .3, r * .3, r * .3), "#f6f1ea", light=S14_L, ink=11, R=r * .3)
    _log("box", hx - r * .7, py - r * .55, hx + r * .7, py + r * .55)
    if tod == "night": fig.multiply(box_(0, 0, W, H), (.78, .82, .95), clip=fig.a)
    return finish_planes(back, [fig], Lp, front)

def _s14_pick(st, f):
    if f >= swap_frame(st, "max", "box_sit_photo_down", 1347): return "nb"
    u = light_val(st, "night", f)
    if u > .002: return ("da", "na", u)
    return "da" + ("_k" if is_blink(st, "max", f) else "")

register(14, _s14_build, [("da", {}), ("da_k", dict(blink=True)), ("na", dict(tod="night")), ("nb", dict(tod="night", down=True))],
         pick=_s14_pick, median=34, drift=(0.0, -.3))


# ============================================================================================================================
# 15 STEPS_OUT LOW: the front steps of his building in the snow: Max hood up, the duffel over his shoulder, 3/4 front-left; the door
# behind him clicks shut (1387) and the warm hall light is gone after
# ============================================================================================================================
ST = B.Steps()
S15_L = (-.3, -.5, .8); S15_RD = (.8, -.5, 0)
def _s15_build(door=0.0, tod="hall_on", blink=None):
    cm = dict(B.Steps.CAMS["STEPS_OUT"]); lens = ST.cam("STEPS_OUT")
    back, front, Lp, res = set_render(ST, lens, tod, focus=lens.depth(cm["head"]), k=1.0, door=door)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = cm["xy"]; r = cm["r"]
    arms = [dict(sh="near", hand=(hx + r * 1.0, hy + r * 1.7), hr=r * .3, bend=.35, front=True),
            dict(sh="far", hand=(hx - r * 1.1, hy + r * 2.9), hr=r * .3, bend=-.1, front=False)]
    sp = spec(eyes="closed" if blink else "half", look=(.2, .4), mouth="flat", brows="sad", lid=.45)
    MAXF(fig, hx, hy, r, -26, 6, sp, S15_L, S15_RD, 15, hood=True, arms=arms, bottom=CU(hy, r), snow=.5)
    FC.duffel(fig, hx + r * 1.55, hy + r * 2.4, r * 1.6, L=S15_L, rd=S15_RD)
    if tod == "hall_on": fig.add(ellipse(hx - r * .4, hy + r * .8, r * 1.4, r * 2.2), "#ffc890", alpha=.12, blur=r * .5, clip=fig.a)
    return finish_planes(back, [fig], Lp, front)

def _s15_pick(st, f):
    if f < swap_frame(st, "door", "shut", 1387): return "a"
    u = light_val(st, "hall_off", f)
    if u > .002 and u < .998: return ("s", "x", u)
    return ("x" if u >= .998 else "s") + ("_k" if is_blink(st, "max", f) and u >= .998 else "")

register(15, _s15_build, [("a", {}), ("s", dict(door=1.0)), ("x", dict(door=1.0, tod="hall_off")), ("x_k", dict(door=1.0, tod="hall_off", blink=True))],
         pick=_s15_pick, live=_s13_live, median=30, drift=(.3, 0.0))

# ============================================================================================================================
# 10 STAIRS_LOW: from the foot of a narrow stairwell looking up: Max under the heavy end of a sofa (on his shoulder, both ball hands
# up on it), straining; BOBA ahead on the landing with one pot plant; at the top edge Theo's forest-green sleeve and ball hand hold
# the other end. 936: Max heaves a step (cheeks puffed, effort ticks); 939: Theo's hand regrips higher
# ============================================================================================================================
SW = B.Stairwell()
S10_CAM = dict(pitch=10, yaw=20)     # lower pitch, turned: the landing sits right of Max's head, clear of the sofa
S10_STEPS = 8                        # a short flight: the landing is in the frame
S10_BOBA = (-.5, .3)                 # BOBA on the landing: world x, metres behind the top nosing
S10_L = (-.2, -.7, .7); S10_RD = (.8, -.5, 0)
S10_BOBA_K = 1.45                    # BOBA scaled about his feet on the landing (Critic v1: head r >= 75)
S10_SOFA = ((1.6, 1.2), (840.0, -200.0), .7)   # the near end (hx + k r, hy + k r), the far end (screen), half width in r
def sofa(p, P0, P1, hw, L, rd, col="#b8863a"):
    """a sofa carried end-up, seen from below: the frame (seat), a back rest along its far long side, three seat cushions, rolled arms
    at both ends and four stub legs on the underside, so it reads as a sofa, not a plank"""
    P0 = np.asarray(P0, float); P1 = np.asarray(P1, float)
    dv = (P1 - P0) / np.linalg.norm(P1 - P0); nv = np.array([dv[1], -dv[0]])
    if nv[0] > 0: nv = -nv              # nv points to the back rest (away from Max, to the left/up)
    ln = np.linalg.norm(P1 - P0)
    q = lambda t, k: tuple(P0 + dv * t + nv * k)
    dark = mix(col, "#3a2010", .45)
    body = [q(0, -hw), q(0, hw), q(ln, hw), q(ln, -hw)]
    m = form(p, poly(body), col, light=L, shade=dark, core=.15, grad=.8, rim=FC.RIM, rim_dir=rd, rim_px=6, ink=13, R=160)
    # the back rest: a raised band along the nv side
    form(p, poly([q(hw * .5, hw * .3), q(hw * .5, hw * 1.2), q(ln, hw * 1.2), q(ln, hw * .3)]), mix(col, "#7a3a24", .45), light=L,
         shade=dark, core=.15, rim=FC.RIM, rim_dir=rd, rim_px=5, ink=11, R=120)
    # three seat cushions with rounded corners
    seg = (ln - hw * .9) / 3.0
    for i in range(3):
        t0 = hw * .55 + i * seg + 6; t1 = t0 + seg - 12
        pts = [q(t0, -hw * .82), q(t0, hw * .28), q(t1, hw * .28), q(t1, -hw * .82)]
        form(p, poly(pts), mix(col, "#ffe0a0", .12), light=L, shade=dark, core=.12, ink=8, R=90)
    # the rolled arm at the near end (the far end is off the frame top)
    c0 = P0 + dv * hw * .2
    form(p, ellipse(c0[0], c0[1], hw * 1.18, hw * .5, rot=math.degrees(math.atan2(nv[1], nv[0]))), mix(col, "#6a4220", .2), light=L, shade=dark,
         rim=FC.RIM, rim_dir=rd, rim_px=5, ink=12, R=100)
    # stub legs on the underside (the -nv edge, toward Max)
    for t in (hw * .45, ln * .55):
        a_ = q(t, -hw); b_ = q(t, -hw * 1.28)
        p.stroke([a_, b_], hw * .22, hw * .22, col="#3a2414")
    return m

def _s10_build(heave=False, regrip=False, blink=None):
    cm = dict(B.Stairwell.CAMS["STAIRS_LOW"]); cm.update(S10_CAM)
    lens = SW.frame(cm["head"], cm["xy"], cm["r"], cm["yaw"], cm["pitch"], cm["f"])
    back, front, Lp, res = set_render(SW, lens, "warm", focus=lens.depth(cm["head"]), k=.8, n=S10_STEPS)
    fig = Plane(); fig.ink_k = 1.1
    # BOBA standing ON the landing, projected through the shot lens, then scaled about his feet (bigger: Critic v1)
    top = S10_STEPS * B.Stairwell.STEP_H; zt = 1.0 + S10_STEPS * B.Stairwell.STEP_D
    PB = (S10_BOBA[0], top + 6.6 * .16, zt + S10_BOBA[1])
    bx, by, br = SW.head_at(lens, PB); gx, gy = lens.pt((S10_BOBA[0], top, zt + S10_BOBA[1]))
    br = br * S10_BOBA_K; by = gy - (gy - by) * S10_BOBA_K
    back.add(ellipse(gx, gy + br * .05, br * 1.5, br * .32), "#2a1810", alpha=.55, blur=br * .2)
    SIXF("boba", fig, bx, by, br, 32, 10, spec(eyes="open", mouth="smile", look=(-.5, .6)), S10_L, S10_RD, 10, pose="carry",
         holds=(FC.prop_hold("pot_plant", -br * .9, br * .2, br * 1.6), None), prop=False, legs="stand", ground=gy)
    hx, hy = cm["xy"]; r = cm["r"]
    if heave: hy -= 4
    # the sofa's near end on his right shoulder, rising nearly straight up beside his head to the top edge (his whole face reads)
    (k0x, k0y), P1, hw = S10_SOFA
    P0 = np.array([hx + r * k0x, hy + r * k0y]); P1 = np.array(P1); hw = hw * r
    dv = (P1 - P0) / np.linalg.norm(P1 - P0)
    lo = P0 - np.array([hw, 0.0])       # its underside edge, toward Max
    h1 = (lo[0] - r * .05, lo[1] - r * .25); h2 = tuple(lo + dv * r * 1.9 + np.array([-r * .05, 0]))
    arms = [dict(sh="near", hand=h2, hr=r * .32, bend=-.35, front=True), dict(sh="far", hand=h1, hr=r * .32, bend=.35, front=True)]
    sp = spec(eyes="squint" if not blink else "closed", mouth="grit" if not heave else "purse", brows="angry", look=(.5, -.5))
    MAXF(fig, hx, hy, r, 14, 14, sp, S10_L, S10_RD, 10, arms=arms, bottom=CU(hy, r))
    if heave:   # puffed cheeks and three effort ticks
        for sx in (-1, 1): fig.add(ellipse(hx + sx * r * .5, hy + r * .32, r * .26, r * .22), "#ffc8c0", alpha=.5, blur=r * .04, clip=fig.a)
        for i, (dx, dy) in enumerate(((-1.35, -.4), (-1.5, .05), (-1.4, .5))):
            fig.stroke([(hx + dx * r, hy + dy * r), (hx + (dx - .3) * r, hy + (dy - .05 * (1 - i)) * r)], 9, 4)
    sofa(fig, P0, P1, hw, S10_L, S10_RD)
    for (x_, y_) in (h1, h2):
        form(fig, ellipse(x_, y_, r * .32, r * .32), "#f6f1ea", light=S10_L, ink=12, R=r * .32, rim=FC.RIM, rim_dir=S10_RD, rim_px=5)
    tt_ = P0 + (P1 - P0) * .7 + np.array([-hw * 1.02, 0])
    th = tuple(tt_) if not regrip else tuple(tt_ + dv * r * .45)
    FC.sleeve(fig, (th[0] - 300, -260), th, S10_L, S10_RD, r * .3, col=PAL["theo_green"], shade=mix(PAL["theo_green"], "#0a140e", .5), bend=-.15)
    form(fig, ellipse(th[0], th[1], r * .3, r * .3), "#f6f1ea", light=S10_L, ink=12, R=r * .3)
    _log("disc", th[0], th[1], r * .3)
    return finish_planes(back, [fig], Lp, front)

def _s10_pick(st, f):
    h = f >= swap_frame(st, "max", "heave_step", 936); g = f >= swap_frame(st, "theo", "sleeve_regrip", 939)
    return ("c" if g else ("b" if h else "a")) + ("_k" if is_blink(st, "max", f) and g else "")

register(10, _s10_build, [("a", {}), ("b", dict(heave=True)), ("c", dict(heave=True, regrip=True)), ("c_k", dict(heave=True, regrip=True, blink=True))],
         pick=_s10_pick, median=40, drift=(0.0, .3))


# ============================================================================================================================
# 11 KITCHEN 1 A.M. HIGH: looking down at Max and GAMER on the kitchen floor against the open fridge's light, the ice-cream tub and
# two spoons; Max holds a spoon out to her; she cries; a forest-green sleeve slides a tissue box in from the left edge ('push')
# ============================================================================================================================
GF = B.GamerFlat()
S11_L = (.1, -.6, .75); S11_RD = (-.2, -1, 0)
def _s11_build(blink=None, part="all"):
    cm = dict(B.GamerFlat.CAMS["KITCHEN_1AM"]); lens = GF.cam("KITCHEN_1AM")
    back, front, Lp, res = set_render(GF, lens, "fridge", focus=lens.depth(cm["head"]), k=.8)
    fig = Plane(); fig.ink_k = 1.1; th = Plane()
    gx, gy, gr = 735, 690, 140
    ic = lambda p_, h_: FC.ice_cream(p_, gx - gr * .1, gy + gr * 2.75, gr * 1.1, L=S11_L, rd=S11_RD)
    garms = [dict(sh="near", hand=(gx - gr * .5, gy + gr * 2.85), hr=gr * .3, bend=.2, front=True),
             dict(sh="far", hand=(gx + gr * .55, gy + gr * 2.8), hr=gr * .3, bend=-.2, front=True, hold=ic)]
    SIXF("gamer", fig, gx, gy, gr, -24, -30, spec(eyes="closed", mouth="frown", brows="sad"), S11_L, S11_RD, 11, arms=garms, bottom=4.3)
    lap(fig, gx, gy, gr, -24, S11_L, S11_RD, col="#2a2440", hip_y=3.55, knee_y=4.5, spread=.7, foot_y=5.9)
    for k_ in (-1, 1):   # two tear streams
        fig.stroke([(gx + k_ * gr * .32, gy + gr * .1), (gx + k_ * gr * .36, gy + gr * .45), (gx + k_ * gr * .3, gy + gr * .7)], 10, 6, col="#8ec8f0", alpha=.9)
    hx, hy, r = 330, 640, 150
    spoon = lambda p_, h_: (p_.stroke([(h_[0], h_[1]), (h_[0] + r * .65, h_[1] - r * .25)], 10, 8, col="#c8ccd4"),
                           form(p_, ellipse(h_[0] + r * .75, h_[1] - r * .29, r * .14, r * .1), "#d8dce4", ink=5, R=r * .1))
    arms = [dict(sh="near", hand=(hx + r * 1.55, hy + r * 1.9), hr=r * .3, bend=-.3, front=True, hold=spoon),
            dict(sh="far", hand=(hx - r * .5, hy + r * 3.1), hr=r * .3, bend=.2, front=True)]
    MAXF(fig, hx, hy, r, 30, -32, spec(eyes="closed" if blink else "open", mouth="smile", brows="sad", look=(.8, .3)), S11_L, S11_RD, 11,
         arms=arms, bottom=4.3)
    lap(fig, hx, hy, r, 30, S11_L, S11_RD, hip_y=3.55, knee_y=4.5, spread=.7, foot_y=5.9)
    # Theo's sleeve and ball hand with the tissue box, from the left edge (a sprite pushed in)
    if part != "nohand": del _KEYS[:]
    tb = (170, 1090)
    FC.sleeve(th, (-300, 1260), (tb[0] - 40, tb[1] + 40), S11_L, S11_RD, 44, col=PAL["theo_green"], shade=mix(PAL["theo_green"], "#0a140e", .5), bend=-.1)
    FC.tissue_box(th, tb[0] + 30, tb[1], 170, L=S11_L, rd=S11_RD)
    form(th, ellipse(tb[0] - 40, tb[1] + 40, 44, 44), "#f6f1ea", light=S11_L, ink=12, R=44)
    _log("box", tb[0] - 90, tb[1] - 90, tb[0] + 130, tb[1] + 90)
    if part == "nohand": th = Plane()
    return finish_planes(back, [fig, th], Lp, front)

def _s11_draw(c, f, st, S, name):
    put_any(c, S, name)
    u = chan(st, "theo", "push", f, 1.0)
    B.put(c, S["tb"], dx=-330 * (1 - u))

register(11, _s11_build, None, pick=blink_pick("max"), draw=_s11_draw, median=30, drift=(0.0, -.3),
         jobs=[(dict(part="nohand"), {"a": "full"}), (dict(part="nohand", blink=True), {"a_k": "full"}), (dict(), {"tb": ("fig1", None, ())})])

# ============================================================================================================================
# 19 SUIT_DESK: SUIT at his desk late, mid-call on his earbud (a hand at it), the far wrist up with the watch; the watch lights (1742)
# and a small blank glance icon floats up from it; his eyes flick down to it (pupil) and back to the call
# ============================================================================================================================
S19_LENS = dict(xy=(560, 700), r=170, yaw=96, pitch=-4, f=1300.0)
S19_L = (-.45, -.4, .8); S19_RD = (.8, -.5, 0)
S19_WATCH = None
def _s19_build(watch=0.0, down=False, blink=None, part="all"):
    lens = LENS(OF, OF.SUIT_HEAD, S19_LENS)
    back, front, Lp, res = set_render(OF, lens, "night", focus=lens.depth(OF.SUIT_HEAD), k=1.0)
    fig = Plane(); fig.ink_k = 1.1; ic = Plane()
    hx, hy = S19_LENS["xy"]; r = S19_LENS["r"]
    wx, wy = hx - r * .95, hy + r * 2.05
    arms = [dict(sh="near", hand=(hx + r * .98, hy + r * .25), hr=r * .3, bend=.45, front=False),
            dict(sh="far", hand=(wx, wy + r * .3), hr=r * .3, bend=-.35, front=True)]
    look = (-.45, .85) if down else (.55, -.05)
    sp = spec(eyes="half", lid=.93 if blink else .25, mouth="talk", brows="calm", look=look)
    SIXF("suit", fig, hx, hy, r, 26, -2, sp, S19_L, S19_RD, 19, arms=arms, prop=False, bottom=CU(hy, r))
    FC.smartwatch(fig, wx, wy, r * .3, L=S19_L, rd=S19_RD, glow=watch)
    if watch > 0: Lp["glow"].append((wx, wy, 120, (.56, .85, 1.0), .45 * watch))
    if part != "noicon": del _KEYS[:]
    FC.bubble(ic, wx + 10, wy - r * 1.2, r * .55, L=S19_L, rd=S19_RD, kind="seen")
    _log("box", wx - r * .4, wy - r * 1.6, wx + r * .5, wy - r * .8)
    if part == "noicon": ic = Plane()
    return finish_planes(back, [fig, ic], Lp, front)

def _s19_pick(st, f):
    u = light_val(st, "watch", f)
    dn = chan(st, "suit", "pupil", f) >= .5
    if dn: return "wd"
    if u <= .002: return "a" + ("_k" if is_blink(st, "suit", f) else "")
    return ("a", "w", u) if u < .998 else "w"

def _s19_draw(c, f, st, S, name):
    put_any(c, S, name)
    if chan(st, "suit", "icon.on", f) >= .5:
        u = chan(st, "suit", "icon.rise", f)
        B.put(c, S["ic"], dy=90 * (1 - u), alpha=min(1.0, .35 + .65 * u))

register(19, _s19_build, None, pick=_s19_pick, draw=_s19_draw, median=30, drift=(.3, 0.0),
         jobs=[(dict(part="noicon"), {"a": "full"}), (dict(part="noicon", blink=True), {"a_k": "full"}), (dict(part="noicon", watch=1.0), {"w": "full"}),
               (dict(part="noicon", watch=1.0, down=True), {"wd": "full"}), (dict(watch=1.0), {"ic": ("fig1", None, ())})])


# ============================================================================================================================
# 20 GAMER_ROOM HIGH: GAMER cross-legged in her violet-lit room, the console in both hands, headset ON; her phone lights on the floor
# beside her; she glances at it (pupil) and on 1799 it is turned face down; back to the console
# ============================================================================================================================
S20_L = (.2, -.5, .8); S20_RD = (-.6, -.8, 0)
def _s20_build(glance=False, down=False, blink=None):
    cm = dict(B.GamerFlat.CAMS["GAMER_ROOM"]); lens = GF.cam("GAMER_ROOM")
    back, front, Lp, res = set_render(GF, lens, "room", focus=lens.depth(cm["head"]), k=.8, phone=0.0 if down else 1.0)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = cm["xy"]; r = cm["r"]
    con = lambda p_, h_: FC.console(p_, hx, hy + r * 2.55, r * 1.5, L=S20_L, rd=S20_RD, glow=.9)
    arms = [dict(sh="near", hand=(hx + r * .72, hy + r * 2.6), hr=r * .3, bend=.2, front=True),
            dict(sh="far", hand=(hx - r * .72, hy + r * 2.6), hr=r * .3, bend=-.2, front=True, hold=con)]
    sp = spec(eyes="half", lid=.93 if blink else .3, mouth="flat", brows="angry" if not glance else "raised", look=(.9, .6) if glance else (0, .9))
    SIXF("gamer", fig, hx, hy, r, -10, -32, sp, S20_L, S20_RD, 20, arms=arms, prop=False, bottom=4.3)
    lap(fig, hx, hy, r, -10, S20_L, S20_RD, col="#2a2440", hip_y=3.55, knee_y=4.3, spread=1.05, foot_y=5.0, shoes=False)
    fig.add(ellipse(hx, hy + r * .5, r * 1.2, r * 1.2), "#8a9aff", alpha=.18, blur=r * .4, clip=fig.a)   # the console glow on her face
    px, py = hx + r * 2.15, hy + r * 3.3
    FC.phone(fig, px, py, r * .5, ang=-70, L=S20_L, rd=S20_RD, face="down" if down else "up", glow=0.0 if down else 1.0)
    if not down: Lp["glow"].append((px, py, 160, (.66, .78, 1.0), .55))
    _log("box", px - r * .6, py - r * .6, px + r * .6, py + r * .6)
    return finish_planes(back, [fig], Lp, front)

def _s20_pick(st, f):
    g = chan(st, "gamer", "pupil", f) >= .5; d = f >= swap_frame(st, "phone", "face_down", 1799)
    return ("g" if g else "a") + ("d" if d else "") + ("_k" if is_blink(st, "gamer", f) else "")

register(20, _s20_build, [("a", {}), ("g", dict(glance=True)), ("gd", dict(glance=True, down=True)), ("ad", dict(down=True)),
                          ("ad_k", dict(down=True, blink=True)), ("a_k", dict(blink=True))], pick=_s20_pick, median=24, drift=(0.0, .3))


# ============================================================================================================================
# 21 MIRROR_OTS: past SELFIE's near shoulder (her cheek, eye and the bucket hat's brim big at the right) into her tall mirror, her face
# in it (the reflection, front 3/4, pouting); one tap on the phone, a small heart floats up and fades; on 1911 she turns back to her
# reflection (latched). (A's heads do not turn past 3/4: the near one is a profile, not a back.)
# ============================================================================================================================
MI = B.Mirror()
S21_L = (-.3, -.45, .85); S21_RD = (.8, -.5, 0)
def _s21_build(turn=False, tap=False, blink=None, part="all"):
    lens = MI.cam("MIRROR_OTS")
    back, front, Lp, res = set_render(MI, lens, "ring", focus=lens.depth((0, 1.45, 3.0)) * 1.8, k=1.0)
    M = MI.MIRROR
    corners = [lens.pt((M["x0"], M["y1"], M["z"])), lens.pt((M["x1"], M["y1"], M["z"])), lens.pt((M["x1"], M["y0"], M["z"])), lens.pt((M["x0"], M["y0"], M["z"]))]
    mm = rast(poly(corners)).full() if hasattr(rast(poly(corners)), "full") else rast(poly(corners))
    # the room in the mirror: the reflected lens, flipped
    # (the reflected lens saw the mirror's own back: the room in the glass is the room in front of it, flipped, softened and cooled)
    fb = back.rgb[:, ::-1]; fm = m_full = np.clip(mm, 0, 1)[:, ::-1][..., None]
    room = np.asarray(B.mottle(W, H, "#9a84a8", 21, k=.16), np.float32)[..., :3]
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    room = room * (1.05 - .55 * yy)
    ref = Plane(); ref.rgb = cv2.GaussianBlur(fb * (1 - fm) + room * fm, (0, 0), 4).astype(np.float32); ref.a = np.ones((H, W), np.float32)
    for i in range(9):     # the fairy lights seen in the glass
        x_ = corners[0][0] + 40 + i * (corners[1][0] - corners[0][0] - 80) / 8.0; y_ = corners[0][1] + 60 + 18 * math.sin(i * 1.3)
        ref.add(ellipse(x_, y_, 9, 9), "#ffe8b0", alpha=.9, blur=4)
    ref.rgb[:] = ref.rgb * np.float32([.86, .86, .94]) + np.float32([.03, .03, .05])
    hx2, hy2, r2 = (corners[0][0] + corners[1][0]) / 2 + 10, corners[0][1] + 280, 120   # (her reflected phone hand stays above the band)
    sp2 = spec(eyes="half", lid=.93 if blink else .3, mouth="purse" if turn else "flat", brows="raised" if turn else "calm", look=(.3, -.1) if turn else (.6, .8))
    SIXF("selfie", ref, hx2, hy2, r2, -25, -4, sp2, S21_L, S21_RD, 21, pose="phone", holds=(FC.prop_hold("ringlight_phone", 0, -r2 * .3, r2 * .55), None), bottom=CU(hy2, r2))
    ref.multiply(box_(0, 0, W, H), (.82, .84, .9))
    ref.add(box_(0, 0, W, H), "#c8d8ff", alpha=.05)
    m_ = np.clip(mm, 0, 1).astype(np.float32)
    back.rgb[:] = back.rgb * (1 - m_[..., None]) + ref.rgb * m_[..., None]
    # the near SELFIE: a profile big at the right, the phone in her near hand low in front of her
    fig = Plane(); fig.ink_k = 1.15
    hx, hy, r = 900, 680, 230
    ph = FC.prop_hold("ringlight_phone", 0, -r * .3, r * .5)
    arms = [dict(sh="near", hand=(hx - r * .9, hy + r * 1.75 - (r * .1 if tap else 0)), hr=r * .3, bend=.3, front=True, hold=ph)]
    sp = spec(eyes="half", lid=.93 if blink else .3, mouth="flat" if not turn else "purse", brows="calm", look=(-.6, .9) if not turn else (-1, -.1))
    SIXF("selfie", fig, hx, hy, r, -74, -6 if not turn else 2, sp, S21_L, S21_RD, 21, arms=arms, bottom=CU(hy, r))
    if part != "noheart": del _KEYS[:]
    hp = Plane(); FC.bubble(hp, hx - r * 1.1, hy + r * .9, r * .45, L=S21_L, rd=S21_RD, kind="heart")
    _log("box", hx - r * 1.4, hy + r * .5, hx - r * .8, hy + r * 1.3)
    if part == "noheart": hp = Plane()
    return finish_planes(back, [fig, hp], Lp, front)

def _s21_pick(st, f):
    if f >= swap_frame(st, "selfie", "mirror_turn_back", 1911): return "b"
    if chan(st, "phone", "tap", f) >= .5: return "t"
    return "a" + ("_k" if is_blink(st, "selfie", f) else "")

def _s21_draw(c, f, st, S, name):
    put_any(c, S, name)
    al = chan(st, "phone", "heart.alpha", f)
    if al > .01:
        u = chan(st, "phone", "heart.rise", f)
        B.put(c, S["hp"], dy=-260 * u, alpha=al)

register(21, _s21_build, None, pick=_s21_pick, draw=_s21_draw, median=34, drift=(.3, 0.0),
         jobs=[(dict(part="noheart"), {"a": "full"}), (dict(part="noheart", blink=True), {"a_k": "full"}), (dict(part="noheart", tap=True), {"t": "full"}),
               (dict(part="noheart", turn=True), {"b": "full"}), (dict(), {"hp": ("fig1", None, ())})])


# ============================================================================================================================
# 22 GYM_CURL LOW: GYM mid-curl on a bench, eyes on his own arm (in the gym mirror), the phone in his other ball hand; one jab
# ('wrote', eased: latched at its half) without a look
# ============================================================================================================================
GY = B.Gym()
S22_L = (-.35, -.5, .8); S22_RD = (.8, -.5, 0)
def dumbbell2d(p, x, y, s, ang, L, rd):
    a = math.radians(ang); dx, dy = math.cos(a) * s * .5, math.sin(a) * s * .5
    p.stroke([(x - dx, y - dy), (x + dx, y + dy)], s * .12, s * .12, col="#5a5e66")
    for k in (-1, 1):
        cx_, cy_ = x + k * dx, y + k * dy
        form(p, D.taper_poly([(cx_ - math.cos(a) * s * .07, cy_ - math.sin(a) * s * .07), (cx_ + math.cos(a) * s * .07, cy_ + math.sin(a) * s * .07)], s * .42, s * .42, taper=(0, 0)),
             "#2a2c32", light=L, ink=8, R=s * .1, rim=FC.RIM, rim_dir=rd, rim_px=4)

def gym_figure(fig, hx, hy, r, L, rd, sid, jab=False, blink=None, pocket=False, eyes_on="arm"):
    db = lambda p_, h_: dumbbell2d(p_, h_[0], h_[1], r * 1.2, 80, L, rd)
    ph = (lambda p_, h_: FC.phone(p_, h_[0] - r * .05, h_[1] - r * .45, r * .36, ang=-15, L=L, rd=rd, face="up", glow=.8)) if not pocket else None
    near = dict(sh="near", hand=(hx + r * 1.35, hy + r * .55), hr=r * .32, bend=-.9, front=True, hold=db)
    far = dict(sh="far", hand=(hx - r * 1.05, hy + r * (2.7 if not jab else 2.35)) if not pocket else (hx - r * 1.2, hy + r * 3.6), hr=r * .3, bend=.2, front=True)
    if ph: far["hold"] = ph
    sp = spec(eyes="half", lid=.93 if blink else .15, mouth="smirk", brows="raised", look=(.9, -.1) if eyes_on == "arm" else (0, 0))
    an = SIXF("gym", fig, hx, hy, r, 22, 4, sp, L, rd, sid, arms=[near, far], bottom=CU(hy, r))
    if jab:   # the thumb-ball jab at the phone: the near... a small ball pokes the screen, two tick lines
        jx, jy = hx - r * 1.05, hy + r * 1.95
        form(fig, ellipse(jx + r * .12, jy, r * .2, r * .2), "#f6f1ea", light=L, ink=10, R=r * .2)
        for i in (-1, 1): fig.stroke([(jx + r * .45, jy + i * r * .15), (jx + r * .7, jy + i * r * .28)], 7, 3)
    return an

def _s22_build(jab=False, blink=None):
    cm = dict(B.Gym.CAMS["GYM_CURL"]); lens = GY.cam("GYM_CURL")
    back, front, Lp, res = set_render(GY, lens, "gym", focus=lens.depth(cm["head"]), k=.9)
    fig = Plane(); fig.ink_k = 1.1
    hx, hy = cm["xy"]; r = cm["r"]
    gym_figure(fig, hx, hy + 60, r + 20, S22_L, S22_RD, 22, jab=jab, blink=blink)
    return finish_planes(back, [fig], Lp, front)

def _s22_pick(st, f):
    return ("j" if chan(st, "gym", "jab", f) >= .5 else "a") + ("_k" if is_blink(st, "gym", f) else "")

register(22, _s22_build, [("a", {}), ("a_k", dict(blink=True)), ("j", dict(jab=True))], pick=_s22_pick, median=34, drift=(0.0, .3))

# ============================================================================================================================
# 23 SPLIT3 (G4): three stacked panels, 14 px ink gutters: top GYM curling at the gym, middle BEATS dancing eyes shut with her
# headphones ON, bottom BOBA in a café with the straw in his mouth; each holds the phone low in one ball hand, eyes on their own thing.
# On 'bro' (2062) all three JAB send on the same frame with the same drawing (the phone hand up, a thumb-ball poke, two ticks);
# 2108 the phones go in the pocket. The bottom panel's face sits under the caption band (head centre y >= 1580).
# ============================================================================================================================
PANELS = ((0, 628), (642, 1278), (1292, 1920))
S23_SETS = ((B.Gym(), "gym", (0.0, 1.6, 2.0), -4, 0), (B.Dance(), "club", (0.0, 1.6, 2.0), 4, 0), (B.Cafe(), "amber", (0.0, 1.25, 2.0), -4, -4))
S23_Y = 292; S23_R = 112
# Critic v1: the bottom panel's face sat at y ~1620 (eyes), outside the safe box. It is now centred at 1292 + 248 = 1540 (r 95): its
# head top clears the caption band (1445) and its eyes sit above 1560
S23_PANEL = ((S23_Y, S23_R), (S23_Y, S23_R), (222, 76))    # the third face sits between the caption band (1440) and the safe box (1600)
S23_BUB = (-2.35, -.15, 2.0)       # each panel's blank reply bubble: centre (hx + k r, hy + k r), width k r; it rises 60 px on the jab
def jab_arm(x, y, r, side, L, rd, state):
    """the shared phone arm of the three: 'low' (phone at the hip), 'jab' (phone up at chest, the thumb ball poking, ticks), 'pocket'"""
    if state == "pocket":
        return dict(sh="far", hand=(x + side * r * 1.25, y + r * 2.5), hr=r * .3, bend=.15 * side, front=False), None   # the hand at the hip pocket
    hy_ = y + r * (2.45 if state == "low" else 1.95)
    hx_ = x + side * r * (1.0 if state == "low" else .75)
    ph = lambda p_, h_: FC.phone(p_, h_[0], h_[1] - r * .42, r * .34, ang=-12 * side, L=L, rd=rd, face="up", glow=.8)
    return dict(sh="far", hand=(hx_, hy_), hr=r * .3, bend=.2 * side, front=True, hold=ph), (hx_, hy_ - r * .42)

def jab_marks(p, px, py, r, side, L):
    form(p, ellipse(px - side * r * .05, py - r * .12, r * .19, r * .19), "#f6f1ea", light=L, ink=10, R=r * .2)
    for i in (-1, 1): p.stroke([(px - side * r * .42, py + i * r * .16 - r * .1), (px - side * r * .68, py + i * r * .3 - r * .1)], 7, 3)

def _s23_build(state="low", part="all"):
    back = Plane(); front = Plane(); fig = Plane(); fig.ink_k = 1.05; Lp = None
    yy = np.arange(H)[:, None] * np.ones((1, W))
    for i, ((S_, tod, head, yaw, pitch), (y0, y1)) in enumerate(zip(S23_SETS, PANELS)):
        hy = y0 + S23_PANEL[i][0]; hx = 540; r = S23_PANEL[i][1]
        lens = S_.frame(head, (hx, hy), r, yaw, pitch, 1200.0)
        b_, f_, Lp_, res = set_render(S_, lens, tod, focus=lens.depth(head), k=1.0)
        m = ((yy >= y0) & (yy < y1)).astype(np.float32)
        back.rgb += b_.rgb * m[..., None]; back.a = np.maximum(back.a, b_.a * m)
        if Lp is None: Lp = Lp_
        else: Lp["glow"] += [g for g in Lp_["glow"] if y0 <= g[1] < y1]
        L = (-.35, -.5, .8); rd = (.8, -.5, 0); side = -1
        pf = Plane()
        arm, ph = jab_arm(hx, hy, r, side, L, rd, state)
        if i == 0:     # GYM curling, eyes on his arm
            db = lambda p_, h_: dumbbell2d(p_, h_[0], h_[1], r * 1.2, 80, L, rd)
            near = dict(sh="near", hand=(hx + r * 1.35, hy + r * .55), hr=r * .32, bend=-.9, front=True, hold=db)
            SIXF("gym", pf, hx, hy, r, 22, 4, spec(eyes="half", lid=.15, mouth="smirk", brows="raised", look=(.9, -.1)), L, rd, 23, arms=[near, arm], bottom=CU(hy, r))
        elif i == 1:   # BEATS dancing, eyes shut, headphones on, the near arm up
            near = dict(sh="near", hand=(hx + r * 1.5, hy - r * .9), hr=r * .3, bend=-.3, front=False)
            SIXF("beats", pf, hx, hy, r, 14, 0, spec(eyes="closed", mouth="hum", brows="calm"), L, rd, 23, arms=[near, arm], phones_on=True, bottom=CU(hy, r))
        else:          # BOBA, the straw in his mouth
            bt = lambda p_, h_: FC.boba(p_, h_[0], h_[1] - r * .3, r * .75, L=L, rd=rd)
            near = dict(sh="near", hand=(hx + r * .55, hy + r * 1.35), hr=r * .3, bend=-.5, front=True, hold=bt)
            SIXF("boba", pf, hx, hy, r, 14, -2, spec(eyes="half", lid=.3, mouth="purse", brows="calm", look=(.4, 0)), L, rd, 23, arms=[near, arm], prop=False, bottom=CU(hy, r))
        if state == "jab": jab_marks(pf, ph[0], ph[1], r, side, L)
        pf.rgb *= m[..., None]; pf.a *= m
        fig.rgb = pf.rgb + fig.rgb * (1 - pf.a[..., None]); fig.a = pf.a + fig.a * (1 - pf.a)
    # the three blank reply bubbles (a sprite of its own, risen per frame in the draw; typing dots so they read at 270x480)
    bub = Plane()
    if part == "bub":
        del _KEYS[:]
        for i, (y0, y1) in enumerate(PANELS):
            hy = y0 + S23_PANEL[i][0]; r = S23_PANEL[i][1]; bx, by, bw = 540 + S23_BUB[0] * r, hy + S23_BUB[1] * r, S23_BUB[2] * r
            FC.bubble(bub, bx, by, bw, L=(-.35, -.5, .8), rd=(.8, -.5, 0), kind="blank", tail=1)
            for k in (-1, 0, 1): bub.flat(ellipse(bx + k * bw * .2, by, bw * .055, bw * .055), "#5a5e68")
            _log("box", bx - bw / 2, by - bw * .2, bx + bw / 2, by + bw * .2)
    # the ink gutters (front of everything)
    gut = Plane()
    for (a_, b_) in ((628, 642), (1278, 1292)): gut.flat(box_(0, a_, W, b_), INK)
    return finish_planes(back, [fig, bub, gut], Lp, None)

S23_RISE = 60
def _s23_draw(c, f, st, S, name):
    put_any(c, S, name)
    fj = swap_frame(st, "gym", "jab", 2062)
    if f >= fj:
        u = ease_out(min(1.0, (f - fj) / 8.0))      # the notes: the blank bubbles rise, eased over 8 f from the jab
        for (y0, y1) in PANELS:
            c.save(); c.clipRect(skia.Rect(0, y0, W, y1)); B.put(c, S["bub"], dy=S23_RISE * (1 - u)); c.restore()

def _s23_pick(st, f):
    if f >= swap_frame(st, "gym", "pocket", 2108): return "p"
    if f >= swap_frame(st, "gym", "jab", 2062): return "j"
    return "a"

register(23, _s23_build, None, pick=_s23_pick, draw=_s23_draw, median=34, drift=(0.0, 0.0),
         jobs=[(dict(), {"a": "full"}), (dict(state="jab"), {"j": "full"}), (dict(state="pocket"), {"p": "full"}),
               (dict(state="jab", part="bub"), {"bub": ("fig1", None, ())})])


# ============================================================================================================================ CLI
def still(sid, frames, out_dir=None):
    import timeline as T
    tl = T.Timeline()
    sf = skia.Surface(W, H)
    out_dir = out_dir or os.path.join(HERE, "work", "B"); os.makedirs(out_dir, exist_ok=True)
    for fr in frames:
        st = tl.state(fr)
        c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[int(sid)](c, fr, st)
        out = os.path.join(out_dir, "s%s_%d.png" % (sid, fr))
        sf.makeImageSnapshot().save(out, skia.kPNG)
        print(out)

def _install_stubs():
    from placeholder import shots_for as _stub
    for _k, _v in _stub("B").items():
        if int(_k) not in SHOTS: SHOTS[int(_k)] = _v

# ---- field paint (lead, 2026-12-12: the sheet's flat gate, work/B/gate.py, LAB bins L6 a5 b5, failed 4-14% on walls, skies and floors):
# a fixed low-frequency paint texture (blobs 25-150 px, never per frame, no grain) baked into every state of a B shot after the grade:
# +-a luminance on the SET only (figures keep clean faces; brights only darken), and a cool lift of the big dark fields (never the
# thin inks: they are found as dark pixels a 15 px opening removes), so the darkest 2 % stay the inks.
def _mott(H, W, seed, scales=((30, .4), (12, .35), (5, .25))):
    rng = np.random.default_rng(seed); acc = np.zeros((H, W), np.float32)
    for sc, w in scales:
        g = rng.random((H // sc + 2, W // sc + 2)).astype(np.float32)
        acc += w * cv2.resize(cv2.GaussianBlur(g, (0, 0), .8), (W, H), interpolation=cv2.INTER_CUBIC)
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
def field_paint(img, seed=0, a=.09, lift=(.0, .065), dark=.22, occl=None, fig_lift=0.0, face=0.0, fall=.2, keys=None, keyfall=0.0):
    """the light's own falloff (a radial gradient from the brightest part of the picture: reads as light, breaks big flat fields into
    bands), a faint paint mottle on the set and on dark or coloured cloth, and a cool lift of the big dark fields that follows the same
    falloff. Never on the faces, hands and key props (the keys plane), never on the thin inks."""
    H, W = img.shape[:2]
    lum = (img[..., :3] @ np.float32([.299, .587, .114])).astype(np.float32)
    ink = (lum < .07).astype(np.uint8)
    field = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    ink_only = np.clip(ink.astype(np.float32) - field, 0, 1)
    keep = 1 - cv2.dilate(ink_only, np.ones((3, 3), np.uint8))
    km = 0.0 if keys is None else cv2.GaussianBlur(cv2.dilate((np.asarray(keys, np.float32) > .05).astype(np.uint8), np.ones((25, 25), np.uint8)).astype(np.float32), (0, 0), 6)
    keep = keep * (1 - km)
    setm = 1.0 if occl is None else 1 - np.clip(np.asarray(occl, np.float32), 0, 1)
    # the falloff: from the brightest broad area of the picture
    sm = cv2.GaussianBlur(cv2.resize(lum, (W // 8, H // 8)), (0, 0), 12); cy, cx = np.unravel_index(np.argmax(sm), sm.shape)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.sqrt((xx - cx * 8) ** 2 + (yy - cy * 8) ** 2) / 1700.0, 0, 1)
    G = 1 - fall * d * (setm + (1 - setm) * .5) * (1 - km + km * keyfall)     # keyfall: the light's falloff on a big face too
    m1 = _mott(H, W, seed * 2 + 1); m2 = _mott(H, W, seed * 2 + 2)
    br = np.clip((lum - .6) / .2, 0, 1)      # brights only darken (a gain over 1 clips to one flat tone)
    chroma = img[..., :3].max(-1) - img[..., :3].min(-1)
    figm = 0.0     # Critic v1: never on cloth or skin
    ad = a * (1 + np.clip((.45 - lum) / .3, 0, 1))      # mid-darks need more swing to leave one LAB bin
    gain = G * (1 + ad * ((m1 - .5) * 2 * (1 - br) - m1 * br) * keep * (setm + figm))
    out = img[..., :3] * gain[..., None]
    dk = np.clip(1 - lum / dark, 0, 1) * keep * (setm + (1 - setm) * fig_lift)
    lv = (lift[0] + (lift[1] - lift[0]) * (.3 * (1 - d) + .7 * m2)) * dk
    out = out + lv[..., None] * np.float32([.92, .95, 1.1])
    return np.clip(out, 0, 1)

# ---- drawn set detail (Critic v1: pass the flat gate with real drawn things in the sets, never paint on people). Drawn in screen
# space after the grade on the SET pixels only (the figures' occluder and the keys are masked out), so the colours are final-look.
def _d_frame(dp, x0, y0, x1, y1, w, col):      # a straight drawn frame (a closed stroke is smoothed into a blob)
    h = w / 2
    for b in ((x0 - h, y0 - h, x1 + h, y0 + h), (x0 - h, y1 - h, x1 + h, y1 + h), (x0 - h, y0, x0 + h, y1), (x1 - h, y0, x1 + h, y1)): dp.flat(box_(*b), col)
def _d_stripes(dp, x0, y0, x1, y1, n, col, k=.1):       # wallpaper stripes: a darker band every other strip
    w = (x1 - x0) / float(n)
    for i in range(0, n, 2): dp.flat(box_(x0 + i * w, y0, x0 + (i + 1) * w, y1), col, alpha=k)
    for i in range(n + 1): dp.stroke([(x0 + i * w, y0), (x0 + i * w, y1)], 2, 2, col=col, alpha=k * 1.6, taper=(0, 0))
def _d_rail(dp, x0, x1, y, col="#2a1810", lit="#e8b080", h=16):   # a wall trim: dark rail with a lit top edge
    dp.flat(box_(x0, y, x1, y + h), col, alpha=.85); dp.stroke([(x0, y + 2), (x1, y + 2)], 3, 3, col=lit, alpha=.5, taper=(0, 0))
def _d_rug(dp, cx, cy, w, h, cols=("#6a3a4a", "#c89a5a", "#3a4a6a")):
    for i, c_ in enumerate(cols): dp.flat(ellipse(cx, cy, w / 2 * (1 - .2 * i), h / 2 * (1 - .2 * i)), c_, alpha=.92)
    for t in (.33, .66): dp.stroke([(cx - w * .5 * (1 - .2 * 3) * 1.5, cy + (t - .5) * h * .3), (cx + w * .5 * (1 - .2 * 3) * 1.5, cy + (t - .5) * h * .3)], 3, 3, col="#e8d8b0", alpha=.6)
    dp.stroke([(cx - w / 2 + k * w / 12, cy + h * .5) for k in range(13)], 2, 2, col="#2a1a14", alpha=.4)
def _d_window(dp, gp, x, y, w, h, col="#ffd890", glow=.35):   # a lit window across the street: warm pane, dark cross frame
    dp.flat(box_(x, y, x + w, y + h), col, alpha=.85)
    dp.flat(box_(x + w * .47, y, x + w * .53, y + h), "#1a1410"); dp.flat(box_(x, y + h * .46, x + w, y + h * .52), "#1a1410")
    _d_frame(dp, x, y, x + w, y + h, 5, "#1a1410")
    gp.add(ellipse(x + w / 2, y + h / 2, w * 1.1, h * 1.0), col, alpha=glow * .45, blur=w * .4)
def _d_lamp(dp, gp, x, y_top, y_bot, pool_w, col="#ffe0a0"):   # a street lamp and its light pool on the snow
    dp.stroke([(x, y_bot), (x, y_top)], 14, 10, col="#1c1c22", taper=(0, 0)); dp.flat(ellipse(x, y_top, 30, 16), "#2a2a30")
    gp.add(ellipse(x, y_top + 14, 28, 14), col, alpha=.9, blur=6); gp.add(ellipse(x, y_top + 40, 110, 140), col, alpha=.22, blur=60)
    gp.add(ellipse(x, y_bot, pool_w, pool_w * .22), col, alpha=.3, blur=30)
def _d_poster(dp, x, y, w, h, cols=("#4a6a8a", "#c86a4a", "#e8d0a0"), frame="#2a2a30"):   # an abstract framed poster: no text
    dp.flat(box_(x, y, x + w, y + h), cols[2], alpha=.9)
    dp.flat(ellipse(x + w * .38, y + h * .4, w * .28, w * .28), cols[0], alpha=.9); dp.flat(box_(x + w * .15, y + h * .62, x + w * .85, y + h * .78), cols[1], alpha=.9)
    _d_frame(dp, x, y, x + w, y + h, 8, frame)
def _d_radiator(dp, x0, y0, x1, y1, col="#b8b4ac"):
    dp.flat(box_(x0, y0, x1, y1), col, alpha=.95)
    n = int((x1 - x0) / 26)
    for i in range(n + 1): dp.stroke([(x0 + i * 26, y0 + 8), (x0 + i * 26, y1 - 8)], 5, 5, col="#6a6660", alpha=.8, taper=(0, 0))
    _d_frame(dp, x0, y0, x1, y1, 6, INK)
def _d_edges(dp, x0, x1, ys, col="#c8ccd8", k=.45):     # lit step nosings / board seams
    for y in ys: dp.stroke([(x0, y), (x1, y)], 4, 4, col=col, alpha=k, taper=(0, 0))
def _d_spots(gp, pts):                                  # club light spots
    for (x, y, r_, c_) in pts: gp.add(ellipse(x, y, r_, r_ * .6), c_, alpha=.6, blur=r_ * .35)

def _d_facade(dp, gp, x0, y0, x1, y1, seed, cw=120, ch=150, lit=.45, wall="#1c2030"):
    """a far building front at night: a slightly lighter wall, a grid of windows, some lit, the others dark blue panes"""
    rng = np.random.default_rng(seed); dp.flat(box_(x0, y0, x1, y1), wall, alpha=.9)
    for y in range(int(y0) + 30, int(y1) - ch // 2, ch):
        dp.stroke([(x0, y - 14), (x1, y - 14)], 4, 4, col="#2c3244", alpha=.8, taper=(0, 0))
        for x in range(int(x0) + 24, int(x1) - cw // 2, cw):
            w, h = cw * .5, ch * .55
            if rng.random() < lit: _d_window(dp, gp, x, y, w, h, col=("#ffd890", "#ffe4b0", "#f0c070")[rng.integers(3)], glow=.2)
            else: dp.flat(box_(x, y, x + w, y + h), "#2a3448", alpha=.9); _d_frame(dp, x, y, x + w, y + h, 4, "#10121a")
DETAIL = {}
def _detail_14(dp, gp): _d_rug(dp, 880, 1520, 520, 230); _d_edges(dp, 600, 1080, (700, 900, 1120), col="#3a2a20", k=.5)
DETAIL[14] = _detail_14
def _detail_bistro_wall(y0, y1, k=.12):
    def f(dp, gp):
        _d_stripes(dp, -20, y0, 1100, y1, 26, "#3a1408", k); _d_rail(dp, -20, 1100, y1 - 18)
    return f
DETAIL[5] = _detail_bistro_wall(150, 560); DETAIL[6] = _detail_bistro_wall(0, 440); DETAIL[42] = _detail_bistro_wall(60, 440, .3)
DETAIL[12] = lambda dp, gp: _d_radiator(dp, 880, 1290, 1070, 1560)
def _detail_13(dp, gp):
    _d_facade(dp, gp, 440, -20, 1100, 840, 13); _d_facade(dp, gp, -20, -40, 430, 330, 131, cw=110, ch=130, lit=.3, wall="#1a1c24")   # the office floors above the lobby
    _d_lamp(dp, gp, 980, 230, 1380, 260)
    for x in (120, 260, 400): dp.flat(box_(x - 7, 380, x + 7, 1250), "#20242c")      # the lobby's glass storefront: mullions and a transom
    dp.flat(box_(0, 372, 420, 388), "#20242c"); dp.flat(box_(0, 760, 420, 772), "#20242c", alpha=.8)
    dp.flat(box_(40, 980, 330, 1120), "#3a3a44", alpha=.9); dp.flat(box_(40, 980, 330, 992), "#9aa0b0", alpha=.8)   # the reception desk
    _d_edges(dp, 0, 1080, (1190, 1330), col="#c8d0e0", k=.4)
DETAIL[13] = _detail_13
DETAIL[15] = lambda dp, gp: _d_edges(dp, 690, 1080, (1060, 1240, 1460, 1680, 1880))
def _detail_16(dp, gp):
    _d_facade(dp, gp, -20, 100, 1100, 420, 16, cw=100, ch=110, lit=.35)
    _d_poster(dp, 40, 380, 300, 430); _d_poster(dp, 760, 400, 280, 400, cols=("#6a8a5a", "#c8a04a", "#e8e0d0"))
    _d_poster(dp, 400, 160, 260, 200, cols=("#8a5a8a", "#5a8ac8", "#e8dcc8"))
    _d_edges(dp, 0, 1080, (120, 880, 1560, 1610), col="#e8eef8", k=.5); _d_lamp(dp, gp, 560, 60, 880, 300, col="#d8e4ff")
DETAIL[16] = _detail_16
DETAIL[17] = lambda dp, gp: (_d_poster(dp, 640, -60, 360, 300, cols=("#6a8a5a", "#c8a04a", "#e8e0d0")), _d_edges(dp, 0, 1080, (40,), k=.4))
DETAIL[20] = lambda dp, gp: _d_rug(dp, 540, 1780, 980, 300, cols=("#3a2a5a", "#8a6ac8", "#2a2048"))
DETAIL[23] = lambda dp, gp: (_d_spots(gp, [(760, 760, 120, "#ff60c0"), (980, 900, 100, "#60c0ff"), (720, 1120, 110, "#c080ff"), (980, 1210, 90, "#ff9a50"), (860, 1010, 80, "#60ffc0")]), _d_edges(dp, 600, 1080, (1180, 1230), col="#c080ff", k=.5))

def _apply_detail(sid, img, occl, keys):
    fn = DETAIL.get(sid)
    if fn is None: return img
    dp = Plane(); gp = Plane(); gp.a[:] = 1.0; fn(dp, gp)     # (Plane.add screens toward the plane's alpha: gp needs alpha 1)
    setm = 1 - np.clip(np.asarray(occl, np.float32), 0, 1) if occl is not None else np.ones(img.shape[:2], np.float32)
    if keys is not None: setm = setm * (1 - np.clip(cv2.dilate((np.asarray(keys) > .05).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), 0, 1))
    a = np.clip(dp.a, 0, 1) * setm
    out = img[..., :3] * (1 - a[..., None]) + np.clip(dp.rgb / np.maximum(dp.a[..., None], 1e-4), 0, 1) * a[..., None]
    out = out + gp.rgb * setm[..., None]
    return np.clip(out, 0, 1).astype(np.float32)

FIELD_PAINT = {}     # shot id -> kwargs for field_paint (a, lift, dark); every B shot gets the default
def _post_bake(name, img, occl, planes=None):
    m = re.match(r"s(\d+)", str(name))
    if not m: return img
    sid = int(m.group(1)); kw = FIELD_PAINT.get(sid, {})
    if kw is None: return img
    keys = planes["keys"].a if planes and "keys" in planes else None
    kw = dict(kw); sd = kw.pop("seed", sid)
    img = field_paint(np.asarray(img, np.float32), seed=sd, occl=occl, keys=keys, **kw).astype(np.float32)
    return _apply_detail(sid, img, occl, keys)
B.POST_BAKE = _post_bake
# Critic v1 (dirty look): no mottle on cloth or skin anywhere; on sets only the falloff and a soft mottle at half strength. The flat
# gate is passed with drawn detail in the sets (boards, seams, trim, drifts, frames), never with paint on the people.
FIELD_PAINT[18] = dict(lift=(.0, .03), dark=.3)     # the field behind the red OKAY stays dark and cool (luma < 40)

# ---- black points (Critic v1): 42's darkest 1 % were blue (2, 4, 12), so a per-channel black point brings them to neutral
SPEC[42]["levels"] = (5, 10, 16)     # Critic v1 FIN-15: the darks were blue (2, 4, 12)
def _s15_levels(st, f):
    """15's lit hall (door ajar, then the hall light fading) left its darkest 2% at 20-23: a black point that fades with the hall light"""
    u = 0.0 if f < swap_frame(st, "door", "shut", 1387) else light_val(st, "hall_off", f)
    k = 1.0 - min(1.0, max(0.0, u))
    return (4 * k, 6 * k, 3 * k)      # (the field paint's falloff took most of the lit hall's darks down already)
SPEC[15]["levels"] = _s15_levels
SPEC[12]["levels"] = (7, 7, 8)
def _s9_levels(st, f):
    """the black point of 9: neutral before Max comes in; the lit cake then warms the darkest 2 % (red 23, blue 5): more red off"""
    u = min(1.0, max(0.0, (f - 846) / 14.0))
    return tuple(a_ + (b_ - a_) * u for a_, b_ in zip((4, 4, 3), (7, 5, 6)))   # (with the screen paint gone the cake darks read blue: neutral now)
SPEC[9]["levels"] = _s9_levels

_install_stubs()
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        still(sys.argv[2], [int(x) for x in sys.argv[3:]])
    if OVERRIDES: print("timing overrides (sid, actor, target, beats f, used f):", OVERRIDES)

