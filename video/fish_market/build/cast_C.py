"""cast_C.py - Artist C's cast, props and painted workshop pictures for fish_market shots 16-23, 25-29, 31 (the builders' workshop).

Base: cc_base_C.py (Artist C's private copy of the house ball head, faces, hair, hats, bodies, forms) and agents/artist/kit/depthlight.py.
The shared cast and the WORKSHOP layout belong to Artist A (build/fish_cast.py, READ ONLY). Until fish_cast.CAST_READY is True, C draws
on-brief stand-ins here in A's palette (fish_cast.PAL): the hero (mustard hoodie, dark curls; builder look = rolled sleeves, goggles up,
pencil behind the ear), the tinkerer, the planner, the maker and the newcomer, and paints the workshop per camera in PAL['ws_*'].
  kept states      every drawing of a shot is painted once, finished with the light pass and ONE fixed grade per shot, kept in
                   build/cache_C/ as a full frame or a trimmed sprite; per frame a shot only places images
(The crow_resentment people helpers below the fish section are kept unchanged; the fish section is at the end of the file.)
No grain. Light: the source behind the figures, glow, haze, rim, warm front fill; faces stay white."""
import sys, os, math, hashlib, json
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cc_base_C as K
from cc_base_C import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH

G = None                             # (genius_habits leftover: the hero helpers below fall back to the stand-in)
try:
    import fish_cast as FC           # Artist A's shared cast (read only)
except Exception:
    FC = None

# ------------------------------------------------------------------ cast colours
HERO_HAIR = "#2c201c"
TEAL, TEAL_SH = "#2f9a98", "#164852"          # = genius_cast (A)
MUSTARD = "#e8b23a"
JOG, JOG_SH = "#8a8a90", "#3e3e48"
PENCIL = "#f2c230"

F1_HAIR, F1_HAIR_SH = "#c4482a", "#5a1a10"         # curly red
CORAL, CORAL_SH = "#e8765e", "#7a2a26"
BEANIE, BEANIE_SH = "#4e7a3e", "#1a3216"
CARDI, CARDI_SH = "#d8a03e", "#6a4214"
TEE_W, TEE_W_SH = "#ece6da", "#9a92a0"
F3_HAIR = "#3a2420"
LILAC, LILAC_SH = "#b39ad6", "#4e3a74"
NAVY, NAVY_SH = "#3a4c82", "#141c40"
BEARD = "#4a3226"

CUP_RED = "#d8323a"


# ------------------------------------------------------------------ the kept-image cache
_SRC = [os.path.join(HERE, n) for n in ("cc_base_C.py", "cast_C.py")] + [os.path.join(K.KIT, "depthlight.py")]
_STAMP = []
def _stamp():
    if not _STAMP: _STAMP.append(hashlib.sha1(b"".join(open(f, "rb").read() for f in _SRC if os.path.exists(f))).hexdigest()[:12])
    return _STAMP[0]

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
def grade_params(img, median=34.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(K.Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(K.Lstar(x)) - median) < 1.0: break
    return (b, g_tot)

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: lift the deepest shadows a little toward a warm plum-brown (never blue-black)"""
    lum = D.lum(img)[..., None]; t = np.clip(1 - lum / .22, 0, 1) ** 2
    img = img + t * k * np.array([.55, .38, .2], np.float32)
    # and pull blue out of the darks (Critic LOOK-C1: dark-tone b must sit at 0..+6, never cold violet)
    t2 = np.clip(1 - lum / .35, 0, 1)
    img = img * (1 + t2 * np.array([.06, .02, -.22], np.float32))
    return np.clip(img, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(sun, glow=[(x,y,r,col,k,falloff)], rays=dict(mask,k,length,tint,src), haze=[(y0,y1,col,k)], motes, bloom, vig)"""
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32)
        if occl is not None: m = m * (1 - np.clip(occl, 0, 1))
        img = D.rays(img, rs.get("src", L["sun"]), m, k=rs.get("k", .5), length=rs.get("length", .8), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 60)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1)
            mot.add(ellipse(x, y, 2.5, 2.5), mo.get("col", "#fff0d0"), alpha=r_.uniform(.4, .9), blur=1)
        img = img + mot.rgb * .8
    bl = L.get("bloom", (.8, .4, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .08, .05)))
    img = D.tone(img, black=.02, contrast=1.04, sat=L.get("sat", .86))           # Critic LOOK-C1: colour strength down to the reference (<= 43)
    return img

def finish(layers, L, prm=None, median=34.0, occl=None):
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = grade_fixed(img, prm)
    img = warm_darks(img, max(.1, L.get("warm", .06)))         # warm shadows always (dark b >= 0)
    img = np.minimum(img, L.get("cap", .985))          # never a clipped white field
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

def put_scaled(c, item, s, px, py, dx=0.0, dy=0.0, alpha=1.0):
    """a sprite scaled by s about the screen point (px, py) (a walker coming nearer)"""
    c.save(); c.translate(px + dx, py + dy); c.scale(s, s); c.translate(-px, -py); put(c, item, alpha=alpha); c.restore()


# ====================================================================== heads
def _rim_kw(rimc, rd): return dict(rim=rimc, rim_dir=rd)

def pencil_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, side=-1):
    """the yellow pencil lying behind the hero's RIGHT ear (lon -96 = screen left at yaw 0): eraser to the back, the
    sharpened point forward over the temple. Drawn only when that ear faces us."""
    ex, ey, ez = K.on_ball(hx, hy, r, side * 96, -4, yaw, pitch)
    if ez < -.25: return
    a = K.on_ball(hx, hy, r * 1.1, side * 140, 22, yaw, pitch); b = K.on_ball(hx, hy, r * 1.1, side * 62, 6, yaw, pitch)
    (x0, y0), (x1, y1) = a[:2], b[:2]
    ln = math.hypot(x1 - x0, y1 - y0)
    if ln < r * .25:                                     # seen end-on: a short stub
        d = np.array([1.0, -.25]) * (1 if x1 >= x0 else -1); d /= np.linalg.norm(d); x1, y1 = x0 + d[0] * r * .55, y0 + d[1] * r * .55; ln = r * .55
    d = np.array([x1 - x0, y1 - y0]) / ln; n = np.array([-d[1], d[0]]); w = r * .09
    body_end = np.array([x1, y1]) - d * w * 2.2
    shaft = poly([tuple(np.array([x0, y0]) + n * w), tuple(body_end + n * w), tuple(body_end - n * w), tuple(np.array([x0, y0]) - n * w)])
    form(p, shaft, PENCIL, light=L, shade="#a87818", core=.1, rim=rimc, rim_dir=rd, rim_px=3, ink=ink * .7, R=w)
    p.stroke([tuple(np.array([x0, y0]) + d * w), tuple(body_end - d * 2)], w * .35, w * .35, "#fff0a0", alpha=.6, taper=(0, 0))
    tipw = poly([tuple(body_end + n * w), tuple(np.array([x1, y1])), tuple(body_end - n * w)])
    form(p, tipw, "#f0d2a8", light=L, shade="#b08860", core=.1, ink=ink * .6, R=w * .6)
    p.flat(poly([tuple(np.array([x1, y1]) - d * w * .7 + n * w * .3), tuple(np.array([x1, y1])), tuple(np.array([x1, y1]) - d * w * .7 - n * w * .3)]), "#2a2226")
    e0 = np.array([x0, y0]); e1 = e0 - d * w * 1.6
    form(p, poly([tuple(e0 + n * w), tuple(e1 + n * w * .95), tuple(e1 - n * w * .95), tuple(e0 - n * w)]), "#e87a8a", light=L, shade="#9a3a4a", core=.1, ink=ink * .6, R=w * .5)
    p.stroke([tuple(e0 + n * w * 1.05), tuple(e0 - n * w * 1.05)], w * .5, w * .5, "#c0b8b0", taper=(0, 0))

def tuft(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, col=HERO_HAIR):
    """the hero's small dark messy hair: a cap of hair plus a tuft that always sticks up"""
    K.paint_hair(p, hx, hy, r, yaw, pitch, col, K.hair_region(42, 18, -20, 20), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.05,
                 quiff=None, locks=5, seed=3)
    bx, by, bz = K.on_ball(hx, hy, r * 1.0, 6, 70, yaw, pitch)
    for k, (ang, ln, wd) in enumerate(((-34, .34, .13), (-6, .46, .15), (24, .38, .13))):
        a = math.radians(ang); d = np.array([math.sin(a), -math.cos(a)]); nrm = np.array([-d[1], d[0]])
        base = np.array([bx + (k - 1) * r * .16, by + r * .06])
        tip = base + d * r * ln + nrm * r * .05
        lock = spline([tuple(base - nrm * r * wd), tuple(base - nrm * r * wd * .7 + d * r * ln * .55), tuple(tip),
                       tuple(base + nrm * r * wd * .8 + d * r * ln * .45), tuple(base + nrm * r * wd)], t=.75)
        form(p, lock, col, light=L, shade=mix(col, "#0a0408", .5), core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.15, 14), ink=ink * .8, R=r * .08)
    # the cap of hair is redrawn over the lock roots so they grow out of it
    K.paint_hair(p, hx, hy, r, yaw, pitch, col, lambda lo, la: K.hair_region(42, 18, -20, 20)(lo, la) * D.smoothstep(58, 62, la), L, rim=rimc,
                 rim_dir=rd, ink=0, vol=1.05, quiff=None, locks=0, seed=3)

def hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, pencil=True, hood=None):
    if G is not None and hasattr(G, "hero_head") and hood is None:
        try:
            return G.hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rimc)
        except TypeError:
            pass
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    tuft(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if pencil: pencil_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink)

def curls(p, hx, hy, r, yaw, pitch, col, sh, L, rd, rimc, ink=12, seed=1, front=34, side=10, back=-50, vol=1.1):
    """curly hair: the hair region on the ball plus a ring of round curls on its silhouette and along the hairline,
    shaded as one form, with spiral strokes"""
    g = K.sphere_grid(hx, hy, r, yaw, pitch, vol)
    m = K.region_mask(g, K.hair_region(front, side, back, 14))
    full = m.full()
    r_ = np.random.default_rng(seed)
    blobs = []
    for lon in np.arange(-180, 180, 15):
        for lat in (-14, 4, 22, 42, 62, 82):
            hl = K.hair_region(front, side, back, 14)(np.array([float(lon)]), np.array([float(lat)]))[0]
            if hl < .5: continue
            x, y, z = K.on_ball(hx, hy, r * vol, lon + r_.uniform(-5, 5), lat, yaw, pitch)
            # silhouette curls (z near 0) bulge out; front ones sit on the hair
            if lat < 16 and abs(((lon + 180) % 360) - 180) < 70: continue      # the face stays clear below the hairline
            rr = r * (.2 if lat < 70 else .22) * r_.uniform(.85, 1.15)
            if z > -.35: blobs.append((x, y, rr, z))
    for x, y, rr, z in blobs:
        cm = rast(ellipse(x, y, rr, rr * .95)); cm.paste(full, cm.a)
    ys, xs = np.nonzero(full > .01)
    x0, y0 = max(0, xs.min() - 4), max(0, ys.min() - 4)
    M = Mask(full[y0:ys.max() + 5, x0:xs.max() + 5].copy(), x0, y0)
    K.form_m(p, M, col, light=L, shade=sh, core=.15, grad=.8, rim=rimc, rim_dir=rd, rim_px=max(4, r * .05), spec=(.2, 16), ink=ink * .85, R=r * .3, smooth=.25)
    mm = M.full()
    for x, y, rr, z in sorted(blobs, key=lambda b: b[3]):
        if z < .05: continue
        a0 = r_.uniform(0, 6.28)
        pts = [(x + rr * .55 * (1 - t * .6) * math.cos(a0 + t * 4.2), y + rr * .5 * (1 - t * .6) * math.sin(a0 + t * 4.2)) for t in np.linspace(0, 1, 8)]
        p.stroke(pts, max(2, r * .025), max(1.5, r * .015), mix(col, "#1a0606", .6), alpha=.7, clip=mm, taper=(.3, .5))
        p.stroke([(x - rr * .35, y - rr * .45), (x + rr * .1, y - rr * .6)], max(2, r * .03), 1.2, mix(col, "#ffe0c0", .5), alpha=.6, clip=mm, taper=(.3, .5))
    return M

def friend1_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    curls(p, hx, hy, r, yaw, pitch, F1_HAIR, F1_HAIR_SH, L, rd, rimc, ink, seed=5, front=36, side=-12, back=-60, vol=1.14)
    sp = dict(spec); sp.setdefault("marks", ("blush",))
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)

def friend2_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, "#3a2a1e", K.hair_region(20, -4, -30, 6), L, rim=rimc, rim_dir=rd, ink=ink * .8, vol=1.04, locks=3, seed=2)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    K.beanie(p, hx, hy, r, yaw, pitch, BEANIE, L, rim=rimc, rim_dir=rd, ink=ink, cuff_lo=22, cuff_hi=40)
    # the pom-pom
    bx, by, bz = K.on_ball(hx, hy, r * 1.12, 0, 88, yaw, pitch)
    form(p, ellipse(bx, by - r * .1, r * .2, r * .18), "#e8d8a8", light=L, shade="#8a7a50", core=.15, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .1)
    for k in range(7):
        a = k / 7 * 6.28; p.stroke([(bx + math.cos(a) * r * .05, by - r * .1 + math.sin(a) * r * .05), (bx + math.cos(a) * r * .17, by - r * .1 + math.sin(a) * r * .15)],
                                   2, 1, "#8a7a50", alpha=.6, taper=(.2, .6))

def friend3_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    bx, by, bz = K.on_ball(hx, hy, r * 1.08, 180 if abs(yaw) > 120 else 0, 80, yaw, pitch)
    bx2, by2, bz2 = K.on_ball(hx, hy, r * 1.1, 0, 74, yaw, pitch)
    def bun():
        form(p, ellipse(bx2, by2 - r * .22, r * .42, r * .36), F3_HAIR, light=L, shade="#0e0606", core=.2, rim=rimc, rim_dir=rd, rim_px=5, spec=(.2, 16), ink=ink, R=r * .3)
        for k in range(3):
            p.stroke([(bx2 - r * .3 + k * r * .05, by2 - r * .2 + k * 4), (bx2, by2 - r * .45 + k * r * .07), (bx2 + r * .3 - k * r * .05, by2 - r * .2 + k * 4)],
                     r * .025, 1.5, "#7a5a50", alpha=.55, taper=(.3, .3))
        p.stroke([(bx2 - r * .3, by2 - r * .02), (bx2 + r * .3, by2 - r * .02)], r * .05, r * .05, "#e0a43a", taper=(.2, .2))     # a mustard band
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, F3_HAIR, K.hair_region(40, 10, -46, 12), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.04, locks=7, seed=13)
    bun()
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec, marks=tuple(spec.get("marks", ())) + ("blush",)), ink)
    for sg in (-1, 1):       # small gold hoops
        x, y, z = K.on_ball(hx, hy, r, sg * 96, -30, yaw, pitch)
        if z > -.05:
            p.ink(ellipse(x, y + r * .1, r * .06, r * .08), max(3, r * .025), "#e8b84a")

def friend4_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    # bald: a soft shine on the crown, a little dark hair low at the back and sides
    sx, sy, sz = K.on_ball(hx, hy, r, -20, 55, yaw, pitch)
    if sz > .2: p.add(ellipse(sx, sy, r * .2, r * .1, -25), "#ffffff", alpha=.35, blur=r * .05)
    K.short_beard(p, hx, hy, r, yaw, pitch, BEARD, L, rim=rimc, rim_dir=rd, ink=ink * .85, top=-30, seed=4)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)

HEADS = dict(hero=hero_head, friend1=friend1_head, friend2=friend2_head, friend3=friend3_head, friend4=friend4_head)


# ====================================================================== bodies (chest-up, costume detail)
CLOTH = dict(hero=(TEAL, TEAL_SH), friend1=(CORAL, CORAL_SH), friend2=(CARDI, CARDI_SH), friend3=(LILAC, LILAC_SH), friend4=(NAVY, NAVY_SH))

def torso(p, hx, hy, r, col, shade, L, rd, rimc, ink=13, bottom=4.6, w=1.0, lean=0.0, rim_px=12, R=220, yaw_off=0.0, ao=.6):
    """the house bean torso under a head (chest-up shots run off the frame bottom). yaw_off shifts the belly toward the face side."""
    k = r * w; o = r * yaw_off
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8), (hx - k * 1.15 + o * .5, hy + r * 1.05), (hx - k * 1.32 + o, hy + r * 1.7),
                  (hx - k * 1.18 + o + lean, hy + r * bottom), (hx + k * 1.22 + o + lean, hy + r * bottom), (hx + k * 1.36 + o, hy + r * 1.7),
                  (hx + k * 1.15 + o * .5, hy + r * 1.05), (hx + r * .5 + lean * .2, hy + r * .82)], t=.8)
    m = form(p, tor, col, light=L, shade=shade, core=.1, grad=.8, bounce="#6a5a6a", rim=rimc, rim_dir=rd, rim_px=rim_px,
             ink=ink, ao=ao, ao_r=24, R=R)
    return m.full(), tor

