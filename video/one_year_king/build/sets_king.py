"""sets_king.py - the painterly 3D sets of one_year_king (Artist A). numpy ray-casting + skia ink, the pit_v6 language:
believable perspective from a real pinhole camera, smooth light that follows each form from ONE source, sun only where its ray
really passes through an opening (windows), a hot band at the light's edge, ink on the main contours from the object-ID buffer
(rendered at 2x and reduced, so every line is clean and anti-aliased). Figures are NOT drawn here: they stay hard cel (cast_king).

Places
    hall(cam, time="gold"|"dawn", table=True)   the palace feast hall, the long table, the throne on its dais at the far end
    harbour(cam, ...)                            the stone quay, the boat, the sea and the island on the horizon at dawn
    island(cam, state="wild"|"built")            the same island: a dark tangled jungle, then farms, homes and a beach at sunrise
Every place returns a Plate: .rgb (H, W, 3 float 0..1), .depth (camera distance per pixel), .cam, and helpers to project
world points and to composite overlays with a depth test. World units are metres; y is up.
"""
import math
import numpy as np
import cv2
import skia

INK = np.array([42, 29, 31], np.float32) / 255.0
W, H = 1080, 1920


def hexf(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def norm(v):
    v = np.asarray(v, np.float64); return v / np.linalg.norm(v)


class Cam:
    """pinhole camera. yaw: degrees, >0 turns right (toward +x); pitch: degrees, >0 looks up. f: focal length in px."""
    def __init__(self, pos, yaw=0.0, pitch=0.0, f=1300.0, cx=W / 2, cy=H / 2, w=W, h=H):
        self.pos = np.array(pos, np.float64); self.f = f; self.cx = cx; self.cy = cy; self.w = w; self.h = h
        y, p = math.radians(yaw), math.radians(pitch)
        self.fwd = np.array([math.sin(y) * math.cos(p), math.sin(p), math.cos(y) * math.cos(p)])
        self.right = np.array([math.cos(y), 0.0, -math.sin(y)])
        self.up = np.cross(self.fwd, self.right)

    def project(self, P):
        d = np.asarray(P, np.float64) - self.pos
        z = d @ self.fwd
        return self.cx + self.f * (d @ self.right) / z, self.cy - self.f * (d @ self.up) / z, z

    def dist(self, P):
        return float(np.linalg.norm(np.asarray(P, np.float64) - self.pos))

    def scale_at(self, P, size):
        """screen px of a world length `size` seen at point P"""
        return size * self.f / ((np.asarray(P, np.float64) - self.pos) @ self.fwd)

    def rays(self, ss=2):
        ys, xs = np.mgrid[0:self.h * ss, 0:self.w * ss].astype(np.float32)
        u = (xs + .5) / ss - self.cx; v = (ys + .5) / ss - self.cy
        D = (self.fwd[None, None, :] * self.f + self.right[None, None, :] * u[..., None] - self.up[None, None, :] * v[..., None]).astype(np.float32)
        D /= np.linalg.norm(D, axis=2, keepdims=True)
        return D


class Tracer:
    """per-pixel ray casting against planes, axis boxes and vertical cylinders; keeps the nearest t, the object id, the normal"""
    def __init__(self, O, D):
        self.O = np.asarray(O, np.float32); self.D = D
        sh = D.shape[:2]
        self.T = np.full(sh, np.inf, np.float32); self.ID = np.zeros(sh, np.int32); self.N = np.zeros(D.shape, np.float32)
        self.names = {0: "sky"}

    def _take(self, t, oid, n):
        m = (t > 1e-3) & (t < self.T)
        self.T[m] = t[m]; self.ID[m] = oid
        if n.ndim == 1:
            self.N[m] = n
        else:
            self.N[m] = n[m]
        return m

    def plane(self, oid, axis, val, n, lo=None, hi=None):
        """plane coordinate[axis] == val; lo/hi bounds on the other two axes as {axis: (a, b)}"""
        d = self.D[..., axis]
        with np.errstate(divide="ignore", invalid="ignore"):
            t = (val - self.O[axis]) / d
        t = np.where(np.isfinite(t), t, np.inf).astype(np.float32)
        if lo:
            P = self.O[None, None, :] + self.D * t[..., None]
            ok = np.ones(t.shape, bool)
            for ax, (a, b) in lo.items():
                ok &= (P[..., ax] >= a) & (P[..., ax] <= b)
            t = np.where(ok, t, np.inf)
        return self._take(t, oid, np.array(n, np.float32))

    def box(self, oid, b0, b1):
        b0 = np.asarray(b0, np.float32); b1 = np.asarray(b1, np.float32)
        with np.errstate(divide="ignore", invalid="ignore"):
            inv = 1.0 / self.D
            t0 = (b0 - self.O) * inv; t1 = (b1 - self.O) * inv
        tmin = np.minimum(t0, t1); tmax = np.maximum(t0, t1)
        tn = np.nanmax(tmin, axis=2); tf = np.nanmin(tmax, axis=2)
        hit = (tn <= tf) & (tf > 0)
        t = np.where(hit, tn, np.inf).astype(np.float32)
        ax = np.argmax(tmin, axis=2)
        n = np.zeros(self.D.shape, np.float32)
        for a in range(3):
            s = -np.sign(self.D[..., a])
            n[..., a] = np.where(ax == a, s, 0)
        return self._take(t, oid, n)

    def cyl(self, oid, x0, z0, r, y0, y1):
        ox, oz = self.O[0] - x0, self.O[2] - z0
        dx, dz = self.D[..., 0], self.D[..., 2]
        a = dx * dx + dz * dz; b = 2 * (ox * dx + oz * dz); c = ox * ox + oz * oz - r * r
        disc = b * b - 4 * a * c
        with np.errstate(invalid="ignore", divide="ignore"):
            t = (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a)
        y = self.O[1] + self.D[..., 1] * t
        ok = (disc > 0) & (y >= y0) & (y <= y1)
        t = np.where(ok, t, np.inf).astype(np.float32)
        P = self.O[None, None, :] + self.D * t[..., None]
        n = np.stack([(P[..., 0] - x0) / r, np.zeros_like(t), (P[..., 2] - z0) / r], 2).astype(np.float32)
        return self._take(t, oid, n)

    def point(self):
        T = np.where(np.isfinite(self.T), self.T, 1e4)
        return self.O[None, None, :] + self.D * T[..., None]


def seg_hits_cyl(P, L, x0, z0, r, tmax):
    """does the ray P + s L (0 < s < tmax, per pixel) pass within r of the vertical axis (x0, z0)? -> bool"""
    ox, oz = P[..., 0] - x0, P[..., 2] - z0
    dx, dz = L[0], L[2]
    a = dx * dx + dz * dz + 1e-9
    s = np.clip(-(ox * dx + oz * dz) / a, 0, None)
    s = np.minimum(s, tmax)
    ex, ez = ox + dx * s, oz + dz * s
    return (ex * ex + ez * ez) < r * r


def ink_from_ids(ID, T, thick_near=9, thick_far=6, split=22.0, depth_jump=.07, extra=None):
    """ink mask (0..1) at the traced resolution: where the object id changes, or the depth jumps"""
    e = np.zeros(ID.shape, bool)
    e[:, 1:] |= ID[:, 1:] != ID[:, :-1]
    e[1:, :] |= ID[1:, :] != ID[:-1, :]
    Tf = np.where(np.isfinite(T), T, 1e4)
    r = np.abs(np.diff(Tf, axis=1)) / np.minimum(Tf[:, 1:], Tf[:, :-1])
    e[:, 1:] |= r > depth_jump
    r = np.abs(np.diff(Tf, axis=0)) / np.minimum(Tf[1:, :], Tf[:-1, :])
    e[1:, :] |= r > depth_jump
    if extra is not None:
        e |= extra
    e8 = e.astype(np.uint8)
    near = cv2.dilate(e8 * (Tf < split).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (thick_near, thick_near)))
    far = cv2.dilate(e8 * (Tf >= split).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (thick_far, thick_far)))
    return np.maximum(near, far).astype(np.float32)


class Plate:
    def __init__(self, rgb, depth, cam):
        self.rgb = rgb; self.depth = depth; self.cam = cam

    def overlay(self, draw_fn, depth=None, bias=0.0):
        """draw_fn(canvas) onto a transparent layer; composite where the overlay is nearer than the plate (single depth)"""
        surf = skia.Surface(self.cam.w, self.cam.h); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        draw_fn(c)
        a = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255.0
        alpha = a[..., 3:4]
        if depth is not None:
            vis = (self.depth > depth - bias).astype(np.float32)[..., None]
            alpha = alpha * vis
        rgb = a[..., :3]                  # skia's toarray gives UNpremultiplied colour: use it as is (dividing by alpha over-brightened)
        self.rgb = self.rgb * (1 - alpha) + rgb * alpha

    def screen(self, draw_fn, k=1.0):
        """a light shape: drawn with hard edges and screen-blended (behind figures: call before they go on)"""
        surf = skia.Surface(self.cam.w, self.cam.h); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        draw_fn(c)
        a = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255.0
        L = a[..., :3] * k
        self.rgb = 1 - (1 - self.rgb) * (1 - L)

    def image(self):
        rgba = np.concatenate([np.clip(self.rgb, 0, 1), np.ones(self.rgb.shape[:2] + (1,), np.float32)], 2)
        return skia.Image.fromarray((rgba * 255).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)


def finish(rgb_ss, ink_ss, ss, T_ss):
    rgb = rgb_ss * (1 - ink_ss[..., None]) + INK[None, None, :] * ink_ss[..., None]
    h, w = rgb.shape[0] // ss, rgb.shape[1] // ss
    out = cv2.resize(rgb, (w, h), interpolation=cv2.INTER_AREA)
    Tf = np.where(np.isfinite(T_ss), T_ss, 1e4)
    dep = Tf.reshape(h, ss, w, ss).min(axis=(1, 3))
    return out, dep


# =================================================================================================== skia helpers for overlays
def C(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def P_fill(col, a=255): return skia.Paint(AntiAlias=True, Color=C(col, a) if isinstance(col, str) else col)


def P_ink(w, col="#2a1d1f"):
    return skia.Paint(AntiAlias=True, Color=C(col), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join,
                      StrokeCap=skia.Paint.kRound_Cap)


def poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if closed:
        p.close()
    return p


def smooth(pts, closed=True, k=1 / 6):
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
    for i in (range(n) if closed else range(n - 1)):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        p.cubicTo(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k,
                  p2[1] - (p3[1] - p1[1]) * k, p2[0], p2[1])
    if closed:
        p.close()
    return p


def grad_fill(c, path, p0, p1, cols, pos=None):
    paint = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)],
                                                                             [C(x) for x in cols], pos))
    c.drawPath(path, paint)


