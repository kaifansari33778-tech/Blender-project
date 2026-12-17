"""cast_story.py - mouse_frog: the cast and the places, all DRAWN 2D in one finish (the reference look): flat colour, one hard cel
shadow away from the light, a white gloss, a crisp warm ink line on EVERY shape - backgrounds included (no blurred 3D places).
Animals: frog2d.draw_frog (the approved frog), cast_animals.draw_mouse / draw_eagle. People: G.person white ball heads with
MITTEN hands (palm + thumb, inked), never plain balls. The string that ties them is red so it reads at phone size."""
import random
from shotkit import *
import frog2d as F
import cast_animals as A
from frog2d import fill, stroke, ell_path, cel, INKP

STRING, STRING_SH = "#e0413a", "#8a1c22"
SKIN, SKIN_SH = "#fbf6ee", "#c9b8b0"


# ---------------------------------------------------------------------------------------------------- skia -> the kit
def _surf(): return skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))

def light_from(sun=(820, 330), col="#fff0c4", at=(540, 1100)):
    """point every character's shading at this shot's sun: the shade side away from it, a rim on the edge that faces it"""
    dx, dy = sun[0] - at[0], sun[1] - at[1]; n = math.hypot(dx, dy) or 1; dx, dy = dx / n, dy / n
    sx = 1.0 if dx >= 0 else -1.0
    F.LIGHT[:] = (sx * .55, -.83)
    F.RIM["dir"] = np.array([sx * max(.55, abs(dx)), min(-.35, dy)]); F.RIM["dir"] /= np.linalg.norm(F.RIM["dir"])
    F.RIM["col"] = col; F.RIM["on"] = True

def plane_of(draw, ink_k=1.3, light=None):
    """a layer drawn with skia, as a kit Plane (premultiplied). light: (sun, rim colour) -> back-lit characters"""
    s = _surf(); c = s.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0))
    if light: light_from(*light)
    try: draw(c)
    finally: F.RIM["on"] = False; F.LIGHT[:] = (-.55, -.83)
    a = s.toarray().astype(np.float32) / 255.0
    p = Plane(); p.ink_k = ink_k; p.rgb = np.ascontiguousarray(a[..., :3]); p.a = np.ascontiguousarray(a[..., 3]); return p

def bg_of(draw):
    s = _surf(); c = s.getCanvas(); c.clear(skia.Color(0, 0, 0)); F.RIM["on"] = False; draw(c)
    return np.ascontiguousarray(s.toarray()[..., :3].astype(np.float32) / 255.0)

def shadow(c, x, y, w, h=None, a=110):
    """a soft contact shadow on the ground"""
    h = h or w * .16
    c.drawPath(ell_path(x, y, w, h, 0), skia.Paint(AntiAlias=True, Color=skia.Color(30, 40, 20, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * .45)))

def godrays(c, sun, n=9, length=1500, col="#fff6d8", a=34, seed=0):
    """soft sun rays fanning down from the sun"""
    r = random.Random(seed)
    for k in range(n):
        ang = math.radians(r.uniform(40, 140)); half = math.radians(r.uniform(2, 5))
        p = polyp([sun, (sun[0] + math.cos(ang - half) * length, sun[1] + math.sin(ang - half) * length), (sun[0] + math.cos(ang + half) * length, sun[1] + math.sin(ang + half) * length)])
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=col4(col, int(a * r.uniform(.5, 1.2))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))

def haze(c, y0, y1, col="#fff4e0", a=90):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [col4(col, 0), col4(col, a), col4(col, 0)], [0, .55, 1]))
    c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), p)


# ---------------------------------------------------------------------------------------------------- drawing bits (all inked)
def col4(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def vgrad(c, y0, y1, stops, x0=0, x1=W):
    pos = [t for t, _ in stops]; cols = [col4(h) for _, h in stops]
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], cols, pos))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), p)

def rgrad(c, x, y, r, inner, outer_a=0, a=255):
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [col4(inner, a), col4(inner, outer_a)]))
    c.drawCircle(x, y, r, p)

def union(paths):
    out = paths[0]
    for q in paths[1:]: out = skia.Op(out, q, skia.PathOp.kUnion_PathOp) or out
    return out

def circ(x, y, r): return skia.Path().addCircle(x, y, r)