def dressed(p, who, hx, hy, r, yaw, pitch, spec, L, rd, rimc="#ffd8b0", ink=12, bottom=6.5, head=True, w=1.0, hood_up=None):
    """chest-up body in its costume, then the head. Returns the body mask.
       hero    teal hoodie: hood bunched behind the neck (or up: hood_up = 'open' | 'half' | 'shut'), mustard drawstrings, kangaroo pocket, rib seams
       friend1 coral shirt: collar, button placket, chest pocket, rolled sleeves (arms drawn by the shot)
       friend2 mustard cardigan open over a white tee: buttons, knit, ribbed edges
       friend3 lilac top: scoop neck, a fine gold chain, soft gathers
       friend4 navy zip jacket: stand collar, zip, chest pocket, cream tee at the neck"""
    col, shd = CLOTH[who]; lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)          # the front centre line turns with the head
    if who == "hero" and hood_up is None:   # hood bunched behind the neck
        form(p, ellipse(hx - lat * r * .25, hy + r * .74, r * 1.08, r * .44, -6 * lat), mix(TEAL, "#000000", .15), light=L, shade=TEAL_SH, core=.15,
             rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=40)
    bm, tor = torso(p, hx, hy, r, col, shd, L, rd, rimc, ink=ink, bottom=bottom, w=w, rim_px=12, R=260, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=10, r=(40, 110), a=.2, seed=len(who))
    if who == "hero":
        p.stroke([(hx - r * .62, hy + r * .86), (fx, hy + r * 1.06), (hx + r * .7, hy + r * .9)], r * .1, r * .1, mix(TEAL, "#000000", .3), clip=bm, taper=(.2, .2))
        for sg in (-1, 1):
            p.stroke([(hx + sg * r * .45, hy + r * .92), (hx + sg * r * .9, hy + r * 1.45), (hx + sg * r * 1.18, hy + r * 1.95)], 4, 4, "#0e2a2e", alpha=.6, clip=bm, taper=(0, 0))
        if hood_up is None:
            for sg, x in [(-1, fx - r * .17), (1, fx + r * .17)]:          # mustard drawstrings with metal aglets
                p.stroke([(x, hy + r * 1.0), (x + sg * 4, hy + r * 1.5), (x + sg * 8, hy + r * 1.95)], r * .055, r * .05, MUSTARD, clip=bm, taper=(0, 0))
                form(p, ellipse(x + sg * 8, hy + r * 2.0, r * .045, r * .07), "#c8c0b0", light=L, shade="#6a6460", spec=(.5, 4), ink=3, R=4, clip=bm)
                form(p, ellipse(x, hy + r * .98, r * .06, r * .05), "#1a2a2c", light=L, shade="#0a0a0a", ink=2, R=3, clip=bm)     # eyelets
        pk = spline([(fx - r * .85, hy + r * 3.0), (fx + r * .85, hy + r * 2.95), (fx + r * 1.05, hy + r * 3.75), (fx - r * 1.0, hy + r * 3.8)], t=.3)
        form(p, pk, mix(TEAL, "#000000", .05), light=L, shade=TEAL_SH, core=.1, ink=7, R=30, clip=bm)
        K.folds(p, bm, [[(hx - r * .9, hy + r * 1.8), (hx - r * .5, hy + r * 2.3)], [(hx + r * .1, hy + r * 2.3), (hx + r * .45, hy + r * 2.65)],
                        [(hx - r * 1.1, hy + r * 3.9), (hx - r * .7, hy + r * 4.2)], [(hx + r * .2, hy + r * 4.4), (hx + r * .6, hy + r * 4.8)]],
                w=r * .2, dark="#051416", lit="#a8f0f0", a=.45, blur=10, light2=(1, -.3))
    elif who == "friend1":
        for sg in (-1, 1):   # the shirt collar points
            cp = poly([(fx, hy + r * 1.0), (fx + sg * r * .55, hy + r * .78), (fx + sg * r * .48, hy + r * 1.28)])
            form(p, cp, mix(CORAL, "#ffffff", .12), light=L, shade=CORAL_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10, clip=bm)
        p.stroke([(fx, hy + r * 1.05), (fx + lat * 3, 1990)], 5, 5, mix(CORAL, "#000000", .35), alpha=.8, clip=bm, taper=(0, 0))
        for k in range(4):
            form(p, ellipse(fx + lat * 12, hy + r * (1.5 + .7 * k), r * .055, r * .055), "#f6efe0", light=L, shade="#a89880", spec=(.5, 6), ink=3, R=4, clip=bm)
        px_ = fx - lat * r * .7
        form(p, poly([(px_ - r * .3, hy + r * 1.75), (px_ + r * .3, hy + r * 1.72), (px_ + r * .28, hy + r * 2.25), (px_ - r * .28, hy + r * 2.28)]),
             mix(CORAL, "#000000", .06), light=L, shade=CORAL_SH, ink=6, R=8, clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
                w=r * .22, dark="#3a0806", lit="#ffd0c0", a=.45, blur=10, light2=(1, -.3))
    elif who == "friend2":
        # the tee in the open front, the cardigan's two fronts with ribbed edges and buttons
        tee = poly([(fx - r * .5, hy + r * .85), (fx + r * .5, hy + r * .85), (fx + r * .42, 1990), (fx - r * .42, 1990)])
        form(p, tee, TEE_W, light=L, shade=TEE_W_SH, core=.1, ink=6, R=20, clip=bm)
        p.stroke([(fx - r * .42, hy + r * .88), (fx, hy + r * 1.08), (fx + r * .42, hy + r * .88)], r * .07, r * .07, mix(TEE_W, "#000000", .2), clip=bm, taper=(.2, .2))
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), "#6a4214", step=int(r * .15), a=.32)
        for sg in (-1, 1):
            edge = [(fx + sg * r * .5, hy + r * .85), (fx + sg * r * .46, 1990)]
            p.stroke(edge, r * .14, r * .14, mix(CARDI, "#000000", .1), clip=bm, taper=(0, 0))
            p.stroke(edge, 3, 3, mix(CARDI, "#000000", .5), clip=bm, taper=(0, 0))
            if sg == lat:
                for k in range(3):
                    form(p, ellipse(fx + sg * r * .47, hy + r * (1.6 + .75 * k), r * .06, r * .06), "#7a4a20", light=L, shade="#3a2010", spec=(.5, 6), ink=3, R=4, clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.0), (hx - r * .6, hy + r * 2.7)], [(hx + r * .95, hy + r * 2.3), (hx + r * .6, hy + r * 3.0)]],
                w=r * .22, dark="#2a1404", lit="#fff0c0", a=.45, blur=10, light2=(1, -.3))
    elif who == "friend3":
        sc = spline([(fx - r * .7, hy + r * .9), (fx, hy + r * 1.45), (fx + r * .7, hy + r * .9), (fx + r * .3, hy + r * .78), (fx - r * .3, hy + r * .78)], t=.6)
        form(p, sc, SKIN, light=L, shade=SKIN_SH, core=.15, ink=6, R=20, clip=bm)
        p.stroke([(fx - r * .45, hy + r * .95), (fx, hy + r * 1.28), (fx + r * .45, hy + r * .95)], 3, 3, "#e8b84a", clip=bm)
        form(p, ellipse(fx, hy + r * 1.3, r * .05, r * .06), "#e8b84a", light=L, shade="#8a6020", spec=(.6, 8), ink=2, R=3)
        K.folds(p, bm, [[(fx - r * .3, hy + r * 1.6), (fx - r * .2, hy + r * 2.4)], [(fx + r * .3, hy + r * 1.6), (fx + r * .25, hy + r * 2.5)],
                        [(hx - r * 1.0, hy + r * 2.4), (hx - r * .6, hy + r * 3.0)]], w=r * .2, dark="#1a0a2a", lit="#f0e0ff", a=.45, blur=10, light2=(1, -.3))
    elif who == "friend4":
        nk = poly([(fx - r * .42, hy + r * .84), (fx + r * .42, hy + r * .84), (fx + r * .3, hy + r * 1.2), (fx - r * .3, hy + r * 1.2)])
        form(p, nk, "#e8e0d0", light=L, shade="#9a9080", core=.1, ink=5, R=8, clip=bm)
        for sg in (-1, 1):    # stand collar
            cl = poly([(fx + sg * r * .1, hy + r * 1.15), (fx + sg * r * .62, hy + r * .8), (fx + sg * r * .7, hy + r * 1.02), (fx + sg * r * .14, hy + r * 1.4)])
            form(p, cl, mix(NAVY, "#ffffff", .08), light=L, shade=NAVY_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10, clip=bm)
        p.stroke([(fx, hy + r * 1.3), (fx + lat * 4, 1990)], 7, 7, "#c8c4c0", alpha=.9, clip=bm, taper=(0, 0))          # zip
        form(p, poly([(fx - 6, hy + r * 1.45), (fx + 6, hy + r * 1.45), (fx + 5, hy + r * 1.75), (fx - 5, hy + r * 1.75)]), "#d8d4d0", light=L, shade="#7a7470", spec=(.6, 6), ink=3, R=3)
        px_ = fx - lat * r * .72
        p.stroke([(px_ - r * .3, hy + r * 1.9), (px_ + r * .3, hy + r * 1.86)], 4, 4, mix(NAVY, "#000000", .5), clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)],
                        [(hx - r * .9, hy + r * 4.0), (hx - r * .4, hy + r * 4.5)]], w=r * .22, dark="#02040e", lit="#a8b8f0", a=.45, blur=10, light2=(1, -.3))
    if bottom > 5:     # the lower torso (chest-up figures run off the frame): long pull folds and a soft hem shadow so it never reads as a slab
        K.folds(p, bm, [[(hx - r * .7, hy + r * 4.9), (hx - r * .45, hy + r * 5.9)], [(hx + r * .55, hy + r * 5.1), (hx + r * .3, hy + r * 6.2)],
                        [(hx - r * 1.05, hy + r * 3.2), (hx - r * .8, hy + r * 3.9)]], w=r * .2, dark=mix(shd, "#000000", .5), lit=mix(col, "#ffffff", .6), a=.4, blur=10, light2=(1, -.3))
        p.multiply(ellipse(hx, hy + r * bottom, r * 1.6, r * 1.4), (.72, .66, .74), alpha=.55, blur=r * .5, clip=bm)
    if head:
        if who == "hero" and hood_up:
            hero_hooded(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink, hood_up)
        else:
            HEADS[who](p, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc)
    return bm

def hero_hooded(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink, stage):
    """the hood UP and pulled shut by its mustard drawstrings: 'open' (round the face), 'half' (cinched to the cheeks),
    'shut' (a puckered round hole, only the squeezed-shut eyes showing)"""
    ox, oy, _ = K.on_ball(hx, hy, r, 0, -6, yaw, pitch)            # the opening's centre follows the face
    R = r * 1.32
    hood = spline([(hx - R * .98, hy + r * .5), (hx - R * 1.02, hy - r * .2), (hx - R * .7, hy - R * .9), (hx, hy - R * 1.08), (hx + R * .7, hy - R * .9),
                   (hx + R * 1.02, hy - r * .2), (hx + R * .98, hy + r * .5), (hx + R * .6, hy + r * 1.05), (hx - R * .6, hy + r * 1.05)], t=.8)
    hm = form(p, hood, TEAL, light=L, shade=TEAL_SH, core=.05, grad=.85, rim=rimc, rim_dir=rd, rim_px=12, ink=ink, R=90).full()
    p.stroke([(hx, hy - R * 1.06), (hx + 6, hy - R * .3)], 4, 2, mix(TEAL, "#000000", .45), alpha=.6, clip=hm, taper=(.1, .5))     # crown seam
    open_r = {"open": (r * .9, r * .94), "half": (r * .66, r * .72), "shut": (r * .4, r * .38)}[stage]
    if stage == "shut": ox, oy, _ = K.on_ball(hx, hy, r, 0, -2, yaw, pitch)
    ow, oh = open_r
    hole = ellipse(ox, oy, ow, oh)
    # the face inside the opening (the head drawn, then clipped to the hole)
    face = Plane()
    sp = dict(spec)
    K.head(face, hx, hy, r, yaw, pitch, light=L, rim=None, ink=ink, spec=sp, face=(stage != "shut"))
    tuft_ok = stage == "open"
    holem = rast(hole).full()
    p.rgb = p.rgb * (1 - holem[..., None]) + face.rgb * holem[..., None]
    p.a = np.maximum(p.a, holem * face.a)
    # inner shadow of the hood rim on the face, the puckered rim with gathers
    p.multiply(Mask(np.clip(holem - cv2.GaussianBlur(holem, (0, 0), r * .06), 0, 1) * 2, 0, 0), (.42, .5, .55), alpha=.8)
    rimw = r * (.16 if stage == "open" else .2)
    ring = rast(hole, stroke=rimw)
    K.form_m(p, ring, mix(TEAL, "#ffffff", .06), light=L, shade=TEAL_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .7, R=rimw * .5)
    n_g = {"open": 0, "half": 14, "shut": 18}[stage]
    for k in range(n_g):                                             # gathers radiating out from the cinched hole
        a = k / max(1, n_g) * 6.283
        p0 = (ox + math.cos(a) * (ow + rimw * .4), oy + math.sin(a) * (oh + rimw * .4))
        p1 = (ox + math.cos(a) * (ow + r * (.35 if stage == "half" else .55)), oy + math.sin(a) * (oh + r * (.35 if stage == "half" else .55)))
        p.stroke([p0, p1], r * .035, 1.5, mix(TEAL, "#000000", .5), alpha=.6, clip=hm, taper=(.1, .7))
    if stage == "shut":       # only his nose pokes out of the cinched hole (no eye: Critic, it read as a cyclops eye)
        nx_, ny_ = ox + ow * .04, oy + oh * .02
        r = r * 1.45                                            # a bigger nose: it fills the round hole
        p.multiply(ellipse(nx_ + r * .03, ny_ + r * .1, r * .16, r * .07), (.6, .5, .52), alpha=.7, blur=r * .03)
        form(p, spline([(nx_ - r * .12, ny_ + r * .04), (nx_ - r * .05, ny_ - r * .11), (nx_ + r * .07, ny_ - r * .1), (nx_ + r * .13, ny_ + r * .03),
                        (nx_ + r * .04, ny_ + r * .1), (nx_ - r * .07, ny_ + r * .09)], closed=True, t=.7), "#f6e8e0", light=L, shade="#c89a92",
             core=.15, grad=.7, spec=(.6, 10), ink=ink * .6, R=r * .1)
        for sg in (-1, 1): p.flat(ellipse(nx_ + sg * r * .045, ny_ + r * .05, r * .022, r * .015), "#6a3a3a", alpha=.8)
    # the drawstrings: out of the eyelets under the opening, into the ball hands (drawn by the shot)
    return dict(hole=(ox, oy, ow, oh), eyelets=[(ox - ow * .55 - rimw * .6, oy + oh + rimw * .2), (ox + ow * .55 + rimw * .6, oy + oh + rimw * .2)])


# ====================================================================== arms, hands, props
def arm(p, sh, hand, col, L, rd, rimc, hr, ink=12, w=None, bend=.18):
    return K.arm(p, sh, hand, col, L, hr, rim=rimc, rim_dir=rd, ink=ink, w=w, bend=bend)

def ball_hand(p, x, y, r, L, rd, rimc, ink=11, knuckles=0, k_ang=0.0):
    return D.ball_hand(p, x, y, r, col=SKIN, light=L, shade=SKIN_SH, rim=rimc, rim_dir=rd, ink=ink, knuckles=knuckles, k_ang=k_ang)

def red_cup(p, x, y, s, L, rd, rimc, ink=9, tilt=0.0):
    """the red party cup (white rolled rim, ridges), base centre (x, y), height s"""
    w0, w1 = s * .36, s * .27
    t = math.radians(tilt); cs, sn = math.cos(t), math.sin(t)
    def R(u, v): return (x + u * cs - v * sn, y + u * sn + v * cs)
    body = poly([R(-w0, -s), R(w0, -s), R(w1, 0), R(-w1, 0)])
    m = form(p, body, CUP_RED, light=L, shade="#6a0e1a", core=.05, grad=.85, rim=rimc, rim_dir=rd, rim_px=6, spec=(.25, 14), ink=ink, R=s * .2).full()
    for k in (.3, .55, .8):
        u = w0 + (w1 - w0) * k
        p.stroke([R(-u, -s * (1 - k)), R(u, -s * (1 - k))], 2.5, 2.5, "#7a1018", alpha=.6, clip=m, taper=(0, 0))
    form(p, ellipse(*R(0, -s), w0 * 1.02, s * .07, tilt), "#f4ece0", light=L, shade="#a89c90", core=.1, ink=ink * .8, R=6)
    p.flat(ellipse(*R(0, -s + s * .01), w0 * .82, s * .04, tilt), "#3a0a10", alpha=.85)
    return m

def mug(p, x, y, s, L, rd, rimc, col="#e8dcc8", ink=9):
    body = spline([(x - s * .4, y - s), (x + s * .4, y - s), (x + s * .38, y - s * .05), (x + s * .3, y), (x - s * .3, y), (x - s * .38, y - s * .05)], t=.3)
    form(p, ellipse(x + s * .48, y - s * .55, s * .2, s * .24), col, light=L, shade="#8a7a6a", core=.1, ink=ink * .8, R=6)
    p.flat(ellipse(x + s * .48, y - s * .55, s * .09, s * .13), "#2a1e1a")
    m = form(p, body, col, light=L, shade="#8a7a6a", core=.05, grad=.8, rim=rimc, rim_dir=rd, rim_px=5, spec=(.3, 14), ink=ink, R=s * .2)
    p.flat(ellipse(x, y - s, s * .4, s * .08), "#4a2a1e")
    return m

def string_lights(p, pts, n=14, sag=50, col="#ffd890", seed=0, size=1.0, wire="#1e1418"):
    """a swag of bulbs between two points; returns the bulb positions (for glows)"""
    (x0, y0), (x1, y1) = pts; out = []
    wpts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, 40)]
    p.stroke(wpts, 3 * size, 3 * size, wire, taper=(0, 0))
    for i in range(1, n):
        t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        p.stroke([(x, y), (x, y + 10 * size)], 3 * size, 3 * size, wire, taper=(0, 0))
        p.flat(ellipse(x, y + 19 * size, 8 * size, 11 * size), col); p.ink(ellipse(x, y + 19 * size, 8 * size, 11 * size), 2 * size, "#5a3a20")
        p.flat(ellipse(x - 2 * size, y + 15 * size, 3 * size, 4 * size), "#ffffff", alpha=.9)
        out.append((x, y + 19 * size))
    return out

BOOK_COLS = ["#3a5a8a", "#8a3a3a", "#5a7a4a", "#c8a040", "#6a4a7a", "#2a6a6a", "#9a5a2a", "#4a4a5a", "#b8584a", "#3e6e5c"]

