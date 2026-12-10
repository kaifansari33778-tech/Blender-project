"""cast_C.py - Artist C's sets and props for dog_farmer shots 24-27, 35-51.

OWNS: THE LESSON KITCHEN (LessonKitchen(): one kitchen, one palette (dog_cast.PAL lesson_*), painted per camera KT_* and per light
state: morning, bright, predawn, night, overcast), the tiffin's contents (rice, dal, carrot flowers, heart paratha, steam), the phone
(a blank glow, never UI), the stove and pot, the wall clock (ticks only), the apron.
Stand-ins: until dog_cast.CAST_READY is True the mother, the son and the tiffin are drawn here on A's brief and in A's palette (PAL):
mother teal kurta top, low bun + one loose strand, oatmeal apron from 39; son grey hoodie, messy dark hair, white wired earbuds, a
phone. A's own figures replace them when they land (shots_C.MOTHER/SON switch).
CHANGES 2026-12-10: CAST_READY landed (CAST v1.1). Per A's answer to C5 the kitchen KEEPS these stand-ins for mother, son and
tiffin: they were already rendered, are in PAL and match A's brief closely. The yard shots (24-27, 35, 49-51) use A's farmer, dog
and props directly (shots_C_yard.py); cast_C_yard.py (C's yard stand-ins) is retired.

Base: cc_base_C.py (Artist C's private copy of the house ball head, faces, hair, arms, forms) + agents/artist/kit/depthlight.py.
Kept pictures: build/cache_C/, keyed on dog_cast.py + depthlight.py + cc_base_C.py + cast_C.py + the builder's own source (fish lesson:
an edit to A's shared file re-bakes everything). No grain. Light: one source behind (window, stove, cabinet strip), glow, haze, rim,
warm front fill; faces stay white; no readable text anywhere."""
import sys, os, math, hashlib, json, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cc_base_C as K
from cc_base_C import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask
import dog_cast as DC

W, H = 1080, 1920
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH
PAL = DC.PAL
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)

TEAL, TEAL_SH = PAL["mother_top"], PAL["mother_top_sh"]
M_HAIR = PAL["mother_hair"]
APRON, APRON_SH = PAL["mother_apron"], "#7a6a50"
HOOD, HOOD_SH = PAL["son_hoodie"], PAL["son_hoodie_sh"]
S_HAIR = PAL["son_hair"]
STEEL, STEEL_HI, STEEL_SH = PAL["tiffin_steel"], PAL["tiffin_hi"], PAL["tiffin_sh"]
WALL, WINDOW, COUNTER, TABLE = PAL["lesson_wall"], PAL["lesson_window"], PAL["lesson_counter"], PAL["lesson_table"]
PREDAWN, OVERCAST, STOVE = PAL["lesson_predawn"], PAL["lesson_overcast"], PAL["lesson_stove"]
TILE, TILE_SH = "#8ab8b0", "#3e6a66"          # the backsplash: sea-green tiles (C's own, in the kitchen's cream/teal family)
CAB, CAB_SH = "#6e8a7a", "#2e4238"            # cabinet doors, a soft sage paint
RIMC = "#ffd8a0"

# ====================================================================================== kept pictures
_SRC = [os.path.join(HERE, n) for n in ("dog_cast.py", "cc_base_C.py", "cast_C.py")] + [D.__file__]
_STAMP = []
def stamp():
    if not _STAMP: _STAMP.append(DC._filehash(*_SRC))
    return _STAMP[0]

def to_skia(rgba8):
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn() -> {name: uint8 RGBA array or (array, (x0, y0))}, painted once and kept on disk. Returns {name: (skia image, (x0, y0))}."""
    src = hashlib.sha1("".join(DC._deep_src(d) for d in deps).encode()).hexdigest()[:10] if deps else ""
    k = name + "_" + hashlib.sha1(repr((name, sorted(args.items()), src, stamp())).encode()).hexdigest()[:14]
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


# ====================================================================================== the finish: light pass + ONE fixed grade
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
    lum = D.lum(img)[..., None]; t = np.clip(1 - lum / .22, 0, 1) ** 2
    img = img + t * k * np.array([.55, .38, .2], np.float32)
    t2 = np.clip(1 - lum / .35, 0, 1)
    img = img * (1 + t2 * np.array([.06, .02, -.22], np.float32))
    return np.clip(img, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(sun, glow=[(x,y,r,col,k,falloff)], rays=dict(mask,k,length,tint,src), haze=[(y0,y1,col,k)], motes, bloom, vig)"""
    occ = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    for g in L.get("core", ()):          # a source's hot core: kept off the figures (occl)
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .9 * occ[..., None])
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occ)
        img = D.rays(img, rs.get("src", L["sun"]), m, k=rs.get("k", .5), length=rs.get("length", .8), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    bl = L.get("bloom", (.8, .4, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .08, .05)))
    img = D.tone(img, black=.02, contrast=1.04, sat=L.get("sat", .88))
    return img

def finish(layers, L, prm=None, median=34.0, occl=None):
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = grade_fixed(img, prm)
    img = warm_darks(img, max(.1, L.get("warm", .06)))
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
    return rgba8(img[y0:y1, x0:x1], a[y0:y1, x0:x1]), (int(x0), int(y0))

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def put(c, item, dx=0.0, dy=0.0, alpha=1.0):
    img, (x0, y0) = item
    if alpha >= .999: c.drawImage(img, x0 + dx, y0 + dy, LIN)
    elif alpha > .002: c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha))

def plane_of(img, a=None):
    p = Plane(); p.a = np.ones((H, W), np.float32) if a is None else a.astype(np.float32)
    p.rgb = (img * p.a[..., None]).astype(np.float32); return p

def rim_dir(hx, hy, src):
    v = np.array([src[0] - hx, src[1] - hy], float); v /= (np.linalg.norm(v) + 1e-6)
    return (float(v[0]), float(v[1]), 0.0)

def bot(hy, r): return (1995.0 - hy) / r + .3


# ====================================================================================== THE LESSON KITCHEN: pieces
def mottle(p, m, box, col, n=12, r=(40, 140), a=.16, seed=0):
    K.mottle(p, m, tuple(int(v) for v in box), col, n=n, r=r, a=a, seed=seed)

def plaster(p, box, col=WALL, seed=0, dark=0.0):
    """the cream plaster wall: two-octave mottle, a few hairline cracks, darker toward the floor"""
    x0, y0, x1, y1 = box
    sh = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p.grad(sh, [(0, mix(col, "#b07848", .42 + dark * .5)), (.5, mix(col, "#a06a3e", .38 + dark)), (1, mix(col, "#5a3424", .55 + dark))], (0, y0), (0, y1))
    m = rast(sh).full()
    mottle(p, m, box, mix(col, "#8a6a4a", .5), n=26, r=(60, 220), a=.2, seed=seed)
    mottle(p, m, box, mix(col, "#ffffff", .5), n=20, r=(30, 90), a=.18, seed=seed + 7)
    r_ = np.random.default_rng(seed + 3)
    for _ in range(3):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); pts = [(x, y)]
        for _k in range(4): x += r_.uniform(-30, 30); y += r_.uniform(15, 45); pts.append((x, y))
        p.stroke(pts, 2.2, 1, mix(col, "#3a2a20", .6), alpha=.35, clip=m, taper=(.3, .5))
    return m

def tiles(p, box, size=64, seed=0, col=TILE, col_sh=TILE_SH, L=(-.3, -.5, .8), lit=None):
    """the sea-green backsplash: square glazed tiles with grout, each a little different, a soft glaze highlight"""
    x0, y0, x1, y1 = box
    sh = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); m = rast(sh).full()
    p.flat(sh, "#e6e0d2")                           # grout
    r_ = np.random.default_rng(seed)
    g = 5
    for j, y in enumerate(np.arange(y0, y1, size)):
        for i, x in enumerate(np.arange(x0, x1, size)):
            c_ = mix(col, ["#ffffff", col_sh, "#c8e0d8", col][r_.integers(4)], r_.uniform(.05, .22))
            t = poly([(x + g, y + g), (x + size - g, y + g), (x + size - g, y + size - g), (x + g, y + size - g)])
            p.flat(t, c_, clip=m)
            p.add(ellipse(x + size * .35, y + size * .3, size * .22, size * .12, -25), "#ffffff", alpha=.35, blur=3, clip=m)
    if lit is not None:     # where the light lands on the glaze
        p.add(ellipse(*lit), "#fff2d8", alpha=.35, blur=40, clip=m)
    p.multiply(poly([(x0, y1 - 26), (x1, y1 - 26), (x1, y1), (x0, y1)]), (.7, .66, .7), alpha=.6, blur=10, clip=m)
    return m

def sky(p, win, tod, box, seed=0):
    """what the kitchen window shows: morning cream-gold with a soft neem tree and a far rooftop line; predawn deep blue with the last
    stars; night navy with one far window; overcast teal-grey cloud"""
    x0, y0, x1, y1 = box; wm = rast(win).full()
    stops = {"morning": [(0, "#ffe6b0"), (.55, "#fff2d0"), (1, "#ffe0a8")], "bright": [(0, "#fff0c8"), (.6, "#fffae6"), (1, "#fff0c8")],
             "predawn": [(0, "#0e1838"), (.6, "#1e2c58"), (1, "#3a4a7a")], "night": [(0, "#0c1228"), (1, "#1c2648")],
             "overcast": [(0, "#a8b4ba"), (.6, "#c4ccce"), (1, "#b0bcbe")]}[tod]
    p.grad(win, stops, (0, y0), (0, y1))
    r_ = np.random.default_rng(seed)
    if tod in ("morning", "bright", "overcast"):
        cl = "#fff8e8" if tod != "overcast" else "#d8dee0"
        for _ in range(6):
            cx, cy = r_.uniform(x0, x1), r_.uniform(y0, y0 + (y1 - y0) * .5)
            p.add(ellipse(cx, cy, r_.uniform(60, 140), r_.uniform(18, 40)), cl, alpha=.5, blur=14, clip=wm)
    # far rooftops and a tree
    rc = {"morning": "#d8b08a", "bright": "#e0c09a", "predawn": "#141a34", "night": "#0a0e1e", "overcast": "#8a9498"}[tod]
    x = x0 - 20
    while x < x1:
        w = r_.uniform(80, 150); top = y0 + r_.uniform(.6, .8) * (y1 - y0)
        p.flat(poly([(x, y1), (x, top), (x + w, top), (x + w, y1)]), mix(rc, "#000000", r_.uniform(0, .15)), clip=wm, blur=2)
        if tod in ("night", "predawn") and r_.random() < .35:
            p.flat(poly([(x + w * .4, top + 20), (x + w * .4 + 16, top + 20), (x + w * .4 + 16, top + 40), (x + w * .4, top + 40)]), "#ffc070", clip=wm, blur=1)
        x += w + r_.uniform(4, 14)
    tc = {"morning": "#8a9a5a", "bright": "#9aaa62", "predawn": "#0e1426", "night": "#080c18", "overcast": "#6a7a6e"}[tod]
    tx = x0 + (x1 - x0) * .72
    for k in range(14):
        a = r_.uniform(0, 6.28); d = r_.uniform(0, 1)
        p.flat(ellipse(tx + math.cos(a) * 120 * d, y0 + (y1 - y0) * .32 + math.sin(a) * 90 * d, r_.uniform(40, 80), r_.uniform(30, 60)),
               mix(tc, "#ffffff" if tod in ("morning", "bright") else "#000000", r_.uniform(0, .25)), clip=wm, blur=3)
    if tod == "predawn":
        for _ in range(16):
            sx, sy = r_.uniform(x0, x1), r_.uniform(y0, y0 + (y1 - y0) * .5)
            p.add(ellipse(sx, sy, 2.2, 2.2), "#ffffff", alpha=r_.uniform(.4, .9), clip=wm)
    return wm

