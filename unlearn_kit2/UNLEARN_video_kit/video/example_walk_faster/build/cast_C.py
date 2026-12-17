"""cast_C.py - Artist C's cast and sets for walk_faster shots 8-18, 32, 37 (the gait lab, the study, the phone zombie at the PULL
door; the stair top and the pillar on A's Hallway).

Base: cc_base_C.py (private copy of the house ball head, faces, hair, hats, beards, forms) and agents/artist/kit/depthlight.py.
Shared characters (planner, Beanie Man, phone zombie, follower) and A's Hallway come from build/walk_cast.py (Artist A, read only).

  kept states      every drawing of a shot is painted once, finished with the light pass and ONE fixed grade per shot, kept in
                   build/cache_C/ as a full frame or a trimmed sprite; per frame a shot only places images
  Lab              the gait lab as a 3D box layout (metres; x across, y up, z down the corridor) projected through cc_base_C.Cam and
                   painted flat + light: mint-white walls with a sage wainscot, warm grey vinyl, ceiling light panels, the two-lane
                   grey walkway mat with cyan-grey sensor stripes, gait cameras on tripods, posters, a bench, a plant, the far
                   frosted window (the source behind the subject). Palette LAB / EXIT (the exit corridor greener and dimmer).
  researcher       grey side hair + a tuft (flat or blown straight up), round glasses, pale lab coat, light-blue shirt, mustard tie,
                   pens in the breast pocket; chest-up any yaw / pitch
  walker1/walker2  fit 45-year-olds: walker 1 short dark bob + green cardigan; walker 2 short ginger hair + beard + plaid shirt
  props            clipboard (paper states lettered in perspective), folder tower + trolley with the '904' plate, cake with '4' '5'
                   candles, party hat, glass PULL door, loading ring
No grain. Light: the source behind the figures, glow, haze, rim, warm front fill; faces stay white; shadows warm."""
import sys, os, math, hashlib, json
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cc_base_C as K
from cc_base_C import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH

try:
    import walk_cast as WC          # Artist A's shared cast (read only)
except Exception as _e:              # noqa
    WC = None

# ------------------------------------------------------------------ cast colours
COAT, COAT_SH = "#d2cdc2", "#80766c"          # the lab coat: pale warm grey-white (never as white as a face), warm shade
SHIRT, SHIRT_SH = "#a9c4dc", "#4e6478"
TIE, TIE_SH = "#d9a23a", "#7a4a14"
GREY_HAIR, GREY_HAIR_SH = "#d2ccc6", "#968a84"
GLASS_RIM = "#3a2c2a"
CARD_GREEN, CARD_GREEN_SH = "#4f8a5e", "#1e3e2a"       # walker 1's cardigan
TOP_CREAM = "#efe4cf"
W1_HAIR, W1_HAIR_SH = "#3a2824", "#140a0a"
W2_HAIR, W2_HAIR_SH = "#c0642e", "#5a240e"          # walker 2: ginger
PLAID, PLAID_SH, PLAID_LINE = "#b8483e", "#5a1a1a", "#2a2e4a"
PARTY = ("#e8506a", "#f2c23a", "#4aa8d8")

# the lab palette (one palette for every lab shot; only the light changes)
LAB = dict(wall="#a08a70", wall_sh="#6a5444", wain="#5a8474", wain_sh="#34443a", skirt="#4a3226", floor="#866c50", floor_sh="#4e3e30",
           ceil="#938268", panel="#fff4dc", mat="#88847a", mat_edge="#5a4a40", stripe="#6a9ca6", stripe_lit="#fff1c8",
           door="#b98a5a", window="#fff6dc", poster=("#e8d4a8", "#c8dce0", "#f0c8b0"))
EXIT = dict(LAB, wall="#a8b4a2", wall_sh="#6a6052", wain="#6e8a70", wain_sh="#3a4636", floor="#968e7e", floor_sh="#5a5044", ceil="#aeb0a4",
            panel="#f4f2e0")


# ------------------------------------------------------------------ the kept-image cache
_SRC = [os.path.join(HERE, n) for n in ("cc_base_C.py", "cast_C.py", "walk_cast.py")] + [os.path.join(K.KIT, "depthlight.py")]
def _stamp():
    return "|".join("%d" % int(os.path.getmtime(f)) for f in _SRC if os.path.exists(f))

def _key(name, args):
    return name + "_" + hashlib.sha1(repr((name, sorted(args.items()) if isinstance(args, dict) else args, _stamp())).encode()).hexdigest()[:14]

def to_skia(rgba8):
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn() -> {name: uint8 RGBA array or (array, (x0, y0))}, painted once and kept on disk. Returns {name: (skia image, (x0, y0))}."""
    import inspect
    src = hashlib.sha1("".join(inspect.getsource(d) for d in deps).encode()).hexdigest()[:10] if deps else ""
    k = _key(name, dict(args, _src=src))
    if k in _MEM: return _MEM[k]
    idx = os.path.join(CACHE, k + ".json")
    out = {}
    if os.path.exists(idx):
        try:
            meta = json.load(open(idx))
            for nm, (fn_, x0, y0) in meta.items():
                im = cv2.imread(os.path.join(CACHE, fn_), cv2.IMREAD_UNCHANGED)
                out[nm] = (to_skia(cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)), (x0, y0))
            _MEM[k] = out; return out
        except Exception:
            out = {}
    res = fn(); meta = {}
    for nm, v in res.items():
        arr, (x0, y0) = (v if isinstance(v, tuple) else (v, (0, 0)))
        if arr.shape[2] == 3: arr = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
        f_ = "%s_%s.png" % (k, nm)
        tmp = os.path.join(CACHE, "tmp_%d_%s" % (os.getpid(), f_))
        cv2.imwrite(tmp, cv2.cvtColor(arr, cv2.COLOR_RGBA2BGRA)); os.replace(tmp, os.path.join(CACHE, f_))
        meta[nm] = (f_, int(x0), int(y0)); out[nm] = (to_skia(arr), (int(x0), int(y0)))
    tmp = idx + ".%d.tmp" % os.getpid(); json.dump(meta, open(tmp, "w")); os.replace(tmp, idx)
    _MEM[k] = out; return out


# ------------------------------------------------------------------ the finish: light pass + ONE fixed grade per shot
G_MAX = 1.3        # the total gamma cap: above ~1.3 the darks sink under warm_darks and A's navy planner / grey Beanie turn black
def grade_params(img, median=40.0):
    """tone fit (genius lessons): black point held at <= .05, the TOTAL gamma clamped to .45-2.6"""
    b = min(.05, float(np.percentile(img.max(axis=2), 1.0) * .9))
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(K.Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .75), 1.8)
        g = min(max(g_tot * g, .45), G_MAX) / g_tot
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(K.Lstar(x)) - median) < 1.0: break
    return (b, g_tot)

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.1):
    """lift the deepest shadows toward a warm brown (never blue-black): dark b stays >= 0"""
    lum = D.lum(img)[..., None]; t = np.clip(1 - lum / .22, 0, 1) ** 2
    img = img + t * k * np.array([.55, .38, .2], np.float32)
    t2 = np.clip(1 - lum / .35, 0, 1)
    img = img * (1 + t2 * np.array([.06, .02, -.22], np.float32))
    return np.clip(img, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x,y,r,col,k,falloff)], rays=dict(mask,k,length,tint,src), haze=[(y0,y1,col,k)], motes, bloom, vig, sat)"""
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32)
        if occl is not None: m = m * (1 - np.clip(occl, 0, 1))
        img = D.rays(img, rs.get("src", L.get("sun")), m, k=rs.get("k", .5), length=rs.get("length", .8), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    bl = L.get("bloom", (.8, .4, (1, .86, .66)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=max(.24, L.get("vig", .18)), col=L.get("vig_col", (.12, .08, .05)))
    img = D.tone(img, black=.02, contrast=1.04, sat=L.get("sat", .86))
    return img

def finish(layers, L, prm=None, median=40.0, occl=None):
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = grade_fixed(img, prm)
    img = warm_darks(img, max(.1, L.get("warm", .1)))
    img = np.minimum(img, L.get("cap", .985))
    img = D.soften(img, .3, 1.0)
    return img, prm

def rgba8(img, a=None):
    rgb = D.to8(img)
    al = np.full(rgb.shape[:2], 255, np.uint8) if a is None else (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    return np.dstack([rgb, al])

def sprite_of(img, a, pad=4, feather=0.0):
    if feather: a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), feather)
    ys, xs = np.nonzero(a > .004)
    if not len(xs): return np.zeros((1, 1, 4), np.uint8), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgba8(img[y0:y1, x0:x1], a[y0:y1, x0:x1]), (x0, y0)

def patch_of(img, box, feather=10):
    x0, y0, x1, y1 = [int(v) for v in box]
    h, w = y1 - y0, x1 - x0
    a = np.ones((h, w), np.float32)
    if feather:
        ramp_x = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / feather, 0, 1)
        ramp_y = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / feather, 0, 1)
        a = np.minimum(ramp_x[None, :], ramp_y[:, None])
    return rgba8(img[y0:y1, x0:x1], a), (x0, y0)


# ------------------------------------------------------------------ per-frame drawing
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def put(c, item, dx=0.0, dy=0.0, alpha=1.0):
    img, (x0, y0) = item
    if alpha >= .999:
        c.drawImage(img, x0 + dx, y0 + dy, LIN)
    elif alpha > .002:
        p = skia.Paint(Alphaf=alpha); c.drawImage(img, x0 + dx, y0 + dy, LIN, p)

