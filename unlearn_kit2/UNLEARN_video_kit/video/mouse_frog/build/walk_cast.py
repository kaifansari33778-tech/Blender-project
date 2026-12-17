"""walk_cast.py - the shared cast, sets and prediction layer of 'walk_faster' (UNLEARN). Artist A owns it; B and C import it
read-only and ask A for changes.

Look: the genius_habits / crab_pulls depthlight look (warm ink, soft form + one core shadow, the source BEHIND, rim, glow,
haze, one fixed grade per shot). The first part is COPIED from video/genius_habits/build/genius_cast.py (never imported).

Contents (second part):
  LOOKS, tourist(i), commuter(i)   outfits: planner (navy bomber, rust collar/cuffs, quiff, sling strap + chest bag),
                                   follower (mustard puffer, huge grey backpack, earbuds), beanie (brick beanie, grey coat,
                                   tote), wall1-3 (the Human Wall), zombie (charcoal hoodie), guide, suitcase man, tourists, 24 commuters
  person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, arms=...)   ANY of them chest-up at any yaw/pitch (redrawn per camera)
  head_full(...)                   the head alone (hair styles quiff/tousled/short/bob/bun/ponytail/curly/bald, hats beanie/cap/
                                   sunhat, beard, glasses, earbuds, headphones)
  cup(), phone(), flag(), suitcase()   props (draw cup/phone with sleeve(..., hold_under=...) so the ball hand wraps them)
  pigeon(p, x, y, s, L, rd, facing, step, bob, look_down)        a real feral pigeon in profile
  Hallway (HALL_PAL), Station (HALL_STATION)   the metro corridor and the concourse, painted through any Cam
  layer_box/ruler/footprints/path/arrow/circle/ghost/red_outline/steam, ghost_image, sparkle   the cyan prediction layer
  bang()                           the white '!' bubble;   source_tag(c, text, line2, p)   the source plate
  grade_params / finish            ONE fixed grade per shot (black point <= .05, total gamma .45-2.6), warm darks
No grain anywhere."""
import sys, math, os
import numpy as np, cv2, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"
import hashlib, inspect, glob, json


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


# ######################################################################################################################
# ===================================================================== walk_faster: THE CAST (Artist A owns; B, C read)
# ######################################################################################################################
# Everything above this line is COPIED from video/genius_habits/build/genius_cast.py (helpers, ball head, face, hair,
# beanie, beard, caps, bean, arm, folds, lettering, Keeper, put, light pass, finish, form_alb, HSPEC, head_pt). Copied,
# never imported. Everything below is new for walk_faster.

def grade_params(img, median=36.0):
    """ONE tone fit per shot (genius lessons): black point held <= .05, the TOTAL gamma clamped to .45-2.6."""
    b = min(.05, float(np.percentile(img.max(axis=2), 1.0) * .9))
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        g = min(max(g, .45 / g_tot), 2.6 / g_tot)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [float(b), float(g_tot)]

def warm_darks(img, k=.1):
    """the shadows warm after the fit (genius Critic: warm_darks >= .1, tint (.55, .38, .2))"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .38, .2], np.float32) * .5, 0, 1)

def finish(img, L, prm, occl=None, chroma=.88):
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)

# ---------------------------------------------------------------------------------------------------- colours
NAVY, NAVY_SH, NAVY_DK = "#2a3d6a", "#101a34", "#1c2a4c"
RUST, RUST_SH = "#c4602e", "#6a2a12"
TEE = "#f2eee6"
STRAP, STRAP_SH = "#2c2a2e", "#0e0c10"
QHAIR, QHAIR_SH = "#1e1512", "#070404"
PUFF, PUFF_SH, PUFF_DK = "#e2a52e", "#8a5a12", "#b67e1a"
PACK, PACK_SH = "#8f949c", "#3e424a"
FHAIR, FHAIR_SH = "#7a4a2c", "#3a1e10"
BRICK, BRICK_SH = "#b4432e", "#5a1a10"
COAT, COAT_SH = "#8e9096", "#3e4048"
TOTE = "#dccaa2"
CUP, CUP_SH, KRAFT = "#f4efe6", "#a89c90", "#b8875a"
CYAN = "#5ff2ff"
RED_L = "#ff4f5a"

# one palette for the metro corridor (A, B and C all draw the Hallway from it)
HALL_PAL = dict(
    tile_lo="#3c8e8a", tile_lo_sh="#1e5254", border="#24605e", tile_hi="#ebdfc4", tile_hi_sh="#a8987c", grout="#b9ad94",
    grout_lo="#2a6a68", ceil="#d9d2c2", floor="#aaa59c", floor_dk="#8c877e", strip="#e8c84a", light="#fff6dc",
    exit="#fff1c8", exit_warm="#ffcf8a", step="#c9bfa8", rail="#c8a050", gate="#9aa2a8", gate_glass="#bfe4ea",
    pillar="#ebdfc4", poster=["#e8865a", "#5a7ab0", "#f0c060", "#8a5a9a", "#5aa080"], sign="#2c5aa0", shadow=(.42, .36, .40))
# the station concourse
HALL_STATION = dict(
    wall="#6e7c8e", wall_sh="#3c4658", floor="#b9b4aa", floor2="#a8a298", window="#fff4d8", mull="#3a4456", truss="#3e4a5e",
    board="#1c2434", board_amber="#ffb24a", board_white="#e8ecf0", kiosk="#e8a050", kiosk2="#5a9a8a", col="#7c8a9c",
    stair="#9a958c", rail="#c8a050", ceil="#5a6678")

# ---------------------------------------------------------------------------------------------------- looks (outfits)
LOOKS = dict(
    planner=dict(top="bomber", col=NAVY, sh=NAVY_SH, cuff=RUST, cuff_sh=RUST_SH, hair="quiff", hair_col=QHAIR, hair_sh=QHAIR_SH,
                 strap=True, w=.94, legs="#3a3a42", shoe="#e8803a", sole="#f4efe6"),
    follower=dict(top="puffer", col=PUFF, sh=PUFF_SH, cuff=PUFF_DK, cuff_sh=PUFF_SH, hair="tousled", hair_col=FHAIR,
                  hair_sh=FHAIR_SH, earbuds=True, backpack=True, w=1.1, brows="raised", legs="#34465e"),
    beanie=dict(top="coat", col=COAT, sh=COAT_SH, cuff=COAT, cuff_sh=COAT_SH, hair="short", hair_col="#3a2a22", hair_sh="#140c08",
                hat="beanie", hat_col=BRICK, tote=True, inner="#3a3a44", w=1.0),
    wall1=dict(top="jacket", col="#b8a2d8", sh="#5e4a80", cuff="#b8a2d8", cuff_sh="#5e4a80", hair="bob", hair_col="#5a3a2a", hair_sh="#24140c", w=.95),
    wall2=dict(top="jacket", col="#a8c4a0", sh="#4a6a48", cuff="#a8c4a0", cuff_sh="#4a6a48", hair="short", hair_col="#2a2020", hair_sh="#100808",
               hat="beanie", hat_col="#7a9a72", w=1.0),
    wall3=dict(top="jacket", col="#f2b89a", sh="#94584a", cuff="#f2b89a", cuff_sh="#94584a", hair="bun", hair_col="#8a5230", hair_sh="#3a1e10", w=.95),
    zombie=dict(top="hoodie", col="#4a4c54", sh="#1c1c24", cuff="#4a4c54", cuff_sh="#1c1c24", hair="short", hair_col="#1e1612", hair_sh="#080404",
                hood=True, w=1.02),
    guide=dict(top="shirt", col="#d8c8a8", sh="#7a6a50", cuff="#d8c8a8", cuff_sh="#7a6a50", hair="ponytail", hair_col="#2a1c14", hair_sh="#0c0604",
               lanyard=True, w=.95),
    suitcase=dict(top="coat", col="#5a4a3e", sh="#24180e", cuff="#5a4a3e", cuff_sh="#24180e", hair="bald", hair_col="#4a3a30", hair_sh="#1a100a",
                  beard="#4a3a30", glasses=True, inner="#d8d0c0", w=1.08),
)
# Beanie Man in the metro corridor (shots 27, 28, 31, 36): the corridor light and grade turn BRICK brown, so his hat is painted redder
# there and comes out of the grade as the brick red of shots 6-8. Street and lab shots keep LOOKS["beanie"].
BRICK_HALL = "#ff2a12"
LOOKS["beanie_hall"] = dict(LOOKS["beanie"], hat_col=BRICK_HALL)
def tourist(i):
    hair = ["short", "bob", "curly", "short", "ponytail"][i % 5]
    hc = ["#3a2a20", "#c89a60", "#1a1210", "#6a4a30", "#8a5a3a"][i % 5]
    return dict(top="shirt", col=["#d6c4a0", "#cdbb96", "#dccaa8", "#d0be98", "#d8c49c"][i % 5], sh="#7a6a4c", cuff="#d6c4a0",
                cuff_sh="#7a6a4c", hair=hair, hair_col=hc, hair_sh=mix(hc, "#000000", .6), hat="sunhat", hat_col="#ece4cc",
                lanyard=True, w=[.95, 1.0, 1.05, .92, 1.0][i % 5], glasses=(i == 2))
# 24 commuters: varied tops, hair, hats, accessories (faces always shown)
_CT = ["jacket", "coat", "hoodie", "shirt", "puffer", "cardigan"]
_CC = [("#5a7a9a", "#26384c"), ("#9a5a4a", "#4a2018"), ("#6a8a5a", "#2e4426"), ("#c8b48a", "#6a5a3c"), ("#4a4a5a", "#1c1c26"),
       ("#a86a8a", "#50283e"), ("#3e6a6a", "#163232"), ("#b8885a", "#5a3a1a"), ("#7a7a84", "#34343c"), ("#c86a4a", "#62281a"),
       ("#5a5a7a", "#24243c"), ("#8a9a6a", "#3e4a26")]
_CH = ["short", "bob", "bun", "curly", "ponytail", "short", "bald", "short", "bob", "curly", "short", "ponytail"]
_HC = ["#2a1c14", "#5a3a22", "#1a1210", "#3a2418", "#8a5a30", "#c8a060", "#4a3a30", "#1e1814", "#6a3a22", "#2a2020", "#9a9a9a", "#3a2a1e"]
def commuter(i):
    col, sh = _CC[i % len(_CC)]
    k = dict(top=_CT[i % len(_CT)], col=col, sh=sh, cuff=col, cuff_sh=sh, hair=_CH[i % len(_CH)], hair_col=_HC[(i * 5) % len(_HC)],
             hair_sh=mix(_HC[(i * 5) % len(_HC)], "#000000", .6), w=[.92, 1.0, 1.08, .96, 1.04][i % 5], inner=["#e8e0d0", "#3a3a44", "#d8c8a8"][i % 3])
    if i % 7 == 3: k.update(hat="beanie", hat_col=["#c8a040", "#3a5a8a", "#8a3a4a"][i % 3])
    if i % 9 == 5: k.update(hat="cap", hat_col="#3a4a5a")
    if k["hair"] == "bald" or i % 11 == 4: k["beard"] = k["hair_col"]
    if i % 5 == 2: k["glasses"] = True
    if i % 6 == 1: k["scarf"] = ["#c84a3a", "#e8c060", "#5a8aa0"][i % 3]
    if i % 4 == 0: k["phone"] = True
    if i % 8 == 6: k["headphones"] = True
    return k

# ---------------------------------------------------------------------------------------------------- hair styles
def _hl(front, temple, side, back):
    return hair_region(hl_front=front, temple=temple, hl_side=side, hl_back=back)
HAIRFN = dict(quiff=_hl(40, 22, 4, -52), short=_hl(42, 20, 4, -50), tousled=_hl(42, 20, 4, -50), bob=_hl(40, 4, -44, -58),
              bun=_hl(44, 18, 2, -36), ponytail=_hl(44, 18, 2, -34), curly=_hl(36, 12, -4, -48))

# quiff: sculpted lumps in head-local space (X = the head's left, Y up, Z out of the face), swept to the head's right and back
QUIFF = [((-.05, .9, .56), (.6, .3, .3)), ((0, .98, .08), (.62, .2, .52)), ((-.42, .86, .3), (.28, .28, .38)), ((.12, .97, .5), (.4, .3, .24))]

def lump_path(hx, hy, r, yaw, pitch, C, A, n=9):
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            X = C[0] + A[0] * math.cos(th); Y = C[1] + A[1] * math.sin(th) * math.cos(ph); Z = C[2] + A[2] * math.sin(th) * math.sin(ph)
            pts.append(head_pt(hx, hy, r, X, Y, Z, yaw, pitch)[:2])
    return hull(pts), head_pt(hx, hy, r, *C, yaw, pitch)[2]

def quiff(p, hx, hy, r, yaw, pitch, col, sh, L, rd, ink, rim):
    shapes = [lump_path(hx, hy, r, yaw, pitch, C, A)[0] for C, A in QUIFF]
    shp = D.path_union(*shapes)
    m = form(p, shp, col, light=L, shade=sh, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), spec=(.12, 16),
             ink=ink * .85, R=r * .22)
    mm = m.full()
    # strands sweeping from the front-left over to the right and back (they turn with the head)
    for k, (x0, y0, z0) in enumerate([(.45, .9, .7), (.3, 1.05, .55), (.1, 1.12, .4), (.55, .78, .55), (.2, .82, .78)]):
        pts = [head_pt(hx, hy, r, x0 - t * 1.0, y0 + .08 * math.sin(t * 3) , z0 - t * .9, yaw, pitch) for t in np.linspace(0, 1, 5)]
        if max(q[2] for q in pts) < -.3: continue
        p.stroke([q[:2] for q in pts], r * .03, 1.2, mix(col, "#0a0404", .6), alpha=.65, clip=mm, taper=(.2, .6))
    for (x0, y0, z0) in [(.2, 1.0, .62), (-.1, 1.15, .3)]:
        pts = [head_pt(hx, hy, r, x0 - t * .7, y0, z0 - t * .5, yaw, pitch) for t in np.linspace(0, 1, 4)]
        p.stroke([q[:2] for q in pts], r * .05, 1.5, mix(col, "#ffe6c8", .45), alpha=.5, clip=mm, taper=(.3, .6))
    return m

def bun(p, hx, hy, r, yaw, pitch, col, sh, L, rd, ink, rim, high=True):
    C = (0, 1.08, -.2) if high else (0, .55, -.95)
    shp, z = lump_path(hx, hy, r, yaw, pitch, C, (.38, .32, .36))
    form(p, shp, col, light=L, shade=sh, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .2)

def ponytail(p, hx, hy, r, yaw, pitch, col, sh, L, rd, ink, rim):
    pts = [head_pt(hx, hy, r, 0, .6 - t * 1.0, -1.0 - .25 * math.sin(t * 2.4), yaw, pitch) for t in np.linspace(0, 1, 6)]
    shp = D.taper_poly([q[:2] for q in pts], r * .42, r * .18, taper=(.1, .5))
    form(p, shp, col, light=L, shade=sh, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .15)
    return float(np.mean([q[2] for q in pts]))

def curls(p, hx, hy, r, yaw, pitch, col, sh, L, rd, ink, rim, seed=0):
    r_ = np.random.default_rng(seed); shapes = []
    for _ in range(22):
        lo = r_.uniform(-180, 180); la = r_.uniform(10, 80)
        if abs(lo) < 40: la = max(la, 46)
        x, y, z = on_ball(hx, hy, r * 1.08, lo, la, yaw, pitch)
        if z < -.05: continue
        shapes.append(ellipse(x, y, r * .2, r * .17))
    if shapes:
        form(p, D.path_union(*shapes), col, light=L, shade=sh, core=.12, grad=.85, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .12)

def earbud(p, hx, hy, r, yaw, pitch, L, rd, ink):
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.02, sg * 92, -8, yaw, pitch)
        if z < -.1: continue
        cxs = on_ball(hx, hy, r, 0, -8, yaw, pitch)[0]; out = 1 if x > cxs else -1
        bx = x + out * r * .07
        stem = D.taper_poly([(bx, y), (bx + out * r * .02, y + r * .26)], r * .07, r * .06, taper=(0, 0))
        form(p, D.path_union(ellipse(bx, y, r * .1, r * .095), stem), "#fbfbf8", light=L, shade="#a8b0b8", core=.15,
             spec=(.6, 12), rim=RIM, rim_dir=rd, rim_px=3, ink=max(3, ink * .4), R=r * .06)

def headphones(p, hx, hy, r, yaw, pitch, col, L, rd, ink):
    band = [on_ball(hx, hy, r * 1.12, sg * l, la, yaw, pitch) for sg, l, la in ((-1, 92, 0), (-1, 70, 60), (1, 0, 88), (1, 70, 60), (1, 92, 0))]
    p.stroke([q[:2] for q in band], r * .1, r * .1, col, taper=(0, 0)); p.stroke([q[:2] for q in band], r * .13, r * .13, INK_W, alpha=.5, taper=(0, 0))
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.04, sg * 94, -6, yaw, pitch)
        if z < -.15: continue
        form(p, ellipse(x, y, r * .2 * (1 - abs(z) * .4), r * .26), col, light=L, shade=mix(col, "#000000", .6), core=.12, spec=(.4, 10),
             rim=RIM, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .08)

def glasses(p, hx, hy, r, yaw, pitch, spec, ink):
    pts = []
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.02, sg * spec.get("eye_lon", 27), spec.get("eye_lat", -2), yaw, pitch)
        if z < .15: continue
        p.ink(ellipse(x, y, r * .2 * max(.4, z), r * .19), max(3, r * .035), "#2a2226"); pts.append((x, y))
    if len(pts) == 2:
        a, b = sorted(pts)
        p.stroke([(a[0] + r * .2, a[1] - r * .02), (b[0] - r * .2, b[1] - r * .02)], max(3, r * .03), max(3, r * .03), "#2a2226", taper=(0, 0))

def sunhat(p, hx, hy, r, yaw, pitch, col, L, rd, ink, rim):
    """a pale bucket sun hat: a soft crown on the top of the ball and a drooping round brim"""
    # the brim is tilted up at the front (pushed back on the head) so the eyes and brows show under it from any camera
    ring_o = [head_pt(hx, hy, r, 1.36 * math.cos(t), .42 + .3 * math.sin(t), 1.36 * math.sin(t), yaw, pitch)[:2] for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
    ring_lo = [head_pt(hx, hy, r, 1.3 * math.cos(t), .3 + .3 * math.sin(t), 1.3 * math.sin(t), yaw, pitch)[:2] for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
    hull = cv2.convexHull(np.array(ring_o + ring_lo, np.float32)).reshape(-1, 2)
    ring_o = [tuple(map(float, q)) for q in hull]       # a brim with thickness: never a stick when seen edge-on
    ring_i = [head_pt(hx, hy, r, 1.0 * math.cos(t), .5, 1.0 * math.sin(t), yaw, pitch)[:2] for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
    brim = poly(ring_o)
    form(p, brim, mix(col, "#000000", .05), light=L, shade=mix(col, "#5a4a30", .45), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .2, smooth=.4)
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.07)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la))
    form_m(p, crown, col, light=L, shade=mix(col, "#5a4a30", .45), core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), ink=ink * .75, R=r * .4)
    band = [on_ball(hx, hy, r * 1.08, l, 30, yaw, pitch) for l in range(-180, 181, 12)]
    vis = [q[:2] for q in band if q[2] > -.05]
    if len(vis) > 2: p.stroke(vis, r * .09, r * .09, "#c87a5a", alpha=.85, clip=crown.full(), taper=(0, 0))

FRINGE = [(-60, -42, -55, 8), (-43, -25, -38, 7), (-26, -5, -18, 7), (-6, 15, 4, 12), (14, 33, 25, 7), (32, 51, 44, 7)]   # longitudes from, to, tip; drop
def fringe(p, hx, hy, r, yaw, pitch, hc, hs, ink):
    """the follower's messy fringe (from the cover): locks hanging from the real hairline, ink only on their free edge"""
    la = np.arange(-60, 80, .5)
    def hl(lo): return float(la[np.argmax(np.asarray(HAIRFN["tousled"](np.full_like(la, lo), la), float) > .5)])
    at = lambda lo, la_: on_ball(hx, hy, r * 1.05, lo, la_, yaw, pitch)
    lw = max(1.6, ink * .64)
    for a, b, t, drop in FRINGE:
        if min(at(a, hl(a))[2], at(b, hl(b))[2], at(t, hl(t) - drop)[2]) < .06: continue          # round the side of the head
        A, C_, T = at(a, hl(a) + 1)[:2], at(b, hl(b) + 1)[:2], at(t, hl(t) - drop)[:2]
        up = [at(b, hl(b) + 7)[:2], at((a + b) / 2, hl((a + b) / 2) + 7)[:2], at(a, hl(a) + 7)[:2]]
        c1 = ((A[0] + T[0]) / 2 - r * .02, (A[1] + T[1]) / 2 + r * .03); c2 = ((C_[0] + T[0]) / 2 + r * .02, (C_[1] + T[1]) / 2 + r * .03)
        p.flat(poly([A, c1, T, c2, C_] + up), hc)
        p.flat(poly([T, c2, C_, ((A[0] + C_[0]) / 2, (A[1] + C_[1]) / 2)]), hs, alpha=.35, blur=max(1, r * .0125))
        p.stroke([A, c1, T], lw, lw, INK_W, taper=(0, 0)); p.stroke([T, c2, C_], lw, lw, INK_W, taper=(0, 0))

