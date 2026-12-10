"""Butterfly & Cockroach: the places, drawn tall (1080 x 1920) from ANY camera, and their light.

Every place is built once as a small world in centimetres (floor y = 0, y up, z away from the default camera) and drawn through a camera, so the
same kitchen works for an eye-level wide, a worm's-eye shot at insect height (the tiles huge, the cabinets towering), a top-down on the tiles,
a high angle, a view from the doorway, or an over-the-shoulder. Flat fills, crisp darker-shade lines, a sun patch on the floor, a back-lit
doorway, one strong light per place, a light vignette, no grain.

    cam = Cam(pos=(x, y, z), yaw=deg (+ turns right), pitch=deg (+ looks up), f=focal px, cx=540, cy=960 (move cy to shift the horizon))
    CAMS[place][name] -> preset cameras ("wide", "low", "top", "high", "door", "ots", ...)
    info = kitchen(c, cam="wide" | Cam, time="day" | "next")      the home kitchen (time: day 1 warm afternoon / next morning cool)
    info = study(c, cam="wide" | Cam)                              Nietzsche's study, 1880s (Sils-Maria window at dusk, oil lamp)
    info = office(c, cam="wide" | Cam)                             the open-plan office (window wall, desks, coffee point)
  info: dict(cam=Cam, light=(lx, ly) for butterfly.fig, rim_dir, rim_col, src=(sx, sy) the light source on screen, horizon=y)
    cam.at(x, z, y=0) -> (sx, sy, px_per_cm): where a world point lands and how big a centimetre is there
    figure_s(px_per_cm, height_cm=165, spec_scale=1.0) -> the actor scale s for a figure standing there (head centre = ground - 0.83 * height)
    light_layer(c, info, a=1.0): the extra light over the finished frame (glow at the source, a soft vignette): after the figures
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
from doodle import C, fillp, strokep, poly, smooth, oval, rect, moved, minus, union, ink_line, shade_of
from places import glow, beam, vignette, vgrad, cloud
from musashi import hexmix

W, H = 1080, 1920
BGINK = "#2e2226"

# ============================================================ the camera
class Cam:
    def __init__(self, pos=(0, 150, -200), yaw=0.0, pitch=0.0, f=800.0, cx=540.0, cy=960.0, roll=0.0):
        self.pos = pos; self.yaw = yaw; self.pitch = pitch; self.f = f; self.cx = cx; self.cy = cy; self.roll = roll
        a, b = math.radians(yaw), math.radians(pitch); self.ca, self.sa, self.cb, self.sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
        r = math.radians(roll); self.cr, self.sr = math.cos(r), math.sin(r)
    def to_cam(self, p):
        dx, dy, dz = p[0] - self.pos[0], p[1] - self.pos[1], p[2] - self.pos[2]
        x1 = dx * self.ca - dz * self.sa; z1 = dx * self.sa + dz * self.ca
        y2 = dy * self.cb - z1 * self.sb; z2 = dy * self.sb + z1 * self.cb
        return x1, y2, z2
    def scr(self, q):
        x, y, z = q; u, v = self.f * x / z, -self.f * y / z
        return self.cx + u * self.cr - v * self.sr, self.cy + u * self.sr + v * self.cr
    def pt(self, x, y, z):
        q = self.to_cam((x, y, z)); return (*self.scr(q), self.f / q[2]) if q[2] > 1 else (None, None, 0)
    def at(self, x, z, y=0.0): return self.pt(x, y, z)
    def horizon(self):
        """screen y of the horizon (pitch 0 => cy)"""
        return self.cy - self.f * math.tan(math.radians(self.pitch)) if abs(self.pitch) < 85 else None
NEAR = 4.0
def _clip(qs):
    out = []
    for i in range(len(qs)):
        a, b = qs[i], qs[(i + 1) % len(qs)]; ia, ib = a[2] > NEAR, b[2] > NEAR
        if ia: out.append(a)
        if ia != ib:
            t = (NEAR - a[2]) / (b[2] - a[2]); out.append(tuple(a[k] + (b[k] - a[k]) * t for k in range(3)))
    return out
def proj(cam, pts):
    """world polygon -> screen polygon (clipped at the near plane), or None"""
    qs = _clip([cam.to_cam(p) for p in pts])
    if len(qs) < 3: return None
    return [cam.scr(q) for q in qs]
def depth(cam, pts): return sum(cam.to_cam(p)[2] for p in pts) / len(pts)

class Scene:
    """a list of groups (each a list of faces drawn in order); groups are drawn far to near"""
    def __init__(self, cam): self.cam = cam; self.groups = []; self.under = []
    def face(self, pts, fill, line=None, lw=3.2, group=None, key=None, alpha=255):
        it = (pts, fill, line, lw, alpha)
        if group is None: self.groups.append([key if key is not None else depth(self.cam, pts), [it]])
        else: group[1].append(it)
        return it
    def group(self, key_pts=None, key=None):
        g = [key if key is not None else depth(self.cam, key_pts), []]; self.groups.append(g); return g
    def box(self, x0, x1, y0, y1, z0, z1, col, top=None, side=None, line=None, lw=3.2, group=None, faces="all"):
        """an axis box; only the faces turned toward the camera are drawn (back-face cull); colours: front (z0) col, top, sides darker"""
        cx_, cy_, cz_ = self.cam.pos
        g = group if group is not None else self.group([(x0, y0, z0), (x1, y1, z1), (x0, y1, z0), (x1, y0, z1)])
        top = top or hexmix(col, "#ffffff", .12); side = side or shade_hex(col, .82)
        F = []
        if cz_ < z0: F.append(([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], col))
        if cz_ > z1: F.append(([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], col))
        if cy_ > y1: F.append(([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], top))
        if cy_ < y0: F.append(([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], shade_hex(col, .6)))
        if cx_ < x0: F.append(([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], side))
        if cx_ > x1: F.append(([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side))
        for pts, colr in F: g[1].append((pts, colr, line, lw, 255))
        return g
    def draw(self, c):
        for fn in self.under: fn(c)
        for key, items in sorted(self.groups, key=lambda g: -g[0]):
            for it in items:
                if callable(it): it(c); continue
                pts, fill, line, lw, alpha = it; sp = proj(self.cam, pts)
                if sp is None: continue
                p = poly(sp)
                if fill: c.drawPath(p, fillp(C(fill, alpha)))
                if lw: c.drawPath(p, strokep(C(line or shade_hex(fill or "#808080", .55)), lw))
def shade_hex(hx, k=.7):
    """a darker shade of a hex colour toward warm violet (the background line colour, 74)"""
    h = hx.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); t = (52, 34, 50)
    return "#%02x%02x%02x" % tuple(int(v * k + tv * (1 - k)) for v, tv in zip((r, g, b), t))

def figure_s(px_per_cm, height_cm=165.0, spec_scale=1.0):
    """actor scale for a figure of height_cm standing where a centimetre is px_per_cm on screen (the kit figure is about 700 px tall at s 1)"""
    return px_per_cm * height_cm / (700.0 * spec_scale)

def _clip_screen(c, cam, pts):
    sp = proj(cam, pts)
    if sp is None: return None
    p = poly(sp); c.save(); c.clipPath(p, doAntiAlias=True); return p

# ============================================================ the kitchen
KIT = dict(wall="#e8d3a2", wall_side="#dcc392", base="#3f6a6e", upper="#efe6d2", counter="#b88a5a", tile_a="#ece2cc", tile_b="#a99a86",
           splash="#e8ece6", fridge="#dfe2e2", ceiling="#f2e8d4", door="#c9a87a", skirting="#f2ead8")
KX0, KX1, KZ0, KZ1, KH = -250, 250, -260, 420, 262
CAMS = {"kitchen": {
    "wide": dict(pos=(30, 150, -40), yaw=-4, pitch=-14, f=900),                 # eye level, the whole room, floor to upper cabinets
    "low": dict(pos=(10, 3, 150), yaw=-2, pitch=9, f=640, cy=1260),               # at insect height: tiles huge, cabinets towering
    "low_side": dict(pos=(-120, 3, 230), yaw=58, pitch=10, f=620, cy=1240),       # insect height, across the floor toward the fridge
    "top": dict(pos=(0, 175, 300), yaw=0, pitch=-90, f=900),                      # straight down onto the tiles by the cabinets
    "high": dict(pos=(-170, 235, 20), yaw=34, pitch=-42, f=700),                  # high angle from the corner
    "door": dict(pos=(-235, 140, 90), yaw=80, pitch=-8, f=700),                   # from the doorway
    "ots": dict(pos=(60, 120, 40), yaw=-10, pitch=-26, f=780),                    # over a shoulder (boy's) looking down at the floor by the cabinets
}}
def _cam(place, cam):
    if isinstance(cam, Cam): return cam
    d = dict(CAMS[place][cam]); return Cam(**d)

def kitchen(c, cam="wide", time="day", clock=True, spot=(0, 300), table=False):
    """time "night": the NIGHT STAGE (shots 30-36): the room sunk in deep blue, the window dark, one white spotlight from above on the tiles at
    spot = (x, z) cm, a soft cone. "evening": the warm dim evening (the pendant lamp on, the window dusk-blue). Otherwise as _kitchen_base."""
    if time not in ("night", "evening"): return _kitchen_base(c, cam, time, clock, table=table)
    info = _kitchen_base(c, cam, "next", clock, lit=False, table=table); cam = info["cam"]
    win = proj(cam, [(-66, 112, KZ1), (66, 112, KZ1), (66, 214, KZ1), (-66, 214, KZ1)])
    if time == "night":
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#2c3a6a"), BlendMode=skia.BlendMode.kMultiply))
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#0a1030", 90), BlendMode=skia.BlendMode.kSrcOver))
        if win: c.drawPath(poly(win), skia.Paint(AntiAlias=True, Color=C("#1a2a5a", 200)))
        fl = proj(cam, [(spot[0] + 70 * math.cos(a / 12 * 2 * math.pi), 0.2, spot[1] + 70 * math.sin(a / 12 * 2 * math.pi)) for a in range(12)])
        top = proj(cam, [(spot[0], 260, spot[1])])
        if fl:
            if top and cam.pitch > -80:
                xs = [p[0] for p in fl]; ys = [p[1] for p in fl]
                beam(c, [(top[0][0] - 20, top[0][1]), (top[0][0] + 20, top[0][1]), (max(xs), sum(ys) / len(ys)), (min(xs), sum(ys) / len(ys))], "#f4f6ff", 34, 40)
            pa = skia.Paint(AntiAlias=True, Color=C("#fff8e8", 200), BlendMode=skia.BlendMode.kScreen); pa.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)); c.drawPath(smooth(fl, k=.16), pa)
            cx = sum(p[0] for p in fl) / len(fl); cy = sum(p[1] for p in fl) / len(fl); glow(c, cx, cy, 300, "#e8ecff", 70)
        vignette(c, 140, "#05060f")
        return dict(info, light=(0.0, -1.0), rim_dir=(0.0, 1.0), rim_col="#e8eeff", time=time, wash="#2c3a6a", spot=spot)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#c49e8a"), BlendMode=skia.BlendMode.kMultiply))
    if win: c.drawPath(poly(win), skia.Paint(AntiAlias=True, Color=C("#3a4a7a", 190)))
    lp = proj(cam, [(0, 200, 230)])
    if lp: glow(c, lp[0][0], lp[0][1], 520, "#ffc070", 110)
    vignette(c, 110, "#140a0a")
    return dict(info, light=(0.0, -1.0), rim_dir=(0.4, 1.0), rim_col="#ffc890", time=time, wash="#b07a62")
def _kitchen_base(c, cam="wide", time="day", clock=True, lit=True, table=False):
    """the family kitchen. time "day": day one, warm late-afternoon sun through the window, a long gold patch on the floor;
    "next": the next morning, cool white light, a shorter pale patch, fresh flowers on the sill, the clock moved on."""
    cam = _cam("kitchen", cam); S = Scene(cam); K = KIT
    day = time == "day"
    wallc = K["wall"] if day else "#e2d6b6"
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C(K["ceiling"])))
    # floor tiles (always first)
    T = 30
    for i in range(int((KX1 - KX0) / T)):
        for j in range(int((KZ1 - KZ0) / T)):
            x0 = KX0 + i * T; z0 = KZ0 + j * T
            col = K["tile_a"] if (i + j) % 2 == 0 else K["tile_b"]
            S.under.append(lambda c_, x0=x0, z0=z0, col=col: _tile(c_, cam, x0, z0, T, col))
    # walls
    S.face([(KX0, 0, KZ1), (KX1, 0, KZ1), (KX1, KH, KZ1), (KX0, KH, KZ1)], wallc, key=9e9)
    S.face([(KX0, 0, KZ0), (KX0, 0, KZ1), (KX0, KH, KZ1), (KX0, KH, KZ0)], K["wall_side"], key=9e9 - 1)
    S.face([(KX1, 0, KZ0), (KX1, 0, KZ1), (KX1, KH, KZ1), (KX1, KH, KZ0)], K["wall_side"], key=9e9 - 1)
    S.face([(KX0, KH, KZ0), (KX1, KH, KZ0), (KX1, KH, KZ1), (KX0, KH, KZ1)], K["ceiling"], key=9e9 - 2)
    # skirting along the side walls, backsplash tiles, window, doorway, clock: drawn as decals over the walls
    wall_g = S.group(key=9e9 - 3)
    for z0, z1 in ((KZ0, 40), (140, 360)): wall_g[1].append(([(KX0 + .5, 0, z0), (KX0 + .5, 0, z1), (KX0 + .5, 10, z1), (KX0 + .5, 10, z0)], K["skirting"], None, 2.4, 255))
    wall_g[1].append(([(KX1 - .5, 0, KZ0), (KX1 - .5, 0, 355), (KX1 - .5, 10, 355), (KX1 - .5, 10, KZ0)], K["skirting"], None, 2.4, 255))
    for r_ in range(4):                                                     # subway tiles between the counter and the upper cabinets
        for q_ in range(16):
            x0 = -250 + q_ * 25 + (12 if r_ % 2 else 0); y0 = 93 + r_ * 14
            if -78 < x0 < 78: continue
            wall_g[1].append(([(max(x0, -250), y0, KZ1 - .4), (min(x0 + 25, 150), y0, KZ1 - .4), (min(x0 + 25, 150), y0 + 14, KZ1 - .4), (max(x0, -250), y0 + 14, KZ1 - .4)], K["splash"], "#c8ccc6", 1.6, 255))
    wall_g[1].append(lambda c_: _window(c_, cam, -70, 70, 108, 218, KZ1 - .6, day))
    wall_g[1].append(lambda c_: _doorway(c_, cam, 40, 140, 212, day))
    if clock: wall_g[1].append(lambda c_: _clock(c_, cam, -180, 240, KZ1 - .8, 17 if day else 8.5))
    wall_g[1].append(lambda c_: _wall_decor(c_, cam, day))
    S.under.append(lambda c_: _floor_detail(c_, cam, day))
    # lower cabinets with doors and handles, the counter slab, the sink, upper cabinets, the fridge
    base = S.box(-250, 150, 10, 88, 360, 420, K["base"], top=K["counter"])
    S.box(-250, 150, 0, 10, 366, 420, shade_hex(K["base"], .6), group=base)
    for q_ in range(8):
        x0 = -248 + q_ * 49.5
        base[1].append(([(x0 + 3, 16, 359.6), (x0 + 46, 16, 359.6), (x0 + 46, 82, 359.6), (x0 + 3, 82, 359.6)], hexmix(K["base"], "#ffffff", .08), shade_hex(K["base"], .5), 2.4, 255))
        hx = x0 + (40 if q_ % 2 else 9)
        base[1].append(([(hx - 1.2, 60, 359.2), (hx + 1.2, 60, 359.2), (hx + 1.2, 74, 359.2), (hx - 1.2, 74, 359.2)], "#d8c8a0", "#5a4a3a", 1.6, 255))
    top_g = S.box(-252, 152, 88, 94, 356, 420, K["counter"], top=hexmix(K["counter"], "#ffffff", .1))
    top_g[1].append(([(-42, 94.2, 368), (42, 94.2, 368), (42, 94.2, 408), (-42, 94.2, 408)], "#b8c0c4", "#5a6066", 2.4, 255))
    top_g[1].append(([(-36, 94.4, 372), (36, 94.4, 372), (36, 94.4, 404), (-36, 94.4, 404)], "#7a868c", "#4a5056", 1.6, 255))
    S.box(-3, 3, 94, 128, 410, 416, "#c8ccd0", group=S.group([(0, 110, 413)]))
    S.box(-3, 3, 122, 128, 392, 416, "#c8ccd0", group=S.group([(0, 125, 404)]))
    for (x0, x1) in ((-250, -90), (90, 150)):
        ug = S.box(x0, x1, 150, 226, 385, 420, K["upper"])
        n = int(round((x1 - x0) / 40))
        for q_ in range(n):
            a0 = x0 + q_ * (x1 - x0) / n
            ug[1].append(([(a0 + 3, 154, 384.6), (a0 + (x1 - x0) / n - 3, 154, 384.6), (a0 + (x1 - x0) / n - 3, 222, 384.6), (a0 + 3, 222, 384.6)], hexmix(K["upper"], "#806040", .06), "#9a8a70", 2.0, 255))
    fr = S.box(160, 246, 0, 190, 352, 420, K["fridge"])
    fr[1].append(([(162, 120, 351.6), (244, 120, 351.6), (244, 121.5, 351.6), (162, 121.5, 351.6)], "#9aa0a4", None, 0, 255))
    fr[1].append(([(232, 70, 351.4), (235, 70, 351.4), (235, 112, 351.4), (232, 112, 351.4)], "#9aa0a4", "#5a6066", 1.6, 255))
    fr[1].append(([(232, 128, 351.4), (235, 128, 351.4), (235, 160, 351.4), (232, 160, 351.4)], "#9aa0a4", "#5a6066", 1.6, 255))
    fr[1].append(lambda c_: _fridge_notes(c_, cam))
    # counter-top props: fruit bowl, kettle, a plant (or flowers) on the sill
    S.groups.append([depth(cam, [(-160, 100, 395)]), [lambda c_: _fruit_bowl(c_, cam, -160, 94, 392)]])
    S.groups.append([depth(cam, [(110, 100, 395)]), [lambda c_: _kettle(c_, cam, 112, 94, 396)]])
    S.groups.append([depth(cam, [(0, 110, 416)]) - 1, [lambda c_: _sill(c_, cam, day)]])
    if table:                                                               # the kitchen table (x 60..200, z 40..150, 75 cm) and two chairs, for the floor shots
        tg = S.box(60, 200, 71, 76, 40, 150, "#b07a4a", top="#c48a56")
        for (lx, lz) in ((64, 44), (196, 44), (64, 146), (196, 146)): S.box(lx - 2.5, lx + 2.5, 0, 71, lz - 2.5, lz + 2.5, "#7a5232", group=tg)
        for (cx0, cz0) in ((30, 70), (30, 112)):
            cg = S.box(cx0, cx0 + 36, 42, 46, cz0, cz0 + 36, "#9a6a40", top="#b07a4a")
            for (lx, lz) in ((cx0 + 2, cz0 + 2), (cx0 + 34, cz0 + 2), (cx0 + 2, cz0 + 34), (cx0 + 34, cz0 + 34)): S.box(lx - 1.8, lx + 1.8, 0, 42, lz - 1.8, lz + 1.8, "#6a4628", group=cg)
            S.box(cx0, cx0 + 3, 46, 92, cz0, cz0 + 36, "#9a6a40", group=cg)
    # a pendant lamp over the room
    S.groups.append([depth(cam, [(0, 220, 230)]), [lambda c_: _pendant(c_, cam, 0, 230, day)]])
    S.draw(c)
    # the light on the place: the sun patch through the window, beams, the doorway spill, wash, vignette
    if not lit: return dict(cam=cam, horizon=cam.horizon(), time=time, src=(540, 600))
    sun = (-.25, -.42, -1.0) if day else (.18, -.62, -1.0)
    patch = _sun_patch(cam, [(-66, 112, KZ1), (66, 112, KZ1), (66, 214, KZ1), (-66, 214, KZ1)], sun)
    pc = "#ffc870" if day else "#f2f6ff"
    if patch:
        c.save(); p = poly(patch); pa = skia.Paint(AntiAlias=True, Color=C(pc, 150 if day else 110), BlendMode=skia.BlendMode.kScreen); pa.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)); c.drawPath(p, pa); c.restore()
        # cross bars of the window in the patch
    win = proj(cam, [(-66, 112, KZ1), (66, 112, KZ1), (66, 214, KZ1), (-66, 214, KZ1)])
    if win and patch and cam.pitch > -80:
        beam(c, [win[3], win[2], patch[2] if len(patch) > 2 else win[2], patch[3] if len(patch) > 3 else win[3]], "#fff0c0" if day else "#eef4ff", 26 if day else 20, 30)
    door = proj(cam, [(KX0, 0, 40), (KX0, 0, 140), (KX0, 210, 140), (KX0, 210, 40)])
    if door:
        dx = sum(p[0] for p in door) / 4; dy = sum(p[1] for p in door) / 4
        glow(c, dx, dy, 420, "#ffd8a0" if day else "#e8eeff", 90)
        spill = _sun_patch(cam, [(KX0, 0, 44), (KX0, 0, 136), (KX0 + .1, 200, 136), (KX0 + .1, 200, 44)], (1.0, -.9, .05))
        if spill: c.drawPath(poly(spill), skia.Paint(AntiAlias=True, Color=C("#ffe2b0" if day else "#f0f4ff", 50), BlendMode=skia.BlendMode.kScreen))
    tint = "#ffcf90" if day else "#cfe0ff"
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C(tint, 26 if day else 30), BlendMode=skia.BlendMode.kMultiply))
    vignette(c, 70, "#1a1018" if day else "#101828")
    src = (win[0][0] + win[1][0]) / 2 if win else 540, (win[0][1] + win[2][1]) / 2 if win else 600
    return dict(cam=cam, light=(-0.3, -1.0) if day else (0.3, -1.0), rim_dir=(0.3, 1.0) if day else (-0.3, 1.0), rim_col="#ffd9a0" if day else "#e6eeff",
                src=src, horizon=cam.horizon(), time=time, wash=tint)

def _wall_decor(c, cam, day):
    """the family's things on the side walls: a calendar, two children's drawings, a shelf of jars, a towel rail by the fridge"""
    x = KX0 + .6
    for (z0, z1, y0, y1, col) in ((180, 230, 120, 175, "#fbf8ee"), (250, 290, 130, 165, "#fbf2e0")):
        sp = proj(cam, [(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)])
        if sp: c.drawPath(poly(sp), fillp(C(col))); c.drawPath(poly(sp), strokep(C("#6a5a50"), 2))
    for (z, y, r, col) in ((205, 160, 6, "#f0c040"), (195, 140, 5, "#e05040"), (215, 140, 5, "#4a80d0"), (270, 148, 6, "#5aa060")):
        p = cam.pt(x + .2, y, z)
        if p[0] is not None: c.drawCircle(p[0], p[1], max(1.5, r * p[2]), fillp(C(col)))
    cal = proj(cam, [(KX1 - .6, 120, 120), (KX1 - .6, 120, 160), (KX1 - .6, 180, 160), (KX1 - .6, 180, 120)])
    if cal:
        c.drawPath(poly(cal), fillp(C("#fbfaf4"))); c.drawPath(poly(cal), strokep(C("#6a5a50"), 2))
        hd = proj(cam, [(KX1 - .7, 166, 120), (KX1 - .7, 166, 160), (KX1 - .7, 180, 160), (KX1 - .7, 180, 120)])
        if hd: c.drawPath(poly(hd), fillp(C("#d8423a")))
        for r_ in range(4):
            for q_ in range(5):
                p = cam.pt(KX1 - .8, 156 - r_ * 9, 124 + q_ * 8)
                if p[0] is not None: c.drawCircle(p[0], p[1], max(1, 1.4 * p[2]), fillp(C("#8a8a98")))
    sh = proj(cam, [(KX1 - .6, 196, 40), (KX1 - .6, 196, 150), (KX1 - 20, 196, 150), (KX1 - 20, 196, 40)])
    if sh: c.drawPath(poly(sh), fillp(C("#b88a5a"))); c.drawPath(poly(sh), strokep(C("#5a4030"), 2))
    for j, col in enumerate(("#e8d8b0", "#c87a4a", "#e8e4dc", "#8ab04a")):
        z = 52 + j * 26; a = cam.pt(KX1 - 10, 196, z); b = cam.pt(KX1 - 10, 216, z); e = cam.pt(KX1 - 10, 196, z + 8)
        if a[0] is None or b[0] is None or e[0] is None: continue
        w = abs(e[0] - a[0]) + a[2] * 5; jar = rect(a[0] - w, b[1], a[0] + w, a[1], w * .3)
        c.drawPath(jar, fillp(C(col))); c.drawPath(jar, strokep(C(BGINK), max(1.2, a[2] * 1.2))); c.drawRect(skia.Rect.MakeLTRB(a[0] - w, b[1], a[0] + w, b[1] + (a[1] - b[1]) * .2), fillp(C("#6a4a3a")))
def _floor_detail(c, cam, day):
    """what an insect would see: crumbs, a scuff, a grain of rice, a hairline crack, the window's gloss on the tiles (only near the camera does it show)"""
    rnd = random.Random(5)
    for _ in range(70):
        x = rnd.uniform(-200, 140); z = rnd.uniform(200, 358); p = cam.pt(x, 0, z)
        if p[0] is None or p[2] < 2.5: continue
        r = rnd.uniform(.15, .45) * p[2]; col = rnd.choice(("#c89a5a", "#8a6a4a", "#f4eee0", "#a07a50"))
        c.drawPath(oval(p[0], p[1], r * 1.3, r * .8, rnd.uniform(0, 180)), fillp(C(col))); c.drawPath(oval(p[0], p[1], r * 1.3, r * .8), strokep(C("#5a4a3a"), max(.8, r * .25)))
    for (x0, z0, x1, z1) in ((-60, 300, -20, 320), (30, 250, 70, 236)):
        a = cam.pt(x0, 0, z0); b = cam.pt(x1, 0, z1)
        if a[0] is not None and b[0] is not None and a[2] > 1.5: c.drawLine(a[0], a[1], b[0], b[1], strokep(C("#8a7a68", 120), max(1, .3 * a[2])))
    # the window mirrored in the glossy floor (seen when the camera is low)
    if cam.pos[1] < 40:
        sp = proj(cam, [(-66, -112, KZ1), (66, -112, KZ1), (66, -214, KZ1), (-66, -214, KZ1)])
        if sp:
            pa = skia.Paint(AntiAlias=True, Color=C("#fff4d8" if day else "#f4f8ff", 70), BlendMode=skia.BlendMode.kScreen); pa.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
            fl = proj(cam, [(KX0, 0, KZ0), (KX1, 0, KZ0), (KX1, 0, KZ1), (KX0, 0, KZ1)])
            if fl: c.save(); c.clipPath(poly(fl), doAntiAlias=True); c.drawPath(poly(sp), pa); c.restore()
