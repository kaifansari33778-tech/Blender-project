"""Artist B: the inside of the bucket, as a kit for the shot functions (shots_B.py).

World (crab_cast.Cam axes: x right, y up, z forward): the bucket axis is y, inner radius R, floor 0, water at WY, rim at HB.
Every shot builds its own camera; the set (sky ring, wall, rim, bail, water) is ray cast through it, the crabs are
crab_cast.Crab models painted for it (redrawn per camera, never warped).

A shot is baked once per drawing state into three kept images (build/cache_B):
  bg   - the set with its light (opaque), tone-curved
  act  - the actors (RGBA, straight alpha in the PNG), the same tone curve, so they can move a little per frame
  fx   - the light layer (glow, rays, bloom), drawn with SCREEN over everything
and tally marks / scratches are drawn per frame as skia strokes in the wall's perspective (they draw on).
The tone curve (black point + gammas, crab_cast.grade18's method) is fitted on the full key composite of each state.
"""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crab_cast as K
from crab_cast import D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit

W, H = 1080, 1920
R, HB, WY = 15.0, 30.0, 6.0
CACHE = os.path.join(HERE, "cache_B")
os.makedirs(CACHE, exist_ok=True)
KIT_V = "b3"                       # bump to rebake every shot (a change in crab_cast or this kit that shows)


# ------------------------------------------------------------------ geometry
def snap(T):
    T = np.array(T, float); rr = math.hypot(T[0], T[2]); T[0] *= R / rr; T[2] *= R / rr; return T


def on_wall(th, y, s, up=(0, 1, 0)):
    """crab frame on the inside wall at angle th (rad), height y: back (dorsal) toward the axis, front toward `up`"""
    n = v3(-math.sin(th), 0, -math.cos(th))
    ez = unit(np.asarray(up, float) - (np.asarray(up, float) @ n) * n)
    ex = np.cross(n, ez)
    P = v3(R * math.sin(th), y, R * math.cos(th)) + n * .42 * s
    return P, ex, n, ez


def on_water(x, z, s, face, y_off=.0):
    """crab frame sitting in the water at (x, z), facing the world direction `face` (projected flat)"""
    f = unit(v3(face[0], 0, face[2]))
    ey = v3(0, 1, 0); ex = unit(np.cross(ey, f))
    return v3(x, WY + .18 * s + y_off, z), ex, ey, f


def wallp(th, y, r=None):
    r = r or R; return v3(r * math.sin(th), y, r * math.cos(th))


def grab_hand(c, side, target, k=1.0, close=6):
    """set claw `side` of crab c so its closed fingers clamp the world point `target`"""
    sg = 1 if side == "R" else -1
    Bw = c.W((sg * .58, -.06, .42))
    d = unit(np.asarray(target) - Bw)
    H0 = np.asarray(target) - d * (.62 * .88 + .42 * .55) * c.s * k
    M = np.stack([c.ex, c.ey, c.ez]); dl = M @ d
    c.claws[side].update(world=H0, dir=tuple(dl), up=(0, 1, 0), open=close, k=k)


def sun_from_pixel(cam, sx, sy, dist=400.0):
    S = unit(cam.fwd + (sx - cam.cx) / cam.f * cam.r - (sy - cam.cy) / cam.f * cam.u)
    return S, cam.e + S * dist


