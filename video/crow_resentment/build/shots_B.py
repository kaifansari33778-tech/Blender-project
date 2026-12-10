"""shots_B.py - Artist B: crow_resentment shots 13-30 (the waiting: back on the post and the milk bottle, the time-lapse into
winter, the busy birds, the rule of three and the feeder, the wasting nights).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B + Artist A's crow_cast, read only), finished
with the shot-18 light pass and the shot's FIXED grade (measured on its first job), and kept in build/cache_B/. Per frame a
shot only places kept images inside the camera (scenelib.camera + a slow drift) and draws live snow / leaves / motes.
Drawings are picked from the beats: st["actors"][id]["drawing"] -> "drawing_b" at blend >= .5 (cur_drawing / swapped), with
the shot list's beat frames as the fallback.

Preview:  python3 build/shots_B.py still <shot> [<local frame> ...]   -> work/B/s<shot>_<lf>.png (no caption)"""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, ease, ease_out, ease_in, lerp, C3, Mask

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)


def CC():
    import crow_cast
    return crow_cast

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




# ====================================================================== the crow: ONLY from Artist A's cast (crow_cast.Crow)
def standin_crow(pl, cx, cy, w, L=(.3, -.6, .5), rim=None, rim_dir=None):
    """PREVIEW ONLY while crow_cast is a stub: a dark mass where A's crow will be painted, so lighting can be judged.
    Never baked into a kept image (bake guards check cast_ready())."""
    P_ = B.PAL()
    form(pl, ellipse(cx, cy + w * .45, w * .5, w * .62), P_["crow_black"], light=L, shade="#05060a", rim=rim, rim_dir=rim_dir, rim_px=10, ink=12, R=w * .3)
    form(pl, ellipse(cx, cy, w * .3, w * .28), P_["crow_black"], light=L, shade="#05060a", rim=rim, rim_dir=rim_dir, rim_px=8, ink=12, R=w * .2)
    pl.flat(poly([(cx + w * .2, cy - w * .04), (cx + w * .55, cy + w * .04), (cx + w * .2, cy + w * .1)]), "#2a2a30")

def need_cast(name):
    if not cast_ready() and not os.environ.get("B_PREVIEW"):
        raise RuntimeError("shot %s needs Artist A's crow (crow_cast.CAST_READY is not True yet)" % name)


# ====================================================================== the snowy rail and house behind (18, 22-24): painted 2D
TOD = {   # B's winter light states (sky top, sky low, far snow, near snow lit, snow shade, wall, warm window k)
    "steel": dict(sky0="#24405e", sky1="#6f93ae", sky2="#b9c9d6", far="#7f9bb8", lit="#d6e0ea", shade="#7d98bc", wall="#6f7690", roof="#3a3848"),
    "sun":   dict(sky0="#5f8fb4", sky1="#b8d0de", sky2="#f2e2c8", far="#a8bed2", lit="#eef2f4", shade="#8ea8c8", wall="#b8ab98", roof="#4a4652"),
}

def rail_set(p_far, p_mid, L, rim, rim_dir, tod="steel", win=(780, 420), house=True, snow_cap_rail=26, seed=22, drift=0.0, rail_y=1000,
             post_x=540, post_w=150, warm_k=1.0):
    """the yard behind the rail from bird height: winter sky, the house soft and dark behind with the warm window,
    bare oak twigs at the top, the far lawn white; in the mid plane the rail, the crow's post, a lower rail, the near snow."""
    P_ = B.PAL(); T = TOD[tod]
    B.vgrad(p_far, [(0, T["sky0"]), (.6, T["sky1"]), (1, T["sky2"])], 0, 900)
    B.mottle(p_far, (0, 0, W, 900), (.8, .86, .95), k=.2, cells=(5, 7), seed=seed)
    if house:
        wall = T["wall"]
        hw = poly([(250, 170), (1140, 170), (1140, 900), (250, 900)])
        m = form(p_far, hw, wall, light=L, shade=mix(wall, "#1c2238", .5), core=-.5, grad=.4, ink=6, R=60, flat=.5)
        cm = m.full()
        for k in range(18):     # clapboards
            y = 190 + k * 40
            p_far.stroke([(250, y), (1140, y + 4)], 3, 3, mix(wall, "#141a2c", .5), alpha=.55, clip=cm, taper=(0, 0))
        p_far.add(ellipse(win[0], win[1] + 60, 330, 300), "#ffb060", alpha=.45 * warm_k, blur=80, clip=cm)   # the window's warm spill on the wall
        roof = poly([(200, 175), (1160, 175), (1160, 60), (420, 60)])
        form(p_far, roof, T["roof"], light=L, shade="#1c1a26", core=.2, ink=6, R=20)
        sn = B.spline([(190, 180), (300, 120), (500, 70), (800, 60), (1160, 50), (1160, 120), (700, 150), (190, 200)], t=.7)
        form(p_far, sn, T["lit"], light=L, shade=T["shade"], core=-.1, ink=5, R=30)
        B.window_lit(p_far, win[0], win[1], 240, 280, L=L, lit=warm_k, snow=16, ink=6)
        p_far.stroke([(300, 180), (300, 900)], 14, 14, mix(wall, "#1c2238", .4), taper=(0, 0)); p_far.ink(B.poly([(293, 180), (307, 180), (307, 900), (293, 900)]), 4)
    B.snow_field(p_far, 860, L=L, far=T["far"], lit=mix(T["far"], T["lit"], .6), shade=T["shade"], seed=seed + 1, drifts=6, bottom=1980, sparkle=False,
                 warm=(win[0], 900, 380, (1, .7, .4), .35 * warm_k))
    B.bare_branches(p_far, (-40, 120), -8, 520, 26, depth=6, col="#221e2a", seed=seed + 2, snow=1.0)
    B.bare_branches(p_far, (-30, 330), -28, 360, 14, depth=5, col="#221e2a", seed=seed + 3, snow=1.0)
    for px in (60, 1030):
        B.post(p_mid, px, rail_y - 30, 100, 2000, L=L, rim=rim, rim_dir=rim_dir, snow=22, seed=int(px), cap=True)
    B.rail(p_mid, rail_y, -40, W + 40, 64, L=L, rim=rim, rim_dir=rim_dir, snow=snow_cap_rail, seed=seed + 4)
    B.post(p_mid, post_x, rail_y + 40, post_w, 2000, L=L, rim=rim, rim_dir=rim_dir, snow=0, seed=seed + 5, cap=False)
    B.rail(p_mid, rail_y + 360, -40, W + 40, 58, L=L, rim=rim, rim_dir=rim_dir, snow=18, seed=seed + 6)
    B.snow_field(p_mid, 1560, L=L, far=mix(T["far"], T["lit"], .4), lit=T["lit"], shade=T["shade"], seed=seed + 7, drifts=5, x0=-60, bottom=1980)
    if drift > 0:   # a drift piled against the post up to the crow's belly (24)
        d = B.spline([(post_x - 260, rail_y + 40), (post_x - 140, rail_y - drift * .6), (post_x, rail_y - drift), (post_x + 150, rail_y - drift * .5), (post_x + 280, rail_y + 40)], closed=True, t=.8)
        form(p_mid, d, T["lit"], light=L, shade=T["shade"], core=-.05, rim=rim, rim_dir=rim_dir, rim_px=6, ink=8, R=drift * .6)


def crow(pl, pose, cond, view_yaw, view_pitch, fx, fy, ppu, L, rd, rim=None, anchor=(0, 0, 0), ink=11, rim_k=1.0, rim_px=None, detail=1.0, **kw):
    """A's crow (crow_cast.Crow, read only) with its feet anchor at screen (fx, fy); returns the Crow (head_px, mask, hpt, _W, cam)"""
    Cm = CC()
    cam = Cm.crow_cam(view_yaw, view_pitch, fx, fy, ppu, anchor=anchor)
    cr = Cm.Crow(pose=pose, cond=cond, **kw)
    cr.paint(pl, cam, L=L, rd=rd, ink=ink, rim=rim or Cm.RIM_GOLD, rim_k=rim_k, rim_px=rim_px, detail=detail)
    return cr

def eye_light(pl, cr, warm="#ffc070"):
    """the eye must read inside the black: a clean catchlight on the eye A painted, and a warm rim along the brow above it"""
    e = getattr(cr, "eye_xy", None); r = getattr(cr, "eye_r", None)
    if e is None or not r: return
    ex, ey = e
    pl.add(ellipse(ex, ey, r * 1.9, r * 1.6), warm, alpha=.18, blur=r * .8, clip=pl.a)
    pl.stroke([(ex - r * 1.5, ey - r * 1.05), (ex - r * .2, ey - r * 1.55), (ex + r * 1.4, ey - r * 1.2)], max(3, r * .28), max(2, r * .14), warm, alpha=.85, clip=pl.a, taper=(.3, .4))
    pl.flat(ellipse(ex + r * .3, ey - r * .32, r * .3, r * .28), "#ffffff", alpha=.95)
    pl.flat(ellipse(ex - r * .25, ey + r * .3, r * .12, r * .12), "#ffffff", alpha=.6)

def crow_pt(cr, X, Y, Z, rad=1.0):
    """screen point of a head-frame point of a painted crow (e.g. the crown top: 0, 1, 0)"""
    return cr.cam.pt(cr._W(cr.hpt(X, Y, Z, rad)))

def crow_head_r(cr):
    return cr.head_px * cr.hr[1]


# ---------------------------------------------------------------------- the beats file read directly (for swap frames that clock a move)
_BEATS = {}
def _beats():
    pth = os.environ.get("CROW_BEATS") or os.path.join(ROOT, "beats_full.json")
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
def bake_shot(name, builder, jobs, median, deps=(), v=1, warm=.2, front=None):
    """jobs: [(builder kwargs, {key: 'full' | (plane tag, box)})]; the FIRST job is the grade reference (a full picture with the
    crow). Needs A's crow: refuses to bake while crow_cast.CAST_READY is not True (a stand-in must never reach a part)."""
    need_cast(name)
    def make():
        return B.bake(builder, jobs, front=front, median=median, warm=warm)
    return B.kept(name, make, deps=tuple(deps) + (builder, crow, rail_set, bake_shot), v=v)

def flake_layers(c, f, col=(.93, .95, 1.0), k=1.0, box=(0, 0, W, H), wind=.15, near=True, seed=0):
    """live snowfall: far (small, slow), mid, and a few near soft flakes"""
    B.flakes(c, f, n=int(110 * k), seed=seed + 1, size=(1.4, 2.6), speed=(1.0, 1.8), alpha=.55, box=box, col=col, blur=.4, wind=wind)
    B.flakes(c, f, n=int(55 * k), seed=seed + 2, size=(2.6, 4.2), speed=(2.0, 3.0), alpha=.75, box=box, col=col, blur=.8, wind=wind)
    if near:
        B.flakes(c, f, n=int(10 * k), seed=seed + 3, size=(7, 12), speed=(4.0, 5.5), alpha=.45, box=box, col=col, blur=4.0, wind=wind)

def breath_k(f, period=130, amp=.006):
    return 1.0 + amp * math.sin(2 * math.pi * f / period)


# ---------------------------------------------------------------------- SHOTS 22-24: the rule of three on the rail (+ 24 the mock-epic lock-on)
R3 = dict(fx=585, fy=1130, ppu=132, yaw=32, pitch=-10, rail_y=1112)
R3_CAP = {"rule3_cap15": 15, "rule3_cap40": 40, "rule3_cap70_tilt": 70}
R3_DRIFT = {38: 0, 66: 40, 100: 150}