def polyp(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p

def smooth(pts, close=False):
    """a Catmull-Rom curve through pts as a skia path"""
    p = skia.Path(); n = len(pts); p.moveTo(*pts[0])
    P_ = (pts[-1:] + pts + pts[:2]) if close else ([pts[0]] + pts + [pts[-1]])
    rng = range(1, n + 1) if close else range(1, n)
    for i in rng:
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        p.cubicTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if close: p.close()
    return p

def shape(c, path, col, sh, lw=6, gloss=0.0, deco=None, k=.32):
    cel(c, path, col, sh, lw, gloss=gloss, deco=deco, k=k)

def cloud(c, x, y, w, h, col="#ffffff", sh="#c8d4ec", lw=6, seed=0):
    r = random.Random(seed); ps = []
    n = 5
    for i in range(n):
        t = i / (n - 1); cx = x - w / 2 + w * t; rr = h * (.45 + .5 * math.sin(math.pi * t)) * r.uniform(.85, 1.1)
        ps.append(circ(cx, y - rr * .55, rr))
    ps.append(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2 - h * .3, y - h * .5, x + w / 2 + h * .3, y + h * .18), h * .3, h * .3)))
    shape(c, union(ps), col, sh, lw, k=.22)

def tuft(c, x, y, h, col="#6aa84a", sh="#3a6a30", lw=4, seed=0):
    r = random.Random(seed); ps = []
    for j in range(5):
        a = math.radians(-90 + (j - 2) * 22 + r.uniform(-8, 8)); L = h * r.uniform(.6, 1.0); w = h * .13
        tip = (x + math.cos(a) * L, y + math.sin(a) * L); bx0, bx1 = x - w + j * w * .4 - w, x + w + j * w * .4 - w
        ps.append(polyp([(bx0, y), ((bx0 + tip[0]) / 2 - w * .2, (y + tip[1]) / 2), tip, ((bx1 + tip[0]) / 2 + w * .2, (y + tip[1]) / 2), (bx1, y)]))
    shape(c, union(ps), col, sh, lw, k=.25)

def flower(c, x, y, r, petal="#ffffff", mid="#ffc83a", lw=3):
    ps = [circ(x + math.cos(a) * r * .75, y + math.sin(a) * r * .75, r * .5) for a in np.linspace(0, 2 * math.pi, 6)[:-1]]
    shape(c, union(ps), petal, "#d8d0e0", lw, k=.2); shape(c, circ(x, y, r * .38), mid, "#c87a1a", lw * .8)

def reed(c, x, y, h, lean=0.0, col="#5a9a44", sh="#2e5a2a", lw=4, cattail=True):
    top = (x + lean * h, y - h)
    leaf = skia.Path(); w = h * .035
    leaf.moveTo(x - w, y); leaf.quadTo(x + lean * h * .4 - w, y - h * .6, *top); leaf.quadTo(x + lean * h * .4 + w, y - h * .55, x + w, y); leaf.close()
    shape(c, leaf, col, sh, lw, k=.3)
    if cattail:
        ct = ell_path(x + lean * h * .72, y - h * .74, h * .04, h * .11, math.degrees(math.atan(lean)) * .7)
        shape(c, ct, "#8a5a32", "#4a2a16", lw, gloss=.4)

def lily(c, x, y, rx, ry, col="#5aaa52", sh="#2e6a34", lw=5, flower_=False):
    pad = ell_path(x, y, rx, ry, 0); notch = polyp([(x, y), (x + rx * 1.2, y - ry * .25), (x + rx * 1.2, y + ry * .1)])
    pad = skia.Op(pad, notch, skia.PathOp.kDifference_PathOp)
    def veins(cc):
        for a in np.linspace(.6, 5.6, 7): cc.drawLine(x, y, x + math.cos(a) * rx * .85, y + math.sin(a) * ry * .85, stroke(sh, max(1.5, lw * .35)))
    shape(c, pad, col, sh, lw, deco=veins, k=.2)
    if flower_:
        for k_, a in enumerate(np.linspace(-150, -30, 5)):
            t = math.radians(a); pp = ell_path(x - rx * .2 + math.cos(t) * rx * .18, y - ry * .3 + math.sin(t) * rx * .18, rx * .1, rx * .2, a + 90)
            shape(c, pp, "#ffc2d4", "#d8708e", lw * .7, k=.2)

def ripple(c, x, y, rx, ry, a=200, w=4):
    r = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)
    c.drawArc(r, 200, 70, False, stroke(col4("#ffffff", a), w)); c.drawArc(r, -20, 40, False, stroke(col4("#ffffff", a), w))

def rock(c, x, y, w, h, col="#8a8478", sh="#4a463e", lw=6, seed=0, cracks=True):
    r = random.Random(seed); n = 9; pts = []
    for i in range(n):
        a = math.pi + math.pi * i / (n - 1); rr = r.uniform(.82, 1.0)
        pts.append((x + math.cos(a) * w / 2 * rr, y + math.sin(a) * h * rr))
    pts += [(x + w / 2, y + h * .08), (x - w / 2, y + h * .08)]
    path = smooth(pts[:-1], close=True)
    def cr(cc):
        if not cracks: return
        for j in range(2):
            sx = x + r.uniform(-.25, .25) * w; sy = y - h * r.uniform(.3, .7)
            cc.drawPath(polyp([(sx, sy), (sx + w * .06, sy + h * .15), (sx + w * .02, sy + h * .3)], close=False), stroke(INKP, lw * .55))
    shape(c, path, col, sh, lw, gloss=.3, deco=cr, k=.28)