def head_full(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM):
    """any cast head: ball + hair style + hat + face + ears + extras (earbuds, glasses, headphones). Returns anchor points."""
    hc, hs = look.get("hair_col", QHAIR), look.get("hair_sh", QHAIR_SH)
    hair = look.get("hair", "short"); hat = look.get("hat")
    spec = dict(spec); spec.setdefault("brows", look.get("brows", "calm"))
    if hair == "bob" or hat == "sunhat": spec.setdefault("ears", hair != "bob")
    if hair == "ponytail":
        z = head_pt(hx, hy, r, 0, 0, -1.1, yaw, pitch)[2]
        if z < 0: ponytail(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hair == "bun" and head_pt(hx, hy, r, 0, 1.08, -.2, yaw, pitch)[2] < -.4: bun(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hair == "bob":   # the bob's volume below the ears, behind the jaw
        g = sphere_grid(hx, hy, r, yaw, pitch, 1.14)
        bk = region_mask(g, lambda lo, la: (np.abs(lo) > 70) * D.smoothstep(-62, -56, la) * (1 - D.smoothstep(30, 36, la)))
        form_m(p, bk, hc, light=L, shade=hs, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .3)
    rear = abs(((yaw + 180) % 360) - 180) > 100
    if rear:   # the near ear as an open C that sticks out past the ball (drawn before it: the ball covers its inner half)
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 100, -8, yaw, pitch)
            if abs(z) > .55: continue
            out = 1 if x > hx else -1
            ex_ = hx + out * r * .97
            form(p, ellipse(ex_, y, r * .17, r * .23), mix(SKIN, "#c8b0ac", .2), light=L, shade=SKIN_SH, core=.2, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .1)
            p.stroke([(ex_ + out * r * .02, y - r * .12), (ex_ + out * r * .09, y), (ex_ + out * r * .02, y + r * .12)], max(2, r * .025), 1.5, "#8a6a6a", alpha=.8, taper=(.3, .3))
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    if rear:   # one cheek line from under the ear toward the chin + the jaw shade: a turned head, never a blank egg
        hm = rast(ellipse(hx, hy, r - ink * .3, r - ink * .3)).full()
        for sg in (-1, 1):
            a_ = on_ball(hx, hy, r, sg * 86, -24, yaw, pitch); b_ = on_ball(hx, hy, r, sg * 62, -52, yaw, pitch)
            if a_[2] < -.05 and b_[2] < -.05: continue
            p.stroke([a_[:2], ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + r * .03), b_[:2]], max(3, r * .04), max(2, r * .025), INK_W, alpha=.85, clip=hm, taper=(.3, .5))
            p.multiply(ellipse(b_[0], b_[1] + r * .1, r * .3, r * .16), (.72, .64, .68), alpha=.6, blur=r * .08, clip=hm)
    if look.get("beard"): short_beard(p, hx, hy, r, yaw, pitch, look["beard"], L, rim=rim, rim_dir=rd, ink=ink * .8, top=-36)
    if hair != "bald" and not (hat == "beanie" and hair == "short"):
        paint_hair(p, hx, hy, r, yaw, pitch, hc, HAIRFN.get(hair, HAIRFN["short"]), L, rim=rim, rim_dir=rd, ink=ink * .8,
                   vol=1.13 if hair in ("bob", "curly") else 1.05, locks=7, seed=len(hair) * 3 + int(abs(yaw)) % 5, shade=hs)
    if hair == "bald":
        g = sphere_grid(hx, hy, r, yaw, pitch, 1.02)
        ring = region_mask(g, lambda lo, la: D.smoothstep(96, 108, np.abs(lo)) * D.smoothstep(-34, -28, la) * (1 - D.smoothstep(4, 10, la)))
        form_m(p, ring, hc, light=L, shade=hs, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15)
    if hat == "beanie" and hair == "short":   # sideburns under the cuff
        g = sphere_grid(hx, hy, r, yaw, pitch, 1.03)
        sb = region_mask(g, lambda lo, la: (1 - D.smoothstep(3.0, 6.0, np.abs(np.abs(lo) - 91))) * D.smoothstep(-10, -5, la) * (1 - D.smoothstep(16, 20, la)) +
                         (np.abs(lo) > 60) * D.smoothstep(-8 - 24 * np.clip((np.abs(lo) - 95) / 70, 0, 1) - 1.5, -8 - 24 * np.clip((np.abs(lo) - 95) / 70, 0, 1) + 1.5, la) * (1 - D.smoothstep(16, 20, la)) * D.smoothstep(94, 104, np.abs(lo)))
        form_m(p, sb, hc, light=L, shade=hs, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15)
    if hair == "quiff": quiff(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hair == "tousled":
        fringe(p, hx, hy, r, yaw, pitch, hc, hs, ink)
    if hair == "curly": curls(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hair == "bun" and head_pt(hx, hy, r, 0, 1.08, -.2, yaw, pitch)[2] >= -.4: bun(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hair == "ponytail" and head_pt(hx, hy, r, 0, 0, -1.1, yaw, pitch)[2] >= 0: ponytail(p, hx, hy, r, yaw, pitch, hc, hs, L, rd, ink, rim)
    if hat == "beanie": beanie(p, hx, hy, r, yaw, pitch, look.get("hat_col", BRICK), L, rim=rim, rim_dir=rd, ink=ink * .85, cuff_lo=14, cuff_hi=34)
    if hat == "cap": flat_cap(p, hx, hy, r, yaw, pitch, look.get("hat_col", "#3a4a5a"), L, rim=rim, rim_dir=rd, ink=ink * .85)
    draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if look.get("glasses") and abs(((yaw + 180) % 360) - 180) < 50: glasses(p, hx, hy, r, yaw, pitch, spec, ink)
    if look.get("earbuds"): earbud(p, hx, hy, r, yaw, pitch, L, rd, ink)
    if look.get("headphones"): headphones(p, hx, hy, r, yaw, pitch, "#3a3a44", L, rd, ink)
    if hat == "sunhat": sunhat(p, hx, hy, r, yaw, pitch, look.get("hat_col", "#ece4cc"), L, rd, ink, rim)
    return dict(crown=head_pt(hx, hy, r, 0, 1.0, 0, yaw, pitch)[:2], chin=head_pt(hx, hy, r, 0, -1.0, .1, yaw, pitch)[:2])

# ---------------------------------------------------------------------------------------------------- bodies and garments
def torso_shape(hx, hy, r, yaw, bottom=6.5, w=1.0, lean=0.0, puff=0.0, tuck=0.0, square=False):
    """the body: square shoulders reached 1.1 r below the neck (absolute, not a share of the length, or long bodies read as
    sloped tubes), then straight. tuck: how much a rib hem draws the last .4 r in (the jacket ends there, the legs are separate)"""
    a = math.radians(yaw); pts_l, pts_r = [], []
    top = hy + r * .72
    n = 24
    for t in np.linspace(0, 1, n):
        y = top + (hy + r * bottom - top) * t
        u = (y - top) / r
        wf = r * w * (.6 + puff * .12 + (.62 + puff * .1) * math.sin(min(1, u / 1.1) * math.pi / 2) + .06 * min(1, u / 4))
        if tuck: wf *= 1 - tuck * D.smoothstep(bottom - .5, bottom - .1, (y - hy) / r)
        wd = wf * (.82 + puff * .1)
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, u / 1.5) + lean * t
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    flat_b = []
    if square:        # a straight hem with small round corners: without these points the curve bulges past the jacket's sides
        (xl, yb), (xr, _) = pts_l[-1], pts_r[-1]; q = r * .07
        pts_l[-1], pts_r[-1] = (xl, yb - q), (xr, yb - q)
        flat_b = [(xr - q, yb), (xr - 3 * q, yb), ((xl + xr) / 2, yb), (xl + 3 * q, yb), (xl + q, yb)]
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + flat_b + pts_l[::-1], t=.8)
    return shp, dict(sh_l=pts_l[2], sh_r=pts_r[2], pts_l=pts_l, pts_r=pts_r)

HEM = dict(bomber=4.3, puffer=4.6, coat=5.7, hoodie=4.5, jacket=4.4, shirt=4.7, cardigan=4.5)
LEGS_COLS = ["#2c3244", "#3a3a40", "#4a4036", "#2a2a2e", "#40485a", "#5a4a3a", "#30383a"]
def legs_col(look):
    import zlib
    return look.get("legs") or LEGS_COLS[zlib.crc32(str(look.get("col")).encode()) % len(LEGS_COLS)]

def trousers(p, look, hx, hy, r, yaw, L, rd, ink, rim, y0, y1, w, stride=None, foot=False, lean=0.0):
    """TWO legs from under the jacket hem (y0) to y1, drawn before the torso. stride: None = standing, else the walk phase in
    cycles (0..1, any float: it is continuous, no drawing swaps); the legs are half a cycle apart, the forward one is lower,
    bigger and in front. foot=True ends them in the look's shoes with the soles at y1. The gap between the legs starts at the hem."""
    a = math.radians(yaw); s, cb = math.sin(a), abs(math.cos(a))
    lc = legs_col(look); dk = mix(lc, "#000000", .6); dr = 1 if s >= 0 else -1
    hw = r * w * 1.28 * math.sqrt(cb ** 2 + (.82 * s) ** 2) * .95; cx = hx - s * r * .22 + lean
    lw_ = hw * (.46 + .2 * (1 - cb)); sep = hw * .53 * cb; Ln = y1 - y0
    out = []
    for sg in (-1, 1):
        th = None if stride is None else 2 * math.pi * (stride + (0 if sg < 0 else .5))
        fw = 0.0 if th is None else math.cos(th)                      # +1 foot in front, -1 foot behind
        up = 0.0 if th is None else max(0.0, -math.sin(th)) ** 1.5    # the swinging leg lifts on its way forward
        out.append((fw, sg, up))
    for fw, sg, up in sorted(out):
        k = 1 + .07 * fw; hip = (cx + sg * sep, y0 - r * .5)
        ft = (cx + sg * sep * (1.04 if stride is None else .9) + s * min(r * .75, Ln * .25) * fw, y1 + (.05 * fw - .03 - .13 * up if stride is not None else 0) * min(Ln, r * 3))
        kn = ((hip[0] + ft[0]) / 2 + s * r * .3 * up + sg * r * .02, (hip[1] + ft[1]) / 2 - r * .1 * up)
        col = mix(lc, "#000000", .16 * (1 - fw) / 2) if stride is not None else lc
        fw_ = lw_ * .62 if foot else 0                                 # room for the shoe
        end = (ft[0], ft[1] - fw_)
        m = form(p, D.taper_poly([hip, kn, end], lw_ * 2 * k, lw_ * 1.62 * k, taper=(0, 0)), col, light=L, shade=dk, core=.1, grad=.8, rim=rim,
                 rim_dir=rd, rim_px=7, ink=ink, R=lw_).full()
        p.stroke([(hip[0] + s * lw_ * .35, y0 + r * .1), (kn[0] + s * lw_ * .35, kn[1]), (end[0] + s * lw_ * .3, end[1])], max(2, ink * .28), max(2, ink * .28), dk, alpha=.55, clip=m, taper=(.1, .3))
        p.stroke([(kn[0] - dr * lw_ * .8, kn[1] - lw_ * .1), (kn[0], kn[1] + lw_ * .12)], max(2, ink * .35), 1, dk, alpha=.7, clip=m, taper=(0, .6))
        if foot: shoe(p, ft[0], ft[1], lw_ * .8 * k, dr, look, L, rd, ink, rim, front=cb)
    p.multiply(poly([(cx - hw * 1.1, y0 - r * .1), (cx + hw * 1.1, y0 - r * .1), (cx + hw * 1.1, y0 + r * .34), (cx - hw * 1.1, y0 + r * .34)]), (.5, .46, .52), alpha=.6, blur=max(1, r * .08))

def shoe(p, x, y, s_, dr, look, L, rd, ink, rim=RIM, front=.8):
    """one trainer, sole on y: look['shoe'] upper, white sole, three laces; dr = the way the toe points on screen"""
    col = look.get("shoe", "#2e2a2c"); sole_ = look.get("sole", "#f4efe6"); tl = s_ * (1.75 - .45 * front)
    P_ = lambda u, v: (x + dr * u * s_, y + v * s_)
    up = spline([P_(-1.0, -.2), P_(-.8, -1.05), P_(.45, -1.0), (x + dr * tl, y - .42 * s_), (x + dr * tl, y - .12 * s_)], t=.6)
    form(p, up, col, light=L, shade=mix(col, "#3a0a00", .55), core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s_ * .5)
    so = spline([P_(-1.12, -.32), (x + dr * tl * 1.04, y - .32 * s_), (x + dr * tl * 1.04, y), P_(-1.1, 0)], t=.35)
    form(p, so, sole_, light=L, shade="#a8a098", core=.1, ink=ink * .8, R=s_ * .2)
    for k in range(3): p.stroke([P_(.2 + k * .25, -.92 + k * .12), P_(.38 + k * .25, -.66 + k * .1)], max(1.5, s_ * .08), max(1.5, s_ * .08), "#ffffff", alpha=.9, taper=(0, 0))

def hem_band(p, bm, look, hx, hy, r, L, ink, hem):
    """the jacket's own bottom edge, clipped to the jacket (never wider than it): a rib band on bomber / puffer / hoodie, a lit lip on the rest"""
    top = look.get("top"); col = look["col"]; y0 = hy + r * hem
    if top in ("bomber", "puffer", "hoodie"):
        bcol = NAVY_DK if top == "bomber" else mix(col, "#000000", .12)
        form(p, poly([(hx - 3 * r, y0 - r * .34), (hx + 3 * r, y0 - r * .34), (hx + 3 * r, y0 + r * .1), (hx - 3 * r, y0 + r * .1)]), bcol, light=L,
             shade=mix(bcol, "#000000", .55), core=.1, grad=.8, ink=0, R=r * .1, clip=bm)
        for xx in np.arange(hx - 2.2 * r, hx + 2.2 * r, r * .11):
            p.stroke([(xx, y0 - r * .3), (xx, y0)], 2, 2, mix(bcol, "#000000", .5), alpha=.55, clip=bm, taper=(0, 0))
        p.stroke([(hx - 3 * r, y0 - r * .34), (hx + 3 * r, y0 - r * .34)], ink * .4, ink * .4, INK_W, alpha=.8, clip=bm, taper=(0, 0))
    else:
        p.stroke([(hx - 3 * r, y0 - r * .1), (hx + 3 * r, y0 - r * .1)], r * .05, r * .05, mix(col, "#fff4dc", .35), alpha=.45, clip=bm, taper=(0, 0))

def _front_x(hx, r, yaw, y_rel=0): return hx + math.sin(math.radians(yaw)) * r * .42

def band_path(pts, w0, w1=None):
    return D.taper_poly(pts, w0, w0 if w1 is None else w1, taper=(0, 0))

def garment(p, bm, look, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5):
    """front / rear details of each top, clipped to the torso mask bm"""
    a = math.radians(yaw); cb, s = math.cos(a), math.sin(a)
    fx = _front_x(hx, r, yaw); k = max(.25, abs(cb))
    top = look.get("top"); col, sh = look["col"], look["sh"]
    lit = mix(col, "#fff4dc", .45)
    side = 1 if s >= 0 else -1          # + : we see the head's left side (face turned to screen right)
    if cb > -.25:
        if top == "bomber":
            # white tee in the open zip, the rust rib collar, the zip, the sling strap and the chest bag
            p.flat(spline([(fx - r * .36 * k, hy + r * .82), (fx + r * .36 * k, hy + r * .82), (fx + r * .12, hy + r * 1.75), (fx - r * .12, hy + r * 1.75)], t=.5), TEE, clip=bm)
            p.multiply(ellipse(fx, hy + r * .95, r * .4 * k, r * .2), (.7, .66, .72), alpha=.7, blur=r * .06, clip=bm)
            for sg in (-1, 1):   # the zip edges, open at the top
                pts = [(fx + sg * r * .36 * k, hy + r * .86), (fx + sg * r * .14, hy + r * 1.45), (fx + sg * r * .02, hy + r * 1.95), (fx + sg * r * .02 + side * 2, hy + r * bottom)]
                p.stroke(pts, r * .05, r * .05, NAVY_SH, alpha=.7, clip=bm, taper=(0, 0))
                p.stroke(pts, ink * .45, ink * .45, INK_W, clip=bm, taper=(0, 0))
            p.stroke([(fx + r * .015, hy + r * 1.95), (fx + r * .02, hy + r * bottom)], r * .035, r * .035, "#b8bcc4", alpha=.8, clip=bm, taper=(0, 0))
            zp = (fx + r * .1, hy + r * 1.95)
            form(p, spline([(zp[0] - r * .05, zp[1]), (zp[0] + r * .05, zp[1]), (zp[0] + r * .06, zp[1] + r * .2), (zp[0] - r * .06, zp[1] + r * .2)], t=.4),
                 "#c8ccd4", light=L, shade="#5a5e68", core=.1, spec=(.6, 10), ink=3, R=r * .04)
            cl = [(fx - r * .78 * k - side * r * .05, hy + r * .74), (fx - r * .42 * k, hy + r * 1.02), (fx - r * .2, hy + r * 1.1)]
            cr = [(fx + r * .78 * k - side * r * .05, hy + r * .74), (fx + r * .42 * k, hy + r * 1.02), (fx + r * .2, hy + r * 1.1)]
            back = [(fx - r * .78 * k, hy + r * .74), (fx - r * .1, hy + r * .58), (fx + r * .78 * k, hy + r * .74)]
            for pts in (back, cl, cr):
                bp = band_path(pts, r * .22, r * .2)
                m = form(p, bp, RUST, light=L, shade=RUST_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .08)
                mm = m.full()
                sp = D.sample_spline(pts, 12)
                for x, y, tx, ty in sp:
                    p.stroke([(x + ty * r * .1, y - tx * r * .1), (x - ty * r * .1, y + tx * r * .1)], 2.2, 2.2, RUST_SH, alpha=.5, clip=mm, taper=(0, 0))
            if look.get("strap"):
                a0 = (hx + side * r * .78 * k + s * r * .2, hy + r * .95); a1 = (hx - side * r * .95 * k - s * r * .1, hy + r * 3.9)
                st = band_path([a0, ((a0[0] + a1[0]) / 2 + side * r * .05, (a0[1] + a1[1]) / 2), a1], r * .21)
                form(p, st, STRAP, light=L, shade=STRAP_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .55, R=r * .06, clip=bm)
                bx, by = a0[0] + (a1[0] - a0[0]) * .32, a0[1] + (a1[1] - a0[1]) * .32
                form(p, poly([(bx - r * .13, by - r * .08), (bx + r * .13, by - r * .08), (bx + r * .13, by + r * .1), (bx - r * .13, by + r * .1)]),
                     "#9aa0a8", light=L, shade="#40444c", core=.1, spec=(.6, 10), ink=3, R=r * .04, clip=bm)
                bgx, bgy = hx - side * r * .62 * k, hy + r * 3.55
                bag = spline([(bgx - r * .5, bgy - r * .3), (bgx + r * .5, bgy - r * .36), (bgx + r * .56, bgy + r * .3), (bgx - r * .54, bgy + r * .34)], t=.35)
                m = form(p, bag, "#34323a", light=L, shade="#100e14", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .15, clip=bm)
                p.stroke([(bgx - r * .42, bgy - r * .14), (bgx + r * .44, bgy - r * .2)], 3, 3, "#8a8a92", alpha=.8, clip=m.full(), taper=(0, 0))
                form(p, ellipse(bgx + r * .32, bgy - r * .14, r * .05, r * .07), "#b8bcc4", light=L, shade="#5a5e68", core=.1, spec=(.6, 8), ink=2, R=r * .03)
            folds(p, bm, [[(hx - r * .95, hy + r * 2.0), (hx - r * .5, hy + r * 2.6)], [(hx + r * .9, hy + r * 2.2), (hx + r * .5, hy + r * 2.8)],
                          [(hx - r * .7, hy + r * 4.4), (hx - r * .25, hy + r * 4.9)], [(hx + r * .35, hy + r * 4.6), (hx + r * .85, hy + r * 5.1)]],
                  w=r * .2, dark="#050a18", lit="#8aa0d8", a=.4, blur=r * .06, light2=(-L[0], -L[1]))
            if False:   # (old rib hem: hem_and_trousers draws it now)
                hy0 = hy + r * (bottom - .45)
                p.flat(poly([(hx - 3 * r, hy0), (hx + 3 * r, hy0), (hx + 3 * r, hy + r * bottom + 40), (hx - 3 * r, hy + r * bottom + 40)]), NAVY_DK, clip=bm)
                for xx in np.arange(hx - 2 * r, hx + 2 * r, r * .1):
                    p.stroke([(xx, hy0 + 3), (xx, hy + r * bottom)], 2, 2, NAVY_SH, alpha=.6, clip=bm, taper=(0, 0))
        elif top == "puffer":
            # tall puffy collar, zip, quilt bands (dark seam + lit puff), backpack straps with a chest clip
            for j in range(7):
                yy = hy + r * (1.55 + j * .72)
                bow = r * .14 * cb
                pts = [(hx - r * 2.0, yy - bow), (fx, yy + bow * .4), (hx + r * 2.0, yy - bow)]
                p.stroke(pts, r * .04, r * .04, sh, alpha=.75, clip=bm, taper=(0, 0))
                p.stroke([(x, y - r * .1) for x, y in pts], r * .12, r * .12, sh, alpha=.25, clip=bm, blur=r * .05, taper=(0, 0))
                p.stroke([(x, y - r * .36) for x, y in pts], r * .16, r * .16, "#fff0c0", alpha=.22, clip=bm, blur=r * .06, taper=(0, 0))
            p.stroke([(fx, hy + r * 1.2), (fx + side * 2, hy + r * bottom)], r * .05, r * .05, sh, alpha=.9, clip=bm, taper=(0, 0))
            p.stroke([(fx, hy + r * 1.2), (fx + side * 2, hy + r * bottom)], ink * .4, ink * .4, INK_W, clip=bm, taper=(0, 0))
            cpts = [(fx - r * .82 * k, hy + r * .7), (fx, hy + r * 1.08), (fx + r * .82 * k, hy + r * .7)]
            form(p, band_path(cpts, r * .38, r * .38), mix(col, "#ffffff", .04), light=L, shade=sh, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .65, R=r * .14)
            if look.get("backpack"):
                for sg in (-1, 1):
                    if cb < .45 and sg * s < 0: continue
                    sx0 = hx + sg * r * .78 * k - s * r * .1
                    pts = [(sx0, hy + r * .85), (sx0 + sg * r * .05, hy + r * 2.4), (sx0 + sg * r * .25, hy + r * 4.2)]
                    m = form(p, band_path(pts, r * .3, r * .26), "#5a5e66", light=L, shade="#22242a", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4,
                             ink=ink * .6, R=r * .08, clip=bm)
                    p.stroke([(x - r * .1, y) for x, y in pts], 2, 2, "#9a9ea6", alpha=.6, clip=m.full(), taper=(0, 0))
                    p.stroke([(x + r * .1, y) for x, y in pts], 2, 2, "#9a9ea6", alpha=.6, clip=m.full(), taper=(0, 0))
                    form(p, poly([(sx0 + sg * r * .05 - r * .12, hy + r * 3.0), (sx0 + sg * r * .05 + r * .12, hy + r * 3.0), (sx0 + sg * r * .08 + r * .12, hy + r * 3.3), (sx0 + sg * r * .08 - r * .12, hy + r * 3.3)]),
                         "#2a2c30", light=L, shade="#0a0a0c", core=.1, ink=3, R=r * .04, clip=bm)
                if cb > .45:
                    cy_ = hy + r * 2.55
                    p.stroke([(hx - r * .75 * k, cy_), (hx + r * .75 * k, cy_)], r * .09, r * .09, "#3a3c42", clip=bm, taper=(0, 0))
                    form(p, poly([(fx - r * .12, cy_ - r * .1), (fx + r * .12, cy_ - r * .1), (fx + r * .12, cy_ + r * .1), (fx - r * .12, cy_ + r * .1)]),
                         "#1e1e22", light=L, shade="#000000", core=.1, ink=3, R=r * .03)
        elif top == "coat":
            inner = look.get("inner", "#3a3a44")
            p.flat(spline([(fx - r * .42 * k, hy + r * .8), (fx + r * .42 * k, hy + r * .8), (fx + r * .05, hy + r * 2.6), (fx - r * .05, hy + r * 2.6)], t=.4), inner, clip=bm)
            p.multiply(ellipse(fx, hy + r * .95, r * .45 * k, r * .22), (.6, .56, .62), alpha=.7, blur=r * .06, clip=bm)
            if inner in ("#d8d0c0", "#e8e0d0"):   # shirt + tie
                tie = spline([(fx - r * .07, hy + r * 1.0), (fx + r * .07, hy + r * 1.0), (fx + r * .12, hy + r * 2.3), (fx, hy + r * 2.5), (fx - r * .12, hy + r * 2.3)], t=.4)
                form(p, tie, "#7a2a3a", light=L, shade="#3a0a14", core=.1, ink=ink * .4, R=r * .04, clip=bm)
            for sg in (-1, 1):   # lapels
                lap = poly([(fx + sg * r * .5 * k, hy + r * .72), (fx + sg * r * .95 * k, hy + r * 1.25), (fx + sg * r * .38 * k, hy + r * 1.55), (fx + sg * r * .06, hy + r * 2.65), (fx + sg * r * .2 * k, hy + r * .9)])
                form(p, lap, mix(col, "#ffffff", .06), light=L, shade=sh, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .55, R=r * .1, clip=bm)
            for j in range(3):
                bx_, by_ = fx + side * r * .32, hy + r * (2.9 + j * .85)
                form(p, ellipse(bx_, by_, r * .08, r * .08), "#2a2224", light=L, shade="#000000", core=.1, spec=(.4, 8), ink=2, R=r * .04, clip=bm)
            p.stroke([(fx + side * r * .2, hy + r * 2.6), (fx + side * r * .24, hy + r * bottom)], ink * .45, ink * .45, INK_W, clip=bm, taper=(0, 0))
            for sg in (-1, 1):
                pk = (hx + sg * r * .9 * k - s * r * .2, hy + r * 4.6)
                p.stroke([(pk[0] - r * .35, pk[1]), (pk[0] + r * .35, pk[1] + r * .04)], r * .06, r * .06, sh, alpha=.8, clip=bm, taper=(0, 0))
            folds(p, bm, [[(hx - r * .9, hy + r * 2.4), (hx - r * .55, hy + r * 3.2)], [(hx + r * .8, hy + r * 3.0), (hx + r * .6, hy + r * 3.9)],
                          [(hx - r * .4, hy + r * 4.8), (hx - r * .55, hy + r * 5.8)]], w=r * .2, dark="#0a0a10", lit="#e8e8f0", a=.35, blur=r * .06, light2=(-L[0], -L[1]))
        elif top == "hoodie":
            if look.get("hood", True):
                pass
            nl = (fx - r * .6 * k, hy + r * .82); nr = (fx + r * .6 * k, hy + r * .82); cross = (fx, hy + r * 1.28)
            for e in ((nl, cross), (nr, cross)):
                form(p, band_path([e[0], ((e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2 + r * .05), e[1]], r * .22), mix(col, "#ffffff", .05),
                     light=L, shade=sh, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .1, clip=bm)
            for sg in (-1, 1):
                ex_ = fx + sg * r * .2 * k; ey = hy + r * 1.12
                pts = [(ex_, ey), (ex_ + sg * r * .02, ey + r * .55), (ex_ + sg * r * .05, ey + r * 1.05)]
                p.stroke(pts, r * .07, r * .06, INK_W, taper=(0, 0)); p.stroke(pts, r * .05, r * .045, "#d8d4cc", taper=(0, 0))
            py0 = hy + r * 3.3; pw = r * 1.0 * max(.4, cb)
            pk = spline([(fx - pw, py0), (fx + pw, py0), (fx + pw * 1.1, py0 + r * .95), (fx - pw * 1.1, py0 + r * .95)], t=.25)
            form(p, pk, mix(col, "#000000", .04), light=L, shade=sh, core=.08, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .5, R=r * .3, clip=bm)
            folds(p, bm, [[(hx - r * .9, hy + r * 1.9), (hx - r * .5, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .5, hy + r * 2.7)]],
                  w=r * .2, dark="#000000", lit="#ffffff", a=.3, blur=r * .06, light2=(-L[0], -L[1]))
        elif top in ("jacket", "shirt", "cardigan"):
            inner = look.get("inner", "#e8e0d0")
            if top == "shirt":
                for sg in (-1, 1):
                    col_ = poly([(fx, hy + r * 1.0), (fx + sg * r * .55 * k, hy + r * .72), (fx + sg * r * .5 * k, hy + r * 1.2)])
                    form(p, col_, mix(col, "#ffffff", .12), light=L, shade=sh, core=.1, ink=ink * .5, R=r * .06, clip=bm)
                p.stroke([(fx, hy + r * 1.0), (fx + side * 2, hy + r * bottom)], ink * .4, ink * .4, sh, clip=bm, taper=(0, 0))
                for j in range(4):
                    form(p, ellipse(fx + r * .06, hy + r * (1.5 + j * .9), r * .045, r * .045), "#f4f0e8", light=L, shade="#9a9488", core=.1, ink=2, R=r * .03, clip=bm)
                pkx = fx - side * r * .55 * k
                p.flat(poly([(pkx - r * .3, hy + r * 1.8), (pkx + r * .3, hy + r * 1.8), (pkx + r * .28, hy + r * 2.4), (pkx - r * .28, hy + r * 2.4)]), mix(col, "#000000", .05), clip=bm)
                p.ink(poly([(pkx - r * .3, hy + r * 1.8), (pkx + r * .3, hy + r * 1.8), (pkx + r * .28, hy + r * 2.4), (pkx - r * .28, hy + r * 2.4)]), ink * .35, sh)
            else:
                p.flat(spline([(fx - r * .32 * k, hy + r * .82), (fx + r * .32 * k, hy + r * .82), (fx + r * .1, hy + r * 1.9), (fx - r * .1, hy + r * 1.9)], t=.5), inner, clip=bm)
                p.multiply(ellipse(fx, hy + r * .95, r * .4 * k, r * .2), (.7, .66, .72), alpha=.7, blur=r * .06, clip=bm)
                for sg in (-1, 1):
                    pts = [(fx + sg * r * .32 * k, hy + r * .84), (fx + sg * r * .1, hy + r * 1.5), (fx + sg * r * .03, hy + r * 2.0), (fx + sg * r * .03, hy + r * bottom)]
                    p.stroke(pts, ink * .45, ink * .45, INK_W, clip=bm, taper=(0, 0))
                cpts = [(fx - r * .75 * k, hy + r * .72), (fx - r * .2, hy + r * 1.0)]
                for sg in (-1, 1):
                    cp = [(fx + sg * r * .78 * k, hy + r * .7), (fx + sg * r * .5 * k, hy + r * .98), (fx + sg * r * .22, hy + r * 1.08)]
                    form(p, band_path(cp, r * .2, r * .17), mix(col, "#ffffff", .08), light=L, shade=sh, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .5, R=r * .06)
                if top == "cardigan":
                    for j in range(4):
                        form(p, ellipse(fx + side * r * .08, hy + r * (2.1 + j * .8), r * .055, r * .055), "#e8dcc0", light=L, shade="#8a7a60", core=.1, ink=2, R=r * .03, clip=bm)
                for sg in (-1, 1):
                    pkx = hx + sg * r * .8 * k - s * r * .2
                    p.stroke([(pkx - r * .05, hy + r * 3.6), (pkx + sg * r * .12, hy + r * 4.4)], r * .05, r * .05, sh, alpha=.8, clip=bm, taper=(0, 0))
            folds(p, bm, [[(hx - r * .9, hy + r * 2.0), (hx - r * .5, hy + r * 2.6)], [(hx + r * .85, hy + r * 2.3), (hx + r * .5, hy + r * 2.9)]],
                  w=r * .2, dark="#000000", lit="#ffffff", a=.28, blur=r * .06, light2=(-L[0], -L[1]))
        if look.get("scarf"):
            sc = look["scarf"]
            pts = [(fx - r * .8 * k, hy + r * .7), (fx, hy + r * 1.05), (fx + r * .8 * k, hy + r * .7)]
            form(p, band_path(pts, r * .36), sc, light=L, shade=mix(sc, "#000000", .55), core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .12)
            tail = band_path([(fx + r * .25, hy + r * 1.0), (fx + r * .32, hy + r * 2.2)], r * .28, r * .26)
            form(p, tail, sc, light=L, shade=mix(sc, "#000000", .55), core=.1, ink=ink * .55, R=r * .1, clip=bm)
        if look.get("lanyard"):
            pts = [(fx - r * .5 * k, hy + r * .86), (fx, hy + r * 2.1), (fx + r * .5 * k, hy + r * .86)]
            p.stroke(pts, r * .07, r * .07, "#3a6ab0", clip=bm, taper=(0, 0)); p.stroke(pts, r * .09, r * .09, INK_W, alpha=.4, clip=bm, taper=(0, 0))
            card = poly([(fx - r * .26, hy + r * 2.08), (fx + r * .26, hy + r * 2.08), (fx + r * .26, hy + r * 2.75), (fx - r * .26, hy + r * 2.75)])
            form(p, card, "#f4f2ec", light=L, shade="#9a9890", core=.1, ink=3, R=r * .05)
            p.flat(poly([(fx - r * .2, hy + r * 2.15), (fx + r * .2, hy + r * 2.15), (fx + r * .2, hy + r * 2.32), (fx - r * .2, hy + r * 2.32)]), "#3a6ab0")
            p.flat(ellipse(fx - r * .1, hy + r * 2.52, r * .08, r * .1), "#c8b8a8")
        if look.get("tote"):
            ts = hx + side * r * .7 * k
            pts = [(ts, hy + r * .78), (ts + side * r * .06, hy + r * 2.5), (ts + side * r * .1, hy + r * bottom)]
            m = form(p, band_path(pts, r * .2), TOTE, light=L, shade="#8a7650", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .55, R=r * .06, clip=bm)
            p.stroke([(x - r * .06, y) for x, y in pts], 2, 2, "#8a7650", alpha=.6, clip=m.full(), taper=(0, 0))
    else:
        # rear: collar from behind, centre seam, strap across the back
        bx = hx - s * r * .1
        if top == "bomber":
            back = [(bx - r * .8 * k, hy + r * .76), (bx, hy + r * .92), (bx + r * .8 * k, hy + r * .76)]
            form(p, band_path(back, r * .24), RUST, light=L, shade=RUST_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .08)
            if look.get("strap"):
                a0 = (hx - side * r * .78 * k, hy + r * .95); a1 = (hx + side * r * .95 * k, hy + r * 3.9)
                form(p, band_path([a0, a1], r * .21), STRAP, light=L, shade=STRAP_SH, core=.1, ink=ink * .55, R=r * .06, clip=bm)
        elif top == "puffer":
            for j in range(7):
                yy = hy + r * (1.55 + j * .72)
                pts = [(hx - r * 2.0, yy + r * .1), (bx, yy - r * .05), (hx + r * 2.0, yy + r * .1)]
                p.stroke(pts, r * .04, r * .04, sh, alpha=.75, clip=bm, taper=(0, 0))
                p.stroke([(x, y - r * .36) for x, y in pts], r * .16, r * .16, "#fff0c0", alpha=.2, clip=bm, blur=r * .06, taper=(0, 0))
        else:
            back = [(bx - r * .8 * k, hy + r * .78), (bx, hy + r * .95), (bx + r * .8 * k, hy + r * .78)]
            form(p, band_path(back, r * .22), mix(col, "#ffffff", .06), light=L, shade=sh, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .55, R=r * .08)
            p.stroke([(bx, hy + r * 1.2), (bx + side * 4, hy + r * bottom)], r * .04, r * .04, sh, alpha=.6, clip=bm, taper=(0, 0))
        if look.get("tote"):
            ts = hx + side * r * .7 * k
            form(p, band_path([(ts, hy + r * .78), (ts + side * r * .1, hy + r * bottom)], r * .2), TOTE, light=L, shade="#8a7650", core=.1, ink=ink * .55, R=r * .06, clip=bm)
        folds(p, bm, [[(hx - r * .8, hy + r * 2.0), (hx - r * .4, hy + r * 2.8)], [(hx + r * .7, hy + r * 2.4), (hx + r * .4, hy + r * 3.3)]],
              w=r * .2, dark="#000000", lit="#ffffff", a=.3, blur=r * .06, light2=(-L[0], -L[1]))
    # the side seam on a turned body, soft mottle
    if abs(s) > .3:
        p.stroke([(hx - s * r * 1.05, hy + r * 1.3), (hx - s * r * 1.15, hy + r * bottom)], 3, 3, sh, alpha=.45, clip=bm, taper=(0, 0))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), mix(col, "#000000", .3), n=8, r=(r * .3, r * .8), a=.15, seed=int(abs(yaw)) + 7)

