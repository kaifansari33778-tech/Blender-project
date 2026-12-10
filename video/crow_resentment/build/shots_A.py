"""shots_A.py - Artist A: crow_resentment shots 1-12 (the stone, the grudge, the stake-out, the attack, the eye at the window).

Every shot = a few kept pictures (one per drawing state): the yard from build/crow_cast.Yard (blurred for depth) + painted figures
(crow_cast.Crow, boy, stone ...), the light pass and ONE fixed grade per shot (measured on its reference state; black point <= .05),
each layer finished over the bg and cut to its own alpha, so small moves (breath, a slide, a flying stone) are placed per frame
without re-baking. Drawings come from beats_full.json: st["actors"][id]["drawing"] -> "drawing_b" at blend >= .5 (on_screen()),
eased in-betweens are drawn by blend (quantised states). The camera drift is the beats' own (scenelib.camera).
Captions are never drawn here. Preview: python3 build/shots_A.py still <global frame> [...]  -> work/A/f<frame>.png"""
import os, sys, math, json, hashlib, glob
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import crow_cast as G
from crow_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, LIN, Crow, crow_cam, RIM_GOLD, BSPEC
import scenelib as SL

KP = G.Keeper(os.path.join(HERE, "cache_A"), "A1")
YARD = G.Yard()
RIM = RIM_GOLD

# ====================================================================== beats helpers
def act(st, aid):
    return (st.get("actors") or {}).get(aid) or {}

def on_screen(st, aid, default):
    """the drawing on screen: drawing_b once blend >= .5"""
    a = act(st, aid)
    d = a.get("drawing")
    if not d: return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return d

def pair(st, aid, default):
    """(drawing, drawing_b, blend) for eased in-betweens"""
    a = act(st, aid)
    d = a.get("drawing") or default
    return d, a.get("drawing_b") or d, float(a.get("blend") or 0.0)

def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    return default if v is None else v

def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def lerp(a, b, t): return a + (b - a) * t

def q(x, n):
    """quantise 0..1 to n steps (kept states)"""
    return round(max(0.0, min(1.0, x)) * n) / n

def overlay(st, oid):
    """an overlay dict from st['overlays'] {id: {... on, p}} when it is on"""
    ov = st.get("overlays") or {}
    o = ov.get(oid) if isinstance(ov, dict) else None
    if not isinstance(o, dict) or not o.get("on", True): return None
    return o

# ====================================================================== cache, Shot, frame (genius_habits pattern)
_ARR = {}
def arr_cache(name, fn, *extra):
    key = hashlib.sha1((name + G._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path):
        a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

class Shot:
    """bg(): raw float rgb full frame. layers: name -> fn(state) -> list of Planes. L: light-pass dict (or fn). ref: {layer: state}
    the reference picture the ONE grade is measured on. restore: {layer: sat} gives a layer its saturation back after the grade."""
    def __init__(self, n, bg, layers, L, ref, median=36.0, occl="ref", chroma=.9, restore=None, keep=None):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = n, bg, layers, L, ref, median, occl, chroma
        self.restore = restore or {}
        self.keep = keep or {}
        self._bg = None; self._prm = None; self._occl = None
        self.src = G._deep_src(bg) + "".join(G._deep_src(f) for f in layers.values()) + repr(L if not callable(L) else G._deep_src(L))[:4000]
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn, self.src[:0])
        return self._bg
    def occl(self):
        """what hides the sun's core glow: occl='ref' = the union alpha of the reference figures (kept on disk)"""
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
    def L_of(self):
        return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return G.grade_params(G.light_pass(img, self.L_of(), self.occl()), self.median)
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return G.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = G.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep:
                # the crow's own blue-black and violet sheen: the painted colours under the same fixed tone curve, WITHOUT the warm
                # light pass / warm darks, mixed back in inside its mask (the lead gate: the crow went brown-olive under the warm grade)
                k = self.keep[nm]
                true = D.soften(G.grade_fixed(np.clip(img, 0, 1), self.prm()), .3, 1.0)
                am = cv2.GaussianBlur(np.clip(a, 0, 1), (0, 0), 1.5)[..., None] * k
                fin = fin * (1 - am) + true * am
            if nm in self.restore: fin = G.restore(fin, a, self.restore[nm])
            return G.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.restore.get(nm)), repr(self.keep.get(nm)))

def frame(c, st, S, items):
    """the finished bg under the beats' camera, then items [(layer, state, dict(dx, dy, alpha, scale, about, rot))] in order"""
    with SL.camera(c, st):
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            G.put(c, S.layer(nm, stt), **kw)

def breath(f, amp=2.5, period=130.0, ph=0.0):
    return amp * math.sin(2 * math.pi * (f / period + ph))

def yard_img(name, cam, season="autumn", blur=0.0, **kw):
    """a yard picture (raw, before the light pass) kept on disk"""
    def mk():
        r = YARD.render(cam, season, **kw)
        img = r["img"]
        if blur: img = cv2.GaussianBlur(img, (0, 0), blur)
        return img
    return arr_cache("yard_" + name, mk, tuple(np.round(cam.e, 4)), tuple(np.round(cam.fwd, 4)), cam.f, cam.cx, cam.cy, season, blur, sorted(kw.items()))

def yard_info(cam, season="autumn", **kw):
    """the screen points of a yard view (cheap: from the layout, no render)"""
    pts = {}
    for k, P in dict(post_top=G.POST_TOP, stone=G.STONE, door=((G.DOOR[0] + G.DOOR[1]) / 2, (G.DOOR[2] + G.DOOR[3]) / 2, G.HOUSE_Z),
                     window=((G.WINDOW[0] + G.WINDOW[1]) / 2, (G.WINDOW[2] + G.WINDOW[3]) / 2, G.HOUSE_Z)).items():
        pts[k] = cam.pt(P)
    sun = cam.pt(tuple(np.array(cam.e) + np.array(G.SUN_W) * 100.0))
    return pts, sun

def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); d /= (np.linalg.norm(d) + 1e-9); return (float(d[0]), float(d[1]))

def gold_L(sun, k=1.0, haze=(700, 1500), motes=None, vig=.2, extra=()):
    """the autumn-afternoon light pass: the low sun behind, its glow, a warm haze band, bloom"""
    sx, sy = sun
    L = dict(core=[(sx, sy, 260, (1, .86, .58), .6 * k)], glow=[(sx, sy, 1100, (1, .66, .34), .36 * k, 1.7)] + list(extra),
             haze=[(haze[0], haze[1], (.98, .7, .44), .12 * k)], bloom=(.8, .38, (1, .82, .56)), vig=vig, sat=1.0)
    if motes: L["motes"] = motes
    return L

def grey_L(src=(700, 150), k=1.0, vig=.2):
    """the overcast light: a soft bright patch of cloud behind, cool haze, little bloom"""
    sx, sy = src
    return dict(glow=[(sx, sy, 1000, (.9, .92, 1.0), .22 * k, 1.8)], haze=[(600, 1500, (.78, .82, .9), .1)],
                bloom=(.86, .2, (.92, .94, 1.0)), vig=vig, sat=1.0, vig_col=(.1, .09, .14))

# ====================================================================== shared painters
FILL_L = (-.3, -.5, .7)          # the soft key from the sky in front (the sun is behind, it is the rim)

def crow_at(p, cx, cy, ppu, view_yaw, view_pitch, L, rd, anchor=(0, 3.0, 0), rim=RIM, ink=10, rim_k=1.0, detail=1.0, f=2400.0, **kw):
    cam = crow_cam(view_yaw, view_pitch, cx, cy, ppu, anchor=anchor, f=f)
    cr = Crow(**kw)
    cr.paint(p, cam, L=L, rd=rd, ink=ink, rim=rim, rim_k=rim_k, detail=detail)
    cr.cam_ = cam
    return cr

def crow_pt(cr, P):
    return cr.cam_.pt(cr._W(P))

WOOD, WOOD_SH, WOOD_DK = "#8a6a4e", "#3a2a24", "#5a4236"

def post2d(p, x, top, bot, w, L, rd, ink=10, cap=True, seed=0, rim=RIM, persp=0.0):
    """the weathered fence post seen close (a square column: lit face + side face, grain, a flat cap overhanging)"""
    r_ = np.random.default_rng(seed)
    side = w * .35
    face = poly([(x - w / 2, top), (x + w / 2, top), (x + w / 2 * (1 + persp), bot), (x - w / 2 * (1 + persp), bot)])
    sidep = poly([(x + w / 2, top), (x + w / 2 + side, top - side * .25), (x + w / 2 * (1 + persp) + side, bot), (x + w / 2 * (1 + persp), bot)])
    form(p, sidep, mix(WOOD, "#000000", .35), light=L, shade=WOOD_SH, core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=max(3, w * .05), ink=ink, R=w * .2)
    m = form(p, face, WOOD, light=L, shade=WOOD_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=max(3, w * .04), ink=ink, R=w * .4)
    mm = m.full()
    for k in range(int(5 + w / 30)):
        gx = x - w / 2 + r_.uniform(.08, .92) * w
        pts = [(gx + r_.uniform(-3, 3) + w * .02 * math.sin(t * 3 + k), top + (bot - top) * t) for t in np.linspace(0, 1, 9)]
        p.stroke(pts, max(1.5, w * .012), max(1, w * .008), WOOD_SH, alpha=r_.uniform(.25, .55), clip=mm, taper=(.2, .2))
    for k in range(2):
        kx, ky = x + r_.uniform(-.25, .25) * w, top + (bot - top) * r_.uniform(.25, .8)
        p.flat(ellipse(kx, ky, w * .05, w * .09), WOOD_SH, alpha=.6, clip=mm)
    p.multiply(poly([(x - w / 2, top), (x + w / 2, top), (x + w / 2, top + w * .4), (x - w / 2, top + w * .4)]), (.55, .45, .45), alpha=.5, blur=w * .1, clip=mm)
    if cap:
        cw = w * 1.25; ch_ = w * .16
        capp = poly([(x - cw / 2, top - ch_), (x + cw / 2, top - ch_), (x + cw / 2 + side, top - ch_ - side * .25), (x + cw / 2 + side, top - side * .25),
                     (x + cw / 2, top), (x - cw / 2, top)])
        form(p, capp, mix(WOOD, "#ffffff", .05), light=L, shade=WOOD_SH, core=.1, rim=rim, rim_dir=rd, rim_px=max(3, w * .05), ink=ink, R=w * .2)
        topf = poly([(x - cw / 2, top - ch_), (x - cw / 2 + side * .9, top - ch_ - side * .35), (x + cw / 2 + side, top - ch_ - side * .3), (x + cw / 2, top - ch_)])
        form(p, topf, mix(WOOD, "#f4d8a8", .25), light=L, shade=WOOD_SH, core=.1, rim=rim, rim_dir=rd, rim_px=max(3, w * .06), ink=ink * .8, R=w * .2)
    return m

