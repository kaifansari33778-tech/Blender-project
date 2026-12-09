"""cast_A.py - Artist A's helpers for crab_pulls (the pier: shots 1-7, 17, 19, 20, 38).

Built on build/crab_cast.py (Artist B's cast library, imported, never edited) and the approved lookdev frame 1
(../lookdev/frame1_fisherman.py: its world is re-made here with the sun, horizon and time of day as arguments).

  kept(name, fn)        a finished picture (float RGB) kept in memory and as a PNG in build/cache_A, keyed on the source of fn
                        and every cast_A function it calls (recursively) + crab_cast.py + depthlight.py
  World                 sky / far headland / sea / pier deck at any sun, horizon, vanishing point; gold (sunset) or dawn
  light_pass()          the shot-18 recipe light layer: sun glow (core masked by what stands in front), rays, haze band, bloom,
                        vignette, tone, grade18 (one grade, baked; see the note at GRADE_MEDIAN)
  CrabA                 crab_cast.Crab plus a real UNDERSIDE (sternum plates, abdomen flap, mouthparts, coxae) when seen from below
  air_legs(), rim_legs() leg-tip sets: running in the air (4 phases), standing on the bucket rim / stepping over
  fisherman / passer-by parts: heads (any yaw/pitch, any mouth), bodies per camera, arms, lid, mug, steam
"""
import os, sys, math, hashlib, inspect, glob
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import crab_cast as K
from crab_cast import D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit, INK

W, H = 1080, 1920
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
CACHE = os.path.join(HERE, "cache_A"); os.makedirs(CACHE, exist_ok=True)
RIMC = "#ffcf8a"
NAVY, BIB, CAP = "#34465e", "#b9862e", "#8e3e34"
COAT, COAT_SH, HAIR_PB = "#b4a07c", "#6a5a4c", "#5a3e2c"
VERSION = "A1"
# The lookdev frames end with grade18 (median L 36). build/grade.py then adds its 'neutral' curve on top (it darkens the bottom
# third a little). Until the Editor sets a crab mood for these shots we bake grade18 a touch lighter so the finished frame lands
# where lookdev frame 1 is.
GRADE_MEDIAN = 38.0


# ====================================================================== kept pictures
def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    for k in fn.__code__.co_consts:
        if inspect.iscode(k): names += list(k.co_names)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod:
            if o not in seen:
                seen.add(o)
                try: src += inspect.getsource(o)
                except Exception: pass
    return src

_LIB = []
def _libhash():
    if not _LIB:
        h = hashlib.sha1()
        for f in (K.__file__, D.__file__, os.path.abspath(__file__), os.path.join(HERE, "shots_A.py")):
            h.update(open(f, "rb").read())
        h.update(VERSION.encode())
        _LIB.append(h.hexdigest()[:10])
    return _LIB[0]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

_MEM = {}
def kept(name, fn, *extra):
    """fn() -> rgb (H,W,3) or (rgb, alpha); kept as a premultiplied skia image"""
    key = hashlib.sha1((name + _deep_src(fn) + _libhash() + repr(extra)).encode()).hexdigest()[:14]
    if key in _MEM: return _MEM[key]
    path = os.path.join(CACHE, "%s__%s.png" % (name, key))
    img = None
    if os.path.exists(path):
        try:
            img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
        except Exception: img = None
    if img is None:
        r = fn()
        rgb, a = r if isinstance(r, tuple) else (r, None)
        img = to_skia(rgb, a)
        for old in glob.glob(os.path.join(CACHE, "%s__*.png" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path + ".%d.tmp.png" % os.getpid()
        img.save(tmp, skia.kPNG); os.replace(tmp, path)
    _MEM[key] = img
    return img


def compose_rgba(planes):
    """D.compose over transparency (for sprites that move over a kept background): straight rgb + alpha"""
    rgb = np.zeros((H, W, 3), np.float32); A = np.zeros((H, W), np.float32)
    for pl, o in planes:
        r, a = pl.rgb.copy(), pl.a.copy()
        b = o.get("blur", 0)
        if b: r = cv2.GaussianBlur(r, (0, 0), b); a = cv2.GaussianBlur(a, (0, 0), b)
        hz = o.get("haze", 0)
        if hz: r = r * (1 - hz) + np.array(D.C(o.get("haze_col", "#f0c09c")), np.float32) * a[..., None] * hz
        rgb = r + rgb * (1 - a[..., None]); A = a + A * (1 - a)
    st = rgb / np.maximum(A[..., None], 1e-4)
    return np.clip(st, 0, 1), A


# ====================================================================== the light layer (shot-18 recipe)
def light_pass(img, sun, occ=None, sky=None, hor=None, glow_k=.95, wide=460, wide_k=.26, rays_k=.4, ray_len=.65, haze_y=None,
               bloom_k=.38, vig=.15, median=None, dawn=False, sun_r=90, ray_mask=None):
    """occ: alpha of everything standing in front of the sky (masks the sun core and the rays); sky: the sky Plane (rays come
    from its brightest part); hor: rays only above the horizon."""
    occ = np.zeros((H, W), np.float32) if occ is None else np.clip(occ, 0, 1)
    tint_core = (1, .97, .88) if dawn else (1, .96, .82)
    tint_wide = (1, .82, .55) if dawn else (1, .72, .45)
    core = D.glow(np.zeros_like(img), sun[0], sun[1], sun_r, tint_core, k=glow_k, falloff=1.5)
    img = img + core * (1 - .8 * occ[..., None])
    img = D.glow(img, sun[0], sun[1], wide, tint_wide, k=wide_k)
    if rays_k:
        if ray_mask is None:
            src = D.lum(sky.straight()) if sky is not None else np.ones((H, W), np.float32)
            lm = np.clip((src - .8) * 4, 0, 1) * (1 - occ)
            if hor is not None: lm[int(hor):] = 0
        else: lm = ray_mask
        img = D.rays(img, sun, lm.astype(np.float32), k=rays_k, length=ray_len, tint=(1, .84, .6) if dawn else (1, .78, .5))
    if haze_y is not None:
        img = D.haze_band(img, haze_y - 50, haze_y + 40, "#f8dcae" if dawn else "#f6c99c", k=.16)
    img = D.bloom(img, thr=.82, k=bloom_k, tint=(1, .86, .66) if dawn else (1, .82, .6))
    img = D.vignette(img, k=vig, col=(.18, .1, .16))
    img = D.tone(img, black=.03, contrast=1.05, sat=.96)
    img = K.grade18(img, median=median or GRADE_MEDIAN)
    img = D.soften(img, .3, 1.0)
    return np.clip(img, 0, 1)


# ====================================================================== the world (lookdev frame 1, re-made with arguments)
def sky_plane(sun, dawn=False, clouds=True, seed=5, span=1400, ybands=None):
    p = Plane()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - sun[0]) ** 2 + ((yy - sun[1]) * 1.6) ** 2)
    t = np.clip(d / span, 0, 1)
    if dawn:
        stops = [(0, "#fffbe8"), (.06, "#fff0c4"), (.16, "#fcd9a0"), (.34, "#f4bc98"), (.6, "#d4a8aa"), (1, "#9a8cac")]
    else:
        stops = [(0, "#fff3d2"), (.06, "#ffe0a4"), (.16, "#f8c286"), (.32, "#e49a7c"), (.55, "#b07484"), (1, "#5e4a70")]
    p.rgb[:] = D.ramp(t, stops); p.a[:] = 1
    if clouds:
        if dawn:
            bands = [(180, 70, 2, "#b0a0b8", "#fff0d0", "#8a86a8"), (420, 50, 2, "#c8aab0", "#fff4dc", "#a094ac"),
                     (640, 32, 2, "#e0b8a8", "#fff6e0", "#c0a0a8")]
        else:
            bands = [(150, 90, 3, "#7a5a7a", "#d8a090", "#5e4a70"), (330, 75, 3, "#9a6a84", "#f6b894", "#6e5276"),
                     (500, 60, 3, "#b07888", "#ffcc9c", "#86607e"), (650, 44, 3, "#c08890", "#ffdcae", "#a07084"),
                     (760, 28, 3, "#d09a94", "#ffe8c0", "#b88090")]
        if ybands is not None: bands = [(y,) + b[1:] for y, b in zip(ybands, bands)]
        K.cloud_sky(p, sun, bands, seed=seed)
    return p

def gulls(p, pts, col="#4a3448"):
    for gx, gy, k in pts:
        p.stroke([(gx - 32 * k, gy), (gx - 13 * k, gy - 11 * k), (gx, gy + 2 * k), (gx + 13 * k, gy - 11 * k), (gx + 32 * k, gy)], 6 * k, 3 * k, col, taper=(.3, .3))

def headland(p, hor, x0=560, x1=1100, h=104, light=True, lx=905, s=1.0, side=1):
    """headland with the lighthouse (side=1: rising to the right; -1: mirrored)"""
    if side > 0:
        pts = [(x0, hor + 2), (x0 + 80, hor - 30 * s), (x0 + 200, hor - 70 * s), (x0 + 320, hor - 96 * s), (x0 + 440, hor - h * s), (x1, hor - h * s * .96), (x1, hor + 4)]
    else:
        pts = [(x1, hor + 2), (x1 - 80, hor - 30 * s), (x1 - 200, hor - 70 * s), (x1 - 320, hor - 96 * s), (x1 - 440, hor - h * s), (x0, hor - h * s * .96), (x0, hor + 4)]
    hl = spline(pts, t=.8)
    p.grad(hl, [(0, "#a87888"), (1, "#86687c")], (0, hor - h * s), (0, hor)); p.ink(hl, 4 * s, "#6a4a62", alpha=.6)
    if light:
        ly = hor - 96 * s
        tw = poly([(lx - 13 * s, ly), (lx - 9 * s, ly - 92 * s), (lx + 9 * s, ly - 92 * s), (lx + 13 * s, ly)])
        p.flat(tw, "#e8d8cc"); p.flat(poly([(lx - 11 * s, ly - 40 * s), (lx + 11 * s, ly - 40 * s), (lx + 11 * s, ly - 56 * s), (lx - 11 * s, ly - 56 * s)]), "#b04a44")
        p.flat(poly([(lx - 12 * s, ly - 92 * s), (lx + 12 * s, ly - 92 * s), (lx + 8 * s, ly - 108 * s), (lx - 8 * s, ly - 108 * s)]), "#4a3a48")
        p.flat(ellipse(lx, ly - 100 * s, 6 * s, 5 * s), "#fff0b0"); p.ink(tw, 3 * s, "#6a4a62")

