"""shots_A.py - Artist A: fish_market shots 1-4 (the fish market morning and night, the counter, home) and 24 (the payoff at the bench).

Every shot = a few kept pictures (one per drawing state): a painted place + painted figures from build/fish_cast.py, the depthlight light
pass and ONE fixed grade per shot (measured on its reference state, clamped: black point <= .05), each layer finished over the bg and cut
to its own alpha, so small moves (breath, the shopper passing, the drop's flight, the swing of the bulb) are placed per frame. Dark and warm
things (the mustard hoodie, the kraft notebook, the dog, mum's cardigan) get their PAINTED colours mixed back inside their masks after the
grade (keep=). Drawings come from beats_full.json: st["actors"][id]["drawing"] -> "drawing_b" at blend >= .5 (on_screen()); eased moves
are drawn by blend (quantised states). The camera is the beats' own (scenelib.camera). grade.SHOT_FISH[shot] is None (baked here).
Preview: python3 build/shots_A.py still <global frame> [...]  -> work/A/f<frame>.png"""
import os, sys, math, json, hashlib, glob
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import fish_cast as G
from fish_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, LIN, HSPEC, PAL
import scenelib as SL

KP = G.Keeper(os.path.join(HERE, "cache_A"), "A1")
RIM = G.RIM

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}

def on_screen(st, aid, default):
    a = act(st, aid); d = a.get("drawing")
    if not d: return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return d

def pair(st, aid, default):
    a = act(st, aid); d = a.get("drawing") or default
    return d, a.get("drawing_b") or d, float(a.get("blend") or 0.0)

def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name); return default if v is None else float(v)

def ease(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def q(x, n): return round(max(0.0, min(1.0, x)) * n) / n

def overlay(st, oid):
    ov = st.get("overlays") or {}
    o = ov.get(oid) if isinstance(ov, dict) else None
    if not isinstance(o, dict) or not o.get("on", True): return None
    return o

def tag(c, st, oid, text, default_p=1.0):
    o = overlay(st, oid)
    if o is None and st.get("beats"): return
    p = float(o.get("p", 1.0)) if o else default_p
    G.source_tag(c, text, p)

def light_ch(st, name, default=0.0):
    v = (st.get("light") or {}).get(name); return default if v is None else float(v)

def blink(st, aid): return bool(act(st, aid).get("blink"))

# ====================================================================== cache, Shot, frame (the crow_resentment pattern)
_ARR = {}
def arr_cache(name, fn, *extra):
    key = hashlib.sha1((name + G._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

class Shot:
    """bg(): raw float rgb full frame. layers: name -> fn(state) -> list of Planes. L: light-pass dict (or fn). ref: {layer: state} the
    reference picture the ONE grade is measured on (clamped). keep: {layer: k} mixes the painted colours back in inside the layer's mask."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, occl="ref", chroma=.92, restore=None, keep=None, fixed=None, toe=None):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = n, bg, layers, L, ref, median, occl, chroma
        self.restore = restore or {}; self.keep = keep or {}; self.fixed = fixed; self.toe = toe
        self._bg = None; self._prm = None; self._occl = None
        self.src = G._deep_src(bg) + "".join(G._deep_src(f) for f in layers.values()) + repr(L if not callable(L) else G._deep_src(L))[:4000]
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn, self.src[:0])
        return self._bg
    def occl(self):
        if self.occlfn is None: return None
        if self._occl is None:
            if self.occlfn == "ref":
                def mk():
                    a = np.zeros((H, W), np.float32)
                    for nm, stt in self.ref.items():
                        for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                    return cv2.GaussianBlur(a, (0, 0), 6)
                self._occl = arr_cache("occl%s" % self.n, mk, hashlib.sha1(self.src.encode()).hexdigest(), repr(self.ref))
            else: self._occl = self.occlfn()
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            if self.fixed is not None: self._prm = list(self.fixed); return self._prm
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return G.grade_clamp(G.grade_params(G.light_pass(img, self.L_of(), self.occl()), self.median))
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return toe_curve(G.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma), self.toe)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm(), repr(self.toe))
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = G.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep:
                k = self.keep[nm]
                km = a
                if isinstance(k, tuple): k, kmask = k; km = np.clip(kmask(stt), 0, 1) * a
                fin = G.keep_mix(fin, img, km, keep=k, prm=self.prm())
            if nm in self.restore: fin = G.restore(fin, a, self.restore[nm])
            fin = toe_curve(fin, self.toe)
            return G.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.restore.get(nm)), repr(self.keep.get(nm) if not isinstance(self.keep.get(nm), tuple) else self.keep[nm][0]), repr(self.toe))

def toe_curve(img, toe):
    """part of the shot's ONE baked grade: a smooth toe on luminance below `knee` (f(1) = 1, f'(1) = 1, so no kink), pulling the ink and
    the deepest shadows down to deep, NEUTRAL darks (rgb scaled together, then the darkest pulled toward grey). toe = (knee, q0)."""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))            # a floor: deep, never pure black (luma ~9 at .036)
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .92          # neutralise the very darkest (warm ink went brown)
    out = out * (1 - n) + y[..., None] * n
    return np.clip(out, 0, 1).astype(np.float32)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0, blur=0.0):
    """G.put with an optional gaussian blur (the focus rack)"""
    if blur < .3: return G.put(c, item, dx, dy, alpha, scale, about, rot)
    img, (x0, y0) = item
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    pt = skia.Paint(Alphaf=alpha, ImageFilter=skia.ImageFilters.Blur(blur, blur))
    c.drawImage(img, x0 + dx, y0 + dy, LIN, pt)
    c.restore()

def frame(c, st, S, items, bg_blur=0.0):
    """the finished bg under the beats' camera, then items [(layer, state, dict(dx, dy, alpha, scale, about, rot, blur))] in order"""
    with SL.camera(c, st):
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
        if bg_blur > .3: c.drawImage(img, 0, 0, LIN, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bg_blur, bg_blur)))
        else: c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            put(c, S.layer(nm, stt), **kw)

def breath(f, amp=2.5, period=130.0, ph=0.0): return amp * math.sin(2 * math.pi * (f / period + ph))

def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); d /= (np.linalg.norm(d) + 1e-9); return (float(d[0]), float(d[1]))

def to_img(p_list, base):
    return D.compose([(p, {}) for p in p_list], base=base)


# ====================================================================== painters: tiles, ice, fish, awning (the market)
def tiles(p, box, size, col, grout="#e8f2f0", seed=0, persp=0.0, light_top=.12, gloss=.35, rows_y=None):
    """a wall of square glazed tiles: grout lines, each tile a touch different, a soft top-to-bottom fall, one gloss streak per tile"""
    x0, y0, x1, y1 = box
    r_ = np.random.default_rng(seed)
    p.flat(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), grout)
    clip = rast(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])).full()
    y = y0
    while y < y1:
        s = size * (1 + persp * (y - y0) / max(1, y1 - y0))
        x = x0 - (r_.uniform(0, s) if False else 0)
        while x < x1:
            v = r_.uniform(-.06, .06)
            t = (y - y0) / max(1, y1 - y0)
            c_ = mix(col, "#ffffff" if v > 0 else "#0a2a30", abs(v) + light_top * (1 - t) * .5)
            g = s * .045
            tile = poly([(x + g, y + g), (x + s - g, y + g), (x + s - g, y + s - g), (x + g, y + s - g)])
            p.flat(tile, c_, clip=clip)
            p.stroke([(x + s * .2, y + s * .2), (x + s * .45, y + s * .15)], s * .06, s * .03, "#ffffff", alpha=gloss * r_.uniform(.4, 1), clip=clip, taper=(.3, .3))
            p.stroke([(x + g, y + s - g), (x + s - g, y + s - g)], s * .04, s * .04, mix(col, "#000000", .3), alpha=.35, clip=clip, taper=(0, 0))
            x += s
        y += s

