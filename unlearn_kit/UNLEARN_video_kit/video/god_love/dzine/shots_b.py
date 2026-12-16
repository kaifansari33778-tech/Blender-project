"""Shots 13-34: the chase, the brag, the tree."""
import math
import numpy as np, cv2
from engine import *
from rigs_god_love import *
import test_chase as tc
from shotreg import make

SHOTS, shot = make()

# ------------------------------------------------------------------ assets
FOREST = load_rgba('v2/bg_forest.png')
FOREST_B = blurred(FOREST, 7)
FOREST_BB = blurred(FOREST, 22)
SHEEP = load_rgba('v3/bg_sheep.png')
SKY = load_rgba('v3/bg_sky.png')
BUSH = load_rgba('v3/bush_rgba.png')
_b = cv2.resize(tc.BG, None, fx=1.3, fy=1.3, interpolation=cv2.INTER_CUBIC)
SIDE_NEAR = np.ascontiguousarray(cv2.GaussianBlur(_b, (0, 0), 2.5)[380:380 + H])

SIDE_LONG = np.ascontiguousarray(np.concatenate([SIDE_NEAR, SIDE_NEAR[:, ::-1], SIDE_NEAR], 1))
BG_LONG = np.ascontiguousarray(np.concatenate([tc.BG, tc.BG[:, ::-1], tc.BG], 1))


def side(f, speed, start=0.0, plate=None):
    """Endless side-scrolling forest (mirrored so it never runs out); the world moves right."""
    plate = SIDE_LONG if plate is None else plate
    per = plate.shape[1] * 2 // 3
    return tc.scroll(plate, (start - speed * f) % per).copy()


R_PEEK = build('v3/apollo_peek_rgba.png', APOLLO_PEEK, blur=40)
R_CLOSE = build('v3/apollo_close_rgba.png', APOLLO_CLOSE, blur=40)
R_BACK = build('v3/daphne_back_rgba.png', DAPHNE_BACK, blur=34)
R_SHOUT = build('v3/apollo_shout_rgba.png', APOLLO_SHOUT, blur=40)
R_BRAG = build('v3/apollo_brag_rgba.png', APOLLO_BRAG, blur=40)
R_POINT = build('v3/apollo_point_rgba.png', APOLLO_POINT, blur=40)
R_ZEUS = build('v3/zeus_rgba.png', ZEUS, blur=50)


# ------------------------------------------------------------------ shot A: Apollo sees her
@shot(13, 68, 1520)
def shot_peek(f, n, C):
    img = view(FOREST_B, 1.25 + 0.05 * f / n, 0.42, 0.44).copy()
    POP = 6
    rise = ease_out_back((f - POP) / 15.0, 1.4) if f >= POP else 0.0
    off = 950 * (1 - rise)
    st = 1 + 0.07 * math.sin(math.pi * min(1, max(0, (f - POP) / 15.0)))        # stretch while shooting up
    beat = max(0.0, math.sin(2 * math.pi * f / 22.0)) ** 2
    head = -5 + 3.0 * math.sin(2 * math.pi * f / 70) + damp(f - POP - 12, 5, 16) + bump(f - C.h(69), -4, 16) + bump(f - C.h(70), 4, 16)
    wig = 7 * math.sin(2 * math.pi * f / 26)
    lay = R_PEEK.pose({'head': head, 'handL': wig, 'handR': -wig},
                      {'hair': (5, f * 0.2, 260)},
                      {'eyeL': (1 + 0.16 * beat, 1 + 0.16 * beat), 'eyeR': (1 + 0.16 * beat, 1 + 0.16 * beat),
                       'mouth': (1.0, 1 + 0.07 * math.sin(2 * math.pi * f / 11))})
    s = 0.56
    cx, by = 565, 1630 + off - 6 * math.sin(2 * math.pi * f / 45)
    put(img, lay, cx, by, (s, s * st * breathe(f)), rot=damp(f - POP - 10, 2.0, 18))
    # bush in front: shivers before he pops, squashes as he bursts through, settles
    pre = math.sin(f * 2.1) * 1.2 * (1 - min(1, f / POP)) if f < POP else 0
    b_rot = pre + damp(f - POP, 3.0, 11, 0.16)
    b_sy = 1 + damp(f - POP, -0.07, 12, 0.15)
    put(img, BUSH, 540, 2075, (0.745, 0.745 * b_sy), rot=b_rot)
    fxl = FX()
    for i in range(10):                                         # leaves thrown out of the bush
        ang = math.radians(-160 + i * 15 + (7 if i % 2 else -7))
        sp = 13 + (i * 37 % 7)
        fxl.leaf(f - POP - 1, 540 + (i - 4.5) * 40, 1090, sp * math.cos(ang), sp * math.sin(ang) - 6,
                 size=40 + (i * 13 % 18), life=46, spin=7 + i, seed=i * 1.3,
                 color=(96, 150, 62) if i % 3 else (150, 180, 70))
    hx, hy = scr(cx, by, s, (640, 900))
    for i, (t, dx, dy, sz) in enumerate([(C.h(69), -330, -180, 74), (C.h(69) + 9, 330, -260, 58),
                                         (C.h(70), 290, -40, 84), (C.h(70) + 8, -300, -330, 54),
                                         (C.h(70) + 18, 60, -430, 64)]):
        fxl.heart(f - t, hx + dx, hy + dy, size=sz, life=46, rise=170, wobble=i * 1.7)
    return fx_over(img, fxl.done()), 1.0 + 0.03 * f / n