def cel_shape(c, path, col, sh, light=(-.6, -.8), amt=10, ink=4.0, gloss=0.0):
    c.drawPath(path, P_fill(col))
    c.save(); c.clipPath(path, doAntiAlias=True)
    q = skia.Path(path); q.offset(light[0] * amt, light[1] * amt)
    d = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
    if d:
        c.drawPath(d, P_fill(sh))
    if gloss:
        b = path.getBounds()
        gx, gy = b.centerX() + light[0] * b.width() * .25, b.centerY() + light[1] * b.height() * .25
        c.drawOval(skia.Rect.MakeXYWH(gx - b.width() * .12 * gloss, gy - b.height() * .05 * gloss, b.width() * .24 * gloss,
                                      b.height() * .1 * gloss), P_fill("#ffffff", 220))
    c.restore()
    if ink:
        c.drawPath(path, P_ink(ink))


# =================================================================================================== the palace hall
HALL = dict(W=18.0, L=48.0, Hc=15.0, col_x=6.4, col_z=(4, 10, 16, 22, 28, 34, 40), col_r=.62, win_z=(7, 13, 19, 25, 31, 37, 44),
            win_w=2.6, win_y0=2.6, win_y1=9.6, carpet=1.35, dais_z=41.0, table=(-1.5, 1.5, 3.0, 33.0, .86))
TIMES = {
    "gold": dict(sun=norm((-1.0, .52, -.32)), sun_col=hexf("#ffcf8a") * 1.25, amb=hexf("#b48c8c"), amb_hi=hexf("#9a7486"),
                 sky_lo=hexf("#ffd49a"), sky_hi=hexf("#f08a6a"), glass=hexf("#ffe2a8")),
    "dawn": dict(sun=norm((-1.0, .3, -.28)), sun_col=hexf("#ffd2a0") * 1.25, amb=hexf("#a496b8"), amb_hi=hexf("#7e78a8"),
                 sky_lo=hexf("#ffd8b0"), sky_hi=hexf("#a8a0d8"), glass=hexf("#ffe8c8")),
}


def in_window(z, y, S, soft=.035):
    """1 inside an arched window opening (with its cross mullions), 0 on the wall"""
    out = np.zeros_like(z)
    w2 = S["win_w"] / 2
    for zc in S["win_z"]:
        dz = w2 - np.abs(z - zc)
        rect = np.minimum(dz, np.minimum(y - S["win_y0"], S["win_y1"] - y + 9))
        arch = w2 - np.sqrt((z - zc) ** 2 + (y - S["win_y1"]) ** 2)
        d = np.where(y > S["win_y1"], np.minimum(arch, dz), np.minimum(dz, y - S["win_y0"]))
        mull = np.minimum(np.abs(z - zc) - .07, np.abs(y - (S["win_y0"] + S["win_y1"]) * .5) - .07)
        mull = np.minimum(mull, np.abs(y - (S["win_y0"] + (S["win_y1"] - S["win_y0"]) * .22)) - .05)
        d = np.minimum(d, mull)
        out = np.maximum(out, sstep(-soft, soft, d))
    return out


def rose(xy_x, xy_y, cxy=(0.0, 10.2), R=3.0):
    """the round rose window over the throne: 1 glass, 0 stone tracery"""
    dx, dy = xy_x - cxy[0], xy_y - cxy[1]
    r = np.sqrt(dx * dx + dy * dy); a = np.arctan2(dy, dx)
    glass = (r < R) & (r > .5)
    spokes = np.abs(np.sin(a * 6)) * r < .13
    ring = np.abs(r - R * .62) < .09
    return (glass & ~spokes & ~ring).astype(np.float32), (r < R + .25)


def hall(cam, time="gold", table=True, ss=2, throne=True):
    S = HALL; TM = TIMES[time]
    Wd, Lz, Hc = S["W"] / 2, S["L"], S["Hc"]
    D = cam.rays(ss)
    tr = Tracer(cam.pos, D)
    ID_FLOOR, ID_CEIL, ID_LW, ID_RW, ID_FAR, ID_NEAR = 1, 2, 3, 4, 5, 6
    tr.plane(ID_FLOOR, 1, 0.0, (0, 1, 0)); tr.plane(ID_CEIL, 1, Hc, (0, -1, 0))
    tr.plane(ID_LW, 0, -Wd, (1, 0, 0)); tr.plane(ID_RW, 0, Wd, (-1, 0, 0))
    tr.plane(ID_FAR, 2, Lz, (0, 0, -1)); tr.plane(ID_NEAR, 2, -2.0, (0, 0, 1))
    cols = []
    k = 20
    for side in (-1, 1):
        for zc in S["col_z"]:
            x0 = side * S["col_x"]
            tr.cyl(k, x0, zc, S["col_r"], 0, Hc); cols.append((k, x0, zc)); k += 1
            tr.box(k, (x0 - .85, 0, zc - .85), (x0 + .85, .55, zc + .85)); k += 1          # plinth
            tr.box(k, (x0 - .82, Hc - 1.1, zc - .82), (x0 + .82, Hc - .5, zc + .82)); k += 1  # capital block
    # the dais: three steps up to the throne
    dz = S["dais_z"]
    for i in range(3):
        tr.box(60 + i, (-5.2 + i * .9, 0, dz + i * .9), (5.2 - i * .9, .35 * (i + 1), Lz))
    if throne:
        tz = Lz - 1.6
        tr.box(70, (-1.1, 1.05, tz - .6), (1.1, 1.75, tz + .7))       # seat
        tr.box(71, (-1.15, 1.05, tz + .55), (1.15, 4.6, tz + 1.0))    # tall back
        tr.box(72, (-1.45, 1.05, tz - .7), (-1.0, 2.35, tz + .8))     # arm L
        tr.box(73, (1.0, 1.05, tz - .7), (1.45, 2.35, tz + .8))       # arm R
    for i, zc in enumerate(S["col_z"]):                                   # ceiling beams across the hall over each column pair
        tr.box(90 + i, (-Wd, Hc - .8, zc - .32), (Wd, Hc, zc + .32))
    tr.box(89, (-Wd, Hc - .8, 0), (-Wd + .5, Hc, Lz)); tr.box(88, (Wd - .5, Hc - .8, 0), (Wd, Hc, Lz))
    if table:
        x0, x1, z0, z1, ty = S["table"]
        tr.box(80, (x0, 0, z0), (x1, ty, z1))
        tr.box(81, (x0 - .06, ty, z0 - .06), (x1 + .06, ty + .07, z1 + .06))     # the cloth top, a hair wider
    P = tr.point(); N = tr.N; ID = tr.ID
    sun = TM["sun"].astype(np.float32)
    # ---- sun through the windows: trace from P toward the sun to the left wall
    with np.errstate(divide="ignore", invalid="ignore"):
        tw = (-Wd - P[..., 0]) / sun[0]
    hy = P[..., 1] + sun[1] * tw; hz = P[..., 2] + sun[2] * tw
    lit = in_window(hz, hy, S, soft=.05) * (tw > 0.05)
    lit *= (ID != ID_LW)
    for (cid, x0, zc) in cols:                                         # columns cast the shafts' shadows
        lit *= ~seg_hits_cyl(P, sun, x0, zc, S["col_r"] * .98, tw)
    if table:
        x0, x1, z0, z1, ty = S["table"]
        with np.errstate(divide="ignore", invalid="ignore"):
            ttop = (ty - P[..., 1]) / sun[1]
        qx = P[..., 0] + sun[0] * ttop; qz = P[..., 2] + sun[2] * ttop
        under = (ttop > 0) & (qx > x0) & (qx < x1) & (qz > z0) & (qz < z1)
        lit *= ~under
    lam = np.clip((N * sun).sum(2), 0, 1)
    lam = np.clip(lam * 1.7 + .12, 0, 1) * (lam > 0)               # a storybook sun: low suns still paint bright patches
    sunlight = lit * lam
    # ---- albedo per surface
    alb = np.zeros(P.shape, np.float32)
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    fl = ID == ID_FLOOR
    tile = 1.5
    chk = ((np.floor(x / tile) + np.floor(z / tile)) % 2).astype(np.float32)
    marble_a, marble_b = hexf("#f0dcb8"), hexf("#c06a54")
    alb[fl] = (marble_a * (1 - chk[..., None]) + marble_b * chk[..., None])[fl]
    carpet = fl & (np.abs(x) < S["carpet"]) & (z < S["dais_z"] + .01)
    border = carpet & (np.abs(x) > S["carpet"] - .22)
    alb[carpet] = hexf("#a01f30"); alb[border] = hexf("#e2a83a")
    ID = ID.copy(); ID[carpet] = 7
    stone = hexf("#dcbf98")
    for wid in (ID_LW, ID_RW, ID_FAR, ID_NEAR):
        m = ID == wid
        # big ashlar courses: a slightly lighter/darker band every 1.1 m
        band = (np.floor(y / 1.1) % 2).astype(np.float32)[..., None] * .05
        alb[m] = (stone * (1 - band))[m]
    alb[ID == ID_CEIL] = hexf("#d8b8a0")
    for i in range(len(S["col_z"])):
        alb[ID == 90 + i] = hexf("#9a6448")
    alb[ID == 89] = hexf("#9a6448"); alb[ID == 88] = hexf("#9a6448")
    for (cid, x0, zc) in cols:
        alb[ID == cid] = hexf("#efdcbc"); alb[ID == cid + 1] = hexf("#d4b890"); alb[ID == cid + 2] = hexf("#e6c47a")
    for i in range(3):
        alb[ID == 60 + i] = hexf("#c46a4e") if i < 2 else hexf("#d8a85a")
    alb[ID == 70] = hexf("#b8243a"); alb[ID == 71] = hexf("#e0a836"); alb[ID == 72] = hexf("#e0a836"); alb[ID == 73] = hexf("#e0a836")
    alb[ID == 80] = hexf("#f1e9dc"); alb[ID == 81] = hexf("#f6f0e6")
    # ---- ambient: violet shade, darker up high, bounce near the floor; AO at walls and column feet
    hgt = np.clip(y / Hc, 0, 1)[..., None]
    amb = TM["amb"] * (1 - hgt) + TM["amb_hi"] * hgt
    ao = np.ones(y.shape, np.float32)
    ao *= 1 - .35 * np.exp(-np.minimum(Wd - np.abs(x), Lz - z) / 1.4) * fl
    for (cid, x0, zc) in cols:
        dd = np.sqrt((x - x0) ** 2 + (z - zc) ** 2) - .85
        ao *= 1 - .3 * np.exp(-np.maximum(dd, 0) / .5) * fl
    if table:
        x0, x1, z0, z1, ty = S["table"]
        ddx = np.maximum(np.maximum(x0 - x, x - x1), 0); ddz = np.maximum(np.maximum(z0 - z, z - z1), 0)
        ao *= 1 - .45 * np.exp(-np.sqrt(ddx ** 2 + ddz ** 2) / .35) * fl
    wall_bounce = (1 - .5 * hgt) * (ID != ID_FLOOR)[..., None]
    shade_k = (N[..., 1:2] * .25 + .75)                                   # up-facing a touch brighter (sky through windows)
    col = alb * (amb * 1.0 * shade_k + .1 * wall_bounce) * ao[..., None]
    low = np.exp(-np.clip(y, 0, None) / 2.5)[..., None] * (ID != ID_FLOOR)[..., None]   # warm bounce off the floor, low on walls
    col += alb * hexf("#c87850") * low * .22
    col += alb * TM["sun_col"] * sunlight[..., None] * .95
    edge = lit * (1 - lit) * 4 * lam                                       # a hot band along the shafts' edges
    col += TM["sun_col"] * edge[..., None] * .18
    # ---- window glass (left wall) and the rose window (far wall): the bright sky
    lw = ID == ID_LW
    g = in_window(z, y, S, soft=.01) * lw
    elev = np.clip(D[..., 1] * 1.6 + .25, 0, 1)[..., None]
    sky = TM["sky_lo"] * (1 - elev) + TM["sky_hi"] * elev
    sky = sky * .5 + TM["glass"] * .55
    col = col * (1 - g[..., None]) + sky * g[..., None]
    ID[(g > .5)] = 8
    far = ID == ID_FAR
    rg, rdisc = rose(x, y)
    rg = rg * far; rdisc = rdisc & far
    col[rdisc] = col[rdisc] * .7
    col = col * (1 - rg[..., None]) + (TM["glass"] * 1.05 - np.clip(np.sqrt(x ** 2 + (y - 10.2) ** 2) / 3, 0, 1)[..., None] * .18) * rg[..., None]
    ID[rg > .5] = 9
    # ---- polished floor: the windows mirrored in it, fading with distance from the wall
    Rd = D.copy(); Rd[..., 1] *= -1
    with np.errstate(divide="ignore", invalid="ignore"):
        trf = (-Wd - x) / Rd[..., 0]
    ry = y + Rd[..., 1] * trf; rz = z + Rd[..., 2] * trf
    refl = in_window(rz, ry, S, soft=.08) * (trf > 0) * fl * np.exp(-np.clip(trf, 0, 50) / 9.0) * (1 - carpet)
    col += TM["glass"] * refl[..., None] * .28
    # ---- ink: id edges + tile seams (thin) + ashlar courses (thin, far fainter)
    seam = fl & ~carpet & ((np.abs((x / tile) - np.round(x / tile)) * tile < .018 * tr.T ** .5) |
                           (np.abs((z / tile) - np.round(z / tile)) * tile < .018 * tr.T ** .5))
    col[seam] = col[seam] * .82
    ink = ink_from_ids(ID, tr.T, thick_near=9, thick_far=6)
    rgb, dep = finish(col, ink, ss, tr.T)
    pl = Plate(rgb, dep, cam)
    pl.S = S; pl.TM = TM; pl.time = time
    return pl


