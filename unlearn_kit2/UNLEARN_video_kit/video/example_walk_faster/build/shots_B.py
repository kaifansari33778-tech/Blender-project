"""shots_B.py - Artist B: walk_faster shots 1-7 (the golden-hour hook), 33-36 (the freeze, the telestrator, the head-turn,
the waltz on A's Hallway) and 38-43 (the sunset payoff and the last-light outro).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B, walk_cast), finished with the light pass and
the shot's FIXED grade (measured on its first job), and kept in build/cache_B/. Per frame a shot only places kept images
inside the camera (scenelib.camera, plus a slow drift so no hold is dead) and draws live dust / overlays.
Drawings are read from the beats: drawing -> drawing_b at blend >= .5 (cur_drawing), with the shot list's beat frames as the
fallback while the beats file does not name the drawing (genius lesson: reading only `drawing` drops every swap).

Preview:  python build/shots_B.py still <shot> [<local frame> ...]   -> work/B/s<shot>_<lf>.png (no caption, no grade)
"""
import sys, os, math, json, re
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, ease, ease_out, ease_in, lerp, C3

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)


def G():
    import walk_cast
    return walk_cast


# ====================================================================== shared per-frame helpers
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
DRIFT = {"1": (-.4, -.35), "2": (.55, -.1), "3": (.3, .4), "4": (-.35, -.4), "5": (.4, .35), "6": (0, -.55), "7": (.45, -.3),
         "33": (-.5, .1), "34": (.35, .4), "35": (.5, -.25), "36": (-.3, -.45), "38": (.45, .25), "39": (-.5, -.15), "40": (.25, -.5),
         "41": (-.45, -.3), "42": (.5, .2), "43": (-.4, -.35)}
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
        G().source_tag(c, text, p)
    except AttributeError:
        pass

def breath(f, period=90, amp=3.0):
    return amp * math.sin(2 * math.pi * f / period)



# ---------------------------------------------------------------------- the beats (Choreographer): drawings, blends, channels
def BT(st): return bool((st or {}).get("beats"))

def bdraw(st, actor, part=None):
    """the drawing the beats show now (drawing -> drawing_b at blend .5), for the actor or one of its parts; None without beats"""
    if not BT(st): return None
    a = act(st, actor)
    if part: return sub_drawing(st, actor, part, None)
    return cur_drawing(st, actor, None)

def bprog(st, actor, target, part=None, order=()):
    """0..1 progress of the move into `target`: the beats' blend while drawing_b is target, 1 once it is on target or a later
    drawing (order), 0 before; None without beats"""
    if not BT(st): return None
    a = act(st, actor); pre = (part + ".") if part else ""
    d, db, b = a.get(pre + "drawing"), a.get(pre + "drawing_b"), a.get(pre + "blend")
    if db == target and d != target: return float(min(1.0, max(0.0, b or 0.0)))
    if d == target: return 1.0
    if d in order and target in order and order.index(d) > order.index(target): return 1.0
    return 0.0

def bnum(st, actor, name, default):
    """a numeric channel from the beats (roll, frozen, sweep, c1, soft, phase ...), else default"""
    if not BT(st): return default
    v = act(st, actor).get(name)
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else default

def bdy(st, actor, own):
    """the beats' dy (their step bob / breathing loops) when the beats run this shot, else my own clock"""
    if not BT(st) or actor not in (st.get("actors") or {}): return own
    return float(act(st, actor).get("dy") or 0.0)

def bidx(st, actor, names, fallback):
    """index of the beats' current cycle drawing in names, else the fallback index"""
    d = bdraw(st, actor)
    return names.index(d) if d in names else fallback

# ====================================================================== SHOT 19: the apartment block from the alley, one window still lit
S19_MOON = (300, 236)


# ====================================================================== B's own helpers
SP = lambda **kw: G().SP(**kw)
FL = (-.3, -.5, .78)                 # the warm front fill (A's FRONT_L)

def state_of(st, actor, f, seq):
    """the drawing on screen: the beats' (drawing -> drawing_b at blend .5) when it names one of this shot's drawings,
    else the shot list's own swap frames. seq: [(global frame, name), ...] in order."""
    known = {n for _, n in seq}
    d = cur_drawing(st, actor)
    if d in known: return d
    name = seq[0][1]
    for fr, n in seq:
        if f >= fr: name = n
    return name

def blink_on(lf, starts, dur=3):
    return any(t <= lf < t + dur for t in starts)

def plane_of(fn):
    p = Plane(); p.ink_k = 1.15; fn(p); return p

def ground_px(cam, px, py, y=0.0):
    """the world point on the plane y under screen pixel (px, py)"""
    d = cam.ray(px, py); t = (y - cam.e[1]) / d[1]; return cam.e + d * t

def long_shadow(p, x, y, w, length, ang=90.0, alpha=.55, col=(.42, .38, .58)):
    """a figure's long low-sun shadow on the paving, from its feet toward the lens"""
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    pts = [(x + nx * w * .5, y + ny * w * .5), (x + dx * length + nx * w * .8, y + dy * length + ny * w * .8),
           (x + dx * length * 1.05, y + dy * length * 1.05), (x + dx * length - nx * w * .8, y + dy * length - ny * w * .8), (x - nx * w * .5, y - ny * w * .5)]
    p.multiply(spline(pts, t=.6), col, alpha=alpha, blur=max(6, w * .08))

def run_legs(p, hx, hy, r, run, L, rd, rim="#ffd8a0", ink=11, shorts="#22232a", shoe="#e8eef0", sole="#2a9a98"):
    """chibi running legs under a chest-up torso ending at the hips (hy + 4.2 r): shorts, bare legs, sneakers.
    run = phase in cycles (continuous float)"""
    hip = hy + r * 4.0; th = 2 * math.pi * run
    legs = []
    for sg in (-1, 1):
        w = (1 + sg * math.cos(th)) / 2                    # 1 = this knee is up in front, 0 = this foot is pushing off behind
        legs.append((w, sg))
    for w, sg in sorted(legs):
        top = (hx + sg * r * .5, hip + r * .3)
        knee = (hx + sg * r * .55 + r * lerp(-.1, .25, w), hip + r * lerp(1.4, 1.0, w))
        foot = (hx + sg * r * .5 + r * lerp(-.35, .1, w), hip + r * lerp(2.45, 1.6, w))
        lg = D.taper_poly([top, knee, foot], r * .55, r * .42, taper=(0, 0))
        form(p, lg, G().SKIN, light=L, shade=G().SKIN_SH, core=.15, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .2)
        sh = spline([(foot[0] - r * .32, foot[1] - r * .12), (foot[0] + r * .34, foot[1] - r * .16), (foot[0] + r * .42, foot[1] + r * .2), (foot[0] - r * .36, foot[1] + r * .22)], t=.6)
        form(p, sh, shoe, light=L, shade="#8a9aa8", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .12)
        p.stroke([(foot[0] - r * .34, foot[1] + r * .16), (foot[0] + r * .4, foot[1] + r * .14)], r * .1, r * .1, sole, taper=(0, 0))
    form(p, spline([(hx - r * 1.05, hip - r * .3), (hx + r * 1.05, hip - r * .3), (hx + r * 1.06, hip + r * .72), (hx + r * .08, hip + r * .72),
                    (hx, hip + r * .5), (hx - r * .08, hip + r * .72), (hx - r * 1.06, hip + r * .72)], t=.3),
         shorts, light=L, shade="#0a0a10", core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .4)
    return hip

@contextlib.contextmanager
def without(*names):
    """draw a shared-cast person without one of its parts ('trousers', 'backpack'): that part is drawn on its own plane, on its own clock"""
    Gm = G(); old = {n: getattr(Gm, n) for n in names}
    for n in names: setattr(Gm, n, lambda *a, **k: None)
    try: yield
    finally:
        for n, v in old.items(): setattr(Gm, n, v)

def shoulder(look, side, hx, hy, r, yaw):
    """the shared cast's own shoulder anchors (walk_cast.person), for an arm drawn on its own plane"""
    lk = G().LOOKS[look] if isinstance(look, str) else look
    a = math.radians(yaw); cb, s_ = math.cos(a), math.sin(a); ww = lk.get("w", 1.16) * (1.08 if lk.get("top") == "puffer" else 1.0)
    if side == "far": return (hx - math.copysign(r * 1.05 * ww, s_ if abs(s_) > .02 else 1) * max(.35, abs(cb)) - s_ * r * .35, hy + r * 1.35)
    sg = -1 if side == "left" else 1
    return (hx + sg * r * 1.12 * ww * max(.4, abs(cb)) - s_ * r * .2, hy + r * 1.35)

_KEPT_PLANE = {}
def once(key, draw):
    """a plane that is the same in many bake jobs (the standing body under 32 arm joins): drawn once per process"""
    if key not in _KEPT_PLANE:
        if len(_KEPT_PLANE) > 1: _KEPT_PLANE.clear()
        _KEPT_PLANE[key] = draw()
    return _KEPT_PLANE[key].copy()

def key_pop(out, names, sat=1.5, veil=.06, gain=1.06):
    """the street's warm back light veils the planner's navy to grey: take the veil off the darks of his sprites and push the colour
    back (clear navy, rust lining, orange shoes). Light pixels (his white face and hands) keep their colour. names: sprite-name starts"""
    for n, v in list(out.items()):
        if not re.match(r"(%s)(\d|_|$)" % "|".join(names), n) or not isinstance(v, tuple): continue
        a = v[0].copy(); f = a[..., :3].astype(np.float32) / 255
        f = np.clip(f - veil * np.array([1, .8, .45], np.float32) * (1 - f.max(axis=2, keepdims=True)), 0, 1)
        l = D.lum(f)[..., None]; k = 1 + (sat - 1) * np.clip((.85 - l) / .3, 0, 1); g = gain
        # his near-black hair and the ink are dark and faintly warm: more saturation turned them light brown. They go darker and neutral instead
        mx = f.max(axis=2, keepdims=True); wm = f[..., :1] - f[..., 2:3]; cs = (mx - f.min(axis=2, keepdims=True)) / (mx + 1e-3)
        org = np.clip((cs - .6) / .12, 0, 1) * np.clip((mx - .34) / .12, 0, 1)                    # rust lining and orange shoes keep the boost
        hair = np.clip(wm / .03, 0, 1) * np.clip((.5 - l) / .16, 0, 1) * (1 - org)
        k = k + (.5 - k) * hair; g = gain + (.66 - gain) * hair
        a[..., :3] = D.to8(np.clip((l + (f - l) * k) * g, 0, 1)); out[n] = (a, v[1])
    return out

NW = 32                                                    # the planner's walk: 32 drawn phases, one per frame, two steps
def walk_limbs(p, hx, hy, r, yaw, phase, foot_y, sun, rim="#ffd8a0", width=11, k=.7):
    """the planner's two walking legs on their own plane behind the body (phase in cycles, continuous)"""
    Gm = G(); lk = Gm.LOOKS["planner"]; rd = B.rim_dir_to(sun, hx, hy)
    Gm.trousers(p, lk, hx, hy, r, yaw, FL, rd, 13, rim, hy + r * Gm.HEM["bomber"], foot_y, lk["w"], stride=phase, foot=True)
    B.backrim(p, sun, hx, hy, col=rim, width=width, k=k)

def walk_arm(p, jp, hx, hy, r, yaw, phase, sun, rim="#ffd8a0"):
    """his free far arm swinging behind the body (plane p) and the shoulder join painted over the jacket (plane jp): the shared cast's
    own two steps for an arm behind the torso, on planes of their own"""
    Gm = G(); lk = Gm.LOOKS["planner"]; rd = B.rim_dir_to(sun, hx, hy); c_ = math.cos(2 * math.pi * phase)
    tor = Gm.body_mask("planner", hx, hy, r, yaw); S = shoulder("planner", "far", hx, hy, r, yaw); hr = r * .32; bend = -.13 - .05 * c_
    h = (hx + r * (1.5 + .06 * c_), hy + r * (3.35 - .28 * c_))
    if p is not None: Gm.sleeve(p, S, h, lk, FL, rd, hr, ink=13, bend=bend, rim=rim, torso=tor, behind=True)
    if jp is not None:
        sp, kk, _ = Gm.sleeve_line(S, h, hr, bend, hr * 1.2, tor)
        Gm.sleeve_tube(jp, [(x, y) for x, y, _, _ in sp[:kk]], hr * 1.2, lk, FL, rd, 13, rim, torso=tor, patch=True)

# ====================================================================== SHOT 1 / 43: low front three-quarter down the pavement
CAM1 = dict(eye=(2.4, .85, 0.0), target=(1.7, 2.3, 40.0), f=1150.0, cx=540, cy=1060)
SUN1 = (395, 800)
def _cam1():
    return B.Cam(CAM1["eye"], CAM1["target"], f=CAM1["f"], cx=CAM1["cx"], cy=CAM1["cy"])

P1 = dict(hx=690, hy=585, r=168)            # the planner's head in 1 and 43 (the rhyme)

def planner_walk_low(p, hx, hy, r, sun=SUN1, glance=0.0, sip=0.0, smile=False, blink=False):
    """the planner's body, three-quarter front-left, cup up in the near ball hand (legs and free arm: walk_limbs);
    glance 0..1 turns the head back over his shoulder (screen right), sip 0..1 lifts the cup: both continuous"""
    Gm = G(); rd = B.rim_dir_to(sun, hx, hy)
    cupf = lambda q, h: Gm.cup(q, h[0], h[1] - 12, r * 1.05, FL, rd, tilt=lerp(8, -28, sip))
    arms = [dict(sh="near", hand=(hx - r * .95, hy + r * lerp(2.05, 1.25, sip)), bend=lerp(.35, .55, sip), hr=r * .32, hold_under=cupf, before_head=sip < .5)]
    spec = SP(mouth="smirk" if smile else ("flat" if sip < .7 else "o"), lid=lerp(.32, .55, sip), look=(-.7 + 1.6 * min(1, glance * 1.5), -.1),
              eyes="closed" if blink else "open")
    with without("trousers"):
        Gm.person(p, "planner", hx, hy, r, -30, -16, spec, FL, rd, ink=13, rim="#ffd8a0", bottom=8.9, arms=arms, head_yaw=-30 + 85 * glance)
    B.backrim(p, sun, hx, hy)

def tw(a, b, x):
    """eased 0..1 between frames a and b"""
    return ease((x - a) / (b - a))

def beagle_at(cam, px, py, width):
    pos = ground_px(cam, px, py)
    dep = cam.depth(pos + v3(0, .3, 0))
    scale = width * dep / (cam.f * .85)
    return pos, scale

def plate_lamps(camr, tod, lamps=None, **kw):
    """the street with its lamp posts where they clear every head. lamps None: the near post left out (it grew out of a head), the rest as they stand"""
    z0 = B.LAMPS_Z; B.LAMPS_Z = list(z0[1:]) if lamps is None else list(lamps)
    try: return B.street_plate(camr, tod, **kw)
    finally: B.LAMPS_Z = z0

