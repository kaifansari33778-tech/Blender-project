"""Shots 35-51: the modern half (dating app), the lesson, the end card."""
import math, os
import numpy as np, cv2, skia
from engine import *
from shotreg import make
import ui
A_HUG_C = dict(bones={'head': ((900, 1460), ((940, 1220), 270, 260)), 'legs': ((860, 1900), ((640, 2010), 270, 250))}, scales={'crown': ((740, 540), 600, 480)})

SHOTS, shot = make()

SHEET = 'v3/sheet_modern_rgba.png'


def AV_G():
    return ui.avatar(SHEET, (1150, 960), 300, (255, 206, 84))


def AV_M():
    return ui.avatar(SHEET, (410, 960), 300, (120, 190, 255))


def rgb(a):
    return np.ascontiguousarray(a[..., :3])


# ------------------------------------------------------------------ you match with someone you really like
@shot(36, 181, 1560)
def s36_match(f, n, C):
    img = ui.match(f, AV_M(), AV_G(), k_match=C.h(182) - 6)
    fxl = FX()
    k = C.h(186)
    for i in range(12):
        a = i * 0.52
        fxl.heart(f - k - (i % 4) * 3, 540 + 330 * math.cos(a), 800 + 300 * math.sin(a), size=60 + (i * 17 % 40), life=44, rise=260, wobble=i * 1.3,
                  color=(255, 255, 255))
    return fx_over(rgb(img), fxl.done()), 1.0 + bump(f - C.h(182), 0.03, 12)


# ------------------------------------------------------------------ her replies are short and slow
@shot(37, 188, 1650)
def s37_replies(f, n, C):
    k_short, k_slow = C.h(191), C.h(193)
    items = [
        {'t': -40, 'side': 'me', 'text': 'Hey Maya! Loved your trek photos. Where was the last one taken? It looks unreal'},
        {'t': k_short, 'side': 'her', 'text': 'k', 'sub': '4 hours later', 'subcol': (255, 120, 120)},
        {'t': k_short + 22, 'side': 'me', 'text': 'Haha. So what do you do for fun?'},
        {'t': k_slow + 4, 'side': 'her', 'text': 'stuff', 'sub': 'next day', 'subcol': (255, 120, 120)},
    ]
    img = ui.chat(f, items, AV_G(), typing=[(4, k_short, 'her')])
    return rgb(img), 1.0


# ------------------------------------------------------------------ you text the next morning. and the next.
@shot(45, 223, 1650)
def s45_mornings(f, n, C):
    k_morn, k_and, k_next = C.h(228), C.h(229), C.h(230)
    items = [
        {'t': -60, 'side': 'note', 'text': 'MONDAY'},
        {'t': 4, 'side': 'me', 'text': 'Good morning! Hope your day goes great', 'sub': 'Delivered'},
        {'t': k_morn + 14, 'side': 'note', 'text': 'TUESDAY'},
        {'t': k_and, 'side': 'me', 'text': 'Morning :) saw this and thought of you', 'sub': 'Delivered'},
        {'t': k_next, 'side': 'note', 'text': 'WEDNESDAY'},
        {'t': k_next + 6, 'side': 'me', 'text': 'Hey, everything ok?', 'sub': 'Delivered'},
        {'t': k_next + 26, 'side': 'me', 'text': '??', 'sub': 'Delivered'},
    ]
    img = ui.chat(f, items, AV_G(), status='last seen recently')
    return rgb(img), 1.0


