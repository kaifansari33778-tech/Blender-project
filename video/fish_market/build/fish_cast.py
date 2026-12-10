"""fish_cast.py - THE SHARED CAST FILE of fish_market. OWNER: Artist A. B and C import it READ-ONLY (import fish_cast as FC) and ask A
for changes. Built on agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from video/crow_resentment/build/crow_cast.py
(itself copied from genius_habits): Cam, form_m, the ball head and face, hair on the ball, beanie, flat cap, arms, folds, mottle, knit,
Keeper (kept-picture cache), put, sprite_of, grade_params / grade_fixed / finish (one fixed grade per shot, black point clamped <= .05),
the light pass, clouds, the source-tag plate and restore(). Added by the Director: grade_clamp() (the crow lesson clamp: black <= .05,
gamma .45-2.6) and keep_mix() (the crow lesson: mix a character's PAINTED colours back in inside its mask after the warm grade, so black
uniforms, the dog, the mustard hoodie and the kraft notebook never go brown).

STATUS: CAST_READY = True (Artist A, 2026-12-10): the hero, the notebook, both trios, the assistants, the fishmonger, the newcomer and mum
are usable and their API is frozen (only additions from now on). WORKSHOP_READY marks the workshop layout (below).

CHANGES (newest last; every edit to this file changes its hash, so B and C re-bake their kept pictures):
  A ~15:50 UTC  hero, notebook (6 states), person/OUTFIT (13 outfits), pinch_hand, ball; CAST_READY = True.
  A             fishmonger hat 'paper' = a white PEAKED cap (a peakless paper cap read as a skullcap). sleeve() default w = hr * 1.0.
  A ~15:52 UTC  Workshop() layout + WS_CAM_DEFS, WS_TOD, WS_HERO, WS_SEATS, WS_LAMPS, WS_WIN, WS_DOOR_R; WORKSHOP_READY = True.
  A ~16:35 UTC  ONE BATCH - RE-BAKE (B request 1 + 4, lead note; C requests 1 + 2):
                - torso(): a SHAPED torso (neck, rounded shoulders sloping out, chest, narrowing to the waist, soft hem) instead of the
                  straight pillar; info sh_l / sh_r now at the shoulder line. Every cast member changes.
                - sleeve(): the shoulder end is ONE shape with a round cap (no square epaulette end); the arm hangs from the shoulder.
                - hood_back(): fuller, the hood bunched at the neck.
                - curly_hair() / form_m mask crop clamped at the frame edge (hero at hx < ~120 crashed in D.dome): draw at the edge directly.
                - notebook(view='back'): a plain kraft back (the ghost MY 5-YEAR PLAN is gone).
                - OUTFIT['newcomer'] hair = 'bob' (the brief's short dark bob). Cardigan / shirt buttons stop at the hem.
  A ~16:50 UTC  CONT-01 (critic v1): hero(..., sleeves='rolled'|'down'|None, roll_at=.5). From shot 18 to the end call
                hero(look='builder', sleeves='rolled') so BOTH forearms show white with the rolled cuff. roll_at .35-.55 (lower =
                more forearm). For shot 21 before the gag, pass sleeves=None and give each arm its own roll (.5 or None). RE-BAKE.

API (all painters draw into a depthlight Plane p; L = light direction TO the key (x right, y down, z toward the viewer); rd = 2D screen
direction toward the BACK light = the rim side; r = head radius in px; yaw + turns the figure to screen RIGHT; pitch + tips the face DOWN):
  hero(..., look='builder', sleeves='rolled', roll_at=.45)   both sleeves rolled (CONT-01: every builder shot from 18 on).
  HSPEC(**face)   eyes open|wide|closed|happy|squint|half, lid 0..1, brows calm|angry|sad|up|raised|smug|skeptic, mouth smile|flat|frown|
                  open|o|grit|laugh|talk|smirk, look (x, y), marks ('blush','sweat','cheekline','forehead'). Round 'wide' eyes = shock only
                  (the shot-19 double-take).
  hero(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, bottom=6.5, arms=[dict(sh='near'|'far'|'left'|'right'|(x, y), hand=(x, y), bend=.18,
       hr=r*.3, hold=fn(p, hand), hand_under=fn(p, hand), front=True, before_head=True, roll=None)], look='plain'|'builder',
       shrug=0..1, hunch=0..1, w=1, lean=0, earbuds=True, strap=True, pocket=True, face=fn(p) (over the face), prop=fn(p) (after the torso,
       BEFORE the front arms: the notebook clutched at the chest), before_torso=fn(p), head=True, head_dx, head_dy) -> anchors dict
       (near/far/left/right shoulders, bm torso mask, crown, nose, chin, mouth, ear_r, ear_l).
       Plain: mustard hoodie, white tee at the neck, cream drawstrings, wired white earbuds round the neck, charcoal backpack strap on his
       right shoulder, short dark CURLY hair (curls all round: rear views show curls, ear and nape, never a blank egg).
       Builder: + safety goggles pushed up on the forehead, a pencil behind his right ear, sleeves rolled (arms roll .55 by default).
       Chest-up: keep hy + r*bottom below the frame edge (never a floating hem).
  hero_head(...)  the head alone (same args, look, face).
  NOTEBOOK: notebook(p, quad, L, rd, state, view='cover'|'spread'|'back', ink=8, thick=None, gloss=0) -> full-frame alpha (keep_mix it).
       quad = 4 screen corners TL, TR, BR, BL (any perspective); nb_quad(x, y, w, ang, persp=(kx, ky), spread=False) builds one
       (persp kx>0: right edge farther, ky>0: top edge farther). Landscape kraft cover (height = .8 width), MY 5-YEAR PLAN hand-lettered
       in two lines (title cap ~ .15 of the cover width: a 420 px cover gives a 63 px cap), black elastic near the right edge.
       NOTEBOOK_STATES (cumulative, never back): clean | drop (fish-water blot dead centre) | spritz (+ pink speckle top-left, white blotter
       strip under the elastic) | ring (+ brown mug ring lower-left) | sketched (+ thicker page block, a loose sheet sticking out; spread:
       the planner's diagram on the right page) | full (+ coloured tabs; spread: every page in several hands, stains ghosting through).
       notebook_edge(p, a, b, thick, L, rd, state) the closed book edge-on (pinned under an arm). notebook_cover_tex(state) the raw texture.
  person(p, who, hx, hy, r, yaw, pitch, spec, L, rd, ...same hooks as hero..., scarf=None|colour, hat=True, outfit={overrides})
       who in OUTFIT: fishmonger (white peaked cap, teal rubber apron, rolled sleeves, beard), assistant1 (black uniform, pink scarf knot,
       dark bun), assistant2 (black uniform, pink knot, honey bob), roller (grey cardigan, plum scarf up to the chin, brown bob), sigher (slate
       beanie, oversized grey jumper, beard), scroller (olive jacket, hood down), tinkerer (rust boiler shirt, rolled sleeves, goggles up,
       ponytail), planner (denim shirt, marker behind the ear, beard), maker (orange beanie, canvas apron, pencil behind the ear), newcomer
       (teal cardigan, glasses, long dark hair), mum (rose cardigan, reading glasses, grey-brown bun), shopper1, shopper2.
       Wrappers: fishmonger(...), assistant(..., which=1|2), complainer(..., which='roller'|'sigher'|'scroller'),
       builder(..., which='tinkerer'|'planner'|'maker'), newcomer(...), mum(...).
  pinch_hand(p, nose, r, L, rd, side=+1|-1)   the nose-pinch ball hand (pass as face=lambda p: pinch_hand(p, ...) or after the figure,
       using the returned anchors['nose']); also draw that arm's sleeve from the shoulder (arms=[dict(hand=nose...)] with hold=None).
  pencil_2d(p, a, b, w, L, rd), marker_2d(...), glasses(...), goggles(...), curly_hair(...), scarf_roll(...), sleeve(...), torso(...)
  Workshop()   the builders' workshop as ONE 3D layout: Workshop().render(cam, tod) and Workshop().cam(name) for WORKSHOP_CAMS
       (see its docstring; WORKSHOP_READY).
No grain anywhere."""
CAST_READY = True
WORKSHOP_READY = True
import sys, math, os
import numpy as np, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def rotv(v, axis, deg):
    """rotate vector v about axis (Rodrigues)"""
    k = unit(axis); a = math.radians(deg); v = np.asarray(v, float)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))

def hull(pts):
    pts = np.asarray(pts, np.float32)
    h = cv2.convexHull(pts.reshape(-1, 1, 2)).reshape(-1, 2)
    return poly([tuple(map(float, p)) for p in h])

def mask_path(a, x0=0, y0=0, thr=.5):
    """raster alpha -> skia path (outer contours + holes)"""
    m = (a > thr).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for c in cs:
        c = c.reshape(-1, 2)
        if len(c) < 3: continue
        c = cv2.approxPolyDP(c.reshape(-1, 1, 2).astype(np.float32), .6, True).reshape(-1, 2)
        if len(c) < 3: continue
        p.moveTo(float(c[0][0] + x0 + .5), float(c[0][1] + y0 + .5))
        for q in c[1:]: p.lineTo(float(q[0] + x0 + .5), float(q[1] + y0 + .5))
        p.close()
    return p

def full_mask(a):
    """a full-frame alpha as a Mask"""
    return Mask(a.astype(np.float32), 0, 0)

def form_m(pl, m, col, light=(-.5, -.6, .65), shade=None, core=.08, core_soft=1.2, grad=.55, bounce=None, bounce_k=.35,
           rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None, ink=12, ink_col=INK, ao=0.0, ao_r=18,
           ao_col=(.35, .28, .32), R=None, smooth=.22, normals=None, alpha=1.0):
    """depthlight.form() for a Mask (built per pixel). normals: optional (h,w,3) array in the mask's box."""
    if ao:
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normals if normals is not None else D.dome(m, R, smooth)
    L = D.norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(D.C(col), np.float32)
    sh = np.array(D.C(shade) if shade is not None else D.mul(col, (.58, .52, .64)), np.float32)
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:
        e = D.ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    if core is not None:
        hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p_ = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = D.norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a * alpha)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def ink_mask(pl, m, w, col=INK, alpha=1.0):
    p = mask_path(m.a, m.x0, m.y0)
    if not p.isEmpty(): pl.ink(p, w, col, alpha=alpha)

def path_mask(path):
    return rast(path)

def shadow_on(pl, shape, alpha=.6, blur=8, col=(.45, .36, .42)):
    """soft contact / cast shadow multiplied onto what is already painted"""
    pl.multiply(shape, col, alpha=alpha, blur=blur)


# ====================================================================== camera
class Cam:
    """pinhole camera. world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        if roll: r, u = rotv(r, self.fwd, roll), rotv(u, self.fwd, roll)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (float(self.cx + self.f * c[0] / z), float(self.cy - self.f * c[1] / z))
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return float(self.f * r / max(self.depth(P), 1e-3))
    def light(self, Lw):
        """world direction TO the light -> depthlight light (x right, y down, z toward the viewer)"""
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def sdir(self, P, Q):
        """screen direction from P to Q (both world)"""
        a, b = np.array(self.pt(P)), np.array(self.pt(Q)); d = b - a
        return tuple(d / (np.linalg.norm(d) + 1e-9))
    def facing(self, P, n):
        return float(unit(n) @ unit(self.e - np.asarray(P, float)))


# ====================================================================== the crab
def ik2(B, T, a, b, hint):
    B, T = np.asarray(B, float), np.asarray(T, float)
    d = T - B; L = np.linalg.norm(d); dirn = d / (L + 1e-9)
    L = min(max(L, abs(a - b) + 1e-4), a + b - 1e-4)
    T2 = B + dirn * L
    along = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - along * along))
    hv = np.asarray(hint, float); perp = unit(hv - (hv @ dirn) * dirn)
    return B + dirn * along + perp * h, T2

def tube_path(cam, A, B, ra, rb, n=20):
    pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
    sa, sb = cam.rad(A, ra), cam.rad(B, rb)
    pts = [pa + sa * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    pts += [pb + sb * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return hull(pts)

def ellipsoid_path(cam, C, axes, n=14):
    """axes: three world vectors (semi-axes)"""
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            P = C + axes[0] * math.cos(th) + axes[1] * math.sin(th) * math.cos(ph) + axes[2] * math.sin(th) * math.sin(ph)
            pts.append(cam.pt(P))
    return hull(pts)



# ====================================================================== the house head on the ball
def sphere_grid(hx, hy, r, yaw=0.0, pitch=0.0, scale=1.0, pad=4):
    """per-pixel sphere of radius r*scale at (hx,hy). Returns (x0,y0, inside, lon, lat, n(camera, y down)) in a box.
    yaw + turns the face toward screen RIGHT; pitch + tips the face DOWN (we see the crown)."""
    R = r * scale
    x0, y0 = int(math.floor(hx - R - pad)), int(math.floor(hy - R - pad))
    x1, y1 = int(math.ceil(hx + R + pad)), int(math.ceil(hy + R + pad))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = (xx + .5 - hx) / R; v = (yy + .5 - hy) / R
    rr = u * u + v * v
    ins = np.clip((1 - np.sqrt(rr)) * R + .5, 0, 1)
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    X, Y, Z = u, -v, z
    p, a = math.radians(pitch), math.radians(yaw)
    # camera = Rx(p) Ry(a) head  (pitch + tips the face down); invert: pitch first, then yaw
    Yp = Y * math.cos(p) + Z * math.sin(p)
    Zp = -Y * math.sin(p) + Z * math.cos(p)
    Xh = X * math.cos(a) - Zp * math.sin(a)
    Zh = X * math.sin(a) + Zp * math.cos(a)
    lon = np.degrees(np.arctan2(Xh, Zh)); lat = np.degrees(np.arcsin(np.clip(Yp, -1, 1)))
    n = np.dstack([u, v, z]).astype(np.float32)
    return x0, y0, ins.astype(np.float32), lon.astype(np.float32), lat.astype(np.float32), n

def on_ball(hx, hy, r, lon, lat, yaw=0.0, pitch=0.0):
    """head-surface point (lon,lat deg; lon 0 = face centre, + toward the head's left = screen right at yaw 0)
    -> screen (x, y, facing z)"""
    la, lo = math.radians(lat), math.radians(lon)
    X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2

def _check_ball():
    # consistency: a face point projected by on_ball must come back with the same lon/lat from sphere_grid
    hx, hy, r = 200, 200, 100
    for yaw, pitch in [(0, 0), (30, 0), (-40, 15), (60, -20)]:
        x, y, z = on_ball(hx, hy, r, 20, 10, yaw, pitch)
        g = sphere_grid(hx, hy, r, yaw, pitch)
        j, i = int(x - g[0]), int(y - g[1])
        assert abs(g[3][i, j] - 20) < 3 and abs(g[4][i, j] - 10) < 3, (yaw, pitch, g[3][i, j], g[4][i, j])


SKIN, SKIN_SH = "#f4ede6", "#bba7a8"

def region_mask(g, fn, scale_from=None):
    x0, y0, ins, lon, lat, n = g
    a = ins * fn(lon, lat).astype(np.float32)
    return Mask(a, x0, y0)

def head(pl, hx, hy, r, yaw=0.0, pitch=0.0, light=(.5, -.6, .6), rim=RIM, rim_dir=None, ink=12.0, spec=None, skin=SKIN,
         shade=SKIN_SH, ao=.6, under=None, over=None, face=True):
    """the white ball head. spec: dict(eyes=..., brows=..., mouth=..., marks=...). under(pl, g) draws behind the ball
    (hat backs, hair volume behind), over(pl, g) draws on/over it (hair, hats, beards) before the face if face_first False.
    Returns a dict of useful points."""
    spec = spec or {}
    m = form(pl, ellipse(hx, hy, r, r * .985), skin, light=light, shade=shade, core=.2, grad=.75, bounce="#dcb49a",
             bounce_k=.5, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .06), ink=ink, ao=ao, ao_r=max(8, r * .13))
    out = dict(m=m, hx=hx, hy=hy, r=r, yaw=yaw, pitch=pitch)
    if face: draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin)
    return out

def draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin=SKIN):
    hm = rast(ellipse(hx, hy, r - ink * .3, r - ink * .3)).full()
    ex_lon, e_lat = spec.get("eye_lon", 26), spec.get("eye_lat", -2)
    mood = spec.get("eyes", "open")
    iris = spec.get("iris", "#5a3a26")
    look = spec.get("look", (0, 0))
    detailed = r >= 60 and mood not in ("closed", "happy", "squint")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat, yaw, pitch)
        if z < .12: continue
        sq = max(.25, z)
        rx, ry = r * .115 * sq ** .8, r * .16
        if mood in ("closed", "happy", "squint"):
            bend = -1 if mood == "happy" else (1 if mood == "closed" else 0)
            pts = [(x - rx * 1.2, y + bend * ry * .25), (x, y - bend * ry * .35), (x + rx * 1.2, y + bend * ry * .25)]
            pl.stroke(pts, max(3, r * .045), max(3, r * .045), INK, clip=hm, taper=(.25, .25))
            continue
        lid = spec.get("lid", .12); tilt = spec.get("tilt", 0)
        # + tilt = inner end down (angry/determined); inner end is toward the face centre
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat, yaw, pitch)
        t_ = tilt * (1 if x < cxs else -1)
        if mood == "wide": rx, ry, lid = rx * 1.12, ry * 1.12, 0
        if detailed:
            D.eye(pl, x, y, rx, ry, iris=iris, look=look, lid=lid, lid_tilt=t_, skin=mix(skin, "#d8c8c4", .25), lw=max(3, r * .035))
        else:
            pl.flat(ellipse(x + look[0] * rx * .2, y, rx * .8, ry * .9), PUPIL, clip=hm)
    # brows
    bmood = spec.get("brows", "calm")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat + 20, yaw, pitch)
        if z < .1: continue
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat + 20, yaw, pitch)
        inner = 1 if x < cxs else -1        # +1: inner end is to the right
        w = r * .17 * max(.3, z)
        dy_in = {"calm": 0, "angry": r * .11, "sad": -r * .07, "up": -r * .05, "smug": r * .02, "raised": -r * .09}.get(bmood, 0)
        dy_out = {"raised": -r * .05, "smug": -r * .04}.get(bmood, 0)
        if bmood == "skeptic" and sg == 1: dy_in, dy_out = -r * .08, -r * .05
        if bmood == "skeptic" and sg == -1: dy_in, dy_out = r * .03, 0
        pts = [(x - inner * w, y + dy_out), (x, y - r * .025 + (dy_in + dy_out) * .5), (x + inner * w, y + dy_in)]
        pl.stroke(pts, max(3, r * .05), max(2.5, r * .035), spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
    # mouth
    mt = spec.get("mouth", "smile")
    mx, my, mz = on_ball(hx, hy, r, spec.get("mouth_lon", 0), spec.get("mouth_lat", -32), yaw, pitch)
    if mz > .05:
        w = r * .2 * max(.35, mz) * spec.get("mouth_w", 1.0)
        lw = max(3, r * .04)
        if mt == "smile":
            pl.stroke([(mx - w, my - r * .03), (mx, my + r * .04), (mx + w, my - r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "smirk":   # knowing: one corner up, tick
            sgn = spec.get("smirk_side", 1)
            pl.stroke([(mx - w, my + r * .0 * sgn), (mx - w * .1, my + r * .035), (mx + w * .9, my - r * .05)][::sgn], lw, lw * .8, INK, clip=hm, taper=(.3, .3))
            tx = mx + sgn * w * .95
            pl.stroke([(tx - sgn * r * .01, my - r * .08), (tx + sgn * r * .02, my - r * .02)], lw * .7, lw * .4, INK, clip=hm, taper=(.1, .5))
        elif mt == "flat":
            pl.stroke([(mx - w * .8, my), (mx + w * .8, my + r * .01)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "frown":
            pl.stroke([(mx - w * .8, my + r * .03), (mx, my - r * .02), (mx + w * .8, my + r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt in ("open", "talk", "laugh", "o", "grit"):
            hh = {"open": .12, "talk": .09, "laugh": .16, "o": .1, "grit": .085}[mt] * r
            ww = w * {"open": .85, "talk": .8, "laugh": 1.15, "o": .45, "grit": 1.35}[mt]
            if mt == "grit":   # clenched: a wide flat box with rounded ends
                shp = spline([(mx - ww, my - hh * .7), (mx + ww, my - hh * .9), (mx + ww * 1.05, my + hh * .6), (mx - ww * .95, my + hh * .8)], t=.35)
            elif mt == "laugh":
                shp = spline([(mx - ww, my - hh * .3), (mx + ww, my - hh * .3), (mx + ww * .6, my + hh * .55), (mx, my + hh * .8), (mx - ww * .6, my + hh * .55)], t=.7)
            else:
                shp = ellipse(mx, my, ww, hh)
            pl.flat(shp, "#5a2a30", clip=hm)
            sm = rast(shp).full() * hm
            if mt != "grit":
                pl.flat(ellipse(mx + ww * .1, my + hh * .55, ww * .6, hh * .45), "#d98a8a", clip=sm)
            if mt in ("laugh", "grit", "open"):
                pl.flat(poly([(mx - ww, my - hh * 1.2), (mx + ww, my - hh * 1.2), (mx + ww, my - hh * (.35 if mt != "grit" else -.2)), (mx - ww, my - hh * (.35 if mt != "grit" else -.2))]), "#fbf6ee", clip=sm)
            if mt == "grit":
                pl.flat(shp, "#fbf6ee", clip=hm)
                pl.stroke([(mx - ww * .95, my), (mx + ww, my - hh * .1)], lw * .6, lw * .6, INK, clip=sm, taper=(0, 0))
                for t in (-.5, 0, .5):
                    pl.stroke([(mx + ww * t, my - hh * .8), (mx + ww * t, my + hh * .7)], lw * .45, lw * .45, INK, alpha=.8, clip=sm, taper=(0, 0))
            pl.ink(shp, lw, INK)
    # ear on a turned head: shaded skin, an open C rim and an inner fold (never a closed oval: it reads as an eye)
    if spec.get("ears", True):
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 96, -6, yaw, pitch)
            if -.05 < z < .995:
                cxs = on_ball(hx, hy, r, 0, -6, yaw, pitch)[0]; out = 1 if x > cxs else (-1 if x < cxs - 1e-6 else (1 if yaw > 0 else -1))
                ew, eh = r * .13 * (1 - z * .3), r * .2
                ex_ = x + out * ew * .2
                pl.flat(ellipse(ex_, y, ew, eh), mix(skin, "#c8b0ac", .35))
                pl.stroke([(ex_ - out * ew * .2, y - eh * .95), (ex_ + out * ew * 1.0, y - eh * .3), (ex_ + out * ew * .7, y + eh * .7), (ex_ - out * ew * .1, y + eh * .95)],
                          max(3, r * .035), max(2, r * .025), INK, taper=(.2, .3))
                pl.stroke([(ex_ + out * ew * .1, y - eh * .4), (ex_ + out * ew * .45, y), (ex_ + out * ew * .1, y + eh * .35)], max(2, r * .022), 1.5, "#8a6a6a", alpha=.8, taper=(.3, .3))
    # marks: blush, sweat, wrinkles, crow's feet
    marks = spec.get("marks", ())
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 40, -20, yaw, pitch)
        if "blush" in marks and z > .2:
            pl.flat(ellipse(x, y, r * .1 * z, r * .055), "#e8a39a", alpha=.55, clip=hm, blur=r * .02)
        x, y, z = on_ball(hx, hy, r, sg * (ex_lon + 21), e_lat + 1, yaw, pitch)
        if "crow" in marks and z > .15:
            cxs = on_ball(hx, hy, r, 0, 0, yaw, pitch)[0]; out = 1 if x > cxs else -1
            for k in (-1, 0, 1):
                pl.stroke([(x, y + k * r * .045), (x + out * r * .07 * z, y + k * r * .07)], max(2, r * .022), 1, "#7a6670", alpha=.8, clip=hm, taper=(0, .6))
        x, y, z = on_ball(hx, hy, r, sg * 36, -12, yaw, pitch)
        if "cheekline" in marks and z > .2:
            pl.stroke([(x, y - r * .06), (x + sg * r * .015, y + r * .06)], max(2, r * .022), 1, "#8a7680", alpha=.6, clip=hm, taper=(.3, .5))
    if "sweat" in marks:
        x, y, z = on_ball(hx, hy, r, spec.get("sweat_lon", 55), 35, yaw, pitch)
        dr = r * .07
        drop = spline([(x, y - dr * 2.2), (x + dr, y), (x, y + dr), (x - dr, y)], t=.8)
        pl.flat(drop, "#bfe2f0"); pl.flat(ellipse(x - dr * .3, y - dr * .1, dr * .25, dr * .4), "#ffffff", alpha=.9); pl.ink(drop, max(2, r * .025), "#2a4a5a")
    if "forehead" in marks:
        for k in range(2):
            pts = [on_ball(hx, hy, r, l, 34 + k * 7, yaw, pitch)[:2] for l in (-22, 0, 22)]
            pl.stroke(pts, max(2, r * .022), max(2, r * .022), "#8a7680", alpha=.6, clip=hm, taper=(.3, .3))


# ---------------------------------------------------------------- hair, hats, beards on the ball
def hair_region(hl_front=34, hl_side=8, hl_back=-48, temple=12, part=None):
    """hairline latitude as a function of lon (deg). returns fn(lon, lat)->mask"""
    def fn(lon, lat):
        a = np.abs(lon)
        hl = np.where(a < 40, hl_front - (hl_front - temple) * (a / 40) ** 2,
             np.where(a < 100, temple + (hl_side - temple) * (a - 40) / 60, hl_side + (hl_back - hl_side) * np.clip((a - 100) / 60, 0, 1)))
        return D.smoothstep(-1.5, 1.5, lat - hl)
    return fn

def paint_hair(pl, hx, hy, r, yaw, pitch, col, fn, light, rim=RIM, rim_dir=None, ink=12, vol=1.07, quiff=None, locks=6,
               seed=0, shade=None):
    """hair as a volume over the ball: the region fn on a sphere of radius r*vol, with a soft dome, shadow shape,
    a light streak and tapered locks."""
    g = sphere_grid(hx, hy, r, yaw, pitch, vol)
    m = region_mask(g, fn)
    if quiff is not None:   # a lock rising above the brow, drawn as an extra shape unioned in
        qx, qy, qz = on_ball(hx, hy, r * vol, quiff[0], quiff[1], yaw, pitch)
        q = rast(spline([(qx - r * .35, qy + r * .12), (qx - r * .2, qy - r * .2), (qx + r * .15, qy - r * .28), (qx + r * .42, qy - r * .1), (qx + r * .25, qy + r * .12)], t=.8))
        a = m.a.copy(); qq = q.crop_of(np.zeros((H, W), np.float32)) * 0
        full = np.maximum(m.full(), q.full())
        ys, xs = np.nonzero(full > .01)
        x0, y0 = max(0, xs.min() - 4), max(0, ys.min() - 4)
        m = Mask(full[y0:ys.max() + 5, x0:xs.max() + 5].copy(), x0, y0)
    sh = shade or mix(col, "#1a1020", .5)
    form_m(pl, m, col, light=light, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05), spec=(.25, 18),
           ink=ink, R=r * .35, smooth=.3)
    mm = m.full(); r_ = np.random.default_rng(seed)
    for i in range(locks):
        lo = r_.uniform(-80, 80); la = r_.uniform(30, 70)
        p0 = on_ball(hx, hy, r * vol, lo, la + 12, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + r_.uniform(-12, 12), la - 18, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], ((p0[0] + p1[0]) / 2 + r * .03, (p0[1] + p1[1]) / 2), p1[:2]], r * .035, 1.2, mix(col, "#120a14", .55), alpha=.7, clip=mm, taper=(.2, .6))
    for i in range(max(2, locks // 3)):
        lo = r_.uniform(-50, 30); p0 = on_ball(hx, hy, r * vol, lo, 62, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + 18, 44, yaw, pitch)
        if p0[2] > .2:
            pl.stroke([p0[:2], p1[:2]], r * .05, 1.5, mix(col, "#ffe6c8", .45), alpha=.55, clip=mm, taper=(.3, .6))
    return m

def beanie(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12, cuff_lo=26, cuff_hi=46, seed=0):
    """knitted watch cap: a ribbed folded cuff and a soft crown, sitting a little proud of the ball"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08)
    crown = region_mask(g, lambda lo, la: D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo))))
    # crown bulge: a little higher than the ball
    form_m(pl, crown, mix(col, "#ffffff", .04), light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim,
           rim_dir=rim_dir, rim_px=max(4, r * .05), ink=ink, R=r * .45, smooth=.35)
    cm = crown.full()
    for lo in range(-170, 180, 14):   # knit ribs on the crown converge to the top
        pts = [on_ball(hx, hy, r * 1.08, lo, la, yaw, pitch) for la in (cuff_hi + 2, 70, 86)]
        if pts[0][2] < .05: continue
        pl.stroke([p[:2] for p in pts], max(2, r * .03), 1, mix(col, "#0a0610", .55), alpha=.45, clip=cm, taper=(0, .7))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.12)
    cuff = region_mask(g2, lambda lo, la: D.smoothstep(cuff_lo - 1.5, cuff_lo + 1.5, la + 1.5 * np.cos(np.radians(lo))) *
                       (1 - D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo)))))
    form_m(pl, cuff, col, light=light, shade=mix(col, "#140c18", .5), core=.1, grad=.8, rim=rim, rim_dir=rim_dir,
           rim_px=max(4, r * .05), ink=ink, R=r * .12, smooth=.3)
    km = cuff.full()
    for lo in range(-176, 180, 8):    # vertical ribs on the cuff
        a = on_ball(hx, hy, r * 1.12, lo, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo, cuff_hi - 1, yaw, pitch)
        if a[2] < .05: continue
        pl.stroke([a[:2], b[:2]], max(2, r * .022), max(2, r * .022), mix(col, "#0a0610", .55), alpha=.55, clip=km, taper=(0, 0))
        a = on_ball(hx, hy, r * 1.12, lo + 4, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo + 4, cuff_hi - 1, yaw, pitch)
        pl.stroke([a[:2], b[:2]], max(1.5, r * .015), 1, mix(col, "#fff0d8", .35), alpha=.35, clip=km, taper=(0, 0))
    # brim shadow on the brow
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(cuff_lo - 9, cuff_lo - 3, la) * (np.abs(lo) < 100))
    pl.multiply(sh, (.62, .55, .62), alpha=.7, blur=2)
    return cuff

