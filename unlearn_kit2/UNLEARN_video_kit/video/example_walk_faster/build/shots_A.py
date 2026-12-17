"""shots_A.py - Artist A: walk_faster shots 19-31 (the station concourse 19-24, the metro corridor 25-31).

Every shot = kept pictures: the place (walk_cast.Station / Hallway through the shot's Cam, painted props), and one sprite per
actor state (each painted over the place, given the shot's light pass and its ONE fixed grade, then cut to its own alpha), so
actors move, bob and swap independently per frame. Drawing swaps come from beats_full.json: `drawing` -> `drawing_b` at
blend >= .5 (and the 'eyes.' / 'head.' / 'path.' sub-drawings the same way); smooth channels (rise, travel, close, flood,
track, r1-r3, red2, fp, scribble, path, g1-g3, burst, shift, ghost, gone, steam_box, path_t) are read every frame. Without a
beats entry the shot list's swap frames are used. Captions are never drawn here. The cyan layer is drawn live per frame."""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import walk_cast as G
from walk_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Cam, INK_W, RIM, W, H, LIN, SP
import scenelib as SL

KP = G.Keeper(os.path.join(HERE, "cache_A"), "A1")

# ---------------------------------------------------------------------------------------------------- beats readers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}

def chan(st, aid, k, d=0.0):
    v = act(st, aid).get(k)
    try: return float(v) if v is not None else d
    except (TypeError, ValueError): return d

def cur(st, aid, part="", default=None, valid=None, fallback=None, f=None):
    """the drawing on screen for actor aid (part '' or 'eyes.' / 'head.' / 'path.'): drawing_b once blend >= .5, else drawing.
    valid: the names this shot draws (others -> default). fallback [(frame, name)]: used when the shot has no beats."""
    if not st.get("beats") and fallback is not None:
        cur_ = default
        for fr, nm in fallback:
            if (f if f is not None else st["f0"] + st["lf"]) >= fr: cur_ = nm
        return cur_
    a = act(st, aid)
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), a.get(part + "blend")
    name = db if (db and b is not None and float(b) >= .5) else d
    if isinstance(name, list): name = name[0]
    if not name or (valid is not None and name not in valid): return default
    return name

def blend_pos(st, aid, part, table, default=0.0):
    """a continuous position between drawing and drawing_b (by the beats' blend): table {name: value}"""
    a = act(st, aid)
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), a.get(part + "blend")
    v0 = table.get(d, default)
    if db and b is not None: return v0 + (table.get(db, v0) - v0) * ease(min(1.03, float(b)))
    return v0

def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def lin(a, b, t): return a + (b - a) * t

# Motion rule (Critic v1, A3): nothing holds and then hops. A walk is a continuous phase baked as many drawings; a turn is tw()
# over 8-14 frames baked at small angle steps; places move on every frame.
def tw(f, f0, n): return ease((f - f0) / float(n))
def qz(v, s_): return round(round(v / s_) * s_, 4)
def phase(t, cyc, n, off=0.0): return int((t / float(cyc) + off) * n) % n
def swing(ph, n): return math.cos(2 * math.pi * ph / n)
def keyed(f, keys):
    """eased position through [(frame, value), ...]"""
    if f <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if f <= b: return lin(va, vb, ease((f - a) / float(b - a)))
    return keys[-1][1]
def ramp(t, v, n=10.0):
    """distance walked after t frames at v px/frame, speeding up over the first n"""
    return 0.0 if t <= 0 else (v * t * t / (2 * n) if t < n else v * (t - n / 2))

def blink_on(st, aid, f, f0, first=50, every=(170, 140, 200)):
    if act(st, aid).get("blink"): return True
    t = f0 + first; i = 0
    while t <= f:
        if t <= f < t + 3: return True
        t += every[i % len(every)]; i += 1
    return False

def breath(f, amp=2.5, period=90.0, ph=0.0): return amp * math.sin(2 * math.pi * (f / period + ph))

def aim(eye, P, sx, sy, f, up=(0, 1, 0)):
    tgt = np.array(P, float)
    for _ in range(40):
        cam = Cam(eye, tuple(tgt), f=f, up=up)
        x, y = cam.pt(P); d = cam.depth(tgt)
        if abs(x - sx) < .2 and abs(y - sy) < .2: break
        tgt = tgt + cam.r * (x - sx) / f * d - cam.u * (y - sy) / f * d
    return cam

def const_src(*fns):
    """the VALUES of the plain module tables and numbers the drawing functions read. G._deep_src keys only on code, so a figure moved
    in a table (COL26, SIDE24, Z29) kept its old drawing for every state already in the cache: one-frame sideways jumps in 26"""
    def plain(o, d=0):
        if o is None or isinstance(o, (bool, int, float, str)): return True
        if isinstance(o, (list, tuple)): return d < 6 and all(plain(x, d + 1) for x in o)
        return isinstance(o, dict) and d < 6 and all(plain(k, d + 1) and plain(v, d + 1) for k, v in o.items())
    import types; seen, out = set(), {}; todo = [f for f in fns if callable(f)]
    while todo:
        f = todo.pop()
        if f in seen or not hasattr(f, "__code__"): continue
        seen.add(f); codes = [f.__code__]
        while codes:
            co = codes.pop(); codes += [k for k in co.co_consts if isinstance(k, types.CodeType)]
            for n in co.co_names:
                o = f.__globals__.get(n)
                if isinstance(o, types.FunctionType) and o.__module__ == f.__module__: todo.append(o)
                elif n in f.__globals__ and not n.startswith("_") and plain(o): out[n] = repr(o)
    return repr(sorted(out.items()))

_ARR = {}
def arr_cache(name, fn, *extra):
    key = hashlib.sha1((name + G._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        import glob
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a; return a

# ---------------------------------------------------------------------------------------------------- key colours
# The warm light, the haze and the grade wash the key clothes out (navy -> slate, orange -> brown, brick -> brown). After the grade
# each key garment gets its OWN painted hue back, and part of its painted depth; light and shadow stay. (hue from, to, least saturation,
# how much of the painted chroma, brightness)
KEY_HUES = dict(p=[(205, 240, .36, .62, .66), (8, 32, .60, .92, .95)], f=[(34, 52, .58, .84, .86)], b=[(-12, 16, .55, .86, .82)])      # planner, follower, Beanie
KEY_LAYERS = {(19, "body"): "p", (20, "planner"): "p", (21, "body"): "p", (22, "fig"): "p", (23, "planner"): "p", (24, "planner"): "p",
              (25, "planner"): "p", (25, "follower"): "f", (27, "fol"): "f", (27, "bean"): "b", (28, "fol"): "f", (28, "bean"): "b",
              (19, "head"): "p", (21, "head"): "p", (25, "phead"): "p", (29, "head"): "p", (29, "body"): "p", (30, "planner"): "p", (31, "pl"): "p", (31, "bean"): "b"}
def key_of(n, nm, stt): return "f" if (n == 26 and nm == "member" and stt[0] == 3) else KEY_LAYERS.get((n, nm))
def key_colours(fin, raw, a, who, kc=.9, kl=.5):
    raw = np.clip(raw, 0, 1).astype(np.float32); out = np.clip(fin, 0, 1)
    hsv = cv2.cvtColor(raw, cv2.COLOR_RGB2HSV); h, s = hsv[..., 0], hsv[..., 1]
    ss = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
    lr, lf_ = D.lum(raw), D.lum(out); l = lf_ + (lr - lf_) * kl
    for h0, h1, s0, ch, br in KEY_HUES[who]:
        d = np.abs((h - (h0 + h1) / 2.0 + 180) % 360 - 180) - (h1 - h0) / 2.0
        m = cv2.GaussianBlur((ss(1 - d / 6.0) * ss((s - s0 + .08) / .12)).astype(np.float32), (0, 0), .7) * np.clip(a, 0, 1)
        lb = (l * br)[..., None]; tint = raw / np.clip(lr, .02, None)[..., None] * lb
        out = out + (np.clip(lb + (tint - lb) * ch, 0, 1) - out) * (m * kc)[..., None]
    if who == "p":                                        # his black quiff, strap and bag: the haze turned them taupe
        m = ss((.30 - lr) / .14) * ss((.34 - s + .16) / .16 + (lr < .12)) * np.clip(a, 0, 1)
        out = out + (raw * .9 - out) * (cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7) * .6)[..., None]
    return out

# ---------------------------------------------------------------------------------------------------- the bake
class Shot:
    """bg(): the place (raw float rgb). layers: name -> fn(state) -> list of Planes. L: the light pass. ref: {layer: state}
    for the picture the ONE grade is measured on. Each (layer, state) is finished over the bg and cut to its own alpha."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, chroma=.9, ver="1"):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.chroma, self.ver = n, bg, layers, L, ref, median, chroma, ver
        self._bg = None; self._prm = None
        self.bgc = const_src(bg)
        self.src = G._deep_src(bg) + "".join(G._deep_src(f) for f in layers.values()) + repr(L if not callable(L) else G._deep_src(L))[:6000] + ver
        self.src += const_src(*[f for f in (bg, L, *layers.values()) if getattr(f, "__module__", None) == __name__])
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn, self.ver, self.bgc)
        return self._bg
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return G.grade_params(G.light_pass(img, self.L_of()), self.median)
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return G.finish(self.raw_bg(), self.L_of(), self.prm(), None, self.chroma)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        who = key_of(self.n, nm, stt); kx = (who, KEY_HUES[who], G._deep_src(key_colours)) if who else ()
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = G.finish(img, self.L_of(), self.prm(), None, self.chroma)
            if who: fin = key_colours(fin, img, a, who).astype(np.float32)
            return G.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt), *map(repr, kx))
    def alpha(self, nm, stt):
        """the raw (unfinished) alpha of a layer state, full frame (for ghosts)"""
        def mk():
            a = np.zeros((H, W), np.float32)
            for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            return a
        return arr_cache("al%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, repr(stt))

def motes(c, f, box, n=26, seed=3, col=(1, .93, .8), k=.55, r=(2.0, 4.5), vx=.35, vy=-.25):
    """dust in the light, drawn LIVE every frame (idle life)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    p_ = skia.Paint(AntiAlias=True); p_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.4))
    for i in range(n):
        bx, by = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(*r); ph = r_.uniform(0, 6.28); sp = r_.uniform(.5, 1.3)
        x = x0 + ((bx - x0) + f * vx * sp + 12 * math.sin(f * .03 + ph)) % (x1 - x0)
        y = y0 + ((by - y0) + f * vy * sp + 9 * math.sin(f * .04 + ph * 2)) % (y1 - y0)
        a = k * (.55 + .45 * math.sin(f * .05 + ph))
        p_.setColor(skia.Color4f(col[0], col[1], col[2], max(0.0, a))); c.drawCircle(x, y, rr, p_)