def far_shore(p, hor, x0=-20, x1=380, h=26):
    ls = spline([(x0, hor + 2), (x0 + 80, hor - h * .7), ((x0 + x1) / 2, hor - h), (x1 - 50, hor - h * .4), (x1, hor + 2)], t=.8)
    p.grad(ls, [(0, "#b88a92"), (1, "#9a7888")], (0, hor - h - 4), (0, hor)); p.ink(ls, 3, "#7a5a70", alpha=.5)

def boats(p, hor, specs):
    for x, y, w, k in specs:
        y = hor + y
        hull_ = poly([(x - w / 2, y - 14 * k), (x + w / 2, y - 18 * k), (x + w * .38, y + 4 * k), (x - w * .4, y + 4 * k)])
        p.flat(hull_, "#5a4258"); p.flat(poly([(x - w * .2, y - 14 * k), (x + w * .15, y - 15 * k), (x + w * .12, y - 34 * k), (x - w * .16, y - 32 * k)]), "#e6d0c0")
        p.ink(hull_, 3, "#3a2638")
        p.stroke([(x - w * .05, y - 32 * k), (x - w * .05, y - 120 * k)], 4 * k, 3 * k, "#3a2638", taper=(0, .2))
        p.stroke([(x - w * .05, y - 110 * k), (x + w * .4, y - 16 * k)], 2, 2, "#3a2638", alpha=.7, taper=(0, 0))
        p.stroke([(x - w * .45, y + 6 * k), (x + w * .45, y + 6 * k)], 3, 3, "#fff0c8", alpha=.6)

def sea_plane(sun, hor, bottom=1400, depth=420, dawn=False, n=260, seed=4, glitter=True):
    p = Plane()
    shp = poly([(-10, hor), (1090, hor), (1090, bottom), (-10, bottom)])
    if dawn:
        p.grad(shp, [(0, "#fbe2b8"), (.08, "#d8b4a4"), (.3, "#8a90a6"), (1, "#5a6280")], (0, hor), (0, hor + 430))
    else:
        p.grad(shp, [(0, "#f2c49c"), (.08, "#c79086"), (.3, "#8a6a7c"), (1, "#5a4c62")], (0, hor), (0, hor + 430))
    r_ = np.random.default_rng(seed)
    for i in range(n):
        y = hor + 4 + (r_.random() ** 1.7) * depth; z = (y - hor) / depth
        spread = 40 + 380 * z
        x = sun[0] + r_.normal(0, spread * .45)
        w = 6 + 40 * z * r_.random()
        near = abs(x - sun[0]) < spread * .55 and glitter
        p.stroke([(x - w, y), (x + w, y + 1)], 2 + 4 * z, 2 + 3 * z, "#fff0c8" if near else ("#d8c0c0" if dawn else "#d6a8a0"),
                 alpha=(.85 if near else .35), taper=(.3, .3))
    return p

def pier_deck(p, hor, vp, rail_side=-1, width=95, posts=9, sun=(232, 846), bollard=None, rope=False, top_w=(22, 30), dawn=False):
    """the deck from frame 1: planks converging to vp, cross joints, wet patches, the kerb + rail posts on rail_side"""
    top = hor + 6
    deck = poly([(vp[0] - top_w[0], top), (vp[0] + top_w[1], top), (1300 if rail_side < 0 else 2000, 1920), (-900 if rail_side > 0 else -500, 1920)])
    if rail_side > 0: deck = poly([(vp[0] - top_w[0], top), (vp[0] + top_w[1], top), (1600, 1920), (-500, 1920)])
    cols = [(0, "#c8a088"), (.25, "#9a7262"), (1, "#6a4a40")] if dawn else [(0, "#b48a7a"), (.25, "#8e6656"), (1, "#5e4038")]
    p.grad(deck, cols, (0, top), (0, 1920))
    dm = rast(deck).full()
    for i in range(-14, 20):
        x_b = vp[0] + i * width
        p.stroke([(vp[0] + i * 1.4, top + 2), (x_b, 1920)], 1.5, 7, "#3a2228", alpha=.6, clip=dm, taper=(0, 0))
        p.stroke([(vp[0] + i * 1.4 + 1, top + 2), (x_b + 5, 1920)], 1, 3, "#ffd8a8", alpha=.25, clip=dm, taper=(0, 0))
    for k in range(1, 26):
        y = top + (1920 - top) / (k * .55 + .6) ** 1.35
        if y > 1910: continue
        w = 8 / (k * .2 + 1)
        for j in range(-13, 19, 3):
            x0 = vp[0] + (j + k % 3) * width * (y - top) / (1920 - top)
            x1 = vp[0] + (j + k % 3 + 1) * width * (y - top) / (1920 - top)
            p.stroke([(x0, y), (x1, y)], w * .8, w * .8, "#3a2228", alpha=.5, clip=dm, taper=(0, 0))
    r_ = np.random.default_rng(9)
    for _ in range(18):
        y = top + 40 + r_.random() ** 1.5 * 900; x = vp[0] + r_.normal(0, 1) * 600 * (y - top) / (1920 - top)
        w = 30 * (y - top) / 800 + 6
        p.add(ellipse(x, y, w * 2.4, w * .35), "#ffd6a0", alpha=.35, blur=w * .3, clip=dm)
    if posts:
        ex = -480 if rail_side < 0 else 1560
        x_top = vp[0] - top_w[0] if rail_side < 0 else vp[0] + top_w[1]
        def rd(x, y):
            d = np.array([sun[0] - x, sun[1] - y], float); d /= np.linalg.norm(d) + 1e-9; return (d[0], d[1], 0)
        for k in range(posts):
            t = 1 / (1 + k * .7)
            x = x_top + (ex - x_top) * t; y = top + (1920 - top) * t
            h = 300 * t; w = 26 * t + 3
            post = poly([(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)])
            form(p, post, "#6e4c44", light=(-.6, -.4, .6), shade="#3a2428", core=.2, rim=RIMC, rim_dir=rd(x, y - h), rim_px=3,
                 ink=max(2, 7 * t), ink_col="#2e1c24", R=w)
        rail = [(x_top + (ex - x_top) * t, top + (1920 - top) * t - 300 * t + 10 * t) for t in np.linspace(.12, 1.0, 20)]
        p.stroke(rail, 3, 16, "#5a3a36", taper=(0, 0)); p.stroke([(x, y - 4) for x, y in rail], 1.5, 5, "#ffd0a0", alpha=.7, taper=(0, 0))
    if bollard:
        bx, by, s = bollard
        form(p, spline([(bx - 22 * s, by), (bx - 20 * s, by - 40 * s), (bx - 28 * s, by - 52 * s), (bx + 28 * s, by - 52 * s), (bx + 20 * s, by - 40 * s), (bx + 22 * s, by)], t=.5),
             "#3e3a44", light=(-.6, -.5, .6), shade="#1e1a24", core=.15, rim=RIMC, rim_dir=(-1, -.3, 0), rim_px=4, spec=(.3, 20), ink=5 * s)
        p.multiply(ellipse(bx + 30 * s, by + 2, 50 * s, 8 * s), (.5, .4, .45), alpha=.7, blur=3)
    return dm