# ------------------------------------------------------------------ ...and she's gone
@shot(47, 238, 1650)
def s47_gone(f, n, C):
    k_gone = C.h(240)
    gone = f >= k_gone
    items = [
        {'t': -90, 'side': 'me', 'text': 'Good morning! Hope your day goes great', 'sub': 'Delivered'},
        {'t': -80, 'side': 'me', 'text': 'Hey, everything ok?', 'sub': 'Delivered'},
        {'t': -70, 'side': 'me', 'text': '??', 'sub': 'Not delivered' if gone else 'Delivered', 'subcol': (255, 90, 90) if gone else (140, 148, 170)},
        {'t': k_gone + 3, 'side': 'note', 'text': 'This person is no longer available.', 'col': (255, 110, 110)},
    ]
    img = ui.chat(f, items, AV_G(), name='Maya' if not gone else 'Unknown user', status='last seen recently' if not gone else '',
                  gone=gone, shake=damp(f - k_gone, 14, 7, 0.25))
    img = rgb(img)
    if gone:
        d = min(1.0, (f - k_gone) / 10.0)
        img[330:1740] *= (1 - 0.35 * d)
    fxl = FX()
    fxl.text('GONE', 540, 640, size=210, t=f - k_gone - 2, color=(255, 80, 80), angle=-7)
    out = fx_over(img, fxl.done())
    t = f - k_gone - 28
    if t >= 0 and os.path.exists('v3/m_stare_rgba.png'):            # cut: his face when he sees it
        out = rgb(ui._out(ui._surface((16, 18, 34), (52, 50, 86))[0]))
        R = rig('m_stare', {}, (), {'eyeL': ((560, 1230), 190, 190), 'eyeR': ((1110, 1250), 190, 190)})
        pop = 1 + 0.12 * bump(t, 1, 12)
        lay = R.pose({}, None, {'eyeL': (pop, pop), 'eyeR': (pop, pop)})
        sc_ = 0.56
        out = glow(out, 760, 1560, 520, (150, 200, 255), 0.4)
        put(out, lay, 540 + 3 * math.sin(t * 2.2) * max(0, 1 - t / 14.0), 1920 + (SH - 2720) * sc_, sc_)
        return out, 1.0 + 0.05 * ease(t / 40.0)
    return out, 1.0 + bump(f - k_gone, 0.04, 10)


# ------------------------------------------------------------------ end card
_HOST = {}


def _host(d):
    if d not in _HOST:
        p = '../../../assets/unlearn_host_suit.jpg'
        if not os.path.exists(p):
            p = '../../../assets/unlearn_host_cta.jpg'
        im = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB)
        h, w = im.shape[:2]
        side = min(h, w)
        y0 = int((h - side) * 0.3)
        x0 = (w - side) // 2
        im = cv2.resize(im[y0:y0 + side, x0:x0 + side], (d, d), interpolation=cv2.INTER_AREA)
        rgba = np.dstack([im, np.full((d, d), 255, np.uint8)])
        _HOST[d] = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType)
    return _HOST[d]


