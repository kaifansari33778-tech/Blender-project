"""shots_A.py v3 - Artist A: two_frogs shots 4-11, 22-24, 39-41 in the approved cel look (lookdev/a..d, LOOK_FIX.md round 2).

Every shot is drawn in the studio's order: the place (a cel set from frogs_cast's cel kit, one kept image per shot and light state), the
figures (staged frogs painted with their own camera, key light KEY, sun-coloured rim, sharp ink; 2D shouting / cheering mouths drawn over
the model where a model mouth would read as a dark band from below), the front set (the turf lip and wall over the feet). No blur, no
haze over figures, no grade (grade.py leaves 1-47 alone). The story sun sinks shot by shot (frogs_cast.pal).
Per frame the shot reads the beats (st["actors"]: drawing / drawing_b / blend >= .5 = B on screen, sac, jaw, mouth, blink, cN.up,
head.yaw, dx, dy), quantises them into states and places kept sprites (build/cache_A, keyed on the drawing code and the state).
Preview: python3 work/A/prev.py <shot> [frames...]   (from video/two_frogs)"""
import os, sys, math, hashlib, contextlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import frogs_cast as F
from frogs_cast import D, Plane, W, H, LIN
import scenelib as SL

KP = F.Keeper(os.path.join(HERE, "cache_A"), "A3")
VER = "3.0"
KEY = (-.35, .5, .8)                 # the key light in a staged frog's frame (lookdev): front, above, from its right
INK = "#2a1d1f"

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def cur(st, aid, default=None):
    a = act(st, aid)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]
def blend(st, aid, name=None):
    a = act(st, aid); b = a.get("blend")
    if b is None: return 0.0
    if name is not None and a.get("drawing_b") != name: return 0.0
    return float(b)
def ch(st, aid, k, default=None):
    v = act(st, aid).get(k); return default if v is None else v
def q(x, step): return round(float(x) / step) * step
def qn(x, steps): return min(steps, key=lambda s: abs(s - float(x)))
def dxy(st, aid): a = act(st, aid); return float(a.get("dx") or 0), float(a.get("dy") or 0)
def clamp01(x): return max(0.0, min(1.0, float(x)))
def prog(st, aid, name):
    """0..1 toward drawing_b `name` (1 once it is the held drawing)"""
    if act(st, aid).get("drawing") == name: return 1.0
    return clamp01(blend(st, aid, name))

def sacp(v, kind=""):
    """the beats' sac channel -> Frog sac (1 = the shout sac; 2 = a balloon as big as the head; C4 2.6 = bigger than his body)"""
    if v is None: return 0.0
    v = float(v)
    if v <= 0: return 0.0
    if v <= 1: return .55 * v
    return .55 + (v - 1) * (1.05 if kind == "c4" else .75)

def mouth_of(st, aid, default_mode, default_open):
    m = act(st, aid).get("mouth")
    if m == "talk": return "talk", .45
    if m == "open": return "talk", .7
    if m == "o": return "o", .6
    return default_mode, default_open

@contextlib.contextmanager
def drift(c, st, r=7.0, period=150.0, over=1.03):
    """idle life on held states: a slow circular drift with a 3 % over-scan (the picture never shows an edge)"""
    f = float(st.get("f0", 0)) + float(st.get("lf", 0)); a = 2 * math.pi * f / period
    c.save(); c.translate(r * math.cos(a), r * math.sin(a)); c.translate(W / 2, H / 2); c.scale(over, over); c.translate(-W / 2, -H / 2)
    try: yield
    finally: c.restore()

# ====================================================================== the kept sprites
def stack(items):
    """(rgb, a) items or Planes, back to front -> one straight (rgb, a)"""
    pm = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32)
    for it in items:
        if it is None: continue
        if hasattr(it, "rgb"): r_, a_ = it.rgb, np.clip(it.a, 0, 1)
        else: r_, a_ = it
        pm = pm * (1 - a_[..., None]) + r_ * a_[..., None]; al = al * (1 - a_) + a_
    return pm / np.maximum(al, 1e-6)[..., None], al

def _h(args): return hashlib.sha1(repr(args).encode()).hexdigest()[:10]

def K(name, fn, *args):
    """a kept sprite: fn(*args) -> a list of items (a figure layer, trimmed), an (rgb, a, (x0, y0)) sprite, or an (h, W, 3) place"""
    def mk():
        r = fn(*args)
        if isinstance(r, np.ndarray) or (isinstance(r, tuple) and len(r) == 3): return r
        rgb, a = stack(r)
        return F.sprite_of(rgb, a)
    src = F._deep_src(fn)
    consts = sorted((k, repr(v)) for k, v in globals().items() if k.isupper() and len(k) > 1 and k in src)   # layout constants the code uses
    return KP.kept("%s_%s" % (name, _h(args)), mk, VER, src, repr(args), repr(consts))

def frame(c, st, layers, r=7.0):
    """the camera (drift + the beats' scale) over the kept layers: [(item, dx, dy)]"""
    with drift(c, st, r), SL.camera(c, st):
        for it in layers:
            if it is None: continue
            F.put(c, it[0], it[1] if len(it) > 1 else 0.0, it[2] if len(it) > 2 else 0.0)

# ====================================================================== staged frogs
def staged_cam(kind, vy, vp, x, y, head_px, anchor=(0, 1.9, 1.0)):
    """a frog_cam putting the head point at (x, y) with the head about head_px wide"""
    sc = F.SPECIES[kind]["scale"]
    ppu = head_px / (2.44 * sc)
    return F.frog_cam(vy, vp, x, y, ppu, anchor=np.array(anchor) * sc)

def paint_staged(fr, cam, sun=9, vy=0, glow=.15, fill_k=.5, rim_k=1.4, tint=None, M=None, Lw=None, sat=1.0, rim=None):
    """a Frog through a staged camera in the house look (key KEY, sun-coloured rim) -> (Plane, info)"""
    pl = Plane(); pl.frog = True
    sc = fr.P["scale"]
    info = fr.paint(pl, cam, (M[0], M[1], sc) if M else ((0, 0, 0), np.eye(3), sc), Lw=Lw or KEY, fill_k=fill_k,
                    rim=rim or F.pal(sun)[2], rim_k=rim_k, glow=("#ffd8a0", glow), tint=tint, sat=sat)
    return pl, info

def mouth2d(c, x, y, w, h, mode="shout", lw=7.0):
    """a clear drawn mouth over the model: shout (top lip arched, corners DOWN), cheer (the same bowl, corners UP), talk, o"""
    if h < 3: return
    if mode == "o":
        r = skia.Rect.MakeLTRB(x - w * .26, y - h * .1, x + w * .26, y + h * .95)
        c.drawOval(r, F._fill("#5a1a26"))
        c.save(); c.clipPath(skia.Path().addOval(r), doAntiAlias=True)
        c.drawOval(skia.Rect.MakeLTRB(x - w * .2, y + h * .5, x + w * .2, y + h * 1.2), F._fill("#e66a7a")); c.restore()
        c.drawOval(r, F._stroke(INK, lw)); return
    if mode == "smile":                                   # a calm closed smile: one ink arc, corners up, small cheek ticks
        p = skia.Path(); p.moveTo(x - w / 2, y - h * .2); p.quadTo(x, y + h * 1.6, x + w / 2, y - h * .2)
        c.drawPath(p, F._stroke(INK, lw * 1.25))
        for s in (-1, 1):
            qq = skia.Path(); qq.moveTo(x + s * w * .44, y - h * .45); qq.quadTo(x + s * w * .52, y - h * .1, x + s * w * .5, y + h * .25)
            c.drawPath(qq, F._stroke(INK, lw))
        return
    corners = {"shout": .45, "talk": .3, "cheer": -.3}[mode]
    L = (x - w / 2, y + h * corners); R = (x + w / 2, y + h * corners)
    m = skia.Path(); m.moveTo(*L)
    m.cubicTo(x - w * .22, y - h * .2, x + w * .22, y - h * .2, *R)
    m.cubicTo(x + w * .4, y + h * .95, x + w * .2, y + h * 1.0, x, y + h * 1.0)
    m.cubicTo(x - w * .2, y + h * 1.0, x - w * .4, y + h * .95, *L); m.close()
    c.drawPath(m, F._fill("#5a1a26"))
    c.save(); c.clipPath(m, doAntiAlias=True)
    c.drawOval(skia.Rect.MakeLTRB(x - w * .32, y + h * .55, x + w * .3, y + h * 1.25), F._fill("#e66a7a"))
    c.drawOval(skia.Rect.MakeLTRB(x - w * .2, y + h * .62, x + w * .02, y + h * .78), F._fill("#f4a0aa"))
    c.drawPath(m, F._stroke("#2a0c14", lw * 2.2))
    c.restore()
    c.drawPath(m, F._stroke(INK, lw))
    sg = 1 if corners > 0 else -1
    for (px, py), s in ((L, -1), (R, 1)):
        qq = skia.Path(); qq.moveTo(px, py); qq.quadTo(px + s * w * .07, py + sg * h * .02, px + s * w * .1, py + sg * h * .14)
        c.drawPath(qq, F._stroke(INK, lw * .8))