J1 = (378, 650, 90)                                        # the jogger in shot 1
DOG1 = (165, 1250, 230, 196)                               # the beagle: paws x, y, width, heading
LAMP1 = dict(gold=22.0, last=9.5)                          # the near lamp post's distance in 1 and 43
FOOT1 = 1838                                               # the planner's soles
FW43 = (205, 815, 63)                                      # his soles at y 1237, on the pavement: the horizon is y 1102, feet above it float

def _s1_build(on=("plate", "planner", "limbs", "arm", "join", "jogger", "beagle", "follower"), walk=0.0, run=0.0, trot=0.0, tod="gold", glance=0.0, sip=0.0,
              smile=False, blink=False):
    camr = _cam1(); sun = SUN1
    z0 = B.LAMPS_Z; B.LAMPS_Z = [LAMP1[tod]] + list(z0[1:])       # the near lamp stands in a gap, never behind the runner's legs
    try: bg, info = B.street_plate(camr, tod, sun_at=sun, skip=("bollards",))
    finally: B.LAMPS_Z = z0
    long_shadow(bg, 700, 1850, 420, 300, ang=90, alpha=.5)
    planes = {}
    layers = [(bg, {"blur": 1.2})]
    if tod == "gold":
        # the jogger: behind-left, running hard, chest-up with chibi legs; his beagle on the lead at lower left
        long_shadow(bg, 378, 1268, 170, 520, ang=97, alpha=.45)
        long_shadow(bg, 160, 1250, 150, 380, ang=99, alpha=.4)
        jp = Plane(); jp.ink_k = 1.0
        jx, jy, jr = J1
        rdj = B.rim_dir_to(sun, jx, jy)
        G().contact(bg, jx, 1268, 110, 20, alpha=.6); G().contact(bg, 165, 1250, 95, 16, alpha=.55)
        if "jogger" in on:
            run_legs(jp, jx, jy, jr, run, FL, rdj)
            B.jogger(jp, jx, jy, jr, 26, -10, SP(mouth="o", eyes="squint", brows="raised"), FL, rdj, run=run, bottom=4.3, ink=11)
            B.backrim(jp, sun, jx, jy, width=8)
        dp = Plane()
        if "beagle" in on:
            pos, sc = beagle_at(camr, *DOG1[:3])
            B.beagle(dp, camr, pos, DOG1[3], dict(phase=trot, stride=.12, mouth=1, tail=trot, ear_lift=.15), scale=sc,
                     L=(-.2, -.5, .8), rim_dir=(rdj[0], rdj[1], 0))
        layers += [(jp, {}), (dp, {})]; planes.update(jogger=jp, beagle=dp)
    else:
        # last light: far behind, where the jogger was, the follower jogs with a hand up; ten cyan footprints between them
        fp = Plane(); fp.ink_k = .9
        fx, fy, fr = FW43
        G().contact(bg, fx, fy + fr * 6.72, 92, 17, alpha=.75)
        long_shadow(bg, fx, fy + fr * 6.7, 100, 300, ang=96, alpha=.45)
        if "follower" in on:
            rdf = B.rim_dir_to(sun, fx, fy)
            c_ = math.cos(2 * math.pi * run)           # puffer with its hem, jeans and shoes as in 42; one arm waves, the other swings
            arms = [dict(sh="right", hand=(fx + fr * 1.75, fy - fr * .35), bend=-.2, hr=fr * .32), dict(sh="left", hand=(fx - fr * (1.55 + .06 * c_), fy + fr * (3.3 - .25 * c_)), bend=.12, hr=fr * .32)]
            G().person(fp, "follower", fx, fy, fr, 18, -8, SP(mouth="open", brows="raised", eyes="wide"), FL, rdf, ink=9,
                       rim="#ffd8a0", bottom=6.0, arms=arms, stride=run, foot_y=fy + fr * 6.7)
            B.backrim(fp, sun, fx, fy, width=6)
        layers.append((fp, {})); planes["follower"] = fp
    lp = Plane(); lp.ink_k = 1.2; pp = Plane(); pp.ink_k = 1.2
    hx, hy, r = P1["hx"], P1["hy"], P1["r"]
    if "limbs" in on: walk_limbs(lp, hx, hy, r, -30, walk, FOOT1, sun)
    if "planner" in on:
        def body():
            planner_walk_low(pp, hx, hy, r, sun, glance=glance, sip=sip, smile=smile, blink=blink); return pp
        pp = once(("s1", tod, glance, sip, smile, blink), body)
    am, jn = Plane(), Plane(); am.ink_k = jn.ink_k = 1.2
    if "arm" in on: walk_arm(am, None, hx, hy, r, -30, walk, sun)
    if "join" in on: walk_arm(None, jn, hx, hy, r, -30, walk, sun)
    layers += [(am, {}), (lp, {}), (pp, {}), (jn, {})]; planes.update(limbs=lp, planner=pp, arm=am, join=jn)
    occl = np.clip(sum(q.a for q, _ in layers[1:]), 0, 1)
    Lp = B.street_light(info, tod, sun=sun)
    return layers, Lp, occl, planes

S1_MED = 56.0
NR, ND, NG, NS = 20, 8, 10, 14                             # drawn phases: run cycle, dog trot, the glance, the return + sip
def _s1_states(tod="gold"):
    def make():
        if tod == "gold":
            jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}),
                    (dict(on=("plate", "planner")), {"pl": ("planner", None)}), (dict(on=("plate", "planner"), blink=True), {"pl_b": ("planner", None)})]
            for i in range(NW):                            # legs and jogger never overlap on screen: one job cuts both
                kw = dict(on=("plate", "limbs", "arm") + (("jogger",) if i < NR else ()), walk=i / NW, run=i / NR)
                ex = {"lb%d" % i: ("limbs", None), "am%d" % i: ("arm", None)}
                if i < NR: ex["jg%d" % i] = ("jogger", None)
                jobs.append((kw, ex)); jobs.append((dict(on=("plate", "planner", "join"), walk=i / NW), {"jn%d" % i: ("join", None)}))
            for i in range(ND): jobs.append((dict(on=("plate", "beagle"), trot=i / ND), {"dg%d" % i: ("beagle", None)}))
        else:
            jobs = [(dict(tod="last"), {"key": "full"}), (dict(on=("plate",), tod="last"), {"plate": "full"}),
                    (dict(on=("plate", "planner"), tod="last"), {"pl": ("planner", None)}), (dict(on=("plate", "planner"), blink=True, tod="last"), {"pl_b": ("planner", None)})]
            for i in range(NW):
                kw = dict(on=("plate", "limbs", "arm") + (("follower",) if i < 24 else ()), walk=i / NW, run=i / 24, tod="last")
                ex = {"lb%d" % i: ("limbs", None), "am%d" % i: ("arm", None)}
                if i < 24: ex["fw%d" % i] = ("follower", None)
                jobs.append((kw, ex)); jobs.append((dict(on=("plate", "planner", "join"), walk=i / NW, tod="last"), {"jn%d" % i: ("join", None)}))
            for i in range(1, NG + 1): jobs.append((dict(on=("plate", "planner"), glance=ease(i / NG), tod="last"), {"gl%d" % i: ("planner", None)}))
            for i in range(1, NS + 1):
                e = ease(i / NS); jobs.append((dict(on=("plate", "planner"), glance=1 - e, sip=e, smile=e > .5, tod="last"), {"sp%d" % i: ("planner", None)}))
        return key_pop(B.bake(_s1_build, jobs, median=S1_MED, warm=.5), ('pl', 'am', 'jn', 'lb', 'gl', 'sp'))
    return B.kept("s1_" + tod, make, deps=(key_pop, _s1_build, planner_walk_low, walk_limbs, walk_arm, shoulder, run_legs, long_shadow, beagle_at, _s1_states), v=2)

def step_bob(lf, amp=5.0, cycle=NW):
    """the body's smooth rise and fall, two per walk cycle, lowest when the feet are furthest apart (walk phase 0 and .5)"""
    return amp * math.cos(4 * math.pi * lf / cycle)