@shot(51, 270, 0)
def s51_end(f, n, C):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    x, y, r = 540, 640, 240
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (x, y + 200), 1150, [skia.Color(31, 74, 82), skia.Color(15, 42, 48), skia.Color(7, 21, 24)], [0, 0.5, 1])))
    fx_ = FX()
    fx_.surf, fx_.c = surf, c
    k = ease_out_back(f / 12.0, 1.8)
    c.save(); c.translate(x, y); c.scale(max(0.02, k), max(0.02, k)); c.translate(-x, -y)
    c.drawCircle(x + 8, y + 14, r + 18, fx_._paint(0xFF000000, 0.5))
    c.save()
    p = skia.Path(); p.addCircle(x, y, r)
    c.clipPath(p, doAntiAlias=True)
    c.drawImageRect(_host(2 * r), skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()
    c.drawCircle(x, y, r + 8, fx_._paint(0xFF1C1418, 1, 26))
    c.drawCircle(x, y, r + 8, fx_._paint(skia.Color(232, 184, 74), 1, 14))
    c.restore()
    ph = (f % 90) / 90.0                                         # one sparkle running round the ring
    a_ = math.radians(-90 + 360 * ph)
    fx_.sparkle(8, x + (r + 8) * math.cos(a_), y + (r + 8) * math.sin(a_), size=40, life=24)
    from fx import FONT_BIG
    cream = skia.Color(246, 236, 214)
    for txt, yy, sz, t0, col in [('FOLLOW', 1010, 70, C.h(270) - 2, skia.Color(232, 184, 74)), ('UNLEARN', 1170, 150, C.h(271) - 2, cream)]:
        t = f - t0
        if t < 0:
            continue
        kk = ease_out_back(t / 9.0, 2.2)
        font = skia.Font(FONT_BIG, sz)
        tw = font.measureText(txt)
        c.save(); c.translate(x, yy); c.scale(kk, kk)
        blob = skia.TextBlob.MakeFromString(txt, font)
        c.drawTextBlob(blob, -tw / 2, 0, fx_._paint(0xFF1C1418, 1, 20))
        c.drawTextBlob(blob, -tw / 2, 0, fx_._paint(col, 1))
        c.restore()
    t = f - C.h(272)
    if t >= 0:
        font = skia.Font(ui.F_UIB, 50)
        txt = 'FOR MORE STORIES LIKE THIS'
        tw = font.measureText(txt)
        c.drawString(txt, x - tw / 2, 1290 + 20 * (1 - ease(t / 10.0)), font, fx_._paint(cream, min(1.0, t / 8.0)))
    a = surf.makeImageSnapshot().toarray()
    return np.ascontiguousarray(a[..., [2, 1, 0]].astype(np.float32) / 255.0), 1.0


# ------------------------------------------------------------------ helpers for the modern figures
def room(name, f, n, z=1.15, px=0.5, py=0.5, blur=3, dark=(14, 18, 34), lite=(40, 44, 78)):
    """Room plate, or a plain dark wall while it is not generated yet."""
    if os.path.exists(f'v3/{name}.png'):
        return view(bgp(name, None, blur), z + 0.03 * f / max(1, n), px, py).copy()
    surf, c = ui._surface(dark, lite)
    return rgb(ui._out(surf))


def figure(img, name, f, s, cx, by, hits=(), bones=None, scales=None, sway=2.0, enter='up', pose=None, sc=None, tintc=None, rot=0.0, hit_amp=-4.0,
           shadow_w=0):
    """One drawing, alive: pops in, breathes, sways its head, nods on the stressed words."""
    b = dict(bones or {})
    R = rig(name, b, (), scales)
    ent = step(f, 11)
    ang = dict(pose or {})
    if 'head' in b:
        ang['head'] = ang.get('head', 0) + sway * math.sin(2 * math.pi * f / 56) + sum(bump(f - h, hit_amp, 13) for h in hits)
    lay = R.pose(ang, None, sc)
    if tintc is not None:
        lay = tint(lay, tintc)
    ox = {'left': -300, 'right': 300}.get(enter, 0) * (1 - ent)
    oy = (160 if enter == 'up' else 0) * (1 - ent) - sum(bump(f - h, 10, 12) for h in hits)
    if shadow_w:
        shadow(img, cx + ox, by + 4, shadow_w, 0.35)
    put(img, lay, cx + ox, by + oy, (s, s * breathe(f, 56, 0.014)), rot=rot)
    return cx + ox, by + oy


# ------------------------------------------------------------------ we do the same thing in dating
M_SOFA = dict(bones={'head': ((960, 1240), ((1010, 960), 290, 290)), 'phone': ((800, 1300), ((690, 1130), 150, 170))},
              scales={'eyeL': ((860, 990), 60, 50), 'eyeR': ((1025, 1000), 60, 50)})


@shot(35, 174, 1640)
def s35_same_thing(f, n, C):
    img = room('bg_room', f, n, 1.12, 0.5, 0.55)
    k_dating = C.h(180)
    beat = max(0.0, math.sin(2 * math.pi * f / 20.0)) ** 2
    s = 0.74
    cx, by = 540, 1560 + (SH - 2108) * s
    px, py = scr(cx, by, s, (700, 1080))
    img = glow(img, px + 120, py - 60, 380, (150, 200, 255), 0.42 + 0.05 * math.sin(f * 0.4))     # phone light on his face
    figure(img, 'm_sofa', f, s, cx, by, hits=[k_dating], pose={'phone': 2.5 * math.sin(2 * math.pi * f / 26)},
           sc={'eyeL': (1 + 0.25 * beat, 1 + 0.25 * beat), 'eyeR': (1 + 0.25 * beat, 1 + 0.25 * beat)}, enter=None, shadow_w=1000 * s, **M_SOFA)
    fxl = FX()
    for i in range(7):
        fxl.heart(f - 4 - i * 13, px + 30 + (i * 53 % 120), py - 120, size=46 + (i * 17 % 30), life=50, rise=420, wobble=i * 1.9)
    fxl.label(f - k_dating + 2, 'YOU', 250, 520, 420, 760, size=110, angle=-7)
    return fx_over(img, fxl.done()), 1.0


M_EXCITED = dict(bones={'head': ((900, 1480), ((930, 960), 500, 500)), 'fist': ((300, 1560), ((250, 760), 210, 560))},
                 scales={'mouth': ((810, 1170), 210, 160)})


@shot(136, 185, 1700)
def s36b_really_like(f, n, C):
    surf, c = ui._surface((236, 64, 110), (255, 140, 96))
    img = rgb(ui._out(surf))
    img = glow(img, 540, 800, 900, (255, 230, 200), 0.35)
    k_really, k_like = C.h(186), C.h(187)
    pump = bump(f - k_really, 1, 12) + bump(f - k_like, 1, 12)
    cx, by = figure(img, 'm_excited', f, 0.74, 580, 1962, hits=[k_really, k_like], pose={'fist': -6 * pump + 3 * math.sin(f * 0.5)},
                    sc={'mouth': (1, 0.9 + 0.12 * abs(math.sin(f * 0.45)))}, hit_amp=4.0, **M_EXCITED)
    fxl = FX()
    fx_, fy_ = scr(cx, by, 0.74, (225, 450))
    for h in (k_really, k_like):
        fxl.shock_lines(f - h, fx_, fy_ - 20, r=130, life=10, n=5, ang0=-150)
    for i in range(8):
        fxl.heart(f - 2 - i * 8, 140 + (i * 257 % 820), 1500 - (i * 131 % 500), size=60 + (i * 23 % 40), life=46, rise=420, wobble=i, color=(255, 255, 255))
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ so you list everything
M_TYPE = dict(bones={'head': ((840, 1360), ((810, 1000), 430, 430)), 'tap': ((860, 1800), ((640, 1650), 180, 160))},
              scales={})


def _mini_bubble(fxl, t, x, y, w, life=40, rise=520, lines=3):
    """A little blue message flying up off the phone."""
    if t < 0 or t > life:
        return
    k = ease_out_back(t / 7.0, 2.0)
    u = t / life
    a = 1.0 if u < 0.75 else (1 - u) / 0.25
    yy = y - rise * ease(u)
    h = 34 + 26 * lines
    fxl.c.save()
    fxl.c.translate(x, yy)
    fxl.c.rotate(-6 + 12 * ((x * 7) % 10) / 10.0)
    fxl.c.scale(k, k)
    r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
    fxl.c.drawRoundRect(r, 26, 26, fxl._paint(0xFF1C1418, a, 10))
    fxl.c.drawRoundRect(r, 26, 26, fxl._paint(skia.Color(46, 125, 246), a))
    for i in range(lines):
        ww = w - 50 - (30 if i == lines - 1 else 0) - (i * 13 % 24)
        fxl.c.drawLine(-w / 2 + 24, -h / 2 + 28 + i * 26, -w / 2 + 24 + ww, -h / 2 + 28 + i * 26, fxl._paint(0xFFFFFFFF, a * 0.9, 9))
    fxl.c.restore()


@shot(38, 194, 1700)
def s38_list(f, n, C):
    img = room('bg_room', f, n, 1.5, 0.5, 0.4, blur=8)
    k_list, k_every = C.h(196), C.h(197)
    tap = math.sin(f * 1.5)
    s = 0.72
    img = glow(img, 300, 1150, 420, (150, 200, 255), 0.35)
    cx, by = figure(img, 'm_type', f, s, 620, 1962, hits=[k_list, k_every], pose={'tap': 5 * tap}, sway=1.5, **M_TYPE)
    fxl = FX()
    px, py = scr(cx, by, s, (300, 1560))
    for i in range(12):
        _mini_bubble(fxl, f - 5 - i * 7, px - 150 + (i * 97 % 200), py - 60, 190 + (i * 53 % 130), lines=2 + i % 3)
    hx, hy = scr(cx, by, s, (960, 760))
    for i in range(5):
        fxl.drop(f - 3 - i * 13, hx, hy, size=26, life=22, vx=8, vy=-8, g=0.9)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ your job, your gym, your plans
def burst_bg(f, c0, c1, cx=540, cy=900, n=14):
    """Flat colour with slowly turning rays: a loud card behind a quick pose."""
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.Color(*c0))
    p = skia.Paint(AntiAlias=True, Color=skia.Color(*c1))
    for i in range(n):
        a0 = math.radians(f * 0.35 + i * 360.0 / n)
        a1 = a0 + math.radians(180.0 / n)
        path = skia.Path()
        path.moveTo(cx, cy)
        path.lineTo(cx + 2600 * math.cos(a0), cy + 2600 * math.sin(a0))
        path.lineTo(cx + 2600 * math.cos(a1), cy + 2600 * math.sin(a1))
        path.close()
        c.drawPath(path, p)
    img = rgb(ui._out(surf))
    return glow(img, cx, cy, 800, (255, 255, 255), 0.22)


