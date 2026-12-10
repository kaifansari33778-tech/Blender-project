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
R3_DRIFT = {15: 0, 40: 40, 70: 150}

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
        bird.rgb[:] = bird.rgb  # (keep)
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
    return bake_shot("r3_%d" % cap, _r3_build, jobs, R3_MED, deps=(_r3_states,), v=1)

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

def shot22(c, f, st): _r3_shot(c, f, st, 15)
def shot23(c, f, st): _r3_shot(c, f, st, 40)

DRIFT.update({"24": (.0, -.5)})
def shot24(c, f, st):
    """the tall cap totters (a 2 f rock every 12 f) until the snap on 'waiting'; the lock-on is a new drawing (2 f), the cap is
    knocked off and falls to screen left; the hard white backlight eases up over 16 f after the snap."""
    S = _r3_states(70); lf = f - st["f0"]
    f_snap = swap_frame(st, "crow", "rule3_lockon_epic", beat_frame(st, 0, 2236))
    on = swapped(st, "crow", f, f_snap)
    fx, fy = R3["fx"], R3["fy"]
    with cam(c, st):
        if not on:
            B.put(c, S["plate"])
            k = breath_k(f)
            c.save(); c.translate(fx, fy); c.scale(1.0 + (k - 1) * .6, k); c.translate(-fx, -fy)
            B.put(c, S["crow"])
            B.put(c, S["cap_l"] if (lf % 12) in (6, 7) else S["cap"])
            c.restore()
            B.put(c, S["front"])
        else:
            t = f - f_snap
            u = ease(min(1.0, t / 16.0))
            B.put(c, S["plate"]); B.put(c, S["lock0"])
            if u > 0: B.put(c, S["epic"], alpha=u)
            B.put(c, S["front"])
            if t < 26:      # the cap knocked off: thrown up-left, then falls out of frame with a turn
                g = t / 26.0
                c.save(); c.translate(-380 * g, -120 * g + 900 * g * g); B.put_rot(c, S["cap"], -120 * g, fx - 40, fy - 600); c.restore()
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
def _s16_build(lockon=False, part="all", crown_leaf=True, leafsheet=False):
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
        cr = crow(bird, "hunch" if not lockon else "lockon", "hunched", S16["yaw"], S16["pitch"], S16["fx"], S16["fy"], S16["ppu"], L, rd, rim=rim, ink=11, rim_k=.8, **kw)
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
            leaf_sheet_jobs({})]
    return bake_shot("s16", _s16_build, jobs, S16_MED, deps=(_s16_states, autumn_side_set, leaves_on_crow, leaf_sheet_jobs), v=1)

DRIFT.update({"16": (.5, -.15)})
def shot16(c, f, st):
    S = _s16_states(); lf = f - st["f0"]
    f_lk = swap_frame(st, "crow", "profile_lockon_leaves", beat_frame(st, 0, 1553))
    on = swapped(st, "crow", f, f_lk)
    with cam(c, st):
        B.put(c, S["plate"])
        leaf_fall(c, f, S, n=8, seed=161, scale=.6, speed=(1.4, 2.2), alpha=.85)
        if not on:
            k = breath_k(f, 140, .005); fx, fy = S16["fx"], S16["fy"]
            c.save(); c.translate(fx, fy); c.scale(1.0, k); c.translate(-fx, -fy)
            B.put(c, S["crow"]); B.put(c, S["leaf"]); c.restore()
        else:
            B.put(c, S["lock"])
            t = f - f_lk
            if t < 26:        # the crown leaf slides off the back of the head (eased 12 f) then drops away turning
                g = ease(min(1.0, t / 12.0)); dropy = max(0, t - 10) ** 2 * .9
                c.save(); c.translate(-150 * g - max(0, t - 10) * 6, 40 * g + dropy)
                B.put_rot(c, S["leaf"], -60 * g - max(0, t - 10) * 9, S16["fx"] + 60, S16["fy"] - 470); c.restore()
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
def _s26_build(gust=False, part="all"):
    """26: grey dawn, the crow THIN in left profile close on its post: the neck thin under the puff, the beak too big, a dull silver
    rim, frost on the back feather tips. gust: the breast feathers part and the narrower dark body shows underneath."""
    L = (-.3, -.45, .7); rd = (-1, -.4, 0); rim = B.PAL()["crow_rim_silver"]
    far = Plane(); far.ink_k = .55; mid = Plane(); bird = Plane(); bird.ink_k = 1.15
    winter_side_set(far, L, rim, rd, tod="dawn", seed=26, hz=990, house_x=700)
    B.weeds(mid, (-20, 1480, W + 20, 1950), n=26, seed=26, col="#5a4e40")
    B.post(mid, S26["fx"] - 10, S26["fy"] + 5, 160, 2000, L=L, rim=rim, rim_dir=rd, snow=24, seed=26, frost=.6)
    if part == "all":
        cr = crow(bird, "perch", "thin", S26["yaw"], S26["pitch"], S26["fx"], S26["fy"], S26["ppu"], L, rd, rim=rim, ink=11, rim_k=.7,
                  head_yaw=0, head_pitch=6, crest=0.0, brow="soft", eyes="half", catch=.4, frost=.35)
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
S28 = dict(fx=560, fy=1090, ppu=118, yaw=-38, pitch=-30)
def _s28_build(tight=False, part="all"):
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
        k = .92 if tight else 1.0
        cr = crow(bird, "hunch", "frost_thin", S28["yaw"], S28["pitch"], S28["fx"], S28["fy"], S28["ppu"] * k, L, rd, rim=rim, ink=11, rim_k=1.1,
                  head_yaw=-30 if not tight else -26, head_pitch=14 if tight else 8, crest=0.0, brow="soft", eyes="half", catch=.35, frost=1.0)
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
    for i in range(9):
        r_ = np.random.default_rng(290 + i)
        far.add(ellipse(r_.uniform(0, W), r_.uniform(1100, 1900), r_.uniform(30, 70), r_.uniform(30, 70)), "#ffc080" if i % 3 == 0 else "#a8bce0",
                alpha=r_.uniform(.15, .35), blur=10)
    if part == "all":
        Cm = CC()
        c0 = Cm.Crow(pose="perch", cond="frost_thin")
        hc = tuple(c0.hc)
        cam = Cm.crow_cam(-90, 0, 520, 760, 470, anchor=hc)
        # place so the EYE (not the head centre) lands at (520, 760): paint once to find it, then shift the camera
        cr = Cm.Crow(pose="perch", cond="frost_thin", head_yaw=-6 * tilt, head_roll=-32 * tilt, head_pitch=-4 * tilt, crest=0.0, brow="soft",
                     eyes="open", catch=.25, frost=1.0)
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


# ====================================================================== shots
import placeholder
SHOTS = dict(placeholder.shots_for("B"))   # replaced shot by shot below
SHOTS.update({"16": shot16, "22": shot22, "23": shot23, "24": shot24})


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