def boy_fig(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    kw.setdefault("ink", 13)
    return G.boy(p, hx, hy, r, yaw, pitch, spec, L, rd, rim=RIM if kw.pop("gold", True) else G.RIM_SILVER, **kw)

def stone_in(p, h, rx, L, rd, dx=0, dy=-1):
    """the stone sunk in a ball hand (only its pale band shows above the fingers)"""
    G.stone(p, h[0] + dx * rx * .4, h[1] + dy * rx * .55, rx, L, rd, ink=6, rot=-20)

def contact(p, x, y, rx, ry, a=.55, blur=10):
    p.flat(ellipse(x, y, rx, ry), (.14, .08, .06), alpha=a, blur=blur)

def grass_tufts(p, box, n, L, rd, seed=0, col="#c8a040", dk="#6a4a1a", h=(30, 70), leaf=0.0):
    """near-lens grass blades and a few leaves (soft: drawn on a plane the bake blurs if asked)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); hh = r_.uniform(*h); lean = r_.uniform(-.4, .4)
        p.stroke([(x, y), (x + lean * hh * .4, y - hh * .6), (x + lean * hh, y - hh)], max(2, hh * .07), 1, mix(col, dk, r_.uniform(0, .7)), alpha=.95, taper=(0, .9))
    for _ in range(int(leaf)):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); s = r_.uniform(14, 26); a = r_.uniform(0, 180)
        lf = ellipse(x, y, s, s * .45, rot=a)
        form(p, lf, mix("#d8742a", "#f0a040", r_.random()), light=L, shade="#6a2a10", core=.1, rim=RIM, rim_dir=rd, rim_px=3, ink=3, R=s * .4)
        p.stroke([(x - s * .8 * math.cos(math.radians(a)), y - s * .8 * math.sin(math.radians(a))), (x + s * .8 * math.cos(math.radians(a)), y + s * .8 * math.sin(math.radians(a)))],
                 1.5, 1, "#6a2a10", alpha=.6, taper=(0, 0))

_LEAF = {}
def leaf_fall(c, f, n, seed, box, size=(10, 18), speed=(1.2, 2.2), alpha=.9, blur=0.0, phase=None):
    """live falling leaves (painted per frame, cheap skia ovals): a looping fall with a sway"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); s = r_.uniform(*size); sp = r_.uniform(*speed); ph = r_.uniform(0, 6.28)
        col = [(.86, .46, .16), (.95, .62, .24), (.72, .32, .12)][i % 3]
        yy = y0 + ((y - y0) + sp * f) % (y1 - y0)
        xx = x + 40 * math.sin(f / 31.0 + ph) - .3 * sp * f % 1
        rot = 40 * math.sin(f / 19.0 + ph)
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], alpha))
        if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        c.save(); c.translate(xx, yy); c.rotate(rot); c.scale(1, .35 + .3 * abs(math.sin(f / 13.0 + ph)))
        c.drawOval(skia.Rect.MakeLTRB(-s, -s * .5, s, s * .5), pt)
        c.restore()

# ====================================================================== SHOT 1 (0-78): the boy mid-throw, big; the crow small on its post behind
S1_CAM = lambda: YARD.cam_at((5.5, .55, 2.0), (-1.0, 1.5, 7.0), f=700)
S1_CROW = (240, 960, 62)                    # the crow's feet on the post top (x, y) and px per crow unit
S1_BOY = (690, 760, 178)                    # head x, y, r
def s1_bg():
    cam = S1_CAM()
    img = yard_img("s1", cam, "autumn", blur=3.0, skip=("post",))
    p = Plane()
    pts, sun = yard_info(cam)
    rd = rd_to((300, 900), sun)
    post2d(p, S1_CROW[0], S1_CROW[1] + 12, 1290, 52, FILL_L, rd, ink=7, seed=1)
    contact(p, S1_CROW[0] + 10, 1292, 60, 10, a=.5, blur=6)
    contact(p, 760, 1890, 420, 60, a=.35, blur=30)
    q = Plane()
    grass_tufts(q, (-40, 1700, 1120, 1960), 160, FILL_L, rd, seed=2, h=(60, 150), leaf=10)
    img = D.compose([(p, {})], base=img)
    qq = D.compose([(q, {})], base=np.zeros_like(img))
    qa = cv2.GaussianBlur(q.a, (0, 0), 5)[..., None]; qrgb = cv2.GaussianBlur(q.rgb, (0, 0), 5)
    return img * (1 - qa) + qrgb
def s1_L():
    pts, sun = yard_info(S1_CAM())
    return gold_L(sun, 1.0, haze=(800, 1500), motes=dict(box=(80, 300, 1000, 1200), n=36, seed=1, col="#ffe0b0", k=.45))
def s1_rd():
    pts, sun = yard_info(S1_CAM()); return rd_to(S1_BOY[:2], sun)
def s1_crow(stt):
    p = Plane()
    pts, sun = yard_info(S1_CAM())
    x, y, ppu = S1_CROW
    crow_at(p, x, y, ppu, -38, -6, FILL_L, rd_to((x, y - 250), sun), anchor=(0, 0, 0), pose="perch", head_yaw=-18, ink=7, seed=1)
    return [p]
def s1_boy(stt):
    p = Plane(); p.ink_k = 1.3
    hx, hy, r = S1_BOY; rd = s1_rd()
    if stt == "windup":
        stone_h = lambda pl, h: G.stone(pl, h[0] - r * .08, h[1] - r * .3, r * .24, FILL_L, rd, ink=6, rot=-30)
        G.boy(p, hx, hy, r, -32, -8, BSPEC(mouth="grit", brows="angry", look=(-.4, -.1)), FILL_L, rd, ink=13, rim=RIM,
              arms=[dict(sh="right", hand=(hx + r * 1.3, hy - r * 1.05), bend=.12, hand_under=stone_h, hr=r * .3),
                    dict(sh="left", hand=(hx - r * 1.9, hy + r * 1.9), bend=.15, hr=r * .3, before_head=False)])
    else:   # follow-through: the arm forward and down across him, the body twisted, the bobble flying
        G.boy(p, hx - r * .15, hy + r * .12, r, -52, 4, BSPEC(mouth="grit", brows="angry", look=(-.6, .1)), FILL_L, rd, ink=13, rim=RIM,
              bobble_dx=r * .03, bobble_dy=0.0,      # critic A-1: the bobble stays seated on the crown (it floated 40 px off)
              arms=[dict(sh="left", hand=(hx + r * .9, hy + r * 3.2), bend=.25, hr=r * .3, front=False),
                    dict(sh="right", hand=(hx - r * 1.75, hy + r * 2.6), bend=.3, hr=r * .3, before_head=False)])
    return [p]
def s1_stone(stt):
    p = Plane()
    G.stone_smear(p, 560, 1010, 470, 960, 60, FILL_L)
    return [p]
S1 = Shot(1, s1_bg, dict(crow=s1_crow, boy=s1_boy, stone=s1_stone), s1_L, dict(crow=0, boy="windup"), median=40,
          restore=dict(crow=1.5, boy=1.15))

def shot1(c, f, st):
    lf = f
    b = on_screen(st, "boy", "throw_windup_34L")
    stt = "follow" if b == "throw_follow" else "windup"
    dy = ch(st, "boy", "dy", 0.0) + breath(f, 2.0, 110); rot = ch(st, "boy", "rot_add", 0.0)
    items = [("crow", 0), ("boy", stt, dict(dy=dy, rot=rot, about=(S1_BOY[0], S1_BOY[1] + S1_BOY[2] * 2)))]
    if on_screen(st, "stone", "in_hand") == "flying_smear":
        fl = ch(st, "stone", "fly", 0.0)
        # from the hand (510, 990) across, past the crow's left and out of frame
        x0, y0 = 515, 985; x1, y1 = -140, 560
        items.append(("stone", 0, dict(dx=(x1 - x0) * fl, dy=(y1 - y0) * fl)))
    frame(c, st, S1, items)
    with SL.camera(c, st):
        leaf_fall(c, f, 7, 11, (-40, -60, 1120, 1700), size=(9, 15), alpha=.85)

# ====================================================================== SHOT 2 (79-158): close on the calm crow; the stone whips past its crown
S2_CAM = lambda: YARD.cam_at((-.62, 1.62, .35), (2.4, .9, 8.0), f=900)
S2_C = (560, 1560, 190)          # feet (x, y), px per unit
def s2_bg():
    cam = S2_CAM()
    img = yard_img("s2", cam, "autumn", blur=9.0, skip=("post",))
    p = Plane()
    pts, sun = yard_info(cam)
    post2d(p, S2_C[0] - 20, S2_C[1] + 95, 2100, 380, FILL_L, rd_to((560, 1500), sun), ink=10, seed=2)
    return D.compose([(p, {})], base=img)
def s2_L():
    pts, sun = yard_info(S2_CAM())
    return gold_L(sun, 1.0, haze=(900, 1500), motes=dict(box=(60, 200, 1020, 1100), n=30, seed=2, col="#ffe0b0", k=.45))
def s2_crow(stt):
    p = Plane()
    pts, sun = yard_info(S2_CAM())
    x, y, ppu = S2_C
    crow_at(p, x, y, ppu, 42, 2, FILL_L, rd_to((x, y - 700), sun), anchor=(0, 0, 0), pose="perch", head_yaw=12,
            eyes="closed" if stt == "blink" else "open", ink=11, seed=2)
    return [p]
