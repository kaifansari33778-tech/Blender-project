"""shots_B.py - Artist B: old_mountain shots 13-25 (into bed, the quiet stretch, the countdown lock G3, weaker) and 27-37 (the boy's visit,
the Galaxy-Brain light tiers G4, the eyes, the bolt upright and the quilt throw G5b). All in the old man's ondol room.

Every drawing state of a shot is painted ONCE with depthlight Planes (A's mountain_cast people, jupan, quilt, mat and Room, READ ONLY;
B's painted room pieces from cast_B for close cameras), finished with the shot-18 light pass and the shot's ONE fixed grade (+ toe, black
level, neutral darks, keep_mix inside the headband / jupan / ribbon / quilt), kept in build/cache_B/ keyed on mountain_cast.py +
depthlight.py + cast_B.py + the shot's own functions + this module's constants. Per frame a shot places the kept picture of the state
that is ON (a LATCHED ladder from the beats' swap frames), inside the camera with a slow drift, and draws live steam, dust and blinks.

Preview:  B_PREVIEW=1 python3 build/shots_B.py still <shot> [<global frame> ...]  -> build/work/B/s<shot>_<f>.png (no caption)"""
import sys, os, math, json, hashlib, contextlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, ease, ease_out, ease_in, lerp, C3, Mask, box_, PAL
import mountain_cast as MC
import shotutil as U

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
PREVIEW = bool(os.environ.get("B_PREVIEW"))


def cast_ready():
    """A's cast is used once CAST_READY; B_USECAST=1 tries A's work-in-progress figures in a preview (never in a render)"""
    return bool(getattr(MC, "CAST_READY", False)) or (PREVIEW and bool(os.environ.get("B_USECAST")))

# ====================================================================== beats: the frame ladder
_BEATS = {}
def _beats():
    pth = os.environ.get("MOUNTAIN_BEATS") or os.path.join(ROOT, "beats_full.json")
    try: mt = os.path.getmtime(pth)
    except OSError: return {}
    if _BEATS.get("mt") != mt:
        try:
            _BEATS["d"] = json.load(open(pth, encoding="utf-8")).get("shots", {}); _BEATS["mt"] = mt
        except Exception:
            return _BEATS.get("d", {})
    return _BEATS.get("d", {})

def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

def swap_frame(st, actor, target, default):
    """global frame where `target` comes on screen for an actor: a stepped key {'drawing': target}, or the .5 point of a drawing ->
    drawing_b = target blend ramp. Falls back to `default` (the shot list's beat frame)."""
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
                    if b1 > b0 and b0 < .5 <= b1: return int(round(f0 + (f1 - f0) * (.5 - b0) / (b1 - b0)))
                    break
            if b0 >= .5: return int(k["f"])
    return default

def blink_frames(st, actor):
    """global frames where the beats put a blink on this actor (3 frames each)"""
    sh = _beats().get(str(st.get("id")))
    out = []
    if not sh: return out
    for b in ((sh.get("actors") or {}).get(actor) or {}).get("blinks") or []:
        f0 = int(b.get("f", 0)); out += list(range(f0, f0 + int(b.get("frames", 3))))
    return out

def is_blink(st, actor, f):
    a = act(st, actor)
    if a.get("blink"): return True
    return f in blink_frames(st, actor)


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

_MOTE = {}
def motes(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(3, 7), speed=(.25, .7), alpha=.55, src=None):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ang = rng.uniform(-math.pi * .9, -math.pi * .1); ph = rng.uniform(0, 6.28); wob = rng.uniform(10, 30)
        x = px + math.cos(ang) * sp * f + wob * math.sin(f / 37.0 + ph)
        y = py + math.sin(ang) * sp * f * .6 + wob * .6 * math.cos(f / 53.0 + ph)
        w_, h_ = x1 - x0, y1 - y0
        x = x0 + (x - x0) % w_; y = y0 + (y - y0) % h_
        a = alpha * (.55 + .45 * math.sin(f / 23.0 + ph * 3))
        if src is not None: a *= max(.25, 1 - math.hypot(x - src[0], y - src[1]) / 900)
        a *= max(0.0, min(1.0, min(x - x0, x1 - x, y - y0, y1 - y) / 60.0))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .6))
        c.drawCircle(x, y, r, pt)



# ====================================================================== the engine: states baked once, a ladder per frame
SPEC = {}
def _with_keys(build):
    def wrapped(**kw):
        del _KEYS[:]
        layers, Lp, occl, planes, keep = build(**kw)
        planes = dict(planes); planes["keys"] = keys_plane()
        return layers, Lp, occl, planes, keep
    wrapped.__wrapped__ = build
    return wrapped

def shot_states(sid):
    sp = SPEC[sid]
    jobs = sp.get("jobs") or [(kw, {name: "full"}) for name, kw in sp["states"]]
    jobs = [(kw, dict(ex, **{"k_" + k_: ("keys", None, ()) for k_ in ex})) for kw, ex in jobs]
    ref = sp.get("ref")
    if ref:
        jobs.sort(key=lambda j: 0 if list(j[1])[0] == ref else 1)
    return B.bake("s%s%s" % (sid, "" if getattr(MC, "CAST_READY", False) else ("wip" if cast_ready() else "pv")), _with_keys(sp["build"]), jobs, median=sp.get("median", 34.0),
                  fixed=sp.get("fixed"), toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", True), deps=tuple(sp.get("deps", ())) + (sp["build"], old_man, boy, son, dil, girl, jupan, lying), v=(sp.get("v", 1), shot_consts(sid)),
                  neutral=sp.get("neutral", 0.0), deep_each=sp.get("deep_each", False))

def ladder_state(st, f, ladder, first):
    """ladder: [(actor, target drawing, default frame, state name)] in story order; the last whose swap frame <= f is on"""
    cur = first
    for actor, target, dflt, name in ladder:
        if f >= swap_frame(st, actor, target, dflt): cur = name
    return cur


_EASE = {"linear": lambda t: t, "in_out_cubic": lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2,
         "step": lambda t: 0.0 if t < 1 else 1.0}
def light_val(st, chan, f, default=0.0):
    """the beats' shot light channel (grey, dusk, sweep, flood, tier, dim, strip) at frame f: each key eases in from the one before"""
    sh = _beats().get(str(st.get("id"))) or {}
    ks = [k for k in sh.get("light") or [] if chan in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][chan])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[chan]) + (float(b[chan]) - float(a[chan])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][chan])

def mouth_at(st, actor, f):
    """the beats' lip-sync track for an actor: the latest [frame, shape] at or before f; None = the drawing's own mouth"""
    sh = _beats().get(str(st.get("id"))) or {}
    tr = ((sh.get("actors") or {}).get(actor) or {}).get("mouth") or []
    cur = None
    for k in tr:
        if f >= k[0]: cur = k[1]
    return cur

def screen_wash(c, col, alpha, mode=None, desat=0.0):
    """a full-frame wash over the finished picture (outside the camera): a multiply tint and/or a desaturation, for the beats' light steps"""
    if desat > .003:
        pt = skia.Paint(Color=skia.Color4f(.5, .5, .5, min(1.0, desat))); pt.setBlendMode(skia.BlendMode.kSaturation)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), pt)
    if alpha > .003:
        pt = skia.Paint(Color=skia.Color4f(col[0], col[1], col[2], min(1.0, alpha))); pt.setBlendMode(mode or skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), pt)

def screen_glow(c, x, y, r, col, alpha):
    """a soft additive light (screen blend) over the finished picture: the beats' tier light step on the boy and the door"""
    if alpha <= .003: return
    sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [skia.Color4f(col[0], col[1], col[2], min(1.0, alpha)).toColor(),
                                                               skia.Color4f(col[0], col[1], col[2], 0).toColor()])
    pt = skia.Paint(Shader=sh); pt.setBlendMode(skia.BlendMode.kSoftLight)     # soft light: lifts the mids, the inks stay black
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), pt)

def blend_draw(c, S, a, b, t):
    """state a under state b at alpha t (a light change, never a drawing change: drawings snap)"""
    if t <= .002: B.put(c, S[a])
    elif t >= .998: B.put(c, S[b])
    else: B.put(c, S[a]); B.put(c, S[b], alpha=t)

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    for a_ in sp.get("blinks", ()):
        if is_blink(st, a_, f) and "%s_bl_%s" % (name, a_) in S: name = "%s_bl_%s" % (name, a_); break
    live = sp.get("live")
    if sp.get("cam_lock"):     # G3 / the tier lock: the lead's "no push-ins" - one locked camera for the whole countdown
        st = dict(st, camera=dict(scale=float(sp["cam_lock"]), cx=540, cy=960))
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
        if live: live(c, f, st)
    if sp.get("screen"): sp["screen"](c, f, st)

SHOTS = {}
def register(sid, build, states, pick=None, live=None, draw=None, drift=(0.0, -.35), blinks=(), **kw):
    """blinks: actors whose beats blinks (3 f) get their own baked state per drawing state (builder kwarg blink=actor), MOT-05 / MIN-04"""
    states = list(states) + [("%s_bl_%s" % (n, a_), dict(k_, blink=a_)) for a_ in blinks for n, k_ in states]
    SPEC[sid] = dict(build=build, states=states, live=live, blinks=tuple(blinks), **kw)
    if pick: SPEC[sid]["pick"] = pick
    if draw: SPEC[sid]["draw"] = draw
    DRIFT[str(sid)] = drift
    def fn(c, f, st, sid=sid): run(sid, c, f, st)
    fn.__name__ = "shot%s" % sid
    SHOTS[sid] = fn
    return fn

def L3(x, y, z): return D.norm3((x, y, z))

def img_plane(img):
    p = Plane(); p.rgb[:] = np.clip(img, 0, 1)[..., :3]; p.a[:] = 1; return p

_GB = cv2.GaussianBlur
def _fast_gb(src, ksize, sigmaX, *a, **k):
    """a very wide Gaussian (a lamp wash seen from 1 m: sigma 600 px) done at a reduced size: the same soft result, minutes faster"""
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

def merge_L(base, **extra):
    """the place's own light dict + mine"""
    L = dict(core=list(base.get("core", [])), glow=list(base.get("glow", [])), haze=list(base.get("haze", [])))
    for k, v in extra.items():
        if k in ("core", "glow", "haze"): L[k] += list(v)
        else: L[k] = v
    L.setdefault("bloom", (.8, .3, (1, .86, .66))); L.setdefault("vig", .18); L.setdefault("vig_col", (.06, .07, .1))
    return L

def eye_light(p, pts, r, col="#ffffff", k=.9):
    """a catchlight in each eye (crow lesson: an eye must read inside the black)"""
    for e in pts:
        if e is None: continue
        p.flat(ellipse(e[0] - r * .25, e[1] - r * .3, r * .22, r * .22), col, alpha=k)

def contact_from(back, a, dy=14, sx=1.0, blur=10, k=.7, col=(.2, .2, .26), y_min=None):
    """a contact shadow taken from the figure's own alpha (crow C lesson): a tight dark core and a wide soft pool, shifted down"""
    a = np.clip(a, 0, 1).astype(np.float32)
    if y_min is not None: a = a * (np.arange(H)[:, None] >= y_min)
    M = np.float32([[sx, 0, (1 - sx) * W / 2], [0, 1, dy]])
    sh = cv2.warpAffine(a, M, (W, H))
    core = cv2.GaussianBlur(sh, (0, 0), blur * .35); pool = cv2.GaussianBlur(sh, (0, 0), blur * 2.5)
    m = np.clip(core * .7 + pool * .6, 0, 1) * k
    back.rgb[:] = back.rgb * (1 - m[..., None] + m[..., None] * np.float32(col))



def shot_consts(sid):
    """the bake key's share of THIS module's constants: every UPPER-CASE name starting S<sid>_ (dog_farmer A: moving a placement
    constant must re-bake; keyed per shot so one shot's edit does not re-bake the other 23)"""
    g = globals(); pre = "S%s_" % sid
    return U.consts_key({k: v for k, v in g.items() if k.startswith(pre)})


# ====================================================================== people: A's cast only (stand-ins only in a preview before CAST_READY)
OLD_STATE = {}       # shot -> the continuity switches from the shot list (cheeks, health, age, clothes, ...)
def _shot_state(sid):
    if sid not in OLD_STATE:
        d = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
        for s_ in d["shots"]:
            OLD_STATE[str(s_.get("id"))] = s_.get("state") or {}
    return OLD_STATE.get(str(sid), {})

def _standin_head(p, hx, hy, r, yaw, L, spec, band=True, brows="#f6f3ee", body_col=None, bottom=0.0):
    if bottom: form(p, ellipse(hx, hy + r * (1 + bottom / 2), r * 1.3, r * bottom / 2 + r * .3), body_col or PAL["hanbok_white"], light=L, ink=10, R=r)
    form(p, ellipse(hx, hy, r, r), "#f6f1ea", light=L, ink=10, R=r)
    ex = math.sin(math.radians(yaw)) * r * .5
    eyes = (spec or {}).get("eyes", "open")
    for sx in (-.34, .34):
        if eyes == "closed": p.stroke([(hx + ex + sx * r - r * .1, hy), (hx + ex + sx * r + r * .1, hy)], r * .05, col="#1a1014")
        else: p.flat(ellipse(hx + ex + sx * r, hy - r * .02, r * .08, r * .13 * (.5 if eyes == "half" else 1)), "#1a1014")
        if brows: p.stroke([(hx + ex + sx * r - r * .18, hy - r * .3), (hx + ex + sx * r + r * .2, hy - r * .22)], r * .09, col=brows)
    if band: p.flat(poly([(hx - r, hy - r * .55), (hx + r, hy - r * .55), (hx + r * .95, hy - r * .4), (hx - r * .95, hy - r * .4)]), PAL["headband"])
    return dict(head=(hx, hy, r), eye_l=(hx + ex - r * .34, hy), eye_r=(hx + ex + r * .34, hy), hands=[])

def _need(name):
    if not PREVIEW: raise RuntimeError("mountain_cast.%s: Artist A's cast is not ready (CAST_READY = False)" % name)

# the caption-band test (lead: faces, hands, the jupan out of y 1290-1440 through the camera): every key thing a build draws is logged
# here and rasterised into a 'keys' plane that is kept beside each state (k_<state>), so work/B/bandtest.py checks every frame cheaply
_KEYS = []; _NOLOG = [0]
def _log(kind, *g):
    if not _NOLOG[0]: _KEYS.append((kind,) + tuple(float(v) for v in g))

def _log_fig(an, hx, hy, r):
    _log("disc", hx, hy, r)
    for h_ in (an or {}).get("hands") or []:
        _log("disc", h_[0], h_[1], h_[2])

def keys_plane():
    q = Plane()
    for k in _KEYS:
        if k[0] == "disc": q.flat(ellipse(k[1], k[2], k[3], k[3]), "#ffffff")
        elif k[0] == "box": q.flat(box_(k[1], k[2], k[3], k[4]), "#ffffff")
    return q