def shot1(c, f, st):
    S = _s1_states("gold"); lf = f - st["f0"]; camr = _cam1()
    by = step_bob(lf); jyy = 5 * math.cos(4 * math.pi * lf / NR); dyy = 1.5 * math.sin(2 * math.pi * lf / 8)
    pos, sc = beagle_at(camr, *DOG1[:3]); ring = B.dog_ring(camr, pos, DOG1[3], sc); hl, _ = B.jog_hands(*J1, lf / NR)
    with cam(c, st):
        B.put(c, S["plate"])
        B.lead(c, (ring[0], ring[1] + dyy), (hl[0], hl[1] + jyy), sag=40, w=5)
        B.put(c, S["jg%d" % (lf % NR)], dy=jyy)
        B.put(c, S["dg%d" % ((lf // 2) % ND)], dy=dyy)
        B.put(c, S["am%d" % (lf % NW)], dy=by); B.put(c, S["lb%d" % (lf % NW)], dy=by * .35)
        B.put(c, S["pl_b" if blink_on(lf, (30,)) else "pl"], dy=by); B.put(c, S["jn%d" % (lf % NW)], dy=by)
        motes(c, f, (120, 300, 760, 1200), n=16, seed=1, src=SUN1)

# ====================================================================== SHOT 2: eye-level close from the kerb, the jogger's double-take
def _cam2():
    return B.Cam((4.6, 1.45, 3.0), (-1.0, 1.6, 30.0), f=1300.0, cx=540, cy=900)
SUN2 = (330, 520)

J2 = (237, 600, 84)
DOG2 = (400, 1240, 250, 150)
P2 = (728, 650, 160)
@contextlib.contextmanager
def elbow_at(hand, el):
    """draw the arm that ends at `hand` through a given elbow. The shared sleeve puts the elbow at right angles to the line shoulder-hand, so with
    the hand up at the mouth the arm folds into the chest"""
    Gm = G(); old = Gm.sleeve_line
    def line(sh_pt, hd, hr, bend, w, torso):
        sp, kk, e0 = old(sh_pt, hd, hr, bend, w, torso)
        if math.hypot(hd[0] - hand[0], hd[1] - hand[1]) > 1: return sp, kk, e0
        root = (sp[0][0], sp[0][1]); m1 = (lerp(root[0], el[0], .6), lerp(root[1], el[1], .6)); m2 = (lerp(el[0], hd[0], .4), lerp(el[1], hd[1], .4))
        sp = D.sample_spline([root, m1, tuple(el), m2, tuple(hd)], 90); kk = max(3, int(len(sp) * .84))
        while kk < len(sp) - 1 and math.hypot(sp[kk - 1][0] - hd[0], sp[kk - 1][1] - hd[1]) > hr * .62: kk += 1
        return sp, kk, np.array(el, float)
    Gm.sleeve_line = line
    try: yield
    finally: Gm.sleeve_line = old
# the double-take's head: (frames from its start, head yaw, pitch); look at him, away, SNAP back, then down at his legs
TAKE2 = [(0, 40, -2), (8, 40, -2), (14, -35, -2), (17, -35, -2), (23, 58, -2), (48, 58, -2), (58, 34, 22)]
def take2(i):
    for (a, ya, pa), (b, yb, pb) in zip(TAKE2, TAKE2[1:]):
        if i <= b:
            e = ease((i - a) / max(1, b - a)); return lerp(ya, yb, e), lerp(pa, pb, e)
    return TAKE2[-1][1:]
T2KEYS = [8, 9, 10, 11, 12, 13, 14, 18, 19, 20, 21, 22, 23] + list(range(49, 59))    # the frames of the take that need their own head drawing

def _s2_build(on=("plate", "planner", "limbs", "jbody", "jhead", "beagle"), walk=0.0, take=8, run=0.0, follow=0.0, sip=1.0):
    camr = _cam2(); sun = SUN2
    bg, info = B.street_plate(camr, "gold", sun_at=sun, skip=("lamps",))
    layers = [(bg, {"blur": 4.0})]; planes = {}
    jb, jh = Plane(), Plane(); jx, jy, jr = J2; rdj = B.rim_dir_to(sun, jx, jy)
    long_shadow(bg, jx, jy + jr * 6.6, 150, 330, ang=95, alpha=.45); G().contact(bg, jx, jy + jr * 6.65, 105, 18, alpha=.6)
    G().contact(bg, DOG2[0], DOG2[1], 115, 16, alpha=.55)
    if "jbody" in on:            # the same man as in shot 1: teal jacket, black shorts, bare legs, trainers
        run_legs(jb, jx, jy, jr, run, FL, rdj)
        B.jogger(jb, jx, jy, jr, 22, -4, SP(), FL, rdj, run=run, bottom=4.3, ink=11, head=False); B.backrim(jb, sun, jx, jy, width=8)
    if "jhead" in on:
        yw, pt = take2(take); wide = take >= 18; away = 11 <= take < 20
        spec = SP(mouth="open" if take >= 20 else "o", eyes="wide" if wide else ("squint" if away else "open"), brows="raised",
                  look=(-.5, 0) if away else ((.2, 1) if take >= 52 else (.8, 0)))
        B.jogger(jh, jx, jy, jr, 22, pt, spec, FL, rdj, look_lr=yw, ink=11, body=False, sweat=True); B.backrim(jh, sun, jx, jy, width=8)
    dp = Plane()
    if "beagle" in on:
        pos, sc = beagle_at(camr, *DOG2[:3])
        B.beagle(dp, camr, pos, DOG2[3], dict(phase=.25, stride=.08, head_yaw=lerp(10, 60, follow), head_pitch=24, ear_lift=lerp(.15, .4, follow), tail=.2),
                 scale=sc, L=(-.2, -.5, .8), rim_dir=(rdj[0], rdj[1], 0))
    lp, pp = Plane(), Plane(); lp.ink_k = pp.ink_k = 1.2
    hx, hy, r = P2; rd = B.rim_dir_to(sun, hx, hy); Gm = G()
    if "limbs" in on: walk_limbs(lp, hx, hy, r, -38, walk, 2160, sun)
    if "planner" in on:
        cupf = lambda q, h: Gm.cup(q, h[0], h[1] - 12, r * 1.0, FL, rd, tilt=-30 * sip)
        hand = (hx - r * lerp(.75, .66, sip), hy + r * lerp(2.4, .9, sip)); el = (hx - r * 1.25, hy + r * lerp(1.88, 2.0, sip))       # the elbow stays out and low, the forearm swings
        arms = [dict(sh="near", hand=hand, bend=.4, hr=r * .3, hold_under=cupf, before_head=sip < .62),
                dict(sh="far", hand=(hx + r * 1.22, hy + r * 3.4), bend=-.04, hr=r * .3, front=False)]
        with without("trousers"), elbow_at(hand, el):
            Gm.person(pp, "planner", hx, hy, r, -38, 0, SP(mouth="o" if sip > .6 else "flat", lid=lerp(.35, .6, sip), look=(-.8, 0)), FL, rd, ink=13,
                      rim="#ffd8a0", bottom=8.5, arms=arms)
        B.backrim(pp, sun, hx, hy)
    layers += [(jb, {"blur": 1.2}), (jh, {"blur": 1.2}), (dp, {}), (lp, {}), (pp, {})]; planes.update(jbody=jb, jhead=jh, beagle=dp, limbs=lp, planner=pp)
    occl = np.clip(sum(q.a for q, _ in layers[1:]), 0, 1)
    return layers, B.street_light(info, "gold", sun=sun), occl, planes

N2S, N2D = 12, 12
def _s2_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"})]
        for i in range(NW):
            kw = dict(on=("plate", "limbs") + (("jbody",) if i < NR else ()), walk=i / NW, run=i / NR); ex = {"lb%d" % i: ("limbs", None)}
            if i < NR: ex["jb%d" % i] = ("jbody", None)
            jobs.append((kw, ex))
        for k in T2KEYS: jobs.append((dict(on=("plate", "jhead"), take=k), {"jh%d" % k: ("jhead", None)}))
        for i in range(N2S + 1): jobs.append((dict(on=("plate", "planner"), sip=1 - ease(i / N2S)), {"pl%d" % i: ("planner", None)}))
        for i in range(N2D + 1): jobs.append((dict(on=("plate", "beagle"), follow=ease(i / N2D)), {"dg%d" % i: ("beagle", None)}))
        return key_pop(B.bake(_s2_build, jobs, median=S1_MED, warm=.5), ('pl', 'lb'))
    return B.kept("s2", make, deps=(key_pop, elbow_at, _s2_build, take2, run_legs, walk_limbs, shoulder, beagle_at, _s2_states, _cam2), v=2)

def shot2(c, f, st):
    S = _s2_states(); lf = f - st["f0"]; camr = _cam2()
    tk = max(0, min(58, f - 91))                           # look 91-99, away to 105, SNAP 108-114 ("EV-eryone"), then down at his legs
    tk = max(k for k in T2KEYS if k <= max(8, tk))
    di = int(max(0, min(N2D, f - 124)))                    # the beagle's head follows the planner over 12 f ("ELSE")
    si = max(0, min(N2S, lf - 56))                         # the cup comes down over 12 f
    jyy = 4 * math.cos(4 * math.pi * lf / NR); by = step_bob(lf, 4)
    pos, sc = beagle_at(camr, *DOG2[:3]); ring = B.dog_ring(camr, pos, DOG2[3], sc); _, hr = B.jog_hands(*J2, lf / NR)
    dyy = 1.5 * math.sin(2 * math.pi * lf / 16)
    with cam(c, st):
        B.put(c, S["plate"])
        B.lead(c, (ring[0], ring[1] + dyy), (hr[0], hr[1] + jyy), sag=46, w=6)
        B.put(c, S["jb%d" % (lf % NR)], dy=jyy); B.put(c, S["jh%d" % tk], dy=jyy)
        B.put(c, S["dg%d" % di], dy=dyy)
        B.put(c, S["lb%d" % (lf % NW)], dx=-lf * .2, dy=by * .35); B.put(c, S["pl%d" % si], dx=-lf * .2, dy=by)
        motes(c, f, (60, 200, 640, 1100), n=14, seed=2, src=SUN2)

# ---------------------------------------------------------------------- shared: the Human Wall
WALL = ("wall1", "wall2", "wall3")
def trio_rear(p, sun, y, pitch, rim="#ffd8a0", k=.95, cx=545):
    """the Human Wall from behind (3, 38): friend 1 has his arm hooked through the middle friend's, friend 3 holds the phone they look at, and the
    middle friend turns to him: eye, cheek and smile in the centre of the frame. The middle one is drawn first, so the hooked hand lies on his sleeve"""
    Gm = G(); r = 132 * k; X = lambda x: cx + (x - 540) * k; Y = lambda d: y + d * k; hr = 40 * k; sm = lambda lx: SP(mouth="smile", lid=.3, look=(lx, .5))
    ph = lambda q, h: Gm.phone(q, h[0] - 6, h[1] - 52 * k, 128 * k, FL, (0, -1, 0), ang=-8)
    for look, x, yy, yaw, hyaw, lx, arms in (
            ("wall2", X(540), Y(30), 60, 50, .5, [dict(sh="left", hand=(X(462), Y(560)), bend=.3, hr=hr), dict(sh="right", hand=(X(640), Y(575)), bend=-.2, hr=hr)]),
            ("wall1", X(212), y, 34, 46, .4, [dict(sh="right", hand=(X(418), Y(415)), bend=.3, hr=hr)]),
            ("wall3", X(868), y, 64, -42, -.4, [dict(sh="left", hand=(X(728), Y(420)), bend=-.25, hr=hr, hold_under=ph)])):
        rd = B.rim_dir_to(sun, x, yy)
        Gm.person(p, look, x, yy, r, yaw, pitch, sm(lx), FL, rd, ink=13, rim=rim, bottom=(H + 60 - yy) / r, head_yaw=hyaw, head_pitch=8, arms=arms)
        B.backrim(p, sun, x, yy, col=rim, width=12)

# ====================================================================== SHOT 3: over the Wall's shoulders, the planner brakes
def _cam3():
    return B.Cam((2.0, 2.2, 0.0), (2.0, 1.35, 14.0), f=1250.0, cx=540, cy=820)
SUN3 = (610, 330)

DROP3 = (850, 620)
def _s3_build(on=("plate", "planner", "wall"), face="brake"):
    camr = _cam3(); sun = SUN3
    bg, info = plate_lamps(camr, "gold", sun_at=sun)
    pp = Plane(); pp.ink_k = 1.1; wp = Plane(); wp.ink_k = 1.15
    if "planner" in on:
        hx, hy, r = 520, 640, 128; rd = B.rim_dir_to(sun, hx, hy); Gm = G()
        cupf = lambda q, h: Gm.cup(q, h[0], h[1] - 10, r * .95, FL, rd, tilt=-20)
        arms = [dict(sh="right", hand=(772, 735), bend=-.35, hr=r * .3, hold_under=cupf),
                dict(sh="left", hand=(hx - r * 2.0, hy + r * 1.3), bend=.3, hr=r * .3)]
        spec = SP(eyes="wide", mouth="o", brows="raised", look=(0, .2)) if face == "brake" else SP(mouth="frown", brows="angry", lid=.3, look=(.2, .4))
        out = Gm.person(pp, "planner", hx, hy, r, -14, 12, spec, FL, rd, ink=12, rim="#ffd8a0", bottom=6.0, arms=arms, lean=-.16)
        B.backrim(pp, sun, hx, hy)
    if "wall" in on:
        trio_rear(wp, sun, 1090, 26)
        wp.add(ellipse(730, 1400, 200, 130), "#9cc4ff", alpha=.16, blur=60)        # the phone's cold light on their cheeks
    dp = Plane()
    if "drop" in on: B.coffee_drop(dp, DROP3[0], DROP3[1], 18, 0)
    layers = [(bg, {"blur": 2.0}), (pp, {}), (dp, {}), (wp, {})]
    Lp = B.street_light(info, "gold", sun=sun)
    return layers, Lp, np.clip(pp.a + wp.a, 0, 1), dict(planner=pp, wall=wp, drop=dp)

S3_MED = 64.0
def _s3_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}),
                (dict(on=("plate", "planner")), {"brake": ("planner", None)}), (dict(on=("plate", "planner"), face="irritated"), {"irr": ("planner", None)}),
                (dict(on=("plate", "wall")), {"wall": ("wall", None)}), (dict(on=("plate", "drop")), {"drop": ("drop", None)})]
        return key_pop(B.bake(_s3_build, jobs, median=S3_MED, warm=.5), ('brake', 'irr'))
    return B.kept("s3", make, deps=(plate_lamps, trio_rear, key_pop, _s3_build, _cam3, _s3_states), v=1)

def shot3(c, f, st):
    S = _s3_states(); lf = f - st["f0"]
    bp = bprog(st, "planner", "brake_irritated")
    irr = (bp >= .5) if bp is not None else f >= beat_frame(st, 0, 224)
    with cam(c, st):
        B.put(c, S["plate"])
        sk = max(0, 8 - lf) * 3.0                          # the skid settling in its first frames
        B.put(c, S["irr" if irr else "brake"], dx=-sk, dy=bdy(st, "planner", -breath(lf, 80, 2)))
        for nm, f1, vx, up in (("drop1", 229, 62, 250), ("drop2", 232, 112, 190)):        # two drops jump out of the cup on "CRA-zy", arc over and fall behind the friends
            t = bnum(st, "planner", nm, max(0, min(1, (f - f1) / 14)))
            if 0 < t < 1:
                x, y = 798 + vx * t, 668 - up * t + (330 + up) * t * t
                B.put_rot(c, S["drop"], math.degrees(math.atan2(vx, 2 * (330 + up) * t - up)) * -1, DROP3[0], DROP3[1], dx=x - DROP3[0], dy=y - DROP3[1])
        B.put(c, S["wall"], dx=2 * math.sin(lf / 40 * 2 * math.pi), dy=bdy(st, "wall", breath(lf, 90, 2)))
        motes(c, f, (200, 150, 900, 900), n=14, seed=3, src=SUN3)

# ====================================================================== SHOT 4: low in front of the Wall, his head in the gap
def _cam4():
    return B.Cam((2.0, .95, 0.0), (2.0, 2.2, 30.0), f=1150.0, cx=540, cy=1060)
SUN4 = (540, 300)

def _s4_build(on=("plate", "f1", "f2", "f3", "head"), peek=True):
    camr = _cam4(); sun = SUN4
    bg, info = plate_lamps(camr, "gold", sun_at=sun)
    planes = {}; layers = [(bg, {"blur": 2.5})]
    hp = Plane(); hp.ink_k = 1.0
    if "head" in on:
        hx, hy, r = 377, 545, 100; rd = B.rim_dir_to(sun, hx, hy)
        G().person(hp, "planner", hx, hy, r, -10, -8, SP(mouth="flat", lid=.42, tilt=8, brows="angry", look=(.3, .3)), FL, rd, ink=11,
                   rim="#ffd8a0", bottom=5.0, foot_y=hy + r * 7.2)
        B.backrim(hp, sun, hx, hy, width=8)
    layers.append((hp, {"blur": .8})); planes["head"] = hp
    for i, (look, x, yaw) in enumerate((("wall1", 212, 22), ("wall2", 540, 0), ("wall3", 868, -22))):
        q = Plane(); q.ink_k = 1.15; tag = "f%d" % (i + 1); r = 114
        long_shadow(bg, x, 1585, 235, 250, ang=90, alpha=.5)
        if tag in on:
            rd = B.rim_dir_to(sun, x, 640)
            arms = []
            if i == 1:
                ph = lambda pl, h: G().phone(pl, h[0], h[1] - 38, 138, FL, rd, ang=0, glow=False)
                arms = [dict(sh="left", hand=(504, 958), bend=.3, hr=35, hold_under=ph), dict(sh="right", hand=(577, 963), bend=-.3, hr=35)]
            else:       # the outer friends: the inner arm hooked through the middle one's, the outer hand at the pocket, inside the frame
                sg = 1 if i == 0 else -1
                arms = [dict(sh="right" if sg > 0 else "left", hand=(x + sg * 180, 900), bend=.3 * sg, hr=35), dict(sh="left" if sg > 0 else "right", hand=(x - sg * 66, 1030), bend=.1 * sg, hr=35)]
            G().person(q, look, x, 650, r, yaw, -14, SP(mouth="smile", lid=.38, look=(0, .9)), FL, rd, ink=13, rim="#ffd8a0", bottom=6.0, arms=arms, foot_y=1595)
            q.add(ellipse(540 + (x - 540) * .35, 720, 230, 160), "#a8d0ff", alpha=.16, blur=50)
            q.add(ellipse(x + (540 - x) * .3, 760, 120, 70), "#c8e4ff", alpha=.2, blur=24)
            B.backrim(q, sun, x, 650, width=12)
        layers.append((q, {})); planes[tag] = q
    layers[2:] = [layers[3], layers[2], layers[4]]
    occl = np.clip(sum(q.a for q, _ in layers[1:]), 0, 1)
    Lp = B.street_light(info, "gold", sun=sun)
    Lp["glow"].append((540, 1000, 260, (.6, .8, 1.0), .25, 2.0))
    return layers, Lp, occl, planes

S4_MED = 58.0
def _s4_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "head")), {"head": ("head", None)})]
        for t in ("f1", "f2", "f3"): jobs.append((dict(on=("plate", t)), {t: (t, None)}))
        return key_pop(B.bake(_s4_build, jobs, median=S4_MED, warm=.5), ('head',))
    return B.kept("s4", make, deps=(plate_lamps, key_pop, _s4_build, _cam4, long_shadow, _s4_states), v=2)

def shot4(c, f, st):
    S = _s4_states(); lf = f - st["f0"]
    tp, ts = tw(272, 284, f), tw(283, 297, f)              # the beats' frames, eased ONCE: an ease on the beats' own ease squeezed the move into 3 frames
    walk = lambda k: (math.sin((lf + k * 9) / 27 * math.pi) * 3, -abs(math.sin((lf + k * 9) / 27 * math.pi)) * 5)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["head"], dx=lerp(170, 0, tp) + ts * 32, dy=lerp(70, 0, tp) - ts * 72, alpha=1.0 if tp > 0 else 0.0)
        for k, t in ((1, "f2"), (0, "f1"), (2, "f3")):      # the hooked hands lie on the middle friend's sleeves
            dx, dy = walk(k)
            if t == "f1": dx += 70 * ts
            if t == "f3": dx -= 20 * ts
            B.put(c, S[t], dx=dx, dy=dy)
        motes(c, f, (200, 120, 880, 700), n=12, seed=4, src=SUN4)

# ====================================================================== SHOT 5: high from the awning, the whole pavement blocked
def _cam5():
    return B.Cam((2.0, 4.6, 0.6), (2.0, 0.0, 7.2), f=1250.0, cx=540, cy=900)
SUN5 = (540, 140)