S2_STONE = (300, 245)            # where the stone is drawn in its layer (inside the frame: a sprite is cut to the frame when kept)
def s2_stone(stt):
    """critic A-2: the stone readable at phone size, ~80 px across, with a 170 px smear, passing just over the crown (not the beak)"""
    p = Plane()
    sx, sy = S2_STONE
    tail = [(sx - 190, sy + 10), (sx - 95, sy + 4), (sx - 10, sy)]
    p.stroke(tail, 8, 70, "#3a302e", alpha=.6, taper=(.9, 0), blur=3)          # a dark streak: it reads against the bright sky
    p.stroke(tail, 4, 40, "#e8e0d4", alpha=.55, taper=(.9, 0), blur=2)          # its pale core
    for k, dy in enumerate((-22, 0, 22)):                                        # speed lines
        p.stroke([(sx - 240 + k * 20, sy + dy), (sx - 70, sy + dy * .8)], 4, 4, "#fff4e0", alpha=.5, taper=(.5, .5))
    G.stone(p, sx, sy, 50, FILL_L, (.2, -1), ink=10, rot=-4, ry=34)
    return [p]
S2 = Shot(2, s2_bg, dict(crow=s2_crow, stone=s2_stone), s2_L, dict(crow="open"), median=36, restore=dict(crow=1.3), keep=dict(crow=.75))

def shot2(c, f, st):
    blink = bool(act(st, "crow").get("blink"))
    dy = ch(st, "crow", "dy", 0.0)
    items = [("crow", "blink" if blink else "open", dict(dy=dy))]
    if on_screen(st, "stone", "off_left") == "smear_past":
        fl = ch(st, "stone", "fly", 0.0)
        x = 120 + 1180 * fl                      # visible on 103-106 at 356, 592, 828, 1064; off at 107
        items.append(("stone", 0, dict(dx=x - S2_STONE[0], dy=-30 * fl)))
    frame(c, st, S2, items)
    with SL.camera(c, st):
        leaf_fall(c, f, 5, 21, (-40, -60, 1120, 1500), size=(6, 10), alpha=.7, blur=3)


# ====================================================================== SHOT 3 (159-292): high over the crow's shoulder: the stone, then the first LOCK-ON
S3_CAM = lambda: YARD.cam_at((-.3, 2.6, -.2), (1.6, 0.0, 6.5), f=800)
S3_C = (360, 1360, 128)          # feet x, y, px per unit
S3_BOY = (800, 690, 96)
S3_STONE = (585, 1640)
def s3_bg():
    cam = S3_CAM()
    img = yard_img("s3", cam, "autumn", blur=2.0, skip=("post", "stone"))
    p = Plane()
    pts, sun = yard_info(cam)
    post2d(p, S3_C[0] + 10, S3_C[1] + 40, 2000, 200, FILL_L, rd_to((300, 1400), sun), ink=10, seed=3, persp=.12)
    contact(p, S3_STONE[0], S3_STONE[1] + 14, 60, 14, a=.4, blur=8)
    return D.compose([(p, {})], base=img)
def s3_L():
    pts, sun = yard_info(S3_CAM())
    return gold_L(sun, 1.0, haze=(700, 1300), motes=dict(box=(300, 200, 1040, 1100), n=34, seed=3, col="#ffe0b0", k=.45))
S3_HEAD = {"neutral": dict(head_yaw=-62, head_pitch=4), "mid": dict(head_yaw=-76, head_pitch=26), "down": dict(head_yaw=-90, head_pitch=52)}   # + = beak DOWN (critic A-3)
def s3_crow(stt):
    kind, crest = stt
    p = Plane()
    pts, sun = yard_info(S3_CAM())
    x, y, ppu = S3_C
    if kind == "lockon":
        kw = dict(pose="lockon", head_yaw=-72, head_pitch=6, head_roll=58, crest=crest, brow="glare", cond="sleek")
    else:
        kw = dict(pose="perch", crest=0.0, **S3_HEAD[kind])
    crow_at(p, x, y, ppu, -150, 30, FILL_L, rd_to((x, y - 600), sun), anchor=(0, 0, 0), ink=11, seed=3, **kw)
    return [p]
def s3_boy(stt):
    p = Plane(); p.ink_k = 1.2
    hx, hy, r = S3_BOY
    pts, sun = yard_info(S3_CAM()); rd = rd_to((hx, hy), sun)
    mouth = {0: "smile", 1: "flat", 2: "frown"}[stt]
    G.boy(p, hx, hy, r, -24, -6, BSPEC(mouth=mouth, brows="calm" if stt == 0 else "sad", look=(-.4, -.3)), FILL_L, rd, ink=9, rim=RIM,
          bottom=3.6, legs=dict(hem=3.4, ground=5.4, stance=.4),
          arms=[dict(sh="right", hand=(hx + r * 1.3, hy - r * 1.1), bend=.12, hr=r * .3), dict(sh="left", hand=(hx - r * 1.2, hy + r * 2.6), bend=-.1, hr=r * .3)])
    contact(p, hx + r * .2, hy + r * 5.45, r * 1.6, r * .3, a=.45, blur=4)
    return [p]
def s3_stone(stt):
    p = Plane()
    G.stone(p, S3_STONE[0], S3_STONE[1], 30, FILL_L, (.3, -1), ink=5, rot=8, view="top")
    return [p]
S3 = Shot(3, s3_bg, dict(crow=s3_crow, boy=s3_boy, stone=s3_stone), s3_L, dict(boy=0, stone=0, crow=("neutral", 0.0)), median=38,
          restore=dict(crow=1.3, boy=1.2), keep=dict(crow=.7))

def shot3(c, f, st):
    d0, d1, bl = pair(st, "crow", "ots_high_neutral")
    cur = d1 if bl >= .5 else d0
    if cur == "lockon_ots_high":
        cr = float(ch(st, "crow", "crest", 1.0))
        cst = ("lockon", min((0.0, .35, .7, 1.0, 1.08), key=lambda v: abs(v - cr)))
    elif cur == "look_down_stone":
        cst = ("mid", 0.0) if (d0 == "ots_high_neutral" and bl < .99) else ("down", 0.0)
    else:
        cst = ("neutral", 0.0)
    if d0 == "ots_high_neutral" and d1 == "look_down_stone" and abs(bl - .5) < .01: cst = ("mid", 0.0)
    cdy = ch(st, "crow", "dy", 0.0)
    b0, b1, bb = pair(st, "boy", "far_arm_up")
    bst = 0 if b1 == b0 else (0 if bb < .3 else (1 if bb < .75 else 2))
    if b0 == "far_smile_drain": bst = 2
    roll = ch(st, "stone", "roll", 1.0)
    items = [("stone", 0, dict(dx=-22 * (1 - roll), rot=-60 * (1 - roll), about=S3_STONE)),
             ("boy", bst, dict(dy=ch(st, "boy", "dy", 0.0))), ("crow", cst, dict(dy=cdy))]
    frame(c, st, S3, items)
    with SL.camera(c, st):
        leaf_fall(c, f, 6, 31, (300, -60, 1120, 1500), size=(6, 11), alpha=.8)
    o = overlay(st, "tag_marzluff")
    if o is not None: G.source_tag(c, o.get("text", "Marzluff et al., 2010"), float(o.get("p", 1.0)))

# ====================================================================== SHOT 4 (293-379): ECU profile on the eye: the boy reflected, the membrane
S4_CAM = lambda: YARD.cam_at((-.62, 1.62, .35), (2.4, .9, 8.0), f=900)
S4_HEAD = (360, 860, 470)        # head centre x, y, px per unit
def s4_bg():
    return yard_img("s4", S4_CAM(), "autumn", blur=16.0, skip=("post",))
def s4_L():
    pts, sun = yard_info(S4_CAM())
    L = gold_L(sun, .45, haze=(1500, 1900), vig=.24); L["haze"] = []; return L
def s4_crow_obj(mem):
    p = Plane()
    pts, sun = yard_info(S4_CAM())
    x, y, ppu = S4_HEAD
    cr = Crow(pose="perch", crest=.0, brow="glare", membrane=mem, seed=4)
    cr.build()
    cam = crow_cam(-90, 2, x, y, ppu, anchor=tuple(cr.hc))
    cr.paint(p, cam, L=FILL_L, rd=rd_to((x, y), sun), ink=16, rim=RIM, rim_px=12, rim_k=.8)
    return p, cr
def s4_crow(stt):
    p, cr = s4_crow_obj(stt / 10.0)
    if cr.eye_xy is not None and stt < 6:
        ex, ey = cr.eye_xy; er = cr.eye_r
        em = rast(ellipse(ex, ey, er * .93, er * .93), pad=4).full()
        q = Plane()
        # the fisheye reflection: a bright sky arc, the gold lawn, the tiny boy with his red cap, arm up (the only red)
        q.flat(ellipse(ex - er * .2, ey - er * .55, er * 1.1, er * .6), "#cfe6ee", alpha=.35, clip=em, blur=er * .08)
        q.flat(ellipse(ex - er * .1, ey + er * .55, er * 1.2, er * .55), "#d8a24a", alpha=.22, clip=em, blur=er * .08)
        # the boy, big in the iris (fisheye: his head fills about half of it): the ball face, the red cap, the coat, the raised arm
        bx, by, br = ex - er * .1, ey + er * .05, er * .37
        q.flat(ellipse(bx, by + br * 2.0, br * 1.5, br * 1.3), "#e8b030", alpha=.7, clip=em)
        q.stroke([(bx + br * 1.1, by + br * 1.4), (bx + br * 1.9, by - br * .6)], br * .55, br * .5, "#e8b030", alpha=.7, clip=em, taper=(0, 0))
        q.flat(ellipse(bx + br * 1.95, by - br * .75, br * .3, br * .3), "#f4f0ea", alpha=.75, clip=em)
        q.flat(ellipse(bx, by, br, br), "#f4f0ea", alpha=.8, clip=em)
        q.flat(ellipse(bx - br * .33, by + br * .05, br * .1, br * .14), "#1a1010", alpha=.85, clip=em)
        q.flat(ellipse(bx + br * .3, by + br * .05, br * .1, br * .14), "#1a1010", alpha=.85, clip=em)
        q.stroke([(bx - br * .3, by + br * .5), (bx + br * .3, by + br * .5)], br * .08, br * .08, "#1a1010", alpha=.8, clip=em, taper=(.2, .2))
        q.flat(spline([(bx - br * 1.08, by - br * .15), (bx - br * .9, by - br * .85), (bx, by - br * 1.15), (bx + br * .9, by - br * .85), (bx + br * 1.08, by - br * .15)], t=.6),
               "#e2402c", alpha=.92, clip=em)
        q.flat(ellipse(bx, by - br * 1.2, br * .3, br * .28), "#e2402c", alpha=.92, clip=em)
        q.stroke([(bx - br * 1.05, by - br * .2), (bx + br * 1.05, by - br * .2)], br * .22, br * .22, "#a82a1c", alpha=.8, clip=em, taper=(0, 0))
        q.stroke([(ex - er * .7, ey - er * .3), (ex - er * .3, ey - er * .75)], er * .06, er * .03, "#ffffff", alpha=.5, clip=em, taper=(.3, .3))
        p = G.over(p, q) if hasattr(G, "over") else p
    return [p]