def brows2d(c, info, mode, lw=6.0):
    """drawn brows over the eye bulges: 'jeer' = heavy tapered wedges, inner ends DOWN; 'cheer' = high arches; 'pity' = inner ends UP"""
    E = sorted(zip(info["eyes"], info["eye_r"]), key=lambda e: e[0][0])
    if len(E) < 2: return
    r = max(e[1] for e in E)
    for (ex, ey), s in ((E[0][0], -1), (E[1][0], 1)):
        if mode == "jeer": inner, outer, bow = (ex - s * r * .85, ey - r * .55), (ex + s * r * .95, ey - r * 1.25), -r * .05
        elif mode == "cheer": inner, outer, bow = (ex - s * r * .8, ey - r * 1.3), (ex + s * r * .9, ey - r * 1.25), -r * .4
        else: inner, outer, bow = (ex - s * r * .8, ey - r * 1.4), (ex + s * r * .95, ey - r * .95), -r * .12
        mx, my = (inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 + bow
        th = r * (.34 if mode == "jeer" else .2)
        dx, dy = outer[0] - inner[0], outer[1] - inner[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        if ny > 0: nx, ny = -nx, -ny                        # the thick side up
        p = skia.Path(); p.moveTo(*inner)
        p.quadTo(mx + nx * th * 1.6, my + ny * th * 1.6, *outer)
        p.quadTo(mx - nx * th * .1, my - ny * th * .1, *inner); p.close()
        c.drawPath(p, F._fill("#3a2a22")); c.drawPath(p, F._stroke(INK, lw * .6))

def rot_items(rgb, a, ang, cx, cy):
    M = cv2.getRotationMatrix2D((float(cx), float(cy)), ang, 1.0)
    return (cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_LINEAR), cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR))

def ell_mask(cx, cy, rx, ry):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    return np.clip((1.0 - d) * min(rx, ry) * .5 + .5, 0, 1)

def frog_layer(kind, x, y, hp, face, fkw=(), vy=0, vp=-8, pose="sit", head=(0, 0, 0), sac=0.0, pk=9, mouth=None, rot=0.0,
               fade=0.0, sat=1.0, fill_k=.5, key=KEY, sac_empty=False, paddle=0.0, cold=False, brows=None):
    """one staged frog as a kept layer: the model, a drawn mouth (mode, open, width k) at its mouth point, a turn about the feet
    (rot degrees, + = counter-clockwise), a lightening toward the sky for distance (fade, never a blur), a cold desaturation"""
    P = F.pal(pk)
    cam = staged_cam(kind, vy, vp, x, y, hp)
    fd = dict(fkw)
    if brows is None and mouth and mouth[0] in ("shout", "cheer"): brows = "jeer" if mouth[0] == "shout" else "cheer"
    if brows: fd["brow"] = None
    fr = F.Frog(kind, pose, head=head, face=F.FACE(face, **fd), sac=sac, sac_empty=sac_empty, paddle=paddle)
    pl, info = paint_staged(fr, cam, pk, Lw=key, fill_k=fill_k, rim=P[2], sat=sat)
    items = [pl]
    if mouth and mouth[0] and info.get("mouth"):
        mode, op, wk = mouth; hpx = info["hpx"]; mx, my = info["mouth"]
        items.append(F.cel_draw(lambda c: mouth2d(c, mx, my - hpx * .06, hpx * .9 * wk, hpx * .5 * op, mode, lw=max(4.0, hpx * .026))))
    if brows and info.get("eyes"):
        items.append(F.cel_draw(lambda c: brows2d(c, info, brows, lw=max(4.0, info["hpx"] * .026))))
    rgb, a = stack(items)
    if rot: rgb, a = rot_items(rgb, a, rot, x, y + .78 * hp)
    if fade:
        sk = np.array(D.C(P[0][-1]), np.float32); rgb = rgb * (1 - fade) + sk * fade
    if cold:
        l = (rgb @ np.array([.3, .55, .15], np.float32))[..., None]
        rgb = np.clip((l + (rgb - l) * .55) * np.array([.88, .95, 1.06], np.float32), 0, 1)
    return [(rgb, a)]

def on_lip(lip, hp, dy=0.0): return lip + 30 - .78 * hp + dy

# ====================================================================== shared set pieces
def wall_fill(c, lip, seed=3, bottom=H):
    """the band under the lip is never empty: hanging roots with side roots, stones set in the soil, pebble clusters"""
    import random as _r
    r = _r.Random(seed)
    for i in range(3):
        x0 = r.uniform(80, W - 80); L = r.uniform(.45, .8) * (bottom - lip)
        pts = [(x0, lip + 20)] + [(x0 + r.uniform(-60, 60) * t, lip + 20 + L * t) for t in (.3, .55, .8, 1.0)]
        F.root_cel(c, pts, w=r.uniform(14, 20), seed=seed + i, twigs=4)
    for i in range(4):
        x = r.uniform(60, W - 60); y = r.uniform(lip + 120, bottom - 80)
        F.stone_cel(c, x, y, r.uniform(34, 60), r.uniform(22, 38), col="#9a8e86", seed=seed * 7 + i)
    for i in range(5):
        F.pebbles(c, r.uniform(40, W - 40), r.uniform(lip + 80, bottom - 40), n=r.randint(3, 5), s=1.3, col="#a09088", seed=seed * 11 + i)

def ground_fill(c, y0, y1, seed=1):
    """a moss ledge is never an empty green field: stones, pebbles, a fallen twig, small flowers"""
    import random as _r
    r = _r.Random(seed)
    for i in range(4): F.stone_cel(c, r.uniform(60, W - 60), r.uniform(y0, y1), r.uniform(26, 46), r.uniform(16, 28), col="#9a9088", seed=seed * 5 + i)
    for i in range(5): F.pebbles(c, r.uniform(40, W - 40), r.uniform(y0, y1), n=4, s=1.2, col="#a09088", seed=seed * 9 + i)
    x = r.uniform(200, 800); y = r.uniform(y0, y1)
    F.root_cel(c, [(x, y), (x + 120, y - 20), (x + 260, y + 10)], w=14, col="#8a6048", seed=seed + 77, twigs=2)
    for i in range(6):
        fx, fy = r.uniform(40, W - 40), r.uniform(y0, y1)
        for k in range(5):
            a = k * 1.2566; px, py = fx + 9 * math.cos(a), fy + 9 * math.sin(a)
            c.drawCircle(px, py, 7, F._fill("#fff4e0")); c.drawCircle(px, py, 7, F._stroke(F.CEL_INK, 2.5))
        c.drawCircle(fx, fy, 5, F._fill("#f0b030"))

