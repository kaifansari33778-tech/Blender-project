"""genius_cast.py - the shared cast and set of 'genius_habits' (UNLEARN), Artist A owns it; B and C import it read-only.

Look: the crab_pulls depthlight look (warm ink, soft form + one core shadow, the source BEHIND, rim, glow, haze, one fixed grade
per shot). Helpers in the first part are COPIED from video/crab_pulls/build/crab_cast.py (Cam, form_m, the ball head and face,
hair on the ball, arm + ball hand, folds, lettering, grade18, clouds) - copied, never imported from the crab folder.

Contents (the genius cast, second part):
  Keeper                  kept pictures on disk keyed on the drawing source (one per artist cache folder)
  hero_head(), hero()     'you': white ball head, messy dark tuft, PENCIL behind the right ear, teal hoodie with mustard
                          drawstrings (hood stages), round ball hands; any yaw/pitch; faces via HSPEC(...)
  Cat                     the ginger-and-white shorthair built in 3D (ellipsoids, legs, tail, ears, real cat face) and painted
                          for any camera: poses sit, loaf, stand, walk, leap, curl, sit_paw, chatter, peek, frozen
  cat_cam()               a camera that puts the cat at a screen point and size from a chosen view (staged in 2D)
  Bedroom                 the ONE bedroom as a 3D layout (ray-cast walls / floor / window + alley + neighbour, furniture boxes,
                          bed, desk + lamp, drawers, chair, door, sofa) with a time of day (TOD)
  bulbs()                 the 5-bulb fairy-light string through any Cam: n_lit, sock on 2, flicker, charge of 5
  source_tag()            the screen-fixed source plate (cream text on a dark rounded plate, cap 38 px, x 80 y 236)
  clothes_mountain()      the clothes-chair pile through any Cam
  finish()                the shot-18 light pass + ONE fixed grade per shot (prm measured once on the shot's reference state)
No grain anywhere."""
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
        x0, y0 = xs.min() - 4, ys.min() - 4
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


if __name__ == "__main__":
    _check_ball(); print("ball ok")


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

# the hero's colours: ONE hat-free silhouette: tuft + pencil + teal hoodie with mustard strings
TEAL, TEAL_SH, TEAL_DK = "#2f9a98", "#164852", "#1d6a6c"
MUSTARD, MUSTARD_SH = "#e8b23a", "#8a5c18"
HAIR, HAIR_SH = "#2c201c", "#100a0c"
JOG, JOG_SH = "#80828c", "#3e3c48"
PENCIL, PENCIL_SH = "#f4c52e", "#b07a10"

# the cat: ginger-and-white domestic shorthair
GINGER, GINGER_SH, GINGER_DK = "#e48c3e", "#9c4a2a", "#b55a22"
FUR_W, FUR_W_SH = "#f6eee4", "#b9a6a8"
CAT_PINK, CAT_EYE = "#ec9a96", "#c9c43e"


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
    genius_cast.py, depthlight.py and `extra`. Returns (image, (x0, y0))."""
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


# ====================================================================== THE HERO ('you')
def HSPEC(**kw):
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def head_pt(hx, hy, r, X, Y, Z, yaw, pitch):
    """a head-local point (X toward the head's LEFT = screen right at yaw 0, Y up, Z out of the face; units of r) -> screen x, y, z"""
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2

def _hair_fn(lo, la):
    """short messy cropped hair: hairline high at the front, lower at the back, pointed fringe locks (never a wavy drip)"""
    a = np.abs(lo)
    hl = np.where(a < 50, 48 - 14 * (a / 50) ** 2, np.where(a < 110, 34 - 24 * (a - 50) / 60, 10 - 14 * np.clip((a - 110) / 60, 0, 1)))
    # pointed locks hanging over the hairline: a triangle wave, sharper and irregular
    # three sharp fringe points at the front and two at the temples
    for c0, wdt, dep in ((-22, 9, 9), (-2, 8, 7), (17, 9, 10), (-62, 10, 8), (60, 10, 7)):
        hl = hl - dep * np.clip(1 - np.abs(lo - c0) / wdt, 0, 1) ** 1.6
    return D.smoothstep(-1.0, 1.0, la - hl)

# tuft spikes: (base lon, base lat, base half-width, tip lon, tip lat, tip radius, bend)
TUFT = [(-30, 62, .2, -52, 66, 1.40, -.08), (-8, 70, .24, -12, 86, 1.62, .1), (16, 66, .2, 34, 74, 1.46, .12), (-18, 58, .16, -30, 80, 1.3, 0)]

def _v(lo, la, rad=1.0): return np.array(_sph(lo, la, rad))

def tuft_shape(hx, hy, r, yaw, pitch, k=1.0, flat=0.0):
    """the messy tuft: chunky tapered spikes from the crown, built on the ball (so it turns with the head). flat: 0..1 squashed to one side"""
    shapes, zs = [], []
    up = np.array([0, 1.0, 0])
    for (lo, la, hw, lo2, la2, rad, bend) in TUFT:
        B = _v(lo, la, 1.0); T = np.cross(up, B); T = T / (np.linalg.norm(T) + 1e-9)
        rad = 1 + (rad - 1) * k * (1 - .5 * flat)
        tipv = _v(lo2 + 50 * flat, la2 - 34 * flat, rad)
        midv = (B * 1.05 + tipv) / 2 + T * bend + B * .06
        b1, b2 = B * 1.01 - T * hw, B * 1.01 + T * hw
        P = lambda v: head_pt(hx, hy, r, float(v[0]), float(v[1]), float(v[2]), yaw, pitch)
        q1, q2, qt, qm = P(b1), P(b2), P(tipv), P(midv)
        qb = P(B * 1.01)
        dv = np.array(qt[:2]) - np.array(qb[:2]); dv = dv / (np.linalg.norm(dv) + 1e-9); ns = np.array([-dv[1], dv[0]])
        sw = np.linalg.norm(np.array(q2[:2]) - np.array(q1[:2]))
        if sw < hw * r * 1.6:      # seen edge-on (profile): keep the spike chunky on screen
            half = hw * r * .85
            q1 = (qb[0] - ns[0] * half, qb[1] - ns[1] * half, q1[2]); q2 = (qb[0] + ns[0] * half, qb[1] + ns[1] * half, q2[2])
        m1 = ((q1[0] + qm[0]) / 2, (q1[1] + qm[1]) / 2); m2 = ((q2[0] + qm[0]) / 2, (q2[1] + qm[1]) / 2)
        shapes.append(spline([q1[:2], (m1[0] * .7 + qm[0] * .3, m1[1] * .7 + qm[1] * .3), qt[:2], (m2[0] * .7 + qm[0] * .3, m2[1] * .7 + qm[1] * .3), q2[:2]], t=.6))
        zs.append((q1[2] + q2[2]) / 2)
    return D.path_union(*shapes), float(np.mean(zs))

def _sph(lo, la, rad=1.0):
    lo, la = math.radians(lo), math.radians(la)
    return rad * math.cos(la) * math.sin(lo), rad * math.sin(la), rad * math.cos(la) * math.cos(lo)

def pencil_2d(pl, a, b, w, L, rd=None, ink=6, rim=RIM, flip=False):
    """a yellow pencil from the point end a to the eraser end b (screen points), width w"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d) + 1e-9; t = d / Ln; n = np.array([-t[1], t[0]])
    def P(u, s): q = a + t * Ln * u + n * w * .5 * s; return (float(q[0]), float(q[1]))
    graphite = poly([P(0, 0), P(.05, .32), P(.05, -.32)])
    wood = poly([P(.05, .32), P(.15, 1), P(.15, -1), P(.05, -.32)])
    body = poly([P(.15, 1), P(.86, 1), P(.86, -1), P(.15, -1)])
    ferr = poly([P(.86, 1.04), P(.92, 1.04), P(.92, -1.04), P(.86, -1.04)])
    eras = spline([P(.92, 1.0), P(.985, .9), P(1.0, 0), P(.985, -.9), P(.92, -1.0)], t=.6)
    whole = D.path_union(graphite, wood, body, ferr, eras)
    pl.flat(wood, "#efcf9e"); pl.flat(graphite, "#3a3436")
    form(pl, body, PENCIL, light=L, shade=PENCIL_SH, core=.05, grad=.6, rim=rim, rim_dir=rd, rim_px=3, ink=0, R=w * .5, smooth=.3)
    bm = rast(body).full()
    pl.stroke([P(.16, -.33), P(.85, -.33)], w * .12, w * .12, "#fff3b0", alpha=.75, clip=bm, taper=(0, 0))
    pl.stroke([P(.16, .3), P(.85, .3)], w * .1, w * .1, "#b07a10", alpha=.55, clip=bm, taper=(0, 0))
    form(pl, ferr, "#c8c6bc", light=L, shade="#6e6c68", core=.1, spec=(.5, 10), ink=0, R=w * .3)
    for u in (.875, .905): pl.stroke([P(u, 1), P(u, -1)], 1.5, 1.5, "#6e6c68", alpha=.8, taper=(0, 0))
    form(pl, eras, "#ec8c90", light=L, shade="#9a4a52", core=.1, ink=0, R=w * .3)
    pl.ink(whole, ink, INK_W)

def hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, tuft=1.0, tuft_flat=0.0, pencil=True, hood_up=0.0,
              paper=None):
    """the hero's head at any yaw/pitch: ball, short messy hair, tuft, face, ears, the PENCIL behind the RIGHT ear (head X = -1).
    Draw upright; for a rolled head (lying), draw into its own Plane and roll_plane() it with unroll_light(L)."""
    # pencil endpoints (head-local): resting in the groove over the right ear, point forward-down, eraser back-up
    pa = head_pt(hx, hy, r, -1.05, .02, .44, yaw, pitch); pb = head_pt(hx, hy, r, -.98, .44, -.64, yaw, pitch)
    pm = head_pt(hx, hy, r, -1.08, .22, 0, yaw, pitch)
    pen_front = pm[2] > -.18
    if pencil and not pen_front:
        pencil_2d(p, pa[:2], pb[:2], r * .13, L, rd, ink=ink * .5, rim=rim)
    ts, tz = tuft_shape(hx, hy, r, yaw, pitch, tuft, tuft_flat)
    if tuft and tz < -.15:
        form(p, ts, HAIR, light=L, shade=HAIR_SH, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=max(3, r * .04), ink=ink * .85, R=r * .12)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    paint_hair(p, hx, hy, r, yaw, pitch, HAIR, _hair_fn, L, rim=rim, rim_dir=rd, ink=ink * .8, vol=1.05, locks=7, seed=3, shade=HAIR_SH)
    if tuft and tz >= -.15:
        form(p, ts, HAIR, light=L, shade=HAIR_SH, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=max(3, r * .04), ink=ink * .85, R=r * .12)
        tm = rast(ts).full()
        for (lo, la, hw, lo2, la2, rad, bend) in TUFT[:3]:
            q0 = head_pt(hx, hy, r, *_sph(lo, la + 4, 1.05), yaw, pitch); q1 = head_pt(hx, hy, r, *_sph(lo2 + 50 * tuft_flat, la2 - 34 * tuft_flat, 1 + (rad - 1) * tuft * .75), yaw, pitch)
            p.stroke([q0[:2], q1[:2]], r * .035, 1, "#6a5048", alpha=.6, clip=tm, taper=(.2, .7))
    if paper is not None: paper(p)
    if pencil and pen_front:
        pencil_2d(p, pa[:2], pb[:2], r * .13, L, rd, ink=ink * .5, rim=rim)
    draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    return dict(pencil=(pa[:2], pb[:2]), crown=head_pt(hx, hy, r, 0, 1, 0, yaw, pitch)[:2])


def hero_torso(p, hx, hy, r, yaw, L, rd, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, R=None):
    """the hoodie torso under a head at yaw (pear/bean seen at a yaw; runs off the frame for chest-up). Returns (mask full, path, info)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    top = hy + r * .72
    for t in np.linspace(0, 1, 16):
        y = top + (hy + r * bottom - top) * t
        wf = r * w * (.62 + .58 * math.sin(min(1, t / .32) * math.pi / 2) + .1 * min(1, t / .8))
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, t * 3) + lean * t
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.8)
    m = form(p, shp, TEAL, light=L, shade=TEAL_SH, core=.1, grad=.8, bounce="#5a6a7a", bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
             ink=ink, ao=.5, ao_r=24, R=R or r * 1.6)
    return m.full(), shp, dict(sh_l=pts_l[3], sh_r=pts_r[3], fx=hx + math.sin(a) * r * .55 - math.sin(a) * r * .22, a=a)

