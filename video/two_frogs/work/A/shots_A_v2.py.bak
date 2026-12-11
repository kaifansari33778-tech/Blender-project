"""shots_A.py - Artist A: two_frogs shots 4-11, 22-24, 39-41 (the crowd's world and the payoff frames).

Every shot = a raw place (frogs_cast.Pit ray-cast through the shot's camera + the rim lip) and one kept sprite per frog per
drawing STATE (the frog redrawn for that camera: frogs_cast.Frog), each finished with the shot's light pass and ONE fixed
grade (frogs_cast.Shot: black point <= .05, gamma .45-2.6, frog saturation restored), kept in build/cache_A/.
Per frame the shot reads the beats (st["actors"]: drawing / drawing_b / blend >= .5 = B on screen; the continuous channels
sac, jaw, cK.up, lids, head.yaw, dx, dy) and quantises them into states (a few steps each), so moves are held on the beat grid
and only kept images are placed. Captions are never drawn here.
Preview: python3 work/A/prev.py <shot> [frames...]   (from video/two_frogs)"""
import os, sys, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import frogs_cast as F
from frogs_cast import D, Plane, Cam, ellipse, poly, spline, rast, W, H, LIN
import scenelib as SL

KP = F.Keeper(os.path.join(HERE, "cache_A"), "A1")
PIT = F.Pit()
VER = "5"

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def cur(st, aid, default=None):
    a = act(st, aid)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]
def blend(st, aid, name=None):
    """0..1 progress toward drawing_b (extrapolated values kept), 0 if B is not `name`"""
    a = act(st, aid); b = a.get("blend")
    if b is None: return 0.0
    if name is not None and a.get("drawing_b") != name: return 0.0
    return float(b)
def ch(st, aid, k, default=None):
    v = act(st, aid).get(k); return default if v is None else v
def q(x, step): return round(float(x) / step) * step
def qn(x, steps):
    """nearest of a list"""
    return min(steps, key=lambda s: abs(s - float(x)))

def sac_size(v, kind=""):
    """the beats' sac channel -> Frog sac size (1 shout = .55, 2 balloon = head size, C4 2.6-2.7 = bigger than his body)"""
    if v is None: return 0.0
    v = float(v)
    if v <= 0: return 0.0
    if v <= 1: return .55 * v
    if kind == "c4" and v > 2: return 1.0 + (v - 2) * 1.3
    return .55 + (v - 1) * .45

_WORDS = None
def mouth_of(st, aid, default_mouth, default_open):
    """speaker mouths: the beats' 'mouth' channel (talk/open/o) or the drawing's own"""
    m = act(st, aid).get("mouth")
    if m == "talk": return "open", .4
    if m == "open": return "open", .7
    if m == "o": return "o", .55
    return default_mouth, default_open

def aim(eye, P, sx, sy, f, up=(0, 1, 0), roll=0.0, cx=540.0, cy=960.0):
    """the camera at eye that puts world point P at screen (sx, sy)"""
    tgt = np.array(P, float)
    for _ in range(60):
        cam = Cam(eye, tuple(tgt), f=f, up=up, roll=roll, cx=cx, cy=cy)
        x, y = cam.pt(P); dd = cam.depth(tgt)
        if abs(x - sx) < .1 and abs(y - sy) < .1: break
        tgt = tgt + cam.r * (x - sx) / f * dd - cam.u * (y - sy) / f * dd
    return cam

def camkey(cam):
    return "%s%s%s%.1f" % (np.round(cam.e, 3), np.round(cam.r, 4), np.round(cam.u, 4), cam.f)

def sun_px(cam, sun):
    S = F.sun_dir(sun if sun is not None else 10)
    P = cam.e + S * 1000
    if cam.depth(P) < 1: return None
    return cam.pt(P)

import contextlib
@contextlib.contextmanager
def drift(c, st, r=18.0, period=120.0, over=1.045):
    """idle life for held states: a slow circular camera drift (0.5 px every frame, never stopping) with a 3 % over-scan"""
    f = float(st.get("f0", 0)) + float(st.get("lf", 0)); a = 2 * math.pi * f / period
    c.save(); c.translate(r * math.cos(a), r * math.sin(a)); c.translate(W / 2, H / 2); c.scale(over, over); c.translate(-W / 2, -H / 2)
    try: yield
    finally: c.restore()

def frame(c, st, S, items, extra=None):
    """the finished bg under the camera (with a bleed), then items [(layer, state, dict(dx, dy, alpha, clip))]"""
    with drift(c, st), SL.camera(c, st):
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-40, -60, W + 40, H + 60), LIN)
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = dict(it[2]) if len(it) > 2 else {}
            clip = kw.pop("clip", None)
            if clip is not None: c.save(); c.clipPath(clip, skia.ClipOp.kIntersect, True)
            F.put(c, S.layer(nm, stt), **kw)
            if clip is not None: c.restore()
        if extra: extra(c)

def motes(c, f, box, n=26, seed=3, col=(255, 236, 196), speed=.35):
    """drifting dust in the light, drawn live (holds must live)"""
    r = np.random.default_rng(seed); x0, y0, x1, y1 = box
    p = skia.Paint(AntiAlias=True)
    for i in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); ph = r.uniform(0, 6.28); rr = r.uniform(1.6, 3.6); sp = r.uniform(.5, 1.3)
        xx = x + 18 * math.sin(f * .013 * sp + ph); yy = y0 + ((y - y0 - f * speed * sp) % (y1 - y0))
        p.setColor(skia.Color(*col, int(120 + 100 * math.sin(f * .05 + ph) ** 2)))
        c.drawCircle(xx, yy, rr, p)

# ====================================================================== the light
def L_back(cam, sun, glow_xy=None, k=1.0, haze=(220, 760), pal=None, rays=False, extra_glow=()):
    """the depthlight back light: the sun (or its haze over the rim) behind the subject"""
    pal = pal or F.sky_pal(sun)
    gx, gy = glow_xy if glow_xy is not None else (sun_px(cam, sun) or (540, 300))
    core = D.C(pal["core"]); near = D.C(pal["near"])
    L = dict(glow=[(gx, gy, 560, near, .42 * k, 1.6), (gx, gy, 150, core, .45 * k, 2.4)] + list(extra_glow),
             haze=[(haze[0], haze[1], D.mix(pal["near"], "#ffffff", .2), .16 * k)],
             bloom=(.78, .32, (1, .84, .62)), vig=.16, sat=.97)
    return L

def pit_bg(cam, sun, lip=(120, 240), dof=5.0, near_y=-2.5, lipn=900):
    """the pit through cam + the lip; the wall below the lip softened like a lens (it is not the subject)"""
    r = PIT.render(cam, sun)
    img = r["img"]
    if dof:
        soft = cv2.GaussianBlur(img, (0, 0), dof)
        m = (r["wall"] & (r["P"][..., 1] < near_y)).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
        img = img * (1 - m) + soft * m
    pl = Plane(); pl.rgb[:] = img; pl.a[:] = 1
    if lip: PIT.lip(pl, cam, sun, lip[0], lip[1], n=lipn)
    return pl.rgb.copy()

# ====================================================================== generic crowd painting through a world camera
def crowd_M(kind, phi, lean, scale=1.0, r_off=None, turn=0.0, up=1.0, lift=0.0):
    """M for a crowd frog on the west rim at angle phi; up 0..1 raises it over the lip (0 = sunk below the rim)"""
    sc = F.SPECIES[kind]["scale"] * scale
    ro = (.9 * sc) if r_off is None else r_off
    o = PIT.rim_pt(phi, ro, -(1 - up) * 3.2 * sc + lift)
    heading = -phi - 90 + turn
    return (tuple(o), F._rot(heading, lean, 0), sc)

def paint_frogs(cam, sun, frogs, **kw):
    """frogs: [(Frog, M)] painted back to front onto one frog Plane"""
    pl = Plane(); pl.frog = True; infos = []
    for fr, M in sorted(frogs, key=lambda fm: -cam.depth(np.array(fm[0 if False else 1][0], float))):
        infos.append(fr.paint(pl, cam, M, Lw=kw.get("Lw", F.sun_dir(sun)), fill_k=kw.get("fill_k", .9),
                              rim=kw.get("rim", F.sky_pal(sun)["rim"]), rim_k=kw.get("rim_k", 1.0),
                              glow=kw.get("glow", (F.sky_pal(sun)["near"], .6))))
    return pl, infos