def row_back(pk, lip, sun, clouds, light=(.6, -.8), ground_top=None, ferns=0, glow=0.0):
    F.CEL_LIGHT[0] = light
    def draw(c):
        F.rim_below_cel(c, lip_y=lip, part="back", sun=sun, clouds=clouds, P=F.pal(pk), ground_top=ground_top, ferns=ferns)
        if glow: F.sun_glow(c, sun[0], sun[1], sun[2] * (1 + 1.6 * glow), k=glow)
    rgb, a = F.cel_draw(draw)
    return rgb

def row_front(pk, lip, seed=3, corners=True, light=(.6, -.8)):
    F.CEL_LIGHT[0] = light
    def draw(c):
        F.rim_below_cel(c, lip_y=lip, part="front", P=F.pal(pk), seed=seed + 5)
        wall_fill(c, lip + 40, seed=seed)
        if corners:
            F.leaves_cel(c, -40, 1980, 1.7, -55, "#2f6a2c", n=6, seed=2); F.leaves_cel(c, 1120, 1990, 1.6, -128, "#3a7a30", n=6, seed=6)
            F.fern_cel(c, (1120, lip + 420), (820, lip + 230), w=110, col="#3f8a34", seed=4, lw=5.5)
            F.fern_cel(c, (-40, lip + 560), (240, lip + 330), w=100, col="#357a30", seed=8, lw=5.5)
    return [F.cel_draw(draw)]

# ====================================================================== THE ROW FROM BELOW: 11 (jeer), 39 (cold), 41 (the payoff)
LIP11 = 1080
ROW11 = {  # kind: (x, hp, dy, vy): back row raised (C5 left, C3 middle, C6 right), front row C1 (with C2 on his head) and C4
    "c5": (150, 320, -340, 18), "c3": (560, 280, -400, 4), "c6": (930, 320, -340, -18), "c1": (340, 410, 20, 8), "c4": (750, 320, -60, -12)}
ORDER11 = ("c3", "c5", "c6", "c1", "c2", "c4")
SUN11 = (640, 400, 46)
CLOUDS11 = ((200, 170, .6), (760, 250, .45), (470, 90, .4))

def row11_states(st, cheer=False):
    """the row's states at this frame (11, 39, 41): open, sac, nod; C4 shout -> balloon (rocked back on his heels)"""
    a = act(st, "crowd"); jaw = a.get("jaw")
    op = qn(.55 + .45 * clamp01(jaw if jaw is not None else .6), [.6, .8, 1.0])
    nod = 0.0
    if a.get("drawing") == "nod_once" or a.get("drawing_b") == "nod_once":
        p = prog(st, "crowd", "nod_once")
        nod = qn(1 - abs(1 - 2 * p) if p < 1 else 0, [0, .5, 1])           # down and back up: one nod
    sz = q(sacp(a.get("sac") if a.get("sac") is not None else 1.0) * (1.15 if cheer else 1.0), .05)
    sts = {k: (op, sz, nod) for k in ("c3", "c5", "c1", "c2", "c6")}
    a4 = act(st, "c4"); dr = cur(st, "c4", "shout_34")
    s4 = a4.get("sac"); s4 = s4 if s4 is not None else (2.0 if "balloon" in dr else 1.0)
    bal = "balloon" in dr
    sts["c4"] = (1.0 if bal else .8, q(sacp(s4, "c4") * (1.1 if cheer else 1.0), .1), bal, bool(a4.get("blink")))
    return sts

def row11_layer(kind, stt, mode, pk, cold):
    """one frog of the 11 row in a state; mode 'jeer' (shout: corners down, angry brows) or 'cheer' (the same mouth turned up)"""
    cheer = mode == "cheer"; mm = "cheer" if cheer else "shout"; sat = .6 if cold else 1.0
    if kind == "c2":
        x1, hp1, dy1, _ = ROW11["c1"]; y1 = on_lip(LIP11, hp1, dy1)
        op, sz, nod = stt
        fkw = (("open", 0), ("look", (.1, 0 if cheer else -.3))) + ((("up", .45),) if cheer else (("down", .25),))
        return frog_layer("c2", x1 + 8, y1 - .37 * hp1, .4 * hp1, "cheer" if cheer else "shout", fkw, vy=-15, vp=-6, head=(0, 8 + 14 * nod, 0),
                          sac=sz * .85, pk=pk, mouth=(mm, op, 1.0), cold=cold, sat=sat)
    x, hp, dy, vy = ROW11[kind]; y = on_lip(LIP11, hp, dy)
    if kind == "c4":
        op, sz, bal, blink = stt
        face = ("cheer_wide" if bal else "cheer") if cheer else ("scream" if bal else "shout")
        fkw = (("open", 0), ("look", (-.2, 0 if cheer else -.4)), ("blink", blink)) + ((("up", .4),) if cheer else (("down", .25),))
        return frog_layer("c4", x, y, hp, face, fkw, vy=vy, vp=-8, sac=sz, pk=pk, mouth=(mm, op, 1.1), rot=-7.0 if bal else 0.0, cold=cold, sat=sat)
    op, sz, nod = stt
    lx = {"c3": .3, "c6": -.3, "c5": .2, "c1": 0}[kind]
    fkw = [("open", 0), ("look", (lx, -.05 if cheer else -.35))]
    fkw += [("up", .35)] if cheer else [("down", .25)]
    if kind == "c5": fkw += [("lid", .55 if cheer else 1.0)]
    if kind == "c6" and not cheer: fkw += [("lid", 1.0)]
    return frog_layer(kind, x, y, hp, "cheer" if cheer else "shout", tuple(fkw), vy=vy, vp=-8, pose="sit",
                      head=(0, 6 + 16 * nod, 0), sac=sz if kind != "c1" else min(sz, .7), pk=pk, mouth=(mm, op, 1.0), cold=cold, sat=sat)

def row11_frame(c, st, pk, mode, glow=0.0):
    sts = row11_states(st, cheer=(mode == "cheer"))
    cold = pk == "cold"
    bg = K("r11bg", row_back, pk, LIP11, SUN11, CLOUDS11, (.6, -.8), None, 0, glow)
    fr = K("r11fr", row_front, pk, LIP11, 11)
    lay = [(bg,)]
    dx, dy = dxy(st, "crowd")
    for k in ORDER11:
        it = K("r11_" + k, row11_layer, k, sts[k], mode, pk, cold)
        if k == "c4": d4 = dxy(st, "c4"); lay.append((it, d4[0], d4[1]))
        else: lay.append((it, dx, dy))
    lay.append((fr,))
    frame(c, st, lay)

def shot11(c, f, st): row11_frame(c, st, 9, "jeer")
def shot39(c, f, st): row11_frame(c, st, "cold", "jeer")
def shot41(c, f, st):
    k = qn(clamp01((st.get("light") or {}).get("bloom") or 0), [0, .5, 1])
    row11_frame(c, st, "stadium", "cheer", glow=.35 + .65 * k)

# ====================================================================== 5: the row from below, every pupil drops; the latecomer hops in
LIP5 = 1160
ROW5 = {"c5": (320, 300, -330, 10), "c4": (840, 280, -320, -16), "c3": (135, 350, 0, 18), "c1": (560, 430, 20, 4), "c6": (925, 370, 0, -16)}
def l5(kind, look, extra):
    if kind == "c2":
        x1, hp1, dy1, _ = ROW5["c1"]; y1 = on_lip(LIP5, hp1, dy1)
        return frog_layer("c2", x1 + 8, y1 - .37 * hp1, .4 * hp1, "blank", (("look", (0, look)),), vy=-12, vp=-6, pk=12)
    x, hp, dy, vy = ROW5[kind]; y = on_lip(LIP5, hp, dy)
    if kind == "c6":
        face, sac = extra
        return frog_layer("c6", x, y, hp, face, (("look", (-.2, look)), ("open", 0)), vy=vy, vp=-8, sac=sac, pk=12, mouth=("o", .7, 1.0))
    face = "curious" if kind == "c4" else "blank"
    fkw = (("look", ({"c3": .3, "c4": -.3, "c5": .2, "c1": 0}[kind], look)),) + ((("lid", .6),) if kind == "c5" else ())
    return frog_layer(kind, x, y, hp, face, fkw, vy=vy, vp=-8, pose="sit", pk=12)