def hood_back(p, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, stage=0.0):
    """the hood bunched behind the neck (drawn BEHIND the torso for front views, OVER it for rear views)"""
    a = math.radians(yaw); s = math.sin(a); cb = math.cos(a)
    cx = hx - s * r * .55; cy = hy + r * (.92 - .25 * max(0, -cb))
    rx = r * (1.05 + .1 * abs(s)); ry = r * (.5 + .22 * max(0, -cb))
    shp = spline([(cx - rx, cy + ry * .2), (cx - rx * .7, cy - ry * .8), (cx, cy - ry * 1.05), (cx + rx * .7, cy - ry * .8), (cx + rx, cy + ry * .2),
                  (cx + rx * .6, cy + ry * .95), (cx - rx * .6, cy + ry * .95)], t=.8)
    m = form(p, shp, mix(TEAL, "#000000", .06), light=L, shade=TEAL_SH, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=r * .45)
    if cb < .2:   # seen from behind: the hood's opening lip and a centre fold
        mm = m.full()
        p.stroke([(cx - rx * .75, cy - ry * .45), (cx, cy - ry * .75), (cx + rx * .75, cy - ry * .45)], ink * .6, ink * .6, INK_W, clip=mm)
        p.stroke([(cx - rx * .7, cy - ry * .3), (cx, cy - ry * .55), (cx + rx * .7, cy - ry * .3)], r * .12, r * .12, TEAL_SH, alpha=.6, clip=mm, blur=3)
        p.stroke([(cx, cy - ry * .2), (cx + s * r * .1, cy + ry * .8)], ink * .5, 1, INK_W, alpha=.8, clip=mm, taper=(.2, .5))
    return m

def hoodie_front(p, bm, hx, hy, r, yaw, L, rd, ink=13, strings=True, pocket=True, rim=RIM, bottom=6.5, swing=0.0):
    """neck opening, the hood's front edges, mustard drawstrings with aglets, kangaroo pocket, seams, folds (clipped to the torso)"""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    fx = hx + s * r * .42
    if cb > -.25:
        # neck opening: the crossed hood edges under the chin
        k = max(.25, cb)
        nl = (fx - r * .62 * k, hy + r * .82); nr = (fx + r * .62 * k, hy + r * .82)
        cross = (fx, hy + r * 1.28)
        for e in ((nl, cross), (nr, cross)):
            band = D.taper_poly([e[0], ((e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2 + r * .05), e[1]], r * .24, r * .2, taper=(.1, .3))
            form(p, band, mix(TEAL, "#ffffff", .05), light=L, shade=TEAL_SH, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .1, clip=bm)
        if strings:
            for sg in (-1, 1):
                ex_ = fx + sg * r * .2 * k; ey = hy + r * 1.12
                if cb < .35 and sg * s < 0: continue
                p.flat(ellipse(ex_, ey, r * .045, r * .04), "#d8d0c0", clip=bm); p.ink(ellipse(ex_, ey, r * .045, r * .04), 2.5, INK_W)
                ln = r * (1.05 + .12 * sg)
                end = (ex_ + sg * r * .06 + swing * r * .25, ey + ln)
                pts = [(ex_, ey), (ex_ + sg * r * .02 + swing * r * .1, ey + ln * .5), end]
                p.stroke(pts, r * .075 + 2, r * .07 + 2, INK_W, taper=(0, 0))
                p.stroke(pts, r * .055, r * .05, MUSTARD, taper=(0, 0))
                p.stroke([(x - r * .012, y) for x, y in pts[:2]], r * .018, r * .015, "#fff0b0", alpha=.7, taper=(.1, .1))
                tip = D.taper_poly([end, (end[0] + swing * r * .04, end[1] + r * .16)], r * .085, r * .075, taper=(0, 0))
                form(p, tip, "#c8c2b4", light=L, shade="#6e6a64", core=.1, spec=(.6, 8), ink=3, R=r * .03)
        if pocket and cb > .1:
            py0 = hy + r * 3.15; pw = r * 1.05 * max(.4, cb)
            pk = spline([(fx - pw, py0 + r * .1), (fx + pw, py0 + r * .1), (fx + pw * 1.12, py0 + r * 1.05), (fx - pw * 1.12, py0 + r * 1.05)], t=.25)
            form(p, pk, mix(TEAL, "#000000", .04), light=L, shade=TEAL_SH, core=.08, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .55, R=r * .3, clip=bm)
            for sg in (-1, 1):  # the pocket's slanted hand openings
                p.stroke([(fx + sg * pw * .98, py0 + r * .15), (fx + sg * pw * 1.1, py0 + r * .95)], r * .07, r * .07, TEAL_SH, alpha=.7, clip=bm)
            p.stroke([(fx - pw * .9, py0 + r * .18), (fx + pw * .9, py0 + r * .18)], 2.5, 2.5, "#9ad8d0", alpha=.5, clip=bm, taper=(0, 0))
    # side seam, shoulder seam, folds and soft mottle
    sx = hx - s * r * .2 - math.copysign(r * .95, s if abs(s) > .05 else 1) * abs(cb) * .1 + (-r * .9 * s)
    if abs(s) > .3:
        p.stroke([(hx - s * r * 1.05, hy + r * 1.3), (hx - s * r * 1.15, hy + r * bottom)], 3, 3, TEAL_SH, alpha=.5, clip=bm, taper=(0, 0))
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.6), (hx - r * .2, hy + r * 5.0)], [(hx + r * .3, hy + r * 4.4), (hx + r * .8, hy + r * 4.9)]],
          w=r * .2, dark="#07161a", lit="#a8f0e0", a=.42, blur=r * .06, light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), TEAL_DK, n=9, r=(r * .3, r * .8), a=.18, seed=int(abs(yaw)) + 3)

