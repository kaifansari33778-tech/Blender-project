"""UNLEARN end card. Starts on the last spoken "Follow" of words.json; nothing to edit."""
import math, os, json
import numpy as np, cv2, skia
from engine import *
from shotreg import make
import ui

SHOTS, shot = make()
_W = [x["w"].strip(".,!?").lower() for x in json.load(open("../words.json"))]
K = max(i for i, w in enumerate(_W) if w == "follow")          # follow / unlearn / for ...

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


@shot(999, K, 0)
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
    for txt, yy, sz, t0, col in [('FOLLOW', 1010, 70, C.h(K) - 2, skia.Color(232, 184, 74)), ('UNLEARN', 1170, 150, C.h(K + 1) - 2, cream)]:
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
    t = f - C.h(K + 2)
    if t >= 0:
        font = skia.Font(ui.F_UIB, 50)
        txt = 'FOR MORE STORIES LIKE THIS'
        tw = font.measureText(txt)
        c.drawString(txt, x - tw / 2, 1290 + 20 * (1 - ease(t / 10.0)), font, fx_._paint(cream, min(1.0, t / 8.0)))
    a = surf.makeImageSnapshot().toarray()
    return np.ascontiguousarray(a[..., [2, 1, 0]].astype(np.float32) / 255.0), 1.0


