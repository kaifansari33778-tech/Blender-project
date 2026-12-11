"""dog_farmer Shorts cover, 1080x1920: GIFTS BECOME EXPECTED.

One moment: the evening after the meat stopped. The dog stands stiff over the chipped bowl with the ONE raw bone in it, head low, ears
pinned, lip lifted off both rows of teeth (the cast's snarl only cracks one tooth, so the bared teeth are drawn here over his muzzle from
the cast's own head geometry). He is behind and bigger, at the upper left; the farmer is in front at the right, chest-up, three-quarter
toward him, eyes wide and brows up in the middle (hurt, not angry), his bitten hand pulled to his chest with the bite mark on it.
Place: A's Farmyard (EVENING_LOCK pushed in, dusk_violet): the door lamp hangs between the two heads, so both get a warm rim from behind;
haze and the lamp glow sit in the gap between them. One light pass and ONE fixed grade over the whole picture, the painted colours of the
dog, the bowl and the farmer mixed back in (keep_mix), a mild toe for deep neutral blacks, the near straw floor painted back in under the title.
Title low, no strip: GIFTS BECOME (white) / EXPECTED (yellow), black outline; ink above y 1600; the bottom-left corner left as floor.
python3 build/cover.py  ->  cover.png  +  build/out/cover_small.png (270x480 check, gitignored)"""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import dog_cast as DC
from dog_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, HSPEC, PAL
import shots_A as A           # floor_grain, coat_sheen, toe_curve, zcam (read only)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "out", "cover_small.png")

CAM = A.zcam("EVENING_LOCK", 1.2, 572, 401)      # the lamp stays at about (572, 401): between and above the two heads
TOD = "dusk_violet"
DOG = dict(x=345, y=610, s=222, yaw=-40)         # his skull centre on screen, px per dog unit
FARM = (826, 985, 214)                           # head x, y, r
BOWL = (392, 1178, 350)                          # rim centre, rim width
HAND = (626, 1240, 68)                           # the bitten hand at his chest
LF = (-.35, -.45, .82)                           # the figures' soft front fill (the lamp behind gives the rim), as in the shots


def rd_to(a, b):
    v = np.array([b[0] - a[0], b[1] - a[1]], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]))


# ---------------------------------------------------------------- the place
def yard():
    e, t, f, cx, cy = CAM
    r = DC.Farmyard().render(DC.Farmyard.cam_at(e, t, f, cx, cy), TOD, lamp=1.0)
    img = A.floor_grain(np.clip(r["img"], 0, 1).astype(np.float32), r["ground_depth"], seed=4711)
    img = cv2.GaussianBlur(img, (0, 0), 2.2)              # a close two-shot: the place a little out of focus
    p = Plane(); p.rgb = img.copy(); p.a = np.ones((H, W), np.float32)
    floor(p, r)
    return p, r


def floor(p, r):
    """the yard floor from the step down to the lens painted back in (it goes to one dark tone under the grade, flat gate): a cool moon
    wash, a two-size mottle, worn board seams running to the house, and loose straw that gets longer toward the lens"""
    y0 = 1000
    fl = poly([(-40, y0), (W + 40, y0), (W + 40, H + 40), (-40, H + 40)]); fm = rast(fl).full()
    fm *= np.clip((np.arange(H, dtype=np.float32)[:, None] - y0) / 140, 0, 1)
    near = np.clip((np.arange(H, dtype=np.float32)[:, None] - 1350) / 400, 0, 1) * np.ones((1, W), np.float32)
    p.rgb[:] = p.rgb * (1 - .55 * near[..., None]) + np.array((.2, .17, .24), np.float32) * (.55 * near[..., None])   # a cool lifted floor near the lens
    p.add(fl, (.30, .34, .58), alpha=.3, blur=90)
    DC.mottle(p, fm, (-40, y0, W + 40, H + 40), "#7a6a7e", n=46, r=(70, 200), a=.3, seed=31)
    DC.mottle(p, fm, (-40, y0, W + 40, H + 40), "#2a1e26", n=60, r=(30, 90), a=.3, seed=32)
    vp = (560, 760)
    for k in range(-9, 12):
        xb = 540 + k * 150
        p.stroke([((vp[0] * 3 + xb) / 4, (vp[1] * 3 + H) / 4), (xb, H + 60)], 2.5, 5, "#1a1218", alpha=.45, clip=fm, taper=(.4, 0))
    r_ = np.random.default_rng(33)
    for _ in range(1900):
        x, y = r_.uniform(-40, W + 40), r_.uniform(y0, H + 20); an = r_.uniform(-.6, .6) + (math.pi if r_.uniform() < .5 else 0)
        ln = r_.uniform(24, 70) * (.5 + 1.3 * (y - y0) / (H - y0))
        col = mix("#e8c07a", "#3a2a30", r_.uniform(.05, .6))
        p.stroke([(x, y), (x + math.cos(an) * ln, y + math.sin(an) * ln * .3)], r_.uniform(2.5, 5.5), 1.5, col, alpha=r_.uniform(.5, .9), clip=fm,
                 taper=(.1, .4))