def short_beard(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=10, top=-40, moustache=True, seed=0, mcol=None):
    """trimmed beard on the jaw and chin, rising to sideburns at the ears; the mouth stays on bare skin above it.
    White beards on a white head need a grey body, ink and strands (army lesson)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.035)
    def fn(lo, la):
        a = np.abs(lo)
        lim = np.minimum(top + 30 * (a / 72) ** 2, -8)
        lim = np.where(a > 78, -8 - (a - 78) * 2.6, lim)      # the jaw line curves back down under the ear
        # scalloped lower edge is the ball's own edge; small wavy top
        lim = lim + 1.8 * np.sin(np.radians(lo) * 9)
        return (D.smoothstep(lim + 1.5, lim - 1.5, la) * D.smoothstep(104, 96, a)).astype(np.float32)
    m = region_mask(g, fn) if top > -90 else None          # top <= -90: moustache only
    if m is not None and m.a.max() < .1: m = None
    if m is None:
        top = -200
    else:
      form_m(pl, m, col, light=light, shade=mix(col, "#3a3040", .42), core=.12, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(3, r * .04),
           ink=ink, R=r * .18)
    mm = m.full() if m is not None else None; r_ = np.random.default_rng(seed)
    for i in range(26 if m is not None else 0):
        lo = r_.uniform(-88, 88); la = r_.uniform(-80, top + 30 * (abs(lo) / 72) ** 2 - 4)
        p0 = on_ball(hx, hy, r * 1.035, lo, la + 7, yaw, pitch); p1 = on_ball(hx, hy, r * 1.035, lo * .93, la - 9, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], p1[:2]], max(2, r * .022), 1, mix(col, "#3a3040", .6), alpha=.6, clip=mm, taper=(.2, .6))
    if moustache:
        mc = mcol or mix(col, "#ffffff", .08)
        for sg in (-1, 1):
            pts = [on_ball(hx, hy, r * 1.04, sg * l, la, yaw, pitch) for l, la in ((1, -22), (12, -21), (24, -25), (32, -32), (26, -33), (13, -28), (1, -27))]
            if min(p[2] for p in pts) < .05: continue
            shp = spline([p[:2] for p in pts], t=.8)
            form(pl, shp, mc, light=light, shade=mix(col, "#3a3040", .42), core=.15, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .8, R=r * .05)
    return m

def flat_cap(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    """newsboy cap: crown on the top of the ball + a short peak toward the face"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la + 10 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    cm = crown.full()
    for lo in (-60, -20, 20, 60):
        pts = [on_ball(hx, hy, r * 1.06, lo, la, yaw, pitch) for la in (40, 60, 80)]
        if pts[0][2] > .05: pl.stroke([p[:2] for p in pts], max(2, r * .025), 1, mix(col, "#0a0610", .5), alpha=.5, clip=cm, taper=(0, .5))
    # peak
    pts = [on_ball(hx, hy, r * 1.08, l, 36, yaw, pitch) for l in range(-55, 56, 10)]
    tip = [on_ball(hx, hy, r * 1.32, l * .8, 26, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .15), light=light, shade=mix(col, "#0a0610", .55), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .9, R=r * .08)
        sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(22, 30, la) * (np.abs(lo) < 70))
        pl.multiply(sh, (.6, .52, .6), alpha=.65, blur=3)

def cap_backwards(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(30, 34, la + 6 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    b = on_ball(hx, hy, r * 1.06, 0, 92, yaw, pitch)
    pl.flat(ellipse(b[0], b[1], r * .06, r * .04), mix(col, "#000000", .3))
    # strap opening at the front (cap turned back): small arch
    a = on_ball(hx, hy, r * 1.06, 0, 36, yaw, pitch)
    if a[2] > .1:
        pl.flat(spline([(a[0] - r * .12, a[1] + 2), (a[0], a[1] - r * .1), (a[0] + r * .12, a[1] + 2)], t=.8), mix(SKIN, "#c8b0a8", .3))


# ====================================================================== bodies
def bean(pl, cx, top, w, h, yaw, col, light, rim=RIM, rim_dir=None, ink=12, belly=1.0, shoulder=.72, depth=.8, R=None):
    """the house pear/bean torso seen at a yaw. top = shoulder line y, h = height to the hem, w = belly half-width.
    returns (path, dict of anchor points)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    for t in np.linspace(0, 1, 14):
        # front half-width and depth along the height: narrow shoulders, belly widest at .7
        wf = w * (shoulder + (belly - shoulder) * math.sin(min(1, t / .72) * math.pi / 2)) * (1 - .06 * max(0, t - .85) / .15)
        wd = wf * depth
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        bulge = (wd * .18 * math.sin(t * math.pi) ** 2) * math.sin(a)
        y = top + h * t
        pts_l.append((cx + bulge - hw, y)); pts_r.append((cx + bulge + hw, y))
    tp = top - w * .12
    shp = spline([(cx, tp)] + pts_r + [(cx + (pts_r[-1][0] - cx) * .6, top + h + w * .05)] + [(cx + (pts_l[-1][0] - cx) * .6, top + h + w * .05)] + pts_l[::-1], t=.85)
    return shp, dict(sh_l=pts_l[1], sh_r=pts_r[1], hip_l=pts_l[-1], hip_r=pts_r[-1], mid=(cx + w * math.sin(a) * depth, top + h * .5))

def arm(pl, sh, hand, col, light, hr, rim=RIM, rim_dir=None, ink=12, w=None, bend=.18, roll=None, skin=SKIN, cuff=None,
        sleeve_end=1.0, hand_col=None):
    """the arm as ONE silhouette: sleeve tube from the shoulder, bending smoothly, and the ball hand.
    roll: fraction along the arm where a rolled sleeve ends (bare white forearm after it). hr: hand radius."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (L + 1e-9)
    el = sh + d * .5 + nrm * L * bend
    w = w or hr * 1.25
    pts = [tuple(sh), tuple(el), tuple(hand)]
    sp = D.sample_spline(pts, 30)
    cloth_to = roll if roll is not None else sleeve_end
    k = max(2, int(len(sp) * cloth_to))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp if len(cp) > 2 else pts[:2], w * 2, w * 1.7, taper=(0, 0))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    if roll is not None:
        fp = [(x, y) for x, y, _, _ in sp[k - 2:]]
        forearm = D.taper_poly(fp, w * 1.45, w * 1.2, taper=(0, 0))
        skin_shape = D.path_union(forearm, ball)
        form(pl, skin_shape, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=hr)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=w)
        # the roll: a fat band
        x, y, tx, ty = sp[k - 1]
        nx, ny = -ty, tx
        band = D.taper_poly([(x - nx * w * 1.1 - tx * 4, y - ny * w * 1.1 - ty * 4), (x + tx * 3, y + ty * 3), (x + nx * w * 1.1 - tx * 4, y + ny * w * 1.1 - ty * 4)], w * .75, w * .75, taper=(.1, .1))
        form(pl, band, mix(col, "#ffffff", .1), light=light, shade=mix(col, "#140c18", .45), core=.12, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink * .8, R=w * .3)
    else:
        shp = D.path_union(sleeve, ball)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=0, R=w)
        form(pl, ball, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=0, R=hr)
        pl.ink(shp, ink)
        # sleeve mouth line where the hand comes out
        x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
        pl.stroke([(x - nx * w * .95, y - ny * w * .95), (x + tx * w * .15, y + ty * w * .15), (x + nx * w * .95, y + ny * w * .95)], ink * .5, ink * .5, INK, taper=(.1, .1))
    # elbow crease on the inside of the bend
    if bend and abs(bend) > .05:
        x, y, tx, ty = sp[len(sp) // 2]; nx, ny = -ty, tx
        sgn = 1 if bend > 0 else -1
        bx, by = x + nx * w * .9 * sgn, y + ny * w * .9 * sgn
        pl.stroke([(bx, by), (bx - nx * sgn * w * .5 - tx * w * .3, by - ny * sgn * w * .5 - ty * w * .3)], ink * .55, 1, INK, alpha=.85, taper=(0, .6))
    return el

def folds(pl, clip, lines, w=30, dark="#000000", lit="#ffffff", a=.5, blur=8, light2=(1, -1)):
    """cloth folds: a dark multiply trough plus a lit ridge offset toward the light"""
    for pts in lines:
        pl.stroke(pts, w * .25, w, dark, alpha=a, blur=blur, clip=clip, taper=(.4, .3))
        lx, ly = light2; n = math.hypot(lx, ly)
        pl.stroke([(x + lx / n * w * .45, y + ly / n * w * .45) for x, y in pts], w * .12, w * .45, lit, alpha=a * .6, blur=blur * .8, clip=clip, taper=(.4, .4))

def mottle(pl, clip, box, col, n=10, r=(30, 90), a=.18, seed=0):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, rr = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(*r)
        pl.multiply(ellipse(x, y, rr, rr * r_.uniform(.5, 1)), D.C(col), alpha=a, blur=rr * .5, clip=clip)

def knit(pl, clip, box, col, step=26, a=.22):
    """cable-knit sweater texture: soft vertical cable chevrons"""
    x0, y0, x1, y1 = box
    for x in np.arange(x0, x1, step * 2):
        for y in np.arange(y0, y1, step):
            pl.stroke([(x - step * .4, y), (x, y + step * .55), (x + step * .4, y)], step * .22, step * .22, col, alpha=a, clip=clip, taper=(.2, .2))



# ====================================================================== lettering
_FONTS = {}
def font(size, name="ARLRDBD.TTF"):
    k = (name, size)
    if k not in _FONTS:
        if name.lower().endswith((".ttf", ".otf")):        # a font file from the kit's font folder (the caption font)
            import doodle; tf = doodle.face(name)
        else:
            tf = skia.Typeface(name) or skia.Typeface("Segoe UI")
        _FONTS[k] = skia.Font(tf, size)
    return _FONTS[k]

CAPTION_FONT = "ARLRDBD.TTF"      # the caption font of the army build (doodle.CAPTION_FONT)
def speech_line(img, text, x, y, size=58, col=(1, 1, 1), edge=9, anchor="center", name=CAPTION_FONT):
    """the spoken line beside the speaker: heavy caps, solid dark edge, soft glow. Drawn on the finished frame (RGB float)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(size, name)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        wdt = f.measureText(ln)
        xx = x - wdt / 2 if anchor == "center" else (x if anchor == "left" else x - wdt)
        yy = y + i * size * 1.08
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
        c.drawTextBlob(blob, xx, yy, p)
    a = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3:4]; rgb = a[..., :3]
    return rgb + img * (1 - al)


# ====================================================================== the bucket from inside (ray cast)


def Lstar(img):
    lab = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    return lab[..., 0].astype(np.float32) * 100 / 255

def grade18(img, median=34.0, p5=3.0, keep_white=.985):
    """measured on lookdev shot 18: L p5 ~2.4, median ~32, p95 ~94. Black point first, then one gamma that puts the median
    at the target; pure highlights stay (sun, glints)."""
    L = Lstar(img)
    b = np.percentile(img.max(axis=2), 1.0) * .9
    x = np.clip((img - b) / (1 - b), 0, 1)
    for _ in range(3):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3))
        g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        if abs(np.median(Lstar(x)) - median) < 1.5: break
    return x


# ------------------------------------------------------------------ clouds (shot-18 recipe, better)
def _c3(c): return np.array(D.C(c) if hasattr(D, "C") else D.hex2rgb(c), np.float32)

def cloud2(pl, cx, cy, w, h, sun, base="#a87088", lit="#ffd6a2", shade="#7e5a78", rim="#fff0cc", seed=0, n=16,
           soft=5.0, alpha=1.0, rim_k=1.0, flat_base=True):
    """a cloud bank shaded as ONE form (shot-18 recipe): union of lumps -> soft height field (distance, blurred) ->
    normals; diffuse toward the sun as a soft gradient over a firmer core, a back-light rim on the edge facing the sun,
    muted toward the base colour, soft feathered edge, flat feathered base, no ink. sun = (x, y) on screen."""
    rng = np.random.default_rng(seed)
    x0, x1 = int(max(0, cx - w / 2 - h)), int(min(W, cx + w / 2 + h))
    y0, y1 = int(max(0, cy - h * 1.6)), int(min(H, cy + h * .5))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n):
        u = rng.random()
        r = h * (.3 + .6 * math.sin(u * math.pi)) * rng.uniform(.6, 1.1)
        x = cx - w / 2 + w * (.04 + .92 * u); y = cy - r * rng.uniform(.15, .45)
        m = np.maximum(m, (((xx - x) / (r * 1.25)) ** 2 + ((yy - y) / (r * .8)) ** 2 < 1).astype(np.float32))
    m8 = (m > .5).astype(np.uint8)
    dist = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(np.clip(dist / (h * .55), 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(2, h * .12))
    gy, gx = np.gradient(hgt)
    k = h * .5
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nn, ny / nn, nz / nn
    sx, sy = sun[0] - cx, sun[1] - (cy - h * .3); sl = math.hypot(sx, sy) + 1e-6; sx, sy = sx / sl, sy / sl
    ndl = nx * sx * .9 + ny * sy * .9 + nz * .25
    t = D.smoothstep(-.1, .55, ndl) * .75 + D.smoothstep(.08, .16, ndl) * .25
    # the side toward the sun also gets lighter overall (the bank's own gradient)
    side = np.clip(((xx - cx) * sx + (yy - cy) * sy) / (w * .5 + 1) * .5 + .5, 0, 1)
    t = np.clip(t * .8 + side * .3, 0, 1)
    cb, cl, cs, cr = _c3(base), _c3(lit), _c3(shade), _c3(rim)
    col = cs * (1 - t[..., None]) + cl * t[..., None]
    col = col * .72 + cb * .28
    a = cv2.GaussianBlur(m, (0, 0), soft)
    edge = np.clip(a * (1 - cv2.GaussianBlur(m, (0, 0), soft * .5) ** 4) * 2.5, 0, 1)    # thin band at the silhouette
    face = np.clip(-(gx * sx + gy * sy) * h * .8, 0, 1)                                     # ...on the sun side
    if flat_base:
        fb = D.smoothstep(cy + h * .3, cy - h * .1, yy); a = a * fb
        edge = edge * D.smoothstep(cy + h * .05, cy - h * .25, yy)
    col = col + cr * (edge * face * .55 * rim_k)[..., None]
    a = a * alpha
    pl.rgb[y0:y1, x0:x1] = col * a[..., None] + pl.rgb[y0:y1, x0:x1] * (1 - a[..., None])
    pl.a[y0:y1, x0:x1] = a + pl.a[y0:y1, x0:x1] * (1 - a)


def cloud_sky(pl, sun, bands, seed=0, tint=1.0):
    """a sky of layered banks like shot 18: bands = [(cy, h, count, base, lit, shade)] far (high, small) to near."""
    rng = np.random.default_rng(seed)
    for bi, (cy, h, count, base, lit, shade) in enumerate(bands):
        for k in range(count):
            w = rng.uniform(4, 9) * h
            cx = rng.uniform(-60, W + 60)
            if abs(cx - sun[0]) < h * 1.2 and abs(cy - sun[1]) < h * 2: cx += h * 3     # keep the sun disc clear
            cloud2(pl, cx, cy + rng.uniform(-h * .4, h * .4), w, h * rng.uniform(.75, 1.2), sun, base, lit, shade,
                   seed=seed * 100 + bi * 10 + k, n=int(10 + w / h * 2))

# ============================================================================================================================
# ====================================================================== GENIUS CAST (Artist A)
# ============================================================================================================================
import hashlib, inspect, glob, json

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK_W = (0.22, 0.16, 0.17)           # warm ink for characters (crab lesson: never near-black after the grade)




# ====================================================================== kept pictures (each artist passes its own folder)
def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    stack = list(fn.__code__.co_consts)
    while stack:
        k = stack.pop()
        if inspect.iscode(k): names += list(k.co_names); stack += list(k.co_consts)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod and o not in seen:
            seen.add(o)
            try: src += inspect.getsource(o)
            except Exception: pass
    return src

def _filehash(*paths):
    h = hashlib.sha1()
    for f in paths:
        if os.path.exists(f): h.update(open(f, "rb").read())
    return h.hexdigest()[:10]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

class Keeper:
    """kept(name, fn, *extra): fn() -> rgb (H,W,3) or (rgb, alpha) [or a smaller array: (rgb, alpha, (x0, y0))];
    kept as a premultiplied skia image in memory and as PNG in `folder`, keyed on fn's source (deep, same module),
    crow_cast.py, depthlight.py and `extra`. Returns (image, (x0, y0))."""
    def __init__(self, folder, version="1"):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__) + version
    def kept(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        if key in self.mem: return self.mem[key]
        path = os.path.join(self.folder, "%s__%s.png" % (name, key)); meta = path[:-4] + ".json"
        item = None
        if os.path.exists(path):
            try:
                img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
                xy = tuple(json.load(open(meta))) if os.path.exists(meta) else (0, 0)
                item = (img, xy)
            except Exception: item = None
        if item is None:
            r = fn()
            if isinstance(r, tuple):
                rgb, a = r[0], r[1]; xy = tuple(int(v) for v in r[2]) if len(r) > 2 else (0, 0)
            else: rgb, a, xy = r, None, (0, 0)
            img = to_skia(rgb, a)
            for old in glob.glob(os.path.join(self.folder, "%s__*.png" % name)) + glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp.png" % os.getpid(); img.save(tmp, skia.kPNG); os.replace(tmp, path)
            json.dump(list(xy), open(meta, "w"))
            item = (img, xy)
        self.mem[key] = item
        return item
    def json(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        k2 = ("json", key)
        if k2 in self.mem: return self.mem[k2]
        path = os.path.join(self.folder, "%s__%s.json" % (name, key))
        if os.path.exists(path): v = json.load(open(path))
        else:
            v = fn()
            for old in glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp" % os.getpid(); json.dump(v, open(tmp, "w")); os.replace(tmp, path)
        self.mem[k2] = v; return v


def sprite_of(rgb, a, pad=4):
    """trim a full-frame picture to its alpha box -> (rgb, a, (x0, y0)) for Keeper.kept"""
    ys, xs = np.nonzero(a > .003)
    if not len(xs): return np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgb[y0:y1, x0:x1], a[y0:y1, x0:x1], (x0, y0)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    """draw a kept item at its offset (+dx, dy), optionally scaled / turned about a screen point"""
    img, (x0, y0) = item
    if alpha <= .002: return
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None)
    c.restore()


# ====================================================================== the finish: the shot-18 light pass + one fixed grade
def grade_params(img, median=36.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [min(b, .05), float(min(max(g_tot, .75), 1.8))]     # never crush: a tone fit, not a re-light

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: pull the shadows warm (crab lesson: the fit alone leaves them blue-violet)"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .25, -.15], np.float32) * .5, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x, y, r, col, k[, falloff])], core=[(x, y, r, col, k)] (masked by occl), rays=dict(src, mask, k, length, tint),
    haze=[(y0, y1, col, k)], motes=dict(box, n, seed, col), bloom=(thr, k, tint), vig=k, sat=s, pools=[(x, y, rx, ry, col, k)])"""
    occl = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("core", ()):
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .85 * occl[..., None])
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occl)
        img = D.rays(img, rs["src"], m, k=rs.get("k", .45), length=rs.get("length", .7), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 50)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.4)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * mo.get("k", .7)
    bl = L.get("bloom", (.8, .35, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .16), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return np.clip(img, 0, 1)

def finish(img, L, prm, occl=None, chroma=.9):
    """light pass, the shot's FIXED grade prm (grade_params of its reference state), warm darks, less chroma, soften"""
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)