# ------------------------------------------------------------------ shot B: wants her instantly
@shot(14, 71, 1560)
def shot_close(f, n, C):
    img = view(FOREST_BB, 1.7, 0.5, 0.4).copy()
    img *= np.array([1.02, 0.90, 0.95], np.float32)
    img = glow(img, 540, 800, 1000, (255, 160, 195), 0.6)
    punch = 0.86 + 0.14 * ease_out_back(f / 11.0, 2.2)
    p2 = 1 + bump(f - C.h(74), 0.05, 16)
    s = 0.72 * punch * p2
    beat = max(0.0, math.sin(2 * math.pi * f / 18.0)) ** 2
    head = -2 + 3.5 * math.sin(2 * math.pi * f / 56) + damp(f - 4, 4, 15) + bump(f - C.h(74), -5, 18)
    lay = R_CLOSE.pose({'head': head, 'hands': 3 * math.sin(2 * math.pi * f / 28)},
                       {'hair': (5, f * 0.2, 260)},
                       {'eyeL': (1 + 0.2 * beat, 1 + 0.2 * beat), 'eyeR': (1 + 0.2 * beat, 1 + 0.2 * beat),
                        'mouth': (1.0, 1 + 0.08 * math.sin(2 * math.pi * f / 10))})
    cx, by = 545, 2040 + (0.72 - s) * 900 - 7 * math.sin(2 * math.pi * f / 40)
    put(img, lay, cx, by, (s, s * breathe(f)))
    fxl = FX()
    dx, dy = scr(cx, by, s, (812, 1378), APOLLO_CLOSE['bones']['head'][0], head)
    for k in range(3):
        fxl.drop(f - 6 - k * 26, dx, dy + 14, size=24, life=26, vx=0.4, vy=1.5, g=0.9, color=(190, 226, 252))
    hx, hy = scr(cx, by, s, (700, 800))
    for i, (t, ox, oy, sz) in enumerate([(2, -430, 150, 104), (8, 430, 60, 84), (16, -400, -330, 76), (24, 410, -380, 110),
                                         (34, -440, 380, 80), (42, 440, 330, 92), (50, -380, -80, 98)]):
        fxl.heart(f - t, hx + ox, hy + oy, size=sz, life=50, rise=200, wobble=i * 2.1)
    k = C.h(74)
    for i, (ox, oy, sz) in enumerate([(-360, -420, 60), (380, -260, 46), (-420, 60, 40), (330, 260, 54)]):
        fxl.sparkle(f - k - i * 4, hx + ox, hy + oy, size=sz, life=26)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ shot C: she runs
VP = (803, 850)                         # where the forest path vanishes
STRIDE_C = 24


def _daphne_c(f):
    """Distance down the path (1 = at the camera) -> feet position and size, true perspective."""
    t = max(0.0, f - 9)
    d = 1 + 0.00022 * t * t + 0.008 * t
    return VP[0] + (470 - VP[0]) / d, VP[1] + (1770 - VP[1]) / d, 0.62 / d, d


@shot(15, 75, 1500)
def shot_runs(f, n, C):
    img = view(FOREST, 1.0 + 0.10 * ease(f / n), 0.62, 0.46).copy()
    fx_, fy_, s, d = _daphne_c(f)
    w = 2 * math.pi * max(0, f - 9) / STRIDE_C
    go = min(1.0, max(0.0, (f - 9) / 8.0))
    crouch = bump(f - 1, 0.09, 14)                               # dips before she bolts
    sx, sy = s * (1 + crouch * 0.6), s * (1 - crouch + 0.05 * bump(f - 9, 1, 12))
    sn = math.sin(w) * go
    lay = R_BACK.pose({'armL': 13 * sn, 'armR': -13 * sn, 'foot': 15 * sn, 'leg': -9 * sn},
                      {'hair': (16 * (0.4 + 0.6 * go), 2 * w + f * 0.1, 330), 'dress': (9 * go, 2 * w + 1, 300)})
    bob = -abs(math.sin(w)) * 26 * s / 0.62 * go
    fxl = FX()
    for k in range(0, 8):                                        # dust kicked up at each footfall, left behind
        f0 = 9 + k * STRIDE_C // 2
        if f < f0:
            break
        x0, y0, s0, _ = _daphne_c(f0)
        fxl.dust(f - f0, x0 + (40 if k % 2 else -40) * s0 / 0.62, y0 - 20 * s0, size=95 * s0 / 0.62, life=30, color=(200, 170, 124),
                 drift=(0, -26 * s0 / 0.62))
    img = fx_over(img, fxl.done())
    shadow(img, fx_, fy_ + 4, 520 * s, 0.38)
    put(img, lay, fx_ + 8 * s * math.sin(w), fy_ + (SH - 2389) * sy + bob, (sx, sy), rot=2.6 * sn)
    fxt = FX()
    for i in range(7):                                           # leaves shaken loose, drifting through the shot
        fxt.leaf(f + 30 - i * 11, 120 + i * 150 % 900, -40 + (i * 53 % 200), -1.5 + (i % 3), 7 + i % 4, size=26 + i * 3 % 14,
                 life=140, spin=3 + i, g=0.02, seed=i * 2.2, color=(196, 150, 60) if i % 2 else (120, 160, 70))
    if f < 26:
        fxt.shock_lines(f - 2, fx_ + 10, fy_ - 1560 * s, r=60, life=20, n=3, ang0=-120)
    return fx_over(img, fxt.done()), 1.0


# ------------------------------------------------------------------ shot D: he chases her
@shot(16, 77, 1440)
def shot_chase(f, n, C):
    g = f + 20
    bx = tc.BG.shape[1] - W - 40 - tc.GROUND_SPEED * g
    img = tc.scroll(tc.BG, bx).copy()
    fxl = FX()
    for who, (x, y, ph) in enumerate([(770, tc.PATH_Y - 6, 1.3), (330, tc.PATH_Y + 24, 0.0)]):
        for k in range(-3, 6):                                   # dust at footfalls, sliding back with the ground
            f0 = int((k * math.pi - ph) / (2 * math.pi) * tc.PERIOD)
            fxl.dust(g - f0, x + 60 + tc.GROUND_SPEED * (g - f0), y, size=44, life=22, drift=(10, -14))
    img = fx_over(img, fxl.done())
    la, wa = tc.apollo(g)
    ax = lerp_keys([(0, 850), (n - 1, 760)], f)
    tc.put(img, la, wa, ax, tc.PATH_Y - 10, 0.68, -3)
    ld, wd = tc.daphne(g)
    tc.put(img, ld, wd, 320, tc.PATH_Y + 20, 0.76, -4)
    fxt = FX()
    for k in range(4):                                           # sweat flying off her
        fxt.drop(f - 4 - k * 16, 300, 1070 - 18 * abs(math.sin(wd)), size=20, life=22, vx=9, vy=-7, g=0.9)
    for k in range(3):                                           # hearts trailing off him
        fxt.heart(f - 6 - k * 20, ax + 40, 1010, size=46, life=34, rise=110, wobble=k * 2.0)
    img = fx_over(img, fxt.done())
    tx = 540 - 62 * (n - f)                                    # trunk sweeps in at the end: a wipe into the next shot
    if -700 < tx < W + 700:
        place(img, tc.TRUNK, tx, 2040, 2200 / tc.TRUNK.shape[0])
    return img, 1.0


# ------------------------------------------------------------------ shot E: shouting who he is


