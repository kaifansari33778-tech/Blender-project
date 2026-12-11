"""shots_B.py - Artist B: two_frogs shots 12-21 and 25-29, v4 (the approved v4b drawn frogs and the v6 earthen pit, from A's
kit_v4; nothing of the old cast_B frogs or pit paintings is used).

Place first (a kept pit plate for the shot's camera and hour), then the frogs (kept kit sprites, placed per frame), then the pit's
front layer (lip ring, root bridge), the live bits (splash, bubbles, a drop); captions are the renderer's.
The drawing on screen comes from st["actors"][id]: 'drawing', or 'drawing_b' once the beats' blend >= .5.
Extra poses (crouch, wave, reach) are in poses_B.py (a wrapper on A's rig; A's poses are untouched).
Cameras (kit presets): FLOOR (12, 13, 17), WALL (14, 18, 20, 26: the far wall from the floor, the frog small against its height),
LOW (15, mud level), TOP (16, 21, close over the puddle), LOOKUP (19, 25, 28a), LIP (27, just under the lip), OUT (28b, from outside
across the opening to the sun on the rim line), FOREST (29).
"""
import sys, os, math, contextlib
import numpy as np, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import kit_v4 as KV
import frog2d as G
import pit_v5 as V5
import poses_B                                  # noqa: F401  (installs the b_ poses)
from pit_v6 import wallp, R, D

W, H = 1080, 1920
VER = "4"
INK = G.INKP

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(t): t = clamp(t); return 1 - (1 - t) ** 2
def ease_in(t): t = clamp(t); return t * t
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ====================================================================== per-frame helpers
def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

def cur(st, actor, default=None):
    """the drawing on screen: drawing_b once the beats' blend passes .5, else drawing"""
    a = act(st, actor)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]

@contextlib.contextmanager
def cam(c, st):
    """the shot camera: the beats' slow push / pull (scenelib.camera)"""
    import scenelib as L
    c.save()
    try:
        with L.camera(c, st):
            yield
    finally:
        c.restore()

# the hour: the story sun of each shot (shot list state "sun") and where the disc sits in the opening (it sinks shot by shot)
SUN = {12: 9, 13: 9, 14: 8, 15: 8, 16: 8, 17: 8, 18: 7, 19: 7, 20: 7, 21: 7, 25: 4, 26: 3, 27: 3, 28: 0, 29: -1}
def sun_xy(sid, y0=150):
    k = (9 - SUN[sid]) / 9.0
    return (700 + 60 * k, y0 + 140 * k)

def put(c, sp, x, y, alpha=1.0, scale=1.0, rot=0.0, flip=False):
    if rot:
        c.save(); c.translate(x, y); c.rotate(rot); KV.put(c, sp, 0, 0, alpha, scale, flip); c.restore()
    else:
        KV.put(c, sp, x, y, alpha, scale, flip)

def wscale(cm, P, kind="frog2"):
    return cm.scale(np.asarray(P, float)) * KV.FROG_K * KV.SIZE.get(kind, 1.0)

def snap_s(s): return round(s / 4.0) * 4.0       # sprite sizes on a 4 px grid: a moving frog reuses a few kept drawings

def floor_shadow(c, cm, x, z, r=.75, k=150, y=0.005):
    sh = cm.poly([np.array([x + r * math.cos(t), y, z + r * .67 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 40)])
    if sh: c.drawPath(sh, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 16, k)))

def wall_shadow(c, cm, P, r=.55, k=120):
    """a soft contact patch on the far wall behind a frog stuck to it"""
    th = math.atan2(P[0], P[2]); pts = [wallp(th + r / R * math.cos(t), P[1] + r * .8 * math.sin(t), R - .01) for t in np.linspace(0, 2 * math.pi, 40)]
    sh = cm.poly(pts)
    if sh: c.drawPath(sh, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 16, k)))

def mud_ring(c, x, y, rx, ry, a=1.0):
    """the mud closing round a sunk frog: an inked rim with a wet top line"""
    o = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)
    c.drawOval(o, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(6, ry * .35), Color=skia.Color(58, 40, 40, int(255 * a))))
    c.drawOval(o, G.stroke(INK, 5))
    c.drawArc(skia.Rect.MakeLTRB(x - rx * .8, y - ry * .9, x + rx * .8, y + ry * .5), 200, 60, False, G.stroke("#e8c8a0", 3))

def ripples(c, x, y, rx, ry, t, n=3):
    for i in range(n):
        u = (t + i / n) % 1.0
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=skia.Color(240, 210, 170, int(150 * (1 - u))))
        c.drawOval(skia.Rect.MakeLTRB(x - rx * (1 + u), y - ry * (1 + u), x + rx * (1 + u), y + ry * (1 + u)), p)

def bubble(c, x, y, r):
    c.drawCircle(x, y, r, G.fill("#5a4a4a", 200)); c.drawCircle(x, y, r, G.stroke(INK, 3.5))
    c.drawCircle(x - r * .35, y - r * .35, r * .25, G.fill("#ffffff", 220))

def pop(c, x, y, u):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=skia.Color(255, 230, 190, int(255 * (1 - u))))
    for q in range(6):
        a = q * math.pi / 3; r0 = 16 + u * 26
        c.drawLine(x + math.cos(a) * r0, y + math.sin(a) * r0, x + math.cos(a) * (r0 + 12), y + math.sin(a) * (r0 + 12), p)