# ====================================================================== shading helpers
def form_alb(pl, m, alb, light=(-.5, -.6, .65), shade_mul=(.56, .5, .66), core=.08, core_soft=1.2, grad=.6, rim=None, rim_k=1.0,
             rim_dir=None, rim_px=10, ink=12, ink_col=INK_W, R=None, smooth=.22, normals=None, bounce=None, bounce_k=.3, spec=None):
    """form_m with a PER-PIXEL albedo (alb: (h, w, 3) in the mask's box): markings, stripes and patches shade with the form"""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * 0.32 + grad * 0.5 * s)
    hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
    shadow = alb * np.array(shade_mul, np.float32) * (0.85 + 0.25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (np.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
    out = shadow * (1 - hard) + lit * hard
    if spec is not None:
        k, p_ = spec
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def mask_of(shape, pad=8):
    return rast(shape, pad=pad)

def union_mask(shapes, pad=8):
    return rast(D.path_union(*shapes), pad=pad)

def alb_of(m, base):
    """an albedo canvas (Plane) for a mask: filled with base; paint markings on it, then form_alb(pl, m, alb_crop(m, plane))"""
    a = Plane(); a.rgb[:] = D.C(base); a.a[:] = 1; return a

def alb_crop(m, aplane):
    return m.crop_of(aplane.rgb)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); q.ink_k = pl.ink_k; return q

def unroll_light(L, ang):
    a = math.radians(-ang); x, y = L[0] * math.cos(a) - L[1] * math.sin(a), L[0] * math.sin(a) + L[1] * math.cos(a)
    return (x, y, L[2])

def over(dst, src):
    """composite Plane src over Plane dst (premultiplied)"""
    a = src.a[..., None]
    dst.rgb[:] = src.rgb + dst.rgb * (1 - a); dst.a[:] = src.a + dst.a * (1 - src.a)
    return dst

def contact(pl, x, y, rx, ry, alpha=.75, blur=10, col=(.38, .28, .32)):
    """a soft contact shadow multiplied into what is already painted in this plane"""
    pl.multiply(ellipse(x, y, rx, ry), col, alpha=alpha, blur=blur)

def _rx(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c])
def _ry(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def _rz(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]])

def head_pt(hx, hy, r, X, Y, Z, yaw, pitch):
    """a head-local point (X toward the head's LEFT = screen right at yaw 0, Y up, Z out of the face; units of r) -> screen x, y, z"""
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2


# ============================================================================================================================

# ====================================================================== the source-tag plate (screen-fixed)
_TAGS = {}
def _tag_img(text, cap=38):
    k = (text, cap)
    if k in _TAGS: return _TAGS[k]
    f = font(cap / .72)
    tw = f.measureText(text)
    w, h = int(tw + 64), int(cap * 1.7)
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + h / 2 + cap / 2, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    _TAGS[k] = sf.makeImageSnapshot()
    return _TAGS[k]

def source_tag(c, text, p=1.0, x=80, y=236, cap=38):
    """the source plate: cream text (cap 38 px) on a dark rounded plate; its left edge at x, its middle at y. p: 0..1 slide-in
    progress from the left edge (eased here), >= 1 resting. Draw it OUTSIDE scenelib.camera (screen-fixed)."""
    if p <= 0: return
    img = _tag_img(text, cap)
    t = min(1.0, p); t = 1 - (1 - t) ** 3
    dx = -(img.width() + x) * (1 - t)
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)


# ====================================================================== restore saturation inside a character after the grade
def restore(img, mask, sat=1.6, val=1.0):
    """give a region (alpha mask, full frame) its saturation back after the grade (the crow's blue-violet sheen, the boy's red cap)"""
    hsv = cv2.cvtColor(np.clip(img, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    m = np.clip(mask, 0, 1).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (sat - 1) * m), 0, 1)
    if val != 1.0: hsv[..., 2] = np.clip(hsv[..., 2] * (1 + (val - 1) * m), 0, 1)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


# ====================================================================== Director additions (crow_resentment lessons)
def grade_clamp(prm):
    """one fixed grade per shot, clamped (crow lesson): black point <= .05, gamma .45-2.6. Use on grade_params() before grade_fixed()."""
    b, g = prm[0], prm[1]
    return [min(float(b), .05), float(min(max(g, .45), 2.6))]

def keep_mix(img, painted, mask, keep=.8, blur=1.5, prm=None):
    """after the warm light pass and grade: mix the character's PAINTED colours (the raw composed layers, under the same fixed grade prm,
    WITHOUT the warm light pass / warm darks) back in inside its mask, so dark or warm objects (the assistants' black uniforms, the dog,
    the mustard hoodie, the kraft notebook, the black elastic) never go brown. keep .7-.85; only where nothing covers the character."""
    true = painted if prm is None else D.soften(grade_fixed(np.clip(painted, 0, 1), prm), .3, 1.0)
    am = cv2.GaussianBlur(np.clip(mask, 0, 1).astype(np.float32), (0, 0), blur)[..., None] * keep
    return np.clip(img * (1 - am) + true * am, 0, 1)


# ====================================================================== the shared palette (Director; A refines the values, never by eye per shot)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.
PAL = dict(
    # cast
    hoodie="#c9a032", hoodie_sh="#7a5a1c", tee="#f2ece0", hair="#2a2026", jeans="#3a4a66", notebook="#b8925e", notebook_sh="#7a5a36",
    elastic="#1c1a22", drop="#cfe6ec", blotter="#f6efe4", mug_ring="#7a4a2a", ink="#2a1d17",
    fishmonger_apron="#2f7f86", fishmonger_cap="#f2f0ea",
    assistant_uniform="#1d1b24", assistant_scarf="#e89aa8",
    roller_cardigan="#8e959c", sigher_beanie="#556270", scroller_jacket="#6e7352",
    tinkerer_shirt="#b5532e", planner_denim="#4a6a8e", maker_beanie="#e07a2a", maker_apron="#c9b48a",
    newcomer_cardigan="#2f8f86", newcomer_glasses="#3a2a24",
    # places (each built once by its owner; others use these values)
    market_tile="#7fc3c0", market_ice="#e6f2f4", market_ice_sh="#9ccbd6", market_fish="#b8c4cc", market_fish_belly="#f0d8c8", market_sun="#fff0c8",
    market_night="#1e2c48", market_bulb="#ffc46a",
    home_wall="#e2c49a", home_lamp="#ffb766", home_sofa="#7f9a7a",
    perfume_wall="#f4dcd6", perfume_gloss="#fff6ee", perfume_gold="#d8b46a", perfume_glass="#bfe0e4",
    office_wall="#a9c2c4", office_desk="#d8d0c0", office_window="#e8f4f4",
    street_dusk="#e9a87a", street_sky="#7fa0c0", street_market_door="#3f8f96", street_perfume_door="#d88a9a",
    cafe_grey="#8a96a0", cafe_window="#b8c8d4", cafe_table="#9a8a78", cafe_sun="#ffd08a",
    ws_wall="#8a5a3a", ws_lamp="#ffc070", ws_wood="#b07a48", ws_peg="#c49a6a", ws_board="#efe8dc", ws_dusk="#e8925a",
)
WORKSHOP_CAMS = ("WS_BENCH_LOW", "WS_BENCH_HIGH", "WS_BOARD_LOW", "WS_DOOR", "WS_TOP")
NOTEBOOK_STATES = ("clean", "drop", "spritz", "ring", "sketched", "full")


# ============================================================================================================================
# ====================================================================== THE FISH CAST (Artist A, 2026-12-10)
# ============================================================================================================================
def HSPEC(**kw):
    """a face spec for draw_face: eyes open|wide|closed|happy|squint|half, lid 0..1, brows calm|angry|sad|up|raised|smug|skeptic,
    mouth smile|flat|frown|open|o|grit|laugh|talk|smirk, look (x, y), marks ('blush', 'sweat', 'cheekline', 'forehead')"""
    d = dict(eyes="open", lid=.12, brows="calm", mouth="flat", look=(0, 0))
    d.update(kw)
    if d["eyes"] == "half": d["eyes"] = "open"; d["lid"] = max(d.get("lid", 0), .5)
    return d

def _sph(lo, la, rad=1.0):
    lo, la = math.radians(lo), math.radians(la)
    return rad * math.cos(la) * math.sin(lo), rad * math.sin(la), rad * math.cos(la) * math.cos(lo)

HAIR, HAIR_SH = PAL["hair"], "#120c12"
PENCIL, PENCIL_SH = "#f0c43a", "#a87a14"

def pencil_2d(pl, a, b, w, L, rd=None, ink=6, rim=RIM, body=PENCIL, body_sh=PENCIL_SH, eraser="#ec8c90"):
    """a pencil (or a marker with body/eraser colours) from the point end a to the back end b (screen points), width w"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d) + 1e-9; t = d / Ln; n = np.array([-t[1], t[0]])
    def P(u, s): q = a + t * Ln * u + n * w * .5 * s; return (float(q[0]), float(q[1]))
    graphite = poly([P(0, 0), P(.05, .32), P(.05, -.32)])
    wood = poly([P(.05, .32), P(.15, 1), P(.15, -1), P(.05, -.32)])
    bod = poly([P(.15, 1), P(.86, 1), P(.86, -1), P(.15, -1)])
    ferr = poly([P(.86, 1.04), P(.92, 1.04), P(.92, -1.04), P(.86, -1.04)])
    eras = spline([P(.92, 1.0), P(.985, .9), P(1.0, 0), P(.985, -.9), P(.92, -1.0)], t=.6)
    whole = D.path_union(graphite, wood, bod, ferr, eras)
    pl.flat(wood, "#efcf9e"); pl.flat(graphite, "#3a3436")
    form(pl, bod, body, light=L, shade=body_sh, core=.05, grad=.6, rim=rim, rim_dir=rd, rim_px=3, ink=0, R=w * .5, smooth=.3)
    form(pl, ferr, "#c8c6bc", light=L, shade="#6e6c68", core=.1, ink=0, R=w * .3)
    form(pl, eras, eraser, light=L, shade=mix(eraser, "#000000", .4), core=.1, ink=0, R=w * .3)
    pl.ink(whole, ink, INK_W)

def marker_2d(pl, a, b, w, L, rd=None, ink=6, rim=RIM, col="#2a4a9a"):
    """a whiteboard marker: a fat white barrel with a coloured cap at the back end b and a coloured tip at a"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d) + 1e-9; t = d / Ln; n = np.array([-t[1], t[0]])
    def P(u, s): q = a + t * Ln * u + n * w * .5 * s; return (float(q[0]), float(q[1]))
    tip = poly([P(0, .3), P(.08, .55), P(.08, -.55), P(0, -.3)])
    bod = spline([P(.08, 1), P(.7, 1), P(.7, -1), P(.08, -1)], t=.2)
    cap = spline([P(.68, 1.08), P(1, 1.0), P(1.02, 0), P(1, -1.0), P(.68, -1.08)], t=.5)
    pl.flat(tip, col)
    form(pl, bod, "#f2f0ea", light=L, shade="#9a96a0", core=.05, rim=rim, rim_dir=rd, rim_px=3, ink=0, R=w * .5)
    form(pl, cap, col, light=L, shade=mix(col, "#000000", .5), core=.08, ink=0, R=w * .5)
    pl.ink(D.path_union(tip, bod, cap), ink, INK_W)


# ---------------------------------------------------------------- curly hair on the ball (turns with the head)
def _curly_fn(front=36, temple=18, side=2, back=-46):
    def fn(lo, la):
        a = np.abs(lo)
        hl = np.where(a < 45, front - (front - temple) * (a / 45) ** 2,
             np.where(a < 105, temple + (side - temple) * (a - 45) / 60, side + (back - side) * np.clip((a - 105) / 60, 0, 1)))
        hl = hl - 5 * np.clip(np.sin(np.radians(lo) * 11), 0, 1)        # a bumpy curl edge along the hairline
        return D.smoothstep(-1.2, 1.2, la - hl)
    return fn

def _curl_pts(front=36, temple=18, side=2, back=-46, seed=7, dense=1.0):
    """(lon, lat) of curl bumps: along the hairline (a messy front) and over the top"""
    pts = []
    for lo in np.arange(-180, 180, 17 / dense):
        a = abs(lo)
        hl = (front - (front - temple) * (a / 45) ** 2) if a < 45 else (temple + (side - temple) * (a - 45) / 60 if a < 105 else side + (back - side) * min(1, (a - 105) / 60))
        pts.append((lo, hl + 6))
    r_ = np.random.default_rng(seed)
    for la in (40, 56, 72):
        for lo in np.arange(-180, 180, (22 if la < 60 else 34) / dense):
            pts.append((lo + r_.uniform(-6, 6), la + r_.uniform(-4, 4)))
    for la in (-28, -6, 16):           # the back of the head: curls all over (a rear view is never a smooth dark cap)
        for lo in np.arange(100, 262, 20 / dense):
            lo2 = ((lo + 180) % 360) - 180
            if la < back + 8 + 30 * max(0, 1 - abs(abs(lo2) - 180) / 80) * 0: continue
            pts.append((lo2 + r_.uniform(-6, 6), la + r_.uniform(-4, 4)))
    pts.append((0, 88))
    return pts