@shot(17, 80, 1560)
def shot_shout(f, n, C):
    now = C.now
    E_WORDS = C.words(80, 84)
    bx = SIDE_NEAR.shape[1] - W - 300 - 15.0 * f
    img = tc.scroll(SIDE_NEAR, bx).copy()
    w = 2 * math.pi * f / tc.PERIOD
    sn = math.sin(w)
    op = talk(now, E_WORDS, 4.6)
    hits = [C.h(i) for i in range(80, 84)]
    head = 2.4 * math.sin(2 * w + 0.5) + sum(bump(f - h, -4.5, 12) for h in hits)
    lay = R_SHOUT.pose({'head': head, 'hand': 3 * math.sin(2 * w) + sum(bump(f - h, -5, 12) for h in hits), 'armB': 9 * sn},
                       {'hair': (11, 2 * w, 300)},
                       {'eyeL': (1, blink(f, [44])), 'eyeR': (1, blink(f, [44])), 'mouth': (0.92 + 0.08 * op, 0.62 + 0.42 * op)})
    s = 0.68
    cx, by = 560, 1938 - abs(sn) * 15
    put(img, lay, cx, by, s, rot=-2 + 1.3 * math.sin(2 * w))
    tx = 540 + 62 * f                                          # the trunk from the last shot clears the frame
    if tx < W + 700:
        place(img, tc.TRUNK, tx, 2040, 2200 / tc.TRUNK.shape[0])
    fxl = FX()
    mx, my = scr(cx, by, s, (430, 1240))
    for h in hits:
        fxl.shout_lines(f - h, mx - 40, my, direction=192, n=3, r0=120, length=110, spread=24, life=13)
        fxl.shout_lines(f - h - 3, mx - 40, my, direction=192, n=3, r0=230, length=70, spread=30, life=12)
    for k in range(3):
        fxl.drop(f - 10 - k * 24, cx + 250, by - 1560 * s + 240, size=22, life=24, vx=11, vy=-6, g=0.9)
    return fx_over(img, fxl.done()), 1.0 + bump(f, 0.03, 10)


# ------------------------------------------------------------------ shot F: I'm no shepherd


@shot(18, 84, 1640)
def shot_brag(f, n, C):
    now = C.now
    F_WORDS = C.words(84, 87)
    img = view(SHEEP, 1.10 + 0.03 * f / n, 0.545, 0.545).copy()
    k_im, k_no, k_sh = C.h(84), C.h(85), C.h(86)
    fxs = FX()
    fxs.cross(f - k_no, 322, 768, size=330)
    img = fx_over(img, fxs.done())
    ent = ease_out_back(f / 12.0, 1.6)
    shake = damp(f - k_no, 5.5, 9, 0.11)                         # shakes his head on "no"
    head = 2 + 2 * math.sin(2 * math.pi * f / 60) + shake + bump(f - k_sh, 4, 18)
    palm = -6 + bump(f - k_no, 12, 16) + bump(f - k_sh, 9, 20) + 2 * math.sin(2 * math.pi * f / 30)
    thumb = bump(f - k_im, -9, 14) + bump(f - k_im - 10, -5, 12)
    lay = R_BRAG.pose({'head': head, 'palm': palm, 'thumb': thumb})
    s = 0.56
    cx, by = 655, 1935 + 160 * (1 - ent) - 5 * math.sin(2 * math.pi * f / 44)
    put(img, lay, cx, by, (s, s * breathe(f)))
    fxl = FX()
    fxl.shock_lines(f - k_no - 5, 322, 768, r=250, life=9, n=5, ang0=-150)
    if F_WORDS[0][1] - 0.03 <= now <= F_WORDS[2][2] + 0.06:
        mx, my = scr(cx, by, s, (772, 1252), APOLLO_BRAG['bones']['head'][0], head)
        fxl.mouth(mx, my, talk(now, F_WORDS, 5.0), width=150 * s, skin=(250, 250, 253), angle=head - 4)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ shot G: my father is the king of the gods


@shot(19, 87, 1650)
def shot_zeus(f, n, C):
    now = C.now
    G_WORDS = C.words(87, 95)
    k_father, k_king, k_gods = C.h(88), C.h(91), C.h(94)
    img = view(SKY, 1.04 + 0.08 * ease(f / n), 0.5, 0.40).copy()
    # Zeus rises out of the clouds on "father"
    rise = ease_out_back((f - k_father + 6) / 22.0, 1.1) if f >= k_father - 6 else 0.0
    img = glow(img, 540, 620, 430, (255, 228, 160), 0.45 * min(1, rise))
    zhead = 2.5 * math.sin(2 * math.pi * f / 90) + damp(f - k_father - 14, 3, 18)
    zb = 1.0
    zl = R_ZEUS.pose({'head': zhead}, None, {'eyeL': (1, zb), 'eyeR': (1, zb)})
    zs = 0.70 * (1 + 0.006 * math.sin(2 * math.pi * f / 70))
    put(img, tint(zl, (0.80, 0.80, 0.93)), 548, 1900 + 1500 * (1 - rise), zs)
    fxc = FX()
    fxc.cloud_bank(f, 1470, color=(96, 86, 146), shade=(58, 50, 104), seed=5, n=8, r=190, drift=0.5)
    fxc.cloud_bank(f, 1690, color=(132, 122, 178), shade=(82, 72, 132), seed=11, n=7, r=210, drift=-0.8)
    img = fx_over(img, fxc.done())
    # Apollo in front, pointing up at him
    op = talk(now, G_WORDS, 5.0)
    hits = [C.h(87), k_father, k_king, k_gods]
    arm = -9 + 9 * ease(f / 9.0) + sum(bump(f - h, 5, 14) for h in hits)
    head = 2 * math.sin(2 * math.pi * f / 50) + sum(bump(f - h, -3.5, 13) for h in hits)
    b = blink(f, [52, 118])
    al = R_POINT.pose({'arm': arm, 'head': head}, None,
                      {'eyeL': (1, b), 'eyeR': (1, b), 'mouth': (0.94 + 0.06 * op, 0.45 + 0.6 * op)})
    s = 0.5
    put(img, al, 470, 1945 + 120 * (1 - ease_out_back(f / 12.0, 1.5)) - 5 * math.sin(2 * math.pi * f / 40) - sum(bump(f - h, 10, 12) for h in hits), (s, s * breathe(f)))
    fxl = FX()
    for k, (x0, sd) in enumerate([(190, 3), (900, 8)]):
        fxl.lightning(f - k_king - k * 3, x0, -20, length=900, life=13, seed=sd, width=38)
    fxl.lightning(f - k_gods, 620, -20, length=560, life=11, seed=21, width=30)
    tipx, tipy = 548 - SW * zs / 2 + 1400 * zs, 1900 - (SH - 1320) * zs
    for k in range(4):
        fxl.sparkle(f - k_father - 14 - k * 22, tipx + (k % 2) * 30 - 15, tipy + (k % 3) * 20, size=44, life=22)
    img = fx_over(img, fxl.done())
    flash = max(bump(f - k_king, 0.55, 9), bump(f - k_gods, 0.35, 8))
    if flash > 0:
        img[..., :3] = img[..., :3] * (1 - flash) + flash
    return img, 1.0