def put_scaled(c, item, s, px, py, dx=0.0, dy=0.0, alpha=1.0, rot=0.0):
    """a sprite scaled by s (and turned by rot degrees) about the screen point (px, py)"""
    c.save(); c.translate(px + dx, py + dy)
    if rot: c.rotate(rot)
    c.scale(s, s); c.translate(-px, -py); put(c, item, alpha=alpha); c.restore()


# ====================================================================== 3D helpers for the painted sets
def cam_clip(cam, pts, near=.08):
    """world polygon -> screen points, clipped at the near plane (Sutherland-Hodgman in camera space)"""
    P = [cam.cam(v3(*p)) for p in pts]
    out = []
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        ina, inb = a[2] > near, b[2] > near
        if ina: out.append(a)
        if ina != inb:
            t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
    return [(cam.cx + cam.f * q[0] / q[2], cam.cy - cam.f * q[1] / q[2]) for q in out]

def wpoly(cam, pts):
    s = cam_clip(cam, pts)
    return poly(s) if len(s) >= 3 else None

def wquad_y(cam, x0, x1, y, z0, z1):           # horizontal rectangle (floor / ceiling)
    return wpoly(cam, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)])

def wquad_x(cam, x, y0, y1, z0, z1):           # rectangle in a side wall
    return wpoly(cam, [(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)])

def wquad_z(cam, x0, x1, y0, y1, z):           # rectangle facing the lens (far wall)
    return wpoly(cam, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])

def wline(cam, a, b, n=2):
    s = cam_clip(cam, [a, b, b])
    return s[:2] if len(s) >= 2 else None


# ====================================================================== THE GAIT LAB (painted corridor)
class Lab:
    """the mat corridor: x -HW..HW, floor y 0, ceiling HC, from z Z0 to the far wall at ZF. The mat (two lanes) runs down the middle.
    pal = LAB or EXIT. Painted onto two planes (far = beyond zsplit, blurred a touch; near)."""
    HW, HC, Z0, ZF = 2.7, 3.1, -6.0, 26.0
    MAT_W, MAT_Z0, MAT_Z1 = 1.15, 0.0, 22.0

    def __init__(self, cam, pal=LAB, lit_stripes=(), seed=8, window=True, mat=True, props=True, doors=True, exit_door=None):
        self.cam, self.pal, self.lit, self.seed = cam, pal, set(lit_stripes), seed
        self.window, self.mat, self.props, self.doors, self.exit_door = window, mat, props, doors, exit_door

    def panels(self):
        """ceiling light panels (centre x, z) every 2.6 m"""
        return [(0.0, z) for z in np.arange(1.0, self.ZF - 1, 2.6)]

    def paint(self, far, near=None, L=(.1, -.5, .8)):
        near = near if near is not None else far
        c, p, HW, HC, Z0, ZF = self.cam, self.pal, self.HW, self.HC, self.Z0, self.ZF
        r_ = np.random.default_rng(self.seed)
        # floor, walls, ceiling: flat + a gradient toward the far end (lighter, the window light)
        pl = far
        sh = wquad_y(c, -HW, HW, 0, Z0, ZF)
        if sh: pl.flat(sh, p["floor"])
        for sx in (-1, 1):
            s = wquad_x(c, sx * HW, 0, HC, Z0, ZF)
            if s: pl.flat(s, p["wall"])
            s = wquad_x(c, sx * HW, 0, 1.05, Z0, ZF)
            if s: pl.flat(s, p["wain"])
            s = wquad_x(c, sx * HW, 1.02, 1.08, Z0, ZF)
            if s: pl.flat(s, mix(p["wain"], "#ffffff", .35))
            s = wquad_x(c, sx * HW, 0, .12, Z0, ZF)
            if s: pl.flat(s, p["skirt"])
        s = wquad_y(c, -HW, HW, HC, Z0, ZF)
        if s: pl.flat(s, p["ceil"])
        s = wquad_z(c, -HW, HW, 0, HC, ZF)
        if s: pl.flat(s, mix(p["wall"], "#ffffff", .15))
        s = wquad_z(c, -HW, HW, 0, 1.05, ZF)
        if s: pl.flat(s, mix(p["wain"], "#ffffff", .2))
        # floor tiles: faint seams (0.6 m grid), darker toward the walls (AO)
        for x in np.arange(-HW, HW + .01, .6):
            ln = wline(c, (x, 0.001, max(Z0, .3)), (x, 0.001, ZF))
            if ln: pl.stroke(ln, 2, 1, mix(p["floor"], "#000000", .14), alpha=.35, taper=(0, 0))
        for z in np.arange(0.6, ZF, .6):
            ln = wline(c, (-HW, 0.001, z), (HW, 0.001, z))
            if ln: pl.stroke(ln, max(1, 120 / max(1, c.depth((0, 0, z)))), 1, mix(p["floor"], "#000000", .14), alpha=.3, taper=(0, 0))
        for sx in (-1, 1):            # AO along the wall foot, a soft dark strip on the floor and a soft dark wall corner at the ceiling
            s = wquad_y(c, sx * HW - sx * .45, sx * HW, 0.002, Z0, ZF)
            if s: pl.multiply(s, (.78, .72, .7), alpha=.7, blur=14)
            s = wquad_x(c, sx * HW, HC - .3, HC, Z0, ZF)
            if s: pl.multiply(s, (.84, .8, .78), alpha=.6, blur=10)
        # the far window: frosted panes (the source behind the subject)
        if self.window:
            s = wquad_z(c, -1.6, 1.6, .9, 2.7, ZF - .01)
            if s: pl.flat(s, "#4a4440")
            for (x0, x1) in ((-1.52, -.04), (.04, 1.52)):
                s = wquad_z(c, x0, x1, .98, 2.62, ZF - .02)
                if s: pl.grad(s, [(0, p["window"]), (1, mix(p["window"], "#e8d8b0", .4))], c.pt((0, 2.6, ZF)), c.pt((0, 1, ZF)))
        # ceiling panels
        for (x, z) in self.panels():
            s = wquad_y(c, x - .7, x + .7, HC - .005, z - .35, z + .35)
            if s:
                pl.flat(s, mix(p["panel"], "#c8c0b0", .25))
                s2 = wquad_y(c, x - .62, x + .62, HC - .006, z - .29, z + .29)
                if s2: pl.flat(s2, p["panel"])
        # doors in the side walls (frames + frosted glass slots) and posters
        if self.doors:
            for sx, z in ((1, 7.5), (-1, 12.0), (1, 17.5)):
                s = wquad_x(c, sx * (HW - .005), 0, 2.2, z - .55, z + .55)
                if s: pl.flat(s, p["door"])
                s = wquad_x(c, sx * (HW - .006), 1.3, 1.9, z - .3, z + .05)
                if s: pl.flat(s, "#e8eee8")
                for zz in (z - .55, z + .55):
                    ln = wline(c, (sx * (HW - .01), 0, zz), (sx * (HW - .01), 2.2, zz))
                    if ln: pl.stroke(ln, 5, 3, mix(p["door"], "#000000", .5), taper=(0, 0))
                ln = wline(c, (sx * (HW - .01), 2.2, z - .55), (sx * (HW - .01), 2.2, z + .55))
                if ln: pl.stroke(ln, 5, 3, mix(p["door"], "#000000", .5), taper=(0, 0))
                hx_, hy_ = c.pt((sx * (HW - .03), 1.0, z + .4))
                if c.depth((sx * HW, 1, z)) > .3: pl.flat(ellipse(hx_, hy_, 5, 4), "#d8d0c0")
            for k, (sx, z0, z1, y0, y1) in enumerate(((-1, 3.2, 5.0, 1.4, 2.3), (1, 10.5, 11.8, 1.4, 2.2), (-1, 15.0, 16.4, 1.45, 2.25))):
                s = wquad_x(c, sx * (HW - .005), y0, y1, z0, z1)
                if s:
                    pl.flat(s, p["poster"][k % 3])
                    pl.ink(s, 3, mix(p["poster"][k % 3], "#000000", .5))
                    # a walking-figure diagram: footprints along a line
                    for j in range(5):
                        zz = z0 + (z1 - z0) * (.15 + .17 * j); yy = y0 + (y1 - y0) * (.35 + .25 * (j % 2))
                        q = c.pt((sx * (HW - .01), yy, zz)); d = c.depth((sx * HW, yy, zz))
                        if d > .3: pl.flat(ellipse(q[0], q[1], 60 / d, 100 / d), "#5a4a40", alpha=.7)
        # wall clock (far left)
        q = c.pt((-(HW - .01), 2.45, 9.0)); d = c.depth((-HW, 2.45, 9.0))
        if d > .5:
            rr = 230 / d
            form(pl, ellipse(q[0], q[1], rr * .55, rr), "#f4f0e6", light=L, shade="#9a9080", ink=3, R=rr * .3)
            pl.stroke([(q[0], q[1]), (q[0] - rr * .1, q[1] - rr * .6)], 3, 2, INK); pl.stroke([(q[0], q[1]), (q[0] + rr * .25, q[1] + rr * .1)], 3, 2, INK)
        # the mat: two lanes, a dark rubber edge, sensor stripes across (lit ones glow cream)
        if self.mat:
            MW, mz0, mz1 = self.MAT_W, self.MAT_Z0, self.MAT_Z1
            s = wquad_y(c, -MW - .06, MW + .06, .004, mz0 - .06, mz1 + .06)
            if s:
                near.multiply(s, (.6, .55, .52), alpha=.6, blur=6)
                near.flat(s, p["mat_edge"])
            s = wquad_y(c, -MW, MW, .006, mz0, mz1)
            if s: near.flat(s, p["mat"])
            ln = wline(c, (0, .007, mz0), (0, .007, mz1))
            if ln: near.stroke(ln, 6, 2, "#eeeae0", alpha=.9, taper=(0, 0))
            for i, z in enumerate(np.arange(mz0 + .5, mz1 - .2, .55)):
                for lane in (-1, 1):
                    x0, x1 = (-MW + .08, -.06) if lane < 0 else (.06, MW - .08)
                    s = wquad_y(c, x0, x1, .007, z - .07, z + .07)
                    if s:
                        lit = (i, lane) in self.lit
                        near.flat(s, p["stripe_lit"] if lit else p["stripe"])
            # start / finish tape at both ends
            for z in (mz0 + .15, mz1 - .15):
                s = wquad_y(c, -MW, MW, .008, z - .05, z + .05)
                if s: near.flat(s, "#f2f0ea")
        # props: gait cameras on tripods, a bench with a folded jacket, a plant, a cable run
        if self.props:
            for sx, z in ((-1, 4.0), (1, 9.5), (-1, 15.5), (1, 20.5)):
                self.tripod(near if c.depth((sx * 2.0, 1, z)) < 6 else far, sx * 2.05, z, L)
            self.bench(far if c.depth((1.9, .4, 13.5)) > 6 else near, 2.25, 13.5, L)
            self.plant(far if c.depth((-2.2, .5, 19)) > 6 else near, -2.25, 19.0, L)
        return far, near

    def tripod(self, pl, x, z, L):
        c = self.cam; top = (x, 1.45, z)
        d = c.depth(top)
        if d < .4: return
        k = 1000 / d / 1000 * c.f
        for dx, dz in ((-.22, -.15), (.22, -.15), (0, .25)):
            ln = wline(c, top, (x + dx, 0, z + dz))
            if ln: pl.stroke(ln, max(2, .03 * k), max(2, .025 * k), "#3a3634", taper=(0, 0))
        q = c.pt(top); w_, h_ = .2 * k, .13 * k
        form(pl, spline([(q[0] - w_, q[1] - h_), (q[0] + w_, q[1] - h_), (q[0] + w_, q[1] + h_ * .4), (q[0] - w_, q[1] + h_ * .4)], t=.3),
             "#2e2c2c", light=L, shade="#121010", ink=max(2, k * .012), R=w_ * .3)
        pl.flat(ellipse(q[0] - (x > 0 and 1 or -1) * w_ * .2, q[1] - h_ * .3, h_ * .45, h_ * .45), "#4a6a80")
        pl.flat(ellipse(q[0] - (x > 0 and 1 or -1) * w_ * .2 - h_ * .12, q[1] - h_ * .42, h_ * .14, h_ * .14), "#e8f4ff", alpha=.8)
        pl.flat(ellipse(q[0] + w_ * .7, q[1] - h_ * .7, max(2, h_ * .1), max(2, h_ * .1)), "#ff4a3a")

    def bench(self, pl, x, z, L):
        c = self.cam
        s = wpoly(c, [(x - .45, .45, z - .9), (x - .45, .45, z + .9), (x - .0, .45, z + .9), (x - .0, .45, z - .9)])
        if s: form(pl, s, "#8a6a4e", light=L, shade="#4a3428", ink=3, R=8)
        for zz in (z - .8, z + .8):
            ln = wline(c, (x - .3, .45, zz), (x - .3, 0, zz))
            if ln: pl.stroke(ln, 6, 5, "#3a3432", taper=(0, 0))
        s = wpoly(c, [(x - .35, .46, z - .2), (x - .35, .62, z - .1), (x - .1, .62, z + .3), (x - .1, .46, z + .4)])
        if s: form(pl, s, "#c0603a", light=L, shade="#6a2a18", ink=3, R=8)

    def plant(self, pl, x, z, L):
        c = self.cam; q = c.pt((x, .35, z)); d = c.depth((x, .35, z))
        if d < .5: return
        k = c.f / d
        form(pl, poly([(q[0] - .2 * k, q[1] - .2 * k), (q[0] + .2 * k, q[1] - .2 * k), (q[0] + .15 * k, q[1] + .35 * k), (q[0] - .15 * k, q[1] + .35 * k)]),
             "#c8785a", light=L, shade="#6a3424", ink=3, R=10)
        r_ = np.random.default_rng(3)
        for i in range(9):
            a = math.radians(-90 + r_.uniform(-60, 60)); ln = r_.uniform(.5, .9) * k
            tip = (q[0] + math.cos(a) * ln, q[1] - .2 * k + math.sin(a) * ln)
            form(pl, spline([(q[0], q[1] - .2 * k), ((q[0] + tip[0]) / 2 + .08 * k, (q[1] - .2 * k + tip[1]) / 2), tip,
                             ((q[0] + tip[0]) / 2 - .08 * k, (q[1] - .2 * k + tip[1]) / 2)], t=.8), "#5a8a4a", light=L, shade="#24441e", ink=2, R=6)