def backpack(p, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, front=True):
    """the follower's huge grey backpack: behind the shoulders (a hump above them in every view), or seen from behind"""
    a = math.radians(yaw); s, cb = math.sin(a), math.cos(a)
    cx = hx - s * r * 1.25; top = hy + r * .02
    wd = r * (1.35 * abs(cb) + .72 * abs(s)); ht = r * 3.1
    shp = spline([(cx - wd, top + r * .35), (cx - wd * .8, top), (cx + wd * .8, top), (cx + wd, top + r * .35), (cx + wd * 1.02, top + ht),
                  (cx - wd * 1.02, top + ht)], t=.5)
    m = form(p, shp, PACK, light=L, shade=PACK_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=r * .5)
    mm = m.full()
    # the top handle loop and the zip arc
    p.stroke([(cx - r * .25, top + r * .02), (cx, top - r * .28), (cx + r * .25, top + r * .02)], r * .1, r * .1, "#3a3c42", taper=(0, 0))
    p.stroke([(cx - wd * .85, top + r * .5), (cx, top + r * .22), (cx + wd * .85, top + r * .5)], ink * .4, ink * .4, PACK_SH, alpha=.9, clip=mm, taper=(0, 0))
    if not front or cb < -.25 or abs(s) > .8:   # the pack's own face: front pocket, zips, side bottle pocket
        pk = spline([(cx - wd * .62, top + r * 1.5), (cx + wd * .62, top + r * 1.5), (cx + wd * .7, top + r * 2.8), (cx - wd * .7, top + r * 2.8)], t=.3)
        m2 = form(p, pk, mix(PACK, "#000000", .06), light=L, shade=PACK_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .6, R=r * .25, clip=mm)
        p.stroke([(cx - wd * .55, top + r * 1.68), (cx + wd * .55, top + r * 1.68)], ink * .35, ink * .35, PACK_SH, clip=mm, taper=(0, 0))
        form(p, poly([(cx + wd * .4, top + r * 1.62), (cx + wd * .5, top + r * 1.62), (cx + wd * .5, top + r * 1.9), (cx + wd * .4, top + r * 1.9)]),
             "#2a2c30", light=L, shade="#000000", core=.1, ink=2, R=r * .03)
        form(p, spline([(cx - r * .3, top + r * 1.0), (cx + r * .3, top + r * 1.0), (cx + r * .3, top + r * 1.25), (cx - r * .3, top + r * 1.25)], t=.3),
             "#e2a52e", light=L, shade="#8a5a12", core=.1, ink=3, R=r * .05, clip=mm)
    return m