def _s5_build(on=("plate", "wall", "planner"), bob=0.0):
    camr = _cam5(); sun = SUN5
    bg, info = plate_lamps(camr, "gold", lamps=[], sun_at=sun, skip=("awning", "trees", "bus"))
    wp = Plane(); wp.ink_k = 1.0; pp = Plane(); pp.ink_k = .95
    # the trio from above, walking toward the lens; heads big, feet small; long shadows toward us
    xs = (330, 540, 750)
    for x in xs: long_shadow(bg, x, 1130, 120, 330, ang=90, alpha=.45)
    if "planner" in on:
        dx, roll = bob * (80 if bob > 0 else 70), 14 * bob         # -1 left .. 1 right, continuous
        hx, hy, r = 450 + dx, 468, 72; rd = B.rim_dir_to(sun, hx, hy)
        long_shadow(bg, 450, 842, 90, 260, ang=90, alpha=.4)
        G().person(pp, dict(G().LOOKS["planner"], hem=3.6), hx, hy, r, -6 + roll, 34, SP(mouth="grit", brows="angry", lid=.25, look=(roll / 30, .6)), FL, rd, ink=9,
                   rim="#ffd8a0", bottom=4.2, foot_y=hy + r * 5.2)
        B.backrim(pp, sun, hx, hy, width=7)
    if "wall" in on:
        ph = lambda pl, h: G().phone(pl, 540, 922, 78, FL, (0, -1, 0))       # held in both hands, never floating on his chest
        for (look, x, yaw) in (("wall2", 540, 0), ("wall1", 330, 14), ("wall3", 750, -14)):
            rd = B.rim_dir_to(sun, x, 660)
            G().contact(bg, x, 1150, 110, 26, alpha=.6)
            G().person(wp, dict(G().LOOKS[look], hem=3.9), x, 660, 86, yaw, 42, SP(mouth="smile", lid=.4, look=(0, 1)), FL, rd, ink=10, rim="#ffd8a0", bottom=4.4, foot_y=1135,
                       arms=[dict(sh="left", hand=(512, 958), bend=.3, hr=27, hold_under=ph), dict(sh="right", hand=(569, 962), bend=-.3, hr=27)] if look == "wall2" else
                            [dict(sh="right", hand=(448, 872), bend=.25, hr=27), dict(sh="left", hand=(236, 968), bend=.14, hr=27)] if look == "wall1" else
                            [dict(sh="left", hand=(632, 872), bend=-.25, hr=27), dict(sh="right", hand=(844, 968), bend=-.14, hr=27)])
            B.backrim(wp, sun, x, 660, width=8)
        wp.add(ellipse(540, 760, 260, 140), "#a8d0ff", alpha=.3, blur=40)
    layers = [(bg, {"blur": .8}), (pp, {}), (wp, {})]
    return layers, B.street_light(info, "gold", sun=sun, ray_k=.3), np.clip(wp.a + pp.a, 0, 1), dict(wall=wp, planner=pp)

N5 = 10
def _s5_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "wall")), {"wall": ("wall", None)})]
        for i in range(-N5, N5 + 1): jobs.append((dict(on=("plate", "planner"), bob=i / N5), {"bob%d" % i: ("planner", None)}))
        return key_pop(B.bake(_s5_build, jobs, median=S1_MED, warm=.5), ('bob', 'bob-'))
    return B.kept("s5", make, deps=(plate_lamps, key_pop, _s5_build, _cam5, long_shadow, _s5_states), v=2)

def shot5(c, f, st):
    S = _s5_states(); lf = f - st["f0"]
    bob = -tw(378, 388, f) + 2 * tw(391, 401, f)            # 'FRONT': bob left, 'YOU': bob right, 10 f each
    sway = -22 * tw(382, 392, f) + 44 * tw(395, 405, f)     # the friends fill each gap he bobs into, 4 f later
    i = int(round(bob * N5)); rest = (bob - i / N5) * 75    # the drawing's whole step, then the last few px moved
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["bob%d" % i], dx=rest, dy=breath(lf, 60, 3) - 8 * (math.sin(math.pi * tw(378, 388, f)) + math.sin(math.pi * tw(391, 401, f))))
        B.put(c, S["wall"], dx=sway, dy=bdy(st, "wall", -abs(math.sin(lf / 27 * math.pi)) * 4))
        motes(c, f, (100, 100, 980, 800), n=12, seed=5, src=SUN5)

# ====================================================================== SHOT 6: profile two-shot, THE SHUFFLE (R1)
def _cam6():
    return B.Cam((3.7, 1.55, 10.0), (0.0, 1.75, 10.6), f=1250.0, cx=540, cy=900)
SUN6 = (540, 330)

P6, B6, FOOT6 = (736, 640, 126), (344, 640, 126), 1640

def side_legs(p, look, hx, hy, r, u, foot_y, rd, dr):
    """trousers and shoes side-stepping to screen LEFT, u 0..1: the left foot goes out, the body follows, the right foot closes
    (played backwards it is the step to the right). Offsets are relative to the moving body."""
    Gm = G(); lk = Gm.LOOKS[look]; y0 = hy + r * Gm.HEM[lk["top"]]; lc = Gm.legs_col(lk); lw = r * .4
    sp = math.sin(math.pi * u)
    for sg, lift in ((1, math.sin(math.pi * max(0, 2 * u - 1))), (-1, math.sin(math.pi * min(1, 2 * u)))):
        hip = (hx + sg * r * .42, y0 - r * .5); ft = (hx + sg * r * (.5 + .72 * sp), foot_y - r * .34 * lift)
        kn = ((hip[0] + ft[0]) / 2 + sg * r * .1 * lift, (hip[1] + ft[1]) / 2 - r * .08 * lift)
        form(p, D.taper_poly([hip, kn, (ft[0], ft[1] - lw * .62)], lw * 2, lw * 1.66, taper=(0, 0)), lc, light=FL, shade=Gm.mix(lc, "#000000", .6), core=.1, grad=.8,
             rim="#ffd8a0", rim_dir=rd, rim_px=6, ink=12, R=lw)
        Gm.shoe(p, ft[0], ft[1], lw * .85, dr, lk, FL, rd, 11, "#ffd8a0", front=.65)

def _s6_build(on=("plate", "planner", "beanie", "plegs", "blegs"), face="walk", u=0.0):
    camr = _cam6(); sun = SUN6
    bg, info = B.street_plate(camr, "gold", sun_at=sun, skip=("bollards", "lamps", "trees"))
    k = bg.rgb[1755:1920, :170]; k[k.mean(axis=2) < .37] = bg.rgb[1780, 172]        # the black bench shadow cut off in the corner: paving instead
    pp, bp, pl, bl = Plane(), Plane(), Plane(), Plane()
    for q in (pp, bp, pl, bl): q.ink_k = 1.15
    spec = lambda lx: dict(walk=SP(mouth="flat", lid=.2, look=(lx, 0)), step=SP(mouth="o", eyes="wide", brows="raised", look=(lx, 0)),
                           smile=SP(mouth="smile", lid=.3, brows="raised", mouth_w=1.5, look=(lx, 0)))[face]
    for who, (hx, hy, r), yaw, body, legs, tl in (("planner", P6, -44, pp, pl, "plegs"), ("beanie", B6, 44, bp, bl, "blegs")):
        rd = B.rim_dir_to(sun, hx, hy)
        if tl in on: side_legs(legs, who, hx, hy, r, u, FOOT6, rd, -1 if yaw < 0 else 1); B.backrim(legs, sun, hx, hy)
        if who in on:
            cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
            arms = [dict(sh="near", hand=(hx - r * .95, hy + r * 2.15), bend=.4, hr=r * .32, hold_under=cupf), dict(sh="right", hand=(hx + r * 1.12, hy + r * 3.3), bend=-.07, hr=r * .32)] if who == "planner" else \
                   [dict(sh="left", hand=(hx - r * 1.12, hy + r * 3.3), bend=.07, hr=r * .32), dict(sh="near", hand=(hx + r * .72, hy + r * 2.2), bend=-.4, hr=r * .32)]
            with without("trousers"):
                G().person(body, who, hx, hy, r, yaw, 0, spec(math.copysign(.6, yaw)), FL, rd, ink=13, rim="#ffd8a0", bottom=9.6, arms=arms)
            B.backrim(body, sun, hx, hy)
    layers = [(bg, {"blur": 3.0}), (bl, {}), (pl, {}), (bp, {}), (pp, {})]
    return layers, B.street_light(info, "gold", sun=sun), np.clip(sum(q.a for q, _ in layers[1:]), 0, 1), dict(planner=pp, beanie=bp, plegs=pl, blegs=bl)

N6 = 14
def _s6_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"})]
        for fc in ("walk", "step", "smile"):               # the two men never overlap: one job cuts both
            jobs.append((dict(on=("plate", "planner", "beanie"), face=fc), {"pl_" + fc: ("planner", None), "bn_" + fc: ("beanie", None)}))
        for i in range(N6 + 1):                            # legs DO overlap mid-step: each man's legs are painted alone
            jobs.append((dict(on=("plate", "plegs"), u=i / N6), {"pk%d" % i: ("plegs", None)}))
            jobs.append((dict(on=("plate", "blegs"), u=i / N6), {"bk%d" % i: ("blegs", None)}))
        return key_pop(B.bake(_s6_build, jobs, median=54.0, warm=.5), ('pl', 'pk'))
    return B.kept("s6", make, deps=(key_pop, _s6_build, side_legs, _cam6, _s6_states), v=3)

# the Shuffle: (f0, f1, planner x offset at f1, beanie x offset at f1). They meet, both go left, both go right, then nose to nose
STEPS6 = [(434, 452, 0, 0), (462, 475, -86, -86), (481, 496, 86, 86), (505, 519, -38, 38)]
START6 = (86, -86)
def shuffle6(f, who):
    """(x offset, leg phase 0..1 in the LEFT step sense, lean -1..1) of one man at frame f"""
    x0 = START6[who]
    for (a, b, xp, xb) in STEPS6:
        x1 = (xp, xb)[who]
        if f < a: return x0, 0.0, 0.0
        if f <= b:
            t = (f - a) / (b - a); e = ease(t); d = -1 if x1 < x0 else 1
            return lerp(x0, x1, e), (t if d < 0 else 1 - t), d * math.sin(math.pi * t) * min(1, abs(x1 - x0) / 86)
        x0 = x1
    return x0, 0.0, 0.0

def floor_shadow(c, x, y, rx, k=.16, col=0x78140A06, blur=26):
    """a soft contact shadow drawn live under a moving figure"""
    c.save(); c.translate(x, y); c.scale(1, k)
    c.drawCircle(0, 0, rx, skia.Paint(AntiAlias=True, Color=col, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))); c.restore()

def shot6(c, f, st):
    S = _s6_states(); lf = f - st["f0"]
    face = "walk" if f < 458 else ("step" if f < 510 else "smile")
    with cam(c, st):
        B.put(c, S["plate"])
        for who, kb, kl, (hx, hy, r), top in ((1, "bn_", "bk", B6, "coat"), (0, "pl_", "pk", P6, "bomber")):
            dx, u, ln = shuffle6(f, who); hip = hy + r * G().HEM[top]
            floor_shadow(c, hx + dx, FOOT6 + 6, 175)
            B.put(c, S[kl + str(int(round(u * N6)))], dx=dx)
            nose = ease(min(1, max(0, (f - 505) / 13))) * (-1.6 if who == 0 else 1.6)        # they lean in, polite, almost touching
            B.put_rot(c, S[kb + face], 5.0 * ln + nose, hx, hip, dx=dx, dy=12 * abs(ln) + breath(lf + 20 * who, 90, 2))
        motes(c, f, (300, 100, 780, 700), n=12, seed=6, src=SUN6)

# ====================================================================== SHOT 7: worm's-eye on the paving, the walkway mat rolls out
def _cam7():
    return B.Cam((2.0, .12, 0.0), (2.0, .12, 6.0), f=1000.0, cx=540, cy=1050)
SUN7 = (545, 250)
MAT, MAT_SH, MAT_ST = "#c2c4bc", "#6e6a64", "#8eb4b8"

def mat_roll(p, cx, cy, w, rr, L, rd, ink=10):
    """the rolled walkway mat lying across the paving: a grey cylinder seen low, a sensor-dot grid on the outside, the rolled
    spiral showing on both ends (several turns of a thick sheet), the loose leading edge lying flat toward the lens"""
    # the loose edge, unrolled toward us under the roll
    flap = poly([(cx - w / 2 + 10, cy + rr * .7), (cx + w / 2 - 10, cy + rr * .7), (cx + w / 2 + 30, cy + rr * 1.22), (cx - w / 2 - 30, cy + rr * 1.22)])
    form(p, flap, MAT, light=L, shade=MAT_SH, core=None, grad=.5, ink=ink * .7, R=20)
    p.stroke([(cx - w / 2 - 30, cy + rr * 1.22), (cx + w / 2 + 30, cy + rr * 1.22)], 10, 10, "#7c7a74", taper=(0, 0))
    body = spline([(cx - w / 2, cy - rr), (cx + w / 2, cy - rr), (cx + w / 2 + rr * .25, cy), (cx + w / 2, cy + rr), (cx - w / 2, cy + rr), (cx - w / 2 - rr * .25, cy)], t=.5)
    m = form(p, body, MAT, light=L, shade=MAT_SH, core=.1, grad=.8, rim="#fff1c8", rim_dir=rd, rim_px=8, ink=ink, R=rr)
    mm = m.full()
    for j in range(-9, 10):                                # sensor dots in rows round the cylinder
        for i in range(-5, 6):
            v = i / 5.6; y = cy + rr * math.sin(v * math.pi / 2)
            x = cx + j * w / 19.5
            sz = 7 * math.cos(v * math.pi / 2) + 2
            p.flat(ellipse(x, y, sz * 1.1, sz * .8 * math.cos(v * math.pi / 2) + 1), MAT_ST, alpha=.75, clip=mm)
    for sg in (-1, 1):                                     # the rolled spiral on each end
        ex = cx + sg * (w / 2)
        p.flat(ellipse(ex, cy, rr * .3, rr * .98), "#b4b6ae")
        pts = []
        for k in range(0, 400):
            t = k / 400 * 4.5 * 2 * math.pi; q = .08 + .92 * (k / 400)
            pts.append((ex + rr * .3 * q * math.cos(t) * sg, cy + rr * .98 * q * math.sin(t)))
        p.stroke(pts, 7, 7, "#4a4642", taper=(0, 0))
        p.flat(ellipse(ex, cy, rr * .05, rr * .12), "#2a2622")
        p.ink(ellipse(ex, cy, rr * .3, rr * .98), ink * .8, INK)

