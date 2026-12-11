"""two_frogs Shorts cover, 1080x1920. Golden hour at the pit rim, the low sun behind the subjects.
Frog 2 front right, big, three-quarter front, a calm half-smile, looking up at them. Behind and BIGGER at the left, the crowd
led by the bullfrog C1, throat sac ballooned, leaning in and shouting down at him; C4's blue balloon and C3 beside him.
Title low, plain heavy capitals with a dark outline, no strip: NOT EVERY VOICE (white) / COUNTS (yellow).
The very bottom-left corner (view count) is kept clear. Each frog is painted with its own camera (staged in 2D)."""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib.util as _u
_sp = _u.spec_from_file_location("grade", os.path.join(HERE, "grade.py")); _g = _u.module_from_spec(_sp); sys.modules["grade"] = _g; _sp.loader.exec_module(_g)
import shots_A as A
import frogs_cast as F
from frogs_cast import D, Plane, ellipse, poly, W, H
Mask = D.Mask

import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "..", "sheets", "cover_small.png")
SUN = 9
PAL = F.sky_pal(SUN)

def background():
    """from just outside the east rim, low, looking west across the pit to the far rim, the tree line and the low sun"""
    cam = A.aim((13.0, 1.4, 1.5), (-10.0, 1.6, 0.0), 540, 900, 900)
    img = A.pit_bg(cam, SUN, (120, 240), dof=3.0, near_y=-2.0)
    img = cv2.GaussianBlur(img, (0, 0), 2.2)                 # the place is soft behind the cast
    pl = Plane(); pl.rgb[:] = img; pl.a[:] = 1
    rng = np.random.default_rng(7)
    def bank(top, cols, y0, y1, nblades, seed, dark):
        b = poly(top + [(1140, 1990), (-60, 1990)])
        pl.grad(b, cols, (540, y0), (540, y1))
        pl.stroke(top, 5, 5, PAL["rim"], alpha=.75, blur=2)          # back light along the bank's top edge
        r = np.random.default_rng(seed); xs = [p[0] for p in top]; ys = [p[1] for p in top]
        for i in range(nblades):                                       # grass blades on the edge, dark against the light
            x = r.uniform(-40, 1120); yb = np.interp(x, xs, ys) + r.uniform(2, 14); h = r.uniform(26, 80)
            lean = r.uniform(-25, 25)
            pl.stroke([(x, yb), (x + lean * .5, yb - h * .55), (x + lean, yb - h)], r.uniform(3, 6), 1,
                      D.mix(dark, "#3a4a1e", r.random()), taper=(0, .8))
    # the high rim behind, where the crowd stands over him
    bank([(-60, 1036), (160, 1048), (420, 1070), (620, 1058), (730, 975), (830, 872), (1140, 858)],
         [(0, "#5c6a2c"), (.3, "#3a4820"), (1, "#222c14")], 860, 1500, 90, 3, "#26321a")
    # the near rim he sits on
    bank([(-60, 1500), (260, 1480), (560, 1510), (820, 1530), (1140, 1505)],
         [(0, "#4e5e26"), (.2, "#33411c"), (1, "#1c2412")], 1490, 1920, 120, 7, "#1e2a12")
    return pl.rgb.copy(), cam

def staged(kind, vy, vp, x, y, head_px, fr, glow=.5, fill_k=.55, rim_k=1.3, tint=None, sat=1.0):
    cam = A.staged_cam(kind, vy, vp, x, y, head_px)
    pl, info = A.paint_staged(fr, cam, SUN, vy, glow=glow, fill_k=fill_k, rim_k=rim_k, Lw=A.back_L(vy, up=.7), tint=tint, sat=sat)
    pl.info = info
    return pl