# ------------------------------------------------------------------ palettes (the colour arc: hope -> rose -> dark ... dawn)
PAL = {
    "hope": dict(sky=[(0, "#fff4d6"), (.07, "#ffe2a8"), (.2, "#f6bb82"), (.42, "#d98c7c"), (.7, "#9a6a86"), (1, "#5e4a6e")],
                 clouds=[("#86607e", "#e0a690", "#5e4a70"), ("#9a6a84", "#f6bc96", "#6e5276"), ("#b07888", "#ffcc9c", "#86607e"), ("#c08890", "#ffdcae", "#a07084")],
                 wall_sh="#82707a", wall_lit="#f2d2a2", env="#ffd9a6", caustic=1.0, haze="#f0c6a0", rim="#ffd49a",
                 water=[(0, "#7a6a6a"), (.4, "#4e5a5c"), (1, "#34403f")], glint="#ffd49a", median=37, glow=(1, .96, .82), glow2=(1, .72, .45), rays=.45),
    "rose": dict(sky=[(0, "#ffe6d0"), (.06, "#ffc8a8"), (.18, "#f09a8c"), (.4, "#c8687c"), (.7, "#7e4a70"), (1, "#45325a")],
                 clouds=[("#6e4466", "#d0808a", "#4a3458"), ("#8a5470", "#e8968e", "#5e3e62"), ("#a0607a", "#f4aa98", "#704a6c"), ("#b07084", "#ffbca4", "#86566e")],
                 wall_sh="#6a5670", wall_lit="#e0a094", env="#f4b4a0", caustic=.7, haze="#d89aa0", rim="#ffb8a0",
                 water=[(0, "#6a5266"), (.4, "#3e4658"), (1, "#2a3040")], glint="#ffb8a0", median=33, glow=(1, .9, .82), glow2=(1, .6, .5), rays=.35),
    "dark": dict(sky=[(0, "#f8c8b4"), (.08, "#e89a90"), (.25, "#b0607a"), (.5, "#6a3c64"), (.8, "#3a2a4e"), (1, "#241c36")],
                 clouds=[("#4a3456", "#a06478", "#2e2440"), ("#5a3c5e", "#b87080", "#3a2c4a"), ("#6a4664", "#c87c86", "#463456"), ("#7a5068", "#d88a8c", "#523a5c")],
                 wall_sh="#4a3e5e", wall_lit="#a8707e", env="#c88a94", caustic=.35, haze="#8a6a86", rim="#f0a094",
                 water=[(0, "#4a3a4e"), (.4, "#2e2c38"), (1, "#1e1c26")], glint="#e89a90", glint_k=.35, median=26, glow=(1, .82, .76), glow2=(.9, .5, .5), rays=.2),
    "dawn": dict(sky=[(0, "#fffbea"), (.07, "#fff0c0"), (.2, "#ffd394"), (.42, "#f8b488"), (.7, "#e09a8c"), (1, "#a87e96")],
                 clouds=[("#b4848e", "#ffd8b0", "#8e6e8a"), ("#c2908e", "#ffe2b8", "#9c7890"), ("#d09c94", "#ffecc4", "#a88494"), ("#deac9c", "#fff2d2", "#b8909a")],
                 wall_sh="#a07e84", wall_lit="#ffdcb0", env="#ffe6c4", caustic=1.1, haze="#fcd8b0", rim="#fff0c8",
                 water=[(0, "#8a7468"), (.4, "#5e6462"), (1, "#3e4446")], glint="#fff0c8", median=40, glow=(1, .96, .86), glow2=(1, .76, .48), rays=.5),
}


# ------------------------------------------------------------------ set layers
def sky_plane(cam, sun_s, pal, seed=7, gulls=True):
    p = Plane()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - sun_s[0]) ** 2 + ((yy - sun_s[1]) * 1.15) ** 2)
    p.rgb[:] = D.ramp(np.clip(d / 1500, 0, 1), pal["sky"]); p.a[:] = 1
    cl = pal["clouds"]
    K.cloud_sky(p, sun_s, [(140, 85, 3) + cl[0], (300, 70, 3) + cl[1], (470, 56, 3) + cl[2], (620, 40, 3) + cl[3]], seed=seed)
    if gulls:
        for gx, gy, k in [(820, 300, 1.0), (900, 350, .7)]:
            p.stroke([(gx - 30 * k, gy), (gx - 12 * k, gy - 10 * k), (gx, gy + 2 * k), (gx + 12 * k, gy - 10 * k), (gx + 30 * k, gy)], 5 * k, 3 * k, "#4a3448", taper=(.3, .3))
    return p


def sky_plane_dir(cam, B, sun_w, pal, seed=7):
    """the sky seen through the opening when the camera looks up/down at odd angles: the gradient follows the angle to the sun"""
    p = Plane()
    S = unit(sun_w - cam.e)
    cosang = np.clip((B.d * S[None, None, :]).sum(-1), -1, 1).astype(np.float32)
    t = np.clip(np.arccos(cosang) / 1.6, 0, 1)
    p.rgb[:] = D.ramp(t, pal["sky"]); p.a[:] = 1
    return p


def rim_plane(B, cam, Lc, sun_s, pal, ink=13, thick=.6):
    p = Plane()
    path = skia.Path(); prev = None
    for t in np.linspace(-math.pi, math.pi, 300):
        P = v3((R + .15) * math.sin(t), HB + .25, (R + .15) * math.cos(t))
        if cam.depth(P) < 1: prev = None; continue
        q, r = np.array(cam.pt(P)), cam.rad(P, thick)
        if prev is not None and np.hypot(*(q - prev[0])) < 400:
            path.addPath(K.hull([prev[0] + prev[1] * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 6.28, 16)] +
                                [q + r * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 6.28, 16)]))
        prev = (q, r)
    m = rast(path)
    if m.a.max() < .1: return p
    sd = (sun_s[0] - 540, sun_s[1] - 960); n = math.hypot(*sd) + 1e-6; sd = (sd[0] / n, sd[1] / n, 0)
    K.form_m(p, m, "#9a9aa4", light=Lc, shade="#4e4a58", env=("#ffe8c0", "#a89aa4", "#3e3a48"), core=.1, rim=pal["rim"],
             rim_dir=sd, rim_px=10, spec=(.5, 24), ink=ink, R=18)
    return p


