"""Shots 1-12: the hook, Olympus, Cupid's two arrows."""
import math
import numpy as np, cv2
from engine import *
from shotreg import make

SHOTS, shot = make()
import os


def bgp(name, fallback, blur=0):
    p = f'v3/{name}.png'
    return img_(p if os.path.exists(p) else fallback, blur)


VP = (803, 850)                         # where the forest path vanishes (v2/bg_forest.png)
D_FRONT = dict(
    bones={'head': ((690, 960), ((680, 620), 390, 410)), 'fistL': ((520, 1000), ((430, 1080), 180, 180)),
           'fistR': ((1150, 1000), ((1290, 1180), 170, 190)), 'foot': ((900, 1850), ((980, 2230), 270, 310))},
    waves=[('hairL', [(100, 500), (420, 500), (420, 1300), (100, 1300)], 500, 'y', 400),
           ('hairR', [(960, 500), (1300, 500), (1300, 1000), (960, 1000)], 500, 'y', 400)],
    scales={'mouth': ((690, 800), 150, 120)})


@shot(1, 0, 1500)
def s01_running(f, n, C):
    """Hook: she sprints straight at the camera down the forest path."""
    R = rig('d_front', **D_FRONT)
    img = view(img_('v2/bg_forest.png'), 1.12 - 0.10 * ease(f / n), 0.62, 0.47).copy()
    d = 2.5 - 1.35 * (f / n) ** 0.85
    fx_, fy_, s = VP[0] + (520 - VP[0]) / d, VP[1] + (1830 - VP[1]) / d, 0.74 / d
    w = 2 * math.pi * f / 22
    sn = math.sin(w)
    lay = R.pose({'head': 3.5 * math.sin(2 * w), 'fistL': 11 * sn, 'fistR': -11 * sn, 'foot': -7 * sn},
                 {'hairL': (14, 2 * w, 320), 'hairR': (14, 2 * w + 1, 320)},
                 {'mouth': (1.0, 0.9 + 0.12 * math.sin(2 * w))})
    fxl = FX()
    for k in range(0, 14):                                      # dust thrown up behind her, left on the path
        f0 = k * 11
        if f < f0:
            break
        d0 = 2.5 - 1.35 * (f0 / n) ** 0.85
        x0, y0, s0 = VP[0] + (520 - VP[0]) / d0, VP[1] + (1830 - VP[1]) / d0, 0.74 / d0
        fxl.dust(f - f0, x0 + (50 if k % 2 else -50) * s0, y0 - 30 * s0, size=120 * s0, life=28, drift=(0, -30 * s0), color=(200, 170, 124))
    img = fx_over(img, fxl.done())
    bob = -abs(sn) * 34 * s
    shadow(img, fx_, fy_ + 6, 760 * s, 0.38)
    put(img, lay, fx_ + 14 * s * sn, fy_ + (SH - 2516) * s + bob, s, rot=2.2 * sn)
    fxt = FX()
    hx, hy = fx_ - SW * s / 2 + 680 * s, fy_ + (SH - 2516) * s + bob - (SH - 640) * s
    for k in range(12):                                         # tears flying off behind her
        side = -1 if k % 2 else 1
        fxt.drop(f - 3 - k * 10, hx + side * 300 * s, hy + 40 * s, size=34 * s + 8, life=20, vx=side * 9 * s * 2, vy=-9, g=0.9)
    for i in range(6):
        fxt.leaf(f + 40 - i * 17, 150 + i * 170 % 900, -40, -1 + (i % 3), 8 + i % 3, size=26 + i * 3 % 12, life=150, spin=3 + i, g=0.02, seed=i * 2.1,
                 color=(196, 150, 60) if i % 2 else (120, 160, 70))
    return fx_over(img, fxt.done()), 1.0