def min_drift(drift, n, cover, v=.56):
    """idle life: a drift of at least v px/frame (0.35 measured as still, 0.5 passes); the cover zoom grows to hide every edge"""
    d = math.hypot(*drift)
    if d > 0 and d / n < v: drift = (drift[0] * v * n / d, drift[1] * v * n / d)
    cover = max(cover, 1 + (abs(drift[0]) + 12) / W, 1 + (abs(drift[1]) + 12) / H)
    return drift, cover

def frame(c, st, S, items, drift=(30.0, 0.0), cover=1.04, live=None, top=None):
    """the finished bg under the shot camera (+ a slow drift inside a small cover zoom: never shows an edge), then items
    [(layer, state, dict(dx, dy, alpha, scale, about, rot))] in order, then live(c) (layer graphics, motes) under the same
    camera, then top(c) in screen space."""
    lf = st.get("lf", 0); n = max(1, st.get("f1", 1) - st.get("f0", 0) - 1); t = lf / n - .5
    drift, cover = min_drift(drift, n, cover)
    with SL.camera(c, st):
        c.save(); c.translate(W / 2 + drift[0] * t, H / 2 + drift[1] * t); c.scale(cover, cover); c.translate(-W / 2, -H / 2)
        img, _ = S.bg()
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            if it is None: continue
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            G.put(c, S.layer(nm, stt), **kw)
        if live: live(c)
        c.restore()
    if top: top(c)

def ink_for(r): return float(min(13.0, max(4.5, r * .08)))

def P(ink_k=1.3):
    p = Plane(); p.ink_k = ink_k; return p

_ZK = [1.0]
def _zf(z):
    if z is None: return (lambda q: q), 1.0
    K, ax, ay = z
    return (lambda q: (ax + (q[0] - ax) * K, ay + (q[1] - ay) * K)), K

def _zarms(arms, z):
    if z is None: return arms
    zp, K = _zf(z); out = []
    for a in arms:
        a = dict(a); a["hand"] = zp(a["hand"]); a["hr"] = a.get("hr", 40) * K; out.append(a)
    return out