def curly_hair(pl, hx, hy, r, yaw, pitch, L, rd, rim=RIM, ink=12, col=HAIR, shade=HAIR_SH, vol=1.06, bump=.16, seed=7,
               front=36, temple=18, side=2, back=-46, behind=False):
    """short dark curly hair: the cap volume + round curl bumps (on the ball, so it turns) breaking the outline, crisp shadow shape,
    a warm light streak, C-shaped curl ticks. behind=True: only the bumps behind the head (call BEFORE the head for a full rim)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, vol, pad=int(r * .4))
    base = region_mask(g, _curly_fn(front, temple, side, back))
    full = base.full() if not behind else np.zeros((H, W), np.float32)
    shapes = []
    for lo, la in _curl_pts(front, temple, side, back, seed):
        x, y, z = on_ball(hx, hy, r * (vol + .02), lo, la, yaw, pitch)
        if behind:
            if z > -.05: continue
        else:
            if z < -.12: continue
        rr = r * bump * (1 + .25 * math.sin(lo * 1.7 + la))
        shapes.append(ellipse(x, y, rr, rr * .92))
    if shapes:
        bm = rast(D.path_union(*shapes)).full()
        if behind:
            hd = rast(ellipse(hx, hy, r * .99, r * .99)).full()
            full = np.clip(bm - hd, 0, 1)
        else:
            # bumps only where they sit on the hair (not on the face): keep a bump pixel if it is outside the ball or the ball there is hair
            hd = rast(ellipse(hx, hy, r * .985, r * .985)).full()
            face_zone = hd * (1 - base.full())
            full = np.maximum(full, bm * (1 - face_zone))
    ys, xs = np.nonzero(full > .01)
    if not len(xs): return None
    x0, y0 = max(0, xs.min() - 3), max(0, ys.min() - 3)   # clamped: a negative start emptied the mask at the frame edge
    m = Mask(full[y0:ys.max() + 4, x0:xs.max() + 4].copy(), x0, y0)
    form_m(pl, m, col, light=L, shade=shade, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=max(4, r * .055), spec=(.07, 16),
           ink=ink, R=r * .3, smooth=.35)
    mm = m.full(); r_ = np.random.default_rng(seed + 1)
    for lo, la in _curl_pts(front, temple, side, back, seed + 3, dense=1.4):
        x, y, z = on_ball(hx, hy, r * (vol + .02), lo + r_.uniform(-5, 5), la + r_.uniform(-3, 3), yaw, pitch)
        if not behind and z < .05: continue
        cr = r * .075
        a0 = r_.uniform(0, 6.28)
        pts = [(x + cr * math.cos(a0 + k * .9), y + cr * math.sin(a0 + k * .9)) for k in range(5)]
        pl.stroke(pts, max(1.5, r * .022), 1, mix(col, "#000000", .6), alpha=.75, clip=mm, taper=(.2, .5))
        pl.stroke([(px - cr * .25, py - cr * .35) for px, py in pts[:3]], max(1.5, r * .02), 1, mix(col, "#ffd8b0", .45), alpha=.45, clip=mm, taper=(.3, .5))
    return m


# ---------------------------------------------------------------- generic hair styles for the rest of the cast
HAIRSTYLES = dict(
    short=dict(front=38, temple=14, side=8, back=-46),
    crop=dict(front=42, temple=22, side=12, back=-40),
    bob=dict(front=30, temple=10, side=-58, back=-62),
    bun=dict(front=34, temple=12, side=4, back=-36),
    pony=dict(front=36, temple=14, side=6, back=-38),
    long=dict(front=30, temple=8, side=-60, back=-70),
)

def _region_fn(front, temple, side, back, wave=0.0):
    def fn(lo, la):
        a = np.abs(lo)
        hl = np.where(a < 45, front - (front - temple) * (a / 45) ** 2,
             np.where(a < 100, temple + (side - temple) * np.clip((a - 45) / 35, 0, 1), side + (back - side) * np.clip((a - 100) / 60, 0, 1)))
        if wave: hl = hl + wave * np.sin(np.radians(lo) * 9)
        return D.smoothstep(-1.2, 1.2, la - hl)
    return fn

def hair_back(pl, hx, hy, r, yaw, pitch, style, col, L, rd, rim=RIM, ink=12):
    """the parts of a hairstyle that sit BEHIND the head (draw before the head): bun, ponytail, the long fall, the bob's back volume"""
    sh = mix(col, "#120a14", .5)
    out = None
    if style == "bun":
        x, y, z = on_ball(hx, hy, r * 1.05, 180, 46, yaw, pitch)
        if z < .2:
            out = form(pl, ellipse(x, y - r * .1, r * .38, r * .34), col, light=L, shade=sh, core=.12, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .3)
    elif style == "pony":
        x, y, z = on_ball(hx, hy, r * 1.04, 180, 20, yaw, pitch)
        sg = -1 if yaw > 0 else 1
        if z < .3:
            tail = D.taper_poly([(x, y), (x + sg * r * .35, y + r * .5), (x + sg * r * .25, y + r * 1.25)], r * .42, r * .1, taper=(0, .9))
            out = form(pl, tail, col, light=L, shade=sh, core=.12, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .2)
    elif style in ("long", "bob"):
        ln = 1.55 if style == "long" else .95
        w0 = r * (1.06 if style == "bob" else 1.1)
        shp = spline([(hx - w0, hy - r * .2), (hx - w0 * 1.04, hy + r * ln * .6), (hx - w0 * .9, hy + r * ln), (hx + w0 * .9, hy + r * ln),
                      (hx + w0 * 1.04, hy + r * ln * .6), (hx + w0, hy - r * .2), (hx, hy - r * 1.05)], t=.8)
        out = form(pl, shp, mix(col, "#000000", .1), light=L, shade=sh, core=.12, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .5)
    return out

def hair_front(pl, hx, hy, r, yaw, pitch, style, col, L, rd, rim=RIM, ink=12, seed=3):
    hs = HAIRSTYLES[style]
    m = paint_hair(pl, hx, hy, r, yaw, pitch, col, _region_fn(hs["front"], hs["temple"], hs["side"], hs["back"], wave=1.5 if style != "crop" else 0),
                   L, rim=rim, rim_dir=rd, ink=ink * .8, vol=1.07 if style != "bob" else 1.1, locks=7, seed=seed, shade=mix(col, "#120a14", .5))
    if style == "bun":
        x, y, z = on_ball(hx, hy, r * 1.05, 180, 46, yaw, pitch)
        if z >= .2:
            form(pl, ellipse(x, y - r * .1, r * .38, r * .34), col, light=L, shade=mix(col, "#120a14", .5), core=.12, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .3)
    return m

def glasses(pl, hx, hy, r, yaw, pitch, col="#3a2a24", L=(-.3, -.5, .7), low=0.0, ink=None, rx=.19, ry=.15):
    """round-ish frames over the eyes (low > 0 sits them down the nose: reading glasses). Draw after the face."""
    hm = rast(ellipse(hx, hy, r * 1.0, r * 1.0)).full()
    lw = max(3, r * .04) if ink is None else ink
    pts = []
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.02, sg * 26, -2 - low * 14, yaw, pitch)
        if z < .15: pts.append(None); continue
        e = ellipse(x, y, r * rx * max(.3, z), r * ry, rot=0)
        pl.flat(e, "#dfeef2", alpha=.22)
        pl.stroke([(x - r * rx * .5 * z, y - r * ry * .4), (x - r * rx * .1 * z, y - r * ry * .7)], max(2, r * .03), 1, "#ffffff", alpha=.6, taper=(.2, .2))
        pl.ink(e, lw, col)
        pts.append((x, y, z))
    if pts[0] and pts[1]:
        a, b = pts[0], pts[1]
        pl.stroke([(a[0] + r * rx * a[2], a[1] - r * .02), ((a[0] + b[0]) / 2, a[1] - r * .06), (b[0] - r * rx * b[2], b[1] - r * .02)], lw * .8, lw * .8, col, taper=(0, 0))
    for i, sg in enumerate((-1, 1)):    # the arm toward the ear on the turned side
        if pts[i] is None: continue
        x, y, z = pts[i]
        ex = on_ball(hx, hy, r * 1.01, sg * 92, 2, yaw, pitch)
        if ex[2] > -.1 and abs(ex[0] - x) > r * .15:
            pl.stroke([(x + math.copysign(r * rx * z, ex[0] - x), y - r * .03), ex[:2]], lw * .8, lw * .7, col, taper=(0, .2))

def goggles(pl, hx, hy, r, yaw, pitch, L, rd, rim=RIM, ink=10, frame="#d8742a", strap="#2a2a30", lat=44, front=True):
    """safety goggles pushed UP on the forehead: an elastic strap round the head and two lenses in a moulded frame above the brows.
    front=False draws only the strap's far half (call before the hair for a back view)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08, pad=6)
    band = region_mask(g, lambda lo, la: D.smoothstep(lat - 1, lat + 1, la + 3 * np.cos(np.radians(lo))) * (1 - D.smoothstep(lat + 9, lat + 11, la + 3 * np.cos(np.radians(lo)))))
    form_m(pl, band, strap, light=L, shade="#121216", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .05)
    x, y, z = on_ball(hx, hy, r * 1.12, 0, lat + 8, yaw, pitch)
    if z < -.1: return
    pts_o, pts_i = [], []
    for lo in np.linspace(-46, 46, 13):
        pts_o.append(on_ball(hx, hy, r * 1.14, lo, lat + 20 - 4 * (abs(lo) / 46) ** 2, yaw, pitch))
        pts_i.append(on_ball(hx, hy, r * 1.14, lo, lat - 3 + 3 * (abs(lo) / 46) ** 2, yaw, pitch))
    vis = [p for p in pts_o + pts_i if p[2] > -.15]
    if len(vis) < 6: return
    shp = spline([p[:2] for p in pts_o if p[2] > -.15] + [p[:2] for p in pts_i[::-1] if p[2] > -.15], t=.5)
    form(pl, shp, frame, light=L, shade=mix(frame, "#2a0a00", .55), core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=r * .1, spec=(.2, 14))
    for sg in (-1, 1):
        cx_, cy_, cz = on_ball(hx, hy, r * 1.16, sg * 22, lat + 8, yaw, pitch)
        if cz < .1: continue
        lens = ellipse(cx_, cy_, r * .17 * max(.35, cz), r * .12)
        form(pl, lens, "#9fd0dc", light=L, shade="#3a6a7a", core=.1, grad=.9, ink=ink * .6, R=r * .08)
        pl.stroke([(cx_ - r * .09 * cz, cy_ - r * .03), (cx_ + r * .02 * cz, cy_ - r * .08)], max(2, r * .03), 1.5, "#ffffff", alpha=.85, taper=(.2, .2))


# ---------------------------------------------------------------- THE HERO
HOOD, HOOD_SH, HOOD_DK = PAL["hoodie"], PAL["hoodie_sh"], "#5a3e10"

def hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, look="plain", face=None):
    """the hero's head at any yaw/pitch: white ball, short dark CURLY hair (messy at the front, curls break the outline), ears, face.
    look='builder': safety goggles pushed up on the forehead and a pencil behind the RIGHT ear (head X = -1). face(p, g) draws over
    the face (a hand pinching the nose, a held cover). Returns anchors: crown, nose (face centre), chin, ear_r, ear_l."""
    builder = look == "builder"
    pa = head_pt(hx, hy, r, -1.05, .05, .44, yaw, pitch); pb = head_pt(hx, hy, r, -.98, .46, -.62, yaw, pitch)
    pm = head_pt(hx, hy, r, -1.08, .24, 0, yaw, pitch)
    pen_front = pm[2] > -.18
    if builder and not pen_front:
        pencil_2d(p, pa[:2], pb[:2], r * .12, L, rd, ink=ink * .5, rim=rim)
    curly_hair(p, hx, hy, r, yaw, pitch, L, rd, rim=rim, ink=ink * .8, behind=True)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    curly_hair(p, hx, hy, r, yaw, pitch, L, rd, rim=rim, ink=ink * .8)
    # the hair throws a crisp shadow down the forehead
    shm = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(24, 30, la) * (np.abs(lo) < 70))
    p.multiply(shm, (.72, .64, .72), alpha=.55, blur=2)
    if builder:
        goggles(p, hx, hy, r, yaw, pitch, L, rd, rim=rim, ink=ink * .8)
    if builder and pen_front:
        pencil_2d(p, pa[:2], pb[:2], r * .12, L, rd, ink=ink * .5, rim=rim)
    draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if face: face(p)
    nose = on_ball(hx, hy, r, 0, -16, yaw, pitch); chin = on_ball(hx, hy, r, 0, -62, yaw, pitch)
    return dict(crown=head_pt(hx, hy, r, 0, 1, 0, yaw, pitch)[:2], nose=nose[:2], chin=chin[:2], mouth=on_ball(hx, hy, r, 0, -32, yaw, pitch)[:2],
                ear_r=on_ball(hx, hy, r, -96, -6, yaw, pitch)[:2], ear_l=on_ball(hx, hy, r, 96, -6, yaw, pitch)[:2])

def torso(p, hx, hy, r, yaw, L, rd, col, shade, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, R=None, bounce="#5a6a7a", shrug=0.0,
          hunch=0.0):
    """the pear torso under a head at yaw, runs off the frame for chest-up (bottom in head radii). shrug 0..1 lifts the shoulders to
    the ears; hunch leans the top forward (toward the yaw side). Returns (full mask, path, info)."""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    top = hy + r * (.72 - .32 * shrug)
    # a SHAPED torso (it read as a straight pillar): neck, rounded shoulders sloping out, the chest, narrowing to the waist, a soft hem.
    # Half-widths in head radii against the distance below the top (also in head radii).
    D_ = (0.0, .22, .5, .85, 1.3, 2.2, 3.4, 4.4, 5.4, 9.0)
    HW = (.5, .8, 1.1, 1.27, 1.28, 1.16, .98, .92, .98, 1.02)
    span = (hy + r * bottom - top) / r
    for t in np.linspace(0, 1, 28):
        y = top + (hy + r * bottom - top) * t
        dd = t * span
        wf = r * w * float(np.interp(dd, D_, HW)) * (1 + .1 * shrug * max(0.0, 1 - dd / 2.5))
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, dd / 1.2) + lean * t + hunch * r * (1 - t) * math.copysign(1, math.sin(a) if abs(math.sin(a)) > .05 else 1)
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.6)
    m = form(p, shp, col, light=L, shade=shade, core=.1, grad=.8, bounce=bounce, bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
             ink=ink, ao=.5, ao_r=24, R=R or r * 1.6)
    i_sh = int(np.argmin([abs(pp[1] - (top + r * .85)) for pp in pts_l]))
    return m.full(), shp, dict(sh_l=pts_l[i_sh], sh_r=pts_r[i_sh], fx=hx + math.sin(a) * r * .33, a=a, top=top, pts_l=pts_l, pts_r=pts_r)

def coat_falloff(p, bm, hx, hy, r, L, bottom=6.5, k=.35):
    """crow lesson: a coat is not flat - darken downward and away from the light, a warm lift on the lit shoulder"""
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    t = np.clip((yy * H - hy - r * 1.5) / (r * (bottom - 1.5)), 0, 1)
    m = (bm * t * k).astype(np.float32)
    p.multiply(Mask(m, 0, 0), (.62, .56, .66))
    sx = hx - math.copysign(r * .8, L[0] if abs(L[0]) > .05 else -1)
    p.add(ellipse(hx + (r * .7 if L[0] > 0 else -r * .7), hy + r * 1.5, r * .9, r * .55), (.22, .14, .05), alpha=.6, blur=r * .3, clip=bm)

def hood_back(p, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, col=HOOD, shade=HOOD_SH, shrug=0.0):
    """the hood bunched behind the neck (drawn BEHIND the torso for front views, OVER it for rear views)"""
    a = math.radians(yaw); s = math.sin(a); cb = math.cos(a)
    cx = hx - s * r * .55; cy = hy + r * (.92 - .25 * max(0, -cb) - .25 * shrug)
    rx = r * (1.12 + .1 * abs(s)); ry = r * (.6 + .22 * max(0, -cb))   # fuller: the hood bunched at the neck
    shp = spline([(cx - rx, cy + ry * .2), (cx - rx * .7, cy - ry * .8), (cx, cy - ry * 1.05), (cx + rx * .7, cy - ry * .8), (cx + rx, cy + ry * .2),
                  (cx + rx * .6, cy + ry * .95), (cx - rx * .6, cy + ry * .95)], t=.8)
    m = form(p, shp, mix(col, "#000000", .06), light=L, shade=shade, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=r * .45)
    if cb < .2:
        mm = m.full()
        p.stroke([(cx - rx * .75, cy - ry * .45), (cx, cy - ry * .75), (cx + rx * .75, cy - ry * .45)], ink * .6, ink * .6, INK_W, clip=mm)
        p.stroke([(cx - rx * .7, cy - ry * .3), (cx, cy - ry * .55), (cx + rx * .7, cy - ry * .3)], r * .12, r * .12, shade, alpha=.6, clip=mm, blur=3)
    return m

def hoodie_front(p, bm, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5, pocket=True, earbuds=True, strap=True, shrug=0.0, swing=0.0):
    """the hero's hoodie: the crossed hood edges at the neck with the WHITE TEE showing, cream drawstrings, the wired EARBUDS hanging round
    the neck (white wire, two buds), the BACKPACK STRAP over his right shoulder (screen left at yaw 0), kangaroo pocket, folds, mottle"""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    fx = hx + s * r * .42
    ny = hy + r * (.84 - .3 * shrug)
    if cb > -.25:
        k = max(.25, cb)
        # the white tee in the neck opening
        tee = spline([(fx - r * .5 * k, ny), (fx + r * .5 * k, ny), (fx + r * .2 * k, ny + r * .42), (fx - r * .2 * k, ny + r * .42)], t=.6)
        form(p, tee, PAL["tee"], light=L, shade="#b8aea4", core=.1, ink=ink * .5, R=r * .2, clip=bm)
        nl = (fx - r * .62 * k, ny - r * .02); nr = (fx + r * .62 * k, ny - r * .02)
        cross = (fx, ny + r * .5)
        for e in ((nl, cross), (nr, cross)):
            band = D.taper_poly([e[0], ((e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2 + r * .05), e[1]], r * .24, r * .2, taper=(.1, .3))
            form(p, band, mix(HOOD, "#ffffff", .06), light=L, shade=HOOD_SH, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .1, clip=bm)
        for sg in (-1, 1):   # drawstrings
            if cb < .35 and sg * s < 0: continue
            ex_ = fx + sg * r * .2 * k; ey = ny + r * .3
            ln = r * (.95 + .12 * sg)
            end = (ex_ + sg * r * .05 + swing * r * .25, ey + ln)
            pts = [(ex_, ey), (ex_ + sg * r * .02 + swing * r * .1, ey + ln * .5), end]
            p.stroke(pts, r * .07 + 2, r * .065 + 2, INK_W, taper=(0, 0), clip=bm)
            p.stroke(pts, r * .05, r * .045, "#efe6d2", taper=(0, 0), clip=bm)
            tip = D.taper_poly([end, (end[0] + swing * r * .04, end[1] + r * .14)], r * .08, r * .07, taper=(0, 0))
            form(p, tip, "#c8c2b4", light=L, shade="#6e6a64", core=.1, ink=3, R=r * .03)
        if earbuds:   # the wire comes from behind the neck on both sides, down the chest, two white buds
            for sg in (-1, 1):
                if cb < .3 and sg * s < 0: continue
                x0_ = fx + sg * r * .78 * k; y0_ = ny - r * .05
                bx = fx + sg * r * (.5 + .05 * sg) * k; by = ny + r * (1.25 + .15 * sg)
                pts = [(x0_, y0_), (x0_ + sg * r * .02, (y0_ + by) / 2), (bx, by - r * .12)]
                p.stroke(pts, r * .045 + 2, r * .04 + 2, INK_W, taper=(0, 0), clip=bm)
                p.stroke(pts, r * .03, r * .028, "#f4f2ee", taper=(0, 0), clip=bm)
                bud = ellipse(bx, by, r * .085, r * .11)
                form(p, bud, "#f6f4f0", light=L, shade="#a8a4a8", core=.1, ink=max(2, ink * .35), R=r * .06, spec=(.3, 14))
    if pocket and cb > .1:
        py0 = hy + r * 3.15; pw = r * 1.05 * max(.4, cb)
        pk = spline([(fx - pw, py0 + r * .1), (fx + pw, py0 + r * .1), (fx + pw * 1.12, py0 + r * 1.05), (fx - pw * 1.12, py0 + r * 1.05)], t=.25)
        form(p, pk, mix(HOOD, "#000000", .04), light=L, shade=HOOD_SH, core=.08, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .55, R=r * .3, clip=bm)
        for sg in (-1, 1):
            p.stroke([(fx + sg * pw * .98, py0 + r * .15), (fx + sg * pw * 1.1, py0 + r * .95)], r * .07, r * .07, HOOD_DK, alpha=.6, clip=bm)
    if strap:   # backpack strap over his RIGHT shoulder (head X -1 side: screen left at yaw 0)
        shx = hx - r * 1.0 * max(.35, abs(cb)) * (1 if cb >= 0 else -1) - s * r * .25
        if not (cb < 0 and s > .5):
            sy0 = hy + r * (.9 - .3 * shrug)
            sgx = 1 if cb >= 0 else -1
            pts = [(shx + sgx * r * .42, sy0 - r * .08), (shx + sgx * r * .36, sy0 + r * .9), (shx + sgx * r * .22, sy0 + r * 1.75), (shx - sgx * r * .05, sy0 + r * 2.3)]
            band = D.taper_poly(pts, r * .36, r * .3, taper=(0, .15))
            sm = form(p, band, "#34343c", light=L, shade="#16161c", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .7, R=r * .12, clip=bm)
            smf = sm.full()
            p.stroke([(x + r * .12, y) for x, y in pts], 2, 2, "#8a8a98", alpha=.5, clip=smf, taper=(0, 0))
            p.stroke([(x - r * .12, y) for x, y in pts], 2, 2, "#8a8a98", alpha=.5, clip=smf, taper=(0, 0))
            by = sy0 + r * 1.25; bx = shx + sgx * r * .33
            form(p, poly([(bx - r * .2, by - r * .1), (bx + r * .2, by - r * .1), (bx + r * .21, by + r * .12), (bx - r * .21, by + r * .12)]),
                 "#22222a", light=L, shade="#0a0a0e", core=.1, ink=ink * .5, R=r * .05, spec=(.25, 10))
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.6), (hx - r * .2, hy + r * 5.0)], [(hx + r * .3, hy + r * 4.4), (hx + r * .8, hy + r * 4.9)]],
          w=r * .2, dark="#2a1800", lit="#fff0b0", a=.4, blur=r * .06, light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), HOOD_DK, n=9, r=(r * .3, r * .8), a=.16, seed=int(abs(yaw)) + 3)

def sleeve(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, col=HOOD, shade=HOOD_SH, rim=RIM, cuff=True, hold=None, dark=0.0,
           roll=None, skin=SKIN, hand_under=None, glove=None, rib=True):
    """a sleeve as ONE tube from the shoulder + rib cuff + the round ball hand (no digits). roll=0.4..0.7: rolled up there (a fat roll
    band, bare white forearm after it). hold(p, hand): a prop drawn after the ball so it sinks into the grip; hand_under(p, hand) before
    the ball (a prop the hand closes over). glove: a colour for a gloved hand (the fishmonger's rubber glove)."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    col = mix(col, "#000000", dark); shade = mix(shade, "#000000", dark)
    d = hand - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    w = w or hr * 1.0
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(hand)], 30)
    end = roll if roll is not None else max(.3, 1 - (hr * .9) / max(Ln, 1))
    k = max(3, int(len(sp) * end))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    if roll is not None:
        fp = [(x, y) for x, y, _, _ in sp[k - 2:]]
        fore = D.taper_poly(fp, w * 1.35, w * 1.15, taper=(0, 0))
        form(p, fore, skin, light=L, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=w * .6)
    # one shape with a ROUND shoulder cap (a square tube end read as an epaulette): the arm hangs from the shoulder
    sl = D.path_union(D.taper_poly(cp, w * 2.1, w * 1.75, taper=(0, 0)), ellipse(cp[0][0] + (cp[1][0] - cp[0][0]) * .6, cp[0][1] + w * .45, w * 1.02, w * 1.02))
    form(p, sl, col, light=L, shade=shade, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=w)
    x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
    if roll is not None:
        band = D.taper_poly([(x - nx * w * 1.05 - tx * w * .2, y - ny * w * 1.05 - ty * w * .2), (x + tx * w * .1, y + ty * w * .1),
                             (x + nx * w * 1.05 - tx * w * .2, y + ny * w * 1.05 - ty * w * .2)], w * .8, w * .8, taper=(.1, .1))
        form(p, band, mix(col, "#ffffff", .1), light=L, shade=shade, core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=w * .3)
        p.stroke([(x - nx * w * .8, y - ny * w * .8), (x + nx * w * .8, y + ny * w * .8)], ink * .4, ink * .4, INK_W, alpha=.7)
    elif cuff:
        cb_ = D.taper_poly([(x - tx * w * .5, y - ty * w * .5), (x, y)], w * 1.8, w * 1.75, taper=(0, 0))
        form(p, cb_, mix(col, "#000000", .12), light=L, shade=mix(shade, "#000000", .2), core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .4)
        if rib:
            cm = rast(cb_).full()
            for j in range(-3, 4):
                q = (x - tx * w * .25 + nx * w * .24 * j, y - ty * w * .25 + ny * w * .24 * j)
                p.stroke([(q[0] - tx * w * .2, q[1] - ty * w * .2), (q[0] + tx * w * .2, q[1] + ty * w * .2)], 2.2, 2.2, shade, alpha=.6, clip=cm, taper=(0, 0))
        # the sleeve mouth the hand comes out of
        p.flat(ellipse(x + tx * w * .05, y + ty * w * .05, w * .75, w * .3, rot=math.degrees(math.atan2(ny, nx))), "#1a1014", alpha=.55)
    if hand_under: hand_under(p, tuple(hand))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    if glove:
        form(p, ball, glove, light=L, shade=mix(glove, "#000000", .45), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr, spec=(.25, 14))
    else:
        form(p, ball, skin, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .95 * sg, y2 + ny2 * w * .95 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .55 - tx2 * w * .3, by - ny2 * sg * w * .55 - ty2 * w * .3)], ink * .5, 1, INK_W, alpha=.85, taper=(0, .6))
    return tuple(el)