D_LEAVES = dict(
    bones={'handL': ((110, 1850), ((150, 1300), 160, 250)), 'handR': ((1430, 1850), ((1380, 1280), 160, 250)),
           'crown': ((765, 1000), ((765, 600), 800, 430))},
    scales={'eyeL': ((624, 1365), 95, 95), 'eyeR': ((915, 1365), 95, 95), 'mouth': ((765, 1560), 130, 95), 'crown': ((765, 640), 800, 420)})


@shot(3, 14, 1640)
def s03_leaves(f, n, C):
    """Tight on her face; on 'bursts' the camera snaps back and the crown of leaves explodes out."""
    R = rig('d_leaves', **D_LEAVES)
    kb = C.h(17)
    img = view(img_('v2/bg_forest.png', 10), 1.5, 0.5, 0.42).copy()
    pop = step(f - kb, 12, 2.4)
    tremble = (1 - min(1, pop)) * 1.5 * math.sin(f * 1.9)
    lay = R.pose({'handL': 5 * math.sin(2 * math.pi * f / 16) + tremble, 'handR': -5 * math.sin(2 * math.pi * f / 16) - tremble,
                  'crown': 2.2 * math.sin(2 * math.pi * f / 48) + damp(f - kb, 4, 14)},
                 None,
                 {'eyeL': (1, 1 + 0.10 * pop), 'eyeR': (1, 1 + 0.10 * pop), 'mouth': (1, 1 + 0.25 * pop + 0.05 * math.sin(f * 0.6)),
                  'crown': (0.86 + 0.14 * pop, 0.80 + 0.20 * pop)})
    s = 0.66
    cx, by = 540, 1950
    put(img, lay, cx + tremble * 2, by, (s, s * breathe(f, 40, 0.012)))
    fxl = FX()
    ox, oy = scr(cx, by, s, (765, 700))
    for i in range(26):                                         # leaves blasting out of the new crown
        ang = math.radians(-175 + i * 6.8 + (9 if i % 2 else -9))
        sp = 15 + (i * 37 % 11)
        fxl.leaf(f - kb - (i % 4), ox + 300 * math.cos(ang), oy + 160 * math.sin(ang), sp * math.cos(ang), sp * math.sin(ang) - 3,
                 size=34 + (i * 13 % 22), life=60, spin=6 + i % 9, seed=i * 1.3, g=0.30,
                 color=(86, 140, 58) if i % 3 else (140, 176, 70))
    fxl.shock_lines(f - kb, ox, oy - 60, r=420, life=12, n=7, ang0=-180)
    img = fx_over(img, fxl.done())
    # camera: starts close on the terrified face, whips out on the burst
    z = 1.75 - 0.75 * min(1.0, pop) - 0.08 * max(0.0, pop - 1)
    fy_face = scr(cx, by, s, (765, 1430))[1]
    return cam(img, z, 0, (H / 2 - fy_face) * (z - 1)), 1.0


A_HIT = dict(
    bones={'head': ((760, 1400), ((735, 950), 430, 450)), 'armL': ((260, 1650), ((150, 1900), 210, 180)),
           'armR': ((1230, 1700), ((1370, 1870), 210, 180))},
    scales={'eyeL': ((660, 1035), 60, 70), 'eyeR': ((945, 1020), 60, 70), 'mouth': ((825, 1200), 70, 70)})


