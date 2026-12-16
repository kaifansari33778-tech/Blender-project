"""lizard_chicken Shorts cover, 1080x1920: BETRAYAL BLINDNESS.

One moment, the hero picture the flock sees: the night of a rescue, from the river side, low. THE WATER MONITOR huge on THE ROCK, chest-up,
three-quarter with the long snout to screen left (a monitor, never a frog), the fresh daisy garland on his neck, his PUBLIC kind face, but
the near eye slid round to the viewer. The full moon sits behind his back (upper right) and rims his spine, ring rows and garland.
GOLDIE (golden ruff), just pulled from the river, dripping on the sand at the foot of the rock, looks up at him adoringly. Behind him, on the
yard, the crowd of hens gazes up at him like a hero. At the rock's foot, in its hollow, a few feathers (easy to miss).
Place: A's RiverWorld through my own lens (cam_at: low over the river's edge looking up the bank to the yard; the hen house and log left out:
the crowd is the background). THE ROCK is drawn in screen space (LC.rock view 'back': the river side, the hollow on our side).
Blue night palette (RIVER_SUN 'moon'), warm accents: Goldie's gold, the daisies' yellow hearts, the lizard's lit yellow ring rows, a warm
lantern-free glint on her drips. The near river under the sand is the dark cool field the title sits on.
One light pass and ONE grade over the whole picture (measured, clamped), the painted colours of the figures mixed back (keep_mix), a mild toe
(dog_farmer cover lesson), neutral darks. The lizard is drawn through the shots' shared lift (shots_B.lift_fig): grey-brown, lit rings.
Title low, no strip: BETRAYAL (white) / BLINDNESS (yellow, huge), heavy dark outline, ink above y 1600; the bottom-left corner left as water.
Cast: lizard_cast.py, READ-ONLY. shots_B is imported read-only for lift_fig.
python3 build/cover.py  ->  cover.png  +  build/work/cover_small.png (the 270x480 check)"""
import os, sys, math, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as LC
from lizard_cast import D, Plane, ellipse, spline, mix, INK_W, W, H
from shots_B import lift_fig
from shots_A import toe_curve, water_detail
import shotutil as U
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "work", "cover_small.png")
CACHE = os.path.join(HERE, "cache_cover")             # gitignored (video/*/build/cache*/)
RW = LC.RiverWorld()
TOD = "moon"

EYE, TARGET, FOCAL, CY = (.6, .8, -2.2), (0.0, 1.6, 4.0), 900.0, 820.0   # low at the river's edge, looking up the bank to the yard
MOON = (850, 445)                                     # the moon on screen: behind his back, upper right
ROCK = (560.0, 1290.0, 980.0)                        # the rock's base middle x, y and width (screen px; view 'back')
LIZ = dict(x=425.0, y=585.0, s=515.0, yaw=-28.0, pitch=6.0, head_yaw=-18.0, head_pitch=-18.0)
GOLDIE = (720.0, 1152.0, 318.0)
SHORE = (1262.0, 1318.0)                             # the wet sand shelf (top, waterline)                       # her body centre and length, on the sand at the rock's foot (right)
CROWD = (-40.0, 700.0, 1120.0, 900.0)                 # the crowd region on the yard behind the rock (far row top .. near row)
LF = (-.3, -.45, .84)
LIZ_TINT = (.62, .6, .7)                              # the moon tint on him, kept warm enough that the yellow ring rows read                                 # the figures' soft front fill (the moon behind gives the rim), as in the shots


def rd_to(a, b):
    v = np.array([b[0] - a[0], b[1] - a[1]], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]))

def cam():
    return RW.cam_at(EYE, TARGET, f=FOCAL, cy=CY)

def sun_dir(c, sx, sy):
    d = c.fwd + c.r * ((sx - c.cx) / c.f) + c.u * ((c.cy - sy) / c.f); return tuple(d / np.linalg.norm(d))