def shelf_books(p, x0, x1, y, L, seed=0, hmin=110, hmax=180, wmin=24, wmax=44):
    form(p, poly([(x0 - 10, y), (x1 + 10, y), (x1 + 10, y + 24), (x0 - 10, y + 24)]), "#5a3a24", light=L, shade="#2a1810", core=.1, ink=7, R=4)
    x = x0; i = 0; rr = np.random.default_rng(seed)
    while x < x1 - wmin:
        w = int(rr.integers(wmin, wmax)); h = int(rr.integers(hmin, hmax))
        lean = 0 if rr.random() > .12 else 10
        col = BOOK_COLS[int(rr.integers(0, len(BOOK_COLS)))]
        shp = poly([(x, y - h), (x + w, y - h), (x + w + lean, y), (x + lean, y)]) if not lean else poly([(x + lean, y - h), (x + w + lean, y - h + 3), (x + w, y), (x, y)])
        form(p, shp, col, light=L, shade=mix(col, "#100808", .65), core=.1, ink=5, R=4)
        p.stroke([(x + 4, y - h + 18), (x + w - 4, y - h + 18)], 3, 3, "#e8c060", alpha=.7)
        p.stroke([(x + 4, y - 22), (x + w - 4, y - 22)], 3, 3, "#e8c060", alpha=.5)
        x += w + 3; i += 1

def wall_paper(p, x0, y0, x1, y1, base, shade, stripe, L, step=70, dots=True, seed=0):
    shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    m = form(p, shp, base, light=L, shade=shade, core=-.7, grad=.5, ink=0, R=300).full()
    for x in np.arange(x0, x1, step):
        p.stroke([(x, y0), (x, y1)], step * .22, step * .22, stripe, alpha=.4, clip=m, taper=(0, 0))
        if dots:
            for y in np.arange(y0 + 20, y1, step * .9):
                p.flat(ellipse(x + step * .5, y + (x // step % 2) * step * .45, 4, 4), stripe, alpha=.55, clip=m)
    return m

def blanket(p, shape, L, rd, rimc, col="#c8604a", col2="#e8c48a", ink=11, seed=0, checks=60):
    """a soft knitted throw: rust with cream checks, folds"""
    m = form(p, shape, col, light=L, shade=mix(col, "#2a0a0a", .55), core=.0, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=90).full()
    b = rast(shape).box
    for x in np.arange(b[0], b[2], checks):
        p.stroke([(x, b[1]), (x + 30, b[3])], checks * .18, checks * .18, col2, alpha=.45, clip=m, taper=(0, 0))
    for y in np.arange(b[1], b[3], checks):
        p.stroke([(b[0], y), (b[2], y + 20)], checks * .18, checks * .18, col2, alpha=.45, clip=m, taper=(0, 0))
    return m

def dew_drop(p, x, y, rad, L, glint=0.0, bg_col="#3a4a7a"):
    """a round water drop hanging from the thread: clear body (darker refraction of the bg), a bright caustic at its
    bottom, the window reflection at the top, the glint star (0..1)"""
    m = rast(ellipse(x, y, rad, rad * 1.04)).full()
    p.flat(ellipse(x, y, rad, rad * 1.04), mix(bg_col, "#000000", .35), alpha=.85)
    p.flat(ellipse(x, y + rad * .25, rad * .8, rad * .65), "#ffb860", alpha=.55, clip=m, blur=rad * .15)
    p.flat(ellipse(x - rad * .1, y + rad * .55, rad * .45, rad * .22), "#ffe2a8", alpha=.9, clip=m, blur=rad * .06)
    p.flat(ellipse(x - rad * .35, y - rad * .45, rad * .25, rad * .16, -30), "#ffffff", alpha=.95, clip=m)
    p.flat(ellipse(x + rad * .3, y - rad * .55, rad * .1, rad * .07, 20), "#ffffff", alpha=.7, clip=m)
    p.ink(ellipse(x, y, rad, rad * 1.04), max(2, rad * .04), "#1a1420", alpha=.7)
    if glint > 0:
        gx, gy = x - rad * .35, y - rad * .45
        s = rad * (.5 + 1.6 * glint)
        for ang, ln in ((0, 1.0), (90, 1.0), (45, .5), (135, .5)):
            a = math.radians(ang)
            p.stroke([(gx - math.cos(a) * s * ln, gy - math.sin(a) * s * ln), (gx, gy), (gx + math.cos(a) * s * ln, gy + math.sin(a) * s * ln)],
                     .8, rad * .07 * (.5 + glint), "#fff8e8", alpha=.95 * glint, taper=(1, 1))
        p.add(ellipse(gx, gy, rad * .6 * (.5 + glint), rad * .6 * (.5 + glint)), "#fff4d8", alpha=.8 * glint, blur=rad * .2)
    return m


# ====================================================================== the party room (a friend's living room, evening)
PARTY = dict(wall="#a8506a", wall_sh="#4a1a34", stripe="#c8687e", floor="#6a3a2a", rug="#3e5a6a", rug2="#e8b86a", sky0="#ffb487", sky1="#7a4a8a")

def city_window(p, x0, y0, x1, y1, L, seed=0, sky=("#ffc48a", "#e0788a", "#6a4a8a"), frame_col="#3a2028"):
    """an evening city through a big window: dusk gradient, far blocks with lit windows, mullions, a sill"""
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    wm = rast(win).full()
    p.grad(win, [(0, sky[2]), (.55, sky[1]), (1, sky[0])], (0, y0), (0, y1))
    r_ = np.random.default_rng(seed); x = x0 - 20
    while x < x1:
        w = r_.uniform(70, 150); top = y1 - r_.uniform(.18, .55) * (y1 - y0)
        cc = mix("#5a3a6a", "#2a1a3a", r_.uniform(0, .5))
        p.flat(poly([(x, y1), (x, top), (x + w, top), (x + w, y1)]), cc, clip=wm)
        for j in range(int(w // 22)):
            for k in range(int((y1 - top) // 30)):
                if r_.random() < .4:
                    wx, wy = x + 8 + j * 22, top + 12 + k * 30
                    p.flat(poly([(wx, wy), (wx + 9, wy), (wx + 9, wy + 13), (wx, wy + 13)]), "#ffd890" if r_.random() < .8 else "#ff9a6a", clip=wm)
        x += w + r_.uniform(4, 16)
    for xm in np.linspace(x0, x1, 3)[1:-1]:
        p.stroke([(xm, y0), (xm, y1)], 16, 16, frame_col, taper=(0, 0))
    p.stroke([(x0, (y0 + y1) * .5), (x1, (y0 + y1) * .5)], 14, 14, frame_col, taper=(0, 0))
    for (a, b) in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1))):
        p.stroke([a, b], 24, 24, frame_col, taper=(0, 0))
    form(p, poly([(x0 - 30, y1), (x1 + 30, y1), (x1 + 30, y1 + 30), (x0 - 30, y1 + 30)]), "#5a3a34", light=L, shade="#2a1418", core=.1, ink=6, R=6)
    return wm

def party_wall(p, seed=0, L=(.2, -.5, .7), lights_y=(250, 330), shelf=True, window=(600, 380, 1060, 1080), lamp=(140, 980)):
    """the eye-level party wall behind chest-up figures: patterned wallpaper, a window of the evening city, a bookshelf,
    a floor lamp, string lights swagged across the top. Returns the bulb positions (for the glows)."""
    wall_paper(p, -60, -60, 1140, 1980, PARTY["wall"], PARTY["wall_sh"], PARTY["stripe"], L, step=76, seed=seed)
    if window: city_window(p, *window, L, seed=seed + 3)
    if shelf:
        for y in (520, 800, 1080):
            shelf_books(p, 0, 420, y, L, seed=seed + y)
        form(p, poly([(-20, 380), (440, 380), (440, 400), (-20, 400)]), "#5a3a24", light=L, shade="#2a1810", core=.1, ink=7, R=4)
        form(p, ellipse(330, 340, 46, 40), "#6a8a4a", light=L, shade="#2a3a1a", ink=5, R=20)        # a little plant on top
        form(p, poly([(300, 380), (360, 380), (352, 344), (308, 344)]), "#c86a3a", light=L, shade="#5a2a10", ink=5, R=6)
    if lamp:
        lx, ly = lamp
        p.stroke([(lx, ly), (lx, 1980)], 10, 10, "#2a1a18", taper=(0, 0))
        form(p, poly([(lx - 90, ly), (lx + 90, ly), (lx + 60, ly - 150), (lx - 60, ly - 150)]), "#ffe2b0", light=(0, 0, 1), shade="#e8a860", ink=7, R=10)
    bulbs = []
    y0, y1 = lights_y
    bulbs += string_lights(p, ((-40, y0), (560, y0 + 10)), n=9, sag=y1 - y0, seed=seed)
    bulbs += string_lights(p, ((520, y0 + 10), (1120, y0 - 6)), n=9, sag=y1 - y0 - 10, seed=seed + 1)
    return bulbs

def bulb_glows(bulbs, r=70, k=.35, col=(1, .82, .55)):
    return [(x, y, r, col, k, 1.6) for (x, y) in bulbs]


# ====================================================================== the hero through Artist A's model (genius_cast.hero)
def smile_spec(size, **kw):
    """the hero's smile sizes 1-4 (35-36 step up a size with each friend who leaves): 1 polite, 2 warm, 3 open grin, 4 beaming"""
    s = {1: dict(mouth="smile", mouth_w=.6, eyes="open", lid=.15, brows="calm"),
         2: dict(mouth="smile", mouth_w=1.0, eyes="open", lid=.25, brows="calm"),
         3: dict(mouth="open", mouth_w=1.15, eyes="open", lid=.3, brows="up"),
         4: dict(mouth="laugh", mouth_w=1.3, eyes="happy", brows="up", marks=("blush",))}[size]
    s.update(kw); return s

def hero_fig(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=13, bottom=6.5, arms=(), pencil=True, **kw):
    """the hero chest-up through genius_cast.hero (A's model); falls back to the stand-in when A's file is not importable"""
    sp = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2, mouth_lat=-30)
    sp.update(spec)
    if G is not None and hasattr(G, "hero"):
        if not pencil and kw.get("head", True):     # close angles where the ear pencil would cross the face: head without it
            out = G.hero(p, hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rim=rimc, bottom=bottom, arms=list(arms), **dict(kw, head=False))
            out.update(G.hero_head(p, hx + kw.get("head_dx", 0.0), hy + kw.get("head_dy", 0.0), r, yaw, pitch, sp, L, rd, ink=ink, rim=rimc,
                                   tuft=kw.get("tuft", 1.0), tuft_flat=kw.get("tuft_flat", 0.0), pencil=False) or {})
            return out
        return G.hero(p, hx, hy, r, yaw, pitch, sp, L, rd, ink=ink, rim=rimc, bottom=bottom, arms=list(arms), **kw)
    bm = dressed(p, "hero", hx, hy, r, yaw, pitch, sp, L, rd, rimc, ink=ink, bottom=bottom)
    for ar in arms:
        sh = ar["sh"] if not isinstance(ar.get("sh"), str) else (hx + r * 1.05, hy + r * 1.35)
        K.arm(p, sh, ar["hand"], TEAL, L, ar.get("hr", r * .3), rim=rimc, rim_dir=rd, ink=ink, bend=ar.get("bend", .18))
        if ar.get("hold"): ar["hold"](p, tuple(ar["hand"]))
    return dict(bm=bm)


# ====================================================================== the party room from HIGH in the bookshelf corner (34, 36)
HW_VP = (700, -900)          # the floor boards run to a vanishing point above the frame (the lens looks down about 40 deg)
HW_WALL_Y = 560              # the foot of the back wall
HW_DOOR = (40, 250, 230, 800)   # the door in the left wall: x0, top y, x1, bottom y (open, the hall lit beyond)

def party_high_room(p, L=(.3, -.5, .7), gold=0.0, seed=34):
    """back wall (window of the evening city top right, string lights, a sofa against it), the left wall with the open
    door, a wooden floor in perspective with a round rug in the middle. gold 0..1: the room cooling to gold as it empties."""
    wall = mix(PARTY["wall"], "#c8784a", .35 * gold); wall_sh = mix(PARTY["wall_sh"], "#5a2a14", .35 * gold)
    # back wall
    wall_paper(p, -60, -60, 1140, HW_WALL_Y, wall, wall_sh, mix(PARTY["stripe"], "#e89a5a", .3 * gold), L, step=60, seed=seed)
    city_window(p, 600, 40, 1000, 400, L, seed=seed)
    # left wall: a darker plane slanting in, with the open door (the hall beyond lit warm)
    lw = poly([(-60, -60), (260, -60), (260, HW_WALL_Y), (-60, HW_WALL_Y + 520)])
    form(p, lw, mix(wall, "#000000", .25), light=L, shade=mix(wall_sh, "#000000", .3), core=-.6, grad=.4, ink=8, R=200)
    x0, y0, x1, y1 = HW_DOOR
    door = poly([(x0, y0 + 40), (x1, y0), (x1, y1 - 120), (x0, y1)])
    p.grad(door, [(0, "#ffe2b0"), (1, "#e8a060")], (x1, y0), (x0, y1))
    p.flat(poly([(x0 + 30, y1 - 120), (x1, y1 - 190), (x1, y1 - 120), (x0, y1)]), "#c88a50", alpha=.8)     # hall floor
    p.ink(door, 8, INK)
    leaf = poly([(x1, y0), (x1 + 70, y0 + 30), (x1 + 70, y1 - 100), (x1, y1 - 120)])                       # the door leaf swung open
    form(p, leaf, "#8a5a3a", light=L, shade="#3a2214", core=.1, ink=7, R=20)
    form(p, ellipse(x1 + 52, (y0 + y1) / 2 - 20, 8, 8), "#e8c060", light=L, shade="#8a6020", spec=(.6, 6), ink=3, R=4)
    # floor
    fl = poly([(-60, HW_WALL_Y), (1140, HW_WALL_Y), (1140, 1980), (-60, 1980)])
    fm = form(p, fl, mix("#8a5a3a", "#c08850", .3 * gold), light=(0, -.3, 1), shade="#3a2014", core=-.6, grad=.5, ink=0, R=400).full()
    vx, vy = HW_VP
    for k in range(-14, 22):
        xb = vx + k * 140
        p.stroke([(vx + (xb - vx) * (HW_WALL_Y - vy) / (1980 - vy), HW_WALL_Y), (xb, 1980)], 3, 5, "#3a2014", alpha=.55, clip=fm, taper=(0, 0))
    r_ = np.random.default_rng(seed)
    for k in range(60):         # board ends, staggered
        xb = vx + r_.integers(-14, 22) * 140 + 70; y = r_.uniform(HW_WALL_Y + 30, 1900)
        t = (y - vy) / (1980 - vy); xa = vx + (xb - 70 - vx) * t; xc = vx + (xb + 70 - vx) * t
        p.stroke([(xa, y), (xc, y)], 2, 2, "#3a2014", alpha=.45, clip=fm, taper=(0, 0))
    p.multiply(poly([(-60, HW_WALL_Y), (1140, HW_WALL_Y), (1140, HW_WALL_Y + 60), (-60, HW_WALL_Y + 60)]), (.6, .5, .55), alpha=.6, blur=20)
    # skirting board
    form(p, poly([(260, HW_WALL_Y - 26), (1140, HW_WALL_Y - 26), (1140, HW_WALL_Y), (260, HW_WALL_Y)]), "#e8d8c0", light=L, shade="#8a7a6a", ink=5, R=6)
    # the rug (an ellipse in perspective), with a border and a pattern
    rug = ellipse(600, 1180, 470, 300)
    rm = form(p, rug, PARTY["rug"], light=(0, -.3, 1), shade="#1a2a34", core=-.5, grad=.4, ink=8, R=80).full()
    p.ink(ellipse(600, 1180, 420, 262), 14, PARTY["rug2"], alpha=.85, clip=rm)
    p.ink(ellipse(600, 1180, 300, 186), 8, "#d86a5a", alpha=.7, clip=rm)
    for a in np.linspace(0, 6.28, 16, endpoint=False):
        p.flat(ellipse(600 + 360 * math.cos(a), 1180 + 224 * math.sin(a), 14, 9), "#e8d8b0", alpha=.8, clip=rm)
    # the sofa against the back wall (right of the window's foot), cushions, a side table with a lamp
    sx0, sx1, sy = 560, 1000, HW_WALL_Y + 70
    form(p, poly([(sx0, sy - 190), (sx1, sy - 190), (sx1 + 30, sy + 40), (sx0 - 30, sy + 40)]), "#6a7a5a", light=L, shade="#2a3420", core=.0, ink=9, R=40)
    form(p, poly([(sx0 + 10, sy - 60), (sx1 - 10, sy - 60), (sx1 + 20, sy + 30), (sx0 - 20, sy + 30)]), "#7e8e6a", light=L, shade="#34402a", core=.1, ink=7, R=30)
    for k, col in enumerate(("#e8b84a", "#d8606a")):
        form(p, ellipse(sx0 + 90 + k * 280, sy - 100, 70, 55, -10 + 20 * k), col, light=L, shade=mix(col, "#000000", .5), core=.1, ink=6, R=30)
    for sgn, x in ((-1, sx0 - 40), (1, sx1 + 40)):
        form(p, poly([(x - 34, sy - 210), (x + 34, sy - 210), (x + 40, sy + 40), (x - 40, sy + 40)]), "#5a6a4a", light=L, shade="#24301c", core=.1, ink=8, R=20)
    # a low coffee table by the rug's far edge with cups and a bowl of crisps
    tbl = poly([(380, 900), (760, 900), (790, 980), (350, 980)])
    form(p, tbl, "#6a4028", light=(0, -.3, 1), shade="#2a160c", core=.1, ink=8, R=20)
    form(p, poly([(350, 980), (790, 980), (790, 1004), (350, 1004)]), "#4a2a18", light=L, shade="#20100a", ink=6, R=4)
    for (x, y) in ((440, 950), (520, 935), (690, 950)):
        red_cup(p, x, y, 46, L, (0, -1, 0), "#ffd0a0", ink=5)
    form(p, ellipse(610, 940, 52, 22), "#e8e0d0", light=L, shade="#8a8070", ink=5, R=10)
    for k in range(9): p.flat(ellipse(590 + (k % 3) * 18, 932 + (k // 3) * 6, 9, 6), "#e8b84a")
    # string lights along the back wall and over the door
    bulbs = string_lights(p, ((260, 120), (620, 150)), n=8, sag=70, seed=seed, size=.8)
    bulbs += string_lights(p, ((1000, 150), (1140, 130)), n=3, sag=30, seed=seed + 1, size=.8)
    bulbs += string_lights(p, ((-60, 120), (260, 120)), n=5, sag=40, seed=seed + 2, size=.8)
    return bulbs

def person_high(p, who, x, yf, r, yaw, spec, L, rd, rimc, ink=9, pitch=32, legs="stand", arms=(), hero_kw=None):
    """a standing figure seen from high three-quarter (about 35 deg down): head with its crown visible, the torso
    foreshortened, short legs to the feet at (x, yf) with a contact shadow on the floor. legs: stand | walkA | walkB.
    arms: [(shoulder_dx, shoulder_dy, hand_dx, hand_dy, bend)] in head radii from the head centre."""
    hy = yf - r * 4.1
    lc = dict(hero=JOG, friend1="#3a4a6a", friend2="#5a4a3a", friend3="#4a3a5a", friend4="#3a3a40").get(who, "#4a4a50")
    p.multiply(ellipse(x + r * .25, yf + r * .1, r * 1.25, r * .45), (.45, .34, .38), alpha=.7, blur=r * .18)
    stride = dict(stand=(0, 0), walkA=(.45, -.35), walkB=(-.35, .45))[legs]
    for sg, s_ in ((-1, stride[0]), (1, stride[1])):
        top = (x + sg * r * .42, hy + r * 2.8); foot = (x + sg * r * .48 + s_ * r * .9, yf - r * .15 - abs(s_) * r * .12)
        leg = D.taper_poly([top, foot], r * .62, r * .55, taper=(0, 0))
        form(p, leg, lc, light=L, shade=mix(lc, "#000000", .55), core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .2)
        form(p, ellipse(foot[0] + r * .05, foot[1] + r * .12, r * .36, r * .2), "#2a2224", light=L, shade="#0a0808", core=.1, ink=ink * .7, R=r * .1)
        p.flat(ellipse(foot[0] + r * .05, foot[1] + r * .22, r * .34, r * .06), "#e8e0d8", alpha=.8)
    if who == "hero":
        out = hero_fig(p, x, hy, r, yaw, pitch, spec, L, rd, rimc, ink=ink, bottom=3.0, arms=[dict(sh=(x + a[0] * r, hy + a[1] * r), hand=(x + a[2] * r, hy + a[3] * r),
                       bend=a[4], hr=r * .3, hold=a[5] if len(a) > 5 else None) for a in arms], **(hero_kw or {}))
        return out
    bm = dressed(p, who, x, hy, r, yaw, pitch, spec, L, rd, rimc, ink=ink, bottom=3.0)
    col = CLOTH[who][0]
    for a in arms:
        K.arm(p, (x + a[0] * r, hy + a[1] * r), (x + a[2] * r, hy + a[3] * r), col, L, r * .3, rim=rimc, rim_dir=rd, ink=ink, bend=a[4])
        if len(a) > 5 and a[5]: a[5](p, (x + a[2] * r, hy + a[3] * r))
    return dict(bm=bm)


# ====================================================================== crow_resentment: the HOLDER, mum, dad, the cafe friends
COAT, COAT_SH = "#34436e", "#141a36"           # navy coat (the one dark shape in the cafe)
BEANIE_C, BEANIE_C_SH = "#4a4a52", "#1a1a22"    # charcoal beanie
SCARF, SCARF_SH = "#9a9ca4", "#4a4c58"          # grey scarf
SAGE, SAGE_SH = "#8fa77e", "#3a4a32"            # mum's cardigan
PLUM, PLUM_SH = "#7a3a5a", "#2e1022"            # dad's jumper
TEALF, TEALF_SH = "#3a9a94", "#14484a"          # the teal cafe friend
MUM_HAIR, DAD_HAIR = "#6a3e26", "#3a2a22"
FROST = "#e8f2ff"

def holder_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, frost=0.0):
    """the holder's head: the ball, a little dark hair at the temples, the charcoal beanie low on the brow (never over the eyes)"""
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, "#2e2420", lambda lo, la: K.hair_region(30, 20, 4, 24)(lo, la) * (np.abs(lo) > 60) * (np.abs(lo) < 120),
                 L, rim=rimc, rim_dir=rd, ink=ink * .6, vol=1.02, locks=0, seed=21)          # a short sideburn under the cuff only
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec), ink)
    cuff = K.beanie(p, hx, hy, r, yaw, pitch, BEANIE_C, L, rim=rimc, rim_dir=rd, ink=ink, cuff_lo=27, cuff_hi=45, seed=3)
    if frost > 0:                       # hoarfrost on the beanie crown and cuff: pale specks and a cold rim on the top
        g = K.sphere_grid(hx, hy, r, yaw, pitch, 1.1)
        top = K.region_mask(g, lambda lo, la: D.smoothstep(30, 60, la))
        p.add(top, FROST, alpha=.28 * frost, blur=2)
        rr = np.random.default_rng(int(hx + hy))
        for _ in range(int(70 * frost)):
            lo, la = rr.uniform(-150, 150), rr.uniform(32, 88)
            x, y, z = K.on_ball(hx, hy, r * 1.1, lo, la, yaw, pitch)
            if z > .05: p.flat(ellipse(x, y, r * .018, r * .014), "#f4f8ff", alpha=.85 * frost)
        for sg in (-1, 1):              # frost on the brows
            x, y, z = K.on_ball(hx, hy, r, sg * 26, 18, yaw, pitch)
            if z > .1: p.add(ellipse(x, y - r * .02, r * .09, r * .03), "#ffffff", alpha=.5 * frost, blur=r * .01)
    return cuff

def _coat_torso(p, hx, hy, r, L, rd, rimc, ink=13, bottom=7.0, hunch=0.0, w=1.0, yaw_off=0.0, col=COAT, shd=COAT_SH):
    """the coat body: the house bean, shoulders raised toward the ears by hunch (0..1), a little narrower when hunched"""
    k = r * w * (1 - .08 * hunch); o = r * yaw_off; up = r * .55 * hunch
    tor = spline([(hx - r * .45, hy + r * .78 - up * .6), (hx - k * 1.12 + o * .5, hy + r * 1.0 - up), (hx - k * 1.34 + o, hy + r * 1.75 - up * .5),
                  (hx - k * 1.2 + o, hy + r * bottom), (hx + k * 1.24 + o, hy + r * bottom), (hx + k * 1.38 + o, hy + r * 1.75 - up * .5),
                  (hx + k * 1.12 + o * .5, hy + r * 1.0 - up), (hx + r * .45, hy + r * .8 - up * .6)], t=.8)
    m = form(p, tor, col, light=L, shade=shd, core=.1, grad=.8, bounce="#5a5a7a", rim=rimc, rim_dir=rd, rim_px=12, ink=ink, ao=.6, ao_r=24, R=260)
    return m.full(), tor

def holder_fig(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc="#ffd8b0", ink=13, bottom=7.0, hunch=0.0, roll=0.0, frost=0.0, head=True,
               collar_up=True, scarf=True, head_yaw=None, head_pitch=None):
    """THE HOLDER chest-up: navy coat (lapels, buttons, pockets, collar up to the jaw), grey scarf, charcoal beanie.
    roll: the head tilted about the face axis (degrees, + = clockwise on screen): the human LOCK-ON. Returns anchors."""
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    bm, tor = _coat_torso(p, hx, hy, r, L, rd, rimc, ink=ink, bottom=bottom, hunch=hunch, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(COAT_SH, COAT, .45), n=10, r=(40, 110), a=.2, seed=7)
    # front opening, buttons, pockets, folds
    p.stroke([(fx + lat * r * .1, hy + r * 1.3), (fx + lat * r * .16, 1990)], 5, 5, mix(COAT_SH, "#000000", .3), alpha=.8, clip=bm, taper=(0, 0))
    for kk in range(4):
        by = hy + r * (1.9 + .85 * kk)
        form(p, ellipse(fx + lat * r * .28, by, r * .06, r * .06), "#2a2a30", light=L, shade="#0a0a10", spec=(.5, 6), ink=3, R=4, clip=bm)
    for sg in (-1, 1):
        px_ = fx + sg * r * .85
        p.stroke([(px_ - r * .34, hy + r * 3.6), (px_ + r * .34, hy + r * 3.5)], 5, 5, mix(COAT_SH, "#000000", .4), alpha=.85, clip=bm, taper=(0, 0))
        form(p, poly([(px_ - r * .36, hy + r * 3.48), (px_ + r * .36, hy + r * 3.38), (px_ + r * .36, hy + r * 3.62), (px_ - r * .36, hy + r * 3.72)]),
             mix(COAT, "#ffffff", .04), light=L, shade=COAT_SH, core=.1, ink=5, R=6, clip=bm)
    K.folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.6)], [(hx + r * .9, hy + r * 2.1), (hx + r * .5, hy + r * 2.9)],
                    [(hx - r * .8, hy + r * 4.6), (hx - r * .45, hy + r * 5.6)], [(hx + r * .6, hy + r * 4.9), (hx + r * .3, hy + r * 6.0)]],
            w=r * .22, dark="#02040e", lit="#a8b8f0", a=.45, blur=10, light2=(1, -.3))
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.6, r * 1.4), (.72, .66, .74), alpha=.5, blur=r * .5, clip=bm)
    if frost > 0:   # frost on the shoulders: a pale crust along the top of the coat
        up = r * .55 * hunch
        for sg in (-1, 1):
            sh = spline([(hx + sg * r * .55, hy + r * .85 - up * .6), (hx + sg * r * 1.15, hy + r * 1.0 - up), (hx + sg * r * 1.35, hy + r * 1.6 - up * .5),
                         (hx + sg * r * 1.15, hy + r * 1.3 - up * .6), (hx + sg * r * .6, hy + r * 1.05 - up * .6)], t=.7)
            p.flat(sh, "#dfe8f4", alpha=.75 * frost, clip=bm, blur=3)
        rr = np.random.default_rng(5)
        for _ in range(int(120 * frost)):
            x = hx + rr.uniform(-1.35, 1.35) * r; y = hy + r * rr.uniform(.9, 1.9) - up * .7
            p.flat(ellipse(x, y, 3, 2.5), "#f6faff", alpha=.8 * frost, clip=bm)
    out = dict(bm=bm, fx=fx)
    hp = Plane() if roll else p
    if head:
        holder_head(hp, hx, hy, r, yaw if head_yaw is None else head_yaw, pitch if head_pitch is None else head_pitch, spec, L, rd, ink=ink, rimc=rimc, frost=frost)
        if roll:
            M = cv2.getRotationMatrix2D((hx, hy), -roll, 1.0)
            rgb = cv2.warpAffine(hp.rgb, M, (W, H), flags=cv2.INTER_CUBIC); a = np.clip(cv2.warpAffine(hp.a, M, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
            rgb = np.clip(rgb, 0, None); rgb = np.minimum(rgb, a[..., None])
            p.rgb = rgb + p.rgb * (1 - a[..., None]); p.a = a + p.a * (1 - a)
    up = r * .55 * hunch
    if scarf:       # grey scarf wrapped at the neck, one end hanging down the front
        sc = spline([(hx - r * .78, hy + r * .78 - up * .3), (hx, hy + r * .98 - up * .2), (hx + r * .78, hy + r * .78 - up * .3),
                     (hx + r * .82, hy + r * 1.12 - up * .3), (hx, hy + r * 1.32 - up * .2), (hx - r * .82, hy + r * 1.12 - up * .3)], t=.7)
        sm = form(p, sc, SCARF, light=L, shade=SCARF_SH, core=.1, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=ink * .85, R=40).full()
        for t in (-.5, -.15, .2, .55):
            p.stroke([(hx + r * t, hy + r * .9 - up * .25), (hx + r * (t + .08), hy + r * 1.25 - up * .25)], 3, 3, SCARF_SH, alpha=.6, clip=sm)
        end = spline([(fx - lat * r * .2, hy + r * 1.15), (fx + lat * r * .2, hy + r * 1.15), (fx + lat * r * .3, hy + r * 2.0), (fx + lat * r * .26, hy + r * 2.7),
                      (fx - lat * r * .16, hy + r * 2.75), (fx - lat * r * .12, hy + r * 1.9)], t=.4)
        em = form(p, end, SCARF, light=L, shade=SCARF_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=6, ink=ink * .7, R=20).full()
        for kk in range(5):
            xx = fx - lat * r * .14 + lat * kk * r * .08
            p.stroke([(xx, hy + r * 2.72), (xx, hy + r * 2.9)], 4, 3, SCARF_SH, taper=(0, .4))
        p.stroke([(fx - lat * r * .2, hy + r * 2.4), (fx + lat * r * .25, hy + r * 2.35)], 6, 6, mix(SCARF, "#c84a3a", .5), alpha=.7, clip=em, taper=(0, 0))
    if collar_up:   # the coat collar turned up round the jaw like folded wings
        for sg in (-1, 1):
            cx0 = hx + sg * r * .62
            tt = .66 - .22 * hunch
            wing = spline([(cx0 - sg * r * .08, hy + r * 1.22 - up * .3), (cx0 + sg * r * .4, hy + r * 1.08 - up * .8), (cx0 + sg * r * .36, hy + r * tt),
                           (cx0 + sg * r * .1, hy + r * (tt + .1)), (cx0 - sg * r * .1, hy + r * .95 - up * .2)], t=.7)
            form(p, wing, mix(COAT, "#ffffff", .06), light=L, shade=COAT_SH, core=.08, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=30)
            p.stroke([(cx0 + sg * r * .08, hy + r * (tt + .14)), (cx0 + sg * r * .22, hy + r * 1.05)], 3, 2, mix(COAT_SH, "#000000", .3), alpha=.6, taper=(.2, .4))
            if frost > 0:
                p.flat(spline([(cx0 + sg * r * .1, hy + r * (tt + .1)), (cx0 + sg * r * .36, hy + r * tt),
                               (cx0 + sg * r * .34, hy + r * (tt + .08)), (cx0 + sg * r * .12, hy + r * (tt + .16))], t=.6), "#eef4ff", alpha=.8 * frost)
    else:           # the collar folded down: two soft points over the scarf
        for sg in (-1, 1):
            cl = spline([(hx + sg * r * .3, hy + r * .98 - up * .3), (hx + sg * r * .95, hy + r * 1.0 - up * .8), (hx + sg * r * .72, hy + r * 1.55 - up * .3),
                         (hx + sg * r * .45, hy + r * 1.3 - up * .3)], t=.6)
            form(p, cl, mix(COAT, "#ffffff", .07), light=L, shade=COAT_SH, core=.08, rim=rimc, rim_dir=rd, rim_px=6, ink=ink * .85, R=20)
    return out

def mum_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    bx2, by2, _ = K.on_ball(hx, hy, r * 1.1, 0, 74, yaw, pitch)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, MUM_HAIR, K.hair_region(40, 10, -46, 12), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.04, locks=7, seed=17)
    form(p, ellipse(bx2, by2 - r * .2, r * .38, r * .32), MUM_HAIR, light=L, shade="#2a140a", core=.2, rim=rimc, rim_dir=rd, rim_px=5, spec=(.2, 16), ink=ink, R=r * .3)
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec, marks=tuple(spec.get("marks", ())) + ("blush",)), ink)