def window(p, box, tod, L, seed=0, mull=(2, 2), frame="#e8e2d4", plant=True, grille=False):
    """a painted wooden kitchen window, open to the morning: the frame, mullions, a deep sill with a tulsi pot and a steel cup"""
    x0, y0, x1, y1 = box
    pad = 30
    outer = poly([(x0 - pad, y0 - pad), (x1 + pad, y0 - pad), (x1 + pad, y1 + pad), (x0 - pad, y1 + pad)])
    form(p, outer, frame, light=L, shade=mix(frame, "#3a3048", .45), core=.12, ink=8, R=20)
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    # the reveal (the wall's thickness) in shadow on two sides
    p.flat(win, mix(frame, "#3a3048", .5))
    inner = poly([(x0 + 26, y0 + 22), (x1, y0 + 22), (x1, y1), (x0 + 26, y1)])
    wm = sky(p, inner, tod, (x0 + 26, y0 + 22, x1, y1), seed)
    fc = mix(frame, "#6a6050", .15)
    for k in range(1, mull[0]):
        xm = x0 + 26 + (x1 - x0 - 26) * k / mull[0]; p.stroke([(xm, y0 + 22), (xm, y1)], 16, 16, fc, taper=(0, 0)); p.stroke([(xm - 8, y0 + 22), (xm - 8, y1)], 3, 3, INK, alpha=.5, taper=(0, 0))
    for k in range(1, mull[1]):
        ym = y0 + 22 + (y1 - y0 - 22) * k / mull[1]; p.stroke([(x0 + 26, ym), (x1, ym)], 14, 14, fc, taper=(0, 0)); p.stroke([(x0 + 26, ym + 7), (x1, ym + 7)], 3, 3, INK, alpha=.5, taper=(0, 0))
    if grille:
        for xg in np.arange(x0 + 60, x1, 70): p.stroke([(xg, y0 + 22), (xg, y1)], 5, 5, "#2a2a30", alpha=.7, taper=(0, 0))
    p.ink(inner, 6)
    p.ink(outer, 7)
    sill = poly([(x0 - pad - 14, y1 + pad - 6), (x1 + pad + 14, y1 + pad - 6), (x1 + pad + 8, y1 + pad + 30), (x0 - pad - 8, y1 + pad + 30)])
    form(p, sill, frame, light=L, shade=mix(frame, "#3a3048", .5), core=.1, ink=7, R=10)
    if plant:
        px = x0 + (x1 - x0) * .78; py = y1 + pad - 6
        form(p, poly([(px - 46, py - 70), (px + 46, py - 70), (px + 34, py), (px - 34, py)]), "#b8603a", light=L, shade="#5a2a18", core=.1, ink=6, R=14)
        r_ = np.random.default_rng(seed + 5)
        for k in range(11):
            a = -math.pi / 2 + r_.uniform(-1.1, 1.1); ln = r_.uniform(50, 110)
            tip = (px + math.cos(a) * ln, py - 70 + math.sin(a) * ln)
            p.stroke([(px + r_.uniform(-10, 10), py - 70), tip], 6, 2, "#4a6a2a", taper=(0, .4))
            form(p, ellipse(tip[0], tip[1], 16, 10, math.degrees(a)), mix("#5a8a3a", "#203a10", r_.uniform(0, .4)), light=L, shade="#1e3010", core=.1, ink=3, R=6)
        cx_ = x0 + (x1 - x0) * .25
        form(p, poly([(cx_ - 26, py - 64), (cx_ + 26, py - 64), (cx_ + 22, py), (cx_ - 22, py)]), STEEL, light=L, shade=STEEL_SH, core=.1, spec=(.6, 10), ink=5, R=8)
        p.flat(ellipse(cx_, py - 64, 26, 6), mix(STEEL, "#000000", .3))
    return wm

def shelf(p, x0, x1, y, L, rd=None, seed=0, s=1.0, dark=0.0):
    """an open wooden shelf: steel canisters, spice jars (turmeric, chilli, mustard), stacked plates, a pot lid"""
    r_ = np.random.default_rng(seed)
    x = x0 + 20 * s
    while x < x1 - 60 * s:
        kind = r_.integers(4)
        if kind == 0:     # steel canister
            w, h = r_.uniform(60, 90) * s, r_.uniform(90, 130) * s
            form(p, poly([(x, y - h), (x + w, y - h), (x + w, y), (x, y)]), STEEL, light=L, shade=STEEL_SH, core=.15, spec=(.7, 8), ink=5 * s, R=w * .4,
                 rim=RIMC, rim_dir=rd, rim_px=4)
            form(p, ellipse(x + w / 2, y - h, w / 2 + 3, 9 * s), mix(STEEL, "#ffffff", .2), light=L, shade=STEEL_SH, core=None, ink=4 * s, R=6)
            x += w + r_.uniform(8, 18) * s
        elif kind == 1:   # glass spice jars, coloured contents
            for c_ in r_.choice(["#e8a820", "#c83a1a", "#3a2a1a", "#8aa03a", "#d86a2a"], 3, replace=False):
                w, h = 44 * s, 64 * s
                form(p, poly([(x, y - h), (x + w, y - h), (x + w, y), (x, y)]), c_, light=L, shade=mix(c_, "#000000", .55), core=.12, ink=4 * s, R=12)
                form(p, poly([(x - 2, y - h - 14 * s), (x + w + 2, y - h - 14 * s), (x + w + 2, y - h), (x - 2, y - h)]), "#c8b8a0", light=L, shade="#6a5a4a", ink=3 * s, R=4)
                p.add(poly([(x + 8 * s, y - h + 6), (x + 14 * s, y - h + 6), (x + 14 * s, y - 6), (x + 8 * s, y - 6)]), "#ffffff", alpha=.35)
                x += w + 8 * s
            x += 12 * s
        elif kind == 2:   # plates standing on edge
            for k in range(3):
                form(p, ellipse(x + 50 * s + k * 10 * s, y - 52 * s, 16 * s, 52 * s), mix(STEEL, "#ffffff", .1 * k), light=L, shade=STEEL_SH, core=.1, spec=(.5, 10), ink=4 * s, R=10)
            x += 100 * s
        else:             # a brass pot
            w, h = 90 * s, 70 * s
            form(p, spline([(x, y - h * .6), (x + w * .15, y - h), (x + w * .85, y - h), (x + w, y - h * .6), (x + w * .9, y), (x + w * .1, y)], t=.7),
                 "#c8963a", light=L, shade="#6a4010", core=.12, spec=(.6, 10), ink=5 * s, R=w * .3, rim=RIMC, rim_dir=rd, rim_px=4)
            x += w + 14 * s
    board = poly([(x0, y), (x1, y), (x1, y + 26 * s), (x0, y + 26 * s)])
    form(p, board, "#9a6a40", light=L, shade="#4a2a14", core=.1, ink=6 * s, R=8)
    p.multiply(poly([(x0, y + 26 * s), (x1, y + 26 * s), (x1, y + 70 * s), (x0, y + 70 * s)]), (.66, .6, .64), alpha=.55 + dark * .3, blur=14)
    for bx in (x0 + 40 * s, x1 - 40 * s):
        p.stroke([(bx, y + 26 * s), (bx, y + 70 * s), (bx - 30 * s, y + 26 * s)], 6 * s, 6 * s, "#3a3036", taper=(0, 0))

def planks(p, shape, vp, x_lo, x_hi, y_near, n=8, col=TABLE, seed=0, grain=True):
    """a wooden top in perspective: planks run toward vp; grain, knots, seams, scuffs (the fish workshop recipe)"""
    m = rast(shape).full()
    p.flat(shape, col)
    r_ = np.random.default_rng(seed)
    xs = np.linspace(x_lo, x_hi, n + 1)
    for i in range(n):
        a0, a1 = xs[i], xs[i + 1]
        pl_ = poly([(a0, y_near), (a1, y_near), (vp[0] + (a1 - vp[0]) * .02, vp[1]), (vp[0] + (a0 - vp[0]) * .02, vp[1])])
        p.flat(pl_, mix(col, ["#7a5030", "#b88a5a", "#946640", "#a87a4a"][i % 4], .3), clip=m)
        if grain:
            for _ in range(14):
                u = r_.uniform(0, 1); x_ = a0 + (a1 - a0) * u
                t0, t1 = r_.uniform(0, .6), r_.uniform(.65, 1.0)
                P0 = (x_ + (vp[0] - x_) * t0, y_near + (vp[1] - y_near) * t0); P1 = (x_ + (vp[0] - x_) * t1, y_near + (vp[1] - y_near) * t1)
                p.stroke([P0, P1], r_.uniform(1.5, 3.5), 1, mix(col, "#3a2010", .55), alpha=r_.uniform(.2, .4), clip=m, taper=(.3, .3))
        p.stroke([(a0, y_near), (vp[0] + (a0 - vp[0]) * .02, vp[1])], 3.5, 1, "#3a2010", alpha=.7, clip=m, taper=(0, 0))
    mottle(p, m, (x_lo, min(vp[1], y_near), x_hi, max(vp[1], y_near)), "#6a4428", n=18, r=(60, 180), a=.18, seed=seed + 1)
    return m