# ---------------------------------------------------------------- the dog and his bared teeth
def resample(pts, n):
    """n points evenly spaced by arc length along a screen polyline"""
    P = np.array(pts, float); seg = np.hypot(*np.diff(P, axis=0).T); cum = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, cum[-1], n)
    return np.stack([np.interp(u, cum, P[:, 0]), np.interp(u, cum, P[:, 1])], 1), cum[-1]


def bared_teeth(p, d, dm, nose_keep):
    """the snarl made legible: the upper lip lifted off a pink gum, a tidy row of upper teeth with two long canines, the lower row coming
    up, a dark slit between, and creases on the muzzle above the lifted lip. The lip, gum and jaw lines come from the cast Dog's own head
    frame (d.lpt / d.S / d.facing); the teeth are laid along them in screen space so they stay in one clean row. The nose is put back over
    the lifted lip afterwards (nose_keep = the dog plane's pixels before the teeth, and a mask)."""
    ja = 34 * d.jaw; hinge = np.array([0, -.45, -.1])
    def jp(X, Y, Z): return DC._rx(np.array([X, Y, Z], float) - hinge, ja) + hinge
    S = lambda q: d.S(d.lpt(*q))
    upx = d.px(d.hc, 1.0)
    head = (dm > .5).astype(np.float32)
    def U(t, y=-.48, k=1.0): return (k * .31 * math.sin(t), y, .72 + .84 * math.cos(t))
    def lift(t): return -.32 - .12 * math.cos(t) ** 4            # the lifted lip: high at the sides, tucked under the nose at the front
    def Lo(t, y=-.6, k=1.0): return jp(k * .28 * math.sin(t), y, .72 + .66 * math.cos(t))
    def vis(t): return d.facing(d.lpt(*U(t)), d.hrot(np.array([math.sin(t), 0, math.cos(t)]))) > -.1
    ts = [t for t in np.linspace(-1.25, 1.25, 51) if vis(t)]
    if len(ts) < 4: return
    lip = [S(U(t, lift(t), 1.05)) for t in ts]                   # the lifted lip edge
    gumb = [S(U(t, -.47)) for t in ts]                           # the gum line (where the teeth come out)
    lower = [S(Lo(t)) for t in ts]
    mouth = spline(lip + lower[::-1], t=.6)
    mm = rast(mouth).full() * head
    p.flat(mouth, "#240a10", clip=head)                                         # the dark inside
    gum = spline(lip + gumb[::-1], t=.6)
    form(p, gum, "#cc5866", light=LF, shade="#7a2232", core=.1, grad=.6, ink=0, R=upx * .04, clip=head)
    def row(line, n, ln, canines, down, col, shade):
        pts, total = resample(line, n + 1)
        mid = np.array(line, float).mean(axis=0)
        for i in range(n):
            a_, b_ = pts[i], pts[i + 1]; c = (a_ + b_) / 2; tng = (b_ - a_) / (np.linalg.norm(b_ - a_) + 1e-6)
            nrm = np.array([-tng[1], tng[0]])
            if (nrm[1] < 0) == down: nrm = -nrm                  # point the tooth away from its gum, toward the other jaw
            fr = (i + .5) / n
            can = any(abs(fr - cf) < .5 / n + 1e-6 for cf in canines)
            L_ = ln * (2.3 if can else 1.0)
            w_ = .5 if can else .47
            A_ = c - tng * total / n * w_; B_ = c + tng * total / n * w_
            tip = c + nrm * L_
            if can: shp = spline([tuple(A_), tuple(B_), tuple(B_ + nrm * L_ * .55 - tng * total / n * .08), tuple(tip), tuple(A_ + nrm * L_ * .45 + tng * total / n * .12)], t=.35)
            else: shp = spline([tuple(A_ - nrm * 4), tuple(B_ - nrm * 4), tuple(B_ + nrm * L_ * .8), tuple(c + nrm * L_ * 1.02), tuple(A_ + nrm * L_ * .8)], t=.45)
            yield shp
    for shp in row(gumb, 8, upx * .12, (1.5 / 8, 6.5 / 8), True, "#fbf6ec", "#c8bca8"):
        form(p, shp, "#fbf6ec", light=LF, shade="#c4b8a4", core=.15, grad=.5, ink=0, R=upx * .01, clip=head)
        p.ink(shp, max(2.5, upx * .018), INK_W, alpha=.9, clip=head)
    for shp in row(lower, 6, upx * .08, (.5 / 6, 5.5 / 6), False, "#efe7d8", "#bfb29c"):
        form(p, shp, "#efe7d8", light=LF, shade="#b8aa94", core=.15, grad=.5, ink=0, R=upx * .01, clip=mm)
        p.ink(shp, max(2.5, upx * .016), INK_W, alpha=.85, clip=mm)
    p.ink(mouth, max(3, upx * .035), INK_W, clip=head)
    p.stroke(lip, max(3, upx * .05), max(2, upx * .03), INK_W, clip=head, taper=(.15, .15))
    # the nose back over the lifted lip
    nm = nose_keep[1]
    p.rgb[:] = p.rgb * (1 - nm[..., None]) + nose_keep[0] * nm[..., None]
    # creases on the muzzle side, parallel to the lifted lip, lit blue-grey on the upper edge so they read on black fur
    near = 1 if d.facing(d.lpt(.3, -.3, 1.0), d.hrot(np.array([.8, 0, .5]))) > d.facing(d.lpt(-.3, -.3, 1.0), d.hrot(np.array([-.8, 0, .5]))) else -1
    for k in range(3):
        tt = [near * t for t in np.linspace(.25 + k * .1, .85 + k * .08, 8)]
        cr = [S(U(t, lift(t) + .09 + k * .075, 1.04)) for t in tt]
        p.stroke(cr, max(3, upx * .032), 1.5, "#08070c", alpha=.9, clip=head, taper=(.3, .4))
        p.stroke([(x, y - upx * .028) for x, y in cr], max(2, upx * .02), 1, "#8a94b8", alpha=.75, clip=head, taper=(.3, .5))