def _s7_build(on=("plate", "men", "roll"), look_down=0.0, which="both"):
    camr = _cam7(); sun = SUN7
    bg, info = B.street_plate(camr, "gold", sun_at=sun, skip=("trees",))
    mp = Plane(); rp = Plane(); rp.ink_k = 1.1
    # the unrolled mat: a grey band lying on the paving from the far feet to the roll
    mat = poly([(250, 1094), (830, 1094), (1000, 1200), (80, 1200)])
    form(bg, mat, MAT, light=FL, shade=MAT_SH, core=None, grad=.4, ink=4, R=30)
    for k in range(-5, 6):
        bg.stroke([(540 + k * 52, 1095), (540 + k * 84, 1200)], 4, 6, MAT_ST, alpha=.7, taper=(0, 0))
    for x1 in range(-1500, 2600, 290):                      # the paving's joints under the lens: the lower third is stone, not flat brown
        bg.stroke([(545 + (x1 - 545) * .27, 1210), (x1, 1960)], 3, 13, "#1c100a", alpha=.6, taper=(0, 0))
    for y1, w1 in ((1262, 4), (1352, 6), (1498, 8), (1730, 12)): bg.stroke([(-20, y1), (1100, y1 + 6)], w1, w1, "#1c100a", alpha=.6, taper=(0, 0)); bg.stroke([(-20, y1 + w1), (1100, y1 + 6 + w1)], 3, 3, "#c89a6a", alpha=.35, taper=(0, 0))
    if "men" in on:
        for who, hx, yaw in (("beanie", 285, 40), ("planner", 800, -40)):
            if which != "both" and which != who: continue
            hy, r = 440, 142; rd = B.rim_dir_to(sun, hx, hy)
            pitch = lerp(-20, 4, look_down); ey = min(1, look_down * 2)                 # the eyes lead, the head follows
            spec = SP(mouth="o" if look_down > .5 else "flat", brows="raised" if look_down > .5 else "calm", lid=.2, look=(-.3 * (yaw / 40) * (1 - ey), lerp(-.2, .95, ey)))
            arms = []
            if who == "planner":
                cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .9, FL, rd)
                arms = [dict(sh="near", hand=(hx - r * 1.1, hy + r * 2.6), bend=.3, hr=r * .3, hold_under=cupf)]
            G().person(mp, dict(G().LOOKS[who], hem=4.05), hx, hy, r, yaw, pitch, spec, FL, rd, ink=13, rim="#ffd8a0", bottom=4.4, arms=arms, foot_y=1112)
            B.backrim(mp, sun, hx, hy)
    if "roll" in on:
        rx, ry, rr = 540, 900, 150; rd = B.rim_dir_to(sun, rx, ry)
        import cast_C as CC
        ro = CC.researcher(rp, rx, ry, rr, 0, -4, dict(mouth="flat", brows="calm", lid=.2, look=(0, .3)), FL, rd, "#ffd8a0", ink=11, bottom=3.2)
        mat_roll(rp, 540, 1225, 880, 140, FL, rd); chest = ro["bm"].copy(); chest[1078:] = 0    # only the coat that shows above the roll: the sleeve joins that, not the mat
        for sg in (-1, 1):                                  # his arms over the roll, one round hand each, pushing
            CC.arm(rp, (rx + sg * rr * .82, ry + rr * 1.02), (rx + sg * rr * 1.62, 1110), "#dfe3df", FL, rd, "#ffd8a0", rr * .3, ink=11, bend=-.15 * sg, under=chest)
        G().contact(bg, 540, 1365, 470, 30, alpha=.6)
        B.backrim(rp, sun, rx, ry, width=8)
    layers = [(bg, {"blur": 2.0}), (mp, {}), (rp, {})]
    return layers, B.street_light(info, "gold", sun=sun), np.clip(mp.a + rp.a, 0, 1), dict(men=mp, roll=rp)

N7 = 10
def _s7_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "roll")), {"roll": ("roll", None)})]
        for who, k in (("planner", "pl"), ("beanie", "bn")):
            for i in range(N7 + 1): jobs.append((dict(on=("plate", "men"), which=who, look_down=ease(i / N7)), {"%s%d" % (k, i): ("men", None)}))
        return key_pop(B.bake(_s7_build, jobs, median=S1_MED, warm=.5), ('pl',))
    return B.kept("s7", make, deps=(key_pop, _s7_build, _cam7, mat_roll, _s7_states), v=4)

def shot7(c, f, st):
    S = _s7_states(); lf = f - st["f0"]
    pi = max(0, min(N7, f - 607)); bi = max(0, min(N7, f - 610))   # 'MIGHT': the heads tilt down over 10 f, Beanie 3 f later
    u = bnum(st, "researcher", "roll", None)                # the roll comes toward the lens
    u = min(1, max(0, (u - .35) / .65)) if u is not None else ease_out(lf / 30)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["bn%d" % bi], dy=bdy(st, "beanie", breath(lf + 30, 90, 2)))
        B.put(c, S["pl%d" % pi], dy=bdy(st, "planner", breath(lf, 90, 2)))
        B.put_scaled(c, S["roll"], .8 + .2 * u + .0003 * lf, 540, 1365, dy=-100 * (1 - u))
        motes(c, f, (200, 100, 880, 700), n=12, seed=7, src=SUN7)

# ====================================================================== the freeze treatment (33-34): grey, darker, print dots
def lift8(out, k, add=6, sat=1.0, gam=1.0):
    """brighten every baked sprite of a shot (uint8 RGBA arrays or (array, xy)): rgb * k + add, alpha kept. The corridor grade eats the key
    colours: sat pushes them back away from grey, gam < 1 opens the darks (trousers, floor) without touching the whites"""
    for n, v in list(out.items()):
        arr, xy = (v if isinstance(v, tuple) else (v, None))
        if not isinstance(arr, np.ndarray) or arr.ndim != 3: continue
        a = arr.copy(); rgb = a[..., :3].astype(np.float32)
        al = a[..., 3:4].astype(np.float32) / 255 if a.shape[2] == 4 else 1.0
        if gam != 1.0: rgb = 255 * (rgb / 255) ** gam
        if sat != 1.0: l_ = D.lum(rgb)[..., None]; rgb = l_ + (rgb - l_) * sat
        a[..., :3] = np.clip(rgb * k + add * al, 0, 255).astype(np.uint8)
        out[n] = (a, xy) if isinstance(v, tuple) else a
    return out

def freeze_fx(img, a=None, desat=.4, dark=.93, dots=True, cell=11):
    """img float RGB (H, W, 3): desaturated 40 %, darkened 15 %, a halftone dot screen (the world stopped like a printed page)"""
    l = D.lum(img)[..., None]; out = (img + (l - img) * desat) * dark
    if dots:
        yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32)
        u = (xx + yy) / (cell * 1.414); v = (xx - yy) / (cell * 1.414)
        d = np.hypot(u - np.round(u), v - np.round(v)) * 2
        r = np.clip(1 - l[..., 0], .08, .9) * .6
        dm = np.clip((r - d) / .08, 0, 1)[..., None]
        out = out * (1 - .28 * dm)
    return np.clip(out, 0, 1)


# ====================================================================== SHOT 33: the corridor crowd, the world freezes
def _cam33():
    return G().Cam((.4, 1.6, 14.0), (-.2, 1.45, 30.0), f=1000.0)

HALL_LIGHT_K = .55
def hall_light(cam, k=1.0, extra=()):
    e = G().Hallway().exit_px(cam)
    return dict(glow=[(e[0], e[1], 520, (1, .85, .6), .45 * k, 1.6), (e[0], e[1], 180, (1, .95, .82), .5 * k, 2.0)] + list(extra),
                haze=[(e[1] - 300, e[1] + 300, "#f0d8b0", .12)], bloom=(.85, .25, (1, .84, .62)), vig=.15, vig_col=(.1, .07, .08), sat=.98,
                sun=e)

def hall_plate(cam, tod="day"):
    p = Plane(); p.rgb[:] = G().Hallway().paint(cam, tod=tod).astype(np.float32); p.a[:] = 1; return p

CROWD33 = [  # (look, x, head y, r, yaw, mouth)  the frozen crowd round him, faces always shown
    ("wall1", 172, 760, 76, 24, "smile"), ("wall2", 276, 740, 78, 18, "smile"), ("wall3", 388, 765, 74, 12, "smile"),
    ("suitcase", 470, 560, 96, 30, "open"), ("zombie", 215, 520, 88, 20, "flat"), (5, 360, 470, 70, 16, "flat"), (9, 930, 500, 72, -26, "smile")]

def crowd33(p, cam, sun, walk=0.0):
    for i, (look, x, y, r, yaw, mo) in enumerate(sorted(CROWD33, key=lambda q: q[2])):
        lk = G().commuter(look) if isinstance(look, int) else G().LOOKS[look]
        rd = B.rim_dir_to(sun, x, y)
        arms = []
        if look == "suitcase":
            arms = [dict(sh="far", hand=(x + r * 1.6, y + r * 3.2), bend=-.2, hr=r * .3, front=False)]
        if look == "zombie":
            arms = [dict(sh="near", hand=(x + r * .3, y + r * 2.0), bend=.5, hr=r * .3, before_head=False,
                         hold_under=lambda q, h: G().phone(q, h[0], h[1] - 30, r * .8, FL, rd, ang=-20))]
        if look == "wall1":       # the Wall has arms here too: one hand at the jacket, one with the phone
            arms = [dict(sh="left", hand=(x - r * .35, y + r * 3.1), bend=.14, hr=r * .3)]
        if look == "wall3":
            arms = [dict(sh="right", hand=(x + r * .2, y + r * 2.7), bend=-.25, hr=r * .3, hold_under=lambda q, h, x=x, y=y, r=r, rd=rd: G().phone(q, h[0], h[1] - r * .38, r * .9, FL, rd, ang=-8))]
        sp = SP(mouth=mo, lid=.3 if look != "zombie" else .5, look=(0, .9) if look in ("zombie", "wall1", "wall2", "wall3") else (.3, 0))
        G().person(p, lk, x, y + 3 * math.cos(4 * math.pi * (walk + i * .23)), r, yaw, 4, sp, FL, rd, ink=10, rim="#ffd8a0", bottom=6.2, foot_y=y + r * 7.2, stride=walk + i * .23, arms=arms)
        if look == "suitcase":
            G().suitcase(p, x + r * 1.7, y + r * 3.2, r * 1.6, FL, rd)
            p.flat(poly([(x + r * 1.1, y + r * 3.0), (x + r * 2.3, y + r * 2.6), (x + r * 2.4, y + r * 3.3), (x + r * 1.2, y + r * 3.6)]), "#4a6a8a")
        if look == "zombie":
            p.add(ellipse(x, y + r * .4, r * 1.1, r * .8), "#9cc4ff", alpha=.35, blur=r * .3)
        B.backrim(p, sun, x, y, width=6)

P33 = (720, 620, 150)
def _s33_build(on=("plate", "crowd", "limbs", "planner"), blink=False, walk=0.0):
    camr = _cam33(); sun = G().Hallway().exit_px(camr)
    bg = hall_plate(camr)
    cp, lp, pp = Plane(), Plane(), Plane(); cp.ink_k = .95; lp.ink_k = pp.ink_k = 1.15
    hx, hy, r = P33; rd = B.rim_dir_to(sun, hx, hy)
    for (_, x, y, r_, _, _) in CROWD33: G().contact(bg, x, y + r_ * 7.2, r_ * 1.4, r_ * .3, alpha=.55)
    if "crowd" in on: crowd33(cp, camr, sun, walk)
    if "limbs" in on: walk_limbs(lp, hx, hy, r, -34, walk, 1830, sun)
    if "planner" in on:
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
        with without("trousers"):
            G().person(pp, "planner", hx, hy, r, -34, 0, SP(mouth="flat", lid=.32, look=(-.6, 0), eyes="closed" if blink else "open"), FL, rd, ink=13,
                       rim="#ffd8a0", bottom=9.0, arms=[dict(sh="near", hand=(hx - r * 1.0, hy + r * 2.2), bend=.35, hr=r * .3, hold_under=cupf),
                             dict(sh="far", hand=(hx + r * 1.5, hy + r * 3.35), bend=-.13, hr=r * .3, front=False)])
        B.backrim(pp, sun, hx, hy)
    layers = [(bg, {"blur": 1.5}), (cp, {}), (lp, {}), (pp, {})]
    return layers, hall_light(camr), np.clip(cp.a + lp.a + pp.a, 0, 1), dict(crowd=cp, limbs=lp, planner=pp)

S33_MED = 46.0
N33 = 22                                                   # the crowd's drawings up to the freeze, one every 2 f; the last one is the frozen one
def _s33_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}),
                (dict(on=("plate", "planner")), {"pl": ("planner", None)}), (dict(on=("plate", "planner"), blink=True), {"pl_b": ("planner", None)})]
        for i in range(N33): jobs.append((dict(on=("plate", "crowd"), walk=i * 2 / 40), {"cr%d" % i: ("crowd", None)}))
        for i in range(NW): jobs.append((dict(on=("plate", "limbs"), walk=i / NW), {"lb%d" % i: ("limbs", None)}))
        out = B.bake(_s33_build, jobs, median=S33_MED, warm=.5)
        # the frozen copies of the plate and the crowd
        pl = out["plate"].astype(np.float32) / 255
        out["plate_fz"] = B.rgba8(freeze_fx(pl[..., :3]))
        arr, xy = out["cr%d" % (N33 - 1)]
        out["cr_fz"] = (np.dstack([D.to8(freeze_fx(arr[..., :3].astype(np.float32) / 255)), arr[..., 3]]), xy)
        return lift8(out, 1.1, 4, sat=1.4, gam=.82)
    return B.kept("s33", make, deps=(_s33_build, _cam33, crowd33, walk_limbs, hall_plate, hall_light, freeze_fx, lift8, _s33_states), v=10, _l=1)

_NAVY33 = {}
def navy33(item, key, y0=305):
    """the corridor's warm grade turns the planner's navy jacket charcoal: tint only its cloth back (bluer than everything warm around it,
    darker than his face and hands, below the head), after the grade, on the finished sprite. Light and folds stay as painted"""
    if key not in _NAVY33:
        img, xy = item; a = img.toarray(colorType=skia.kRGBA_8888_ColorType).copy()
        f = a[..., :3].astype(np.float32) / 255; l = D.lum(f)
        st_ = lambda x, lo, hi: (lambda t: t * t * (3 - 2 * t))(np.clip((x - lo) / (hi - lo), 0, 1))
        m = st_(cv2.GaussianBlur(f[..., 2] - f[..., 0], (0, 0), 1.2), -.10, -.035) * (1 - st_(l, .46, .66)) * st_(l, .04, .10)
        m *= st_(np.arange(a.shape[0], dtype=np.float32), y0, y0 + 14)[:, None]
        c = np.array([38, 54, 90], np.float32) / 255; c = c / D.lum(c[None, None])[0, 0]
        a[..., :3] = D.to8(np.clip(f + (l[..., None] * c * .68 - f) * (.92 * m)[..., None], 0, 1)); _NAVY33[key] = (B.to_skia(a), xy)
    return _NAVY33[key]