def _tile(c, cam, x0, z0, T, col):
    sp = proj(cam, [(x0, 0, z0), (x0 + T, 0, z0), (x0 + T, 0, z0 + T), (x0, 0, z0 + T)])
    if sp is None: return
    p = poly(sp); c.drawPath(p, fillp(C(col)))
    zc = cam.to_cam((x0 + T / 2, 0, z0 + T / 2))[2]; lw = max(1.0, min(9.0, 2.2 * cam.f / max(zc, 1) / 3.2))
    c.drawPath(p, strokep(C("#8a7a68"), lw))
    if col == KIT["tile_a"] and lw > 3:                                    # near tiles get a soft sheen and a hairline chip
        cx_ = sum(q[0] for q in sp) / len(sp); cy_ = sum(q[1] for q in sp) / len(sp)
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(oval(cx_ - lw * 6, cy_ - lw * 4, lw * 10, lw * 4), fillp(C("#ffffff", 60))); c.restore()
def _window(c, cam, x0, x1, y0, y1, z, day):
    sp = proj(cam, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
    if sp is None: return
    p = poly(sp); c.save(); c.clipPath(p, doAntiAlias=True)
    xs = [q[0] for q in sp]; ys = [q[1] for q in sp]; bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
    vgrad(c, (bx0, by0, bx1, by1), "#8ec4ea" if day else "#bfe0f6", "#ffe0a8" if day else "#f4f8fa")
    hb = by0 + (by1 - by0) * .7
    c.drawPath(smooth([(bx0 - 20, hb), (bx0 + (bx1 - bx0) * .3, hb - (by1 - by0) * .12), (bx0 + (bx1 - bx0) * .7, hb - (by1 - by0) * .05), (bx1 + 20, hb - (by1 - by0) * .14), (bx1 + 20, by1 + 20), (bx0 - 20, by1 + 20)]), fillp(C("#7aa070" if day else "#8cb07a")))
    for k in range(3):
        tx = bx0 + (bx1 - bx0) * (.2 + .3 * k); tr = (bx1 - bx0) * .09
        c.drawPath(oval(tx, hb - tr * .6, tr, tr * 1.2), fillp(C("#4f7a52" if day else "#5a8a5a")))
    c.restore()
    fr = "#f2ead8"; lw = max(2.5, (bx1 - bx0) * .035)
    c.drawPath(p, strokep(C(shade_hex(fr, .5)), lw * 1.8)); c.drawPath(p, strokep(C(fr), lw))
    m1 = cam.pt((x0 + x1) / 2, y0, z); m2 = cam.pt((x0 + x1) / 2, y1, z); h1 = cam.pt(x0, (y0 + y1) / 2, z); h2 = cam.pt(x1, (y0 + y1) / 2, z)
    if m1[0] is not None and m2[0] is not None:
        for a_, b_ in ((m1, m2), (h1, h2)):
            if a_[0] is None or b_[0] is None: continue
            c.drawLine(a_[0], a_[1], b_[0], b_[1], strokep(C(shade_hex(fr, .5)), lw * 1.2)); c.drawLine(a_[0], a_[1], b_[0], b_[1], strokep(C(fr), lw * .6))
    sill = proj(cam, [(x0 - 8, y0 - 3, z), (x1 + 8, y0 - 3, z), (x1 + 8, y0 - 3, z - 9), (x0 - 8, y0 - 3, z - 9)])
    if sill: c.drawPath(poly(sill), fillp(C(fr))); c.drawPath(poly(sill), strokep(C("#9a8a70"), 2))
def _doorway(c, cam, z0, z1, h, day):
    """an open doorway in the left wall: a bright hallway beyond (back light), a frame round it"""
    x = KX0 + .4
    sp = proj(cam, [(x, 0, z0), (x, 0, z1), (x, h, z1), (x, h, z0)])
    if sp is None: return
    p = poly(sp); xs = [q[0] for q in sp]; ys = [q[1] for q in sp]
    c.save(); c.clipPath(p, doAntiAlias=True)
    vgrad(c, (min(xs), min(ys), max(xs), max(ys)), "#fff2d8" if day else "#f6f8ff", "#f2d6a6" if day else "#dfe4ee")
    fl = proj(cam, [(x - 200, 0, z0), (x, 0, z0), (x, 0, z1), (x - 200, 0, z1)])
    if fl: c.drawPath(poly(fl), fillp(C("#d8b888" if day else "#cdd2da")))
    pic = proj(cam, [(x - 120, 110, z0 + 0.1), (x - 120, 110, z0 + 0.1), (x - 120, 160, z0 + .1)])
    c.restore()
    fw = proj(cam, [(x, 0, z0 - 8), (x, 0, z1 + 8), (x, h + 8, z1 + 8), (x, h + 8, z0 - 8)])
    if fw:
        ring = minus(poly(fw), p); c.drawPath(ring, fillp(C(KIT["skirting"]))); c.drawPath(ring, strokep(C("#9a8a70"), 2.4))
def _clock(c, cam, x, y, z, hour):
    cxy = cam.pt(x, y, z); e = cam.pt(x + 16, y, z)
    if cxy[0] is None or e[0] is None: return
    r = abs(e[0] - cxy[0]) or 8; ry = r * .98
    c.drawPath(oval(cxy[0], cxy[1], r * 1.12, ry * 1.12), fillp(C("#3a3034"))); c.drawPath(oval(cxy[0], cxy[1], r, ry), fillp(C("#fbf6ea")))
    for k in range(12):
        a = k / 12 * 2 * math.pi; c.drawLine(cxy[0] + r * .78 * math.sin(a), cxy[1] - ry * .78 * math.cos(a), cxy[0] + r * .9 * math.sin(a), cxy[1] - ry * .9 * math.cos(a), strokep(C("#3a3034"), max(1, r * .06)))
    ah = (hour % 12) / 12 * 2 * math.pi; am = (hour % 1) * 2 * math.pi
    c.drawLine(cxy[0], cxy[1], cxy[0] + r * .5 * math.sin(ah), cxy[1] - ry * .5 * math.cos(ah), strokep(C("#2a2226"), max(1.5, r * .1)))
    c.drawLine(cxy[0], cxy[1], cxy[0] + r * .78 * math.sin(am), cxy[1] - ry * .78 * math.cos(am), strokep(C("#2a2226"), max(1.2, r * .07)))
def _fridge_notes(c, cam):
    for (x0, y0, col) in ((180, 140, "#ffe07a"), (200, 150, "#9fd8ff"), (186, 96, "#ffb0b8")):
        sp = proj(cam, [(x0, y0, 351.2), (x0 + 14, y0, 351.2), (x0 + 14, y0 + 14, 351.2), (x0, y0 + 14, 351.2)])
        if sp: c.drawPath(poly(sp), fillp(C(col))); c.drawPath(poly(sp), strokep(C("#6a5a50"), 1.6))
    sp = proj(cam, [(206, 90, 351.2), (228, 90, 351.2), (228, 120, 351.2), (206, 120, 351.2)])      # a child's drawing: a stick-family
    if sp:
        c.drawPath(poly(sp), fillp(C("#fbf8ee"))); c.drawPath(poly(sp), strokep(C("#6a5a50"), 1.6))
def _fruit_bowl(c, cam, x, y, z):
    p = cam.pt(x, y, z)
    if p[0] is None: return
    k = p[2]; sx, sy = p[0], p[1]
    for (dx, dy, r, col) in ((-8, -9, 7, "#e0503c"), (6, -10, 7, "#f0a030"), (0, -15, 6.5, "#d8c040"), (-2, -6, 7, "#8ab04a")):
        c.drawCircle(sx + dx * k, sy + dy * k, r * k + 1.5, fillp(C(BGINK))); c.drawCircle(sx + dx * k, sy + dy * k, r * k, fillp(C(col)))
    b = smooth([(sx - 20 * k, sy - 6 * k), (sx + 20 * k, sy - 6 * k), (sx + 12 * k, sy + 1 * k), (sx - 12 * k, sy + 1 * k)])
    c.drawPath(b, fillp(C("#f2ead8"))); c.drawPath(b, strokep(C(BGINK), max(1.2, 1.4 * k)))
def _kettle(c, cam, x, y, z):
    p = cam.pt(x, y, z)
    if p[0] is None: return
    k = p[2]; sx, sy = p[0], p[1]
    b = smooth([(sx - 11 * k, sy), (sx - 13 * k, sy - 14 * k), (sx - 7 * k, sy - 22 * k), (sx + 7 * k, sy - 22 * k), (sx + 13 * k, sy - 14 * k), (sx + 11 * k, sy)])
    c.drawPath(b, fillp(C("#d8423a"))); c.drawPath(b, strokep(C(BGINK), max(1.2, 1.4 * k)))
    c.drawPath(smooth([(sx - 7 * k, sy - 22 * k), (sx, sy - 30 * k), (sx + 7 * k, sy - 22 * k)], False), strokep(C(BGINK), max(1.5, 2.2 * k)))
    c.drawLine(sx + 12 * k, sy - 12 * k, sx + 20 * k, sy - 18 * k, strokep(C(BGINK), max(1.5, 3 * k)))
def _sill(c, cam, day):
    p = cam.pt(-40, 106, 414)
    if p[0] is None: return
    k = p[2]; sx, sy = p[0], p[1]
    pot = poly([(sx - 7 * k, sy), (sx + 7 * k, sy), (sx + 9 * k, sy - 12 * k), (sx - 9 * k, sy - 12 * k)]); c.drawPath(pot, fillp(C("#c8704a"))); c.drawPath(pot, strokep(C(BGINK), max(1, 1.2 * k)))
    if day:
        for a in (-40, -10, 20, 45): c.drawPath(oval(sx + 10 * k * math.sin(math.radians(a)), sy - 18 * k, 4 * k, 9 * k, a), fillp(C("#5a8a4a")))
    else:
        for (dx, dy, col) in ((-6, -26, "#f2d24a"), (4, -30, "#ffffff"), (10, -22, "#f2d24a"), (-1, -20, "#ffffff")):
            c.drawLine(sx, sy - 12 * k, sx + dx * k, sy + dy * k, strokep(C("#5a8a4a"), max(1, 1.2 * k))); c.drawCircle(sx + dx * k, sy + dy * k, 4 * k, fillp(C(col))); c.drawCircle(sx + dx * k, sy + dy * k, 4 * k, strokep(C(BGINK), max(1, k)))
def _pendant(c, cam, x, z, day):
    a = cam.pt(x, KH, z); b = cam.pt(x, 205, z)
    if a[0] is None or b[0] is None: return
    c.drawLine(a[0], a[1], b[0], b[1], strokep(C(BGINK), max(1.5, 1.2 * b[2])))
    k = b[2]; sh = poly([(b[0] - 4 * k, b[1]), (b[0] + 4 * k, b[1]), (b[0] + 18 * k, b[1] + 16 * k), (b[0] - 18 * k, b[1] + 16 * k)])
    c.drawPath(sh, fillp(C("#3f6a6e"))); c.drawPath(sh, strokep(C(BGINK), max(1.2, 1.4 * k)))
    c.drawPath(oval(b[0], b[1] + 16 * k, 10 * k, 3 * k), fillp(C("#fff2c8" if not day else "#f6e6c0")))
def _sun_patch(cam, win_pts, sun):
    """where the light through a window (world quad) lands on the floor, along the sun direction (pointing from the sun)"""
    lx, ly, lz = sun; out = []
    for (x, y, z) in win_pts:
        t = -y / ly; out.append((x + lx * t, 0.2, z + lz * t))
    return proj(cam, out)

# ============================================================ the study (Nietzsche, 1880s)
CAMS["study"] = {
    "wide": dict(pos=(-20, 150, -30), yaw=4, pitch=-6, f=900),
    "desk": dict(pos=(-120, 135, 90), yaw=34, pitch=-12, f=860),                  # over the shoulder toward the desk and window
    "low": dict(pos=(90, 30, 40), yaw=-14, pitch=16, f=720, cy=1180),                # from below the desk edge, the man towering
    "high": dict(pos=(-150, 240, 40), yaw=30, pitch=-38, f=760),
}
def study(c, cam="wide"):
    """Nietzsche's room: deep green wallpaper with a quiet pattern, a dark wood wainscot, plank floor, a wall of books, a writing desk with papers,
    ink and an oil lamp (the one strong warm light), a window onto mountains and a lake at dusk"""
    cam = _cam("study", cam); S = Scene(cam)
    X0, X1, Z0, Z1, HH = -230, 230, -260, 380, 280
    wall, wain, floor = "#4a6650", "#6a4630", "#5e3f2c"
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#2a2024")))
    for i in range(-12, 13):
        x0 = i * 22
        S.under.append(lambda c_, x0=x0, i=i: _plank(c_, cam, x0, Z0, Z1, 22, floor, i))
    S.face([(X0, 0, Z1), (X1, 0, Z1), (X1, HH, Z1), (X0, HH, Z1)], wall, key=9e9)
    S.face([(X0, 0, Z0), (X0, 0, Z1), (X0, HH, Z1), (X0, HH, Z0)], shade_hex(wall, .86), key=9e9 - 1)
    S.face([(X1, 0, Z0), (X1, 0, Z1), (X1, HH, Z1), (X1, HH, Z0)], shade_hex(wall, .8), key=9e9 - 1)
    S.face([(X0, HH, Z0), (X1, HH, Z0), (X1, HH, Z1), (X0, HH, Z1)], "#e8dcc4", key=9e9 - 1.5)               # plaster ceiling
    wg = S.group(key=9e9 - 2)
    for bx in (-150, -50, 50, 150):                                          # dark ceiling beams running into the room
        wg[1].append(([(bx - 9, HH - .5, Z0), (bx + 9, HH - .5, Z0), (bx + 9, HH - .5, Z1), (bx - 9, HH - .5, Z1)], "#4a3022", "#2a1a12", 2.0, 255))
    for (pts, col) in (([(X0, HH - 14, Z1 - .4), (X1, HH - 14, Z1 - .4), (X1, HH, Z1 - .4), (X0, HH, Z1 - .4)], "#6a4630"),):
        wg[1].append((pts, col, "#2a1a12", 2.0, 255))
    wg[1].append(lambda c_: _wallpaper(c_, cam, X0, X1, Z1, HH))
    for (pts, col) in (([(X0, 0, Z1 - .3), (X1, 0, Z1 - .3), (X1, 100, Z1 - .3), (X0, 100, Z1 - .3)], wain),
                       ([(X0 + .3, 0, Z0), (X0 + .3, 0, Z1), (X0 + .3, 100, Z1), (X0 + .3, 100, Z0)], shade_hex(wain, .86)),
                       ([(X1 - .3, 0, Z0), (X1 - .3, 0, Z1), (X1 - .3, 100, Z1), (X1 - .3, 100, Z0)], shade_hex(wain, .8))):
        wg[1].append((pts, col, shade_hex(col, .5), 2.4, 255))
    for k in range(8):                                                       # wainscot panels on the back wall
        x0 = X0 + 10 + k * 57; wg[1].append(([(x0, 14, Z1 - .6), (x0 + 47, 14, Z1 - .6), (x0 + 47, 86, Z1 - .6), (x0, 86, Z1 - .6)], hexmix(wain, "#000000", .1), shade_hex(wain, .45), 2.0, 255))
    wg[1].append(([(X0, 100, Z1 - .5), (X1, 100, Z1 - .5), (X1, 106, Z1 - .5), (X0, 106, Z1 - .5)], "#8a5e3e", None, 0, 255))
    wg[1].append(lambda c_: _alp_window(c_, cam, 40, 170, 96, 236, Z1 - .8))
    wg[1].append(lambda c_: _portrait(c_, cam, X0 + .8, 150, 230, 150))
    # the bookcase on the back wall, left
    bc = S.box(-220, -40, 0, 236, 336, Z1, "#5a3a26", top="#6a4a32")
    bc[1].append(lambda c_: _books(c_, cam, -214, -46, 336))
    # the desk, its chair, the lamp and papers
    dk = S.box(-40, 120, 66, 74, 180, 250, "#6e4a30", top="#7e5638")
    for (lx, lz) in ((-34, 186), (114, 186), (-34, 244), (114, 244)): S.box(lx - 3, lx + 3, 0, 66, lz - 3, lz + 3, "#4e3222", group=dk)
    S.box(-36, 116, 50, 66, 184, 190, "#5a3a26", group=dk)
    S.groups.append([depth(cam, [(40, 76, 214)]) - 2, [lambda c_: _desk_things(c_, cam)]])
    ch = S.box(10, 60, 0, 46, 110, 160, "#4a2e22", top="#7a2e2e")
    S.box(10, 60, 46, 110, 154, 160, "#4a2e22", group=ch)
    S.draw(c)
    # light: the lamp is the one strong light, the window a cool dusk fill, the corners dark
    lp = cam.pt(90, 104, 216)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#2a1e2e", 70), BlendMode=skia.BlendMode.kMultiply))
    if lp[0] is not None:
        glow(c, lp[0], lp[1], 900, "#ffc070", 120); glow(c, lp[0], lp[1], 260, "#ffe8b0", 170)
    win = proj(cam, [(40, 96, Z1), (170, 96, Z1), (170, 236, Z1), (40, 236, Z1)])
    if win: glow(c, sum(p[0] for p in win) / 4, sum(p[1] for p in win) / 4, 360, "#9ab8e8", 60)
    vignette(c, 120, "#120a10")
    return dict(cam=cam, light=(0.5, -0.6), rim_dir=(-0.5, 0.6), rim_col="#ffcf88", src=(lp[0], lp[1]) if lp[0] is not None else (700, 900), horizon=cam.horizon())
def _plank(c, cam, x0, z0, z1, w, col, i):
    rnd = random.Random(i * 7 + 3); z = z0
    while z < z1:
        L = rnd.uniform(90, 170); zb = min(z1, z + L)
        sp = proj(cam, [(x0, 0, z), (x0 + w, 0, z), (x0 + w, 0, zb), (x0, 0, zb)])
        if sp: p = poly(sp); c.drawPath(p, fillp(C(hexmix(col, "#000000", rnd.uniform(0, .14))))); c.drawPath(p, strokep(C("#2e1e16"), 2.2))
        z = zb
def _wallpaper(c, cam, X0, X1, Z, HH):
    for i in range(int((X1 - X0) / 30) + 1):
        for j in range(5):
            x = X0 + 15 + i * 30 + (15 if j % 2 else 0); y = 122 + j * 32
            p = cam.pt(x, y, Z - .4); e = cam.pt(x + 5, y, Z - .4)
            if p[0] is None or e[0] is None: continue
            r = abs(e[0] - p[0]) or 2
            c.drawPath(smooth([(p[0], p[1] - r * 1.6), (p[0] + r, p[1]), (p[0], p[1] + r * 1.6), (p[0] - r, p[1])]), fillp(C("#557258")))
def _alp_window(c, cam, x0, x1, y0, y1, z):
    sp = proj(cam, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
    if sp is None: return
    p = poly(sp); xs = [q[0] for q in sp]; ys = [q[1] for q in sp]; bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys); w_, h_ = bx1 - bx0, by1 - by0
    c.save(); c.clipPath(p, doAntiAlias=True)
    vgrad(c, (bx0, by0, bx1, by1), "#4a5a8a", "#f0a878")
    c.drawPath(poly([(bx0 - 10, by0 + h_ * .62), (bx0 + w_ * .2, by0 + h_ * .38), (bx0 + w_ * .34, by0 + h_ * .5), (bx0 + w_ * .55, by0 + h_ * .3), (bx0 + w_ * .8, by0 + h_ * .52), (bx1 + 10, by0 + h_ * .44), (bx1 + 10, by1), (bx0 - 10, by1)]), fillp(C("#5a5a7e")))
    for (ax, ay) in ((.2, .38), (.55, .3)): c.drawPath(poly([(bx0 + w_ * ax, by0 + h_ * ay), (bx0 + w_ * (ax + .07), by0 + h_ * (ay + .08)), (bx0 + w_ * (ax - .07), by0 + h_ * (ay + .08))]), fillp(C("#eef0f8")))
    c.drawRect(skia.Rect.MakeLTRB(bx0, by0 + h_ * .7, bx1, by1), fillp(C("#7a7aa8")))
    c.drawLine(bx0, by0 + h_ * .74, bx1, by0 + h_ * .74, strokep(C("#f6c090"), max(1.5, h_ * .01)))
    c.restore()
    fr = "#3e2a1e"; lw = max(3, w_ * .045)
    c.drawPath(p, strokep(C(fr), lw))
    for t in (.5,):
        a = cam.pt(x0 + (x1 - x0) * t, y0, z); b = cam.pt(x0 + (x1 - x0) * t, y1, z)
        if a[0] is not None and b[0] is not None: c.drawLine(a[0], a[1], b[0], b[1], strokep(C(fr), lw * .7))
    for t in (.33, .66):
        a = cam.pt(x0, y0 + (y1 - y0) * t, z); b = cam.pt(x1, y0 + (y1 - y0) * t, z)
        if a[0] is not None and b[0] is not None: c.drawLine(a[0], a[1], b[0], b[1], strokep(C(fr), lw * .5))
    # curtains either side
    for side, xa, xb in ((-1, x0 - 24, x0 + 4), (1, x1 - 4, x1 + 24)):
        cp = proj(cam, [(xa, y0 - 8, z - 2), (xb, y0 - 8, z - 2), (xb, y1 + 14, z - 2), (xa, y1 + 14, z - 2)])
        if cp: c.drawPath(poly(cp), fillp(C("#7a2e2e"))); c.drawPath(poly(cp), strokep(C("#3a1418"), 2.4))
def _portrait(c, cam, x, y, z, w):
    sp = proj(cam, [(x, y - 30, z - 24), (x, y - 30, z + 24), (x, y + 30, z + 24), (x, y + 30, z - 24)])
    if sp: c.drawPath(poly(sp), fillp(C("#c8a050"))); c.drawPath(poly(sp), strokep(C("#4a3018"), 3))
    sp = proj(cam, [(x + .3, y - 24, z - 18), (x + .3, y - 24, z + 18), (x + .3, y + 24, z + 18), (x + .3, y + 24, z - 18)])
    if sp: c.drawPath(poly(sp), fillp(C("#3a3a4a")))
def _books(c, cam, x0, x1, z):
    rnd = random.Random(11); cols = ("#7a2e2e", "#2e4a6a", "#4a5a2e", "#8a6a2e", "#5a2e4a", "#2e2a2a", "#a08050")
    for shelf in range(5):
        yb = 6 + shelf * 46
        sp = proj(cam, [(x0, yb - 4, z - .2), (x1, yb - 4, z - .2), (x1, yb, z - .2), (x0, yb, z - .2)])
        if sp: c.drawPath(poly(sp), fillp(C("#3a2418")))
        x = x0
        while x < x1 - 4:
            w = rnd.uniform(4, 9); h = rnd.uniform(28, 40); col = rnd.choice(cols)
            if rnd.random() < .08: x += w; continue
            sp = proj(cam, [(x, yb, z - .4), (min(x + w, x1), yb, z - .4), (min(x + w, x1), yb + h, z - .4), (x, yb + h, z - .4)])
            if sp:
                p = poly(sp); c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(C("#1e1414"), 1.4))
                a = cam.pt(x + w / 2, yb + h * .7, z - .5); b = cam.pt(x + w / 2 + .1, yb + h * .78, z - .5)
                if a[0] is not None: c.drawLine(sp[0][0], a[1], sp[1][0], a[1], strokep(C("#d8b050"), max(1, a[2] * .8)))
            x += w