def splash(c, x, y, sp, k=1.0, seed=14):
    """mud clods thrown up from a landing, inked"""
    r = np.random.default_rng(seed)
    for i in range(11):
        vx, vy = r.uniform(-300, 300) * k, r.uniform(380, 760) * k
        xx = x + vx * sp; yy = y - vy * sp + 900 * k * sp * sp
        rr = r.uniform(7, 15) * k * (1 - .35 * sp)
        c.drawCircle(xx, yy, rr, G.fill("#4a3436")); c.drawCircle(xx, yy, rr, G.stroke(INK, 3))
        c.drawCircle(xx - rr * .3, yy - rr * .35, rr * .3, G.fill("#e8c098", 200))

def drop(c, x, y, a=1.0):
    p = skia.Path(); p.moveTo(x, y - 12); p.cubicTo(x + 8, y - 2, x + 7, y + 8, x, y + 8); p.cubicTo(x - 7, y + 8, x - 8, y - 2, x, y - 12)
    c.drawPath(p, G.fill("#bfe4ff", int(230 * a))); c.drawPath(p, G.stroke(INK, 3)); c.drawCircle(x - 2, y + 1, 2.2, G.fill("#ffffff", int(240 * a)))

def glint(c, x, y, r, a):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .98, .88, .95 * a))
    for ang in (0, 90):
        c.save(); c.translate(x, y); c.rotate(ang + 15)
        path = skia.Path(); path.moveTo(-r, 0); path.quadTo(0, r * .12, r, 0); path.quadTo(0, -r * .12, -r, 0); c.drawPath(path, p); c.restore()

def jaw_face(base, a, sac_key=None, **over):
    """a shouting crowd face whose mouth follows the beats' jaw loop"""
    f = KV.face_of(base, **over)
    j = a.get("jaw")
    if j is not None: f["open"] = clamp(.25 + .75 * float(j))
    return f

def crowd_row(c, pl, f, st, xs, kinds, faces, sacs=None, ups=None, look=(0, -.9), dys=None, ks=None):
    a = act(st, "crowd")
    mem = []
    for i, (x, k) in enumerate(zip(xs, kinds)):
        fc = faces[i] if isinstance(faces, (list, tuple)) else faces
        fd = jaw_face(fc, a, look=look) if isinstance(fc, str) else fc
        m = dict(kind=k, x=x, face=fd, sac=(sacs[i] if sacs else 0.0), up=(ups[i] if ups else 1.0))
        if dys: m["dy"] = dys[i]
        if ks: m["k"] = ks[i]
        mem.append(m)
    return KV.crowd(c, pl, mem)

# ====================================================================== cameras and plates
def CAM_FLOOR(): return KV.cam_floor(h=.4, tilt=10, f=600, back=-2.4, cy=1110)    # low and close: a frog at z -.5 is ~45 % wide, feet y ~1240, rim y ~340
def CAM_FLOOR2(): return CAM_FLOOR()
def CAM_WALL(): return KV.cam_floor(h=2.0, tilt=20, f=900, back=-2.7, cy=960)     # the far rim a wide arc at y ~420, the wall foot at ~1700
BIG = 1.35                                                                       # wall shots: the frog drawn bigger than true scale so his face reads

def lift(c, y0=760, warm=(560, 1500)):
    """the lower frame lifted from near-black to a readable dusky violet-brown, with the warm bounce from the opening on the floor
    (drawn on the plate, under the figures)"""
    p = skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, y0), skia.Point(0, H)], [skia.Color(0, 0, 0, 0), skia.Color(54, 34, 46, 255), skia.Color(62, 40, 44, 255)], [0, .45, 1]))
    c.drawRect(skia.Rect.MakeLTRB(0, y0, W, H), p)
    q = skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial(
        skia.Point(*warm), 620, [skia.Color(120, 70, 34, 255), skia.Color(64, 36, 22, 255), skia.Color(0, 0, 0, 255)], [0, .45, 1]))
    c.drawRect(skia.Rect.MakeLTRB(0, warm[1] - 640, W, H), q)

def near_floor(c, seed, y0=1560):
    """the near mud in the floor views: a gold puddle catching the opening, leaves, pebbles, a stone (kit props)"""
    r = np.random.default_rng(seed)
    pud = G.ell_path(r.uniform(260, 820), r.uniform(y0 + 160, y0 + 260), 190, 40, 0)
    c.drawPath(pud, G.fill("#e8b460")); c.save(); c.clipPath(pud, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0 + 120), skia.Point(0, y0 + 300)],
               [G.C("#ffe0a0"), G.C("#c07a40")]))); c.restore(); c.drawPath(pud, G.stroke(INK, 5))
    b = pud.getBounds(); c.drawLine(b.left() + 50, b.centerY() - 8, b.left() + 170, b.centerY() - 8, G.stroke("#fff4d8", 4))
    for i in range(7):
        V5.falling_leaf(c, r.uniform(40, 1040), r.uniform(y0 + 40, H - 30), r.uniform(0, 360), r.uniform(34, 60),
                        ["#c8782c", "#a85a2a", "#c89a3a", "#d6a83a"][i % 4], streak=False)
    for i in range(5): V5.stone(c, r.uniform(60, 1020), r.uniform(y0 + 80, H - 60), r.uniform(14, 30), int(seed) + i)
    V5.stone(c, r.choice([120, 950]), r.uniform(y0 + 280, y0 + 400), 52, int(seed) + 9)
