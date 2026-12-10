"""shots_B.py - Artist B: fish_market shots 5-15 and 30 (the perfume shop, the office, the street of two doors, the complainers'
cafe, the street from the workshop door).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B sets + Artist A's fish_cast people, read only),
finished with the shot-18 light pass and the shot's FIXED grade (measured on its first job), and kept in build/cache_B/. Per frame a
shot only places kept images inside the camera (scenelib.camera + a slow drift) and draws live motes / mist / rain.
Drawings are picked from the beats: st["actors"][id]["drawing"] -> "drawing_b" at blend >= .5 (cur_drawing), with the shot list's
beat frames as the fallback; eased moves are drawn by the blend (ladder()).

Preview:  python3 build/shots_B.py still <shot> [<local frame> ...]   -> work/B/s<shot>_<lf>.png (no caption)"""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, ease, ease_out, ease_in, lerp, C3, Mask, box_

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
    return B.kept(name, make, deps=tuple(deps) + (builder, bake_shot), v=v, pv=pv)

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
    Cm = CC(); hx, hy, r = 530, 640 + (6 if step else -4), 172
    if part in ("all", "hero"):
        def nb(p):
            nb_on(p, hx - 6, hy + 395, 380, -3, S5_L, S5_RD, "drop", persp=(.03, .05))
        Cm.hero(hero, hx, hy, r, 20, 4, H_(eyes="open", mouth="smile", brows="calm", lid=.18, look=(-.05, 0)), S5_L, S5_RD, ink=13,
                bottom=8.0, arms=[dict(sh="far", hand=(hx - 178, hy + 545), bend=-.08, hr=r * .27), dict(sh="near", hand=(hx + 170, hy + 550), bend=.08, hr=r * .27)],
                prop=nb, swing=(.6 if step else -.6), lean=(.02 if step else -.02), w=1.12)
        face_fill(hero, hx, hy, r)
    if part in ("all", "assist"):
        for (p, x, yaw, which) in ((asl, 100, 40, 1), (asr, 982, -40, 2)):
            person("assistant", p, x, 560, 92, yaw, 6, H_(eyes="wide", mouth="smile", brows="up", look=(.35 if which == 1 else -.35, 0)), S5_L, S5_RD, which=which, bottom=16.0)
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
    pk_f = swap_frame(st, "assistants", "peek", 462)
    t = ease((f - pk_f) / 10.0) if cur_drawing(st, "assistants", "hidden") != "hidden" or f >= pk_f else 0.0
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
            nb_on(p, 450, 960, 330, 8, S6_L, S6_RD, nb_state, persp=(.06, .04))
        Cm.hero(hero, hx, hy, r, -38, 6, H_(eyes="squint", mouth="grit", brows="angry", look=(-.3, 0)), S6_L, S6_RD, ink=13, bottom=8.0,
                shrug=.55, lean=-.03, w=1.1, prop=nb,
                arms=[dict(sh="far", hand=(320, 900), bend=-.15, hr=r * .27), dict(sh="near", hand=(560, 1090), bend=.2, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    if part in ("all", "assist"):
        person("assistant", a1, 60, 470, 135, 55, -4, H_(eyes="wide", mouth="laugh", brows="up", look=(.4, .1)), S6_L, S6_RD, which=1, bottom=12.0,
               arms=[dict(sh="near", hand=(300, 470), bend=-.1, hr=135 * .28, hold=_bottle_hold(-10, 70, 150, "#f3b6c2"))])
        def fan(p, hand):
            B.blotter_fan(p, hand[0], hand[1], 5, 170, -150, -95, L=S6_L)
        person("assistant", a2, 1020, 440, 135, -55, -4, H_(eyes="wide", mouth="smile", brows="up", look=(-.4, .1)), S6_L, S6_RD, which=2, bottom=12.0,
               arms=[dict(sh="far", hand=(980, 760), bend=.2, hr=135 * .28, hand_under=fan),
                     dict(sh="near", hand=(790, 440), bend=.1, hr=135 * .28, hold=_bottle_hold(10, 70, 150, "#e8c4e8"))])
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
    Cm = CC(); hx, hy, r = 470, 650, 160
    if part in ("all", "assist"):
        person("assistant", a2, 900, 700, 70, -30, 0, H_(eyes="happy", mouth="smile"), S7_L, S7_RD, which=2, bottom=10.0,
               arms=[dict(sh="near", hand=(860, 820), bend=.1, hr=70 * .28, hand_under=lambda p, h: B.blotter_fan(p, h[0], h[1], 4, 90, -130, -80, L=S7_L))])
    if part in ("all", "hero"):
        if pose in ("tip", "read"):
            spec = H_(eyes="open", lid=0.0, mouth="flat", brows="calm", look=(.25, -.5)) if pose == "tip" else \
                   H_(eyes="squint", lid=0.0, mouth="o", brows="up", look=(.25, -.6))
            def nb(p): nb_on(p, hx + 20, hy + 520, 260, 6, S7_L, S7_RD, "spritz", persp=(.3, .05))
            def tipped(p, hand):
                tmp = Plane(); B.bottle(tmp, hand[0], hand[1] + 70, 150, col="#f6d6a0", L=S7_L, kind=0, ink=5)
                q = B.CC().roll_plane(tmp, 150, hand[0], hand[1] + 20) if hasattr(B.CC(), "roll_plane") else tmp
                B.CC().over(p, q)
                p.flat(ellipse(hand[0] + 6, hand[1] - 92, 22, 9), "#fbf6ea"); p.ink(ellipse(hand[0] + 6, hand[1] - 92, 22, 9), 3)   # the blank price tag underneath
            Cm.hero(hero, hx, hy, r, 82, -14, spec, S7_L, S7_RD, ink=13, bottom=8.0, w=1.05, prop=nb,
                    arms=[dict(sh="far", hand=(hx - 40, hy + 560), bend=-.2, hr=r * .27, front=True),
                          dict(sh="near", hand=(hx + 190, hy - 40), bend=.35, hr=r * .27, hold=tipped, before_head=False)])
        else:   # the clam: arms crossed over the notebook and the wallet, lips pressed, smug-safe
            def nb(p):
                nb_on(p, hx + 40, hy + 420, 300, 4, S7_L, S7_RD, "spritz", persp=(.3, .05))
                p.flat(box_(hx - 30, hy + 470, hx + 120, hy + 560), "#3a2a24"); p.ink(box_(hx - 30, hy + 470, hx + 120, hy + 560), 5)   # the wallet
            Cm.hero(hero, hx, hy, r, 82, 0, H_(eyes="half", mouth="flat", brows="smug", look=(.2, 0)), S7_L, S7_RD, ink=13, bottom=8.0, w=1.05, prop=nb, shrug=.2,
                    arms=[dict(sh="far", hand=(hx + 150, hy + 360), bend=-.3, hr=r * .27), dict(sh="near", hand=(hx + 170, hy + 520), bend=.35, hr=r * .28)])
        face_fill(hero, hx, hy, r)
    occl = np.clip(hero.a, 0, 1)
    wc = (1, .92, .78) if tod == "day" else (1, .72, .42)
    Lp = lit(S7_L, glows=[(780, 380, 560, wc, .55), (780, 330, 200, (1, .97, .9), .45)], haze=[(250, 1000, "#ffeadc", .08)],
             rays=dict(src=(800, 320), mask=np.clip(1 - occl, 0, 1) * (np.arange(H)[:, None] < 1150), k=.2, length=.5, tint=wc),
             motes=dict(box=(500, 200, 1050, 1000), n=40, seed=7, col="#fff0dc"))
    layers = [(far, dict(blur=1.8)), (a2, dict(blur=2.5)), (hero, {}), (front, dict(blur=.8))]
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
    if d is None: d = "wallet_clam" if f >= 616 else ("price_read" if f >= 591 else "bottle_tip_profile")
    key = {"price_read": "read", "wallet_clam": "clam"}.get(d, "tip")
    ev = ease((f - 663) / 30.0)
    with cam(c, st):
        B.put(c, S["plate_day"])
        if ev > 0: B.put(c, S["plate_eve"], alpha=ev)
        if key == "clam":
            B.put(c, S["clam"]); 
            if ev > 0: B.put(c, S["clam_eve"], alpha=ev)
        else: B.put(c, S[key])
        B.put(c, S["front"])
        motes(c, f, (520, 200, 1060, 1000), n=14, seed=7, col=(1, .9, .75), src=(800, 320))
DRIFT["7"] = (0.4, 0.0)
SHOTS[7] = shot7
