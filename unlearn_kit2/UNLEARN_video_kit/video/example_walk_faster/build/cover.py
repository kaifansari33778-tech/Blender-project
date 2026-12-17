"""cover.py - the 9:16 cover of walk_faster: "Fast Walker, Fast Brain?" -> video/walk_faster/cover.png (1080x1920).

The planner big at the front right (navy bomber, rust collar, coffee, calm side-eye at us); the follower in the mustard
puffer behind him and bigger, earbuds in, happily in the way; Artist B's golden-hour street with the low sun between them.
The one graphic is the cyan prediction route: footprints and a dotted line swerving round the follower on the pavement.
Plain title low, no strip or box. Reads walk_cast and cast_B only (never writes to them). One process.
Usage: python cover.py"""
import os, sys, math
import numpy as np, cv2, skia
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
if BUILD not in sys.path: sys.path.insert(0, BUILD)
import walk_cast as G, cast_B as B
from walk_cast import D, Plane, ellipse, SP
W, H = 1080, 1920
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "cover.png")
THUMB = os.path.join(ROOT, "work", "cover", "cover_thumb.png")

SUN = (812, 205)                      # low sun at the end of the street, between the two heads
FL = (-.3, -.45, .84)                 # soft front fill: both faces stay clear against the light
def cam(): return B.Cam((2.2, 2.5, 8.0), (2.2, 2.5, 30.0), f=1000.0, cx=812, cy=300)   # raised, level: ground shows behind them

FO = (408, 490, 240)                  # follower: head x, y, r (behind, bigger)
PL = (742, 915, 212)                 # planner: head x, y, r (front right)

def cuff(p, hand, v, w, ln, col, sh, rd, lw):
    """a deep ribbed cuff under the ball hand (walk_cast's is thin and the big ball hides it). v: the way the forearm points"""
    n = math.hypot(*v); v = (v[0] / n, v[1] / n); P_ = lambda u, t: (hand[0] - v[0] * t - v[1] * w * u, hand[1] - v[1] * t + v[0] * w * u)
    shp = G.spline([P_(-.98, 10), P_(-1.06, ln * .5), P_(-1.04, ln), P_(0, ln * 1.07), P_(1.04, ln), P_(1.06, ln * .5), P_(.98, 10), P_(0, 4)], t=.45)
    m = G.form(p, shp, col, light=FL, shade=sh, core=.08, grad=.8, ink=lw, R=w * .6).full()
    for u in np.linspace(-.8, .8, 8): p.stroke([P_(u, 12), P_(u, ln * .9)], 4, 4, sh, alpha=.75, clip=m, taper=(0, 0))

def no_ticks(p):
    """leave out walk_cast's small crease tick at the elbow: at this size it reads as a stray spike"""
    st = p.stroke
    p.stroke = lambda *a, **k: None if (k.get("taper") == (0, .6) and k.get("alpha") == .85) else st(*a, **k)
    return st

def wipe(p, x0, x1, y0, y1, side="both"):
    """paint out ink leftovers: each row runs from the clean colour left of the box to the clean colour right of it"""
    t = np.linspace(0, 1, x1 - x0, dtype=np.float32)[None, :, None]
    b = p.rgb[y0:y1, x1 + 1:x1 + 2]; a = p.rgb[y0:y1, x0 - 2:x0 - 1] if side == "both" else b
    p.rgb[y0:y1, x0:x1] = a * (1 - t) + b * t; p.a[y0:y1, x0:x1] = 1

def follower_planes():
    x, y, r = FO; rd = B.rim_dir_to(SUN, x, y)
    p = Plane(); p.ink_k = 1.25; st = no_ticks(p)
    G.person(p, "follower", x, y, r, 8, 2, SP(eyes="closed", mouth="smile", brows="raised", mouth_w=1.4), FL, rd, ink=14, rim="#ffd8a0", bottom=6.4,
             head_yaw=16, w=.9, arms=[dict(sh="left", hand=(168, 1376), bend=.115, hr=r * .25, w=r * .262,
             hold_under=lambda q, h: cuff(q, h, (.36, .93), r * .225, r * .42, G.PUFF_DK, G.PUFF_SH, rd, 12))])
    wipe(p, 189, 206, 898, 962, "right")                                                                 # the broken line in the armpit, beside the strap
    st([(182, 876), (184, 905), (186, 932), (185, 957), (179, 985), (171, 1012)], 19, 19, D.INK, taper=(0, 0))
    st([(169, 1050), (167, 1085), (165, 1116)], 10, 10, D.INK, taper=(0, 0))
    B.backrim(p, SUN, x, y, col="#ffd27e", width=14, k=.95)
    return p

