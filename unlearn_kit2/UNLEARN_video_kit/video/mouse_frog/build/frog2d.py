"""frog2d.py - v4 frogs as DRAWN 2D characters in the crab-sheet finish (skia only, no 3D render).

A frog is a rig of 3D joint points and ellipsoid segments (body, head, eye bumps, thigh / shin / foot, upper arm / forearm), turned by
yaw/pitch and projected orthographically. Each segment is then DRAWN: flat colour, one hard cel crescent shadow (the shape minus itself
moved toward the light), a sharp white gloss, its own ink line (so every segment and overlap has inner ink), with surface marks clipped
inside (spots, speckles, warts, dorsolateral ridges, the belly/side split). Face parts are drawn shapes on the head: eyes with an acting
upper lid whose thick edge is the brow, a lower lid for a squint, a near ear-to-ear mouth line (open for a shout), nostril dots, a round
eardrum behind each eye (frog 2's mask stripe over it), a throat sac. Toes end in round pads; back feet are webbed, front feet are not.

draw_frog(c, x, y, s, kind, pose="sit", yaw=0, pitch=0, face=None, sac=0) -> info (screen points of head, eyes, mouth)
  (x, y): screen point of the ground under the body; s: px per unit (the head is about 1.1 units wide).
  yaw > 0 turns the snout to screen right; pitch > 0 = seen from above."""
import math, random
import numpy as np, skia

INK = (42, 29, 31)
LIGHT = np.array([-.55, -.83])          # screen direction TO the light (up-left)

def C(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def mix(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    return "#" + "".join("%02x" % int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))
def fill(col, a=255): return skia.Paint(AntiAlias=True, Color=C(col, a) if isinstance(col, str) else col)
def stroke(col, w, cap=skia.Paint.kRound_Cap):
    return skia.Paint(AntiAlias=True, Color=C(col) if isinstance(col, str) else col, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)
INKP = skia.Color(*INK)

# ---------------------------------------------------------------- species: colours and build (distinct shapes, not recolours)
SP = {
    "frog2": dict(skin="#5cc23e", shade="#2e7a46", belly="#f4e8c4", belly_sh="#c8b48c", toe="#ff8f2e", toe_sh="#c0542a", iris="#f6b82c",
                  iris_dk="#b06a10", spot="#3a8a2a", mask="#5a3018", tymp="#4a2a14", lid=.18, head=(.56, .3, .5), body=(.46, .46, .66),
                  eye=.2, leg=1.08, arm=1.0, spots=9, speck=26, ridge=True, gloss=1.0, pupil="h", web="#ffb060"),
    "frog1": dict(skin="#9aa272", shade="#5a5c6a", belly="#c4ccd2", belly_sh="#8e94a4", toe="#b0ae9c", toe_sh="#76747a", iris="#e8d08a",
                  iris_dk="#a88a4c", spot="#727858", tymp="#6e6e5a", lid=.38, head=(.58, .32, .5), body=(.54, .52, .68), eye=.185,
                  leg=1.0, arm=.98, spots=7, speck=30, ridge=True, gloss=.6, pupil="h", web="#c8c6b4"),
    "c1": dict(skin="#8e8c2c", shade="#4e4a2a", belly="#f0e2b0", belly_sh="#b8a67c", toe="#9a9850", toe_sh="#5a5432", iris="#d8a43c",
               iris_dk="#7a5418", spot="#626030", tymp="#6a6222", lid=.42, head=(.72, .36, .58), body=(.6, .56, .72), eye=.17,
               leg=1.05, arm=1.1, spots=6, speck=40, ridge=False, gloss=.8, pupil="h", tymp_k=1.75, sac="#f2e08a", web="#b8b470"),
    "c4": dict(skin="#2f7ae8", shade="#1c3c9a", belly="#5aa0f0", belly_sh="#2e5cc0", toe="#3a86f0", toe_sh="#1c3c9a", iris="#16141e",
               iris_dk="#000000", spot="#121626", tymp="#1e48b0", lid=.0, head=(.5, .3, .45), body=(.4, .42, .55), eye=.2,
               leg=1.12, arm=1.1, spots=14, spot_r=(.06, .11), speck=0, ridge=False, gloss=1.3, pupil=None, pad=1.7, web=None),
    "c3": dict(skin="#cce8a4", shade="#8cb27a", belly="#eef4e4", belly_sh="#b8c8b4", toe="#d8eeb8", toe_sh="#94b47e", iris="#f2eee0",
               iris_dk="#9a9a8a", spot="#f0e070", tymp="#b4d090", lid=.12, head=(.5, .28, .46), body=(.42, .42, .58), eye=.22, eye_fwd=.5,
               leg=1.15, arm=1.08, spots=10, spot_r=(.02, .035), speck=0, ridge=False, gloss=1.1, pupil="h", pad=1.4, web="#e6f4d0", glass=True),
    "c6": dict(skin="#ec7c34", shade="#a8442a", belly="#f8d49c", belly_sh="#d0985c", toe="#f09a58", toe_sh="#b05a2c", iris="#f2d040",
               iris_dk="#a07018", spot="#c45a24", tymp="#c8642a", lid=.25, head=(.6, .28, .5), body=(.72, .68, .7), eye=.15, btilt=-6, thigh=.75,
               leg=.72, arm=.78, spots=0, speck=34, ridge=False, gloss=1.2, pupil="h", web="#f6b07c", ball=True),
    "c2": dict(skin="#46cc34", shade="#1c7a36", belly="#f6f0c8", belly_sh="#c4bc8c", toe="#ffb43a", toe_sh="#c4762a", iris="#ec2a26",
               iris_dk="#8a1018", spot="#2a9a2a", tymp="#2e9a3a", lid=.05, head=(.5, .28, .44), body=(.38, .4, .52), eye=.24, eye_fwd=.3,
               leg=1.12, arm=1.02, spots=0, speck=12, ridge=False, gloss=1.25, pupil="v", pad=1.9, web=None),
    "c5": dict(skin="#a8745c", shade="#5e3e3a", belly="#e4cca8", belly_sh="#b0927a", toe="#b0846a", toe_sh="#6a4a3c", iris="#cc8a34",
               iris_dk="#6a4418", spot="#7e5240", tymp="#7e5244", lid=.5, head=(.66, .25, .54), body=(.7, .4, .76), eye=.165, btilt=-2, wart_r=(.035, .065),
               leg=.85, arm=.95, spots=0, speck=0, warts=110, ridge=False, gloss=.35, pupil="h", parotoid=True, web=None, brow_ridge=True),
}

# ---------------------------------------------------------------- the projection
def rot_x(a): a = math.radians(a); return np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
def rot_y(a): a = math.radians(a); return np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
def rot_z(a): a = math.radians(a); return np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])

