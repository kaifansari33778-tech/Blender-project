"""jungle_king.py - THE WILD ISLAND seen from the approaching boat at dusk (Artist A, round 2).

    pl = jungle_plate(cam)           # the dusk sky, the cold moon, the sea (ray-cast) -> Plate
    dress_jungle(pl, seed=3, prow=True, eyes=True)   # the jungle wall in painted cel layers, back to front

Layers, back to front: far hills (cool violet) -> MIST band (set atmosphere, only behind) -> canopy mass with broadleaf clusters and a
cold moon rim -> palms over the top -> the dark tangled interior with twisted trunks, hanging vines and a few pairs of glinting eyes
(not monsters) -> ferns on the shore -> mangrove roots arching out of the water, with reflections -> foreground: the boat's prow
and lantern, the oar, and leaves overhanging from a branch that enters at the frame edge. Never gory: no bones, no skulls.
"""
import math
import numpy as np
import skia
import sets_king as S

INK = "#1a1216"
WL = 1130.0                       # the shoreline on screen (y) at the default camera


def cam():
    return S.Cam((0.0, 2.2, -40.0), yaw=0.0, pitch=3.0, f=1050)


def jungle_plate(cm=None, ss=2):
    cm = cm or cam()
    SK = dict(S.SKIES["dusk"])
    clouds = [(760, 260, 380, 70, 31), (170, 560, 300, 50, 32), (930, 620, 220, 40, 33)]
    pl = S.outdoor(cm, SK, islands=(), ss=ss, clouds=clouds, sun_r=0)
    pl.SK = SK
    return pl


def _p(c, path, col, sh=None, light=(-.6, -.8), amt=8, ink=3.0, gloss=0.0, a=255):
    if sh is None:
        c.drawPath(path, S.P_fill(col, a))
        if ink:
            c.drawPath(path, S.P_ink(ink, INK))
        return
    S.cel_shape(c, path, col, sh, light=light, amt=amt, ink=0, gloss=gloss)
    if ink:
        c.drawPath(path, S.P_ink(ink, INK))


def tube(pts, w0, w1):
    """a tapered tube along a polyline (w0 at the start, w1 at the end) as a closed path"""
    pts = np.asarray(pts, float)
    n = len(pts)
    L, R = [], []
    for i in range(n):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]
        d = b - a; d = d / (np.linalg.norm(d) + 1e-9); nx, ny = -d[1], d[0]
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        L.append((pts[i][0] + nx * w, pts[i][1] + ny * w)); R.append((pts[i][0] - nx * w, pts[i][1] - ny * w))
    return S.smooth(L + R[::-1], k=.15)


def leaf(cx, cy, L, W, ang):
    """a broadleaf: pointed oval along `ang` (degrees), base at (cx, cy)"""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    pts = [(cx, cy), (cx + ux * L * .35 + nx * W * .5, cy + uy * L * .35 + ny * W * .5), (cx + ux * L, cy + uy * L),
           (cx + ux * L * .35 - nx * W * .5, cy + uy * L * .35 - ny * W * .5)]
    return S.smooth(pts, k=.18), (cx, cy), (cx + ux * L * .92, cy + uy * L * .92)


def frond(c, x0, y0, ang, L, col, sh, rnd, lw=3.0, droop=.35):
    """a palm/fern frond: a drooping rib with leaflets along both sides, each a thin inked blade"""
    a = math.radians(ang)
    pts = []
    for t in np.linspace(0, 1, 14):
        pts.append((x0 + math.cos(a) * L * t, y0 + math.sin(a) * L * t + droop * L * t * t))
    for i in range(1, len(pts)):
        px, py = pts[i]; qx, qy = pts[i - 1]
        dx, dy = px - qx, py - qy; d = math.hypot(dx, dy) + 1e-9; nx, ny = -dy / d, dx / d
        ll = L * .26 * math.sin(math.pi * (i / len(pts)) ** .8)
        for s in (-1, 1):
            tip = (px + nx * s * ll + dx / d * ll * .55, py + ny * s * ll + dy / d * ll * .55 + ll * .25)
            bl = S.smooth([(qx, qy), ((qx + tip[0]) / 2 + nx * s * 3, (qy + tip[1]) / 2 + ny * s * 3), tip, (px, py)], k=.12)
            _p(c, bl, col, ink=lw * .7)
    c.drawPath(S.smooth(pts, False), S.P_ink(lw * 1.6, INK)); c.drawPath(S.smooth(pts, False), S.P_ink(lw * .7, sh))