def _r3_build(cap=15, tilt=0.0, lockon=False, burst=0.0, cap_off=0.0, standin=False, nocrow=False):
    """the crow centred on the snowy rail, slightly low, three-quarter front-left, puffed, glaring just past the lens (the door is
    off-frame left). cap = snow-cap height px (15 / 40 / 70), tilt = the tall cap's lean. lockon: 24's mock-epic snap (head to the
    window, off-frame right, crest full), burst 0..1: the hard white backlight; cap_off 0..1: the cap sliding off to screen left."""
    L = (.22, -.5, .62); rd = (.35, -1, 0)
    rim = mix("#cfe0f2", "#ffffff", burst)
    far = Plane(); far.ink_k = .55; mid = Plane(); mid.ink_k = 1.0; bird = Plane(); bird.ink_k = 1.15
    rail_set(far, mid, L, rim, rd, drift=0, rail_y=R3["rail_y"], post_w=160, seed=22)
    front = Plane(); front.ink_k = 1.1
    dr = R3_DRIFT.get(cap, 0)
    if dr:         # snow heaped on the rail in front of its feet, up to the belly on the third 'still'
        x0_, y0_ = R3["fx"] - 20, R3["rail_y"] + 8
        hp = B.spline([(x0_ - 330, y0_ + 10), (x0_ - 250, y0_ - dr * .35), (x0_ - 120, y0_ - dr * .85), (x0_ + 20, y0_ - dr), (x0_ + 170, y0_ - dr * .8),
                       (x0_ + 300, y0_ - dr * .3), (x0_ + 380, y0_ + 10), (x0_ + 100, y0_ + 30), (x0_ - 150, y0_ + 30)], t=.8)
        form(front, hp, B.TOD_LIT if hasattr(B, "TOD_LIT") else "#dfe7ee", light=L, shade="#7d98bc", core=-.1, grad=.6, rim=rim, rim_dir=rd, rim_px=7, ink=10, R=dr * .7)
        rng = np.random.default_rng(int(dr))
        for _ in range(30):
            front.add(ellipse(rng.uniform(x0_ - 280, x0_ + 330), rng.uniform(y0_ - dr * .8, y0_), 2, 2), "#ffffff", alpha=.8, clip=front.a)
    if burst > 0:          # the hero light: a white-hot core behind the crow, hard wedges of light, the edges darker (never over the crow)
        far.multiply(B.poly([(-50, -50), (W + 50, -50), (W + 50, H + 50), (-50, H + 50)]), (.62, .66, .78), alpha=burst)
        cx0, cy0 = 600, 560
        for k in range(16):
            a0 = k * 22.5 + 5; a1 = a0 + 9
            wedge = B.poly([(cx0, cy0), (cx0 + math.cos(math.radians(a0)) * 1800, cy0 + math.sin(math.radians(a0)) * 1800),
                            (cx0 + math.cos(math.radians(a1)) * 1800, cy0 + math.sin(math.radians(a1)) * 1800)])
            far.add(wedge, "#eef4ff", alpha=.32 * burst, blur=10)
        far.add(ellipse(cx0, cy0, 560, 600), "#ffffff", alpha=.55 * burst, blur=110)
        far.add(ellipse(cx0, cy0, 230, 250), "#ffffff", alpha=.95 * burst, blur=40)
    kw = dict(head_yaw=12, head_pitch=4, crest=.15, brow="glare"); pk = {}
    pose = "hunch"
    if lockon:
        pose = "lockon"; kw = dict(head_yaw=78, head_roll=-14, head_pitch=-4, crest=1.0, brow="glare")
        pk = dict(rim_k=1.0 + .3 * burst, rim_px=10 + 6 * burst)
    if nocrow:
        top = (R3["fx"], R3["fy"] - 600); hr = 140
    elif standin:
        standin_crow(bird, R3["fx"], R3["fy"] - 470, 620, L=L, rim=rim, rim_dir=rd); top = (R3["fx"], R3["fy"] - 600); hr = 140
    else:
        cr = crow(bird, pose, "puffed", R3["yaw"], R3["pitch"] - (6 if lockon else 0), R3["fx"], R3["fy"], R3["ppu"] * (1.08 if lockon else 1.0), L, rd, rim=rim, ink=12, **pk, **kw)
        top = crow_pt(cr, 0, 1.0, -.05); hr = crow_head_r(cr)
        eye_light(bird, cr)
    capp = Plane(); capp.ink_k = 1.15
    if cap > 0 and not lockon and not nocrow:
        B.snow_cap(capp, top[0], top[1] + 6, hr * 1.15, cap, tilt=tilt, L=L, rim=rim, rim_dir=rd, ink=8, seed=int(cap))
    occl = np.clip(mid.a + bird.a + capp.a + front.a, 0, 1)
    sky = np.zeros((H, W), np.float32); sky[:880] = 1
    glows = [(780, 420, 330, (1, .66, .32), .7), (780, 420, 120, (1, .85, .55), .5), (560, 300, 900, (.7, .82, 1.0), .2)]
    if burst > 0:
        glows += [(600, 560, 300, (1, 1, 1), .12 * burst)]
    Lp = dict(sun=(780, 420), glow=glows,
              rays=dict(mask=(sky if not burst else np.clip(far.a * (B.D.lum(far.straight()) > .8), 0, 1)) * (1 - occl), k=.18 + .5 * burst,
                        length=.5 + .35 * burst, tint=(.85, .9, 1.0) if not burst else (1, 1, 1), src=(560, 250) if not burst else (600, 520)),
              haze=[(600, 1000, "#b8c8d8", .10)], bloom=(.82, .3 - .1 * burst, (1, .86, .7)), vig=.16 + .1 * burst, vig_col=(.08, .08, .14), sat=.95,
              sat_masks=[(bird.a, .35)])
    layers = [(far, dict(blur=2.5, haze=.16, haze_col="#8fa6c0", desat=.0)), (mid, {}), (bird, {}), (capp, {}), (front, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird, cap=capp, front=front)

R3_MED = 78.0
def _r3_states(cap):
    jobs = [(dict(cap=cap, tilt=10 if cap >= 70 else 0), {"full": "full", "crow": ("crow", None), "cap": ("cap", None), "front": ("front", None)}),
            (dict(cap=cap, nocrow=True), {"plate": "full"})]
    if cap >= 70:
        jobs += [(dict(cap=cap, tilt=-6), {"cap_l": ("cap", None)}),
                 (dict(cap=cap, lockon=True, burst=0.0), {"lock0": ("crow", None)}),
                 (dict(cap=cap, lockon=True, burst=1.0), {"epic": "full"})]
    return bake_shot("r3_%d" % cap, _r3_build, jobs, R3_MED, deps=(_r3_states, eye_light), v=3)

DRIFT.update({"22": (.0, -.5), "23": (.0, -.5)})
def _r3_shot(c, f, st, cap):
    S = _r3_states(cap); lf = f - st["f0"]
    with cam(c, st):
        B.put(c, S["plate"])
        fx, fy = R3["fx"], R3["fy"]
        k = breath_k(f)
        c.save(); c.translate(fx, fy); c.scale(1.0 + (k - 1) * .6, k); c.translate(-fx, -fy)
        B.put(c, S["crow"]); B.put(c, S["cap"])
        c.restore()
        B.put(c, S["front"])
        flake_layers(c, f, col=(.9, .94, 1.0), seed=22)

def shot22(c, f, st): _r3_shot(c, f, st, 38)
def shot23(c, f, st): _r3_shot(c, f, st, 66)

DRIFT.update({"24": (.0, -.5)})
def shot24(c, f, st):
    """the tall cap totters (the beats' cap.rot rocks, else a 2 f rock every 12 f) and the breath stops (2232); the snap on 'waiting'
    is a new drawing (2 f, a small pop); the cap slides off by cap.slide (in_cubic) and falls out to screen left; the hard white
    backlight comes up by the light channel 'backlight' (0 -> 1, 2240-2256)."""
    S = _r3_states(100); lf = f - st["f0"]
    f_snap = swap_frame(st, "crow", "rule3_lockon_epic", beat_frame(st, 0, 2238))
    on = swapped(st, "crow", f, f_snap)
    fx, fy = R3["fx"], R3["fy"]
    ci, (cx0, cy0) = S["cap"]; capx, capy = cx0 + ci.width() / 2.0, cy0 + ci.height() - 6.0    # the cap's base on the crown (pivot)
    rot = chan(st, "crow", "cap.rot", None)
    if rot is None: rot = -6.0 if (lf % 12) in (6, 7) else 0.0
    rot = float(rot)
    with cam(c, st):
        if not on:
            B.put(c, S["plate"])
            c.save()
            if f < 2232:
                k = breath_k(f); c.translate(fx, fy); c.scale(1.0 + (k - 1) * .6, k); c.translate(-fx, -fy)
            B.put(c, S["crow"])
            if abs(rot) > .05: B.put_rot(c, S["cap"], rot, capx, capy)
            else: B.put(c, S["cap"])
            c.restore()
            B.put(c, S["front"])
        else:
            bl = (st.get("light") or {}).get("backlight")
            u = ease(min(1.0, max(0.0, (f - f_snap - 2) / 16.0))) if bl is None else min(1.0, max(0.0, float(bl)))
            B.put(c, S["plate"])
            c.save(); pop_about(c, blend_of(st, "crow"), fx, fy)
            B.put(c, S["lock0"])
            if u > 0: B.put(c, S["epic"], alpha=u)
            c.restore()
            B.put(c, S["front"])
            sl = chan(st, "crow", "cap.slide", None)
            g = ease_in(min(1.0, max(0.0, (f - f_snap - 2) / 10.0))) if sl is None else float(sl)
            t = f - f_snap
            li, (lx0, ly0) = S["lock0"]; hx_, hy_ = lx0 + li.width() * .42, ly0 + 40      # the snapped head's crown
            if t < 24:       # the knocked cap breaks: clumps and powder thrown up and off to screen left, clear of the body
                rng = np.random.default_rng(24)
                for k in range(16):
                    vx = rng.uniform(-16, -9); vy = rng.uniform(-9, -3); r = rng.uniform(5, 16) * (1 if k < 6 else .5)
                    x = hx_ + rng.uniform(-20, 20) + vx * t; y = hy_ + rng.uniform(-10, 10) + vy * t + .9 * t * t
                    a = max(0.0, 1 - t / 24.0) * .95
                    c.drawCircle(x, y, r, skia.Paint(Color4f=skia.Color4f(.96, .97, 1, a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5 if k < 6 else 3)))
        flake_layers(c, f, col=(.92, .95, 1.0), seed=24, wind=.25 if on else .15)


# ---------------------------------------------------------------------- SHOT 16 (late autumn, right profile, leaves) and 26 (grey dawn, left profile, thin)
def autumn_side_set(far, mid, L, rim, rd, sun=(990, 560), seed=16):
    """the yard seen from beside the post at crow height, late autumn: gold low sky, the house side at the right with the GREEN
    door small at the far right edge, the oak at the left with its last leaves, the gold lawn covered in leaves."""
    P_ = B.PAL()
    B.vgrad(far, [(0, "#4f6f8a"), (.45, "#c9a070"), (.8, "#f4c98a"), (1, "#f8dcaa")], 0, 1000)
    B.mottle(far, (0, 0, W, 1000), (1, .9, .8), k=.15, cells=(5, 7), seed=seed, mode="add")
    for (cx, cy, w, h) in ((260, 260, 520, 70), (760, 180, 600, 60), (500, 420, 380, 40)):
        B.cloud2(far, cx, cy, w, h, sun, base="#b88a7a", lit="#ffe0b0", shade="#8a6a78", rim="#fff0cc", seed=int(cx), soft=5)
    # far hedge and fences on the horizon
    hz = 960
    far.grad(B.spline([(-50, hz), (120, hz - 70), (300, hz - 50), (480, hz - 90), (620, hz - 40), (620, hz + 20), (-50, hz + 20)], t=.6),
             [(0, "#5a5a3a"), (1, "#3a3a2a")], (0, hz - 90), (0, hz + 20))
    # the house side at the right with the green door
    wall = mix(P_["house_wall"], "#7a6a80", .42)
    hw = poly([(640, 430), (1120, 400), (1120, 990), (640, 975)])
    m = form(far, hw, wall, light=L, shade=mix(wall, "#5a4058", .45), core=-.4, grad=.5, rim="#ffd890", rim_dir=(1, -.2, 0), rim_px=8, ink=6, R=50, flat=.5)
    cm = m.full()
    for k in range(14):
        y = 450 + k * 38
        far.stroke([(640, y + 2), (1120, y - 20)], 3, 3, mix(wall, "#4a3020", .45), alpha=.5, clip=cm, taper=(0, 0))
    form(far, poly([(600, 440), (1140, 405), (1140, 330), (760, 350)]), "#5a4448", light=L, shade="#2a2028", core=.2, ink=6, R=16)
    B.door(far, 905, 790, 110, 190, L=L, ink=6, rim=rim, rim_dir=rd)
    form(far, poly([(820, 890), (990, 890), (1000, 915), (812, 915)]), "#a89a8a", light=L, shade="#5a4a50", ink=5, R=8)   # the step
    B.window_lit(far, 720, 640, 90, 120, L=L, lit=.35, snow=0, ink=5)
    # gold lawn with leaves
    far.grad(poly([(-50, hz), (W + 50, hz - 10), (W + 50, H + 50), (-50, H + 50)]), [(0, "#b89048"), (.3, P_["lawn_gold"]), (1, "#8a6a32")], (0, hz), (0, H))
    B.mottle(far, (0, hz, W, H), (.7, .6, .45), k=.3, cells=(9, 7), seed=seed + 1)
    rng = np.random.default_rng(seed + 2)
    B.leaf_litter(far, (-20, hz + 5, W + 20, H + 20), n=420, seed=seed + 2, L=L, size=(28, 46), persp=True)
    # the oak at the left: trunk and branches with the last leaves
    form(far, poly([(-40, -50), (110, -50), (140, 980), (-60, 1000)]), "#4a3a32", light=L, shade="#22181c", core=.1, ink=6, R=40)
    B.bare_branches(far, (80, 120), -10, 700, 30, depth=6, col="#3a2a26", seed=seed + 3)
    for i in range(45):
        B.leaf(far, rng.uniform(100, 900), rng.uniform(-20, 330), rng.uniform(26, 38), rng.uniform(0, 360), col=B.LEAF_COLS[rng.integers(6)], L=L, kind=i % 2, ink=2, rim=rim, rim_dir=rd)
    return hz

def leaves_on_crow(pl, cr, L, rim, rd, n=14, seed=0, crown=False, size=1.0):
    """leaves lying on the crow's back (+ one on its crown), placed on the painted bird's top surface"""
    rng = np.random.default_rng(seed)
    hp = cr.head_px
    for i in range(n):
        z = rng.uniform(-1.6, .9); x = rng.uniform(-.6, .6)
        q = cr.cam.pt(cr._W((x, 3.3 + .35 * math.cos(z * .9), z)))
        B.leaf(pl, q[0], q[1], hp * rng.uniform(.38, .55) * size, rng.uniform(-40, 40) + (180 if rng.random() < .5 else 0), col=B.LEAF_COLS[rng.integers(6)],
               L=L, rim=rim, rim_dir=rd, kind=int(rng.random() < .5), ink=3, curl=rng.uniform(0, .3))

S16 = dict(fx=450, fy=1060, ppu=88, yaw=-90, pitch=4)
def _s16_build(lockon=False, part="all", crown_leaf=True, leafsheet=False, head_k=None):
    L = (.35, -.5, .6); rd = (1, -.35, 0); rim = B.PAL()["crow_rim_gold"]
    far = Plane(); far.ink_k = .55; mid = Plane(); bird = Plane(); bird.ink_k = 1.15; lf = Plane(); sheet = Plane()
    sun = (1050, 360)
    autumn_side_set(far, mid, L, rim, rd, sun)
    B.post(mid, S16["fx"] + 10, S16["fy"] + 5, 150, 2000, L=L, rim=rim, rim_dir=rd, seed=16)
    B.leaf_pile(mid, S16["fx"] + 10, S16["fy"] + 2, 160, 30, n=10, seed=4, L=L, rim=rim, rim_dir=rd, size=(26, 40))
    # a leaf pile at the post foot
    B.leaf_pile(mid, 470, 1890, 760, 150, n=34, seed=5, L=L, rim=rim, rim_dir=rd, size=(80, 120), ink=5)
    if part in ("all", "crow"):
        kw = dict(head_yaw=0, crest=.1, brow="glare") if not lockon else dict(head_yaw=-25, head_roll=-38, crest=1.0, brow="glare")
        if head_k is not None:     # the reset's in-betweens: the hunch body, the head part of the way back from the lock-on
            kw = dict(head_yaw=-25 * head_k, head_roll=-38 * head_k, crest=.1 + .9 * head_k, brow="glare"); crown_leaf = False
        cr = crow(bird, "hunch" if (not lockon or head_k is not None) else "lockon", "hunched", S16["yaw"], S16["pitch"], S16["fx"], S16["fy"], S16["ppu"], L, rd, rim=rim, ink=11, rim_k=.8, **kw)
        leaves_on_crow(bird, cr, L, rim, rd, n=9, seed=16, size=1.35)
        if crown_leaf and not lockon:
            t = crow_pt(cr, 0, 1.02, -.1)
            B.leaf(lf, t[0], t[1] - 6, cr.head_px * .62, -12, col="#d8902e", L=L, rim=rim, rim_dir=rd, kind=0, ink=4, curl=.2)
    if leafsheet:   # falling-leaf sprites in a row (cut by boxes, graded with the shot)
        for i in range(8):
            B.leaf(sheet, 80 + i * 120, 1700, 66, i * 40, col=B.LEAF_COLS[i % 6], L=L, rim=rim, rim_dir=rd, kind=i % 2, ink=3, curl=.15 * (i % 3))
    occl = np.clip(mid.a + bird.a + lf.a, 0, 1)
    skym = np.zeros((H, W), np.float32); skym[:960] = 1; skym *= (1 - far.a * 0)
    Lp = dict(sun=sun, glow=[(sun[0], sun[1], 520, (1, .72, .38), .6), (sun[0], sun[1], 160, (1, .92, .7), .6)],
              rays=dict(mask=np.clip(1 - occl, 0, 1) * (np.arange(H)[:, None] < 980), k=.3, length=.6, tint=(1, .8, .5)),
              haze=[(700, 1000, "#f0c890", .12)], bloom=(.8, .35, (1, .84, .6)), vig=.16, sat=.97, sat_masks=[(bird.a, .3)])
    layers = [(far, dict(blur=2.0, haze=.14, haze_col="#e8c090")), (mid, {}), (bird, {}), (lf, {}), (sheet, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird, leaf=lf, sheet=sheet)

LEAF_SHEET = [(80 + i * 120, 1700) for i in range(8)]
def leaf_sheet_jobs(kw):
    return (dict(kw, leafsheet=True, part="none"), {"lf%d" % i: ("sheet", (x - 58, y - 58, x + 58, y + 58)) for i, (x, y) in enumerate(LEAF_SHEET)})

def leaf_fall(c, f, S, n=10, seed=0, scale=1.0, speed=(2.2, 3.4), box=(-60, -80, W + 60, H), alpha=1.0, wind=-.6):
    """falling leaves (live): sprites from the shot's leaf sheet, fluttering down on a swaying path, turning"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        k = int(rng.integers(8)); cx, cy = LEAF_SHEET[k]
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); sp = rng.uniform(*speed); ph = rng.uniform(0, 6.28); sw = rng.uniform(30, 70)
        sc = scale * rng.uniform(.8, 1.2)
        y = y0 + (py - y0 + sp * f) % (y1 - y0)
        x = x0 + (px - x0 + wind * sp * f * .5 + sw * math.sin(f / 22.0 + ph)) % (x1 - x0)
        ang = 50 * math.sin(f / 17.0 + ph * 2) + i * 37
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc * (.55 + .45 * abs(math.cos(f / 13.0 + ph)))); c.translate(-cx, -cy)
        B.put(c, S["lf%d" % k], alpha=alpha); c.restore()

S16_MED = 70.0
def _s16_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None), "leaf": ("leaf", None)}),
            (dict(part="none"), {"plate": "full"}),
            (dict(lockon=True), {"lock": ("crow", None)}),
            (dict(lockon=True, head_k=.7), {"r1": ("crow", None)}), (dict(lockon=True, head_k=.4), {"r2": ("crow", None)}),
            (dict(lockon=True, head_k=.15), {"r3": ("crow", None)}),
            leaf_sheet_jobs({})]
    return bake_shot("s16", _s16_build, jobs, S16_MED, deps=(_s16_states, autumn_side_set, leaves_on_crow, leaf_sheet_jobs), v=2)

DRIFT.update({"16": (.5, -.15)})
def shot16(c, f, st):
    """the door leaf taps; LOCK-ON L3 (2 f swap, a small pop); the crown leaf slides off (slide 0-1) and drops; dead still; then the
    SLOW RESET (1585-1599) drawn by the blend: the lock-on dissolves back into the frozen hunch (no cut at .5); no breath after the
    lock-on."""
    S = _s16_states(); lf = f - st["f0"]
    f_lk = swap_frame(st, "crow", "profile_lockon_leaves", beat_frame(st, 0, 1553))
    a = act(st, "crow"); d0, d1, b = a.get("drawing"), a.get("drawing_b"), a.get("blend")
    reset = d0 == "profile_lockon_leaves" and d1 == "profile_leaves_frozen" and b is not None
    on = swapped(st, "crow", f, f_lk) or reset
    sl = chan(st, "leaf", "slide", None)
    fx, fy = S16["fx"], S16["fy"]
    with cam(c, st):
        B.put(c, S["plate"])
        leaf_fall(c, f, S, n=8, seed=161, scale=.6, speed=(1.4, 2.2), alpha=.85)
        if f < f_lk:
            k = breath_k(f, 140, .005)
            c.save(); c.translate(fx, fy); c.scale(1.0, k); c.translate(-fx, -fy)
            B.put(c, S["crow"]); B.put(c, S["leaf"]); c.restore()
        elif reset:      # five drawings stepped by the eased blend: lock -> r1 -> r2 -> r3 -> the frozen hunch
            t = min(1.0, max(0.0, float(b)))
            B.put(c, S[["lock", "r1", "r2", "r3", "crow"][int(round(t * 4))]])
        else:
            c.save(); pop_about(c, b if d1 == "profile_lockon_leaves" else 1.0, fx, fy); B.put(c, S["lock"]); c.restore()
        if f >= f_lk:
            t = f - f_lk
            g = ease(min(1.0, t / 12.0)) if sl is None else min(1.0, max(0.0, float(sl)))
            if t < 30:        # the crown leaf slides off the back of the head (slide 0-1) then drops away turning
                dropy = max(0, t - 14) ** 2 * .9
                c.save(); c.translate(-150 * g - max(0, t - 14) * 6, 40 * g + dropy)
                B.put_rot(c, S["leaf"], -60 * g - max(0, t - 14) * 9, fx + 60, fy - 470); c.restore()
        leaf_fall(c, f, S, n=6, seed=162, scale=1.25, speed=(3.2, 4.6), alpha=1.0)


# ---------------------------------------------------------------------- the winter side view (26 grey dawn, 28 night from below)
def winter_side_set(far, L, rim, rd, tod="dawn", seed=26, hz=1010, house_x=760, moon=None, win_k=1.0):
    """the yard from beside the post at crow height in winter: sky (grey dawn / moonlit night), the house soft at the right with
    the warm window (night) or a dim one (dawn), bare oak twigs, the snow lawn with drifts and blue shadows."""
    P_ = B.PAL()
    if tod == "dawn":
        B.vgrad(far, [(0, "#4e5a70"), (.45, "#9aa0b2"), (.8, "#d8c4c0"), (1, "#e8cfc2")], 0, hz)
        for (cx, cy, w, h) in ((300, 300, 700, 90), (800, 520, 600, 70), (200, 700, 500, 50)):
            B.cloud2(far, cx, cy, w, h, (200, 900), base="#8a8ca0", lit="#f0d4c8", shade="#646a80", rim="#fae4d8", seed=int(cx), soft=7)
        wall, snow_lit, snow_far, shade = "#7e7a8a", "#d6dae4", "#a8aec0", "#7a86a4"
    else:
        B.vgrad(far, [(0, "#0e1830"), (.55, P_["sky_night"]), (1, "#3c4e70")], 0, hz)
        B.stars(far, (0, 0, W, hz * .6), n=70, seed=seed)
        if moon is not None:
            B.moon(far, moon[0], moon[1], moon[2])
        wall, snow_lit, snow_far, shade = "#46506a", "#a9b8d4", "#7a8aac", "#4c5a80"
    B.mottle(far, (0, 0, W, hz), (.85, .88, .95), k=.15, cells=(5, 7), seed=seed + 1)
    # the house at the right, soft
    hx0 = house_x
    hw = poly([(hx0, hz - 470), (W + 60, hz - 490), (W + 60, hz + 10), (hx0, hz + 10)])
    m = form(far, hw, wall, light=L, shade=mix(wall, "#141a2c", .45), core=-.5, grad=.4, ink=5, R=40, flat=.5)
    cm = m.full()
    for k in range(12):
        far.stroke([(hx0, hz - 450 + k * 38), (W + 60, hz - 468 + k * 38)], 3, 3, mix(wall, "#10141f", .5), alpha=.5, clip=cm, taper=(0, 0))
    form(far, poly([(hx0 - 60, hz - 460), (W + 80, hz - 480), (W + 80, hz - 560), (hx0 + 80, hz - 545)]), "#3a3848", light=L, shade="#1a1824", ink=5, R=14)
    form(far, B.spline([(hx0 - 70, hz - 455), (hx0 + 60, hz - 560), (W + 80, hz - 585), (W + 80, hz - 530), (hx0 + 20, hz - 470)], t=.7), snow_lit, light=L, shade=shade, ink=4, R=16)
    wk = (1.0 if tod == "night" else .35) * win_k
    B.window_lit(far, hx0 + 170, hz - 250, 150, 190, L=L, lit=wk, snow=12, ink=5)
    # bare oak twigs
    B.bare_branches(far, (-40, 80), 5, 620, 26, depth=6, col="#1e1a24" if tod == "night" else "#3a343c", seed=seed + 2, snow=1.0)
    B.snow_field(far, hz, L=L, far=snow_far, lit=snow_lit, shade=shade, seed=seed + 3, drifts=6, bottom=H + 40,
                 warm=(hx0 + 170, hz + 60, 300, (1, .66, .34), .45 * wk) if wk > .5 else None)
    return hz

S26 = dict(fx=560, fy=1075, ppu=96, yaw=90, pitch=2)
def _s26_build(gust=False, part="all", blink=False):
    """26: grey dawn, the crow THIN in left profile close on its post: the neck thin under the puff, the beak too big, a dull silver
    rim, frost on the back feather tips. gust: the breast feathers part and the narrower dark body shows underneath."""
    L = (-.3, -.45, .7); rd = (-1, -.4, 0); rim = B.PAL()["crow_rim_silver"]
    far = Plane(); far.ink_k = .55; mid = Plane(); bird = Plane(); bird.ink_k = 1.15
    winter_side_set(far, L, rim, rd, tod="dawn", seed=26, hz=990, house_x=700)
    B.weeds(mid, (-20, 1480, W + 20, 1950), n=26, seed=26, col="#5a4e40")
    B.post(mid, S26["fx"] - 10, S26["fy"] + 5, 160, 2000, L=L, rim=rim, rim_dir=rd, snow=24, seed=26, frost=.6)
    if part == "all":
        cr = crow(bird, "perch", "thin", S26["yaw"], S26["pitch"], S26["fx"], S26["fy"], S26["ppu"], L, rd, rim=rim, ink=11, rim_k=.7,
                  head_yaw=0, head_pitch=6, crest=0.0, brow="soft", eyes="closed" if blink else "half", catch=.4, frost=.35)
        if gust:     # the wind lifts the breast feathers (ragged flaps blown back) and shows the thin dark body under them
            hp = cr.head_px
            # the parting: a darker narrow body shape showing through, and the breast feathers lifted back as a few broad tufts
            body = [cr.cam.pt(cr._W(q)) for q in ((0, 3.6, .9), (0, 2.6, 1.0), (0, 1.5, .7), (0, 1.2, .2))]
            core = B.spline(body + [(body[3][0] + hp * .5, body[3][1]), (body[1][0] + hp * .45, body[1][1]), (body[0][0] + hp * .35, body[0][1])], t=.8)
            bird.multiply(core, (.35, .35, .45), alpha=.9, blur=4, clip=bird.a)
            for i, (yy, zz) in enumerate(((3.1, 1.15), (2.5, 1.25), (1.9, 1.1))):
                b0 = cr.cam.pt(cr._W((0, yy + .3, zz - .1))); b1 = cr.cam.pt(cr._W((0, yy - .3, zz - .15)))
                tip = ((b0[0] + b1[0]) / 2 + hp * (.75 + .15 * i), (b0[1] + b1[1]) / 2 - hp * (.35 - .1 * i))
                fl = B.spline([b0, ((b0[0] + tip[0]) / 2, b0[1] - hp * .1), tip, ((b1[0] + tip[0]) / 2, b1[1]), b1], t=.7)
                form(bird, fl, "#1c1d28", light=L, shade="#0a0a10", rim=rim, rim_dir=(1, -.3, 0), rim_px=6, ink=6, R=hp * .12)
    occl = np.clip(mid.a + bird.a, 0, 1)
    Lp = dict(sun=(250, 700), glow=[(250, 700, 700, (.95, .9, .92), .35)], haze=[(700, 1050, "#d8d4d8", .14)],
              bloom=(.85, .2, (1, .95, .9)), vig=.18, vig_col=(.1, .1, .14), sat=.8, sat_masks=[(bird.a, .3)])
    layers = [(far, dict(blur=3.0, haze=.2, haze_col="#c8c8d0", desat=.25)), (mid, dict(desat=.15)), (bird, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird)


# ---------------------------------------------------------------------- SHOT 28: low close in the snowfall at night, the moon behind its head
S28 = dict(fx=560, fy=1120, ppu=140, yaw=-38, pitch=-18)
def _s28_build(tight=0.0, part="all", blink=False):
    """from just below the post cap: the frost-thin crow three-quarter front-right, puffed into a ball, head pulled in (tight: more),
    frost on the back and crown, a cold silver rim from the moon right behind its head, the eye still turned to the door (right)."""
    P_ = B.PAL(); L = (.15, -.35, .75); rd = (0, -1, 0); rim = P_["crow_rim_silver"]
    far = Plane(); far.ink_k = .5; mid = Plane(); bird = Plane(); bird.ink_k = 1.15
    moon = (600, 360, 120)
    B.vgrad(far, [(0, "#101a34"), (.35, "#26385e"), (.7, "#3e5680"), (1, "#5a6e94")], 0, H)
    B.stars(far, (0, 0, W, 900), n=80, seed=28)
    far.add(ellipse(moon[0], moon[1], 520, 520), "#9fb4dc", alpha=.5, blur=160)
    B.moon(far, *moon)
    for (cx, cy, w, h) in ((180, 620, 520, 60), (900, 520, 480, 50)):
        B.cloud2(far, cx, cy, w, h, moon[:2], base="#2a3a5c", lit="#9fb2d8", shade="#1c2844", rim="#e8f0ff", seed=int(cx), soft=6)
    B.bare_branches(far, (W + 40, 100), 190, 600, 28, depth=6, col="#0c1222", seed=281, snow=1.0)
    # low: the roof edge of the house and its warm window glimpsed at the lower right (the practical)
    form(far, poly([(560, 1500), (W + 60, 1380), (W + 60, H + 60), (560, H + 60)]), "#2a3450", light=L, shade="#121828", ink=5, R=30)
    B.window_lit(far, 900, 1640, 160, 200, L=L, lit=1.0, snow=10, ink=5)
    far.add(ellipse(900, 1640, 260, 260), "#ffb060", alpha=.35, blur=80)
    # the post seen from below: the cap edge and the shaft running down
    B.post(mid, S28["fx"] - 10, S28["fy"] - 10, 300, H + 80, L=L, rim=rim, rim_dir=rd, snow=0, seed=28, frost=1.0, cap=True)
    mid.multiply(B.poly([(390, S28["fy"] + 40), (730, S28["fy"] + 40), (730, H + 80), (390, H + 80)]), (.55, .58, .72), alpha=.7)
    if part == "all":
        t = float(tight); k = 1.0 - .08 * t
        cr = crow(bird, "hunch", "frost_thin", S28["yaw"], S28["pitch"], S28["fx"], S28["fy"], S28["ppu"] * k, L, rd, rim=rim, ink=11, rim_k=1.1,
                  head_yaw=-30 + 4 * t, head_pitch=15 + 8 * t, crest=0.0, brow="flat", eyes="closed" if blink else "half", catch=.35, frost=1.0)
    occl = np.clip(mid.a + bird.a, 0, 1)
    Lp = dict(sun=moon[:2], glow=[(moon[0], moon[1], 400, (.75, .85, 1.0), .35), (900, 1640, 300, (1, .66, .32), .45)],
              rays=dict(mask=(np.arange(H)[:, None] < 1300) * (1 - occl), k=.25, length=.45, tint=(.75, .85, 1.0)),
              haze=[(200, 900, "#4a5a80", .06)], bloom=(.82, .3, (.85, .9, 1.0)), vig=.14, vig_col=(.04, .05, .1), sat=.95, sat_masks=[(bird.a, .3)])
    layers = [(far, dict(blur=2.5, haze=.08, haze_col="#3a4a70")), (mid, {}), (bird, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird)


# ---------------------------------------------------------------------- SHOT 29: extreme close profile on the eye (the rhyme of 4), frosted, dull
def _s29_build(tilt=0.0, part="all"):
    """the head in right profile filling the frame (about 980 px wide), the eye at (520, 760): dull, a tiny catchlight, frost on the
    feather brow and the crown, the crest flat. tilt 0..1 eases into the lock-on (head roll) toward the door (screen right)."""
    P_ = B.PAL(); L = (.25, -.4, .75); rd = (-.3, -1, 0); rim = P_["crow_rim_silver"]
    far = Plane(); bird = Plane(); bird.ink_k = 1.0
    B.vgrad(far, [(0, "#16223e"), (.5, "#2c3e64"), (1, "#3c4c70")], 0, H)
    far.add(ellipse(300, 260, 600, 500), "#8fa6d0", alpha=.45, blur=180)    # the moon off the top left
    far.add(ellipse(980, 1500, 360, 300), "#ffb060", alpha=.25, blur=120)   # the warm window far behind, a soft bokeh
    far.add(ellipse(900, 300, 700, 500), "#5a6e9c", alpha=.5, blur=200)
    for i in range(26):
        r_ = np.random.default_rng(290 + i)
        far.add(ellipse(r_.uniform(0, W), r_.uniform(300 if i % 2 else 1100, 1900), r_.uniform(24, 70), r_.uniform(24, 70)), "#ffc080" if i % 3 == 0 else "#a8bce0",
                alpha=r_.uniform(.12, .35), blur=10)
    if part == "all":
        Cm = CC()
        c0 = Cm.Crow(pose="perch", cond="thin")
        hc = tuple(c0.hc)
        cam = Cm.crow_cam(-90, 0, 520, 760, 470, anchor=hc)
        # place so the EYE (not the head centre) lands at (520, 760): paint once to find it, then shift the camera
        cr = Cm.Crow(pose="perch", cond="thin", head_yaw=-6 * tilt, head_roll=-32 * tilt, head_pitch=-4 * tilt, crest=.5 * tilt, brow="soft",
                     eyes="open", catch=.25 + .35 * tilt, frost=.12)
        tmp = Plane(); cr.paint(tmp, cam, L=L, rd=rd, ink=14, rim=rim)
        e = getattr(cr, "eye_xy", None)
        dx, dy = (520 - e[0], 760 - e[1]) if e is not None else (0, 0)
        cam = Cm.crow_cam(-90, 0, 520 + dx, 760 + dy, 470, anchor=hc)
        cr.paint(bird, cam, L=L, rd=rd, ink=14, rim=rim, rim_k=1.1)
        # frost crystals on the feather brow and the crown (beyond A's specks: small bright six-point stars)
        rng = np.random.default_rng(29)
        for _ in range(60):
            th = rng.uniform(.25, 1.35); ph = rng.uniform(-.9, .6)
            q = cam.pt(cr._W(cr.hpt(.95 * math.sin(ph) * 0 + .3, math.cos(th) * 1.0, math.sin(th) * math.cos(ph) * -1 + .2)))
            r = rng.uniform(3, 8)
            for a in range(3):
                aa = math.radians(a * 60 + rng.uniform(0, 30))
                bird.stroke([(q[0] - math.cos(aa) * r, q[1] - math.sin(aa) * r), (q[0] + math.cos(aa) * r, q[1] + math.sin(aa) * r)], 2.2, 1.0, "#eef6ff", alpha=.85, clip=bird.a)
    occl = np.clip(bird.a, 0, 1)
    Lp = dict(sun=(300, 260), glow=[(300, 260, 500, (.75, .85, 1.0), .3)], haze=[], bloom=(.82, .25, (.85, .9, 1.0)), vig=.14, vig_col=(.04, .05, .1),
              sat=.95, sat_masks=[(bird.a, .3)])
    layers = [(far, dict(blur=6.0)), (bird, {})]
    return layers, Lp, occl, dict(far=far, crow=bird)


# ---------------------------------------------------------------------- SHOT 27: night wide from across the lane
def _s27_build(part="all", flicker=0.0):
    """the house front three-quarter at night, snow on the roof, ONE warm amber window, the green door dark, the moon behind the
    roof; the fence and the crow's post in the foreground third with the crow small (110 px), a cold silver rim; moonlit snow."""
    P_ = B.PAL(); L = (.2, -.5, .6); rd = (.3, -1, 0); rim = P_["crow_rim_silver"]
    far = Plane(); far.ink_k = .55; mid = Plane(); mid.ink_k = .8; bird = Plane(); bird.ink_k = 1.0
    moon = (760, 300, 90)
    B.vgrad(far, [(0, "#0c1630"), (.6, P_["sky_night"]), (1, "#3a4c74")], 0, 900)
    B.stars(far, (0, 0, W, 700), n=90, seed=27)
    far.add(ellipse(moon[0], moon[1], 420, 420), "#a8bce4", alpha=.5, blur=140)
    B.moon(far, *moon)
    # the house: front wall (left, facing us three-quarter) and the gable end (right, in shadow), roof with snow
    wl = "#5a6484"
    front = poly([(120, 600), (700, 560), (700, 1060), (120, 1090)])
    form(far, front, wl, light=L, shade="#2a3048", core=-.5, ink=6, R=40, flat=.5)
    cm = rast(front).full()
    for k in range(13):
        far.stroke([(120, 620 + k * 37), (700, 582 + k * 36)], 3, 3, "#283048", alpha=.55, clip=cm, taper=(0, 0))
    gable = poly([(700, 560), (960, 600), (960, 1050), (700, 1060)])
    form(far, gable, "#3a4462", light=L, shade="#1e2438", core=.3, ink=6, R=30, flat=.5)
    form(far, poly([(700, 560), (830, 400), (960, 600)]), "#3a4462", light=L, shade="#1e2438", ink=6, R=20)
    roof = poly([(90, 610), (700, 568), (830, 405), (300, 420)])
    form(far, roof, "#30304a", light=L, shade="#181828", ink=6, R=20)
    form(far, B.spline([(85, 615), (300, 410), (830, 395), (720, 575), (400, 590)], t=.6), "#c8d4ec", light=L, shade="#7a88ac", ink=5, R=20)
    far.add(ellipse(560, 420, 300, 60), "#e8f0ff", alpha=.35, blur=20)    # moon sheen on the roof snow
    B.window_lit(far, 520, 800, 150, 170, L=L, lit=1.0 + .06 * flicker, snow=10, ink=5)
    B.window_lit(far, 840, 790, 90, 120, L=L, lit=0.0, snow=8, ink=5)
    B.door(far, 270, 930, 120, 240, L=L, col=mix(P_["door_green"], "#0c1420", .45), ink=5)
    far.add(ellipse(520, 1000, 300, 120), "#ffb060", alpha=.4, blur=50)     # the window's spill on the snow below it
    B.snow_field(far, 1060, L=L, far="#7a8cb4", lit="#b6c6e2", shade="#4e5e88", seed=271, drifts=5, bottom=1400,
                 warm=(520, 1100, 280, (1, .66, .34), .5))
    # the lane and our side: the fence with the crow's post in the foreground third
    B.snow_field(mid, 1380, L=L, far="#8a9cc4", lit="#c4d2ea", shade="#56689a", seed=272, drifts=6, bottom=H + 40)
    B.weeds(mid, (-20, 1500, W + 20, 1950), n=24, seed=27, col="#3a3448")
    for i, px in enumerate(range(-40, W + 120, 150)):
        B.post(mid, px, 1180 - i * 4, 60, 1460 - i * 2, L=L, rim=rim, rim_dir=rd, snow=14, seed=270 + i, ink=6)
    B.rail(mid, 1230, -60, W + 60, 34, L=L, rim=rim, rim_dir=rd, snow=12, seed=273, ink=6, tilt=-.3)
    B.rail(mid, 1360, -60, W + 60, 30, L=L, rim=rim, rim_dir=rd, snow=10, seed=274, ink=6, tilt=-.3)
    B.post(mid, 320, 1150, 84, 1480, L=L, rim=rim, rim_dir=rd, snow=0, seed=275, ink=7, frost=.6)
    if part == "all":
        crow(bird, "hunch", "frost_thin", 150, 4, 322, 1152, 30, L, rd, rim=rim, ink=6, rim_k=1.2, head_yaw=40, crest=0.0)
    occl = np.clip(mid.a + bird.a, 0, 1)
    skym = np.zeros((H, W), np.float32); skym[:560] = 1
    Lp = dict(sun=moon[:2], glow=[(moon[0], moon[1], 360, (.75, .85, 1.0), .4), (520, 800, 260, (1, .66, .32), .55), (520, 800, 90, (1, .85, .55), .5)],
              rays=dict(mask=skym * (1 - far.a * 0), k=.15, length=.4, tint=(.75, .85, 1.0)),
              haze=[(900, 1200, "#3a4a70", .08)], bloom=(.8, .3, (1, .84, .62)), vig=.16, vig_col=(.04, .05, .1), sat=.95, sat_masks=[(bird.a, .2)])
    layers = [(far, dict(blur=1.5, haze=.1, haze_col="#3a4a70")), (mid, {}), (bird, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird)


# ====================================================================== THE YARD (A's one 3D layout) for 13, 14, 15, 17, 21, 27, 30
def ycam(eye, tgt, f, cx, cy):
    return CC().Yard.cam_at(eye, tgt, f=f, cx=cx, cy=cy)

def yard_far(cam, season, **kw):
    """A's Yard rendered for this camera as a full opaque Plane (before the light pass) + its info dict"""
    R = CC().Yard().render(cam, season, **kw)
    far = Plane(); far.rgb[:] = np.clip(R["img"], 0, 1); far.a[:] = 1
    return far, R

def yard_dress(pl, cam, season, k=1.0, seed=0, fence=True, post=True, ground_y=None):
    """what the yard needs for the depthlight look: the LONG shadows of the fence pickets and the crow's post running toward the
    lens (the low sun is behind the house), and a soft mottle over the ground (no big flat lawn)."""
    Cm = CC(); s = unit(v3(*Cm.SUN_W)); hd = -np.array([s[0], 0.0, s[2]]); hd /= np.linalg.norm(hd); tanel = s[1] / math.hypot(s[0], s[2])
    m = np.zeros((H, W), np.float32)
    zmin = cam.e[2] + .35
    def shadow(x, z, h, w):
        Ls = h / tanel
        if hd[2] < 0: Ls = min(Ls, max(0.0, (z - zmin) / -hd[2]))
        if Ls < .05: return
        P = [(x - w / 2, 0, z), (x + w / 2, 0, z), (x + w / 2 + hd[0] * Ls, 0, z + hd[2] * Ls), (x - w / 2 + hd[0] * Ls, 0, z + hd[2] * Ls)]
        if any(cam.depth(p) < .05 for p in P): return
        q = np.array([cam.pt(p) for p in P], np.float32)
        if np.abs(q).max() > 20000: return
        cv2.fillPoly(m, [np.round(q * 4).astype(np.int32)], 1.0, lineType=cv2.LINE_AA, shift=2)
    if fence:
        for x0, x1 in ((-9.0, Cm.POST[0] - .1), (Cm.POST2[0] + .1, 11.0)):
            for x in np.arange(x0 + .1, x1 - .05, .16): shadow(x, Cm.FENCE_Z + .07, 1.05, .09)
        for x in list(np.arange(-9.0, -.2, 1.8)) + list(np.arange(3.7, 11, 1.8)): shadow(x, Cm.FENCE_Z, 1.25, .14)
        shadow(Cm.POST2[0], Cm.FENCE_Z, Cm.POST_H, Cm.POST_W)
    if post: shadow(Cm.POST[0], Cm.FENCE_Z, Cm.POST_H + .35, Cm.POST_W * 1.3)
    m = cv2.GaussianBlur(m, (0, 0), 3)
    win = season in ("winter", "first_snow", "frozen_morning")
    col = {"winter_night": (.52, .58, .82), "frozen_morning": (.7, .74, .92)}.get(season, (.66, .72, .92) if win else (.66, .52, .5))
    a = (m * .55 * k)[..., None]
    pl.rgb[:] = pl.rgb * (1 - a + a * np.array(col, np.float32))
    gy = int(ground_y if ground_y is not None else 0)
    nk_ = 1.7 if season == "winter_night" else (1.3 if win else 1.0)
    B.mottle(pl, (0, gy, W, H), (.86, .88, .96) if win or season == "winter_night" else (.86, .8, .74), k=.32 * k * nk_, cells=(7, 9), seed=seed)
    B.mottle(pl, (0, gy, W, H), (.9, .9, .96) if win or season == "winter_night" else (.92, .86, .8), k=.22 * k * nk_, cells=(18, 24), seed=seed + 1)
    if win or season == "winter_night":      # soft wind ridges in the snow: a lit crest over a blue trough, across the lawn
        rng = np.random.default_rng(seed + 5)
        for _ in range(9):
            x0 = rng.uniform(-200, W); y0 = rng.uniform(max(gy, 0) + 80, H); w_ = rng.uniform(260, 600); h_ = rng.uniform(16, 34)
            pl.multiply(ellipse(x0, y0 + h_ * .6, w_, h_), (.72, .76, .92), alpha=.55 * k, blur=10)
            pl.add(ellipse(x0, y0 - h_ * .2, w_ * .9, h_ * .45), "#ffffff", alpha=.35 * k, blur=6)
    yy = np.arange(H, dtype=np.float32)[:, None]
    t = np.clip((yy - max(gy, H * .55)) / (H - max(gy, H * .55)), 0, 1) ** 1.4      # the near ground falls into shade toward the lens
    near = np.array((.62, .62, .8) if win or season == "winter_night" else (.66, .56, .56), np.float32)
    pl.rgb[:] = pl.rgb * (1 - (.4 * k * t)[..., None] + (.4 * k * t)[..., None] * near)
    if win or season == "winter_night":
        rng = np.random.default_rng(seed + 9)
        for _ in range(90):
            x, y = rng.uniform(0, W), rng.uniform(max(gy, 0), H)
            pl.add(ellipse(x, y, 1.6, 1.6), "#ffffff", alpha=rng.uniform(.3, .8) * k)

def door_quad(cam):
    Cm = CC(); x0, x1, y0, y1 = 0.6, 1.6, 0.2, 2.3; z = Cm.HOUSE_Z
    pts = [cam.pt((x, y, z)) for x, y in ((x0, y1), (x1, y1), (x1, y0), (x0, y0))]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (sum(xs) / 4, sum(ys) / 4, max(xs) - min(xs), max(ys) - min(ys))

def yard_crow(bird, cam, L, rd, rim, ink=11, rim_k=1.0, rim_px=None, feet=None, scale=1.0, heading=0.0, **kw):
    """A's crow on the post in a yard camera (Yard.crow_anchor), facing the house unless heading says otherwise"""
    Cm = CC(); an = Cm.Yard.crow_anchor(cam, P=feet, scale=Cm.CROW_SCALE * scale)
    M = (an["M"][0], heading, an["M"][2])
    cr = Cm.Crow(**kw).paint(bird, cam, L=L, rd=rd, ink=ink, rim=rim, M=M, rim_k=rim_k, rim_px=rim_px)
    return cr, an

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

def yard_Lp(R, occl, glow_k=1.0, warm=(1, .72, .4), extra=(), haze_col="#f0c890", sat=.97, bird=None, rays_k=.35, night=False):
    sun = R["sun"]; sx, sy = float(sun[0]), float(sun[1])
    sky = np.zeros((H, W), np.float32)
    g = [(sx, sy, 560, warm, .55 * glow_k), (sx, sy, 170, (1, .93, .74), .55 * glow_k)] if not night else []
    g += list(extra)
    Lp = dict(sun=(sx, sy), glow=g, haze=[(int(sy) + 120, int(sy) + 520, haze_col, .10)], bloom=(.8, .3, (1, .86, .66)),
              vig=.16, vig_col=(.08, .06, .1), sat=sat, sat_masks=[(bird.a, .45)] if bird is not None else [])
    if not night and -400 < sy < H:
        Lp["rays"] = dict(mask=np.clip(1 - occl, 0, 1), k=rays_k, length=.55, tint=warm, src=(sx, sy))
    return Lp


# ---------------------------------------------------------------------- SHOTS 13, 15, 30: the stake-out from just behind the post
S13 = dict(eye=(.05, 1.98, .2), tgt=(1.15, 1.0, 14.0), f=1000, cx=660, cy=760)
def s13_cam(): return ycam(S13["eye"], S13["tgt"], S13["f"], S13["cx"], S13["cy"])
S13_L = (.45, -.55, .55); S13_RD = (.75, -.65, 0)
S13_CROW = {
    "stakeout_landing": dict(heading=75, pose="perch", cond="sleek", head_yaw=10, head_pitch=-4, crest=.2, brow="flat"),
    "stakeout_hunch": dict(heading=75, pose="hunch", cond="hunched", head_yaw=15, head_pitch=4, crest=.1, brow="flat"),
    "stakeout_lockon": dict(heading=75, pose="lockon", cond="sleek", head_yaw=8, head_roll=-16, head_pitch=-2, crest=1.0, brow="glare"),
    "frozen": dict(heading=75, pose="hunch", cond="hunched", head_yaw=15, head_pitch=4, crest=.1, brow="flat"),
    "stakeout_lockon_frost": dict(heading=75, pose="lockon", cond="thin", frost=.15, head_yaw=8, head_roll=-16, head_pitch=-2, crest=1.0, brow="glare", catch=.8),
}

def _s13_build(season="autumn", tod=None, drawing="stakeout_hunch", handle=0.0, part="all", night_k=0.0, snail=None):
    """13 / 15 / 30: the post close at the lower left with the crow on it seen from behind, its head turned in right profile to the
    GREEN door up the path; the low sun behind the house (rim on the crow, long shadows toward us). handle 0..1: the brass lever
    turned down. night_k: 15's midnight (blue night over the dusk picture, the window warm). snail: (kind, t) for 15."""
    cam = s13_cam(); Cm = CC()
    kw = {}
    if season == "winter_night": kw = dict(stone="under_snow")
    far, R = yard_far(cam, season, tod=tod, **kw)
    yard_dress(far, cam, season, k=1.0, seed=13, ground_y=R["pts"]["door"][1] + 60)
    dx, dy, dw, dh = door_quad(cam)
    win = R["pts"]["window"]
    door_p = Plane()
    B.door(door_p, dx, dy, dw * .9, dh * .95, L=(.3, -.5, .6), col=mix(B.PAL()["door_green"], "#0c1420", .45 if season == "winter_night" else 0.0),
           handle_down=handle, ink=3, rim=None)
    if night_k > 0:       # 15's night: the dusk picture under a blue night, the window warm, the door dark
        nk = night_k
        far.rgb[:] = far.rgb * (1 - nk + nk * np.array((.7, .74, .94), np.float32))      # a soft night: never a dark flash (critic B-2)
        door_p.rgb[:] = door_p.rgb * (1 - nk + nk * np.array((.72, .74, .92), np.float32))
        far.add(ellipse(win[0], win[1], 120, 90), "#ffb060", alpha=.9 * nk, blur=10)
        far.add(ellipse(win[0], win[1], 70, 55), "#fff0c0", alpha=.8 * nk, blur=6)
        far.add(ellipse(win[0], win[1] + 160, 260, 120), "#ffb060", alpha=.35 * nk, blur=50)
        B.stars(far, (0, 0, W, 300), n=40, seed=15)
        far.add(ellipse(900, 160, 34, 34), "#f4f1e2", alpha=nk)
    rim = Cm.RIM_SILVER if season in ("winter", "winter_night") else Cm.RIM_GOLD
    if night_k > 0: rim = mix(rim, Cm.RIM_SILVER, night_k)
    bird = Plane(); bird.ink_k = 1.1
    cr = None
    if part in ("all", "crow"):
        kw = dict(S13_CROW[drawing])
        cr, an = yard_crow(bird, cam, S13_L, S13_RD, rim, ink=11, rim_k=1.15, rim_px=9, **kw)
        if night_k > 0:
            bird.rgb[:] = bird.rgb * (1 - .1 * night_k)
    sn = Plane(); sn.ink_k = 1.0
    if snail is not None:     # a snail sprite (drawn level, turned when placed)
        Cm.snail(sn, 540, 1800, 36, S13_L, rd=S13_RD, ink=5, rim=rim, facing=1, stretch=snail, eyes=1.0)
        if night_k > 0: sn.rgb[:] = sn.rgb * (1 - .25 * night_k)
    occl = np.clip(far.a * (R["occl"] if R.get("occl") is not None else 1) + bird.a, 0, 1)
    nightish = season == "winter_night"
    extra = []
    if nightish or night_k > .5:
        extra = [(win[0], win[1], 240, (1, .66, .32), .6), (win[0], win[1], 80, (1, .85, .55), .5), (900, 160, 300, (.75, .85, 1.0), .25)]
    Lp = yard_Lp(R, occl, glow_k=1.0 - night_k, extra=extra, bird=bird, night=nightish or night_k > .5,
                 haze_col="#8a9ac0" if nightish else "#f0c890", warm=(.8, .88, 1.0) if season == "winter" else (1, .72, .4))
    if nightish:
        Lp["vig_col"] = (.03, .04, .09)
    layers = [(far, {}), (door_p, {}), (bird, {}), (sn, {})]
    return layers, Lp, occl, dict(far=far, door=door_p, crow=bird, snail=sn)

S13_MED = 72.0
def _s13_states():
    jobs = [(dict(drawing="stakeout_hunch"), {"full": "full", "hunch": ("crow", None), "door0": ("door", None)}),
            (dict(part="none"), {"plate": "full"}),
            (dict(drawing="stakeout_landing", part="crow"), {"landing": ("crow", None)}),
            (dict(drawing="stakeout_lockon", part="crow"), {"lockon": ("crow", None)}),
            (dict(part="none", handle=1.0), {"door1": ("door", None)})]
    return bake_shot("s13", _s13_build, jobs, S13_MED, deps=(_s13_states, yard_far, yard_dress, door_quad, yard_crow, yard_Lp, s13_cam), v=3)

def door_handle_glint(c, f, f_turn, x, y):
    """a small brass glint when the lever turns (the read at this size)"""
    t = f - f_turn
    if 0 <= t < 10:
        a = math.sin(math.pi * t / 10.0)
        p = skia.Paint(Color4f=skia.Color4f(1, .95, .7, .9 * a), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))
        c.drawCircle(x, y, 7 + 6 * a, p)
        for ang in (0, 90):
            c.save(); c.translate(x, y); c.rotate(ang + 45 * t / 10.0)
            c.drawRect(skia.Rect(-26 * a, -1.5, 26 * a, 1.5), skia.Paint(Color4f=skia.Color4f(1, .97, .8, .8 * a), AntiAlias=True)); c.restore()

DRIFT.update({"13": (.45, -.25)})
def shot13(c, f, st):
    S = _s13_states()
    feet = CC().Yard.crow_anchor(s13_cam())["feet"]
    d = cur_drawing(st, "crow", "stakeout_landing" if f < 1260 else ("stakeout_hunch" if f < 1290 else "stakeout_lockon"))
    b = blend_of(st, "crow")
    dyc = float(chan(st, "crow", "dy", 0.0) or 0.0)
    h_on = swapped(st, "door", f, 1288)
    hx, hy = door_quad(s13_cam())[:2]
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["door1" if h_on else "door0"])
        c.save()
        if d != "stakeout_lockon":
            k = breath_k(f, 120, .006); c.translate(feet[0], feet[1]); c.scale(1.0, k); c.translate(-feet[0], -feet[1])
        else:
            pop_about(c, b, feet[0], feet[1])
        B.put(c, S[{"stakeout_landing": "landing", "stakeout_hunch": "hunch"}.get(d, "lockon")], dy=dyc)
        c.restore()
        door_handle_glint(c, f, swap_frame(st, "door", "handle_down", 1288), hx - door_quad(s13_cam())[2] * .32, hy + 4)
        leaf_fall_simple(c, f, n=7, seed=131)

def leaf_fall_simple(c, f, n=8, seed=0, col=(.86, .45, .16), box=(-40, -60, W + 40, 1500), size=(6, 11), speed=(1.4, 2.4), alpha=.85):
    """a few small autumn leaves tumbling across the back light (live, painted as tiny ellipses)"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); sp = rng.uniform(*speed); ph = rng.uniform(0, 6.28); s = rng.uniform(*size)
        y = y0 + (py - y0 + sp * f) % (y1 - y0); x = x0 + (px - x0 - .5 * sp * f + 40 * math.sin(f / 20.0 + ph)) % (x1 - x0)
        cc = [min(1, max(0, col[j] + rng.uniform(-.1, .1))) for j in range(3)]
        c.save(); c.translate(x, y); c.rotate(57 * math.sin(f / 15.0 + ph) + i * 40); c.scale(1, .4 + .6 * abs(math.cos(f / 11.0 + ph)))
        c.drawOval(skia.Rect(-s, -s * .55, s, s * .55), skia.Paint(Color4f=skia.Color4f(cc[0], cc[1], cc[2], alpha), AntiAlias=True)); c.restore()


# ---- 15: the time-lapse (same frame, the crow pixel-identical, the days cycle, a snail climbs the post and crosses the tail)
S15_TOD = [("noon", dict(tod=None)), ("dusk", dict(tod="dusk")), ("night", dict(tod="dusk", night_k=1.0)), ("dawn", dict(tod="overcast"))]
def _s15_states():
    jobs = []
    for i, (nm, kw) in enumerate(S15_TOD):
        ex = {"full_" + nm: "full", "crow_" + nm: ("crow", None), "door_" + nm: ("door", None)}
        jobs.append((dict(drawing="frozen", **kw), ex))
        jobs.append((dict(part="none", **kw), {"plate_" + nm: "full"}))
        jobs.append((dict(part="none", snail=0.0, **kw), {"snail0_" + nm: ("snail", None)}))
        jobs.append((dict(part="none", snail=1.0, **kw), {"snail1_" + nm: ("snail", None)}))
    return bake_shot("s15", _s13_build, jobs, S13_MED, deps=(_s15_states, yard_far, yard_dress, door_quad, yard_crow, yard_Lp, s13_cam), v=4)

S15_LIFT = {"night": 104.0, "dusk": 108.0}   # critic B-2: target mean grey of the night/dusk plates, so the cycle never strobes
_S15_LIT = {}
def _lift_item(item, g):
    """gamma-lift a premultiplied sprite's colour (alpha kept)"""
    img, xy = item
    arr = img.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(np.float32) / 255.0
    a = arr[..., 3:4]; col = np.where(a > 1e-4, arr[..., :3] / np.maximum(a, 1e-4), 0)
    col = np.clip(col, 0, 1) ** g
    out = (np.dstack([col * a, a]) * 255 + .5).clip(0, 255).astype(np.uint8)
    return skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType), xy