def dad_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, DAD_HAIR, K.hair_region(30, 4, -40, 10), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.05, locks=4, seed=9)
    K.short_beard(p, hx, hy, r, yaw, pitch, DAD_HAIR, L, rim=rimc, rim_dir=rd, ink=ink * .8, top=-34, seed=6)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    pts = []   # round glasses over the eyes
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r, sg * 26, -2, yaw, pitch)
        if z > .15:
            p.ink(ellipse(x, y, r * .19 * max(.4, z), r * .2), max(3, r * .03), "#2a1a14"); pts.append((x, y, z))
    if len(pts) == 2:
        (x0, y0, z0), (x1, y1, z1) = sorted(pts)
        p.stroke([(x0 + r * .19 * max(.4, z0), y0 - r * .03), (x1 - r * .19 * max(.4, z1), y1 - r * .03)], max(3, r * .03), max(3, r * .03), "#2a1a14", taper=(0, 0))

def tealf_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, "#1e1614", K.hair_region(44, 16, -30, 18), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.08,
                 quiff=(10, 62), locks=6, seed=31)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)

HEADS.update(mum=mum_head, dad=dad_head, tealf=tealf_head)
CLOTH.update(mum=(SAGE, SAGE_SH), dad=(PLUM, PLUM_SH), tealf=(TEALF, TEALF_SH))

def person(p, who, hx, hy, r, yaw, pitch, spec, L, rd, rimc="#ffd8b0", ink=12, bottom=7.0, head=True):
    """mum (sage cardigan over a cream top), dad (plum jumper with a collar), tealf (teal crew jumper), friend1 coral, friend3 lilac"""
    if who in ("friend1", "friend3"):
        return dressed(p, who, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink=ink, bottom=bottom, head=head)
    col, shd = CLOTH[who]; lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    bm, tor = torso(p, hx, hy, r, col, shd, L, rd, rimc, ink=ink, bottom=bottom, rim_px=12, R=260, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=10, r=(40, 110), a=.2, seed=len(who))
    if who == "mum":
        tee = poly([(fx - r * .5, hy + r * .85), (fx + r * .5, hy + r * .85), (fx + r * .42, 1990), (fx - r * .42, 1990)])
        form(p, tee, "#efe4d0", light=L, shade="#a8988a", core=.1, ink=6, R=20, clip=bm)
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), SAGE_SH, step=int(r * .15), a=.3)
        for sg in (-1, 1):
            edge = [(fx + sg * r * .5, hy + r * .85), (fx + sg * r * .46, 1990)]
            p.stroke(edge, r * .14, r * .14, mix(SAGE, "#000000", .1), clip=bm, taper=(0, 0))
            if sg == lat:
                for kk in range(3):
                    form(p, ellipse(fx + sg * r * .47, hy + r * (1.6 + .75 * kk), r * .06, r * .06), "#e8dcc0", light=L, shade="#8a7a60", spec=(.5, 6), ink=3, R=4, clip=bm)
    elif who == "dad":
        for sg in (-1, 1):
            cp = poly([(fx, hy + r * 1.0), (fx + sg * r * .5, hy + r * .8), (fx + sg * r * .42, hy + r * 1.25)])
            form(p, cp, "#e8e0d0", light=L, shade="#9a9080", core=.1, ink=6, R=8, clip=bm)
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), PLUM_SH, step=int(r * .15), a=.25)
        p.stroke([(hx - r * 1.2, hy + r * 4.3), (hx + r * 1.2, hy + r * 4.2)], r * .2, r * .2, mix(PLUM, "#000000", .15), alpha=.7, clip=bm, taper=(0, 0))
    elif who == "tealf":
        p.stroke([(fx - r * .45, hy + r * .9), (fx, hy + r * 1.12), (fx + r * .45, hy + r * .9)], r * .12, r * .12, mix(TEALF, "#000000", .2), clip=bm, taper=(.2, .2))
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), TEALF_SH, step=int(r * .18), a=.22)
    K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
            w=r * .22, dark=mix(shd, "#000000", .5), lit=mix(col, "#ffffff", .6), a=.45, blur=10, light2=(1, -.3))
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.6, r * 1.4), (.72, .66, .74), alpha=.5, blur=r * .5, clip=bm)
    if head: HEADS[who](p, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc)
    return bm