def ice(p, box, L, seed=0, s0=10, s1=36, n=900, base="#cfe4ea", lit="#ffffff", sh="#7fb2c4", ink=0, top_fade=True, dens=1.0):
    """crushed ice: a pale blue bed, then irregular chunks (bigger toward the bottom = nearer), each with a lit facet, a blue shadow facet and
    a dark crack line; glints. Never one flat white (flat gate)."""
    x0, y0, x1, y1 = box
    r_ = np.random.default_rng(seed)
    bed = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p.grad(bed, [(0, mix(base, sh, .25)), (1, base)], (0, y0), (0, y1))
    clip = rast(bed).full()
    G.mottle(p, clip, (int(x0), int(y0), int(x1), int(y1)), sh, n=14, r=(40, 140), a=.25, seed=seed)
    pts = []
    for _ in range(int(n * dens)):
        y = r_.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0)
        pts.append((r_.uniform(x0 - 20, x1 + 20), y, s0 + (s1 - s0) * t ** 1.3 * r_.uniform(.6, 1.2)))
    pts.sort(key=lambda q_: q_[1])
    for (x, y, s) in pts:
        k = int(r_.integers(5, 8)); a0 = r_.uniform(0, 6.28)
        vs = [(x + s * r_.uniform(.65, 1.1) * math.cos(a0 + j * 6.28 / k), y + s * .75 * r_.uniform(.65, 1.1) * math.sin(a0 + j * 6.28 / k)) for j in range(k)]
        ch_ = poly(vs)
        p.flat(ch_, mix(base, lit, r_.uniform(.2, .6)), clip=clip)
        # the shadow facet away from the light and a lit facet toward it
        sx, sy = -L[0], -L[1]
        p.flat(poly([vs[0], vs[1], vs[2], (x + sx * s * .25, y + sy * s * .25)]), mix(sh, base, r_.uniform(0, .4)), alpha=.75, clip=clip)
        p.flat(poly([vs[-1], vs[-2], (x - sx * s * .2, y - sy * s * .2)]), lit, alpha=r_.uniform(.5, .9), clip=clip)
        if s > 16: p.stroke([vs[0], (x, y), vs[k // 2]], max(1, s * .05), 1, "#5a8a9e", alpha=.5, clip=clip, taper=(.3, .3))
        if ink: p.ink(ch_, ink * (.5 + .5 * s / s1), "#3a5a6a", alpha=.55)
    for _ in range(int(n * .08 * dens)):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); g = r_.uniform(2, 5) * (1 + (y - y0) / max(1, y1 - y0))
        p.flat(ellipse(x, y, g, g), "#ffffff", alpha=.9, clip=clip)

FISH_SILVER, FISH_SH, FISH_BACK = PAL["market_fish"], "#5a6a7a", "#4a6a86"

def fish(p, x, y, ln, ang, L, rd=None, ink=8, flip=False, belly=PAL["market_fish_belly"], back=FISH_BACK, tail=0.0, eye_k=1.0, rim=RIM,
         kind="bream", sheen=1.0, closed=False):
    """a REAL fish in profile on ice (head at screen LEFT unless flip): a deep silver bream / snapper body with a coral belly, scales in rows,
    a lateral line, the gill cover, a spiny dorsal fin, pectoral + pelvic + anal fins, a forked tail (tail = -1..1 flex), and a big glassy eye
    with a crisp catchlight. Returns dict(eye, tail_tip, mask)."""
    s = -1 if flip else 1
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    deep = .36 if kind == "bream" else .26
    def P(u, v):    # u along the fish 0 (snout) .. 1 (tail tip), v across (- up, + down) in lengths
        lx, ly = (u - .5) * ln * s, v * ln
        return (x + lx * ca - ly * sa, y + lx * sa + ly * ca)
    def prof(u):
        t = min(u / .8, 1.0)
        return max(.035, math.sin(math.pi * t ** .72) ** .85) * deep / 2
    us = np.linspace(0, .8, 28)
    top = [P(u, -prof(u) * 1.0 + .01) for u in us]; bot = [P(u, prof(u) * 1.12 + .01) for u in us[::-1]]
    body = spline([P(-.005, .02)] + top + bot, t=.6)
    fl = tail * .06
    tl = spline([P(.78, -.03), P(.9, -.08 + fl), P(1.0, -.16 + fl * 1.4), P(.93, .0 + fl), P(1.0, .17 + fl * 1.4), P(.9, .09 + fl), P(.78, .04)], t=.45)
    dors = poly([P(.3, -prof(.3) + .02), P(.33, -prof(.3) - .07), P(.42, -prof(.42) - .08), P(.52, -prof(.52) - .065), P(.62, -prof(.62) - .05), P(.68, -prof(.68) + .01)])
    anal = poly([P(.55, prof(.55) * 1.1 - .01), P(.6, prof(.55) * 1.1 + .05), P(.7, prof(.7) * 1.1 + .03), P(.72, prof(.72) * 1.1 - .005)])
    pelv = poly([P(.3, prof(.3) * 1.1 - .01), P(.36, prof(.3) * 1.1 + .06), P(.4, prof(.4) * 1.1)])
    for fin in (dors, anal, pelv, tl):
        form(p, fin, "#9aa8b4", light=L, shade="#5a6a7a", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=ln * .03, alpha=.95)
    fm = rast(D.path_union(dors, anal, tl)).full()
    for k in range(8):   # fin rays
        u = .32 + k * .045
        p.stroke([P(u, -prof(u) + .015), P(u + .02, -prof(u) - .06)], max(1.5, ln * .004), 1, "#4a5866", alpha=.7, clip=fm, taper=(0, .5))
    for k in range(-3, 4):
        p.stroke([P(.8, k * .012), P(.97, k * .05 + fl)], max(1.5, ln * .004), 1, "#4a5866", alpha=.55, clip=fm, taper=(0, .3))
    m = form(p, body, FISH_SILVER, light=L, shade=FISH_SH, core=.05, grad=.9, rim=rim, rim_dir=rd, rim_px=max(3, ln * .01), ink=0, R=ln * .14,
             spec=(.3 * sheen, 10))
    bm = m.full()
    # the back darker blue-grey, the coral belly, scale rows, the lateral line
    p.stroke([P(u, -prof(u) * .7) for u in np.linspace(.08, .78, 10)], ln * .09, ln * .03, back, alpha=.55, clip=bm, blur=ln * .02, taper=(.1, .2))
    p.stroke([P(u, prof(u) * .75) for u in np.linspace(.1, .65, 10)], ln * .1, ln * .04, belly, alpha=.7, clip=bm, blur=ln * .025, taper=(.1, .3))
    for row in range(-3, 4):
        for k in range(14):
            u = .2 + k * .042 + (row % 2) * .021
            if u > .78: continue
            v = row * .03
            if abs(v) > prof(u) * .9: continue
            c0 = P(u, v); c1 = P(u + .018, v - .012); c2 = P(u + .018, v + .012)
            p.stroke([c1, (c0[0] + (c1[0] - c0[0]) * .1 + s * ln * .01 * ca, c0[1] + (c1[1] - c0[1]) * .1 + ln * .01 * sa), c2],
                     max(1.2, ln * .003), max(1.2, ln * .003), "#5a6a7a", alpha=.35, clip=bm, taper=(.3, .3))
    p.stroke([P(u, -prof(u) * .25) for u in np.linspace(.2, .78, 8)], max(1.5, ln * .004), max(1.5, ln * .004), "#3a4a5a", alpha=.5, clip=bm, taper=(.1, .2))
    p.stroke([P(u, -prof(u) * .45) for u in np.linspace(.15, .7, 8)], ln * .02, ln * .006, "#ffffff", alpha=.45 * sheen, clip=bm, blur=2, taper=(.2, .3))
    # gill cover arc, pectoral fin, mouth
    p.stroke([P(.2, -prof(.2) * .7), P(.235, 0), P(.2, prof(.2) * .8)], max(2, ln * .007), max(1.5, ln * .004), "#3a4450", alpha=.8, clip=bm, taper=(.2, .2))
    pec = poly([P(.25, .02), P(.36, .0 + .02), P(.34, .06), P(.26, .045)])
    form(p, pec, "#c8b8b0", light=L, shade="#7a6a68", core=.1, ink=ink * .5, R=ln * .02, alpha=.9)
    p.stroke([P(0, .015), P(.035, .02)], max(2, ln * .006), 1.5, "#3a2a30", alpha=.9, taper=(0, .4))
    p.ink(body, ink, INK_W)
    # the glassy eye
    ex, ey = P(.085, -.02); er = ln * .04 * eye_k
    p.flat(ellipse(ex, ey, er * 1.25, er * 1.25), "#c8c0a8", clip=bm)
    p.flat(ellipse(ex, ey, er, er), "#e8d8a0" if not closed else "#8a8a8a")
    p.flat(ellipse(ex + s * er * .06, ey + er * .04, er * .72, er * .72), "#0c0a10")
    p.flat(ellipse(ex - s * er * .28, ey - er * .32, er * .26, er * .2), "#ffffff")
    p.flat(ellipse(ex + s * er * .3, ey + er * .3, er * .1, er * .1), "#ffffff", alpha=.8)
    p.stroke([(ex - er * .7, ey + er * .55), (ex + er * .1, ey + er * .78)], er * .12, er * .05, "#7ab8d8", alpha=.6, taper=(.3, .3))
    p.ink(ellipse(ex, ey, er * 1.02, er * 1.02), max(2, ink * .5), INK_W)
    return dict(eye=(ex, ey), tail_tip=P(1.0, -.16 + fl * 1.4), mask=bm, head=P(.02, .0))

def awning(p, y_edge, stripes=("#2f8f96", "#f2ead8"), n=9, vanish=(540, -900), scallop=46, L=(-.3, -.4, .85), ink=8, dark=0.0):
    """a striped awning seen from below: stripes fanning toward a vanishing point above, a scalloped hem along y_edge"""
    vx, vy = vanish
    sw = W / n
    for i in range(-1, n + 1):
        xa, xb = i * sw, (i + 1) * sw
        col = stripes[i % 2]
        col = mix(col, "#000000", dark)
        top = poly([(vx + (xa - vx) * .0, vy), (xa, y_edge), (xb, y_edge)])
        p.flat(top, col)
    # scallops
    for i in range(int(W / scallop) + 2):
        cx = i * scallop
        idx = int(cx // sw)
        p.flat(ellipse(cx, y_edge, scallop * .52, scallop * .45), mix(stripes[idx % 2], "#000000", dark))
    clip = np.zeros((H, W), np.float32); clip[:int(y_edge + scallop * .5)] = 1
    p.grad(poly([(0, 0), (W, 0), (W, y_edge + 40), (0, y_edge + 40)]), [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0))], (0, 0), (0, 1)) if False else None
    p.multiply(poly([(0, 0), (W, 0), (W, y_edge + scallop), (0, y_edge + scallop)]), (.78, .74, .82), alpha=.5)
    p.stroke([(0, y_edge - scallop * .25), (W, y_edge - scallop * .25)], 4, 4, "#ffffff", alpha=.4, taper=(0, 0))
    edge = [(x, y_edge + scallop * .45 * abs(math.sin(math.pi * x / scallop))) for x in np.linspace(0, W, 120)]
    p.stroke(edge, ink, ink, INK_W, alpha=.8, taper=(0, 0))

def fuzzy_people(p, items, L, rd, ink=6):
    """far shoppers as soft simple figures (head + coat bean): items = [(x, y, r, col, yaw)]"""
    for (x, y, r, col, yaw) in items:
        bm, _, _ = G.torso(p, x, y, r, yaw, L, rd, col, G._sh(col), ink=ink, bottom=4.5, w=1.0)
        G.ball_head(p, x, y, r, yaw, 0, light=L, rim=RIM, rim_dir=rd, ink=ink, spec=HSPEC(mouth="smile"), face=r > 30)
        G.hair_front(p, x, y, r, yaw, 0, ("short", "bob", "crop")[int(x) % 3], ("#2a1a18", "#6a4a32", "#a8743a")[int(y) % 3], L, rd, ink=ink)

def lemon(p, x, y, r, ang, L, rd=None, ink=5):
    a = math.radians(ang)
    wedge = poly([(x + r * math.cos(a + t), y + r * .9 * math.sin(a + t)) for t in np.linspace(0, math.pi, 12)] + [(x, y)])
    form(p, wedge, "#f6d84a", light=L, shade="#c89a20", core=.1, rim=RIM, rim_dir=rd, rim_px=3, ink=ink, R=r * .3)
    for t in np.linspace(.3, 2.8, 5):
        p.stroke([(x, y), (x + r * .85 * math.cos(a + t), y + r * .8 * math.sin(a + t))], 2, 1, "#fff6c0", alpha=.8, taper=(0, .3))

def parsley(p, x, y, s, L, seed=0):
    r_ = np.random.default_rng(seed)
    for k in range(9):
        a = r_.uniform(0, 6.28); d = r_.uniform(0, s)
        form(p, ellipse(x + d * math.cos(a), y + d * .6 * math.sin(a), s * .35, s * .28), mix("#3a8a3a", "#7ac04a", r_.random()), light=L,
             shade="#1a4a1a", core=.1, ink=3, R=s * .2)


# ====================================================================== SHOTS 1 + 2: low across the ice; morning, then the same frame at night
HERO1 = (600, 560, 180)                 # head x, y, r
NB1 = dict(x=592, y=905, w=380, ang=-2.0)
SUN1 = (600, 300)
BULB2 = (520, 300); BULB2_TOP = (520, -40)
L1 = (-.32, -.3, .89)                    # the front fill (the sun is behind: it is the rim)
RD1 = (.12, -1.0)

def market_back(night=False):
    """the stall and the market beyond, seen from ice level: the bright open front with far stalls, tiled pillars, the striped awning,
    the fishmonger's back counter (morning) | the same at night (dark blue, a few lit windows across the way)"""
    p = Plane()
    if not night:
        p.grad(poly([(0, 0), (W, 0), (W, 1100), (0, 1100)]), [(0, "#fff4d8"), (.45, "#f6e2b8"), (1, "#b8d8d4")], (0, 120), (0, 1000))
        r_ = np.random.default_rng(3)
        q = Plane()
        for k in range(9):   # far stalls: canopies and counters in soft colours (shapes, no signs)
            x = 120 + k * 110 + r_.uniform(-20, 20); y = 470 + r_.uniform(-20, 20)
            colc = ("#e8846a", "#5ab0b4", "#f0c860", "#8ab878", "#d87a9a")[k % 5]
            q.flat(poly([(x - 70, y - 60), (x + 70, y - 60), (x + 80, y - 20), (x - 80, y - 20)]), colc)
            for j in range(4): q.flat(poly([(x - 70 + j * 35, y - 60), (x - 52 + j * 35, y - 60), (x - 48 + j * 35, y - 20), (x - 66 + j * 35, y - 20)]), "#fff6e8", alpha=.55)
            q.flat(poly([(x - 72, y - 20), (x + 72, y - 20), (x + 72, y + 120), (x - 72, y + 120)]), mix(colc, "#ffffff", .55))
            q.flat(poly([(x - 76, y + 40), (x + 76, y + 40), (x + 76, y + 60), (x - 76, y + 60)]), "#c8d8dc")
            q.flat(ellipse(x + r_.uniform(-40, 40), y + 30, 18, 18), "#f4ede6")       # far heads
        q.flat(poly([(0, 640), (W, 640), (W, 820), (0, 820)]), "#c8c0a8")
        for k in range(30):
            x = r_.uniform(0, W); q.flat(ellipse(x, 600 + r_.uniform(-30, 20), r_.uniform(10, 16), r_.uniform(10, 16)), "#f4ede6", alpha=.8)
        q.rgb = cv2.GaussianBlur(q.rgb, (0, 0), 7); q.a = cv2.GaussianBlur(q.a, (0, 0), 7)
        p = G.over(p, q)
        tiles(p, (0, 140, 230, 1110), 58, PAL["market_tile"], seed=1)
        tiles(p, (880, 140, W, 1110), 58, PAL["market_tile"], seed=2)
        for x in (230, 880):
            p.stroke([(x, 140), (x, 1110)], 14, 14, "#5a9a98", taper=(0, 0))
        # the back counter (the fishmonger's), steel, ice, small fish rows
        p.flat(poly([(820, 765), (W, 755), (W, 1110), (820, 1110)]), "#b8c8cc")
        ice(p, (820, 700, W, 770), L1, seed=9, s0=5, s1=10, n=160)
        for k in range(4): fish(p, 870 + k * 60, 735, 90, -25, L1, RD1, ink=3, flip=k % 2 == 1)
        p.stroke([(820, 768), (W, 758)], 8, 8, "#e8f4f6", taper=(0, 0))
        # hanging lamp and a hanging scale (shapes only)
        p.stroke([(140, 0), (140, 260)], 4, 4, "#3a3a40", taper=(0, 0))
        form(p, spline([(90, 260), (190, 260), (175, 300), (105, 300)], t=.3), "#2f7f86", light=L1, shade="#1a4a50", core=.1, ink=5, R=20)
        p.stroke([(960, 0), (960, 330)], 3, 3, "#3a3a40", taper=(0, 0))
        form(p, ellipse(960, 360, 34, 34), "#d8dcd8", light=L1, shade="#7a8a8a", core=.1, ink=5, R=20, spec=(.3, 12))
        awning(p, 175)
    else:
        p.grad(poly([(0, 0), (W, 0), (W, 1100), (0, 1100)]), [(0, "#0e1630"), (.5, "#1c2a4c"), (1, "#24344e")], (0, 0), (0, 1000))
        r_ = np.random.default_rng(3)
        q = Plane()
        for k in range(9):   # the shuttered stalls across the aisle, two lit windows above
            x = 120 + k * 110 + r_.uniform(-20, 20); y = 470 + r_.uniform(-20, 20)
            q.flat(poly([(x - 72, y - 60), (x + 72, y - 60), (x + 72, y + 120), (x - 72, y + 120)]), "#2a3a5a")
            for j in range(6): q.flat(poly([(x - 72, y - 50 + j * 26), (x + 72, y - 50 + j * 26), (x + 72, y - 46 + j * 26), (x - 72, y - 46 + j * 26)]), "#3a4a6a")
        for (x, y) in ((260, 300), (780, 260)):
            q.flat(poly([(x - 40, y - 50), (x + 40, y - 50), (x + 40, y + 50), (x - 40, y + 50)]), "#ffb860")
            q.flat(poly([(x - 2, y - 50), (x + 2, y - 50), (x + 2, y + 50), (x - 2, y + 50)]), "#5a3a2a")
        q.flat(poly([(0, 640), (W, 640), (W, 820), (0, 820)]), "#1a2238")
        q.rgb = cv2.GaussianBlur(q.rgb, (0, 0), 6); q.a = cv2.GaussianBlur(q.a, (0, 0), 6)
        p = G.over(p, q)
        tiles(p, (0, 140, 230, 1110), 58, "#2a4a66", grout="#4a6080", seed=1, gloss=.2)
        tiles(p, (880, 140, W, 1110), 58, "#2a4a66", grout="#4a6080", seed=2, gloss=.2)
        for x in (230, 880): p.stroke([(x, 140), (x, 1110)], 14, 14, "#1a2a40", taper=(0, 0))
        p.flat(poly([(820, 765), (W, 755), (W, 1110), (820, 1110)]), "#4a5a70")
        ice(p, (820, 700, W, 770), L1, seed=9, s0=5, s1=10, n=120, base="#5a7a96", lit="#8aa8c4", sh="#2a4466")
        p.stroke([(820, 768), (W, 758)], 8, 8, "#7a90a8", taper=(0, 0))
        awning(p, 175, stripes=("#1a3a4a", "#4a5a70"))
    return p

def shutter(p, x0, y_bot, L, rd, ink=9):
    """the corrugated roller shutter pulled half down from the top right: ridges, a bottom bar with a handle"""
    sh = poly([(x0, 0), (W + 10, 0), (W + 10, y_bot), (x0, y_bot + 12)])
    m = form(p, sh, "#5a6a84", light=L, shade="#2a3448", core=.1, grad=.6, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=60).full()
    for y in range(8, int(y_bot), 22):
        p.stroke([(x0, y + 2), (W + 10, y)], 9, 9, "#3a4660", alpha=.75, clip=m, taper=(0, 0))
        p.stroke([(x0, y + 10), (W + 10, y + 8)], 4, 4, "#8a9ab4", alpha=.5, clip=m, taper=(0, 0))
    bar = poly([(x0 - 4, y_bot - 22), (W + 10, y_bot - 26), (W + 10, y_bot + 2), (x0 - 4, y_bot + 12)])
    form(p, bar, "#7a8aa0", light=L, shade="#3a4458", core=.1, ink=ink * .8, R=10, spec=(.3, 12))
    hx = 892
    p.stroke([(hx - 40, y_bot - 4), (hx - 40, y_bot + 26), (hx + 40, y_bot + 24), (hx + 40, y_bot - 6)], 9, 9, "#2a2e38", taper=(0, 0))

def s12_bg(night):
    def mk():
        p = market_back(night)
        img = to_img([p], np.zeros((H, W, 3), np.float32))
        return cv2.GaussianBlur(img, (0, 0), 2.5)
    return mk
s1_bg = s12_bg(False); s2_bg = s12_bg(True)

def hero_statue(p, night=False):
    hx, hy, r = HERO1
    L = L1 if not night else (-.12, -.72, .68)
    rd = RD1 if not night else (-.25, -1.0)
    # elbows locked to his sides, both hands pressing the book flat: the sleeves go UNDER the book, the ball hands sit on its lower corners
    G.hero(p, hx, hy, r, -22, 4, HSPEC(eyes="open", lid=.08, brows="calm", mouth="flat", mouth_w=.7, look=(0, 0)), L, rd, ink=12,
           bottom=3.9, shrug=.75, w=1.05,
           arms=[dict(sh=(408, 712), hand=(418, 1020), bend=.1, hr=50), dict(sh=(792, 705), hand=(768, 1008), bend=-.1, hr=50)])
    G.notebook(p, G.nb_quad(NB1["x"], NB1["y"], NB1["w"], NB1["ang"], persp=(.02, 0)), L, rd, "clean")
    G.ball(p, 418, 1022, 50, L, rd); G.ball(p, 768, 1010, 50, L, rd)
    return p

def s12_hero(night):
    def fn(stt):
        return [hero_statue(Plane(), night)]
    return fn

def s1_monger(stt):
    p = Plane()
    hx, hy, r = 905, 612, 62
    L, rd = L1, RD1
    if stt == "lift":
        spec = HSPEC(eyes="happy", brows="up", mouth="laugh")
        a = G.fishmonger(p, hx, hy, r, -15, 0, spec, L, rd, ink=7, bottom=3.0,
                         arms=[dict(sh="left", hand=(850, 548), bend=-.3, hr=19), dict(sh="right", hand=(965, 540), bend=.3, hr=19, before_head=False)])
        fish(p, 905, 535, 165, -6, L, rd, ink=4, tail=.6)
    else:
        spec = HSPEC(eyes="happy", brows="calm", mouth="smile")
        a = G.fishmonger(p, hx, hy + 6, r, -25, 10, spec, L, rd, ink=7, bottom=3.0,
                         arms=[dict(sh="left", hand=(860, 745), bend=.2, hr=19), dict(sh="right", hand=(960, 748), bend=-.2, hr=19)])
        fish(p, 912, 748, 170, 2, L, rd, ink=4, tail=-.4)
        for k in range(6):   # splash ticks on the slap
            ang = math.radians(200 + k * 28)
            p.stroke([(912 + 95 * math.cos(ang), 760 + 40 * math.sin(ang)), (912 + 125 * math.cos(ang), 760 + 60 * math.sin(ang))], 4, 2, "#e8f6fa", alpha=.9)
    return [p]

def s1_crowd(stt):
    p = Plane()
    L, rd = L1, RD1
    if stt == "pass":
        fuzzy_people(p, [(300, 470, 34, "#c86a4a", 40), (380, 485, 30, "#4a6a9a", -30)], L, rd, ink=4)
    else:   # one shopper squeezing sideways along the aisle (moved by `pass`), arms tucked, a shopping bag
        G.person(p, "shopper2", 760, 455, 40, 75, 0, HSPEC(mouth="o", brows="up"), L, rd, ink=5, bottom=4.2, w=.85,
                 arms=[dict(sh="near", hand=(800, 560), bend=.25, hr=12, hold=lambda pp, h: pp.flat(poly([(h[0] - 14, h[1]), (h[0] + 14, h[1]), (h[0] + 18, h[1] + 40), (h[0] - 18, h[1] + 40)]), "#e8dcc0"))])
        fuzzy_people(p, [(330, 485, 30, "#4a6a9a", -30)], L, rd, ink=4)
    p.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 1.5); p.a = cv2.GaussianBlur(p.a, (0, 0), 1.5)
    return [p]