def old_man(p, hx, hy, r, yaw, pitch, spec, L, rd, sid=None, **kw):
    """the old man from A's cast with the shot's continuity switches (shot list `state`), never improvised"""
    stt = _shot_state(sid) if sid is not None else {}
    for k_ in ("cheeks", "health", "age", "clothes"):
        if k_ in stt: kw.setdefault(k_, stt[k_])
    if cast_ready(): an = MC.old_man(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else:
        _need("old_man"); an = _standin_head(p, hx, hy, r, yaw, L, spec, bottom=kw.get("bottom", 0.0))
    _log_fig(an, hx, hy, r)
    return an

def boy(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    if cast_ready():
        an = MC.boy(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}; _log_fig(an, hx, hy, r); return an
    _need("boy")
    return _standin_head(p, hx, hy, r, yaw, L, spec, band=False, brows="#2a2226", body_col=PAL["boy_vest"], bottom=kw.get("bottom", 0.0))

def son(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    if cast_ready():
        an = MC.son(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}; _log_fig(an, hx, hy, r); return an
    _need("son"); return _standin_head(p, hx, hy, r, yaw, L, spec, brows="#2a2226", body_col=PAL["son_jacket"], bottom=kw.get("bottom", 0.0))

def dil(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    if cast_ready():
        an = MC.daughter_in_law(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}; _log_fig(an, hx, hy, r); return an
    _need("daughter_in_law"); return _standin_head(p, hx, hy, r, yaw, L, spec, band=False, brows="#2a2226", body_col=PAL["dil_skirt"], bottom=kw.get("bottom", 0.0))

def girl(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    if cast_ready():
        an = MC.granddaughter(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}; _log_fig(an, hx, hy, r); return an
    _need("granddaughter"); return _standin_head(p, hx, hy, r, yaw, L, spec, band=False, brows="#2a2226", body_col=PAL["girl_jacket"], bottom=kw.get("bottom", 0.0))

def jupan(p, x, y, w, ang, L, rd, years=3, months=0, **kw):
    if cast_ready():
        an = MC.jupan(p, x, y, w, ang, L, rd, state=MC.jupan_state(years, months), **kw) or {}
        if an.get("box"): _log("box", *an["box"])
        return an
    _need("jupan")
    a = math.radians(ang); h = w * .55
    fr = poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)])
    form(p, fr, PAL["jupan_wood"], light=L, core=None, ink=6, R=20)
    for i in range(12):
        bx = x - w * .42 + w * .84 * i / 11
        p.flat(ellipse(bx, y - h * .2 + (-h * .12 if i < years else 0), w * .03, w * .03), PAL["bead_year"])
        p.flat(ellipse(bx, y + h * .2 + (-h * .1 if i < months else 0), w * .022, w * .022), PAL["bead_month"])
    return dict(c=(x, y))

def lying(p, hx, hy, r, roll, yaw, pitch, spec, L, rd, sid=None, clip_r=1.25, **kw):
    """the old man's head lying on a pillow: A's figure drawn for the head's own camera (yaw, pitch), turned in the picture plane by
    `roll` (degrees clockwise) about the head centre so the crown points along the pillow; the body is under the quilt, so only the
    head and a little of the shoulders are kept (clip_r head radii). Light is un-rolled so it still comes from the room's source."""
    q = Plane(); q.ink_k = p.ink_k
    _NOLOG[0] += 1
    try: an = old_man(q, hx, hy, r, yaw, pitch, spec, MC.unroll_light(L, roll), MC.unroll_light(rd, roll) if rd else rd, sid=sid, **kw)
    finally: _NOLOG[0] -= 1
    _log("disc", hx, hy, r)
    if clip_r:
        cm = np.zeros((H, W), np.float32); cv2.circle(cm, (int(hx), int(hy)), int(r * clip_r), 1.0, -1, cv2.LINE_AA)
        cm = cv2.GaussianBlur(cm, (0, 0), 2)
        q.rgb *= cm[..., None]; q.a *= cm
    q = MC.roll_plane(q, roll, hx, hy)
    MC.over(p, q)
    out = dict(an or {})
    M = cv2.getRotationMatrix2D((hx, hy), -roll, 1.0)
    for k_ in ("eye_l", "eye_r"):
        if out.get(k_) is not None:
            x_, y_ = out[k_][:2]; out[k_] = (M[0, 0] * x_ + M[0, 1] * y_ + M[0, 2], M[1, 0] * x_ + M[1, 1] * y_ + M[1, 2])
    return out


# ============================================================================================================================
# shared room helpers
# ============================================================================================================================
COOL_RIM = "#cfe0ff"
WARM_RIM = "#ffd8a0"

def door_glow(an, tod, k=1.0):
    """the light pass entries for the hanji door: a core behind the figures and a wide glow"""
    T = B.TOD[tod]; x0, y0, x1, y1 = an["door"]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; g = T["glow"]
    col = tuple(C3(T["key"]))
    return dict(core=[(cx, cy, max(x1 - x0, y1 - y0) * .55, col, .55 * g * k)],
                glow=[(cx, cy, max(x1 - x0, y1 - y0) * 1.1, col, .35 * g * k)])

def dark_lift(pl, box, col=(.16, .17, .23), a=.5, seed=0, k=.3):
    """(flat gate) a dark wall or floor keeps its paint: an additive cool lift and paint variation inside box (before the finish)"""
    pl.add(box_(*box), col, alpha=a, blur=60)
    m = np.zeros((H, W), np.float32); x0, y0, x1, y1 = [int(v) for v in box]; m[max(0, y0):min(H, y1), max(0, x0):min(W, x1)] = 1
    B.tex(pl, cv2.GaussianBlur(m, (0, 0), 30), k=k, seed=seed, octaves=((6, 4, .45), (18, 11, .35), (50, 30, .2)))

def floor_shadow(back, y0, y1=H + 20, k=.6, col=(.42, .44, .56), blur=60):
    """the cool dark floor under the caption band (the band holds floor in shadow)"""
    back.multiply(box_(-40, y0, W + 40, y1), col, alpha=k * .55, blur=blur)      # (flat gate) gentler: the floor must keep its grain
    back.add(box_(-40, y0 + 60, W + 40, y1), (.22, .22, .28), alpha=.6 * min(1.0, k / .6), blur=blur * 1.5)   # a cool floor floor: never one black
    m = np.zeros((H, W), np.float32); m[max(0, int(y0)):int(min(H, y1)), :] = 1
    m = cv2.GaussianBlur(m, (0, 0), 30)
    # (dog A lesson) near ground in shadow = one tone after the black level: posterized soft blotches in four tones, so it keeps steps
    n = B.fbm(H, W, int(y0) + 5, ((6, 4, .45), (18, 11, .35), (50, 30, .2)))
    n = (n - n[m > .5].min()) / max(1e-3, float(np.ptp(n[m > .5]))) if (m > .5).any() else n
    q = cv2.GaussianBlur(np.floor(np.clip(n, 0, .999) * 4) / 3.0, (0, 0), 4)
    q = cv2.GaussianBlur(q, (0, 0), 10)
    f = (.72 + .56 * q)[..., None]
    mm = m[..., None]
    back.rgb[:] = back.rgb * (1 - mm) + back.rgb * f * mm

def sleeve_hand(p, x, y, hr, L, rd, ang=0.0, col=None, cuff=True):
    """a ball hand coming out of a short white bed-jacket sleeve mouth (the sleeve runs off under the quilt at angle ang)"""
    a = math.radians(ang); col = col or PAL["hanbok_white"]
    sx, sy = x - math.cos(a) * hr * 1.6, y - math.sin(a) * hr * 1.6
    sl = spline([(sx - math.sin(a) * hr * .9, sy + math.cos(a) * hr * .9), (x - math.cos(a) * hr * .4 - math.sin(a) * hr * .8, y - math.sin(a) * hr * .4 + math.cos(a) * hr * .8),
                 (x - math.cos(a) * hr * .4 + math.sin(a) * hr * .8, y - math.sin(a) * hr * .4 - math.cos(a) * hr * .8), (sx + math.sin(a) * hr * .9, sy - math.cos(a) * hr * .9)], t=.5)
    form(p, sl, col, light=L, shade=PAL["hanbok_shade"], core=.05, rim=COOL_RIM, rim_dir=rd, rim_px=6, ink=8, R=hr)
    MC.ball(p, x, y, hr, L, rd); _log("disc", x, y, hr)


# ============================================================================================================================
# 13 / 19: FLOOR_SIDE - lens on the floor paper, he lies side-on, the door glowing behind
# ============================================================================================================================
S13_L = (-.35, -.55, .75); S13_RD = (.1, -1, 0)
S13_HEAD = (560, 820, 165)
def floor_side_set(back, tod, seed=13):
    an = B.room_eye(back, 905, (560, 820), door=(250, 120, 760, 860), tod=tod, screen=(790, 250, 1180, 880), seed=seed, sheet=(26, 12))
    return an

def floor_side_bed(back, fig, front, L, rd, tod, chin=1.0, sid=13, spec=None, jupan_floor=True):
    """the yo across the frame, the begae with its end-cap toward the lens, his head on it, the quilt over him (chin=1: to the chin)"""
    hx, hy, r = S13_HEAD
    B.yo_mat(back, [(-60, 1100), (1140, 1080), (1140, 1290), (-60, 1330)], L, rd, seed=sid)
    back.multiply(box_(-60, 1200, 1140, 1340), (.62, .64, .78), alpha=.6, blur=18)        # the yo's side in shade
    back.multiply(box_(-60, 1300, 1140, 1440), (.4, .38, .48), alpha=.7, blur=26)             # the yo's shadow on the floor
    B.begae(fig, 380, hy + r * .95, 190, 100, L, rd, cap_side=-1, seed=sid)
    spec = spec or MC.HSPEC(eyes="open", mouth="flat", look=(.2, -.6), lid=.35)
    an = lying(fig, hx, hy, r, -78, 50, -8, spec, L, rd, sid=sid, clip_r=None, bottom=5.0)
    # the quilt: from his chin (chin=1) or his chest (chin=0) to the right edge, over the yo edge, draping to the floor
    qx = lerp(780, 655, chin); qy = lerp(830, 805, chin)
    o = [(qx - 10, qy - 30), (qx + 90, qy - 105), (qx + 230, qy - 125), (qx + 380, qy - 90), (qx + 520, qy - 55), (qx + 640, qy - 75),
         (1180, qy - 40), (1180, 1500), (1040, 1520), (900, 1490), (760, 1530), (qx - 70, 1470), (qx - 100, 1250), (qx - 60, qy + 160)]
    m = B.quilt_cover(fig, o, L, rd, ink=10, R=200, seed=sid,
                      seams=[[(qx + 60, 1000), (qx + 300, 980), (qx + 520, 1010), (1180, 1020)], [(qx + 80, 1280), (qx + 340, 1300), (1180, 1290)],
                             [(qx + 220, qy + 0), (qx + 260, 1480)], [(qx + 470, qy + 40), (qx + 490, 1500)]],
                      ridge=[(qx + 20, qy - 30), (qx + 300, qy - 40), (1180, 900)])
    fig.multiply(box_(qx - 200, 1250, 1180, 1560), (.45, .46, .6), alpha=.6, blur=40, clip=m.full())        # cool shadow down the drape
    # his hand on the quilt's edge
    hand = (qx + 40, qy + 60 + (1 - chin) * 30)
    sleeve_hand(fig, hand[0], hand[1], r * .3, L, rd, ang=lerp(160, 200, chin))
    if jupan_floor:     # the jupan where he dropped it, on the floor in the near left (soft, out of focus): continuity into 20
        jupan(front, 250, 1585, 250, -6, L, rd, years=3, months=0)     # under the band (A's jupan is now .8 w tall)
    return an

def _s13_build(chin=0, blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.1
    tod = "day_grey"
    an = floor_side_set(back, tod)
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(.2, -.6), lid=.4)
    floor_side_bed(back, fig, front, S13_L, S13_RD, tod, chin=float(chin), spec=spec)
    floor_shadow(back, 1250, k=.55)
    dg = door_glow(an, tod)
    Lp = B.lit(core=dg["core"], glows=dg["glow"], haze=[(0, 900, "#c8d4e8", .06)], vig=.26, vig_col=(.05, .05, .07),
               motes=dict(box=(260, 140, 780, 900), n=40, seed=13, col="#e8eef8", k=.45), bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=1.8)), (fig, {}), (front, dict(blur=7.0))]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .78), ("front", .8)]

def _s13_pick(st, f):
    return ladder_state(st, f, [("old", "lie_quilt_chin_34FR", 1273, "b")], "a")

def _s13_live(c, f, st):
    motes(c, f, (260, 140, 780, 900), n=12, seed=13, col=(.92, .95, 1.0), src=(505, 490), alpha=.45)

register(13, _s13_build, [("a", dict(chin=0)), ("b", dict(chin=1))], pick=_s13_pick, live=_s13_live, blinks=("old",),
         median=30, drift=(0.0, -.25), deep=.03, neutral=1.0)



# ====================================================================== generic state sequencing: hold, crossfade, slide steps
def seq_draw(c, S, seq, f, n=10, dx=0.0, dy=0.0):
    """seq: [(start frame, state name)] in order; the latest state whose start <= f is on, crossfaded in over n frames from the one before"""
    cur, prev, t = seq[0][1], None, 1.0
    for i, (f0, nm) in enumerate(seq):
        if f >= f0:
            cur = nm; prev = seq[i - 1][1] if i else None; t = 1.0 if (prev is None or n <= 0) else min(1.0, (f - f0 + 1) / float(n))
    if prev is not None and t < 1.0:
        B.put(c, S[prev], dx, dy); B.put(c, S[cur], dx, dy, alpha=ease(t))
    else:
        B.put(c, S[cur], dx, dy)
    return cur

def word_f(i, default):
    try:
        if "_W" not in globals():
            d = json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))
            globals()["_W"] = {int(x["i"]): int(x["f0"]) for x in (d["words"] if isinstance(d, dict) else d)}
        return _W.get(i, default)
    except Exception:
        return default

# ============================================================================================================================
# 14: DOORSILL_LOW - from the step stone outside the open door: the paired straw sandals near, him lying inside, day -> dusk
# ============================================================================================================================
S14_L = (-.2, -.45, .85); S14_RD = (-.3, -1, 0)
def straw_sandal(p, x, y, w, L, rd=None, ang=0.0, seed=0):
    """a jipsin (woven straw sandal) seen from above-front: a boat-shaped sole with a raised woven rim and a toe loop, weave lines"""
    h = w * .42; a = ang
    o = [(x - w * .5, y), (x - w * .42, y - h * .5), (x - w * .1, y - h * .62), (x + w * .3, y - h * .55), (x + w * .5, y - h * .15),
         (x + w * .48, y + h * .2), (x + w * .2, y + h * .42), (x - w * .25, y + h * .4), (x - w * .48, y + h * .2)]
    if a: o = [(x + (px - x) * math.cos(math.radians(a)) - (py - y) * math.sin(math.radians(a)),
                y + (px - x) * math.sin(math.radians(a)) + (py - y) * math.cos(math.radians(a))) for px, py in o]
    shp = spline(o, t=.6)
    m = form(p, shp, PAL["sandal"], light=L, shade="#7a5a30", core=.0, grad=.6, rim="#ffe8b0", rim_dir=rd, rim_px=6, ink=8, R=h * .5)
    cm = m.full()
    inner = spline([((px - x) * .72 + x, (py - y) * .66 + y - h * .06) for px, py in o], t=.6)
    p.multiply(inner, (.62, .5, .38), alpha=.8, blur=3)
    r = np.random.default_rng(seed)
    for k in range(int(w / 9)):               # the weave: short crossing strokes along the sole
        t = k / (w / 9.0); xx = x - w * .42 + w * .84 * t
        p.stroke([(xx - 5, y - h * .35), (xx + 5, y + h * .3)], 3, 2, "#6a4a22", alpha=.55, clip=cm, taper=(.2, .2))
    for k in range(4):
        p.stroke([(x - w * .45, y - h * .3 + k * h * .2), (x + w * .45, y - h * .3 + k * h * .2 + r.uniform(-4, 4))], 2, 2, "#e8cc8a", alpha=.35, clip=cm)
    p.stroke([(x + w * .3, y - h * .4), (x + w * .42, y - h * .75), (x + w * .5, y - h * .3)], 7, 6, "#b08a4a")      # the toe loop
    return m

def stone_step(p, quad, L, seed=0):
    m = p.flat(poly(quad), PAL["stone_grey"]); cm = m.full()
    B.tex(p, cm, k=.3, seed=seed, tint=(1, 1, 1.03))
    r = np.random.default_rng(seed)
    for _ in range(260):                     # granite: dark and light flecks
        x, y = r.uniform(quad[3][0], quad[2][0]), r.uniform(quad[0][1], quad[3][1])
        p.flat(ellipse(x, y, r.uniform(1.5, 4), r.uniform(1.5, 3)), r.choice(["#3e3e44", "#c8c8cc", "#5a5a60"]), alpha=r.uniform(.3, .7), clip=cm)
    p.ink(poly(quad), 8, mix(PAL["stone_dark"], "#140c10", .5))
    return cm