def on_head(kind_base, M_base, fr_base, dz=.15):
    """M for a small frog sitting on another frog's head (C2 on C1)"""
    O, Rm, sc = M_base
    top = fr_base.hp((0, 2.42, 1.0 - dz))
    p = np.array(O) + Rm @ (top * sc)
    return p, Rm

# ====================================================================== THE RIM ROW FROM BELOW (5, 11, 22, 39, 41)
ROW_PHI = {"c3": 163.0, "c5": 171.0, "c1": 180.0, "c4": 190.0, "c6": 199.0}
ROW_SCALE = {"c3": .66, "c5": .68, "c1": .6, "c4": 1.0, "c6": .85, "c2": .95}

def row_cam(n):
    c4 = PIT.rim_pt(ROW_PHI["c4"], .5, .6)
    if n in ("11", "39", "41"):
        return aim((6.5, -7.0, -2.0), PIT.rim_pt(181, .5, .6), 540, 900, 2760)
    if n == "5":
        return aim((7.0, -30.0, -1.0), PIT.rim_pt(181, .8, .8), 540, 860, 3700)
    if n == "22":
        return aim((7.5, -20.0, -1.0), PIT.rim_pt(181, .8, .8), 540, 860, 2900)
    if n == "7":
        return aim((10.6, 1.9, 0.0), PIT.rim_pt(181, .8, .9), 540, 840, 2400)

def row_frog(kind, st_):
    """a crowd frog of the row from a state tuple: (face, open, sac, nod, look_y, extra)"""
    face, op, sac, nod, lky, xt = st_
    pose = "lounge" if kind == "c1" else ("lifted" if xt and xt.startswith("lifted") else ("leap" if xt == "hop" else "sit"))
    kw = {}
    if face in ("shout", "scream", "furious", "cheer", "cheer_wide", "straining", "speak", "gasp", "wide", "curious", "o"):
        kw["open"] = op
    if kind == "c5" and face not in ("cheer", "cheer_wide"): kw["lid"] = 1.0
    if kind == "c5" and face in ("cheer", "cheer_wide"): kw["lid"] = .55
    if kind == "c6" and xt == "shut": kw["lid"] = 1.0
    look = (0, lky)
    if xt and "blink" in xt: kw["blink"] = True
    if face in ("shout", "scream", "furious"): kw["down"] = .2                 # a jeer: the corners dragged down
    if face in ("cheer", "cheer_wide"):                                        # the payoff: the same mouths turned UP
        kw["up"] = .45 if kind == "c2" else .3
        if kind == "c4": kw["blink"] = True                                    # C4 beams with his eyes shut
    fr = F.Frog(kind, pose, head=(0, 18 + nod * 16, 0), face=F.FACE(face, look=look, **kw), sac=sac if sac > 0 else 0,
                sac_empty=sac < 0, paddle=1.0 if xt == "lifted_b" else 0.0, seed=sum(map(ord, kind)) % 7)
    return fr

JEER = ("shout", "scream", "furious")
CHEER = ("cheer", "cheer_wide")
def face_marks(pl, info, kind, face):
    """brows drawn over the eyes in screen space (the model's brows hide from below): hard V brows on a jeer, high arched
    brows on the payoff; C4's shut eyes as happy arcs; a round wet highlight on a cheering sac"""
    if not info or "eyes" not in info: return
    hpx = info.get("hpx", 0)
    if hpx < 40: return
    E = sorted(zip(info["eyes"], info.get("eye_r", [hpx * .2] * 2)), key=lambda e: e[0][0])
    (x0, y0), (x1, y1) = E[0][0], E[1][0]; r = max(E[0][1], E[1][1]); ink = "#2a1812"
    for ex, ey, s in ((x0, y0, -1), (x1, y1, 1)):
        if face in JEER:
            inner = (ex - s * r * .8, ey - r * .55); outer = (ex + s * r * .95, ey - r * 1.15)
            mid = ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - r * .08)
            pl.stroke([outer, mid, inner], hpx * .045, hpx * .03, ink, alpha=1.0, taper=(.1, .2))
        elif face in CHEER:
            pl.stroke([(ex - r * .8, ey - r * 1.15), (ex, ey - r * 1.55), (ex + r * .8, ey - r * 1.15)], hpx * .04, hpx * .03, ink, alpha=1.0, taper=(.2, .2))
            if kind == "c4":
                pl.stroke([(ex - r * .6, ey + r * .15), (ex, ey - r * .35), (ex + r * .6, ey + r * .15)], hpx * .05, hpx * .04, ink, alpha=1.0, taper=(.1, .1))
    if face in CHEER and info.get("sac"):
        x, y, rr = info["sac"]
        pl.add(ellipse(x - rr * .35, y - rr * .38, rr * .34, rr * .2, -30), "#ffffff", alpha=.6, blur=max(1, rr * .05))
        pl.add(ellipse(x - rr * .5, y - rr * .5, rr * .08, rr * .06), "#ffffff", alpha=.9)
        pl.add(ellipse(x + rr * .45, y + rr * .3, rr * .2, rr * .1, 40), "#fff0c0", alpha=.35, blur=max(1, rr * .06))

def build_row(n, sun, pre=None, median=38.0, members=("c3", "c5", "c1", "c2", "c4", "c6"), lean=None, L=None, phi=None, scale=None, glow=None, paint_kw=None, c2_free=False):
    cam = row_cam(n); PH = phi or ROW_PHI; SC = scale or ROW_SCALE
    leanv = lean or {"c3": 30, "c5": 28, "c1": 22, "c4": 30, "c6": 30, "c2": 30}
    def M_of(kind, st_):
        lift = 0.0; turn = 0.0; ln = leanv.get(kind, 28)
        xt = st_[5] if st_ else None
        if kind == "c4" and xt and "rock" in xt: ln -= 14
        if kind == "c4" and xt and xt.startswith("lifted"): lift = 0.0
        if kind == "c2" and not c2_free:
            fr1 = row_frog("c1", ("bored", 0, 0, 0, 0, None))
            M1 = crowd_M("c1", PH["c1"], leanv["c1"], SC["c1"])
            p, Rm = on_head("c1", M1, fr1)
            return (tuple(p), F._rot(-PH["c1"] - 90, ln, 0), F.SPECIES["c2"]["scale"] * SC["c2"])
        return crowd_M(kind, PH[kind], ln, SC[kind], lift=lift, turn=turn)
    def bg():
        return pit_bg(cam, sun, (152, 212))
    def mk_layer(kind):
        def fn(st_):
            fr = row_frog(kind, st_)
            pl, infos = paint_frogs(cam, sun, [(fr, M_of(kind, st_))], **(paint_kw or {}))
            face_marks(pl, infos[0], kind, st_[0])
            return [pl]
        fn.__name__ = "row_" + kind
        return fn
    layers = {k: mk_layer(k) for k in members}
    sp = sun_px(cam, sun)
    gl = glow or (540, 520)
    Lr = L or L_back(cam, sun, gl, k=.75, haze=(150, 600))
    ref = {k: ("shout", .7, .55, 0, -.7, None) for k in members}
    S = F.Shot(KP, n, bg, layers, Lr, ref, median=median, ver=VER + "r" + camkey(cam) + repr(sorted(PH.items())) + repr(sorted(SC.items())) + repr(paint_kw) + repr(sorted(leanv.items())) + ("free" if c2_free else ""), pre=pre, protect=.9)
    S.cam = cam; S.M_of = M_of
    return S

_S = {}
def srch():
    """a short hash of the calling mk function's source: any change to a camera or layout in it re-bakes that shot"""
    import inspect, hashlib
    return hashlib.sha1(inspect.getsource(inspect.currentframe().f_back.f_code).encode()).hexdigest()[:10]

def get(n, mk):
    if n not in _S: _S[n] = mk()
    return _S[n]