def _desk_things(c, cam):
    k = cam.pt(0, 74, 214)[2]
    for (x, z, ang) in ((0, 210, -8), (30, 222, 6)):                        # papers
        sp = proj(cam, [(x - 12, 74.2, z - 15), (x + 12, 74.2, z - 15), (x + 12, 74.2, z + 15), (x - 12, 74.2, z + 15)])
        if sp: c.drawPath(poly(sp), fillp(C("#f2e8d0"))); c.drawPath(poly(sp), strokep(C("#6a5a48"), 1.6))
    for j in range(5):
        a = cam.pt(-8, 74.4, 200 + j * 4); b = cam.pt(8, 74.4, 200 + j * 4)
        if a[0] is not None and b[0] is not None: c.drawLine(a[0], a[1], b[0], b[1], strokep(C("#6a6070"), max(1, a[2] * .5)))
    p = cam.pt(60, 74, 206)                                                   # inkwell and pen
    if p[0] is not None:
        kk = p[2]; c.drawPath(rect(p[0] - 5 * kk, p[1] - 8 * kk, p[0] + 5 * kk, p[1], 2 * kk), fillp(C("#1e1a2a"))); c.drawLine(p[0] + 2 * kk, p[1] - 8 * kk, p[0] + 10 * kk, p[1] - 22 * kk, strokep(C("#e8e0c8"), max(1.5, 1.6 * kk)))
    p = cam.pt(-26, 74, 236)                                                  # a stack of books
    if p[0] is not None:
        kk = p[2]
        for j, col in enumerate(("#7a2e2e", "#2e4a6a", "#4a5a2e")):
            r_ = rect(p[0] - 14 * kk + j * 2 * kk, p[1] - (j + 1) * 5 * kk, p[0] + 14 * kk + j * kk, p[1] - j * 5 * kk, kk); c.drawPath(r_, fillp(C(col))); c.drawPath(r_, strokep(C("#1e1414"), max(1, kk * .6)))
    p = cam.pt(90, 74, 216)                                                   # the oil lamp: brass foot, glass font, chimney, flame
    if p[0] is not None:
        kk = p[2]; x, y = p[0], p[1]
        c.drawPath(rect(x - 7 * kk, y - 3 * kk, x + 7 * kk, y, kk), fillp(C("#b8903a")))
        c.drawPath(oval(x, y - 9 * kk, 7 * kk, 6 * kk), fillp(C("#c8a050"))); c.drawPath(oval(x, y - 9 * kk, 7 * kk, 6 * kk), strokep(C("#4a3018"), max(1, kk * .6)))
        ch = smooth([(x - 3 * kk, y - 15 * kk), (x - 5 * kk, y - 22 * kk), (x - 2.5 * kk, y - 32 * kk), (x + 2.5 * kk, y - 32 * kk), (x + 5 * kk, y - 22 * kk), (x + 3 * kk, y - 15 * kk)])
        c.drawPath(ch, fillp(C("#fff2c8", 200))); c.drawPath(ch, strokep(C("#8a7050"), max(1, kk * .5)))
        c.drawPath(oval(x, y - 22 * kk, 1.8 * kk, 4 * kk), fillp(C("#ffb030")))