def _s14_build(dusk=0, blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.0
    tod = "dim_grey" if dusk else "day_grey"
    # inside: the far wall with a small paper window (cool), the floor beyond the sill barely seen (the lens is below the room floor)
    an = B.room_eye(back, 960, (540, 900), door=(620, 330, 900, 700), tod=tod, seed=14, sheet=(30, 10), screen=(80, 380, 420, 950))
    # the mat and the quilt seen from the foot end, just above the sill
    B.yo_mat(back, [(80, 905), (1000, 900), (1010, 1010), (70, 1015)], S14_L, S14_RD, seed=14)
    hx, hy, r = 600, 730, 120
    B.begae(fig, hx + 60, hy + r * .9, 150, 70, S14_L, S14_RD, cap_side=1, seed=14)
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(-.1, -.7), lid=.3)
    lying(fig, hx, hy, r, 70, -45, 10, spec, S14_L, S14_RD, sid=14, clip_r=1.3)
    B.quilt_cover(fig, [(hx - 90, hy + 70), (hx - 260, hy + 40), (hx - 420, hy + 80), (90, 860), (60, 1010), (720, 1012), (hx + 40, 950),
                        (hx + 20, hy + 120)], S14_L, S14_RD, ink=8, R=140, seed=141,
                  seams=[[(150, 960), (520, 940)], [(330, 880), (350, 1005)]], ridge=[(hx - 80, hy + 80), (200, 860)])
    # the sill (a heavy timber across the frame) and the door posts, then the step stone and the sandals, near
    sill = poly([(-30, 1000), (W + 30, 990), (W + 30, 1105), (-30, 1110)])
    form(front, sill, mix(PAL["lattice"], "#000000", .2), light=(0, -.5, .8), core=None, grad=.6, ink=9, R=30)
    grain_cm = rast(sill).full()
    B.grain_lines(front, grain_cm, (-30, 995, W + 30, 1110), 6, "#1e140c", seed=141, alpha=.45)
    for (x0, x1) in ((-30, 70), (1000, 1110)):
        post = box_(x0, -30, x1, 1105)
        form(front, post, mix(PAL["lattice"], "#000000", .35), light=(0, -.3, .8), core=None, ink=9, R=30)
        B.grain_lines(front, rast(post).full(), (x0, -30, x1, 1105), 3, "#1a100a", seed=x0 + 50, vertical=True, alpha=.4)
    stone = stone_step(front, [(-40, 1110), (W + 40, 1105), (W + 40, H + 40), (-40, H + 40)], S14_L, seed=142)
    front.multiply(box_(-40, 1105, W + 40, 1200), (.35, .33, .4), alpha=.75, blur=20)      # the sill's shadow on the stone
    front.multiply(box_(-40, 1250, W + 40, 1460), (.55, .56, .68), alpha=.5, blur=40)     # the band: the step's edge in shade
    for (x, y, a, sd) in ((300, 1640, -6, 1), (560, 1655, 5, 2)):
        front.multiply(ellipse(x + 10, y + 50, 190, 50), (.3, .28, .34), alpha=.7, blur=14)
        straw_sandal(front, x, y, 330, S14_L, S14_RD, ang=a, seed=sd)
    if dusk:
        front.multiply(box_(-40, -40, W + 40, H + 40), (.62, .66, .86), alpha=.42)
        dark_lift(back, (-40, -40, W + 40, 760), seed=141)
    dg = door_glow(an, tod, .6)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(540, 1500, 900, (1, .9, .75) if not dusk else (.6, .7, 1.0), .18)],
               haze=[(0, 950, "#c8d4e8", .05)], vig=.28, vig_col=(.05, .05, .07), bloom=(.82, .2, (.9, .94, 1.0)))
    layers = [(back, dict(blur=2.0)), (fig, {}), (front, {})]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .75)]

def _s14_draw(c, f, st, S, name):
    blend_draw(c, S, "a", "b", light_val(st, "dusk", f, 1.0 if f >= 1350 else 0.0))

register(14, _s14_build, [("a", dict(dusk=0)), ("b", dict(dusk=1))], draw=_s14_draw, median=30, drift=(0.0, -.2), deep=.03, neutral=1.0)


# ============================================================================================================================
# 15 / 24: SOBAN_LOW - at tray height: the porridge near, his head beyond (15 turned away to the wall; 24 the reverse, thinner)
# ============================================================================================================================
S15_L = (-.45, -.5, .7); S15_RD = (-1, -.4, 0)
def _s15_build(blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.05
    tod = "day_grey"
    an = B.room_eye(back, 860, (520, 640), door=(-60, 160, 300, 860), tod=tod, seed=15, sheet=(28, 12), screen=(520, 240, 1100, 860))
    hx, hy, r = 400, 640, 190
    B.yo_mat(back, [(-60, 880), (900, 860), (920, 980), (-60, 1000)], S15_L, S15_RD, seed=15)
    B.begae(fig, hx - 60, hy + r * .92, 230, 95, S15_L, S15_RD, cap_side=-1, seed=15)
    lying(fig, hx, hy, r, -76, 128, 4, MC.HSPEC(eyes="open", mouth="flat", lid=.35), S15_L, S15_RD, sid=15, clip_r=1.35)
    B.quilt_cover(fig, [(hx + 130, hy + 110), (hx + 330, hy + 40), (760, hy + 60), (1140, hy + 120), (1140, 1010), (hx - 60, 1000),
                        (hx + 40, hy + 160)], S15_L, S15_RD, ink=9, R=150, seed=151, seams=[[(hx + 150, 900), (1100, 880)]])
    # the soban and the bowl, sharp, near right
    B.soban_tray(front, 790, 1060, 700, .2, S15_L, S15_RD, leg_h=520, seed=15)
    B.porridge_bowl(front, 770, 1010, 340, .26, S15_L, S15_RD, seed=15)
    floor_shadow(back, 1150, k=.65)
    dg = door_glow(an, tod)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(770, 960, 260, (1, .95, .85), .12)], haze=[(0, 860, "#c8d4e8", .06)], vig=.26,
               vig_col=(.05, .05, .07), bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=2.4)), (fig, dict(blur=.8)), (front, {})]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .75), ("front", .7)]

def _s15_live(c, f, st):
    B.steam(c, f, 770, 990, h=320, n=4, alpha=.3, seed=15, w=30)

register(15, _s15_build, [("a", {})], live=_s15_live, median=30, drift=(-.15, 0.0), deep=.03, neutral=1.0)


S24_L = (.45, -.5, .7); S24_RD = (1, -.4, 0)
def _s24_build(dim=0, blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.05
    tod = "dark_cool" if dim else "dim_grey"
    an = B.room_eye(back, 860, (560, 640), door=(780, 150, 1150, 860), tod=tod, seed=24, sheet=(28, 12), screen=(-40, 240, 520, 860))
    if dim:   # (flat gate) the dark cool wall above the screen keeps some plaster: a cool lift and paint variation
        back.add(box_(-40, -40, W + 40, 300), (.2, .22, .3), alpha=.5, blur=80)
        mw = np.zeros((H, W), np.float32); mw[:320] = 1; B.tex(back, cv2.GaussianBlur(mw, (0, 0), 20), k=.3, seed=241)
    hx, hy, r = 640, 680, 165
    B.yo_mat(back, [(160, 870), (1140, 880), (1140, 1000), (140, 990)], S24_L, S24_RD, seed=24)
    B.begae(fig, hx + 70, hy + r * .9, 220, 90, S24_L, S24_RD, cap_side=1, seed=24)
    spec = MC.HSPEC(eyes="closed" if blink else "half", mouth="flat", lid=.6, look=(0, -.4))
    an_ = lying(fig, hx, hy, r, 74, -48, 8, spec, S24_L, S24_RD, sid=24, clip_r=1.3)
    # the quilt lies flatter now over a thinner body; the jupan's edge on his chest
    B.quilt_cover(fig, [(hx - 120, hy + 90), (hx - 300, hy + 120), (200, hy + 150), (130, 1000), (hx + 120, 1000), (hx + 40, hy + 160)],
                  S24_L, S24_RD, ink=9, R=110, seed=241, seams=[[(200, 930), (hx + 60, 935)]])
    jupan(fig, hx - 250, hy + 135, 260, -14, S24_L, S24_RD, years=2, months=10)
    B.soban_tray(front, 290, 1060, 640, .2, S24_L, S24_RD, leg_h=500, seed=24)
    B.porridge_bowl(front, 300, 1015, 320, .26, S24_L, S24_RD, seed=24, skin=True, spoon=True)
    floor_shadow(back, 1150, k=.7)
    dg = door_glow(an, tod)
    Lp = B.lit(core=dg["core"], glows=dg["glow"], haze=[(0, 860, "#b8c4dc", .06)], vig=.32, vig_col=(.04, .04, .06), bloom=(.82, .2, (.9, .94, 1.0)))
    layers = [(back, dict(blur=2.4)), (fig, dict(blur=.6)), (front, {})]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .75), ("front", .7)]

def _s24_draw(c, f, st, S, name):
    d = light_val(st, "dim", f, 0.0); bl = "_bl_old" if is_blink(st, "old", f) else ""
    blend_draw(c, S, "a" + bl if ("a" + bl) in S else "a", "b", d)

register(24, _s24_build, [("a", dict(dim=0)), ("b", dict(dim=1))], draw=_s24_draw,
         jobs=[(dict(dim=0), {"a": "full"}), (dict(dim=1), {"b": "full"}), (dict(dim=0, blink="old"), {"a_bl_old": "full"})], median=27, drift=(.15, 0.0), deep=.03, neutral=1.0)


# ============================================================================================================================
# 16: OTS_SON - over the kneeling son's right shoulder; the old man's face on the pillow beyond, lips shut
# ============================================================================================================================
S16_L = (.35, -.5, .75); S16_RD = (.6, -1, 0)
def _s16_build(talk=1, mouth="talk", blink=None):
    back, fig, near = Plane(), Plane(), Plane(); fig.ink_k = 1.05; near.ink_k = 1.2
    tod = "day_grey"
    an = B.room_eye(back, 860, (620, 700), door=(380, -40, 980, 820), tod=tod, seed=16, sheet=(28, 12))
    hx, hy, r = 640, 660, 150
    B.yo_mat(back, [(-60, 860), (1140, 850), (1140, 990), (-60, 1000)], S16_L, S16_RD, seed=16)
    B.begae(fig, hx + 70, hy + r * .92, 210, 85, S16_L, S16_RD, cap_side=1, seed=16)
    spec = MC.HSPEC(eyes="closed" if blink == "old" else "open", mouth="flat", look=(.1, -.8), lid=.35)
    lying(fig, hx, hy, r, 76, -45, 4, spec, S16_L, S16_RD, sid=16, clip_r=1.3)
    B.quilt_cover(fig, [(hx - 110, hy + 80), (hx - 300, hy + 40), (hx - 520, hy + 90), (-60, hy + 120), (-60, 1000), (hx + 60, 1000),
                        (hx + 10, hy + 150)], S16_L, S16_RD, ink=9, R=130, seed=161, seams=[[(80, 900), (hx, 905)]])
    # the son: over-the-shoulder rear three-quarter in the near lower left (cheek, ear, brow end, topknot, headband), soft warm lamp side
    spec_s = MC.HSPEC(eyes="open", mouth="talk" if mouth == "talk" else "flat", brows="sad", look=(.6, -.2))
    son(near, 190, 1005, 235, 98, -5, spec_s, (-.6, -.3, .7), (-1, -.2, 0), pose="kneel", bottom=4.0, arms=[])
    near.multiply(box_(-60, 1260, 700, H + 40), (.5, .44, .48), alpha=.6, blur=50)       # his jacket in shadow through the band
    dg = door_glow(an, tod)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(-80, 1300, 520, (1, .7, .38), .35)], haze=[(0, 860, "#c8d4e8", .06)], vig=.26,
               vig_col=(.05, .05, .07), bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=2.4)), (fig, {}), (near, dict(blur=1.2))]
    return layers, Lp, np.maximum(fig.a, near.a), dict(back=back, fig=fig, near=near), [("fig", .75), ("near", .75)]

