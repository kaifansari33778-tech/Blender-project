"""memekit.py - meme devices drawn in OUR look (Memer, 2026-12-09).

Every device is a function  device(c, f, ...)  that draws onto a skia canvas (1080x1920) for LOCAL frame f
(0 = the device's first frame, which is the stressed word's first frame, 60 fps). Each has a LEN_<NAME> and
returns nothing; outside 0..LEN it draws nothing (or leaves the picture alone).
Devices that change the picture itself (freeze, snap zoom, deep-fry, time card) take `bg`, a skia.Image of the
shot's frame, and paint the whole canvas.

The house look these follow (agents/memer/research/05-memes-in-our-style.md, section 3):
  * lettering = the caption family: ARLRDBD heavy rounded capitals, edge 0.2 x size in INKC, a hard offset
    shadow (black 150/255 at +0.05/+0.08 size), no glow on the letters (scenelib.letters)
  * ink 8-10 px on overlays (between far-plane 3-8 and hero 11-16), dark purple-brown, never pure black
  * plates are lit like forms (depthlight.form idea): lighter top, soft gradient, one crisp shadow band
    at the bottom, a warm rim inside the top edge in the scene's light colour, a hard offset drop shadow
  * colours: cream #fbf3dc, gold #ffe08a / #e9c46a, kit red #d0282e, dark plate #1d1418; plus the scene's own
    light and shadow colours from palette(img)
  * nothing in the caption band y 1290-1440; everything inside x 60-1020 and above y 1230 unless it is
    a full-frame effect
  * entrances eased over 8-14 frames (out_cubic / out_back), exits 8-12 frames, except devices whose joke
    IS the snap (stamp, snap zoom, record-scratch freeze, deep-fry): those snap in 1-6 frames
No meme picture, sound, logo, brand or character is used. All drawn in code.
"""
import math, random
import numpy as np, skia

W, H = 1080, 1920
FPS = 60
import os as _os
FONT_PATH = r"C:\Windows\Fonts\ARLRDBD.TTF" if _os.path.exists(r"C:\Windows\Fonts\ARLRDBD.TTF") else _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..", "assets", "fonts", "ARLRDBD.TTF")
CREAM, INKC, INK = "#fbf3dc", "#0c090b", "#392d34"
GOLD, GOLD_D, RED, PLATE, PAPER, PAPER_D = "#ffe08a", "#e9c46a", "#d0282e", "#1d1418", "#efe0b8", "#c9b184"
GREEN = "#5fae4a"
CAP_BAND = (1290, 1440)
SAFE = (60, 1020, 120, 1230)          # x0, x1, y0, y1 for overlays
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)

LEN_FREEZE, LEN_AURA, LEN_STAMP, LEN_ACHIEVE = 96, 84, 90, 120
LEN_TIMECARD, LEN_SPLIT, LEN_STARE, LEN_LABEL = 84, 120, 72, 100
LEN_FRY, LEN_ERROR = 16, 110


# ------------------------------------------------------------------ basics
def col(c, a=255):
    if isinstance(c, (tuple, list)):
        r, g, b = [int(round(v * 255)) if max(c[:3]) <= 1.001 else int(v) for v in c[:3]]
    else:
        c = c.lstrip("#"); r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return skia.Color(r, g, b, int(max(0, min(255, a))))