def _sdf_of(mask, x0, y0, x1, y1):
    """signed distance (- inside) of a full-frame mask in a box that may reach outside the frame"""
    m = D.Mask(np.zeros((y1 - y0, x1 - x0), np.float32), x0, y0); b = (m.crop_of(mask) > .5).astype(np.uint8)
    if not b.any(): return np.full(b.shape, 1e4, np.float32)
    o, i = cv2.distanceTransform(1 - b, cv2.DIST_L2, cv2.DIST_MASK_PRECISE), cv2.distanceTransform(b, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
    return cv2.GaussianBlur(np.maximum(0, o - .5) - np.maximum(0, i - .5), (0, 0), 1.6).astype(np.float32)

def body_mask(look, hx, hy, r, yaw, bottom=8.0, lean=0.0, w=None):
    """the torso mask person() would draw (for sleeve(torso=) when the arm is drawn on a plane of its own)"""
    look = LOOKS[look] if isinstance(look, str) else look; puff = .8 if look.get("top") == "puffer" else 0.0
    ww = (w if w is not None else look.get("w", 1.16)) * (1.08 if puff else 1.0)
    return rast(torso_shape(hx, hy, r, yaw, min(bottom, HEM.get(look.get("top"), 4.6)), ww, lean, puff, square=True)[0]).full()

def seat_root(pt, torso, depth):
    """slide a shoulder point into the torso until it is `depth` px from the torso's edge (at most 1.8 depth away)"""
    pt = np.array(pt, float)
    if torso is None: return pt
    R_ = int(depth * 1.8) + 2; x0, y0 = int(pt[0]) - R_ - 4, int(pt[1]) - R_ - 4; n = 2 * R_ + 9
    s_ = _sdf_of(torso, x0 - 60, y0 - 60, x0 + n + 60, y0 + n + 60)[60:-60, 60:-60]
    yy, xx = np.mgrid[0:n, 0:n]; dd = np.hypot(xx + x0 - pt[0], yy + y0 - pt[1])
    if s_[R_ + 4, R_ + 4] <= -depth: return pt
    cost = dd + 4 * np.maximum(0, s_ + depth) + 1e6 * (dd > R_); j = np.unravel_index(np.argmin(cost), cost.shape)
    return np.array([j[1] + x0, j[0] + y0], float)

def sleeve_tube(p, pts, w, look, L, rd, ink, rim, torso=None, patch=False):
    """the sleeve itself: ONE form, round at the shoulder, cut square at the wrist. pts: the centre line, shoulder first.
    torso: the jacket's mask. Near the shoulder the sleeve and the jacket then share one outline with a soft fillet, the
    sleeve's fill melts into the jacket and its two edge lines only start ~1 w down the arm, so no line crosses the join.
    patch=True paints only that join (for an arm drawn BEHIND the torso: call it again after the torso). Returns the full mask."""
    puff = look.get("top") == "puffer"; col, shc = look["col"], look["sh"]
    c_ = np.array(pts, np.float64); e_ = np.hypot(*(c_ - c_[-1]).T) > w * .28; e_[:6] = True; c_ = c_[e_]; c_ = c_ if puff else np.vstack([c_[:-1:2], c_[-1:]])      # the tube stops inside the cuff
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(c_, axis=0).T))]; T = float(d[-1]); n = len(c_)
    rr = w * (1.05 - .175 * d / T)
    q = w * 1.35
    if puff: rr = rr * (.95 + .13 * np.sqrt(np.abs(np.sin(math.pi * (T - d) / q))) * np.clip(d / (w * 1.2), 0, 1))
    lw = ink * p.ink_k; pad = int(w * 1.6 + lw + 8)
    x0, y0 = int(c_[:, 0].min()) - pad, int(c_[:, 1].min()) - pad; x1, y1 = int(c_[:, 0].max()) + pad, int(c_[:, 1].max()) + pad
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); sdf = np.full(xx.shape, 1e6, np.float32); idx = np.zeros(xx.shape, np.int32)
    for i in range(n):
        e = np.hypot(xx - float(c_[i, 0]), yy - float(c_[i, 1])) - float(rr[i]); b = e < sdf; sdf[b] = e[b]; idx[b] = i
    t1 = c_[-1] - c_[-3]; t1 = t1 / np.linalg.norm(t1)
    cut = (xx - c_[-1, 0]) * t1[0] + (yy - c_[-1, 1]) * t1[1]
    sdf = np.where(idx >= n - 2, np.maximum(sdf, cut), sdf).astype(np.float32)
    arm_ = sdf
    if torso is not None:
        near = np.hypot(xx - c_[0, 0], yy - c_[0, 1]); tg = np.gradient(c_, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]
        along = (d[idx] + np.clip((xx - c_[idx, 0]) * tg[idx, 0] + (yy - c_[idx, 1]) * tg[idx, 1], -w * .2, w * .2)).astype(np.float32)
        st_ = _sdf_of(torso, x0, y0, x1, y1)
        k = w * .55 * (1 - D.smoothstep(w * 1.3, w * 2.1, near)) + 1e-3                   # the fillet where shoulder and jacket meet
        h_ = np.clip(.5 + .5 * (st_ - arm_) / k, 0, 1); uni = st_ * (1 - h_) + arm_ * h_ - k * h_ * (1 - h_)
        fil = (np.minimum(st_, arm_) - uni > .4) & (st_ > -lw * 1.5)                        # only the fillet itself, never the jacket's own edge beside it
        sdf = np.where(fil, np.minimum(uni, arm_), arm_).astype(np.float32)
    m = Mask(np.clip(.5 - sdf, 0, 1).astype(np.float32), x0, y0)
    tmp = Plane(); tmp.ink_k = p.ink_k
    form_m(tmp, m, col, light=L, shade=shc, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=0, R=w * 1.15,
           rim_k=1.0 if torso is None else D.smoothstep(w * 1.3, w * 2.3, near)[..., None])
    mf = m.full()
    if puff:
        j = 1
        while j * q < T - w * .9:
            i = int(np.searchsorted(d, T - j * q)); i = min(max(i, 2), n - 3); v = c_[i + 2] - c_[i - 2]; v = v / np.linalg.norm(v); x, y = c_[i]; e = rr[i] * 1.08
            tmp.stroke([(x + v[1] * e * u + v[0] * w * .16 * (1 - u * u), y - v[0] * e * u + v[1] * w * .16 * (1 - u * u)) for u in (-1, -.5, 0, .5, 1)], w * .12, w * .12, shc, alpha=.75, clip=mf, taper=(0, 0)); j += 1
    line = np.clip(lw / 2 + .5 - np.abs(sdf), 0, 1)
    if torso is not None:
        t0 = c_[min(6, n - 1)] - c_[0]; t0 = t0 / np.linalg.norm(t0)
        i2 = min(n - 1, int(np.searchsorted(d, w * 1.7))); gx, gy = int(round(c_[i2, 0])) - x0, int(round(c_[i2, 1])) - y0
        over_ = st_[gy, gx] < -w * .95                  # the arm goes across the chest: it covers straps and lapels at once; any other arm leaves them on top
        f0, f1, l0, l1 = (.12, .42, .25, .6) if over_ else (1.2, 1.7, 1.2, 1.8)
        ax = (xx - c_[0, 0]) * t0[0] + (yy - c_[0, 1]) * t0[1]
        deep = D.smoothstep(lw * .5 + 12, lw * .5 + 12 + w * .3, -st_)                              # well inside the jacket, clear of its own outline
        fill = 1 - deep * (1 - D.smoothstep(w * f0, w * f1, along + np.minimum(0, ax)))      # straps, collars and lanyards at the shoulder stay on top
        ua = np.clip(lw / 2 + .5 - np.abs(np.where(near < w * 2.1, uni, arm_)), 0, 1)
        line = np.maximum(np.where(st_ > 0, line, 0.0 if patch else np.clip(lw / 2 * D.smoothstep(w * l0, w * (l1 + .5), along) + .5 - np.abs(sdf), 0, 1) * (along > w * l0)), ua * ((arm_ < lw * .5) | fil))
        if patch:
            g = 1 - D.smoothstep(w * .95, w * 1.5, near); fill = fill * g; line = line * D.smoothstep(0, .35, g)
        f = np.zeros((H, W), np.float32); m.paste(f, np.asarray(fill, np.float32), op="set"); tmp.rgb *= f[..., None]; tmp.a *= f
    bx = (slice(max(0, y0), max(0, min(H, y1))), slice(max(0, x0), max(0, min(W, x1))))
    ta = tmp.a[bx]; p.rgb[bx] = tmp.rgb[bx] + p.rgb[bx] * (1 - ta[..., None]); p.a[bx] = ta + p.a[bx] * (1 - ta)
    p.over_box(m, np.broadcast_to(np.array(D.C(D.INK), np.float32), line.shape + (3,)), np.asarray(line, np.float32))
    return mf

