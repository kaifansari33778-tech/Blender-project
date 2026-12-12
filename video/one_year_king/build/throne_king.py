"""throne_king.py - THE LOCKED THRONE-ROOM CAMERA of one_year_king (Artist A). Used for every king (G4, G8, G9, G10, G14, G18,
PAY and the sincere return): render the plate ONCE, then only the king, the sand level and the timekeeper change.

    pl = throne_plate()                    # cached ray-cast plate (stone hall, dawn light through tall back windows, shafts)
    throne_back(pl)                        # cloth of honour + the throne's back and seat   (behind the king)
    ... draw the king at KING_HEAD with KING_SCALE (pose "throne", full=True)
    throne_front(pl)                       # the throne's arms over his sides
    draw_year_glass(pl, level)             # the Year Glass on the platform, right of the throne
    ... the timekeeper at TK_HEAD with TK_SCALE (pose "keep"/"flip_a"/"flip_b"/"steady", mirror=True: the glass is to HIS left)

Everything is placed in metres in one world; the camera uses a shifted principal point (a shift lens) so the verticals of the
hall stay vertical while the platform sits in the middle third. Figures are cheated x2 against the architecture (storybook).
"""
import os, math
import numpy as np
import cv2
import skia
import sets_king as S
import cast_king as K
from sets_king import hexf, sstep, norm, Tracer, Plate, Cam, ink_from_ids, finish, seg_hits_cyl

HEAD_M = .246
CHEAT = 2.0
CAM = dict(pos=(0.32, 3.3, 33.0), yaw=1.5, pitch=0.0, f=1150, cy=760)
T = dict(W=12.0, back=52.0, Hc=26.0,
         dais=[(4.6, .3, 38.2), (4.0, .6, 38.75), (3.4, .9, 39.3)],           # (half width, top y, front z) of the three steps
         throne_z=41.0, top=.9,
         pillars=[(-6.0, 49.6), (6.0, 49.6)], pr=.66, cap_y=(13.4, 14.4), ledge=(14.4, 15.4),
         wins=[(-8.6, 2.4), (-4.1, 2.6), (4.1, 2.6), (8.6, 2.4)], win_y=(1.2, 10.2), rose=(0.0, 12.75, 1.6),
         canopy=dict(x=1.62, y1=6.2, z=42.3), glass_at=(2.25, 40.95), tk_at=(3.28, 40.35))
SUN = norm((-.30, .36, 1.0))
SKY_LO, SKY_HI = hexf("#ffe4b0"), hexf("#ffb88a")
AMB_LO, AMB_HI = hexf("#c8a6ac"), hexf("#a890b4")
SUN_COL = hexf("#ffd29a") * 1.3


def cam():
    c = CAM
    return Cam(c["pos"], yaw=c["yaw"], pitch=c["pitch"], f=c["f"], cy=c["cy"])


# ------------------------------------------------------------------------------------------------ apertures on the back wall
def back_window(x, y, soft=.03, lattice=False):
    """1 inside the tall lancet windows of the back wall (arched tops, mullion + transoms), 0 on stone"""
    out = np.zeros_like(x)
    y0, y1 = T["win_y"]
    for (xc, w) in T["wins"]:
        w2 = w / 2
        dx = w2 - np.abs(x - xc)
        arch = w2 - np.sqrt((x - xc) ** 2 + (y - y1) ** 2)
        d = np.where(y > y1, arch, np.minimum(dx, y - y0))
        bars = np.minimum(np.abs(x - xc) - .06, np.minimum(np.abs(y - (y0 + (y1 - y0) * .5)) - .06, np.abs(y - (y0 + (y1 - y0) * .2)) - .05))
        d = np.minimum(d, bars)
        if lattice:                                             # leaded diamond panes (only on the glass we look at)
            u = (x - xc) / .42 + (y - y0) / .62; v = (x - xc) / .42 - (y - y0) / .62
            lat = np.minimum(np.abs(u - np.round(u)), np.abs(v - np.round(v))) * .36 - .014
            d = np.minimum(d, lat)
        out = np.maximum(out, sstep(-soft, soft, d))
    return out