# ============================================================ the office
CAMS["office"] = {
    "wide": dict(pos=(0, 150, -160), yaw=0, pitch=-8, f=760),
    "desk": dict(pos=(-30, 150, 40), yaw=22, pitch=-30, f=840),                 # over the shoulder onto the desk with the report
    "top": dict(pos=(110, 200, 156), yaw=0, pitch=-90, f=1300),                     # straight down onto the desk (the report and the spill)
    "low": dict(pos=(30, 30, 40), yaw=-4, pitch=14, f=680, cy=1200),               # from low, onlookers towering
    "high": dict(pos=(-200, 260, -40), yaw=32, pitch=-36, f=720),
}
def office(c, cam="wide"):
    """an open-plan office: grey-blue carpet tiles, a window wall onto a city, ceiling light panels, desks with monitors, a plant, a printer"""
    cam = _cam("office", cam); S = Scene(cam)
    X0, X1, Z0, Z1, HH = -320, 320, -260, 620, 280
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#e8eaec")))
    for i in range(int((X1 - X0) / 50)):
        for j in range(int((Z1 - Z0) / 50)):
            x0, z0 = X0 + i * 50, Z0 + j * 50; col = "#7a8494" if (i + j) % 2 else "#727c8c"
            S.under.append(lambda c_, x0=x0, z0=z0, col=col: _ctile(c_, cam, x0, z0, 50, col))
    S.face([(X0, 0, Z1), (X1, 0, Z1), (X1, HH, Z1), (X0, HH, Z1)], "#8a96a6", key=9e9)
    S.face([(X0, 0, Z0), (X0, 0, Z1), (X0, HH, Z1), (X0, HH, Z0)], "#d8dadc", key=9e9 - 1)
    S.face([(X1, 0, Z0), (X1, 0, Z1), (X1, HH, Z1), (X1, HH, Z0)], "#ccd0d4", key=9e9 - 1)
    S.face([(X0, HH, Z0), (X1, HH, Z0), (X1, HH, Z1), (X0, HH, Z1)], "#eef0f2", key=9e9 - 2)
    wg = S.group(key=9e9 - 3)
    wg[1].append(lambda c_: _city_windows(c_, cam, X0, X1, Z1 - .5, HH))
    for i in range(-2, 3):                                                   # ceiling light panels
        for j in range(5):
            x0 = i * 120 - 30; z0 = -100 + j * 150
            wg[1].append(([(x0, HH - .5, z0), (x0 + 60, HH - .5, z0), (x0 + 60, HH - .5, z0 + 60), (x0, HH - .5, z0 + 60)], "#fbfdff", "#a8acb4", 2.0, 255))
    wg[1].append(lambda c_: _board(c_, cam, X0 + .6, 120, 200, 90))
    for (x0, z0, flip) in ((-260, 120, 0), (60, 120, 0), (-260, 360, 0), (60, 360, 0)):
        _desk(S, cam, x0, z0)
    pg = S.box(250, 300, 0, 104, 520, 580, "#d8dcdf"); pg[1].append(([(254, 90, 519.6), (296, 90, 519.6), (296, 98, 519.6), (254, 98, 519.6)], "#3a4048", None, 0, 255))
    S.groups.append([depth(cam, [(-290, 60, 560)]), [lambda c_: _plant(c_, cam, -290, 560)]])
    S.groups.append([depth(cam, [(280, 60, 300)]), [lambda c_: _cooler(c_, cam, 290, 300)]])
    S.draw(c)
    win = proj(cam, [(X0, 40, Z1), (X1, 40, Z1), (X1, 250, Z1), (X0, 250, Z1)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C("#dfe8f2", 24), BlendMode=skia.BlendMode.kMultiply))
    if win: glow(c, sum(p[0] for p in win) / 4, sum(p[1] for p in win) / 4, 700, "#f4f8ff", 80)
    vignette(c, 60, "#141a24")
    src = (sum(p[0] for p in win) / 4, sum(p[1] for p in win) / 4) if win else (540, 600)
    return dict(cam=cam, light=(0.0, -1.0), rim_dir=(0.0, 1.0), rim_col="#eef4ff", src=src, horizon=cam.horizon())
