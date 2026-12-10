"""cc_base_C.py - Artist C's private copy of crab_pulls crab_cast.py (house head, faces, hair, hats, bodies, forms) for the friends and sets of genius_habits shots 28-41. Copied 2026-12-09, unchanged below this line.

Reusable by the shot files (build/shots*.py) and by the lookdev scripts (../lookdev/*.py).
Everything paints onto depthlight Planes (premultiplied float RGB + alpha, 1080x1920).

Contents
  Cam                 pinhole camera (world: x right, y up, z forward); every 3D thing is projected through it
  form_m / ink_mask   depthlight.form() for raster masks (heads, hair, hats are built per pixel on the ball)
  Crab                a REAL crab built in 3D (carapace with toothed margin + dome, 8 jointed legs, 2 chelipeds,
                      eyes on stalks) and painted for the camera it is seen from (top, 3/4, side, low, on a wall)
  head()              the house white ball head for any yaw/pitch: detailed eyes, brows, mouths, marks;
                      hair / hats / beards are built per pixel on the sphere, so they sit right at every angle
  bean()/arm()/legs() the house body (pear/bean lathe seen at a yaw), one-shape sleeve + ball hand, stub legs
  CAST                costume specs: fisherman, passer-by, the young adult (gym / business / reading), doubters
  bucket_*            the galvanised bucket from outside (frame 1) and its inside wall (ray cast, frames 2-3)
No grain anywhere. Light: key in front-ish, the sun BEHIND as rim + glow + rays (army lesson: a pure back key goes black)."""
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
        return (self.cx + self.f * c[0] / z, self.cy - self.f * c[1] / z)
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return self.f * r / max(self.depth(P), 1e-3)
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


def _outline_half():
    """right half of the carapace margin in local (x, z), front centre -> back centre (shore crab: 5 anterolateral teeth)"""
    pts = [(0.0, .60), (.05, .615), (.10, .585), (.15, .61), (.19, .575), (.23, .53), (.27, .555), (.31, .585)]
    base = []
    for a in np.linspace(math.radians(66), math.radians(4), 6):
        base.append((1.0 * math.cos(a), -.04 + .64 * math.sin(a)))
    for i in range(5):
        (x0, z0), (x1, z1) = base[i], base[i + 1]
        mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
        nx, nz = mx, mz + .04; nn = math.hypot(nx, nz); nx, nz = nx / nn, nz / nn
        pts += [(x0, z0), (mx + nx * .02, mz + nz * .02), (x1 + nx * .13 + .03, z1 + nz * .07 + .07)]
    pts += [(.97, -.05), (.88, -.27), (.70, -.50), (.50, -.66), (.34, -.72), (.15, -.74), (0, -.745)]
    return pts

OUTLINE = _outline_half()
OUTLINE = OUTLINE + [(-x, z) for x, z in OUTLINE[::-1][1:-1]]
_OUT_ARR = np.array(OUTLINE, np.float32)

def dome_h(x, z, HD=.36):
    t = 1 - (x / 1.04) ** 2 - ((z + .05) / .76) ** 2
    return HD * np.clip(t, 0, 1) ** .55

def dome_n(x, z, HD=.36):
    e = 1e-3
    hx = (dome_h(x + e, z, HD) - dome_h(x - e, z, HD)) / (2 * e)
    hz = (dome_h(x, z + e, HD) - dome_h(x, z - e, HD)) / (2 * e)
    return unit(v3(-hx, 1, -hz))

def inside(x, z):
    return cv2.pointPolygonTest(_OUT_ARR.reshape(-1, 1, 2), (float(x), float(z)), False) >= 0


CRAB_LOOKS = {
    # carapace, legs, claws, finger tips, mottle, eye bulb
    "hero":   dict(shell="#6a929c", leg="#80a4ae", claw="#74a0bc", tip="#b9583a", mot="#3a5258", under="#d9cdb4", bulb="#ece4d6", scar=True),
    "puller": dict(shell="#7a4230", leg="#8a5a3c", claw="#8a4632", tip="#2e1e1a", mot="#4a2418", under="#d8c4a4", bulb="#e8dccb"),
    "olive":  dict(shell="#6a6a3c", leg="#7c7848", claw="#6e6c40", tip="#33261e", mot="#45452a", under="#dccfae", bulb="#e9e0cc"),
    "brown":  dict(shell="#7b5d3a", leg="#8c6e48", claw="#7e5a38", tip="#2e221c", mot="#503a24", under="#dccaa8", bulb="#eadfcc"),
    "green":  dict(shell="#5c6a44", leg="#6e7c52", claw="#60704a", tip="#30261e", mot="#3c4630", under="#d8cdae", bulb="#e6decb"),
    "rust":   dict(shell="#86553a", leg="#966a48", claw="#8c5838", tip="#33231c", mot="#5a3424", under="#ddc8a8", bulb="#eadfcc"),
}


