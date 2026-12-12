"""bakery_king.py - THE BAKERY at dawn, from table height (Artist A, shots 1 and 2). Painted in screen space, two views:

    bakery(view="oven_left")   shot 1: low over the dough; the brick oven glows behind K1's right shoulder (screen left), the window
                               with the dawn light on the right, flour dust hanging in its beam, shelves of loaves
    bakery(view="oven_right")  shot 2: the reverse view; the oven on the right
    table(view)                the kneading table top in the foreground (drawn OVER the figure's lower body)
    dust(c, t)                 flour specks drifting in the window beam (t = local frame); set atmosphere, never on a figure
Each returns a skia.Image 1080x1920 (transparent where nothing is drawn, for the table).
"""
import math
import numpy as np
import skia
import sets_king as S

W, H = 1080, 1920
INK = "#2a1d1f"


def _brick_oven(c, cx, base, w, h):
    """a brick oven: a dome of bricks, a glowing arched mouth with flames and loaves on the peel"""
    dome = S.smooth([(cx - w / 2, base), (cx - w / 2, base - h * .55), (cx - w * .3, base - h * .92), (cx, base - h), (cx + w * .3, base - h * .92),
                     (cx + w / 2, base - h * .55), (cx + w / 2, base)], k=.14)
    S.cel_shape(c, dome, "#b8583a", "#7a3020", light=(-.6, -.8), amt=40, ink=6)
    c.save(); c.clipPath(dome, doAntiAlias=True)
    for j, y in enumerate(np.arange(base, base - h - 40, -44)):
        c.drawLine(cx - w, y, cx + w, y, S.P_ink(3, "#6a2818"))
        for x in np.arange(cx - w + (j % 2) * 45, cx + w, 90):
            c.drawLine(x, y, x, y - 44, S.P_ink(3, "#6a2818"))
    c.restore()
    mw, mh = w * .5, h * .42
    mouth = S.smooth([(cx - mw / 2, base - 20), (cx - mw / 2, base - mh * .6), (cx, base - mh), (cx + mw / 2, base - mh * .6), (cx + mw / 2, base - 20)], k=.16)
    c.drawPath(mouth, S.P_fill("#ff9a3a"))
    c.save(); c.clipPath(mouth, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(cx - mw, base - mh * .45, cx + mw, base), S.P_fill("#ffd46a"))
    for k in range(5):                                   # flame tongues
        fx = cx - mw * .4 + k * mw * .2
        fl = S.smooth([(fx - 26, base - 20), (fx - 10, base - mh * .5), (fx + 4, base - mh * .78), (fx + 16, base - mh * .45), (fx + 26, base - 20)], k=.18)
        c.drawPath(fl, S.P_fill("#fff0a0" if k % 2 else "#ffc24a")); c.drawPath(fl, S.P_ink(3, "#c85a1a"))
    c.restore()
    c.drawPath(mouth, S.P_ink(6))
    # the warm glow on the wall around the oven mouth: flat rings (set light, hard-edged)
    return mouth


def bakery(view="oven_left"):
    sf = skia.Surface(W, H); c = sf.getCanvas()
    left = view == "oven_left"
    # wall: warm plaster, lighter where the window light falls; a beam across the room
    S.grad_fill(c, S.poly([(0, 0), (W, 0), (W, H), (0, H)]), (0, 0), (0, H), ["#e8c28a", "#c8925a"])
    # timber beams in the ceiling band
    for y in (0, 120):
        b = S.poly([(-10, y), (W + 10, y), (W + 10, y + 70), (-10, y + 70)])
        S.cel_shape(c, b, "#8a5a3a", "#5a3424", amt=12, ink=5)
    # the window (dawn), on the opposite side of the oven
    wx = 760 if left else 120
    win = S.poly([(wx, 300), (wx + 260, 300), (wx + 260, 760), (wx, 760)])
    S.grad_fill(c, win, (0, 300), (0, 760), ["#ffe6b0", "#ffc890"])
    for x in (wx + 130,):
        c.drawLine(x, 300, x, 760, S.P_ink(10, "#6a4430"))
    for y in (450, 610):
        c.drawLine(wx, y, wx + 260, y, S.P_ink(10, "#6a4430"))
    c.drawPath(win, S.P_ink(14, "#6a4430")); c.drawPath(win, S.P_ink(5))
    sill = S.poly([(wx - 30, 760), (wx + 290, 760), (wx + 290, 790), (wx - 30, 790)])
    S.cel_shape(c, sill, "#a8784a", "#6a4430", amt=8, ink=5)
    # the light beam from the window falling across toward the table (set atmosphere: flat, hard-edged, translucent)
    if left:
        beam = S.poly([(wx, 320), (wx + 260, 320), (560, 1500), (60, 1500)])
    else:
        beam = S.poly([(wx, 320), (wx + 260, 320), (1020, 1500), (520, 1500)])
    c.drawPath(beam, S.P_fill("#fff2c8", 52))
    # shelves of loaves on the window side, low
    sx0 = 700 if left else 40
    for k, y in enumerate((880, 1040)):
        sh = S.poly([(sx0, y), (sx0 + 340, y), (sx0 + 340, y + 22), (sx0, y + 22)])
        S.cel_shape(c, sh, "#a8784a", "#6a4430", amt=6, ink=5)
        for j in range(4):
            lx = sx0 + 40 + j * 80
            loaf = S.smooth([(lx - 34, y), (lx - 30, y - 34), (lx, y - 46), (lx + 30, y - 34), (lx + 34, y)], k=.18)
            S.cel_shape(c, loaf, "#d89a4a", "#9a5a24", amt=12, ink=4, gloss=.7)
            for q in (-12, 4, 18):
                c.drawLine(lx + q - 6, y - 34, lx + q + 6, y - 22, S.P_ink(3, "#9a5a24"))
    # the oven, behind his shoulder
    ox = 210 if left else 870
    # flat warm rings of oven light on the wall
    for r, a in ((470, 34), (340, 46)):
        c.drawCircle(ox, 1060, r, S.P_fill("#ffb060", a))
    _brick_oven(c, ox, 1300, 440, 640)
    return sf.makeImageSnapshot()