def lab_glows(lab, k=.35, r=260, far_k=.85, dmax=14.0):
    """the light layer for a lab picture: each ceiling panel and the far window glow (warm white). Apply these to the BACKGROUND
    plane (bg_glow) so the source stays behind the figures and never washes a face."""
    c = lab.cam; out = []
    for (x, z) in lab.panels():
        d = c.depth((x, lab.HC, z))
        if d < .5 or d > dmax: continue
        q = c.pt((x, lab.HC - .05, z))
        if -300 < q[0] < W + 300 and -300 < q[1] < H + 300:
            out.append((q[0], q[1], max(60, r * 6 / d), (1, .95, .84), k))
    if lab.window:
        q = c.pt((0, 1.8, lab.ZF)); d = c.depth((0, 1.8, lab.ZF))
        out.append((q[0], q[1], max(160, 4200 / d), (1, .9, .7), far_k, 1.3))      # the warm back light down the walkway
    return out


def bg_glow(pl, glows):
    """glows painted into an opaque background plane (before the figures are composed over it)"""
    for g in glows:
        pl.rgb[:] = D.glow(pl.rgb, g[0], g[1], g[2], g[3], k=g[4], falloff=g[5] if len(g) > 5 else 2.0)


# ====================================================================== heads
def glasses(p, hx, hy, r, yaw, pitch, ink=10, low=0.0, glint=True):
    """round thin frames over the eyes; arms back to the ears. low > 0 slides them down the nose (fraction of r)"""
    pts = []
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r * 1.04, sg * 26, -4 - low * 40, yaw, pitch)
        pts.append((x, y, z))
        if z < .12: continue
        sq = max(.3, z); rx, ry = r * .19 * sq ** .85, r * .19
        ring = ellipse(x, y, rx, ry)
        p.flat(ring, "#ffffff", alpha=.12)
        p.ink(ring, max(3, r * .035), GLASS_RIM)
        if glint: p.stroke([(x - rx * .5, y - ry * .55), (x - rx * .1, y - ry * .7)], max(2, r * .025), 1, "#ffffff", alpha=.8, taper=(.2, .4))
    (x0, y0, z0), (x1, y1, z1) = pts
    if z0 > .12 and z1 > .12:
        bx, by, bz = K.on_ball(hx, hy, r * 1.06, 0, -2 - low * 40, yaw, pitch)
        p.stroke([(x0 + (bx - x0) * .55, y0 - r * .02), (bx, by - r * .04), (x1 + (bx - x1) * .55, y1 - r * .02)], max(3, r * .03), max(3, r * .03), GLASS_RIM, taper=(0, 0))
    for sg in (-1, 1):            # the arm: from the outer rim back to the ear, only the part on the visible side of the ball
        seg = [K.on_ball(hx, hy, r * 1.03, sg * lo, 2 - low * 20 * (1 - (lo - 44) / 48), yaw, pitch) for lo in np.linspace(44, 94, 12)]
        vis = [(x, y) for x, y, z in seg if z > -.02]
        if len(vis) >= 2:
            p.stroke(vis, max(3, r * .032), max(2, r * .026), GLASS_RIM, taper=(0, .15))

def hair_tuft(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, col=GREY_HAIR, shade=GREY_HAIR_SH, up=0.0, locks=((-26, .3, .11), (-2, .38, .12), (22, .32, .1)), lat=78):
    """billboard locks rising from the crown (genius lesson: build the base across the lock's screen direction).
    up 0 = combed over to one side; 1 = blown straight up and tall"""
    bx, by, bz = K.on_ball(hx, hy, r, 0, lat, yaw, pitch)
    for k, (ang, ln, wd) in enumerate(locks):
        a = math.radians(ang * (1 - up) * 1.0 + (ang * .25) * up + (1 - up) * 55)       # flat: lying over toward screen right
        ln_ = ln * (1 + up * 1.15) * (1 - (1 - up) * .15)
        d = np.array([math.sin(a), -math.cos(a)]); nrm = np.array([-d[1], d[0]])
        base = np.array([bx + (k - 1) * r * .17, by + r * .08])
        tip = base + d * r * ln_ + nrm * r * .04 * (1 - up)
        lock = spline([tuple(base - nrm * r * wd), tuple(base - nrm * r * wd * .7 + d * r * ln_ * .55), tuple(tip),
                       tuple(base + nrm * r * wd * .8 + d * r * ln_ * .45), tuple(base + nrm * r * wd)], t=.75)
        form(p, lock, col, light=L, shade=shade, core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.15, 14), ink=ink * .8, R=r * .08)