def body(look, hx, hy, r, yaw, pitch, L, rd, arms=(), bottom=7.5, lean=0.0, ink=None, w=None, z=None, stride=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K; _ZK[0] = K
    p = P(); G.person(p, look, hx, hy, r, yaw, pitch, SP(), L, rd, ink=ink or ink_for(r), bottom=bottom, arms=_zarms(arms, z), lean=lean * K, head=False, w=w, stride=stride)
    _ZK[0] = 1.0; return p

def headp(look, hx, hy, r, yaw, pitch, spec, L, rd, ink=None, z=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K
    p = P(); G.head_full(p, G.LOOKS[look] if isinstance(look, str) else look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink or ink_for(r)); return p

def whole(look, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), bottom=7.5, ink=None, ink_k=1.3, z=None, stride=None, foot_y=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K; _ZK[0] = K
    p = P(ink_k); G.person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink or ink_for(r), bottom=bottom, arms=_zarms(arms, z), stride=stride, foot_y=foot_y)
    _ZK[0] = 1.0; return p

def cup_hold(s, L, rd, tilt=0.0, dy=-10):
    return lambda p, h: G.cup(p, h[0], h[1] + dy * _ZK[0], s * _ZK[0], L, rd, tilt=tilt)

def silrim(p, rd, k=.55, w=10):
    D.silhouette_rim(p, (rd[0], rd[1]), "#ffe2b0", width=w, k=k); return p

def shadow_plane(ell, a=.45, blur=18, col=(.2, .16, .2)):
    p = Plane()
    for (x, y, rx, ry) in ell: p.flat(ellipse(x, y, rx, ry), col, alpha=a, blur=blur)
    return p


TROUSERS = ["#2c3244", "#3a3a40", "#4a4036", "#2a2a2e", "#40485a", "#5a4a3a", "#30383a"]
SHOES = ["#2a2a2e", "#e8e4dc", "#6a3a22", "#1e1e22", "#c84a2a", "#f0ece4"]
def grounded(p, q, look, x, y, r, yaw, pitch, sp, L, rd, bottom=7.5, stride=None, arms=(), ink=None):
    """a figure seen down to its shoes: person() with two legs and the look's shoes, a contact shadow in q. stride = walk phase"""
    import zlib; lk = dict(G.LOOKS[look] if isinstance(look, str) else look)
    lk.setdefault("shoe", SHOES[zlib.crc32(str(lk.get("col")).encode()) % len(SHOES)])
    ink = ink or ink_for(r); s_ = math.sin(math.radians(yaw))
    fy = y + r * (bottom + 2.3 * max(.45, 1 - max(0, pitch) / 70.0))
    if q is not None: q.flat(ellipse(x - s_ * r * .1, fy - r * .02, r * 1.25, r * .26), (.18, .14, .18), alpha=.5, blur=max(3, r * .08))
    G.person(p, lk, x, y, r, yaw, pitch, sp, L, rd, ink=ink, bottom=bottom, arms=arms, stride=stride, foot_y=fy)

def swing_arm(x, y, r, yaw, ph, n, down=3.5):
    """the near arm of a small walker, swinging against the legs"""
    d = 1 if yaw >= 0 else -1; c_ = swing(ph, n) * (1 if yaw < 0 else -1)
    return dict(sh="near", hand=(x + d * r * (1.2 - .22 * c_), y + r * (down + .12 * c_)), bend=.1 * -d, hr=r * .3)

# shared face specs
CALM = SP(mouth="flat", lid=.22)
LOOKS_EYES = {"down": (0, .9), "ahead": (-.7, -.1), "side": (.8, 0), "c": (0, 0), "l": (-.95, 0), "r": (.95, 0), "ul": (-.6, -.7),
              "c2": (.1, .1), "far": (-.5, -.3)}

# ===================================================================================================== CONCOURSE (19-24)
ST = None
def station():
    global ST
    if ST is None: ST = G.Station()
    return ST

def conc_L(sun, k=1.0, rays_cam=None, haze=(300, 1100), motes_box=None):
    L = dict(core=[(sun[0], sun[1], 260, (1, .9, .7), .55 * k)], glow=[(sun[0], sun[1], 900, (1, .82, .55), .38 * k, 1.8)],
             haze=[(haze[0], haze[1], (.92, .86, .78), .16)], bloom=(.8, .35, (1, .86, .65)), vig=.2, sat=.97, vig_col=(.12, .08, .05))
    if rays_cam is not None:
        L["rays"] = dict(src=sun, mask=station().win_mask(rays_cam), k=.4, length=.6, tint=(1, .88, .66))
    return L

# ------------------------------------------------------------------ SHOT 19: LOW FROM THE STAIRS (f1721-1834)
C19 = ((0.3, -1.05, -2.6), (0, 2.6, 25), 820)
def cam19(): return Cam(*C19[:2], f=C19[2])
L19, RD19 = (-.25, -.35, .85), (.15, -1, 0)
HX19, HY19, R19 = 600, 640, 152
Z19 = (1.38, 572, 560)
def s19_bg():
    cam = cam19(); img = station().paint(cam, stair=True)
    p = Plane()
    # brass handrail and the step nosings rushing to the lens (picture only, at the bottom)
    for j, y in enumerate((1080, 1170, 1275, 1400, 1545, 1720, 1900)):
        w_ = 8 + j * 5
        p.flat(poly([(0, y), (W, y - 14 - j * 3), (W, y - 14 - j * 3 + w_ * 2.2), (0, y + w_ * 2.2)]), "#5a5650")
        p.flat(poly([(0, y), (W, y - 14 - j * 3), (W, y - 14 - j * 3 + w_ * .5), (0, y + w_ * .5)]), "#e8c84a", alpha=.9)
    p.stroke([(1080, 900), (900, 1080), (640, 1500), (420, 1950)], 34, 64, "#c8a050")
    p.stroke([(1080, 900), (900, 1080), (640, 1500), (420, 1950)], 8, 16, "#fff0c0", alpha=.7)
    p.ink(D.taper_poly([(1080, 900), (900, 1080), (640, 1500), (420, 1950)], 34, 64, taper=(0, 0)), 8, INK_W)
    return D.compose([(p, {})], base=img)
def s19_L(): return conc_L(station().sun_px(cam19()), 1.1, rays_cam=cam19(), haze=(200, 900))
CROWD19 = [(150, 330, 58, 35, 3), (300, 300, 52, 15, 8), (460, 290, 48, -10, 12), (770, 300, 52, -25, 9), (955, 345, 60, -40, 17)]
def s19_crowd(i):
    x, y, r, yaw, ci = CROWD19[i]; p = P(1.0)
    G.person(p, G.commuter(ci), x, y, r, yaw, -14, SP(mouth=["smile", "flat"][i % 2], look=(.2 * (-1) ** i, 0)), L19, RD19, ink=ink_for(r), bottom=9)
    return [silrim(p, RD19, .5, 6)]
N19 = 48
def s19_body(ph):
    c_ = swing(ph, N19)
    arms = [dict(sh="near", hand=(395 + 5 * c_, 1010 - 5 * c_), bend=.38, hr=R19 * .3, hold_under=cup_hold(175, L19, RD19)),
            dict(sh="far", hand=(806 - 16 * c_, 1200 + 10 * c_), bend=-.12, hr=R19 * .3, front=False)]
    return [silrim(body("planner", HX19, HY19, R19, -34, -20, L19, RD19, arms=arms, bottom=8.5, z=Z19, stride=ph / N19), RD19)]
def s19_head(stt):
    pitch, e, bl = stt
    sp = SP(mouth="flat", lid=.2, look=(lin(0, -.7, e), lin(.9, -.1, e)))
    if bl: sp.update(eyes="closed")
    return [silrim(headp("planner", HX19, HY19, R19, -34, pitch, sp, L19, RD19, z=Z19), RD19)]
S19 = Shot(19, s19_bg, dict(crowd=s19_crowd, body=s19_body, head=s19_head), s19_L, dict(crowd=0, body=0, head=(-18.0, 1.0, False)), median=40)
def shot19(c, f, st):
    lf = f - 1721
    e = qz(tw(f, 1773, 8), .125); pitch = qz(lin(4, -18, tw(f, 1779, 14)), 1.0)      # 'SENSE': eyes first, then the head comes up
    dy = 70 * (1 - lf / 113.0) + 3 * math.sin(2 * math.pi * lf / 24.0)
    bl = blink_on(st, "planner", f, 1721, first=200)
    items = [("crowd", i, dict(dx=4 * math.sin(f / 22.0 + i * 1.7), dy=1.5 * math.sin(f / 9.0 + i * 2.1))) for i in range(len(CROWD19))]
    items += [("body", phase(lf, 48, N19), dict(dy=dy)), ("head", (pitch, e, bl), dict(dy=dy))]
    frame(c, st, S19, items, drift=(0, 36), live=lambda c: motes(c, f, (80, 150, 1000, 900), 30, 19))

# ------------------------------------------------------------------ SHOT 20: HIGH WIDE FROM THE BALCONY (f1835-1941)
C20 = ((0, 8.4, -5), (0, 0, 15), 1000)
def cam20(): return Cam(*C20[:2], f=C20[2])
L20, RD20 = (-.2, -.6, .75), (0, -1, 0)
def floor_pt(cam, x, z): return cam.pt((x, 0, z))
def crowd20_specs():
    """people on the concourse floor: (world x, z, heading deg (0 = toward the camera), look index); faces always toward the lens side"""
    r_ = np.random.default_rng(20); out = []
    for i in range(34):
        z = r_.uniform(2.5, 30); x = r_.uniform(-11, 11)
        if abs(x - .4) < 1.6 and 7 < z < 15: continue          # the planner's lane stays clear
        head = r_.choice([-50, -30, 0, 25, 45])
        out.append((float(x), float(z), float(head), int(r_.integers(0, 24))))
    return out[:32]
CR20 = crowd20_specs()
def head_r20(cam, x, z): return cam.rad((x, 1.6, z), .34) * 1.15
def s20_bg():
    cam = cam20(); img = station().paint(cam)
    return img
def s20_L(): return conc_L(station().sun_px(cam20()), 1.0, rays_cam=cam20(), haze=(200, 800))
def n20(i): return 12 if head_r20(cam20(), CR20[i][0], CR20[i][1]) > 27 else 8
def s20_person(stt):
    i, ph = stt; n = n20(i)
    x, z, hd, ci = CR20[i]; cam = cam20()
    hx, hy = cam.pt((x, 1.55, z)); r = head_r20(cam, x, z)
    p = P(.9); q = Plane()
    grounded(p, q, G.commuter(ci), hx, hy, r, hd, 34, SP(mouth="smile" if i % 3 else "flat", look=(0, .3)), L20, RD20, bottom=6.2, stride=ph / n,
             arms=[swing_arm(hx, hy, r, hd, ph, n, 3.5)], ink=ink_for(r) * .9)
    return [q, p]
N20 = 24
PL20 = (.4, 11.0)
def s20_planner(ph):
    cam = cam20(); x, z = PL20
    hx, hy = cam.pt((x, 1.6, z)); r = head_r20(cam, x, z) * 1.12; c_ = swing(ph, N20)
    p = P(1.0); q = Plane()
    grounded(p, q, "planner", hx, hy, r, -22, 34, SP(mouth="flat", look=(-.4, .2)), L20, RD20, bottom=6.2, stride=ph / N20,
             arms=[dict(sh="near", hand=(hx - r * 1.2, hy + r * 2.6), bend=.3, hr=r * .3, hold_under=cup_hold(r * 1.1, L20, RD20)),
                   dict(sh="far", hand=(hx + r * (1.25 - .18 * c_), hy + r * (3.4 + .1 * c_)), bend=-.1, hr=r * .3, front=False)])
    D.silhouette_rim(p, (0, -1), "#fff0c8", width=8, k=.85)
    return [q, p]
WALL20 = [(-3.4, 25.0, "wall1"), (-2.7, 25.0, "wall2"), (-2.0, 25.0, "wall3")]
def s20_wall(stt):
    cam = cam20(); p = P(.8); q = Plane()
    for x, z, lk in WALL20:
        hx, hy = cam.pt((x, 1.55, z)); r = head_r20(cam, x, z) * 1.08
        grounded(p, q, lk, hx, hy, r, 0, 34, SP(mouth="smile", look=(0, .9), lid=.3), L20, RD20, bottom=6.2)
    hx, hy = cam.pt((-2.7, 1.1, 24.8)); G.phone(p, hx, hy, head_r20(cam, -2.7, 25) * .9, L20, RD20)
    p.add(ellipse(hx, hy, 30, 30), "#bfe8ff", alpha=.6, blur=10)
    return [q, p]
def s20_rail(stt):
    p = P(1.3)
    Y0 = 1560
    form(p, poly([(-20, Y0 + 170), (1100, Y0 + 140), (1100, 1960), (-20, 1960)]), "#7a5634", light=L20, shade="#3a2414", core=.1, ink=8, R=60)
    for k, x in enumerate(range(-40, 1100, 230)):        # raised wood panels on the balcony front (no plaque: it bleached to a white slab)
        y = Y0 + 200 - x * .027
        form(p, D.rrect(x + 22, y + 10, 190, 150, 14) if hasattr(D, "rrect") else poly([(x + 22, y + 10), (x + 212, y + 5), (x + 212, y + 155), (x + 22, y + 160)]),
             "#8e6a44", light=L20, shade="#4a2e18", core=.1, spec=(.25, 20), ink=6, R=20)
    for y, h_ in ((Y0, 26), (Y0 + 65, 18)):
        form(p, poly([(-20, y), (1100, y - 30), (1100, y - 30 + h_), (-20, y + h_)]), "#c8a050", light=L20, shade="#6a4a18", core=.1, spec=(.5, 12), rim=RIM, rim_dir=RD20, rim_px=4, ink=7, R=12)
    for x in range(30, 1080, 110):
        form(p, poly([(x - 8, Y0 - x * .028), (x + 8, Y0 - x * .028), (x + 9, Y0 + 175 - x * .028), (x - 9, Y0 + 175 - x * .028)]), "#a88038", light=L20, shade="#5a3a10", core=.1, ink=6, R=8)
    # a coat sleeve resting on the rail (someone beside the lens), ball hand on the bar
    G.sleeve(p, (1130, Y0 + 230), (930, Y0 - 10), G.commuter(1), L20, RD20, 46, ink=10, bend=-.12)
    return [p]
def inside20(i):
    x, z, hd, ci = CR20[i]; cam = cam20(); sx = cam.pt((x, 1.4, z))[0]; m = head_r20(cam, x, z) * 2.4 + 25; go = math.sin(math.radians(hd)) * 96
    return m < min(sx, sx + go) and max(sx, sx + go) < W - m
S20 = Shot(20, s20_bg, dict(person=s20_person, planner=s20_planner, wall=s20_wall, rail=s20_rail), s20_L,
           dict(planner=0, rail=0, wall=0), median=40)
def s20_order():
    cam = cam20()
    return sorted([i for i in range(len(CR20)) if inside20(i)], key=lambda i: -cam.depth((CR20[i][0], 0, CR20[i][1])))
ORDER20 = None
def shot20(c, f, st):
    global ORDER20
    if ORDER20 is None: ORDER20 = s20_order()
    lf = f - 1835; cam = cam20()
    close = chan(st, "crowd", "close", ease((lf - 61) / 20)) if st.get("beats") else ease((lf - 61) / 20)
    items = [("wall", 0, dict(dx=chan(st, "wall", "dx", 20 * close) + lf * .08))]
    pz = cam.depth((PL20[0], 0, PL20[1]))
    trav = chan(st, "planner", "travel", lf / 106)
    ax, ay = cam.pt((PL20[0], 1.6, PL20[1]))             # he comes toward us and to the left, the way he faces
    pl_item = ("planner", phase(lf, 36, N20), dict(dx=40 - 70 * trav, dy=-45 + 90 * trav, scale=.97 + .07 * trav, about=(ax, ay)))
    placed = False
    for i in ORDER20:
        x, z, hd, ci = CR20[i]
        if not placed and cam.depth((x, 0, z)) < pz: items.append(pl_item); placed = True
        n = n20(i); ph = phase(lf, 40, n, (i * .37) % 1)
        vx = math.sin(math.radians(hd)) * .9; vy = .55
        sx, sy = cam.pt((x, 1.4, z))
        toward = (W / 2 - sx) * .06 * close                   # people drift in round him on 'crowd'
        if i == 10: toward = -125                              # the grey puffer man passes left of the hero, never over him
        items.append(("person", (i, ph), dict(dx=vx * lf + toward, dy=vy * lf - 6 * close)))
    if not placed: items.append(pl_item)
    items.append(("rail", 0))
    frame(c, st, S20, items, drift=(34, 0), live=lambda c: motes(c, f, (100, 160, 980, 700), 26, 20, k=.4))

# ------------------------------------------------------------------ SHOT 21: LOW 3/4 IN THE CROWD, THE BOX SWARM (f1942-2048)
C21 = ((0, 1.1, 6), (0, 3.4, 60), 900)
def cam21(): return Cam(*C21[:2], f=C21[2])
L21, RD21 = (-.3, -.4, .85), (.1, -1, 0)
HX21, HY21, R21 = 540, 650, 160
Z21 = (1.36, 560, 560)
def s21_bg():
    img = station().paint(cam21())
    return cv2.GaussianBlur(img, (0, 0), 2.2)
def s21_L(): return conc_L(station().sun_px(cam21()), 1.05, rays_cam=cam21(), haze=(250, 1000))
CROWD21 = [  # back row (smaller), then the near edges: (x, y, r, yaw, look, prop)
    (250, 420, 86, 30, 4, None), (845, 400, 82, -30, 9, "phone"), (690, 330, 66, -10, 13, None), (110, 330, 60, 35, 21, None),
    (965, 300, 60, -40, 6, None),
    (160, 650, 118, 42, 2, "tote"), (918, 665, 118, -44, 10, "phone")]
def s21_crowd(k):
    x, y, r, yaw, ci, prop = CROWD21[k]
    p = P(1.15 if r > 100 else .95); arms = []
    if prop == "phone":
        hand = (x - r * .4 * (1 if yaw > 0 else -1), y + r * 2.3)
        arms = [dict(sh="near", hand=hand, bend=.4, hr=r * .3, hold_under=lambda p, h, r=r: G.phone(p, h[0], h[1] - r * .45, r * .9, L21, RD21, ang=-12))]
    G.person(p, G.commuter(ci), x, y, r, yaw, -10, SP(mouth=["smile", "flat", "o"][k % 3], look=(.3 * (-1) ** k, .3 if prop == "phone" else 0)),
             L21, RD21, ink=ink_for(r), bottom=12, arms=arms)
    return [silrim(p, RD21, .5, 7)]
def s21_body(stt):
    arms = [dict(sh="near", hand=(735, 1060), bend=-.4, hr=R21 * .3, hold_under=cup_hold(180, L21, RD21)),
            dict(sh="far", hand=(330, 1330), bend=.2, hr=R21 * .3, front=False)]
    return [silrim(body("planner", HX21, HY21, R21, 30, -16, L21, RD21, arms=arms, bottom=8.2, z=Z21), RD21)]
def s21_head(stt):
    ey, bl = stt
    sp = SP(mouth="flat", lid=.18, look=ey)
    if bl: sp["eyes"] = "closed"
    return [silrim(headp("planner", HX21, HY21, R21, 30, -16, sp, L21, RD21, z=Z21), RD21)]
def s21_glove(stt):
    p = P(1.1)   # a dropped glove hanging from the near commuter's pocket + a wet patch on his sleeve
    gl = spline([(120, 1180), (190, 1170), (205, 1260), (180, 1300), (130, 1290)], t=.6)
    form(p, gl, "#c84a3a", light=L21, shade="#5a1a12", core=.1, rim=RIM, rim_dir=RD21, rim_px=4, ink=7, R=20)
    for k in range(3): p.stroke([(140 + k * 18, 1268), (142 + k * 18, 1300)], 6, 5, "#8a2a1a", taper=(0, .4))
    return [p]
BOX21 = [  # (x, y, w, h): faces, bags, the glove, the phone, his cup, the board, the clock, a window, the near hands
    (250, 420, 210, 220), (845, 400, 200, 210), (690, 330, 160, 170), (160, 650, 265, 275), (918, 665, 265, 275),
    (165, 1200, 130, 150), (796, 1180, 150, 170), (110, 330, 140, 150), (965, 300, 140, 150), (540, 215, 230, 110), (410, 1180, 120, 120),
    (533, 700, 250, 120), (300, 980, 140, 170), (940, 1180, 160, 150), (640, 260, 110, 110), (420, 300, 100, 110), (780, 1210, 120, 110),
    (60 + 40, 900, 110, 140), (1000, 900, 110, 140)]
S21 = Shot(21, s21_bg, dict(crowd=s21_crowd, body=s21_body, head=s21_head, glove=s21_glove), s21_L, dict(crowd=5, body=0, head=((0.0, 0.0), False)), median=40)
EYES21 = {"dart_c": "c", "dart_l": "l", "dart_r": "r", "dart_ul": "ul", "dart_c2": "c2"}
def shot21(c, f, st):
    lf = f - 1942
    ks = [(1981, "c", "l"), (1989, "l", "r"), (1997, "r", "ul"), (2005, "ul", "c2")]; a_, b_, t_ = "c", "c", 0.0
    for f0_, u, v in ks:
        if f >= f0_: a_, b_, t_ = u, v, tw(f, f0_, 4)
    e0, e1 = LOOKS_EYES[a_], LOOKS_EYES[b_]; ey = (qz(lin(e0[0], e1[0], t_), .05), qz(lin(e0[1], e1[1], t_), .05))
    bl = blink_on(st, "planner", f, 1942, first=200)       # head dead still: no blink in this short shot
    ov = (st.get("overlays") or {}).get("boxes") or {}
    n = ov.get("n")
    if n is None:
        n = (f - 2013) / 2.0 if st.get("beats") else (f - 1995) / 2.0
    n = max(0.0, float(n)) * (len(BOX21) / 17.0)
    def live(c):
        motes(c, f, (60, 150, 1020, 900), 24, 21, k=.45)
        for k, (x, y, w_, h_) in enumerate(BOX21):
            p_ = n - k
            if p_ <= 0: continue
            s_ = 1 + .1 * max(0, 1 - p_ / 1.0) if p_ < 1 else 1.0
            jit = 1.5 * math.sin(f * .3 + k)                    # tracking boxes hunt a little
            G.layer_box(c, x + jit, y, w_ * s_, h_ * s_, p=min(1, p_ * 1.5), lw=8)
    sway = lambda k: 4 * math.sin(2 * math.pi * f / 66.0 + k * 1.9)          # each body sways on its own, smoothly
    items = [("crowd", k, dict(dx=sway(k), dy=1.5 * math.sin(f / 13.0 + k))) for k in range(len(CROWD21))]
    items += [("glove", 0, dict(dx=sway(5))),
             ("body", 0, dict(dy=breath(f, 2.0, 90))), ("head", (ey, bl), dict(dy=breath(f, 2.0, 90)))]
    frame(c, st, S21, items, drift=(-30, 10), live=live)

# ------------------------------------------------------------------ SHOT 22: CLOSE, THE CALM SIP (f2049-2103)
C22 = ((.5, 1.6, 10), (0, 3.0, 60), 900)
def cam22(): return Cam(*C22[:2], f=C22[2])
L22, RD22 = (-.3, -.4, .85), (.3, -1, 0)
HX22, HY22, R22 = 560, 650, 215
def s22_bg():
    img = station().paint(cam22())
    p = Plane()
    for (x, y, r, yaw, ci) in [(150, 560, 95, 35, 5), (930, 520, 100, -35, 11), (800, 300, 60, -10, 16)]:
        G.person(p, G.commuter(ci), x, y, r, yaw, -6, SP(mouth="flat"), L22, RD22, ink=ink_for(r), bottom=8)
    img = D.compose([(p, {})], base=img)
    return cv2.GaussianBlur(img, (0, 0), 7)
def s22_L(): return conc_L(station().sun_px(cam22()), 1.0, haze=(200, 900))
def s22_fig(stt):
    bl = stt
    arms = [dict(sh="near", hand=(450, 905), bend=.7, hr=R22 * .3, hold_under=cup_hold(235, L22, RD22, tilt=-28, dy=-55), before_head=False),
            dict(sh="far", hand=(820, 1500), bend=-.1, hr=R22 * .3, front=False)]
    sp = SP(mouth="flat", lid=.62, look=(.2, .3), brows="calm")
    if bl: sp["eyes"] = "closed"
    p = P(1.3); G.person(p, "planner", HX22, HY22, R22, -28, 2, sp, L22, RD22, ink=13, bottom=6.8, arms=arms)
    return [silrim(p, RD22)]
S22 = Shot(22, s22_bg, dict(fig=s22_fig), s22_L, dict(fig=False), median=42)
BOX22 = [(150, 560, 220, 230), (930, 520, 230, 240), (800, 300, 150, 150)]
def shot22(c, f, st):
    lf = f - 2049
    bl = blink_on(st, "planner", f, 2049, first=200)
    sb = chan(st, "layer", "steam_box", 1.0 if f >= 2066 else 0.0) if st.get("beats") else (1.0 if f >= 2066 else 0.0)
    crown = (HX22 + 10, HY22 - R22 * 1.18)
    def live(c):
        motes(c, f, (60, 150, 1020, 900), 22, 22, k=.4)
        for (x, y, w_, h_) in BOX22: G.layer_box(c, x, y, w_, h_, p=1.0, lw=8, alpha=.85)
        G.layer_steam(c, crown[0], crown[1] + breath(f, 1.5, 90), 230, f - 2049 + 7 * math.sin(f * .02), alpha=.95, w=18)
        if sb > 0: G.layer_box(c, crown[0] + 6, crown[1] - 130, 170, 230, p=min(1, sb * 2), lw=9)
    frame(c, st, S22, [("fig", bl, dict(dy=chan(st, "planner", "dy", breath(f, 1.5, 90))))], drift=(24, -14), live=live)

# ------------------------------------------------------------------ SHOT 23: HIGH OVER HIS SHOULDER, BOXES AND RULERS (f2104-2231)
C23 = ((-.4, 2.6, 6), (.2, .9, 16), 950)
def cam23(): return Cam(*C23[:2], f=C23[2])
L23, RD23 = (-.2, -.55, .8), (0, -1, 0)
def s23_bg(): return station().paint(cam23())
def s23_L(): return conc_L(station().sun_px(cam23()), .9, rays_cam=cam23(), haze=(150, 800))
WALK23 = [  # commuters ahead walking toward and across: (x, y, r, yaw, look, vx px/f, vy)
    (210, 420, 78, 25, 1, .55, .25), (420, 360, 70, -20, 14, -.35, .2), (640, 430, 82, 10, 3, .2, .35), (860, 380, 74, -35, 18, -.5, .2),
    (330, 600, 96, 30, 7, .45, .3), (700, 640, 100, -25, 19, -.4, .3), (950, 600, 92, -40, 22, -.3, .25)]
N23 = 16
def s23_person(stt):
    i, ph = stt; x, y, r, yaw, ci, vx, vy = WALK23[i]
    p = P(1.0); q = Plane()
    grounded(p, q, G.commuter(ci), x, y, r, yaw, 26, SP(mouth=["smile", "flat"][i % 2], look=(0, .4)), L23, RD23, bottom=6.4, stride=ph / N23,
             arms=[swing_arm(x, y, r, yaw, ph, N23, 3.3)])
    return [q, silrim(p, RD23, .5, 6)]
HX23, HY23, R23 = 292, 1060, 215
def s23_planner(stt):
    p = P(1.3)
    G.person(p, "planner", HX23, HY23, R23, 112, 28, SP(mouth="flat", look=(.6, -.2)), L23, RD23, ink=13, bottom=5.2)
    return [silrim(p, RD23, .45)]
S23 = Shot(23, s23_bg, dict(person=s23_person, planner=s23_planner), s23_L, dict(planner=0), median=40)
def pos23(i, lf, track):
    x, y, r, yaw, ci, vx, vy = WALK23[i]
    t = lf
    return x + vx * t, y + vy * t, r
RULERS23 = [(4, 0), (0, 1), (5, 6)]      # pairs of shoulders (index into WALK23); the middle one turns red
def shot23(c, f, st):
    lf = f - 2104
    track = chan(st, "layer", "track", ease((f - 2121) / 12)) if st.get("beats") else ease((f - 2126) / 10)
    rr = [chan(st, "layer", k, ease((f - 2185 - 4 * j) / 10)) for j, k in enumerate(("r1", "r2", "r3"))]
    red2 = chan(st, "layer", "red2", 1.0 if f >= 2211 else 0.0)
    items = []
    order = sorted(range(len(WALK23)), key=lambda i: WALK23[i][1])
    for i in order:
        x0, y0, r, *_ = WALK23[i]; x, y, _ = pos23(i, lf, track)
        items.append(("person", (i, phase(lf, 36, N23, (i * .37) % 1)), dict(dx=x - x0, dy=y - y0)))
    items.append(("planner", 0, dict(dy=chan(st, "planner", "dy", breath(f, 1.5, 90)))))
    def live(c):
        motes(c, f, (60, 150, 1020, 800), 22, 23, k=.4)
        for i in range(len(WALK23)):
            x, y, r = pos23(i, lf, track)
            x0, y0, _, _, _, _, _ = WALK23[i]
            bx, by = lin(x0 + (x - x0) * .0, x, track), lin(y0, y, track)    # boxes slide WITH their people once tracking is on
            if track < .02: bx, by = x0, y0
            G.layer_box(c, bx, by + r * .05, r * 2.5, r * 2.6, p=1.0, lw=8)
        for j, (a, b) in enumerate(RULERS23):
            if rr[j] <= 0: continue
            xa, ya, ra = pos23(a, lf, track); xb, yb, rb = pos23(b, lf, track)
            pa = (xa + (ra * 1.3 if xb > xa else -ra * 1.3), ya + ra * 1.7); pb = (xb - (rb * 1.3 if xb > xa else -rb * 1.3), yb + rb * 1.7)
            col = G.RED_L if (j == 1 and red2 >= .5) else G.CYAN
            G.layer_ruler(c, pa, pb, p=rr[j], col=col, lw=8)
    frame(c, st, S23, items, drift=(-34, 0), live=live)

# ------------------------------------------------------------------ SHOT 24: FLOOR-LEVEL WORM'S-EYE, THE PIGEON (f2232-2339)
C24 = ((0, .2, 6), (0, 1.7, 20), 760)
def cam24(): return Cam(*C24[:2], f=C24[2])
L24, RD24 = (-.25, -.3, .9), (0, -1, 0)
def s24_bg(): return station().paint(cam24())
def s24_L(): return conc_L(station().sun_px(cam24()), .9, haze=(250, 1000))
SHOE24 = (770, 1170)
def legs(p, top_l, top_r, foot_l, foot_r, L, rd, col="#2a3448", shoe="#e86a2a", ink=10, w=60, wf=None):
    for a, b, wt in ((top_l, foot_l, w), (top_r, foot_r, w)):
        form(p, D.taper_poly([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0], b[1] - wt * .5)], wt * 2.0, wt * 1.7, taper=(0, 0)), col, light=L,
             shade=mix(col, "#000000", .6), core=.1, grad=.8, rim=RIM, rim_dir=rd, rim_px=6, ink=ink, R=wt)
    for b, wt in ((foot_l, w), (foot_r, w)):
        sw = wt * 2.1
        sole = spline([(b[0] - sw * .55, b[1] - wt * .1), (b[0] + sw * .75, b[1] - wt * .15), (b[0] + sw * .8, b[1] + wt * .32), (b[0] - sw * .6, b[1] + wt * .32)], t=.4)
        up = spline([(b[0] - sw * .5, b[1] - wt * .05), (b[0] - sw * .3, b[1] - wt * .75), (b[0] + sw * .2, b[1] - wt * .7), (b[0] + sw * .72, b[1] - wt * .1)], t=.6)
        form(p, up, shoe, light=L, shade=mix(shoe, "#3a0a00", .55), core=.1, grad=.8, rim=RIM, rim_dir=rd, rim_px=5, ink=ink, R=wt * .4)
        form(p, sole, "#f4f0e8", light=L, shade="#a8a098", core=.1, ink=ink * .8, R=wt * .2)
        for k in range(3): p.stroke([(b[0] - sw * .1 + k * wt * .22, b[1] - wt * .55), (b[0] + k * wt * .22, b[1] - wt * .35)], 4, 4, "#ffffff", alpha=.9, taper=(0, 0))