def hall_dressing(pl, banners=True, ribs=False, chand=True, shafts=False, food=True, candles=True):
    """vector dressing over the ray-cast hall: banners between the right columns, ceiling ribs, chandeliers, the throne's crest,
    the light shafts in the air (flat, hard-edged, screen-blended), the feast on the table"""
    cam = pl.cam; S = pl.S; TM = pl.TM
    Wd, Lz, Hc = S["W"] / 2, S["L"], S["Hc"]
    pr = cam.project
    if ribs:
        def rib_draw(c):
            for zc in S["col_z"]:
                pts = []
                for i in range(25):
                    t = i / 24; xx = -S["col_x"] + 2 * S["col_x"] * t
                    yy = Hc - 1.1 + 1.0 * math.sin(math.pi * t) * 0 + 0
                    pts.append((xx, Hc - .5, zc))
                a = pr((-S["col_x"], Hc - .55, zc)); b = pr((S["col_x"], Hc - .55, zc))
                if a[2] > .5 and b[2] > .5:
                    w = max(2.0, min(9.0, 140 / a[2]))
                    c.drawLine(a[0], a[1], b[0], b[1], P_ink(w * 2.2, "#4e3442")); c.drawLine(a[0], a[1], b[0], b[1], P_ink(w * .5))
        pl.overlay(rib_draw)
    if banners:
        for zc in [(S["col_z"][i] + S["col_z"][i + 1]) / 2 for i in range(len(S["col_z"]) - 1)]:
            x0 = Wd - .05
            top, bot, half = 11.6, 5.2, 1.15
            pts = [(x0, top, zc - half), (x0, top, zc + half), (x0, bot + .9, zc + half), (x0, bot, zc), (x0, bot + .9, zc - half)]
            sp = [pr(p) for p in pts]
            if min(q[2] for q in sp) < .6:
                continue
            d = min(q[2] for q in sp)
            def bdraw(c, sp=sp, zc=zc, d=d):
                path = poly([(q[0], q[1]) for q in sp])
                grad_fill(c, path, (sp[0][0], sp[0][1]), (sp[2][0], sp[3][1]), ["#c22a3c", "#8a1830"])
                cx_, cy_, _ = pr((x0, 9.0, zc)); s_ = cam.scale_at((x0, 9, zc), 1.0)
                cr = poly([(cx_ - .55 * s_ * .45, cy_ + .3 * s_), (cx_ - .55 * s_ * .45, cy_ - .25 * s_), (cx_ - .25 * s_ * .45, cy_),
                           (cx_, cy_ - .4 * s_), (cx_ + .25 * s_ * .45, cy_), (cx_ + .55 * s_ * .45, cy_ - .25 * s_),
                           (cx_ + .55 * s_ * .45, cy_ + .3 * s_)])
                c.drawPath(cr, P_fill("#f3c13c")); c.drawPath(cr, P_ink(max(1.5, 60 / d)))
                tb = poly([(q[0], q[1]) for q in sp[:2]] + [pr((x0, top - .35, zc + half))[:2], pr((x0, top - .35, zc - half))[:2]])
                c.drawPath(tb, P_fill("#e2a83a"))
                c.drawPath(path, P_ink(max(2.0, 120 / d)))
                a = pr((x0 - .02, top + .15, zc - half - .25)); b = pr((x0 - .02, top + .15, zc + half + .25))
                c.drawLine(a[0], a[1], b[0], b[1], P_ink(max(3, 180 / d), "#6a4a30")); c.drawLine(a[0], a[1], b[0], b[1], P_ink(max(1, 50 / d)))
            pl.overlay(bdraw, depth=d, bias=.3)
    if shafts:
        sun = TM["sun"]
        def sdraw(c):
            for zc in S["win_z"]:
                w2 = S["win_w"] / 2
                corners = [(-Wd, S["win_y0"], zc - w2), (-Wd, S["win_y0"], zc + w2), (-Wd, S["win_y1"] + w2, zc + w2), (-Wd, S["win_y1"] + w2, zc - w2)]
                floor = []
                for (px, py, pz) in corners:
                    t = py / sun[1]
                    floor.append((px - sun[0] * t, 0, pz - sun[2] * t))
                quad = [corners[0], corners[1], floor[1], floor[0]]
                quad2 = [corners[3], corners[2], floor[2], floor[3]]
                for q in (quad, quad2):
                    sp = [pr(p) for p in q]
                    if min(p[2] for p in sp) < .3:
                        continue
                    hull = cv2.convexHull(np.array([[p[0], p[1]] for p in sp], np.float32)).reshape(-1, 2)
                    c.drawPath(poly([tuple(p) for p in hull]), P_fill("#ffd8a0", 34))
        pl.screen(sdraw, 1.0)
    if chand:
        for zc in (10, 22, 34):
            def cdraw(c, zc=zc):
                p = pr((0, Hc - 4.2, zc)); s_ = cam.scale_at((0, Hc - 4.2, zc), 1.0)
                if p[2] < .5:
                    return
                top = pr((0, Hc, zc))
                c.drawLine(top[0], top[1], p[0], p[1], P_ink(max(1.5, s_ * .05)))
                ring = skia.Path(); ring.addOval(skia.Rect.MakeXYWH(p[0] - 1.6 * s_, p[1] - .25 * s_, 3.2 * s_, .5 * s_))
                c.drawPath(ring, P_ink(max(4, s_ * .22), "#2a1d1f")); c.drawPath(ring, P_ink(max(2, s_ * .12), "#e2a83a"))
                for i in range(8):
                    a = 2 * math.pi * i / 8
                    q = (p[0] + 1.6 * s_ * math.cos(a), p[1] + .25 * s_ * math.sin(a))
                    c.drawRect(skia.Rect.MakeXYWH(q[0] - .07 * s_, q[1] - .45 * s_, .14 * s_, .45 * s_), P_fill("#f6efe0"))
                    fl_ = smooth([(q[0], q[1] - .8 * s_), (q[0] + .09 * s_, q[1] - .55 * s_), (q[0], q[1] - .47 * s_), (q[0] - .09 * s_, q[1] - .55 * s_)], k=.2)
                    c.drawPath(fl_, P_fill("#ffd25a"))
            pl.overlay(cdraw, depth=cam.dist((0, Hc - 4.2, zc)) - 2)
    if pl.time and hasattr(pl, "S"):
        tz = Lz - 1.6
        def tdraw(c):
            p = pr((0, 4.95, tz + .78)); s_ = cam.scale_at((0, 4.9, tz + .8), 1.0)
            if p[2] < .5:
                return
            crest = smooth([(p[0] - .9 * s_, p[1] + .5 * s_), (p[0] - .7 * s_, p[1] - .3 * s_), (p[0], p[1] - .75 * s_), (p[0] + .7 * s_, p[1] - .3 * s_),
                            (p[0] + .9 * s_, p[1] + .5 * s_)], k=.18)
            cel_shape(c, crest, "#f3c13c", "#b8661c", amt=s_ * .12, ink=max(2, s_ * .06))
            cush = skia.Path(); q = pr((0, 3.0, tz + .5))
            cush.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(q[0] - .85 * s_, q[1] - 1.6 * s_, q[0] + .85 * s_, q[1] + .9 * s_), .3 * s_, .3 * s_))
            cel_shape(c, cush, "#b8243a", "#6e1428", amt=s_ * .2, ink=max(2, s_ * .06))
        pl.overlay(tdraw, depth=cam.dist((0, 3, tz)) - 1.2)
    return pl