def _s16_draw(c, f, st, S, name):
    w0 = swap_frame(st, "son", "ots_wait", 1528)
    if f >= w0: nm = "wait"
    else:
        m = str(act(st, "son").get("mouth") or "")
        nm = ("talk" if m in ("open", "talk", "o", "aa", "ee") else "shut") if m else ("talk" if (f // 6) % 2 == 0 else "shut")
    if is_blink(st, "old", f) and nm + "_bl" in S: nm = nm + "_bl"
    B.put(c, S[nm])

register(16, _s16_build, [("talk", dict(mouth="talk")), ("shut", dict(mouth="shut")), ("wait", dict(mouth="wait")),
                          ("talk_bl", dict(mouth="talk", blink="old")), ("shut_bl", dict(mouth="shut", blink="old")),
                          ("wait_bl", dict(mouth="wait", blink="old"))], draw=_s16_draw, median=30, drift=(0.0, -.2), deep=.03, neutral=1.0)


# ============================================================================================================================
# 17: FAMILY_HIGH - from high above the screen: the mat diagonal, the family kneeling round him; on 'begged' they lean in
# ============================================================================================================================
S17_L = (-.5, -.55, .7); S17_RD = (-1, -.5, 0)
def _s17_build(lean=0, blink=None):
    back, fig, fam = Plane(), Plane(), Plane(); fig.ink_k = 1.0; fam.ink_k = 1.05
    tod = "day_grey"
    an = B.room_eye(back, 120, (540, -2600), door=(620, -400, 1100, 110), tod=tod, seed=17, sheet=(14, 16), floor_span=(-700, 1780))
    # the mat diagonal: from upper left to lower right; the old man's head near the top, face up
    mat_ = [(150, 520), (640, 330), (1180, 1150), (700, 1420)]
    B.yo_mat(back, mat_, S17_L, S17_RD, seed=17)
    back.multiply(poly([(120, 560), (700, 1460), (760, 1520), (140, 640)]), (.4, .38, .48), alpha=.6, blur=24)
    hx, hy, r = 470, 640, 110
    B.begae(fig, hx - 40, hy - 95, 165, 70, S17_L, S17_RD, cap_side=-1, seed=17, ang=-22)
    lying(fig, hx, hy, r, -24, 0, 0, MC.HSPEC(eyes="open", mouth="flat", look=(0, 0), lid=.3), S17_L, S17_RD, sid=17, clip_r=1.25)
    B.quilt_cover(fig, [(hx - 100, hy + 80), (hx + 90, hy + 20), (hx + 260, hy + 210), (960, 1080), (1000, 1250), (760, 1320),
                        (560, 1050), (hx - 40, 860), (hx - 130, hy + 140)], S17_L, S17_RD, ink=9, R=200, seed=171,
                  seams=[[(hx - 30, hy + 200), (hx + 200, hy + 160)], [(560, 960), (800, 900)], [(680, 1180), (920, 1110)]],
                  ridge=[(hx, hy + 120), (850, 1100)])
    k = 1.0 if lean else 0.0
    # the daughter-in-law at the left with the spoon, the son at the right, the girl at the mat's foot holding the quilt's edge
    dil(fam, 230 + 30 * k, 420 + 25 * k, 118, 30, 30, MC.HSPEC(eyes="open", mouth="open" if lean else "flat", brows="sad", look=(.6, .5)),
        S17_L, S17_RD, pose="kneel", bottom=4.2, arms=[])
    son(fam, 840 - 30 * k, 400 + 25 * k, 122, -32, 30, MC.HSPEC(eyes="open", mouth="open" if lean else "flat", brows="sad", look=(-.6, .5)),
        S17_L, S17_RD, pose="kneel", bottom=4.2, arms=[])
    girl(fam, 470 + 10 * k, 1130 - 20 * k, 86, 10, 35, MC.HSPEC(eyes="open", mouth="flat", brows="sad", look=(0, -.6)), S17_L, S17_RD,
         pose="kneel", bottom=3.6, arms=[])
    B.porridge_bowl(fam, 300 + 30 * k, 820, 70, .55, S17_L, S17_RD, spoon=False, seed=17)
    floor_shadow(back, 1240, k=.6)
    Lp = B.lit(glows=[(-60, 260, 700, (1, .72, .4), .4), (900, -40, 700, (.85, .9, 1.0), .35)], haze=[(0, 700, "#c8d4e8", .04)], vig=.3,
               vig_col=(.05, .05, .07), bloom=(.8, .25, (1, .9, .75)))
    layers = [(back, dict(blur=1.2)), (fig, {}), (fam, {})]
    return layers, Lp, np.maximum(fig.a, fam.a), dict(back=back, fig=fig, fam=fam), [("fig", .75), ("fam", .78)]

def _s17_pick(st, f):
    return ladder_state(st, f, [("son", "kneel_lean", 1643, "b")], "a")

register(17, _s17_build, [("a", dict(lean=0)), ("b", dict(lean=1))], pick=_s17_pick, median=32, drift=(0.0, .2), deep=.03, neutral=1.0)


# ============================================================================================================================
# 18: MAT_LOW_FACE - his face big at the right; beyond, soft, the family rises and goes; on 'worked' the door slides shut
# ============================================================================================================================
S18_L = (-.45, -.5, .72); S18_RD = (-1, -.6, 0)
def _s18_build(door=1.0, blink=None):
    """door: 1 open (the family at it, leaving), 0 shut (the light a strip across his eyes)"""
    back, fam, fig = Plane(), Plane(), Plane(); fig.ink_k = 1.15; fam.ink_k = .7
    tod = "day_grey" if door > .5 else "dim_grey"
    an = B.room_eye(back, 760, (420, 640), door=(80, 70, 560, 760), door_open=door * .95, tod="day_grey" if door > 0 else "dim_grey",
                    seed=18, sheet=(28, 12), screen=(600, 160, 1140, 770))
    if door > .5:   # the family leaving through the door, soft (far plane)
        for (x, y, rr, yaw, kind) in ((260, 380, 62, 160, "son"), (420, 395, 58, 150, "dil"), (520, 470, 44, -30, "girl")):
            fn = dict(son=son, dil=dil, girl=girl)[kind]
            fn(fam, x, y, rr, yaw, 0, MC.HSPEC(eyes="open", mouth="flat", brows="sad", look=(.5, 0)), S18_L, S18_RD, pose="stand", bottom=5.5, arms=[])
    hx, hy, r = 700, 790, 255
    B.yo_mat(fig, [(-60, 1000), (1140, 990), (1140, 1150), (-60, 1160)], S18_L, S18_RD, seed=18)
    B.begae(fig, hx + 110, hy + r * .92, 320, 125, S18_L, S18_RD, cap_side=1, seed=18)
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(-.2, -.6), lid=.3)
    lying(fig, hx, hy, r, 72, -50, 2, spec, S18_L, S18_RD, sid=18, clip_r=1.3)
    B.quilt_cover(fig, [(hx - 190, hy + 110), (hx - 420, hy + 60), (-60, hy + 60), (-60, H + 40), (1140, H + 40), (1140, 1500), (hx + 60, 1260), (hx - 60, hy + 230)],
                  S18_L, S18_RD, ink=11, R=320, seed=181, seams=[[(-40, 1250), (hx - 80, 1120)], [(-40, 1600), (900, 1560)], [(300, 900), (420, 1900)]],
                  ridge=[(-40, hy + 120), (hx - 160, hy + 160)])
    fig.multiply(box_(-60, 1100, 1140, H + 40), (.5, .48, .58), alpha=.5, blur=90)
    floor_shadow(back, 1150, k=.65)
    if door < .5:   # the light narrows to one strip across his eyes (the door left a hand's width open)
        fig.multiply(box_(-60, -40, W + 60, H + 40), (.62, .64, .78), alpha=.55)
        fig.add(poly([(380, hy - 70), (1140, hy - 120), (1140, hy - 20), (380, hy + 10)]), "#dfe6f2", alpha=.38, blur=14)
    dg = door_glow(an, tod, 1.0 if door > .5 else .4)
    Lp = B.lit(core=dg["core"], glows=dg["glow"], haze=[(0, 760, "#c8d4e8", .07)], vig=.28, vig_col=(.05, .05, .07), bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=3.0)), (fam, dict(blur=5.0)), (fig, {})]
    return layers, Lp, fig.a, dict(back=back, fam=fam, fig=fig), [("fig", .75)]

def _s18_draw(c, f, st, S, name):
    f0 = swap_frame(st, "door", "shut", 1729)
    # (ghost scan) the door slides in drawings on a latch, the family gone behind it: never a dissolve
    nm = seq_draw(c, S, [(st["f0"], "open"), (f0 - 3, "mid"), (f0, "half"), (f0 + 3, "near"), (f0 + 6, "shut")], f, n=0)
    if nm == "shut" and is_blink(st, "old", f): B.put(c, S["shut_bl_old"])

register(18, _s18_build, [("open", dict(door=1.0)), ("mid", dict(door=.7)), ("half", dict(door=.45)), ("near", dict(door=.2)), ("shut", dict(door=0.0))], draw=_s18_draw,
         jobs=[(dict(door=1.0), {"open": "full"}), (dict(door=.7), {"mid": "full"}), (dict(door=.45), {"half": "full"}), (dict(door=.2), {"near": "full"}), (dict(door=0.0), {"shut": "full"}),
               (dict(door=0.0, blink="old"), {"shut_bl_old": "full"})],
         median=30, drift=(0.0, -.2), deep=.03, neutral=1.0)


# ============================================================================================================================
# 19: FLOOR_SIDE again (13's lens, a little wider): the days cycle across the floor - day, night (the oil lamp), day
# ============================================================================================================================
def _s19_build(phase="day", blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.1
    tod = {"day": "day_grey", "dusk": "dim_grey", "night": "night_lamp"}[phase]
    an = floor_side_set(back, tod, seed=19)
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(.2, -.6), lid=.4)
    floor_side_bed(back, fig, front, S13_L, S13_RD, tod, chin=1.0, sid=19, spec=spec)
    floor_shadow(back, 1250, k=.55)
    glows = []
    if phase == "night":   # the oil lamp on the soban at the left, a warm low key; the room blue
        B.oil_lamp(front, 140, 1180, 60, S13_L)
        glows = [(140, 1090, 520, (1, .62, .3), .55), (140, 1090, 160, (1, .8, .5), .6)]
        back.multiply(box_(-40, -40, W + 40, H + 40), (.55, .6, .82), alpha=.45)
        fig.multiply(box_(-40, -40, W + 40, H + 40), (.7, .72, .9), alpha=.35)
        dark_lift(back, (-40, -40, W + 40, H + 40), col=(.14, .15, .24), seed=191)
        dark_lift(back, (-40, -40, W + 40, 600), col=(.16, .17, .28), a=.7, seed=193, k=.4)
        dark_lift(front, (-40, 1150, W + 40, H + 40), col=(.1, .1, .16), a=.35, seed=192)
    dg = door_glow(an, tod, .9 if phase != "night" else .5)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + glows, haze=[(0, 900, "#c8d4e8" if phase != "night" else "#5a6890", .06)], vig=.28,
               vig_col=(.05, .05, .07), bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=1.8)), (fig, {}), (front, dict(blur=6.0))]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .78), ("front", .8)]

def _s19_draw(c, f, st, S, name):
    sw = light_val(st, "sweep", f, 0.0)            # the beats: 0 day, .5 night (the oil lamp), 1 day again, in 20 f
    v = 1.0 - abs(1.0 - 2.0 * sw)
    bl = "_bl_old" if is_blink(st, "old", f) else ""
    if v <= .5: blend_draw(c, S, "day" + bl if "day" + bl in S else "day", "dusk", v * 2)
    else: blend_draw(c, S, "dusk", "night", (v - .5) * 2)

register(19, _s19_build, [("day", dict(phase="day")), ("dusk", dict(phase="dusk")), ("night", dict(phase="night"))], draw=_s19_draw,
         jobs=[(dict(phase="day"), {"day": "full"}), (dict(phase="dusk"), {"dusk": "full"}), (dict(phase="night"), {"night": "full"}),
               (dict(phase="day", blink="old"), {"day_bl_old": "full"})],
         median=30, drift=(0.0, -.15), deep=.03, neutral=1.0)


# ============================================================================================================================
# 20: HANDS_HIGH - high over his chest: his two ball hands bring the jupan in from the right and lay it on his chest, then fold on it
# ============================================================================================================================
S20_L = (-.4, -.6, .7); S20_RD = (-1, -.6, 0)
S20_JUPAN = (540, 880, 470)
def _s20_hands(p, jx, jy, w, ang, fold, L, rd):
    """the jupan and the two ball hands: fold=0 carrying it in by its two ends, fold=1 laid flat with the hands folded on its lower edge"""
    jupan(p, jx, jy, w, ang, L, rd, years=3, months=0)
    if fold:
        for (dx, dy, a) in ((-.12, .26, 120), (.1, .3, 70)):
            sleeve_hand(p, jx + dx * w, jy + dy * w, w * .1, L, rd, ang=a)
    else:
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        for s_ in (-1, 1):
            x = jx + s_ * w * .5 * ca; y = jy + s_ * w * .5 * sa
            sleeve_hand(p, x, y + w * .05, w * .1, L, rd, ang=20 if s_ > 0 else 150)

def _s20_build(part="all", blink=None):
    back, fig, hands = Plane(), Plane(), Plane(); fig.ink_k = 1.05; hands.ink_k = 1.1
    tod = "day_grey"
    an = B.room_eye(back, -200, (540, -3200), tod=tod, seed=20, sheet=(10, 12), floor_span=(-300, 1380))
    B.yo_mat(back, [(60, -40), (1020, -40), (1060, H + 40), (20, H + 40)], S20_L, S20_RD, seed=20)
    hx, hy, r = 540, 360, 150
    MC.begae(fig, hx, hy - 110, 420, 0, S20_L, S20_RD, view="top")
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(0, .8), lid=.45)
    lying(fig, hx, hy, r, 0, 0, 25, spec, S20_L, S20_RD, sid=20, clip_r=1.25)
    B.quilt_cover(fig, [(hx - 170, hy + 120), (hx, hy + 150), (hx + 170, hy + 120), (980, 700), (1060, H + 40), (20, H + 40), (100, 700)],
                  S20_L, S20_RD, ink=10, R=320, seed=201, seams=[[(140, 1000), (540, 1030), (940, 1000)], [(120, 1500), (540, 1540), (960, 1500)],
                                                                   [(330, 560), (300, 1900)], [(750, 560), (780, 1900)]],
                  ridge=[(540, 560), (540, 1600)])
    fig.multiply(box_(-40, 1150, W + 40, H + 40), (.42, .42, .56), alpha=0.37, blur=90)
    fig.add(ellipse(1000, 1650, 320, 420), "#ffb070", alpha=.14, blur=120)      # warm bounce on the quilt's far corner (flat gate)
    if part == "fold":
        _s20_hands(hands, S20_JUPAN[0], S20_JUPAN[1], S20_JUPAN[2], 0, 1, S20_L, S20_RD)
    elif part == "carry":
        _s20_hands(hands, 540, 880, S20_JUPAN[2], 0, 0, S20_L, S20_RD)
    Lp = B.lit(glows=[(540, -120, 760, (.88, .92, 1.0), .4)], haze=[(0, 500, "#c8d4e8", .05)], vig=.2, vig_col=(.05, .05, .07),
               bloom=(.8, .25, (.9, .94, 1.0)))
    layers = [(back, dict(blur=2.0)), (fig, {}), (hands, {})]
    return layers, Lp, np.maximum(fig.a, hands.a), dict(back=back, fig=fig, hands=hands), [("fig", .75), ("hands", .8)]

def _s20_draw(c, f, st, S, name):
    f1 = swap_frame(st, "jupan", "on_chest", 1915)
    if f >= f1: B.put(c, S["fold_bl"] if is_blink(st, "old", f) else S["fold"]); return
    B.put(c, S["base"])
    t = ease_out(min(1.0, max(0.0, (f - st["f0"]) / float(max(1, f1 - st["f0"])))))
    x = lerp(560, 0, t); y = lerp(160, 0, t); rot = lerp(-24, 0, t)          # in from the right edge, turning flat
    B.put(c, S["carry"], x, y, rot=rot, about=(540, 880))

register(20, _s20_build, [("base", {})], draw=_s20_draw, median=30, drift=(0.0, .2), deep=.03, neutral=1.0,
         jobs=[(dict(), {"base": "full"}), (dict(part="fold"), {"fold": "full"}), (dict(part="fold", blink="old"), {"fold_bl": "full"}), (dict(part="carry"), {"carry": ("hands", None, ())})])


# ============================================================================================================================
# 21-23: BED_TOPDOWN = TOPDOWN_LOCK (4's lens and placement): straight down, dead straight in bed, the jupan on his chest, the countdown
# ============================================================================================================================
S21_L = (.25, -.3, .9); S21_RD = (1, -.2, 0)          # the door at the right of frame: light from the right, slightly from the head end
# (lead review of sheet B) TOPDOWN_LOCK at phone size made the face 20% and the jupan 15% of the width: the countdown is the gag, so G3
# is pushed in: face ~37% at y 270-670, the jupan across his chest ~56% at y ~830-1040, his hands on it. Locked, no push in the shot.
S21_LOCK = ((540, 470), 200, (540, 925), .39)      # (critic MAJ-05) w 420: x 330-750, y ~752-1098; face y 270-670; band clear      # A's redrawn jupan is ~.8 w tall: w 345 -> y ~790-1060 (lead: w 300-360)
S21_DIM = {21: 1.0, 22: .9, 23: .8}                    # dimmer each line (linear light share of shot 21)
S21_BOWL = {21: (985, 1560, 12, 1.0), 22: (990, 1580, -18, 1.0), 23: (980, 1550, 30, 1.0)}   # a fresh bowl each line: (x, y, spoon turn, steam)

_MOVED = {}
def moved_beads(x, y, w, ang, s0, s1, tilt=0.0):
    """(critic MAJ-05) the beads that move between two jupan states, read off A's own bead anchors: [(x, y)] in their NEW place"""
    key = (x, y, w, ang, tuple(s0), tuple(s1), tilt)
    if key not in _MOVED:
        a = MC.jupan(Plane(), x, y, w, ang, state=MC.jupan_state(*s0), tilt=tilt) or {}
        b = MC.jupan(Plane(), x, y, w, ang, state=MC.jupan_state(*s1), tilt=tilt) or {}
        bb = b.get("beads") or []
        idx = [k for k, (p_, q) in enumerate(zip(a.get("beads") or [], bb)) if math.hypot(p_[0] - q[0], p_[1] - q[1]) > 2]
        _MOVED[key] = dict(pts=[(bb[k][0], bb[k][1]) for k in idx], hi=[(k // 5, k % 5) for k in idx], beam=b.get("beam"), beads=bb)
    return _MOVED[key]

def clack_at(p, info):
    """A's bead_clack above the beam at each moved rod (lead: 6 frames from the spoken frame, with the hi= ring)"""
    bm = info.get("beam"); bb = info.get("beads") or []
    for rod in sorted(set(r_ for r_, b_ in info["hi"])):
        x = bb[rod * 5][0] if len(bb) > rod * 5 else None
        if x is not None and bm: MC.bead_clack(p, x, bm[0][1] - 46, 30)

def bead_hi(c, f, f0, pts, bw, n=6):
    """(critic MAJ-05 / lead) the moved bead(s) flash: a warm ring for n frames from f0, fading; two clack ticks (f0 and f0+3, 2 f each)"""
    if not (f0 <= f < f0 + n): return
    k = 1.0 - (f - f0) / float(n)
    for (x, y) in pts:
        pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(4.0, bw * .09), Color=skia.Color4f(1, .8, .35, .9 * k))
        c.drawOval(skia.Rect.MakeXYWH(x - bw * .62, y - bw * .36, bw * 1.24, bw * .72), pt)
        glow = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .85, .45, .35 * k)); glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bw * .2))
        c.drawOval(skia.Rect.MakeXYWH(x - bw * .6, y - bw * .34, bw * 1.2, bw * .68), glow)
        if f - f0 in (0, 1, 3, 4):
            tk = skia.Paint(AntiAlias=True, StrokeWidth=max(3.0, bw * .06), Color=skia.Color4f(1, 1, .95, .95), StrokeCap=skia.Paint.kRound_Cap)
            for a in ((-150, -120) if f - f0 < 2 else (-60, -30)):
                ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
                c.drawLine(x + ca * bw * .75, y + sa * bw * .45, x + ca * bw * 1.05, y + sa * bw * .65, tk)