def rose_window(x, y):
    xc, yc, R = T["rose"]
    dx, dy = x - xc, y - yc
    r = np.sqrt(dx * dx + dy * dy); a = np.arctan2(dy, dx)
    glass = (r < R) & (r > .32)
    spokes = np.abs(np.sin(a * 8)) * r < .09
    ring = np.abs(r - R * .58) < .07
    petals = (np.abs(r - R * .8 - .12 * np.cos(a * 16)) < .045)
    return (glass & ~spokes & ~ring & ~petals).astype(np.float32), (r < R + .28), (r < R + .28) & (r > R + .02)


def occluders():
    """boxes that cast shadows but are drawn as overlays: the throne, the cloth of honour, the Year Glass"""
    tz = T["throne_z"]; cz = T["canopy"]["z"]; gx, gz = T["glass_at"]; top = T["top"]
    return [((-1.35, top, tz - .5), (1.35, 5.35, tz + .55)),
            ((-T["canopy"]["x"], top, cz - .1), (T["canopy"]["x"], T["canopy"]["y1"], cz + .1)),
            ((gx - .42, top, gz - .3), (gx + .42, 5.3, gz + .3)),
            ((gx - .1, top, gz - .1), (gx + .1, 5.6, gz + .1))]


def seg_box(P, L, b0, b1, tmax):
    """per pixel: does the segment P + s L (0 < s < tmax) cross the box?"""
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = 1.0 / np.where(np.abs(L) < 1e-9, 1e-9, L)
    t0 = (np.asarray(b0, np.float32)[None, None, :] - P) * inv[None, None, :]
    t1 = (np.asarray(b1, np.float32)[None, None, :] - P) * inv[None, None, :]
    tn = np.minimum(t0, t1).max(2); tf = np.maximum(t0, t1).min(2)
    return (tn <= tf) & (tf > 0) & (tn < tmax)


def sun_lit(P, with_occ=True):
    """1 where the point sees the sun through a back window (soft-edged by .04 m), with pillar and occluder shadows"""
    sun = SUN.astype(np.float32)
    with np.errstate(divide="ignore", invalid="ignore"):
        tw = (T["back"] - P[..., 2]) / sun[2]
    hx = P[..., 0] + sun[0] * tw; hy = P[..., 1] + sun[1] * tw
    lit = back_window(hx, hy, soft=.05) * (tw > .02)
    for (px, pz) in T["pillars"]:
        lit = lit * ~seg_hits_cyl(P, sun, px, pz, T["pr"], tw)
    if with_occ:
        for b0, b1 in occluders():
            lit = lit * ~seg_box(P, sun, b0, b1, tw)
    return lit.astype(np.float32)