@shot(8, 40, 1640)
def s08_gold_arrow(f, n, C):
    R = rig('a_hit', **A_HIT)
    HIT = max(6, C.h(41) + 4)
    img = view(bgp('bg_olympus', 'v3/bg_sky.png', 8), 1.35, 0.5, 0.5).copy()
    j = damp(f - HIT, 1.0, 16, 0.10)
    lay = R.pose({'head': 3 + 9 * j, 'armL': -14 * j - 3 * math.sin(f * 0.2), 'armR': 14 * j + 3 * math.sin(f * 0.2)}, None,
                 {'eyeL': (1, 1 + 0.25 * bump(f - HIT, 1, 20)), 'eyeR': (1, 1 + 0.25 * bump(f - HIT, 1, 20)),
                  'mouth': (1 + 0.3 * bump(f - HIT, 1, 24), 1 + 0.5 * bump(f - HIT, 1, 24))})
    s = 0.66
    cx, by = 540 - 70 * j, 1950 - 10 * abs(j)
    img = glow(img, 600, 1100, 520, (255, 220, 120), 0.5 * bump(f - HIT, 1, 30))
    put(img, lay, cx, by, (s, s * breathe(f)), rot=-4 * j)
    fxl = FX()
    ax, ay = scr(cx, by, s, (1160, 1560))
    if f < HIT:                                                 # the arrow streaks in from the upper right
        u = f / HIT
        x1, y1 = ax + 900 * (1 - u), ay - 700 * (1 - u)
        fxl.c.drawLine(x1 + 260, y1 - 200, x1, y1, fxl._paint(0xFFFFE9A0, 0.9, 16))
        fxl.c.drawLine(x1 + 420, y1 - 325, x1 + 200, y1 - 155, fxl._paint(0xFFFFFFFF, 0.5, 9))
    fxl.shock_lines(f - HIT, ax, ay, r=120, life=10, n=8, ang0=-200)
    for i in range(7):
        a = i * 0.9
        fxl.sparkle(f - HIT - i * 2, ax + 230 * math.cos(a) * (1 + i % 2 * 0.5), ay + 230 * math.sin(a), size=52 - i * 3, life=24)
    for i, (t, ox, oy, sz) in enumerate([(14, -300, -640, 70), (24, 320, -700, 56), (34, -260, -900, 62)]):
        fxl.heart(f - HIT - t, ax + ox, ay + oy, size=sz, life=44, rise=150, wobble=i * 1.9)
    img = fx_over(img, fxl.done())
    fl = bump(f - HIT + 1, 0.45, 7)
    img[..., :3] = img[..., :3] * (1 - fl) + fl
    return img, 1.0 + bump(f - HIT, 0.05, 12)


D_HIT = dict(
    bones={'head': ((760, 1320), ((690, 1010), 340, 340)), 'arms': ((880, 1500), ((330, 1850), 340, 230))},
    waves=[('hair', [(880, 700), (1250, 700), (1250, 1700), (880, 1700)], 700, 'y', 400)])


@shot(10, 51, 1560)
def s10_lead_arrow(f, n, C):
    R = rig('d_hit', **D_HIT)
    HIT = max(6, C.h(53) + 4)
    img = view(img_('v2/bg_forest.png', 8), 1.4, 0.4, 0.5).copy()
    img *= np.array([0.86, 0.90, 0.96], np.float32)             # lead: cold and dull
    j = damp(f - HIT, 1.0, 18, 0.10)
    lay = R.pose({'head': -6 * j + 2 * math.sin(2 * math.pi * f / 60), 'arms': 10 * j}, {'hair': (6, f * 0.15, 300)})
    s = 0.72
    cx, by = 560 - 60 * j, 1920 + (SH - 2274) * s + 30
    put(img, lay, cx, by, s, rot=4 * j)
    fxl = FX()
    ax, ay = scr(cx, by, s, (1300, 1290))
    if f < HIT:
        u = f / HIT
        x1, y1 = ax + 800 * (1 - u), ay - 420 * (1 - u)
        fxl.c.drawLine(x1 + 280, y1 - 147, x1, y1, fxl._paint(0xFF9AA0A8, 0.95, 16))
    for i in range(4):                                          # a dull grey puff instead of sparkles
        fxl.dust(f - HIT - i * 2, ax + 40 * math.cos(i * 1.7), ay + 40 * math.sin(i * 1.7), size=90 + i * 12, life=30,
                 drift=(40 * math.cos(i * 1.7), -40), color=(150, 154, 162))
    fxl.shock_lines(f - HIT, ax, ay, r=90, life=9, n=5, ang0=-110)
    return fx_over(img, fxl.done()), 1.0 + bump(f - HIT, 0.04, 12)