def _anchors(hx, hy, r, yaw, shrug=0.0):
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * (1.35 - .35 * shrug)
    sg = math.copysign(1, s) if abs(s) > .02 else 1
    return dict(near=(hx + sg * r * 1.05 * max(.35, abs(cb)) + s * r * .1, shy), far=(hx - sg * r * 1.05 * max(.35, abs(cb)) - s * r * .35, shy),
                left=(hx - r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy))

def hero(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, bottom=6.5, arms=(), look="plain", w=1.0, lean=0.0, head=True,
         shrug=0.0, hunch=0.0, earbuds=True, strap=True, pocket=True, swing=0.0, head_dx=0.0, head_dy=0.0, face=None, before_torso=None,
         prop=None, sleeves=None, roll_at=.5):
    """THE HERO chest-up (or to `bottom` head radii) at yaw/pitch (yaw + turns him to screen RIGHT, pitch + tips the face down).
    look 'plain' (mustard hoodie, earbuds, strap) | 'builder' (+ goggles up, pencil behind the ear, sleeves rolled: pass roll=.55 on arms
    or leave it to the look; sleeves='rolled' forces BOTH sleeves rolled at roll_at (0.35-0.55: lower = more white forearm), 'down' forces
    them down). arms: list of dict(sh='near'|'far'|'left'|'right'|(x, y), hand=(x, y), bend, hr, hold=fn(p, hand),
    hand_under=fn, front=True, before_head=True, roll). shrug 0..1 lifts the shoulders. face(p): drawn over the face (a hand at the nose).
    Returns anchors (near/far/left/right shoulders, bm torso mask, crown, nose, chin, mouth, ears)."""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    anchors = _anchors(hx, hy, r, yaw, shrug)
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        # sleeves: 'rolled' (both rolled at roll_at, the builder look from shot 18 on) | 'down' (never rolled) | None (builder: .55)
        if sleeves == "down": roll = None
        elif sleeves == "rolled": roll = ar.get("roll") or roll_at
        else: roll = ar.get("roll", .55 if look == "builder" else None)
        sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim,
               hold=ar.get("hold"), hand_under=ar.get("hand_under"), dark=ar.get("dark", 0.0), roll=roll)
    if before_torso: before_torso(p)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if cb > -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim, shrug=shrug)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, HOOD, HOOD_SH, ink, bottom, w, lean, rim, shrug=shrug, hunch=hunch, bounce="#7a6a5a")
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.3)
    hoodie_front(p, bm, hx, hy, r, yaw, L, rd, ink, rim=rim, bottom=bottom, pocket=pocket, earbuds=earbuds, strap=strap, shrug=shrug, swing=swing)
    if cb <= -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim, shrug=shrug)
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    if prop: prop(p)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        out.update(hero_head(p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rim, look=look, face=face))
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out


# ---------------------------------------------------------------- THE NOTEBOOK
NB_ASPECT = .8            # height / width: a landscape kraft notebook, so MY 5-YEAR PLAN can be big on a chest-high cover
NB_TEX_W = 1000
KRAFT, KRAFT_SH = PAL["notebook"], PAL["notebook_sh"]
_NB_TEX = {}

def _c4(hexcol, a=1.0):
    c = D.C(hexcol); return skia.Color4f(float(c[0]), float(c[1]), float(c[2]), a)

def _nb_level(state):
    return NOTEBOOK_STATES.index(state) if state in NOTEBOOK_STATES else 0

def notebook_cover_tex(state="clean"):
    """the cover as an RGBA float texture (NB_TEX_W wide, landscape), every mark of the states up to `state` (marks only ever add)"""
    if state in _NB_TEX: return _NB_TEX[state]
    lv = _nb_level(state)
    TW, TH = NB_TEX_W, int(NB_TEX_W * NB_ASPECT)
    sf = skia.Surface(TW, TH); c = sf.getCanvas(); c.clear(_c4(KRAFT))
    rng = np.random.default_rng(11)
    pt = skia.Paint(AntiAlias=True)
    # kraft fibres and mottle (never one flat colour)
    for _ in range(90):
        x, y, rr = rng.uniform(0, TW), rng.uniform(0, TH), rng.uniform(40, 160)
        pt.setColor(_c4("#8a6a3e" if rng.random() < .5 else "#d8b27a", rng.uniform(.05, .12)))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, rr * .5)); c.drawCircle(x, y, rr, pt)
    pt = skia.Paint(AntiAlias=True)
    for _ in range(420):
        x, y = rng.uniform(0, TW), rng.uniform(0, TH); a = rng.uniform(0, math.pi); ln = rng.uniform(6, 22)
        pt.setColor(_c4("#6a4a26" if rng.random() < .6 else "#f0d0a0", rng.uniform(.15, .35))); pt.setStrokeWidth(rng.uniform(1, 2.2))
        c.drawLine(x, y, x + ln * math.cos(a), y + ln * math.sin(a), pt)
    # the hand-lettered title: dark brown marker, narrow, a touch uneven
    import doodle
    tf = doodle.face("ariblk.ttf")
    def word(txt, cy, cap, rot, sx=.62):
        f = skia.Font(tf, cap / .72)
        w = f.measureText(txt) * sx
        c.save(); c.translate(TW * .46, cy); c.rotate(rot); c.scale(sx, 1)
        x = -w / 2 / sx
        for i, ch in enumerate(txt):
            jy = float(rng.uniform(-cap * .03, cap * .03)); jr = float(rng.uniform(-2.5, 2.5))
            gw = f.measureText(ch)
            c.save(); c.translate(x + gw / 2, jy); c.rotate(jr)
            c.drawString(ch, -gw / 2, cap / 2, f, skia.Paint(AntiAlias=True, Color=_c4("#2a1a12", .93)))
            c.restore(); x += gw
        c.restore()
    word("MY 5-YEAR", TH * .33, TW * .15, -2.0)
    word("PLAN", TH * .6, TW * .2, -1.0, sx=.7)
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=TW * .012, StrokeCap=skia.Paint.kRound_Cap, Color=_c4("#2a1a12", .85))
    pth = skia.Path(); pth.moveTo(TW * .25, TH * .76); pth.quadTo(TW * .46, TH * .735, TW * .68, TH * .755); c.drawPath(pth, pt)   # the underline
    # the black elastic band near the right edge (drawn later than the marks it holds)
    def elastic():
        ex = TW * .87
        c.drawRect(skia.Rect.MakeXYWH(ex, 0, TW * .045, TH), skia.Paint(AntiAlias=True, Color=_c4(PAL["elastic"])))
        c.drawRect(skia.Rect.MakeXYWH(ex + TW * .008, 0, TW * .008, TH), skia.Paint(AntiAlias=True, Color=_c4("#5a5866", .6)))
    if lv >= 1:   # the fish-water drop dead centre: a darker wet blot with a ring edge, a splash of satellites, a glint
        cx, cy, R = TW * .47, TH * .5, TW * .085
        blot = skia.Path()
        for k in range(26):
            a = k / 26 * 2 * math.pi; rr = R * (1 + .12 * math.sin(a * 5) + .06 * math.sin(a * 9))
            (blot.moveTo if k == 0 else blot.lineTo)(cx + rr * math.cos(a), cy + rr * math.sin(a) * .9)
        blot.close()
        c.drawPath(blot, skia.Paint(AntiAlias=True, Color=_c4("#6a4c2a", .55)))
        c.drawPath(blot, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=TW * .008, Color=_c4("#4a3018", .6)))
        for k in range(7):
            a = rng.uniform(0, 2 * math.pi); d = R * rng.uniform(1.3, 1.9)
            c.drawCircle(cx + d * math.cos(a), cy + d * math.sin(a) * .9, R * rng.uniform(.08, .18), skia.Paint(AntiAlias=True, Color=_c4("#6a4c2a", .5)))
        c.drawOval(skia.Rect.MakeXYWH(cx - R * .55, cy - R * .6, R * .45, R * .22), skia.Paint(AntiAlias=True, Color=_c4("#fff8ec", .55)))
    if lv >= 2:   # the pink spritz speckle over the top-left corner
        for _ in range(260):
            a = rng.uniform(0, 2 * math.pi); d = abs(rng.normal(0, TW * .16))
            x, y = TW * .12 + d * math.cos(a), TH * .14 + d * math.sin(a) * .8
            c.drawCircle(x, y, rng.uniform(2, 7), skia.Paint(AntiAlias=True, Color=_c4("#d86a8e", rng.uniform(.25, .6))))
        p2 = skia.Paint(AntiAlias=True, Color=_c4("#e8909e", .22)); p2.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 50))
        c.drawCircle(TW * .14, TH * .16, TW * .16, p2)
    if lv >= 3:   # the brown mug ring, lower left, a little broken
        pr = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=TW * .016, Color=_c4(PAL["mug_ring"], .7))
        c.drawArc(skia.Rect.MakeXYWH(TW * .05, TH * .58, TW * .3, TW * .3), 200, 290, False, pr)
        pr.setStrokeWidth(TW * .006); pr.setColor(_c4(PAL["mug_ring"], .45))
        c.drawArc(skia.Rect.MakeXYWH(TW * .065, TH * .595, TW * .27, TW * .27), 120, 200, False, pr)
    elastic()
    if lv >= 2:   # the blotter strip tucked under the elastic, sticking out of the top
        c.save(); c.rotate(4, TW * .89, TH * .3)
        c.drawRect(skia.Rect.MakeXYWH(TW * .855, -TH * .2, TW * .07, TH * .55), skia.Paint(AntiAlias=True, Color=_c4(PAL["blotter"])))
        c.drawRect(skia.Rect.MakeXYWH(TW * .855, -TH * .2, TW * .07, TH * .55), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=_c4("#a89a8a")))
        c.drawRect(skia.Rect.MakeXYWH(TW * .855, TH * .2, TW * .07, TH * .1), skia.Paint(AntiAlias=True, Color=_c4("#e89aa8", .35)))
        c.restore()
        c.drawRect(skia.Rect.MakeXYWH(TW * .87, TH * .12, TW * .045, TH * .1), skia.Paint(AntiAlias=True, Color=_c4(PAL["elastic"])))   # elastic over it
    # worn edges
    pe = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=TW * .02, Color=_c4("#6a4a2a", .35))
    pe.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)); c.drawRect(skia.Rect.MakeWH(TW, TH), pe)
    a = sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    _NB_TEX[state] = a
    return a

def _sketch_page(c, x0, y0, w, h, rng, kind, ink="#2a3a6a"):
    """lines-only page content: ruled lines, then diagrams (boxes, arrows, a wheel, a circled box), scribbled 'words' as wavy lines"""
    pl = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2, Color=_c4("#9ab4c8", .6))
    for k in range(1, 14):
        y = y0 + h * k / 14; c.drawLine(x0 + w * .04, y, x0 + w * .96, y, pl)
    pk = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w * .012, StrokeCap=skia.Paint.kRound_Cap,
                    StrokeJoin=skia.Paint.kRound_Join, Color=_c4(ink, .85))
    def scrib(x, y, ln):
        pth = skia.Path(); pth.moveTo(x, y)
        for k in range(int(ln / 14)):
            pth.lineTo(x + k * 14 + 7, y - 5 - rng.uniform(0, 4)); pth.lineTo(x + k * 14 + 14, y + rng.uniform(-1, 2))
        c.drawPath(pth, pk)
    if kind == "full2":      # the left page in R5: his old plan crossed through, a robot doodle, a sticky note, a cardboard sketch
        for k in range(2, 8, 2):
            scrib(x0 + w * .1, y0 + h * k / 14, w * rng.uniform(.3, .6))
            c.drawLine(x0 + w * .08, y0 + h * k / 14 - 4, x0 + w * .7, y0 + h * k / 14 - 8, pk)
        pr = skia.Paint(pk); pr.setColor(_c4("#b8402a", .85))
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * .52, y0 + h * .55, w * .3, h * .2), pr)
        for dx in (.58, .76): c.drawCircle(x0 + w * dx, y0 + h * .78, w * .04, pr)
        c.drawLine(x0 + w * .67, y0 + h * .55, x0 + w * .67, y0 + h * .47, pr); c.drawCircle(x0 + w * .67, y0 + h * .45, w * .015, pr)
        c.drawRect(skia.Rect.MakeXYWH(x0 + w * .08, y0 + h * .6, w * .28, w * .24), skia.Paint(AntiAlias=True, Color=_c4("#f6e27a", .95)))
        pp = skia.Paint(pk); pp.setColor(_c4("#5a5a5a", .8))
        for k in range(3): c.drawLine(x0 + w * .11, y0 + h * .66 + k * w * .05, x0 + w * .32, y0 + h * .66 + k * w * .05, pp)
    if kind == "plan":       # his own neat plan: scribbled lines in rows, ticks
        for k in range(2, 12, 2):
            scrib(x0 + w * .1, y0 + h * k / 14, w * rng.uniform(.4, .75))
    if kind in ("diagram", "full"):
        bx = [(x0 + w * .12, y0 + h * .2), (x0 + w * .55, y0 + h * .2), (x0 + w * .33, y0 + h * .6)]
        for (x, y) in bx: c.drawRect(skia.Rect.MakeXYWH(x, y, w * .3, h * .18), pk)
        for (a, b) in ((0, 2), (1, 2)):
            ax, ay = bx[a][0] + w * .15, bx[a][1] + h * .18; bx_, by_ = bx[b][0] + w * .15, bx[b][1]
            c.drawLine(ax, ay, bx_, by_, pk)
            ang = math.atan2(by_ - ay, bx_ - ax)
            for s in (-1, 1):
                c.drawLine(bx_, by_, bx_ - 18 * math.cos(ang + s * .5), by_ - 18 * math.sin(ang + s * .5), pk)
        for (x, y) in bx: scrib(x + w * .04, y + h * .1, w * .2)
    if kind == "full":       # other hands: a wheel doodle in red, a big circle in green, notes in pencil
        pr = skia.Paint(pk); pr.setColor(_c4("#b8402a", .85))
        c.drawCircle(x0 + w * .78, y0 + h * .78, w * .1, pr); c.drawCircle(x0 + w * .78, y0 + h * .78, w * .02, pr)
        pg = skia.Paint(pk); pg.setColor(_c4("#2a7a4a", .85)); pg.setStrokeWidth(w * .016)
        c.drawOval(skia.Rect.MakeXYWH(x0 + w * .28, y0 + h * .55, w * .4, h * .3), pg)
        pp = skia.Paint(pk); pp.setColor(_c4("#5a5a5a", .8))
        for k in range(3): c.drawLine(x0 + w * .08, y0 + h * (.86 + k * .04), x0 + w * .45, y0 + h * (.86 + k * .04), pp)

def notebook_spread_tex(state="sketched"):
    """the open notebook: two pages side by side (NB_TEX_W * 2 wide). clean/drop/spritz/ring: his own neat plan; sketched: the planner's
    diagram on the right page; full: every page in several hands + the stains ghosting through (R5)"""
    key = "spread_" + state
    if key in _NB_TEX: return _NB_TEX[key]
    lv = _nb_level(state)
    TW, TH = NB_TEX_W * 2, int(NB_TEX_W * NB_ASPECT)
    sf = skia.Surface(TW, TH); c = sf.getCanvas(); c.clear(_c4("#f4ecdc"))
    rng = np.random.default_rng(5)
    _sketch_page(c, 0, 0, TW / 2, TH, rng, "full2" if lv >= 5 else "plan")
    _sketch_page(c, TW / 2, 0, TW / 2, TH, rng, "full" if lv >= 5 else ("diagram" if lv >= 4 else "plan"), ink="#2a3a6a" if lv < 4 else "#1a2a7a")
    if lv >= 1:
        c.drawCircle(TW * .24, TH * .5, TW * .03, skia.Paint(AntiAlias=True, Color=_c4("#c8b48a", .35)))
    if lv >= 3:
        c.drawArc(skia.Rect.MakeXYWH(TW * .03, TH * .6, TW * .14, TW * .14), 200, 280, False,
                  skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10, Color=_c4(PAL["mug_ring"], .3)))
    g = skia.Paint(AntiAlias=True, Color=_c4("#5a4a3a", .35)); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))
    c.drawRect(skia.Rect.MakeXYWH(TW / 2 - 18, -40, 36, TH + 80), g)
    a = sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    _NB_TEX[key] = a
    return a

