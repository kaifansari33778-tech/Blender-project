"""pit_v6.py - the pit as the earthen twin of the crab bucket: a true 3D cylinder, ray-cast per pixel for the painterly set shading
(warm light poured in from the opening onto the far wall where the sun really reaches, a soft hot band at its edge, darkening toward the
grazing sides and the bottom, cool dusk below, damp streaks, wet sheen), inked overlays projected and depth-tested onto it (rim ellipse,
strata rings, stones, snail, acorn, claw scrapes, mushrooms, trickle, roots, the soil lip with moss and grass, the root bridge), and the
approved v4b frogs at true scale (hard cel, warm rim, cool tint; no blur on figures).  -> lookdev/pit_v6_sheet.png (+ crab frame3_pull)"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia, cv2
import frog2d as G
from frog2d import fill, stroke, mix, INKP, ell_path
import pit_v5 as V5
from pit_v5 import sky, stone, snail, acorn, mushrooms, claw_marks, falling_leaf, fern, root, sprite, put_lit, grip, poly, shp, lin

W, H = 1080, 1920
R, D = 3.0, 9.0
OUT = "/home/user/Blender-project/video/two_frogs/lookdev/pit_v6_sheet.png"
REF = "/home/user/Blender-project/video/crab_pulls/lookdev/frame3_pull.png"
SCR = "/tmp/claude-0/s/731341091777/scratchpad"
SUN = np.array([0.0, math.sin(math.radians(52)), -math.cos(math.radians(52))])   # toward the sun: high, behind us -> lights the far wall
# the light of the hour (kit_v4.set_time sets these): warm key colour, its strength, the ambient, the cool of the bottom, the puddle's sky
LIGHT = dict(warm=(1.0, .74, .44), key=1.05, amb=1.0, cool=(.16, .14, .26), cool_k=.62, skyref=(1.0, .78, .42), floor_lit=(.22, .14, .08))

class Cam:
    def __init__(self, pos, tgt, f, cx=W / 2, cy=H / 2):
        self.p = np.array(pos, float); fw = np.array(tgt, float) - self.p; fw /= np.linalg.norm(fw)
        rt = np.cross(np.array([0, 1.0, 0]), fw); rt /= np.linalg.norm(rt); up = np.cross(fw, rt)
        self.M = np.stack([rt, up, fw]); self.f, self.cx, self.cy = f, cx, cy
    def cs(self, P): return self.M @ (np.asarray(P, float) - self.p)
    def pr(self, q): return (self.cx + self.f * q[0] / q[2], self.cy - self.f * q[1] / q[2])
    def P(self, P):
        q = self.cs(P); return self.pr(q) if q[2] > .05 else None
    def scale(self, P): return self.f / max(.05, self.cs(P)[2])
    def poly(self, pts, near=.08):
        q = [self.cs(p) for p in pts]; out = []
        for i in range(len(q)):
            a, b = q[i], q[(i + 1) % len(q)]; ia, ib = a[2] >= near, b[2] >= near
            if ia: out.append(a)
            if ia != ib: t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
        if len(out) < 3: return None
        s = [self.pr(v) for v in out]; return poly(s)
def elev_cam(pos, deg, f, cy=H / 2, yaw=0.0):
    a, b = math.radians(deg), math.radians(yaw); p = np.array(pos, float)
    return Cam(p, p + np.array([math.cos(a) * math.sin(b), math.sin(a), math.cos(a) * math.cos(b)]) * 5, f, cy=cy)
def wallp(th, y, r=R): return np.array([r * math.sin(th), y, r * math.cos(th)])

# ------------------------------------------------------------------ strata (horizontal rings on the cylinder)
STRATA = [(D - 1.1, "#5a3a2a", "#3e2a24"), (D - 3.2, "#94603a", "#6e4630"), (D - 5.9, "#b88250", "#8e6040"), (D - 7.1, "#857062", "#5e5050"),
          (-9, "#6a5048", "#3e3038")]
def wob(th, yb): return .14 * np.sin(2 * th + yb) + .07 * np.sin(5 * th + 2 * yb)
def hexrgb(h): h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# ------------------------------------------------------------------ the ray cast
def raycast(cam, outside=False, ground="#5e6e34", puddle=(-.3, 1.0, 1.05, .6)):
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    qx = (xs - cam.cx) / cam.f; qy = -(ys - cam.cy) / cam.f
    d = qx[..., None] * cam.M[0] + qy[..., None] * cam.M[1] + cam.M[2]
    d /= np.linalg.norm(d, axis=2, keepdims=True)
    o = cam.p; kind = np.zeros((H, W), np.int8); T = np.full((H, W), np.inf, np.float32)
    S = np.broadcast_to(o, d.shape).copy(); t0 = np.zeros((H, W), np.float32); act = np.ones((H, W), bool)
    if outside:
        down = d[..., 1] < -1e-6
        tp = np.where(down, (D - o[1]) / np.where(down, d[..., 1], -1), np.inf)
        P0 = o + tp[..., None] * d; r0 = np.hypot(P0[..., 0], P0[..., 2])
        gmask = down & (r0 > R); kind[gmask] = 3; T[gmask] = tp[gmask]
        act = down & (r0 <= R); S = np.where(act[..., None], P0, S); t0 = np.where(act, tp, 0)
    a = d[..., 0] ** 2 + d[..., 2] ** 2; b = 2 * (S[..., 0] * d[..., 0] + S[..., 2] * d[..., 2]); cc = S[..., 0] ** 2 + S[..., 2] ** 2 - R * R
    disc = np.maximum(b * b - 4 * a * cc, 0); tw = (-b + np.sqrt(disc)) / np.maximum(2 * a, 1e-9)
    Pw = S + tw[..., None] * d
    wall = act & (Pw[..., 1] >= 0) & (Pw[..., 1] <= D)
    sky_ = act & (Pw[..., 1] > D)
    flo = act & (Pw[..., 1] < 0)
    tf = np.where(flo, -S[..., 1] / np.where(flo, d[..., 1], -1), 0); Pf = S + tf[..., None] * d
    kind[wall] = 1; kind[flo] = 2; kind[sky_] = 0
    T[wall] = (t0 + tw)[wall]; T[flo] = (t0 + tf)[flo]
    col = np.zeros((H, W, 3), np.float32)
    v = -d
    # ---- wall
    P = Pw; th = np.arctan2(P[..., 0], P[..., 2]); y = P[..., 1]
    n = np.stack([-P[..., 0] / R, np.zeros_like(y), -P[..., 2] / R], -1)
    base = np.zeros_like(col)
    yy = y + wob(th, y)
    tops = [D + 2] + [s[0] for s in STRATA[:-1]]
    for (yb, c0, c1), yt in zip(STRATA, tops):
        m = (yy <= yt) & (yy > yb)
        tt = np.clip((yt - yy) / max(.5, min(yt, D) - max(yb, 0)), 0, 1)[..., None]
        base = np.where(m[..., None], hexrgb(c0) * (1 - tt) + hexrgb(c1) * tt, base)
    tY = np.clip(y / D, 0, 1)
    amb = (.34 + .5 * tY ** 1.4) * LIGHT["amb"]
    t_s = (D - y) / SUN[1]; Q = P + t_s[..., None] * SUN; mq = np.hypot(Q[..., 0], Q[..., 2])
    ndots = np.clip((n * SUN).sum(-1), 0, 1)
    lit = smooth(R + .35, R - .45, mq) * (.35 + .65 * ndots)
    hot = np.exp(-((mq - (R - .1)) / .32) ** 2) * ndots
    warm = np.array(LIGHT["warm"])
    g = np.abs((n * v).sum(-1))
    shade = (amb[..., None] + LIGHT["key"] * lit[..., None] * warm + .45 * hot[..., None] * (warm * np.array([1, 1.08, 1.13]))) * (.3 + .7 * g[..., None] ** .7)
    c = base * shade
    k = (((1 - tY) ** 1.7) * LIGHT["cool_k"])[..., None]
    c = c * (1 - k) + np.array(LIGHT["cool"]) * k
    # damp soil, not planks: soft dark patches that wander in angle and break up along the height
    st = (np.sin(th * 9 + 1.3 * np.sin(y * 1.7)) * np.sin(y * 2.3 + th * 4 + 1) + .6 * np.sin(th * 17 + y * 3.1 + 2) * np.sin(y * 1.3 - th * 6)) / 1.3
    c *= (1 - .15 * smooth(.2, .7, st) * (1 - tY) ** .3)[..., None]
    h = SUN + v; h /= np.linalg.norm(h, axis=-1, keepdims=True)
    wet = smooth(.35, .8, np.sin(th * 7 + 1.1 * np.sin(y * 1.9)) * np.sin(y * 2.6 + th * 3 + .5))
    spec = np.clip((n * h).sum(-1), 0, 1) ** 26 * wet * (.4 + lit)
    c += (spec * .35)[..., None] * (warm * np.array([1, 1.19, 1.5]))
    col[wall] = c[wall]
    # ---- floor
    Pf_r = np.hypot(Pf[..., 0], Pf[..., 2])
    tq = D / SUN[1]; Qf = Pf + tq * SUN; mf = np.hypot(Qf[..., 0], Qf[..., 2])
    litf = smooth(R + .3, R - .5, mf)
    ao = smooth(R, R - 1.3, Pf_r)
    cf = np.array([.24, .18, .2]) * LIGHT["amb"] * (.55 + .45 * ao)[..., None] + litf[..., None] * np.array(LIGHT["floor_lit"])
    hf = SUN + v; hf /= np.linalg.norm(hf, axis=-1, keepdims=True)
    cf += ((np.clip(hf[..., 1], 0, 1) ** 80) * .5)[..., None] * np.array([1, .85, .6])
    px, pz, pa, pb = puddle
    pud = (((Pf[..., 0] - px) / pa) ** 2 + ((Pf[..., 2] - pz) / pb) ** 2 * (1 + .15 * np.sin(Pf[..., 0] * 5))) < 1
    rd = d * np.array([1, -1, 1]); tr = D / np.maximum(rd[..., 1], 1e-3); Qr = Pf + tr[..., None] * rd
    through = np.hypot(Qr[..., 0], Qr[..., 2]) < R - .2
    skyc = np.array(LIGHT["skyref"]) * (1 - np.clip(rd[..., 1] - .6, 0, .4))[..., None] + np.array([.0, -.1, .1]) * np.clip(rd[..., 1] - .6, 0, 1)[..., None]
    refl = np.where(through[..., None], skyc * .95, np.array(LIGHT["skyref"]) * np.array([.95, .85, .95]) * (.75 + .25 * np.sin(Pf[..., 0] * 3)[..., None]))
    cf = np.where(pud[..., None], refl * .85 + .1, cf)
    col[flo] = cf[flo]
    # ---- ground outside (frame 3): forest floor in low golden light
    if outside:
        Pg = o + T[..., None] * d
        rr = np.hypot(Pg[..., 0], Pg[..., 2])
        gcol = hexrgb(ground) * (.85 + .15 * np.sin(Pg[..., 0] * 1.3 + Pg[..., 2] * .7))[..., None]
        gcol = gcol + smooth(14, -6, Pg[..., 0] + Pg[..., 2])[..., None] * np.array([.18, .12, .02])
        gcol = gcol * (.75 + .25 * smooth(R + .2, R + 2.5, rr))[..., None]
        col[kind == 3] = gcol[kind == 3]
    return kind, T, np.clip(col, 0, 1), d

# ------------------------------------------------------------------ overlays (projected and depth-tested)
class Scene:
    def __init__(self, cam, T):
        self.cam, self.T = cam, T
    def vis(self, P, eps=.12):
        q = self.cam.cs(P)
        if q[2] < .05: return False
        x, y = self.cam.pr(q); ix, iy = int(round(x)), int(round(y))
        if not (0 <= ix < W and 0 <= iy < H): return True
        dist = np.linalg.norm(np.asarray(P) - self.cam.p)
        return dist <= self.T[iy, ix] + eps
    def runs(self, pts, eps=.12):
        out, cur = [], []
        for P in pts:
            if self.vis(P, eps): cur.append(self.cam.pr(self.cam.cs(P)))
            elif cur: out.append(cur); cur = []
        if cur: out.append(cur)
        return [r for r in out if len(r) > 1]

def ink_runs(c, runs, w, col=INKP):
    for r in runs: c.drawPath(poly(r, close=False), stroke(col, w))

def on_wall(c, sc, th, y, size, fn, r=R - .01):
    """draw a 2D storybook item ON the curved wall: placed, scaled by distance, foreshortened by the wall turning away"""
    P = wallp(th, y, r)
    if not sc.vis(P, .3): return
    cam = sc.cam; q = cam.cs(P); x0, y0 = cam.pr(q); s = cam.f / q[2]
    n = -np.array([math.sin(th), 0, math.cos(th)]); v = cam.p - P; v /= np.linalg.norm(v); fx = max(.3, abs(float(n @ v)))
    k = s * size / 100
    c.save(); c.translate(x0, y0); c.scale(k * fx, k); fn(c); c.restore()

def strata_ink(c, sc):
    for yb, _, _ in STRATA[:-1]:
        pts = [wallp(t, yb - float(wob(t, yb))) for t in np.linspace(-math.pi, math.pi, 500)]
        ink_runs(c, sc.runs(pts), 4)
    ink_runs(c, sc.runs([wallp(t, 0) for t in np.linspace(-math.pi, math.pi, 400)]), 4)

def hang_root(c, sc, th, L, seed, w=.09):
    rnd = random.Random(seed); ph = rnd.uniform(0, 6)
    pts = [wallp(th + .05 * math.sin(ph + t * 4) * t, D - .45 - L * t, R - .06) for t in np.linspace(0, 1, 26)]
    for run in sc.runs(pts, .4):
        s = sc.cam.scale(pts[0]); root(c, run, max(5, w * s))

LIP_IN = .18          # how far the turf edge overhangs the wall
def lip_ring(c, cam, excl=None, seed=3, grass=True, th0=-math.pi, th1=math.pi):
    """the soil lip around the opening seen from below: dark underside, soil front face, moss, grass"""
    N = 180; ths = np.linspace(th0, th1, N + 1)
    # a thin overhanging turf edge (not a shelf): a shallow underside, a narrow soil face, roots and grass hanging from it
    U0 = [wallp(t, D - .2 - .04 * math.sin(t * 5), R) for t in ths]
    U1 = [wallp(t, D - .09, R - LIP_IN - .04 * math.sin(t * 7)) for t in ths]
    F1 = [wallp(t, D + .05, R - LIP_IN - .04 * math.sin(t * 7)) for t in ths]
    quads = []
    for j in range(N):
        mid = wallp((ths[j] + ths[j + 1]) / 2, D, R)
        dist = np.linalg.norm(mid - cam.p)
        quads.append((dist, [U0[j], U0[j + 1], U1[j + 1], U1[j]], "#24181c"))
        quads.append((dist - .01, [U1[j], U1[j + 1], F1[j + 1], F1[j]], "#4e3426"))
    c.save()
    if excl is not None: c.clipPath(excl, skia.ClipOp.kDifference, True)
    for dist, q, colr in sorted(quads, key=lambda t: -t[0]):
        p = cam.poly(q)
        if p: c.drawPath(p, fill(colr)); c.drawPath(p, stroke(colr, 1.6))
    for ring, w in ((U0, 4), (U1, 4.5), (F1, 5)):
        pts = [cam.P(p) for p in ring]
        run = []
        for p in pts:
            if p is None:
                if len(run) > 1: c.drawPath(poly(run, close=False), stroke(INKP, w))
                run = []
            else: run.append(p)
        if len(run) > 1: c.drawPath(poly(run, close=False), stroke(INKP, w))
    # rootlets and drooping grass hanging from the edge
    rnd = random.Random(seed + 5)
    for t in np.arange(th0, th1, .045):
        t2 = t + rnd.uniform(-.02, .02)
        if rnd.random() < .55:
            L = rnd.uniform(.15, .75); P0 = wallp(t2, D - .12, R - LIP_IN * .6)
            pts = [cam.P(P0 + np.array([0, -L * u, 0]) + np.array([math.sin(t2), 0, math.cos(t2)]) * (.06 * math.sin(u * 5 + t2 * 9)) * u)
                   for u in np.linspace(0, 1, 8)]
            if all(p is not None for p in pts):
                sc_ = cam.scale(P0)
                if sc_ < 700: root(c, pts, max(2.5, .03 * sc_))
        if rnd.random() < .5:
            P0 = wallp(t2, D + .02, R - LIP_IN); a = cam.P(P0)
            b = cam.P(P0 + np.array([0, -rnd.uniform(.2, .45), 0]) - np.array([math.sin(t2), 0, math.cos(t2)]) * .18)
            if a and b:
                sc_ = cam.scale(P0)
                if sc_ < 700:
                    w = max(3, .05 * sc_); bl = skia.Path(); bl.moveTo(a[0] - w / 2, a[1])
                    bl.quadTo((a[0] + b[0]) / 2 - w * .3 + (b[0] - a[0]) * .3, (a[1] + b[1]) / 2 - w, b[0], b[1])
                    bl.quadTo((a[0] + b[0]) / 2 + w * .3 + (b[0] - a[0]) * .3, (a[1] + b[1]) / 2 - w * .4, a[0] + w / 2, a[1]); bl.close()
                    c.drawPath(bl, fill(rnd.choice(["#6cb03a", "#5a9c30", "#8cc44a"]))); c.drawPath(bl, stroke(INKP, max(1.6, w * .22)))
    moss_band(c, cam, th0, th1, D + .07, R - LIP_IN - .02, seed, grass=grass, lean=-.3)
    c.restore()

MOSS = ("#3e7a2c", "#5c9e36", "#86c24a", "#c4e884")   # shadow, body, light, glint
def moss_band(c, cam, th0, th1, y, r, seed, grass=True, lean=-.3, maxs=900, k=1.0):
    """the rim moss as an irregular clumpy band: overlapping flattened cushions along the rim (one ink outline round the union,
    one shadow shape under each cushion, a lit top), gaps here and there, and grass tufts whose roots hide in the moss"""
    rnd = random.Random(seed); cl = []; t = th0
    while t < th1:
        step = rnd.uniform(.035, .085); t += step
        if rnd.random() < .1: t += rnd.uniform(.04, .12); continue          # a bare gap of soil
        P = wallp(t, y + rnd.uniform(-.04, .05), r + rnd.uniform(-.05, .04)); q = cam.cs(P)
        if q[2] < .35: continue
        x0, y0 = cam.pr(q); s = cam.f / q[2]
        if s > maxs: continue
        p2 = cam.P(wallp(t + .02, y, r))
        ang = math.degrees(math.atan2(p2[1] - y0, p2[0] - x0)) if p2 else 0
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        for j in range(rnd.randint(1, 3)):
            rx = s * rnd.uniform(.09, .2) * k; ry = rx * rnd.uniform(.42, .68)
            ox = rnd.uniform(-.6, .6) * rx; oy = rnd.uniform(-.5, .15) * ry
            cl.append((x0 + ox, y0 + oy, rx, ry, ang, s))
    tufts = []
    if grass:
        t = th0
        while t < th1:
            t += rnd.uniform(.05, .16)
            P = wallp(t, y + .02, r); q = cam.cs(P)
            if q[2] < .35: continue
            x0, y0 = cam.pr(q); s = cam.f / q[2]
            if s > maxs * .5: continue
            up = cam.P(P + np.array([0, .5, 0]) + np.array([math.sin(t), 0, math.cos(t)]) * lean)
            if up is None: continue
            tufts.append((x0, y0, up[0] - x0, up[1] - y0, s, rnd.randint(3, 6), rnd.random()))
    def blade(x0, y0, dx, dy, w, col, lw):
        bl = skia.Path(); bl.moveTo(x0 - w / 2, y0); bl.quadTo(x0 + dx * .45 - w * .3, y0 + dy * .6, x0 + dx, y0 + dy)
        bl.quadTo(x0 + dx * .45 + w * .3, y0 + dy * .6, x0 + w / 2, y0); bl.close()
        c.drawPath(bl, fill(col)); c.drawPath(bl, stroke(INKP, lw))
    gr = random.Random(seed + 1)
    for x0, y0, ux, uy, s, n, u in tufts:                 # tufts behind the cushions: their roots sink into the moss
        for kk in range(n):
            a = (kk / max(1, n - 1) - .5) * 1.1 + gr.uniform(-.12, .12); L = gr.uniform(.45, 1.0) * (1.25 if u > .7 else .8)
            ca, sa = math.cos(a), math.sin(a)
            blade(x0 + (kk - n / 2) * s * .025, y0, (ux * ca - uy * sa) * L, (ux * sa + uy * ca) * L, max(3, .06 * s),
                  gr.choice(["#6cb03a", "#5a9c30", "#8cc44a", "#4a8628"]), max(1.6, .012 * s))
    pth = lambda e, g=0, dy=0, kk=1.0: ell_path(e[0], e[1] + dy, e[2] * kk + g, e[3] * kk + g, e[4])
    for e in cl: c.drawPath(pth(e, max(2, e[5] * .012)), fill(INKP))                        # the ink round the union
    for e in cl: c.drawPath(pth(e), fill(MOSS[0]))                                          # shadow under every cushion
    for e in cl: c.drawPath(pth(e, 0, -e[3] * .22, .84), fill(MOSS[1]))                     # the cushion body, lifted
    for e in cl: c.drawPath(pth(e, 0, -e[3] * .42, .5), fill(MOSS[2]))                      # its lit top
    for e in cl[::3]:
        c.drawOval(skia.Rect.MakeXYWH(e[0] - e[2] * .3, e[1] - e[3] * .75, e[2] * .22, e[3] * .16), fill(MOSS[3]))

def bridge3d(c, cam, a, b, lift, w, seed=7):
    rnd = random.Random(seed); P = []
    for t in np.linspace(0, 1, 50):
        p = np.array(a) * (1 - t) + np.array(b) * t + np.array([0, lift * 4 * t * (1 - t), 0]); P.append(p)
    S = [cam.P(p) for p in P]
    if any(s is None for s in S): return
    top, bot = [], []
    for i in range(len(S)):
        a2, b2 = S[max(0, i - 1)], S[min(len(S) - 1, i + 1)]; dd = math.atan2(b2[1] - a2[1], b2[0] - a2[0]); nrm = (-math.sin(dd), math.cos(dd))
        ww = cam.scale(P[i]) * w * (1.2 - .35 * math.sin(i / 49 * math.pi))
        top.append((S[i][0] - nrm[0] * ww / 2, S[i][1] - nrm[1] * ww / 2)); bot.append((S[i][0] + nrm[0] * ww / 2, S[i][1] + nrm[1] * ww / 2))
    band = poly(top + bot[::-1]); c.drawPath(band, fill("#7a5236"))
    c.drawPath(poly([(a2[0] * .45 + b2[0] * .55, a2[1] * .45 + b2[1] * .55) for a2, b2 in zip(top, bot)] + bot[::-1]), fill("#4e3226"))
    c.drawPath(poly(top + [(a2[0] * .8 + b2[0] * .2, a2[1] * .8 + b2[1] * .2) for a2, b2 in zip(top, bot)][::-1]), fill("#b08050"))
    for i in range(12):
        t0 = rnd.uniform(.05, .85); kk = rnd.uniform(.3, .75)
        q = [(top[int(t * 49)][0] * (1 - kk) + bot[int(t * 49)][0] * kk, top[int(t * 49)][1] * (1 - kk) + bot[int(t * 49)][1] * kk) for t in np.linspace(t0, t0 + .08, 5)]
        c.drawPath(poly(q, close=False), stroke(INKP, 3))
    c.drawPath(band, stroke(INKP, 6))
    for t in (.3, .6, .78):
        x, y = bot[int(t * 49)]; root(c, V5.root_path(x, y - 4, rnd.uniform(50, 120), int(x), sway=14), 6)

def floor_items(c, sc, puddle, leaves, pebbles):
    cam = sc.cam; px, pz, pa, pb = puddle
    pts = [np.array([px + pa * math.cos(t), .01, pz + pb * math.sin(t) / math.sqrt(1 + .15 * math.sin((px + pa * math.cos(t)) * 5))]) for t in np.linspace(0, 2 * math.pi, 120)]
    ink_runs(c, sc.runs(pts, .3), 4)
    for k in range(2):
        rr = [np.array([px + (pa + .25 + k * .25) * math.cos(t), .01, pz + (pb + .2 + k * .2) * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 100)]
        ink_runs(c, sc.runs(rr, .3), 2.5, skia.Color(20, 12, 20, 150))
    for x, z, a, colr in leaves:
        dd = np.array([math.cos(a), 0, math.sin(a)]); nn = np.array([-math.sin(a), 0, math.cos(a)]); P0 = np.array([x, .02, z]); L = .32
        lp = cam.poly([P0 - dd * L, P0 - dd * L * .2 + nn * L * .4, P0 + dd * L, P0 - dd * L * .2 - nn * L * .4])
        if lp: c.drawPath(lp, fill(colr)); c.drawPath(lp, stroke(INKP, max(2, cam.scale(P0) * .02)))
    for x, z, r in pebbles:
        P = np.array([x, r * .5, z]); q = cam.cs(P)
        if q[2] < .2: continue
        x0, y0 = cam.pr(q); s = cam.f / q[2]; stone(c, x0, y0, r * s, int(x * 100))

def glints(c, sc, seed, n=60):
    """a few wet glints on the floor and the lit lower wall"""
    rnd = random.Random(seed); cam = sc.cam
    for i in range(n):
        if rnd.random() < .6:
            r_ = math.sqrt(rnd.random()) * (R - .2); a = rnd.uniform(0, 2 * math.pi); P = np.array([r_ * math.sin(a), .01, r_ * math.cos(a)])
        else:
            P = wallp(rnd.uniform(-1.2, 1.2), rnd.uniform(.2, 4.5), R - .01)
        if not sc.vis(P, .2): continue
        p = cam.P(P); w = cam.scale(P) * rnd.uniform(.02, .05)
        c.drawOval(skia.Rect.MakeXYWH(p[0] - w, p[1] - w * .35, 2 * w, w * .7), fill("#ffe6b0", 200))

def put_frog_on_floor(c, cam, x, z, kind, face, yaw, pitch, k=1.0, cool=55):
    P = np.array([x, 0, z]); q = cam.cs(P); x0, y0 = cam.pr(q); s = cam.f / q[2] * k
    sh = cam.poly([np.array([x + .75 * math.cos(t), .005, z + .5 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 40)])
    if sh: c.drawPath(sh, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 16, 140)))
    img, info = sprite(lambda kk: G.draw_frog(kk, x0, y0, s, kind, "sit", yaw=yaw, pitch=pitch, face=face))
    put_lit(c, img, cool=cool)
    return s, info

def base_surface(cam, outside=False, skyargs=None, **kw):
    kind, T, col, d = raycast(cam, outside=outside, **kw)
    S = skia.Surface(W, H); c = S.getCanvas()
    if skyargs is not None: sky(c, **skyargs)
    sk = S.makeImageSnapshot().toarray()[..., :3].astype(np.float32) / 255     # BGRA -> take BGR
    rgb = col[..., ::-1]                                                          # to BGR order for the skia N32 buffer
    out = np.where((kind != 0)[..., None], rgb, sk)
    img = np.dstack([(out * 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
    S2 = skia.Surface(W, H); c2 = S2.getCanvas()
    c2.drawImage(skia.Image.fromarray(np.ascontiguousarray(img), colorType=skia.kBGRA_8888_ColorType), 0, 0)
    return S2, c2, Scene(cam, T), kind

# ------------------------------------------------------------------ frame 1: at the bottom, both frogs full body on the mud
def frame1():
    cam = elev_cam((0, 1.25, -2.45), 17, 700, cy=H * .5)
    PUD = (.2, 1.25, 1.0, .45)
    S, c, sc, kind = base_surface(cam, skyargs=dict(sun=(700, 150), bottom=900, clouds=((250, 140, 300, 1), (880, 90, 230, 2))), puddle=PUD)
    strata_ink(c, sc)
    # storybook details on the curved wall
    for th, y, r, sd in ((-.95, 5.6, .42, 1), (.62, 3.3, .5, 2), (1.05, 6.6, .38, 3), (-.35, 2.1, .3, 4), (.2, 7.3, .32, 5)):
        on_wall(c, sc, th, y, r * 2, lambda k, sd=sd: stone(k, 0, 0, 50, sd))
    on_wall(c, sc, .32, 5.0, .45, lambda k: snail(k, 0, 0, 50))
    on_wall(c, sc, -.55, 4.1, .4, lambda k: acorn(k, 0, 0, 50, -20))
    on_wall(c, sc, -.12, 2.7, 1.1, lambda k: claw_marks(k, 0, 0, 100, -8))
    on_wall(c, sc, .78, 2.2, .9, lambda k: claw_marks(k, 0, 0, 100, 12))
    on_wall(c, sc, -1.08, .05, .75, lambda k: mushrooms(k, 0, 0, 60, 5))
    trick = [wallp(.98 + .02 * math.sin(t * 9), 2.6 - t * 2.6, R - .02) for t in np.linspace(0, 1, 30)]
    for run in sc.runs(trick, .3):
        c.drawPath(poly(run, close=False), stroke(INKP, 11)); c.drawPath(poly(run, close=False), stroke("#7eb0d8", 6)); c.drawPath(poly(run, close=False), stroke(skia.Color(235, 248, 255, 230), 2))
    for th, L, sd in ((-.85, 2.2, 1), (-.25, 3.0, 2), (.45, 1.6, 3), (1.1, 2.6, 4)):
        hang_root(c, sc, th, L, sd)
    floor_items(c, sc, PUD, leaves=((-1.6, 1.6, .4, "#d8842c"), (1.7, .9, -.7, "#c0602a"), (-.4, 2.3, 1.2, "#d6a83a"), (1.2, 2.2, .2, "#9a5a2a")),
                pebbles=((-2.0, 1.2, .14), (1.9, 1.7, .12), (.9, 2.5, .1)))
    lip_ring(c, cam)
    bridge3d(c, cam, (-R - .3, D + .05, 1.6), (R + .3, D + .05, 2.2), 1.3, .42)
    falling_leaf(c, 380, 700, 30, 26); falling_leaf(c, 760, 930, -40, 22, "#d6a83a")
    glints(c, sc, 3)
    put_frog_on_floor(c, cam, -1.05, .7, "frog1", G.face_of("tired", look=(.45, .3)), 24, 10, k=.72)
    put_frog_on_floor(c, cam, .95, .2, "frog2", G.face_of("determined", look=(-.15, .7)), -20, 10, k=.74)
    return S

# ------------------------------------------------------------------ frame 2: up the wall from frog 2's head to the crowd on the rim
def frame2():
    cam = elev_cam((0, 1.0, -2.6), 42, 1100, cy=H * .5)
    S, c, sc, kind = base_surface(cam, skyargs=dict(sun=(640, 160), bottom=H, clouds=((260, 120, 300, 11), (860, 210, 240, 12))))
    strata_ink(c, sc)
    for th, y, r, sd in ((-.7, 5.8, .45, 21), (.55, 4.2, .5, 22), (.05, 6.9, .35, 23)):
        on_wall(c, sc, th, y, r * 2, lambda k, sd=sd: stone(k, 0, 0, 50, sd))
    on_wall(c, sc, -.3, 4.6, .42, lambda k: acorn(k, 0, 0, 50, 15))
    on_wall(c, sc, .25, 3.0, 1.1, lambda k: claw_marks(k, 0, 0, 100, -6))
    on_wall(c, sc, -.6, 2.6, 1.0, lambda k: claw_marks(k, 0, 0, 100, 10))
    for th, L, sd in ((-1.0, 2.4, 31), (.9, 2.0, 32), (.35, 1.4, 33)):
        hang_root(c, sc, th, L, sd)
    bridge3d(c, cam, (-R - .3, D + .05, .6), (R + .3, D + .05, 1.3), 1.1, .38)
    # the crowd along the far rim: evenly spread in screen along the projected rim, feet behind the lip, faces leaning over
    rim_pts = [cam.P(wallp(t, D + .06, R - .3)) for t in np.linspace(-1.5, 1.5, 300)]
    rim_pts = [p for p in rim_pts if p is not None]
    rx = np.array([p[0] for p in rim_pts]); ry = np.array([p[1] for p in rim_pts]); o_ = np.argsort(rx); rx, ry = rx[o_], ry[o_]
    rimy = lambda x: float(np.interp(x, rx, ry))
    row = [("c5", 205, "pity", 130), ("c3", 370, "cheer", 135), ("c1", 540, "shout", 150), ("c4", 710, "jeer", 132), ("c6", 875, "smug", 128)]
    heads = skia.Path(); sprites = []
    for k, x0, fc, s in row:
        y0 = rimy(x0); sl = (rimy(x0 + 20) - rimy(x0 - 20)) / 40; roll = -math.degrees(math.atan(sl)) * .45
        f = G.face_of(fc, look=(0, -.9))
        if fc in ("pity", "smug"): f.update(mouth="open", open=.5)
        img, info = sprite(lambda kk: G.draw_frog(kk, x0, y0 + s * .12, s, k, "lean", yaw=0, pitch=-20, roll=roll, face=f, sac=1.25 if k == "c1" else 0))
        sprites.append((img, info, k, x0, y0, s))
        hx, hy = info["head"]; hr = info["head_r"]
        heads.addOval(skia.Rect.MakeXYWH(hx - hr * 1.02, hy - hr * 1.3, hr * 2.04, hr * 2.0))
        for (ex, ey), er in info["eyes"]: heads.addCircle(ex, ey, er * 1.3)
        if k == "c1": heads.addCircle(hx, hy + hr * .95, hr * .62)
    for img, info, k, x0, y0, s in sorted(sprites, key=lambda t: t[2] == "c1"): c.drawImage(img, 0, 0)
    lip_ring(c, cam, excl=heads, grass=False, th0=-1.6, th1=1.6)
    for img, info, k, x0, y0, s in sprites:
        hx, hy = info["head"]; hr = info["head_r"]
        for sd in (-1, 1):
            gx = hx + sd * hr * .95; grip(c, gx, rimy(gx) - s * .02, s, k, sd)
    falling_leaf(c, 300, 1150, 40, 24); falling_leaf(c, 800, 1350, -35, 22, "#d6a83a")
    img, info = sprite(lambda k: G.draw_frog(k, 560, 2260, 620, "frog2", "sit", yaw=-22, pitch=-16, face=G.face_of("look_up", look=(-.1, 1.0))))
    put_lit(c, img, cool=50)
    return S

# ------------------------------------------------------------------ frame 3: top-down into the round shaft
def frame3():
    cam = Cam((0, D + 7.5, -3.3), (0, 0, .9), 1180, cy=H * .44)
    PUD = (.4, .7, .7, .45)
    S, c, sc, kind = base_surface(cam, outside=True, puddle=PUD)
    strata_ink(c, sc)
    for th, y, r, sd in ((-.6, 6.5, .45, 41), (.7, 4.2, .4, 42)):
        on_wall(c, sc, th, y, r * 2, lambda k, sd=sd: stone(k, 0, 0, 50, sd))
    on_wall(c, sc, .1, 3.2, 1.0, lambda k: claw_marks(k, 0, 0, 100, -6))
    for th, L, sd in ((-.5, 2.2, 51), (.3, 2.8, 52), (.9, 1.8, 53)):
        pts = [wallp(th + .04 * math.sin(t * 4), D - .1 - L * t, R - .06) for t in np.linspace(0, 1, 24)]
        for run in sc.runs(pts, .4): root(c, run, 8)
    floor_items(c, sc, PUD, leaves=((-1.4, .4, .5, "#d8842c"), (1.2, -.6, -.6, "#c0602a"), (-.6, 1.6, 1.1, "#d6a83a")), pebbles=((-1.8, 1.0, .14), (1.6, 1.2, .12)))
    for k, x, z, fc, yw in (("frog1", -.75, -.2, "hopeless", 20), ("frog2", .75, -.4, "look_up", -15)):
        put_frog_on_floor(c, cam, x, z, k, G.face_of(fc, look=(0, .9)), yw, 55, k=1.0, cool=75)
    # rim: ink ellipse, moss beads, grass, ferns; leaf litter on the forest floor
    rnd = random.Random(61)
    for i in range(70):
        x, z = rnd.uniform(-9, 9), rnd.uniform(-6, 12)
        if x * x + z * z < (R + .5) ** 2: continue
        P = np.array([x, D, z]); p = cam.P(P)
        if p is None or not (-40 < p[0] < W + 40 and -40 < p[1] < H + 40): continue
        falling_leaf(c, p[0], p[1], rnd.uniform(0, 360), cam.scale(P) * .28, rnd.choice(["#c8782c", "#a85a2a", "#c89a3a", "#7a8a30"]), streak=False)
    ring = [cam.P(wallp(t, D, R)) for t in np.linspace(-math.pi, math.pi, 300)]
    c.drawPath(poly(ring, close=False), stroke(INKP, 6))
    moss_band(c, cam, -math.pi, math.pi, D + .05, R + .16, 61, grass=True, lean=.35)
    for t, ang in ((-2.3, -100), (2.0, -60), (-1.0, -150), (2.8, 20)):
        p = cam.P(wallp(t, D, R + .35)); fern(c, p[0], p[1], ang, 200, int(t * 10))
    m = cam.P(wallp(2.4, D, R + .6)); mushrooms(c, m[0], m[1], 44, 56)
    bridge3d(c, cam, (-R - .5, D + .05, 1.4), (R + .5, D + .05, .4), .9, .42)
    p3 = cam.P(wallp(.35, D, R + .2)); s3 = cam.scale(wallp(.35, D, R)) * 1.25
    G.draw_frog(c, p3[0], p3[1], s3, "c3", "lean", yaw=-15, pitch=50, face=G.face_of("jeer", look=(0, -.9)))
    G.draw_frog(c, 1010, 1930, 380, "c4", "lean", yaw=-62, pitch=40, face=G.face_of("jeer", look=(-.6, -.6)))
    G.draw_frog(c, 150, 1990, 470, "c1", "lean", yaw=58, pitch=40, face=G.face_of("shout", look=(.6, -.6)), sac=1.1)
    return S

def run():
    ims = []
    for i, fn in enumerate((frame1, frame2, frame3)):
        img = fn().makeImageSnapshot().toarray()[..., :3].copy()
        cv2.imwrite(os.path.join(SCR, "v6_f%d.png" % (i + 1)), img); ims.append(img)
    ref = cv2.imread(REF); ref = cv2.resize(ref, (int(ref.shape[1] * H / ref.shape[0]), H), interpolation=cv2.INTER_AREA)
    gap = np.full((H, 24, 3), (182, 200, 218), np.uint8)
    sheet = np.concatenate([ims[0], gap, ims[1], gap, ims[2], gap, ref], 1)
    cv2.putText(sheet, "REF: crab frame3_pull", (sheet.shape[1] - ref.shape[1] + 30, 60), cv2.FONT_HERSHEY_DUPLEX, 1.4, (255, 255, 255), 3, cv2.LINE_AA)
    cv2.imwrite(OUT, sheet)
    cv2.imwrite(os.path.join(SCR, "v6_small.jpg"), cv2.resize(sheet, (sheet.shape[1] // 2, H // 2), interpolation=cv2.INTER_AREA))
    print(OUT, sheet.shape)

if __name__ == "__main__":
    which = sys.argv[1:]
    if which:
        for w in which:
            img = {"1": frame1, "2": frame2, "3": frame3}[w]().makeImageSnapshot().toarray()[..., :3].copy()
            cv2.imwrite(os.path.join(SCR, "v6_f%s.png" % w), img)
    else:
        run()