def table(view="oven_left", y_top=1270, y_edge=1330):
    """the kneading table seen from table height: the top is a thin strip (y_top..y_edge) with flour on it, then the thick front edge"""
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    top = S.poly([(-20, y_top + 8), (W + 20, y_top - 8), (W + 20, y_edge), (-20, y_edge)])
    S.grad_fill(c, top, (0, y_top), (0, y_edge), ["#e0b478", "#c08a50"])
    rnd = np.random.default_rng(3 if view == "oven_left" else 4)
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(y_top + 6, y_edge - 6)
        c.drawOval(skia.Rect.MakeXYWH(x, y, rnd.uniform(10, 26), rnd.uniform(3, 6)), S.P_fill("#f6efe2", 230))
    edge = S.poly([(-20, y_edge), (W + 20, y_edge), (W + 20, H + 20), (-20, H + 20)])
    S.grad_fill(c, edge, (0, y_edge), (0, H), ["#a86c3a", "#6a4024"])
    for y in (y_edge + 120, y_edge + 300, y_edge + 470):           # plank seams of the thick front
        c.drawLine(-20, y, W + 20, y, S.P_ink(4, "#4e2e1a"))
    c.drawLine(-20, y_edge + 10, W + 20, y_edge + 10, S.P_ink(8, "#d8a868"))     # the lit front lip
    c.drawPath(top, S.P_ink(6)); c.drawLine(-20, y_edge, W + 20, y_edge, S.P_ink(6))
    # a rolling pin and a flour sack on the table (props of the place)
    rx = 120 if view == "oven_left" else 760
    pin = S.poly([(rx, y_top - 6), (rx + 220, y_top - 16), (rx + 222, y_top + 22), (rx + 2, y_top + 32)])
    S.cel_shape(c, pin, "#d8a868", "#9a6a3a", amt=8, ink=5, gloss=.6)
    for ex in (rx - 30, rx + 252):
        h_ = skia.Path(); h_.addRoundRect(skia.Rect.MakeXYWH(ex - 4, y_top - 6, 42, 24), 10, 10)
        S.cel_shape(c, h_, "#b07a42", "#6a4430", amt=4, ink=4)
    sx = 930 if view == "oven_left" else 150
    sack = S.smooth([(sx - 90, y_top + 20), (sx - 100, y_top - 120), (sx - 60, y_top - 190), (sx - 20, y_top - 170), (sx + 20, y_top - 200),
                     (sx + 70, y_top - 150), (sx + 96, y_top - 60), (sx + 90, y_top + 20)], k=.14)
    S.cel_shape(c, sack, "#ece2cc", "#b8a888", amt=22, ink=6, gloss=.4)
    c.drawLine(sx - 70, y_top - 140, sx + 60, y_top - 150, S.P_ink(5, "#8a6a4a"))
    c.drawCircle(sx, y_top - 80, 34, S.P_fill("#c8503a", 200))
    return sf.makeImageSnapshot()


def dough(cx, cy, s=1.0, dent=0.0):
    """the big dough ball in the foreground (under the hands)"""
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    p = S.smooth([(cx - 230 * s, cy + 40 * s), (cx - 200 * s, cy - 70 * s), (cx - 80 * s, cy - 120 * s - dent), (cx + 90 * s, cy - 116 * s - dent),
                  (cx + 210 * s, cy - 60 * s), (cx + 236 * s, cy + 40 * s), (cx, cy + 70 * s)], k=.16)
    S.cel_shape(c, p, "#f4e2b8", "#c8a470", light=(-.6, -.8), amt=40 * s, ink=6, gloss=.8)
    for (dx, dy) in ((-120, -40), (60, -70), (150, -10)):
        c.drawCircle(cx + dx * s, cy + dy * s, 9 * s, S.P_fill("#fbf6ec"))
    return sf.makeImageSnapshot()


def dust(c, t, view="oven_left", n=42, seed=9):
    """flour specks drifting slowly down through the window beam (t = local frame)"""
    rnd = np.random.default_rng(seed)
    for i in range(n):
        u = rnd.uniform(0, 1); v0 = rnd.uniform(0, 1); sp = rnd.uniform(.0008, .002)
        v = (v0 + t * sp) % 1.0
        if view == "oven_left":
            x0, x1 = 760 + 260 * u, 60 + 500 * u
        else:
            x0, x1 = 120 + 260 * u, 520 + 500 * u
        x = x0 + (x1 - x0) * v + 6 * math.sin(t * .05 + i); y = 320 + 1180 * v
        c.drawCircle(x, y, 2.2 + (i % 3), S.P_fill("#fffaf0", 200))