def haze_ramp(hor, k0=.38, span=900, lo=.05):
    yy = np.linspace(0, H, H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    return np.clip(k0 - (yy - hor) / span, lo, k0)


# ====================================================================== crabs
class CrabA(K.Crab):
    """the house crab plus its underside: when the camera is below the shell the ventral side is painted (pale sternum with
    its plate seams, the folded abdomen flap, the mouthparts), so a crab held up or seen from the boards reads from below"""
    def _body(self, pl, cam, Lc, rimdir, ink, detail, gloss):
        fac = cam.facing(self.W((0, -.2, 0)), -self.ey)
        if fac < .12: return super()._body(pl, cam, Lc, rimdir, ink, detail, gloss)
        cc = self.c; s = self.s
        rc = cam.rad(self.O, s)
        ring = [cam.pt(self.W((x, 0, z))) for x, z in K.OUTLINE]
        low = [cam.pt(self.W((x * .93, -.13, z * .93))) for x, z in K.OUTLINE]
        flange = D.path_union(poly(ring), poly(low))
        cen = self.W((0, -.2, 0))
        sh_ = mix(cc["shell"], "#2a1c2c", .4)
        form(pl, flange, mix(cc["shell"], cc["leg"], .35), light=Lc, shade=sh_, core=.05, grad=.8, bounce=mix(cc["shell"], "#e8b48a", .4),
             rim=K.RIM, rim_dir=rimdir(cen), rim_px=max(5, rc * .06), spec=(.18 * gloss, 30), ink=ink, R=rc * .14)
        fm = rast(flange).full()
        # the pale underside of the carapace margin (the sub-branchial band), then the sternum
        ub = [cam.pt(self.W((x * .86, -.16, z * .86))) for x, z in K.OUTLINE]
        form(pl, poly(ub), mix(cc["under"], cc["shell"], .35), light=Lc, shade=mix(cc["under"], "#5a4650", .55), core=.0, grad=.8,
             ink=ink * .45, ink_col=mix(cc["shell"], "#140c14", .6), R=rc * .5, clip=fm)
        st = [cam.pt(self.W((x * .55, -.22, z * .62 - .02))) for x, z in K.OUTLINE]
        sm = form(pl, poly(st), cc["under"], light=Lc, shade=mix(cc["under"], "#6a5660", .5), core=.05, grad=.85,
                  bounce=mix(cc["under"], "#f0c49a", .4), rim=K.RIM, rim_dir=rimdir(cen), rim_px=max(3, rc * .03), ink=ink * .55,
                  R=rc * .45).full()
        # plate seams: from the midline out toward each leg base
        for j, z in enumerate(Crab_LEGZ):
            for sg in (1, -1):
                a = cam.pt(self.W((sg * .1, -.23, z * .9))); b = cam.pt(self.W((sg * .5, -.22, z * .95)))
                pl.stroke([a, b], max(2, rc * .025), max(1.5, rc * .015), mix(cc["under"], "#3a2a30", .6), alpha=.7, clip=sm, taper=(.3, .2))
        # abdomen flap (male 'T'), folded under, pointing forward
        ab = [cam.pt(self.W(p)) for p in [(-.16, -.235, -.5), (.16, -.235, -.5), (.1, -.235, -.22), (.05, -.235, .02),
                                           (-.05, -.235, .02), (-.1, -.235, -.22)]]
        form(pl, spline(ab, t=.9), mix(cc["under"], "#e8d6b8", .3), light=Lc, shade=mix(cc["under"], "#7a6060", .45), core=.1,
             ink=ink * .3, ink_col=mix(cc["under"], "#3a2a30", .5), R=rc * .1, clip=sm)
        # mouthparts at the front: two plates (third maxillipeds)
        for sg in (1, -1):
            q = [cam.pt(self.W(p)) for p in [(sg * .02, -.2, .52), (sg * .17, -.2, .5), (sg * .16, -.22, .3), (sg * .03, -.22, .3)]]
            form(pl, poly(q), mix(cc["under"], cc["shell"], .4), light=Lc, shade=mix(cc["shell"], "#2a1c2c", .4), core=.15, ink=ink * .45, R=rc * .05)
        # a wet glint across the sternum
        a = cam.pt(self.W((-.25, -.23, .1))); b = cam.pt(self.W((.1, -.23, .25)))
        pl.stroke([a, b], rc * .05, rc * .02, "#fffaf0", alpha=.55, clip=sm, taper=(.35, .45), blur=1)
        return rast(flange)

Crab_LEGZ = K.Crab.LEG_Z

def air_legs(phase, kick=1.0, hang=-.55):
    """leg tips running in the air (held by the shell): 4 phases; groups (R0 L1 R2 L3) and (L0 R1 L2 R3) alternate"""
    out = []
    for side in (1, -1):
        for i, (z, ang) in enumerate(zip(K.Crab.LEG_Z, [40, 12, -16, -42])):
            grp = (i + (0 if side > 0 else 1)) % 2
            ph = (phase + 2 * grp) % 4                    # 0 reach fwd, 1 pass (down), 2 back, 3 pass (up)
            dz = [.42, 0, -.42, 0][ph] * kick
            dy = [-.15, -.45, -.25, .1][ph] * kick
            a = math.radians(ang); R = 1.42 - .08 * abs(i - 1.5)
            x = side * (K.Crab.LEG_X[i] + R * math.cos(a) * .95)
            zz = z + R * math.sin(a) * .9 + dz
            out.append((x, hang + dy, zz))
    return out


# ====================================================================== people: the fisherman
def fish_head(p, hx, hy, r, yaw, pitch, L, rd, ink, spec, beard_top=-50, beanie=True, shade="#b9a6a4"):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim_dir=rd, ink=ink, spec=spec, face=False, shade=shade)
    K.short_beard(p, hx, hy, r, yaw, pitch, "#b8b0ac", L, rim_dir=rd, ink=ink * .73, seed=2, top=beard_top)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if beanie: K.beanie(p, hx, hy, r, yaw, pitch, CAP, L, rim_dir=rd, ink=ink)

def FSPEC(**kw):
    s = dict(eyes="open", lid=.45, tilt=-5, brows="calm", mouth="flat", marks=("crow",), look=(0, 0), mouth_lat=-40, mouth_w=1.1,
             iris="#5a3a24")
    s.update(kw); return s

def sweater_torso(p, pts, L, rimdir=(-1, -.3, 0), ink=14, knit_box=None, rim_px=14, R=300):
    tor = spline(pts, t=.8)
    body = form(p, tor, NAVY, light=L, shade="#1c2232", core=.0, grad=.85, bounce="#6a5a6a", rim=RIMC, rim_dir=rimdir, rim_px=rim_px,
                ink=ink, ao=.6, ao_r=30, R=R)
    bm = body.full()
    bx = knit_box or (0, 0, W, H)
    K.knit(p, bm, bx, "#0e1424", step=32, a=.35)
    K.knit(p, bm, (bx[0] + 15, bx[1] + 12, bx[2], bx[3]), "#8a9ab4", step=32, a=.12)
    K.mottle(p, bm, bx, "#1a2234", n=10, r=(60, 140), a=.25, seed=3)
    return bm

def bib_front(p, bm, fc, top, r, L, ink=12, bottom=2000, width=1.0, pocket=True, rimdir=(-1, -.2, 0), lean=0.0):
    """the yellow oilskin bib (frame 1): panel, top hem, folds, pocket with the tally card; fc = front centre x, top = bib top y"""
    w0, w1 = r * .7 * width, r * .95 * width
    bib = spline([(fc - w0 * .95, top + r * .25), (fc - w0 * .85, top + r * .03), (fc + w0 * 1.1, top - r * .01), (fc + w0 * 1.25, top + r * .2),
                  (fc + w1 * 1.1 + lean, bottom), (fc - w1 * .85 + lean, bottom)], t=.5)
    bibm = rast(bib).full() * bm
    tmp = Plane()
    form(tmp, bib, BIB, light=L, shade="#6a4a26", core=.0, grad=.8, bounce="#c8964a", rim="#ffd890", rim_dir=rimdir, rim_px=10,
         spec=(.15, 16), ink=0, R=200)
    p.rgb[:] = tmp.rgb * bibm[..., None] + p.rgb * (1 - (tmp.a * bibm)[..., None])
    p.ink(bib, ink, clip=bm)
    p.stroke([(fc - w0 * .8, top + r * .1), (fc + w0 * 1.15, top + r * .07)], 6, 6, "#6a4a1e", alpha=.55, clip=bibm, taper=(.05, .05))
    K.folds(p, bibm, [[(fc - r * .2, top + r * .65), (fc - r * .1 + lean * .5, bottom)], [(fc + r * .55, top + r * .55), (fc + r * .7 + lean * .5, bottom)],
                      [(fc - r * .55, top + r * .35), (fc - r * .62, top + r * 1.15)]], w=60 * r / 205, dark="#3a2410", lit="#ffe0a0", a=.55, blur=14, light2=(-1, -.3))
    if pocket:
        pk = poly([(fc - r * .2, top + r * .4), (fc + r * .5, top + r * .37), (fc + r * .53, top + r * 1.0), (fc - r * .17, top + r * 1.03)])
        form(p, pk, mix(BIB, "#000000", .1), light=L, shade="#6a4a26", core=.05, ink=ink * .75, R=30, clip=bibm)
        p.stroke([(fc - r * .18, top + r * .55), (fc + r * .51, top + r * .52)], 4, 4, "#5a3a14", alpha=.6, clip=bibm)
        form(p, poly([(fc + r * .05, top + r * .23), (fc + r * .33, top + r * .19), (fc + r * .36, top + r * .47), (fc + r * .08, top + r * .5)]),
             "#efe6d2", light=L, shade="#a89a88", core=.1, ink=ink * .5, R=10, clip=bm)
    return bibm

def strap(p, bm, a, b, L, w=46, ink=10, buckle=True, rimdir=(-1, -.2, 0)):
    s = D.taper_poly([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 6), b], w, w * .87, taper=(0, 0))
    form(p, s, BIB, light=L, shade="#6a4a26", core=.05, rim="#ffd890", rim_dir=rimdir, rim_px=5, ink=ink, R=18, clip=bm)
    if buckle:
        x0, y0 = a
        form(p, spline([(x0 - w * .48, y0 - w * .35), (x0 + w * .48, y0 - w * .35), (x0 + w * .48, y0 + w * .43), (x0 - w * .48, y0 + w * .43)], t=.4),
             "#b8b4b0", light=L, shade="#5a5660", env=("#fff0d0", "#b0a0a0", "#4a4050"), spec=(.6, 20), ink=ink * .7, R=10)

def roll_collar(p, hx, hy, r, L, ink=12):
    col = spline([(hx - r * .9, hy + r * .78), (hx - r * .2, hy + r * 1.05), (hx + r * .6, hy + r * 1.0), (hx + r * 1.0, hy + r * .76),
                  (hx + r * 1.02, hy + r * 1.06), (hx + r * .2, hy + r * 1.32), (hx - r * .85, hy + r * 1.12)], t=.8)
    form(p, col, "#2c3c54", light=L, shade="#141a28", core=.1, rim=RIMC, rim_dir=(-1, -.3, 0), rim_px=8, ink=ink, R=30, ao=.7, ao_r=24)
    cm = rast(col).full()
    for t in np.linspace(.05, .95, 16):
        x = hx - r * .85 + t * r * 1.85
        p.stroke([(x, hy + r * .85), (x + 4, hy + r * 1.2)], 4, 4, "#0e1424", alpha=.45, clip=cm, taper=(.2, .2))
    return cm

def hand(p, x, y, r, L, rd=(-1, -.2, 0), ink=12, knuckles=0, k_ang=0):
    return D.ball_hand(p, x, y, r, col="#f4ede6", light=L, shade="#b9a6a4", rim=RIMC, rim_dir=rd, ink=ink, knuckles=knuckles, k_ang=k_ang)