def wall_detail(B, cam, wall, seed=7, drips=True, rivet_th=(.62, -1.9, 2.6, -.4)):
    for y in (10.0, 21.0):
        c = [q for q in B.curve(y, n=360) if q is not None]
        c = [q for q in c if -300 < q[0] < 1380 and -400 < q[1] < 2300]
        if len(c) > 3:
            # split where the polyline jumps (behind the camera)
            segs, cur = [], [c[0]]
            for a, b in zip(c, c[1:]):
                if math.hypot(b[0] - a[0], b[1] - a[1]) > 200: segs.append(cur); cur = [b]
                else: cur.append(b)
            segs.append(cur)
            for sgm in segs:
                if len(sgm) < 3: continue
                wall.stroke(sgm, 16, 16, "#2e2a38", alpha=.55, blur=1.5, taper=(0, 0))
                wall.stroke([(x, yv + 11) for x, yv in sgm], 9, 9, "#c8b8b8", alpha=.35, blur=2, taper=(0, 0))
                wall.stroke([(x, yv - 9) for x, yv in sgm], 6, 6, "#1e1a26", alpha=.35, blur=3, taper=(0, 0))
    for th in rivet_th:
        v = B.vline(th, WY + 1.5, HB)
        if len(v) > 3:
            wall.stroke(v, 9, 7, "#2e2a38", alpha=.45, taper=(0, 0))
            wall.stroke([(x + 7, y) for x, y in v], 4, 3, "#d8c8c0", alpha=.3, taper=(0, 0))
            for y in np.linspace(WY + 3, HB - 2, 7):
                P = wallp(th + .03, y)
                if cam.depth(P) < 1: continue
                q = cam.pt(P); r = cam.rad(P, .22)
                if not (-50 < q[0] < W + 50 and -50 < q[1] < H + 50) or r < 1.5: continue
                form(wall, ellipse(q[0], q[1], r, r), "#8a8692", light=(0, -1, .5), shade="#3a3644", core=.1, spec=(.4, 20), ink=max(1.5, min(4, r * .3)), R=r)
    r_ = np.random.default_rng(seed)
    if drips:
        for _ in range(16):
            th = r_.uniform(-1.4, 1.4); y0 = r_.uniform(9, 29); Ld = r_.uniform(.4, 1.2)
            P0 = wallp(th, y0)
            if cam.depth(P0) < 7: continue
            a = cam.pt(P0); b = cam.pt(wallp(th, y0 - Ld)); w = cam.rad(P0, .16)
            wall.stroke([a, b], w * .6, w * 1.3, "#2a2634", alpha=.28, blur=1, taper=(.2, 0))
            wall.flat(ellipse(b[0], b[1] + w * .4, w * .7, w * .85), "#3a3442", alpha=.4)
            wall.flat(ellipse(b[0] - w * .2, b[1] + w * .1, w * .25, w * .3), "#fff0d8", alpha=.7)
    for _ in range(9):
        th = r_.uniform(-1.4, 1.4); y0 = r_.uniform(7, 26)
        P0 = wallp(th, y0)
        if cam.depth(P0) < 2: continue
        q = cam.pt(P0); rr = cam.rad(P0, r_.uniform(.4, 1.0))
        if rr > 400: continue
        wall.multiply(ellipse(q[0], q[1], rr, rr * .7, r_.uniform(0, 180)), (.82, .62, .5), alpha=.55, blur=rr * .35)
    for _ in range(34):
        th = r_.uniform(-1.4, 1.4); y0 = r_.uniform(7, 28); dth = r_.uniform(-.05, .05); dy = r_.uniform(-.8, .8)
        P0 = wallp(th, y0); P1 = wallp(th + dth, y0 + dy)
        if cam.depth(P0) < 2: continue
        a, b = cam.pt(P0), cam.pt(P1)
        wall.stroke([a, b], 2.5, 1, "#e8dcd8", alpha=.35, taper=(.3, .3))
        wall.stroke([(a[0] + 2, a[1] + 2), (b[0] + 2, b[1] + 2)], 2, 1, "#2a2434", alpha=.3, taper=(.3, .3))


