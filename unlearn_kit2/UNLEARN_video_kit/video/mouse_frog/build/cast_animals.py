"""animals.py - mouse_frog: the mouse and the eagle, DRAWN 2D cel characters in the same finish as the approved frog (frog2d.py):
flat colour, one hard cel shadow crescent away from the light, a white gloss, its own warm ink line on every part, inner ink where parts
overlap. Real animal bodies: the mouse sits on its haunches with a long pink tail, round ears, pink hands and feet; the eagle has
layered feathers, finger primaries, a white head, a hooked yellow beak and yellow feet with black talons.

draw_mouse(c, x, y, s, pose, face, flip, roll) -> dict of screen points (ankle, paws, head, nose)
draw_eagle(c, x, y, s, pose, flip, roll, face) -> dict(talons=[...], head=...)
(x, y) = the ground point under the body (mouse) / the body centre (eagle); s = px per unit (mouse head about 1.1 units wide)."""
import math
import numpy as np, skia
from frog2d import fill, stroke, mix, ell_path, cel, INKP, LIGHT

FUR, FUR_SH, BELLY, BELLY_SH = "#a88c7a", "#6a5052", "#f3e4cc", "#c9ae94"
PINK, PINK_SH = "#f2a6a8", "#c06a78"
EYE_IRIS = "#2a1a16"


def _pt(x, y, s, flip, u, v): return (x + flip * u * s, y - v * s)


def _ell(x, y, s, flip, u, v, a, b, ang=0.0):
    cx, cy = _pt(x, y, s, flip, u, v); return ell_path(cx, cy, a * s, b * s, -ang * flip)