def dress_jungle(pl, seed=3, prow=True, eyes=True, moon=(440, 118, 52)):
    rnd = np.random.default_rng(seed)
    W = pl.cam.w
    mx, my, mr = moon
    light = (-.75, -.66)                       # the cold moon is up-left: every crescent shadow falls down-right

    def back(c):
        # the moon: a flat cold disc, a thin halo ring (set atmosphere), two craters
        c.drawCircle(mx, my, mr * 2.1, S.P_fill("#8a90c8", 40)); c.drawCircle(mx, my, mr * 1.45, S.P_fill("#b8c0f0", 55))
        c.drawCircle(mx, my, mr, S.P_fill("#eef2ff")); c.drawCircle(mx, my, mr, S.P_ink(3.5, "#3a3a5a"))
        for (dx, dy, r) in ((-18, -10, 12), (16, 14, 8), (8, -24, 6)):
            c.drawCircle(mx + dx, my + dy, r, S.P_fill("#d0d6f0"))
        # far hills: two ridges of cool violet, the far one paler
        for k, (base, amp, col, sh) in enumerate(((640, 230, "#4a4a7a", "#3a3a66"), (760, 260, "#2e3458", "#232a48"))):
            xs = np.linspace(-40, W + 40, 28)
            ys = base - amp * (.55 + .45 * np.sin(xs / 170.0 + k * 2.1) * np.cos(xs / 97.0 + k)) - rnd.uniform(0, 30, xs.size)
            pts = list(zip(xs, ys)) + [(W + 40, WL + 10), (-40, WL + 10)]
            _p(c, S.smooth(pts, k=.12), col, sh, light, amt=18, ink=3)
        # MIST, only behind: flat pale bands across the hills' feet, cut with a hard lower edge (no blur)
        for (y, h, a) in ((800, 110, 120), (880, 90, 150)):
            band = S.smooth([(-40, y), (W * .3, y - 18), (W * .6, y + 6), (W + 40, y - 10), (W + 40, y + h), (W * .55, y + h + 14), (-40, y + h - 6)], k=.16)
            c.drawPath(band, S.P_fill("#8a8ab8", a))
    pl.overlay(back)

    def canopy(c):
        # the canopy mass: a bumpy top line of crowns, dark teal, the moon rim on the up-left edges
        xs = np.linspace(-80, W + 80, 15)
        crowns = skia.Path()
        for i, x in enumerate(xs):
            r = rnd.uniform(80, 150); y = 560 + 90 * math.sin(i * 1.3) + rnd.uniform(-30, 40)
            crowns.addCircle(x, y, r)
        body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(-80, 600, W + 80, WL + 20))
        mass = skia.Op(crowns, body, skia.PathOp.kUnion_PathOp)
        _p(c, mass, "#244a48", "#12282c", light, amt=40, ink=4)
        rim = skia.Path(mass); rim.offset(5, 6)
        d = skia.Op(mass, rim, skia.PathOp.kDifference_PathOp)
        if d:
            c.drawPath(d, S.P_fill("#7aa8b0", 200))
        # broadleaf clusters over the mass (many inked leaves, lit tops, dark undersides)
        for _ in range(140):
            x = rnd.uniform(-40, W + 40); y = rnd.uniform(470, 860)
            L = rnd.uniform(50, 110); ang = rnd.uniform(20, 160)
            p, base, tip = leaf(x, y, L, L * .5, ang)
            col = ["#2e5a54", "#35665e", "#2a5048", "#3e7064"][rnd.integers(4)]
            _p(c, p, col, "#183634", light, amt=L * .14, ink=2.6)
            c.drawLine(base[0], base[1], tip[0], tip[1], S.P_ink(1.6, "#5e8c84"))
    pl.overlay(canopy)

    def palms(c):
        for (x0, lean, top) in ((150, .32, 250), (880, -.28, 300), (1010, -.12, 420), (430, .1, 380)):
            pts = [(x0 + lean * (WL - 40 - y) * .9 + 26 * math.sin(y / 90.0), y) for y in np.linspace(WL - 40, top, 12)]
            t = tube(pts, 46, 26)
            _p(c, t, "#4e4246", "#2a2228", light, amt=12, ink=3.5)
            for j in range(1, 11):                               # trunk rings
                a, b = pts[j][0] - 14 + j * .6, pts[j][0] + 14 - j * .6
                c.drawLine(a, pts[j][1], b, pts[j][1] + 6, S.P_ink(2.2, INK))
            tx, ty = pts[-1]
            for k in range(9):
                ang = -170 + k * 40 + rnd.uniform(-8, 8)
                frond(c, tx, ty, ang, rnd.uniform(170, 240), "#2e5a50", "#6a9a90", rnd, lw=2.8, droop=.5)
            c.drawCircle(tx, ty + 6, 16, S.P_fill("#3a2e30")); c.drawCircle(tx, ty + 6, 16, S.P_ink(2.5, INK))
    pl.overlay(palms)

    def interior(c):
        # the dark interior under the canopy: near-black teal with deeper pockets
        hole = S.smooth([(-40, 860), (220, 820), (420, 880), (640, 830), (860, 870), (W + 40, 840), (W + 40, WL + 6), (-40, WL + 6)], k=.16)
        c.drawPath(hole, S.P_fill("#0f1c20"))
        for (x, y, r) in ((300, 990, 110), (720, 1000, 130)):
            q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(x - r * 1.4, y - r * .8, x + r * 1.4, y + r * .9)); c.drawPath(q, S.P_fill("#081014"))
        # twisted trunks, lit on their moon side
        for k in range(9):
            x0 = rnd.uniform(-20, W + 20); lean = rnd.uniform(-.25, .25)
            pts = [(x0 + lean * (WL - y) + 34 * math.sin(y / 60.0 + k), y) for y in np.linspace(WL, 760, 10)]
            t = tube(pts, rnd.uniform(40, 70), rnd.uniform(18, 30))
            _p(c, t, "#3a3438", "#1e1a1e", light, amt=14, ink=3.5)
            lit = skia.Path(t); lit.offset(7, 0)
            d = skia.Op(t, lit, skia.PathOp.kDifference_PathOp)
            if d:
                c.drawPath(d, S.P_fill("#7e8aa8", 170))
            for j in range(2):                                    # a twist line spiralling up the trunk
                q = [(px + 10 * math.sin(py / 26.0 + j * 3), py) for px, py in pts[1:-1]]
                c.drawPath(S.smooth(q, False), S.P_ink(2.0, INK))
        # hanging vines with small leaves
        for k in range(16):
            x = rnd.uniform(0, W); y0 = rnd.uniform(780, 860); L = rnd.uniform(120, 280)
            pts = [(x + 14 * math.sin(t * 5 + k), y0 + L * t) for t in np.linspace(0, 1, 9)]
            c.drawPath(S.smooth(pts, False), S.P_ink(5.5, INK)); c.drawPath(S.smooth(pts, False), S.P_ink(2.6, "#3e6a54"))
            for t in np.linspace(.2, .9, 4):
                px, py = x + 14 * math.sin(t * 5 + k), y0 + L * t
                p, _, _ = leaf(px, py, 26, 13, 60 if int(t * 10) % 2 else 120)
                _p(c, p, "#3e6a54", ink=2)
        # a few pairs of glinting eyes in the dark (curious animals, not monsters)
        if eyes:
            for (x, y, s, gap) in ((235, 975, 1.5, 36), (690, 1050, 1.2, 30), (820, 930, 1.0, 24), (520, 905, .85, 20)):
                for side in (-1, 1):
                    ex = x + side * gap / 2
                    e = S.smooth([(ex - 9 * s, y), (ex, y - 5 * s), (ex + 9 * s, y), (ex, y + 4 * s)], k=.2)
                    c.drawPath(e, S.P_fill("#e8f27a")); c.drawPath(e, S.P_ink(1.6, INK))
                    c.drawRect(skia.Rect.MakeLTRB(ex - 1.4 * s, y - 4 * s, ex + 1.4 * s, y + 3.5 * s), S.P_fill(INK))
                    c.drawCircle(ex - 3 * s, y - 1.5 * s, 1.3 * s, S.P_fill("#ffffff"))
    pl.overlay(interior)

    def shore(c):
        # ferns on the shore line, fanned
        for k in range(10):
            x = rnd.uniform(-20, W + 20); y = WL - rnd.uniform(0, 30)
            for j in range(7):
                frond(c, x, y, -160 + j * 23 + rnd.uniform(-6, 6), rnd.uniform(70, 120), "#2e5a48", "#5e8a74", rnd, lw=2.4, droop=.25)
        # mangrove prop roots arching out of the water, and their dark reflections
        for k in range(7):
            x0 = 60 + k * 160 + rnd.uniform(-40, 40)
            for j in range(3):
                a0 = x0 + rnd.uniform(-90, 30); a1 = a0 + rnd.uniform(50, 150); h = rnd.uniform(40, 130)
                pts = [(a0, WL + 34), (a0 + (a1 - a0) * .15, WL - h * .8), ((a0 + a1) / 2, WL - h), (a1 - (a1 - a0) * .15, WL - h * .8), (a1, WL + 34)]
                dense = [(pts[0][0] + (pts[-1][0] - pts[0][0]) * t, WL + 34 - h * 4 * t * (1 - t) * (1 + .25 * math.sin(t * 9 + k)))
                         for t in np.linspace(0, 1, 9)]
                arch = tube(dense, 20, 12)
                _p(c, arch, "#4a4048", "#241e24", light, amt=6, ink=3.2)
                refl = [(x, 2 * (WL + 34) - y) for x, y in dense]
                c.drawPath(tube(refl, 18, 10), S.P_fill("#121a2a", 200))
        # the waterline: a dark band with a few cold ripples
        band = S.poly([(-20, WL + 26), (W + 20, WL + 26), (W + 20, WL + 44), (-20, WL + 44)])
        c.drawPath(band, S.P_fill("#101826", 200))
        for k in range(14):
            x = rnd.uniform(0, W); y = rnd.uniform(WL + 60, WL + 260); L = rnd.uniform(30, 90)
            c.drawLine(x, y, x + L, y, S.P_ink(3, "#7a86b8"))
    pl.overlay(shore)

    if prow:
        def front(c):
            # overhanging leaves from a branch that enters at the top-right edge (anchored, never floating)
            br = [(W + 40, 120), (W - 120, 170), (W - 260, 250), (W - 330, 330)]
            t = tube(br, 40, 16)
            _p(c, t, "#2a2226", "#141012", light, amt=8, ink=4)
            for k, (bx, by) in enumerate(((W - 80, 150), (W - 170, 200), (W - 250, 250), (W - 320, 320), (W - 140, 180))):
                for ang in (70 + k * 9, 110 + k * 7, 40):
                    p, base, tip = leaf(bx, by, rnd.uniform(150, 210), rnd.uniform(70, 95), ang)
                    _p(c, p, "#16302c", "#0c1a18", light, amt=14, ink=4)
                    c.drawLine(base[0], base[1], tip[0], tip[1], S.P_ink(2.6, "#3e6a62"))
                    rim = skia.Path(p); rim.offset(4, 5); d = skia.Op(p, rim, skia.PathOp.kDifference_PathOp)
                    if d:
                        c.drawPath(d, S.P_fill("#6e9aa8", 190))
            # the boat's prow coming up from the bottom: gunwales converging to the curled post, a lantern on it
            gl = [(-40, 1920), (180, 1760), (420, 1640), (520, 1600)]
            gr = [(1120, 1920), (900, 1770), (640, 1650), (560, 1600)]
            hull = S.smooth(gl + gr[::-1], k=.14)
            S.grad_fill(c, hull, (540, 1600), (540, 1920), ["#8a5a3a", "#3e2620"])
            inside = S.smooth([(40, 1920), (240, 1790), (450, 1670), (540, 1626), (630, 1676), (840, 1800), (1040, 1920)], k=.14)
            S.grad_fill(c, inside, (540, 1640), (540, 1920), ["#6a4430", "#2a1a16"])
            for k in range(1, 4):
                q = [(x + (540 - x) * .0, y + k * 40) for x, y in ((80, 1840), (300, 1730), (540, 1660), (780, 1740), (1000, 1850))]
                c.drawPath(S.smooth(q, False), S.P_ink(2.5, "#2a1814"))
            c.drawPath(hull, S.P_ink(5, INK))
            for g in (gl, gr):
                c.drawPath(S.smooth(g, False), S.P_ink(16, INK)); c.drawPath(S.smooth(g, False), S.P_ink(8, "#c8945e"))
            post = S.smooth([(540, 1640), (548, 1500), (590, 1440), (640, 1450), (630, 1494), (596, 1488)], False)
            c.drawPath(post, S.P_ink(26, INK)); c.drawPath(post, S.P_ink(15, "#e0a83a"))
            # the lantern: warm glass, a flat warm ring on the air (set atmosphere), hard-edged
            lx, ly = 600, 1520
            c.drawLine(596, 1488, lx, ly - 30, S.P_ink(3, INK))
            for r_, col_, a_ in ((150, "#ff9a20", 60), (104, "#ffb030", 96), (66, "#ffcc48", 140), (40, "#ffe27a", 190)):
                c.drawCircle(lx, ly, r_, S.P_fill(col_, a_))           # warm gold glow rings (flat, hard-edged), not grey
            lp = skia.Path(); lp.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(lx - 22, ly - 30, lx + 22, ly + 30), 8, 8))
            c.drawPath(lp, S.P_fill("#ffd87a"))
            fl_ = S.smooth([(lx, ly - 18), (lx + 9, ly + 2), (lx, ly + 14), (lx - 9, ly + 2)], k=.2)
            c.drawPath(fl_, S.P_fill("#ff9a20")); c.drawPath(lp, S.P_ink(4, INK))
            c.drawLine(lx - 22, ly - 34, lx + 22, ly - 34, S.P_ink(8, INK))
            # the oar crossing from the right edge into the water
            o = [(1120, 1580), (860, 1420)]
            c.drawLine(*o[0], *o[1], S.P_ink(26, INK)); c.drawLine(*o[0], *o[1], S.P_ink(16, "#a8784a"))
            bl = S.smooth([(880, 1430), (820, 1370), (760, 1345), (740, 1372), (800, 1410)], k=.15)
            _p(c, bl, "#b8885a", "#6a4430", light, amt=8, ink=4)
            for (x, y, L) in ((720, 1360, 60), (700, 1380, 40)):
                c.drawLine(x - L, y, x, y, S.P_ink(3, "#8a96c8"))
        pl.overlay(front)
    return pl