# ------------------------------------------------------------------------------------------------ the plate
def throne_plate(ss=2):
    cm = cam()
    D = cm.rays(ss)
    tr = Tracer(cm.pos, D)
    Wd, Bz, Hc = T["W"], T["back"], T["Hc"]
    FLOOR, CEIL, LW, RW, BACK = 1, 2, 3, 4, 5
    tr.plane(FLOOR, 1, 0.0, (0, 1, 0)); tr.plane(CEIL, 1, Hc, (0, -1, 0))
    tr.plane(LW, 0, -Wd, (1, 0, 0)); tr.plane(RW, 0, Wd, (-1, 0, 0)); tr.plane(BACK, 2, Bz, (0, 0, -1))
    for i, (hw, ty, fz) in enumerate(T["dais"]):
        tr.box(60 + i, (-hw, 0, fz), (hw, ty, Bz))
    k = 20
    for (px, pz) in T["pillars"]:
        tr.cyl(k, px, pz, T["pr"], 0, T["cap_y"][0])
        tr.box(k + 1, (px - .95, 0, pz - .95), (px + .95, .7, pz + .95))                      # plinth
        tr.box(k + 2, (px - .92, T["cap_y"][0], pz - .92), (px + .92, T["cap_y"][1], pz + .92))  # capital
        k += 3
    tr.box(40, (-Wd, T["ledge"][0], Bz - 2.6), (Wd, T["ledge"][1], Bz))                        # the gallery ledge on the pillars
    P = tr.point(); N = tr.N; ID = tr.ID.copy()
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    print("  traced", flush=True)
    lit = sun_lit(P)
    lam = np.clip((N * SUN.astype(np.float32)).sum(2), 0, 1)
    lam = np.clip(lam * 1.6 + .15, 0, 1) * (lam > 0)
    sunlight = lit * lam
    print("  sun", flush=True)
    # ---- albedo
    alb = np.zeros(P.shape, np.float32)
    fl = ID == FLOOR
    tile = 1.5
    chk = ((np.floor(x / tile) + np.floor(z / tile)) % 2).astype(np.float32)
    alb[fl] = (hexf("#f2dfbe") * (1 - chk[..., None]) + hexf("#b85a4a") * chk[..., None])[fl]
    carpet = fl & (np.abs(x) < 1.3) & (z < T["dais"][0][2] + .01)
    border = carpet & (np.abs(x) > 1.08)
    alb[carpet] = hexf("#a41e32"); alb[border] = hexf("#e8b03c")
    # stone: ashlar blocks with ink seams and a slight per-block tint (back wall, side walls)
    stone = hexf("#e2c6a0")
    wall = (ID == BACK) | (ID == LW) | (ID == RW)
    u = np.where(ID == BACK, x, z); course = np.floor(y / .64)
    off = (course % 2) * .62
    bi = np.floor((u + off) / 1.24)
    h = np.sin(bi * 12.9898 + course * 78.233) * 43758.5453; h = (h - np.floor(h)) - .5
    alb[wall] = (stone * (1 + .09 * h[..., None]))[wall]
    # risers and tops of the dais: warm red stone, gold nosing on each step, the carpet runs up the middle
    for i in range(3):
        m = ID == 60 + i
        alb[m] = hexf("#c4705a")
        top_face = m & (N[..., 1] > .5)
        alb[top_face] = hexf("#d89a78")
        nose = m & (N[..., 2] < -.5) & (y > T["dais"][i][1] - .07)
        alb[nose] = hexf("#f0bc4a")
        run = m & (np.abs(x) < 1.3)
        alb[run & ~nose] = hexf("#a41e32")
    for j in range(len(T["pillars"])):
        alb[ID == 20 + 3 * j] = hexf("#f0dcbc"); alb[ID == 21 + 3 * j] = hexf("#d4b28a"); alb[ID == 22 + 3 * j] = hexf("#f0c050")
    alb[ID == 40] = hexf("#dcb88a")
    alb[ID == CEIL] = hexf("#c89a80")
    # ---- ambient + sun
    hgt = np.clip(y / 16, 0, 1)[..., None]
    amb = AMB_LO * (1 - hgt) + AMB_HI * hgt
    ao = np.ones(y.shape, np.float32)
    ao *= 1 - .4 * np.exp(-np.maximum(T["dais"][0][2] - z, 0) / .5) * fl * (z < T["dais"][0][2])
    for i, (hw, ty, fz) in enumerate(T["dais"][1:]):
        m = (ID == 60 + i) & (N[..., 1] > .5)
        ao *= 1 - .35 * np.exp(-np.maximum(fz - z, 0) / .3) * m
    for (px, pz) in T["pillars"]:
        dd = np.sqrt((x - px) ** 2 + (z - pz) ** 2) - .95
        ao *= 1 - .3 * np.exp(-np.maximum(dd, 0) / .6) * ((ID == 60) | (ID == 61) | (ID == 62) | fl)
    ao *= 1 - .3 * np.exp(-np.maximum(y - .9, 0) / 1.2) * (ID == BACK)
    shade_k = N[..., 1:2] * .2 + .8
    col = alb * amb * shade_k * ao[..., None]
    low = np.exp(-np.clip(y, 0, None) / 3.0)[..., None] * (ID == BACK)[..., None]      # warm bounce from the lit floor
    col += alb * hexf("#e09060") * low * .3
    col += alb * SUN_COL * sunlight[..., None]
    edge = lit * (1 - lit) * 4 * lam
    col += SUN_COL * edge[..., None] * .16
    # stone seams (thin ink lines, fainter with distance) on the walls
    yy = y / .64; uu = (u + off) / 1.24
    seam = wall & ((np.abs(yy - np.round(yy)) * .64 < .022) | (np.abs(uu - np.round(uu)) * 1.24 < .022))
    col[seam] = col[seam] * .55 + S.INK * .45
    # ---- the windows (glowing glass, leaded) and the rose window
    bk = ID == BACK
    g = back_window(x, y, soft=.008, lattice=True) * bk
    gfull = back_window(x, y, soft=.008) * bk
    vy = np.clip((y - T["win_y"][0]) / (T["win_y"][1] + 1 - T["win_y"][0]), 0, 1)[..., None]
    sky = SKY_LO * (1 - vy) + SKY_HI * vy
    sky = sky + (np.exp(-((x - 4.0 * np.sign(x)) ** 2) / .4)[..., None]) * .0
    col = col * (1 - g[..., None]) + sky * g[..., None]
    lead = (gfull - g).clip(0, 1) * bk
    col = col * (1 - lead[..., None]) + (S.INK * .9 + hexf("#6a4030") * .1) * lead[..., None]
    ID[gfull > .5] = 8
    rg, rdisc, rrim = rose_window(x, y)
    rg = rg * bk; rdisc = rdisc & bk; rrim = rrim & bk
    col[rdisc] = (S.INK * .85 + hexf("#5a3040") * .15)
    r_ = np.sqrt((x - T["rose"][0]) ** 2 + (y - T["rose"][1]) ** 2) / T["rose"][2]
    a_ = np.arctan2(y - T["rose"][1], x - T["rose"][0])
    petal = (np.floor((a_ + math.pi) / (2 * math.pi) * 8) % 2)[..., None]
    rose_col = np.where(r_[..., None] < .58, hexf("#ffd890"), np.where(petal > .5, hexf("#ff9a7a"), hexf("#ffc07a")))
    col = col * (1 - rg[..., None]) + rose_col * rg[..., None]
    col[rrim] = hexf("#e8b448") * .9
    ID[rdisc] = 9
    # ---- the polished floor mirrors the windows
    Rd = D.copy(); Rd[..., 1] *= -1
    with np.errstate(divide="ignore", invalid="ignore"):
        tb = (Bz - z) / Rd[..., 2]
    ry = y + Rd[..., 1] * tb; rx = x + Rd[..., 0] * tb
    refl = back_window(rx, ry, soft=.1) * (tb > 0) * fl * np.exp(-np.clip(tb, 0, 60) / 14.0) * (~carpet)
    col += SKY_LO * refl[..., None] * .32
    print("  shaded", flush=True)
    # ---- light shafts in the air: in-scatter marched at quarter resolution, then cut into two flat cel bands
    shafts = shaft_density(cm, tr.T, ss)
    band = (shafts > .22).astype(np.float32) * .45 + (shafts > .7).astype(np.float32) * .55
    band = cv2.GaussianBlur(band, (0, 0), 1.2 * ss)              # anti-alias the band edge only (a 1-2 px edge, not a haze)
    band = np.clip((band - .5) * 3 + .5, 0, 1) * .0 + np.clip(band, 0, 1)
    col = 1 - (1 - col) * (1 - (hexf("#ffd8a0") * .5)[None, None, :] * band[..., None])
    print("  shafts", flush=True)
    ink = ink_from_ids(ID, tr.T, thick_near=8, thick_far=6, split=14.0)
    rgb, dep = finish(col, ink, ss, tr.T)
    pl = Plate(rgb, dep, cm)
    return pl