def fillp(c, a=255): return skia.Paint(Color=col(c, a), AntiAlias=True)
def strokep(c, w, a=255, cap=skia.Paint.kRound_Cap):
    return skia.Paint(Color=col(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def mixc(a, b, t):
    a, b = col(a), col(b)
    ch = lambda v, s: (v >> s) & 255
    return "#%02x%02x%02x" % tuple(int(lerp(ch(a, s), ch(b, s), t)) for s in (16, 8, 0))

# easing
def out_cubic(t): t = clamp(t); return 1 - (1 - t) ** 3
def in_cubic(t): t = clamp(t); return t ** 3
def in_out(t): t = clamp(t); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def out_back(t, o=1.4):
    t = clamp(t); return 1 + (o + 1) * (t - 1) ** 3 + o * (t - 1) ** 2
def pop(t, peak=1.10):
    """0 -> peak at 2/3 -> 1.0 (the house pop-in, 6-8 frames)"""
    t = clamp(t)
    return out_cubic(t / .667) * peak if t < .667 else lerp(peak, 1.0, in_out((t - .667) / .333))
def env(f, n_in, hold_to, n_out, ease_in=out_cubic, ease_out=in_cubic):
    """0..1 envelope: eased in over n_in frames, held, eased out over n_out frames ending at hold_to + n_out"""
    if f < 0 or f > hold_to + n_out: return 0.0
    if f < n_in: return ease_in(f / max(1, n_in))
    if f <= hold_to: return 1.0
    return 1 - ease_out((f - hold_to) / max(1, n_out))

_TF = None
def font(size):
    global _TF
    if _TF is None: _TF = skia.Typeface.MakeFromFile(FONT_PATH) or skia.Typeface("Arial")
    return skia.Font(_TF, size)

def letters(c, s, x, y, size, fill=CREAM, edge=INKC, rot=0, alpha=1.0, shadow=True, align="c"):
    """the house lettering (same recipe as video/army/build/scenelib.letters): (x, y) = middle of the capitals"""
    if alpha <= 0: return 0
    f = font(size); w = f.measureText(s); x0 = -w / 2 if align == "c" else 0; by = size * .36
    c.save(); c.translate(x, y)
    if rot: c.rotate(rot)
    a = int(255 * clamp(alpha))
    if shadow:
        c.drawString(s, x0 + size * .05, by + size * .08, f, strokep("#000000", size * .2, 150 * alpha))
        c.drawString(s, x0 + size * .05, by + size * .08, f, fillp("#000000", 150 * alpha))
    c.drawString(s, x0, by, f, strokep(edge, size * .2, a))
    c.drawString(s, x0, by, f, fillp(fill, a))
    c.restore(); return w

def text_w(s, size): return font(size).measureText(s)

def fit_size(s, size, maxw):
    w = text_w(s, size) + size * .2
    return size if w <= maxw else size * maxw / w

def rrect(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)); return p

def smooth_path(pts, closed=False):
    p = skia.Path(); p.moveTo(*pts[0])
    n = len(pts)
    for i in range(n - 1 if not closed else n):
        p0 = pts[i - 1] if i > 0 or closed else pts[0]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (i + 2 < n or closed) else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(*c1, *c2, *p2)
    if closed: p.close()
    return p


# ------------------------------------------------------------------ the scene's palette
def palette(img):
    """img: HxWx3 uint8 RGB of the shot. Returns light / shadow / mid colours, so overlays borrow the scene's
    light instead of bringing their own (rule 3.2 of the study)."""
    a = img.reshape(-1, 3).astype(np.float32)
    L = a @ np.array([.2126, .7152, .0722], np.float32)
    o = np.argsort(L)
    hi = a[o[-max(1, len(o) // 50):]].mean(0); lo = a[o[:max(1, len(o) // 10)]].mean(0); mid = np.median(a, 0)
    h = lambda v: "#%02x%02x%02x" % tuple(int(clamp(x, 0, 255)) for x in v)
    # the light colour is pushed warm-ish and bright; the shadow is kept dark and purple-leaning like the kit
    light = h(np.clip(hi * .7 + np.array([255, 230, 180]) * .3, 0, 255))
    shadow = h(np.clip(lo * .6 + np.array([40, 26, 44]) * .4, 0, 255))
    return dict(light=light, shadow=shadow, mid=h(mid))

PAL0 = dict(light="#ffe6b4", shadow="#2a1a26", mid="#8a6a5a")


# ------------------------------------------------------------------ lit plate (the depthlight form idea, for UI)
def lit_plate(c, path, base, pal=PAL0, ink_w=8, rim=True, shadow_off=(7, 10), band=.20, grad=.16):
    """a plate drawn as a lit form: hard offset drop shadow, base colour with a soft top-to-bottom gradient,
    one crisp shadow band along the bottom, a warm rim inside the top edge, then the ink edge."""
    b = path.getBounds(); x0, y0, x1, y1 = b.left(), b.top(), b.right(), b.bottom(); h = y1 - y0
    sh = skia.Path(path); sh.offset(*shadow_off)
    c.drawPath(sh, fillp("#000000", 120))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear(points=[(0, y0), (0, y1)],
                colors=[col(mixc(base, pal["light"], grad)), col(base), col(mixc(base, pal["shadow"], grad * .8))]))
    c.drawPath(path, p)
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(x0, y1 - h * band, x1, y1), fillp(mixc(base, pal["shadow"], .28), 150))
    if rim:
        c.drawPath(path, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=ink_w * 1.6,
                   Color=col(pal["light"], 120), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2)))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + max(3, h * .05)), fillp(pal["light"], 110))
    c.restore()
    c.drawPath(path, strokep(INKC, ink_w))

def glow(c, x, y, r, colr, a=140):
    """screen-blended radial light (depthlight.glow) - for in-world devices only"""
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [col(colr, a), col(colr, 0)], [0, 1]))
    c.drawCircle(x, y, r, p)

def draw_bg(c, bg, k=1.0, cx=540, cy=960, paint=None):
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
    c.drawImage(bg, 0, 0, LIN, paint); c.restore()

def grey_paint(k, dark=.0):
    """saturation down by k, darkened by dark (colour matrix)"""
    s = 1 - k; lr, lg, lb = .2126, .7152, .0722; d = 1 - dark
    m = [(lr * (1 - s) + s) * d, lg * (1 - s) * d, lb * (1 - s) * d, 0, 0,
         lr * (1 - s) * d, (lg * (1 - s) + s) * d, lb * (1 - s) * d, 0, 0,
         lr * (1 - s) * d, lg * (1 - s) * d, (lb * (1 - s) + s) * d, 0, 0,
         0, 0, 0, 1, 0]
    return skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))