def sleeve_line(sh_pt, hand, hr, bend, w, torso):
    """the sleeve's centre line: elbow, hand and length exactly as before; only its root is seated inside the jacket"""
    sh_pt, hand = np.array(sh_pt, float), np.array(hand, float)
    d = hand - sh_pt; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh_pt + d * .5 + nrm * Ln * bend; root = seat_root(sh_pt, torso, w * .72)
    sp = D.sample_spline([tuple(root), tuple(el), tuple(hand)], 90)
    kk = max(3, int(len(sp) * .84))
    while kk < len(sp) - 1 and math.hypot(sp[kk - 1][0] - hand[0], sp[kk - 1][1] - hand[1]) > hr * .62: kk += 1
    return sp, kk, el

def sleeve(p, sh_pt, hand, look, L, rd, hr, ink=13, w=None, bend=.18, rim=RIM, hold_under=None, hold_over=None, show_hand=True, torso=None, behind=False):
    """one sleeve tube in the look's colour + its cuff + the round ball hand (no digits). hold_under draws a prop BEFORE the
    ball (the ball wraps it: a cup, a phone); hold_over after the ball. torso: the jacket's mask (person()["bm"] or body_mask())
    so the shoulder joins the jacket without a line; person() passes it itself. behind: the arm is drawn before its torso."""
    look = LOOKS[look] if isinstance(look, str) else look
    col, shc = look["col"], look["sh"]
    puff = look.get("top") == "puffer"; w = w or hr * (1.42 if puff else 1.2)
    # the cuff ends .62 of the ball's radius from the ball's centre: the ball ALWAYS overlaps it
    sp, kk, el = sleeve_line(sh_pt, hand, hr, bend, w, torso)
    mm = sleeve_tube(p, [(x, y) for x, y, _, _ in sp[:kk]], w, look, L, rd, ink, rim, torso=None if behind else torso)
    if look.get("top") == "bomber" and bend:     # the bomber's sleeve pocket
        x, y, tx, ty = sp[int(len(sp) * .28)]; nx, ny = -ty, tx
        pk = poly([(x - nx * w * .5 - tx * w * .4, y - ny * w * .5 - ty * w * .4), (x + nx * w * .5 - tx * w * .4, y + ny * w * .5 - ty * w * .4),
                   (x + nx * w * .5 + tx * w * .45, y + ny * w * .5 + ty * w * .45), (x - nx * w * .5 + tx * w * .45, y - ny * w * .5 + ty * w * .45)])
        form(p, pk, mix(col, "#ffffff", .05), light=L, shade=shc, core=.1, ink=ink * .4, R=w * .2, clip=mm)
    x, y, tx, ty = sp[kk - 1]; nx, ny = -ty, tx
    cuff = look.get("cuff", col)
    cbp = D.taper_poly([(x - tx * w * .6, y - ty * w * .6), (x, y)], w * 1.8, w * 1.72, taper=(0, 0))
    cm = form(p, cbp, cuff, light=L, shade=look.get("cuff_sh", shc), core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .4)
    cmm = cm.full()
    for j in range(-3, 4):
        q = (x - tx * w * .3 + nx * w * .24 * j, y - ty * w * .3 + ny * w * .24 * j)
        p.stroke([(q[0] - tx * w * .24, q[1] - ty * w * .24), (q[0] + tx * w * .24, q[1] + ty * w * .24)], 2.2, 2.2, look.get("cuff_sh", shc), alpha=.6, clip=cmm, taper=(0, 0))
    if hold_under: hold_under(p, tuple(hand))
    if show_hand:
        form(p, ellipse(hand[0], hand[1], hr, hr * .97), SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
             rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold_over: hold_over(p, tuple(hand))
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .95 * sg, y2 + ny2 * w * .95 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .55 - tx2 * w * .3, by - ny2 * sg * w * .55 - ty2 * w * .3)], ink * .5, 1, INK_W, alpha=.85, clip=mm, taper=(0, .6))
    return tuple(el)