def bail_plane(cam, Lc, sun_s, pal):
    p = Plane()
    pts = []
    for ph in np.linspace(0, math.pi, 60):
        P = v3((R + .3) * math.cos(ph), HB + 1.0 + 17 * math.sin(ph), 1.2 * math.sin(ph))
        if cam.depth(P) > 1: pts.append(cam.pt(P))
    if len(pts) < 3: return p
    sd = (sun_s[0] - 540, sun_s[1] - 960); n = math.hypot(*sd) + 1e-6; sd = (sd[0] / n, sd[1] / n, 0)
    p.stroke(pts, 15, 15, K.INK, taper=(0, 0)); p.stroke(pts, 8, 8, "#8a8894", taper=(0, 0))
    p.stroke([(x - 2, y - 3) for x, y in pts], 3, 3, "#ffe6c0", alpha=.8, taper=(.05, .05))
    gp = [cam.pt(v3(x, HB + 18.0, 1.2)) for x in np.linspace(-3.2, 3.2, 8)]
    w = cam.rad(v3(0, HB + 18, 1.2), .75)
    grip = D.taper_poly(gp, w * 2, w * 2, taper=(.12, .12))
    form(p, grip, "#7a4e34", light=Lc, shade="#3e2420", core=.2, rim=pal["rim"], rim_dir=sd, rim_px=6, ink=11, R=w)
    return p


def water_plane(B, cam, sun_s, pal, glint_x=None, spread=180.0, refl_k=.75, sky_ramp=None, sun_w=None, wall_col=None):
    """the water: a dark body colour, plus the bucket mirrored in it (reflected rays that leave through the opening show the
    bright sky ring, the rest the dim wall), Fresnel-weighted and broken up by ripples; a glint path under the sun."""
    p = Plane()
    m = B.water.astype(np.float32)
    if m.max() < .5: return p
    Pw = np.where(np.isfinite(B.Pw), B.Pw, 0.0)
    dist = np.hypot(Pw[..., 0], Pw[..., 2])
    ys = np.where(m.any(axis=1))[0]; y0, y1 = (ys[0], ys[-1]) if len(ys) else (0, H)
    yy = (np.arange(H, dtype=np.float32)[:, None] - y0) / max(1, (y1 - y0)) * np.ones((1, W), np.float32)
    col = D.ramp(np.clip(yy, 0, 1), pal["water"])
    rip, rip2 = _ripples(Pw[..., 0], Pw[..., 2])
    # reflection: direction mirrored in the surface, wobbled by the ripples
    d = B.d.copy(); d[..., 1] = -d[..., 1]
    d[..., 0] += rip * .035 + rip2 * .02; d[..., 2] += rip2 * .03
    d /= np.linalg.norm(d, axis=2, keepdims=True)
    a = d[..., 0] ** 2 + d[..., 2] ** 2; bq = 2 * (Pw[..., 0] * d[..., 0] + Pw[..., 2] * d[..., 2]); cc = Pw[..., 0] ** 2 + Pw[..., 2] ** 2 - R * R
    t = (-bq + np.sqrt(np.maximum(bq * bq - 4 * a * cc, 0))) / (2 * a + 1e-9)
    yh = Pw[..., 1] + d[..., 1] * t
    sky_hit = np.clip((yh - HB) / 1.2, 0, 1).astype(np.float32)
    if sun_w is not None:
        S = unit(np.asarray(sun_w) - cam.e); ang = np.arccos(np.clip((d * S[None, None, :]).sum(-1), -1, 1)).astype(np.float32)
        skyc = D.ramp(np.clip(ang / 1.6, 0, 1), sky_ramp or pal["sky"])
    else:
        skyc = np.broadcast_to(np.array(D.C(pal["sky"][2][1]), np.float32), (H, W, 3))
    wallc = np.array(D.C(wall_col or mix(pal["wall_sh"], "#000000", .35)), np.float32)
    # wall seen in the water gets darker the lower the hit (deep in the bucket)
    wv = np.clip((yh - WY) / (HB - WY), 0, 1)[..., None].astype(np.float32)
    reflc = skyc * sky_hit[..., None] + wallc * (.55 + .6 * wv) * (1 - sky_hit[..., None])
    cosi = np.clip(-B.d[..., 1], 0, 1).astype(np.float32)
    fres = (.04 + .96 * (1 - cosi) ** 5) * .6 + .25
    col = col * (1 - fres[..., None] * refl_k) + reflc * (fres[..., None] * refl_k)
    gx = sun_s[0] if glint_x is None else glint_x
    refl = np.exp(-((np.arange(W)[None, :] - gx) / spread) ** 2) * np.ones((H, 1))
    lines = np.clip(1 - np.abs(rip2) / .09, 0, 1) ** 1.5           # thin irregular bright lines (crests)
    glint = cv2.GaussianBlur((lines * refl).astype(np.float32), (0, 0), 1.6) * pal.get("glint_k", 1.0)
    col = col + np.array(D.C(pal["glint"]), np.float32) * (glint[..., None] * .7 + refl[..., None] * .06)
    edge = np.clip(1 - (R - dist) / 1.2, 0, 1)
    col = col * (1 - edge[..., None] * .5)
    p.rgb[:] = np.clip(col, 0, 1) * m[..., None]; p.a[:] = m
    return p