def s24_planner(stt):
    h_, e, bl = stt
    p = P(1.25)
    hx, hy, r = 600, 430, 150
    sp = SP(mouth="flat" if e < .5 else "o", lid=.15, look=(lin(-.5, .35, e), lin(-.2, 1.0, e)), brows="calm" if e < .5 else "raised")
    if bl: sp["eyes"] = "closed"
    lk = G.LOOKS["planner"]
    legs(p, (520, 880), (698, 880), (560, 1175), SHOE24, L24, RD24, col=G.legs_col(lk), shoe=lk["shoe"], w=70, ink=11)
    o = G.person(p, lk, hx, hy, r, -20, lin(-26, -6, h_), sp, L24, RD24, ink=12, bottom=3.5,
                 arms=[dict(sh="near", hand=(405, 785), bend=.2, hr=r * .3, hold_under=cup_hold(165, L24, RD24)),
                       dict(sh="far", hand=(800, 850), bend=-.2, hr=r * .3, front=False)])
    G.hem_band(p, o["bm"], lk, hx, hy, r, L24, 12, 3.46)           # the rib hem, clipped to the jacket
    return [silrim(p, RD24, .5)]
SIDE24 = [(208, 360, 88, 35, 8, (148, 1140), (278, 1150)), (842, 330, 74, -35, 15, (785, 1130), (898, 1140))]
def s24_side(stt):
    p = P(1.1); q = Plane()
    for (x, y, r, yaw, ci, fl, fr) in SIDE24:
        legs(p, (x - r * .45, y + r * 3.6), (x + r * .45, y + r * 3.6), fl, fr, L24, RD24, col=["#4a4a5a", "#3a4a3a"][ci % 2], shoe=["#2a2a2e", "#e8e4dc"][ci % 2], w=r * .42, ink=9)
        G.person(p, G.commuter(ci), x, y, r, yaw, -30, SP(mouth="flat", look=(0, -.3)), L24, RD24, ink=ink_for(r), bottom=3.8)
        for ft in (fl, fr): q.flat(ellipse(ft[0], ft[1] + r * .2, r * .6, r * .12), (.2, .16, .2), alpha=.5, blur=8)
    return [q, silrim(p, RD24, .5, 7)]