class View:
    def __init__(self, x, y, s, yaw, pitch, roll=0.0):
        self.ox, self.oy, self.s = x, y, s
        self.R = rot_z(-roll) @ rot_x(pitch) @ rot_y(yaw)
    def p(self, P):
        q = self.R @ np.asarray(P, float); return (self.ox + self.s * q[0], self.oy - self.s * q[1])
    def z(self, P): return float((self.R @ np.asarray(P, float))[2])
    def facing(self, n): return float((self.R @ np.asarray(n, float))[2])
    def ell(self, c, A):
        """the screen ellipse of the ellipsoid c + A u: (cx, cy, a, b, deg)"""
        M = self.R @ A; P = M[:2] * np.array([[1], [-1]])
        w, v = np.linalg.eigh(P @ P.T)
        a, b = math.sqrt(max(w[1], 1e-9)) * self.s, math.sqrt(max(w[0], 1e-9)) * self.s
        ang = math.degrees(math.atan2(v[1, 1], v[0, 1]))
        x, y = self.p(c)
        return x, y, a, b, ang

def ell_path(x, y, a, b, ang):
    p = skia.Path().addOval(skia.Rect.MakeLTRB(-a, -b, a, b))
    m = skia.Matrix(); m.setRotate(ang); m.postTranslate(x, y); p.transform(m); return p

def frame_of(d):
    d = np.asarray(d, float); d = d / np.linalg.norm(d)
    t = np.array([0, 1.0, 0]) if abs(d[1]) < .9 else np.array([1.0, 0, 0])
    e1 = np.cross(t, d); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
    return e1, e2, d

def seg(p, q, r, r2=None):
    """an ellipsoid along p->q (a limb segment)"""
    p, q = np.asarray(p, float), np.asarray(q, float); e1, e2, d = frame_of(q - p); L = np.linalg.norm(q - p)
    A = np.stack([e1 * r, e2 * (r2 or r), d * (L / 2 + r * .35)], 1)
    return (p + q) / 2, A

def ellipsoid(c, r, rx=0.0, ry=0.0):
    return np.asarray(c, float), (rot_y(ry) @ rot_x(rx)) @ np.diag(r)

# ---------------------------------------------------------------- the cel part
RIM = dict(on=False, dir=np.array([.85, -.53]), col="#fff2c8", a=250)    # the back light's rim: set per shot by cast_story.light_from
FORM = dict(on=True)

def cel(c, path, col, sh, lw, gloss=1.0, deco=None, ink=True, k=.32, r=None, dot=True):
    c.drawPath(path, fill(col))
    b = path.getBounds(); rr = r or .5 * min(b.width(), b.height())
    c.save(); c.clipPath(path, doAntiAlias=True)
    if FORM["on"] and isinstance(sh, str):          # volume: lit side a touch warmer, far side sinks toward the shade colour
        cx, cy = b.centerX(), b.centerY(); R = max(b.width(), b.height()) * .6
        g = skia.GradientShader.MakeLinear([(cx + LIGHT[0] * R, cy + LIGHT[1] * R), (cx - LIGHT[0] * R, cy - LIGHT[1] * R)],
                                           [C("#fff4dc", 60), C("#fff4dc", 0), C(sh, 0), C(sh, 120)], [0, .38, .6, 1])
        c.drawRect(b.makeOutset(4, 4), skia.Paint(AntiAlias=True, Shader=g))
    moved = skia.Path(path); moved.offset(LIGHT[0] * rr * k * 2, LIGHT[1] * rr * k * 2)
    shade = skia.Op(path, moved, skia.PathOp.kDifference_PathOp)
    if shade: c.drawPath(shade, fill(sh))
    if deco: deco(c)
    if RIM["on"]:                                    # the rim: a bright crescent on the edge that faces the back light
        w = min(rr * .22, max(4.0, lw * 2.3)); d = RIM["dir"]
        mv = skia.Path(path); mv.offset(-d[0] * w, -d[1] * w)
        rim = skia.Op(path, mv, skia.PathOp.kDifference_PathOp)
        if rim:
            c.drawPath(rim, skia.Paint(AntiAlias=True, Color=C(RIM["col"], RIM["a"]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(.8, w * .12))))
    if gloss > 0:
        cx, cy = b.centerX() + LIGHT[0] * b.width() * .24, b.centerY() + LIGHT[1] * b.height() * .26
        gw, gh = rr * .32 * gloss, rr * .11 * gloss
        c.drawPath(ell_path(cx, cy, gw, gh, -32), fill("#ffffff", 225))
        if dot: c.drawCircle(cx + gw * 1.1, cy + gh * 1.8, max(1.5, gh * .5), fill("#ffffff", 210))
    c.restore()
    if ink: c.drawPath(path, stroke(INKP, lw))

