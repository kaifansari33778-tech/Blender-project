"""Small code-drawn effects that add life on top of the generated drawings.
All drawn with skia in the same ink style (thick dark outline, flat fill, one highlight),
timed in frames, with pop-in overshoot / float / fade. Draw into an FX layer per frame,
then composite once with fx_over().

Every function takes `t` = frames since the effect started; it draws nothing before 0
or after its life ends.
"""
import math
import numpy as np
import skia

W, H = 1080, 1920
INK = skia.Color(28, 20, 24)
from fonts import face
FONT_CAP, FONT_BIG = face('cap'), face('big')


def ease_out_back(t, s=1.9):
    t = min(max(t, 0.0), 1.0) - 1
    return t * t * ((s + 1) * t + s) + 1


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


class FX:
    def __init__(self):
        self.surf = skia.Surface(W, H)
        self.c = self.surf.getCanvas()
        self.c.clear(skia.ColorTRANSPARENT)

    def done(self):
        img = self.surf.makeImageSnapshot().toarray()   # BGRA premultiplied, uint8
        rgba = img[..., [2, 1, 0, 3]].astype(np.float32) / 255.0
        rgba[..., :3] *= rgba[..., 3:4]          # toarray() hands back straight alpha; fx_over wants premultiplied
        return rgba

    # ---- helpers -------------------------------------------------------
    def _paint(self, color, alpha=1.0, stroke=0.0):
        p = skia.Paint(AntiAlias=True, Color=color)
        p.setAlphaf(float(min(1.0, max(0.0, alpha))))
        if stroke:
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(stroke)
            p.setStrokeJoin(skia.Paint.kRound_Join)
            p.setStrokeCap(skia.Paint.kRound_Cap)
        return p

    def _inked(self, path, fill, alpha, ink_w):
        self.c.drawPath(path, self._paint(INK, alpha, ink_w))
        self.c.drawPath(path, self._paint(fill, alpha))

    # ---- hearts --------------------------------------------------------
    def heart(self, t, x, y, size=70, life=40, rise=120, color=(255, 95, 140), wobble=0.0):
        if t < 0 or t > life:
            return
        s = size * ease_out_back(t / 9.0)
        k = t / life
        yy = y - rise * ease(k)
        xx = x + 14 * math.sin(t * 0.25 + wobble)
        a = 1.0 if k < 0.7 else max(0.0, 1 - (k - 0.7) / 0.3)
        p = skia.Path()
        p.moveTo(0, 0.35)
        p.cubicTo(-0.05, 0.05, -0.55, 0.05, -0.5, -0.25)
        p.cubicTo(-0.45, -0.55, -0.05, -0.55, 0, -0.25)
        p.cubicTo(0.05, -0.55, 0.45, -0.55, 0.5, -0.25)
        p.cubicTo(0.55, 0.05, 0.05, 0.05, 0, 0.35)
        p.close()
        m = skia.Matrix()
        m.setScale(s, s)
        m.postRotate(10 * math.sin(t * 0.2 + wobble))
        m.postTranslate(xx, yy)
        p.transform(m)
        self._inked(p, skia.Color(*color), a, max(4, s * 0.12))
        hl = skia.Path()
        hl.addOval(skia.Rect.MakeXYWH(xx - s * 0.33, yy - s * 0.38, s * 0.18, s * 0.12))
        self.c.drawPath(hl, self._paint(skia.Color(255, 230, 240), a * 0.9))

    # ---- sparkle / twinkle ---------------------------------------------
    def sparkle(self, t, x, y, size=40, life=24, color=(255, 240, 170)):
        if t < 0 or t > life:
            return
        k = t / life
        s = size * math.sin(math.pi * k) ** 0.7
        p = skia.Path()
        for i in range(8):
            r = s if i % 2 == 0 else s * 0.28
            ang = math.pi / 4 * i + t * 0.06
            px, py = x + r * math.sin(ang), y - r * math.cos(ang)
            (p.moveTo if i == 0 else p.lineTo)(px, py)
        p.close()
        self._inked(p, skia.Color(*color), 1.0, max(3, s * 0.12))

    # ---- dust puff ------------------------------------------------------
    def dust(self, t, x, y, size=60, life=22, drift=(-30, -10), color=(214, 186, 140)):
        if t < 0 or t >= life:
            return
        k = t / life
        a = 1 - ease(k)
        if a < 0.02:
            return
        for i, (ox, oy, r) in enumerate([(-0.6, 0, 0.55), (0, -0.25, 0.7), (0.6, 0, 0.5)]):
            rr = size * r * (0.5 + 0.8 * ease(k))
            cx = x + ox * size * (0.6 + k) + drift[0] * k
            cy = y + oy * size + drift[1] * k
            p = skia.Path()
            p.addCircle(cx, cy, rr)
            self._inked(p, skia.Color(*color), a * 0.95, 4)

    # ---- speed lines ----------------------------------------------------
    def speed_lines(self, f, region=(0, 300, W, 1500), n=14, seed=3, alpha=0.55, length=260, speed=55):
        rng = np.random.RandomState(seed)
        x0, y0, x1, y1 = region
        for i in range(n):
            yy = y0 + rng.rand() * (y1 - y0)
            ln = length * (0.5 + rng.rand())
            off = rng.rand() * (x1 - x0 + ln)
            xx = x0 + ((off + f * speed * (0.7 + 0.6 * rng.rand())) % (x1 - x0 + ln)) - ln
            p = self._paint(skia.Color(255, 255, 255), alpha * (0.5 + 0.5 * rng.rand()), 5 + 4 * rng.rand())
            self.c.drawLine(xx, yy, xx + ln, yy, p)

    # ---- drops (sweat / drool) -----------------------------------------
    def drop(self, t, x, y, size=26, life=26, vx=6, vy=-10, g=1.4, color=(140, 205, 255)):
        if t < 0 or t > life:
            return
        xx = x + vx * t
        yy = y + vy * t + 0.5 * g * t * t
        a = 1.0 if t < life * 0.7 else max(0, 1 - (t - life * 0.7) / (life * 0.3))
        ang = math.atan2(vy + g * t, vx)
        p = skia.Path()
        p.moveTo(0, -size)
        p.cubicTo(size * 0.6, -size * 0.2, size * 0.6, size * 0.6, 0, size * 0.6)
        p.cubicTo(-size * 0.6, size * 0.6, -size * 0.6, -size * 0.2, 0, -size)
        m = skia.Matrix()
        m.setRotate(math.degrees(ang) + 90)
        m.postTranslate(xx, yy)
        p.transform(m)
        self._inked(p, skia.Color(*color), a, 4)

    def drool(self, t, x, y, period=40, size=16):
        """Drool drop that swells at the lip, stretches and drips, looping."""
        k = (t % period) / period
        stretch = ease(min(1, k / 0.7))
        yy = y + 70 * stretch
        s = size * (0.6 + 0.6 * stretch)
        a = 1.0 if k < 0.85 else (1 - (k - 0.85) / 0.15)
        p = skia.Path()
        p.moveTo(x - 4, y)
        p.lineTo(x + 4, y)
        p.lineTo(x + s * 0.5, yy - s * 0.5)
        p.addCircle(x, yy, s * 0.6)
        self._inked(p, skia.Color(170, 220, 255), a, 3)

    # ---- shock / emote marks -------------------------------------------
    def shock_lines(self, t, x, y, r=110, life=18, n=3, ang0=-60):
        if t < 0 or t > life:
            return
        k = ease_out_back(t / 6.0)
        a = 1.0 if t < life * 0.7 else max(0, 1 - (t - life * 0.7) / (life * 0.3))
        for i in range(n):
            ang = math.radians(ang0 + i * 30)
            x0, y0 = x + r * math.cos(ang), y + r * math.sin(ang)
            x1, y1 = x + (r + 55 * k) * math.cos(ang), y + (r + 55 * k) * math.sin(ang)
            self.c.drawLine(x0, y0, x1, y1, self._paint(INK, a, 11))

    # ---- red cross over something --------------------------------------
    def cross(self, t, x, y, size=220, life=999):
        if t < 0:
            return
        k1 = ease(t / 6.0)
        k2 = ease((t - 4) / 6.0)
        for k, (ax, ay, bx, by) in ((k1, (-1, -1, 1, 1)), (k2, (1, -1, -1, 1))):
            if k <= 0:
                continue
            sx, sy = x + ax * size / 2, y + ay * size / 2
            ex, ey = sx + (bx - ax) * size / 2 * k, sy + (by - ay) * size / 2 * k
            self.c.drawLine(sx, sy, ex, ey, self._paint(INK, 1, 44))
            self.c.drawLine(sx, sy, ex, ey, self._paint(skia.Color(235, 40, 40), 1, 28))

    # ---- lightning ------------------------------------------------------
    def lightning(self, t, x, y, length=520, life=10, seed=1, width=26):
        if t < 0 or t > life:
            return
        rng = np.random.RandomState(seed + t // 3)
        pts = [(x, y)]
        cx, cy = x, y
        for i in range(7):
            cx += rng.uniform(-130, 130)
            cy += length / 7
            pts.append((cx, cy))
        a = 1.0 if t < life * 0.6 else max(0, 1 - (t - life * 0.6) / (life * 0.4))
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        self.c.drawPath(p, self._paint(skia.Color(255, 245, 160), a * 0.5, width * 2.6))
        self.c.drawPath(p, self._paint(INK, a, width + 10))
        self.c.drawPath(p, self._paint(skia.Color(255, 240, 120), a, width))
        self.c.drawPath(p, self._paint(skia.Color(255, 255, 255), a, width * 0.35))

    # ---- talking mouth --------------------------------------------------
    def mouth(self, x, y, openness, width=70, skin=(244, 244, 250), angle=0.0):
        """Draws a cartoon mouth: skin patch covering the drawn mouth, then an open mouth
        whose height follows `openness` (0 closed line .. 1 wide open)."""
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(angle)
        patch = skia.Path()
        patch.addOval(skia.Rect.MakeXYWH(-width * 0.75, -width * 0.42, width * 1.5, width * 0.95))
        self.c.drawPath(patch, self._paint(skia.Color(*skin), 1))
        h = 6 + openness * width * 0.6
        m = skia.Path()
        m.moveTo(-width / 2, 0)
        m.cubicTo(-width / 3, h, width / 3, h, width / 2, 0)
        m.cubicTo(width / 4, -h * 0.15, -width / 4, -h * 0.15, -width / 2, 0)
        m.close()
        self.c.drawPath(m, self._paint(skia.Color(150, 40, 60), 1))
        if openness > 0.3:
            tg = skia.Path()
            tg.addOval(skia.Rect.MakeXYWH(-width * 0.22, h * 0.35, width * 0.44, h * 0.45))
            self.c.save()
            self.c.clipPath(m, doAntiAlias=True)
            self.c.drawPath(tg, self._paint(skia.Color(240, 110, 130), 1))
            self.c.restore()
        self.c.drawPath(m, self._paint(INK, 1, 7))
        self.c.restore()

    # ---- text -----------------------------------------------------------
    def text(self, s, x, y, size=78, t=99, color=(255, 255, 255), stroke=16, align='center', font=None, angle=0.0):
        if t < 0:
            return
        sc = ease_out_back(t / 8.0)
        f = skia.Font(font or FONT_BIG, size)
        wdt = f.measureText(s)
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(angle)
        self.c.scale(sc, sc)
        ox = -wdt / 2 if align == 'center' else 0
        blob = skia.TextBlob.MakeFromString(s, f)
        self.c.drawTextBlob(blob, ox, size * 0.35, self._paint(INK, 1, stroke))
        self.c.drawTextBlob(blob, ox, size * 0.35, self._paint(skia.Color(*color), 1))
        self.c.restore()

    def caption(self, words, now, y=1365, size=70, hi=(255, 214, 64)):
        """Word-by-word captions: shows the current phrase (up to 3 words), the spoken word
        in yellow. words = [(text, start_s, end_s)], now = seconds."""
        if not words:
            return
        idx = max([i for i, w in enumerate(words) if w[1] <= now], default=-1)
        if idx < 0:
            return
        g0 = (idx // 3) * 3
        group = words[g0:g0 + 3]
        if now > group[-1][2] + 0.35 and idx == len(words) - 1:
            return
        f = skia.Font(FONT_BIG, size)
        txts = [w[0].upper() for w in group]
        widths = [f.measureText(s + ' ') for s in txts]
        x = W / 2 - sum(widths) / 2
        for i, (s, wd) in enumerate(zip(txts, widths)):
            spoken = g0 + i <= idx
            if not spoken:
                x += wd
                continue
            col = hi if g0 + i == idx else (255, 255, 255)
            pop = ease_out_back((now - group[i][1]) * 60 / 6.0) if g0 + i == idx else 1.0
            self.c.save()
            self.c.translate(x + f.measureText(s) / 2, y)
            self.c.scale(pop, pop)
            blob = skia.TextBlob.MakeFromString(s, f)
            ox = -f.measureText(s) / 2
            self.c.drawTextBlob(blob, ox, size * 0.35, self._paint(INK, 1, 15))
            self.c.drawTextBlob(blob, ox, size * 0.35, self._paint(skia.Color(*col), 1))
            self.c.restore()
            x += wd


def fx_over(img, rgba_pm):
    """Composite a premultiplied FX layer over an RGB float image."""
    a = rgba_pm[..., 3:4]
    img[..., :3] = img[..., :3] * (1 - a) + rgba_pm[..., :3]
    return img


# ---- extra code-drawn elements (added for the 10 s sample) ----------------------------
def _leaf(self, t, x, y, vx, vy, size=34, life=40, spin=8.0, color=(96, 150, 62), g=0.35, seed=0.0):
    """A small leaf thrown out, tumbling and fluttering down."""
    if t < 0 or t > life:
        return
    xx = x + vx * t + 10 * math.sin(t * 0.3 + seed)
    yy = y + vy * t + 0.5 * g * t * t
    a = 1.0 if t < life * 0.75 else max(0, 1 - (t - life * 0.75) / (life * 0.25))
    p = skia.Path()
    p.moveTo(-size, 0)
    p.cubicTo(-size * 0.3, -size * 0.55, size * 0.5, -size * 0.45, size, 0)
    p.cubicTo(size * 0.5, size * 0.45, -size * 0.3, size * 0.55, -size, 0)
    p.close()
    m = skia.Matrix()
    m.setScale(1.0, 0.35 + 0.65 * abs(math.cos(t * 0.21 + seed)))     # flips as it tumbles
    m.postRotate(spin * t + seed * 57)
    m.postTranslate(xx, yy)
    p.transform(m)
    self._inked(p, skia.Color(*color), a, 4)


def _cloud_bank(self, f, y, color=(92, 82, 140), shade=(60, 54, 104), seed=5, n=9, r=170, drift=0.35, alpha=1.0):
    """A row of puffy outlined cartoon clouds across the frame, slowly drifting and breathing."""
    rng = np.random.RandomState(seed)
    path = skia.Path()
    span = W + 4 * r
    for i in range(n):
        bx = (i / n) * span + rng.uniform(-40, 40)
        x = ((bx + f * drift * (0.6 + 0.8 * rng.rand())) % span) - 2 * r
        rr = r * rng.uniform(0.7, 1.15) * (1 + 0.03 * math.sin(f * 0.04 + i))
        yy = y + rng.uniform(-50, 50) + 8 * math.sin(f * 0.03 + i * 1.7)
        path.addCircle(x, yy, rr)
    path.addRect(skia.Rect.MakeLTRB(-50, y, W + 50, H + 50))
    self.c.drawPath(path, self._paint(INK, alpha, 14))
    self.c.drawPath(path, self._paint(skia.Color(*color), alpha))
    # darker belly
    self.c.save()
    self.c.clipPath(path, doAntiAlias=True)
    grad = skia.GradientShader.MakeLinear([(0, y - r), (0, y + r * 1.6)],
                                          [skia.Color(shade[0], shade[1], shade[2], 0), skia.Color(*shade)])
    p = skia.Paint(AntiAlias=True, Shader=grad)
    p.setAlphaf(alpha)
    self.c.drawRect(skia.Rect.MakeLTRB(-50, y - r * 1.5, W + 50, H + 50), p)
    self.c.restore()


def _shout_lines(self, t, x, y, direction=180, n=3, r0=60, length=90, spread=28, life=12, color=None):
    """Short strokes bursting from a mouth in one direction, popping out and fading (one per syllable)."""
    if t < 0 or t > life:
        return
    k = ease(t / 5.0)
    a = 1.0 if t < life * 0.6 else max(0, 1 - (t - life * 0.6) / (life * 0.4))
    for i in range(n):
        ang = math.radians(direction + (i - (n - 1) / 2) * spread)
        d0 = r0 + 40 * k
        d1 = d0 + length * (0.5 + 0.5 * k) * (1.0 if i == (n - 1) // 2 else 0.75)
        self.c.drawLine(x + d0 * math.cos(ang), y + d0 * math.sin(ang),
                        x + d1 * math.cos(ang), y + d1 * math.sin(ang),
                        self._paint(color or INK, a, 13))


def _glow(self, x, y, r, color=(255, 235, 150), alpha=0.6):
    grad = skia.GradientShader.MakeRadial((x, y), r, [skia.Color(color[0], color[1], color[2], int(255 * alpha)),
                                                      skia.Color(color[0], color[1], color[2], 0)])
    self.c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=grad))


FX.leaf = _leaf
FX.cloud_bank = _cloud_bank
FX.shout_lines = _shout_lines
FX.glow = _glow


def _note(self, t, x, y, size=60, life=50, rise=220, drift=60, color=(255, 214, 64), seed=0.0, double=False):
    """A music note floating up and swaying."""
    if t < 0 or t > life:
        return
    k = t / life
    s = size * ease_out_back(t / 8.0)
    a = 1.0 if k < 0.7 else max(0.0, 1 - (k - 0.7) / 0.3)
    xx = x + drift * k + 22 * math.sin(t * 0.22 + seed)
    yy = y - rise * ease(k)
    self.c.save()
    self.c.translate(xx, yy)
    self.c.rotate(12 * math.sin(t * 0.18 + seed))
    for pas, (col, wd) in enumerate([(INK, 9), (skia.Color(*color), 0)]):
        def P(stroke):
            return self._paint(col, a, stroke) if stroke else self._paint(col, a)
        heads = [(-0.25, 0.4)] + ([(0.45, 0.25)] if double else [])
        for hx, hy in heads:
            o = skia.Rect.MakeXYWH((hx - 0.24) * s, (hy - 0.17) * s, 0.48 * s, 0.34 * s)
            if pas == 0:
                self.c.drawOval(o, self._paint(INK, a, wd))
            self.c.drawOval(o, self._paint(col, a))
            self.c.drawLine((hx + 0.2) * s, hy * s, (hx + 0.2) * s, (hy - 0.95) * s, self._paint(col, a, 0.09 * s + (wd if pas == 0 else 0)))
        if double:
            self.c.drawLine(-0.05 * s, -0.55 * s, 0.65 * s, -0.70 * s, self._paint(col, a, 0.16 * s + (wd if pas == 0 else 0)))
        else:
            self.c.drawLine(-0.05 * s, -0.55 * s, 0.3 * s, -0.35 * s, self._paint(col, a, 0.12 * s + (wd if pas == 0 else 0)))
    self.c.restore()


def _label(self, t, text, x, y, tox, toy, size=74, color=(255, 255, 255), acolor=(235, 40, 40), angle=-6, life=9999):
    """Pop-in label with a red arrow pointing at something (starts as a sliver, overshoots, settles)."""
    if t < 0 or t > life:
        return
    k = ease_out_back(t / 8.0, 2.2)
    ky = ease_out_back(max(0, t - 2) / 8.0, 2.2)
    f = skia.Font(FONT_BIG, size)
    wdt = f.measureText(text)
    self.c.save()
    self.c.translate(x, y)
    self.c.rotate(angle)
    self.c.scale(max(0.05, k), max(0.1, ky))
    blob = skia.TextBlob.MakeFromString(text, f)
    self.c.drawTextBlob(blob, -wdt / 2, size * 0.35, self._paint(INK, 1, 18))
    self.c.drawTextBlob(blob, -wdt / 2, size * 0.35, self._paint(skia.Color(*color), 1))
    self.c.restore()
    g = ease(max(0, t - 4) / 7.0)                              # arrow grows after the word lands
    if g <= 0:
        return
    dx, dy = tox - x, toy - y
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    sx, sy = x + ux * (size * 0.9), y + uy * (size * 0.9)
    ex, ey = sx + (tox - sx) * g, sy + (toy - sy) * g
    for col, wd in ((INK, 30), (skia.Color(*acolor), 16)):
        self.c.drawLine(sx, sy, ex, ey, self._paint(col, 1, wd))
        hd = 46
        for sgn in (-1, 1):
            a = math.atan2(uy, ux) + math.pi + sgn * 0.55
            self.c.drawLine(ex, ey, ex + hd * math.cos(a), ey + hd * math.sin(a), self._paint(col, 1, wd))


def _steam(self, f, x, y, n=3, size=34, period=26):
    """Little angry steam puffs rising off a head, looping."""
    for i in range(n):
        t = (f + i * period / n) % period
        k = t / period
        a = math.sin(math.pi * k)
        p = skia.Path()
        p.addCircle(x + (i - (n - 1) / 2) * size * 1.5 + 8 * math.sin(k * 6 + i), y - 90 * k, size * (0.5 + 0.6 * k))
        self._inked(p, skia.Color(245, 245, 250), a * 0.9, 5)


FX.note = _note
FX.label = _label
FX.steam = _steam


def _bubble(self, t, text, x, y, size=70, tail=None, angle=0.0, fill=(255, 255, 255), life=9999, drop=0.0):
    """Speech bubble that pops in (overshoot). tail=(x,y) points at the speaker. drop>0 lets it fall away."""
    if t < 0 or t > life:
        return
    k = ease_out_back(t / 8.0, 2.0)
    f = skia.Font(FONT_BIG, size)
    wdt = f.measureText(text)
    bw, bh = wdt + size * 1.2, size * 1.9
    self.c.save()
    self.c.translate(x, y + drop)
    self.c.rotate(angle)
    self.c.scale(max(0.05, k), max(0.05, k))
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), bh * 0.42, bh * 0.42)
    if tail is not None:
        tx, ty = tail[0] - x, tail[1] - y
        q = skia.Path()
        sgn = 1 if tx > 0 else -1
        q.moveTo(sgn * bw * 0.10, bh * 0.30)
        q.lineTo(sgn * bw * 0.34, bh * 0.30)
        q.lineTo(tx, ty)
        q.close()
        p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
    self._inked(p, skia.Color(*fill), 1, 9)
    blob = skia.TextBlob.MakeFromString(text, f)
    dark = sum(fill) < 380
    self.c.drawTextBlob(blob, -wdt / 2, size * 0.35, self._paint(skia.ColorWHITE if dark else INK, 1))
    self.c.restore()


FX.bubble = _bubble