def finger(p, x0, y0, x1, y1, wd):
    """one finger coming in from the side (a skin capsule with an ink edge): the ball hand stays beside the jupan's end"""
    p.stroke([(x0, y0), (x1, y1)], wd + 7, wd + 7, "#2a2024", taper=(0, 0))
    p.stroke([(x0, y0), (x1, y1)], wd, wd, "#f6efe6", taper=(0, 0))
    p.flat(ellipse(x1 - 2, y1, wd * .55, wd * .55), "#f6efe6")

def mat_paint(back, x0, y0, x1, y1, seed=0, lines=3):
    """(flat gate) A's white yo seen from above clips to one tone: paint variation, a little below white, its quilting lines"""
    mm = np.zeros((H, W), np.float32); mm[max(0, y0):min(H, y1), max(0, x0):min(W, x1)] = 1; mm = cv2.GaussianBlur(mm, (0, 0), 8)
    B.tex(back, mm, k=.14, seed=seed, octaves=((6, 3, .45), (18, 8, .35), (50, 22, .2)))
    back.multiply(box_(x0, y0, x1, y1), (.88, .88, .91), alpha=1.0, blur=8)
    for i in range(lines):
        yy = y0 + (y1 - y0) * (i + 1) / (lines + 1.0)
        back.stroke([(x0 + 30, yy), (x1 - 30, yy + 6)], 4, 4, "#9a98a8", alpha=.45, blur=1.5)

def bed_topdown_set(back, fig, L, rd, sid, dim=1.0):
    (hx, hy), r, (jx, jy), pw = S21_LOCK
    # the floor paper straight down, the door's daylight falling across it from the right edge
    ft, fa = B.floor_tex(1080, 1920, seed=210, sheet=(4, 7))
    T = B.TOD["day_grey"]
    ft = ft * (T["wall"] * .75 + .25) * (C3(T["amb"]) * .35 + .65)
    B.warp_in(back, ft, fa, [(0, 0), (W, 0), (W, H), (0, H)])
    back.add(poly([(1180, 120), (1180, 1400), (640, 1650), (560, 60)]), T["key"], alpha=.32 * dim, blur=70)     # the door's light on the floor
    back.multiply(box_(-40, 1200, W + 40, H + 40), (.5, .52, .66), alpha=.55, blur=80)                          # the foot of the mat in shade
    # the yo, the begae above his head
    MC.mat(back, hx, 1000, 1000, 2100, 0, L, rd, view="top", pillow=False)
    mat_paint(back, hx - 500, 0, hx + 500, H, seed=211)
    back.multiply(ellipse(hx, hy - 40, 470, 300), (.8, .8, .88), alpha=.55, blur=90)         # the begae and his head shade the yo (flat gate)
    mt = np.zeros((H, W), np.float32); mt[:640, hx - 500:hx + 500] = 1
    B.tex(back, cv2.GaussianBlur(mt, (0, 0), 20), k=.2, seed=212, octaves=((5, 6, .45), (14, 16, .35), (40, 44, .2)))
    MC.begae(fig, hx, hy - r * .6, 640, 0, L, rd, view="top")
    return (hx, hy), r, (jx, jy), pw

def bed_topdown_body(fig, L, rd, sid, spec, blink=False):
    (hx, hy), r, (jx, jy), pw = S21_LOCK
    q = Plane(); q.ink_k = 1.05
    old_man(q, hx, hy, r, 0, 0, spec if not blink else dict(spec, eyes="closed"), L, rd, sid=sid, bottom=3.5, arms=[])
    # the quilt to the chin, down his body (his shoulders and chest a soft bulk under it, the feet two bumps at the foot)
    wq = r * 2.15
    o = [(hx - wq, hy + r * .9), (hx, hy + r * .78), (hx + wq, hy + r * .9), (hx + wq + 30, 1250), (hx + wq + 40, H + 60),
         (hx - wq - 40, H + 60), (hx - wq - 30, 1250)]
    B.quilt_cover(q, o, L, rd, ink=10, R=360, seed=211, shade=PAL["quilt_sh"],
                  seams=[[(hx - wq, 1250), (hx, 1262), (hx + wq, 1248)], [(hx - 200, hy + r * 1.1), (hx - 215, H)], [(hx + 200, hy + r * 1.1), (hx + 212, H)]],
                  ridge=[(hx, hy + r * 1.2), (hx, H)])
    q.flat(poly([(hx - wq, hy + r * .88), (hx + wq, hy + r * .88), (hx + wq + 4, hy + r * 1.1), (hx - wq - 4, hy + r * 1.1)]), "#f1ede4",
           clip=rast(spline(o, t=.6)).full())                       # the quilt's white cotton collar band at his chin
    MC.over(fig, q)
    return (hx, hy, r)

S21_COUNT = {21: ((2.7, 0), (3, 0)), 22: ((3, 0), (2, 11)), 23: ((2, 11), (2, 10))}     # (before, after) the flick
def bed_hands(p, L, rd, pose, sid, nudge=None, hi=False):
    """the jupan on his chest with his ball hands: pose 'fold' (both folded on its lower edge), 'flick' (the right hand up at the counted
    bead, one finger-less push), 'sweep' (the right arm across his chest, the hand at the far end of the rod)"""
    (hx, hy), r, (jx, jy), pw = S21_LOCK
    w = pw * W; st_ = dict(years=3, months=0)
    yrs = {21: (3, 0), 22: (2, 11), 23: (2, 10)}[sid]
    if pose == "fold": y_, m_ = {21: (2.7, 0), 22: (3, 0), 23: (2, 11)}[sid]       # before the move: 21's third bead not quite home
    else: y_, m_ = yrs
    if pose == "after": pose = "fold"
    mvi = moved_beads(jx, jy, w, 0, *S21_COUNT[sid])
    an = jupan(p, jx, jy, w, 0, L, rd, years=y_, months=m_, **(dict(hi=mvi["hi"]) if hi else {}))   # across his chest
    if hi: clack_at(p, mvi)
    bx0, by0, bx1, by1 = an.get("box") or (jx - w / 2, jy - w * .4, jx + w / 2, jy + w * .4)
    hr = r * .3
    hy_ = (by0 + by1) / 2 + hr * .4
    # (critic MAJ-05) the ball hands rest BESIDE the jupan's two ends, never over the beads
    sleeve_hand(p, bx0 - hr * .75, hy_, hr, L, rd, ang=150)
    sleeve_hand(p, bx1 + hr * .75, hy_, hr, L, rd, ang=30)
    if pose in ("flick", "sweep"):      # one finger in along the crossbeam to just beside the bead that moves
        beam = an.get("beam") or [(bx0, jy), (bx1, jy)]
        by_ = beam[0][1]
        mv = mvi["pts"]
        tx = max(q[0] for q in mv) if mv else jx
        finger(p, bx1 + hr * .2, by_, tx + w * .11, by_, max(12, w * .035))
    return an

def _s21_build(sid=21, pose="fold", blink=None, part="all", hi=False):
    back, fig, hands = Plane(), Plane(), Plane(); fig.ink_k = 1.05; hands.ink_k = 1.05
    dim = S21_DIM[sid]
    bed_topdown_set(back, fig, S21_L, S21_RD, sid, dim)
    spec = MC.HSPEC(eyes="open", mouth="flat", look=(0, 0), lid=.25, brows="calm")
    bed_topdown_body(fig, S21_L, S21_RD, sid, spec, blink=bool(blink))
    bx, by, sp, stm = S21_BOWL[sid]
    MC.soban(back, bx, by, 300, S21_L, S21_RD, view=.95, bowl=True, steam=0.0)
    bed_hands(hands, S21_L, S21_RD, pose, sid, hi=hi)
    Lp = B.lit(glows=[(1180, 700, 900, (.88, .92, 1.0), .35 * dim)], haze=[(0, 1920, "#c8d4e8", .03)], vig=.3, vig_col=(.05, .05, .07),
               bloom=(.82, .2, (.9, .94, 1.0)), motes=dict(box=(640, 100, 1080, 1500), n=50, seed=sid, col="#e8eef8", k=.4))
    layers = [(back, dict(blur=1.2)), (fig, {}), (hands, {})]
    return layers, Lp, np.maximum(fig.a, hands.a), dict(back=back, fig=fig, hands=hands), [("fig", .78), ("hands", .82)]

def _bed_draw(sid, swap_actor, swap_to, dflt, move):
    def draw(c, f, st, S, name):
        f0 = swap_frame(st, swap_actor, swap_to, dflt)
        fb = swap_frame(st, swap_actor, "bed_topdown_flat", f0 + move)
        if fb <= f0: fb = f0 + move
        nm = "fold"
        if f0 <= f < fb: nm = "move_hi" if f < f0 + 6 else "move"      # (lead/critic MAJ-05) A's hi= ring + clack for 6 f
        elif f >= fb: nm = "after"
        B.put(c, S[nm])
    return draw

def _bed_screen(c, f, st):
    """G3's only change besides the hands: the grey light steps up each line and drifts within it (beats `grey`)"""
    g = light_val(st, "grey", f, 0.0)
    screen_wash(c, (.80, .84, .92), .42 * g, desat=.55 * g)

def _s21_live_for(sid):
    bx, by, sp, stm = S21_BOWL[sid]
    (hx_, hy_), r_, (jx_, jy_), pw_ = S21_LOCK
    act_, to_, df_ = {21: ("old", "bed_topdown_flick", 1976), 22: ("old", "bed_topdown_sweep", 2121), 23: ("old", "bed_topdown_flick", 2271)}[sid]
    def live(c, f, st):
        B.steam(c, f, bx, by - 20, h=260, n=4, alpha=.22 * stm, seed=sid, w=26)
        motes(c, f, (640, 100, 1080, 1500), n=10, seed=sid, col=(.92, .95, 1.0), alpha=.4)
    return live

for _sid, _mv, _act, _to, _df, _n in ((21, "flick", "old", "bed_topdown_flick", 1984, 12), (22, "sweep", "old", "bed_topdown_sweep", 2114, 16),
                                     (23, "flick", "old", "bed_topdown_flick", 2266, 10)):
    _jobs = [(dict(sid=_sid, pose="fold"), {"fold": "full"}), (dict(sid=_sid, pose=_mv), {"move": "full"}),
             (dict(sid=_sid, pose=_mv, hi=True), {"move_hi": "full"}),
             (dict(sid=_sid, pose="after"), {"after": "full"})]
    register(_sid, _s21_build, [("fold", {})], draw=_bed_draw(_sid, _act, _to, _df, _n), live=_s21_live_for(_sid), median=31,
             fixed=(.03, 1.25), drift=(0.0, 0.0), deep=.03, neutral=1.0, jobs=_jobs, deps=(bed_topdown_set, bed_topdown_body, bed_hands), cam_lock=1.0,
             screen=_bed_screen)


# ============================================================================================================================
# 25: FACE_HIGH - high and close over the begae: the frail face, hollow cheeks, one slow blink; the darkest frame of the story
# ============================================================================================================================
S25_L = (-.3, -.6, .75); S25_RD = (-.6, -1, 0)
def _s25_build(blink=None):
    back, fig = Plane(), Plane(); fig.ink_k = 1.2
    tod = "dark_cool"
    ft, fa = B.floor_tex(1600, 1600, seed=250, sheet=(5, 5))
    ft = ft * .42 * (C3(B.TOD[tod]["amb"]) * .4 + .6)
    B.warp_in(back, ft, fa, [(-300, -200), (1400, -260), (1500, 2100), (-400, 2050)])
    hx, hy, r = 540, 700, 290
    B.begae(back, hx + 40, hy - r * .65, 560, 190, S25_L, S25_RD, cap_side=-1, seed=25, ang=-12)
    spec = MC.HSPEC(eyes="closed" if blink else "half", mouth="flat", lid=.62, look=(0, -.2), brows="sad")
    lying(fig, hx, hy, r, -12, 18, 22, spec, S25_L, S25_RD, sid=25, clip_r=1.2)
    q = Plane(); q.ink_k = 1.1
    B.quilt_cover(q, [(-60, hy + r * .95), (hx - 160, hy + r * .9), (hx + 200, hy + r * .86), (1140, hy + r * .95), (1140, H + 40), (-60, H + 40)],
                  S25_L, S25_RD, ink=11, R=300, seed=251, seams=[[(-40, 1500), (1120, 1480)]])
    jupan(q, hx + 60, 1050, 380, 6, S25_L, S25_RD, years=2, months=10)       # (A's jupan is now .8 w tall: w 380 -> 900-1200)
    q.multiply(box_(-60, 1000, W + 60, H + 40), (.36, .38, .5), alpha=0.46, blur=90)
    q.add(ellipse(560, 1760, 420, 260), "#d08050", alpha=.12, blur=120)      # a faint warm bounce low on the quilt (flat gate)
    mq = np.zeros((H, W), np.float32); mq[1000:] = 1
    B.tex(q, cv2.GaussianBlur(mq, (0, 0), 40) * np.clip(q.a, 0, 1), k=.5, seed=252, octaves=((5, 4, .45), (14, 10, .35), (40, 28, .2)))
    MC.over(fig, q)
    fig.multiply(box_(-60, -60, W + 60, H + 40), (.55, .58, .76), alpha=.68)     # the darkest frame of the story: the whole picture down a step
    back.multiply(box_(-60, -60, W + 60, H + 40), (.55, .58, .76), alpha=.6)
    Lp = B.lit(glows=[(hx + 200, -100, 820, (.78, .84, 1.0), .3)], haze=[(0, 600, "#9aa6c4", .05)], vig=.42, vig_col=(.03, .03, .05),
               bloom=(.85, .15, (.9, .94, 1.0)))
    layers = [(back, dict(blur=4.0)), (fig, {})]
    return layers, Lp, fig.a, dict(back=back, fig=fig), [("fig", .7)]

def _s25_draw(c, f, st, S, name):
    n = st["f1"] - st["f0"]; b0 = st["f0"] + int(n * .45)
    bl = blink_frames(st, "old")
    slow = (b0 <= f < b0 + 9) if not bl else (f in bl or any(b <= f < b + 9 for b in bl[::3]))
    B.put(c, S["bl" if slow else "a"])

register(25, _s25_build, [("a", {}), ("bl", dict(blink="old"))], draw=_s25_draw, median=24, drift=(0.0, .2), deep=.02, neutral=1.0,
         screen=lambda c, f, st: screen_wash(c, (.54, .57, .74), .36))     # the darkest frame of the story: one cool step down over everything