def row_items(S, sts, st, aid_dy="crowd", order=("c3", "c5", "c1", "c2", "c4", "c6"), extra_dy=None):
    a = act(st, aid_dy); dx, dy = float(a.get("dx") or 0), float(a.get("dy") or 0)
    out = []
    for k in order:
        if k not in sts or sts[k] is None: continue
        ddx, ddy = dx, dy
        if extra_dy and k in extra_dy: ddx += extra_dy[k][0]; ddy += extra_dy[k][1]
        out.append((k, sts[k], dict(dx=ddx, dy=ddy)))
    return out

# ---------------------------------------------------------------- shot 11: the tiniest frog, the biggest sac
def _row_states_11(st, f, cheer=False, cold=False):
    """the states of 11's row at frame f (also 39 and 41)"""
    jaw = act(st, "crowd").get("jaw")
    op = qn(jaw if jaw is not None else .7, [.35, .7, 1.0])
    nod = 0.0
    if cur(st, "crowd") == "nod_once" or blend(st, "crowd", "nod_once") > 0:
        b = blend(st, "crowd", "nod_once"); nod = qn(max(0, min(1, b)), [0, .5, 1])
    sacv = act(st, "crowd").get("sac"); sz = q(sac_size(sacv if sacv is not None else 1.0), .1)
    face = "cheer" if cheer else "shout"
    sts = {}
    szc = q(sz * 1.12, .1) if cheer else sz                                   # the payoff: rounder sacs
    for k in ("c3", "c5", "c1", "c2", "c6"):
        sts[k] = (face, op if nod < .5 else .35, szc if k != "c2" else q(szc * .9, .1), nod, -.7 if not cheer else -.3, "shut" if (k == "c6" and not cheer) else None)
    a4 = act(st, "c4"); j4 = a4.get("jaw"); m4, o4 = mouth_of(st, "c4", "open", .9)
    o4 = qn(j4 if j4 is not None else o4, [.5, .75, 1.0])
    s4 = a4.get("sac"); dr = cur(st, "c4", "shout_34")
    sz4 = q(sac_size(s4 if s4 is not None else (2.0 if "balloon" in dr else 1.0), "c4") * (1.75 if "balloon" in dr else 1.0), .15)
    face4 = ("cheer_wide" if cheer else "scream") if "balloon" in dr else ("cheer" if cheer else "shout")
    rock = "rock" if ("balloon" in dr) else None
    if a4.get("blink"): face4 = face4  # the beats' blink on C4 (39/41): shut eyes
    sts["c4"] = (face4, o4, sz4, 0, -.6, rock if not a4.get("blink") else (rock or "") + "|blink")
    return sts

PHI11 = {"c3": 171.3, "c5": 175.8, "c1": 180.0, "c4": 186.6, "c6": 190.4}
SC11 = {"c3": .9, "c5": .88, "c1": .6, "c4": 1.0, "c6": 1.15, "c2": .95}
ORDER11 = ("c3", "c5", "c1", "c2", "c6", "c4")
def mk11(n="11", pre=None, sun=9, L=None, median=38.0):
    return build_row(n, sun, pre=pre, median=median, L=L, phi=PHI11, scale=SC11, glow=(540, 400))

def shot11(c, f, st):
    S = get("11", lambda: mk11("11"))
    frame(c, st, S, row_items(S, _row_states_11(st, f), st, order=ORDER11), extra=lambda c_: motes(c_, f, (60, 260, 1020, 900), seed=11))


# ====================================================================== STAGED CLOSE-UPS: each frog painted with its own camera
def back_L(vy, up=.55, side=.35):
    """a back light in the frog's frame for a frog_cam at view yaw vy: behind the frog, up, a little to one side"""
    a = math.radians(vy)
    v = np.array([-math.sin(a) * .8 + math.cos(a) * side, up, -math.cos(a) * .8 - math.sin(a) * side * 0])
    return tuple(v / np.linalg.norm(v))

def staged_cam(kind, vy, vp, x, y, head_px, anchor=(0, 1.9, 1.0)):
    """a frog_cam putting the head point at (x, y) with the head about head_px wide"""
    sc = F.SPECIES[kind]["scale"]
    ppu = head_px / (2.44 * sc)
    return F.frog_cam(vy, vp, x, y, ppu, anchor=np.array(anchor) * sc)

def paint_staged(fr, cam, sun, vy, glow=.6, fill_k=.9, rim_k=1.0, tint=None, M=None, Lw=None, sat=1.0):
    pl = Plane(); pl.frog = True
    sc = fr.P["scale"]
    info = fr.paint(pl, cam, (M[0], M[1], sc) if M else ((0, 0, 0), np.eye(3), sc), Lw=Lw or back_L(vy), fill_k=fill_k,
                    rim=F.sky_pal(sun)["rim"], rim_k=rim_k, glow=(F.sky_pal(sun)["near"], glow), tint=tint, sat=sat)
    return pl, info

def soft_plane(pl, s=3.0, haze=None, k=0.0):
    pl.rgb = cv2.GaussianBlur(pl.rgb, (0, 0), s); pl.a = cv2.GaussianBlur(pl.a, (0, 0), s)
    if haze is not None and k:
        hc = np.array(D.C(haze), np.float32)
        pl.rgb = pl.rgb * (1 - k) + hc * pl.a[..., None] * k
    return pl

def ferns(pl, sun, x0, x1, ybase, ytop, n=9, seed=4, k=1.0):
    """back-lit fern stems and fronds standing on the rim (dark, rimmed with the sun colour)"""
    rng = np.random.default_rng(seed); pal = F.sky_pal(sun)
    for i in range(n):
        x = rng.uniform(x0, x1); top = rng.uniform(ytop, (ytop + ybase) / 2); bend = rng.uniform(-60, 60)
        pts = [(x, ybase), (x + bend * .3, (ybase + top) / 2), (x + bend, top)]
        w = rng.uniform(5, 9) * k
        col = D.mix("#1e2a16", "#34401e", rng.random())
        pl.stroke(pts, w, w * .4, col, taper=(0, .4))
        for t in np.linspace(.15, .95, 9):
            px = x + bend * t ** 1.4; py = ybase + (top - ybase) * t
            ln = (1 - t * .7) * rng.uniform(50, 80) * k
            for sg in (-1, 1):
                pl.stroke([(px, py), (px + sg * ln * .6, py - ln * .25), (px + sg * ln, py + ln * .05)], w * .9, 1.5, col, taper=(.05, .6))
        pl.stroke(pts, 2.0, 1.0, pal["rim"], alpha=.5, taper=(.1, .5))

def rim_bg(cam, sun, lip=(140, 220), dof=4.0, fern=None, blur_all=0.0):
    img = pit_bg(cam, sun, lip, dof=dof, near_y=-1.5)
    if blur_all: img = cv2.GaussianBlur(img, (0, 0), blur_all)
    if fern:
        pl = Plane(); pl.rgb[:] = img; pl.a[:] = 1
        ferns(pl, sun, *fern); img = pl.rgb.copy()
    return img

def put_items(S, spec):
    return [(k, v[0], v[1]) for k, v in spec if v is not None]

# ---------------------------------------------------------------- 8: the Top Comment, chin on the rim
def mk8():
    sun = 11
    cam = aim((-7.6, -1.4, .6), PIT.rim_pt(180, 0, 0), 540, 1010, 1300)
    c1cam = staged_cam("c1", 26, 14, 540, 720, 430)
    c2cam = staged_cam("c2", 22, 4, 545, 590, 150)
    c6cam = staged_cam("c6", 35, 4, 790, 560, 150)
    def bg(): return rim_bg(cam, sun, (150, 210), fern=(620, 1050, 1000, 520, 5, 8, .9))
    def l_c1(stt):
        sac, mo, op, lid = stt
        fr = F.Frog("c1", "lounge", head=(0, 6, 0), face=F.FACE("speak", mouth=mo, open=op, lid=lid, look=(0, -.7)), sac=sac)
        return [paint_staged(fr, c1cam, sun, 28)[0]]
    def l_c2(stt):
        nod, mo, op, blink = stt
        fr = F.Frog("c2", "sit", head=(0, 10 + nod * 28, 0), face=F.FACE("eager", mouth=mo, open=op, look=(0, -.6), blink=blink))
        return [paint_staged(fr, c2cam, sun, 22)[0]]
    def l_c6(stt):
        pose, face, lid, op = stt
        fr = F.Frog("c6", pose, head=(0, 8, 0), face=F.FACE(face, lid=lid, open=op, look=(0, -.8)), sac=.4 if face == "shout" else 0)
        return [soft_plane(paint_staged(fr, c6cam, sun, 35)[0], 1.2)]
    L = L_back(cam, sun, (560, 330), haze=(250, 700))
    S = F.Shot(KP, "8", bg, dict(c1=l_c1, c2=l_c2, c6=l_c6), L, dict(c1=(.6, "open", .4, .5)), median=44, ver=VER + srch(), protect=.9)
    return S