def s24_shadow(stt):
    return [shadow_plane([(560, 1200, 90, 16), (SHOE24[0] + 20, SHOE24[1] + 22, 110, 18)], .55, 10)]
def s24_pigeon(stt):
    facing, step, bob, down = stt
    p = P(1.1)
    G.pigeon(p, 540, 1210, 290, L24, RD24, facing=facing, step=step, bob=bob, look_down=down, ink=8)
    q = shadow_plane([(540, 1214, 120, 14)], .5, 6)
    return [q, silrim(p, RD24, .5, 6)]
S24 = Shot(24, s24_bg, dict(planner=s24_planner, side=s24_side, shadow=s24_shadow, pigeon=s24_pigeon), s24_L,
           dict(side=0, shadow=0, planner=(0.0, 0.0, False), pigeon=(1, 0, 0, 0)), median=40)
# the pigeon's scribble: from the left, a loop, a zig, then onto the shoe (screen points of its feet)
SCRIB24 = [(-120, 1250), (120, 1240), (300, 1225), (380, 1180), (330, 1130), (250, 1160), (290, 1215), (420, 1230), (520, 1160), (600, 1235),
           (680, 1190), (SHOE24[0] - 20, SHOE24[1] - 60)]
SCRIB_S = G.smooth_pts(SCRIB24, 120)
def scrib_at(t):
    pts = G._partial(SCRIB_S, max(.001, t))
    a = pts[-1]; b = pts[-2] if len(pts) > 1 else (a[0] - 1, a[1])
    return a, (1 if a[0] >= b[0] else -1)
FEET24 = [[(560 + 10 * k, 1175 - 38 * k) for k in range(0)]]
def foot_rows():
    rows = []
    for (x0, y0, x1, y1, n) in [(560, 1150, 470, 1000, 6), (120, 1140, 230, 1010, 6), (975, 1130, 860, 1010, 6), (300, 960, 380, 880, 5), (760, 950, 680, 880, 5)]:
        rows.append([(lin(x0, x1, k / (n - 1)), lin(y0, y1, k / (n - 1))) for k in range(n)])
    return rows