def _s15_lit():
    """the four time-of-day states with the dusk and night lifted to a soft, never-black level (critic B-2): the gamma is fitted
    on the plate to the S15_LIFT mean grey; the crow gets a gentler lift (g**.5) so he stays blue-black with his sheen."""
    if _S15_LIT: return _S15_LIT
    S = dict(_s15_states())
    for nm, target in S15_LIFT.items():
        base = S["plate_" + nm][0].toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)[..., :3].astype(np.float32) / 255.0
        lo, hi = .2, 1.0
        for _ in range(24):
            g = (lo + hi) / 2
            if (base ** g).mean() * 255 < target: hi = g
            else: lo = g
        for k in ("plate_", "door_", "snail0_", "snail1_"): S[k + nm] = _lift_item(S[k + nm], g)
        S["crow_" + nm] = _lift_item(S["crow_" + nm], g ** .5)
    _S15_LIT.update(S); return _S15_LIT

def _day_mix(days):
    """frac(days): 0 noon, .25 dusk, .5 midnight, .75 dawn -> [(state, weight)]"""
    u = (days % 1.0) * 4.0; i = int(u) % 4; t = ease(u - int(u))
    names = [n for n, _ in S15_TOD]
    return [(names[i], 1 - t), (names[(i + 1) % 4], t)]