def counter_front(p, box, L, seed=0, doors=3, top_col=COUNTER, cab=CAB, cab_sh=CAB_SH, top_h=40, dark=0.0, towel=None):
    """the counter seen from the front: the worktop's edge, then cabinet doors with a recessed panel, knobs and a toe-kick"""
    x0, y0, x1, y1 = box
    top = poly([(x0, y0), (x1, y0), (x1, y0 + top_h), (x0, y0 + top_h)])
    form(p, top, top_col, light=L, shade=mix(top_col, "#3a2a20", .5), core=.1, ink=7, R=10)
    p.stroke([(x0, y0 + 4), (x1, y0 + 4)], 4, 4, mix(top_col, "#ffffff", .5), alpha=.6, taper=(0, 0))
    body = poly([(x0, y0 + top_h), (x1, y0 + top_h), (x1, y1), (x0, y1)])
    p.grad(body, [(0, mix(cab, "#2a2030", .25 + dark)), (1, mix(cab, "#1a1420", .55 + dark))], (0, y0 + top_h), (0, y1))
    bm = rast(body).full()
    p.multiply(poly([(x0, y0 + top_h), (x1, y0 + top_h), (x1, y0 + top_h + 40), (x0, y0 + top_h + 40)]), (.5, .45, .5), alpha=.7, blur=10, clip=bm)
    dw = (x1 - x0) / doors
    for k in range(doors):
        a, b = x0 + k * dw + 10, x0 + (k + 1) * dw - 10
        d = poly([(a, y0 + top_h + 18), (b, y0 + top_h + 18), (b, y1 - 10), (a, y1 - 10)])
        form(p, d, mix(cab, "#000000", .18 + dark), light=L, shade=mix(cab_sh, "#000000", dark), core=None, grad=.4, ink=5, R=10, clip=bm)
        q = poly([(a + 30, y0 + top_h + 50), (b - 30, y0 + top_h + 50), (b - 30, y1 - 44), (a + 30, y1 - 44)])
        p.ink(q, 4, mix(cab_sh, "#000000", .5 + dark * .3), alpha=.7, clip=bm)
        p.stroke([(a + 30, y0 + top_h + 52), (b - 32, y0 + top_h + 52)], 3, 3, mix(cab, "#ffffff", .4), alpha=.35, clip=bm, taper=(0, 0))
        kx = b - 28 if k % 2 == 0 else a + 28
        form(p, ellipse(kx, y0 + top_h + 90, 10, 10), "#c8a060", light=L, shade="#5a3a10", spec=(.6, 6), ink=3, R=5, clip=bm)
    mottle(p, bm, box, mix(cab, "#000000", .4), n=10, r=(40, 140), a=.2, seed=seed)
    if towel is not None:        # a checked tea towel hanging over a door
        tx_ = towel; ty = y0 + top_h + 70
        sh_ = spline([(tx_ - 70, ty), (tx_ + 70, ty), (tx_ + 80, ty + 330), (tx_ + 10, ty + 345), (tx_ - 66, ty + 330)], t=.5)
        tm_ = form(p, sh_, "#f0ece4", light=L, shade="#9a9090", core=.1, grad=.6, ink=6, R=30).full()
        for k in range(-3, 4):
            p.stroke([(tx_ + k * 22, ty), (tx_ + k * 24, ty + 340)], 7, 7, "#c43a30", alpha=.7, clip=tm_, taper=(0, 0))
        for k in range(8):
            p.stroke([(tx_ - 80, ty + 30 + k * 40), (tx_ + 80, ty + 30 + k * 40)], 7, 7, "#c43a30", alpha=.55, clip=tm_, taper=(0, 0))
        p.multiply(D.taper_poly([(tx_ - 70, ty + 10), (tx_ + 70, ty + 10)], 26, 26, taper=(0, 0)), (.6, .55, .6), alpha=.6, blur=6, clip=tm_)
        p.stroke([(tx_ - 72, ty + 4), (tx_ + 72, ty + 4)], 20, 20, "#e8e2d8", taper=(.1, .1)); p.ink(D.taper_poly([(tx_ - 72, ty + 4), (tx_ + 72, ty + 4)], 20, 20, taper=(.1, .1)), 4)
    return bm

def worktop(p, box_far, box_near, L, seed=0, col=COUNTER):
    """the worktop seen from above a little: far edge at the wall, near edge to us (granite-ish speckled wood-laminate)"""
    (xf0, yf), (xf1, _) = box_far; (xn0, yn), (xn1, _) = box_near
    sh = poly([(xf0, yf), (xf1, yf), (xn1, yn), (xn0, yn)])
    p.grad(sh, [(0, mix(col, "#6a4a30", .3)), (1, mix(col, "#ffffff", .08))], (0, yf), (0, yn))
    m = rast(sh).full()
    r_ = np.random.default_rng(seed)
    for _ in range(int((xn1 - xn0) * (yn - yf) / 700)):
        x, y = r_.uniform(xn0, xn1), r_.uniform(yf, yn)
        p.flat(ellipse(x, y, r_.uniform(1.5, 4), r_.uniform(1, 2.5)), mix(col, ["#3a2a20", "#fff4e0", "#8a6a4a"][r_.integers(3)], .6), alpha=.5, clip=m)
    mottle(p, m, (xn0, yf, xn1, yn), mix(col, "#5a3a20", .5), n=10, r=(40, 120), a=.18, seed=seed + 2)
    p.multiply(poly([(xf0, yf), (xf1, yf), (xf1, yf + 24), (xf0, yf + 24)]), (.6, .55, .6), alpha=.6, blur=8, clip=m)
    return m

def clock(p, x, y, r, L, rd=None, hour=5.0, minute=None, dark=0.0):
    """a round wall clock: tick marks only (no numerals), two hands; hour 5 = about five"""
    form(p, ellipse(x, y, r * 1.08, r * 1.08), "#c84a3a", light=L, shade="#5a1a14", core=.15, spec=(.4, 10), ink=7, R=r * .2, rim=RIMC, rim_dir=rd, rim_px=4)
    form(p, ellipse(x, y, r * .92, r * .92), mix("#f4ecdc", "#1a2040", dark), light=L, shade=mix("#a89a8a", "#0a0e20", dark), core=None, grad=.5, ink=4, R=r)
    for k in range(12):
        a = k / 12 * 6.283; L0 = r * (.68 if k % 3 == 0 else .76)
        p.stroke([(x + math.sin(a) * L0, y - math.cos(a) * L0), (x + math.sin(a) * r * .84, y - math.cos(a) * r * .84)], 6 if k % 3 == 0 else 3.5,
                 None, INK, taper=(0, 0))
    mm = (hour % 1) * 60 if minute is None else minute
    ah = (hour % 12 + mm / 60) / 12 * 6.283; am = mm / 60 * 6.283
    p.stroke([(x, y), (x + math.sin(ah) * r * .45, y - math.cos(ah) * r * .45)], 9, 6, INK, taper=(0, .3))
    p.stroke([(x, y), (x + math.sin(am) * r * .7, y - math.cos(am) * r * .7)], 6, 3, INK, taper=(0, .3))
    form(p, ellipse(x, y, r * .07, r * .07), "#c84a3a", light=L, shade="#5a1a14", ink=2, R=4)
    p.add(ellipse(x - r * .3, y - r * .35, r * .4, r * .18, -30), "#ffffff", alpha=.25, blur=6)

def hanging_utensils(p, x0, x1, y, L, s=1.0, seed=0):
    """a steel rail with a ladle, a slotted spoon and a small pan hanging"""
    p.stroke([(x0, y), (x1, y)], 10 * s, 10 * s, "#9aa0a8", taper=(0, 0)); p.stroke([(x0, y - 3 * s), (x1, y - 3 * s)], 3, 3, "#ffffff", alpha=.5, taper=(0, 0))
    r_ = np.random.default_rng(seed); x = x0 + 50 * s
    while x < x1 - 40 * s:
        ln = r_.uniform(130, 190) * s
        p.stroke([(x, y), (x + 3, y + ln)], 9 * s, 7 * s, "#b8bec4", taper=(0, 0))
        form(p, ellipse(x + 3, y + ln + 22 * s, 26 * s, 22 * s), STEEL, light=L, shade=STEEL_SH, core=.15, spec=(.7, 8), ink=4 * s, R=10)
        x += r_.uniform(70, 110) * s


# ====================================================================================== THE LESSON KITCHEN: one kitchen, painted per camera
KT_CAMS = ("KT_SIDE", "KT_TABLE", "KT_SON_CLOSE", "KT_COUNTER", "KT_STOVE", "KT_NIGHT_COUNTER", "KT_TIERS_HIGH", "KT_SON_PHONE", "KT_EYES",
           "KT_SON_FRONT")
KT_TOD = ("morning", "bright", "predawn", "night", "overcast")
LFILL = (-.3, -.35, .88)        # the warm front fill on figures (camera side, a little from the left)