def shaft_density(cm, Tss, ss, steps=40, q=4):
    """fraction of each view ray (up to its hit) that runs through sunlit air, normalised; computed at 1/q resolution"""
    w, h = cm.w // q, cm.h // q
    c2 = Cam(cm.pos, yaw=CAM["yaw"], pitch=CAM["pitch"], f=cm.f / q, cx=cm.cx / q, cy=cm.cy / q, w=w, h=h)
    D = c2.rays(1)
    Tq = cv2.resize(np.where(np.isfinite(Tss), Tss, 80).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
    Tq = np.minimum(Tq, 40.0)
    acc = np.zeros((h, w), np.float32)
    O = np.asarray(cm.pos, np.float32)
    for i in range(steps):
        t = Tq * (i + .5) / steps
        P = O[None, None, :] + D * t[..., None]
        lit = sun_lit(P, with_occ=True) * (P[..., 1] < 13.5) * (P[..., 2] > 43.5)
        acc += lit * (Tq / steps)
    dens = acc / 3.0
    return cv2.resize(dens, (cm.w * ss, cm.h * ss), interpolation=cv2.INTER_LINEAR)


# ------------------------------------------------------------------------------------------------ vector dressing
def P_(cm, X, Y, Z):
    p = cm.project((X, Y, Z)); return p[0], p[1]


def banners(pl):
    """long red banners hung on the pillars' fronts from the capitals, swallow-tailed, a gold crown on each, gold rod"""
    cm = pl.cam
    for (px, pz) in T["pillars"]:
        zf = pz - T["pr"] - .06
        top, bot, hw = 12.9, 4.8, .78
        d = cm.dist((px, 8, zf))
        def bd(c, px=px, zf=zf):
            pts = [P_(cm, px - hw, top, zf), P_(cm, px + hw, top, zf), P_(cm, px + hw, bot, zf), P_(cm, px, bot + .9, zf), P_(cm, px - hw, bot, zf)]
            path = S.poly(pts)
            S.grad_fill(c, path, pts[0], (pts[0][0], pts[2][1]), ["#c8283c", "#9a1832"])
            c.save(); c.clipPath(path, doAntiAlias=True)
            for j in (-1, 1):                                 # gold border stripes
                a = P_(cm, px + j * (hw - .16), top, zf); b = P_(cm, px + j * (hw - .16), bot - .2, zf)
                c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(5, "#e8b03c"))
            for j in (-1, 1):                                 # two hard folds
                a = P_(cm, px + j * .3, top - .3, zf); b = P_(cm, px + j * .34, bot + .4, zf)
                c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(3, "#7a1028"))
            c.restore()
            cx_, cy_ = P_(cm, px, 9.2, zf); s_ = cm.scale_at((px, 9.2, zf), 1.0)
            cr = S.poly([(cx_ - .42 * s_, cy_ + .26 * s_), (cx_ - .42 * s_, cy_ - .22 * s_), (cx_ - .2 * s_, cy_), (cx_, cy_ - .34 * s_),
                         (cx_ + .2 * s_, cy_), (cx_ + .42 * s_, cy_ - .22 * s_), (cx_ + .42 * s_, cy_ + .26 * s_)])
            c.drawPath(cr, S.P_fill("#f3c13c")); c.drawPath(cr, S.P_ink(3.5))
            c.drawPath(path, S.P_ink(5))
            a = P_(cm, px - hw - .3, top + .12, zf); b = P_(cm, px + hw + .3, top + .12, zf)
            c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(12)); c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(6, "#e8b03c"))
            for e in (a, b):
                q = skia.Path(); q.addCircle(e[0], e[1], 8); S.cel_shape(c, q, "#f3c13c", "#b8661c", amt=3, ink=3)
        pl.overlay(bd, depth=d - 1.0)