# ------------------------------------------------------------------ arrows and small marks
def hand_arrow(c, pts, p, colr=CREAM, w=12, head=34):
    """a hand-drawn arrow drawn on up to p (0..1), ink edge under, head at the current end"""
    if p <= 0: return
    path = smooth_path(pts); m = skia.PathMeasure(path, False); L = m.getLength()
    seg = skia.Path(); m.getSegment(0, L * clamp(p), seg, True)
    c.drawPath(seg, strokep(INKC, w + 8)); c.drawPath(seg, strokep(colr, w))
    if p > .2:
        pos, tan = m.getPosTan(L * clamp(p)); a = math.atan2(tan.y(), tan.x()); x, y = pos.x(), pos.y()
        hd = skia.Path(); hd.moveTo(x + math.cos(a) * head * .5, y + math.sin(a) * head * .5)
        for d in (2.45, -2.45): hd.lineTo(x + math.cos(a + d) * head, y + math.sin(a + d) * head)
        hd.close(); c.drawPath(hd, strokep(INKC, 8)); c.drawPath(hd, fillp(colr))

def sparkle(c, x, y, r, a=255, colr="#fff6d8"):
    p = skia.Path(); p.moveTo(x, y - r)
    for (dx, dy) in ((.22, -.22), (1, 0), (.22, .22), (0, 1), (-.22, .22), (-1, 0), (-.22, -.22), (0, -1)):
        p.lineTo(x + dx * r, y + dy * r)
    p.close(); c.drawPath(p, strokep(INKC, max(2, r * .16), a * .8)); c.drawPath(p, fillp(colr, a))


