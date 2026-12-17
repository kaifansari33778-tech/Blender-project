"""cover.py - the 9:16 cover of well_thrown: "Sometimes strict = love" -> video/well_thrown/cover.png (1080x1920).
The boy big at the front right, scared, looking up; the father behind him and bigger, from below, stern;
the night village and the moon behind; embers in the air. Plain title low, no strip. Usage: python build/cover.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shotkit import *
import cast_story as CS
import shots_B as B

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "cover.png")
FONT = os.path.join(ROOT, "..", "..", "agents", "artist", "kit", "ArchivoBlack-Regular.ttf")


LANT = (165, 255)                                              # the lantern he holds high: the hard key light
L, RD = (-.6, -.55, .58), (.6, -1, 0)                          # key from the lantern (upper left), cold moon rim from behind-right
HX, HY, HR = 545, 430, 128                                     # his head, small and high: a worm's-eye view
RIMC = (.75, .82, 1.0)
CLOAK, CLOAK_SH, LINING = "#7a2630", "#2a0a12", "#3a2a44"
TUNIC, TUNIC_SH = "#6b4a32", "#2a180e"
TROUS, TROUS_SH = "#3e3840", "#121016"
LEATH, LEATH_SH = "#5e3c22", "#20120a"


def sky_plate():
    img = CS.sky("#05061a", "#1e1c44", "#5a2a3a", .55)
    p = Plane(); CS.stars(p, 90, 5, 900)
    p.flat(ellipse(HX + 25, HY - 30, 360, 360), "#fff0d0", alpha=.16, blur=40)              # the moon right behind his head: a halo
    p.flat(ellipse(HX + 25, HY - 30, 265, 265), "#f6ecd8")
    for k in range(6): p.flat(ellipse(HX + 25 + math.cos(k) * 130, HY - 30 + math.sin(k * 1.7) * 120, 30 + k * 6, 22 + k * 4), "#d8ccb8", alpha=.5)
    rng = np.random.default_rng(2)
    for j, (base, col) in enumerate(zip((1060, 1150, 1250), ("#241c38", "#151026", "#0a0712"))):
        xs = np.linspace(-80, 1160, 13); ys = [base + rng.uniform(-40, 40) - 70 * math.sin(x / 260 + j) for x in xs]
        p.flat(spline(list(zip(xs, ys)) + [(1160, 1980), (-80, 1980)], t=.25), col)
    p.flat(spline([(-80, 1800), (300, 1770), (800, 1780), (1160, 1810), (1160, 1980), (-80, 1980)], t=.3), "#1a1418")     # the ground at his feet
    for k in range(26):
        x = rng.uniform(-40, 1120); y = rng.uniform(1810, 1940); p.flat(ellipse(x, y, rng.uniform(40, 80), rng.uniform(14, 24)), mix("#2a2228", "#4a3e44", rng.uniform(0, 1)))
        p.ink(ellipse(x, y, 60, 18), 3, alpha=.6)
    img = D.compose([(p, {})], base=img)
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    for x0, y0, s_, ph in B.RIDERS[:4]: B.horse(c, 860 + x0 * .2, 1120 + y0 * .01, s_ * .26, 30, ph, col=(.03, .02, .05), rim=(1, .75, .5))
    hz = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    return img * (1 - hz[..., 3:4]) + hz[..., :3] * hz[..., 3:4]


def F(p, shape, col, sh, ink=9, R=30, core=.12):
    form(p, shape, col, light=L, shade=sh, core=core, ink=ink, rim=RIMC, rim_dir=RD, rim_px=5, R=R)


def hero():
    """the father, built for the cover: wool cloak blowing out behind, sheepskin mantle, belted tunic, trousers,
    leather boots, the well rope coiled over his shoulder, a trimmed beard; lantern up, the other arm out to shield"""
    p = P(1.3); look = dict(CS.LOOKS["father"]); look["beard"] = "#241814"
    # the cloak, blowing out to the right behind him
    F(p, spline([(390, 560), (700, 555), (880, 640), (1050, 820), (1075, 1060), (1010, 1320), (960, 1560), (880, 1500), (820, 1640), (760, 1420), (700, 1200), (560, 900)], t=.6), CLOAK, CLOAK_SH, R=60)
    F(p, spline([(900, 700), (1050, 860), (1060, 1060), (1000, 1300), (960, 1540), (930, 1300), (960, 1050), (930, 860)], t=.6), LINING, "#140c1a", ink=7, R=40)
    for x0, x1 in ((760, 840), (840, 920), (690, 760)): p.stroke([(x0, 700), (x1, 1100), (x1 - 20, 1450)], 8, 4, CLOAK_SH, alpha=.7, taper=(.3, .5))
    # legs, wide stance, nearer (bigger) at the bottom
    for hip, ank in (((470, 1240), (330, 1620)), ((640, 1240), (770, 1620))):
        w0, w1 = 70, 92; dx, dy = ank[0] - hip[0], ank[1] - hip[1]; n = math.hypot(dx, dy); nx, ny = -dy / n, dx / n
        q = [(hip[0] + nx * w0, hip[1] + ny * w0), (ank[0] + nx * w1, ank[1] + ny * w1), (ank[0] - nx * w1, ank[1] - ny * w1), (hip[0] - nx * w0, hip[1] - ny * w0)]
        F(p, spline(q, t=.25), TROUS, TROUS_SH, R=40)
        for k in range(3):
            t = .3 + k * .2; cx, cy = hip[0] + dx * t, hip[1] + dy * t; p.stroke([(cx - nx * 40, cy - ny * 40 - 10), (cx + nx * 30, cy + ny * 30 + 12)], 5, 3, TROUS_SH, alpha=.7, taper=(.4, .4))
    for cx, toe in ((320, -1), (780, 1)):                          # boots: shaft, folded cuff, foot, straps
        F(p, spline([(cx - 95, 1560), (cx + 95, 1560), (cx + 105, 1740), (cx + 95 + toe * 90, 1770), (cx + 80 + toe * 120, 1825), (cx - 80 + toe * 40, 1835), (cx - 110, 1780)], t=.4), LEATH, LEATH_SH, R=50)
        F(p, spline([(cx - 108, 1520), (cx + 108, 1520), (cx + 112, 1590), (cx - 112, 1590)], t=.3), "#8a5c36", LEATH_SH, ink=8, R=20)
        for yy in (1655, 1710): p.stroke([(cx - 100, yy), (cx + 102, yy - 6)], 12, 12, "#2a1a10", taper=(0, 0)); p.flat(ellipse(cx + 70, yy - 4, 11, 9), "#b0a090")
        p.flat(ellipse(cx + toe * 40, 1832, 150, 16), "#140c08")
    # the tunic, flaring at the hem; seen from below, so the belt and hem bow upwards
    tun = spline([(385, 580), (705, 580), (790, 980), (860, 1300), (700, 1280), (545, 1255), (390, 1280), (235, 1300), (300, 980)], t=.5)
    F(p, tun, TUNIC, TUNIC_SH, R=60)
    p.stroke([(250, 1290), (390, 1268), (545, 1243), (700, 1268), (845, 1290)], 6, 6, "#c8a070", alpha=.8, taper=(0, 0))   # hem stitching
    for u in (-.5, -.15, .2, .55): p.stroke([(545 + u * 220, 1040), (545 + u * 300, 1250)], 7, 3, TUNIC_SH, alpha=.75, taper=(.5, 0))
    belt = [(300, 1010), (420, 990), (545, 978), (670, 990), (790, 1010)]
    p.stroke(belt, 62, 62, INK_W, taper=(0, 0)); p.stroke(belt, 48, 48, LEATH, taper=(0, 0)); p.stroke([(x, y - 14) for x, y in belt], 6, 6, "#8a5c36", alpha=.8, taper=(0, 0))
    F(p, poly([(510, 948), (585, 948), (585, 1010), (510, 1010)]), "#c8c0b0", "#4a4a52", ink=7, R=6)              # iron buckle
    p.flat(poly([(528, 964), (567, 964), (567, 994), (528, 994)]), LEATH)
    F(p, spline([(640, 1010), (735, 1012), (742, 1120), (690, 1150), (640, 1115)], t=.4), LEATH, LEATH_SH, ink=7, R=20)   # pouch
    # the rope, coiled over his right shoulder and across the chest
    p.stroke([(410, 600), (520, 760), (660, 930), (735, 990)], 34, 34, INK_W, taper=(0, 0)); p.stroke([(410, 600), (520, 760), (660, 930), (735, 990)], 24, 24, "#b08a52", taper=(0, 0))
    for k in range(9):
        t = k / 8; x, y = 410 + 325 * t, 600 + 390 * t; p.stroke([(x - 10, y + 8), (x + 10, y - 8)], 4, 4, "#5a4024", taper=(0, 0))
    for k in range(3): p.ink(ellipse(745 - k * 6, 640 + k * 8, 70, 40, rot=-.4), 26); p.stroke([(x, y) for x, y in zip(745 - k * 6 + 70 * np.cos(np.linspace(0, 6.3, 40)), 640 + k * 8 + 40 * np.sin(np.linspace(0, 6.3, 40)))], 18, 18, "#b08a52", taper=(0, 0))
    # sheepskin mantle over the shoulders
    CS.collar(p, HX, HY + 8, HR * 1.12, 8, L, RD)
    # arms: the lantern thrust up, the other arm flung out over the boy
    G.sleeve(p, (400, 650), LANT, look, L, RD, HR * .32, ink=10, bend=.15, hold_over=lambda q, h: CS.lantern(q, h[0], h[1] - 8, 175, L, RD))
    G.sleeve(p, (700, 660), (950, 870), look, L, RD, HR * .32, ink=10, bend=-.18)
    for (sx, sy), (hx, hy) in (((400, 650), LANT), ((700, 660), (950, 870))):       # leather bracers
        t = .78; bx, by = sx + (hx - sx) * t, sy + (hy - sy) * t
        p.stroke([(bx - (hy - sy) * .0, by), (sx + (hx - sx) * .9, sy + (hy - sy) * .9)], 46, 44, INK_W, taper=(0, 0)); p.stroke([(bx, by), (sx + (hx - sx) * .9, sy + (hy - sy) * .9)], 34, 32, LEATH, taper=(0, 0))
    q = P(1.3)
    G.head_full(q, look, HX, HY, HR, 10, -32, SP(brows="angry", lid=.3, look=(-.1, .55), mouth="grit", iris="#3a2418", ears=False), L, RD, ink=ink_for(HR))
    G.over(p, q)
    return silrim(p, RD, .4, 7)


def picture():
    """worm's-eye view: the father stands tall against the moon, lantern thrust high, his other arm flung out to shield
    the boy who clings to his leg; raiders' torches on the far ridge; a dutch tilt"""
    bg = sky_plate()
    boy = CS.figure("son", 265, 1450, 112, 30, -22, SP(brows="worried", lid=0, look=(.6, -.7), mouth="o", marks=("sweat",), iris="#4a3020"), L, RD, cry=.9,
                    arms=[dict(side=1, hand=(400, 1540), bend=-.3)])
    fa = hero()
    img = D.compose([(p, {}) for p in (fa, boy)], base=bg)
    Lt = dict(core=[(LANT[0], LANT[1] + 110, 240, (1, .8, .45), .8)],
              glow=[(LANT[0], LANT[1] + 110, 950, (1, .62, .28), .6, 1.7), (HX + 25, HY - 30, 650, (.75, .8, 1), .3, 1.8)],
              bloom=(.82, .28, (1, .82, .6)), vig=.45, sat=1.08, vig_col=(.02, .01, .05))
    lit = G.light_pass(img, Lt)
    img = np.clip(G.finish(img, Lt, G.grade_params(lit, 28), None, .95), 0, 1)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), -6, 1.12)                                     # dutch tilt
    return cv2.warpAffine(img.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def title(img):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    r_ = np.random.default_rng(3)                                   # embers
    for _ in range(60):
        x, y, s = r_.uniform(0, W), r_.uniform(200, 1500), r_.uniform(2, 6)
        c.drawCircle(x, y, s, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .7, .35, r_.uniform(.3, .8)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5)))
    tf = skia.Typeface.MakeFromFile(FONT); y = 1020
    for line in ([("SOMETIMES", "#ffffff")], [("STRICT ", "#ffffff"), ("= LOVE", "#ffd21a")]):
        txt = "".join(t for t, _ in line); s = min(190.0, 100.0 * 900 / skia.Font(tf, 100).measureText(txt)); f = skia.Font(tf, s)
        x = (W - f.measureText(txt)) / 2; y += s * .8
        run = [(skia.TextBlob.MakeFromString(t, f), f.measureText(t), col) for t, col in line]
        for k in range(3):
            xx = x
            for blob, w, col in run:
                if k == 0: pa = skia.Paint(AntiAlias=True, Color=skia.Color(18, 8, 10, 170), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
                elif k == 1: pa = skia.Paint(AntiAlias=True, Color=skia.Color(30, 16, 20), Style=skia.Paint.kStroke_Style, StrokeWidth=s * .14, StrokeJoin=skia.Paint.kRound_Join)
                else: pa = skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)]))
                c.drawTextBlob(blob, xx + (9 if k == 0 else 0), y + (13 if k == 0 else 0), pa); xx += w
        y += s * .3
    t = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    return img * (1 - t[..., 3:4]) + t[..., :3] * t[..., 3:4]


if __name__ == "__main__":
    out = (np.clip(title(picture()), 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out); print("ok", OUT)