def harm(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, col=TEAL, rim=RIM, cuff=True, hold=None, dark=0.0):
    """a hoodie sleeve as ONE tube from the shoulder + rib cuff + the round ball hand (no digits). hold(p, hand): a prop drawn
    after the ball so it sinks into the grip."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    col = mix(col, "#000000", dark)
    d = hand - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    w = w or hr * 1.2
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(hand)], 30)
    k = max(3, int(len(sp) * .86))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp, w * 2.1, w * 1.7, taper=(0, 0))
    form(p, sleeve, col, light=L, shade=mix(TEAL_SH, "#000000", dark), core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=w)
    x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
    if cuff:
        cb = D.taper_poly([(x - tx * w * .55, y - ty * w * .55), (x, y)], w * 1.75, w * 1.7, taper=(0, 0))
        form(p, cb, mix(col, "#000000", .14), light=L, shade=mix(TEAL_SH, "#000000", .2), core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .4)
        cm = rast(cb).full()
        for j in range(-3, 4):
            q = (x - tx * w * .28 + nx * w * .24 * j, y - ty * w * .28 + ny * w * .24 * j)
            p.stroke([(q[0] - tx * w * .22, q[1] - ty * w * .22), (q[0] + tx * w * .22, q[1] + ty * w * .22)], 2.2, 2.2, TEAL_SH, alpha=.65, clip=cm, taper=(0, 0))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    form(p, ball, SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .95 * sg, y2 + ny2 * w * .95 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .55 - tx2 * w * .3, by - ny2 * sg * w * .55 - ty2 * w * .3)], ink * .5, 1, INK_W, alpha=.85, taper=(0, .6))
    return tuple(el)

def hero(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, bottom=6.5, arms=(), w=1.0, lean=0.0, head=True, tuft=1.0,
         tuft_flat=0.0, strings=True, pocket=True, swing=0.0, paper=None, head_dx=0.0, head_dy=0.0):
    """the hero chest-up (or to `bottom` head radii) at yaw/pitch. arms: list of dict(sh=(x,y) or 'near'/'far', hand=(x,y), bend, hold, front)
    (front=False arms are drawn before the torso). Returns dict of anchors."""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * 1.35
    anchors = dict(near=(hx + math.copysign(r * 1.05, s if abs(s) > .02 else 1) * max(.35, abs(cb)) + s * r * .1, shy),
                   far=(hx - math.copysign(r * 1.05, s if abs(s) > .02 else 1) * max(.35, abs(cb)) - s * r * .35, shy),
                   left=(hx - r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy))
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        harm(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim,
             hold=ar.get("hold"), dark=ar.get("dark", 0.0))
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if cb > -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim)
    bm, shp, info = hero_torso(p, hx, hy, r, yaw, L, rd, ink, bottom, w, lean, rim)
    hoodie_front(p, bm, hx, hy, r, yaw, L, rd, ink, strings=strings, pocket=pocket, rim=rim, bottom=bottom, swing=swing)
    if cb <= -.2: hood_back(p, hx, hy, r, yaw, L, rd, ink, rim)
    # neck shadow under the head on the hoodie
    p.multiply(ellipse(hx + s * r * .1, hy + r * .95, r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        out.update(hero_head(p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rim, tuft=tuft, tuft_flat=tuft_flat, paper=paper))
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out


# ====================================================================== THE CAT (a real ginger-and-white shorthair, built in 3D)
def _rx(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c])
def _ry(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def _rz(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]])

def cat_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 2.0, 0), f=2400.0, roll=0.0):
    """a camera that sees the cat (cat units: head radius 1, cat frame x = the cat's LEFT, y up, z = its face direction) from
    view_yaw (0 = in front of its face, 90 = at its left side: profile facing screen LEFT, -90: facing RIGHT, 180 = behind)
    and view_pitch (+ = from above), with the anchor point at screen (cx, cy) and px_per_unit pixels per unit there."""
    a, p = math.radians(view_yaw), math.radians(view_pitch)
    d = f / px_per_unit
    A = np.array(anchor, float)
    eye = A + d * np.array([math.sin(a) * math.cos(p), math.sin(p), math.cos(a) * math.cos(p)])
    up = (0, 1, 0) if abs(view_pitch) < 89 else (0, 0, -1 if view_pitch > 0 else 1)
    return Cam(tuple(eye), tuple(A), up=up, f=f, cx=cx, cy=cy, roll=roll)

def _leg(top, knee, paw, r0, r1):
    return dict(pts=[np.array(top, float), np.array(knee, float), np.array(paw, float)], r=(r0, (r0 + r1) / 2, r1))

class Cat:
    """pose: sit, sit_paw, loaf, stand, walk, leap, curl, peek, frozen, chatter (= sit, head up, mouth open)
    head_yaw (+ turns its face to ITS left), head_pitch (+ chin down), eyes 'open' | 'half' | 'closed' | 'wide' | 'slit',
    look (x, y) in -1..1 (pupil offset in the eye), lid 0..1 (extra upper lid), mouth 'closed' | 'open' | 'chatter',
    pupils 'slit' | 'round' | 'huge', ears 'up' | 'forward' | 'back', paw: (x, y, z) target of the LEFT front paw (cat units),
    step 0..1 (walk phase), tail: optional list of points"""
    def __init__(self, pose="sit", head_yaw=0.0, head_pitch=0.0, eyes="open", look=(0, 0), lid=0.0, mouth="closed",
                 pupils="slit", ears="up", paw=None, step=0.0, tail=None, chin_up=0.0, seed=0, head_roll=0.0):
        self.pose, self.hy_, self.hp_, self.eyes, self.look, self.lid = pose, head_yaw, head_pitch, eyes, look, lid
        self.mouth, self.pupils, self.ears, self.paw, self.step, self.tail_pts, self.seed = mouth, pupils, ears, paw, step, tail, seed
        self.head_roll = head_roll
        self.build()

    # ---------------------------------------------------------------- the model, by pose
    def build(self):
        P = self.pose
        self.blobs = []           # trunk ellipsoids: (centre, (ax, ay, az), tilt_x deg)
        self.legs = []            # leg chains (drawn as tubes + a white paw)
        self.feet = []            # loose white paws / hind feet ellipsoids: (centre, axes)
        self.hc = None; self.hr = (1.12, .94, .96)
        if P in ("sit", "sit_paw", "chatter"):
            self.blobs = [((0, 1.25, -.75), (1.28, 1.2, 1.35), 0), ((0, 1.55, -.05), (1.05, 1.05, 1.1), 0),
                          ((0, 2.35, .2), (.95, 1.4, .95), -12), ((0, 3.05, .4), (.82, .72, .78), 0)]
            self.hc = np.array([0, 3.85, .62])
            pawL = self.paw if (P == "sit_paw" and self.paw is not None) else (.42, .2, 1.0)
            kneeL = ((.5 + pawL[0]) / 2 + .05, (2.1 + pawL[1]) / 2 + (.25 if P == "sit_paw" else 0), (.5 + pawL[2]) / 2 + (.35 if P == "sit_paw" else .1))
            self.legs = [_leg((.45, 2.15, .5), kneeL, pawL, .33, .25), _leg((-.45, 2.15, .5), (-.46, 1.15, .78), (-.42, .2, 1.0), .33, .25)]
            self.feet = [((.95, .16, -.05), (.34, .18, .6)), ((-.95, .16, -.05), (.34, .18, .6))]
            self.tail = self.tail_pts or [(.3, .32, -1.95), (1.15, .18, -1.45), (1.45, .14, -.3), (1.15, .13, .75), (.75, .13, 1.2)]
            self.chest = ((0, 2.15, .95), (.55, .85, .3))
        elif P == "loaf":
            self.blobs = [((0, .88, -.35), (1.3, .92, 1.85), 0), ((0, 1.05, .85), (1.05, .92, .8), 0)]
            self.hc = np.array([0, 2.05, 1.55])
            self.feet = [((.4, .18, 1.4), (.3, .18, .34)), ((-.4, .18, 1.4), (.3, .18, .34))]
            self.tail = self.tail_pts or [(.55, .3, -2.05), (1.3, .2, -1.2), (1.4, .16, .2), (1.0, .14, 1.25)]
            self.chest = ((0, 1.25, 1.62), (.55, .55, .2))
        elif P in ("stand", "walk", "frozen"):
            ph = self.step * 2 * math.pi if P == "walk" else 0.0
            sw = .38 * math.sin(ph); sw2 = .38 * math.sin(ph + math.pi)
            self.blobs = [((0, 2.15, -.1), (.92, .86, 1.85), 0), ((0, 2.3, 1.25), (.86, .95, .8), -10), ((0, 2.2, -1.3), (.92, .95, .85), 0)]
            self.hc = np.array([0, 3.05, 2.3])
            fl = (.42, .18 + (.9 if P == "frozen" else max(0, math.sin(ph)) * .35), 1.55 + sw + (.25 if P == "frozen" else 0))
            fr = (-.42, .18 + max(0, math.sin(ph + math.pi)) * .35, 1.55 + sw2)
            self.legs = [_leg((.42, 2.1, 1.35), (.44, 1.1 + (.5 if P == "frozen" else 0), 1.5 + sw * .5 + (.45 if P == "frozen" else 0)), fl, .32, .24),
                         _leg((-.42, 2.1, 1.35), (-.44, 1.1, 1.5 + sw2 * .5), fr, .32, .24),
                         _leg((.55, 2.05, -1.35), (.55, 1.0, -1.85 + sw2 * .3), (.5, .18 + max(0, math.sin(ph + math.pi)) * .3, -1.4 + sw2), .42, .24),
                         _leg((-.55, 2.05, -1.35), (-.55, 1.0, -1.85 + sw * .3), (-.5, .18 + max(0, math.sin(ph)) * .3, -1.4 + sw), .42, .24)]
            self.tail = self.tail_pts or [(0, 2.55, -2.05), (0, 3.4, -2.75), (.1, 4.4, -2.75), (.35, 4.95, -2.25)]
            self.chest = ((0, 2.0, 1.75), (.5, .7, .25))
        elif P == "leap":
            self.blobs = [((0, 3.0, -.1), (.78, .74, 2.3), -8), ((0, 3.25, 1.5), (.78, .8, .75), -12), ((0, 2.85, -1.6), (.85, .85, .85), 0)]
            self.hc = np.array([0, 3.75, 2.55])
            self.legs = [_leg((.4, 3.1, 1.7), (.42, 2.9, 2.7), (.42, 2.75, 3.65), .3, .23), _leg((-.4, 3.1, 1.7), (-.42, 2.7, 2.6), (-.42, 2.5, 3.45), .3, .23),
                         _leg((.5, 2.8, -1.7), (.52, 2.2, -2.6), (.5, 2.3, -3.6), .4, .22), _leg((-.5, 2.8, -1.7), (-.52, 2.0, -2.5), (-.5, 2.1, -3.45), .4, .22)]
            self.tail = self.tail_pts or [(0, 3.2, -2.2), (0, 3.5, -3.3), (.1, 3.9, -4.3), (.2, 4.4, -5.0)]
            self.chest = ((0, 2.75, 1.7), (.5, .6, .3))
        elif P == "curl":
            self.blobs = [((0, .85, 0), (1.7, .85, 1.55), 0), ((.9, .8, .9), (.9, .75, .8), 0)]
            self.hc = np.array([.95, 1.05, 1.35]); self.hr = (1.05, .9, .92)
            self.feet = [((-.2, .3, 1.75), (.3, .16, .3))]
            self.tail = self.tail_pts or [(-1.5, .35, -.6), (-1.6, .3, .7), (-.8, .5, 1.6), (.3, .6, 2.0)]
            self.chest = None
        elif P == "peek":
            self.blobs = [((0, 2.2, .1), (.85, .75, .7), 0)]
            self.hc = np.array([0, 3.05, .55])
            self.feet = [((.62, 2.35, 1.0), (.3, .2, .38)), ((-.62, 2.35, 1.0), (.3, .2, .38))]
            self.tail = None
            self.chest = ((0, 2.3, .72), (.45, .45, .15))
        else:
            raise ValueError(P)

    # ---------------------------------------------------------------- geometry helpers
    def hrot(self, v):
        """head-local direction -> cat frame (head yaw, pitch, roll)"""
        v = _rz(np.asarray(v, float), self.head_roll)
        v = _rx(v, self.hp_)
        return _ry(v, self.hy_)

    def hpt(self, X, Y, Z, rad=1.0):
        """a point on/near the head surface from head-local unit coordinates (X to its left, Y up, Z out of the face)"""
        ax, ay, az = self.hr
        return self.hc + self.hrot(np.array([X * ax, Y * ay, Z * az]) * rad)

    def front_z(self, X, Y):
        return math.sqrt(max(0.0, 1 - X * X - Y * Y))

    # ---------------------------------------------------------------- paint
    def paint(self, pl, cam, L=(-.5, -.55, .65), rd=(1, -.3, 0), ink=10, rim=RIM, M=None, night=False, detail=1.0):
        """M: optional (origin, heading deg, scale) placing the cat in a world; default: cat frame = world"""
        if M is None: M = ((0, 0, 0), 0.0, 1.0)
        O, hd, sc = np.array(M[0], float), M[1], M[2]
        def W_(p): return O + _ry(np.asarray(p, float), hd) * sc
        self._W = W_; self.cam = cam
        def S(p): return cam.pt(W_(p))
        def depth(p): return cam.depth(W_(p))
        def rad(p, r): return cam.rad(W_(p), r * sc)
        items = []
        # trunk = union of the blobs, one form with its markings
        if self.blobs:
            items.append((np.mean([depth(c) for c, _, _ in self.blobs]) + .05 * sc, "trunk", None))
        for i, lg in enumerate(self.legs):
            items.append((depth(lg["pts"][0]) * .5 + depth(lg["pts"][2]) * .5, "leg", i))
        for i, ft in enumerate(self.feet):
            items.append((depth(ft[0]), "foot", i))
        if self.tail:
            n = len(self.tail); h = n // 2 + 1
            items.append((np.mean([depth(q) for q in self.tail[:h]]), "tail", (0, h)))
            items.append((np.mean([depth(q) for q in self.tail[h - 1:]]), "tail", (h - 1, n)))
        items.append((depth(self.hc) - .2 * sc, "head", None))
        items.sort(key=lambda t: -t[0])
        Lc = L
        for _, kind, k in items:
            if kind == "trunk": self._trunk(pl, cam, S, Lc, rd, ink, rim, sc)
            elif kind == "leg": self._leg(pl, cam, S, rad, Lc, rd, ink, rim, self.legs[k])
            elif kind == "foot": self._foot(pl, cam, Lc, rd, ink, rim, self.feet[k], W_)
            elif kind == "tail": self._tail(pl, cam, S, rad, Lc, rd, ink, rim, k)
            elif kind == "head": self._head(pl, cam, S, Lc, rd, ink, rim, sc, night, detail)
        return self

    def _ell(self, cam, C, axes, tilt=0.0):
        W_ = self._W
        ax = [_rx(np.array(v, float), tilt) for v in ((axes[0], 0, 0), (0, axes[1], 0), (0, 0, axes[2]))]
        sc = np.linalg.norm(W_((1, 0, 0)) - W_((0, 0, 0)))
        Cw = W_(C); axw = [ (W_(np.array(C) + a) - Cw) for a in ax]
        return ellipsoid_path(cam, Cw, axw, n=12)

    def _trunk(self, pl, cam, S, L, rd, ink, rim, sc):
        shapes = [self._ell(cam, c, a, t) for c, a, t in self.blobs]
        path = D.path_union(*shapes)
        m = rast(path, pad=10)
        alb = Plane(); alb.rgb[:] = D.C(GINGER); alb.a[:] = 1
        # white chest / belly bib
        if self.chest is not None:
            c, a = self.chest
            Cw = self._W(c); toward = cam.e - Cw
            nrm = self._W(np.array(c) + np.array([0, 0, 1.0])) - Cw
            if nrm @ toward > -.2:
                bib = self._ell(cam, c, a, 0)
                alb.flat(bib, FUR_W, blur=2)
        stripes = Plane()
        for (c, a, t) in self.blobs[:3]:
            for j, u in enumerate(np.linspace(-.7, .7, 5)):
                pts = []
                for th in np.linspace(-1.35, 1.35, 13):
                    q = np.array([math.sin(th) * a[0], math.cos(th) * a[1], u * a[2] + .08 * math.sin(th * 3 + j)])
                    q = _rx(q, t) + np.array(c)
                    nq = self._W(q) - self._W(c)
                    if nq @ (cam.e - self._W(q)) > 0: pts.append(S(q))
                if len(pts) > 2:
                    wpx = max(3.0, cam.rad(self._W(c), .16 * sc))
                    stripes.stroke(pts, wpx, wpx * .4, GINGER_DK, alpha=.75, taper=(.3, .4))
        sa = stripes.a[..., None]
        alb.rgb[:] = alb.rgb * (1 - sa) + np.array(D.C(GINGER_DK), np.float32) * sa
        if self.chest is not None and self.chest[1][0] > 0:
            pass
        form_alb(pl, m, m.crop_of(alb.rgb), light=L, core=.06, grad=.75, rim=rim, rim_dir=rd, rim_px=10, ink=ink, R=None, smooth=.25,
                 bounce="#c89a8a", bounce_k=.25)
        # fur tufts at the chest edge and the belly
        self.trunk_mask = m

    def _leg(self, pl, cam, S, rad, L, rd, ink, rim, lg):
        a, b, c = [np.array(q) for q in lg["pts"]]
        Wa, Wb, Wc = self._W(a), self._W(b), self._W(c)
        r0, r1, r2 = lg["r"]
        up = tube_path(cam, Wa, Wb, r0 * np.linalg.norm(self._W((1, 0, 0)) - self._W((0, 0, 0))), r1 * np.linalg.norm(self._W((1, 0, 0)) - self._W((0, 0, 0))))
        sc = np.linalg.norm(self._W((1, 0, 0)) - self._W((0, 0, 0)))
        lo = tube_path(cam, Wb, Wc, r1 * sc, r2 * sc)
        shp = D.path_union(up, lo)
        m = rast(shp, pad=8)
        alb = Plane(); alb.rgb[:] = D.C(GINGER); alb.a[:] = 1
        # white sock on the lower third + the paw
        ps = cam.pt(Wc); pb_ = cam.pt(Wb)
        alb.flat(ellipse(ps[0] * .75 + pb_[0] * .25, ps[1] * .75 + pb_[1] * .25, cam.rad(Wc, r2 * sc) * 1.6, cam.rad(Wc, r2 * sc) * 2.0), FUR_W, blur=3)
        stripes = Plane()
        for t in (.25, .5):
            q = Wa + (Wb - Wa) * t; d = cam.sdir(Wa, Wb); qq = cam.pt(q); rr = cam.rad(q, r0 * sc)
            stripes.stroke([(qq[0] - d[1] * rr, qq[1] + d[0] * rr), (qq[0] + d[0] * rr * .2, qq[1] + d[1] * rr * .2), (qq[0] + d[1] * rr * .9, qq[1] - d[0] * rr * .9)],
                           rr * .35, rr * .15, GINGER_DK, alpha=.7)
        sa = stripes.a[..., None]; alb.rgb[:] = alb.rgb * (1 - sa) + np.array(D.C(GINGER_DK), np.float32) * sa
        form_alb(pl, m, m.crop_of(alb.rgb), light=L, core=.08, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .9, smooth=.3)
        # the paw: a white oval at the end with two toe lines
        pr = cam.rad(Wc, r2 * sc * 1.25)
        dv = cam.sdir(Wb, Wc)
        pw = ellipse(ps[0] + dv[0] * pr * .35, ps[1] + dv[1] * pr * .35 + pr * .15, pr * 1.15, pr * .8)
        form(pl, pw, FUR_W, light=L, shade=FUR_W_SH, core=.12, grad=.6, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=pr * .8)
        for sg in (-.35, .35):
            pl.stroke([(ps[0] + sg * pr + dv[0] * pr * .35, ps[1] + pr * .45), (ps[0] + sg * pr * .9 + dv[0] * pr * .35, ps[1] + pr * .8)], 2.5, 1, INK_W, alpha=.8, taper=(.2, .4))

    def _foot(self, pl, cam, L, rd, ink, rim, ft, W_):
        c, a = ft
        shp = self._ell(cam, c, a, 0)
        m = form(pl, shp, FUR_W, light=L, shade=FUR_W_SH, core=.12, grad=.6, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8)
        # toe lines on the front end
        tip = cam.pt(W_(np.array(c) + np.array([0, 0, a[2] * .85]))); ctr = cam.pt(W_(c)); rr = cam.rad(W_(c), a[0])
        for sg in (-.4, .4):
            pl.stroke([(tip[0] + sg * rr * .9, tip[1] - rr * .1), (tip[0] * .8 + ctr[0] * .2 + sg * rr * .8, tip[1] * .8 + ctr[1] * .2)], 2.5, 1, INK_W, alpha=.7, taper=(.2, .4))

    def _tail(self, pl, cam, S, rad, L, rd, ink, rim, rng_):
        i0, i1 = rng_
        pts_w = [self._W(q) for q in self.tail[i0:i1]]
        n_all = len(self.tail)
        sc = np.linalg.norm(self._W((1, 0, 0)) - self._W((0, 0, 0)))
        sp = [cam.pt(q) for q in pts_w]
        widths = [cam.rad(q, (.27 - .1 * ((i0 + j) / max(1, n_all - 1))) * sc) for j, q in enumerate(pts_w)]
        if len(sp) < 2: return
        tp = D.taper_poly(sp, widths[0] * 2, widths[-1] * 2, taper=(0, .25 if i1 == n_all else 0))
        m = rast(tp, pad=8)
        alb = Plane(); alb.rgb[:] = D.C(GINGER); alb.a[:] = 1
        samp = D.sample_spline(sp, 30)
        for j in range(3, 30, 5):
            x, y, tx, ty = samp[j]; ww = widths[0] * 1.05
            alb.stroke([(x - ty * ww, y + tx * ww), (x + tx * ww * .3, y + ty * ww * .3), (x + ty * ww, y - tx * ww)], ww * .45, ww * .3, GINGER_DK, alpha=.8)
        if i1 == n_all:   # a dark ringed tip
            x, y, _, _ = samp[-1]; alb.flat(ellipse(x, y, widths[-1] * 2.2, widths[-1] * 2.2), GINGER_DK, alpha=.8, blur=2)
        form_alb(pl, m, m.crop_of(alb.rgb), light=L, core=.08, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .85, smooth=.3)

    def _head(self, pl, cam, S, L, rd, ink, rim, sc, night, detail):
        W_ = self._W
        hc = self.hc
        def HS(X, Y, Z, rad=1.0): return cam.pt(W_(self.hpt(X, Y, Z, rad)))
        def facing(X, Y, Z):
            p = W_(self.hpt(X, Y, Z)); n = W_(self.hc + self.hrot(np.array([X, Y, Z]))) - W_(self.hc)
            return float(unit(n) @ unit(cam.e - p))
        # ears first (the head covers their base)
        ear_set = {"up": (0, 0), "forward": (8, -6), "back": (-30, 22)}[self.ears]
        for sg in (-1, 1):
            b1 = (sg * .28, .78, .22); b2 = (sg * .92, .42, .05); tip = (sg * (.86 + ear_set[1] * .01), 1.42 - abs(ear_set[1]) * .006, .1 + ear_set[0] * .012)
            pts3 = [self.hpt(*b1), self.hpt(*tip), self.hpt(*b2)]
            back3 = [self.hpt(b1[0] * 1.05, b1[1], b1[2] - .38), self.hpt(b2[0], b2[1] + .05, b2[2] - .38)]
            sp = [cam.pt(W_(q)) for q in pts3]
            spb = [cam.pt(W_(q)) for q in back3]
            mid_b = ((sp[0][0] + sp[2][0]) / 2, (sp[0][1] + sp[2][1]) / 2)
            ear = D.path_union(spline([sp[0], (sp[0][0] * .5 + sp[1][0] * .5 - (mid_b[0] - sp[1][0]) * .05, sp[0][1] * .5 + sp[1][1] * .5), sp[1],
                          (sp[2][0] * .5 + sp[1][0] * .5, sp[2][1] * .5 + sp[1][1] * .5), sp[2], (mid_b[0], mid_b[1] + 4)], t=.45),
                          hull([sp[0], sp[1], sp[2], spb[0], spb[1]]))
            # does the inside of the ear face the lens?
            e_n = np.cross(W_(pts3[1]) - W_(pts3[0]), W_(pts3[2]) - W_(pts3[0])) * (-sg)
            inner_vis = float(unit(e_n) @ unit(cam.e - W_(pts3[1]))) > -.05
            m = form(pl, ear, GINGER, light=L, shade=GINGER_SH, core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .9, R=None)
            if inner_vis:
                c_ = ((sp[0][0] + sp[1][0] + sp[2][0]) / 3, (sp[0][1] + sp[1][1] + sp[2][1]) / 3)
                inner = poly([(c_[0] + (q[0] - c_[0]) * .62, c_[1] + (q[1] - c_[1]) * .62 + 3) for q in (sp[0], sp[1], sp[2])])
                pl.flat(inner, CAT_PINK, clip=m.full(), blur=1.5)
                for k in range(3):   # ear tufts: pale hairs from the inner base
                    t_ = .3 + .2 * k
                    a_ = (sp[0][0] * (1 - t_) + sp[2][0] * t_, sp[0][1] * (1 - t_) + sp[2][1] * t_)
                    pl.stroke([a_, (a_[0] * .5 + sp[1][0] * .5, a_[1] * .5 + sp[1][1] * .5)], 2.5, 1, "#fff6ea", alpha=.8, clip=m.full(), taper=(.1, .5))
        # head silhouette: the skull ellipsoid + cheek fluff (wide jowls)
        ax, ay, az = self.hr
        hw = W_(hc)
        axw = [W_(hc + self.hrot(np.array(v))) - hw for v in ((ax, 0, 0), (0, ay, 0), (0, 0, az))]
        skull = ellipsoid_path(cam, hw, axw, n=14)
        cheeks = []
        for sg in (-1, 1):
            c3 = W_(self.hpt(sg * .62, -.42, .45)); cr = cam.rad(c3, .52 * sc)
            cc = cam.pt(c3); cheeks.append(ellipse(cc[0], cc[1], cr, cr * .82))
            # fluff points at the jowl edge
            tipf = cam.pt(W_(self.hpt(sg * 1.16, -.45, .1))); base1 = cam.pt(W_(self.hpt(sg * .95, -.2, .3))); base2 = cam.pt(W_(self.hpt(sg * .85, -.7, .3)))
            cheeks.append(poly([base1, tipf, base2]))
        muzzle = W_(self.hpt(0, -.5, .78)); mr = cam.rad(muzzle, .42 * sc); mc = cam.pt(muzzle)
        cheeks.append(ellipse(mc[0], mc[1], mr * 1.05, mr * .8))
        path = D.path_union(skull, *cheeks)
        m = rast(path, pad=10)
        alb = Plane(); alb.rgb[:] = D.C(GINGER); alb.a[:] = 1
        hm = m.full()
        # white blaze: narrow on the nose bridge, widening over the muzzle and chin
        bl = [(-.07, .62), (.07, .62), (.13, .18), (.36, -.18), (.5, -.5), (.32, -.86), (0, -.98), (-.32, -.86), (-.5, -.5), (-.36, -.18), (-.13, .18)]
        bpts = []
        for X, Y in bl:
            Z = self.front_z(min(.99, abs(X)) * math.copysign(1, X), max(-.99, min(.99, Y))) if X * X + Y * Y < 1 else 0.05
            bpts.append(cam.pt(W_(self.hpt(X, Y, Z * 1.02))))
        alb.flat(spline(bpts, t=.7), FUR_W, blur=2.5)
        alb.flat(ellipse(mc[0], mc[1] + mr * .1, mr * .95, mr * .7), FUR_W, blur=3)
        # tabby: the 'M' on the forehead and cheek stripes
        st = Plane()
        for xs in ((-.32, -.18, -.08), (-.04, 0, .04), (.08, .18, .32)):
            pts = [cam.pt(W_(self.hpt(x, y, self.front_z(x, y)))) for x, y in zip(xs, (.38, .62, .38))]
            st.stroke(pts, max(3, cam.rad(hw, .1 * sc)), 2, GINGER_DK, alpha=.85, taper=(.2, .5))
        for sg in (-1, 1):
            for dy in (0, -.17):
                pts = [cam.pt(W_(self.hpt(sg * x, y + dy, self.front_z(x, y + dy) if x * x + (y + dy) ** 2 < 1 else .1))) for x, y in ((.62, -.05), (.78, -.1), (.9, -.12))]
                st.stroke(pts, max(3, cam.rad(hw, .09 * sc)), 1.5, GINGER_DK, alpha=.8, taper=(.2, .6))
        sa = st.a[..., None]; alb.rgb[:] = alb.rgb * (1 - sa) + np.array(D.C(GINGER_DK), np.float32) * sa
        form_alb(pl, m, m.crop_of(alb.rgb), light=L, core=.04, grad=.75, rim=rim, rim_dir=rd, rim_px=8, ink=ink, smooth=.25,
                 bounce="#d8a890", bounce_k=.3)
        # ---- the face (only the parts that face the lens)
        er = cam.rad(hw, 1.0 * sc)          # pixels per head unit
        # eyes: almond, slanted (outer corner up), iris, pupil, highlight, lids
        for sg in (-1, 1):
            ex, ey = sg * .4, .12
            if facing(ex, ey, self.front_z(ex, ey)) < .08: continue
            ring = []
            for t in np.linspace(0, 2 * math.pi, 28, endpoint=False):
                X = ex + .19 * math.cos(t); Y = ey + .13 * math.sin(t) + sg * .045 * math.cos(t) * 1.0 + (.03 if math.sin(t) > 0 else 0) * math.sin(t)
                ring.append(cam.pt(W_(self.hpt(X, Y, self.front_z(X, Y) * 1.01))))
            eye = spline(ring, t=.8)
            em = rast(eye).full()
            cx_, cy_ = cam.pt(W_(self.hpt(ex, ey, self.front_z(ex, ey))))
            sx_ = np.ptp([q[0] for q in ring]) / 2; sy_ = np.ptp([q[1] for q in ring]) / 2
            if self.eyes == "closed":
                lp = [cam.pt(W_(self.hpt(ex + .2 * u, ey - .02 + .05 * (1 - u * u) * -1, self.front_z(ex + .2 * u, ey)))) for u in (-1, -.5, 0, .5, 1)]
                pl.stroke(lp, max(3, er * .05), max(2, er * .03), INK_W, taper=(.25, .25))
                continue
            pl.flat(eye, CAT_EYE)
            pl.grad(eye, [(0, "#8a9a2a"), (.5, CAT_EYE), (1, "#e8c860")], (cx_, cy_ - sy_), (cx_, cy_ + sy_), clip=em)
            lx, ly = self.look
            px_, py_ = cx_ + lx * sx_ * .45, cy_ + ly * sy_ * .3
            if self.pupils == "slit" and not night:
                pl.flat(ellipse(px_, py_, sx_ * .13, sy_ * .95), "#120c10", clip=em)
            elif self.pupils == "huge":
                pl.flat(ellipse(px_, py_, sx_ * .78, sy_ * .92), "#120c10", clip=em)
            else:
                pl.flat(ellipse(px_, py_, sx_ * .42, sy_ * .7), "#120c10", clip=em)
            pl.flat(ellipse(px_ - sx_ * .25, py_ - sy_ * .35, sx_ * .16, sy_ * .2), "#ffffff", clip=em)
            pl.flat(ellipse(px_ + sx_ * .2, py_ + sy_ * .3, sx_ * .07, sy_ * .08), "#ffffff", alpha=.7, clip=em)
            lid = {"open": 0.0, "half": .48, "slit": .75, "wide": 0.0}.get(self.eyes, 0.0) + self.lid
            if lid > 0:
                yl = cy_ - sy_ + 2 * sy_ * min(lid, .95)
                tilt = -sg * sy_ * .15
                pl.flat(poly([(cx_ - sx_ * 2, yl - sy_ * 4 - tilt), (cx_ + sx_ * 2, yl - sy_ * 4 + tilt), (cx_ + sx_ * 2, yl + tilt), (cx_ - sx_ * 2, yl - tilt)]),
                        GINGER, clip=em)
                pl.multiply(poly([(cx_ - sx_ * 2, yl - sy_ * 4 - tilt), (cx_ + sx_ * 2, yl - sy_ * 4 + tilt), (cx_ + sx_ * 2, yl + tilt), (cx_ - sx_ * 2, yl - tilt)]),
                            (.8, .7, .7), clip=em)
                pl.stroke([(cx_ - sx_ * 1.05, yl - tilt), (cx_, yl - sy_ * .05), (cx_ + sx_ * 1.05, yl + tilt)], max(3, er * .045), max(3, er * .045), INK_W,
                          clip=rast(ellipse(cx_, cy_, sx_ * 1.3, sy_ * 1.6)).full(), taper=(.15, .15))
            pl.ink(eye, max(3, er * .045), INK_W)
            # the dark tear line from the inner corner
            ic = cam.pt(W_(self.hpt(ex - sg * .2, ey - .05, self.front_z(ex - sg * .2, ey - .05)))); ic2 = cam.pt(W_(self.hpt(ex - sg * .24, ey - .2, self.front_z(ex - sg * .24, ey - .2))))
            pl.stroke([ic, ic2], max(2, er * .03), 1, INK_W, alpha=.7, taper=(.2, .6))
        # nose, mouth, whisker pads, whiskers
        if facing(0, -.25, .95) > .05:
            nz = [cam.pt(W_(self.hpt(x, y, self.front_z(x, y) * 1.03))) for x, y in ((-.11, -.16), (.11, -.16), (0, -.3))]
            nose = spline(nz, t=.6)
            pl.flat(nose, CAT_PINK); pl.ink(nose, max(2, er * .03), INK_W)
            n0 = cam.pt(W_(self.hpt(0, -.3, self.front_z(0, -.3) * 1.03)))
            n1 = cam.pt(W_(self.hpt(0, -.42, self.front_z(0, -.42) * 1.03)))
            if self.mouth in ("open", "chatter"):
                op = .55 if self.mouth == "open" else .4
                mpts = [cam.pt(W_(self.hpt(x, y, self.front_z(x, y) * 1.03))) for x, y in ((-.2, -.46), (0, -.42), (.2, -.46), (.14, -.46 - op * .45), (0, -.48 - op * .55), (-.14, -.46 - op * .45))]
                mo = spline(mpts, t=.7)
                pl.flat(mo, "#5a2028"); pl.flat(ellipse(np.mean([q[0] for q in mpts]), mpts[4][1] - er * .04, er * .1, er * .05), "#d87880", clip=rast(mo).full())
                for sg in (-1, 1):   # little fangs
                    f0 = cam.pt(W_(self.hpt(sg * .1, -.47, self.front_z(sg * .1, -.47) * 1.03)))
                    pl.flat(poly([(f0[0] - er * .025, f0[1]), (f0[0] + er * .025, f0[1]), (f0[0], f0[1] + er * .07)]), "#fffaf0")
                pl.ink(mo, max(2, er * .03), INK_W)
            pl.stroke([n0, n1], max(2, er * .028), max(2, er * .028), INK_W, taper=(0, 0))
            for sg in (-1, 1):
                mp = [cam.pt(W_(self.hpt(x * sg, y, self.front_z(x, y) * 1.03))) for x, y in ((0, -.42), (.1, -.5), (.22, -.45))]
                pl.stroke(mp, max(2, er * .028), max(2, er * .02), INK_W, taper=(0, .4))
                for k in range(3):    # whisker dots and whiskers fanning out
                    o = cam.pt(W_(self.hpt(sg * .3, -.4 - k * .07, self.front_z(.3, -.4 - k * .07) * 1.02)))
                    pl.flat(ellipse(o[0], o[1], 1.6, 1.6), "#9a6a5a", alpha=.8)
                    tip_ = cam.pt(W_(self.hpt(sg * 1.7, -.25 - k * .2, .3)))
                    pl.stroke([o, ((o[0] + tip_[0]) / 2, (o[1] + tip_[1]) / 2 - er * .04), tip_], 2.4, .8, "#fffaf2", alpha=.85, taper=(0, .8))
        if self.mouth in ("open", "chatter") and facing(0, -.25, .95) <= .35:
            op = .55 if self.mouth == "open" else .4
            j0 = cam.pt(W_(self.hpt(0, -.52, .98))); j1 = cam.pt(W_(self.hpt(0, -.38, .55)))
            jl = cam.pt(W_(self.hpt(0, -.62 - op * .5, .86)))
            gap = poly([j0, j1, jl])
            pl.flat(gap, "#5a2028"); pl.ink(gap, max(2, er * .03), INK_W)
            f0 = j0; pl.flat(poly([(f0[0] - er * .03, f0[1]), (f0[0] + er * .03, f0[1]), (f0[0], f0[1] + er * .08)]), "#fffaf0")
            jaw = ellipse((jl[0] + j1[0]) / 2, (jl[1] + j1[1]) / 2 + er * .05, er * .2, er * .1)
            form(pl, jaw, FUR_W, light=L, shade=FUR_W_SH, core=.1, ink=max(2, er * .03), R=er * .1)
        self.head_mask = m
        self.head_px = er


# ====================================================================== THE BEDROOM (one 3D layout, ray-cast per pixel)
# world: metres, x right (bed wall x=0 on the left, door wall x=RX on the right), y up, z toward the window wall (z=RZ).
RX, RY, RZ = 4.2, 2.6, 4.4
WIN = (1.7, 3.0, .95, 2.15)                 # the window on the z=RZ wall: x0, x1, y0, y1
ALLEY_Z = 6.6                               # the neighbour's facade across the alley
NWIN = (1.55, 2.95, .9, 2.15)               # the neighbour's window opposite (same height)
GROUND_Y = -4.2                             # the alley floor (his room is on the second floor)
LAMP_BULB = (2.86, 1.2, 4.08)
BULB_Z = (3.35, 2.75, 2.15, 1.55, .95)      # the five bulbs along the bed wall: bulb 1 at the window end, bulb 5 over the sofa
STRING = dict(x=.03, y=2.02, z0=.4, z1=3.62, sag=.13)

TOD = {
    # amb: ambient light; win: light from the window (colour, strength); lamp: desk lamp (strength); sun: direction of travel or None
    "night_lamp": dict(amb=(.13, .15, .27), win=((.35, .45, .8), .25), lamp=2.4, sun=None, sky=("#0e1430", "#1c2850"), out_amb=(.16, .19, .34), nwin="#3a3048"),
    "morning":    dict(amb=(.62, .58, .62), win=((1.0, .86, .62), 1.3), lamp=0.0, sun=(-.28, -.46, -1.0), sky=("#f6dcae", "#a8c8e0"), out_amb=(.95, .9, .86), nwin="#7a8ca0"),
    "overcast":   dict(amb=(.6, .64, .63), win=((.82, .9, .95), 1.0), lamp=0.0, sun=None, sky=("#dfe6e4", "#b8c4c4"), out_amb=(.78, .82, .84), nwin="#6a7a84"),
    "night_bulbs": dict(amb=(.08, .09, .2), win=((.3, .38, .7), .2), lamp=0.0, sun=None, sky=("#0a0e22", "#141c3c"), out_amb=(.12, .14, .28), nwin="#2a2638"),
    "dusk":       dict(amb=(.36, .3, .42), win=((1.0, .62, .5), .9), lamp=0.0, sun=None, sky=("#f0a080", "#6a5a90"), out_amb=(.6, .48, .55), nwin="#5a4a60"),
    "blue_hour":  dict(amb=(.2, .25, .42), win=((.5, .6, 1.0), .5), lamp=1.6, sun=None, sky=("#3a5a9a", "#1c2c5c"), out_amb=(.32, .38, .6), nwin="#4a5878"),
    "night_moon": dict(amb=(.09, .11, .22), win=((.55, .65, 1.0), .55), lamp=0.0, sun=None, sky=("#101a3a", "#1e2c58"), out_amb=(.18, .22, .38), nwin="#2a2a40"),
}

def _hash(i):
    i = np.asarray(i, np.int64)
    return (((i * 73856093) ^ (i * 19349663 >> 3)) % 1000).astype(np.float32) / 1000.0

class Bedroom:
    """the hero's bedroom. objects: list of dict(kind 'box'|'ell', a, b (box corners) or c, r (ellipsoid), col, id, tex)
    render(cam, tod, n_lit=0, extra=[]) -> dict(img, id, depth, P, N) (img float RGB, ink applied). Furniture flags let a shot
    hide things (e.g. the chair when the clothes mountain is painted on it)."""
    def __init__(self, chair=True, mess=0.0, sofa=True):
        self.obj = []
        add = self.box
        # desk under the window + its lamp
        add((1.55, .72, 3.72), (3.15, .78, RZ), "#a87a52", "desk", tex="wood")
        for x in (1.6, 3.06):
            add((x, 0, 3.78), (x + .06, .72, 3.84), "#8a6040", "desk"); add((x, 0, 4.3), (x + .06, .72, 4.36), "#8a6040", "desk")
        add((1.6, .5, 4.25), (3.1, .72, 4.35), "#946848", "desk")
        add((2.8, .78, 4.02), (2.96, .81, 4.18), "#3a3a44", "lamp")
        add((2.865, .8, 4.085), (2.895, 1.12, 4.115), "#4a4a54", "lamp")
        self.ell((2.86, 1.2, 4.05), (.13, .1, .13), "#d8c49a", "lampshade")
        # window frame (bars), sill
        x0, x1, y0, y1 = WIN
        add((x0 - .08, y0 - .08, RZ - .05), (x1 + .08, y0, RZ + .02), "#efe8dc", "frame")
        add((x0 - .08, y1, RZ - .05), (x1 + .08, y1 + .08, RZ + .02), "#efe8dc", "frame")
        add((x0 - .08, y0, RZ - .05), (x0, y1, RZ + .02), "#efe8dc", "frame")
        add((x1, y0, RZ - .05), (x1 + .08, y1, RZ + .02), "#efe8dc", "frame")
        add(((x0 + x1) / 2 - .03, y0, RZ - .02), ((x0 + x1) / 2 + .03, y1, RZ + .02), "#efe8dc", "frame")
        add((x0 - .14, y0 - .1, RZ - .22), (x1 + .14, y0 - .04, RZ), "#f4eee4", "sill")
        # the bed along the bed wall, head end toward the window wall
        add((0, 0, 1.55), (1.45, .36, 3.75), "#6a4a3a", "bedframe", tex="wood")
        add((0, .36, 3.72), (1.45, 1.05, 3.8), "#7a5640", "headboard", tex="wood")
        add((.02, .36, 1.58), (1.43, .5, 3.7), "#efe6da", "mattress")
        self.ell((.73, .5, 2.38), (.8, .14, 1.24), "#d8b25a", "duvet")
        self.ell((.7, .52, 3.38), (.5, .14, .26), "#f0e8dc", "pillow")
        # chest of drawers on the door wall near the window
        add((3.68, 0, 2.45), (RX, .98, 3.45), "#c8a070", "drawers", tex="wood")
        for k, (ya, yb) in enumerate(((.08, .36), (.39, .66), (.69, .94))):
            add((3.64, ya, 2.5), (3.68, yb, 3.4), "#d4ac7c", "drawer%d" % k)
            add((3.6, (ya + yb) / 2 - .02, 2.88), (3.64, (ya + yb) / 2 + .02, 3.02), "#5a4a3a", "handle%d" % k)
        # THE chair by the window, right of the desk
        if chair:
            add((3.3, .44, 3.8), (3.76, .5, 4.26), "#6a4a3a", "chair")
            for (xa, za) in ((3.31, 3.81), (3.71, 3.81), (3.31, 4.21), (3.71, 4.21)):
                add((xa, 0, za), (xa + .04, .44, za + .04), "#5a3a2a", "chair")
            add((3.3, .5, 4.22), (3.76, 1.02, 4.26), "#6a4a3a", "chair")
        # the door on the door wall (x=RX), with its frame and handle
        add((RX - .04, 0, .55), (RX, 2.05, 1.45), "#e8dcc8", "door")
        add((RX - .07, 0, .5), (RX, 2.1, .55), "#f4eee4", "doorframe"); add((RX - .07, 0, 1.45), (RX, 2.1, 1.5), "#f4eee4", "doorframe")
        add((RX - .07, 2.05, .5), (RX, 2.1, 1.5), "#f4eee4", "doorframe")
        self.ell((RX - .08, 1.0, 1.36), (.03, .03, .03), "#c8b070", "doorknob")
        # the small sofa in the reading corner, under the far end of the bulb string
        if sofa:
            add((0, 0, .12), (.85, .4, 1.32), "#8a4a5a", "sofa")
            add((0, .4, .12), (.22, .88, 1.32), "#7a3e50", "sofa")
            add((0, .4, .1), (.85, .62, .24), "#7a3e50", "sofa"); add((0, .4, 1.2), (.85, .62, 1.34), "#7a3e50", "sofa")
            self.ell((.5, .46, .72), (.32, .08, .48), "#9a5868", "cushion")
        # posters
        add((2.0, 1.2, .0), (2.7, 1.95, .02), "#e0b040", "poster1", tex="poster")
        add((RX - .02, 1.15, 1.9), (RX, 1.75, 2.35), "#5a8ac0", "poster2", tex="poster")
        # a shelf over the desk's left with books
        add((1.62, 1.55, 4.18), (1.66, 1.6, RZ), "#a87a52", "shelf")
        add((.95, 1.4, 4.2), (1.6, 1.44, RZ), "#a87a52", "shelf")
        for i, (w_, h_, c_) in enumerate(((.05, .22, "#b84a3a"), (.04, .25, "#3a6a8a"), (.06, .2, "#d8b040"), (.05, .24, "#4a7a4a"), (.04, .18, "#8a4a7a"))):
            xb = 1.0 + sum(q[0] + .006 for q in ((.05, 0, 0), (.04, 0, 0), (.06, 0, 0), (.05, 0, 0))[:i])
            add((xb, 1.44, 4.22), (xb + w_, 1.44 + h_, 4.38), c_, "book%d" % i)
        self.mess = mess

    def box(self, a, b, col, oid, tex=None):
        self.obj.append(dict(kind="box", a=np.array(a, np.float32), b=np.array(b, np.float32), col=D.C(col), id=oid, tex=tex))
    def ell(self, c, r, col, oid, tex=None):
        self.obj.append(dict(kind="ell", c=np.array(c, np.float32), r=np.array(r, np.float32), col=D.C(col), id=oid, tex=tex))

    # ---------------------------------------------------------------- the ray caster
    @staticmethod
    def rays(cam, scale=1):
        h, w = H // scale, W // scale
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        xx = (xx + .5) * scale; yy = (yy + .5) * scale
        d = (cam.fwd[None, None, :] * cam.f + cam.r[None, None, :] * (xx - cam.cx)[..., None] - cam.u[None, None, :] * (yy - cam.cy)[..., None]).astype(np.float32)
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d

    def _rect(self, o, cam, sh, scale):
        """screen box (in the ray grid) that can contain the object, or None for the whole grid"""
        if o["kind"] == "box":
            A, B = o["a"], o["b"]
            cs = [(x, y, z) for x in (A[0], B[0]) for y in (A[1], B[1]) for z in (A[2], B[2])]
        else:
            c, r = o["c"], o["r"]
            cs = [(c[0] + sx * r[0], c[1] + sy * r[1], c[2] + sz * r[2]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        pts = []
        for q in cs:
            if cam.depth(q) < .05: return (0, 0, sh[1], sh[0])
            pts.append(cam.pt(q))
        xs = [p[0] / scale for p in pts]; ys = [p[1] / scale for p in pts]
        x0, x1 = int(max(0, min(xs) - 3)), int(min(sh[1], max(xs) + 4)); y0, y1 = int(max(0, min(ys) - 3)), int(min(sh[0], max(ys) + 4))
        if x0 >= x1 or y0 >= y1: return None
        return (x0, y0, x1, y1)

    def trace(self, O, d, extra=(), cam=None, scale=1):
        """nearest hit: returns t, object index, normal, objects"""
        sh = d.shape[:2]
        tbest = np.full(sh, np.inf, np.float32); idb = np.full(sh, -1, np.int32)
        Nb = np.zeros(sh + (3,), np.float32)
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
                for k in range(3):
                    n[..., k] = np.where(hit & (ax == k), -np.sign(dd[..., k]), 0)
                tt = tn
            else:
                c, r = o["c"], o["r"]
                Oc = (O - c) / r; dc = dd / r
                A = (dc * dc).sum(2); B = 2 * (Oc[None, None, :] * dc).sum(2); Cc = (Oc * Oc).sum() - 1
                disc = B * B - 4 * A * Cc
                ok = disc > 0
                tt = np.where(ok, (-B - np.sqrt(np.maximum(disc, 0))) / (2 * A), np.inf)
                hit = ok & (tt > 1e-4) & (tt < tb)
                if not hit.any(): continue
                Pp = O + dd * np.where(hit, tt, 0)[..., None]
                n = (Pp - c) / (r * r); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9
            tbest[y0:y1, x0:x1] = np.where(hit, tt, tb)
            idb[y0:y1, x0:x1] = np.where(hit, i, idb[y0:y1, x0:x1])
            Nb[y0:y1, x0:x1] = np.where(hit[..., None], n, Nb[y0:y1, x0:x1])
        return tbest, idb, Nb, objs

    def render(self, cam, tod="morning", n_lit=0, extra=(), scale=1, lamp=None, shadows=True, bulb_k=1.0, sun_k=1.0):
        T = TOD[tod]
        d = self.rays(cam, scale); O = np.array(cam.e, np.float32)
        sh = d.shape[:2]
        # 1) room shell (inside) or the outside: walls / floor / ceiling
        inside = (0 <= O[0] <= RX) and (0 <= O[1] <= RY) and (0 <= O[2] <= RZ)
        inv = 1.0 / np.where(np.abs(d) < 1e-7, 1e-7, d)
        out_rgb = np.zeros(sh + (3,), np.float32)
        wall_t = np.full(sh, np.inf, np.float32); wall_id = np.full(sh, -1, np.int32); wall_N = np.zeros(sh + (3,), np.float32)
        P_w = None
        if inside:
            t1 = (np.array([0, 0, 0], np.float32) - O) * inv; t2 = (np.array([RX, RY, RZ], np.float32) - O) * inv
            tmax = np.maximum(t1, t2); tf = tmax.min(axis=2); ax = tmax.argmin(axis=2)
            wall_t = tf
            P_w = O + d * tf[..., None]
            # ids: 100 floor, 101 ceiling, 102 bed wall (x=0), 103 door wall (x=RX), 104 back wall (z=0), 105 window wall (z=RZ)
            wid = np.where(ax == 1, np.where(d[..., 1] < 0, 100, 101), np.where(ax == 0, np.where(d[..., 0] < 0, 102, 103), np.where(d[..., 2] < 0, 104, 105)))
            wall_id = wid.astype(np.int32)
            for k, (idv, n) in enumerate(((100, (0, 1, 0)), (101, (0, -1, 0)), (102, (1, 0, 0)), (103, (-1, 0, 0)), (104, (0, 0, 1)), (105, (0, 0, -1)))):
                wall_N[wall_id == idv] = n
            # the window hole: continue outside
            x0, x1, y0, y1 = WIN
            hole = (wall_id == 105) & (P_w[..., 0] > x0) & (P_w[..., 0] < x1) & (P_w[..., 1] > y0) & (P_w[..., 1] < y1)
        else:
            hole = np.ones(sh, bool)
        # 2) the outside (alley): neighbour facade z = ALLEY_Z, ground, sky; also the hero's own facade for an outside camera
        tz = (ALLEY_Z - O[2]) * inv[..., 2]
        Pz = O + d * tz[..., None]
        tg = (GROUND_Y - O[1]) * inv[..., 1]
        sky = np.ones(sh, bool)
        out_id = np.full(sh, 200, np.int32)       # 200 sky, 201 neighbour facade, 202 ground, 203 hero facade
        out_t = np.full(sh, 1e6, np.float32)
        fac = (tz > 0) & (Pz[..., 1] < 9.0)
        out_t = np.where(fac, tz, out_t); out_id = np.where(fac, 201, out_id)
        gr = (tg > 0) & (tg < out_t)
        out_t = np.where(gr, tg, out_t); out_id = np.where(gr, 202, out_id)
        if not inside:
            th = (RZ - O[2]) * inv[..., 2]; Ph = O + d * th[..., None]
            hf = (th > 0) & (th < out_t) & (Ph[..., 1] < 7.5) & (Ph[..., 1] > GROUND_Y)
            x0, x1, y0, y1 = WIN
            inwin = hf & (Ph[..., 0] > x0) & (Ph[..., 0] < x1) & (Ph[..., 1] > y0) & (Ph[..., 1] < y1)
            out_t = np.where(hf & ~inwin, th, out_t); out_id = np.where(hf & ~inwin, 203, out_id)
        Po = O + d * np.minimum(out_t, 1e5)[..., None]
        outside_rgb = self._outside(Po, out_id, d, T)
        # 3) furniture
        tb, ib, Nb, objs = self.trace(O, d, extra, cam=cam, scale=scale)
        # combine: inside camera -> walls unless the hole; furniture if nearer
        if inside:
            base_t = np.where(hole, np.inf, wall_t)
        else:
            base_t = np.full(sh, np.inf, np.float32)
        use_obj = tb < base_t
        t_all = np.where(use_obj, tb, np.where(hole, out_t, wall_t))
        P = O + d * np.minimum(t_all, 1e5)[..., None]
        N = np.where(use_obj[..., None], Nb, wall_N)
        ids = np.where(use_obj, ib, np.where(hole, out_id + 1000, wall_id))
        # albedo
        alb = np.zeros(sh + (3,), np.float32)
        if inside:
            alb = np.where((~use_obj & ~hole)[..., None], self._wall_albedo(P, wall_id), alb)
        for i, o in enumerate(objs):
            sel = use_obj & (ib == i)
            if not sel.any(): continue
            alb[sel] = self._obj_albedo(o, P[sel], N[sel])
        # lighting (room surfaces and furniture)
        lit = self._light(P, N, T, n_lit, lamp, objs, extra, shadows=shadows, bulb_k=bulb_k, sun_k=sun_k)
        rgb = alb * lit
        rgb = np.where((hole & ~use_obj)[..., None], outside_rgb, rgb)
        # glass: a faint cool sheen over the outside seen through the window
        if inside:
            gl = hole & ~use_obj
            rgb = np.where(gl[..., None], rgb * .9 + np.array(D.C(T["sky"][1]), np.float32) * .08, rgb)
        # ink: id changes and creases
        idm = ids.astype(np.float32)
        e = np.zeros(sh, np.float32)
        for dy, dx in ((0, 1), (1, 0)):
            a1 = idm; a2 = np.roll(np.roll(idm, -dy, 0), -dx, 1)
            n2 = np.roll(np.roll(N, -dy, 0), -dx, 1)
            crease = (N * n2).sum(2) < .7
            jump = np.abs(np.roll(np.roll(t_all, -dy, 0), -dx, 1) - t_all) > .08 * np.minimum(t_all, 50)
            e = np.maximum(e, ((a1 != a2) | crease | jump).astype(np.float32))
        e[-1, :] = 0; e[:, -1] = 0
        if scale > 1:
            rgb = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_LINEAR); e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LINEAR)
            t_all = cv2.resize(t_all, (W, H), interpolation=cv2.INTER_NEAREST); ids = cv2.resize(ids.astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.int32)
            P = cv2.resize(P, (W, H), interpolation=cv2.INTER_NEAREST); N = cv2.resize(N, (W, H), interpolation=cv2.INTER_NEAREST)
        # line width by distance: near lines thicker (2.6 px at 1.5 m), far thinner
        wpx = np.clip(4.2 / np.maximum(np.minimum(t_all, 30), .5) ** .5, 1.2, 3.6)
        ed = cv2.dilate(e, np.ones((2, 2), np.uint8))
        ed = cv2.GaussianBlur(ed, (0, 0), .7) * np.clip(wpx / 2.4, .5, 1.2)
        ink = np.clip(ed, 0, 1)[..., None]
        ink_col = rgb * .28 + np.array([.06, .04, .06], np.float32)
        rgb = rgb * (1 - ink * .85) + ink_col * ink * .85
        return dict(img=np.clip(rgb, 0, 1).astype(np.float32), id=ids, depth=t_all, P=P, N=N, objs=objs, outside=hole)

    # ---------------------------------------------------------------- materials
    def _wall_albedo(self, P, wid):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        out = np.zeros(P.shape, np.float32)
        # floor: warm boards running along z
        bi = np.floor(x / .16).astype(np.int64); off = _hash(bi) * 1.3
        bj = np.floor((z + off) / 1.25).astype(np.int64)
        v = .82 + .18 * _hash(bi * 31 + bj * 7)
        grain = .95 + .05 * np.sin(z * 2.3 + _hash(bi) * 40)
        floor = np.array(D.C("#b98a5c"), np.float32) * (v * grain)[..., None]
        seam = (np.abs(x / .16 - np.round(x / .16)) < .045) | (np.abs((z + off) / 1.25 - np.round((z + off) / 1.25)) < .006)
        floor = np.where(seam[..., None], floor * .55, floor)
        # walls: bed wall warm peach paper with faint stripes; the others warm cream plaster
        wall_bed = np.array(D.C("#e7b99a"), np.float32) * (.96 + .04 * (np.sin(z * 2 * math.pi / .12) > .6))[..., None]
        wall_oth = np.array(D.C("#e9d6bc"), np.float32) * (.97 + .03 * np.sin(x * 3.1 + z * 2.3 + y * 1.7))[..., None]
        ceil = np.array(D.C("#f2ebe0"), np.float32) * np.ones_like(x)[..., None]
        out = np.where((wid == 100)[..., None], floor, out)
        out = np.where((wid == 101)[..., None], ceil, out)
        out = np.where((wid == 102)[..., None], wall_bed, out)
        out = np.where(((wid >= 103) & (wid <= 105))[..., None], wall_oth, out)
        skirt = (y < .1) & (wid >= 102)
        out = np.where(skirt[..., None], np.array(D.C("#f4eee4"), np.float32), out)
        return out

    def _obj_albedo(self, o, P, N):
        col = np.array(o["col"], np.float32)
        n = P.shape[0]
        out = np.broadcast_to(col, (n, 3)).copy()
        if o.get("tex") == "wood":
            if o["id"] == "desk":       # boards along x with seams, long streaky grain
                bz = np.floor(P[:, 2] / .17).astype(np.int64)
                v = .88 + .12 * _hash(bz * 13 + 5)
                g = .9 + .1 * np.sin(P[:, 2] * 160 + np.sin(P[:, 0] * 4 + bz) * 5) * (.6 + .4 * np.sin(P[:, 0] * 9 + bz * 3))
                seam = np.abs(P[:, 2] / .17 - np.round(P[:, 2] / .17)) < .03
                g = np.where(seam & (P[:, 1] > .775), .6, g * v)
            else:
                g = .9 + .1 * np.sin(P[:, 0] * 23 + np.sin(P[:, 2] * 7) * 3 + P[:, 1] * 11)
            out *= g[:, None]
        elif o.get("tex") == "poster":
            u = (P[:, 1] * 9) % 1.0
            out = np.where((u < .5)[:, None], out, out * .82)
        if o["id"] == "duvet":
            u = (P[:, 0] * 5 + P[:, 2] * 1.5) % 1.0
            out = np.where((u < .5)[:, None], out, out * np.array([1.0, .93, .82], np.float32))
        return out

    def _outside(self, P, oid, d, T):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        sh = P.shape[:2]
        sky0, sky1 = np.array(D.C(T["sky"][0]), np.float32), np.array(D.C(T["sky"][1]), np.float32)
        t = np.clip(d[..., 1] * 1.5 + .3, 0, 1)[..., None]
        sky = sky0 * (1 - t) + sky1 * t
        amb = np.array(T["out_amb"], np.float32)
        # brick facade
        row = np.floor(y / .075).astype(np.int64); off = (row % 2) * .11
        col_i = np.floor((x + off) / .22).astype(np.int64)
        v = .82 + .18 * _hash(row * 131 + col_i * 17)
        brick = np.array(D.C("#a8705a"), np.float32) * v[..., None]
        mort = (np.abs(y / .075 - np.round(y / .075)) < .12) | (np.abs((x + off) / .22 - np.round((x + off) / .22)) < .05)
        brick = np.where(mort[..., None], np.array(D.C("#c8b8a8"), np.float32), brick)
        # windows on the neighbour's facade: a grid, the one opposite is NWIN
        wx = ((x - NWIN[0]) % 3.4); wy = ((y - NWIN[2]) % 3.0)
        inwin = (wx < (NWIN[1] - NWIN[0])) & (wy < (NWIN[3] - NWIN[2]))
        frame = inwin & ((wx < .07) | (wx > NWIN[1] - NWIN[0] - .07) | (wy < .07) | (wy > NWIN[3] - NWIN[2] - .07) | (np.abs(wx - (NWIN[1] - NWIN[0]) / 2) < .03))
        glass = np.array(D.C(T["nwin"]), np.float32) * (.85 + .15 * np.clip(wy / 1.2, 0, 1))[..., None]
        fac = np.where(inwin[..., None], np.where(frame[..., None], np.array(D.C("#e8e2d8"), np.float32), glass), brick)
        sill = (~inwin) & (wx < (NWIN[1] - NWIN[0]) + .05) & (wx > -.05) & (wy > 2.9) & (wy < 3.0)
        fac = np.where(sill[..., None], np.array(D.C("#d8d0c4"), np.float32), fac)
        pipe = np.abs(x - .72) < .05
        fac = np.where(pipe[..., None], np.array(D.C("#5a5a62"), np.float32), fac)
        fac = fac * amb * (.8 + .2 * np.clip((y + 4) / 12, 0, 1))[..., None]
        # the hero's own facade seen from outside: render plaster
        hfac = np.array(D.C("#c8b8a0"), np.float32) * amb
        ground = np.array(D.C("#4a4a50"), np.float32) * amb * .7
        out = np.where((oid == 201)[..., None], fac, sky)
        out = np.where((oid == 202)[..., None], ground, out)
        out = np.where((oid == 203)[..., None], hfac, out)
        return out

    def _light(self, P, N, T, n_lit, lamp, objs, extra, shadows=True, bulb_k=1.0, sun_k=1.0):
        amb = np.array(T["amb"], np.float32)
        # ambient: a little darker low down and toward the floor
        lit = amb * (.82 + .18 * np.clip(P[..., 1:2] / RY, 0, 1)) * (.9 + .1 * N[..., 1:2])
        def point(pos, col, k, rad=1.6):
            v = np.array(pos, np.float32) - P; dist = np.linalg.norm(v, axis=2, keepdims=True) + 1e-6
            ndl = np.clip(((N * v).sum(2, keepdims=True) / dist) * .8 + .2, 0, 1)
            return np.array(col, np.float32) * k * ndl / (1 + (dist / rad) ** 2)
        # window light: an area light at the window, plus the sun patch
        wc, wk = T["win"]
        if wk:
            x0, x1, y0, y1 = WIN
            for px in (x0 + .3, (x0 + x1) / 2, x1 - .3):
                lit = lit + point((px, (y0 + y1) / 2, RZ - .15), wc, wk * .55, rad=2.2)
        lk = T["lamp"] if lamp is None else lamp
        if lk:
            lit = lit + point(LAMP_BULB, (1.0, .66, .34), lk, rad=1.0)
        for i in range(int(n_lit)):
            zb = BULB_Z[i]
            lit = lit + point((.12, 1.85, zb), (1.0, .7, .38), .55 * bulb_k, rad=.5)
        if T["sun"] is not None and sun_k:
            s = np.array(T["sun"], np.float32); s /= np.linalg.norm(s)
            # trace back toward the sun to the window plane
            tw = (RZ - P[..., 2]) / -s[2]
            Q = P - s * tw[..., None]
            x0, x1, y0, y1 = WIN
            inw = (tw > 0) & (Q[..., 0] > x0) & (Q[..., 0] < x1) & (Q[..., 1] > y0) & (Q[..., 1] < y1)
            mid = np.abs(Q[..., 0] - (x0 + x1) / 2) > .03
            ndl = np.clip(-(N * s).sum(2), 0, 1)
            patch = (inw & mid).astype(np.float32) * ndl
            if shadows:
                pass
            patch = cv2.GaussianBlur(patch, (0, 0), 2)
            lit = lit + np.array(wc, np.float32) * patch[..., None] * 1.1 * sun_k
        return lit


def room_occluder(res, ids=None):
    """alpha of the room's furniture (for light-pass occlusion of glows)"""
    return (res["id"] < 100).astype(np.float32)


# ====================================================================== the 5-bulb fairy-light string
BULB_WARM, BULB_EDGE = "#fff2c0", "#ffad3c"

def string_y(z, st=STRING):
    """the wire's height at z: one gentle sag plus small scallops between the pins"""
    u = (z - st["z0"]) / (st["z1"] - st["z0"])
    pins = np.linspace(st["z0"], st["z1"], 4)
    sc = .035 * np.abs(np.sin(np.pi * (z - st["z0"]) / ((st["z1"] - st["z0"]) / 3)))
    return st["y"] - st["sag"] * np.sin(np.pi * np.clip(u, 0, 1)) - sc

def bulbs(pl, cam, n_lit=0, sock=False, flicker=None, charge=None, st=STRING, ink=6, L=(-.4, -.5, .7), rd=(1, -.3, 0), clothes=False,
          lit_set=None):
    """the fairy-light string on the bed wall through cam. n_lit bulbs lit from bulb 1; sock: a sock hangs over bulb 2; charge: 0..1
    fill of bulb 5 (it fills from the bottom like a battery); lit_set overrides which bulbs are lit. Returns glows [(x, y, r, k)]."""
    glows = []
    zs = np.linspace(st["z0"], st["z1"], 90)
    wire = [cam.pt((st["x"], float(string_y(z, st)), float(z))) for z in zs if cam.depth((st["x"], float(string_y(z, st)), float(z))) > .05]
    if len(wire) > 2:
        wd = max(1.5, cam.rad((st["x"], st["y"], (st["z0"] + st["z1"]) / 2), .006))
        pl.stroke(wire, wd + 2, wd + 2, INK_W, taper=(0, 0)); pl.stroke(wire, wd, wd, "#3a4a3a", taper=(0, 0))
    for zp in np.linspace(st["z0"], st["z1"], 4):     # pins
        q = (st["x"], float(string_y(zp, st)) + .012, float(zp))
        if cam.depth(q) > .05:
            c_ = cam.pt(q); rr = max(2.5, cam.rad(q, .012))
            form(pl, ellipse(c_[0], c_[1], rr, rr), "#d8d0c8", light=L, shade="#6a6460", core=.1, spec=(.6, 8), ink=2, R=rr)
    lit = set(range(int(n_lit))) if lit_set is None else set(lit_set)
    for i, zb in enumerate(BULB_Z):
        yw = float(string_y(zb, st))
        top = (st["x"] + .02, yw - .01, zb); ctr = (st["x"] + .045, yw - .095, zb)
        if cam.depth(ctr) < .05: continue
        ct = cam.pt(ctr); tp = cam.pt(top)
        rb = cam.rad(ctr, .036)
        dv = np.array(ct) - np.array(tp); dv = dv / (np.linalg.norm(dv) + 1e-6)
        on = i in lit
        k = 1.0 if on else 0.0
        if i == 4 and charge is not None: k = float(np.clip(charge, 0, 1))
        # socket cap (dark green plastic)
        cap_c = (tp[0] + dv[0] * rb * .55, tp[1] + dv[1] * rb * .55)
        cap = D.taper_poly([tp, cap_c], rb * .95, rb * .8, taper=(0, 0))
        form(pl, cap, "#2a3a2e", light=L, shade="#101812", core=.1, spec=(.4, 8), ink=ink * .7, R=rb * .3)
        # the glass: a teardrop pointing down
        b0 = (ct[0] + dv[0] * rb * .25, ct[1] + dv[1] * rb * .25)
        nx, ny = -dv[1], dv[0]
        glass = spline([(cap_c[0] + nx * rb * .45, cap_c[1] + ny * rb * .45), (b0[0] + nx * rb, b0[1] + ny * rb), (b0[0] + dv[0] * rb * 1.05, b0[1] + dv[1] * rb * 1.05),
                        (b0[0] - nx * rb, b0[1] - ny * rb), (cap_c[0] - nx * rb * .45, cap_c[1] - ny * rb * .45)], t=.85)
        gm = rast(glass).full()
        if i == 4 and charge is not None and 0 < k < 1:
            form(pl, glass, "#c8d0d8", light=L, shade="#6a7480", core=.0, spec=(.7, 20), ink=ink * .7, R=rb * .8)
            # the fill rises from the bottom
            lvl = b0[1] + rb * 1.05 - (rb * 2.2) * k
            fillm = poly([(b0[0] - rb * 2, lvl), (b0[0] + rb * 2, lvl), (b0[0] + rb * 2, b0[1] + rb * 3), (b0[0] - rb * 2, b0[1] + rb * 3)])
            pl.flat(fillm, BULB_EDGE, clip=gm)
            pl.flat(ellipse(b0[0], b0[1] + rb * .4, rb * .7, rb * .6), BULB_WARM, alpha=k, clip=gm * rast(fillm).full(), blur=rb * .2)
            pl.stroke([(b0[0] - rb * .6, lvl), (b0[0] + rb * .6, lvl)], max(1.5, rb * .08), max(1.5, rb * .08), "#fff6d8", alpha=.9, clip=gm)
            pl.ink(glass, ink * .7, INK_W)
            glows.append((b0[0], b0[1], rb, k))
        elif k > 0:
            pl.flat(glass, BULB_EDGE)
            pl.flat(ellipse(b0[0], b0[1] + rb * .1, rb * .75, rb * .85), BULB_WARM, clip=gm, blur=rb * .25)
            pl.flat(ellipse(b0[0], b0[1], rb * .35, rb * .45), "#ffffff", clip=gm, blur=rb * .15)
            pl.ink(glass, ink * .6, mix(BULB_EDGE, "#3a1a08", .55))
            glows.append((b0[0], b0[1], rb, k))
        else:
            form(pl, glass, "#c4ccd2", light=L, shade="#5a6470", core=.0, grad=.6, spec=(.8, 24), ink=ink * .7, R=rb * .8)
            pl.stroke([(b0[0] - rb * .25, b0[1] - rb * .1), (b0[0], b0[1] + rb * .2), (b0[0] + rb * .25, b0[1] - rb * .1)], max(1.2, rb * .06), max(1, rb * .05), "#7a6a5a", alpha=.7, clip=gm)
        if sock and i == 1:
            glows[-1:] = [] if (glows and on) else glows
            sock_over(pl, cam, (st["x"] + .05, yw, zb), lit=on, L=L, rd=rd, ink=ink)
            if on: glows.append((b0[0], b0[1] + rb * .5, rb * 2.4, .7))
    return glows

def sock_over(pl, cam, at, lit=False, L=(-.4, -.5, .7), rd=(1, -.3, 0), ink=6):
    """a grey striped sock hanging over the wire at bulb 2 (both halves draped down), glowing orange from inside when lit"""
    x, y, z = at
    ax = np.array([cam.r[0], 0.0, cam.r[2]]); ax = ax / (np.linalg.norm(ax) + 1e-9)
    if ax[2] > 0: ax = -ax          # the sock's width runs across the screen (a billboard), never edge-on
    P = lambda dx, dy, dz: cam.pt(tuple(np.array([x + dx, y + dy, z]) - ax * dz))
    rr = cam.rad((x, y, z), 1.0)
    front = spline([P(0, .02, -.07), P(0, .025, .06), P(.01, -.12, .08), P(.015, -.2, .11), P(.02, -.25, .085), P(.02, -.23, .03), P(.01, -.12, -.03), P(.005, -.06, -.08)], t=.7)
    back = spline([P(-.005, .02, -.06), P(-.005, -.1, -.1), P(-.005, -.16, -.12), P(-.005, -.17, -.04), P(-.005, -.06, .02)], t=.7)
    col = "#9a9aa4" if not lit else "#ff9030"
    form(pl, back, mix(col, "#000000", .2), light=L, shade="#4a4a56" if not lit else "#d05010", core=.1, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=rr * .04)
    m = form(pl, front, col, light=L, shade="#55555f" if not lit else "#e05a14", core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=rr * .05)
    mm = m.full()
    for k_ in range(4):     # stripes round the sock
        a_ = P(.012, -.06 - k_ * .045, -.03); b_ = P(.015, -.07 - k_ * .045, .09)
        pl.stroke([a_, b_], rr * .016, rr * .016, "#c8463a" if not lit else "#ff7a30", alpha=.8, clip=mm, taper=(0, 0))
    if lit:   # light leaking through the knit
        c_ = P(.015, -.11, .02)
        pl.flat(ellipse(c_[0], c_[1], rr * .05, rr * .07), "#fff0b0", alpha=.75, clip=mm, blur=rr * .025)


# ====================================================================== the source tag (screen-fixed plate)
_TAGS = {}
def _tag_img(text):
    if text in _TAGS: return _TAGS[text]
    f = font(53)
    tw = f.measureText(text)
    w, h = int(tw + 64), 64
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + h / 2 + 19, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    _TAGS[text] = sf.makeImageSnapshot()
    return _TAGS[text]

def source_tag(c, text, p=1.0, x=80, y=236):
    """the source plate: cream text (cap 38 px) on a dark rounded plate; its left edge at x, its middle at y. p: 0..1 slide-in
    progress from the left edge (eased by the caller), >= 1 resting. Draw it OUTSIDE scenelib.camera (screen-fixed)."""
    if p <= 0: return
    img = _tag_img(text)
    dx = -(img.width() + x) * (1 - min(1.0, p))
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)