def chandeliers(pl):
    """two iron-and-gold candle rings hung high between the camera and the pillars (they frame the top, never the faces)"""
    cm = pl.cam
    for (X, Y, Z) in ((-3.6, 10.6, 44.0), (4.6, 10.9, 45.0)):
        p = cm.project((X, Y, Z)); s_ = cm.scale_at((X, Y, Z), 1.0)
        top = cm.project((X, 20, Z))
        def cd(c, p=p, s_=s_, top=top):
            c.drawLine(top[0], top[1], p[0], p[1] - .3 * s_, S.P_ink(max(2.0, s_ * .04)))
            ring = skia.Path(); ring.addOval(skia.Rect.MakeXYWH(p[0] - 1.3 * s_, p[1] - .2 * s_, 2.6 * s_, .4 * s_))
            c.drawPath(ring, S.P_ink(max(5.0, s_ * .2))); c.drawPath(ring, S.P_ink(max(2.5, s_ * .1), "#e8b03c"))
            for i in range(8):
                a = 2 * math.pi * i / 8
                q = (p[0] + 1.3 * s_ * math.cos(a), p[1] + .2 * s_ * math.sin(a))
                cnd = skia.Path(); cnd.addRect(skia.Rect.MakeXYWH(q[0] - .06 * s_, q[1] - .4 * s_, .12 * s_, .4 * s_))
                c.drawPath(cnd, S.P_fill("#f6efe0")); c.drawPath(cnd, S.P_ink(2))
                fl_ = S.smooth([(q[0], q[1] - .7 * s_), (q[0] + .08 * s_, q[1] - .5 * s_), (q[0], q[1] - .42 * s_), (q[0] - .08 * s_, q[1] - .5 * s_)], k=.2)
                c.drawPath(fl_, S.P_fill("#ffd25a")); c.drawPath(fl_, S.P_ink(1.6))
        pl.overlay(cd, depth=cm.dist((X, Y, Z)) - 1.5)