def feast_items(pl, z_from=3.5, z_to=32.0, seed=2, skip_near=None):
    """the food down the long table: roasts, fruit piles, cakes, goblets, candles; each a small cel shape sized by distance"""
    cam = pl.cam; S = pl.S; x0, x1, z0, z1, ty = S["table"]
    rnd = np.random.default_rng(seed)
    items = []
    z = z_from
    while z < z_to:
        for side in (-.75, .75):
            kind = rnd.choice(["roast", "fruit", "cake", "goblet", "candle", "pie", "grapes"], p=[.16, .18, .1, .2, .12, .12, .12])
            items.append((cam.dist((side, ty, z)), side + rnd.uniform(-.2, .2), z + rnd.uniform(-.3, .3), kind))
        z += 1.25
    items.sort(key=lambda q: -q[0])
    def draw_item(c, x, z, kind):
        p = cam.project((x, ty + .02, z)); s_ = cam.scale_at((x, ty, z), 1.0)
        if p[2] < .4 or s_ < 3:
            return
        lw = max(1.4, min(7, s_ * .045))
        X_, Y_ = p[0], p[1]
        if kind == "roast":
            pl_ = skia.Path(); pl_.addOval(skia.Rect.MakeXYWH(X_ - .42 * s_, Y_ - .1 * s_, .84 * s_, .2 * s_))
            cel_shape(c, pl_, "#e8eef4", "#9aa4bc", amt=s_ * .05, ink=lw)
            body = smooth([(X_ - .3 * s_, Y_), (X_ - .26 * s_, Y_ - .22 * s_), (X_, Y_ - .3 * s_), (X_ + .3 * s_, Y_ - .2 * s_), (X_ + .32 * s_, Y_)], k=.18)
            cel_shape(c, body, "#c8742c", "#7e3a1a", amt=s_ * .09, ink=lw, gloss=1)
        elif kind in ("fruit", "grapes"):
            cols = ["#d8452e", "#e8b32e", "#7ab03a", "#8a3ab0"] if kind == "fruit" else ["#7a3a9a", "#8a4aaa", "#6a2a8a"]
            bowl = smooth([(X_ - .26 * s_, Y_ - .06 * s_), (X_ + .26 * s_, Y_ - .06 * s_), (X_ + .14 * s_, Y_ + .04 * s_), (X_ - .14 * s_, Y_ + .04 * s_)], k=.1)
            for j in range(6 if kind == "fruit" else 9):
                r = (.09 if kind == "fruit" else .055) * s_
                ox = (j % 3 - 1) * r * 1.4 + (j // 3) * r * .3; oy = -.08 * s_ - (j // 3) * r * 1.2
                q = skia.Path(); q.addCircle(X_ + ox, Y_ + oy, r)
                cel_shape(c, q, cols[j % len(cols)], "#4a2030", amt=r * .5, ink=lw * .8, gloss=.8)
            cel_shape(c, bowl, "#f3c13c", "#b8661c", amt=s_ * .03, ink=lw)
        elif kind == "cake":
            for k_, (w_, h_, col) in enumerate(((.26, .14, "#f4e6d4"), (.18, .12, "#f2c4cc"), (.1, .1, "#f4e6d4"))):
                yy = Y_ - sum(q[1] for q in ((.26, .14), (.18, .12), (.1, .1))[:k_]) * s_
                q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X_ - w_ * s_, yy - h_ * s_, X_ + w_ * s_, yy), .03 * s_, .03 * s_))
                cel_shape(c, q, col, "#b890a8", amt=s_ * .04, ink=lw)
            q = skia.Path(); q.addCircle(X_, Y_ - .4 * s_, .035 * s_); cel_shape(c, q, "#d8223a", "#7a1020", amt=2, ink=lw * .7)
        elif kind == "goblet":
            q = smooth([(X_ - .07 * s_, Y_ - .3 * s_), (X_ + .07 * s_, Y_ - .3 * s_), (X_ + .05 * s_, Y_ - .17 * s_), (X_ + .012 * s_, Y_ - .14 * s_),
                        (X_ + .012 * s_, Y_ - .02 * s_), (X_ + .05 * s_, Y_), (X_ - .05 * s_, Y_), (X_ - .012 * s_, Y_ - .02 * s_),
                        (X_ - .012 * s_, Y_ - .14 * s_), (X_ - .05 * s_, Y_ - .17 * s_)], k=.05)
            cel_shape(c, q, "#f3c13c", "#b8661c", amt=s_ * .03, ink=lw)
        elif kind == "candle":
            q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(X_ - .03 * s_, Y_ - .36 * s_, X_ + .03 * s_, Y_))
            cel_shape(c, q, "#f6efe0", "#c8bcc0", amt=s_ * .02, ink=lw * .7)
            f_ = smooth([(X_, Y_ - .52 * s_), (X_ + .035 * s_, Y_ - .42 * s_), (X_, Y_ - .37 * s_), (X_ - .035 * s_, Y_ - .42 * s_)], k=.2)
            c.drawPath(f_, P_fill("#ffd25a")); c.drawPath(f_, P_ink(lw * .6))
        elif kind == "pie":
            q = skia.Path(); q.addOval(skia.Rect.MakeXYWH(X_ - .2 * s_, Y_ - .12 * s_, .4 * s_, .14 * s_))
            cel_shape(c, q, "#e0a25a", "#9a5a2a", amt=s_ * .04, ink=lw)
    def fdraw(c):
        for d, x, z, kind in items:
            if skip_near is not None and z < skip_near:
                continue
            draw_item(c, x, z, kind)
    pl.overlay(fdraw)
    return pl


# =================================================================================================== outdoors: sky, sea, island
SKIES = {
    "dawn": dict(sun=norm((.55, .10, 1.0)), sun_col=hexf("#ffd6a0") * 1.25, zen=hexf("#6a6aa8"), mid=hexf("#d890a8"),
                 hor=hexf("#ffc890"), glow=hexf("#fff0c8"), amb=hexf("#8a7aa8"), sea=hexf("#3a5a8a"), sea_far=hexf("#e8a8a0"),
                 cloud=("#f4b4a4", "#a87898", "#fff0d8")),
    "sunrise": dict(sun=norm((-.6, .12, 1.0)), sun_col=hexf("#ffe0a8") * 1.1, zen=hexf("#7a8ad0"), mid=hexf("#f0b0b0"),
                    hor=hexf("#ffd8a0"), glow=hexf("#fff4d0"), amb=hexf("#8a98c0"), sea=hexf("#2f6a9a"), sea_far=hexf("#f0c0a0"),
                    cloud=("#ffd8c0", "#b08ab0", "#fff4e0")),
    # round 2: a true sunrise behind the island - gold at the horizon, peach, pink overhead; warm pink ambient so the backlit land reads
    "sunrise2": dict(sun=norm((.42, .19, 1.0)), sun_col=hexf("#ffe2a8") * 1.15, zen=hexf("#ffb890"), mid=hexf("#ffd29c"),
                     hor=hexf("#ffe6a4"), glow=hexf("#fff8dc"), amb=hexf("#e0b0b4"), sea=hexf("#5a6aa8"), sea_far=hexf("#ffd0a8"),
                     cloud=("#ffd8c4", "#d888a4", "#fff6e2")),
    # round 2: dusk over the wild island - a cold moon, violet-blue sky with a last ember line at the horizon
    "dusk": dict(sun=norm((-.42, .30, 1.0)), sun_col=hexf("#b8c8f0") * .75, zen=hexf("#1e2244"), mid=hexf("#3e3a6a"),
                 hor=hexf("#a8687a"), glow=hexf("#e8ecff"), amb=hexf("#48507a"), sea=hexf("#1a2440"), sea_far=hexf("#5a4a6a"),
                 cloud=("#5a5a86", "#2e2e52", "#c8d0f0")),
    "gloom": dict(sun=norm((.3, .16, 1.0)), sun_col=hexf("#e8b088") * .9, zen=hexf("#3e3e6a"), mid=hexf("#7a6a8a"),
                  hor=hexf("#c89a8a"), glow=hexf("#f0d0b0"), amb=hexf("#5a5a7a"), sea=hexf("#2a3e5a"), sea_far=hexf("#9a8a9a"),
                  cloud=("#8a7a9a", "#4e4668", "#c8a8a8")),
}


def sky_col(D, SK):
    e = D[..., 1]
    t1 = sstep(-.05, .18, e)[..., None]; t2 = sstep(.12, .6, e)[..., None]
    col = SK["hor"] * (1 - t1) + SK["mid"] * t1
    col = col * (1 - t2) + SK["zen"] * t2
    cs = np.clip((D * SK["sun"].astype(np.float32)).sum(2), -1, 1)
    glow = np.exp(-(1 - cs) * 26)[..., None]
    col = col * (1 - .6 * glow) + SK["glow"] * .6 * glow
    return col.astype(np.float32), cs


def _remap(grid, gx, gy):
    """bilinear samples of grid at float pixel coords (1-D arrays)"""
    n = gx.size; w = 4096; rows = (n + w - 1) // w; pad = rows * w - n
    if n == 0:                                    # nothing to sample (e.g. no sea pixel in view): cv2.remap rejects an empty map
        return np.zeros((0,) + grid.shape[2:], np.float32)
    mx = np.concatenate([gx.astype(np.float32), np.zeros(pad, np.float32)]).reshape(rows, w)
    my = np.concatenate([gy.astype(np.float32), np.zeros(pad, np.float32)]).reshape(rows, w)
    out = cv2.remap(grid, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=-8.0)
    return out.reshape(rows * w, *grid.shape[2:])[:n]