class LessonKitchen:
    """One kitchen (an Indian family kitchen, cream plaster, sea-green tile backsplash, sage cabinets, wooden worktop and table, the
    window on the LEFT wall when seen side-on and behind the counter when seen from the table). paint(cam, tod) -> dict(bg=Plane,
    L=light dict, src=(x, y) of the source behind, plus per-camera anchors)."""
    def paint(self, cam, tod, **kw):
        return getattr(self, "_" + cam.lower())(tod, **kw)

    # --- light dicts
    def _L(self, tod, src, win=None, extra=(), k=1.0, rays=True, haze=(200, 1100)):
        col = {"morning": (1, .82, .55), "bright": (1, .9, .7), "predawn": (.5, .6, 1.0), "night": (1, .7, .4), "overcast": (.8, .9, .95)}[tod]
        glow = [(src[0], src[1], 1000, col, .55 * k, 1.1), (src[0], src[1], 420, col, .45 * k, 1.3), (src[0], src[1], 160, (1, .95, .85), .5 * k, 1.6)]
        L = dict(sun=src, glow=glow + list(extra), haze=[(haze[0], haze[1], "#ffe2b0" if tod in ("morning", "bright") else "#b8c4d8", .1 * k)],
                 bloom=(.8, .34, (1, .85, .62)), vig=.2, vig_col=(.1, .07, .06), warm=.1)
        if rays and win is not None and tod in ("morning", "bright"):
            x0, y0, x1, y1 = win
            m = rast(poly([(x0, y0), (x1, y0), (x1 + 600, y1 + 1100), (x0 + 300, y1 + 1300)])).full()
            m = cv2.GaussianBlur(m, (0, 0), 40) * .6
            L["rays"] = dict(src=src, mask=m.astype(np.float32), k=.45 * k, length=.7, tint=(1, .84, .55))
        L["sat"] = 1.0
        return L

    # --- 36: side-on at table height, the window at the LEFT (the match to 35's lamp at the left)
    def _kt_side(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (.5, -.4, .75)
        plaster(p, (-40, -40, 1120, 1000), seed=36)
        wb = (20, 130, 300, 760)
        window(p, wb, tod, Lb, seed=36, mull=(2, 3), plant=False)
        tiles(p, (330, 640, 1120, 960), size=60, seed=36, lit=(420, 760, 260, 160))
        shelf(p, 520, 1100, 430, Lb, seed=36, s=.9)
        # the table top, seen just from above table height: far edge y 930, near edge y 1250, then the front edge and the dark under-table
        top = poly([(-40, 930), (1120, 930), (1120, 1250), (-40, 1250)])
        planks(tp, top, (540, 700), -900, 1980, 1250, n=14, seed=361)
        tp.multiply(poly([(-40, 930), (1120, 930), (1120, 960), (-40, 960)]), (.6, .55, .6), alpha=.5, blur=8)
        edge = poly([(-40, 1250), (1120, 1250), (1120, 1300), (-40, 1300)])
        form(tp, edge, mix(TABLE, "#3a2010", .25), light=Lb, shade="#2a1a10", core=None, ink=6, R=10)
        under = poly([(-40, 1300), (1120, 1300), (1120, 1980), (-40, 1980)])
        tp.grad(under, [(0, "#3a2e32"), (.35, "#4a3a3a"), (1, "#5a3a30")], (0, 1300), (0, 1980))
        um = rast(under).full()
        fl = poly([(-40, 1560), (1120, 1560), (1120, 1980), (-40, 1980)])            # the red-oxide floor under the table
        tp.grad(fl, [(0, "#5a2a22"), (1, "#8a3e2e")], (0, 1560), (0, 1980), clip=um)
        for k in range(9):
            y = 1560 + (k / 8) ** 1.6 * 420; tp.stroke([(-40, y), (1120, y)], 2 + k * .4, None, "#3a1a14", alpha=.5, clip=um, taper=(0, 0))
        tp.add(ellipse(200, 1640, 380, 60), "#ffd8a0", alpha=.25, blur=40, clip=um)      # the window's light on the floor
        tp.stroke([(300, 1300), (290, 1980)], 60, 60, mix(TABLE, "#2a1a10", .45), clip=um, taper=(0, 0))      # the table legs
        tp.stroke([(900, 1300), (912, 1980)], 60, 60, mix(TABLE, "#2a1a10", .45), clip=um, taper=(0, 0))
        bag = spline([(520, 1640), (760, 1620), (780, 1900), (500, 1910)], t=.4)          # a school bag on the floor
        form(tp, bag, "#3a4a6a", light=Lb, shade="#141a2a", core=.1, ink=6, R=40)
        tp.stroke([(560, 1640), (600, 1560), (700, 1560), (730, 1630)], 14, 14, "#2a3450", taper=(0, 0))
        mottle(tp, um, (-40, 1300, 1120, 1980), "#7a5a50", n=14, r=(60, 200), a=.2, seed=362)
        src = (160, 380)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, win=wb), src=src, win=wb)

    # --- 37, 41-43: the locked table composition; the counter and window behind at the right
    def _kt_table(self, tod, cool=0.0, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.4, -.45, .8)
        plaster(p, (-40, -40, 1120, 1000), seed=37)
        wb = (560, 150, 1000, 560)
        window(p, wb, tod, Lb, seed=37, mull=(3, 2))
        shelf(p, 60, 470, 380, Lb, seed=37, s=.85)
        tiles(p, (-40, 620, 1120, 860), size=56, seed=37, lit=(780, 700, 300, 140))
        hanging_utensils(p, 120, 460, 520, Lb, s=.8, seed=37)
        worktop(cp, ((-40, 840), (1120, 840)), ((-40, 900), (1120, 900)), Lb, seed=37)
        counter_front(cp, (-40, 900, 1120, 1200), Lb, seed=37, doors=4)
        # the near table: its far edge at y 985 (over the counter front), running out of the frame bottom; the near half in cool shadow
        top = poly([(-40, 1060), (1120, 1060), (1120, 1990), (-40, 1990)])
        planks(tp, top, (560, 640), -2600, 3700, 1990, n=22, seed=371)
        tm = rast(top).full()
        tp.multiply(poly([(-40, 1260), (1120, 1260), (1120, 1990), (-40, 1990)]), (.5, .56, .76), alpha=.65, blur=60, clip=tm)
        tp.stroke([(-40, 1064), (1120, 1064)], 5, 5, mix(TABLE, "#fff0d0", .5), alpha=.6, taper=(0, 0))
        table_things(tp, Lb, seed=37)
        if cool:
            for q in (p, cp, tp): q.rgb *= np.array([1 - .06 * cool, 1 - .02 * cool, 1 + .04 * cool], np.float32)
        src = (790, 250)
        L = self._L(tod, src, win=wb); L["glow"] = L["glow"][:2]
        return dict(bg=p, counter=cp, table=tp, L=L, src=src, win=wb)

    # --- 38: close on the son, slightly low; the window and the mother soft behind
    def _kt_son_close(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.4, -.45, .8)
        plaster(p, (-40, -40, 1120, 1300), seed=38)
        wb = (380, 60, 980, 700)
        window(p, wb, tod, Lb, seed=38, mull=(3, 2))
        tiles(p, (-40, 760, 1120, 1100), size=70, seed=38, lit=(640, 860, 340, 160))
        shelf(p, -40, 330, 420, Lb, seed=38)
        worktop(cp, ((-40, 1080), (1120, 1080)), ((-40, 1150), (1120, 1150)), Lb, seed=38)
        counter_front(cp, (-40, 1150, 1120, 1980), Lb, seed=38, doors=3, top_h=36)
        top = poly([(-40, 1150), (1120, 1150), (1120, 1990), (-40, 1990)])
        planks(tp, top, (560, 700), -2600, 3700, 1990, n=20, seed=381)
        tp.multiply(poly([(-40, 1300), (1120, 1300), (1120, 1990), (-40, 1990)]), (.55, .58, .74), alpha=.6, blur=60, clip=rast(top).full())
        tp.stroke([(-40, 1154), (1120, 1154)], 5, 5, mix(TABLE, "#fff0d0", .5), alpha=.6, taper=(0, 0))
        table_things(tp, Lb, seed=38, x_tumbler=920, y_tumbler=1860, plate_at=(150, 1820))
        src = (680, 300)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, win=wb, k=1.1), src=src, win=wb)

    # --- 39: the counter, three-quarter from the table side; the window behind her
    def _kt_counter(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.3, -.5, .8)
        plaster(p, (-40, -40, 1120, 1000), seed=39)
        wb = (160, 110, 760, 560)
        window(p, wb, tod, Lb, seed=39, mull=(3, 2))
        tiles(p, (-40, 620, 1120, 1000), size=60, seed=39, lit=(500, 700, 360, 160))
        shelf(p, 800, 1120, 380, Lb, seed=39, s=.85)
        worktop(cp, ((-40, 990), (1120, 990)), ((-60, 1080), (1140, 1080)), Lb, seed=39)
        counter_front(cp, (-40, 1080, 1120, 1980), Lb, seed=39, doors=3, top_h=44, towel=200)
        src = (460, 300)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, win=wb, k=1.1 if tod == "bright" else 1.0), src=src, win=wb)

    # --- 40: the stove side, pre-dawn: the dark blue window and the clock behind her; the stove's orange from below-front
    def _kt_stove(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (.2, -.5, .8)
        plaster(p, (-40, -40, 1120, 1000), seed=40, dark=.25)
        wb = (520, 120, 1010, 600)
        window(p, wb, tod, Lb, seed=40, mull=(2, 2), frame="#c8c2b4", plant=False, grille=True)
        clock(p, 210, 330, 105, Lb, hour=4.95, dark=.25)
        tiles(p, (-40, 660, 1120, 1060), size=60, seed=40)
        worktop(cp, ((-40, 1050), (1120, 1050)), ((-60, 1120), (1140, 1120)), Lb, seed=40)
        counter_front(cp, (-40, 1120, 1120, 1980), Lb, seed=40, doors=3, top_h=44, dark=.05, towel=880)
        for q in (p, cp, tp): q.rgb *= np.array([.62, .66, .86], np.float32)          # pre-dawn: the room is blue but for the stove
        src = (760, 330)
        stove_glow = [(560, 1080, 520, (1, .55, .22), .55, 1.3), (560, 1100, 160, (1, .8, .5), .4, 1.6)]
        L = self._L(tod, src, extra=stove_glow, k=.8, rays=False, haze=(300, 1200))
        L["vig"] = .26
        return dict(bg=p, counter=cp, table=tp, L=L, src=src, win=wb)

    # --- 44: low across the night counter; the dark window, one warm under-cabinet strip behind the stack
    def _kt_night_counter(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.2, -.5, .8)
        plaster(p, (-40, -40, 1120, 1000), seed=44, dark=.3)
        wb = (80, 90, 560, 520)
        window(p, wb, "night", Lb, seed=44, mull=(2, 2), plant=True)
        # an upper cabinet at the right with the warm light strip under it
        cab = poly([(600, -40), (1120, -40), (1120, 560), (600, 560)])
        form(p, cab, CAB, light=Lb, shade=CAB_SH, core=None, grad=.4, ink=7, R=10)
        for (a, b) in ((620, 860), (880, 1110)):
            p.ink(poly([(a + 20, 0), (b - 20, 0), (b - 20, 530), (a + 20, 530)]), 4, mix(CAB_SH, "#000000", .5), alpha=.7)
        p.stroke([(600, 566), (1120, 566)], 14, 14, "#fff0c0", taper=(0, 0))
        tiles(p, (-40, 580, 1120, 1060), size=60, seed=44, lit=(860, 640, 360, 120))
        worktop(cp, ((-40, 1050), (1120, 1050)), ((-60, 1120), (1140, 1120)), Lb, seed=44)
        counter_front(cp, (-40, 1120, 1120, 1980), Lb, seed=44, doors=3, top_h=44, dark=.05, towel=760)
        cp.add(ellipse(820, 1180, 520, 240), "#ffb870", alpha=.35, blur=80)
        for q in (p, cp, tp): q.rgb *= np.array([.6, .66, .9], np.float32)
        src = (860, 580)
        strip = [(860, 600, 520, (1, .72, .4), .55, 1.3), (860, 590, 140, (1, .9, .7), .45, 1.6), (320, 300, 380, (.5, .6, 1.0), .2, 1.4)]
        L = self._L(tod, src, extra=strip, k=.0, rays=False, haze=(400, 1200))
        L["glow"] = strip; L["vig"] = .26
        return dict(bg=p, counter=cp, table=tp, L=L, src=src, win=wb)

    # --- 45: high over the table from the mother's side: the table fills the frame, the son at the far end, the window behind him
    def _kt_tiers_high(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.2, -.7, .6)
        plaster(p, (-40, -40, 1120, 600), seed=45, dark=.1)
        wb = (560, -40, 1040, 300)
        window(p, wb, tod, Lb, seed=45, mull=(2, 1), plant=False)
        tiles(p, (-40, 420, 1120, 560), size=50, seed=45)
        p.flat(poly([(-40, 556), (1120, 556), (1120, 600), (-40, 600)]), "#6a5a4a")
        top = poly([(-80, 600), (1160, 600), (1500, 1980), (-420, 1980)])
        planks(tp, top, (540, -600), -420, 1500, 1980, n=9, seed=451)
        tm = rast(top).full()
        tp.multiply(poly([(-80, 600), (1160, 600), (1160, 720), (-80, 720)]), (.7, .66, .72), alpha=.5, blur=30, clip=tm)
        src = (800, 120)
        L = self._L(tod, src, k=.9, rays=False, haze=(100, 700))
        return dict(bg=p, counter=cp, table=tp, L=L, src=src, win=wb)

    # --- 46: close on the son at eye level; the overcast window behind him
    def _kt_son_phone(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.3, -.5, .8)
        plaster(p, (-40, -40, 1120, 1300), seed=46)
        wb = (300, 40, 940, 640)
        window(p, wb, tod, Lb, seed=46, mull=(3, 2))
        tiles(p, (-40, 720, 1120, 1080), size=70, seed=46)
        shelf(p, -40, 260, 470, Lb, seed=46)
        worktop(cp, ((-40, 1060), (1120, 1060)), ((-40, 1130), (1120, 1130)), Lb, seed=46)
        counter_front(cp, (-40, 1130, 1120, 1980), Lb, seed=46, doors=3, top_h=36)
        top = poly([(-40, 1130), (1120, 1130), (1120, 1990), (-40, 1990)])
        planks(tp, top, (560, 680), -2600, 3700, 1990, n=20, seed=461)
        tp.multiply(poly([(-40, 1260), (1120, 1260), (1120, 1990), (-40, 1990)]), (.6, .64, .74), alpha=.55, blur=60, clip=rast(top).full())
        tp.stroke([(-40, 1134), (1120, 1134)], 5, 5, mix(TABLE, "#e8f0f0", .4), alpha=.5, taper=(0, 0))
        src = (620, 260)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, k=.9, rays=False), src=src, win=wb)

    # --- 47: extreme close on his eyes: only the window's soft light behind
    def _kt_eyes(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.3, -.5, .8)
        plaster(p, (-40, -40, 1120, 1980), seed=47)
        wb = (520, -60, 1160, 900)
        window(p, wb, tod, Lb, seed=47, mull=(2, 2), plant=False)
        src = (860, 300)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, k=.8, rays=False), src=src, win=wb)

    # --- 48: across the table at eye level; the doorway behind him (the mother in it), the window light from the hall
    def _kt_son_front(self, tod, **kw):
        p = Plane(); cp = Plane(); tp = Plane(); Lb = (-.3, -.5, .8)
        plaster(p, (-40, -40, 1120, 1000), seed=48)
        door = (600, 120, 940, 980)
        x0, y0, x1, y1 = door
        jamb = poly([(x0 - 40, y0 - 40), (x1 + 40, y0 - 40), (x1 + 40, y1), (x0 - 40, y1)])
        form(p, jamb, "#e8e2d4", light=Lb, shade="#8a8070", core=.1, ink=8, R=16)
        hall = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
        p.grad(hall, [(0, "#c8d0d0"), (.6, "#a8b4b6"), (1, "#7a8486")], (0, y0), (0, y1))
        hm = rast(hall).full()
        # the hall beyond: a far window of overcast light, a floor line
        p.flat(poly([(x0 + 90, y0 + 120), (x1 - 60, y0 + 120), (x1 - 60, y0 + 460), (x0 + 90, y0 + 460)]), "#e4eaea", clip=hm, blur=3)
        p.flat(poly([(x0, y1 - 160), (x1, y1 - 200), (x1, y1), (x0, y1)]), "#8a7a6a", clip=hm, blur=2)
        p.ink(hall, 6)
        shelf(p, 40, 520, 360, Lb, seed=48, s=.85)
        tiles(p, (-40, 600, 560, 960), size=58, seed=48)
        clock(p, 300, 170, 70, Lb, hour=8.3)
        # the near table runs out of the frame bottom (the son sits behind it); the near part in cool shadow
        top = poly([(-40, 990), (1120, 990), (1120, 1990), (-40, 1990)])
        planks(tp, top, (540, 560), -2600, 3700, 1990, n=22, seed=481)
        tm = rast(top).full()
        tp.multiply(poly([(-40, 1250), (1120, 1250), (1120, 1990), (-40, 1990)]), (.6, .64, .78), alpha=.55, blur=60, clip=tm)
        tp.stroke([(-40, 994), (1120, 994)], 5, 5, mix(TABLE, "#fff0d0", .5), alpha=.6, taper=(0, 0))
        src = (770, 400)
        return dict(bg=p, counter=cp, table=tp, L=self._L(tod, src, k=.9, rays=False), src=src, win=door)