def person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, bottom=6.5, arms=(), lean=0.0, head=True,
           head_dx=0.0, head_dy=0.0, head_yaw=None, head_pitch=None, w=None, stride=None, foot_y=None):
    """ANY cast member chest-up (to `bottom` head radii below the head centre) at body yaw / head pitch.
    look: LOOKS[...] / tourist(i) / commuter(i). arms: dict(sh='near'|'far'|'left'|'right'|(x,y), hand=(x,y), bend, hr,
    front (False: drawn before the torso), before_head (False: after the head), hold_under / hold_over).
    below the jacket hem the figure has two separate trouser legs down to `bottom`, or to foot_y (screen y of the soles) with the
    look's shoes; stride = walk phase in cycles (continuous float; None = standing). look['hem'] (a number) moves the hem.
    yaw + turns the face to screen RIGHT; 180 = from behind. Returns anchors (near, far, left, right, bm, crown, chin)."""
    look = LOOKS[look] if isinstance(look, str) else look
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    w = w if w is not None else look.get("w", 1.16)
    puff = .8 if look.get("top") == "puffer" else 0.0
    shy = hy + r * 1.35
    ww = w * (1.08 if puff else 1.0)
    anchors = dict(near=(hx + math.copysign(r * 1.05 * ww, s if abs(s) > .02 else 1) * max(.35, abs(cb)) + s * r * .1, shy),
                   far=(hx - math.copysign(r * 1.05 * ww, s if abs(s) > .02 else 1) * max(.35, abs(cb)) - s * r * .35, shy),
                   left=(hx - r * 1.12 * ww * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * ww * max(.4, abs(cb)) - s * r * .2, shy))
    def do_arm(ar):
        sp_ = ar.get("sh", "near"); sp_ = anchors[sp_] if isinstance(sp_, str) else sp_
        sleeve(p, sp_, ar["hand"], look, L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim,
               hold_under=ar.get("hold_under"), hold_over=ar.get("hold_over"), show_hand=ar.get("show_hand", True), torso=tmask, behind=not ar.get("front", True))
    def join_arm(ar):          # an arm behind the body: the shoulder is painted into the jacket once the jacket is there
        sp_ = ar.get("sh", "near"); sp_ = anchors[sp_] if isinstance(sp_, str) else sp_
        hr_ = ar.get("hr", r * .3); w_ = ar.get("w") or hr_ * (1.42 if puff else 1.2)
        sp, kk, _ = sleeve_line(sp_, ar["hand"], hr_, ar.get("bend", .18), w_, tmask)
        sleeve_tube(p, [(x, y) for x, y, _, _ in sp[:kk]], w_, look, L, rd, ink, rim, torso=tmask, patch=True)
    hm = look.get("hem", True)
    hem = (HEM.get(look.get("top"), 4.6) if hm is True else float(hm)) if hm else None
    if hem is not None and foot_y is None and hem > bottom - .4: hem = None
    shp, info = torso_shape(hx, hy, r, yaw, bottom if hem is None else hem, ww, lean, puff,
                            tuck=.08 if hem is not None and look.get("top") in ("bomber", "puffer", "hoodie") else 0.0, square=True)
    tmask = rast(shp).full()
    if look.get("backpack") and cb > -.25: backpack(p, hx, hy, r, yaw, L, rd, ink, rim, front=True)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if hem is not None:
        trousers(p, look, hx, hy, r, yaw, L, rd, ink, rim, hy + r * hem, foot_y if foot_y is not None else hy + r * bottom + 40, ww, stride=stride,
                 foot=foot_y is not None, lean=lean)
    tm = form(p, shp, look["col"], light=L, shade=look["sh"], core=.1, grad=.8, bounce="#6a6a7a", bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
              ink=ink, ao=.5, ao_r=24, R=r * (1.9 if puff else 1.6))
    bm = tm.full()
    garment(p, bm, look, hx, hy, r, yaw, L, rd, ink, rim, bottom if hem is None else hem)
    if hem is not None: hem_band(p, bm, look, hx, hy, r, L, ink, hem)
    if look.get("backpack") and cb <= -.25: backpack(p, hx, hy, r, yaw, L, rd, ink, rim, front=False)
    p.multiply(ellipse(hx + s * r * .1, hy + r * .95, r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    for ar in arms:
        if not ar.get("front", True): join_arm(ar)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        out.update(head_full(p, look, hx + head_dx, hy + head_dy, r, yaw if head_yaw is None else head_yaw,
                             pitch if head_pitch is None else head_pitch, spec, L, rd, ink=ink, rim=rim))
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out

# ---------------------------------------------------------------------------------------------------- props
def cup(p, x, y, s, L, rd, ink=8, rim=RIM, tilt=0.0, steam=False):
    """the plain lidded coffee cup (no logo): cream paper, kraft sleeve, white domed lid with a sip slot. (x, y) = where the
    ball hand grips it (the cup's middle); s = its height in px. Draw it BEFORE the ball hand (hold_under)."""
    c, sn = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def R(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    body = poly([R(-s * .3, -s * .46), R(s * .3, -s * .46), R(s * .23, s * .5), R(-s * .23, s * .5)])
    form(p, body, CUP, light=L, shade=CUP_SH, core=.05, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s * .25)
    bm = rast(body).full()
    slv = poly([R(-s * .29, -s * .2), R(s * .29, -s * .2), R(s * .26, s * .18), R(-s * .26, s * .18)])
    form(p, slv, KRAFT, light=L, shade="#6a4a2a", core=.05, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=s * .2, clip=bm)
    lid = spline([R(-s * .35, -s * .44), R(-s * .32, -s * .56), R(-s * .2, -s * .62), R(s * .2, -s * .62), R(s * .32, -s * .56), R(s * .35, -s * .44)], t=.4)
    form(p, lid, "#fbfaf6", light=L, shade="#a8a49c", core=.1, spec=(.5, 10), rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=s * .08)
    p.flat(ellipse(*R(s * .12, -s * .58), s * .07, s * .022), "#3a3034")
    p.stroke([R(-s * .3, -s * .3), R(-s * .22, s * .4)], s * .04, s * .03, "#ffffff", alpha=.55, clip=bm, taper=(.2, .2))
    return R(0, -s * .62)

def phone(p, x, y, s, L, rd, ang=0.0, glow=True, ink=5):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    body = spline([R(-s * .26, -s * .5), R(s * .26, -s * .5), R(s * .26, s * .5), R(-s * .26, s * .5)], t=.15)
    form(p, body, "#2a2c34", light=L, shade="#0a0a10", core=.1, spec=(.5, 10), ink=ink, R=s * .05)
    scr = spline([R(-s * .21, -s * .44), R(s * .21, -s * .44), R(s * .21, s * .44), R(-s * .21, s * .44)], t=.1)
    if glow:
        p.grad(scr, [(0, "#bfe8ff"), (1, "#6aa8e8")], R(0, -s * .44), R(0, s * .44))
        for j in range(3): p.flat(poly([R(-s * .15, -s * (.3 - j * .14)), R(s * .12, -s * (.3 - j * .14)), R(s * .12, -s * (.25 - j * .14)), R(-s * .15, -s * (.25 - j * .14))]), "#f4fbff", alpha=.8)
    else:
        p.flat(scr, "#1a2a3a")

def flag(p, x, y, s, L, rd, ink=6, col="#f0806a"):
    """the guide's plain coral triangle flag on a stick; (x, y) = the hand; the stick rises s px"""
    top = (x + s * .02, y - s)
    p.stroke([(x, y + s * .05), top], s * .028, s * .028, "#5a4a3a", taper=(0, 0)); p.ink(D.taper_poly([(x, y + s * .05), top], s * .028, s * .028, taper=(0, 0)), 3, INK_W)
    tri = spline([top, (top[0] + s * .55, top[1] + s * .12), (top[0], top[1] + s * .3)], t=.15)
    form(p, tri, col, light=L, shade=mix(col, "#3a0a08", .5), core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=s * .08)
    form(p, ellipse(top[0], top[1] - s * .02, s * .03, s * .03), "#e8c060", light=L, shade="#8a6a20", core=.1, ink=2, R=s * .02)

def suitcase(p, x, y, s, L, rd, ink=8, col="#4a6a8a"):
    """a wheeled cabin case: (x, y) = the handle top, s = its body height"""
    body = spline([(x - s * .32, y + s * .3), (x + s * .32, y + s * .3), (x + s * .32, y + s * 1.3), (x - s * .32, y + s * 1.3)], t=.15)
    m = form(p, body, col, light=L, shade=mix(col, "#000000", .6), core=.1, grad=.8, rim=RIM, rim_dir=rd, rim_px=5, ink=ink, R=s * .2)
    for k in (-.15, 0, .15): p.stroke([(x + s * k, y + s * .34), (x + s * k, y + s * 1.26)], 3, 3, mix(col, "#000000", .4), alpha=.6, clip=m.full(), taper=(0, 0))
    for sg in (-1, 1): p.stroke([(x + sg * s * .1, y + s * .3), (x + sg * s * .1, y)], s * .03, s * .03, "#9aa0a8", taper=(0, 0))
    p.stroke([(x - s * .12, y), (x + s * .12, y)], s * .05, s * .05, "#2a2c30", taper=(0, 0))
    for sg in (-1, 1): form(p, ellipse(x + sg * s * .24, y + s * 1.34, s * .06, s * .06), "#1a1a1e", light=L, shade="#000000", core=.1, ink=2, R=s * .03)

# ---------------------------------------------------------------------------------------------------- the pigeon (a real feral pigeon)
PIG, PIG_SH, PIG_DK, PIG_NECK_G, PIG_NECK_V = "#9aa4b4", "#4e5668", "#3a4050", "#5aa88a", "#9a6aa8"

def pigeon(p, x, y, s, L, rd, facing=1, step=0, bob=0.0, look_down=0.0, ink=8, rim=RIM, eye_look=0.0):
    """a feral pigeon in profile (facing +1 = screen right). (x, y) = the feet on the ground; s = body length in px.
    step: 0/1/2/3 waddle phase (feet), bob: -1..1 head forward/back (the nod), look_down: 0..1 head tipped down."""
    f = facing
    def P(u, v): return (x + f * u * s, y - v * s)
    # tail (dark band at the tip) behind the body
    tail = poly([P(-.32, .34), P(-.78, .2), P(-.8, .27), P(-.3, .46)])
    form(p, tail, PIG_SH, light=L, shade=PIG_DK, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s * .06)
    p.flat(poly([P(-.68, .215), P(-.79, .2), P(-.8, .27), P(-.7, .29)]), "#2a2e38", clip=rast(tail).full())
    # legs: short pink-red, scaly, feet spread
    for k, ph in ((0, step % 2), (1, (step + 1) % 2)):
        lx = .02 + .1 * k + (.06 if ph else -.04)
        top_ = P(lx - .02, .2); ft = P(lx + .02, 0)
        p.stroke([top_, ft], s * .045, s * .04, "#d86a6a", taper=(0, 0)); p.ink(D.taper_poly([top_, ft], s * .045, s * .04, taper=(0, 0)), 2.5, INK_W)
        for dd in (-.07, .0, .08):
            p.stroke([ft, (ft[0] + f * dd * s + f * .03 * s, ft[1] + s * .015)], s * .025, s * .02, "#c85a5a", taper=(0, .4))
    # body: a full breast and back as one egg
    body = spline([P(-.38, .38), P(-.2, .55), P(.1, .58), P(.3, .5), P(.36, .34), P(.22, .2), P(-.05, .17), P(-.3, .25)], t=.9)
    bm = form(p, body, PIG, light=L, shade=PIG_SH, core=.08, grad=.8, bounce="#c8b8c8", bounce_k=.3, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=s * .2)
    bmm = bm.full()
    # wing: folded, paler, with two dark bars and dark primaries
    wing = spline([P(-.3, .46), P(-.05, .52), P(.18, .45), P(.1, .32), P(-.2, .3), P(-.52, .3)], t=.8)
    form(p, wing, mix(PIG, "#ffffff", .12), light=L, shade=PIG_SH, core=.08, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=s * .1)
    wmm = rast(wing).full()
    for u0, u1 in ((.0, -.06), (-.12, -.18)):
        p.stroke([P(u0 + .05, .48), P(u1, .33)], s * .045, s * .035, "#2e3240", alpha=.9, clip=wmm, taper=(.2, .2))
    p.flat(poly([P(-.32, .3), P(-.52, .3), P(-.4, .4)]), "#3a3e4c", clip=wmm)
    # neck: iridescent green / violet, then the small head
    hb = bob * .06; hd = look_down
    neck = spline([P(.12, .5), P(.24, .7 - hd * .08), P(.36 + hb, .72 - hd * .12), P(.38 + hb * .7, .5), P(.3, .36)], t=.8)
    nm = form(p, neck, PIG_NECK_G, light=L, shade="#2a5a4a", core=.08, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .85, R=s * .1)
    p.flat(ellipse(*P(.32 + hb * .5, .6), s * .07, s * .09), PIG_NECK_V, alpha=.6, blur=s * .03, clip=nm.full())
    hx_, hy_ = P(.34 + hb, .8 - hd * .2)
    head = ellipse(hx_, hy_, s * .12, s * .11)
    form(p, head, mix(PIG, "#000000", .05), light=L, shade=PIG_SH, core=.08, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .85, R=s * .08)
    bk = [(hx_ + f * s * .1, hy_ - s * .01 + hd * s * .03), (hx_ + f * s * .22, hy_ + s * .03 + hd * s * .06), (hx_ + f * s * .1, hy_ + s * .04)]
    p.flat(poly(bk), "#3a3034"); p.ink(poly(bk), 2.5, INK_W)
    p.flat(ellipse(hx_ + f * s * .11, hy_ - s * .005, s * .03, s * .018), "#f4f0ea")      # the cere
    ex, ey = hx_ + f * s * .035, hy_ - s * .02
    p.flat(ellipse(ex, ey, s * .038, s * .038), "#f08a2a"); p.flat(ellipse(ex + f * s * .006 * (1 + eye_look), ey, s * .02, s * .02), "#141014")
    p.flat(ellipse(ex - s * .008, ey - s * .01, s * .008, s * .008), "#ffffff"); p.ink(ellipse(ex, ey, s * .038, s * .038), 2, INK_W)
    return dict(head=(hx_, hy_), feet=(x, y))

# ---------------------------------------------------------------------------------------------------- the sets (painted through a Cam)
def _cam_pts(cam, pts):
    return [cam.cam(q) for q in pts]

def clip_near(cp, near=.08):
    """clip a camera-space polygon to z > near (Sutherland-Hodgman)"""
    out = []
    n = len(cp)
    for i in range(n):
        a, b = cp[i], cp[(i + 1) % n]
        ain, bin_ = a[2] > near, b[2] > near
        if ain: out.append(a)
        if ain != bin_:
            t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
    return out

def proj(cam, pts, near=.08):
    cp = clip_near(_cam_pts(cam, pts), near)
    if len(cp) < 2: return None
    return [(float(cam.cx + cam.f * q[0] / q[2]), float(cam.cy - cam.f * q[1] / q[2])) for q in cp]

def _paint(col, a=1.0):
    c = D.C(col) if isinstance(col, str) else col
    return skia.Paint(AntiAlias=True, Color=skia.Color4f(float(c[0]), float(c[1]), float(c[2]), float(a)))

class Painter:
    """a skia canvas painting a 3D layout through a Cam (fast: whole sets in a second or two)"""
    def __init__(self, cam, fill="#000000"):
        self.cam = cam; self.sf = skia.Surface(W, H); self.c = self.sf.getCanvas(); self.c.clear(skia.Color4f(*D.C(fill), 1))
    def quad(self, pts, col, a=1.0, blur=0):
        q = proj(self.cam, pts)
        if not q or len(q) < 3: return None
        path = skia.Path(); path.addPoly([skia.Point(*v) for v in q], True)
        pt = _paint(col, a)
        if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        self.c.drawPath(path, pt); return q
    def line(self, a, b, col, w, al=1.0, blur=0):
        q = proj(self.cam, [a, b])
        if not q or len(q) < 2: return
        pt = _paint(col, al); pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(w); pt.setStrokeCap(skia.Paint.kRound_Cap)
        if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        self.c.drawLine(q[0][0], q[0][1], q[1][0], q[1][1], pt)
    def wline(self, a, b, col, wm, al=1.0):
        """a line whose width is wm metres (perspective)"""
        za, zb = self.cam.depth(a), self.cam.depth(b)
        if max(za, zb) < .1: return
        w = self.cam.f * wm / max(.3, min(za, zb) if min(za, zb) > .1 else max(za, zb))
        self.line(a, b, col, max(1.0, w), al)
    def img(self):
        a = self.sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
        return np.ascontiguousarray(a[..., :3])

def lit(col, k):
    c = np.array(D.C(col), np.float32) * k
    return tuple(float(v) for v in np.clip(c, 0, 1))

class Hallway:
    """the metro corridor (one palette HALL_PAL): x -2.6..2.6, floor y 0, ceiling 3.0, z -2..34. The daylight STAIR EXIT up to
    the street at the far end (z 34, the back light of every hallway shot), ticket gates at z 27.5, a tiled pillar beyond
    them at (1.7, 30.5), a stair DOWN to the platforms at the near end (z -2 .. -9) with brass handrails, ceiling strip
    lights, framed posters (no text), a blue sign with a white arrow. tod: 'day' (default) or 'cool' (37: cooler at the gates)."""
    X0, X1, HT, Z0, Z1 = -2.6, 2.6, 3.0, -2.0, 34.0
    EXIT = (-1.7, 1.7, 2.55)        # the exit opening x0, x1, top
    GATES_Z, PILLAR = 27.5, (1.7, 30.5, .32)
    def __init__(self, pal=None): self.P = dict(HALL_PAL, **(pal or {}))
    def light_k(self, x, y, z, tod="day"):
        """painted light at a world point: the exit daylight (warm, from the far end) + the ceiling strips + ambient"""
        dz = max(0, self.Z1 - z)
        k = .62 + .5 * math.exp(-dz / 9.0) + .12 * (1 - abs(x) / 2.6) * (y / 3.0)
        k += .1 * (.5 + .5 * math.cos((z % 3.0) / 3.0 * 2 * math.pi)) * (y / 3.0)
        if tod == "cool": k *= .92
        return k
    def exit_px(self, cam): return cam.pt((0, 1.3, self.Z1 + 1.0))
    def paint(self, cam, tod="day", posters=True, gates=True, pillar=True, down_stair=True, people_free=True):
        P = self.P; pt = Painter(cam, "#2a2a2a")
        X0, X1, HT, Z0, Z1 = self.X0, self.X1, self.HT, self.Z0, self.Z1
        warm = (1.0, .97, .9) if tod != "cool" else (.92, .98, 1.04)
        def L(col, x, y, z, extra=1.0):
            c = np.array(lit(col, self.light_k(x, y, z, tod) * extra)) * np.array(warm)
            return tuple(float(v) for v in np.clip(c, 0, 1))
        dz = .6
        # ceiling: plaster panels, the curved cove, strip lights
        for z in np.arange(Z0, Z1, dz):
            pt.quad([(X0, HT, z), (X1, HT, z), (X1, HT, z + dz), (X0, HT, z + dz)], L(P["ceil"], 0, 2.4, z, .92))
            for sg in (-1, 1):
                xa = X0 if sg < 0 else X1
                pt.quad([(xa, 2.62, z), (xa - sg * .35, HT, z), (xa - sg * .35, HT, z + dz), (xa, 2.62, z + dz)], L(P["ceil"], xa, 2.6, z, .8))
        for z in np.arange(1.0, Z1 - 1, 3.0):
            pt.quad([(-.18, HT - .01, z), (.18, HT - .01, z), (.18, HT - .01, z + 1.3), (-.18, HT - .01, z + 1.3)], P["light"])
            pt.quad([(-.5, HT - .005, z - .2), (.5, HT - .005, z - .2), (.5, HT - .005, z + 1.5), (-.5, HT - .005, z + 1.5)], P["light"], a=.25, blur=6)
        # walls: teal tile dado, a dark border, cream tiles, grout lines
        for sg in (-1, 1):
            xw = X0 if sg < 0 else X1
            for z in np.arange(Z0, Z1, .3):
                pt.quad([(xw, 0, z), (xw, 1.2, z), (xw, 1.2, z + .3), (xw, 0, z + .3)], L(P["tile_lo"], xw, .6, z, .95 + .06 * ((int(z / .3) * 7) % 3) / 2))
                pt.quad([(xw, 1.2, z), (xw, 1.32, z), (xw, 1.32, z + .3), (xw, 1.2, z + .3)], L(P["border"], xw, 1.26, z))
                pt.quad([(xw, 1.32, z), (xw, 2.62, z), (xw, 2.62, z + .3), (xw, 1.32, z + .3)], L(P["tile_hi"], xw, 2.0, z, .96 + .05 * ((int(z / .3) * 5) % 3) / 2))
            for y in np.arange(.15, 1.2, .15): pt.line((xw, y, Z0), (xw, y, Z1), lit(P["grout_lo"], .9), 1.4, .8)
            for y in np.arange(1.47, 2.62, .15): pt.line((xw, y, Z0), (xw, y, Z1), lit(P["grout"], .95), 1.4, .75)
            for z in np.arange(Z0, Z1, .3):
                if cam.depth((xw, 1.3, z)) < 14:
                    pt.line((xw, 0, z), (xw, 1.2, z), lit(P["grout_lo"], .9), 1.2, .7)
                    pt.line((xw, 1.32, z), (xw, 2.62, z), lit(P["grout"], .95), 1.2, .6)
            # the skirting: a dark floor joint
            pt.quad([(xw, 0, Z0), (xw, .06, Z0), (xw, .06, Z1), (xw, 0, Z1)], lit(P["tile_lo_sh"], .8))
        # floor: terrazzo slabs, a pale tactile line near each wall, a reflection of the exit down the middle
        for z in np.arange(Z0, Z1, .9):
            for x in np.arange(X0, X1, .65):
                v = .96 + .05 * (((int(z / .9) * 3 + int((x - X0) / .65)) * 7) % 3) / 2
                pt.quad([(x, 0, z), (x + .65, 0, z), (x + .65, 0, z + .9), (x, 0, z + .9)], L(P["floor"], x, .2, z, v * .95))
        for z in np.arange(Z0, Z1, .9): pt.line((X0, 0, z), (X1, 0, z), lit(P["floor_dk"], .9), 1.2, .5)
        for x in np.arange(X0, X1, .65): pt.line((x, 0, Z0), (x, 0, Z1), lit(P["floor_dk"], .9), 1.2, .45)
        for sg in (-1, 1):
            xs = sg * 2.15
            pt.quad([(xs - .12, .002, Z0), (xs + .12, .002, Z0), (xs + .12, .002, Z1), (xs - .12, .002, Z1)], lit(P["strip"], .9), a=.85)
        pt.quad([(-1.2, .003, 6), (1.2, .003, 6), (1.0, .003, Z1), (-1.0, .003, Z1)], P["exit"], a=.16, blur=18)
        # the far end: wall around the exit, the bright opening with steps rising to the street
        E0, E1, ET = self.EXIT
        for q in ([(X0, 0, Z1), (E0, 0, Z1), (E0, HT, Z1), (X0, HT, Z1)], [(E1, 0, Z1), (X1, 0, Z1), (X1, HT, Z1), (E1, HT, Z1)], [(E0, ET, Z1), (E1, ET, Z1), (E1, HT, Z1), (E0, HT, Z1)]):
            pt.quad(q, L(P["tile_hi"], 0, 2.0, Z1 - 2, .9))
        pt.quad([(E0, 0, Z1), (E1, 0, Z1), (E1, ET, Z1), (E0, ET, Z1)], P["exit"])
        for j in range(10):
            zz = Z1 + .3 + j * .32; yy = j * .2
            pt.quad([(E0, yy, zz), (E1, yy, zz), (E1, yy + .2, zz), (E0, yy + .2, zz)], mix(P["exit"], P["exit_warm"], .35 - j * .03), a=.9)
            pt.line((E0, yy + .2, zz), (E1, yy + .2, zz), mix(P["exit_warm"], "#c89050", .5), 2, .5)
        for sg in (-1, 1):
            xr = E0 + .12 if sg < 0 else E1 - .12
            pt.wline((xr, .95, Z1 - .2), (xr, 2.95, Z1 + 3.4), P["rail"], .05, .9)
        pt.quad([(E0, 0, Z1 - .02), (E1, 0, Z1 - .02), (E1, ET, Z1 - .02), (E0, ET, Z1 - .02)], P["exit"], a=.5, blur=14)
        # posters along the walls (abstract: sun, hills, shapes; no text)
        if posters:
            for i, (sg, z) in enumerate([(-1, 4.0), (1, 7.5), (-1, 11.0), (1, 14.5), (-1, 18.0), (1, 21.5), (-1, 25.0)]):
                xw = (X0 + .02) if sg < 0 else (X1 - .02)
                fr = [(xw, 1.45, z), (xw, 2.45, z), (xw, 2.45, z + 1.4), (xw, 1.45, z + 1.4)]
                pt.quad(fr, lit("#2a2a30", .9))
                xi = xw - sg * .01
                pt.quad([(xi, 1.52, z + .07), (xi, 2.38, z + .07), (xi, 2.38, z + 1.33), (xi, 1.52, z + 1.33)], L(P["poster"][i % 5], xw, 1.9, z, 1.05))
                pt.quad([(xi - sg * .005, 1.52, z + .07), (xi - sg * .005, 1.85, z + .07), (xi - sg * .005, 1.85, z + 1.33), (xi - sg * .005, 1.52, z + 1.33)],
                        L(P["poster"][(i + 2) % 5], xw, 1.7, z, .9))
                cz = z + .7; pt.quad([(xi - sg * .008, 1.95, cz - .2), (xi - sg * .008, 2.25, cz - .2), (xi - sg * .008, 2.25, cz + .2), (xi - sg * .008, 1.95, cz + .2)],
                                     L("#f8e8c0", xw, 2.1, z, 1.1))
        # the hanging sign: blue panel with a white arrow (no words)
        sz = 16.0
        pt.quad([(-.9, 2.25, sz), (.9, 2.25, sz), (.9, 2.65, sz), (-.9, 2.65, sz)], L(P["sign"], 0, 2.4, sz, 1.1))
        pt.quad([(-.3, 2.4, sz - .01), (.2, 2.4, sz - .01), (.2, 2.5, sz - .01), (-.3, 2.5, sz - .01)], "#f4f8ff")
        pt.quad([(.2, 2.33, sz - .01), (.4, 2.45, sz - .01), (.2, 2.57, sz - .01), (.2, 2.45, sz - .01)], "#f4f8ff")
        pt.line((-.7, 2.65, sz), (-.7, HT, sz), "#5a5a60", 2); pt.line((.7, 2.65, sz), (.7, HT, sz), "#5a5a60", 2)
        # ticket gates across the corridor and the pillar beyond them
        if gates:
            gz = self.GATES_Z
            for x in np.arange(X0 + .2, X1 - .2, .9):
                for (a, b, cc) in [((x, 0, gz), (x + .22, 1.0, gz + 1.1), P["gate"])]:
                    pt.quad([(x, 0, gz), (x + .22, 0, gz), (x + .22, 1.0, gz), (x, 1.0, gz)], L(cc, x, .5, gz, .85))
                    pt.quad([(x, 1.0, gz), (x + .22, 1.0, gz), (x + .22, 1.0, gz + 1.1), (x, 1.0, gz + 1.1)], L("#cfd6da", x, 1.0, gz, .95))
                    pt.quad([(x + .22, .1, gz), (x + .22, 1.0, gz), (x + .22, 1.0, gz + 1.1), (x + .22, .1, gz + 1.1)], L(cc, x, .5, gz, .7))
                    pt.quad([(x + .04, 1.0, gz + .2), (x + .18, 1.0, gz + .2), (x + .18, 1.0, gz + .45), (x + .04, 1.0, gz + .45)], "#58e08a", a=.9)
                    pt.quad([(x + .22, .55, gz + .5), (x + .5, .55, gz + .5), (x + .5, 1.15, gz + .5), (x + .22, 1.15, gz + .5)], P["gate_glass"], a=.5)
        if pillar:
            px_, pz, pw = self.PILLAR
            for (q, kk) in [([(px_ - pw, 0, pz - pw), (px_ + pw, 0, pz - pw), (px_ + pw, HT, pz - pw), (px_ - pw, HT, pz - pw)], .92),
                            ([(px_ - pw, 0, pz - pw), (px_ - pw, 0, pz + pw), (px_ - pw, HT, pz + pw), (px_ - pw, HT, pz - pw)], .78)]:
                pt.quad(q, L(P["pillar"], px_, 1.5, pz, kk))
            pt.quad([(px_ - pw, 0, pz - pw - .001), (px_ + pw, 0, pz - pw - .001), (px_ + pw, 1.2, pz - pw - .001), (px_ - pw, 1.2, pz - pw - .001)], L(P["tile_lo"], px_, .6, pz, .9))
        # the stair down to the platforms at the near end (only seen when the camera looks back)
        if down_stair:
            for sg in (-1, 1):
                xs = sg * 1.6
                pt.quad([(xs, .0, Z0), (xs, -2.6, Z0 - 3.6), (xs, HT, Z0 - 3.6), (xs, HT, Z0)], L(P["tile_hi"], xs, 1, Z0, .75))
                pt.quad([(xs, .0, Z0), (xs, -2.6, Z0 - 3.6), (xs, -1.6, Z0 - 3.6), (xs, 1.0, Z0)], L(P["tile_lo"], xs, 0, Z0, .7))
                xw = X0 if sg < 0 else X1
                pt.quad([(xw, 0, Z0), (xs, 0, Z0), (xs, HT, Z0), (xw, HT, Z0)], L(P["tile_hi"], xs, 1.5, Z0, .85))
                pt.quad([(xw, 0, Z0), (xs, 0, Z0), (xs, 1.2, Z0), (xw, 1.2, Z0)], L(P["tile_lo"], xs, .6, Z0, .85))
            pt.quad([(-1.6, -2.6, Z0 - 3.6), (1.6, -2.6, Z0 - 3.6), (1.6, HT, Z0 - 3.6), (-1.6, HT, Z0 - 3.6)], L(P["tile_hi"], 0, 0, Z0, .62))
            pt.quad([(-1.6, -2.6, Z0 - 3.59), (1.6, -2.6, Z0 - 3.59), (1.6, -1.4, Z0 - 3.59), (-1.6, -1.4, Z0 - 3.59)], L(P["tile_lo"], 0, 0, Z0, .62))
            pt.quad([(-.7, .2, Z0 - 3.58), (.7, .2, Z0 - 3.58), (.7, .6, Z0 - 3.58), (-.7, .6, Z0 - 3.58)], L(P["sign"], 0, 0, Z0, 1.1))
            pt.quad([(-.3, .35, Z0 - 3.57), (.15, .35, Z0 - 3.57), (.15, .45, Z0 - 3.57), (-.3, .45, Z0 - 3.57)], "#f4f8ff")
            pt.quad([(.15, .29, Z0 - 3.57), (.32, .4, Z0 - 3.57), (.15, .51, Z0 - 3.57)], "#f4f8ff")
            for j in range(12):
                z = Z0 - j * .3; y = -j * .18
                pt.quad([(-1.6, y, z), (1.6, y, z), (1.6, y, z - .3), (-1.6, y, z - .3)], L(P["step"], 0, 0, z, .9))
                pt.quad([(-1.6, y - .18, z - .3), (1.6, y - .18, z - .3), (1.6, y, z - .3), (-1.6, y, z - .3)], L(P["step"], 0, 0, z, .7))
                pt.line((-1.6, y, z), (1.6, y, z), "#e8c84a", 3, .8)
            for xr in (-1.5, 1.5):
                pt.wline((xr, .95, Z0), (xr, .95 - 12 * .18, Z0 - 12 * .3), P["rail"], .05, .95)
        img = pt.img()
        return img

class Station:
    """the station concourse: x -16..16, floor y 0, roof 18, far wall z 60 with five tall arched windows (the back light),
    columns, kiosks (no lettering), a hung departure board (amber dashes, no text) with a clock, steel roof trusses, a stair
    down to the platforms (opening x -2..2, z -6..0, the steps going down toward -z) with brass rails, and a balcony along
    the near wall (z -4, y 6.5). Paint through any Cam."""
    X0, X1, HT, Z0, Z1 = -16.0, 16.0, 18.0, -8.0, 60.0
    WINS = (-12, -6, 0, 6, 12)
    def __init__(self, pal=None): self.P = dict(HALL_STATION, **(pal or {}))
    def light_k(self, x, y, z):
        return .55 + .55 * math.exp(-max(0, self.Z1 - z) / 22.0) + .08 * y / 18
    def sun_px(self, cam, i=2): return cam.pt((self.WINS[i], 7.0, self.Z1))
    def win_mask(self, cam):
        """the windows' screen alpha (for the rays of the light pass)"""
        sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        for wx in self.WINS:
            q = proj(cam, self._win_poly(wx, self.Z1 - .02))
            if q and len(q) > 2:
                path = skia.Path(); path.addPoly([skia.Point(*v) for v in q], True); c.drawPath(path, _paint("#ffffff"))
        return sf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(np.float32) / 255
    def _win_poly(self, wx, z, w=2.1, y0=2.0, y1=11.0):
        pts = [(wx - w, y0, z), (wx + w, y0, z), (wx + w, y1, z)]
        for t in np.linspace(0, math.pi, 14)[1:-1]: pts.append((wx + w * math.cos(t), y1 + w * .9 * math.sin(t), z))
        pts.append((wx - w, y1, z)); return pts
    def paint(self, cam, stair=False, balcony=False, board=True):
        P = self.P; pt = Painter(cam, "#3a4250")
        X0, X1, HT, Z0, Z1 = self.X0, self.X1, self.HT, self.Z0, self.Z1
        def L(col, x, y, z, e=1.0): return lit(col, self.light_k(x, y, z) * e)
        # roof: panels between trusses with a skylight strip
        for z in np.arange(Z0, Z1, 4.0):
            for x in np.arange(X0, X1, 4.0):
                pt.quad([(x, HT, z), (x + 4, HT, z), (x + 4, HT, z + 4), (x, HT, z + 4)], L(P["ceil"], x, HT, z, .9 + .05 * ((int(x) + int(z)) % 3)))
            pt.quad([(-2.5, HT - .02, z), (2.5, HT - .02, z), (2.5, HT - .02, z + 3.4), (-2.5, HT - .02, z + 3.4)], "#f4ecd8", a=.85)
        # walls with columns and an upper row of windows
        for sg in (-1, 1):
            xw = X0 if sg < 0 else X1
            for z in np.arange(Z0, Z1, 2.0):
                pt.quad([(xw, 0, z), (xw, HT, z), (xw, HT, z + 2), (xw, 0, z + 2)], L(P["wall"], xw, 8, z, .9 + .04 * (int(z / 2) % 2)))
            for z in np.arange(Z0 + 2, Z1, 8.0):
                for (a, b) in [((xw - sg * .01, 9.5, z + 1.2), (xw - sg * .01, 14.5, z + 5.8))]:
                    pt.quad([(a[0], a[1], a[2]), (a[0], b[1], a[2]), (a[0], b[1], b[2]), (a[0], a[1], b[2])], L(P["window"], xw, 12, z, .85))
                    for k in range(1, 4): pt.line((a[0], a[1], a[2] + k * 1.15), (a[0], b[1], a[2] + k * 1.15), P["mull"], 2)
                # kiosks along the wall (awning + warm counter light, no lettering)
                kz = z + 1.5; xk = xw - sg * 1.6
                pt.quad([(xw, 0, kz), (xk, 0, kz), (xk, 2.6, kz), (xw, 2.6, kz)], L("#3a3a44", xk, 1, kz))
                pt.quad([(xk, 0, kz), (xk, 0, kz + 4), (xk, 2.6, kz + 4), (xk, 2.6, kz)], L(P["kiosk"] if int(z) % 16 == 2 else P["kiosk2"], xk, 1.3, kz, 1.1))
                pt.quad([(xk, 1.0, kz + .3), (xk, 2.2, kz + .3), (xk, 2.2, kz + 3.7), (xk, 1.0, kz + 3.7)], "#ffe0a0", a=.75)
                pt.quad([(xk + sg * .1, 2.6, kz), (xk - sg * .7, 2.3, kz), (xk - sg * .7, 2.3, kz + 4), (xk + sg * .1, 2.6, kz + 4)], L("#c84a3a" if int(z) % 16 == 2 else "#2a6a6a", xk, 2.5, kz))
            for z in np.arange(Z0, Z1 + .1, 8.0):     # columns
                xc = xw - sg * .5
                pt.quad([(xc - .5, 0, z - .5), (xc + .5, 0, z - .5), (xc + .5, HT, z - .5), (xc - .5, HT, z - .5)], L(P["col"], xc, 6, z, .95))
                pt.quad([(xc - sg * .5, 0, z - .5), (xc - sg * .5, 0, z + .5), (xc - sg * .5, HT, z + .5), (xc - sg * .5, HT, z - .5)], L(P["col"], xc, 6, z, .8))
        # far wall with the five arched windows
        pt.quad([(X0, 0, Z1), (X1, 0, Z1), (X1, HT, Z1), (X0, HT, Z1)], L(P["wall"], 0, 9, Z1, .95))
        for wx in self.WINS:
            pt.quad(self._win_poly(wx, Z1 - .01, 2.4, 1.8, 11.0), L(P["wall_sh"], wx, 6, Z1, 1.0))
            pt.quad(self._win_poly(wx, Z1 - .02), P["window"])
            for k in (-1.05, 0, 1.05): pt.line((wx + k, 2.0, Z1 - .03), (wx + k, 12.8, Z1 - .03), P["mull"], 3)
            for y in (4.2, 6.6, 9.0, 11.0): pt.line((wx - 2.1, y, Z1 - .03), (wx + 2.1, y, Z1 - .03), P["mull"], 3)
        # trusses: steel arches across the hall
        for z in np.arange(Z0 + 4, Z1, 8.0):
            pts = [(16 * math.cos(t), 13 + 4.6 * math.sin(t), z) for t in np.linspace(0, math.pi, 20)]
            for a, b in zip(pts[:-1], pts[1:]): pt.wline(a, b, P["truss"], .35)
            for a, b in zip(pts[:-1:2], pts[2::2]):
                pt.wline((a[0], a[1] - 1.0, z), b, P["truss"], .12)
        # floor: big polished stone squares + reflections of the windows
        for z in np.arange(Z0, Z1, 1.6):
            for x in np.arange(X0, X1, 1.6):
                if stair and -2.0 < x + .8 < 2.0 and -6.4 < z + .8 < 0: continue
                v = .95 + .06 * ((int(x / 1.6) + int(z / 1.6)) % 2)
                refl = max(math.exp(-((x + .8 - wx) / 1.7) ** 2) for wx in self.WINS) * min(1, max(0, z) / 40) * .35
                c = np.array(L(P["floor"] if (int(x / 1.6) + int(z / 1.6)) % 2 else P["floor2"], x, 0, z, v)) + refl * np.array([1, .95, .82])
                pt.quad([(x, 0, z), (x + 1.6, 0, z), (x + 1.6, 0, z + 1.6), (x, 0, z + 1.6)], tuple(np.clip(c, 0, 1)))
        for z in np.arange(Z0, Z1, 1.6): pt.line((X0, 0, z), (X1, 0, z), lit(P["floor2"], .7), 1.2, .5)
        for x in np.arange(X0, X1, 1.6): pt.line((x, 0, Z0), (x, 0, Z1), lit(P["floor2"], .7), 1.2, .5)
        if board:   # the departure board (no text: amber and white dashes in rows), a clock on top, hung on rods
            bz = 32.0
            pt.quad([(-4.2, 6.2, bz), (4.2, 6.2, bz), (4.2, 9.0, bz), (-4.2, 9.0, bz)], P["board"])
            pt.quad([(-4.2, 6.2, bz), (-4.2, 6.2, bz + .4), (-4.2, 9.0, bz + .4), (-4.2, 9.0, bz)], lit(P["board"], .8))
            r_ = np.random.default_rng(4)
            for j in range(7):
                y = 8.6 - j * .34; x = -3.9
                while x < 3.6:
                    w_ = r_.uniform(.3, 1.2); col = P["board_amber"] if r_.random() < .6 else P["board_white"]
                    pt.quad([(x, y - .1, bz - .01), (x + w_, y - .1, bz - .01), (x + w_, y + .08, bz - .01), (x, y + .08, bz - .01)], col, a=.9)
                    x += w_ + r_.uniform(.15, .5)
            for xr in (-3.0, 3.0): pt.line((xr, 9.0, bz), (xr, HT, bz), "#2a2e38", 3)
            cc = [(1.1 * math.cos(t), 10.0 + 1.1 * math.sin(t), bz) for t in np.linspace(0, 2 * math.pi, 28)]
            pt.quad(cc, "#f4efe2");
            for a, b in zip(cc, cc[1:] + cc[:1]): pt.wline(a, b, "#2a2e38", .12)
            pt.wline((0, 10.0, bz - .02), (0, 10.75, bz - .02), "#1a1a20", .07); pt.wline((0, 10.0, bz - .02), (.5, 10.2, bz - .02), "#1a1a20", .07)
        if stair:   # the opening in the floor: steps down toward -z, side walls, rails
            for j in range(22):
                z = -j * .3; y = -j * .18
                pt.quad([(-2.0, y - .18, z), (2.0, y - .18, z), (2.0, y, z), (-2.0, y, z)], L(P["stair"], 0, 0, z, .62))
                pt.quad([(-2.0, y - .18, z), (2.0, y - .18, z), (2.0, y - .18, z - .3), (-2.0, y - .18, z - .3)], L(P["stair"], 0, 0, z, .9))
                pt.line((-2.0, y - .18, z), (2.0, y - .18, z), "#e8c84a", 3, .85)
            for sg in (-1, 1):
                xw = sg * 2.0
                pt.quad([(xw, 0, 0), (xw, 0, -7), (xw, -4.3, -7), (xw, -4.3, 0)], L(P["col"], xw, -1, -3, .55))
                pt.wline((xw - sg * .1, .95, .6), (xw - sg * .1, .95 - 22 * .18, -22 * .3), P["rail"], .06)
        if balcony:
            pass
        return pt.img()

# ---------------------------------------------------------------------------------------------------- the prediction layer (screen space)
def _glow_paint(col, w, a=1.0, blur=0.0, cap=skia.Paint.kRound_Cap):
    c = D.C(col) if isinstance(col, str) else col
    p_ = skia.Paint(AntiAlias=True, Color=skia.Color4f(float(c[0]), float(c[1]), float(c[2]), float(a)), Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p_.setStrokeCap(cap); p_.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p_

def _draw3(c, path, col=CYAN, w=9.0, alpha=1.0, dash=None, core=True):
    """the layer's line: a 14 px soft glow, the cyan line, a 2 px white core"""
    for p_ in (_glow_paint(col, w + 10, .55 * alpha, 7.0), _glow_paint(col, w, alpha), _glow_paint("#ffffff", 2.0, .9 * alpha) if core else None):
        if p_ is None: continue
        if dash: p_.setPathEffect(skia.DashPathEffect.Make(dash, 0))
        c.drawPath(path, p_)

def _pathpts(pts, closed=False):
    pa = skia.Path(); pa.moveTo(*pts[0])
    for q in pts[1:]: pa.lineTo(*q)
    if closed: pa.close()
    return pa

def _partial(pts, t):
    """the first fraction t of a polyline (for draw-ons)"""
    if t >= 1: return list(pts)
    seg = [math.dist(a, b) for a, b in zip(pts[:-1], pts[1:])]; tot = sum(seg) * max(0, t)
    out = [pts[0]]
    for (a, b), s in zip(zip(pts[:-1], pts[1:]), seg):
        if tot >= s: out.append(b); tot -= s
        else:
            if s > 0: out.append((a[0] + (b[0] - a[0]) * tot / s, a[1] + (b[1] - a[1]) * tot / s))
            break
    return out

def smooth_pts(pts, n=60):
    return [(x, y) for x, y, _, _ in D.sample_spline(pts, n)]

def layer_box(c, x, y, w, h, p=1.0, col=CYAN, lw=8.0, alpha=1.0, label=None):
    """a corner-bracket tracking box centred at (x, y), w x h. p: entrance 0..1 (snap: scale 1.25 -> 1.0, fade in)"""
    if p <= 0: return
    s = 1 + .25 * (1 - min(1, p)) if p <= 1 else 1 + (p - 1)
    a = alpha * min(1, p * 2)
    hw, hh = w * s / 2, h * s / 2; L_ = min(hw, hh) * .5
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        cx_, cy_ = x + sx * hw, y + sy * hh
        _draw3(c, _pathpts([(cx_ - sx * L_, cy_), (cx_, cy_), (cx_, cy_ - sy * L_)]), col, lw, a)
    if label:
        f = font(max(22, int(h * .32)))
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C(col), a))
        c.drawString(label, x - f.measureText(label) / 2, y + h * .14, f, pt)

def layer_ruler(c, a, b, p=1.0, col=CYAN, lw=8.0, alpha=1.0, ticks=6):
    """a dotted ruler between two points with end ticks and middle ticks; p draws it on"""
    if p <= 0: return
    pts = _partial([a, b], p)
    _draw3(c, _pathpts(pts), col, lw, alpha, dash=[3, 16])
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) + 1e-9; nx, ny = -dy / n, dx / n
    for q in (a,) + ((b,) if p >= 1 else ()):
        _draw3(c, _pathpts([(q[0] - nx * 24, q[1] - ny * 24), (q[0] + nx * 24, q[1] + ny * 24)]), col, lw, alpha)
    for k in range(1, ticks):
        t = k / ticks
        if t > p: break
        q = (a[0] + dx * t, a[1] + dy * t)
        _draw3(c, _pathpts([(q[0] - nx * 11, q[1] - ny * 11), (q[0] + nx * 11, q[1] + ny * 11)]), col, lw * .7, alpha, core=False)

def _foot(c, x, y, s, ang, col, alpha):
    pa = skia.Path(); pa.addOval(skia.Rect.MakeXYWH(-s * .32, -s * .5, s * .64, s * .78))
    pa.addOval(skia.Rect.MakeXYWH(-s * .26, s * .34, s * .52, s * .36))
    m = skia.Matrix(); m.setRotate(ang); m.postTranslate(x, y); pa.transform(m)
    pf = skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C(col), .4 * alpha)); c.drawPath(pa, pf)
    _draw3(c, pa, col, max(4.0, s * .1), alpha, core=False)