class Island:
    """the one island (wild and built share the same ground): heightmap + painted ground map, world-placed at `at`"""
    EXT = 140.0

    def __init__(self, state="built", at=(0.0, 0.0), seed=5, res=1024, tex=4096):
        self.state = state; self.at = np.array(at, np.float64); self.res = res; self.tex = tex
        E = self.EXT
        g = np.linspace(-E, E, res, dtype=np.float32)
        X, Z = np.meshgrid(g, g)
        rnd = np.random.default_rng(seed)
        ang = np.arctan2(Z, X)
        r = np.sqrt(X ** 2 + Z ** 2)
        coast = 92 + 10 * np.sin(ang * 3 + .7) + 6 * np.sin(ang * 5 + 2.1) + 3 * np.sin(ang * 9)
        land = sstep(0, 1, (coast - r) / 34.0)
        h = (5.5 * land
             + 62 * np.exp(-(((X + 30) ** 2) + ((Z - 40) ** 2)) / (2 * 30 ** 2))
             + 40 * np.exp(-(((X - 40) ** 2) + ((Z - 46) ** 2)) / (2 * 24 ** 2))
             + 14 * np.exp(-(((X - 8) ** 2) + ((Z - 66) ** 2)) / (2 * 30 ** 2)))
        h = h * land - 3.5 * (1 - land) - .8
        # a gentle wave on the farmland slopes
        h += 1.2 * np.sin(X * .05 + 1) * np.sin(Z * .06) * land
        self.ground = h.astype(np.float32).copy()
        if state == "wild":
            # the jungle canopy: lumps of tree crowns everywhere above the beach
            can = np.zeros_like(h)
            for _ in range(2600):
                cx, cz = rnd.uniform(-E, E, 2); rr = rnd.uniform(3, 8)
                can = np.maximum(can, np.clip(1 - ((X - cx) ** 2 + (Z - cz) ** 2) / rr ** 2, 0, 1) ** .5 * rnd.uniform(6, 13))
            veg = sstep(1.6, 3.2, self.ground)
            h = h + can * veg
        else:
            can = np.zeros_like(h)
            groves = [(-60, 60, 22), (70, 70, 20), (-20, 95, 26), (60, 10, 10)]
            for gx_, gz_, gr in groves:
                for _ in range(70):
                    cx, cz = gx_ + rnd.normal(0, gr * .5), gz_ + rnd.normal(0, gr * .5); rr = rnd.uniform(3, 5.5)
                    can = np.maximum(can, np.clip(1 - ((X - cx) ** 2 + (Z - cz) ** 2) / rr ** 2, 0, 1) ** .5 * rnd.uniform(5, 8))
            h = h + can * sstep(1.6, 3.2, self.ground)
            self.canopy = can
        self.h = h.astype(np.float32)
        self.hmax = float(h.max()) + .5
        gy_, gx_ = np.gradient(self.h, 2 * E / (res - 1))
        n = np.stack([-gx_, np.ones_like(gx_), -gy_], 2)
        self.n = (n / np.linalg.norm(n, axis=2, keepdims=True)).astype(np.float32)
        self.paint(rnd)

    # ---- the painted ground map (skia, in map pixels: +x right, +z DOWN the image)
    def m(self, x, z):
        return (x + self.EXT) / (2 * self.EXT) * self.tex, (z + self.EXT) / (2 * self.EXT) * self.tex

    def hat(self, x, z, ground=True):
        g = self.ground if ground else self.h
        gx = (x + self.EXT) / (2 * self.EXT) * (self.res - 1); gz = (z + self.EXT) / (2 * self.EXT) * (self.res - 1)
        return float(_remap(g, np.array([gx]), np.array([gz]))[0])

    def paint(self, rnd):
        T = self.tex
        surf = skia.Surface(T, T); c = surf.getCanvas()
        ids = skia.Surface(T, T); ci = ids.getCanvas(); ci.clear(skia.Color(0, 0, 0))
        k = T / (2 * self.EXT)
        # base: beach sand by height, grass/jungle above
        hg = cv2.resize(self.ground, (T, T), interpolation=cv2.INTER_LINEAR)
        base = np.zeros((T, T, 3), np.float32)
        sand, wet = hexf("#f0d8a8"), hexf("#c8a878")
        top = hexf("#7aa852") if self.state == "built" else hexf("#2e5a40")
        b1 = sstep(1.6, 2.4, hg)[..., None]; b0 = sstep(-1.0, -.2, hg)[..., None]
        base = wet * (1 - b0) + sand * b0
        base = base * (1 - b1) + top * b1
        img = (np.concatenate([base, np.ones((T, T, 1), np.float32)], 2) * 255).astype(np.uint8)
        c.drawImage(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), 0, 0)
        lw = 5
        if self.state == "wild":
            # tangled jungle floor: dark crown clumps, light crescents, dark gaps (painted, no ink: the shapes come from the lumps)
            for _ in range(5200):
                x, z = rnd.uniform(-self.EXT, self.EXT, 2)
                if self.hat(x, z) < 1.8:
                    continue
                X_, Z_ = self.m(x, z); rr = rnd.uniform(2.5, 7) * k
                col = ["#2a5a3c", "#346a44", "#24503a", "#3e7a4a", "#1e4434", "#4a6a3a"][rnd.integers(6)]
                c.drawCircle(X_, Z_, rr, P_fill(col))
                c.drawCircle(X_ - rr * .3, Z_ - rr * .3, rr * .55, P_fill("#5a9a56", 120))
                c.drawCircle(X_, Z_, rr, P_ink(2.5, "#16302a"))
            self.texmap = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32) / 255.0
            self.idmap = np.zeros((T, T), np.float32)
            return
        # ---- built: the farm country. Fields in a rotated grid on the gentle slopes, paths between, the village by the beach.
        fields = []
        fid = 1
        cols = ["#e0b850", "#6ea446", "#9cc062", "#a8744a", "#d0a648", "#5e9a46", "#bccc6e"]
        ang = math.radians(14)
        for i in range(-9, 10):
            for j in range(-9, 10):
                u, v = i * 15.0, j * 12.0
                x = u * math.cos(ang) - v * math.sin(ang); z = u * math.sin(ang) + v * math.cos(ang) - 10
                hh = self.hat(x, z)
                if not (3.0 < hh < (44 if getattr(self, "high_fields", True) else 22)) or self.hat(x, z, ground=False) - hh > .5:
                    continue
                w_, d_ = 14.0 - rnd.uniform(0, 2.5), 11.0 - rnd.uniform(0, 2)
                corners = []
                for (a, b) in ((-w_ / 2, -d_ / 2), (w_ / 2, -d_ / 2), (w_ / 2, d_ / 2), (-w_ / 2, d_ / 2)):
                    xx = x + a * math.cos(ang) - b * math.sin(ang); zz = z + a * math.sin(ang) + b * math.cos(ang)
                    corners.append(self.m(xx, zz))
                col = cols[rnd.integers(len(cols))]
                path = poly(corners)
                c.drawPath(path, P_fill(col))
                # crop rows
                c.save(); c.clipPath(path, doAntiAlias=True)
                dark = "#" + "".join("%02x" % int(int(col[1 + q * 2:3 + q * 2], 16) * .78) for q in range(3))
                for t in np.linspace(-.5, .5, 12 if col != "#a8d06a" else 7):
                    a0 = (x + (-w_ / 2) * math.cos(ang) - (t * d_) * math.sin(ang), z + (-w_ / 2) * math.sin(ang) + (t * d_) * math.cos(ang))
                    a1 = (x + (w_ / 2) * math.cos(ang) - (t * d_) * math.sin(ang), z + (w_ / 2) * math.sin(ang) + (t * d_) * math.cos(ang))
                    p0, p1 = self.m(*a0), self.m(*a1)
                    c.drawLine(p0[0], p0[1], p1[0], p1[1], P_ink(9, dark))
                c.restore()
                ci.drawPath(path, skia.Paint(AntiAlias=False, Color=skia.Color(fid % 256, (fid * 37) % 256, 1)))
                fields.append((x, z, col)); fid += 1
        # terraces: low stone walls along the contours through the farmland (every 2.6 m of height)
        hs = cv2.resize(self.ground, (1024, 1024), interpolation=cv2.INTER_LINEAR)
        for lev in np.arange(4.0, 46.0, 2.6):
            cs_, _ = cv2.findContours((hs > lev).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
            for cn in cs_:
                if len(cn) < 12:
                    continue
                pts = [(float(p[0][0]) * T / 1024, float(p[0][1]) * T / 1024) for p in cn[::2]]
                pth = poly(pts, closed=True)
                c.drawPath(pth, P_ink(1.1 * k, "#6a5a3a")); c.drawPath(pth, P_ink(.62 * k, "#d8c49a"))
                ci.drawPath(pth, skia.Paint(AntiAlias=False, Color=skia.Color(240, 240, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=.5 * k))
        # paths: a winding track from the beach up through the fields to the hill
        track = [(10, -86), (6, -60), (-2, -36), (4, -12), (-6, 14), (-18, 34), (-28, 40)]
        tp = smooth([self.m(*p) for p in track], False)
        c.drawPath(tp, P_ink(2.6 * k, "#8a6a48")); c.drawPath(tp, P_ink(2.0 * k, "#ecd8a8"))
        ci.drawPath(tp, skia.Paint(AntiAlias=False, Color=skia.Color(250, 250, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=2.0 * k))
        self.track = track
        self.texmap = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32) / 255.0
        idm = ids.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)
        self.idmap = (idm[..., 0] + idm[..., 1] * 256).astype(np.float32)
        self.fields = fields

    def trace(self, tr, steps=240, tmax=2500.0):
        """ray-march the heightfield for every pixel; writes into tracer tr (ids 200 land, field ids from the map)"""
        O = tr.O.astype(np.float64); D = tr.D
        E = self.EXT; ax, az = self.at
        Df = D.reshape(-1, 3)
        n = Df.shape[0]
        # entry into the island's box
        b0 = np.array([ax - E, -6, az - E], np.float32); b1 = np.array([ax + E, self.hmax, az + E], np.float32)
        with np.errstate(divide="ignore", invalid="ignore"):
            inv = 1.0 / Df
            t0 = (b0 - O.astype(np.float32)) * inv; t1 = (b1 - O.astype(np.float32)) * inv
        tn = np.nanmax(np.minimum(t0, t1), 1); tf = np.nanmin(np.maximum(t0, t1), 1)
        Tcur = tr.T.reshape(-1)
        act = np.where((tn <= tf) & (tf > 0) & (np.maximum(tn, 0) < Tcur))[0]
        t = np.maximum(tn[act], .1).astype(np.float32); tend = np.minimum(tf[act], Tcur[act])
        res = self.res
        sc = (res - 1) / (2 * E)
        hit_t = np.full(n, np.inf, np.float32)
        prev = t.copy()
        for it in range(steps):
            if act.size == 0:
                break
            d = Df[act]
            P = O[None, :].astype(np.float32) + d * t[:, None]
            hh = _remap(self.h, (P[:, 0] - ax + E) * sc, (P[:, 2] - az + E) * sc)
            dy = P[:, 1] - hh
            hit = dy < 0
            if hit.any():
                # refine by bisection between prev and t
                lo, hi = prev[hit].copy(), t[hit].copy(); dd = d[hit]
                for _ in range(7):
                    mid = (lo + hi) * .5
                    Pm = O[None, :].astype(np.float32) + dd * mid[:, None]
                    hm = _remap(self.h, (Pm[:, 0] - ax + E) * sc, (Pm[:, 2] - az + E) * sc)
                    under = Pm[:, 1] < hm
                    hi = np.where(under, mid, hi); lo = np.where(under, lo, mid)
                hit_t[act[hit]] = hi
            keep = (~hit) & (t < tend)
            step = np.clip(dy * .45, .03 + t * .0015, 25)
            prev = t[keep]; t = (t + step)[keep]; act = act[keep]; tend = tend[keep]
        hit_t = hit_t.reshape(tr.T.shape)
        m = hit_t < tr.T
        P = tr.O[None, None, :] + tr.D * np.where(np.isfinite(hit_t), hit_t, 0)[..., None]
        gx = (P[..., 0][m] - ax + E) * sc; gz = (P[..., 2][m] - az + E) * sc
        nn = _remap(self.n, gx, gz)
        tk = self.tex / (2 * E)
        mx = (P[..., 0][m] - ax + E) * tk; mz = (P[..., 2][m] - az + E) * tk
        alb = _remap(self.texmap, mx, mz)
        fid = cv2.remap(self.idmap, mx.reshape(-1, 1).astype(np.float32)[:min(mx.size, 1)], mz.reshape(-1, 1).astype(np.float32)[:min(mx.size, 1)], cv2.INTER_NEAREST) if False else None
        ids = np.zeros(mx.size, np.float32)
        if self.state == "built":
            ix = np.clip(mx.astype(np.int32), 0, self.tex - 1); iz = np.clip(mz.astype(np.int32), 0, self.tex - 1)
            ids = self.idmap[iz, ix]
        hground = _remap(self.ground, gx, gz)
        canopy = (P[..., 1][m] - hground) > .6
        tr.T[m] = hit_t[m]; tr.N[m] = nn
        idv = np.where(ids > 0, 1000 + ids, 200).astype(np.int32)
        idv = np.where(canopy, 300, idv)
        tr.ID[m] = idv
        if not hasattr(tr, "alb"):
            tr.alb = np.zeros(tr.D.shape, np.float32)
            tr.canopy = np.zeros(tr.T.shape, bool)
        tr.alb[m] = alb
        cm = tr.canopy[m]; cm[:] = canopy; tr.canopy[m] = cm
        return m


def shade_outdoor(tr, SK, islands=(), sea=True, shadow_steps=48):
    """sky + sea + land shading for an outdoor tracer"""
    D = tr.D
    sky, cs = sky_col(D, SK)
    col = sky.copy()
    sun = SK["sun"].astype(np.float32)
    T = tr.T
    land = (tr.ID >= 200)
    P = tr.point()
    if land.any():
        N = tr.N[land]; alb = tr.alb[land]
        lam = np.clip((N * sun).sum(1), 0, 1)
        # cast shadows over the hills (march toward the sun)
        Pl = P[land]
        sh = np.ones(Pl.shape[0], np.float32)
        for isl in islands:
            E = isl.EXT; ax, az = isl.at; sc = (isl.res - 1) / (2 * E)
            s = np.full(Pl.shape[0], .6, np.float32)
            for i in range(shadow_steps):
                Q = Pl + sun[None, :] * s[:, None]
                hh = _remap(isl.h, (Q[:, 0] - ax + E) * sc, (Q[:, 2] - az + E) * sc)
                sh = np.minimum(sh, np.clip((Q[:, 1] - hh) / (.06 * s + .3) + .5, 0, 1))
                s = s * 1.12 + .4
        ambk = (.55 + .45 * N[:, 1])[:, None]
        canopy = tr.canopy[land][:, None]
        lit = (lam * sh)[:, None]
        c_ = alb * (SK["amb"] * ambk * 1.05 + SK["sun_col"] * lit * 1.0)
        c_ = c_ * np.where(canopy, .92, 1.0)
        # aerial: the far plane lighter and cooler, never a fog over near things
        dist = T[land][:, None]
        far = (1 - np.exp(-dist / 900.0)) * .65
        c_ = c_ * (1 - far) + SK["hor"] * far
        col[land] = c_
    if sea:
        with np.errstate(divide="ignore", invalid="ignore"):
            ts = -tr.O[1] / D[..., 1]
        sm = (D[..., 1] < 0) & (ts < T)
        ts_ = np.where(sm, ts, 0)
        Ps = tr.O[None, None, :] + D * ts_[..., None]
        R = D.copy(); R[..., 1] *= -1
        refl, rcs = sky_col(R, SK)
        fres = (.08 + .92 * (1 - np.abs(D[..., 1])) ** 6)[..., None]
        base = SK["sea"] * (1 - fres) + refl * fres
        dist = ts_[..., None]
        base = base * (1 - (1 - np.exp(-dist / 700)) * .5) + SK["sea_far"] * (1 - np.exp(-dist / 700)) * .5
        # painterly swell: soft bands following the world, fading far away
        x, z = Ps[..., 0], Ps[..., 2]
        wv = np.sin(z * .55 + np.sin(x * .21) * 1.6) * np.sin(x * .13 + z * .07)
        amp = np.exp(-dist[..., 0] / 120)
        base = base * (1 + (wv * .06 * amp)[..., None])
        # crisp wave dashes: short light strokes on the near water
        dash = (np.sin(z * 1.9 + np.sin(x * .7) * 2) > .93) & (np.sin(x * .9 + z * .3) > .2) & (dist[..., 0] < 90) & (dist[..., 0] > 14)
        base[dash] = base[dash] * .75 + hexf("#f4eadc") * .25
        # the sun's glitter path: hard-edged glints, not a glow
        rd = np.clip((R * sun).sum(2), -1, 1)
        g = (rd > .985 - .012 * (1 - np.exp(-dist[..., 0] / 300))) & (np.sin(z * 2.3 + np.sin(x * 1.3) * 3) > .55) & (dist[..., 0] > 22)
        base[g] = SK["glow"] * 1.05
        col[sm] = base[sm]
        tr.T = np.where(sm, ts_, T).astype(np.float32)
        tr.ID = np.where(sm, 1, tr.ID)
        # foam where the sea meets the island
        for isl in islands:
            E = isl.EXT; ax, az = isl.at; sc = (isl.res - 1) / (2 * E)
            idx = np.where(sm.reshape(-1))[0]
            Pf = Ps.reshape(-1, 3)[idx]
            hh = _remap(isl.ground, (Pf[:, 0] - ax + E) * sc, (Pf[:, 2] - az + E) * sc)
            fo = (hh > -.75) & (hh < 0.2)
            cf = col.reshape(-1, 3); cf[idx[fo]] = hexf("#f6f2ea") * .95
            col = cf.reshape(col.shape)
            idf = tr.ID.reshape(-1); idf[idx[fo]] = 2; tr.ID = idf.reshape(tr.ID.shape)
    return col


def cloud_path(cx, cy, w, h, seed=0, n=7):
    rnd = np.random.default_rng(seed)
    p = skia.Path()
    xs = np.linspace(cx - w * .42, cx + w * .42, n)
    for i, x in enumerate(xs):
        r = h * (.42 + .38 * math.sin(math.pi * (i + .5) / n)) * rnd.uniform(.8, 1.15)
        p.addCircle(x, cy - r * .55, r)
    base = skia.Path(); base.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - w * .5, cy - h * .35, cx + w * .5, cy + h * .02), h * .2, h * .2))
    out = base
    for q in [p]:
        out = skia.Op(out, q, skia.PathOp.kUnion_PathOp) or out
    cut = skia.Path(); cut.addRect(skia.Rect.MakeLTRB(cx - w, cy + h * .02, cx + w, cy + h * 2))
    return skia.Op(out, cut, skia.PathOp.kDifference_PathOp) or out