def v_brows(pl, info, hpx, lean=1.0):
    """hard V brows pressed low over both eyes: inner ends down toward the nose"""
    (x0, y0), (x1, y1) = sorted(info["eyes"])
    cx = (x0 + x1) / 2; w = hpx * .2
    for ex, ey, s in ((x0, y0, -1), (x1, y1, 1)):
        inner = (ex - s * w * .9 + (cx - ex) * .15, ey - hpx * .02)
        outer = (ex + s * w * 1.0, ey - hpx * .16 * lean)
        mid = ((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - hpx * .015)
        pl.stroke([outer, mid, inner], hpx * .05, hpx * .035, "#2a1812", alpha=1.0, taper=(.1, .2))

def spit(pl, info, hpx, dirx, diry, n=6, seed=3):
    """a few small spit drops flying from the mouth toward him"""
    mx, my = info["mouth"]; r = np.random.default_rng(seed)
    for i in range(n):
        d = hpx * r.uniform(.35, .9); a = r.uniform(-.35, .35)
        x = mx + (dirx * math.cos(a) - diry * math.sin(a)) * d; y = my + hpx * .08 + (dirx * math.sin(a) + diry * math.cos(a)) * d
        rr = hpx * r.uniform(.012, .024)
        pl.flat(ellipse(x, y, rr * 1.3, rr), "#dff0f4")
        pl.ink(ellipse(x, y, rr * 1.3, rr), max(1.5, rr * .35), "#3a2a28")
        pl.flat(ellipse(x - rr * .35, y - rr * .3, rr * .35, rr * .25), "#ffffff")

def cast_planes():
    # the crowd, behind and bigger, up-left of him, SHOUTING down at him; C1 leads with his throat sac blown out
    angry = dict(mouth="open", open=1.0, corners=-.8, down=.45, lid=.3, tilt=30, brow=None)
    c3 = staged("c3", 25, 4, 85, 800, 280,
                F.Frog("c3", "sit", head=(0, -10, 0), face=F.FACE("shout", look=(.7, -.6), **angry), sac=.55), fill_k=.45)
    c4 = staged("c4", -12, 2, 920, 555, 270,
                F.Frog("c4", "sit", head=(0, -10, 0), face=F.FACE("furious", look=(-.4, -.6), **angry), sac=1.25), fill_k=.5)
    c1 = staged("c1", 25, 6, 405, 440, 530,
                F.Frog("c1", "lounge", head=(0, -14, 0), face=F.FACE("furious", look=(.55, -.3), **angry), sac=1.0), fill_k=.5)
    v_brows(c3, c3.info, 280); v_brows(c4, c4.info, 270); v_brows(c1, c1.info, 530)
    spit(c1, c1.info, 530, .75, .65, n=7, seed=3); spit(c4, c4.info, 270, -.6, .8, n=4, seed=5)
    for p in (c3, c4):
        p.multiply(Mask(np.ones((H, W), np.float32), 0, 0), (.84, .8, .78), alpha=1.0)   # a step further back
    # frog 2, front right, a calm content smile, lids a little down, looking up at them
    f2 = staged("frog2", -14, 6, 720, 1190, 450,
                F.Frog("frog2", "sit", face=F.FACE("warm", look=(-.5, .65), lid=.36, corners=.9, grin=.26)), glow=.45, fill_k=.6, sat=.9)
    for p in (c3, c1, c4, f2): p.frog = True
    for n, p in zip(("c3", "c4", "c1", "f2"), (c3, c4, c1, f2)):
        ys, xs = np.nonzero(p.a > .5); print(n, xs.min(), xs.max(), ys.min(), ys.max())
    shadow = Plane(); shadow.multiply(ellipse(740, 1590, 360, 44), (.25, .2, .18), alpha=.7, blur=14)
    return [c3, c4, c1, shadow, f2]

def picture():
    base, cam = background()
    planes = cast_planes()
    img0 = D.compose([(q, {}) for q in planes], base=base)
    cast = np.zeros((H, W), np.float32)
    for q in planes:
        if getattr(q, "frog", False): cast = 1 - (1 - cast) * (1 - np.clip(q.a, 0, 1))
    L = dict(glow=[(400, 360, 760, D.C(PAL["near"]), .55, 1.5), (400, 360, 200, D.C(PAL["core"]), .6, 2.2)],
             haze=[(0, 400, D.mix(PAL["near"], "#ffffff", .2), .08)], motes=dict(box=(0, 60, 1080, 1100), n=40, seed=31, col="#ffe8c0", k=.45),
             bloom=(.8, .3, (1, .84, .6)), vig=.32, sat=1.0)
    lit = F.light_pass(img0, L)
    # the cast stays OPAQUE: glow, haze, motes and bloom are air BEHIND them; on a frog keep the paint (its rim is in the paint)
    plain = D.vignette(img0, k=.32)
    p = cv2.GaussianBlur(cast, (0, 0), 1.5)[..., None] * .92
    lit = lit * (1 - p) + plain * p
    prm = F.grade_params2(lit, 36.0)
    g = F.warm_darks(F.grade_fixed(lit, prm))
    lum = D.lum(g)[..., None]; ch = .92 + .08 * cast[..., None]
    g = np.clip(lum + (g - lum) * ch, 0, 1)
    g = F.restore_sat(g, lit, cast, .85)
    return D.soften(g, .2, 1.0)

def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile(os.path.join(doodle.FONTS, "ariblk.ttf"))
    lines = [("NOT EVERY VOICE", "#ffffff", 960), ("COUNTS", "#ffd21a", 900)]
    y = 1460
    boxes = []
    for txt, col, maxw in lines:
        s = 200.0
        while skia.Font(tf, s).measureText(txt) > maxw: s -= 2
        f = skia.Font(tf, s); w = f.measureText(txt); x = W - 50 - w
        y += s * .74
        blob = skia.TextBlob.MakeFromString(txt, f)
        c.drawTextBlob(blob, x + 9, y + 12, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 4, 190)))      # hard shadow
        c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(26, 14, 10), Style=skia.Paint.kStroke_Style,
                       StrokeWidth=s * .14, StrokeJoin=skia.Paint.kRound_Join))
        c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
        boxes.append((txt, round(s), round(x), round(y)))
        y += s * .26
    print("title", boxes)
    t = surf.makeImageSnapshot().toarray().astype(np.float32) / 255.0     # BGRA premultiplied
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]]

if __name__ == "__main__":
    img = title(np.clip(picture(), 0, 1))
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out)
    cv2.imwrite(SMALL, cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", os.path.abspath(OUT))