D_CROSS = dict(bones={'head': ((900, 1420), ((930, 900), 500, 540))})


@shot(12, 61, 1640)
def s12_no_love(f, n, C):
    R = rig('d_cross', **D_CROSS)
    k_w, k_no, k_all = C.h(63), C.h(64), C.h(67)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 8), 1.3, 0.5, 0.45).copy()
    lay = R.pose({'head': 2 * math.sin(2 * math.pi * f / 70) + bump(f - k_no, 6, 18) + damp(f - k_all, 3, 12)})
    s = 0.62
    cx, by = 470 + 60 * (1 - step(f, 12)), 1945
    put(img, lay, cx, by, (s, s * breathe(f)))
    fxl = FX()
    # a hopeful heart floats in; she says no; it gets crossed out and drops
    hx = 870
    hy = 560 + 26 * math.sin(f * 0.12)
    fall = max(0, f - k_all)
    fxl.heart(f - k_w, hx, hy + 0.9 * fall * fall, size=230, life=999, rise=0, wobble=1.0)
    fxl.cross(f - k_no, hx, hy + 0.9 * fall * fall, size=300)
    fxl.shock_lines(f - k_no - 5, hx, hy, r=230, life=9, n=6, ang0=-160)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ Olympus: Apollo mocks Cupid
A_LAUGH = dict(bones={'head': ((750, 1620), ((680, 1150), 460, 480)), 'point': ((560, 1800), ((210, 1760), 260, 170))},
               scales={'mouth': ((640, 1390), 240, 180)})
CUPID_OFF = dict(bones={'head': ((800, 1320), ((810, 960), 450, 450)), 'wingL': ((450, 1400), ((250, 1380), 240, 210)),
                        'wingR': ((1150, 1400), ((1320, 1340), 240, 210))})
A_BACK = dict(bones={'head': ((950, 1680), ((990, 1250), 440, 410))})
CUPID_AIM = dict(bones={'head': ((780, 1090), ((780, 820), 350, 340)), 'wingL': ((390, 1010), ((240, 960), 240, 210)),
                        'wingR': ((1100, 900), ((1300, 800), 230, 250)), 'legs': ((850, 1500), ((900, 1850), 360, 340))})
A_SWOON = dict(bones={'head': ((800, 1520), ((800, 950), 530, 530))},
               scales={'eyeL': ((570, 885), 115, 105), 'eyeR': ((960, 870), 115, 105), 'mouth': ((750, 1110), 150, 95)})


def olympus(z=1.2, px=0.5, py=0.45, blur=0):
    return view(bgp('bg_olympus', 'v3/bg_sheep.png', blur), z, px, py).copy()


def clouds(img, f, y=1480, near=True):
    fxc = FX()
    fxc.cloud_bank(f, y, color=(236, 232, 244), shade=(196, 190, 222), seed=5, n=8, r=190, drift=0.5)
    if near:
        fxc.cloud_bank(f, y + 230, color=(250, 248, 252), shade=(214, 208, 232), seed=11, n=7, r=210, drift=-0.8)
    return fx_over(img, fxc.done())