# ============================================================================================================================
# 27: DOOR_IN - from the mat's far end: his head low at the right; across the room the door slides open and the boy peeks in, warm
# ============================================================================================================================
S27_L = (-.4, -.5, .75); S27_RD = (-1, -.5, 0)
def _s27_build(door=0.0, blink=None):
    back, boyp, fig = Plane(), Plane(), Plane(); fig.ink_k = 1.15
    tod = "boy_day" if door > 0 else "dim_grey"
    an = B.room_eye(back, 1000, (460, 760), door=(150, 220, 640, 1000), door_open=door * .9, tod=tod, seed=27, sheet=(30, 12),
                    screen=(700, 330, 1140, 1010))
    if door > .6:     # the boy's face and shoulders in the gap, in a block of warm daylight (warm light from behind, cool fill)
        boy(boyp, 420, 600, 100, -30, 0, MC.HSPEC(eyes="open", mouth="o", look=(.6, .4), brows="up"), (.4, -.4, .7), (1, -.4, 0),
            bottom=4.0, arms=[], braid_side=1)
        cl = np.zeros((H, W), np.float32); x0 = 150 + (640 - 150) * (1 - door * .9); cl[:, int(x0):645] = 1; cl[1000:] = 0
        boyp.rgb *= cl[..., None]; boyp.a *= cl
        back.add(poly([(x0, 1000), (640, 1000), (900, 1500), (x0 + 120, 1500)]), "#ffd8a0", alpha=.45, blur=40)   # the daylight block on the floor
    hx, hy, r = 760, 950, 180
    B.yo_mat(fig, [(-60, 1090), (1140, 1080), (1140, 1240), (-60, 1250)], S27_L, S27_RD, seed=27)
    B.begae(fig, hx + 90, hy + r * .92, 250, 95, S27_L, S27_RD, cap_side=1, seed=27)
    spec = MC.HSPEC(eyes="closed" if blink else "half", mouth="flat", lid=.5, look=(-.6, -.4) if door > .6 else (0, -.5))
    lying(fig, hx, hy, r, 74, -48, 4, spec, S27_L, S27_RD, sid=27, clip_r=1.3)
    B.quilt_cover(fig, [(hx - 130, hy + 90), (hx - 360, hy + 70), (-60, hy + 120), (-60, 1260), (hx + 60, 1260), (hx - 20, hy + 180)],
                  S27_L, S27_RD, ink=10, R=140, seed=271, seams=[[(40, 1140), (hx - 60, 1150)]])
    fig.multiply(box_(-60, 1180, W + 60, H + 40), (.4, .42, .56), alpha=0.43, blur=90)
    floor_shadow(back, 1250, k=.7)
    dg = door_glow(an, tod, .9 if door > 0 else .6)
    Lp = B.lit(core=dg["core"], glows=dg["glow"], haze=[(0, 1000, "#e8d8c0" if door > 0 else "#b8c4dc", .06)], vig=.3, vig_col=(.04, .04, .06),
               bloom=(.78, .3, (1, .88, .66)))
    layers = [(back, dict(blur=2.0)), (boyp, dict(blur=.8)), (fig, {})]
    return layers, Lp, np.maximum(fig.a, boyp.a), dict(back=back, boy=boyp, fig=fig), [("fig", .75), ("boy", .8)]

def _s27_draw(c, f, st, S, name):
    f0 = swap_frame(st, "door", "open", 2647)
    # (critic MIN-03) latch swaps only: the door seen sliding in three drawings, then the boy is there (no dissolve, no ghost)
    seq_draw(c, S, [(st["f0"], "d0"), (f0 - 4, "d1"), (f0 - 2, "d2"), (f0 + 1, "d3"), (f0 + 4, "d4")], f, n=0)

register(27, _s27_build, [("d0", dict(door=0.0)), ("d1", dict(door=.25)), ("d2", dict(door=.5)), ("d3", dict(door=.78)), ("d4", dict(door=1.0))],
         draw=_s27_draw, deep_each=True, median=30, drift=(0.0, -.2), deep=.018, neutral=1.0)


# ============================================================================================================================
# 28: BOY_CLOSE - close on the boy in the doorway light; behind him through the door the yard and, far away, the pass
# ============================================================================================================================
S28_L = (.3, -.45, .8); S28_RD = (-.8, -1, 0)
def _s28_build(look=0, blink=None):
    back, fig = Plane(), Plane(); fig.ink_k = 1.2
    tod = "boy_day"
    # the open door fills the back: the yard, the low stone wall, the green pass with its path far away
    out = B.outside_tex(1080, 1100, tod, seed=28)
    B.warp_in(back, out, np.ones(out.shape[:2], np.float32), [(-40, -60), (1120, -60), (1120, 1040), (-40, 1040)])
    ms = np.zeros((H, W), np.float32); ms[:420] = 1
    back.multiply(box_(-60, -60, 1140, 430), (.78, .84, .95), alpha=1.0, blur=60)      # a blue day sky, not a blown white
    B.tex(back, cv2.GaussianBlur(ms, (0, 0), 25), k=.2, seed=282, octaves=((4, 6, .5), (10, 16, .3), (30, 44, .2)))   # (flat gate) a sky with weather
    back.add(ellipse(300, 120, 260, 70), "#ffffff", alpha=.25, blur=40); back.add(ellipse(800, 230, 200, 50), "#ffffff", alpha=.2, blur=35)
    for (x0, x1) in ((-60, 90), (960, 1140)):      # the door posts and the lintel, soft and dark
        form(back, box_(x0, -60, x1, 1300), mix(PAL["lattice"], "#000000", .3), light=(0, -.3, .8), core=None, ink=6, R=30)
    form(back, box_(-60, -60, 1140, 60), mix(PAL["lattice"], "#000000", .3), light=(0, -.3, .8), core=None, ink=6, R=30)
    form(back, box_(-60, 1030, 1140, 1120), mix(PAL["lattice"], "#000000", .2), light=(0, -.5, .8), core=None, ink=6, R=30)
    back.flat(box_(-60, 1110, 1140, H + 40), "#6a5848")      # the oiled floor inside the sill (nothing was under it: black)
    back.multiply(box_(-60, 1110, 1140, H + 40), (.36, .32, .34), alpha=.62)
    dark_lift(back, (-60, 1110, 1140, H + 40), col=(.12, .1, .1), a=.4, seed=281)
    hx, hy, r = 560, 640, 265
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", look=(-.7, .1) if not look else (-.55, .75), brows="skeptic", lid=0)
    an = boy(fig, hx, hy, r, -28, 0, spec, S28_L, S28_RD, bottom=U.chest_up(hy, r), arms=[], braid_side=1, tilt=6)
    B.face_fill(fig, hx, hy, r, col="#e8eeff", k=.16)
    eye_light(fig, [an.get("eye_l"), an.get("eye_r")], r * .15, k=.7)
    mj = np.zeros((H, W), np.float32); mj[1000:] = 1; mj = cv2.GaussianBlur(mj, (0, 0), 30) * np.clip(fig.a, 0, 1)
    B.tex(fig, mj, k=.26, seed=283, octaves=((7, 4, .45), (20, 12, .35), (56, 32, .2)))       # (flat gate) the long vest: worn cloth
    for (x0_, y0_, x1_, y1_) in ((470, 1250, 430, 1700), (690, 1300, 720, 1800), (560, 1500, 520, 1900)):   # soft vertical folds
        fig.stroke([(x0_, y0_), (x1_, y1_)], 16, 8, "#3a2418", alpha=.28, clip=fig.a, taper=(.3, .3), blur=6)
    fig.multiply(box_(-60, 1220, W + 60, H + 40), (.5, .46, .52), alpha=0.37, blur=90)
    Lp = B.lit(glows=[(560, 200, 900, (1, .86, .6), .45), (560, 640, 420, (1, .9, .7), .2)], haze=[(0, 1040, "#fff0d8", .08)], vig=.24,
               vig_col=(.05, .04, .05), bloom=(.76, .35, (1, .88, .66)))
    layers = [(back, dict(blur=5.0)), (fig, {})]
    return layers, Lp, fig.a, dict(back=back, fig=fig), [("fig", .8)]

def _s28_pick(st, f):
    return ladder_state(st, f, [("boy", "close_eyes_jupan", 2731, "b")], "a")

register(28, _s28_build, [("a", dict(look=0)), ("b", dict(look=1))], pick=_s28_pick, blinks=("boy",), median=36, drift=(0.0, -.2),
         deep=.04, neutral=1.0)


# ============================================================================================================================
# 29: BOY_SIT_HIGH - from above the screen: the boy cross-legged at the right of the mat, the old man face-up at the left
# ============================================================================================================================
S29_L = (.5, -.55, .7); S29_RD = (1, -.6, 0)
def _s29_build(blink=None):
    """(lead review: the top-view mat read as a board against the wall) restaged at eye level from the mat's side: the old man lying on
    the begae in the near left, three-quarter, chest-up, face ~37%, the jupan on his chest under the quilt's edge; the boy sitting
    cross-legged just beyond him at the right, three-quarter front-left, head tilted, looking down at the jupan. Both faces."""
    back, fig, boyp = Plane(), Plane(), Plane(); fig.ink_k = 1.05; boyp.ink_k = 1.0
    tod = "boy_day"
    an = door_back(back, tod, door=(520, -80, 1160, 880), floor_y=880, vp=(760, 700), seed=29, open_=.6)
    B.yo_mat(back, [(-60, 900), (900, 890), (980, 1060), (-60, 1090)], S29_L, S29_RD, seed=29)
    # the boy beyond the mat (drawn first: the old man's pillow and quilt overlap his knee)
    spec = MC.HSPEC(eyes="closed" if blink == "boy" else "open", mouth="flat", look=(-.75, .55), brows="skeptic", lid=0)
    bx, by, br = 790, 520, 140
    boy(boyp, bx, by, br, -32, -6, spec, S29_L, S29_RD, legs="cross", bottom=3.4, tilt=15, braid_side=-1, braid_front=False,
        arms=[dict(sh="near", hand=(bx - 60, by + br * 3.2), hr=40, bend=.2), dict(sh="far", hand=(bx + 70, by + br * 3.25), hr=40, bend=-.2)])
    B.face_fill(boyp, bx, by, br, col="#fff0dc", k=.14)
    floor_shadow(back, 1240, k=.5)
    # the old man: head on the begae at the near left, face three-quarter toward the boy (30's lying turn); the body under the quilt
    # running right toward the boy, the jupan on his chest between them
    hx, hy, r = 290, 800, 200
    B.begae(fig, hx - 70, hy + r * .9, 300, 110, (.2, -.5, .8), S29_RD, cap_side=-1, seed=29)
    spec_o = MC.HSPEC(eyes="closed" if blink == "old" else "half", mouth="flat", lid=.5, look=(.6, .2))
    B.quilt_cover(fig, [(hx + 120, hy + 130), (hx + 380, hy + 70), (1140, hy + 140), (1140, 1260), (-60, 1270), (-60, hy + 240), (hx + 40, hy + 220)],
                  S29_L, S29_RD, ink=10, R=200, seed=291, seams=[[(-40, 1180), (1120, 1160)]])
    lying(fig, hx, hy, r, -70, 50, -6, spec_o, (.3, -.5, .8), (1, -.4, 0), sid=29, clip_r=1.3)
    jupan(fig, hx + 330, hy + 200, 270, -6, S29_L, S29_RD, years=2, months=10)
    sleeve_hand(fig, hx + 200, hy + 300, r * .24, S29_L, S29_RD, ang=30)
    Lp = B.lit(glows=[(900, 200, 800, (1, .84, .55), .4)], haze=[(0, 880, "#ffe8c8", .05)], vig=.26, vig_col=(.05, .04, .05),
               bloom=(.78, .3, (1, .88, .66)))
    layers = [(back, dict(blur=2.4)), (boyp, dict(blur=.5)), (fig, {})]
    return layers, Lp, np.maximum(fig.a, boyp.a), dict(back=back, fig=fig, boy=boyp), [("fig", .75), ("boy", .8)]

register(29, _s29_build, [("a", {})], blinks=("boy", "old"), median=34, drift=(0.0, .2), deep=.03, neutral=1.0)


# ============================================================================================================================
# 30: TWO_SHOT - his head low on the pillow in the near left; the boy big at the right, head tilted; on 'question' one hand lifts
# ============================================================================================================================
S30_L = (-.2, -.5, .8); S30_RD = (1, -.6, 0)
def door_back(back, tod, door=(380, -60, 1140, 900), floor_y=900, vp=(700, 700), seed=30, screen=None, open_=0.0):
    an = B.room_eye(back, floor_y, vp, door=door, door_open=open_, tod=tod, seed=seed, sheet=(28, 12), screen=screen)
    return an

def _s30_build(ask=0, blink=None):
    back, boyp, near = Plane(), Plane(), Plane(); boyp.ink_k = 1.1; near.ink_k = 1.25
    tod = "boy_day"
    an = door_back(back, tod, door=(420, -80, 1160, 960), floor_y=960, vp=(700, 780), seed=30, open_=.35)
    hx, hy, r = 700, 600, 150
    spec = MC.HSPEC(eyes="closed" if blink == "boy" else "open", mouth="open" if ask else "flat", look=(-.6, .35), brows="skeptic", lid=0)
    arms = [dict(sh="far", hand=(hx + 110, 1160), hr=44, bend=-.2)]
    if ask: arms.append(dict(sh="near", hand=(hx - 190, hy + 40), hr=46, bend=.45))
    else: arms.append(dict(sh="near", hand=(hx - 70, 1155), hr=44, bend=.2))
    an_b = boy(boyp, hx, hy, r, -30, -4, spec, S30_L, S30_RD, legs="cross", bottom=3.4, arms=arms, tilt=15, braid_side=1)
    B.face_fill(boyp, hx, hy, r, col="#eef0ff", k=.14)
    eye_light(boyp, [an_b.get("eye_l"), an_b.get("eye_r")], r * .15, k=.7)
    # the old man's head in the near left, low on the pillow, three-quarter front-right; the quilt across the bottom
    ox, oy, orr = 260, 1010, 195
    B.begae(near, ox - 60, oy + orr * .9, 260, 100, (.2, -.5, .8), S30_RD, cap_side=-1, seed=30)
    spec_o = MC.HSPEC(eyes="closed" if blink == "old" else "half", mouth="flat", lid=.45, look=(.8, -.2) if ask else (.2, -.7))
    lying(near, ox, oy, orr, -70, 50, -6, spec_o, (.3, -.5, .8), (1, -.4, 0), sid=30, clip_r=1.3)
    B.quilt_cover(near, [(ox + 150, oy + 110), (ox + 420, oy + 60), (1140, oy + 120), (1140, H + 40), (-60, H + 40), (-60, oy + 220), (ox + 60, oy + 200)],
                  (.2, -.5, .8), S30_RD, ink=11, R=260, seed=301, seams=[[(-40, 1550), (1120, 1520)], [(600, 1110), (640, 1900)]])
    near.multiply(box_(-60, 1260, W + 60, H + 40), (.42, .44, .58), alpha=0.40, blur=90)
    dg = door_glow(an, tod, 1.0)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(hx, hy - 40, 380, (1, .86, .6), .18)], haze=[(0, 960, "#f4e4c8", .06)], vig=.26,
               vig_col=(.05, .04, .05), bloom=(.78, .3, (1, .88, .66)))
    layers = [(back, dict(blur=3.0)), (boyp, {}), (near, dict(blur=.6))]
    return layers, Lp, np.maximum(boyp.a, near.a), dict(back=back, boy=boyp, near=near), [("boy", .8), ("near", .75)]

def _s30_pick(st, f):
    return ladder_state(st, f, [("boy", "ask_hand_34FL", 2945, "b")], "a")

register(30, _s30_build, [("a", dict(ask=0)), ("b", dict(ask=1))], pick=_s30_pick, blinks=("boy",), median=34, drift=(0.0, -.2),
         deep=.03, neutral=1.0)


# ============================================================================================================================
# 31-33: THE BOY_TIER LOCK - the boy chest-up at the right with the jupan; the old man on the pillow behind at the left; the paper door
# behind the boy brightens tier by tier (Galaxy Brain redrawn as light, never a brain picture)
# ============================================================================================================================
S31_L = (-.35, -.45, .8); S31_RD = (1, -.7, 0)
S31_BOY = (690, 610, 152)
S31_OLD = (250, 780, 118)
S31_TIER = {31: "tier1", 32: "tier2", 33: "tier3"}
def tier_set(back, mid, tod, sid, old_lit=0, old_look=(.8, -.1)):
    an = B.room_eye(back, 1000, (640, 820), door=(400, -60, 1160, 1000), tod=tod, seed=31, sheet=(28, 12), screen=(-60, 380, 300, 1000))
    ox, oy, orr = S31_OLD
    B.yo_mat(mid, [(-60, oy + 80), (520, oy + 60), (540, oy + 200), (-60, oy + 230)], S31_L, S31_RD, seed=31)
    B.begae(mid, ox - 50, oy + orr * .9, 200, 80, S31_L, S31_RD, cap_side=-1, seed=31)
    spec = MC.HSPEC(eyes="open" if old_lit else "half", mouth="flat", lid=.2 if old_lit else .45, look=old_look)
    lying(mid, ox, oy, orr, -74, 48, 2, spec, S31_L if not old_lit else (.5, -.4, .8), S31_RD, sid=sid, clip_r=1.3)
    B.quilt_cover(mid, [(ox + 110, oy + 80), (ox + 300, oy + 50), (560, oy + 110), (580, oy + 240), (-60, oy + 250), (ox + 40, oy + 150)],
                  S31_L, S31_RD, ink=8, R=100, seed=311)
    return an