def coat_light(p, lamp):
    """a big black coat goes to one flat tone under the grade (flat gate): give it broad form light instead of more strokes - the lamp's
    warm sheen falling off across the neck and shoulder, a cool sky sheen on the top surfaces, darker toward the belly and the ground"""
    lum = p.rgb.mean(axis=2) / np.maximum(p.a, 1e-3)
    m = ((p.a > .9) & (lum < .22)).astype(np.float32)
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 3)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    warm = np.exp(-(np.hypot(xx - lamp[0], yy - lamp[1]) / 520) ** 2)
    top = np.clip(1 - (yy - 420) / 900, 0, 1) ** 1.5
    add = warm[..., None] * np.array((.09, .06, .045), np.float32) + top[..., None] * np.array((.012, .014, .028), np.float32)
    p.rgb[:] = p.rgb + add * m[..., None]
    p.rgb[:] = p.rgb * (1 - .35 * np.clip((yy - 900) / 600, 0, 1) * m)[..., None]


def dog_layer(lamp):
    p = Plane()
    rd = rd_to((DOG["x"], DOG["y"]), lamp)
    a = DC.dog(p, DOG["x"], DOG["y"], DOG["s"], yaw=DOG["yaw"], pitch=6, L=LF, rd=rd, body="fed15", collar="strip", pose="stand",
               head_pitch=14, head_yaw=-6, mouth="snarl", jaw=.2, ears="back", eyes="open", pips="hard", look=(.65, .15), lid=.1, tail="down")
    coat_light(p, lamp)
    A.coat_sheen(p, seed=21, dens=.3)
    nx, ny = a["nose"]; nr = DOG["s"] * .3
    nmask = cv2.GaussianBlur(rast(ellipse(nx, ny - nr * .1, nr, nr * .8)).full(), (0, 0), 2)
    bared_teeth(p, a["dog"], a["mask"], (p.rgb.copy(), nmask))
    D.silhouette_rim(p, rd, "#ffd49a", width=14, k=1.0)
    D.silhouette_rim(p, (-1, -.3), "#9fb2e0", width=9, k=.6)          # a cool sky rim on his back, off the dark yard
    return p, a