def researcher_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, hair_up=0.0, glasses_low=0.0, tuft=True):
    """grey side hair (bald crown), a grey tuft (combed / blown up), round glasses"""
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    def back(lo, la):
        a = np.abs(lo)
        top = 2 + hair_up * 16 + 3.5 * np.sin(np.radians(lo) * 12)          # a low scalloped fringe round the back only
        band = D.smoothstep(-34, -28, la) * (1 - D.smoothstep(top - 2, top + 2, la))
        return D.smoothstep(112, 124, a) * band
    g = K.sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    m = K.region_mask(g, back)
    if m.a.max() > .05:
        K.form_m(p, m, GREY_HAIR, light=L, shade=GREY_HAIR_SH, core=None, grad=.7, rim=rimc, rim_dir=rd, rim_px=max(4, r * .05),
                 ink=ink * .7, R=r * .2, smooth=.3)
        mm = m.full(); r_ = np.random.default_rng(11)
        for i in range(12):
            lo = r_.choice([-1, 1]) * r_.uniform(118, 178); la = r_.uniform(-22, -6)
            p0 = K.on_ball(hx, hy, r * 1.06, lo, la + 8, yaw, pitch); p1 = K.on_ball(hx, hy, r * 1.06, lo, la - 6, yaw, pitch)
            if p0[2] < -.05: continue
            p.stroke([p0[:2], p1[:2]], r * .03, 1.2, GREY_HAIR_SH, alpha=.5, clip=mm, taper=(.2, .6))
    for sg in (-1, 1):
        # a fluffy cloud behind each ear, projected on the ball (reads in profile and three-quarter rear)
        c0 = K.on_ball(hx, hy, r * 1.05, sg * 110, 6 + hair_up * 10, yaw, pitch)
        if -.15 < c0[2] < .5:
            pts = []
            for j in range(18):
                t = j / 18.0 * 2 * math.pi; bump = 1 + .16 * (j % 2)
                lo = sg * 110 + math.cos(t) * 22 * bump * (1 + hair_up * .4); la = 6 + hair_up * 14 + math.sin(t) * 24 * bump * (1 + hair_up * .5)
                q = K.on_ball(hx, hy, r * (1.05 + hair_up * .08), lo, la, yaw, pitch); pts.append(q[:2])
            form(p, spline(pts, t=.8), GREY_HAIR, light=L, shade=GREY_HAIR_SH, core=None, grad=.7, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .65, R=r * .1)
        x, y, z = K.on_ball(hx, hy, r * 1.04, sg * 86, 10 + hair_up * 14, yaw, pitch)
        if z < -.55 or z > .55: continue          # the puff past the silhouette (front / three-quarter views)
        out = np.array([x - hx, y - hy]); out = out / (np.linalg.norm(out) + 1e-6)
        up_ = np.array([out[1], -out[0]]) if out[0] > 0 else np.array([-out[1], out[0]])
        cx_, cy_ = x + out[0] * r * .06, y + out[1] * r * .06
        k = 1 + hair_up * .6
        pts = []
        for j in range(9):
            t = j / 8.0; aa = -math.pi * .5 + t * math.pi
            rr = r * (.16 + .06 * (j % 2)) * k
            pts.append((cx_ + out[0] * math.cos(aa) * rr * 1.3 + up_[0] * math.sin(aa) * rr * 1.7,
                        cy_ + out[1] * math.cos(aa) * rr * 1.3 + up_[1] * math.sin(aa) * rr * 1.7))
        pts += [(cx_ - out[0] * r * .12 + up_[0] * r * .22 * k, cy_ - out[1] * r * .12 + up_[1] * r * .22 * k),
                (cx_ - out[0] * r * .12 - up_[0] * r * .22 * k, cy_ - out[1] * r * .12 - up_[1] * r * .22 * k)]
        form(p, spline(pts, t=.8), GREY_HAIR, light=L, shade=GREY_HAIR_SH, core=None, grad=.7, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .08)
    if tuft: hair_tuft(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, up=hair_up)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    glasses(p, hx, hy, r, yaw, pitch, ink, low=glasses_low)

def bob_hair(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=12, col=W1_HAIR, shade=W1_HAIR_SH):
    """walker 1: a short dark bob, side fringe, ends at the jaw"""
    def fn(lo, la):
        a = np.abs(lo)
        fringe = 30 - 22 * np.clip((lo + 40) / 70, 0, 1) * (a < 60)          # side-swept fringe, lower on one side
        hl = np.where(a < 55, fringe, np.where(a < 115, -40 + 0 * a, -48))
        return D.smoothstep(-1.5, 1.5, la - hl) * (1 - D.smoothstep(-22, -12, -la - 0) * (a < 60))
    K.paint_hair(p, hx, hy, r, yaw, pitch, col, fn, L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.1, locks=8, seed=21, shade=shade)

def ginger_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, W2_HAIR, K.hair_region(40, 14, -40, 18), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.07, locks=6, seed=5,
                 shade=W2_HAIR_SH)
    K.short_beard(p, hx, hy, r, yaw, pitch, W2_HAIR, L, rim=rimc, rim_dir=rd, ink=ink * .8, top=-40, seed=4)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)

def walker1_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, hat=False):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    bob_hair(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if hat: party_hat(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink)

def party_hat(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, tilt=-14.0, h=1.15):
    """a striped paper cone set on the crown, tilted; elastic under the chin; a pompom"""
    bx, by, bz = K.on_ball(hx, hy, r * .98, 8, 62, yaw, pitch)
    a = math.radians(tilt); d = np.array([math.sin(a), -math.cos(a)]); n = np.array([-d[1], d[0]])
    base = np.array([bx, by]); w = r * .5; tip = base + d * r * h
    cone = poly([tuple(base - n * w), tuple(tip), tuple(base + n * w)])
    m = form(p, cone, PARTY[0], light=L, shade="#7a1a30", core=.08, grad=.8, rim=rimc, rim_dir=rd, rim_px=6, ink=ink, R=w * .4).full()
    for k in range(1, 4):
        t = k / 4.0; c0 = base + (tip - base) * t
        ww = w * (1 - t)
        p.stroke([tuple(c0 - n * ww + d * r * .06), tuple(c0 - d * r * .03), tuple(c0 + n * ww + d * r * .06)], r * .07, r * .07, PARTY[1], clip=m, taper=(0, 0))
    for k in range(5):
        u = (k - 2) * .35; c0 = base + (tip - base) * .55 + n * w * .45 * u
        p.flat(ellipse(c0[0], c0[1], r * .03, r * .03), PARTY[2], clip=m)
    p.flat(ellipse(base[0], base[1] + r * .02, w * 1.02, r * .07), "#000000", alpha=.18, blur=3)
    form(p, ellipse(tip[0], tip[1], r * .13, r * .12), PARTY[1], light=L, shade="#9a6a10", core=.1, rim=rimc, rim_dir=rd, rim_px=3, ink=ink * .7, R=r * .05)
    # elastic down past the cheek to under the chin
    cx_, cy_, cz_ = K.on_ball(hx, hy, r, 0, -86, yaw, pitch)
    sx, sy, sz = K.on_ball(hx, hy, r * 1.01, 80, -10, yaw, pitch)
    if sz > -.2:
        p.stroke([tuple(base + n * w * .9), (sx, sy), (cx_ + r * .1, cy_)], 2.5, 2.5, "#e8e0d0", alpha=.8, taper=(0, 0))


# ====================================================================== bodies (chest-up)
def torso(p, hx, hy, r, col, shade, L, rd, rimc, ink=13, bottom=6.5, w=1.0, lean=0.0, rim_px=12, R=220, yaw_off=0.0, ao=.6):
    k = r * w; o = r * yaw_off
    if bottom >= 5: bottom = max(bottom, (1990 - hy) / r)          # chest-up figures always run off the frame bottom (no floating hem)
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8), (hx - k * 1.15 + o * .5, hy + r * 1.05), (hx - k * 1.32 + o, hy + r * 1.7),
                  (hx - k * 1.18 + o + lean, hy + r * bottom), (hx + k * 1.22 + o + lean, hy + r * bottom), (hx + k * 1.36 + o, hy + r * 1.7),
                  (hx + k * 1.15 + o * .5, hy + r * 1.05), (hx + r * .5 + lean * .2, hy + r * .82)], t=.8)
    m = form(p, tor, col, light=L, shade=shade, core=.1, grad=.8, bounce="#7a6a66", rim=rimc, rim_dir=rd, rim_px=rim_px,
             ink=ink, ao=ao, ao_r=24, R=R)
    return m.full(), tor