def plate():
    """the river bank and the yard at night through my lens, kept on disk"""
    os.makedirs(CACHE, exist_ok=True)
    c = cam()
    key = "bank_" + hashlib.sha1(repr((LC._filehash(LC.__file__), MOON, EYE, TARGET, FOCAL, CY, TOD, "v1")).encode()).hexdigest()[:12]
    path = os.path.join(CACHE, key + ".npz")
    if not os.path.exists(path):
        r = RW.render(c, TOD, sun=sun_dir(c, *MOON), rock=False, house=False, log=False, flock=0)
        np.savez(path, img=r["img"].astype(np.float32), occl=r["occl"].astype(np.float32), mat=r["mat"], sun=np.array(r["sun_xy"]),
                 water=np.asarray(r["water_mask"], np.float32))
    z = np.load(path, allow_pickle=True)
    return dict(img=z["img"], occl=z["occl"], mat=z["mat"], sun=tuple(z["sun"]), water=z["water"])

TINT = np.array(LC.RiverWorld.tint(TOD), np.float32)
def moon_rim(pl, d, col, width, k):
    """the moon's rim on the edges that face it (D.silhouette_rim), but never over the ink: the outline is put back where it was dark"""
    a = np.maximum(pl.a, 1e-4)[..., None]; st = np.clip(pl.rgb / a, 0, 1)
    ink = (st @ np.float32([.299, .587, .114]) < .14) & (pl.a > .3)
    keep = pl.rgb.copy()
    D.silhouette_rim(pl, d, col, width=width, k=k)
    pl.rgb[ink] = keep[ink]; return pl

def side_shade(pl, toward, k=.35, col=(.78, .82, 1.0)):
    """one shadow shape per form, at night: the side away from the moon darker and cooler (a soft ramp across the form's own box),
    so the moon rim on the near-moon edge has a dark form to sit on"""
    a = np.clip(pl.a, 0, 1); ys, xs = np.nonzero(a > .05)
    if not len(xs): return pl
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; ext = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip(.5 - ((xx - cx) * toward[0] + (yy - cy) * toward[1]) / (2 * ext), 0, 1)
    m = (1 - k * t)[..., None] * (1 - (1 - np.array(col, np.float32)) * t[..., None])
    pl.rgb *= m; return pl
def tint(pl, k=1.35):
    pl.rgb *= np.minimum(1.0, TINT * k)[None, None, :]; return pl


# ---------------------------------------------------------------- the layers
def crowd_layer(head):
    p = Plane()
    LC.flock(p, 150, CROWD, LF, rd_to((540, 900), MOON), seed=7, golden=False, pose="awed", s_far=38.0, s_near=96.0, look_at=head)
    p.rgb[:] = cv2.GaussianBlur(p.rgb, (0, 0), 1.6); p.a[:] = cv2.GaussianBlur(p.a, (0, 0), 1.6)
    hz = np.array(D.C(LC.RIVER_SUN[TOD]["haze"]), np.float32)
    p.rgb[:] = p.rgb * .82 + hz[None, None, :] * p.a[..., None] * .18
    return tint(p, 1.25)

def rock_layer():
    p = Plane(); x, y, w = ROCK
    a = LC.rock(p, "old", LF, rd_to((x, y - w * .3), MOON), view="back", x=x, y=y, w=w, pile=0, daisies=False)
    tint(p, 1.15)
    side_shade(p, rd_to((x, y - w * .3), MOON), .4)
    x0, x1 = x - w / 2, x + w / 2; top = a["top"][1]
    cl = np.clip(p.a, 0, 1).copy(); rr = np.random.default_rng(12)
    for j in range(46):        # the river side's worn strata and cracks, drawn (the rock face was the biggest flat field)
        yy_ = rr.uniform(top + 40, y - 30); xa = rr.uniform(x0, x1); ln = rr.uniform(80, 260)
        p.stroke([(xa - ln, yy_), (xa, yy_ + rr.uniform(-6, 6)), (xa + ln, yy_ + rr.uniform(-8, 8))], rr.uniform(3, 7), 1.5,
                 "#9aa4c4" if j % 3 == 0 else "#1e2234", alpha=rr.uniform(.3, .6), clip=cl, taper=(.5, .5))
    yy = np.arange(H, dtype=np.float32)[:, None]
    p.rgb *= (1 - .3 * np.clip((yy - (top + 120)) / (y - top - 120), 0, 1))[..., None]     # darker toward the wet foot
    return p, a

def feathers_layer(hollow):
    """a few feathers in the hollow at the rock's foot: easy to miss (small, half in its shadow)"""
    p = Plane(); hx, hy = hollow
    for (dx, dy, ln, ang, col) in ((-60, 6, 70, -20, "feather_white"), (-10, 14, 62, 15, "flock_brown"), (40, 4, 56, -40, "rusty_red"),
                                   (85, 16, 48, 30, "feather_white")):
        LC.feather(p, hx + dx, hy + dy - 26, ln, ang, col, LF, rd_to((hx, hy), MOON), curl=.2)
    return tint(p, 1.1)

