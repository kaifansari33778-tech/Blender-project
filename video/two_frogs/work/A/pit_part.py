

# ============================================================================================================================
# ====================================================================== THE PIT (one 3D set, ray-cast per pixel)
# ============================================================================================================================
# World units = frog units (frog 2: head ~2.5 wide, ~4.5 long). y up; the rim circle at y = 0, the mud floor at y = -DEPTH.
# Compass: WEST = world -x (the sun's side), EAST = +x, NORTH = +z. The crowd sits on the WEST rim, so every view up the wall
# toward them is back-lit. sun = the sun's height in degrees over the rim line (the story clock, shot["state"]["sun"]).
PIT_R, PIT_D = 10.0, 46.0
FOREST_R = 70.0

def _hash2(i, j, seed=0):
    h = (i * 374761393 + j * 668265263 + seed * 2246822519) & 0xffffffff
    h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff
    return (h ^ (h >> 16)) / 4294967295.0

_NOISE = {}
def _noise_tex(seed, n=256, blur=6):
    k = (seed, n, blur)
    if k not in _NOISE:
        r = np.random.default_rng(seed).random((n, n)).astype(np.float32)
        r = np.tile(r, (3, 3)); r = cv2.GaussianBlur(r, (0, 0), blur)[n:2 * n, n:2 * n]
        r = (r - r.mean()) / (r.std() + 1e-6)
        _NOISE[k] = r
    return _NOISE[k]

def noise(u, v, scale=1.0, seed=0, blur=6):
    """smooth tileable value noise (~N(0,1)) at (u, v) / scale"""
    t = _noise_tex(seed, 256, blur)
    u, v = np.broadcast_arrays(np.asarray(u, np.float64), np.asarray(v, np.float64))
    mu = ((u / scale) * 32.0) % 256; mv = ((v / scale) * 32.0) % 256
    if mu.ndim == 1: mu, mv = mu[None, :], mv[None, :]
    if mu.ndim == 0: mu, mv = mu.reshape(1, 1), mv.reshape(1, 1)
    return cv2.remap(t, mu.astype(np.float32), mv.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)

def fbm(u, v, scale=1.0, seed=0, oct=3):
    out = 0; a = 1.0; tot = 0
    for o in range(oct):
        out = out + a * noise(u, v, scale / (2 ** o), seed + o * 17); tot += a; a *= .5
    return out / tot

def anoise(az, v, mult, scale=1.0, seed=0):
    """noise(az * mult, v, scale) made exactly periodic in az (no seam where the angle wraps, which is due WEST)"""
    K = max(1, int(round(2 * math.pi * mult / (8.0 * scale))))
    u = (np.asarray(az) / (2 * math.pi)) % 1.0 * 8.0 * scale * K
    return noise(u, v, scale, seed)

_CROWN = {}
def crown_profile(seed, n_trees=150, h0=14.0, h1=22.0, n=8192):
    """tree-line height (world units) over azimuth: round crowns of separate trees (bumps, a few sub-bumps each), periodic"""
    k = (seed, n_trees, h0, h1, n)
    if k in _CROWN: return _CROWN[k]
    rng = np.random.default_rng(seed); g = np.linspace(-math.pi, math.pi, n, endpoint=False)
    prof = np.full(n, h0)
    for i in range(n_trees):
        c = rng.uniform(-math.pi, math.pi); w = rng.uniform(.8, 2.0) * 2 * math.pi / n_trees * 1.5; h = rng.uniform(h0 + (h1 - h0) * .3, h1)
        for j in range(4):
            cj = c + rng.uniform(-.55, .55) * w; wj = w * rng.uniform(.45, .7); hj = h * rng.uniform(.88, 1.0) if j else h
            dd = (g - cj + math.pi) % (2 * math.pi) - math.pi
            q = np.clip(1 - (dd / wj) ** 2, 0, 1)
            prof = np.maximum(prof, h0 + (hj - h0) * np.sqrt(q))
    prof = np.maximum(prof, h0)
    _CROWN[k] = (g, prof)
    return _CROWN[k]

def crown_at(az, seed, **kw):
    g, prof = crown_profile(seed, **kw)
    return np.interp(np.asarray(az), g, prof, period=2 * math.pi)

def sun_dir(sun_deg, az=180.0):
    """unit world vector TO the sun: az 180 = west (-x)"""
    e = math.radians(sun_deg if sun_deg is not None else 10.0); a = math.radians(az)
    return np.array([math.cos(e) * math.cos(a), math.sin(e), math.cos(e) * math.sin(a)])

