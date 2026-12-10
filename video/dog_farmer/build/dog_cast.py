"""dog_cast.py - THE SHARED CAST FILE of dog_farmer. OWNER: Artist A. B and C import it READ-ONLY (import dog_cast as DC) and ask A
for changes (build/requests_to_A.md). Built on agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from
video/fish_market/build/fish_cast.py by the Director on 2026-12-10 (only the Keeper changed: files= extra hash, see below): Cam, form_m,
the ball head and face, hair on the ball, beanie, short beard, flat cap, arms, folds, mottle, knit, fonts (doodle.face, no Windows paths),
Keeper (kept-picture cache), sprite_of, put, grade_params / grade_fixed / finish (one fixed grade per shot), the light pass, clouds,
the source-tag plate, restore(), grade_clamp() (black point <= .05, gamma .45-2.6) and keep_mix() (mix a character's PAINTED colours
back in inside its mask after the warm grade, so the black-and-tan dog, the red-check scarf, the indigo shirt and the teal top never go
brown).

STATUS: CAST_READY = True (Artist A, 2026-12-10): farmer, dog, mother, son, the dinner set, tiffin, Farmyard and RainRoad are usable.
The API is frozen: additions only from here on, every change logged below. FARMYARD_READY / ROAD_READY = True.

CHANGES (newest last; every edit to this file changes its hash, so B and C re-bake their kept pictures):
  Director 2026-12-10  stub: helpers, PAL, the continuity switches (DOG_BODY, DOG_COLLAR, SCARF_STATES, TIFFIN_MAX), the camera and
                       light-state names of the two shared layouts. The cast functions raise NotImplementedError until A delivers.
  A 2026-12-10         CAST v1. draw_face: brows 'none', brow_w, mouth 'purse'; flat_cap peak a little deeper (all heads).
                       PEOPLE: farmer() (+ farmer_head, farmer_brows, farmer_tache, vest_front, scarf_shoulder, napkin, bandage,
                       scarf_bundle (wrap_dog), farmer_legs), mother(), son() (+ low_bun, messy_hair, earbuds_in, phone), torso, sleeve,
                       cloth_form/check_alb (the red-check), HSPEC, ball(). DOG: Dog class + dog() wrapper (dog_cam, poses stand | sit |
                       lie | chin | guard | eat | snap | spin (curve) | side | push; DOG_BODY widths; ears/eyes/pips/mouth/lip/jaw/tail/wag;
                       in_mouth hook for the bite). PROPS: bowl (BOWL_STATES), crate, cloth, basin (lift|lifted, tilt), meat(kind),
                       meat_strip, chop, steak, bone (raw knuckle), bread, plate (his supper), stack, tiffin, steam_puffs. rain_layer,
                       splashes, mesh_screen. LAYOUTS: Farmyard (YCam, CAMS for every YARD_CAMS name, YARD_SUN per YARD_TOD, LAMP,
                       DOOR, STEP, RUN, GATE, KENNEL; render(cam, tod, lamp, gate, door, skip, wet) -> img, occl, pts, L), RainRoad.
  A 2026-12-10 v1.1    requests B1-C5 answered (requests_to_A.md): farmer() also returns head (hx, hy, r), eyes, chest, hands [(x, y, hr)];
                       dog() returns head (x, y, px), eyes; NEW hand() (lone ball hand, sleeve from the edge, bandage); Farmyard.render
                       returns run (the run's own plane, pre-light-pass) and ground_depth; run sides can be skipped by name; EVENING_LOCK
                       re-aimed (lamp ~ (570, 400), step ~ (560, 860)); bone() redrawn as a sawn raw knuckle; ears a little wider.
  A 2026-12-10 v1.2    KEN_IN_LOW refit (lamp over the kneeling farmer, step below); softer yard ground noise; litter only past depth
                       .9 m (straw) / 1.5 m (pebbles), no tufts on the step; wall stones drawn as polygons. No API change.

API TO BUILD (A; names fixed by the shot list, shotlist_full.json + artist_requests.md):
  farmer(p, hx, hy, r, yaw, pitch, spec, L, rd, scarf='torn', arms=[...], **hooks) -> anchors
       faded flat cap (never off), grey moustache, indigo work shirt + brown knitted vest, the RED-AND-WHITE CHECKED SCARF:
       scarf in SCARF_STATES = whole (on the shoulder, 7-10, 13) | wrap_dog (round the dog in his arms, 11-12) | torn (a strip torn off,
       on the shoulder: 14-17, 20-27 and the hook 1-6) | napkin (the torn scarf over his left forearm, 18-19) | bandage (wound round his
       right ball hand: 28, 35, 49-52). Story time only goes whole -> torn -> bandage (memories 29-31 may show the old ones).
  dog(p, x, y, s, yaw, pitch, L, rd, body='fed15', collar='strip', pose=..., ears=..., eyes=..., lip=0..1, tail=...) -> anchors + mask
       black-and-tan, white chest blaze, one white sock; left ear UP, right ear FOLDED at the tip (the silhouette); amber eyes, tan pips.
       body in DOG_BODY = thin_wet | recovering | fed0 | fed8 (+8 % width) | fed15 (+15 %, glossy). collar in DOG_COLLAR = none | strip
       (the torn scarf strip, from 14 on). keep_mix inside his mask, ALWAYS (fish/crow lesson: black goes brown under a warm grade).
  mother(...), son(...)   (C poses them): mother teal kurta-style top, low bun + one loose strand, oatmeal apron from 39;
       son grey hoodie, messy dark hair, white wired earbuds, a phone (blank cool glow, never UI) from 41 on.
  THE DINNER, PLATED UP: bowl(state='bread'|'strip'|'chop'|'steak'|'empty'|'bone'), crate(), cloth(), basin(lifted=0..1), meat(kind),
       bone() (a RAW large knuckle bone, never cooked, never small), stack() (crate + folded cloth + upside-down basin + bowl).
  tiffin(p, ..., tiers=1..TIFFIN_MAX, full=(True,...), open=False, contents=(...)) steel tiffin; the empty fifth tier is bare steel.
  Farmyard()  ONE 3D layout: farmhouse step + door lamp, the kennel run with the mesh gate, the yard boards and straw.
       Farmyard().cam(name) for name in YARD_CAMS; Farmyard().render(cam, tod) for tod in YARD_TOD.
  RainRoad()  ONE layout: the wet road, the verge, the pale break in the storm sky, the farmhouse window far off. ROAD_CAMS, ROAD_TOD.
No grain anywhere. No readable text in any picture (captions and the four source tags only)."""
CAST_READY = True
FARMYARD_READY = True
ROAD_READY = True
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
    for sg in ((-1, 1) if bmood != "none" else ()):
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
        bw = spec.get("brow_w", 1.0)
        pl.stroke(pts, max(3, r * .05) * bw, max(2.5, r * .035) * bw, spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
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
        elif mt == "purse":   # pursed to blow: a small tight round o with pucker ticks
            pe = ellipse(mx, my, w * .28, r * .05)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .9, INK)
            for sg2 in (-1, 1):
                pl.stroke([(mx + sg2 * w * .42, my - r * .02), (mx + sg2 * w * .58, my)], lw * .6, lw * .3, INK, alpha=.8, clip=hm, taper=(.1, .5))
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
    tip = [on_ball(hx, hy, r * 1.36, l * .82, 19, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .08), light=light, shade=mix(col, "#0a0610", .45), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .6, R=r * .08)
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
    dog_cast.py, depthlight.py, any `files` and `extra`. Returns (image, (x0, y0)).
    THE CAST-HASH BAKE KEY (fish lesson): the key holds the hash of THIS shared cast file (and depthlight.py), so every edit A makes to
    dog_cast.py re-bakes every kept picture of every artist. B and C pass files=[their own cast/helper files] so their own edits re-bake
    too. Never key on modification times (a copy keeps stale bakes)."""
    def __init__(self, folder, version="1", files=()):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__, *files) + version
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


# ====================================================================== the shared palette (Director; A refines the values, never by eye per shot)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.
PAL = dict(
    # cast
    farmer_shirt="#3e4f7a", farmer_shirt_sh="#232c48", farmer_vest="#6e4e34", farmer_cap="#6a6458", farmer_moustache="#c8c2b8",
    scarf_red="#c4382e", scarf_white="#f2ece2", scarf_sh="#7a1e1c",
    dog_black="#1c1a20", dog_black_hi="#3a3a48", dog_tan="#c07a3a", dog_tan_sh="#7e4a22", dog_white="#f0ebe4", dog_eye="#c88a2a",
    mother_top="#2f8a86", mother_top_sh="#1c5452", mother_hair="#2a2026", mother_apron="#d8ccb4",
    son_hoodie="#8a8e96", son_hoodie_sh="#4e525c", son_hair="#221a1e", earbuds="#f4f2ee", phone_glow="#bcd8f0",
    # THE DINNER, PLATED UP
    bowl_enamel="#ece6da", bowl_rim="#2e5a8e", bowl_chip="#2a2428", crate="#a07a4e", crate_sh="#5e4228",
    cloth_blue="#4a72b0", cloth_white="#eef0f2", basin="#a8acb0", basin_hi="#e8ecee", basin_sh="#5e646c",
    meat="#b8404a", meat_fat="#f0d8cc", bone="#efe2c8", bone_sh="#b89c78", bone_raw="#c8606a", bread="#d8a868", steam="#fff4e4",
    tiffin_steel="#b8bec4", tiffin_hi="#f2f6f8", tiffin_sh="#5c646e",
    # places (each built once by its owner; others use these values)
    yard_boards="#8a6a4a", yard_straw="#d8b86a", yard_mesh="#5a5e66", yard_wall="#b89a78", yard_lamp="#ffb45a",
    dusk_amber="#f0a050", dusk_rose="#e08a90", dusk_violet="#7a68a8", dusk_cool="#5a6a96", day_gold="#f4c070",
    night_moon="#2a3658", night_fill="#4a5a86",
    rain_sky="#6a7688", rain_break="#e8e4d8", rain_road="#3a4048", rain_verge="#4e6a48", rain_streak="#c8d4e0",
    kitchen_wall="#7a5a3e", kitchen_lamp="#ff9a3a", kitchen_table="#6a4a30", kitchen_door="#3a5a86", larder_moon="#6a82b0",
    lesson_wall="#e8d8be", lesson_window="#fff0cc", lesson_counter="#c8a87e", lesson_table="#9a7650", lesson_predawn="#1e2c52",
    lesson_overcast="#b8c0c8", lesson_stove="#ff8a3a",
    memory_grey="#8a8a90",
)
# section backdrops for the Director's placeholder cards only (placeholder.py)
SECTION_BG = {
    "Hook": ("dusk_violet", "yard_boards"), "The turn": ("rain_sky", "dusk_violet"), "Flashback": ("rain_sky", "rain_road"),
    "Every evening": ("dusk_amber", "yard_boards"), "The money runs out": ("kitchen_lamp", "kitchen_wall"),
    "The second bite": ("night_fill", "night_moon"), "He didn't remember": ("night_fill", "night_moon"),
    "The lesson": ("lesson_window", "lesson_wall"), "Gifts become expected": ("lesson_window", "lesson_counter"),
    "The 80 and the 20": ("lesson_overcast", "lesson_table"), "The moral": ("dusk_cool", "yard_boards"),
}

# ====================================================================== continuity switches (only through these arguments; never improvised)
DOG_BODY = ("thin_wet", "recovering", "fed0", "fed8", "fed15")
DOG_COLLAR = ("none", "strip")
SCARF_STATES = ("whole", "wrap_dog", "torn", "napkin", "bandage")
TIFFIN_MAX = 5

# ====================================================================== the two shared layouts: camera and light-state names (A builds them)
YARD_CAMS = ("KEN_IN_LOW", "DOG_MESH", "SNAP_PROFILE", "GATE_TWO", "YARD_HIGH", "STEP_HIGH", "COLLAR_CLOSE", "STEP_PARCEL",
             "EVENING_LOCK", "FLOOR_BOWL", "YARD_SET", "OTS_DOG_GATE", "LIP_ECU", "OTS_FARMER_HIGH", "RUN_LOW_NIGHT", "HEAD_TOP",
             "BUBBLE_MED", "POV_EVENING", "CRATE_SIDE", "STEP_LOW", "BOWL_CLOSE")
YARD_TOD = ("dusk_violet", "rain_dusk", "rain_night", "day_gold", "dusk_amber", "dusk_rose", "night_moon", "dusk_cool")
ROAD_CAMS = ("ROAD_LOW", "ROAD_HIGH_ECU", "VERGE_TOP", "ROAD_OTS", "VERGE_LOW", "ROAD_PROFILE")
ROAD_TOD = ("rain",)


# ============================================================================================================================
# ====================================================================== THE DOG CAST (Artist A builds from here)
# ============================================================================================================================
ball_head = head

def HSPEC(**kw):
    """a face spec for the ball heads (draw_face): eyes open|half|closed|happy|squint|wide, lid, brows calm|angry|sad|up|raised|smug|
    skeptic|none, brow_w (x thickness), brow_col, mouth smile|smirk|flat|frown|open|talk|laugh|o|grit|purse, look (x, y), marks"""
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def _sh(col, k=.5): return mix(col, "#140c18", k)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits): for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)


# ====================================================================== cloth: the red-and-white check (gingham) and the blue check
def check_alb(m, origin, ang, cell, a="#c4382e", b="#f2ece2", dark=None):
    """a gingham albedo in the mask's box: white ground, a stripe of colour a every cell along both axes (half where one stripe,
    full where two cross). ang: the weave's angle on screen (deg); origin: a screen point of the weave."""
    h, w = m.a.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); xx += m.x0 - origin[0]; yy += m.y0 - origin[1]
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    u = (xx * c + yy * s) / cell; v = (-xx * s + yy * c) / cell
    su = D.smoothstep(.22, .3, np.abs((u % 1.0) - .5)); sv = D.smoothstep(.22, .3, np.abs((v % 1.0) - .5))
    k = (1 - su) * .55 + (1 - sv) * .55
    k = np.clip(k + (1 - su) * (1 - sv) * .3, 0, 1)[..., None]
    A, B = np.array(D.C(a), np.float32), np.array(D.C(b), np.float32)
    return B * (1 - k) + A * k

def cloth_form(p, shape, L, rd, origin, ang, cell, a=PAL["scarf_red"], b=PAL["scarf_white"], ink=10, rim=RIM, R=None, core=.1,
               shade_mul=(.56, .5, .66), wet=0.0, clip=None):
    """a check cloth shape shaded as one soft form (the weave follows ang); wet darkens and cools it (the rain)"""
    m = rast(shape, pad=8)
    if clip is not None:
        m = Mask(m.a * m.crop_of(clip), m.x0, m.y0)
    alb = check_alb(m, origin, ang, cell, a, b)
    if wet: alb = alb * (1 - .32 * wet) * np.array([.92, .95, 1.04], np.float32)
    form_alb(p, m, alb, light=L, shade_mul=shade_mul, core=core, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=R, smooth=.3,
             spec=(.06 * wet, 10) if wet else None)
    return m


# ====================================================================== bodies (the fish_market torso and sleeve, kept on-model)
def torso(p, hx, hy, r, yaw, L, rd, col, shade, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, R=None, bounce="#5a6a7a", shrug=0.0,
          hunch=0.0, top_k=.72):
    """the pear torso under a head at yaw, runs off the frame for chest-up (bottom in head radii). shrug 0..1 lifts the shoulders;
    hunch leans the top forward (toward the yaw side): the farmer's stoop. Returns (full mask, path, info)."""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    top = hy + r * (top_k - .32 * shrug)
    D_ = (0.0, .22, .5, .85, 1.3, 2.2, 3.4, 4.4, 5.4, 9.0)
    HW = (.5, .8, 1.1, 1.27, 1.28, 1.16, .98, .92, .98, 1.02)
    span = (hy + r * bottom - top) / r
    for t in np.linspace(0, 1, 28):
        y = top + (hy + r * bottom - top) * t
        dd = t * span
        wf = r * w * float(np.interp(dd, D_, HW)) * (1 + .1 * shrug * max(0.0, 1 - dd / 2.5))
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, dd / 1.2) + lean * t + hunch * r * max(0.0, 1 - dd / 2.2) * math.copysign(1, math.sin(a) if abs(math.sin(a)) > .05 else 1)
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.6)
    m = form(p, shp, col, light=L, shade=shade, core=.1, grad=.8, bounce=bounce, bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
             ink=ink, ao=.5, ao_r=24, R=R or r * 1.6)
    i_sh = int(np.argmin([abs(pp[1] - (top + r * .85)) for pp in pts_l]))
    return m.full(), shp, dict(sh_l=pts_l[i_sh], sh_r=pts_r[i_sh], fx=hx + math.sin(a) * r * .33, a=a, top=top, pts_l=pts_l, pts_r=pts_r)

def coat_falloff(p, bm, hx, hy, r, L, bottom=6.5, k=.35):
    """a coat is not flat: darken downward and away from the light, a warm lift on the lit shoulder"""
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    t = np.clip((yy * H - hy - r * 1.5) / (r * max(.5, bottom - 1.5)), 0, 1)
    m = (bm * t * k).astype(np.float32)
    p.multiply(Mask(m, 0, 0), (.62, .56, .66))
    p.add(ellipse(hx + (r * .7 if L[0] > 0 else -r * .7), hy + r * 1.5, r * .9, r * .55), (.22, .14, .05), alpha=.6, blur=r * .3, clip=bm)

def sleeve(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, col=PAL["farmer_shirt"], shade=PAL["farmer_shirt_sh"], rim=RIM, cuff=True,
           hold=None, dark=0.0, roll=None, skin=SKIN, hand_under=None, glove=None, rib=False, patch=None):
    """a sleeve as ONE tube from the shoulder + the round ball hand (no digits). roll=0.4..0.7: rolled up there (a fat roll band, bare
    white forearm after it). hold(p, hand): a prop drawn after the ball so it sinks into the grip; hand_under(p, hand) before the ball.
    glove: a colour for a covered hand. patch: a colour for a darned elbow patch."""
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
    sl = D.path_union(D.taper_poly(cp, w * 2.1, w * 1.75, taper=(0, 0)), ellipse(cp[0][0] + (cp[1][0] - cp[0][0]) * .6, cp[0][1] + w * .45, w * 1.02, w * 1.02))
    sm = form(p, sl, col, light=L, shade=shade, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=w)
    if patch and len(cp) > 6:
        x, y, tx, ty = sp[int(k * .72)]
        pe = ellipse(x, y, w * .62, w * .5, rot=math.degrees(math.atan2(ty, tx)))
        p.flat(pe, patch, clip=sm.full())
        p.multiply(pe, (.7, .68, .78), alpha=.35, blur=3, clip=sm.full())
        for j in (-1, 0, 1):   # darning stitches across the patch
            p.stroke([(x - tx * w * .45 + ty * w * .3 * j, y - ty * w * .45 - tx * w * .3 * j), (x + tx * w * .45 + ty * w * .3 * j, y + ty * w * .45 - tx * w * .3 * j)],
                     2, 2, mix(patch, "#f0e8d8", .5), alpha=.7, clip=sm.full(), taper=(.2, .2))
        p.ink(pe, max(2, ink * .35), INK_W, alpha=.7)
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
                q_ = (x - tx * w * .25 + nx * w * .24 * j, y - ty * w * .25 + ny * w * .24 * j)
                p.stroke([(q_[0] - tx * w * .2, q_[1] - ty * w * .2), (q_[0] + tx * w * .2, q_[1] + ty * w * .2)], 2.2, 2.2, shade, alpha=.6, clip=cm, taper=(0, 0))
        p.flat(ellipse(x + tx * w * .05, y + ty * w * .05, w * .75, w * .3, rot=math.degrees(math.atan2(ny, nx))), "#1a1014", alpha=.55)
    if hand_under: hand_under(p, tuple(hand))
    bl = ellipse(hand[0], hand[1], hr, hr * .97)
    if glove:
        form(p, bl, glove, light=L, shade=mix(glove, "#000000", .45), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr, spec=(.25, 14))
    else:
        form(p, bl, skin, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .95 * sg, y2 + ny2 * w * .95 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .55 - tx2 * w * .3, by - ny2 * sg * w * .55 - ty2 * w * .3)], ink * .5, 1, INK_W, alpha=.85, taper=(0, .6))
    return dict(el=tuple(el), hand=tuple(hand), roll_pt=(float(sp[k - 1][0]), float(sp[k - 1][1])), mid=(float(sp[int(len(sp) * .62)][0]), float(sp[int(len(sp) * .62)][1])),
                path=[(q_[0], q_[1]) for q_ in sp])

def _anchors(hx, hy, r, yaw, shrug=0.0):
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * (1.35 - .35 * shrug)
    sg = math.copysign(1, s) if abs(s) > .02 else 1
    return dict(near=(hx + sg * r * 1.05 * max(.35, abs(cb)) + s * r * .1, shy), far=(hx - sg * r * 1.05 * max(.35, abs(cb)) - s * r * .35, shy),
                left=(hx - r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy))


# ====================================================================== THE FARMER
FARM = dict(shirt=PAL["farmer_shirt"], shirt_sh=PAL["farmer_shirt_sh"], vest=PAL["farmer_vest"], vest_sh="#3a2618", cap=PAL["farmer_cap"],
            tache=mix(PAL["farmer_moustache"], "#6a645e", .35), brow="#7a746e", trousers="#4e4a42", boots="#2e3630", mud="#6a5236", patch="#5a6a96")

def farmer_brows(p, hx, hy, r, yaw, pitch, mood="soft", ink=12):
    """thick GREY brows, soft and slightly raised in the middle (kind); mood soft | worried | up | stunned | proud | hard | flat"""
    hm = rast(ellipse(hx, hy, r * .99, r * .99)).full()
    for sg in (-1, 1):
        pts = []
        dl = {"soft": (2, 0, -1), "worried": (6, 2, -3), "up": (5, 5, 3), "stunned": (8, 8, 6), "proud": (1, 2, 2), "hard": (-4, 0, 2),
              "flat": (0, 0, 0)}.get(mood, (2, 0, -1))
        for lo, dlat in ((10, dl[0]), (27, dl[1]), (43, dl[2])):
            pts.append(on_ball(hx, hy, r, sg * lo, 13 + dlat, yaw, pitch))
        if min(q_[2] for q_ in pts) < .05: continue
        xy = [q_[:2] for q_ in pts]
        zz = max(.3, pts[1][2])
        p.stroke(xy, r * .15 * zz, r * .09 * zz, mix(FARM["brow"], "#3a3236", .35), clip=hm, taper=(.35, .45))
        p.stroke(xy, r * .12 * zz, r * .065 * zz, FARM["brow"], clip=hm, taper=(.35, .5))
        p.stroke([(x, y - r * .015) for x, y in xy[:2]], r * .03 * zz, r * .02, "#d8d4ce", alpha=.7, clip=hm, taper=(.3, .5))

def farmer_tache(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM):
    """a short grey moustache drawn flat on the face under the eyes, over the top of the mouth"""
    pts = [on_ball(hx, hy, r * 1.01, lo, la, yaw, pitch) for lo, la in ((-34, -36), (-26, -25), (-12, -19), (0, -21), (12, -19), (26, -25), (34, -36),
                                                                     (24, -33), (10, -31), (0, -32), (-10, -31), (-24, -33))]
    vis = [q_ for q_ in pts if q_[2] > .05]
    if len(vis) < 6: return
    shp = spline([q_[:2] for q_ in vis], t=.7)
    form(p, shp, FARM["tache"], light=L, shade="#5a5450", core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .45, R=r * .05)
    mm = rast(shp).full()
    for lo in (-26, -18, -9, 9, 18, 26):
        a = on_ball(hx, hy, r * 1.01, lo, -22, yaw, pitch); b = on_ball(hx, hy, r * 1.01, lo * 1.12, -31, yaw, pitch)
        if a[2] > .1: p.stroke([a[:2], b[:2]], max(2, r * .02), 1, "#5e5852", alpha=.6, clip=mm, taper=(.2, .5))

def farmer_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, cap=True, face=None, brows=None):
    """the farmer's head: white ball, a faded FLAT CAP (never off), thick grey brows, crow's-feet, heavy kind lids, a grey moustache.
    spec: HSPEC (the brows field is ignored: pass brows='soft'|'worried'|'up'|'stunned'|'proud'|'hard'|'flat')."""
    spec = dict(spec or {}); spec.setdefault("lid", .22)
    marks = tuple(spec.get("marks", ())) + ("crow",)
    spec["marks"] = marks; spec["brows"] = "none"
    spec.setdefault("mouth_lat", -38)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    # a little grey hair under the cap at the temples and the back
    hair = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.03), lambda lo, la: D.smoothstep(18, 21, la) * (1 - D.smoothstep(31, 34, la)) * D.smoothstep(60, 80, np.abs(lo)))
    form_m(p, hair, "#c8c4be", light=L, shade="#8a8684", core=.15, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=r * .05)
    draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    farmer_brows(p, hx, hy, r, yaw, pitch, brows or spec.get("fbrows", "soft"), ink)
    farmer_tache(p, hx, hy, r, yaw, pitch, L, rd, ink, rim)
    if cap:
        flat_cap(p, hx, hy, r, yaw, pitch, FARM["cap"], L, rim=rim, rim_dir=rd, ink=ink * .9)
        # a faded band where the cap is sun-bleached on top + a button
        b = on_ball(hx, hy, r * 1.07, 0, 86, yaw, pitch)
        if b[2] > -.3: p.flat(ellipse(b[0], b[1], r * .07, r * .05), mix(FARM["cap"], "#000000", .3))
    if face: face(p)
    return dict(crown=head_pt(hx, hy, r, 0, 1, 0, yaw, pitch)[:2], nose=on_ball(hx, hy, r, 0, -16, yaw, pitch)[:2],
                chin=on_ball(hx, hy, r, 0, -62, yaw, pitch)[:2], mouth=on_ball(hx, hy, r, 0, -38, yaw, pitch)[:2],
                eye_l=on_ball(hx, hy, r, 27, -2, yaw, pitch)[:2], eye_r=on_ball(hx, hy, r, -27, -2, yaw, pitch)[:2],
                ear_r=on_ball(hx, hy, r, -96, -6, yaw, pitch)[:2], ear_l=on_ball(hx, hy, r, 96, -6, yaw, pitch)[:2])