M_SUIT = dict(bones={'head': ((990, 1060), ((990, 700), 400, 400))})
M_GYM = dict(bones={'head': ((760, 1500), ((750, 1180), 350, 350)), 'lift': ((1050, 1500), ((1200, 700), 340, 420))})


def _brag(img, name, f, C, wi, spec, s=0.72, cx=540, by=1962, pose=None):
    hit = C.h(wi)
    return figure(img, name, f, s, cx, by, hits=[hit], pose=pose, hit_amp=3.0, enter='up', **spec)


@shot(39, 198, 1700)
def s39_job(f, n, C):
    img = burst_bg(f, (26, 44, 96), (36, 60, 126))
    cx, by = _brag(img, 'm_suit', f, C, 199, M_SUIT, s=0.66)
    fxl = FX()
    bx, by_ = scr(cx, by, 0.72, (300, 900))
    for i in range(3):
        fxl.sparkle(f - 6 - i * 5, bx - 60 + i * 70, by_ - 120 + (i % 2) * 90, size=54, life=24)
    return fx_over(img, fxl.done()), 1.0 + bump(f, 0.04, 10)


@shot(40, 200, 1700)
def s40_gym(f, n, C):
    img = burst_bg(f, (150, 36, 40), (186, 52, 52))
    cx, by = _brag(img, 'm_gym', f, C, 201, M_GYM, pose={'lift': 3 * math.sin(f * 0.5) - 4 * bump(f - C.h(201), 1, 12)})
    fxl = FX()
    dx, dy = scr(cx, by, 0.72, (1230, 620))
    fxl.shock_lines(f - C.h(201), dx, dy - 40, r=190, life=10, n=5, ang0=-150)
    for i in range(3):
        fxl.drop(f - 4 - i * 9, cx - 60, by - 1560 * 0.72 + 120, size=24, life=22, vx=-7, vy=-7, g=0.9)
    return fx_over(img, fxl.done()), 1.0 + bump(f, 0.04, 10)