# ------------------------------------------------------------------ I gave the world music / I invented medicine
A_LYRE = dict(bones={'head': ((720, 1400), ((640, 900), 470, 480)), 'strum': ((930, 1760), ((700, 1850), 210, 170))},
              scales={'mouth': ((585, 1120), 170, 130)})
A_POTION = dict(bones={'head': ((760, 1520), ((700, 1130), 470, 480)), 'bottle': ((450, 1900), ((200, 1560), 220, 270)),
                       'roll': ((900, 1900), ((590, 1830), 190, 170))},
                scales={'mouth': ((690, 1330), 170, 100)})


def _vision(name, f, n, tintc):
    """Cutaway behind a brag: its own place if the plate exists, else the forest rushing by."""
    import os
    if os.path.exists(f'v3/{name}.png'):
        return view(bgp(name, None, 4), 1.12 + 0.04 * f / n, 0.5, 0.5).copy()
    img = side(f, 15.0, 2100)
    img[..., :3] *= np.array(tintc, np.float32)
    return img


@shot(20, 95, 1660)
def s20_music(f, n, C):
    R = rig('a_lyre', **A_LYRE)
    now = C.now
    WD = C.words(95, 100)
    img = _vision('bg_theatre', f, n, (1.0, 0.96, 0.9))
    hits = [C.h(96), C.h(98), C.h(99)]
    op = talk(now, WD, 5.0)
    st = math.sin(2 * math.pi * f / 9.0)
    head = 3 * math.sin(2 * math.pi * f / 40) + sum(bump(f - h, -5, 13) for h in hits)
    lay = R.pose({'head': head, 'strum': 5 * st}, None, {'mouth': (0.95 + 0.05 * op, 0.6 + 0.45 * op)})
    s = 0.70
    ent = step(f, 11)
    cx, by = 590 + 260 * (1 - ent), 1925 + 8 * math.sin(2 * math.pi * f / 20) - sum(bump(f - h, 12, 12) for h in hits)
    put(img, lay, cx, by, (s, s * breathe(f, 40, 0.02)), rot=1.5 * math.sin(2 * math.pi * f / 40))
    fxl = FX()
    lx, ly = scr(cx, by, s, (420, 1700))
    for i in range(9):                                           # notes float out of the lyre
        fxl.note(f - 4 - i * 10, lx - 60 + (i * 67 % 160), ly - 80, size=84 + (i * 23 % 40), life=58, rise=620 + (i * 41 % 200),
                 drift=-200 + (i * 97 % 420), seed=i * 1.7, double=i % 2 == 0,
                 color=[(255, 214, 64), (255, 130, 160), (140, 220, 255)][i % 3])
    for h in hits:
        fxl.shock_lines(f - h, lx, ly, r=150, life=10, n=4, ang0=-150)
    return fx_over(img, fxl.done()), 1.0


@shot(21, 100, 1680)
def s21_medicine(f, n, C):
    R = rig('a_potion', **A_POTION)
    now = C.now
    WD = C.words(100, 103)
    img = _vision('bg_medic', f, n, (0.9, 1.0, 0.94))
    k_inv, k_med = C.h(101), C.h(102)
    op = talk(now, WD, 5.0)
    head = 2.5 * math.sin(2 * math.pi * f / 44) + bump(f - k_inv, -4, 13) + bump(f - k_med, 5, 16)
    up = bump(f - k_med, 1, 22)
    lay = R.pose({'head': head, 'bottle': -3 + 4 * math.sin(2 * math.pi * f / 26) + 9 * up, 'roll': 3 * math.sin(2 * math.pi * f / 22 + 1)},
                 None, {'mouth': (1, 0.85 + 0.3 * op)})
    s = 0.69
    ent = step(f, 11)
    cx, by = 560 - 260 * (1 - ent), 1925 + 8 * math.sin(2 * math.pi * f / 20) - 14 * up
    bxy = scr(cx, by, s, (200, 1620))
    img = glow(img, bxy[0], bxy[1], 300 + 20 * math.sin(f * 0.3), (150, 255, 150), 0.5 * min(1, f / 14))
    put(img, lay, cx, by, (s, s * breathe(f, 40, 0.02)), rot=-1.5 * math.sin(2 * math.pi * f / 40))
    fxl = FX()
    for i in range(7):                                           # bubbles of green fizz and sparkles off the bottle
        fxl.sparkle(f - 6 - i * 9, bxy[0] + 150 * math.cos(i * 2.2), bxy[1] - 60 + 150 * math.sin(i * 2.2), size=44 + i * 3, life=22, color=(200, 255, 190))
    # a red medical plus pops beside him
    t = f - k_med
    if t >= 0:
        k = ease_out_back(t / 8.0, 2.2)
        fxl.c.save(); fxl.c.translate(850, 520); fxl.c.rotate(8); fxl.c.scale(k, k)
        import skia
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-45, -130, 90, 260), 14, 14)
        q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(-130, -45, 260, 90), 14, 14)
        fxl._inked(skia.Op(p, q, skia.PathOp.kUnion_PathOp), skia.Color(235, 50, 50), 1, 10)
        fxl.c.restore()
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ she doesn't even let him finish
@shot(22, 103, 1500)
def s22_no_finish(f, n, C):
    img = view(FOREST, 1.08 + 0.06 * ease(f / n), 0.62, 0.46).copy()
    t = f + 26
    d = 1.9 + 0.0005 * t * t + 0.02 * t                           # already far down the path, and going
    fx_, fy_, s = VP[0] + (470 - VP[0]) / d, VP[1] + (1770 - VP[1]) / d, 0.62 / d
    w = 2 * math.pi * f / 18
    sn = math.sin(w)
    lay = R_BACK.pose({'armL': 13 * sn, 'armR': -13 * sn, 'foot': 15 * sn, 'leg': -9 * sn},
                      {'hair': (16, 2 * w, 330), 'dress': (9, 2 * w + 1, 300)})
    fxl = FX()
    for k in range(0, 9):                                        # her dust trail down the path
        f0 = -20 + k * 9
        if f < f0:
            break
        t0 = f0 + 26
        d0 = 1.9 + 0.0005 * t0 * t0 + 0.02 * t0
        fxl.dust(f - f0, VP[0] + (470 - VP[0]) / d0, VP[1] + (1770 - VP[1]) / d0 - 10, size=150 / d0, life=40, color=(200, 170, 124),
                 drift=(0, -40 / d0))
    img = fx_over(img, fxl.done())
    shadow(img, fx_, fy_ + 3, 520 * s, 0.35)
    put(img, lay, fx_, fy_ + (SH - 2389) * s - abs(sn) * 26 * s / 0.62, s, rot=2.6 * sn)
    fxt = FX()
    k_fin = C.h(108)
    fall = 0
    fxt.bubble(f - 3, 'AND I ALSO INV-', 540, 1240 + 0.9 * fall * fall, size=78, tail=(300, 1560), angle=-4 + damp(f - k_fin, 5, 8), life=k_fin + 16)
    for i in range(3):
        fxt.drop(f - k_fin - i * 5, 330 + i * 40, 1500, size=26, life=24, vx=-5 + i * 4, vy=-9, g=0.9)
    return fx_over(img, fxt.done()), 1.0