S15_POST = [(265, 1900), (275, 1460)]     # the snail's climb up the post face (screen, bottom -> top)
S15_TAIL = [(200, 1320), (40, 1400)]      # then across the hanging tail toward the frame edge
DRIFT.update({"15": (.45, -.2)})
def shot15(c, f, st):
    S = _s15_lit()
    L_ = st.get("light") or {}
    days = float(L_.get("days", 0.0) or 0.0)
    mix_ = _day_mix(days)
    sn_kind = cur_drawing(st, "snail", "snail_on_post" if f < 1496 else "snail_on_tail")
    climb = float(chan(st, "snail", "climb", min(1.0, max(0.0, (f - 1440) / 55.0))) or 0.0)
    cross = float(chan(st, "snail", "cross", min(1.0, max(0.0, (f - 1496) / 30.0))) or 0.0)
    if sn_kind == "snail_on_post":
        p0, p1 = S15_POST; t = climb; ang = -90; stretch = 1 if (f // 2) % 2 else 0
    else:
        p0, p1 = S15_TAIL; t = cross; ang = 180 + math.degrees(math.atan2(p0[1] - p1[1], p0[0] - p1[0])); stretch = 1 if (f // 2) % 2 else 0
    sx, sy = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
    with cam(c, st):
        for nm, w in mix_:
            if w < .002: continue
            B.put(c, S["plate_" + nm], alpha=1.0 if nm == mix_[0][0] else w)
        for nm, w in mix_:
            if w < .002: continue
            B.put(c, S["door_" + nm], alpha=1.0 if nm == mix_[0][0] else w)
            B.put(c, S["crow_" + nm], alpha=1.0 if nm == mix_[0][0] else w)
        for nm, w in mix_:
            if w < .002: continue
            item = S["snail%d_%s" % (stretch, nm)]
            c.save(); c.translate(sx, sy); c.rotate(ang); c.translate(-540, -1800)
            B.put(c, item, alpha=1.0 if nm == mix_[0][0] else w); c.restore()


# ---- 30: the same frame in the winter night, the frost-thin lock-on that never left the door
def _s30_states():
    jobs = [(dict(season="winter_night", drawing="stakeout_lockon_frost"), {"full": "full", "crow": ("crow", None), "door": ("door", None)}),
            (dict(season="winter_night", part="none"), {"plate": "full"})]
    return bake_shot("s30", _s13_build, jobs, 64.0, deps=(_s30_states, yard_far, yard_dress, door_quad, yard_crow, yard_Lp, s13_cam), v=3)

DRIFT.update({"30": (.4, -.3)})
def shot30(c, f, st):
    S = _s30_states()
    feet = CC().Yard.crow_anchor(s13_cam())["feet"]
    with cam(c, st):
        B.put(c, S["plate"]); B.put(c, S["door"])
        k = breath_k(f, 150, .004)
        c.save(); c.translate(feet[0], feet[1]); c.scale(1.0, k); c.translate(-feet[0], -feet[1])
        B.put(c, S["crow"]); c.restore()
        flake_layers(c, f, col=(.86, .9, 1.0), k=.8, seed=30, wind=.1)


# ---------------------------------------------------------------------- SHOT 14: the lock-on head at the frame edge, the door opens a crack
S14 = dict(eye=(-.12, 1.95, 1.05), tgt=(1.1, 1.15, 14.0), f=2500, cx=700, cy=820)
def s14_cam(): return ycam(S14["eye"], S14["tgt"], S14["f"], S14["cx"], S14["cy"])
S14_REACH = [0.0, .2, .4, .6, .8, 1.0]
def _s14_build(door="shut", reach=None, bottle_left=False, part="all"):
    """over the crow's head (huge, at the left edge, locked on, crest up) to the GREEN door far up the path, big in the long lens.
    door 'crack': the door opens a warm crack; reach 0..1: the sleeve + ball hand from the crack down to the step with the empty
    bottle; bottle_left: the bottle standing on the step."""
    cam = s14_cam(); Cm = CC()
    L = (.45, -.5, .55); rd = (.6, -.8, 0)
    far, R = yard_far(cam, "late_autumn")
    yard_dress(far, cam, "late_autumn", k=.8, seed=14, ground_y=0)
    dx, dy, dw, dh = door_quad(cam)
    dp = Plane(); dp.ink_k = 1.0
    B.door(dp, dx, dy, dw * .92, dh * .97, L=(.3, -.5, .6), ajar=.42 if door == "crack" else 0.0, handle_down=0.0, ink=6)
    step_y = dy + dh * .5 + dh * .035
    hand = Plane(); hand.ink_k = 1.0
    bx = dx - dw * .32
    if bottle_left:
        B.milk_bottle(hand, bx, step_y, dh * .22, L=(.3, -.5, .6), ink=4)
    if reach is not None:
        crack_x = dx - dw * .92 / 2 + dw * .92 * .42 * .32 * .5
        sh = (crack_x, dy - dh * .05)
        hp = (bx, step_y - dh * .25)
        rr = .12 + .88 * reach      # reach 0 = the hand just out of the crack
        hx = sh[0] + (hp[0] - sh[0]) * rr; hy = sh[1] + (hp[1] - sh[1]) * rr
        hr = dh * .045
        def hold(p, h):
            if not bottle_left: B.milk_bottle(p, h[0], h[1] + dh * .2, dh * .22, L=(.3, -.5, .6), ink=4)
        Cm.coat_arm(hand, sh, (hx, hy), (.3, -.5, .6), rd, hr, ink=5, w=hr * 1.5, bend=.25, hand_under=hold)
    bird = Plane(); bird.ink_k = 1.1
    if part in ("all", "crow"):
        c0 = Cm.Crow(pose="lockon", cond="sleek")
        cc = Cm.crow_cam(-118, 4, 120, 760, 225, anchor=tuple(c0.hc))
        cr = Cm.Crow(pose="lockon", cond="sleek", head_yaw=-8, head_roll=14, head_pitch=-2, crest=1.0, brow="glare", catch=1.0)
        cr.paint(bird, cc, L=L, rd=rd, ink=14, rim=Cm.RIM_GOLD, rim_k=1.2, rim_px=14)
    occl = np.clip(bird.a, 0, 1)
    Lp = yard_Lp(R, np.clip(R["occl"] if R.get("occl") is not None else 0, 0, 1), bird=bird, rays_k=.25)
    Lp["glow"] = list(Lp["glow"]) + [(dx - dw * .3, dy, 160, (1, .8, .5), .35 if door == "crack" else 0.0)]
    layers = [(far, dict(blur=1.5)), (dp, dict(blur=1.0)), (hand, dict(blur=.8)), (bird, {})]
    return layers, Lp, occl, dict(far=far, door=dp, hand=hand, crow=bird)

def _s14_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None), "door0": ("door", None)}),
            (dict(part="none"), {"plate": "full"}),
            (dict(part="none", door="crack"), {"door1": ("door", None)}),
            (dict(part="none", bottle_left=True), {"bottle": ("hand", None)})]
    for i, r in enumerate(S14_REACH):
        jobs.append((dict(part="none", door="crack", reach=r), {"arm%d" % i: ("hand", None)}))
        jobs.append((dict(part="none", door="crack", reach=r, bottle_left=True), {"armx%d" % i: ("hand", None)}))
    return bake_shot("s14", _s14_build, jobs, 72.0, deps=(_s14_states, yard_far, yard_dress, door_quad, yard_Lp, s14_cam), v=1)