@shot(5, 25, 1690)
def s05_mocks(f, n, C):
    RA, RC = rig('a_laugh', **A_LAUGH), rig('cupid_offended', **CUPID_OFF)
    img = olympus(1.25, 0.5, 0.4, 4)
    k_m, k_c = C.h(28), C.h(30)
    ha = math.sin(f * 0.75)                                      # he shakes with laughter
    lay = RA.pose({'head': -3 + 4 * ha + bump(f - k_m, -6, 16), 'point': 4 * math.sin(f * 0.38) + bump(f - k_c, -9, 14)}, None,
                  {'mouth': (1, 0.9 + 0.12 * ha)})
    s = 0.62
    cx, by = 630 + 80 * (1 - step(f, 12)), 1700 + 7 * ha
    put(img, lay, cx, by, (s, s * (1 + 0.012 * ha)))
    img = clouds(img, f, 1500)
    lc = RC.pose({'head': 1.5 * math.sin(f * 1.4), 'wingL': 12 * math.sin(f * 0.9), 'wingR': -12 * math.sin(f * 0.9)})
    cs = 0.19
    ccx, cfy = 175, 1500
    put(img, lc, ccx + 1.5 * math.sin(f * 2.3), cfy + (SH - 2429) * cs, cs)
    fxl = FX()
    hx, hy = scr(cx, by, s, (430, 1230))
    for k in range(6):                                           # tears of laughter
        side = -1 if k % 2 else 1
        fxl.drop(f - 6 - k * 13, hx + (0 if side < 0 else 330), hy, size=24, life=20, vx=side * 6 - 3, vy=-9, g=1.0)
    for k, (dx, dy, ang) in enumerate([(-150, -430, -14), (210, -500, 10), (-40, -560, -4)]):
        fxl.text('HA', hx + 170 + dx, hy + dy + 40, size=92 - k * 8, t=f - k_m - k * 9, color=(255, 214, 64), angle=ang)
    fxl.steam(f, ccx + 5, cfy - (2429 - 420) * cs - 14, n=3, size=20, period=24)
    return fx_over(img, fxl.done()), 1.0


@shot(6, 31, 1560)
def s06_bow(f, n, C):
    RB, RC = rig('a_back', **A_BACK), rig('cupid_offended', **CUPID_OFF)
    img = olympus(1.3, 0.45, 0.42, 6)
    img = clouds(img, f, 1420, near=False)
    k_bow = C.h(34)
    lc = RC.pose({'head': 2 * math.sin(f * 1.3) + bump(f - k_bow, 5, 14), 'wingL': 10 * math.sin(f * 0.9), 'wingR': -10 * math.sin(f * 0.9)})
    cs = 0.42 * (1 + 0.03 * bump(f - k_bow, 1, 14))
    ccx, cfy = 330 + 2 * math.sin(f * 2.3), 1400
    put(img, lc, ccx, cfy + (SH - 2429) * cs, cs)
    ha = math.sin(f * 0.75)
    lb = tint(RB.pose({'head': 3 * ha}), (0.80, 0.78, 0.84))     # near the camera, in his own shade
    bs = 0.60
    put(img, lb, 670, 2350 + 6 * ha, bs)
    fxl = FX()
    fxl.steam(f, ccx + 10, cfy - (2429 - 420) * cs - 20, n=3, size=34, period=24)
    bx, by_ = ccx - SW * cs / 2 + 1290 * cs, cfy + (SH - 2429) * cs - (SH - 1830) * cs
    fxl.label(f - k_bow + 4, 'A BOW?', 720, 560, bx + 30, by_ - 40, size=84, angle=-7)
    return fx_over(img, fxl.done()), 1.0