KITCHEN = LessonKitchen()


def tumbler(p, x, y, s, L, rd=None, chai=True, ink=6):
    """a steel tumbler (of chai) standing at (x, y = its base), s its height"""
    w0, w1 = s * .62, s * .5
    body = poly([(x - w0 / 2, y - s), (x + w0 / 2, y - s), (x + w1 / 2, y), (x - w1 / 2, y)])
    p.multiply(ellipse(x + s * .08, y, s * .42, s * .1), (.5, .42, .45), alpha=.55, blur=s * .06)
    p.grad(body, [(0, STEEL_SH), (.25, STEEL_HI), (.4, STEEL), (.75, STEEL_SH), (1, mix(STEEL_SH, "#000000", .3))], (x - w0 / 2, 0), (x + w0 / 2, 0))
    p.ink(body, ink)
    p.flat(ellipse(x, y - s, w0 / 2, s * .09), mix(STEEL, "#ffffff", .2)); p.ink(ellipse(x, y - s, w0 / 2, s * .09), ink * .8)
    if chai: p.flat(ellipse(x, y - s + 4, w0 / 2 - 6, s * .07), "#b8803a")

def plate(p, x, y, rx, ry, L, rd=None, food="paratha", ink=6, seed=0):
    """a steel thali with a folded paratha and a spoon of pickle"""
    p.multiply(ellipse(x + rx * .05, y + ry * .2, rx * 1.05, ry * 1.05), (.5, .42, .45), alpha=.5, blur=rx * .05)
    form(p, ellipse(x, y, rx, ry), STEEL, light=L, shade=STEEL_SH, core=None, grad=.6, spec=(.5, 10), ink=ink, R=rx * .2)
    p.grad(ellipse(x, y + ry * .04, rx * .84, ry * .8), [(0, STEEL_SH), (.5, STEEL), (1, STEEL_HI)], (x, y - ry), (x, y + ry))
    if food == "paratha":
        r_ = np.random.default_rng(seed)
        par = spline([(x - rx * .55, y - ry * .1), (x - rx * .1, y - ry * .55), (x + rx * .45, y - ry * .3), (x + rx * .3, y + ry * .35), (x - rx * .4, y + ry * .35)], t=.8)
        pm = form(p, par, "#e0a050", light=L, shade="#9a5a1a", core=.1, grad=.6, ink=ink * .7, R=rx * .2).full()
        for _ in range(16):
            px, py = x + r_.uniform(-.45, .35) * rx, y + r_.uniform(-.4, .3) * ry
            p.flat(ellipse(px, py, r_.uniform(4, 10), r_.uniform(3, 6)), "#8a4a14", alpha=.6, clip=pm)
        form(p, ellipse(x + rx * .55, y + ry * .25, rx * .14, ry * .16), "#c84a1a", light=L, shade="#6a1a08", ink=ink * .5, R=6)

def table_things(p, L, seed=0, x_tumbler=880, y_tumbler=1820, plate_at=(170, 1790)):
    """the breakfast table's near things: a steel tumbler of chai and a thali with a paratha, big and soft in the foreground"""
    tumbler(p, x_tumbler, y_tumbler, 260, L)
    plate(p, plate_at[0], plate_at[1], 300, 120, L, seed=seed)