def s12_front(night):
    def fn(stt):
        p = Plane()
        L = L1 if not night else (-.12, -.6, .78)
        rd = RD1 if not night else (-.2, -1)
        base, lit, sh = ("#cfe4ea", "#ffffff", "#7fb2c4") if not night else ("#4a6a8e", "#8aa6c8", "#22385a")
        # the steel counter lip
        lip = poly([(-10, 1046), (W + 10, 1040), (W + 10, 1100), (-10, 1104)])
        form(p, lip, "#c8d4da" if not night else "#5a6a84", light=L, shade="#6a7a86" if not night else "#2a3448", core=.1, grad=.9, ink=8, R=30, spec=(.35, 10))
        p.stroke([(-10, 1052), (W + 10, 1046)], 6, 6, "#ffffff" if not night else "#c8d0e8", alpha=.8, taper=(0, 0))
        if night:   # the night ice is calmer: its own plane, lower contrast, softened (it read as a harsh mosaic)
            pi = Plane()
            ice(pi, (-10, 1098, W + 10, H + 10), L, seed=4, s0=14, s1=70, n=1300, base=base, lit="#7a96ba", sh="#34486a", ink=1.5)
            pi.rgb = cv2.GaussianBlur(pi.rgb, (0, 0), 2.2); pi.a = cv2.GaussianBlur(pi.a, (0, 0), 1.0)
            pre = [pi]
        else:
            ice(p, (-10, 1098, W + 10, H + 10), L, seed=4, s0=14, s1=70, n=1300, base=base, lit=lit, sh=sh, ink=3)
            pre = []
        # the near fish across the tray, glassy eye to the lens; the rows below the band
        if not night:
            fish(p, 735, 1570, 520, 9, L, rd, ink=8, flip=True, tail=.2)
            fish(p, 360, 1760, 560, -6, L, rd, ink=8, tail=-.2)
            for (x, y, r, a) in ((560, 1500, 46, 200), (930, 1780, 54, 170), (150, 1560, 48, 210)): lemon(p, x, y, r, a, L, rd)
            parsley(p, 620, 1690, 60, L, 1); parsley(p, 120, 1880, 70, L, 2); parsley(p, 960, 1500, 50, L, 3)
            ice(p, (-10, 1835, W + 10, H + 10), L, seed=7, s0=40, s1=90, n=80, base=base, lit=lit, sh=sh, ink=4)
        else:
            fish(p, 700, 1600, 480, 12, L, rd, ink=8, flip=True, tail=.1, sheen=.6)
        fish(p, 470, 1182, 640, -3, L, rd, ink=9, kind="snapper", eye_k=1.4, sheen=1.0 if not night else .7)
        # a little ice heaped against the near fish's belly (it lies IN the ice)
        if not night: ice(p, (-10, 1255, W + 10, 1300), L, seed=11, s0=12, s1=22, n=110, base=base, lit=lit, sh=sh, ink=2, dens=1.0)
        if pre:   # night: lip on top of the soft ice, fish over it
            return [pi, p]
        return [p]
    return fn