def shot8(c, f, st):
    S = get("8", mk8)
    a1 = act(st, "c1"); sac = q(sac_size(a1.get("sac") or 0) , .1)
    mo, op = mouth_of(st, "c1", "line", 0)
    lid = .42 if cur(st, "c1") == "speak_sac_swell" else .34
    s1 = (sac, mo, q(op, .1), lid)
    a2 = act(st, "c2"); nod = qn(max(0, min(1, blend(st, "c2", "nod"))), [0, .5, 1])
    mo2, op2 = mouth_of(st, "c2", "smile", .3)
    s2 = (nod, mo2, q(op2, .1), bool(a2.get("blink")))
    d6 = cur(st, "c6", "offscreen_right"); a6 = act(st, "c6")
    s6 = None
    if d6 == "hop_in": s6 = ("sit", "shout", 1.0, .7)          # the hop is carried by dx/dy: a "leap" pose seen from here is a smear
    elif d6 == "land_eyes_shut": s6 = ("sit", "shout", 1.0, .8)
    elif d6 == "look_down_open": s6 = ("sit", "gasp", 0.0, .45)
    items = []
    if s6 and 790 + float(a6.get("dx") or 0) > 985: s6 = None          # never a half frog at the edge: he enters with his whole head
    if s6: items.append(("c6", s6, dict(dx=float(a6.get("dx") or 0), dy=float(a6.get("dy") or 0))))
    items += [("c1", s1, dict(dx=float(a1.get("dx") or 0), dy=float(a1.get("dy") or 0))),
              ("c2", s2, dict(dx=float(a1.get("dx") or 0) + float(a2.get("dx") or 0), dy=float(a1.get("dy") or 0) + float(a2.get("dy") or 0)))]
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (80, 230, 1000, 800), seed=8))

# ---------------------------------------------------------------- 9: the Concern Troll
def mk9():
    sun = 10
    cam = aim((-12.4, 1.3, -6.0), PIT.rim_pt(165, 1.0, .6), 700, 760, 1400)
    c3cam = staged_cam("c3", -30, 6, 540, 690, 470)
    bgcam5 = staged_cam("c5", -40, 2, 770, 640, 210)
    bgcam1 = staged_cam("c1", -40, 2, 930, 690, 250)
    def bg(): return rim_bg(cam, sun, None, dof=0, blur_all=2.5)
    def l_c3(stt):
        tilt, lids, mo, op = stt
        fr = F.Frog("c3", "sit", head=(-6 * tilt, 14 - 4 * tilt, 20 * tilt), face=F.FACE("pity" if tilt > .4 else "blank", lid=.05 + lids,
                                                                                         mouth=mo, open=op, look=(.3, -.25)))
        return [paint_staged(fr, c3cam, sun, -30)[0]]
    def l_bg(stt):
        nod = stt
        a = paint_staged(F.Frog("c1", "lounge", head=(0, 6 + nod * 22, 0), face=F.FACE("bored", look=(0, -.6))), bgcam1, sun, -40)[0]
        b = paint_staged(F.Frog("c5", "sit", head=(0, 10 + nod * 22, 0), face=F.FACE("weary")), bgcam5, sun, -40)[0]
        F.over(a, b)
        return [soft_plane(a, 3.0, F.sky_pal(sun)["near"], .18)]
    L = L_back(cam, sun, (330, 360), haze=(250, 700))
    return F.Shot(KP, "9", bg, dict(c3=l_c3, bgrow=l_bg), L, dict(c3=(1.0, .3, "open", .4), bgrow=0.0), median=44, ver=VER + srch())

def shot9(c, f, st):
    S = get("9", mk9)
    b = blend(st, "c3", "tilt_pity"); tilt = qn(max(0, min(1.06, b)), [0, .5, 1.0])
    lids = qn(min(.18, .18 * (ch(st, "c3", "lids", 0) or 0)), [0, .09, .18])
    mo, op = mouth_of(st, "c3", "frown", 0)
    a = act(st, "c3")
    nod = 0.0
    ab = act(st, "crowd_bg")
    if ab.get("drawing_b") == "nod" or ab.get("drawing") == "nod": nod = qn(max(0, min(1, blend(st, "crowd_bg", "nod") if ab.get("drawing") != "nod" else 1)), [0, .5, 1])
    items = [("bgrow", nod, dict(dx=float(ab.get("dx") or 0), dy=float(ab.get("dy") or 0))),
             ("c3", (tilt, lids, mo, q(op, .1)), dict(dx=float(a.get("dx") or 0), dy=float(a.get("dy") or 0)))]
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (60, 230, 1020, 900), seed=9))

# ---------------------------------------------------------------- 10: the Doomer, from high over the pit
def mk10():
    sun = 10
    cam = aim((-6.0, 4.5, 1.0), PIT.rim_pt(182, 2.0, .5), 540, 860, 1100)
    c5cam = staged_cam("c5", 8, 34, 540, 740, 480)
    def bg(): return rim_bg(cam, sun, (150, 215), dof=0, fern=(80, 1000, 900, 240, 10, 10, 1.1), blur_all=1.5)
    def l_c5(stt):
        yaw, sac, mo, op, empt = stt
        fr = F.Frog("c5", "sit", head=(yaw * 12, 26, 0), face=F.FACE("exhale" if empt > .5 else "weary", mouth=mo, open=op), sac=sac)
        return [paint_staged(fr, c5cam, sun, 8, Lw=back_L(8, up=.75))[0]]
    L = L_back(cam, sun, (600, 300), haze=(230, 640))
    return F.Shot(KP, "10", bg, dict(c5=l_c5), L, dict(c5=(0, .3, "line", 0, 0)), median=38, ver=VER + srch())

def shot10(c, f, st):
    S = get("10", mk10)
    a = act(st, "c5"); yaw = qn(a.get("head.yaw") or 0, [-1, -.5, 0, .5, 1])
    sac = q(sac_size(a.get("sac") or 0), .15)
    mo, op = mouth_of(st, "c5", "frown", 0)
    empt = qn(max(0, min(1, blend(st, "c5", "shake_exhale"))), [0, 1])
    frame(c, st, S, [("c5", (yaw, sac, mo, q(op, .1), empt), dict(dx=float(a.get("dx") or 0), dy=float(a.get("dy") or 0)))],
          extra=lambda c_: motes(c_, f, (60, 230, 1020, 700), seed=10))

# ---------------------------------------------------------------- 23: the Reply Guy shouts, the bullfrog does not move (red sun)
def mk23():
    sun = 6
    cam = aim((-7.4, -1.0, -1.2), PIT.rim_pt(180, 0, 0), 540, 1110, 1250)
    c1cam = staged_cam("c1", 25, 14, 540, 860, 450)
    c2cam = staged_cam("c2", 15, 4, 545, 645, 240)
    def bg(): return rim_bg(cam, sun, (150, 210), fern=(60, 1040, 1110, 600, 6, 23, .9))
    def l_c1(stt):
        fr = F.Frog("c1", "lounge", head=(0, 6, 0), face=F.FACE("unmoved", look=(0, -.5)))
        return [paint_staged(fr, c1cam, sun, 25)[0]]
    def l_c2(stt):
        look, sac, face, mo, op = stt
        fr = F.Frog("c2", "sit", head=(0, 12 + look * 30, 0), face=F.FACE(face, mouth=mo, open=op, look=(0, -.5 - look * .5)), sac=sac)
        return [paint_staged(fr, c2cam, sun, 15, glow=.9)[0]]
    L = L_back(cam, sun, (700, 300), haze=(240, 600))
    return F.Shot(KP, "23", bg, dict(c1=l_c1, c2=l_c2), L, dict(c1=0, c2=(0, .6, "shout", "open", .8)), median=42, ver=VER + srch(), protect=.9)