# ====================================================================================== THE MOTHER and THE SON (stand-ins on A's brief)
def mother_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=RIMC, strand=True):
    """low bun at the nape, centre parting, one loose strand at the temple, small gold studs"""
    bx, by, bz = K.on_ball(hx, hy, r * 1.0, 180, -28, yaw, pitch)
    bun = ellipse(bx, by + r * .05, r * .4, r * .34)
    if bz < .3:        # the bun behind the head (seen past the ear in a three-quarter)
        form(p, bun, M_HAIR, light=L, shade="#0e0608", core=.2, rim=rimc, rim_dir=rd, rim_px=6, spec=(.25, 16), ink=ink, R=r * .3)
        for k in range(3):
            p.stroke([(bx - r * .3 + k * r * .06, by - r * .1 + k * 5), (bx, by + r * .2), (bx + r * .3 - k * r * .06, by - r * .1 + k * 5)],
                     r * .025, 1.5, "#6a5058", alpha=.5, taper=(.3, .3))
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, M_HAIR, K.hair_region(42, 6, -50, 10, part=0), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.04,
                 locks=6, seed=21)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if strand:      # the loose strand: from the parting side of the temple down past the cheek
        sg = 1 if yaw <= 0 else -1
        a = K.on_ball(hx, hy, r * 1.03, sg * 44, 26, yaw, pitch); b = K.on_ball(hx, hy, r * 1.05, sg * 58, -6, yaw, pitch)
        c_ = K.on_ball(hx, hy, r * 1.06, sg * 52, -40, yaw, pitch)
        if a[2] > 0:
            p.stroke([a[:2], (b[0] - sg * r * .04, b[1]), c_[:2]], r * .05, r * .015, M_HAIR, taper=(.1, .7))
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r, sg * 96, -36, yaw, pitch)
        if z > -.05: form(p, ellipse(x, y + r * .06, r * .045, r * .045), "#e8b84a", light=L, shade="#8a6020", spec=(.6, 6), ink=2, R=3)

def son_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=RIMC, buds=True):
    """messy dark hair: a cap of hair with a broken fringe and three tufts that stick up; white wired earbuds in"""
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, S_HAIR, K.hair_region(36, 14, -30, 18), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.08,
                 quiff=None, locks=8, seed=41)
    for k, (lon, lat, ang, ln) in enumerate(((-34, 70, -62, .2), (4, 80, -20, .22), (36, 68, 40, .18), (-14, 48, -78, .2), (20, 50, 70, .16))):
        bx, by, bz = K.on_ball(hx, hy, r * 1.06, lon, lat, yaw, pitch)
        if bz < -.3: continue
        a = math.radians(ang); d = np.array([math.sin(a), -math.cos(a)]); n = np.array([-d[1], d[0]])
        base = np.array([bx, by + r * .05]); tip = base + d * r * ln
        lock = spline([tuple(base - n * r * .12), tuple(base + d * r * ln * .5 - n * r * .06), tuple(tip), tuple(base + d * r * ln * .4 + n * r * .07),
                       tuple(base + n * r * .12)], t=.75)
        form(p, lock, S_HAIR, light=L, shade="#060204", core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.15, 14), ink=ink * .75, R=r * .08)
    K.paint_hair(p, hx, hy, r, yaw, pitch, S_HAIR, lambda lo, la: K.hair_region(36, 14, -30, 18)(lo, la) * D.smoothstep(46, 52, la), L,
                 rim=rimc, rim_dir=rd, ink=0, vol=1.08, quiff=None, locks=0, seed=41)
    for lon, ln, ang in ((-24, .2, 12), (-8, .24, -6), (8, .22, 10), (22, .18, -10)):     # a broken fringe: short locks over the brow
        a0 = K.on_ball(hx, hy, r * 1.06, lon, 40, yaw, pitch); a1 = K.on_ball(hx, hy, r * 1.02, lon + ang * .4, 40 - ln * 60, yaw, pitch)
        if a0[2] < .2: continue
        d = np.array(a1[:2]) - np.array(a0[:2]); n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        b = np.array(a0[:2]); t = np.array(a1[:2])
        lock = spline([tuple(b - n * r * .09), tuple((b + t) / 2 - n * r * .05), tuple(t), tuple((b + t) / 2 + n * r * .06), tuple(b + n * r * .09)], t=.7)
        form(p, lock, S_HAIR, light=L, shade="#060204", core=.1, rim=rimc, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .06)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    out = []
    if buds:
        for sg in (-1, 1):
            x, y, z = K.on_ball(hx, hy, r * 1.01, sg * 92, -12, yaw, pitch)
            if z > -.2:
                form(p, ellipse(x, y, r * .075, r * .085), PAL["earbuds"], light=L, shade="#9a9690", spec=(.5, 6), ink=max(3, ink * .4), R=6)
                out.append((x, y + r * .08))
    return out

def _torso(p, hx, hy, r, col, shd, L, rd, rimc, ink=12, bottom=6.0, w=1.0, lat=1, hunch=0.0, lean=0.0):
    k = r * w; o = r * .12 * lat; up = r * .4 * hunch
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8 - up * .6), (hx - k * 1.12 + o * .5, hy + r * 1.05 - up), (hx - k * 1.28 + o, hy + r * 1.7 - up * .4),
                  (hx - k * 1.16 + o + lean, hy + r * bottom), (hx + k * 1.2 + o + lean, hy + r * bottom), (hx + k * 1.32 + o, hy + r * 1.7 - up * .4),
                  (hx + k * 1.12 + o * .5, hy + r * 1.05 - up), (hx + r * .5 + lean * .2, hy + r * .82 - up * .6)], t=.8)
    bm = form(p, tor, col, light=L, shade=shd, core=.1, grad=.8, bounce="#7a6a6a", rim=rimc, rim_dir=rd, rim_px=12, ink=ink, ao=.6, ao_r=24, R=260).full()
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=12, r=(40, 120), a=.22, seed=int(hx) % 97)
    return bm, up

def mother(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc=RIMC, ink=12, bottom=None, apron=False, head=True, hunch=0.0, lean=0.0,
           head_dx=0.0, head_dy=0.0, w=1.0, strand=True):
    """the mother chest-up: teal kurta (a round neck with a slit and a woven trim, small buttons), the oatmeal apron from 39"""
    bottom = bottom or bot(hy, r)
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    bm, up = _torso(p, hx, hy, r, TEAL, TEAL_SH, L, rd, rimc, ink, bottom, w, lat, hunch, lean)
    ny = hy + r * .86 - up * .5
    # a soft dupatta-free kurta: round neck with trim, a short slit, trim dots; a printed small pattern (block-print buti)
    nk = spline([(fx - r * .42, ny - r * .02), (fx, ny + r * .32), (fx + r * .42, ny - r * .02), (fx, ny + r * .1)], t=.6)
    form(p, nk, SKIN, light=L, shade=SKIN_SH, core=.2, ink=5, R=10, clip=bm)
    p.stroke([(fx - r * .46, ny - r * .02), (fx, ny + r * .36), (fx + r * .46, ny - r * .02)], r * .07, r * .07, "#e8c45a", clip=bm, taper=(.1, .1))
    p.stroke([(fx, ny + r * .36), (fx + lat * 2, ny + r * .95)], r * .045, r * .045, "#e8c45a", clip=bm, taper=(0, 0))
    r_ = np.random.default_rng(7)
    for _ in range(int(60 * w)):
        x, y = hx + r_.uniform(-1.4, 1.4) * r, hy + r * r_.uniform(1.2, bottom)
        p.flat(ellipse(x, y, r * .035, r * .035), mix(TEAL, "#f0e0b0", .45), alpha=.55, clip=bm)
    K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.1), (hx - r * .6, hy + r * 2.8)], [(hx + r * .9, hy + r * 2.3), (hx + r * .5, hy + r * 3.0)],
                    [(hx - r * .5, hy + r * 3.6), (hx - r * .2, hy + r * 4.4)]], w=r * .22, dark="#041a1a", lit="#b0f0e8", a=.45, blur=10, light2=(1, -.3))
    if apron:
        bib = spline([(fx - r * .6, ny + r * .62), (fx + r * .6, ny + r * .62), (fx + r * .78, hy + r * 2.5), (fx + r * 1.05, hy + r * bottom),
                      (fx - r * 1.05, hy + r * bottom), (fx - r * .78, hy + r * 2.5)], t=.3)
        am = form(p, bib, APRON, light=L, shade=APRON_SH, core=.1, grad=.75, rim=rimc, rim_dir=rd, rim_px=6, ink=ink * .8, R=60, clip=bm).full()
        for sg in (-1, 1):
            p.stroke([(fx + sg * r * .52, ny + r * .66), (hx + sg * r * .48, ny - r * .02)], r * .09, r * .09, mix(APRON, "#3a2a10", .25), taper=(0, 0))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cv_ = ((np.sin(xx * 1.3) * np.sin(yy * 1.3)) * .5 + .5) * .08 * am
        p.multiply(Mask(cv_.astype(np.float32), 0, 0), (.7, .62, .5))
        p.stroke([(fx - r * .62, hy + r * 2.55), (fx + r * .62, hy + r * 2.55)], 3, 3, APRON_SH, alpha=.6, clip=am, taper=(0, 0))
        pk = poly([(fx - r * .5, hy + r * 2.9), (fx + r * .5, hy + r * 2.88), (fx + r * .48, hy + r * 3.5), (fx - r * .48, hy + r * 3.52)])
        form(p, pk, mix(APRON, "#000000", .04), light=L, shade=APRON_SH, ink=5, R=8, clip=am)
        p.multiply(ellipse(fx - r * .3, hy + r * 3.2, r * .2, r * .12), (.75, .6, .5), alpha=.4, blur=8, clip=am)     # a turmeric smudge
        K.folds(p, am, [[(fx - r * .4, hy + r * 3.8), (fx - r * .25, hy + r * 4.6)], [(fx + r * .5, hy + r * 3.7), (fx + r * .3, hy + r * 4.5)]],
                w=r * .22, dark="#3a2a10", lit="#fff6d8", a=.4, blur=10, light2=(1, -.3))
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.7, r * 1.6), (.66, .6, .66), alpha=.5, blur=r * .5, clip=bm)
    if head: mother_head(p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc, strand=strand)
    sh_l = (hx - r * 1.05 + r * .06 * lat, hy + r * 1.3 - up * .8); sh_r = (hx + r * 1.1 + r * .06 * lat, hy + r * 1.3 - up * .8)
    return dict(bm=bm, fx=fx, sh_l=sh_l, sh_r=sh_r, ny=ny)