def draw_clouds(c, SK, clouds, sun_x):
    lit, shd, rim = SK["cloud"]
    for (cx, cy, w, h, seed) in clouds:
        p = cloud_path(cx, cy, w, h, seed)
        c.drawPath(p, P_fill(lit))
        c.save(); c.clipPath(p, doAntiAlias=True)
        q = skia.Path(p); q.offset(0, -h * .32)
        d = skia.Op(p, q, skia.PathOp.kDifference_PathOp)
        if d:
            c.drawPath(d, P_fill(shd))
        q2 = skia.Path(p); q2.offset(-6 if sun_x < cx else 6, 7)
        d2 = skia.Op(p, q2, skia.PathOp.kDifference_PathOp)
        if d2:
            c.drawPath(d2, P_fill(rim, 230))
        c.restore()
        c.drawPath(p, P_ink(max(3.0, h * .05)))


def sun_disc(c, x, y, r, col="#fff4d6"):
    c.drawCircle(x, y, r, P_fill(col)); c.drawCircle(x, y, r, P_ink(max(3, r * .05)))


def outdoor(cam, SK, islands=(), boxes=(), cyls=(), ss=2, clouds=(), sun_r=70, extra_ids=None, albedo=None):
    """one outdoor plate: islands (heightfields), boxes [(id, b0, b1, albedo_hex)], cyls [(id, x, z, r, y0, y1, albedo_hex)]"""
    D = cam.rays(ss)
    tr = Tracer(cam.pos, D)
    tr.alb = np.zeros(D.shape, np.float32); tr.canopy = np.zeros(tr.T.shape, bool)
    for (oid, b0, b1, a) in boxes:
        m = tr.box(oid, b0, b1)
    for (oid, x, z, r, y0, y1, a) in cyls:
        tr.cyl(oid, x, z, r, y0, y1)
    for isl in islands:
        isl.trace(tr)
    # albedo for boxes and cyls (ids < 200)
    for (oid, b0, b1, a) in boxes:
        tr.alb[tr.ID == oid] = hexf(a)
    for (oid, x, z, r, y0, y1, a) in cyls:
        tr.alb[tr.ID == oid] = hexf(a)
    ID0 = tr.ID.copy()
    tr.ID = np.where((ID0 > 0) & (ID0 < 200), ID0 + 0, ID0)
    # shade: built objects use the land path too (id >= 200 marks land) -> temporarily lift them
    lift = (ID0 > 2) & (ID0 < 200)
    tr.ID[lift] = ID0[lift] + 400
    col = shade_outdoor(tr, SK, islands)
    tr.ID[lift] = ID0[lift]
    # stone seams on boxes: thin courses in world space
    if albedo:
        albedo(tr, col)
    ink = ink_from_ids(tr.ID, tr.T, thick_near=9, thick_far=5, split=60.0, depth_jump=.09)
    rgb, dep = finish(col, ink, ss, tr.T)
    pl = Plate(rgb, dep, cam)
    pl.SK = SK
    sp = cam.project(cam.pos + SK["sun"] * 1000)
    pl.sun_px = sp
    def sky_bits(c):
        if sp[2] > 0:
            sun_disc(c, sp[0], sp[1], sun_r)
        draw_clouds(c, SK, clouds, sp[0])
    pl.overlay(sky_bits, depth=9.0e3)
    return pl