S4 = Shot(4, s4_bg, dict(crow=s4_crow), s4_L, dict(crow=0), median=26, restore=dict(crow=1.3), keep=dict(crow=.85))

def shot4(c, f, st):
    d0, d1, bl = pair(st, "crow", "eye_ecu_profile_glare")
    mem = 0.0
    if d1 == "membrane_sweep" and d0 != d1: mem = max(0.0, min(1.0, bl))
    elif d0 == "membrane_sweep" and d1 != d0: mem = max(0.0, min(1.0, 1 - bl))
    elif d0 == "membrane_sweep": mem = max(0.0, min(1.0, bl))
    stt = int(round(mem * 10 / 2) * 2)          # 0, 2, 4, 6, 8, 10
    frame(c, st, S4, [("crow", stt)])
    o = overlay(st, "tag_marzluff")
    if o is not None: G.source_tag(c, o.get("text", "Marzluff et al., 2010"), float(o.get("p", 1.0)))

# ====================================================================== SHOT 5 (380-453): THE STAKE-OUT CAMERA: the crow big near left, the door beyond
S5_C = (262, 1470, 165)          # feet x, y, px per unit (Artist B: shots 13, 15, 30 lay the crow here)
def s5_cam(): return YARD.cam("STAKEOUT_CAM")
def s5_bg():
    cam = s5_cam()
    img = yard_img("s5", cam, "autumn", blur=1.5, skip=("post",))
    p = Plane()
    pts, sun = yard_info(cam)
    post2d(p, S5_C[0] + 8, S5_C[1] + 36, 2000, 220, FILL_L, rd_to((260, 1500), sun), ink=10, seed=5, persp=.1)
    return D.compose([(p, {})], base=img)
def s5_L():
    pts, sun = yard_info(s5_cam())
    return gold_L(sun, 1.0, haze=(800, 1300), motes=dict(box=(300, 300, 1040, 1100), n=34, seed=5, col="#ffe0b0", k=.45))
def s5_crow(stt):
    p = Plane()
    pts, sun = yard_info(s5_cam())
    x, y, ppu = S5_C
    if stt == "perch": kw = dict(pose="perch", head_yaw=-70, head_pitch=2)
    else: kw = dict(pose="hunch", cond="hunched", head_yaw=-76, head_pitch=-8, brow="glare")
    crow_at(p, x, y, ppu, -146, 14, FILL_L, rd_to((x + 100, y - 600), sun), anchor=(0, 0, 0), ink=11, seed=5, **kw)
    return [p]
S5 = Shot(5, s5_bg, dict(crow=s5_crow), s5_L, dict(crow="perch"), median=38, restore=dict(crow=1.3), keep=dict(crow=.7))

def shot5(c, f, st):
    d = on_screen(st, "crow", "stakeout_perched")
    stt = "hunch" if d == "stakeout_hunch" else "perch"
    bl = float(act(st, "crow").get("blend") or 0)
    dy = ch(st, "crow", "dy", 0.0) + (4 * (bl - 1) * 10 if stt == "hunch" and bl > 1 else 0)
    frame(c, st, S5, [("crow", stt, dict(dy=dy))])
    with SL.camera(c, st):
        leaf_fall(c, f, 8, 51, (300, -60, 1120, 1300), size=(7, 12), alpha=.85)


# ====================================================================== SHOT 6 (454-578): low at the post cap: the feet huge, the worm crosses the toes
S6_CAM = lambda: YARD.cam_at((-.2, 1.45, 1.0), (1.2, 4.2, 8.0), f=700)
S6_FEET = (560, 1600, 235)
S6_WORM = (170, 1585)
def s6_bg():
    cam = S6_CAM()
    img = yard_img("s6", cam, "autumn", blur=7.0, skip=("post", "fence"))
    p = Plane()
    pts, sun = yard_info(cam); rd = rd_to((540, 1500), sun)
    # the post cap: its front edge across the bottom of the frame, the lit top face going away
    top = poly([(-40, 1560), (1120, 1540), (1120, 1700), (-40, 1720)])
    m = form(p, top, mix(WOOD, "#f4d8a8", .2), light=FILL_L, shade=WOOD_SH, core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=8, ink=12, R=200)
    face = poly([(-40, 1720), (1120, 1700), (1120, 1960), (-40, 1960)])
    form(p, face, mix(WOOD, "#000000", .2), light=FILL_L, shade=WOOD_SH, core=.1, grad=.7, ink=12, R=300)
    r_ = np.random.default_rng(6)
    for k in range(14):
        y0 = r_.uniform(1565, 1700)
        p.stroke([(-40, y0), (400, y0 - 4 + r_.uniform(-3, 3)), (1120, y0 - 10)], r_.uniform(2, 4), 2, WOOD_SH, alpha=r_.uniform(.25, .5), clip=m.full(), taper=(.1, .1))
    p.stroke([(120, 1650), (260, 1646), (420, 1652)], 9, 4, "#1e140e", alpha=.9, clip=m.full(), taper=(.2, .4))     # the crack the worm came from
    return D.compose([(p, {})], base=img)
def s6_L():
    pts, sun = yard_info(S6_CAM())
    return gold_L(sun, 1.0, haze=(1100, 1600), motes=dict(box=(60, 200, 1020, 1300), n=30, seed=6, col="#ffe0b0", k=.45))
def s6_crow(stt):
    p = Plane()
    pts, sun = yard_info(S6_CAM())
    x, y, ppu = S6_FEET
    crow_at(p, x, y, ppu, 24, -24, FILL_L, rd_to((x, 300), sun), anchor=(0, 0, .45), f=1500, ink=12, seed=6,
            pose="perch", head_yaw=58, head_pitch=6, brow="glare", crest=.25)
    return [p]
def s6_worm(stt):
    kind, k = stt
    p = Plane()
    x, y = S6_WORM
    lift = {"crawl": 0.0, "lookup": 1.0, "leave": 0.0}[kind]
    pts = [(x + 135, y - 6 * math.sin(k * 2.1)), (x + 45, y + 6), (x - 45, y - 8 + 4 * math.sin(k * 2.1 + 1)), (x - 135, y + 2)]
    G.worm(p, [(x + (q[0] - x) * 1.3, q[1]) for q in pts], 44, FILL_L, (.3, -1), ink=7, rim=RIM, lift=lift, phase=k / 3.0)
    return [p]
S6 = Shot(6, s6_bg, dict(crow=s6_crow, worm=s6_worm), s6_L, dict(crow=0, worm=("crawl", 0)), median=36, restore=dict(crow=1.3, worm=1.3), keep=dict(crow=.7))

def shot6(c, f, st):
    d = on_screen(st, "worm", "worm_crawl")
    cyc = ch(st, "worm", "cyc", 0.0)
    k = int(math.floor((cyc % 1.0) * 3)) % 3
    crawl = ch(st, "worm", "crawl", 0.0); ex = ch(st, "worm", "exit", 0.0)
    x = 0.0 + 330 * crawl
    if d == "worm_lookup": wst = ("lookup", 0)
    elif d == "worm_leave": wst = ("leave", k); x = 330 + 520 * ex
    else: wst = ("crawl", k)
    if d != "worm_crawl" and d != "worm_leave": x = 330
    dy = -14 * math.sin(math.pi * min(1, x / 330.0)) if x <= 330 else 0      # over the toes
    cdy = ch(st, "crow", "dy", 0.0)
    frame(c, st, S6, [("crow", 0, dict(dy=cdy * .4)), ("worm", wst, dict(dx=x, dy=dy))])

# ====================================================================== SHOT 7 (579-702): over the crow's shoulder, the head tracks the boy in steps
S7_CAM = lambda: YARD.cam_at((-.6, 1.6, .2), (2.5, .9, 8.0), f=900)
S7_HEAD = (225, 560, 160)
S7_BOY = (560, 700, 94)          # start head x, y, r (travel moves x by +290)
S7_TRACK = [-52, -62, -72, -82, -88]
def s7_bg():
    return yard_img("s7", S7_CAM(), "autumn", blur=2.5, skip=("post",))
def s7_L():
    pts, sun = yard_info(S7_CAM())
    return gold_L(sun, 1.0, haze=(800, 1300), motes=dict(box=(300, 200, 1040, 1100), n=30, seed=7, col="#ffe0b0", k=.45))
def s7_crow(stt):
    p = Plane()
    pts, sun = yard_info(S7_CAM())
    x, y, ppu = S7_HEAD
    cr = Crow(pose="lockon", head_yaw=S7_TRACK[stt], head_pitch=4, head_roll=46, crest=1.0, brow="glare", seed=7); cr.build()
    cam = crow_cam(-158, 6, x, y, ppu, anchor=tuple(cr.hc))
    cr.paint(p, cam, L=FILL_L, rd=rd_to((x, y), sun), ink=12, rim=RIM)
    return [p]