def nb_quad(x, y, w, ang=0.0, persp=(0.0, 0.0), aspect=NB_ASPECT, spread=False):
    """the 4 screen corners (TL, TR, BR, BL) of a notebook centred at (x, y), w wide, turned ang degrees (clockwise), with a simple
    perspective: persp[0] > 0 makes the RIGHT edge shorter (turned away), persp[1] > 0 makes the TOP edge shorter (tipped back)"""
    hw = w / 2 * (2 if spread else 1); hh = w * aspect / 2
    kx, ky = persp
    pts = [(-hw * (1 - ky), -hh * (1 + kx)), (hw * (1 - ky), -hh * (1 - kx)), (hw * (1 + ky), hh * (1 - kx)), (-hw * (1 + ky), hh * (1 + kx))]
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]

def notebook(p, quad, L, rd=None, state="clean", view="cover", ink=8, rim=RIM, thick=None, light_k=1.0, gloss=0.0):
    """THE NOTEBOOK into Plane p. quad: 4 screen corners TL, TR, BR, BL of the cover (nb_quad(...) helps) - any perspective.
    view 'cover' (closed, the cover with every mark of `state`), 'spread' (open: quad is the whole two-page spread), 'back' (the plain
    back cover). thick: (dx, dy) screen vector of the page-block edge seen under the cover (None: about 5 % of the width, down-right).
    state in NOTEBOOK_STATES: clean, drop, spritz, ring, sketched (+ ruffled pages, a sheet sticking out), full (+ coloured tabs).
    Returns the full-frame alpha of the notebook (for keep_mix)."""
    q = np.array(quad, np.float32)
    lv = _nb_level(state)
    wlen = float(np.linalg.norm(q[1] - q[0]))
    if view == "spread": tex = notebook_spread_tex(state)
    elif view == "back":
        # a plain kraft back: fibres from noise, NOT from the front texture (that left a ghost MY 5-YEAR PLAN on the back)
        tex = notebook_cover_tex("clean").copy()
        nz = np.random.default_rng(5).random(tex.shape[:2]).astype(np.float32)
        nz = .6 * cv2.GaussianBlur(nz, (0, 0), 1.2) + .4 * cv2.GaussianBlur(nz, (0, 0), 18) * 4 - .8
        tex[..., :3] = np.array(D.C(KRAFT), np.float32) * (.95 + .06 * np.clip(nz, -1, 1))[..., None]
    else: tex = notebook_cover_tex(state)
    th, tw = tex.shape[:2]
    # the page block under the cover (edge thickness) + ruffled pages for sketched/full
    if view != "spread":
        tv = np.array(thick if thick is not None else (wlen * .025, wlen * .05), np.float32)
        if lv >= 4: tv = tv * 1.5
        blk = [tuple(q[0] + tv * .2), tuple(q[1] + tv), tuple(q[2] + tv), tuple(q[3] + tv)]
        pb = poly([tuple(q[0]), tuple(q[1]), blk[1], blk[2], blk[3], tuple(q[3])])
        form(p, pb, "#efe6d4", light=L, shade="#a89a88", core=.1, ink=ink, R=wlen * .02)
        pm_ = rast(pb).full()
        for k in range(1, 5):
            t = k / 5.0
            p.stroke([tuple(q[1] + tv * t), tuple(q[2] + tv * t), tuple(q[3] + tv * t)], 1.5, 1.5, "#b8a890", alpha=.7, clip=pm_, taper=(0, 0))
        if lv >= 4:   # a loose sketch sheet sticking out of the bottom edge, and (full) coloured tabs on the top edge
            m0 = q[3] * .55 + q[2] * .45 + tv
            d = (q[2] - q[3]) / (np.linalg.norm(q[2] - q[3]) + 1e-9); n = np.array([-d[1], d[0]]) * -1
            sheet = poly([tuple(m0), tuple(m0 + d * wlen * .28), tuple(m0 + d * wlen * .3 + n * -wlen * .07), tuple(m0 + n * -wlen * .06)])
            form(p, sheet, "#f6f2e8", light=L, shade="#b8b0a4", core=.1, ink=ink * .7, R=wlen * .02)
            if lv >= 5:
                for k, col in enumerate(("#e85a5a", "#5ab0e8", "#f0c040")):
                    t0 = .2 + k * .22
                    a0 = q[0] * (1 - t0) + q[1] * t0; a1 = q[0] * (1 - t0 - .08) + q[1] * (t0 + .08)
                    up = (q[0] - q[3]) / (np.linalg.norm(q[0] - q[3]) + 1e-9) * wlen * .07
                    form(p, poly([tuple(a0), tuple(a1), tuple(a1 + up), tuple(a0 + up)]), col, light=L, shade=mix(col, "#000000", .4), core=.1, ink=ink * .6, R=wlen * .01)
    src = np.array([(0, 0), (tw, 0), (tw, th), (0, th)], np.float32)
    x0, y0 = np.floor(q.min(0)).astype(int) - 4; x1, y1 = np.ceil(q.max(0)).astype(int) + 4
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return np.zeros((H, W), np.float32)
    M = cv2.getPerspectiveTransform(src, q - np.array([x0, y0], np.float32))
    warped = cv2.warpPerspective(tex, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if wlen < tw * .6 else cv2.INTER_LINEAR, borderValue=0)
    shp = poly([tuple(v) for v in q])
    m = rast(shp, pad=4)
    a = m.full()[y0:y1, x0:x1]
    rgb = warped[..., :3]
    # soft form light across the cover (lighter toward the key), a darker far edge, the rim on the edge toward the back light
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    cxq, cyq = q.mean(0)
    Lx, Ly = L[0], L[1]
    t = ((xx - cxq) * Lx + (yy - cyq) * Ly) / (wlen * .7 + 1e-6)
    shade = (1 + .14 * np.clip(t, -1, 1) * light_k)[..., None]
    rgb = rgb * shade
    if gloss:
        rgb = rgb + gloss * np.exp(-((xx - cxq + wlen * .2) ** 2 + (yy - cyq + wlen * .15) ** 2) / (wlen * .25) ** 2)[..., None] * .5
    if rd is not None:
        dd = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        side = np.clip(((xx - cxq) * rd[0] + (yy - cyq) * rd[1]) / (wlen * .5), 0, 1)
        band = np.exp(-(np.maximum(0, dd - ink * .5) / max(2, wlen * .012)) ** 2) * side
        rgb = rgb + (np.array(D.C(rim), np.float32) - rgb) * band[..., None] * .8
    full_rgb = np.zeros((H, W, 3), np.float32); full_rgb[y0:y1, x0:x1] = np.clip(rgb, 0, 1)
    full_a = np.zeros((H, W), np.float32); full_a[y0:y1, x0:x1] = a
    p.over_box(Mask(full_a[y0:y1, x0:x1], x0, y0), full_rgb[y0:y1, x0:x1], full_a[y0:y1, x0:x1])
    p.ink(shp, ink, INK_W)
    if view == "spread":   # the gutter crease line
        p.stroke([tuple((q[0] + q[1]) / 2), tuple((q[3] + q[2]) / 2)], ink * .5, ink * .5, INK_W, alpha=.6, taper=(0, 0))
    return full_a

def notebook_edge(p, a, b, thick, L, rd=None, state="clean", ink=7, rim=RIM):
    """the closed notebook seen edge-on (pinned under an arm, held flat in profile): a kraft slab from screen point a to b, `thick` px,
    with the page edges and the black elastic showing"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d) + 1e-9; t = d / Ln; n = np.array([-t[1], t[0]])
    tk = thick * (1.4 if _nb_level(state) >= 4 else 1.0)
    def P(u, s): q_ = a + t * Ln * u + n * tk * s; return (float(q_[0]), float(q_[1]))
    slab = poly([P(0, -.5), P(1, -.5), P(1, .5), P(0, .5)])
    form(p, slab, "#efe6d4", light=L, shade="#a89a88", core=.1, ink=0, R=tk * .4)
    for s in (-.5, .5):
        p.stroke([P(0, s * .82), P(1, s * .82)], tk * .2, tk * .2, KRAFT, taper=(0, 0))
    for k in range(1, 4):
        p.stroke([P(.02, -.3 + k * .15), P(.98, -.3 + k * .15)], 1.2, 1.2, "#b8a890", alpha=.7, taper=(0, 0))
    p.flat(poly([P(.86, -.55), P(.9, -.55), P(.9, .55), P(.86, .55)]), PAL["elastic"])
    p.ink(slab, ink, INK_W)


# ---------------------------------------------------------------- THE REST OF THE CAST: one person builder + an outfit per character
ball_head = head
def _sh(col, k=.5): return mix(col, "#140c18", k)

OUTFIT = {
    # who: top colour, garment kind, sleeve roll, hair style/colour, hat, extras
    "fishmonger": dict(top="#dfe6ea", kind="apron", apron=PAL["fishmonger_apron"], roll=.5, hair="short", hair_col="#3a2a22", hat="paper",
                       beard="#3a2a22", w=1.12),
    "assistant1": dict(top=PAL["assistant_uniform"], kind="uniform", scarf_knot=PAL["assistant_scarf"], hair="bun", hair_col="#2a1a18", w=.95),
    "assistant2": dict(top=PAL["assistant_uniform"], kind="uniform", scarf_knot=PAL["assistant_scarf"], hair="bob", hair_col="#a8743a", w=.95),
    "roller": dict(top=PAL["roller_cardigan"], kind="cardigan", inner="#d8d2c8", hair="bob", hair_col="#6a4a32", scarf="#7a5a6a", w=1.0),
    "sigher": dict(top="#9a9ca2", kind="jumper", hat="beanie", hat_col=PAL["sigher_beanie"], hair="crop", hair_col="#4a3a30", beard="#5a4a3e",
                   w=1.22),
    "scroller": dict(top=PAL["scroller_jacket"], kind="jacket", inner="#c8c0b0", hair="crop", hair_col="#1e1a1c", hood=True, w=1.05),
    "tinkerer": dict(top=PAL["tinkerer_shirt"], kind="boiler", roll=.5, hair="pony", hair_col="#5a2a1e", goggles=True, w=.98),
    "planner": dict(top=PAL["planner_denim"], kind="shirt", inner=None, hair="crop", hair_col="#2a1e1a", beard="#2a1e1a", marker=True, roll=.62, w=1.08),
    "maker": dict(top="#8a8e94", kind="apron", apron=PAL["maker_apron"], hat="beanie", hat_col=PAL["maker_beanie"], hair="short",
                  hair_col="#3a2a20", pencil=True, roll=None, w=1.04),
    "newcomer": dict(top=PAL["newcomer_cardigan"], kind="cardigan", inner="#f0e6d4", hair="bob", hair_col="#2a1c1a", glasses=PAL["newcomer_glasses"], w=.95),
    "mum": dict(top="#b86a6a", kind="cardigan", inner="#efe4d4", hair="bun", hair_col="#7a6a62", glasses="#5a3a2a", glasses_low=.45, w=1.05),
    "shopper1": dict(top="#4a6a9a", kind="jacket", inner="#e8e0d0", hair="short", hair_col="#2a2020", w=1.0),
    "shopper2": dict(top="#c86a4a", kind="jumper", hair="bob", hair_col="#3a2418", w=.95),
}

def paper_cap(pl, hx, hy, r, yaw, pitch, L, rd, rim=RIM, ink=12, col=PAL["fishmonger_cap"]):
    """the fishmonger's white paper cap: a soft white crown sitting high on the head, a folded edge band and one centre crease"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.12, pad=8)
    crown = region_mask(g, lambda lo, la: D.smoothstep(36, 40, la + 3 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=L, shade="#a8b0bc", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), ink=ink, R=r * .35)
    cm = crown.full()
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.14, pad=8)
    band = region_mask(g2, lambda lo, la: D.smoothstep(35, 37, la + 3 * np.cos(np.radians(lo))) * (1 - D.smoothstep(45, 47, la + 3 * np.cos(np.radians(lo)))))
    form_m(pl, band, "#e8eef2", light=L, shade="#9aa4b0", core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=r * .06)
    pts = [on_ball(hx, hy, r * 1.12, 0, la, yaw, pitch) for la in (48, 64, 80, 92)]
    vis = [q[:2] for q in pts if q[2] > -.1]
    if len(vis) > 1: pl.stroke(vis, max(2, r * .025), 1.5, "#8a94a0", alpha=.8, clip=cm, taper=(.2, .4))
    pts = [on_ball(hx, hy, r * 1.145, lo, 41, yaw, pitch) for lo in range(-80, 81, 10)]
    vis = [q[:2] for q in pts if q[2] > .05]
    if len(vis) > 2: pl.stroke(vis, max(3, r * .035), max(3, r * .035), PAL["fishmonger_apron"], alpha=.9, taper=(0, 0))
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(28, 36, la) * (np.abs(lo) < 80))
    pl.multiply(sh, (.66, .6, .66), alpha=.6, blur=2)

def garment(p, bm, kind, o, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5, shrug=0.0):
    """the front of a top, clipped to the torso mask bm: apron | uniform | cardigan | jumper | jacket | shirt | boiler | tee"""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    fx = hx + s * r * .42; k = max(.25, cb)
    ny = hy + r * (.84 - .3 * shrug)
    top = o["top"]; tsh = _sh(top)
    if cb < -.25:   # seen from behind: a centre seam, the collar line
        p.stroke([(hx - s * r * .2, ny + r * .2), (hx - s * r * .2, hy + r * bottom)], 3, 3, tsh, alpha=.4, clip=bm, taper=(0, 0))
        return
    if kind in ("tee", "apron", "jumper"):
        neck = spline([(fx - r * .45 * k, ny), (fx + r * .45 * k, ny), (fx + r * .3 * k, ny + r * .28), (fx - r * .3 * k, ny + r * .28)], t=.7)
        form(p, neck, mix(top, "#ffffff", .1), light=L, shade=tsh, core=.1, ink=ink * .5, R=r * .12, clip=bm)
        if kind == "jumper":
            rib = D.taper_poly([(fx - r * .55 * k, ny + r * .02), (fx, ny + r * .32), (fx + r * .55 * k, ny + r * .02)], r * .2, r * .2, taper=(0, 0))
            form(p, rib, mix(top, "#000000", .08), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .08, clip=bm)
            knit(p, bm, (int(hx - 2.2 * r), int(ny + r * .3), int(hx + 2.2 * r), int(hy + r * bottom)), tsh, step=max(10, int(r * .16)), a=.18)
    if kind == "apron":
        ap = o["apron"]; aps = _sh(ap, .45)
        y0 = ny + r * .55; w0 = r * .5 * k; w1 = r * 1.05 * max(.5, k)
        bib = spline([(fx - w0, y0), (fx + w0, y0), (fx + w0 * 1.05, y0 + r * 1.0), (fx + w1, y0 + r * 1.35), (fx + w1 * 1.05, hy + r * bottom),
                      (fx - w1 * 1.05, hy + r * bottom), (fx - w1, y0 + r * 1.35), (fx - w0 * 1.05, y0 + r * 1.0)], t=.25)
        m = form(p, bib, ap, light=L, shade=aps, core=.1, grad=.85, rim=rim, rim_dir=rd, rim_px=8, ink=ink * .8, R=r * .6, clip=bm,
                 spec=(.12, 12) if o.get("hat") == "paper" else None)
        mm = m.full()
        for sg in (-1, 1):   # the neck strap
            p.stroke([(fx + sg * w0 * .8, y0 + r * .05), (fx + sg * r * .45 * k, ny + r * .05)], r * .1, r * .1, aps, clip=bm, taper=(0, 0))
        pk = spline([(fx - r * .4 * k, y0 + r * 1.55), (fx + r * .4 * k, y0 + r * 1.55), (fx + r * .42 * k, y0 + r * 2.15), (fx - r * .42 * k, y0 + r * 2.15)], t=.2)
        form(p, pk, mix(ap, "#000000", .06), light=L, shade=aps, core=.1, ink=ink * .5, R=r * .2, clip=mm)
        p.stroke([(fx + r * .1 * k, y0 + r * 1.4), (fx + r * .12 * k, y0 + r * 1.62)], r * .05, r * .05, "#e8c040", clip=mm)   # a pencil in the pocket
        if o.get("hat") == "paper":   # wet rubber: long glints
            p.stroke([(fx - w1 * .55, y0 + r * 1.6), (fx - w1 * .45, hy + r * bottom * .9)], r * .08, r * .03, "#e8fbff", alpha=.45, clip=mm, blur=3)
            p.stroke([(fx + w1 * .45, y0 + r * 1.9), (fx + w1 * .55, hy + r * bottom * .85)], r * .05, r * .02, "#e8fbff", alpha=.35, clip=mm, blur=3)
        return
    if kind == "uniform":
        for sg in (-1, 1):
            lap = poly([(fx + sg * r * .5 * k, ny - r * .02), (fx + sg * r * .06, ny + r * 1.05), (fx + sg * r * .5 * k, ny + r * .7), (fx + sg * r * .75 * k, ny + r * .25)])
            form(p, lap, mix(top, "#ffffff", .08), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .1, clip=bm)
        knot = o["scarf_knot"]
        kx, ky = fx, ny + r * .35
        form(p, ellipse(kx, ky, r * .2, r * .16), knot, light=L, shade=_sh(knot, .4), core=.1, ink=ink * .6, R=r * .1)
        for sg in (-1, 1):
            tail = D.taper_poly([(kx, ky + r * .05), (kx + sg * r * .2, ky + r * .45), (kx + sg * r * .14, ky + r * .75)], r * .22, r * .12, taper=(0, .2))
            form(p, tail, knot, light=L, shade=_sh(knot, .4), core=.1, ink=ink * .6, R=r * .08)
        for j in range(3):
            form(p, ellipse(fx + r * .02, ny + r * (1.4 + j * .6), r * .06, r * .06), "#d8c8a0", light=L, shade="#8a7a50", core=.1, ink=2, R=r * .04)
        return
    if kind == "cardigan":
        inner = o.get("inner", "#e8e0d0")
        v = spline([(fx - r * .42 * k, ny), (fx + r * .42 * k, ny), (fx + r * .2 * k, ny + r * 2.0), (fx, ny + r * 2.3), (fx - r * .2 * k, ny + r * 2.0)], t=.3)
        form(p, v, inner, light=L, shade=_sh(inner, .35), core=.1, ink=ink * .6, R=r * .3, clip=bm)
        for sg in (-1, 1):
            edge = D.taper_poly([(fx + sg * r * .42 * k, ny), (fx + sg * r * .22 * k, ny + r * 2.0), (fx + sg * r * .1, hy + r * bottom)], r * .2, r * .22, taper=(0, 0))
            form(p, edge, mix(top, "#ffffff", .06), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .5, R=r * .08, clip=bm)
        for j in range(4):
            yb = ny + r * (2.3 + j * .65)
            if yb > hy + r * (bottom - .2): break      # never below the hem
            form(p, ellipse(fx + r * .1, yb, r * .065, r * .065), mix(top, "#000000", .3), light=L, shade="#1a1014", core=.1, ink=2, R=r * .04)
        knit(p, bm, (int(hx - 2.2 * r), int(ny), int(hx + 2.2 * r), int(hy + r * bottom)), tsh, step=max(10, int(r * .18)), a=.12)
        return
    if kind in ("jacket",):
        inner = o.get("inner", "#e8e0d0")
        neck = spline([(fx - r * .4 * k, ny), (fx + r * .4 * k, ny), (fx + r * .2 * k, ny + r * .5), (fx - r * .2 * k, ny + r * .5)], t=.6)
        form(p, neck, inner, light=L, shade=_sh(inner, .35), core=.1, ink=ink * .5, R=r * .12, clip=bm)
        for sg in (-1, 1):
            col_ = poly([(fx + sg * r * .4 * k, ny - r * .1), (fx + sg * r * .62 * k, ny - r * .05), (fx + sg * r * .38 * k, ny + r * .7), (fx + sg * r * .12, ny + r * .55)])
            form(p, col_, mix(top, "#ffffff", .06), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .1, clip=bm)
        p.stroke([(fx + r * .04, ny + r * .55), (fx + r * .08, hy + r * bottom)], max(3, r * .035), max(3, r * .035), _sh(top, .65), clip=bm, taper=(0, 0))
        for sg in (-1, 1):
            p.stroke([(fx + sg * r * .5 * k, hy + r * 3.0), (fx + sg * r * .62 * k, hy + r * 3.9)], r * .05, r * .05, _sh(top, .6), alpha=.8, clip=bm)
        return
    if kind in ("shirt", "boiler"):
        for sg in (-1, 1):   # collar points
            col_ = poly([(fx + sg * r * .05, ny + r * .12), (fx + sg * r * .5 * k, ny - r * .08), (fx + sg * r * .36 * k, ny + r * .55)])
            form(p, col_, mix(top, "#ffffff", .1), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .08, clip=bm)
        p.stroke([(fx, ny + r * .3), (fx + r * .03, hy + r * bottom)], max(3, r * .04), max(3, r * .04), _sh(top, .55), alpha=.8, clip=bm, taper=(0, 0))
        for j in range(5):
            if ny + r * (.6 + j * .7) > hy + r * (bottom - .2): break
            form(p, ellipse(fx + r * (.09 + j * .004), ny + r * (.6 + j * .7), r * .05, r * .05), "#efe8dc" if kind == "shirt" else "#c8c0b0",
                 light=L, shade="#8a8078", core=.1, ink=2, R=r * .03)
        for sg in (-1, 1) if kind == "boiler" else (1,):
            px_ = fx + sg * r * .55 * k
            pk = poly([(px_ - r * .25 * k, ny + r * 1.0), (px_ + r * .25 * k, ny + r * 1.0), (px_ + r * .25 * k, ny + r * 1.55), (px_ - r * .25 * k, ny + r * 1.55)])
            form(p, pk, mix(top, "#000000", .05), light=L, shade=tsh, core=.1, ink=ink * .5, R=r * .1, clip=bm)
            flap = poly([(px_ - r * .27 * k, ny + r * .95), (px_ + r * .27 * k, ny + r * .95), (px_ + r * .27 * k, ny + r * 1.15), (px_, ny + r * 1.22), (px_ - r * .27 * k, ny + r * 1.15)])
            form(p, flap, mix(top, "#ffffff", .05), light=L, shade=tsh, core=.1, ink=ink * .5, R=r * .06, clip=bm)
        if kind == "shirt":   # denim: twill streaks
            rng = np.random.default_rng(3)
            for _ in range(40):
                x = rng.uniform(hx - 2 * r, hx + 2 * r); y = rng.uniform(ny, hy + r * bottom)
                p.stroke([(x, y), (x + r * .25, y + r * .25)], 2, 2, "#8aa8c8", alpha=.18, clip=bm, taper=(0, 0))
        return