def tree_row(c, y, x0, x1, r, col, sh, lw, seed=0):
    rr = random.Random(seed); ps = []; x = x0
    while x < x1:
        k = rr.uniform(.75, 1.15); ps.append(circ(x, y - r * k * .7, r * k)); x += r * rr.uniform(.9, 1.3)
    ps.append(skia.Path().addRect(skia.Rect.MakeLTRB(x0 - r, y - r * .6, x1 + r, y + r * .5)))
    shape(c, union(ps), col, sh, lw, k=.18)

def bubbles(c, pts, lw=3):
    for x, y, r in pts:
        c.drawCircle(x, y, r, fill(col4("#dff4ff", 90))); c.drawCircle(x, y, r, stroke(col4("#eefaff", 230), lw)); c.drawCircle(x - r * .35, y - r * .35, r * .25, fill(col4("#ffffff", 230)))


# ---------------------------------------------------------------------------------------------------- the string
def string(c, pts, w=7, slack=True):
    pa = smooth(pts)
    c.drawPath(pa, stroke(INKP, w + 6)); c.drawPath(pa, stroke(col4(STRING), w))
    tw_ = stroke(col4(STRING_SH, 200), w * .9, skia.Paint.kButt_Cap); tw_.setPathEffect(skia.DashPathEffect.Make([max(2, w * .35), max(3, w * .55)], 0))
    c.drawPath(pa, tw_)                                                          # the twist of the thread
    hl = stroke(col4("#ffb8a8", 200), max(1.5, w * .25)); c.drawPath(pa, hl)
    return pa