DRIFT.update({"14": (.4, -.3)})
def shot14(c, f, st):
    """the crow never moves (crest up, no breath); the door cracks, the hand sets the bottle, lets go, withdraws, the door shuts"""
    S = _s14_states()
    dd = cur_drawing(st, "door", "crack_bottle" if 1361 <= f < 1396 else "shut")
    hd = cur_drawing(st, "hand", "bottle_set" if f >= 1365 else "none")
    reach = chan(st, "hand", "reach", None); bottle = chan(st, "hand", "bottle", None)
    if reach is None:
        reach = ease(min(1, max(0, (f - 1365) / 11.0))) if f < 1378 else 1 - ease(min(1, max(0, (f - 1378) / 12.0)))
    if bottle is None: bottle = 1.0 if f >= 1378 else 0.0
    reach = float(reach); left = float(bottle) >= .5
    with cam(c, st):
        B.put(c, S["plate"])
        if hd == "bottle_set" and dd == "crack_bottle" or (hd == "bottle_set" and reach > .02):
            B.put(c, S["door1"])
            i = int(round(min(1, max(0, reach)) * (len(S14_REACH) - 1)))
            B.put(c, S[("armx%d" if left else "arm%d") % i])
        else:
            B.put(c, S["door1" if dd == "crack_bottle" else "door0"])
            if left: B.put(c, S["bottle"])
        B.put(c, S["crow"])
        motes(c, f, (300, 400, 1000, 1200), n=12, seed=14)