def s7_boy(stt):
    kind, k = stt
    p = Plane(); p.ink_k = 1.2
    hx, hy, r = S7_BOY
    pts, sun = yard_info(S7_CAM()); rd = rd_to((hx, hy), sun)
    ground = hy + r * 5.4
    if kind == "dribble":
        st_ = (.1, .55, .3)[k]; bx = hx + r * (1.1 + .35 * k)
        legs = dict(hem=3.4, ground=5.4, stance=st_, bend=.2)
        arms = [dict(sh="left", hand=(hx - r * 1.5, hy + r * 1.9), bend=-.1, hr=r * .3), dict(sh="right", hand=(hx + r * 1.5, hy + r * 1.7), bend=.1, hr=r * .3)]
        spec = BSPEC(mouth="smile", look=(.5, .4))
    else:
        bx = hx + r * .9
        legs = dict(hem=3.4, ground=5.4, stance=.15)
        arms = [dict(sh="left", hand=(hx - r * .9, hy + r * 2.6), bend=-.1, hr=r * .3), dict(sh="right", hand=(hx + r * .95, hy + r * 2.6), bend=.1, hr=r * .3)]
        spec = BSPEC(mouth="flat", look=(.2, .2))
    contact(p, hx + r * .3, ground, r * 1.7, r * .3, a=.45, blur=5)
    G.boy(p, hx, hy, r, 35, 4, spec, FILL_L, rd, ink=9, rim=RIM, bottom=3.6, legs=legs, arms=arms)
    br = r * .55; by = ground - br * (1.0 if kind == "dribble" else 1.3)
    contact(p, bx, ground, br * 1.1, br * .25, a=.5, blur=4)
    form(p, ellipse(bx, by, br, br), "#f4f0ea", light=FILL_L, shade="#9a9aa8", core=.12, rim=RIM, rim_dir=rd, rim_px=4, ink=5, R=br)
    for a in (0, 72, 144, 216, 288):
        aa = math.radians(a + k * 40)
        p.flat(ellipse(bx + br * .55 * math.cos(aa), by + br * .55 * math.sin(aa), br * .22, br * .2), "#2a2a3a", clip=rast(ellipse(bx, by, br, br)).full())
    return [p]
S7 = Shot(7, s7_bg, dict(crow=s7_crow, boy=s7_boy), s7_L, dict(crow=0, boy=("dribble", 0)), median=38, restore=dict(crow=1.3, boy=1.2), keep=dict(crow=.7))

def shot7(c, f, st):
    d = on_screen(st, "crow", "ots_lockon_left")
    tr = ch(st, "crow", "track", 0.0)
    cst = 0 if d == "ots_lockon_left" else (4 if d == "lockon_hold" else int(round(min(4, max(0, tr)))))
    if d == "lockon_hold": cst = max(3, int(round(tr)))
    b = on_screen(st, "boy", "dribble_34R")
    trv = ch(st, "boy", "travel", 0.0)
    if b == "stop_ball": bst = ("stop", 0); trv = 1.0
    else: bst = ("dribble", int(math.floor((ch(st, "boy", "cyc", 0.0) % 1.0) * 3)) % 3)
    items = [("boy", bst, dict(dx=290 * trv, dy=ch(st, "boy", "dy", 0.0))), ("crow", cst)]
    frame(c, st, S7, items)
    with SL.camera(c, st):
        leaf_fall(c, f, 6, 71, (400, -60, 1120, 1300), size=(7, 12), alpha=.85)

# ====================================================================== SHOT 8 (703-811): the crow's view, high: the boy turns to look up
S8_CAM = lambda: YARD.cam_at((-.2, 1.95, 1.05), (1.3, 0.0, 3.6), f=800)
S8_BOY = (600, 900, 190)
def s8_bg():
    return yard_img("s8", S8_CAM(), "autumn", blur=4.0, skip=("post",))
def s8_L():
    pts, sun = yard_info(S8_CAM())
    return gold_L(sun, .8, haze=(200, 900), motes=dict(box=(200, 200, 1040, 1200), n=26, seed=8, col="#ffe0b0", k=.4))
def s8_boy(stt):
    kind, look = stt
    p = Plane(); p.ink_k = 1.3
    hx, hy, r = S8_BOY
    pts, sun = yard_info(S8_CAM()); rd = rd_to((hx, hy), sun)
    if kind == "rear":
        G.boy(p, hx, hy, r, 148, 14, BSPEC(look=(.6 * look, -.3 * look)), FILL_L, rd, ink=13, rim=RIM,
              arms=[dict(sh="right", hand=(hx + r * 1.4, hy + r * 2.9), bend=.1, hr=r * .3, front=False)])
    elif kind == "mid":
        G.boy(p, hx, hy, r, 62, 12, BSPEC(eyes="wide", mouth="flat", look=(-.4, -.7), brows="up"), FILL_L, rd, ink=13, rim=RIM,
              arms=[dict(sh="near", hand=(hx + r * .9, hy + r * 2.6), bend=.1, hr=r * .3)])
    else:
        G.boy(p, hx, hy, r, -22, 22, BSPEC(eyes="wide", mouth="frown", look=(-.3, -.8), brows="up", lid=.0), FILL_L, rd, ink=13, rim=RIM,
              arms=[dict(sh="left", hand=(hx - r * .55, hy + r * 2.0), bend=-.2, hr=r * .3), dict(sh="right", hand=(hx + r * .5, hy + r * 2.05), bend=.2, hr=r * .3)])
    return [p]
def s8_beak(stt):
    p = Plane()
    pts, sun = yard_info(S8_CAM())
    cr = Crow(pose="lockon", head_yaw=-30, head_pitch=-34, crest=.8, brow="glare", seed=8); cr.build()
    cam = crow_cam(-150, 55, 40, 40, 230, anchor=tuple(cr.hc))
    cr.paint(p, cam, L=FILL_L, rd=rd_to((40, 40), sun), ink=12, rim=RIM)
    return [p]
S8 = Shot(8, s8_bg, dict(boy=s8_boy, beak=s8_beak), s8_L, dict(boy=("rear", 0), beak=0), median=38, restore=dict(boy=1.2, beak=1.4))

def shot8(c, f, st):
    d0, d1, bl = pair(st, "boy", "lawn_rear34R_ball")
    pup = ch(st, "boy", "pupil", 0.0)
    if d1 == "look_up_uneasy" and d0 != d1 and abs(bl - .5) < .02: bst = ("mid", 0)
    elif on_screen(st, "boy", "lawn_rear34R_ball") == "look_up_uneasy": bst = ("front", 1)
    else: bst = ("rear", round(min(1, max(0, pup)) * 2) / 2)
    if act(st, "boy").get("blink") and bst[0] == "front": bst = ("front", 1)
    items = [("boy", bst, dict(dy=ch(st, "boy", "dy", 0.0))), ("beak", 0, dict(dy=ch(st, "crow_edge", "dy", 0.0)))]
    frame(c, st, S8, items)
    with SL.camera(c, st):
        leaf_fall(c, f, 5, 81, (-40, -60, 1120, 1700), size=(7, 12), alpha=.8)


# ====================================================================== shared: the open doorway (a warm dark hall), the umbrella
NAVY, NAVY_SH = "#26355e", "#0c1226"

def door_quad(cam):
    x0, x1, y0, y1 = G.DOOR; z = G.HOUSE_Z - .01
    return [cam.pt((x0, y0, z)), cam.pt((x1, y0, z)), cam.pt((x1, y1, z)), cam.pt((x0, y1, z))]

def hall(p, cam, light=.5):
    """the open doorway seen from outside: a warm dim hall, a lit wall, the stair rail, the hall lamp glow"""
    qd = door_quad(cam)
    shp = poly(qd); m = rast(shp, pad=6).full()
    xs = [a[0] for a in qd]; ys = [a[1] for a in qd]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    p.flat(shp, "#2a1a16")
    p.grad(shp, [(0, "#6a4632"), (1, "#1e1410")], (x0, y0), (x0, y1), clip=m)
    p.flat(poly([(x0 + (x1 - x0) * .55, y0), (x1, y0), (x1, y1), (x0 + (x1 - x0) * .62, y1)]), "#8a5a3a", alpha=.55 * light, clip=m)
    for k in range(5):
        xx = x0 + (x1 - x0) * (.15 + k * .08)
        p.stroke([(xx, y0 + (y1 - y0) * (.35 + k * .05)), (xx, y1)], 3, 3, "#1a100c", alpha=.7, clip=m, taper=(0, 0))
    p.flat(ellipse((x0 + x1) / 2, y0 + (y1 - y0) * .18, (x1 - x0) * .35, (x1 - x0) * .35), "#ffcf8a", alpha=.35 * light, clip=m, blur=(x1 - x0) * .2)
    p.ink(shp, 4, INK_W)

def umbrella_dome(p, cx, cy, rx, ry, L, rd, ink=10, rot=0.0, rim=RIM, ribs=8):
    """the navy umbrella seen side-on held low like a shield: a dome with ribs and scalloped rim, the ferrule on top"""
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    R = lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca)
    pts = [R(rx * math.cos(t), -ry * math.sin(t)) for t in np.linspace(0, math.pi, 24)]
    sc = []
    for k in range(ribs):
        t0 = math.pi - k * math.pi / (ribs - 1) if False else None
    bottom = []
    for k in range(ribs + 1):
        u = -1 + 2 * k / ribs
        bottom.append(R(u * rx, 0))
        if k < ribs: bottom.append(R((u + 1 / ribs) * rx, ry * .1))
    shp = spline(pts + bottom[::-1], t=.3)
    m = form(p, shp, NAVY, light=L, shade=NAVY_SH, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=8, spec=(.12, 18), ink=ink, R=rx * .5)
    mm = m.full()
    for k in range(1, ribs):
        u = -1 + 2 * k / ribs
        p.stroke([R(0, -ry), R(u * rx * .6, -ry * .75), R(u * rx, 0)], 3, 2, NAVY_SH, alpha=.7, clip=mm, taper=(.1, .1))
    tip = R(0, -ry * 1.15)
    p.stroke([R(0, -ry * .98), tip], ink * .9, ink * .6, "#c8c0b0", taper=(0, 0))
    return m

# ====================================================================== SHOT 9 (812-900): the boy creeps out under the umbrella (overcast)
S9_CAM = lambda: YARD.cam_at((1.5, 1.0, 9.6), (1.1, 1.35, 14.0), f=900)
S9_BOY = (520, 820, 145)
def s9_bg():
    cam = S9_CAM()
    img = yard_img("s9", cam, "autumn", blur=1.5, tod="overcast", door=1.0, curtain=1.0)
    p = Plane(); hall(p, cam, .7)
    return D.compose([(p, {})], base=img)