def bow(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    for sg in (-1, 1):
        lp = skia.Path(); lp.moveTo(0, 0); lp.cubicTo(sg * s * 1.1, -s * .9, sg * s * 1.3, s * .5, 0, 0); lp.close()
        c.drawPath(lp, fill(col4(STRING))); c.drawPath(lp, stroke(INKP, max(3, s * .12)))
        hole = ell_path(sg * s * .6, -s * .1, s * .16, s * .1, -20 * sg); c.drawPath(hole, fill(col4(STRING_SH)))
        tl = skia.Path(); tl.moveTo(0, 0); tl.quadTo(sg * s * .3, s * .6, sg * s * .55, s * 1.0)
        c.drawPath(tl, stroke(INKP, s * .22 + 5)); c.drawPath(tl, stroke(col4(STRING), s * .22))
    c.drawCircle(0, 0, s * .2, fill(col4(STRING))); c.drawCircle(0, 0, s * .2, stroke(INKP, max(3, s * .1)))
    c.restore()

def _frog_face(face):
    """old frog2d faces (names or dicts) -> the redesigned frog's faces"""
    import cast_chars as CC
    alias = dict(jeer="shout", cheer="happy", smug="calm_smile", pity="hopeless")
    if isinstance(face, str): return CC.FFACES.get(alias.get(face, face), CC.FFACES["calm"])
    f = dict(CC.FFACES["calm"]); o = dict(face)
    if o.get("lid") is not None: f["lid"] = o["lid"]
    f["tilt"] = o.get("tilt", 0) / 40.0 if abs(o.get("tilt", 0)) > 1.5 else o.get("tilt", 0)
    f["low"] = o.get("low", 0); f["look"] = tuple(o.get("look", (0, 0)))
    mo = o.get("mouth", "line"); op = o.get("open", 0)
    if mo == "open": mo = "open_smile" if o.get("corners", 0) > .3 else "scream"
    if mo == "smile" and op > .3: mo = "open_smile"
    f["mouth"] = mo; f["open"] = op; f["sweat"] = o.get("sweat", False)
    return f

SIT_FAM = ("sit", "crouch", "sit_up")
def frog(c, x, y, s, pose="sit", yaw=0.0, pitch=0.0, face="calm", roll=0.0, sac=0.0, front=None):
    """the redesigned one-silhouette frog (cast_chars). front="sit"|"proud"|"lean": the front view (close-ups).
    Side: yaw sign gives facing; sit-family poses stand on (x, y); jump-family frogs keep the old centre and turn about it by roll.
    pose may be (a, b, t): the in-between of two key drawings of one family."""
    import cast_chars as CC
    f = _frog_face(face)
    if front is not None: return CC.draw_frog_front(c, x, y, s, front, face=f, roll=roll, sac=sac)
    fl = -1 if yaw < 0 else 1
    fam = pose if isinstance(pose, str) else pose[0]
    if fam in SIT_FAM:
        return CC.draw_frog(c, x, y, s * 1.05, pose, face=f, flip=fl, roll=roll, sac=sac)
    s2 = s * .8; r = math.radians(roll); cr, sr = math.cos(r), math.sin(r)
    rot = lambda u, v: (u * cr - v * sr, u * sr + v * cr)
    ox, oy = rot(0, -.75 * s); cx, cy = x + ox, y + oy             # where the old jump frog's middle was
    qx, qy = rot(-fl * .55 * s2, -.1 * s2)
    return CC.draw_frog(c, cx - qx, cy - qy + .5 * s2, s2, pose, face=f, flip=fl, roll=roll, sac=sac)


# ---------------------------------------------------------------------------------------------------- people: ball heads + MITTEN hands
LOOKS = dict(
    ravi=dict(top="hoodie", col="#3f6fa8", sh="#1c3458", cuff="#3f6fa8", cuff_sh="#1c3458", hair="tousled", hair_col="#2a1c14", hair_sh="#0c0604",
              hood=True, w=1.02, legs="#2e3440"),
    mira=dict(top="jacket", col="#e0a83a", sh="#8a5a14", cuff="#e0a83a", cuff_sh="#8a5a14", hair="ponytail", hair_col="#5a2e1a", hair_sh="#24100a", w=.95,
              legs="#3a3a4a"),
)

def mitt(p, hand, d, hr, L, rd, ink, thumb_up=True):
    """a mitten hand: palm a little longer than wide along the arm, a thumb nub on the upper side, inked, one cel shade"""
    dx, dy = d; n = math.hypot(dx, dy) or 1; dx, dy = dx / n, dy / n
    nx, ny = -dy, dx
    if (ny > 0) == thumb_up: nx, ny = -nx, -ny
    ang = math.degrees(math.atan2(dy, dx))
    tx, ty = hand[0] + nx * hr * .82 - dx * hr * .05, hand[1] + ny * hr * .82 - dy * hr * .05
    tang = ang + (50 if (nx * dy - ny * dx) > 0 else -50)
    form(p, ellipse(tx + dx * hr * .25, ty + dy * hr * .25, hr * .56, hr * .34, tang), SKIN, light=L, shade=SKIN_SH, core=.25, ink=ink * .75, rim=RIM, rim_dir=rd, rim_px=3, R=hr * .4)
    form(p, ellipse(hand[0] + dx * hr * .3 - nx * hr * .05, hand[1] + dy * hr * .3 - ny * hr * .05, hr * 1.2, hr * .84, ang), SKIN, light=L, shade=SKIN_SH, core=.22, grad=.6,
         rim=RIM, rim_dir=rd, rim_px=4, ink=ink * .8, R=hr)
    cx, cy = hand[0] + dx * hr * .95, hand[1] + dy * hr * .95                         # the finger-edge crease
    p.stroke([(cx + nx * hr * .55 - dx * hr * .2, cy + ny * hr * .55 - dy * hr * .2), (cx - nx * hr * .05, cy - ny * hr * .05)], ink * .5, ink * .3, INK_W, taper=(0, .5))

_orig_sleeve = G.sleeve
def _sleeve(p, sh_pt, hand, look, L, rd, hr, ink=13, w=None, bend=.18, rim=RIM, hold_under=None, hold_over=None, show_hand=True, torso=None, behind=False):
    el = _orig_sleeve(p, sh_pt, hand, look, L, rd, hr, ink=ink, w=w, bend=bend, rim=rim, hold_under=hold_under, hold_over=None, show_hand=False, torso=torso, behind=behind)
    if show_hand: mitt(p, hand, (hand[0] - sh_pt[0], hand[1] - sh_pt[1]), hr, L, rd, ink)
    if hold_over: hold_over(p, tuple(hand))
    return el
G.sleeve = _sleeve

def figure(who, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), bottom=12.0, stride=None):
    look = LOOKS[who]; p = P(1.3)
    G.person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r), bottom=bottom, arms=[a for a in arms if a.get("front") is False], stride=stride, head=False)
    q = P(1.3); G.head_full(q, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r)); G.over(p, q)
    bm = G.body_mask(look, hx, hy, r, yaw)
    for a in arms:
        if a.get("front") is False: continue
        sx = hx + a.get("side", 1) * r * 1.02
        G.sleeve(p, (sx, hy + r * 1.5), a["hand"], look, L, rd, a.get("hr", r * .30), ink=ink_for(r), bend=a.get("bend", .2), torso=bm, hold_over=a.get("hold_over"))
    return silrim(p, rd, .28, 6)


# ---------------------------------------------------------------------------------------------------- places
SKY_DAY = [(0, "#5aa8e8"), (.6, "#a8d8f4"), (1, "#e8f4f0")]