TIER_MOUTH = {"open": "open", "mid": "talk", "shut": "flat"}      # the beats' lip-sync shapes -> A's head mouths
def tier_boy(p, sid, pose, L, rd, blink=False, mouth=None):
    """pose: hold (the jupan at his chest, curious) | beads (pushing the year beads up: one hand at the counted end) | show (raised to
    show it) | clever (chin level, half-lidded clever eyes, small closed smile)"""
    hx, hy, r = S31_BOY
    tilt = {"hold": 12, "beads": 10, "show": 8, "clever": 0}[pose]
    reading = {31: (2, 10), 32: (3, 0), 33: (3, 0)}[sid] if pose == "hold" else (3, 0)
    jw = 330; jx, jy = hx - 40, 990
    if pose == "show": jy = 930; jw = 350
    if pose == "clever":
        spec = MC.HSPEC(eyes="half", lid=.45, mouth="smirk", look=(-.4, .1), brows="smug")
    else:
        spec = MC.HSPEC(eyes="open", mouth="o" if pose == "beads" else "flat", look=(-.25, .6) if pose != "show" else (-.6, .1), brows="skeptic", lid=0)
    if blink: spec = dict(spec, eyes="closed")
    if mouth: spec = dict(spec, mouth=("smirk" if pose == "clever" and mouth == "shut" else TIER_MOUTH[mouth]))
    ang = -8 if pose != "show" else -14
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    ends = [(jx - jw * .5 * ca, jy - jw * .5 * sa), (jx + jw * .5 * ca, jy + jw * .5 * sa)]
    hands = [dict(sh="far", hand=(ends[1][0] + 6, ends[1][1] + 26), hr=r * .3, bend=-.25)]
    if pose == "beads": hands.append(dict(sh="near", hand=(ends[0][0] + jw * .16, ends[0][1] - 6), hr=r * .3, bend=.3))
    else: hands.append(dict(sh="near", hand=(ends[0][0] - 6, ends[0][1] + 26), hr=r * .3, bend=.25))
    jf = lambda p_: jupan(p_, jx, jy, jw, ang, L, rd, years=reading[0], months=reading[1])
    an = boy(p, hx, hy, r, -30, 0, spec, L, rd, legs="cross", bottom=3.4, arms=hands, jupan=jf, tilt=tilt, braid_side=1)    # seated: the vest ends at the hip
    B.face_fill(p, hx, hy, r, col="#fff0dc", k=.16)
    eye_light(p, [an.get("eye_l"), an.get("eye_r")], r * .15, k=.75)
    return an

def _s31_build(sid=31, pose="hold", old_lit=0, blink=None, mouth=None):
    back, mid, boyp = Plane(), Plane(), Plane(); boyp.ink_k = 1.12; mid.ink_k = .9
    tod = S31_TIER[sid]
    an = tier_set(back, mid, tod, sid, old_lit=old_lit)
    tier_boy(boyp, sid, pose, S31_L, S31_RD, blink=bool(blink), mouth=mouth)
    floor_shadow(back, 1180, k=.7, col=(.38, .42, .58))
    hx, hy, r = S31_BOY
    dg = door_glow(an, tod, 1.0)
    head_glow = {31: 0.0, 32: .28, 33: .42}[sid]
    glows = dg["glow"] + ([(hx, hy - 60, 420, (1, .86, .58), head_glow)] if head_glow else [])
    if old_lit: glows.append((S31_OLD[0], S31_OLD[1], 300, (1, .84, .55), .3))
    Lp = B.lit(core=dg["core"], glows=glows, haze=[(0, 1000, "#f4e8d0" if sid > 31 else "#d8dce6", .06)], vig=.26, vig_col=(.04, .04, .06),
               bloom=(.76, .3 + .05 * (sid - 31), (1, .88, .66)))
    layers = [(back, dict(blur=2.6)), (mid, dict(blur=1.6)), (boyp, {})]
    return layers, Lp, np.maximum(boyp.a, mid.a), dict(back=back, mid=mid, boy=boyp), [("boy", .82), ("mid", .7)]

def _tier_rung(st, f, sid):
    """31-33: the pose rung (a, b; 33 adds c = the old man lit on 3222), the boy's lip-sync mouth, his blink -> a baked state name"""
    act_, to_, df_ = S31_SWAP[sid][:3]
    rung = ladder_state(st, f, [(act_, to_, df_, "b")], "a")
    if sid == 33 and rung == "b" and f >= swap_frame(st, "old", "pillow_bg_lit", 3222): rung = "c"
    m = mouth_at(st, "boy", f) or "rest"
    return rung, m, is_blink(st, "boy", f)

def _tier_name(rung, m, bl): return "%s_%s%s" % (rung, m, "_bl" if bl else "")

def _tier_jobs(sid):
    """only the (pose, mouth, blink) states the shot's frames actually use, read off the beats"""
    st = {"id": sid}; sh = _beats().get(str(sid)) or {}
    f0, f1 = int(sh.get("f0", S31_SPAN[sid][0])), int(sh.get("f1", S31_SPAN[sid][1]))
    need = set(_tier_rung(st, f, sid) for f in range(f0, f1 + 1))
    pose = {"a": "hold", "b": S31_SWAP[sid][3], "c": S31_SWAP[sid][3]}
    return [(dict(sid=sid, pose=pose[r], old_lit=1 if r == "c" else 0, blink="boy" if bl else None, mouth=None if m == "rest" else m),
             {_tier_name(r, m, bl): "full"}) for (r, m, bl) in sorted(need, key=str)]

def _tier_draw(sid):
    def draw(c, f, st, S, name):
        r, m, bl = _tier_rung(st, f, sid)
        for nm in (_tier_name(r, m, bl), _tier_name(r, m, False), _tier_name(r, "rest", False), "a_rest"):
            if nm in S: B.put(c, S[nm]); return
        B.put(c, S[sorted(k for k in S if not k.startswith("k_"))[0]])
    return draw

def _tier_screen(c, f, st):
    """the tier's light step (beats `tier`, 10 f on the swap, held): a warm screen glow from the door over the boy"""
    t0 = light_val(st, "tier", int(st.get("f0", f)), 0.0)
    d = light_val(st, "tier", f, t0) - t0
    screen_glow(c, 760, 420, 980, (1.0, .86, .6), min(1.0, 2.2 * d))

S31_SWAP = {31: ("boy", "tier1_beads_up", 3040, "beads"), 32: ("boy", "tier2_show", 3119, "show"), 33: ("boy", "tier3_clever", 3219, "clever")}
S31_SPAN = {31: (3010, 3096), 32: (3097, 3175), 33: (3176, 3254)}
for _sid in (31, 32, 33):
    register(_sid, _s31_build, [("a_rest", {})], draw=_tier_draw(_sid), median=34, fixed=(.03, 1.15), drift=(0.0, 0.0), deep=.03,
             neutral=1.0, jobs=_tier_jobs(_sid), deps=(tier_set, tier_boy), screen=_tier_screen)


# ============================================================================================================================
# 34: TIER4_LOW - from the old man's pillow, low: the boy holds the jupan out at arm's length toward the lens; the door blazes white-gold
# ============================================================================================================================
S34_L = (-.2, -.2, .95); S34_RD = (0, -1, 0)
S34_JUP = (470, 930, 500, -6, .35)
S34_PUSH = 3267          # (critic MAJ-05) on "-ice": three more beads go up: 3 -> 6 years
def _s34_build(blaze=0, blink=None, mouth="shut", six=1, hi=False):
    back, boyp, near = Plane(), Plane(), Plane(); boyp.ink_k = 1.15; near.ink_k = 1.2
    tod = "tier4" if blaze else "tier3"
    back.flat(box_(-40, 1000, W + 40, H + 40), "#4a3c30")       # the near floor under everything (the room's floor stops short at the bottom)
    an = B.room_eye(back, 1120, (600, 1180), door=(220, -80, 1000, 1110), tod=tod, seed=34, sheet=(30, 10))
    hx, hy, r = 650, 560, 150
    spec = MC.HSPEC(eyes="closed" if blink else "half", lid=.35, mouth=dict(open="open", mid="talk").get(mouth, "smirk"), look=(-.2, .5),
                    brows="smug")
    jx, jy, jw, ja, jt = S34_JUP
    def jf(p_):
        mvi = moved_beads(jx, jy, jw, ja, (3, 0), (6, 0), jt)
        an_j = jupan(p_, jx, jy, jw, ja, S34_L, S34_RD, years=6 if six else 3, months=0, tilt=jt, **(dict(hi=mvi["hi"]) if hi else {})) or {}
        if hi: clack_at(p_, mvi)
        if not six:          # the finger ready beside the beads at the jupan's right end, along the beam
            bm = an_j.get("beam")
            if bm: finger(p_, bm[1][0] + 10, bm[1][1], bm[1][0] - jw * .12, bm[1][1], 16)
        return an_j
    arms = [dict(sh="near", hand=(jx + jw * .42, jy + 30), hr=r * .34, bend=.15), dict(sh="far", hand=(hx + 190, 1165), hr=r * .3, bend=-.25)]
    an_b = boy(boyp, hx, hy, r, -28, -14, spec, S34_L, S34_RD, legs="cross", bottom=3.4, arms=arms, jupan=jf, tilt=4, braid_side=1)
    B.face_fill(boyp, hx, hy, r, col="#fff0d8", k=.3)
    eye_light(boyp, [an_b.get("eye_l"), an_b.get("eye_r")], r * .15, k=.8)
    # the old man's quilt edge in the near bottom-left corner (dark, soft)
    B.quilt_cover(near, [(-60, 1380), (200, 1330), (420, 1420), (560, 1600), (600, 1980), (-60, 1980)], S34_L, S34_RD, ink=10, R=200, seed=341)
    near.multiply(box_(-60, 1200, 1140, H + 40), (.32, .36, .52), alpha=.75, blur=40)
    floor_shadow(back, 1160, k=.82, col=(.3, .36, .55))          # DARK COOL floor under the red TWICE?
    back.multiply(box_(-60, 1200, W + 60, 1560), (.3, .36, .58), alpha=.6, blur=70)    # the band itself dark and cool (the red word reads)
    dg = door_glow(an, tod, .78 if blaze else .9)
    mdoor = np.zeros((H, W), np.float32); mdoor[:1110, 230:990] = 1
    B.tex(back, cv2.GaussianBlur(mdoor, (0, 0), 20), k=.26, seed=342, octaves=((5, 4, .45), (14, 10, .35), (40, 28, .2)))   # paper, not a blown white
    rays = None
    if blaze:
        m = np.zeros((H, W), np.float32); m[:1110, 230:990] = 1
        rays = dict(src=(hx, hy - 40), mask=m, k=.5, length=.55, tint=(1, .9, .62))
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(hx, hy - 80, 520, (1, .9, .62), .2 if blaze else .3)], haze=[(0, 1100, "#fff0d0", .08)],
               rays=rays, vig=.3, vig_col=(.03, .03, .06), bloom=(.76, .3 if blaze else .3, (1, .9, .68)))
    layers = [(back, dict(blur=3.0)), (boyp, {}), (near, dict(blur=6.0))]
    return layers, Lp, np.maximum(boyp.a, near.a), dict(back=back, boy=boyp, near=near), [("boy", .8)]

def _s34_draw(c, f, st, S, name):
    """the door's tier3 -> tier4 ease (beats 3265-3277, the tier light .85 -> 1) under the boy's TWICE? mouth track"""
    t = max(0.0, min(1.0, (light_val(st, "tier", f, .85) - .85) / .15)) if f >= S34_PUSH else 0.0
    m = mouth_at(st, "boy", f) or "shut"
    pre = "p_" if f < S34_PUSH else "a_"           # p_: three years on the jupan (before the push); a_/b_: six
    a = pre + m if pre + m in S else (pre + "shut" if pre + "shut" in S else "a_shut"); b = "b_" + m if "b_" + m in S else "b_shut"
    if S34_PUSH <= f < S34_PUSH + 6:       # (lead) A's hi= ring + clack on the three new beads for 6 f
        a = a + "_hi" if a + "_hi" in S else a; b = b + "_hi" if b + "_hi" in S else b
    blend_draw(c, S, a, b, t)

register(34, _s34_build, [("a_shut", dict(blaze=0))], draw=_s34_draw, deep_each=True,
         jobs=[(dict(blaze=0, mouth=m, six=0), {"p_" + m: "full"}) for m in ("open", "shut")] +
              [(dict(blaze=0, mouth=m), {"a_" + m: "full"}) for m in ("mid", "shut")] +
              [(dict(blaze=0, mouth="mid", hi=True), {"a_mid_hi": "full"}), (dict(blaze=1, mouth="mid", hi=True), {"b_mid_hi": "full"})] +
              [(dict(blaze=1, mouth=m), {"b_" + m: "full"}) for m in ("mid", "shut")], median=38, drift=(0.0, -.15), deep=.03, neutral=1.0)


# ============================================================================================================================
# 35: PILLOW_CLOSE - close on him on the pillow, the white-gold light on him now; his eye dots slide from the ceiling to the jupan
# ============================================================================================================================
S35_L = (-.6, -.4, .7); S35_RD = (1, -.3, 0)
def _s35_build(look=0, blink=None):
    back, fig, near = Plane(), Plane(), Plane(); fig.ink_k = 1.2
    tod = "tier4"
    an = B.room_eye(back, 760, (300, 560), tod=tod, seed=35, sheet=(28, 12), screen=(560, 120, 1140, 770))
    back.add(box_(-60, -60, 600, 1300), "#ffe2a8", alpha=.35, blur=200)
    hx, hy, r = 580, 720, 290
    B.begae(fig, hx + 120, hy + r * .9, 400, 150, S35_L, S35_RD, cap_side=1, seed=35)
    spec = MC.HSPEC(eyes="closed" if blink else "open", mouth="flat", lid=.25 if look else .4, look=(-.7, -.7) if look else (0, -.8))
    an_ = lying(fig, hx, hy, r, 70, -40, 6, spec, S35_L, S35_RD, sid=35, clip_r=1.25)
    eye_light(fig, [an_.get("eye_l"), an_.get("eye_r")], r * .12, k=.8 if look else .4)
    B.quilt_cover(fig, [(hx - 200, hy + 140), (hx - 420, hy + 100), (-60, hy + 160), (-60, H + 40), (1140, H + 40), (1140, hy + 330), (hx - 60, hy + 280)],
                  S35_L, S35_RD, ink=11, R=300, seed=351, seams=[[(-40, 1500), (1120, 1470)]])
    fig.multiply(box_(-60, 1180, W + 60, H + 40), (.4, .42, .56), alpha=0.43, blur=90)
    jupan(near, 250, 350, 420, 38, S35_L, S35_RD, years=6, months=0, tilt=.4)      # the held-out jupan's end in the top-left corner (soft)
    Lp = B.lit(glows=[(-100, 300, 900, (1, .88, .6), .55), (hx - 180, hy - 120, 420, (1, .9, .7), .2)], haze=[(0, 760, "#fff0d0", .06)],
               vig=.28, vig_col=(.04, .03, .05), bloom=(.76, .35, (1, .9, .68)))
    layers = [(back, dict(blur=4.0)), (fig, {}), (near, dict(blur=8.0))]
    return layers, Lp, np.maximum(fig.a, near.a), dict(back=back, fig=fig, near=near), [("fig", .75)]