M_PLANS = dict(bones={'head': ((930, 1300), ((930, 880), 460, 460))})


@shot(41, 202, 1700)
def s41_plans(f, n, C):
    img = burst_bg(f, (30, 104, 74), (44, 132, 92))
    cx, by = _brag(img, 'm_plans', f, C, 203, M_PLANS)
    fxl = FX()
    for i in range(4):
        fxl.sparkle(f - 6 - i * 5, 200 + i * 60, 1050 + (i % 2) * 260, size=50, life=24)
    return fx_over(img, fxl.done()), 1.0 + bump(f, 0.04, 10)


# ------------------------------------------------------------------ you ask her out. she's busy.
M_ASK = dict(bones={'head': ((810, 1460), ((810, 1120), 390, 370)), 'tix': ((480, 1800), ((250, 1620), 180, 180))})
G_BUSY = dict(bones={'hand': ((1230, 1900), ((1320, 1500), 190, 230))})
PINK = dict(dark=(60, 28, 52), lite=(120, 62, 96))


@shot(43, 209, 1700)
def s43_ask(f, n, C):
    img = room('bg_room', f, n, 1.4, 0.5, 0.45, blur=8)
    k_ask, k_out = C.h(210), C.h(212)
    s = 0.74
    cx, by = figure(img, 'm_ask', f, s, 560, 2366, hits=[k_ask, k_out], pose={'tix': 4 * math.sin(f * 0.5) - 8 * bump(f - k_out, 1, 14)},
                    enter='right', **M_ASK)
    fxl = FX()
    tx, ty = scr(cx, by, s, (240, 1560))
    for i in range(3):
        fxl.sparkle(f - k_ask - i * 5, tx - 40 + i * 50, ty - 130 + (i % 2) * 60, size=50, life=24)
    fxl.bubble(f - k_ask, 'Movie on Friday?', 400, 500, size=64, tail=(520, 700), angle=-4)
    hx, hy = scr(cx, by, s, (1000, 900))
    fxl.drop(f - 8, hx, hy, size=24, life=24, vx=5, vy=-7, g=0.8)
    return fx_over(img, fxl.done()), 1.0


@shot(143, 213, 1700)
def s43b_busy(f, n, C):
    img = room('bg_girlroom', f, n, 1.4, 0.5, 0.45, blur=8, **PINK)
    k_busy = C.h(214)
    s = 0.72
    cx, by = figure(img, 'g_busy', f, s, 520, 1962, hits=[], pose={'hand': 5 * math.sin(f * 0.6) + 6 * bump(f - k_busy, 1, 12)}, enter='left', **G_BUSY)
    fxl = FX()
    px, py = scr(cx, by, s, (1320, 1420))
    fxl.shock_lines(f - k_busy, px, py - 60, r=140, life=10, n=4, ang0=-140)
    fxl.bubble(f - 3, 'busy rn', 640, 470, size=70, tail=(520, 700), angle=5, fill=(48, 54, 72))
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ you offer another day. I'll let you know.
M_CAL = dict(bones={'head': ((1050, 1600), ((1050, 1270), 370, 360)), 'point': ((960, 1950), ((740, 1800), 190, 170))})
G_SHRUG = dict(bones={'handL': ((430, 1900), ((200, 1790), 210, 150)), 'handR': ((1130, 1900), ((1350, 1770), 210, 150))})