def CAM_LOW(): return KV.cam_elev((.25, .55, -1.05), 6, 980)
def CAM_TOP(): return KV.cam_elev((.25, 2.3, .7), -84, 980)
def CAM_LOOKUP(): return KV.cam_lookup()

def plate(sid, cm, bridge=True, y0=150, **kw):
    return KV.pit_plate(cm, SUN[sid], sun_xy=sun_xy(sid, y0), bridge=bridge, **kw)

# ====================================================================== SHOT 12: frog 1 on the floor looks up at the jeering row

ROW5 = (("c5", 330), ("c3", 440), ("c1", 545), ("c4", 650), ("c6", 750))
def s12(c, f, st):
    cm = CAM_FLOOR(); pl = plate(12, cm, bridge=False)
    up = cur(st, "frog1", "crouch_34R") == "look_up"
    a = act(st, "frog1"); br = 1 + .012 * math.sin((f - 1140) / 90.0 * 2 * math.pi)
    with cam(c, st):
        pl.draw_back(c); lift(c); near_floor(c, 12)
        KV.set_time(SUN[12])
        crowd_row(c, pl, f, st, [x for k, x in ROW5], [k for k, x in ROW5], "shout", sacs=[0, 0, 1.0, 0, 0])
        face = KV.face_of("tired", look=(.15, .9), lid=.42) if up else KV.face_of("tired", look=(.2, -.2))
        floor_shadow(c, cm, 0, -.5)
        P = np.array([0, 0, -.5]); p = cm.P(P)
        sp = KV.frog_sprite("frog1", snap_s(wscale(cm, P, "frog1")), pose="b_crouch:.6", yaw=-22, pitch=6, face=face)
        put(c, sp, p[0], p[1] + float(a.get("dy", 0.0) or 0.0), scale=br)

# ====================================================================== SHOT 13: frog 1 nods along with the row; frog 2 watches him

def s13(c, f, st):
    cm = CAM_FLOOR2(); pl = plate(13, cm, bridge=False)
    crowd_dn = cur(st, "crowd", "row_far_nod") == "row_far_nod_down"
    nod = cur(st, "frog1", "face_up_34") == "nod_agree"
    f2b = cur(st, "frog2", "sit_34L") == "look_at_f1"
    with cam(c, st):
        pl.draw_back(c); lift(c); near_floor(c, 13); KV.set_time(SUN[13])
        nd = 10 * (.5 + .5 * math.sin((f - 1247) / 14.0 * 2 * math.pi)) if crowd_dn else 0.0
        crowd_row(c, pl, f, st, [x for k, x in ROW5], [k for k, x in ROW5], "jeer", sacs=[0, 0, 1.0, 0, 0],
                  look=(0, -.9), dys=[nd] * 5)
        # frog 2 (right, a little behind) watches; frog 1 (left) nods with the row
        P2 = np.array([.95, 0, 0.0]); p2 = cm.P(P2); floor_shadow(c, cm, .95, 0.0)
        f2 = KV.face_of("calm", look=(-.85, .05), lid=.3) if f2b else KV.face_of("calm", look=(-.1, .8))
        put(c, KV.frog_sprite("frog2", snap_s(wscale(cm, P2)), yaw=-34 if f2b else -18, pitch=6, face=f2), p2[0], p2[1])
        P1 = np.array([-.95, 0, -.2]); p1 = cm.P(P1); floor_shadow(c, cm, -.95, -.2)
        if nod:
            t = f - 1291; dn = .5 - .5 * math.cos(t / 16.0 * 2 * math.pi)
            f1 = KV.face_of("tired", look=(.1, lerp(.7, -.2, dn)), lid=lerp(.4, .6, dn)); dy = 10 * dn
        else:
            f1 = KV.face_of("tired", look=(.1, .85), lid=.38); dy = 0
        put(c, KV.frog_sprite("frog1", snap_s(wscale(cm, P1, "frog1")), yaw=24, pitch=6, face=f1), p1[0], p1[1] + dy)

# ====================================================================== SHOT 14: frog 1's weak jump folds; he drops into the mud

P14 = np.array([.25, 0, 1.05])                 # the puddle
F14 = np.array([.3, 0, 1.9])                  # the floor at the far wall's foot (the wall shots)
def s14(c, f, st):
    cm = CAM_WALL(); pl = plate(14, cm)
    folded = cur(st, "frog1", "jump_top_profileL") == "abort_fold"
    with cam(c, st):
        pl.draw_back(c); lift(c); KV.set_time(SUN[14])
        g = cm.P(F14)
        if not folded:                           # hanging at the top of a weak hop, 1.1 units up the far wall's foot
            u = clamp((f - 1364) / 31.0)
            P = np.array([.55 - .25 * u, 2.1 + .15 * math.sin(u * math.pi), 2.45]); p = cm.P(P)
            floor_shadow(c, cm, P[0], P[2], k=90)
            sp = KV.frog_sprite("frog1", snap_s(wscale(cm, P, "frog1") * BIG), pose="jump", yaw=-90, pitch=4, roll=-18, face="strained")
            put(c, sp, p[0], p[1])
        else:                                    # he gives up mid-air: folds flat and drops into the puddle
            u = clamp((f - 1395) / 14.0)
            y = lerp(2.15, 0.0, ease_in(u))
            P = np.array([lerp(.3, F14[0], u), y, lerp(2.45, F14[2], u)]); p = cm.P(P)
            if u >= 1: floor_shadow(c, cm, F14[0], F14[2], k=120)
            sp = KV.frog_sprite("frog1", snap_s(wscale(cm, P, "frog1") * BIG), pose="flat", yaw=10, pitch=18, face="weary")
            put(c, sp, p[0], p[1] + (8 if u >= 1 else 0))
            if u >= 1:
                t = (f - 1409) / 18.0
                if t < 1: splash(c, g[0], g[1], t, k=.8)
                ripples(c, g[0], g[1] + 4, 130, 28, (f - 1409) / 40.0)