def shot33(c, f, st):
    S = _s33_states(); lf = f - st["f0"]
    t = bnum(st, "world", "frozen", None)
    if t is None:
        ff = beat_frame(st, 0, 3278); t = ease((f - ff) / 8) if f >= ff else 0.0
    else: t = ease(min(1, max(0, t)))
    by = step_bob(lf, 4)
    with cam(c, st):
        B.put(c, S["plate"]); B.put(c, S["plate_fz"], alpha=t)
        B.put(c, S["cr%d" % min(N33 - 1, lf // 2)])
        if t > 0: B.put(c, S["cr_fz"], alpha=t)
        B.put(c, S["lb%d" % (lf % NW)], dy=by * .35)       # the world stops, he keeps walking
        k = "pl_b" if blink_on(lf, (50,)) else "pl"; B.put(c, navy33(S[k], k), dy=by)
        if t < 1: motes(c, f, (300, 100, 900, 700), n=10, seed=33, src=(540, 400), alpha=1 - t)

# ====================================================================== SHOT 34: high front, the pundit draws on the frozen crowd
def _cam34():
    return G().Cam((.3, 3.6, 10.0), (-.1, .0, 15.6), f=900.0)     # steep enough that every foot stands on floor, not on the dark end wall
# the frozen crowd laid out up the frame (screen positions) and the three circled obstacles
CROWD34 = [(2, 250, 700, 46, 14, "smile"), (7, 850, 560, 40, -18, "flat"), (11, 420, 470, 36, 8, "smile"), (4, 700, 420, 34, -6, "flat"),
           (14, 130, 980, 52, 20, "flat"), (19, 900, 880, 50, -20, "smile")]
OBST34 = dict(wall=(560, 640, 175, 110), suitcase=(300, 470, 95, 95), zombie=(800, 720, 80, 105))

P34 = (700, 1010, 128)
def arm34(t):
    """the pundit's ball hand: t 0..1 the sweep across the crowd, 1..2 the point up the arrow; an arc about the shoulder that stays
    left of his head, so the sleeve never crosses the face"""
    S = shoulder("planner", "left", *P34, 8)
    ang = math.radians(lerp(8, 64, min(1, t)) + 7 * max(0, t - 1)); ln = lerp(300, 318, min(1, t)) + 26 * max(0, t - 1)
    return S, (S[0] - ln * math.cos(ang), S[1] - ln * math.sin(ang))

def _s34_build(on=("plate", "crowd", "wall", "arm", "planner"), t=0.0, brow="calm"):
    camr = _cam34(); sun = G().Hallway().exit_px(camr)
    bg = hall_plate(camr)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)         # the camera is above the ceiling line: the empty top becomes the dim hall ceiling, lighter toward the exit
    void = cv2.GaussianBlur((np.abs(bg.rgb - .165).max(axis=2) < .002).astype(np.float32), (0, 0), 3) * np.clip((700 - yy) / 120, 0, 1)
    d_ = np.exp(-np.hypot((xx - 540) / 620, (yy - 420) / 430) ** 2)[..., None]
    bg.rgb[:] = bg.rgb * (1 - void[..., None]) + void[..., None] * (B.C3("#4a4e50") * (1 - d_) + B.C3("#b0a282") * d_)
    cp, wp, ap, pp = Plane(), Plane(), Plane(), Plane(); cp.ink_k = wp.ink_k = .8; ap.ink_k = pp.ink_k = 1.15
    wx, wy = OBST34["wall"][:2]
    items = [(G().commuter(i), x, y, r, yaw, mo, "crowd") for (i, x, y, r, yaw, mo) in CROWD34]
    items += [("suitcase", OBST34["suitcase"][0] - 20, OBST34["suitcase"][1] - 40, 44, 20, "open", "crowd"), ("zombie", OBST34["zombie"][0], OBST34["zombie"][1] - 40, 48, -10, "flat", "crowd"),
              ("wall1", wx - 88, wy - 30, 48, 14, "smile", "wall"), ("wall3", wx + 88, wy - 30, 48, -14, "smile", "wall"), ("wall2", wx, wy - 36, 50, 0, "smile", "wall")]
    for (lk, x, y, r, yaw, mo, tag) in sorted(items, key=lambda q: (q[6] == "wall", q[2])):
        G().contact(bg, x, y + r * 6.4, r * 1.3, r * .3, alpha=.5)
        if tag not in on: continue
        q = wp if tag == "wall" else cp; rd = B.rim_dir_to(sun, x, y)
        G().person(q, lk, x, y, r, yaw, 30, SP(mouth=mo, lid=.3, look=(0, .8)), FL, rd, ink=7, rim="#ffd8a0", bottom=5.0, foot_y=y + r * 6.4)
        if lk == "suitcase": G().suitcase(q, x + r * 1.5, y + r * 2.6, r * 1.8, FL, rd, ink=5)
        if lk == "zombie": G().phone(q, x + 25, y + 110, 40, FL, (0, -1, 0), ang=-20)
    hx, hy, r = P34; rd = B.rim_dir_to(sun, hx, hy)
    if "planner" in on:
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
        G().person(pp, "planner", hx, hy, r, 8, 22, SP(mouth="flat", brows=brow, lid=.2, look=(-.75, -.3)), FL, rd, ink=13, rim="#ffd8a0", bottom=8.0,
                   arms=[dict(sh="right", hand=(hx + r * 1.15, hy + r * 2.4), bend=-.3, hr=r * .32, hold_under=cupf)])
        B.backrim(pp, sun, hx, hy)
    if "arm" in on:
        S, h = arm34(t)
        G().sleeve(ap, S, h, G().LOOKS["planner"], FL, rd, r * .33, ink=13, bend=.1, rim="#ffd8a0", torso=G().body_mask("planner", hx, hy, r, 8))
    layers = [(bg, {"blur": 1.0}), (cp, {}), (wp, {}), (pp, {}), (ap, {})]
    return layers, hall_light(camr, k=.55), np.clip(sum(q.a for q, _ in layers[1:]), 0, 1), dict(crowd=cp, wall=wp, arm=ap, planner=pp)

N34 = (14, 10)
def wall_frozen(item):
    """the Human Wall is frozen like the rest (print dots) but keeps its lilac, sage and peach"""
    arr, xy = item; rgb = arr[..., :3].astype(np.float32) / 255; l = D.lum(rgb)[..., None]
    return np.dstack([D.to8(freeze_fx(np.clip(l + (rgb - l) * 1.75, 0, 1), desat=.0, dark=1.0)), arr[..., 3]]), xy

def _s34_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate", "crowd")), {"world": "full"}), (dict(on=("plate", "wall")), {"wall": ("wall", None)}),
                (dict(on=("plate", "planner")), {"body": ("planner", None)}), (dict(on=("plate", "planner"), brow="skeptic"), {"body_s": ("planner", None)})]
        for i in range(sum(N34) + 1):
            t = ease(i / N34[0]) if i <= N34[0] else 1 + ease((i - N34[0]) / N34[1])
            jobs.append((dict(on=("plate", "planner", "arm"), t=t), {"arm%d" % i: ("arm", None)}))
        out = B.bake(_s34_build, jobs, median=64.0, warm=.5)      # the lit ceiling raised the median: graded higher so the planner keeps his navy
        out["world"] = B.rgba8(freeze_fx(out["world"][..., :3].astype(np.float32) / 255))
        wall = wall_frozen(out.pop("wall")); out = lift8(out, 1.06, 4, sat=1.35, gam=.84); out["wall"] = wall
        return out
    return B.kept("s34", make, deps=(_s34_build, _cam34, arm34, wall_frozen, shoulder, hall_plate, hall_light, freeze_fx, lift8, _s34_states), v=11)

def shot34(c, f, st):
    S = _s34_states(); lf = f - st["f0"]
    fs, fa = beat_frame(st, 0, 3327), beat_frame(st, 1, 3358)
    i = max(0, min(N34[0], f - 3319))                      # one sweep of 14 f, then the 10 f point up the arrow
    if f > 3356: i = N34[0] + max(0, min(N34[1], f - 3356))
    cs = [bnum(st, "marks", "c%d" % (j + 1), None) for j in range(3)]
    ar = bnum(st, "marks", "arrow", None)
    if cs[0] is None:
        cs = [min(1.0, max(0.0, (f - fs - j * 8) / 10)) for j in range(3)]; ar = min(1, max(0, (f - fa) / 16))
    Gm = G(); by = breath(lf, 80, 2)
    with cam(c, st):
        B.put(c, S["world"]); B.put(c, S["wall"])
        for j, key in enumerate(("suitcase", "wall", "zombie")):           # drawn behind the sweeping hand
            x, y, rx, ry = OBST34[key]
            if (cs[j] or 0) > 0: Gm.layer_circle(c, x, y, rx, ry, p=ease(min(1, cs[j])))
        if (ar or 0) > 0:
            Gm.layer_arrow(c, [(640, 1180), (470, 930), (400, 700), (420, 520), (560, 400), (540, 250)], p=ease(min(1, ar)))
        B.put(c, S["body_s" if f >= 3340 else "body"], dy=by); B.put(c, S["arm%d" % i], dy=by)

# ====================================================================== SHOT 35: among the crowd, every head turns to the gap
def _cam35():
    return G().Cam((-.6, 1.6, 17.0), (.9, 1.7, 30.0), f=950.0)
CROWD35 = [  # (look, x, y, r, rear yaw, turn yaw)  three-quarter rear (cheek, ear, hair) -> profile toward the gap upper right
    ("wall2", 222, 610, 122, -80, 45), (3, 440, 560, 126, 82, 40), (8, 656, 640, 130, 80, 42), (1, 856, 610, 118, -82, -45), (9, 372, 850, 142, -80, 45)]   # all whole inside the frame

def arms35(lk, x, y, r, y0, t, rd):
    """the near arm of each: the rust jacket's hand rises in surprise as she turns, the grey hoodie holds a phone, the coat grips her bag strap"""
    sg = 1 if y0 < 0 else -1; sh = "right" if sg > 0 else "left"; a = dict(sh=sh, hand=(x - 6 * sg, y + r * 2.95), bend=-.16 * sg, hr=r * .3)
    if lk == 9: a.update(hand=(x - r * lerp(.04, .5, t), y + r * lerp(2.95, 2.2, t)))
    if lk == 8: a.update(hold_under=lambda q, h: G().phone(q, h[0] + 4, h[1] - r * .38, r * .92, FL, rd, ang=8))
    if lk == 1:
        def strap(q, h):       # from under her hair, through her hand, to the bag on her hip
            for w_, cl in ((24, "#1a1210"), (13, "#5a3c28")): q.stroke([(x + r * .42, y + r * .8), (h[0], h[1]), (x - r * .3, y + r * 3.75)], w_, w_, cl, taper=(0, 0))
            bx, by, bw, bh = x - r * .28, y + r * 4.15, r * .58, r * .45
            form(q, poly([(bx - bw, by - bh), (bx + bw, by - bh), (bx + bw * .94, by + bh), (bx - bw * .94, by + bh)]), "#5a3c28", light=FL, shade="#2e1c12", core=.1, grad=.7, rim="#ffd8a0", rim_dir=rd, rim_px=4, ink=10, R=r * .3)
        a.update(hand=(x - 8, y + r * 2.4), hold_under=strap)
    return [a]

def _s35_build(on=("plate", "c0", "c1", "c2", "c3", "c4", "beanie"), turned=0.0):
    camr = _cam35(); sun = G().Hallway().exit_px(camr)
    bg = hall_plate(camr)
    layers = [(bg, {"blur": 2.0})]; planes = {}
    gap = (760, 380)
    bp = Plane()
    if "beanie" in on:          # Beanie Man's brick-red beanie in the gap beyond, small and soft
        G().person(bp, "beanie_hall", gap[0] - 20, gap[1] + 40, 46, -20, 0, SP(mouth="smile", lid=.4), FL, B.rim_dir_to(sun, 740, 420), ink=6, bottom=5)
    layers.append((bp, {"blur": 1.2})); planes["beanie"] = bp
    for j, (lk, x, y, r, y0, y1) in enumerate(CROWD35):
        q = Plane(); q.ink_k = 1.05; tag = "c%d" % j
        if tag in on:
            look = G().commuter(lk) if isinstance(lk, int) else lk
            rd = B.rim_dir_to(sun, x, y)
            yaw = lerp(y0, y1, turned); up = turned > .5
            sp = SP(mouth="o" if up else "flat", eyes="wide" if up else "open", brows="raised" if up else "calm", look=(.8 * turned, -.3 * turned))
            G().person(q, look, x, y, r, y0, 0, sp, FL, rd, ink=12, rim="#ffd8a0", bottom=(H + 60 - y) / r, head_yaw=yaw,
                       arms=arms35(lk, x, y, r, y0, turned, rd))
            B.backrim(q, sun, x, y, width=11)
        layers.append((q, {})); planes[tag] = q
    occl = np.clip(sum(q.a for q, _ in layers[1:]), 0, 1)
    Lp = hall_light(camr, extra=[(gap[0], gap[1], 260, (1, .82, .55), .45, 1.8)])
    return layers, Lp, occl, planes

N35 = 10
def _s35_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate", "beanie")), {"plate": "full"})]
        for j in range(5):
            for i in range(N35 + 1): jobs.append((dict(on=("plate", "c%d" % j), turned=ease(i / N35)), {"c%d_%d" % (j, i): ("c%d" % j, None)}))
        return lift8(B.bake(_s35_build, jobs, median=S33_MED, warm=.5), 1.06, 4, sat=1.4, gam=.84)
    return B.kept("s35", make, deps=(arms35, _s35_build, _cam35, hall_plate, hall_light, lift8, _s35_states), v=12, _l=1)

def shot35(c, f, st):
    S = _s35_states(); lf = f - st["f0"]
    order = [4, 0, 1, 2, 3]                                 # the wave: near-left first, then across toward the gap, 2 f apart, 10 f a head
    with cam(c, st):
        B.put(c, S["plate"])
        for j in range(5):
            i = max(0, min(N35, f - 3418 - 2 * order.index(j)))
            B.put(c, S["c%d_%d" % (j, i)], dy=breath(lf + j * 17, 90, 2.5))
        motes(c, f, (560, 150, 1000, 700), n=14, seed=35, src=(760, 380))

# ====================================================================== SHOT 36: low reveal, the shuffle has become a waltz
def _cam36():
    return G().Cam((.2, .95, 22.0), (0.0, 1.8, 34.0), f=950.0)

BN36, FW36 = (778, 540, 114), (388, 590, 114)              # Beanie Man and the follower
JOIN36 = (580, 640)                                        # their joined hands, raised between them

def _s36_build(on=("plate", "pack", "pair", "edges")):
    camr = _cam36(); sun = G().Hallway().exit_px(camr); Gm = G()
    bg = hall_plate(camr)
    kp, pr, ep = Plane(), Plane(), Plane(); kp.ink_k = pr.ink_k = 1.1; ep.ink_k = 1.05
    bx, by, br = BN36; fx, fy, fr = FW36; rdb, rdf = B.rim_dir_to(sun, bx, by), B.rim_dir_to(sun, fx, fy)
    if "pack" in on:             # the huge backpack on its own plane: it swings a beat late, its straps stay on his shoulders
        Gm.backpack(kp, fx, fy, fr, 46, FL, rdf, 12, "#ffd8a0", front=True); B.backrim(kp, sun, 540, 560, col="#ffd090", width=11, k=.7)
    if "pair" in on:             # the ballroom hold: one pair of hands joined and raised between them, the other hand on the partner
        fol, bn = Gm.LOOKS["follower"], dict(Gm.LOOKS["beanie_hall"], hat_col="#f23a20")     # this shot is graded darker than 8: the paint is a step lighter
        with without("backpack"):
            of = Gm.person(pr, fol, fx, fy, fr, 46, -6, SP(mouth="smile", mouth_w=1.6, lid=.4, brows="raised", look=(.6, -.15)), FL, rdf, ink=12, rim="#ffd8a0", bottom=(H + 60 - fy) / fr)
        ob = Gm.person(pr, bn, bx, by, br, -46, -6, SP(mouth="smile", mouth_w=1.6, lid=.4, brows="raised", look=(-.6, 0)), FL, rdb, ink=12, rim="#ffd8a0", bottom=(H + 60 - by) / br)
        shb = shoulder(bn, "left", bx, by, br, -46)
        # Beanie's other arm reaches across to the follower's waist
        Gm.sleeve(pr, (shb[0] + br * .3, shb[1] + br * .7), (fx + fr * .72, fy + fr * 3.3), bn, FL, rdb, br * .32, ink=12, bend=-.16, rim="#ffd8a0", torso=ob["bm"])
        # the joined hands: two sleeves rising to one point, the two balls pressed together
        Gm.sleeve(pr, shoulder(fol, "right", fx, fy, fr, 46), (JOIN36[0] - 20, JOIN36[1] + 5), fol, FL, rdf, fr * .3, ink=12, bend=.34, rim="#ffd8a0", torso=of["bm"])
        Gm.sleeve(pr, shb, (JOIN36[0] + 20, JOIN36[1] - 5), bn, FL, rdb, br * .3, ink=12, bend=-.34, rim="#ffd8a0", torso=ob["bm"])
        B.backrim(pr, sun, 540, 560, col="#ffd090", width=13, k=.8)
    if "edges" in on:            # two staring commuters low at the sides, no hats, chins clear of the caption line
        for (lk, x, y, r, yaw) in ((2, 178, 1136, 80, 40), (13, 900, 1132, 80, -40)):
            rd = B.rim_dir_to(sun, x, y)
            Gm.person(ep, dict(Gm.commuter(lk), hat=None), x, y, r, yaw, 6, SP(mouth="o", eyes="wide", brows="raised", look=(-.5 if x > 540 else .5, -.6)), FL, rd,
                      ink=12, rim="#ffd8a0", bottom=11.0)
    layers = [(bg, {"blur": 2.0}), (kp, {}), (pr, {}), (ep, {"blur": 1.0})]
    Lp = hall_light(camr, k=1.2, extra=[(540, 260, 420, (1, .8, .5), .35, 1.5)])
    Lp["rays"] = dict(mask=(bg.rgb.mean(axis=2) > .8).astype(np.float32), k=.4, length=.7, tint=(1, .82, .55))
    return layers, Lp, np.clip(kp.a + pr.a + ep.a, 0, 1), dict(pack=kp, pair=pr, edges=ep)

def _s36_states():
    def make():
        return lift8(B.bake(_s36_build, [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "pack")), {"pack": ("pack", None)}),
                                   (dict(on=("plate", "pair")), {"pair": ("pair", None)}), (dict(on=("plate", "edges")), {"edges": ("edges", None)})], median=S33_MED, warm=.5), 1.06, 4, sat=1.45, gam=.82)
    return B.kept("s36", make, deps=(_s36_build, _cam36, shoulder, hall_plate, hall_light, lift8, _s36_states), v=5)

