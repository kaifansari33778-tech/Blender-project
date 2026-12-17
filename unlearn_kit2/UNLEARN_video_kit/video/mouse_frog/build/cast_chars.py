"""cast_chars.py - mouse_frog characters, redesigned: each animal is ONE continuous silhouette (head, body, limbs merged), drawn
from designed contours (no stacked ellipses). Thick warm ink on the outer silhouette only; thinner inner lines where a limb crosses
the body; one cel shade + a form gradient + the shot's rim light (frog2d.cel); markings and belly as clipped shapes with no ink.
Coordinates: units, facing right, y up from the ground point; map() applies flip / roll / scale to screen."""
import math
import numpy as np, skia
import frog2d as F
from frog2d import fill, stroke, mix, INKP, cel


# ---------------------------------------------------------------------------------------------------- geometry
class Frame:
    def __init__(self, x, y, s, flip=1, roll=0.0, pivot=(0, 1.0)):
        self.x, self.y, self.s, self.f = x, y, s, flip
        self.ca, self.sa = math.cos(math.radians(roll)), math.sin(math.radians(roll)); self.pv = pivot
    def __call__(self, u, v):
        px, py = self.f * (u - self.pv[0]), -(v - self.pv[1])
        rx, ry = px * self.ca - py * self.sa, px * self.sa + py * self.ca
        return (self.x + self.f * self.pv[0] * self.s + rx * self.s, self.y - self.pv[1] * self.s + ry * self.s)
    def pts(self, P): return [self(u, v) for u, v in P]

def spl(pts, closed=True, t=1.0):
    """a smooth Catmull-Rom curve through screen points"""
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
    Q = (pts[-1:] + pts + pts[:2]) if closed else ([pts[0]] + pts + [pts[-1]])
    for i in (range(1, n + 1) if closed else range(1, n)):
        p0, p1, p2, p3 = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        p.cubicTo(p1[0] + (p2[0] - p0[0]) / 6 * t, p1[1] + (p2[1] - p0[1]) / 6 * t, p2[0] - (p3[0] - p1[0]) / 6 * t, p2[1] - (p3[1] - p1[1]) / 6 * t, *p2)
    if closed: p.close()
    return p

def limb(pts, ws, cap=1.0):
    """a smooth tapered limb outline along screen points pts with half-widths ws (round ends)"""
    n = len(pts); L, R = [], []
    for i in range(n):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; nx, ny = -dy / d, dx / d
        L.append((pts[i][0] + nx * ws[i], pts[i][1] + ny * ws[i])); R.append((pts[i][0] - nx * ws[i], pts[i][1] - ny * ws[i]))
    def tip(p, q, w):
        dx, dy = p[0] - q[0], p[1] - q[1]; d = math.hypot(dx, dy) or 1; return (p[0] + dx / d * w * cap, p[1] + dy / d * w * cap)
    return spl(L + [tip(pts[-1], pts[-2], ws[-1])] + R[::-1] + [tip(pts[0], pts[1], ws[0])])

def U(*ps):
    out = ps[0]
    for q in ps[1:]:
        if q is not None: out = skia.Op(out, q, skia.PathOp.kUnion_PathOp) or out
    return out

def inner(c, path, clip, lw, col=None):
    """the part of path's outline that lies inside clip, in a thinner line (a limb crossing the body)"""
    c.save(); c.clipPath(clip, doAntiAlias=True); c.drawPath(path, stroke(col or INKP, lw)); c.restore()

def soft(c, path, clip, col, a=255):
    c.save(); c.clipPath(clip, doAntiAlias=True); c.drawPath(path, fill(col, a)); c.restore()

def tstroke(c, pts, w0, w1, col=None):
    """a tapered ink stroke (brows, folds, whiskers)"""
    c.drawPath(limb(pts, list(np.linspace(w0 / 2, w1 / 2, len(pts))), cap=.6), fill(col or INKP))


def _lerp(a, b, t):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)): return a + (b - a) * t
    if isinstance(a, (list, tuple)): return type(a)(_lerp(x, y, t) for x, y in zip(a, b))
    if isinstance(a, dict): return {k: _lerp(a.get(k, b.get(k)), b.get(k, a.get(k)), t) for k in set(a) | set(b)}
    return a if t < .5 else b

def resolve(table, pose):
    """a pose is a name, a dict, or (a, b, t): the in-between of two key drawings of the same family, t 0..1"""
    if isinstance(pose, str): return table[pose]
    if isinstance(pose, dict): return pose
    a, b, t = pose
    return _lerp(resolve(table, a), resolve(table, b), t)


