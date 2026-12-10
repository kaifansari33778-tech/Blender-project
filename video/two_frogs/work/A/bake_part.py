

# ============================================================================================================================
# ====================================================================== BAKING: one fixed grade per shot (shared)
# ============================================================================================================================
def grade_params2(img, median=36.0):
    """the tone fit, clamped (genius lesson): black point <= .05, total gamma .45-2.6"""
    b = float(np.percentile(img.max(axis=2), 1.0) * .9); b = min(b, .05)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(5):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(min(max(m, 1e-3), .999)); g = min(max(g, .6), 1.8)
        if g_tot * g > 2.6: g = 2.6 / g_tot
        if g_tot * g < .45: g = .45 / g_tot
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [b, float(min(max(g_tot, .45), 2.6))]

def restore_sat(img, ref, m, k=1.0):
    """give back the saturation the grade took inside mask m (characters): match ref's chroma, k = how much"""
    if m is None or k <= 0: return img
    l1 = D.lum(img)[..., None]; l0 = D.lum(ref)[..., None]
    c1 = np.linalg.norm(img - l1, axis=2, keepdims=True) + 1e-4; c0 = np.linalg.norm(ref - l0, axis=2, keepdims=True)
    ratio = np.clip(c0 / c1, 1.0, 1.8)
    out = l1 + (img - l1) * (1 + (ratio - 1) * k * m[..., None])
    return np.clip(out, 0, 1)

def finish2(img, L, prm, occl=None, chroma=.9, sat_mask=None, sat_k=.85, protect=None):
    """light pass, the shot's FIXED grade, warm darks, less chroma (not inside the frogs), soften.
    protect: a 0..1 mask of characters that stay OPAQUE: the glow, haze, motes and bloom are air BEHIND them, so under the
    mask the plain paint (its own rim light is in the paint) goes through the vignette only"""
    lit = light_pass(img, L, occl)
    if protect is not None:
        plain = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .08, .12)))
        p = np.clip(protect, 0, 1)[..., None]
        lit = lit * (1 - p) + plain * p
    g = grade_fixed(lit, prm)
    g = warm_darks(g)
    lum = D.lum(g)[..., None]
    ch = chroma if sat_mask is None else chroma + (1 - chroma) * sat_mask[..., None]
    g = np.clip(lum + (g - lum) * ch, 0, 1)
    if sat_mask is not None: g = restore_sat(g, lit, sat_mask, sat_k)
    return D.soften(g, .3, 1.0)

_ARR = {}
def arr_cache(keeper, name, fn, *extra):
    """a float picture kept on disk as float16 .npy (rooms, pits and other heavy raw layers)"""
    key = hashlib.sha1((name + _deep_src(fn) + keeper.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(keeper.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(keeper.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

class Shot:
    """A shot's kept pictures. bg(): the place (raw float rgb, full frame). layers: name -> fn(state) -> list of Planes
    (painted over bg; a Plane with .frog = True counts toward the saturation mask). L: the light-pass dict (or a fn);
    ref: {layer: state} for the reference picture the ONE grade is measured on. Each (layer, state) is finished over the bg
    with the same grade and cut to its own alpha, so layers move independently and never flash."""
    def __init__(self, keeper, n, bg, layers, L, ref, median=36.0, occl=None, chroma=.88, ver="1", pre=None, protect=0.0):
        self.pre = pre; self.protect = protect
        self.K, self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = keeper, n, bg, layers, L, ref, median, occl, chroma
        self._bg = None; self._prm = None; self._occl = None; self.ver = ver
        self.src = _deep_src(bg) + "".join(_deep_src(f) for f in layers.values()) + repr(L if not callable(L) else _deep_src(L))[:6000] + ver + (_deep_src(pre) if pre else "") + ("|protect%.2f" % protect if protect else "")
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache(self.K, "bg%s" % self.n, self.bgfn, self.ver + hashlib.sha1(self.src.encode()).hexdigest()[:12])
        return self._bg
    def P(self, img):
        """the shot's colour re-light (pre) on a composed raw picture, before the light pass"""
        return self.pre(img) if self.pre is not None else img
    def occl(self):
        if self.occlfn is None: return None
        if self._occl is None: self._occl = self.occlfn()
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return grade_params2(light_pass(self.P(img), self.L_of(), self.occl()), self.median)
            self._prm = self.K.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return finish2(self.P(self.raw_bg()), self.L_of(), self.prm(), self.occl(), self.chroma)
        return self.K.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32); fm = np.zeros((H, W), np.float32)
            for p in pls:
                a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                if getattr(p, "frog", False): fm = np.maximum(fm, np.clip(p.a, 0, 1))
            pm = fm * self.protect if (self.protect and fm.any()) else None
            fin = finish2(self.P(img), self.L_of(), self.prm(), self.occl(), self.chroma, sat_mask=fm if fm.any() else None, protect=pm)
            return sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return self.K.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt))

def frog_layer(frogs, cam, sun, **kw):
    """paint a list of (Frog, M) back to front on one Plane marked as a frog plane (the grade keeps its saturation)"""
    pl = Plane(); pl.frog = True; infos = []
    order = sorted(frogs, key=lambda fm: -cam.depth(np.array(fm[1][0], float)))
    for fr, M in order:
        M2 = (M[0], M[1], M[2] * fr.P["scale"])
        infos.append(fr.paint(pl, cam, M2, Lw=kw.get("Lw", sun_dir(sun)), **{k: v for k, v in kw.items() if k != "Lw"}))
    return pl, infos
