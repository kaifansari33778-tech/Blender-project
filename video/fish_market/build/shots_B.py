"""shots_B.py - Artist B: fish_market shots 5-15 and 30 (the perfume shop, the office, the street of two doors, the complainers'
cafe, the street from the workshop door).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B sets + Artist A's fish_cast people, read only),
finished with the shot-18 light pass and the shot's FIXED grade (measured on its first job), and kept in build/cache_B/. Per frame a
shot only places kept images inside the camera (scenelib.camera + a slow drift) and draws live motes / mist / rain.
Drawings are picked from the beats: st["actors"][id]["drawing"] -> "drawing_b" at blend >= .5 (cur_drawing), with the shot list's
beat frames as the fallback; eased moves are drawn by the blend (ladder()).

Preview:  python3 build/shots_B.py still <shot> [<local frame> ...]   -> work/B/s<shot>_<lf>.png (no caption)"""
import sys, os, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import rot_pts, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, ease, ease_out, ease_in, lerp, C3, Mask, box_

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)


def CC():
    import fish_cast
    return fish_cast

def cast_ready():
    try:
        return bool(getattr(CC(), "CAST_READY", False))
    except Exception:
        return False

# ====================================================================== shared per-frame helpers (genius_habits shots_B)
def swapped(st, actor, f, default_frame):
    """True once the actor has moved to its B drawing: the beats' blend (>= .5, a cut) when the beats give one, else the shot-list frame"""
    a = act(st, actor)
    if a and a.get("drawing_b") and a.get("drawing_b") != a.get("drawing") and a.get("blend") is not None:
        return float(a["blend"]) >= .5
    return f >= default_frame

def cur_drawing(st, actor, default=None):
    """the drawing on screen: drawing_b once the beats' blend passes .5 (a cut at the midpoint), else drawing"""
    a = act(st, actor)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]

def nod_amount(st, actor, names):
    """0..1 depth of a nod written in the beats as drawing -> nod (blend 0..1) then nod -> drawing (blend 0..1)"""
    a = act(st, actor)
    if not a or a.get("blend") is None: return None
    b = float(a["blend"])
    if a.get("drawing_b") in names and a.get("drawing") not in names: return ease(min(1, max(0, b)))
    if a.get("drawing") in names and a.get("drawing_b") not in names: return ease(min(1, max(0, 1 - b)))
    if a.get("drawing") in names: return 1.0
    return 0.0

def sub_drawing(st, actor, part, default=None):
    """a part's drawing from the beats ('eyes.drawing' -> 'eyes.drawing_b' at blend .5), else default"""
    a = act(st, actor)
    d = a.get(part + ".drawing")
    if not d: return default
    b = a.get(part + ".blend"); db = a.get(part + ".drawing_b")
    if db and b is not None and float(b) >= .5: return db
    return d

def chan(st, actor, name, default=None):
    a = act(st, actor)
    v = a.get(name) if a else None
    return default if v is None else v

def beat_frame(st, n, default):
    """global frame of the shot list's n-th beat (the Director's word frame + offset)"""
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def drawing_of(st, actor, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    return a.get("drawing", default) or default

def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

# ---- life in every hold (Critic MOT-B1): a slow camera drift that never stops inside a shot, plus dust in the light.
# The stillness test counts a frame as dead when under 0.15 % of a 180x320 copy changes by 12 levels; a drift of ~0.5 px a
# frame passes it, 0.35 does not (measured on the rendered parts). The picture is scaled just enough to keep the edges covered.
# DRIFT: (vx, vy) px per frame, chosen per shot toward what the shot is about.
DRIFT = {}   # (vx, vy) px per frame per shot id, filled below each shot
import contextlib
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

def drift_k(st):
    """the drift's cover scale for this shot (to keep things inside the frame: a point at x lands at 540 + (x-540)*k + dx)"""
    v = DRIFT.get(str(st.get("id")))
    if v is None: return 1.0
    n = max(1, int(st["f1"]) - int(st["f0"]))
    return 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) + .004

_MOTE = {}
def motes(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(3, 7), speed=(.25, .7), alpha=.55, src=None):
    """dust drifting in a light: n soft dots inside box (x0, y0, x1, y1), each on its own slow wandering path; brighter near src"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    key = (round(size[0], 2), round(size[1], 2))
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ang = rng.uniform(-math.pi * .9, -math.pi * .1); ph = rng.uniform(0, 6.28); wob = rng.uniform(10, 30)
        x = px + math.cos(ang) * sp * f + wob * math.sin(f / 37.0 + ph)
        y = py + math.sin(ang) * sp * f * .6 + wob * .6 * math.cos(f / 53.0 + ph)
        w_, h_ = x1 - x0, y1 - y0
        x = x0 + (x - x0) % w_; y = y0 + (y - y0) % h_
        a = alpha * (.55 + .45 * math.sin(f / 23.0 + ph * 3))
        if src is not None:
            a *= max(.25, 1 - math.hypot(x - src[0], y - src[1]) / 900)
        edge = min(x - x0, x1 - x, y - y0, y1 - y) / 60.0
        a *= max(0.0, min(1.0, edge))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .6))
        c.drawCircle(x, y, r, pt)

def overlay_p(st, oid, f, at_frame=None, n=10):
    """entrance progress of a screen-fixed overlay: the beats' p when present, else an eased clock from at_frame"""
    ov = (st.get("overlays") or {})
    if oid in ov and ov[oid] is not None:
        o = ov[oid]
        if not o.get("on", True): return 0.0
        return float(o.get("p", 1.0))
    if at_frame is None: return 0.0
    return ease((f - at_frame) / n) if f >= at_frame else 0.0

def source_tag(c, st, oid, text, f, at_frame=None, carried=False):
    """the shared source plate (genius_cast.source_tag), screen-fixed, drawn outside the camera"""
    p = 1.0 if carried else overlay_p(st, oid, f, at_frame)
    if p <= 0: return
    try:
        CC().source_tag(c, text, p)
    except AttributeError:
        pass

def breath(f, period=90, amp=3.0):
    return amp * math.sin(2 * math.pi * f / period)




_BEATS = {}
def _beats():
    pth = os.environ.get("FISH_BEATS") or os.path.join(ROOT, "beats_full.json")
    try:
        mt = os.path.getmtime(pth)
    except OSError:
        return {}
    if _BEATS.get("mt") != mt:
        try:
            _BEATS["d"] = json.load(open(pth, encoding="utf-8")).get("shots", {}); _BEATS["mt"] = mt
        except Exception:
            return {}
    return _BEATS.get("d", {})

def swap_frame(st, actor, target, default):
    """global frame where `target` comes on screen for an actor in this shot's beats: a stepped key {'drawing': target}, or the
    middle of a drawing -> drawing_b = target blend ramp (blend .5). Falls back to `default` (the shot list's beat frame)."""
    sh = _beats().get(str(st.get("id")))
    if not sh: return default
    keys = ((sh.get("actors") or {}).get(actor) or {}).get("keys") or []
    for i, k in enumerate(keys):
        if k.get("drawing") == target and "drawing_b" not in k: return int(k["f"])
        if k.get("drawing_b") == target and k.get("drawing") != target:
            b0 = float(k.get("blend", 0) or 0)
            for k2 in keys[i + 1:]:
                if "blend" in k2:
                    b1 = float(k2["blend"]); f0, f1 = int(k["f"]), int(k2["f"])
                    if b1 > b0 and b0 < .5 <= b1: return int(round(f0 + (f1 - f0) * (.5 - b0) / (b1 - b0)))
                    break
            if b0 >= .5: return int(k["f"])
    return default


# ---------------------------------------------------------------------- baking: one fixed grade per shot, plate + sprites

def blend_of(st, actor):
    a = act(st, actor)
    b = a.get("blend")
    return None if b is None else float(b)

def ladder(st, actor, a_name, b_name, n, default_t=0.0):
    """index 0..n-1 of the in-between drawing for an eased A -> B move written as a blend ramp (the lerp drawn, not a cut at .5):
    0 = A, n-1 = B. Reads drawing / drawing_b / blend; the overshoot (> 1) and the B -> A return are handled."""
    a = act(st, actor); d0, d1, b = a.get("drawing"), a.get("drawing_b"), a.get("blend")
    if b is None or not d0: t = default_t
    elif d0 == d1: t = 1.0 if d0 == b_name else 0.0
    elif d0 == a_name and d1 == b_name: t = float(b)
    elif d0 == b_name and d1 == a_name: t = 1.0 - float(b)
    else: t = 1.0 if (d1 if float(b) >= .5 else d0) == b_name else 0.0
    return int(round(min(1.0, max(0.0, t)) * (n - 1))), t

def pop_about(c, b, px, py, k=.5):
    """the 2 f swap's overshoot (blend 1.04-1.06 -> 1) as a small scale pop about the feet"""
    s = 1.0 + max(0.0, (b or 0) - 1.0) * k
    c.translate(px, py); c.scale(s, s); c.translate(-px, -py)


# ---------------------------------------------------------------------- baking: one fixed grade per shot, plate + sprites
def need_cast(name, who=("hero",)):
    if os.environ.get("B_PREVIEW"): return
    Cm = CC()
    if not cast_ready() or any(not hasattr(Cm, w) for w in who):
        raise RuntimeError("shot %s needs Artist A's cast %s (fish_cast.CAST_READY is not True yet)" % (name, who))