def shot36(c, f, st):
    """no spin (Critic B1): the hold from the first frame to the last, one slow sway side to side; the calm is the joke"""
    S = _s36_states(); lf = f - st["f0"]; w = 2 * math.pi / 66
    s0, s1 = math.sin(w * lf), math.sin(w * (lf - 8))      # the pack follows 8 f late
    with cam(c, st):
        B.put(c, S["plate"])
        motes(c, f, (300, 80, 800, 900), n=20, seed=36, src=(540, 260), alpha=.7)
        c.save(); c.translate(540 + 18 * s0, 1920 + 22 - 5 * (1 - math.cos(2 * w * lf)) / 2); c.rotate(1.3 * s0); c.translate(-540, -1920)
        fx, fy, fr = FW36
        B.put_rot(c, S["pack"], 5.0 * (s1 - s0), fx, fy + fr)
        B.put(c, S["pair"]); c.restore()
        B.put(c, S["edges"], dy=breath(lf, 70, 2) + 6)

# ====================================================================== SHOT 38: sunset, high from the bus-stop roof, calm behind the Wall
def _cam38():
    return B.Cam((2.0, 3.4, -1.0), (2.0, 1.0, 9.0), f=1250.0, cx=540, cy=820)
SUN38 = (540, 290)
S38_MED = 52.0

def _s38_build(on=("plate", "planner", "wall"), blink=False):
    camr = _cam38(); sun = SUN38
    bg, info = plate_lamps(camr, "sunset", sun_at=sun, skip=("bus",))
    pp = Plane(); pp.ink_k = 1.1; wp = Plane(); wp.ink_k = 1.15
    if "planner" in on:
        hx, hy, r = 540, 560, 128; rd = B.rim_dir_to(sun, hx, hy)
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
        G().person(pp, "planner", hx, hy, r, -12, 18, SP(mouth="smile", lid=.38, look=(0, .45), eyes="closed" if blink else "open"), FL, rd, ink=12,
                         rim="#ffc8a0", bottom=(H + 60 - hy) / r, arms=[dict(sh="near", hand=(hx - r * .9, hy + r * 3.2), bend=.25, hr=r * .3, hold_under=cupf), dict(sh="right", hand=(hx + r * 1.2, hy + r * 3.1), bend=-.12, hr=r * .3)])
        B.backrim(pp, sun, hx, hy, col="#ffc8a0")
    if "wall" in on:
        trio_rear(wp, sun, 1080, 28, rim="#ffc8a0", k=.84, cx=524)
        wp.add(ellipse(730, 1390, 200, 130), "#9cc4ff", alpha=.14, blur=60)
    layers = [(bg, {"blur": 2.5}), (pp, {}), (wp, {})]
    Lp = B.street_light(info, "sunset", sun=sun)
    return layers, Lp, np.clip(pp.a + wp.a, 0, 1), dict(planner=pp, wall=wp)

def _s38_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "planner")), {"pl": ("planner", None)}),
                (dict(on=("plate", "planner"), blink=True), {"pl_b": ("planner", None)}), (dict(on=("plate", "wall")), {"wall": ("wall", None)})]
        return key_pop(B.bake(_s38_build, jobs, median=S38_MED, warm=.5), ('pl',))
    return B.kept("s38", make, deps=(plate_lamps, trio_rear, key_pop, _s38_build, _cam38, _s38_states), v=1)

def shot38(c, f, st):
    S = _s38_states(); lf = f - st["f0"]
    t = bnum(st, "layer", "soft", None)
    if t is None:
        fl = beat_frame(st, 0, 3740); t = ease((f - fl) / 20) if f >= fl else 0.0
    else: t = ease(min(1, max(0, t)))
    Gm = G()
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["pl_b" if blink_on(lf, (70,)) else "pl"], dy=bdy(st, "planner", breath(lf, 100, 2.5)))
        if t > 0:      # quiet: their steps and the gap that will open between friends 1 and 2, soft (60 %), eased, no pop
            Gm.layer_footprints(c, [(330, 1190), (370, 1115), (330, 1045), (372, 975)], p=t, size=30, alpha=.6)
            Gm.layer_circle(c, 350, 1085, 92, 145, p=t, alpha=.6, lw=8)
        B.put(c, S["wall"], dx=1.5 * math.sin(lf / 50 * math.pi), dy=bdy(st, "wall", breath(lf + 30, 100, 2)))
        motes(c, f, (200, 100, 880, 800), n=14, seed=38, src=SUN38)

# ====================================================================== SHOT 39: close profile against the sunset
def _cam39():
    return B.Cam((3.0, 1.6, 6.0), (2.2, 1.9, 30.0), f=1300.0, cx=540, cy=900)
SUN39 = (700, 320)

def _s39_build(on=("plate", "planner"), mood=0):
    camr = _cam39(); sun = SUN39
    bg, info = B.street_plate(camr, "sunset", sun_at=sun)
    wp = Plane()                       # the Wall ahead, soft and out of focus (left side of the frame)
    for look, x, y, yaw in (("wall1", 176, 760, -120), ("wall2", 305, 780, -130)):
        G().person(wp, look, x, y, 90, yaw, 0, SP(), FL, B.rim_dir_to(sun, x, y), ink=8, rim="#ffc8a0", bottom=6, foot_y=y + 90 * 7.2,
                   arms=[dict(sh="right", hand=(x + 95, y + 300), bend=-.15, hr=27)])
    pp = Plane(); pp.ink_k = 1.3
    if "planner" in on:
        hx, hy, r = 600, 640, 230; rd = B.rim_dir_to(sun, hx, hy)
        sp = [SP(mouth="flat", lid=.3, look=(-.6, 0)), SP(mouth="flat", lid=.45, look=(-.6, .1)), SP(mouth="smile", lid=.55, look=(-.6, .1))][mood]
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 14, r * .95, FL, rd)
        G().person(pp, "planner", hx, hy, r, -46, -2, sp, FL, rd, ink=15, rim="#ffc8a0", bottom=6.0,
                   arms=[dict(sh="near", hand=(hx - r * .95, hy + r * 2.1), bend=.35, hr=r * .3, hold_under=cupf), dict(sh="right", hand=(hx + r * 1.2, hy + r * 3.35), bend=-.1, hr=r * .3)])
        B.backrim(pp, sun, hx, hy, col="#ffc8a0", width=16, k=.8)
    layers = [(bg, {"blur": 6.0}), (wp, {"blur": 7.0}), (pp, {})]
    Lp = B.street_light(info, "sunset", sun=sun)
    return layers, Lp, np.clip(pp.a, 0, 1), dict(planner=pp)

def _s39_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"})]
        for m in range(3): jobs.append((dict(on=("plate", "planner"), mood=m), {"m%d" % m: ("planner", None)}))
        return key_pop(B.bake(_s39_build, jobs, median=S38_MED, warm=.5), ('m',))
    return B.kept("s39", make, deps=(key_pop, _s39_build, _cam39, _s39_states), v=1)

def shot39(c, f, st):
    S = _s39_states(); lf = f - st["f0"]
    b = bprog(st, "planner", "soft_smile")
    if b is None:
        fs = beat_frame(st, 0, 3827); b = min(1, max(0, (f - fs) / 12))
    m = 0 if b < .3 else (1 if b < .7 else 2)              # calm -> soft -> smile in three drawn steps
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["m%d" % m], dy=bdy(st, "planner", breath(lf, 110, 3)))
        motes(c, f, (500, 100, 1000, 700), n=14, seed=39, src=SUN39)

# ====================================================================== SHOT 40: between the friends, the gap opens and he comes through
def _cam40():
    return B.Cam((2.0, 1.6, 0.0), (2.0, 1.7, 30.0), f=1150.0, cx=540, cy=900)
SUN40 = (540, 300)

def _s40_build(on=("plate", "limbs", "planner", "f1", "f2"), blink=False, walk=0.0):
    camr = _cam40(); sun = SUN40
    bg, info = plate_lamps(camr, "sunset", sun_at=sun)
    planes = {}; layers = [(bg, {"blur": 3.0})]
    pp = Plane(); lp = Plane(); pp.ink_k = lp.ink_k = 1.1; hx, hy, r = 560, 620, 128; rd = B.rim_dir_to(sun, hx, hy)
    if "limbs" in on: walk_limbs(lp, hx, hy, r, 24, walk, 1560, sun, rim="#ffc8a0")
    layers.append((lp, {})); planes["limbs"] = lp
    if "planner" in on:
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
        with without("trousers"):
            G().person(pp, "planner", hx, hy, r, 24, -4, SP(mouth="smile", lid=.3, look=(.1, 0), eyes="closed" if blink else "open"), FL, rd, ink=12,
                       rim="#ffc8a0", bottom=10, arms=[dict(sh="near", hand=(hx + r * 1.0, hy + r * 2.5), bend=-.3, hr=r * .3, hold_under=cupf),
                             dict(sh="far", hand=(hx - r * 1.5, hy + r * 3.35), bend=.13, hr=r * .3, front=False)])
        B.backrim(pp, sun, hx, hy, col="#ffc8a0")
    layers.append((pp, {})); planes["planner"] = pp
    for tag, look, x, yaw in (("f1", "wall1", 196, -64), ("f2", "wall2", 868, 64)):
        q = Plane(); q.ink_k = 1.15
        if tag in on:
            rd = B.rim_dir_to(sun, x, 860)
            G().person(q, look, x, 860, 130, yaw, 4, SP(mouth="smile", lid=.3, look=(0, .5)), FL, rd, ink=14, rim="#ffc8a0", bottom=8.2,
                       arms=[dict(sh="right" if tag == "f1" else "left", hand=(x + (-6 if tag == "f1" else 6), 1275), bend=-.16 if tag == "f1" else .16, hr=41,
                                  hold_under=None if tag == "f1" else (lambda pl, h: G().phone(pl, h[0] + 6, h[1] - 52, 130, FL, rd, ang=8)))])
            B.backrim(q, sun, x, 860, col="#ffc8a0", width=12)
        layers.append((q, {})); planes[tag] = q
    Lp = B.street_light(info, "sunset", sun=sun)
    return layers, Lp, np.clip(sum(q.a for q, _ in layers[1:]), 0, 1), planes

def _s40_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "planner")), {"pl": ("planner", None)}),
                (dict(on=("plate", "planner"), blink=True), {"pl_b": ("planner", None)}),
                (dict(on=("plate", "f1")), {"f1": ("f1", None)}), (dict(on=("plate", "f2")), {"f2": ("f2", None)})]
        for i in range(NW): jobs.append((dict(on=("plate", "limbs"), walk=i / NW), {"lb%d" % i: ("limbs", None)}))
        return key_pop(B.bake(_s40_build, jobs, median=S38_MED, warm=.5), ('pl', 'lb'))
    return B.kept("s40", make, deps=(plate_lamps, key_pop, _s40_build, _cam40, walk_limbs, _s40_states), v=2)