def _ctile(c, cam, x0, z0, T, col):
    sp = proj(cam, [(x0, 0, z0), (x0 + T, 0, z0), (x0 + T, 0, z0 + T), (x0, 0, z0 + T)])
    if sp: p = poly(sp); c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(C("#646e7e"), 1.2))
def _city_windows(c, cam, X0, X1, Z, HH):
    n = 8; w = (X1 - X0) / n
    for k in range(n):
        x0 = X0 + k * w + 6; x1 = x0 + w - 12
        sp = proj(cam, [(x0, 36, Z), (x1, 36, Z), (x1, 252, Z), (x0, 252, Z)])
        if sp is None: continue
        p = poly(sp); xs = [q[0] for q in sp]; ys = [q[1] for q in sp]
        c.save(); c.clipPath(p, doAntiAlias=True); vgrad(c, (min(xs), min(ys), max(xs), max(ys)), "#a8cce8", "#e8f2f8")
        rnd = random.Random(k + 4); bx0, bx1, by0, by1 = min(xs), max(xs), min(ys), max(ys)
        for b in range(3):
            bx = bx0 + (bx1 - bx0) * (b / 3) - 4; bh = (by1 - by0) * rnd.uniform(.3, .7)
            c.drawRect(skia.Rect.MakeLTRB(bx, by1 - bh, bx + (bx1 - bx0) / 3 + 2, by1), fillp(C(("#8aa2bc", "#9ab0c8", "#7a92ae")[b])))
            for yy in range(int(by1 - bh + 8), int(by1), 14): c.drawLine(bx + 4, yy, bx + (bx1 - bx0) / 3 - 4, yy, strokep(C("#c8d8e8"), 2))
        c.restore(); c.drawPath(p, strokep(C("#4a5462"), 5))