# ############################################################################################################################
# ===================================================================== FISH MARKET (Artist C, 2026-12-10)
# ############################################################################################################################
PAL = dict(FC.PAL) if FC is not None else {}
HOOD, HOOD_SH = PAL.get("hoodie", "#c9a032"), PAL.get("hoodie_sh", "#7a5a1c")
TEE = PAL.get("tee", "#f2ece0")
HAIR_H = PAL.get("hair", "#2a2026")
NB, NB_SH = PAL.get("notebook", "#b8925e"), PAL.get("notebook_sh", "#7a5a36")
ELASTIC = PAL.get("elastic", "#1c1a22")
RUST, RUST_SH = PAL.get("tinkerer_shirt", "#b5532e"), "#5a2010"
DENIM, DENIM_SH = PAL.get("planner_denim", "#4a6a8e"), "#1e2e4a"
OBEAN = PAL.get("maker_beanie", "#e07a2a")
APRON, APRON_SH = PAL.get("maker_apron", "#c9b48a"), "#6a5a3a"
NEWC, NEWC_SH = PAL.get("newcomer_cardigan", "#2f8f86"), "#0e3e3c"
GLASSF = PAL.get("newcomer_glasses", "#3a2a24")
WS_WALL, WS_LAMP, WS_WOOD, WS_PEG, WS_BOARD, WS_DUSK = (PAL.get(k, d) for k, d in (("ws_wall", "#8a5a3a"), ("ws_lamp", "#ffc070"),
                                                     ("ws_wood", "#b07a48"), ("ws_peg", "#c49a6a"), ("ws_board", "#efe8dc"), ("ws_dusk", "#e8925a")))
WS_RIM = "#ffc888"
TEE_OL = "#5e6a4a"           # the maker's olive tee
TINK_HAIR, PLAN_HAIR, MAKE_HAIR, NEWC_HAIR = "#4a2418", "#2a1c18", "#7a4a2a", "#1e1418"
GOG_LENS = "#9ed0d0"


def _vis(z, lim=.05): return z > lim

def goggles(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, lat=50, lens=GOG_LENS, strap="#2a2a30"):
    """safety goggles pushed up on the forehead: the elastic strap round the head and two round lenses over the brow"""
    pts = []
    for lo in range(-180, 181, 8):
        x, y, z = K.on_ball(hx, hy, r * 1.1, lo, lat - 4 * math.cos(math.radians(lo)), yaw, pitch)
        pts.append((x, y, z))
    run = []
    for x, y, z in pts:                      # only the run of the strap that faces us
        if z > -.02: run.append((x, y))
        elif len(run) > 2: p.stroke(run, r * .1, r * .1, strap, taper=(0, 0)); run = []
        else: run = []
    if len(run) > 2: p.stroke(run, r * .1, r * .1, strap, taper=(0, 0))
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r * 1.14, sg * 24, lat + 2, yaw, pitch)
        if z < .12: continue
        rx, ry = r * .2 * max(.35, z), r * .17
        cup = ellipse(x, y, rx * 1.18, ry * 1.18)
        form(p, cup, "#2a2a30", light=L, shade="#0a0a0e", core=.12, rim=rimc, rim_dir=rd, rim_px=3, spec=(.4, 10), ink=ink * .7, R=rx * .4)
        gl = ellipse(x, y, rx * .88, ry * .86)
        p.grad(gl, [(0, mix(lens, "#ffffff", .35)), (1, mix(lens, "#203040", .35))], (x - rx, y - ry), (x + rx, y + ry))
        p.add(ellipse(x - rx * .35, y - ry * .3, rx * .3, ry * .18, -30), "#ffffff", alpha=.8, blur=1.5)
        p.ink(gl, ink * .45)
    a = K.on_ball(hx, hy, r * 1.14, -8, lat + 2, yaw, pitch); b = K.on_ball(hx, hy, r * 1.14, 8, lat + 2, yaw, pitch)
    if a[2] > .2 and b[2] > .2: p.stroke([a[:2], b[:2]], r * .07, r * .07, "#3a3a42", taper=(0, 0))

def marker_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink=10, side=1, col="#1e1e26", cap="#e8e2d8"):
    """a fat black marker lying behind the ear (the planner's mark)"""
    ex, ey, ez = K.on_ball(hx, hy, r, side * 96, -4, yaw, pitch)
    if ez < -.25: return
    a = K.on_ball(hx, hy, r * 1.1, side * 140, 20, yaw, pitch); b = K.on_ball(hx, hy, r * 1.1, side * 66, 6, yaw, pitch)
    (x0, y0), (x1, y1) = a[:2], b[:2]
    ln = math.hypot(x1 - x0, y1 - y0)
    if ln < r * .3:
        d = np.array([1.0, -.25]) * (1 if x1 >= x0 else -1); d /= np.linalg.norm(d); x1, y1 = x0 + d[0] * r * .6, y0 + d[1] * r * .6; ln = r * .6
    d = np.array([x1 - x0, y1 - y0]) / ln; n = np.array([-d[1], d[0]]); w = r * .12
    A, B = np.array([x0, y0]), np.array([x1, y1])
    form(p, poly([tuple(A + n * w), tuple(B + n * w), tuple(B - n * w), tuple(A - n * w)]), col, light=L, shade="#050508", core=.1, rim=rimc,
         rim_dir=rd, rim_px=3, spec=(.35, 10), ink=ink * .7, R=w)
    c0 = B - d * w * 2.6
    form(p, poly([tuple(c0 + n * w * 1.08), tuple(B + d * w * .3 + n * w * 1.0), tuple(B + d * w * .3 - n * w * 1.0), tuple(c0 - n * w * 1.08)]),
         cap, light=L, shade="#8a8478", core=.1, ink=ink * .6, R=w)
    p.stroke([tuple(c0 + n * w * .4 + d * w * .5), tuple(c0 + n * w * .4 + d * w * 2.2)], w * .3, w * .3, "#c83a2a", taper=(0, 0))   # clip stripe


# ------------------------------------------------------------------ heads of the fish_market cast (C's stand-ins in A's palette)
def hero_head_fm(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=WS_RIM, builder=False, pencil=True, goggle=True):
    sp = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2, mouth_lat=-30)
    sp.update(spec)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    curls(p, hx, hy, r, yaw, pitch, HAIR_H, "#0c070a", L, rd, rimc, ink, seed=7, front=40, side=14, back=-52, vol=1.1)
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    if builder:
        if goggle: goggles(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, lat=56, lens="#f0a850")
        if pencil: pencil_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, side=-1)

def tinkerer_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=WS_RIM, goggle=True):
    sp = dict(eyes="open", iris="#3a2a20", lid=.18, brows="calm", mouth="flat", marks=("blush",)); sp.update(spec)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, TINK_HAIR, K.hair_region(46, -10, -34, 22), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.08,
                 quiff=(-24, 60), locks=7, seed=23)
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(sp, ears=False), ink)
    if goggle: goggles(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, lat=56, lens="#f0b070")
    for sg in (-1, 1):       # small silver studs
        x, y, z = K.on_ball(hx, hy, r, sg * 92, -22, yaw, pitch)
        if z > 0: form(p, ellipse(x, y, r * .04, r * .04), "#e8e8f0", light=L, shade="#7a7a8a", spec=(.6, 6), ink=2, R=3)

def planner_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=WS_RIM):
    sp = dict(eyes="open", iris="#3a2a20", lid=.15, brows="calm", mouth="flat"); sp.update(spec)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, PLAN_HAIR, K.hair_region(36, 2, -40, 12), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.06,
                 quiff=(14, 58), locks=5, seed=41)
    K.short_beard(p, hx, hy, r, yaw, pitch, "#3a2a24", L, rim=rimc, rim_dir=rd, ink=ink * .7, top=-36, moustache=False, seed=8)
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    marker_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, side=1)

def maker_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=WS_RIM):
    sp = dict(eyes="open", iris="#3a2a20", lid=.2, brows="calm", mouth="flat", marks=("blush",)); sp.update(spec)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, MAKE_HAIR, lambda lo, la: K.hair_region(30, -14, -30, 16)(lo, la) * (np.abs(lo) > 34),
                 L, rim=rimc, rim_dir=rd, ink=ink * .7, vol=1.05, locks=0, seed=29)
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    K.beanie(p, hx, hy, r, yaw, pitch, OBEAN, L, rim=rimc, rim_dir=rd, ink=ink, cuff_lo=24, cuff_hi=44, seed=5)
    pencil_behind_ear(p, hx, hy, r, yaw, pitch, L, rd, rimc, ink, side=1)

def newcomer_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=WS_RIM):
    sp = dict(eyes="open", iris="#3a2a20", lid=.12, brows="calm", mouth="flat", marks=("blush",)); sp.update(spec)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, NEWC_HAIR, K.hair_region(42, -40, -56, 22), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.12,
                 locks=8, seed=53)
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(sp, ears=False), ink)
    pts = []           # round glasses
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r * 1.02, sg * 26, -2, yaw, pitch)
        if z > .15:
            gl = ellipse(x, y, r * .2 * max(.45, z), r * .21)
            p.add(gl, "#ffffff", alpha=.12)
            p.ink(gl, max(3, r * .035), GLASSF); pts.append((x, y, z))
            p.add(ellipse(x - r * .07, y - r * .08, r * .05, r * .03, -30), "#ffffff", alpha=.6, blur=1)
    if len(pts) == 2:
        (x0, y0, z0), (x1, y1, z1) = sorted(pts)
        p.stroke([(x0 + r * .2 * max(.45, z0), y0 - r * .03), ((x0 + x1) / 2, y0 - r * .07), (x1 - r * .2 * max(.45, z1), y1 - r * .03)],
                 max(3, r * .032), max(3, r * .032), GLASSF, taper=(0, 0))
    for sg in (-1, 1):        # the temple arms toward the ears
        x, y, z = K.on_ball(hx, hy, r * 1.02, sg * 50, 0, yaw, pitch); x2, y2, z2 = K.on_ball(hx, hy, r * 1.04, sg * 92, 2, yaw, pitch)
        if z > .1 and z2 > -.1: p.stroke([(x, y), (x2, y2)], max(3, r * .03), max(2, r * .025), GLASSF, taper=(0, .3))

FM_HEADS = dict(hero=hero_head_fm, tinkerer=tinkerer_head, planner=planner_head, maker=maker_head, newcomer=newcomer_head)
FM_CLOTH = dict(hero=(HOOD, HOOD_SH), tinkerer=(RUST, RUST_SH), planner=(DENIM, DENIM_SH), maker=(TEE_OL, "#262e1a"), newcomer=(NEWC, NEWC_SH))