def lizard_layer():
    q = Plane()
    an = LC.lizard(q, LIZ["x"], LIZ["y"], LIZ["s"], yaw=LIZ["yaw"], pitch=LIZ["pitch"], L=LF, rd=rd_to((LIZ["x"], LIZ["y"]), MOON),
                   pose="rock_sit", face="public", garland="fresh", belly=0, head_yaw=LIZ["head_yaw"], head_pitch=LIZ["head_pitch"],
                   look=(.85, .18), lid=.2, rim="#fff0c8")
    lift_fig(q)
    a = np.maximum(q.a, 1e-4)[..., None]; st = np.clip(q.rgb / a, 0, 1)
    warm = np.clip(((st[..., 0] - st[..., 2]) - .1) / .12, 0, 1) * np.clip((st @ np.float32([.299, .587, .114]) - .4) / .15, 0, 1)
    t = np.array(LIZ_TINT, np.float32)[None, None, :] * (1 - warm[..., None]) + np.float32([.95, .9, .66])[None, None, :] * warm[..., None]
    q.rgb *= t                                            # the night tint, but the ring rows and the daisy hearts stay a lit yellow
    side_shade(q, rd_to((LIZ["x"], LIZ["y"]), MOON), .5)
    moon_rim(q, rd_to((LIZ["x"] + 300, LIZ["y"]), MOON), "#eef4ff", 26, 1.0)
    return q, an

def goldie_layer():
    p = Plane(); x, y, s = GOLDIE
    an = LC.goldie(p, x, y, s, yaw=-30, L=LF, rd=rd_to((x, y), MOON), pose="stand", face="awed", wet=.45, look=(-.75, -1.0), head_dy=-.05, beak=.18)
    hx, hy, hr = an["head"]
    for bx in (hx - hr * .55, hx + hr * .35):               # adoring: soft pink blush on the cheeks
        p.flat(ellipse(bx, hy + hr * .35, hr * .22, hr * .13), "#ff8aa0", alpha=.75, clip=np.clip(p.a, 0, 1).copy())
    tint(p, 1.45)
    side_shade(p, rd_to((x, y), MOON), .3)
    moon_rim(p, rd_to((x, y), MOON), "#e8f0ff", 7, .9)
    # the drips: a few drops falling from her ruff and belly, and a dark wet patch on the sand under her
    rr = np.random.default_rng(4)
    bx0, by0, bx1, by1 = an["box"]
    for k in range(7):
        dx = rr.uniform(bx0 + 30, bx1 - 30); dy = by1 - rr.uniform(20, 90) + k * 6
        r = rr.uniform(5, 8)
        drop = spline([(dx, dy - r * 2.4), (dx + r, dy), (dx, dy + r), (dx - r, dy)], t=.8)
        p.flat(drop, "#bcd4ee"); p.ink(drop, 2.2, "#2a3a5a"); p.flat(ellipse(dx - r * .3, dy - r * .1, r * .25, r * .4), "#ffffff", alpha=.9)
    return p, an


def shore_layer(gx, gy):
    """the wet sand shelf at the rock's foot, where Goldie stands dripping: a dark cool band with a lit waterline and a puddle"""
    p = Plane(); y0, y1 = SHORE
    shelf = spline([(-60, y0 + 10), (300, y0), (700, y0 - 6), (1140, y0 + 4), (1140, y1 + 6), (760, y1 + 14), (380, y1 + 4), (-60, y1 + 12)], t=.6)
    p.grad(shelf, [(0, "#4a4c5c"), (1, "#262834")], (0, y0), (0, y1), alpha=1.0)
    cl = np.clip(p.a, 0, 1).copy(); rr = np.random.default_rng(14)
    for j in range(80):        # wet sand ripples, drawn
        x = rr.uniform(-40, W + 40); y = rr.uniform(y0 + 6, y1); ln = rr.uniform(30, 90)
        p.stroke([(x - ln, y), (x, y - 3), (x + ln, y + 1)], 3, 1.2, "#7a809a" if j % 2 else "#161822", alpha=.5, clip=cl, taper=(.5, .5))
    p.stroke([(-60, y1 + 10), (380, y1 + 2), (760, y1 + 12), (1140, y1 + 4)], 5, 2, "#a8b4d4", alpha=.6)      # the lit waterline
    p.flat(ellipse(gx, gy + 6, 120, 18), "#20242e", alpha=.75)                                              # her puddle
    p.stroke([(gx - 90, gy + 2), (gx - 20, gy - 4), (gx + 70, gy + 2)], 3, 1, "#b8c8e8", alpha=.6)
    return p