def s1_L():
    sx, sy = SUN1
    # the core kept under clipping (at .7 it blew out to one flat white blob behind his head: flat gate 4.3 %)
    return dict(core=[(sx, sy, 200, (1, .94, .8), .45)], glow=[(sx, sy, 1250, (1, .88, .66), .3, 1.7), (540, 1300, 900, (.75, .92, 1.0), .12, 2.0)],
                haze=[(260, 820, (1, .95, .86), .12)], bloom=(.86, .28, (1, .9, .72)), vig=.14, sat=1.02,
                motes=dict(box=(250, 150, 950, 800), n=40, seed=2, col="#fff4d8", k=.4))

def s2_L():
    bx, by = BULB2
    return dict(core=[(bx, by, 120, (1, .82, .5), .8)], glow=[(bx, by, 700, (1, .7, .4), .42, 1.6), (bx, by + 500, 900, (1, .7, .42), .16, 2.0)],
                haze=[(300, 900, (.3, .38, .6), .1)], bloom=(.75, .38, (1, .78, .5)), vig=.22, vig_col=(.04, .05, .12), sat=1.0)

S1 = Shot(1, s1_bg, dict(monger=s1_monger, crowd=s1_crowd, hero=s12_hero(False), front=s12_front(False)), s1_L,
          dict(hero=0, monger="lift", front=0), median=56, keep=dict(hero=.75), restore=dict(front=1.15), toe=(.26, 3.0))

def s2_monger(stt):
    p = Plane()
    L, rd = (-.2, -.6, .78), (-.3, -1)
    shutter(p, 580, 520, L, rd)
    if stt == "pull":
        spec = HSPEC(eyes="open", brows="calm", mouth="flat", look=(.3, 0))
        G.fishmonger(p, 905, 612, 74, 20, 8, spec, L, rd, ink=8, bottom=6.0,
                     arms=[dict(sh="left", hand=(852, 515), bend=-.35, hr=22), dict(sh="right", hand=(935, 512), bend=.35, hr=22)])
    else:
        spec = HSPEC(eyes="closed" if stt == "blink" else "open", brows="raised", mouth="o", look=(-.6, 0))
        G.fishmonger(p, 905, 612, 74, -48, 4, spec, L, rd, ink=8, bottom=6.0,
                     arms=[dict(sh="left", hand=(852, 515), bend=-.35, hr=22), dict(sh="right", hand=(935, 512), bend=.35, hr=22)])
    return [p]

def s2_bulb(stt):
    p = Plane()
    bx, by = BULB2
    p.stroke([BULB2_TOP, (bx, by - 26)], 4, 4, "#1a1a22", taper=(0, 0))
    form(p, poly([(bx - 12, by - 30), (bx + 12, by - 30), (bx + 12, by - 12), (bx - 12, by - 12)]), "#6a6a70", light=(0, -.5, .8), shade="#2a2a30", core=.1, ink=4, R=6)
    form(p, spline([(bx - 16, by - 14), (bx + 16, by - 14), (bx + 24, by + 14), (bx, by + 32), (bx - 24, by + 14)], t=.8), "#fff2c8",
         light=(0, 0, 1), shade="#ffd890", core=None, ink=4, R=20)
    return [p]

S2 = Shot(2, s2_bg, dict(monger=s2_monger, hero=s12_hero(True), front=s12_front(True), bulb=s2_bulb), s2_L,
          dict(hero=0, monger="pull", front=0), median=36, keep=dict(hero=.7), toe=(.36, 5.0))

_GLINTS = None
def glitter(c, f, k=1.0, night=False):
    """live sparkles on the ice: tiny 4-point stars that twinkle on their own phase (drawn in picture space, inside the camera)"""
    global _GLINTS
    if _GLINTS is None:
        r_ = np.random.default_rng(21)
        _GLINTS = [(r_.uniform(20, 1060), r_.uniform(1110, 1900), r_.uniform(4, 11), r_.uniform(0, 6.28), r_.uniform(.04, .09)) for _ in range(46)]
    for (x, y, s, ph, sp) in _GLINTS:
        a = max(0.0, math.sin(f * sp * 2 + ph)) ** 3 * k
        if a < .05: continue
        s2 = s * (1 + (y - 1100) / 800)
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1 if not night else .85, a * (.9 if not night else .6)))
        pt.setStrokeWidth(max(1.5, s2 * .18)); pt.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawLine(x - s2, y, x + s2, y, pt); c.drawLine(x, y - s2 * 1.2, x, y + s2 * 1.2, pt)

def shot1(c, f, st):
    rack = ch({"actors": {"c": st.get("camera") or {}}}, "c", "rack", 1.0 if st.get("beats") else min(1.0, f / 45.0))
    m = on_screen(st, "fishmonger", "lift_smile"); cr = on_screen(st, "crowd", "shoppers_pass")
    pas = ch(st, "crowd", "pass", 0.0)
    dyb = ch(st, "fishmonger", "dy", 0.0) + breath(f, 2.0, 120)
    back_b = 6.0 * (1 - rack); front_b = 4.5 * rack
    items = [("crowd", "pass" if cr != "squeeze" else "squeeze", dict(dx=(lerp(260, -560, pas) if cr == "squeeze" else breath(f, 6, 300)), blur=back_b)),
             ("monger", "slap" if m == "slap" else "lift", dict(dy=dyb, blur=back_b)),
             ("hero", 0, dict(blur=back_b)),
             ("front", 0, dict(blur=front_b))]
    frame(c, st, S1, items, bg_blur=back_b)
    with SL.camera(c, st):
        glitter(c, f, 1.0 - .5 * rack)

def shot2(c, f, st):
    m = on_screen(st, "fishmonger", "shutter_pull")
    stt = "pull" if m == "shutter_pull" else ("blink" if blink(st, "fishmonger") else "stare")
    rot = ch(st, "bulb", "rot_add", 6 * math.sin(2 * math.pi * (f - 125) / 90 + math.pi / 2))
    items = [("monger", stt, dict(dy=ch(st, "fishmonger", "dy", 0.0))), ("hero", 0), ("front", 0),
             ("bulb", 0, dict(rot=rot, about=BULB2_TOP))]
    frame(c, st, S2, items)
    with SL.camera(c, st):
        # the bulb's own glow travels with the swing (the baked glow stays put)
        bx = BULB2_TOP[0] + (BULB2[1] - BULB2_TOP[1]) * math.sin(math.radians(rot)) * -1
        by = BULB2_TOP[1] + (BULB2[1] - BULB2_TOP[1]) * math.cos(math.radians(rot))
        pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
        pt.setShader(skia.GradientShader.MakeRadial((bx, by), 150, [skia.Color4f(1, .8, .5, .35), skia.Color4f(1, .7, .4, 0)]))
        c.drawCircle(bx, by, 150, pt)
        glitter(c, f, .5, night=True)



# ====================================================================== SHOT 3: close three-quarter from his left, hands up, the drop lands
HERO3 = (520, 640, 165)
MON3 = (1015, 690, 120)          # the fishmonger, cut by the right edge, smiling down at his slap
NB3 = dict(x=566, y=1012, w=330, ang=-6.0)
SUN3 = (330, 250)
L3 = (-.3, -.32, .9); RD3 = (-.45, -1.0)
DROP0 = (640, 1150); DROP1 = (566, 1006); DROP_PEAK = 820

def s3_bg():
    p = market_back(False)
    r_ = np.random.default_rng(31)
    for k in range(26):    # out-of-focus market lights / wet glints, big soft discs
        x, y, rr = r_.uniform(0, W), r_.uniform(80, 1050), r_.uniform(22, 60)
        p.flat(ellipse(x, y, rr, rr), ("#fff6e0", "#d8f0ee", "#ffe2c0")[k % 3], alpha=r_.uniform(.25, .5))
    img = to_img([p], np.zeros((H, W, 3), np.float32))
    return cv2.GaussianBlur(img, (0, 0), 9)

def s3_hero(stt):
    """stt = (pupil 0|1, look-down blend 0..1 quantised, notebook state, blink)"""
    pu, b, nbs = stt[:3]; bl = len(stt) > 3 and stt[3]
    p = Plane()
    hx, hy, r = HERO3
    look = (lerp(.15, .05, b), .7 if (pu or b > 0) else -.05)
    spec = HSPEC(eyes="closed" if bl else "open", lid=lerp(.02, .42, b), brows="raised" if b < .5 else "calm", mouth="flat", mouth_w=.55, look=look)
    def prop(pp):
        G.notebook(pp, G.nb_quad(NB3["x"], NB3["y"], NB3["w"], NB3["ang"], persp=(-.04, .02)), L3, RD3, nbs, thick=(10, 12))
    G.hero(p, hx, hy + lerp(0, 8, b), r, 35 - 6 * b, lerp(4, 26, b), spec, L3, RD3, ink=12, bottom=4.7, shrug=.35 - .15 * b,
           arms=[dict(sh="far", hand=(300 + 10 * b, 470 + 22 * b), bend=-.32, hr=52), dict(sh="near", hand=(762 - 8 * b, 468 + 22 * b), bend=.3, hr=52)],
           prop=prop)
    return [p]

def s3_mtorso(stt):
    p = Plane()
    G.fishmonger(p, MON3[0], MON3[1], MON3[2], -42, 22, HSPEC(eyes="happy", brows="up", mouth="smile"), L3, RD3, ink=10, bottom=6.0, arms=[])
    return [p]

def counter_front(p, y_top, L, seed=0, night=False):
    """the stall front: a steel rail, then aqua tiles to the bottom of the frame, wet gloss and a cold reflection"""
    rail = poly([(-10, y_top), (W + 10, y_top - 4), (W + 10, y_top + 58), (-10, y_top + 62)])
    form(p, rail, "#c8d4da", light=L, shade="#6a7a86", core=.1, grad=.9, ink=5, R=30, spec=(.4, 10))
    p.stroke([(-10, y_top + 8), (W + 10, y_top + 4)], 6, 6, "#ffffff", alpha=.85, taper=(0, 0))
    # a pale grout line under the rail: its full-width bottom ink alone scanned as a black row
    p.stroke([(-10, y_top + 66), (W + 10, y_top + 62)], 4, 4, "#d8ecea", alpha=.9, taper=(0, 0))
    tiles(p, (-10, y_top + 62, W + 10, H + 10), 96, "#5fb8b4", seed=seed, gloss=.45)
    # the shadow under the rail: soft and started below the rail's ink (stacked on the ink it made 3 near-black full-width rows)
    p.multiply(poly([(-10, y_top + 70), (W + 10, y_top + 66), (W + 10, y_top + 170), (-10, y_top + 174)]), (.62, .68, .72), alpha=.35, blur=30)

def s3_front(stt):
    """the display slopes toward us: crushed ice from the counter top (y 1120) to the rail (y 1760), fish laid in rows (all heads one way,
    like a real display), lemons and parsley; then the steel rail and the aqua tiled stall front"""
    p = Plane(); q = Plane()
    L, rd = L3, RD3
    ice(p, (-10, 1120, W + 10, 1775), L, seed=33, s0=12, s1=46, n=1500, base="#d4e8ee", lit="#ffffff", sh="#86b6c6", ink=3)
    # every row clear of the caption band (picture y 1258-1440 under the push-in): the rows sit below it
    fish(p, 300, 1540, 440, -3, L, rd, ink=8, kind="snapper", sheen=.9)
    fish(p, 800, 1560, 410, 4, L, rd, ink=8, sheen=.9)
    fish(p, 470, 1700, 560, 2, L, rd, ink=9, kind="snapper", eye_k=1.2, sheen=1.0)
    for (x, y, r, a) in ((560, 1480, 36, 190), (1010, 1650, 44, 160), (90, 1640, 40, 210)): lemon(p, x, y, r, a, L, rd)
    parsley(p, 460, 1222, 34, L, 5); parsley(p, 990, 1478, 44, L, 6); parsley(p, 140, 1745, 50, L, 7)
    ice(p, (-10, 1735, W + 10, 1780), L, seed=12, s0=14, s1=26, n=120, base="#d4e8ee", lit="#ffffff", sh="#86b6c6", ink=2)
    counter_front(q, 1762, L, seed=3)
    return [p, q]