# ------------------------------------------------------------------ bodies (chest-up) of the fish_market cast
def fm_body(p, who, hx, hy, r, yaw, pitch, spec, L, rd, rimc=WS_RIM, ink=12, bottom=7.0, head=True, w=1.0, hunch=0.0, lean=0.0,
            builder=False, head_kw=None, strap=True, earbuds=True, head_dx=0.0, head_dy=0.0):
    """chest-up body in its costume, then the head (head_dx/dy: the head shifted on the body, a lean). Returns dict(bm, fx, sh_l, sh_r)."""
    col, shd = FM_CLOTH[who]; lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    up = r * .4 * hunch
    if who == "hero":     # the hood bunched behind the neck
        form(p, ellipse(hx - lat * r * .25, hy + r * .74 - up * .5, r * 1.08, r * .46, -6 * lat), mix(HOOD, "#3a2a10", .18), light=L, shade=HOOD_SH,
             core=.15, rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=40)
    k = r * w; o = r * .12 * lat
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8 - up * .6), (hx - k * 1.15 + o * .5, hy + r * 1.05 - up), (hx - k * 1.32 + o, hy + r * 1.7 - up * .4),
                  (hx - k * 1.18 + o + lean, hy + r * bottom), (hx + k * 1.22 + o + lean, hy + r * bottom), (hx + k * 1.36 + o, hy + r * 1.7 - up * .4),
                  (hx + k * 1.15 + o * .5, hy + r * 1.05 - up), (hx + r * .5 + lean * .2, hy + r * .82 - up * .6)], t=.8)
    bm = form(p, tor, col, light=L, shade=shd, core=.1, grad=.8, bounce="#7a5a4a", rim=rimc, rim_dir=rd, rim_px=12, ink=ink, ao=.6, ao_r=24, R=260).full()
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=12, r=(40, 120), a=.22, seed=len(who) + 3)
    ny = hy + r * .86 - up * .5            # neckline y
    if who == "hero":
        tee = spline([(fx - r * .42, ny), (fx, ny + r * .3), (fx + r * .42, ny), (fx + r * .3, ny - r * .08), (fx - r * .3, ny - r * .08)], t=.6)
        form(p, tee, TEE, light=L, shade="#a89c90", core=.15, ink=6, R=12, clip=bm)
        p.stroke([(hx - r * .62, ny), (fx, ny + r * .2), (hx + r * .7, ny + r * .04)], r * .1, r * .1, mix(HOOD, "#2a1a00", .3), clip=bm, taper=(.2, .2))
        for sg in (-1, 1):
            p.stroke([(hx + sg * r * .45, ny + r * .06), (hx + sg * r * .9, ny + r * .6), (hx + sg * r * 1.18, ny + r * 1.1)], 4, 4, mix(HOOD_SH, "#000000", .3), alpha=.5, clip=bm, taper=(0, 0))
        for sg, x in [(-1, fx - r * .2), (1, fx + r * .2)]:          # drawstrings (cream) with metal aglets
            p.stroke([(x, ny + r * .14), (x + sg * 4, ny + r * .64), (x + sg * 8, ny + r * 1.1)], r * .05, r * .045, "#efe2c0", clip=bm, taper=(0, 0))
            form(p, ellipse(x + sg * 8, ny + r * 1.15, r * .04, r * .065), "#c8c0b0", light=L, shade="#6a6460", spec=(.5, 4), ink=3, R=4, clip=bm)
        if earbuds:               # wired earbuds hanging round the neck
            for sg in (-1, 1):
                x0 = fx + sg * r * .62
                p.stroke([(hx + sg * r * .7, ny - r * .02), (x0, ny + r * .4), (x0 - sg * r * .08, ny + r * .95)], max(3, r * .022), max(3, r * .022), "#f4f2ee", clip=bm, taper=(0, 0))
                form(p, ellipse(x0 - sg * r * .08, ny + r * 1.02, r * .06, r * .08), "#f6f4f0", light=L, shade="#9a9690", spec=(.5, 6), ink=3, R=4, clip=bm)
        pk = spline([(fx - r * .85, hy + r * 3.0), (fx + r * .85, hy + r * 2.95), (fx + r * 1.05, hy + r * 3.75), (fx - r * 1.0, hy + r * 3.8)], t=.3)
        form(p, pk, mix(HOOD, "#000000", .04), light=L, shade=HOOD_SH, core=.1, ink=7, R=30, clip=bm)
        K.folds(p, bm, [[(hx - r * .9, hy + r * 1.8), (hx - r * .5, hy + r * 2.3)], [(hx + r * .1, hy + r * 2.3), (hx + r * .45, hy + r * 2.65)],
                        [(hx - r * 1.1, hy + r * 3.9), (hx - r * .7, hy + r * 4.2)], [(hx + r * .2, hy + r * 4.4), (hx + r * .6, hy + r * 4.8)]],
                w=r * .2, dark="#2a1a04", lit="#fff0b0", a=.45, blur=10, light2=(1, -.3))
        if strap and not builder:            # the backpack strap on his left shoulder (screen right at front views)
            sx = hx - lat * r * .95
            st_ = spline([(sx - r * .2, hy + r * .92 - up), (sx + r * .15, hy + r * .88 - up), (sx + lat * r * .25 + r * .12, hy + r * 2.6), (sx + lat * r * .25 - r * .16, hy + r * 2.62)], t=.4)
            form(p, st_, "#3e3e4a", light=L, shade="#16161e", core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .7, R=10, clip=bm)
            form(p, poly([(sx + lat * r * .2 - r * .14, hy + r * 2.0), (sx + lat * r * .2 + r * .14, hy + r * 2.0), (sx + lat * r * .21 + r * .13, hy + r * 2.18),
                          (sx + lat * r * .21 - r * .13, hy + r * 2.18)]), "#9a9aa6", light=L, shade="#4a4a56", spec=(.5, 8), ink=3, R=4, clip=bm)
        if builder:               # sawdust on the hoodie, a glue smear
            rr_ = np.random.default_rng(int(hx))
            for _ in range(40):
                x, y = hx + rr_.uniform(-1.2, 1.2) * r, hy + r * rr_.uniform(2.0, 4.5)
                p.flat(ellipse(x, y, rr_.uniform(1.5, 3.5), rr_.uniform(1, 2.5)), "#f4dca8", alpha=rr_.uniform(.4, .8), clip=bm)
    elif who in ("tinkerer", "planner"):
        lite = mix(col, "#ffffff", .1)
        for sg in (-1, 1):   # the shirt collar points
            cp = poly([(fx, ny + r * .16), (fx + sg * r * .6, ny - r * .08), (fx + sg * r * .5, ny + r * .46)])
            form(p, cp, lite, light=L, shade=shd, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10, clip=bm)
        p.stroke([(fx, ny + r * .2), (fx + lat * 3, 1990)], 5, 5, mix(col, "#000000", .38), alpha=.8, clip=bm, taper=(0, 0))
        btn = "#f0e8d8" if who == "planner" else "#d8c8b0"
        for kk in range(5):
            form(p, ellipse(fx + lat * 12, ny + r * (.7 + .7 * kk), r * .05, r * .05), btn, light=L, shade="#8a7a6a", spec=(.5, 6), ink=3, R=4, clip=bm)
        for sg in (-1, 1):   # two chest pockets with flaps
            px_ = fx + sg * r * .72
            form(p, poly([(px_ - r * .3, ny + r * .95), (px_ + r * .3, ny + r * .92), (px_ + r * .28, ny + r * 1.55), (px_ - r * .28, ny + r * 1.58)]),
                 mix(col, "#000000", .05), light=L, shade=shd, ink=6, R=8, clip=bm)
            form(p, poly([(px_ - r * .33, ny + r * .9), (px_ + r * .33, ny + r * .87), (px_ + r * .3, ny + r * 1.1), (px_, ny + r * 1.18), (px_ - r * .3, ny + r * 1.12)]),
                 lite, light=L, shade=shd, ink=6, R=6, clip=bm)
        if who == "tinkerer":    # a pen in one pocket, a soldering-burn freckle pattern
            px_ = fx - lat * r * .72
            form(p, poly([(px_ + r * .05, ny + r * .55), (px_ + r * .13, ny + r * .55), (px_ + r * .13, ny + r * 1.0), (px_ + r * .05, ny + r * 1.0)]),
                 "#2a5a9a", light=L, shade="#0a1a3a", spec=(.4, 8), ink=3, R=4)
        else:                    # denim: twill and the orange top-stitch on the yoke
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            tw = (np.sin((xx + yy) * .55) * .5 + .5) * .1 * bm
            p.multiply(Mask(tw.astype(np.float32), 0, 0), (.6, .65, .8))
            p.stroke([(hx - r * 1.1, ny + r * .62), (fx, ny + r * .78), (hx + r * 1.1, ny + r * .62)], 2.5, 2.5, "#e8a050", alpha=.7, clip=bm, taper=(0, 0))
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
                w=r * .22, dark=mix(shd, "#000000", .5), lit=mix(col, "#ffffff", .6), a=.45, blur=10, light2=(1, -.3))
    elif who == "maker":
        p.stroke([(fx - r * .45, ny), (fx, ny + r * .22), (fx + r * .45, ny)], r * .1, r * .1, mix(TEE_OL, "#000000", .2), clip=bm, taper=(.2, .2))
        bib = spline([(fx - r * .62, ny + r * .55), (fx + r * .62, ny + r * .55), (fx + r * .8, hy + r * 2.6), (fx + r * 1.05, 1990),
                       (fx - r * 1.05, 1990), (fx - r * .8, hy + r * 2.6)], t=.3)
        am = form(p, bib, APRON, light=L, shade=APRON_SH, core=.1, grad=.75, rim=rimc, rim_dir=rd, rim_px=6, ink=ink * .8, R=60, clip=bm).full()
        for sg in (-1, 1):
            p.stroke([(fx + sg * r * .55, ny + r * .58), (hx + sg * r * .5, ny - r * .02)], r * .1, r * .1, mix(APRON, "#3a2a10", .3), taper=(0, 0))
        pk = poly([(fx - r * .5, hy + r * 2.4), (fx + r * .5, hy + r * 2.38), (fx + r * .48, hy + r * 3.1), (fx - r * .48, hy + r * 3.12)])
        form(p, pk, mix(APRON, "#000000", .05), light=L, shade=APRON_SH, ink=6, R=8, clip=am)
        p.stroke([(fx, hy + r * 2.4), (fx, hy + r * 3.1)], 3, 3, APRON_SH, alpha=.8, clip=am, taper=(0, 0))
        form(p, poly([(fx - r * .32, hy + r * 2.0), (fx - r * .24, hy + r * 2.0), (fx - r * .24, hy + r * 2.5), (fx - r * .32, hy + r * 2.5)]), "#f2c230",
             light=L, shade="#a87818", ink=3, R=4)                                  # a pencil in the pocket
        form(p, ellipse(fx + r * .25, hy + r * 2.42, r * .22, r * .2), "#e8c43a", light=L, shade="#8a6a10", spec=(.4, 8), ink=4, R=10)   # tape measure
        form(p, ellipse(fx + r * .25, hy + r * 2.42, r * .08, r * .07), "#2a2a2a", light=L, shade="#000000", ink=2, R=4)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cv_ = ((np.sin(xx * 1.3) * np.sin(yy * 1.3)) * .5 + .5) * .08 * am
        p.multiply(Mask(cv_.astype(np.float32), 0, 0), (.7, .62, .5))
        K.folds(p, am, [[(fx - r * .5, hy + r * 3.6), (fx - r * .3, hy + r * 4.6)], [(fx + r * .5, hy + r * 3.5), (fx + r * .3, hy + r * 4.4)]],
                w=r * .22, dark="#3a2a10", lit="#fff6d8", a=.4, blur=10, light2=(1, -.3))
    elif who == "newcomer":
        top_ = poly([(fx - r * .5, ny - r * .04), (fx + r * .5, ny - r * .04), (fx + r * .42, 1990), (fx - r * .42, 1990)])
        form(p, top_, "#f0e4d0", light=L, shade="#a8988a", core=.1, ink=6, R=20, clip=bm)
        p.stroke([(fx - r * .42, ny), (fx, ny + r * .22), (fx + r * .42, ny)], r * .07, r * .07, "#c8b8a0", clip=bm, taper=(.2, .2))
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), NEWC_SH, step=int(r * .15), a=.3)
        for sg in (-1, 1):
            edge = [(fx + sg * r * .5, ny - r * .04), (fx + sg * r * .46, 1990)]
            p.stroke(edge, r * .14, r * .14, mix(NEWC, "#000000", .1), clip=bm, taper=(0, 0))
            p.stroke(edge, 3, 3, mix(NEWC, "#000000", .5), clip=bm, taper=(0, 0))
            if sg == lat:
                for kk in range(4):
                    form(p, ellipse(fx + sg * r * .47, ny + r * (.8 + .75 * kk), r * .06, r * .06), "#e8dcc0", light=L, shade="#8a7a60", spec=(.5, 6), ink=3, R=4, clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.0), (hx - r * .6, hy + r * 2.7)], [(hx + r * .95, hy + r * 2.3), (hx + r * .6, hy + r * 3.0)]],
                w=r * .22, dark="#022020", lit="#c0fff0", a=.45, blur=10, light2=(1, -.3))
    if bottom > 5:
        K.folds(p, bm, [[(hx - r * .7, hy + r * 4.9), (hx - r * .45, hy + r * 5.9)], [(hx + r * .55, hy + r * 5.1), (hx + r * .3, hy + r * 6.2)]],
                w=r * .2, dark=mix(shd, "#000000", .5), lit=mix(col, "#ffffff", .6), a=.4, blur=10, light2=(1, -.3))
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.7, r * 1.6), (.66, .6, .66), alpha=.55, blur=r * .5, clip=bm)
    if head:
        hk = dict(head_kw or {})
        if who == "hero": hk.setdefault("builder", builder)
        FM_HEADS[who](p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc, **hk)
    sh_l = (hx - r * 1.08 + o * .5, hy + r * 1.3 - up * .8); sh_r = (hx + r * 1.12 + o * .5, hy + r * 1.3 - up * .8)
    return dict(bm=bm, fx=fx, sh_l=sh_l, sh_r=sh_r, ny=ny)

def fm_arm(p, who, sh, hand, L, rd, rimc=WS_RIM, hr=None, r=150, ink=12, bend=.18, roll=None, w=None):
    """an arm of the cast: sleeve in the costume colour, a rolled sleeve (roll = fraction where the roll sits), the ball hand"""
    col, shd = FM_CLOTH[who]
    return K.arm(p, sh, hand, col, L, hr or r * .3, rim=rimc, rim_dir=rd, ink=ink, w=w, bend=bend, roll=roll)

def hand_only(p, x, y, hr, L, rd, rimc=WS_RIM, ink=10):
    return form(p, ellipse(x, y, hr, hr * .97), K.SKIN, light=L, shade=K.SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=hr)


# ------------------------------------------------------------------ THE NOTEBOOK (C's own flat pictures until A's notebook() lands)
def _sk_surface(w, h):
    s = skia.Surface(int(w), int(h)); c = s.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0)); return s, c

def _sk_arr(s):
    a = s.makeImageSnapshot().toarray().astype(np.float32) / 255        # BGRA on this build, premultiplied
    rgb = a[..., [2, 1, 0]]; al = a[..., 3]
    return np.clip(rgb / np.clip(al, 1e-4, None)[..., None], 0, 1), al

def _pt(col, a=1.0, stroke=None, blur=0, cap=True):
    c = D.C(col); p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(c[0], c[1], c[2], a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

def _wobbly(c, pts, col, w, a=1.0, seed=0, jit=1.5):
    r_ = np.random.default_rng(seed); pa = skia.Path(); pa.moveTo(*pts[0])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx, my = (x0 + x1) / 2 + r_.uniform(-jit, jit), (y0 + y1) / 2 + r_.uniform(-jit, jit)
        pa.quadTo(mx, my, x1, y1)
    c.drawPath(pa, _pt(col, a, stroke=w))

def stain_drop(c, x, y, s, seed=1):
    """the fish-water drop: a pale grey-green bloom with a darker tide line"""
    r_ = np.random.default_rng(seed); pa = skia.Path()
    n = 18; pts = [(x + s * (1 + r_.uniform(-.18, .18)) * math.cos(t), y + s * (1 + r_.uniform(-.18, .18)) * math.sin(t)) for t in np.linspace(0, 6.283, n, endpoint=False)]
    pa.moveTo(*pts[0])
    for i in range(n): a_, b_ = pts[i], pts[(i + 1) % n]; pa.quadTo(a_[0], a_[1], (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
    pa.close()
    c.drawPath(pa, _pt("#8a8c70", .38, blur=s * .05)); c.drawPath(pa, _pt("#5e604a", .55, stroke=s * .07, blur=s * .02))
    c.drawCircle(x + s * .5, y + s * .9, s * .18, _pt("#8a8c70", .35))

def stain_spritz(c, x, y, s, seed=2):
    r_ = np.random.default_rng(seed)
    c.drawCircle(x, y, s, _pt("#e890b0", .32, blur=s * .35))
    for _ in range(26):
        a_, d_ = r_.uniform(0, 6.28), r_.uniform(.2, 1.1) * s
        c.drawCircle(x + d_ * math.cos(a_), y + d_ * math.sin(a_), r_.uniform(2, 6) * s / 90, _pt("#d86a98", .5))

def stain_ring(c, x, y, s):
    c.drawCircle(x, y, s, _pt("#6a3a1e", .55, stroke=s * .09, blur=s * .015))
    c.drawCircle(x, y, s * .97, _pt("#8a5a30", .18, stroke=s * .2, blur=s * .05))
    p = _pt("#6a3a1e", .35, stroke=s * .06); c.drawArc(skia.Rect.MakeXYWH(x - s * 1.05 + s * .3, y - s * 1.05 + s * .2, s * 2.1, s * 2.1), 200, 120, False, p)

def nb_cover_img(state="ring", w=640, h=860, title=True, blotter=None):
    """the kraft A5 cover, flat (straight RGB, alpha): marker title MY 5-YEAR PLAN, the black elastic, the marks of every room so far"""
    order = ("clean", "drop", "spritz", "ring", "sketched", "full")
    lv = order.index(state) if state in order else 3
    s, c = _sk_surface(w, h)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0, 0, w, h), w * .035, w * .035)
    c.drawRRect(rr, _pt(NB))
    r_ = np.random.default_rng(4)
    c.save(); c.clipRRect(rr, True)
    for _ in range(70):     # kraft fibres and mottle
        x, y = r_.uniform(0, w), r_.uniform(0, h)
        c.drawCircle(x, y, r_.uniform(w * .03, w * .12), _pt("#9a7448" if r_.random() < .5 else "#cca878", .1, blur=w * .03))
    for _ in range(260):
        x, y, a_ = r_.uniform(0, w), r_.uniform(0, h), r_.uniform(0, 3.14)
        c.drawLine(x, y, x + math.cos(a_) * 7, y + math.sin(a_) * 7, _pt("#7a5a36", .25, stroke=1.2))
    c.drawRRect(rr, _pt("#5a3e20", .5, stroke=w * .02, blur=w * .01))        # darker worn edges
    if lv >= 1: stain_drop(c, w * .5, h * .58, w * .13, seed=3)
    if lv >= 2: stain_spritz(c, w * .28, h * .82, w * .16)
    if lv >= 3: stain_ring(c, w * .7, h * .8, w * .16)
    if title:
        f = K.font(w * .13, "ARLRDBD.TTF")
        for k, (txt, yy) in enumerate((("MY 5-YEAR", h * .24), ("PLAN", h * .24 + w * .17))):
            tw = f.measureText(txt); c.save(); c.rotate(-2.5, w * .45, yy)
            c.drawString(txt, w * .45 - tw / 2 + 3, yy + 3, f, _pt("#3a2410", .25))
            c.drawString(txt, w * .45 - tw / 2, yy, f, _pt("#1c1612"))
            c.restore()
        c.drawLine(w * .16, h * .24 + w * .23, w * .72, h * .24 + w * .215, _pt("#1c1612", .9, stroke=w * .012))     # the underline
    c.restore()
    ex = w * .86                                                       # the black elastic
    c.drawRect(skia.Rect.MakeXYWH(ex - w * .03, -2, w * .06, h + 4), _pt(ELASTIC))
    c.drawRect(skia.Rect.MakeXYWH(ex - w * .03, -2, w * .015, h + 4), _pt("#4a4652", .8))
    if lv >= 2 and blotter is not False:          # the paper blotter strip tucked under the elastic
        bx = ex - w * .02
        pa = skia.Path(); pa.addRect(skia.Rect.MakeXYWH(bx - w * .04, h * .08, w * .08, h * .5)); m = skia.Matrix(); m.setRotate(8, bx, h * .3); pa.transform(m)
        c.drawPath(pa, _pt("#f8f2ea")); c.drawPath(pa, _pt("#b8aca0", .9, stroke=2)); c.drawCircle(bx, h * .14, w * .03, _pt("#e890b0", .4, blur=4))
        c.drawRect(skia.Rect.MakeXYWH(ex - w * .03, h * .22, w * .06, h * .1), _pt(ELASTIC))
    return _sk_arr(s)

def page_lines(c, x0, y0, x1, y1, step=26, col="#9ab0c8", a=.45):
    y = y0 + step
    while y < y1: c.drawLine(x0, y, x1, y, _pt(col, a, stroke=1.6)); y += step

def scribble_lines(c, x0, y0, x1, n, step, col, w=3, seed=0, a=.9, frac=1.0):
    """a 'written' page: wavy lines of handwriting (never readable letters)"""
    r_ = np.random.default_rng(seed); tot = 0
    for i in range(n):
        ln = r_.uniform(.55, 1.0) * (x1 - x0); y = y0 + i * step
        pts = [(x0 + t * ln, y + 3 * math.sin(t * 40 + i)) for t in np.linspace(0, 1, 12)]
        tot += 1
        if (i + 1) / n > frac + 1e-6:
            k = max(0, int(12 * ((frac * n) - i)))
            if k < 2: break
            pts = pts[:k]
        _wobbly(c, pts, col, w, a, seed=i + seed)

def diagram(c, x0, y0, s, col="#2a5ab0", w=5, frac=1.0, seed=0):
    """the planner's boxes and arrows (lines only); frac: how much is drawn yet (write-on)"""
    items = [("box", (x0, y0, s * .9, s * .5)), ("arrow", (x0 + s * .9, y0 + s * .25, x0 + s * 1.4, y0 + s * .25)),
             ("box", (x0 + s * 1.4, y0, s * .9, s * .5)), ("arrow", (x0 + s * 1.85, y0 + s * .5, x0 + s * 1.85, y0 + s * .95)),
             ("box", (x0 + s * 1.4, y0 + s * .95, s * .9, s * .5)), ("arrow", (x0 + s * 1.4, y0 + s * 1.2, x0 + s * .9, y0 + s * 1.2)),
             ("circ", (x0 + s * .45, y0 + s * 1.2, s * .28)), ("arrow", (x0 + s * .45, y0 + s * .92, x0 + s * .45, y0 + s * .55))]
    n = len(items); r_ = np.random.default_rng(seed)
    for i, (kind, a_) in enumerate(items):
        part = min(1.0, max(0.0, frac * n - i))
        if part <= 0: break
        if kind == "box":
            x, y, ww, hh = a_; pts = [(x, y), (x + ww, y + 2), (x + ww - 2, y + hh), (x + 2, y + hh - 1), (x, y + 1)]
            k = max(2, int(round(1 + 4 * part))); _wobbly(c, pts[:k], col, w, seed=i + seed)
            if part >= 1:
                for j in range(2): _wobbly(c, [(x + ww * .15, y + hh * (.35 + .3 * j)), (x + ww * (.8 - .2 * j), y + hh * (.35 + .3 * j))], col, w * .5, .7, seed=i * 7 + j)
        elif kind == "arrow":
            xa, ya, xb, yb = a_; xe, ye = xa + (xb - xa) * part, ya + (yb - ya) * part
            _wobbly(c, [(xa, ya), (xe, ye)], col, w, seed=i)
            if part >= 1:
                d = np.array([xb - xa, yb - ya]); d = d / (np.linalg.norm(d) + 1e-9); nn = np.array([-d[1], d[0]])
                for sg in (-1, 1):
                    q = np.array([xb, yb]) - d * s * .1 + nn * sg * s * .07
                    c.drawLine(xb, yb, float(q[0]), float(q[1]), _pt(col, 1, stroke=w))
        else:
            x, y, rad = a_; c.drawArc(skia.Rect.MakeXYWH(x - rad, y - rad, rad * 2, rad * 2), -90, 360 * part, False, _pt(col, 1, stroke=w))

def robot_sketch(c, x, y, s, col="#b0402a", w=3.5):
    """the tinkerer's pencil sketch of the little robot (wheels, box, two eyes)"""
    _wobbly(c, [(x, y), (x + s, y), (x + s, y + s * .7), (x, y + s * .7), (x, y)], col, w, seed=5)
    for k in (.25, .75): c.drawCircle(x + s * k, y + s * .82, s * .14, _pt(col, 1, stroke=w))
    for k in (.32, .68): c.drawCircle(x + s * k, y + s * .3, s * .07, _pt(col, 1, stroke=w))
    _wobbly(c, [(x + s * .5, y), (x + s * .55, y - s * .3)], col, w, seed=6); c.drawCircle(x + s * .55, y - s * .34, s * .05, _pt(col, 1))

def spread_img(kind="all", w=900, h=620, k=1.0, seed=0):
    """an open spread, flat: two cream pages, ruled, the gutter shadow; kind = the room it shows:
    fish | perfume | ring | diagram | hands3 | newest (k = how far the three hands have written) | sketching (k = the diagram write-on)"""
    s, c = _sk_surface(w, h); hw = w / 2
    for sg in (0, 1):
        x0 = sg * hw
        rr = skia.Rect.MakeXYWH(x0 + (6 if sg == 0 else 0), 4, hw - 6, h - 8)
        c.drawRect(rr, _pt("#f4ead6"))
        page_lines(c, x0 + 24, 40, x0 + hw - 24, h - 30, step=30)
        c.drawLine(x0 + (60 if sg == 0 else 40), 20, x0 + (60 if sg == 0 else 40), h - 20, _pt("#e0908a", .35, stroke=1.6))
    r_ = np.random.default_rng(seed)
    for _ in range(40): c.drawCircle(r_.uniform(0, w), r_.uniform(0, h), r_.uniform(20, 70), _pt("#d8c8a8", .1, blur=20))
    L0, R0 = 70, hw + 50
    if kind == "fish":
        scribble_lines(c, L0, 70, hw - 40, 6, 30, "#3a3a46", seed=1)
        stain_drop(c, hw * .5, h * .62, 95, seed=9)
        stain_drop(c, hw + hw * .55, h * .35, 55, seed=10)
        scribble_lines(c, R0, h * .6, w - 50, 5, 30, "#3a3a46", seed=2)
    elif kind == "perfume":
        scribble_lines(c, L0, 70, hw - 40, 9, 30, "#3a3a46", seed=3)
        stain_spritz(c, hw + hw * .45, h * .45, 130)
        pa = skia.Path(); pa.addRect(skia.Rect.MakeXYWH(hw - 30, h * .12, 60, h * .7)); m = skia.Matrix(); m.setRotate(-14, hw, h * .45); pa.transform(m)
        c.drawPath(pa, _pt("#2a1a10", .25, blur=10)); c.drawPath(pa, _pt("#fbf6ee")); c.drawPath(pa, _pt("#b8aca0", 1, stroke=2))
        c.drawCircle(hw - 10, h * .2, 22, _pt("#e890b0", .45, blur=6))
    elif kind == "ring":
        scribble_lines(c, L0, 70, hw - 40, 4, 30, "#3a3a46", seed=4)
        stain_ring(c, hw * .55, h * .62, 95)
        stain_ring(c, hw + hw * .4, h * .3, 70)
        scribble_lines(c, R0, h * .55, w - 50, 4, 30, "#3a3a46", seed=5)
    elif kind in ("diagram", "sketching"):
        stain_drop(c, hw * .45, h * .3, 70, seed=12); stain_spritz(c, hw * .5, h * .7, 90)
        diagram(c, R0 - 10, 90, 150, frac=(k if kind == "sketching" else 1.0))
    elif kind == "hands3":
        diagram(c, L0 - 10, 80, 120, frac=1.0)
        robot_sketch(c, R0 + 20, 120, 150)
        scribble_lines(c, R0, h * .62, w - 60, 4, 30, "#4a4a4a", w=2.5, seed=8)
        _wobbly(c, [(L0, h * .72), (L0 + 90, h * .62), (L0 + 180, h * .8), (L0 + 280, h * .66)], "#4a4a4a", 3, seed=9)
    elif kind == "newest":
        scribble_lines(c, L0, 70, hw - 40, 7, 30, "#2a5ab0", w=3.5, seed=11)
        robot_sketch(c, L0 + 40, h * .55, 120)
        scribble_lines(c, R0, 70, w - 60, 8, 30, "#4a4a4a", w=3, seed=13, frac=min(1, k))       # his pencil
        diagram(c, R0, h * .52, 100, col="#2a5ab0", w=4, frac=min(1, k * 1.2))                 # the planner's
        if k > .2: _wobbly(c, [(R0 + 240, h * .78), (R0 + 240 + 120 * min(1, k), h * .78 - 40 * min(1, k))], "#b0402a", 3.5, seed=14)   # hers
    # the gutter
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([(hw - 60, 0), (hw + 60, 0)],
                [skia.ColorSetARGB(0, 64, 38, 20), skia.ColorSetARGB(115, 64, 38, 20), skia.ColorSetARGB(0, 64, 38, 20)], [0.0, 0.5, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(hw - 60, 0, 120, h), g)
    return _sk_arr(s)

def place_img(p, img, quad, shade=None, edge_ink=0, ink_col=INK, alpha=1.0):
    """warp a flat (rgb, a) picture into a screen quad (TL, TR, BR, BL) on plane p"""
    rgb, a = img; h, w = a.shape
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    rw = cv2.warpPerspective(rgb, M, (W, H), flags=cv2.INTER_LINEAR); aw = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR) * alpha
    if shade is not None: rw = rw * shade[..., None] if isinstance(shade, np.ndarray) else rw * np.array(D.C(shade), np.float32)
    p.rgb = rw * aw[..., None] + p.rgb * (1 - aw[..., None]); p.a = aw + p.a * (1 - aw)
    if edge_ink: p.ink(poly([tuple(map(float, q)) for q in quad]), edge_ink, ink_col)
    return aw

def notebook_block(p, quad, thick, L, rd, rimc=WS_RIM, ink=9, img=None, down=(0, 1)):
    """the notebook as an object: the page block (cream edge with page lines) under the cover quad, offset by thick along `down`, then the cover"""
    q = np.float32(quad); dx, dy = down[0] * thick, down[1] * thick
    q2 = q + np.float32([dx, dy])
    hull_ = K.hull(list(map(tuple, q)) + list(map(tuple, q2)))
    form(p, hull_, "#efe4cc", light=L, shade="#a89878", core=.1, ink=ink, R=6)
    for t in np.linspace(.2, .8, 4):
        p.stroke([tuple(q2[2] * (1 - t) + q[2] * t), tuple(q2[3] * (1 - t) + q[3] * t)], 1.5, 1.5, "#b8a888", alpha=.7, taper=(0, 0))
    am = place_img(p, img if img is not None else nb_cover_img(), quad)
    p.ink(poly([tuple(map(float, v)) for v in q]), ink * .8)
    return am


# ------------------------------------------------------------------ workshop props
def glue_gun(p, x, y, s, ang, L, rd, rimc=WS_RIM, ink=9, glow=False):
    """a hot-glue gun: the grip (held in the ball hand at x,y), the fat barrel forward along ang (deg), a nozzle, a glue stick at the back"""
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]])
    P = lambda u, v: tuple(np.array([x, y]) + d * u * s + n * v * s)
    barrel = spline([P(-.15, -.55), P(.85, -.5), P(.95, -.3), P(.85, -.12), P(-.15, -.1), P(-.25, -.33)], t=.6)
    grip = spline([P(-.05, -.15), P(.25, -.15), P(.22, .55), P(.02, .6), P(-.08, .2)], t=.5)
    form(p, grip, "#2f8a5a", light=L, shade="#0e3a24", core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=s * .1)
    form(p, barrel, "#36a06a", light=L, shade="#0e3a24", core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.25, 10), ink=ink, R=s * .15)
    form(p, spline([P(.85, -.42), P(1.25, -.36), P(1.25, -.27), P(.85, -.2)], t=.4), "#c8c0b4", light=L, shade="#5a544c", spec=(.5, 8), ink=ink * .8, R=s * .05)
    form(p, spline([P(-.25, -.42), P(-.62, -.42), P(-.62, -.26), P(-.25, -.26)], t=.3), "#f0eade", light=L, shade="#a8a090", ink=ink * .7, R=s * .05)
    p.stroke([P(.35, -.48), P(.7, -.46)], s * .03, s * .03, "#1e5a3a", alpha=.7, taper=(0, 0))
    tip = P(1.27, -.31)
    if glow: p.add(ellipse(tip[0], tip[1], s * .08, s * .08), "#ffe0a0", alpha=.8, blur=4)
    return tip