# ====================================================================== props: lid, mug, steam
def lid(p, cx, cy, rx, ry, rot=0.0, L=(-.4, -.6, .6), rd=(-1, -.2, 0), ink=10, inside=False, handle=True):
    """the galvanised lid: a shallow dish with a rolled edge and a ring handle in the middle (inside=True: the underside, no handle)"""
    edge = ellipse(cx, cy, rx, ry, rot)
    form(p, edge, "#b8bcc4", light=L, shade="#5e5c68", env=("#fde8c4", "#b9a6a4", "#5c5058"), core=-.1, grad=.6, rim="#ffe0a8",
         rim_dir=rd, rim_px=8, spec=(.4, 24), ink=ink, R=max(rx, ry) * .8)
    m = rast(edge).full()
    inner = ellipse(cx, cy, rx * .82, ry * .82, rot)
    form(p, inner, "#a2a6ae" if not inside else "#8e929c", light=L, shade="#55535e", env=("#fff0d0", "#a89aa0", "#4c4650"), core=.0, grad=.7,
         spec=(.3, 30), ink=ink * .45, ink_col="#3a3440", R=max(rx, ry) * .6, clip=m)
    a = math.radians(rot)
    for k in (.55, .3):
        pts = [(cx + rx * k * math.cos(t) * math.cos(a) - ry * k * math.sin(t) * math.sin(a), cy + rx * k * math.cos(t) * math.sin(a) + ry * k * math.sin(t) * math.cos(a))
               for t in np.linspace(0, 2 * math.pi, 40)]
        p.stroke(pts, 3, 3, "#4a4852", alpha=.35, clip=m, taper=(0, 0))
    # spangle and a bright streak
    K.mottle(p, m, (cx - rx, cy - ry, cx + rx, cy + ry), "#6a6a74", n=6, r=(max(rx, ry) * .1, max(rx, ry) * .25), a=.22, seed=int(cx) % 97)
    p.stroke([(cx - rx * .5, cy - ry * .45), (cx + rx * .1, cy - ry * .62)], max(3, ry * .1), 2, "#ffffff", alpha=.7, clip=m, taper=(.3, .4))
    if handle and not inside:
        hh = max(rx, ry) * .32
        hp = [(cx - hh * math.cos(a), cy - hh * math.sin(a)), (cx - hh * .3 * math.cos(a) - ry * .35 * -math.sin(a) * 0, cy - ry * .3),
              (cx + hh * math.cos(a), cy + hh * math.sin(a))]
        hp = [(cx - hh, cy), (cx, cy - max(8, ry * .34)), (cx + hh, cy)]
        p.stroke(hp, max(8, hh * .3) + 4, max(8, hh * .3) + 4, INK, taper=(0, 0))
        p.stroke(hp, max(8, hh * .3), max(8, hh * .3), "#c6c8cc", taper=(0, 0))
        p.stroke([(x, y - 2) for x, y in hp], 2, 2, "#fff6e0", alpha=.8, taper=(.1, .1))
    return m

def lid_spin(p, cx, cy, r, k, L=(-.4, -.6, .6), rd=(-1, -.2, 0), ink=9):
    """4 spin drawings: the disc seen at 4 tilts (k = 0..3)"""
    rx, ry, rot = [(r, r * .3, -20), (r * .55, r, 10), (r, r * .75, 35), (r * .9, r * .18, -40)][k % 4]
    return lid(p, cx, cy, rx, ry, rot, L, rd, ink, inside=(k % 2 == 1), handle=(k % 2 == 0))

def mug(p, x, y, s, L, rd=(1, -.2, 0), ink=9, col="#3e6a7a"):
    """enamel tea mug seen from the side: body, rim ellipse with tea, handle, chipped edge"""
    w, h = 62 * s, 80 * s
    body = spline([(x - w, y - h), (x + w, y - h), (x + w * .95, y + h * .8), (x + w * .8, y + h), (x - w * .8, y + h), (x - w * .95, y + h * .8)], t=.3)
    hd = D.taper_poly([(x + w * .9, y - h * .5), (x + w * 1.6, y - h * .35), (x + w * 1.6, y + h * .3), (x + w * .9, y + h * .45)], 18 * s, 16 * s, taper=(0, 0))
    form(p, hd, col, light=L, shade=mix(col, "#101018", .5), core=.1, rim=RIMC, rim_dir=rd, rim_px=4, ink=ink, R=8)
    m = form(p, body, col, light=L, shade=mix(col, "#101018", .5), core=.05, grad=.8, rim=RIMC, rim_dir=rd, rim_px=7, spec=(.4, 30), ink=ink, R=w)
    mm = m.full()
    p.stroke([(x - w * .9, y - h * .82), (x + w * .9, y - h * .82)], 7 * s, 7 * s, "#f0ece4", alpha=.9, clip=mm, taper=(0, 0))
    p.flat(ellipse(x - w * .35, y + h * .1, w * .22, h * .18), "#f2ece2", alpha=.9, clip=mm)       # chip
    p.ink(ellipse(x - w * .35, y + h * .1, w * .22, h * .18), 2.5 * s, "#2a2030", clip=mm)
    top = ellipse(x, y - h, w, w * .28)
    form(p, top, "#f0ece4", light=L, shade="#a8a098", core=.0, ink=ink * .8, R=10)
    p.flat(ellipse(x, y - h + 2 * s, w * .8, w * .2), "#7a4a2a")
    p.flat(ellipse(x - w * .2, y - h, w * .3, w * .06), "#d8a070", alpha=.7)
    return (x, y - h)

def steam(p, x, y, s, k=0, a=.55):
    for i, dx in enumerate((-18, 14)):
        ph = k + i
        pts = [(x + dx * s + 14 * s * math.sin((t * 3 + ph * 1.7)), y - t * 130 * s) for t in np.linspace(0, 1, 10)]
        p.stroke(pts, 16 * s, 4 * s, "#fff6ea", alpha=a, blur=4 * s, taper=(.1, .6))
        p.stroke(pts, 5 * s, 2 * s, "#ffffff", alpha=a * .9, blur=1, taper=(.2, .7))


# ====================================================================== people: the passer-by
def PSPEC(**kw):
    s = dict(eyes="open", lid=.05, brows="raised", mouth="o", look=(0, 0), ears=True)
    s.update(kw); return s

def pb_head(p, hx, hy, r, yaw, pitch, L, rd, ink, spec, glasses=True, hair=True):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim_dir=rd, ink=ink, spec=spec, face=False)
    if hair:
        K.paint_hair(p, hx, hy, r, yaw, pitch, HAIR_PB, K.hair_region(32, 10, -40, 16), L, rim_dir=rd, ink=ink * .86, vol=1.06, locks=5, seed=3)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if glasses:
        lw = max(3, r * .035)
        pts = []
        for sg in (-1, 1):
            x, y, z = K.on_ball(hx, hy, r, sg * 26, -2, yaw, pitch)
            if z > .15:
                p.ink(ellipse(x, y, r * .2 * max(.4, z), r * .2), lw, "#2a2030"); pts.append((x, y, z))
        a = K.on_ball(hx, hy, r, -12, -2, yaw, pitch); b = K.on_ball(hx, hy, r, 12, -2, yaw, pitch)
        if a[2] > .1 and b[2] > .1: p.stroke([a[:2], b[:2]], lw, lw, "#2a2030")
        for sg in (-1, 1):     # the arm of the glasses on the visible side
            a = K.on_ball(hx, hy, r, sg * 46, 0, yaw, pitch); b = K.on_ball(hx, hy, r, sg * 92, 2, yaw, pitch)
            if a[2] > 0 and b[2] > -.2 and abs(a[0] - b[0]) > r * .1: p.stroke([a[:2], b[:2]], lw * .8, lw * .8, "#2a2030", alpha=.9)

def coat_torso(p, pts, L, rd, ink=12, R=200, folds_=None, zip_=None, hem=None):
    shp = spline(pts, t=.8)
    m = form(p, shp, COAT, light=L, shade=COAT_SH, core=.08, grad=.8, bounce="#c8a888", rim=RIMC, rim_dir=rd, rim_px=10, ink=ink, R=R, ao=.5, ao_r=20).full()
    K.mottle(p, m, (0, 0, W, H), "#8a7458", n=8, r=(40, 120), a=.18, seed=11)
    if folds_: K.folds(p, m, folds_, w=44, dark="#4a3a2a", lit="#f0dcb8", a=.6, blur=10, light2=(-1, -.4))
    if zip_:
        p.stroke(zip_, 5, 5, "#4a3a30", alpha=.75, clip=m, taper=(0, 0))
        p.stroke([(x + 5, y) for x, y in zip_], 2, 2, "#e8d6b4", alpha=.5, clip=m, taper=(0, 0))
    if hem: p.stroke(hem, 22, 22, "#8a7658", alpha=.9, clip=m, taper=(0, 0))
    return m


# ====================================================================== one grade per shot (no flicker between states)
_GPAR = {}
def _gpath(key): return os.path.join(CACHE, "grade_%s.json" % key)
def grade_params(img, key, median=None):
    """black point and gamma of grade18 for this picture; stored (memory + disk) under the shot's key"""
    import json
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g = 1.0; tgt = median or GRADE_MEDIAN
    for _ in range(5):
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        xx = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        m = float(np.median(K.Lstar(xx)))
        if abs(m - tgt) < 1.0: break
        g *= math.log(tgt / 100) / math.log(max(m, 1) / 100); g = min(max(g, .6), 2.2)
    _GPAR[key] = (b, g)
    tmp = _gpath(key) + ".%d.tmp" % os.getpid()
    json.dump([b, g], open(tmp, "w")); os.replace(tmp, _gpath(key))
    return b, g

def grade_fixed(img, key, median=None):
    """grade18 with the shot's stored black point and gamma (computed by the shot's first full picture)"""
    import json
    if key not in _GPAR:
        if os.path.exists(_gpath(key)): _GPAR[key] = tuple(json.load(open(_gpath(key))))
        else: grade_params(img, key, median)
    b, g = _GPAR[key]
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]
    y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def finish(img, key, sun, occ=None, sky=None, hor=None, median=None, **kw):
    """light pass without its own grade, then the shot's fixed grade"""
    kw = dict(kw); kw["median"] = 999
    img = _light_nograde(img, sun, occ, sky, hor, **kw)
    if key not in _GPAR and not os.path.exists(_gpath(key)): grade_params(img, key, median)
    img = grade_fixed(img, key, median)
    lum = D.lum(img)[..., None]
    img = np.clip(lum + (img - lum) * .86, 0, 1)        # a little less chroma (lead review: match shot 18)
    return D.soften(img, .3, 1.0)