# ====================================================================== SHOT 15: mud level - he sinks into the puddle like a hot bath

def s15(c, f, st):
    cm = CAM_LOW(); pl = plate(15, cm)
    chin = cur(st, "frog1", "sink_belly") == "sink_chin"
    a = act(st, "frog1")
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[15])
        P = P14; p = cm.P(P); s = snap_s(wscale(cm, P, "frog1"))
        face = KV.face_of("tired", lid=.72 if chin else .55, look=(0, -.1), corners=.2, mouth="smile")
        sp = KV.frog_sprite("frog1", s, yaw=8, pitch=4, face=face)
        inf = sp.at(p[0], p[1]); hy = inf["head"][1]; hr = inf["head_r"]
        t = clamp((f - 1469) / 24.0) if chin else 0.0
        k0 = clamp((f - 1433) / 30.0)
        mud_y = lerp(p[1] - s * .35, p[1] - s * .62, ease_out(k0)) if not chin else lerp(p[1] - s * .62, hy + hr * .55, ease(t))
        sink = (p[1] - mud_y) * .35                       # he slides down as the mud climbs him
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, mud_y)); put(c, sp, p[0], p[1] + sink); c.restore()
        mud_ring(c, p[0], mud_y, s * .95, s * .16)
        ripples(c, p[0], mud_y, s * .95, s * .16, (f - 1433) / 60.0, 2)
        b = a.get("bubble")
        if b is not None:
            u = float(b)
            if 0 < u < 1: bubble(c, p[0] + s * .25, mud_y - 30 - 90 * ease_out(u), 8 + 18 * ease_out(u))
            elif u >= 1 and 0 <= f - 1513 < 8: pop(c, p[0] + s * .25, mud_y - 120, (f - 1513) / 8.0)

# ====================================================================== SHOT 16: top-down macro - the eyes sink, a leaf lands on him

LEAF16 = (560, 820)
def s16(c, f, st):
    cm = CAM_TOP(); pl = plate(16, cm)
    sunk = cur(st, "frog1", "head_topdown_open") == "eyes_retract"
    lf = act(st, "leaf"); d = cur(st, "leaf", None)
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[16])
        p = cm.P(P14); s = snap_s(wscale(cm, P14, "frog1") * 1.0)
        t = clamp((f - 1535) / 30.0) if sunk else 0.0
        face = KV.face_of("tired", lid=lerp(.55, 1.0, ease(t)), look=(0, 0))
        sp = KV.frog_sprite("frog1", s, yaw=0, pitch=80, face=face)
        inf = sp.at(p[0], p[1]); hx, hy = inf["head"]; hr = inf["head_r"]
        rx, ry = hr * lerp(1.25, 1.12, t), hr * lerp(1.15, .95, t)
        clip = skia.Path(); clip.addOval(skia.Rect.MakeLTRB(hx - rx, hy - ry, hx + rx, hy + ry))
        c.save(); c.clipPath(clip, doAntiAlias=True); put(c, sp, p[0], p[1] + hr * .25 * ease(t)); c.restore()
        mud_ring(c, hx, hy, rx, ry)
        ripples(c, hx, hy, rx * 1.1, ry * 1.1, (f - 1520) / 70.0, 2)
        mp = act(st, "frog1").get("mudpop")
        if mp is not None and 0 < float(mp) < 1:
            u = float(mp)
            if u < .8: bubble(c, hx + rx * 1.7, hy + ry * 1.2, 6 + 16 * u / .8)
            else: pop(c, hx + rx * 1.7, hy + ry * 1.2, (u - .8) / .2)
        if d in ("tumble_a", "tumble_b", "land_on_f1"):
            dx = float(lf.get("dx", 0.0) or 0.0); dy = float(lf.get("dy", 0.0) or 0.0)
            ang = 30 * math.sin((f - 1520) / 9.0) if d != "land_on_f1" else 12
            x, y = hx + dx, hy + dy
            if d == "land_on_f1": x, y = hx + 10, hy - 6
            V5.falling_leaf(c, x, y, ang, hr * 2.2, "#d8842c", streak=False)

# ====================================================================== SHOT 17: frog 2 on the floor, looks up and waves to the row