def vest_front(p, bm, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5, shrug=0.0, top_y=None):
    """the brown knitted sleeveless VEST over the indigo shirt: the shirt shows at the shoulders and in a V with the collar points"""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    fx = hx + s * r * .42; k = max(.25, abs(cb))
    ny = hy + r * (.84 - .3 * shrug)
    full = np.zeros((H, W), np.float32)
    # the vest body: the torso below the shoulder seams, armholes cut in
    y_sh = ny + r * .35
    vb = poly([(hx - r * 3, y_sh), (hx + r * 3, y_sh), (hx + r * 3, hy + r * (bottom + 1)), (hx - r * 3, hy + r * (bottom + 1))])
    vm = rast(vb).full() * bm
    for sg in (-1, 1):   # armholes: the shirt shows round the arm's root
        ah = ellipse(hx + sg * r * 1.05 * k - s * r * .2, ny + r * .9, r * .42 * max(.5, k), r * .75)
        vm = vm * (1 - rast(ah).full())
    if cb > -.25:
        vee = poly([(fx - r * .55 * k, ny - r * .2), (fx + r * .55 * k, ny - r * .2), (fx + r * .03, ny + r * 1.85)])
        vm = vm * (1 - rast(vee).full())
    if vm.max() < .1: return
    ys, xs = np.nonzero(vm > .01); x0, y0 = max(0, xs.min() - 3), max(0, ys.min() - 3)
    m = Mask(vm[y0:ys.max() + 4, x0:xs.max() + 4].copy(), x0, y0)
    form_m(p, m, FARM["vest"], light=L, shade=FARM["vest_sh"], core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=8, ink=ink * .8, R=r * .9)
    mf = m.full()
    knit(p, mf, (int(hx - 2.6 * r), int(y_sh), int(hx + 2.6 * r), int(hy + r * bottom)), _sh(FARM["vest"], .6), step=max(9, int(r * .15)), a=.22)
    if cb > -.25:   # the ribbed V band and the shirt collar points inside it
        for sg in (-1, 1):
            e = [(fx + sg * r * .55 * k, ny - r * .15), (fx + sg * r * .3 * k, ny + r * .9), (fx + r * .03, ny + r * 1.85)]
            form(p, D.taper_poly(e, r * .16, r * .14, taper=(0, 0)), mix(FARM["vest"], "#000000", .12), light=L, shade=FARM["vest_sh"], core=.1,
                 rim=rim, rim_dir=rd, rim_px=4, ink=ink * .5, R=r * .06, clip=bm)
            col_ = poly([(fx + sg * r * .05, ny + r * .08), (fx + sg * r * .52 * k, ny - r * .1), (fx + sg * r * .34 * k, ny + r * .52)])
            form(p, col_, mix(FARM["shirt"], "#ffffff", .12), light=L, shade=FARM["shirt_sh"], core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .08, clip=bm)
        p.stroke([(fx, ny + r * .4), (fx + r * .02, ny + r * 1.7)], max(3, r * .035), max(3, r * .035), _sh(FARM["shirt"], .5), alpha=.7, clip=bm, taper=(0, 0))
        for j in range(2):
            form(p, ellipse(fx + r * .07, ny + r * (.55 + j * .55), r * .05, r * .05), "#d8d0c4", light=L, shade="#8a8078", core=.1, ink=2, R=r * .03)
    # a hem band and two long soft folds
    folds(p, mf, [[(hx - r * .8, hy + r * 2.6), (hx - r * .4, hy + r * 3.3)], [(hx + r * .7, hy + r * 2.8), (hx + r * .35, hy + r * 3.5)]],
          w=r * .2, dark="#1a0c04", lit="#f0d0a0", a=.3, blur=r * .06, light2=(-L[0], -L[1]))

SCARF_CELL = .2      # one check in head radii

def scarf_shoulder(p, hx, hy, r, yaw, L, rd, state="torn", ink=12, rim=RIM, shrug=0.0, wet=0.0, side=1):
    """the red-and-white check scarf over his LEFT shoulder (screen right at yaw 0: side=1): a fold over the shoulder top and the front
    end hanging down the chest with a fringe. state 'whole' (a full cloth) | 'torn' (a strip torn off: narrower, a ragged long edge)."""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    anc = _anchors(hx, hy, r, yaw, shrug)
    shx, shy = anc["right"] if side > 0 else anc["left"]
    neck = (hx + side * r * .45 * max(.4, abs(cb)) + s * r * .3, hy + r * (.8 - .3 * shrug))
    wd = r * (.62 if state == "whole" else .44)
    ln = r * (3.0 if state == "whole" else 2.5)
    x0 = (neck[0] + shx) / 2 - side * r * .05; y0 = shy - r * .32
    # behind-the-shoulder part (a darker fold) then the front panel
    back = spline([(neck[0] - side * r * .05, neck[1] + r * .05), (shx + side * r * .2, shy - r * .3), (shx + side * r * .32, shy + r * .1),
                   (shx + side * r * .05, shy + r * .05), (neck[0] + side * r * .1, neck[1] + r * .3)], t=.7)
    cloth_form(p, back, L, rd, (x0, y0), 30 * side, r * SCARF_CELL, ink=ink * .8, rim=rim, R=r * .2, wet=wet, shade_mul=(.46, .4, .52))
    cx0 = x0 - side * wd * .15
    pts_c = [(cx0, y0), (cx0 + side * r * .12, y0 + ln * .45), (cx0 + side * r * .05, y0 + ln)]
    if state == "torn":   # a ragged long edge: small zigzag tears along the inner side
        sp = D.sample_spline(pts_c, 16)
        left, right = [], []
        for i, (x, y, tx, ty) in enumerate(sp):
            nx, ny = -ty, tx
            rag = (r * .045 * (1 if i % 2 else -1)) if 2 < i < 15 else 0
            left.append((x + nx * (wd * .5 + rag), y + ny * (wd * .5 + rag))); right.append((x - nx * wd * .5, y - ny * wd * .5))
        front = poly(left + right[::-1])
    else:
        front = D.taper_poly(pts_c, wd, wd * 1.08, taper=(0, 0))
    m = cloth_form(p, front, L, rd, (cx0, y0), 4 * side, r * SCARF_CELL, ink=ink * .8, rim=rim, R=r * .22, wet=wet)
    folds(p, m.full(), [[(cx0 - r * .05, y0 + ln * .25), (cx0 + side * r * .08, y0 + ln * .6)]], w=r * .12, dark="#2a0808", lit="#ffffff", a=.35,
          blur=r * .04, light2=(-L[0], -L[1]))
    # the fringe at the end
    ex, ey = pts_c[-1]
    for j in range(-3, 4):
        fx_ = ex + j * wd * .13
        p.stroke([(fx_, ey - r * .02), (fx_ + side * r * .01, ey + r * .14)], max(2, r * .028), 1.5, mix(PAL["scarf_red"], "#f2ece2", .3), taper=(0, .5))
    return m

def napkin(p, path, L, rd, r, ink=12, rim=RIM, at=.55):
    """the torn scarf draped over a forearm like a waiter's napkin (path = the arm's sampled path from sleeve(); at = where along it)"""
    i = int(len(path) * at); x, y = path[i]; x2, y2 = path[min(len(path) - 1, i + 3)]
    tx, ty = x2 - x, y2 - y; n = math.hypot(tx, ty) + 1e-9; tx, ty = tx / n, ty / n
    wd = r * .55
    top = [(x - tx * wd * .6, y - ty * wd * .6), (x + tx * wd * .6, y + ty * wd * .6)]
    hang = spline([(top[0][0] - r * .05, top[0][1] - r * .08), (top[1][0] + r * .05, top[1][1] - r * .08), (top[1][0] + r * .1, top[1][1] + r * .9),
                   (top[1][0] - r * .05, top[1][1] + r * 1.25), (top[0][0] + r * .02, top[0][1] + r * 1.05), (top[0][0] - r * .1, top[0][1] + r * .5)], t=.6)
    m = cloth_form(p, hang, L, rd, (x, y), 8, r * SCARF_CELL, ink=ink * .8, rim=rim, R=r * .25)
    folds(p, m.full(), [[(x - r * .05, y + r * .2), (x - r * .1, y + r * 1.0)], [(x + r * .2, y + r * .25), (x + r * .25, y + r * .9)]], w=r * .12,
          dark="#2a0808", lit="#ffffff", a=.35, blur=r * .04, light2=(-L[0], -L[1]))
    for j in range(-3, 4):
        fx_ = (top[0][0] + top[1][0]) / 2 + j * r * .07
        p.stroke([(fx_, y + r * 1.12 + abs(j) * r * -.03), (fx_, y + r * 1.26)], max(2, r * .028), 1.5, mix(PAL["scarf_red"], "#f2ece2", .3), taper=(0, .5))
    return m

def bandage(p, hand, hr, L, rd, ink=12, rim=RIM, ang=-20):
    """the torn red-check scarf wound round his right ball hand: three diagonal turns and a tucked end, over the ball"""
    x, y = hand
    hm = rast(ellipse(x, y, hr * 1.04, hr * 1.02)).full()
    wrap = ellipse(x, y + hr * .05, hr * 1.06, hr * .82, rot=ang)
    cloth_form(p, wrap, L, rd, (x, y), ang + 10, hr * .34, ink=ink * .8, rim=rim, R=hr * .5, clip=np.maximum(hm, rast(wrap).full()))
    for j in (-1, 0, 1):   # the turns: dark grooves between the windings
        c, s_ = math.cos(math.radians(ang + 70)), math.sin(math.radians(ang + 70))
        ox, oy = c * hr * .45 * j, s_ * hr * .45 * j
        p.stroke([(x + ox - s_ * hr * -.9, y + oy + c * hr * -.9), (x + ox, y + oy + hr * .05), (x + ox + s_ * hr * -.9 * -1, y + oy - c * hr * -.9 * -1)],
                 max(2, hr * .07), max(2, hr * .05), "#4a1010", alpha=.6, clip=rast(wrap).full(), taper=(.2, .2))
    tail = D.taper_poly([(x + hr * .7, y + hr * .3), (x + hr * 1.05, y + hr * .75), (x + hr * 1.0, y + hr * 1.1)], hr * .32, hr * .22, taper=(0, .2))
    cloth_form(p, tail, L, rd, (x, y), ang, hr * .34, ink=ink * .7, rim=rim, R=hr * .12)

def scarf_bundle(p, cx, cy, rx, ry, L, rd, ink=12, rim=RIM, wet=0.0, ang=-12, opening=None):
    """'wrap_dog': the whole scarf wrapped round the dog in his arms: a soft bundle with folds; opening=(x, y, rx, ry): a dark hole the dog's
    face peeks out of (draw the face over it)"""
    shp = spline([(cx - rx, cy - ry * .2), (cx - rx * .6, cy - ry * .95), (cx + rx * .3, cy - ry), (cx + rx, cy - ry * .35), (cx + rx * .95, cy + ry * .5),
                  (cx + rx * .3, cy + ry), (cx - rx * .6, cy + ry * .85)], t=.8)
    m = cloth_form(p, shp, L, rd, (cx, cy), ang, rx * .16, ink=ink, rim=rim, R=min(rx, ry) * .7, wet=wet)
    mm = m.full()
    folds(p, mm, [[(cx - rx * .7, cy - ry * .1), (cx - rx * .1, cy + ry * .4)], [(cx + rx * .1, cy - ry * .6), (cx + rx * .6, cy - ry * .1)],
                  [(cx - rx * .3, cy + ry * .5), (cx + rx * .4, cy + ry * .7)]], w=min(rx, ry) * .22, dark="#2a0808", lit="#ffffff", a=.4,
          blur=min(rx, ry) * .05, light2=(-L[0], -L[1]))
    if opening:
        ox, oy, orx, ory = opening
        p.flat(ellipse(ox, oy, orx, ory), "#1a0c10", clip=mm, blur=3)
    return m

def farmer_legs(p, hx, hy, r, yaw, L, rd, pose="stand", ink=12, rim=RIM, ground=None):
    """patched work trousers and muddy rubber boots. pose 'stand' | 'kneel' (one knee down toward the yaw side, the near knee up) | 'sit'
    (on a step: thighs forward, shins down). Drawn BEFORE the torso. ground: the y of the ground line (default hy + 6.4 r)."""
    a = math.radians(yaw); s = math.sin(a); sg = 1 if s >= 0 else -1
    gy = ground if ground is not None else hy + r * 6.4
    tr, trs = FARM["trousers"], _sh(FARM["trousers"], .45)
    hip = hy + r * 3.7
    def leg(a_, b_, c_, w0, w1):
        form(p, D.path_union(D.taper_poly([a_, b_], w0, (w0 + w1) / 2, taper=(0, 0)), D.taper_poly([b_, c_], (w0 + w1) / 2, w1, taper=(0, 0)),
                             ellipse(b_[0], b_[1], (w0 + w1) / 4, (w0 + w1) / 4)), tr, light=L, shade=trs, core=.1, grad=.7, rim=rim, rim_dir=rd,
             rim_px=6, ink=ink, R=w0 * .5)
    def boot(x, y, toe):
        b_ = spline([(x - r * .32, y - r * .9), (x + r * .3, y - r * .9), (x + r * .34, y - r * .25), (x + toe * r * .75, y - r * .18), (x + toe * r * .8, y),
                     (x - r * .4 * toe, y), (x - r * .38, y - r * .3)], t=.4)
        m = form(p, b_, FARM["boots"], light=L, shade="#121814", core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=r * .25, spec=(.18, 12))
        p.flat(ellipse(x + toe * r * .2, y - r * .12, r * .55, r * .16), FARM["mud"], alpha=.75, clip=m.full(), blur=2)
        p.flat(ellipse(x - toe * r * .1, y - r * .4, r * .18, r * .1), FARM["mud"], alpha=.6, clip=m.full(), blur=2)
    if pose == "stand":
        for k_, dx in ((-1, -.48), (1, .48)):
            x = hx + dx * r - s * r * .2
            leg((x, hip), (x + k_ * r * .04, hip + (gy - hip) * .5), (x, gy - r * .7), r * .78, r * .6)
            boot(x, gy, sg)
        contact(p, hx - s * r * .2, gy, r * 1.3, r * .22, alpha=.6, blur=r * .15)
    elif pose == "kneel":
        # the far knee on the ground, the near knee up in front (toward the lens), the boot sole of the far leg behind
        kx = hx + sg * r * 1.1; ky = gy - r * .35
        leg((hx - sg * r * .3, hip), (hx - sg * r * .2, ky), (hx - sg * r * 1.6, gy - r * .3), r * .8, r * .62)
        form(p, spline([(hx - sg * r * 2.2, gy - r * .55), (hx - sg * r * 1.45, gy - r * .6), (hx - sg * r * 1.4, gy), (hx - sg * r * 2.25, gy)], t=.4),
             FARM["boots"], light=L, shade="#121814", core=.12, ink=ink, R=r * .2)
        leg((hx + sg * r * .3, hip), (kx, hip - r * .2), (kx + sg * r * .1, gy - r * .5), r * .86, r * .64)
        boot(kx + sg * r * .1, gy, sg)
        contact(p, hx, gy, r * 2.0, r * .25, alpha=.6, blur=r * .15)
    elif pose == "sit":
        seat = hip + r * .2
        for k_, dx in ((-1, -.5), (1, .5)):
            x = hx + dx * r
            knee = (x + sg * r * 1.4, seat - r * .1)
            leg((x, seat), knee, (knee[0] + sg * r * .1, gy - r * .7), r * .82, r * .6)
            boot(knee[0] + sg * r * .1, gy, sg)
        contact(p, hx + sg * r * 1.4, gy, r * 1.4, r * .2, alpha=.6, blur=r * .15)

def farmer(p, hx, hy, r, yaw, pitch, spec, L, rd, scarf="torn", arms=(), ink=13, rim=RIM, bottom=6.5, w=1.04, lean=0.0, head=True,
           shrug=0.0, hunch=.22, face=None, prop=None, cap=True, brows="soft", legs=None, ground=None, wet=0.0, sleeves="rolled", roll_at=.52,
           head_dx=0.0, head_dy=0.0):
    """THE FARMER chest-up (body to `bottom` head radii, so it runs off the frame) at yaw/pitch (yaw + turns him to screen RIGHT, pitch +
    tips the face down). About 60, a little stooped (hunch), white ball head, flat cap, thick grey brows (brows=...), crow's-feet,
    grey moustache, faded INDIGO shirt with the sleeves rolled to the elbow (sleeves='rolled' | 'down') and a darned elbow patch on the
    right arm, a brown knitted vest. scarf in SCARF_STATES: 'whole' | 'torn' on his left shoulder; 'napkin' (the torn scarf over the
    forearm of the arm marked napkin=True); 'bandage' (wound round the hand of the arm marked bandage=True; default his right = the
    arm with sh='left'); 'wrap_dog' (nothing on the shoulder: draw scarf_bundle round the dog yourself).
    arms: list of dict(sh='near'|'far'|'left'|'right'|(x, y), hand=(x, y), bend, hr, hold=fn(p, hand), hand_under=fn, front=True,
    before_head=True, roll, napkin=False, bandage=False, patch=None). legs: None | 'stand' | 'kneel' | 'sit' (full figure: set bottom ~3.9).
    Returns anchors (shoulders, bm torso mask, crown, nose, chin, mouth, eyes, ears, arms=[sleeve info])."""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    anchors = _anchors(hx, hy, r * w, yaw, shrug); anchors = {k: (hx + (v[0] - hx), v[1]) for k, v in anchors.items()}
    arm_out = []
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        roll = None if sleeves == "down" else ar.get("roll", roll_at)
        right_arm = ar.get("sh") in ("left",) or ar.get("right", False)
        info = sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w", r * .3 * 1.0), bend=ar.get("bend", .18), rim=rim,
                      col=mix(FARM["shirt"], "#1a2440", wet * .4), shade=FARM["shirt_sh"], hold=None if ar.get("bandage") else ar.get("hold"),
                      hand_under=ar.get("hand_under"), dark=ar.get("dark", 0.0), roll=roll, patch=ar.get("patch", FARM["patch"] if right_arm else None))
        if ar.get("bandage") or (scarf == "bandage" and right_arm and ar.get("bandage") is not False):
            bandage(p, ar["hand"], ar.get("hr", r * .3), L, rd, ink=ink, rim=rim, ang=ar.get("band_ang", -20))
            if ar.get("hold"): ar["hold"](p, tuple(ar["hand"]))
        if ar.get("napkin") and scarf == "napkin":
            napkin(p, info["path"], L, rd, r, ink=ink, rim=rim, at=ar.get("napkin_at", .5))
        info = dict(info); info["hr"] = ar.get("hr", r * .3)
        arm_out.append(info)
    if legs: farmer_legs(p, hx, hy, r, yaw, L, rd, legs, ink, rim, ground)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if scarf in ("whole", "torn") and cb < -.2:
        scarf_shoulder(p, hx, hy, r, yaw, L, rd, scarf, ink, rim, shrug, wet)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, mix(FARM["shirt"], "#1a2440", wet * .4), FARM["shirt_sh"], ink, bottom, w, lean, rim,
                          shrug=shrug, hunch=hunch, bounce="#6a6a8a")
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.25)
    vest_front(p, bm, hx, hy, r, yaw, L, rd, ink, rim, bottom, shrug)
    if wet: p.multiply(Mask(bm * wet * .35, 0, 0), (.6, .66, .8))
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    if scarf in ("whole", "torn") and cb >= -.2:
        scarf_shoulder(p, hx, hy, r, yaw, L, rd, scarf, ink, rim, shrug, wet)
    if prop: prop(p)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, arms=arm_out, **anchors)
    if head:
        hx2 = hx + head_dx + s * r * hunch * .35; hy2 = hy + head_dy + r * hunch * .1
        out.update(farmer_head(p, hx2, hy2, r, yaw, pitch, spec, L, rd, ink=ink, rim=rim, cap=cap, face=face, brows=brows))
        if wet:   # rain beads on the cap and shoulders
            r_ = np.random.default_rng(int(hx + hy))
            for _ in range(int(14 * wet)):
                x_ = hx2 + r_.uniform(-1, 1) * r; y_ = hy2 - r * r_.uniform(.4, 1.0)
                p.flat(ellipse(x_, y_, r * .025, r * .035), "#e8f4ff", alpha=.7)
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    hx2 = hx + head_dx + s * r * hunch * .35; hy2 = hy + head_dy + r * hunch * .1
    out.update(head=(hx2, hy2, r), eyes=[out.get("eye_l"), out.get("eye_r")] if head else [], chest=(hx, hy + r * 1.9),
               hands=[(float(a_["hand"][0]), float(a_["hand"][1]), float(a_["hr"])) for a_ in arm_out if "hand" in a_])
    return out


def hand(p, x, y, r, L, rd=(1, -.3), scarf=None, sleeve_from=None, ink=12, rim=RIM, bend=.15, roll=.5, sleeve_col=None, patch=None, hold=None, band_ang=-20):
    """a lone ball hand of the farmer at (x, y), radius r, its rolled indigo sleeve coming in from sleeve_from (a point off the frame edge;
    None = no sleeve), scarf=None | 'bandage' (the red-check wrap round it). hold(p, hand) draws a prop after the ball."""
    if sleeve_from is not None:
        sleeve(p, sleeve_from, (x, y), L, rd, r, ink=ink, w=r * 1.0, bend=bend, rim=rim, col=sleeve_col or FARM["shirt"], shade=FARM["shirt_sh"],
               hold=None if scarf == "bandage" else hold, roll=roll, patch=patch)
    else:
        ball(p, x, y, r, L, rd, ink=ink, rim=rim)
        if hold and scarf != "bandage": hold(p, (x, y))
    if scarf == "bandage":
        bandage(p, (x, y), r, L, rd, ink=ink, rim=rim, ang=band_ang)
        if hold: hold(p, (x, y))
    return dict(hand=(x, y, r))


# ====================================================================== THE MOTHER and THE SON (A builds, C poses)
MOM = dict(top=PAL["mother_top"], top_sh=PAL["mother_top_sh"], hair=PAL["mother_hair"], apron=PAL["mother_apron"])
SON = dict(top=PAL["son_hoodie"], top_sh=PAL["son_hoodie_sh"], hair=PAL["son_hair"])

HAIRSTYLES = dict(
    short=dict(front=38, temple=14, side=8, back=-46),
    bun=dict(front=34, temple=12, side=4, back=-36),
    messy=dict(front=40, temple=16, side=6, back=-44),
)

def _region_fn(front, temple, side, back, wave=0.0):
    def fn(lo, la):
        a = np.abs(lo)
        hl = np.where(a < 45, front - (front - temple) * (a / 45) ** 2,
             np.where(a < 100, temple + (side - temple) * np.clip((a - 45) / 35, 0, 1), side + (back - side) * np.clip((a - 100) / 60, 0, 1)))
        if wave: hl = hl + wave * np.sin(np.radians(lo) * 9)
        return D.smoothstep(-1.2, 1.2, la - hl)
    return fn

def low_bun(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, front=False):
    """the mother's LOW bun at the nape: drawn behind the head (front=False) unless the back of the head faces us"""
    x, y, z = on_ball(hx, hy, r * 1.04, 180, -18, yaw, pitch)
    if (z < .15) == (not front):
        form(p, ellipse(x, y + r * .05, r * .4, r * .32), MOM["hair"], light=L, shade=mix(MOM["hair"], "#000000", .5), core=.12, grad=.8,
             rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=r * .3, spec=(.08, 14))
        m = rast(ellipse(x, y + r * .05, r * .4, r * .32)).full()
        for k in range(3):
            p.stroke([(x - r * .3, y - r * .1 + k * r * .1), (x, y - r * .2 + k * r * .12), (x + r * .3, y - r * .05 + k * r * .1)], 2.5, 1.5,
                     "#5a4a50", alpha=.6, clip=m, taper=(.3, .3))

