"""gallery_king.py - THE PORTRAIT GALLERY of one_year_king (Artist A). Two ways in:

  2D, a flat wall seen head-on (A's shots 3 and 4):
      img = wall_strip(width, portraits=[(cx, who, expression, yaw) or (cx, None) for the empty frame], seed)
            -> a skia.Image width x 1920: coffered ceiling band, red damask wall, gold dado, marble floor, portraits hung
      rope_strip(width) -> the velvet rope and brass posts in the foreground (move it faster than the wall: parallax)

  3D, the long corridor (C's shot 50, "from the far end"):
      pl = gallery(cam, ss=2)               ray-cast corridor: marble checker floor, damask walls, coffered ceiling, a window at the end
      hang_portraits(pl, [(side, z, who, expression, yaw, empty), ...])
            side -1 = left wall, +1 = right wall; z = centre of the frame along the corridor (m); drawn in perspective with a
            depth test, so figures composited later in front of them work as usual
      GAL = the corridor's dimensions (W half width 4.0 m, L 40 m, H 9 m; portraits 2.2 x 2.9 m with their centres 3.4 m up)
"""
import math
import numpy as np
import cv2
import skia
import sets_king as S
import cast_king as K
from sets_king import hexf, Tracer, Plate, ink_from_ids, finish

W, H = 1080, 1920
GAL = dict(W=4.0, L=40.0, H=9.0, pw=2.2, ph=2.9, py=3.4)
WALL, WALL_SH, GOLD = "#8a2a36", "#5e1626", "#e8b448"