def planner_planes():
    x, y, r = PL; rd = B.rim_dir_to(SUN, x, y)
    sh = Plane(); sh.flat(ellipse(x - 130, y + 60, 300, 380), (.10, .06, .07), alpha=.38, blur=60)     # his shade on the follower
    p = Plane(); p.ink_k = 1.32; st = no_ticks(p)
    def cup(q, h): cuff(q, h, (-.87, -.49), r * .235, r * .46, G.RUST, G.RUST_SH, rd, 12); G.cup(q, h[0] - 8, h[1] - 8, 212, FL, rd)
    G.person(p, "planner", x, y, r, -24, 2, SP(mouth="smirk", lid=.16, look=(-.1, .02), brows="smug"), FL, rd, ink=15, rim="#ffd8a0",
             bottom=5.0, arms=[dict(sh="near", hand=(352, 1318), bend=-.62, hr=r * .27, w=r * .265, hold_under=cup)])
    wipe(p, 595, 624, 1288, 1346, "right")                                                                        # the barb where the elbow line ends
    st([(580, 1384), (592, 1366), (602, 1347), (609, 1329), (613, 1312), (615, 1298)], 22, 14, D.INK, taper=(.35, .5))
    B.backrim(p, SUN, x, y, col="#ffd27e", width=14, k=1.0)
    p.stroke([(424, 1292), (458, 1309), (488, 1320), (500, 1308), (505, 1280)], 13, 13, D.INK, alpha=.9, taper=(.1, .35))      # the back light bleaches this edge: ink it again
    return sh, p

def shoe(c, x, y, s_, ang, left):
    """one shoe print lying on the pavement (toe at -y before the turn): a sole waisted at the arch and a separate heel"""
    m = -1 if left else 1; pa = skia.Path()
    pa.moveTo(-.20 * m, .12); pa.cubicTo(-.34 * m, -.16, -.24 * m, -.56, .02 * m, -.56); pa.cubicTo(.30 * m, -.56, .30 * m, -.18, .17 * m, .12); pa.close()
    pa.addRoundRect(skia.Rect(-.18, .20, .18, .50), .15, .15)
    mt = skia.Matrix.Scale(s_, s_); mt.postRotate(ang); mt.postScale(1, .74); mt.postTranslate(x, y); pa.transform(mt)
    cy = D.C(G.CYAN)
    g = skia.Paint(AntiAlias=True, Color=skia.Color4f(*cy, .75), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5 + s_ * .07)); c.drawPath(pa, g)
    c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*cy, 1)))
    c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(.9, 1, 1, .9), Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, s_ * .03)))

def route():
    """the cyan layer: his next steps as footprints on the pavement, swerving round the follower and down to him (toes our way).
    Placed in the open gap right of the follower's head, sized by the camera's own depth so they lie on the ground."""
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    pts = G.smooth_pts([(806, 322), (812, 360), (846, 410), (900, 470), (925, 535), (880, 600), (838, 655), (900, 735), (940, 830)], 500)
    d = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(pts[:-1], pts[1:])])]
    q = 34.0; k = 0
    while q < d[-1]:
        i = min(len(pts) - 9, max(8, int(np.searchsorted(d, q)))); (x, y), (x2, y2) = pts[i - 8], pts[i + 8]
        sz = 26 + .22 * (pts[i][1] - 300); th = math.atan2(y2 - y, x2 - x); side = (1 if k % 2 else -1) * sz * .36
        shoe(c, pts[i][0] - math.sin(th) * side, pts[i][1] + math.cos(th) * side * .7, sz, math.degrees(th) + 90, k % 2)
        q += sz * .92; k += 1
    return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255

def picture():
    c_ = cam()
    bg, info = B.street_plate(c_, "gold", sun_at=SUN, skip=("trees", "bus", "awning"))
    fo = follower_planes(); sh, pl = planner_planes()
    L = B.street_light(info, "gold", sun=SUN, glow_k=1.5, ray_k=.4, haze_k=.16); L["vig"] = .24
    occl = np.clip(fo.a + pl.a, 0, 1)
    Lw = dict(core=[], glow=L["glow"], rays=dict(src=SUN, mask=info["sky"], k=.4, length=.75, tint=L["rays"]["tint"]), haze=L["haze"],
              motes=dict(box=(0, 120, 1080, 1000), n=44, seed=27, col="#ffe8c0", k=.45), bloom=L["bloom"], vig=L["vig"], sat=1.0, vig_col=L["vig_col"])
    base = D.compose([(bg, {"blur": 2.2})], base=np.zeros((H, W, 3), np.float32))
    img = D.compose([(q, {}) for q in (fo, sh, pl)], base=base)
    prm = [0.05, 1.150879575565385]                          # the approved cover's grade, pinned: only the arms may change
    img = np.clip(G.finish(img, Lw, prm, occl, .95), 0, 1)
    r_ = route(); m = (1 - occl)[..., None]                 # after the grade, so the cyan stays cyan; the figures cover it
    un = r_[..., 3:4] * m
    rgb = r_[..., :3]                                           # toarray gives unpremultiplied colour
    return img * (1 - un) + rgb * un

def title(img):
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile("C:/Windows/Fonts/ariblk.ttf")
    y = 1470
    for line, width in (([("FAST ", "#ffffff"), ("WALKER,", "#ffffff")], 950), ([("FAST ", "#ffffff"), ("BRAIN?", "#ffd21a")], 950)):
        txt = "".join(t for t, _ in line); s = min(150.0, 100.0 * width / skia.Font(tf, 100).measureText(txt)); f = skia.Font(tf, s)
        x = (W - f.measureText(txt)) / 2; y += s * .8
        run = [(skia.TextBlob.MakeFromString(t, f), f.measureText(t), col) for t, col in line]
        for k in range(3):                                     # soft shadow, dark outline, fill: a whole line at a time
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
    if not cv2.imwrite(OUT, out): sys.exit("could not write " + OUT)
    cv2.imwrite(THUMB, cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", OUT, out.shape)