def lower_torso_detail(p, bm, hx, hy, r, col, shd, bottom):
    if bottom >= 5: bottom = max(bottom, (1990 - hy) / r)
    if bottom > 5:
        K.folds(p, bm, [[(hx - r * .7, hy + r * 4.9), (hx - r * .45, hy + r * 5.9)], [(hx + r * .55, hy + r * 5.1), (hx + r * .3, hy + r * 6.2)],
                        [(hx - r * 1.05, hy + r * 3.2), (hx - r * .8, hy + r * 3.9)]], w=r * .2, dark=mix(shd, "#3a2418", .35), lit=mix(col, "#ffffff", .6), a=.3, blur=14, light2=(1, -.3))
        p.multiply(ellipse(hx, hy + r * bottom, r * 1.6, r * 1.4), (.74, .68, .7), alpha=.5, blur=r * .5, clip=bm)

def researcher_body(p, hx, hy, r, yaw, L, rd, rimc, ink=12, bottom=6.5, tie_up=0.0, w=1.0):
    """lab coat open over a light-blue shirt and a mustard tie; lapels; breast pocket with two pens. Returns the body mask.
    tie_up 0..1: the tie flipped up over the shoulder by the gust"""
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.5, abs(yaw) / 90 * .5)
    bm, tor = torso(p, hx, hy, r, COAT, COAT_SH, L, rd, rimc, ink=ink, bottom=bottom, w=w, rim_px=12, R=260, yaw_off=.12 * lat)
    if abs(yaw) > 100:            # from behind: the coat's back, a turned-down collar, the centre seam and a half belt
        bx = hx - lat * r * min(.3, (180 - abs(yaw)) / 90 * .3)
        col_ = spline([(hx - r * .75, hy + r * .78), (hx + r * .75, hy + r * .78), (hx + r * .9, hy + r * 1.2), (hx, hy + r * 1.38), (hx - r * .9, hy + r * 1.2)], t=.7)
        form(p, col_, mix(COAT, "#ffffff", .3), light=L, shade=COAT_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=14, clip=bm)
        p.stroke([(bx, hy + r * 1.38), (bx + lat * 4, 1990)], 4, 4, mix(COAT_SH, "#000000", .2), alpha=.7, clip=bm, taper=(0, 0))
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .5, hy + r * 3.0)], [(hx + r * .9, hy + r * 2.4), (hx + r * .45, hy + r * 3.2)]],
                w=r * .22, dark="#8a7464", lit="#ffffff", a=.28, blur=14, light2=(1, -.3))
        lower_torso_detail(p, bm, hx, hy, r, COAT, COAT_SH, bottom)
        return bm, bx
    # the shirt + tie in the open front (a V)
    vee = poly([(fx - r * .5, hy + r * .82), (fx + r * .5, hy + r * .82), (fx + r * .16, hy + r * 3.4), (fx - r * .16, hy + r * 3.4)])
    form(p, vee, SHIRT, light=L, shade=SHIRT_SH, core=.1, ink=6, R=20, clip=bm)
    for sg in (-1, 1):    # shirt collar points
        cp = poly([(fx, hy + r * 1.0), (fx + sg * r * .42, hy + r * .8), (fx + sg * r * .3, hy + r * 1.22)])
        form(p, cp, mix(SHIRT, "#ffffff", .25), light=L, shade=SHIRT_SH, core=.1, ink=5, R=8, clip=bm)
    if tie_up < .5:
        tie = poly([(fx - r * .1, hy + r * 1.08), (fx + r * .1, hy + r * 1.08), (fx + r * .16, hy + r * 2.8), (fx, hy + r * 3.05), (fx - r * .16, hy + r * 2.8)])
        form(p, tie, TIE, light=L, shade=TIE_SH, core=.1, ink=6, R=10, clip=bm)
        for k in range(4):
            yy = hy + r * (1.4 + .4 * k)
            p.stroke([(fx - r * .12, yy), (fx + r * .12, yy - r * .1)], r * .03, r * .03, TIE_SH, alpha=.6, clip=bm, taper=(0, 0))
    form(p, ellipse(fx, hy + r * 1.1, r * .11, r * .09), TIE, light=L, shade=TIE_SH, core=.1, ink=5, R=6)     # the knot
    # coat lapels
    for sg in (-1, 1):
        lap = poly([(fx + sg * r * .5, hy + r * .82), (fx + sg * r * .92, hy + r * .95), (fx + sg * r * .72, hy + r * 1.75), (fx + sg * r * .2, hy + r * 3.45),
                    (fx + sg * r * .16, hy + r * 3.4)])
        form(p, lap, mix(COAT, "#ffffff", .3), light=L, shade=COAT_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=14, clip=bm)
    p.stroke([(fx + lat * r * .2, hy + r * 3.4), (fx + lat * r * .24, 1990)], 5, 5, mix(COAT_SH, "#000000", .2), alpha=.8, clip=bm, taper=(0, 0))
    for k in range(3):
        form(p, ellipse(fx + lat * r * .28, hy + r * (3.8 + .8 * k), r * .05, r * .05), "#f4f2ea", light=L, shade="#9a9488", spec=(.5, 6), ink=3, R=4, clip=bm)
    # breast pocket with two pens (on the coat's far side from the face's turn)
    px_ = fx - lat * r * .72
    pk = poly([(px_ - r * .3, hy + r * 1.9), (px_ + r * .3, hy + r * 1.86), (px_ + r * .28, hy + r * 2.4), (px_ - r * .28, hy + r * 2.44)])
    form(p, pk, mix(COAT, "#000000", .04), light=L, shade=COAT_SH, ink=5, R=8, clip=bm)
    for k, cc in enumerate(("#2a4a8a", "#c8323a")):
        x = px_ - r * .12 + k * r * .16
        p.stroke([(x, hy + r * 1.72), (x, hy + r * 2.05)], r * .06, r * .06, cc, clip=bm, taper=(0, 0))
        p.stroke([(x + r * .03, hy + r * 1.74), (x + r * .03, hy + r * 1.98)], 2, 2, "#d0d0d0", clip=bm, taper=(0, 0))
    K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
            w=r * .22, dark="#8a7464", lit="#ffffff", a=.28, blur=14, light2=(1, -.3))
    lower_torso_detail(p, bm, hx, hy, r, COAT, COAT_SH, bottom)
    return bm, fx

def tie_flipped(p, hx, hy, r, fx, L, rd, rimc, side=1, ink=8):
    """the tie flipped up over the shoulder (the gust), its tip past the ear"""
    ex = hx + side * r * 1.3
    pts = [(fx, hy + r * 1.1), (fx + (ex - fx) * .35, hy + r * .75), (fx + (ex - fx) * .75, hy + r * .25), (ex, hy - r * .2)]
    sp = D.sample_spline(pts, 30)
    poly_ = D.taper_poly([(x, y) for x, y, _, _ in sp], r * .2, r * .3, taper=(0, .0))
    form(p, poly_, TIE, light=L, shade=TIE_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=10)
    tx, ty = pts[-1]
    form(p, poly([(tx - r * .13, ty + r * .05), (tx + side * r * .1, ty - r * .2), (tx + r * .15, ty + r * .02)]), TIE, light=L, shade=TIE_SH, ink=ink, R=6)

def cardigan_body(p, hx, hy, r, yaw, L, rd, rimc, ink=12, bottom=6.5, w=.95):
    """walker 1: green cardigan open over a cream top, ribbed edges, buttons, knit"""
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    bm, tor = torso(p, hx, hy, r, CARD_GREEN, CARD_GREEN_SH, L, rd, rimc, ink=ink, bottom=bottom, w=w, rim_px=12, R=260, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(CARD_GREEN_SH, CARD_GREEN, .4), n=8, r=(40, 110), a=.18, seed=9)
    tee = poly([(fx - r * .45, hy + r * .85), (fx + r * .45, hy + r * .85), (fx + r * .38, 1990), (fx - r * .38, 1990)])
    form(p, tee, TOP_CREAM, light=L, shade="#a09078", core=.1, ink=6, R=20, clip=bm)
    p.stroke([(fx - r * .4, hy + r * .88), (fx, hy + r * 1.12), (fx + r * .4, hy + r * .88)], r * .06, r * .06, mix(TOP_CREAM, "#000000", .2), clip=bm, taper=(.2, .2))
    K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), "#13301e", step=int(r * .15), a=.3)
    for sg in (-1, 1):
        edge = [(fx + sg * r * .45, hy + r * .85), (fx + sg * r * .4, 1990)]
        p.stroke(edge, r * .14, r * .14, mix(CARD_GREEN, "#000000", .12), clip=bm, taper=(0, 0))
        p.stroke(edge, 3, 3, mix(CARD_GREEN, "#000000", .5), clip=bm, taper=(0, 0))
        if sg == lat:
            for k in range(3):
                form(p, ellipse(fx + sg * r * .42, hy + r * (1.7 + .75 * k), r * .06, r * .06), "#e8d8b0", light=L, shade="#8a7a50", spec=(.5, 6), ink=3, R=4, clip=bm)
    K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.0), (hx - r * .6, hy + r * 2.7)], [(hx + r * .95, hy + r * 2.3), (hx + r * .6, hy + r * 3.0)]],
            w=r * .22, dark="#0a1a0e", lit="#d0f0d0", a=.45, blur=10, light2=(1, -.3))
    lower_torso_detail(p, bm, hx, hy, r, CARD_GREEN, CARD_GREEN_SH, bottom)
    return bm, fx