def son(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc=RIMC, ink=12, bottom=None, head=True, hunch=0.0, lean=0.0, head_dx=0.0, head_dy=0.0,
        w=1.0, buds=True):
    """the son chest-up: grey hoodie (hood bunched behind the neck, white drawstrings, kangaroo pocket), the white earbud wire"""
    bottom = bottom or bot(hy, r)
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    up = r * .4 * hunch
    form(p, ellipse(hx - lat * r * .22, hy + r * .76 - up * .5, r * 1.06, r * .44, -6 * lat), mix(HOOD, "#2a2a30", .12), light=L, shade=HOOD_SH,
         core=.15, rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=40)
    bm, up = _torso(p, hx, hy, r, HOOD, HOOD_SH, L, rd, rimc, ink, bottom, w, lat, hunch, lean)
    ny = hy + r * .86 - up * .5
    tee = spline([(fx - r * .4, ny), (fx, ny + r * .26), (fx + r * .4, ny), (fx + r * .3, ny - r * .08), (fx - r * .3, ny - r * .08)], t=.6)
    form(p, tee, "#2a3a5a", light=L, shade="#121a2a", core=.15, ink=6, R=12, clip=bm)
    p.stroke([(hx - r * .62, ny), (fx, ny + r * .2), (hx + r * .7, ny + r * .04)], r * .1, r * .1, mix(HOOD, "#1a1a20", .3), clip=bm, taper=(.2, .2))
    for sg, x in [(-1, fx - r * .2), (1, fx + r * .2)]:
        p.stroke([(x, ny + r * .14), (x + sg * 4, ny + r * .64), (x + sg * 8, ny + r * 1.1)], r * .05, r * .045, "#f2f0ea", clip=bm, taper=(0, 0))
        form(p, ellipse(x + sg * 8, ny + r * 1.15, r * .04, r * .065), "#c8c0b0", light=L, shade="#6a6460", spec=(.5, 4), ink=3, R=4, clip=bm)
    pk = spline([(fx - r * .85, hy + r * 3.0), (fx + r * .85, hy + r * 2.95), (fx + r * 1.05, hy + r * 3.75), (fx - r * 1.0, hy + r * 3.8)], t=.3)
    form(p, pk, mix(HOOD, "#000000", .05), light=L, shade=HOOD_SH, core=.1, ink=7, R=30, clip=bm)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    tw = ((np.sin(xx * .9) * np.sin(yy * .9)) * .5 + .5) * .07 * bm
    p.multiply(Mask(tw.astype(np.float32), 0, 0), (.7, .7, .76))
    K.folds(p, bm, [[(hx - r * .9, hy + r * 1.8), (hx - r * .5, hy + r * 2.3)], [(hx + r * .1, hy + r * 2.3), (hx + r * .45, hy + r * 2.65)],
                    [(hx - r * 1.1, hy + r * 3.9), (hx - r * .7, hy + r * 4.2)], [(hx + r * .2, hy + r * 4.4), (hx + r * .6, hy + r * 4.8)]],
            w=r * .2, dark="#0a0a14", lit="#e8eaf0", a=.45, blur=10, light2=(1, -.3))
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.7, r * 1.6), (.66, .62, .7), alpha=.5, blur=r * .5, clip=bm)
    ears = []
    if head:
        ears = son_head(p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc, buds=buds)
        for (x, y) in ears:     # the wires down to the chest
            p.stroke([(x, y), (x + (fx - x) * .3, y + r * .5), (fx + (x - fx) * .2, ny + r * .9)], max(2.5, r * .02), max(2.5, r * .02), "#f4f2ee", taper=(0, 0))
    sh_l = (hx - r * 1.05 + r * .06 * lat, hy + r * 1.3 - up * .8); sh_r = (hx + r * 1.1 + r * .06 * lat, hy + r * 1.3 - up * .8)
    return dict(bm=bm, fx=fx, sh_l=sh_l, sh_r=sh_r, ny=ny)

def arm(p, who, sh, hand, L, rd, r, rimc=RIMC, ink=12, bend=.35, roll=None, hr=None, w=None, hand_on=True):
    col = TEAL if who == "mother" else HOOD
    return K.arm(p, sh, hand, col, L, hr or r * .3, rim=rimc, rim_dir=rd, ink=ink, w=w, bend=bend, roll=roll)

def ball(p, x, y, hr, L, rd, rimc=RIMC, ink=10):
    return form(p, ellipse(x, y, hr, hr * .97), SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=hr)


# ====================================================================================== props
def phone(p, x, y, w, ang, L, rd, glow=1.0, face_down=False, ink=6):
    """the phone: a dark rounded slab; the screen a blank cool glow (never UI). (x, y) its centre, w its width, ang degrees"""
    h = w * 2.0; a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    def P(u, v): return (x + u * c - v * s, y + u * s + v * c)
    body = spline([P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)], t=.25)
    form(p, body, "#22242c", light=L, shade="#0a0a10", core=.1, spec=(.4, 10), ink=ink, R=w * .2, rim=RIMC, rim_dir=rd, rim_px=3)
    if not face_down:
        scr = spline([P(-w * .42, -h * .45), P(w * .42, -h * .45), P(w * .42, h * .45), P(-w * .42, h * .45)], t=.2)
        p.grad(scr, [(0, mix(PAL["phone_glow"], "#ffffff", .3 * glow)), (1, mix(PAL["phone_glow"], "#6a8ab0", .4))], P(0, -h / 2), P(0, h / 2))
        p.add(poly([P(-w * .42, -h * .45), P(-w * .1, -h * .45), P(-w * .42, 0)]), "#ffffff", alpha=.25 * glow)
    return P(0, 0)

def steel_cyl(p, cx, ytop, w, h, L, rd, rimc=RIMC, ink=6, col=STEEL, hi=STEEL_HI, sh=STEEL_SH, ry=None, dark=0.0):
    """a polished steel cylinder side seen a little from above (top ellipse ry), with the vertical streaks of a mirror finish"""
    ry = ry if ry is not None else w * .16
    pts = [(cx - w / 2, ytop), (cx + w / 2, ytop)] + [(cx + w / 2 * math.cos(t), ytop + h + ry * math.sin(t)) for t in np.linspace(0, math.pi, 24)]
    side = poly(pts)
    c_ = lambda k: mix(col, "#1a2030", dark * k)
    p.grad(side, [(0, c_(1)), (.08, mix(sh, "#000000", .1)), (.22, mix(col, hi, .7)), (.3, hi), (.42, col), (.62, mix(sh, col, .4)), (.78, mix(col, hi, .4)),
                  (.9, sh), (1, mix(sh, "#000000", .3))], (cx - w / 2, 0), (cx + w / 2, 0))
    m = rast(side).full()
    p.add(poly([(cx + w * .34, ytop), (cx + w * .38, ytop), (cx + w * .38, ytop + h), (cx + w * .34, ytop + h)]), rimc, alpha=.6, blur=2, clip=m)
    p.multiply(poly([(cx - w / 2, ytop + h * .7), (cx + w / 2, ytop + h * .7), (cx + w / 2, ytop + h + ry), (cx - w / 2, ytop + h + ry)]), (.7, .7, .78), alpha=.4, blur=6, clip=m)
    if dark: p.multiply(side, (.6, .62, .75), alpha=dark)
    p.ink(side, ink)
    return m

def tier_bead(p, cx, y, w, ry, ink=5):
    """the rolled rim where one tier sits in the next"""
    p.stroke([(cx + w / 2 * math.cos(t), y + ry * math.sin(t)) for t in np.linspace(0, math.pi, 30)], 9, 9, STEEL_HI, alpha=.9, taper=(.1, .1))
    p.stroke([(cx + w / 2 * math.cos(t), y + ry * math.sin(t) + 5) for t in np.linspace(0, math.pi, 30)], ink * .8, ink * .8, INK, alpha=.9, taper=(.1, .1))

def tiffin(p, cx, ybase, w, tiers, L, rd, rimc=RIMC, ink=6, lid=True, handle=True, top_open=None, top_empty=False, dark=0.0, th=None):
    """the steel tiffin, stacked: `tiers` tiers from the bottom (ybase = the bottom tier's lowest point), each th tall; a domed lid,
    the two side clamp bars and the carry handle. top_open: a kind to show in the open top tier (no lid). Returns the lid's top point."""
    th = th or (w * .62 if tiers == 1 else w * .42); ry = w * .16
    ytop = ybase - ry - th * tiers
    p.multiply(ellipse(cx + w * .06, ybase, w * .62, ry * 1.2), (.5, .42, .45), alpha=.6, blur=w * .06)     # the contact shadow
    for k in range(tiers):        # bottom tier first (the higher ones overlap the bead)
        yt = ybase - ry - th * (k + 1)
        steel_cyl(p, cx, yt, w, th, L, rd, rimc, ink=ink, ry=ry, dark=dark)
        if k: tier_bead(p, cx, yt + th, w, ry, ink)
    if top_open is not None or not lid:
        inner(p, cx, ytop, w / 2, ry, top_open or "empty", L, rd)
    elif lid:
        dome = spline([(cx - w / 2 - 4, ytop), (cx - w * .32, ytop - ry * 1.05), (cx, ytop - ry * 1.25), (cx + w * .32, ytop - ry * 1.05), (cx + w / 2 + 4, ytop),
                       (cx, ytop + ry)], t=.8)
        form(p, dome, STEEL, light=L, shade=STEEL_SH, core=.1, grad=.7, spec=(.8, 12), rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=w * .3)
        form(p, ellipse(cx, ytop - ry * 1.2, w * .06, ry * .3), STEEL_HI, light=L, shade=STEEL_SH, spec=(.8, 8), ink=ink * .7, R=6)
        tier_bead(p, cx, ytop, w, ry, ink)
    if handle and lid and top_open is None:
        top = ytop - ry * 1.4 - w * .26
        for sg in (-1, 1):       # the clamp bars up the sides
            x = cx + sg * (w / 2 + w * .04)
            p.stroke([(x, ybase - ry - th * .4), (x, top + w * .1)], max(10, w * .06), max(10, w * .06), STEEL_SH, taper=(0, 0))
            p.stroke([(x - sg * 2, ybase - ry - th * .4), (x - sg * 2, top + w * .1)], w * .02, w * .02, STEEL_HI, alpha=.8, taper=(0, 0))
            p.ink(poly([(x - w * .025, ybase - ry - th * .4), (x + w * .025, ybase - ry - th * .4), (x + w * .025, top + w * .1), (x - w * .025, top + w * .1)]), ink * .6)
        hd = [(cx - w / 2 - w * .04, top + w * .1), (cx - w * .3, top - w * .06), (cx + w * .3, top - w * .06), (cx + w / 2 + w * .04, top + w * .1)]
        p.stroke(hd, max(12, w * .07), max(12, w * .07), STEEL_SH, taper=(0, 0)); p.stroke(hd, max(6, w * .035), max(6, w * .035), STEEL_HI, alpha=.9, taper=(0, 0))
        p.ink(D.taper_poly(hd, max(12, w * .07), max(12, w * .07), taper=(0, 0)), ink * .6)
        return (cx, top - w * .06)
    return (cx, ytop - ry * 2)