def _s35_pick(st, f):
    return ladder_state(st, f, [("old", "pillow_eyes_jupan", 3390, "b")], "a")

register(35, _s35_build, [("a", dict(look=0)), ("b", dict(look=1))], pick=_s35_pick, blinks=("old",), median=36, drift=(0.0, -.15), deep=.03, neutral=1.0)


# ============================================================================================================================
# 36: UPRIGHT_LOW - cut on 'wide': bolt upright in one new drawing, eyes wide and round, brows shot up, the pink cheeks back
# ============================================================================================================================
S36_L = (-.3, -.35, .85); S36_RD = (.2, -1, 0)
def wide_eyes(p, eyes, hx, r):
    """(lead review: 'eyes went wide' must read at 270x480) a local override over the cast's eye dots: big round whites (~2.5x the calm
    eye), small pupils with a catchlight, and the white long brows lifted high off the eyes, the outer ends still drooping (old man)"""
    for e in eyes:
        if e is None: continue
        ex, ey = e; rx, ry = r * .19, r * .23
        p.flat(ellipse(ex, ey, rx + r * .03, ry + r * .03), "#2a2024")                      # the ink ring
        p.flat(ellipse(ex, ey, rx, ry), "#fbfaf6")
        p.flat(ellipse(ex, ey + ry * .35, rx * .9, ry * .5), "#d8dce8", alpha=.35, blur=6)   # the lower white in a little shade
        p.flat(ellipse(ex, ey + r * .02, r * .065, r * .07), "#1a1416")                       # the small pupil: shock
        p.flat(ellipse(ex - r * .025, ey - r * .02, r * .022, r * .022), "#ffffff")
        side = -1 if ex < hx else 1
        by = ey - ry - r * .3                                                                    # high off the eye
        arc = [(ex - side * r * .2, by + r * .06), (ex, by - r * .05), (ex + side * r * .2, by), (ex + side * r * .34, by + r * .14)]
        p.stroke(arc, r * .15, r * .07, "#2a2024", taper=(.2, .6))
        p.stroke(arc, r * .11, r * .045, "#f8f6f0", taper=(.2, .6))
        for k in range(3):                                                                       # hair strands in the brow
            p.stroke([(x, y - r * (.02 - .02 * k)) for x, y in arc[:3]], 2, 1, "#c8c4c8", alpha=.6)

def _s36_build(brows=1, blink=None):
    back, fig, front = Plane(), Plane(), Plane(); fig.ink_k = 1.2
    tod = "door_bright"
    an = B.room_eye(back, 1080, (520, 1150), door=(130, -80, 930, 1070), tod=tod, seed=36, sheet=(30, 10))
    hx, hy, r = 520, 600, 165
    spec = MC.HSPEC(eyes="wide", mouth="o", look=(0, 0), lid=0, brows="up" if brows else "calm")
    arms = [dict(sh="near", hand=(hx - 260, 1060), hr=r * .32, bend=.35), dict(sh="far", hand=(hx + 270, 1050), hr=r * .32, bend=-.35)]
    an_ = old_man(fig, hx, hy, r, -26, -12, spec, S36_L, S36_RD, sid=36, bottom=U.chest_up(hy, r), arms=arms, brows="lifted" if brows else "calm")
    B.face_fill(fig, hx, hy, r, col="#fff2e0", k=.22)
    if brows: wide_eyes(fig, [an_.get("eye_l"), an_.get("eye_r")], hx, r)
    else: eye_light(fig, [an_.get("eye_l"), an_.get("eye_r")], r * .16, k=.95)
    # the quilt fallen to his waist, bunched in front of him
    B.quilt_cover(front, [(-60, 1150), (200, 1100), (480, 1130), (760, 1090), (1140, 1150), (1140, H + 40), (-60, H + 40)], S36_L, S36_RD,
                  ink=11, R=260, seed=361, seams=[[(-40, 1500), (1120, 1480)], [(380, 1140), (330, 1900)]], ridge=[(-40, 1170), (1120, 1170)])
    front.multiply(box_(-60, 1250, W + 60, H + 40), (.5, .48, .6), alpha=.42, blur=80)
    dg = door_glow(an, tod, 1.1)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(hx, hy - 100, 600, (1, .9, .66), .35)], haze=[(0, 1080, "#fff2d8", .08)], vig=.24,
               vig_col=(.04, .03, .05), bloom=(.74, .38, (1, .9, .68)))
    layers = [(back, dict(blur=3.0)), (fig, {}), (front, {})]
    return layers, Lp, np.maximum(fig.a, front.a), dict(back=back, fig=fig, front=front), [("fig", .78), ("front", .75)]

def _s36_draw(c, f, st, S, name):
    fb = 3438
    for k in ((_beats().get("36") or {}).get("actors", {}).get("old", {}).get("keys") or []):
        if float(k.get("brows", 0) or 0) >= .5: fb = int(k["f"]); break
    B.put(c, S["b"] if f >= fb else S["a"])

register(36, _s36_build, [("a", dict(brows=0)), ("b", dict(brows=1))], draw=_s36_draw, median=38, drift=(0.0, -.3), deep=.03, neutral=1.0)


# ============================================================================================================================
# 37: QUILT_THROW - slightly high across the mat: he flings the quilt up and off; on 'blanket' it lands over the boy (one hand out,
# holding the jupan straight up); he is up on one knee, heading for the door
# ============================================================================================================================
S37_L = (.3, -.5, .8); S37_RD = (-1, -.6, 0)
S37_OLD = (360, 600, 135)
S37_BOY = (790, 760, 112)
S37_PATH = [(-1, 330, 330, .8, 0), (.25, 460, 250, 1.0, -10), (.55, 620, 230, 1.0, 6), (.82, 770, 330, .95, 14), (1.0, 800, 560, .9, 0)]   # above both faces until it falls on him
S37_FLY_K = (2.4, .95, .52)    # gains measured on the rendered frames toward 27's quilt (R/G ~1.9): flying was 1.66, landed 1.30
S37_LAND_K = (2.7, .92, .5)
def persimmon(p, k, mask=None):
    """(critic MIN-02) 37's bright door light and grade turn the quilt tan-brown; push it back to the bed shots' persimmon orange
    (measured on the rendered frames: 27's quilt ~ (248, 109, 28))"""
    g = np.minimum(p.rgb * np.float32(k), p.a[..., None])
    if mask is None: p.rgb[:] = g
    else: p.rgb[mask] = g[mask]

def flying_quilt(p, cx, cy, k, shape, L, rd):
    """(lead review: the bunched quilt read as a brown sack) the quilt in the air as a WIDE flapping sheet: shape 0 lifting (still half
    bunched), 1 opening, 2 spread wide (a sail), 3 settling over him. A wavy hem, the pale cotton lining showing along the lifted edge,
    the quilting stitch grid across it, and the folds of the flap."""
    w, h = {0: (560, 300), 1: (780, 330), 2: (900, 300), 3: (820, 380)}[shape]
    w, h = w * k, h * k
    amp = {0: .1, 1: .09, 2: .07, 3: .08}[shape]
    def edge(t, sgn):     # a waving hem along x
        return [(cx - w / 2 + w * u, cy + sgn * h / 2 + h * amp * math.sin(u * 9.4 + shape * 1.3 + t)) for u in np.linspace(0, 1, 12)]
    top = edge(0.0, -1); bot = edge(1.7, 1)
    o = top + bot[::-1]
    # the lining: the same sheet a little lower and paler, peeking under the lifted top hem
    lin = [(x, y + h * .1) for x, y in top] + [(x, y + h * .1) for x, y in bot[::-1]]
    form(p, poly(lin), "#f1ede4", light=L, shade="#b8b4c0", core=.0, grad=.6, ink=9, R=60)
    m = B.quilt_cover(p, [(x, y) for x, y in o], L, rd, ink=10, R=min(w, h) * .4, seed=370 + shape)
    cm = m.full()
    # (critic MIN-02) no grid: the bed quilt's own two quilting seams only (quilt_cover's motif and paint carry the rest)
    for v in (-.12, .14):
        p.stroke([(cx - w * .46, cy + h * v), (cx + w * .46, cy + h * v + h * amp)], 5, 4, mix(PAL["quilt_sh"], "#3a1008", .35), alpha=.6, clip=cm)
    for u in (.33, .62):                    # the flap's folds: a dark trough and a lit crest
        xs = cx - w / 2 + w * u
        p.stroke([(xs, cy - h * .5), (xs + w * .05, cy + h * .5)], 26, 10, "#6a2008", alpha=.3, clip=cm, taper=(.3, .3), blur=8)
        p.stroke([(xs + 18, cy - h * .5), (xs + w * .05 + 18, cy + h * .5)], 16, 6, "#ffc08a", alpha=.25, clip=cm, taper=(.3, .3), blur=6)
    return m

def _s37_build(state="fling", shape=0, blink=None):
    back, fig, boyp, q = Plane(), Plane(), Plane(), Plane(); fig.ink_k = .92; boyp.ink_k = .9
    tod = "door_bright"
    an = B.room_eye(back, 380, (520, -1400), door=(80, -300, 760, 370), tod=tod, seed=37, sheet=(16, 14), floor_span=(-800, 1880))
    B.yo_mat(back, [(40, 930), (760, 905), (980, 1290), (-60, 1320)], S37_L, S37_RD, seed=37)     # the yo lying across, low and wide
    back.add(box_(-60, 1250, W + 60, H + 40), "#c89a68", alpha=.22, blur=120)      # the door's daylight reaches the near floor: no black hole
    ox, oy, orr = S37_OLD
    bx, by, br = S37_BOY
    if state == "quilt":
        flying_quilt(q, 540, 700, 1.0, shape, S37_L, S37_RD)
        persimmon(q, S37_FLY_K)
    elif state == "fling":
        spec = MC.HSPEC(eyes="wide", mouth="open", look=(.5, -.6), lid=0, brows="up")
        old_man(fig, ox, oy, orr, 28, 22, spec, S37_L, S37_RD, sid=37, bottom=4.6, legs="sit_out",
                arms=[dict(sh="near", hand=(ox + 230, oy - 120), hr=orr * .32, bend=-.3), dict(sh="far", hand=(ox + 120, oy - 210), hr=orr * .32, bend=-.2)])
        boy(boyp, bx, by, br, -30, 22, MC.HSPEC(eyes="wide", mouth="o", look=(-.6, -.6), brows="up", lid=0), S37_L, S37_RD, legs="cross",
            bottom=4.0, braid_side=1, arms=[dict(sh="near", hand=(bx - 90, by + 330), hr=br * .3, bend=.2),
                                             dict(sh="far", hand=(bx + 40, by - 30), hr=br * .3, bend=-.3, hold=lambda p_, h_: jupan(p_, h_[0], h_[1] - 90, 230, -84, S37_L, S37_RD, years=6))])
    else:   # landed: the old man up on one knee heading for the door; the lump with the one hand holding the jupan straight up
        spec = MC.HSPEC(eyes="wide", mouth="smile", look=(-.6, -.6), lid=0, brows="up")
        old_man(fig, ox - 20, oy - 90, orr, -30, 22, spec, S37_L, S37_RD, sid=37, bottom=5.2, legs="kneel",
                arms=[dict(sh="near", hand=(ox - 190, oy + 220), hr=orr * .32, bend=.3), dict(sh="far", hand=(ox + 150, oy + 260), hr=orr * .32, bend=-.2)])
        B.quilt_lump(boyp, bx, by + 440, 560, 540, S37_L, S37_RD, seed=372)
        persimmon(boyp, S37_LAND_K)
        # (lead review) who it hit: the boy's face peeking out under the hem, eyes wide, the hem lying over his hair
        fx, fy, fr = bx - 70, by + 345, 100
        MC.boy_head(boyp, fx, fy, fr, -20, -8, MC.HSPEC(eyes="wide", mouth="o", look=(-.6, -.2), brows="up", lid=0), S37_L, S37_RD)
        snap = boyp.rgb.copy()
        B.quilt_cover(boyp, [(fx - 190, fy - 40), (fx - 60, fy - 95), (fx + 80, fy - 100), (fx + 200, fy - 60), (fx + 230, fy - 170),
                             (fx - 210, fy - 160)], S37_L, S37_RD, ink=9, R=60, seed=373)
        persimmon(boyp, S37_LAND_K, np.abs(boyp.rgb - snap).sum(-1) > 1e-3)     # the hem is the same quilt: the same orange
        hand_x, hand_y = bx + 10, by - 150
        form(boyp, spline([(hand_x - 26, by + 10), (hand_x + 26, by + 10), (hand_x + 22, hand_y + 20), (hand_x - 22, hand_y + 20)], t=.3),
             PAL["boy_jacket"], light=S37_L, shade="#9c8a74", core=.05, ink=9, R=30)
        jupan(boyp, hand_x, hand_y - 130, 250, -90, S37_L, S37_RD, years=6)
        MC.ball(boyp, hand_x, hand_y, 38, S37_L, S37_RD)
        rb = spline([(bx + 250, by + 420), (bx + 300, by + 400), (bx + 330, by + 470), (bx + 280, by + 470)], t=.5)
        form(boyp, rb, PAL["ribbon_red"], light=S37_L, core=.1, ink=6, R=20)        # the braid's red ribbon poking out at the bottom
    floor_shadow(back, 1240, k=.35)
    dg = door_glow(an, tod, 1.0)
    Lp = B.lit(core=dg["core"], glows=dg["glow"] + [(420, 0, 800, (1, .88, .6), .35)], haze=[(0, 400, "#fff2d8", .06)], vig=.26,
               vig_col=(.04, .03, .05), bloom=(.75, .35, (1, .9, .68)))
    if state == "quilt":
        layers = [(back, dict(blur=2.0)), (q, {})]
        return layers, Lp, q.a, dict(back=back, q=q), [("q", .85)]      # (critic MIN-02) the painted persimmon kept: same orange as the bed
    layers = [(back, dict(blur=2.0)), (fig, {}), (boyp, {})]
    return layers, Lp, np.maximum(fig.a, boyp.a), dict(back=back, fig=fig, boy=boyp), [("fig", .75), ("boy", .8)]

def _s37_draw(c, f, st, S, name):
    f0, fl = st["f0"], swap_frame(st, "quilt", "on_boy", 3542)
    if f >= fl: B.put(c, S["landed"]); return
    B.put(c, S["fling"])
    t = (f - f0) / float(max(1, fl - f0))
    for i in range(len(S37_PATH) - 1):
        a, b = S37_PATH[i], S37_PATH[i + 1]
        if t <= b[0] or i == len(S37_PATH) - 2:
            u = max(0.0, min(1.0, (t - max(0, a[0])) / (b[0] - max(0, a[0]))))
            x, y, k, rot = lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u), lerp(a[4], b[4], u)
            shape = min(3, int(t * 4))
            B.put(c, S["q%d" % shape], x - 540, y - 700, scale=k, rot=rot, about=(540, 700))
            break

register(37, _s37_build, [("fling", {})], draw=_s37_draw, median=36, drift=(0.0, .2), deep=.03, neutral=1.0,
         jobs=[(dict(state="fling"), {"fling": "full"}), (dict(state="landed"), {"landed": "full"})] +
              [(dict(state="quilt", shape=k_), {"q%d" % k_: ("q", None, ())}) for k_ in range(4)])


# ====================================================================== preview CLI
def still(sid, frames):
    import timeline as T
    tl = T.Timeline()
    sf = skia.Surface(W, H)
    os.makedirs(os.path.join(HERE, "work", "B"), exist_ok=True)
    for fr in frames:
        st = tl.state(fr)
        c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[int(sid)](c, fr, st)
        out = os.path.join(HERE, "work", "B", "s%s_%d.png" % (sid, fr))
        sf.makeImageSnapshot().save(out, skia.kPNG)
        print(out)

def _install_stubs():
    from placeholder import shots_for as _stub
    for _k, _v in _stub("B").items():
        if int(_k) not in SHOTS: SHOTS[int(_k)] = _v

if __name__ == "__main__":
    _install_stubs()
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        still(sys.argv[2], [int(x) for x in sys.argv[3:]])