# ================================================================== 1. freeze frame + "yep, that's me"
def freeze_label(c, f, bg, text="YEP. THAT'S ME.", target=(540, 700), rx=150, ry=190,
                 strip_y=300, from_side=-1, pal=PAL0, n=LEN_FREEZE):
    """Record-scratch freeze. f0 snaps (the joke is the stop): the picture drains to 85 % grey and darkens,
    except an eased soft ellipse round the target, which keeps colour (the Emu War rule: one thing in colour).
    A printed-dot screen appears; a cream label strip slides in from the side (12 f, out_back) with a hand
    arrow drawn on to the target (10 f). Hold to f 80, strip leaves 10 f, colour comes back 6 f.
    bg = the frame of the stressed word (held for the whole device). n = total length; fit it to the voice gap
    and end it on the next cut or the next word, never under the next phrase (default 96 f = 1.6 s)."""
    if f < 0 or f > n: return
    k = 1.0 if f < n - 10 else 1 - out_cubic((f - (n - 10)) / 10)
    draw_bg(c, bg)
    # grey version over it with a hole round the target
    lay = skia.Paint(); c.saveLayer(None, lay)
    draw_bg(c, bg, paint=grey_paint(.85 * k, .22 * k))
    # halftone dots, light, in the scene's shadow colour
    if k > 0:
        dp = fillp(pal["shadow"], 46 * k)
        for yy in range(0, H, 22):
            for xx in range((yy // 22) % 2 * 11, W, 22): c.drawCircle(xx, yy, 2.4, dp)
        hole = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut)
        hole.setShader(skia.GradientShader.MakeRadial((0, 0), 1, [col("#000000", 255), col("#000000", 255), col("#000000", 0)], [0, .75, 1]))
        c.save(); c.translate(*target); c.scale(rx * 1.2, ry * 1.2); c.drawCircle(0, 0, 1, hole); c.restore()
    c.restore()
    # label strip
    t_in = out_back((f - 4) / 12, 1.2) if f >= 4 else 0
    t_out = in_cubic((f - (n - 16)) / 10) if f > n - 16 else 0
    if t_in > 0 and t_out < 1:
        size = fit_size(text, 72, 760); tw = text_w(text, size); pw = tw + 90; ph = size * 1.7
        cx = W / 2 + from_side * ((1 - t_in) - t_out) * W
        c.save(); c.translate(cx, strip_y); c.rotate(-3 * from_side)
        lit_plate(c, rrect(-pw / 2, -ph / 2, pw / 2, ph / 2, 16), CREAM, pal, ink_w=9)
        letters(c, text, 0, 0, size, fill="#2a1c22", edge=CREAM, shadow=False)
        c.restore()
        ap = clamp((f - 12) / 10) * (1 - t_out)
        sx = cx + from_side * -1 * 0 + (pw * .25 if target[0] > cx else -pw * .25); sy = strip_y + ph / 2 + 18
        ex, ey = target[0] - (rx * .9 if target[0] > sx else -rx * .9) * .0, target[1] - ry * 1.0
        hand_arrow(c, [(sx, sy), ((sx + ex) / 2 + 40 * from_side, (sy + ey) / 2), (ex, ey)], ap, CREAM, 11, 34)


# ================================================================== 2. "+1000 AURA" pop
def aura_pop(c, f, x, y, amount="+1000", word="AURA", target=None, pal=PAL0):
    """the amount pops (8 f, house pop 1.10) in gold lettering, the word under it in cream; both drift up 70 px
    over the hold and fade out over the last 12 f. Behind the TARGET (the person earning it) a warm back-light
    glow swells (depthlight: back light is the aura) with 3 small sparkles - in-world light, so it uses the
    scene's light colour. No sound by default."""
    if f < 0 or f > LEN_AURA: return
    a = 1 - in_cubic((f - (LEN_AURA - 12)) / 12) if f > LEN_AURA - 12 else 1.0
    if target is not None:
        g = out_cubic(f / 14) * a
        glow(c, target[0], target[1], 300 + 30 * math.sin(f / 9), pal["light"], 210 * g)
        for i, (dx, dy, r) in enumerate(((-150, -90, 26), (140, -150, 20), (170, 40, 16))):
            ps = clamp((f - 4 - i * 4) / 8)
            if ps > 0: sparkle(c, target[0] + dx, target[1] + dy - f * .4, r * pop(ps), 255 * a)
    rise = -70 * out_cubic(f / LEN_AURA)
    s = pop(f / 8)
    if s <= 0: return
    c.save(); c.translate(x, y + rise); c.scale(s, s)
    letters(c, amount, 0, 0, 132, fill=GOLD, alpha=a, rot=-4)
    letters(c, word, 0, 118, 96, fill=CREAM, alpha=a, rot=-4)
    c.restore()


# ================================================================== 3. roast / verdict stamp
def verdict_stamp(c, f, x, y, text="CAP", colr=RED, tilt=-12, size=150, claim=None, pal=PAL0):
    """a rubber stamp that LANDS (the snap is the joke): 1.7 -> 0.94 -> 1.0 over 6 f, a 3 f ink splash ring,
    double box in the stamp's ink, pale wear specks, multiplied onto what it lands on. Optional claim =
    (text, x, y, size): the thing being judged, drawn first in house lettering, so the stamp sits on a corner
    of it and the claim stays readable. Fade out over the last 10 f."""
    if f < 0 or f > LEN_STAMP: return
    a = 1 - in_cubic((f - (LEN_STAMP - 10)) / 10) if f > LEN_STAMP - 10 else 1.0
    if claim:
        ct, cx, cy, cs = claim[:4]; head = claim[4] if len(claim) > 4 else None
        cp = pop(clamp((f + 18) / 8))                                       # the claim is already up when the stamp lands
        c.save(); c.translate(cx, cy); c.rotate(2); c.scale(cp, cp); c.saveLayerAlpha(None, int(255 * a))
        tw_ = text_w(ct, cs); pw_ = tw_ + 110                                # a paper slip, so the red stamp reads (red-on-red rule)
        top, bot = (-cs * 1.5, cs * 1.9) if head else (-cs * .88, cs * .88)  # with a head line the slip has room below for the stamp
        lit_plate(c, rrect(-pw_ / 2, top, pw_ / 2, bot, 10), PAPER, pal, ink_w=8)
        if head: letters(c, head, 0, -cs * 1.0, cs * .3, fill="#6a4a30", edge=PAPER, shadow=False)
        letters(c, ct, 0, 0, cs, fill="#3a2418", edge=PAPER, shadow=False)
        c.restore(); c.restore()
    if f < 6: sc = lerp(1.7, .94, out_cubic(f / 4)) if f < 4 else lerp(.94, 1.0, (f - 4) / 2)
    else: sc = 1.0
    fw = font(size); tw = fw.measureText(text); w, h = tw + 70, size * 1.4
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(sc, sc)
    lay = skia.Paint(BlendMode=skia.BlendMode.kMultiply, Alphaf=a * (min(1, f / 2 + .5)))
    c.saveLayer(None, lay)
    for kk, sw in ((0, 12), (18, 5)):
        c.drawPath(rrect(-w / 2 - kk, -h / 2 - kk, w / 2 + kk, h / 2 + kk, 12), strokep(colr, sw))
    c.drawString(text, -tw / 2, size * .36, fw, fillp(colr))
    rnd = random.Random(len(text) * 7)
    for i in range(70):
        c.drawCircle(rnd.uniform(-w / 2 - 18, w / 2 + 18), rnd.uniform(-h / 2 - 18, h / 2 + 18), rnd.uniform(1.5, 5), fillp("#ffffff", 200))
    c.restore()
    if 0 <= f < 5:                                                    # the landing splash ring
        r = w * .55 + 60 * f; c.drawCircle(0, 0, r, strokep(colr, 8 * (1 - f / 5), 160 * (1 - f / 5)))
    c.restore()

def bump_offset(f, at=0, px=14):
    """camera bump for the stamp landing: 1 frame push, settles in 4 (apply to the shot's camera)"""
    d = f - at
    return 0.0 if d < 0 or d > 4 else px * (1 - d / 4) * (1 if d % 2 == 0 else -.5)


# ================================================================== 4. achievement / mission banner (generic)
def achievement(c, f, line="STILL STANDING: 25 YEARS", head="ACHIEVEMENT", y=210, icon="shield", pal=PAL0, colr=GOLD):
    """our own banner (no game's design, font or sound): a dark lit plate with a gold edge drops in from the top
    (12 f, out_back 1.3), a round medal with a drawn icon pops on its left (8 f, from f 6), HEAD small in gold,
    LINE big in cream; sparkles run along the edge once (f 10-30); holds to f 100, rises out 12 f."""
    if f < 0 or f > LEN_ACHIEVE: return
    t_in = out_back(f / 12, 1.3); t_out = in_cubic((f - 106) / 12) if f > 106 else 0
    yy = y - 260 * (1 - t_in) - 300 * t_out
    size = fit_size(line, 70, 660); x0, x1 = 70, 1010; h = 210
    c.save(); c.translate(0, yy)
    lit_plate(c, rrect(x0, -h / 2, x1, h / 2, 26), PLATE, pal, ink_w=8)
    c.drawPath(rrect(x0 + 10, -h / 2 + 10, x1 - 10, h / 2 - 10, 18), strokep(GOLD_D, 4, 230))
    mp = pop(clamp((f - 6) / 8)); mx = x0 + 105
    if mp > 0:
        c.save(); c.translate(mx, 0); c.scale(mp, mp)
        c.drawCircle(4, 6, 66, fillp("#000000", 110))
        p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((-18, -22), 90, [col("#fff1b8"), col(colr), col("#b0782a")], [0, .5, 1]))
        c.drawCircle(0, 0, 64, p); c.drawCircle(0, 0, 64, strokep(INKC, 8)); c.drawCircle(0, 0, 50, strokep("#b0782a", 4))
        if icon == "shield":
            s = skia.Path(); s.moveTo(-26, -30); s.lineTo(26, -30); s.lineTo(26, 0); s.quadTo(26, 26, 0, 36); s.quadTo(-26, 26, -26, 0); s.close()
            c.drawPath(s, fillp(RED)); c.drawPath(s, strokep(INKC, 6)); c.drawLine(0, -30, 0, 34, strokep(INKC, 4))
        elif icon == "star":
            s = skia.Path()
            for i in range(10):
                r = 34 if i % 2 == 0 else 15; a_ = -math.pi / 2 + i * math.pi / 5
                (s.moveTo if i == 0 else s.lineTo)(math.cos(a_) * r, math.sin(a_) * r)
            s.close(); c.drawPath(s, fillp(CREAM)); c.drawPath(s, strokep(INKC, 6))
        c.restore()
    tx = (mx + 80 + x1 - 30) / 2
    letters(c, head, tx, -48, 40, fill=colr, shadow=False)
    letters(c, line, tx, 30, size, fill=CREAM)
    if 10 <= f <= 30:
        u = (f - 10) / 20; sparkle(c, lerp(x0 + 30, x1 - 30, u), -h / 2, 18)
    c.restore()


