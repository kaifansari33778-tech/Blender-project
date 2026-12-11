"""old_mountain Shorts cover, 1080x1920: READ THE RULE AGAIN.

One moment: sunrise on the hill, after the boy's question. The old man is huge in front, chest-up, three-quarter toward the jupan he holds
up beside his face; a sly, knowing half-smile at the lens, one finger flicking a bead UP to the beam (the years he just won back: the
count goes 3 -> 4, the bead caught half-way, two clack ticks). The boy is small behind him on the crest at the upper left, one hand up,
a lightbulb grin with a drawn bulb over his head (the idea that re-read the rule).
Place: A's Pass at sunrise from low on the path below the crest (my own aimed lens; the sun put in the sky at the upper right, above the
jupan, so both figures get a warm rim from behind and the glow sits between them); the near grass in cool back-lit shade across the
bottom third cuts him at the chest and is the dark cool field the title sits on.
One light pass and ONE grade over the whole picture (measured on the picture, clamped), the painted colours of the figures mixed back
(keep_mix), a mild toe for deep neutral blacks (dog_farmer cover lesson: the shots' toe crushes a dark lower third into one flat region).
Title low, no strip: READ THE RULE (white) / AGAIN (yellow), heavy dark outline; ink above y 1600; the bottom-left corner left as grass.
Cast: mountain_cast.py, READ-ONLY (shots_A is imported read-only for its belled chest-up OLD, aimed, P_, grass_fg and toe_curve).
python3 build/cover.py  ->  cover.png  +  build/work/cover_small.png (the 270x480 check)"""
import os, sys, math, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import mountain_cast as MC
from mountain_cast import D, Plane, ellipse, spline, poly, rast, mix, INK_W, W, H, HSPEC, PAL
import shots_A as A
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "work", "cover_small.png")
CACHE = os.path.join(HERE, "cache_cover")             # gitignored (video/*/build/cache*/)

SUN = (800, 415)                                      # where the sun sits on screen: upper right, above the jupan
OLDF = (455, 800, 205)                                # his head x, y, r
JUP = (812, 838, 316, -9)                             # the jupan: centre x, y, width, turn (deg)
BOYF = (178, 806, 64)                                 # the boy's head on the crest, small behind him
BULB = (158, 640, 42)                                 # the drawn lightbulb over the boy
FG_Y = 1235                                           # the near grass edge (cuts him at the chest; the title's field)
LF = (-.35, -.45, .82)                                # the figures' soft front fill (the sun behind gives the rim), as in the shots


def rd_to(a, b):
    v = np.array([b[0] - a[0], b[1] - a[1]], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]))


# ---------------------------------------------------------------- the place
def cam():
    return A.aimed(A.P_(52.0, 0.0, .9), A.P_(70.0, 0.0, 1.0), 900.0)

def sun_dir(c, sx, sy):
    d = c.fwd + c.r * ((sx - c.cx) / c.f) + c.u * ((c.cy - sy) / c.f); return tuple(d / np.linalg.norm(d))

def pass_render():
    """A's Pass at sunrise through my lens, kept on disk (the render takes ~20 s)"""
    os.makedirs(CACHE, exist_ok=True)
    key = "pass_" + hashlib.sha1(repr((MC._filehash(MC.__file__), SUN, cam().e.tolist())).encode()).hexdigest()[:12]
    path = os.path.join(CACHE, key + ".npz")
    c = cam()
    if os.path.exists(path):
        z = np.load(path, allow_pickle=True); return dict(img=z["img"], occl=z["occl"], L=z["L"].item(), sun_xy=tuple(z["sun"]))
    r = MC.Pass().render(c, "sunrise", pine_green=True, sun=sun_dir(c, *SUN), stone=False, cairn=True)
    np.savez(path, img=r["img"].astype(np.float32), occl=r["occl"].astype(np.float32), L=np.array(r["L"], dtype=object), sun=np.array(r["sun_xy"]))
    return dict(img=r["img"], occl=r["occl"], L=r["L"], sun_xy=tuple(r["sun_xy"]))