@shot(44, 215, 1700)
def s44_another_day(f, n, C):
    img = room('bg_room', f, n, 1.4, 0.55, 0.45, blur=8)
    k_other, k_day = C.h(217), C.h(218)
    s = 0.72
    cx, by = figure(img, 'm_calendar', f, s, 560, 1962, hits=[k_other, k_day], pose={'point': 5 * math.sin(f * 0.7) - 6 * bump(f - k_day, 1, 12)},
                    enter='right', **M_CAL)
    fxl = FX()
    px, py = scr(cx, by, s, (500, 1650))
    fxl.shock_lines(f - k_day, px, py, r=90, life=10, n=4, ang0=-170)
    fxl.bubble(f - k_other + 4, 'Saturday then?', 420, 470, size=64, tail=(620, 700), angle=-4)
    hx, hy = scr(cx, by, s, (1300, 1100))
    for i in range(2):
        fxl.drop(f - 6 - i * 16, hx, hy, size=24, life=24, vx=6, vy=-7, g=0.8)
    return fx_over(img, fxl.done()), 1.0


@shot(144, 219, 1700)
def s44b_let_you_know(f, n, C):
    img = room('bg_girlroom', f, n, 1.4, 0.5, 0.45, blur=8, **PINK)
    k_know = C.h(222)
    up = step(f - 2, 12, 2.2) - 0.4 * bump(f - k_know, 1, 14)
    s = 0.72
    cx, by = figure(img, 'g_shrug', f, s, 540, 1962, hits=[], pose={'handL': 7 * up, 'handR': -7 * up}, enter='left', **G_SHRUG)
    fxl = FX()
    fxl.bubble(f - 5, "i'll let u know", 600, 480, size=66, tail=(520, 720), angle=4, fill=(48, 54, 72))
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ she sends back: haha, nice
GB = (109, 882, 1328, 1031)


@shot(42, 204, 1640)
def s42_haha_nice(f, n, C):
    img = room('bg_girlroom', f, n, 1.15, 0.5, 0.55, blur=3, **PINK)
    k_haha, k_nice = C.h(207), C.h(208)
    R = rig('g_bored', {'feet': ((1090, 1250), ((1230, 1120), 190, 140))})
    s = 1000.0 / GB[2]
    cx = 540 + (SW / 2 - (GB[0] + GB[2] / 2)) * s
    by = 1500 + (SH - (GB[1] + GB[3])) * s
    lay = R.pose({'feet': 7 * math.sin(2 * math.pi * f / 50)})                 # feet swinging lazily
    shadow(img, 540, 1505, 900, 0.3)
    put(img, lay, cx, by, (s, s * breathe(f, 70, 0.008)))
    px, py = scr(cx, by, s, (GB[0] + 0.33 * GB[2], GB[1] + 0.62 * GB[3]))
    img = glow(img, px, py - 40, 260, (160, 205, 255), 0.35)
    fxl = FX()
    fxl.bubble(f - k_haha, 'haha', 300, 600, size=100, tail=(px - 30, py - 330), angle=-5, fill=(48, 54, 72))
    fxl.bubble(f - k_nice, 'nice', 700, 520, size=100, angle=4, fill=(48, 54, 72))
    for i in range(3):                                           # bored Zs
        fxl.text('z', px + 520 + i * 50, py - 330 - i * 70 - 0.6 * ((f + i * 20) % 60), size=60 + i * 16, t=(f + i * 20) % 60, color=(200, 205, 230))
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ the harder you chase...
_STREET = {}
GY = 1650                                                            # pavement line on screen


def street(f, speed, start=0.0, blur=2, z=1.25):
    """Endless side-scrolling street (mirrored); plain dusk gradient until the plate exists."""
    if not os.path.exists('v3/bg_street.png'):
        surf, c = ui._surface((24, 26, 48), (86, 70, 96))
        return rgb(ui._out(surf))
    key = (blur, z)
    if key not in _STREET:
        P = bgp('bg_street', None, blur)
        P = cv2.resize(P, None, fx=H * z / P.shape[0], fy=H * z / P.shape[0], interpolation=cv2.INTER_CUBIC)
        y0 = P.shape[0] - H
        P = P[y0:y0 + H]
        _STREET[key] = np.ascontiguousarray(np.concatenate([P, P[:, ::-1], P], 1))
    plate = _STREET[key]
    per = plate.shape[1] * 2 // 3
    return scroll(plate, (start - speed * f) % per).copy()