class Crab:
    """A crab built in its own frame and painted for a camera.
    O: world position of the carapace centre (on the margin plane); ex (crab's right), ey (back/dorsal), ez (forward).
    s: world size of half the carapace width.  All pose numbers below are in local units (carapace half-width = 1).
    legs: list of 8 local tip points [R0..R3, L0..L3] (R0 front), default = standing on the local floor y = -.42.
    claws: dict side -> dict(hand=(x,y,z) local hand base, dir=(x,y,z), up=(x,y,z), open=deg, k=size)
    eyes: dict(look=(x,y) screen, lid=0..1, tilt=deg (+ angry), stalk=(dx,dy) tip offset, pupil=1.0, wide=False)
    """
    LEG_Z = [.30, .08, -.14, -.36]
    LEG_X = [.72, .82, .78, .62]
    SEG = [.56, .24, .28, .24]

    def __init__(self, O, ex=(1, 0, 0), ey=(0, 1, 0), ez=(0, 0, 1), s=1.0, look="olive", legs=None, claws=None,
                 eyes=None, seed=0, HD=.27, big_claw=1.0):
        self.O = v3(*O); self.ex, self.ey = unit(ex), unit(ey)
        self.ez = unit(np.cross(self.ex, self.ey)) if ez is None else unit(ez)
        self.s, self.HD, self.seed = s, HD, seed
        self.c = dict(CRAB_LOOKS[look]) if isinstance(look, str) else dict(look)
        self.legs = legs or self.default_legs()
        self.claws = {"R": dict(hand=(.62, -.02, 1.0), dir=(-.75, .12, .65), up=(0, 1, 0), open=20, k=big_claw),
                      "L": dict(hand=(-.62, -.02, .98), dir=(.75, .12, .65), up=(0, 1, 0), open=16, k=big_claw * .9)}
        if claws:
            for k, v in claws.items(): self.claws[k] = {**self.claws[k], **v}
        self.eyes = dict(look=(0, 0), lid=.12, tilt=0, stalk=(0, 0), pupil=1.0)
        if eyes: self.eyes.update(eyes)
        self.joints = {}
        self.snap = None      # optional fn(world point) -> point on a curved surface (bucket wall) for the leg tips

    # ---------------------------------------------------- frames
    def W(self, p):
        p = np.asarray(p, float); return self.O + self.s * (p[0] * self.ex + p[1] * self.ey + p[2] * self.ez)
    def Wd(self, d):
        d = np.asarray(d, float); return unit(d[0] * self.ex + d[1] * self.ey + d[2] * self.ez)

    @staticmethod
    def default_legs(spread=1.0, floor=-.42, jitter=0.0, seed=0):
        r = np.random.default_rng(seed); out = []
        for side in (1, -1):
            for i, (z, ang) in enumerate(zip(Crab.LEG_Z, [40, 12, -16, -42])):
                a = math.radians(ang); R = (1.38 - .08 * abs(i - 1.5)) * spread
                x = side * (Crab.LEG_X[i] + R * math.cos(a)); zz = z + R * math.sin(a) * .9
                out.append((x + r.normal(0, jitter), floor, zz + r.normal(0, jitter)))
        return out

    # ---------------------------------------------------- geometry
    def leg_chain(self, i):
        side = 1 if i < 4 else -1; j = i % 4
        k = [.95, 1.0, 1.0, .88][j]
        B = self.W((side * Crab.LEG_X[j] * .92, -.10, Crab.LEG_Z[j]))
        T = self.W(self.legs[i])
        if self.snap is not None: T = self.snap(T)
        seg = [l * k * self.s for l in Crab.SEG]
        hint = self.Wd((side * .7, 1.0, 0))
        K, T2 = ik2(B, T, seg[0], (seg[1] + seg[2] + seg[3]) * .93, hint)
        # distal: gentle arc bowing up/out from knee to tip
        mid = (K + T2) / 2 + self.Wd((side * .25, .55, 0)) * self.s * .12
        def bez(t): return (1 - t) ** 2 * K + 2 * (1 - t) * t * mid + t * t * T2
        tot = seg[1] + seg[2] + seg[3]
        J1, J2 = bez(seg[1] / tot), bez((seg[1] + seg[2]) / tot)
        return [B, K, J1, J2, T2]

    def claw_geo(self, side):
        cl = self.claws[side]; sg = 1 if side == "R" else -1; k = cl.get("k", 1.0)
        B = self.W((sg * .58, -.06, .42))
        H0 = self.W(cl["hand"])
        if cl.get("world") is not None: H0 = np.asarray(cl["world"], float)
        d = self.Wd(cl["dir"]); u = self.Wd(cl["up"]); u = unit(u - (u @ d) * d); w = np.cross(d, u)
        hint = self.Wd((sg * 1.0, .6, -.2))
        if cl.get("stretch"):     # the cartoon smear: the arm stretches to reach (gag drawings only)
            L_ = np.linalg.norm(H0 - B); dn = (H0 - B) / (L_ + 1e-9); hv = unit(hint - (hint @ dn) * dn)
            E = B + dn * L_ * .55 + hv * self.s * .25 * cl.get("bow", 1.0)
        else:
            E, H0 = ik2(B, H0, .46 * self.s * k ** .5, .34 * self.s * k ** .5, hint)
        hl = .62 * self.s * k
        Hc = H0 + d * hl * .5
        axes = [d * hl * .5, u * .23 * self.s * k, w * .19 * self.s * k]
        tipbase = H0 + d * hl * .9
        op = math.radians(cl.get("open", 20))
        fl = .42 * self.s * k
        # fixed finger (lower) and dactyl (upper, hinged at the top of the hand)
        fix_pts, dac_pts = [], []
        for t in np.linspace(0, 1, 9):
            a = -op * .35 + math.radians(14) * t * t       # curls up at the tip
            fix_pts.append(tipbase - u * .07 * self.s * k + (d * math.cos(a) + u * math.sin(a)) * fl * t)
            b = op * .65 - math.radians(16) * t * t
            dac_pts.append(tipbase + u * .08 * self.s * k + (d * math.cos(b) + u * math.sin(b)) * fl * 1.04 * t)
        return dict(B=B, E=E, H0=H0, Hc=Hc, axes=axes, d=d, u=u, fix=fix_pts, dac=dac_pts, k=k)

    # ---------------------------------------------------- paint
    def paint(self, pl, cam, Lw, rim=RIM, sun=None, ink=10.0, detail=1.0, under_water=None, shadow_plane=True, gloss=1.0):
        """paint the whole crab onto plane pl.  Lw: world direction to the key.  sun: world point of the back light
        (gives the rim direction per part).  ink: hero ink px for the carapace (parts scale from it)."""
        Lc = cam.light(Lw)
        cc = self.c
        def rimdir(P):
            if sun is None: return None
            d = cam.sdir(P, sun); return (d[0], d[1], 0)
        parts = []   # (depth, kind, payload)
        for i in range(8):
            ch = self.leg_chain(i)
            parts.append((np.mean([cam.depth(p) for p in ch[1:4]]), "leg", (i, ch)))
            self.joints[i] = ch
        for sd in ("R", "L"):
            g = self.claw_geo(sd); self.joints["claw" + sd] = g
            parts.append((np.mean([cam.depth(g["E"]), cam.depth(g["Hc"])]) - .0 * self.s, "claw", (sd, g)))
        Cc = self.W((0, .1, 0))
        parts.append((cam.depth(Cc), "body", None))
        parts.sort(key=lambda t: -t[0])
        # contact shadow on the floor/wall under the crab
        if shadow_plane:
            fl = [cam.pt(self.W((x * 1.05, -.42, z * 1.05))) for x, z in OUTLINE[::3]]
            pl.multiply(poly(fl), (.42, .34, .40), alpha=.55, blur=max(4, cam.rad(self.O, self.s) * .12))
            for i in range(8):
                P = cam.pt(self.W(self.legs[i])); r = cam.rad(self.W(self.legs[i]), self.s * .07)
                pl.multiply(ellipse(P[0], P[1] + r * .3, r * 2.2, r * 1.0), (.4, .32, .38), alpha=.5, blur=r * .8)
        for _, kind, pay in parts:
            if kind == "leg": self._leg(pl, cam, Lc, pay[1], pay[0], rimdir, ink, detail)
            elif kind == "claw": self._claw(pl, cam, Lc, pay[1], pay[0], rimdir, ink, detail)
            else: self._body(pl, cam, Lc, rimdir, ink, detail, gloss)
        self._eyes(pl, cam, Lc, rimdir, ink)

    def _leg(self, pl, cam, Lc, ch, i, rimdir, ink, detail):
        cc = self.c; s = self.s
        rs = [.115, .10, .085, .07, .02]
        segs = [(ch[0], ch[1], rs[0], rs[1]), (ch[1], ch[2], rs[1], rs[2]), (ch[2], ch[3], rs[2], rs[3])]
        order = sorted(range(3), key=lambda k: -cam.depth((segs[k][0] + segs[k][1]) / 2))
        lw = ink * .58
        for k in order:
            A, B, ra, rb = segs[k]
            pth = tube_path(cam, A, B, ra * s, rb * s)
            col = mix(cc["leg"], cc["shell"], .25 * (2 - k) / 2)
            m = form(pl, pth, col, light=Lc, shade=mix(col, "#2a1e2a", .38), core=.1, grad=.7, bounce=mix(col, "#e0b48a", .35),
                     rim=RIM, rim_dir=rimdir((A + B) / 2), rim_px=max(3, cam.rad(A, ra * s) * .35), spec=(.12, 20), ink=lw,
                     R=max(3, cam.rad(A, ra * s)))
            if detail:  # mottle bands on the merus
                pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
                for t in (.35, .7):
                    q = pa + (pb - pa) * t; rr = cam.rad(A, ra * s)
                    pl.multiply(ellipse(q[0], q[1], rr * .9, rr * .6), D.C(cc["mot"]), alpha=.35, blur=rr * .3, clip=m.full())
        # dactyl: pointed, darker at the tip, with a few bristles
        A, B = ch[3], ch[4]
        pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B)); ra = cam.rad(A, .05 * s)
        dd = pb - pa; nn = np.array([-dd[1], dd[0]]) / (np.linalg.norm(dd) + 1e-9)
        mid = (pa + pb) / 2 + nn * ra * .5
        pth = D.taper_poly([tuple(pa), tuple(mid), tuple(pb)], ra * 2.6, 1.5, taper=(0, .15))
        m = form(pl, pth, mix(cc["leg"], cc["tip"], .35), light=Lc, shade=mix(cc["tip"], "#1a1218", .4), core=.15, rim=RIM,
                 rim_dir=rimdir(A), rim_px=3, ink=lw * .85, R=max(2, ra))
        pl.stroke([tuple(pa + (pb - pa) * .62), tuple(mid + (pb - pa) * .2), tuple(pb)], ra * 1.2, .8, cc["tip"], alpha=.85, clip=m.full(), taper=(.3, 0))
        if detail and ra > 6:
            for t in np.linspace(.15, .7, 4):
                q = pa + (pb - pa) * t
                pl.stroke([tuple(q - nn * ra * .7), tuple(q - nn * ra * 1.5 + (pb - pa) * .06)], 2.2, .6, INK, alpha=.7, taper=(0, .5))
        # joint knobs
        for J, r_ in ((ch[1], .075), (ch[2], .062)):
            P = cam.pt(J); rr = cam.rad(J, r_ * s)
            pl.multiply(ellipse(P[0], P[1], rr, rr * .8), (.55, .45, .5), alpha=.35, blur=rr * .2)

    def _claw(self, pl, cam, Lc, g, side, rimdir, ink, detail):
        cc = self.c; s = self.s; k = g["k"]
        lw = ink * .85
        # merus (arm) and carpus (wrist), far one first
        for A, B, ra, rb in sorted([(g["B"], g["E"], .10 * k ** .5, .095 * k ** .5), (g["E"], g["H0"], .1 * k ** .5, .12 * k ** .6)],
                                   key=lambda t: -cam.depth((t[0] + t[1]) / 2)):
            pth = tube_path(cam, A, B, ra * s, rb * s)
            col = mix(cc["claw"], cc["shell"], .3)
            m = form(pl, pth, col, light=Lc, shade=mix(col, "#2a1e2a", .5), core=.1, grad=.7, bounce=mix(col, "#e0b48a", .3),
                     rim=RIM, rim_dir=rimdir((A + B) / 2), rim_px=max(3, cam.rad(A, ra * s) * .35), spec=(.4, 26), ink=lw,
                     R=max(3, cam.rad(A, ra * s)))
            if detail:  # spines along the upper edge of the carpus
                P0, P1 = np.array(cam.pt(A)), np.array(cam.pt(B)); dd = P1 - P0
                nn = np.array([-dd[1], dd[0]]) / (np.linalg.norm(dd) + 1e-9)
                up2 = np.array(cam.pt(A + g["u"] * s * .2)) - P0
                if nn @ up2 < 0: nn = -nn
                rr = cam.rad(A, ra * s)
                for t in (.3, .6):
                    q = P0 + dd * t + nn * rr * .85
                    pl.flat(poly([tuple(q - dd * .06), tuple(q + nn * rr * .5 + dd * .05), tuple(q + dd * .1)]), mix(col, "#1a1218", .3))
        # fingers behind/in front of the hand by depth
        fpaths = []
        for key, wid, col in (("fix", .10, cc["claw"]), ("dac", .095, cc["claw"])):
            pts = [cam.pt(p) for p in g[key]]
            w0 = cam.rad(g[key][0], wid * s * k) * 2
            fpaths.append((np.mean([cam.depth(p) for p in g[key]]), key, pts, w0))
        hand_d = cam.depth(g["Hc"])
        hand_path = ellipsoid_path(cam, g["Hc"], g["axes"])
        def finger(pts, w0, key):
            pth = D.taper_poly(pts, w0, w0 * .12, taper=(0, .08), n=40)
            m = form(pl, pth, mix(cc["claw"], cc["shell"], .15), light=Lc, shade=mix(cc["claw"], "#22161e", .5), core=.12,
                     grad=.7, rim=RIM, rim_dir=rimdir(g["Hc"]), rim_px=max(3, w0 * .2), spec=(.2, 30), ink=lw * .9, R=max(2, w0 * .45))
            mm = m.full()
            # dark (or red, hero) tip on the distal third
            pl.stroke(pts[5:], w0 * .9, w0 * .2, cc["tip"], alpha=.9, clip=mm, taper=(0, 0), blur=1)
            # teeth on the inner edge
            if detail:
                P = np.array(pts);
                other = np.array(fpaths[1][2] if key == "fix" else fpaths[0][2])
                for t in range(2, 7):
                    q = P[t]; dd = P[t + 1] - P[t - 1]; nn = np.array([-dd[1], dd[0]]); nn /= np.linalg.norm(nn) + 1e-9
                    if nn @ (other[t] - q) < 0: nn = -nn
                    ww = w0 * (1 - t / 9) * .5
                    tri = [tuple(q + nn * ww * .6 - dd * .18), tuple(q + nn * (ww * .6 + w0 * .22)), tuple(q + nn * ww * .6 + dd * .18)]
                    pl.flat(poly(tri), "#efe3cc", alpha=.95)
                    pl.ink(poly(tri), max(1.2, lw * .22), INK, alpha=.8)
        behind = [f for f in fpaths if f[0] > hand_d + .02 * s]
        front = [f for f in fpaths if f not in behind]
        for f in sorted(behind, key=lambda t: -t[0]): finger(f[2], f[3], f[1])
        col = cc["claw"]
        m = form(pl, hand_path, col, light=Lc, shade=mix(col, "#22161e", .36), core=.08, grad=.8, bounce=mix(col, "#e8b890", .35),
                 bounce_k=.4, rim=RIM, rim_dir=rimdir(g["Hc"]), rim_px=max(4, cam.rad(g["Hc"], .2 * s * k) * .22),
                 spec=(.28, 30), ink=lw, R=max(4, cam.rad(g["Hc"], .2 * s * k)))
        if detail:
            mm = m.full(); rr = cam.rad(g["Hc"], .2 * s * k)
            r_ = np.random.default_rng(self.seed + (1 if side == "R" else 2))
            # pale underside band (palm) and granules on the upper ridge
            lo = [cam.pt(g["Hc"] - g["u"] * s * k * .17 + g["d"] * s * k * t) for t in np.linspace(-.3, .3, 5)]
            pl.stroke(lo, rr * .55, rr * .35, cc["under"], alpha=.55, blur=rr * .12, clip=mm, taper=(.2, .2))
            for _ in range(int(9 * detail)):
                t = r_.uniform(-.25, .28); a = r_.uniform(.3, 1.0)
                P = cam.pt(g["Hc"] + g["d"] * s * k * t + g["u"] * s * k * .17 * a + np.cross(g["d"], g["u"]) * s * k * r_.uniform(-.08, .08))
                rb = rr * r_.uniform(.06, .11)
                pl.flat(ellipse(P[0] + rb * .3, P[1] + rb * .3, rb, rb), mix(col, "#1a1218", .45), alpha=.6, clip=mm)
                pl.flat(ellipse(P[0] - rb * .2, P[1] - rb * .25, rb * .6, rb * .55), mix(col, "#fff1d8", .45), alpha=.7, clip=mm)
            # wet glint streak
            a0 = cam.pt(g["Hc"] + g["u"] * s * k * .12 - g["d"] * s * k * .2); a1 = cam.pt(g["Hc"] + g["u"] * s * k * .15 + g["d"] * s * k * .15)
            pl.stroke([a0, a1], rr * .14, rr * .04, "#fffaf0", alpha=.8, clip=mm, taper=(.3, .4))
        for f in sorted(front, key=lambda t: -t[0]): finger(f[2], f[3], f[1])

    def _body(self, pl, cam, Lc, rimdir, ink, detail, gloss):
        cc = self.c; s = self.s; HD = self.HD
        r_ = np.random.default_rng(self.seed)
        # thorax / sternum under the shell (seen from the side or below)
        th = ellipsoid_path(cam, self.W((0, -.2, .02)), [self.ex * s * .72, self.ey * s * .16, self.ez * s * .5])
        form(pl, th, cc["under"], light=Lc, shade=mix(cc["under"], "#5a4650", .5), core=.1, ink=ink * .7, R=cam.rad(self.O, s * .2))
        # carapace silhouette: margin ring (teeth) + lower edge + dome
        ring = [cam.pt(self.W((x, 0, z))) for x, z in OUTLINE]
        low = [cam.pt(self.W((x * .93, -.13, z * .93))) for x, z in OUTLINE]
        dpts = []
        for x in np.linspace(-1, 1, 15):
            for z in np.linspace(-.75, .6, 13):
                if inside(x, z): dpts.append(cam.pt(self.W((x, dome_h(x, z, HD), z))))
        dpts_in = []
        for x in np.linspace(-1, 1, 15):
            for z in np.linspace(-.75, .6, 13):
                if inside(x / .9, z / .9): dpts_in.append(cam.pt(self.W((x, dome_h(x / .9, z / .9, HD) + .03, z))))
        flange = D.path_union(poly(ring), poly(low))
        shp = D.path_union(flange, hull(dpts))
        rc = cam.rad(self.O, s)
        if cam.facing(self.O, -self.ey) > .3:          # seen from below: the belly drawing (pale plates + apron), no dome
            sh_ = mix(cc["shell"], "#2a1c2c", .36)
            form(pl, flange, mix(cc["shell"], cc["leg"], .3), light=Lc, shade=sh_, core=.05, grad=.8, rim=RIM, rim_dir=rimdir(self.O),
                 rim_px=max(4, rc * .04), ink=ink, R=rc * .12)
            plate = [cam.pt(self.W((x * .8, -.16, z * .8))) for x, z in OUTLINE]
            m = form(pl, poly(plate), cc["under"], light=Lc, shade=mix(cc["under"], "#6a5058", .45), core=.08, grad=.7,
                     spec=(.18 * gloss, 30), ink=ink * .55, R=rc * .4)
            mm = rast(poly(plate)).full()
            for zz in (-.42, -.12, .18):          # sternum seams
                seam = [cam.pt(self.W((x, -.17, zz + .08 * (1 - x * x)))) for x in np.linspace(-.62, .62, 9)]
                pl.stroke(seam, max(2, rc * .025), max(1.5, rc * .015), mix(cc["under"], "#3a2830", .55), alpha=.7, clip=mm, taper=(.3, .3))
            apron = [cam.pt(self.W((x, -.18, z))) for x, z in [(-.2, -.68), (-.26, -.3), (-.17, .12), (0, .3), (.17, .12), (.26, -.3), (.2, -.68)]]
            form(pl, spline(apron, closed=True) if False else poly(apron), mix(cc["under"], "#f4ead8", .3), light=Lc,
                 shade=mix(cc["under"], "#6a5058", .4), core=.1, ink=ink * .5, R=rc * .15)
            return rast(shp)

        cen = self.W((0, HD * .7, -.05))
        sh_ = mix(cc["shell"], "#2a1c2c", .36)
        form(pl, flange, mix(cc["shell"], cc["leg"], .3), light=Lc, shade=sh_, core=.05, grad=.8, bounce=mix(cc["shell"], "#e8b48a", .4),
             rim=RIM, rim_dir=rimdir(cen), rim_px=max(4, rc * .04), spec=(.2 * gloss, 30), ink=ink, R=rc * .12)
        m = form(pl, hull(dpts_in), cc["shell"], light=Lc, shade=sh_, core=.0, grad=.85,
                 bounce=mix(cc["shell"], "#e8b48a", .4), bounce_k=.45, rim=RIM, rim_dir=rimdir(cen), rim_px=max(5, rc * .06),
                 spec=(.22 * gloss, 40), ink=ink * .45, ink_col=mix(cc["shell"], "#140c14", .7), R=rc * .55, smooth=.3)
        m = rast(shp)
        mm = m.full()
        # underside edge: pale band just inside the lower margin when seen from low/side
        if cam.facing(self.O, -self.ey) > -.2:
            pl.stroke(low[len(low) // 6: -len(low) // 6], max(2, rc * .04), max(2, rc * .04), cc["under"], alpha=.35, clip=mm, blur=1.5, taper=(.2, .2))
        if not detail: return m
        # mottling: soft blotches on the dome
        for _ in range(int(16 * detail)):
            x, z = r_.uniform(-.9, .9), r_.uniform(-.7, .55)
            if not inside(x, z): continue
            P = cam.pt(self.W((x, dome_h(x, z, HD), z))); rr = rc * r_.uniform(.06, .16)
            pl.multiply(ellipse(P[0], P[1], rr, rr * r_.uniform(.5, .9), r_.uniform(0, 180)), D.C(cc["mot"]), alpha=r_.uniform(.25, .5), blur=rr * .35, clip=mm)
        for _ in range(int(10 * detail)):
            x, z = r_.uniform(-.9, .9), r_.uniform(-.7, .55)
            if not inside(x, z): continue
            P = cam.pt(self.W((x, dome_h(x, z, HD), z))); rr = rc * r_.uniform(.04, .09)
            pl.add(ellipse(P[0], P[1], rr, rr * .7, r_.uniform(0, 180)), mix(cc["shell"], "#f4e2c0", .6), alpha=.22, blur=rr * .3, clip=mm)
        # grooves: the H of the gastric/cardiac regions + branchial arcs (dark trough, lit lip)
        def onshell(pts): return [cam.pt(self.W((x, dome_h(x, z, HD) + .005, z))) for x, z in pts]
        grooves = [[(-.24, .30), (-.15, .10), (-.12, -.12), (-.2, -.34)], [(.24, .30), (.15, .10), (.12, -.12), (.2, -.34)],
                   [(-.13, -.05), (0, -.09), (.13, -.05)], [(-.4, .18), (-.55, -.05), (-.62, -.3)], [(.4, .18), (.55, -.05), (.62, -.3)],
                   [(-.06, .5), (0, .36), (.06, .5)]]
        gw = max(2, rc * .022)
        for gpts in grooves:
            sp = onshell(gpts)
            pl.stroke(sp, gw * 1.6, gw * .8, mix(cc["shell"], "#140c14", .6), alpha=.55, clip=mm, blur=gw * .35)
            pl.stroke([(a + gw * .9, b + gw * .9) for a, b in sp], gw, gw * .5, mix(cc["shell"], "#ffe8c8", .5), alpha=.35, clip=mm, blur=gw * .4)
        # granules (bumps): lit top, shadow below, on the parts of the dome facing us
        for _ in range(int(70 * detail)):
            x, z = r_.uniform(-.95, .95), r_.uniform(-.7, .58)
            if not inside(x * 1.06, z * 1.06): continue
            Pw = self.W((x, dome_h(x, z, HD), z)); nw = self.Wd(dome_n(x, z, HD))
            fac = cam.facing(Pw, nw)
            if fac < .15: continue
            P = cam.pt(Pw); rr = rc * r_.uniform(.012, .028) * (.5 + .5 * fac)
            if rr < 1.2: continue
            lx, ly = Lc[0], Lc[1]; nl = math.hypot(lx, ly) + 1e-6; lx, ly = lx / nl, ly / nl
            pl.flat(ellipse(P[0] - lx * rr * .45, P[1] - ly * rr * .45, rr, rr * .85), mix(cc["shell"], "#120a10", .45), alpha=.5, clip=mm)
            pl.flat(ellipse(P[0] + lx * rr * .2, P[1] + ly * rr * .2, rr * .75, rr * .65), mix(cc["shell"], "#fbe8c8", .22), alpha=.7, clip=mm)
        # the hero's mark: a pale scar slash across the right front of the shell + chipped edge
        if cc.get("scar"):
            sp = onshell([(.18, .34), (.36, .22), (.56, .06)])
            pl.stroke([(a + rc * .014, b + rc * .018) for a, b in sp], rc * .06, rc * .03, mix(cc["shell"], "#140c14", .45), alpha=.35, clip=mm, taper=(.2, .4), blur=1.5)
            pl.stroke(sp, rc * .085, rc * .045, "#f2e6cc", alpha=1.0, clip=mm, taper=(.12, .3))
            sp2 = onshell([(.30, .36), (.40, .30)])
            pl.stroke(sp2, rc * .05, rc * .02, "#f2e6cc", alpha=1.0, clip=mm, taper=(.1, .4))
        # wet highlights: a streak where the dome mirrors the light, and droplets
        best, bp = -9, None
        V = unit(cam.e - self.O); Lw_ = np.array([Lc[0], -Lc[1], -Lc[2]])
        Lworld = unit(Lw_[0] * cam.r + Lw_[1] * cam.u - Lw_[2] * cam.fwd)
        Hh = unit(Lworld + V)
        for x in np.linspace(-.8, .8, 17):
            for z in np.linspace(-.6, .5, 12):
                if not inside(x, z): continue
                d = self.Wd(dome_n(x, z, HD)) @ Hh
                if d > best: best, bp = d, (x, z)
        if bp is not None and gloss:
            x, z = bp
            sp = onshell([(x - .22, z + .02), (x, z + .06), (x + .2, z + .01)])
            pl.stroke(sp, rc * .06, rc * .02, "#fffaf0", alpha=.75 * gloss, clip=mm, blur=rc * .01, taper=(.35, .45))
            for _ in range(5):
                xx, zz = x + r_.uniform(-.5, .5), z + r_.uniform(-.4, .3)
                if not inside(xx, zz): continue
                P = cam.pt(self.W((xx, dome_h(xx, zz, HD), zz))); rr = rc * r_.uniform(.012, .022)
                pl.flat(ellipse(P[0], P[1], rr, rr), "#fffdf6", alpha=.85 * gloss, clip=mm)
        # front face (epistome + mouthparts) when the camera is in front
        if cam.facing(self.W((0, 0, .6)), self.ez) > .2:
            fpts = [cam.pt(self.W(p)) for p in [(-.2, -.02, .58), (.2, -.02, .58), (.17, -.2, .5), (0, -.24, .48), (-.17, -.2, .5)]]
            form(pl, spline(fpts, t=.6), mix(cc["under"], cc["shell"], .45), light=Lc, shade=mix(cc["shell"], "#2a1c2c", .4),
                 core=.2, ink=ink * .55, R=rc * .06)
            a0, a1 = cam.pt(self.W((-.07, -.06, .56))), cam.pt(self.W((-.07, -.2, .5)))
            b0, b1 = cam.pt(self.W((.07, -.06, .56))), cam.pt(self.W((.07, -.2, .5)))
            pl.stroke([a0, a1], ink * .5, ink * .3, INK, alpha=.7); pl.stroke([b0, b1], ink * .5, ink * .3, INK, alpha=.7)
        return m

    def _eyes(self, pl, cam, Lc, rimdir, ink):
        cc, s, e = self.c, self.s, self.eyes
        V = self.ez  # crab looks forward; the eye is drawn facing the camera (cartoon read)
        order = sorted((1, -1), key=lambda sg: -cam.depth(self.W((sg * .22, .3, .6))))
        for sg in order:
            dx, dy = e.get("stalk", (0, 0))
            B = self.W((sg * .2, .05, .57)); T = self.W((sg * (.27 + dx * .1), .40 + dy * .12, .70))
            pl_ = tube_path(cam, B, T, .045 * s, .04 * s)
            form(pl, pl_, mix(cc["shell"], cc["leg"], .5), light=Lc, shade=mix(cc["shell"], "#2a1c2c", .45), core=.1,
                 rim=RIM, rim_dir=rimdir(T), rim_px=3, ink=ink * .6, R=cam.rad(B, .04 * s))
            P = cam.pt(T); rb = cam.rad(T, .1 * s * e.get("size", 1.0))
            behind = cam.facing(T, self.ez) < -.55 and cam.facing(T, self.ey) < .35
            form(pl, ellipse(P[0], P[1], rb, rb * 1.05), cc["bulb"] if not behind else mix(cc["shell"], "#1a1218", .3), light=Lc,
                 shade=mix(cc["bulb"], "#6a5a68", .45), core=.15, rim=RIM, rim_dir=rimdir(T), rim_px=max(2, rb * .2),
                 ink=ink * .65, R=rb)
            if behind: continue
            lk = e.get("look", (0, 0)); lid = e.get("lid", .12); tilt = e.get("tilt", 0) * (-sg if True else 1)
            # which eye is screen-left: tilt sign so + = angry (inner ends down) on both eyes
            other = cam.pt(self.W((-sg * .27, .32, .66)))
            inner_left = other[0] < P[0]
            t_ = e.get("tilt", 0) * (1 if inner_left else -1)
            pr = e.get("pupil", 1.0)
            D.eye(pl, P[0] + lk[0] * rb * .12, P[1] + lk[1] * rb * .1, rb * .58 * pr, rb * .72 * pr, iris=e.get("iris", "#2a2018"),
                  look=lk, lid=lid, lid_tilt=t_, skin=cc["bulb"], lw=max(2, ink * .45))
            if e.get("glint", True):
                pl.flat(ellipse(P[0] - rb * .45, P[1] - rb * .55, rb * .16, rb * .12, -30), "#ffffff", alpha=.8)


def climb_legs(reach=1.0, push=1.0):
    """leg tips for a crab climbing 'forward' up a wall (the wall is the local floor y=-.42)"""
    out = []
    for side in (1, -1):
        tips = [(1.12, .7 + .6 * reach), (1.68, .5 * reach), (1.62, -.55 * push), (1.08, -1.25 * push)]
        for x, z in tips: out.append((side * x, -.42, z))
    return out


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
            if -.05 < z < .9:
                cxs = on_ball(hx, hy, r, 0, -6, yaw, pitch)[0]; out = 1 if x > cxs else -1
                ew, eh = r * .13 * (1 - z * .6), r * .2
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


# ====================================================================== bucket
def bucket_outside(pl, cx, top, rx, ry, h, light, rim_dir=None, ink=13, taper=.86, sun_side=-1, water=True, seed=0):
    """galvanised bucket seen from a little above: rolled rim, two pressed ribs, seam, wire bail with a wooden grip.
    returns dict(inside path, rim ellipse params, mouth clip)"""
    bot = top + h
    rxb = rx * taper; ryb = ry * taper
    body = spline([(cx - rx, top), (cx + rx, top), (cx + rxb, bot), (cx + rxb * .7, bot + ryb * .7), (cx, bot + ryb), (cx - rxb * .7, bot + ryb * .7), (cx - rxb, bot)], t=.5)
    body = D.path_union(poly([(cx - rx, top), (cx + rx, top), (cx + rxb, bot), (cx - rxb, bot)]), ellipse(cx, bot, rxb, ryb))
    env = ("#fde4bc", "#b9a6a4", "#5c5058")
    m = form(pl, body, "#a7acb2", light=light, shade="#5e5c68", core=-.1, grad=.6, env=env, rim="#ffd9a0", rim_dir=rim_dir, rim_px=12,
             spec=(.35, 20), ink=ink, R=rx * .9, ao=.7, ao_r=26)
    bm = m.full()
    # vertical sheen bands (cylinder): bright stripe toward the sun side, dark stripe beside it
    for fx, col, a, wv in [(sun_side * .62, "#fff3dc", .55, .10), (sun_side * .4, "#4a4652", .35, .14), (-sun_side * .55, "#e8dcd0", .25, .1)]:
        pl.stroke([(cx + fx * rx, top), (cx + fx * rxb, bot + ryb * .6)], rx * wv * 2, rxb * wv * 2, col, alpha=a, blur=rx * .05, clip=bm, taper=(0, 0))
    # zinc spangle mottle + rust/wet streaks
    mottle(pl, bm, (cx - rx, top, cx + rx, bot), "#6a6a74", n=14, r=(rx * .08, rx * .25), a=.25, seed=seed)
    r_ = np.random.default_rng(seed + 3)
    for _ in range(7):
        x = cx + r_.uniform(-.8, .8) * rx; y = top + r_.uniform(.05, .5) * h
        pl.stroke([(x, y), (x + r_.normal(0, 3), y + r_.uniform(.15, .4) * h)], 7, 2, "#3e4a56", alpha=.35, clip=bm, taper=(0, .5), blur=1.5)
        pl.stroke([(x + 3, y), (x + 3 + r_.normal(0, 3), y + r_.uniform(.1, .3) * h)], 3, 1, "#ffffff", alpha=.35, clip=bm, taper=(0, .5))
    for _ in range(3):
        x = cx + r_.uniform(-.7, .7) * rx; y = top + r_.uniform(.55, .9) * h
        pl.multiply(ellipse(x, y, rx * .07, rx * .12), (.78, .55, .4), alpha=.5, blur=4, clip=bm)
    # pressed ribs: lit ridge + dark groove following the ellipse front
    for t in (.3, .72):
        y = top + h * t; rr = rx + (rxb - rx) * t; ryy = ry + (ryb - ry) * t
        arc = [(cx + rr * math.cos(a_), y + ryy * math.sin(a_)) for a_ in np.linspace(math.pi * 1.02, -.02, 30)][::-1]
        arc = [(cx + rr * math.cos(a_), y + ryy * math.sin(a_)) for a_ in np.linspace(0, math.pi, 30)]
        pl.stroke(arc, 9, 9, "#3c3a46", alpha=.65, clip=bm, taper=(0, 0))
        pl.stroke([(x, y_ - 7) for x, y_ in arc], 6, 6, "#fff0d8", alpha=.6, clip=bm, taper=(0, 0))
    # the seam
    sx = cx - sun_side * rx * .25
    pl.stroke([(sx, top + 6), (sx * .98 + cx * .02, bot + ryb * .95)], 6, 6, "#4a4854", alpha=.55, clip=bm, taper=(0, 0))
    # inside: back wall in shade, water surface, rolled rim
    inner = ellipse(cx, top, rx * .95, ry * .9)
    form(pl, inner, "#6a6670", light=(0, 1, .2), shade="#36323e", core=.2, grad=.6, ink=0, R=ry)
    wy = top + ry * .35
    wat = D.path_and(ellipse(cx, wy, rx * .9, ry * .72), inner)
    if water:
        pl.grad(wat, [(0, "#2a3a44"), (.5, "#3e5660"), (1, "#7a8a86")], (cx, wy - ry), (cx, wy + ry))
        for k in range(4):   # sun glints on the water
            gx = cx + sun_side * rx * (.1 + .12 * k) + r_.normal(0, 6); gy = wy - ry * .2 + k * 5
            pl.stroke([(gx - 18, gy), (gx + 18, gy + 2)], 3, 3, "#fff2cc", alpha=.8, clip=rast(wat).full())
    rimshape = D.path_diff(ellipse(cx, top, rx * 1.04, ry * 1.08), ellipse(cx, top, rx * .93, ry * .86))
    form(pl, rimshape, "#c4c8cc", light=light, shade="#6a6874", env=("#fff0d0", "#c8b6b0", "#6a5e68"), core=.0, rim="#fff0c8",
         rim_dir=rim_dir, rim_px=4, spec=(.7, 26), ink=ink * .75, R=ry * .12)
    # wet highlights on the rim: bright dashes on the near lip toward the sun
    for a_ in np.linspace(.2, 2.9, 7):
        x, y = cx + rx * 1.0 * math.cos(a_ + math.pi) * -1, top + ry * .98 * math.sin(a_)
        pl.stroke([(x - 10, y), (x + 10, y + 1)], 4, 2, "#ffffff", alpha=.75, taper=(.3, .3))
    return dict(inner=inner, mouth=(cx, top, rx * .93, ry * .86), body=bm, water_y=wy)

def bail(pl, cx, top, rx, h, light, up=True, ink=10, rim_dir=None):
    """wire bail handle: ears on the rim, the wire arching over, wooden grip"""
    if up:
        pts = [(cx - rx * 1.02, top + 8), (cx - rx * .8, top - h * .55), (cx, top - h * .7), (cx + rx * .8, top - h * .55), (cx + rx * 1.02, top + 8)]
    else:
        pts = [(cx - rx * 1.02, top + 8), (cx - rx * .7, top + h * .25), (cx, top + h * .34), (cx + rx * .7, top + h * .25), (cx + rx * 1.02, top + 8)]
    pl.stroke(pts, 12, 12, INK, taper=(0, 0)); pl.stroke(pts, 6, 6, "#c8c6c8", taper=(0, 0))
    pl.stroke([(x, y - 2) for x, y in pts], 2, 2, "#fff6e0", alpha=.8, taper=(.1, .1))
    gx, gy = pts[2]
    form(pl, spline([(gx - 44, gy - 9), (gx + 44, gy - 9), (gx + 48, gy), (gx + 44, gy + 9), (gx - 44, gy + 9), (gx - 48, gy)], t=.6),
         "#8a5a36", light=light, shade="#4a2a20", core=.2, rim=RIM, rim_dir=rim_dir, rim_px=3, ink=ink, R=8)
    for sx in (-1, 1):
        form(pl, ellipse(cx + sx * rx * 1.0, top + 10, 12, 16), "#b8bcc2", light=light, shade="#5a5864", core=.1, ink=ink * .7, R=8)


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
class BucketInside:
    """inside of a galvanised bucket: axis y, radius R, floor 0, rim at Hb, water at Wy. Ray cast per pixel through cam.
    sun: world unit vector toward the sun. Returns layers (sky, wall, water) as Planes + masks."""
    def __init__(self, cam, R=15.0, Hb=30.0, Wy=6.0, sun=(0, .62, .78), seed=3):
        self.cam, self.R, self.Hb, self.Wy, self.sun, self.seed = cam, R, Hb, Wy, unit(sun), seed
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
        c = cam
        d = (c.fwd[None, None, :] + ((xx - c.cx) / c.f)[..., None] * c.r[None, None, :] - ((yy - c.cy) / c.f)[..., None] * c.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = c.e
        a = d[..., 0] ** 2 + d[..., 2] ** 2
        b = 2 * (e[0] * d[..., 0] + e[2] * d[..., 2])
        cc = e[0] ** 2 + e[2] ** 2 - R * R
        disc = np.maximum(b * b - 4 * a * cc, 0)
        t = (-b + np.sqrt(disc)) / (2 * a + 1e-12)
        P = e[None, None, :] + d * t[..., None]
        self.d, self.t, self.P = d, t, P
        tw = np.where(d[..., 1] < -1e-6, (Wy - e[1]) / np.minimum(d[..., 1], -1e-6), np.inf)
        self.water = (tw < t) & (tw > 0)
        Pw = e[None, None, :] + d * tw[..., None]
        self.Pw = Pw
        self.sky = (P[..., 1] > Hb) & ~self.water
        self.wall = ~self.sky & ~self.water

    def lit(self, P):
        """is a wall point in sun (the ray to the sun leaves through the opening)?"""
        S = self.sun; tt = (self.Hb - P[..., 1]) / max(S[1], 1e-6)
        Q = P + S[None, None, :] * tt[..., None]
        # and the inside face must turn toward the sun (a wall facing away from it is in its own shadow)
        rr = np.sqrt(P[..., 0] ** 2 + P[..., 2] ** 2) + 1e-6
        facing = (-(P[..., 0] * S[0] + P[..., 2] * S[2]) / rr) > .02
        return ((Q[..., 0] ** 2 + Q[..., 2] ** 2) < self.R ** 2 * .995) & facing

    def paint_wall(self, shadow="#6c6474", lit_col="#f0cf9e", env_sky="#ffd9a6", caustic=0.0):
        P = self.P; R = self.R; r_ = np.random.default_rng(self.seed)
        th = np.arctan2(P[..., 0], P[..., 2]); y = P[..., 1]
        # soft lit area (penumbra by blurring the hard test)
        L = self.lit(P).astype(np.float32)
        L = cv2.GaussianBlur(L, (0, 0), 6)
        base_sh = np.array(D.C(shadow), np.float32); base_lit = np.array(D.C(lit_col), np.float32)
        # vertical gradient: darker low (deep in the bucket), sky bounce high
        g = np.clip((y - self.Wy) / (self.Hb - self.Wy), 0, 1).astype(np.float32)[..., None]
        col = base_sh * (.62 + .5 * g) + np.array(D.C("#3a3444"), np.float32) * (1 - g) * .15
        # spangle: big soft patches in (theta, y)
        noise = np.zeros((64, 64), np.float32) + r_.random((64, 64)).astype(np.float32)
        noise = cv2.GaussianBlur(cv2.resize(noise, (256, 256)), (0, 0), 6)
        u = ((th / (2 * np.pi) + .5) * 255).astype(np.int32) % 256; v = (np.clip(y / self.Hb, 0, .999) * 255).astype(np.int32)
        sp = noise[v, u]; sp = (sp - sp.mean()) / (sp.std() + 1e-6)
        col = col * (1 + .07 * sp[..., None])
        # vertical wet streaks
        streak = np.zeros(256, np.float32); streak[r_.integers(0, 256, 40)] = r_.uniform(.4, 1, 40)
        streak = cv2.GaussianBlur(streak[None, :], (0, 0), 1.2)[0]
        st = streak[u] * np.clip(1 - np.abs(y - 18) / 14, 0, 1)
        col = col * (1 - .18 * st[..., None])
        # sun on the far wall + reflected sky on the wet metal near the top
        col = col * (1 - L[..., None]) + (base_lit * (1 + .05 * sp[..., None])) * L[..., None]
        col = col + np.array(D.C(env_sky), np.float32) * (g ** 3 * .22)
        # water-line stain band with a greenish tidemark
        band = np.exp(-((y - self.Wy - 1.6) / 1.4) ** 2)[..., None]
        col = col * (1 - band * .35) + np.array(D.C("#5a6a4a"), np.float32) * band * .2
        if caustic:
            # light bounced off the rippling water: thin bright wobbling cells, strongest just above the water
            a1 = th * 9 + np.sin(y * .9 + th * 4) * 1.3; a2 = y * 1.1 + np.sin(th * 13) * 1.1; a3 = (th * 6 - y * .7) + np.sin(y * .5) * 1.5
            c1 = np.abs(np.sin(a1)) ** .5; c2 = np.abs(np.sin(a2)) ** .5; c3 = np.abs(np.sin(a3)) ** .5
            net = cv2.GaussianBlur((np.clip(1 - np.minimum(np.minimum(c1, c2), c3) * 1.0, 0, 1) ** 2.5).astype(np.float32), (0, 0), 4.0)
            fade = np.exp(-np.clip(y - self.Wy, 0, None) / 5.0) * (y > self.Wy)
            col = col + np.array(D.C("#ffe0a8"), np.float32) * (net * fade * caustic)[..., None]
        img = np.clip(col, 0, 1).astype(np.float32)
        pl = Plane(); pl.rgb[:] = img * self.wall[..., None]; pl.a[:] = self.wall.astype(np.float32)
        self.wall_lit = L
        return pl

    def curve(self, y, th0=-np.pi, th1=np.pi, n=240, r=None):
        """screen points of the circle at height y on the wall (only those in front of the camera)"""
        r = r or self.R; out = []
        for t in np.linspace(th0, th1, n):
            P = v3(r * math.sin(t), y, r * math.cos(t))
            if self.cam.depth(P) > .5: out.append(self.cam.pt(P))
            else: out.append(None)
        return out

    def vline(self, th, y0, y1, n=40, r=None):
        r = r or self.R
        return [self.cam.pt(v3(r * math.sin(th), y, r * math.cos(th))) for y in np.linspace(y0, y1, n) if self.cam.depth(v3(r * math.sin(th), y, r * math.cos(th))) > .5]


# ====================================================================== the finish: one grade toward shot 18's values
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