# ---------------------------------------------------------------- the bowl with the one bone
def bowl_layer(lamp):
    p = Plane(); x, y, w = BOWL
    DC.contact(p, x, y + w * .3, w * .64, w * .08, alpha=.8, blur=12)
    out = DC.bowl(p, x, y, w, el=.38, state="bone", L=LF, rd=rd_to((x, y), lamp), food_k=1.0)
    return p, out


# ---------------------------------------------------------------- the farmer
def bite_mark(p, x, y, r):
    """the bite on the ball hand: a swollen pink patch and ONE deep U of tooth punctures (a jaw's print: short dark-red slits pointing
    into the U, a dark core in each), tilted. Dog A lesson: two facing arcs read as a dashed ring, big end dots or a drop under an arc
    read as a little face; an even shallow row reads as a baseball seam."""
    m = rast(ellipse(x, y, r * .98, r * .98)).full()
    cx, cy = x + r * .1, y + r * .02
    p.multiply(ellipse(cx, cy + r * .12, r * .58, r * .46), (1.0, .62, .66), alpha=.75, blur=r * .12, clip=m)
    for i in range(6):
        t = -1.25 + 2.5 * i / 5
        px, py = cx + r * .42 * math.sin(t), cy + r * .46 * (1 - math.cos(t)) - r * .1
        ang = math.degrees(math.atan2(-math.sin(t), math.cos(t)))             # each slit points to the centre of the U
        big = i in (0, 5)
        e = ellipse(px, py, r * (.05 if not big else .065), r * (.1 if not big else .13), rot=ang)
        p.flat(e, "#9a2430", clip=m)
        p.flat(ellipse(px, py, r * .025, r * .05, rot=ang), "#3a0810", clip=m)


def farmer_layer(lamp):
    p = Plane(); hx, hy, r = FARM
    rd = rd_to((hx, hy), lamp)
    hx_, hy_, hr = HAND
    spec = HSPEC(eyes="wide", mouth="open", mouth_w=.75, lid=0.0, look=(-.85, -.3), marks=("sweat",))
    out = DC.farmer(p, hx, hy, r, -26, 4, spec, LF, rd, scarf="torn", bottom=(1990 - hy) / r + .3, hunch=.12, brows="worried",
                    sleeves="down", shrug=.35,
                    arms=[dict(sh="far", hand=(hx + r * 1.3, H + 200), hr=hr, bend=.1, front=False),
                          dict(sh="near", hand=(hx_, hy_), hr=hr, bend=-.4, front=True)])
    bite_mark(p, hx_, hy_, hr)
    D.silhouette_rim(p, rd, "#ffd49a", width=14, k=1.0)
    D.silhouette_rim(p, (1, -.2), "#9fb2e0", width=9, k=.55)
    return p, out


# ---------------------------------------------------------------- the picture
def light(lamp):
    lx, ly = lamp
    return dict(core=[(lx, ly + 10, 120, (1, .86, .58), .8)],
                glow=[(lx, ly, 760, (1, .66, .38), .5, 1.5), (lx, ly + 260, 520, (1, .62, .4), .18, 2.0)],
                haze=[(380, 1100, (.62, .5, .7), .08)],
                motes=dict(box=(lx - 280, ly - 200, lx + 280, ly + 360), n=34, seed=17, col="#ffe8c0", k=.45),
                bloom=(.8, .3, (1, .82, .56)), vig=.16, vig_col=(.03, .02, .06), sat=1.02)


