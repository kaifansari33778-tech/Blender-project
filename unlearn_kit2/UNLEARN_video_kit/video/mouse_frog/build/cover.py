"""cover.py - mouse_frog cover: "WRONG PEOPLE DROWN YOU". A worm's-eye view from the waterline: the mouse STANDS on a rock at the
front right, braced, gripping the red string; the string runs taut to the frog diving away into the pond; the eagle huge in the
sky behind, rimmed by the sun. Dutch tilt, hard sun key, inked 2D. Usage: python build/cover.py -> video/mouse_frog/cover.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shotkit import *
import cast_story as CS
import cast_animals as A

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "cover.png")
FONT = os.path.join(ROOT, "..", "..", "agents", "artist", "kit", "ArchivoBlack-Regular.ttf")
SUN = (720, 330)
BRACE = dict(lid=.25, tilt=24, look=(.6, .1), mouth="scream", open=.55, squint=.2, sweat=True)

def picture():
    bg = CS.bg_of(lambda c: CS.water_low(c, 1500, SUN))
    def cast(c):
        A.draw_eagle(c, 620, 420, 215, "dive", flip=1, roll=-20)
        CS.rock(c, 800, 1960, 520, 230, "#9a948a", "#55504a", 9, seed=3)
        fr = CS.frog(c, 200, 1660, 170, ("swim_tuck", "jump", .7), yaw=-90, roll=12, face="happy")
        CS.splash(c, 170, 1700, 140, seed=5)
        mi = A.draw_mouse(c, 790, 1770, 380, "tug", BRACE, flip=-1)
        CS.string(c, [fr["an1"], (500, 1700), (660, 1700), mi["paw_n"]], w=12)
        A.draw_mouse(c, 790, 1770, 380, "tug", BRACE, flip=-1)
        CS.string(c, [(mi["paw_n"][0] - 30, mi["paw_n"][1] + 5), mi["paw_n"], (mi["paw_f"][0] + 10, mi["paw_f"][1] + 20)], w=12)
    pl = CS.plane_of(cast)
    img = D.compose([(pl, {})], base=bg)
    Lt = dict(glow=[(*SUN, 900, (1, .88, .55), .5, 1.6), (900, 1500, 500, (1, .8, .5), .2, 2.0)], bloom=(.82, .35, (1, .9, .7)), vig=.3, sat=1.05, vig_col=(.08, .05, .12))
    img = np.clip(G.finish(img, Lt, G.grade_params(G.light_pass(img, Lt), 60), None, .95), 0, 1)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 5, 1.1)
    return cv2.warpAffine(img.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def title(img):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile(FONT); y = 690
    for line in ([("WRONG PEOPLE", "#ffffff")], [("DROWN ", "#ffd21a"), ("YOU", "#ffffff")]):
        txt = "".join(t for t, _ in line); s = min(190.0, 100.0 * 930 / skia.Font(tf, 100).measureText(txt)); f = skia.Font(tf, s)
        x = (W - f.measureText(txt)) / 2; y += s * .8
        run = [(skia.TextBlob.MakeFromString(t, f), f.measureText(t), col) for t, col in line]
        for k in range(3):
            xx = x
            for blob, w, col in run:
                if k == 0: pa = skia.Paint(AntiAlias=True, Color=skia.Color(18, 8, 10, 180), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
                elif k == 1: pa = skia.Paint(AntiAlias=True, Color=skia.Color(30, 16, 20), Style=skia.Paint.kStroke_Style, StrokeWidth=s * .14, StrokeJoin=skia.Paint.kRound_Join)
                else: pa = skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)]))
                c.drawTextBlob(blob, xx + (9 if k == 0 else 0), y + (13 if k == 0 else 0), pa); xx += w
        y += s * .3
    t = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    return img * (1 - t[..., 3:4]) + t[..., :3] * t[..., 3:4]

if __name__ == "__main__":
    out = (np.clip(title(picture()), 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out); print("ok", OUT)