def bake_shot(name, builder, jobs, median, deps=(), v=1, warm=.25, front=None, who=("hero",), fixed=None):
    """jobs: [(builder kwargs, {key: 'full' | (plane tag, box)})]; the FIRST job is the grade reference (a full picture)."""
    need_cast(name, who)
    def make():
        return B.bake(builder, jobs, front=front, median=median, warm=warm, fixed=fixed)
    pv = "pv" if os.environ.get("B_PREVIEW") else ""
    cast_src = hashlib.sha1(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fish_cast.py"), "rb").read()).hexdigest()[:10]
    return B.kept(name, make, deps=tuple(deps) + (builder, bake_shot), v=v, pv=pv, cast=cast_src)     # A's cast edits re-bake the shot

def lit(L, glows=(), haze=(), rays=None, bloom=(.8, .3, (1, .86, .66)), vig=.16, sat=.97, motes=None, vig_col=(.1, .07, .1)):
    Lp = dict(glow=list(glows), haze=list(haze), bloom=bloom, vig=vig, sat=sat, vig_col=vig_col)
    if rays: Lp["rays"] = rays; Lp["sun"] = rays.get("src", (540, 300))
    if motes: Lp["motes"] = motes
    return Lp

def face_fill(p, hx, hy, r, col="#fff0dc", k=.18):
    """the warm front fill on a ball face (crow lesson: a back-lit face must not go grey)"""
    p.add(ellipse(hx - r * .1, hy + r * .05, r * .9, r * .85), col, alpha=k, blur=r * .3, clip=p.a)

def catch(p, an, r):
    """eye catchlights where A's head reports its eyes (if it does)"""
    for e in (an or {}).get("eyes", ()) or ():
        p.flat(ellipse(e[0] + r * .03, e[1] - r * .05, r * .035, r * .035), "#ffffff", alpha=.9)

def H_(**kw): return CC().HSPEC(**kw)

def cloth_model(p, L, thr=.24, rim_col=(1, .86, .82), k=1.0, seed=0):
    """model a dark flat garment (black uniforms) painted by the cast: a light-side lift, long soft folds, a rim on the light edge.
    Only touches dark paint inside the figure (ink lines are thin and are kept by eroding the mask)."""
    a = p.a; st_ = p.straight(); lum = st_ @ np.float32([.3, .59, .11])
    d = ((a > .9) & (lum < thr)).astype(np.uint8)
    if d.sum() < 500: return
    d = cv2.erode(d, np.ones((7, 7), np.uint8)).astype(np.float32); d = cv2.GaussianBlur(d, (0, 0), 3)
    ys, xs = np.nonzero(d > .05); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    lx = -1.0 if L[0] < 0 else 1.0
    tx = (xx - x0) / max(1, x1 - x0); tx = tx if lx > 0 else 1 - tx
    ty = (yy - y0) / max(1, y1 - y0)
    rng = np.random.default_rng(seed)
    ph = cv2.resize(rng.uniform(0, 6.28, (8, 3)).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    folds = .5 + .5 * np.sin(xx / 26.0 + ph * 1.4 + yy / 300.0)
    folds = folds ** 3
    lift = (.10 * tx ** 1.5 + .06 * (1 - ty) + .09 * folds * (.4 + .6 * tx)) * k
    dk = d[y0:y1, x0:x1][..., None]
    tint = np.float32([.9, .86, 1.0])
    st_[y0:y1, x0:x1] = st_[y0:y1, x0:x1] + dk * lift[..., None] * tint
    # rim: where the garment ends on the light side
    sh = int(10 * lx); M = np.float32([[1, 0, -sh], [0, 1, 0]])
    full = (a > .5).astype(np.float32)
    rim = np.clip(full - cv2.warpAffine(full, M, (W, H)), 0, 1) * cv2.dilate(d, np.ones((15, 15), np.uint8))
    rim = cv2.GaussianBlur(rim, (0, 0), 2.5)[..., None]
    st_ = st_ + rim * .55 * k * np.float32(rim_col)
    p.rgb = np.clip(st_, 0, 1) * a[..., None]


# ---------------------------------------------------------------------- people helpers (A's cast, read only)
def nb_on(p, x, y, w, ang, L, rd, state, persp=(0.0, 0.0), view="cover", ink=7):
    Cm = CC(); return Cm.notebook(p, Cm.nb_quad(x, y, w, ang, persp), L, rd, state=state, view=view, ink=ink)

def standin(p, hx, hy, r, col, L, rd=None):
    """PREVIEW ONLY while A's cast lacks this person: a ball head and a dark bean (never baked into a part: need_cast guards)"""
    form(p, ellipse(hx, hy + r * 2.6, r * 1.35, r * 1.8), col, light=L, ink=10, R=r)
    form(p, ellipse(hx, hy, r, r), "#f4ece6", light=L, ink=10, R=r)
    for sx in (-.35, .35): p.flat(ellipse(hx + sx * r, hy - r * .05, r * .09, r * .14), "#1a1014")

def person(name, p, hx, hy, r, yaw, pitch, spec, L, rd, which=None, standin_col="#1d1b24", **kw):
    """a named person from A's cast if it exists (fishmonger, assistant, complainer), else (preview only) a stand-in"""
    Cm = CC(); fn = getattr(Cm, name, None)
    if fn is None:
        if not os.environ.get("B_PREVIEW"): raise RuntimeError("fish_cast.%s is not built yet" % name)
        standin(p, hx, hy, r, standin_col, L, rd); return {}
    if which is not None: kw["which"] = which
    if os.environ.get("B_PREVIEW"):
        try:
            return fn(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw)
        except Exception as e:
            print("preview stand-in for %s: %s" % (name, e)); standin(p, hx, hy, r, standin_col, L, rd); return {}
    return fn(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw)


# ====================================================================== SHOT 5: inside the perfume shop door, the peek
S5_L = (-.15, -.4, .85); S5_RD = (0, -1, 0)
def _s5_build(step=0, peek=1.0, part="all"):
    far, front = Plane(), Plane(); B.perfume_door_set(far, front, S5_L, seed=5)
    hero = Plane(); hero.ink_k = 1.1
    asl, asr = Plane(), Plane()
    Cm = CC(); hx, hy, r = 540, 960 + (8 if step else -5), 236      # chest-up (lead gate): big head, the torso runs off the bottom
    if part in ("all", "hero"):
        def nb(p):
            nb_on(p, hx - 8, hy + 700, 400, -3, S5_L, S5_RD, "drop", persp=(.03, .05))
        Cm.hero(hero, hx, hy, r, 20, 4, H_(eyes="open", mouth="smile", brows="calm", lid=.18, look=(-.05, 0)), S5_L, S5_RD, ink=14,
                bottom=5.0, arms=[dict(sh="far", hand=(hx - 215, hy + 820), bend=-.08, hr=r * .27), dict(sh="near", hand=(hx + 205, hy + 830), bend=.08, hr=r * .27)],
                prop=nb, swing=(.6 if step else -.6), lean=(.02 if step else -.02), w=1.12)
        face_fill(hero, hx, hy, r)
    if part in ("all", "assist"):
        for (p, x, yaw, which) in ((asl, 100, 40, 1), (asr, 982, -40, 2)):
            person("assistant", p, x, 600, 112, yaw, 6, H_(eyes="wide", mouth="smile", brows="up", look=(.35 if which == 1 else -.35, 0)), S5_L, S5_RD, which=which, bottom=14.0)
            cloth_model(p, S5_L, seed=which)
    occl = np.clip(hero.a, 0, 1)
    Lp = lit(S5_L, glows=[(540, 520, 520, (1, .9, .74), .55), (540, 420, 200, (1, .97, .88), .5), (220, 640, 220, (1, .82, .72), .2), (860, 640, 220, (1, .82, .72), .2)],
             haze=[(300, 1000, "#ffe8dc", .08)], rays=dict(src=(540, 420), mask=np.clip(1 - occl, 0, 1) * (np.arange(H)[:, None] < 1150), k=.22, length=.5, tint=(1, .9, .78)),
             motes=dict(box=(300, 300, 780, 1100), n=40, seed=5, col="#fff4e4"))
    layers = [(far, dict(blur=1.6)), (asl, dict(blur=.6)), (asr, dict(blur=.6)), (front, dict(blur=1.0)), (hero, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, asl=asl, asr=asr)

def _s5_states():
    jobs = [(dict(step=0), {"full": "full", "hero0": ("hero", None), "asl": ("asl", None), "asr": ("asr", None), "front": ("front", None)}),
            (dict(step=1, part="hero"), {"hero1": ("hero", None)}),
            (dict(part="none"), {"plate": "full"})]
    return bake_shot("s5", _s5_build, jobs, median=76, fixed=(.03, 1.25), deps=(person, nb_on, face_fill, lit), v=1, who=("hero", "notebook", "assistant"))

def shot5(c, f, st):
    S = _s5_states(); lf = st.get("lf", f - 431)
    sl = chan(st, "assistants", "slide", None)
    t = float(sl) if sl is not None else ease((f - swap_frame(st, "assistants", "peek", 462)) / 10.0)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["asl"], dx=-150 * (1 - t)); B.put(c, S["asr"], dx=160 * (1 - t))
        B.put(c, S["front"])
        step = (lf // 8) % 2; bob = -4 * abs(math.sin(lf * math.pi / 16))
        B.put(c, S["hero1" if step else "hero0"], dy=bob)
        motes(c, f, (300, 260, 780, 1080), n=12, seed=5, col=(1, .95, .85), src=(540, 420))
DRIFT["5"] = (0.0, -0.3)
SHOTS = {5: shot5}


# ====================================================================== SHOT 6: low in the ambush, two bottles like pistols
S6_L = (-.1, -.5, .85); S6_RD = (0, -1, 0)
def _bottle_hold(x_off, y_off, h, col, ang=0.0, L=S6_L):
    def f(p, hand):
        B.bottle(p, hand[0] + x_off, hand[1] + y_off, h, col=col, L=L, kind=0, ink=5)
    return f

def _s6_build(nb_state="drop", part="all"):
    far, front = Plane(), Plane(); B.perfume_aisle_set(far, front, S6_L, seed=6)
    hero, a1, a2 = Plane(), Plane(), Plane(); hero.ink_k = 1.1
    Cm = CC(); hx, hy, r = 610, 640, 165
    if part in ("all", "hero"):
        def nb(p):     # the notebook hugged low against his far side, cover to us, turned away from the spray
            nb_on(p, 520, 990, 360, -6, S6_L, S6_RD, nb_state, persp=(-.04, .04))
        Cm.hero(hero, hx, hy, r, 34, 8, H_(eyes="squint", mouth="grit", brows="angry", look=(.35, .1)), S6_L, S6_RD, ink=13, bottom=8.0,
                shrug=.6, lean=.03, w=1.1, prop=nb,
                arms=[dict(sh="far", hand=(350, 1110), bend=-.12, hr=r * .27), dict(sh="near", hand=(700, 1120), bend=.15, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    if part in ("all", "assist"):
        person("assistant", a1, 60, 470, 135, 55, -4, H_(eyes="wide", mouth="laugh", brows="up", look=(.4, .1)), S6_L, S6_RD, which=1, bottom=12.0,
               arms=[dict(sh="near", hand=(300, 470), bend=-.1, hr=135 * .28, hold=_bottle_hold(-10, 70, 150, "#f3b6c2"))])
        cloth_model(a1, (.6, -.5, .8), seed=1, k=1.2)
        def fan(p, hand):
            B.blotter_fan(p, hand[0], hand[1], 5, 170, -150, -95, L=S6_L)
        person("assistant", a2, 1020, 440, 135, -55, -4, H_(eyes="wide", mouth="smile", brows="up", look=(-.4, .1)), S6_L, S6_RD, which=2, bottom=12.0,
               arms=[dict(sh="far", hand=(980, 760), bend=.2, hr=135 * .28, hand_under=fan),
                     dict(sh="near", hand=(790, 440), bend=.1, hr=135 * .28, hold=_bottle_hold(10, 70, 150, "#e8c4e8"))])
        cloth_model(a2, (-.6, -.5, .8), seed=2, k=1.2)
    occl = np.clip(hero.a + a1.a + a2.a, 0, 1)
    Lp = lit(S6_L, glows=[(540, 120, 420, (1, .92, .8), .5), (540, 700, 300, (1, .96, .9), .35)], haze=[(380, 900, "#ffeef0", .08)],
             motes=dict(box=(200, 200, 900, 900), n=40, seed=6, col="#fff4f4"))
    layers = [(far, dict(blur=2.0)), (hero, {}), (a1, {}), (a2, {}), (front, dict(blur=1.5))]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, assist=a1, a2=a2)

def _s6_states():
    jobs = [(dict(nb_state="drop"), {"full": "full", "hero0": ("hero", None), "a1": ("assist", None), "a2": ("a2", None), "front": ("front", None)}),
            (dict(nb_state="spritz", part="hero"), {"hero1": ("hero", None)}),
            (dict(part="none"), {"plate": "full"})]
    return bake_shot("s6", _s6_build, jobs, median=70, fixed=(.03, 1.25), deps=(person, nb_on, face_fill, lit, _bottle_hold), v=1, who=("hero", "notebook", "assistant"))

def spray(c, f, f0, x0, y0, x1, y1, seed=0, n=10, col=(1, .96, .98), k=1.0):
    """live mist from a nozzle toward a target: soft puffs travelling and growing, fading (never a white-out)"""
    rng = np.random.default_rng(seed)
    for i in range(n):
        ph = rng.uniform(0, 1); sp = rng.uniform(.035, .06); s = rng.normal(0, .35)
        t = ((f - f0) * sp + ph) % 1.0
        x = x0 + (x1 - x0) * t + s * 90 * t; y = y0 + (y1 - y0) * t + s * 60 * t
        rr = 14 + 70 * t; a = .32 * k * math.sin(math.pi * min(1, t * 1.1))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a)); pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, rr * .45))
        c.drawCircle(x, y, rr, pt)

def shot6(c, f, st):
    S = _s6_states(); lf = st.get("lf", f - 495)
    sw = swap_frame(st, "notebook", "spritz_strip", 522)
    a_in = ease_out(lf / 10.0)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["hero1" if f >= sw else "hero0"])
        B.put(c, S["a1"], dx=-160 * (1 - a_in)); B.put(c, S["a2"], dx=170 * (1 - a_in))
        k = 1.0 if lf < 50 else max(.25, 1 - (lf - 50) / 30)
        spray(c, f, 495, 300, 540, 460, 900, seed=1, k=k); spray(c, f, 495, 790, 515, 500, 900, seed=2, k=k)
        B.put(c, S["front"])