def _light_nograde(img, sun, occ, sky, hor, glow_k=.95, wide=460, wide_k=.26, rays_k=.4, ray_len=.65, haze_y=None, bloom_k=.38,
                   vig=.15, median=None, dawn=False, sun_r=90, ray_mask=None, core_occ=.8):
    occ = np.zeros((H, W), np.float32) if occ is None else np.clip(occ, 0, 1)
    core = D.glow(np.zeros_like(img), sun[0], sun[1], sun_r, (1, .97, .88) if dawn else (1, .96, .82), k=glow_k, falloff=1.5)
    img = img + core * (1 - core_occ * occ[..., None])
    img = D.glow(img, sun[0], sun[1], wide, (1, .82, .55) if dawn else (1, .72, .45), k=wide_k)
    if rays_k:
        if ray_mask is None:
            src = D.lum(sky.straight()) if sky is not None else np.ones((H, W), np.float32)
            lm = np.clip((src - .8) * 4, 0, 1) * (1 - occ)
            if hor is not None: lm[int(hor):] = 0
        else: lm = ray_mask * (1 - occ)
        img = D.rays(img, sun, lm.astype(np.float32), k=rays_k, length=ray_len, tint=(1, .84, .6) if dawn else (1, .78, .5))
    if haze_y is not None:
        img = D.haze_band(img, haze_y - 50, haze_y + 40, "#f8dcae" if dawn else "#f6c99c", k=.16)
    img = D.bloom(img, thr=.82, k=bloom_k, tint=(1, .86, .66) if dawn else (1, .82, .6))
    img = D.vignette(img, k=vig, col=(.18, .1, .16))
    img = D.tone(img, black=.03, contrast=1.05, sat=.96)
    return np.clip(img, 0, 1)

_BASE = {}
def base(name, fn):
    """a composed background (H,W,3) + its alpha info, kept in memory for this process: fn() -> (img, dict)"""
    if name not in _BASE: _BASE[name] = fn()
    return _BASE[name]