def _limb(c, A, B, w0, w1, col, sh, lw):
    """a tapered limb from A to B, inked"""
    dx, dy = B[0] - A[0], B[1] - A[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
    pa = skia.Path(); pa.moveTo(A[0] + nx * w0, A[1] + ny * w0); pa.lineTo(B[0] + nx * w1, B[1] + ny * w1)
    pa.arcTo(skia.Rect.MakeLTRB(B[0] - w1, B[1] - w1, B[0] + w1, B[1] + w1), math.degrees(math.atan2(ny, nx)), -180, False)
    pa.lineTo(A[0] - nx * w0, A[1] - ny * w0); pa.close()
    pa = skia.Op(pa, skia.Path().addCircle(A[0], A[1], w0), skia.PathOp.kUnion_PathOp) or pa
    cel(c, pa, col, sh, lw, gloss=0)
    return pa


MFACES = {
    "happy":   dict(lid=0, tilt=-10, look=(.3, .1), mouth="smile", open=.5, squint=.35),
    "grin":    dict(lid=.15, tilt=-6, look=(.5, .0), mouth="smile", open=.0, squint=.3),
    "calm":    dict(lid=.1, tilt=0, look=(.3, 0), mouth="line", open=0, squint=0),
    "panic":   dict(lid=0, tilt=-24, look=(0, .7), mouth="scream", open=1.0, squint=0, sweat=True),
    "strain":  dict(lid=.75, tilt=22, look=(0, .3), mouth="scream", open=.7, squint=.6, sweat=True),
    "limp":    dict(lid=1.0, tilt=-10, look=(0, 0), mouth="o", open=.25, squint=0),
    "scared":  dict(lid=0, tilt=-22, look=(.4, -.3), mouth="frown", open=.2, squint=0, sweat=True),
}


def draw_mouse(c, x, y, s, pose="sit", face="happy", flip=1, roll=0.0, look=None, paws=0.0):
    f = dict(MFACES[face]) if isinstance(face, str) else dict(face)
    if look is not None: f["look"] = look
    lw = float(np.clip(s * .045, 3.0, 9.0))
    c.save()
    if roll: c.rotate(roll, x, y - .8 * s)
    P = lambda u, v: _pt(x, y, s, flip, u, v)
    E = lambda u, v, a, b, ang=0.0: _ell(x, y, s, flip, u, v, a, b, ang)
    info = {}
    # pose: joints (units, facing right; y up from the ground)
    if pose == "sit":
        body = (0, .78, .56, .72, -12); head = (.28, 1.62, 0); arm_n = ((.3, 1.12), (.62, .9)); arm_f = ((.05, 1.15), (.4, .95))
        haunch = (-.18, .45); foot = (.22, .06, 0); tail = [(-.5, .2), (-1.25, .02), (-1.55, .55), (-1.95, .3)]
    elif pose == "stand":    # up on its hind legs, leaning back, both paws gripping a rope at the chest
        body = (0, 1.05, .5, .8, 8); head = (.12, 1.98, -8); arm_n = ((.28, 1.4), (.78, 1.28)); arm_f = ((.02, 1.42), (.66, 1.22))
        haunch = (-.08, .5); foot = (.3, .06, 0); tail = [(-.4, .4), (-1.0, .3), (-1.3, .9), (-1.7, .7)]
    elif pose == "tie":      # sitting, leaning forward, both paws down at a knot in front of its feet
        body = (.05, .74, .56, .7, -26); head = (.42, 1.45, 16); arm_n = ((.38, 1.02), (.95, .32)); arm_f = ((.14, 1.05), (.8, .38))
        haunch = (-.18, .45); foot = (.3, .06, 0); tail = [(-.5, .2), (-1.25, .02), (-1.55, .55), (-1.95, .3)]
    elif pose == "swim":     # thrashing upright in the water, both hands clawing up, feet kicking
        body = (0, .9, .5, .74, 8); head = (.1, 1.75, -14); arm_n = ((-.25, 1.15), (-1.05, 1.75)); arm_f = ((.2, 1.25), (.95, 1.3))
        haunch = (-.05, .4); foot = (.25, -.2, -40); tail = [(-.4, .3), (-.9, .0), (-1.2, -.4), (-1.6, -.3)]
    elif pose == "limp":     # floating, still, arms out
        body = (0, .78, .56, .72, -12); head = (.3, 1.55, 18); arm_n = ((.3, 1.1), (.8, .75)); arm_f = ((.0, 1.1), (-.35, .8))
        haunch = (-.18, .45); foot = (.25, .1, 20); tail = [(-.5, .2), (-1.0, .05), (-1.4, .1), (-1.9, .02)]
    else:                     # "dangle": hanging from the talons by the shoulders, everything hanging down
        body = (0, .8, .5, .76, 4); head = (.12, 1.62, 12); arm_n = ((.3, 1.2), (.62, .72)); arm_f = ((-.15, 1.2), (-.42, .78))
        haunch = (-.05, .35); foot = (.05, -.35, -80); tail = [(-.3, .2), (-.45, -.4), (-.3, -1.0), (-.55, -1.5)]
    if paws:                                                                # the paws working: near up, far down
        arm_n = (arm_n[0], (arm_n[1][0] + .04 * paws, arm_n[1][1] + .1 * paws)); arm_f = (arm_f[0], (arm_f[1][0] - .04 * paws, arm_f[1][1] - .08 * paws))
    # the tail (behind everything)
    pts = [P(*t) for t in tail]; pa = skia.Path(); pa.moveTo(*pts[0]); pa.cubicTo(*pts[1], *pts[2], *pts[3])
    c.drawPath(pa, stroke(INKP, s * .13 + lw)); c.drawPath(pa, stroke(PINK, s * .13))
    c.drawPath(pa, stroke(PINK_SH, s * .045)) if False else None
    # far ear and far arm behind the body
    hx, hy, hang = head
    ear_f = E(hx + .28, hy + .44, .34, .36)
    cel(c, ear_f, mix(FUR, FUR_SH, .35), FUR_SH, lw, gloss=0); c.drawPath(E(hx + .3, hy + .44, .21, .23), fill(mix(PINK, PINK_SH, .4)))
    _limb(c, P(*arm_f[0]), P(*arm_f[1]), .13 * s, .09 * s, mix(FUR, FUR_SH, .3), FUR_SH, lw)
    c.drawCircle(*P(*arm_f[1]), .1 * s, fill(PINK_SH)); c.drawCircle(*P(*arm_f[1]), .1 * s, stroke(INKP, lw * .8))
    # haunch + foot
    fx, fy, fang = foot
    ft = E(fx, fy, .4, .1, fang); cel(c, ft, PINK, PINK_SH, lw, gloss=0)
    for k in range(3):                                                     # toes
        tx, ty = P(fx + .32 * math.cos(math.radians(fang)) + .02 * k, fy + .32 * math.sin(math.radians(fang)) - .05 + .05 * k)
        c.drawCircle(tx, ty, .045 * s, fill(PINK)); c.drawCircle(tx, ty, .045 * s, stroke(INKP, lw * .5))
    info["ankle"] = P(fx - .22, fy + .05)
    hp = E(*haunch, .46, .42); cel(c, hp, FUR, FUR_SH, lw, gloss=.5)
    # body + belly
    bx, by, ba, bb, bang = body
    bd = E(bx, by, ba, bb, bang)
    def belly(cc): cc.drawPath(E(bx + .2, by - .05, ba * .55, bb * .78, bang), fill(BELLY)); cc.drawPath(E(bx + .3, by - .25, ba * .3, bb * .35, bang), fill(BELLY_SH, 120))
    cel(c, bd, FUR, FUR_SH, lw, gloss=.7, deco=belly)
    cel(c, hp, FUR, FUR_SH, lw, gloss=0) if pose in ("sit", "tie", "stand") else None
    # the head: skull + snout as one shape
    c.save(); c.rotate(-hang * flip, *P(hx, hy))
    sk = E(hx, hy, .56, .5); sn = E(hx + .5, hy - .1, .36, .26, 8)
    hd = skia.Op(sk, sn, skia.PathOp.kUnion_PathOp)
    def cheek(cc): cc.drawPath(E(hx + .42, hy - .22, .22, .16), fill(BELLY)); cc.drawPath(E(hx + .3, hy - .14, .12, .07), fill("#ff8a9a", 110))
    # near ear first behind the head top edge, then head
    ear_n = E(hx - .22, hy + .42, .4, .42); cel(c, ear_n, FUR, FUR_SH, lw, gloss=0); c.drawPath(E(hx - .2, hy + .41, .26, .28), fill(PINK))
    c.drawPath(E(hx - .16, hy + .36, .12, .14), fill(PINK_SH, 160))
    cel(c, hd, FUR, FUR_SH, lw, gloss=.8, deco=cheek)
    # tuft
    tf = skia.Path(); a = P(hx - .05, hy + .48); tf.moveTo(*a); tf.quadTo(*P(hx + .05, hy + .66), *P(hx + .14, hy + .5)); tf.quadTo(*P(hx + .2, hy + .62), *P(hx + .26, hy + .46))
    c.drawPath(tf, stroke(INKP, lw * .7))
    # nose + whiskers
    nx_, ny_ = P(hx + .86, hy - .05)
    for k, (du, dv) in enumerate(((.5, .12), (.55, -.02), (.48, -.16))):
        c.drawLine(*P(hx + .72, hy - .1 + dv * .3), *P(hx + .72 + du, hy - .1 + dv), stroke(INKP, max(1.5, lw * .35)))
    c.drawCircle(nx_, ny_, .085 * s, fill("#e26a80")); c.drawCircle(nx_, ny_, .085 * s, stroke(INKP, lw * .7))
    c.drawCircle(nx_ - flip * .025 * s, ny_ - .03 * s, .025 * s, fill("#ffffff", 220))
    info["nose"] = (nx_, ny_)
    # eyes: the near one big, the far one narrower; an upper lid in fur colour whose thick edge is the brow
    lid, tilt, lk, sq = f["lid"], f["tilt"], f["look"], f.get("squint", 0)
    for k, (eu, ev, ea, eb) in enumerate(((hx + .28, hy + .06, .17, .21), (hx + .6, hy + .1, .1, .19))):
        ex, ey = P(eu, ev)
        eye = ell_path(ex, ey, ea * s, eb * s, 0)
        c.drawPath(eye, fill("#ffffff"))
        c.save(); c.clipPath(eye, doAntiAlias=True)
        ix, iy = ex + flip * lk[0] * ea * s * .45, ey - lk[1] * eb * s * .4
        c.drawPath(ell_path(ix, iy, ea * s * .72, eb * s * .74, 0), fill(EYE_IRIS))
        c.drawCircle(ix - flip * ea * s * .25, iy - eb * s * .3, ea * s * .28, fill("#ffffff"))
        c.drawCircle(ix + flip * ea * s * .2, iy + eb * s * .25, ea * s * .1, fill("#ffffff", 200))
        if lid > 0 or tilt:
            top = ey - eb * s * (1.2 - 2.2 * lid); t = math.radians(tilt) * (-1 if k else 1) * flip
            lp = skia.Path(); w = ea * s * 1.6
            lp.moveTo(ex - w, top - w * math.tan(t) - eb * s * 2); lp.lineTo(ex + w, top + w * math.tan(t) - eb * s * 2)
            lp.lineTo(ex + w, top + w * math.tan(t)); lp.lineTo(ex - w, top - w * math.tan(t)); lp.close()
            c.drawPath(lp, fill(FUR)); c.drawLine(ex - w, top - w * math.tan(t), ex + w, top + w * math.tan(t), stroke(INKP, lw * 1.1))
        if sq: c.drawPath(ell_path(ex, ey + eb * s * (1.55 - sq * .9), ea * s * 1.3, eb * s * .6, 0), fill(BELLY))
        c.restore()
        c.drawPath(eye, stroke(INKP, lw))
        if lid >= .98:
            c.drawPath(eye, fill(FUR)); c.drawPath(eye, stroke(INKP, lw))
            cl = skia.Path(); cl.moveTo(ex - ea * s * .8, ey); cl.quadTo(ex, ey + eb * s * .45, ex + ea * s * .8, ey); c.drawPath(cl, stroke(INKP, lw * .9))
    # brows (separate, thick, they act)
    for k, (eu, ev) in enumerate(((hx + .28, hy + .34), (hx + .62, hy + .36))):
        bx_, by_ = P(eu, ev); t = math.radians(tilt) * (1 if k == 0 else -1) * flip
        c.drawLine(bx_ - .12 * s, by_ - .12 * s * math.tan(t), bx_ + .12 * s, by_ + .12 * s * math.tan(t), stroke(INKP, lw * 1.2))
    # mouth
    mx, my = P(hx + .62, hy - .3); mo = f["mouth"]; op = f.get("open", 0)
    if mo == "smile" and op > .3:
        mp = skia.Path(); mp.moveTo(mx - .16 * s, my - .03 * s); mp.quadTo(mx, my + .02 * s, mx + .16 * s, my - .05 * s)
        mp.quadTo(mx + .1 * s, my + (.1 + .2 * op) * s, mx - .02 * s, my + (.08 + .18 * op) * s); mp.quadTo(mx - .14 * s, my + .08 * s, mx - .16 * s, my - .03 * s); mp.close()
        c.drawPath(mp, fill("#5a1a22")); c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawPath(ell_path(mx, my + (.12 + .18 * op) * s, .12 * s, .09 * s, 0), fill("#e86a7a"))
        for d in (-.035, .035): c.drawRect(skia.Rect.MakeXYWH(mx + d * s - .03 * s, my - .06 * s, .06 * s, .09 * s), fill("#ffffff"))
        c.restore(); c.drawPath(mp, stroke(INKP, lw * .8))
    elif mo in ("scream", "o"):
        mp = ell_path(mx, my + op * .06 * s, (.13 if mo != "o" else .07) * s, (.06 + .12 * op) * s, 0)
        c.drawPath(mp, fill("#5a1a22")); c.save(); c.clipPath(mp, doAntiAlias=True)
        c.drawPath(ell_path(mx, my + (.1 + .12 * op) * s, .1 * s, .07 * s, 0), fill("#e86a7a")); c.restore()
        if mo != "o":
            for d in (-.035, .035): c.drawRect(skia.Rect.MakeXYWH(mx + d * s - .03 * s, my - .03 * s, .06 * s, .08 * s), fill("#ffffff"))
        c.drawPath(mp, stroke(INKP, lw * .8))
    else:
        mp = skia.Path(); k = {"smile": .1, "line": .02, "frown": -.08}.get(mo, 0)
        mp.moveTo(mx - .14 * s, my - k * s * .5); mp.quadTo(mx, my + k * s, mx + .14 * s, my - k * s * .5); c.drawPath(mp, stroke(INKP, lw * .85))
        if mo == "smile":
            for d in (-.03, .03): c.drawRect(skia.Rect.MakeXYWH(mx + d * s - .028 * s, my + .02 * s, .056 * s, .07 * s), fill("#ffffff")); c.drawRect(skia.Rect.MakeXYWH(mx + d * s - .028 * s, my + .02 * s, .056 * s, .07 * s), stroke(INKP, 1.5))
    if f.get("sweat"):
        sx_, sy_ = P(hx - .3, hy + .2); dp = skia.Path(); dp.moveTo(sx_, sy_ - .14 * s); dp.quadTo(sx_ + .08 * s, sy_, sx_, sy_ + .05 * s); dp.quadTo(sx_ - .08 * s, sy_, sx_, sy_ - .14 * s)
        c.drawPath(dp, fill("#8fd0ff")); c.drawPath(dp, stroke(INKP, lw * .6))
    info["head"] = P(hx, hy)
    c.restore()
    # near arm + pink hand (in front of the body)
    _limb(c, P(*arm_n[0]), P(*arm_n[1]), .14 * s, .1 * s, FUR, FUR_SH, lw)
    hand = skia.Path().addCircle(*P(*arm_n[1]), .12 * s); cel(c, hand, PINK, PINK_SH, lw * .8, gloss=.6)
    info["paw_n"] = P(*arm_n[1]); info["paw_f"] = P(*arm_f[1])
    c.restore()
    if roll:
        m = skia.Matrix(); m.setRotate(roll, x, y - .8 * s)
        for k, v in list(info.items()):
            q = m.mapXY(*v); info[k] = (q.fX, q.fY)
    return info


# ------------------------------------------------------------------ the eagle
E_DK, E_SH, E_LT, E_GOLD = "#5a3a26", "#2a1810", "#8a5a36", "#c89048"
E_WHITE, E_WHITE_SH = "#f6f1e6", "#c4b8a8"
BEAK, BEAK_SH = "#f4b62c", "#b0700e"


def _feather_row(c, base_pts, length, ang_deg, w, col, sh, lw, s):
    for (bx, by) in base_pts:
        a = math.radians(ang_deg); tip = (bx + math.cos(a) * length, by + math.sin(a) * length)
        nx, ny = -math.sin(a) * w, math.cos(a) * w
        pa = skia.Path(); pa.moveTo(bx + nx, by + ny); pa.quadTo(tip[0] + nx * .6, tip[1] + ny * .6, *tip); pa.quadTo(tip[0] - nx * .6, tip[1] - ny * .6, bx - nx, by - ny); pa.close()
        cel(c, pa, col, sh, lw * .7, gloss=0, k=.22)


def draw_eagle(c, x, y, s, pose="dive", flip=1, roll=0.0, face="fierce", flap=0.0):
    """dive: plunging toward screen-left-down, wings swept up and back, talons thrown forward.
    carry: wings spread wide in a down-stroke (flap 0..1 lifts them), talons below holding."""
    lw = float(np.clip(s * .04, 3.0, 10.0))
    c.save(); c.translate(x, y)
    if roll: c.rotate(roll)
    if flip < 0: c.scale(-1, 1)
    import frog2d as _F
    _l, _r = _F.LIGHT.copy(), _F.RIM["dir"].copy()
    if flip < 0: _F.LIGHT[0] *= -1; _F.RIM["dir"] = _r * np.array([-1, 1])
    S = lambda u, v: (u * s, -v * s)
    info = {}
    elev = 62.0 if pose == "dive" else 8 + 40 * flap
    for side, k in ((-1, .85), (1, 1.0)):                                       # far wing first, darker and smaller
        col = E_DK if side > 0 else mix(E_DK, E_SH, .3)
        L = 2.7 * s * k
        c.save(); c.translate(*S(.18 * side, .4)); c.scale(side, 1); c.rotate(-elev)
        for j, t in enumerate(np.linspace(.0, .58, 7)):                       # secondaries hang down
            bx = L * t; bp = (bx, .15 * s)
            _feather_row(c, [bp], (.95 - .1 * t) * s * k, 95 - 15 * t, .17 * s * k, mix(col, E_SH, .15), E_SH, lw, s)
        for j, t in enumerate(np.linspace(.6, 1.0, 6)):                       # primaries fan out like fingers
            bp = (L * t * .92, .02 * s)
            _feather_row(c, [bp], (1.05 + .25 * (1 - abs(t - .82) * 3)) * s * k, 70 - 62 * (t - .6) / .4, .13 * s * k, mix(E_DK, E_SH, .25), E_SH, lw, s)
        wing = skia.Path(); wing.moveTo(0, -.28 * s); wing.quadTo(L * .4, -.5 * s * k, L * .62, -.32 * s * k); wing.quadTo(L * .85, -.2 * s * k, L, .0)
        wing.quadTo(L * .8, .35 * s * k, L * .58, .42 * s * k); wing.quadTo(L * .3, .55 * s * k, 0, .55 * s); wing.close()
        def cov(cc, L=L, k=k):
            for row, (yy, n) in enumerate(((.18, 8), (.36, 7))):
                for t in np.linspace(.06, .82 - .12 * row, n):
                    p = skia.Path(); a0 = L * t; p.moveTo(a0 - .16 * s * k, yy * s * k); p.quadTo(a0, (yy + .14) * s * k, a0 + .16 * s * k, yy * s * k)
                    cc.drawPath(p, stroke(INKP, lw * .5))
            cc.drawPath(ell_path(L * .35, -.12 * s * k, L * .3, .1 * s * k, -6), fill(E_GOLD, 130))
        cel(c, wing, col, E_SH, lw, gloss=.5, deco=cov)
        c.restore()
        if side < 0:     # body after the far wing
            # tail fan: white tapered feathers
            from cast_chars import spl as _spl, limb as _lp, U as _U
            tb = S(0, -.8)
            fs = []
            for j in range(5):
                a = math.radians((60 + j * 15) if pose == "dive" else (-120 + j * 15)); L = .95 * s
                tip = (tb[0] + math.cos(a) * L, tb[1] - math.sin(a) * L * (1 if pose == "dive" else -1))
                fs.append(_lp([tb, ((tb[0] + tip[0]) / 2, (tb[1] + tip[1]) / 2), tip], [.06 * s, .15 * s, .07 * s], cap=1.4))
            cel(c, _U(*fs), E_WHITE, E_WHITE_SH, lw * .8, gloss=0, k=.25)
            for fp in fs[1:]: c.save(); c.clipPath(_U(*fs), doAntiAlias=True); c.drawPath(fp, stroke(INKP, lw * .45)); c.restore()
            rot = math.radians(12 if pose == "dive" else 0)
            R_ = lambda u, v: S(u * math.cos(rot) - v * math.sin(rot), u * math.sin(rot) + v * math.cos(rot))
            bc = [(-.28, 1.0), (.18, 1.02), (.55, .62), (.62, 0), (.48, -.58), (.36, -.86), (.24, -.7), (.1, -.96), (-.04, -.74), (-.2, -.96), (-.32, -.72), (-.5, -.56), (-.62, 0), (-.56, .62)]
            bd = _spl([R_(*p) for p in bc], t=.8)
            def chest(cc):
                for j in range(16):
                    u, v = (j % 4 - 1.5) * .25 + (.12 if (j // 4) % 2 else 0), .35 - (j // 4) * .28
                    a0, b0 = R_(u, v); p = skia.Path(); p.moveTo(a0 - .1 * s, b0); p.quadTo(a0, b0 + .1 * s, a0 + .1 * s, b0); cc.drawPath(p, stroke(mix(E_DK, E_SH, .55), lw * .5))
            cel(c, bd, E_DK, E_SH, lw, gloss=.5, deco=chest, k=.26)
            # legs + yellow feet + black talons, thrown forward/down
            for j, du in enumerate((-.22, .22)):
                hip = S(du, -.55)
                foot = S(-.9 + du * .6, -1.45) if pose == "dive" else S(du * 1.2, -1.6)
                knee = ((hip[0] + foot[0]) / 2, (hip[1] + foot[1]) / 2)
                tr = _lp([hip, knee], [.2 * s, .17 * s])
                dx_, dy_ = knee[0] - hip[0], knee[1] - hip[1]; dd = math.hypot(dx_, dy_) or 1; nx_, ny_ = -dy_ / dd, dx_ / dd
                jag = [_spl([(knee[0] + nx_ * k_ * .16 * s - dx_ / dd * .02 * s, knee[1] + ny_ * k_ * .16 * s - dy_ / dd * .02 * s), (knee[0] + nx_ * (k_ * .16 + .06) * s, knee[1] + ny_ * (k_ * .16 + .06) * s),
                              (knee[0] + nx_ * k_ * .16 * s + dx_ / dd * .14 * s, knee[1] + ny_ * k_ * .16 * s + dy_ / dd * .14 * s)], t=.5) for k_ in (-1, 0, 1)]
                cel(c, _U(tr, *jag), mix(E_DK, E_LT, .35), E_SH, lw, gloss=0, k=.3)
                _limb(c, ((hip[0] + foot[0]) / 2, (hip[1] + foot[1]) / 2), foot, .1 * s, .09 * s, BEAK, BEAK_SH, lw)
                for t in range(4):
                    a = math.radians(-150 + t * 55 + (30 if pose != "dive" else 0)); tx, ty = foot[0] + math.cos(a) * .26 * s, foot[1] + math.sin(a) * .26 * s
                    _limb(c, foot, (tx, ty), .06 * s, .05 * s, BEAK, BEAK_SH, lw * .8)
                    cl = skia.Path(); cl.moveTo(tx, ty); cl.quadTo(tx + math.cos(a + .9) * .14 * s, ty + math.sin(a + .9) * .14 * s, tx + math.cos(a + 1.6) * .16 * s, ty + math.sin(a + 1.6) * .16 * s)
                    c.drawPath(cl, stroke(INKP, .07 * s)); c.drawPath(cl, stroke("#3a3438", .045 * s))
                m = c.getTotalMatrix(); q = m.mapXY(*foot); info.setdefault("talons", []).append((q.fX, q.fY))
    # head: white, a fierce brow ridge, yellow eye, hooked beak
    hc = S(-.5, 1.15) if pose == "dive" else S(-.35, 1.2)
    from cast_chars import spl as _spl, eye as _eye
    H_ = lambda u, v: (hc[0] + u * s, hc[1] - v * s)
    head_pts = [(.48, .08), (.42, .34), (.14, .46), (-.18, .4), (-.38, .2), (-.42, -.05), (-.3, -.25), (-.05, -.36), (.18, -.36), (.3, -.58), (.36, -.34), (.5, -.52), (.52, -.24), (.66, -.3), (.6, -.06)]
    hd = _spl([H_(*p) for p in head_pts], t=.85)
    cel(c, hd, E_WHITE, E_WHITE_SH, lw, gloss=.5, k=.24)
    bk = skia.Path(); b0 = (hc[0] - .32 * s, hc[1] - .1 * s); bk.moveTo(b0[0] + .05 * s, b0[1] - .17 * s); bk.quadTo(b0[0] - .5 * s, b0[1] - .2 * s, b0[0] - .5 * s, b0[1] + .25 * s)
    bk.quadTo(b0[0] - .42 * s, b0[1] + .1 * s, b0[0] - .28 * s, b0[1] + .1 * s); bk.lineTo(b0[0] + .05 * s, b0[1] + .12 * s); bk.close()
    cel(c, bk, BEAK, BEAK_SH, lw, gloss=.8)
    c.drawLine(b0[0] - .35 * s, b0[1] + .02 * s, b0[0] + .05 * s, b0[1] + .03 * s, stroke(INKP, lw * .7))
    ex, ey = hc[0] - .1 * s, hc[1] - .1 * s
    _eye(c, ex, ey, .12 * s, .085 * s, -8, (-.4, 0), .32, E_WHITE, lw * .7, .9, .15, iris="#1a1010", iris_r=.5, ring="#ffc020", flipx=-1)
    br = _spl([(ex - .26 * s, ey - .04 * s), (ex - .05 * s, ey - .17 * s), (ex + .24 * s, ey - .2 * s), (ex + .3 * s, ey - .12 * s), (ex + .02 * s, ey - .09 * s), (ex - .2 * s, ey + .01 * s)], t=.7)
    cel(c, br, mix(E_WHITE, E_WHITE_SH, .5), E_WHITE_SH, lw * .8, gloss=0, k=.3)
    m = c.getTotalMatrix(); q = m.mapXY(*hc); info["head"] = (q.fX, q.fY)
    c.restore()
    _F.LIGHT[:] = _l; _F.RIM["dir"] = _r
    return info


# ---- the redesigned one-silhouette mouse (cast_chars) replaces the ellipse mouse everywhere
from cast_chars import draw_mouse as _new_mouse
MOUSE_K = .66        # the new model is drawn bigger per unit than the old one
def draw_mouse(c, x, y, s, *a, **k): return _new_mouse(c, x, y, s * MOUSE_K, *a, **k)
from cast_chars import draw_mouse_front as _new_mouse_front
def draw_mouse_front(c, x, y, s, *a, **k): return _new_mouse_front(c, x, y, s * MOUSE_K, *a, **k)
