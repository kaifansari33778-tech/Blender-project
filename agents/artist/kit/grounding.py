"""Grounding: figures stand ON the floor, never float (user note 2026-12-05).

ground_contact(c, x, y, w, light_dir, surface, part)
    x, y   the middle of the feet on the ground line; w the width of the stance (px, both feet)
    light_dir  where the key light comes FROM, horizontally: -1 left ... 0 overhead ... +1 right (the cast shadow falls the other way)
    surface    "dirt", "grass", "wet", "wood", "stone", "sand", "dark" (silhouette ground)
    part   "under" (draw BEFORE the figure: the cast shadow, the hard contact shadow under each foot, the floor marks under him)
           "over"  (draw AFTER the figure: grass blades, pebbles, ripples or dust overlapping the soles a little)
           "both"  (both, for a figure already drawn: only the over-marks will show in front)

stand(c, draw, light_dir, surface, key=None, dust=False)
    draws draw(c) standing on the ground: measures where its soles are (the lowest drawn pixels), draws the under part, the figure,
    then the over part. key: cache the measurement (a string; give one per drawing + pose when the same picture repeats).

floor_fill(c, y0, y1, surface, seed)
    ground detail from y0 (the horizon side) down to y1, small and dense far away, big and sparse near us, so the floor continues
    under the figures and the empty lower frame becomes a real floor.

dust_puff(c, x, y, s, seed): a little kicked-up dust at the feet on a hit or a step.
"""
import math, random
import numpy as np
import skia