# sky palettes by the story clock: (zenith, upper, horizon, near-sun, sun core)
def sky_pal(sun):
    if sun is None: sun = 10
    t = float(np.clip((sun - 4) / 10.0, 0, 1))      # 1 = gold (sun 14), 0 = red (sun <= 4)
    z = D.mix("#c08a7a", "#f2d49c", t); up = D.mix("#ec9a5e", "#fac874", t); hz = D.mix("#f07a3a", "#ffd27a", t)
    ns = D.mix("#ff8a3a", "#fff0b8", t); core = D.mix("#ffc070", "#fffbe8", t)
    return dict(zenith=z, upper=up, horizon=hz, near=ns, core=core, rim=D.mix("#ff7a40", "#ffd890", t), t=t)

def _seamless_u(t, band=.1):
    """make a texture wrap round in u: near the seam blend in a copy rolled by half its width (continuous across the seam)"""
    TU = t.shape[1]; u = np.arange(TU, dtype=np.float32)
    d = np.minimum(u, TU - 1 - u) / (band * TU)
    w = (1 - D.smoothstep(0, 1, np.clip(d, 0, 1)))[None, :, None]
    return t * (1 - w) + np.roll(t, TU // 2, axis=1) * w

class Pit:
    """the pit as one layout. render(cam, sun) -> dict(img (h,w,3 float), sky/wall/floor/ground/forest masks, depth, P).
    Extra arguments: h, w, oy (render a taller picture: pixel rows are offset by oy, for the crane in 6), mood dict to tint."""
    def __init__(self, R=PIT_R, D_=PIT_D, seed=3):
        self.R, self.D, self.seed = R, D_, seed
        rng = np.random.default_rng(seed)
        # roots: (u0 along the wall, y top, length, amp, freq, phase, width)
        self.roots = []
        for i in range(46):
            yt = -rng.uniform(.3, 1.0) ** 1.6 * self.D * .75
            self.roots.append((rng.uniform(0, 2 * math.pi * R), yt, rng.uniform(2.5, 9), rng.uniform(.3, 1.2), rng.uniform(.3, .9),
                               rng.uniform(0, 6.28), rng.uniform(.05, .16) * (1.6 if yt > -6 else 1.0)))

    # ---------------------------------------------------------------- rays
    def rays(self, cam, w=W, h=H, oy=0.0, ox=0.0):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
        yy += oy + .5; xx += ox + .5
        d = (cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d

    def render(self, cam, sun=12, w=W, h=H, oy=0.0, ox=0.0, wall_k=1.0, detail=1.0, rays=None):
        """rays: optional (e (h, w, 3) per-pixel eye points, d (h, w, 3) unit directions) for a moving-eye (crane) picture"""
        R, Dp = self.R, self.D
        if rays is None:
            d = self.rays(cam, w, h, oy, ox); e = np.broadcast_to(cam.e, d.shape)
        else:
            e, d = rays; h, w = d.shape[:2]
        ex, ey, ez = e[..., 0], e[..., 1], e[..., 2]
        INF = 1e9
        # floor disc
        tf = np.where(d[..., 1] < -1e-9, (-Dp - ey) / np.minimum(d[..., 1], -1e-9), INF)
        Pf = e + d * np.where(tf < INF, tf, 0)[..., None]
        tf = np.where((tf > 0) & (Pf[..., 0] ** 2 + Pf[..., 2] ** 2 < R * R), tf, INF)
        # inner wall: the exit root of the infinite cylinder, y in (-D, 0)
        a = d[..., 0] ** 2 + d[..., 2] ** 2; b = 2 * (ex * d[..., 0] + ez * d[..., 2]); c = ex ** 2 + ez ** 2 - R * R
        disc = b * b - 4 * a * c; sq = np.sqrt(np.maximum(disc, 0))
        t2 = np.where(disc > 0, (-b + sq) / (2 * a + 1e-12), INF)
        Pw = e + d * np.where(t2 < INF, t2, 0)[..., None]
        tw = np.where((t2 > 0) & (Pw[..., 1] < 0) & (Pw[..., 1] > -Dp), t2, INF)
        # ground outside the rim
        tg = np.where(np.abs(d[..., 1]) > 1e-9, -ey / np.where(np.abs(d[..., 1]) > 1e-9, d[..., 1], 1), INF)
        Pg = e + d * np.where(tg < INF, tg, 0)[..., None]
        rg = np.sqrt(Pg[..., 0] ** 2 + Pg[..., 2] ** 2)
        tg = np.where((tg > 0) & (rg >= R) & (rg < FOREST_R), tg, INF)
        t = np.minimum(np.minimum(tf, tw), tg)
        floor = (t == tf) & (t < INF); wall = (t == tw) & (t < INF) & ~floor; ground = (t == tg) & (t < INF) & ~floor & ~wall
        rest = t >= INF
        # forest ring and sky (directions)
        az = np.arctan2(d[..., 2], d[..., 0])
        el = np.degrees(np.arcsin(np.clip(d[..., 1], -1, 1)))
        # the tree line: two rows of round crowns (near dark, far behind it in haze)
        tree_h = crown_at(az, self.seed + 5, n_trees=70, h0=9.0, h1=19.0)
        far_h = crown_at(az, self.seed + 7, n_trees=50, h0=17.0, h1=27.0)
        dist_h = FOREST_R
        tree_el = np.degrees(np.arctan2(tree_h - ey, dist_h))
        far_el = np.degrees(np.arctan2(far_h - ey, dist_h * 1.5))
        forest = rest & (el < tree_el); far = rest & ~forest & (el < far_el); sky = rest & ~forest
        img = np.zeros((h, w, 3), np.float32)
        pal = sky_pal(sun); S = sun_dir(sun)
        # ---- sky
        cosang = d @ S
        sun_el = sun if sun is not None else 10
        hz_t = np.clip((el - sun_el * .3) / 40.0, 0, 1)
        skyc = D.ramp(hz_t.astype(np.float32), [(0, pal["horizon"]), (.35, pal["upper"]), (1, pal["zenith"])])
        near = np.clip(cosang, 0, 1) ** 6
        skyc = skyc + (np.array(D.C(pal["near"]), np.float32) - skyc) * (near * .8)[..., None]
        # soft clouds: streaks lit from below by the low sun
        cl = (anoise(az, el * .6, 18, 3.0, self.seed + 9) * .57 + anoise(az, el * 1.2, 36, 1.5, self.seed + 26) * .29 + anoise(az, el * 2.4, 72, .75, self.seed + 43) * .14) \
             * D.smoothstep(2, 14, el) * D.smoothstep(55, 25, el)
        cl = np.clip(cl - .35, 0, 1)
        clc = D.mix(pal["near"], pal["upper"], .5)
        skyc = skyc + (np.array(D.C(clc), np.float32) - skyc) * (cl * .55)[..., None]
        img[sky] = skyc[sky]
        # far crowns: the sky colour thickened (haze), a soft rim toward the sun
        if far.any():
            fcf = skyc * .72 + np.array(D.C("#4a5040"), np.float32) * .28
            fcf = fcf + (np.array(D.C(pal["near"]), np.float32) - fcf) * (np.clip(cosang, 0, 1) ** 10 * .4)[..., None]
            img[far] = fcf[far]
        # ---- forest ring: back-lit trunks and canopy (dark, warm, rimmed toward the sun)
        fcol = np.array(D.C("#2e3a22"), np.float32)
        fb = .55 + .45 * np.clip(cosang, 0, 1) ** 3
        trunks = D.smoothstep(1.2, 1.6, anoise(az, 0, 90, 1.0, self.seed + 11)) * D.smoothstep(tree_el - 2, tree_el - 8, el)
        fc = fcol[None, None, :] * (fb[..., None]) * (1 - .25 * trunks[..., None])
        fc = fc + (np.array(D.C(pal["near"]), np.float32) - fc) * (np.clip(cosang, 0, 1) ** 8 * .55)[..., None]
        edge = D.smoothstep(tree_el - 1.0, tree_el, el) * (.25 + .75 * np.clip(cosang, 0, 1) ** 4)
        fc = fc + (np.array(D.C(pal["rim"]), np.float32) - fc) * (edge * .55)[..., None]
        img[forest] = fc[forest]
        # ---- ground outside the rim (moss and leaf litter, lit low from the west)
        if ground.any():
            gx, gz = Pg[..., 0], Pg[..., 2]
            foot = (np.where(ground, t, 1.0) / cam.f) / np.clip(np.abs(d[..., 1]), .05, 1) * 24.0
            gcol = self._sample(self.ground_tex(), (gx * 24.0 + 512).astype(np.float32), (gz * 24.0 + 512).astype(np.float32), foot, wrap=True)[..., :3]
            gcol = gcol * (.75 + .45 * float(np.clip(S[1] * 3, 0, 1)))
            img[ground] = gcol[ground]
        # ---- wall
        if wall.any():
            img[wall] = self._wall(Pw, d, S, pal, sun, detail, np.where(wall, t, 1.0), cam.f)[wall] * wall_k
        if floor.any():
            img[floor] = self._floor(Pf, d, S, pal, sun, np.where(floor, t, 1.0), cam.f)[floor]
        depth = np.where(rest, 1e4, t)
        P = e + d * np.where(rest, 1e3, t)[..., None]
        return dict(img=np.clip(img, 0, 1), sky=sky, forest=forest, ground=ground, wall=wall, floor=floor, depth=depth, P=P, d=d, pal=pal)

    def lit(self, P, S):
        """a wall point is in sun when the ray to the sun leaves through the opening and the face turns toward the sun"""
        R = self.R; tt = (0 - P[..., 1]) / max(S[1], 1e-3)
        Q = P + S[None, None, :] * tt[..., None]
        rr = np.sqrt(P[..., 0] ** 2 + P[..., 2] ** 2) + 1e-6
        facing = (-(P[..., 0] * S[0] + P[..., 2] * S[2]) / rr) > .02
        return ((Q[..., 0] ** 2 + Q[..., 2] ** 2) < R * R * .995) & facing

    # ---------------------------------------------------------------- textures (painted once, kept on disk, sampled with a mip pyramid)
    TPU = 48.0                                        # texels per world unit
    def _tex(self, name, fn):
        if not hasattr(self, "_texs"): self._texs = {}
        if name in self._texs: return self._texs[name]
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_pit"); os.makedirs(folder, exist_ok=True)
        key = hashlib.sha1((_deep_src(fn) + repr((self.R, self.D, self.seed, self.TPU))).encode()).hexdigest()[:12]
        path = os.path.join(folder, "%s_%s.png" % (name, key))
        if os.path.exists(path):
            t = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            t = t[..., [2, 1, 0] + ([3] if t.shape[2] == 4 else [])].astype(np.float32) / 255
        else:
            t = np.clip(fn(), 0, 1).astype(np.float32)
            o = (t * 255 + .5).astype(np.uint8); o = o[..., [2, 1, 0] + ([3] if o.shape[2] == 4 else [])]
            tmp = path + ".%d.tmp.png" % os.getpid(); cv2.imwrite(tmp, o); os.replace(tmp, path)
        pyr = [t]
        for _ in range(6): pyr.append(cv2.pyrDown(pyr[-1]))
        self._texs[name] = pyr
        return pyr

    def _sample(self, pyr, tu, tv, foot, wrap=True):
        """sample a texture pyramid at texel coords (tu, tv) with footprint `foot` texels per pixel (trilinear)"""
        lev = np.clip(np.log2(np.maximum(foot, 1e-3)), 0, len(pyr) - 1.001)
        out = np.zeros(tu.shape + (pyr[0].shape[2],), np.float32)
        l0 = np.floor(lev).astype(np.int32); fr = (lev - l0)[..., None].astype(np.float32)
        bm = cv2.BORDER_WRAP if wrap else cv2.BORDER_REFLECT
        for L in range(len(pyr)):
            sel = (l0 == L) | (l0 + 1 == L)
            if not sel.any(): continue
            k = 2.0 ** L
            s = cv2.remap(pyr[L], (tu / k).astype(np.float32), (tv / k).astype(np.float32), cv2.INTER_LINEAR, borderMode=bm)
            wgt = np.where((l0 == L)[..., None], 1 - fr, 0) + np.where((l0 + 1 == L)[..., None], fr, 0)
            out += s * wgt
        return out

    def wall_tex(self):
        R, Dp, T = self.R, self.D, self.TPU
        TU, TV = int(round(2 * math.pi * R * T)), int(round(Dp * T))
        def mk():
            rng = np.random.default_rng(self.seed + 100)
            vv, uu = np.mgrid[0:TV, 0:TU].astype(np.float32)
            u = uu / T; y = -vv / T                           # y: 0 at the rim (row 0) down to -D
            depth_t = np.clip(-y / Dp, 0, 1)
            wav = y + .9 * noise(u, y * .2, 6.0, self.seed + 31) + .3 * noise(u, y, 1.5, self.seed + 32)
            band = (np.sin(wav * 1.15) * .5 + .5) * .6 + (np.sin(wav * 3.1 + 1.3) * .5 + .5) * .4
            top = D.ramp(band.astype(np.float32), [(0, "#94602e"), (.4, "#b8823e"), (.7, "#cc9a50"), (1, "#7e5028")])
            deep = D.ramp(band.astype(np.float32), [(0, "#36504c"), (.5, "#4a6660"), (1, "#5e7262")])
            k = D.smoothstep(.12, .8, depth_t)[..., None]
            col = top * (1 - k) + deep * k
            col = col * (1 + .12 * fbm(u, y, 2.0, self.seed + 33)[..., None])
            # dark seams under each stratum lip (a ledge shadow), light tops
            seam = D.smoothstep(.93, .99, np.sin(wav * 1.15 - 1.2) * .5 + .5)
            col = col * (1 - .35 * seam[..., None])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            # pebbles: shaded ovals
            for i in range(int(TU * TV / 1500)):
                x, yv = rng.uniform(0, TU), rng.uniform(0, TV)
                r = rng.uniform(.05, .22) * T
                if rng.random() < .5: r *= .6
                ang = rng.uniform(0, 180); ry = r * rng.uniform(.55, .85)
                base = np.array(D.C(D.mix("#a89a84", "#6e6458", rng.random())), np.float32) * 255
                for dx in ((0, TU, -TU) if (x < r * 2 or x > TU - r * 2) else (0,)):
                    c = (int((x + dx) * 4), int(yv * 4))
                    cv2.ellipse(img, (c[0] + 6, c[1] + 10), (int(r * 4), int(ry * 4)), ang, 0, 360, tuple(float(v) * .45 for v in base), -1, cv2.LINE_AA, 2)
                    cv2.ellipse(img, c, (int(r * 4), int(ry * 4)), ang, 0, 360, tuple(float(v) for v in base), -1, cv2.LINE_AA, 2)
                    cv2.ellipse(img, (c[0] - int(r * 1.2), c[1] - int(ry * 1.4)), (int(r * 2), int(ry * 1.6)), ang, 0, 360,
                                tuple(min(255, float(v) * 1.35) for v in base), -1, cv2.LINE_AA, 2)
            # roots: tapered dark curves with a lit edge, thicker near the rim
            for (u0, yt, ln, amp, fq, ph, wd) in self.roots:
                ys = np.linspace(yt, yt - ln, 40)
                us = u0 + amp * np.sin(ys * fq + ph) + .3 * np.sin(ys * fq * 3.1 + ph * 2)
                for dx in (0, -2 * math.pi * R, 2 * math.pi * R):
                    pts = np.stack([(us + dx) * T, -ys * T], 1)
                    for kk in range(len(pts) - 1):
                        wpx = max(1, int(wd * T * (1 - kk / len(pts) * .8) * 2))
                        a_, b_ = tuple(int(v * 4) for v in pts[kk]), tuple(int(v * 4) for v in pts[kk + 1])
                        cv2.line(img, a_, b_, (52, 34, 24), wpx, cv2.LINE_AA, 2)
                        cv2.line(img, (a_[0] - 4 * max(1, wpx // 3), a_[1]), (b_[0] - 4 * max(1, wpx // 3), b_[1]), (150, 108, 70), max(1, wpx // 3), cv2.LINE_AA, 2)
            # thin cracks
            for i in range(160):
                x, yv = rng.uniform(0, TU), rng.uniform(0, TV); pts = [(x, yv)]
                for k_ in range(6):
                    x += rng.uniform(-8, 8); yv += rng.uniform(4, 14); pts.append((x, yv))
                cv2.polylines(img, [np.array(pts, np.int32) * 4], False, (60, 42, 32), 1, cv2.LINE_AA, 2)
            col = img.astype(np.float32) / 255
            # moss: under the lip and clumps on the ledges, with darker cores
            moss = D.smoothstep(-3.4, -1.0, y + .9 * noise(u, 0, 3.0, self.seed + 34))
            moss = np.maximum(moss, D.smoothstep(.62, .92, np.sin(wav * 1.15 + .4) * .5 + .5) * D.smoothstep(.5, 1.4, noise(u, y, 2.5, self.seed + 35)) * .9
                              * D.smoothstep(.9, .3, depth_t))
            mn = noise(u, y, .5, self.seed + 36)
            mcol = D.ramp(np.clip(mn * .3 + .5, 0, 1).astype(np.float32), [(0, "#2e4a1c"), (.6, "#5a7a2c"), (1, "#86a03a")])
            col = col * (1 - moss[..., None]) + mcol * moss[..., None]
            # wet: darker and slightly glossy low down
            wet = D.smoothstep(.45, 1.0, depth_t) * np.clip(noise(u * 4, y * .15, 1.0, self.seed + 37) * .5 + .5, 0, 1)
            col = col * (1 - .25 * wet[..., None])
            return _seamless_u(np.dstack([col, np.clip(wet, 0, 1)]))
        return self._tex("wall", mk)

    def floor_tex(self):
        R, T = self.R, self.TPU
        N = int(2 * R * T) + 2
        def mk():
            rng = np.random.default_rng(self.seed + 200)
            vv, uu = np.mgrid[0:N, 0:N].astype(np.float32)
            x = uu / T - R; z = vv / T - R
            n1 = fbm(x, z, 3.0, self.seed + 41)
            col = D.ramp(np.clip(n1 * .3 + .5, 0, 1).astype(np.float32), [(0, "#3a2c20"), (.5, "#56402c"), (1, "#6e5434")])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            for i in range(900):
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.05, .22) * T
                base = np.array(D.C(D.mix("#8a7a66", "#5a4a3e", rng.random())), np.float32) * 255
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 3)), rng.uniform(0, 180), 0, 360, tuple(float(v) for v in base), -1, cv2.LINE_AA, 2)
            for i in range(90):     # dead leaves and twigs
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.25, .6) * T
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 1.6)), rng.uniform(0, 180), 0, 360,
                            tuple(float(v) for v in np.array(D.C(D.mix("#8a5a2a", "#6a4a2a", rng.random()))) * 255), -1, cv2.LINE_AA, 2)
            col = img.astype(np.float32) / 255
            pud = D.smoothstep(.55, .8, noise(x, z, 3.5, self.seed + 42))
            return np.dstack([col, pud])
        return self._tex("floor", mk)

    def ground_tex(self):
        T = 24.0; N = 1024
        def mk():
            rng = np.random.default_rng(self.seed + 300)
            vv, uu = np.mgrid[0:N, 0:N].astype(np.float32)
            x = uu / T; z = vv / T
            n1 = fbm(x, z, 4.0, self.seed + 21)
            col = D.ramp(np.clip(n1 * .3 + .5, 0, 1).astype(np.float32), [(0, "#3e5222"), (.5, "#5e7030"), (1, "#7a7034")])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            for i in range(500):
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.2, .5) * T
                c = np.array(D.C(D.mix("#7a6430", "#5a4a26", rng.random()))) * 255
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 1.8)), rng.uniform(0, 180), 0, 360, tuple(float(v) for v in c), -1, cv2.LINE_AA, 2)
            t = _seamless_u(np.dstack([img.astype(np.float32) / 255, np.zeros((N, N), np.float32)]), .15)
            return _seamless_u(t.transpose(1, 0, 2), .15).transpose(1, 0, 2)
        return self._tex("ground", mk)

    def _wall(self, P, d, S, pal, sun, detail, t=None, f=1000.0):
        R, Dp, T = self.R, self.D, self.TPU
        th = np.arctan2(P[..., 2], P[..., 0]); u = (th % (2 * math.pi)) * R; y = P[..., 1]     # the texture seam faces EAST
        # footprint: the world size of a pixel on the wall (grazing views shrink it along the wall: the max axis)
        nrm = -np.stack([P[..., 0], np.zeros_like(y), P[..., 2]], -1) / R
        cosi = np.clip(np.abs(np.einsum("ijk,ijk->ij", d, nrm)), .08, 1)
        foot = (t / f) / cosi * T if t is not None else np.ones_like(y)
        tx = self._sample(self.wall_tex(), (u * T).astype(np.float32), (-y * T).astype(np.float32), foot)
        col, wet = tx[..., :3], tx[..., 3]
        depth_t = np.clip(-y / Dp, 0, 1)
        amb = .5 + .5 * (1 - depth_t) ** 1.5
        sky_c = np.array(D.C(pal["upper"]), np.float32) * .45 + np.array(D.C("#a8bcbc"), np.float32) * .55
        out = col * (amb[..., None] * sky_c)
        Lm = cv2.GaussianBlur(self.lit(P, S).astype(np.float32), (0, 0), 3)
        sunc = np.array(D.C(pal["near"]), np.float32)
        out = out * (1 - Lm[..., None]) + col * sunc * 1.15 * Lm[..., None]
        out = out + np.array(D.C("#c8dcd8"), np.float32) * (wet * .07 * (1 - depth_t * .3))[..., None]
        dk = D.smoothstep(.45, 1.0, depth_t)[..., None]
        out = out * (1 - dk * .3) + np.array(D.C("#22343a"), np.float32) * dk * .3 * np.clip(out.mean(axis=2, keepdims=True) * 2.2, 0, 1)
        # bounce off the wet floor: cool teal lifting the lowest metres so the deep wall keeps its form
        bo = D.smoothstep(.55, 1.0, depth_t)[..., None]
        out = out + col * np.array(D.C("#4a8a8a"), np.float32) * bo * .45
        # damp glints: small wet highlights, warm gold near the rim, cool teal down low
        gl = D.smoothstep(1.25, 1.9, noise(u * 1.4, y * .8, .9, self.seed + 61)) * np.clip(wet * 1.6 + .15, 0, 1)
        gcol = D.ramp(depth_t.astype(np.float32), [(0, pal["near"]), (.45, "#d8c8a0"), (1, "#7ac8c4")])
        out = out + gcol * (gl * (.28 - .1 * depth_t))[..., None]
        return out

    def _floor(self, P, d, S, pal, sun, t=None, f=1000.0):
        R, T = self.R, self.TPU
        x, z = P[..., 0], P[..., 2]
        cosi = np.clip(np.abs(d[..., 1]), .08, 1)
        foot = (t / f) / cosi * T if t is not None else np.ones_like(x)
        tx = self._sample(self.floor_tex(), ((x + R) * T).astype(np.float32), ((z + R) * T).astype(np.float32), foot, wrap=False)
        col, pud = tx[..., :3], tx[..., 3]
        refl = np.array(D.C(pal["upper"]), np.float32) * .85
        col = col * (1 - pud[..., None] * .35) + refl * pud[..., None] * .35
        r = np.sqrt(x * x + z * z) / R
        amb = .5 + .25 * (1 - r)
        return col * amb[..., None]

    # ---------------------------------------------------------------- the opening seen from the floor (a painted cheat)
    def opening(self, pl, cam, sun=12, seed=3, n=480):
        """paint the sky disc as seen from deep in the pit: a gold-to-pale gradient from the WEST edge, a low sun glowing at
        that edge, and treetop silhouettes (far in haze, near dark with a sun rim) crowding in round the opening.
        Physically the trees and the low sun are hidden by the rim from down here; the picture needs them (lead note)."""
        pal = sky_pal(sun)
        ring = [q for q in self.rim_curve(cam, 0, 360, n, y=.1) if q is not None]
        if len(ring) < 8: return None
        A = np.array(ring, np.float64); c = A.mean(0); Rr = float(np.mean(np.linalg.norm(A - c, axis=1)))
        wp = np.array(cam.pt(self.rim_pt(180, 0, .1)), np.float64)
        v = (wp - c) / (np.linalg.norm(wp - c) + 1e-9)
        Hh, Ww = pl.rgb.shape[:2]
        yy, xx = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
        m = rast(poly(ring)).full().astype(np.float32)
        # gradient: gold at the west edge, warm pale through the middle, a cooler pale opposite
        t = np.clip(((xx - wp[0]) * -v[0] + (yy - wp[1]) * -v[1]) / (2 * Rr), 0, 1)
        sky = D.ramp(t.astype(np.float32), [(0, pal["near"]), (.35, pal["upper"]), (1, D.mix(pal["zenith"], "#c8d0d0", .35))])
        pl.rgb = pl.rgb * (1 - m[..., None]) + sky * m[..., None]
        # the sun just inside the west edge, behind the trees
        sp = c + v * Rr * .86
        dd = np.sqrt((xx - sp[0]) ** 2 + (yy - sp[1]) ** 2)
        g = np.exp(-(dd / (Rr * .55)) ** 1.5) * .55 + np.exp(-(dd / (Rr * .14)) ** 2.0) * .6
        pl.rgb = 1 - (1 - pl.rgb) * (1 - np.clip(g * m, 0, 1)[..., None] * np.array(D.C(pal["core"]), np.float32))
        # crowns round the edge: far row (haze) then near row (dark, rimmed toward the sun)
        ang = np.arctan2(A[:, 1] - c[1], A[:, 0] - c[0])
        sun_a = math.atan2(v[1], v[0])
        def row(sd, h0, h1, ntr):
            hgt = crown_at(ang, seed + sd, n_trees=ntr, h0=h0, h1=h1) / 27.0
            pts = [tuple(c + (A[i] - c) * (1 - hgt[i] * .26)) for i in range(len(A))]
            return rast(poly(pts)).full().astype(np.float32)
        near_sun = (np.cos(np.arctan2(yy - c[1], xx - c[0]) - sun_a) * .5 + .5) ** 3
        inner_f = row(11, 15.0, 27.0, 70); far = m * (1 - inner_f)
        haze = sky * .55 + np.array(D.C("#5a5a44"), np.float32) * .45
        pl.rgb = pl.rgb * (1 - far[..., None]) + haze * far[..., None]
        inner_n = row(5, 10.0, 19.0, 90); near = m * (1 - inner_n)
        ncol = np.array(D.C("#2a3020"), np.float32) * (1 - near_sun[..., None] * .3) + np.array(D.C("#4a4a2c"), np.float32) * .0
        pl.rgb = pl.rgb * (1 - near[..., None]) + ncol * near[..., None]
        # the sun rim on the crown edges (strongest toward the sun)
        e1 = np.clip(cv2.GaussianBlur(inner_n, (0, 0), 2.0) - inner_n, 0, 1) * 0 + np.clip(inner_n - cv2.erode(inner_n, np.ones((5, 5), np.uint8)), 0, 1)
        e1 = np.clip(cv2.dilate(near, np.ones((5, 5), np.uint8)) * inner_n, 0, 1)
        rimk = (e1 * (.25 + .9 * near_sun))[..., None]
        pl.rgb = pl.rgb * (1 - rimk) + np.array(D.C(pal["rim"]), np.float32) * rimk
        e2 = np.clip(cv2.dilate(far, np.ones((3, 3), np.uint8)) * inner_f * (1 - near), 0, 1)
        rk2 = (e2 * (.15 + .6 * near_sun))[..., None]
        pl.rgb = pl.rgb * (1 - rk2) + np.array(D.C(pal["near"]), np.float32) * rk2
        return dict(center=tuple(c), radius=Rr, sun=tuple(sp))

    # ---------------------------------------------------------------- the rim: points, the lip, grass, crowd spots
    def rim_pt(self, phi_deg, r_off=0.0, y=0.0):
        a = math.radians(phi_deg); return np.array([(self.R + r_off) * math.cos(a), y, (self.R + r_off) * math.sin(a)])

    def rim_curve(self, cam, phi0=0, phi1=360, n=360, y=0.0, r_off=0.0):
        out = []
        for p in np.linspace(phi0, phi1, n):
            P = self.rim_pt(p, r_off, y)
            out.append(cam.pt(P) if cam.depth(P) > .3 else None)
        return out

    def lip(self, pl, cam, sun=12, phi0=0, phi1=360, ink=6, thick=.55, grass=True, seed=1, n=720, light=None, scale_px=None):
        """the rim's lip: a rounded moss/earth overhang along the circle (seen from below it is the dark edge of the ring),
        with grass blades and small fern fronds standing on it, back-lit"""
        pal = sky_pal(sun); rng = np.random.default_rng(seed)
        pts_o = self.rim_curve(cam, phi0, phi1, n, 0.15, .0)
        pts_i = self.rim_curve(cam, phi0, phi1, n, -thick, -.12)
        segs = []; cur = []
        for a, b in zip(pts_o, pts_i):
            if a is None or b is None or not (-400 < a[0] < W + 400 and -400 < a[1] < H + 400):
                if len(cur) > 2: segs.append(cur)
                cur = []
            else: cur.append((a, b))
        if len(cur) > 2: segs.append(cur)
        for sg in segs:
            shp = poly([p[0] for p in sg] + [p[1] for p in sg[::-1]])
            pl.flat(shp, "#2e3a1c")
            pl.grad(shp, [(0, "#4a5a26"), (1, "#1e2614")], sg[len(sg) // 2][0], sg[len(sg) // 2][1], alpha=.9)
            pl.stroke([p[0] for p in sg], 3, 3, pal["rim"], alpha=.55, taper=(0, 0))
        if grass:
            for i in range(0, n, 2):
                p = phi0 + (phi1 - phi0) * (i + rng.random()) / n
                base = self.rim_pt(p, rng.uniform(-.05, .5), .05)
                if cam.depth(base) < .5: continue
                bx, by = cam.pt(base)
                if not (-60 < bx < W + 60 and -200 < by < H + 60): continue
                hgt = rng.uniform(.4, 1.3) * (1.6 if rng.random() < .12 else 1)
                lean = rng.uniform(-.35, .35)
                tip = base + np.array([lean * math.cos(math.radians(p)), hgt, lean * math.sin(math.radians(p))]) + (base / np.linalg.norm(base)) * rng.uniform(-.2, .25)
                tx, ty = cam.pt(tip)
                wpx = max(1.5, cam.rad(base, .07))
                col = D.mix("#2a3418", "#4e5a24", rng.random())
                pl.stroke([(bx, by), ((bx + tx) / 2 + rng.uniform(-3, 3), (by + ty) / 2), (tx, ty)], wpx, wpx * .25, col, alpha=.95, taper=(0, .6))
                if rng.random() < .5:
                    pl.stroke([((bx + tx) / 2, (by + ty) / 2), (tx, ty)], max(1, wpx * .4), 1, pal["rim"], alpha=.5, taper=(.2, .6))

    def crowd_spot(self, phi_deg, r_off=.4, lean=28.0, scale=1.0, turn=0.0):
        """M for a crowd frog on the rim at angle phi (180 = west), facing the centre, leaning over the lip by `lean` degrees"""
        o = self.rim_pt(phi_deg, r_off, 0.0)
        heading = -phi_deg - 90 + turn          # face toward the pit's centre
        return place(o, heading, lean, 0, scale)

CROWD_ORDER = ["c3", "c5", "c1", "c4", "c6"]      # left to right seen from the pit (C2 rides on C1's head)
def crowd_phi(i, step=13.0, centre=180.0):
    """the rim angle of the i-th crowd frog in CROWD_ORDER (0..4), seen from the pit, left to right"""
    return centre - (2 - i) * step