def shot5(c, f, st):
    look = -.2 - .8 * qn(clamp01(prog(st, "crowd", "pupils_down") * 2), [0, .5, 1])     # every pupil drops on the same frame
    bg = K("r5bg", row_back, 12, LIP5, (850, 250, 44), ((230, 180, .6), (640, 120, .45)), (.6, -.8), None, 0, 0.0)
    fr = K("r5fr", row_front, 12, LIP5, 5)
    dx, dy = dxy(st, "crowd")
    lay = [(bg,)]
    for k in ("c5", "c4", "c3", "c1", "c2"):
        lay.append((K("r5_" + k, l5, k, look, None), dx, dy))
    d6 = cur(st, "c6", "offscreen_right"); a6 = act(st, "c6")
    if d6 in ("gasping", "hop_in"):
        sac = q(sacp(a6.get("sac") or 0) * .8, .1) if d6 == "gasping" else 0.0
        d = dxy(st, "c6")
        if 925 + d[0] < 990: lay.append((K("r5_c6", l5, "c6", look if d6 == "gasping" else -.4, ("gasp", sac)), d[0], d[1]))
    lay.append((fr,))
    frame(c, st, lay)

# ====================================================================== 22: the whole rim, red sun, every sac balloons, C4 lifts off
LIP22 = 1090
ROW22 = {"c3": (120, 320, -300, 18), "c5": (300, 360, 0, 12), "c1": (560, 420, 20, 4), "c6": (920, 330, -290, -16), "c4": (870, 250, 0, -10)}
def l22(kind, op, sz, extra):
    if kind == "c2":
        x1, hp1, dy1, _ = ROW22["c1"]; y1 = on_lip(LIP22, hp1, dy1)
        return frog_layer("c2", x1 + 8, y1 - .37 * hp1, .4 * hp1, "furious", (("open", 0), ("look", (.1, -.3))), vy=-12, vp=-6, sac=sz * .85,
                          pk=6, mouth=("shout", op, 1.0))
    x, hp, dy, vy = ROW22[kind]; y = on_lip(LIP22, hp, dy)
    if kind == "c4" and extra in ("lifted", "lifted_b"):
        return frog_layer("c4", x, y - (170 if extra == "lifted" else 230), hp, "straining", (("open", 0), ("look", (0, -.5))), vy=vy, vp=-8, pose="lifted", sac=sz, pk=6,
                          mouth=("shout", .7, 1.0), paddle=1.0 if extra == "lifted_b" else 0.0)
    fkw = (("open", 0), ("look", ({"c3": .3, "c5": .2, "c1": 0, "c6": -.3, "c4": -.2}[kind], -.35))) + ((("lid", 1.0),) if kind in ("c5", "c6") else ())
    return frog_layer(kind, x, y, hp, "furious", fkw, vy=vy, vp=-8, pose="sit", sac=sz if kind != "c1" else min(sz, .8),
                      pk=6, mouth=("shout", op, 1.0))

def shot22(c, f, st):
    a = act(st, "crowd"); jaw = a.get("jaw"); op = qn(.35 + .65 * clamp01(jaw if jaw is not None else .6), [.4, .6, .8, 1.0])
    sz = q(sacp(a.get("sac") if a.get("sac") is not None else 1.0), .1)
    a4 = act(st, "c4"); d4 = cur(st, "c4", "shout_34"); s4 = q(sacp(a4.get("sac") or 1.0, "c4"), .15)
    bg = K("r22bg", row_back, 6, LIP22, (760, 380, 56), ((220, 260, .6), (820, 330, .5)), (.3, -1.0), None, 0, .25)
    fr = K("r22fr", row_front, 6, LIP22, 22)
    dx, dy = dxy(st, "crowd")
    lay = [(bg,)]
    for k in ("c3", "c6", "c5", "c1", "c2"):
        lay.append((K("r22_" + k, l22, k, op, sz, None), dx, dy))
    e4 = d4 if d4 in ("lifted", "lifted_b") else None
    d = dxy(st, "c4")
    lay.append((K("r22_c4", l22, "c4", op, s4, e4), dx + d[0], dy + d[1]))
    lay.append((fr,))
    frame(c, st, lay)

# ====================================================================== 7: across the shaft, the whole comment section on the far rim
LIP7 = 900
ROW7 = {"c3": (130, 300, -10, 16), "c5": (330, 330, 0, 12), "c1": (560, 380, 10, 4), "c4": (770, 270, 0, -10), "c6": (950, 310, -10, -14)}
def l7(kind, op, sz, blink):
    shout = op > 0
    if kind == "c2":
        x1, hp1, dy1, _ = ROW7["c1"]; y1 = on_lip(LIP7, hp1, dy1)
        return frog_layer("c2", x1 + 6, y1 - .37 * hp1, .42 * hp1, "shout" if shout else "blank", (("open", 0),) if shout else (),
                          vy=-10, vp=-2, sac=sz * .85, pk=11, mouth=("shout", op, 1.0) if shout else None)
    x, hp, dy, vy = ROW7[kind]; y = on_lip(LIP7, hp, dy)
    fkw = [("look", (0, -.45))]
    if shout: fkw += [("open", 0), ("down", .25)]
    if kind == "c6" and (shout or blink): fkw += [("lid", 1.0)]
    face = "shout" if shout else ("bored" if kind == "c1" else "blank")
    return frog_layer(kind, x, y, hp, face, tuple(fkw), vy=vy, vp=-2, pose="sit", sac=sz if kind != "c1" else min(sz, .7),
                      pk=11, mouth=("shout", op, 1.0) if shout else None)

def front7(pk):
    """the far wall falling into the shaft (filled), then the near rim's moss bank across the bottom"""
    F.CEL_LIGHT[0] = (.5, -1.0)
    def draw(c):
        F.rim_below_cel(c, lip_y=LIP7, part="front", P=F.pal(pk), seed=12)
        wall_fill(c, LIP7 + 40, seed=7, bottom=1560)
        bank = F._smooth([(-40, 1600), (200, 1560), (520, 1585), (800, 1550), (W + 40, 1575), (W + 40, H + 40), (-40, H + 40)], True, k=.15)
        F.inked(c, bank, "#5a8a38", 5.5, shade=skia.Path().addRect(skia.Rect.MakeLTRB(-40, 1700, W + 40, H + 40)), shade_col="#4a7a32")
        F.soil_marks(c, bank, 0, 1560, W, H, "#6a9a40", n=120, seed=71, s=1.3)
        F.grass_band(c, 1572, s=1.4, col="#6ab040", seed=72, step=44)
        for i in range(9): F.tuft_cel(c, 60 + i * 120 + (i % 2) * 30, 1700 + (i * 83) % 200, 1.3, "#5aa83e", seed=i + 80, n=5)
        F.fern_cel(c, (-40, 1900), (260, 1620), w=120, col="#3f8a34", seed=3, lw=5.5)
        F.fern_cel(c, (1120, 1880), (830, 1640), w=120, col="#357a30", seed=5, lw=5.5)
        F.mushroom_cel(c, 760, 1760, .9, cap="#d8483a"); F.mushroom_cel(c, 820, 1780, .6, cap="#e8a03c")
    return [F.cel_draw(draw)]