# ================================================================== 5. "one eternity later" time card
def time_card(c, f, bg, text="FIVE MONTHS LATER...", y=760, pal=PAL0):
    """the time-skip card in OUR lettering: the shot dims to 45 % and its colour drains a little (10 f in),
    a parchment ribbon unrolls from the middle (12 f, out_cubic) carrying the words in dark brown house
    lettering, a slow 2 % push on the picture behind; holds to f 70; all fade out over 12 f.
    Tell the truth: the time named must be the real one (fact sheet)."""
    if f < 0 or f > LEN_TIMECARD: return
    e = env(f, 10, 70, 12)
    draw_bg(c, bg, 1 + .02 * f / LEN_TIMECARD)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp("#100a10", 140 * e))
    u = out_cubic(clamp((f - 4) / 12)) * (1 if f <= 70 else 1 - in_cubic((f - 70) / 12))
    if u <= 0: return
    size = fit_size(text, 84, 820); tw = text_w(text, size); pw = (tw + 120) * u; ph = size * 1.9
    c.save(); c.translate(W / 2, y); c.rotate(-2)
    body = rrect(-pw / 2, -ph / 2, pw / 2, ph / 2, 10)
    lit_plate(c, body, PAPER, pal, ink_w=8)
    for sx in (-1, 1):                                              # the two rolled ends
        rx = sx * pw / 2; rl = rrect(rx - 16, -ph / 2 - 12, rx + 16, ph / 2 + 12, 14)
        lit_plate(c, rl, "#c49a5a", pal, ink_w=7, shadow_off=(5, 7))
    c.save(); c.clipPath(body, doAntiAlias=True)
    letters(c, text, 0, 2, size, fill="#4a2a1e", edge=PAPER, shadow=False)
    c.restore(); c.restore()