def _walker(img, name, f, s, x, bbox, period, bob, lean=0.0, sh=0.3, bones=None, pose=None):
    """A walking/running drawing: bobs on its stride, leans, keeps a contact shadow."""
    R = rig(name, dict(bones or {}), (), None)
    w = 2 * math.pi * f / period
    lay = R.pose(dict(pose or {}))
    bx0, by0, bx1, by1 = bbox
    cx = x + (SW / 2 - (bx0 + bx1) / 2) * s
    by = GY + (SH - by1) * s - abs(math.sin(w)) * bob
    shadow(img, x, GY + 6, (bx1 - bx0) * s * 0.8, sh)
    put(img, lay, cx, by, s, rot=lean + 1.2 * math.sin(2 * w))
    return cx, by


RUN_BB = (70, 677, 1461, 2080)
WALK_BB = (307, 479, 1222, 2241)
CALM_BB = (249, 351, 1249, 2394)
OFF_BB = (285, 301, 1305, 2440)
TREE_BB = (115, 211, 1378, 2550)
M_RUN = {'head': ((975, 1190), ((950, 980), 300, 290))}


@shot(48, 241, 1740)
def s48_harder(f, n, C):
    k_hard, k_chase = C.h(242), C.h(244)
    sp = 20.0 + 14.0 * ease(f / n)
    img = street(f, 0, 600 - 20.0 * f - 7.0 * n * ease(f / n) ** 2)
    img[..., :3] = cv2.blur(img[..., :3], (int(sp * 0.7) | 1, 1))
    fxl = FX()
    for k in range(0, 14):
        f0 = k * 6
        fxl.dust(f - f0, 900 + sp * (f - f0) * 0.5, GY + 4, size=56, life=20, drift=(30, -14))
    img = fx_over(img, fxl.done())
    gs = 0.30 - 0.05 * ease(f / n)                                # she gets further the harder he runs
    _walker(img, 'g_walk', f, gs, 250 - 60 * ease(f / n), WALK_BB, 34, 8, sh=0.25)
    cx, by = _walker(img, 'm_run', f, 0.52, 700 + 5 * math.sin(f * 1.3), RUN_BB, 12, 24, lean=-3, bones=M_RUN,
                     pose={'head': 2 * math.sin(2 * math.pi * f / 12)})
    fxt = FX()
    for k in range(5):
        fxt.drop(f - 3 - k * 11, cx + 170, by - 1500 * 0.52, size=22, life=20, vx=13, vy=-6, g=0.9)
    fxt.speed_lines(f, region=(0, 700, W, 1500), n=8, alpha=0.35)
    return fx_over(img, fxt.done()), 1.0 + bump(f - k_hard, 0.04, 14) + bump(f - k_chase, 0.03, 14)


@shot(148, 246, 1740)
def s48b_further(f, n, C):
    k_push, k_away = C.h(249), C.h(251)
    img = street(f, 5.0, 1500, blur=3, z=1.4)
    far = ease((f - k_push + 14) / 40.0)                             # he drops back as the words land
    ms = 0.24 - 0.10 * far
    _walker(img, 'm_run', f, ms, 800 + 80 * far, RUN_BB, 12, 8, lean=-3, sh=0.2)
    cx, by = _walker(img, 'g_walk', f, 0.62, 330, WALK_BB, 32, 14, sh=0.32)
    fxl = FX()
    fxl.label(f - k_away, 'YOU', 800, 800, 880, GY - 320, size=70, angle=4)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ stop listing. stop chasing.
M_CALM = dict(bones={'head': ((840, 1090), ((840, 810), 330, 320)), 'hand': ((560, 1390), ((390, 1190), 180, 200))})


@shot(49, 252, 1740)
def s49_stop_listing(f, n, C):
    img = room('bg_room', f, n, 1.3, 0.5, 0.5, blur=8)
    k_back, k_stop, k_list = C.h(255), C.h(257), C.h(258)
    s = 0.56
    cx = 540 + (SW / 2 - (CALM_BB[0] + CALM_BB[2]) / 2) * s
    shadow(img, 540, 1704, 520, 0.3)
    figure(img, 'm_calm', f, s, cx, 1700 + (SH - CALM_BB[3]) * s, hits=[k_stop], hit_amp=3.0,
           pose={'hand': 6 * math.sin(2 * math.pi * f / 40) - 10 * bump(f - k_stop, 1, 14)}, **M_CALM)
    fxl = FX()
    for i, wd in enumerate(('MY JOB', 'MY GYM', 'MY PLANS')):
        t = f - 4 - i * 5
        if t > 0:
            y = 215 + i * 100
            fxl.text(wd, 540, y, size=84, t=t, color=(255, 255, 255))
    out = fx_over(img, fxl.done())
    t = f - k_stop
    if t > 0:                                                        # the list gets struck out
        p = min(1.0, t / 8.0)
        for i in range(3):
            y = 236 + i * 100
            cv2.line(out, (270, y + 6), (int(270 + 540 * p), y - 6), (0.16, 0.14, 0.14, 1.0)[:out.shape[2]], 26, cv2.LINE_AA)
            cv2.line(out, (270, y + 6), (int(270 + 540 * p), y - 6), (0.92, 0.16, 0.16, 1.0)[:out.shape[2]], 14, cv2.LINE_AA)
    return out, 1.0 + bump(f - k_list, 0.03, 12)