def soldering_iron(p, x, y, s, ang, L, rd, rimc=WS_RIM, ink=9, hot=True):
    """the pen iron: blue grip at (x,y), the steel shaft and the thin tip along ang; returns the tip point"""
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]])
    P = lambda u, v: tuple(np.array([x, y]) + d * u * s + n * v * s)
    form(p, poly([P(-.6, -.09), P(.25, -.1), P(.25, .1), P(-.6, .09)]), "#2a5ab0", light=L, shade="#0a1a4a", core=.1, rim=rimc, rim_dir=rd, rim_px=3, spec=(.3, 10), ink=ink, R=s * .06)
    for u in (-.45, -.3, -.15, 0, .15): p.stroke([P(u, -.1), P(u, .1)], 2, 2, "#0a1a4a", alpha=.6, taper=(0, 0))
    form(p, poly([P(.25, -.06), P(.7, -.045), P(.7, .045), P(.25, .06)]), "#c8ccd4", light=L, shade="#5a5e68", spec=(.6, 12), ink=ink * .8, R=s * .03)
    form(p, poly([P(.7, -.03), P(.95, -.008), P(.95, .008), P(.7, .03)]), "#8a6a50", light=L, shade="#3a2a20", ink=ink * .6, R=s * .02)
    p.stroke([P(-.6, 0), P(-1.2, .15), P(-1.6, .1)], s * .04, s * .04, "#1e1e24", taper=(0, 0))
    tip = P(.96, 0)
    if hot: p.add(ellipse(tip[0], tip[1], s * .05, s * .05), "#ffd080", alpha=.95, blur=3)
    return tip

def robot(p, x, y, s, L, rd, rimc=WS_RIM, ink=9, eyes_on=True, yaw=-.3):
    """the small wheeled robot on the bench: a box body (lid open, wires), two round eye-lights, an antenna, four wheels"""
    w, h = s, s * .62; ox = s * .25 * yaw
    side = poly([(x + w / 2, y - h), (x + w / 2 + ox * 2 + s * .18, y - h - s * .12), (x + w / 2 + ox * 2 + s * .18, y - s * .12), (x + w / 2, y)])
    form(p, side, "#8a9aa8", light=L, shade="#3a4450", core=.1, ink=ink, R=10)
    top = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + s * .18, y - h - s * .12), (x - w / 2 + s * .18, y - h - s * .12)])
    form(p, top, "#c8d4dc", light=L, shade="#6a7480", core=.1, ink=ink, R=10)
    front = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)])
    form(p, front, "#a8b8c4", light=L, shade="#4a5460", core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.2, 10), ink=ink, R=14)
    for k in (-.22, .22):
        ex = x + k * w; ey = y - h * .6
        form(p, ellipse(ex, ey, s * .11, s * .11), "#2a2a32", light=L, shade="#0a0a10", ink=ink * .7, R=6)
        if eyes_on:
            p.flat(ellipse(ex, ey, s * .07, s * .07), "#7ae8ff"); p.add(ellipse(ex, ey, s * .14, s * .14), "#7ae8ff", alpha=.5, blur=6)
    p.stroke([(x - w * .2, y - h * .25), (x + w * .2, y - h * .25)], 3, 3, "#2a2a32", taper=(0, 0))
    p.stroke([(x + s * .05, y - h - s * .06), (x + s * .08, y - h - s * .42)], 3, 3, "#3a3a44", taper=(0, 0))
    form(p, ellipse(x + s * .08, y - h - s * .45, s * .05, s * .05), "#e84a3a", light=L, shade="#6a1a10", spec=(.5, 6), ink=3, R=3)
    for k in (-.35, .35):
        form(p, ellipse(x + k * w, y + s * .05, s * .14, s * .14), "#2a2a30", light=L, shade="#0a0a0e", spec=(.2, 8), ink=ink * .8, R=8)
        form(p, ellipse(x + k * w, y + s * .05, s * .05, s * .05), "#c8ccd4", light=L, shade="#5a5e68", ink=2, R=3)
    for k, col in enumerate(("#e84a3a", "#f0c040", "#4a8ae8")):     # wires out of the open lid
        p.stroke([(x - w * .3 + k * 12, y - h - s * .05), (x - w * .4 + k * 14, y - h - s * .3), (x - w * .55 + k * 10, y - h - s * .22)], 3, 3, col, taper=(0, 0))

def cardboard(p, x, y, s, L, rd, rimc=WS_RIM, ink=9, seed=0):
    """the maker's cardboard prototype: a box with a cut window, a flap, tape, pencil marks"""
    w, h = s, s * .8
    front = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)])
    form(p, front, "#c89a5e", light=L, shade="#6a4a26", core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=12)
    side = poly([(x + w / 2, y - h), (x + w / 2 + s * .25, y - h - s * .16), (x + w / 2 + s * .25, y - s * .16), (x + w / 2, y)])
    form(p, side, "#a87a44", light=L, shade="#4a3218", core=.1, ink=ink, R=10)
    top = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + s * .25, y - h - s * .16), (x - w / 2 + s * .25, y - h - s * .16)])
    form(p, top, "#d8ac70", light=L, shade="#7a5a30", core=.1, ink=ink, R=10)
    form(p, poly([(x - w / 2, y - h), (x - w / 2 + s * .25, y - h - s * .16), (x - w * .3, y - h - s * .55), (x - w * .55, y - h - s * .38)]),
         "#d0a468", light=L, shade="#6a4a26", core=.1, ink=ink, R=8)       # a flap standing up
    win = poly([(x - w * .3, y - h * .75), (x + w * .1, y - h * .75), (x + w * .1, y - h * .35), (x - w * .3, y - h * .35)])
    p.flat(win, "#3a2414"); p.ink(win, ink * .6)
    p.flat(poly([(x - w * .5, y - h * .95), (x + w * .5, y - h * .95), (x + w * .5, y - h * .85), (x - w * .5, y - h * .85)]), "#e8dcc0", alpha=.7)   # tape
    for k in range(3): p.stroke([(x + w * .2, y - h * (.7 - k * .15)), (x + w * .42, y - h * (.7 - k * .15))], 2, 2, "#4a3a2a", alpha=.7, taper=(0, 0))
    for t in (.2, .45, .7): p.stroke([(x - w / 2 + w * t, y - h), (x - w / 2 + w * t, y)], 2, 2, "#8a6a3a", alpha=.35, taper=(0, 0))   # flutes

def pencil(p, x0, y0, x1, y1, w, L, rd, rimc=WS_RIM, ink=7, col="#f2c230"):
    d = np.array([x1 - x0, y1 - y0], float); ln = np.linalg.norm(d); d /= ln; n = np.array([-d[1], d[0]])
    A, B = np.array([x0, y0]), np.array([x1, y1]); be = B - d * w * 2.4
    form(p, poly([tuple(A + n * w), tuple(be + n * w), tuple(be - n * w), tuple(A - n * w)]), col, light=L, shade="#a87818", core=.1, rim=rimc, rim_dir=rd, rim_px=3, ink=ink, R=w)
    form(p, poly([tuple(be + n * w), tuple(B), tuple(be - n * w)]), "#f0d2a8", light=L, shade="#b08860", ink=ink * .8, R=w * .5)
    p.flat(poly([tuple(B - d * w * .8 + n * w * .3), tuple(B), tuple(B - d * w * .8 - n * w * .3)]), "#2a2226")
    e1 = A - d * w * 1.6
    form(p, poly([tuple(A + n * w), tuple(e1 + n * w), tuple(e1 - n * w), tuple(A - n * w)]), "#e87a8a", light=L, shade="#9a3a4a", ink=ink * .8, R=w * .5)
    p.stroke([tuple(A + n * w * 1.05), tuple(A - n * w * 1.05)], w * .55, w * .55, "#c0b8b0", taper=(0, 0))

def mug(p, x, y, s, L, rd, rimc=WS_RIM, ink=8, col="#e8dcc8"):
    body = poly([(x - s * .45, y - s), (x + s * .45, y - s), (x + s * .42, y), (x - s * .42, y)])
    form(p, body, col, light=L, shade=mix(col, "#3a2a2a", .5), core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=s * .2)
    p.ink(spline([(x + s * .42, y - s * .8), (x + s * .75, y - s * .7), (x + s * .72, y - s * .3), (x + s * .42, y - s * .25)], closed=False, t=.8), ink * 1.4)
    p.flat(ellipse(x, y - s, s * .45, s * .1), "#5a3420"); p.ink(ellipse(x, y - s, s * .45, s * .1), ink * .7)

def wood_planks(p, shape, vp, x_lo, x_hi, y_near, n=9, col=WS_WOOD, seed=0, L=(-.3, -.6, .7), grain=True):
    """a wooden top in perspective: planks run toward the vanishing point vp; grain strokes, knots, seams, scuffs"""
    m = rast(shape).full()
    p.flat(shape, col)
    r_ = np.random.default_rng(seed)
    xs = np.linspace(x_lo, x_hi, n + 1)
    for i in range(n):            # alternate plank tones
        a0, a1 = xs[i], xs[i + 1]
        pl_ = poly([(a0, y_near), (a1, y_near), (vp[0] + (a1 - vp[0]) * .02, vp[1]), (vp[0] + (a0 - vp[0]) * .02, vp[1])])
        p.flat(pl_, mix(col, ["#8a5a30", "#c89060", "#a06a3a", "#b88050"][i % 4], .35), clip=m)
        if grain:
            for _ in range(16):
                u = r_.uniform(0, 1); x_ = a0 + (a1 - a0) * u
                t0, t1 = r_.uniform(0, .6), r_.uniform(.65, 1.0)
                P0 = (x_ + (vp[0] - x_) * t0, y_near + (vp[1] - y_near) * t0); P1 = (x_ + (vp[0] - x_) * t1, y_near + (vp[1] - y_near) * t1)
                p.stroke([P0, P1], r_.uniform(1.5, 4), 1, mix(col, "#3a2010", .55), alpha=r_.uniform(.2, .45), clip=m, taper=(.3, .3))
        p.stroke([(a0, y_near), (vp[0] + (a0 - vp[0]) * .02, vp[1])], 4, 1, "#3a2010", alpha=.75, clip=m, taper=(0, 0))
    for _ in range(int(n * .7)):    # knots
        t = r_.uniform(.05, .6); x_ = r_.uniform(x_lo, x_hi); X = x_ + (vp[0] - x_) * t; Y = y_near + (vp[1] - y_near) * t
        rx = 26 * (1 - t); p.flat(ellipse(X, Y, rx, rx * .45), "#6a4022", alpha=.6, clip=m); p.ink(ellipse(X, Y, rx * 1.4, rx * .65), 2, "#5a3018", alpha=.4)
    K.mottle(p, m, (int(x_lo), int(vp[1]), int(x_hi), int(y_near)), "#7a5030", n=18, r=(60, 180), a=.18, seed=seed + 1)
    return m