def _board(c, cam, x, y, z, w):
    sp = proj(cam, [(x, y - 35, z - w / 2), (x, y - 35, z + w / 2), (x, y + 35, z + w / 2), (x, y + 35, z - w / 2)])
    if sp: c.drawPath(poly(sp), fillp(C("#fbfbf8"))); c.drawPath(poly(sp), strokep(C("#5a6070"), 3))
    for j, col in enumerate(("#e06050", "#4a8ad0", "#3aa070")):
        a = cam.pt(x + .5, y + 20 - j * 16, z - w / 2 + 10); b = cam.pt(x + .5, y + 20 - j * 16, z + w / 2 - 20 - j * 8)
        if a[0] is not None and b[0] is not None: c.drawLine(a[0], a[1], b[0], b[1], strokep(C(col), max(1.5, a[2] * 2)))
def _desk(S, cam, x0, z0):
    """a two-seat desk: top, legs, a low partition at the back, two monitors (backs to the window), keyboards, a mug"""
    g = S.box(x0, x0 + 200, 72, 76, z0, z0 + 80, "#c8b090", top="#d8c4a4")
    for (lx, lz) in ((x0 + 4, z0 + 4), (x0 + 196, z0 + 4), (x0 + 4, z0 + 76), (x0 + 196, z0 + 76)): S.box(lx - 2, lx + 2, 0, 72, lz - 2, lz + 2, "#6a6e78", group=g)
    S.box(x0, x0 + 200, 76, 118, z0 + 78, z0 + 82, "#5a7896", top="#9aa6b4", group=g)
    for k in (0, 1):
        mx = x0 + 50 + k * 100
        S.box(mx - 3, mx + 3, 76, 92, z0 + 60, z0 + 64, "#3a3e46", group=g)
        S.box(mx - 28, mx + 28, 92, 126, z0 + 60, z0 + 63, "#2a2e36", group=g)
        g[1].append(([(mx - 25, 95, z0 + 59.5), (mx + 25, 95, z0 + 59.5), (mx + 25, 123, z0 + 59.5), (mx - 25, 123, z0 + 59.5)], "#8ac0e8", "#2a2e36", 1.6, 255))
        g[1].append(([(mx - 22, 76.3, z0 + 22), (mx + 22, 76.3, z0 + 22), (mx + 22, 76.3, z0 + 36), (mx - 22, 76.3, z0 + 36)], "#e8eaee", "#7a7e88", 1.4, 255))