def sky_breakup(img, occl):
    """a big smooth sky fails the flat gate after the grade (A's lesson): a soft value-noise light breakup and a diagonal ramp, sky only"""
    r_ = np.random.default_rng(59)
    n = np.zeros((H, W), np.float32)
    for s, k in ((24, .5), (60, .35), (140, .25)):
        sm = r_.uniform(-1, 1, (H // s + 2, W // s + 2)).astype(np.float32)
        n += cv2.resize(sm, (W + 2 * s, H + 2 * s), interpolation=cv2.INTER_CUBIC)[s:s + H, s:s + W] * k
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ramp = (xx - yy * .6) / 1600.0
    sky = (1 - np.clip(occl, 0, 1))[..., None]
    return img * (1 + sky * (n[..., None] * .045 + ramp[..., None] * .06))

def near_grass():
    """the near grass bank across the bottom, back-lit: cool shade, painted a step lighter than wanted (the toe darkens it), a warm rim of
    sunrise on the blade tips along its top edge, and darker toward the lens"""
    p = Plane()
    A.grass_fg(p, FG_Y, H, seed=61, col="#5e7a62", lit="#8aa478", dens=1.2)
    yy = np.arange(H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    m = (p.a > .02).astype(np.float32)
    cool = np.clip((yy - FG_Y + 40) / 500, 0, 1)
    p.rgb[:] = p.rgb * (1 - .3 * cool * m)[..., None] + np.array((.13, .16, .24), np.float32) * (.3 * cool * m)[..., None]
    deep = np.clip((yy - 1600) / 320, 0, 1) ** 1.3                        # the grass at the lens goes to a deep cool, near-neutral dark
    p.rgb[:] = p.rgb * (1 - .4 * deep * m)[..., None] + np.array((.08, .09, .11), np.float32) * (.4 * deep * m)[..., None]
    r_ = np.random.default_rng(62)
    for _ in range(130):                                          # warm rim on the tips of the tallest blades
        x = r_.uniform(-20, W + 20); yb = FG_Y + r_.uniform(10, 90); L_ = r_.uniform(70, 150); an = -math.pi / 2 + r_.uniform(-.45, .45)
        p.stroke([(x, yb), (x + L_ * .3 * math.cos(an), yb - L_ * .55), (x + L_ * .45 * math.cos(an), yb - L_)], r_.uniform(6, 11), 1.5,
                 mix("#4e6a58", "#2e4038", r_.uniform(0, .6)), taper=(0, .8))
        if r_.uniform() < .7:
            p.stroke([(x + L_ * .3 * math.cos(an) + 2, yb - L_ * .55), (x + L_ * .45 * math.cos(an) + 2, yb - L_)], 3.5, 1, "#ffc890", alpha=.8,
                     taper=(.1, .8))
    return p


def crest_bank():
    """the grass of the crest just in front of the boy (he stands beyond it: only his head and chest show), sunrise-lit tips"""
    p = Plane()
    A.grass_fg(p, 930, 1400, seed=63, col="#8a9a5a", lit="#c8c078", dens=.5, x0=-40, x1=520)
    return p


# ---------------------------------------------------------------- the boy and his bulb
def boy_layer(sun):
    p = Plane(); hx, hy, r = BOYF
    rd = rd_to((hx, hy), sun)
    MC.boy(p, hx, hy, r, yaw=24, pitch=-6, spec=HSPEC(eyes="open", mouth="laugh", lid=0.0, brows="raised", look=(.55, -.1)), L=LF, rd=rd,
           bottom=(1060 - hy) / r, braid_side=1)
    D.silhouette_rim(p, rd, "#ffd49a", width=7, k=1.0)
    return p

def bulb_layer():
    """the drawn idea bulb: a pale glass ball with a glowing filament, a screw base, three tick rays"""
    p = Plane(); x, y, r = BULB
    MC.form(p, ellipse(x, y, r, r * 1.02), "#fff4b8", light=(-.4, -.6, .7), shade="#f2c860", core=.12, grad=.6, rim="#ffffff", rim_dir=(-1, -1),
            rim_px=4, ink=6, R=r)
    # the filament: two thin support wires up from the base and a small coil of 3 turns between them, in dark amber
    for sg in (-1, 1):
        p.stroke([(x + sg * r * .2, y + r * .85), (x + sg * r * .26, y + r * .05)], max(2, r * .045), max(2, r * .045), "#8a4a12", taper=(0, 0))
    coil = [(x - r * .26 + r * .52 * t + r * .09 * math.sin(t * 6 * math.pi), y + r * .05 - r * .1 * math.cos(t * 6 * math.pi))
            for t in np.linspace(0, 1, 40)]
    p.stroke(coil, max(2.5, r * .055), max(2.5, r * .055), "#9a5210", taper=(0, 0))
    base = poly([(x - r * .45, y + r * .85), (x + r * .45, y + r * .85), (x + r * .36, y + r * 1.35), (x - r * .36, y + r * 1.35)])
    MC.form(p, base, "#a8a8b0", light=(-.4, -.6, .7), shade="#5a5a66", core=.1, rim=None, ink=6, R=r * .3)
    for j in range(2):
        yj = y + r * (1.0 + .17 * j)
        p.stroke([(x - r * .42, yj), (x + r * .42, yj + r * .04)], max(2.5, r * .05), max(2.5, r * .05), "#4a4a56", taper=(0, 0))
    for a in (-150, -90, -30, 180 + 25, -5):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        p.stroke([(x + ca * r * 1.3, y + sa * r * 1.3), (x + ca * r * 1.75, y + sa * r * 1.75)], 7, 4, "#ffe070", taper=(0, .3))
    return p


# ---------------------------------------------------------------- the old man, the jupan and the flick
def finger(p, base, tip, w, rd):
    """one finger out of a ball hand (the cast's hands are balls): a sausage with a rounded tip, the skin's soft shade, ink"""
    sh = D.taper_poly([base, ((base[0] + tip[0]) / 2, (base[1] + tip[1]) / 2), tip], w, w * .92, taper=(0, 0))
    sh = D.path_union(sh, ellipse(tip[0], tip[1], w * .46, w * .46))
    MC.form(p, sh, MC.SKIN, light=LF, shade=MC.SKIN_SH, core=.2, grad=.7, rim=MC.RIM, rim_dir=rd, rim_px=3, ink=9, R=w * .5)

def old_layer(sun):
    p = Plane(); hx, hy, r = OLDF; jx, jy, jw, ja = JUP
    rd = rd_to((hx, hy), sun)
    out = {}
    # the state 3 years with the 4th years bead caught half-way to the beam (jupan takes floats: the flick in-between)
    def jup_flick(p_):
        out["j"] = MC.jupan(p_, jx, jy, jw, ja, LF, rd_to((jx, jy), sun), state=dict(years=3.55, months=0, second=0))
    probe = MC.jupan(Plane(), jx, jy, jw, ja, LF, rd, state=dict(years=3.55, months=0, second=0))
    bx, by = probe["beads"][9][:2]                                        # rod 1 (years, units), its 4th lower bead: half-way up
    box = probe["box"]
    grip = (bx - jw * .07, box[3] + 34)                                   # the near hand grips the bottom bar under that rod
    spec = HSPEC(eyes="open", mouth="smirk", smirk_side=1, lid=.42, look=(-.25, .05), iris="#4a3022")
    A.OLD(p, hx, hy, r, yaw=16, pitch=-4, spec=spec, L=LF, rd=rd, cheeks="returned", health="strong", age="now", clothes="bed",
          bottom=A.U.chest_up(hy, r), brows="calm", jupan=jup_flick,
          arms=[dict(sh="far", hand=(hx - r * 1.0, H + 200), hr=50, bend=.1, front=False),
                dict(sh="near", hand=grip, hr=52, bend=-.2, front=True)])
    tip = (bx + 4, by + jw * .045)                                        # the finger tip under the bead, flicking it up to the beam
    finger(p, (grip[0] + 8, grip[1] - 30), tip, 26, rd)
    for k_, dx_ in enumerate((-jw * .085, jw * .085)):                    # two speed ticks beside the bead: it is moving UP
        p.stroke([(bx + dx_, by + jw * .05), (bx + dx_ * 1.1, by - jw * .03)], 6, 2, "#2a1c18", alpha=.85, taper=(.6, 0))
    MC.bead_clack(p, bx + jw * .1, by - jw * .02, s=26, col="#2a1c18")
    D.silhouette_rim(p, rd, "#ffd49a", width=14, k=1.0)
    D.silhouette_rim(p, (-1, -.2), "#9fb2e0", width=8, k=.5)              # a cool sky rim on the shade side
    return p, out


# ---------------------------------------------------------------- the picture
def light(sun, L0):
    sx, sy = sun
    L = dict(core=[(sx, sy, 70, (1, .9, .66), .5)],
             glow=[(sx, sy, 760, (1, .58, .3), .4, 1.5), (sx, sy + 300, 560, (1, .55, .32), .16, 2.0),
                   (BULB[0], BULB[1], 150, (1, .9, .5), .45, 1.6)],
             haze=[(820, 1250, (.98, .78, .6), .1)],
             motes=dict(box=(sx - 320, sy - 160, sx + 300, sy + 520), n=30, seed=17, col="#ffe8c0", k=.4),
             bloom=(.88, .2, (1, .82, .56)), vig=.2, vig_col=(.03, .03, .07), sat=1.02)
    return L


def picture():
    r = pass_render()
    sun = SUN
    img = np.clip(r["img"], 0, 1).astype(np.float32)
    img = cv2.GaussianBlur(img, (0, 0), 1.6)                              # the place a little soft behind a close figure
    img = sky_breakup(img, r["occl"])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # back light: the slope facing us is in its own shade, cooler and darker away from the sun and down toward the lens
    land = np.clip(r["occl"], 0, 1)[..., None]
    shade = np.clip((yy - 950) / 500, 0, 1)[..., None]
    img = img * (1 - land * shade * .35 * np.array((1, .95, .82), np.float32))
    # the sun: a small hot core, not a clipped white field (a big clipped disc is the flat gate's largest region)
    d = np.hypot(xx - sun[0], yy - sun[1])
    img = img * (1 - (1 - land) * (.34 * np.exp(-(d / 430) ** 2))[..., None])
    # sunrise: the low sky warms to peach toward the skyline and round the sun (no clipping: a warm tint, not more light)
    sky = (1 - land)
    warm = np.clip((yy - 250) / 700, 0, 1) ** 1.2 * .55 + .45 * np.exp(-(d / 520) ** 2)
    lum = img.mean(axis=2, keepdims=True)
    peach = lum * np.array((1.32, .98, .7), np.float32)                     # the sky's own value, in sunrise peach
    img = img * (1 - sky * warm[..., None] * .7) + sky * warm[..., None] * .7 * peach
    bg = img
    gp = near_grass(); cp = crest_bank(); bp = boy_layer(sun); ul = bulb_layer(); op, oo = old_layer(sun)
    pic = D.compose([(bp, {}), (cp, {}), (op, {}), (gp, {}), (ul, {})], base=bg)
    occl = cv2.GaussianBlur(np.clip(np.maximum.reduce([bp.a, cp.a, op.a, gp.a, ul.a]), 0, 1), (0, 0), 6)
    L = light(sun, r["L"])
    prm = MC.grade_clamp(MC.grade_params(MC.light_pass(pic, L, occl), 36.0))
    print("grade (black, gamma)", prm)
    fin = MC.finish(pic, L, prm, occl, .92)
    fin = MC.keep_mix(fin, pic, op.a * (1 - gp.a), keep=.55, prm=prm)
    fin = MC.keep_mix(fin, pic, bp.a * (1 - cp.a) * (1 - op.a) * (1 - gp.a), keep=.45, prm=prm)
    fin = MC.keep_mix(fin, pic, ul.a, keep=.6, prm=prm)
    # the title's field: the near grass taken a step down and cooler under the title block
    band = np.clip((yy - 1260) / 140, 0, 1) * np.exp(-((xx - 540) / 900) ** 2)
    fin = fin * (1 - .28 * band[..., None] * np.array((1.0, .96, .85), np.float32))
    fin = A.toe_curve(fin, (.2, 1.5, .02))
    return fin, dict(jupan=oo["j"])


def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("READ THE RULE", 92, "#ffffff")], [("AGAIN", 196, "#ffd21a")]]
    xc = 540; y = 1318
    boxes = []
    for line in lines:
        size = line[0][1]
        widths = [skia.Font(tf, s).measureText(t) for t, s, _ in line]
        x = xc - sum(widths) / 2; y += size * .78
        for (txt, s, col), w in zip(line, widths):
            f = skia.Font(tf, s); blob = skia.TextBlob.MakeFromString(txt, f)
            c.drawTextBlob(blob, x + 8, y + 11, skia.Paint(AntiAlias=True, Color=skia.Color(6, 6, 12, 170),
                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(10, 8, 12), Style=skia.Paint.kStroke_Style,
                           StrokeWidth=s * .15, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .1
    t = surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255.0     # BGRA premultiplied
    ys, xs = np.nonzero(t[..., 3] > .1)
    print("title boxes", boxes, "ink y %d..%d x %d..%d" % (ys.min(), ys.max(), xs.min(), xs.max()))
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]], (ys.min(), ys.max(), xs.min(), xs.max())


# ---------------------------------------------------------------- the checks (the lead gate's own measures, as in the dog_farmer cover)
def flat_gate(rgb8):
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best = 0
    vals, cnt = np.unique(q, return_counts=True)
    for v in vals[np.argsort(-cnt)]:
        m = (q == v).astype(np.uint8)
        if m.sum() < best: break
        n, _, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1: best = max(best, int(st[1:, cv2.CC_STAT_AREA].max()))
    return best / q.size * 100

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
    l05, c2 = darks(o8); g = flat_gate(o8)
    l05p, c2p = darks(p8)
    print("luma p0.5 %.1f (<= 13 %s) | darkest 2%% per channel %s (< 20 %s, spread %d) | flat gate %.2f%% (< 4 %s)" % (
        l05, "PASS" if l05 <= 13 else "FAIL", [round(v, 1) for v in c2], "PASS" if max(c2) < 20 else "FAIL", max(c2) - min(c2), g,
        "PASS" if g < 4 else "FAIL"))
    print("picture alone (no title): luma p0.5 %.1f, darkest 2%% %s, flat gate %.2f%%" % (l05p, [round(v, 1) for v in c2p], flat_gate(p8)))
    print("title field (no title, y %d..%d): mean luma %.0f, rgb %s" % ((ink[0], ink[1]) + field(p8, (int(ink[2]), int(ink[0]), int(ink[3]), int(ink[1])))))
    print("title ink bottom y %d (< 1600 %s)" % (ink[1], "PASS" if ink[1] < 1600 else "FAIL"))
    jb = info["jupan"]["box"]
    print("jupan box", tuple(round(v) for v in jb), "w %.0f px -> %.0f px at 270x480" % (jb[2] - jb[0], (jb[2] - jb[0]) / 4))
    print("ok", os.path.abspath(OUT))