WAVE17 = 1723
def s17(c, f, st):
    cm = CAM_FLOOR(); pl = plate(17, cm, bridge=False)
    d = cur(st, "frog2", "crouch_34R")
    t = f - WAVE17
    with cam(c, st):
        pl.draw_back(c); lift(c); near_floor(c, 17); KV.set_time(SUN[17])
        stall = 0 <= t < 12
        faces = ["wide" if stall else "shout"] * 5
        crowd_row(c, pl, f, st, [x for k, x in ROW5], [k for k, x in ROW5], [KV.face_of("wide", look=(0, -.9))] * 5 if stall else "shout",
                  sacs=[0, 0, 1.0, 0, 0])
        P = np.array([.05, 0, -.5]); p = cm.P(P); floor_shadow(c, cm, .05, -.5)
        s = snap_s(wscale(cm, P))
        if d == "crouch_34R":
            sp = KV.frog_sprite("frog2", s, pose="b_crouch:.5", yaw=-24, pitch=6, face=KV.face_of("calm", look=(.3, 0)))
        elif 0 <= t < 34:      # out 6 f, three circles of the raised hand, back 6 f
            lv = ease(t / 6.0) if t < 6 else (1.0 if t < 28 else ease((34 - t) / 6.0))
            circ = (t - 6) / 7.0 * 2 * math.pi if 6 <= t < 28 else 0.0
            circ = round(circ / (math.pi / 3)) * (math.pi / 3)
            sp = KV.frog_sprite("frog2", s, pose="b_wave:%.2f:%.2f" % (round(lv * 4) / 4, circ), yaw=-18, pitch=6, face=KV.face_of("happy", look=(0, .85)))
        else:
            sp = KV.frog_sprite("frog2", s, yaw=-18, pitch=6, face=KV.face_of("look_up", look=(0, .9)))
        put(c, sp, p[0], p[1])

# ====================================================================== SHOT 18: the leap up the wall and the starfish splat

A18 = np.array([.6, 0, 1.8]); B18 = np.array([-.35, 4.0, 2.72])          # take-off on the floor, the splat on the far wall
def s18(c, f, st):
    cm = CAM_WALL(); pl = plate(18, cm)
    d = cur(st, "frog2", "crouch_profileL")
    with cam(c, st):
        pl.draw_back(c); lift(c); KV.set_time(SUN[18])
        if d == "crouch_profileL":
            p = cm.P(A18); floor_shadow(c, cm, A18[0], A18[2])
            k = clamp((f - 1769) / 17.0)
            put(c, KV.frog_sprite("frog2", snap_s(wscale(cm, A18) * BIG), pose="b_crouch:%.2f" % (round(k * 4) / 4), yaw=-62, pitch=8,
                                  face="determined"), p[0], p[1])
        elif d == "leap_profileL":
            u = clamp((f - 1786) / 41.0)
            P = A18 + (B18 - A18) * ease_out(u) + np.array([0, .9 * math.sin(u * math.pi), 0]); p = cm.P(P)
            floor_shadow(c, cm, P[0], min(P[2], 2.6), k=int(120 * (1 - u)))
            sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG), pose="jump", yaw=-90, pitch=4, roll=-40, face="strained")
            put(c, sp, p[0], p[1])
        else:                                   # flat on the wall, then peeling and sliding down it
            peel = d == "splat_peel"
            u = clamp((f - 1837) / 35.0) if peel else 0.0
            P = B18 - np.array([0, 1.1 * ease_in(u), 0]); p = cm.P(P)
            wall_shadow(c, cm, P)
            sq = 1.0 if peel else 1 + .12 * math.exp(-(f - 1827) / 3.0)
            sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG * 1.05), pose="flat", yaw=0, pitch=16, face="strained" if not peel else "wide")
            put(c, sp, p[0], p[1] + 30, scale=sq, rot=6 * u)

# ====================================================================== SHOT 19: he falls back toward us; C1 nods from the rim

def s19(c, f, st):
    cm = CAM_LOOKUP(); pl = plate(19, cm, bridge=False)
    nod = cur(st, "c1", "peer_over_small") == "nod_told_you"
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[19])
        dn = (.5 - .5 * math.cos((f - 1899) / 14.0 * 2 * math.pi)) if nod else 0.0
        KV.crowd(c, pl, [dict(kind="c1", x=600, face=KV.face_of("smug", look=(0, lerp(-.6, -1.0, dn))), dy=14 * dn, sac=.4)])
        # the fall: toward the lens, from small under the rim to big and low; his face stays above the captions
        u = clamp((f - 1872) / 34.0); u2 = ease_in(u)
        sp = KV.frog_sprite("frog2", 420.0, pose="flat", yaw=0, pitch=-42, face=KV.face_of("wide", look=(0, -.3)))
        x = lerp(560, 520, u2); y = lerp(760, 1360, u2) + (6 * math.sin(f / 7.0) if u >= 1 else 0)
        put(c, sp, x, y, scale=lerp(.42, 1.0, u2), rot=lerp(-8, 4, u))

# ====================================================================== SHOT 20: the launch from the puddle, the skid, the flip