def shot23(c, f, st):
    S = get("23", mk23)
    a = act(st, "c2"); d = cur(st, "c2", "shout_on_c1")
    look = qn(max(0, min(1, blend(st, "c2", "look_down_c1") if d == "shout_on_c1" else 1)), [0, .5, 1])
    sacv = a.get("sac"); sac = q(sac_size(sacv if sacv is not None else 1.0), .1)
    if d == "sac_deflate_slow": face = "deflated"
    elif look >= .5: face = "hope_look"
    else: face = "shout"
    mo, op = mouth_of(st, "c2", "open" if face == "shout" else ("smile" if face == "hope_look" else "frown"), .8 if face == "shout" else 0)
    items = [("c1", 0), ("c2", (look, sac, face, mo, q(op, .1)), dict(dx=float(a.get("dx") or 0), dy=float(a.get("dy") or 0)))]
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (60, 230, 1020, 800), seed=23, col=(255, 200, 160)))

# ---------------------------------------------------------------- 40: frog 2 in the cold, watching their mouths
def cold(img):
    l = D.lum(img)[..., None]
    out = l + (img - l) * .45
    return np.clip(out * np.array([.82, .92, 1.08], np.float32) + np.array([.0, .01, .04], np.float32), 0, 1)

def mk40():
    sun = 9
    cam = aim((4.0, -45.0, 2.0), PIT.rim_pt(180, 0, -14), 540, 380, 900)
    f2cam = staged_cam("frog2", -35, 10, 540, 760, 470)
    def bg():
        img = pit_bg(cam, sun, None, dof=6.0, near_y=-30)
        return img
    def l_f2(stt):
        blink, lift = stt
        fr = F.Frog("frog2", "sit", head=(0, -22, 0), face=F.FACE("watch", blink=blink, corners=.7 + lift * .2, grin=.13 + lift * .04, brow=-2, tilt=0))
        pl, info = paint_staged(fr, f2cam, sun, -35, Lw=back_L(-35, up=.8), fill_k=.7, glow=.3)
        if not blink:                                        # eyes bright: a catch-light in each, even in the cold
            for (ex, ey), er in zip(info["eyes"], info.get("eye_r", [40, 40])):
                pl.flat(ellipse(ex - er * .2, ey - er * .68, er * .13, er * .11), "#ffffff")
        return [pl]
    pal = F.sky_pal(sun)
    L = dict(glow=[(540, 120, 640, D.C("#d8e4f0"), .35, 1.6)], haze=[(200, 600, "#c8d4e0", .1)], bloom=(.8, .25, (.85, .9, 1.0)), vig=.18,
             vig_col=(.06, .08, .12), sat=.95)
    return F.Shot(KP, "40", bg, dict(frog2=l_f2), L, dict(frog2=(False, 0)), median=32, ver=VER + srch(), pre=cold, protect=.85)

def shot40(c, f, st):
    S = get("40", mk40)
    a = act(st, "frog2"); lift = 1 if (f - st.get("f0", 3926)) > 30 else 0
    frame(c, st, S, [("frog2", (bool(a.get("blink")), lift), dict(dx=float(a.get("dx") or 0), dy=float(a.get("dy") or 0)))],
          extra=lambda c_: motes(c_, f, (60, 230, 1020, 1000), seed=40, col=(210, 225, 245), speed=.2))

# ---------------------------------------------------------------- 39 / 41: the frame of 11, re-lit cold / stadium gold
def gold(img):
    """stadium gold: warm, but the darks stay deep (no lift) and the mid contrast goes up"""
    l = D.lum(img)[..., None]
    out = l + (img - l) * 1.12
    out = out * np.array([1.1, .97, .74], np.float32)
    return np.clip(.5 + (out - .5) * 1.18, 0, 1)

def mk39():
    sun = 9
    L = dict(glow=[(540, 420, 600, D.C("#c8d4e4"), .3, 1.6)], haze=[(300, 820, "#b8c4d4", .12)], bloom=(.8, .2, (.85, .9, 1.0)), vig=.2,
             vig_col=(.05, .07, .1), sat=.9)
    return build_row("39", sun, pre=cold, median=37, L=L, phi=PHI11, scale=SC11)

def mk41():
    sun = 9
    L = dict(glow=[(540, 330, 640, D.C("#ffd070"), .42, 1.5), (540, 330, 170, D.C("#fff4d0"), .45, 2.2)], haze=[(150, 520, "#ffd890", .08)],
             bloom=(.8, .25, (1, .85, .55)), vig=.2, sat=1.0)
    return build_row("41", sun, pre=gold, median=36, L=L, phi=PHI11, scale=SC11)

def shot39(c, f, st):
    S = get("39", mk39)
    frame(c, st, S, row_items(S, _row_states_11(st, f), st, order=ORDER11), extra=lambda c_: motes(c_, f, (60, 260, 1020, 900), seed=39, col=(210, 225, 245)))

def bloom_live(c, k):
    if k <= .01: return
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
    p.setShader(skia.GradientShader.MakeRadial((540, 260), 620, [skia.Color(255, 214, 120, int(110 * k)), skia.Color(255, 190, 90, int(35 * k)), skia.Color(255, 180, 80, 0)], [0, .45, 1]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)

def shot41(c, f, st):
    S = get("41", mk41)
    k = float((st.get("light") or {}).get("bloom") or 0)
    frame(c, st, S, row_items(S, _row_states_11(st, f, cheer=True), st, order=ORDER11), extra=lambda c_: (motes(c_, f, (60, 260, 1020, 900), seed=41, col=(255, 230, 170)), bloom_live(c_, k)))

# ---------------------------------------------------------------- 5: the row from below, every pupil drops; the latecomer hops in
def shot5(c, f, st):
    S = get("5", lambda: build_row("5", 11, median=32, paint_kw=dict(fill_k=.2, glow=(F.sky_pal(11)["near"], .12), rim_k=1.4), lean={"c3": 34, "c5": 30, "c1": 62, "c4": 34, "c6": 30, "c2": 40},
                                    phi=dict(ROW_PHI, c2=186.5, c4=193.0, c6=201.0), c2_free=True))
    b = blend(st, "crowd", "pupils_down"); look = -.25 - .75 * qn(max(0, min(1, b)), [0, .5, 1])
    sts = {}
    for k in ("c3", "c5", "c1", "c2", "c4"):
        lk = look if k != "c1" else .65 + (look + .25) * .53              # C1's eyes are seen from below: his drop stays inside the eye
        sts[k] = ("blank" if k != "c4" else "curious", .2, 0.0, 0, lk, None)
    d6 = cur(st, "c6", "offscreen_right"); a6 = act(st, "c6")
    if d6 == "gasping":
        sv = a6.get("sac"); sts["c6"] = ("gasp", .55, q(sac_size(sv or 0) * .8, .15), 0, look, None)
    elif d6 == "hop_in":
        sts["c6"] = ("gasp", .5, 0.0, 0, -.4, "hop")
    items = row_items(S, sts, st, extra_dy={"c6": (float(a6.get("dx") or 0), float(a6.get("dy") or 0))})
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (60, 260, 1020, 900), seed=5))