_NZ = None
def _ripples(x, z):
    """smooth noise in world (x, z): returns (wobble -1..1, a second field whose zero lines are the crests)"""
    global _NZ
    if _NZ is None:
        r = np.random.default_rng(11)
        a = cv2.resize(r.random((24, 24)).astype(np.float32), (512, 512), interpolation=cv2.INTER_CUBIC)
        b = cv2.resize(r.random((40, 40)).astype(np.float32), (512, 512), interpolation=cv2.INTER_CUBIC)
        a = cv2.GaussianBlur(a, (0, 0), 6); b = cv2.GaussianBlur(b, (0, 0), 4)
        a = (a - a.mean()) / (a.std() * 2.5); b = (b - b.mean()) / (b.std() * 2.5)
        _NZ = (np.clip(a, -1, 1).astype(np.float32), np.clip(b, -1, 1).astype(np.float32))
    u = ((x / 32 + .5) * 511).astype(np.float32) % 511; v = ((z / 32 + .5) * 511).astype(np.float32) % 511
    w = cv2.remap(_NZ[0], u, v, cv2.INTER_LINEAR); c = cv2.remap(_NZ[1], u * 1.0, v * 1.0, cv2.INTER_LINEAR)
    # stretch the crests across the view a little (wind lines)
    c2 = cv2.remap(_NZ[1], (u * 1.7) % 511, (v * .8 + 100) % 511, cv2.INTER_LINEAR)
    return w, (c + c2 * .6)