def layer_footprints(c, pts, p=1.0, size=40.0, col=CYAN, alpha=1.0, sizes=None, squash=1.0):
    """cyan footprints along pts (each a screen point; they alternate left/right of the path); p: how many have dotted on (0..1).
    squash < 1 lays them flat on a floor seen from low (each print is scaled vertically about its own point)."""
    n = len(pts); k = int(math.floor(p * n + 1e-6))
    for i in range(min(n, k)):
        if squash != 1.0:
            c.save(); c.translate(pts[i][0], pts[i][1]); c.scale(1.0, squash); c.translate(-pts[i][0], -pts[i][1])
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90
        s = sizes[i] if sizes is not None else size
        off = (s * .35) * (1 if i % 2 else -1); nx, ny = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        _foot(c, pts[i][0] + nx * off, pts[i][1] + ny * off, s, ang + 180, col, alpha)
        if squash != 1.0: c.restore()

def _arrowhead(c, tip, frm, col, size=34.0, alpha=1.0):
    dx, dy = tip[0] - frm[0], tip[1] - frm[1]; n = math.hypot(dx, dy) + 1e-9; ux, uy = dx / n, dy / n
    pts = [(tip[0] - ux * size + uy * size * .6, tip[1] - uy * size - ux * size * .6), tip, (tip[0] - ux * size - uy * size * .6, tip[1] - uy * size + ux * size * .6)]
    _draw3(c, _pathpts(pts), col, 9, alpha)