def shot7(c, f, st):
    a = act(st, "crowd"); d = cur(st, "crowd", "row_far_rest")
    if d == "shout_round1":
        jaw = a.get("jaw"); op = qn(.5 + .5 * clamp01(jaw or 0), [.6, .8, 1.0]); sz = q(sacp(a.get("sac") or 1.0), .1)
    else: op, sz = 0.0, 0.0
    bg = K("r7bg", row_back, 11, LIP7, (560, 420, 46), ((200, 200, .6), (800, 150, .45)), (.5, -1.0), None, 0, .15)
    fr = K("r7fr", front7, 11)
    dx, dy = dxy(st, "crowd")
    lay = [(bg,)]
    for k in ("c3", "c5", "c1", "c2", "c4", "c6"):
        bl = bool(act(st, "c6").get("blink")) if k == "c6" else False
        lay.append((K("r7_" + k, l7, k, op, sz, bl), dx, dy))
    lay.append((fr,))
    frame(c, st, lay)

# ====================================================================== 8: the Top Comment, chin on the rim; the Reply Guy on his head
LIP8 = 1010
C1_8 = (520, 690, 540)
def l8_c1(sac, mouth, lid):
    x, y, hp = C1_8
    return frog_layer("c1", x, y, hp, "speak", (("open", 0), ("mouth", "line"), ("lid", lid), ("look", (0, -.55))), vy=18, vp=-4,
                      head=(0, 4, 0), sac=sac, pk=11, mouth=mouth)
def l8_c2(nod, mouth, blink):
    x, y, hp = C1_8
    return frog_layer("c2", x + 10, y - .5 * hp, .39 * hp, "eager", (("look", (-.1, -.55)), ("blink", blink), ("open", 0)), vy=-12, vp=-4,
                      head=(0, 8 + 26 * nod, 0), pk=11, mouth=mouth)
def l8_c6(face, lid, mouth):
    hp = 250; y = on_lip(LIP8, hp, 0)
    return frog_layer("c6", 890, y, hp, face, (("lid", lid), ("look", (-.2, -.7)), ("open", 0)), vy=-18, vp=-4, pk=11, mouth=mouth,
                      sac=.4 if face == "shout" else 0.0)

def shot8(c, f, st):
    a1 = act(st, "c1"); sac = q(sacp(a1.get("sac") or 0), .05)
    mo, op = mouth_of(st, "c1", "o", .3)
    lid = .42 if cur(st, "c1") == "speak_sac_swell" else .34
    m1 = (mo, q(op, .1), .62)
    a2 = act(st, "c2"); nod = qn(prog(st, "c2", "nod"), [0, .5, 1])
    mo2, op2 = mouth_of(st, "c2", None, 0)
    m2 = (mo2, q(op2, .1), 1.0) if mo2 else None
    bg = K("r8bg", row_back, 11, LIP8, (610, 330, 46), ((190, 200, .6), (860, 150, .45)), (.6, -.8), None, 0, .2)
    fr = K("r8fr", row_front, 11, LIP8, 8)
    lay = [(bg,)]
    d6 = cur(st, "c6", "offscreen_right")
    s6 = None
    if d6 == "hop_in": s6 = ("shout", 1.0, ("shout", .8, 1.0))
    elif d6 == "land_eyes_shut": s6 = ("shout", 1.0, ("o", .7, 1.0))
    elif d6 == "look_down_open": s6 = ("gasp", .4, ("o", .6, 1.0))
    d = dxy(st, "c6")
    if s6 and 890 + d[0] < 990: lay.append((K("r8_c6", l8_c6, *s6), d[0], d[1]))
    d1 = dxy(st, "c1"); d2 = dxy(st, "c2")
    lay.append((K("r8_c1", l8_c1, sac, m1, lid), d1[0], d1[1]))
    lay.append((K("r8_c2", l8_c2, nod, m2, bool(a2.get("blink"))), d1[0] + d2[0], d1[1] + d2[1]))
    lay.append((fr,))
    frame(c, st, lay)

# ====================================================================== 23: the Reply Guy's own comment gets no like (red sun)
LIP23 = 1120
C1_23 = (520, 840, 520)
def l23_c1(blink):
    x, y, hp = C1_23
    return frog_layer("c1", x, y, hp, "unmoved", (("look", (0, -.5)), ("blink", blink)), vy=18, vp=-2, head=(0, 4, 0), pk=6)
def l23_c2(look, sac, face, mouth):
    x, y, hp = C1_23
    hp2 = 250; y2 = y - .2 * hp - .78 * hp2 + 6
    fkw = (("look", (0, -.3 - .6 * look)), ("open", .1 if mouth else 0))
    return frog_layer("c2", x + 14, y2, hp2, face, fkw, vy=-14, vp=0, head=(0, 8 + 26 * look, 0), sac=sac, pk=6, mouth=mouth)

def shot23(c, f, st):
    a = act(st, "c2"); d = cur(st, "c2", "shout_on_c1")
    look = qn(prog(st, "c2", "look_down_c1") if d == "shout_on_c1" else 1.0, [0, .5, 1])
    sv = a.get("sac"); sac = q(sacp(sv if sv is not None else 1.0), .1)
    if d == "sac_deflate_slow": face, m = "deflated", None
    elif look >= .5: face, m = "hope_look", None
    else: face, m = "shout", ("shout", .8, 1.0)
    mo, op = mouth_of(st, "c2", None, 0)
    if mo and face != "shout": m = (mo, q(op * .7, .1), .8)
    bg = K("r23bg", row_back, 6, LIP23, (780, 430, 54), ((230, 230, .6), (700, 120, .45)), (.3, -1.0), None, 0, .25)
    fr = K("r23fr", row_front, 6, LIP23, 23)
    d1 = dxy(st, "c1"); d2 = dxy(st, "c2")
    lay = [(bg,), (K("r23_c1", l23_c1, bool(act(st, "c1").get("blink"))), d1[0], d1[1]),
           (K("r23_c2", l23_c2, look, sac, face, m), d1[0] + d2[0], d1[1] + d2[1]), (fr,)]
    frame(c, st, lay)

# ====================================================================== 9: the Concern Troll, two nodding likes behind him
GT9 = 800; LIP9 = 1560
def l9_c3(tilt, lids, mouth):
    face = "pity" if tilt >= .5 else "blank"
    fkw = (("lid", .05 + lids), ("look", (.3, -.25)), ("open", 0)) + ((("mouth", "frown"), ("corners", -.4)) if tilt < .5 else ())
    return frog_layer("c3", 410, 720, 500, face, fkw, vy=-24, vp=-4, head=(-6 * tilt, 12 - 4 * tilt, 20 * tilt), pk=10, mouth=mouth)
def l9_bg(nod):
    a = frog_layer("c5", 760, on_lip(GT9 + 30, 300), 300, "weary", (), vy=-30, vp=-2, head=(0, 8 + 22 * nod, 0), pk=10, fade=.14)
    b = frog_layer("c1", 950, on_lip(GT9 + 60, 330), 330, "bored", (("look", (-.2, -.5)),), vy=-30, vp=-2, head=(0, 6 + 22 * nod, 0), pk=10, fade=.14)
    return a + b
def front9():
    F.CEL_LIGHT[0] = (.6, -.8)
    def draw(c):
        F.contact(c, 420, 1105, 260, 34, .45)
        F.rim_below_cel(c, lip_y=LIP9, part="front", P=F.pal(10), seed=19)
        for i in range(7): F.tuft_cel(c, 60 + i * 160, 1200 + (i * 71) % 250, 1.4, "#5aa83e", seed=i + 30, n=6)
        ground_fill(c, 1150, 1520, seed=9)
        F.fern_cel(c, (1120, 1500), (860, 1180), w=120, col="#3f8a34", seed=4, lw=5.5)
        F.leaves_cel(c, -40, 1980, 1.7, -55, "#2f6a2c", n=6, seed=2)
        F.mushroom_cel(c, 120, 1330, .9, cap="#d8483a"); F.mushroom_cel(c, 170, 1350, .55, cap="#e8a03c")
    return [F.cel_draw(draw)]