def pond_bank(c, sun=(820, 330), water_y=880, bank_y=1150):
    """morning pond from the near bank: sky + inked clouds, a far tree line, the pond with lily pads and ripples, the grass bank"""
    vgrad(c, 0, water_y, [(0, "#6ab4ec"), (.7, "#bfe4f2"), (1, "#f4f0d8")])
    rgrad(c, *sun, 260, "#fff6c8", 0, 255); c.drawCircle(*sun, 70, fill(col4("#fffbe6"))); c.drawCircle(*sun, 70, stroke(col4("#e8c070"), 5))
    cloud(c, 230, 300, 300, 80, seed=1); cloud(c, 900, 190, 240, 64, seed=2); cloud(c, 560, 470, 200, 50, seed=3)
    for j, (x, w, h) in enumerate(((140, 260, 160), (420, 300, 200), (760, 340, 180), (1020, 260, 150))):
        shape(c, ell_path(x, water_y - h * .3, w * .6, h * .55, 0), "#9ac08a", "#6a9070", 5, k=.2)
    tree_row(c, water_y + 6, -40, 1120, 74, "#4e8a4a", "#2e5a36", 6, seed=4)
    haze(c, water_y - 160, water_y + 20, a=110); godrays(c, sun, seed=1)
    vgrad(c, water_y, bank_y + 60, [(0, "#7ec8d8"), (.5, "#4aa0be"), (1, "#2e7a9e")])
    c.drawLine(0, water_y, W, water_y, stroke(INKP, 6))
    for k in range(7):
        y = water_y + 40 + k * 34; x = (k * 290) % 1000 + 60
        c.drawLine(x, y, x + 120 + k * 10, y, stroke(col4("#e6fbff", 170), 4))
    lily(c, 150, water_y + 120, 110, 30, flower_=True); lily(c, 900, water_y + 90, 90, 22); lily(c, 520, water_y + 200, 120, 30)
    for x, y in ((330, water_y + 60), (700, water_y + 170)): ripple(c, x, y, 80, 18)
    for k, x in enumerate((30, 70, 110, 980, 1030, 1060)): reed(c, x, bank_y + 20, 360 + 60 * (k % 3), lean=(-.12 if x > 500 else .1) + .04 * (k % 2), cattail=k % 2 == 0)
    edge = [(-20, bank_y + 20)] + [(x, bank_y + 14 * math.sin(x * .012) - 10) for x in range(0, 1101, 60)] + [(1100, 1960), (-20, 1960)]
    def grassdeco(cc):
        vgrad(cc, bank_y - 30, 1920, [(0, "#8ccc5a"), (.35, "#6aae48"), (1, "#3e7a36")])
        rr = random.Random(9)
        for _ in range(70):
            x, y = rr.uniform(0, W), rr.uniform(bank_y + 40, 1900); cc.drawLine(x, y, x + rr.uniform(-6, 6), y - rr.uniform(12, 26), stroke(col4("#4a8a3a", 200), 3))
    shape(c, polyp(edge), "#7abe50", "#4e8a3c", 8, deco=grassdeco, k=.1)
    for k, (x, y, h) in enumerate(((60, 1240, 70), (980, 1210, 80), (180, 1600, 90), (900, 1660, 100), (520, 1800, 80))): tuft(c, x, y, h, seed=k)
    for k, (x, y, h) in enumerate(((40, 1960, 330), (150, 1960, 240), (1040, 1960, 360), (930, 1960, 220))): tuft(c, x, y, h, "#5a9a3e", "#2e5a28", 7, seed=20 + k)
    for x, y, r in ((250, 1830, 26), (830, 1860, 30), (720, 1700, 20)): flower(c, x, y, r, lw=4)
    for x, y in ((90, 1300), (1000, 1330), (260, 1700), (820, 1580)): flower(c, x, y, 16)
    for k, (x, y) in enumerate(((150, 1190), (950, 1255), (700, 1750))): rock(c, x, y, 70, 34, "#b8b0a0", "#7a7266", 5, seed=k, cracks=False)