def _damask(c, x0, y0, x1, y1, step=90):
    """a red damask wall: flat red with a darker printed diamond-and-dot pattern (no texture fill)"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), S.P_fill(WALL))
    for j, y in enumerate(np.arange(y0 + step / 2, y1, step)):
        for x in np.arange(x0 + (j % 2) * step / 2, x1 + step, step):
            d = S.poly([(x, y - 26), (x + 16, y), (x, y + 26), (x - 16, y)])
            c.drawPath(d, S.P_fill("#7a2230"))
            c.drawCircle(x, y, 4, S.P_fill("#a8404a"))


def wall_strip(width, portraits=(), seed=1, ceiling=200, dado=1360, floor=1480):
    """the gallery wall, head-on, as one wide image (the camera trucks along it). portraits: [(cx, who, expression, yaw)] or (cx, None)
    for an empty frame. Frames are 760 x 1000 with their tops at y 300: faces sit near y 700, clear of the caption band."""
    sf = skia.Surface(int(width), H); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    # coffered ceiling band
    c.drawRect(skia.Rect.MakeLTRB(0, 0, width, ceiling), S.P_fill("#e6d2b0"))
    for x in np.arange(0, width + 240, 240):
        q = S.poly([(x + 20, 20), (x + 220, 20), (x + 200, ceiling - 40), (x + 40, ceiling - 40)])
        S.cel_shape(c, q, "#d8bc90", "#a88a66", light=(-.6, -.8), amt=14, ink=4)
        c.drawCircle(x + 120, (ceiling - 20) / 2, 14, S.P_fill(GOLD)); c.drawCircle(x + 120, (ceiling - 20) / 2, 14, S.P_ink(3))
    cor = S.poly([(0, ceiling - 20), (width, ceiling - 20), (width, ceiling + 30), (0, ceiling + 30)])
    c.drawPath(cor, S.P_fill(GOLD)); c.drawPath(cor, S.P_ink(5))
    _damask(c, 0, ceiling + 30, width, dado)
    # pilasters between the frames
    for x in np.arange(0, width + 1000, 1000):
        p = S.poly([(x - 40, ceiling + 30), (x + 40, ceiling + 30), (x + 40, dado), (x - 40, dado)])
        S.cel_shape(c, p, "#ead6b4", "#b89a78", light=(-.6, -.8), amt=16, ink=4)
        cap = S.poly([(x - 56, ceiling + 30), (x + 56, ceiling + 30), (x + 46, ceiling + 70), (x - 46, ceiling + 70)])
        S.cel_shape(c, cap, GOLD, "#a8682a", light=(-.6, -.8), amt=8, ink=4)
    # dado rail, wainscot, skirting, the marble floor
    c.drawRect(skia.Rect.MakeLTRB(0, dado, width, floor), S.P_fill("#5a1a26"))
    for x in np.arange(30, width, 200):
        q = skia.Rect.MakeLTRB(x, dado + 30, x + 160, floor - 24); c.drawRect(q, S.P_fill("#6a2230")); c.drawRect(q, S.P_ink(3))
    rail = S.poly([(0, dado - 12), (width, dado - 12), (width, dado + 12), (0, dado + 12)])
    c.drawPath(rail, S.P_fill(GOLD)); c.drawPath(rail, S.P_ink(5))
    c.drawRect(skia.Rect.MakeLTRB(0, floor, width, H), S.P_fill("#f0e2c6"))
    for i, y in enumerate((floor, floor + 70, floor + 170, floor + 310)):
        c.drawLine(0, y, width, y, S.P_ink(3, "#b89a7a"))
    for x in np.arange(-400, width + 400, 180):
        c.drawLine(x, floor, x + (x - width / 2) * .02 - 100, H, S.P_ink(3, "#b89a7a"))
    c.drawLine(0, floor, width, floor, S.P_ink(6))
    # the portraits
    for p in portraits:
        cx = p[0]; who = p[1] if len(p) > 1 else None
        x, y = cx - 380, 300
        sh = S.poly([(x + 20, y + 30), (x + 790, y + 30), (x + 790, y + 1030), (x + 20, y + 1030)])
        c.drawPath(sh, S.P_fill("#3a0e1a", 120))
        if who is None:
            K.draw_portrait(c, x, y, 760, 1000, empty=True)
        else:
            K.draw_portrait(c, x, y, 760, 1000, who=who, expression=p[2] if len(p) > 2 else "crying", yaw=p[3] if len(p) > 3 else 8)
        # a little brass picture light on top
        lp = S.poly([(cx - 90, y - 60), (cx + 90, y - 60), (cx + 70, y - 34), (cx - 70, y - 34)])
        S.cel_shape(c, lp, GOLD, "#a8682a", amt=6, ink=4)
        c.drawLine(cx, y - 60, cx, y - 100, S.P_ink(6))
    return sf.makeImageSnapshot()


def rope_strip(width, y=1420, step=620, off=180):
    """velvet rope between brass posts, the near foreground (drawn over the wall, moved faster)"""
    sf = skia.Surface(int(width), H); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    xs = list(np.arange(off, width + step, step))
    for a, b in zip(xs[:-1], xs[1:]):
        rope = S.smooth([(a, y), ((a + b) / 2, y + 90), (b, y)], False, k=.25)
        c.drawPath(rope, S.P_ink(30)); c.drawPath(rope, S.P_ink(20, "#a8182e"))
        c.drawPath(rope, S.P_ink(5, "#d8485a"))
    for x in xs:
        post = S.poly([(x - 16, y - 10), (x + 16, y - 10), (x + 22, H + 20), (x - 22, H + 20)])
        S.cel_shape(c, post, GOLD, "#a8682a", light=(-.6, -.8), amt=10, ink=5)
        q = skia.Path(); q.addCircle(x, y - 26, 30); S.cel_shape(c, q, "#f3c13c", "#a8682a", amt=10, ink=5, gloss=1)
    return sf.makeImageSnapshot()


# ============================================================================================ the corridor in 3D (for C's shot 50)
def gallery(cam, ss=2):
    g = GAL
    D = cam.rays(ss); tr = Tracer(cam.pos, D)
    FL, CE, LW, RW, END, NEAR = 1, 2, 3, 4, 5, 6
    tr.plane(FL, 1, 0.0, (0, 1, 0)); tr.plane(CE, 1, g["H"], (0, -1, 0))
    tr.plane(LW, 0, -g["W"], (1, 0, 0)); tr.plane(RW, 0, g["W"], (-1, 0, 0))
    tr.plane(END, 2, g["L"], (0, 0, -1)); tr.plane(NEAR, 2, -1.0, (0, 0, 1))
    k = 20
    for z in np.arange(2.0, g["L"], 5.0):                  # pilasters on both walls
        for sd in (-1, 1):
            x0 = sd * g["W"]
            tr.box(k, (min(x0, x0 - sd * .35), 0, z - .3), (max(x0, x0 - sd * .35), g["H"], z + .3)); k += 1
    P = tr.point(); N = tr.N; ID = tr.ID.copy()
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    alb = np.zeros(P.shape, np.float32)
    fl = ID == FL
    chk = ((np.floor(x / 1.2) + np.floor(z / 1.2)) % 2).astype(np.float32)
    alb[fl] = (hexf("#f2e4c8") * (1 - chk[..., None]) + hexf("#b8a690") * chk[..., None])[fl]
    run = fl & (np.abs(x) < 1.0); alb[run] = hexf("#9a1a2e"); alb[run & (np.abs(x) > .82)] = hexf("#e8b03c")
    walls = (ID == LW) | (ID == RW) | (ID == END)
    u = np.where(ID == END, x, z)
    dam = ((np.floor(u / .45) + np.floor(y / .45)) % 2).astype(np.float32)
    alb[walls] = (hexf(WALL) * (1 - .1 * dam[..., None]))[walls]
    low = walls & (y < 1.3); alb[low] = hexf("#5a1a26")
    rail = walls & (np.abs(y - 1.3) < .07); alb[rail] = hexf(GOLD)
    cor = walls & (y > g["H"] - .6); alb[cor] = hexf("#e6d2b0")
    alb[ID == CE] = hexf("#e6d2b0")
    cof = (ID == CE) & ((np.abs((x / 1.6) - np.round(x / 1.6)) * 1.6 < .08) | (np.abs((z / 1.6) - np.round(z / 1.6)) * 1.6 < .08))
    alb[cof] = hexf("#b89a70")
    for j in range(20, k):
        alb[ID == j] = hexf("#ead6b4")
    endw = ID == END
    win = endw & (np.abs(x) < 1.4) & (y > 1.4) & ((y < 6.2) | (x ** 2 + (y - 6.2) ** 2 < 1.96))
    hgt = np.clip(y / g["H"], 0, 1)[..., None]
    amb = hexf("#f0dcc8") * (1 - hgt) + hexf("#d0b8b8") * hgt
    lightz = np.exp(-np.abs(z - g["L"]) / 30.0)[..., None]
    col = alb * amb * (N[..., 1:2] * .15 + .9) * (.82 + .25 * lightz)
    col[win] = hexf("#fff0cc")
    ID[win] = 9
    rgbI = col
    ink = ink_from_ids(ID, tr.T, thick_near=8, thick_far=5, split=12.0)
    rgb, dep = finish(rgbI, ink, ss, tr.T)
    pl = Plate(rgb, dep, cam)
    return pl


def _portrait_img(who, expression, yaw, empty):
    w, h = 760, 1000
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    K.draw_portrait(c, 0, 0, w, h, who=who or "king_skinny", expression=expression, yaw=yaw, empty=empty)
    return sf.makeImageSnapshot()


def hang_portraits(pl, items):
    """items: [(side, z, who, expression, yaw, empty)]; each portrait is warped onto its wall in perspective (depth-tested)"""
    cam = pl.cam; g = GAL
    for (side, zc, who, ex, yaw, empty) in items:
        x = side * (g["W"] - .02)
        corners3 = [(x, g["py"] + g["ph"] / 2, zc - side * g["pw"] / 2 * -1), (x, g["py"] + g["ph"] / 2, zc + side * g["pw"] / 2 * -1),
                    (x, g["py"] - g["ph"] / 2, zc + side * g["pw"] / 2 * -1), (x, g["py"] - g["ph"] / 2, zc - side * g["pw"] / 2 * -1)]
        if side < 0:
            corners3 = [(x, g["py"] + g["ph"] / 2, zc + g["pw"] / 2), (x, g["py"] + g["ph"] / 2, zc - g["pw"] / 2),
                        (x, g["py"] - g["ph"] / 2, zc - g["pw"] / 2), (x, g["py"] - g["ph"] / 2, zc + g["pw"] / 2)]
        else:
            corners3 = [(x, g["py"] + g["ph"] / 2, zc - g["pw"] / 2), (x, g["py"] + g["ph"] / 2, zc + g["pw"] / 2),
                        (x, g["py"] - g["ph"] / 2, zc + g["pw"] / 2), (x, g["py"] - g["ph"] / 2, zc - g["pw"] / 2)]
        sp = [cam.project(p) for p in corners3]
        if min(q[2] for q in sp) < .3:
            continue
        img = _portrait_img(who, ex, yaw, empty)
        src = [skia.Point(0, 0), skia.Point(760, 0), skia.Point(760, 1000), skia.Point(0, 1000)]
        dst = [skia.Point(q[0], q[1]) for q in sp]
        m = skia.Matrix(); m.setPolyToPoly(src, dst)
        d = min(q[2] for q in sp)
        def fn(c, m=m, img=img):
            c.save(); c.concat(m); c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
        pl.overlay(fn, depth=cam.dist(((corners3[0][0]), g["py"], zc)) - .6)
    return pl