def plaid_body(p, hx, hy, r, yaw, L, rd, rimc, ink=12, bottom=6.5, w=1.05):
    """walker 2: red-and-navy plaid shirt, collar, buttons, rolled sleeves drawn by the shot"""
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    bm, tor = torso(p, hx, hy, r, PLAID, PLAID_SH, L, rd, rimc, ink=ink, bottom=bottom, w=w, rim_px=12, R=260, yaw_off=.12 * lat)
    step = r * .55
    for x in np.arange(hx - 2 * r, hx + 2 * r, step):
        p.stroke([(x, hy), (x + lat * 6, 1990)], r * .13, r * .13, PLAID_LINE, alpha=.35, clip=bm, taper=(0, 0))
        p.stroke([(x + step * .5, hy), (x + step * .5 + lat * 6, 1990)], 3, 3, "#f0d8a0", alpha=.4, clip=bm, taper=(0, 0))
    for y in np.arange(hy + r * .9, 1990, step):
        p.stroke([(hx - 2 * r, y), (hx + 2 * r, y + 4)], r * .13, r * .13, PLAID_LINE, alpha=.35, clip=bm, taper=(0, 0))
        p.stroke([(hx - 2 * r, y + step * .5), (hx + 2 * r, y + step * .5 + 4)], 3, 3, "#f0d8a0", alpha=.4, clip=bm, taper=(0, 0))
    for sg in (-1, 1):
        cp = poly([(fx, hy + r * 1.0), (fx + sg * r * .55, hy + r * .78), (fx + sg * r * .48, hy + r * 1.28)])
        form(p, cp, mix(PLAID, "#ffffff", .1), light=L, shade=PLAID_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10, clip=bm)
    p.stroke([(fx, hy + r * 1.05), (fx + lat * 3, 1990)], 5, 5, mix(PLAID, "#000000", .4), alpha=.8, clip=bm, taper=(0, 0))
    for k in range(4):
        form(p, ellipse(fx + lat * 12, hy + r * (1.5 + .7 * k), r * .055, r * .055), "#f6efe0", light=L, shade="#a89880", spec=(.5, 6), ink=3, R=4, clip=bm)
    K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
            w=r * .22, dark="#2a0806", lit="#ffd0c0", a=.4, blur=10, light2=(1, -.3))
    lower_torso_detail(p, bm, hx, hy, r, PLAID, PLAID_SH, bottom)
    return bm, fx

def researcher(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=12, bottom=6.5, hair_up=0.0, tie_up=0.0, glasses_low=0.0, head=True, w=1.0):
    sp = dict(eyes="open", iris="#4a5a6a", lid=.15, brows="calm", mouth="flat", eye_lon=26, eye_lat=-2, mouth_lat=-32)
    sp.update(spec)
    bm, fx = researcher_body(p, hx, hy, r, yaw, L, rd, rimc, ink=ink, bottom=bottom, tie_up=tie_up, w=w)
    if tie_up >= .5: tie_flipped(p, hx, hy, r, fx, L, rd, rimc, side=-1 if yaw >= 0 else 1)      # up behind the head, over the far shoulder
    if head: researcher_head(p, hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rimc=rimc, hair_up=hair_up, glasses_low=glasses_low)
    return dict(bm=bm, fx=fx)

def walker1(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=12, bottom=6.5, hat=False, head=True):
    sp = dict(eyes="open", iris="#3a2a20", lid=.12, brows="calm", mouth="flat", eye_lon=27, mouth_lat=-32)
    sp.update(spec)
    bm, fx = cardigan_body(p, hx, hy, r, yaw, L, rd, rimc, ink=ink, bottom=bottom)
    if head: walker1_head(p, hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rimc=rimc, hat=hat)
    return dict(bm=bm, fx=fx)

def walker2(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=12, bottom=6.5, head=True):
    sp = dict(eyes="open", iris="#3a5a3a", lid=.15, brows="calm", mouth="smile", eye_lon=27, mouth_lat=-30)
    sp.update(spec)
    bm, fx = plaid_body(p, hx, hy, r, yaw, L, rd, rimc, ink=ink, bottom=bottom)
    if head: ginger_head(p, hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rimc=rimc)
    return dict(bm=bm, fx=fx)


# ====================================================================== arms, hands
def tube_arm(p, pts, col, L, rd, rimc, hr, ink=12, w=None, join=True, under=None, ball=True):
    """THE arm of the researcher and the study walkers: one sleeve through pts (shoulder, elbow, hand) and the ball hand.
    Seated hand: the sleeve runs on until .62 of the ball's radius from its centre, so the ball overlaps it at any length (A's rule).
    Joined shoulder: the top is round and, where it lies on the body (under = the body's alpha, default this plane's own), its line and
    cloth melt into the garment, so no sleeve top is ever a square or a ball stuck on the coat. join=False for an elbow end."""
    w = w or hr * 1.25; hx, hy = float(pts[-1][0]), float(pts[-1][1])
    sp = D.sample_spline([tuple(map(float, q)) for q in pts], 90); k = max(3, int(len(sp) * .5))
    while k < len(sp) - 1 and math.hypot(sp[k - 1][0] - hx, sp[k - 1][1] - hy) > hr * .62: k += 1
    cp = [(q[0], q[1]) for q in sp[:k]]; x0, y0 = cp[0]
    t = Plane(); body = (p.a if under is None else under).copy()
    sl = D.path_union(D.taper_poly(cp, w * 2, w * 1.7, taper=(0, 0)), ellipse(x0, y0, w, w))
    for q in cp[8:-8:6]: sl = D.path_union(sl, ellipse(q[0], q[1], w * .8, w * .8))        # a tight fold leaves no hole in the cloth
    form(t, sl, col, light=L, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rimc, rim_dir=rd, rim_px=6, ink=ink, R=w)
    if join:
        ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
        ux, uy = cp[min(len(cp) - 1, 12)][0] - x0, cp[min(len(cp) - 1, 12)][1] - y0; n = math.hypot(ux, uy) + 1e-6
        along = ((xs - x0) * ux + (ys - y0) * uy) / n                      # px down the sleeve from the shoulder point
        ramp = np.clip((along + w * .15) / (w * 1.1), 0, 1); ramp = ramp * ramp * (3 - 2 * ramp)
        near_ = (xs - x0) ** 2 + (ys - y0) ** 2 < (w * 2.2) ** 2
        fade = np.where(near_, 1 - (1 - ramp) * (body > .5), 1.0).astype(np.float32)
        t.a *= fade; t.rgb *= fade[..., None]
    p.rgb[:] = t.rgb + p.rgb * (1 - t.a[..., None]); p.a[:] = t.a + p.a * (1 - t.a)
    if ball: D.ball_hand(p, hx, hy, hr, col=SKIN, light=L, shade=SKIN_SH, rim=rimc, rim_dir=rd, ink=ink * .9)

def arm(p, sh, hand, col, L, rd, rimc, hr, ink=12, w=None, bend=.18, under=None):
    sh, hand = np.array(sh, float), np.array(hand, float); d = hand - sh
    el = sh + d * .5 + np.array([-d[1], d[0]]) * bend
    tube_arm(p, [tuple(sh), tuple(el), tuple(hand)], col, L, rd, rimc, hr, ink=ink, w=w, under=under)
    return el

def ball_hand(p, x, y, r, L, rd, rimc, ink=11):
    return D.ball_hand(p, x, y, r, col=SKIN, light=L, shade=SKIN_SH, rim=rimc, rim_dir=rd, ink=ink)


# ====================================================================== props
def text_image(w, h, draw):
    """an RGBA float picture w x h drawn with skia by draw(canvas)"""
    sf = skia.Surface(int(w), int(h)); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT); draw(c)
    a = sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3]; rgb = np.where(al[..., None] > 1e-4, a[..., :3] / np.maximum(al[..., None], 1e-4), 0)
    return rgb, al