# ================================================================== 6. refuse / approve two-panel split
def split_choice(c, f, top_img, bot_img, top_label="SCOPE", bot_label="SNOW", top_box=None, bot_box=None, pal=PAL0):
    """the choice format as OUR two drawn panels, stacked for 9:16 (never the original photo layout):
    each panel is a crop of one of our shots where the character acts the refuse / the approve himself.
    Panel 1 slides in from the left (10 f, out_cubic), panel 2 from the right 8 f later; ink gutter 14 px.
    The judgement is a small drawn mark (red cross / green tick) beside a cream tag of 1-3 words.
    The lower panel runs on under the caption band (no flat card anywhere); its face stays above y 1230.
    top_box / bot_box = (x, y, w, h) source crops; default the middle of each image."""
    if f < 0 or f > LEN_SPLIT: return
    c.drawRect(skia.Rect.MakeWH(W, H), fillp("#14101a"))
    out = in_cubic((f - 108) / 12) if f > 108 else 0
    panels = [(top_img, top_box, top_label, 120, 700, -1, 0, False), (bot_img, bot_box, bot_label, 716, 1800, 1, 8, True)]
    for img, box, lab, y0, y1, side, delay, ok in panels:
        t = out_cubic((f - delay) / 10)
        if t <= 0: continue
        dx = side * (1 - t) * W + side * out * W
        ph = y1 - y0; pw = 1000; x0 = 40 + dx
        if box is None:
            bw = img.width(); bh = bw * ph / pw; box = (0, (img.height() - bh) / 2, bw, bh)
        bx, by, bw, bh = box
        clip = rrect(x0, y0, x0 + pw, y1, 18)
        c.save(); c.clipPath(clip, doAntiAlias=True)
        c.drawImageRect(img, skia.Rect.MakeXYWH(bx, by, bw, bh), skia.Rect.MakeLTRB(x0, y0, x0 + pw, y1), LIN)
        c.restore(); c.drawPath(clip, strokep(INKC, 14))
        # tag + mark, on the right side, upper part of the panel
        ts = fit_size(lab, 60, 380); tw = text_w(lab, ts)
        tx1 = x0 + pw - 30; tx0 = tx1 - tw - 150; ty = y0 + 40
        mt = pop(clamp((f - delay - 8) / 8))
        if mt > 0:
            c.save(); c.translate((tx0 + tx1) / 2, ty + 52); c.scale(mt, mt); c.translate(-(tx0 + tx1) / 2, -(ty + 52))
            lit_plate(c, rrect(tx0, ty, tx1, ty + 104, 22), CREAM, pal, ink_w=8)
            letters(c, lab, tx0 + 120 + tw / 2, ty + 52, ts, fill="#2a1c22", edge=CREAM, shadow=False)
            mx, my = tx0 + 60, ty + 52
            if ok:
                c.drawCircle(mx, my, 34, fillp(GREEN)); c.drawCircle(mx, my, 34, strokep(INKC, 7))
                pth = skia.Path(); pth.moveTo(mx - 16, my + 1); pth.lineTo(mx - 4, my + 14); pth.lineTo(mx + 18, my - 14)
                c.drawPath(pth, strokep(CREAM, 9))
            else:
                c.drawCircle(mx, my, 34, fillp(RED)); c.drawCircle(mx, my, 34, strokep(INKC, 7))
                for s_ in (1, -1): c.drawLine(mx - 14, my - 14 * s_, mx + 14, my + 14 * s_, strokep(CREAM, 9))
            c.restore()