def layer_path(c, pts, p=1.0, col=CYAN, lw=10.0, alpha=1.0, dotted=True, arrow=True, smooth=True):
    """a path line through pts (screen), drawn on to fraction p, dotted, with a 34 px arrowhead at its end"""
    if p <= 0: return
    sp = smooth_pts(pts, 80) if smooth and len(pts) > 2 else list(pts)
    q = _partial(sp, p)
    if len(q) < 2: return
    _draw3(c, _pathpts(q), col, lw, alpha, dash=[2, 22] if dotted else None)
    if arrow and len(q) > 2: _arrowhead(c, q[-1], q[-3], col, 34, alpha)

def layer_arrow(c, pts, p=1.0, col=CYAN, lw=12.0, alpha=1.0):
    """the telestrator's solid curved arrow"""
    layer_path(c, pts, p, col, lw, alpha, dotted=False, arrow=True)

def layer_circle(c, x, y, rx, ry, p=1.0, col=CYAN, lw=10.0, alpha=1.0, rot=-8.0):
    """a hand-drawn ring (telestrator), drawn on clockwise, overshooting its start a little"""
    if p <= 0: return
    n = 60; pts = []
    for i in range(n + 8):
        t = -math.pi / 2 + 2 * math.pi * i / n * 1.0
        k = 1 + .05 * math.sin(i * .21)
        px_, py_ = rx * k * math.cos(t), ry * k * math.sin(t)
        a = math.radians(rot); pts.append((x + px_ * math.cos(a) - py_ * math.sin(a), y + px_ * math.sin(a) + py_ * math.cos(a)))
    q = _partial(pts, p)
    if len(q) > 1: _draw3(c, _pathpts(q), col, lw, alpha)

_GH = {}
def ghost_image(alpha_full, col=CYAN, fill=.4, key=None):
    """a see-through copy from a figure's alpha (full frame, float 0..1): 40 % fill + 10 px rim + glow -> (skia image, (x0, y0))"""
    if key is not None and key in _GH: return _GH[key]
    a = (alpha_full > .5).astype(np.uint8)
    ys, xs = np.nonzero(a)
    if not len(xs): return None
    x0, y0 = max(0, xs.min() - 30), max(0, ys.min() - 30); x1, y1 = min(W, xs.max() + 31), min(H, ys.max() + 31)
    sub = a[y0:y1, x0:x1]
    er = cv2.erode(sub, np.ones((3, 3), np.uint8), iterations=4)
    rim = np.clip(sub.astype(np.float32) - er.astype(np.float32), 0, 1)
    rim = cv2.GaussianBlur(rim, (0, 0), 1.0)
    inner = cv2.GaussianBlur(sub.astype(np.float32), (0, 0), 1.0)
    glow = cv2.GaussianBlur(rim, (0, 0), 7) * 1.6
    cc = np.array(D.C(col), np.float32)
    A = np.clip(inner * fill + rim + glow * .6, 0, 1)
    rgb = np.clip(cc[None, None] * 1.0 + rim[..., None] * .35, 0, 1)
    hl = cv2.GaussianBlur(np.clip(sub.astype(np.float32) - cv2.erode(sub, np.ones((3, 3), np.uint8), iterations=1), 0, 1), (0, 0), .7)
    rgb = np.clip(rgb + hl[..., None] * .0, 0, 1)
    # the inner line work (eyes, edges) as a faint darker cyan is left out: a clean cut-out reads best at phone size
    img = to_skia(rgb, A)
    out = (img, (x0, y0))
    if key is not None: _GH[key] = out
    return out

def layer_ghost(c, ghost, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None):
    """draw a ghost_image() item (cyan copy) with an extra alpha (40/30/20 % ghosts: pass .4/.3/.2 * 2.5)"""
    if ghost is None: return
    put(c, ghost, dx, dy, alpha=alpha, scale=scale, about=about)

def layer_red_outline(c, ghost_red, dx=0.0, dy=0.0, alpha=1.0, flash=0.0):
    """the red stop-outline: build it with ghost_image(alpha, RED_L, fill=.25); flash 0..1 brightens it"""
    if ghost_red is None: return
    put(c, ghost_red, dx, dy, alpha=min(1, alpha * (1 + .6 * flash)))

def layer_steam(c, x, y, h, t, alpha=1.0, w=16.0):
    """a 2-strand steam wisp curling up from (x, y) over h px; t = local frame (40 f loop)"""
    for k, ph in ((0, 0.0), (1, 2.1)):
        pts = []
        for i in range(14):
            u = i / 13
            sway = math.sin(u * 5.2 + t * .157 + ph) * (10 + 26 * u)
            pts.append((x + sway + (k - .5) * 18 * (1 - u), y - u * h))
        pa = _pathpts(smooth_pts(pts, 40))
        a = alpha * (1 - .25 * k)
        c.drawPath(pa, _glow_paint("#ffffff", w + 10, .22 * a, 8))
        c.drawPath(pa, _glow_paint("#f4f8ff", w * (1 - .3 * k), .5 * a, 2.5))

def sparkle(c, x, y, s, t, col=CYAN, alpha=1.0):
    """the pop of a ghost: 8 short rays + 5 dots flying out; t 0..1"""
    if t <= 0 or t >= 1: return
    for i in range(8):
        a = i * math.pi / 4 + .3
        r0, r1 = s * (.2 + .9 * t), s * (.45 + 1.1 * t)
        _draw3(c, _pathpts([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)]), col, 8 * (1 - t) + 2, alpha * (1 - t))
    for i in range(6):
        a = i * 1.1 + .7; rr = s * (.6 + 1.3 * t)
        c.drawCircle(x + math.cos(a) * rr, y + math.sin(a) * rr, 6 * (1 - t) + 2, _glow_paint("#ffffff", 4, alpha * (1 - t)))

# ---------------------------------------------------------------------------------------------------- the '!' bubble, the source tag
_BANG = {}
def _bang_img(s):
    s = int(s)
    if s in _BANG: return _BANG[s]
    sz = int(s * 1.6); sf = skia.Surface(sz, sz); c = sf.getCanvas(); c.clear(0); cx = cy = sz / 2
    pa = skia.Path()
    n = 14
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n; rr = s * (.62 if i % 2 == 0 else .5)
        (pa.moveTo if i == 0 else pa.lineTo)(cx + math.cos(a) * rr, cy + math.sin(a) * rr * .95)
    pa.close()
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.save(); c.translate(4, 8); c.drawPath(pa, sh); c.restore()
    c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
    c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*INK_W, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=s * .06, StrokeJoin=skia.Paint.kRound_Join))
    ink = skia.Paint(AntiAlias=True, Color=skia.Color4f(*INK_W, 1))
    bar = skia.Path(); bar.moveTo(cx - s * .09, cy - s * .36); bar.lineTo(cx + s * .09, cy - s * .36); bar.lineTo(cx + s * .05, cy + s * .1); bar.lineTo(cx - s * .05, cy + s * .1); bar.close()
    c.drawPath(bar, ink); c.drawCircle(cx, cy + s * .25, s * .075, ink)
    _BANG[s] = sf.makeImageSnapshot(); return _BANG[s]

def bang(c, x, y, s=120, p=1.0, alpha=1.0):
    """the white '!' bubble centred at (x, y), s px tall; p: the pop (0 -> 1.10 -> 1.0, pass the timeline's popin p)"""
    if p <= 0: return
    img = _bang_img(s); k = p if p <= 1.2 else 1.0
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-6)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None); c.restore()

_TAG2 = {}
def _tag2_img(text, line2):
    k = (text, line2)
    if k in _TAG2: return _TAG2[k]
    f1, f2 = font(53), font(36)
    tw = max(f1.measureText(text), f2.measureText(line2) if line2 else 0)
    w, h = int(tw + 64), (64 if not line2 else 112)
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + 51, f1, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    if line2: c.drawString(line2, 8 + 32, 8 + 96, f2, skia.Paint(AntiAlias=True, Color=skia.Color4f(.86, .82, .74, 1)))
    _TAG2[k] = sf.makeImageSnapshot(); return _TAG2[k]

def source_tag(c, text, line2=None, p=1.0, x=80, y=236):
    """the screen-fixed source plate: cream text (cap 38 px) + a second line (cap 26 px) on a dark rounded plate, its left edge
    at x and its middle at y. p: 0..1 slide-in from the left edge (eased by the caller). Draw it OUTSIDE scenelib.camera."""
    if p <= 0: return
    img = _tag2_img(text, line2)
    dx = -(img.width() + x) * (1 - min(1.0, p))
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)

# ---------------------------------------------------------------------------------------------------- views (for the sheet and the shots)
def SP(**kw):
    """face spec for the walk cast (dot eyes with lids, calm brows, small mouth)"""
    s = dict(eyes="open", iris="#3a2a22", lid=.12, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

FRONT_L, FRONT_RD = (-.3, -.5, .78), (.6, -1, 0)      # warm front fill, the rim from behind-above-right