def s9_L(): return grey_L((760, 200), 1.0, vig=.22)
def s9_boy(stt):
    kind, k = stt
    p = Plane(); p.ink_k = 1.25
    hx, hy, r = S9_BOY
    rd = (.3, -1)
    look = (-.7, -.1) if kind == "tip" else (lerp(-.7, .9, k / 2), -.1)
    tw = 0.0 if kind == "tip" else 6 * k / 2
    tip = .9 if (kind == "tip" and k == 0) else .5
    ground = hy + r * 5.4
    contact(p, hx + r * .2, ground, r * 1.9, r * .3, a=.5, blur=6)
    G.boy(p, hx, hy, r, 24, 6, BSPEC(eyes="wide", mouth="flat", brows="up", look=look), FILL_L, rd, ink=10, rim="#e8eef4", bottom=3.6,
          legs=dict(hem=3.4, ground=5.4, stance=.2 + .15 * k if kind == "tip" else .25, tiptoe=tip, bend=.45))
    hands = [(hx - r * .55, hy + r * 2.25), (hx + r * .45, hy + r * 2.35)]
    umbrella_dome(p, hx - r * .05, hy + r * 2.0, r * 2.2, r * 1.35, FILL_L, rd, ink=9, rot=-10 + tw, rim="#e8eef4")
    for h in hands:
        form(p, ellipse(h[0], h[1] + r * .05, r * .3, r * .29), G.SKIN, light=FILL_L, shade=G.SKIN_SH, core=.2, ink=8, R=r * .3)
    p.stroke([(hx - r * .05, hy + r * 2.0), (hx - r * .1, hy + r * 2.45)], r * .09, r * .09, "#3a2a20", taper=(0, 0))
    return [p]
S9 = Shot(9, s9_bg, dict(boy=s9_boy), s9_L, dict(boy=("tip", 0)), median=40, restore=dict(boy=1.25))

def shot9(c, f, st):
    d0, d1, bl = pair(st, "boy", "umbrella_tiptoe_34R")
    if d1 == "umbrella_peer_R" and d0 != d1: kst = ("peer", int(round(max(0, min(1, bl)) * 2)))
    elif d0 == "umbrella_peer_R": kst = ("peer", 2)
    else: kst = ("tip", int(math.floor((ch(st, "boy", "cyc", 0.0) % 1.0) * 2)) % 2)
    trv = ch(st, "boy", "travel", 1.0 if kst[0] == "peer" else 0.0)
    items = [("boy", kst, dict(dx=60 * trv, dy=ch(st, "boy", "bob", 0.0) + ch(st, "boy", "dy", 0.0)))]
    frame(c, st, S9, items)

# ====================================================================== SHOT 10 (901-1024): worm's-eye from the step past the umbrella rim: the crow drops out of the sky
S10_CAM = lambda: YARD.cam_at((1.1, .95, 11.2), (1.15, 8.5, 16.0), f=650)
S10_C = (540, 640, 84)           # the crow's centre at full size (x, y), px per crow unit (critic A-5: x2)
S10_SUN = (640, 60)
def s10_bg():
    """critic A-5: no house front (it read as upside-down geometry). Low behind the boy, looking up past his umbrella: the whole sky,
    the underside of the navy canopy across the bottom (its rim clear of the caption band), the back of his red cap under it.
    The target is in shot, so the falling crow has somewhere to go."""
    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    t = np.clip(yy / 1500.0, 0, 1)[..., None]
    img = np.array(D.C("#d2d4dc"), np.float32) * (1 - t) + np.array(D.C("#8492a8"), np.float32) * t
    p = Plane()
    for k, (cx, cy, w, h) in enumerate([(200, 150, 640, 170), (860, 260, 580, 160), (460, 420, 720, 140), (980, 70, 440, 120), (60, 330, 400, 110),
                                        (700, 640, 760, 150), (120, 720, 520, 120), (900, 900, 640, 140), (300, 1050, 700, 150), (820, 1250, 600, 130)]):
        G.cloud2(p, cx, cy, w, h, S10_SUN, base="#8890a2", lit="#c8ccd6", shade="#646c80", rim="#f4dcbc", seed=20 + k, n=18, soft=12.0, rim_k=0.0)
    p.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 5); p.a = cv2.GaussianBlur(p.a, (0, 0), 5)
    img = D.compose([(p, {})], base=img)
    # a bare oak bough into the top right corner (scale, and the yard's own tree)
    b = Plane()
    for (a_, c_, w0, w1) in [((1180, 40), (820, 260), 46, 18), ((960, 170), (900, 20), 18, 6), ((880, 230), (700, 300), 14, 5), ((1180, 300), (1000, 380), 26, 8)]:
        b.stroke([a_, ((a_[0] + c_[0]) / 2, (a_[1] + c_[1]) / 2 + 12), c_], w0, w1, "#3a2c2a", taper=(0, .4))
    b.rgb = cv2.GaussianBlur(b.rgb, (0, 0), 2.5); b.a = cv2.GaussianBlur(b.a, (0, 0), 2.5)
    img = D.compose([(b, {})], base=img)
    # the umbrella underside: a round canopy (its rim arcs up over the middle, never above y 1460), alternating panels lit through
    # from the sky, deep scallops between the white rib tips, the ribs running down to the hub below the frame
    q = Plane()
    hub = (600, 2300)
    n = 9
    tips = []
    for k in range(n):
        u = k / (n - 1)
        tips.append((-140 + u * 1360, 1475 + 330 * (2 * u - 1) ** 2))
    for i in range(n - 1):
        (x0, y0), (x1, y1) = tips[i], tips[i + 1]
        mid = ((x0 + x1) / 2, (y0 + y1) / 2 + 48)
        pts = [(x0, y0)] + [(x0 + (x1 - x0) * t_, y0 + (y1 - y0) * t_ + 48 * math.sin(math.pi * t_)) for t_ in np.linspace(.1, .9, 7)] + [(x1, y1), hub]
        col = "#3e5290" if i % 2 == 0 else "#2c3c70"
        form(q, poly(pts), col, light=(0, .6, .8), shade=NAVY_SH, core=.1, grad=.9, rim="#c8d0e4", rim_dir=(0, -1), rim_px=7, ink=10, R=220)
    for (x, y) in tips:
        q.stroke([(x, y), hub], 8, 14, NAVY_SH, alpha=.9, taper=(0, 0))
        q.flat(ellipse(x, y + 2, 12, 11), "#e0dcd4"); q.ink(ellipse(x, y + 2, 12, 11), 3, INK_W)
    q.multiply(poly([(-100, 1800), (1180, 1800), (1180, 1960), (-100, 1960)]), (.6, .6, .74), alpha=.6, blur=100)
    # his head from behind and below, the red cap, under the canopy (the shaft beside it)
    q.stroke([(600, 1960), (612, 1560)], 16, 14, INK_W, taper=(0, 0)); q.stroke([(600, 1960), (612, 1560)], 10, 9, "#b8b8c4", taper=(0, 0))
    G.boy_head(q, 430, 1830, 165, 172, -18, BSPEC(), (-.2, .5, .8), (0, -1), ink=13, rim="#e8eef4")
    return D.compose([(q, {})], base=img)
def s10_L():
    return dict(glow=[(S10_SUN[0], S10_SUN[1], 1000, (1, .86, .66), .26, 1.8), (540, 1300, 700, (1, .75, .5), .08, 2.0)],
                haze=[(380, 620, (.86, .86, .9), .12)], bloom=(.84, .25, (1, .9, .78)), vig=.2, sat=1.0, vig_col=(.1, .09, .14))
def s10_crow(stt):
    p = Plane()
    x, y, ppu = S10_C
    if stt == "tuck": kw = dict(pose="dive", crest=.8, brow="glare", wing=0.0, beak=.5)
    elif stt == "back": kw = dict(pose="dive", crest=.9, brow="glare", wing=.6, beak=.6)
    elif stt == "flare": kw = dict(pose="flare", crest=1.0, brow="glare", beak=.4)
    else: kw = dict(pose="flare", crest=1.0, brow="glare", beak={"open": .7, "wide": 1.0}[stt])
    cr = Crow(seed=10, **kw); cr.build()
    cam = crow_cam(0, -38, x, y, ppu, anchor=(0, .3, .8))
    cr.paint(p, cam, L=(-.2, -.6, .7), rd=(.15, -1), ink=9, rim=RIM_GOLD, rim_k=.9)
    return [p]
S10 = Shot(10, s10_bg, dict(crow=s10_crow), s10_L, dict(crow="flare"), median=40, restore=dict(crow=1.3), keep=dict(crow=.7))

def shot10(c, f, st):
    d = on_screen(st, "crow", "dive_tucked_small")
    dv = ch(st, "crow", "dive", 0.0)
    if d == "dive_flare_scold":
        m = act(st, "crow").get("mouth"); stt = m if m in ("open", "wide") else "flare"; dv = 1.0
    elif d == "dive_cycle":
        stt = ("tuck", "back", "flare")[int(math.floor((ch(st, "crow", "cyc", 0.0) % 1.0) * 3)) % 3]
    else:
        stt = "tuck"
    u = math.sqrt(max(0.0, min(1.0, (dv - .06) / .94)))       # the beats key dive as t^2 (gravity): back to time, then an ease
    e = 1 - (1 - u) ** 2
    sc = .55 + .4 * e                                         # critic A-5: ~300 px (28 %) on 'dove' -> the flare ~1000 px by 1002
    y = lerp(300, S10_C[1], e)
    frame(c, st, S10, [("crow", stt, dict(scale=sc, about=(S10_C[0], S10_C[1]), dy=y - S10_C[1], dx=40 * (1 - e)))])