# ================================================================== 7. side-eye / blank stare snap zoom
def stare_zoom(c, f, bg, focus=(540, 700), k=1.7, lines=True, pal=PAL0):
    """the snap zoom onto a face (the snap IS the device): 1.0 -> k in 4 frames (out_cubic), then a slow 2 %
    creep; ink focus lines rush in from the frame edge for the first 10 f and fade; a soft dark vignette.
    The FACE must be drawn for it by the Artist (side-eye, deadpan, pained smile: kit gags.reaction_fx);
    this device only frames it. Ends on a cut (no zoom-out)."""
    if f < 0 or f > LEN_STARE: return
    z = lerp(1.0, k, out_cubic(f / 4)) * (1 + .02 * f / LEN_STARE)
    fx, fy = focus
    # move the focus toward the upper-middle third as we zoom (face above the caption band)
    t = out_cubic(f / 4); tx, ty = lerp(fx, 540, t), lerp(fy, 700, t)
    c.save(); c.translate(tx, ty); c.scale(z, z); c.translate(-fx, -fy); c.drawImage(bg, 0, 0, LIN); c.restore()
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((540, 760), 1100, [col("#000000", 0), col("#000000", 0), col(pal["shadow"], 170)], [0, .55, 1]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    if lines and f < 12:
        a = 1 - f / 12; rnd = random.Random(11)
        for i in range(46):
            ang = rnd.uniform(0, 2 * math.pi); r0 = rnd.uniform(560, 720); r1 = 1500
            w0 = rnd.uniform(6, 14)
            x0, y0 = 540 + math.cos(ang) * r0, 760 + math.sin(ang) * r0 * 1.3
            x1, y1 = 540 + math.cos(ang) * r1, 760 + math.sin(ang) * r1 * 1.3
            n = (math.sin(ang + math.pi / 2), -math.cos(ang + math.pi / 2))
            q = skia.Path(); q.moveTo(x0, y0); q.lineTo(x1 + n[0] * w0, y1 + n[1] * w0); q.lineTo(x1 - n[0] * w0, y1 - n[1] * w0); q.close()
            c.drawPath(q, fillp(INKC, 190 * a))


# ================================================================== 8. sarcastic label with pointer arrow
def sarcastic_label(c, f, text, x, y, to, pal=PAL0, plate=PLATE, fill=CREAM, tilt=-4):
    """a short sarcastic tag (6 words or fewer, turn word last) on a dark lit plate with a cream edge,
    popping in (8 f), then a hand-drawn cream arrow drawn on from the plate to `to` (10 f, from f 6),
    ending ON the thing it names, never across a face. Holds; fades out over the last 10 f.
    Two lines with ' / '."""
    if f < 0 or f > LEN_LABEL: return
    a = 1 - in_cubic((f - (LEN_LABEL - 10)) / 10) if f > LEN_LABEL - 10 else 1.0
    lines = [s.strip() for s in text.split(" / ")]
    size = min(fit_size(s, 64, 820) for s in lines); tw = max(text_w(s, size) for s in lines)
    pw, ph = tw + 80, size * 1.35 * len(lines) + 44
    c.saveLayerAlpha(None, int(255 * a))
    ap = clamp((f - 6) / 10)
    sx = x + (pw * .3 if to[0] > x else -pw * .3); sy = y + (ph / 2 + 10 if to[1] > y else -ph / 2 - 10)
    mx = (sx + to[0]) / 2 + (60 if to[0] < x else -60); my = (sy + to[1]) / 2
    hand_arrow(c, [(sx, sy), (mx, my), to], ap, CREAM, 12, 36)
    s = pop(f / 8)
    if s > 0:
        c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
        lit_plate(c, rrect(-pw / 2, -ph / 2, pw / 2, ph / 2, 20), plate, pal, ink_w=8)
        c.drawPath(rrect(-pw / 2 + 8, -ph / 2 + 8, pw / 2 - 8, ph / 2 - 8, 14), strokep(CREAM, 3, 200))
        for i, s_ in enumerate(lines):
            letters(c, s_, 0, -ph / 2 + 22 + size * .68 + i * size * 1.35, size, fill=fill)
        c.restore()
    c.restore()


# ================================================================== 9. deep-fry flash
def deep_fry(c, f, bg, focus=(540, 700), pal=PAL0):
    """a 2-frame burn on the absolute peak, decaying over 14 f: saturation x2.4, contrast up, warm push,
    a sharpening kernel, a 4 % bulge toward the focus and a 2-frame 10 px shake. Use once per video, only on
    a hero's power peak; never on a wound, a death or a victim."""
    if f < 0 or f > LEN_FRY: return
    k = 1.0 if f < 2 else 1 - out_cubic((f - 2) / 14)
    s = 1 + 1.4 * k; ct = 1 + .55 * k
    lr, lg, lb = .2126, .7152, .0722
    def row(i):
        base = [lr * (1 - s), lg * (1 - s), lb * (1 - s)]; base[i] += s
        return [v * ct for v in base]
    off = -(ct - 1) * .5 * 255 / 255
    m = row(0) + [0, off + .10 * k] + row(1) + [0, off + .02 * k] + row(2) + [0, off - .06 * k] + [0, 0, 0, 1, 0]
    cf = skia.ColorFilters.Matrix(m)
    sharpen = skia.ImageFilters.MatrixConvolution(skia.ISize(3, 3), [0, -1 * k, 0, -1 * k, 1 + 4 * k, -1 * k, 0, -1 * k, 0],
                                                  1.0, 0.0, skia.IPoint(1, 1), skia.TileMode.kClamp, False)
    p = skia.Paint(ColorFilter=cf, ImageFilter=sharpen)
    dx = (10 if f % 2 == 0 else -10) if f < 2 else 0
    z = 1 + .04 * k
    c.save(); c.translate(focus[0] + dx, focus[1]); c.scale(z, z); c.translate(-focus[0], -focus[1])
    c.drawImage(bg, 0, 0, LIN, p); c.restore()
    if k > .3:
        q = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
        q.setShader(skia.GradientShader.MakeRadial(focus, 900, [col("#ff7a2a", 90 * k), col("#ff3a1a", 0)], [0, 1]))
        c.drawRect(skia.Rect.MakeWH(W, H), q)


# ================================================================== 10. fake error box (generic)
def error_box(c, f, title="ERROR", msg="CASTLE NOT CRUSHED", buttons=("RETRY", "GO HOME"), x=560, y=560,
              copies=1, hot=1, pal=PAL0):
    """our own error window (no operating system's look, font, icon or sound): a cream panel with a dark title
    bar and gold edge, a round red '!' drawn in ink, the message in dark house lettering, two lit buttons; the
    HOT button glows (the punch word goes there). Pops in (8 f); copies > 1 stack down-right every 10 f (the
    error cascade). Holds; drops out 10 f."""
    if f < 0 or f > LEN_ERROR: return
    out = in_cubic((f - 100) / 10) if f > 100 else 0
    ms = fit_size(msg, 66, 640)
    w, h = 940, 400
    for i in range(copies):
        s = pop((f - i * 10) / 8)
        if s <= 0: continue
        ox, oy = x + i * 34, y + i * 40 + out * 400
        c.save(); c.translate(ox, oy); c.scale(s, s); c.saveLayerAlpha(None, int(255 * (1 - out)))
        lit_plate(c, rrect(-w / 2, -h / 2, w / 2, h / 2, 18), CREAM, pal, ink_w=9)
        bar = rrect(-w / 2 + 9, -h / 2 + 9, w / 2 - 9, -h / 2 + 74, 12)
        c.drawPath(bar, fillp(PLATE)); c.drawLine(-w / 2 + 9, -h / 2 + 74, w / 2 - 9, -h / 2 + 74, strokep(GOLD_D, 4))
        letters(c, title, -w / 2 + 40 + text_w(title, 40) / 2, -h / 2 + 42, 40, fill=GOLD, shadow=False)
        bx = w / 2 - 50; by = -h / 2 + 42                                # the close box
        c.drawPath(rrect(bx - 22, by - 22, bx + 22, by + 22, 6), fillp(RED)); c.drawPath(rrect(bx - 22, by - 22, bx + 22, by + 22, 6), strokep(INKC, 5))
        for s_ in (1, -1): c.drawLine(bx - 9, by - 9 * s_, bx + 9, by + 9 * s_, strokep(CREAM, 5))
        ix, iy = -w / 2 + 90, 0                                          # the '!' icon
        c.drawCircle(ix + 4, iy + 6, 46, fillp("#000000", 90)); c.drawCircle(ix, iy, 46, fillp(RED)); c.drawCircle(ix, iy, 46, strokep(INKC, 8))
        c.drawRoundRect(skia.Rect.MakeLTRB(ix - 7, iy - 30, ix + 7, iy + 8), 6, 6, fillp(CREAM)); c.drawCircle(ix, iy + 22, 8, fillp(CREAM))
        letters(c, msg, (ix + 70 + w / 2 - 40) / 2, -20, ms, fill="#2a1c22", edge=CREAM, shadow=False)
        for j, b in enumerate(buttons):
            bw_ = 270; bx0 = w / 2 - 40 - (len(buttons) - j) * (bw_ + 24) + 24; by0 = h / 2 - 104
            hotb = (j == hot)
            if hotb: glow(c, bx0 + bw_ / 2, by0 + 36, 170, GOLD, 120 + 60 * math.sin(f / 6))
            lit_plate(c, rrect(bx0, by0, bx0 + bw_, by0 + 80, 14), GOLD if hotb else "#d9cdb2", pal, ink_w=7, shadow_off=(4, 6))
            letters(c, b, bx0 + bw_ / 2, by0 + 40, fit_size(b, 46, bw_ - 30), fill="#2a1c22", edge=GOLD if hotb else "#d9cdb2", shadow=False)
        c.restore(); c.restore()


# ------------------------------------------------------------------ helpers to run a device on a frame
def to_image(arr):
    """HxWx3 uint8 RGB -> skia.Image"""
    a = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)