# ====================================================================== the bucket from a low camera (shot 38)
def bucket_low(pl, cam, C, Rr, Hh, light=(-.5, -.4, .7), rim_dir=(-.9, -.3, 0), ink=13, taper=.88, sun_side=-1, seed=0):
    """galvanised bucket whose rim circle (centre C = rim centre in world, radius Rr) is seen from below or level: the outside
    wall from the rim's front arc down to the base, two pressed ribs and the seam, the rolled rim as a tube along the front arc.
    Returns the screen points of the rim's front arc (for the crab's feet)."""
    C = np.asarray(C, float)
    def ring(y, R, a0=-math.pi, a1=0, n=60):
        return [cam.pt(C + np.array([R * math.cos(a), y, R * math.sin(a)])) for a in np.linspace(a0, a1, n)]
    # visible front half: angles where z > centre (toward the camera): a in (0, pi) with sin > 0 -> z = +; camera at +z
    top = ring(0, Rr, math.pi + .02, -.02)[::-1]
    top = [cam.pt(C + np.array([Rr * math.cos(a), 0, Rr * math.sin(a)])) for a in np.linspace(-.12, math.pi + .12, 80)]
    bot = [cam.pt(C + np.array([Rr * taper * math.cos(a), -Hh, Rr * taper * math.sin(a)])) for a in np.linspace(-.12, math.pi + .12, 80)]
    body = poly(top + bot[::-1])
    env = ("#fde4bc", "#b9a6a4", "#5c5058")
    xs = [float(p[0]) for p in top]; rx = float(max(xs) - min(xs)) / 2; cx = float(max(xs) + min(xs)) / 2
    top = [(float(a), float(b)) for a, b in top]; bot = [(float(a), float(b)) for a, b in bot]
    m = form(pl, body, "#a7acb2", light=light, shade="#5e5c68", core=-.1, grad=.6, env=env, rim="#ffd9a0", rim_dir=rim_dir, rim_px=12,
             spec=(.35, 20), ink=ink, R=rx * .9, ao=.7, ao_r=26)
    bm = m.full()
    ty = float(np.mean([p[1] for p in top])); by = float(np.mean([p[1] for p in bot]))
    for fx, col, a, wv in [(sun_side * .62, "#fff3dc", .55, .10), (sun_side * .4, "#4a4652", .35, .14), (-sun_side * .55, "#e8dcd0", .25, .1)]:
        pl.stroke([(cx + fx * rx, ty - 40), (cx + fx * rx * taper, by + 40)], rx * wv * 2, rx * wv * 2 * taper, col, alpha=a, blur=rx * .05, clip=bm, taper=(0, 0))
    K.mottle(pl, bm, (cx - rx, ty - 60, cx + rx, by + 60), "#6a6a74", n=14, r=(rx * .08, rx * .25), a=.25, seed=seed)
    r_ = np.random.default_rng(seed + 3)
    for _ in range(9):     # wet runs from the rim
        x = cx + r_.uniform(-.8, .8) * rx; y = ty + r_.uniform(0, .2) * (by - ty)
        pl.stroke([(x, y), (x + r_.normal(0, 3), y + r_.uniform(.15, .45) * (by - ty))], 7, 2, "#3e4a56", alpha=.35, clip=bm, taper=(0, .5), blur=1.5)
        pl.stroke([(x + 3, y), (x + 3 + r_.normal(0, 3), y + r_.uniform(.1, .3) * (by - ty))], 3, 1, "#ffffff", alpha=.4, clip=bm, taper=(0, .5))
    for t in (.3, .7):
        R_ = Rr * (1 - (1 - taper) * t)
        arc = [cam.pt(C + np.array([R_ * math.cos(a), -Hh * t, R_ * math.sin(a)])) for a in np.linspace(0, math.pi, 50)]
        pl.stroke(arc, 9, 9, "#3c3a46", alpha=.65, clip=bm, taper=(0, 0))
        pl.stroke([(x, y - 7) for x, y in arc], 6, 6, "#fff0d8", alpha=.6, clip=bm, taper=(0, 0))
    sa = math.pi * .5 - sun_side * .35
    s0 = cam.pt(C + np.array([Rr * math.cos(sa), -.05, Rr * math.sin(sa)])); s1 = cam.pt(C + np.array([Rr * taper * math.cos(sa), -Hh, Rr * taper * math.sin(sa)]))
    pl.stroke([s0, s1], 6, 6, "#4a4854", alpha=.55, clip=bm, taper=(0, 0))
    # the rolled rim: a tube along the visible arc
    tube = D.taper_poly(top[4:-4], 24, 24, taper=(.04, .04), n=90)
    form(pl, tube, "#c4c8cc", light=light, shade="#6a6874", env=("#fff0d0", "#c8b6b0", "#6a5e68"), core=.0, rim="#fff0c8", rim_dir=rim_dir,
         rim_px=5, spec=(.7, 26), ink=ink * .8, R=12)
    # the wire bail hanging down the front, its two ears on the rim, the wooden grip
    wire = [cam.pt(C + np.array([Rr * 1.03 * math.cos(a), -.25 - 1.0 * math.sin(a) ** 1.5, Rr * 1.03 * math.sin(a)])) for a in np.linspace(.02, math.pi - .02, 50)]
    wire = [(float(a), float(b)) for a, b in wire]
    pl.stroke(wire, 12, 12, INK, taper=(0, 0)); pl.stroke(wire, 6, 6, "#c8c6c8", taper=(0, 0))
    pl.stroke([(x, y - 2) for x, y in wire], 2, 2, "#fff6e0", alpha=.8, taper=(.1, .1))
    gx, gy = wire[len(wire) // 2]
    form(pl, spline([(gx - 40, gy - 9), (gx + 40, gy - 9), (gx + 44, gy), (gx + 40, gy + 9), (gx - 40, gy + 9), (gx - 44, gy)], t=.6),
         "#8a5a36", light=light, shade="#4a2a20", core=.2, rim=RIMC, rim_dir=rim_dir, rim_px=3, ink=9, R=8)
    for a in (.05, math.pi - .05):
        ex_, ey_ = cam.pt(C + np.array([Rr * 1.02 * math.cos(a), -.22, Rr * 1.02 * math.sin(a)]))
        form(pl, ellipse(float(ex_), float(ey_), 12, 16), "#b8bcc2", light=light, shade="#5a5864", core=.1, ink=8, R=8)
    for k in range(8):
        i = int(len(top) * (.1 + .1 * k)); x, y = top[i]
        pl.stroke([(x - 9, y - 6), (x + 9, y - 5)], 4, 2, "#ffffff", alpha=.75, taper=(.3, .3))
    return top, bot


# ====================================================================== the bucket seen from above (shots 2 and 4): ray cast
class BucketView:
    """a galvanised bucket (axis y, radius R, base y 0, rim Hb, water Wy) standing on the pier boards (plane y 0), seen from
    any camera above it. Per pixel: the deck, the outer wall (front), the rolled rim, the inside wall, the water."""
    def __init__(self, cam, R=15.0, Hb=30.0, Wy=6.0, sun=(-.5, .45, .7), rim_w=.75):
        self.cam, self.R, self.Hb, self.Wy, self.S = cam, R, Hb, Wy, unit(sun)
        c = cam
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
        d = (c.fwd[None, None, :] + ((xx - c.cx) / c.f)[..., None] * c.r[None, None, :] - ((yy - c.cy) / c.f)[..., None] * c.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = c.e; self.d = d
        # the opening disc at the rim
        to = (Hb - e[1]) / np.minimum(d[..., 1], -1e-9)
        Po = e + d * to[..., None]; ro = np.sqrt(Po[..., 0] ** 2 + Po[..., 2] ** 2)
        # the outer cylinder, near hit
        a = d[..., 0] ** 2 + d[..., 2] ** 2; b = 2 * (e[0] * d[..., 0] + e[2] * d[..., 2]); cc = e[0] ** 2 + e[2] ** 2 - (R + rim_w * .4) ** 2
        disc = b * b - 4 * a * cc
        tn = (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a + 1e-12)
        Pn = e + d * tn[..., None]
        outer = (disc > 0) & (Pn[..., 1] >= 0) & (Pn[..., 1] <= Hb) & (tn > 0)
        self.rim = (np.abs(ro - R) < rim_w) & (to > 0)
        self.inside = (ro < R - rim_w * .0) & ~self.rim & (to > 0) & ~outer
        self.outer = outer & ~self.rim
        td = -e[1] / np.minimum(d[..., 1], -1e-9)
        self.Pd = e + d * td[..., None]
        self.deck = ~(self.inside | self.outer | self.rim)
        self.Po, self.ro, self.Pn = Po, ro, Pn
        self.BI = K.BucketInside(cam, R=R, Hb=Hb, Wy=Wy, sun=self.S)

    def paint_deck(self, dawn=False):
        Pd = self.Pd; x, z = Pd[..., 0], Pd[..., 2]
        pw = 6.0
        k = np.floor(x / pw); fr = x / pw - k
        r_ = np.random.default_rng(5); tones = r_.uniform(-.06, .06, 400).astype(np.float32)
        base = np.array(D.C("#7e5e52"), np.float32) * (1 + tones[(k.astype(np.int64) % 400)][..., None])
        seam = np.clip(1 - np.minimum(fr, 1 - fr) / .035, 0, 1)
        grain = .04 * np.sin(z * .9 + np.sin(z * .13 + k * 3) * 2 + k * 7)
        jo = np.floor((z + k * 37) / 70.0); jf = (z + k * 37) / 70.0 - jo
        joint = np.clip(1 - np.minimum(jf, 1 - jf) / .012, 0, 1)
        col = base * (1 + grain[..., None]) * (1 - .55 * seam[..., None]) * (1 - .45 * joint[..., None])
        col = col + np.array(D.C("#ffd8a8"), np.float32) * (np.clip(1 - np.abs(fr - .08) / .05, 0, 1) * .12)[..., None]
        # wet ring and soaked patch round the bucket's base, its contact shadow away from the sun
        rr = np.sqrt(x ** 2 + z ** 2)
        wet = np.exp(-np.clip(rr - self.R, 0, None) / 9.0) * (rr > self.R)
        col = col * (1 - .35 * wet[..., None])
        sx, sz = -self.S[0], -self.S[2]; n = math.hypot(sx, sz) + 1e-9; sx, sz = sx / n, sz / n
        qx, qz = x - sx * 10, z - sz * 10
        sh = np.clip((self.R + 4 - np.sqrt(qx ** 2 + qz ** 2)) / 8, 0, 1) * (rr > self.R)
        col = col * (1 - .4 * sh[..., None])
        # distance darkening
        dist = np.linalg.norm(Pd - self.cam.e, axis=2)
        col = col * np.clip(1.15 - dist / 400, .6, 1.1)[..., None]
        # nail heads at the plank ends
        nl = np.exp(-(((fr - .15) * pw) ** 2 + ((jf - .03) * 70) ** 2) / .18) + np.exp(-(((fr - .85) * pw) ** 2 + ((jf - .03) * 70) ** 2) / .18)
        col = col * (1 - .6 * np.clip(nl, 0, 1)[..., None])
        pl = Plane(); pl.rgb[:] = np.clip(col, 0, 1) * self.deck[..., None]; pl.a[:] = self.deck.astype(np.float32)
        return pl

    def paint_outer(self):
        Pn = self.Pn; nx, nz = Pn[..., 0], Pn[..., 2]; nn = np.sqrt(nx ** 2 + nz ** 2) + 1e-9
        ndl = (nx * self.S[0] + nz * self.S[2]) / nn
        V = -self.d; ndv = (nx * V[..., 0] + nz * V[..., 2]) / nn
        env = D.ramp(np.clip(ndv * .5 + .5, 0, 1), [(0, "#3a3644"), (.5, "#5e6068"), (.8, "#8e9096"), (1, "#b8b0aa")])
        col = env * (.8 + .35 * np.clip(ndl, 0, 1))[..., None]
        y = Pn[..., 1]; th = np.arctan2(nx, nz)
        r_ = np.random.default_rng(7); nz_ = cv2.GaussianBlur(r_.random((48, 96)).astype(np.float32), (0, 0), 2.5)
        nz_ = cv2.resize(nz_, (256, 256)); u = ((th / (2 * np.pi) + .5) * 255).astype(np.int32) % 256; v = (np.clip(y / self.Hb, 0, .999) * 255).astype(np.int32)
        sp = nz_[v, u]; sp = (sp - sp.mean()) / (sp.std() + 1e-6)
        col = col * (1 + .08 * sp[..., None])
        streak = np.zeros(256, np.float32); streak[r_.integers(0, 256, 30)] = r_.uniform(.4, 1, 30)
        streak = cv2.GaussianBlur(streak[None, :], (0, 0), 1.0)[0]
        col = col * (1 - .2 * (streak[u] * np.clip((y - self.Hb * .4) / (self.Hb * .6), 0, 1))[..., None])
        col = col * (.75 + .25 * np.clip(y / self.Hb, 0, 1))[..., None]
        for t in (.3, .72):
            yy = self.Hb * t
            col = col * (1 - .35 * np.exp(-((y - yy) / .5) ** 2))[..., None] + np.array([1, .95, .86], np.float32) * (.3 * np.exp(-((y - yy - .9) / .45) ** 2))[..., None]
        col = col + np.array(D.C("#ffd9a0"), np.float32) * (np.clip(ndl - .2, 0, 1) ** 2 * .35)[..., None]
        pl = Plane(); pl.rgb[:] = np.clip(col, 0, 1).astype(np.float32) * self.outer[..., None]; pl.a[:] = self.outer.astype(np.float32)
        cs, _ = cv2.findContours(self.outer.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for cn in cs:
            if len(cn) < 30: continue
            pl.ink(poly([(float(a), float(b)) for a, b in cn.reshape(-1, 2)[::3]]), 9, INK)
        return pl

    def paint_rim(self):
        Po = self.Po; th = np.arctan2(Po[..., 0], Po[..., 2])
        u = np.clip((self.ro - self.R) / .75, -1, 1)              # across the tube
        nz = np.sqrt(np.clip(1 - u * u, 0, 1)); nx_, nz_ = np.sin(th) * u, np.cos(th) * u
        n = np.stack([nx_, nz, nz_], -1)
        ndl = n @ self.S
        V = -self.d; spec = np.clip(((n * unit(self.S + np.array([0, 0, 0]))).sum(-1)), 0, 1)
        col = D.ramp(np.clip(ndl * .5 + .5, 0, 1), [(0, "#5e5c68"), (.5, "#aeb2ba"), (.8, "#e4e2e0"), (1, "#fff4e0")])
        hl = np.clip(((n * V).sum(-1) * .6 + ndl * .6 - .7) * 4, 0, 1)
        col = col + hl[..., None] * .5
        pl = Plane(); m = self.rim.astype(np.float32)
        pl.rgb[:] = np.clip(col, 0, 1).astype(np.float32) * m[..., None]; pl.a[:] = m
        # ink on both edges of the rolled rim (contours of the rim mask)
        cs, _ = cv2.findContours(self.rim.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        for cn in cs:
            if len(cn) < 30: continue
            pts = [(float(a), float(b)) for a, b in cn.reshape(-1, 2)[::3]]
            pl.ink(poly(pts), 7, INK)
        return pl

    def paint_inside(self, shadow="#82707a", lit_col="#f2d2a2", caustic=.8, water_col=("#24363e", "#3e5660"), sky_col="#ffdcaa"):
        BI = self.BI
        wall = BI.paint_wall(shadow=shadow, lit_col=lit_col, caustic=caustic)
        m = (self.inside & BI.wall).astype(np.float32)
        wall.rgb *= m[..., None] / np.maximum(wall.a[..., None], 1e-6) * wall.a[..., None]; wall.a[:] = m
        # rivet rows and vertical seams on the inside wall
        P = BI.P; th = np.arctan2(P[..., 0], P[..., 2]); y = P[..., 1]
        for k in range(12):
            a0 = -math.pi + k * 2 * math.pi / 12
            band = np.exp(-(((th - a0 + math.pi) % (2 * math.pi) - math.pi) * self.R / .25) ** 2)
            wall.rgb *= (1 - .3 * band * m)[..., None]
        for yy in (self.Hb * .3, self.Hb * .72):
            band = np.exp(-((y - yy) / .35) ** 2) * m
            wall.rgb *= (1 - .35 * band)[..., None]
            wall.rgb += (np.array([1, .9, .8], np.float32) * (.25 * np.exp(-((y - yy + .7) / .3) ** 2) * m)[..., None])
        # water: dark teal, the opening's sky reflected in it, ripples
        wat = (self.inside & BI.water).astype(np.float32)
        Pw = BI.Pw; dr = self.d.copy(); dr[..., 1] *= -1
        tr = (self.Hb - self.Wy) / np.maximum(dr[..., 1], 1e-6); Q = Pw + dr * tr[..., None]
        sky = (np.sqrt(Q[..., 0] ** 2 + Q[..., 2] ** 2) < self.R).astype(np.float32)
        sky = cv2.GaussianBlur(sky, (0, 0), 14)
        rr = np.sqrt(Pw[..., 0] ** 2 + Pw[..., 2] ** 2) / self.R
        base = D.ramp(np.clip(rr, 0, 1), [(0, water_col[1]), (1, water_col[0])])
        rip = .5 + .5 * np.sin(rr * 40 + np.sin(np.arctan2(Pw[..., 0], Pw[..., 2]) * 5) * 1.5)
        col = base * (1 - .5 * sky[..., None]) + np.array(D.C(sky_col), np.float32) * (sky * (.55 + .2 * rip))[..., None]
        wp = Plane(); wp.rgb[:] = np.clip(col, 0, 1).astype(np.float32) * wat[..., None]; wp.a[:] = wat
        return wall, wp

    def pt(self, P): return self.cam.pt(P)


# ====================================================================== whole figures (per camera; every shot calls these with its own view)
def _torso_pts(hx, hy, r, yaw, bottom, wide=1.0, lean=0.0):
    """the fisherman/passer-by shoulders and chest as a spline outline: broad shoulders, sloping to the frame bottom.
    yaw shifts the mass toward the side the body turns to; lean (px at the bottom) slants the body."""
    s = math.sin(math.radians(yaw)); sh = r * .18 * s
    wl, wr = (1.38 - .16 * s) * wide, (1.38 + .16 * s) * wide
    yb = bottom
    return [(hx - r * .5 + sh * .3, hy + r * .78), (hx - r * 1.05 * wide + sh, hy + r * 1.0), (hx - r * 1.3 * wl / 1.38 + sh, hy + r * 1.55),
            (hx - r * wl + sh + lean * .5, hy + r * 3.0), (hx - r * wl * 1.02 + sh + lean, yb), (hx + r * wr * 1.02 + sh + lean, yb),
            (hx + r * wr + sh + lean * .5, hy + r * 3.0), (hx + r * 1.3 * wr / 1.38 + sh, hy + r * 1.5), (hx + r * 1.08 * wide + sh, hy + r * .98),
            (hx + r * .5 + sh * .3, hy + r * .8)]

def draw_arms(p, arms, L, rd, ink):
    for a in arms:
        K.arm(p, a["sh"], a["hand"], a.get("col", NAVY), L, a.get("hr", 50), rim=RIMC, rim_dir=rd, ink=ink, w=a.get("w", 58),
              bend=a.get("bend", .15), roll=a.get("roll", None))

def fisher_fig(p, hx, hy, r, yaw, pitch, L, rd, spec, ink=14, arms_back=(), arms_front=(), view="front", bottom=2000, lean=0.0,
               wide=1.0, between=None, tex=False):
    """the fisherman from any side. view 'front' (bib, braces, pocket) or 'back' (braces crossed on the sweater, no face).
    arms_back are drawn before the body, arms_front after; between(p, bm) is called after the body, before the front arms."""
    draw_arms(p, arms_back, L, rd, ink)
    pts = _torso_pts(hx, hy, r, yaw, bottom, wide, lean)
    bm = sweater_torso(p, pts, L, rimdir=rd, ink=ink, knit_box=(hx - r * 2, hy + r * .6, hx + r * 2, bottom), R=r * 1.3)
    p.multiply(ellipse(hx, hy + r * 1.1, r * 1.1, r * .45), (.55, .5, .6), alpha=.8, blur=r * .13, clip=bm)
    s = math.sin(math.radians(yaw))
    if view == "front":
        fc = hx + r * .42 * s
        top = hy + r * 1.95
        bib_front(p, bm, fc, top, r * 1.02, L, ink=ink * .8, rimdir=rd, lean=lean)
        strap(p, bm, (fc - r * .55, top), (hx - r * .92 + r * .18 * s, hy + r * .98), L, w=r * .2, ink=ink * .65, rimdir=rd)
        strap(p, bm, (fc + r * .78, top - r * .03), (hx + r * 1.0 + r * .18 * s, hy + r * .95), L, w=r * .2, ink=ink * .65, rimdir=rd)
        roll_collar(p, hx, hy, r, L, ink=ink * .8)
        if tex:
            bibm = bib_mask(fc, top, r * 1.02, bm, lean)
            cloth_tex(p, bibm, (hx - r * 2, top, hx + r * 2, bottom), seed=7, dark="#5a3a14", lit="#ffe8b0", scale=r / 195)
    else:
        # the trousers' back waist (yellow oilskin) and the braces crossed between the shoulder blades
        wy = hy + r * 3.05
        wb = poly([(hx - r * 1.6, wy + r * .05), (hx + r * 1.6, wy - r * .05), (hx + r * 1.7, bottom), (hx - r * 1.7, bottom)])
        tmp = Plane()
        form(tmp, wb, BIB, light=L, shade="#6a4a26", core=.0, grad=.8, bounce="#c8964a", rim="#ffd890", rim_dir=rd, rim_px=10, ink=0, R=r)
        wm = rast(wb).full() * bm
        p.rgb[:] = tmp.rgb * wm[..., None] + p.rgb * (1 - (tmp.a * wm)[..., None])
        p.ink(wb, ink * .8, clip=bm)
        for sg in (-1, 1):
            a = (hx + sg * r * .95, hy + r * 1.0); b = (hx - sg * r * .55, wy + r * .05)
            strap(p, bm, b, a, L, w=r * .2, ink=ink * .65, rimdir=rd, buckle=False)
        p.multiply(ellipse(hx, hy + r * 1.0, r * .9, r * .3), (.5, .45, .55), alpha=.6, blur=r * .12, clip=bm)
        # collar from behind: a thick knit roll
        col = spline([(hx - r * .85, hy + r * .7), (hx, hy + r * .95), (hx + r * .85, hy + r * .7), (hx + r * .9, hy + r * .98), (hx, hy + r * 1.22), (hx - r * .9, hy + r * .98)], t=.8)
        form(p, col, "#2c3c54", light=L, shade="#141a28", core=.1, rim=RIMC, rim_dir=rd, rim_px=8, ink=ink * .8, R=30, ao=.7, ao_r=24)
    if tex:
        knit_lit(p, bm, (hx - r * 2.2, hy + r * .9, hx + r * 2.2, bottom), r / 195)
        sweater_folds(p, bm, hx, hy, r, lean)
    if between: between(p, bm)
    draw_arms(p, arms_front, L, rd, ink)
    if view == "front":
        fish_head(p, hx, hy, r, yaw, pitch, L, rd, ink, spec)
    else:
        back_head(p, hx, hy, r, yaw, pitch, L, rd, ink)
    return bm

def bib_mask(fc, top, r, bm, lean=0.0, bottom=2000, width=1.0):
    w0, w1 = r * .7 * width, r * .95 * width
    bib = spline([(fc - w0 * .95, top + r * .25), (fc - w0 * .85, top + r * .03), (fc + w0 * 1.1, top - r * .01), (fc + w0 * 1.25, top + r * .2),
                  (fc + w1 * 1.1 + lean, bottom), (fc - w1 * .85 + lean, bottom)], t=.5)
    return rast(bib).full() * bm

def cloth_tex(p, m, box, seed=0, dark="#3a2a1a", lit="#fff0d0", scale=1.0):
    """oilskin / wool wear that survives a blur and the flat gate: big soft mottles light and dark, short creases, scuffs"""
    rg = np.random.default_rng(seed); x0, y0, x1, y1 = box
    K.mottle(p, m, box, dark, n=14, r=(50 * scale, 150 * scale), a=.28, seed=seed)
    for _ in range(10):
        x, y, rr = rg.uniform(x0, x1), rg.uniform(y0, y1), rg.uniform(40, 110) * scale
        p.add(ellipse(x, y, rr, rr * .6), D.C(lit), alpha=.16, blur=rr * .5, clip=m)
    for _ in range(26):
        x, y = rg.uniform(x0, x1), rg.uniform(y0, y1); ln = rg.uniform(40, 120) * scale; a = rg.uniform(-.5, .5) + math.pi / 2
        pts = [(x + math.cos(a) * ln * t + math.sin(t * 3) * 6 * scale, y + math.sin(a) * ln * t) for t in np.linspace(0, 1, 6)]
        p.stroke(pts, 2 * scale, 7 * scale, dark, alpha=.45, clip=m, taper=(.3, .6), blur=1.5)
        p.stroke([(px + 5 * scale, py) for px, py in pts], 1.5 * scale, 4 * scale, lit, alpha=.35, clip=m, taper=(.3, .6), blur=1)

def knit_lit(p, m, box, scale=1.0):
    """lit stitches on the navy jumper so its dark side never reads as one flat block"""
    x0, y0, x1, y1 = box; st = 30 * scale
    for i, x in enumerate(np.arange(x0, x1, st * 2)):
        for y in np.arange(y0 + (i % 2) * st * .5, y1, st):
            p.stroke([(x - st * .38, y), (x, y + st * .5), (x + st * .38, y)], st * .14, st * .14, "#7488a8", alpha=.32, clip=m, taper=(.2, .2))
    for x in np.arange(x0 + st, x1, st * 4):     # ribs: cable columns
        p.stroke([(x, y0), (x + 6 * scale, (y0 + y1) / 2), (x, y1)], st * .3, st * .3, "#0a0e18", alpha=.35, clip=m, taper=(0, 0), blur=2)

def sweater_folds(p, m, hx, hy, r, lean=0.0):
    K.folds(p, m, [[(hx - r * 1.3, hy + r * 1.35), (hx - r * .9, hy + r * 2.0), (hx - r * 1.1 + lean * .3, hy + r * 2.9)],
                   [(hx + r * 1.25, hy + r * 1.4), (hx + r * 1.0, hy + r * 2.1), (hx + r * 1.25 + lean * .3, hy + r * 3.0)],
                   [(hx - r * 1.5, hy + r * 3.2), (hx + lean * .5, hy + r * 3.45), (hx + r * 1.5, hy + r * 3.25)]],
            w=70 * r / 195, dark="#05070c", lit="#8a9cbc", a=.55, blur=12, light2=(-1, -.4))

def back_head(p, hx, hy, r, yaw, pitch, L, rd, ink):
    """the fisherman's head from behind (yaw ~ +-115..160). The ear sticks out PAST the silhouette on the side the face turns to
    (a C, drawn before the ball so the ball covers its inner half), one clean cheek line curving from under the ear toward the
    chin, the grey beard edge peeking past the jaw, a warm cheek shade, the beanie with its crown fold. Never a blank disc."""
    side = -1 if yaw < 0 else 1
    turn = min(1.0, max(0.0, (180 - abs(yaw)) / 70.0))          # 0 = straight back, 1 = nearly profile
    ex, ey = hx + side * r * (1.0 - .04 * turn), hy + r * .12
    er = r * .24
    form(p, ellipse(ex, ey, er * .7, er), "#f4ede6", light=L, shade="#b9a6a4", core=.2, rim=RIMC, rim_dir=rd, rim_px=4, ink=ink * .8, R=er)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim_dir=rd, ink=ink, spec=dict(eyes="none", mouth="none", ears=False), face=False, shade="#b9a6a4")
    K.short_beard(p, hx, hy, r, yaw, pitch, "#b8b0ac", L, rim_dir=rd, ink=ink * .73, seed=2, top=-50)
    hm = rast(ellipse(hx, hy, r * .99, r * .99)).full()
    # inner ear: the C's inside line just outside the silhouette
    arc = [(ex + side * er * .3 * math.cos(t), ey + er * .55 * math.sin(t)) for t in np.linspace(-1.5, 1.5, 12)]
    p.stroke(arc, ink * .35, ink * .25, INK, alpha=.8, taper=(.2, .3))
    # cheek: warm shade and one line from under the ear curving down toward the hidden chin
    p.add(ellipse(hx + side * r * .7, hy + r * .3, r * .22, r * .18), "#f0b0a4", alpha=.35 * turn + .1, blur=r * .07, clip=hm)
    cl = [(hx + side * r * (.86 - .25 * t * t), hy + r * (.28 + .5 * t)) for t in np.linspace(0, 1, 10)]
    p.stroke(cl, ink * .5, ink * .2, INK, alpha=.85, clip=hm, taper=(.15, .8))
    K.beanie(p, hx, hy, r, yaw, pitch, CAP, L, rim_dir=rd, ink=ink, cuff_lo=14, cuff_hi=36)
    fold = [(hx + r * .55 * math.cos(t), hy - r * .62 - r * .1 * math.sin(t)) for t in np.linspace(.3, 2.8, 12)]
    p.stroke(fold, ink * .4, ink * .2, "#3a1410", alpha=.65, taper=(.4, .4))

def legs_walk(p, hips, feet, r, L, rd, ink=8, col="#4a5670", shoe="#3a2a2a", knee=None):
    """two trouser legs from the hip points to the feet (each foot = (x, y, toe_dir)); knee: per-leg knee offsets (px)"""
    out = []
    for i, ((hx_, hy_), (fx, fy, td)) in enumerate(zip(hips, feet)):
        kx, ky = ((hx_ + fx) / 2, (hy_ + fy) / 2)
        if knee: kx += knee[i][0]; ky += knee[i][1]
        leg = D.taper_poly([(hx_, hy_), (kx, ky), (fx, fy - r * .3)], r * .62, r * .5, taper=(0, 0))
        form(p, leg, col, light=L, shade="#262a40", core=.15, grad=.7, rim=RIMC, rim_dir=rd, rim_px=5, ink=ink, R=r * .3)
        sh = spline([(fx - r * .3 * td, fy - r * .45), (fx + r * .25 * td, fy - r * .45), (fx + r * .62 * td, fy - r * .1), (fx + r * .55 * td, fy + r * .02),
                     (fx - r * .32 * td, fy + r * .02)], t=.7)
        form(p, sh, shoe, light=L, shade="#1a1214", core=.2, rim=RIMC, rim_dir=rd, rim_px=3, ink=ink * .8, R=8)
        out.append((fx, fy))
    return out

def pb_fig(p, hx, hy, r, yaw, pitch, L, rd, spec, ink=12, arms_back=(), arms_front=(), bottom=2000, lean=0.0, between=None,
           glasses=True, wide=.92):
    """the passer-by: tan zipped coat, scarf-less, brown hair, round glasses"""
    draw_arms(p, arms_back, L, rd, ink)
    pts = _torso_pts(hx, hy, r, yaw, bottom, wide, lean)
    s = math.sin(math.radians(yaw)); zc = hx + r * .35 * s
    m = coat_torso(p, pts, L, rd, ink=ink, R=r * 1.2,
                   folds_=[[(hx - r * .6, hy + r * 1.6), (hx - r * .7 + lean * .3, hy + r * 3.2)], [(hx + r * .7, hy + r * 1.5), (hx + r * .85 + lean * .3, hy + r * 3.0)]],
                   zip_=[(zc, hy + r * 1.05), (zc + lean * .4, min(bottom, hy + r * 4.5))])
    # collar of the coat: two lapels standing
    for sg in (-1, 1):
        lap = poly([(hx + sg * r * .15 + r * .1 * s, hy + r * .92), (hx + sg * r * .75, hy + r * .78), (hx + sg * r * .8, hy + r * 1.1), (hx + sg * r * .25 + r * .1 * s, hy + r * 1.25)])
        form(p, lap, mix(COAT, "#ffffff", .08), light=L, shade=COAT_SH, core=.1, rim=RIMC, rim_dir=rd, rim_px=5, ink=ink * .7, R=20)
    p.multiply(ellipse(hx, hy + r * 1.05, r * .9, r * .35), (.6, .52, .55), alpha=.7, blur=r * .1, clip=m)
    if between: between(p, m)
    draw_arms(p, arms_front, L, rd, ink)
    pb_head(p, hx, hy, r, yaw, pitch, L, rd, ink, spec, glasses=glasses)
    return m

def sweat_drop(p, x, y, s=1.0, a=1.0):
    d = spline([(x, y - 30 * s), (x + 13 * s, y), (x, y + 13 * s), (x - 13 * s, y)], t=.7)
    form(p, d, "#a8d8f0", light=(-.4, -.6, .6), shade="#4a8ab0", core=.1, ink=5 * s, R=10 * s)
    p.flat(ellipse(x - 4 * s, y - 2 * s, 3.5 * s, 5 * s), "#ffffff", alpha=.9 * a)


def _rot(pt, c, ang):
    a = math.radians(ang); x, y = pt[0] - c[0], pt[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))

def pb_full(p, x, ground, r, L, rd, spec, yaw=35, bend=0.0, legs=("stand",), arms=None, ink=9, lid_at=None, pitch=None, legk=1.0):
    """the passer-by standing / walking / bending, full body, on the boards at (x, ground). r = head radius.
    bend: torso angle (deg, + = leaning forward toward screen right). legs: ('stand',) or ('walk', phase 0..3).
    arms: dict(near=(hand x, y), far=(hand x, y)) in absolute px, else hanging. lid_at: (cx, cy) the lid held there."""
    hip = (x, ground - r * 2.7 * legk)       # legk < 1: legs foreshortened for a high camera
    # legs
    if legs[0] == "walk":
        ph = legs[1]
        stride = [(-.55, .5), (-.1, .05), (.5, -.55), (.05, -.1)][ph]
        lift = [(0, 0), (0, .35), (0, 0), (.35, 0)][ph]
        feet = [(x + stride[0] * r * 1.6, ground - lift[0] * r, 1), (x + stride[1] * r * 1.6, ground - lift[1] * r, 1)]
        knees = [(r * .15, -r * .1 - lift[0] * r * .5), (r * .15, -r * .1 - lift[1] * r * .5)]
    else:
        spread = .25 + bend / 90 * .35
        feet = [(x - r * spread, ground, 1), (x + r * spread + r * .15, ground - 2, 1)]
        knees = [(r * .25 * bend / 45, r * .05), (r * .3 * bend / 45, r * .05)]
    p.multiply(ellipse(x + r * .3, ground + 3, r * 1.5, r * .22), (.42, .32, .38), alpha=.75, blur=5)
    hips = [(hip[0] - r * .32, hip[1]), (hip[0] + r * .32, hip[1])]
    legs_walk(p, [hips[0]], [feet[0]], r, L, rd, ink=ink * .9, knee=[knees[0]])
    # torso: the coat as a rotated outline about the hip
    hy = hip[1] - r * 3.0
    pts = _torso_pts(x, hy, r, yaw, hip[1] + r * .35, .9, 0)
    pts = [_rot(q, hip, bend) for q in pts]
    head = _rot((x, hy), hip, bend * 1.1)
    shn = _rot((x + r * 1.0, hy + r * 1.25), hip, bend); shf = _rot((x - r * .95, hy + r * 1.25), hip, bend)
    arms = arms or {}
    far_h = arms.get("far", (shf[0] - r * .25, shf[1] + r * 1.7))
    near_h = arms.get("near", (shn[0] + r * .3, shn[1] + r * 1.7))
    K.arm(p, shf, far_h, mix(COAT, "#000000", .12), L, r * .3, rim=RIMC, rim_dir=rd, ink=ink, w=r * .36, bend=-.12)
    if lid_at: lid(p, lid_at[0], lid_at[1], r * .62, r * .26, rot=0, L=L, rd=rd, ink=ink * .8)
    legs_walk(p, [hips[1]], [feet[1]], r, L, rd, ink=ink * .9, knee=[knees[1]])
    m = coat_torso(p, pts, L, rd, ink=ink, R=r * 1.1,
                   zip_=[_rot((x + r * .35 * math.sin(math.radians(yaw)), hy + r * 1.05), hip, bend), _rot((x + r * .38 * math.sin(math.radians(yaw)), hip[1] + r * .3), hip, bend)],
                   hem=[_rot((x - r * 1.1, hip[1] + r * .2), hip, bend), _rot((x + r * 1.25, hip[1] + r * .25), hip, bend)])
    for sg in (-1, 1):
        lap = poly([_rot(q, hip, bend) for q in [(x + sg * r * .15 + r * .1, hy + r * .92), (x + sg * r * .75, hy + r * .78), (x + sg * r * .8, hy + r * 1.1), (x + sg * r * .25 + r * .1, hy + r * 1.25)]])
        form(p, lap, mix(COAT, "#ffffff", .08), light=L, shade=COAT_SH, core=.1, rim=RIMC, rim_dir=rd, rim_px=4, ink=ink * .7, R=10)
    K.arm(p, shn, near_h, COAT, L, r * .3, rim=RIMC, rim_dir=rd, ink=ink, w=r * .38, bend=.15)
    pb_head(p, head[0], head[1], r, yaw, min(40, bend * .7) if pitch is None else pitch, L, rd, ink, spec)
    return dict(head=head, hip=hip, feet=feet)