@shot(7, 35, 1640)
def s07_fires(f, n, C):
    R = rig('cupid_aim', **CUPID_AIM)
    k_f, k_two, k_arr = C.h(37), C.h(38), C.h(39)
    img = view(bgp('bg_olympus', 'v3/bg_sheep.png', 6), 1.5, 0.5, 0.2).copy()
    img = clouds(img, f, 1560)
    rec = damp(f - k_f, 1.0, 14, 0.12)
    fl = math.sin(f * 1.1)
    lay = R.pose({'head': 2 * math.sin(f * 0.1) - 5 * rec, 'wingL': 15 * fl, 'wingR': -15 * fl, 'legs': 5 * math.sin(f * 0.16) + 8 * rec})
    s = 0.64
    cx, by = 560 + 50 * rec, 1250 + (SH - 2268) * s + 16 * math.sin(f * 0.13) - 30 * rec
    put(img, lay, cx, by, s, rot=-5 * rec)
    fxl = FX()
    tx, ty = scr(cx, by, s, (110, 1640))
    for k, (t0, col, dy) in enumerate([(k_f, 0xFFFFE08A, 0), (k_two + 4, 0xFFA6ACB6, 70)]):   # gold, then lead
        t = f - t0
        if 0 <= t < 14:
            u = t / 14.0
            x1, y1 = tx - 60 - 900 * u, ty + dy + 520 * u
            fxl.c.drawLine(x1 + 300, y1 - 173, x1, y1, fxl._paint(col, 1 - 0.5 * u, 18))
            fxl.c.drawLine(x1 + 520, y1 - 300, x1 + 300, y1 - 173, fxl._paint(0xFFFFFFFF, 0.5 * (1 - u), 9))
        fxl.shock_lines(t, tx, ty + dy, r=70, life=9, n=5, ang0=120)
    for i in range(5):
        fxl.sparkle(f - k_f + 8 - i * 9, tx + 30 * math.cos(i * 2), ty + 30 * math.sin(i * 2), size=40, life=20)
    return fx_over(img, fxl.done()), 1.0 + bump(f - k_f, 0.04, 10)


@shot(9, 45, 1640)
def s09_falls_in_love(f, n, C):
    R = rig('a_swoon', **A_SWOON)
    img = olympus(1.6, 0.5, 0.4, 14)
    img *= np.array([1.02, 0.92, 0.96], np.float32)
    img = glow(img, 540, 760, 900, (255, 165, 200), 0.55)
    k_love = C.h(50)
    beat = max(0.0, math.sin(2 * math.pi * f / 20.0)) ** 2
    sway = 5 * math.sin(2 * math.pi * f / 64)
    lay = R.pose({'head': sway + bump(f - k_love, 7, 20)}, None,
                 {'eyeL': (1 + 0.2 * beat, 1 + 0.2 * beat), 'eyeR': (1 + 0.2 * beat, 1 + 0.2 * beat),
                  'mouth': (1, 1 + 0.1 * math.sin(f * 0.5))})
    s = 0.66 * (0.9 + 0.1 * step(f, 11, 2.2))
    cx, by = 540 + 2.5 * sway, 1950 + (0.66 - s) * 900
    put(img, lay, cx, by, (s, s * breathe(f)), rot=0.5 * sway)
    fxl = FX()
    hx, hy = scr(cx, by, s, (780, 900))
    for i in range(10):
        side = -1 if i % 2 else 1
        fxl.heart(f - 2 - i * 9, hx + side * (400 + 20 * (i % 3)), hy - 200 + (i * 173 % 700), size=70 + (i * 29 % 50), life=52, rise=220, wobble=i * 2.1)
    for i in range(4):
        fxl.sparkle(f - k_love - i * 4, hx + (-380, 400, -300, 340)[i], hy + (-420, -330, 240, 330)[i], size=54, life=26)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ the river
PENEUS = dict(
    bones={'head': ((765, 1500), ((765, 900), 410, 430)), 'handL': ((200, 1380), ((170, 700), 210, 270)),
           'handR': ((1340, 1380), ((1380, 680), 210, 270))},
    waves=[('beard', [(500, 1150), (1050, 1150), (1050, 2000), (500, 2000)], 1150, 'y', 500),
           ('water', [(0, 2060), (1530, 2060), (1530, 2720), (0, 2720)], -400, 'x', 10)],
    scales={'eyeL': ((650, 880), 60, 60), 'eyeR': ((880, 880), 60, 60)})


def river(z=1.2, px=0.5, py=0.5, blur=0):
    return view(bgp('bg_river', 'v2/bg_forest.png', blur), z, px, py).copy()


def peneus_layer(f, hands=0.0, look=0.0):
    R = rig('peneus', **PENEUS)
    return R.pose({'head': look + 1.5 * math.sin(2 * math.pi * f / 80), 'handL': -hands + 2 * math.sin(f * 0.1), 'handR': hands - 2 * math.sin(f * 0.1)},
                  {'beard': (7, f * 0.12, 420), 'water': (16, f * 0.16, 520)})