def ripple_rings(pl, cam, x, z, r_world, pal, n=2, alpha=.5):
    for k in range(n):
        rr = r_world * (1.25 + .45 * k)
        pts = [cam.pt(v3(x + rr * math.cos(a), WY + .02, z + rr * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 48)]
        pl.stroke(pts + [pts[0]], 4 - k, 3 - k, pal["glint"], alpha=alpha * (1 - .35 * k), taper=(0, 0))


def cut_at_water(pl, cam, crabs, scale=1.6, rx=1.25, rz=1.45, lift=.0):
    """crabs sitting in the water show only above the surface. For each crab the waterline is the ellipse where the plane
    y=WY cuts its body (radii rx*s across, rz*s along); per screen column the cut is the NEAR side of that ellipse projected
    (outside the ellipse's columns, the line through the crab's centre). Pixels below the cut are removed."""
    keep = np.ones((H, W), np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)
    for c in crabs:
        f = unit(v3(c.ez[0], 0, c.ez[2])); side = unit(np.cross(v3(0, 1, 0), f))
        O = v3(c.O[0], WY + lift, c.O[2])
        pts = np.array([cam.pt(O + side * rx * c.s * math.cos(a) + f * rz * c.s * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 180)])
        cut = np.full(W, np.nan, np.float32)
        for (x0, y0), (x1, y1) in zip(pts, np.roll(pts, -1, axis=0)):
            lo, hi = sorted((x0, x1)); i0, i1 = max(0, int(math.ceil(lo))), min(W - 1, int(math.floor(hi)))
            if i1 < i0: continue
            t = (xs[i0:i1 + 1] - x0) / ((x1 - x0) if abs(x1 - x0) > 1e-6 else 1e-6)
            yv = y0 + (y1 - y0) * t
            seg = cut[i0:i1 + 1]
            cut[i0:i1 + 1] = np.where(np.isnan(seg), yv, np.maximum(seg, yv))
        # outside: the far edge of the ellipse's horizontal line, flat
        q = cam.pt(O); span = cam.rad(O, c.s * scale) * 1.6
        wl = np.where(np.isnan(cut), q[1], cut)
        cols = np.abs(xs - q[0]) < max(span, (np.nanmax(pts[:, 0]) - np.nanmin(pts[:, 0])) * .5 + 40)
        mask = (yy > wl[None, :]) & cols[None, :]
        keep[mask] = 0
        c._waterline = [(float(x), float(y)) for x, y in zip(xs, wl) if cols[int(x)] and not np.isnan(cut[int(x)])][::4]
    pl.rgb *= keep[..., None]; pl.a *= keep
    # a bright wet line where each body meets the water, broken by small ripples
    for c in crabs:
        wlp = getattr(c, "_waterline", [])
        if len(wlp) > 3:
            kk = (pl.a[np.clip([int(y) - 3 for _, y in wlp], 0, H - 1), np.clip([int(x) for x, _ in wlp], 0, W - 1)] > .5)
            seg = []
            for (x, y), on in zip(wlp, kk):
                if on: seg.append((x, y - 1))
                elif len(seg) > 2: pl.stroke(seg, 5, 3, "#fff0d8", alpha=.75, taper=(.3, .3)); seg = []
                else: seg = []
            if len(seg) > 2: pl.stroke(seg, 5, 3, "#fff0d8", alpha=.75, taper=(.3, .3))
    return keep


# ------------------------------------------------------------------ tally marks and scratches (world polylines on the wall)
TALLY_TH = -.065                    # tally I sits where the hero scratches it in shot 10, just under his rim reach
MARKS = {
    "I":       [(TALLY_TH + .006, 23.15), (TALLY_TH - .003, 22.45)],
    "II":      [(TALLY_TH + .036, 27.35), (TALLY_TH + .027, 26.65)],
    "slide_a": [(TALLY_TH + .03, 22.2)] + [(TALLY_TH + .03 + .004 * math.sin(k * .9) + .0015 * k, 22.2 - k * .8) for k in range(1, 11)],
    "slide_b": [(TALLY_TH - .035, 21.9)] + [(TALLY_TH - .035 + .004 * math.sin(k * .8 + 1) - .001 * k, 21.9 - k * .78) for k in range(1, 11)],
    "pullerI": [(TALLY_TH - .1, 9.4), (TALLY_TH - .1, 7.9)],
}


def mark_screen(cam, name, n=24):
    pts = MARKS[name]
    out = []
    for (th0, y0), (th1, y1) in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, max(2, n // max(1, len(pts) - 1)), endpoint=False):
            P = wallp(th0 + (th1 - th0) * t, y0 + (y1 - y0) * t, R - .02)
            out.append((cam.pt(P), cam.rad(P, .11), cam.depth(P)))
    P = wallp(*pts[-1], R - .02); out.append((cam.pt(P), cam.rad(P, .11), cam.depth(P)))
    return [(q, r) for q, r, d in out if d > .5]


def draw_marks(c, marks, progress=None, scale=1.0, alpha=1.0):
    """per frame: scraped-metal marks. Tallies = one bold gouge (dark groove, bright scraped lip, chipped ends);
    slide marks = three thin claw tines side by side, a little ragged. progress = {name: 0..1} draws them on."""
    progress = progress or {}
    for name, pts in marks.items():
        p = progress.get(name, 1.0)
        if p <= 0 or len(pts) < 2: continue
        n = max(2, int(round(len(pts) * min(1, p))))
        sub = pts[:n]
        slide = name.startswith("slide")
        w = min(9.0 if slide else 9.0, max(3.5 if slide else 6.5, float(np.mean([r for _, r in sub])) * scale * (1.25 if slide else 1.0)))
        offs = [(-1.0, .95), (0, 1.1), (1.0, .85)] if slide else ([(-1.3, 1.0), (1.3, 1.0)] if name == "II" else [(0, 1.0)])
        if not slide:      # a tally reads at phone size: at least 120 px long on screen, grown about its middle
            P_ = np.array([q for q, _ in pts], float); cen = P_.mean(axis=0); Lf = np.hypot(*(P_[-1] - P_[0])) + 1e-6
            k_ = max(1.0, 120.0 / Lf)
            if k_ > 1: sub = [(tuple(cen + (np.array(q) - cen) * k_), r) for q, r in sub]
        q0 = np.array(sub[0][0]); q1 = np.array(sub[-1][0]); dv = q1 - q0; L = np.hypot(*dv) + 1e-6
        nv = np.array([-dv[1], dv[0]]) / L
        for k, (o, ww_) in enumerate(offs):
            rr = np.random.default_rng(hash(name) % 1000 + k)
            path = skia.Path()
            for i, (q, _) in enumerate(sub):
                j = rr.normal(0, .05) * w if slide else 0
                x, y = q[0] + nv[0] * (o * w * 2.2 + j), q[1] + nv[1] * (o * w * 2.2 + j)
                (path.moveTo if i == 0 else path.lineTo)(x, y)
            ww = w * (1.25 if slide else 2.0) * ww_
            lip = .55 if not slide else .45
            for col, wk, dx, dy, a in (("#1e1420", 1.55, 1.5, 2.5, .8), ("#4a3a48" if slide else "#2a1c24", 1.15, 0, 0, .9 if slide else 1.0),
                                       ("#fff6e8", lip, -.8, -.8, 1.0 if not slide else .75)) + ((("#fffdf6", .3, -1.6, -1.6, 1.0),) if not slide else ()):
                pnt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=ww * wk, StrokeCap=skia.Paint.kRound_Cap,
                                 StrokeJoin=skia.Paint.kRound_Join, Color=skia.Color4f(*D.C(col), a * alpha))
                c.save(); c.translate(dx, dy); c.drawPath(path, pnt); c.restore()
            if slide:       # where each tine bit in: a bright gouge start and a curl of scraped metal
                pnt = skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C("#fff6e8"), .9 * alpha))
                q = np.array(sub[0][0]) + nv * o * w * 2.2
                c.drawCircle(q[0], q[1], ww * .75, pnt)
                c.drawCircle(q[0] + nv[0] * w * .9 + 2, q[1] - w * .6, w * .32, pnt)
            if not slide:   # chips of bright metal at both ends
                pnt = skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C("#fff6e8"), .9 * alpha))
                for q in (sub[0][0], sub[-1][0]):
                    c.drawCircle(q[0] + w * .9, q[1] - w * .3, w * .45, pnt); c.drawCircle(q[0] - w * .7, q[1] + w * .5, w * .3, pnt)