S20 = dict(coil=1948, leave=1953, slip=2010, land=2056, down=2080)     # keyed to the words: jumped 1953, slipped 2010, landed 2056
C20 = np.array([-.25, 3.6, 2.78])                                        # where he clings, on the far wall above the puddle
def s20(c, f, st):
    cm = CAM_WALL(); pl = plate(20, cm)
    T = S20
    with cam(c, st):
        pl.draw_back(c); lift(c); KV.set_time(SUN[20])
        g = cm.P(F14)
        # a drip runs down the wall from the cling spot (the wet patch he slips on)
        u0 = ((f - 1948) % 40) / 40.0; q = cm.P(C20 + np.array([.35, -.2 - 1.6 * u0 * u0, 0]))
        if q: drop(c, q[0], q[1], .9)
        if f < T["leave"]:
            floor_shadow(c, cm, F14[0], F14[2])
            k = clamp((f - 1948) / 5.0) if f >= T["coil"] else 0.0
            put(c, KV.frog_sprite("frog2", snap_s(wscale(cm, F14) * BIG), pose="b_crouch:%.2f" % (.5 + .5 * round(k)), yaw=-30, pitch=8,
                                  face=KV.face_of("determined", look=(0, .9))), g[0], g[1])
        elif f < T["slip"]:                    # up the wall in 22 f, then clinging, still creeping up
            u = clamp((f - T["leave"]) / 22.0)
            P = F14 + (C20 - F14) * ease_out(u) + np.array([0, .25 * (f - T["leave"] - 22) / 35.0 if u >= 1 else 0, 0]); p = cm.P(P)
            floor_shadow(c, cm, P[0], min(P[2], 2.6), k=int(140 * (1 - u)))
            if u >= 1: wall_shadow(c, cm, P, .45, 90)
            pose = "b_reach:1" if u >= 1 else "jump"
            sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG), pose=pose, yaw=-90, pitch=6, roll=-62 if u >= 1 else -45, face="strained")
            put(c, sp, p[0], p[1])
        elif f < T["land"]:                    # the foot skids in the drip: he tips off the wall backward and drops
            u = (f - T["slip"]) / float(T["land"] - T["slip"])
            P = C20 + np.array([.25, .25, 0]) + np.array([.1 * u, -1.0 * ease_in(u) + .15 * math.sin(min(1, u * 1.6) * math.pi / 2), -.6 * ease_out(u)])
            p = cm.P(P)
            sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG), pose="jump", yaw=-90, pitch=6, roll=-62, face="wide")
            put(c, sp, p[0], p[1], rot=lerp(0, 50, ease_in(u)))
        else:                                  # the flip: half a turn on the way down, lands belly-up in the puddle on 2080
            u = clamp((f - T["land"]) / float(T["down"] - T["land"]))
            A = C20 + np.array([.35, -.6, -.6])
            P = A + (F14 - A) * u + np.array([0, .4 * math.sin(u * math.pi), 0]); p = cm.P(P)
            floor_shadow(c, cm, P[0], P[2], k=int(150 * u))
            if u < 1:
                sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG), pose="flat", yaw=0, pitch=-40, face="wide")
                put(c, sp, p[0], p[1], rot=lerp(160, 0, ease_out(u)))
            else:
                tt = f - T["down"]; bump = 10 * math.exp(-tt / 4.0) * abs(math.sin(tt * .7))
                sp = KV.frog_sprite("frog2", snap_s(wscale(cm, F14) * BIG), pose="flat", yaw=0, pitch=-45, roll=0,
                                    face=KV.face_of("wide", look=(0, .4)))
                put(c, sp, g[0], g[1] - 40 - bump)
                if tt < 18: splash(c, g[0], g[1], tt / 18.0, k=.9, seed=20)
                ripples(c, g[0], g[1] + 6, 140, 30, tt / 40.0)

# ====================================================================== SHOT 21: top-down - belly-up in the mud, grinning

def s21(c, f, st):
    cm = CAM_TOP(); pl = plate(21, cm)
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[21])
        p = cm.P(P14); s = snap_s(wscale(cm, P14) * 1.15)
        br = 1 + .015 * math.sin((f - 2100) / 40.0 * 2 * math.pi)
        sp = KV.frog_sprite("frog2", s, pose="flat", yaw=0, pitch=-30, roll=180,
                            face=KV.face_of("happy", corners=-1.0, open=.35, lid=.25, look=(0, .3)))
        mud = skia.Path(); mud.addOval(skia.Rect.MakeLTRB(p[0] - s * 1.6, p[1] - s * 1.65, p[0] + s * 1.6, p[1] + s * .45))
        put(c, sp, p[0], p[1] - s * .2, scale=br)
        ripples(c, p[0], p[1] - s * .55, s * 1.3, s * 1.0, (f - 2100) / 55.0, 2)

# ====================================================================== SHOT 25: the lock-in - he crouches, looks up, the eyes narrow

def s25(c, f, st):
    cm = CAM_LOOKUP(); pl = plate(25, cm, bridge=False, y0=110)
    a = act(st, "frog2")
    slits = cur(st, "frog2", "lockin_crouch_34L") == "lockin_slits"
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[25])
        KV.crowd(c, pl, [dict(kind=k, x=x, face=KV.face_of(fc, look=(0, -.9)), sac=sc) for k, x, fc, sc in
                         (("c5", 300, "jeer", 0), ("c3", 420, "cheer", 0), ("c1", 545, "shout", 2.0), ("c4", 690, "jeer", 2.6), ("c6", 820, "smug", 0))])
        face = KV.face_of("determined", look=(.1, .95), lid=.62, low=.42, tilt=26) if slits else KV.face_of("determined", look=(.1, .95))
        sp = KV.frog_sprite("frog2", 560.0, pose="b_crouch:.6", yaw=22, pitch=-14, face=face)
        x, y = 560, 1770 + float(a.get("dy", 0.0) or 0.0)
        put(c, sp, x, y, scale=1 + .01 * math.sin((f - 2464) / 50.0 * 2 * math.pi))
        g = float(a.get("glint") or 0.0)
        if g > 0:
            (ex, ey), er = sp.at(x, y)["eyes"][0]
            glint(c, ex - er * .3, ey - er * .35, 46 * ease_out(min(1.0, g)), min(1.0, g))