def house(c, cam, x, y, z, w=4.0, d=5.0, hgt=3.0, yaw=0.0, wall="#f2e6d0", roof="#c8503a", sun=(-.6, .1, 1.0), door=True,
          chimney=True, ink=None, detail=False, amb_k=.8):
    """a cottage: walls box + gabled roof, drawn as projected cel faces (only those facing the camera), painter-sorted"""
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    def W_(a, b, h):
        return (x + a * ca - b * sa, y + h, z + a * sa + b * ca)
    hw, hd = w / 2, d / 2
    rh = hgt + w * .45
    faces = []
    # walls
    quads = [((-hw, -hd), (hw, -hd)), ((hw, -hd), (hw, hd)), ((hw, hd), (-hw, hd)), ((-hw, hd), (-hw, -hd))]
    for (a0, b0), (a1, b1) in quads:
        pts = [W_(a0, b0, 0), W_(a1, b1, 0), W_(a1, b1, hgt), W_(a0, b0, hgt)]
        faces.append(("wall", pts, ((a0 + a1) / 2, (b0 + b1) / 2)))
    # gable triangles on the short sides (b = ±hd) and roof planes
    for sgn in (-1, 1):
        faces.append(("gable", [W_(-hw, sgn * hd, hgt), W_(hw, sgn * hd, hgt), W_(0, sgn * hd, rh)], (0, sgn * hd)))
    ov = .35
    for sgn in (-1, 1):
        faces.append(("roof", [W_(sgn * (hw + ov), -hd - ov, hgt - .25), W_(sgn * (hw + ov), hd + ov, hgt - .25), W_(0, hd + ov, rh), W_(0, -hd - ov, rh)], (sgn * hw, 0)))
    sun = norm(sun)
    drawn = []
    for kind, pts, (ca_, cb_) in faces:
        P = np.array(pts)
        cen = P.mean(0)
        e1, e2 = P[1] - P[0], P[2] - P[0]
        nrm = np.cross(e1, e2); nrm /= np.linalg.norm(nrm)
        out = cen - np.array([x, y + hgt * .5, z]); 
        if np.dot(nrm, out) < 0:
            nrm = -nrm
        if np.dot(nrm, cam.pos - cen) <= 0:
            continue
        sp = [cam.project(p) for p in pts]
        if min(q[2] for q in sp) < .3:
            continue
        drawn.append((cam.dist(cen), kind, sp, float(np.dot(nrm, sun)), pts))
    drawn.sort(key=lambda q: -q[0])
    s_ = cam.scale_at((x, y, z), 1.0)
    lw = ink if ink else max(1.6, min(6.0, s_ * .09))
    for dist, kind, sp, lam, pts in drawn:
        base = wall if kind in ("wall", "gable") else roof
        k = amb_k + .28 * max(0, lam)
        colr = "#" + "".join("%02x" % min(255, int(int(base[1 + i * 2:3 + i * 2], 16) * k)) for i in range(3))
        path = poly([(q[0], q[1]) for q in sp])
        c.drawPath(path, P_fill(colr))
        if kind == "roof":
            c.save(); c.clipPath(path, doAntiAlias=True)
            for t in np.linspace(.15, .9, 5):
                a = [pts[0][i] + (pts[3][i] - pts[0][i]) * t for i in range(3)]; b = [pts[1][i] + (pts[2][i] - pts[1][i]) * t for i in range(3)]
                pa, pb = cam.project(a), cam.project(b)
                c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * .45, "#7a2a22"))
            c.restore()
        if kind in ("wall", "gable") and detail:
            P = np.array(pts)
            def WQ(u, v):
                if kind == "gable":
                    return P[0] + (P[1] - P[0]) * u + (P[2] - (P[0] + P[1]) / 2) * v
                return P[0] + (P[1] - P[0]) * u + (P[3] - P[0]) * v
            c.save(); c.clipPath(path, doAntiAlias=True)
            if kind == "wall":                                       # a grey stone plinth course along the foot
                q = [cam.project(WQ(u, v)) for u, v in ((0, 0), (1, 0), (1, .2), (0, .2))]
                pp = poly([(a[0], a[1]) for a in q]); c.drawPath(pp, P_fill("#a89c98"))
                for u in np.linspace(.08, .92, 6):
                    a, b = cam.project(WQ(u, 0)), cam.project(WQ(u + .03, .2))
                    c.drawLine(a[0], a[1], b[0], b[1], P_ink(lw * .4, "#6a5e5e"))
                c.drawLine(*cam.project(WQ(0, .2))[:2], *cam.project(WQ(1, .2))[:2], P_ink(lw * .5))
            tim = "#6a4430"                                           # the timber frame: corner posts, a rail, braces
            segs = [((.02, .2), (.02, 1)), ((.98, .2), (.98, 1)), ((0, .6), (1, .6)), ((.02, .2), (.3, .6)), ((.98, .2), (.7, .6))] \
                if kind == "wall" else [((.5, 0), (.5, .95)), ((.15, .15), (.5, .7)), ((.85, .15), (.5, .7))]
            for (a, b) in segs:
                pa, pb = cam.project(WQ(*a)), cam.project(WQ(*b))
                c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * 1.5, tim))
            c.restore()
        if kind == "wall" and door:
            P = np.array(pts)
            for (u0, u1, v0, v1, colw) in ((.38, .62, 0, .62, "#7a4a2e"), (.1, .26, .45, .75, "#ffd27a" if detail else "#5a7aa8"),
                                           (.74, .9, .45, .75, "#ffd27a" if detail else "#5a7aa8")):
                q = [P[0] + (P[1] - P[0]) * u0 + (P[3] - P[0]) * v0, P[0] + (P[1] - P[0]) * u1 + (P[3] - P[0]) * v0,
                     P[0] + (P[1] - P[0]) * u1 + (P[3] - P[0]) * v1, P[0] + (P[1] - P[0]) * u0 + (P[3] - P[0]) * v1]
                qp = [cam.project(p) for p in q]
                pp = poly([(a[0], a[1]) for a in qp])
                c.drawPath(pp, P_fill(colw)); c.drawPath(pp, P_ink(lw * .6))
                if detail and colw == "#ffd27a":                      # mullion cross and a flower box under the warm window
                    m0, m1 = cam.project((q[0] + q[1]) / 2), cam.project((q[3] + q[2]) / 2)
                    c.drawLine(m0[0], m0[1], m1[0], m1[1], P_ink(lw * .45))
                    fb = [cam.project(p) for p in (q[0] + (q[0] - q[1]) * .1, q[1] + (q[1] - q[0]) * .1,
                                                   q[1] + (q[1] - q[0]) * .1 - (q[3] - q[0]) * .25, q[0] + (q[0] - q[1]) * .1 - (q[3] - q[0]) * .25)]
                    fpp = poly([(a[0], a[1]) for a in fb]); c.drawPath(fpp, P_fill("#8a5a3a")); c.drawPath(fpp, P_ink(lw * .5))
                    for t_ in (.2, .5, .8):
                        fp_ = cam.project(q[0] + (q[1] - q[0]) * t_ + (q[3] - q[0]) * .02)
                        c.drawCircle(fp_[0], fp_[1], max(1.5, lw * .55), P_fill(["#e8484a", "#f3c13c", "#e86aa0"][int(t_ * 3) % 3]))
        c.drawPath(path, P_ink(lw))
    if chimney:
        cx_, cy_, _ = cam.project(W_(hw * .5, 0, rh - .3))
        tp = cam.project(W_(hw * .5, 0, rh + .9))
        cw = s_ * .35
        q = poly([(cx_ - cw, cy_), (cx_ + cw, cy_), (tp[0] + cw, tp[1]), (tp[0] - cw, tp[1])])
        c.drawPath(q, P_fill("#a86a52")); c.drawPath(q, P_ink(lw))
        return (tp[0], tp[1], s_)
    return None