@shot(11, 57, 1690)
def s11_river_daughter(f, n, C):
    img = river(1.15, 0.5, 0.45, 3)
    k_god = C.h(59)
    rise = step(f - 2, 22, 1.1)
    lay = peneus_layer(f, hands=4 * bump(f - k_god, 1, 20), look=3)
    s = 0.60
    put(img, lay, 610, 1700 + 1500 * (1 - rise), s)
    fxw = FX()
    fxw.cloud_bank(f, 1640, color=(92, 170, 210), shade=(52, 120, 176), seed=7, n=9, r=120, drift=1.2)   # river surface in front of him
    img = fx_over(img, fxw.done())
    d = img_('v3/d_stand_rgba.png')
    ds = 0.50
    dcx, dfy = 230, 1560 - 6 * bump(f - C.h(60), 1, 14)
    shadow(img, dcx, dfy + 4, 300, 0.3)
    put(img, d, dcx - SW * ds / 2 + SW * ds / 2 - (765 - 765) * ds, dfy + (SH - 2056) * ds, (ds, ds * breathe(f, 70, 0.012)))
    fxl = FX()
    for i in range(8):                                           # spray as he bursts out
        fxl.drop(f - 6 - i, 610 + (i - 3.5) * 110, 1560, size=26, life=30, vx=(i - 3.5) * 2.2, vy=-17 - (i * 7 % 6), g=1.0)
    fxl.label(f - k_god, 'DAD', 880, 360, 700, 560, size=96, angle=6)
    return fx_over(img, fxl.done()), 1.0


D_REACH = dict(bones={'arm': ((700, 1420), ((250, 1330), 340, 190)), 'head': ((800, 1360), ((760, 1000), 340, 340))},
               waves=[('hair', [(900, 650), (1530, 650), (1530, 1300), (900, 1300)], 900, 'x', 400)],
               scales={'mouth': ((765, 1215), 120, 95)})


@shot(25, 121, 1640)
def s25_sees_river(f, n, C):
    R = rig('d_reach', **D_REACH)
    k_cries = C.h(127)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 5), 1.35 + 0.1 * ease(f / n), 0.35, 0.5).copy()
    w = 2 * math.pi * f / 26
    lay = R.pose({'arm': 4 * math.sin(w) + bump(f - k_cries, -8, 18), 'head': 2 * math.sin(2 * w) + bump(f - k_cries, -5, 16)},
                 {'hair': (14, 2 * w, 320)}, {'mouth': (1, 0.85 + 0.3 * bump(f - k_cries, 1, 26) + 0.08 * math.sin(f * 0.5))})
    s = 0.70
    cx, by = 600 - 50 * ease(f / n), 1920 + (SH - 2248) * s + 26 - abs(math.sin(w)) * 16
    put(img, lay, cx, by, s, rot=-2 + 1.2 * math.sin(2 * w))
    fxl = FX()
    ex, ey = scr(cx, by, s, (820, 1060))
    for k in range(10):
        fxl.drop(f - 2 - k * 9, ex + (40 if k % 2 else -160), ey, size=24, life=22, vx=9, vy=-5, g=0.9)
    return fx_over(img, fxl.done()), 1.0