# ------------------------------------------------------------------ the tone curve (grade18 as fitted parameters)
def tone_fit(img, median):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); gs = []
    for _ in range(3):
        m = np.median(K.Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); gs.append(g)
        if abs(np.median(K.Lstar(x)) - median) < 1.5: break
    return b, gs


def tone_apply(img, prm):
    b, gs = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    for g in gs:
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
    return x


# ------------------------------------------------------------------ light layer as a screen image
def screen_layer(sun_s, pal, light_mask=None, k_glow=1.0, base=None, bloom_k=.38, r1=110, r2=520, rays_len=.7):
    """the glow + rays (+ bloom from `base`) as one image G: final = 1 - (1 - img)(1 - G)"""
    one = np.zeros((H, W, 3), np.float32)
    g = D.glow(one, sun_s[0], sun_s[1], r1, pal["glow"], k=.95 * k_glow, falloff=1.5)
    g = D.glow(g, sun_s[0], sun_s[1], r2, pal["glow2"], k=.28 * k_glow)
    if light_mask is not None and pal["rays"] > 0:
        g = D.rays(g, sun_s, light_mask.astype(np.float32), k=pal["rays"], length=rays_len, tint=(1, .8, .55))
    if base is not None and bloom_k > 0:
        screened = 1 - (1 - base) * (1 - g)
        g = 1 - (1 - D.bloom(screened, thr=.8, k=bloom_k, tint=(1, .82, .6))) / np.clip(1 - base, 1e-3, None)
        g = np.clip(g, 0, 1)
    return g


# ------------------------------------------------------------------ baking and keeping
_MEM = {}

def _paths(key, names=()):
    return (os.path.join(CACHE, key + "_bg.png"), [os.path.join(CACHE, key + "_act_%s.png" % n) for n in names],
            os.path.join(CACHE, key + "_fx.png"), os.path.join(CACHE, key + "_meta.json"))


def bake_key(shot, state, ver):
    return "s%s_%s_%s" % (shot, hashlib.sha1(repr((state, ver, KIT_V)).encode()).hexdigest()[:10], state.replace("|", "-")[:40])


def _comp_group(planes, pal):
    acc = np.zeros((H, W, 3), np.float32); aa = np.zeros((H, W), np.float32)
    for pl, o in planes:
        rgb, a = pl.rgb.copy(), pl.a.copy()
        b = o.get("blur", 0)
        if b: rgb = cv2.GaussianBlur(rgb, (0, 0), b); a = cv2.GaussianBlur(a, (0, 0), b)
        h = o.get("haze", 0)
        if h:
            hc = np.array(D.C(o.get("haze_col", pal["haze"])), np.float32); rgb = rgb * (1 - h) + hc * a[..., None] * h
        acc = rgb + acc * (1 - a[..., None]); aa = a + aa * (1 - a)
    return acc, aa


def warm_darks(x, k):
    """push the shadows warm-neutral (Lab b up, a touch of red) - k 0..1; mid-tones and lights untouched"""
    if not k: return x
    L = D.lum(x)[..., None]; w = np.clip(1 - L / .45, 0, 1) ** 1.5 * k
    return np.clip(x + w * np.array([.07, .025, -.1], np.float32), 0, 1)


def finish_state(bg_planes, groups, sun_s, pal, light_mask_fn=None, median=None, vignette=.14, bloom_k=.38, k_glow=1.0, r1=110, r2=520,
                 rays_len=.7, extra_bg=None, prm=None, warm=0.0):
    """compose: bg planes -> bg image; each actor group -> RGBA; light layer G from the key composite. One tone curve is fitted
    on the key composite and applied to all. groups: list of (name, planes) back to front.
    Returns dict(bg=rgb, acts={name: (rgb, a)}, fx=rgb, key=final rgb)."""
    bg = D.compose(bg_planes)
    if extra_bg: bg = extra_bg(bg)
    comps = [(n, _comp_group(pls, pal)) for n, pls in groups]
    key = bg.copy(); occ = np.zeros((H, W), np.float32)
    for n, (acc, aa) in comps:
        key = acc + key * (1 - aa[..., None]); occ = aa + occ * (1 - aa)
    lm = light_mask_fn(occ) if light_mask_fn else None
    G = screen_layer(sun_s, pal, lm, k_glow=k_glow, base=key, bloom_k=bloom_k, r1=r1, r2=r2, rays_len=rays_len)
    final = 1 - (1 - key) * (1 - G)
    final = D.vignette(final, k=vignette, col=(.16, .1, .16))
    final = D.tone(final, black=.03, contrast=1.06, sat=.95)
    prm = prm if prm is not None else tone_fit(final, median or pal["median"])
    def through(x):
        x = D.tone(x, black=.03, contrast=1.06, sat=.95); return warm_darks(tone_apply(x, prm), warm)
    out = dict(bg=D.soften(through(D.vignette(bg, k=vignette, col=(.16, .1, .16))), .3, 1.0), acts={})
    for n, (acc, aa) in comps:
        straight = np.where(aa[..., None] > 1e-4, acc / np.clip(aa[..., None], 1e-4, None), 0)
        out["acts"][n] = (D.soften(through(D.vignette(straight, k=vignette, col=(.16, .1, .16))), .2, .8), aa)
    out["fx"] = np.clip(through(np.clip(G + .03, 0, 1)) - through(np.full((1, 1, 3), .03, np.float32)), 0, 1)
    out["key"] = D.soften(warm_darks(tone_apply(final, prm), warm), .3, 1.0)
    out["prm"] = prm
    return out