# ====================================================================== SHOT 11 (1025-1107): high on the step: the O, the cap flies, he bolts, the crow lands, the door slams
S11_CAM = lambda: YARD.cam_at((.9, 3.4, 11.9), (1.1, .2, 13.8), f=800)
S11_BOY = (560, 860, 190)
S11_CAP = (560, 640)
S11_CROW = (180, 1150, 88)       # the crow on the porch post in the foreground: feet x, y, px per unit
def wall_light(img):
    """the overcast wall given a light: brighter high left under the open sky, falling off to the right and down, the eaves' shadow on top"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = 1.08 - .28 * (xx / W) * .6 - .3 * (yy / H) ** 1.4
    g = g - .22 * np.exp(-((yy - 0) / 160.0) ** 2)
    out = img * g[..., None]
    return out + np.array([.03, .02, 0], np.float32) * (1 - yy / H)[..., None]
def s11_bg():
    cam = S11_CAM()
    img = wall_light(yard_img("s11", cam, "autumn", blur=1.5, tod="overcast", door=1.0))
    p = Plane(); hall(p, cam, .6)
    post2d(p, S11_CROW[0], S11_CROW[1] + 30, 2000, 150, FILL_L, (.2, -1), ink=10, seed=11, persp=.15, rim="#e8eef4")
    return D.compose([(p, {})], base=img)
def s11_L(): return grey_L((300, 80), 1.0, vig=.22)
def s11_door(stt):
    cam = S11_CAM()
    img = wall_light(yard_img("s11shut", cam, "autumn", blur=1.5, tod="overcast", door=0.0))
    qd = door_quad(cam)
    xs = [a[0] for a in qd]; ys = [a[1] for a in qd]; dw = max(xs) - min(xs)
    m = rast(poly([(min(xs) - dw * 1.3, min(ys) - 30), (max(xs) + 14, min(ys) - 30), (max(xs) + 14, max(ys) + 170), (min(xs) - dw * 1.3, max(ys) + 170)]), pad=2)
    a = cv2.GaussianBlur(m.full(), (0, 0), 3)
    p = Plane(); p.rgb = img * a[..., None]; p.a = a
    return [p]
def inside_out_umbrella(p, ux, uy, r, L, rd):
    """the navy umbrella blown inside out: the canopy a cup open to the sky, the ribs sticking up past its edge with white tips,
    the shaft running down to the J handle"""
    cup = spline([(ux - r * 1.3, uy - r * .55), (ux - r * .8, uy + r * .2), (ux, uy + r * .42), (ux + r * .8, uy + r * .2), (ux + r * 1.3, uy - r * .55),
                  (ux + r * .55, uy - r * .3), (ux, uy - r * .4), (ux - r * .55, uy - r * .3)], t=.5)
    m = form(p, cup, NAVY, light=L, shade=NAVY_SH, core=.12, grad=.8, rim="#e8eef4", rim_dir=rd, rim_px=6, ink=10, R=r * .5)
    inner = spline([(ux - r * 1.2, uy - r * .5), (ux - r * .55, uy - r * .27), (ux, uy - r * .36), (ux + r * .55, uy - r * .27), (ux + r * 1.2, uy - r * .5),
                    (ux + r * .6, uy - r * .62), (ux, uy - r * .7), (ux - r * .6, uy - r * .62)], t=.5)
    form(p, inner, "#3e5288", light=L, shade=NAVY_SH, core=.1, grad=.6, ink=6, R=r * .3)
    for k in range(-3, 4):
        tip = (ux + k * r * .46, uy - r * (.95 - abs(k) * .1))
        p.stroke([(ux, uy + r * .35), tip], 5, 4, "#c0c0cc", taper=(0, 0))
        p.stroke([(ux, uy + r * .35), tip], 9, 8, INK_W, alpha=.5, taper=(0, 0))
        p.flat(ellipse(tip[0], tip[1], 7, 7), "#f0f0f4"); p.ink(ellipse(tip[0], tip[1], 7, 7), 3, INK_W)
    shaft = [(ux, uy + r * .35), (ux - r * .1, uy + r * 1.6)]
    p.stroke(shaft, 10, 10, INK_W, taper=(0, 0)); p.stroke(shaft, 6, 6, "#b8b8c4", taper=(0, 0))
    hk = [(ux - r * .1, uy + r * 1.55), (ux - r * .12, uy + r * 1.9), (ux - r * .35, uy + r * 2.0), (ux - r * .45, uy + r * 1.8)]
    p.stroke(hk, 22, 22, INK_W, taper=(0, 0)); p.stroke(hk, 15, 15, "#6a3a20", taper=(0, 0))
def s11_boy(stt):
    p = Plane(); p.ink_k = 1.3
    hx, hy, r = S11_BOY; rd = (.2, -1)
    if stt == "shock":
        inside_out_umbrella(p, hx + r * 1.35, hy - r * 1.55, r * .95, FILL_L, rd)
        G.boy(p, hx, hy, r, -28, 16, BSPEC(eyes="wide", mouth="o", brows="raised", look=(-.2, -.5), lid=0.0), FILL_L, rd, ink=13, rim="#e8eef4",
              cap=False, arms=[dict(sh="left", hand=(hx - r * 1.25, hy - r * .1), bend=-.3, hr=r * .3, before_head=False),
                               dict(sh="right", hand=(hx + r * 1.22, hy - r * .05), bend=.3, hr=r * .3, before_head=False)])
    else:   # the sprint drawing: three-quarter rear into the doorway, the cheek, ear and one wide eye still showing, a smear behind
        bx, by, br = 600, 720, 135
        for k in range(3):
            p.flat(ellipse(bx - 60 - k * 50, by + br * 2.2 + k * 30, br * 1.2, br * 2.0), "#d8a830", alpha=.16, blur=24)
        G.boy(p, bx, by, br, 128, 8, BSPEC(eyes="wide", mouth="o", brows="raised", look=(.6, 0), lid=0.0), FILL_L, rd, ink=11, rim="#e8eef4",
              cap=False, lean=-.6, bottom=5.0, arms=[dict(sh="near", hand=(bx + br * 1.4, by + br * 1.2), bend=.2, hr=br * .3)])
    return [p]
def s11_cap(stt):
    p = Plane()
    hx, hy, r = S11_BOY
    bx, by = G.bobble_cap(p, S11_CAP[0], S11_CAP[1] + r * .7, r * .9, -20, 30, FILL_L, (.2, -1), ink=11, rim="#e8eef4", on_head=False)
    G.bobble(p, bx, by, r * .9 * .3, FILL_L, (.2, -1), ink=11, rim="#e8eef4")     # the bobble the crow's toes hook (critic A-6)
    return [p]
S11_SWOOP_PPU = 70
S11_FEET = (178 * 70 / 80, 125 * 70 / 80)       # the gripping toes from the flare crow's anchor at view (-80, -20) (measured)
_BOB = {}
def s11_bobble():
    """the cap's bobble centre on screen (the cap layer as drawn, before any move)"""
    if "b" not in _BOB:
        hx, hy, r = S11_BOY
        _BOB["b"] = G.bobble_cap(Plane(), S11_CAP[0], S11_CAP[1] + r * .7, r * .9, -20, 30, FILL_L, (.2, -1), ink=11, rim="#e8eef4", on_head=False)
    return _BOB["b"]
def s11_crow(stt):
    p = Plane()
    if stt in ("swoop_a", "swoop_b"):
        # critic A-6: the attack itself. Side-on, scolding, wings beating, toes forward to the cap's bobble. Drawn at (540, 600) anchor.
        crow_at(p, 540, 600, S11_SWOOP_PPU, -80, -20, (-.2, -.6, .7), (.2, -1), anchor=(0, 0, 0), ink=9, rim="#e8eef4", pose="flare",
                crest=1.0, brow="glare", beak=.75, wing=0.0 if stt == "swoop_a" else .8, seed=11)
        return [p]
    if stt == "exit":
        crow_at(p, 120, 160, 95, 180, -45, (-.2, -.6, .7), (.2, -1), anchor=(0, .3, -1.0), ink=9, rim="#e8eef4", pose="fly", seed=11)
    elif stt == "land":
        crow_at(p, S11_CROW[0], S11_CROW[1], S11_CROW[2], -150, 40, FILL_L, (.2, -1), anchor=(0, 0, 0), ink=9, rim="#e8eef4",
                pose="hunch", crest=.8, brow="glare", head_yaw=-50, seed=11)
    else:
        crow_at(p, S11_CROW[0], S11_CROW[1], S11_CROW[2], -150, 40, FILL_L, (.2, -1), anchor=(0, 0, 0), ink=9, rim="#e8eef4",
                pose="lockon", head_yaw=-55, head_pitch=6, head_roll=20, crest=stt, brow="glare", seed=11)
    return [p]
S11 = Shot(11, s11_bg, dict(boy=s11_boy, cap=s11_cap, door=s11_door, crow=s11_crow), s11_L, dict(boy="shock", crow=1.0), median=40,
           restore=dict(boy=1.2, cap=1.5, crow=1.3), keep=dict(crow=.7))