def scarf_roll(p, hx, hy, r, yaw, L, rd, col, ink=12, rim=RIM, up=0.0):
    """a scarf wound round the neck up to the chin (draw AFTER the head so it covers the chin): three fat rolls + a hanging end"""
    a = math.radians(yaw); s = math.sin(a)
    cx = hx + s * r * .2
    sh = _sh(col, .45)
    for j, (yy, ww) in enumerate(((.95, 1.0), (.72, .92), (.5 - up * .15, .8))):
        e = ellipse(cx, hy + r * yy, r * ww, r * .2, rot=-4 + j * 4)
        form(p, e, mix(col, "#ffffff", .04 * j), light=L, shade=sh, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .7, R=r * .16)
    end = D.taper_poly([(cx + r * .45, hy + r * .95), (cx + r * .55, hy + r * 1.6), (cx + r * .5, hy + r * 2.3)], r * .34, r * .3, taper=(0, 0))
    form(p, end, col, light=L, shade=sh, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .7, R=r * .15)
    for k in range(4):
        p.stroke([(cx + r * (.36 + k * .06), hy + r * 2.3), (cx + r * (.37 + k * .06), hy + r * 2.45)], 3, 3, sh, taper=(0, 0))

def person(p, who, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, bottom=6.5, arms=(), w=None, lean=0.0, head=True, shrug=0.0,
           hunch=0.0, face=None, prop=None, before_torso=None, scarf=None, hat=True, outfit=None):
    """any cast member but the hero, chest-up: who in OUTFIT (fishmonger, assistant1, assistant2, roller, sigher, scroller, tinkerer,
    planner, maker, newcomer, mum, shopper1, shopper2). Same arms / face / prop hooks as hero(). scarf: a colour to wind a scarf up to
    the chin (the roller always has hers). Returns anchors (shoulders, bm, crown, nose, chin, mouth, ears)."""
    o = dict(OUTFIT[who]); o.update(outfit or {})
    top = o["top"]; tsh = _sh(top)
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    w = w or o.get("w", 1.0)
    anchors = _anchors(hx, hy, r * w, yaw, shrug); anchors = {k: (hx + (v[0] - hx), v[1]) for k, v in anchors.items()}
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim, col=top, shade=tsh,
               hold=ar.get("hold"), hand_under=ar.get("hand_under"), dark=ar.get("dark", 0.0), roll=ar.get("roll", o.get("roll")),
               rib=o["kind"] in ("jumper", "cardigan", "jacket"))
    style = o.get("hair")
    if before_torso: before_torso(p)
    if style in ("long", "bob", "pony") and head: hair_back(p, hx, hy, r, yaw, pitch, style, o["hair_col"], L, rd, rim, ink * .8)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if o.get("hood") and cb > -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim, col=top, shade=tsh)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, top, tsh, ink, bottom, w, lean, rim, shrug=shrug, hunch=hunch)
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.3)
    garment(p, bm, o["kind"], o, hx, hy, r, yaw, L, rd, ink, rim, bottom, shrug)
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.6), (hx - r * .2, hy + r * 5.0)]], w=r * .2, dark="#000000", lit="#ffffff", a=.25, blur=r * .06,
          light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), _sh(top, .7), n=8, r=(r * .3, r * .8), a=.12, seed=len(who))
    if o.get("hood") and cb <= -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim, col=top, shade=tsh)
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    if prop: prop(p)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        hc = o["hair_col"]
        if style == "bun": hair_back(p, hx, hy, r, yaw, pitch, "bun", hc, L, rd, rim, ink * .8)
        pa = head_pt(hx, hy, r, -1.05, .05, .44, yaw, pitch); pb = head_pt(hx, hy, r, -.98, .46, -.62, yaw, pitch)
        tool_front = head_pt(hx, hy, r, -1.08, .24, 0, yaw, pitch)[2] > -.18
        def tool():
            if o.get("pencil"): pencil_2d(p, pa[:2], pb[:2], r * .12, L, rd, ink=ink * .5, rim=rim)
            if o.get("marker"): marker_2d(p, pa[:2], pb[:2], r * .16, L, rd, ink=ink * .5, rim=rim)
        if not tool_front: tool()
        ball_head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
        hatk = o.get("hat") if hat else None
        if style and hatk != "beanie": hair_front(p, hx, hy, r, yaw, pitch, style, hc, L, rd, rim, ink, seed=len(who))
        elif style: hair_front(p, hx, hy, r, yaw, pitch, "crop", hc, L, rd, rim, ink, seed=len(who))
        if o.get("beard"): short_beard(p, hx, hy, r, yaw, pitch, o["beard"], L, rim=rim, rim_dir=rd, ink=ink * .7, top=-44, moustache=True)
        if hatk == "beanie": beanie(p, hx, hy, r, yaw, pitch, o["hat_col"], L, rim=rim, rim_dir=rd, ink=ink * .9, cuff_lo=24, cuff_hi=42)
        if hatk == "paper":   # a white peaked cap (a peakless paper cap read as a skullcap: never that)
            flat_cap(p, hx, hy, r, yaw, pitch, PAL["fishmonger_cap"], L, rim=rim, rim_dir=rd, ink=ink * .9)
        if o.get("goggles"): goggles(p, hx, hy, r, yaw, pitch, L, rd, rim=rim, ink=ink * .8)
        if tool_front: tool()
        draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
        if o.get("glasses"): glasses(p, hx, hy, r, yaw, pitch, o["glasses"], L, low=o.get("glasses_low", 0.0))
        sc = scarf or o.get("scarf")
        if sc: scarf_roll(p, hx, hy, r, yaw, L, rd, sc, ink, rim)
        if face: face(p)
        out.update(crown=head_pt(hx, hy, r, 0, 1, 0, yaw, pitch)[:2], nose=on_ball(hx, hy, r, 0, -16, yaw, pitch)[:2],
                   chin=on_ball(hx, hy, r, 0, -62, yaw, pitch)[:2], mouth=on_ball(hx, hy, r, 0, -32, yaw, pitch)[:2],
                   ear_r=on_ball(hx, hy, r, -96, -6, yaw, pitch)[:2], ear_l=on_ball(hx, hy, r, 96, -6, yaw, pitch)[:2])
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out

def fishmonger(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw): return person(p, "fishmonger", hx, hy, r, yaw, pitch, spec, L, rd, **kw)
def assistant(p, hx, hy, r, yaw, pitch, spec, L, rd, which=1, **kw): return person(p, "assistant%d" % which, hx, hy, r, yaw, pitch, spec, L, rd, **kw)
def complainer(p, hx, hy, r, yaw, pitch, spec, L, rd, which="roller", **kw): return person(p, which, hx, hy, r, yaw, pitch, spec, L, rd, **kw)
def builder(p, hx, hy, r, yaw, pitch, spec, L, rd, which="tinkerer", **kw): return person(p, which, hx, hy, r, yaw, pitch, spec, L, rd, **kw)
def newcomer(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw): return person(p, "newcomer", hx, hy, r, yaw, pitch, spec, L, rd, **kw)
def mum(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw): return person(p, "mum", hx, hy, r, yaw, pitch, spec, L, rd, **kw)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits) - for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)