def throne_back(pl):
    """the cloth of honour behind the throne (red, gold fringe, a crowned valance) and the throne's tall gilded back and seat"""
    cm = pl.cam
    cx, cy1, cz = T["canopy"]["x"], T["canopy"]["y1"], T["canopy"]["z"]
    top = T["top"]; tz = T["throne_z"]
    s1 = cm.scale_at((0, 3, cz), 1.0)
    def cloth(c):
        a, b = P_(cm, -cx, cy1, cz), P_(cm, cx, cy1, cz)
        bl, br = P_(cm, -cx, top, cz), P_(cm, cx, top, cz)
        path = S.poly([a, b, br, bl])
        S.grad_fill(c, path, a, (a[0], bl[1]), ["#b8203a", "#8e1430"])
        c.save(); c.clipPath(path, doAntiAlias=True)
        for j in range(-3, 4):                                    # the cloth's vertical folds: hard dark stripes
            p0 = P_(cm, j * .46, cy1 - .4, cz); p1 = P_(cm, j * .46 + .04, top, cz)
            c.drawLine(p0[0], p0[1], p1[0], p1[1], S.P_ink(max(3, s1 * .05), "#6e0e26"))
        # a pattern of small gold crowns (fleur dots)
        for iy in range(5):
            for ix in range(-2, 3):
                q = P_(cm, ix * .62 + (iy % 2) * .31, top + .9 + iy * 1.0, cz)
                c.drawCircle(q[0], q[1], max(2.5, s1 * .045), S.P_fill("#e8b03c"))
        c.restore()
        c.drawPath(path, S.P_ink(5))
        # valance: a scalloped gold-fringed pelmet with a crown in the middle
        vt, vb = cy1 + .5, cy1 - .55
        pts = [P_(cm, -cx - .25, vt, cz - .15), P_(cm, cx + .25, vt, cz - .15)]
        n = 7
        for i in range(n, -1, -1):
            xx = -cx - .25 + (2 * cx + .5) * i / n
            pts.append(P_(cm, xx, vb + (.0 if i % 1 == 0 else 0), cz - .15))
            if i > 0:
                xm = xx - (2 * cx + .5) / n / 2
                pts.append(P_(cm, xm, vb - .32, cz - .15))
        val = S.smooth(pts, k=.08)
        S.cel_shape(c, val, "#c8283c", "#7a1028", light=(.3, -.95), amt=s1 * .18, ink=5)
        fr = S.poly([P_(cm, -cx - .25, vt, cz - .16), P_(cm, cx + .25, vt, cz - .16), P_(cm, cx + .25, vt - .16, cz - .16), P_(cm, -cx - .25, vt - .16, cz - .16)])
        c.drawPath(fr, S.P_fill("#f0bc4a")); c.drawPath(fr, S.P_ink(4))
        q0 = P_(cm, 0, vt - .25, cz - .17); s_ = s1
        cr = S.poly([(q0[0] - .36 * s_, q0[1] + .3 * s_), (q0[0] - .4 * s_, q0[1] - .2 * s_), (q0[0] - .18 * s_, q0[1] + .02 * s_), (q0[0], q0[1] - .34 * s_),
                     (q0[0] + .18 * s_, q0[1] + .02 * s_), (q0[0] + .4 * s_, q0[1] - .2 * s_), (q0[0] + .36 * s_, q0[1] + .3 * s_)])
        S.cel_shape(c, cr, "#f3c13c", "#b8661c", light=(.3, -.95), amt=s_ * .08, ink=4, gloss=1)
        # gold rod and finials, the cloth hangs from it
        a2, b2 = P_(cm, -cx - .45, vt + .12, cz - .18), P_(cm, cx + .45, vt + .12, cz - .18)
        c.drawLine(a2[0], a2[1], b2[0], b2[1], S.P_ink(14)); c.drawLine(a2[0], a2[1], b2[0], b2[1], S.P_ink(8, "#e8b03c"))
        for e in (a2, b2):
            q = skia.Path(); q.addCircle(e[0], e[1], 13); S.cel_shape(c, q, "#f3c13c", "#b8661c", amt=5, ink=4, gloss=1)
    pl.overlay(cloth, depth=cm.dist((0, 3, cz)) - .4)
    # the throne: a tall gilded back with an arched top and a crest, a red velvet panel, the seat cushion, a gold base
    s_ = cm.scale_at((0, 2, tz), 1.0)
    def throne(c):
        zb = tz + .5
        L_ = [P_(cm, -1.25, top, zb), P_(cm, -1.25, 4.1, zb)]
        arch = [P_(cm, -1.25 + 2.5 * (i / 16), 4.1 + .95 * math.sin(math.pi * i / 16), zb) for i in range(17)]
        back = S.smooth(L_ + arch + [P_(cm, 1.25, top, zb)], k=.06)
        S.cel_shape(c, back, "#eab23e", "#a8661e", light=(.3, -.95), amt=s_ * .2, ink=5.5, gloss=.6)
        inner = S.smooth([P_(cm, -.92, 1.9, zb - .02), P_(cm, -.92, 4.0, zb - .02)] +
                         [P_(cm, -.92 + 1.84 * (i / 12), 4.0 + .62 * math.sin(math.pi * i / 12), zb - .02) for i in range(13)] +
                         [P_(cm, .92, 1.9, zb - .02)], k=.06)
        S.cel_shape(c, inner, "#b01e36", "#6e0e26", light=(.3, -.95), amt=s_ * .16, ink=4)
        for (xx, yy) in ((-.6, 2.4), (.6, 2.4), (0, 3.2), (-.6, 4.0), (.6, 4.0)):    # small gold studs on the velvet
            q = P_(cm, xx, yy, zb - .03); c.drawCircle(q[0], q[1], max(3, s_ * .05), S.P_fill("#f3c13c"))
        cp = P_(cm, 0, 5.25, zb - .04)                                            # crest: a gold sunburst disc with a red jewel
        ray = skia.Path()
        for i in range(12):
            a = 2 * math.pi * i / 12
            ray.moveTo(cp[0], cp[1]); ray.lineTo(cp[0] + math.cos(a - .12) * .62 * s_, cp[1] + math.sin(a - .12) * .62 * s_)
            ray.lineTo(cp[0] + math.cos(a + .12) * .62 * s_, cp[1] + math.sin(a + .12) * .62 * s_); ray.close()
        S.cel_shape(c, ray, "#f3c13c", "#b8661c", amt=s_ * .05, ink=3.5)
        q = skia.Path(); q.addCircle(cp[0], cp[1], .34 * s_)
        S.cel_shape(c, q, "#f3c13c", "#b8661c", light=(.3, -.95), amt=s_ * .1, ink=4, gloss=1)
        q = skia.Path(); q.addCircle(cp[0], cp[1], .15 * s_)
        S.cel_shape(c, q, "#d8223a", "#7a1020", amt=s_ * .05, ink=3, gloss=1)
        # seat: the cushion slab and the gold apron under it
        sa = [P_(cm, -1.18, 1.62, tz - .45), P_(cm, 1.18, 1.62, tz - .45), P_(cm, 1.18, 1.2, tz - .45), P_(cm, -1.18, 1.2, tz - .45)]
        base = S.poly([P_(cm, -1.3, 1.25, tz - .5), P_(cm, 1.3, 1.25, tz - .5), P_(cm, 1.3, top, tz - .5), P_(cm, -1.3, top, tz - .5)])
        S.cel_shape(c, base, "#e0a836", "#9a6420", light=(.3, -.95), amt=s_ * .12, ink=5)
        for j in (-1, 0, 1):                                           # carved panels on the base
            pp = S.poly([P_(cm, j * .8 - .3, 1.1, tz - .52), P_(cm, j * .8 + .3, 1.1, tz - .52), P_(cm, j * .8 + .3, top + .12, tz - .52),
                         P_(cm, j * .8 - .3, top + .12, tz - .52)])
            c.drawPath(pp, S.P_fill("#c88a2c")); c.drawPath(pp, S.P_ink(3))
        cush = S.smooth(sa, k=.12)
        S.cel_shape(c, cush, "#c8283c", "#7a1028", light=(.3, -.95), amt=s_ * .1, ink=5, gloss=.6)
    pl.overlay(throne, depth=cm.dist((0, 2, tz)) - 1.0)