FROWS = foot_rows()
def shot24(c, f, st):
    lf = f - 2232
    fp = chan(st, "layer", "fp", ease((f - 2250) / 18)) if st.get("beats") else ease((f - 2257) / 12)
    scr = chan(st, "layer", "scribble", ease((f - 2248) / 20)) if st.get("beats") else ease((f - 2257) / 20)
    pt = chan(st, "pigeon", "path_t", min(1, max(0, (f - 2240) / 50))) if st.get("beats") else min(1, max(0, (f - 2240) / 50))
    (px, py), facing = scrib_at(pt)
    on_shoe = pt >= .985
    step = 1 if "_b" in (act(st, "pigeon").get("drawing") or "") else 0
    if not st.get("beats"): step = (lf // 6) % 2
    hb = chan(st, "pigeon", "head.dx", 10 * math.sin(f / 12 * 2 * math.pi)) / 10.0
    bob = 1 if hb > .35 else (-1 if hb < -.35 else 0)
    if on_shoe: step, bob = 0, 0
    ey = qz(tw(f, 2290, 8), .125); hd = qz(tw(f, 2296, 14), .05)      # eyes first, then the head tips down to the bird
    bl = blink_on(st, "planner", f, 2232, first=40)
    scale = lin(.78, 1.0, (py - 1130) / 120) if not on_shoe else .92
    items = [("side", 0), ("shadow", 0), ("planner", (hd, ey, bl), dict(dy=chan(st, "planner", "dy", breath(f, 1.5, 90)))),
             ("pigeon", (facing, step, bob, 1 if on_shoe and hd > .5 else 0), dict(dx=px - 540, dy=py - 1210, scale=scale, about=(540, 1210)))]
    def live(c):
        motes(c, f, (60, 150, 1020, 900), 22, 24, k=.4)
        for k, row in enumerate(FROWS):
            G.layer_footprints(c, row, p=fp, size=48 - 4 * k, squash=.42)
        if scr > 0:
            G.layer_path(c, SCRIB24, p=scr, lw=8, dotted=False, arrow=False)
        if pt < .985 and scr > 0:
            G.layer_box(c, px, py - 150 * scale, 280 * scale, 260 * scale, p=1.0, lw=8, label="?")
    frame(c, st, S24, items, drift=(30, 0), live=live)

# ===================================================================================================== THE CORRIDOR (25-31)
HW = None
def hallway():
    global HW
    if HW is None: HW = G.Hallway()
    return HW
def hall_L(cam, k=1.0, haze=(200, 1000)):
    e = hallway().exit_px(cam)
    return dict(core=[(e[0], e[1], 240, (1, .92, .72), .6 * k)], glow=[(e[0], e[1], 820, (1, .84, .58), .42 * k, 1.8)],
                haze=[(haze[0], haze[1], (.95, .88, .76), .14)], bloom=(.8, .35, (1, .86, .65)), vig=.2, sat=.97, vig_col=(.12, .08, .05))

# ------------------------------------------------------------------ SHOT 25: AT THE HALLWAY MOUTH, TWO PEOPLE (f2340-2502)
C25 = ((.1, 1.45, 3.0), (0, 1.5, 30), 950)
def cam25(): return Cam(*C25[:2], f=C25[2])
L25, RD25 = (-.25, -.4, .85), (0, -1, 0)
def s25_bg(): return cv2.GaussianBlur(hallway().paint(cam25()), (0, 0), 1.6)
def s25_L(): return hall_L(cam25(), 1.1)
Z25 = (1.33, 540, 520)
def s25_planner(stt):
    arms = [dict(sh="near", hand=(512, 1080), bend=.35, hr=150 * .3, hold_under=cup_hold(170, L25, RD25)),
            dict(sh="far", hand=(785, 1215), bend=-.04, hr=150 * .3, front=False)]
    return [silrim(body("planner", 666, 640, 150, -32, 0, L25, RD25, arms=arms, bottom=8.6, z=Z25), RD25)]
def s25_phead(stt):
    yaw, e, bl = stt
    sp = SP(mouth="flat", lid=.2, look=(lin(LOOKS_EYES["side"][0], -.85, e), lin(LOOKS_EYES["side"][1], -.15, e)))
    if bl: sp["eyes"] = "closed"
    return [silrim(headp("planner", 666, 640, 150, yaw, 0, sp, L25, RD25, z=Z25), RD25)]
def s25_follower(stt):
    return [silrim(body("follower", 374, 590, 122, 30, 0, L25, RD25, bottom=10.5, arms=[dict(sh="near", hand=(405, 1110), bend=-.2, hr=122 * .3)], z=Z25), RD25)]
def s25_fhead(stt):
    pitch, bl = stt
    sp = SP(mouth="smile", lid=.35, look=(.2, .3), brows="raised")
    if bl: sp["eyes"] = "closed"
    return [silrim(headp("follower", 374, 590, 122, 30, pitch, sp, L25, RD25, z=Z25), RD25)]
FLOOD25 = [(-.9, 14.0, 6), (.7, 16.0, 13), (-.2, 19.0, 21), (1.2, 20.5, 2), (-1.4, 22.0, 17), (.3, 24.0, 9)]
N25 = 12
def s25_crowd(stt):
    i, ph = stt; x, z, ci = FLOOD25[i]; cam = cam25()
    hx, hy = cam.pt((x, 1.55, z)); r = cam.rad((x, 1.55, z), .3) * 1.15
    p = P(.9); q = Plane()
    grounded(p, q, G.commuter(ci), hx, hy, r, [-20, 15, 0, -30, 25, 10][i], 0, SP(mouth="flat"), L25, RD25, bottom=6.5, stride=ph / N25)
    return [q, silrim(p, RD25, .7, 5)]
S25 = Shot(25, s25_bg, dict(planner=s25_planner, phead=s25_phead, follower=s25_follower, fhead=s25_fhead, crowd=s25_crowd), s25_L,
           dict(follower=0, fhead=(0.0, False), planner=0, phead=(-32.0, 0.0, False)), median=40)
def shot25(c, f, st):
    lf = f - 2340; cam = cam25()
    e = qz(tw(f, 2355, 8), .125); yaw = qz(lin(-32, -48, tw(f, 2361, 14)), 1.0)      # 'TWO': eyes first, then his head
    nod = math.sin(2 * math.pi * lf / 48.0); pitch = qz(5 + 5 * nod, 1.0)             # he nods to his music: one smooth sine
    flood = chan(st, "crowd", "flood", ease((f - 2433) / 20)) if st.get("beats") else ease((f - 2433) / 20)
    items = []
    for i in range(len(FLOOD25)):
        k = max(0.0, min(1.0, flood * 1.6 - i * .12))
        if k <= 0: continue
        items.append(("crowd", (i, phase(lf, 36, N25, i * .29)), dict(alpha=min(1, k * 1.5), dy=(1 - k) * -10, scale=.85 + .15 * k + max(0, lf - 93) * .0015, about=cam.pt((FLOOD25[i][0], 1.55, FLOOD25[i][1])))))
    fy = breath(f, 2, 90, .3); py = chan(st, "planner", "dy", breath(f, 2, 90))
    items += [("follower", 0, dict(dy=fy)), ("fhead", (pitch, blink_on(st, "follower", f, 2340, first=110)), dict(dy=fy + 4 * nod)),
              ("planner", 0, dict(dy=py)), ("phead", (yaw, e, blink_on(st, "planner", f, 2340, first=130)), dict(dy=py))]
    frame(c, st, S25, items, drift=(0, 30), live=lambda c: motes(c, f, (200, 150, 880, 800), 26, 25, k=.5))

# ------------------------------------------------------------------ SHOT 26: HIGH SIDE, THE TOUR GROUP (f2503-2632)
C26 = ((2.2, 2.7, 6.0), (-.6, .7, 14), 950)
def cam26(): return Cam(*C26[:2], f=C26[2])
L26, RD26 = (-.3, -.5, .8), (-.2, -1, 0)
def s26_bg(): return hallway().paint(cam26())
def s26_L(): return hall_L(cam26(), 1.0)
COL26 = [("guide", 284, 420, 82), (G.tourist(0), 360, 520, 96), (G.tourist(1), 450, 600, 106), ("follower", 545, 690, 118), (G.tourist(2), 680, 770, 124), (G.tourist(3), 790, 850, 126)]
N26 = 16
def s26_member(stt):
    i, t, ph = stt                                        # t 0..1: how far this one has turned
    look, x, y, r = COL26[i]; c_ = swing(ph, N26)
    p = P(1.1); q = Plane(); fy = y + r * 8
    near = dict(sh="near", hand=(x - r * (1.15 - .2 * c_), y + r * (3.3 + .1 * c_)), bend=.15, hr=r * .3)
    arms = [near]
    if look == "guide":
        arms = [dict(sh="far", hand=(x + r * 1.5, y - r * .1), bend=-.2, hr=r * .3, front=False, hold_over=lambda p, h: G.flag(p, h[0], h[1], 260, L26, RD26)), near]
    sp = SP(mouth="laugh" if (i in (1, 4) and t < .5) else "smile", lid=.25, look=(lin(-.6, -1, t), .2))
    if look == "follower": sp = SP(mouth="smile", lid=.35, look=(-.3, .2), brows="raised")
    q.flat(ellipse(x, fy, r * 1.2, r * .24), (.18, .14, .18), alpha=.5, blur=max(3, r * .08))
    lk = dict(G.LOOKS[look] if isinstance(look, str) else look); lk.setdefault("shoe", SHOES[i % len(SHOES)])
    G.person(p, lk, x, y, r, lin(-24, -52, t), (16 if look == "follower" else 4), sp, L26, RD26, ink=ink_for(r), bottom=8, arms=arms, stride=ph / N26, foot_y=fy)
    return [q, silrim(p, RD26, .55, 7)]
S26 = Shot(26, s26_bg, dict(member=s26_member), s26_L, dict(member=(3, 0.0, 0)), median=40)
TURN26 = {0: 2592, 1: 2595, 2: 2598, 4: 2601, 5: 2604, 3: 2610}      # one after the other down the column, the follower last and late
def shot26(c, f, st):
    t0 = f - 2566                                          # the column sets off, slow in
    ph_t = ramp(t0, 1 / 32.0, 8); ph = int(ph_t * N26) % N26
    items = []
    for i in range(len(COL26)):
        adv = ramp(t0, .9); t = tw(f, TURN26[i], 12); extra = ramp(f - TURN26[i], .5)
        bob = 1.5 * math.sin(4 * math.pi * ph_t + .4 * i)
        items.append(("member", (i, qz(t, .1), ph), dict(dx=12 - adv * .6 - extra * .6, dy=-adv * .5 + bob, rot=(chan(st, "tour", "flag.rot", 0) * .5 if i == 0 else 0),
                                                           about=(COL26[0][1], COL26[0][2] + COL26[0][3] * 8))))
    frame(c, st, S26, items, drift=(-30, 0), live=lambda c: motes(c, f, (100, 200, 980, 900), 22, 26, k=.45))

# ------------------------------------------------------------------ SHOT 27: PROFILE TWO-SHOT, THE SHUFFLE x4 (f2633-2708)
C27 = ((0, 1.5, 4.0), (0, 1.55, 30), 950)
def cam27(): return Cam(*C27[:2], f=C27[2])
L27, RD27 = (-.1, -.4, .9), (0, -1, 0)
def s27_bg(): return cv2.GaussianBlur(hallway().paint(cam27()), (0, 0), 2.0)
def s27_L(): return hall_L(cam27(), .62)
N27 = 24
F27, B27 = (634, 660, 136), (291, 650, 135)               # head x, y, r: big, chest to chest, and both whole through the slide
def s27_follower(stt):
    x, y, r = F27
    if stt[0] == "body":
        return [silrim(body("follower", x, y, r, -50, 0, L27, RD27, bottom=11.5, arms=[dict(sh="near", hand=(x - r * .9, y + r * 3.7), bend=.12, hr=r * .3)], stride=stt[1] / N27), RD27)]
    sp = SP(eyes="wide", mouth="o", brows="raised", look=(-.85, 0))
    if stt[1]: sp["eyes"] = "closed"
    return [silrim(headp("follower", x, y, r, -50, 0, sp, L27, RD27), RD27)]
def s27_beanie(stt):
    ph, bl = stt; x, y, r = B27
    sp = SP(mouth="smirk", lid=.3, look=(.85, 0), brows="raised", smirk_side=1)
    if bl: sp["eyes"] = "closed"
    return [silrim(whole("beanie", x, y, r, 50, 0, sp, L27, RD27, bottom=11.5, arms=[dict(sh="near", hand=(x + r * .8, y + r * 3.8), bend=-.12, hr=r * .3)], stride=ph / N27), RD27)]
S27 = Shot(27, s27_bg, dict(fol=s27_follower, bean=s27_beanie), s27_L, dict(fol=("body", 0), bean=(0, False)), median=40)
STEP27 = [(2650, 0.0), (2662, -1.0), (2665, -1.0), (2679, 1.0), (2682, 1.0), (2696, -1.0)]      # three clean side-steps, both the same way
def shot27(c, f, st):
    """the Shuffle: both slide the same way on screen, 64 px a step, with a small dip and a real step of the legs"""
    A_ = 32.0
    def at(g):
        s_ = keyed(g, STEP27); dip = 0.0; n = 0.0
        for a, b in ((2650, 2662), (2665, 2679), (2682, 2696)):
            u = min(1.0, max(0.0, (g - a) / float(b - a))); dip += 12 * math.sin(math.pi * ease(u)); n += ease(u)
        return s_ * A_, dip, int(round(n * .5 * N27)) % N27
    fx, fd, fp = at(f - 2); bx, bd, bp = at(f)                # the follower copies him 2 frames late
    lag = max(-14.0, min(14.0, at(f - 5)[0] - fx))             # his head trails by at most 14 px, so the neck never opens
    df = breath(f, 2, 90); db = breath(f, 2, 90, .4)
    bf = blink_on(st, "follower", f, 2633, first=200); bb = blink_on(st, "beanie", f, 2633, first=200)
    frame(c, st, S27, [("bean", (bp, bb), dict(dx=bx, dy=bd + db)), ("fol", ("body", fp), dict(dx=fx, dy=fd + df)), ("fol", ("head", bf), dict(dx=fx + lag, dy=fd + df))],
          drift=(0, -44), cover=1.0, live=lambda c: motes(c, f, (300, 150, 780, 900), 30, 27, k=.55, vx=.6))

# ------------------------------------------------------------------ SHOT 28: LOW 3/4, THE STAND-OFF (f2709-2773)
C28 = ((.2, .85, 6.0), (0, 2.0, 20), 900)
def cam28(): return Cam(*C28[:2], f=C28[2])
L28, RD28 = (-.2, -.35, .9), (.1, -1, 0)
def s28_bg(): return cv2.GaussianBlur(hallway().paint(cam28()), (0, 0), 1.8)
def s28_L(): return hall_L(cam28(), 1.05)
def bent_arm(p, sh, el, hand, look, L, rd, hr, ink, torso):
    """an arm with a real elbow: upper arm down from the shoulder, forearm up, cuff, ball hand (screen px)"""
    lk = G.LOOKS[look]; w = hr * (1.3 if lk["top"] == "puffer" else 1.12); root = G.seat_root(sh, torso, w * .72)
    m1 = (lin(root[0], el[0], .55), lin(root[1], el[1], .55)); m2 = (lin(el[0], hand[0], .45), lin(el[1], hand[1], .45))
    sp = D.sample_spline([tuple(root), m1, tuple(el), m2, tuple(hand)], 120)
    kk = next(i for i in range(60, len(sp)) if i == len(sp) - 1 or math.hypot(sp[i][0] - hand[0], sp[i][1] - hand[1]) < hr * .66)
    G.sleeve_tube(p, [(q[0], q[1]) for q in sp[:kk]], w, lk, L, rd, ink, RIM, torso=torso)
    x, y, tx, ty = sp[kk - 1]
    cm = form(p, D.taper_poly([(x - tx * w * .6, y - ty * w * .6), (x, y)], w * 1.8, w * 1.72, taper=(0, 0)), lk["cuff"], light=L, shade=lk["cuff_sh"], core=.1,
              rim=RIM, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .4).full()
    for j in range(-3, 4):
        qx, qy = x - tx * w * .3 - ty * w * .24 * j, y - ty * w * .3 + tx * w * .24 * j
        p.stroke([(qx - tx * w * .24, qy - ty * w * .24), (qx + tx * w * .24, qy + ty * w * .24)], 2.2, 2.2, lk["cuff_sh"], alpha=.6, clip=cm, taper=(0, 0))
    form(p, ellipse(hand[0], hand[1], hr, hr * .97), G.SKIN, light=L, shade=G.SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=RIM, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
def s28_beanie(stt):
    sp = SP(mouth="smirk", lid=.2, look=(-.6, 0), brows="raised")
    if stt: sp["eyes"] = "closed"
    x, y, r = 795, 574, 144; p = P(); o = G.person(p, "beanie", x, y, r, -34, -10, sp, L28, RD28, ink=ink_for(r), bottom=11)
    for sh, el, hd in (((x - 145, y + 210), (x - 168, y + 465), (x - 62, y + 318)), ((x + 145, y + 210), (x + 168, y + 465), (x + 98, y + 305))):
        bent_arm(p, sh, el, hd, "beanie", L28, RD28, r * .32, ink_for(r), o["bm"])
    return [silrim(p, RD28)]
def s28_follower(stt):
    x, y, r = 345, 645, 158; p = P()
    o = G.person(p, "follower", x, y, r, 52, -8, SP(eyes="wide", brows="raised", mouth="o", look=(.8, 0)), L28, RD28, ink=ink_for(r), bottom=9.5)
    for sh, el, hd in (((x - 200, y + 230), (x - 214, y + 505), (x - 75, y + 345)), ((x + 170, y + 230), (x + 194, y + 505), (x + 118, y + 335))):
        bent_arm(p, sh, el, hd, "follower", L28, RD28, r * .32, ink_for(r), o["bm"])
    return [silrim(p, RD28)]
S28 = Shot(28, s28_bg, dict(bean=s28_beanie, fol=s28_follower), s28_L, dict(bean=False, fol=0), median=40)
def shot28(c, f, st):
    ov = (st.get("overlays") or {}).get("bang") or {}
    pb = float(ov.get("p") or 0.0) if ov.get("on") else 0.0
    if not st.get("beats"):
        t = (f - 2724) / 6.0
        pb = 0 if t < 0 else (1.1 * t / .667 if t < .667 else 1.1 - .1 * (t - .667) / .333 if t < 1 else 1.0)
    # the '!' jolts him: a 3 px shiver for 6 f when it lands
    jol = 3 * math.sin((f - 2724) * 2.4) if 0 <= f - 2724 < 6 else 0.0
    items = [("bean", blink_on(st, "beanie", f, 2709, first=40), dict(dy=chan(st, "beanie", "dy", breath(f, 2, 90, .3)))),
             ("fol", 0, dict(dy=chan(st, "follower", "dy", breath(f, 2, 90)), dx=jol))]
    frame(c, st, S28, items, drift=(26, 0), live=lambda c: motes(c, f, (100, 150, 980, 700), 22, 28, k=.45),
          top=None)
    # the bubble rides with the picture (inside the camera), drawn after the figures
    if pb > 0:
        with SL.camera(c, st): G.bang(c, 330, 340, 150, p=pb)

# ------------------------------------------------------------------ SHOT 29: HIGH FRONT 3/4, HE GLIDES, HIS PATH AHEAD (f2774-2861)
C29 = ((0.3, 2.7, 4.0), (0, .4, 12), 950)
def cam29(): return Cam(*C29[:2], f=C29[2])
L29, RD29 = (-.25, -.55, .8), (.15, -1, 0)
def s29_bg(): return hallway().paint(cam29())
def s29_L(): return hall_L(cam29(), 1.0, haze=(150, 900))
HX29, HY29, R29 = 640, 620, 140
Z29 = (1.38, 690, 560)
N29 = 32
def s29_body(ph):
    c_ = swing(ph, N29)
    arms = [dict(sh="near", hand=(470 + 4 * c_, 960 - 4 * c_), bend=.35, hr=R29 * .3, hold_under=cup_hold(160, L29, RD29)),
            dict(sh="far", hand=(832 - 14 * c_, 1120 + 8 * c_), bend=-.2, hr=R29 * .3, front=False)]
    return [silrim(body("planner", HX29, HY29, R29, -30, 18, L29, RD29, arms=arms, bottom=8.8, z=Z29, stride=ph / N29), RD29)]
def s29_head(stt):
    pitch, e, bl = stt
    sp = SP(mouth="flat", lid=.2, look=(lin(0, -.6, e), lin(.9, -.5, e)))
    if bl: sp["eyes"] = "closed"
    return [silrim(headp("planner", HX29, HY29, R29, -30, pitch, sp, L29, RD29, z=Z29), RD29)]
CROWD29 = [(250, 330, 62, 25, 3), (450, 260, 54, -15, 11), (820, 300, 58, -30, 7), (180, 560, 80, 35, 18), (950, 520, 78, -35, 23)]
NC29 = 16
def s29_crowd(stt):
    i, ph = stt; x, y, r, yaw, ci = CROWD29[i]
    p = P(1.0); q = Plane()
    grounded(p, q, G.commuter(ci), x, y, r, yaw, 30, SP(mouth="flat", look=(0, .3)), L29, RD29, bottom=6.6, stride=ph / NC29, arms=[swing_arm(x, y, r, yaw, ph, NC29, 3.3)])
    return [q, silrim(p, RD29, .55, 6)]
S29 = Shot(29, s29_bg, dict(body=s29_body, head=s29_head, crowd=s29_crowd), s29_L, dict(body=0, head=(8.0, 1.0, False)), median=40)
PATH29 = [(300, 1290), (262, 1340), (250, 1400), (300, 1520), (210, 1700), (160, 1960)]
def shot29(c, f, st):
    lf = f - 2774
    e = qz(tw(f, 2787, 8), .125); pitch = qz(lin(20, 8, tw(f, 2793, 12)), 1.0)      # eyes first, then the head lifts to the path
    pth = chan(st, "layer", "path", ease((f - 2801) / 14)) if st.get("beats") else ease((f - 2801) / 14)
    bl = blink_on(st, "planner", f, 2774, first=70)
    dy = chan(st, "planner", "dy", breath(f, 1.5, 16))
    items = []
    for i in range(len(CROWD29)):
        items.append(("crowd", (i, phase(lf, 36, NC29, (i * .37) % 1)), dict(dx=lf * (.4 if CROWD29[i][3] > 0 else -.4), dy=lf * .25)))
    items += [("body", phase(lf, 32, N29), dict(dy=dy)), ("head", (pitch, e, bl), dict(dy=dy))]
    def live(c):
        motes(c, f, (100, 150, 980, 800), 22, 29, k=.45)
        if pth > 0: G.layer_path(c, PATH29, p=pth, lw=7, dotted=True)
    frame(c, st, S29, items, drift=(0, -30), live=live)

# ------------------------------------------------------------------ SHOT 30: LOW 3/4, THREE GHOST COPIES (f2862-2967)
C30 = ((.6, .9, 5.0), (-.6, 1.5, 30), 900)
def cam30(): return Cam(*C30[:2], f=C30[2])
L30, RD30 = (-.3, -.35, .85), (-.4, -1, 0)
def s30_bg(): return cv2.GaussianBlur(hallway().paint(cam30()), (0, 0), 1.6)
def s30_L(): return hall_L(cam30(), 1.1)
N30 = 32
HX30, HY30, R30, FY30 = 750, 620, 124, 1800               # the hero, whole, head to shoes
EYE30 = 985.0                                            # the camera's eye level on screen: heads and feet of the ghosts run to it
SLOT30 = [(750, 1.0), (534, .80), (356, .65), (210, .52), (90, .42)]     # his own place, then 1, 2, 3 steps ahead (x, size); slot 4: where a new one comes from
def slot30(u):
    """screen place of a figure u steps ahead of him (continuous): x, head y, size; on the floor's perspective"""
    u = max(0.0, min(3.999, u)); k = int(u); t = u - k
    x = lin(SLOT30[k][0], SLOT30[k + 1][0], t); z = lin(SLOT30[k][1], SLOT30[k + 1][1], t)
    return x, EYE30 + (HY30 - EYE30) * z, z
def s30_planner(stt):
    ph, bl, ghost = stt; r, hx, hy = R30, (540 if ghost else HX30), HY30; c_ = swing(ph, N30)
    if ghost: arms = [dict(sh="near", hand=(hx - r * (1.3 - .25 * c_), hy + r * 3.4), bend=.1, hr=r * .3), dict(sh="far", hand=(hx + r * (1.25 - .25 * c_), hy + r * 3.3), bend=-.1, hr=r * .3, front=False)]
    else: arms = [dict(sh="near", hand=(hx - r * (1.3 - .05 * c_), hy + r * (2.6 - .04 * c_)), bend=.35, hr=r * .3, hold_under=cup_hold(r * 1.1, L30, RD30)),
                  dict(sh="far", hand=(hx + r * (1.3 - .2 * c_), hy + r * (3.4 + .08 * c_)), bend=-.15, hr=r * .3, front=False)]
    sp = SP(mouth="flat", lid=.2, look=(-.8, -.1))
    if bl: sp["eyes"] = "closed"
    q = shadow_plane([(hx, FY30, r * 1.3, r * .22)], .5, 12)
    p = whole("planner", hx, hy, r, -36, -8, sp, L30, RD30, bottom=8, arms=arms, stride=ph / N30, foot_y=FY30)
    return [silrim(p, RD30)] if ghost else [q, silrim(p, RD30)]
S30 = Shot(30, s30_bg, dict(planner=s30_planner), s30_L, dict(planner=(0, False, False)), median=40)
_GHOSTS = {}
def ghost30(ph):
    if ph not in _GHOSTS: _GHOSTS[ph] = G.ghost_image(S30.alpha("planner", (ph, False, True)), G.CYAN, fill=.34)
    return _GHOSTS[ph]
def shot30(c, f, st):
    """he walks in place under a moving camera; three ghosts of himself stand 1, 2 and 3 steps ahead on the floor. On 'ahead' he reaches
    the first: the row slides one step toward him, the first passes BEHIND him and bursts, and a new third one comes in"""
    lf = f - 2862
    g = [chan(st, "layer", k, ease((f - (2892 + 6 * j)) / 6)) for j, k in enumerate(("g1", "g2", "g3"))]
    sh = tw(f, 2918, 24); burst = min(1.0, max(0.0, (f - 2934) / 10.0))
    bl = blink_on(st, "planner", f, 2862, first=200); dy = 2 * math.sin(4 * math.pi * lf / 36.0)
    S_ = S30
    def row(c):
        for k in (4, 3, 2, 1):
            a = g[k - 1] if k < 4 else tw(f, 2926, 14)
            if k == 1: a *= 1 - burst
            if a <= 0: continue
            x, y, z = slot30(k - sh)
            G.layer_ghost(c, ghost30([0, 8, 16, 24, 0][k]), x - 540, y - HY30 + 8 * (1 - min(1, a)), alpha=a * [0, 1.0, .9, .8, .8][k], scale=z, about=(540, HY30))
    n = max(1, st.get("f1", 1) - st.get("f0", 0) - 1); t = st.get("lf", 0) / n - .5; dr, cv_ = min_drift((-28, 0), n, 1.04)
    with SL.camera(c, st):
        c.save(); c.translate(W / 2 + dr[0] * t, H / 2); c.scale(cv_, cv_); c.translate(-W / 2, -H / 2)
        c.drawImage(S_.bg()[0], 0, 0, LIN)
        row(c)
        if 0 < burst < 1: G.sparkle(c, HX30 - 120, HY30 + 330, 190, burst)
        G.put(c, S_.layer("planner", (phase(lf, 36, N30), bl, False)), dy=dy)
        motes(c, f, (100, 150, 980, 800), 24, 30, k=.5)
        c.restore()

# ------------------------------------------------------------------ SHOT 31: OVER BEANIE MAN'S SHOULDER, THE TWIST (f2968-3106)
C31 = ((-.6, 1.7, 3.0), (.3, 1.5, 30), 950)
def cam31(): return Cam(*C31[:2], f=C31[2])
L31, RD31 = (-.2, -.4, .88), (.2, -1, 0)
def s31_bg(): return cv2.GaussianBlur(hallway().paint(cam31()), (0, 0), 1.8)
def s31_L(): return hall_L(cam31(), 1.1)
HX31, HY31, R31 = 360, 1000, 158
def s31_beanie(stt):
    t, dn, bl = stt                                         # t: calm -> surprised, dn: looking down at his feet (both 0..1)
    sp = SP(mouth="frown" if dn > .5 else "o" if t > .5 else "smirk", lid=lin(.25, .12, max(t, dn)), look=(lin(.85, .1, dn), lin(-.1, 1.0, dn)),
            brows="raised" if max(t, dn) > .5 else "calm", smirk_side=1)
    if bl: sp["eyes"] = "closed"
    x, y, r = HX31, HY31, R31; p = P(); o = G.person(p, "beanie", x, y, r, lin(42, 34, dn), lin(2, 24, dn), sp, L31, RD31, ink=ink_for(r), bottom=6.5)
    bent_arm(p, (x - 148, y + 235), (x - 138, y + 505), (x + 30, y + 236), "beanie", L31, RD31, r * .3, ink_for(r), o["bm"])      # hand at his lapel, above the captions
    for yy in range(y + 244, y + 336):                     # paint out the stray ink wedge inside the elbow; the forearm's own edge stays
        x0 = x - (90 if yy < y + 262 else 121); x1 = min(x - 72, int(x - 77 - .667 * (yy - y - 303))); c0 = p.rgb[yy, x0 - 4].copy()
        if x1 <= x0: continue
        c1 = p.rgb[yy, x - 70].copy() if yy < y + 290 else c0
        t = np.linspace(0, 1, x1 - x0, dtype=np.float32)[:, None]; p.rgb[yy, x0:x1] = c0 * (1 - t) + c1 * t
    return [silrim(p, RD31, .5)]
N31 = 32
def s31_planner(stt):
    ph, yaw, bl = stt; c_ = swing(ph, N31)
    sp = SP(mouth="flat", lid=.2, look=(-.4, 0))
    if bl: sp["eyes"] = "closed"
    p = P(1.3); q = Plane(); x, y, r = 720, 600, 108
    grounded(p, q, "planner", x, y, r, yaw, 0, sp, L31, RD31, bottom=6.6, stride=ph / N31,
              arms=[dict(sh="left", hand=(x - 130, y + 282 - 4 * c_), bend=.35, hr=r * .3, hold_under=cup_hold(120, L31, RD31)),
                    dict(sh="right", hand=(x + 136 - 14 * c_, y + 372 + 8 * c_), bend=-.2, hr=r * .3, front=False)])
    return [q, silrim(p, RD31)]
def s31_ghostsrc(stt):
    p = P(1.0); G.person(p, "beanie", 380, 640, 112, 40, 0, SP(), L31, RD31, ink=9, bottom=7,
                         arms=[dict(sh="left", hand=(250, 960), bend=.2, hr=112 * .3)])
    return [p]
S31 = Shot(31, s31_bg, dict(bean=s31_beanie, pl=s31_planner, gsrc=s31_ghostsrc), s31_L, dict(pl=(0, -30.0, False), bean=(0.0, 0.0, False)), median=40)
_G31 = {}
def ghost31():
    if "g" not in _G31: _G31["g"] = G.ghost_image(S31.alpha("gsrc", 0), G.CYAN, fill=.4)
    return _G31["g"]
BEAN31 = [(3030, 0.0), (3044, -1.0), (3050, -1.0), (3063, -.35), (3076, -1.25)]      # steps left into the ghost, then two air steps
def shot31(c, f, st):
    lf = f - 2968
    pos = keyed(f, BEAN31); sur = qz(tw(f, 3032, 10), .25); dn = qz(tw(f, 3079, 14), .1)
    ghost = chan(st, "layer", "ghost", ease((f - 3005) / 6)); gone = chan(st, "layer", "gone", ease((f - 3042) / 6))
    trav = chan(st, "planner", "travel", lf / 138.0); veer = tw(f, 3000, 14)
    pdx = -28 + 10 * trav + 24 * ramp(f - 3000, 1 / 100.0, 14); pdy = 30 * trav; psc = 1 + .09 * trav
    items = [("pl", (phase(lf, 36, N31), qz(lin(-30, 8, veer), 2.0), blink_on(st, "planner", f, 2968, first=200)), dict(dx=pdx, dy=pdy + 1.5 * math.sin(4 * math.pi * lf / 36.0), scale=psc, about=(720, 600))),
             None,
             ("bean", (sur, dn, blink_on(st, "beanie", f, 2968, first=45) and dn == 0 and sur == 0), dict(dx=42 * pos, dy=breath(f, 1.5, 60)))]
    def live(c):
        motes(c, f, (300, 150, 1000, 800), 24, 31, k=.5)
        if ghost > 0 and gone < 1:
            G.layer_ghost(c, ghost31(), -40 * ghost, breath(f, 3, 40), alpha=ghost * (1 - gone))
    # the ghost stands BETWEEN the planner and Beanie: draw it in the middle of the item list
    def frame_with_ghost():
        lf_ = st.get("lf", 0); n = max(1, st.get("f1", 1) - st.get("f0", 0) - 1); t = lf_ / n - .5
        with SL.camera(c, st):
            dr, cv_ = min_drift((28, 0), n, 1.04)
            c.save(); c.translate(W / 2 + dr[0] * t, H / 2); c.scale(cv_, cv_); c.translate(-W / 2, -H / 2)
            img, _ = S31.bg(); c.drawImage(img, 0, 0, LIN)
            G.put(c, S31.layer(*items[0][:2]), **items[0][2])
            live(c)
            G.put(c, S31.layer(*items[2][:2]), **items[2][2])
            c.restore()
    frame_with_ghost()

SHOTS = {19: shot19, 20: shot20, 21: shot21, 22: shot22, 23: shot23, 24: shot24, 25: shot25, 26: shot26, 27: shot27, 28: shot28,
         29: shot29, 30: shot30, 31: shot31}
