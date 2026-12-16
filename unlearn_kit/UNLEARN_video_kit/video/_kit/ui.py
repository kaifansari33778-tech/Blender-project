"""Code-drawn phone screens for the modern half: a dating-app match screen and a chat.
Everything is drawn per frame with skia so bubbles can pop, slide and type."""
import math
import numpy as np, cv2, skia
from fx import FX, FONT_BIG, INK, ease_out_back, ease, W, H

from fonts import face
F_UI, F_UIB = face('ui'), face('uib')
ME = skia.Color(46, 125, 246)
HER = skia.Color(48, 54, 72)
BG0, BG1 = (14, 18, 30), (24, 28, 44)


def _surface(c0=BG0, c1=BG1):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.Color(*c0), skia.Color(*c1)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    return surf, c


def _out(surf):
    a = surf.makeImageSnapshot().toarray()
    return np.ascontiguousarray(a[..., [2, 1, 0, 3]].astype(np.float32) / 255.0)


def _paint(color, alpha=1.0, stroke=0.0):
    p = skia.Paint(AntiAlias=True, Color=color)
    p.setAlphaf(float(min(1.0, max(0.0, alpha))))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


_AV = {}


def avatar(path, centre, r, bg=(255, 206, 84), size=300):
    """Round avatar cut from a character sheet (straight-alpha float RGBA drawing)."""
    k = (path, centre, r, bg, size)
    if k not in _AV:
        from comp import load_rgba
        im = load_rgba(path)
        x, y = centre
        crop = im[max(0, y - r):y + r, max(0, x - r):x + r]
        crop = cv2.resize(crop, (size, size), interpolation=cv2.INTER_AREA)
        out = np.zeros((size, size, 4), np.float32)
        out[..., :3] = np.array(bg, np.float32) / 255.0
        a = crop[..., 3:4]
        out[..., :3] = out[..., :3] * (1 - a) + crop[..., :3] * a
        yy, xx = np.mgrid[0:size, 0:size]
        m = np.clip(size / 2 - np.hypot(xx - size / 2 + 0.5, yy - size / 2 + 0.5), 0, 1)
        out[..., 3] = m
        u8 = (np.clip(out, 0, 1) * 255).astype(np.uint8)
        _AV[k] = skia.Image.fromarray(np.ascontiguousarray(u8), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _AV[k]


def _draw_avatar(c, im, x, y, d, ring=INK, alpha=1.0, grey=False):
    c.drawCircle(x, y, d / 2 + 7, _paint(ring, alpha))
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(alpha)
    if grey:
        p.setColorFilter(skia.ColorFilters.Matrix([0.33, 0.33, 0.33, 0, 0.05] * 3 + [0, 0, 0, 1, 0]))
    c.drawImageRect(im, skia.Rect.MakeXYWH(x - d / 2, y - d / 2, d, d), skia.SamplingOptions(skia.FilterMode.kLinear), p)


def _wrap(text, font, maxw):
    lines, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if font.measureText(t) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def chat(f, items, av=None, name='Maya', status='online', gone=False, bottom=1540, typing=None, shake=0.0):
    """items: dicts {t, side ('me'|'her'|'note'), text, [sub], [col]} in time order.
    typing: list of (t0, t1, side) spans showing the three bouncing dots. Returns float RGB."""
    surf, c = _surface()
    font = skia.Font(F_UI, 54)
    small = skia.Font(F_UI, 34)
    # ---- message list, stacked from the bottom; each new one pushes the rest up smoothly
    rows = []
    for it in items:
        t = f - it['t']
        if t < 0:
            continue
        if it['side'] == 'note':
            h = 86
        else:
            lines = _wrap(it['text'], font, 640)
            h = 70 * len(lines) + 56 + (44 if it.get('sub') else 0)
        rows.append((it, t, h))
    for (t0, t1, side) in (typing or []):
        if t0 <= f < t1:
            rows.append(({'side': side, 'typing': True}, f - t0, 126))
    y = bottom
    for it, t, h in reversed(rows):
        grow = ease(t / 8.0)
        y -= (h + 26) * grow
        k = ease_out_back(t / 9.0, 2.0)
        if it['side'] == 'note':
            tw = small.measureText(it['text'])
            c.drawString(it['text'], W / 2 - tw / 2, y + 52, small, _paint(skia.Color(*it.get('col', (150, 158, 180))), min(1, t / 6.0)))
            continue
        me = it['side'] == 'me'
        if it.get('typing'):
            bw, bh = 190, 100
        else:
            lines = _wrap(it['text'], font, 640)
            bw = max(font.measureText(l) for l in lines) + 84
            bh = 70 * len(lines) + 56
        x0 = W - 50 - bw if me else 50
        ax = W - 50 if me else 50                                 # pops out of its own corner
        c.save()
        c.translate(ax, y + bh)
        c.scale(max(0.05, k), max(0.05, k))
        c.translate(-ax, -(y + bh))
        col = it.get('fill', ME if me else HER)
        c.drawRoundRect(skia.Rect.MakeXYWH(x0, y, bw, bh), 46, 46, _paint(col))
        if it.get('typing'):
            for i in range(3):
                dy = -12 * max(0.0, math.sin(t * 0.32 - i * 0.9))
                c.drawCircle(x0 + 55 + i * 40, y + bh / 2 + dy, 13, _paint(skia.Color(190, 196, 214)))
        else:
            for i, l in enumerate(lines):
                c.drawString(l, x0 + 42, y + 78 + 70 * i, font, _paint(skia.ColorWHITE))
        c.restore()
        if it.get('sub'):
            tw = small.measureText(it['sub'])
            c.drawString(it['sub'], (W - 60 - tw) if me else 60, y + bh + 40, small,
                         _paint(skia.Color(*it.get('subcol', (140, 148, 170))), min(1, max(0, (t - 8) / 6.0))))
    # ---- header
    c.drawRect(skia.Rect.MakeWH(W, 330), _paint(skia.Color(20, 24, 38)))
    c.drawLine(0, 330, W, 330, _paint(skia.Color(44, 50, 70), 1, 3))
    c.drawLine(88, 205, 58, 235, _paint(skia.Color(120, 170, 255), 1, 9))
    c.drawLine(58, 235, 88, 265, _paint(skia.Color(120, 170, 255), 1, 9))
    if av is not None:
        _draw_avatar(c, av, 210, 235, 130, ring=skia.Color(60, 66, 90), grey=gone)
    nf = skia.Font(F_UIB, 58)
    c.drawString(name, 310, 232, nf, _paint(skia.ColorWHITE))
    if status:
        scol = skia.Color(90, 220, 130) if status == 'online' else skia.Color(140, 148, 170)
        if status == 'online':
            c.drawCircle(322, 276, 10, _paint(scol))
        c.drawString(status, 344 if status == 'online' else 310, 288, small, _paint(scol))
    # ---- input bar
    c.drawRect(skia.Rect.MakeXYWH(0, 1740, W, 180), _paint(skia.Color(20, 24, 38)))
    c.drawRoundRect(skia.Rect.MakeXYWH(40, 1770, W - 80, 100), 50, 50, _paint(skia.Color(40, 46, 64)))
    c.drawString('Message...', 90, 1836, skia.Font(F_UI, 44), _paint(skia.Color(120, 128, 150)))
    out = _out(surf)
    if shake:
        M = np.float32([[1, 0, shake], [0, 1, 0]])
        out = cv2.warpAffine(out, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return out


def match(f, av_me, av_her, k_match=0):
    """Dating-app match screen: the two avatars slide together, bump, and the words pop."""
    surf, c = _surface((236, 64, 110), (255, 140, 96))
    for i in range(14):                                           # soft floating hearts in the background
        x = (i * 263) % W
        y = (H + 200 - ((f * (2.2 + i % 4) + i * 331) % (H + 400)))
        s = 40 + (i * 37 % 60)
        p = skia.Path()
        p.moveTo(x, y + s * 0.9)
        p.cubicTo(x - s * 1.5, y - s * 0.3, x - s * 0.5, y - s, x, y - s * 0.3)
        p.cubicTo(x + s * 0.5, y - s, x + s * 1.5, y - s * 0.3, x, y + s * 0.9)
        c.drawPath(p, _paint(skia.ColorWHITE, 0.16))
    t = f - k_match
    slide = ease_out_back((f - 2) / 14.0, 1.6)
    bumpk = math.exp(-max(0, f - 16) / 6.0) * math.sin(max(0, f - 16) * 0.9) * 10 if f > 16 else 0
    d = 380
    y = 760
    _draw_avatar(c, av_me, 540 - 170 - 600 * (1 - slide) + bumpk, y, d, ring=skia.ColorWHITE)
    _draw_avatar(c, av_her, 540 + 170 + 600 * (1 - slide) - bumpk, y, d, ring=skia.ColorWHITE)
    # heart badge between them
    hb = ease_out_back((f - 15) / 9.0, 2.6) * (1 + 0.08 * math.sin(f * 0.5))
    if f > 15:
        c.save(); c.translate(540, y + 150); c.scale(hb, hb)
        c.drawCircle(0, 0, 84, _paint(skia.ColorWHITE))
        s = 46
        p = skia.Path()
        p.moveTo(0, s * 0.95)
        p.cubicTo(-s * 1.6, -s * 0.2, -s * 0.6, -s * 1.1, 0, -s * 0.3)
        p.cubicTo(s * 0.6, -s * 1.1, s * 1.6, -s * 0.2, 0, s * 0.95)
        c.drawPath(p, _paint(skia.Color(240, 60, 100)))
        c.restore()
    for i, (txt, yy, sz, t0) in enumerate([("IT'S A", 1150, 120, 8), ('MATCH!', 1320, 190, 13)]):
        tt = t - t0
        if tt < 0:
            continue
        k = ease_out_back(tt / 9.0, 2.4)
        font = skia.Font(FONT_BIG, sz)
        tw = font.measureText(txt)
        c.save(); c.translate(540, yy); c.rotate(-4); c.scale(k, k)
        blob = skia.TextBlob.MakeFromString(txt, font)
        c.drawTextBlob(blob, -tw / 2, 0, _paint(INK, 1, 22))
        c.drawTextBlob(blob, -tw / 2, 0, _paint(skia.ColorWHITE))
        c.restore()
    return _out(surf)