W, H = 1080, 1920
def C(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def _fill(col, a=255): return skia.Paint(AntiAlias=True, Color=C(col, a))
def _stroke(col, w, a=255): return skia.Paint(AntiAlias=True, Color=C(col, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap)
def _oval(x, y, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)); return p

SURF = {   # shadow colour, mark colour, mark light, blade colour
    "dirt":  ("#2a1c10", "#6a5236", "#c8b08a", "#5a4a2a"),
    "sand":  ("#4a3418", "#9a7a4a", "#f0d8a8", "#7a6a3a"),
    "grass": ("#14200e", "#2a4a1e", "#6a9a4a", "#2e5a22"),
    "wet":   ("#0a0e18", "#2a3444", "#a8bccc", "#3a4a5a"),
    "wood":  ("#1e1008", "#3e2a18", "#8a6a44", "#3e2a18"),
    "stone": ("#14141a", "#3a3a44", "#9a9aa8", "#4a4a52"),
    "dark":  ("#000000", "#14080a", "#ff9a4a", "#0c0406"),
}

def ground_contact(c, x, y, w, light_dir=-1.0, surface="dirt", part="both", seed=1, feet=None):
    sh, mk, ml, bl = SURF.get(surface, SURF["dirt"])
    r = random.Random(int(seed * 97 + x * 3 + y))
    lx = max(-1.0, min(1.0, float(light_dir)))
    if part in ("under", "both"):
        # the cast shadow: a hard-edged oval lying on the floor, pushed away from the light
        L = w * (0.9 + 0.9 * abs(lx))
        cx = x - lx * L * 0.45
        c.drawPath(_oval(cx, y + w * .03, L * .62, max(10, w * .13)), _fill(sh, 105))
        # the contact shadow: dark and tight right under each foot (or under the measured soles)
        if feet:
            for fx0, fx1 in feet:
                c.drawPath(_oval((fx0 + fx1) / 2, y + 2, (fx1 - fx0) / 2 + 10, max(7, w * .045)), _fill(sh, 215))
        else:
            for k in (-1, 1):
                c.drawPath(_oval(x + k * w * .24, y + 2, w * .2, max(7, w * .045)), _fill(sh, 215))
        # floor marks under him (the floor continues under the figure)
        if surface == "wood":
            for k in (-1, 0, 1): c.drawLine(x - w * 1.4, y + 8 + k * w * .12, x + w * 1.4, y + 8 + k * w * .12, _stroke("#2a1a0c", 3, 160))
    if part in ("over", "both"):
        s = max(.5, w / 200.0)
        if surface in ("grass",):
            for k in range(int(10 + w / 14)):
                bx = x + r.uniform(-w * 1.05, w * 1.05); by = y + r.uniform(-2, w * .07); h = r.uniform(14, 34) * s; lean = r.uniform(-8, 8) * s
                p = skia.Path(); p.moveTo(bx - 4 * s, by); p.lineTo(bx + lean, by - h); p.lineTo(bx + 4 * s, by); p.close()
                c.drawPath(p, _fill(bl if k % 3 else mk))
        elif surface in ("dirt", "sand", "stone"):
            for k in range(int(5 + w / 30)):
                px = x + r.uniform(-w * 1.0, w * 1.0); py = y + r.uniform(-1, w * .08); rr = r.uniform(3, 8) * s
                c.drawPath(_oval(px, py, rr * 1.5, rr), _fill(mk)); c.drawPath(_oval(px - rr * .4, py - rr * .3, rr * .6, rr * .35), _fill(ml, 200))
            for k in (-1, 1):                                    # a low lip of dirt pressed up round each sole
                c.drawPath(_oval(x + k * w * .24, y + 3, w * .22, max(4, w * .022)), _fill(mk, 230))
        elif surface == "wet":
            for k, rr in enumerate((1.0, 1.35, 1.75)):
                c.drawPath(_oval(x, y + 4, w * .55 * rr, w * .06 * rr), _stroke(ml, 3 * s, int(170 / (k + 1))))
        elif surface == "dark":
            c.drawPath(_oval(x, y + 3, w * .7, max(5, w * .03)), _fill("#000000", 255))

def dust_puff(c, x, y, s=1.0, seed=3, col="#d8c8a8", a=170):
    r = random.Random(seed)
    for k in range(9):
        dx = r.uniform(-90, 90) * s; dy = -abs(r.uniform(0, 40)) * s; rr = r.uniform(14, 34) * s
        c.drawPath(_oval(x + dx, y + dy, rr * 1.3, rr), _fill(col, a))

def floor_fill(c, y0, y1=H, surface="dirt", seed=5, n=60, x0=-40, x1=W + 40):
    """ground detail from y0 (far) to y1 (near), perspective-scaled"""
    sh, mk, ml, bl = SURF.get(surface, SURF["dirt"])
    r = random.Random(seed)
    for k in range(n):
        t = r.random() ** 1.5; y = y0 + (y1 - y0) * t; s = .35 + 1.6 * t; x = r.uniform(x0, x1)
        if surface == "grass":
            for j in range(3):
                bx = x + j * 9 * s; h = r.uniform(16, 34) * s
                p = skia.Path(); p.moveTo(bx - 4 * s, y); p.lineTo(bx + r.uniform(-6, 6) * s, y - h); p.lineTo(bx + 4 * s, y); p.close()
                c.drawPath(p, _fill(bl if (k + j) % 3 else mk, 220))
        elif surface == "wet":
            c.drawPath(_oval(x, y, r.uniform(40, 120) * s, r.uniform(5, 12) * s), _fill(mk, 120))
            c.drawPath(_oval(x, y, r.uniform(20, 60) * s, r.uniform(3, 7) * s), _stroke(ml, 2 * s, 90))
        elif surface == "wood":
            pass
        else:
            rr = r.uniform(3, 9) * s
            c.drawPath(_oval(x, y, rr * 1.6, rr), _fill(mk, 210)); c.drawPath(_oval(x - rr * .4, y - rr * .3, rr * .6, rr * .35), _fill(ml, 170))
            if k % 4 == 0: c.drawLine(x - 18 * s, y + 4 * s, x + 22 * s, y + 2 * s, _stroke(sh, 2.5 * s, 120))

# ------------------------------------------------------------------ measuring a figure's soles
_FEET = {}
def soles_of(draw, key=None):
    """(bottom y, [(x0, x1) per foot], centre x, width) of the lowest drawn pixels of draw(c)"""
    if key is not None and key in _FEET: return _FEET[key]
    s = skia.Surface(W, H); cc = s.getCanvas(); draw(cc)
    a = np.frombuffer(s.makeImageSnapshot().tobytes(), np.uint8).reshape(H, W, 4)[:, :, 3]
    rows = np.where(a.max(axis=1) > 128)[0]
    if not len(rows): out = None
    else:
        yb = int(rows[-1]); band = a[max(0, yb - 22):yb + 1].max(axis=0) > 128
        xs = np.where(band)[0]; runs = []
        if len(xs):
            st = xs[0]; pv = xs[0]
            for xv in xs[1:]:
                if xv > pv + 6: runs.append((int(st), int(pv))); st = xv
                pv = xv
            runs.append((int(st), int(pv)))
        runs = [r_ for r_ in runs if r_[1] - r_[0] > 8] or runs
        x0 = min(r_[0] for r_ in runs); x1 = max(r_[1] for r_ in runs)
        out = (yb, runs, (x0 + x1) / 2, max(60, x1 - x0))
    if key is not None: _FEET[key] = out
    return out

def stand(c, draw, light_dir=-1.0, surface="dirt", key=None, dust=False, seed=1, sink=4):
    """draw(c) standing on the floor: under-shadows at its measured soles, the figure, then the floor marks over the soles"""
    m = soles_of(draw, key)
    if m is None: draw(c); return
    yb, runs, cx, w = m; y = yb - sink
    ground_contact(c, cx, y, w, light_dir, surface, "under", seed, feet=runs)
    draw(c)
    ground_contact(c, cx, y, w, light_dir, surface, "over", seed)
    if dust: dust_puff(c, cx, y, w / 220.0, seed)
    return m
