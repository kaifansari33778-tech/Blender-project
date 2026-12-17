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
L, RD = (-.5, -.5, .7), (-1, -.7, 0)


def picture():
    bg = B.vbg((0, .5, -2), (-.5, 3.6, 10), well_at=(2.2, 6), blur=2.4)()
    fa = CS.figure("father", 420, 640, 340, 22, -22, SP(brows="angry", lid=.45, look=(.5, .35), mouth="flat", iris="#3a2418"), L, RD)
    boy = CS.figure("son", 790, 1150, 240, -24, -10, SP(brows="worried", lid=0, look=(-.55, -.6), mouth="o", marks=("sweat",), iris="#4a3020"), L, RD, cry=1.1)
    img = D.compose([(p, {}) for p in (fa, boy)], base=bg)
    Lt = dict(glow=[(140, 300, 900, (.75, .8, 1), .5, 1.8), (980, 1500, 700, (1, .6, .28), .45, 1.8)], core=[(140, 300, 200, (.75, .8, 1), .4)],
              bloom=(.8, .4, (1, .85, .7)), vig=.34, sat=1.02, vig_col=(.04, .02, .08))
    lit = G.light_pass(img, Lt)
    return np.clip(G.finish(img, Lt, G.grade_params(lit, 34), None, .9), 0, 1)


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