DRIFT["6"] = (0.0, -0.35)
SHOTS[6] = shot6


# ====================================================================== SHOT 7: profile at the shelf by the window; the price, the clam
S7_L = (.25, -.45, .8); S7_RD = (1, -.3, 0)
def _s7_build(tod="day", pose="tip", part="all"):
    far, front = Plane(), Plane(); B.perfume_window_set(far, front, S7_L, tod=tod, seed=7)
    hero, a2 = Plane(), Plane(); hero.ink_k = 1.1
    Cm = CC(); hx, hy, r = 450, 960, 236      # chest-up (lead gate)
    if part in ("all", "assist"):
        person("assistant", a2, 920, 760, 80, -30, 0, H_(eyes="happy", mouth="smile"), S7_L, S7_RD, which=2, bottom=10.0,
               arms=[dict(sh="near", hand=(875, 890), bend=.1, hr=80 * .28, hand_under=lambda p, h: B.blotter_fan(p, h[0], h[1], 4, 100, -130, -80, L=S7_L))])
        cloth_model(a2, S7_L, seed=3)
    if part in ("all", "hero"):
        if pose in ("tip", "read"):
            spec = H_(eyes="open", lid=0.0, mouth="flat", brows="calm", look=(.25, -.5)) if pose == "tip" else \
                   H_(eyes="squint", lid=0.0, mouth="o", brows="up", look=(.25, -.6))
            def nb(p): nb_on(p, hx + 30, hy + 720, 320, 6, S7_L, S7_RD, "spritz", persp=(.3, .05))
            def tipped(p, hand):
                tmp = Plane(); B.bottle(tmp, hand[0], hand[1] + 70, 150, col="#f6d6a0", L=S7_L, kind=0, ink=5)
                q = B.CC().roll_plane(tmp, 150, hand[0], hand[1] + 20) if hasattr(B.CC(), "roll_plane") else tmp
                B.CC().over(p, q)
                p.flat(ellipse(hand[0] + 6, hand[1] - 92, 22, 9), "#fbf6ea"); p.ink(ellipse(hand[0] + 6, hand[1] - 92, 22, 9), 3)   # the blank price tag underneath
            Cm.hero(hero, hx, hy, r, 80, -16, spec, S7_L, S7_RD, ink=14, bottom=5.0, w=1.08, prop=nb,
                    arms=[dict(sh="far", hand=(hx - 50, hy + 760), bend=-.2, hr=r * .27, front=True),
                          dict(sh="near", hand=(hx + 285, hy - 250), bend=.45, hr=r * .27, hold=tipped, before_head=False)])
        else:   # the clam: arms crossed over the notebook and the wallet, lips pressed, smug-safe
            def nb(p):
                nb_on(p, hx + 50, hy + 720, 360, 4, S7_L, S7_RD, "spritz", persp=(.3, .05))
                p.flat(box_(hx - 40, hy + 760, hx + 160, hy + 880), "#3a2a24"); p.ink(box_(hx - 40, hy + 760, hx + 160, hy + 880), 5)   # the wallet
            Cm.hero(hero, hx, hy, r, 26, 2, H_(eyes="half", mouth="flat", brows="smug", look=(.25, 0)), S7_L, S7_RD, ink=14, bottom=5.0, w=1.12, prop=nb, shrug=.2,
                    arms=[dict(sh="far", hand=(hx + 200, hy + 620), bend=-.3, hr=r * .27), dict(sh="near", hand=(hx + 225, hy + 800), bend=.35, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    occl = np.clip(hero.a, 0, 1)
    wc = (1, .92, .78) if tod == "day" else (1, .72, .42)
    Lp = lit(S7_L, glows=[(780, 380, 560, wc, .55), (780, 330, 200, (1, .97, .9), .45)], haze=[(250, 1000, "#ffeadc", .08)],
             rays=dict(src=(800, 320), mask=np.clip(1 - occl, 0, 1) * (np.arange(H)[:, None] < 1150), k=.2, length=.5, tint=wc),
             motes=dict(box=(500, 200, 1050, 1000), n=40, seed=7, col="#fff0dc"))
    layers = [(far, dict(blur=1.8)), (a2, dict(blur=2.5)), (front, dict(blur=.8)), (hero, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, a2=a2)

def _s7_states():
    jobs = [(dict(tod="day", pose="tip"), {"full": "full", "tip": ("hero", None), "front": ("front", None)}),
            (dict(tod="day", pose="read", part="hero"), {"read": ("hero", None)}),
            (dict(tod="day", pose="clam", part="hero"), {"clam": ("hero", None)}),
            (dict(tod="day", part="assist"), {"plate_day": "full"}),
            (dict(tod="eve", part="assist"), {"plate_eve": "full"}),
            (dict(tod="eve", pose="clam", part="hero"), {"clam_eve": ("hero", None)})]
    return bake_shot("s7", _s7_build, jobs, median=70, fixed=(.03, 1.25), deps=(person, nb_on, face_fill, lit), v=1, who=("hero", "notebook", "assistant"))

def shot7(c, f, st):
    S = _s7_states()
    d = cur_drawing(st, "hero", None)
    if d is None: d = "wallet_clam" if f >= 618 else ("price_read" if f >= 591 else "bottle_tip_profile")
    if f >= 618: d = "wallet_clam"            # the clam lands on the vowel of "closed" (617) + 1 (critic MOT-02; the beats key 625)
    elif d == "wallet_clam": d = "price_read"
    key = {"price_read": "read", "wallet_clam": "clam"}.get(d, "tip")
    ev = float(((st.get("light") or {}).get("warm")) if (st.get("light") or {}).get("warm") is not None else ease((f - 669) / 30.0))
    with cam(c, st):
        B.put(c, S["plate_day"])
        if ev > 0: B.put(c, S["plate_eve"], alpha=ev)
        if key == "clam":
            dy = float(chan(st, "hero", "dy", 0.0) or 0.0)
            B.put(c, S["clam"], dy=dy)
            if ev > 0: B.put(c, S["clam_eve"], dy=dy, alpha=ev)
        else: B.put(c, S[key])
        motes(c, f, (520, 200, 1060, 1000), n=14, seed=7, col=(1, .9, .75), src=(800, 320))
DRIFT["7"] = (0.4, 0.0)
SHOTS[7] = shot7


# ====================================================================== the office colleagues (B's own, built with A's person())
COLLEAGUE = {
    1: dict(top="#a8c4dc", kind="shirt", inner=None, hair="short", hair_col="#4a3426", w=1.02),          # side-parting, pale blue shirt
    2: dict(top="#b8a4d0", kind="cardigan", inner="#efe6f4", hair="pony", hair_col="#2a1c18", w=.96),    # high ponytail, lilac blouse
    3: dict(top="#c8c0b0", kind="jumper", hair=None, hair_col="#8a7a6a", beard=None, w=1.1),           # bald, oatmeal jumper
}
def colleague(p, which, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    Cm = CC()
    base = "shopper1" if which != 2 else "shopper2"
    try:
        return Cm.person(p, base, hx, hy, r, yaw, pitch, spec, L, rd, outfit=COLLEAGUE[which], **kw)
    except Exception as e:
        if not os.environ.get("B_PREVIEW"): raise
        print("preview stand-in colleague", e); standin(p, hx, hy, r, COLLEAGUE[which]["top"], L, rd); return {}

def shift_plane(p, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]]); q = Plane()
    q.rgb = cv2.warpAffine(p.rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0); q.a = cv2.warpAffine(p.a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    return q

def lean_plane(p, ang, px, py):
    return CC().roll_plane(p, ang, px, py)

def pre_lean(final, ang, pivot):
    """where to draw a point so that lean_plane(.., ang, *pivot) puts it at `final`"""
    M = cv2.getRotationMatrix2D((float(pivot[0]), float(pivot[1])), ang, 1.0)
    return float(M[0, 0] * final[0] + M[0, 1] * final[1] + M[0, 2]), float(M[1, 0] * final[0] + M[1, 1] * final[1] + M[1, 2])


# ====================================================================== SHOT 8: high over the partition, the sniff circle
S8_L = (-.1, -.55, .8); S8_RD = (0, -1, 0)
def _s8_build(part="all", blink=False):
    far, front = Plane(), Plane(); B.office_high_set(far, front, S8_L, seed=8, desk_y=1130)
    hero, c1, c2, c3 = Plane(), Plane(), Plane(), Plane(); hero.ink_k = 1.1
    Cm = CC(); hx, hy, r = 540, 880, 205     # pushed in (lead gate): chest-up, the desk cuts him at mid-chest
    bliss = H_(eyes="closed", mouth="smile", brows="up", look=(0, -.3))
    if part in ("all", "c3"):
        colleague(c3, 3, 545, 380, 120, 0, -18, bliss, S8_L, S8_RD, bottom=5.0)
        c3.a[466:] = 0; c3.rgb[466:] = 0
    if part in ("all", "hero"):
        def nb(p): pass
        Cm.hero(hero, hx, hy, r, 8, 14, H_(eyes="closed" if blink else "open", mouth="flat", brows="skeptic", look=(0, 0)), S8_L, S8_RD, ink=14, bottom=4.0, w=1.12,
                arms=[dict(sh="far", hand=(hx - 150, hy + 400), bend=-.2, hr=r * .28), dict(sh="near", hand=(hx + 160, hy + 400), bend=.2, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    if part in ("all", "c12"):
        for (pl_, which, fin, ang, piv, yaw) in ((c1, 1, (215, 700), 22, (215, 700), 40), (c2, 2, (865, 700), -22, (865, 700), -40)):
            t = Plane(); x, y = fin
            colleague(t, which, x, y, 165, yaw, -18, bliss, S8_L, S8_RD, bottom=9.0)
            B.CC().over(pl_, lean_plane(t, ang, *piv))
    if part in ("all", "desk", "hero"):
        nb_on(front, 370, 1180, 200, -8, S8_L, S8_RD, "spritz", persp=(0, .35))
    occl = np.clip(hero.a + c1.a + c2.a, 0, 1)
    Lp = lit(S8_L, glows=[(540, 120, 620, (.9, .98, 1), .45), (540, 240, 260, (1, 1, .97), .35)], haze=[(200, 700, "#e8f4f4", .1)],
             motes=dict(box=(100, 200, 980, 900), n=30, seed=8, col="#f0faff"), vig_col=(.08, .1, .12))
    layers = [(far, dict(blur=2.0)), (c3, dict(blur=.8)), (hero, {}), (front, {}), (c1, {}), (c2, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, c1=c1, c2=c2, c3=c3)

def _s8_states():
    hx_ = 540
    jobs = [(dict(), {"full": "full", "c3": ("c3", (0, 0, W, 690)), "c1": ("c1", None), "c2": ("c2", None)}),
            (dict(part="hero"), {"base": "full"}),        # the plate with the hero and the desk, no colleagues
            (dict(part="hero", blink=True), {"blink": ("hero", (hx_ - 230, 640, hx_ + 230, 1060))})]   # the eyes shut (planned 3-frame blink)
    return bake_shot("s8", _s8_build, jobs, median=60, fixed=(.03, 1.2), deps=(colleague, lean_plane, nb_on, face_fill, lit), v=1, who=("hero", "notebook"))

def shot8(c, f, st):
    S = _s8_states(); lf = st.get("lf", f - 720)
    rise = chan(st, "colleagues", "rise", None); rise = float(rise) if rise is not None else ease((f - 746) / 10.0)
    lean_in = ease_out(lf / 8.0)
    with cam(c, st):
        B.put(c, S["base"])
        if act(st, "hero").get("blink") or (act(st, "hero").get("eyes") == "closed"): B.put(c, S["blink"])
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 478))
        B.put(c, S["c3"], dy=200 * (1 - rise)); c.restore()
        bob = 4 * math.sin(lf / 9.0)
        B.put(c, S["c1"], dx=-120 * (1 - lean_in), dy=bob); B.put(c, S["c2"], dx=120 * (1 - lean_in), dy=-bob)
DRIFT["8"] = (0.0, 0.35)
SHOTS[8] = shot8


# ====================================================================== SHOT 9: close, the glance down and the smug turn to the lens
S9_L = (-.3, -.45, .8); S9_RD = (.2, -1, 0)
S9_POSES = {"close_34R": (34, 0, dict(eyes="open", mouth="flat", brows="calm", look=(.25, 0))),
            "glance_down": (30, 12, dict(eyes="open", lid=.35, mouth="flat", brows="calm", look=(.05, .6))),
            "turn1": (20, 4, dict(eyes="half", mouth="smirk", brows="smug", look=(-.1, 0))),
            "turn2": (9, 0, dict(eyes="half", mouth="smirk", brows="smug", look=(-.05, 0))),
            "smug": (0, 0, dict(eyes="half", lid=.3, mouth="smirk", brows="smug", look=(0, 0)))}
def _s9_build(pose="close_34R", part="all"):
    far, soft = Plane(), Plane(); B.office_close_set(far, None or Plane(), S9_L, seed=9)
    for y in range(0, 760, 34):      # venetian blinds over the bright windows (lead gate: the glass was one flat field)
        far.stroke([(-40, y), (W + 40, y + 6)], 9, 9, "#6a8a92", alpha=.45, taper=(0, 0)); far.stroke([(-40, y + 9), (W + 40, y + 15)], 3, 3, "#ffffff", alpha=.5, taper=(0, 0))
    far.multiply(box_(-40, -40, W + 40, 760), (.86, .9, .92), alpha=1.0, clip=np.clip(np.abs(np.arange(W)[None, :] - 545) / 540.0, 0, 1) * np.ones((H, 1)))
    hero = Plane(); hero.ink_k = 1.15
    Cm = CC(); hx, hy, r = 545, 960, 245      # chest-up (lead gate)
    bliss = H_(eyes="closed", mouth="o", brows="up", look=(0, -.3))      # sniffing: eyes shut, nose up, a little "o"
    if part in ("all", "soft"):
        for (which, x, ang, yaw) in ((1, 175, 16, 52), (2, 905, -16, -52)):
            t = Plane(); colleague(t, which, x, 560, 150, yaw, -18, bliss, S9_L, S9_RD, bottom=8.0)
            for sx in (-1, 1):      # sniff lines off the nose, toward him
                nx = x + (60 if yaw > 0 else -60); t.stroke([(nx + 30 * sx * 0 + (40 if yaw > 0 else -40), 560 + 18 * sx), (nx + (90 if yaw > 0 else -90), 560 + 34 * sx)], 4, 1.5, "#6a7a80", alpha=.7, taper=(.1, .8))
            B.CC().over(soft, lean_plane(t, ang, x, 560))
    if part in ("all", "hero"):
        yaw, pitch, sp = S9_POSES[pose]
        Cm.hero(hero, hx, hy, r, yaw, pitch, H_(**sp), S9_L, S9_RD, ink=15, bottom=4.6, w=1.25)
        face_fill(hero, hx, hy, r, k=.22)
    occl = np.clip(hero.a, 0, 1)
    Lp = lit(S9_L, glows=[(560, 300, 600, (.92, .98, 1), .5), (560, 260, 220, (1, 1, .96), .4), (950, 1150, 300, (1, .82, .55), .25)],
             haze=[(150, 700, "#eef8f8", .1)], vig_col=(.08, .1, .12))
    layers = [(far, dict(blur=4.0)), (soft, dict(blur=1.5)), (hero, {})]
    return layers, Lp, occl, dict(far=far, soft=soft, hero=hero)

def _s9_states():
    jobs = [(dict(pose="close_34R"), {"plate": ("far", None), "soft": ("soft", None), "close_34R": ("hero", None)})]
    jobs[0] = (dict(pose="close_34R"), {"full": "full", "close_34R": ("hero", None)})
    jobs += [(dict(pose=p, part="hero"), {p: ("hero", None)}) for p in ("glance_down", "turn1", "turn2", "smug")]
    jobs += [(dict(part="soft"), {"plate": "full"})]
    return bake_shot("s9", _s9_build, jobs, median=62, fixed=(.03, 1.2), deps=(colleague, lean_plane, face_fill, lit), v=1)

def shot9(c, f, st):
    S = _s9_states()
    d = cur_drawing(st, "hero", None) or ("smug_to_lens" if f >= 828 else ("glance_down" if f >= 799 else "close_34R"))
    if d == "smug_to_lens":
        a = act(st, "hero"); b = a.get("blend")
        k = "smug"
        if a.get("drawing") == "glance_down" and b is not None:
            b = float(b); k = "turn1" if b < .5 else ("turn2" if b < 1 else "smug")
        elif f < 832: k = ("turn1", "turn2", "smug")[max(0, min(2, (f - 828) // 2))]
        d = k
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S.get(d, S["close_34R"]), dy=breath(f, 120, 2.0))
DRIFT["9"] = (0.0, -0.3)
SHOTS[9] = shot9


# ====================================================================== SHOT 10: between the two doors, sniff left, sniff right
S10_L = (-.1, -.45, .85); S10_RD = (0, -1, 0)
def _s10_build(pose="between", part="all"):
    far, front = Plane(), Plane(); B.street_doors_set(far, front, S10_L, seed=10)
    hero = Plane(); hero.ink_k = 1.1
    Cm = CC(); hx, hy, r = 540, 950, 228      # chest-up (lead gate)
    def nb(p): nb_on(p, hx - 190, hy + 720, 330, -12, S10_L, S10_RD, "spritz", persp=(.1, .05))
    if part in ("all", "hero"):
        if pose == "between":
            Cm.hero(hero, hx, hy, r, 8, 2, H_(eyes="open", mouth="flat", brows="calm"), S10_L, S10_RD, ink=14, bottom=5.0, w=1.2, prop=nb,
                    arms=[dict(sh="far", hand=(hx - 165, hy + 800), bend=-.2, hr=r * .28), dict(sh="near", hand=(hx + 250, hy + 830), bend=.15, hr=r * .28)])
        elif pose == "left":
            Cm.hero(hero, hx, hy, r, -30, 8, H_(eyes="closed", mouth="o", brows="up"), S10_L, S10_RD, ink=14, bottom=5.0, w=1.2, prop=nb,
                    arms=[dict(sh="left", hand=(hx - 165, hy + 85), bend=-.55, hr=r * .28, before_head=False),
                          dict(sh="right", hand=(hx + 250, hy + 830), bend=.15, hr=r * .28)])
        else:
            Cm.hero(hero, hx, hy, r, 30, 8, H_(eyes="squint", mouth="frown", brows="angry"), S10_L, S10_RD, ink=14, bottom=5.0, w=1.2, prop=nb,
                    arms=[dict(sh="right", hand=(hx + 165, hy + 85), bend=.55, hr=r * .28, before_head=False),
                          dict(sh="left", hand=(hx - 165, hy + 800), bend=-.2, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    occl = np.clip(hero.a, 0, 1)
    Lp = lit(S10_L, glows=[(560, 820, 560, (1, .78, .55), .55), (560, 820, 200, (1, .93, .8), .45), (60, 760, 260, (.6, .95, 1), .35), (1030, 760, 260, (1, .75, .82), .35)],
             haze=[(600, 1100, "#f0b890", .12)], rays=dict(src=(560, 820), mask=np.clip(1 - occl, 0, 1) * (np.arange(H)[:, None] < 1100), k=.25, length=.5, tint=(1, .8, .6)),
             motes=dict(box=(250, 400, 850, 1100), n=30, seed=10, col="#ffe0c0"))
    layers = [(far, dict(blur=2.2)), (front, dict(blur=.8)), (hero, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero)

def _s10_states():
    jobs = [(dict(pose="between"), {"full": "full", "between": ("hero", None)}),
            (dict(pose="left", part="hero"), {"left": ("hero", None)}),
            (dict(pose="right", part="hero"), {"right": ("hero", None)}),
            (dict(part="none"), {"plate": "full"})]
    return bake_shot("s10", _s10_build, jobs, median=55, fixed=(.03, 1.15), deps=(nb_on, face_fill, lit), v=1, who=("hero", "notebook"))

def fly(c, f, cx, cy, rad=70, seed=0):
    """a small fly circling a point (a dark body, two blurred wing flicks, a faint path)"""
    a = f * .35 + seed; x = cx + math.cos(a) * rad + 10 * math.sin(f * .9); y = cy + math.sin(a) * rad * .55 + 6 * math.cos(f * 1.3)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(.12, .1, .12, 1)); c.drawCircle(x, y, 5.5, sh)
    w = skia.Paint(AntiAlias=True, Color=skia.Color4f(.9, .95, 1, .7)); w.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5))
    fl = 1 if (f // 2) % 2 else -1
    c.drawOval(skia.Rect.MakeXYWH(x - 9, y - 9 + fl * 2, 9, 6), w); c.drawOval(skia.Rect.MakeXYWH(x + 1, y - 9 - fl * 2, 9, 6), w)
    for k in range(1, 4):
        b = a - k * .25; px, py = cx + math.cos(b) * rad, cy + math.sin(b) * rad * .55
        c.drawCircle(px, py, 1.5, skia.Paint(AntiAlias=True, Color=skia.Color4f(.2, .18, .2, .25 / k)))

def shimmer(c, f, cx, cy, k):
    """the faint pink perfume shimmer rising off a sleeve: small sparkles and wisps drifting up"""
    rng = np.random.default_rng(3)
    for i in range(16):
        ph = rng.uniform(0, 1); sp = rng.uniform(.01, .02); t = (f * sp + ph) % 1.0
        x = cx + rng.uniform(-60, 60) + 18 * math.sin(f / 14 + i); y = cy - t * 260
        a = k * .8 * math.sin(math.pi * t)
        if a <= .01: continue
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .62, .78, a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))
        c.drawCircle(x, y, rng.uniform(4, 9), p)
        if i % 3 == 0: c.drawCircle(x, y, 2.5, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, a)))

def shot10(c, f, st):
    S = _s10_states()
    d = cur_drawing(st, "hero", None) or ("sniff_right_frown" if f >= 943 else ("sniff_left" if f >= 900 else "between_doors_34"))
    if 900 <= f < 943 and d == "between_doors_34": d = "sniff_left"       # "choose": vowel 899, land at S+1 (critic MOT-03)
    key = {"sniff_left": "left", "sniff_right_frown": "right"}.get(d, "between")
    sh = chan(st, "hero", "shimmer", None); sh = float(sh) if sh is not None else ease((f - 954) / 20)
    with cam(c, st):
        B.put(c, S["plate"]); B.put(c, S[key], dy=breath(f, 110, 2.0))
        if key == "left": fly(c, f, 380, 1030, 90)
        if key == "right": shimmer(c, f, 705, 1040, sh)
DRIFT["10"] = (0.0, -0.3)
SHOTS[10] = shot10


# ====================================================================== SHOT 11: from a first-floor window, the tug-of-war
S11_L = (-.25, -.5, .8); S11_RD = (.6, -.8, 0)
def shoes(p, x, y, r, L, n=2, gap=.5, col="#3a3034"):
    for k in range(n):
        sx = x + (k - (n - 1) / 2) * r * gap * 2
        form(p, ellipse(sx, y, r * .42, r * .26), col, light=L, ink=7, R=r * .2)

def _s11_build(tug=False, part="all"):
    far, front = Plane(), Plane(); B.street_high_set(far, front, S11_L, seed=11)
    hero, fm, a1 = Plane(), Plane(), Plane(); hero.ink_k = 1.0
    Cm = CC(); hx, hy, r = 540, 600, 158      # closer (lead gate): all three big and overlapping
    st_ = 1.0 if tug else 0.0
    lh = (hx - 235 - 30 * st_, hy + 235 - 25 * st_); rh = (hx + 235 + 30 * st_, hy + 235 - 25 * st_)
    glare_l = H_(eyes="squint", mouth="grit", brows="angry", look=(.5, 0)); glare_r = H_(eyes="squint", mouth="grit", brows="angry", look=(-.5, 0))
    if part in ("all", "fm"):
        t = Plane(); fx, fy = 225 - 15 * st_, 600
        shoes(t, fx + 10, fy + 150 * 5.2, 150, S11_L)
        Cm.fishmonger(t, fx, fy, 150, 40, -14, glare_l, S11_L, S11_RD, ink=12, bottom=5.0,
                      arms=[dict(sh="near", hand=(lh[0] - 30, lh[1] + 4), bend=-.1, hr=150 * .3), dict(sh="far", hand=(lh[0] - 45, lh[1] + 34), bend=.15, hr=150 * .3)])
        B.CC().over(fm, lean_plane(t, -9 - 6 * st_, fx, fy + 720))
    if part in ("all", "a1"):
        t = Plane(); ax, ay = 860 + 15 * st_, 610
        shoes(t, ax - 10, ay + 140 * 5.2, 140, S11_L)
        person("assistant", t, ax, ay, 140, -40, -14, glare_r, S11_L, S11_RD, which=1, bottom=5.0,
               arms=[dict(sh="near", hand=(rh[0] + 30, rh[1] + 4), bend=.1, hr=140 * .3), dict(sh="far", hand=(rh[0] + 45, rh[1] + 34), bend=-.15, hr=140 * .3)])
        cloth_model(t, S11_L, seed=4)
        B.CC().over(a1, lean_plane(t, 9 + 6 * st_, ax, ay + 720))
    if part in ("all", "hero"):
        shoes(hero, hx, hy + r * 5.4, r, S11_L, gap=.75)
        def chin_nb(p):
            nb_on(p, hx, hy + r * 1.05, 200, 0, S11_L, S11_RD, "spritz", persp=(0, .2))
        Cm.hero(hero, hx, hy, r, 0, -12, H_(eyes="half", lid=.45, mouth="flat", brows="sad", look=(0, -.2)), S11_L, S11_RD, ink=12, bottom=5.2, w=1.1,
                shrug=.3 + .3 * st_, face=chin_nb,
                arms=[dict(sh="left", hand=lh, bend=-.05 * (1 - st_), hr=r * .3), dict(sh="right", hand=rh, bend=.05 * (1 - st_), hr=r * .3)])
        face_fill(hero, hx, hy, r)
    ppl = np.clip(hero.a + fm.a + a1.a, 0, 1)
    if ppl.any():       # long dusk shadows thrown toward the lens across the slabs (the sun low at the street's far end)
        M = np.float32([[1, .12, -.12 * 1240], [0, .55, 1240 * .45]])
        sh_ = cv2.GaussianBlur(cv2.warpAffine(ppl, M, (W, H)), (0, 0), 6)
        sh_[:1150] *= np.linspace(0, 1, 1150)[:, None] ** 4
        far.multiply(Mask(np.clip(sh_ * .55, 0, 1), 0, 0), (.42, .36, .5))
    rng = np.random.default_rng(11)
    # road detail below the kerb (lead gate: the lower third was one dark field): asphalt speckle, a drain, a manhole, leaves, lane paint
    road = rast(box_(-40, 1340, W + 40, H + 40)).full()
    for _ in range(900):
        x, y = rng.uniform(-20, W + 20), rng.uniform(1345, H); r_ = rng.uniform(1.5, 4)
        far.flat(ellipse(x, y, r_, r_ * .7), "#ffffff" if rng.random() < .5 else "#14121c", alpha=rng.uniform(.06, .16), clip=road)
    far.flat(box_(230, 1346, 400, 1392), "#2a2630"); far.ink(box_(230, 1346, 400, 1392), 4)
    for k in range(7): far.stroke([(246 + k * 22, 1352), (246 + k * 22, 1386)], 5, 5, "#6a6476", taper=(0, 0))
    form(far, ellipse(780, 1760, 150, 46), "#3a3644", light=S11_L, ink=5, R=20, flat=.5)
    for k in range(-3, 4): far.stroke([(780 + k * 34 - 12, 1730), (780 + k * 34 + 12, 1790)], 3, 3, "#5a5668", alpha=.8, clip=rast(ellipse(780, 1760, 140, 40)).full(), taper=(0, 0))
    for (x, y, a) in ((120, 1480, 20), (640, 1420, -40), (980, 1690, 60), (420, 1860, 10)):
        q = rot_pts([(x - 22, y), (x, y - 12), (x + 22, y), (x, y + 12)], a, x, y); far.flat(poly(q), "#c8783a"); far.ink(poly(q), 2)
    far.flat(box_(-40, 1600, 140, 1640), "#e8e4d8", alpha=.75); far.flat(box_(960, 1600, W + 40, 1640), "#e8e4d8", alpha=.75)
    for (x, y, rx, col) in ((260, 1520, 180, "#9fe0e4"), (820, 1600, 200, "#ffc0cc"), (520, 1780, 150, "#ffd8a8")):
        far.add(ellipse(x, y, rx * .8, rx * .16), col, alpha=.35, blur=14)
        far.stroke([(x - rx * .5, y), (x + rx * .5, y + 4)], 3, 2, col, alpha=.5, taper=(.3, .3))
    occl = ppl
    Lp = lit(S11_L, glows=[(540, -100, 700, (1, .78, .55), .5), (120, 820, 260, (.6, .95, 1), .3), (960, 820, 260, (1, .75, .82), .3)],
             haze=[(0, 500, "#f0b890", .1)], motes=dict(box=(100, 100, 980, 1200), n=30, seed=11, col="#ffe0c0"))
    layers = [(far, dict(blur=1.0)), (front, dict(blur=.6)), (hero, {}), (fm, {}), (a1, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, fm=fm, a1=a1)

def _s11_states():
    jobs = [(dict(tug=False), {"full": "full"}), (dict(tug=False, part="none"), {"plate": "full"})]
    for tug in (False, True):
        jobs.append((dict(tug=tug, part="ppl"), {}))
    jobs = jobs[:2] + [(dict(tug=False), {"h0": ("hero", None), "f0": ("fm", None), "s0": ("a1", None)}),
                       (dict(tug=True), {"h1": ("hero", None), "f1": ("fm", None), "s1": ("a1", None)})]
    return bake_shot("s11", _s11_build, jobs, median=55, fixed=(.03, 1.15), deps=(shoes, person, lean_plane, nb_on, face_fill, lit), v=1,
                     who=("hero", "notebook", "assistant", "fishmonger"))

def shot11(c, f, st):
    S = _s11_states()
    k = "1" if f >= 1032 else "0"        # "chose": vowel about 1031, the tug lands at S+1 (critic MOT-03; the beats key 1039)
    feet = chan(st, "hero", "feet", None); feet = float(feet) if feet is not None else 0.0
    if f < 1045: feet = -30 * ease((f - 1032) / 12) if k == "1" else 0.0     # the beats' feet start at 1039: start them with the tug
    b = min(1.0, (f - 1031) / 3.0) if k == "1" else 1.0
    with cam(c, st):
        B.put(c, S["plate"])
        c.save(); pop_about(c, b if k == "1" else 1.0, 540, 1240)
        B.put(c, S["h" + k], dx=feet * .5)
        B.put(c, S["f" + k], dx=feet * .6); B.put(c, S["s" + k], dx=feet * .4)
        c.restore()
DRIFT["11"] = (0.0, 0.0)
SHOTS[11] = shot11


# ====================================================================== the cafe (12-15): grey, the hero the only warm thing
CAFE_GRADE = (.03, 1.12)
def phone(p, hand, L, ang=0.0, face_us=False, s=1.0):
    """a phone in a ball hand: a dark slab, its screen a blank cool glow when it faces us"""
    x, y = hand; w, h = 70 * s, 130 * s
    q = [(x - w / 2, y - h * .85), (x + w / 2, y - h * .85), (x + w / 2, y + h * .15), (x - w / 2, y + h * .15)]
    q = B.rot_pts(q, ang, x, y)
    form(p, poly(q), "#22242c", light=L, ink=6, R=8, flat=.6)
    if face_us:
        qi = B.rot_pts([(x - w * .4, y - h * .78), (x + w * .4, y - h * .78), (x + w * .4, y + h * .08), (x - w * .4, y + h * .08)], ang, x, y)
        p.grad(poly(qi), [(0, "#e8f6ff"), (1, "#9fd0ee")], qi[0], qi[3])

def trio(planes, poses, L, rd, sun=0.0):
    """the complainer trio into planes {'roller','sigher','scroller'}; poses {name: dict(x, y, r, yaw, pitch, spec, arms, kw)}"""
    for nm, ps in poses.items():
        kw = dict(ps.get("kw", {}))
        person("complainer", planes[nm], ps["x"], ps["y"], ps["r"], ps["yaw"], ps.get("pitch", 0), H_(**ps["spec"]), L, rd, which=nm,
               standin_col={"roller": "#8e959c", "sigher": "#9a9ca2", "scroller": "#6e7352"}[nm], arms=ps.get("arms", ()), **kw)
        if sun > 0:
            pl = planes[nm]; pl.add(Mask(np.clip(pl.a, 0, 1), 0, 0), "#ffc070", alpha=.14 * sun)   # warm tint only: faces keep their contrast

def cafe_Lp(L, occl, win=(300, 380), cold=1.0, sun=0.0, extra=()):
    g = [(win[0], win[1], 600, (.82, .9, 1.0), .35 * cold), (win[0], win[1], 220, (.92, .96, 1), .25 * cold)] + list(extra)
    if sun > 0: g += [(win[0], win[1], 700, (1, .78, .45), .3 * sun), (win[0], win[1], 240, (1, .92, .7), .25 * sun)]
    return lit(L, glows=g, haze=[(150, 900, "#c8d4dc", .08)], bloom=(.82, .25, (.9, .95, 1)), sat=.86, vig_col=(.08, .09, .12),
               motes=dict(box=(80, 200, 1000, 1000), n=25, seed=12, col="#e8eef4"))


# ---------------------------------------------------------------------- SHOT 12: across the table, the landing and the unison turn
S12_L = (.2, -.5, .8); S12_RD = (-.6, -.8, 0)
def _s12_build(turn=False, part="all"):
    far, front = Plane(), Plane(); B.cafe_table_eye_set(far, front, S12_L, seed=12)
    P = dict(roller=Plane(), sigher=Plane(), scroller=Plane()); hero = Plane(); hero.ink_k = 1.1
    Cm = CC()
    flat_ = dict(eyes="half", lid=.5, mouth="frown", brows="sad")
    stare = dict(eyes="open", lid=.3, mouth="flat", brows="calm", look=(.5, 0))
    poses = dict(scroller=dict(x=190, y=600, r=108, yaw=60 if turn else 45, pitch=6, spec=stare if turn else dict(flat_, look=(.4, .2)), kw=dict(bottom=5.2)),
                 sigher=dict(x=385, y=545, r=116, yaw=45 if turn else -10, pitch=8, spec=stare if turn else dict(flat_, look=(-.2, .3)), kw=dict(bottom=5.4, hunch=.4)),
                 roller=dict(x=520, y=690, r=124, yaw=55 if turn else -50, pitch=4, spec=stare if turn else dict(flat_, look=(-.5, 0)), kw=dict(bottom=3.9)))
    if part in ("all", "trio"): trio(P, poses, S12_L, S12_RD)
    if part in ("all", "hero"):
        hx, hy, r = 715, 860, 215      # chest-up (lead gate); the notebook held low, below the caption band
        def nb(p): nb_on(p, hx - 40, hy + 790, 250, 4, S12_L, S12_RD, "spritz", persp=(0, .3))
        Cm.hero(hero, hx, hy, r, -24, -4, H_(eyes="wide", mouth="o", brows="up", look=(-.25, 0)), S12_L, S12_RD, ink=14, bottom=5.0, w=1.15, shrug=.65, prop=nb,
                arms=[dict(sh="left", hand=(hx - 200, hy + 860), bend=-.15, hr=r * .28), dict(sh="right", hand=(hx + 130, hy + 870), bend=.15, hr=r * .28)])
        face_fill(hero, hx, hy, r, col="#fff0dc", k=.2)
    occl = np.clip(hero.a + P["roller"].a + P["sigher"].a + P["scroller"].a, 0, 1)
    Lp = cafe_Lp(S12_L, occl, win=(330, 380))
    layers = [(far, dict(blur=2.4)), (P["scroller"], dict(blur=.8)), (P["sigher"], dict(blur=.5)), (P["roller"], {}), (front, {}), (hero, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, roller=P["roller"], sigher=P["sigher"], scroller=P["scroller"])

def _s12_states():
    jobs = [(dict(turn=False), {"full": "full", "hero": ("hero", None)}),
            (dict(turn=False, part="trio"), {"p0": "full"}),
            (dict(turn=True, part="trio"), {"p1": "full"})]
    return bake_shot("s12", _s12_build, jobs, median=50, fixed=CAFE_GRADE, deps=(trio, cafe_Lp, nb_on, face_fill, lit, person), v=1,
                     who=("hero", "notebook", "complainer"))

def shot12(c, f, st):
    S = _s12_states(); lf = st.get("lf", f - 1128)
    d = cur_drawing(st, "complainers", None) or ("unison_turn" if f >= 1196 else "slumped_inward")
    land = 0.0          # still on the cut (critic MOT-06): no landing drop; the beats' blinks are not drawn (a startled face does not blink)
    with cam(c, st):
        B.put(c, S["p1" if d == "unison_turn" else "p0"])
        B.put(c, S["hero"], dy=land)
        rain(c, f, (0, 180, 720, 640), seed=12)
    source_tag(c, st, "tag_hatfield", "Hatfield et al., 1993", f, at_frame=1143, carried=f >= 1153)
DRIFT["12"] = (0.0, -0.3)
SHOTS[12] = shot12

def rain(c, f, box, seed=0, n=26, k=.35):
    """live rain falling past a window (thin cold streaks), clipped to the glass box"""
    x0, y0, x1, y1 = box; rng = np.random.default_rng(seed)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.9, .94, 1, k), StrokeWidth=1.6)
    for i in range(n):
        x = rng.uniform(x0, x1); sp = rng.uniform(24, 34); ph = rng.uniform(0, y1 - y0)
        y = y0 + (ph + f * sp) % (y1 - y0 + 60) - 30
        c.drawLine(x, y, x - 3, y + 26, pt)
    c.restore()


# ---------------------------------------------------------------------- SHOT 13: low across the table, the moaning trio
S13_L = (.25, -.5, .8); S13_RD = (-.5, -.85, 0)
def _s13_build(show=False, part="all"):
    far, front = Plane(), Plane(); B.cafe_table_low_set(far, front, S13_L, seed=13)
    P = dict(roller=Plane(), sigher=Plane(), scroller=Plane()); hero = Plane(); hero.ink_k = 1.1
    Cm = CC()
    def ph(p, hand): phone(p, hand, S13_L, ang=-20 if show else 10, face_us=show, s=1.2)
    poses = dict(
        scroller=dict(x=650, y=420, r=104, yaw=-20 if show else 15, pitch=6, spec=dict(eyes="open", lid=.3, mouth="talk", brows="sad", look=(-.3, .2)),
                      arms=[dict(sh="far", hand=(530 if show else 600, 400 if show else 520), bend=.3, hr=104 * .3, hold=ph, before_head=False)], kw=dict(bottom=10)),
        sigher=dict(x=370, y=570, r=122, yaw=25, pitch=10, spec=dict(eyes="half", lid=.55, mouth="frown", brows="sad", look=(.2, .2)),
                    arms=[dict(sh="near", hand=(450, 690), bend=.4, hr=122 * .32, before_head=False)], kw=dict(bottom=8, hunch=.5)),
        roller=dict(x=715, y=780, r=152, yaw=-30, pitch=-6, spec=dict(eyes="open", lid=.55, mouth="flat", brows="skeptic", look=(.1, -.95)),
                    arms=[dict(sh="near", hand=(640, 1030), bend=-.5, hr=152 * .3), dict(sh="far", hand=(800, 1010), bend=.5, hr=152 * .3)], kw=dict(bottom=6.5)))
    if part in ("all", "trio"): trio(P, poses, S13_L, S13_RD)
    if part in ("all", "hero"):
        t = Plane(); Cm.hero(t, 540, 900, 230, 62, 4, H_(eyes="open", mouth="flat", brows="skeptic", look=(.7, -.1)), S13_L, S13_RD, ink=14, bottom=6.0, w=1.15)
        face_fill(t, 540, 900, 230, k=.22)
        B.CC().over(hero, shift_plane(t, -300, 0))      # over the shoulder: his cheek, eye and nose toward the trio (lead gate)      # drawn in the middle and moved to the edge (A's curls fail near the frame edge)
    occl = np.clip(hero.a + P["roller"].a + P["sigher"].a + P["scroller"].a, 0, 1)
    Lp = cafe_Lp(S13_L, occl, win=(540, 300), extra=[(560, 380, 160, (.75, .9, 1), .4 if show else .15)])
    layers = [(far, dict(blur=2.6)), (P["scroller"], dict(blur=1.0)), (P["sigher"], dict(blur=.5)), (P["roller"], {}), (front, {}), (hero, dict(blur=1.2))]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, roller=P["roller"], sigher=P["sigher"], scroller=P["scroller"])

def _s13_states():
    jobs = [(dict(show=False), {"f0": "full"}), (dict(show=True), {"f1": "full"})]
    return bake_shot("s13", _s13_build, jobs, median=50, fixed=CAFE_GRADE, deps=(trio, cafe_Lp, phone, lit, person), v=1, who=("hero", "complainer"))

def puff(c, x, y, t, s=1.0):
    """a breath puff (a sigh): a soft pale cloud that grows and fades"""
    if t <= 0 or t >= 1: return
    a = .55 * math.sin(math.pi * t)
    for i, (dx, dy, r) in enumerate(((0, 0, 22), (26, -10, 18), (48, -24, 14))):
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.94, .96, 1, a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
        c.drawCircle(x + (dx + 30 * t) * s, y + (dy - 20 * t) * s, r * s * (.6 + t), p)

def shot13(c, f, st):
    S = _s13_states()
    a = act(st, "complainers"); b = a.get("blend")
    show = (float(b) >= .5) if (b is not None and a.get("drawing_b") == "phone_show") else f >= 1295
    pf = chan(st, "complainers", "puff", None); pf = float(pf) if pf is not None else ease((f - 1300) / 20)
    with cam(c, st):
        B.put(c, S["f1" if show else "f0"])
        rain(c, f, (80, 60, 1000, 720), seed=13)
        puff(c, 470, 640, pf if pf < 1 else 0, 1.3)
    source_tag(c, st, "tag_smr", "Schwartz-Mette & Rose, 2012", f, at_frame=1281)
DRIFT["13"] = (0.0, -0.35)
SHOTS[13] = shot13


# ---------------------------------------------------------------------- SHOT 14: high from the window, the sunbeam and the blind
S14_L = (-.2, -.3, .9); S14_RD = (-.5, -.85, 0)
def _s14_build(sun=0.0, faces="flat", tug=0, part="all"):
    far, front = Plane(), Plane(); B.cafe_high_set(far, front, S14_L, seed=14)
    P = dict(roller=Plane(), sigher=Plane(), scroller=Plane()); hero = Plane(); hero.ink_k = 1.1
    Cm = CC()
    if sun > 0:      # the gold shaft through the window across the table and the floor
        beam = poly([(-200, -100), (520, -100), (1000, 1500), (180, 1700)])
        far.add(beam, "#ffcf80", alpha=.3 * sun, blur=30)
        far.add(ellipse(560, 820, 330, 260), "#ffe0a0", alpha=.35 * sun, blur=40)
    if faces == "flat":
        sp = dict(eyes="half", lid=.5, mouth="frown", brows="sad", look=(0, -.4))
    else:
        sp = dict(eyes="squint", mouth="frown", brows="angry", look=(0, -.5))
    up = -28
    roller_arms = [dict(sh="near", hand=(300 - 30 * tug, 760), bend=-.4, hr=118 * .3), dict(sh="far", hand=(400, 770), bend=.4, hr=118 * .3)]
    if tug: roller_arms[0] = dict(sh="near", hand=(260 - 10 * tug, 600 - 90 * tug), bend=-.5, hr=118 * .3, before_head=False)
    poses = dict(roller=dict(x=320, y=600, r=118, yaw=20, pitch=up, spec=sp, arms=roller_arms, kw=dict(bottom=4.2)),
                 sigher=dict(x=565, y=500, r=124, yaw=0, pitch=up, spec=sp, kw=dict(bottom=4.2, hunch=.3)),
                 scroller=dict(x=795, y=605, r=114, yaw=-20, pitch=up, spec=sp,
                               arms=[dict(sh="near", hand=(760, 780), bend=.3, hr=114 * .3, hold=lambda p, h: phone(p, h, S14_L, ang=80, face_us=False))], kw=dict(bottom=4.2)))
    if part in ("all", "trio"): trio(P, poses, S14_L, S14_RD, sun=sun)
    if part in ("all", "hero"):
        hx, hy, r = 540, 1030, 150
        def nb(p):
            q = Cm.nb_quad(540, 1165, 240, 0, (0, .2), spread=True)
            Cm.notebook(p, q, S14_L, S14_RD, state="spritz", view="spread", ink=7)
        Cm.hero(hero, hx, hy, r, 0, -30, H_(eyes="open", mouth="smile" if sun > .5 else "flat", brows="up", look=(0, -.4)), S14_L, S14_RD, ink=13,
                bottom=3.6, w=1.15, prop=nb, arms=[dict(sh="left", hand=(400, 1195), bend=-.1, hr=r * .28), dict(sh="right", hand=(685, 1195), bend=.1, hr=r * .28)])
        if sun > 0: hero.add(Mask(np.clip(hero.a, 0, 1), 0, 0), "#ffc070", alpha=.12 * sun)
        face_fill(hero, hx, hy, r)
    occl = np.clip(hero.a + P["roller"].a + P["sigher"].a + P["scroller"].a, 0, 1)
    Lp = cafe_Lp(S14_L, occl, win=(200, -60), sun=sun)
    layers = [(far, dict(blur=1.2)), (P["roller"], {}), (P["sigher"], {}), (P["scroller"], {}), (hero, {}), (front, dict(blur=2.0))]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, roller=P["roller"], sigher=P["sigher"], scroller=P["scroller"])

def _s14_states():
    jobs = [(dict(sun=0.0, faces="flat"), {"g_flat": "full"}),
            (dict(sun=1.0, faces="squint"), {"s_squint": "full"}),
            (dict(sun=1.0, faces="squint", tug=1), {"s_tug1": "full"}),
            (dict(sun=1.0, faces="squint", tug=2), {"s_tug2": "full"}),
            (dict(sun=0.0, faces="squint", tug=2), {"g_tug2": "full"}),
            (dict(sun=0.0, faces="squint"), {"g_squint": "full"})]
    return bake_shot("s14", _s14_build, jobs, median=50, fixed=CAFE_GRADE, deps=(trio, cafe_Lp, phone, nb_on, face_fill, lit, person), v=1,
                     who=("hero", "notebook", "complainer"))

def blind(c, y):
    """the window blind's lower edge coming down from the top of the frame: slatted fabric, a weighted bar with a pull cord"""
    if y <= -10: return
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.62, .64, .66, 1)); c.drawRect(skia.Rect.MakeLTRB(-60, -60, W + 60, y), p)
    sl = skia.Paint(AntiAlias=True, Color=skia.Color4f(.48, .5, .54, 1), StrokeWidth=4)
    yy = y - 30
    while yy > -60: c.drawLine(-60, yy, W + 60, yy, sl); yy -= 46
    bar = skia.Paint(AntiAlias=True, Color=skia.Color4f(.32, .33, .38, 1)); c.drawRoundRect(skia.Rect.MakeLTRB(-60, y - 6, W + 60, y + 22), 8, 8, bar)
    c.drawLine(300, y + 22, 300, y + 90, skia.Paint(AntiAlias=True, Color=skia.Color4f(.3, .3, .34, 1), StrokeWidth=4))
    c.drawCircle(300, y + 96, 10, bar)

def shot14(c, f, st):
    S = _s14_states()
    sun = (st.get("light") or {}).get("sun")
    sun = float(sun) if sun is not None else (ease((f - 1392) / 12) if f < 1430 else 1 - ease((f - 1430) / 10))
    # a frame ladder, not the live drawing: the beats' squint_up blend eases back toward 0 over 1407-1424 (the next pair's ramp),
    # which switched the sunbeam state off for 8 frames (critic MOT-01). Once a drawing is on, it stays on until the next swap.
    f_sq = swap_frame(st, "complainers", "squint_up", 1401); f_tug = swap_frame(st, "complainers", "blind_tug", 1426)
    if f < f_sq: g, s_ = "g_flat", None
    elif f < f_tug: g, s_ = "g_squint", "s_squint"
    else: g, s_ = "g_tug2", ("s_tug1" if f < f_tug + 2 else "s_tug2")
    bar = chan(st, "complainers", "bar", None); bar = float(bar) if bar is not None else ease((f - 1426) / 6)
    with cam(c, st):
        B.put(c, S[g])
        if s_ and sun > .01: B.put(c, S[s_], alpha=min(1.0, sun))
        blind(c, -80 + bar * 420)
    source_tag(c, st, "tag_smr", "Schwartz-Mette & Rose, 2012", f, carried=True)
DRIFT["14"] = (0.0, -0.3)
SHOTS[14] = shot14


# ---------------------------------------------------------------------- SHOT 15: the long pan along the table (2.4x panorama in three panels)
# The picture is 2592 px wide in world x. It is baked as three ordinary 1080 panels at ox 0, 756, 1512, each drawing the whole world shifted by -ox;
# per frame they are laid side by side (B over A, C over B). Their left edges (world 756 and 1512) sit inside two flat wall pillars, so the seams
# fall where the paint is plain; the table band is drawn in world coordinates (no random texture) so it meets itself.
S15_L = (.25, -.5, .8); S15_RD = (-.6, -.8, 0)
S15_OX = (0, 756, 1512)
S15_WIN = ((60, 170, 690, 1060), (830, 170, 1440, 1060), (1590, 170, 2250, 1060), (2390, 170, 2700, 1060))
S15_PILLARS = ((690, 830), (1440, 1590), (2250, 2390))
S15_PEOPLE = dict(roller=380, sigher=1110, scroller=1660, hero=2060)
S15_HY = 840
def _s15_set(far, front, L, ox, seed=15):
    B.cafe_wall(far, L, -40, W + 40, win=None, wains_y=1150, seed=seed + ox, prints=False)
    for i, (x0, y0, x1, y1) in enumerate(S15_WIN):
        x0, x1 = x0 - ox, x1 - ox
        if x1 < -60 or x0 > W + 60: continue
        fr = box_(x0 - 22, y0 - 22, x1 + 22, y1 + 30); form(far, fr, B.CAFE["frame"], light=L, ink=6, R=10, flat=.6)
        def town(pl, cm, x0=x0, x1=x1, y0=y0, y1=y1, i=i):     # the street across, soft through the rain (world-fixed shapes)
            for k in range(5):
                bx0 = x0 + (x1 - x0) * k / 5 - 10; bw = (x1 - x0) / 5 + 30; top = y0 + (y1 - y0) * (.25 + .12 * ((k * 7 + i * 3) % 4))
                pl.flat(box_(bx0, top, bx0 + bw, y1), mix("#7a8898", "#4a5664", ((k + i) % 3) / 3), alpha=.55, clip=cm, blur=5)
                for wy in range(int(top) + 40, int(y1) - 40, 90):
                    pl.flat(box_(bx0 + 24, wy, bx0 + 60, wy + 40), "#d8e0c8" if (k + wy // 90) % 3 == 0 else "#9aa8b4", alpha=.5, clip=cm, blur=3)
        B.rain_glass(far, (x0, y0, x1, y1), seed=seed + 31 * i, streaks=26, drops=180, blur_out=town)
        far.stroke([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 10, 10, B.CAFE["frame"], taper=(0, 0))
        far.ink(box_(x0, y0, x1, y1), 5)
    for (a, b) in S15_PILLARS:         # flat pillars: the seams hide in these
        a, b = a - ox, b - ox
        if b < -60 or a > W + 60: continue
        pm = far.grad(box_(a, -40, b, 1150), [(0, mix(B.CAFE["wall"], "#2a3038", .35)), (1, mix(B.CAFE["wall"], "#9aa4ae", .1))], (0, -40), (0, 1150)).full()
        far.ink(box_(a, -40, b, 1150), 6)
    # the long table: a top band 1060-1190 and the dark front edge, all in world x (plank joins every 420 px)
    tcol = B.PAL().get("cafe_table", "#9a8a78")
    top = box_(-40, 1170, W + 40, 1290); front.grad(top, [(0, mix(tcol, "#ffffff", .15)), (1, tcol)], (0, 1170), (0, 1290)); front.ink(top, 6)
    ed = box_(-40, 1290, W + 40, H + 40)
    em = front.grad(ed, [(0, "#8a7a68"), (.08, "#6e6052"), (1, "#4e443c")], (0, 1290), (0, H)).full(); front.ink(ed, 7)
    for k in range(-1, 8):
        x = k * 420 + 130 - ox
        if -60 < x < W + 60:
            front.stroke([(x, 1170), (x - 6, 1290)], 3, 3, "#5a4c40", alpha=.6, taper=(0, 0))
            front.stroke([(x + 40, 1290), (x + 40, H + 40)], 5, 5, "#2e2620", alpha=.6, clip=em, taper=(0, 0))
    for y in (1560, 1720, 1880): front.stroke([(-40, y), (W + 40, y)], 4, 4, "#3a3028", alpha=.5, clip=em, taper=(0, 0))
    for j, y in enumerate((1480, 1620, 1780, 1900)):          # long grain lines, world-periodic
        pts = [(x - ox, y + 10 * math.sin(x / 260.0 + j)) for x in range(-200 + (ox // 40) * 40, ox + W + 240, 40)]
        front.stroke(pts, 2, 2, "#3e3228", alpha=.35, clip=em, taper=(0, 0))
    front.multiply(box_(-40, 1290, W + 40, 1360), (.6, .56, .58), alpha=.6, blur=14, clip=em)
    for k in range(12):          # knots, world-fixed
        x = (k * 233 + 90) % 2592 - ox; y = 1480 + (k * 137) % 380
        if -60 < x < W + 60 and not any(a_ - 20 < x + ox < b_ + 20 for (a_, b_) in ((736, 776), (1492, 1532))):
            front.multiply(ellipse(x, y, 24, 10), (.55, .48, .44), alpha=.8, blur=2, clip=em)
            front.stroke([(x - 70, y - 16), (x - 20, y - 13), (x + 30, y - 14), (x + 80, y - 20)], 2, 2, "#3e3228", alpha=.5, clip=em)
    front.multiply(box_(-40, 1290, W + 40, H + 40), (.72, .68, .66), alpha=1.0, clip=em * np.clip((np.arange(H)[:, None] - 1450) / 500.0, 0, 1) * np.ones((1, W)))
    def umbrella(x, col, ang):      # a wet folded umbrella leaning on the table front, a drip pool at its tip
        q = rot_pts([(x - 26, 1300), (x + 26, 1300), (x + 10, 1820), (x - 10, 1820)], ang, x, 1820)
        form(front, poly(q), col, light=L, ink=6, R=14)
        h = rot_pts([(x, 1300), (x, 1230)], ang, x, 1820); front.stroke([h[0], h[1], (h[1][0] + 40, h[1][1] - 10), (h[1][0] + 50, h[1][1] + 30)], 9, 9, "#3a2a20", taper=(0, 0))
        front.add(ellipse(x, 1860, 90, 16), "#c8d4e0", alpha=.35, blur=4); front.stroke([(x - 60, 1860), (x + 50, 1862)], 2, 2, "#ffffff", alpha=.5)
    for (wx, col, ang) in ((480, "#3a4a6a", -8), (1220, "#6a2a34", 7), (2330, "#2a4a44", -6)):
        if -100 < wx - ox < W + 100: umbrella(wx - ox, col, ang)
    bx = 1000 - ox
    if -200 < bx < W + 200:     # a shopping bag slumped against the front
        bag = poly([(bx - 90, 1600), (bx + 90, 1610), (bx + 110, 1860), (bx - 110, 1860)]); form(front, bag, "#b8a890", light=L, ink=6, R=20)
        front.stroke([(bx - 50, 1605), (bx - 40, 1540), (bx + 40, 1540), (bx + 50, 1608)], 6, 6, "#4a3a2a", taper=(0, 0))
    for (x, y, h, c) in ((600, 1240, 120, "#c4c8cc"), (1360, 1228, 112, "#b8bcc0"), (1530, 1250, 106, "#c8ccd0")):
        x -= ox
        if -150 < x < W + 150:
            front.multiply(ellipse(x + 10, y + 6, h * .5, h * .12), (.6, .58, .64), alpha=.7, blur=6); B.mug(front, x, y, h, col=c, L=L, ink=5)
    for (x, s, sd) in ((230, 36, 1), (980, 40, 2), (1900, 34, 3)):
        if -100 < x - ox < W + 100: B.napkin(front, x - ox, 1250, s * 1.3, L=L, seed=sd)

def _s15_build(ox=0, sigh=False, part="all"):
    far, front = Plane(), Plane(); _s15_set(far, front, S15_L, ox)
    P = dict(roller=Plane(), sigher=Plane(), scroller=Plane()); hero = Plane(); hero.ink_k = 1.1
    Cm = CC(); hy = S15_HY
    sad = dict(eyes="half", lid=.6, mouth="frown", brows="sad", look=(.1, .3))
    X = {k: v - ox for k, v in S15_PEOPLE.items()}
    def near(x): return -420 < x < W + 420
    poses = {}
    if near(X["roller"]):
        poses["roller"] = dict(x=X["roller"], y=hy + 40, r=190, yaw=15, pitch=14, spec=dict(sad, look=(.2, .4)),
                               arms=[dict(sh="near", hand=(X["roller"] + 52, hy + 260), bend=-.4, hr=190 * .32, before_head=True),
                                     dict(sh="far", hand=(X["roller"] + 170, 1220), bend=.4, hr=190 * .3)], kw=dict(bottom=5.5, hunch=.6))
    if near(X["sigher"]):
        poses["sigher"] = dict(x=X["sigher"], y=hy + 20, r=196, yaw=25, pitch=12, spec=sad,
                               arms=[dict(sh="near", hand=(X["sigher"] + 128, hy + 200), bend=.4, hr=196 * .32, before_head=False)], kw=dict(bottom=5.5, hunch=.6))
    if near(X["scroller"]):
        poses["scroller"] = dict(x=X["scroller"], y=hy + 30, r=186, yaw=10, pitch=22, spec=dict(sad, look=(.1, .9)),
                                 arms=[dict(sh="near", hand=(X["scroller"] + 26, 1210), bend=.3, hr=186 * .3,
                                            hold=lambda p, h: phone(p, h, S15_L, ang=10, face_us=False, s=1.3))], kw=dict(bottom=5.5, hunch=.7))
    if part in ("all", "trio") and poses: trio(P, poses, S15_L, S15_RD)
    hx = X["hero"]
    if part in ("all", "hero") and near(hx):
        r = 200
        spec = H_(eyes="closed", mouth="o", brows="sad") if sigh else H_(**sad)
        def nb(p):        # the notebook flat on the table, a mug standing on it (the ring)
            q = Cm.nb_quad(hx - 200, 1215, 270, -4, (0, .25)); Cm.notebook(p, q, S15_L, S15_RD, state="ring", view="cover", ink=6)
            B.mug(p, hx - 205, 1206, 108, col="#c4c8cc", L=S15_L, ink=5)
        Cm.hero(hero, hx, hy + 20, r, 25, 12, spec, S15_L, S15_RD, ink=13, bottom=5.5, w=1.15, hunch=.6,
                arms=[dict(sh="near", hand=(hx + 205, hy + 175), bend=.4, hr=r * .32, before_head=False)], prop=None)
        Cm.scarf_roll(hero, hx, hy + 20 + r * .6, r * .92, 25, S15_L, S15_RD, "#8e9096", ink=12)
        face_fill(hero, hx, hy + 20, r)
        nb(front)
    occl = np.clip(hero.a + P["roller"].a + P["sigher"].a + P["scroller"].a, 0, 1)
    gl = []
    for (x0, y0, x1, y1) in S15_WIN:
        cx = (x0 + x1) / 2 - ox
        if -500 < cx < W + 500: gl += [(cx, 420, 520, (.82, .9, 1.0), .32), (cx, 420, 200, (.92, .96, 1), .2)]
    Lp = lit(S15_L, glows=gl, haze=[(150, 900, "#c8d4dc", .08)], bloom=(.82, .25, (.9, .95, 1)), sat=.86, vig=0.0, vig_col=(.08, .09, .12))
    layers = [(far, dict(blur=1.6)), (P["roller"], {}), (P["sigher"], {}), (P["scroller"], {}), (hero, {}), (front, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero, roller=P["roller"], sigher=P["sigher"], scroller=P["scroller"])

def _s15_states():
    jobs = [(dict(ox=S15_OX[2]), {"C": "full"}), (dict(ox=S15_OX[0]), {"A": "full"}), (dict(ox=S15_OX[1]), {"B": "full"}),
            (dict(ox=S15_OX[2], sigh=True), {"Cs": ("hero", (300, 300, 1080, 1100))})]
    return bake_shot("s15", _s15_build, jobs, median=50, fixed=CAFE_GRADE, front={"hero": ["front"]}, deps=(_s15_set, trio, phone, lit, person, face_fill), v=1,
                     who=("hero", "notebook", "complainer"))

def s15_pan(f):
    """the pan, redrawn (critic MOT-04): one accelerating move (t^8) so the hero stays out of frame until about 1519, a fast
    arrival on the vowel of 'four' (1522) and a small damped settle. Returns (pan_x, motion blur px)."""
    F0, F1 = 1455, 1523
    def px(g):
        if g <= F0: return 0.0
        if g < F1: return -1512 * ((g - F0) / (F1 - F0)) ** 8
        u = g - F1; return -1512 - 22 * math.exp(-u / 3.0) * math.sin(u * .9)
    return px(f), min(60.0, .35 * min(abs(px(f) - px(f - 1)), abs(px(f + 1) - px(f))))

def shot15(c, f, st):
    S = _s15_states()
    pxv, blv = s15_pan(f)
    st = dict(st); st["camera"] = dict((st.get("camera") or {}), pan_x=pxv, blur=blv)
    a = act(st, "hero"); b = a.get("blend")
    sb = float(b) if (b is not None and a.get("drawing_b") == "slump_copy_sigh") else (1.0 if f >= 1555 else 0.0)
    pf = chan(st, "hero", "puff", None); pf = float(pf) if pf is not None else ease((f - 1554) / 20)
    cmr = (st or {}).get("camera") or {}; bl = float(cmr.get("blur") or 0.0)
    taps = [0.0] if bl < 1.5 else list(np.linspace(-bl / 2, bl / 2, int(min(11, 3 + bl / 5))))
    with cam(c, st):
        for i, dx in enumerate(taps):
            al = 1.0 / (i + 1)
            for key, ox in (("A", 0), ("B", 756), ("C", 1512)):
                B.put(c, S[key], dx=ox + dx, alpha=al)
                if key == "C" and sb > .01: B.put(c, S["Cs"], dx=ox + dx, alpha=al * min(1.0, sb))
        hx = S15_PEOPLE["hero"]; puff(c, hx + 80, S15_HY + 150, pf, s=1.6)
        puff(c, S15_PEOPLE["sigher"] + 80, S15_HY + 150, pf, s=1.6)
DRIFT["15"] = (0.0, 0.0)
SHOTS[15] = shot15


# ---------------------------------------------------------------------- SHOT 30: from the workshop door, looking out at the grey cafe
S30_L = (.45, -.35, .82); S30_RD = (-.7, -.6, 0)
def _s30_build(pose="out", part="all"):
    far, front = Plane(), Plane(); info = B.street_ws_set(far, front, S30_L, seed=30)
    hero = Plane(); hero.ink_k = 1.1; Cm = CC()
    hx, hy, r = 690, 1000, 236      # chest-up (lead gate)
    if pose == "out":   yaw, look, spec = -62, (-.9, 0), H_(eyes="open", mouth="flat", brows="calm", look=(-.9, 0))
    elif pose == "eyes": yaw, look, spec = -62, (.6, 0), H_(eyes="open", mouth="flat", brows="calm", look=(.6, 0))
    else:               yaw, look, spec = 38, (.3, .05), H_(eyes="open", mouth="smile", brows="calm", look=(.3, .05))
    if part in ("all", "hero"):
        Cm.hero(hero, hx, hy, r, yaw, 2, spec, S30_L, S30_RD, ink=13, bottom=4.6, w=1.15, look="builder",     # after 18: builder look, sleeves rolled
                arms=[dict(sh="right", hand=(995, 1190), bend=.35, hr=r * .3, roll=.55),
                      dict(sh="near", hand=(hx - 150, 1170), bend=-.5, hr=r * .3, roll=.5, front=True)])     # a hand on the strap: the rolled sleeve reads
        face_fill(hero, hx, hy, r, k=.24)
        hero.add(Mask(np.clip(hero.a, 0, 1), 0, 0), "#ffb060", alpha=.08)
    occl = np.clip(hero.a, 0, 1)
    wx, wy = info.get("window", (300, 640)) if isinstance(info, dict) else (300, 640)
    Lp = lit(S30_L, glows=[(565, 390, 260, (1, .85, .55), .5), (565, 390, 80, (1, .95, .8), .5), (wx, wy, 220, (.7, .8, .95), .25),
                           (1080, 1300, 700, (1, .7, .35), .45)],
             haze=[(600, 1000, "#6a7aa8", .12)], bloom=(.8, .3, (1, .86, .66)), vig=.18, sat=.95, vig_col=(.06, .07, .14))
    layers = [(far, dict(blur=1.4)), (hero, {}), (front, {})]
    return layers, Lp, occl, dict(far=far, front=front, hero=hero)

def _s30_states():
    jobs = [(dict(pose="out"), {"out": "full"}),
            (dict(pose="eyes"), {"eyes": ("hero", (400, 300, 1080, 1300))}),
            (dict(pose="in"), {"in": "full"})]
    return bake_shot("s30", _s30_build, jobs, median=40, fixed=(.03, 1.1), front={"hero": ["front"]}, deps=(face_fill, lit), v=1, who=("hero",))

def shot30(c, f, st):
    S = _s30_states()
    d = cur_drawing(st, "hero", None) or ("turn_back_in" if f >= 2983 else "door_look_out")
    pu = chan(st, "hero", "pupil", None); pu = float(pu) if pu is not None else ease((f - 2971) / 4)
    with cam(c, st):
        if d == "turn_back_in": B.put(c, S["in"])
        else:
            B.put(c, S["out"])
            if pu > .01: B.put(c, S["eyes"], alpha=min(1.0, pu))
DRIFT["30"] = (0.0, -0.3)
SHOTS[30] = shot30