# ---------------------------------------------------------------- 22: the whole rim, red sun, every sac balloons
def shot22(c, f, st):
    S = get("22", lambda: build_row("22", 6, median=36, lean={"c3": 28, "c5": 26, "c1": 20, "c4": 28, "c6": 28, "c2": 28}))
    a = act(st, "crowd"); jaw = a.get("jaw"); op = qn(jaw if jaw is not None else .7, [.35, .7, 1.0])
    sz = q(sac_size(a.get("sac") if a.get("sac") is not None else 1.0), .15)
    face = "furious"
    sts = {k: (face, op, sz if k != "c2" else q(sz * .85, .15), 0, -.7, "shut" if k == "c6" else None) for k in ("c3", "c5", "c1", "c2", "c6")}
    a4 = act(st, "c4"); d4 = cur(st, "c4", "shout_34"); s4 = q(sac_size(a4.get("sac") or 1.0, "c4"), .15)
    if d4 in ("lifted", "lifted_b"): sts["c4"] = ("straining", .7, s4, 0, -.6, d4)
    else: sts["c4"] = ("furious", op, s4, 0, -.7, None)
    items = row_items(S, sts, st, extra_dy={"c4": (float(a4.get("dx") or 0), float(a4.get("dy") or 0))})
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (60, 260, 1020, 900), seed=22, col=(255, 190, 150)))

# ---------------------------------------------------------------- 7: across the pit, the whole comment section on one ledge
def shot7(c, f, st):
    S = get("7", lambda: build_row("7", 11, median=38, lean={"c3": 12, "c5": 10, "c1": 6, "c4": 12, "c6": 12, "c2": 10}))
    a = act(st, "crowd"); d = cur(st, "crowd", "row_far_rest")
    if d == "shout_round1":
        jaw = a.get("jaw"); op = qn(jaw if jaw is not None else .7, [.35, .7, 1.0]); sz = q(sac_size(a.get("sac") or 1.0), .15); face = "shout"
    else: op, sz, face = 0.0, 0.0, "blank"
    sts = {k: (face, op, sz if k != "c2" else q(sz * .85, .15), 0, -.5, "shut" if (k == "c6" and face == "shout") else None) for k in ("c3", "c5", "c1", "c2", "c4", "c6")}
    if act(st, "c6").get("blink"): sts["c6"] = sts["c6"][:5] + ("blink",)
    frame(c, st, S, row_items(S, sts, st), extra=lambda c_: motes(c_, f, (60, 230, 1020, 1100), seed=7))

# ---------------------------------------------------------------- 24: high over the centre: the rim leans in, one small calm frog below
RING_PHI = {"c3": 140.0, "c5": 160.0, "c1": 180.0, "c4": 200.0, "c6": 220.0}
def mk24():
    sun = 5
    cam = aim((4.0, 12.0, 0.0), (-1.5, -46, 0), 540, 1190, 860)
    f2cam = staged_cam("frog2", 20, 40, 540, 1095, 200)
    def M_of(kind, lean):
        if kind == "c2":
            fr1 = F.Frog("c1", "lounge", head=(0, 18, 0)); M1 = crowd_M("c1", RING_PHI["c1"], 22 + lean, .9)
            p, Rm = on_head("c1", M1, fr1)
            return (tuple(p), F._rot(-RING_PHI["c1"] - 90, 30 + lean, 0), F.SPECIES["c2"]["scale"] * 1.1)
        sc = {"c3": .9, "c5": .9, "c1": .9, "c4": 1.25, "c6": 1.1}[kind]
        return crowd_M(kind, RING_PHI[kind], 30 + lean, sc)
    def bg(): return pit_bg(cam, sun, (0, 360), dof=0, lipn=1400)
    def mk(kind):
        def fn(stt):
            lean, op = stt
            pose = "lounge" if kind == "c1" else "sit"
            kw = dict(open=op)
            if kind == "c5": kw["lid"] = 1.0
            fr = F.Frog(kind, pose, head=(0, 20, 0), face=F.FACE("furious", **kw), sac=sac_size(2.0, kind) if kind != "c4" else 1.3)
            pl, _ = paint_frogs(cam, sun, [(fr, M_of(kind, lean))])
            return [pl]
        fn.__name__ = "ring_" + kind
        return fn
    def l_f2(stt):
        look, blink = stt
        fr = F.Frog("frog2", "sit", head=(0, -10 - 25 * look, 0), face=F.FACE("calm_up", blink=blink, look=(0, .3 + .6 * look)))
        pl, _ = paint_staged(fr, f2cam, sun, 20, Lw=(.3, .8, .4), fill_k=1.0)
        return [pl]
    layers = {k: mk(k) for k in ("c3", "c5", "c1", "c2", "c4", "c6")}; layers["frog2"] = l_f2
    L = L_back(cam, sun, (540, 160), k=.7, haze=(120, 420))
    ref = {k: (0, .7) for k in ("c3", "c5", "c1", "c2", "c4", "c6")}; ref["frog2"] = (0, False)
    return F.Shot(KP, "24", bg, layers, L, ref, median=36, ver=VER + srch())

def shot24(c, f, st):
    S = get("24", mk24)
    a = act(st, "crowd"); lean = qn(max(0, min(1.06, blend(st, "crowd", "lean_in"))), [0, .5, 1]) * 14
    jaw = a.get("jaw"); op = qn(jaw if jaw is not None else .7, [.35, .7, 1.0])
    a2 = act(st, "frog2"); look = qn(max(0, min(1, blend(st, "frog2", "look_up_calm") if cur(st, "frog2") != "look_up_calm" else 1)), [0, .5, 1])
    items = [(k, (lean, op), dict(dx=float(a.get("dx") or 0), dy=float(a.get("dy") or 0))) for k in ("c3", "c6", "c5", "c4", "c1", "c2")]
    items.append(("frog2", (look, bool(a2.get("blink"))), dict(dx=float(a2.get("dx") or 0), dy=float(a2.get("dy") or 0))))
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (100, 500, 980, 1250), seed=24, col=(255, 200, 150), speed=.2))