@shot(50, 259, 1740)
def s50_stop_chasing(f, n, C):
    k_chase = C.h(260)
    img = street(f, -4.0, 900, blur=3, z=1.3)
    cx, by = _walker(img, 'm_walkoff', f, 0.58, 430 + 2.2 * f, OFF_BB, 30, 12, sh=0.32)
    fxl = FX()
    for i in range(3):
        fxl.sparkle(f - k_chase - i * 5, cx + 300 + i * 60, by - 1250 + (i % 2) * 90, size=54, life=26)
    return fx_over(img, fxl.done()), 1.0


# ------------------------------------------------------------------ ...or all you'll be left holding is a tree
@shot(52, 261, 1740)
def s52_holding_a_tree(f, n, C):
    img = view(bgp('bg_park', 'v2/bg_forest.png', 5), 1.2 + 0.03 * f / n, 0.5, 0.5).copy()
    k_is, k_tree = C.h(267), C.h(269)
    j = ease((f - k_is + 8) / 14.0)                                  # he slides over: room for the other one
    s = 0.58 - 0.16 * j
    x = 540 + 250 * j
    floor = 1640
    R = rig('m_hug_tree', {'head': ((880, 1420), ((880, 1230), 250, 240))}, (), None)
    lay = R.pose({'head': 2.5 * math.sin(2 * math.pi * f / 46)})
    cx = x + (SW / 2 - (TREE_BB[0] + TREE_BB[2]) / 2) * s
    by = floor + (SH - TREE_BB[3]) * s
    shadow(img, x, floor + 4, 620 * s, 0.35)
    put(img, lay, cx, by, (s, s * breathe(f, 60, 0.01)))
    fxl = FX()
    tx, ty = scr(cx, by, s, (900, 1330))
    for k in range(4):
        fxl.drop(f - 10 - k * 22, tx + 40, ty + 60, size=22, life=26, vx=2, vy=2, g=0.8)
    if j > 0:
        RA = rig('a_hug_tree', **A_HUG_C)
        sa = 0.40
        ax = 265 - 520 * (1 - step(f - k_is + 6, 12))
        la = RA.pose({'head': 2 * math.sin(2 * math.pi * f / 50)})
        shadow(img, ax, floor + 4, 480 * sa, 0.35)
        put(img, la, ax + 20, floor + (SH - 2594) * sa, sa)
    fxl.label(f - k_tree, 'ALSO A TREE', 540, 560, 760, 880, size=80, angle=-5)
    return fx_over(img, fxl.done()), 1.0 + bump(f - k_tree, 0.04, 14)


# ------------------------------------------------------------------ until one day you open the app
BED_BB = (54, 747, 1476, 2105)


@shot(46, 231, 1700)
def s46_open_the_app(f, n, C):
    img = room('bg_room', f, n, 1.25, 0.45, 0.6, blur=6)
    img[..., :3] *= 0.8
    k_open, k_app = C.h(235), C.h(237)
    s = 0.68
    R = rig('m_bed', {'phone': ((640, 1330), ((540, 1130), 170, 190))}, (), None)
    lay = R.pose({'phone': -5 * step(f - k_open, 10)})
    x, floor = 540, 1560
    cx = x + (SW / 2 - (BED_BB[0] + BED_BB[2]) / 2) * s
    by = floor + (SH - BED_BB[3]) * s
    shadow(img, x, floor - 30, 900, 0.3)
    put(img, lay, cx, by, (s, s * breathe(f, 70, 0.008)))
    px, py = scr(cx, by, s, (560, 1100))
    img = glow(img, px + 60, py, 300, (150, 200, 255), 0.22 + 0.3 * step(f - k_open, 8))
    fxl = FX()
    fxl.shock_lines(f - k_app, px - 30, py - 120, r=120, life=10, n=4, ang0=-150)
    fxl.text('7:02 AM', 540, 470, size=92, t=f - 3, color=(255, 236, 170))
    return fx_over(img, fxl.done()), 1.0 + 0.03 * ease(f / n)