# ---------------------------------------------------------------- poses: joints in units (x the frog's side, y up, z forward)
def pose_pts(pose, P):
    hx, hy, hz = P["head"]; bx, by, bz = P["body"]; L = P["leg"]; Ar = P["arm"]
    if pose == "jump":
        # an arc: nose up, body tilted, back legs trailing in a Z that is still unfolding, arms reaching forward
        J = dict(body=((0, .7, -.05), (bx * .92, by * .9, bz * 1.12), -20), head=((0, 1.0, bz * .95), (hx, hy, hz), -12))
        for s in (-1, 1):
            J["sh%d" % s] = (s * .26, .66, bz * .55); J["el%d" % s] = (s * .36, .52, bz * .55 + .34 * Ar); J["wr%d" % s] = (s * .36, .4, bz * .55 + .66 * Ar)
            J["hip%d" % s] = (s * .28, .5, -bz * .78); J["kn%d" % s] = (s * .4, .64, -bz * .78 - .5 * L)
            J["an%d" % s] = (s * .34, .18, -bz * .78 - .78 * L); J["ft%d" % s] = (s * .32, .02, -bz * .78 - 1.3 * L)
        J["toe_dir"] = (0, -.45, -1); J["fin_dir"] = (0, -.35, 1)
        return J
    lift = .1 if pose == "lean" else 0.0
    J = dict(body=((0, by * 1.08, -bz * .42), (bx, by, bz), P.get("btilt", -24) - 18 * (pose == "lean")),
             head=((0, by * 1.08 + by * .95 + lift, bz * .38 + lift * 1.5), (hx, hy, hz), -6))
    for s in (-1, 1):
        J["sh%d" % s] = (s * bx * .55, by * 1.45, bz * .4 + lift); J["el%d" % s] = (s * bx * .86, by * .85, bz * .62 + lift)
        J["wr%d" % s] = (s * bx * .62, .07, bz * .8 + lift * .5)
        J["hip%d" % s] = (s * bx * .62, by * .9, -bz * .9); J["kn%d" % s] = (s * (bx * .62 + .36 * L), by * .62, -bz * .9 + .72 * L)
        J["an%d" % s] = (s * (bx * .62 + .3 * L), .12, -bz * .95); J["ft%d" % s] = (s * (bx * .62 + .5 * L), .04, -bz * .95 + .64 * L)
    J["toe_dir"] = (0, 0, 1); J["fin_dir"] = (0, 0, 1)
    if pose == "flat":   # flat on his belly, dazed: body pressed down, chin on the mud, legs splayed out
        (c0, r0, t0) = J["body"]; J["body"] = ((c0[0], by * .62, c0[2]), (bx * 1.08, by * .82, bz), -4)
        (c1_, r1, t1) = J["head"]; J["head"] = ((c1_[0], by * .62 + hy * .85, c1_[2] + bz * .12), r1, 4)
        for s_ in (-1, 1):
            J["sh%d" % s_] = (s_ * bx * .7, by * .8, bz * .45); J["el%d" % s_] = (s_ * bx * 1.25, by * .35, bz * .6); J["wr%d" % s_] = (s_ * bx * 1.35, .05, bz * .95)
            J["hip%d" % s_] = (s_ * bx * .7, by * .5, -bz * .8); J["kn%d" % s_] = (s_ * (bx + .55 * L), .22, -bz * .6)
            J["an%d" % s_] = (s_ * (bx + .7 * L), .1, -bz * 1.15); J["ft%d" % s_] = (s_ * (bx + .95 * L), .03, -bz * 1.5)
        J["toe_dir"] = (0, 0, -1)
    return J

# ---------------------------------------------------------------- faces
FACES = {   # lid (upper, 0 open .. 1 shut), tilt (+ angry: inner end down), low (lower-lid squint), look, mouth, open, corners
    "calm":       dict(lid=None, tilt=0, low=0, look=(0, 0), mouth="line", open=0, corners=.25),
    "calm_smile": dict(lid=.22, tilt=-4, low=.15, look=(0, .1), mouth="smile", open=0, corners=.75),
    "determined": dict(lid=.42, tilt=20, low=.12, look=(0, .05), mouth="line", open=0, corners=-.15),
    "strained":   dict(lid=.48, tilt=26, low=.5, look=(0, .2), mouth="grit", open=.35, corners=-.3, sweat=True),
    "happy":      dict(lid=0, tilt=-6, low=.42, look=(0, .1), mouth="open", open=.55, corners=1.0),
    "tired":      dict(lid=.62, tilt=-10, low=0, look=(0, -.3), mouth="frown", open=0, corners=-.35),
    "hopeless":   dict(lid=.48, tilt=-24, low=0, look=(.1, -.9), mouth="frown", open=0, corners=-.85, tear=True),
    "shout":      dict(lid=.2, tilt=24, low=0, look=(0, -.4), mouth="open", open=1.0, corners=-.6),
    "jeer":       dict(lid=.3, tilt=20, low=.25, look=(0, -.5), mouth="open", open=.75, corners=-.2),
    "cheer":      dict(lid=0, tilt=-14, low=.35, look=(0, -.3), mouth="open", open=.8, corners=1.0),
    "smug":       dict(lid=.5, tilt=8, low=.2, look=(.3, -.3), mouth="smile", open=0, corners=.6),
    "pity":       dict(lid=.35, tilt=-22, low=.1, look=(0, -.4), mouth="frown", open=0, corners=-.5),
    "weary":      dict(lid=1.0, tilt=-8, low=0, look=(0, 0), mouth="frown", open=0, corners=-.5),
    "wide":       dict(lid=0, tilt=-8, low=0, look=(0, -.6), mouth="o", open=.4, corners=0),
    "look_up":    dict(lid=.1, tilt=-4, low=.1, look=(0, .9), mouth="smile", open=0, corners=.6),
}
def face_of(name, **kw):
    f = dict(FACES[name]); f.update(kw); return f