# ------------------------------------------------------------------ he runs faster
A_SPRINT = dict(bones={'head': ((540, 1090), ((450, 880), 290, 290)), 'armF': ((640, 1230), ((270, 1240), 230, 150)),
                       'legF': ((620, 1560), ((390, 1800), 300, 250)), 'legB': ((930, 1590), ((1230, 1600), 280, 200))})


@shot(23, 109, 1480)
def s23_faster(f, n, C):
    R = rig('a_sprint', **A_SPRINT, blur=30)
    sp = 26.0 + 16.0 * ease(f / n)
    off = 26.0 * f + 16.0 * n * (ease(f / n) ** 2) * 0.5
    img = side(0, 0, 1200 - off, BG_LONG)
    img[..., :3] = cv2.blur(img[..., :3], (int(sp) | 1, 1))          # the forest streaks past
    w = 2 * math.pi * f / 13.0
    sn = math.sin(w)
    lay = R.pose({'head': 2 * math.sin(2 * w), 'armF': 9 * sn, 'legF': -8 * sn, 'legB': 8 * sn})
    s = 0.66
    k_fast = C.h(111)
    cx = 590 - 50 * ease((f - k_fast + 10) / 26.0) + 4 * math.sin(f * 1.7)
    by = tc.PATH_Y + 40 + (SH - 2028) * s - abs(sn) * 22
    fxl = FX()
    for k in range(0, 14):
        f0 = k * 6
        fxl.dust(f - f0, cx + 330 + sp * (f - f0) * 0.6, tc.PATH_Y + 20, size=64, life=20, drift=(30, -16))
    img = fx_over(img, fxl.done())
    shadow(img, cx, tc.PATH_Y + 44, 560 * s, 0.36)
    put(img, lay, cx, by, s, rot=-4 + 1.6 * math.sin(2 * w))
    fxt = FX()
    for k in range(5):
        fxt.drop(f - 3 - k * 12, cx + 120, by - 1500 * s, size=22, life=20, vx=14, vy=-6, g=0.9)
    return fx_over(img, fxt.done()), 1.0 + bump(f - k_fast, 0.04, 14)


# ------------------------------------------------------------------ his breath on her neck
D_PANIC = dict(bones={'head': ((470, 1520), ((480, 1180), 400, 400)), 'handL': ((150, 2000), ((240, 1870), 170, 150)),
                      'handR': ((800, 1990), ((650, 1840), 170, 150))},
               waves=[('hair', [(760, 1150), (1130, 1150), (1130, 1700), (760, 1700)], 760, 'x', 300)],
               scales={'eyeL': ((435, 1140), 70, 75), 'eyeR': ((650, 1125), 70, 75), 'mouth': ((500, 1330), 150, 80)})
A_BEHIND = dict(bones={'head': ((860, 1580), ((620, 1150), 520, 500))},
                scales={'eyeL': ((290, 1100), 90, 90), 'eyeR': ((565, 1130), 100, 95), 'lips': ((200, 1330), 90, 120)})


@shot(24, 112, 1700)
def s24_breath(f, n, C):
    RD_, RA_ = rig('d_panic', **D_PANIC), rig('a_behind', **A_BEHIND)
    k_feel, k_breath, k_neck = C.h(115), C.h(117), C.h(120)
    img = side(f, 17.0, 900)
    w = 2 * math.pi * f / 22
    sn = math.sin(w)
    # Apollo slides in behind her
    ent = step(f - k_feel + 8, 16, 1.2)
    beat = max(0.0, math.sin(2 * math.pi * f / 18.0)) ** 2
    sa = 0.60
    acx, aby = 965 + 620 * (1 - ent) + 8 * math.sin(w + 1), 1940 - abs(math.sin(w + 1)) * 12
    puff = bump(f - k_breath, 1, 16) + bump(f - k_neck, 1, 16)
    la = RA_.pose({'head': -3 * puff + 2 * math.sin(2 * w)}, None,
                  {'eyeL': (1 + 0.15 * beat, 1 + 0.15 * beat), 'eyeR': (1 + 0.15 * beat, 1 + 0.15 * beat), 'lips': (1 + 0.25 * puff, 1)})
    put(img, tint(la, (0.90, 0.88, 0.92)), acx, aby, sa)
    # her, in front
    shiver = 1.5 * math.sin(f * 2.4) * min(1.0, max(0.0, (f - k_feel) / 10.0))
    sd = 0.75
    dcx, dby = 554 + shiver, 2376 - abs(sn) * 14
    wide = 1 + 0.12 * bump(f - k_breath, 1, 14)
    ld = RD_.pose({'head': 2 * math.sin(2 * w) + bump(f - k_breath, 4, 14), 'handL': 5 * math.sin(f * 1.3), 'handR': -5 * math.sin(f * 1.3 + 1)},
                  {'hair': (12, 2 * w, 260)}, {'eyeL': (wide, wide), 'eyeR': (wide, wide), 'mouth': (1, 1 + 0.1 * math.sin(f * 1.9))})
    put(img, ld, dcx, dby, sd)
    fxl = FX()
    lx, ly = scr(acx, aby, sa, (170, 1330))
    for k, t0 in enumerate([k_breath, k_breath + 7, k_neck, k_neck + 7]):        # puffs of breath reach her neck
        fxl.dust(f - t0, lx - 20, ly, size=70, life=22, drift=(-150, 30 - k * 12), color=(245, 245, 250))
    hx, hy = scr(dcx, dby, sd, (760, 880))
    for k in range(5):
        fxl.drop(f - 4 - k * 14, hx + (k % 2) * 60, hy, size=24, life=22, vx=7, vy=-8, g=0.9)
    fxl.shock_lines(f - k_breath, hx - 40, hy + 40, r=90, life=14, n=3, ang0=-80)
    img = fx_over(img, fxl.done())
    z = 1.0 + 0.16 * (1 if f >= k_breath - 2 else 0)                 # cut closer on "breath"
    return cam(np.clip(img, 0, 1), z, dx=60 * (z - 1) / 0.16, dy=-40 * (z - 1) / 0.16), 1.0