def throne_front(pl):
    """the throne's arms, drawn OVER the seated king: gold arm rests with lion-ball finials"""
    cm = pl.cam; tz = T["throne_z"]
    s_ = cm.scale_at((0, 2, tz), 1.0)
    def arms(c):
        for sx in (-1, 1):
            x0 = sx * 1.2
            post = S.poly([P_(cm, x0 - .14, 2.55, tz - .45), P_(cm, x0 + .14, 2.55, tz - .45), P_(cm, x0 + .14, 1.25, tz - .45), P_(cm, x0 - .14, 1.25, tz - .45)])
            S.cel_shape(c, post, "#e8b03c", "#9a6420", light=(.3, -.95), amt=s_ * .07, ink=4.5)
            rest = S.poly([P_(cm, x0 - .18, 2.68, tz - .45), P_(cm, x0 + .18, 2.68, tz - .45), P_(cm, x0 + .18, 2.5, tz - .45), P_(cm, x0 - .18, 2.5, tz - .45)])
            S.cel_shape(c, rest, "#f0bc4a", "#9a6420", light=(.3, -.95), amt=s_ * .05, ink=4.5)
            k = P_(cm, x0, 2.86, tz - .45)
            q = skia.Path(); q.addCircle(k[0], k[1], .24 * s_)
            S.cel_shape(c, q, "#f3c13c", "#b8661c", light=(.3, -.95), amt=s_ * .08, ink=4.5, gloss=1)
    pl.overlay(arms)