def mother(p, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), ink=13, rim=RIM, bottom=6.5, w=.96, lean=0.0, head=True, shrug=0.0, hunch=0.0,
           face=None, prop=None, apron=False, strand=True, wet=0.0, head_dx=0.0, head_dy=0.0):
    """THE MOTHER, about 45, chest-up: hair in a LOW BUN with one loose strand, a TEAL cotton kurta-style top (a long tunic with a slit
    neckline and piping) with the sleeves pushed up (rolled .55), an oatmeal apron from 39 on (apron=True). Tired, warm eyes: pass
    spec lid .25-.35. Same arms / face / prop hooks as farmer()."""
    spec = HSPEC(lid=.3) if spec is None else spec
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    top, tsh = MOM["top"], MOM["top_sh"]
    anchors = _anchors(hx, hy, r * w, yaw, shrug)
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .28), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim, col=top, shade=tsh,
               hold=ar.get("hold"), hand_under=ar.get("hand_under"), dark=ar.get("dark", 0.0), roll=ar.get("roll", .56))
    if head: low_bun(p, hx, hy, r, yaw, pitch, L, rd, ink * .8, rim, front=False)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, top, tsh, ink, bottom, w, lean, rim, shrug=shrug, hunch=hunch, bounce="#5a7a7a")
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.25)
    fx = hx + s * r * .42; k = max(.25, abs(cb)); ny = hy + r * (.84 - .3 * shrug)
    if cb > -.25:   # the round neck with a short front slit and contrast piping
        nk = spline([(fx - r * .42 * k, ny - r * .02), (fx + r * .42 * k, ny - r * .02), (fx + r * .3 * k, ny + r * .26), (fx - r * .3 * k, ny + r * .26)], t=.7)
        form(p, nk, SKIN, light=L, shade=SKIN_SH, core=.2, ink=ink * .5, R=r * .15, clip=bm)
        p.stroke([(fx - r * .44 * k, ny), (fx - r * .2 * k, ny + r * .28), (fx + r * .2 * k, ny + r * .28), (fx + r * .44 * k, ny)], r * .07, r * .07, "#e8c870", clip=bm, taper=(0, 0))
        p.stroke([(fx, ny + r * .28), (fx + r * .02, ny + r * 1.0)], r * .05, r * .05, "#e8c870", clip=bm, taper=(0, 0))
        p.stroke([(fx + r * .01, ny + r * .3), (fx + r * .02, ny + r * .95)], r * .03, r * .03, "#123a38", clip=bm, taper=(0, 0))
    # a printed motif: small cream dots in rows (cotton print), clipped to the torso
    rng = np.random.default_rng(45)
    for yy in np.arange(ny + r * .6, hy + r * bottom, r * .42):
        for xx in np.arange(hx - r * 2.0, hx + r * 2.0, r * .42):
            xo = xx + (r * .21 if int((yy - ny) / (r * .42)) % 2 else 0)
            p.flat(ellipse(xo, yy, r * .035, r * .035), "#bfe4dc", alpha=.5, clip=bm)
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.6), (hx - r * .2, hy + r * 5.0)]], w=r * .2, dark="#000000", lit="#ffffff", a=.25, blur=r * .06,
          light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), _sh(top, .7), n=8, r=(r * .3, r * .8), a=.12, seed=3)
    if apron and cb > -.25:
        ap = MOM["apron"]; aps = _sh(ap, .4)
        y0 = ny + r * .6; w0 = r * .5 * k; w1 = r * 1.0 * max(.5, k)
        bib = spline([(fx - w0, y0), (fx + w0, y0), (fx + w0 * 1.05, y0 + r * 1.0), (fx + w1, y0 + r * 1.35), (fx + w1 * 1.05, hy + r * bottom),
                      (fx - w1 * 1.05, hy + r * bottom), (fx - w1, y0 + r * 1.35), (fx - w0 * 1.05, y0 + r * 1.0)], t=.25)
        am = form(p, bib, ap, light=L, shade=aps, core=.1, grad=.85, rim=rim, rim_dir=rd, rim_px=8, ink=ink * .8, R=r * .6, clip=bm)
        for sg in (-1, 1):
            p.stroke([(fx + sg * w0 * .8, y0 + r * .05), (fx + sg * r * .45 * k, ny + r * .05)], r * .09, r * .09, aps, clip=bm, taper=(0, 0))
        p.stroke([(fx - w1, y0 + r * 1.45), (fx + w1, y0 + r * 1.45)], r * .08, r * .08, aps, alpha=.7, clip=am.full(), taper=(0, 0))
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    if prop: prop(p)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        hx2, hy2 = hx + head_dx, hy + head_dy
        ball_head(p, hx2, hy2, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
        hs = HAIRSTYLES["bun"]
        paint_hair(p, hx2, hy2, r, yaw, pitch, MOM["hair"], _region_fn(hs["front"], hs["temple"], hs["side"], hs["back"], wave=1.2), L, rim=rim,
                   rim_dir=rd, ink=ink * .8, vol=1.06, locks=7, seed=4, shade=mix(MOM["hair"], "#120a14", .5))
        # a centre parting
        pa = on_ball(hx2, hy2, r * 1.06, 0, 40, yaw, pitch); pb = on_ball(hx2, hy2, r * 1.06, 0, 70, yaw, pitch)
        if pa[2] > .1: p.stroke([pa[:2], pb[:2]], max(2, r * .025), 1, "#d8c8c4", alpha=.7, taper=(.2, .4))
        low_bun(p, hx2, hy2, r, yaw, pitch, L, rd, ink * .8, rim, front=True)
        draw_face(p, hx2, hy2, r, yaw, pitch, spec, ink)
        if strand:   # one loose strand falling by the cheek (on the side away from the turn)
            sg = -1 if yaw > 0 else 1
            a0 = on_ball(hx2, hy2, r * 1.05, sg * 52, 30, yaw, pitch); a1 = on_ball(hx2, hy2, r * 1.06, sg * 70, -10, yaw, pitch)
            a2 = on_ball(hx2, hy2, r * 1.06, sg * 66, -40, yaw, pitch)
            if a0[2] > 0 and a2[2] > -.2:
                p.stroke([a0[:2], (a1[0] + sg * r * .06, a1[1]), a2[:2]], max(3, r * .04), max(2, r * .02), MOM["hair"], taper=(.1, .7))
        if face: face(p)
        out.update(crown=head_pt(hx2, hy2, r, 0, 1, 0, yaw, pitch)[:2], nose=on_ball(hx2, hy2, r, 0, -16, yaw, pitch)[:2],
                   chin=on_ball(hx2, hy2, r, 0, -62, yaw, pitch)[:2], mouth=on_ball(hx2, hy2, r, 0, -32, yaw, pitch)[:2],
                   eye_l=on_ball(hx2, hy2, r, 27, -2, yaw, pitch)[:2], eye_r=on_ball(hx2, hy2, r, -27, -2, yaw, pitch)[:2])
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out

def messy_hair(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, col=None, seed=16):
    """the son's MESSY dark hair: a volume over the ball plus pointed tufts sticking out at the crown and the fringe"""
    col = col or SON["hair"]; sh = mix(col, "#000000", .45)
    hs = HAIRSTYLES["messy"]
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08, pad=int(r * .5))
    base = region_mask(g, _region_fn(hs["front"], hs["temple"], hs["side"], hs["back"], wave=3.0))
    full = base.full()
    r_ = np.random.default_rng(seed)
    tufts = []
    for lo, la in [(-40, 44), (-15, 50), (12, 48), (36, 42), (-60, 60), (60, 58), (0, 80), (-30, 74), (30, 72), (150, 50), (-150, 52), (180, 64)]:
        x, y, z = on_ball(hx, hy, r * 1.06, lo + r_.uniform(-6, 6), la, yaw, pitch)
        if z < -.25: continue
        tx, ty, _ = on_ball(hx, hy, r * 1.32, lo * 1.15 + r_.uniform(-10, 10), la + 8, yaw, pitch)
        d = np.array([tx - x, ty - y]); n = np.linalg.norm(d) + 1e-6; nx, ny = -d[1] / n, d[0] / n
        bw = r * .2
        tufts.append(poly([(x + nx * bw, y + ny * bw), (tx, ty), (x - nx * bw, y - ny * bw)]))
    if tufts:
        tm = rast(D.path_union(*tufts)).full()
        hd = rast(ellipse(hx, hy, r * .985, r * .985)).full()
        full = np.maximum(full, tm * (1 - hd * (1 - full)))
    ys, xs = np.nonzero(full > .01)
    if not len(xs): return None
    x0, y0 = max(0, xs.min() - 3), max(0, ys.min() - 3)
    m = Mask(full[y0:ys.max() + 4, x0:xs.max() + 4].copy(), x0, y0)
    form_m(p, m, col, light=L, shade=sh, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), spec=(.07, 16), ink=ink, R=r * .3, smooth=.35)
    mm = m.full()
    for i in range(9):
        lo = r_.uniform(-70, 70); la = r_.uniform(40, 75)
        a0 = on_ball(hx, hy, r * 1.08, lo, la + 10, yaw, pitch); a1 = on_ball(hx, hy, r * 1.08, lo + r_.uniform(-15, 15), la - 14, yaw, pitch)
        if a0[2] > .1: p.stroke([a0[:2], a1[:2]], max(2, r * .03), 1, mix(col, "#000000", .6), alpha=.7, clip=mm, taper=(.2, .6))
    for i in range(3):
        lo = r_.uniform(-40, 20); a0 = on_ball(hx, hy, r * 1.08, lo, 66, yaw, pitch); a1 = on_ball(hx, hy, r * 1.08, lo + 16, 50, yaw, pitch)
        if a0[2] > .2: p.stroke([a0[:2], a1[:2]], r * .05, 1.5, mix(col, "#ffe6c8", .4), alpha=.5, clip=mm, taper=(.3, .6))
    return m

def earbuds_in(p, hx, hy, r, yaw, pitch, L, rd, ink=10, bm=None):
    """white wired earbuds IN his ears, the wires dropping to the chest (into the hoodie's neck)"""
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.02, sg * 94, -8, yaw, pitch)
        if z < -.15: continue
        form(p, ellipse(x, y, r * .08, r * .09), PAL["earbuds"], light=L, shade="#a8a4a8", core=.1, ink=max(2, ink * .35), R=r * .05, spec=(.3, 14))
        bx = hx + sg * r * .35; by = hy + r * 1.4
        p.stroke([(x, y + r * .08), (x + (bx - x) * .3, y + r * .7), (bx, by)], r * .04 + 2, r * .035 + 2, INK_W, taper=(0, 0))
        p.stroke([(x, y + r * .08), (x + (bx - x) * .3, y + r * .7), (bx, by)], r * .026, r * .024, PAL["earbuds"], taper=(0, 0))

def phone(p, hand, hr, L, rd, ang=0.0, ink=8, glow=1.0, facing="screen"):
    """a phone held in a ball hand: a dark slab, a BLANK cool glow on the screen (never UI). facing 'screen' (toward us) | 'back'"""
    x, y = hand
    w_, h_ = hr * 1.2, hr * 2.2
    c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R_(u, v): return (x + u * c - v * s_, y - hr * .55 + u * s_ + v * c)
    body = spline([R_(-w_ / 2, -h_ / 2), R_(w_ / 2, -h_ / 2), R_(w_ / 2, h_ / 2), R_(-w_ / 2, h_ / 2)], t=.15)
    form(p, body, "#22242a", light=L, shade="#0a0a0e", core=.1, ink=ink, R=hr * .2, spec=(.25, 12))
    if facing == "screen":
        scr = spline([R_(-w_ * .42, -h_ * .44), R_(w_ * .42, -h_ * .44), R_(w_ * .42, h_ * .44), R_(-w_ * .42, h_ * .44)], t=.1)
        p.grad(scr, [(0, mix(PAL["phone_glow"], "#ffffff", .3 * glow)), (1, mix("#3a4a6a", PAL["phone_glow"], glow))], R_(0, -h_ * .44), R_(0, h_ * .44))
    else:
        cm = R_(-w_ * .25, -h_ * .32)
        p.flat(ellipse(cm[0], cm[1], hr * .12, hr * .12), "#4a4e58")
    return body

def son(p, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), ink=13, rim=RIM, bottom=6.5, w=1.02, lean=0.0, head=True, shrug=0.0, hunch=0.0,
        face=None, prop=None, earbuds=True, hood_up=False, head_dx=0.0, head_dy=0.0):
    """THE SON, about 16, chest-up: MESSY dark hair, a GREY hoodie (crossed hood edges, drawstrings, kangaroo pocket), white wired
    earbuds IN. The phone: arms=[dict(..., hold=lambda p, h: phone(p, h, hr, L, rd))]. Same hooks as farmer()."""
    spec = HSPEC() if spec is None else spec
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    top, tsh = SON["top"], SON["top_sh"]
    anchors = _anchors(hx, hy, r * w, yaw, shrug)
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .29), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim, col=top, shade=tsh,
               hold=ar.get("hold"), hand_under=ar.get("hand_under"), dark=ar.get("dark", 0.0), roll=ar.get("roll"), rib=True)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    # the hood bunched behind the neck
    cx = hx - s * r * .55; cy = hy + r * (.92 - .25 * max(0, -cb) - .25 * shrug)
    rx = r * (1.12 + .1 * abs(s)); ry = r * (.6 + .22 * max(0, -cb))
    hood = spline([(cx - rx, cy + ry * .2), (cx - rx * .7, cy - ry * .8), (cx, cy - ry * 1.05), (cx + rx * .7, cy - ry * .8), (cx + rx, cy + ry * .2),
                   (cx + rx * .6, cy + ry * .95), (cx - rx * .6, cy + ry * .95)], t=.8)
    form(p, hood, mix(top, "#000000", .06), light=L, shade=tsh, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=r * .45)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, top, tsh, ink, bottom, w, lean, rim, shrug=shrug, hunch=hunch, bounce="#6a6a7a")
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.3)
    fx = hx + s * r * .42; ny = hy + r * (.84 - .3 * shrug); k = max(.25, cb)
    if cb > -.25:
        tee = spline([(fx - r * .5 * k, ny), (fx + r * .5 * k, ny), (fx + r * .2 * k, ny + r * .42), (fx - r * .2 * k, ny + r * .42)], t=.6)
        form(p, tee, "#2a2e36", light=L, shade="#121418", core=.1, ink=ink * .5, R=r * .2, clip=bm)
        nl = (fx - r * .62 * k, ny - r * .02); nr = (fx + r * .62 * k, ny - r * .02); cross = (fx, ny + r * .5)
        for e in ((nl, cross), (nr, cross)):
            band = D.taper_poly([e[0], ((e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2 + r * .05), e[1]], r * .24, r * .2, taper=(.1, .3))
            form(p, band, mix(top, "#ffffff", .06), light=L, shade=tsh, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .1, clip=bm)
        for sg in (-1, 1):
            ex_ = fx + sg * r * .2 * k; ey = ny + r * .3; ln = r * (.95 + .12 * sg)
            pts = [(ex_, ey), (ex_ + sg * r * .02, ey + ln * .5), (ex_ + sg * r * .05, ey + ln)]
            p.stroke(pts, r * .07 + 2, r * .065 + 2, INK_W, taper=(0, 0), clip=bm)
            p.stroke(pts, r * .05, r * .045, "#e8e4dc", taper=(0, 0), clip=bm)
        py0 = hy + r * 3.15; pw = r * 1.05 * max(.4, cb)
        pk = spline([(fx - pw, py0 + r * .1), (fx + pw, py0 + r * .1), (fx + pw * 1.12, py0 + r * 1.05), (fx - pw * 1.12, py0 + r * 1.05)], t=.25)
        form(p, pk, mix(top, "#000000", .04), light=L, shade=tsh, core=.08, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .55, R=r * .3, clip=bm)
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.6), (hx - r * .2, hy + r * 5.0)]], w=r * .2, dark="#000000", lit="#ffffff", a=.3, blur=r * .06,
          light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), _sh(top, .7), n=9, r=(r * .3, r * .8), a=.14, seed=16)
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    if prop: prop(p)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        hx2, hy2 = hx + head_dx, hy + head_dy
        ball_head(p, hx2, hy2, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
        messy_hair(p, hx2, hy2, r, yaw, pitch, L, rd, ink * .8, rim)
        draw_face(p, hx2, hy2, r, yaw, pitch, spec, ink)
        if earbuds: earbuds_in(p, hx2, hy2, r, yaw, pitch, L, rd, ink)
        if face: face(p)
        out.update(crown=head_pt(hx2, hy2, r, 0, 1, 0, yaw, pitch)[:2], nose=on_ball(hx2, hy2, r, 0, -16, yaw, pitch)[:2],
                   chin=on_ball(hx2, hy2, r, 0, -62, yaw, pitch)[:2], mouth=on_ball(hx2, hy2, r, 0, -32, yaw, pitch)[:2],
                   eye_l=on_ball(hx2, hy2, r, 27, -2, yaw, pitch)[:2], eye_r=on_ball(hx2, hy2, r, -27, -2, yaw, pitch)[:2])
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out


# ====================================================================== THE DOG (a real black-and-tan farm dog, a 3D model painted per camera)
DOG_C = dict(black=PAL["dog_black"], black_hi=PAL["dog_black_hi"], tan=PAL["dog_tan"], tan_sh=PAL["dog_tan_sh"], white=PAL["dog_white"],
             eye=PAL["dog_eye"], nose="#141216", tongue="#d86a78", mouth="#3a1418", inner_ear="#8a5a48", sheen=(.15, .18, .27))
BODY_W = dict(thin_wet=.8, recovering=.9, fed0=1.0, fed8=1.08, fed15=1.15)

def dog_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 4.7, 2.3), f=2600.0, roll=0.0):
    """a camera that sees the dog (dog units: skull radius 1; dog frame x = the dog's LEFT, y up, z = its nose direction) from
    view_yaw (0 = in front of its face, 90 = at its left side: profile facing screen LEFT, -90: profile facing screen RIGHT, 180 = behind)
    and view_pitch (+ = from above), with the anchor point at screen (cx, cy) and px_per_unit pixels per unit there."""
    a, p_ = math.radians(view_yaw), math.radians(view_pitch)
    d = f / px_per_unit
    A = np.array(anchor, float)
    eye = A + d * np.array([math.sin(a) * math.cos(p_), math.sin(p_), math.cos(a) * math.cos(p_)])
    up = (0, 1, 0) if abs(view_pitch) < 89 else (0, 0, -1 if view_pitch > 0 else 1)
    return Cam(tuple(eye), tuple(A), up=up, f=f, cx=cx, cy=cy, roll=roll)

def _bend_pt(q, curve):
    """bend the body in the xz plane (curve + bends the rear toward the dog's LEFT): x += curve * z^2"""
    q = np.array(q, float); q[0] += curve * .12 * q[2] ** 2 * (1 if q[2] < 0 else -.6); return q