# ---------------------------------------------------------------------- SHOT 17 (the yard whitens) and 21 (tiny, high, steel)
S17 = dict(eye=(.3, 2.3, -.4), tgt=(.9, .9, 10.0), f=1050, cx=720, cy=760)
def s17_cam(): return ycam(S17["eye"], S17["tgt"], S17["f"], S17["cx"], S17["cy"])
def _s17_build(season="late_autumn", stone="visible", part="all", cap=False, cam_=None, tod=None, branches=False, heading=75.0, hyaw=15.0):
    cam = cam_ or s17_cam(); Cm = CC()
    L = (.45, -.55, .55); rd = (.4, -1, 0)
    far, R = yard_far(cam, season, stone=stone, tod=tod)
    yard_dress(far, cam, season, k=1.0, seed=17, ground_y=R["pts"]["door"][1] + 40)
    win = season in ("winter", "winter_night")
    rim = Cm.RIM_SILVER if win else Cm.RIM_GOLD
    bird = Plane(); bird.ink_k = 1.0
    if part in ("all", "crow"):
        cr, an = yard_crow(bird, cam, L, rd, rim, ink=9, rim_k=1.2, rim_px=6, heading=heading, pose="hunch", cond="puffed" if win else "hunched",
                           head_yaw=hyaw, head_pitch=4, crest=.1, brow="flat", catch=1.0)
        if cap:
            t = crow_pt(cr, 0, 1.0, -.05)
            B.snow_cap(bird, t[0], t[1] + 2, crow_head_r(cr) * 1.1, crow_head_r(cr) * .55, L=L, rim=rim, rim_dir=rd, ink=3, seed=17)
    fr = Plane(); fr.ink_k = .9
    if branches:       # bare oak branches across the top: the frame of 21
        B.bare_branches(fr, (W + 60, 140), 192, 640, 34, depth=6, col="#1e1a24", seed=211, snow=1.0)
        B.bare_branches(fr, (-60, 40), -12, 520, 26, depth=5, col="#1e1a24", seed=212, snow=1.0)
    occl = np.clip((R["occl"] if R.get("occl") is not None else 0) + bird.a + fr.a, 0, 1)
    Lp = yard_Lp(R, occl, bird=bird, warm=(.85, .9, 1.0) if win else (1, .74, .44), haze_col="#c8d4e4" if win else "#f0c890",
                 glow_k=.6 if win else 1.0)
    layers = [(far, {}), (bird, {}), (fr, dict(blur=2.0))]
    return layers, Lp, occl, dict(far=far, crow=bird, front=fr)

def _s17_states():
    jobs = [(dict(), {"full": "full", "crow0": ("crow", None)}),
            (dict(part="none"), {"autumn": "full"}),
            (dict(part="none", season="winter", stone="visible"), {"winter_stone": "full"}),
            (dict(part="none", season="winter", stone="under_snow"), {"winter": "full"}),
            (dict(part="crow", season="winter", stone="under_snow"), {"crow1": ("crow", None)}),
            (dict(part="crow", season="winter", stone="under_snow", cap=True), {"crow2": ("crow", None)})]
    return bake_shot("s17", _s17_build, jobs, 76.0, deps=(_s17_states, yard_far, yard_dress, yard_crow, yard_Lp, s17_cam), v=3)

DRIFT.update({"17": (.45, -.25)})
def shot17(c, f, st):
    S = _s17_states()
    L_ = st.get("light") or {}
    snow = L_.get("snow")
    snow = ease(min(1, max(0, (f - 1610) / 40.0))) if snow is None else float(snow)
    _, ts = ladder(st, "stone", "in_grass", "under_snow", 2, default_t=ease(min(1, max(0, (f - 1630) / 20.0))))
    _, tc = ladder(st, "crow", "high_34_hunch", "snowcap_small", 2, default_t=ease(min(1, max(0, (f - 1652) / 14.0))))
    with cam(c, st):
        B.put(c, S["autumn"])
        if snow > 0: B.put(c, S["winter_stone"], alpha=snow)
        if ts > 0: B.put(c, S["winter"], alpha=min(1.0, ts) * min(1.0, snow * 1.5))
        k = breath_k(f, 130, .005); feet = CC().Yard.crow_anchor(s17_cam())["feet"]
        c.save(); c.translate(feet[0], feet[1]); c.scale(1, k); c.translate(-feet[0], -feet[1])
        B.put(c, S["crow0"])
        if snow > 0: B.put(c, S["crow1"], alpha=snow)
        if tc > 0: B.put(c, S["crow2"], alpha=min(1.0, tc))
        c.restore()
        flake_layers(c, f, col=(.93, .95, 1.0), k=.4 + .8 * snow, seed=17)

S21 = dict(eye=(-1.0, 2.4, 0.0), tgt=(1.4, 1.2, 14.0), f=1000, cx=300, cy=510)
def s21_cam(): return ycam(S21["eye"], S21["tgt"], S21["f"], S21["cx"], S21["cy"])
def _s21_states():
    jobs = [(dict(season="winter", stone="under_snow", cam_=s21_cam(), tod="overcast", branches=True, heading=-100.0, hyaw=20.0), {"full": "full"})]
    return bake_shot("s21", _s17_build, jobs, 76.0, deps=(_s21_states, yard_far, yard_dress, yard_crow, yard_Lp, s21_cam), v=4)

DRIFT.update({"21": (-.45, -.3)})
def shot21(c, f, st):
    S = _s21_states()
    with cam(c, st):
        B.put(c, S["full"])
        flake_layers(c, f, col=(.92, .94, 1.0), k=.9, seed=21, near=False)
        B.flakes(c, f, n=8, seed=219, size=(8, 13), speed=(4.0, 5.5), alpha=.4, col=(.95, .96, 1.0), blur=4.0, wind=.1)


# ---------------------------------------------------------------------- SHOT 27: night from across the lane (A's LANE_NIGHT, our side of the lane)
def s27_cam(): return ycam((.7, 1.55, -.6), (1.0, 2.3, 14.0), 800, 840, 960)
def _s27b_build(flick=0.0, part="all"):
    cam = s27_cam(); Cm = CC()
    L = (.45, -.55, .55); rd = (.3, -1, 0); rim = Cm.RIM_SILVER
    far, R = yard_far(cam, "winter_night", stone="under_snow")
    yard_dress(far, cam, "winter_night", k=.8, seed=27, ground_y=R["pts"]["door"][1] + 40)
    win = R["pts"]["window"]
    for (cx, cy, w, h) in ((820, 330, 560, 70), (300, 520, 640, 60), (980, 620, 420, 50)):     # moonlit night clouds over the dark sky
        B.cloud2(far, cx, cy, w, h, (120, 300), base="#1e2a48", lit="#7f92bc", shade="#141c34", rim="#c8d6f4", seed=int(cx), soft=6)
    B.stars(far, (300, 0, W, 300), n=40, seed=271)
    mid = Plane(); mid.ink_k = .8
    # the lane and our verge in the foreground: moonlit snow with drifts, dead stalks
    glow = Plane()
    glow.add(ellipse(win[0], win[1], 90, 70), "#ffb060", alpha=1.0, blur=14)
    bird = Plane()
    if part == "all":
        yard_crow(bird, cam, L, rd, rim, ink=8, rim_k=1.3, rim_px=6, heading=75, pose="hunch", cond="thin", frost=.15, head_yaw=15, crest=0.0, catch=.8)
    occl = np.clip((R["occl"] if R.get("occl") is not None else 0) + mid.a, 0, 1)
    Lp = dict(sun=(float(win[0]), float(win[1])), glow=[(win[0], win[1], 260, (1, .66, .32), .6), (win[0], win[1], 90, (1, .85, .55), .5),
                                                          (120, 300, 420, (.75, .85, 1.0), .3), (200, 300, 1100, (.45, .55, .85), .25, 1.2)],
              haze=[(900, 1250, "#3a4a70", .08)], bloom=(.8, .3, (1, .84, .62)), vig=.16, vig_col=(.03, .04, .09), sat=.95, sat_masks=[(bird.a, .3)])
    layers = [(far, {}), (bird, {}), (mid, {}), (glow, {})] if part == "glow" else [(far, {}), (bird, {}), (mid, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird, glow=glow)

def _s27_states():
    jobs = [(dict(), {"full": "full"})]
    return bake_shot("s27", _s27b_build, jobs, 62.0, deps=(_s27_states, yard_far, yard_dress, yard_crow, s27_cam), v=2)

DRIFT.update({"27": (.45, -.25)})
def shot27(c, f, st):
    """quiet: snow falling and the warm window's slight flicker (light 'window' +-0.04)"""
    S = _s27_states()
    w = (st.get("light") or {}).get("window")
    w = .04 * math.sin(f * .7) * math.sin(f * .23) if w is None else float(w)
    wx, wy = s27_cam().pt((3.5, 1.62, CC().HOUSE_Z))
    with cam(c, st):
        B.put(c, S["full"])
        p = skia.Paint(Color4f=skia.Color4f(1, .7, .35, min(1.0, .5 + 6 * w) if w > 0 else 0), AntiAlias=True, BlendMode=skia.BlendMode.kScreen,
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))
        if w > 0: c.drawOval(skia.Rect(wx - 110, wy - 80, wx + 110, wy + 80), p)
        if w < 0:
            c.drawOval(skia.Rect(wx - 80, wy - 60, wx + 80, wy + 60), skia.Paint(Color4f=skia.Color4f(.1, .06, .1, min(.5, -6 * w)), AntiAlias=True,
                       BlendMode=skia.BlendMode.kMultiply, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
        flake_layers(c, f, col=(.82, .87, 1.0), k=.9, seed=27)


# ---------------------------------------------------------------------- SHOT 18: the bright rail, the puffed crow, the busy jay's double-take
S18 = dict(fx=330, fy=1112, ppu=104, rail_y=1112, jx=800)
def bird_at(pl, species, fx, fy, ppu, view_yaw, view_pitch, L, rd, rim, ink=8, rim_k=1.0, rim_px=None, **kw):
    """A's jay / sparrow / roost crow (Crow(species=...)), feet anchor at screen (fx, fy)"""
    Cm = CC(); cam = Cm.crow_cam(view_yaw, view_pitch, fx, fy, ppu, anchor=(0, 0, 0))
    b = Cm.Crow(species=species, **kw); b.paint(pl, cam, L=L, rd=rd, ink=ink, rim=rim, rim_k=rim_k, rim_px=rim_px)
    return b

S18_HEAD = [0.0, .5, 1.0]
def _s18_build(part="all", jay=None, head=0.0, fly=0.0):
    """the rail in bright winter sun (tod 'sun'), the crow puffed three-quarter right with its snow cap, glaring off-frame right at the
    door; the jay (A's) lands on the rail at the right with a fat acorn. jay: None | 'fly' | 'land' | 'double'."""
    L = (.35, -.55, .55); rd = (.45, -1, 0); Cm = CC(); rim = "#fff4dc"
    far = Plane(); far.ink_k = .55; mid = Plane(); bird = Plane(); bird.ink_k = 1.1; jp = Plane(); jp.ink_k = 1.0; capp = Plane()
    rail_set(far, mid, L, rim, rd, tod="sun", win=(860, 420), rail_y=S18["rail_y"], post_x=S18["fx"], post_w=150, seed=18)
    if part in ("all", "crow"):
        cr = crow(bird, "hunch", "puffed", -34, -8, S18["fx"], S18["fy"], S18["ppu"], L, rd, rim=rim, ink=11, rim_k=1.1,
                  head_yaw=-40, head_pitch=2, crest=.2, brow="glare", catch=1.0)
        t = crow_pt(cr, 0, 1.0, -.05); hr = crow_head_r(cr)
        B.snow_cap(capp, t[0], t[1] + 6, hr * 1.15, 26, L=L, rim=rim, rim_dir=rd, ink=8, seed=18)
    if jay == "fly":
        bird_at(jp, "jay", 540, 1400, 66, 60, -25, L, rd, rim, ink=7, pose="fly", wing=.2 + .8 * fly, crest=.3, hold="acorn")
    elif jay == "land":
        bird_at(jp, "jay", S18["jx"], S18["fy"] + 2, 92, 40, -6, L, rd, rim, ink=8, pose="perch", cond="sleek", crest=.3, hold="acorn",
                head_yaw=-25 + 85 * head, head_pitch=2, brow="flat", catch=1.0)
    elif jay == "double":
        bird_at(jp, "jay", S18["jx"], S18["fy"] + 2, 92, 40, -6, L, rd, rim, ink=8, pose="perch", cond="puffed", crest=.9, hold="acorn",
                head_yaw=-45, head_pitch=-8, brow="soft", catch=1.0)
    occl = np.clip(mid.a + bird.a + jp.a + capp.a, 0, 1)
    sky = np.zeros((H, W), np.float32); sky[:880] = 1
    Lp = dict(sun=(860, 300), glow=[(860, 300, 520, (1, .9, .7), .45), (860, 300, 150, (1, .97, .85), .5)],
              rays=dict(mask=sky * (1 - occl), k=.3, length=.5, tint=(1, .93, .8), src=(860, 300)),
              haze=[(600, 1000, "#e8eef4", .10)], bloom=(.82, .3, (1, .94, .82)), vig=.14, vig_col=(.08, .08, .14), sat=1.0,
              sat_masks=[(bird.a, .45), (jp.a, .3)])
    layers = [(far, dict(blur=2.5, haze=.12, haze_col="#c8d8e8")), (mid, {}), (bird, {}), (capp, {}), (jp, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird, cap=capp, jay=jp)

def _s18_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None), "cap": ("cap", None)}),
            (dict(part="none"), {"plate": "full"}),
            (dict(part="none", jay="double"), {"jay_double": ("jay", None)})]
    for i, hd in enumerate(S18_HEAD):
        jobs.append((dict(part="none", jay="land", head=hd), {"jay_land%d" % i: ("jay", None)}))
    for i in range(3):
        jobs.append((dict(part="none", jay="fly", fly=i / 2.0), {"jay_fly%d" % i: ("jay", None)}))
    return bake_shot("s18", _s18_build, jobs, 80.0, deps=(_s18_states, bird_at, rail_set), v=1)