def lens_reeds():
    """back-lit reeds right at the lens in the bottom-right corner: near-black blades, a thin cool moon rim on the moon side"""
    p = Plane(); r_ = np.random.default_rng(31)
    for k in range(26):
        u = r_.random() ** 1.3; x0 = W + 30 - u * 260
        tp = r_.uniform(1640, 1800) + u * 90; lean = -r_.uniform(-30, 100)
        pts = [(x0, H + 40), (x0 + lean * .4, (tp + H) / 2), (x0 + lean, tp)]
        w = r_.uniform(20, 40) * (1.15 - .5 * u)
        g = r_.uniform(.015, .06); p.stroke(pts, w, w * .3, (g, g, g * 1.05), taper=(0, .5))
        p.stroke([(x + w * .22, y) for x, y in pts], w * .14, 0, "#8a9ac0", alpha=.35, taper=(.3, .9))
    return p


# ---------------------------------------------------------------- the picture
def light():
    sx, sy = MOON
    return dict(core=[(sx, sy, 70, (.95, .97, 1.0), .35)],
                glow=[(sx, sy, 520, (.62, .72, 1.0), .32, 1.6), (sx - 80, sy + 260, 420, (.55, .65, .95), .14, 2.0)],
                haze=[(900, 1100, (.4, .48, .7), .08)],
                bloom=(.9, .15, (.85, .9, 1.0)), vig=.18, vig_col=(.02, .03, .07), sat=1.04)