def s3_slap(stt):
    """'held' (the monger holds the fish just off the ice) | 0, 1, 2: the slapped fish's tail flick drawings | 'rest' """
    p = Plane()
    L, rd = L3, RD3
    if stt == "held":
        fish(p, 800, 1135, 350, -12, L, rd, ink=7, flip=True, tail=-.3)
        hand = (895, 1098)
    else:
        tl = {0: -1.0, 1: -.35, 2: -.75, "rest": .1}[stt]
        fish(p, 815, 1172, 345, 0, L, rd, ink=7, flip=True, tail=tl)      # bottom ~1244: clear of the band under the push-in
        hand = (885, 1142)
        if stt != "rest":
            for k in range(5):   # slap ticks off the body
                ang = math.radians(195 + k * 32)
                p.stroke([(885 + 80 * math.cos(ang), 1156 + 36 * math.sin(ang)), (885 + 112 * math.cos(ang), 1156 + 52 * math.sin(ang))], 4, 2, "#ffffff", alpha=.9)
    G.sleeve(p, G._anchors(MON3[0], MON3[1], MON3[2], -42)["near"], hand, L, rd, 34, ink=10, bend=-.12, col=G.OUTFIT["fishmonger"]["top"], shade=G._sh(G.OUTFIT["fishmonger"]["top"]), roll=.5)
    return [p]

def s3_L():
    sx, sy = SUN3
    return dict(core=[(sx, sy, 220, (1, .96, .84), .65)], glow=[(sx, sy, 1200, (1, .88, .66), .34, 1.7), (560, 1250, 800, (.78, .94, 1.0), .1, 2.0)],
                haze=[(240, 760, (1, .95, .86), .12)], bloom=(.82, .3, (1, .9, .72)), vig=.14, sat=1.02,
                motes=dict(box=(120, 120, 960, 760), n=30, seed=5, col="#fff4d8", k=.35))

S3 = Shot(3, s3_bg, dict(hero=s3_hero, mtorso=s3_mtorso, front=s3_front, slap=s3_slap), s3_L,
          dict(hero=(0, 0.0, "clean"), mtorso=0, front=0, slap="held"), median=56, keep=dict(hero=.75, mtorso=.6), restore=dict(front=1.1))

def drop_at(t):
    x = lerp(DROP0[0], DROP1[0], t)
    y0, y1, yp = DROP0[1], DROP1[1], DROP_PEAK
    # a parabola through y0 (t=0), yp (top), y1 (t=1): y = a t^2 + b t + c
    c0 = y0; tp = .45
    A = np.array([[tp * tp, tp], [1, 1]]); bb = np.array([yp - c0, y1 - c0])
    a_, b_ = np.linalg.solve(A, bb)
    return x, a_ * t * t + b_ * t + c0, 2 * a_ * t + b_

def draw_drop(c, x, y, vy, k=1.0):
    ang = math.atan2(vy, -40.0 / 18)  # along the flight
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang) - 90)
    path = skia.Path(); path.moveTo(0, -30 * k); path.cubicTo(14 * k, -6 * k, 16 * k, 10 * k, 0, 16 * k); path.cubicTo(-16 * k, 10 * k, -14 * k, -6 * k, 0, -30 * k)
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color4f(.86, .93, .9, .95)))
    st_ = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.2, Color=skia.Color4f(.3, .3, .32, .9)); c.drawPath(path, st_)
    c.drawCircle(-5 * k, 2 * k, 5 * k, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
    c.restore()

def draw_splash(c, x, y, s):
    if s <= 0 or s >= 1: return
    a = (1 - s) ** 1.2
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4 * (1 - s) + 1.5, Color=skia.Color4f(.95, .98, 1, .9 * a))
    c.drawOval(skia.Rect.MakeXYWH(x - 24 - 70 * s, y - 9 - 26 * s, 48 + 140 * s, 18 + 52 * s), pt)
    for k in range(7):
        ang = math.radians(-160 + k * 23); d = 30 + 90 * s
        px, py = x + d * math.cos(ang) * 1.3, y + d * math.sin(ang) * .9 + 120 * s * s
        c.drawCircle(px, py, 6 * (1 - s) + 2, skia.Paint(AntiAlias=True, Color=skia.Color4f(.92, .97, 1, .95 * a)))

def shot3(c, f, st):
    beats = bool(st.get("beats")) or bool(st.get("actors"))
    d0, d1, bl = pair(st, "hero", "handsup_34R")
    hb = bl if d1 == "handsup_lookdown" and d0 != d1 else (1.0 if d0 == "handsup_lookdown" else 0.0)
    if not beats: hb = ease((f - 259) / 12.0)
    pu = ch(st, "hero", "pupil", 0.0 if f < 259 else 1.0)
    nbs = "drop" if on_screen(st, "notebook", "clean_under_arm" if f < 237 else "drop") == "drop" else "clean"
    fd = on_screen(st, "fish", "held_by_monger" if f < 209 else "slap_flick")
    if fd == "slap_flick":
        cyc = ((f - 209) % 6) / 6.0          # the beats' saw loop (period 6, 209-221); the evaluated channel is missing
        sl = int(min(2, cyc * 3)) if f < 221 else "rest"
    else: sl = "held"
    dy = ch(st, "hero", "dy", breath(f, 2.5, 102))
    hstt = (1 if pu >= .5 else 0, q(min(1.0, hb), 4), nbs, blink(st, "hero") or (not beats and 225 <= f < 228))
    items = [("hero", hstt, dict(dy=dy)), ("mtorso", 0), ("front", 0), ("slap", sl)]
    frame(c, st, S3, items)
    with SL.camera(c, st):
        drop = min(1.0, max(0.0, (f - 219) / 18.0))   # keyed 219 -> 237 linear; the evaluated channel steps (0 then 1), so drawn from the keys
        if 0.0 < drop < 1.0:
            x, y, vy = drop_at(drop); draw_drop(c, x, y + (dy if drop > .8 else 0), vy, 1.6)
        spl = ch(st, "notebook", "splash", 1 - (1 - min(1.0, max(0.0, (f - 237) / 12.0))) ** 3)
        if f >= 237: draw_splash(c, DROP1[0], DROP1[1] + dy, spl)
        glitter(c, f, .6)
    tag(c, st, "tag_proverb", "Based on an old proverb", default_p=min(1.0, max(0.0, (f - 200) / 10.0)))


# ====================================================================== SHOT 4: high from the stairs, home: mum, the dog, the sniff
HERO4 = (420, 700, 150)
MUM4 = (770, 445, 74)
LAMP4 = (960, 240)
L4 = (-.15, -.55, .82); RD4 = (.75, -.66)          # fill from the stairs above; rim from the lamp behind-right
DOG = dict(fur="#9a6440", sh="#4e2e1e", light="#cf9c68", ear="#5c3622", nose="#221416")

def s4_bg():
    p = Plane()
    # the living room beyond the opening (top right): lamp-warm wall, a dark evening window, a frame, the sofa
    p.grad(poly([(0, 0), (W, 0), (W, 720), (0, 720)]), [(0, "#e6b07a"), (.6, "#c8875a"), (1, "#a86a48")], (900, 200), (500, 720))
    p.flat(poly([(560, 60), (780, 60), (780, 300), (560, 300)]), "#24304e")                          # the evening window
    p.grad(poly([(560, 60), (780, 60), (780, 300), (560, 300)]), [(0, "#3a4a72"), (1, "#1c2440")], (560, 60), (780, 300))
    for x in (668,): p.flat(poly([(x - 5, 60), (x + 5, 60), (x + 5, 300), (x - 5, 300)]), "#f0dcc0")
    p.flat(poly([(560, 176), (780, 176), (780, 186), (560, 186)]), "#f0dcc0")
    form(p, poly([(550, 52), (790, 52), (790, 66), (550, 66)]), "#f2e2c8", light=L4, shade="#a88a6a", core=.1, ink=5, R=6)
    form(p, poly([(546, 296), (794, 296), (798, 314), (542, 314)]), "#f2e2c8", light=L4, shade="#a88a6a", core=.1, ink=5, R=6)
    form(p, poly([(860, 330), (1000, 330), (1000, 420), (860, 420)]), "#7a5236", light=L4, shade="#3a2418", ink=5, R=8)   # a picture frame
    p.flat(poly([(872, 342), (988, 342), (988, 408), (872, 408)]), "#8fb0a0")
    p.flat(poly([(872, 385), (930, 360), (988, 395), (988, 408), (872, 408)]), "#5f8a6c")
    # the sofa (sage) back and arms; mum sits into it (her layer), the seat front and a coffee table go over her lap (front of her layer)
    form(p, spline([(560, 600), (566, 420), (620, 396), (1060, 392), (1090, 420), (1090, 600)], t=.5), "#8ca88c", light=L4, shade="#4e6a56", core=.12, grad=.7, ink=8, R=40)
    for x0 in (600, 790):
        form(p, spline([(x0, 590), (x0 + 6, 440), (x0 + 30, 425), (x0 + 175, 425), (x0 + 196, 445), (x0 + 196, 590)], t=.5), "#9ab89a", light=L4, shade="#5a7a62", core=.12, grad=.7, ink=6, R=30)
    # the floor lamp behind-right of the sofa
    p.stroke([(LAMP4[0], LAMP4[1] + 60), (LAMP4[0] + 10, 640)], 8, 8, "#3a2a24", taper=(0, 0))
    # the hall: the wall on the left with the front door (navy, a frosted glass panel), the opening's frame
    p.grad(poly([(0, 0), (470, 0), (470, 760), (0, 790)]), [(0, "#6a7a8a"), (1, "#4a5666")], (470, 0), (0, 780))
    form(p, poly([(70, 70), (380, 60), (380, 770), (70, 790)]), "#2c3a5a", light=L4, shade="#18203a", core=.1, grad=.7, ink=8, R=20)
    for (x0, y0, x1, y1) in ((100, 100, 350, 380),):
        p.grad(poly([(x0, y0), (x1, y0 - 4), (x1, y1 - 4), (x0, y1)]), [(0, "#cfe4f4"), (1, "#8ab0d0")], (x0, y0), (x1, y1))
        p.stroke([(x0, y0), (x1, y0 - 4), (x1, y1 - 4), (x0, y1), (x0, y0)], 6, 6, INK_W, taper=(0, 0))
    for (x0, y0) in ((100, 430), (230, 430), (100, 600), (230, 600)):
        p.flat(poly([(x0, y0), (x0 + 118, y0 - 1), (x0 + 118, y0 + 140), (x0, y0 + 141)]), "#24304c")
        p.stroke([(x0, y0), (x0 + 118, y0 - 1), (x0 + 118, y0 + 140), (x0, y0 + 141), (x0, y0)], 3, 3, "#16182a", taper=(0, 0))
    form(p, ellipse(345, 470, 14, 14), "#d8b060", light=L4, shade="#7a5a20", core=.1, ink=4, R=10, spec=(.5, 6))
    form(p, poly([(456, 0), (490, 0), (490, 740), (456, 760)]), "#f2e6d2", light=L4, shade="#a08a72", core=.1, grad=.6, ink=7, R=10)
    # the floor: boards converging up the frame (we look down from the stairs), a terracotta runner rug
    fl = poly([(0, 760), (W, 690), (W, H), (0, H)])
    p.grad(fl, [(0, "#7a4a2e"), (1, "#a06a42")], (0, 700), (0, H))
    vp = (560, -1500)
    fm = rast(fl).full()
    for k in range(-6, 16):
        xb = -300 + k * 120
        p.stroke([vp, (xb, H + 40)], 3, 3, "#4a2a1a", alpha=.6, clip=fm, taper=(0, 0))
    r_ = np.random.default_rng(41)
    for k in range(140):
        x = r_.uniform(0, W); y = r_.uniform(760, H); ln = r_.uniform(30, 120)
        p.stroke([(x, y), (x + (x - vp[0]) / (y - vp[1]) * ln, y + ln)], 1.6, 1.6, "#5a3420", alpha=.35, clip=fm, taper=(.3, .3))
    rug = poly([(330, 760), (760, 740), (980, H + 10), (60, H + 10)])
    form(p, rug, "#b85a3a", light=L4, shade="#6a2a1e", core=.05, grad=.5, ink=7, R=30)
    rm = rast(rug).full()
    for t, colr in ((.06, "#e8c890"), (.12, "#2a3a5a")):
        inner = poly([(330 + 430 * t, 760 + 30 * t), (760 - 430 * t * .3, 740 + 30 * t), (980 - 900 * t, H + 10), (60 + 900 * t, H + 10)])
        p.stroke([(330 + 60 * t * 4, 762 + 20 * t), (760 - 40 * t * 4, 744 + 20 * t)], 10, 10, colr, alpha=.9, clip=rm, taper=(0, 0))
    for j in range(5):   # the runner's diamond pattern, foreshortened
        y = 860 + j * 230 + j * j * 14; s_ = .55 + j * .12; x = 525 + (j * 6)
        p.flat(poly([(x, y - 70 * s_), (x + 120 * s_, y), (x, y + 70 * s_), (x - 120 * s_, y)]), "#e8c890", alpha=.85, clip=rm)
        p.flat(poly([(x, y - 40 * s_), (x + 70 * s_, y), (x, y + 40 * s_), (x - 70 * s_, y)]), "#2a3a5a", alpha=.9, clip=rm)
    for side in (0, 1):   # border stripes along both long edges
        a0, a1 = ((330, 760), (60, H)) if side == 0 else ((760, 740), (980, H))
        d = 40 if side == 0 else -40
        p.stroke([(a0[0] + d * .4, a0[1] + 6), (a1[0] + d * 1.6, a1[1])], 12, 22, "#e8c890", alpha=.85, clip=rm, taper=(0, 0))
    # the weave (fine weft lines across, foreshortened), pattern bands across the runner, a worn mottle, the lamp falling off toward us
    for k in range(150):
        y = 760 + (k / 150.0) ** 1.25 * (H - 750)
        p.stroke([(0, y), (W, y - 3)], 1.4 + 2.5 * (y - 760) / 1160, 1.4, ("#7a3424", "#d8805a")[k % 2], alpha=.16, clip=rm, taper=(0, 0))
    for y, colr in ((980, "#2a3a5a"), (1010, "#e8c890"), (1500, "#2a3a5a"), (1540, "#e8c890"), (1880, "#2a3a5a")):
        p.stroke([(0, y), (W, y - 4)], 6 + (y - 760) / 120, 6 + (y - 760) / 120, colr, alpha=.75, clip=rm, taper=(0, 0))
    for j in range(16):   # little motifs between the diamonds
        y = 900 + j * 64 + j * j * 1.6; s_ = .4 + j * .04
        for xo in (-200, 200):
            x = 525 + xo * (0.55 + (y - 760) / 1600)
            p.flat(ellipse(x, y, 16 * s_ * 1.6, 10 * s_ * 1.6), ("#e8c890", "#2a3a5a")[j % 2], alpha=.7, clip=rm)
    G.mottle(p, rm, (60, 760, 980, H), "#5a1e14", n=16, r=(40, 120), a=.22, seed=4)
    # a deep navy field across the runner under the caption band (picture y ~1215-1470), cream-bordered: the red STINK reads on it
    nav = poly([(0, 1215), (W, 1209), (W, 1472), (0, 1478)])
    p.flat(nav, "#4a6896", alpha=.95, clip=rm)          # a mid dusty blue: above the grade's toe, so it stays a cool field, not a black stripe
    for yy in (1215, 1472):
        p.stroke([(0, yy), (W, yy - 6)], 12, 12, "#e8c890", alpha=.9, clip=rm, taper=(0, 0))
    for k in range(60):
        yy = 1222 + k * 4.2
        p.stroke([(0, yy), (W, yy - 6)], 1.4, 1.4, ("#5a78a8", "#3a5682")[k % 2], alpha=.5, clip=rm, taper=(0, 0))
    for xo in (-150, 0, 150):
        x = 525 + xo * 1.25
        p.flat(poly([(x, 1290), (x + 44, 1342), (x, 1394), (x - 44, 1342)]), "#36507e", alpha=.8, clip=rm)
    p.multiply(poly([(0, 1300), (W, 1300), (W, H), (0, H)]), (.6, .5, .5), alpha=.55, blur=200)
    p.multiply(fl, (.7, .62, .62), alpha=.35, blur=40, clip=None)
    img = to_img([p], np.zeros((H, W, 3), np.float32))
    return cv2.GaussianBlur(img, (0, 0), 1.2)