# ------------------------------------------------------------------ the workshop, painted per camera in PAL['ws_*'] (until A's layout lands)
def ws_wall(p, box=(-60, -60, 1140, 1980), seed=0, board_w=130, col=WS_WALL, dusk=0.0):
    """the back wall: wide vertical boards (alternate tones), seams, nail heads, mottle, a darker skirting toward the floor"""
    x0, y0, x1, y1 = box
    sh = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); m = rast(sh).full()
    p.flat(sh, col)
    r_ = np.random.default_rng(seed); x = x0
    while x < x1:
        w = board_w * r_.uniform(.8, 1.2)
        p.flat(poly([(x, y0), (x + w, y0), (x + w, y1), (x, y1)]), mix(col, ["#6a4028", "#9a6a46", "#7a4c30", "#a8764e"][int(r_.integers(4))], .35), clip=m)
        p.stroke([(x, y0), (x, y1)], 5, 5, "#3a2014", alpha=.7, clip=m, taper=(0, 0))
        p.stroke([(x + 4, y0), (x + 4, y1)], 2, 2, "#c8946a", alpha=.35, clip=m, taper=(0, 0))
        for yy in np.arange(y0 + 80, y1, 420):
            p.flat(ellipse(x + w * .5, yy + r_.uniform(-20, 20), 3.5, 3.5), "#2a1a12", alpha=.7, clip=m)
        for _ in range(5):
            gx = x + r_.uniform(.15, .85) * w; ya = r_.uniform(y0, y1); yb = ya + r_.uniform(80, 400)
            p.stroke([(gx, ya), (gx + r_.uniform(-6, 6), (ya + yb) / 2), (gx, yb)], r_.uniform(1.5, 3), 1, "#3a2014", alpha=.25, clip=m, taper=(.3, .3))
        x += w
    K.mottle(p, m, (x0, y0, x1, y1), "#4a2a1a", n=26, r=(80, 260), a=.2, seed=seed + 7)
    if dusk: p.multiply(sh, (.78, .66, .7), alpha=dusk)
    return m

PEG_TOOLS = ("hammer", "wrench", "pliers", "screwdriver", "saw", "tape", "scissors", "square", "wrench", "screwdriver", "brush", "tape")
def peg_tool(p, kind, x, y, s, L, rd, rimc=WS_RIM, ink=6, seed=0):
    r_ = np.random.default_rng(seed); steel, sd = "#b8bcc4", "#4a4e58"
    hcol = ["#c83a2a", "#2a6ac8", "#e8a020", "#2a8a5a"][int(r_.integers(4))]
    sh = []
    if kind == "hammer":
        sh += [(poly([(x - s * .05, y), (x + s * .05, y), (x + s * .05, y + s * .9), (x - s * .05, y + s * .9)]), "#a8743e", "#5a3a1a"),
               (poly([(x - s * .25, y - s * .02), (x + s * .25, y - s * .02), (x + s * .25, y + s * .12), (x - s * .25, y + s * .12)]), "#5a5e68", "#24262c")]
    elif kind == "wrench":
        sh += [(poly([(x - s * .04, y + s * .1), (x + s * .04, y + s * .1), (x + s * .05, y + s * .9), (x - s * .05, y + s * .9)]), steel, sd),
               (ellipse(x, y + s * .08, s * .12, s * .1), steel, sd)]
    elif kind == "pliers":
        sh += [(poly([(x - s * .03, y), (x + s * .03, y), (x - s * .1, y + s * .85), (x - s * .16, y + s * .85)]), hcol, mix(hcol, "#000000", .5)),
               (poly([(x - s * .03, y), (x + s * .03, y), (x + s * .16, y + s * .85), (x + s * .1, y + s * .85)]), hcol, mix(hcol, "#000000", .5)),
               (ellipse(x, y + s * .05, s * .06, s * .1), steel, sd)]
    elif kind == "screwdriver":
        sh += [(poly([(x - s * .015, y + s * .35), (x + s * .015, y + s * .35), (x + s * .015, y + s * .85), (x - s * .015, y + s * .85)]), steel, sd),
               (spline([(x - s * .06, y), (x + s * .06, y), (x + s * .07, y + s * .36), (x - s * .07, y + s * .36)], t=.4), hcol, mix(hcol, "#000000", .5))]
    elif kind == "saw":
        sh += [(poly([(x - s * .12, y), (x + s * .2, y + s * .05), (x + s * .12, y + s * .95), (x - s * .12, y + s * .95)]), steel, sd),
               (spline([(x - s * .14, y - s * .15), (x + s * .1, y - s * .15), (x + s * .12, y + s * .15), (x - s * .14, y + s * .15)], t=.5), "#a8743e", "#5a3a1a")]
    elif kind == "tape":
        sh += [(ellipse(x, y + s * .2, s * .2, s * .2), hcol, mix(hcol, "#000000", .5)), (ellipse(x, y + s * .2, s * .08, s * .08), "#3a2a20", "#1a1008")]
    elif kind == "scissors":
        sh += [(ellipse(x - s * .08, y + s * .1, s * .08, s * .1), hcol, mix(hcol, "#000000", .5)), (ellipse(x + s * .08, y + s * .1, s * .08, s * .1), hcol, mix(hcol, "#000000", .5)),
               (poly([(x - s * .03, y + s * .2), (x + s * .03, y + s * .2), (x + s * .01, y + s * .75), (x - s * .01, y + s * .75)]), steel, sd)]
    elif kind == "square":
        sh += [(poly([(x - s * .2, y), (x - s * .12, y), (x - s * .12, y + s * .8), (x - s * .2, y + s * .8)]), "#5a3a1a", "#2a1a08"),
               (poly([(x - s * .12, y + s * .72), (x + s * .3, y + s * .72), (x + s * .3, y + s * .8), (x - s * .12, y + s * .8)]), steel, sd)]
    else:   # brush
        sh += [(poly([(x - s * .03, y), (x + s * .03, y), (x + s * .03, y + s * .5), (x - s * .03, y + s * .5)]), "#a8743e", "#5a3a1a"),
               (poly([(x - s * .1, y + s * .5), (x + s * .1, y + s * .5), (x + s * .12, y + s * .85), (x - s * .12, y + s * .85)]), "#e8d8b0", "#8a7a50")]
    for shp, c_, s_ in sh:      # a soft shadow on the board, then the tool
        p.multiply(shp, (.55, .42, .36), alpha=.6, blur=6)
    for shp, c_, s_ in sh:
        form(p, shp, c_, light=L, shade=s_, core=.1, rim=rimc, rim_dir=rd, rim_px=2, spec=(.3, 10), ink=ink, R=6)

def pegboard(p, x0, y0, x1, y1, L, rd, rimc=WS_RIM, seed=0, tools=True, hole=22, s=110):
    b = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    form(p, b, WS_PEG, light=L, shade=mix(WS_PEG, "#3a2010", .5), core=None, grad=.5, ink=8, R=40)
    m = rast(b).full()
    for yy in np.arange(y0 + hole, y1 - 4, hole):
        for xx in np.arange(x0 + hole, x1 - 4, hole):
            p.flat(ellipse(xx, yy, 2.6, 2.6), "#4a2e18", alpha=.75, clip=m)
    K.mottle(p, m, (x0, y0, x1, y1), "#7a5030", n=12, r=(60, 160), a=.15, seed=seed)
    if tools:
        r_ = np.random.default_rng(seed); x = x0 + s * .5; row = 0
        y = y0 + s * .25
        while y + s < y1:
            x = x0 + s * (.45 + .3 * (row % 2))
            while x + s * .3 < x1:
                peg_tool(p, PEG_TOOLS[int(r_.integers(len(PEG_TOOLS)))], x, y, s * r_.uniform(.85, 1.1), L, rd, rimc, seed=int(r_.integers(999)))
                x += s * r_.uniform(.55, .8)
            y += s * 1.15; row += 1
    return m

def shelf(p, x0, x1, y, L, rd, rimc=WS_RIM, seed=0, s=1.0):
    r_ = np.random.default_rng(seed); x = x0 + 10
    while x < x1 - 60 * s:
        kind = r_.integers(4)
        if kind == 0:     # a glass jar of screws
            w, h = r_.uniform(50, 70) * s, r_.uniform(70, 100) * s
            jar = poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)])
            form(p, jar, "#a8c4c4", light=L, shade="#4a6466", core=.1, rim=rimc, rim_dir=rd, rim_px=3, spec=(.5, 12), ink=5, R=10, alpha=.85)
            for _ in range(14): p.flat(ellipse(x + r_.uniform(.15, .85) * w, y - r_.uniform(.05, .55) * h, 5 * s, 3 * s), "#7a7e88", alpha=.9)
            form(p, poly([(x - 3, y - h), (x + w + 3, y - h), (x + w + 3, y - h - 14 * s), (x - 3, y - h - 14 * s)]), ["#c83a2a", "#2a6ac8", "#e8a020"][int(r_.integers(3))],
                 light=L, shade="#3a1a10", ink=5, R=4)
        elif kind == 1:   # a paint can
            w, h = r_.uniform(60, 80) * s, r_.uniform(60, 80) * s
            form(p, poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)]), "#c8ccd4", light=L, shade="#5a5e68", core=.1, rim=rimc, rim_dir=rd, rim_px=3, spec=(.4, 10), ink=5, R=10)
            p.flat(poly([(x, y - h * .25), (x + w, y - h * .25), (x + w, y - h * .7), (x, y - h * .7)]), ["#e8743a", "#3a8a8a", "#d8c040"][int(r_.integers(3))])
            p.stroke([(x + w * .5, y - h * .55), (x + w * .5, y - h * .45)], 2, 2, "#fbf6ee", taper=(0, 0))
        elif kind == 2:   # a stack of boxes / books
            w = r_.uniform(70, 100) * s; yy = y
            for k in range(int(r_.integers(2, 4))):
                hh = r_.uniform(22, 36) * s
                form(p, poly([(x, yy), (x + w, yy), (x + w - 4, yy - hh), (x + 4, yy - hh)]), ["#b88a5a", "#7a5a8a", "#4a7a6a", "#c8604a"][int(r_.integers(4))],
                     light=L, shade="#2a1a1a", core=.1, ink=4, R=6); yy -= hh
        else:             # a spool of wire
            w = 60 * s; h = 56 * s
            form(p, poly([(x + 8, y), (x + w - 8, y), (x + w - 8, y - h), (x + 8, y - h)]), ["#e84a3a", "#f0c040", "#4a8ae8"][int(r_.integers(3))], light=L,
                 shade="#3a1a10", core=.1, spec=(.4, 8), ink=4, R=8)
            for yy_ in (y, y - h): form(p, ellipse(x + w / 2, yy_, w / 2, 8 * s), "#a8743e", light=L, shade="#5a3a1a", ink=4, R=4)
        x += r_.uniform(80, 120) * s
    pl_ = poly([(x0, y), (x1, y), (x1, y + 22 * s), (x0, y + 22 * s)])
    p.multiply(poly([(x0, y + 22 * s), (x1, y + 22 * s), (x1, y + 70 * s), (x0, y + 70 * s)]), (.5, .38, .3), alpha=.6, blur=14)
    form(p, pl_, "#9a6a3e", light=L, shade="#4a2a14", core=.1, rim=rimc, rim_dir=rd, rim_px=3, ink=6, R=6)

def ws_window(p, x0, y0, x1, y1, L, tod="afternoon", seed=0, mull=2):
    """the workshop window: afternoon = warm cream-gold sky; dusk = orange low, violet high, rooftops and a far street lamp"""
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); wm = rast(win).full()
    if tod == "dusk":
        p.grad(win, [(0, "#5a4a8a"), (.45, "#c86a7a"), (.8, WS_DUSK), (1, "#ffb870")], (0, y0), (0, y1))
    else:
        p.grad(win, [(0, "#f4dcb0"), (.6, "#ffe8c0"), (1, "#fff0d0")], (0, y0), (0, y1))
    r_ = np.random.default_rng(seed); x = x0 - 30
    while x < x1:      # rooftops across the street
        w = r_.uniform(90, 160); top = y0 + r_.uniform(.55, .78) * (y1 - y0)
        rc = "#3a2a4a" if tod == "dusk" else "#c8a888"
        p.flat(poly([(x, y1), (x, top), (x + w * .5, top - 36), (x + w, top), (x + w, y1)]), mix(rc, "#000000", r_.uniform(0, .2)), clip=wm)
        if tod == "dusk" and r_.random() < .6:
            p.flat(poly([(x + w * .3, top + 26), (x + w * .3 + 18, top + 26), (x + w * .3 + 18, top + 50), (x + w * .3, top + 50)]), "#ffc870", clip=wm)
        x += w + r_.uniform(6, 20)
    p.add(poly([(x0 + 40, y1), (x0 + 140, y0), (x0 + 200, y0), (x0 + 100, y1)]), "#ffffff", alpha=.08, blur=10, clip=wm)
    fc = "#3a2418"
    for k in range(1, mull):
        xm = x0 + (x1 - x0) * k / mull; p.stroke([(xm, y0), (xm, y1)], 16, 16, fc, taper=(0, 0))
    p.stroke([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 14, 14, fc, taper=(0, 0))
    p.ink(win, 26, fc)
    sill = poly([(x0 - 30, y1), (x1 + 30, y1), (x1 + 30, y1 + 30), (x0 - 30, y1 + 30)])
    form(p, sill, "#8a5a36", light=L, shade="#3a2010", core=.1, ink=6, R=8)
    return wm

def hanging_lamp(p, x, y, s, L, rd, rimc=WS_RIM, cord_top=-60, col="#2e5a4a"):
    """an enamel cone lamp on its cord: the shade's lit rim, the warm inside, the bulb"""
    p.stroke([(x, cord_top), (x, y - s * .55)], 5, 5, "#1a1214", taper=(0, 0))
    shade = spline([(x - s * .14, y - s * .58), (x + s * .14, y - s * .58), (x + s * .62, y), (x, y + s * .1), (x - s * .62, y)], t=.55)
    form(p, shade, col, light=L, shade=mix(col, "#000000", .6), core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.4, 12), ink=7, R=s * .3)
    p.flat(ellipse(x, y, s * .6, s * .12), "#ffe8b8")
    p.flat(ellipse(x, y + s * .04, s * .22, s * .16), "#fffaf0")
    p.ink(ellipse(x, y, s * .6, s * .12), 4)
    return (x, y + s * .06)

def whiteboard(p, x0, y0, x1, y1, L, rd, rimc=WS_RIM, seed=0, ink=8, boxes=True):
    """the planner's whiteboard: aluminium frame, faint ghost smudges, boxes and arrows (lines only), magnets, a marker tray"""
    b = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p.grad(b, [(0, "#f6f0e6"), (1, "#e4dace")], (x0, y0), (x1, y1))
    bm = rast(b).full()
    r_ = np.random.default_rng(seed)
    for _ in range(14):     # ghosts of old erased lines
        xa, ya = r_.uniform(x0, x1), r_.uniform(y0, y1)
        p.stroke([(xa, ya), (xa + r_.uniform(-140, 140), ya + r_.uniform(-50, 50))], r_.uniform(10, 30), 6, "#a8b0c0", alpha=.15, clip=bm, blur=6)
    p.add(poly([(x0 + (x1 - x0) * .2, y0), (x0 + (x1 - x0) * .45, y0), (x0 + (x1 - x0) * .25, y1), (x0, y1), (x0, y1 - 40)]), "#ffffff", alpha=.25, blur=20, clip=bm)
    if boxes:
        sw, sc = skia.Surface(int(x1 - x0), int(y1 - y0)), None
        s, c = _sk_surface(x1 - x0, y1 - y0)
        ww, hh = x1 - x0, y1 - y0
        diagram(c, ww * .08, hh * .12, min(ww, hh * 1.6) * .3, col="#2a4a9a", w=6)
        diagram(c, ww * .55, hh * .45, min(ww, hh * 1.6) * .22, col="#b0302a", w=5, seed=3)
        scribble_lines(c, ww * .08, hh * .78, ww * .45, 3, 26, "#2a4a9a", w=4, seed=4)
        img = _sk_arr(s)
        place_img(p, img, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    for (mx, my, mc) in ((x0 + 40, y0 + 30, "#e84a3a"), (x1 - 60, y0 + 50, "#2a6ac8")):
        form(p, ellipse(mx, my, 14, 14), mc, light=L, shade=mix(mc, "#000000", .5), spec=(.5, 6), ink=3, R=6)
    p.ink(b, 16, "#9a9ea8")
    p.ink(b, 5, INK)
    tray = poly([(x0 + 20, y1), (x1 - 20, y1), (x1 - 30, y1 + 26), (x0 + 30, y1 + 26)])
    form(p, tray, "#b8bcc4", light=L, shade="#4a4e58", core=.1, ink=5, R=6)
    for k, mc in enumerate(("#2a4a9a", "#b0302a", "#1e1e26")):
        mx = x0 + 120 + k * 70
        form(p, poly([(mx, y1 - 4), (mx + 60, y1 - 4), (mx + 60, y1 + 12), (mx, y1 + 12)]), mc, light=L, shade="#0a0a10", spec=(.4, 8), ink=3, R=4)
    return bm