def shadow9():
    return [F.cel_draw(lambda c: (F.contact(c, 770, GT9 + 60, 140, 16, .35), F.contact(c, 950, GT9 + 90, 160, 18, .35)))]

def shot9(c, f, st):
    tilt = qn(prog(st, "c3", "tilt_pity"), [0, .5, 1.0])
    lids = qn(min(.5, .5 * clamp01(ch(st, "c3", "lids", 0) or 0)), [0, .25, .5])
    if act(st, "c3").get("blink"): lids = .95
    mo, op = mouth_of(st, "c3", None, 0)
    m = (mo, q(op * .6, .1), .7) if mo else None
    ab = act(st, "crowd_bg"); nod = 0.0
    if ab.get("drawing") == "nod" or ab.get("drawing_b") == "nod":
        nb = prog(st, "crowd_bg", "nod")
        nod = qn(abs(math.sin(math.pi * 3 * nb)) if nb < 1 else 0, [0, .5, 1])     # three short nods = three likes
    bg = K("r9bg", row_back, 10, LIP9, (300, 400, 46), ((620, 160, .55), (180, 250, .4)), (.6, -.8), GT9, 2, 0.0)
    d = dxy(st, "crowd_bg"); d3 = dxy(st, "c3")
    lay = [(bg,), (K("r9_sh", shadow9),), (K("r9_bg", l9_bg, nod), d[0], d[1]), (K("r9_fr", front9),), (K("r9_c3", l9_c3, tilt, lids, m), d3[0], d3[1])]
    frame(c, st, lay)

# ====================================================================== 10: the Doomer from above: eyes shut, a head shake, a long exhale
def l10(yaw, sac, mouth, empt):
    mo = (("mouth", "o" if mouth[0] == "o" else "open"), ("open", mouth[1])) if mouth else (("mouth", "frown"), ("open", 0))
    return frog_layer("c5", 540, 760, 500, "exhale" if empt else "weary", mo, vy=8, vp=30, head=(yaw * 14, 24, 0),
                      sac=sac, pk=10, key=(-.35, .75, .55))
def front10():
    F.CEL_LIGHT[0] = (.6, -.8)
    def draw(c):
        F.rim_below_cel(c, lip_y=1560, part="front", P=F.pal(10), seed=29)
        for i in range(8): F.tuft_cel(c, 50 + i * 140, 1250 + (i * 61) % 260, 1.5, "#5aa83e", seed=i + 40, n=6)
        ground_fill(c, 1180, 1520, seed=10)
        F.leaves_cel(c, 1120, 1990, 1.6, -128, "#3a7a30", n=6, seed=6); F.leaves_cel(c, -40, 1980, 1.6, -55, "#2f6a2c", n=6, seed=3)
        F.mushroom_cel(c, 900, 1330, .9, cap="#d8483a")
    return [F.cel_draw(draw)]
def shadow10(): return [F.cel_draw(lambda c: F.contact(c, 545, 1150, 270, 36, .45))]

def shot10(c, f, st):
    a = act(st, "c5"); yaw = qn(a.get("head.yaw") or 0, [-1, -.5, 0, .5, 1])
    empt = 1 if cur(st, "c5") == "shake_exhale" else 0
    sac = q(sacp(a.get("sac") or 0), .1)
    mo, op = mouth_of(st, "c5", None, 0)
    m = (mo, q(op * .7, .1), .7) if mo else None
    bg = K("r10bg", row_back, 10, 1560, (760, 330, 46), ((240, 180, .55),), (.6, -.8), 560, 7, 0.0)
    d = dxy(st, "c5")
    frame(c, st, [(bg,), (K("r10_sh", shadow10),), (K("r10_c5", l10, yaw, sac, m, empt), d[0], d[1]), (K("r10_fr", front10),)])

# ====================================================================== 4: worm's-eye from the mud: the gold ring, heads pop over the rim
GEO4 = dict(cx=540, cy=400, rx=540, ry=230)
POP4 = {"c5": (152, 180, 18), "c3": (126, 170, 14), "c1": (98, 220, 4), "c2": (72, 150, -10), "c4": (46, 160, -18)}   # rim angle, hp, vy
def bg4():
    F.CEL_LIGHT[0] = (.5, -1.0)
    def draw(c):
        F.pit_up_cel(c, floor_y=1270, sky=F.pal(12)[0], sun=(840, 300, 40), clouds=[(300, 260, .5), (650, 330, .32)], cloud=F.pal(12)[1],
                     puddle=(260, 1700, 170, 32), part="back", **GEO4)
    rgb, a = F.cel_draw(draw)
    return rgb
def lip4():
    F.CEL_LIGHT[0] = (.5, -1.0)
    def draw(c):
        F.pit_up_cel(c, part="lip", **GEO4)
        F.root_cel(c, [(-30, 760), (60, 900), (40, 1080), (110, 1250)], w=24, seed=3)
        F.root_cel(c, [(1110, 820), (1010, 990), (1040, 1180)], w=20, seed=5)
        F.contact(c, 770, 1410, 250, 34, .45); F.contact(c, 300, 1440, 300, 40, .45)
    return [F.cel_draw(draw)]
def l4_pop(kind, up):
    ang, hp, vy = POP4[kind]; a = math.radians(ang)
    cx, cy, rx, ry = GEO4["cx"], GEO4["cy"], GEO4["rx"], GEO4["ry"]
    bx = cx + rx * math.cos(a); by = cy + ry * math.sin(a)
    y = by - hp * .95 + (1 - up) * hp * 1.15
    fkw = (("look", (0, -1)), ("open", .15)) + ((("lid", .55),) if kind == "c5" else ())
    rgb, al = frog_layer(kind, bx, y, hp, "curious", fkw, vy=vy, vp=-4, pose="sit", pk=12)[0]
    rgb, al = rot_items(rgb, al, (ang - 90) * .3, bx, by)
    return [(rgb, al * ell_mask(cx, cy, rx * .985, ry * .985))]
def l4_f2(blink):
    return frog_layer("frog2", 680, 1070, 440, "hopeful", (("look", (-.1, 1)), ("blink", blink), ("corners", .7)), vy=30, vp=2, head=(0, -4, 0), pk=12)
def l4_f1(blink):
    return frog_layer("frog1", 290, 1200, 400, "dazed", (("blink", blink),), vy=-30, vp=4, pose="flat", head=(0, -4, 8), pk=12)

def shot4(c, f, st):
    a = act(st, "crowd")
    lay = [(K("p4bg", bg4),)]
    for k in ("c5", "c3", "c1", "c2", "c4"):
        up = float(a.get(k + ".up") or 0)
        if up <= .03: continue
        lay.append((K("p4_" + k, l4_pop, k, qn(min(up, 1.06), [.35, .7, 1.0, 1.06])),))
    lay.append((K("p4lip", lip4),))
    d1 = dxy(st, "frog1"); d2 = dxy(st, "frog2")
    lay.append((K("p4_f1", l4_f1, bool(act(st, "frog1").get("blink"))), d1[0], d1[1]))
    lay.append((K("p4_f2", l4_f2, bool(act(st, "frog2").get("blink"))), d2[0], d2[1]))
    frame(c, st, lay)