# ------------------------------------------------------------------ "change me!"
D_SCREAM = dict(scales={'mouth': ((750, 1590), 300, 250), 'eyeL': ((500, 1230), 190, 110), 'eyeR': ((1050, 1230), 190, 110)})


@shot(26, 128, 1730)
def s26_change_me(f, n, C):
    R = rig('d_scream', **D_SCREAM)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 16), 1.6, 0.5, 0.45).copy()
    img[..., :3] *= np.array([0.80, 0.86, 1.0], np.float32)
    k_ch, k_me = C.h(128), C.h(129)
    op = 0.80 + 0.26 * min(1.0, max(0.0, (f - k_ch + 3) / 6.0)) + 0.08 * bump(f - k_me, 1, 12) + 0.03 * math.sin(f * 1.6)
    lay = R.pose({}, None, {'mouth': (0.96 + 0.06 * op, op), 'eyeL': (1, 1 - 0.1 * bump(f - k_me, 1, 12)), 'eyeR': (1, 1 - 0.1 * bump(f - k_me, 1, 12))})
    s = 0.74 + 0.05 * step(f, 9, 2.4) + 0.03 * bump(f - k_me, 1, 12)
    sh = 5 * math.sin(f * 2.7) * math.exp(-f / 40.0)
    cx, by = 540 + sh, 2040
    put(img, lay, cx, by, s)
    fxl = FX()
    mx, my = scr(cx, by, s, (750, 1590))
    for k in range(8):
        side_ = -1 if k % 2 else 1
        fxl.drop(f - 1 - k * 7, mx + side_ * 330, my - 300, size=34, life=24, vx=side_ * 11, vy=-12, g=1.0)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ his arms close around ... a tree
A_LEAP = dict(bones={'head': ((720, 1280), ((600, 1110), 230, 230)), 'arms': ((640, 1380), ((330, 1340), 320, 200)),
                     'legs': ((1000, 1560), ((1250, 1650), 270, 230))})
A_HUG = dict(bones={'head': ((900, 1460), ((940, 1220), 270, 260)), 'legs': ((860, 1900), ((640, 2010), 270, 250))},
             scales={'crown': ((740, 540), 600, 480)})


@shot(28, 134, 1620)
def s28_arms_close(f, n, C):
    RL = rig('a_leap', **A_LEAP)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 5), 1.2, 0.5, 0.5).copy()
    u = f / max(1, n - 1)
    # Daphne, back to us, already glowing as the change takes her
    g = min(1.0, f / 10.0)
    dx_, dy_ = 300, 1640
    img = glow(img, dx_, dy_ - 420, 520 + 30 * math.sin(f * 0.5), (190, 255, 170), 0.7 * g)
    ld = R_BACK.pose({'armL': 4 * math.sin(f * 0.4), 'armR': -4 * math.sin(f * 0.4)}, {'hair': (10, f * 0.3, 330), 'dress': (5, f * 0.3, 300)})
    ld = ld.copy()
    ld[..., :3] = ld[..., :3] * (1 - 0.55 * g) + np.array([0.75, 1.0, 0.70], np.float32) * ld[..., 3:4] * 0.55 * g
    ds = 0.40
    shadow(img, dx_, dy_ + 4, 520 * ds, 0.3)
    put(img, ld, dx_, dy_ + (SH - 2389) * ds, ds)
    # Apollo dives in: fast, then almost frozen in the air (slow motion) just before he lands
    p = 1 - (1 - u) ** 2.6
    s = 0.56
    cx = 1560 - 925 * p
    by = 1500 + (SH - 1930) * s - 230 * math.sin(math.pi * min(1.0, p * 0.9))
    lay = RL.pose({'head': -3 + 3 * math.sin(f * 0.3), 'arms': -8 + 16 * ease(u * 1.6), 'legs': 6 * math.sin(f * 0.35)})
    put(img, lay, cx, by, s, rot=6 - 12 * p)
    fxl = FX()
    for i in range(6):                                           # hearts streaming off him
        fxl.heart(f - 3 - i * 7, cx + 260, by - 900 * s - (i * 37 % 120), size=50, life=30, rise=60, wobble=i)
    for i in range(12):                                          # leaves starting to swirl round her
        a = f * 0.22 + i * 0.52
        r = 230 - 6 * i
        fxl.leaf(8 + (f + i * 5) % 30, dx_ + r * math.cos(a), dy_ - 420 + 0.9 * r * math.sin(a) - i * 14, 0, 0, size=30 + i % 3 * 8, life=999, spin=9, seed=i)
    img = fx_over(img, fxl.done())
    fl = max(0.0, (f - (n - 5)) / 5.0)                             # white flash on contact, cuts to the tree
    img[..., :3] = img[..., :3] * (1 - fl) + fl
    return img, 1.0


