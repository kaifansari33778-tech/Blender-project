"""genius_habits Shorts cover, 1080x1920. Night bedroom, the bulb string glowing across the top. The hero front right, big,
three-quarter front, smug knowing face, pencil behind his ear. The cat looms behind him at the left, bigger, lit warm by the bulbs,
looking down at him. Clothes heap low in front. Title low, plain heavy text, no strip: SECRETLY / A GENIUS? (GENIUS in yellow).
The very bottom-left corner (view count) is kept clear."""
import os, sys, math
import numpy as np, cv2, skia
sys.path.insert(0, os.path.dirname(__file__))
import shots_A as S
import genius_cast as G
from genius_cast import Plane, form, ellipse, spline, poly, mix, W, H, RIM
D = G.D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "cover.png")
THUMB = os.path.join(HERE, "..", "work", "cover_thumb.png")

KEY_L, KEY_RD = (-.45, -.5, .7), (-.7, -1, 0)     # warm key from the bulbs, up-left; rim from the upper left

def cam():
    return S.aim((3.05, 1.2, 2.45), (.08, 1.85, 2.0), 540, 330, 760)

def background():
    c_ = cam()
    img = S.room().render(c_, "night_bulbs", n_lit=5, scale=1)["img"]
    p = Plane(); p.ink_k = 1.2
    glows = G.bulbs(p, c_, n_lit=5)
    g = Plane()
    for (x, y, rb, k) in glows:
        g.flat(ellipse(x, y + rb * .8, rb * 7, rb * 6), "#ffb860", alpha=.4 * k, blur=rb * 3)
        g.flat(ellipse(x, y, rb * 3, rb * 3), "#fff0c0", alpha=.7 * k, blur=rb * 1.3)
    img = D.compose([(g, {}), (p, {})], base=img)
    return cv2.GaussianBlur(img, (0, 0), 2.2), glows     # a touch soft: the room sits behind the two big figures

def cat_planes():
    p = Plane(); p.ink_k = 1.25
    cc = G.cat_cam(-14, 6, 330, 900, 215, anchor=(0, 2.0, 0))
    G.Cat("sit", head_yaw=26, head_pitch=14, eyes="open", lid=.45, look=(.6, .55), pupils="slit", ears="up").paint(
        p, cc, L=KEY_L, rd=KEY_RD, ink=13)
    D.silhouette_rim(p, (-1, -.4), "#ffcf8a", width=9, k=.55)
    return [p]

def hero_planes():
    p = Plane(); p.ink_k = 1.32
    spec = G.HSPEC(eyes="open", mouth="smirk", lid=.42, brows="smug", look=(-.15, .05))
    G.hero(p, 720, 1030, 220, 24, 4, spec, KEY_L, KEY_RD, ink=14, bottom=6.0, pocket=False)
    D.silhouette_rim(p, (-1, -.3), "#ffcf8a", width=11, k=.75)
    sh = Plane(); sh.flat(ellipse(560, 1060, 300, 360), (.05, .03, .08), alpha=.35, blur=60)   # his shadow on the cat behind
    return [sh, p]

def heap_planes():
    p = Plane(); p.ink_k = 1.3
    r_ = np.random.default_rng(31)
    blobs = [(r_.uniform(-60, 520), r_.uniform(1560, 1960), r_.uniform(170, 260), r_.uniform(80, 130)) for _ in range(9)]
    for (x, y, a, b) in sorted(blobs, key=lambda q: q[1]):
        col = S.MESS[r_.integers(0, len(S.MESS))]; ang = math.radians(r_.uniform(-25, 25))
        pts = [(x + a * math.cos(t) * math.cos(ang) - b * math.sin(t) * math.sin(ang), y + a * math.cos(t) * math.sin(ang) + b * math.sin(t) * math.cos(ang))
               for t in np.linspace(0, 2 * math.pi, 9)[:-1]]
        form(p, spline(pts, t=.8), col, light=KEY_L, shade=mix(col, "#0c0a18", .6), core=.08, grad=.8, rim=RIM, rim_dir=KEY_RD, rim_px=7, ink=10, R=b)
    return [p]

def picture():
    base, glows = background()
    planes = cat_planes() + hero_planes() + heap_planes()
    img = D.compose([(q, {}) for q in planes], base=base)
    L = dict(core=[(x, y, rb * 4, (1, .8, .5), .2 * k) for (x, y, rb, k) in glows[:5]],
             glow=[(400, 150, 1000, (1, .74, .44), .22, 1.6), (1080, 1300, 900, (.35, .45, .9), .12)],
             haze=[(100, 900, (1, .8, .55), .08)], motes=dict(box=(0, 100, 1080, 900), n=40, seed=31, col="#ffe8c0", k=.45),
             bloom=(.8, .35, (1, .84, .6)), vig=.3, sat=1.02)
    prm = G.grade_params(G.light_pass(img, L), 38.0)
    return G.finish(img, L, prm, None, .9)

def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile("C:/Windows/Fonts/ariblk.ttf")
    lines = [[("SECRETLY", 150, "#ffffff")], [("A ", 150, "#ffffff"), ("GENIUS?", 150, "#ffd21a")]]
    y = 1395
    for line in lines:
        size = line[0][1]
        widths = [skia.Font(tf, s).measureText(t) for t, s, _ in line]
        x = (W - sum(widths)) / 2; y += size * .8
        for (txt, s, col), w in zip(line, widths):
            f = skia.Font(tf, s); blob = skia.TextBlob.MakeFromString(txt, f)
            c.drawTextBlob(blob, x + 9, y + 13, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 20, 170),
                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(24, 14, 28), Style=skia.Paint.kStroke_Style,
                           StrokeWidth=s * .12, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            x += w
        y += size * .22
    t = surf.makeImageSnapshot().toarray().astype(np.float32) / 255.0     # BGRA premultiplied
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]]

if __name__ == "__main__":
    img = title(np.clip(picture(), 0, 1))
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out)
    cv2.imwrite(THUMB, cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", OUT)