def underwater(c, surf_y=600, floor_y=1650):
    """split frame: a slice of sky and far bank above the waterline, then deep teal water, light rays, weeds, inked rocks"""
    vgrad(c, 0, surf_y, [(0, "#7ec0ee"), (1, "#d8f0f4")])
    cloud(c, 260, 250, 260, 70, seed=5); cloud(c, 860, 330, 200, 56, seed=6)
    tree_row(c, surf_y - 60, -40, 1120, 60, "#5a9a50", "#2e5a36", 6, seed=7)
    shape(c, polyp([(-20, surf_y - 70), (1100, surf_y - 90), (1100, surf_y), (-20, surf_y)]), "#8ac25a", "#5a8a40", 6, k=.15)
    vgrad(c, surf_y, H, [(0, "#3fa6c4"), (.35, "#1f6f92"), (1, "#0c2e4a")])
    for k, (x, w) in enumerate(((180, 90), (420, 140), (700, 100), (930, 80))):
        ray = polyp([(x - w * .5, surf_y), (x + w * .5, surf_y), (x + w * 1.4 - 200, floor_y), (x - w * .2 - 200, floor_y)])
        c.drawPath(ray, fill(col4("#bff0ff", 34)))
    wave = [(x, surf_y + 10 * math.sin(x * .02)) for x in range(-20, 1121, 40)]
    c.drawPath(smooth(wave), stroke(col4("#e8fbff"), 14)); c.drawPath(smooth(wave), stroke(INKP, 5))
    for k in range(5):
        y = surf_y + 40 + k * 18; x = (k * 233) % 900 + 40; c.drawLine(x, y, x + 90, y, stroke(col4("#bfefff", 120), 3))
    for k, x in enumerate((60, 140, 900, 990, 1050, 330)):
        h = 380 + (k * 97) % 260; pts = [(x + 26 * math.sin(t * 3 + k), floor_y + 30 - t * h) for t in np.linspace(0, 1, 7)]
        rib = smooth(pts); c.drawPath(rib, stroke(INKP, 28)); c.drawPath(rib, stroke(col4("#3e8a5a"), 20)); c.drawPath(rib, stroke(col4("#6ab878", 160), 6))
    shape(c, polyp([(-20, floor_y), (1100, floor_y - 40), (1100, H + 10), (-20, H + 10)]), "#4a5a5a", "#26323a", 7, k=.12)
    for k, (x, y, w, h) in enumerate(((130, 1700, 260, 140), (880, 1680, 320, 160), (520, 1800, 200, 90))): rock(c, x, y, w, h, "#5e6a6a", "#2a343c", 7, seed=10 + k)

def water_low(c, horizon=1080, sun=(560, 330)):
    """eye level with the pond surface: a huge bright sky (the sun behind the eagle), far bank low, the water close to us"""
    vgrad(c, 0, horizon, [(0, "#3e8ad8"), (.55, "#8ccaf0"), (1, "#f4ecc8")])
    rgrad(c, *sun, 420, "#fff2b0", 0, 255); c.drawCircle(*sun, 96, fill(col4("#fffbe8"))); c.drawCircle(*sun, 96, stroke(col4("#e8b860"), 6))
    for a in range(0, 360, 30):
        t = math.radians(a); c.drawLine(sun[0] + math.cos(t) * 130, sun[1] + math.sin(t) * 130, sun[0] + math.cos(t) * 190, sun[1] + math.sin(t) * 190, stroke(col4("#fff2b0", 200), 10))
    cloud(c, 140, 620, 260, 70, seed=11); cloud(c, 960, 520, 240, 70, seed=12)
    tree_row(c, horizon, -40, 1120, 46, "#4e8a4a", "#2e5a36", 6, seed=13)
    haze(c, horizon - 140, horizon + 10, a=120); godrays(c, sun, n=11, seed=2)
    vgrad(c, horizon, H, [(0, "#8ad0e0"), (.3, "#4aa0be"), (1, "#1e6488")])
    c.drawLine(0, horizon, W, horizon, stroke(INKP, 6))
    for k in range(14):
        y = horizon + 30 + k * k * 4.2; x = (k * 377) % 950; c.drawLine(x, y, x + 60 + k * 12, y, stroke(col4("#effcff", 190), 3 + k * .4))
    lily(c, 140, horizon + 170, 170, 40); lily(c, 960, horizon + 260, 200, 50, flower_=True)
    for k, x in enumerate((1000, 1050, 40)): reed(c, x, horizon + 140, 520 + k * 50, lean=-.1 if x > 500 else .12, cattail=k != 1)

def sky_high(c, ground_y=1560):
    """high in the sky: inked clouds all round, the patchwork fields and the pond tiny far below"""
    vgrad(c, 0, H, [(0, "#2e78d0"), (.55, "#7ec0ee"), (1, "#cfe8f0")])
    vgrad(c, ground_y, H, [(0, "#a8c890"), (1, "#7aa868")])
    rr = random.Random(3); cols = ["#b8d088", "#d8c87a", "#8ab86a", "#c8b070", "#a0c47c"]
    for i in range(-1, 12):
        for j in range(4):
            x0 = i * 110 + j * 30 - 40; y0 = ground_y + 20 + j * (40 + j * 30); w = 110; h = 36 + j * 30
            q = polyp([(x0, y0), (x0 + w, y0 - 4), (x0 + w + 10, y0 + h), (x0 + 8, y0 + h + 3)])
            shape(c, q, rr.choice(cols), "#6a8a50", 3 + j, k=.15)
    shape(c, ell_path(320, ground_y + 120, 90, 26, -4), "#4aa0be", "#2e6a8a", 4, k=.2)
    tree_row(c, ground_y + 8, -40, 1120, 18, "#4e8a4a", "#2e5a36", 3, seed=8)
    for k, (x, y, w, h) in enumerate(((150, 300, 340, 90), (860, 220, 300, 80), (980, 900, 280, 70), (90, 1060, 300, 80), (640, 1400, 380, 90), (220, 1480, 260, 60))):
        cloud(c, x, y, w, h, seed=20 + k, lw=7)