@shot(29, 138, 1730)
def s29_a_tree(f, n, C):
    R = rig('a_hug_tree', **A_HUG)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 5), 1.2, 0.5, 0.5).copy()
    hit = damp(f, 1.0, 12, 0.16)                                 # the tree shudders as he hits it
    k_tree = C.h(139)
    lay = R.pose({'head': 2 * math.sin(2 * math.pi * f / 50) + 3 * hit, 'legs': 3 * math.sin(2 * math.pi * f / 30)}, None,
                 {'crown': (1 + 0.05 * hit, 1 - 0.05 * hit)})
    s = 0.66 * (1 + 0.04 * bump(f - k_tree, 1, 12))
    cx, by = 540, 1700 + (SH - 2594) * s
    shadow(img, cx - 20, 1704, 700 * s, 0.35)
    put(img, lay, cx, by, (s * (1 + 0.05 * hit), s * (1 - 0.05 * hit)), rot=3.5 * hit)
    fxl = FX()
    tx, ty = scr(cx, by, s, (740, 560))
    for i in range(16):                                          # leaves shaken out of the crown
        fxl.leaf(f - 1 - (i % 5) * 3, tx - 260 + (i * 97 % 520), ty - 100 + (i * 41 % 200), -2 + (i % 5), 2 + i % 4, size=30 + (i * 13 % 20), life=70,
                 spin=5 + i % 7, g=0.18, seed=i * 1.9, color=(86, 140, 58) if i % 3 else (140, 176, 70))
    fxl.dust(f, cx - 140, 1700, size=90, life=24, drift=(-60, -20))
    fxl.dust(f, cx + 140, 1700, size=90, life=24, drift=(60, -20))
    fxl.shock_lines(f, cx + 10, by - (SH - 1500) * s, r=330, life=10, n=6, ang0=-170)
    fxl.label(f - k_tree, 'TREE', 215, 930, 450, 1120, size=92, angle=-8)
    img = fx_over(img, fxl.done())
    fl = max(0.0, 1 - f / 5.0)
    img[..., :3] = img[..., :3] * (1 - fl) + fl
    return img, 1.0 + 0.02 * hit


# ------------------------------------------------------------------ under the bark, her heart racing
A_EAR = dict(bones={'head': ((800, 1560), ((840, 1150), 430, 430)), 'hand': ((520, 1900), ((330, 1700), 230, 210))},
             scales={'eye': ((555, 1185), 70, 80), 'mouth': ((545, 1395), 60, 60)})


def _beating_heart(fxl, f, x, y, size, period=17):
    ph = (f % period) / period
    k = 1 + 0.30 * math.exp(-ph * 6) * math.sin(ph * 14 + 0.6) + 0.12 * math.exp(-ph * 9)
    fxl.heart(12, x, y, size=size * k, life=10 ** 6, rise=0, color=(235, 60, 80))
    return ph


@shot(30, 140, 1720)
def s30_heart(f, n, C):
    R = rig('a_ear', **A_EAR)
    k_still, k_feel, k_race = C.h(145), C.h(146), C.h(149)
    close = f >= k_feel - 2
    img = view(bgp('bg_river', 'v2/bg_forest.png', 12), 1.5, 0.6, 0.45).copy()
    s = 0.72
    cx, by = 545, 1962 + 3 * math.sin(2 * math.pi * f / 50)
    hx, hy = scr(cx, by, s, (250, 1330))
    ph = (f % 17) / 17.0
    thump = math.exp(-ph * 7) if close else 0.0
    wide = 1 + 0.25 * step(f - k_still, 9, 2.4)
    lean = step(f - 2, 12)                                        # presses his ear in
    lay = R.pose({'head': 4 * (1 - lean) + 1.2 * math.sin(2 * math.pi * f / 60) - 1.5 * thump, 'hand': 2 * math.sin(2 * math.pi * f / 40) + 2 * thump}, None,
                 {'eye': (wide, wide), 'mouth': (1, 1 + 0.5 * step(f - k_still, 9, 2.0))})
    put(img, lay, cx + 60 * (1 - lean), by, (s * (1 + 0.006 * thump), s))
    fxl = FX()
    if close:
        t = f - (k_feel - 2)
        a = min(1.0, t / 8.0)
        img = glow(img, hx, hy, 300 + 70 * thump, (255, 90, 110), 0.38 * a + 0.15 * thump)
        _beating_heart(fxl, f, hx, hy + 20, 150 * ease_out_back(t / 9.0, 2.2))
        for j in range(8):                                       # pulse rings travelling out through the bark
            tj = (f - j * 17) - (k_feel - 2)
            if 0 <= (f % 17) and tj >= 0:
                pass
        r_ = 120 + 260 * ph
        fxl.c.drawCircle(hx, hy, r_, fxl._paint(0xFFFF8090, 0.7 * (1 - ph), 9))
        for i, (dx, dy, ang) in enumerate([(210, -330, 10), (150, 330, -8)]):
            tt = f - k_race - i * 9
            fxl.text('THUMP', hx + dx, hy + dy, size=74, t=tt, color=(255, 120, 140), angle=ang + 3 * math.sin(f * 0.8))
    else:
        ex, ey = scr(cx, by, s, (760, 760))
        fxl.text('?', ex + 150, ey - 60, size=150, t=f - k_still + 6, color=(255, 255, 255), angle=10)
    img = fx_over(img, fxl.done())
    z = 1.32 if close else 1.0
    return cam(np.clip(img, 0, 1), z + 0.012 * thump, dx=170 * (z - 1) / 0.32, dy=-60 * (z - 1) / 0.32), 1.0


# ------------------------------------------------------------------ he kisses the tree; the tree leans away
A_KISS = dict(bones={'head': ((900, 1350), ((840, 950), 440, 430)), 'hands': ((760, 1800), ((360, 1560), 280, 190))},
              scales={'lips': ((480, 1080), 80, 110)})
TREE_BASE = (750, 2110)


def _kiss_scene(f, lean_deg, a_dx, pucker, shake=0.0):
    RK = rig('a_kiss', **A_KISS)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 5), 1.2, 0.42, 0.5).copy()
    tree = img_('v3/laurel_tree_rgba.png')
    ts = 0.78
    tx, tb = 430, 1700                                           # where the trunk meets the ground
    # rotate the tree about its base: build the transform by hand so the pivot is exact
    a = math.radians(lean_deg + shake)
    c_, s_ = math.cos(a) * ts, math.sin(a) * ts
    M = np.float32([[c_, -s_, tx - c_ * TREE_BASE[0] + s_ * TREE_BASE[1]],
                    [s_, c_, tb - s_ * TREE_BASE[0] - c_ * TREE_BASE[1]]])
    pm = tree.copy()
    pm[..., :3] *= pm[..., 3:4]
    lay = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_LINEAR)
    shadow(img, tx, tb + 6, 330, 0.35)
    img[..., :3] = img[..., :3] * (1 - lay[..., 3:4]) + lay[..., :3]
    s = 0.72
    cx, by = 660 + a_dx, 2290
    la = RK.pose({'head': -4 * pucker + 1.5 * math.sin(2 * math.pi * f / 44), 'hands': 3 * math.sin(2 * math.pi * f / 30) - 4 * pucker}, None,
                 {'lips': (1 + 0.3 * pucker, 1)})
    put(img, la, cx, by, (s, s * breathe(f, 50, 0.012)))
    lips = scr(cx, by, s, (440, 1080))
    crown = (tx + (765 - 750) * ts * math.cos(a) + 1270 * ts * math.sin(a), tb - 1270 * ts * math.cos(a))
    return img, lips, crown