# ---------------------------------------------------------------------------------------------------- eyes (shared)
def eye(c, cx, cy, w, h, ang, look, lid, lid_col, lw, brow_tilt=0.0, low=0.0, iris="#2a1a16", iris_r=.62, ring=None, flipx=1):
    """an almond/egg eye: flattened on the nose side, a big iris with two highlights, an upper lid in the skin colour whose
    edge is a thick lash line tilted by mood, an optional lower squint"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (cx + (u * w) * ca - (v * h) * sa, cy + (u * w) * sa + (v * h) * ca)
    shape = spl([R(-1, .05), R(-.8, -.65), R(-.1, -1.0), R(.65, -.75), R(1, -.05), R(.8, .65), R(.05, 1.0), R(-.7, .7)])
    c.drawPath(shape, fill("#ffffff"))
    c.save(); c.clipPath(shape, doAntiAlias=True)
    ix, iy = R(look[0] * .35 * flipx, -look[1] * .35)
    ir = min(w, h) * iris_r
    if ring: c.drawCircle(ix, iy, ir * 1.25, fill(ring))
    c.drawPath(spl([(ix - ir * .95, iy), (ix, iy - ir * 1.08), (ix + ir * .95, iy), (ix, iy + ir * 1.08)]), fill(iris))
    c.drawCircle(ix - ir * .32 * flipx, iy - ir * .38, ir * .34, fill("#ffffff"))
    c.drawCircle(ix + ir * .3 * flipx, iy + ir * .35, ir * .13, fill("#ffffff", 210))
    # upper lid: covers from the top down to lid, its edge tilted by the brow mood
    top = -1.15 + 2.1 * lid; tl = brow_tilt * .5
    lp = [R(-1.3, top - tl * flipx), R(1.3, top + tl * flipx), R(1.3, -2), R(-1.3, -2)]
    c.drawPath(spl(lp, t=0), fill(lid_col))
    c.drawPath(spl([R(-1.2, top - tl * flipx), R(0, top - .08), R(1.2, top + tl * flipx)], closed=False), stroke(INKP, lw * 1.25))
    if low > 0:
        c.drawPath(spl([R(-1.3, 1 - low * 1.1), R(1.3, 1 - low * 1.1), R(1.3, 2), R(-1.3, 2)], t=0), fill(lid_col))
        c.drawPath(spl([R(-1.0, 1 - low * 1.1 + .05), R(0, 1 - low * 1.1 - .06), R(1.0, 1 - low * 1.1 + .05)], closed=False), stroke(INKP, lw * .7))
    c.restore()
    c.drawPath(shape, stroke(INKP, lw))
    if lid >= .98:
        c.drawPath(shape, fill(lid_col)); c.drawPath(shape, stroke(INKP, lw * .8))
        c.drawPath(spl([R(-.9, .1), R(0, .45), R(.9, .1)], closed=False), stroke(INKP, lw * 1.1))
    return shape


# ---------------------------------------------------------------------------------------------------- the mouse
FUR, FUR_SH, FUR_DK, BELLY = "#b39684", "#735a5c", "#5a4246", "#f4e6d0"
PINK, PINK_SH = "#f4a9ab", "#c46e7c"

MFACES = {
    "happy":  dict(lid=.05, tilt=-.25, look=(.3, .1), mouth="open_smile", open=.6, low=.35),
    "grin":   dict(lid=.18, tilt=-.15, look=(.5, 0), mouth="smile", open=0, low=.3),
    "calm":   dict(lid=.18, tilt=0, look=(.3, 0), mouth="line", open=0, low=0),
    "panic":  dict(lid=0, tilt=-.5, look=(0, .6), mouth="scream", open=1.0, low=0, sweat=True),
    "strain": dict(lid=.6, tilt=.55, look=(0, .3), mouth="grit", open=.6, low=.45, sweat=True),
    "limp":   dict(lid=1.0, tilt=-.2, look=(0, 0), mouth="o", open=.25, low=0),
    "scared": dict(lid=0, tilt=-.45, look=(.4, -.3), mouth="frown", open=.2, low=0, sweat=True),
}

# poses: body (pivot hip), head centre + tilt, arms (shoulder, elbow, wrist), legs (hip, knee, ankle, toe), tail; units facing right
MPOSE = {
    "sit":    dict(lean=-6, head=(.3, 1.56, 0), arm_n=[(.28, 1.08), (.5, .86), (.66, .96)], arm_f=[(.08, 1.1), (.36, .9), (.52, 1.0)],
                 leg_n=[(-.2, .48), (.2, .42), (-.02, .12), (.5, .04)], leg_f=[(-.05, .4), (.3, .3), (.12, .1), (.6, .06)], tail=[(-.5, .12), (-1.1, .02), (-1.5, .4), (-1.9, .3)]),
    "tie":    dict(lean=-26, head=(.5, 1.36, 18), arm_n=[(.35, 1.0), (.62, .66), (.92, .36)], arm_f=[(.15, 1.02), (.5, .62), (.8, .4)],
                 leg_n=[(-.2, .48), (.2, .42), (-.02, .12), (.5, .04)], leg_f=[(-.05, .4), (.3, .3), (.12, .1), (.6, .06)], tail=[(-.5, .12), (-1.1, .02), (-1.5, .4), (-1.9, .3)]),
    "swim":   dict(lean=8, head=(.15, 1.7, -12), arm_n=[(-.1, 1.15), (-.55, 1.45), (-.95, 1.85)], arm_f=[(.25, 1.15), (.7, 1.2), (1.0, 1.42)],
                 leg_n=[(-.15, .4), (.05, -.05), (-.3, -.35), (-.05, -.55)], leg_f=[(.1, .4), (.45, .1), (.5, -.3), (.85, -.4)], tail=[(-.4, .3), (-.9, .0), (-1.2, -.4), (-1.6, -.3)]),
    "limp":   dict(lean=-10, head=(.32, 1.46, 18), arm_n=[(.3, 1.05), (.55, .8), (.85, .7)], arm_f=[(.05, 1.05), (-.2, .82), (-.4, .78)],
                 leg_n=[(-.15, .45), (.15, .25), (.25, .05), (.6, .02)], leg_f=[(0, .4), (.3, .2), (.45, .05), (.75, .05)], tail=[(-.5, .2), (-1.0, .05), (-1.4, .1), (-1.9, .02)]),
    "dangle": dict(lean=4, head=(.12, 1.56, 10), arm_n=[(.3, 1.15), (.45, .85), (.6, .62)], arm_f=[(-.15, 1.15), (-.3, .85), (-.42, .66)],
                 leg_n=[(-.05, .4), (.05, 0), (.0, -.35), (.2, -.5)], leg_f=[(.15, .4), (.3, .0), (.3, -.32), (.5, -.45)], tail=[(-.3, .2), (-.45, -.4), (-.3, -1.0), (-.55, -1.5)]),
    "stand":  dict(lean=6, head=(.15, 1.92, -6), arm_n=[(.28, 1.42), (.6, 1.12), (.82, 1.28)], arm_f=[(.05, 1.44), (.42, 1.1), (.68, 1.22)],
                 leg_n=[(-.1, .6), (.15, .35), (-.02, .1), (.45, .03)], leg_f=[(.1, .55), (.35, .3), (.25, .08), (.7, .04)], tail=[(-.4, .4), (-1.0, .3), (-1.3, .9), (-1.7, .7)],
                 body_up=.4),
}

def _paw(c, M, wrist, elbow, s, lw, col, sh, spread=1.0):
    """a small pink hand: palm + three short fingers, as one shape"""
    dx, dy = wrist[0] - elbow[0], wrist[1] - elbow[1]; d = math.hypot(dx, dy) or 1; dx, dy = dx / d, dy / d
    nx, ny = -dy, dx; r = .085 * s
    palm = limb([wrist, (wrist[0] + dx * r * 1.2, wrist[1] + dy * r * 1.2)], [r, r * 1.05])
    fs = []
    for k in (-1, 0, 1):
        a = math.atan2(dy, dx) + k * .5 * spread; b0 = (wrist[0] + dx * r * 1.6 + nx * k * r * .6, wrist[1] + dy * r * 1.6 + ny * k * r * .6)
        fs.append(limb([b0, (b0[0] + math.cos(a) * r * 1.1, b0[1] + math.sin(a) * r * 1.1)], [r * .38, r * .3]))
    hp = U(palm, *fs); cel(c, hp, col, sh, lw * .75, gloss=0, k=.25)
    return hp

def draw_mouse(c, x, y, s, pose="sit", face="happy", flip=1, roll=0.0, look=None, paws=0.0):
    f = dict(MFACES[face]) if isinstance(face, str) else dict(face)
    if look is not None: f["look"] = look
    if "tilt" in f and abs(f["tilt"]) > 1.5: f["tilt"] = f["tilt"] / 40.0          # old-style degrees
    if "squint" in f and "low" not in f: f["low"] = f["squint"]
    P = resolve(MPOSE, pose); lw = float(np.clip(s * .042, 3.0, 9.0))
    M = Frame(x, y, s, flip, roll, pivot=(0, .9)); info = {}
    an = dict(P); arm_n = list(P["arm_n"]); arm_f = list(P["arm_f"])
    if paws:
        arm_n[-1] = (arm_n[-1][0] + .04 * paws, arm_n[-1][1] + .1 * paws); arm_f[-1] = (arm_f[-1][0] - .04 * paws, arm_f[-1][1] - .08 * paws)
    lean = math.radians(P["lean"]); up = P.get("body_up", 0)
    def B(u, v):                                                         # body space: rotate about the hip by lean
        return (u * math.cos(lean) + (v - .3) * math.sin(lean), -u * math.sin(lean) + (v - .3) * math.cos(lean) + .3)
    body_c = [(-.55, .14), (-.64, .52 + up * .5), (-.5, .98 + up), (-.22, 1.32 + up), (.14, 1.38 + up), (.44, 1.08 + up), (.54, .62 + up * .5), (.44, .2), (.12, .02), (-.3, .02)]
    body = spl(M.pts([B(*p) for p in body_c]))
    hx, hy, hang = P["head"]; ha = math.radians(hang)
    def Hd(u, v): return (hx + u * math.cos(ha) - v * math.sin(ha), hy + u * math.sin(ha) + v * math.cos(ha))
    head_c = [(-.5, -.05), (-.46, .3), (-.2, .5), (.18, .5), (.48, .32), (.78, .12), (.98, .0), (1.04, -.1), (.92, -.2), (.6, -.27), (.2, -.36), (-.2, -.34)]
    head = spl(M.pts([Hd(*p) for p in head_c]))
    ear = lambda bu, bv, k: spl(M.pts([Hd(bu + a * k, bv + b * k) for a, b in ((-.16, -.04), (-.38, .2), (-.42, .5), (-.24, .74), (.06, .78), (.3, .6), (.34, .3), (.18, .0))]))
    ear_f = ear(.22, .4, .95); ear_n = ear(-.22, .38, 1.12)
    inner_ear = lambda bu, bv, k: spl(M.pts([Hd(bu + a * k, bv + b * k) for a, b in ((-.08, .08), (-.24, .26), (-.26, .5), (-.12, .64), (.08, .64), (.22, .46), (.22, .24), (.1, .07))]))
    legn = [M(*B(*p)) for p in P["leg_n"]]; legf = [M(*B(*p)) for p in P["leg_f"]]
    thigh_n = limb(legn[:3], [.3 * s, .2 * s, .085 * s]); thigh_f = limb(legf[:3], [.24 * s, .16 * s, .075 * s])
    foot = lambda L, k: limb([L[2], L[3]], [.08 * s * k, .065 * s * k])
    armn = [M(*B(*p)) if i == 0 else M(*p) for i, p in enumerate(arm_n)]; armf = [M(*B(*p)) if i == 0 else M(*p) for i, p in enumerate(arm_f)]
    an_n = limb(armn, [.11 * s, .085 * s, .065 * s]); an_f = limb(armf, [.1 * s, .08 * s, .06 * s])
    tail = [M(*p) for p in P["tail"]]
    # --- behind the body: tail, far ear, far arm + paw, far leg + foot
    tp = spl(tail, closed=False)
    c.drawPath(tp, stroke(INKP, s * .1 + lw)); c.drawPath(tp, stroke(PINK, s * .1)); c.drawPath(tp, stroke(mix(PINK, PINK_SH, .5), s * .03))
    cel(c, ear_f, mix(FUR, FUR_SH, .3), FUR_SH, lw, gloss=0); soft(c, inner_ear(.22, .4, .95), ear_f, mix(PINK, PINK_SH, .45))
    cel(c, an_f, mix(FUR, FUR_SH, .35), FUR_SH, lw, gloss=0); _paw(c, M, armf[-1], armf[-2], s, lw, mix(PINK, PINK_SH, .3), PINK_SH)
    back = P.get("arm_back", 0) > .5
    if back: cel(c, an_n, mix(FUR, FUR_SH, .15), FUR_SH, lw, gloss=.3, k=.3); _paw(c, M, armn[-1], armn[-2], s, lw, mix(PINK, PINK_SH, .15), PINK_SH)
    cel(c, U(thigh_f, foot(legf, 1)), mix(FUR, FUR_SH, .3), FUR_SH, lw, gloss=0)
    # --- the silhouette: body + head + near ear + near thigh as ONE shape, inked once
    sil = U(body, head, ear_n, thigh_n)
    def deco(cc):
        soft(cc, spl(M.pts([B(*p) for p in ((.1, .12), (.42, .3), (.5 + up * .1, .75 + up * .6), (.3, 1.08 + up), (.04, 1.0 + up), (-.05, .55))])), body, BELLY)
        soft(cc, spl(M.pts([Hd(*p) for p in ((.3, -.25), (.7, -.2), (.98, -.08), (.85, .02), (.5, .0), (.25, -.08))])), head, BELLY)
        soft(cc, inner_ear(-.22, .38, 1.12), ear_n, PINK); soft(cc, spl(M.pts([Hd(*p) for p in ((-.4, .5), (-.36, .7), (-.2, .78), (-.12, .6))])), ear_n, PINK_SH, 120)
        cc.drawCircle(*M(*Hd(.44, -.14)), .09 * s, fill("#ff8a9a", 90))            # cheek blush
    cel(c, sil, FUR, FUR_SH, lw, gloss=.6, deco=deco, k=.26)
    inner(c, thigh_n, body, lw * .6); inner(c, ear_n, head, lw * .6)
    for a, b in (((-.05, .25), (.05, .7)), ((.0, .2), (.12, .62))):           # a fold where the thigh meets the belly
        pass
    cel(c, foot(legn, 1.1), PINK, PINK_SH, lw * .8, gloss=0, k=.25)
    tx, ty = legn[3]
    for k in range(3):
        d = (k - 1) * .04 * s; c.drawPath(limb([(tx, ty + d), (tx + flip * .07 * s, ty + d + .01 * s)], [.032 * s, .028 * s]), fill(PINK)); c.drawPath(limb([(tx, ty + d), (tx + flip * .07 * s, ty + d + .01 * s)], [.032 * s, .028 * s]), stroke(INKP, lw * .5))
    info["ankle"] = legn[2]
    # --- face
    look_ = f.get("look", (0, 0)); lid = f.get("lid", 0); tilt = f.get("tilt", 0); low = f.get("low", 0)
    e1 = M(*Hd(.36, .1)); e2 = M(*Hd(.7, .13))
    rot = roll - flip * hang
    eye(c, *e1, .17 * s, .2 * s, rot, look_, lid, FUR, lw * .9, tilt, low, flipx=flip)
    eye(c, *e2, .1 * s, .18 * s, rot, look_, lid, FUR, lw * .8, -tilt, low, flipx=flip)
    for k, (eu, ev, L) in enumerate(((.36, .36, .2), (.72, .37, .12))):           # brows
        t = tilt * (1 if k == 0 else -1)
        a = M(*Hd(eu - L * .6, ev - t * .1)); b = M(*Hd(eu + L * .6, ev + t * .1)); m_ = M(*Hd(eu, ev + .04))
        tstroke(c, [a, m_, b], lw * 1.3, lw * .6)
    nose = M(*Hd(1.02, -.06)); info["nose"] = nose
    for dv, du in ((.05, .5), (-.05, .55), (-.14, .46)):
        tstroke(c, [M(*Hd(.88, -.1 + dv * .3)), M(*Hd(.88 + du * .6, -.1 + dv * .8)), M(*Hd(.88 + du, -.1 + dv * 1.3))], max(2, lw * .4), .8)
    np_ = spl([(nose[0] - .07 * s, nose[1] - .02 * s), (nose[0], nose[1] - .07 * s), (nose[0] + .07 * s * flip * .4, nose[1]), (nose[0], nose[1] + .05 * s)])
    cel(c, np_, "#e5607a", "#a83a56", lw * .7, gloss=.9, k=.2)
    mo = f.get("mouth", "smile"); op = f.get("open", 0)
    m0 = M(*Hd(.88, -.2)); m1 = M(*Hd(.56, -.26)); mid = M(*Hd(.72, -.3))
    if mo in ("scream", "o", "open_smile", "grit") and op > .1:
        h = (.05 + .15 * op) * s
        if mo == "o": mp = spl([(mid[0] - .05 * s, mid[1]), (mid[0], mid[1] - h * .4), (mid[0] + .05 * s, mid[1]), (mid[0], mid[1] + h)])
        elif mo == "open_smile": mp = spl([m1, (mid[0], mid[1] - .02 * s), m0, (mid[0] + flip * .04 * s, mid[1] + h), (mid[0] - flip * .06 * s, mid[1] + h * .8)])
        else: mp = spl([(m1[0], m1[1] - .02 * s), (mid[0], mid[1] - .05 * s), (m0[0], m0[1] - .02 * s), (m0[0], m0[1] + h * .6), (mid[0], mid[1] + h), (m1[0], m1[1] + h * .5)])
        c.drawPath(mp, fill("#5a1a24"))
        c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawPath(spl([(mid[0] - .1 * s, mid[1] + h * 1.1), (mid[0], mid[1] + h * .45), (mid[0] + .1 * s, mid[1] + h * 1.1)]), fill("#e8707e"))
        if mo != "o":
            for d in (-.03, .03): c.drawRect(skia.Rect.MakeXYWH(mid[0] + d * s - .028 * s, mid[1] - .06 * s, .056 * s, .08 * s), fill("#ffffff"))
        if mo == "grit": c.drawLine(m1[0], mid[1] + h * .35, m0[0], mid[1] + h * .35, stroke(INKP, lw * .5))
        c.restore(); c.drawPath(mp, stroke(INKP, lw * .8))
    else:
        k = {"smile": .07, "line": .0, "frown": -.06}.get(mo, 0)
        tstroke(c, [m1, M(*Hd(.72, -.27 - k)), m0], lw * .6, lw * .9)
        if mo == "smile":
            for d in (-.028, .028):
                r = skia.Rect.MakeXYWH(mid[0] + d * s - .026 * s, mid[1] - .005 * s, .052 * s, .065 * s); c.drawRect(r, fill("#ffffff")); c.drawRect(r, stroke(INKP, 1.5))
    if f.get("sweat"):
        sx, sy = M(*Hd(-.25, .25)); dp = spl([(sx, sy - .13 * s), (sx + .06 * s, sy), (sx, sy + .05 * s), (sx - .06 * s, sy)])
        c.drawPath(dp, fill("#8fd0ff")); c.drawPath(dp, stroke(INKP, lw * .6))
    info["head"] = M(hx, hy)
    # --- near arm + paw in front
    if not back: cel(c, an_n, FUR, FUR_SH, lw, gloss=.4, k=.3); _paw(c, M, armn[-1], armn[-2], s, lw, PINK, PINK_SH)
    info["paw_n"] = armn[-1]; info["paw_f"] = armf[-1]
    return info


# ---------------------------------------------------------------------------------------------------- the frog
GRN, GRN_SH, GRN_DK, CREAM, CREAM_SH = "#62c04e", "#2f7a3a", "#2a5a2e", "#f2ecc0", "#bdb48a"
GOLD = "#f2b42a"
FFACES = {
    "calm":       dict(lid=.3, tilt=0, look=(.2, 0), mouth="line", open=0),
    "calm_smile": dict(lid=.35, tilt=-.15, look=(.2, .1), mouth="smile", open=0, low=.25),
    "determined": dict(lid=.42, tilt=.5, look=(.3, 0), mouth="line", open=0),
    "strained":   dict(lid=.55, tilt=.6, look=(0, .2), mouth="grit", open=.6, low=.3),
    "happy":      dict(lid=.1, tilt=-.25, look=(.3, .1), mouth="open_smile", open=.7, low=.3),
    "tired":      dict(lid=.6, tilt=-.2, look=(0, .3), mouth="line", open=0),
    "hopeless":   dict(lid=.5, tilt=-.55, look=(0, .4), mouth="frown", open=.3),
    "shout":      dict(lid=0, tilt=-.5, look=(0, .2), mouth="scream", open=1.0, sweat=True),
    "weary":      dict(lid=.55, tilt=-.1, look=(.4, .3), mouth="line", open=0),
    "wide":       dict(lid=0, tilt=-.35, look=(.5, -.1), mouth="o", open=.5),
    "look_up":    dict(lid=0, tilt=-.2, look=(.3, .8), mouth="line", open=0),
}

FPOSE = {
    "sit": dict(
        body=[(-.72, .04), (-.8, .2), (-.66, .44), (-.38, .7), (-.05, .92), (.3, 1.02), (.62, .95), (.86, .78), (.84, .64), (.62, .54), (.42, .44), (.32, .24), (.2, .04)],
        domes=[((.06, 1.0), .24), ((.48, 1.02), .19)], eyes=[(.06, 1.12, .17, .16), (.5, 1.13, .12, .14)],
        mouth=[(.86, .72), (.58, .67), (.28, .72), (.04, .82)], belly=[(.2, .06), (.36, .34), (.5, .5), (.72, .6), (.44, .66), (.12, .5), (.02, .2)],
        arm_n=[(.22, .5), (.38, .28), (.32, .05)], arm_f=[(.52, .48), (.62, .27), (.6, .05)],
        leg_n=[(-.6, .3), (.08, .3), (-.34, .1), (.22, .02)], leg_f=[(-.35, .3), (.3, .28), (-.02, .08), (.5, .02)], pivot=(0, .55), fold=1),
    "jump": dict(
        body=[(-.95, .4), (-.75, .66), (-.3, .8), (.15, .84), (.55, .78), (.9, .58), (.92, .46), (.7, .34), (.35, .22), (-.2, .2), (-.7, .26)],
        domes=[((.2, .86), .2), ((.48, .85), .16)], eyes=[(.2, .96, .14, .13), (.5, .95, .1, .11)],
        mouth=[(.92, .5), (.6, .45), (.25, .52)], belly=[(-.6, .27), (-.1, .22), (.4, .26), (.75, .4), (.4, .42), (-.2, .38)],
        arm_n=[(.42, .32), (.75, .18), (1.05, .12)], arm_f=[(.55, .36), (.9, .3), (1.15, .28)],
        leg_n=[(-.75, .38), (-1.25, .55), (-1.7, .42), (-2.25, .5)], leg_f=[(-.7, .5), (-1.2, .75), (-1.62, .68), (-2.15, .8)], pivot=(0, .5)),
}

def _webfoot(c, ankle, toe, s, lw, col, sh, n=3, spread=.5, L=.22):
    dx, dy = toe[0] - ankle[0], toe[1] - ankle[1]; d = math.hypot(dx, dy) or 1; a0 = math.atan2(dy, dx)
    sole = limb([ankle, toe], [.05 * s, .045 * s])
    toes, tips = [], []
    for k in range(n):
        a = a0 + (k - (n - 1) / 2) * spread; tip = (toe[0] + math.cos(a) * L * s, toe[1] + math.sin(a) * L * s)
        toes.append(limb([toe, tip], [.035 * s, .028 * s])); tips.append(tip)
    web = spl([toe] + [(tips[k][0] * .7 + toe[0] * .3, tips[k][1] * .7 + toe[1] * .3) for k in range(n)], t=.6)
    shp = U(sole, web, *toes, *[spl([(tx - .04 * s, ty), (tx, ty - .045 * s), (tx + .04 * s, ty), (tx, ty + .045 * s)]) for tx, ty in tips])
    cel(c, shp, col, sh, lw * .8, gloss=0, k=.25)
    return shp

def draw_frog(c, x, y, s, pose="sit", face="calm", flip=1, roll=0.0, look=None, sac=0.0):
    f = dict(FFACES[face]) if isinstance(face, str) else dict(face)
    if look is not None: f["look"] = look
    P = resolve(FPOSE, pose); lw = float(np.clip(s * .04, 3.0, 9.0)); M = Frame(x, y, s, flip, roll, pivot=P["pivot"]); info = {}
    body = spl(M.pts(P["body"]))
    domes = []
    for (u, v), r in P["domes"]:
        domes.append(spl(M.pts([(u - r * 1.1, v - r * .2), (u - r * .85, v + r * .7), (u - r * .1, v + r * 1.08), (u + r * .7, v + r * .85), (u + r * 1.05, v - r * .1)])))
    legn, legf = M.pts(P["leg_n"]), M.pts(P["leg_f"])
    armn, armf = M.pts(P["arm_n"]), M.pts(P["arm_f"])
    big = P.get("fold", 0) > .5
    thigh = lambda L, k: limb(L[:3], [(.26 if big else .2) * s * k, .14 * s * k, .07 * s * k])
    # far side first: far leg + foot, far arm + hand
    _webfoot(c, legf[2], legf[3], s, lw, mix(GRN, GRN_SH, .35), GRN_SH, spread=.42)
    cel(c, thigh(legf, .85), mix(GRN, GRN_SH, .3), GRN_SH, lw, gloss=0)
    cel(c, limb(armf, [.09 * s, .07 * s, .055 * s]), mix(GRN, GRN_SH, .3), GRN_SH, lw, gloss=0)
    _webfoot(c, armf[2], (armf[2][0] + (armf[2][0] - armf[1][0]) * .25, armf[2][1] + (armf[2][1] - armf[1][1]) * .25), s, lw, mix(GRN, GRN_SH, .3), GRN_SH, spread=.6, L=.12)
    # the silhouette: body + eye domes + near thigh, one shape
    th_n = thigh(legn, 1.0)
    sil = U(body, *domes) if big else U(body, *domes, th_n)
    def deco(cc):
        soft(cc, spl(M.pts(P["belly"])), body, CREAM); soft(cc, spl(M.pts(P["belly"])), body, CREAM_SH, 0)
        import random
        r = random.Random(7)
        bb = body.getBounds()
        for k in range(9):                                                   # spots: irregular blobs, no ink
            cx_, cy_ = M(r.uniform(-.75, .4), r.uniform(.45, .95) if big else r.uniform(.45, .78)); rr = r.uniform(.05, .1) * s
            sp = spl([(cx_ + rr * math.cos(a) * r.uniform(.7, 1.2), cy_ + rr * math.sin(a) * r.uniform(.6, 1.1)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]])
            soft(cc, sp, sil, GRN_DK, 200)
        ridge = spl(M.pts([(-.7, .62) if big else (-.8, .5), (-.3, .86) if big else (-.3, .7), (.2, .92) if big else (.25, .74)]), closed=False)
        cc.drawPath(ridge, stroke(mix(GRN, "#ffffff", .35), max(2, lw * .9)))
    cel(c, sil, GRN, GRN_SH, lw, gloss=.7, deco=deco, k=.24)
    _webfoot(c, legn[2], legn[3], s, lw, GRN, GRN_SH, spread=.42)
    if big:
        cel(c, th_n, GRN, GRN_SH, lw, gloss=.5, k=.3, deco=lambda cc: soft(cc, spl(M.pts([(-.5, .12), (-.1, .16), (.05, .26), (-.3, .2)])), th_n, GRN_DK, 160))
    else: inner(c, th_n, body, lw * .7)
    info["an1"] = legn[2]; info["an-1"] = legf[2]
    if sac > 0:
        sc = M(*(P["belly"][3])); sp_ = spl([(sc[0] - .25 * s, sc[1] - .05 * s), (sc[0], sc[1] - .1 * s * sac), (sc[0] + .2 * s, sc[1]), (sc[0], sc[1] + .25 * s * sac)])
        cel(c, sp_, "#f6eecc", CREAM_SH, lw * .8, gloss=.8)
    # face: eyes in the domes, nostrils, the long mouth line
    lk = f.get("look", (0, 0)); lid = f.get("lid", .2) if f.get("lid") is not None else .2
    tilt = f.get("tilt", 0); tilt = tilt / 40 if abs(tilt) > 1.5 else tilt
    eyes = []
    for k, (u, v, w, h) in enumerate(P["eyes"]):
        ex, ey = M(u, v); eyes.append(((ex, ey), w * s))
        eye(c, ex, ey, w * s, h * s, roll, lk, lid, GRN, lw * .85, tilt * (1 if k == 0 else -1), f.get("low", 0), iris="#160c0a", iris_r=.48, ring=GOLD, flipx=flip)
    info["eyes"] = eyes
    mp = P["mouth"]; mo = f.get("mouth", "line"); op = f.get("open", 0)
    line = [M(*q) for q in mp]
    if mo in ("open_smile", "scream", "o", "grit") and op > .1:
        h = (.06 + .2 * op) * s; lo = [(q[0], q[1] + h * math.sin(math.pi * i / (len(line) - 1)) * (1.0 if mo != "o" else .6)) for i, q in enumerate(line)]
        if mo == "o": line_, lo = line[:2], lo[:2]
        mpth = spl(line + lo[::-1]); c.drawPath(mpth, fill("#5a1a24"))
        c.save(); c.clipPath(mpth, doAntiAlias=True); mid = line[len(line) // 2]
        c.drawPath(spl([(mid[0] - .25 * s, mid[1] + h * 1.2), (mid[0], mid[1] + h * .4), (mid[0] + .25 * s, mid[1] + h * 1.2)]), fill("#e86a7a")); c.restore()
        c.drawPath(mpth, stroke(INKP, lw * .9))
    else:
        bend = {"smile": -.05, "frown": .05}.get(mo, 0) * s
        line = [line[0]] + [(q[0], q[1] + bend * math.sin(math.pi * (i + 1) / len(line))) for i, q in enumerate(line[1:])]
        c.drawPath(spl(line, closed=False), stroke(INKP, lw * .9))
        e = line[-1]; c.drawPath(spl([(e[0] + flip * .03 * s, e[1] - .04 * s), e, (e[0] + flip * .02 * s, e[1] + .04 * s)], closed=False), stroke(INKP, lw * .7))
    info["mouth"] = line[0]
    nx_, ny_ = M(*(P["mouth"][0][0] - .1, P["mouth"][0][1] + .16))
    for d in (0, -.09): c.drawCircle(nx_ + flip * d * s, ny_ - abs(d) * .3 * s, .018 * s, fill(INKP))
    if f.get("sweat"):
        sx, sy = M(-.45, .95); dp = spl([(sx, sy - .12 * s), (sx + .05 * s, sy), (sx, sy + .04 * s), (sx - .05 * s, sy)])
        c.drawPath(dp, fill("#8fd0ff")); c.drawPath(dp, stroke(INKP, lw * .6))
    # near arm + webbed hand in front
    cel(c, limb(armn, [.1 * s, .075 * s, .06 * s]), GRN, GRN_SH, lw, gloss=.3)
    _webfoot(c, armn[2], (armn[2][0] + (armn[2][0] - armn[1][0]) * .25, armn[2][1] + (armn[2][1] - armn[1][1]) * .25), s, lw, GRN, GRN_SH, spread=.6, L=.13)
    info["head"] = M(.25, .9); info["head_r"] = .4 * s
    return info


# ==================================================================================================== the pose library
# every shot gets its own key drawings; keys of one family blend (resolve((a, b, t))) for the in-betweens
def _mp(base, **kw):
    d = dict(MPOSE[base]); d.update(kw); return d
_SIT_LEGS = dict(leg_n=MPOSE["sit"]["leg_n"], leg_f=MPOSE["sit"]["leg_f"], tail=MPOSE["sit"]["tail"])
MPOSE.update({
    # on the bank
    "tie_a":   _mp("tie", arm_n=[(.35, 1.0), (.66, .72), (.98, .46)], arm_f=[(.15, 1.02), (.46, .58), (.74, .32)]),
    "tie_b":   _mp("tie", arm_n=[(.35, 1.0), (.58, .6), (.84, .3)], arm_f=[(.15, 1.02), (.56, .7), (.9, .5)], head=(.5, 1.38, 22)),
    "tug":     _mp("tie", lean=-8, head=(.36, 1.5, 4), arm_n=[(.35, 1.02), (.5, .76), (.28, .74)], arm_f=[(.15, 1.04), (.3, .78), (.1, .76)]),
    "hug_a":   _mp("sit", lean=-12, head=(.4, 1.52, 6), arm_n=[(.28, 1.08), (.62, 1.05), (.9, 1.1)], arm_f=[(.08, 1.1), (.5, 1.2), (.82, 1.25)]),
    "hug_b":   _mp("sit", lean=-22, head=(.52, 1.46, 14), arm_n=[(.28, 1.08), (.72, 1.0), (1.02, .86)], arm_f=[(.08, 1.1), (.62, 1.12), (.98, 1.0)]),
    "clasp":   _mp("sit", lean=-4, head=(.3, 1.6, -10), arm_n=[(.28, 1.08), (.44, .8), (.6, .98)], arm_f=[(.08, 1.1), (.36, .82), (.54, 1.0)]),
    "hold":    _mp("sit", lean=-2, head=(.3, 1.6, -4), arm_n=[(.28, 1.08), (.5, .82), (.7, .96)], arm_f=[(.08, 1.1), (.4, .84), (.6, .98)]),
    "look_dn": _mp("sit", lean=-16, head=(.46, 1.4, 26), arm_n=[(.28, 1.06), (.6, .78), (.78, .6)], arm_f=[(.08, 1.08), (.38, .8), (.6, .66)]),
    # in the water
    "kick_a":  _mp("swim", arm_back=1, arm_n=[(-.1, 1.15), (-.5, 1.5), (-.8, 1.95)], arm_f=[(.25, 1.15), (.65, 1.45), (.85, 1.9)],
                   leg_n=[(-.15, .4), (.25, .05), (-.05, -.4), (.2, -.62)], leg_f=[(.1, .4), (-.15, .0), (-.4, -.3), (-.28, -.55)]),
    "kick_b":  _mp("swim", arm_n=[(-.1, 1.15), (-.62, 1.1), (-1.0, 1.3)], arm_f=[(.25, 1.15), (.75, 1.05), (1.1, 1.22)],
                   leg_n=[(-.15, .4), (-.2, -.05), (-.45, -.38), (-.3, -.6)], leg_f=[(.1, .4), (.42, .02), (.35, -.42), (.6, -.6)]),
    "fight_a": _mp("swim", arm_back=1, lean=-6, head=(.26, 1.62, 26), arm_n=[(.0, 1.15), (-.12, 1.62), (-.02, 2.1)], arm_f=[(.1, 1.15), (.05, 1.6), (.16, 2.06)],
                   leg_n=[(-.15, .4), (.2, .1), (.0, -.3), (.25, -.45)], leg_f=[(.1, .4), (-.1, .05), (-.3, -.3), (-.1, -.5)]),
    "fight_b": _mp("swim", arm_back=1, lean=4, head=(.24, 1.66, 30), arm_n=[(.0, 1.15), (-.3, 1.42), (-.2, 1.84)], arm_f=[(.1, 1.15), (-.18, 1.44), (-.06, 1.86)],
                   leg_n=[(-.15, .4), (-.1, .0), (-.35, -.3), (-.2, -.55)], leg_f=[(.1, .4), (.4, .1), (.35, -.35), (.6, -.5)]),
    "sink":    _mp("swim", arm_back=1, lean=-4, head=(.24, 1.6, 10), arm_n=[(-.05, 1.15), (-.32, 1.52), (-.42, 1.92)], arm_f=[(.05, 1.15), (-.18, 1.55), (-.2, 1.95)],
                   leg_n=[(-.15, .4), (-.05, .0), (-.1, -.35), (.1, -.5)], leg_f=[(.1, .4), (.2, .0), (.2, -.36), (.42, -.48)]),
    "float":   _mp("limp", arm_back=1, arm_n=[(.05, 1.05), (-.2, 1.32), (-.3, 1.6)], arm_f=[(.0, 1.05), (-.35, 1.25), (-.5, 1.48)]),
    # in the sky
    "dangle_b": _mp("dangle", arm_n=[(.3, 1.15), (.65, 1.0), (.9, 1.12)], arm_f=[(-.15, 1.15), (-.5, 1.0), (-.72, 1.14)],
                    leg_n=[(-.05, .4), (.25, .05), (.15, -.3), (.4, -.42)], leg_f=[(.15, .4), (.0, .05), (-.05, -.3), (.15, -.45)]),
    "fall":    _mp("dangle", lean=-8, head=(.18, 1.6, -14), arm_n=[(.3, 1.15), (.6, 1.05), (.98, 1.25)], arm_f=[(-.15, 1.15), (-.55, 1.42), (-.8, 1.72)],
                   leg_n=[(-.05, .4), (.3, .1), (.5, -.2), (.75, -.2)], leg_f=[(.15, .4), (-.15, .1), (-.4, -.15), (-.6, -.1)]),
})
for k in ("hug_a", "hug_b", "clasp", "hold", "look_dn"): MPOSE[k].update(_SIT_LEGS)

def _fp(base, **kw):
    d = dict(FPOSE[base]); d.update(kw); return d
FPOSE.update({
    "crouch": _fp("sit", body=[(u * 1.04 + .04, v * .84) for u, v in FPOSE["sit"]["body"]],
                  domes=[((.1, .86), .24), ((.52, .88), .19)], eyes=[(.1, .98, .17, .16), (.54, .99, .12, .14)],
                  mouth=[(.9, .6), (.62, .56), (.32, .6), (.08, .7)], belly=[(u + .04, v * .84) for u, v in FPOSE["sit"]["belly"]],
                  arm_n=[(.3, .42), (.5, .24), (.52, .04)], arm_f=[(.6, .4), (.72, .22), (.74, .04)]),
    "sit_up": _fp("sit", arm_n=[(.22, .5), (.42, .34), (.5, .18)], arm_f=[(.52, .48), (.7, .36), (.76, .2)]),
    "swim_tuck": _fp("jump", leg_n=[(-.72, .36), (-.2, .12), (-.82, .1), (-1.25, .2)], leg_f=[(-.68, .52), (-.15, .9), (-.75, .95), (-1.15, 1.05)],
                     arm_n=[(.42, .32), (.62, .12), (.95, .02)], arm_f=[(.55, .36), (.85, .22), (1.15, .18)]),
    "stroke": _fp("jump", arm_n=[(.42, .32), (.2, .08), (-.15, .06)], arm_f=[(.55, .36), (.35, .14), (.05, .12)]),
    "flail":  _fp("jump", arm_n=[(.42, .32), (.55, -.15), (.85, -.42)], arm_f=[(.55, .36), (.85, .78), (1.15, 1.0)],
                  leg_n=[(-.75, .38), (-1.2, .25), (-1.65, .05), (-2.1, -.05)], leg_f=[(-.7, .5), (-1.15, .85), (-1.55, 1.05), (-2.0, 1.25)]),
    "curl":   _fp("jump", arm_n=[(.42, .32), (.05, .05), (-.45, .0)], arm_f=[(.55, .36), (.15, .2), (-.35, .18)],
                  leg_n=[(-.75, .38), (-1.2, .55), (-1.7, .42), (-2.25, .5)], leg_f=[(-.7, .5), (-.4, .9), (-.95, 1.0), (-1.3, 1.25)]),
})


# ---------------------------------------------------------------------------------------------------- front views (close-ups)
MFRONT = {   # arms: (shoulder, elbow, wrist) for the right side (x>0); mirrored for the left. head tilt in degrees
    "sit":    dict(arm=[(.3, 1.0), (.44, .7), (.16, .64)], tilt=0),
    "clasp":  dict(arm=[(.3, 1.0), (.42, .78), (.05, .96)], tilt=-8),
    "strain": dict(arm=[(.3, 1.02), (.78, 1.3), (1.12, 1.78)], tilt=0),
    "hug":    dict(arm=[(.3, 1.0), (.72, 1.0), (.9, 1.24)], tilt=6),
    "hold":   dict(arm=[(.3, 1.0), (.46, .76), (.14, .92)], tilt=-4),
    "swim_up":  dict(arm=[(.3, 1.02), (.78, 1.3), (1.12, 1.78)], tilt=0, dangle=1),          # underwater: reaching up, legs kicking
    "swim_dn":  dict(arm=[(.3, 1.02), (.84, 1.08), (1.18, 1.3)], tilt=4, dangle=1),
    "limp":     dict(arm=[(.3, 1.0), (.56, .66), (.62, .3)], tilt=14, dangle=1),
}

def draw_mouse_front(c, x, y, s, pose="sit", face="happy", roll=0.0, look=None):
    f = dict(MFACES[face]) if isinstance(face, str) else dict(face)
    if look is not None: f["look"] = look
    if "tilt" in f and abs(f["tilt"]) > 1.5: f["tilt"] = f["tilt"] / 40.0
    if "squint" in f and "low" not in f: f["low"] = f["squint"]
    P = resolve(MFRONT, pose); lw = float(np.clip(s * .042, 3.0, 9.0)); info = {}
    M = Frame(x, y, s, 1, roll, pivot=(0, .8)); ht = math.radians(P.get("tilt", 0))
    hx, hy = 0, 1.62
    H = lambda u, v: M(hx + u * math.cos(ht) - v * math.sin(ht), hy + u * math.sin(ht) + v * math.cos(ht))
    sym = lambda pts: pts + [(-u, v) for u, v in pts[::-1]]
    body = spl(M.pts(sym([(0, .02), (.36, .04), (.56, .3), (.52, .7), (.36, 1.02), (.2, 1.18)])))
    head = spl([H(u, v) for u, v in sym([(0, .52), (.34, .48), (.56, .26), (.66, -.02), (.58, -.2), (.4, -.36), (.18, -.46)])])
    def ear(sd):
        pts = [(.36, .3), (.42, .62), (.64, .86), (.94, .82), (1.06, .56), (.96, .28), (.72, .1), (.5, .12)]
        return spl([H(sd * u, v) for u, v in pts])
    def ear_in(sd):
        pts = [(.48, .34), (.54, .58), (.7, .74), (.9, .7), (.96, .52), (.88, .32), (.7, .2), (.56, .22)]
        return spl([H(sd * u, v) for u, v in pts])
    tail = spl(M.pts([(.4, .1), (.9, .05), (1.2, .3), (1.35, .7), (1.25, 1.0)]), closed=False)
    c.drawPath(tail, stroke(INKP, s * .09 + lw)); c.drawPath(tail, stroke(PINK, s * .09))
    arms = []
    for sd in (1, -1):
        A_ = [M(sd * u, v) for u, v in P["arm"]]; arms.append(A_)
    dg = P.get("dangle", 0); kk = P.get("kick", 0)
    if dg > .5:
        legs = [limb([M(sd * .26, .3), M(sd * (.3 + .05 * kk * sd), -.02 + .08 * kk * sd), M(sd * .26, -.32 + .12 * kk * sd)], [.18 * s, .12 * s, .07 * s]) for sd in (1, -1)]
        feet = [limb([M(sd * .26, -.32 + .12 * kk * sd), M(sd * .34, -.5 + .12 * kk * sd)], [.075 * s, .07 * s]) for sd in (1, -1)]
    else:
        legs = [limb([M(sd * .3, .32), M(sd * .42, .14), M(sd * .5, .04)], [.2 * s, .14 * s, .08 * s]) for sd in (1, -1)]
        feet = [limb([M(sd * .44, .05), M(sd * .66, .02)], [.08 * s, .075 * s]) for sd in (1, -1)]
    for sd in (1, -1):
        e = ear(sd); cel(c, e, FUR, FUR_SH, lw, gloss=.3, k=.26, deco=lambda cc, sd=sd, e=e: soft(cc, ear_in(sd), e, PINK))
    sil = U(body, head, *legs)
    def deco(cc):
        soft(cc, spl(M.pts(sym([(0, .1), (.28, .16), (.36, .5), (.26, .86), (0, .96)]))), body, BELLY)
        soft(cc, spl([H(u, v) for u, v in sym([(0, -.08), (.2, -.1), (.28, -.26), (.16, -.42), (0, -.45)])]), head, BELLY)
        for sd in (1, -1): cc.drawCircle(*H(sd * .4, -.16), .09 * s, fill("#ff8a9a", 90))
    cel(c, sil, FUR, FUR_SH, lw, gloss=.6, deco=deco, k=.26)
    for L in legs: inner(c, L, body, lw * .6)
    for ft in feet: cel(c, ft, PINK, PINK_SH, lw * .8, gloss=0, k=.25)
    info["ankle"] = M(.28, -.3) if dg > .5 else M(.46, .1); info["head"] = H(0, 0)
    lk = f.get("look", (0, 0)); lid = f.get("lid", 0); tilt = f.get("tilt", 0); low = f.get("low", 0)
    for sd in (1, -1):
        ex, ey = H(sd * .22, .08)
        eye(c, ex, ey, .13 * s, .18 * s, roll + math.degrees(ht), (lk[0] * sd, lk[1]), lid, FUR, lw * .85, tilt * sd, low, flipx=sd)
        a, m_, b = H(sd * .1, .3 - tilt * .05), H(sd * .22, .33), H(sd * .36, .3 + tilt * .05)
        tstroke(c, [a, m_, b], lw * 1.2, lw * .6)
    nose = H(0, -.2); info["nose"] = nose
    np_ = spl([(nose[0] - .08 * s, nose[1] - .02 * s), (nose[0], nose[1] - .06 * s), (nose[0] + .08 * s, nose[1] - .02 * s), (nose[0], nose[1] + .06 * s)])
    for sd in (1, -1):
        for dv in (-.04, .03, .1):
            tstroke(c, [H(sd * .14, -.22 + dv * .3), H(sd * .5, -.18 + dv), H(sd * .8, -.16 + dv * 1.6)], max(2, lw * .4), .8)
    cel(c, np_, "#e5607a", "#a83a56", lw * .7, gloss=.9, k=.2)
    mo = f.get("mouth", "smile"); op = f.get("open", 0)
    m0, m1, mid = H(-.16, -.32), H(.16, -.32), H(0, -.34)
    if mo in ("scream", "o", "open_smile", "grit") and op > .1:
        h = (.05 + .17 * op) * s
        if mo == "o": mp = spl([(mid[0] - .05 * s, mid[1]), (mid[0], mid[1] - h * .3), (mid[0] + .05 * s, mid[1]), (mid[0], mid[1] + h)])
        else: mp = spl([m0, (mid[0], mid[1] + (.02 if mo == "open_smile" else -.02) * s), m1, (m1[0] - .03 * s, m1[1] + h * .7), (mid[0], mid[1] + h), (m0[0] + .03 * s, m0[1] + h * .7)])
        c.drawPath(mp, fill("#5a1a24")); c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawPath(spl([(mid[0] - .1 * s, mid[1] + h * 1.1), (mid[0], mid[1] + h * .5), (mid[0] + .1 * s, mid[1] + h * 1.1)]), fill("#e8707e"))
        if mo != "o":
            for d in (-.03, .03): c.drawRect(skia.Rect.MakeXYWH(mid[0] + d * s - .028 * s, mid[1] - .01 * s, .056 * s, .07 * s), fill("#ffffff"))
        if mo == "grit": c.drawLine(m0[0], mid[1] + h * .4, m1[0], mid[1] + h * .4, stroke(INKP, lw * .5))
        c.restore(); c.drawPath(mp, stroke(INKP, lw * .8))
    else:
        k = {"smile": .06, "line": 0, "frown": -.06}.get(mo, 0)
        tstroke(c, [m0, H(-.08, -.36 - k), mid], lw * .8, lw * .6); tstroke(c, [mid, H(.08, -.36 - k), m1], lw * .6, lw * .8)
        tstroke(c, [H(0, -.26), mid], lw * .6, lw * .6)
        if mo == "smile":
            for d in (-.028, .028):
                r = skia.Rect.MakeXYWH(mid[0] + d * s - .026 * s, mid[1] + .005 * s, .052 * s, .06 * s); c.drawRect(r, fill("#ffffff")); c.drawRect(r, stroke(INKP, 1.5))
    if f.get("sweat"):
        sx, sy = H(.62, .3); dp = spl([(sx, sy - .13 * s), (sx + .06 * s, sy), (sx, sy + .05 * s), (sx - .06 * s, sy)])
        c.drawPath(dp, fill("#8fd0ff")); c.drawPath(dp, stroke(INKP, lw * .6))
    for sd, A_ in zip((1, -1), arms):
        cel(c, limb(A_, [.1 * s, .08 * s, .065 * s]), FUR, FUR_SH, lw, gloss=.4, k=.3)
        _paw(c, M, A_[-1], A_[-2], s, lw, PINK, PINK_SH)
    info["paw_n"] = arms[0][-1]; info["paw_f"] = arms[1][-1]
    return info


FFRONT = {
    "sit":   dict(arm=[(.34, .5), (.5, .26), (.44, .04)], hand=.0, mouth=0),
    "proud": dict(arm=[(.34, .5), (.62, .38), (.6, .12)], hand=.3, mouth=0),
    "lean":  dict(arm=[(.34, .5), (.42, .3), (.3, .06)], hand=-.2, mouth=0),
}

def draw_frog_front(c, x, y, s, pose="sit", face="calm", roll=0.0, look=None, sac=0.0):
    f = dict(FFACES[face]) if isinstance(face, str) else dict(face)
    if look is not None: f["look"] = look
    P = resolve(FFRONT, pose); lw = float(np.clip(s * .04, 3.0, 9.0)); info = {}
    M = Frame(x, y, s, 1, roll, pivot=(0, .5))
    sym = lambda pts: pts + [(-u, v) for u, v in pts[::-1]]
    body = spl(M.pts(sym([(0, .02), (.42, .04), (.68, .2), (.74, .46), (.62, .72), (.36, .86), (0, .9)])))
    domes = [spl(M.pts([(sd * .2, .82), (sd * .2, 1.02), (sd * .34, 1.16), (sd * .52, 1.14), (sd * .62, .98), (sd * .6, .82)])) for sd in (1, -1)]
    thighs = [spl(M.pts([(sd * .5, .08), (sd * .5, .36), (sd * .7, .52), (sd * .92, .44), (sd * .98, .22), (sd * .86, .06)])) for sd in (1, -1)]
    for sd in (1, -1):
        _webfoot(c, M(sd * .8, .1), M(sd * .98, .02), s, lw, mix(GRN, GRN_SH, .2), GRN_SH, spread=.5, L=.18)
    sil = U(body, *domes, *thighs)
    def deco(cc):
        soft(cc, spl(M.pts(sym([(0, .06), (.3, .1), (.42, .3), (.36, .5), (0, .56)]))), body, CREAM)
        import random
        r = random.Random(5)
        for k in range(8):
            u, v = r.uniform(-.6, .6), r.uniform(.6, .86); rr = r.uniform(.04, .08) * s; cx_, cy_ = M(u, v)
            if abs(u) < .14: continue
            soft(cc, spl([(cx_ + rr * math.cos(a) * r.uniform(.7, 1.2), cy_ + rr * math.sin(a) * r.uniform(.6, 1.1)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]), sil, GRN_DK, 200)
        for sd in (1, -1): soft(cc, spl(M.pts([(sd * .62, .3), (sd * .78, .4), (sd * .88, .3), (sd * .74, .22)])), sil, GRN_DK, 170)
    cel(c, sil, GRN, GRN_SH, lw, gloss=.7, deco=deco, k=.24)
    for t_ in thighs: inner(c, t_, body, lw * .6)
    if sac > 0:
        sc = M(0, .42); sp_ = spl([(sc[0] - .22 * s, sc[1]), (sc[0], sc[1] - .12 * s * sac), (sc[0] + .22 * s, sc[1]), (sc[0], sc[1] + .2 * s * sac)])
        cel(c, sp_, "#f6eecc", CREAM_SH, lw * .8, gloss=.8)
    lk = f.get("look", (0, 0)); lid = f.get("lid", .2) or 0; tilt = f.get("tilt", 0); tilt = tilt / 40 if abs(tilt) > 1.5 else tilt
    eyes = []
    for sd in (1, -1):
        ex, ey = M(sd * .41, .98); eyes.append(((ex, ey), .15 * s))
        eye(c, ex, ey, .15 * s, .15 * s, roll, (lk[0] * sd, lk[1]), lid, GRN, lw * .85, tilt * sd, f.get("low", 0), iris="#160c0a", iris_r=.5, ring=GOLD, flipx=sd)
    info["eyes"] = eyes
    mo = f.get("mouth", "line"); op = f.get("open", 0)
    L = M.pts([(-.56, .64), (-.3, .6), (0, .59), (.3, .6), (.56, .64)])
    if mo in ("open_smile", "scream", "o", "grit") and op > .1:
        h = (.05 + .2 * op) * s; w_ = .6 if mo == "o" else 1.0
        lo = [(q[0], q[1] + h * math.sin(math.pi * i / 4)) for i, q in enumerate(L)]
        mpth = spl(L + lo[::-1]); c.drawPath(mpth, fill("#5a1a24"))
        c.save(); c.clipPath(mpth, doAntiAlias=True); mid = L[2]
        c.drawPath(spl([(mid[0] - .25 * s, mid[1] + h * 1.2), (mid[0], mid[1] + h * .45), (mid[0] + .25 * s, mid[1] + h * 1.2)]), fill("#e86a7a")); c.restore()
        c.drawPath(mpth, stroke(INKP, lw * .9))
    else:
        bend = {"smile": -.06, "frown": .05}.get(mo, 0) * s
        L = [(q[0], q[1] + bend * math.sin(math.pi * i / 4)) for i, q in enumerate(L)]
        c.drawPath(spl(L, closed=False), stroke(INKP, lw * .9))
        for e, sd in ((L[0], -1), (L[-1], 1)):
            c.drawPath(spl([(e[0] - sd * .03 * s, e[1] - .04 * s), e, (e[0] - sd * .02 * s, e[1] + .03 * s)], closed=False), stroke(INKP, lw * .7))
    info["mouth"] = L[2]
    for sd in (1, -1): c.drawCircle(*M(sd * .07, .74), .02 * s, fill(INKP))
    if f.get("sweat"):
        sx, sy = M(.7, .9); dp = spl([(sx, sy - .12 * s), (sx + .05 * s, sy), (sx, sy + .04 * s), (sx - .05 * s, sy)])
        c.drawPath(dp, fill("#8fd0ff")); c.drawPath(dp, stroke(INKP, lw * .6))
    for sd in (1, -1):
        A_ = [M(sd * u, v) for u, v in P["arm"]]
        cel(c, limb(A_, [.1 * s, .08 * s, .065 * s]), GRN, GRN_SH, lw, gloss=.3)
        _webfoot(c, A_[2], (A_[2][0] + sd * .06 * s, A_[2][1] + .03 * s), s, lw, GRN, GRN_SH, spread=.6, L=.12)
    info["an1"] = M(.84, .12); info["an-1"] = M(-.84, .12); info["head"] = M(0, .8); info["head_r"] = .5 * s
    return info