def warp_onto(p, rgb, al, quad, alpha=1.0):
    """a flat picture onto a screen quad (tl, tr, br, bl), perspective-correct"""
    h, w = al.shape
    src = np.float32([(0, 0), (w, 0), (w, h), (0, h)]); dst = np.float32(quad)
    M = cv2.getPerspectiveTransform(src, dst)
    R = cv2.warpPerspective(rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    A = cv2.warpPerspective(al, M, (W, H), flags=cv2.INTER_LINEAR) * alpha
    p.rgb = p.rgb * (1 - A[..., None]) + R * A[..., None]
    p.a = p.a + A * (1 - p.a)
    return A

HAND_FONT = "Segoe Print"
def font(size, name="Arial Rounded MT Bold", bold=False):
    tf = skia.Typeface(name, skia.FontStyle.Bold() if bold else skia.FontStyle.Normal()) or skia.Typeface("Segoe UI")
    return skia.Font(tf, size)

def fit_font(text, size, width, name="Segoe Print"):
    """the bold hand font at `size`, or smaller so that `text` is never wider than `width`"""
    f = font(size, name, True); w = f.measureText(text)
    return f if w <= width else font(size * width / w, name, True)

def clipboard(p, quad, L, rd, rimc, state="header", w1=1.0, w2=1.0, circ=1.0, ink=9, paper_lines=True, board=True):
    """quad = the board's screen corners (tl, tr, br, bl). state: 'blank' | 'header' | 'plus16' | 'plus16_circled'.
    w1: how much of '+16' is written (0..1); w2: how much of 'IQ POINTS'; circ: how much of the two circles round them.
    Returns dict(paper=quad, at=fn(u, v) -> screen point, pen=the pen tip's screen point for the current write state)."""
    tl, tr, br, bl = [np.array(q, float) for q in quad]
    if board:
        bshape = poly([tuple(tl), tuple(tr), tuple(br), tuple(bl)])
        form(p, bshape, "#a8784a", light=L, shade="#5a3a20", core=.1, grad=.6, rim=rimc, rim_dir=rd, rim_px=5, ink=ink, R=12)
    def at(u, v): return tuple(tl + (tr - tl) * u + (bl - tl) * v + (br - tr - bl + tl) * u * v)
    PW, PH = 600, 800
    pen_uv = [None]
    red = skia.Color4f(.78, .1, .14, 1)
    def draw(c):
        c.drawRect(skia.Rect(0, 0, PW, PH), skia.Paint(Color=skia.Color4f(.98, .97, .93, 1)))
        if paper_lines:
            for k in range(8):
                y = 250 + k * 70
                c.drawLine(40, y, PW - 40, y, skia.Paint(AntiAlias=True, Color=skia.Color4f(.62, .75, .86, .7), StrokeWidth=3))
        if state != "blank":
            f = fit_font("FASTEST vs SLOWEST", 58, 490)
            c.drawString("FASTEST vs SLOWEST", (PW - f.measureText("FASTEST vs SLOWEST")) / 2, 150, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.16, .18, .32, 1)))
            c.drawLine(52, 176, 548, 170, skia.Paint(AntiAlias=True, Color=skia.Color4f(.16, .18, .32, 1), StrokeWidth=5))
        if state in ("plus16", "plus16_circled"):
            # both lines are measured and centred, so they always sit inside the paper AND inside the circle
            f = fit_font("+16", 140, 260); pen_ = skia.Paint(AntiAlias=True, Color=red); t1 = f.measureText("+16")
            if w1 > 0:
                x1 = (PW - t1) / 2 + (t1 + 12) * min(1, w1)
                c.save(); c.clipRect(skia.Rect(0, 0, x1, PH)); c.drawString("+16", (PW - t1) / 2, 450, f, pen_); c.restore()
                if w1 < 1: pen_uv[0] = (x1 / PW, 400 / PH)
            f2 = fit_font("IQ POINTS", 104, 400); t2 = f2.measureText("IQ POINTS")
            if w2 > 0:
                x2 = (PW - t2) / 2 + (t2 + 12) * min(1, w2)
                c.save(); c.clipRect(skia.Rect(0, 0, x2, PH)); c.drawString("IQ POINTS", (PW - t2) / 2, 570, f2, pen_); c.restore()
                if w2 < 1: pen_uv[0] = (x2 / PW, 545 / PH)
        if state == "plus16_circled" and circ > 0:
            pp = skia.Paint(AntiAlias=True, Color=red, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap)
            for k in range(2):
                t = min(1, max(0, circ * 2 - k))
                if t <= 0: continue
                path = skia.Path(); n = 60; last = None
                for i in range(int(n * t) + 1):
                    a = -2.4 + i / n * 6.6
                    x = 300 + math.cos(a) * (256 + 10 * k) + 4 * k; y = 468 + math.sin(a) * (192 + 12 * k)
                    (path.moveTo if i == 0 else path.lineTo)(x, y); last = (x, y)
                c.drawPath(path, pp)
                if t < 1 and last: pen_uv[0] = (last[0] / PW, last[1] / PH)
    rgb, al = text_image(PW, PH, draw)
    pq = [at(.07, .1), at(.93, .1), at(.93, .96), at(.07, .96)]
    if board: p.flat(poly([(x + 6, y + 8) for x, y in pq]), "#000000", alpha=.25, blur=6)
    warp_onto(p, rgb, al, pq)
    p.ink(poly(pq), 2.5, "#8a8478")
    if board:          # the metal clip at the top
        c0, c1 = np.array(at(.32, .0)), np.array(at(.68, .0)); dn = (np.array(at(.5, .14)) - np.array(at(.5, 0)))
        clip_ = poly([tuple(c0 - dn * .3), tuple(c1 - dn * .3), tuple(c1 + dn * .9), tuple(c0 + dn * .9)])
        form(p, clip_, "#c8c8c8", light=L, shade="#5a5a60", core=.1, spec=(.5, 10), ink=ink * .8, R=8, env=("#ffffff", "#b0b0b8", "#4a4a50"))
    pen_pt = None
    if pen_uv[0] is not None:
        u, v = pen_uv[0]; pq_ = [np.array(q) for q in pq]
        pen_pt = tuple(pq_[0] + (pq_[1] - pq_[0]) * u + (pq_[3] - pq_[0]) * v + (pq_[2] - pq_[1] - pq_[3] + pq_[0]) * u * v)
    return dict(paper=pq, at=at, pen=pen_pt)

def clip_pen_point(quad, state, w1=1.0, w2=1.0, circ=1.0):
    """the pen tip for a write state, without painting (cheap: paints into a scratch plane)"""
    return clipboard(Plane(), quad, (0, 0, 1), (0, -1), "#ffffff", state=state, w1=w1, w2=w2, circ=circ, board=False)["pen"]

def pen(p, tip, ang, ln, L, rd, rimc, ink=7, col="#2a4a8a"):
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]]); w = ln * .07
    t = np.array(tip, float); b = t + d * ln
    form(p, poly([tuple(t + d * w * 2 + n * w), tuple(b + n * w), tuple(b - n * w), tuple(t + d * w * 2 - n * w)]), col, light=L, shade=mix(col, "#000000", .5),
         rim=rimc, rim_dir=rd, rim_px=3, spec=(.3, 12), ink=ink, R=w)
    p.flat(poly([tuple(t + d * w * 2 + n * w), tuple(t), tuple(t + d * w * 2 - n * w)]), "#d8d4cc"); p.ink(poly([tuple(t + d * w * 2 + n * w), tuple(t), tuple(t + d * w * 2 - n * w)]), 2)

def folder(p, x, y, w, h, col, L, rd, rimc, ink=5, tab=0.0, label=True):
    """one manila folder seen edge-on in a stack: a slab w x h with paper edges and a tab"""
    sh = poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)])
    form(p, sh, col, light=L, shade=mix(col, "#2a1a10", .5), core=.2, grad=.5, ink=ink, R=max(3, h * .4))
    p.stroke([(x - w / 2 + 6, y - h * .05), (x + w / 2 - 6, y - h * .05)], max(1.5, h * .14), max(1.5, h * .14), "#f8f4ea", alpha=.85, taper=(0, 0))
    if tab:
        tx = x - w / 2 + w * tab
        form(p, poly([(tx - w * .1, y - h / 2), (tx - w * .07, y - h * 1.1), (tx + w * .07, y - h * 1.1), (tx + w * .1, y - h / 2)]), col, light=L,
             shade=mix(col, "#2a1a10", .5), ink=ink * .8, R=4)

FOLDER_COLS = ["#e8c98a", "#dcb878", "#e8d6a8", "#c9a46a", "#a8c0d0", "#e8b0a0", "#d8d0b0"]

def stars(p, x, y, r, n=3, t=0.0, col="#ffe07a"):
    for k in range(n):
        a = t * 4 + k * 2.1
        sx, sy = x + math.cos(a) * r, y + math.sin(a) * r * .35
        pts = []
        for i in range(10):
            rr = (r * .22 if i % 2 == 0 else r * .09); aa = -math.pi / 2 + i * math.pi / 5
            pts.append((sx + math.cos(aa) * rr, sy + math.sin(aa) * rr))
        p.flat(poly(pts), col); p.ink(poly(pts), 3)


# ====================================================================== the loading ring (flat UI, drawn per frame)
def loading_ring(c, x, y, w, t, fill=0.0, alpha=1.0):
    """8 dots on a circle, the head dot bright and the tail fading (one turn per 40 f at t in frames); fill 0..1 completes the ring"""
    R = w * .38; dr = w * .085
    base = (t / 40.0) * 2 * math.pi
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35 * alpha)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.drawCircle(x, y + 6, R + dr * 1.6, sh)
    plate = skia.Paint(AntiAlias=True, Color=skia.Color4f(.08, .1, .14, .45 * alpha))
    c.drawCircle(x, y, R + dr * 1.8, plate)
    for i in range(8):
        a = base - i * (2 * math.pi / 8)
        k = 1.0 - i / 8.0
        k = max(k, fill)
        col = skia.Color4f(.37 + .63 * k * .4, .95, 1.0, (.25 + .75 * k) * alpha)
        gl = skia.Paint(AntiAlias=True, Color=skia.Color4f(.37, .95, 1, .5 * k * alpha)); gl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
        px, py = x + math.cos(a) * R, y + math.sin(a) * R
        c.drawCircle(px, py, dr * (1.25 if i == 0 else 1.0), gl)
        c.drawCircle(px, py, dr * (.85 + .25 * k), skia.Paint(AntiAlias=True, Color=col))
        c.drawCircle(px, py, dr * .35 * k, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, .9 * k * alpha)))
    if fill > 0:
        ring = skia.Paint(AntiAlias=True, Color=skia.Color4f(.37, .95, 1, alpha * min(1, fill * 1.4)), Style=skia.Paint.kStroke_Style, StrokeWidth=dr * 1.1,
                          StrokeCap=skia.Paint.kRound_Cap)
        c.drawArc(skia.Rect(x - R, y - R, x + R, y + R), -90, 360 * fill, False, ring)