def shot11(c, f, st):
    items = []
    d0, d1, bl = pair(st, "boy", "shock_O_inside_out")
    b = on_screen(st, "boy", "shock_O_inside_out")
    if b == "gone_in":
        if d0 == "shock_O_inside_out" and abs(bl - .5) < .02: items.append(("boy", "sprint"))
    else:
        items.append(("boy", "shock", dict(dx=ch(st, "boy", "dx", 0.0))))
    if on_screen(st, "door", "open") == "slammed": items.insert(0, ("door", 0))
    # critic A-6/A-7: the crow swoops in from the top left (1025-1028), its toes hook the bobble and carry the cap up and away over the
    # flipped umbrella (1029-1038, never touching the boy), lets go (1039) and leaves top right (by 1046). It drops onto the porch post
    # only after the door slams (1072). The cap falls to the step and settles below the caption band (y > 1450).
    bx, by = s11_bobble()
    A0, G0, R0, E0 = np.array((-260.0, 120.0)), np.array((bx, by)), np.array((930.0, 300.0)), np.array((1420.0, -260.0))
    feet = None
    if 1025 <= f < 1029:
        u = ease((f - 1024) / 4.0); feet = A0 + (G0 - A0) * u
    elif 1029 <= f < 1039:
        u = ease((f - 1029) / 9.0); feet = G0 + (R0 - G0) * u + np.array((0, -60 * math.sin(math.pi * u)))
    elif 1039 <= f < 1046:
        u = (f - 1039) / 6.0; feet = R0 + (E0 - R0) * (u ** 1.4)
    if feet is not None:
        dx = feet[0] - S11_FEET[0] - 540; dy = feet[1] - S11_FEET[1] - 600
        items.append(("crow", "swoop_a" if (f // 2) % 2 == 0 else "swoop_b", dict(dx=dx, dy=dy, rot=-8)))
    lf = f - 1072
    if lf >= 0:
        if lf < 8:
            e = ease(lf / 8.0); items.append(("crow", "land", dict(dx=-380 * (1 - e), dy=-140 * (1 - e) - 40 * math.sin(e * math.pi))))
        else:
            k = lf - 8
            cr = 1.0 if k > 10 else (1.08 if k > 4 else ease(k / 4.0) * 1.08)
            cr = min((0.0, .35, .7, 1.0, 1.08), key=lambda v: abs(v - cr))
            items.append(("crow", cr, dict(dy=settle(k, 8, 6))))
    # the cap: on his head until the toes hook it, carried, dropped, then the beats' bounces and spin on the step
    P2 = np.array((470.0, 1660.0))
    cap_kw = None
    if f < 1029:
        cap_kw = dict(dx=0.0, dy=0.0)
    elif f < 1039:
        d = feet - G0; cap_kw = dict(dx=d[0], dy=d[1], rot=-14 * ease((f - 1029) / 9.0), about=(bx, by))
    elif f < 1046:
        u = (f - 1039) / 7.0
        start = R0 - G0; end = P2 - np.array(S11_CAP)
        d = start + (end - start) * (u ** 1.6) + np.array((0, -90 * math.sin(math.pi * u)))
        cap_kw = dict(dx=d[0], dy=d[1], rot=-14 - 300 * u, scale=1.0 - .25 * u, about=S11_CAP)
    else:
        end = P2 - np.array(S11_CAP)
        rot = 720 * (1 - ch(st, "cap", "spin", 1.0)) + 25
        cap_kw = dict(dx=end[0], dy=end[1] + ch(st, "cap", "dy", 0.0), scale=.75, rot=rot, about=S11_CAP)
    ci = next((i for i, it in enumerate(items) if it[0] == "crow"), len(items))      # under the crow's toes, over the boy
    items.insert(ci, ("cap", 0, cap_kw))
    frame(c, st, S11, items)

def settle(lf_since, amp, n=8):
    if lf_since < 0 or lf_since >= n: return 0.0
    return amp * (1 - lf_since / n) ** 3

# ====================================================================== SHOT 12 (1108-1221): inside: the boy at the curtain gap, the crow's eye RIGHT THERE
S12_BOY = (270, 920, 230)
S12_WIN = (600, 330, 1010, 1240)        # x0, y0, x1, y1 of the window opening
S12_GAP = (760, 860)                    # where the gap opens (x of the curtain edge), the eye's height
def s12_bg():
    img = np.zeros((H, W, 3), np.float32)
    p = Plane()
    L = (.5, -.5, .7); rd = (1, -.2)
    p.flat(poly([(0, 0), (W, 0), (W, H), (0, H)]), "#c8884a")
    for k in range(-2, 14):                                 # the striped wallpaper
        x = k * 90
        p.stroke([(x, 0), (x, H)], 26, 26, "#b8763c", alpha=.55, taper=(0, 0))
        p.stroke([(x + 45, 0), (x + 45, H)], 4, 4, "#e0a860", alpha=.5, taper=(0, 0))
    p.flat(poly([(0, 1560), (W, 1560), (W, H), (0, H)]), "#7a4a2a")                      # the dado / skirting
    p.stroke([(0, 1560), (W, 1560)], 18, 18, "#e8c890", taper=(0, 0))
    x0, y0, x1, y1 = S12_WIN
    form(p, poly([(x0 - 40, y0 - 40), (x1 + 40, y0 - 40), (x1 + 40, y1 + 60), (x0 - 40, y1 + 60)]), "#f0e6d0", light=L, shade="#8a7a62", core=.1, ink=10, R=40)
    p.flat(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), "#5a6a7a")                      # the glass: the grey day outside
    p.grad(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), [(0, "#9aa8b6"), (1, "#4a5a68")], (x0, y0), (x0, y1))
    p.stroke([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 16, 16, "#e8dcc4", taper=(0, 0))
    p.stroke([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 16, 16, "#e8dcc4", taper=(0, 0))
    form(p, poly([(x0 - 70, y1 + 40), (x1 + 70, y1 + 40), (x1 + 90, y1 + 90), (x0 - 90, y1 + 90)]), "#f4ecdc", light=L, shade="#8a7a62", core=.1, ink=9, R=30)
    # the curtain rail and a lamp glow on the left wall
    p.stroke([(x0 - 120, y0 - 80), (x1 + 120, y0 - 80)], 14, 14, "#6a4a2a", taper=(0, 0)); p.ink(ellipse(x0 - 120, y0 - 80, 14, 14), 4, INK_W)
    img = D.compose([(p, {})], base=img)
    return img
def s12_L():
    return dict(glow=[(150, 250, 900, (1, .7, .38), .34, 1.7), (800, 780, 500, (.78, .84, .95), .12, 2.0)],
                haze=[(900, 1700, (.95, .66, .4), .08)], bloom=(.82, .3, (1, .8, .55)), vig=.26, sat=1.0,
                motes=dict(box=(60, 200, 600, 1200), n=26, seed=12, col="#ffe0b0", k=.4))
def s12_window(stt):
    """the curtains (closed / a hand's-width gap) and, in the gap behind the glass, the crow's lock-on eye and crest"""
    p = Plane()
    x0, y0, x1, y1 = S12_WIN; gx, gy = S12_GAP
    L = (.5, -.5, .7)
    if stt == "eye":
        g = Plane()
        cr = Crow(pose="lockon", head_yaw=0, head_roll=0, crest=1.0, brow="glare", seed=12); cr.build()
        cam = crow_cam(-72, 4, gx + 40, gy, 250, anchor=tuple(cr.hpt(-.74, .2, .62)))
        cr.paint(g, cam, L=(-.5, -.4, .8), rd=(-.6, -1), ink=10, rim=RIM_GOLD, rim_k=1.2)
        if cr.eye_xy is not None:
            ex, ey = cr.eye_xy; er = cr.eye_r
            g.flat(ellipse(ex, ey, er * 1.25, er * 1.25), (1.0, .8, .45), alpha=.35, blur=er * .4)     # the window light catching the eye
            g.stroke([(ex - er * 1.05 * math.cos(t), ey - er * 1.05 * math.sin(t)) for t in np.linspace(.2, 2.4, 8)], er * .16, er * .1, RIM_GOLD, alpha=.95, taper=(.3, .3))
            g.flat(ellipse(ex - er * .32, ey - er * .38, er * .26, er * .2), "#ffffff", alpha=1.0)
            g.flat(ellipse(ex + er * .3, ey + er * .35, er * .08, er * .07), "#ffffff", alpha=.7)
        clipm = rast(poly([(gx - 70, y0), (gx + 150, y0), (gx + 150, y1), (gx - 70, y1)]), pad=2).full()
        g.rgb *= clipm[..., None]; g.a *= clipm
        G.over(p, g)
        p.stroke([(gx - 60, y0 + 150), (gx + 140, y0 + 40)], 26, 20, "#ffffff", alpha=.25, taper=(.2, .2), blur=4)   # the glass streak
        p.stroke([(gx - 50, y0 + 420), (gx + 140, y0 + 300)], 12, 8, "#ffffff", alpha=.18, taper=(.2, .2), blur=3)
    gap = stt in ("gap", "eye")
    lw = (gx - 70) if gap else (x0 + x1) / 2 + 10
    rw0 = (gx + 150) if gap else (x0 + x1) / 2 - 10
    for (a, b, side) in ((x0 - 110, lw, -1), (rw0, x1 + 110, 1)):
        top, bot = y0 - 80, y1 + 140
        pts = [(a, top)] + [(b + (14 * math.sin(t * 9) if side > 0 else -14 * math.sin(t * 9)), top + (bot - top) * t) for t in np.linspace(0, 1, 8)] + [(a, bot)]
        if side > 0: pts = [(b, top)] + [(b + 14 * math.sin(t * 9), top + (bot - top) * t) for t in np.linspace(0, 1, 8)][1:] + [(a, bot), (a, top)]
        shp = spline(pts, t=.3)
        m = form(p, shp, "#efe2c4", light=L, shade="#9a7a52", core=.1, grad=.7, rim="#ffe8c0", rim_dir=(1, 0), rim_px=6, ink=10, R=60)
        for k in range(1, 6):
            xx = a + (b - a) * k / 6
            p.stroke([(xx, top + 10), (xx + 8 * math.sin(k), bot - 10)], 10, 6, "#b8986a", alpha=.45, clip=m.full(), taper=(.1, .1), blur=3)
    return [p]
def s12_boy(stt):
    kind, lean = stt
    p = Plane(); p.ink_k = 1.35
    hx, hy, r = S12_BOY
    L = (.5, -.5, .7); rd = (-.4, -1)
    if kind == "rear":
        G.boy(p, hx + lean * 60, hy, r, -150 + lean * 40, 4, BSPEC(), L, rd, ink=14, rim="#ffd8a0", bobble_dx=-r * .1,
              arms=[dict(sh="right", hand=(S12_GAP[0] - 75, S12_GAP[1] + 250), bend=.15, hr=r * .3, front=False)] if lean > .3 else [])
    else:
        G.boy(p, hx - 30, hy + 10, r, -12, -4, BSPEC(eyes="wide", mouth="grit", brows="raised", look=(.7, 0), lid=0.0), L, rd, ink=14, rim="#ffd8a0",
              arms=[dict(sh="left", hand=(hx - r * 1.35, hy + r * 2.6), bend=-.1, hr=r * .3), dict(sh="right", hand=(hx + r * 1.3, hy + r * 2.7), bend=.1, hr=r * .3)])
    return [p]
S12 = Shot(12, s12_bg, dict(window=s12_window, boy=s12_boy), s12_L, dict(window="closed", boy=("rear", 0.0)), median=38,
           restore=dict(boy=1.2, window=1.3))

def shot12(c, f, st):
    b0, b1, bbl = pair(st, "boy", "wall_breath_rear34")
    b = on_screen(st, "boy", "wall_breath_rear34")
    if b == "recoil_flat": bst = ("flat", 0.0)
    elif b1 == "peek_gap" and b0 != b1: bst = ("rear", round(max(0, min(1, bbl)) * 3) / 3)
    elif b0 == "peek_gap": bst = ("rear", 1.0)
    else: bst = ("rear", 0.0)
    e = on_screen(st, "eye", "curtain_closed")
    if e == "eye_in_gap": wst = "eye"
    elif e == "curtain_shut": wst = "closed"
    else: wst = "gap" if (bst[0] == "rear" and bst[1] > .6) else "closed"
    frame(c, st, S12, [("window", wst), ("boy", bst, dict(dy=ch(st, "boy", "dy", 0.0)))])

# ==== SHOTS (keep last)
import placeholder
SHOTS = dict(placeholder.shots_for("A"))
SHOTS.update({k: globals()["shot%d" % k] for k in range(1, 13) if ("shot%d" % k) in globals()})

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "still":
    import subprocess
    os.makedirs(os.path.join(os.path.dirname(HERE), "work", "A"), exist_ok=True)
    for fr in sys.argv[2:]:
        subprocess.run([sys.executable, os.path.join(HERE, "render.py"), "still", fr, os.path.join(os.path.dirname(HERE), "work", "A", "f%s.png" % fr), "--nocap"])