class Dog:
    """THE DOG. pose: stand | sit | lie | chin | guard | eat | snap | spin | side | push.
    body (DOG_BODY): thin_wet | recovering | fed0 | fed8 | fed15 (width, ribs, gloss, wet clumps).
    head_yaw (+ turns the face to ITS left), head_pitch (+ chin down), head_roll; ears: normal (left UP, right FOLDED) | forward | back
    (pinned) | plastered (wet) | perk (ears shooting up); eyes: open | half | closed | wide | whale | squint | up (rolled up at the lens);
    look (x, y) -1..1; lid 0..1 extra; pips (the tan brows): flat | up (pleading: inner ends up) | raised | one (inspector) | hard (inner
    ends down); mouth: closed | pant | joy (open, tongue out) | snarl | bite | eat | lick; lip 0..1 (front lip lifts off a tooth); jaw 0..1
    (open angle for bite/joy); tail: up | mid | down | tucked | ground | thump0/1/2 | a float angle; wag -1..1 (side swing); curve (spin
    bend); collar: none | strip (the torn red-check scarf strip)."""
    def __init__(self, pose="stand", body="fed15", collar="strip", head_yaw=0.0, head_pitch=0.0, head_roll=0.0, ears="normal", eyes="open",
                 look=(0, 0), lid=0.0, pips="flat", mouth="closed", lip=0.0, jaw=0.0, tail="up", wag=0.0, curve=0.0, seed=0, shiver=0.0,
                 tongue=None):
        self.pose, self.body, self.collar = pose, body, collar
        self.hy_, self.hp_, self.hr_ = head_yaw, head_pitch, head_roll
        self.ears, self.eyes, self.look, self.lid, self.pips = ears, eyes, look, lid, pips
        self.mouth, self.lip, self.jaw, self.tail_k, self.wag, self.curve, self.seed, self.shiver = mouth, lip, jaw, tail, wag, curve, seed, shiver
        self.tongue = tongue
        self.wid = BODY_W.get(body, 1.0)
        self.wet = body == "thin_wet"
        self.thin = body in ("thin_wet", "recovering")
        if self.wet and ears == "normal": self.ears = "plastered"
        self.build()

    # ---------------------------------------------------------------- the model by pose
    def build(self):
        P, w = self.pose, self.wid
        self.blobs = []; self.legs = []; self.feet = []
        self.hr = (.95, .86, .95)
        def leg(pts, rr): return dict(pts=[np.array(q_, float) for q_ in pts], r=rr)
        if P in ("stand", "eat", "snap", "spin", "push"):
            self.blobs = [((0, 3.0, 1.15), (1.0 * w, 1.15, 1.1), 0), ((0, 3.05, -.35), (.94 * w, 1.0 - (.08 if self.thin else 0), 1.6), 0),
                          ((0, 3.2, -1.85), (.86 * w, .95, .9), 0)]
            self.neck = ((0, 3.95, 1.75), (.6 * w + .06, .78, .72), -38)
            self.hc = np.array([0, 4.75, 2.4])
            self.legs = [leg([(.5, 2.6, 1.35), (.5, 1.55, 1.05), (.48, .22, 1.3)], (.36, .27, .22)),
                         leg([(-.5, 2.6, 1.35), (-.5, 1.55, 1.05), (-.48, .22, 1.3)], (.36, .27, .22)),
                         leg([(.56, 2.9, -1.95), (.6, 1.75, -1.45), (.52, .9, -2.3), (.5, .22, -2.1)], (.56, .36, .22, .2)),
                         leg([(-.56, 2.9, -1.95), (-.6, 1.75, -1.45), (-.52, .9, -2.3), (-.5, .22, -2.1)], (.56, .36, .22, .2))]
            self.chest = ((0, 2.75, 2.05), (.5, .75, .25))
            self.tail_base = np.array([0, 3.55, -2.55])
            if P == "eat" or P == "push":
                self.neck = ((0, 3.25, 2.05), (.6 * w + .06, .78, .72), -70)
                self.hc = np.array([0, 2.0, 2.75]) if P == "eat" else np.array([0, 1.7, 2.95])
                self.legs[0]["pts"][2] = np.array([.48, .22, 1.6]); self.legs[1]["pts"][2] = np.array([-.48, .22, 1.6])
            if P == "snap":
                self.blobs[0] = ((0, 3.2, 1.45), (1.0 * w, 1.15, 1.1), 0)
                self.neck = ((0, 4.2, 2.25), (.6 * w + .06, .8, .75), -52)
                self.hc = np.array([0, 4.95, 3.2])
                self.legs[0]["pts"] = [np.array(q_) for q_ in ((.5, 2.6, 1.6), (.52, 1.5, 1.9), (.5, .22, 2.0))]
                self.legs[1]["pts"] = [np.array(q_) for q_ in ((-.5, 2.6, 1.6), (-.5, 1.6, 1.4), (-.48, .22, 1.55))]
        elif P == "sit":
            self.blobs = [((0, 1.3, -1.0), (.98 * w, .95, 1.0), 0), ((0, 2.25, -.2), (.92 * w, 1.15, .95), 38), ((0, 3.1, .5), (1.0 * w, 1.1, .95), 0)]
            self.neck = ((0, 3.95, .95), (.6 * w + .06, .8, .66), -15)
            self.hc = np.array([0, 4.85, 1.4])
            self.legs = [leg([(.5, 2.6, .85), (.5, 1.5, .9), (.48, .22, 1.25)], (.34, .27, .22)),
                         leg([(-.5, 2.6, .85), (-.5, 1.5, .9), (-.48, .22, 1.25)], (.34, .27, .22)),
                         leg([(.72, 1.5, -.95), (.78, .95, .2), (.72, .35, -.7), (.62, .2, .25)], (.62, .4, .22, .2)),
                         leg([(-.72, 1.5, -.95), (-.78, .95, .2), (-.72, .35, -.7), (-.62, .2, .25)], (.62, .4, .22, .2))]
            self.chest = ((0, 2.85, 1.3), (.52, .85, .25))
            self.tail_base = np.array([0, .75, -1.85])
        elif P in ("lie", "chin", "guard", "side"):
            self.blobs = [((0, 1.12, -2.05), (.95 * w, 1.0, 1.0), 0), ((0, 1.2, -.6), (1.0 * w, 1.02 - (.08 if self.thin else 0), 1.5), 0),
                          ((0, 1.4, .8), (1.0 * w, 1.1, 1.0), 0)]
            self.neck = ((0, 2.25, 1.45), (.6 * w + .06, .8, .7), -22)
            self.hc = np.array([0, 3.1, 2.0])
            self.legs = [leg([(.5, .95, 1.2), (.5, .38, 1.55), (.46, .24, 3.0)], (.32, .26, .22)),
                         leg([(-.5, .95, 1.2), (-.5, .38, 1.55), (-.46, .24, 3.0)], (.32, .26, .22)),
                         leg([(.82, 1.0, -1.95), (.98, .55, -1.0), (.82, .22, -.35)], (.58, .36, .2)),
                         leg([(-.82, 1.0, -1.95), (-.98, .55, -1.0), (-.82, .22, -.35)], (.58, .36, .2))]
            self.chest = ((0, 1.25, 1.75), (.5, .7, .2))
            self.tail_base = np.array([0, 1.0, -2.95])
            if P == "chin":
                self.neck = ((0, 1.55, 2.0), (.6 * w + .08, .75, .75), -55)
                self.hc = np.array([0, 1.32, 2.75])
                self.legs[0]["pts"][2] = np.array([.42, .24, 3.35]); self.legs[1]["pts"][2] = np.array([-.42, .24, 3.35])
            if P == "guard":
                self.neck = ((0, 1.8, 1.85), (.6 * w + .08, .78, .75), -40)
                self.hc = np.array([0, 1.9, 2.6])
        else:
            raise ValueError(P)
        if self.curve:
            self.blobs = [(_bend_pt(c, self.curve), a, t) for c, a, t in self.blobs]
            for lg in self.legs: lg["pts"] = [_bend_pt(q_, self.curve) if q_[2] < 0 else q_ for q_ in lg["pts"]]
            self.tail_base = _bend_pt(self.tail_base, self.curve)
        if self.shiver:
            self.hc = self.hc + np.array([self.shiver * .05, 0, 0])
        self.tail = self._tail_pts()

    def _tail_pts(self):
        b = self.tail_base; t = self.tail_k
        if t == "up": d = [(0, .6, -.5), (0, 1.3, -.7), (.05, 1.9, -.5), (.1, 2.3, -.1)]
        elif t == "mid": d = [(0, .2, -.7), (0, .1, -1.4), (0, .2, -2.0), (0, .45, -2.4)]
        elif t == "down": d = [(0, -.5, -.35), (0, -1.2, -.45), (0, -1.9, -.4), (0, -2.4, -.25)]
        elif t == "tucked": d = [(0, -.5, -.1), (0, -1.1, .2), (0, -1.6, .55), (0, -1.9, .95)]
        elif t == "ground": d = [(.1, -.55, -.6), (.45, -.8, -1.2), (.95, -.8, -1.4), (1.5, -.8, -1.2)]
        elif str(t).startswith("thump"):
            k = {"thump0": 0.0, "thump1": .55, "thump2": 1.0}.get(t, 0.0)
            d = [(.15, -.3 + k * .5, -.6), (.6, -.6 + k * 1.1, -1.1), (1.1, -.75 + k * 1.6, -1.3), (1.6, -.78 + k * 2.0, -1.2)]
        else:
            ang = float(t); d = [(0, .5 * math.sin(math.radians(ang)), -.6), (0, 1.1 * math.sin(math.radians(ang)), -1.2), (0, 1.6 * math.sin(math.radians(ang)), -1.6),
                                 (0, 2.0 * math.sin(math.radians(ang)), -1.9)]
        pts = []
        for q_ in d:
            q_ = np.array(q_, float)
            if self.wag: q_ = _ry(q_, self.wag * 40)
            pts.append(b + q_)
        return [b] + pts

    # ---------------------------------------------------------------- geometry helpers
    def hrot(self, v):
        v = _rz(np.asarray(v, float), self.hr_); v = _rx(v, self.hp_); return _ry(v, self.hy_)
    def hpt(self, X, Y, Z, rad=1.0):
        ax, ay, az = self.hr
        return self.hc + self.hrot(np.array([X * ax, Y * ay, Z * az]) * rad)
    def lpt(self, X, Y, Z):
        """a head-local point in head units (not scaled by the skull axes)"""
        return self.hc + self.hrot(np.array([X, Y, Z], float))
    @staticmethod
    def fz(X, Y): return math.sqrt(max(0.0, 1 - X * X - Y * Y))

    # ---------------------------------------------------------------- paint
    def paint(self, pl, cam, L=(-.4, -.5, .75), rd=(1, -.3, 0), ink=10, rim=RIM, M=None, in_mouth=None, detail=1.0):
        """M: optional (origin, heading deg, scale[, roll deg]) placing the dog in a world. in_mouth(pl): drawn between the lower jaw and
        the upper muzzle (the farmer's hand in the bite, a bone)."""
        if M is None: M = ((0, 0, 0), 0.0, 1.0)
        O, hd, sc = np.array(M[0], float), M[1], M[2]
        roll = M[3] if len(M) > 3 else (82.0 if self.pose == "side" else 0.0)
        lift = .95 if (self.pose == "side") else 0.0
        def W_(q_):
            q_ = np.asarray(q_, float)
            if roll: q_ = _rz(q_, roll) + np.array([0, lift, 0])
            return O + _ry(q_, hd) * sc
        self._W = W_; self.cam = cam; self.sc = sc; self.L, self.rd, self.rim, self.ink = L, rd, rim, ink
        def depth(q_): return cam.depth(W_(q_))
        items = [(np.mean([depth(c) for c, _, _ in self.blobs] + [depth(self.neck[0])]) + .05 * sc, "trunk", None)]
        for i, lg in enumerate(self.legs):
            dd = np.mean([depth(q_) for q_ in lg["pts"]])
            items.append((dd, "leg", i))
        n = len(self.tail); h = n // 2 + 1
        items.append((np.mean([depth(q_) for q_ in self.tail[:h]]), "tail", (0, h)))
        items.append((np.mean([depth(q_) for q_ in self.tail[h - 1:]]), "tail", (h - 1, n)))
        items.append((depth(self.hc) - .4 * sc, "head", None))
        items.sort(key=lambda t: -t[0])
        self.masks = {}
        for _, kind, k in items:
            if kind == "trunk":
                self._trunk(pl)
                if self.collar == "strip" and depth(self.hc) < depth(self.neck[0]): self._collar(pl)
            elif kind == "leg": self._leg(pl, self.legs[k], k)
            elif kind == "tail": self._tail(pl, k)
            elif kind == "head":
                self._head(pl, in_mouth, detail)
                if self.collar == "strip" and depth(self.hc) >= depth(self.neck[0]): self._collar(pl)
        return self

    def _ell(self, C, axes, tilt=0.0, n=12):
        W_ = self._W
        ax = [_rx(np.array(v, float), tilt) for v in ((axes[0], 0, 0), (0, axes[1], 0), (0, 0, axes[2]))]
        Cw = W_(C); axw = [(W_(np.array(C) + a) - Cw) for a in ax]
        return ellipsoid_path(self.cam, Cw, axw, n=n)

    def _hell(self, C, axes, n=12):
        """an ellipsoid in head-local space (centre C head-local, axes along the head's own axes)"""
        W_ = self._W
        Cw = W_(self.lpt(*C))
        axw = [W_(self.lpt(*C) + self.hrot(np.array(v, float))) - Cw for v in ((axes[0], 0, 0), (0, axes[1], 0), (0, 0, axes[2]))]
        return ellipsoid_path(self.cam, Cw, axw, n=n)

    def S(self, q_): return self.cam.pt(self._W(q_))
    def px(self, q_, r): return self.cam.rad(self._W(q_), r * self.sc)
    def facing(self, q_, nrm):
        p_ = self._W(q_); n_ = self._W(np.asarray(q_) + np.asarray(nrm)) - p_
        return float(unit(n_) @ unit(self.cam.e - p_))

    def _coat(self, pl, m, alb, R=None, core=.06, rim_px=10, ink=None, smooth=.25, gloss=None):
        """the coat: form_alb + a cool blue sheen on the black (never brown) + the warm rim; wet = more gloss and a sheen streak"""
        L, rd, rim = self.L, self.rd, self.rim
        ink = self.ink if ink is None else ink
        n = D.dome(m, R, smooth)
        Lv = D.norm3(L)
        ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
        s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
        lit = alb * (1 - .75 * 0.32 + .75 * 0.5 * s)
        hard = D.smoothstep(core - .024, core + .024, ndl)[..., None]
        shadow = alb * np.array((.55, .5, .66), np.float32) * (0.85 + 0.25 * s)
        out = shadow * (1 - hard) + lit * hard
        dark = np.clip(1 - D.lum(alb) * 4.0, 0, 1)[..., None]
        g = (gloss if gloss is not None else (.55 if self.wet else (.42 if self.body == "fed15" else .34)))
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1)
        sheen = (D.smoothstep(.5, .95, sp) * .9 + D.smoothstep(-.2, .8, ndl) * .35)[..., None] * g
        out = out + np.array(DOG_C["sheen"], np.float32) * sheen * dark
        out = out + np.array((.025, .028, .04), np.float32) * dark        # never a dead black: a cool floor in the fur
        if rim is not None:
            rdv = D.norm3((rd[0], rd[1], 0) if len(rd) == 2 else rd)
            nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
            side = np.clip((n[..., 0] * rdv[0] + n[..., 1] * rdv[1]) / nl, 0, 1)
            dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
            band = np.exp(-(np.maximum(0, dd - ink * .5) / max(1.0, rim_px)) ** 2)
            r = (D.smoothstep(.15, .75, side) * band)[..., None] * .95
            out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
        pl.over_box(m, np.clip(out, 0, 1), m.a)
        if ink: ink_mask(pl, m, ink, INK_W)
        return m

    def _fur_edge(self, pl, m, n=40, ln=.16, col=None, seed=0, spiky=False):
        """short fur tufts breaking the silhouette (spiky wet clumps when wet)"""
        a = (m.a > .5).astype(np.uint8)
        cs, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        if not cs: return
        c = max(cs, key=len).reshape(-1, 2).astype(np.float32)
        if len(c) < 20: return
        r_ = np.random.default_rng(seed + self.seed)
        upx = self.px(self.hc, 1.0)
        L_ = ln * upx * (1.6 if spiky else 1.0)
        col = col or (mix(DOG_C["black"], "#5a5a6a", .35))
        cx, cy = c[:, 0].mean(), c[:, 1].mean()
        idx = r_.choice(len(c), size=min(n, len(c)), replace=False)
        for i in idx:
            x, y = c[i]; x += m.x0; y += m.y0
            j = (i + 3) % len(c); tx, ty = c[j] - c[i - 3]
            nn = math.hypot(tx, ty) + 1e-6; nx, ny = ty / nn, -tx / nn
            if (x - (cx + m.x0)) * nx + (y - (cy + m.y0)) * ny < 0: nx, ny = -nx, -ny
            if ny < -.6 and not spiky: continue          # tufts hang: no hair standing on the top line
            dl = L_ * r_.uniform(.5, 1.0)
            tip = (x + nx * dl * .7 + (0 if spiky else tx / nn * dl * .2), y + ny * dl * .7 + abs(ny) * dl * .3 * (1 if spiky else .5) + (dl * .35 if spiky else 0))
            pl.stroke([(x - nx * 2, y - ny * 2), tip], max(2, upx * (.07 if spiky else .05)), .6, mix(DOG_C["black"], "#000000", .2), taper=(0, .8))
            pl.stroke([(x - nx * 1, y - ny * 1), tip], max(1.5, upx * (.035 if spiky else .025)), .5, col, alpha=.7, taper=(0, .8))

    # ---------------------------------------------------------------- parts
    def _trunk(self, pl):
        cam = self.cam
        shapes = [self._ell(c, a, t) for c, a, t in self.blobs] + [self._ell(*self.neck)]
        path = D.path_union(*shapes)
        m = rast(path, pad=12)
        alb = Plane(); alb.rgb[:] = D.C(DOG_C["black"])
        c, a = self.chest
        Cw = self._W(c)
        if self.facing(c, (0, 0, 1)) > -.25:
            alb.flat(self._ell((c[0], c[1] - .1, c[2] - .05), (a[0] * 1.25, a[1] * 1.0, a[2] + .3)), DOG_C["tan"], blur=3)       # tan chest
            alb.flat(self._ell(c, a), DOG_C["white"], blur=2.5)                                                               # the WHITE blaze
            # the blaze's tip runs up as a narrow point
            tp = self.S((c[0], c[1] + a[1] * 1.25, c[2] - .05)); b1 = self.S((c[0] - a[0] * .4, c[1] + a[1] * .5, c[2])); b2 = self.S((c[0] + a[0] * .4, c[1] + a[1] * .5, c[2]))
            alb.flat(poly([b1, tp, b2]), DOG_C["white"], blur=2)
        # tan under the tail and at the hocks' root is on the legs; a faint tan at the elbows' fold
        self._coat(pl, m, m.crop_of(alb.rgb), R=None, core=.04, rim_px=12)
        mf = m.full()
        upx = self.px(self.hc, 1.0)
        if self.thin:   # ribs and hip bones as shadow ridges on the barrel side
            bc, ba, bt = self.blobs[1]
            side = 1 if self.facing(bc, (1, 0, 0)) > self.facing(bc, (-1, 0, 0)) else -1
            for k in range(5):
                z = bc[2] + ba[2] * (.55 - k * .22)
                pts = [self.S((side * ba[0] * math.cos(t) * .98, bc[1] + ba[1] * math.sin(t) * .95, z + .05 * math.sin(t * 2))) for t in np.linspace(-.9, .7, 7)]
                pl.stroke(pts, max(3, upx * .09), max(2, upx * .05), "#000000", alpha=.45, clip=mf, blur=2, taper=(.3, .4))
                pl.stroke([(x_ - upx * .05, y_ - upx * .04) for x_, y_ in pts], max(2, upx * .05), 1.5, "#6a6e84", alpha=.45, clip=mf, blur=1.5, taper=(.3, .4))
            hc_, ha, _ = self.blobs[0]
            hp = self.S((side * ha[0] * .6, hc_[1] + ha[1] * .55, hc_[2] - .1))
            pl.flat(ellipse(hp[0], hp[1], upx * .2, upx * .14), "#5a5e72", alpha=.5, clip=mf, blur=3)
        if self.wet: self._fur_edge(pl, m, n=70, seed=1, spiky=True)
        if self.wet:   # rain beads
            r_ = np.random.default_rng(7 + self.seed)
            ys, xs = np.nonzero(mf[::6, ::6] > .9)
            for i in r_.choice(len(xs), size=min(40, len(xs)), replace=False) if len(xs) else []:
                x_, y_ = xs[i] * 6, ys[i] * 6
                pl.flat(ellipse(x_, y_, upx * .03, upx * .04), "#cfe2f2", alpha=.75)
        self.masks["trunk"] = m

    def _leg(self, pl, lg, idx):
        cam = self.cam; pts = lg["pts"]; rr = lg["r"]
        shapes = []
        for i in range(len(pts) - 1):
            shapes.append(tube_path(cam, self._W(pts[i]), self._W(pts[i + 1]), rr[i] * self.sc, rr[i + 1] * self.sc))
        path = D.path_union(*shapes)
        m = rast(path, pad=8)
        alb = Plane(); alb.rgb[:] = D.C(DOG_C["black"])
        # tan from the elbow / stifle down; the left front leg (idx 0, the dog's LEFT) wears the WHITE sock
        k0 = 1 if len(pts) == 3 else 1
        a_ = self.S(pts[k0]); b_ = self.S(pts[-1])
        lw = self.px(pts[k0], rr[k0] * 2.2)
        tan_shape = D.taper_poly([(a_[0] * .7 + b_[0] * .3, a_[1] * .7 + b_[1] * .3), b_], lw * 1.4, lw * 1.4, taper=(.4, 0))
        alb.flat(tan_shape, DOG_C["tan"], blur=3)
        if idx == 0:
            alb.flat(D.taper_poly([(a_[0] * .35 + b_[0] * .65, a_[1] * .35 + b_[1] * .65), b_], lw * 1.4, lw * 1.4, taper=(.3, 0)), DOG_C["white"], blur=2)
        self._coat(pl, m, m.crop_of(alb.rgb), core=.06, rim_px=6, ink=self.ink * .9, smooth=.3)
        # the paw: an oval with two toe lines
        pr = self.px(pts[-1], rr[-1] * 1.35)
        dv = cam.sdir(self._W(pts[-2]), self._W(pts[-1]))
        ps = self.S(pts[-1])
        fwd = self.S(np.array(pts[-1]) + np.array([0, 0, .35]))
        fx_, fy_ = fwd[0] - ps[0], fwd[1] - ps[1]
        pw = ellipse(ps[0] + fx_ * .4, ps[1] + pr * .25 + fy_ * .4, pr * 1.15, pr * .72)
        col = DOG_C["white"] if idx == 0 else DOG_C["tan"]
        form(pl, pw, col, light=self.L, shade=mix(col, "#3a2030", .55), core=.12, grad=.6, rim=self.rim, rim_dir=self.rd, rim_px=4, ink=self.ink * .8, R=pr * .8)
        for sg in (-.35, .35):
            pl.stroke([(ps[0] + fx_ * .7 + sg * pr, ps[1] + pr * .2 + fy_ * .7), (ps[0] + fx_ * .45 + sg * pr * .8, ps[1] + pr * .55 + fy_ * .45)], max(2, pr * .1), 1,
                      INK_W, alpha=.8, taper=(.2, .4))
        self.masks["leg%d" % idx] = m
        self.paws = getattr(self, "paws", {}); self.paws[idx] = (ps[0] + fx_ * .4, ps[1] + pr * .25 + fy_ * .4)

    def _tail(self, pl, rng_):
        i0, i1 = rng_
        pts_w = [self._W(q_) for q_ in self.tail[i0:i1]]
        n_all = len(self.tail)
        sp = [self.cam.pt(q_) for q_ in pts_w]
        widths = [self.cam.rad(q_, (.3 - .14 * ((i0 + j) / max(1, n_all - 1))) * self.sc) for j, q_ in enumerate(pts_w)]
        if len(sp) < 2: return
        tp = D.taper_poly(sp, widths[0] * 2, widths[-1] * 2 * (1.25 if not self.wet else .8), taper=(0, .35 if i1 == n_all else 0))
        m = rast(tp, pad=8)
        alb = Plane(); alb.rgb[:] = D.C(DOG_C["black"])
        if i0 == 0:
            alb.flat(ellipse(sp[0][0], sp[0][1], widths[0] * 1.3, widths[0] * 1.3), DOG_C["tan"], alpha=.8, blur=4)    # tan under the tail root
        self._coat(pl, m, m.crop_of(alb.rgb), core=.06, rim_px=6, ink=self.ink * .85, smooth=.3)
        if i1 == n_all and self.wet: self._fur_edge(pl, m, n=14, ln=.2, seed=5, spiky=True)

    def _collar(self, pl):
        """the torn red-check scarf strip tied round the neck: a band where the neck meets the head, a knot and two short ends"""
        nc, na, nt = self.neck
        top = np.array(nc, float) + _rx(np.array([0, na[1] * .55, 0]), nt)
        ax = unit(self.hc - np.array(nc, float))
        u = unit(np.cross(ax, np.array([1.0, 0, 0]))) if abs(ax[0]) < .9 else unit(np.cross(ax, np.array([0, 1.0, 0])))
        v = unit(np.cross(ax, u))
        R_ = na[0] * 1.08
        ring = [top + (u * math.cos(t) + v * math.sin(t)) * R_ * np.array([1, .95, 1]) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
        vis = []
        for q_ in ring:
            vis.append(self.facing(q_, q_ - top) > -.05)
        # longest run of visible points
        best, cur = [], []
        for i in range(80):
            j = i % 40
            if vis[j]: cur.append(j)
            else:
                if len(cur) > len(best): best = cur
                cur = []
            if len(cur) >= 40: break
        if len(cur) > len(best): best = cur
        if len(best) < 4: return
        pts = [self.S(ring[j]) for j in best[:40]]
        bw = self.px(top, .34)
        band = D.taper_poly(pts, bw, bw, taper=(.06, .06), n=60)
        cloth_form(pl, band, self.L, self.rd, pts[len(pts) // 2], 20, max(4, bw * .55), ink=max(2, self.ink * .7), rim=self.rim, R=bw * .4,
                   wet=.6 if self.wet else 0.0)
        # the knot on the dog's left side with two short frayed ends
        kn = top + u * R_ * 1.02
        if self.facing(kn, kn - top) > 0:
            kp = self.S(kn); kr = self.px(kn, .22)
            cloth_form(pl, ellipse(kp[0], kp[1], kr, kr * .85), self.L, self.rd, kp, 30, max(4, bw * .5), ink=max(2, self.ink * .7), rim=self.rim, R=kr * .6)
            for sg in (-1, 1):
                e = D.taper_poly([kp, (kp[0] + sg * kr * .9, kp[1] + kr * 1.4), (kp[0] + sg * kr * 1.1, kp[1] + kr * 2.2)], kr * .9, kr * .6, taper=(0, .2))
                cloth_form(pl, e, self.L, self.rd, kp, 10, max(4, bw * .5), ink=max(2, self.ink * .6), rim=self.rim, R=kr * .3)
        self.collar_pt = self.S(top)

    def _ear(self, pl, side, which):
        """side +1 = the dog's LEFT ear (UP), -1 = the RIGHT ear (FOLDED over at two thirds)"""
        e = self.ears; sg = side
        bf = np.array((sg * .28, .84, .34)); bb = np.array((sg * .84, .44, -.4))
        if e == "back": tip = np.array((sg * .85, .7, -1.35))
        elif e == "plastered": tip = np.array((sg * 1.2, -.3, -.3))
        else:
            h = 1.98 if e == "perk" else 1.85
            tip = np.array((sg * (.95 if e != "forward" else .82), h, .05 + (.28 if e == "forward" else 0)))
        folded = side < 0 and e not in ("back", "plastered")
        if folded:
            k = .62 if e != "perk" else .75
            A = bf + (tip - bf) * k; B = bb + (tip - bb) * k
            P3 = [bf, A, B, bb]
        else:
            P3 = [bf, (bf + tip) / 2 + np.array((sg * .04, 0, 0)), tip, (bb + tip) / 2 + np.array((sg * .1, 0, 0)), bb]
        sp = [self.S(self.hpt(*q_)) for q_ in P3]
        ear = spline(sp, t=.35) if not folded else poly(sp)
        m = rast(ear, pad=6)
        alb = Plane(); alb.rgb[:] = D.C(DOG_C["black"])
        Wt = self._W(self.hpt(*tip)); Wf = self._W(self.hpt(*bf)); Wb = self._W(self.hpt(*bb))
        e_n = np.cross(Wt - Wf, Wb - Wf) * (-sg)
        inner_vis = float(unit(e_n) @ unit(self.cam.e - Wt)) > .05
        if inner_vis and e not in ("back", "plastered"):
            c_ = np.mean(sp, axis=0)
            alb.flat(poly([(c_[0] + (q_[0] - c_[0]) * .55, c_[1] + (q_[1] - c_[1]) * .55 + 3) for q_ in sp]), DOG_C["inner_ear"], blur=3)
        self._coat(pl, m, m.crop_of(alb.rgb), core=.08, rim_px=6, ink=self.ink * .9, smooth=.3)
        if folded:   # the flap folded forward and down over the ear's own face, its back (black) lit at the crease
            apex = (A + B) / 2 + np.array((sg * .12, -.55, .42))
            fs = [self.S(self.hpt(*q_)) for q_ in (A, B, apex)]
            fm = rast(spline(fs, t=.45), pad=6)
            alb2 = Plane(); alb2.rgb[:] = D.C(mix(DOG_C["black"], "#2a2a34", .3))
            self._coat(pl, fm, fm.crop_of(alb2.rgb), core=.1, rim_px=5, ink=self.ink * .85, smooth=.3)
            pl.stroke([fs[0], fs[1]], max(2, self.ink * .45), max(2, self.ink * .45), "#6a6a80", alpha=.75, taper=(.2, .2))
        self.masks["ear%d" % side] = m

    def _head(self, pl, in_mouth=None, detail=1.0):
        cam = self.cam; W_ = self._W
        upx = self.px(self.hc, 1.0)
        # which ears are behind the skull
        ears_behind, ears_front = [], []
        for side in (1, -1):
            b = self.hpt(side * .64, .64, -.07)
            (ears_behind if self.facing(b, self.hrot(np.array([0, 0, 1.0]))) < -.05 and False else ears_behind).append(side)
        # draw both ears before the skull (the skull covers their roots); the near ear again after if its tip is over the face
        for side in (1, -1): self._ear(pl, side, "back")
        jaw_open = self.jaw if self.mouth in ("bite", "joy", "snarl", "pant", "eat", "lick") else 0.0
        if self.mouth in ("joy",) and jaw_open == 0: jaw_open = .55
        if self.mouth == "pant" and jaw_open == 0: jaw_open = .35
        if self.mouth == "lick" and jaw_open == 0: jaw_open = .3
        # skull + cheeks + muzzle (upper) + lower jaw
        skull = self._hell((0, 0, 0), (self.hr[0], self.hr[1], self.hr[2]), n=14)
        cheeks = [self._hell((sg * .5, -.3, .3), (.48, .45, .5)) for sg in (-1, 1)]
        muz_c = (0, -.3, 1.0); muz_a = (.46, .36, .72)
        muzzle = self._hell(muz_c, muz_a)
        jaw_ang = 34 * jaw_open
        def jaw_pt(X, Y, Z):
            # the lower jaw rotates down about a hinge under the ear
            v = np.array([X, Y, Z], float) - np.array([0, -.45, -.1])
            v = _rx(v, jaw_ang) + np.array([0, -.45, -.1])
            return v
        jc = jaw_pt(0, -.62, .85)
        jawW = W_(self.lpt(*jc))
        jax = [W_(self.lpt(*jc) + self.hrot(_rx(np.array(v, float), jaw_ang))) - jawW for v in ((.36, 0, 0), (0, .2, 0), (0, 0, .62))]
        jaw = ellipsoid_path(cam, jawW, jax, n=12)
        path = D.path_union(skull, *cheeks, muzzle, jaw)
        m = rast(path, pad=10)
        alb = Plane(); alb.rgb[:] = D.C(DOG_C["black"])
        # TAN: the lower muzzle and lips, the chin/jaw, the cheek spots, and the two eyebrow PIPS
        alb.flat(self._hell((0, -.44, 1.02), (.5, .26, .74)), DOG_C["tan"], blur=2.5)
        alb.flat(jaw, DOG_C["tan"], blur=2)
        for sg in (-1, 1):
            if self.facing(self.lpt(sg * .45, -.22, .62), self.hrot(np.array([sg * .6, -.1, .8]))) > -.2:
                alb.flat(self._hell((sg * .46, -.25, .6), (.22, .17, .2)), DOG_C["tan"], blur=2.5)
        pip_pts = {}
        for sg in (-1, 1):
            mood = self.pips
            inner_up = {"up": .1, "flat": 0, "raised": .08, "hard": -.08, "one": (.16 if sg > 0 else 0)}.get(mood, 0)
            outer_up = {"up": -.03, "flat": 0, "raised": .08, "hard": .04, "one": (.06 if sg > 0 else 0)}.get(mood, 0)
            pi = (sg * .2, .44 + inner_up); po = (sg * .5, .4 + outer_up)
            q1 = self.hpt(pi[0], pi[1], self.fz(pi[0] / self.hr[0] * .95, pi[1] * .95) * 1.01)
            q2 = self.hpt(po[0], po[1], self.fz(po[0] / self.hr[0] * .95, po[1] * .95) * 1.01)
            if self.facing(q1, self.hrot(np.array([sg * .3, .5, .8]))) < .02: continue
            a2, b2 = self.S(q1), self.S(q2)
            pw = upx * .2
            alb.stroke([a2, b2], pw, pw * .8, DOG_C["tan"], taper=(.45, .45), blur=1.2)
            pip_pts[sg] = (a2, b2)
        self._coat(pl, m, m.crop_of(alb.rgb), core=.04, rim_px=9, smooth=.25)
        hm = m.full()
        if self.wet: self._fur_edge(pl, m, n=40, ln=.12, seed=3, spiky=True)
        # the nose (a glossy black rounded triangle at the muzzle tip) and the nose bridge line
        nose_c = (0, -.12, 1.68)
        nf = self.facing(self.lpt(*nose_c), self.hrot(np.array([0, .2, 1.0])))
        ns = self.S(self.lpt(*nose_c)); nr = self.px(self.lpt(*nose_c), .2)
        nose_shape = self._hell(nose_c, (.22, .15, .14))
        nose_vis = self.facing(self.lpt(*nose_c), self.hrot(np.array([0, 0, 1.0]))) > -.45
        if nose_vis: form(pl, nose_shape, DOG_C["nose"], light=self.L, shade="#000000", core=.1, grad=.7, rim="#8a8aa0", rim_dir=(0, -1), rim_px=3,
             spec=(.55, 18), ink=max(2, self.ink * .6), R=nr * .7)
        if nf > .25 and nose_vis:
            for sg in (-1, 1):
                nn = self.S(self.lpt(sg * .09, -.15, 1.78))
                pl.flat(ellipse(nn[0], nn[1], nr * .2, nr * .13), "#000000", alpha=.9)
        # mouth line: from under the nose, the philtrum, and the lip line back to the corner
        mouth_pts = {}
        for sg in (-1, 1):
            a_ = self.lpt(0, -.3, 1.62); b_ = self.lpt(sg * .2, -.46, 1.4); c_ = self.lpt(sg * .38, -.5, .78)
            if self.facing(b_, self.hrot(np.array([sg * .7, -.2, .6]))) > -.1:
                pl.stroke([self.S(a_), self.S(b_), self.S(c_)], max(2, upx * .045), max(1.5, upx * .025), INK_W, alpha=.9, taper=(.1, .6))
                mouth_pts[sg] = self.S(c_)
        # an open mouth: the dark inside, teeth, tongue
        if jaw_open > .05:
            up_l = [self.lpt(sg * .3, -.48, z) for sg, z in ((-1, .7), (0, 1.55), (1, .7))]
            lo_l = [self.lpt(*jaw_pt(sg * .28, -.62, z)) for sg, z in ((1, .7), (0, 1.38), (-1, .7))]
            mo = spline([self.S(q_) for q_ in up_l + lo_l], t=.7)
            pl.flat(mo, DOG_C["mouth"], clip=hm)
            mm_ = rast(mo).full() * hm
            if self.mouth in ("joy", "pant", "lick") or self.tongue:
                t0 = self.S(self.lpt(*jaw_pt(0, -.55, 1.0))); t1 = self.S(self.lpt(*jaw_pt(0, -.62, 1.42)))
                hang = upx * (.42 if self.mouth == "joy" else .18)
                tc = (t1[0], t1[1] + hang * .55)
                tg = spline([(t0[0] - upx * .16, t0[1]), (t1[0] - upx * .17, t1[1]), (tc[0] - upx * .15, tc[1] + hang * .35), (tc[0], tc[1] + hang * .55),
                             (tc[0] + upx * .15, tc[1] + hang * .35), (t1[0] + upx * .17, t1[1]), (t0[0] + upx * .16, t0[1])], t=.7)
                form(pl, tg, DOG_C["tongue"], light=self.L, shade="#8a3040", core=.1, grad=.7, ink=max(2, self.ink * .6), R=upx * .15, spec=(.25, 12))
                pl.stroke([t1, (tc[0], tc[1] + hang * .3)], max(2, upx * .025), 1, "#8a3040", alpha=.7, taper=(.2, .5))
            if self.mouth in ("bite", "snarl", "joy") or self.lip > .3:
                for sg in (-1, 1):   # canines
                    tq = self.S(self.lpt(sg * .2, -.5, 1.35))
                    pl.flat(poly([(tq[0] - upx * .05, tq[1] - upx * .02), (tq[0] + upx * .05, tq[1] - upx * .02), (tq[0], tq[1] + upx * .16)]), "#f6f0e4", clip=mm_)
            pl.ink(mo, max(2, upx * .04), INK_W, clip=np.clip(hm * 1.0, 0, 1))
            if in_mouth is not None:
                in_mouth(pl)
                # the upper muzzle back over what is in the mouth
                um = self._hell((0, -.22, 1.02), (.46, .3, .7))
                ua = rast(um, pad=8)
                alb2 = Plane(); alb2.rgb[:] = D.C(DOG_C["black"])
                alb2.flat(self._hell((0, -.42, 1.02), (.5, .18, .74)), DOG_C["tan"], blur=2)
                self._coat(pl, ua, ua.crop_of(alb2.rgb), core=.05, rim_px=7, smooth=.25)
                form(pl, nose_shape, DOG_C["nose"], light=self.L, shade="#000000", core=.1, grad=.7, rim="#8a8aa0", rim_dir=(0, -1), rim_px=3,
                     spec=(.55, 18), ink=max(2, self.ink * .6), R=nr * .7)
        elif self.lip > .05 or self.mouth == "snarl":
            # the WARNING: the front lip lifts a crack off one tooth
            lk = max(self.lip, .6 if self.mouth == "snarl" else 0)
            sg = 1 if self.facing(self.lpt(.3, -.45, 1.2), self.hrot(np.array([.8, 0, .5]))) > self.facing(self.lpt(-.3, -.45, 1.2), self.hrot(np.array([-.8, 0, .5]))) else -1
            a_ = self.S(self.lpt(sg * .1, -.42, 1.52)); b_ = self.S(self.lpt(sg * .3, -.42, 1.22))
            gap = spline([(a_[0], a_[1]), (b_[0], b_[1]), (b_[0], b_[1] + upx * .12 * lk), (a_[0], a_[1] + upx * .1 * lk)], t=.6)
            pl.flat(gap, "#4a1820", clip=hm)
            tq = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
            pl.flat(poly([(tq[0] - upx * .05, tq[1]), (tq[0] + upx * .05, tq[1]), (tq[0], tq[1] + upx * .17 * lk + upx * .03)]), "#f6f0e4")
            pl.stroke([a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 - upx * .05 * lk), b_], max(2, upx * .045), max(2, upx * .03), INK_W, taper=(.2, .2))
            for k in range(3):   # wrinkles on the muzzle top
                w0 = self.S(self.lpt(sg * (.05 + k * .08), -.1 + k * .02, 1.3 - k * .12)); w1 = self.S(self.lpt(sg * (.18 + k * .08), -.16, 1.2 - k * .12))
                pl.stroke([w0, w1], max(2, upx * .03), 1, "#5a5a70", alpha=.7, taper=(.2, .4))
        # EYES: amber with a dark pupil and a catchlight; lids in the coat; whale eye shows the white
        eye_c = {}
        for sg in (-1, 1):
            ex, ey = sg * .36, .12
            q_ = self.hpt(ex, ey, self.fz(ex / self.hr[0] * .95, ey) * .99)
            fv = self.facing(q_, self.hrot(np.array([sg * .35, .1, .9])))
            if fv < .06: continue
            ring = []
            for t in np.linspace(0, 2 * math.pi, 26, endpoint=False):
                X = ex + .19 * math.cos(t); Y = ey + .15 * math.sin(t) + sg * .03 * math.cos(t)
                ring.append(self.S(self.hpt(X, Y, self.fz(X / self.hr[0] * .95, Y) * 1.0)))
            eye = spline(ring, t=.8)
            em = rast(eye).full()
            cx_, cy_ = self.S(q_)
            sx_ = np.ptp([r_[0] for r_ in ring]) / 2; sy_ = np.ptp([r_[1] for r_ in ring]) / 2
            eye_c[sg] = (cx_, cy_)
            if self.eyes in ("closed", "squint"):
                bendk = 1 if self.eyes == "closed" else -1
                lp = [self.S(self.hpt(ex + .2 * u, ey - .01 + .04 * (1 - u * u) * bendk, self.fz((ex + .17 * u) / self.hr[0] * .95, ey) * 1.01)) for u in (-1, -.5, 0, .5, 1)]
                pl.stroke(lp, max(3, upx * .05), max(2, upx * .03), "#7a6a70" if True else INK_W, taper=(.25, .25))
                pl.stroke([(x_, y_ - 1.5) for x_, y_ in lp], max(2, upx * .03), 1.2, "#0a0a0e", taper=(.25, .25))
                continue
            whale = self.eyes == "whale"
            pl.flat(ellipse(cx_, cy_, sx_ * 1.12, sy_ * 1.12), "#2a2026")                  # the dark eye rim (fur-lined)
            if whale:
                pl.flat(eye, "#f2ece6", clip=em)
            else:
                pl.flat(eye, DOG_C["eye"])
            lx, ly = self.look
            if self.eyes == "up": ly = -1.0
            if whale: lx = lx - sg * .8
            px_, py_ = cx_ + lx * sx_ * .45, cy_ + ly * sy_ * .35
            if whale:
                iris = ellipse(px_, py_, sx_ * .72, sy_ * .9)
                pl.flat(iris, DOG_C["eye"], clip=em)
            pl.grad(ellipse(px_, py_, sx_ * (.72 if whale else 1.0), sy_ * (.9 if whale else 1.0)), [(0, "#7a4a1a"), (.55, DOG_C["eye"]), (1, "#f0c070")],
                    (px_, py_ - sy_), (px_, py_ + sy_), clip=em)
            pr_ = .55 if self.eyes == "wide" else .46
            pl.flat(ellipse(px_, py_, sx_ * pr_, sy_ * pr_ * 1.05), "#0c0a0c", clip=em)
            pl.flat(ellipse(px_ - sx_ * .28, py_ - sy_ * .32, sx_ * .2, sy_ * .22), "#ffffff", clip=em)        # the catchlight
            pl.flat(ellipse(px_ + sx_ * .22, py_ + sy_ * .28, sx_ * .08, sy_ * .08), "#ffffff", alpha=.6, clip=em)
            lid = {"open": .05, "half": .5, "wide": 0.0, "whale": .12, "up": .18}.get(self.eyes, .05) + self.lid
            if lid > 0:
                yl = cy_ - sy_ + 2 * sy_ * min(lid, .95)
                tilt = {"up": sg * .25, "hard": -sg * .3}.get(self.pips, 0.0) * sy_
                lidp = poly([(cx_ - sx_ * 2, yl - sy_ * 4 - tilt), (cx_ + sx_ * 2, yl - sy_ * 4 + tilt), (cx_ + sx_ * 2, yl + tilt), (cx_ - sx_ * 2, yl - tilt)])
                pl.flat(lidp, mix(DOG_C["black"], "#3a3a48", .35), clip=em)
                pl.stroke([(cx_ - sx_ * 1.05, yl - tilt), (cx_, yl - sy_ * .06), (cx_ + sx_ * 1.05, yl + tilt)], max(2, upx * .04), max(2, upx * .04), "#0a080a",
                          clip=rast(ellipse(cx_, cy_, sx_ * 1.3, sy_ * 1.6)).full(), taper=(.15, .15))
            pl.ink(eye, max(2, upx * .035), "#0a080a")
        self.eye_pts = eye_c
        # the up ear again if its tip crosses the face area in a turned view (draw order fix): skipped, ears sit behind the brow line
        self.masks["head"] = m
        self.head_px = upx
        hs = self.S(self.hc)
        self.anch = dict(head=hs, nose=ns, mouth=mouth_pts.get(1, ns), chin=self.S(self.lpt(*jaw_pt(0, -.8, 1.0))),
                         eye_l=eye_c.get(1), eye_r=eye_c.get(-1), crown=self.S(self.hpt(0, 1.0, 0)), pips=pip_pts)

def dog(p, x, y, s, yaw=0.0, pitch=0.0, L=(-.4, -.5, .75), rd=(1, -.3), body="fed15", collar="strip", pose="stand", at="head", ink=None,
        rim=RIM, in_mouth=None, f=2600.0, roll=0.0, **kw):
    """THE DOG painted into Plane p. (x, y): where the anchor lands on screen (at='head' the skull centre, 'chest', 'feet' (the ground under
    the chest), or a dog-frame point); s: pixels per dog unit there (skull radius = 1 unit: s 100 = a head about 200 px wide);
    yaw/pitch: the VIEW (0 = his face to the lens, -90 = profile facing screen RIGHT, 90 = facing LEFT, 180 = from behind; pitch + from
    above). kw -> Dog(...) (pose, head_yaw, head_pitch, ears, eyes, look, lid, pips, mouth, lip, jaw, tail, wag, curve, shiver).
    Returns dict(head, nose, mouth, chin, eye_l, eye_r, crown, chest, paws, collar, mask (full-frame alpha of the dog alone), px, cam, dog)."""
    d = Dog(pose=pose, body=body, collar=collar, **kw)
    if isinstance(at, str):
        anchor = {"head": tuple(d.hc), "chest": tuple(d.chest[0]), "feet": (d.chest[0][0], 0.0, d.chest[0][2])}[at]
    else: anchor = at
    cam = dog_cam(yaw, pitch, x, y, s, anchor=anchor, f=f, roll=roll)
    ink = ink if ink is not None else max(3.0, min(12.0, s * .09))
    q = Plane()
    d.paint(q, cam, L=L, rd=rd, ink=ink, rim=rim, in_mouth=in_mouth)
    over(p, q)
    out = dict(d.anch)
    hp = d.head_px
    out.update(chest=cam.pt(d.chest[0]), paws=getattr(d, "paws", {}), collar=getattr(d, "collar_pt", None), mask=q.a, px=s, cam=cam, dog=d,
               eyes=[e_ for e_ in (d.anch.get("eye_l"), d.anch.get("eye_r")) if e_ is not None])
    out["head"] = (d.anch["head"][0], d.anch["head"][1], hp)
    return out


# ====================================================================== THE DINNER SET (screen-space props: x, y = centre of the base/rim, w = width px, el = how much of the top we see 0..1)
BOWL_STATES = ("bread", "strip", "chop", "steak", "empty", "bone", "stew", "scraps")

def _oval(x, y, w, el, n=48): return ellipse(x, y, w / 2, max(2.0, w / 2 * el), n=n)

def meat_strip(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=4, rim=RIM, curl=.4):
    """a thin strip of meat (a strip off his own supper), s = length px"""
    pts = [(x + math.cos(math.radians(ang)) * s * (t - .5) - math.sin(math.radians(ang)) * s * .12 * math.sin(t * math.pi * 2) * curl,
            y + math.sin(math.radians(ang)) * s * (t - .5) + math.cos(math.radians(ang)) * s * .12 * math.sin(t * math.pi * 2) * curl) for t in np.linspace(0, 1, 7)]
    sh = D.taper_poly(pts, s * .2, s * .14, taper=(.15, .2))
    form(p, sh, PAL["meat"], light=L, shade="#6a1e28", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s * .06, spec=(.3, 10))
    p.stroke(pts[1:-1], s * .04, s * .03, PAL["meat_fat"], alpha=.8, taper=(.3, .3))
    return sh

def chop(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=4, rim=RIM, sprig=True):
    """a lamb chop with its bone handle and a sprig of rosemary; s = length px"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R_(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    eye = spline([R_(-s * .45, 0), R_(-s * .3, -s * .28), R_(0, -s * .3), R_(s * .12, -s * .12), R_(s * .08, s * .12), R_(-s * .2, s * .24), R_(-s * .42, s * .14)], t=.8)
    bone_ = D.taper_poly([R_(s * .05, -s * .02), R_(s * .5, -s * .05)], s * .1, s * .08, taper=(0, 0))
    form(p, bone_, PAL["bone"], light=L, shade=PAL["bone_sh"], core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=s * .04)
    form(p, eye, "#8a4a36", light=L, shade="#4a2018", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s * .12, spec=(.25, 10))
    p.stroke([R_(-s * .42, -s * .05), R_(-s * .25, -s * .22), R_(0, -s * .24)], s * .06, s * .04, PAL["meat_fat"], alpha=.85, taper=(.2, .2))
    for k in range(3):   # grill marks
        p.stroke([R_(-s * (.34 - k * .12), -s * .16), R_(-s * (.22 - k * .12), s * .12)], s * .03, s * .03, "#2a1410", alpha=.6, taper=(.2, .2))
    if sprig:
        sp = [R_(-s * .1, -s * .1 - k * 0) for k in range(1)]
        st = [R_(-s * .35 + t * s * .5, -s * .02 - t * s * .1) for t in np.linspace(0, 1, 5)]
        p.stroke(st, max(2, s * .02), max(1.5, s * .015), "#3a4a2a", taper=(.1, .3))
        for i, (qx, qy) in enumerate(st[:-1]):
            for sg in (-1, 1):
                p.stroke([(qx, qy), (qx + s * .03, qy + sg * s * .08)], max(2, s * .025), 1.5, "#4a7a3a", taper=(.1, .6))
    return eye

def steak(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=4, rim=RIM, steam=0.0, f=0):
    """a thick steak, seared, fat edge; steam 0..1 rises on f"""
    sh = spline([(x - s * .5, y), (x - s * .32, y - s * .26), (x + s * .1, y - s * .3), (x + s * .48, y - s * .12), (x + s * .4, y + s * .18),
                 (x - s * .05, y + s * .24), (x - s * .42, y + s * .16)], t=.8)
    form(p, sh, "#7a3a2a", light=L, shade="#3a1410", core=.1, grad=.75, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=s * .15, spec=(.35, 14))
    p.stroke([(x - s * .46, y - s * .04), (x - s * .3, y - s * .24), (x + s * .1, y - s * .27)], s * .06, s * .05, PAL["meat_fat"], alpha=.85, taper=(.2, .3))
    for k in range(4):
        p.stroke([(x - s * (.3 - k * .17), y - s * .2), (x - s * (.16 - k * .17), y + s * .14)], s * .035, s * .035, "#2a100a", alpha=.65, taper=(.2, .2))
    if steam > 0: steam_puffs(p, x, y - s * .25, s * .5, steam, f)
    return sh

def steam_puffs(p, x, y, h, k=1.0, f=0, n=3):
    """soft rising steam wisps, drawn on twos"""
    ff = (f // 2) * 2
    for i in range(n):
        ph = ((ff * .012 + i / n) % 1.0)
        yy = y - ph * h * 1.6; xx = x + (i - (n - 1) / 2) * h * .25 + math.sin(ph * 6 + i) * h * .12
        a = k * .55 * math.sin(ph * math.pi)
        pts = [(xx + math.sin(t * 5 + i) * h * .08, yy - t * h * .5) for t in np.linspace(0, 1, 6)]
        p.stroke(pts, h * .12, h * .2, PAL["steam"], alpha=a, blur=h * .06, taper=(.4, .4))

def bone(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=4, rim=RIM, raw=True):
    """the RAW LARGE KNUCKLE BONE (never cooked, never small): s = length px. A thick sawn shaft: one end the big double knuckle,
    the other end cut flat showing the marrow ring; raw red meat and white sinew still on it."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R_(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    shaft = spline([R_(-s * .42, -s * .12), R_(-s * .1, -s * .1), R_(s * .2, -s * .14), R_(s * .2, s * .14), R_(-s * .1, s * .1), R_(-s * .42, s * .13)], t=.5)
    knob = D.path_union(ellipse(*R_(s * .3, -s * .1), s * .2, s * .17, rot=ang), ellipse(*R_(s * .32, s * .11), s * .19, s * .16, rot=ang),
                        ellipse(*R_(s * .44, 0), s * .1, s * .14, rot=ang))
    shp = D.path_union(shaft, knob)
    form(p, shp, PAL["bone"], light=L, shade=PAL["bone_sh"], core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=s * .1)
    mm = rast(shp).full()
    p.stroke([R_(s * .3, -s * .02), R_(s * .44, s * .0)], max(2, s * .02), 1, PAL["bone_sh"], alpha=.8, clip=mm, taper=(.2, .4))   # the knuckle groove
    # the sawn end: an oval face, the marrow inside
    ce = R_(-s * .42, 0)
    face_ = ellipse(ce[0], ce[1], s * .06, s * .13, rot=ang)
    form(p, face_, "#f4ead8", light=L, shade="#c8b490", core=.2, grad=.4, ink=ink * .8, R=s * .03)
    p.flat(ellipse(ce[0], ce[1], s * .035, s * .08, rot=ang), "#b8484e")
    if raw:
        meat = spline([R_(-s * .3, -s * .13), R_(-s * .05, -s * .16), R_(s * .16, -s * .12), R_(s * .12, s * .02), R_(-s * .08, s * .06), R_(-s * .28, s * .02)], t=.8)
        form(p, meat, PAL["bone_raw"], light=L, shade="#6a1e28", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=s * .06, spec=(.35, 12), clip=mm)
        p.stroke([R_(-s * .22, -s * .1), R_(s * .05, -s * .12)], s * .035, s * .025, PAL["meat_fat"], alpha=.85, clip=mm, taper=(.2, .3))
        p.stroke([R_(-s * .15, s * .02), R_(s * .06, -s * .02)], s * .025, s * .02, "#8a2a34", alpha=.7, clip=mm, taper=(.2, .3))
        p.flat(ellipse(*R_(s * .2, s * .12), s * .06, s * .035, rot=ang), PAL["bone_raw"], alpha=.8, clip=mm)
    return shp

def bread(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=4, rim=RIM, n=3, seed=0):
    r_ = np.random.default_rng(seed); out = []
    for i in range(n):
        cx = x + (i - (n - 1) / 2) * s * .32 + r_.uniform(-.05, .05) * s; cy = y + r_.uniform(-.06, .06) * s
        sh = spline([(cx - s * .17, cy + s * .08), (cx - s * .14, cy - s * .1), (cx + s * .04, cy - s * .16), (cx + s * .17, cy - s * .04), (cx + s * .12, cy + s * .1)], t=.8)
        form(p, sh, PAL["bread"], light=L, shade="#8a5a2e", core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=s * .06)
        p.stroke([(cx - s * .08, cy - s * .02), (cx + s * .06, cy - s * .06)], max(1.5, s * .02), 1, "#f0d8a8", alpha=.7)
        out.append(sh)
    return out

def bowl(p, x, y, w, el=.32, state="empty", L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, steam=0.0, f=0, tilt=0.0, food_k=1.0):
    """THE BOWL: chipped white enamel, a blue rim, the chip at 2 o'clock on the rim. (x, y) = rim centre; w = rim width px; el = rim
    ellipse height / width (0.15 side-on .. 1 top-down). state: bread | strip | chop | steak | empty | bone | stew | scraps.
    Returns dict(rim=(x, y), base=(x, y_base), mask, inner=(x, y)) - draw the dog's nose / tongue after it."""
    ink = ink if ink is not None else max(3, w * .022)
    h = w * .34 * (1 - el * .6)
    rx, ry = w / 2, max(2, w / 2 * el)
    bx, by = x, y + h
    q = Plane()
    body = D.path_union(_oval(x, y, w, el), poly([(x - rx, y), (x + rx, y), (bx + rx * .72, by), (bx - rx * .72, by)]), _oval(bx, by, w * .72, el))
    m = form(q, body, PAL["bowl_enamel"], light=L, shade="#8a8a9a", core=.1, grad=.75, rim=rim, rim_dir=rd, rim_px=max(4, w * .03), ink=ink, R=w * .2)
    mf = m.full()
    # the blue rim band (outer lip)
    q.stroke([(x - rx * math.cos(t), y + ry * math.sin(t)) for t in np.linspace(0, math.pi, 30)], w * .045, w * .045, PAL["bowl_rim"], clip=mf, taper=(0, 0))
    # chips and wear on the outside: dark iron showing through
    r_ = np.random.default_rng(3)
    for k in range(4):
        t = r_.uniform(.2, .9); xx = x + (t - .5) * w * .8; yy = y + h * r_.uniform(.3, .8)
        q.flat(ellipse(xx, yy, w * .012, w * .009), PAL["bowl_chip"], alpha=.6, clip=mf)
    # inside
    inner = _oval(x, y + ry * .06, w * .9, el)
    q.grad(inner, [(0, "#b8b4b4"), (.5, "#d8d4ce"), (1, "#f4f0e8")], (x, y - ry), (x, y + ry))
    q.stroke([(x - rx * .9 * math.cos(t), y - ry * .9 * math.sin(t)) for t in np.linspace(0, math.pi, 30)], w * .04, w * .04, PAL["bowl_rim"], taper=(0, 0))
    q.ink(_oval(x, y, w, el), max(2, ink * .8), INK_W)
    # THE CHIP at 2 o'clock on the rim: a bite out of the blue, black iron inside
    t2 = math.radians(-30)
    cxp, cyp = x + rx * math.cos(t2), y + ry * math.sin(t2)
    q.flat(ellipse(cxp, cyp, w * .045, w * .03), PAL["bowl_chip"])
    q.flat(ellipse(cxp - w * .008, cyp + w * .005, w * .028, w * .016), "#4a4248")
    im = rast(inner).full()
    fy = y + ry * .1
    s = w * .55 * food_k
    if state == "bread": bread(q, x, fy, s, L=L, rd=rd, ink=ink * .8, rim=rim)
    elif state == "strip": meat_strip(q, x, fy, s * .9, ang=-8, L=L, rd=rd, ink=ink * .8, rim=rim)
    elif state == "chop": chop(q, x, fy, s * 1.0, ang=-10, L=L, rd=rd, ink=ink * .8, rim=rim)
    elif state == "steak": steak(q, x, fy - s * .05, s * 1.05, L=L, rd=rd, ink=ink * .8, rim=rim)
    elif state == "bone": bone(q, x, fy - s * .1, s * 1.25, ang=-12, L=L, rd=rd, ink=ink * .8, rim=rim)
    elif state == "stew":
        q.flat(_oval(x, y + ry * .15, w * .82, el), "#8a4a26", clip=im)
        for k in range(6):
            xx = x + r_.uniform(-.3, .3) * w; yy = y + r_.uniform(-.3, .4) * ry
            form(q, ellipse(xx, yy, w * .05, w * .04), "#c87a3a", light=L, shade="#6a3a1a", ink=0, R=w * .02)
    elif state == "scraps":
        for k in range(3):
            q.flat(ellipse(x + r_.uniform(-.25, .25) * w, y + r_.uniform(-.2, .3) * ry, w * .03, w * .02), "#8a5a3a")
    elif state == "empty":   # licked clean: a shine
        q.add(_oval(x - w * .1, y + ry * .1, w * .35, el * .5), (.25, .22, .2), alpha=.6, blur=w * .03, clip=im)
    if steam > 0: steam_puffs(q, x, y - ry * .2, w * .5, steam, f)
    over(p, q)
    return dict(rim=(x, y), base=(bx, by), mask=q.a, inner=(x, y + ry * .1))

def crate(p, x, y, w, h=None, el=.3, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, top=True):
    """an upturned wooden crate used as a table: (x, y) = centre of its top face, w = width px. Slats, gaps, a hand hole."""
    ink = ink if ink is not None else max(3, w * .014)
    h = h if h is not None else w * .55
    d = w * .5 * el
    q = Plane()
    front = poly([(x - w / 2, y + d / 2), (x + w / 2, y + d / 2), (x + w / 2, y + d / 2 + h), (x - w / 2, y + d / 2 + h)])
    m = form(q, front, PAL["crate"], light=L, shade=PAL["crate_sh"], core=.2, grad=.5, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=w * .1, flat=.6)
    mf = m.full()
    for k in range(1, 4):   # slat gaps
        yy = y + d / 2 + h * k / 4
        q.stroke([(x - w / 2, yy), (x + w / 2, yy)], max(2, h * .04), max(2, h * .04), "#2a1a10", alpha=.85, clip=mf, taper=(0, 0))
    for sg in (-1, 1):   # corner posts
        q.flat(poly([(x + sg * w / 2, y + d / 2), (x + sg * (w / 2 - w * .07), y + d / 2), (x + sg * (w / 2 - w * .07), y + d / 2 + h), (x + sg * w / 2, y + d / 2 + h)]),
               mix(PAL["crate"], "#000000", .2), clip=mf)
    q.flat(ellipse(x, y + d / 2 + h * .2, w * .09, h * .05), "#1a100a", clip=mf)   # hand hole
    for k in range(6):  # wood grain
        yy = y + d / 2 + h * (k + .5) / 6
        q.stroke([(x - w * .4, yy + 2), (x + w * .4, yy - 2)], 1.5, 1.5, mix(PAL["crate"], "#3a2010", .5), alpha=.35, clip=mf, taper=(.2, .2))
    if top and el > .02:
        tp = poly([(x - w / 2, y + d / 2), (x - w / 2 + d * .0, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2)])
        tm = form(q, tp, mix(PAL["crate"], "#f0d8b0", .2), light=L, shade=PAL["crate_sh"], core=.0, grad=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=w * .1, flat=.8)
        for k in range(1, 4):
            xx = x - w / 2 + w * k / 4
            q.stroke([(xx, y - d / 2), (xx, y + d / 2)], max(2, w * .01), max(2, w * .01), "#3a2010", alpha=.7, clip=tm.full(), taper=(0, 0))
    over(p, q)
    return dict(top=(x, y), bottom=y + d / 2 + h, mask=q.a)

def cloth(p, x, y, w, el=.3, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, drop=None):
    """the blue-check cloth laid over the crate top, two corners hanging down the front"""
    ink = ink if ink is not None else max(3, w * .012)
    d = w * .5 * el; drop = drop if drop is not None else w * .28
    sh = spline([(x - w * .55, y - d * .6), (x + w * .55, y - d * .6), (x + w * .58, y + d * .5), (x + w * .5, y + d / 2 + drop), (x + w * .2, y + d / 2 + drop * .55),
                 (x, y + d / 2 + drop * .9), (x - w * .22, y + d / 2 + drop * .5), (x - w * .52, y + d / 2 + drop * 1.05), (x - w * .58, y + d * .5)], t=.45)
    cloth_form(p, sh, L, rd, (x, y), 0, max(6, w * .07), a=PAL["cloth_blue"], b=PAL["cloth_white"], ink=ink, rim=rim, R=w * .05)
    return sh

def basin(p, x, y, w, lift=0.0, tilt=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, held=False, lifted=None):
    """the TIN BASIN used as a serving cover (cloche), upturned. (x, y) = centre of its rim when resting; lift 0..1 raises it (1 = a
    basin's height + a half above); tilt deg tips it (the flourish). Returns dict(rim=(x, y), top=(x, y), handle=(x, y))."""
    ink = ink if ink is not None else max(3, w * .016)
    if lifted is not None: lift = lifted
    hh = w * .42
    y0 = y - lift * hh * 1.5
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def R_(u, v): return (x + u * ca - v * sa, y0 + u * sa + v * ca)
    dome_ = spline([R_(-w / 2, 0), R_(-w * .46, -hh * .55), R_(-w * .3, -hh * .92), R_(0, -hh), R_(w * .3, -hh * .92), R_(w * .46, -hh * .55), R_(w / 2, 0),
                    R_(w * .3, hh * .06), R_(0, hh * .08), R_(-w * .3, hh * .06)], t=.6)
    q = Plane()
    m = form(q, dome_, PAL["basin"], light=L, shade=PAL["basin_sh"], core=.15, grad=.85, rim=rim, rim_dir=rd, rim_px=max(5, w * .03), ink=ink, R=w * .25,
             spec=(.8, 30))
    mf = m.full()
    q.stroke([R_(-w * .3, -hh * .75), R_(-w * .1, -hh * .9)], w * .04, w * .02, PAL["basin_hi"], alpha=.9, clip=mf, taper=(.3, .3))
    q.stroke([R_(-w * .5, 0), R_(-w * .25, hh * .07), R_(w * .25, hh * .07), R_(w * .5, 0)], w * .03, w * .03, mix(PAL["basin"], "#ffffff", .3), alpha=.8, clip=mf, taper=(0, 0))
    for k in range(3):   # dents
        dx_ = (k - 1) * w * .22
        q.multiply(ellipse(*R_(dx_, -hh * (.5 + .1 * k)), w * .05, w * .03), (.7, .7, .75), alpha=.6, blur=3, clip=mf)
    # the knob handle on top
    kn = R_(0, -hh * 1.06)
    form(q, ellipse(kn[0], kn[1], w * .06, w * .035), "#4a4a50", light=L, shade="#1a1a20", ink=ink * .8, R=w * .02, rim=rim, rim_dir=rd, rim_px=3)
    over(p, q)
    return dict(rim=R_(0, 0), top=R_(0, -hh), handle=kn, mask=q.a)

def stack(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, el=.28):
    """the dinner set stacked away: the crate, the cloth folded on it, the bowl, the basin on top. (x, y) = ground point under the crate."""
    h = w * .55
    c_ = crate(p, x, y - h - w * .5 * el / 2, w, h=h, el=el, L=L, rd=rd, ink=ink, rim=rim)
    ty = c_["top"][1]
    # folded cloth: a squared pad
    fc = poly([(x - w * .38, ty - w * .02), (x + w * .3, ty - w * .04), (x + w * .34, ty + w * .06), (x - w * .36, ty + w * .08)])
    cloth_form(p, fc, L, rd, (x, ty), 0, max(5, w * .06), a=PAL["cloth_blue"], b=PAL["cloth_white"], ink=ink or 3, rim=rim, R=w * .03)
    bowl(p, x - w * .06, ty - w * .05, w * .5, el=.3, state="empty", L=L, rd=rd, ink=ink, rim=rim)
    basin(p, x + w * .02, ty - w * .02, w * .58, lift=.0, tilt=-6, L=L, rd=rd, ink=ink, rim=rim)
    return dict(top=(x, ty - w * .3))

def plate(p, x, y, w, el=.3, food="stew", L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, steam=0.0, f=0):
    """the farmer's own supper plate (on the step). food: stew | bread_onion | bread | empty"""
    ink = ink if ink is not None else max(2, w * .02)
    q = Plane()
    form(q, _oval(x, y, w, el), "#e8e2d6", light=L, shade="#9a96a0", core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=w * .08)
    q.ink(_oval(x, y, w * .7, el), max(1.5, ink * .5), "#8a8a96", alpha=.6)
    if food == "stew":
        form(q, _oval(x, y, w * .62, el * .9), "#8a4a26", light=L, shade="#4a2010", ink=0, R=w * .05)
        r_ = np.random.default_rng(2)
        for k in range(5): form(q, ellipse(x + r_.uniform(-.2, .2) * w, y + r_.uniform(-.1, .1) * w * el, w * .05, w * .035), "#c87a3a", light=L, shade="#6a3a1a", ink=0, R=w * .02)
        bread(q, x + w * .3, y - w * .02, w * .45, L=L, rd=rd, ink=ink, rim=rim, n=1, seed=4)
    elif food == "bread_onion":
        bread(q, x - w * .1, y, w * .5, L=L, rd=rd, ink=ink, rim=rim, n=2, seed=5)
        form(q, ellipse(x + w * .22, y - w * .02, w * .1, w * .08), "#d8b8d0", light=L, shade="#8a5a7a", ink=ink, R=w * .03, rim=rim, rim_dir=rd, rim_px=2)
    elif food == "bread":
        bread(q, x, y, w * .5, L=L, rd=rd, ink=ink, rim=rim, n=1, seed=6)
    if steam > 0: steam_puffs(q, x, y - w * .1, w * .4, steam, f)
    over(p, q)
    return dict(c=(x, y), mask=q.a)

def tiffin(p, x, y, w, tiers=3, full=None, open=False, contents=None, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, el=.25, handle=True):
    """the stainless steel tiffin carrier, tiers 1..5 stacked, the side clips and the carry handle. (x, y) = centre of the base;
    w = width px; full: list of bools per tier (outside they look the same; an empty top tier shows bare steel when open). open: the lid
    off, the top tier's contents showing (contents: str or a per-tier tuple, the last is shown: stew | rice | dal | chop | bread | empty)."""
    ink = ink if ink is not None else max(3, w * .02)
    tiers = int(max(1, min(TIFFIN_MAX, tiers)))
    th = w * .42; ry = w / 2 * el
    q = Plane()
    ys = []
    for i in range(tiers):
        yb = y - i * th; yt = yb - th
        sh = D.path_union(_oval(x, yb, w, el), poly([(x - w / 2, yb), (x - w / 2, yt), (x + w / 2, yt), (x + w / 2, yb)]))
        m = form(q, sh, PAL["tiffin_steel"], light=L, shade=PAL["tiffin_sh"], core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=w * .18, spec=(.9, 26))
        mf = m.full()
        q.stroke([(x - w * .32, yt + th * .15), (x - w * .32, yb - th * .1)], w * .05, w * .05, PAL["tiffin_hi"], alpha=.85, clip=mf, taper=(.2, .2))
        q.stroke([(x - w / 2, yt + th * .2), (x + w / 2, yt + th * .2)], max(2, w * .012), max(2, w * .012), mix(PAL["tiffin_sh"], "#000000", .3), alpha=.6, clip=mf, taper=(0, 0))
        ys.append((yb, yt))
    ytop = y - tiers * th
    if open:
        q.flat(_oval(x, ytop, w, el), mix(PAL["tiffin_sh"], "#000000", .3))
        im = rast(_oval(x, ytop + ry * .1, w * .9, el)).full()
        c = contents or "stew"
        if isinstance(c, (tuple, list)): c = c[-1] if c else "empty"
        if full is not None and not list(full)[-1]: c = "empty"
        colc = {"stew": "#8a4a26", "rice": "#f0ead8", "dal": "#d8a030", "chop": "#8a4a36", "bread": PAL["bread"], "empty": "#6a6e76"}.get(c, "#8a4a26")
        q.flat(_oval(x, ytop + ry * .15, w * .86, el), colc, clip=im)
        q.ink(_oval(x, ytop, w, el), max(2, ink * .8), INK_W)
    else:
        lid = D.path_union(_oval(x, ytop, w * 1.02, el), _oval(x, ytop - w * .06, w * .7, el))
        form(q, lid, PAL["tiffin_steel"], light=L, shade=PAL["tiffin_sh"], core=.1, grad=.85, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=w * .2, spec=(.9, 26))
    if handle:   # the side bars and the carry handle over the top
        for sg in (-1, 1):
            q.stroke([(x + sg * w * .53, y - th * .3), (x + sg * w * .53, ytop - w * .1)], max(3, w * .035), max(3, w * .035), PAL["tiffin_sh"], taper=(0, 0))
            q.stroke([(x + sg * w * .53, y - th * .3), (x + sg * w * .53, ytop - w * .1)], max(2, w * .012), max(2, w * .012), PAL["tiffin_hi"], alpha=.7, taper=(0, 0))
        hp = [(x - w * .53, ytop - w * .1), (x - w * .4, ytop - w * .45), (x + w * .4, ytop - w * .45), (x + w * .53, ytop - w * .1)]
        q.stroke(hp, max(4, w * .045), max(4, w * .045), PAL["tiffin_sh"], taper=(0, 0))
        q.stroke(hp, max(2, w * .015), max(2, w * .015), PAL["tiffin_hi"], alpha=.7, taper=(0, 0))
    over(p, q)
    return dict(top=(x, ytop), handle=(x, ytop - w * .45), mask=q.a, tiers=ys)


# ====================================================================== rain (screen space, on twos)
def rain_layer(f, k=1.0, ang=12.0, n=220, seed=0, col=None, length=(50, 120), box=(0, 0, W, H), near=True):
    """falling rain as a Plane: streaks that move on twos. k scales the density/alpha. add it with D.compose or over()."""
    ff = (f // 2) * 2
    r_ = np.random.default_rng(seed)
    pl = Plane()
    col = col or PAL["rain_streak"]
    x0, y0, x1, y1 = box
    for i in range(int(n * k)):
        X = r_.uniform(x0 - 200, x1 + 200); Y0 = r_.uniform(y0, y1); sp = r_.uniform(60, 110); L_ = r_.uniform(*length)
        y = (Y0 + ff * sp) % (y1 - y0 + 300) + y0 - 150
        x = X - (y - y0) * math.tan(math.radians(ang))
        w_ = r_.uniform(1.2, 2.6) if near else r_.uniform(.8, 1.6)
        pl.stroke([(x, y), (x - math.sin(math.radians(ang)) * L_, y + math.cos(math.radians(ang)) * L_)], w_, w_ * .6, col,
                  alpha=r_.uniform(.25, .6) * min(1, k), taper=(.3, .3))
    return pl

def splashes(pl, f, y0, y1, n=30, seed=1, col=None):
    """little rain splashes on a wet floor band (y0..y1), on twos"""
    ff = (f // 2)
    r_ = np.random.default_rng(seed + ff)
    col = col or PAL["rain_streak"]
    for i in range(n):
        x = r_.uniform(0, W); y = r_.uniform(y0, y1); s = (y - y0) / max(1, y1 - y0) * 10 + 4
        pl.stroke([(x - s, y), (x - s * .4, y - s * .7)], 1.5, 1, col, alpha=.5, taper=(.2, .5))
        pl.stroke([(x + s, y), (x + s * .4, y - s * .7)], 1.5, 1, col, alpha=.5, taper=(.2, .5))
        pl.ink(ellipse(x, y, s * .8, s * .2), 1.2, col, alpha=.35)


# ====================================================================== the mesh (front layer for shots behind the run's wire)
def mesh_screen(pl, shape, cell=34, ang=0.0, col=None, w=2.2, alpha=.85, hi=None, rd=(1, -.3), clip=None, wobble=0.0):
    """a square wire mesh over a screen shape (the run's fence, seen close): dark wire with a warm highlight on the light side."""
    col = col or PAL["yard_mesh"]; hi = hi or "#ffcf8a"
    m = rast(shape, pad=2); mf = m.full() if clip is None else m.full() * clip
    x0, y0, x1, y1 = m.box
    D_ = max(x1 - x0, y1 - y0) * 1.5
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    for k in range(-int(D_ / cell), int(D_ / cell) + 1):
        for (ux, uy) in ((ca, sa), (-sa, ca)):
            px_, py_ = cx + (-uy) * k * cell, cy + ux * k * cell
            a = (px_ - ux * D_, py_ - uy * D_); b = (px_ + ux * D_, py_ + uy * D_)
            pl.stroke([a, b], w, w, col, alpha=alpha, clip=mf, taper=(0, 0))
            pl.stroke([(a[0] + rd[0] * w * .4, a[1] + rd[1] * w * .4), (b[0] + rd[0] * w * .4, b[1] + rd[1] * w * .4)], w * .45, w * .45, hi, alpha=alpha * .55, clip=mf, taper=(0, 0))
    return m


def meat(p, x, y, s, kind="strip", **kw):
    """the meat by kind: strip (a strip off his own supper) | chop (with a sprig) | steak | bone (the RAW large knuckle bone)"""
    return {"strip": meat_strip, "chop": chop, "steak": steak, "bone": bone}[kind](p, x, y, s, **kw)


# ====================================================================== THE FARMYARD (ONE 3D layout; figures go on in screen space)
def _clip_near(cpts, near=.05):
    out = []; n = len(cpts)
    for i in range(n):
        a, b = cpts[i], cpts[(i + 1) % n]
        ia, ib = a[2] >= near, b[2] >= near
        if ia: out.append(a)
        if ia != ib:
            t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
    return out

def _noise2(x, z, seed=0, scale=1.0):
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    x = x / scale; z = z / scale
    i, j = np.floor(x), np.floor(z); fx, fz = x - i, z - j
    ux, uz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
    a, b, c, d = h(i, j), h(i + 1, j), h(i, j + 1), h(i + 1, j + 1)
    return a + (b - a) * ux + (c - a) * uz + (a - b - c + d) * ux * uz

class YCam(Cam):
    """the yard's camera: world +x is screen RIGHT when looking north (+z)."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        super().__init__(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll)
        self.r = -self.r

# the yard in metres. North = +z. The house along the north (front wall z = HOUSE_Z, facing south), its door and lamp; the dog's RUN in
# the middle of the yard south of the house (gate in the run's NORTH side, facing the door step); the kennel in the run's south-west
# corner; the low stone wall on the south edge; fields and trees beyond; the dusk sun sets in the south-west (behind the run, seen from the step).
HOUSE_Z, HOUSE_X, EAVES_Y, RIDGE_Y = 6.0, (-4.5, 3.6), 2.7, 4.3
DOOR = (.75, 1.65, 0.0, 2.05)               # x0, x1, y0, y1 on the front wall
LAMP = (1.2, 2.4, HOUSE_Z - .16)            # the door lamp (bracket lantern) over the door
WINDOW = (-2.4, -1.1, .95, 1.9)
STEP = (.55, 1.85, 0.0, .24, HOUSE_Z - .55, HOUSE_Z)      # x0, x1, y0, y1, z0, z1
RUN = (-1.8, 1.6, 0.0, 2.4)                 # x0, x1, z0, z1 (the run's fence posts; gate in the north side)
RUN_H = 1.15
GATE = (.25, 1.15)                           # gate span on the north side (z = RUN[3])
KENNEL = (-1.7, -.6, .1, 1.05, .78, 1.18)   # x0, x1, z0, z1, wall height, ridge height (door on its north face)
YWALL_Z = -2.4
YARD_SUN = {   # direction TO the sun (south-west, low), sky (top, low), sun colour + strength, ambient, lamp k, rain, night
    "dusk_violet": dict(sky=("#2e2c5e", "#c4849a"), sun=(1.0, .62, .55), sun_k=.55, amb=(.42, .4, .58), lamp=1.0, rain=0, night=0, glow="#ffb48a"),
    "rain_dusk":   dict(sky=("#3a4458", "#8a92a0"), sun=(.8, .82, .9), sun_k=.18, amb=(.42, .46, .56), lamp=.9, rain=1, night=0, glow="#d8dce0"),
    "rain_night":  dict(sky=("#0e1220", "#283244"), sun=(.4, .45, .6), sun_k=.05, amb=(.18, .2, .3), lamp=1.0, rain=1, night=1, glow="#5a6a86"),
    "day_gold":    dict(sky=("#6a94c4", "#f4dcae"), sun=(1.0, .86, .6), sun_k=.9, amb=(.72, .7, .74), lamp=0.0, rain=0, night=0, glow="#fff0c8"),
    "dusk_amber":  dict(sky=("#3e4478", "#f0a050"), sun=(1.0, .7, .4), sun_k=.7, amb=(.5, .44, .5), lamp=.75, rain=0, night=0, glow="#ffc070"),
    "dusk_rose":   dict(sky=("#3a3a6e", "#e08a90"), sun=(1.0, .66, .62), sun_k=.6, amb=(.46, .42, .56), lamp=.85, rain=0, night=0, glow="#ffb0a0"),
    "night_moon":  dict(sky=("#0a1024", "#2a3658"), sun=(.55, .62, .85), sun_k=.12, amb=(.2, .24, .38), lamp=.0, rain=0, night=1, glow="#8a9ac8"),
    "dusk_cool":   dict(sky=("#1e2850", "#5a6a96"), sun=(.7, .74, .95), sun_k=.25, amb=(.3, .32, .48), lamp=1.0, rain=0, night=0, glow="#a8b4d8"),
}
YARD_SUN_W = unit(np.array([-.55, .16, -1.0]))     # the low sun in the south-west

class Farmyard:
    """THE FARMYARD as ONE 3D layout. Farmyard.cam(name) -> YCam for YARD_CAMS; Farmyard().render(cam, tod, ...) -> dict(img (H, W, 3)
    before the light pass, occl (H, W) everything that is not sky, pts {name: (x, y)} screen points (lamp, door, step, gate, gate_top,
    kennel_door, run_c, window, sun), L (a light dict for light_pass: the lamp core glow, sky glow, haze), lamp_xy, sun_xy, cam).
    Light states: YARD_TOD. Options: lamp=None (the tod's own) or 0..1; gate 0..1 open; door 0..1 open (warm light spill); skip names
    ('run', 'kennel', 'house', 'wall', or a run side 'south' | 'west' | 'east' | 'north_w' | 'north_e' | 'gate'). Rain: the ground goes
    wet (lamp reflections); add rain_layer(f) yourself (it moves). Also returned: run = (rgb premultiplied, alpha) of the run alone (posts,
    mesh, gate, kennel) BEFORE the light pass, to lay over a figure that stands inside / behind it; ground_depth (H, W) metres to the
    ground (inf elsewhere); lamp_xy (the projected lamp: the source point for its glow; L['core'] already holds it)."""
    CAMS = {
        # name: (eye, target, f)  -- the run is between the house (north) and the sunset (south-west)
        "KEN_IN_LOW":    ((.3, .42, .43), (.31, -.06, 5.41), 1296.0),       # inside the run, low by the kennel, through the gate to the step and lamp
        "DOG_MESH":      ((.35, .55, 3.35), (-.3, .45, .6), 1300.0),         # outside the gate, close at dog-head height, into the run (sunset beyond)
        "SNAP_PROFILE":  ((2.6, .6, 2.9), (-1.0, .35, 2.6), 1100.0),         # side-on along the gate line, low: the kennel floor dark behind
        "GATE_TWO":      ((1.6, 1.25, 4.9), (-.2, .85, 1.2), 950.0),         # from the step side: farmer near, the run and dog beyond, the sunset sky
        "YARD_HIGH":     ((1.23, 6.79, -2.09), (.19, 3.22, 1.25), 1290.0),           # high from the south-east over the run: door right, kennel lower left
        "STEP_HIGH":     ((1.2, 3.2, 3.6), (1.2, .1, 5.6), 900.0),           # high, down onto the step
        "COLLAR_CLOSE":  ((.6, .8, 3.4), (.2, .6, 1.6), 1500.0),             # close on the dog at the gate
        "STEP_PARCEL":   ((2.4, 1.1, 3.2), (1.1, .5, 5.7), 1000.0),          # the step with something on it, the door behind
        "EVENING_LOCK":  ((3.02, .45, 1.52), (.95, -.32, 6.01), 913.0),           # the evening lock: kneeling farmer right, dog left, the step and lamp beyond
        "FLOOR_BOWL":    ((2.77, .28, 1.55), (1.82, -.7, 6.36), 720.0),            # floor level at the bowl, the step and lamp beyond
        "YARD_SET":      ((3.6, 1.6, .6), (.2, .7, 5.0), 800.0),             # wide: the set laid out between the run and the step
        "OTS_DOG_GATE":  ((.3, .5, 1.6), (.4, 1.0, 5.8), 950.0),             # over the dog's shoulder inside the gate, toward the step
        "LIP_ECU":       ((.5, .45, 3.0), (.2, .4, 1.8), 1800.0),            # extreme close on the dog's lip
        "OTS_FARMER_HIGH": ((1.0, 2.1, 4.6), (.0, .2, 1.8), 950.0),          # over the farmer's shoulder, high, down into the run
        "RUN_LOW_NIGHT": ((-1.2, .3, .4), (1.6, .9, 5.0), 820.0),            # low in the run at night toward the dark house
        "HEAD_TOP":      ((.3, 2.6, 2.9), (.3, 0.0, 2.2), 1100.0),           # straight down on a head at the gate
        "BUBBLE_MED":    ((2.4, 1.3, 2.0), (.0, 1.0, 5.5), 1000.0),          # medium on the farmer at the step, room for a thought
        "POV_EVENING":   ((.3, .45, 1.2), (1.2, .7, 5.8), 900.0),            # the dog's eye view from the run toward the step at evening
        "CRATE_SIDE":    ((2.8, .7, 3.6), (.6, .5, 3.2), 1100.0),            # side-on to the crate table
        "STEP_LOW":      ((2.0, .35, 3.4), (1.0, .6, 6.0), 900.0),           # low toward the step
        "BOWL_CLOSE":    ((1.2, .9, 2.9), (1.0, .1, 3.6), 1300.0),           # close down into the bowl
    }

    @staticmethod
    def cam(name, cx=540.0, cy=960.0):
        e, t, f = Farmyard.CAMS[name]
        return YCam(e, t, f=f, cx=cx, cy=cy)

    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        return YCam(eye, target, f=f, cx=cx, cy=cy, roll=roll)

    def __init__(self, seed=3):
        self.seed = seed

    # ---------------------------------------------------------------- shading
    def _k(self, P, n):
        """the light on a surface at world P with normal n: ambient + the low sun + the lamp (warm, falls off)"""
        S = self.S
        sun = max(0.0, float(np.dot(unit(n), YARD_SUN_W))) * S["sun_k"]
        k = np.array(S["amb"], np.float32) + np.array(S["sun"], np.float32) * sun * .9
        if self.lamp > 0:
            d = np.array(LAMP) - np.asarray(P, float); dist = np.linalg.norm(d)
            ll = max(0.0, float(np.dot(unit(n), d / (dist + 1e-6)))) * self.lamp * 2.2 / (1 + dist * dist * .35)
            k = k + np.array(D.C(PAL["yard_lamp"]), np.float32) * ll
        return k

    def _poly(self, cam, P):
        cp = _clip_near([cam.cam(q) for q in P])
        if len(cp) < 3: return None
        return [(float(cam.cx - cam.f * c[0] / c[2] * -1), float(cam.cy - cam.f * c[1] / c[2])) for c in cp]

    def _face(self, pl, cam, P, col, n, ink=2.5, alpha=1.0, clip=None, both=False, lit=None):
        q = self._poly(cam, P)
        if q is None: return None
        c0 = np.mean(np.array(P, float), axis=0)
        if np.dot(np.array(n, float), cam.e - c0) <= 0:
            if not both: return None
            n = -np.array(n, float)
        k = self._k(c0, n) if lit is None else lit
        colv = np.clip(np.array(D.C(col), np.float32) * k, 0, 1)
        shp = poly(q)
        m = pl.flat(shp, tuple(colv), alpha=alpha, clip=clip)
        if ink: pl.ink(shp, ink, mix(col, "#1a1014", .8), alpha=.85 * alpha, clip=clip)
        return shp

    def _box(self, pl, cam, x0, x1, y0, y1, z0, z1, col, ink=2.5, top=None):
        faces = [([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, -1)), ([(x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1)], (0, 0, 1)),
                 ([(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)], (-1, 0, 0)), ([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], (1, 0, 0)),
                 ([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, 1, 0))]
        faces.sort(key=lambda f_: -np.linalg.norm(np.mean(np.array(f_[0]), axis=0) - cam.e))
        for P, n in faces: self._face(pl, cam, P, top if (n[1] == 1 and top is not None) else col, n, ink=ink)

    def _post(self, pl, cam, x, z, h, r=.06, col="#6a4e36"):
        self._box(pl, cam, x - r, x + r, 0, h, z - r, z + r, col, ink=2)

    def _line(self, pl, cam, A, B, w, col, alpha=1.0, clip=None):
        ca, cb = cam.cam(A), cam.cam(B)
        if ca[2] < .05 and cb[2] < .05: return
        if ca[2] < .05: t = (.05 - ca[2]) / (cb[2] - ca[2]); A = np.array(A) + (np.array(B) - np.array(A)) * t
        if cb[2] < .05: t = (.05 - cb[2]) / (ca[2] - cb[2]); B = np.array(B) + (np.array(A) - np.array(B)) * t
        pl.stroke([cam.pt(A), cam.pt(B)], max(1.0, cam.rad(A, w)), max(1.0, cam.rad(B, w)), col, alpha=alpha, clip=clip, taper=(0, 0))

    # ---------------------------------------------------------------- render
    def render(self, cam, tod="dusk_violet", lamp=None, gate=0.0, door=0.0, skip=(), wet=None):
        S = dict(YARD_SUN[tod]); self.S = S; self.tod = tod
        self.lamp = S["lamp"] if lamp is None else lamp
        rain = S["rain"] if wet is None else wet
        e = cam.e
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        dirs = cam.fwd[None, None, :] + cam.r[None, None, :] * dx[..., None] + cam.u[None, None, :] * dy[..., None]
        dirs = dirs / np.linalg.norm(dirs, axis=2, keepdims=True)
        # ---- sky
        el = np.clip(dirs[..., 1], -.2, 1)
        t = np.clip(el / .5, 0, 1) ** .65
        top, low = np.array(D.C(S["sky"][0]), np.float32), np.array(D.C(S["sky"][1]), np.float32)
        sky = low * (1 - t[..., None]) + top * t[..., None]
        cs = np.clip(dirs @ YARD_SUN_W, 0, 1)
        sky = sky + np.array(D.C(S["glow"]), np.float32) * (cs ** 30 * .5 + cs ** 5 * .25)[..., None] * (1 - S["night"] * .7)
        img = sky.astype(np.float32)
        sun_far = e + YARD_SUN_W * 1000
        sun_xy = cam.pt(sun_far) if cam.depth(sun_far) > 0 else (cam.cx, -3000)
        sk = Plane()
        hz_y = cam.pt(e + unit(np.array([cam.fwd[0], 0, cam.fwd[2]])) * 1000)[1] if abs(cam.fwd[1]) < .97 else -5000
        if S["night"] and not rain:
            r_ = np.random.default_rng(5)
            for _ in range(160):
                x, y = r_.uniform(0, W), r_.uniform(-200, hz_y - 60); s_ = r_.uniform(.8, 2.2)
                sk.add(ellipse(x, y, s_, s_), "#f0f4ff", alpha=r_.uniform(.3, .9), blur=.6)
            mv = unit(np.array([.5, .5, -1.0])); mf = e + mv * 1000
            if cam.depth(mf) > 0:
                mp = cam.pt(mf); sk.flat(ellipse(mp[0], mp[1], 44, 44), "#f4f0dc"); sk.flat(ellipse(mp[0] + 12, mp[1] - 8, 10, 8), "#d8d2bc", alpha=.6)
        elif hz_y > -1500:
            if rain:
                cloud_sky(sk, sun_xy, [(int(hz_y - 560), 90, 5, "#4a5262", "#8a909c", "#2e3442"), (int(hz_y - 300), 110, 5, "#3e4656", "#7a828e", "#262c38"),
                                       (int(hz_y - 120), 80, 4, "#5a6270", "#9aa0aa", "#3a404c")], seed=self.seed)
            else:
                cloud_sky(sk, sun_xy, [(int(hz_y - 520), 38, 4, mix(S["sky"][0], "#c8a0b8", .35), mix(S["glow"], "#ffffff", .3), mix(S["sky"][0], "#000000", .1)),
                                       (int(hz_y - 260), 56, 4, mix(S["sky"][1], S["sky"][0], .55), mix(S["glow"], "#ffffff", .15), mix(S["sky"][0], "#1a1020", .2))],
                          seed=self.seed)
        img = D.compose([(sk, {})], base=img)
        # ---- ground: yard earth, a board walk from the step to the gate, straw in the run, wet when it rains
        gd = dirs[..., 1] < -1e-4
        tt = np.where(gd, -e[1] / np.where(gd, dirs[..., 1], -1), 1e9)
        Px = e[0] + dirs[..., 0] * tt; Pz = e[2] + dirs[..., 2] * tt
        dist = np.where(gd, tt, 1e9)
        n1 = _noise2(Px, Pz, 1, 1.1); n2 = _noise2(Px, Pz, 2, .3); n3 = _noise2(Px, Pz, 3, 3.5)
        earth = np.array(D.C("#8a7058"), np.float32); earth_dk = np.array(D.C("#5a4636"), np.float32)
        n4 = _noise2(Px * 1.0, Pz * 3.0, 4, .05); n5 = _noise2(Px * 3.0, Pz * 1.0, 5, .05)
        gk = np.clip(.58 + .14 * n1 + .12 * n2 - .04 * n3 + .1 * n4, 0, 1)[..., None]
        g = earth_dk * (1 - gk) + earth * gk
        grass = (Pz < YWALL_Z + .2) | (Px > 5.0) | (Px < -5.5)
        gr = np.array(D.C("#5a6a3e"), np.float32) * (.75 + .35 * n2[..., None])
        g = np.where(grass[..., None], gr, g)
        x0r, x1r, z0r, z1r = RUN
        inrun = (Px > x0r) & (Px < x1r) & (Pz > z0r) & (Pz < z1r)
        straw = np.array(D.C(PAL["yard_straw"]), np.float32) * (.6 + .3 * n2[..., None]) * (.8 + .25 * n1[..., None])
        stw = inrun & ((n1 * .8 + n2 * .3) > .45)
        g = np.where(stw[..., None], straw, np.where(inrun[..., None], g * .85, g))
        walk = (Px > .3) & (Px < 1.45) & (Pz > z1r + .1) & (Pz < HOUSE_Z - .5)
        boards = np.array(D.C(PAL["yard_boards"]), np.float32) * (.85 + .2 * n2[..., None])
        gap = (np.abs(((Pz - z1r) % .32) - .16) > .145)
        g = np.where(walk[..., None], np.where(gap[..., None], boards * .45, boards), g)
        # light on the ground: ambient + grazing sun + the lamp's pool
        lk = np.array(S["amb"], np.float32) * 1.0 + np.array(S["sun"], np.float32) * (.22 * S["sun_k"])
        g = g * lk
        if self.lamp > 0:
            dl2 = (Px - LAMP[0]) ** 2 + (Pz - LAMP[2]) ** 2 + LAMP[1] ** 2
            pool = (LAMP[1] / np.sqrt(dl2)) * self.lamp * 2.4 / (1 + dl2 * .35)
            g = g + np.array(D.C(PAL["yard_lamp"]), np.float32) * (pool[..., None] * g * 1.6 + pool[..., None] * .04)
        # the house and run cast soft shadows toward the lens from the low sun (south-west): skip; the lamp shadow of the run under it
        if rain:
            g = g * .72
            # wet: a mirror sheen; the lamp and the sky's low band reflected as soft vertical smears
            lxy = cam.pt(LAMP) if cam.depth(LAMP) > 0 else None
            sheen = np.clip(n1 * .5 + n3 * .5 - .25, 0, 1)[..., None]
            g = g + low * .22 * sheen
            if lxy is not None and self.lamp > 0:
                rx_ = np.exp(-((xx - lxy[0]) / 38) ** 2) * np.clip((yy - lxy[1]) / 400, 0, 1) * np.exp(-np.maximum(0, yy - lxy[1] - 300) / 500)
                g = g + np.array(D.C(PAL["yard_lamp"]), np.float32) * (rx_[..., None] * .55 * self.lamp) * (.5 + sheen)
            # puddles
            pud = (n3 > .62) & ~walk
            g = np.where(pud[..., None], low * .55 + g * .35, g)
        hz = np.clip(1 - np.exp(-np.maximum(dist - 8, 0) / 30), 0, .6)[..., None]
        g = g * (1 - hz) + low * hz
        img = np.where(gd[..., None], g, img)
        occl = gd.astype(np.float32)
        self.ground = dict(Px=Px, Pz=Pz, gd=gd)
        # ---- planes back to front
        far, house, mid, runp = Plane(), Plane(), Plane(), Plane()
        far.ink_k = .5; house.ink_k = .75; mid.ink_k = .9
        self._far(far, cam)
        if "house" not in skip: self._house(house, cam, door)
        if "wall" not in skip: self._ywall(mid, cam)
        self._litter(mid, cam)
        if "run" not in skip: self._run(runp, cam, gate, skip)
        hazec = tuple(np.clip(low * .9 + .08, 0, 1))
        img = D.compose([(far, dict(blur=1.8, haze=.42, haze_col=hazec)), (house, dict(blur=.6, haze=.12, haze_col=hazec)), (mid, {}), (runp, {})], base=img)
        for pl_ in (far, house, mid, runp): occl = np.maximum(occl, pl_.a)
        # points
        def P_(q_): return cam.pt(q_) if cam.depth(q_) > 0 else (-9999, -9999)
        pts = dict(lamp=P_(LAMP), door=P_(((DOOR[0] + DOOR[1]) / 2, 1.0, HOUSE_Z)), step=P_(((STEP[0] + STEP[1]) / 2, STEP[3], (STEP[4] + STEP[5]) / 2)),
                   gate=P_(((GATE[0] + GATE[1]) / 2, 0, RUN[3])), gate_top=P_(((GATE[0] + GATE[1]) / 2, RUN_H, RUN[3])),
                   kennel_door=P_(((KENNEL[0] + KENNEL[1]) / 2, .3, KENNEL[3])), run_c=P_(((RUN[0] + RUN[1]) / 2, 0, (RUN[2] + RUN[3]) / 2)),
                   window=P_(((WINDOW[0] + WINDOW[1]) / 2, 1.4, HOUSE_Z)), sun=sun_xy)
        lamp_xy = pts["lamp"]
        L = dict(core=[], glow=[], haze=[])
        if self.lamp > 0 and -200 < lamp_xy[0] < W + 200 and -200 < lamp_xy[1] < H + 200:
            r0 = max(60, cam.rad(LAMP, 1.4))
            L["core"].append((lamp_xy[0], lamp_xy[1], r0, (1, .72, .38), .55 * self.lamp))
            L["glow"].append((lamp_xy[0], lamp_xy[1], r0 * 4, (1, .62, .3), .22 * self.lamp))
        if not S["night"] and -400 < sun_xy[0] < W + 400 and -600 < sun_xy[1] < H:
            L["glow"].append((sun_xy[0], sun_xy[1], 700, tuple(D.C(S["glow"])), .3))
        if 0 < hz_y < H: L["haze"].append((hz_y - 160, hz_y + 120, tuple(D.C(S["sky"][1])), .22))
        return dict(img=np.clip(img, 0, 1.5), occl=occl, pts=pts, L=L, lamp_xy=lamp_xy, sun_xy=sun_xy, cam=cam, horizon=hz_y,
                    run=(runp.rgb, runp.a), ground_depth=np.where(gd, dist, np.inf).astype(np.float32))

    # ---------------------------------------------------------------- parts
    def _far(self, pl, cam):
        S = self.S
        hill = mix(S["sky"][1], "#2a3040", .55); hill2 = mix(S["sky"][1], "#1e2430", .7)
        if S["night"]: hill, hill2 = "#141a2c", "#0e1222"
        for ring, col, hgt, R0, seed in ((0, hill, 9.0, 90, 2), (1, hill2, 5.0, 55, 4)):
            r_ = np.random.default_rng(seed)
            pts = []
            for a in np.linspace(0, 2 * math.pi, 120):
                h_ = hgt * (.5 + .35 * math.sin(a * 3 + seed) + .2 * math.sin(a * 7 + 1)) + 1
                pts.append((R0 * math.cos(a), h_, R0 * math.sin(a)))
            for i in range(len(pts) - 1):
                A, B = pts[i], pts[i + 1]
                if cam.depth(A) < 1 or cam.depth(B) < 1: continue
                q = [cam.pt((A[0], 0, A[2])), cam.pt(A), cam.pt(B), cam.pt((B[0], 0, B[2]))]
                pl.flat(poly([(q[0][0], q[0][1] + 4), q[1], q[2], (q[3][0], q[3][1] + 4)]), col)
            # tree clumps on the near ring
            if ring == 1:
                tc = mix(hill2, "#000000", .25)
                for k in range(26):
                    a = r_.uniform(0, 2 * math.pi); R_ = r_.uniform(16, 40); h_ = r_.uniform(3, 7)
                    P = (R_ * math.cos(a), h_ * .6, R_ * math.sin(a))
                    if cam.depth(P) < 1 or (abs(P[0]) < 6 and P[2] > 4): continue
                    c = cam.pt(P); rr = cam.rad(P, h_ * .45)
                    pl.flat(ellipse(c[0], c[1], rr * 1.1, rr), tc)
                    pl.flat(poly([(c[0] - rr * .08, c[1]), (c[0] + rr * .08, c[1]), (c[0] + rr * .1, cam.pt((P[0], 0, P[2]))[1]), (c[0] - rr * .1, cam.pt((P[0], 0, P[2]))[1])]), tc)

    def _house(self, pl, cam, door_open):
        S = self.S
        x0, x1 = HOUSE_X; z = HOUSE_Z
        wall = PAL["yard_wall"]
        # side walls, the roof slope, the chimney
        self._face(pl, cam, [(x1, 0, z), (x1, 0, z + 6), (x1, EAVES_Y, z + 6), (x1, RIDGE_Y, z + 3), (x1, EAVES_Y, z)], mix(wall, "#6a5a4a", .25), (1, 0, 0))
        self._face(pl, cam, [(x0, 0, z + 6), (x0, 0, z), (x0, EAVES_Y, z), (x0, RIDGE_Y, z + 3), (x0, EAVES_Y, z + 6)], mix(wall, "#6a5a4a", .25), (-1, 0, 0))
        roof = "#6a4a3e"
        rp = [(x0 - .3, EAVES_Y - .1, z - .4), (x1 + .3, EAVES_Y - .1, z - .4), (x1 + .3, RIDGE_Y, z + 3), (x0 - .3, RIDGE_Y, z + 3)]
        rs = self._face(pl, cam, rp, roof, (0, .75, -.66), ink=3)
        if rs is not None:
            mm = rast(rs).full()
            for k in range(1, 10):
                t_ = k / 10
                a = np.array(rp[0]) * (1 - t_) + np.array(rp[3]) * t_; b = np.array(rp[1]) * (1 - t_) + np.array(rp[2]) * t_
                self._line(pl, cam, a, b, .025, mix(roof, "#000000", .4), alpha=.6, clip=mm)
        self._box(pl, cam, -3.2, -2.5, 3.0, 5.4, z + 2.2, z + 2.8, "#7a4a3a", top="#3a2a26")
        # the front wall: lime-washed, a plinth, the door, the window, the lamp
        fw = [(x0, 0, z), (x1, 0, z), (x1, EAVES_Y, z), (x0, EAVES_Y, z)]
        ws = self._face(pl, cam, fw, wall, (0, 0, -1), ink=3)
        if ws is not None:
            mm = rast(ws).full()
            for k in range(16):   # render patches
                r_ = np.random.default_rng(k + 20)
                a = (r_.uniform(x0, x1), r_.uniform(.3, EAVES_Y - .3), z)
                if cam.depth(a) < .2: continue
                c = cam.pt(a); rr = cam.rad(a, r_.uniform(.3, .8))
                pl.multiply(ellipse(c[0], c[1], rr * 1.6, rr), (.86, .82, .82), alpha=.5, blur=rr * .4, clip=mm)
            q = self._poly(cam, [(x0, 0, z - .01), (x1, 0, z - .01), (x1, .35, z - .01), (x0, .35, z - .01)])
            if q: pl.flat(poly(q), tuple(np.clip(np.array(D.C(mix(wall, "#4a3a30", .5))) * self._k((0, .2, z), (0, 0, -1)), 0, 1)), clip=mm)
            # the lamp's warm wash on the wall around it
            if self.lamp > 0 and cam.depth(LAMP) > 0:
                lc = cam.pt(LAMP); rr = cam.rad(LAMP, 1.6)
                pl.add(ellipse(lc[0], lc[1] + rr * .2, rr, rr * 1.1), PAL["yard_lamp"], alpha=.35 * self.lamp, blur=rr * .45, clip=mm)
        # door (planked, dark blue-green), open = warm spill
        dx0, dx1, dy0, dy1 = DOOR
        frame = [(dx0 - .08, 0, z - .02), (dx1 + .08, 0, z - .02), (dx1 + .08, dy1 + .1, z - .02), (dx0 - .08, dy1 + .1, z - .02)]
        self._face(pl, cam, frame, "#5a4434", (0, 0, -1), ink=2.5)
        dp = [(dx0, 0, z - .03), (dx1, 0, z - .03), (dx1, dy1, z - .03), (dx0, dy1, z - .03)]
        if door_open > 0:
            self._face(pl, cam, dp, "#ffb060", (0, 0, -1), ink=2, lit=np.array((1.2, 1.0, .8), np.float32))
            leaf = [(dx0, 0, z - .03), (dx0 + (dx1 - dx0) * math.cos(door_open * 1.3), 0, z - .03 - (dx1 - dx0) * math.sin(door_open * 1.3)),
                    (dx0 + (dx1 - dx0) * math.cos(door_open * 1.3), dy1, z - .03 - (dx1 - dx0) * math.sin(door_open * 1.3)), (dx0, dy1, z - .03)]
            self._face(pl, cam, leaf, "#2e4a5a", (0, 0, -1), ink=2.5, both=True)
        else:
            ds = self._face(pl, cam, dp, "#2e4a5a", (0, 0, -1), ink=2.5)
            if ds is not None:
                dm = rast(ds).full()
                for k in range(1, 5):
                    xk = dx0 + (dx1 - dx0) * k / 5
                    self._line(pl, cam, (xk, .05, z - .04), (xk, dy1 - .05, z - .04), .012, "#1a2a34", alpha=.7, clip=dm)
                self._line(pl, cam, (dx0 + .05, .6, z - .04), (dx1 - .05, 1.4, z - .04), .04, "#22384a", clip=dm)
                hp = cam.pt((dx1 - .12, 1.0, z - .06)); hr = cam.rad((dx1 - .12, 1.0, z - .06), .035)
                pl.flat(ellipse(hp[0], hp[1], hr, hr), "#c8a060")
        # the stone step
        sx0, sx1, sy0, sy1, sz0, sz1 = STEP
        self._box(pl, cam, sx0, sx1, sy0, sy1, sz0, sz1, "#9a9086", top="#b8ada0")
        self._wall_bits(pl, cam)
        # window: warm inside, four panes, a sill
        wx0, wx1, wy0, wy1 = WINDOW
        self._face(pl, cam, [(wx0 - .1, wy0 - .1, z - .02), (wx1 + .1, wy0 - .1, z - .02), (wx1 + .1, wy1 + .1, z - .02), (wx0 - .1, wy1 + .1, z - .02)], "#4a3a2e", (0, 0, -1), ink=2)
        night_k = 1.0 if (S["night"] or self.lamp > .5) else .5
        wq = self._face(pl, cam, [(wx0, wy0, z - .03), (wx1, wy0, z - .03), (wx1, wy1, z - .03), (wx0, wy1, z - .03)], "#ffb868", (0, 0, -1), ink=2,
                        lit=np.array((1.0, 1.0, 1.0), np.float32) * (.55 + .45 * night_k))
        if wq is not None:
            wm = rast(wq).full()
            self._line(pl, cam, ((wx0 + wx1) / 2, wy0, z - .04), ((wx0 + wx1) / 2, wy1, z - .04), .035, "#3a2a20", clip=wm)
            self._line(pl, cam, (wx0, (wy0 + wy1) / 2, z - .04), (wx1, (wy0 + wy1) / 2, z - .04), .035, "#3a2a20", clip=wm)
            for sg in (0, 1):   # curtains
                cx_ = wx0 + .12 if sg == 0 else wx1 - .12
                q = self._poly(cam, [(cx_ - .14, wy0, z - .035), (cx_ + .14, wy0, z - .035), (cx_ + .14, wy1, z - .035), (cx_ - .14, wy1, z - .035)])
                if q: pl.flat(poly(q), "#a0503a", alpha=.85, clip=wm)
        self._box(pl, cam, wx0 - .15, wx1 + .15, wy0 - .16, wy0 - .08, z - .14, z, "#8a7a6a")
        # THE DOOR LAMP: an iron bracket and a lantern; the glass glows
        lx, ly, lz = LAMP
        self._line(pl, cam, (lx, ly + .3, z - .01), (lx, ly + .3, lz), .025, "#2a2228")
        self._box(pl, cam, lx - .09, lx + .09, ly - .14, ly + .14, lz - .09, lz + .09, "#2a2228", ink=2)
        if cam.depth(LAMP) > 0:
            c = cam.pt(LAMP); rr = cam.rad(LAMP, .085)
            pl.flat(ellipse(c[0], c[1], rr * .85, rr * 1.35), "#ffe4a8" if self.lamp > 0 else "#4a4a52")
            if self.lamp > 0: pl.flat(ellipse(c[0], c[1], rr * .45, rr * .7), "#fffaf0")
            tp = cam.pt((lx, ly + .2, lz)); tr = cam.rad((lx, ly + .2, lz), .13)
            pl.flat(poly([(tp[0] - tr, tp[1] + tr * .4), (tp[0], tp[1] - tr * .5), (tp[0] + tr, tp[1] + tr * .4)]), "#2a2228")
        # a water butt and a lean-on spade at the east end, a bench at the west (silhouette props, no text)
        self._line(pl, cam, (-3.9, 0, z - .15), (-3.6, 1.3, z - .02), .03, "#5a4030")
        self._box(pl, cam, -3.9, -3.3, 0, 1.0, z - .14, z - .1, "#6a4e36")

    def _litter(self, pl, cam):
        """straw strands in and around the run, pebbles, tufts of grass at the wall foot (all in world, so every camera agrees)"""
        r_ = np.random.default_rng(31)
        x0, x1, z0, z1 = RUN
        S = self.S
        k = np.array(S["amb"], np.float32) + np.array(S["sun"], np.float32) * .2 * S["sun_k"]
        strawc = tuple(np.clip(np.array(D.C(PAL["yard_straw"])) * k * 1.15, 0, 1)); strawd = tuple(np.clip(np.array(D.C("#8a6a30")) * k, 0, 1))
        for i in range(900):
            inside = i < 700
            P = np.array([r_.uniform(x0, x1), 0.004, r_.uniform(z0, z1)]) if inside else np.array([r_.uniform(x0 - .6, x1 + .8), .004, r_.uniform(z1, z1 + 1.2)])
            if cam.depth(P) < .9: continue
            a = r_.uniform(0, math.pi); ln = r_.uniform(.06, .16)
            Q = P + np.array([math.cos(a) * ln, 0, math.sin(a) * ln])
            if cam.depth(Q) < .15: continue
            pa, pb = cam.pt(P), cam.pt(Q)
            if not (-50 < pa[0] < W + 50 and -50 < pa[1] < H + 50): continue
            w_ = max(1.0, cam.rad(P, .006))
            pl.stroke([pa, pb], w_ * 1.6, w_ * 1.2, strawd, alpha=.7, taper=(.1, .1))
            pl.stroke([(pa[0], pa[1] - w_ * .4), (pb[0], pb[1] - w_ * .4)], w_, w_ * .8, strawc, alpha=.85, taper=(.1, .1))
        for i in range(120):   # pebbles
            P = np.array([r_.uniform(-4, 4), 0, r_.uniform(-2, HOUSE_Z - .2)])
            if cam.depth(P) < 1.5: continue
            c = cam.pt(P); rr = cam.rad(P, r_.uniform(.02, .05))
            if rr < 1.2 or not (-20 < c[0] < W + 20 and -20 < c[1] < H + 20): continue
            col = tuple(np.clip(np.array(D.C("#9a9086")) * k, 0, 1))
            pl.flat(ellipse(c[0], c[1], rr, rr * .55), col); pl.flat(ellipse(c[0], c[1] + rr * .3, rr * .9, rr * .3), (0, 0, 0), alpha=.25)
        for i in range(160):   # grass tufts along the house wall and the run's foot
            if i < 90: P = np.array([r_.uniform(HOUSE_X[0], HOUSE_X[1]), 0, HOUSE_Z - r_.uniform(.02, .2)])
            if i < 90 and STEP[0] - .1 < P[0] < STEP[1] + .1: continue
            else: P = np.array([r_.choice([x0, x1]) + r_.uniform(-.1, .1), 0, r_.uniform(z0, z1)])
            if cam.depth(P) < .2: continue
            c = cam.pt(P); hh = cam.rad(P, r_.uniform(.06, .16))
            if hh < 2 or not (-20 < c[0] < W + 20 and -20 < c[1] < H + 20): continue
            gc = tuple(np.clip(np.array(D.C("#5a7040")) * k * 1.1, 0, 1))
            for j in range(4):
                pl.stroke([c, (c[0] + (j - 1.5) * hh * .3 + r_.uniform(-.15, .15) * hh, c[1] - hh * r_.uniform(.7, 1.1))], max(1, hh * .1), 1, gc, alpha=.9, taper=(0, .8))

    def _cyl(self, pl, cam, x, z, r, h, col, top=None, ink=2.5):
        """an upright cylinder (barrel, pot): the side as a shaded band, the top as an ellipse"""
        if cam.depth((x, h, z)) < .2: return
        side = cam.r * 1.0
        a = np.array([x, 0, z]); b = np.array([x, h, z])
        sw = np.array([side[0], 0, side[2]]); sw = sw / (np.linalg.norm(sw) + 1e-6) * r
        q = [cam.pt(a - sw), cam.pt(a + sw), cam.pt(b + sw), cam.pt(b - sw)]
        rb = cam.rad(a, r); rt = cam.rad(b, r)
        el_b = abs(cam.fwd[1]) * .9 + .12
        shp = D.path_union(poly(q), ellipse(cam.pt(a)[0], cam.pt(a)[1], rb, rb * el_b))
        k = self._k((x, h / 2, z), -cam.fwd)
        form(pl, shp, tuple(np.clip(np.array(D.C(col)) * k, 0, 1)), light=(-.6, -.3, .7), shade=tuple(np.clip(np.array(D.C(mix(col, "#000000", .5))) * k, 0, 1)),
             core=.05, grad=.8, ink=ink, ink_col=mix(col, "#100808", .8), R=rb * .6)
        tk = self._k((x, h, z), (0, 1, 0))
        pl.flat(ellipse(cam.pt(b)[0], cam.pt(b)[1], rt, rt * el_b), tuple(np.clip(np.array(D.C(top or mix(col, "#000000", .6))) * tk, 0, 1)))
        pl.ink(ellipse(cam.pt(b)[0], cam.pt(b)[1], rt, rt * el_b), ink, mix(col, "#100808", .8))

    def _wall_bits(self, pl, cam):
        """the life on the front wall: patches where the lime-wash fell off (stones), a log pile, a bench, a horseshoe over the door, a pot"""
        z = HOUSE_Z
        r_ = np.random.default_rng(8)
        for (cx_, cy_, w_, h_) in ((-.4, 1.9, .7, .45), (2.4, .7, .6, .4), (-3.5, 2.0, .5, .35), (3.0, 2.1, .4, .3)):
            for i in range(9):
                sx = cx_ + r_.uniform(-w_ / 2, w_ / 2); sy = cy_ + r_.uniform(-h_ / 2, h_ / 2)
                P = (sx, sy, z - .01)
                if cam.depth(P) < .2: continue
                c = cam.pt(P); rr = cam.rad(P, r_.uniform(.05, .08))
                kk = self._k(P, (0, 0, -1))
                st_ = poly([(c[0] + rr * 1.3 * math.cos(t_) * r_.uniform(.8, 1.1), c[1] + rr * .8 * math.sin(t_) * r_.uniform(.8, 1.1)) for t_ in np.linspace(0, 2 * math.pi, 6, endpoint=False)])
                pl.flat(st_, tuple(np.clip(np.array(D.C(mix(PAL["yard_wall"], "#6a5a4a", .4))) * kk, 0, 1)), alpha=.8)
                pl.ink(st_, max(1.0, rr * .08), "#3a2a20", alpha=.45)
        # the log pile against the wall west of the window
        for row in range(4):
            for i in range(6 - row):
                x = -4.1 + i * .22 + row * .11; y = .11 + row * .19
                P = (x, y, z - .45)
                if cam.depth(P) < .2: continue
                self._box(pl, cam, x - .1, x + .1, y - .1, y + .09, z - .9, z - .05, "#6a4a32", ink=1.5)
                c = cam.pt((x, y, z - .9)); rr = cam.rad((x, y, z - .9), .095)
                kk = self._k((x, y, z - .9), (0, 0, -1))
                pl.flat(ellipse(c[0], c[1], rr, rr), tuple(np.clip(np.array(D.C("#c89a68")) * kk, 0, 1)))
                pl.ink(ellipse(c[0], c[1], rr * .55, rr * .55), max(1, rr * .08), "#6a4a32", alpha=.6)
                pl.ink(ellipse(c[0], c[1], rr, rr), max(1.2, rr * .12), "#3a2418")
        # a bench under the window
        self._box(pl, cam, -2.6, -.9, .42, .5, z - .5, z - .15, "#7a5a3e", ink=2)
        for xb in (-2.45, -1.05):
            self._box(pl, cam, xb - .04, xb + .04, 0, .42, z - .45, z - .2, "#5a4030", ink=1.5)
        # the horseshoe over the door (an upturned U)
        hp = ((DOOR[0] + DOOR[1]) / 2 - .3, DOOR[3] + .2, z - .02)
        if cam.depth(hp) > .2:
            c = cam.pt(hp); rr = cam.rad(hp, .07)
            pl.stroke([(c[0] - rr, c[1] + rr), (c[0] - rr, c[1]), (c[0], c[1] - rr * .9), (c[0] + rr, c[1]), (c[0] + rr, c[1] + rr)], max(2, rr * .35), max(2, rr * .35), "#3a3438", taper=(0, 0))
        # the water butt and a flower pot
        self._cyl(pl, cam, 3.0, z - .45, .32, .95, "#3e5a5e", top="#141c1e")
        self._cyl(pl, cam, .35, z - .3, .14, .28, "#b0603a", top="#3a2a1e")
        pc = cam.pt((.35, .4, z - .3)) if cam.depth((.35, .4, z - .3)) > .2 else None
        if pc:
            rr = cam.rad((.35, .4, z - .3), .16)
            for j in range(6):
                a = -math.pi / 2 + (j - 2.5) * .35
                pl.stroke([(pc[0], pc[1] + rr * .4), (pc[0] + math.cos(a) * rr * 1.2, pc[1] + math.sin(a) * rr * 1.3)], max(2, rr * .2), 1, "#4a6a3a", taper=(0, .7))
            pl.flat(ellipse(pc[0], pc[1] - rr * .9, rr * .25, rr * .25), "#d84a3a")

    def _ywall(self, pl, cam):
        """the low dry-stone wall on the south edge with a gap"""
        S = self.S
        for (xa, xb) in ((-7.0, -.8), (1.2, 7.0)):
            for x in np.arange(xa, xb, .5):
                self._box(pl, cam, x, min(xb, x + .5), 0, .75, YWALL_Z - .25, YWALL_Z + .25, "#8a8078", ink=1.6, top="#a09486")

    def _run(self, pl, cam, gate_open, skip):
        """the dog's run: wooden posts, wire mesh panels, the gate in the north side, solid planks on the south side, the kennel with a tin
        roof in the south-west corner, a half tin lean-to over the kennel end"""
        x0, x1, z0, z1 = RUN; h = RUN_H
        mesh_col = mix(PAL["yard_mesh"], "#000000", .1)
        items = []
        # the kennel
        if "kennel" not in skip: items.append((np.linalg.norm(np.array([(KENNEL[0] + KENNEL[1]) / 2, .5, (KENNEL[2] + KENNEL[3]) / 2]) - cam.e), "kennel", None))
        # panels: (A, B) ground corners of each side; south side planks
        sides = [("south", (x0, z0), (x1, z0)), ("west", (x0, z0), (x0, z1)), ("east", (x1, z0), (x1, z1)),
                 ("north_w", (x0, z1), (GATE[0], z1)), ("north_e", (GATE[1], z1), (x1, z1)), ("gate", (GATE[0], z1), (GATE[1], z1))]
        for nm, A, B in sides:
            c = np.array([(A[0] + B[0]) / 2, h / 2, (A[1] + B[1]) / 2])
            items.append((np.linalg.norm(c - cam.e), "side", (nm, A, B)))
        items.sort(key=lambda t_: -t_[0])
        for _, kind, dat in items:
            if kind == "kennel": self._kennel(pl, cam)
            else:
                nm, A, B = dat
                if nm == "gate" and gate_open > 0:
                    ang = gate_open * 100
                    L_ = GATE[1] - GATE[0]
                    B = (GATE[0] + L_ * math.cos(math.radians(ang)), z1 + L_ * math.sin(math.radians(ang)))
                if nm in skip: continue
                self._panel(pl, cam, A, B, h, nm, mesh_col)

    def _panel(self, pl, cam, A, B, h, nm, mesh_col):
        a0 = (A[0], 0, A[1]); b0 = (B[0], 0, B[1]); a1 = (A[0], h, A[1]); b1 = (B[0], h, B[1])
        n = np.array([-(B[1] - A[1]), 0, B[0] - A[0]], float)
        if nm == "south":   # solid planks (the run's back wall)
            self._face(pl, cam, [a0, b0, b1, a1], "#6e5038", n, ink=2.5, both=True)
            q = self._poly(cam, [a0, b0, b1, a1])
            if q:
                mm = rast(poly(q)).full()
                for k in range(1, 6):
                    yk = h * k / 6
                    self._line(pl, cam, (A[0], yk, A[1]), (B[0], yk, B[1]), .012, "#2a1a10", alpha=.8, clip=mm)
        else:
            q = self._poly(cam, [a0, b0, b1, a1])
            if q:
                shp = poly(q); mm = rast(shp).full()
                Lt = math.hypot(B[0] - A[0], B[1] - A[1])
                for k in range(int(Lt / .09) + 1):
                    t_ = k * .09 / max(Lt, 1e-6)
                    P0 = (A[0] + (B[0] - A[0]) * t_, 0, A[1] + (B[1] - A[1]) * t_)
                    self._line(pl, cam, P0, (P0[0], h, P0[2]), .006, mesh_col, alpha=.75, clip=mm)
                for k in range(int(h / .09) + 1):
                    yk = k * .09
                    self._line(pl, cam, (A[0], yk, A[1]), (B[0], yk, B[1]), .006, mesh_col, alpha=.75, clip=mm)
            # top and bottom rails
            self._line(pl, cam, a1, b1, .035, "#6a4e36")
            self._line(pl, cam, a0, b0, .03, "#5a4030")
            if nm == "gate":   # the gate frame: verticals, a diagonal brace, the latch
                self._line(pl, cam, a0, a1, .035, "#6a4e36"); self._line(pl, cam, b0, b1, .035, "#6a4e36")
                self._line(pl, cam, a0, b1, .03, "#6a4e36")
                lt = (B[0] - .06, h * .6, B[1] - .02)
                if cam.depth(lt) > 0:
                    c = cam.pt(lt); rr = cam.rad(lt, .03); pl.flat(ellipse(c[0], c[1], rr * 1.6, rr), "#3a3438")
        for P in (A, B):
            self._post(pl, cam, P[0], P[1], h + .1)

    def _kennel(self, pl, cam):
        kx0, kx1, kz0, kz1, kh, kr = KENNEL
        wood = "#7a5a3e"
        faces = [([(kx0, 0, kz0), (kx1, 0, kz0), (kx1, kh, kz0), (kx0, kh, kz0)], (0, 0, -1)),
                 ([(kx1, 0, kz0), (kx1, 0, kz1), (kx1, kh, kz1), ((kx1), kr, (kz0 + kz1) / 2), (kx1, kh, kz0)], (1, 0, 0)),
                 ([(kx0, 0, kz1), (kx0, 0, kz0), (kx0, kh, kz0), (kx0, kr, (kz0 + kz1) / 2), (kx0, kh, kz1)], (-1, 0, 0)),
                 ([(kx1, 0, kz1), (kx0, 0, kz1), (kx0, kh, kz1), (kx1, kh, kz1)], (0, 0, 1))]
        faces.sort(key=lambda f_: -np.linalg.norm(np.mean(np.array(f_[0]), axis=0) - cam.e))
        for P, n in faces:
            s_ = self._face(pl, cam, P, wood, n, ink=2.5)
            if s_ is not None and n == (0, 0, 1):   # the north face: the arched door, dark inside (straw at its foot)
                cx_ = (kx0 + kx1) / 2
                arch = [(cx_ - .24, 0, kz1 + .005)] + [(cx_ + .24 * math.cos(t), .42 + .2 * math.sin(t), kz1 + .005) for t in np.linspace(math.pi, 0, 12)] + [(cx_ + .24, 0, kz1 + .005)]
                aq = self._poly(cam, arch[::-1] if False else arch)
                if aq: pl.flat(poly(aq), "#120c0e"); pl.ink(poly(aq), 2.5, "#2a1a14")
            if s_ is not None:
                mm = rast(s_).full()
                for k in range(1, 5):
                    yk = kh * k / 5
                    A = P[0]; B = P[1]
                    self._line(pl, cam, (A[0], yk, A[2]), (B[0], yk, B[2]), .01, "#3a2618", alpha=.6, clip=mm)
        # the tin roof: two slopes
        for sg in (-1, 1):
            zc = (kz0 + kz1) / 2; ze = kz0 - .1 if sg < 0 else kz1 + .1
            rp = [(kx0 - .1, kh - .05, ze), (kx1 + .1, kh - .05, ze), (kx1 + .1, kr, zc), (kx0 - .1, kr, zc)]
            n = (0, .8, sg * -.6 if False else sg * .6)
            s_ = self._face(pl, cam, rp, "#8a8e92", n, ink=2.5)
            if s_ is not None:
                mm = rast(s_).full()
                for k in range(1, 9):
                    xk = kx0 - .1 + (kx1 - kx0 + .2) * k / 9
                    self._line(pl, cam, (xk, kh - .05, ze), (xk, kr, zc), .012, "#4a4e54", alpha=.7, clip=mm)
                pl.multiply(rast(s_).full() if False else poly(self._poly(cam, rp)), (.85, .7, .6), alpha=.25, blur=6)   # rust bloom


# ====================================================================== THE RAIN ROAD (the flashback: where he found the dog)
ROAD_SKY = dict(top="#3a4252", low="#8a929e", brk=PAL["rain_break"])

class RainRoad:
    """THE RAIN ROAD as ONE layout: a wet tarmac country road running away north, grass verges with a ditch, a wire fence and posts on the
    east verge, a far farmhouse window lit, a pale break in the storm sky low in the north-west. RainRoad.cam(name) for ROAD_CAMS;
    render(cam, tod='rain') -> dict(img, occl, pts {window, verge_l, verge_r, ditch, break}, L, cam, horizon). Add rain_layer(f) on top."""
    CAMS = {
        "ROAD_LOW":     ((.4, .35, 0.0), (.0, .55, 30.0), 820.0),          # low on the road looking north along it
        "ROAD_HIGH_ECU": ((2.6, 1.7, 3.0), (3.2, .0, 4.6), 1500.0),        # high close down onto the verge (the found dog)
        "VERGE_TOP":    ((3.2, 3.0, 2.0), (3.2, .0, 4.5), 900.0),          # top-down on the verge
        "ROAD_OTS":     ((1.4, 1.6, -.5), (3.2, .3, 5.0), 900.0),          # over the farmer's shoulder toward the verge
        "VERGE_LOW":    ((4.4, .3, 2.2), (2.2, .5, 8.0), 900.0),           # low in the verge grass looking up the road
        "ROAD_PROFILE": ((-2.5, .9, 4.6), (3.0, .8, 4.6), 950.0),          # side-on across the road to the verge
    }
    @staticmethod
    def cam(name, cx=540.0, cy=960.0):
        e, t, f = RainRoad.CAMS[name]
        return YCam(e, t, f=f, cx=cx, cy=cy)
    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        return YCam(eye, target, f=f, cx=cx, cy=cy, roll=roll)

    def _poly(self, cam, P): return Farmyard._poly(self, cam, P)
    def _line(self, pl, cam, A, B, w, col, alpha=1.0, clip=None): return Farmyard._line(self, pl, cam, A, B, w, col, alpha, clip)

    def render(self, cam, tod="rain", night=False):
        e = cam.e
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        dirs = cam.fwd[None, None, :] + cam.r[None, None, :] * dx[..., None] + cam.u[None, None, :] * dy[..., None]
        dirs = dirs / np.linalg.norm(dirs, axis=2, keepdims=True)
        top, low = np.array(D.C(ROAD_SKY["top"]), np.float32), np.array(D.C(ROAD_SKY["low"]), np.float32)
        el = np.clip(dirs[..., 1], -.2, 1); t = np.clip(el / .5, 0, 1) ** .6
        img = (low * (1 - t[..., None]) + top * t[..., None]).astype(np.float32)
        bv = unit(np.array([-.5, .12, 1.0]))
        cs = np.clip(dirs @ bv, 0, 1)
        img = img + np.array(D.C(ROAD_SKY["brk"]), np.float32) * (cs ** 25 * .55 + cs ** 6 * .15)[..., None]
        hz_y = cam.pt(e + unit(np.array([cam.fwd[0], 0, cam.fwd[2]])) * 1000)[1] if abs(cam.fwd[1]) < .97 else -5000
        brk = cam.pt(e + bv * 1000) if cam.depth(e + bv * 1000) > 0 else (cam.cx, -3000)
        sk = Plane()
        if hz_y > -1500:
            cloud_sky(sk, brk, [(int(hz_y - 600), 100, 5, "#3e4656", "#7a828e", "#262c38"), (int(hz_y - 320), 110, 5, "#4a5262", "#9aa0aa", "#2e3442"),
                                (int(hz_y - 130), 70, 4, "#5a6270", "#b8bcc0", "#3a404c")], seed=9)
        img = D.compose([(sk, {})], base=img)
        gd = dirs[..., 1] < -1e-4
        tt = np.where(gd, -e[1] / np.where(gd, dirs[..., 1], -1), 1e9)
        Px = e[0] + dirs[..., 0] * tt; Pz = e[2] + dirs[..., 2] * tt
        dist = np.where(gd, tt, 1e9)
        n1 = _noise2(Px, Pz, 1, 1.4); n2 = _noise2(Px, Pz, 2, .25); n3 = _noise2(Px, Pz, 3, 4.0)
        road = (np.abs(Px) < 2.4)
        tar = np.array(D.C(PAL["rain_road"]), np.float32) * (.85 + .2 * n2[..., None])
        verge = np.array(D.C(PAL["rain_verge"]), np.float32) * (.7 + .4 * n2[..., None]) * (.8 + .3 * n1[..., None])
        ditch = (Px > 4.3) & (Px < 4.9)
        g = np.where(road[..., None], tar, verge)
        g = np.where(ditch[..., None], np.array(D.C("#2a3436"), np.float32) * (.8 + .3 * n2[..., None]), g)
        # centre line (worn, broken) and the edge line
        cl = (np.abs(Px) < .05) & (((Pz % 3.0) < 1.6))
        g = np.where(cl[..., None], g * .5 + np.array(D.C("#d8d4c8"), np.float32) * .35, g)
        g = g * np.array((.62, .66, .74), np.float32)
        # wet: the sky's low band and the break reflected in the tarmac, puddles
        sheen = np.clip(n1 * .6 + n3 * .4 - .2, 0, 1)[..., None] * road[..., None]
        g = g + low * .3 * sheen
        rb = np.exp(-((xx - brk[0]) / 120) ** 2) * (yy > hz_y) * np.exp(-np.maximum(0, yy - hz_y) / 900)
        g = g + np.array(D.C(ROAD_SKY["brk"]), np.float32) * (rb[..., None] * .4 * road[..., None])
        pud = (n3 > .6) & road
        g = np.where(pud[..., None], low * .7 + g * .3, g)
        hz = np.clip(1 - np.exp(-np.maximum(dist - 6, 0) / 26), 0, .7)[..., None]
        g = g * (1 - hz) + low * hz
        img = np.where(gd[..., None], g, img)
        occl = gd.astype(np.float32)
        far, mid = Plane(), Plane()
        # hills, hedges, the far farmhouse with one lit window up the road on the right
        Farmyard._far(type("F", (), {"S": dict(sky=(ROAD_SKY["top"], ROAD_SKY["low"]), night=0)})(), far, cam)
        hx, hz_ = 9.0, 60.0
        hp = self._poly(cam, [(hx, 0, hz_), (hx + 6, 0, hz_), (hx + 6, 3, hz_), (hx + 3, 5, hz_), (hx, 3, hz_)])
        if hp: far.flat(poly(hp), "#2a303c")
        wq = self._poly(cam, [(hx + 2.4, 1.2, hz_ - .1), (hx + 3.4, 1.2, hz_ - .1), (hx + 3.4, 2.0, hz_ - .1), (hx + 2.4, 2.0, hz_ - .1)])
        if wq: far.flat(poly(wq), "#ffc070")
        # the fence along the east verge: posts and two wires
        for z in np.arange(-6, 80, 2.5):
            A, B = (5.3, 0, z), (5.3, 1.1, z)
            if cam.depth(A) > .3: self._line(mid, cam, A, B, .05, "#3a3430")
        for yw in (.55, 1.0):
            self._line(mid, cam, (5.3, yw, -6), (5.3, yw, 80), .008, "#4a4a50", alpha=.8)
        # verge grass tufts near the camera
        r_ = np.random.default_rng(4)
        for k in range(260):
            P = (r_.choice([-1, 1]) * r_.uniform(2.6, 6.5), 0, r_.uniform(-1, 25))
            if cam.depth(P) < .3: continue
            c = cam.pt(P); hh = cam.rad(P, r_.uniform(.12, .3))
            if not (-50 < c[0] < W + 50 and -50 < c[1] < H + 50): continue
            for j in range(3):
                mid.stroke([c, (c[0] + (j - 1) * hh * .4 + r_.uniform(-.2, .2) * hh, c[1] - hh)], max(1, hh * .12), 1, "#3a4a34", alpha=.9, taper=(0, .8))
        hazec = tuple(np.clip(low * .9 + .06, 0, 1))
        img = D.compose([(far, dict(blur=2.0, haze=.5, haze_col=hazec)), (mid, {})], base=img)
        occl = np.maximum(occl, np.maximum(far.a, mid.a))
        def P_(q_): return cam.pt(q_) if cam.depth(q_) > 0 else (-9999, -9999)
        pts = dict(window=P_((hx + 2.9, 1.6, hz_)), verge_l=P_((-3.2, 0, 4.6)), verge_r=P_((3.2, 0, 4.6)), ditch=P_((4.6, 0, 4.6)), brk=brk)
        L = dict(glow=[(brk[0], brk[1], 600, (.95, .94, .9), .28)], haze=[(hz_y - 200, hz_y + 160, tuple(low), .3)] if 0 < hz_y < H else [], core=[])
        return dict(img=np.clip(img, 0, 1.5), occl=occl, pts=pts, L=L, cam=cam, horizon=hz_y)


def cast_hash():
    """the hash of this file + depthlight.py (the bake key every Keeper uses)"""
    return _filehash(__file__, D.__file__)