def picture():
    bg, r = yard()
    lamp = tuple(map(float, r["lamp_xy"]))
    dp, da = dog_layer(lamp)
    bp, bo = bowl_layer(lamp)
    fp, fo = farmer_layer(lamp)
    # dusk going to night: the yard falls off away from the lamp, and darker toward the lens (the near floor under the title)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dl = np.hypot((xx - lamp[0]) / 900, (yy - lamp[1]) / 1000)
    fall = np.clip(.42 + .58 * np.exp(-dl ** 2 * 1.6), 0, 1)
    near = 1 - .15 * np.clip((yy - 1380) / 540, 0, 1) ** 1.2
    bg.rgb *= (fall * near)[..., None] * np.array((.86, .82, 1.0), np.float32)
    img = D.compose([(dp, {}), (bp, {}), (fp, {})], base=bg.rgb)
    img = img * (1 - .12 * np.clip((yy - 1500) / 420, 0, 1) ** 1.3)[..., None]     # the figures sink into the near dark too
    occl = cv2.GaussianBlur(np.clip(np.maximum(np.maximum(dp.a, bp.a), fp.a), 0, 1), (0, 0), 6)
    L = light(lamp)
    prm = DC.grade_clamp(DC.grade_params(DC.light_pass(img, L, occl), 34.0))
    print("grade (black, gamma)", prm, "lamp", lamp)
    fin = DC.finish(img, L, prm, occl, .92)
    seen_dog = dp.a * (1 - bp.a) * (1 - fp.a)
    fin = DC.keep_mix(fin, img, seen_dog, keep=.82, prm=prm)
    fin = DC.keep_mix(fin, img, bp.a * (1 - fp.a), keep=.6, prm=prm)
    fin = DC.keep_mix(fin, img, fp.a, keep=.6, prm=prm)
    fin = A.toe_curve(fin, (.2, 1.5, .02))
    return fin, dict(dog=da, farmer=fo, bowl=bo, lamp=lamp)


def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("GIFTS BECOME", 100, "#ffffff")], [("EXPECTED", 158, "#ffd21a")]]
    xc = 540; y = 1336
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
                           StrokeWidth=s * .13, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .14
    t = surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255.0     # BGRA premultiplied
    ys, xs = np.nonzero(t[..., 3] > .1)
    print("title boxes", boxes, "ink y %d..%d x %d..%d" % (ys.min(), ys.max(), xs.min(), xs.max()))
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]], (ys.min(), ys.max(), xs.min(), xs.max())


# ---------------------------------------------------------------- the checks (the lead gate's own measures)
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


if __name__ == "__main__":
    pic, info = picture()
    for nm in ("dog", "farmer"):
        print(nm, "head", tuple(round(float(v)) for v in info[nm]["head"]))
    img, ink = title(np.clip(pic, 0, 1))
    o8 = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    cv2.imwrite(OUT, o8[..., ::-1])
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(o8[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    l05, c2 = darks(o8); g = flat_gate(o8)
    p8 = (np.clip(pic, 0, 1) * 255 + .5).astype(np.uint8)
    l05p, c2p = darks(p8)
    print("luma p0.5 %.1f (<= 13 %s) | darkest 2%% per channel %s (< 20 %s) | flat gate %.2f%% (< 4 %s)" % (
        l05, "PASS" if l05 <= 13 else "FAIL", [round(v, 1) for v in c2], "PASS" if max(c2) < 20 else "FAIL", g, "PASS" if g < 4 else "FAIL"))
    print("picture alone (no title): luma p0.5 %.1f, darkest 2%% %s" % (l05p, [round(v, 1) for v in c2p]))
    print("title ink bottom y %d (< 1600 %s)" % (ink[1], "PASS" if ink[1] < 1600 else "FAIL"))
    print("ok", os.path.abspath(OUT))