# ====================================================================== 40: frog 2 in the cold, watching their mouths, a smile starting
GEO40 = dict(cx=540, cy=150, rx=560, ry=190)
COLD_BANDS = ["#8e8a8c", "#7e7c84", "#706e7c", "#646676", "#5a5e72", "#52586c", "#4c5468", "#465066"]
def bg40():
    F.CEL_LIGHT[0] = (.0, -1.0)
    def draw(c):
        F.pit_up_cel(c, floor_y=1300, sky=F.pal("cold")[0], sun=None, clouds=[(300, 120, .45), (760, 170, .35)], cloud=F.pal("cold")[1],
                     bands=COLD_BANDS, floor_col=("#6e6a70", "#5a5a66"), puddle=(220, 1720, 150, 30), part="all", **GEO40)
        F.root_cel(c, [(-30, 520), (60, 700), (30, 900), (90, 1100)], w=22, col="#6a5450", seed=3)
        F.root_cel(c, [(1110, 600), (1000, 800), (1040, 1020)], w=20, col="#6a5450", seed=5)
        import random as _r
        r = _r.Random(40)
        for i in range(7): F.stone_cel(c, r.uniform(40, W - 40), r.uniform(1380, 1880), r.uniform(28, 50), r.uniform(18, 30), col="#8a8488", seed=500 + i)
        for i in range(6): F.pebbles(c, r.uniform(40, W - 40), r.uniform(1360, 1880), n=4, s=1.3, col="#8a8488", seed=520 + i)
        F.root_cel(c, [(640, 1560), (780, 1530), (930, 1580), (1110, 1540)], w=16, col="#6a5450", seed=541, twigs=2)
        F.contact(c, 545, 1290, 330, 40, .45)
    rgb, a = F.cel_draw(draw)
    return rgb
def l40(blink, lift):
    return frog_layer("frog2", 540, 790, 600, "watch", (("blink", blink), ("corners", .45 + lift * .4), ("grin", .1 + lift * .06), ("look", (0, .85))),
                      vy=-26, vp=4, head=(0, -4, 0), pk="cold", key=(-.2, .6, .75), fill_k=.6)

def shot40(c, f, st):
    a = act(st, "frog2"); lift = 1 if (f - int(st.get("f0", 3926))) > 30 else 0
    d = dxy(st, "frog2")
    frame(c, st, [(K("p40bg", bg40),), (K("p40_f2", l40, bool(a.get("blink")), lift), d[0], d[1])])

# ====================================================================== 24: high over the shaft: the rim leans in, one small calm frog below
RIM24 = (540, 1000, 640, 560); FLOOR24 = (540, 1260, 280, 115)
RING24 = {"c3": (218, 230, 22), "c5": (241, 250, 14), "c1": (267, 280, 4), "c4": (294, 220, -10), "c6": (318, 250, -20)}
def bg24():
    F.CEL_LIGHT[0] = (.3, -1.0)
    rgb, a = F.cel_draw(lambda c: F.pit_down_cel(c, rim=RIM24, floor=FLOOR24, P=F.pal(5), part="back"))
    return rgb
def lip24():
    def draw(c):
        F.pit_down_cel(c, rim=RIM24, floor=FLOOR24, P=F.pal(5), part="lip")
        F.leaves_cel(c, -40, 1980, 1.7, -55, "#2f6a2c", n=6, seed=2); F.leaves_cel(c, 1120, 1990, 1.6, -128, "#3a7a30", n=6, seed=6)
    return [F.cel_draw(draw)]
def l24_ring(kind, lean, op):
    ang, hp, vy = RING24["c1" if kind == "c2" else kind]
    a = math.radians(ang); cx, cy, rx, ry = RIM24
    bx = cx + rx * math.cos(a); by = cy + ry * math.sin(a)
    bx += (cx - bx) * .06 * lean; by += 40 * lean
    hp = hp * (1 + .08 * lean)
    if kind == "c2":
        y1 = by + 10 - .78 * hp
        return frog_layer("c2", bx + 6, y1 - .37 * hp, .4 * hp, "furious", (("open", 0), ("look", (0, -.8))), vy=vy, vp=20, sac=sacp(2.0) * .8, pk=5,
                          mouth=("shout", op, 1.0))
    fkw = (("open", 0), ("look", (0, -.9))) + ((("lid", 1.0),) if kind == "c5" else ())
    sac = .8 if kind == "c1" else sacp(2.0, kind) * (.85 if kind == "c4" else 1.0)
    rgb, al = frog_layer(kind, bx, by + 10 - .78 * hp, hp, "furious", fkw, vy=vy, vp=20, pose="sit",
                         head=(0, 14 + 10 * lean, 0), sac=sac, pk=5, mouth=("shout", op, 1.0))[0]
    return [rot_items(rgb, al, (270 - ang) * .35, bx, by)]
def l24_f2(look, blink):
    return frog_layer("frog2", 540, 1085, 240, "calm_up", (("blink", blink), ("look", (0, .3 + .6 * look))), vy=20, vp=40, head=(0, -10 - 22 * look, 0),
                      pk=5, key=(-.2, .85, .45))

def shot24(c, f, st):
    a = act(st, "crowd")
    lean = qn(prog(st, "crowd", "lean_in"), [0, .5, 1])
    jaw = a.get("jaw"); op = qn(.35 + .65 * clamp01(jaw if jaw is not None else .6), [.6, .8, 1.0])
    a2 = act(st, "frog2")
    look = qn(prog(st, "frog2", "look_up_calm"), [0, .5, 1])
    dx, dy = dxy(st, "crowd"); d2 = dxy(st, "frog2")
    lay = [(K("p24bg", bg24),), (K("p24_f2", l24_f2, look, bool(a2.get("blink"))), d2[0], d2[1]), (K("p24lip", lip24),)]
    for k in ("c3", "c6", "c5", "c4", "c1", "c2"):
        lay.append((K("p24_" + k, l24_ring, k, lean, op), dx, dy))
    frame(c, st, lay)

# ====================================================================== 6: the crane up the wall (one tall drawing, the eye climbs)
K6 = .45                                   # the climb is the beats' pan_y x K6: a frog face is in frame on every frame
TOFF = int(2600 * K6); TALL = TOFF + 1980; LIP6 = 820; MUD6 = TOFF + 1260; HOLE6 = 1520
def _tall(fn):
    S = skia.Surface(W, TALL); c = S.getCanvas(); c.clear(skia.ColorTRANSPARENT); fn(c)
    return F.cel_np(S)

def tall_back():
    F.CEL_LIGHT[0] = (.5, -1.0)
    def draw(c):
        F.rim_below_cel(c, lip_y=LIP6, part="back", sun=(640, 300, 46), clouds=((220, 200, .6), (800, 120, .45)), P=F.pal(12))
    rgb, a = _tall(draw)
    rgb[LIP6 + 60:] = rgb[LIP6 - 40]
    return rgb