def pinch_hand(p, nose, r, L, rd, ink=12, side=1, rim=RIM):
    """the ball hand pinching the nose (draw as face=lambda p: pinch_hand(p, a['nose'] ...) - after the face): the ball over the nose point,
    a small knuckle bump, two pressure ticks"""
    x, y = nose
    hr = r * .3
    ball = ellipse(x + side * hr * .25, y + hr * .1, hr, hr * .95)
    form(p, ball, SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    p.stroke([(x - side * hr * .6, y - hr * .2), (x - side * hr * .2, y + hr * .3)], ink * .45, 1, INK_W, alpha=.8, taper=(0, .6))
    for k in (-1, 1):
        p.stroke([(x - side * hr * 1.25, y + k * hr * .35), (x - side * hr * 1.55, y + k * hr * .55)], ink * .4, ink * .3, INK_W, alpha=.8)


# ====================================================================== THE WORKSHOP (one 3D layout, ray-cast per pixel; B and C render it read-only)
# world: metres. x across (the pegboard wall x=0, the whiteboard wall x=WX), y up, z along the bench (the door wall z=0 at the near end,
# the window wall z=WZ at the far end). NOTE (crow lesson): Cam maps world +x to screen LEFT when looking +z - so from the near end
# (WS_BENCH_LOW) the pegboard is on screen RIGHT and the whiteboard on screen LEFT.
WX, WY, WZ = 6.0, 3.2, 5.6
WS_WIN = (1.6, 4.4, 1.05, 2.55)            # the dusk window on the far wall z=WZ: x0, x1, y0, y1
WS_DOOR_R = (4.3, 5.25, 0.0, 2.15)         # the street door on the near wall z=0: x0, x1, y0, y1
WS_BOARD = (1.3, 3.9, 1.0, 2.25)           # the whiteboard on the x=WX wall: z0, z1, y0, y1
WS_PEG = (1.2, 4.6, 1.05, 2.3)             # the pegboard on the x=0 wall: z0, z1, y0, y1
WS_BENCH = (2.1, 3.7, 1.1, 4.3, .92)       # the island bench: x0, x1, z0, z1, top y
WS_LAMPS = ((2.9, 2.25, 2.0), (2.9, 2.25, 3.5))
WS_HERO = (2.9, 0.0, .55)                  # where the hero stands/sits at the near end of the bench (feet)
WS_SEATS = dict(tinkerer=(1.75, 0.0, 2.3), planner=(4.05, 0.0, 2.0), maker=(4.0, 0.0, 3.4), newcomer=(2.35, 0.0, .55))
WS_TOD = {
    # amb: ambient; win: window light (colour, strength); lamp: pendant lamps strength; sun: direction of travel (through the window) or None
    "afternoon": dict(amb=(.58, .5, .46), win=((1.0, .82, .56), 1.25), lamp=.35, sun=(.18, -.42, -1.0), sky=("#ffd8a0", "#9ab8d0"), out_amb=(1.0, .9, .8)),
    "later":     dict(amb=(.5, .42, .4), win=((1.0, .72, .44), 1.15), lamp=.6, sun=(.3, -.3, -1.0), sky=("#ffb878", "#8aa0c0"), out_amb=(.9, .76, .66)),
    "lamp":      dict(amb=(.4, .33, .34), win=((.9, .62, .5), .6), lamp=1.5, sun=None, sky=("#f09a70", "#6a6a9a"), out_amb=(.66, .55, .58)),
    "dusk":      dict(amb=(.36, .3, .36), win=((1.0, .56, .42), .75), lamp=1.3, sun=None, sky=("#f08a5a", "#4a4a84"), out_amb=(.6, .46, .52)),
}

class WSCam(Cam):
    """a workshop camera; .name, and .light(world dir) as Cam"""
    def __init__(self, name, eye, target, f, up=(0, 1, 0), cx=540.0, cy=960.0, roll=0.0):
        Cam.__init__(self, eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll); self.name = name

WS_CAM_DEFS = {
    # bench level at the near end, looking down the bench toward the dusk window (16, 18, 31): the hero big at the near end
    "WS_BENCH_LOW": dict(eye=(2.75, 1.08, -.05), target=(2.95, 1.05, 4.6), f=980),
    # high over the bench from the hero's side, looking down at the open notebook / the work (17, 21, 28)
    "WS_BENCH_HIGH": dict(eye=(2.55, 2.55, 1.0), target=(2.9, .92, 2.35), f=1150, hide=("lampshade", "cord", "bulb")),
    # low at the whiteboard: from beside the bench, looking up at the board on the x=WX wall (22)
    "WS_BOARD_LOW": dict(eye=(3.55, .85, .9), target=(WX, 1.75, 2.75), f=900),
    # straight down over the bench (23, 26); up vector = toward the window, so the window end is at the TOP of the frame
    "WS_TOP": dict(eye=(2.9, 3.05, 2.6), target=(2.9, .9, 2.6001), f=760, up=(0, 0, 1), hide=("lampshade", "cord", "bulb")),
    # from inside, looking at the open street door on the near wall (B's shot 30 looks OUT through it)
    "WS_DOOR": dict(eye=(3.3, 1.45, 2.7), target=(4.8, 1.15, 0.0), f=1000),
}

def _hash(i):
    i = np.asarray(i, np.int64)
    return (((i * 73856093) ^ (i * 19349663 >> 3)) % 1000).astype(np.float32) / 1000.0

class Workshop:
    """THE builders' workshop. Workshop().cam(name) -> WSCam for WORKSHOP_CAMS (WS_BENCH_LOW, WS_BENCH_HIGH, WS_BOARD_LOW, WS_TOP, WS_DOOR);
    Workshop().cam_at(eye, target, f) for your own. render(cam, tod='afternoon'|'later'|'lamp'|'dusk', extra=[], door_open=1.0,
    board='lines'|'circled', clean=False, scale=1) -> dict(img float RGB (ink applied), id, depth, P, N, outside (mask: the window and the
    open door, where a street painter can replace the picture), objs). Lamp positions WS_LAMPS (light-pass glows: cam.pt(WS_LAMPS[i])).
    Figures are painted by the shot (WS_HERO / WS_SEATS are where people belong; project with cam.pt and size with cam.rad).
    board='circled' adds the big circle round the hero's box (22 on). clean=True: the bench tidied for the 'others gone home' shot.
    hide=(id prefixes) leaves objects out (WS_TOP and WS_BENCH_HIGH hide the lamps by default: hide=() shows them).
    Palette: PAL['ws_*'] (brown brick, warm wood, kraft pegboard, cream board, the amber lamp, the dusk window)."""
    def __init__(self, clean=False):
        self.obj = []
        add = self.box
        x0, x1, z0, z1, ty = WS_BENCH
        add((x0, ty - .07, z0), (x1, ty, z1), PAL["ws_wood"], "benchtop", tex="wood")
        for (xa, za) in ((x0 + .06, z0 + .06), (x1 - .14, z0 + .06), (x0 + .06, z1 - .14), (x1 - .14, z1 - .14)):
            add((xa, 0, za), (xa + .08, ty - .07, za + .08), "#7a5234", "benchleg")
        add((x0 + .1, .25, z0 + .1), (x1 - .1, .29, z1 - .1), "#8a6040", "benchshelf", tex="wood")
        for k, (bx, bz) in enumerate(((x0 + .2, z0 + .4), (x0 + .7, z0 + .3), (x1 - .5, z1 - .6))):
            add((bx, .29, bz), (bx + .35, .52, bz + .3), "#b08a58", "shelfbox%d" % k, tex="kraft")
        # on the bench: the cardboard prototype, the small wheeled robot, a toolbox, a mug, a lamp-lit clutter of parts
        if not clean:
            add((2.35, ty, 2.55), (2.85, ty + .26, 2.95), "#c49a62", "proto", tex="kraft")
            add((2.45, ty + .26, 2.62), (2.75, ty + .38, 2.85), "#b8905a", "proto2", tex="kraft")
            add((3.05, ty + .05, 3.15), (3.35, ty + .2, 3.45), "#5a8aa8", "robot")
            for (wx, wz) in ((3.03, 3.2), (3.37, 3.2), (3.03, 3.4), (3.37, 3.4)):
                self.ell((wx, ty + .05, wz), (.025, .05, .05), "#2a2a30", "wheel")
            self.ell((3.2, ty + .26, 3.3), (.06, .06, .06), "#d8d0c0", "robothead")
            add((3.25, ty, 1.75), (3.6, ty + .18, 2.0), "#b84a3a", "toolbox")
            add((2.2, ty, 3.6), (2.4, ty + .03, 3.9), "#d8c8a0", "papers")
        self.ell((3.45, ty + .06, 2.9), (.05, .06, .05), "#e8e2d4", "mug")
        # pendant lamps (shade ellipsoids + cords)
        for i, (lx, ly, lz) in enumerate(WS_LAMPS):
            self.ell((lx, ly + .06, lz), (.2, .12, .2), "#3a4a46", "lampshade%d" % i)
            add((lx - .008, ly + .16, lz - .008), (lx + .008, WY, lz + .008), "#1a1a1a", "cord%d" % i)
            self.ell((lx, ly - .02, lz), (.07, .05, .07), "#fff0c8", "bulb%d" % i)
        # the whiteboard on the x=WX wall (frame + board)
        z0b, z1b, y0b, y1b = WS_BOARD
        add((WX - .05, y0b - .04, z0b - .04), (WX, y1b + .04, z1b + .04), "#9a9aa0", "boardframe")
        add((WX - .06, y0b, z0b), (WX - .05, y1b, z1b), PAL["ws_board"], "board")
        add((WX - .16, y0b - .08, z0b), (WX - .05, y0b - .04, z1b), "#9a9aa0", "boardtray")
        # the pegboard on the x=0 wall
        z0p, z1p, y0p, y1p = WS_PEG
        add((0, y0p, z0p), (.03, y1p, z1p), PAL["ws_peg"], "peg", tex="peg")
        rng = np.random.default_rng(4)
        for k in range(14):   # tools hanging: thin boxes in tool colours
            tz = z0p + .2 + k * (z1p - z0p - .4) / 13; tl = rng.uniform(.18, .4); ty0 = rng.uniform(y0p + .25, y1p - .45)
            col = ("#c83a2a", "#3a3a40", "#d8a020", "#5a7a9a", "#8a5a3a")[k % 5]
            add((.03, ty0, tz - .025), (.07, ty0 + tl, tz + .025), col, "tool%d" % k)
        # shelves with boxes and jars on the far wall either side of the window
        for (sx0, sx1) in ((.15, 1.45), (4.55, 5.85)):
            for sy in (1.0, 1.55, 2.1):
                add((sx0, sy, WZ - .38), (sx1, sy + .04, WZ), "#8a6040", "shelf", tex="wood")
                x = sx0 + .05
                while x < sx1 - .2:
                    wd = rng.uniform(.12, .3); hh = rng.uniform(.12, .38)
                    col = ("#b08a58", "#c8a06a", "#5a7a6a", "#a85a4a", "#d8c8a8", "#4a5a7a")[int(rng.integers(0, 6))]
                    add((x, sy + .04, WZ - .33), (x + wd, sy + .04 + hh, WZ - .05), col, "shelfitem", tex="kraft" if col in ("#b08a58", "#c8a06a") else None)
                    x += wd + rng.uniform(.02, .08)
        # window frame + sill + mullions
        x0w, x1w, y0w, y1w = WS_WIN
        for a_, b_ in (((x0w - .08, y0w - .08, WZ - .06), (x1w + .08, y0w, WZ)), ((x0w - .08, y1w, WZ - .06), (x1w + .08, y1w + .08, WZ)),
                       ((x0w - .08, y0w, WZ - .06), (x0w, y1w, WZ)), ((x1w, y0w, WZ - .06), (x1w + .08, y1w, WZ))):
            add(a_, b_, "#5a3e2a", "winframe")
        for k in (1, 2):
            xm = x0w + (x1w - x0w) * k / 3; add((xm - .03, y0w, WZ - .04), (xm + .03, y1w, WZ), "#5a3e2a", "winframe")
        add((x0w, (y0w + y1w) / 2 - .025, WZ - .04), (x1w, (y0w + y1w) / 2 + .025, WZ), "#5a3e2a", "winframe")
        add((x0w - .15, y0w - .1, WZ - .25), (x1w + .15, y0w - .04, WZ), "#8a6040", "sill", tex="wood")
        self.ell((x0w + .4, y0w + .02, WZ - .14), (.1, .12, .1), "#5a8a4a", "plant")
        # the door (open inward on the near wall), its frame
        dx0, dx1, dy0, dy1 = WS_DOOR_R
        for a_, b_ in (((dx0 - .07, 0, 0), (dx0, dy1 + .07, .05)), ((dx1, 0, 0), (dx1 + .07, dy1 + .07, .05)), ((dx0 - .07, dy1, 0), (dx1 + .07, dy1 + .07, .05))):
            add(a_, b_, "#5a3e2a", "doorframe")
        # stools
        for (sx, sz) in ((1.75, 2.3), (4.05, 2.0), (4.0, 3.4)):      # the near-end seats are painted by the shot (the hero's, the newcomer's)
            self.ell((sx, .62, sz), (.2, .04, .2), "#6a4a34", "stool")
            add((sx - .02, 0, sz - .02), (sx + .02, .6, sz + .02), "#3a3a40", "stoolleg")
        self.clean = clean

    def box(self, a, b, col, oid, tex=None):
        self.obj.append(dict(kind="box", a=np.array(a, np.float32), b=np.array(b, np.float32), col=D.C(col), id=oid, tex=tex))
    def ell(self, c, r, col, oid, tex=None):
        self.obj.append(dict(kind="ell", c=np.array(c, np.float32), r=np.array(r, np.float32), col=D.C(col), id=oid, tex=tex))

    def cam(self, name, **kw):
        d = dict(WS_CAM_DEFS[name]); d.update(kw)
        c = WSCam(name, d["eye"], d["target"], d["f"], up=d.get("up", (0, 1, 0)), cx=d.get("cx", 540.0), cy=d.get("cy", 960.0), roll=d.get("roll", 0.0))
        c.hide = tuple(d.get("hide", ())); return c
    def cam_at(self, eye, target, f=1000, **kw):
        return WSCam("custom", eye, target, f, **kw)

    rays = staticmethod(lambda cam, scale=1: _ws_rays(cam, scale))

    def _rect(self, o, cam, sh, scale):
        if o["kind"] == "box":
            A, B = o["a"], o["b"]; cs = [(x, y, z) for x in (A[0], B[0]) for y in (A[1], B[1]) for z in (A[2], B[2])]
        else:
            c, r = o["c"], o["r"]; cs = [(c[0] + sx * r[0], c[1] + sy * r[1], c[2] + sz * r[2]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        pts = []
        for q in cs:
            if cam.depth(q) < .05: return (0, 0, sh[1], sh[0])
            pts.append(cam.pt(q))
        xs = [p[0] / scale for p in pts]; ys = [p[1] / scale for p in pts]
        x0, x1 = int(max(0, min(xs) - 3)), int(min(sh[1], max(xs) + 4)); y0, y1 = int(max(0, min(ys) - 3)), int(min(sh[0], max(ys) + 4))
        if x0 >= x1 or y0 >= y1: return None
        return (x0, y0, x1, y1)

    def trace(self, O, d, extra=(), cam=None, scale=1):
        sh = d.shape[:2]
        tbest = np.full(sh, np.inf, np.float32); idb = np.full(sh, -1, np.int32); Nb = np.zeros(sh + (3,), np.float32)
        objs = self.obj + list(extra)
        for i, o in enumerate(objs):
            R_ = self._rect(o, cam, sh, scale) if cam is not None else (0, 0, sh[1], sh[0])
            if R_ is None: continue
            x0, y0, x1, y1 = R_
            dd = d[y0:y1, x0:x1]; tb = tbest[y0:y1, x0:x1]
            if o["kind"] == "box":
                inv = 1.0 / np.where(np.abs(dd) < 1e-7, 1e-7, dd)
                t1 = (o["a"] - O) * inv; t2 = (o["b"] - O) * inv
                tmin = np.minimum(t1, t2); tmax = np.maximum(t1, t2)
                tn = tmin.max(axis=2); tf = tmax.min(axis=2)
                hit = (tf >= np.maximum(tn, 1e-4)) & (tn > 1e-4) & (tn < tb)
                if not hit.any(): continue
                ax = tmin.argmax(axis=2)
                n = np.zeros(hit.shape + (3,), np.float32)
                for k in range(3): n[..., k] = np.where(hit & (ax == k), -np.sign(dd[..., k]), 0)
                tt = tn
            else:
                c, r = o["c"], o["r"]
                Oc = (O - c) / r; dc = dd / r
                A = (dc * dc).sum(2); B = 2 * (Oc[None, None, :] * dc).sum(2); Cc = (Oc * Oc).sum() - 1
                disc = B * B - 4 * A * Cc; ok = disc > 0
                tt = np.where(ok, (-B - np.sqrt(np.maximum(disc, 0))) / (2 * A), np.inf)
                hit = ok & (tt > 1e-4) & (tt < tb)
                if not hit.any(): continue
                Pp = O + dd * np.where(hit, tt, 0)[..., None]
                n = (Pp - c) / (r * r); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9
            tbest[y0:y1, x0:x1] = np.where(hit, tt, tb)
            idb[y0:y1, x0:x1] = np.where(hit, i, idb[y0:y1, x0:x1])
            Nb[y0:y1, x0:x1] = np.where(hit[..., None], n, Nb[y0:y1, x0:x1])
        return tbest, idb, Nb, objs

    def render(self, cam, tod="afternoon", extra=(), scale=1, board="lines", door_open=1.0, lamp=None, sun_k=1.0, hide=None):
        T = WS_TOD[tod]; self._board = board
        hide = tuple(getattr(cam, "hide", ())) if hide is None else tuple(hide)
        saved = self.obj
        if hide: self.obj = [o for o in self.obj if not str(o["id"]).startswith(hide)]
        try: return self._render(cam, T, extra, scale, board, door_open, lamp, sun_k)
        finally: self.obj = saved

    def _render(self, cam, T, extra, scale, board, door_open, lamp, sun_k):
        d = _ws_rays(cam, scale); O = np.array(cam.e, np.float32); sh = d.shape[:2]
        inv = 1.0 / np.where(np.abs(d) < 1e-7, 1e-7, d)
        t1 = (np.array([0, 0, 0], np.float32) - O) * inv; t2 = (np.array([WX, WY, WZ], np.float32) - O) * inv
        tmax = np.maximum(t1, t2); tf = tmax.min(axis=2); ax = tmax.argmin(axis=2)
        wall_t = tf; P_w = O + d * tf[..., None]
        # ids: 100 floor, 101 ceiling, 102 peg wall x=0, 103 board wall x=WX, 104 door wall z=0, 105 window wall z=WZ
        wid = np.where(ax == 1, np.where(d[..., 1] < 0, 100, 101), np.where(ax == 0, np.where(d[..., 0] < 0, 102, 103), np.where(d[..., 2] < 0, 104, 105))).astype(np.int32)
        wall_N = np.zeros(sh + (3,), np.float32)
        for idv, n in ((100, (0, 1, 0)), (101, (0, -1, 0)), (102, (1, 0, 0)), (103, (-1, 0, 0)), (104, (0, 0, 1)), (105, (0, 0, -1))):
            wall_N[wid == idv] = n
        x0, x1, y0, y1 = WS_WIN
        hole = (wid == 105) & (P_w[..., 0] > x0) & (P_w[..., 0] < x1) & (P_w[..., 1] > y0) & (P_w[..., 1] < y1)
        dx0, dx1, dy0, dy1 = WS_DOOR_R
        dhole = (wid == 104) & (P_w[..., 0] > dx0) & (P_w[..., 0] < dx1 - (dx1 - dx0) * (1 - door_open)) & (P_w[..., 1] < dy1)
        holes = hole | dhole
        outside_rgb = self._outside(O, d, T)
        tb, ib, Nb, objs = self.trace(O, d, extra, cam=cam, scale=scale)
        base_t = np.where(holes, np.inf, wall_t)
        use_obj = tb < base_t
        t_all = np.where(use_obj, tb, np.where(holes, 60.0, wall_t))
        P = O + d * np.minimum(t_all, 1e5)[..., None]
        N = np.where(use_obj[..., None], Nb, wall_N)
        ids = np.where(use_obj, ib, np.where(holes, 1200, wid))
        alb = np.where((~use_obj & ~holes)[..., None], self._wall_albedo(P, wid, board, door_open), 0).astype(np.float32)
        for i, o in enumerate(objs):
            sel = use_obj & (ib == i)
            if sel.any(): alb[sel] = self._obj_albedo(o, P[sel], N[sel])
        lit = self._light(P, N, T, lamp, sun_k)
        rgb = alb * lit
        # the lamp bulbs and shades glow (unlit by the room light)
        for i, o in enumerate(objs):
            if str(o["id"]).startswith("bulb"):
                sel = use_obj & (ib == i)
                k = (T["lamp"] if lamp is None else lamp)
                rgb[sel] = np.array([1.0, .9, .66], np.float32) * min(1.0, .45 + .4 * k)
        gl = holes & ~use_obj
        rgb = np.where(gl[..., None], outside_rgb, rgb)
        rgb = np.where((hole & ~use_obj)[..., None], rgb * .9 + np.array(D.C(T["sky"][1]), np.float32) * .06, rgb)
        idm = ids.astype(np.float32); e = np.zeros(sh, np.float32)
        for dy_, dx_ in ((0, 1), (1, 0)):
            a2 = np.roll(np.roll(idm, -dy_, 0), -dx_, 1); n2 = np.roll(np.roll(N, -dy_, 0), -dx_, 1)
            crease = (N * n2).sum(2) < .7
            jump = np.abs(np.roll(np.roll(t_all, -dy_, 0), -dx_, 1) - t_all) > .08 * np.minimum(t_all, 50)
            e = np.maximum(e, ((idm != a2) | crease | jump).astype(np.float32))
        e[-1, :] = 0; e[:, -1] = 0
        if scale > 1:
            rgb = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_LINEAR); e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LINEAR)
            t_all = cv2.resize(t_all, (W, H), interpolation=cv2.INTER_NEAREST); ids = cv2.resize(ids.astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.int32)
            P = cv2.resize(P, (W, H), interpolation=cv2.INTER_NEAREST); N = cv2.resize(N, (W, H), interpolation=cv2.INTER_NEAREST)
            gl = cv2.resize(gl.astype(np.float32), (W, H)) > .5
        wpx = np.clip(4.2 / np.maximum(np.minimum(t_all, 30), .5) ** .5, 1.2, 3.6)
        ed = cv2.GaussianBlur(cv2.dilate(e, np.ones((2, 2), np.uint8)), (0, 0), .7) * np.clip(wpx / 2.4, .5, 1.2)
        ink = np.clip(ed, 0, 1)[..., None]
        ink_col = rgb * .28 + np.array([.06, .04, .06], np.float32)
        rgb = rgb * (1 - ink * .85) + ink_col * ink * .85
        return dict(img=np.clip(rgb, 0, 1).astype(np.float32), id=ids, depth=t_all, P=P, N=N, objs=objs, outside=gl.astype(np.float32))

    def _wall_albedo(self, P, wid, board, door_open):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        out = np.zeros(P.shape, np.float32)
        # floor: warm concrete with soft blotches, board seams of an old plank floor near the walls, sawdust specks
        blot = .9 + .06 * np.sin(x * 2.1 + z * 1.3) + .04 * np.sin(x * 5.3 - z * 4.1)
        bi = np.floor(z / .18).astype(np.int64); off = _hash(bi) * 1.4
        bj = np.floor((x + off) / 1.3).astype(np.int64)
        v = .84 + .16 * _hash(bi * 31 + bj * 7)
        floor = np.array(D.C("#9a7250"), np.float32) * (v * blot)[..., None]
        seam = (np.abs(z / .18 - np.round(z / .18)) < .05) | (np.abs((x + off) / 1.3 - np.round((x + off) / 1.3)) < .006)
        floor = np.where(seam[..., None], floor * .6, floor)
        dust = (_hash(np.floor(x * 60).astype(np.int64) * 7919 + np.floor(z * 60).astype(np.int64)) > .985)
        floor = np.where(dust[..., None], np.array(D.C("#e8c898"), np.float32), floor)
        # walls: warm brown brick
        def brick(u, yy, base):
            row = np.floor(yy / .085).astype(np.int64); o_ = (row % 2) * .12
            ci = np.floor((u + o_) / .24).astype(np.int64)
            vv = .8 + .2 * _hash(row * 131 + ci * 17)
            b = np.array(D.C(base), np.float32) * vv[..., None]
            mort = (np.abs(yy / .085 - np.round(yy / .085)) < .1) | (np.abs((u + o_) / .24 - np.round((u + o_) / .24)) < .04)
            return np.where(mort[..., None], np.array(D.C("#c8a888"), np.float32) * .9, b)
        wall_peg = brick(z, y, PAL["ws_wall"]); wall_board = brick(z, y, "#9a6a48"); wall_nz = brick(x, y, PAL["ws_wall"])
        ceil = np.array(D.C("#5a4638"), np.float32) * (.9 + .1 * (np.abs(x % 1.2 - .6) > .05))[..., None]
        out = np.where((wid == 100)[..., None], floor, out)
        out = np.where((wid == 101)[..., None], ceil, out)
        out = np.where((wid == 102)[..., None], wall_peg, out)
        out = np.where((wid == 103)[..., None], wall_board, out)
        out = np.where(((wid == 104) | (wid == 105))[..., None], wall_nz, out)
        # the board's content: lines only (boxes, arrows, wavy 'words'), the big circle from shot 22 on
        z0b, z1b, y0b, y1b = WS_BOARD
        onb = (wid == 103) & (z > z0b) & (z < z1b) & (y > y0b) & (y < y1b)
        return out

    def _obj_albedo(self, o, P, N):
        col = np.array(o["col"], np.float32); n = P.shape[0]
        out = np.broadcast_to(col, (n, 3)).copy()
        tex = o.get("tex"); oid = o["id"]
        if tex == "wood":
            bz = np.floor(P[:, 0] / .2).astype(np.int64)
            g = .93 + .07 * np.sin(P[:, 0] * 160 + 2.0 * np.sin(P[:, 2] * 2.3 + bz * 1.7)) + .03 * np.sin(P[:, 0] * 31 + bz)
            g = g * (.88 + .12 * _hash(bz * 13 + 5))
            seam = (np.abs(P[:, 0] / .2 - np.round(P[:, 0] / .2)) < .03) & (N[:, 1] > .5)
            out *= np.where(seam, .62, g)[:, None]
            if oid == "benchtop":   # old marks on the top: rings, scorch dots, pencil lines
                ring = np.abs(np.hypot(P[:, 0] - 3.3, P[:, 2] - 1.5) - .06) < .006
                scorch = _hash(np.floor(P[:, 0] * 40).astype(np.int64) * 977 + np.floor(P[:, 2] * 40).astype(np.int64)) > .992
                out = np.where((ring | scorch)[:, None], out * .55, out)
        elif tex == "kraft":
            g = .9 + .1 * np.sin(P[:, 0] * 90 + P[:, 1] * 70 + P[:, 2] * 50)
            out *= g[:, None]
            tape = (np.abs(P[:, 1] - (o["b"][1] + o["a"][1]) / 2) < .015) if o["kind"] == "box" else np.zeros(n, bool)
            out = np.where(tape[:, None], np.array(D.C("#d8c8a0"), np.float32), out)
        elif tex == "peg":
            hz = (np.abs((P[:, 2] * 25) % 1 - .5) < .14) & (np.abs((P[:, 1] * 25) % 1 - .5) < .14)
            out = np.where(hz[:, None], out * .45, out * (.95 + .05 * np.sin(P[:, 2] * 7)[:, None]))
        if oid == "board":
            z, y = P[:, 2], P[:, 1]
            z0b, z1b, y0b, y1b = WS_BOARD
            u = (z - z0b) / (z1b - z0b); v = (y - y0b) / (y1b - y0b)
            ink = np.zeros(n, bool)
            for (bu, bv, bw, bh) in ((.08, .62, .22, .22), (.42, .62, .2, .22), (.72, .62, .2, .22), (.42, .16, .22, .22)):
                inb = (u > bu) & (u < bu + bw) & (v > bv) & (v < bv + bh)
                edge = inb & ((u < bu + .008) | (u > bu + bw - .008) | (v < bv + .015) | (v > bv + bh - .015))
                ink |= edge
                wav = inb & (np.abs(v - (bv + bh * .5) - .02 * np.sin(u * 160)) < .01) & (u > bu + .03) & (u < bu + bw - .03)
                ink |= wav
            for (a_, b_) in (((.19, .62), (.5, .38)), ((.52, .62), (.53, .38)), ((.82, .62), (.58, .38))):
                t = np.clip(((u - a_[0]) * (b_[0] - a_[0]) + (v - a_[1]) * (b_[1] - a_[1])) / ((b_[0] - a_[0]) ** 2 + (b_[1] - a_[1]) ** 2), 0, 1)
                dd = np.hypot(u - (a_[0] + t * (b_[0] - a_[0])), (v - (a_[1] + t * (b_[1] - a_[1]))) * .55)
                ink |= dd < .006
            out = np.where(ink[:, None], np.array(D.C("#2a3a7a"), np.float32), out * (.94 + .06 * (1 - v)[:, None]))
            if getattr(self, "_board", "lines") == "circled":
                dd = np.abs(np.hypot((u - .53) / .2, (v - .27) / .2) - 1)
                out = np.where((dd < .035)[:, None], np.array(D.C("#c83a2a"), np.float32), out)
        return out

    def _outside(self, O, d, T):
        """the street seen through the window / door: sky gradient + the facade across (warm windows); B paints the real street for 30"""
        sky0, sky1 = np.array(D.C(T["sky"][0]), np.float32), np.array(D.C(T["sky"][1]), np.float32)
        t = np.clip(d[..., 1] * 1.6 + .25, 0, 1)[..., None]
        sky = sky0 * (1 - t) + sky1 * t
        amb = np.array(T["out_amb"], np.float32)
        out = sky.copy()
        for zf, sign in ((WZ + 7.0, 1), (-7.0, -1)):
            tz = (zf - O[2]) / np.where(np.abs(d[..., 2]) < 1e-6, 1e-6, d[..., 2])
            Pz = O + d * tz[..., None]
            fac = (tz > 0) & (Pz[..., 1] < 7.0)
            x, y = Pz[..., 0], Pz[..., 1]
            row = np.floor(y / .09).astype(np.int64); col_i = np.floor((x + (row % 2) * .12) / .25).astype(np.int64)
            base = np.array(D.C("#7a6a7a" if sign > 0 else "#6a7a8a"), np.float32) * (.86 + .14 * _hash(row * 131 + col_i * 17))[..., None]
            wx = (x % 2.6); wy = (y % 3.0)
            win = (wx > .5) & (wx < 1.9) & (wy > 1.0) & (wy < 2.4)
            glow = np.array(D.C("#ffc070"), np.float32) * (.75 + .25 * _hash(np.floor(x / 2.6).astype(np.int64) * 7 + np.floor(y / 3).astype(np.int64)))[..., None]
            f = np.where(win[..., None], glow, base * amb)
            gnd = (y < 0)
            f = np.where(gnd[..., None], np.array(D.C("#4a4650"), np.float32) * amb, f)
            out = np.where(fac[..., None], f, out)
        return out

    def _light(self, P, N, T, lamp, sun_k):
        amb = np.array(T["amb"], np.float32)
        lit = amb * (.8 + .2 * np.clip(P[..., 1:2] / WY, 0, 1)) * (.9 + .1 * N[..., 1:2])
        def point(pos, col, k, rad=1.6):
            v = np.array(pos, np.float32) - P; dist = np.linalg.norm(v, axis=2, keepdims=True) + 1e-6
            ndl = np.clip(((N * v).sum(2, keepdims=True) / dist) * .8 + .2, 0, 1)
            return np.array(col, np.float32) * k * ndl / (1 + (dist / rad) ** 2)
        wc, wk = T["win"]
        x0, x1, y0, y1 = WS_WIN
        for px in (x0 + .4, (x0 + x1) / 2, x1 - .4):
            lit = lit + point((px, (y0 + y1) / 2, WZ - .2), wc, wk * .5, rad=2.4)
        lk = T["lamp"] if lamp is None else lamp
        if lk:
            for (lx, ly, lz) in WS_LAMPS:
                # the shade throws the light DOWN: a cone toward the bench
                v = np.array((lx, ly, lz), np.float32) - P
                cone = np.clip((v[..., 1] / (np.linalg.norm(v, axis=2) + 1e-6) - .35) / .4, 0, 1)[..., None]
                lit = lit + point((lx, ly - .05, lz), (1.0, .7, .4), lk * .9, rad=1.3) * (.25 + .75 * cone)
        if T["sun"] is not None and sun_k:
            s = np.array(T["sun"], np.float32); s /= np.linalg.norm(s)
            tw = (WZ - P[..., 2]) / -s[2]
            Q = P - s * tw[..., None]
            inw = (tw > 0) & (Q[..., 0] > x0) & (Q[..., 0] < x1) & (Q[..., 1] > y0) & (Q[..., 1] < y1)
            mull = np.zeros_like(inw)
            for k in (1, 2): mull |= np.abs(Q[..., 0] - (x0 + (x1 - x0) * k / 3)) < .035
            mull |= np.abs(Q[..., 1] - (y0 + y1) / 2) < .03
            ndl = np.clip(-(N * s).sum(2), 0, 1)
            patch = cv2.GaussianBlur((inw & ~mull).astype(np.float32) * ndl, (0, 0), 2)
            lit = lit + np.array(wc, np.float32) * patch[..., None] * 1.1 * sun_k
        return lit

def _ws_rays(cam, scale=1):
    h, w = H // scale, W // scale
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx = (xx + .5) * scale; yy = (yy + .5) * scale
    d = (cam.fwd[None, None, :] * cam.f + cam.r[None, None, :] * (xx - cam.cx)[..., None] - cam.u[None, None, :] * (yy - cam.cy)[..., None]).astype(np.float32)
    d /= np.linalg.norm(d, axis=2, keepdims=True)
    return d