# ====================================================================== SHOT 26: three jumps up the wall, each higher

S26 = (2556, 2604, 2627)          # harder, higher, again: each new, higher position arrives 2 f after its word
A26 = np.array([.15, 0, 1.9])
J26 = (np.array([.1, 3.0, 2.75]), np.array([-.15, 4.6, 2.8]), np.array([.05, 6.2, 2.82]))
def s26(c, f, st):
    cm = CAM_WALL(); pl = plate(26, cm, bridge=False)
    with cam(c, st):
        pl.draw_back(c); lift(c); KV.set_time(SUN[26])
        if f >= S26[2] - 4:
            KV.crowd(c, pl, [dict(kind=k, x=x, face=KV.face_of(fc, look=(0, -.9)), sac=sc) for k, x, fc, sc in
                             (("c3", 420, "wide", 0), ("c1", 540, "wide", 1.8 + .4 * (.5 + .5 * math.sin(f / 8.0))), ("c4", 660, "wide", 2.3 + .4 * (.5 + .5 * math.cos(f / 8.0))))])
        if f < S26[0] - 4:
            p = cm.P(A26); floor_shadow(c, cm, A26[0], A26[2])
            put(c, KV.frog_sprite("frog2", snap_s(wscale(cm, A26) * BIG), pose="b_crouch:1", yaw=-30, pitch=10,
                                  face=KV.face_of("determined", look=(0, .9))), p[0], p[1])
            return
        idx = 0
        for i, fw in enumerate(S26):
            if f >= fw - 4: idx = i
        t = f - (S26[idx] - 4)
        P0 = A26 if idx == 0 else J26[idx - 1]; P1 = J26[idx]
        u = ease_out(min(1.0, t / 6.0))
        P = P0 + (P1 - P0) * u + np.array([0, .12 * min(1.0, max(0, t - 6) / 40.0) + .03 * math.sin(t / 5.0) * (t > 6), 0]); p = cm.P(P)
        if idx == 0: floor_shadow(c, cm, A26[0], A26[2], k=int(150 * (1 - u)))
        wall_shadow(c, cm, P, .4, int(90 * u))
        sp = KV.frog_sprite("frog2", snap_s(wscale(cm, P) * BIG), pose="jump", yaw=-90, pitch=6, roll=-70 + 8 * idx,
                            face="strained" if idx < 2 else "determined")
        put(c, sp, p[0], p[1])

# ====================================================================== SHOT 27: the row, close under the lip: heads track his arc

def s27(c, f, st):
    cm = KV.cam_under_lip(tilt=20, f=1700, cy=940); pl = plate(27, cm, bridge=False, y0=120)
    a = act(st, "crowd")
    d = cur(st, "crowd", "row_balloon_tele")
    sub = {"drawing": a.get("c2.drawing"), "drawing_b": a.get("c2.drawing_b"), "blend": a.get("c2.blend")}
    d2 = cur({"actors": {"c2": sub}}, "c2", d) if sub["drawing"] else d
    def lk(dd): return (0, .95) if dd == "heads_up" else ((0, -.9) if dd == "heads_down" else (0, -.3))
    def dy(dd): return -12 if dd == "heads_up" else (10 if dd == "heads_down" else 0)
    sac = float(a.get("sac") or 2.0)
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[27])
        # only C1 shouts on these beats: only his sac is up; the others watch with shut mouths
        mem = [dict(kind="c3", x=90, face=KV.face_of("wide", look=lk(d), mouth="line", open=0), dy=dy(d)),
               dict(kind="c1", x=470, face=KV.face_of("shout", look=lk(d), open=.8), sac=max(1.6, sac), dy=dy(d)),
               dict(kind="c2", x=800, face=KV.face_of("wide", look=lk(d2), mouth="line", open=0), dy=dy(d2)),
               dict(kind="c4", x=1030, face=KV.face_of("wide", look=lk(d), mouth="line", open=0), dy=dy(d))]
        KV.crowd(c, pl, mem)

# ====================================================================== SHOT 28: his face in the last light, then the leap across the sun

SUN28 = (560, 560, 260)            # the big low disc on the far rim line (screen x, y, r)
def sil_of(sp):
    """the frog as a near-black inked shape with a gold rim line on the sun side (made once per sprite)"""
    if getattr(sp, "_sil", None) is not None: return sp._sil
    w, h = sp.img.width(), sp.img.height()
    S = skia.Surface(w, h); k = S.getCanvas(); k.clear(skia.Color(0, 0, 0, 0))
    k.drawImage(sp.img, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(G.C("#ffc860"), skia.BlendMode.kSrcIn)))
    k.drawImage(sp.img, 7, 7, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(G.C("#2a1d1f"), skia.BlendMode.kSrcIn),
                                                                  BlendMode=skia.BlendMode.kSrcATop))
    sp._sil = S.makeImageSnapshot()
    return sp._sil