def picture():
    r = plate()
    img = np.clip(r["img"], 0, 1).astype(np.float32)
    img = cv2.GaussianBlur(img, (0, 0), 1.2)                              # the place a little soft behind close figures
    wm = r["water"]
    wy = int(np.argmax(wm[:, W // 2] > .5)) if (wm[:, W // 2] > .5).any() else 1400
    img = water_detail(img, wy, seed=91, lit=(.62, .7, .9), dk=(.01, .015, .03), n=900, k=1.5, mask=wm)
    rk, ra = rock_layer()
    q, an = lizard_layer()
    head = an["head"][:2]
    cr = crowd_layer(head)
    fe = feathers_layer(ra.get("hollow", (ROCK[0], ROCK[1] - 40)))
    go, gan = goldie_layer()
    sh = shore_layer(gan["feet"][0][0] if isinstance(gan.get("feet"), (list, tuple)) and len(gan["feet"]) and isinstance(gan["feet"][0], (list, tuple)) else GOLDIE[0], gan["box"][3])
    planes = [(cr, dict(haze=.15, haze_col=(.36, .44, .66), blur=.8)), (rk, {}), (fe, {}), (sh, {}), (q, {}), (go, {})]
    pic = D.compose(planes, base=img)
    occl = cv2.GaussianBlur(np.clip(np.maximum.reduce([p.a for p, _ in planes]), 0, 1), (0, 0), 6)
    L = light()
    prm = LC.grade_clamp(LC.grade_params(LC.light_pass(pic, L, occl), 31.0))
    print("grade (black, gamma)", prm)
    fin = LC.finish(pic, L, prm, occl, .94)
    fin = LC.keep_mix(fin, pic, q.a * (1 - go.a), keep=.55, prm=prm)
    fin = LC.keep_mix(fin, pic, go.a, keep=.5, prm=prm)
    fin = toe_curve(fin, (.2, 1.5, .02))
    # the lens reeds in FRONT of the light pass and the grade (true near-black, the frame's blacks), bottom-right only
    fg = lens_reeds(); fa = fg.a[..., None]
    fin = fin * (1 - fa) + np.clip(fg.rgb / np.clip(fg.a, 1e-3, None)[..., None], 0, 1) * fa
    fin = U.neutral_darks(fin, .2, .85)
    return fin, dict(liz=an, goldie=gan, rock=ra)


def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("BETRAYAL", 104, "#ffffff")], [("BLINDNESS", 158, "#ffd21a")]]
    xc = 560; y = 1336
    boxes = []
    for line in lines:
        size = line[0][1]
        widths = [skia.Font(tf, s).measureText(t) for t, s, _ in line]
        x = xc - sum(widths) / 2; y += size * .78
        for (txt, s, col), w in zip(line, widths):
            f = skia.Font(tf, s); blob = skia.TextBlob.MakeFromString(txt, f)
            c.drawTextBlob(blob, x + 8, y + 11, skia.Paint(AntiAlias=True, Color=skia.Color(4, 6, 14, 180),
                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(10, 8, 14), Style=skia.Paint.kStroke_Style,
                           StrokeWidth=s * (.2 if s < 150 else .15), StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .1
    t = surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255.0     # BGRA premultiplied
    ys, xs = np.nonzero(t[..., 3] > .1)
    print("title boxes", boxes, "ink y %d..%d x %d..%d" % (ys.min(), ys.max(), xs.min(), xs.max()))
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]], (ys.min(), ys.max(), xs.min(), xs.max())


# ---------------------------------------------------------------- the checks (the lead gate's own measures, as in the friends cover)
def flat_gate(rgb8, where=False):
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best = 0; info = None
    vals, cnt = np.unique(q, return_counts=True)
    for v in vals[np.argsort(-cnt)]:
        m = (q == v).astype(np.uint8)
        if m.sum() < best: break
        n, _, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1:
            i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
            if st[i, cv2.CC_STAT_AREA] > best:
                best = int(st[i, cv2.CC_STAT_AREA]); x, y, w, h = st[i, :4]
                info = ((int(x), int(y), int(x + w), int(y + h)), [int(c) for c in rgb8[m.astype(bool)].mean(0)])
    return (best / q.size * 100, info) if where else best / q.size * 100

def darks(rgb8):
    y = rgb8.reshape(-1, 3) @ np.array([.299, .587, .114])
    return float(np.percentile(y, .5)), [float(np.percentile(rgb8[..., k], 2)) for k in range(3)]

def field(rgb8, box):
    x0, y0, x1, y1 = box
    y = rgb8[y0:y1, x0:x1].reshape(-1, 3).astype(np.float32)
    return float((y @ np.array([.299, .587, .114])).mean()), [round(float(v)) for v in y.mean(0)]


if __name__ == "__main__":
    pic, info = picture()
    p8 = (np.clip(pic, 0, 1) * 255 + .5).astype(np.uint8)
    img, ink = title(np.clip(pic, 0, 1))
    o8 = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    cv2.imwrite(OUT, o8[..., ::-1])
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(o8[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    l05, c2 = darks(o8); g, gw = flat_gate(o8, True); g2 = U.flat_gate(o8) * 100
    l05p, c2p = darks(p8); gp, gpw = flat_gate(p8, True)
    print("luma p0.5 %.1f (<= 13 %s) | darkest 2%% per channel %s (< 20 %s, spread %d) | flat gate %.2f%% (< 4 %s) at %s, contract gate %.2f%%" % (
        l05, "PASS" if l05 <= 13 else "FAIL", [round(v, 1) for v in c2], "PASS" if max(c2) < 20 else "FAIL", max(c2) - min(c2), g,
        "PASS" if g < 4 else "FAIL", gw, g2))
    print("picture alone (no title): luma p0.5 %.1f, darkest 2%% %s, flat gate %.2f%% at %s, contract gate %.2f%%" % (
        l05p, [round(v, 1) for v in c2p], gp, gpw, U.flat_gate(p8) * 100))
    print("title field (no title, y %d..%d): mean luma %.0f, rgb %s" % ((ink[0], ink[1]) + field(p8, (int(ink[2]), int(ink[0]), int(ink[3]), int(ink[1])))))
    print("title ink bottom y %d (< 1600 %s), left x %d" % (ink[1], "PASS" if ink[1] < 1600 else "FAIL", ink[2]))
    a = info["liz"]
    print("lizard head", [round(v) for v in a["head"]], "eye", [round(v) for v in a["eye"][:2]], "snout", [round(v) for v in a["snout"]],
          "box", [round(v) for v in a["box"]], "| goldie head", [round(v) for v in info["goldie"]["head"]], "| rock", {k: info["rock"][k] for k in ("top", "hollow") if k in info["rock"]})
    print("ok", os.path.abspath(OUT))