def s4_mum(stt):
    """stt: ('phone' | 'pinch', blink)"""
    pose, bl = stt
    p = Plane()
    hx, hy, r = MUM4
    L, rd = L4, rd_to(MUM4[:2], LAMP4)
    spec = HSPEC(eyes="closed" if bl else "open", lid=.42, brows="calm", mouth="flat" if pose == "phone" else "frown", mouth_w=.5, look=(.15, .9))
    phone = (735, 585)
    def hold_phone(pp, h):
        q_ = poly([(h[0] - 30, h[1] - 52), (h[0] + 26, h[1] - 58), (h[0] + 30, h[1] + 30), (h[0] - 26, h[1] + 36)])
        form(pp, q_, "#2a2a34", light=L, shade="#101018", core=.1, ink=5, R=8, spec=(.5, 8))
        pp.flat(poly([(h[0] - 24, h[1] - 46), (h[0] + 20, h[1] - 51), (h[0] + 23, h[1] + 22), (h[0] - 20, h[1] + 27)]), "#9fd0f0")
    arms = [dict(sh="far", hand=phone, bend=.2, hr=22, hold=hold_phone)]
    face = None
    if pose == "pinch":
        face = lambda pp: G.pinch_hand(pp, a_["nose"], r, L, rd, ink=7, side=-1)
        arms.append(dict(sh="near", hand=(hx - 18, hy + 52), bend=-.25, hr=0.1, before_head=True))
    a_ = {}
    out = G.mum(p, hx, hy, r, -18, 18, spec, L, rd, ink=8, bottom=3.0, arms=arms[:1] if pose == "phone" else arms[:1],
                face=None)
    a_.update(out)
    if pose == "pinch":
        nose = out["nose"]
        sh = out["near"]
        G.sleeve(p, sh, (nose[0] + 4, nose[1] + 30), L, rd, 22, ink=8, bend=-.35, col=G.OUTFIT["mum"]["top"], shade=G._sh(G.OUTFIT["mum"]["top"]))
        G.pinch_hand(p, nose, r, L, rd, ink=8, side=-1)
    # the seat front and the coffee table in front of her lap
    form(p, spline([(570, 600), (1090, 596), (1090, 690), (570, 694)], t=.2), "#7e9a80", light=L, shade="#46604e", core=.1, grad=.7, ink=8, R=30)
    form(p, poly([(600, 650), (980, 644), (1010, 700), (580, 708)]), "#6a4430", light=L, shade="#3a2218", core=.1, grad=.6, ink=8, R=10, spec=(.25, 10))
    form(p, poly([(580, 708), (1010, 700), (1010, 722), (580, 730)]), "#4a2c1e", light=L, shade="#2a160e", core=.1, ink=6, R=6)
    form(p, spline([(870, 610), (910, 610), (912, 660), (868, 662)], t=.3), "#e8dcc8", light=L, shade="#a8987c", core=.1, ink=5, R=12)   # a mug
    return [p]

def s4_lamp(stt):
    p = Plane()
    x, y = LAMP4
    form(p, poly([(x - 60, y - 50), (x + 50, y - 50), (x + 80, y + 60), (x - 90, y + 60)]), "#fff0d0", light=(0, 0, 1), shade="#f0c890", core=None, ink=6, R=30)
    return [p]

def dog(p, pose, tail, L, rd, ink=8, eyes="open"):
    """the family dog: a scruffy brown pariah type, REAL four legs, in profile facing screen LEFT.
    pose 'rug' (lying on the runner, head lifted toward him) | 'up' (on its hind legs, front paws on his thigh, nose in his pocket).
    tail -1..1 (the wag drawing). eyes 'open' | 'bliss'."""
    fur, sh, lt = DOG["fur"], DOG["sh"], DOG["light"]
    def leg(pts, w0, w1, col=fur, shade=sh, paw=True):
        form(p, D.taper_poly(pts, w0, w1, taper=(0, 0)), col, light=L, shade=shade, core=.15, grad=.7, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=w0 * .5)
        if paw:
            x, y = pts[-1]
            form(p, ellipse(x - 6, y, w1 * .75, w1 * .5), col, light=L, shade=shade, core=.15, ink=ink * .8, R=w1 * .4)
    if pose == "up":
        body_pts = [(622, 1040), (700, 1000), (800, 1080), (866, 1180), (856, 1252), (780, 1256), (690, 1180), (626, 1130)]
        rump = (835, 1215); chest = (650, 1080)
        head = (585, 1000); head_ang = -18
        far_front = [(655, 1090), (590, 1080), (520, 1090)]; near_front = [(668, 1110), (600, 1110), (535, 1124)]
        far_hind = [(800, 1210), (764, 1246), (786, 1282)]; near_hind = [(840, 1222), (812, 1262), (832, 1292)]
    else:
        body_pts = [(640, 1170), (720, 1150), (850, 1160), (920, 1190), (930, 1250), (860, 1272), (700, 1272), (630, 1240)]
        rump = (915, 1225); chest = (650, 1210)
        head = (610, 1130); head_ang = -10
        far_front = [(660, 1240), (600, 1262), (540, 1266)]; near_front = [(680, 1255), (620, 1276), (560, 1282)]
        far_hind = [(880, 1250), (840, 1270), (790, 1276)]; near_hind = [(900, 1262), (860, 1282), (808, 1288)]
    # tail (behind): a plume up from the rump, the wag swings its tip
    tx, ty = rump
    tip = (tx + 70 + 30 * tail, ty - 120 + 10 * abs(tail)) if pose == "up" else (tx + 90, ty - 60 - 30 * tail)
    mid = ((tx + tip[0]) / 2 + 30, (ty + tip[1]) / 2 + 10)
    form(p, D.taper_poly(D.sample_spline([(tx - 10, ty), mid, tip], 16) and [(x, y) for x, y, _, _ in D.sample_spline([(tx - 10, ty), mid, tip], 16)], 26, 8, taper=(0, .5)),
         fur, light=L, shade=sh, core=.15, grad=.7, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=12)
    leg(far_hind, 40, 26, col=_dk(fur), shade=_dk(sh)); leg(far_front, 32, 24, col=_dk(fur), shade=_dk(sh))
    body = spline(body_pts, t=.55)
    form(p, body, fur, light=L, shade=sh, core=.14, grad=.75, bounce="#8a5a40", bounce_k=.25, rim=RIM, rim_dir=rd, rim_px=7, ink=ink, R=60)
    bm = rast(body).full()
    p.flat(ellipse(chest[0] + 8, chest[1] + 18, 38, 50), lt, alpha=.8, blur=10, clip=bm)            # the pale chest
    r_ = np.random.default_rng(7 if pose == "up" else 8)
    for k in range(26):   # scruffy fur: short ink flicks along the back and belly
        i = r_.integers(0, len(body_pts)); a_, b_ = body_pts[i], body_pts[(i + 1) % len(body_pts)]; t = r_.uniform(0, 1)
        x, y = a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t
        p.stroke([(x, y), (x + r_.uniform(-10, 10), y + r_.uniform(-14, 4))], 2.4, 1, _dk(sh), alpha=.7, taper=(0, .7))
    G.mottle(p, bm, (560, 1000, 960, 1300), sh, n=10, r=(14, 40), a=.18, seed=3) if hasattr(G, "mottle") else None
    leg([(rump[0] - 34, rump[1] - 26)] + near_hind[1:], 62, 28)
    leg(near_front, 36, 26)
    # the head: skull + long muzzle to the left, a folded ear, the eye, the nose
    hx, hy = head; a = math.radians(head_ang); ca, sa = math.cos(a), math.sin(a)
    def R_(u, v): return (hx + u * ca - v * sa, hy + u * sa + v * ca)
    form(p, D.taper_poly([R_(30, 30), R_(6, 52), (chest[0] + 10, chest[1] - 10)], 56, 60, taper=(0, 0)), fur, light=L, shade=sh, core=.14, grad=.7, rim=RIM, rim_dir=rd, rim_px=5, ink=ink, R=30)   # the neck
    form(p, spline([R_(-40, -40), R_(30, -50), R_(52, -6), R_(36, 36), R_(-20, 40)], t=.6), _dk(DOG["ear"]), light=L, shade=sh, core=.1, ink=ink * .8, R=20)   # far ear
    skull = spline([R_(-30, -46), R_(30, -48), R_(56, 0), R_(30, 46), R_(-30, 42), R_(-60, 22), R_(-112, 18), R_(-122, 4), R_(-114, -12), R_(-66, -26)], t=.55)
    form(p, skull, fur, light=L, shade=sh, core=.14, grad=.75, bounce="#8a5a40", bounce_k=.25, rim=RIM, rim_dir=rd, rim_px=5, ink=ink, R=44)
    sm = rast(skull).full()
    p.flat(spline([R_(-118, 6), R_(-70, 30), R_(-20, 36), R_(-40, 14), R_(-110, 2)], t=.5), lt, alpha=.85, blur=4, clip=sm)   # the pale muzzle
    form(p, ellipse(*R_(-118, -4), 16, 13), DOG["nose"], light=L, shade="#000000", core=.1, ink=ink * .6, R=10, spec=(.6, 5))
    p.stroke([R_(-112, 10), R_(-84, 22), R_(-60, 22)], 3.4, 2.2, INK_W, alpha=.9)   # the mouth line
    ex, ey = R_(-34, -16)
    if eyes == "bliss":
        p.stroke([(ex - 13, ey + 2), (ex, ey - 6), (ex + 13, ey + 2)], 4.5, 4.5, INK_W, taper=(.2, .2))
    else:
        form(p, ellipse(ex, ey, 11, 12), "#2a1a12", light=L, shade="#000000", core=None, ink=ink * .5, R=8)
        p.flat(ellipse(ex - 4, ey - 4, 4, 4), "#ffffff")
        p.stroke([(ex - 16, ey - 18), (ex + 8, ey - 22)], 3, 2, _dk(sh), alpha=.8)   # brow tuft
    # the near ear, folded over (one ear flops down)
    form(p, spline([R_(4, -44), R_(34, -56), R_(50, -30), R_(36, 10), R_(14, 18), R_(10, -14)], t=.55), DOG["ear"], light=L, shade=_dk(sh), core=.12, grad=.7, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=22)
    if pose == "up":   # sniff ticks at the nose
        nx, ny = R_(-130, -4)
        for k in (-1, 0, 1):
            p.stroke([(nx - 6, ny + k * 16), (nx - 26, ny + k * 22)], 3, 1.4, INK_W, alpha=.8, taper=(0, .6))