def s28(c, f, st):
    a = act(st, "frog2")
    if cur(st, "frog2", "head_up_lit_34L") != "silhouette_stretch":
        cm = CAM_LOOKUP(); pl = plate(28, cm, bridge=False, y0=330)
        br = 1 + .01 * math.sin((f - 2751) / 70.0 * 2 * math.pi)
        with cam(c, st):
            pl.draw_back(c); KV.set_time(SUN[28])
            jaw = float(act(st, "crowd").get("jaw") or 0.0)
            KV.crowd(c, pl, [dict(kind=k, x=x, face=KV.face_of("shout" if jaw > .35 else "jeer", look=(0, -.9)), sac=sc) for k, x, sc in
                             (("c3", 400, 0), ("c1", 545, 2.0), ("c4", 690, 2.6))])
            sp = KV.frog_sprite("frog2", 600.0, yaw=26, pitch=-14, face=KV.face_of("determined", look=(.05, .95), lid=.3, tilt=14))
            put(c, sp, 540, 1850 + float(a.get("dy", 0.0) or 0.0), scale=br)
        return
    # from outside, across the opening: the sun on the far rim line; he rises out of the pit and arcs across the disc
    cm = KV.cam_rim_outside(th=0.0, dist=R + 3.0, h=D + .6, f=820)
    pl = KV.pit_plate(cm, SUN[28], sun_xy=SUN28[:2], bridge=False)
    u = float(a.get("arc") or 0.0); p = u + .13 * math.sin(2 * math.pi * u)
    back = cur(st, "crowd", "rim_silhouettes") == "heads_back"
    with cam(c, st):
        pl.draw_back(c); KV.set_time(SUN[28])
        x0, y0, r0 = SUN28
        disc = skia.Path(); disc.addCircle(x0, y0, r0)
        c.save(); c.clipPath(disc, doAntiAlias=True)
        c.drawImage(pl.skymask, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(G.C("#fff0c4"), skia.BlendMode.kSrcIn)))
        c.restore()
        for th, k, dx in ((-.55, "c3", 0), (-.25, "c5", 0), (.25, "c1", 0), (.55, "c4", 0)):
            KV.on_rim_outside(c, cm, math.pi + th, k, KV.face_of("wide" if back else "shout", look=(0, .9) if back else (0, -.2)),
                              sac=2.0 if k in ("c1", "c4") else 0.0, look_in=True)
        pl.draw_front(c)
        x = lerp(520, 620, p); y = lerp(1250, 960, p) - 380 * math.sin(p * math.pi)   # trailing toes inside the left edge at the start, nose inside the right edge on landing
        sp = KV.frog_sprite("frog2", 220.0, pose="jump", yaw=90, pitch=2, roll=12, face="determined")
        rot = lerp(-30, 14, u)
        put(c, sp, x, y, rot=rot)
        # the silhouette only where he is over the disc: the edge of the disc is the edge of the dark shape
        c.save(); c.clipPath(disc, doAntiAlias=True)
        c.save(); c.translate(x, y); c.rotate(rot)
        c.drawImage(sil_of(sp), -sp.ax, -sp.ay, skia.SamplingOptions(skia.FilterMode.kLinear))
        c.restore(); c.restore()

# ====================================================================== SHOT 29: he lands on the rim between C1 and C4 and goes still

DROP29 = None
def s29(c, f, st):
    a = act(st, "frog2")
    d = cur(st, "frog2", "drop_in")
    dn = cur(st, "c1", "heads_back_openmouth") == "stare_down"
    with cam(c, st):
        KV.forest_floor(c, SUN[29], horizon=760, sun_xy=(560, 470), seed=29, pit_at=(560, 1560, 900))
        lk = (0, -.5) if dn else (0, .9)
        pulse = .5 + .5 * math.sin((f - 2857) / 16.0 * 2 * math.pi)       # the balloons keep breathing while he stands dead still
        KV.draw(c, 250, 1330, 260, "c1", yaw=32, pitch=8, face=KV.face_of("wide", look=(.5, -.4) if dn else lk, open=.5), sac=1.8 + .4 * pulse)
        KV.draw(c, 900, 1280, 210, "c4", yaw=-30, pitch=8, face=KV.face_of("wide", look=(-.5, -.4) if dn else lk, open=.45), sac=2.3 + .4 * (1 - pulse))
        sp = KV.frog_sprite("frog2", 290.0, yaw=-8, pitch=8, face=KV.face_of("calm", lid=.38, look=(0, 0)))
        gx, gy = 560, 1300
        if d != "land_still_aura":
            if f >= 2883:
                u = clamp((f - 2883) / 12.0); y = lerp(-300, gy, ease_in(u))
                put(c, KV.frog_sprite("frog2", 290.0, pose="jump", yaw=-10, pitch=-30, face="determined"), gx, y)
        else:
            t = f - 2895
            sq = 1 + .1 * math.exp(-t / 3.0) * (1 if t < 10 else 0)
            put(c, sp, gx, gy, scale=sq)
            dr = a.get("drop")
            if dr is not None and 0 < float(dr) < 1:
                inf = sp.at(gx, gy); u = float(dr)
                drop(c, gx + 120, gy - 10 + 40 * ease_in(u), 1 - max(0, u - .8) * 5)


SHOTS = {12: s12, 13: s13, 14: s14, 15: s15, 16: s16, 17: s17, 18: s18, 19: s19, 20: s20, 21: s21, 25: s25, 26: s26, 27: s27,
         28: s28, 29: s29}