def render(bg_arr, fn):
    """draw the bg, then fn(canvas, bg_image) - returns HxWx3 uint8"""
    s = skia.Surface(W, H); c = s.getCanvas(); img = to_image(bg_arr); c.drawImage(img, 0, 0)
    fn(c, img)
    out = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    return out[:, :, :3].copy()

DEVICES = {
    "freeze_label": (freeze_label, LEN_FREEZE, "record-scratch freeze + label strip + arrow; target stays in colour"),
    "aura_pop": (aura_pop, LEN_AURA, "+N AURA gold pop with back-light glow on the target"),
    "verdict_stamp": (verdict_stamp, LEN_STAMP, "rubber stamp lands on a claim (roast / verdict word)"),
    "achievement": (achievement, LEN_ACHIEVE, "generic achievement / mission banner with medal"),
    "time_card": (time_card, LEN_TIMECARD, "'... LATER' time-skip ribbon over the dimmed shot"),
    "split_choice": (split_choice, LEN_SPLIT, "refuse / approve as two stacked panels of our own shots"),
    "stare_zoom": (stare_zoom, LEN_STARE, "snap zoom onto a reacting face with focus lines"),
    "sarcastic_label": (sarcastic_label, LEN_LABEL, "6-word-max tag with hand arrow"),
    "deep_fry": (deep_fry, LEN_FRY, "one-shot saturation/contrast/sharpen burn on a power peak"),
    "error_box": (error_box, LEN_ERROR, "generic error window, hot button carries the punch"),
}
