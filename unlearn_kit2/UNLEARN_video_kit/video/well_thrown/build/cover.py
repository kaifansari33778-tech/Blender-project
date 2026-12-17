"""cover.py - the 9:16 cover of well_thrown: "The NO that saved him" -> video/well_thrown/cover.png (1080x1920).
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


LANT = (150, 330)                                              # the lantern he holds high: the hard key light
L, RD = (-.6, -.6, .52), (.25, -1, 0)                          # key from the lantern (upper left), cold moon rim from behind and above
HX, HY, HR = 580, 640, 175


def sky_plate():
    img = CS.sky("#05061a", "#1e1c44", "#5a2a3a", .55)
    p = Plane(); CS.stars(p, 90, 5, 900)
    p.flat(ellipse(HX + 20, HY - 40, 330, 330), "#fff0d0", alpha=.16, blur=40)              # the moon right behind his head: a halo
    p.flat(ellipse(HX + 20, HY - 40, 250, 250), "#f6ecd8")
    for k in range(6): p.flat(ellipse(HX + 20 + math.cos(k) * 120, HY - 40 + math.sin(k * 1.7) * 110, 30 + k * 6, 22 + k * 4), "#d8ccb8", alpha=.5)
    rng = np.random.default_rng(2)
    for j, (base, col) in enumerate(zip((1080, 1170, 1270), ("#241c38", "#151026", "#0a0712"))):
        xs = np.linspace(-80, 1160, 13); ys = [base + rng.uniform(-40, 40) - 70 * math.sin(x / 260 + j) for x in xs]
        p.flat(spline(list(zip(xs, ys)) + [(1160, 1980), (-80, 1980)], t=.25), col)
    img = D.compose([(p, {})], base=img)
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    for x0, y0, s_, ph in B.RIDERS[:4]: B.horse(c, 330 + x0 * .32, 1120 + y0 * .01, s_ * .3, 30, ph, col=(.03, .02, .05), rim=(1, .75, .5))
    hz = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    return img * (1 - hz[..., 3:4]) + hz[..., :3] * hz[..., 3:4]


def picture():
    """worm's-eye view: the father stands tall against the moon, lantern thrust high, his other arm flung out to shield
    the boy who peeks from behind his robe; raiders' torches on the far ridge; a dutch tilt"""
    bg = sky_plate()
    boy = CS.figure("son", 905, 1170, 115, -30, -24, SP(brows="worried", lid=0, look=(-.6, -.6), mouth="o", marks=("sweat",), iris="#4a3020"), L, RD, cry=.8)
    def hold(p, h): CS.lantern(p, h[0], h[1] - 10, 170, L, RD)
    fa = CS.figure("father", HX, HY, HR, 14, -36, SP(brows="angry", lid=.3, look=(-.15, .5), mouth="grit", iris="#3a2418"), L, RD,
                   arms=[dict(side=-1, hand=LANT, bend=.18, hold_over=hold), dict(side=1, hand=(900, 1020), bend=-.12)])
    img = D.compose([(p, {}) for p in (boy, fa)], base=bg)
    Lt = dict(core=[(LANT[0], LANT[1] + 110, 220, (1, .8, .45), .8)],
              glow=[(LANT[0], LANT[1] + 110, 900, (1, .62, .28), .6, 1.7), (HX + 20, HY - 40, 600, (.75, .8, 1), .3, 1.8)],
              bloom=(.82, .28, (1, .82, .6)), vig=.45, sat=1.08, vig_col=(.02, .01, .05))
    lit = G.light_pass(img, Lt)
    img = np.clip(G.finish(img, Lt, G.grade_params(lit, 28), None, .95), 0, 1)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), -7, 1.13)                                     # dutch tilt
    return cv2.warpAffine(img.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def title(img):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    r_ = np.random.default_rng(3)                                   # embers
    for _ in range(60):
        x, y, s = r_.uniform(0, W), r_.uniform(200, 1500), r_.uniform(2, 6)
        c.drawCircle(x, y, s, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .7, .35, r_.uniform(.3, .8)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.5)))
    tf = skia.Typeface.MakeFromFile(FONT); y = 1500
    for line in ([("THE ", "#ffffff"), ("NO", "#ffd21a")], [("THAT SAVED HIM", "#ffffff")]):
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