def figure_light(pl):
    """the cast light for this room: the sun is behind the throne, high: key from above, a hard warm rim"""
    d = np.asarray(SUN, float); cm = pl.cam
    K.set_light(float(d @ cm.right) * .6 + .25, -1.0, "#ffe2b0")


def king_place(pl):
    """head point and cast scale for the seated king (pose 'throne', full=True)"""
    cm = pl.cam
    hy = T["top"] + 590 * HEAD_M * CHEAT / 100.0
    x, y, z = cm.project((0.0, hy, T["throne_z"] - .3))
    return x, y, HEAD_M * CHEAT * cm.f / z / 100.0


def tk_place(pl):
    cm = pl.cam
    X, Z = T["tk_at"]
    hy = T["top"] + 590 * HEAD_M * CHEAT * .88 / 100.0
    x, y, z = cm.project((X, hy, Z))
    return x, y, HEAD_M * CHEAT * .88 * cm.f / z / 100.0


def glass_place(pl):
    cm = pl.cam
    X, Z = T["glass_at"]
    x, y, z = cm.project((X, T["top"], Z))
    return x, y, HEAD_M * CHEAT * cm.f / z / 100.0 * .92


def draw_year_glass(pl, level, tilt=0.0, bottom=None):
    x, y, s = glass_place(pl)
    def g(c):
        sh = K.smooth([(x - 170 * s, y + 4), (x + 160 * s, y + 4), (x + 210 * s, y + 70 * s), (x - 120 * s, y + 70 * s)], k=.1)
        c.drawPath(sh, S.P_fill("#5a3040", 70))                       # its shadow falls toward us (the sun is behind)
        K.draw_glass(c, x, y, s, level=level, tilt=tilt, bottom=bottom, step=True)
    pl.overlay(g)
    return x, y, s


def contact_shadow(pl, x, y, s, w=150):
    def f(c):
        q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(x - w * s, y - 14 * s, x + w * s, y + 40 * s))
        c.drawPath(q, S.P_fill("#5a3040", 80))
    pl.overlay(f)