# ---------------------------------------------------------------- 4: worm's-eye from the mud: the gold ring, heads pop over the rim
POP_ANG = {"c5": -62.0, "c3": -30.0, "c1": -2.0, "c2": 16.0, "c4": 34.0}   # o'clock as degrees from 12, clockwise
POP_HEAD = {"c5": 140, "c3": 135, "c1": 165, "c2": 95, "c4": 105}
def mk4():
    sun = 12
    cam = aim((2.2, -45.3, 1.2), (0, 0, 0), 540, 640, 1600, up=(-1, 0, 0))
    f2cam = staged_cam("frog2", 30, -2, 700, 1000, 300)
    f1cam = staged_cam("frog1", -35, 6, 465, 1035, 205)
    def bg():
        img = pit_bg(cam, sun, None, dof=0)
        pl = Plane(); pl.rgb[:] = img; pl.a[:] = 1
        PIT.opening(pl, cam, sun)
        # the mud near the lens: a dark wet bank across the bottom with puddles catching the gold ring
        mud = poly([(-50, 1150), (300, 1120), (700, 1165), (1130, 1130), (1130, 1980), (-50, 1980)])
        pl.grad(mud, [(0, "#4a3826"), (.4, "#3a2a1e"), (1, "#22180f")], (540, 1130), (540, 1920))
        rng = np.random.default_rng(4)
        for i in range(40):
            x, y = rng.uniform(-20, 1100), rng.uniform(1180, 1900); r = rng.uniform(4, 16) * (y / 1300)
            pl.flat(ellipse(x, y, r * 1.6, r * .6), D.mix("#4a3828", "#2a1e14", rng.random()), alpha=.45, blur=1.5)
        # wet mud, not discs: a darker damp patch, then thin broken streaks of the gold ring caught in it (low contrast)
        for (x, y, rx) in ((440, 1330, 170), (880, 1500, 140), (170, 1580, 130), (620, 1740, 220)):
            pl.multiply(ellipse(x, y, rx, rx * .2), (.72, .7, .74), alpha=.8, blur=10)
            for k in range(7):
                yy = y + rng.uniform(-.12, .12) * rx; ln = rx * rng.uniform(.25, .7); xx = x + rng.uniform(-.55, .55) * rx
                pl.stroke([(xx - ln / 2, yy), (xx + ln / 2, yy + rng.uniform(-2, 2))], rng.uniform(2, 4.5), 1.0, D.mix("#c89a60", "#7a5a3a", rng.random()),
                          alpha=rng.uniform(.25, .5), taper=(.3, .3), blur=1.2)
        pl.multiply(ellipse(720, 1215, 260, 40), (.3, .22, .2), alpha=.7, blur=12)
        pl.multiply(ellipse(300, 1165, 230, 32), (.3, .22, .2), alpha=.75, blur=10)
        return pl.rgb.copy()
    def lipfn(stt):
        pl = Plane(); PIT.lip(pl, cam, sun, 0, 360, n=1400, thick=.5); return [pl]
    ring = [p for p in PIT.rim_curve(cam, 0, 360, 240, y=.1) if p is not None]
    rc = np.mean(np.array(ring), 0); rr = float(np.mean(np.linalg.norm(np.array(ring) - rc, axis=1)))
    def mk(kind):
        def fn(up):
            """a face leaning over the rim, seen from below, its head pointing out of the ring; up 0..1 slides it in over the edge"""
            hp = POP_HEAD[kind]; ang = math.radians(POP_ANG[kind])
            fcam = staged_cam(kind, 0, -30, 540, 960, hp)
            pose = "lounge" if kind == "c1" else "sit"
            kw = {"lid": .55} if kind == "c5" else {}
            fr = F.Frog(kind, pose, head=(0, 36, 0), face=F.FACE("curious", look=(0, -1), open=.15, **kw))
            pl = paint_staged(fr, fcam, sun, 0, fill_k=1.0, glow=.35)[0]
            dist = rr - hp * .8 * up + hp * .6 * (1 - up)
            tx, ty = rc[0] + dist * math.sin(ang), rc[1] - dist * math.cos(ang)
            Mx = cv2.getRotationMatrix2D((540, 960), -math.degrees(ang) - 180, 1.0); Mx[0, 2] += tx - 540; Mx[1, 2] += ty - 960
            pl.rgb = cv2.warpAffine(pl.rgb, Mx, (W, H), flags=cv2.INTER_LINEAR); pl.a = cv2.warpAffine(pl.a, Mx, (W, H), flags=cv2.INTER_LINEAR)
            return [pl]
        fn.__name__ = "pop_" + kind
        return fn
    def l_f2(stt):
        blink = stt
        fr = F.Frog("frog2", "sit", head=(0, -16, 0), face=F.FACE("hopeful", look=(0, 1), blink=blink))
        fr.mud = .05
        return [paint_staged(fr, f2cam, sun, 30, Lw=back_L(30, up=.75), fill_k=.55, rim_k=1.0)[0]]
    def l_f1(stt):
        blink = stt
        fr = F.Frog("frog1", "flat", head=(0, -4, 8), face=F.FACE("dazed", blink=blink))
        return [paint_staged(fr, f1cam, sun, -35, Lw=back_L(-35, up=.75), fill_k=.6, rim_k=1.3, glow=.3, tint=("#9aa070", .3))[0]]
    layers = {k: mk(k) for k in ("c5", "c3", "c1", "c2", "c4")}
    layers.update(lip=lipfn, frog2=l_f2, frog1=l_f1)
    wp = np.array(cam.pt(PIT.rim_pt(180, 0, .1))); vv = (wp - rc) / np.linalg.norm(wp - rc); spt = rc + vv * rr * .86
    L = L_back(cam, sun, (float(spt[0]), float(spt[1])), k=.8, haze=(700, 950))
    ref = dict(frog2=False, frog1=False, c1=1.0, lip=0)
    S = F.Shot(KP, "4", bg, layers, L, ref, median=36, ver=VER + srch(), protect=.9)
    S.ring = poly(ring)
    return S

def shot4(c, f, st):
    S = get("4", mk4)
    a = act(st, "crowd"); items = []
    for k in ("c5", "c3", "c1", "c2", "c4"):
        up = float(a.get(k + ".up") or 0)
        if up <= .02: continue
        items.append((k, qn(min(up, 1.06), [.35, .7, 1.0, 1.06]), dict(clip=S.ring)))
    items.append(("lip", 0))
    for k in ("frog1", "frog2"):
        ak = act(st, k); items.append((k, bool(ak.get("blink")), dict(dx=float(ak.get("dx") or 0), dy=float(ak.get("dy") or 0))))
    frame(c, st, S, items, extra=lambda c_: motes(c_, f, (200, 200, 900, 800), seed=4, speed=.15))

# ---------------------------------------------------------------- 6: the crane up the wall (one tall picture, a moving eye)
TALL = 4660; TOFF = 2600; FOOT_ROW = 3580
def crane_rays():
    """per row: the eye rises with the row and tilts from looking down at the floor (bottom) to looking up at the faces (top)"""
    rows = np.arange(TALL, dtype=np.float64) + .5
    eye_y = np.zeros(TALL); pitch = np.zeros(TALL)
    for i, r in enumerate(rows):
        if r <= FOOT_ROW:
            t = r / FOOT_ROW; p = math.radians(22 + (-8 - 22) * t); h = 7.5 - r / 68.0
            eye_y[i] = max(h - 13 * math.tan(p), -43.2); pitch[i] = p
        else:
            t = (r - FOOT_ROW) / (TALL - FOOT_ROW); eye_y[i] = -43.2; pitch[i] = math.radians(-8 + (-48 + 8) * t)
    xs = (np.arange(W, dtype=np.float64) + .5 - 540) / 1150.0
    fwd = np.stack([-np.cos(pitch), np.sin(pitch), np.zeros(TALL)], 1)           # looking west, tilted
    right = np.array([0, 0, -1.0])
    d = fwd[:, None, :] + xs[None, :, None] * right[None, None, :]
    d /= np.linalg.norm(d, axis=2, keepdims=True)
    e = np.zeros((TALL, W, 3)); e[..., 0] = 3.0; e[..., 1] = eye_y[:, None]
    return e, d, eye_y, pitch

def tall_glow(img, x, y, r, col, k, falloff=2.0):
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32)
    g = np.exp(-(np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r) ** falloff)[..., None] * np.array(D.C(col), np.float32) * k
    return 1 - (1 - img) * (1 - np.clip(g, 0, 1))

class Crane:
    def __init__(self):
        self.sun = 12; self.pal = F.sky_pal(12); self._raw = None; self._prm = None
        e, d, ey, pt = crane_rays(); self.ey, self.pt = ey, pt
        r0 = 500
        self.topcam = Cam((3.0, ey[r0], 0.0), (3.0 - math.cos(pt[r0]), ey[r0] + math.sin(pt[r0]), 0.0), f=1150, cx=540, cy=r0)
        self.f2cam = staged_cam("frog2", 30, 12, 700, 950, 300)
        self.f1cam = staged_cam("frog1", -32, 12, 370, 975, 250)
        import inspect
        self.src = F._deep_src(crane_rays) + inspect.getsource(Crane) + inspect.getsource(crowd6) + inspect.getsource(frogs6) + inspect.getsource(worm6) + VER
    def raw(self):
        if self._raw is None:
            def mk():
                e, d, _, _ = crane_rays()
                r = PIT.render(self.topcam, self.sun, rays=(e, d))
                img = r["img"]
                pl = Plane.__new__(Plane); pl.rgb = img.copy(); pl.a = np.ones(img.shape[:2], np.float32); pl.ink_k = 1.0
                return pl.rgb
            self._raw = F.arr_cache(KP, "crane6", mk, VER, F._deep_src(crane_rays))
        return self._raw
    def finish(self, img, y0=0):
        img = tall_glow(img, 540, 330 - y0, 600, self.pal["near"], .5, 1.6)
        img = tall_glow(img, 540, 330 - y0, 170, self.pal["core"], .5, 2.2)
        img = D.bloom(img, .78, .3, tint=(1, .84, .62))
        img = F.grade_fixed(img, self.prm())
        img = F.warm_darks(img)
        l = D.lum(img)[..., None]; img = np.clip(l + (img - l) * .9, 0, 1)
        return np.clip(cv2.GaussianBlur(img, (0, 0), 1.0) * .3 + img * .7, 0, 1)
    def prm(self):
        if self._prm is None:
            self._prm = KP.json("prm6", lambda: F.grade_params2(self.raw()[TOFF:TOFF + H], 36.0), self.src)
        return self._prm
    def bg(self):
        def mk():
            img = self.raw().copy()
            # the near mud: out of focus and quieter, ramped in below the wall foot (no hard edge)
            r0 = FOOT_ROW + 20; sub = img[r0:]
            rows = np.arange(sub.shape[0], dtype=np.float32)[:, None, None]
            w = D.smoothstep(0, 260, rows)
            t = rows / max(1, sub.shape[0] - 1)
            mud = np.array(D.C("#5a4230"), np.float32) * (1 - t) + np.array(D.C("#2e2218"), np.float32) * t
            soft = cv2.GaussianBlur(sub, (0, 0), 7) * .4 + mud * .6
            img[r0:] = sub * (1 - w) + soft * w
            pl = Plane.__new__(Plane)
            # the rim lip on the top window (a frame-sized plane through the top camera)
            p2 = Plane(); p2.rgb[:] = img[:H]; p2.a[:] = 1; PIT.lip(p2, self.topcam, self.sun, 140, 220, n=900); img[:H] = p2.rgb
            # the mud bank at the foot: contact shadows under the frogs
            p3 = Plane(); p3.rgb[:] = img[TOFF:TOFF + H]; p3.a[:] = 1
            p3.multiply(ellipse(700, 1170, 230, 34), (.3, .22, .2), alpha=.7, blur=12); p3.multiply(ellipse(380, 1160, 190, 30), (.3, .22, .2), alpha=.7, blur=12)
            img[TOFF:TOFF + H] = p3.rgb
            return self.finish(img)
        return KP.kept("s6_bg", mk, self.src, self.prm())
    def layer(self, nm, stt, y0, fn):
        def mk():
            pls = fn(stt)
            raw = self.raw()[y0:y0 + H]
            img = D.compose([(p, {}) for p in pls], base=raw.copy())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = self.finish(np.pad(img, ((y0, TALL - y0 - H), (0, 0), (0, 0))))[y0:y0 + H]
            fin = F.restore_sat(fin, img, a, .8)
            rgb, al, (x0, yy0) = F.sprite_of(fin, np.clip(a * 1.01, 0, 1))
            return rgb, al, (x0, yy0 + y0)
        return KP.kept("s6_%s_%s" % (nm, str(stt).replace(" ", "")), mk, self.src, self.prm(), repr(stt))