def _plant(c, cam, x, z):
    p = cam.pt(x, 0, z)
    if p[0] is None: return
    k = p[2]; sx, sy = p[0], p[1]
    pot = poly([(sx - 16 * k, sy), (sx + 16 * k, sy), (sx + 20 * k, sy - 40 * k), (sx - 20 * k, sy - 40 * k)]); c.drawPath(pot, fillp(C("#e8e4dc"))); c.drawPath(pot, strokep(C(BGINK), max(1.2, 1.4 * k)))
    for a in range(-70, 80, 18):
        L = 60 * k; ex, ey = sx + L * math.sin(math.radians(a)), sy - 40 * k - L * math.cos(math.radians(a)) * .9
        c.drawPath(oval((sx + ex) / 2, (sy - 40 * k + ey) / 2, 9 * k, L * .55, a), fillp(C("#4f7a52"))); c.drawPath(oval((sx + ex) / 2, (sy - 40 * k + ey) / 2, 9 * k, L * .55, a), strokep(C("#2a4a2e"), max(1, k)))
def _cooler(c, cam, x, z):
    p = cam.pt(x, 0, z)
    if p[0] is None: return
    k = p[2]; sx, sy = p[0], p[1]
    b = rect(sx - 16 * k, sy - 100 * k, sx + 16 * k, sy, 3 * k); c.drawPath(b, fillp(C("#e8eaee"))); c.drawPath(b, strokep(C(BGINK), max(1.2, 1.4 * k)))
    bt = smooth([(sx - 14 * k, sy - 100 * k), (sx - 16 * k, sy - 130 * k), (sx - 8 * k, sy - 146 * k), (sx + 8 * k, sy - 146 * k), (sx + 16 * k, sy - 130 * k), (sx + 14 * k, sy - 100 * k)])
    c.drawPath(bt, fillp(C("#8ac8f0", 200))); c.drawPath(bt, strokep(C(BGINK), max(1.2, 1.2 * k)))

# ============================================================ the extra light after the figures (glow at the source, soft vignette)
def light_layer(c, info, a=1.0):
    sx, sy = info.get("src", (540, 600))
    col = info.get("rim_col", "#ffe2b0")
    if sx is not None: glow(c, sx, sy, 520, col, int(60 * a))
    vignette(c, int(50 * a), "#140a14")

PLACES = {"kitchen": kitchen, "study": study, "office": office}