DRIFT.update({"18": (.0, -.5)})
def shot18(c, f, st):
    S = _s18_states()
    jd = cur_drawing(st, "jay", None) or ("jay_incoming" if f < 1758 else ("jay_land_acorn" if f < 1812 else "jay_doubletake_hold"))
    fly = chan(st, "jay", "fly", None)
    fly = ease_out(min(1, max(0, (f - 1744) / 13.0))) if fly is None else float(fly)
    hb = act(st, "jay").get("head.blend")
    hb = (ease(min(1, max(0, (f - 1784) / 7.0))) if hb is None else float(hb))
    dyj = float(chan(st, "jay", "dy", 0.0) or 0.0)
    fx, fy = S18["fx"], S18["fy"]
    with cam(c, st):
        B.put(c, S["plate"])
        k = breath_k(f, 120, .006)
        c.save(); c.translate(fx, fy); c.scale(1.0 + (k - 1) * .6, k); c.translate(-fx, -fy)
        B.put(c, S["crow"]); B.put(c, S["cap"]); c.restore()
        if jd == "jay_incoming":
            if f >= 1744:
                # from beyond the right edge down to the rail beside the crow: the flying jay sprite is drawn about (540, 1400)
                x = 1250 + (S18["jx"] - 1250) * fly; y = 760 + (S18["fy"] - 760) * fly - 60 * math.sin(math.pi * fly)
                c.save(); c.translate(x - 540, y - 1400 - 40 * (1 - fly)); B.put(c, S["jay_fly%d" % ((f // 3) % 3)]); c.restore()
        elif jd == "jay_land_acorn":
            i = int(round(min(1, max(0, hb)) * (len(S18_HEAD) - 1)))
            B.put(c, S["jay_land%d" % i], dy=dyj)
        else:
            B.put(c, S["jay_double"], dy=dyj)
        flake_layers(c, f, col=(1, 1, 1), k=.35, seed=18, near=False)
        motes(c, f, (500, 150, 1080, 900), n=10, seed=18, col=(1, .95, .85))


# ---------------------------------------------------------------------- SHOT 19: the nest box under the eaves, sparrows stuffing it; the crow tiny, far
S19 = dict(box=(600, 860), bw=560, bh=700, hole=(600, 760), hr=88)
def nest_box(pl, x, y, w, h, L, rim, rd, ink=8, hole_r=50, snow=40):
    """a wooden nest box on the wall: pitched lid with snow, front board with grain, a round black hole, a perch stick at the left"""
    wood = "#a8784a"
    body = poly([(x - w / 2, y - h / 2 + 60), (x + w / 2, y - h / 2 + 60), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)])
    m = form(pl, body, wood, light=L, shade="#5a3a22", core=.15, grad=.6, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=40)
    B.wood_grain(pl, m.full(), (x - w / 2, y - h / 2 + 60, x + w / 2, y + h / 2), col="#6a4428", n=10, seed=19)
    for k in range(1, 4):      # the front's board joints
        xx = x - w / 2 + w * k / 4
        pl.stroke([(xx, y - h / 2 + 64), (xx, y + h / 2 - 4)], 3, 3, "#4a2e18", alpha=.6, clip=m.full(), taper=(0, 0))
    lid = poly([(x - w / 2 - 46, y - h / 2 + 74), (x + w / 2 + 46, y - h / 2 + 74), (x + w / 2 + 30, y - h / 2), (x - w / 2 - 30, y - h / 2)])
    form(pl, lid, "#8a5e38", light=L, shade="#4a3020", core=.2, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=22)
    sp = B.spline([(x - w / 2 - 50, y - h / 2 + 8), (x - w / 4, y - h / 2 - snow), (x + w / 4, y - h / 2 - snow * 1.1), (x + w / 2 + 50, y - h / 2 + 6),
                   (x + w / 2 + 30, y - h / 2 + 16), (x - w / 2 - 30, y - h / 2 + 18)], t=.8)
    form(pl, sp, "#eef2f8", light=L, shade="#9fb2cc", core=-.1, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .7, R=snow)
    hx, hy = S19["hole"]
    form(pl, ellipse(hx, hy, hole_r + 16, hole_r + 16), mix(wood, "#3a2414", .35), light=L, shade="#3a2414", ink=ink * .6, R=12)
    pl.flat(ellipse(hx, hy, hole_r, hole_r), "#140c0a"); pl.ink(ellipse(hx, hy, hole_r, hole_r), ink * .6)
    peg = poly([(hx - 400, hy + hole_r + 112), (hx - 60, hy + hole_r + 112), (hx - 60, hy + hole_r + 132), (hx - 400, hy + hole_r + 132)])
    form(pl, peg, "#7a5232", light=L, shade="#3a2414", ink=ink * .6, R=6)
    return m

def shrub(pl, x0, x1, top, L, rim, rd, seed=0):
    """a snowy evergreen shrub along the foot of the wall: dark lumps, each with a snow cap and a few bright leaf tips"""
    rng = np.random.default_rng(seed)
    for i in range(int((x1 - x0) / 120) + 2):
        cx = x0 + i * 120 + rng.uniform(-30, 30); cy = top + rng.uniform(40, 160); r = rng.uniform(110, 170)
        m = form(pl, ellipse(cx, cy + r * .5, r, r * .9), "#2e4a36", light=L, shade="#142218", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=7, R=r * .5)
        for _ in range(10):
            a = rng.uniform(0, 6.28); d = rng.uniform(.2, .8) * r
            pl.stroke([(cx + math.cos(a) * d, cy + r * .5 + math.sin(a) * d * .8), (cx + math.cos(a) * d + 16, cy + r * .5 + math.sin(a) * d * .8 - 10)],
                      7, 3, "#4e7a52", alpha=.7, clip=m.full())
        cap = B.spline([(cx - r * .85, cy + r * .1), (cx - r * .3, cy - r * .42), (cx + r * .35, cy - r * .4), (cx + r * .85, cy + r * .1), (cx, cy + r * .02)], t=.8)
        form(pl, cap, "#eef2f8", light=L, shade="#9fb2cc", core=-.1, rim=rim, rim_dir=rd, rim_px=5, ink=5, R=30)

def _s19_build(part="all", push=0.0, pop=False, bob=0):
    """close on the nest box under the snowy eaves: three house sparrows (A's) big enough to read: one on the lid, one on the perch
    stick pushing a white feather into the hole (push 0..1), the third's head popping out of the hole (pop). Below: a snowy shrub along
    the wall and, in the gap at the left, far down the white yard, the crow on its post, still watching."""
    L = (.35, -.55, .55); rd = (.6, -1, 0); Cm = CC(); rim = "#fff2dc"
    far = Plane(); far.ink_k = .5; mid = Plane(); mid.ink_k = .9; birds = Plane(); birds.ink_k = 1.0; pop_p = Plane(); fr = Plane()
    B.vgrad(far, [(0, "#5c84ac"), (.5, "#a9c2d6"), (1, "#e8e0d0")], 0, H)
    B.snow_field(far, 1330, L=L, far="#b2c4d6", lit="#e4ecf2", shade="#8ea8c6", seed=191, drifts=5, bottom=H + 40, sparkle=False)
    for i, px in enumerate(range(20, 600, 90)):
        B.post(far, px, 1470 + (i % 2) * 3, 24, 1580, L=L, rim=rim, rim_dir=rd, snow=5, seed=190 + i, ink=3)
    B.rail(far, 1500, -20, 620, 26, L=L, rim=rim, rim_dir=rd, snow=4, seed=192, ink=2)
    B.post(far, 260, 1440, 40, 1620, L=L, rim=rim, rim_dir=rd, snow=0, seed=193, ink=3)
    fc = Plane()
    if part in ("all", "crow"):
        crow(fc, "hunch", "puffed", 150, 10, 260, 1441, 26, L, rd, rim=rim, ink=3, rim_k=1.3, rim_px=3, head_yaw=40)
    wall = poly([(-60, 0), (W + 60, 0), (W + 60, 1330), (-60, 1300)])
    wm = form(mid, wall, "#c8b8a0", light=L, shade="#6e6474", core=-.4, grad=.5, ink=6, R=60, flat=.5)
    cm = wm.full()
    for k in range(20):
        y = 220 + k * 62
        mid.stroke([(-60, y + 8), (W + 60, y - 6)], 4, 4, "#7a6a64", alpha=.55, clip=cm, taper=(0, 0))
    B.mottle(mid, (0, 0, W, 1330), (.9, .88, .92), k=.14, cells=(6, 9), seed=19)
    # a window opening in the wall at the lower left: the yard far beyond (cut by its frame)
    gap = poly([(40, 1310), (560, 1310), (560, 1700), (40, 1700)])
    hole = rast(gap).full(); mid.rgb *= (1 - hole)[..., None]; mid.a *= (1 - hole)
    sof = poly([(-60, 0), (W + 60, 0), (W + 60, 150), (-60, 190)])
    form(mid, sof, "#e8e2d4", light=(.2, .6, .6), shade="#9a90a0", core=.1, ink=6, R=20)
    gut = B.spline([(-60, 190), (W + 60, 150), (W + 60, 110), (-60, 150)], closed=True, t=.3)
    form(mid, gut, "#4a4658", light=L, shade="#1e1c28", ink=6, R=10)
    for i in range(9):      # icicles under the gutter
        x0 = 60 + i * 120 + (i % 3) * 13; y0 = 190 - x0 * 40 / 1200; ln = 40 + (i * 37) % 70
        form(mid, poly([(x0 - 9, y0), (x0 + 9, y0), (x0 + 1, y0 + ln)]), "#dff0ff", light=L, shade="#8eb0d8", ink=3, R=4, alpha=.9)
    nest_box(mid, S19["box"][0], S19["box"][1], S19["bw"], S19["bh"], L, rim, rd, ink=9, hole_r=S19["hr"])
    shrub(fr, 520, W + 120, 1330, L, rim, rd, seed=19)
    shrub(fr, -120, 140, 1560, L, rim, rd, seed=20)
    hx, hy = S19["hole"]; bw, bh = S19["bw"], S19["bh"]
    if part in ("all", "birds"):
        by = -6 if bob else 0
        bird_at(birds, "sparrow", hx + 130, S19["box"][1] - bh / 2 - 6 + by, 56, 30, -4, L, rd, rim, ink=7, pose="perch", cond="puffed",
                head_yaw=-30, head_pitch=24, catch=1.0)
        bird_at(birds, "sparrow", hx - 300 + 70 * push, hy + S19["hr"] + 114 + by, 66, -75, 4, L, rd, rim, ink=7, pose="perch", cond="sleek",
                head_yaw=10, head_pitch=-10 + 18 * push, hold=None if pop else "feather", catch=1.0)
        if pop:
            tmp = Plane()
            bird_at(tmp, "sparrow", hx, hy + 260, 66, 0, -2, L, rd, rim, ink=7, pose="perch", cond="puffed", head_yaw=0, head_pitch=-4, catch=1.0, hold="feather")
            hm = rast(ellipse(hx, hy + 8, S19["hr"] * 1.05, S19["hr"] * 1.12)).full()
            top = np.zeros((H, W), np.float32); top[:int(hy - 10)] = 1
            keep = np.clip(hm + top * (rast(ellipse(hx, hy - 60, S19["hr"] * 1.4, S19["hr"] * 1.4)).full()), 0, 1)
            pop_p.rgb[:] = tmp.rgb * keep[..., None]; pop_p.a[:] = tmp.a * keep
    occl = np.clip(mid.a + birds.a + pop_p.a + fr.a, 0, 1)
    Lp = dict(sun=(980, 1100), glow=[(980, 1100, 520, (1, .9, .72), .35), (300, 1400, 300, (1, .95, .85), .3)],
              haze=[(1300, 1700, "#e0e8f0", .10)], bloom=(.82, .3, (1, .94, .82)), vig=.14, vig_col=(.08, .08, .14), sat=1.0,
              sat_masks=[(birds.a + pop_p.a, .35)], keep=[(birds, .45), (pop_p, .45)])
    layers = [(far, dict(blur=3.0, haze=.15, haze_col="#d0dce8")), (fc, dict(blur=.6)), (mid, {}), (fr, {}), (birds, {}), (pop_p, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, birds=birds, pop=pop_p)

S19_PUSH = [0.0, .5, 1.0]
def _s19_states():
    jobs = [(dict(), {"full": "full"}), (dict(part="none"), {"plate": "full"}), (dict(part="crow"), {"platec": "full"})]
    for i, p in enumerate(S19_PUSH):
        jobs.append((dict(part="birds", push=p), {"birds%d" % i: ("birds", None)}))
        jobs.append((dict(part="birds", push=p, bob=1), {"birdsb%d" % i: ("birds", None)}))
    jobs.append((dict(part="birds", push=1.0, pop=True), {"birds_pop": ("birds", None), "pop": ("pop", None)}))
    return bake_shot("s19", _s19_build, jobs, 74.0, deps=(_s19_states, nest_box, shrub, bird_at), v=4)

DRIFT.update({"19": (-.3, -.45)})
def shot19(c, f, st):
    S = _s19_states()
    d = cur_drawing(st, "sparrows", "stuff_pop" if f >= 1872 else "box_busy")
    push = chan(st, "sparrows", "push", None)
    push = ease(min(1, max(0, (f - 1862) / 8.0))) if push is None else float(push)
    bob = chan(st, "sparrows", "bob", None)
    bob = ((f // 6) % 2) if bob is None else int(float(bob) >= .5)
    with cam(c, st):
        B.put(c, S["platec"])
        if d == "stuff_pop":
            t = f - swap_frame(st, "sparrows", "stuff_pop", 1872)
            B.put(c, S["birds_pop"])
            s = 1.0 + .12 * math.sin(math.pi * min(1, t / 4.0)) if t < 4 else 1.0
            hx, hy = S19["hole"]; c.save(); c.translate(hx, hy + 60); c.scale(s, s); c.translate(-hx, -hy - 60); B.put(c, S["pop"]); c.restore()
        else:
            i = int(round(min(1, max(0, push)) * 2))
            B.put(c, S[("birdsb%d" if bob else "birds%d") % i])
        flake_layers(c, f, col=(1, 1, 1), k=.4, seed=19, near=False)


# ---------------------------------------------------------------------- SHOT 20: from below the crow's chin; the roost streams over
S20 = dict(fx=470, fy=1560, ppu=120, yaw=-40, pitch=-16)
def _s20_build(part="all", cyc=0, caller=False, size=1.0):
    """worm's-eye: the puffed crow from below at the lower left, unmoved, beak level to the right; a steel winter sky with bare
    twigs; the roost (A's flying crows) streams across to the upper right. part 'flock': one flying crow at (540, 960)."""
    L = (.35, -.55, .55); rd = (.5, -1, 0); Cm = CC(); rim = "#e8f0ff"
    far = Plane(); far.ink_k = .5; mid = Plane(); bird = Plane(); bird.ink_k = 1.15; fl = Plane(); fl.ink_k = .9
    if part in ("all", "none", "crow"):
        B.vgrad(far, [(0, "#2a4468"), (.45, "#6a8cae"), (.85, "#c4d0dc"), (1, "#e6dccc")], 0, H)
        for (cx, cy, w, h) in ((260, 380, 640, 80), (860, 620, 520, 70), (420, 900, 560, 60)):
            B.cloud2(far, cx, cy, w, h, (900, 1500), base="#6a7a96", lit="#f4e6d4", shade="#4a5a78", rim="#fff4e4", seed=int(cx), soft=7)
        B.bare_branches(far, (W + 40, 1700), 230, 700, 30, depth=6, col="#1a1822", seed=201, snow=1.0)
        B.bare_branches(far, (-50, 260), -20, 420, 18, depth=5, col="#1a1822", seed=202, snow=1.0)
        B.post(mid, S20["fx"] + 30, S20["fy"] - 10, 320, H + 80, L=L, rim=rim, rim_dir=rd, snow=0, seed=20, cap=True)
        mid.multiply(B.poly([(270, S20["fy"] + 40), (600, S20["fy"] + 40), (600, H + 80), (270, H + 80)]), (.6, .6, .72), alpha=.6)
    if part in ("all", "crow"):
        crow(bird, "hunch", "puffed", S20["yaw"], S20["pitch"], S20["fx"], S20["fy"], S20["ppu"], L, rd, rim=rim, ink=12, rim_k=1.1,
             head_yaw=60, head_pitch=-6, crest=.2, brow="glare", catch=1.0)
    if part == "flock":
        wing = (0.0, .55, 1.0)[cyc]
        Cm.roost_crow(pose="fly", wing=wing, beak=1.0 if caller else 0.0, seed=cyc).paint(fl, Cm.crow_cam(-90, -60, 540, 960, 40 * size, anchor=(0, 3, 0)),
                                                                                    L=L, rd=rd, ink=5, rim=rim, rim_k=1.2, rim_px=4)
    occl = np.clip(mid.a + bird.a + fl.a, 0, 1)
    Lp = dict(sun=(900, 1500), glow=[(900, 1500, 600, (1, .9, .74), .4), (900, 1500, 160, (1, .97, .85), .4)],
              rays=dict(mask=(1 - occl), k=.22, length=.45, tint=(1, .92, .78), src=(900, 1500)),
              haze=[(1200, 1700, "#e0d8cc", .10)], bloom=(.82, .3, (1, .94, .82)), vig=.16, vig_col=(.06, .07, .12), sat=.97, sat_masks=[(bird.a, .45)])
    layers = [(far, dict(blur=2.0, haze=.1, haze_col="#c8d4e0")), (mid, {}), (bird, {}), (fl, {})]
    return layers, Lp, occl, dict(far=far, mid=mid, crow=bird, flock=fl)

def _s20_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None)}), (dict(part="none"), {"plate": "full"})]
    for i in range(3):
        jobs.append((dict(part="flock", cyc=i), {"fly%d" % i: ("flock", None)}))
        jobs.append((dict(part="flock", cyc=i, caller=True, size=1.7), {"call%d" % i: ("flock", None)}))
        jobs.append((dict(part="flock", cyc=i, size=1.7), {"big%d" % i: ("flock", None)}))
    return bake_shot("s20", _s20_build, jobs, 74.0, deps=(_s20_states,), v=2)

S20_FLOCK = [(-.07 * i + (i % 3) * .03, (i * 53) % 200 - 100, .6 + .4 * ((i * 7) % 5) / 4.0) for i in range(12)]
DRIFT.update({"20": (.35, -.4)})
def shot20(c, f, st):
    S = _s20_states()
    travel = chan(st, "flock", "travel", None)
    travel = min(1.0, max(0.0, (f - 1904) / 81.0)) if travel is None else float(travel)
    cyc = chan(st, "flock", "cyc", None)
    cyc = (f // 2) % 3 if cyc is None else int(float(cyc) * 3) % 3
    called = cur_drawing(st, "flock", "caller_beak_open" if f >= 1919 else "line_streaming") == "caller_beak_open"
    dyc = float(chan(st, "crow", "dy", 0.0) or 0.0)
    with cam(c, st):
        B.put(c, S["plate"])
        # the line: from the lower left beyond the crow up across to the upper right, each bird a little behind the one before
        for i, (lag, off, sc) in enumerate(S20_FLOCK):
            u = travel * 1.9 - .35 + lag * 1.6
            if not (-.1 < u < 1.15): continue
            x = -120 + u * 1350; y = 1250 - u * 1150 + off
            k = (cyc + i) % 3
            c.save(); c.translate(x, y); c.scale(sc, sc); c.translate(-540, -960); B.put(c, S["fly%d" % k]); c.restore()
        # the caller: lower and bigger, calls down at the crow
        u = travel * 1.6 - .1
        if -.1 < u < 1.15:
            x = -100 + u * 1300; y = 980 - u * 700; k = cyc % 3
            c.save(); c.translate(x - 540, y - 960); B.put(c, S[("call%d" if called else "big%d") % k]); c.restore()
        B.put(c, S["crow"], dy=dyc)
        flake_layers(c, f, col=(1, 1, 1), k=.4, seed=20, near=False)


# ---------------------------------------------------------------------- SHOT 25: over the crow's shoulder to the window: the boy hangs the feeder
S25 = dict(win=(420, 700), ww=360, wh=420, feeder=(830, 900), head=(150, 1150), fs=360)
def _s25_build(part="all", boy=True, eyes="happy", shut=False, birds=None, peck=0):
    """the house wall in winter sun, the window open with the boy (A's, mustard jumper, no cap) leaning out to hang the feeder on
    its bracket at the right, smiling; shut: the window closed, the boy gone, the room light warm. birds: None | 'in' (k 0..1 baked
    per sprite) | 'eat' (the jay + three sparrows on the feeder, peck 0/1). The crow's head over the lower left: locked on."""
    L = (.35, -.55, .55); rd = (.6, -1, 0); Cm = CC(); rim = "#fff2dc"
    wx, wy = S25["win"]; ww, wh = S25["ww"], S25["wh"]; fx, fy = S25["feeder"]
    far = Plane(); far.ink_k = .7; room = Plane(); bp = Plane(); bp.ink_k = 1.0; fp = Plane(); brd = Plane(); bird = Plane(); bird.ink_k = 1.15
    wall = "#c8b8a0"
    if part in ("all", "plate"):
        B.vgrad(far, [(0, "#d8c8b0"), (1, "#b8a890")], 0, H)
        wm = form(far, poly([(-60, -60), (W + 60, -60), (W + 60, H + 60), (-60, H + 60)]), wall, light=L, shade="#6e6474", core=-.5, grad=.4, ink=0, R=80, flat=.5)
        cm = wm.full()
        for k in range(30):
            far.stroke([(-60, 20 + k * 66), (W + 60, 8 + k * 66)], 4, 4, "#7a6a64", alpha=.5, clip=cm, taper=(0, 0))
        B.mottle(far, (0, 0, W, H), (.9, .88, .92), k=.15, cells=(6, 9), seed=25)
        far.add(ellipse(wx, wy + 300, 420, 320), "#ffcf90", alpha=.25, blur=90)
        # the bracket for the feeder
        far.stroke([(fx + 160, fy - 300), (fx, fy - 300)], 16, 16, "#3a3440", taper=(0, 0))
        far.stroke([(fx + 160, fy - 300), (fx + 160, fy - 160), (fx + 70, fy - 300)], 11, 11, "#3a3440", taper=(0, 0))
    def room_fn(pl, clip):
        pl.add(ellipse(wx - 60, wy - 60, ww * .45, wh * .4), "#fff0c8", alpha=.5, blur=40, clip=clip)
    gm = B.window_lit(far if part in ("all", "plate") else Plane(), wx, wy, ww, wh, L=L, lit=1.0, snow=18, ink=8, room=room_fn,
                      open_=0.0 if shut else 1.0, bars=shut) if part in ("all", "plate") else rast(poly([(wx - ww / 2, wy - wh / 2), (wx + ww / 2, wy - wh / 2),
                      (wx + ww / 2, wy + wh / 2), (wx - ww / 2, wy + wh / 2)])).full()
    if boy and not shut and part in ("all", "boy"):
        tmp = Plane()
        hx, hy, r = wx - 30, wy - 70, 86
        Cm.boy(tmp, hx, hy, r, 34, -4, Cm.BSPEC(eyes=eyes, mouth="smile", brows="up", look=(.6, -.1)), L, rd, ink=10, rim=rim, jumper=True, cap=False,
               arms=[dict(sh="right", hand=(fx - 40, fy - 250), bend=.2, front=True, hr=r * .3)])
        # the boy is inside the window except his arm reaching out: keep the window opening + the arm's path out to the feeder
        reach = rast(poly([(wx, wy - 120), (fx + 20, fy - 330), (fx + 20, fy - 170), (wx + ww / 2, wy + 140)])).full()
        keep = np.clip(gm + reach, 0, 1)
        bp.rgb[:] = tmp.rgb * keep[..., None]; bp.a[:] = tmp.a * keep
    if part in ("all", "feeder", "plate", "boy"):
        B.feeder(fp, fx, fy - 120, S25["fs"], L=L, rim=rim, rim_dir=rd, ink=8, seeds=True, snow=14, hook=True)
    if birds == "eat":
        jy = fy - 120 + .23 * S25["fs"]
        bird_at(brd, "jay", fx - 125, jy, 56, 50 + 30 * peck, -6, L, rd, rim, ink=7, pose="perch", crest=.3, head_pitch=10 + 40 * peck, head_yaw=20, catch=1.0)
        for i, (dx, yaw) in enumerate(((20, -40), (110, -70), (-35, 70))):
            pk = peck if i != 1 else 1 - peck
            bird_at(brd, "sparrow", fx + dx, jy + 3, 28, yaw, -4, L, rd, rim, ink=5, pose="perch", cond="puffed", head_pitch=8 + 45 * pk, catch=1.0)
    elif birds == "fly":
        bird_at(brd, "jay", 540, 960, 56, 60, -25, L, rd, rim, ink=7, pose="fly", wing=.8, crest=.3)
    elif birds == "flys":
        bird_at(brd, "sparrow", 540, 960, 28, 60, -25, L, rd, rim, ink=5, pose="fly", wing=.8)
    if part in ("all", "crow"):
        c0 = Cm.Crow(pose="lockon", cond="puffed")
        cc = Cm.crow_cam(-118, 6, S25["head"][0], S25["head"][1], 235, anchor=tuple(c0.hc))
        cr = Cm.Crow(pose="lockon", cond="puffed", head_yaw=-14, head_roll=14, head_pitch=-6, crest=1.0, brow="glare", catch=1.0)
        cr.paint(bird, cc, L=(.5, -.5, .55), rd=(.6, -1, 0), ink=14, rim=Cm.RIM_GOLD, rim_k=1.5, rim_px=18)
        eye_light(bird, cr)
    occl = np.clip(bp.a + fp.a + brd.a + bird.a, 0, 1)
    Lp = dict(sun=(980, 120), glow=[(980, 120, 600, (1, .9, .74), .4), (wx, wy, 300, (1, .74, .4), .25 if shut else .15)],
              haze=[(0, 500, "#f0e4d0", .08)], bloom=(.82, .3, (1, .9, .78)), vig=.15, vig_col=(.08, .07, .1), sat=1.0,
              sat_masks=[(bird.a, .45), (bp.a, .4)])
    layers = [(far, {}), (bp, {}), (fp, {}), (brd, {}), (bird, {})]
    return layers, Lp, occl, dict(far=far, boy=bp, feeder=fp, birds=brd, crow=bird)

def _s25_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None), "boy": ("boy", None), "feeder": ("feeder", None)}),
            (dict(part="plate", boy=False), {"plate_open": "full"}),
            (dict(part="plate", boy=False, shut=True), {"plate_shut": "full"}),
            (dict(part="boy", eyes="closed"), {"boy_blink": ("boy", None)}),
            (dict(part="none", birds="fly"), {"jay_fly": ("birds", None)}),
            (dict(part="none", birds="flys"), {"sp_fly": ("birds", None)}),
            (dict(part="none", birds="eat", peck=0), {"eat0": ("birds", None)}),
            (dict(part="none", birds="eat", peck=1), {"eat1": ("birds", None)})]
    return bake_shot("s25", _s25_build, jobs, 86.0, deps=(_s25_states, bird_at, eye_light), v=2)