def garden(c, cam, x, y, z, w=9.0, d=7.0, yaw=0.0, seed=0, ink=None):
    """a kitchen garden in front of a cottage: green beds with rows of round plants, and a picket fence around it"""
    rnd = np.random.default_rng(seed)
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    W_ = lambda a, b, h=0.0: (x + a * ca - b * sa, y + h, z + a * sa + b * ca)
    s_ = cam.scale_at((x, y, z), 1.0); lw = ink if ink else max(1.4, min(5.0, s_ * .08))
    bed = [cam.project(W_(a, b)) for a, b in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
    if min(q[2] for q in bed) < .5:
        return
    c.drawPath(poly([(q[0], q[1]) for q in bed]), P_fill("#8aa850"))
    for j in range(4):
        b = -d / 2 + d * (j + .5) / 4
        for i in range(7):
            a = -w / 2 + w * (i + .5) / 7
            p = cam.project(W_(a, b, .1))
            r = max(1.6, s_ * .34)
            col = ["#4e8a3a", "#6aa84a", "#e8484a", "#f3c13c"][(j + i * (j % 2)) % 4 if j % 2 else j % 2]
            c.drawCircle(p[0], p[1] - r * .5, r, P_fill(col)); c.drawCircle(p[0], p[1] - r * .5, r, P_ink(lw * .45))
    # the picket fence: front and the two sides (the back is behind the house)
    for (a0, b0), (a1, b1) in (((-w / 2, -d / 2), (w / 2, -d / 2)), ((-w / 2, -d / 2), (-w / 2, d / 2)), ((w / 2, -d / 2), (w / 2, d / 2))):
        n = max(4, int(math.hypot(a1 - a0, b1 - b0) / .55))
        for h in (.45, .8):
            pa, pb = cam.project(W_(a0, b0, h)), cam.project(W_(a1, b1, h))
            c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * 1.3)); c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * .6, "#f0e4cc"))
        for i in range(n + 1):
            t = i / n
            a, b = a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
            if b0 == b1 == -d / 2 and abs(a) < .7:                   # the gate gap on the front side
                continue
            pa, pb = cam.project(W_(a, b, 0)), cam.project(W_(a, b, 1.0))
            c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * 1.5)); c.drawLine(pa[0], pa[1], pb[0], pb[1], P_ink(lw * .8, "#f4ead6"))


def island_plate(cam, state="built", sky=None, ss=2, clouds=None, sun_r=None):
    """THE island plate (round 2 entry point): state 'built' (sunrise behind it) or 'wild' (dusk). Returns (plate, SK, island).
    Dressing (village, jetty, jungle) is separate: see lookdev_king2.dress_built / dress_jungle."""
    SK = dict(SKIES[sky or ("sunrise2" if state == "built" else "dusk")])
    isl = Island(state)
    if clouds is None:
        clouds = [(190, 300, 420, 100, 21), (860, 170, 340, 84, 22), (640, 520, 280, 60, 23), (380, 120, 240, 52, 24)]
    pl = outdoor(cam, SK, islands=[isl], ss=ss, clouds=clouds, sun_r=(sun_r if sun_r is not None else (95 if state == "built" else 0)))
    return pl, SK, isl


def smoke(c, x, y, s_, n=4, seed=0):
    rnd = np.random.default_rng(seed)
    pts = []
    for i in range(n):
        r = s_ * (.22 + .1 * i)
        cx = x + s_ * (.55 * i * i * .5 + rnd.uniform(-.1, .1)); cy = y - s_ * (.6 * i + .25)
        pts.append((cx, cy, r))
    p = skia.Path()
    for cx, cy, r in pts:
        p.addCircle(cx, cy, r)
    p = skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp) or p
    c.drawPath(p, P_fill("#e8e0ec", 215)); c.drawPath(p, P_ink(max(1.2, s_ * .04), "#9a8aa0"))


def tree(c, cam, x, y, z, hgt=5.0, r=2.2, col="#5aa04a", sh="#2f6a3a", trunk="#8a5a3a", sun=(-.6, -.8), kind="round"):
    base = cam.project((x, y, z)); s_ = cam.scale_at((x, y, z), 1.0)
    if base[2] < .5:
        return
    top = cam.project((x, y + hgt, z))
    lw = max(1.5, min(6, s_ * .09))
    tw = max(2, s_ * .32)
    q = poly([(base[0] - tw, base[1]), (base[0] + tw, base[1]), (top[0] + tw * .6, top[1] + r * s_ * .6), (top[0] - tw * .6, top[1] + r * s_ * .6)])
    c.drawPath(q, P_fill(trunk)); c.drawPath(q, P_ink(lw))
    if kind == "palm":
        for i in range(7):
            a = math.radians(-160 + i * 30 + (i % 2) * 6)
            L = r * s_ * 1.6
            ex, ey = top[0] + math.cos(a) * L, top[1] + math.sin(a) * L * .6 + L * .35
            mx, my = top[0] + math.cos(a) * L * .5, top[1] - L * .18
            leaf = smooth([(top[0], top[1]), (mx, my - L * .1), (ex, ey), (mx, my + L * .12)], k=.2)
            c.drawPath(leaf, P_fill(col)); c.drawPath(leaf, P_ink(lw))
        return
    blob = skia.Path()
    for (dx, dy, rr) in ((0, -.2, 1.0), (-.55, .2, .72), (.55, .25, .75), (0, -.85, .7)):
        blob.addCircle(top[0] + dx * r * s_, top[1] + dy * r * s_, rr * r * s_)
    blob = skia.Op(blob, skia.Path(), skia.PathOp.kUnion_PathOp) or blob
    cel_shape(c, blob, col, sh, light=sun, amt=r * s_ * .45, ink=lw, gloss=.6)


def boat(c, cam, pos, yaw=0.0, L=5.2, B=1.7, sun=(-.6, -.8), hull="#8a5a3a", inner="#b88458", trim="#e0a83a", lantern=True,
         layer="all"):
    """a wooden rowing boat with a curled prow, projected from 3D. pos = water-line centre; yaw 0 = bow toward +z.
    layer: "back" (far inner wall + floor), "front" (near outer hull + trim), "all". Figures stand between back and front."""
    x0, y0, z0 = pos
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    def Wp(u, v, h):   # u along the boat (+bow), v across (+starboard), h up
        return (x0 + v * ca + u * sa, y0 + h, z0 - v * sa + u * ca)
    n = 28
    us = np.linspace(-L / 2, L / 2, n)
    half = lambda u: B / 2 * max(0.0, 1 - (abs(u) / (L / 2)) ** 2.2) ** .55
    sheer = lambda u: .62 + .32 * (abs(u) / (L / 2)) ** 3 + (.18 if u > 0 else 0) * (u / (L / 2)) ** 4
    keel = lambda u: -.12 + .3 * (abs(u) / (L / 2)) ** 2.5
    # which side faces the camera?
    side_n = np.array([ca, 0, -sa])
    s_near = 1 if np.dot(side_n, cam.pos - np.array(pos)) > 0 else -1
    P = lambda u, v, h: cam.project(Wp(u, v, h))[:2]
    gun_near = [P(u, s_near * half(u), sheer(u)) for u in us]
    gun_far = [P(u, -s_near * half(u), sheer(u)) for u in us]
    keel_l = [P(u, 0, keel(u)) for u in us]
    wl_near = [P(u, s_near * half(u) * .92, .02) for u in us]
    s_ = cam.scale_at(pos, 1.0); lw = max(2.0, min(8.0, s_ * .07))
    if layer in ("all", "back"):
        inside = poly(gun_near + gun_far[::-1])
        grad_fill(c, inside, gun_far[n // 2], gun_near[n // 2], [inner, "#6a3e2a"])
        c.save(); c.clipPath(inside, doAntiAlias=True)
        for k in range(1, 5):
            row = [P(u, -s_near * half(u) * (1 - k * .18), sheer(u) - k * .12) for u in us]
            c.drawPath(smooth(row, False), P_ink(lw * .45, "#5a3422"))
        for uu in (-L * .28, 0.0, L * .2):
            a = P(uu, -half(uu) * .98, sheer(uu) - .08); b = P(uu, half(uu) * .98, sheer(uu) - .08)
            seat = poly([a, b, (b[0], b[1] + s_ * .12), (a[0], a[1] + s_ * .12)])
            c.drawPath(seat, P_fill("#c8945e")); c.drawPath(seat, P_ink(lw * .7))
        c.restore()
        c.drawPath(inside, P_ink(lw))
    if layer in ("all", "front"):
        outer = poly(gun_near + keel_l[::-1])
        grad_fill(c, outer, gun_near[n // 2], keel_l[n // 2], [hull, "#4a2a22"])
        c.save(); c.clipPath(outer, doAntiAlias=True)
        for k in range(1, 4):
            row = [P(u, s_near * half(u) * (1 - k * .05), sheer(u) - k * (sheer(u) - keel(u)) / 4) for u in us]
            c.drawPath(smooth(row, False), P_ink(lw * .45, "#3a2018"))
        stripe = [P(u, s_near * half(u), sheer(u) - .1) for u in us] + [P(u, s_near * half(u) * .99, sheer(u) - .2) for u in us][::-1]
        c.drawPath(poly(stripe), P_fill(trim))
        c.restore()
        c.drawPath(outer, P_ink(lw))
        c.drawPath(smooth(gun_near, False), P_ink(lw * 2.4)); c.drawPath(smooth(gun_near, False), P_ink(lw * 1.0, "#c8945e"))
        # the curled prow post
        bx, by = P(L / 2, 0, sheer(L / 2) - .05)
        tip = P(L / 2 + .25, 0, sheer(L / 2) + .55)
        curl = smooth([(bx, by), (tip[0], tip[1]), (tip[0] - s_ * .18, tip[1] - s_ * .12), (tip[0] - s_ * .22, tip[1] + s_ * .05)], False)
        c.drawPath(curl, P_ink(lw * 3.2)); c.drawPath(curl, P_ink(lw * 1.6, trim))
        if lantern:
            st = P(-L / 2 + .3, 0, sheer(-L / 2) + .02); tp = P(-L / 2 + .2, 0, sheer(-L / 2) + 1.5)
            c.drawLine(st[0], st[1], tp[0], tp[1], P_ink(lw * 1.6)); c.drawLine(st[0], st[1], tp[0], tp[1], P_ink(lw * .7, "#8a5a3a"))
            lp = skia.Path(); lp.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(tp[0] - s_ * .1, tp[1] + s_ * .02, s_ * .2, s_ * .26), s_ * .04, s_ * .04))
            c.drawPath(lp, P_fill("#ffd87a")); c.drawPath(lp, P_ink(lw * .8))
        # a calm wake ring where the hull meets the water
        c.drawPath(smooth(wl_near, False), P_ink(lw * .8, "#e8eef4"))
    return dict(near=gun_near, scale=s_, stern=P(-L / 2 + .6, 0, sheer(0) - .1), bow=P(L / 2 - .7, 0, sheer(0) - .1),
                world=Wp)