# ====================================================================== the source tag (A's plate; stand-in until walk_cast has it)
def source_tag(c, text="Rasmussen et al., 2019", line2="JAMA Network Open", p=1.0):
    if WC is not None and hasattr(WC, "source_tag"):
        try:
            WC.source_tag(c, text, line2, p); return
        except TypeError:
            WC.source_tag(c, text, p); return
    f1 = font(52, "Arial", True); f2 = font(36, "Arial")
    tw = max(f1.measureText(text), f2.measureText(line2))
    x = 80 - (1 - min(1.0, p)) * (tw + 160)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 22, 236 - 50, x + tw + 22, 236 + 62), 14, 14), skia.Paint(AntiAlias=True, Color=skia.Color4f(.1, .07, .09, .82)))
    c.drawString(text, x, 236, f1, skia.Paint(AntiAlias=True, Color=skia.Color4f(.98, .93, .82, 1)))
    c.drawString(line2, x, 236 + 46, f2, skia.Paint(AntiAlias=True, Color=skia.Color4f(.9, .86, .78, 1)))


# ====================================================================== full figures (walkers on the mat)
LEG_COL = dict(walker1="#3a4256", walker2="#5a5048", researcher="#4a4a52")
BODY = dict(walker1=walker1, walker2=walker2, researcher=researcher)
SLEEVE = dict(walker1=CARD_GREEN, walker2=PLAID, researcher=COAT)

def full_fig(p, who, x, yf, r, yaw, spec, L, rd, rimc, ink=10, pitch=4, legs="stand", arms=(), kw=None, shadow=True):
    """a standing / walking figure: the house bean on short legs, feet at (x, yf), contact shadow on the floor.
    legs: stand | walkA (screen-left foot forward, toward the lens) | walkB | passing.
    arms: [(shoulder_dx, shoulder_dy, hand_dx, hand_dy, bend)] in head radii from the head centre (drawn over the body)."""
    hy = yf - r * 4.3
    lc = LEG_COL.get(who, "#4a4a50")
    if shadow: p.multiply(ellipse(x + r * .1, yf + r * .08, r * 1.35, r * .36), (.5, .42, .4), alpha=.75, blur=r * .16)
    # toward the lens: the forward foot is lower on screen and a little bigger; the back foot higher and partly hidden
    st = dict(stand=((0, 0), (0, 0)), walkA=((.18, .32), (-.1, -.3)), walkB=((-.1, -.3), (.18, .32)), passing=((.05, .05), (0, -.06)))[legs]
    order = sorted(((-1, st[0]), (1, st[1])), key=lambda t: t[1][1])            # the back foot first
    for sg, (dx, dy) in order:
        top = (x + sg * r * .42, hy + r * 2.9)
        foot = (x + sg * r * .46 + dx * r * .6, yf - r * .18 + dy * r)
        k = 1 + dy * .25
        leg = D.taper_poly([top, foot], r * .6 * k, r * .52 * k, taper=(0, 0))
        form(p, leg, lc, light=L, shade=mix(lc, "#000000", .55), core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .2)
        WC.shoe(p, foot[0], foot[1] + r * .3, r * .32 * k, 1 if yaw >= 0 else -1, {}, L, rd, ink * .7, rim=rimc, front=.8)     # the cast's shoe
    out = BODY[who](p, x, hy, r, yaw, pitch, spec, L, rd, rimc, ink=ink, bottom=3.15, **(kw or {}))
    col = SLEEVE[who]
    for a in arms:
        arm(p, (x + a[0] * r, hy + a[1] * r), (x + a[2] * r, hy + a[3] * r), col, L, rd, rimc, r * .3, ink=ink, bend=a[4])
    out["hy"] = hy
    return out


# ====================================================================== the glass PULL door (exit corridor)
ALU, ALU_SH = "#b9bcc0", "#5a5e66"
def outside_view(p, shape, top, bot, seed=3):
    """what is seen through the exit glass: bright warm daylight, a pale path, soft green hedges (the source behind the zombie)"""
    p.grad(shape, [(0, "#fff8e4"), (.45, "#fdf0cc"), (.62, "#cfe0b0"), (1, "#e8dcc0")], top, bot)
    m = rast(shape).full()
    r_ = np.random.default_rng(seed)
    x0, y0 = min(top[0], bot[0]) - 400, top[1]; h = bot[1] - top[1]
    for k in range(9):
        x = x0 + r_.uniform(0, 1200); y = y0 + h * r_.uniform(.5, .62)
        p.flat(ellipse(x, y, r_.uniform(60, 140), r_.uniform(40, 80)), mix("#9cc488", "#e8f0c8", r_.uniform(0, .5)), alpha=.7, clip=m, blur=8)

def pull_sign(p, quad, cap=60):
    """the PULL sticker: white plate, dark-red letters, perspective quad (tl, tr, br, bl)"""
    def draw(c):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(4, 4, 396, 156), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.97, .96, .92, 1)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(4, 4, 396, 156), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.55, .1, .12, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
        f_ = font(124, "Arial", True); tw = f_.measureText("PULL")
        c.drawString("PULL", 200 - tw / 2, 126, f_, skia.Paint(AntiAlias=True, Color=skia.Color4f(.62, .08, .1, 1)))
    rgb, al = text_image(400, 160, draw)
    p.flat(poly([(x + 5, y + 7) for x, y in quad]), "#000000", alpha=.2, blur=5)
    warp_onto(p, rgb, al, quad)

def glass_door(p, quad, L, rd, rimc, handle=None, sign=None, frame_w=28, ink=8, inside=None):
    """a glass door seen in perspective: aluminium frame (quad = outer corners tl, tr, br, bl), the glass showing outside_view,
    diagonal glare streaks, a vertical bar handle (handle = (x, y0, y1, w)) and the PULL sticker (sign = quad)."""
    tl, tr, br, bl = [np.array(q, float) for q in quad]
    outer = poly([tuple(tl), tuple(tr), tuple(br), tuple(bl)])
    form(p, outer, ALU, light=L, shade=ALU_SH, core=.1, grad=.5, spec=(.3, 10), rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=frame_w * .4)
    def lerp(a, b, t): return a + (b - a) * t
    wl = frame_w / max(1.0, np.linalg.norm(tr - tl)); wt = frame_w / max(1.0, np.linalg.norm(bl - tl))
    g = [lerp(lerp(tl, tr, wl), lerp(bl, br, wl), wt), lerp(lerp(tl, tr, 1 - wl), lerp(bl, br, 1 - wl), wt),
         lerp(lerp(tl, tr, 1 - wl), lerp(bl, br, 1 - wl), 1 - wt * 2.2), lerp(lerp(tl, tr, wl), lerp(bl, br, wl), 1 - wt * 2.2)]
    gl = poly([tuple(q) for q in g])
    if inside is None: outside_view(p, gl, tuple((g[0] + g[1]) / 2), tuple((g[2] + g[3]) / 2))
    else: inside(p, gl)
    gm = rast(gl).full()
    p.flat(gl, "#bfe4ea", alpha=.16, clip=gm)
    for k, (u, w_) in enumerate(((.15, .07), (.3, .025), (.62, .1))):           # glare streaks
        a0 = lerp(g[0], g[1], u); b0 = lerp(g[3], g[2], u - .35)
        p.stroke([tuple(a0), tuple(b0)], 4, 4, "#ffffff", alpha=.0, clip=gm)
        n = np.array([1.0, 0.0]) * np.linalg.norm(g[1] - g[0]) * w_
        p.flat(poly([tuple(a0), tuple(a0 + n), tuple(b0 + n), tuple(b0)]), "#ffffff", alpha=.14 if k != 1 else .22, clip=gm)
    p.ink(gl, ink * .6)
    if sign is not None: pull_sign(p, sign)
    if handle is not None:
        hx_, y0, y1, hw = handle
        p.multiply(poly([(hx_ - hw + 10, y0 + 12), (hx_ + hw + 10, y0 + 12), (hx_ + hw + 10, y1 + 12), (hx_ - hw + 10, y1 + 12)]), (.5, .45, .45), alpha=.5, blur=8)
        bar = spline([(hx_ - hw, y0), (hx_ + hw, y0), (hx_ + hw, y1), (hx_ - hw, y1)], t=.2)
        form(p, bar, "#d8dade", light=L, shade="#5a5e66", core=.1, spec=(.6, 14), rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=hw,
             env=("#ffffff", "#c8ccd4", "#5a5a64"))
        for yy in (y0 + 18, y1 - 18):
            p.stroke([(hx_ + hw, yy), (hx_ + hw + 26, yy)], 12, 12, "#9a9ea6", taper=(0, 0))
    return dict(glass=g, gm=gm)

def zombie(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=12, bottom=6.5, arms=(), head_pitch=None, head_yaw=None, marks=()):
    """the phone zombie from Artist A's cast (walk_cast LOOKS['zombie']): charcoal hoodie, hood down"""
    sp = WC.SP(**spec) if WC is not None else dict(spec)
    if marks: sp["marks"] = tuple(sp.get("marks", ())) + tuple(marks)
    return WC.person(p, "zombie", hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rim=rimc, bottom=bottom, arms=list(arms),
                     head_pitch=head_pitch, head_yaw=head_yaw)

def phone_in(p, x, y, s, L, rd, ang=0.0, glow=True):
    WC.phone(p, x, y, s, L, rd, ang=ang, glow=glow)