# ---------------------------------------------------------------- the frog
def draw_frog(c, x, y, s, kind="frog2", pose="sit", yaw=0.0, pitch=0.0, face="calm", sac=0.0, roll=0.0, seed=None, lw=None):
    P = SP[kind]; V = View(x, y, s, yaw, pitch, roll)
    f = face_of(face) if isinstance(face, str) else dict(face)
    if f.get("lid") is None: f["lid"] = P["lid"]
    lw = lw or float(np.clip(s * .017, 3.0, 11.0))
    rnd = random.Random(seed if seed is not None else sum(map(ord, kind)))
    J = pose_pts(pose, P)
    bc, br, bpitch = J["body"]; hc, hr, hpitch = J["head"]
    parts = []      # (depth, draw function)
    # -- the body (+ belly split, spots, speckles, warts, ridges)
    Bc, BA = ellipsoid(bc, br, rx=bpitch)
    Hc, HA = ellipsoid(hc, hr, rx=hpitch)
    def surf(cn, A, u):
        u = np.asarray(u, float); u = u / np.linalg.norm(u); p = cn + A @ u; n = np.linalg.inv(A).T @ u; return p, n / np.linalg.norm(n)
    def marks(cc, cn, A, n_spots, n_speck, n_warts, rmin=.05, rmax=.09, top=-.1, avoid_front=.75):
        r = random.Random(rnd.random())
        for i in range(n_spots + n_speck + n_warts):
            u = np.array([r.uniform(-1, 1), r.uniform(top, 1), r.uniform(-1, 1)])
            if np.linalg.norm(u) < .2: continue
            if (u / np.linalg.norm(u))[2] > avoid_front and (u / np.linalg.norm(u))[1] < .3: continue
            p, n = surf(cn, A, u); fz = V.facing(n)
            if fz < .2: continue
            sx, sy = V.p(p); nn = V.R @ n; ang = math.degrees(math.atan2(-nn[1], nn[0]))
            if i < n_spots:
                rr = r.uniform(*P.get("spot_r", (rmin, rmax))) * s
                path = ell_path(sx, sy, rr * max(fz, .35), rr, ang)
                cc.drawPath(path, fill(P["spot"])); cc.drawPath(path, stroke(mix(P["spot"], "#2a1d1f", .5), max(1.2, lw * .3)))
            elif i < n_spots + n_speck:
                rr = r.uniform(.008, .018) * s
                cc.drawCircle(sx, sy, rr, fill(mix(P["skin"], "#2a1d1f", .45) if r.random() < .6 else mix(P["skin"], "#ffffff", .45)))
            else:
                rr = r.uniform(*P.get("wart_r", (.025, .05))) * s
                path = ell_path(sx, sy, rr * max(fz, .4), rr, ang)
                cc.drawPath(path, fill(mix(P["skin"], "#ffffff", .12)))
                cc.save(); cc.clipPath(path, doAntiAlias=True); cc.drawCircle(sx + rr * .5, sy + rr * .55, rr * .9, fill(P["shade"])); cc.restore()
                cc.drawPath(path, stroke(INKP, max(1.2, lw * .35)))
                cc.drawCircle(sx - rr * .35, sy - rr * .4, rr * .22, fill("#ffffff", 200))
    def body_fn(cc):
        x0, y0, a, b, ang = V.ell(Bc, BA); path = ell_path(x0, y0, a, b, ang)
        def deco(k):
            Bb = BA @ np.diag([.92, .78, .9]); bcen = Bc + np.array([0, -br[1] * .3, br[2] * .2])
            if not P.get("ball") or True:
                e = V.ell(bcen, Bb); bp = ell_path(*e); k.drawPath(bp, fill(P["belly"]))
                k.save(); k.clipPath(bp, doAntiAlias=True); mv = skia.Path(bp); mv.offset(LIGHT[0] * e[2] * .4, LIGHT[1] * e[3] * .4)
                d = skia.Op(bp, mv, skia.PathOp.kDifference_PathOp)
                if d: k.drawPath(d, fill(P["belly_sh"]))
                k.restore(); k.drawPath(bp, stroke(INKP, lw * .55))
            marks(k, Bc, BA, P["spots"], P["speck"], P.get("warts", 0))
            if P.get("ridge"):
                for sd in (-1, 1):
                    pts = [V.p(surf(Bc, BA, (sd * .55, .78, t))[0]) for t in np.linspace(.55, -.9, 9) if V.facing(surf(Bc, BA, (sd * .55, .78, t))[1]) > .05]
                    if len(pts) > 2:
                        pp = skia.Path(); pp.moveTo(*pts[0]); [pp.lineTo(*q) for q in pts[1:]]
                        k.drawPath(pp, stroke(mix(P["skin"], "#ffffff", .35), lw * 1.1)); k.drawPath(pp, stroke(INKP, lw * .45))
        cel(cc, path, P["skin"], P["shade"], lw, gloss=P["gloss"], deco=deco)
    parts.append((V.z(Bc), body_fn))
    # -- limbs: thigh, shin, foot (+ webbed toes); upper arm, forearm (+ fingers)
    def limb(p, q, r, col, sh, gl=.7):
        cn, A = seg(p, q, r)
        def fn(cc):
            path = ell_path(*V.ell(cn, A)); cel(cc, path, col, sh, lw, gloss=.5 * min(1.0, P["gloss"]), dot=False,
                                                deco=(lambda k: marks(k, cn, A, max(1, P["spots"] // 4), P["speck"] // 4, P.get("warts", 0) // 6, top=-.6, avoid_front=2)) if r > .12 else None)
        return V.z(cn), fn
    def toes(base, direc, n, L, spread, col, sh, web, pad):
        base = np.asarray(base, float); d = np.asarray(direc, float); d /= np.linalg.norm(d)
        ts = []
        for i in range(n):
            a = (i / (n - 1) - .5) * spread
            dd = rot_y(a) @ d if abs(d[1]) < .9 else d
            ln = L * (1 - .25 * abs(i / (n - 1) - .6))
            ts.append((base, base + dd * ln * .55 + np.array([0, .03, 0]), base + dd * ln))
        def fn(cc):
            if web:
                pts = [V.p(t[1]) for t in ts]; bp = V.p(base)
                wp = skia.Path(); wp.moveTo(*bp); [wp.lineTo(*q) for q in pts]; wp.close()
                cc.drawPath(wp, fill(web)); cc.drawPath(wp, stroke(INKP, lw * .45))
            for b0, m, e in ts:
                p0, p1, p2 = V.p(b0), V.p(m), V.p(e)
                pp = skia.Path(); pp.moveTo(*p0); pp.quadTo(*p1, *p2)
                w = max(2.5, .04 * s)
                cc.drawPath(pp, stroke(INKP, w + lw * 1.6)); cc.drawPath(pp, stroke(col, w))
            for b0, m, e in ts:
                p2 = V.p(e); rr = max(3.0, .03 * s * pad)
                cc.drawCircle(*p2, rr, fill(col)); cc.drawCircle(p2[0] + rr * .3, p2[1] + rr * .3, rr * .6, fill(sh))
                cc.drawCircle(p2[0] - rr * .3, p2[1] - rr * .35, rr * .28, fill("#ffffff", 200)); cc.drawCircle(*p2, rr, stroke(INKP, lw * .7))
        return V.z(base) + .02, fn
    for sd in (-1, 1):
        hip, kn, an, ft = (np.array(J["%s%d" % (k, sd)], float) for k in ("hip", "kn", "an", "ft"))
        sh_, el, wr = (np.array(J["%s%d" % (k, sd)], float) for k in ("sh", "el", "wr"))
        L = P["leg"]
        jk = .72 if pose == "jump" else 1.0
        parts.append(limb(hip, kn, .2 * L * jk * P.get("thigh", 1.0), P["skin"], P["shade"], gl=1.0))
        parts.append(limb(kn, an, .1 * L * jk, P["skin"], P["shade"]))
        parts.append(limb(an, ft, .065 * L, P["toe"], P["toe_sh"]))
        td = np.array(J["toe_dir"], float); td = rot_y(sd * 18) @ td
        parts.append(toes(ft, td, 5, .42 * L, 80, P["toe"], P["toe_sh"], P.get("web"), P.get("pad", 1.0)))
        parts.append(limb(sh_, el, .085 * P["arm"], P["skin"], P["shade"]))
        parts.append(limb(el, wr, .07 * P["arm"], P["skin"], P["shade"]))
        fd = np.array(J["fin_dir"], float); fd = rot_y(sd * 25) @ fd
        z, fn = toes(wr, fd, 4, .24 * P["arm"], 100, P["toe"], P["toe_sh"], None, P.get("pad", 1.0))
        parts.append((z + .05, fn))
    # -- the head (+ throat below the mouth line, mouth, nostrils, eardrums, mask stripe, parotoids)
    info = {}
    th_m = math.radians(112)
    ym = -.18 if pose != "jump" else -.15
    corners = f.get("corners", 0); op = f.get("open", 0); mouth = f.get("mouth", "line")
    def mouth_pts(drop=0.0):
        pts = []
        for t in np.linspace(-1, 1, 41):
            th = t * th_m
            yy = ym + .1 * t * t * (1.0 if mouth != "frown" else .4) + corners * .12 * t ** 4 - .04 * (mouth == "frown") * (1 - t * t)
            if drop: yy -= drop * max(0, 1 - (t / .82) ** 2) ** .8
            rad = math.sqrt(max(0, 1 - yy * yy)) * 1.01
            u = np.array([math.sin(th) * rad, yy, math.cos(th) * rad])
            pts.append((Hc + HA @ u, t, (Hc + HA @ u) - Hc))
        return pts
    def head_fn(cc):
        e = V.ell(Hc, HA); path = ell_path(*e)
        def deco(k):
            # the throat / lower jaw: below the mouth line, belly colour
            mp = mouth_pts()
            vis = [(V.p(p), t) for p, t, n in mp]
            jaw = skia.Path(); jaw.moveTo(*vis[0][0]); [jaw.lineTo(*q) for q, t in vis[1:]]
            jaw.lineTo(e[0] + 3 * e[2], e[1] + 3 * e[3]); jaw.lineTo(e[0] - 3 * e[2], e[1] + 3 * e[3]); jaw.close()
            k.save(); k.clipPath(jaw, doAntiAlias=True); k.drawPath(path, fill(P["belly"]))
            mv = skia.Path(path); mv.offset(LIGHT[0] * e[2] * .25, LIGHT[1] * e[3] * .5)
            d = skia.Op(path, mv, skia.PathOp.kDifference_PathOp)
            if d: k.drawPath(d, fill(P["belly_sh"]))
            k.restore()
            marks(k, Hc, HA, P["spots"] // 3, P["speck"] // 2, P.get("warts", 0) // 3, top=.25, avoid_front=.9)
            # eardrums behind the eyes, frog 2's mask stripe over them
            for sd in (-1, 1):
                p, n = surf(Hc, HA, (sd * .88, .2, -.35)); fz = V.facing(n)
                if fz > .08:
                    rr = .13 * P.get("tymp_k", 1.0) * s; sx, sy = V.p(p); nn = V.R @ n; ang = math.degrees(math.atan2(-nn[1], nn[0]))
                    tp = ell_path(sx, sy, rr * max(fz, .3), rr, ang)
                    k.drawPath(tp, fill(P["tymp"])); k.drawPath(ell_path(sx - rr * .2, sy - rr * .2, rr * .45 * max(fz, .3), rr * .4, ang), fill(mix(P["tymp"], "#ffffff", .3)))
                    info.setdefault("tymp", []).append((sx, sy, rr, tp))
            if P.get("mask"):
                for sd in (-1, 1):
                    us = [(sd * .3, .5, .82), (sd * .6, .45, .64), (sd * .84, .34, .3), (sd * .92, .2, -.3), (sd * .82, .12, -.6)]
                    pts = [V.p(surf(Hc, HA, u)[0]) for u in us if V.facing(surf(Hc, HA, u)[1]) > -.05]
                    if len(pts) > 1:
                        pp = skia.Path(); pp.moveTo(*pts[0]); [pp.lineTo(*q) for q in pts[1:]]
                        k.drawPath(pp, stroke(INKP, .085 * s + lw * 1.2)); k.drawPath(pp, stroke(P["mask"], .085 * s))
            for t in info.get("tymp", []):
                k.drawPath(t[3], stroke(INKP, lw * .7))
            if P.get("parotoid"):
                for sd in (-1, 1):
                    p, n = surf(Hc, HA, (sd * .7, .55, -.55))
                    if V.facing(n) > 0:
                        sx, sy = V.p(p); gp = ell_path(sx, sy, .16 * s, .09 * s, -20 * sd)
                        k.drawPath(gp, fill(mix(P["skin"], "#ffffff", .15))); k.drawPath(gp, stroke(INKP, lw * .6))
            # nostrils
            for sd in (-1, 1):
                p, n = surf(Hc, HA, (sd * .16, .42, .9))
                if V.facing(n) > .05: k.drawCircle(*V.p(p), max(2.0, .022 * s), fill(INKP))
        cel(cc, path, P["skin"], P["shade"], lw, gloss=P["gloss"] * .8, deco=deco, k=.22)
        # the mouth line (and the open mouth) over the head ink
        mp = mouth_pts()
        top = [(V.p(p), V.facing(nv)) for p, t, nv in mp]
        lo = []
        if mouth == "grit":
            # clenched teeth in a NARROW lens at the middle of the mouth line, cheeks pushed up at its ends
            hh = max(.12, op) * hr[1] * s * .7
            idx = [i for i, (p, t, nv) in enumerate(mp) if abs(t) <= .3]
            up_, dn_ = [], []
            for i in idx:
                t = mp[i][1]; w_ = max(0.0, 1 - (t / .3) ** 2) ** .45; q = top[i][0]
                up_.append((q[0], q[1] - hh * .55 * w_)); dn_.append((q[0], q[1] + hh * w_))
            gp = skia.Path(); gp.moveTo(*up_[0]); [gp.lineTo(*q) for q in up_[1:]]; [gp.lineTo(*q) for q in reversed(dn_)]; gp.close()
            cc.drawPath(gp, fill("#f6f2e6"))
            cc.save(); cc.clipPath(gp, doAntiAlias=True)
            cc.drawPath(gp, fill(mix("#f6f2e6", "#8a7a70", .0)))
            mid = skia.Path(); mid.moveTo(*top[idx[0]][0]); [mid.lineTo(*top[i][0]) for i in idx[1:]]
            cc.drawPath(mid, stroke(INKP, lw * .6))
            for j in range(1, 5):
                q = top[idx[int(len(idx) * j / 5)]][0]; cc.drawLine(q[0], q[1] - hh, q[0], q[1] + hh, stroke(INKP, lw * .45))
            cc.restore(); cc.drawPath(gp, stroke(INKP, lw * .9))
            for q, sg in ((top[idx[0]][0], -1), (top[idx[-1]][0], 1)):
                ck = skia.Path(); ck.moveTo(q[0] + sg * .02 * s, q[1] + .04 * s)
                ck.quadTo(q[0] + sg * .1 * s, q[1] - .02 * s, q[0] + sg * .08 * s, q[1] - .12 * s)
                cc.drawPath(ck, stroke(INKP, lw * .8))
            lo = [q for q, fz in top]
        elif op > .05 and mouth in ("open", "o"):
            dropk = op * hr[1] * s * (1.5 if mouth != "grit" else .7)
            for (q, fz), (p, t, nv) in zip(top, mp):
                w_ = max(0.0, 1 - (t / .9) ** 2) ** 1.15
                lo.append((q[0], q[1] + dropk * w_))
            mpth = skia.Path(); mpth.moveTo(*top[0][0]); [mpth.lineTo(*q) for q, fz in top[1:]]
            [mpth.lineTo(*q) for q in reversed(lo)]; mpth.close()
            if mouth == "o":
                xs = [q[0] for q, fz in top]; mx = (min(xs) + max(xs)) / 2
            cc.drawPath(mpth, fill("#5a1a26"))
            cc.save(); cc.clipPath(mpth, doAntiAlias=True)
            if True:
                bl = lo[len(lo) // 2]; cc.drawOval(skia.Rect.MakeXYWH(bl[0] - .3 * s, bl[1] - .16 * s, .6 * s, .3 * s), fill("#e66a7a"))
                cc.drawOval(skia.Rect.MakeXYWH(bl[0] - .16 * s, bl[1] - .12 * s, .14 * s, .06 * s), fill("#f6a8b0"))
            cc.restore()
            cc.drawPath(mpth, stroke(INKP, lw))
        pp = skia.Path(); started = False
        for q, fz in top:
            if fz > -.02:
                (pp.lineTo(*q) if started else pp.moveTo(*q)); started = True
            else: started = False
        cc.drawPath(pp, stroke(INKP, lw * 1.05))
        # corner creases for a smile / frown
        vis = [q for q, fz in top if fz > -.02]
        if vis and mouth in ("smile", "open") and corners > .3:
            for q, sg in ((vis[0], -1), (vis[-1], 1)):
                cr = skia.Path(); cr.moveTo(q[0] - sg * .03 * s, q[1] - .05 * s); cr.quadTo(q[0] + sg * .03 * s, q[1] - .01 * s, q[0] + sg * .01 * s, q[1] + .05 * s)
                cc.drawPath(cr, stroke(INKP, lw * .7))
        info["head"] = V.p(Hc); info["mouth"] = V.p(mouth_pts()[20][0]); info["head_r"] = e[2]
        info["sac_at"] = (top, lo, op)
    def sac_fn(cc):
        if sac > 0:
            top, lo, op = info["sac_at"]
            r = (.2 + .24 * sac) * hr[0]; rr = r * s
            mc = top[20][0]
            lip_lo = (lo[20][1] if (op > .05 and mouth in ("open", "grit", "o")) else mc[1])
            x0, y0 = mc[0], lip_lo + rr * (.62 + .5 * min(1.0, max(0.0, sac - 1) / 2.5))
            sp = ell_path(x0, y0, rr * 1.05, rr * .92, 0); info["sac_c"] = (x0, y0, rr * 1.05)
            cel(cc, sp, P.get("sac", P["belly"]), P["belly_sh"], lw, gloss=1.4, k=.18,
                deco=lambda k: [k.drawLine(x0 + rr * .6 * math.cos(a), y0 + rr * .6 * math.sin(a), x0 + rr * .88 * math.cos(a), y0 + rr * .88 * math.sin(a),
                                           stroke(mix(P["belly_sh"], "#2a1d1f", .3), lw * .45)) for a in np.linspace(.4, 2.7, 5)])
    parts.append((V.z(Hc) + .05, head_fn)); parts.append((50.0, sac_fn))
    info["sac"] = sac
    # -- the eyes (bump, eyeball, acting lids)
    hx, hy, hz = hr
    for sd in (-1, 1):
        ec = Hc + np.array([sd * hx * .56, hy * .72 + P["eye"] * .3, hz * (.18 + P.get("eye_fwd", 0) * .45)])
        def eye_fn(cc, ec=ec, sd=sd):
            er = P["eye"]; ex, ey = V.p(ec); R = er * s
            d = np.array([sd * .5, .3, .85 + P.get("eye_fwd", 0)]); d /= np.linalg.norm(d)
            fz = V.facing(d); dd = V.R @ d
            bump = ell_path(ex, ey, R, R, 0)
            # the socket: skin bump (one hard shadow), no gloss
            cel(cc, bump, P["skin"], P["shade"], lw, gloss=0, k=.2, ink=False,
                deco=(lambda k: marks(k, ec, np.eye(3) * er, 0, 0, 5, top=.0)) if P.get("brow_ridge") else None)
            if fz < -.2:
                cc.drawPath(bump, stroke(INKP, lw)); return
            # the eyeball fills the socket, pushed toward where it faces
            ce = (ex + dd[0] * R * .1, ey - dd[1] * R * .1); r = R * .9
            sq = max(.6, min(1, .5 + fz))
            ang = math.degrees(math.atan2(-dd[1], dd[0])) if abs(fz) < .9 else 0
            ball = ell_path(ce[0], ce[1], r * sq, r, ang)
            ball = skia.Op(ball, bump, skia.PathOp.kIntersect_PathOp) or ball
            lid, tilt, low = f.get("lid", 0), f.get("tilt", 0), f.get("low", 0)
            if f.get("blink"): lid = 1.0
            inner = 1 if (V.p(Hc)[0] - ce[0]) > 0 else -1
            def lid_path(yline, sag, up=True, tl=0.0):
                xa, xb = ce[0] - R * 1.5, ce[0] + R * 1.5
                T = math.tan(math.radians(tl)) * R * 1.5
                ya, yb = yline - inner * T, yline + inner * T
                pth = skia.Path(); pth.moveTo(xa, ya); pth.quadTo(ce[0], yline + sag, xb, yb)
                edge = skia.Path(pth)
                if up: pth.lineTo(xb, ce[1] - 3 * R); pth.lineTo(xa, ce[1] - 3 * R)
                else: pth.lineTo(xb, ce[1] + 3 * R); pth.lineTo(xa, ce[1] + 3 * R)
                pth.close(); return pth, edge
            # iris (big), shadow of the lid on it, pupil, one catch-light
            cc.drawPath(ball, fill(P["iris"]))
            cc.save(); cc.clipPath(ball, doAntiAlias=True)
            lx, ly = f.get("look", (0, 0))
            px, py = ce[0] + (lx * .36 + dd[0] * .2) * r, ce[1] + (-ly * .34 - dd[1] * .1) * r
            if P.get("pupil"):
                if P["pupil"] == "v": cc.drawPath(ell_path(px, py, r * .2, r * .62, 0), fill("#0e0a0c"))
                else: cc.drawPath(ell_path(px, py, r * .56, r * .33, 0), fill("#0e0a0c"))
            yl = ce[1] - r + 2 * r * max(lid, .06)
            sg = r * (-.3 + .6 * lid)
            sh_, _ = lid_path(yl + r * .2, sg, True, tilt)
            cc.drawPath(sh_, fill(P["iris_dk"], 150))
            cc.drawPath(ell_path(px - r * .26, py - r * .3, r * .17, r * .14, 0), fill("#ffffff"))
            cc.restore()
            # lower lid (always a little, more for a squint) and the opaque upper lid
            cc.save(); cc.clipPath(bump, doAntiAlias=True)
            ll, le = lid_path(ce[1] + r - 2 * r * (.05 + low * .6), -r * .3, False, 0)
            cc.drawPath(ll, fill(P["skin"])); cc.drawPath(le, stroke(INKP, lw * .8))
            if lid >= .98:
                cc.drawPath(bump, fill(P["skin"])); cc.restore()
                hap = f.get("corners", 0) > .5
                cl = skia.Path(); cl.moveTo(ce[0] - r * .8, ce[1]); cl.quadTo(ce[0], ce[1] + (-r * .4 if hap else r * .3), ce[0] + r * .8, ce[1])
                cc.drawPath(cl, stroke(INKP, lw * 1.2))
            else:
                ul, ue = lid_path(yl, sg, True, tilt)
                cc.drawPath(ul, fill(P["skin"]))
                mv = skia.Path(ul); mv.offset(-LIGHT[0] * r * .25, -LIGHT[1] * r * .25)
                lsh = skia.Op(ul, mv, skia.PathOp.kDifference_PathOp)
                cc.save(); cc.clipPath(ul, doAntiAlias=True)
                if lsh: cc.drawPath(lsh, fill(P["shade"]))
                cc.restore()
                cc.drawPath(ue, stroke(INKP, lw * (1.3 + .5 * (abs(tilt) > 10))))
                if lid > .2:
                    cr_, ce_ = lid_path(yl - r * .28, sg * .9, True, tilt)
                    m = skia.Path(); cc.save(); cc.clipPath(ell_path(ce[0], ce[1] - r * .1, r * .62, r * 1.2, 0), doAntiAlias=True)
                    cc.drawPath(ce_, stroke(INKP, lw * .55)); cc.restore()
                cc.restore()
            cc.drawPath(bump, stroke(INKP, lw))
            info.setdefault("eyes", []).append((ce, r))
        parts.append((V.z(ec) + .12, eye_fn))
    # -- sweat and tears
    def extras(cc):
        if not info.get("eyes"): return
        if f.get("sweat"):
            hx0, hy0 = info["head"]; R = info["head_r"]
            for dx, dy, k in ((1.05, -.55, 1.0), (1.2, -.2, .7), (-1.08, -.45, .8)):
                x0, y0 = hx0 + dx * R, hy0 + dy * R; rr = .05 * s * k
                pth = skia.Path(); pth.moveTo(x0, y0 - rr * 2.2); pth.quadTo(x0 + rr * 1.1, y0 - rr * .2, x0, y0 + rr); pth.quadTo(x0 - rr * 1.1, y0 - rr * .2, x0, y0 - rr * 2.2)
                cc.drawPath(pth, fill("#bfe6ff")); cc.drawPath(pth, stroke(INKP, lw * .6)); cc.drawCircle(x0 - rr * .3, y0 - rr * .3, rr * .25, fill("#ffffff"))
        if f.get("tear"):
            (ex, ey), r = sorted(info["eyes"], key=lambda e: e[0][0])[0]
            pth = skia.Path(); x0, y0 = ex + r * .2, ey + r * 1.05; rr = r * .22
            pth.moveTo(x0, y0); pth.quadTo(x0 + rr * 1.2, y0 + rr * 2.4, x0, y0 + rr * 3); pth.quadTo(x0 - rr * 1.2, y0 + rr * 2.4, x0, y0)
            cc.drawPath(pth, fill("#bfe6ff")); cc.drawPath(pth, stroke(INKP, lw * .6))
    parts.append((99.0, extras))
    # draw: an outer silhouette line first (thicker outside), then every part back to front
    for z, fn in sorted(parts, key=lambda t: t[0]):
        fn(c)
    return info

def shadow(c, x, y, rx, ry, k=.35):
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), skia.Paint(AntiAlias=True, Color=skia.Color(40, 22, 40, int(255 * k))))