def crowd6(stt):
    S = _S["6"]; wide = stt
    pls = []
    fr_list = []
    for k in ("c3", "c5", "c1", "c4"):
        kw = {"lid": 1.0} if k == "c5" else {}
        face = F.FACE("wide" if wide >= .5 else "curious", look=(0, -1), open=.25 + .2 * wide, **kw)
        if k == "c4" and wide >= .5: face = F.FACE("gasp", look=(0, -1), open=.6)
        fr_list.append((F.Frog(k, "lounge" if k == "c1" else "sit", head=(0, 24, 0), face=face), crowd_M(k, ROW_PHI[k], 34, ROW_SCALE[k] * 1.1)))
    fr1 = F.Frog("c1", "lounge", head=(0, 24, 0)); M1 = crowd_M("c1", ROW_PHI["c1"], 34, ROW_SCALE["c1"] * 1.1)
    p, Rm = on_head("c1", M1, fr1)
    fr_list.append((F.Frog("c2", "sit", head=(0, 20, 0), face=F.FACE("wide" if wide >= .5 else "curious", look=(0, -1), open=.3)),
                    (tuple(p), F._rot(-ROW_PHI["c1"] - 90, 36, 0), F.SPECIES["c2"]["scale"] * .95)))
    pl, _ = paint_frogs(S.topcam, 12, [(fr, (M[0], M[1], M[2])) for fr, M in fr_list])
    return [pl]

def frogs6(stt):
    S = _S["6"]; gulp, b2, b1 = stt
    a = paint_staged(F.Frog("frog2", "sit", head=(0, -14, 0), face=F.FACE("hope_look", look=(0, 1), blink=b2)), S.f2cam, 12, 30, Lw=(.2, .9, .2), fill_k=1.0)[0]
    b = paint_staged(F.Frog("frog1", "sit", head=(0, -12 + gulp * 6, 0), face=F.FACE("wide" if gulp > .5 else "curious", look=(0, 1), open=.1, blink=b1)), S.f1cam, 12, -32, Lw=(.2, .9, .2), fill_k=1.0)[0]
    F.over(b, a); b.frog = True
    return [b]

def worm6(stt):
    """a pink worm half out of its hole in the wall (startled dot eyes), or pulled back in (only the tip)"""
    pl = Plane(); x, y = 600, 1040; k = 1.9
    P = lambda dx, dy: (x + dx * k, y + dy * k)
    pl.multiply(ellipse(x, y + 6 * k, 40 * k, 26 * k), (.45, .36, .3), alpha=.6, blur=8)
    pl.flat(ellipse(x, y, 34 * k, 22 * k), "#1e140e")
    pl.ink(ellipse(x, y, 34 * k, 22 * k), 5, F.INK_W)
    if stt == "out":
        path = [P(0, 0), P(30, -40), P(10, -95), P(40, -130)]
        body = D.taper_poly(path, 30 * k, 24 * k, taper=(0, .2))
        D.form(pl, body, "#e8909a", light=(-.4, -.6, .7), shade="#a04a5a", rim="#ffd0a0", rim_dir=(.3, -1, 0), ink=7, ink_col=F.INK_W)
        pts = D.sample_spline(path, 20)
        for n in range(5):
            px, py, tx, ty = pts[int((.2 + n * .14) * 19)]
            pl.stroke([(px - ty * 13 * k, py + tx * 13 * k), (px + ty * 13 * k, py - tx * 13 * k)], 4, 4, "#b05a6a", alpha=.7)
        for dx in (-9, 9):
            ex, ey = P(40 + dx, -138)
            pl.flat(ellipse(ex, ey, 8 * k, 10 * k), "#ffffff"); pl.ink(ellipse(ex, ey, 8 * k, 10 * k), 3, F.INK_W)
            pl.flat(ellipse(ex, ey + 2 * k, 3.5 * k, 4.5 * k), "#1a1014")
        mx, my = P(40, -118)
        pl.flat(ellipse(mx, my, 6 * k, 7 * k), "#5a1a24"); pl.ink(ellipse(mx, my, 6 * k, 7 * k), 3, F.INK_W)
    else:
        pl.flat(ellipse(x + 4 * k, y - 4 * k, 14 * k, 10 * k), "#e8909a"); pl.ink(ellipse(x + 4 * k, y - 4 * k, 14 * k, 10 * k), 4, F.INK_W)
    return [pl]

def shot6(c, f, st):
    if "6" not in _S: _S["6"] = Crane()
    S = _S["6"]
    cam = dict(st.get("camera") or {}); pan = -float(cam.get("pan_y") or 0.0); cam["pan_y"] = 0.0
    st2 = dict(st); st2["camera"] = cam
    wide = qn(max(0, min(1, blend(st, "crowd", "eyes_wide"))), [0, 1])
    gulp = qn(max(0, min(1, blend(st, "frog1", "sit_lookup_gulp"))), [0, 1])
    b2 = bool(act(st, "frog2").get("blink")); b1 = bool(act(st, "frog1").get("blink"))
    worm = "in" if blend(st, "worm", "in") >= .5 else "out"
    oy = -TOFF + pan
    with drift(c, st, r=20.0, over=1.045), SL.camera(c, st2):
        img, (x0, y0) = S.bg()
        c.drawImageRect(img, skia.Rect.MakeXYWH(-40, oy - 60, W + 80, TALL + 120), LIN)
        c.drawImage(img, 0, oy, LIN)
        if pan > 900: F.put(c, S.layer("crowd", wide, 0, crowd6), dy=oy)
        if pan < 2000: F.put(c, S.layer("frogs", (gulp, b2, b1), TOFF, frogs6), dy=oy)
        if 50 < pan < 2500: F.put(c, S.layer("worm", worm, 1800, worm6), dy=oy)
        motes(c, f, (60, 100, 1020, 1800), seed=6, speed=.3)

from stubs import table
SHOTS = {}
SHOTS.update({"4": shot4, "5": shot5, "6": shot6, "7": shot7, "8": shot8, "9": shot9, "10": shot10, "11": shot11,
              "22": shot22, "23": shot23, "24": shot24, "39": shot39, "40": shot40, "41": shot41})