CONTENTS = ("rice", "dal", "carrot", "heart", "empty", "sabzi")
def inner(p, cx, cy, rx, ry, kind, L, rd, seed=0, steam=False):
    """an open tier seen from above: the rim, the inner wall in shade, and its food"""
    form(p, ellipse(cx, cy, rx + 6, ry + 4), STEEL_HI, light=L, shade=STEEL_SH, core=None, grad=.5, spec=(.5, 8), ink=5, R=6)
    p.grad(ellipse(cx, cy + 2, rx - 4, ry - 3), [(0, "#4a525c"), (.35, STEEL), (1, STEEL_HI)], (cx, cy - ry), (cx, cy + ry))
    im = rast(ellipse(cx, cy + 2, rx - 4, ry - 3)).full()
    fy = cy + ry * .18; frx, fry = rx * .86, ry * .74
    r_ = np.random.default_rng(seed + hash(kind) % 100)
    if kind == "empty":
        p.flat(ellipse(cx, cy + ry * .22, rx * .8, ry * .66), mix(STEEL, "#ffffff", .25), clip=im)
        p.add(ellipse(cx - rx * .3, cy + ry * .1, rx * .35, ry * .12, -12), "#ffffff", alpha=.7, blur=4, clip=im)
        p.add(ellipse(cx + rx * .25, cy + ry * .4, rx * .2, ry * .06, -8), "#ffffff", alpha=.5, blur=3, clip=im)
        p.ink(ellipse(cx, cy + ry * .22, rx * .8, ry * .66), 2.5, alpha=.5)
        return im
    fm = rast(ellipse(cx, fy, frx, fry)).full()
    if kind == "rice":
        form(p, ellipse(cx, fy - ry * .1, frx, fry), "#f6f0e2", light=L, shade="#c8b8a0", core=None, grad=.7, ink=0, R=rx * .4, clip=im)
        for _ in range(int(rx * 1.6)):
            x, y = cx + r_.uniform(-1, 1) * frx * .9, fy + r_.uniform(-1, 1) * fry * .8
            if (x - cx) ** 2 / frx ** 2 + (y - fy) ** 2 / fry ** 2 > .8: continue
            a = r_.uniform(0, 180); p.flat(ellipse(x, y, rx * .05, rx * .022, a), "#fffaf0", clip=im); p.ink(ellipse(x, y, rx * .05, rx * .022, a), 1.2, "#b8a890", alpha=.6)
        form(p, ellipse(cx + rx * .3, fy - ry * .2, rx * .12, ry * .1), "#e8b83a", light=L, shade="#8a6010", ink=2, R=4, clip=im)    # a pickle
    elif kind == "dal":
        p.grad(ellipse(cx, fy, frx, fry), [(0, "#c87a1a"), (.5, "#e8a83a"), (1, "#f0c050")], (cx, fy - fry), (cx, fy + fry))
        p.ink(ellipse(cx, fy, frx * .7, fry * .7), 2.5, "#a85a10", alpha=.4)
        for _ in range(int(rx * .5)):
            x, y = cx + r_.uniform(-1, 1) * frx * .8, fy + r_.uniform(-1, 1) * fry * .7
            p.flat(ellipse(x, y, 3, 3), "#2a1a10", alpha=.85, clip=fm)
        for _ in range(6):
            x, y = cx + r_.uniform(-.6, .6) * frx, fy + r_.uniform(-.6, .6) * fry
            p.flat(ellipse(x, y, rx * .07, rx * .04, r_.uniform(0, 180)), "#3a8a2a", clip=fm)
        p.add(ellipse(cx - rx * .25, fy - fry * .3, rx * .3, ry * .1), "#fff0c0", alpha=.5, blur=4, clip=fm)
    elif kind in ("carrot", "sabzi"):
        p.flat(ellipse(cx, fy, frx, fry), "#6a8a2a", clip=im)
        for _ in range(int(rx * .6)):       # peas and beans under
            x, y = cx + r_.uniform(-1, 1) * frx * .85, fy + r_.uniform(-1, 1) * fry * .75
            form(p, ellipse(x, y, rx * .06, rx * .055), "#8ab83a", light=L, shade="#3a5a10", core=None, ink=1.5, R=3, clip=fm)
        if kind == "carrot":
            for k in range(9):          # the carrot flowers: five-petal orange discs, a darker centre
                a = k / 9 * 6.283 + r_.uniform(-.3, .3); d = .55 if k else 0
                x, y = cx + math.cos(a) * frx * d, fy + math.sin(a) * fry * d
                fr = rx * .15
                petals = [(x + math.cos(t) * fr * (1 if j % 2 == 0 else .62), y + math.sin(t) * fr * .7 * (1 if j % 2 == 0 else .62))
                          for j, t in enumerate(np.linspace(0, 6.283, 11)[:-1])]
                form(p, spline(petals, t=.5), "#f07a22", light=L, shade="#a8400a", core=.1, ink=2, R=5, clip=im)
                p.flat(ellipse(x, y, fr * .25, fr * .18), "#c8500a", clip=im)
    elif kind == "heart":
        p.flat(ellipse(cx, fy, frx, fry), "#e8d0a8", clip=im)
        s_ = rx * .8
        def heart(dx, dy, s):
            pts = []
            for t in np.linspace(0, 6.283, 40):
                X = 16 * math.sin(t) ** 3; Y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
                pts.append((cx + dx + X / 17 * s, fy + dy + Y / 17 * s * (ry / rx) * 1.2))
            return poly(pts)
        form(p, heart(4, 6, s_), "#a86a2a", light=L, shade="#5a3010", core=None, ink=0, R=8, clip=im)
        hm_ = form(p, heart(0, 0, s_), "#e8a84a", light=L, shade="#a8601a", core=.1, grad=.6, ink=3, R=rx * .25, clip=im).full()
        for _ in range(14):
            x, y = cx + r_.uniform(-.6, .6) * s_, fy + r_.uniform(-.5, .4) * s_ * ry / rx
            p.flat(ellipse(x, y, r_.uniform(4, 9), r_.uniform(3, 6)), "#8a4a12", alpha=.7, clip=hm_)
        p.stroke([(cx - s_ * .4, fy - s_ * .05 * ry / rx), (cx + s_ * .3, fy + s_ * .1 * ry / rx)], 3, 2, "#c88030", alpha=.6, clip=hm_)
    p.multiply(Mask(np.clip(im - cv2.GaussianBlur(im, (0, 0), 8), 0, 1) * 1.6, 0, 0), (.5, .5, .58), alpha=.7)
    return im

def tier_open(p, cx, cy, w, kind, L, rd, h=None, seed=0, rimc=RIMC, ink=5):
    """one opened tier standing on the table, seen from a high camera: the side, then the open top with its food"""
    ry = w * .34; h = h if h is not None else w * .32
    p.multiply(ellipse(cx + w * .05, cy + h + ry * .3, w * .6, ry * 1.1), (.5, .42, .45), alpha=.5, blur=w * .06)
    steel_cyl(p, cx, cy, w, h, L, rd, rimc, ink=ink, ry=ry)
    inner(p, cx, cy, w / 2, ry, kind, L, rd, seed=seed)

def stove_pot(p, cx, ytop, s, L, rd, rimc=RIMC, flame=1.0, ink=7, dark=0.0):
    """a two-burner steel stove top edge and a dented aluminium pot on the near burner: the flame a blue-orange ring under it"""
    # stove body
    body = poly([(cx - s * 1.5, ytop + s * .62), (cx + s * 1.5, ytop + s * .62), (cx + s * 1.5, ytop + s * .9), (cx - s * 1.5, ytop + s * .9)])
    form(p, body, "#3a3a42", light=L, shade="#121218", core=None, grad=.4, spec=(.4, 8), ink=ink, R=10)
    for kx in (-.9, .9):
        form(p, ellipse(cx + s * kx, ytop + s * .78, s * .08, s * .08), "#1a1a20", light=L, shade="#000000", spec=(.4, 6), ink=3, R=4)
    top = poly([(cx - s * 1.45, ytop + s * .5), (cx + s * 1.45, ytop + s * .5), (cx + s * 1.5, ytop + s * .62), (cx - s * 1.5, ytop + s * .62)])
    form(p, top, "#5a5a62", light=L, shade="#1a1a20", core=None, ink=ink * .7, R=6)
    if flame:
        for k in range(10):
            x = cx - s * .45 + k * s * .1
            p.flat(ellipse(x, ytop + s * .5, s * .03, s * .07), "#6aa0ff", alpha=.9 * flame)
            p.flat(ellipse(x, ytop + s * .46, s * .02, s * .05), "#ffb050", alpha=.8 * flame)
    # the pot
    steel_cyl(p, cx, ytop, s * 1.0, s * .5, L, rd, rimc, ink=ink, col="#a8a8a8", hi="#e8e8e8", sh="#4a4a50", ry=s * .12, dark=dark)
    p.flat(ellipse(cx, ytop, s * .5, s * .12), "#c8a040")
    p.flat(ellipse(cx, ytop + 2, s * .44, s * .09), "#e8b84a")
    p.ink(ellipse(cx, ytop, s * .5, s * .12), ink * .7)
    for sg in (-1, 1):
        p.stroke([(cx + sg * s * .5, ytop + s * .12), (cx + sg * s * .72, ytop + s * .08)], s * .06, s * .06, "#2a2a30", taper=(0, 0))
    return (cx, ytop)

def spoon(p, x0, y0, x1, y1, L, rd, w=14, ink=5):
    """the stirring ladle: a steel handle from the hand (x0, y0) down into the pot (x1, y1)"""
    p.stroke([(x0, y0), (x1, y1)], w, w * .8, STEEL, taper=(0, 0))
    p.stroke([(x0 + 2, y0), (x1 + 2, y1)], w * .3, w * .2, STEEL_HI, alpha=.8, taper=(0, 0))
    p.ink(D.taper_poly([(x0, y0), (x1, y1)], w, w * .8, taper=(0, 0)), ink)