def rocks_place(c):
    vgrad(c, 0, H, [(0, "#7ab8e8"), (.5, "#cce6f0"), (1, "#e8e0d0")])
    cloud(c, 260, 260, 280, 70, seed=31); cloud(c, 880, 360, 220, 60, seed=32)
    for k, (x, y, w, h) in enumerate(((180, 1250, 520, 420), (850, 1300, 560, 520), (520, 1560, 900, 360), (60, 1700, 400, 260), (1000, 1750, 420, 300))):
        rock(c, x, y, w, h, "#9a948a", "#55504a", 8, seed=40 + k)

def street(c, horizon=1020):
    """a quiet city park path at golden hour: inked buildings, trees, lamp posts, the paving close to us"""
    vgrad(c, 0, horizon, [(0, "#f0a878"), (.6, "#f8d0a0"), (1, "#fbe8c8")])
    rgrad(c, 880, 560, 300, "#fff0c0", 0, 230)
    cloud(c, 240, 260, 280, 60, "#fff4e8", "#e8b8a0", seed=50)
    for k, (x, w, h, col) in enumerate(((60, 160, 520, "#c88a78"), (230, 180, 400, "#a87a8a"), (420, 140, 600, "#d8a080"), (600, 200, 460, "#b88470"),
                                         (800, 150, 560, "#c89a8a"), (980, 200, 420, "#a87a78"))):
        b = polyp([(x - w / 2, horizon), (x - w / 2, horizon - h), (x + w / 2, horizon - h), (x + w / 2, horizon)])
        def wins(cc, x=x, w=w, h=h):
            for i in range(int(h // 70)):
                for j in range(int(w // 50)):
                    wx = x - w / 2 + 18 + j * 50; wy = horizon - h + 26 + i * 70
                    r_ = skia.Rect.MakeXYWH(wx, wy, 26, 36); cc.drawRect(r_, fill(col4("#ffe6a8" if (i * 7 + j * 3 + k) % 5 == 0 else "#6a4a5a"))); cc.drawRect(r_, stroke(INKP, 2.5))
        shape(c, b, col, F.mix(col, "#3a2a40", .5), 6, deco=wins, k=.12)
    tree_row(c, horizon + 10, -40, 1120, 70, "#6a9a4a", "#3a5a34", 7, seed=51)
    haze(c, horizon - 300, horizon + 40, "#ffe0b0", 120); godrays(c, (880, 560), n=10, col="#ffe8b8", a=40, seed=3)
    shape(c, polyp([(-20, horizon), (1100, horizon), (1100, H + 10), (-20, H + 10)]), "#c8b8a0", "#8a7a6a", 8, k=.1,
          deco=lambda cc: [cc.drawLine(-20, horizon + 30 + i * i * 9, 1100, horizon + 30 + i * i * 9, stroke(col4("#8a7a6a"), 3)) for i in range(1, 12)])
    for x in (90, 990):
        shape(c, polyp([(x - 9, horizon + 120), (x - 9, horizon - 420), (x + 9, horizon - 420), (x + 9, horizon + 120)]), "#3a3a48", "#1a1a24", 5)
        shape(c, ell_path(x, horizon - 440, 34, 26, 0), "#fff0b0", "#e8b860", 5, gloss=.6)


# ---------------------------------------------------------------------------------------------------- more for the full video
LOOKS["dev"] = dict(top="shirt", col="#7ab87a", sh="#3a6a44", cuff="#7ab87a", cuff_sh="#3a6a44", hair="short", hair_col="#1e1410", hair_sh="#080404", w=1.04,
                    legs="#4a3a30", beard="#2a1c14")

def deep(c, dark=.45):
    """deep water, no surface: the teal fades to near black, faint rays from above"""
    vgrad(c, 0, H, [(0, "#2a8ab0"), (.45, "#145a7e"), (1, "#061a2c")])
    for x, w in ((200, 120), (520, 160), (860, 110)):
        c.drawPath(polyp([(x - w * .5, -10), (x + w * .5, -10), (x + w * 1.6 - 160, H), (x - w * .3 - 160, H)]), fill(col4("#bff0ff", 26)))
    for k, x in enumerate((40, 120, 980, 1050)):
        h = 520 + (k * 131) % 300; pts = [(x + 30 * math.sin(t * 3 + k), H + 20 - t * h) for t in np.linspace(0, 1, 7)]
        rib = smooth(pts); c.drawPath(rib, stroke(INKP, 28)); c.drawPath(rib, stroke(col4("#2e6a4a"), 20))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fill(col4("#020a14", int(255 * dark * .5))))

def dream(c):
    """the mouse's daydream: a soft sunset, a round hill, inked clouds"""
    vgrad(c, 0, H, [(0, "#f08aa8"), (.45, "#ffc89a"), (.7, "#fff0c0"), (1, "#fff0c0")])
    rgrad(c, 540, 900, 520, "#fff6d0", 0, 255); c.drawCircle(540, 900, 120, fill(col4("#fffbe8"))); c.drawCircle(540, 900, 120, stroke(col4("#e8a070"), 6))
    for k, (x, y, w, h) in enumerate(((200, 330, 300, 80), (860, 250, 280, 70), (780, 620, 220, 56))): cloud(c, x, y, w, h, "#fff4f4", "#f0b8c8", seed=60 + k)
    godrays(c, (540, 900), n=12, col="#fff0d0", a=40, seed=4)
    shape(c, smooth([(-40, 1250), (300, 1120), (700, 1110), (1120, 1220), (1120, 1960), (-40, 1960)], close=True), "#9ad070", "#5e9a4a", 8, k=.12)
    for x, y in ((120, 1400), (300, 1600), (850, 1450), (960, 1700), (600, 1800)): flower(c, x, y, 22, "#ffd0e0", "#ffc83a", 4)

def heart(c, x, y, s, col="#ff5a78"):
    p = skia.Path(); p.moveTo(x, y + s * .9); p.cubicTo(x - s * 1.3, y, x - s * .7, y - s * 1.0, x, y - s * .35); p.cubicTo(x + s * .7, y - s * 1.0, x + s * 1.3, y, x, y + s * .9); p.close()
    shape(c, p, col, "#b02a48", max(3, s * .12), gloss=.8, k=.25)

def acorn(c, x, y, s):
    shape(c, ell_path(x, y + s * .25, s * .5, s * .62, 0), "#c88a4a", "#8a5226", max(3, s * .1), gloss=.8)
    cap = skia.Path().addArc(skia.Rect.MakeLTRB(x - s * .6, y - s * .45, x + s * .6, y + s * .35), 180, 180); cap.close()
    shape(c, cap, "#7a5232", "#43281a", max(3, s * .1), deco=lambda cc: [cc.drawLine(x - s * .5 + j * s * .2, y - s * .1, x - s * .4 + j * s * .2, y - s * .3, stroke(INKP, 2)) for j in range(5)])
    c.drawLine(x, y - s * .45, x + s * .1, y - s * .7, stroke(INKP, s * .12))

def splash(c, x, y, s, seed=0):
    r = random.Random(seed)
    crown = skia.Path(); crown.moveTo(x - s, y)
    for j in range(7):
        t = j / 6; px = x - s + 2 * s * t; crown.lineTo(px - s * .08, y - s * (.4 + .5 * math.sin(math.pi * t)) * r.uniform(.6, 1.1)); crown.lineTo(px + s * .12, y - s * .15)
    crown.lineTo(x + s, y); crown.close()
    shape(c, crown, "#d8f4ff", "#7ac0e0", 5, k=.2)
    for j in range(9):
        a = math.radians(r.uniform(200, 340)); d = s * r.uniform(.9, 1.7); rr = s * r.uniform(.05, .1)
        dx, dy = x + math.cos(a) * d, y + math.sin(a) * d * 1.1
        shape(c, ell_path(dx, dy, rr, rr * 1.4, math.degrees(a) + 90), "#d8f4ff", "#7ac0e0", 3, k=.2)

def frog_in_water(c, x, y, s, surf, **kw):
    """a frog swimming: crisp above the surface, faint and blue below it, ripple rings at the waterline"""
    c.saveLayerAlpha(None, 110); c.clipRect(skia.Rect.MakeLTRB(0, surf, W, H)); info = frog(c, x, y, s, **kw); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, surf + 3)); info = frog(c, x, y, s, **kw); c.restore()
    for k, rx in enumerate((s * 1.3, s * 1.75)): ripple(c, x, surf, rx, rx * .16, a=230 - k * 60, w=5)
    return info

def tangle(c, x, y, w, h, seed=0, n=4):
    """a red loop wrapped round something (a wrist, a chest): front arcs only, inked"""
    for j in range(n):
        yy = y - h / 2 + h * (j + .5) / n
        pa = skia.Path(); pa.moveTo(x - w / 2, yy - 6); pa.quadTo(x, yy + 22, x + w / 2, yy + 6)
        c.drawPath(pa, stroke(INKP, 16)); c.drawPath(pa, stroke(col4(STRING), 9)); c.drawPath(pa, stroke(col4("#ff9a8a", 160), 3))