def _dk(col, k=.25): return mix(col, "#140c18", k)

def s4_legs(p, L, rd):
    """seen from the stairs: short foreshortened thighs in dark jeans, the trainers on the runner"""
    for (a, b, w0, w1) in (((345, 1030), (330, 1262), 96, 60), ((478, 1030), (505, 1258), 96, 60)):
        form(p, D.taper_poly([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], w0, w1, taper=(0, 0)), "#3a4a6a", light=L, shade="#1c2238",
             core=.12, grad=.7, rim=RIM, rim_dir=rd, rim_px=5, ink=12, R=30)
    for (x, y) in ((322, 1282), (512, 1276)):
        form(p, spline([(x - 52, y - 8), (x + 30, y - 22), (x + 52, y), (x + 30, y + 20), (x - 50, y + 16)], t=.6), "#f0ece4", light=L,
             shade="#9a948a", core=.12, ink=10, R=20, spec=(.2, 10))
        p.stroke([(x - 50, y + 12), (x + 46, y + 8)], 6, 6, "#c86a4a", alpha=.9, taper=(0, 0))

def s4_hero(stt):
    """stt: (pose 'enter' | 'sniff' | 'shrug', blink). From the stairs the body is foreshortened: a big head, a short torso, short thighs"""
    pose, bl = stt
    p = Plane()
    hx, hy, r = HERO4
    L, rd = L4, RD4
    G.contact(p, 420, 1290, 190, 34, alpha=.6, blur=18)
    s4_legs(p, L, rd)
    def prop(pp):   # the notebook pinned under his far arm, on edge against his side (the drop stain)
        G.notebook(pp, G.nb_quad(258, 960 if pose != "shrug" else 905, 230, -78, persp=(.08, 0)), L, rd, "drop", thick=(-10, 8))
    kw = dict(ink=12, bottom=2.55, w=1.0, prop=prop)
    if pose == "enter":
        spec = HSPEC(eyes="closed" if bl else "open", lid=.15, brows="calm", mouth="flat", mouth_w=.6, look=(.25, -.25))
        arms = [dict(sh="far", hand=(262, 1052), bend=-.15, hr=46), dict(sh="near", hand=(590, 1050), bend=.2, hr=46)]
        out = G.hero(p, hx, hy, r, 28, -16, spec, L, rd, arms=arms, **kw)
    elif pose == "sniff":
        spec = HSPEC(eyes="closed", brows="up", mouth="flat", mouth_w=.4)
        arms = [dict(sh="far", hand=(262, 1052), bend=-.15, hr=46)]
        out = G.hero(p, hx, hy, r, 28, -10, spec, L, rd, arms=arms, shrug=.15, **kw)
        nose = out["nose"]
        # his near forearm up across the face: the cuff right under his nose
        G.sleeve(p, out["near"], (nose[0] + 70, nose[1] + 48), L, rd, 46, ink=12, bend=.55)
        for k in (-1, 0, 1):   # the sniff ticks
            p.stroke([(nose[0] - 30, nose[1] - 30 + k * 20), (nose[0] - 58, nose[1] - 42 + k * 26)], 4, 1.6, INK_W, alpha=.85, taper=(0, .6))
    else:
        spec = HSPEC(eyes="closed" if bl else "open", lid=.3, brows="raised", mouth="flat", mouth_w=.45, look=(.0, -.2))
        arms = [dict(sh="far", hand=(272, 1000), bend=-.2, hr=46), dict(sh="near", hand=(672, 830), bend=-.35, hr=46)]
        out = G.hero(p, hx, hy, r, 22, -16, spec, L, rd, arms=arms, shrug=.85, **kw)
    return [p]

def s4_rail(stt):
    """we are on the stairs: the near banister, dark wood, out of focus at the left and bottom-right edges"""
    p = Plane()
    L = (.3, -.5, .8)
    form(p, poly([(-40, 1500), (300, H + 60), (230, H + 60), (-40, 1590)]), "#5a3420", light=L, shade="#2a160e", core=.1, grad=.6, ink=8, R=20)
    for (x0, y0, x1) in ((40, 1530, 60), (150, 1620, 170)):
        form(p, poly([(x0 - 20, y0), (x0 + 20, y0), (x1 + 26, H + 40), (x1 - 26, H + 40)]), "#6a3e26", light=L, shade="#2a160e", core=.12, grad=.7, ink=8, R=16)
    form(p, poly([(1000, 1560), (W + 40, 1520), (W + 40, 1610), (1010, 1640)]), "#5a3420", light=L, shade="#2a160e", core=.1, grad=.6, ink=8, R=20)
    form(p, poly([(1030, 1620), (1066, 1615), (1080, H + 40), (1040, H + 40)]), "#6a3e26", light=L, shade="#2a160e", core=.12, grad=.7, ink=8, R=16)
    p.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 7); p.a = cv2.GaussianBlur(p.a, (0, 0), 7)
    return [p]

def s4_dog(stt):
    pose, tl = stt
    p = Plane()
    G.contact(p, 760, 1290, 200, 30, alpha=.55, blur=16) if hasattr(G, "contact") else None
    dog(p, pose, tl, L4, RD4, eyes="bliss" if pose == "up" else "open")
    return [p]

def s4_L():
    lx, ly = LAMP4
    return dict(core=[(lx, ly, 160, (1, .86, .6), .75)], glow=[(lx, ly, 900, (1, .74, .44), .42, 1.6), (200, 220, 500, (.7, .85, 1.0), .14, 2.0)],
                haze=[(420, 760, (1, .82, .6), .1)], bloom=(.78, .34, (1, .8, .55)), vig=.2, vig_col=(.08, .04, .03), sat=1.0)

S4 = Shot(4, s4_bg, dict(mum=s4_mum, lamp=s4_lamp, hero=s4_hero, dog=s4_dog, rail=s4_rail), s4_L,
          dict(mum=("phone", False), lamp=0, hero=("enter", False), dog=("rug", 0.0)), median=44,
          keep=dict(hero=.75, dog=.8, mum=.6), toe=(.36, 4.0))

def shot4(c, f, st):
    beats = bool(st.get("actors"))
    hd = on_screen(st, "hero", "enter_34R_high" if f < 357 else ("sleeve_sniff" if f < 389 else "shrug_blank"))
    pose = {"enter_34R_high": "enter", "sleeve_sniff": "sniff", "shrug_blank": "shrug"}.get(hd, "enter")
    md = on_screen(st, "mum", "sofa_phone" if f < 342 else "nosepinch_phone")
    dd = on_screen(st, "dog", "rug_lift_head" if f < 342 else "jumpup_sniff")
    dpose = "up" if dd == "jumpup_sniff" else "rug"
    ph = ((f - 342) % 8) / 8.0 if dpose == "up" else ((f % 40) / 40.0)
    tl = round(math.sin(2 * math.pi * ph) * 2) / 2.0 if dpose == "up" else round(math.sin(2 * math.pi * ph) * 2) / 4.0
    dy = ch(st, "hero", "dy", breath(f, 2.5, 200))
    # the overshoot on the swaps (blend 1.05 / 1.06) as a small push of the new drawing
    def pop(aid):
        b = ch(st, aid, "blend", 1.0); return 1.0 + max(0.0, b - 1.0) * .6
    items = [("lamp", 0), ("mum", ("pinch" if md == "nosepinch_phone" else "phone", blink(st, "mum") or (not beats and 309 <= f < 312))),
             # hero and dog drawn 1.25x about the floor line (the hero leads: >= 35 % of the width); the dog keeps its nose at his pocket
             # lifted 66 px so the feet, paws and the dog stay above the band under the 1.124 push (picture y <= 1238)
             ("hero", (pose, blink(st, "hero") or (not beats and 317 <= f < 320)), dict(dy=dy - 66, scale=1.25 * pop("hero"), about=(420, 1290))),
             ("dog", (dpose, tl), dict(dy=-66, scale=1.25 * pop("dog"), about=(740, 1290))), ("rail", 0)]
    frame(c, st, S4, items)
    tag(c, st, "tag_proverb", "Based on an old proverb")


# ====================================================================== SHOT 24: the payoff, close, two in depth at the bench under the lamp
HERO24 = (705, 610, 168)
TINK24 = (330, 560, 116)
NB24 = dict(x=540, y=905, w=420, ang=3.0)
LAMP24 = (545, 300)
L24 = (.22, -.38, .88)

def s24_bg():
    ws = G.Workshop()
    cam = ws.cam_at((2.9, 1.35, .2), (2.9, .85, 3.2), 880)
    r = ws.render(cam, "lamp", scale=2)
    img = np.asarray(r["img"], np.float32)
    return cv2.GaussianBlur(img, (0, 0), 7)