BANDS6 = ["#c99a62", "#b5845a", "#a88060", "#a07458", "#94705c", "#8a6a5e", "#80666a", "#75626a", "#6a6070", "#5e5e72", "#565c70", "#4f5a70"]
def tall_front():
    """the wall from the lip to the mud: strata warm at the top, cool below; roots, a root knot, stones, the worm's hole, the mud floor"""
    import random as _r
    F.CEL_LIGHT[0] = (.5, -1.0)
    r = _r.Random(6)
    def draw(c):
        nb = len(BANDS6)
        ys = [LIP6 + i * (MUD6 + 80 - LIP6) / nb for i in range(nb)] + [TALL + 40]
        for i, col in enumerate(BANDS6):
            y0 = ys[i]
            pts = [(-40, y0)] + [(x, y0 + 14 * math.sin(x / 150 + i * 1.7)) for x in range(0, W + 80, 90)] + [(W + 40, TALL + 40), (-40, TALL + 40)]
            p = F._smooth(pts, True, k=.12)
            F.inked(c, p, col, 4.8, shade=skia.Path().addRect(skia.Rect.MakeLTRB(-40, y0 + (ys[i + 1] - y0) * .55, W + 40, TALL + 40)), shade_col=F._shade(col, .88))
            F.soil_marks(c, p, 0, y0, W, min(TALL, ys[i + 1] + 20), col, n=90, seed=60 + i, s=1.2)
        for i in range(14):
            y = r.uniform(LIP6 + 150, MUD6 - 80); F.stone_cel(c, r.uniform(40, W - 40), y, r.uniform(28, 64), r.uniform(18, 40), col="#9a8e86", seed=100 + i)
        for i in range(12):
            F.pebbles(c, r.uniform(40, W - 40), r.uniform(LIP6 + 100, MUD6 - 40), n=r.randint(3, 5), s=1.3, col="#a09088", seed=200 + i)
        for i in range(4):                                   # roots hanging from the lip and through the upper wall
            x0 = r.uniform(60, W - 60); y0 = LIP6 + 20 + r.uniform(0, 400); L = r.uniform(300, 600)
            F.root_cel(c, [(x0, y0)] + [(x0 + r.uniform(-90, 90) * t, y0 + L * t) for t in (.3, .6, .85, 1.0)], w=r.uniform(14, 22), seed=i + 3, twigs=5)
        F.root_cel(c, [(-40, 1250), (240, 1320), (420, 1260), (700, 1380), (W + 40, 1330)], w=30, seed=31, twigs=7)    # the root knot
        F.root_cel(c, [(380, 1270), (420, 1400), (360, 1560)], w=18, seed=32, twigs=3)
        c.drawOval(skia.Rect.MakeLTRB(620 - 70, HOLE6 - 44, 620 + 70, HOLE6 + 44), F._fill("#3a2a28"))                    # the worm's hole
        c.drawOval(skia.Rect.MakeLTRB(620 - 70, HOLE6 - 44, 620 + 70, HOLE6 + 44), F._stroke(F.CEL_INK, 6))
        fl = F._smooth([(-40, MUD6 + 20), (300, MUD6 - 10), (640, MUD6 + 5), (W + 40, MUD6 - 15), (W + 40, TALL + 40), (-40, TALL + 40)], True, k=.15)
        c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, MUD6), (0, TALL)], colors=[F._col("#7a6a5c"), F._col("#5e5a60")])))
        c.drawPath(fl, F._stroke(F.CEL_INK, 5.5))
        F.soil_marks(c, fl, 0, MUD6, W, TALL, "#7a6a5c", n=120, seed=77, s=1.3)
        for i in range(8): F.stone_cel(c, r.uniform(30, W - 30), r.uniform(MUD6 + 260, TALL - 60), 26, 16, col="#8a7e7a", seed=300 + i)
        F.puddle_cel(c, 200, MUD6 + 420, 150, 28, sky="#ffe8c0")
        F.contact(c, 720, MUD6 + 30, 250, 34, .45); F.contact(c, 380, MUD6 + 30, 210, 30, .45)
        top = [(x, LIP6 - 18 + 6 * math.sin(x / 70)) for x in range(-40, W + 80, 60)]                                   # the turf lip
        bot = [(x, LIP6 + 26 + r.uniform(-8, 14)) for x in range(W + 40, -80, -45)]
        F.inked(c, F._smooth(top + bot, True, k=.14), "#5a8a3a", 5.5, shade=skia.Path().addRect(skia.Rect.MakeLTRB(-40, LIP6 + 8, W + 40, LIP6 + 60)), shade_col="#3e6a34")
        F.grass_band(c, LIP6 - 8, s=1.15, col="#6ab040", seed=41, step=40)
    rgb, a = _tall(draw)
    return (rgb, a, (0, 0))

ROW6 = {"c3": (150, 300, -260, 18), "c4": (900, 260, -240, -18), "c5": (110, 360, 0, 16), "c1": (520, 380, 20, 4), "c6": (930, 330, -10, -16)}
def l6_crowd(wide):
    out = []
    for k in ("c3", "c4", "c5", "c6", "c1"):
        x, hp, dy, vy = ROW6[k]; y = on_lip(LIP6, hp, dy)
        face = ("gasp" if k == "c4" else "wide") if wide else "curious"
        fkw = (("look", (0, -1)), ("open", .3 if wide else .2)) + ((("lid", .6),) if k == "c5" else ())
        out += frog_layer(k, x, y, hp, face, fkw, vy=vy, vp=-6, pose="sit", pk=12)
    x1, hp1, dy1, _ = ROW6["c1"]; y1 = on_lip(LIP6, hp1, dy1)
    out += frog_layer("c2", x1 + 8, y1 - .37 * hp1, .4 * hp1, "wide" if wide else "curious", (("look", (0, -1)),), vy=-12, vp=-6, pk=12)
    return out
def l6_frogs(gulp, b2, b1):
    a = frog_layer("frog1", 380, 975, 340, "wide" if gulp else "curious", (("look", (.1, 1)), ("blink", b1), ("open", 0)), vy=-30, vp=2,
                   head=(0, -4 + 6 * gulp, 0), pk=12)
    b = frog_layer("frog2", 720, 960, 420, "hope_look", (("look", (-.1, 1)), ("blink", b2)), vy=30, vp=2, head=(0, -4, 0), pk=12)
    return a + b
def worm_draw(c, state):
    x, y = 620, 1040                                   # layer drawn at wall y 1800: the hole at wall y 2840
    if state == "out":
        pts = [(x, y), (x + 50, y - 70), (x + 20, y - 170), (x + 70, y - 240)]
        pth = F._smooth(pts, False)
        c.drawPath(pth, F._stroke(F.CEL_INK, 68)); c.drawPath(pth, F._stroke("#e8909a", 56))
        c.drawPath(F._smooth([(x - 10, y - 4), (x + 34, y - 70), (x + 6, y - 165)], False), F._stroke("#f4b0b8", 12))
        for px, py in pts[1:3]:
            c.drawLine(px - 24, py + 6, px + 24, py - 6, F._stroke("#b05a6a", 5))
        for dx in (-16, 16):
            ex, ey = x + 70 + dx, y - 262
            c.drawCircle(ex, ey, 15, F._fill("#ffffff")); c.drawCircle(ex, ey, 15, F._stroke(F.CEL_INK, 4.5)); c.drawCircle(ex, ey + 3, 6.5, F._fill("#1a1014"))
        mo = skia.Rect.MakeLTRB(x + 58, y - 236, x + 82, y - 210)
        c.drawOval(mo, F._fill("#5a1a24")); c.drawOval(mo, F._stroke(F.CEL_INK, 4))
    else:
        r = skia.Rect.MakeLTRB(x - 24, y - 30, x + 24, y + 6)
        c.drawOval(r, F._fill("#e8909a")); c.drawOval(r, F._stroke(F.CEL_INK, 5))
def l6_worm(state):
    return [F.cel_draw(lambda c: worm_draw(c, state))]

def shot6(c, f, st):
    cam = dict(st.get("camera") or {}); pan = -float(cam.get("pan_y") or 0.0) * K6; cam["pan_y"] = 0.0
    st2 = dict(st); st2["camera"] = cam
    wide = 1 if prog(st, "crowd", "eyes_wide") >= .5 else 0
    gulp = 1 if cur(st, "frog1") == "sit_lookup_gulp" else 0
    b2 = bool(act(st, "frog2").get("blink")); b1 = bool(act(st, "frog1").get("blink"))
    worm = "in" if cur(st, "worm", "out") == "in" else "out"
    oy = -TOFF + pan
    back = K("t6back", tall_back); front = K("t6front", tall_front)
    with drift(c, st, r=6.0), SL.camera(c, st2):
        F.put(c, back, 0, oy)
        F.put(c, K("t6crowd", l6_crowd, wide), 0, oy)
        F.put(c, front, 0, oy)
        F.put(c, K("t6worm", l6_worm, worm), 0, oy + HOLE6 - 1040)
        F.put(c, K("t6frogs", l6_frogs, gulp, b2, b1), 0, oy + TOFF)

from stubs import table
SHOTS = {}
SHOTS.update({"4": shot4, "5": shot5, "6": shot6, "7": shot7, "8": shot8, "9": shot9, "10": shot10, "11": shot11,
              "22": shot22, "23": shot23, "24": shot24, "39": shot39, "40": shot40, "41": shot41})