def save_state(key, res):
    names = [n for n in res["acts"]]
    pb, pas, pf, pm = _paths(key, names)
    cv2.imwrite(pb, cv2.cvtColor(D.to8(res["bg"]), cv2.COLOR_RGB2BGR))
    for (n, (rgb, a)), pa in zip(res["acts"].items(), pas):
        rgba = np.dstack([D.to8(rgb), (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)])
        cv2.imwrite(pa, cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
    cv2.imwrite(pf, cv2.cvtColor(D.to8(res["fx"]), cv2.COLOR_RGB2BGR))
    json.dump(dict(names=names), open(pm, "w"))


def _sk(path):
    img = skia.Image.open(path)
    sf = skia.Surface(img.width(), img.height()); sf.getCanvas().clear(0); sf.getCanvas().drawImage(img, 0, 0)
    return sf.makeImageSnapshot()


def _trim(img):
    a = np.frombuffer(img.tobytes(), dtype=np.uint8).reshape(img.height(), img.width(), 4)[:, :, 3]
    ys = np.where(a.any(axis=1))[0]; xs = np.where(a.any(axis=0))[0]
    if not len(xs): return None, (0, 0)
    l, t, r, b = int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1
    sub = img.makeSubset(skia.IRect.MakeLTRB(l, t, r, b))
    sf = skia.Surface(r - l, b - t); sf.getCanvas().clear(0); sf.getCanvas().drawImage(sub, 0, 0)
    return sf.makeImageSnapshot(), (l, t)


def kept(key, make):
    """dict(bg=img, acts={name: (img, (x, y))}, fx=img) for a baked state; make() bakes it (returns finish_state's dict) when missing"""
    if key in _MEM: return _MEM[key]
    pm = _paths(key)[3]
    if not os.path.exists(pm):
        save_state(key, make())
    names = json.load(open(pm))["names"]
    pb, pas, pf, _ = _paths(key, names)
    out = dict(bg=_sk(pb), acts={n: _trim(_sk(pa)) for n, pa in zip(names, pas)}, fx=_sk(pf), names=names)
    _MEM[key] = out; return out


LINEAR = skia.SamplingOptions(skia.FilterMode.kLinear)


def draw_state(c, L, offs=None, marks=None, marks_progress=None, alphas=None, xforms=None, fx_alpha=1.0, between=None, fx_under=False):
    """draw a kept state: bg, tally marks, `between` (per-frame extras under the actors), actor groups (each may be moved by
    offs[name] = (dx, dy), xforms[name](c), alphas[name]), then the light layer with SCREEN."""
    offs = offs or {}; alphas = alphas or {}; xforms = xforms or {}
    c.drawImage(L["bg"], 0, 0)
    if marks: draw_marks(c, marks, marks_progress)
    if between: between(c)
    if fx_under and fx_alpha > 0:      # the light behind the actors (they move far from where the light layer was baked)
        c.drawImage(L["fx"], 0, 0, LINEAR, skia.Paint(BlendMode=skia.BlendMode.kScreen, Alpha=int(255 * min(1, fx_alpha))))
    for n in L["names"]:
        img, at = L["acts"][n]
        if img is None: continue
        a = alphas.get(n, 1.0)
        if a <= 0: continue
        c.save()
        if n in xforms: xforms[n](c)
        dx, dy = offs.get(n, (0, 0)); c.translate(dx, dy)
        c.drawImage(img, at[0], at[1], LINEAR, skia.Paint(Alpha=int(255 * a)) if a < 1 else None)
        c.restore()
    if fx_alpha > 0 and not fx_under:
        c.drawImage(L["fx"], 0, 0, LINEAR, skia.Paint(BlendMode=skia.BlendMode.kScreen, Alpha=int(255 * min(1, fx_alpha))))