def shot40(c, f, st):
    S = _s40_states(); lf = f - st["f0"]
    t = bprog(st, "wall", "parting"); br = bnum(st, "layer", "bright", None)
    if t is None:
        fp = beat_frame(st, 0, 3937); t = ease((f - fp) / 16) if f >= fp else 0.0; br = t
    else: t = min(1, t); br = min(1, max(0, br if br is not None else t))        # the beats are eased already: never twice
    Gm = G()
    with cam(c, st):
        B.put(c, S["plate"])
        Gm.layer_path(c, [(556, 1640), (548, 1790), (536, 1990)], p=1.0, alpha=.35 + .6 * br, lw=12, arrow=False)      # on the paving ahead of his feet, never behind his legs
        k = 1.0 + .06 * ease(lf / (st["f1"] - st["f0"]))   # he steps through toward us
        by = step_bob(lf, 4)
        floor_shadow(c, 560, 1566, 165)
        B.put_scaled(c, S["lb%d" % (lf % NW)], k, 560, 1300, dy=by * .35)
        B.put_scaled(c, S["pl_b" if blink_on(lf, (20,)) else "pl"], k, 560, 1300, dy=by)
        B.put(c, S["f1"], dx=26 * (1 - t), dy=breath(lf, 90, 2))
        B.put(c, S["f2"], dx=-26 * (1 - t), dy=breath(lf + 40, 90, 2))
        motes(c, f, (300, 100, 800, 800), n=14, seed=40, src=SUN40)

# ====================================================================== SHOT 41: low, the sun behind; the world slows, he does not
def _cam41():
    return B.Cam((2.3, .85, 0.0), (1.7, 2.0, 40.0), f=1150.0, cx=540, cy=1060)
SUN41 = (420, 360)
PASS41 = [(5, 226, 705, 72, 22), (16, 882, 735, 68, -24), (22, 372, 805, 54, 14)]   # every sole below the horizon (y 1100), every elbow inside the frame

P41, FOOT41 = (650, 600, 160), 1768
def _s41_build(on=("plate", "planner", "limbs", "arm", "join", "side"), walk=0.0, step=0.0, blink=False):
    camr = _cam41(); sun = SUN41
    bg, info = plate_lamps(camr, "sunset", sun_at=sun, skip=("bollards",))
    sp_, lp, pp = Plane(), Plane(), Plane(); sp_.ink_k = .95; lp.ink_k = pp.ink_k = 1.2
    for j, (i, x, y, r, yaw) in enumerate(sorted(PASS41, key=lambda q: q[3])):
        G().contact(bg, x, y + r * 6.3, r * 1.2, r * .25, alpha=.55)
        long_shadow(bg, x, y + r * 6.3, r * 1.6, 360, ang=92, alpha=.35)
        if "side" in on:
            rd = B.rim_dir_to(sun, x, y)
            G().person(sp_, G().commuter(i), x, y, r, yaw, -6, SP(mouth="flat", lid=.3, look=(-yaw / 40, .2)), FL, rd, ink=10, rim="#ffc8a0", bottom=5.0,
                       stride=step + j * .27, foot_y=y + r * 6.3,
                       arms=[dict(sh=sd, hand=(x + sg * r * 1.02, y + r * (3.05 + .16 * sg * math.cos(2 * math.pi * (step + j * .27)))), bend=-.13 * sg, hr=r * .3) for sd, sg in (("left", -1), ("right", 1))])
            B.backrim(sp_, sun, x, y, col="#ffc8a0", width=8)
    hx, hy, r = P41; rd = B.rim_dir_to(sun, hx, hy)
    long_shadow(bg, hx, 1780, 420, 300, ang=92, alpha=.5)
    if "limbs" in on: walk_limbs(lp, hx, hy, r, -26, walk, FOOT41, sun, rim="#ffc8a0", width=12, k=.8)
    if "planner" in on:
        def body():
            cupf = lambda q, h: G().cup(q, h[0], h[1] - 10, r * .95, FL, rd)
            with without("trousers"):
                G().person(pp, "planner", hx, hy, r, -26, -14, SP(mouth="smile", lid=.28, look=(-.2, -.1), eyes="closed" if blink else "open"), FL, rd,
                           ink=13, rim="#ffc8a0", bottom=8.9, arms=[dict(sh="near", hand=(hx - r * 1.05, hy + r * 2.3), bend=.35, hr=r * .32, hold_under=cupf)])
            B.backrim(pp, sun, hx, hy, col="#ffc8a0", width=12, k=.8)
            return pp
        pp = once(("s41", blink), body)
    am, jn = Plane(), Plane(); am.ink_k = jn.ink_k = 1.2
    if "arm" in on: walk_arm(am, None, hx, hy, r, -26, walk, sun, rim="#ffc8a0")
    if "join" in on: walk_arm(None, jn, hx, hy, r, -26, walk, sun, rim="#ffc8a0")
    layers = [(bg, {"blur": 2.0}), (sp_, {"blur": .8}), (am, {}), (lp, {}), (pp, {}), (jn, {})]
    Lp = B.street_light(info, "sunset", sun=sun, glow_k=1.1)
    return layers, Lp, np.clip(pp.a + sp_.a + lp.a + am.a, 0, 1), dict(side=sp_, limbs=lp, planner=pp, arm=am, join=jn)

N41 = 42
def _s41_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}),
                (dict(on=("plate", "planner")), {"pl": ("planner", None)}), (dict(on=("plate", "planner"), blink=True), {"pl_b": ("planner", None)})]
        for i in range(NW):
            jobs.append((dict(on=("plate", "limbs", "arm"), walk=i / NW), {"lb%d" % i: ("limbs", None), "am%d" % i: ("arm", None)}))
            jobs.append((dict(on=("plate", "planner", "join"), walk=i / NW), {"jn%d" % i: ("join", None)}))
        for i in range(N41): jobs.append((dict(on=("plate", "side"), step=i / N41), {"sd%d" % i: ("side", None)}))
        return key_pop(B.bake(_s41_build, jobs, median=S38_MED, warm=.5), ('pl', 'am', 'jn', 'lb'))
    return B.kept("s41", make, deps=(plate_lamps, key_pop, _s41_build, _cam41, walk_limbs, walk_arm, shoulder, long_shadow, _s41_states), v=2)

def shot41(c, f, st):
    S = _s41_states(); lf = f - st["f0"]
    cs = bnum(st, "crowd", "phase", None)                  # the passers-by's step clock (the beats slow it); he keeps his stride
    if cs is None:
        fs = beat_frame(st, 0, 4041) - st["f0"]
        cs = lf if lf <= fs else fs + (lf - fs) * .5
    by = step_bob(lf)
    with cam(c, st):
        B.put(c, S["plate"])
        B.put(c, S["sd%d" % (int(cs) % N41)], dy=2 * math.cos(4 * math.pi * cs / N41))
        B.put(c, S["am%d" % (lf % NW)], dy=by); B.put(c, S["lb%d" % (lf % NW)], dy=by * .35)
        B.put(c, S["pl_b" if blink_on(lf, (40, 120)) else "pl"], dy=by); B.put(c, S["jn%d" % (lf % NW)], dy=by)
        motes(c, f, (150, 150, 800, 1100), n=16, seed=41, src=SUN41)

# ====================================================================== SHOT 42: high over the follower's shoulder, the friend far ahead
def _cam42():
    return B.Cam((2.6, 2.3, 0.0), (1.6, .9, 18.0), f=1200.0, cx=540, cy=760)
SUN42 = (640, 300)

FW42, PL42 = (506, 1000, 160), (775, 690, 46)               # the whole man, pack and sleeve inside the frame; his friend in the gap before his hand
LAMP42 = 5.7                                               # the near lamp stands left of his head, never growing out of it
def arm42(t):
    """the follower's near arm from hanging (t 0) to "wait!" (t 1): an arc about the shoulder, forward and up toward his friend. The
    shoulder sits out on the side of the puffer so the sleeve passes in front of the chin, never over the mouth"""
    S = shoulder("follower", "right", *FW42, 50); S = (S[0] + 44, S[1] + 36); a = math.radians(lerp(76, -44, t)); ln = lerp(288, 272, t)
    return S, (S[0] + ln * math.cos(a), S[1] + ln * math.sin(a))

def _s42_build(on=("plate", "planner", "follower", "arm"), t=0.0, walk=0.0):
    camr = _cam42(); sun = SUN42
    z0 = B.LAMPS_Z; B.LAMPS_Z = [LAMP42] + list(z0[1:])
    try: bg, info = B.street_plate(camr, "last", sun_at=sun)
    finally: B.LAMPS_Z = z0
    pp, fp, ap = Plane(), Plane(), Plane(); pp.ink_k = .8; fp.ink_k = ap.ink_k = 1.25
    hx, hy, r = PL42; rd = B.rim_dir_to(sun, hx, hy)
    if "planner" in on:          # far ahead, three-quarter rear, quiff and rust collar, cup raised, walking away
        cupf = lambda q, h: G().cup(q, h[0], h[1] - 4, r * .95, FL, rd)
        G().person(pp, "planner", hx, hy, r, 140, 6, SP(), FL, rd, ink=6, rim="#ffc8a0", bottom=5.0, stride=walk, foot_y=hy + r * 6.2,
                   arms=[dict(sh="right", hand=(hx + r * 1.3, hy + r * 1.2), bend=-.5, hr=r * .32, hold_under=cupf)])
        B.backrim(pp, sun, hx, hy, col="#ffc8a0", width=4)
    hx, hy, r = FW42; rd = B.rim_dir_to(sun, hx, hy)
    if "follower" in on:         # three-quarter toward the far planner: eye, raised brow, open puffing mouth, earbud, pack and straps
        G().person(fp, "follower", hx, hy, r, 50, 10, SP(mouth="open", eyes="wide", brows="raised", look=(.75, -.45)), FL, rd, ink=15, rim="#ffc8a0", bottom=(H + 60 - hy) / r,
                   arms=[dict(sh="left", hand=(hx - r * 1.72, hy + r * 3.45), bend=.14, hr=r * .36)])
        B.backrim(fp, sun, hx, hy, col="#ffc8a0", width=14)
    if "arm" in on:
        S, h = arm42(t)
        G().sleeve(ap, S, h, G().LOOKS["follower"], FL, rd, r * .31, ink=15, bend=lerp(-.14, .1, t), rim="#ffc8a0", torso=G().body_mask("follower", hx, hy, r, 50))
    layers = [(bg, {"blur": 1.5}), (pp, {"blur": .8}), (fp, {"blur": 1.0}), (ap, {"blur": 1.0})]
    Lp = B.street_light(info, "last", sun=sun)
    return layers, Lp, np.clip(pp.a + fp.a + ap.a, 0, 1), dict(planner=pp, follower=fp, arm=ap)

N42, NP42 = 13, 32
def _s42_states():
    def make():
        jobs = [(dict(), {"key": "full"}), (dict(on=("plate",)), {"plate": "full"}), (dict(on=("plate", "follower")), {"fw": ("follower", None)})]
        for i in range(N42 + 1): jobs.append((dict(on=("plate", "follower", "arm"), t=ease(i / N42)), {"arm%d" % i: ("arm", None)}))
        for i in range(NP42): jobs.append((dict(on=("plate", "planner"), walk=i / NP42), {"pl%d" % i: ("planner", None)}))
        return B.bake(_s42_build, jobs, median=S1_MED, warm=.5)
    return B.kept("s42", make, deps=(_s42_build, _cam42, arm42, shoulder, _s42_states), v=3)

def shot42(c, f, st):
    S = _s42_states(); lf = f - st["f0"]
    i = max(0, min(N42, f - 4148))                         # the "wait" arm rises 4148-4161, one drawing a frame
    bob = 5 * math.cos(2 * math.pi * lf / 20); wave = 3.0 * math.sin((f - 4161) / 9) * ease(min(1, (f - 4161) / 10)) if f > 4161 else 0.0
    sh = arm42(0)[0]; foot = PL42[1] + PL42[2] * 6.2
    with cam(c, st):
        B.put(c, S["plate"])
        k = 1 - .12 * lf / (st["f1"] - st["f0"])
        floor_shadow(c, PL42[0], foot, 62 * k, k=.2, col=0x90140A06, blur=10)
        B.put_scaled(c, S["pl%d" % (lf % NP42)], k, PL42[0], foot)     # pulling away
        B.put(c, S["fw"], dy=bob); B.put_rot(c, S["arm%d" % i], wave, sh[0], sh[1], dy=bob)
        if f >= 4156: G().bang(c, 516, 768 + bob, s=100, p=B.pop_k(f, 4155, 8))           # his own "!", over his own head
        motes(c, f, (300, 150, 1000, 900), n=14, seed=42, src=SUN42)

# ====================================================================== SHOT 43: frame 1 again at last light, ten steps ahead
def _s43_prints(camr=None):
    """ten cyan footprints on the open paving left of the planner: from the follower's feet (205, 1237) toward the lens"""
    pts = []
    for k in range(10):
        u = (k + .5) / 10; e = u ** 1.6
        pts.append((235 - 60 * e + (16 if k % 2 else -16) * (.5 + e), 1262 + 590 * e))
    return pts

def shot43(c, f, st):
    S = _s1_states("last"); lf = f - st["f0"]; by = step_bob(lf)
    ig, isp = f - 4247, f - 4262                           # the glance back over 10 f, then back round into the sip over 14 f
    k = "sp%d" % min(NS, isp) if isp >= 1 else ("gl%d" % min(NG, ig) if ig >= 1 else ("pl_b" if blink_on(lf, (8,)) else "pl"))
    with cam(c, st):
        B.put(c, S["plate"])
        pts = _s43_prints(_cam1())
        sizes = [18 + 34 * (k_ / 9) ** 1.4 for k_ in range(10)]
        G().layer_footprints(c, pts, p=1.0, size=30, sizes=sizes, alpha=.9, squash=.5)
        B.put(c, S["fw%d" % (lf % 24)], dy=3 * math.cos(4 * math.pi * lf / 24))
        B.put(c, S["am%d" % (lf % NW)], dy=by); B.put(c, S["lb%d" % (lf % NW)], dy=by * .35)
        B.put(c, S[k], dy=by); B.put(c, S["jn%d" % (lf % NW)], dy=by)
        motes(c, f, (120, 300, 760, 1200), n=16, seed=43, src=SUN1)


SHOTS = {"1": shot1, "2": shot2, "3": shot3, "4": shot4, "5": shot5, "6": shot6, "7": shot7, "33": shot33, "34": shot34, "35": shot35, "36": shot36, "38": shot38, "39": shot39, "40": shot40, "41": shot41, "42": shot42, "43": shot43}

# ---------------------------------------------------------------------- preview
def _preview(sid, lfs):
    import json as _j
    sl = _j.load(open(os.path.join(ROOT, "shotlist_full.json")))
    sh = [s for s in sl["shots"] if str(s["id"]) == str(sid)][0]
    os.makedirs(os.path.join(ROOT, "work", "B"), exist_ok=True)
    for lf in lfs:
        f = sh["f0"] + lf
        st = dict(id=sh["id"], lf=lf, f0=sh["f0"], f1=sh["f1"], shot=sh, beats=False, camera={}, shake=(0, 0), actors={}, overlays={})
        surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[str(sid)](c, f, st)
        img = surf.makeImageSnapshot().toarray()
        cv2.imwrite(os.path.join(ROOT, "work", "B", "s%s_%03d.png" % (sid, lf)), img[..., :3] if img.shape[2] == 4 else img)

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        _preview(sys.argv[2], [int(x) for x in sys.argv[3:]] or [0])