@shot(31, 150, 1700)
def s31_kiss(f, n, C):
    k_kiss = C.h(151)
    go = step(f - k_kiss + 6, 12, 1.4)
    smooch = bump(f - k_kiss - 5, 1, 14)
    img, lips, crown = _kiss_scene(f, 0.0, 190 * (1 - go), 0.4 + 0.6 * go + 0.4 * smooch, shake=damp(f - k_kiss - 5, 1.6, 10, 0.2))
    fxl = FX()
    fxl.heart(f - k_kiss - 6, lips[0] - 30, lips[1] - 60, size=110, life=38, rise=220)
    fxl.shock_lines(f - k_kiss - 5, lips[0] - 10, lips[1], r=80, life=10, n=4, ang0=150)
    fxl.text('MWAH', 200, lips[1] + 300, size=96, t=f - k_kiss - 5, color=(255, 130, 160), angle=-9)
    return fx_over(img, fxl.done()), 1.0


@shot(32, 154, 1700)
def s32_leans_away(f, n, C):
    k_tree, k_leans, k_away = C.h(157), C.h(158), C.h(159)
    lean = -15 * step(f - k_leans + 4, 13, 2.0) - 7 * step(f - k_away, 11, 2.2)
    chase = 60 * ease((f - k_leans) / 20.0)                        # he just leans in further
    img, lips, crown = _kiss_scene(f, lean, -chase, 1.0 + 0.3 * math.sin(f * 0.5), shake=1.2 * math.sin(f * 1.9) * (1 if f > k_leans else 0.3))
    fxl = FX()
    for i in range(10):
        fxl.leaf(f - k_leans - (i % 4) * 2, crown[0] - 150 + (i * 97 % 300), crown[1] - 80 + (i * 41 % 200), 3 + (i % 4), 1 + i % 3, size=30 + i % 3 * 8,
                 life=60, spin=6 + i, g=0.2, seed=i * 1.7)
    for i in range(3):                                           # the tree sweats
        fxl.drop(f - k_leans - 6 - i * 12, crown[0] + 190, crown[1] + 40, size=34, life=26, vx=4, vy=-6, g=0.9)
    for i in range(4):
        fxl.heart(f - 4 - i * 16, lips[0] - 40, lips[1] - 40, size=56, life=34, rise=150, wobble=i * 2.0)
    img = fx_over(img, fxl.done())
    return cam(np.clip(img, 0, 1), 1.10, dx=-20, dy=60), 1.0


# ------------------------------------------------------------------ he calls it his tree anyway
A_THUMB = dict(bones={'head': ((800, 1400), ((800, 980), 450, 440)), 'thumb': ((1290, 1800), ((960, 1760), 210, 210))})


@shot(33, 160, 1720)
def s33_his_tree(f, n, C):
    R = rig('a_thumb', **A_THUMB)
    k_his, k_any = C.h(163), C.h(165)
    img = view(bgp('bg_river', 'v2/bg_forest.png', 10), 1.4, 0.55, 0.45).copy()
    ent = step(f, 11)
    lay = R.pose({'head': 3 * math.sin(2 * math.pi * f / 50) + bump(f - k_his, -5, 14) + bump(f - k_any, 4, 16),
                  'thumb': -4 + 4 * math.sin(2 * math.pi * f / 24) + bump(f - k_his, -10, 14)})
    s = 0.72
    cx, by = 545, 1962 + 90 * (1 - ent)
    put(img, lay, cx, by, (s, s * breathe(f, 50, 0.012)))
    fxl = FX()
    tx, ty = scr(cx, by, s, (330, 760))
    fxl.label(f - k_his, 'MINE', 330, 250, 225, 640, size=104, angle=-6)
    hx, hy = scr(cx, by, s, (960, 1700))
    for i in range(3):
        fxl.sparkle(f - k_his - 2 - i * 5, hx + 110 * math.cos(i * 2.1 - 1), hy - 150 + 110 * math.sin(i * 2.1 - 1), size=52, life=24)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ wears its leaves in his hair forever
A_CROWN = dict(bones={'head': ((810, 1700), ((810, 1300), 380, 330))})


@shot(34, 166, 1720)
def s34_crown(f, n, C):
    R = rig('a_crown', **A_CROWN)
    k_wears, k_hair, k_for = C.h(167), C.h(172), C.h(173)
    big = f >= k_for - 2
    img = view(bgp('bg_olympus', 'v3/bg_sky.png', 10), 1.3, 0.5, 0.4).copy()
    down = step(f - k_wears, 14, 2.0)                             # the wreath comes down onto his hair
    hold = 9 * (1 - down)
    s = 0.62
    cx, by = 540, 1960 + 3 * math.sin(2 * math.pi * f / 50)
    hx, hy = scr(cx, by, s, (810, 520))
    img = glow(img, hx, hy + 250, 620, (255, 226, 140), 0.25 + (0.4 if big else 0.0) + 0.05 * math.sin(f * 0.2))
    lay = R.pose({'head': 1.5 * math.sin(2 * math.pi * f / 64) + bump(f - k_hair, -3, 16)})
    put(img, lay, cx, by + 70 * (1 - down), (s, s * (0.97 + 0.03 * down) * breathe(f, 60, 0.012)))
    fxl = FX()
    for i in range(8):
        a = i * 0.8 + f * 0.02
        fxl.sparkle((f - k_wears - 8 - i * 9) % 60 if f > k_wears + 8 + i * 9 else -1, hx + 470 * math.cos(a), hy - 60 - abs(210 * math.sin(a)), size=50 + i % 3 * 14, life=26)
    for i in range(10):                                          # a few leaves drifting down
        fxl.leaf(f - 2 - i * 12, 80 + (i * 211 % 920), -40, -1 + i % 3, 5 + i % 3, size=30 + i % 4 * 6, life=200, spin=4 + i, g=0.03, seed=i * 1.4)
    img = fx_over(img, fxl.done())
    z = 1.08 if big else 1.0
    return cam(np.clip(img, 0, 1), z, dy=50 * (z - 1) / 0.08), 1.0