@shot(27, 130, 1690)
def s27_father_hears(f, n, C):
    img = river(1.25, 0.5, 0.5, 4)
    img *= np.array([0.86, 0.94, 1.04], np.float32)
    k_hears = C.h(132)
    rise = step(f - 1, 20, 1.2)
    power = min(1.0, max(0.0, (f - k_hears) / 14.0))
    lay = peneus_layer(f, hands=3 * power + 1.5 * power * math.sin(f * 0.5), look=0)
    s = 0.61
    cx, by = 540, 1930 + 1600 * (1 - rise)
    for hp in ((170, 640), (1380, 620)):                         # his hands start to glow
        gx, gy = scr(cx, by, s, hp)
        img = glow(img, gx, gy, 300 + 30 * math.sin(f * 0.4), (140, 240, 255), 0.75 * power)
    put(img, lay, cx, by, s)
    fxl = FX()
    for hp in ((170, 640), (1380, 620)):
        gx, gy = scr(cx, by, s, hp)
        for i in range(5):
            fxl.sparkle(f - k_hears - 4 - i * 7, gx + 110 * math.cos(i * 1.9 + hp[0]), gy + 110 * math.sin(i * 1.9), size=46, life=22, color=(200, 250, 255))
    for i in range(8):
        fxl.drop(f - 3 - i, 540 + (i - 3.5) * 120, 1700, size=28, life=30, vx=(i - 3.5) * 2.4, vy=-19 - (i * 7 % 6), g=1.0)
    img = fx_over(img, fxl.done())
    fl = bump(f - k_hears, 0.3, 8)
    img[..., :3] = img[..., :3] * (1 - fl) + fl * np.array([0.8, 0.97, 1.0], np.float32)
    return img, 1.0 + 0.03 * power


# ------------------------------------------------------------------ her feet sink into the ground
@shot(2, 7, 1560)
def s02_feet_sink(f, n, C):
    k_sink, k_ground = C.h(10), C.h(13)
    if os.path.exists('v3/sc_roots.png'):
        bg = img_('v3/sc_roots.png')
        z = 1.06 + 0.12 * ease(f / n) + 0.05 * bump(f - k_sink, 1, 12)
        img = view(bg, z, 0.5, 0.52 + 0.03 * ease((f - k_sink) / 20.0)).copy()
    else:
        img = view(img_('v2/bg_forest.png'), 2.2, 0.55, 0.9).copy()
    sh = damp(f - k_sink, 12, 7, 0.14) + damp(f - k_ground, 8, 7, 0.16)
    img = cam(img, 1.03, dx=sh, dy=0.6 * abs(sh))
    fxl = FX()
    for i in range(10):                                          # clods of earth thrown up as she sinks
        side_ = -1 if i % 2 else 1
        t0 = k_sink if i < 6 else k_ground
        fxl.dust(f - t0 - (i % 3), 540 + side_ * (120 + i * 30), 1250 + (i * 37 % 120), size=110 + (i * 13 % 60), life=30,
                 drift=(side_ * 90, -70), color=(150, 112, 78))
    for i in range(8):
        fxl.leaf(f - k_sink - i * 2, 540 + (i - 3.5) * 90, 1300, (i - 3.5) * 3.0, -13 - (i * 7 % 6), size=26, life=40, spin=12, g=0.6, seed=i,
                 color=(96, 70, 48))
    fxl.shock_lines(f - k_sink, 540, 1150, r=330, life=12, n=6, ang0=-170)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ in an old Greek myth
@shot(4, 20, 1560)
def s04_greek_myth(f, n, C):
    img = view(bgp('bg_olympus', 'v3/bg_sky.png'), 1.18 - 0.14 * ease(f / n), 0.5, 0.42 - 0.06 * ease(f / n)).copy()
    k_old, k_myth = C.h(22), C.h(24)
    fxc = FX()
    fxc.cloud_bank(f, 1730, color=(250, 246, 240), shade=(222, 212, 214), seed=3, n=7, r=230, drift=1.1)
    img = fx_over(img, fxc.done())
    fxl = FX()
    fxl.text('ANCIENT', 540, 520, size=120, t=f - k_old + 4, color=(255, 255, 255), angle=-4)
    fxl.text('GREECE', 540, 690, size=190, t=f - k_myth + 6, color=(255, 214, 64), angle=-4)
    for i in range(5):
        fxl.sparkle(f - k_myth - i * 5, 540 + (-400, 410, -330, 360, 0)[i], 690 + (-150, -120, 140, 150, -260)[i], size=56, life=26)
    return fx_over(img, fxl.done()), 1.0