DRIFT.update({"25": (.3, -.45)})
def shot25(c, f, st):
    """the boy smiling at the open window hangs the feeder (one blink 2304); the window shuts, the boy gone (2321); the birds fly in
    (2333-2345) and peck on twos to 2360; then ALL STILL to the cut. The crow's head never moves."""
    S = _s25_states()
    bd = cur_drawing(st, "boy", "window_shut_gone" if f >= 2321 else "hang_feeder_smile")
    br = cur_drawing(st, "birds", "feeder_eating" if f >= 2333 else "none")
    fly = chan(st, "birds", "fly", None)
    fly = ease_out(min(1, max(0, (f - 2333) / 12.0))) if fly is None else float(fly)
    cyc = chan(st, "birds", "cyc", None)
    peck = ((f - 2345) // 2) % 2 if 2345 <= f < 2360 else 0
    if cyc is not None and f < 2360: peck = int(float(cyc) * 2) % 2
    blink = 2304 <= f < 2307
    a = act(st, "boy")
    if a.get("eyes.drawing"): blink = sub_drawing(st, "boy", "eyes", "open") in ("closed", "blink")
    fx, fy = S25["feeder"]
    with cam(c, st):
        if bd == "hang_feeder_smile":
            B.put(c, S["plate_open"]); B.put(c, S["boy_blink" if blink else "boy"]); B.put(c, S["feeder"])
        else:
            B.put(c, S["plate_shut"]); B.put(c, S["feeder"])
        if br == "feeder_eating":
            if fly < .999:
                for k, (sx, sy, nm) in enumerate(((1250, 300, "jay_fly"), (1200, 120, "sp_fly"), (1300, 600, "sp_fly"), (1150, 500, "sp_fly"))):
                    tx, ty = fx - 110 + k * 50, fy - 60
                    u = min(1.0, max(0.0, fly * 1.2 - k * .07))
                    x = sx + (tx - sx) * u; y = sy + (ty - sy) * u - 80 * math.sin(math.pi * u)
                    c.save(); c.translate(x - 540, y - 960); B.put(c, S[nm]); c.restore()
            else:
                B.put(c, S["eat%d" % peck])
        B.put(c, S["crow"])
        flake_layers(c, f, col=(1, 1, 1), k=.3, seed=25, near=False)


# ---------------------------------------------------------------------- 26, 28, 29: the shot functions (the builders are above)
S26_GUST = [0.0, .33, .66, 1.0]
def _s26_states():
    jobs = [(dict(), {"full": "full", "crow": ("crow", None)}), (dict(part="none"), {"plate": "full"}),
            (dict(gust=True), {"gust": ("crow", None)}), (dict(blink=True), {"blink": ("crow", None)})]
    return bake_shot("s26", _s26_build, jobs, 80.0, deps=(_s26_states, winter_side_set), v=2)

DRIFT.update({"26": (.5, -.2)})
def shot26(c, f, st):
    """quiet: a slow shallow breath, one blink; the gust parts the breast feathers (eased in and out by the blend: a cross-dissolve
    of the parted drawing over the closed one, the settle shows) and settles back"""
    S = _s26_states()
    _, t = ladder(st, "crow", "profile_thin", "profile_thin_gust", 4,
                  default_t=ease(min(1, max(0, (f - 2469) / 14.0))) if f < 2493 else 1 - ease(min(1, max(0, (f - 2493) / 20.0))))
    t = min(1.0, max(0.0, t))
    blink = 2442 <= f < 2445
    fx, fy = S26["fx"], S26["fy"]
    with cam(c, st):
        B.put(c, S["plate"])
        k = breath_k(f, 150, .004)
        c.save(); c.translate(fx, fy); c.scale(1.0, k); c.translate(-fx, -fy)
        B.put(c, S["blink" if blink else "crow"])
        if t > .002: B.put(c, S["gust"], alpha=t)
        c.restore()
        flake_layers(c, f, col=(.95, .95, 1.0), k=.5, seed=26, wind=.15 + .9 * t)

S28_TIGHT = [0.0, .25, .5, .75, 1.0]
def _s28_states():
    jobs = [(dict(), {"full": "full", "crow0": ("crow", None)}), (dict(part="none"), {"plate": "full"}),
            (dict(blink=True), {"blink": ("crow", None)})]
    for i, t in enumerate(S28_TIGHT[1:], 1):
        jobs.append((dict(tight=t), {"crow%d" % i: ("crow", None)}))
    return bake_shot("s28", _s28_build, jobs, 56.0, deps=(_s28_states,), v=2)

DRIFT.update({"28": (.45, -.25)})
def shot28(c, f, st):
    """quiet: the shiver is a drawing offset (+2 / -2 px on the shiv saw), not a camera shake; one blink 2612; on 'cold' the crow
    pulls tighter (eased 12 f): five drawings stepped by the blend"""
    S = _s28_states()
    i, t = ladder(st, "crow", "shiver_low_34R", "shiver_tight", len(S28_TIGHT),
                  default_t=ease(min(1, max(0, (f - 2638) / 12.0))))
    shv = chan(st, "crow", "shiv", None)
    if shv is None: shv = ((f - 2586) % 8) / 8.0 if f < 2638 else ((f - 2638) % 4) / 4.0
    off = 2.0 if float(shv) < .5 else -2.0
    blink = 2612 <= f < 2615
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["blink"] if (blink and i == 0) else S["crow%d" % i], dx=off)
        flake_layers(c, f, col=(.86, .9, 1.0), k=1.0, seed=28, wind=.2)

S29_TILT = [i / 7.0 for i in range(8)]
def _s29_states():
    jobs = [(dict(tilt=0.0), {"full": "full", "c0": ("crow", None)}), (dict(part="none"), {"plate": "full"})]
    for i, t in enumerate(S29_TILT[1:], 1):
        jobs.append((dict(tilt=t), {"c%d" % i: ("crow", None)}))
    return bake_shot("s29", _s29_build, jobs, 56.0, deps=(_s29_states,), v=2)

DRIFT.update({"29": (.4, -.3)})
def shot29(c, f, st):
    """sincere: the L5 tilt eases in by the blend over 20 f (eight drawings, a cross-dissolve between neighbours: no cut at .5); the
    1 px tremble on twos from 2735; no blink"""
    S = _s29_states()
    _, t = ladder(st, "crow", "eye_ecu_frost", "eye_ecu_lockon_frost", 2, default_t=ease(min(1, max(0, (f - 2725) / 20.0))))
    t = min(1.0, max(0.0, t)); n = len(S29_TILT) - 1
    u = t * n; i0 = int(math.floor(u)); i1 = min(n, i0 + 1); w = u - i0
    tr = chan(st, "crow", "tremble", None)
    if tr is None: tr = ((f - 2735) % 4) / 4.0 if f >= 2735 else None
    dx = 0.0 if tr is None else (1.0 if float(tr) < .5 else -1.0)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["c%d" % i0], dx=dx)
        if w > .002 and i1 != i0: B.put(c, S["c%d" % i1], dx=dx, alpha=w)
        flake_layers(c, f, col=(.86, .9, 1.0), k=.6, seed=29, near=True)


# ====================================================================== shots
import placeholder
SHOTS = dict(placeholder.shots_for("B"))   # replaced shot by shot below
SHOTS.update({"13": shot13, "14": shot14, "15": shot15, "16": shot16, "17": shot17, "18": shot18, "19": shot19, "20": shot20, "21": shot21,
              "22": shot22, "23": shot23, "24": shot24, "25": shot25, "26": shot26, "27": shot27, "28": shot28, "29": shot29, "30": shot30})


# ====================================================================== preview
if __name__ == "__main__":
    if sys.argv[1] == "still":
        sid = sys.argv[2]; lfs = [int(x) for x in sys.argv[3:]] or [0]
        sh = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
        shot = [s for s in sh["shots"] if str(s["id"]) == sid][0]
        os.makedirs(os.path.join(ROOT, "work", "B"), exist_ok=True)
        for lf in lfs:
            f = shot["f0"] + lf
            st = dict(id=shot["id"], lf=lf, f0=shot["f0"], f1=shot["f1"], shot=shot, beats=False, end_card=False,
                      camera=dict(scale=1.0, cx=540, cy=960, rot=0), shake=(0, 0), actors={}, overlays={})
            sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
            SHOTS[sid](c, f, st)
            sf.makeImageSnapshot().save(os.path.join(ROOT, "work", "B", "s%s_%03d.png" % (sid, lf)), skia.kPNG)
            print("saved", lf)