# ====================================================================== the clothes-chair mountain
CLOTHES = ["#a8553e", "#d8a23c", "#6a4a72", "#4a6a8a", "#8a8a90", "#c8b8a0", "#3e5a4a", "#b86a6a"]

def clothes_mountain(pl, cam, base=(3.53, .5, 4.03), height=1.75, L=(-.4, -.5, .7), rd=(0, -1, 0), ink=9, seed=3, sock_flag=True, rim=RIM):
    """a pile of hoodies, jeans, towels and a duvet heaped on THE chair, narrowing to a summit; drawn back to front through cam.
    Returns the summit point (world) for the cat."""
    r_ = np.random.default_rng(seed)
    bx, by, bz = base
    lumps = []
    n = 13
    for k in range(n):
        t = k / (n - 1)
        y = by + .1 + t * (height - .22)
        wd = .62 * (1 - t * .72) + .06
        for j in range(2 if t < .7 else 1):
            ox = r_.uniform(-.18, .18) * (1 - t); oz = r_.uniform(-.15, .15) * (1 - t)
            lumps.append(((bx + ox + (j - .5) * wd * .5, y, bz + oz), (wd * r_.uniform(.55, .8), .13 + .04 * r_.random(), wd * r_.uniform(.5, .75)),
                          CLOTHES[(k * 3 + j * 5 + seed) % len(CLOTHES)], r_.uniform(-25, 25)))
    items = sorted(lumps, key=lambda q: -cam.depth(q[0]))
    for (c, ax, col, rot) in items:
        cw = np.array(c, float)
        a1 = np.array([math.cos(math.radians(rot)) * ax[0], 0, math.sin(math.radians(rot)) * ax[0]])
        a3 = np.array([-math.sin(math.radians(rot)) * ax[2], 0, math.cos(math.radians(rot)) * ax[2]])
        shp = ellipsoid_path(cam, cw, [a1, np.array([0, ax[1], 0]), a3], n=12)
        m = form(pl, shp, col, light=L, shade=mix(col, "#14101c", .55), core=.06, grad=.8, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=None, smooth=.3)
        mm = m.full()
        # folds: two curved creases across each garment, and a hem line
        ctr = cam.pt(cw); rr = cam.rad(cw, ax[0])
        for s_ in (-.4, .3):
            pl.stroke([(ctr[0] - rr * .8, ctr[1] + s_ * rr * .5), (ctr[0], ctr[1] + s_ * rr * .5 + rr * .15), (ctr[0] + rr * .7, ctr[1] + s_ * rr * .5 - rr * .05)],
                      max(2, rr * .07), max(1, rr * .03), mix(col, "#0a0610", .6), alpha=.6, clip=mm, taper=(.3, .3))
        if r_.random() < .45:   # a sleeve or a jeans leg hanging over the edge
            side = r_.choice([-1, 1])
            s0 = cam.pt(cw + a1 * side * .9); s1 = cam.pt(cw + a1 * side * 1.25 + np.array([0, -.28, 0])); s2 = cam.pt(cw + a1 * side * 1.3 + np.array([0, -.5, .02]))
            sw = cam.rad(cw, .07)
            sl = D.taper_poly([s0, s1, s2], sw * 2, sw * 1.7, taper=(0, .1))
            form(pl, sl, col, light=L, shade=mix(col, "#14101c", .55), core=.08, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .8, R=sw)
            pl.stroke([(s2[0] - sw * .8, s2[1]), (s2[0] + sw * .8, s2[1])], 3, 3, mix(col, "#0a0610", .5), alpha=.7)
    top = (bx, by + height, bz)
    if sock_flag:
        q = cam.pt((bx + .12, by + height - .08, bz)); q2 = cam.pt((bx + .2, by + height - .32, bz - .02)); q3 = cam.pt((bx + .27, by + height - .4, bz - .02))
        sw = cam.rad(top, .045)
        so = D.taper_poly([q, q2, q3], sw * 2, sw * 1.8, taper=(0, .2))
        m = form(pl, so, "#e8e4dc", light=L, shade="#8a8690", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=sw)
        mm = m.full()
        for k in range(3):
            a_ = (q[0] * (1 - k * .3) + q2[0] * k * .3, q[1] * (1 - k * .3) + q2[1] * k * .3)
            pl.stroke([(a_[0] - sw, a_[1]), (a_[0] + sw, a_[1])], sw * .35, sw * .35, "#c8463a", alpha=.85, clip=mm, taper=(0, 0))
    return top