def s24_bench(stt):
    """the near bench top under the lamp, running out of the bottom of the frame: grain toward us, the lamp pool, a sheet of sketches,
    a pencil, shavings, a soldering-iron stand and the little robot at the right"""
    p = Plane()
    L = L24
    top = poly([(-20, 1096), (W + 20, 1090), (W + 20, H + 20), (-20, H + 20)])
    p.grad(top, [(0, "#d89a5a"), (.35, "#b8743e"), (1, "#7a4626")], (540, 1100), (540, H))
    tm = rast(top).full()
    vp = (560, 300)
    for k in range(-14, 26):
        xb = -900 + k * 105
        p.stroke([vp, (xb, H + 40)], 2.2, 2.2, "#6a3a1e", alpha=.5, clip=tm, taper=(0, 0))
    r_ = np.random.default_rng(24)
    for k in range(220):
        x = r_.uniform(-50, W + 50); y = r_.uniform(1100, H); ln = r_.uniform(20, 90) * (1 + (y - 1100) / 600)
        dx = (x - vp[0]) / (y - vp[1])
        p.stroke([(x, y), (x + dx * ln, y + ln)], 1.6, 1.6, "#5a3018", alpha=.3, clip=tm, taper=(.3, .3))
    p.stroke([(-20, 1096), (W + 20, 1090)], 7, 7, "#f2c890", alpha=.9, taper=(0, 0))     # the lit far edge (rim from the lamp)
    p.add(ellipse(540, 1180, 520, 120), (.5, .32, .14), alpha=.5, blur=60, clip=tm)        # the lamp pool on the wood
    # a sketch sheet, a pencil, shavings
    sheet = poly([(60, 1500), (420, 1470), (470, 1760), (90, 1800)])
    form(p, sheet, "#f4ead6", light=L, shade="#b8a688", core=.06, grad=.5, ink=6, R=20)
    sm = rast(sheet).full()
    p.grad(sheet, [(0, "#fff4e0"), (1, "#c8b494")], (300, 1470), (120, 1800), alpha=.6)
    for k in range(7): p.stroke([(110 + k * 8, 1530 + k * 36), (400 + k * 6, 1505 + k * 36)], 2.2, 2.2, "#3a4a7a", alpha=.45, clip=sm)
    p.stroke([(150, 1650), (260, 1600), (330, 1700)], 3, 3, "#3a4a7a", alpha=.6, clip=sm)
    for (x, y) in ((170, 1560), (300, 1730), (390, 1600)):   # little boxes and wheels of a robot sketch
        p.stroke([(x - 30, y - 20), (x + 30, y - 22), (x + 31, y + 20), (x - 29, y + 22), (x - 30, y - 20)], 2.6, 2.6, "#3a4a7a", alpha=.6, clip=sm)
        p.stroke([(x - 18, y + 34), (x - 10, y + 28), (x - 4, y + 36), (x - 12, y + 42), (x - 18, y + 34)], 2.2, 2.2, "#3a4a7a", alpha=.6, clip=sm)
    p.multiply(sheet, (.8, .74, .7), alpha=.5, blur=30, clip=sm)
    G.pencil_2d(p, (520, 1640), (760, 1560), 22, L, (0, -1), ink=6)
    for k in range(14):
        x, y = r_.uniform(600, 1000), r_.uniform(1620, 1880)
        p.stroke([(x, y), (x + 20, y - 10), (x + 30, y + 6)], 5, 2, "#e8c08a", alpha=.85, taper=(.2, .4))
    # the little wheeled robot (the tinkerer's), right
    RY = 240   # the robot sits BELOW the caption band (its head top ~1484 > 1440 at every camera scale)
    form(p, poly([(820, 1330 + RY), (1010, 1320 + RY), (1020, 1470 + RY), (812, 1480 + RY)]), "#6a9aa8", light=L, shade="#2a4a58", core=.12, grad=.7, ink=8, R=20, spec=(.3, 10))
    form(p, ellipse(915, 1290 + RY, 56, 46), "#e8e2d4", light=L, shade="#9a9488", core=.12, ink=8, R=30)
    for ex in (895, 937): p.flat(ellipse(ex, 1290 + RY, 9, 11), "#2a2a30")
    for wx in (840, 990):
        form(p, ellipse(wx, 1482 + RY, 40, 40), "#2a2a30", light=L, shade="#0a0a10", core=.1, ink=7, R=20)
        p.flat(ellipse(wx, 1482 + RY, 14, 14), "#a8a8b0")
    return [p]

def s24_tink(stt):
    """stt: ('sniff' | 'pinch')"""
    p = Plane()
    hx, hy, r = TINK24
    rd = rd_to(TINK24[:2], LAMP24)
    if stt == "sniff":
        spec = HSPEC(eyes="closed", brows="up", mouth="o", mouth_w=.3)
        out = G.builder(p, hx + 34, hy + 36, r, 52, 24, spec, L24, rd, which="tinkerer", ink=10, bottom=5.0, lean=.2,
                        arms=[dict(sh="near", hand=(480, 830), bend=.25, hr=34)])
        nx, ny = out["nose"]
        for k in (-1, 0, 1):
            p.stroke([(nx + 30, ny + 10 + k * 18), (nx + 60, ny + 22 + k * 24)], 4, 1.6, INK_W, alpha=.85, taper=(0, .6))
    else:
        spec = HSPEC(eyes="squint", brows="angry", mouth="grit", mouth_w=.45)
        out = G.builder(p, hx, hy - 6, r, 30, 4, spec, L24, rd, which="tinkerer", ink=10, bottom=5.0, lean=-.05)
        nose = out["nose"]
        G.sleeve(p, out["near"], (nose[0] + 6, nose[1] + 34), L24, rd, 34, ink=10, bend=.35, col=G.OUTFIT["tinkerer"]["top"],
                 shade=G._sh(G.OUTFIT["tinkerer"]["top"]), roll=.5)
        G.pinch_hand(p, nose, r, L24, rd, ink=10, side=1)
        for k in (-1, 1):   # stink wiggles off the side of her head
            x0 = hx - r * 1.25; y0 = hy - 20 + k * 40
            p.stroke([(x0, y0), (x0 - 16, y0 - 14), (x0 - 4, y0 - 30), (x0 - 20, y0 - 46)], 4, 1.5, "#8a9a5a", alpha=.85, taper=(0, .5))
    return [p]

def s24_hero(stt):
    """stt: (pose 'up' | 'sniff' | 'smile', blink). Builder look: goggles up, pencil, rolled sleeves. The cover to us: every mark."""
    pose, bl = stt
    p = Plane()
    hx, hy, r = HERO24
    rd = rd_to(HERO24[:2], LAMP24)
    if pose == "up":
        q_ = G.nb_quad(NB24["x"], NB24["y"], NB24["w"], NB24["ang"], persp=(-.03, .02)); hands = ((292, 985), (800, 995))
        spec = HSPEC(eyes="closed" if bl else "open", lid=.12, brows="up", mouth="smile", mouth_w=.45, look=(-.7, .1))
        yaw, pitch, shrug = -30, 4, .1
    elif pose == "sniff":
        q_ = G.nb_quad(600, 830, 400, 12, persp=(-.02, .06)); hands = ((420, 830), (790, 900))
        spec = HSPEC(eyes="closed", brows="up", mouth="flat", mouth_w=.3)
        yaw, pitch, shrug = -24, -10, .1
    else:
        q_ = G.nb_quad(NB24["x"] + 10, NB24["y"] + 30, NB24["w"], NB24["ang"] - 4, persp=(-.03, .02)); hands = ((300, 1010), (808, 1015))
        spec = HSPEC(eyes="closed" if bl else "happy", brows="up", mouth="smile", mouth_w=.7, marks=("blush",))
        yaw, pitch, shrug = -26, 6, .8
    # the elbows bow OUT past the cover's sides so both white forearms (rolled sleeves) show beside it, never over the title
    arms = [dict(sh="near", hand=hands[0], bend=-.75, hr=48), dict(sh="far", hand=hands[1], bend=.15, hr=48)]
    # CONT-01: the builder look from 18 on has BOTH sleeves rolled: roll high so the white forearms show before the book
    out = G.hero(p, hx, hy, r, yaw, pitch, spec, L24, rd, ink=12, bottom=4.0, look="builder", arms=arms, shrug=shrug, sleeves="rolled", roll_at=.34)
    # the book over the arms, the ball hands back on its edges (never over the title)
    G.notebook(p, q_, L24, rd, "sketched", thick=(8, 12), gloss=.15)
    G.ball(p, hands[0][0], hands[0][1], 48, L24, rd); G.ball(p, hands[1][0], hands[1][1], 48, L24, rd)
    if pose == "sniff":
        nx, ny = out["nose"]
        for k in (-1, 0, 1):
            p.stroke([(nx - 34, ny - 18 + k * 18), (nx - 62, ny - 30 + k * 24)], 4, 1.6, INK_W, alpha=.85, taper=(0, .6))
    return [p]

def s24_L():
    lx, ly = LAMP24
    return dict(core=[(lx, ly, 180, (1, .84, .56), .8)], glow=[(lx, ly, 1100, (1, .7, .4), .44, 1.6), (lx, 1180, 700, (1, .72, .42), .2, 2.0)],
                haze=[(380, 700, (1, .8, .55), .12)], bloom=(.76, .36, (1, .78, .5)), vig=.2, vig_col=(.08, .04, .03), sat=1.0,
                motes=dict(box=(200, 150, 900, 700), n=36, seed=24, col="#ffe8c0", k=.4))

S24 = Shot(24, s24_bg, dict(tink=s24_tink, hero=s24_hero, bench=s24_bench), s24_L,
           dict(tink="sniff", hero=("up", False), bench=0), median=44, keep=dict(hero=.75, tink=.7), toe=(.5, 6.0, .024))

def shot24(c, f, st):
    beats = bool(st.get("actors"))
    hd = on_screen(st, "hero", "cover_up_34L" if f < 2361 else ("cover_sniff" if f < 2376 else "shrug_smile"))
    pose = {"cover_up_34L": "up", "cover_sniff": "sniff", "shrug_smile": "smile"}.get(hd, "up")
    td = on_screen(st, "tinkerer", "lean_in_sniff" if f < 2346 else "nosepinch")
    tst = "pinch" if td == "nosepinch" else "sniff"
    def pop(aid):
        b = ch(st, aid, "blend", 1.0); return 1.0 + max(0.0, b - 1.0) * .6
    hb = blink(st, "hero") or (not beats and 2409 <= f < 2412)
    items = [("tink", tst, dict(dy=ch(st, "tinkerer", "dy", 0.0), scale=pop("tinkerer"), about=(TINK24[0], TINK24[1] + 300))),
             ("hero", (pose, hb), dict(dy=ch(st, "hero", "dy", 0.0), scale=pop("hero"), about=(HERO24[0], HERO24[1] + 500))),
             ("bench", 0)]
    frame(c, st, S24, items)
    with SL.camera(c, st):   # the lamp's soft flicker (light channel, calm part only)
        fl = light_ch(st, "lamp", 0.0)
        if abs(fl) > .002:
            pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus if fl > 0 else skia.BlendMode.kMultiply)
            k = abs(fl) * 4
            col = skia.Color4f(1, .8, .5, k) if fl > 0 else skia.Color4f(1 - k * .5, 1 - k * .5, 1 - k * .5, 1)
            pt.setShader(skia.GradientShader.MakeRadial(LAMP24, 900, [col, skia.Color4f(1, .8, .5, 0) if fl > 0 else skia.Color4f(1, 1, 1, 1)]))
            c.drawRect(skia.Rect.MakeWH(W, H), pt)
    tag(c, st, "tag_chartrand", "Chartrand & Bargh, 1999")

# ====================================================================== registry
import placeholder as PH
SHOTS = {str(k): v for k, v in PH.shots_for("A").items()}
SHOTS.update({"1": shot1, "2": shot2, "3": shot3, "4": shot4, "24": shot24})
