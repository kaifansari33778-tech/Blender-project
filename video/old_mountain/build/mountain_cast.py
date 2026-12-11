"""mountain_cast.py - THE SHARED CAST FILE of old_mountain (UNLEARN, 'The Three-Year Hill', a Korean folktale). OWNER: Artist A.
B and C import it READ-ONLY (import mountain_cast as MC) and ask A for changes in build/requests_to_A.md. Built on
agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from video/dog_farmer/build/dog_cast.py by the Director on
2026-12-11 (unchanged): Cam, form_m, the ball head and face (draw_face), hair on the ball, beanie, short beard, flat cap, bean, arms,
folds, mottle, knit, fonts (doodle.face, no Windows paths), clouds, Keeper (kept-picture cache keyed on THIS file's hash + depthlight.py +
the caller's own files), sprite_of, put, grade_params / grade_fixed / finish / light_pass (one fixed grade per shot), the source-tag plate,
restore(), grade_clamp() (black point <= .05, gamma .45-2.6), keep_mix() (mix painted colours back inside a mask after the warm grade),
HSPEC and ball().

STATUS: CAST_READY = PASS_READY = ROOM_READY = True (A, 2026-12-11). The API is FROZEN (dog_farmer lesson): additions only, none may
change existing output, every change logged below, because each edit changes this file's hash and re-bakes B's and C's kept pictures.
The cast sheet: ../sheets/cast_sheet.jpg (made by work/A/cast_sheet.py). Requests and A's answers: requests_to_A.md.

CHANGES (newest last):
  Director 2026-12-11  stub: helpers (from dog_cast.py), PAL, SECTION_BG, switches (CHEEKS, HEALTH, AGE, CLOTHES, STAINS_MAX, QUILT,
                       BOY_AGE), the jupan (JUPAN_RODS, jupan_state()), TOPDOWN_LOCK, PASS_CAMS / PASS_TOD, ROOM_CAMS / ROOM_TOD.
  A 2026-12-11         THE CAST (CAST_READY): old_man, boy (+ grown), son, daughter_in_law, granddaughter, villager(kind), modern(kind),
                       person() (the shared body), the hanbok helpers (torso, sleeve, jeogori, sash, stains, manggeon, long_brows,
                       moustache_goatee, old_head, baji_legs, sandal, braid, boy_head, low_bun, black_hair_bun, straw_hat, jige,
                       bottari_*), walking_stick, wristband, jupan (+ bead_clack), quilt, quilt_lump, mat, begae, soban, sandals_pair,
                       laundry, letter, box, prop(name). JUPAN_FALLBACK = True (the 270x480 test: two rods of 12 do not read, the
                       one-rod fallback does). draw_face: eyes 'none' / 'swirl' skip the eyes (swirl_eyes() draws the swirl), mouth 'hum'.
                       Pass (PASS_READY): ground_h / path_x / stone_pos / PASS_SUN, Pass.cam(name) for PASS_CAMS + CAIRN_NEAR,
                       Pass.cam_at(eye, target, f), Pass().render(cam, tod, **opts). Room (ROOM_READY): ROOM / MAT / ROOM_LIGHT,
                       Room.cam(name) for ROOM_CAMS, Room.cam_at, Room().render(cam, tod, door, door_glow, amb, lamp, pool, screen).
                       Answers to B1-B9, C1-C18: requests_to_A.md. Every figure returns anchors incl. mask (the plane's alpha after
                       it: draw each figure on its own plane) and takes head=False (body only).
  A 2026-12-11 11:35   ADDITION: Pass().render(..., pine_green=False): True paints the pine crowns a fresher green with a lighter shade
                       (default False = unchanged output).
  A 2026-12-11 12:25   CHANGE (ordered by the lead, signature unchanged): jupan() REDRAWN. The 12-bead rods read as a ladder at full size.
                       Now 5 rods across the frame, 1 upper bead over a heavy crossbeam + 4 below, fat bicone wood beads (~1/6 of w),
                       counted beads against the beam; years on rods 0-1 (tens, units), months on rods 3-4. The frame is now about
                       .8 w tall (was .36 w): re-check the box against faces and the caption band. New anchor: beam. fallback ignored.
  A 2026-12-11 13:50   ADDITION (lead, MAJ-05): jupan(..., hi=None): hi=(rod, bead) or a list of them draws the count highlight, a pale
                       warm-yellow glow ring round that bead (bead 0 = upper, 1..4 = lower from the beam). Default None = unchanged
                       output. Pair it with bead_clack() ticks for ~6 frames on the frame the count is spoken.

API TO BUILD (A; names fixed by the shot list, ../shotlist_full.json + ../artist_requests.md):
  old_man(p, hx, hy, r, yaw, pitch, spec, L, rd, cheeks='pink', health='well', age='now', clothes='outdoor', stains=0,
          pose=..., arms=[...], stick=None, bundle=False, jupan=None, **hooks) -> anchors (head (hx, hy, r), eyes, chest, hands [(x, y, hr)],
          mask)
       about 70, small, thin, slightly stooped; white ball head, flat face; LONG DROOPING WHITE BROWS past the eye corners, thin white
       goatee and long thin moustache drawn on the face, heavy lids; TWO PINK CHEEK OVALS (fixed design marks, not a reaction tint):
       cheeks in CHEEKS = pink (to 'white' f553) | drained (from the drain on 'white' to the bolt upright) | returned (from 'wide' f3430 on).
       white topknot (sangtu) under a BLACK HORSEHAIR HEADBAND (manggeon): his one hat, never off.
       clothes in CLOTHES = outdoor (off-white hemp baji-jeogori, long ribbon tie, pale grey durumagi, straw sandals, bottari bundle on the
       back, the jupan tucked in the sash, wooden walking stick) | bed (white undergarments, the headband, barefoot) | later (clean white
       jeogori and a grey vest on the porch and at the stone, years later).
       health in HEALTH = well | shaken (walk home) | weak (in bed) | frail (from 'weaker': hollow cheeks, thin neck, sunken eyes, the quilt
       flatter) | strong (from 'wide': chin up, eyes bright). age in AGE = now | later (whiter beard, a little more stooped, same face).
       stains = 0..STAINS_MAX grass stains on the white bed clothes (0 at the trust fall, 1 after the first roll, 2, 3 = green-striped).
       White on white: every white garment gets a warm rim, a cool core shadow and 2-4 fold lines so it never merges with the ball head
       into one flat white (RULEBOOK lesson).
  boy(p, hx, hy, r, yaw, pitch, spec, L, rd, age='boy', pose=..., arms=[...], jupan=None, under_quilt=False) -> anchors
       about 9; ONE LONG BRAID down the back (daenggi-meori) with a small RED RIBBON at its end (his one accent, it flicks on head turns);
       oatmeal jeogori, soft brown vest, baji, straw sandals; big round eyes, one brow lifts higher (thinking). age in BOY_AGE = boy |
       grown (about 25, the braid now a topknot with a headband, same face, on the porch in 47).
  son(...), daughter_in_law(...), granddaughter(...)   straight and sincere, never comic: son about 45, topknot + headband, plain brown
       jeogori; daughter-in-law about 40, low bun (jjok) with a long binyeo pin, dark blue chima, pale apron; granddaughter about 5,
       two pigtails.
  villager(kind, ...)  kind in VILLAGERS = jige_farmer (tall, straw hat, A-frame with firewood) | grandma_a, grandma_b (white chima, buns,
       laundry bats, basket) | peddler (bobusang: wide straw hat with a white cotton tuft each side, pack frame) | child_a, child_b.
  modern(kind, ...)    kind in MODERN = diag_man (about 50, grey cardigan) | diag_woman (about 50, teal rain jacket, trainers) |
       layoff_woman (about 35; outfit 'blouse' | 'apron' = rust apron) | customer. Both diagnosis figures wear the SAME plain white
       hospital wristband and hold the SAME blank folded letter (no writing, no logo).
  jupan(p, x, y, w, ang, L, rd, state=jupan_state(...), second=False) -> anchors (rod ends, bead centres)
       the old man's wooden Korean abacus, NO characters on it. Two rods: the YEARS rod with 12 big dark beads, the MONTHS rod with 12 small
       light beads; a bead pushed UP (toward the top bar) is counted. Readability test FIRST (lead decision 9): the bed and boy frames at
       270x480; if the beads do not read, JUPAN_FALLBACK = True: one rod of 12 big beads at about 45 % of the frame width, months shown
       as the top counted bead slid part-way down (11/12, 10/12 of a step).
  quilt(...) the ibul in warm persimmon orange, padded, soft pattern-free; yo mattress (pale); begae pillow with embroidered round
       end-caps; soban with a porridge bowl (steam on|off); walking stick; bottari; straw sandals; laundry basket and bats; jige.
       the modern props: blank folded letter, cardboard box of desk things (a mug, a plant, a lamp: no logos), the box-as-stall-counter,
       a paper food tray.
  Pass()  ONE 3D layout: the village at the foot (choga houses with low stone walls, the stream with washing stones, onggi jars, the
       persimmon tree, a pair of jangseung at the village entrance), the long grassy slope with the footpath (NEVER a round mound: a pass
       with a path and pines at the ridge), THE ONE GREY STONE a third of the way down in the path, the seonangdang cairn and cloth-tied
       tree at the crest (drawn straight, never in a gag's foreground), layered ridges in haze. The old man's house (thatched, maru porch,
       paper doors, the daetdol step stone) is in it. Pass().cam(name) for name in PASS_CAMS; Pass().render(cam, tod) for tod in PASS_TOD.
  Room()  ONE 3D layout: his ondol room: yellow oiled-paper floor, the hanji sliding door with its lattice (it slides: door=0..1), the
       byeongpung with plain plum branches, the yo, the ibul, the begae, the soban. Room().cam(name) for ROOM_CAMS; render(cam, tod).
  TOPDOWN_LOCK: the one top-down composition shared by Pass FOOT_TOPDOWN (4, 45), Room BED_TOPDOWN (21-23, 58) and C's modern bed (53):
       same lens height, same body position and size, same jupan / letter position. Only the ground, the light and the face change.
No grain anywhere. No readable text in any picture (captions and the three source tags only). No numbers or calendars on screen."""
CAST_READY = True
PASS_READY = True
ROOM_READY = True
import sys, math, os
import numpy as np, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def rotv(v, axis, deg):
    """rotate vector v about axis (Rodrigues)"""
    k = unit(axis); a = math.radians(deg); v = np.asarray(v, float)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))

def hull(pts):
    pts = np.asarray(pts, np.float32)
    h = cv2.convexHull(pts.reshape(-1, 1, 2)).reshape(-1, 2)
    return poly([tuple(map(float, p)) for p in h])

def mask_path(a, x0=0, y0=0, thr=.5):
    """raster alpha -> skia path (outer contours + holes)"""
    m = (a > thr).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for c in cs:
        c = c.reshape(-1, 2)
        if len(c) < 3: continue
        c = cv2.approxPolyDP(c.reshape(-1, 1, 2).astype(np.float32), .6, True).reshape(-1, 2)
        if len(c) < 3: continue
        p.moveTo(float(c[0][0] + x0 + .5), float(c[0][1] + y0 + .5))
        for q in c[1:]: p.lineTo(float(q[0] + x0 + .5), float(q[1] + y0 + .5))
        p.close()
    return p

def full_mask(a):
    """a full-frame alpha as a Mask"""
    return Mask(a.astype(np.float32), 0, 0)

def form_m(pl, m, col, light=(-.5, -.6, .65), shade=None, core=.08, core_soft=1.2, grad=.55, bounce=None, bounce_k=.35,
           rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None, ink=12, ink_col=INK, ao=0.0, ao_r=18,
           ao_col=(.35, .28, .32), R=None, smooth=.22, normals=None, alpha=1.0):
    """depthlight.form() for a Mask (built per pixel). normals: optional (h,w,3) array in the mask's box."""
    if ao:
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normals if normals is not None else D.dome(m, R, smooth)
    L = D.norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(D.C(col), np.float32)
    sh = np.array(D.C(shade) if shade is not None else D.mul(col, (.58, .52, .64)), np.float32)
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:
        e = D.ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    if core is not None:
        hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p_ = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = D.norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a * alpha)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def ink_mask(pl, m, w, col=INK, alpha=1.0):
    p = mask_path(m.a, m.x0, m.y0)
    if not p.isEmpty(): pl.ink(p, w, col, alpha=alpha)

def path_mask(path):
    return rast(path)

def shadow_on(pl, shape, alpha=.6, blur=8, col=(.45, .36, .42)):
    """soft contact / cast shadow multiplied onto what is already painted"""
    pl.multiply(shape, col, alpha=alpha, blur=blur)


# ====================================================================== camera
class Cam:
    """pinhole camera. world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        if roll: r, u = rotv(r, self.fwd, roll), rotv(u, self.fwd, roll)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (float(self.cx + self.f * c[0] / z), float(self.cy - self.f * c[1] / z))
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return float(self.f * r / max(self.depth(P), 1e-3))
    def light(self, Lw):
        """world direction TO the light -> depthlight light (x right, y down, z toward the viewer)"""
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def sdir(self, P, Q):
        """screen direction from P to Q (both world)"""
        a, b = np.array(self.pt(P)), np.array(self.pt(Q)); d = b - a
        return tuple(d / (np.linalg.norm(d) + 1e-9))
    def facing(self, P, n):
        return float(unit(n) @ unit(self.e - np.asarray(P, float)))


# ====================================================================== the crab
def ik2(B, T, a, b, hint):
    B, T = np.asarray(B, float), np.asarray(T, float)
    d = T - B; L = np.linalg.norm(d); dirn = d / (L + 1e-9)
    L = min(max(L, abs(a - b) + 1e-4), a + b - 1e-4)
    T2 = B + dirn * L
    along = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - along * along))
    hv = np.asarray(hint, float); perp = unit(hv - (hv @ dirn) * dirn)
    return B + dirn * along + perp * h, T2

def tube_path(cam, A, B, ra, rb, n=20):
    pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
    sa, sb = cam.rad(A, ra), cam.rad(B, rb)
    pts = [pa + sa * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    pts += [pb + sb * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return hull(pts)

def ellipsoid_path(cam, C, axes, n=14):
    """axes: three world vectors (semi-axes)"""
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            P = C + axes[0] * math.cos(th) + axes[1] * math.sin(th) * math.cos(ph) + axes[2] * math.sin(th) * math.sin(ph)
            pts.append(cam.pt(P))
    return hull(pts)



# ====================================================================== the house head on the ball
def sphere_grid(hx, hy, r, yaw=0.0, pitch=0.0, scale=1.0, pad=4):
    """per-pixel sphere of radius r*scale at (hx,hy). Returns (x0,y0, inside, lon, lat, n(camera, y down)) in a box.
    yaw + turns the face toward screen RIGHT; pitch + tips the face DOWN (we see the crown)."""
    R = r * scale
    x0, y0 = int(math.floor(hx - R - pad)), int(math.floor(hy - R - pad))
    x1, y1 = int(math.ceil(hx + R + pad)), int(math.ceil(hy + R + pad))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = (xx + .5 - hx) / R; v = (yy + .5 - hy) / R
    rr = u * u + v * v
    ins = np.clip((1 - np.sqrt(rr)) * R + .5, 0, 1)
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    X, Y, Z = u, -v, z
    p, a = math.radians(pitch), math.radians(yaw)
    # camera = Rx(p) Ry(a) head  (pitch + tips the face down); invert: pitch first, then yaw
    Yp = Y * math.cos(p) + Z * math.sin(p)
    Zp = -Y * math.sin(p) + Z * math.cos(p)
    Xh = X * math.cos(a) - Zp * math.sin(a)
    Zh = X * math.sin(a) + Zp * math.cos(a)
    lon = np.degrees(np.arctan2(Xh, Zh)); lat = np.degrees(np.arcsin(np.clip(Yp, -1, 1)))
    n = np.dstack([u, v, z]).astype(np.float32)
    return x0, y0, ins.astype(np.float32), lon.astype(np.float32), lat.astype(np.float32), n

def on_ball(hx, hy, r, lon, lat, yaw=0.0, pitch=0.0):
    """head-surface point (lon,lat deg; lon 0 = face centre, + toward the head's left = screen right at yaw 0)
    -> screen (x, y, facing z)"""
    la, lo = math.radians(lat), math.radians(lon)
    X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2

def _check_ball():
    # consistency: a face point projected by on_ball must come back with the same lon/lat from sphere_grid
    hx, hy, r = 200, 200, 100
    for yaw, pitch in [(0, 0), (30, 0), (-40, 15), (60, -20)]:
        x, y, z = on_ball(hx, hy, r, 20, 10, yaw, pitch)
        g = sphere_grid(hx, hy, r, yaw, pitch)
        j, i = int(x - g[0]), int(y - g[1])
        assert abs(g[3][i, j] - 20) < 3 and abs(g[4][i, j] - 10) < 3, (yaw, pitch, g[3][i, j], g[4][i, j])


SKIN, SKIN_SH = "#f4ede6", "#bba7a8"

def region_mask(g, fn, scale_from=None):
    x0, y0, ins, lon, lat, n = g
    a = ins * fn(lon, lat).astype(np.float32)
    return Mask(a, x0, y0)

def head(pl, hx, hy, r, yaw=0.0, pitch=0.0, light=(.5, -.6, .6), rim=RIM, rim_dir=None, ink=12.0, spec=None, skin=SKIN,
         shade=SKIN_SH, ao=.6, under=None, over=None, face=True):
    """the white ball head. spec: dict(eyes=..., brows=..., mouth=..., marks=...). under(pl, g) draws behind the ball
    (hat backs, hair volume behind), over(pl, g) draws on/over it (hair, hats, beards) before the face if face_first False.
    Returns a dict of useful points."""
    spec = spec or {}
    m = form(pl, ellipse(hx, hy, r, r * .985), skin, light=light, shade=shade, core=.2, grad=.75, bounce="#dcb49a",
             bounce_k=.5, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .06), ink=ink, ao=ao, ao_r=max(8, r * .13))
    out = dict(m=m, hx=hx, hy=hy, r=r, yaw=yaw, pitch=pitch)
    if face: draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin)
    return out

def draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin=SKIN):
    hm = rast(ellipse(hx, hy, r - ink * .3, r - ink * .3)).full()
    ex_lon, e_lat = spec.get("eye_lon", 26), spec.get("eye_lat", -2)
    mood = spec.get("eyes", "open")
    iris = spec.get("iris", "#5a3a26")
    look = spec.get("look", (0, 0))
    detailed = r >= 60 and mood not in ("closed", "happy", "squint")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat, yaw, pitch)
        if z < .12 or mood in ("none", "swirl"): continue
        sq = max(.25, z)
        rx, ry = r * .115 * sq ** .8, r * .16
        if mood in ("closed", "happy", "squint"):
            bend = -1 if mood == "happy" else (1 if mood == "closed" else 0)
            pts = [(x - rx * 1.2, y + bend * ry * .25), (x, y - bend * ry * .35), (x + rx * 1.2, y + bend * ry * .25)]
            pl.stroke(pts, max(3, r * .045), max(3, r * .045), INK, clip=hm, taper=(.25, .25))
            continue
        lid = spec.get("lid", .12); tilt = spec.get("tilt", 0)
        # + tilt = inner end down (angry/determined); inner end is toward the face centre
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat, yaw, pitch)
        t_ = tilt * (1 if x < cxs else -1)
        if mood == "wide": rx, ry, lid = rx * 1.12, ry * 1.12, 0
        if detailed:
            D.eye(pl, x, y, rx, ry, iris=iris, look=look, lid=lid, lid_tilt=t_, skin=mix(skin, "#d8c8c4", .25), lw=max(3, r * .035))
        else:
            pl.flat(ellipse(x + look[0] * rx * .2, y, rx * .8, ry * .9), PUPIL, clip=hm)
    # brows
    bmood = spec.get("brows", "calm")
    for sg in ((-1, 1) if bmood != "none" else ()):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat + 20, yaw, pitch)
        if z < .1: continue
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat + 20, yaw, pitch)
        inner = 1 if x < cxs else -1        # +1: inner end is to the right
        w = r * .17 * max(.3, z)
        dy_in = {"calm": 0, "angry": r * .11, "sad": -r * .07, "up": -r * .05, "smug": r * .02, "raised": -r * .09}.get(bmood, 0)
        dy_out = {"raised": -r * .05, "smug": -r * .04}.get(bmood, 0)
        if bmood == "skeptic" and sg == 1: dy_in, dy_out = -r * .08, -r * .05
        if bmood == "skeptic" and sg == -1: dy_in, dy_out = r * .03, 0
        pts = [(x - inner * w, y + dy_out), (x, y - r * .025 + (dy_in + dy_out) * .5), (x + inner * w, y + dy_in)]
        bw = spec.get("brow_w", 1.0)
        pl.stroke(pts, max(3, r * .05) * bw, max(2.5, r * .035) * bw, spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
    # mouth
    mt = spec.get("mouth", "smile")
    mx, my, mz = on_ball(hx, hy, r, spec.get("mouth_lon", 0), spec.get("mouth_lat", -32), yaw, pitch)
    if mz > .05:
        w = r * .2 * max(.35, mz) * spec.get("mouth_w", 1.0)
        lw = max(3, r * .04)
        if mt == "smile":
            pl.stroke([(mx - w, my - r * .03), (mx, my + r * .04), (mx + w, my - r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "smirk":   # knowing: one corner up, tick
            sgn = spec.get("smirk_side", 1)
            pl.stroke([(mx - w, my + r * .0 * sgn), (mx - w * .1, my + r * .035), (mx + w * .9, my - r * .05)][::sgn], lw, lw * .8, INK, clip=hm, taper=(.3, .3))
            tx = mx + sgn * w * .95
            pl.stroke([(tx - sgn * r * .01, my - r * .08), (tx + sgn * r * .02, my - r * .02)], lw * .7, lw * .4, INK, clip=hm, taper=(.1, .5))
        elif mt == "flat":
            pl.stroke([(mx - w * .8, my), (mx + w * .8, my + r * .01)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "purse":   # pursed to blow: a small tight round o with pucker ticks
            pe = ellipse(mx, my, w * .28, r * .05)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .9, INK)
            for sg2 in (-1, 1):
                pl.stroke([(mx + sg2 * w * .42, my - r * .02), (mx + sg2 * w * .58, my)], lw * .6, lw * .3, INK, alpha=.8, clip=hm, taper=(.1, .5))
        elif mt == "hum":   # a small content hum: a little round o
            pe = ellipse(mx, my, w * .22, r * .045)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .8, INK)
        elif mt == "frown":
            pl.stroke([(mx - w * .8, my + r * .03), (mx, my - r * .02), (mx + w * .8, my + r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt in ("open", "talk", "laugh", "o", "grit"):
            hh = {"open": .12, "talk": .09, "laugh": .16, "o": .1, "grit": .085}[mt] * r
            ww = w * {"open": .85, "talk": .8, "laugh": 1.15, "o": .45, "grit": 1.35}[mt]
            if mt == "grit":   # clenched: a wide flat box with rounded ends
                shp = spline([(mx - ww, my - hh * .7), (mx + ww, my - hh * .9), (mx + ww * 1.05, my + hh * .6), (mx - ww * .95, my + hh * .8)], t=.35)
            elif mt == "laugh":
                shp = spline([(mx - ww, my - hh * .3), (mx + ww, my - hh * .3), (mx + ww * .6, my + hh * .55), (mx, my + hh * .8), (mx - ww * .6, my + hh * .55)], t=.7)
            else:
                shp = ellipse(mx, my, ww, hh)
            pl.flat(shp, "#5a2a30", clip=hm)
            sm = rast(shp).full() * hm
            if mt != "grit":
                pl.flat(ellipse(mx + ww * .1, my + hh * .55, ww * .6, hh * .45), "#d98a8a", clip=sm)
            if mt in ("laugh", "grit", "open"):
                pl.flat(poly([(mx - ww, my - hh * 1.2), (mx + ww, my - hh * 1.2), (mx + ww, my - hh * (.35 if mt != "grit" else -.2)), (mx - ww, my - hh * (.35 if mt != "grit" else -.2))]), "#fbf6ee", clip=sm)
            if mt == "grit":
                pl.flat(shp, "#fbf6ee", clip=hm)
                pl.stroke([(mx - ww * .95, my), (mx + ww, my - hh * .1)], lw * .6, lw * .6, INK, clip=sm, taper=(0, 0))
                for t in (-.5, 0, .5):
                    pl.stroke([(mx + ww * t, my - hh * .8), (mx + ww * t, my + hh * .7)], lw * .45, lw * .45, INK, alpha=.8, clip=sm, taper=(0, 0))
            pl.ink(shp, lw, INK)
    # ear on a turned head: shaded skin, an open C rim and an inner fold (never a closed oval: it reads as an eye)
    if spec.get("ears", True):
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 96, -6, yaw, pitch)
            if -.05 < z < .995:
                cxs = on_ball(hx, hy, r, 0, -6, yaw, pitch)[0]; out = 1 if x > cxs else (-1 if x < cxs - 1e-6 else (1 if yaw > 0 else -1))
                ew, eh = r * .13 * (1 - z * .3), r * .2
                ex_ = x + out * ew * .2
                pl.flat(ellipse(ex_, y, ew, eh), mix(skin, "#c8b0ac", .35))
                pl.stroke([(ex_ - out * ew * .2, y - eh * .95), (ex_ + out * ew * 1.0, y - eh * .3), (ex_ + out * ew * .7, y + eh * .7), (ex_ - out * ew * .1, y + eh * .95)],
                          max(3, r * .035), max(2, r * .025), INK, taper=(.2, .3))
                pl.stroke([(ex_ + out * ew * .1, y - eh * .4), (ex_ + out * ew * .45, y), (ex_ + out * ew * .1, y + eh * .35)], max(2, r * .022), 1.5, "#8a6a6a", alpha=.8, taper=(.3, .3))
    # marks: blush, sweat, wrinkles, crow's feet
    marks = spec.get("marks", ())
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 40, -20, yaw, pitch)
        if "blush" in marks and z > .2:
            pl.flat(ellipse(x, y, r * .1 * z, r * .055), "#e8a39a", alpha=.55, clip=hm, blur=r * .02)
        x, y, z = on_ball(hx, hy, r, sg * (ex_lon + 21), e_lat + 1, yaw, pitch)
        if "crow" in marks and z > .15:
            cxs = on_ball(hx, hy, r, 0, 0, yaw, pitch)[0]; out = 1 if x > cxs else -1
            for k in (-1, 0, 1):
                pl.stroke([(x, y + k * r * .045), (x + out * r * .07 * z, y + k * r * .07)], max(2, r * .022), 1, "#7a6670", alpha=.8, clip=hm, taper=(0, .6))
        x, y, z = on_ball(hx, hy, r, sg * 36, -12, yaw, pitch)
        if "cheekline" in marks and z > .2:
            pl.stroke([(x, y - r * .06), (x + sg * r * .015, y + r * .06)], max(2, r * .022), 1, "#8a7680", alpha=.6, clip=hm, taper=(.3, .5))
    if "sweat" in marks:
        x, y, z = on_ball(hx, hy, r, spec.get("sweat_lon", 55), 35, yaw, pitch)
        dr = r * .07
        drop = spline([(x, y - dr * 2.2), (x + dr, y), (x, y + dr), (x - dr, y)], t=.8)
        pl.flat(drop, "#bfe2f0"); pl.flat(ellipse(x - dr * .3, y - dr * .1, dr * .25, dr * .4), "#ffffff", alpha=.9); pl.ink(drop, max(2, r * .025), "#2a4a5a")
    if "forehead" in marks:
        for k in range(2):
            pts = [on_ball(hx, hy, r, l, 34 + k * 7, yaw, pitch)[:2] for l in (-22, 0, 22)]
            pl.stroke(pts, max(2, r * .022), max(2, r * .022), "#8a7680", alpha=.6, clip=hm, taper=(.3, .3))


# ---------------------------------------------------------------- hair, hats, beards on the ball
def hair_region(hl_front=34, hl_side=8, hl_back=-48, temple=12, part=None):
    """hairline latitude as a function of lon (deg). returns fn(lon, lat)->mask"""
    def fn(lon, lat):
        a = np.abs(lon)
        hl = np.where(a < 40, hl_front - (hl_front - temple) * (a / 40) ** 2,
             np.where(a < 100, temple + (hl_side - temple) * (a - 40) / 60, hl_side + (hl_back - hl_side) * np.clip((a - 100) / 60, 0, 1)))
        return D.smoothstep(-1.5, 1.5, lat - hl)
    return fn

def paint_hair(pl, hx, hy, r, yaw, pitch, col, fn, light, rim=RIM, rim_dir=None, ink=12, vol=1.07, quiff=None, locks=6,
               seed=0, shade=None):
    """hair as a volume over the ball: the region fn on a sphere of radius r*vol, with a soft dome, shadow shape,
    a light streak and tapered locks."""
    g = sphere_grid(hx, hy, r, yaw, pitch, vol)
    m = region_mask(g, fn)
    if quiff is not None:   # a lock rising above the brow, drawn as an extra shape unioned in
        qx, qy, qz = on_ball(hx, hy, r * vol, quiff[0], quiff[1], yaw, pitch)
        q = rast(spline([(qx - r * .35, qy + r * .12), (qx - r * .2, qy - r * .2), (qx + r * .15, qy - r * .28), (qx + r * .42, qy - r * .1), (qx + r * .25, qy + r * .12)], t=.8))
        a = m.a.copy(); qq = q.crop_of(np.zeros((H, W), np.float32)) * 0
        full = np.maximum(m.full(), q.full())
        ys, xs = np.nonzero(full > .01)
        x0, y0 = max(0, xs.min() - 4), max(0, ys.min() - 4)
        m = Mask(full[y0:ys.max() + 5, x0:xs.max() + 5].copy(), x0, y0)
    sh = shade or mix(col, "#1a1020", .5)
    form_m(pl, m, col, light=light, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05), spec=(.25, 18),
           ink=ink, R=r * .35, smooth=.3)
    mm = m.full(); r_ = np.random.default_rng(seed)
    for i in range(locks):
        lo = r_.uniform(-80, 80); la = r_.uniform(30, 70)
        p0 = on_ball(hx, hy, r * vol, lo, la + 12, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + r_.uniform(-12, 12), la - 18, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], ((p0[0] + p1[0]) / 2 + r * .03, (p0[1] + p1[1]) / 2), p1[:2]], r * .035, 1.2, mix(col, "#120a14", .55), alpha=.7, clip=mm, taper=(.2, .6))
    for i in range(max(2, locks // 3)):
        lo = r_.uniform(-50, 30); p0 = on_ball(hx, hy, r * vol, lo, 62, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + 18, 44, yaw, pitch)
        if p0[2] > .2:
            pl.stroke([p0[:2], p1[:2]], r * .05, 1.5, mix(col, "#ffe6c8", .45), alpha=.55, clip=mm, taper=(.3, .6))
    return m

def beanie(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12, cuff_lo=26, cuff_hi=46, seed=0):
    """knitted watch cap: a ribbed folded cuff and a soft crown, sitting a little proud of the ball"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08)
    crown = region_mask(g, lambda lo, la: D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo))))
    # crown bulge: a little higher than the ball
    form_m(pl, crown, mix(col, "#ffffff", .04), light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim,
           rim_dir=rim_dir, rim_px=max(4, r * .05), ink=ink, R=r * .45, smooth=.35)
    cm = crown.full()
    for lo in range(-170, 180, 14):   # knit ribs on the crown converge to the top
        pts = [on_ball(hx, hy, r * 1.08, lo, la, yaw, pitch) for la in (cuff_hi + 2, 70, 86)]
        if pts[0][2] < .05: continue
        pl.stroke([p[:2] for p in pts], max(2, r * .03), 1, mix(col, "#0a0610", .55), alpha=.45, clip=cm, taper=(0, .7))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.12)
    cuff = region_mask(g2, lambda lo, la: D.smoothstep(cuff_lo - 1.5, cuff_lo + 1.5, la + 1.5 * np.cos(np.radians(lo))) *
                       (1 - D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo)))))
    form_m(pl, cuff, col, light=light, shade=mix(col, "#140c18", .5), core=.1, grad=.8, rim=rim, rim_dir=rim_dir,
           rim_px=max(4, r * .05), ink=ink, R=r * .12, smooth=.3)
    km = cuff.full()
    for lo in range(-176, 180, 8):    # vertical ribs on the cuff
        a = on_ball(hx, hy, r * 1.12, lo, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo, cuff_hi - 1, yaw, pitch)
        if a[2] < .05: continue
        pl.stroke([a[:2], b[:2]], max(2, r * .022), max(2, r * .022), mix(col, "#0a0610", .55), alpha=.55, clip=km, taper=(0, 0))
        a = on_ball(hx, hy, r * 1.12, lo + 4, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo + 4, cuff_hi - 1, yaw, pitch)
        pl.stroke([a[:2], b[:2]], max(1.5, r * .015), 1, mix(col, "#fff0d8", .35), alpha=.35, clip=km, taper=(0, 0))
    # brim shadow on the brow
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(cuff_lo - 9, cuff_lo - 3, la) * (np.abs(lo) < 100))
    pl.multiply(sh, (.62, .55, .62), alpha=.7, blur=2)
    return cuff

def short_beard(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=10, top=-40, moustache=True, seed=0, mcol=None):
    """trimmed beard on the jaw and chin, rising to sideburns at the ears; the mouth stays on bare skin above it.
    White beards on a white head need a grey body, ink and strands (army lesson)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.035)
    def fn(lo, la):
        a = np.abs(lo)
        lim = np.minimum(top + 30 * (a / 72) ** 2, -8)
        lim = np.where(a > 78, -8 - (a - 78) * 2.6, lim)      # the jaw line curves back down under the ear
        # scalloped lower edge is the ball's own edge; small wavy top
        lim = lim + 1.8 * np.sin(np.radians(lo) * 9)
        return (D.smoothstep(lim + 1.5, lim - 1.5, la) * D.smoothstep(104, 96, a)).astype(np.float32)
    m = region_mask(g, fn) if top > -90 else None          # top <= -90: moustache only
    if m is not None and m.a.max() < .1: m = None
    if m is None:
        top = -200
    else:
      form_m(pl, m, col, light=light, shade=mix(col, "#3a3040", .42), core=.12, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(3, r * .04),
           ink=ink, R=r * .18)
    mm = m.full() if m is not None else None; r_ = np.random.default_rng(seed)
    for i in range(26 if m is not None else 0):
        lo = r_.uniform(-88, 88); la = r_.uniform(-80, top + 30 * (abs(lo) / 72) ** 2 - 4)
        p0 = on_ball(hx, hy, r * 1.035, lo, la + 7, yaw, pitch); p1 = on_ball(hx, hy, r * 1.035, lo * .93, la - 9, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], p1[:2]], max(2, r * .022), 1, mix(col, "#3a3040", .6), alpha=.6, clip=mm, taper=(.2, .6))
    if moustache:
        mc = mcol or mix(col, "#ffffff", .08)
        for sg in (-1, 1):
            pts = [on_ball(hx, hy, r * 1.04, sg * l, la, yaw, pitch) for l, la in ((1, -22), (12, -21), (24, -25), (32, -32), (26, -33), (13, -28), (1, -27))]
            if min(p[2] for p in pts) < .05: continue
            shp = spline([p[:2] for p in pts], t=.8)
            form(pl, shp, mc, light=light, shade=mix(col, "#3a3040", .42), core=.15, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .8, R=r * .05)
    return m

def flat_cap(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    """newsboy cap: crown on the top of the ball + a short peak toward the face"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la + 10 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    cm = crown.full()
    for lo in (-60, -20, 20, 60):
        pts = [on_ball(hx, hy, r * 1.06, lo, la, yaw, pitch) for la in (40, 60, 80)]
        if pts[0][2] > .05: pl.stroke([p[:2] for p in pts], max(2, r * .025), 1, mix(col, "#0a0610", .5), alpha=.5, clip=cm, taper=(0, .5))
    # peak
    pts = [on_ball(hx, hy, r * 1.08, l, 36, yaw, pitch) for l in range(-55, 56, 10)]
    tip = [on_ball(hx, hy, r * 1.36, l * .82, 19, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .08), light=light, shade=mix(col, "#0a0610", .45), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .6, R=r * .08)
        sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(22, 30, la) * (np.abs(lo) < 70))
        pl.multiply(sh, (.6, .52, .6), alpha=.65, blur=3)

def cap_backwards(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(30, 34, la + 6 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    b = on_ball(hx, hy, r * 1.06, 0, 92, yaw, pitch)
    pl.flat(ellipse(b[0], b[1], r * .06, r * .04), mix(col, "#000000", .3))
    # strap opening at the front (cap turned back): small arch
    a = on_ball(hx, hy, r * 1.06, 0, 36, yaw, pitch)
    if a[2] > .1:
        pl.flat(spline([(a[0] - r * .12, a[1] + 2), (a[0], a[1] - r * .1), (a[0] + r * .12, a[1] + 2)], t=.8), mix(SKIN, "#c8b0a8", .3))


# ====================================================================== bodies
def bean(pl, cx, top, w, h, yaw, col, light, rim=RIM, rim_dir=None, ink=12, belly=1.0, shoulder=.72, depth=.8, R=None):
    """the house pear/bean torso seen at a yaw. top = shoulder line y, h = height to the hem, w = belly half-width.
    returns (path, dict of anchor points)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    for t in np.linspace(0, 1, 14):
        # front half-width and depth along the height: narrow shoulders, belly widest at .7
        wf = w * (shoulder + (belly - shoulder) * math.sin(min(1, t / .72) * math.pi / 2)) * (1 - .06 * max(0, t - .85) / .15)
        wd = wf * depth
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        bulge = (wd * .18 * math.sin(t * math.pi) ** 2) * math.sin(a)
        y = top + h * t
        pts_l.append((cx + bulge - hw, y)); pts_r.append((cx + bulge + hw, y))
    tp = top - w * .12
    shp = spline([(cx, tp)] + pts_r + [(cx + (pts_r[-1][0] - cx) * .6, top + h + w * .05)] + [(cx + (pts_l[-1][0] - cx) * .6, top + h + w * .05)] + pts_l[::-1], t=.85)
    return shp, dict(sh_l=pts_l[1], sh_r=pts_r[1], hip_l=pts_l[-1], hip_r=pts_r[-1], mid=(cx + w * math.sin(a) * depth, top + h * .5))

def arm(pl, sh, hand, col, light, hr, rim=RIM, rim_dir=None, ink=12, w=None, bend=.18, roll=None, skin=SKIN, cuff=None,
        sleeve_end=1.0, hand_col=None):
    """the arm as ONE silhouette: sleeve tube from the shoulder, bending smoothly, and the ball hand.
    roll: fraction along the arm where a rolled sleeve ends (bare white forearm after it). hr: hand radius."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (L + 1e-9)
    el = sh + d * .5 + nrm * L * bend
    w = w or hr * 1.25
    pts = [tuple(sh), tuple(el), tuple(hand)]
    sp = D.sample_spline(pts, 30)
    cloth_to = roll if roll is not None else sleeve_end
    k = max(2, int(len(sp) * cloth_to))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp if len(cp) > 2 else pts[:2], w * 2, w * 1.7, taper=(0, 0))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    if roll is not None:
        fp = [(x, y) for x, y, _, _ in sp[k - 2:]]
        forearm = D.taper_poly(fp, w * 1.45, w * 1.2, taper=(0, 0))
        skin_shape = D.path_union(forearm, ball)
        form(pl, skin_shape, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=hr)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=w)
        # the roll: a fat band
        x, y, tx, ty = sp[k - 1]
        nx, ny = -ty, tx
        band = D.taper_poly([(x - nx * w * 1.1 - tx * 4, y - ny * w * 1.1 - ty * 4), (x + tx * 3, y + ty * 3), (x + nx * w * 1.1 - tx * 4, y + ny * w * 1.1 - ty * 4)], w * .75, w * .75, taper=(.1, .1))
        form(pl, band, mix(col, "#ffffff", .1), light=light, shade=mix(col, "#140c18", .45), core=.12, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink * .8, R=w * .3)
    else:
        shp = D.path_union(sleeve, ball)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=0, R=w)
        form(pl, ball, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=0, R=hr)
        pl.ink(shp, ink)
        # sleeve mouth line where the hand comes out
        x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
        pl.stroke([(x - nx * w * .95, y - ny * w * .95), (x + tx * w * .15, y + ty * w * .15), (x + nx * w * .95, y + ny * w * .95)], ink * .5, ink * .5, INK, taper=(.1, .1))
    # elbow crease on the inside of the bend
    if bend and abs(bend) > .05:
        x, y, tx, ty = sp[len(sp) // 2]; nx, ny = -ty, tx
        sgn = 1 if bend > 0 else -1
        bx, by = x + nx * w * .9 * sgn, y + ny * w * .9 * sgn
        pl.stroke([(bx, by), (bx - nx * sgn * w * .5 - tx * w * .3, by - ny * sgn * w * .5 - ty * w * .3)], ink * .55, 1, INK, alpha=.85, taper=(0, .6))
    return el

def folds(pl, clip, lines, w=30, dark="#000000", lit="#ffffff", a=.5, blur=8, light2=(1, -1)):
    """cloth folds: a dark multiply trough plus a lit ridge offset toward the light"""
    for pts in lines:
        pl.stroke(pts, w * .25, w, dark, alpha=a, blur=blur, clip=clip, taper=(.4, .3))
        lx, ly = light2; n = math.hypot(lx, ly)
        pl.stroke([(x + lx / n * w * .45, y + ly / n * w * .45) for x, y in pts], w * .12, w * .45, lit, alpha=a * .6, blur=blur * .8, clip=clip, taper=(.4, .4))

def mottle(pl, clip, box, col, n=10, r=(30, 90), a=.18, seed=0):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, rr = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(*r)
        pl.multiply(ellipse(x, y, rr, rr * r_.uniform(.5, 1)), D.C(col), alpha=a, blur=rr * .5, clip=clip)

def knit(pl, clip, box, col, step=26, a=.22):
    """cable-knit sweater texture: soft vertical cable chevrons"""
    x0, y0, x1, y1 = box
    for x in np.arange(x0, x1, step * 2):
        for y in np.arange(y0, y1, step):
            pl.stroke([(x - step * .4, y), (x, y + step * .55), (x + step * .4, y)], step * .22, step * .22, col, alpha=a, clip=clip, taper=(.2, .2))



# ====================================================================== lettering
_FONTS = {}
def font(size, name="ARLRDBD.TTF"):
    k = (name, size)
    if k not in _FONTS:
        if name.lower().endswith((".ttf", ".otf")):        # a font file from the kit's font folder (the caption font)
            import doodle; tf = doodle.face(name)
        else:
            tf = skia.Typeface(name) or skia.Typeface("Segoe UI")
        _FONTS[k] = skia.Font(tf, size)
    return _FONTS[k]

CAPTION_FONT = "ARLRDBD.TTF"      # the caption font of the army build (doodle.CAPTION_FONT)
def speech_line(img, text, x, y, size=58, col=(1, 1, 1), edge=9, anchor="center", name=CAPTION_FONT):
    """the spoken line beside the speaker: heavy caps, solid dark edge, soft glow. Drawn on the finished frame (RGB float)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(size, name)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        wdt = f.measureText(ln)
        xx = x - wdt / 2 if anchor == "center" else (x if anchor == "left" else x - wdt)
        yy = y + i * size * 1.08
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
        c.drawTextBlob(blob, xx, yy, p)
    a = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3:4]; rgb = a[..., :3]
    return rgb + img * (1 - al)


# ====================================================================== the bucket from inside (ray cast)


def Lstar(img):
    lab = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    return lab[..., 0].astype(np.float32) * 100 / 255

def grade18(img, median=34.0, p5=3.0, keep_white=.985):
    """measured on lookdev shot 18: L p5 ~2.4, median ~32, p95 ~94. Black point first, then one gamma that puts the median
    at the target; pure highlights stay (sun, glints)."""
    L = Lstar(img)
    b = np.percentile(img.max(axis=2), 1.0) * .9
    x = np.clip((img - b) / (1 - b), 0, 1)
    for _ in range(3):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3))
        g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        if abs(np.median(Lstar(x)) - median) < 1.5: break
    return x


# ------------------------------------------------------------------ clouds (shot-18 recipe, better)
def _c3(c): return np.array(D.C(c) if hasattr(D, "C") else D.hex2rgb(c), np.float32)

def cloud2(pl, cx, cy, w, h, sun, base="#a87088", lit="#ffd6a2", shade="#7e5a78", rim="#fff0cc", seed=0, n=16,
           soft=5.0, alpha=1.0, rim_k=1.0, flat_base=True):
    """a cloud bank shaded as ONE form (shot-18 recipe): union of lumps -> soft height field (distance, blurred) ->
    normals; diffuse toward the sun as a soft gradient over a firmer core, a back-light rim on the edge facing the sun,
    muted toward the base colour, soft feathered edge, flat feathered base, no ink. sun = (x, y) on screen."""
    rng = np.random.default_rng(seed)
    x0, x1 = int(max(0, cx - w / 2 - h)), int(min(W, cx + w / 2 + h))
    y0, y1 = int(max(0, cy - h * 1.6)), int(min(H, cy + h * .5))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n):
        u = rng.random()
        r = h * (.3 + .6 * math.sin(u * math.pi)) * rng.uniform(.6, 1.1)
        x = cx - w / 2 + w * (.04 + .92 * u); y = cy - r * rng.uniform(.15, .45)
        m = np.maximum(m, (((xx - x) / (r * 1.25)) ** 2 + ((yy - y) / (r * .8)) ** 2 < 1).astype(np.float32))
    m8 = (m > .5).astype(np.uint8)
    dist = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(np.clip(dist / (h * .55), 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(2, h * .12))
    gy, gx = np.gradient(hgt)
    k = h * .5
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nn, ny / nn, nz / nn
    sx, sy = sun[0] - cx, sun[1] - (cy - h * .3); sl = math.hypot(sx, sy) + 1e-6; sx, sy = sx / sl, sy / sl
    ndl = nx * sx * .9 + ny * sy * .9 + nz * .25
    t = D.smoothstep(-.1, .55, ndl) * .75 + D.smoothstep(.08, .16, ndl) * .25
    # the side toward the sun also gets lighter overall (the bank's own gradient)
    side = np.clip(((xx - cx) * sx + (yy - cy) * sy) / (w * .5 + 1) * .5 + .5, 0, 1)
    t = np.clip(t * .8 + side * .3, 0, 1)
    cb, cl, cs, cr = _c3(base), _c3(lit), _c3(shade), _c3(rim)
    col = cs * (1 - t[..., None]) + cl * t[..., None]
    col = col * .72 + cb * .28
    a = cv2.GaussianBlur(m, (0, 0), soft)
    edge = np.clip(a * (1 - cv2.GaussianBlur(m, (0, 0), soft * .5) ** 4) * 2.5, 0, 1)    # thin band at the silhouette
    face = np.clip(-(gx * sx + gy * sy) * h * .8, 0, 1)                                     # ...on the sun side
    if flat_base:
        fb = D.smoothstep(cy + h * .3, cy - h * .1, yy); a = a * fb
        edge = edge * D.smoothstep(cy + h * .05, cy - h * .25, yy)
    col = col + cr * (edge * face * .55 * rim_k)[..., None]
    a = a * alpha
    pl.rgb[y0:y1, x0:x1] = col * a[..., None] + pl.rgb[y0:y1, x0:x1] * (1 - a[..., None])
    pl.a[y0:y1, x0:x1] = a + pl.a[y0:y1, x0:x1] * (1 - a)


def cloud_sky(pl, sun, bands, seed=0, tint=1.0):
    """a sky of layered banks like shot 18: bands = [(cy, h, count, base, lit, shade)] far (high, small) to near."""
    rng = np.random.default_rng(seed)
    for bi, (cy, h, count, base, lit, shade) in enumerate(bands):
        for k in range(count):
            w = rng.uniform(4, 9) * h
            cx = rng.uniform(-60, W + 60)
            if abs(cx - sun[0]) < h * 1.2 and abs(cy - sun[1]) < h * 2: cx += h * 3     # keep the sun disc clear
            cloud2(pl, cx, cy + rng.uniform(-h * .4, h * .4), w, h * rng.uniform(.75, 1.2), sun, base, lit, shade,
                   seed=seed * 100 + bi * 10 + k, n=int(10 + w / h * 2))

# ============================================================================================================================
# ====================================================================== GENIUS CAST (Artist A)
# ============================================================================================================================
import hashlib, inspect, glob, json

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK_W = (0.22, 0.16, 0.17)           # warm ink for characters (crab lesson: never near-black after the grade)




# ====================================================================== kept pictures (each artist passes its own folder)
def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    stack = list(fn.__code__.co_consts)
    while stack:
        k = stack.pop()
        if inspect.iscode(k): names += list(k.co_names); stack += list(k.co_consts)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod and o not in seen:
            seen.add(o)
            try: src += inspect.getsource(o)
            except Exception: pass
    return src

def _filehash(*paths):
    h = hashlib.sha1()
    for f in paths:
        if os.path.exists(f): h.update(open(f, "rb").read())
    return h.hexdigest()[:10]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

class Keeper:
    """kept(name, fn, *extra): fn() -> rgb (H,W,3) or (rgb, alpha) [or a smaller array: (rgb, alpha, (x0, y0))];
    kept as a premultiplied skia image in memory and as PNG in `folder`, keyed on fn's source (deep, same module),
    mountain_cast.py, depthlight.py, any `files` and `extra`. Returns (image, (x0, y0)).
    THE CAST-HASH BAKE KEY (fish lesson): the key holds the hash of THIS shared cast file (and depthlight.py), so every edit A makes to
    mountain_cast.py re-bakes every kept picture of every artist. B and C pass files=[their own cast/helper files] so their own edits re-bake
    too. Never key on modification times (a copy keeps stale bakes)."""
    def __init__(self, folder, version="1", files=()):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__, *files) + version
    def kept(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        if key in self.mem: return self.mem[key]
        path = os.path.join(self.folder, "%s__%s.png" % (name, key)); meta = path[:-4] + ".json"
        item = None
        if os.path.exists(path):
            try:
                img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
                xy = tuple(json.load(open(meta))) if os.path.exists(meta) else (0, 0)
                item = (img, xy)
            except Exception: item = None
        if item is None:
            r = fn()
            if isinstance(r, tuple):
                rgb, a = r[0], r[1]; xy = tuple(int(v) for v in r[2]) if len(r) > 2 else (0, 0)
            else: rgb, a, xy = r, None, (0, 0)
            img = to_skia(rgb, a)
            for old in glob.glob(os.path.join(self.folder, "%s__*.png" % name)) + glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp.png" % os.getpid(); img.save(tmp, skia.kPNG); os.replace(tmp, path)
            json.dump(list(xy), open(meta, "w"))
            item = (img, xy)
        self.mem[key] = item
        return item
    def json(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        k2 = ("json", key)
        if k2 in self.mem: return self.mem[k2]
        path = os.path.join(self.folder, "%s__%s.json" % (name, key))
        if os.path.exists(path): v = json.load(open(path))
        else:
            v = fn()
            for old in glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp" % os.getpid(); json.dump(v, open(tmp, "w")); os.replace(tmp, path)
        self.mem[k2] = v; return v


def sprite_of(rgb, a, pad=4):
    """trim a full-frame picture to its alpha box -> (rgb, a, (x0, y0)) for Keeper.kept"""
    ys, xs = np.nonzero(a > .003)
    if not len(xs): return np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgb[y0:y1, x0:x1], a[y0:y1, x0:x1], (x0, y0)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    """draw a kept item at its offset (+dx, dy), optionally scaled / turned about a screen point"""
    img, (x0, y0) = item
    if alpha <= .002: return
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None)
    c.restore()


# ====================================================================== the finish: the shot-18 light pass + one fixed grade
def grade_params(img, median=36.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [min(b, .05), float(min(max(g_tot, .75), 1.8))]     # never crush: a tone fit, not a re-light

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: pull the shadows warm (crab lesson: the fit alone leaves them blue-violet)"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .25, -.15], np.float32) * .5, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x, y, r, col, k[, falloff])], core=[(x, y, r, col, k)] (masked by occl), rays=dict(src, mask, k, length, tint),
    haze=[(y0, y1, col, k)], motes=dict(box, n, seed, col), bloom=(thr, k, tint), vig=k, sat=s, pools=[(x, y, rx, ry, col, k)])"""
    occl = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("core", ()):
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .85 * occl[..., None])
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occl)
        img = D.rays(img, rs["src"], m, k=rs.get("k", .45), length=rs.get("length", .7), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 50)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.4)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * mo.get("k", .7)
    bl = L.get("bloom", (.8, .35, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .16), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return np.clip(img, 0, 1)

def finish(img, L, prm, occl=None, chroma=.9):
    """light pass, the shot's FIXED grade prm (grade_params of its reference state), warm darks, less chroma, soften"""
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)


# ====================================================================== shading helpers
def form_alb(pl, m, alb, light=(-.5, -.6, .65), shade_mul=(.56, .5, .66), core=.08, core_soft=1.2, grad=.6, rim=None, rim_k=1.0,
             rim_dir=None, rim_px=10, ink=12, ink_col=INK_W, R=None, smooth=.22, normals=None, bounce=None, bounce_k=.3, spec=None):
    """form_m with a PER-PIXEL albedo (alb: (h, w, 3) in the mask's box): markings, stripes and patches shade with the form"""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * 0.32 + grad * 0.5 * s)
    hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
    shadow = alb * np.array(shade_mul, np.float32) * (0.85 + 0.25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (np.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
    out = shadow * (1 - hard) + lit * hard
    if spec is not None:
        k, p_ = spec
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def mask_of(shape, pad=8):
    return rast(shape, pad=pad)

def union_mask(shapes, pad=8):
    return rast(D.path_union(*shapes), pad=pad)

def alb_of(m, base):
    """an albedo canvas (Plane) for a mask: filled with base; paint markings on it, then form_alb(pl, m, alb_crop(m, plane))"""
    a = Plane(); a.rgb[:] = D.C(base); a.a[:] = 1; return a

def alb_crop(m, aplane):
    return m.crop_of(aplane.rgb)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); q.ink_k = pl.ink_k; return q

def unroll_light(L, ang):
    a = math.radians(-ang); x, y = L[0] * math.cos(a) - L[1] * math.sin(a), L[0] * math.sin(a) + L[1] * math.cos(a)
    return (x, y, L[2])

def over(dst, src):
    """composite Plane src over Plane dst (premultiplied)"""
    a = src.a[..., None]
    dst.rgb[:] = src.rgb + dst.rgb * (1 - a); dst.a[:] = src.a + dst.a * (1 - src.a)
    return dst

def contact(pl, x, y, rx, ry, alpha=.75, blur=10, col=(.38, .28, .32)):
    """a soft contact shadow multiplied into what is already painted in this plane"""
    pl.multiply(ellipse(x, y, rx, ry), col, alpha=alpha, blur=blur)

def _rx(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c])
def _ry(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def _rz(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]])

def head_pt(hx, hy, r, X, Y, Z, yaw, pitch):
    """a head-local point (X toward the head's LEFT = screen right at yaw 0, Y up, Z out of the face; units of r) -> screen x, y, z"""
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2


# ============================================================================================================================

# ====================================================================== the source-tag plate (screen-fixed)
_TAGS = {}
def _tag_img(text, cap=38):
    k = (text, cap)
    if k in _TAGS: return _TAGS[k]
    f = font(cap / .72)
    tw = f.measureText(text)
    w, h = int(tw + 64), int(cap * 1.7)
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + h / 2 + cap / 2, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    _TAGS[k] = sf.makeImageSnapshot()
    return _TAGS[k]

def source_tag(c, text, p=1.0, x=80, y=236, cap=38):
    """the source plate: cream text (cap 38 px) on a dark rounded plate; its left edge at x, its middle at y. p: 0..1 slide-in
    progress from the left edge (eased here), >= 1 resting. Draw it OUTSIDE scenelib.camera (screen-fixed)."""
    if p <= 0: return
    img = _tag_img(text, cap)
    t = min(1.0, p); t = 1 - (1 - t) ** 3
    dx = -(img.width() + x) * (1 - t)
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)


# ====================================================================== restore saturation inside a character after the grade
def restore(img, mask, sat=1.6, val=1.0):
    """give a region (alpha mask, full frame) its saturation back after the grade (the crow's blue-violet sheen, the boy's red cap)"""
    hsv = cv2.cvtColor(np.clip(img, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    m = np.clip(mask, 0, 1).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (sat - 1) * m), 0, 1)
    if val != 1.0: hsv[..., 2] = np.clip(hsv[..., 2] * (1 + (val - 1) * m), 0, 1)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


# ====================================================================== Director additions (crow_resentment lessons)
def grade_clamp(prm):
    """one fixed grade per shot, clamped (crow lesson): black point <= .05, gamma .45-2.6. Use on grade_params() before grade_fixed()."""
    b, g = prm[0], prm[1]
    return [min(float(b), .05), float(min(max(g, .45), 2.6))]

def keep_mix(img, painted, mask, keep=.8, blur=1.5, prm=None):
    """after the warm light pass and grade: mix the character's PAINTED colours (the raw composed layers, under the same fixed grade prm,
    WITHOUT the warm light pass / warm darks) back in inside its mask, so dark or warm objects (the assistants' black uniforms, the dog,
    the mustard hoodie, the kraft notebook, the black elastic) never go brown. keep .7-.85; only where nothing covers the character."""
    true = painted if prm is None else D.soften(grade_fixed(np.clip(painted, 0, 1), prm), .3, 1.0)
    am = cv2.GaussianBlur(np.clip(mask, 0, 1).astype(np.float32), (0, 0), blur)[..., None] * keep
    return np.clip(img * (1 - am) + true * am, 0, 1)



# ====================================================================== the shared palette (Director; A refines the values, never by eye per shot)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.
PAL = dict(
    # the old man
    hanbok_white="#f1ece2", hanbok_shade="#b9b4b8", hanbok_fold="#8f8a96", durumagi="#c9c8c4", headband="#1d1a1f", topknot="#eeeae6",
    brow_white="#f6f3ee", beard_white="#efebe6", cheek_pink="#f2a6a6", stick="#7a5634", sandal="#c9a96a", bottari="#6e7f9a",
    grass_stain="#6f8f3e",
    # the boy
    boy_jacket="#d9c9a8", boy_vest="#8a6646", boy_pants="#cfc3ac", braid="#2a2226", ribbon_red="#c23a32",
    # family
    son_jacket="#7a5a3e", dil_skirt="#2e3f66", dil_apron="#e6dcc8", girl_jacket="#e8c8c0",
    # villagers
    straw_hat="#c8a860", jige_wood="#7a5a38", tuft_white="#f6f4ee", laundry_white="#eceae4",
    # the jupan and the room props
    jupan_wood="#6a4626", jupan_frame="#4a2e1a", bead_year="#2e211b", bead_month="#d8c29a", bead_hi="#f2e2c4",
    quilt="#d9773a", quilt_sh="#8e4320", yo="#ece2cc", begae="#c8b48a", begae_cap="#a8402e", soban="#7a5232", porridge="#efe6d2",
    # the modern lesson
    cardigan="#8a8c90", rain_jacket="#2f7f86", wristband="#f4f4f2", letter="#f6f3ea", blouse="#cfd8e6", apron_rust="#b4522e",
    box_kraft="#b8925e", stall_awning="#d8b878",
    # places (each built once by its owner A; others use these values)
    grass_lit="#8fae52", grass_mid="#6c8e40", grass_shadow="#3f5a3a", path_earth="#b99a6c", stone_grey="#8a8a86", stone_dark="#4e4e50",
    pine_trunk="#8a4a32", pine_needle="#355a3a", ridge_near="#6a7a7e", ridge_far="#9aa6b0", haze="#d8dcd6",
    thatch="#c9a868", mud_wall="#b08a62", stone_wall="#8c8478", onggi="#5a3a2a", stream="#7f9eb0", cloth_strips="#efe8dc",
    cairn="#8e8a80", jangseung="#7a6450",
    ondol_floor="#c99a52", ondol_floor_sh="#7a5a30", hanji="#efe4c8", lattice="#6a4a2e", screen_plum="#e6d8bc",
    sky_afternoon="#a8c8e0", sky_dusk_blue="#4e6290", sky_morning="#bcd8ec", sky_sunset="#e8a868", sky_sunrise="#f0b888",
    light_warm="#ffd290", light_gold="#ffcc70", light_cool="#a8b8d8", room_grey="#7c8494", room_night="#2c3448", lamp_oil="#ffb050",
    modern_bed="#9aa0aa", park_dawn="#e8b8a8", shelter="#5a6470", street_evening="#e8a060",
)
# section backdrops for the Director's placeholder cards only (placeholder.py)
SECTION_BG = {
    "Hook": ("sky_afternoon", "grass_mid"), "He gives up": ("sky_dusk_blue", "room_grey"), "The countdown": ("room_grey", "ondol_floor_sh"),
    "The boy's question": ("light_warm", "ondol_floor"), "He falls again": ("sky_morning", "grass_lit"),
    "The happy end": ("sky_sunset", "thatch"), "The lesson": ("light_cool", "shelter"), "The moral": ("sky_sunrise", "grass_shadow"),
}

# ====================================================================== continuity switches (only through these arguments; never improvised)
CHEEKS = ("pink", "drained", "returned")                   # pink to 'white' (6); drained 6-35; returned from 'wide' (36) on
HEALTH = ("well", "shaken", "weak", "frail", "strong")      # story order; 'later' age re-uses strong
AGE = ("now", "later")                                      # later = years later: porch (47) and the lesson/moral shots of him (48-50, 57, 59-60)
CLOTHES = ("outdoor", "bed", "later")
STAINS_MAX = 3                                              # grass stains on the bed clothes during the montage (39-46)
QUILT = ("on", "thrown")
BOY_AGE = ("boy", "grown")
VILLAGERS = ("jige_farmer", "grandma_a", "grandma_b", "peddler", "child_a", "child_b")
MODERN = ("diag_man", "diag_woman", "layoff_woman", "customer")

# ====================================================================== the jupan (running device): bead states, set by the shot list
JUPAN_RODS = 12                                             # beads per rod: YEARS rod (big, dark) and MONTHS rod (small, light)
JUPAN_FALLBACK = True                                       # A sets True if the 270x480 test fails (lead decision 9)
def jupan_state(years=3, months=0, second=0):
    """beads counted UP: years 0..12 on the years rod, months 0..12 on the months rod, second = beads up on the SECOND jupan (montage)"""
    assert 0 <= years <= JUPAN_RODS and 0 <= months <= JUPAN_RODS and 0 <= second <= JUPAN_RODS
    return dict(years=years, months=months, second=second)

# ====================================================================== the one top-down composition (meme plan 4.2: the backbone)
# Screen placement for every top-down body shot (4, 21-23, 45, 53, 58): head centre, head radius, body axis, the jupan / letter centre.
TOPDOWN_LOCK = dict(head=(540, 430), head_r=120, axis_deg=0, chest_prop=(540, 800), prop_w=0.40, lens="straight down, 3.2 m up")

# ====================================================================== the two shared layouts: camera and light-state names (A builds them)
PASS_CAMS = ("PATH_WALK", "STONE_GROUND", "SLOPE_HIGH", "FOOT_TOPDOWN", "FOOT_SIT", "FACE_CLOSE", "VILLAGE_STREAM", "CAIRN_LOW",
             "STONE_REVERSE", "SHADOW_CLOSE", "FOOT_HIGH", "LANE_TRACK", "YARD_GATE", "LANE_LOW", "CREST_TRUST", "CLIMB_LOW",
             "MONTAGE_LOCK", "FOOT_CROWD", "PORCH_DUSK", "SEASONS_LOCK", "STONE_STAND", "SUNRISE_PATH")
PASS_TOD = ("afternoon_warm", "afternoon_shadow", "dusk_blue", "day_soft", "morning_gold", "morning_high", "sunset_amber", "dusk_years",
            "summer", "autumn", "winter", "spring", "sunrise")
ROOM_CAMS = ("FLOOR_SIDE", "DOORSILL_LOW", "SOBAN_LOW", "OTS_SON", "FAMILY_HIGH", "MAT_LOW_FACE", "HANDS_HIGH", "BED_TOPDOWN",
             "FACE_HIGH", "DOOR_IN", "BOY_CLOSE", "BOY_SIT_HIGH", "TWO_SHOT", "BOY_TIER", "TIER4_LOW", "PILLOW_CLOSE", "UPRIGHT_LOW",
             "QUILT_THROW", "DOOR_HALF", "DOORWAY_OTS")
ROOM_TOD = ("day_grey", "night_lamp", "dim_grey", "cycle", "boy_day", "tier1", "tier2", "tier3", "tier4", "dark_cool", "door_bright")


# ============================================================================================================================
# ============================================================================================================================
# ====================================================================== THE CAST (Artist A, 2026-12-11)
# ============================================================================================================================
ball_head = head

def HSPEC(**kw):
    """a face spec for the ball heads (draw_face): eyes open|half|closed|happy|squint|wide|swirl|none, lid, brows calm|angry|sad|up|raised|
    smug|skeptic|none, brow_w (x thickness), brow_col, mouth smile|smirk|flat|frown|open|talk|laugh|o|grit|purse|hum, look (x, y), marks"""
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def _sh(col, k=.5): return mix(col, "#140c18", k)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits): for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)

def swirl_eyes(p, hx, hy, r, yaw, pitch, spec, ink=12):
    """dazed: a spiral in each eye place (the hook's landing)"""
    hm = rast(ellipse(hx, hy, r * .98, r * .98)).full()
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * spec.get("eye_lon", 27), spec.get("eye_lat", -2), yaw, pitch)
        if z < .15: continue
        pts = [(x + math.cos(t) * r * .016 * t * max(.4, z), y + math.sin(t) * r * .016 * t) for t in np.linspace(0, 4.4 * math.pi, 40)]
        p.stroke(pts, max(3, r * .035), max(3, r * .035), INK, clip=hm, taper=(.1, .2))


# ====================================================================== bodies (the fish/dog torso and sleeve, kept on-model)
def torso(p, hx, hy, r, yaw, L, rd, col, shade, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, R=None, bounce="#5a6a7a", shrug=0.0,
          hunch=0.0, top_k=.72):
    """the pear torso under a head at yaw; bottom in head radii (chest-up: shotutil.chest_up). Returns (full mask, path, info)."""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    top = hy + r * (top_k - .32 * shrug)
    D_ = (0.0, .22, .5, .85, 1.3, 2.2, 3.4, 4.4, 5.4, 9.0)
    HW = (.5, .8, 1.1, 1.27, 1.28, 1.16, .98, .92, .98, 1.02)
    span = (hy + r * bottom - top) / r
    for t in np.linspace(0, 1, 28):
        y = top + (hy + r * bottom - top) * t
        dd = t * span
        wf = r * w * float(np.interp(dd, D_, HW)) * (1 + .1 * shrug * max(0.0, 1 - dd / 2.5))
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, dd / 1.2) + lean * t + hunch * r * max(0.0, 1 - dd / 2.2) * math.copysign(1, math.sin(a) if abs(math.sin(a)) > .05 else 1)
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.6)
    m = form(p, shp, col, light=L, shade=shade, core=.1, grad=.8, bounce=bounce, bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
             ink=ink, ao=.5, ao_r=24, R=R or r * 1.6)
    i_sh = int(np.argmin([abs(pp[1] - (top + r * .85)) for pp in pts_l]))
    return m.full(), shp, dict(sh_l=pts_l[i_sh], sh_r=pts_r[i_sh], fx=hx + math.sin(a) * r * .33, a=a, top=top, pts_l=pts_l, pts_r=pts_r)

def coat_falloff(p, bm, hx, hy, r, L, bottom=6.5, k=.35):
    """a garment is not flat: darker downward and away from the light, a warm lift on the lit shoulder"""
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    t = np.clip((yy * H - hy - r * 1.5) / (r * max(.5, bottom - 1.5)), 0, 1)
    p.multiply(Mask((bm * t * k).astype(np.float32), 0, 0), (.62, .58, .7))
    p.add(ellipse(hx + (r * .7 if L[0] > 0 else -r * .7), hy + r * 1.5, r * .9, r * .55), (.22, .14, .05), alpha=.5, blur=r * .3, clip=bm)

def sleeve(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, col="#f1ece2", shade="#b9b4b8", rim=RIM, hold=None, hand_under=None,
           wide=1.0, mouth=True, skin=SKIN, glove=None, stain=0.0, seed=0):
    """a hanbok sleeve as ONE tube from the shoulder, widening to the wrist (wide x: the curved jeogori sleeve), a dark sleeve mouth and the
    round ball hand (no digits). hold(p, hand): a prop drawn after the ball so it sinks into the grip; hand_under(p, hand) before the ball."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    w = w or hr * 1.0
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(hand)], 30)
    end = max(.3, 1 - (hr * .8) / max(Ln, 1))
    k = max(3, int(len(sp) * end))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sl = D.path_union(D.taper_poly(cp, w * 2.0, w * 2.0 * wide, taper=(0, 0)), ellipse(cp[0][0] + (cp[1][0] - cp[0][0]) * .6, cp[0][1] + w * .45, w * 1.02, w * 1.02))
    sm = form(p, sl, col, light=L, shade=shade, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=w, bounce="#8a96b0", bounce_k=.25)
    smf = sm.full()
    # cloth: two pull folds along the sleeve and a hang fold under it (white on white needs them)
    for j, t0 in enumerate((.35, .62)):
        x, y, tx, ty = sp[int(k * t0)]; nx, ny = -ty, tx
        p.stroke([(x + nx * w * .7, y + ny * w * .7), (x + tx * w * .5 - nx * w * .1, y + ty * w * .5 - ny * w * .1)], ink * .45, 1, mix(shade, "#3a3040", .3),
                 alpha=.65, clip=smf, taper=(.1, .7))
    if stain > 0:
        r_ = np.random.default_rng(seed + 7)
        for _ in range(int(2 * stain)):
            x, y, _, _ = sp[int(k * r_.uniform(.3, .9))]
            p.multiply(ellipse(x + r_.uniform(-w, w) * .5, y, w * r_.uniform(.5, .9), w * r_.uniform(.25, .45), rot=r_.uniform(0, 180)), PAL["grass_stain"], alpha=.75, blur=2, clip=smf)
    x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
    if mouth:
        p.flat(ellipse(x + tx * w * .05, y + ty * w * .05, w * .85 * wide, w * .34, rot=math.degrees(math.atan2(ny, nx))), "#1a1014", alpha=.6, clip=None)
    if hand_under: hand_under(p, tuple(hand))
    bl = ellipse(hand[0], hand[1], hr, hr * .97)
    if glove:
        form(p, bl, glove, light=L, shade=mix(glove, "#000000", .45), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    else:
        form(p, bl, skin, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    return dict(el=tuple(el), hand=tuple(hand), path=[(q_[0], q_[1]) for q_ in sp], hr=hr)

def _anchors(hx, hy, r, yaw, shrug=0.0):
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * (1.35 - .35 * shrug)
    sg = math.copysign(1, s) if abs(s) > .02 else 1
    return dict(near=(hx + sg * r * 1.05 * max(.35, abs(cb)) + s * r * .1, shy), far=(hx - sg * r * 1.05 * max(.35, abs(cb)) - s * r * .35, shy),
                left=(hx - r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy))

def _yx(hx, r, yaw, u):
    """screen x of a body-front point u (head radii, + = the figure's left = screen right at yaw 0) at a yaw"""
    a = math.radians(yaw); return hx + u * r * math.cos(a) + math.sin(a) * r * .55


# ====================================================================== hanbok pieces (jeogori collar, goreum ribbon, folds, stains, chima)
def jeogori(p, bm, hx, hy, r, yaw, L, rd, col, ink=12, rim=RIM, collar=None, ribbon=None, hem=None, women=False, back=False, seed=0):
    """the jeogori's front: the git collar band crossing from the figure's right shoulder to the left chest with its white dongjeong strip,
    the goreum ribbon tied at the crossing (two long ends hanging), fold shadows. hem: y (head radii) of a women's short jeogori hem."""
    a = math.radians(yaw); cb = math.cos(a)
    collar = collar or mix(col, "#2a2230", .22); ribbon = ribbon or collar
    if back or cb < -.15: return
    def X(u): return _yx(hx, r, yaw, u)
    y0 = hy + r * .78
    tip = (X(.42), hy + r * (2.0 if women else 2.35))
    # the far lapel (under): from the figure's left neck down to the centre
    lap2 = [(X(.3), y0 + r * .02), (X(.05), hy + r * 1.55), (X(-.05), hy + r * 1.62), (X(.18), y0)]
    p.flat(spline(lap2, t=.4), mix(col, "#000000", .25), clip=bm)
    band = spline([(X(-.42), y0 - r * .02), (X(-.22), y0 - r * .06), tip, (X(.36), tip[1] + r * .2), (X(-.36), y0 + r * .2)], t=.35)
    form(p, band, collar, light=L, shade=_sh(collar, .35), core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .12, clip=bm)
    # the white dongjeong strip along the upper edge of the band
    p.stroke([(X(-.4), y0 + r * .02), (X(-.05), y0 + r * .5), (tip[0] - r * .08 * cb, tip[1] - r * .1)], r * .09, r * .07, "#faf8f2", clip=bm, taper=(0, .3))
    p.stroke([(X(-.4), y0 + r * .02), (X(-.05), y0 + r * .5), (tip[0] - r * .08 * cb, tip[1] - r * .1)], r * .015, r * .012, INK_W, alpha=.5, clip=bm, taper=(0, .3))
    # goreum: a small loop and two long ends
    kx, ky = tip[0] + r * .02, tip[1] + r * .1
    for (dx1, dy1, wd, ln) in ((.06, .8, .27, 1.0), (.36, .66, .24, .9)):
        e = [(kx, ky), (kx + r * dx1 * .5 * cb, ky + r * dy1 * .5), (kx + r * dx1 * cb, ky + r * dy1 * ln)]
        p.stroke(e, r * wd * 1.15, r * wd * .9, _sh(ribbon, .35), clip=bm, taper=(0, .15))
        p.stroke(e, r * wd, r * wd * .8, ribbon, clip=bm, taper=(0, .15))
    lp = D.path_union(ellipse(kx + r * .16 * cb, ky - r * .04, r * .2, r * .12, rot=-25), ellipse(kx - r * .1 * cb, ky - r * .02, r * .14, r * .1, rot=20))
    form(p, lp, ribbon, light=L, shade=_sh(ribbon, .4), core=.15, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=r * .1)
    p.flat(ellipse(kx, ky, r * .07, r * .06), _sh(ribbon, .3))
    # pull folds from the arms and a roll under the chest
    for (u0, v0, u1, v1) in ((-.95, 1.6, -.45, 2.2), (.95, 1.7, .5, 2.4), (-.75, 2.6, -.2, 2.9), (.85, 2.9, .45, 3.3)):
        p.stroke([(X(u0), hy + r * v0), (X((u0 + u1) / 2) + r * .05, hy + r * (v0 + v1) / 2 + r * .05), (X(u1), hy + r * v1)], r * .055, r * .01,
                 mix(col, "#2a2040", .45), alpha=.55, clip=bm, taper=(.1, .8))
        p.stroke([(X(u0) + r * .03, hy + r * v0 - r * .04), (X(u1) + r * .03, hy + r * v1 - r * .04)], r * .03, r * .005, mix(col, "#fff4dc", .5),
                 alpha=.45, clip=bm, taper=(.1, .8))
    if hem is not None:   # women's short jeogori: its hem across the chest, the chima under it
        yh = hy + r * hem
        p.multiply(poly([(hx - r * 3, yh), (hx + r * 3, yh - r * .1), (hx + r * 3, yh + r * .25), (hx - r * 3, yh + r * .35)]), (.7, .66, .76), alpha=.6, blur=r * .05, clip=bm)

def stains(p, bm, hx, hy, r, n, seed=0, bottom=6.5):
    """grass stains on white cotton (n 0..STAINS_MAX): smears and streaks that grow with each roll"""
    if n <= 0: return
    r_ = np.random.default_rng(seed + 31)
    k = {1: 2, 2: 5, 3: 11}.get(int(n), 11)
    for i in range(k):
        x = hx + r_.uniform(-1.1, 1.1) * r; y = hy + r * r_.uniform(1.4, min(bottom, 5.0))
        ln = r * r_.uniform(.35, .9); an = r_.uniform(-.5, .5)
        pts = [(x - ln * math.cos(an), y - ln * math.sin(an) * .4), (x, y + r * .04), (x + ln * math.cos(an), y + ln * math.sin(an) * .4)]
        p.stroke(pts, r * r_.uniform(.1, .2), r * .04, PAL["grass_stain"], alpha=.62, clip=bm, taper=(.3, .5), blur=1.5)
        p.stroke(pts[:2], r * .05, r * .02, mix(PAL["grass_stain"], "#2a3a1a", .4), alpha=.45, clip=bm, taper=(.3, .6))

def bottari_back(p, hx, hy, r, yaw, L, rd, ink=12, rim=RIM, side=1):
    """the cloth bundle on his back, its top over the far shoulder (drawn BEFORE the torso)"""
    a = math.radians(yaw)
    cx = hx - side * r * 1.0 * max(.4, abs(math.cos(a))) - math.sin(a) * r * .5; cy = hy + r * 1.2
    sh = spline([(cx - r * .9, cy + r * .3), (cx - r * .7, cy - r * .55), (cx, cy - r * .8), (cx + r * .7, cy - r * .5), (cx + r * .9, cy + r * .4), (cx, cy + r * .6)], t=.8)
    m = form(p, sh, PAL["bottari"], light=L, shade=_sh(PAL["bottari"], .45), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=r * .8)
    for j in range(3):   # a plain woven check, faint
        p.stroke([(cx - r * .7, cy - r * .35 + j * r * .3), (cx + r * .7, cy - r * .25 + j * r * .3)], r * .03, r * .03, _sh(PAL["bottari"], .2), alpha=.4, clip=m.full())
    p.stroke([(cx - r * .2, cy - r * .7), (cx + r * .1, cy - r * 1.05), (cx + r * .35, cy - r * .7)], r * .12, r * .08, PAL["bottari"], taper=(.2, .4))

def bottari_strap(p, bm, hx, hy, r, yaw, L, rd, ink=12, rim=RIM):
    """the bundle's knotted cloth ends across his chest"""
    a = math.radians(yaw); X = lambda u: _yx(hx, r, yaw, u)
    s = [(X(-1.0), hy + r * 1.15), (X(-.2), hy + r * 1.85), (X(.75), hy + r * 2.5)]
    p.stroke(s, r * .2, r * .2, _sh(PAL["bottari"], .3), clip=bm, taper=(0, 0)); p.stroke(s, r * .16, r * .16, PAL["bottari"], clip=bm, taper=(0, 0))
    form(p, ellipse(X(-.2), hy + r * 1.85, r * .2, r * .14, rot=30), PAL["bottari"], light=L, shade=_sh(PAL["bottari"], .45), rim=rim, rim_dir=rd,
         rim_px=3, ink=ink * .6, R=r * .1, clip=bm)

def sash(p, bm, hx, hy, r, yaw, L, rd, y=4.15, col="#d8d2c4", ink=12, rim=RIM, jupan_end=False):
    """a cloth sash round the waist; jupan_end: the wooden end of the jupan tucked in it (the plant)"""
    X = lambda u: _yx(hx, r, yaw, u)
    band = poly([(hx - r * 2, hy + r * (y - .17)), (hx + r * 2, hy + r * (y - .22)), (hx + r * 2, hy + r * (y + .17)), (hx - r * 2, hy + r * (y + .2))])
    form(p, band, col, light=L, shade=_sh(col, .35), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=0, R=r * .2, clip=bm)
    p.ink(band, ink * .5, INK_W, alpha=.6, clip=bm)
    if jupan_end:
        x0 = X(.35); yy = hy + r * (y - .45)
        fr = poly([(x0, yy), (x0 + r * .75, yy - r * .1), (x0 + r * .78, yy + r * .45), (x0 + r * .02, yy + r * .52)])
        form(p, fr, PAL["jupan_frame"], light=L, shade=_sh(PAL["jupan_frame"], .4), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15)
        for j in range(4):
            bx = x0 + r * (.15 + .17 * j); by = yy + r * .2
            form(p, ellipse(bx, by, r * .075, r * .1), PAL["bead_year"], light=L, shade="#0e0a0a", core=.1, rim=PAL["bead_hi"], rim_dir=rd, rim_px=2, ink=ink * .3, R=r * .05)
        low = poly([(x0 - r * .1, hy + r * (y - .02)), (x0 + r * .9, hy + r * (y - .05)), (x0 + r * .9, hy + r * (y + .2)), (x0 - r * .1, hy + r * (y + .2))])
        form(p, low, col, light=L, shade=_sh(col, .35), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .4, R=r * .2, clip=bm)


# ====================================================================== heads: the old man's (manggeon, topknot, long white brows, goatee)
def manggeon(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, hair="#a9a4a8", topknot=True, lo=23, hi=38):
    """grey hair combed up to a TOPKNOT (sangtu) held by the black horsehair headband (manggeon): band from lat lo to hi all round,
    its fine mesh, the small ties at the back"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.015)
    hm = region_mask(g, lambda lon, lat: D.smoothstep(hi - 2, hi + 1, lat))
    form_m(p, hm, hair, light=L, shade=mix(hair, "#5a5060", .45), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=max(3, r * .04), ink=ink * .55, R=r * .3)
    hmf = hm.full()
    for lon in range(-80, 81, 16):   # combed-up lines
        a0 = on_ball(hx, hy, r * 1.015, lon, hi + 3, yaw, pitch); a1 = on_ball(hx, hy, r * 1.015, lon * .5, 74, yaw, pitch)
        if a0[2] > .1: p.stroke([a0[:2], a1[:2]], max(2, r * .022), 1, mix(hair, "#2a2030", .55), alpha=.7, clip=hmf, taper=(.2, .6))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.05)
    bm = region_mask(g2, lambda lon, lat: D.smoothstep(lo - 1.5, lo + 1.5, lat) * (1 - D.smoothstep(hi - 1.5, hi + 1.5, lat)))
    form_m(p, bm, PAL["headband"], light=L, shade="#060508", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=max(3, r * .035), ink=ink * .7, R=r * .2,
           spec=(.12, 14))
    bmf = bm.full()
    for lon in range(-170, 180, 7):   # the horsehair mesh: fine lighter diagonals
        a0 = on_ball(hx, hy, r * 1.05, lon, lo + 2, yaw, pitch); a1 = on_ball(hx, hy, r * 1.05, lon + 6, hi - 2, yaw, pitch)
        if a0[2] > .1 and a1[2] > .1:
            p.stroke([a0[:2], a1[:2]], max(1.2, r * .01), max(1.2, r * .01), "#4a4652", alpha=.6, clip=bmf, taper=(0, 0))
    for lat in (lo + 2.5, hi - 2.5):
        pts = [on_ball(hx, hy, r * 1.05, lon, lat, yaw, pitch) for lon in range(-180, 181, 10)]
        seg = [q_[:2] for q_ in pts if q_[2] > .05]
        if len(seg) > 3: p.stroke(seg, max(1.5, r * .014), max(1.5, r * .014), "#3a3640", alpha=.8, clip=bmf, taper=(0, 0))
    # ties at the back (seen when the head turns away)
    for sg in (-1, 1):
        t0 = on_ball(hx, hy, r * 1.05, 180 + sg * 8, (lo + hi) / 2, yaw, pitch)
        if t0[2] > .05:
            p.stroke([t0[:2], (t0[0] + sg * r * .1, t0[1] + r * .35)], r * .05, r * .03, PAL["headband"], taper=(.1, .4))
    if topknot:
        c0 = head_pt(hx, hy, r, 0, 1.1, -.08, yaw, pitch)
        tk = ellipse(c0[0], c0[1] - r * .06, r * .17, r * .21)
        form(p, tk, hair, light=L, shade=mix(hair, "#5a5060", .5), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=r * .18)
        p.stroke([(c0[0] - r * .18, c0[1] + r * .06), (c0[0] + r * .18, c0[1] + r * .04)], r * .07, r * .07, "#3a3036", taper=(0, 0))
        p.stroke([(c0[0] - r * .2, c0[1] - r * .1), (c0[0] + r * .2, c0[1] - r * .13)], r * .04, r * .035, "#6a4a2a", taper=(.1, .1))   # the pin (dongot)
        p.stroke([(c0[0] - r * .08, c0[1] - r * .26), (c0[0] + r * .04, c0[1] - r * .05)], r * .025, 1, mix(hair, "#4a4050", .5), alpha=.6)

def long_brows(p, hx, hy, r, yaw, pitch, mood="calm", col=None, ink=12, length=1.0):
    """LONG DROOPING WHITE BROWS that hang past the eye corners; mood calm | sad | up (lifted, parted) | lifted (fright) | angry | joy"""
    col = col or PAL["brow_white"]
    hm = rast(ellipse(hx, hy, r * 1.02, r * 1.02)).full()
    BR = {"calm": (0, 0, 0), "sad": (4, -2, -4), "up": (6, 6, 4), "lifted": (9, 9, 7), "shot_up": (13, 13, 10), "limp": (2, -4, -7), "angry": (-5, 1, 2), "joy": (3, 4, 1)}
    if mood not in BR: raise KeyError("long_brows: unknown mood %r (one of %s)" % (mood, ", ".join(BR)))
    dl = BR[mood]
    for sg in (-1, 1):
        pts = [on_ball(hx, hy, r, sg * lo, la, yaw, pitch) for lo, la in ((8, 16 + dl[0]), (26, 18 + dl[1]), (44, 14 + dl[2]), (50 + 4 * length, 2 + dl[2] - 6 * length), (52 + 6 * length, -10 + dl[2] - 8 * length))]
        if pts[1][2] < .08: continue
        xy = [q_[:2] for q_ in pts if q_[2] > -.05]
        if len(xy) < 3: continue
        zz = max(.35, pts[1][2])
        p.stroke([(x + r * .008, y + r * .012) for x, y in xy], r * .19 * zz, r * .07, INK_W, alpha=.85, taper=(.3, .9))
        p.stroke(xy, r * .16 * zz, r * .05, mix(col, "#6a6070", .55), taper=(.3, .9))
        p.stroke([(x - r * .01, y - r * .015) for x, y in xy], r * .12 * zz, r * .035, col, taper=(.3, .9))
        for j in range(3):   # hair strands
            p.stroke([(x, y - r * .03 + j * r * .03) for x, y in xy[1:]], max(1.5, r * .012), 1, "#a8a0a8", alpha=.6, taper=(.2, .7))

def moustache_goatee(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, col=None, goatee=1.0, grass=False):
    """a long thin drooping white moustache flat on the face and a thin white goatee hanging below the chin"""
    col = col or PAL["beard_white"]; sh = mix(col, "#6a6274", .5)
    for sg in (-1, 1):
        pts = [on_ball(hx, hy, r * 1.01, sg * lo, la, yaw, pitch) for lo, la in ((3, -23), (16, -27), (28, -35), (32, -49))]
        if pts[1][2] < .1: continue
        xy = [q_[:2] for q_ in pts if q_[2] > 0]
        p.stroke(xy, r * .07, r * .02, sh, taper=(.2, .9)); p.stroke([(x, y - r * .01) for x, y in xy], r * .05, r * .012, col, taper=(.2, .9))
    c = on_ball(hx, hy, r, 0, -55, yaw, pitch)
    if c[2] > .05 and goatee > 0:
        cl = on_ball(hx, hy, r, -13, -50, yaw, pitch); cr = on_ball(hx, hy, r, 13, -50, yaw, pitch)
        tip = (c[0] + r * .05, c[1] + r * .62 * goatee)
        g = spline([cl[:2], (c[0] - r * .1, c[1] + r * .2), tip, (c[0] + r * .12, c[1] + r * .2), cr[:2], (c[0], c[1] - r * .04)], t=.6)
        m = form(p, g, col, light=L, shade=sh, core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=r * .1)
        for j in (-1, 0, 1):
            p.stroke([(c[0] + j * r * .06, c[1] + r * .05), (tip[0] + j * r * .02, tip[1] - r * .08)], max(1.5, r * .014), 1, "#9a92a0", alpha=.7, clip=m.full(), taper=(.2, .5))
        if grass:
            for j in (-1, 1):
                p.stroke([(c[0] + j * r * .08, c[1] + r * .25), (c[0] + j * r * .22, c[1] + r * .05)], r * .03, r * .01, "#5f8a34", taper=(.1, .6))

def old_head(p, hx, hy, r, yaw, pitch, spec, L, rd, cheeks="pink", health="well", age="now", ink=13, rim=RIM, brows=None, grass=False):
    """the old man's head: white ball, flat face, LONG DROOPING WHITE BROWS, thin moustache + goatee, heavy lids, pink cheek ovals
    (cheeks pink | drained | returned), grey topknot under the black manggeon. health frail: hollow cheek lines, heavy lids, limp brows."""
    spec = HSPEC(**(spec or {})); spec.setdefault("lid", .3); spec["brows"] = "none"; spec.setdefault("mouth_lat", -40)
    marks = list(spec.get("marks", ()))
    if health == "frail": marks += ["cheekline"]; spec["lid"] = max(spec.get("lid", .3), .45)
    spec["marks"] = tuple(marks)
    eyes = spec.get("eyes")
    sp2 = dict(spec)
    if eyes in ("swirl", "none"): sp2["eyes"] = "none"
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp2, face=False)
    hair = "#d4d0d2" if age == "later" else "#a9a4a8"
    if cheeks in ("pink", "returned"):
        hm = rast(ellipse(hx, hy, r * .97, r * .97)).full()
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 42, -22, yaw, pitch)
            if z > .2:
                p.flat(ellipse(x, y, r * .13 * z ** .7, r * .085), PAL["cheek_pink"], alpha=.85, clip=hm, blur=max(1, r * .012))
    if health == "frail":
        hm = rast(ellipse(hx, hy, r * .97, r * .97)).full()
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 30, -14, yaw, pitch)
            if z > .2: p.multiply(ellipse(x + sg * r * .06, y + r * .08, r * .1 * z, r * .16), (.82, .8, .88), alpha=.8, blur=r * .04, clip=hm)
    draw_face(p, hx, hy, r, yaw, pitch, sp2, ink)
    if eyes == "swirl": swirl_eyes(p, hx, hy, r, yaw, pitch, spec, ink)
    long_brows(p, hx, hy, r, yaw, pitch, brows or {"frail": "sad", "strong": "up"}.get(health, "calm"), ink=ink, length=1.25 if age == "later" else 1.0)
    moustache_goatee(p, hx, hy, r, yaw, pitch, L, rd, ink, rim, goatee=1.25 if age == "later" else 1.0, grass=grass)
    manggeon(p, hx, hy, r, yaw, pitch, L, rd, ink, rim, hair=hair)
    return dict(crown=head_pt(hx, hy, r, 0, 1.3, 0, yaw, pitch)[:2], chin=on_ball(hx, hy, r, 0, -60, yaw, pitch)[:2],
                eye_l=on_ball(hx, hy, r, 27, -2, yaw, pitch)[:2], eye_r=on_ball(hx, hy, r, -27, -2, yaw, pitch)[:2])


# ====================================================================== legs: baji trousers tied at the ankle, straw sandals or bare feet
def sandal(p, x, y, r, toe=1, L=(-.4, -.5, .75), rd=(1, -.3), ink=12, rim=RIM, bare=False, front=False):
    """a straw sandal (jipsin) with its woven ridges, or a bare foot; front=True: seen from the toe end. bare='shoe': a plain dark shoe"""
    if bare == "shoe":
        sh = ellipse(x, y - r * .2, r * .42, r * .26) if front else spline([(x - r * .45 * toe, y - r * .35), (x + r * .3 * toe, y - r * .4), (x + r * .66 * toe, y - r * .15), (x + r * .62 * toe, y), (x - r * .5 * toe, y)], t=.45)
        form(p, sh, "#2e2a2c", light=L, shade="#141012", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .3)
        return
    if front:
        sh = ellipse(x, y - r * .18, r * .42, r * .24)
    else:
        sh = spline([(x - r * .45 * toe, y - r * .32), (x + r * .25 * toe, y - r * .42), (x + r * .62 * toe, y - r * .2), (x + r * .65 * toe, y), (x - r * .5 * toe, y)], t=.45)
    if bare:
        form(p, sh, SKIN, light=L, shade=SKIN_SH, core=.2, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .2); return
    m = form(p, sh, PAL["sandal"], light=L, shade=_sh(PAL["sandal"], .4), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .2)
    for j in range(5):
        xx = x - r * .35 * toe + j * r * .2 * toe
        p.stroke([(xx, y - r * .38), (xx + r * .04 * toe, y - r * .03)], max(1.5, r * .03), max(1.5, r * .03), _sh(PAL["sandal"], .35), alpha=.7, clip=m.full())

def baji_legs(p, hx, hy, r, yaw, L, rd, pose="stand", col="#efeae0", shade="#b4b0b8", ink=12, rim=RIM, ground=None, feet="sandal", spread=0.0, child=False):
    """baji trousers: wide legs that narrow to a band at the ankle (haengjeon), straw sandals or bare feet. pose stand | sit_out (seated
    on the ground, legs out toward the yaw side) | kneel | cross (cross-legged). Drawn BEFORE the torso."""
    a = math.radians(yaw); s = math.sin(a); sg = 1 if s >= 0 else -1
    k = .8 if child else 1.0
    gy = ground if ground is not None else hy + r * (6.6 * k if not child else 5.2)
    hip = hy + r * (3.9 if not child else 3.1)
    def leg(pts, w0, w1):
        sh = D.taper_poly(pts, w0, w1, taper=(0, 0))
        m = form(p, sh, col, light=L, shade=shade, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=w0 * .5, bounce="#8a96b0", bounce_k=.25)
        x, y = pts[len(pts) // 2]
        p.stroke([(x - w0 * .3, y - w0 * .3), (x + w0 * .1, y + w0 * .2)], ink * .5, 1, mix(shade, "#3a3040", .3), alpha=.6, clip=m.full(), taper=(.1, .7))
        e = pts[-1]
        p.stroke([(e[0] - w1 * .55, e[1] - w1 * .2), (e[0] + w1 * .55, e[1] - w1 * .3)], w1 * .35, w1 * .35, mix(col, "#7a7a8a", .35), taper=(0, 0))
        return m
    bare = "shoe" if feet == "shoe" else feet == "bare"
    if pose == "sit_step":      # seated on a step or bench, knees toward the lens, shins down to the ground
        gy = ground if ground is not None else hy + r * 5.8
        hip = hy + r * 2.9
        for k_, dx in ((-1, -.55), (1, .55)):
            x = hx + dx * r * max(.5, abs(math.cos(a))); knee = (x + k_ * r * .25, hip + r * .55)
            leg([(x, hip - r * .1), knee, (knee[0] + k_ * r * .05, gy - r * .4)], r * 1.1, r * .55)
            p.add(ellipse(knee[0], knee[1] - r * .1, r * .35, r * .22), "#ffffff", alpha=.18, blur=r * .1)
            sandal(p, knee[0] + k_ * r * .05, gy, r * .95, toe=1, L=L, rd=rd, ink=ink, rim=rim, bare=bare, front=True)
        contact(p, hx, gy, r * 1.8, r * .25, alpha=.5, blur=r * .15)
    elif pose == "stand":
        for k_, dx in ((-1, -.5 - spread), (1, .5 + spread)):
            x = hx + dx * r - s * r * .2
            leg([(x, hip), (x + k_ * r * .1, hip + (gy - hip) * .55), (x + k_ * r * .02, gy - r * .45)], r * 1.0, r * .52)
            sandal(p, x + k_ * r * .02, gy, r * .95, toe=sg if abs(s) > .2 else 1, L=L, rd=rd, ink=ink, rim=rim, bare=bare, front=abs(s) <= .2)
    elif pose == "sit_out":
        seat = hip + r * .3
        for j, dx in enumerate((-.45, .45)):
            x = hx + dx * r * max(.4, abs(math.cos(a)))
            knee = (x + sg * r * 1.5, seat - r * (.35 if j else .2)); ft = (x + sg * r * 3.0, seat + r * .25)
            leg([(x, seat), knee, ft], r * 1.05, r * .55)
            sandal(p, ft[0] + sg * r * .2, ft[1] + r * .3, r * .9, toe=sg, L=L, rd=rd, ink=ink, rim=rim, bare=bare)
    elif pose == "kneel":
        kx = hx + sg * r * .9; ky = gy - r * .4
        leg([(hx - sg * r * .3, hip), (hx - sg * r * .1, ky), (hx - sg * r * 1.6, gy - r * .3)], r * 1.0, r * .6)
        leg([(hx + sg * r * .3, hip), (kx, hip - r * .1), (kx + sg * r * .2, gy - r * .45)], r * 1.05, r * .6)
        sandal(p, kx + sg * r * .2, gy, r * .9, toe=sg, L=L, rd=rd, ink=ink, rim=rim, bare=bare)
    elif pose == "cross":
        seat = hip + r * .2
        for sgx in (-1, 1):
            knee = (hx + sgx * r * 1.7, seat + r * .1); ft = (hx - sgx * r * .4, seat + r * .55)
            leg([(hx + sgx * r * .3, seat - r * .2), knee, ft], r * 1.05, r * .6)
            sandal(p, ft[0], ft[1] + r * .3, r * .7, toe=-sgx, L=L, rd=rd, ink=ink, rim=rim, bare=bare)
    if pose in ("stand", "kneel"):
        contact(p, hx - s * r * .2, gy, r * 1.4, r * .22, alpha=.55, blur=r * .15)


# ====================================================================== a generic hanbok person (the body builder every figure uses)
def person(p, hx, hy, r, yaw, pitch, L, rd, head_fn, top, top_sh, collar=None, ribbon=None, chima=None, chima_sh=None, vest=None,
           arms=(), bottom=6.5, w=1.0, hunch=0.0, shrug=0.0, lean=0.0, ink=13, rim=RIM, legs=None, leg_col=None, leg_sh=None, ground=None,
           feet="sandal", back_fn=None, front_fn=None, stains_n=0, sash_kw=None, women=False, seed=0, wide=1.15, child=False, modern=None):
    """the shared body: legs (optional) -> back items -> far arms -> torso (top colour; chima under a short women's jeogori) -> the jeogori
    front (collar, goreum, folds) or a modern top -> stains, sash, vest -> near arms -> head (head_fn(p, hx2, hy2) -> anchors).
    arms: dict(sh='near'|'far'|'left'|'right'|(x,y), hand=(x,y), hr, bend, hold, hand_under, front=True, before_head=True, w)."""
    a = math.radians(yaw); s = math.sin(a)
    anchors = _anchors(hx, hy, r * w, yaw, shrug)
    arm_out = []
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        info = sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w", r * .32), bend=ar.get("bend", .18), rim=rim,
                      col=ar.get("col", top), shade=ar.get("shade", top_sh), hold=ar.get("hold"), hand_under=ar.get("hand_under"),
                      wide=ar.get("wide", wide), stain=stains_n * .8, seed=seed + len(arm_out))
        arm_out.append(info)
    if legs: baji_legs(p, hx, hy, r, yaw, L, rd, legs, leg_col or top, leg_sh or top_sh, ink, rim, ground, feet, child=child)
    if back_fn: back_fn(p)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    bot = bottom
    if chima:
        cb_, _, _ = torso(p, hx, hy, r, yaw, L, rd, chima, chima_sh or _sh(chima, .4), ink, bottom, w * 1.04, lean, rim, shrug=shrug, hunch=hunch)
        coat_falloff(p, cb_, hx, hy, r, L, bottom, k=.3)
        for j in range(-2, 3):   # chima pleats falling from the high waist
            x0 = _yx(hx, r, yaw, j * .4)
            p.stroke([(x0, hy + r * 2.6), (x0 + j * r * .12, hy + r * bottom)], r * .06, r * .1, _sh(chima, .35), alpha=.5, clip=cb_, taper=(.4, 0))
        bot = 2.9
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, top, top_sh, ink, bot, w, lean, rim, shrug=shrug, hunch=hunch, bounce="#8a96b0")
    coat_falloff(p, bm, hx, hy, r, L, bot, k=.22)
    if modern: modern(p, bm)
    else: jeogori(p, bm, hx, hy, r, yaw, L, rd, top, ink, rim, collar, ribbon, hem=2.6 if chima else None, women=bool(chima), seed=seed)
    if vest:
        vm = bm * rast(spline([(_yx(hx, r, yaw, -1.6), hy + r * 1.05), (_yx(hx, r, yaw, -.35), hy + r * .95), (_yx(hx, r, yaw, .05), hy + r * 2.6),
                               (_yx(hx, r, yaw, .45), hy + r * .95), (_yx(hx, r, yaw, 1.6), hy + r * 1.05), (_yx(hx, r, yaw, 1.8), hy + r * 9),
                               (_yx(hx, r, yaw, -1.8), hy + r * 9)], t=.2)).full()
        form_m(p, Mask(vm, 0, 0), vest, light=L, shade=_sh(vest, .45), core=.1, grad=.75, rim=rim, rim_dir=rd, rim_px=10, ink=ink * .8, R=r * 1.4)
        for j in (-1, 1):
            p.flat(ellipse(_yx(hx, r, yaw, .1 * j + .05), hy + r * (2.9 + .5 * (j + 1)), r * .06, r * .06), _sh(vest, .55))
    stains(p, bm, hx, hy, r, stains_n, seed, bot)
    if sash_kw is not None: sash(p, bm, hx, hy, r, yaw, L, rd, ink=ink, rim=rim, **sash_kw)
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .62), alpha=.55, blur=r * .08, clip=bm)
    if front_fn: front_fn(p, bm)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    hx2 = hx + s * r * hunch * .35; hy2 = hy + r * hunch * .1
    out = dict(bm=bm, torso=shp, **anchors)
    if head_fn: out.update(head_fn(p, hx2, hy2) or {})
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    out.update(head=(hx2, hy2, r), chest=(hx, hy + r * 1.9), arms=arm_out, mask=p.a.copy(),
               hands=[(float(a_["hand"][0]), float(a_["hand"][1]), float(a_["hr"])) for a_ in arm_out])
    return out


# ====================================================================== THE OLD MAN
OLD = dict(outdoor=(PAL["durumagi"], "#8f8e96"), bed=(PAL["hanbok_white"], PAL["hanbok_shade"]), later=(PAL["hanbok_white"], PAL["hanbok_shade"]))

def old_man(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), cheeks="pink", health="well", age="now",
            clothes="outdoor", stains=0, pose="stand", arms=(), stick=None, bundle=False, jupan=None, legs=None, bottom=6.5, ink=13, rim=RIM,
            brows=None, grass=False, ground=None, feet=None, sash_jupan=None, head=True, **hooks):
    """THE OLD MAN, chest-up by default (bottom = head radii of body; shotutil.chest_up(hy, r) runs it off the frame). About 70, small, a
    little stooped, white ball head, LONG DROOPING WHITE BROWS, moustache and thin goatee, pink cheek ovals, grey topknot under the black
    manggeon. Switches (CHEEKS / HEALTH / AGE / CLOTHES / STAINS_MAX): cheeks pink | drained | returned; health well | shaken | weak |
    frail (thinner, hollow cheeks, limp brows) | strong (chin up); age now | later (whiter, longer brows and goatee, more stooped);
    clothes outdoor (pale grey durumagi over the hanbok, a sash with the jupan's end tucked in, straw sandals) | bed (white undergarments,
    barefoot) | later (white jeogori + a grey vest); stains 0..3 grass stains (the bed clothes in the montage).
    pose: 'stand' (legs=None: chest-up) | any pose is a set of arms + legs: legs None | 'stand' | 'sit_out' | 'kneel' | 'cross'.
    arms: see person(). stick=(x0, y0, x1, y1): his walking stick drawn in that line (put a hand on it); bundle=True: the bottari on his back.
    jupan: a callable(p) drawn after the torso, before the near arms (or pass hold= on an arm). hooks: front_fn, back_fn, head_fn.
    Returns anchors: head (hx, hy, r), crown, chin, eyes, chest, hands [(x, y, hr)], bm (torso mask), arms."""
    top, top_sh = OLD.get(clothes, OLD["bed"])
    w = {"frail": .9, "weak": .95}.get(health, 1.0) * (.96 if age == "later" else 1.0)
    hunch = .25 + (.12 if age == "later" else 0) + (.1 if health in ("weak", "frail", "shaken") else 0) - (.12 if health == "strong" else 0)
    feet = feet or ("bare" if clothes == "bed" else "sandal")
    vest = "#7a7a80" if clothes == "later" else None
    def hf(p_, x, y):
        if not head: return {}
        return old_head(p_, x, y, r, yaw, pitch, spec, L, rd, cheeks, health, age, ink, rim, brows=brows, grass=grass)
    def back(p_):
        if bundle: bottari_back(p_, hx, hy, r, yaw, L, rd, ink, rim)
        if hooks.get("back_fn"): hooks["back_fn"](p_)
    def front(p_, bm):
        if bundle: bottari_strap(p_, bm, hx, hy, r, yaw, L, rd, ink, rim)
        if stick is not None: walking_stick(p_, *stick, r=r, L=L, rd=rd, ink=ink, rim=rim)
        if jupan: jupan(p_)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    sk = None
    if clothes == "outdoor": sk = dict(y=4.1, col="#e2dccc", jupan_end=(sash_jupan if sash_jupan is not None else True))
    out = person(p, hx, hy, r, yaw, pitch, L, rd, hf, top, top_sh, collar=mix(top, "#4a4a58", .35) if clothes == "outdoor" else "#e6e0d4",
                 ribbon="#e8e2d6" if clothes != "outdoor" else "#b8b6b4", vest=vest, arms=arms, bottom=bottom, w=w, hunch=hunch, ink=ink, rim=rim,
                 legs=legs, leg_col=PAL["hanbok_white"], leg_sh=PAL["hanbok_shade"], ground=ground, feet=feet, back_fn=back, front_fn=front,
                 stains_n=stains, sash_kw=sk, seed=7)
    return out

def walking_stick(p, x0, y0, x1, y1, r=100, L=(-.4, -.5, .75), rd=(1, -.3), ink=12, rim=RIM):
    """his wooden walking stick: a slightly crooked tapered staff with a knob, from (x0, y0) (the top) to (x1, y1)"""
    mx, my = (x0 + x1) / 2 + (y1 - y0) * .03, (y0 + y1) / 2 - (x1 - x0) * .03
    sh = D.taper_poly([(x0, y0), (mx, my), (x1, y1)], r * .13, r * .1, taper=(0, .05))
    form(p, sh, PAL["stick"], light=L, shade=_sh(PAL["stick"], .45), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .07)
    form(p, ellipse(x0, y0, r * .11, r * .1), mix(PAL["stick"], "#000000", .15), light=L, shade=_sh(PAL["stick"], .5), rim=rim, rim_dir=rd, rim_px=2, ink=ink * .6, R=r * .06)
    p.stroke([(mx - r * .02, my - r * .25), (mx + r * .02, my + r * .1)], r * .02, 1, "#3a2418", alpha=.6)


# ====================================================================== THE BOY (and grown)
def braid(p, x0, y0, x1, y1, r, L, rd, ink=12, rim=RIM, sway=0.0):
    """the single long braid (daenggi-meori) with the RED DAENGGI RIBBON at its end"""
    mx, my = (x0 + x1) / 2 + r * (.25 + sway), (y0 + y1) / 2
    pts = D.sample_spline([(x0, y0), (mx, my), (x1, y1)], 24)
    cp = [(a_, b_) for a_, b_, _, _ in pts]
    sh = D.taper_poly(cp, r * .22, r * .15, taper=(0, 0))
    m = form(p, sh, PAL["braid"], light=L, shade="#0c080a", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .1, spec=(.15, 16))
    for i in range(2, len(cp) - 1, 3):   # the plait: alternating ticks
        x, y, tx, ty = pts[i]; nx, ny = -ty, tx; sg = 1 if (i // 3) % 2 else -1
        p.stroke([(x + nx * r * .09 * sg, y + ny * r * .09 * sg), (x + tx * r * .1 - nx * r * .06 * sg, y + ty * r * .1 - ny * r * .06 * sg)], max(1.5, r * .025), 1,
                 "#5a4a50", alpha=.8, clip=m.full(), taper=(.1, .5))
    ex, ey = cp[-1]
    rb = spline([(ex - r * .2, ey - r * .05), (ex + r * .2, ey - r * .08), (ex + r * .26, ey + r * .55), (ex + r * .05, ey + r * .45), (ex - r * .1, ey + r * .6), (ex - r * .22, ey + r * .1)], t=.5)
    form(p, rb, PAL["ribbon_red"], light=L, shade=_sh(PAL["ribbon_red"], .45), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .12)
    return m

def boy_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, grown=False):
    """the boy: white ball, BIG ROUND EYES, black hair parted in the middle and drawn back (grown: a topknot under a headband)"""
    spec = HSPEC(**(spec or {})); spec.setdefault("lid", 0.0)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    if grown:
        manggeon(p, hx, hy, r, yaw, pitch, L, rd, ink, rim, hair="#2a2226")
    else:
        fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 60, 30 - np.abs(lon) * .12, 23 - (np.abs(lon) - 60) * .3))
        paint_hair(p, hx, hy, r, yaw, pitch, PAL["braid"], fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.04, locks=0, seed=3, shade="#0a0608")
        a0 = on_ball(hx, hy, r * 1.04, 0, 34, yaw, pitch); a1 = on_ball(hx, hy, r * 1.04, 0, 88, yaw, pitch)
        if a0[2] > .1: p.stroke([a0[:2], a1[:2]], max(2, r * .022), 1, "#6a5a62", alpha=.8, taper=(.1, .3))   # the centre part
        for lo in (-50, -30, 30, 50):
            b0 = on_ball(hx, hy, r * 1.04, lo, 30, yaw, pitch); b1 = on_ball(hx, hy, r * 1.04, lo * 1.8, 50, yaw, pitch)
            if b0[2] > .1: p.stroke([b0[:2], b1[:2]], max(1.5, r * .016), 1, "#6a5a62", alpha=.6, taper=(.2, .6))
    sp = dict(spec); sp.setdefault("brows", "calm")
    if sp.get("eye_r_k") is None: sp["eye_lon"] = sp.get("eye_lon", 25)
    draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    return dict(crown=head_pt(hx, hy, r, 0, 1.1, 0, yaw, pitch)[:2], chin=on_ball(hx, hy, r, 0, -60, yaw, pitch)[:2],
                eye_l=on_ball(hx, hy, r, 27, -2, yaw, pitch)[:2], eye_r=on_ball(hx, hy, r, -27, -2, yaw, pitch)[:2])

def boy(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), age="boy", pose="stand", arms=(), jupan=None,
        under_quilt=False, legs=None, bottom=None, ink=13, rim=RIM, braid_side=1, braid_sway=0.0, tilt=0.0, ground=None, braid_front=True, **hooks):
    """THE BOY (about 9): ONE LONG BRAID with the RED daenggi RIBBON (over his shoulder: braid_side +1 the screen-right side, -1 left,
    0 hidden down his back), oatmeal jeogori, a soft brown vest, baji, straw sandals. Big round eyes; one brow higher (spec brows='skeptic'
    = thinking). tilt: head tilt in degrees (curious ~15). age 'grown' (about 25): the same face, a topknot under a headband, taller body.
    jupan: callable(p) drawn after the body (put the hands on it with hold= or ball()). legs: None | 'stand' | 'cross' (cross-legged) | 'kneel'.
    under_quilt: use quilt_lump() instead (the quilt landed on him)."""
    grown = age == "grown"
    if bottom is None: bottom = 3.4 if legs in ("cross", "sit_out", "sit_step") else 6.5     # seated: the vest ends at the lap
    def hf(p_, x, y):
        hx_ = x + math.sin(math.radians(tilt)) * r * .2
        return boy_head(p_, hx_, y, r, yaw, pitch, spec, L, rd, ink, rim, grown)
    def back(p_):
        if not grown and braid_side != 0 and not braid_front:
            a = math.radians(yaw); sx = hx + braid_side * r * .75 * max(.5, abs(math.cos(a))) + math.sin(a) * r * .2
            braid(p_, sx, hy + r * .2, sx + braid_side * r * .55, hy + r * 3.1, r, L, rd, ink, rim, sway=braid_sway * braid_side)
        if hooks.get("back_fn"): hooks["back_fn"](p_)
    def front(p_, bm):
        if not grown and braid_front and braid_side != 0:
            a = math.radians(yaw); sx = hx + braid_side * r * .62 * max(.5, abs(math.cos(a))) + math.sin(a) * r * .25
            braid(p_, sx, hy + r * .45, sx + braid_side * r * .25, hy + r * 2.9, r, L, rd, ink, rim, sway=braid_sway * braid_side - .2)
        if jupan: jupan(p_)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    w = 1.0 if grown else .92
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, PAL["boy_jacket"], "#9c8a74", collar=mix(PAL["boy_jacket"], "#5a4030", .3),
                  ribbon="#b8a284", vest=PAL["boy_vest"], arms=arms, bottom=bottom, w=w, hunch=0.0, ink=ink, rim=rim, legs=legs,
                  leg_col=PAL["boy_pants"], leg_sh="#9a8e7a", ground=ground, back_fn=back, front_fn=front, seed=11, child=not grown)


# ====================================================================== THE FAMILY (straight, sincere)
def low_bun(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, col="#221c20", pin=True):
    """the low bun (jjok) at the nape with its long binyeo pin: drawn BEFORE the head ball, so it peeks out behind a turned head"""
    a = math.radians(yaw); sg = -1 if math.sin(a) >= 0 else 1
    cx = hx + sg * r * (.15 + .75 * abs(math.sin(a))); cy = hy + r * .55
    sh = ellipse(cx, cy, r * .36, r * .26)
    form(p, sh, col, light=L, shade="#08060a", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=r * .15, spec=(.15, 14))
    if pin: p.stroke([(cx - r * .6, cy + r * .03), (cx + r * .6, cy - r * .03)], r * .055, r * .045, "#d8c070", taper=(.1, .1))

def black_hair_bun(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, col="#221c20", bun="low", pin=True, pigtails=False):
    """women's hair: black, parted in the middle, drawn back to a LOW BUN (jjok) at the nape with a long binyeo pin; pigtails for the girl"""
    fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 60, 32 - np.abs(lon) * .15, 23 - (np.abs(lon) - 60) * .45))
    paint_hair(p, hx, hy, r, yaw, pitch, col, fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.04, locks=0, seed=5, shade="#08060a")
    a0 = on_ball(hx, hy, r * 1.04, 0, 34, yaw, pitch); a1 = on_ball(hx, hy, r * 1.04, 0, 88, yaw, pitch)
    if a0[2] > .1: p.stroke([a0[:2], a1[:2]], max(2, r * .022), 1, "#6a5a62", alpha=.8, taper=(.1, .3))

    if pigtails:
        for sg in (-1, 1):
            c = head_pt(hx, hy, r, sg * .9, -.2, -.3, yaw, pitch)
            braid(p, c[0], c[1], c[0] + sg * r * .3, c[1] + r * 1.4, r * .6, L, rd, ink, rim)

def son(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), legs=None, bottom=6.5, ink=13,
        rim=RIM, **hooks):
    """the son (about 45): topknot under a headband like his father's, black hair, a short dark moustache, worried brows, plain brown jeogori"""
    def hf(p_, x, y):
        sp = HSPEC(**dict(dict(brows="sad", mouth="flat", lid=.2), **(spec or {})))
        head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
        draw_face(p_, x, y, r, yaw, pitch, sp, ink)
        for sg in (-1, 1):
            pts = [on_ball(x, y, r * 1.01, sg * lo, la, yaw, pitch) for lo, la in ((3, -24), (14, -26), (22, -31))]
            if pts[1][2] > .1: p_.stroke([q_[:2] for q_ in pts], r * .06, r * .02, "#2a2226", taper=(.2, .7))
        manggeon(p_, x, y, r, yaw, pitch, L, rd, ink, rim, hair="#2a2226")
        return {}
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, PAL["son_jacket"], _sh(PAL["son_jacket"], .45), arms=arms, bottom=bottom, ink=ink, rim=rim,
                  legs=legs or (None if pose != "kneel_full" else "kneel"), leg_col="#6a5a4a", leg_sh="#3a3028", seed=21, **{k: v for k, v in hooks.items() if k in ("back_fn", "front_fn", "ground")})

def daughter_in_law(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), bottom=6.5, ink=13,
                    rim=RIM, apron=True, **hooks):
    """the daughter-in-law (about 40): low bun with a long binyeo pin, a pale jeogori over a DARK BLUE CHIMA (high waist), a pale apron"""
    def hf(p_, x, y):
        sp = HSPEC(**dict(dict(brows="sad", mouth="flat", lid=.15), **(spec or {})))
        low_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim)
        head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
        black_hair_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim)
        draw_face(p_, x, y, r, yaw, pitch, sp, ink)
        return {}
    def front(p_, bm):
        if apron:
            X = lambda u: _yx(hx, r, yaw, u)
            ap = poly([(X(-.9), hy + r * 2.75), (X(.9), hy + r * 2.7), (X(1.05), hy + r * bottom), (X(-1.05), hy + r * bottom)])
            form(p_, ap, PAL["dil_apron"], light=L, shade="#a8a090", core=.1, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .7, R=r * .9)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, "#e8e0d2", "#aaa2a0", collar="#7a6a8a", ribbon="#8a5a6a", chima=PAL["dil_skirt"],
                  arms=arms, bottom=bottom, w=.95, ink=ink, rim=rim, front_fn=front, seed=23)

def granddaughter(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), bottom=6.5, ink=13,
                  rim=RIM, **hooks):
    """the little granddaughter (about 5): two pigtail braids, a soft pink jeogori over a pale chima"""
    def hf(p_, x, y):
        sp = HSPEC(**dict(dict(brows="sad", mouth="flat", lid=0.0), **(spec or {})))
        head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
        black_hair_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim, bun=None, pigtails=True)
        draw_face(p_, x, y, r, yaw, pitch, sp, ink)
        return {}
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, PAL["girl_jacket"], "#b0908e", collar="#c07a7a", ribbon="#c05a5a", chima="#e8dcc8",
                  arms=arms, bottom=bottom, w=.85, ink=ink, rim=rim, seed=27, child=True)


# ====================================================================== THE VILLAGERS
def straw_hat(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, tufts=False, wide=1.6):
    """a wide domed straw hat (the paeraengi-like farm hat; never a conical paddy hat). tufts=True: the peddler's (bobusang) white cotton
    tufts on each side"""
    c = head_pt(hx, hy, r, 0, .55, 0, yaw, pitch)
    rx, ry = r * wide, r * wide * (.22 + .3 * abs(math.sin(math.radians(pitch))))
    brim = ellipse(c[0], c[1], rx, ry)
    m = form(p, brim, PAL["straw_hat"], light=L, shade=_sh(PAL["straw_hat"], .45), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .8, R=r * .4)
    for k in range(1, 5):
        p.ink(ellipse(c[0], c[1], rx * k / 5, ry * k / 5), max(1.5, r * .015), _sh(PAL["straw_hat"], .3), alpha=.6)
    cr = spline([(c[0] - r * .78, c[1]), (c[0] - r * .7, c[1] - r * .55), (c[0], c[1] - r * .75), (c[0] + r * .7, c[1] - r * .55), (c[0] + r * .78, c[1])], t=.7)
    form(p, cr, PAL["straw_hat"], light=L, shade=_sh(PAL["straw_hat"], .45), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .4)
    p.stroke([(c[0] - r * .76, c[1] - r * .08), (c[0] + r * .76, c[1] - r * .08)], r * .09, r * .09, "#3a3036", taper=(0, 0))
    p.multiply(ellipse(c[0], c[1] + r * .55, r * .9, r * .35), (.62, .56, .66), alpha=.6, blur=r * .1, clip=rast(ellipse(hx, hy, r, r)).full())
    if tufts:
        for sg in (-1, 1):
            t = (c[0] + sg * r * .72, c[1] - r * .2)
            form(p, ellipse(t[0], t[1], r * .2, r * .18), PAL["tuft_white"], light=L, shade="#b8b4b0", core=.15, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=r * .1)

def jige(p, hx, hy, r, yaw, L, rd, ink=12, rim=RIM, load=True):
    """the A-frame back carrier (jige) with a load of firewood: its two poles rise over his shoulders (drawn BEFORE the body)"""
    a = math.radians(yaw)
    for sg in (-1, 1):
        x = hx + sg * r * .95 - math.sin(a) * r * .4
        p.stroke([(x + sg * r * .1, hy - r * 1.4), (x - sg * r * .05, hy + r * 4.5)], r * .14, r * .16, PAL["jige_wood"], taper=(0, 0))
        p.ink(D.taper_poly([(x + sg * r * .1, hy - r * 1.4), (x - sg * r * .05, hy + r * 4.5)], r * .14, r * .16, taper=(0, 0)), ink * .5, INK_W, alpha=.7)
    if load:
        r_ = np.random.default_rng(4)
        for i in range(9):
            y = hy - r * (1.15 - .15 * i); x0 = hx - r * 1.5 + r_.uniform(-.1, .1) * r
            sh = D.taper_poly([(x0, y), (x0 + r * 3.0, y + r_.uniform(-.1, .1) * r)], r * .17, r * .17, taper=(0, 0))
            form(p, sh, mix(PAL["jige_wood"], "#a08060", r_.uniform(0, .5)), light=L, shade="#3a2818", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .5, R=r * .08)

def villager(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", arms=(), legs=None,
             bottom=6.5, ink=13, rim=RIM, **hooks):
    """kind in VILLAGERS: jige_farmer (straw hat, the A-frame jige with firewood, a brown jeogori) | grandma_a, grandma_b (white jeogori
    and chima, buns) | peddler (bobusang: wide straw hat with a white cotton tuft each side, a pack frame) | child_a, child_b (small, plain).
    Faces stay kind: astonished or cheering, never mocking."""
    sp = HSPEC(**dict(dict(brows="calm", mouth="smile"), **(spec or {})))
    if kind == "jige_farmer":
        def hf(p_, x, y):
            head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
            draw_face(p_, x, y, r, yaw, pitch, sp, ink)
            for sg in (-1, 1):
                pts = [on_ball(x, y, r * 1.01, sg * lo, la, yaw, pitch) for lo, la in ((3, -24), (14, -26), (22, -31))]
                if pts[1][2] > .1: p_.stroke([q_[:2] for q_ in pts], r * .06, r * .02, "#2a2226", taper=(.2, .7))
            straw_hat(p_, x, y, r, yaw, pitch, L, rd, ink, rim)
            return {}
        return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, "#9a8466", "#5a4a3a", arms=arms, bottom=bottom, ink=ink, rim=rim, legs=legs,
                      leg_col="#d8d0c0", leg_sh="#9a9288", back_fn=lambda p_: jige(p_, hx, hy, r, yaw, L, rd, ink, rim), seed=31)
    if kind in ("grandma_a", "grandma_b"):
        def hf(p_, x, y):
            low_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim, col="#c8c4c4" if kind == "grandma_a" else "#8a8488", pin=False)
            head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=dict(sp, marks=("crow",)), face=False)
            black_hair_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim, col="#c8c4c4" if kind == "grandma_a" else "#8a8488")
            draw_face(p_, x, y, r, yaw, pitch, dict(sp, marks=("crow",)), ink)
            return {}
        return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, "#ece8de", "#aca8b0", collar="#c8c0b0", ribbon="#a89a8a", chima=PAL["laundry_white"] if kind == "grandma_a" else "#c8ccd4",
                      arms=arms, bottom=bottom, w=1.02, hunch=.2, ink=ink, rim=rim, seed=33 if kind == "grandma_a" else 35)
    if kind == "peddler":
        def hf(p_, x, y):
            head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
            draw_face(p_, x, y, r, yaw, pitch, sp, ink)
            straw_hat(p_, x, y, r, yaw, pitch, L, rd, ink, rim, tufts=True, wide=1.8)
            return {}
        return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, "#c8c0ae", "#88806e", arms=arms, bottom=bottom, ink=ink, rim=rim, legs=legs,
                      back_fn=lambda p_: jige(p_, hx, hy, r, yaw, L, rd, ink, rim, load=False), seed=37)
    # children
    def hf(p_, x, y):
        head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=dict(sp, lid=0.0), face=False)
        if kind == "child_a":
            fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - 28)
            paint_hair(p_, x, y, r, yaw, pitch, PAL["braid"], fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.04, locks=0, seed=6, shade="#08060a")
        else:
            black_hair_bun(p_, x, y, r, yaw, pitch, L, rd, ink, rim, bun=None, pigtails=True)
        draw_face(p_, x, y, r, yaw, pitch, dict(sp, lid=0.0), ink)
        return {}
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, "#e0d4bc" if kind == "child_a" else "#e6cfc0", "#a09080", arms=arms, bottom=bottom,
                  w=.85, ink=ink, rim=rim, legs=legs, leg_col="#d8ccb4", leg_sh="#9a8e7a", seed=39, child=True)


# ====================================================================== THE MODERN FIGURES (the lesson: straight, warm)
def modern(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", outfit=None, arms=(),
           bottom=6.5, ink=13, rim=RIM, letter=False, **hooks):
    """kind in MODERN: diag_man (about 50, short grey hair, a grey cardigan over a pale shirt) | diag_woman (about 50, dark bob, the
    TEAL RAIN JACKET) | layoff_woman (about 35, ponytail; outfit 'blouse' (pale blue) | 'apron' (the rust apron over it)) | customer.
    Both diagnosis figures wear the SAME plain white wristband: pass wristband=True on an arm dict (it wraps that arm's wrist).
    No logos, no writing anywhere."""
    sp = HSPEC(**dict(dict(brows="calm", mouth="flat", lid=.12), **(spec or {})))
    col, sh = {"diag_man": (PAL["cardigan"], "#4e5056"), "diag_woman": (PAL["rain_jacket"], "#16484e"),
               "layoff_woman": (PAL["blouse"], "#8a96aa"), "customer": ("#6a7a5a", "#3a4630")}[kind]
    hair = {"diag_man": ("#a8a4a4", 30), "diag_woman": ("#3a2a26", 20), "layoff_woman": ("#2a1e1c", 28), "customer": ("#3a3030", 30)}[kind]
    def hf(p_, x, y):
        if kind == "layoff_woman":       # the ponytail first: the ball head covers what is behind it
            c = head_pt(x, y, r, 0, .3, -1.05, yaw, pitch)
            p_.stroke([(c[0], c[1]), (c[0] + r * .2, c[1] + r * .6), (c[0] + r * .1, c[1] + r * 1.1)], r * .3, r * .1, hair[0], taper=(.1, .6))
        head(p_, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
        if kind == "diag_woman":
            fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 70, 30 - np.abs(lon) * .1, -30))
            paint_hair(p_, x, y, r, yaw, pitch, hair[0], fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.08, locks=5, seed=8)
        else:
            fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 60, hair[1] + 4 - np.abs(lon) * .08, hair[1] - 6))
            paint_hair(p_, x, y, r, yaw, pitch, hair[0], fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.05, locks=5, seed=9)
        draw_face(p_, x, y, r, yaw, pitch, sp, ink)
        return {}
    def top_detail(p_, bm):
        X = lambda u: _yx(hx, r, yaw, u)
        if kind == "diag_man":
            v = poly([(X(-.45), hy + r * .8), (X(.45), hy + r * .8), (X(.05), hy + r * 2.4)])
            p_.flat(v, "#dfe4ea", clip=bm); p_.ink(v, ink * .5, INK_W, clip=bm)
            p_.stroke([(X(.05), hy + r * 2.4), (X(.1), hy + r * 7)], ink * .5, ink * .5, INK_W, clip=bm, taper=(0, 0))
            for j in range(4): p_.flat(ellipse(X(.18), hy + r * (2.8 + .8 * j), r * .05, r * .05), "#d8d4cc", clip=bm)
            knit(p_, bm, (int(hx - 3 * r), int(hy + r), int(hx + 3 * r), int(min(H, hy + r * bottom))), "#3e4046", step=int(max(10, r * .13)), a=.18)
        elif kind == "diag_woman":
            p_.stroke([(X(0), hy + r * .9), (X(.05), hy + r * 9)], ink * .5, ink * .5, "#0e2a2e", clip=bm, taper=(0, 0))   # zip
            hood = spline([(X(-1.0), hy + r * .95), (X(-.4), hy + r * .7), (X(.4), hy + r * .7), (X(1.0), hy + r * .95), (X(.5), hy + r * 1.25), (X(-.5), hy + r * 1.25)], t=.6)
            form(p_, hood, col, light=L, shade=sh, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .7, R=r * .3, clip=bm)
            p_.add(ellipse(X(-.6), hy + r * 2.2, r * .25, r * .9, rot=-15), "#ffffff", alpha=.25, blur=r * .1, clip=bm)   # the rain-cloth sheen
        elif kind == "layoff_woman":
            col_ = poly([(X(-.5), hy + r * .8), (X(0), hy + r * 1.4), (X(.5), hy + r * .8), (X(.45), hy + r * 1.05), (X(0), hy + r * 1.7), (X(-.45), hy + r * 1.05)])
            p_.flat(col_, "#eef2f8", clip=bm); p_.ink(col_, ink * .5, INK_W, clip=bm)
            if outfit == "apron":
                ap = poly([(X(-.85), hy + r * 1.6), (X(.85), hy + r * 1.6), (X(1.1), hy + r * 9), (X(-1.1), hy + r * 9)])
                form(p_, ap, PAL["apron_rust"], light=L, shade=_sh(PAL["apron_rust"], .45), core=.1, rim=rim, rim_dir=rd, rim_px=6, ink=ink * .7, R=r)
                for sg in (-1, 1): p_.stroke([(X(sg * .8), hy + r * 1.62), (X(sg * .45), hy + r * .85)], r * .07, r * .07, PAL["apron_rust"], taper=(0, 0))
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    arms2 = []
    for ar in arms:
        ar = dict(ar); ar.setdefault("wide", 1.0)
        if ar.get("wristband"):
            prev = ar.get("hold")
            def hb(p_, hand, prev=prev, hr=ar.get("hr", r * .3)):
                wristband(p_, hand[0], hand[1] - hr * .95, hr, L, rd)
                if prev: prev(p_, hand)
            ar["hand_under"] = hb
        arms2.append(ar)
    lc = hooks.get("leg_col") or {"diag_man": "#4a4e5a", "diag_woman": "#2e3444", "layoff_woman": "#3a4a6a", "customer": "#4a4a44"}[kind]
    return person(p, hx, hy, r, yaw, pitch, L, rd, hf if hooks.get("head", True) else None, col, sh, arms=arms2, bottom=bottom, ink=ink, rim=rim, front_fn=top_detail,
                  modern=lambda p_, bm: None, seed=41, wide=1.0, legs=hooks.get("legs"), leg_col=lc, leg_sh=hooks.get("leg_sh") or _sh(lc, .45),
                  ground=hooks.get("ground"), feet=hooks.get("feet", "shoe"), back_fn=hooks.get("back_fn"))

def wristband(p, x, y, hr, L=(-.4, -.5, .75), rd=(1, -.3), ink=8):
    """the plain white hospital wristband (no writing)"""
    b = ellipse(x, y, hr * .95, hr * .32)
    form(p, b, PAL["wristband"], light=L, shade="#b8bcc4", core=.15, rim=RIM, rim_dir=rd, rim_px=2, ink=ink * .6, R=hr * .2)


# ====================================================================== THE JUPAN (the running device)
def jupan(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), state=None, second=False, ink=None, rim=RIM, tilt=0.0, fallback=None, hi=None, **hooks):
    """the old man's wooden abacus (jupan), NO characters or marks on it. (x, y) its centre, w its width in px (the long side), ang its turn
    on screen (degrees, clockwise). REDRAWN 2026-12-11 (lead: the 12-bead rods read as a ladder): FIVE rods across the frame, each with ONE
    upper bead above a heavy crossbeam and FOUR below it; fat bicone beads (diamond profile) about 1/6 of the width, warm wood with a
    highlight and a dark outline, clear gaps between them. A COUNTED bead sits AGAINST the crossbeam (lower beads pushed up, the upper
    bead pushed down = 5). The count is read as on a real jupan: rods 0-1 = YEARS (tens, units), rod 2 at rest (the divider), rods 3-4 =
    MONTHS (tens, units). state = jupan_state(years, months, ...); floats slide the next bead part-way (2.5 = the third bead half-way to
    the beam: the flick in-betweens). second=True: the second jupan (paler new wood). tilt: the frame seen tipped away (0 flat .. .6).
    fallback: accepted for the old signature, no longer used. Height = about .8 w.
    hi=(rod, bead) or a list of them: the COUNT HIGHLIGHT, a pale warm-yellow glow ring round that bead (rod 0..4; bead 0 = the upper bead,
    1..4 = the lower beads from the beam down), drawn over everything; show it for ~6 frames on the frame the count is spoken, with
    bead_clack() ticks. Default None = no highlight (unchanged output).
    Returns dict(beads=[(x, y, rod, i)] (rod 'y' | 'm' | '-'), ends=[(x, y)] (the two side bars), box=(x0, y0, x1, y1), hand_at=(x, y)
    (the next years bead to move), beam=[(x, y), (x, y)] (the crossbeam's ends))."""
    st = state or jupan_state(0, 0)
    ink = ink if ink is not None else max(3.0, w * .014)
    n = 5
    bt = w * .05                                       # frame bar
    pc = (w - 2 * bt) / n                              # rod pitch
    bw = pc * .94; bh = bw * .5; pitch = bh * 1.14; bmt = bh * .55
    inner_h = 7 * pitch + bmt
    hgt = inner_h + 2 * bt
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    vy = 1 - tilt * .45
    def T(u, v): return (x + u * ca - v * vy * sa, y + u * sa + v * vy * ca)
    wood = mix(PAL["jupan_wood"], "#c8a878", .25) if second else PAL["jupan_wood"]
    frame = mix(PAL["jupan_frame"], "#a88050", .25) if second else PAL["jupan_frame"]
    hw, hh = w / 2, hgt / 2
    vt, vb = -hh + bt, hh - bt
    beam0 = vt + 2 * pitch; beam1 = beam0 + bmt
    # the back (dark lip for thickness), a PALE board behind the beads so the dark outlines read, a soft shade under the top bar
    p.flat(poly([T(-hw, -hh + w * .015), T(hw, -hh + w * .015), T(hw, hh + w * .03), T(-hw, hh + w * .03)]), _sh(frame, .55))
    board = "#eadfc6" if not second else "#f2ead6"     # a pale cream board: the dark-outlined wood beads stand off it at phone size
    p.flat(poly([T(-hw + bt, vt), T(hw - bt, vt), T(hw - bt, vb), T(-hw + bt, vb)]), board)
    p.multiply(poly([T(-hw + bt, vt), T(hw - bt, vt), T(hw - bt, vt + bt * .9), T(-hw + bt, vt + bt * .9)]), (.72, .64, .6), alpha=.8, blur=3)
    p.multiply(poly([T(-hw + bt, beam1), T(hw - bt, beam1), T(hw - bt, beam1 + bt * .7), T(-hw + bt, beam1 + bt * .7)]), (.72, .64, .6), alpha=.7, blur=3)
    # the rods
    us = [-hw + bt + pc * (k + .5) for k in range(n)]
    for u in us:
        p.stroke([T(u, vt), T(u, vb)], max(2, w * .014), max(2, w * .014), "#2a1c14", taper=(0, 0))
        p.stroke([T(u - w * .003, vt), T(u - w * .003, vb)], max(1, w * .004), max(1, w * .004), "#c09868", alpha=.55, taper=(0, 0))
    # the beads
    bead_col, bead_sh, bead_hi = (("#94582e", "#341608", "#ffd29a") if second else ("#7a3e1e", "#220a04", "#f6b870"))
    def bead(u, v):
        sh = spline([T(u - bw * .5, v), T(u - bw * .2, v - bh * .5), T(u + bw * .2, v - bh * .5), T(u + bw * .5, v), T(u + bw * .2, v + bh * .5),
                     T(u - bw * .2, v + bh * .5)], t=.22)
        form(p, sh, bead_col, light=L, shade=bead_sh, core=.12, grad=.85, rim=bead_hi, rim_dir=rd, rim_px=max(2, bw * .06), ink=ink * .8,
             R=bh * .5, spec=(.3, 14))
        p.stroke([T(u - bw * .44, v + bh * .02), T(u + bw * .44, v + bh * .02)], max(1, bh * .07), max(1, bh * .07), bead_sh, alpha=.55, taper=(.25, .25))
        p.stroke([T(u - bw * .3, v - bh * .14), T(u + bw * .12, v - bh * .33)], max(1.5, bh * .1), max(1, bh * .05), bead_hi, alpha=.75, taper=(.2, .5))
        return T(u, v)
    def digit(val):
        val = max(0.0, float(val))
        up = 1.0 if val >= 5 else max(0.0, val - 4.0)
        lo = (val - 5.0) if val >= 5 else min(val, 4.0)
        return up, lo
    yv, mv = float(st["years"]), float(st["months"])
    vals = [math.floor(yv / 10), yv - 10 * math.floor(yv / 10), 0.0, math.floor(mv / 10), mv - 10 * math.floor(mv / 10)]
    names = ["y", "y", "-", "m", "m"]
    loc = []                                                       # each bead's (u, v) in the frame's own coordinates
    out = dict(beads=[], ends=[T(-hw, 0), T(hw, 0)], box=None, hand_at=None, beam=[T(-hw, (beam0 + beam1) / 2), T(hw, (beam0 + beam1) / 2)])
    for k, u in enumerate(us):
        up, lo = digit(vals[k])
        v_up = (beam0 - pitch * 1.5) + pitch * up                  # rest at the top, counted against the beam
        out["beads"].append(bead(u, v_up) + (names[k], 0)); loc.append((u, v_up))
        for b in range(4):
            fk = min(1.0, max(0.0, lo - b))
            v_c = beam1 + pitch * (b + .5); v_r = beam1 + pitch * (b + 1.5)
            out["beads"].append(bead(u, v_r + (v_c - v_r) * fk) + (names[k], b + 1)); loc.append((u, v_r + (v_c - v_r) * fk))
        if k == 1:
            b_next = int(min(3, max(0, math.floor(lo))))
            out["hand_at"] = T(u, beam1 + pitch * (b_next + 1.5))
    # the crossbeam (heavy) and the frame bars, over the rod ends
    for (u0, v0, u1, v1, R_) in ((-hw + bt * .6, beam0, hw - bt * .6, beam1, bmt * .5), (-hw, -hh, hw, vt, bt * .6), (-hw, vb, hw, hh, bt * .6),
                                 (-hw, -hh, -hw + bt, hh, bt * .6), (hw - bt, -hh, hw, hh, bt * .6)):
        bar = poly([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)])
        form(p, bar, frame, light=L, shade=_sh(frame, .45), core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .75, R=R_)
        p.stroke([T(u0 + bt * .3, v0 + (v1 - v0) * .3), T(u1 - bt * .3, v0 + (v1 - v0) * .3)], max(1, w * .004), max(1, w * .004), mix(frame, "#e8c890", .35), alpha=.4)
    if hi:
        his = [hi] if isinstance(hi[0], (int, np.integer)) else list(hi)
        groups = {}
        for rod_i, bead_i in his:
            idx = int(rod_i) * 5 + int(bead_i)
            if 0 <= idx < len(loc): groups.setdefault(int(rod_i), []).append(loc[idx])
        for rod_i, pts_ in groups.items():                         # one rounded ring round the highlighted beads of each rod
            u0 = pts_[0][0]; va, vb_ = min(q[1] for q in pts_), max(q[1] for q in pts_)
            rx, ry = bw * .64, bh * .82
            ring = [T(u0 + rx * math.cos(a_), vb_ + ry * math.sin(a_)) for a_ in np.linspace(0, math.pi, 31)] + \
                   [T(u0 + rx * math.cos(a_), va + ry * math.sin(a_)) for a_ in np.linspace(math.pi, 2 * math.pi, 31)]
            ring = ring + ring[:2]
            p.stroke(ring, max(4, bh * .5), max(4, bh * .5), "#fff0a0", alpha=.55, taper=(0, 0), blur=max(2, bh * .25))
            p.stroke(ring, max(2, bh * .14), max(2, bh * .14), "#fff6c8", alpha=.95, taper=(0, 0))
        out["hi"] = his
    xs = [T(u, v)[0] for u in (-hw, hw) for v in (-hh, hh)]; ys = [T(u, v)[1] for u in (-hw, hw) for v in (-hh, hh)]
    out["box"] = (min(xs), min(ys), max(xs), max(ys))
    return out

def bead_clack(p, x, y, s=30, col="#3a2a20", a=.9):
    """the drawn clack: two small ink ticks where a bead hits the bar (never a sound)"""
    for dx, dy in ((-1, -1), (1, -1.3)):
        p.stroke([(x + dx * s * .4, y + dy * s * .4), (x + dx * s * 1.0, y + dy * s * 1.0)], s * .16, s * .06, col, alpha=a, taper=(.1, .6))


# ====================================================================== props: quilt, yo + begae, soban, sandals, laundry, the modern props
def quilt(p, x, y, w, h, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), view="top", ink=10, rim=RIM, flat=0.0, collar=True, wrinkle=.6, seed=0):
    """the ibul: a thick padded cotton quilt in WARM PERSIMMON ORANGE, pattern-free, its white cotton collar band at the top edge.
    view 'top' (a rounded slab seen from above, (x, y) its centre, w x h) | 'side' (a soft hump: (x, y) the middle of its base).
    flat 0..1: thinner padding (frail: the quilt flatter). Returns the mask."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    r_ = np.random.default_rng(seed)
    if view == "top":
        pts = [T(-w / 2 + w * .03 * r_.uniform(-1, 1), -h / 2), T(0, -h / 2 - h * .01), T(w / 2, -h / 2 + h * .02), T(w / 2 + w * .02, 0), T(w / 2 - w * .01, h / 2),
               T(0, h / 2 + h * .015), T(-w / 2, h / 2 - h * .01), T(-w / 2 - w * .02, 0)]
        sh = spline(pts, t=.35)
    else:
        sh = spline([T(-w / 2, 0), T(-w * .45, -h * .7), T(-w * .2, -h * (1 - .3 * flat)), T(w * .2, -h * (.92 - .3 * flat)), T(w * .46, -h * .6), T(w / 2, 0)], t=.5)
    m = form(p, sh, PAL["quilt"], light=L, shade=PAL["quilt_sh"], core=.05, core_soft=3, grad=.9, rim=rim, rim_dir=rd, rim_px=10, ink=ink,
             R=min(w, h) * (.45 - .25 * flat), bounce="#c0704a", bounce_k=.3, smooth=.4)
    mf = m.full()
    for i in range(int(6 * wrinkle) + 2):   # soft padding dips: a shadow and a lit ridge
        u = r_.uniform(-.42, .42) * w; v = r_.uniform(-.4, .4) * h
        a0 = T(u - w * .12, v - h * .03); a1 = T(u, v + h * .02); a2 = T(u + w * .12, v - h * .01)
        p.stroke([a0, a1, a2], max(3, min(w, h) * .03), 1, PAL["quilt_sh"], alpha=.45, clip=mf, taper=(.3, .5), blur=2)
        p.stroke([(a0[0], a0[1] - 4), (a1[0], a1[1] - 5)], max(2, min(w, h) * .015), 1, "#ffc08a", alpha=.4, clip=mf, taper=(.3, .5))
    if collar and view == "top":
        band = poly([T(-w / 2 - 4, -h / 2 - 4), T(w / 2 + 4, -h / 2 - 4), T(w / 2 + 4, -h / 2 + h * .11), T(-w / 2 - 4, -h / 2 + h * .1)])
        form(p, band, "#f3efe6", light=L, shade="#b8b2b4", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=0, R=h * .05, clip=mf)
        p.stroke([T(-w / 2, -h / 2 + h * .105), T(w / 2, -h / 2 + h * .11)], ink * .5, ink * .5, INK_W, alpha=.6, clip=mf)
    return m

def mat(p, x, y, w, h, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), view="top", ink=8, rim=RIM, pillow=True, pillow_at=None):
    """the YO mattress (pale cream, thin, padded edges) and the firm rectangular BEGAE pillow with embroidered round end-caps.
    view 'top' (from above; (x, y) the yo centre, the pillow at its top end) | 'side'. Returns dict(pillow=(x, y))."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    if view == "top":
        yo = spline([T(-w / 2, -h / 2), T(w / 2, -h / 2), T(w / 2, h / 2), T(-w / 2, h / 2)], t=.12)
        contact(p, x, y + h * .02, w * .55, h * .53, alpha=.6, blur=14)
        m = form(p, yo, PAL["yo"], light=L, shade="#b4a88e", core=.05, core_soft=3, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=w * .12, flat=.6)
        mf = m.full()
        for j in (-1, 1):   # the stitched border
            p.stroke([T(j * (w / 2 - w * .06), -h / 2 + h * .03), T(j * (w / 2 - w * .06), h / 2 - h * .03)], 2.5, 2.5, "#b8a888", alpha=.6, clip=mf, taper=(0, 0))
        out = dict(pillow=pillow_at or T(0, -h / 2 + h * .1))
        if pillow: begae(p, *out["pillow"], w * .62, ang=ang, L=L, rd=rd, ink=ink, rim=rim, view="top")
        return out
    yo = spline([T(-w / 2, 0), T(-w / 2, -h), T(w / 2, -h), T(w / 2, 0)], t=.2)
    form(p, yo, PAL["yo"], light=L, shade="#b4a88e", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=h)
    out = dict(pillow=pillow_at or T(-w / 2 + w * .12, -h * 1.6))
    if pillow: begae(p, *out["pillow"], w * .2, ang=ang, L=L, rd=rd, ink=ink, rim=rim, view="side")
    return out

def begae(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, view="top"):
    """the firm rectangular pillow: a cream cotton bolster with ROUND EMBROIDERED END-CAPS (red ground, a plain rosette, no characters)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    hgt = w * .34
    body = spline([T(-w / 2, -hgt / 2), T(w / 2, -hgt / 2), T(w / 2, hgt / 2), T(-w / 2, hgt / 2)], t=.25)
    form(p, body, PAL["begae"], light=L, shade="#8a7650", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=hgt * .5)
    for sg in (-1, 1):
        c = T(sg * w * .47, 0); er = hgt * .52
        cap = ellipse(c[0], c[1], er * .42, er, rot=ang)
        form(p, cap, PAL["begae_cap"], light=L, shade=_sh(PAL["begae_cap"], .4), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=er * .3)
        for k in range(6):   # the rosette: petals of thread
            t = k * math.pi / 3
            p.flat(ellipse(c[0] + math.sin(t) * er * .18 * ca, c[1] + math.cos(t) * er * .45, er * .09, er * .16, rot=ang + math.degrees(t) * .2), "#f0d080", alpha=.9)
        p.flat(ellipse(c[0], c[1], er * .1, er * .14, rot=ang), "#3a6a8a")

def soban(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, view=.35, bowl=True, steam=0.0, f=0, fresh=True, eaten=0.0):
    """the low round tray-table (soban) with its rim and short legs, a white bowl of RICE PORRIDGE (juk) and a spoon. (x, y) the centre of
    the table top; view = the top ellipse's height/width (.15 side-on .. 1 from above). steam 0..1 (the steam puffs move with f)."""
    rx, ry = w / 2, w / 2 * view
    lh = w * .28 * math.sqrt(max(0.0, 1 - view * view))
    for sg in (-1, 1):   # legs (two visible, curved)
        lx = x + sg * rx * .62
        lg = spline([(lx - w * .03, y + ry * .3), (lx + w * .03, y + ry * .3), (lx + sg * w * .04 + w * .02, y + ry * .3 + lh), (lx + sg * w * .04 - w * .03, y + ry * .3 + lh)], t=.3)
        form(p, lg, PAL["soban"], light=L, shade=_sh(PAL["soban"], .5), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=w * .03)
    contact(p, x, y + ry * .3 + lh, rx * 1.0, ry * .45 + 4, alpha=.5, blur=10)
    side = poly([(x - rx, y), (x + rx, y), (x + rx, y + w * .05), (x - rx, y + w * .05)])
    form(p, D.path_union(side, ellipse(x, y + w * .05, rx, ry)), _sh(PAL["soban"], .2), light=L, shade=_sh(PAL["soban"], .55), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=w * .05)
    top = ellipse(x, y, rx, ry)
    m = form(p, top, PAL["soban"], light=L, shade=_sh(PAL["soban"], .4), core=.05, core_soft=3, grad=.6, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=w * .5, flat=.7, spec=(.12, 12))
    p.ink(ellipse(x, y, rx * .9, ry * .9), max(2, ink * .4), _sh(PAL["soban"], .5), alpha=.6)
    for k in range(4):   # wood grain
        p.stroke([(x - rx * .7, y - ry * .5 + k * ry * .32), (x + rx * .7, y - ry * .4 + k * ry * .3)], 1.5, 1.5, _sh(PAL["soban"], .3), alpha=.35, clip=m.full())
    if bowl:
        bw = w * .34; by = y - ry * .05
        bb = spline([(x - bw / 2, by), (x + bw / 2, by), (x + bw * .3, by + bw * .32), (x - bw * .3, by + bw * .32)], t=.5)
        form(p, bb, "#f2efe8", light=L, shade="#a8a4b0", core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=bw * .3)
        p.stroke([(x - bw * .48, by + bw * .1), (x + bw * .48, by + bw * .1)], bw * .03, bw * .03, "#5a7a9a", alpha=.7)
        p.flat(ellipse(x, by, bw / 2, bw / 2 * view), "#d8d2c8")
        pr = ellipse(x, by + bw * .02, bw * .44, bw * .44 * view)
        form(p, pr, PAL["porridge"], light=L, shade="#c8b898", core=.1, rim=None, ink=0, R=bw * .2, flat=.5)
        if eaten <= 0:
            for k in range(5):
                p.flat(ellipse(x + (k - 2) * bw * .08, by + bw * .02 + ((k * 37) % 5 - 2) * bw * .02 * view, bw * .03, bw * .02), "#fbf8f0", alpha=.8)
        p.ink(ellipse(x, by, bw / 2, bw / 2 * view), max(2, ink * .5), INK_W, alpha=.8)
        sx = x + rx * .55
        p.stroke([(sx, y + ry * .1), (sx + w * .02, y - ry * .6)], w * .02, w * .015, "#a8a8a0", taper=(0, 0))   # the spoon
        p.flat(ellipse(sx, y + ry * .2, w * .03, w * .02), "#c8c8c0")
        if steam > 0:
            for k in range(3):
                t = ((f * .012 + k / 3.0) % 1.0)
                sx2 = x + (k - 1) * bw * .2 + math.sin(f * .05 + k) * bw * .08; sy = by - bw * .1 - t * bw * 1.4
                p.add(ellipse(sx2, sy, bw * (.08 + .1 * t), bw * (.12 + .12 * t)), "#ffffff", alpha=steam * .4 * (1 - t) * min(1, t * 4), blur=bw * .06)
    return m

def sandals_pair(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, ang=-10, leaves=0.0, frost=0.0, seed=0):
    """his straw sandals (jipsin) paired neatly on the step stone (the daetdol), toes out; leaves / frost collect on them (0..1)"""
    for k, dx in ((0, -.42), (1, .42)):
        cx = x + dx * s; ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        sh = spline([(cx - s * .25, y - s * .55), (cx + s * .25, y - s * .55), (cx + s * .3, y + s * .3), (cx, y + s * .55), (cx - s * .3, y + s * .3)], t=.6)
        m = form(p, sh, PAL["sandal"], light=L, shade=_sh(PAL["sandal"], .4), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=s * .2)
        p.flat(ellipse(cx, y - s * .05, s * .17, s * .35), _sh(PAL["sandal"], .45))
        for j in range(6):
            p.stroke([(cx - s * .27, y - s * .45 + j * s * .17), (cx + s * .27, y - s * .45 + j * s * .17)], 2, 2, _sh(PAL["sandal"], .3), alpha=.6, clip=m.full())
    r_ = np.random.default_rng(seed)
    for i in range(int(leaves * 7)):
        lx, ly = x + r_.uniform(-.8, .8) * s, y + r_.uniform(-.4, .5) * s
        lf = ellipse(lx, ly, s * .14, s * .07, rot=r_.uniform(0, 180))
        form(p, lf, mix("#c86a2a", "#a89a3a", r_.uniform(0, 1)), light=L, shade="#6a3a1a", rim=None, ink=ink * .4, R=s * .05)
    if frost > 0:
        for i in range(int(frost * 60)):
            p.flat(ellipse(x + r_.uniform(-.8, .8) * s, y + r_.uniform(-.5, .5) * s, 2.5, 2.5), "#f4f8ff", alpha=.8)

def laundry(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, bats=True):
    """a woven laundry basket heaped with white cloth and two wooden laundry bats (bangmangi)"""
    bk = spline([(x - s * .6, y - s * .2), (x + s * .6, y - s * .2), (x + s * .5, y + s * .3), (x - s * .5, y + s * .3)], t=.4)
    m = form(p, bk, "#b89a62", light=L, shade="#6a5230", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink, R=s * .2)
    for j in range(5): p.stroke([(x - s * .55, y - s * .12 + j * s * .09), (x + s * .55, y - s * .12 + j * s * .09)], 2, 2, "#7a6038", alpha=.6, clip=m.full())
    form(p, spline([(x - s * .55, y - s * .2), (x - s * .3, y - s * .5), (x + s * .1, y - s * .42), (x + s * .5, y - s * .55), (x + s * .58, y - s * .2)], t=.7),
         PAL["laundry_white"], light=L, shade="#a8a8b4", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=s * .2)
    if bats:
        for k, dx in ((0, .3), (1, .5)):
            bx = x + s * dx
            p.stroke([(bx, y - s * .5), (bx + s * .15, y - s * 1.0)], s * .12, s * .1, "#a07a4a", taper=(0, .1))
            p.ink(D.taper_poly([(bx, y - s * .5), (bx + s * .15, y - s * 1.0)], s * .12, s * .1, taper=(0, .1)), ink * .5, INK_W)

def letter(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, folded=True):
    """the blank folded letter (no writing, no logo): a cream sheet folded in three, the fold lines in soft shadow"""
    hgt = w * .66; ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    sh = poly([T(-w / 2, -hgt / 2), T(w / 2, -hgt / 2), T(w / 2, hgt / 2), T(-w / 2, hgt / 2)])
    m = form(p, sh, PAL["letter"], light=L, shade="#b8b4b0", core=.05, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=w * .1, flat=.7)
    if folded:
        for v in (-hgt / 6, hgt / 6):
            p.stroke([T(-w / 2, v), T(w / 2, v)], 2.5, 2.5, "#a8a4a0", alpha=.7, clip=m.full(), taper=(0, 0))
            p.multiply(poly([T(-w / 2, v), T(w / 2, v), T(w / 2, v + hgt * .06), T(-w / 2, v + hgt * .06)]), (.88, .86, .9), alpha=.6, clip=m.full())
    return m

def box(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, stall=0.0, contents=True):
    """the plain cardboard box (kraft, no logo) of desk things (a mug, a small plant, a desk lamp); stall 0..1 turns it into the counter
    of a small street-food stall (a cloth over the top, paper food trays, a cloth awning above)"""
    hgt = w * .62; d = w * .25
    contact(p, x, y + hgt / 2, w * .62, d * .4, alpha=.6, blur=10)
    fr = poly([(x - w / 2, y - hgt / 2), (x + w / 2, y - hgt / 2), (x + w / 2, y + hgt / 2), (x - w / 2, y + hgt / 2)])
    tp = poly([(x - w / 2, y - hgt / 2), (x + w / 2, y - hgt / 2), (x + w / 2 - d * .6, y - hgt / 2 - d), (x - w / 2 + d * .6, y - hgt / 2 - d)])
    if contents and stall < .5:
        lx = x + w * .2
        p.stroke([(lx, y - hgt / 2), (lx + w * .05, y - hgt / 2 - w * .45), (lx - w * .15, y - hgt / 2 - w * .55)], w * .03, w * .03, "#3a3a40", taper=(0, 0))
        form(p, ellipse(lx - w * .2, y - hgt / 2 - w * .5, w * .12, w * .07, rot=20), "#3a4a5a", light=L, shade="#1a2430", rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=w * .05)
        form(p, ellipse(x - w * .25, y - hgt / 2 - w * .12, w * .1, w * .14), "#4a7a3a", light=L, shade="#24401c", rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=w * .06)
        form(p, poly([(x - w * .05, y - hgt / 2 - w * .16), (x + w * .1, y - hgt / 2 - w * .16), (x + w * .09, y - hgt / 2), (x - w * .04, y - hgt / 2)]), "#e8e4dc", light=L, shade="#a8a4a8", rim=rim, rim_dir=rd, rim_px=2, ink=ink * .6, R=w * .04)
    form(p, tp, _sh(PAL["box_kraft"], .35), light=L, shade=_sh(PAL["box_kraft"], .6), rim=None, ink=ink * .7, R=w * .1)
    m = form(p, fr, PAL["box_kraft"], light=L, shade=_sh(PAL["box_kraft"], .4), core=.05, rim=rim, rim_dir=rd, rim_px=5, ink=ink, R=w * .3, flat=.6)
    p.stroke([(x - w / 2, y - hgt / 2 + hgt * .1), (x + w / 2, y - hgt / 2 + hgt * .1)], 4, 4, _sh(PAL["box_kraft"], .3), alpha=.6, clip=m.full())
    p.stroke([(x - w * .12, y - hgt * .1), (x + w * .12, y - hgt * .1)], hgt * .1, hgt * .1, _sh(PAL["box_kraft"], .45), alpha=.8, taper=(.3, .3))   # hand hole
    if stall > 0:
        a = min(1.0, stall)
        cl = poly([(x - w * .56, y - hgt / 2 - d * .2), (x + w * .56, y - hgt / 2 - d * .2), (x + w * .54, y - hgt * .1), (x - w * .54, y - hgt * .12)])
        form(p, cl, "#e8dcc4", light=L, shade="#a89880", rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .1, alpha=a)
        for k in (-1, 1):
            tx = x + k * w * .22; ty = y - hgt / 2 - d * .45
            form(p, ellipse(tx, ty, w * .14, w * .05), "#f0ece4", light=L, shade="#b0aca8", rim=rim, rim_dir=rd, rim_px=2, ink=ink * .5, R=w * .03, alpha=a)
            for j in range(3): p.flat(ellipse(tx + (j - 1) * w * .05, ty - w * .015, w * .03, w * .022), "#c86a3a", alpha=a)
    return m


def quilt_lump(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=10, rim=RIM, hand=None, hr=None, seed=0):
    """the persimmon quilt landed over someone seated (37): a soft cone-topped lump, the white collar band slipping off one side; (x, y) the
    middle of its base, w its width. hand=(x, y): a small ball hand poking up out of the top (hr its radius). Returns the mask."""
    r_ = np.random.default_rng(seed); h = w * .78
    sh = spline([(x - w * .5, y), (x - w * .46, y - h * .45), (x - w * .22, y - h * .88), (x + w * .02, y - h), (x + w * .26, y - h * .84),
                 (x + w * .47, y - h * .42), (x + w * .52, y), (x, y + w * .04)], t=.55)
    if hand is not None:
        hr = hr or w * .07
        sleeve(p, (x + w * .02, y - h * .9), hand, L, rd, hr, ink=ink, col=PAL["boy_jacket"], shade="#9c8a74", rim=rim)
    m = form(p, sh, PAL["quilt"], light=L, shade=PAL["quilt_sh"], core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=8, ink=ink, R=w * .4)
    mf = m.full()
    for j in range(4):
        a0 = x + w * r_.uniform(-.35, .3)
        p.stroke([(a0, y - h * r_.uniform(.6, .9)), (a0 + w * r_.uniform(-.1, .1), y - h * .4), (a0 + w * r_.uniform(-.15, .15), y - h * .05)], w * .03, w * .01,
                 PAL["quilt_sh"], alpha=.55, clip=mf, taper=(.3, .4))
    band = poly([(x - w * .5, y - h * .05), (x - w * .3, y - h * .55), (x - w * .2, y - h * .5), (x - w * .38, y + w * .01)])
    p.flat(band, "#f2ece0", clip=mf); p.ink(band, ink * .5, INK_W, clip=mf)
    contact(p, x, y, w * .55, w * .06, alpha=.5, blur=w * .03)
    return m


def prop(name, p, *a, **k):
    """the props by name: 'quilt', 'mat', 'begae', 'soban', 'stick' (walking_stick), 'sandals', 'laundry', 'letter', 'box', 'jige',
    'wristband', 'jupan', 'clack'"""
    fn = dict(quilt=quilt, mat=mat, begae=begae, soban=soban, stick=walking_stick, sandals=sandals_pair, laundry=laundry, letter=letter,
              box=box, wristband=wristband, jupan=jupan, clack=bead_clack, lump=quilt_lump)[name]
    return fn(p, *a, **k)


# ============================================================================================================================
# ====================================================================== THE PASS: one 3D layout (A)
# ============================================================================================================================
class PCam(Cam):
    """the layouts' camera: world +x is screen RIGHT when looking north (+z); y up. up=(0, 0, 1) for a straight-down lens."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        super().__init__(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll)
        self.r = -self.r

# The pass in metres. North (+z) is UP the slope. The village lies at the foot (z < 0) along a lane that continues the footpath south;
# the slope is a concave climb to the rounded crest at z = 70 (CREST_H m up), hills rising on both sides (a saddle: a PASS, never a round mound).
CREST_Z, CREST_H = 70.0, 30.0
STONE_Z = 46.5                      # THE ONE GREY STONE: a third of the way down from the crest, in the path
STREAM_Z = -3.5
HOUSE = dict(x=-9.0, z=-15.0, w=7.0, d=4.2, face=1)     # the old man's house: front wall facing the lane (+x)
def path_x(z):
    z = np.asarray(z, np.float64)
    return 2.6 * np.sin(z / 17.0) + 1.2 * np.sin(z / 7.3 + 1.0) * np.clip(z / 20.0, 0, 1)

def _hp(z):
    """the slope profile: flat village (z < 0), a CONCAVE climb (z ** 1.5: from anywhere on the path the crest stays in view), a rounded
    crest at CREST_Z, then the far side falling away"""
    z = np.asarray(z, np.float64); H0 = CREST_H / (1 + 4.5 / 64); s = 1.5 * H0 / 64
    up = H0 * np.clip(z / 64.0, 0, 1) ** 1.5
    d = z - 64.0
    cap = H0 + s * d - s * d * d / 12.0
    d2 = np.maximum(z - 76.0, 0)
    far = H0 - s * d2 + .004 * d2 * d2
    return np.where(z < 64, up, np.where(z < 76, cap, np.maximum(far, H0 - 14)))

def ground_h(x, z):
    """terrain height (m) at world (x, z): the slope profile + the saddle's sides + soft bumps + the stream channel"""
    x = np.asarray(x, np.float64); z = np.asarray(z, np.float64)
    h = _hp(z) + 12.0 * (1 - np.exp(-(x / 50.0) ** 2)) * (1 + .4 * np.clip((z - 20) / 50, 0, 1))
    h = h + .25 * np.sin(x * .31 + z * .17) * np.sin(z * .23 - x * .11) + .12 * np.sin(x * .9) * np.cos(z * .7)
    h = h - .5 * np.exp(-((z - STREAM_Z) / 1.4) ** 2)                                     # the stream bed
    h = h - .06 * np.exp(-((x - path_x(z)) / .9) ** 2) * (z > 0)                          # the trodden path
    return h

def _vnoise(x, z, seed=0, scale=1.0):
    """smooth value noise in world (x, z), -1..1"""
    x = np.asarray(x, np.float64) * scale + seed * 17.3; z = np.asarray(z, np.float64) * scale - seed * 9.1
    xi, zi = np.floor(x), np.floor(z); xf, zf = x - xi, z - zi
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return (v - np.floor(v)) * 2 - 1
    u, v = xf * xf * (3 - 2 * xf), zf * zf * (3 - 2 * zf)
    return (h(xi, zi) * (1 - u) + h(xi + 1, zi) * u) * (1 - v) + (h(xi, zi + 1) * (1 - u) + h(xi + 1, zi + 1) * u) * v

def stone_pos():
    x = float(path_x(STONE_Z)) + .15; return (x, float(ground_h(x, STONE_Z)), STONE_Z)

# light states: direction TO the sun (world), sun colour + strength, ambient (sky fill), sky top/low, glow, haze, grass tint, night
def _sd(az, el):
    """az: degrees from north (+z) toward east (+x); el: degrees above the horizon"""
    a, e = math.radians(az), math.radians(el)
    return unit(np.array([math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e)]))
PASS_SUN = {
    "afternoon_warm":   dict(sun=_sd(-18, 9), sun_col=(1.0, .82, .56), sun_k=1.0, amb=(.5, .56, .66), sky=("#6e9cc8", "#f2d6a8"), glow="#ffd290", haze="#e8dcc4", grass=(1.0, 1.0, 1.0)),
    "afternoon_shadow": dict(sun=_sd(-18, 4.5), sun_col=(1.0, .72, .46), sun_k=.85, amb=(.4, .47, .62), sky=("#5a80b0", "#f0c090"), glow="#ffc070", haze="#c8ccd4", grass=(.92, .96, 1.04), shadow=True),
    "dusk_blue":        dict(sun=_sd(-30, -3), sun_col=(.6, .62, .9), sun_k=.12, amb=(.3, .34, .52), sky=("#2a3868", "#9a8aa8"), glow="#e8a088", haze="#6a7090", grass=(.8, .88, 1.1), night=.5),
    "day_soft":         dict(sun=_sd(30, 35), sun_col=(1.0, .95, .85), sun_k=.8, amb=(.6, .64, .72), sky=("#7aa6d4", "#e4ecf0"), glow="#fff4dc", haze="#dce4e8", grass=(1.0, 1.0, 1.0)),
    "morning_gold":     dict(sun=_sd(12, 10), sun_col=(1.0, .84, .55), sun_k=1.05, amb=(.52, .58, .7), sky=("#78a8d8", "#f8deb0"), glow="#ffe0a0", haze="#f0e4c8", grass=(1.04, 1.02, .94)),
    "morning_high":     dict(sun=_sd(20, 24), sun_col=(1.0, .9, .7), sun_k=1.0, amb=(.56, .62, .72), sky=("#6ea0d4", "#f4e8cc"), glow="#fff0c8", haze="#eae6d8", grass=(1.02, 1.02, .96)),
    "sunset_amber":     dict(sun=_sd(-25, 4), sun_col=(1.0, .66, .36), sun_k=.95, amb=(.48, .44, .52), sky=("#4a5a92", "#f4a058"), glow="#ffb060", haze="#f0b888", grass=(1.06, .94, .8)),
    "dusk_years":       dict(sun=_sd(-30, 2), sun_col=(1.0, .6, .4), sun_k=.7, amb=(.42, .4, .52), sky=("#3e4a80", "#e89a72"), glow="#ffa070", haze="#c89a8a", grass=(1.0, .9, .82)),
    "summer":           dict(sun=_sd(10, 30), sun_col=(1.0, .94, .8), sun_k=1.0, amb=(.56, .62, .72), sky=("#5a96d8", "#dceaf4"), glow="#fff6dc", haze="#dce8ec", grass=(.95, 1.08, .9)),
    "autumn":           dict(sun=_sd(-10, 18), sun_col=(1.0, .82, .58), sun_k=.95, amb=(.54, .54, .6), sky=("#6a94c4", "#f0dcb4"), glow="#ffd8a0", haze="#e8d8c0", grass=(1.25, .88, .55), season="autumn"),
    "winter":           dict(sun=_sd(0, 12), sun_col=(.98, .92, .86), sun_k=.7, amb=(.66, .7, .8), sky=("#8aa4c4", "#e4e8ee"), glow="#fff0e0", haze="#e4e8f0", grass=(1.0, 1.0, 1.0), season="winter"),
    "spring":           dict(sun=_sd(15, 26), sun_col=(1.0, .94, .82), sun_k=.95, amb=(.6, .64, .72), sky=("#7eaedc", "#eef0e8"), glow="#fff4e0", haze="#e8ece6", grass=(1.0, 1.08, .9), season="spring"),
    "sunrise":          dict(sun=_sd(8, 3), sun_col=(1.0, .74, .48), sun_k=1.0, amb=(.5, .5, .62), sky=("#5a78b4", "#f8b888"), glow="#ffc888", haze="#f0c8a8", grass=(1.04, .98, .9)),
}

class Pass:
    """THE PASS as ONE 3D layout: the village at the foot (choga houses with low stone walls, the old man's thatched house with its maru
    porch and paper doors, onggi jars on a jangdokdae, a persimmon tree, the stream with flat washing stones, the jangseung pair at the
    village entrance), the long grassy slope with the footpath, THE ONE GREY STONE a third of the way down, bent red pines at the edges and
    the ridge, the seonangdang cairn and the cloth-tied tree at the crest (drawn straight), layered ridges in haze.
    Pass.cam(name) -> PCam for PASS_CAMS; Pass().render(cam, tod, **opts) -> dict(img (H, W, 3) before the light pass, occl (H, W) all but
    sky, depth (H, W) metres to the terrain (inf = sky), pts {name: (x, y)} (stone, stone_top, cairn, crest, house_door, porch, gate,
    jangseung, stream, sun), L (light dict for light_pass: sun glow, haze), sun_xy, horizon, cam).
    opts: cairn=True (False hides the shrine: shot 1 keeps the crest bare), village=True, pines=True, stone=True, sun=None (a world direction
    to override the tod's), grass_k=1.0 (grass stroke density), shadow_band=None ((z0, z1): a cloud-shadow band across the slope) |
    'auto', hill_shadow=None (0..1: the hill's own shadow reaches down; None = the tod's), season=None, blur=0 (px, for close shots)."""
    CAMS = {
        # name: (eye, target, f[, up])
        "PATH_WALK":     ((None, .55, 37.5), (None, 9.5, 66.0), 1150.0),      # low on the path below the stone, up the slope to the crest
        "STONE_GROUND":  ((None, .12, 45.2), (None, 3.2, 52.0), 900.0),       # lens in the grass just downhill of the stone, worm's-eye
        "SLOPE_HIGH":    ((None, 5.5, 24.0), (None, -.6, 42.0), 1000.0),      # high, downhill, the fall line above him
        "FOOT_TOPDOWN":  ((None, 3.2, 4.0), (None, -1.0, 4.0001), 980.0, (0, 0, 1)),   # straight down on the grass at the foot (TOPDOWN_LOCK)
        "FOOT_SIT":      ((None, .45, 1.5), (None, 9.0, 46.0), 1050.0),       # low at the foot, the slope rising behind to the stone
        "FACE_CLOSE":    ((None, 1.6, 1.0), (None, 4.5, 30.0), 1300.0),       # close on his face, the slope's edge and sky behind
        "VILLAGE_STREAM": ((9.5, .7, -7.5), (2.0, 7.0, 40.0), 1000.0),        # at the stream, up the slope behind
        "CAIRN_LOW":     ((None, .45, 66.0), (None, 2.0, 72.0), 900.0),       # low at the crest: the cairn and the cloth-tied tree
        "CAIRN_NEAR":    ((None, .9, 67.6), (None, .7, 70.6), 900.0),        # close on the cairn: about 380 px tall, its top near y 700
        "STONE_REVERSE": ((None, 2.3, 50.5), (None, -2.0, 8.0), 1000.0),      # from up the slope behind the stone, down to the foot
        "SHADOW_CLOSE":  ((None, 1.4, .5), (None, 8.0, 40.0), 1250.0),       # close at the foot in the hill's shadow
        "FOOT_HIGH":     ((None, 4.6, 8.5), (None, -3.0, -6.0), 950.0),       # high, above and in front of him at the foot, the village roofs beyond
        "LANE_TRACK":    ((None, 1.2, -24.0), (None, 1.6, -4.0), 1000.0),     # in the lane, looking back to the village entrance and the posts
        "YARD_GATE":     ((-1.0, 1.1, -16.5), (-9.0, 1.6, -14.5), 950.0),     # in the lane at his yard gate: the thatched house behind
        "LANE_LOW":      ((None, .55, -5.5), (None, 1.2, -30.0), 950.0),      # the lane from the entrance end, low, bright morning
        "CREST_TRUST":   ((None, .45, 43.8), (None, 8.0, 50.0), 1000.0),      # low on the path below him at the stone, the sky behind
        "CLIMB_LOW":     ((None, .5, 33.0), (None, 6.5, 52.0), 1000.0),       # low on the path, looking up the slope
        "MONTAGE_LOCK":  ((None, 3.4, 50.0), (None, -1.0, 6.0), 1050.0),      # a high three-quarter from just above the stone, down to the foot
        "FOOT_CROWD":    ((None, 3.6, 13.0), (None, .4, -3.0), 1000.0),       # a little up the slope, down at the foot
        "PORCH_DUSK":    ((-3.0, 1.1, -13.2), (-8.2, .9, -15.2), 900.0),      # in his yard facing the maru porch
        "SEASONS_LOCK":  ((5.0, 1.2, -6.5), (1.0, 9.0, 45.0), 1000.0),        # by the stream, the pass behind
        "STONE_STAND":   ((None, 3.0, 50.5), (None, 9.0, 40.0), 1000.0),      # high three-quarter at the stone, down the slope
        "SUNRISE_PATH":  ((None, 1.9, 49.0), (None, 7.4, 30.0), 1000.0),     # from the stone a little above, down the path (the far ridge)
    }
    XOFF = {"PATH_WALK": (.9, -.4), "STONE_GROUND": (-.2, .3), "SLOPE_HIGH": (.0, .0), "FOOT_TOPDOWN": (2.8, 2.8), "FOOT_SIT": (1.6, .4),
            "FACE_CLOSE": (.8, .6), "CAIRN_LOW": (-2.6, 2.6), "CAIRN_NEAR": (2.0, 3.2), "STONE_REVERSE": (.8, -.6), "SHADOW_CLOSE": (.5, .5), "FOOT_HIGH": (.4, .2),
            "LANE_TRACK": (.0, .0), "LANE_LOW": (.0, .0), "CREST_TRUST": (-.6, .6), "CLIMB_LOW": (.4, -.2), "MONTAGE_LOCK": (2.0, -.6),
            "FOOT_CROWD": (1.5, .0), "STONE_STAND": (-2.2, .5), "SUNRISE_PATH": (.9, -.3)}

    @staticmethod
    def cam(name, cx=540.0, cy=960.0, zoom=1.0):
        c = Pass.CAMS[name]; e, t, f = list(c[0]), list(c[1]), c[2]; up = c[3] if len(c) > 3 else (0, 1, 0)
        ox = Pass.XOFF.get(name, (0, 0))
        if e[0] is None: e[0] = float(path_x(e[2])) + ox[0]
        if t[0] is None: t[0] = float(path_x(max(t[2], -40))) + ox[1]
        e[1] = float(ground_h(e[0], e[2])) + e[1]; t[1] = float(ground_h(t[0], t[2])) + t[1]
        return PCam(e, t, up=up, f=f * zoom, cx=cx, cy=cy)

    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0, up=(0, 1, 0)):
        return PCam(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll)

    def __init__(self, seed=3):
        self.seed = seed

    # ---------------------------------------------------------------- the terrain (ray-marched height field)
    def _rays(self, cam, h, w, s):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
        xx = (xx + .5) * s - .5; yy = (yy + .5) * s - .5
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        dirs = cam.fwd[None, None, :] + cam.r[None, None, :] * dx[..., None] + cam.u[None, None, :] * dy[..., None]
        return dirs / np.linalg.norm(dirs, axis=2, keepdims=True)

    def _march_core(self, e, dirs, t, alive, iters, tmax=900.0):
        """sphere-trace-like march on a compacted list of live rays"""
        hit = np.zeros(t.shape, bool)
        iy, ix = np.nonzero(alive); dd = dirs[iy, ix]; tt = t[iy, ix]
        for it in range(iters):
            if not len(tt): break
            P = e[None, :] + dd * tt[:, None]
            gap = P[:, 1] - ground_h(P[:, 0], P[:, 2])
            under = gap < .004
            hit[iy[under], ix[under]] = True; t[iy[under], ix[under]] = tt[under]
            tn = tt + np.clip(gap * .32, .02 + tt * .006, 30.0)
            done = under | (tn > tmax) | ((dd[:, 1] > .02) & (P[:, 1] > 60))
            keep = ~done
            iy, ix, dd, tt = iy[keep], ix[keep], dd[keep], tn[keep]
        return t, hit

    def _march(self, cam):
        """ray-march the height field at half resolution, then finish each full-resolution ray from just short of its neighbours' hits"""
        e = cam.e; s = 2
        hd = self._rays(cam, H // s, W // s, s)
        th, hh = self._march_core(e, hd, np.full((H // s, W // s), .05), np.ones((H // s, W // s), bool), 220)
        th = np.where(hh, th, 1e4).astype(np.float32)
        th = cv2.erode(th, np.ones((3, 3), np.uint8))                     # the nearest of the neighbours: never start past a ridge
        t0 = cv2.resize(th, (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float64)
        dirs = self._rays(cam, H, W, 1)
        start = np.where(t0 < 1e4, np.maximum(.05, t0 * .97 - .3), .05)
        near = cv2.dilate((th < 1e4).astype(np.uint8), np.ones((5, 5), np.uint8))
        alive = cv2.resize(near, (W, H), interpolation=cv2.INTER_NEAREST).astype(bool)     # all-sky neighbourhoods stay sky
        # rays whose neighbourhood was all sky: march them coarsely too (thin ridges), but they start at .05
        t, hit = self._march_core(e, dirs, start.copy(), alive, 140)
        idx = np.nonzero(hit)
        if len(idx[0]):
            tt = t[idx]; dd = dirs[idx]; lo = np.maximum(.05, tt - np.clip(tt * .02, .02, 2.0)); hi = tt
            for _ in range(10):
                mid = (lo + hi) / 2; P = e[None, :] + dd * mid[:, None]
                below = P[:, 1] < ground_h(P[:, 0], P[:, 2])
                hi = np.where(below, mid, hi); lo = np.where(below, lo, mid)
            t[idx] = hi
        t = np.where(hit, t, np.inf)
        return dirs, t, hit

    def render(self, cam, tod="afternoon_warm", cairn=True, village=True, pines=True, stone=True, sun=None, grass_k=1.0, shadow_band=None,
               hill_shadow=None, season=None, blur=0.0, sky_k=1.0, pine_green=False):
        S = dict(PASS_SUN[tod]); self.S = S; self._village_on = village; self.grass_k = grass_k; self.pine_green = pine_green
        if sun is not None: S["sun"] = unit(np.array(sun, float))
        season = season or S.get("season")
        SUN = S["sun"]; e = cam.e
        dirs, t, hit = self._march(cam)
        # ---- sky: gradient, sun glow, cloud banks, far ridges in haze
        el = np.clip(dirs[..., 1], -.2, 1).astype(np.float32)
        tt_ = np.clip(el / .45, 0, 1) ** .6
        top, low = np.array(D.C(S["sky"][0]), np.float32), np.array(D.C(S["sky"][1]), np.float32)
        sky = low * (1 - tt_[..., None]) + top * tt_[..., None]
        cs = np.clip(dirs @ SUN, 0, 1).astype(np.float32)
        sky = sky + np.array(D.C(S["glow"]), np.float32) * (cs ** 40 * .6 + cs ** 6 * .28)[..., None]
        img = sky.astype(np.float32)
        sun_far = e + SUN * 1000
        sun_xy = cam.pt(sun_far) if cam.depth(sun_far) > 0 else (cam.cx, -3000.0)
        hz_y = cam.pt(e + unit(np.array([cam.fwd[0], 0, cam.fwd[2]])) * 1000)[1] if abs(cam.fwd[1]) < .97 else -5000
        sk = Plane()
        first = np.where(hit.any(0), hit.argmax(0), H)            # the skyline row of each column
        sky_low = float(np.percentile(first, 25))
        if sky_low > 160 and S.get("night", 0) < .9:
            hb = sky_low; c0 = mix(S["sky"][0], "#ffffff", .25)
            bands = [(int(hb * .22), max(14, hb * .035), 3, c0, mix(S["glow"], "#ffffff", .45), mix(S["sky"][0], "#3a3050", .15)),
                     (int(hb * .5), max(18, hb * .05), 4, mix(S["sky"][0], S["sky"][1], .45), mix(S["glow"], "#ffffff", .3), mix(S["sky"][0], "#3a3050", .2)),
                     (int(hb * .8), max(22, hb * .065), 4, mix(S["sky"][1], S["sky"][0], .35), mix(S["glow"], "#ffffff", .2), mix(S["sky"][0], "#3a3050", .25))]
            cloud_sky(sk, sun_xy, bands, seed=self.seed + int(abs(cam.e[2])) % 7)
        img = D.compose([(sk, dict(blur=.8))], base=img)
        far = Plane(); self._ridges(far, cam, S)
        hazec = tuple(np.clip(np.array(D.C(S["haze"]), np.float32), 0, 1))
        img = D.compose([(far, {})], base=img)
        # ---- ground: grass, the path, the stream, seasons; lit by the sun (+ the hill's own shadow), ambient, distance haze
        P = e[None, None, :] + dirs * np.where(hit, t, 0)[..., None]
        Px, Py, Pz = P[..., 0], P[..., 1], P[..., 2]
        ee = .06
        hxp = ground_h(Px + ee, Pz) - ground_h(Px - ee, Pz); hzp = ground_h(Px, Pz + ee) - ground_h(Px, Pz - ee)
        N = np.stack([-hxp, np.full_like(hxp, 2 * ee), -hzp], -1); N /= np.linalg.norm(N, axis=2, keepdims=True)
        ndl = np.clip(N @ SUN, 0, 1)
        shad = np.zeros((H, W))
        hs = S.get("shadow", False) if hill_shadow is None else hill_shadow
        if hs:   # the terrain's own shadow: march toward the sun from each ground point
            idx = np.nonzero(hit); Q = P[idx]; occ = np.zeros(len(Q))
            for k in range(48):
                d_ = .5 + k * k * .09
                Q2 = Q + SUN[None, :] * d_
                occ = np.maximum(occ, np.clip((ground_h(Q2[:, 0], Q2[:, 2]) - Q2[:, 1]) * 2.0, 0, 1))
            shad[idx] = occ * (1.0 if hs is True else float(hs))
            shad = cv2.GaussianBlur(shad.astype(np.float32), (0, 0), 2.0)
        if shadow_band is not None:
            z0, z1 = shadow_band
            shad = np.maximum(shad, np.clip(np.minimum(Pz - z0, z1 - Pz) / 2.0, 0, 1) * (.6 + .4 * (_vnoise(Px, Pz, 9, .08) > -.4)) * hit)
        n1 = _vnoise(Px, Pz, 1, .35); n2 = _vnoise(Px, Pz, 2, 1.3); n3 = _vnoise(Px, Pz, 3, .06)
        gl, gm, gs = (np.array(D.C(PAL[k]), np.float32) for k in ("grass_lit", "grass_mid", "grass_shadow"))
        gk = np.clip(.55 + .22 * n1 + .12 * n2 + .1 * n3, 0, 1)[..., None]
        g = gm * (1 - gk) + gl * gk
        if season == "autumn": g = g * np.array([1.0, .8, .5], np.float32) + np.array([.18, .1, 0], np.float32) * gk
        g = g * np.array(S["grass"], np.float32)
        pd = np.abs(Px - path_x(np.maximum(Pz, -60))); pw = np.where(Pz < -6, 1.6, .6) + .15 * n2
        path = (pd < pw) & hit & (Pz < CREST_Z + 30)
        earth = np.array(D.C(PAL["path_earth"]), np.float32) * (.85 + .18 * n2[..., None])
        g = np.where(path[..., None], earth, g)
        edge = (np.abs(pd - pw) < .12) & hit
        g = np.where(edge[..., None], g * .78, g)
        strm = (np.abs(Pz - STREAM_Z) < .75 + .2 * n2) & hit & (np.abs(Px - path_x(STREAM_Z)) > .9)
        water = np.array(D.C(PAL["stream"]), np.float32)
        if season == "winter":
            snow = np.array([.92, .94, .98], np.float32) * (.9 + .08 * n2[..., None])
            g = np.where((n1[..., None] > -.6) & ~path[..., None], snow, g * .9 + .1)
        lit = (np.array(S["amb"], np.float32)[None, None, :] * (.75 + .25 * N[..., 1:2]) +
               np.array(S["sun_col"], np.float32) * (ndl * S["sun_k"] * (1 - shad) * .95)[..., None])
        g = g * lit
        sky_refl = top * .55 + low * .45
        g = np.where(strm[..., None], water * .62 + sky_refl * .28 + .05 * n2[..., None], g)
        # haze with distance (aerial perspective)
        dist = np.where(hit, t, 1e9)
        hz = np.clip(1 - np.exp(-np.maximum(dist - 12, 0) / 75), 0, .82)[..., None]
        g = g * (1 - hz) + np.array(D.C(S["haze"]), np.float32) * hz
        img = np.where(hit[..., None], g.astype(np.float32), img)
        self.tdepth = np.where(hit, (P - e) @ cam.fwd, np.inf).astype(np.float32)
        self.ground = dict(Px=Px, Pz=Pz, hit=hit, dist=dist, shad=shad)
        img = self._grass(img, cam, S, season)
        # ---- objects, back to front, each cut by the terrain in front of it
        objs = []
        if pines: objs += self._pines(cam)
        if village: objs += self._village(cam)
        if stone: objs.append(("stone", stone_pos(), self._stone))
        if cairn: objs += [("cairn", (float(path_x(CREST_Z)) + 3.2, float(ground_h(path_x(CREST_Z) + 3.2, CREST_Z)), CREST_Z + .6), self._cairn),
                           ("tree", (float(path_x(CREST_Z)) + 6.6, float(ground_h(path_x(CREST_Z) + 6.6, CREST_Z + 1.8)), CREST_Z + 1.8), self._shrine_tree)]
        objs = [o for o in objs if cam.depth(o[1]) > .3]
        objs.sort(key=lambda o: -cam.depth(o[1]))
        occl = hit.astype(np.float32)
        for nm, P0, fn in objs:
            d0 = cam.depth(P0)
            if cam.rad(P0, 4.0) < 1.5: continue
            pl = Plane(); pl.ink_k = float(np.clip(cam.rad(P0, 1.0) / 160, .35, 1.0))
            fn(pl, cam, P0)
            if pl.a.max() <= 0: continue
            vis = (self.tdepth > d0 - .35 - d0 * .01).astype(np.float32)
            vis = cv2.GaussianBlur(vis, (0, 0), .7)
            pl.a *= vis; pl.rgb *= vis[..., None]
            hzk = float(np.clip(1 - math.exp(-max(d0 - 12, 0) / 75), 0, .82))
            img = D.compose([(pl, dict(haze=hzk, haze_col=hazec, blur=.5 if d0 > 40 else 0))], base=img)
            occl = np.maximum(occl, pl.a)
        if blur: img = cv2.GaussianBlur(img, (0, 0), blur)
        def P_(q_):
            return cam.pt(q_) if cam.depth(q_) > .1 else (-9999.0, -9999.0)
        sp = stone_pos(); cx_ = float(path_x(CREST_Z))
        pts = dict(stone=P_(sp), stone_top=P_((sp[0], sp[1] + .35, sp[2])), cairn=P_((cx_ + 3.2, float(ground_h(cx_ + 3.2, CREST_Z)) + 1.0, CREST_Z)),
                   crest=P_((cx_, CREST_H, CREST_Z)), house_door=P_((HOUSE["x"] + HOUSE["d"] / 2, 1.0, HOUSE["z"])),
                   porch=P_((HOUSE["x"] + HOUSE["d"] / 2 + .6, .5, HOUSE["z"])), gate=P_((-4.0, 1.0, HOUSE["z"] - 1.0)),
                   jangseung=P_((float(path_x(-9)), 1.4, -9.0)), stream=P_((float(path_x(STREAM_Z)) + 6, 0, STREAM_Z)), sun=sun_xy)
        L = dict(core=[], glow=[], haze=[])
        sx_, sy_ = sun_xy
        if 0 <= sx_ < W and 0 <= sy_ < H and hit[int(sy_), int(sx_)]:      # the sun is behind the hill: it glows on the skyline above it
            sun_xy = (sx_, float(first[int(sx_)]) - 6); sky_k = sky_k * .8
            pts["sun"] = sun_xy
        if -500 < sun_xy[0] < W + 500 and -700 < sun_xy[1] < H + 200:
            L["glow"].append((sun_xy[0], sun_xy[1], 760, tuple(D.C(S["glow"])), .42 * sky_k))
            L["core"].append((sun_xy[0], sun_xy[1], 150, (1, .9, .7), .3 * sky_k))
        if 60 < sky_low < H: L["haze"].append((sky_low - 160, sky_low + 90, tuple(D.C(S["haze"])), .22))
        return dict(img=np.clip(img, 0, 1.5).astype(np.float32), occl=occl, depth=self.tdepth, pts=pts, L=L, sun_xy=sun_xy, horizon=hz_y, cam=cam,
                    ground_depth=np.where(hit, dist, np.inf).astype(np.float32), shad=shad.astype(np.float32))

    # ---------------------------------------------------------------- grass strokes, cloud-shadow mottle (the 4 % flat gate)
    def _grass(self, img, cam, S, season):
        G = self.ground; hit = G["hit"]; dist = G["dist"]
        rng = np.random.default_rng(self.seed + 11)
        Px, Pz = G["Px"], G["Pz"]
        pd = np.abs(Px - path_x(np.maximum(Pz, -60)))
        grassy = hit & (pd > .75) & (np.abs(Pz - STREAM_Z) > 1.0)
        if season == "winter": grassy = grassy & (_vnoise(Px, Pz, 1, .35) < -.6)
        # mottle: soft painted patches (two frequencies)
        n = .6 * _vnoise(Px, Pz, 5, .9) + .4 * _vnoise(Px, Pz, 6, 2.6)
        lvl = (n > -.35).astype(np.float32) + (n > .25) - .9
        lvl = cv2.GaussianBlur(lvl.astype(np.float32), (0, 0), 1.4)
        img = img * (1 + (.07 * lvl * hit)[..., None])
        # strokes: blades pointing up the screen, length from the projected 8-18 cm blade
        lite = np.zeros((H, W), np.float32); dark = np.zeros((H, W), np.float32)
        ys, xs = np.nonzero(grassy)
        if len(xs):
            k = min(len(xs), int(len(xs) / 160 * self.grass_k_))
            for i in rng.choice(len(xs), k, replace=False):
                x, y = int(xs[i]), int(ys[i]); d = float(dist[y, x])
                L_ = float(np.clip(cam.f * rng.uniform(.08, .2) / max(d, .3), 2, 90))
                if L_ < 2.5: continue
                an = -math.pi / 2 + rng.uniform(-.45, .45)
                tgt = dark if rng.random() < .45 else lite
                cv2.line(tgt, (x, y), (int(x + L_ * .35 * math.cos(an)), int(y + L_ * math.sin(an))), 1.0, max(1, int(min(4, L_ / 12))), cv2.LINE_AA)
        lite = cv2.GaussianBlur(lite, (0, 0), .6); dark = cv2.GaussianBlur(dark, (0, 0), .6)
        lc = np.array(D.C(PAL["grass_lit"]), np.float32) * np.array(S["sun_col"], np.float32) * 1.15
        img = img * (1 - .35 * lite[..., None]) + lc * (.35 * lite[..., None]) * (1 - .6 * G["shad"][..., None])
        img = img * (1 - .3 * dark[..., None]) + np.array(D.C(PAL["grass_shadow"]), np.float32) * .6 * (.3 * dark[..., None])
        return img

    @property
    def grass_k_(self): return getattr(self, "grass_k", 1.0)

    # ---------------------------------------------------------------- far ridges: layered silhouettes in haze
    def _ridges(self, pl, cam, S):
        hz = np.array(D.C(S["haze"]), np.float32); base = np.array(D.C(PAL["ridge_near"]), np.float32) * np.array(S["grass"], np.float32)
        for ring, (R0, hgt, k, seed) in enumerate(((900, 120, .82, 2), (520, 85, .62, 4), (300, 55, .42, 7))):
            col = tuple(np.clip(base * (1 - k) + hz * k, 0, 1))
            pts = []
            for a in np.linspace(0, 2 * math.pi, 240):
                hh = hgt * (.55 + .28 * math.sin(a * 3 + seed) + .17 * math.sin(a * 7.3 + seed * 2) + .07 * math.sin(a * 19 + seed))
                pts.append((R0 * math.sin(a), hh, R0 * math.cos(a) + 20))
            for i in range(len(pts) - 1):
                A, B = pts[i], pts[i + 1]
                if cam.depth(A) < 5 or cam.depth(B) < 5: continue
                q = [cam.pt((A[0], -20, A[2])), cam.pt(A), cam.pt(B), cam.pt((B[0], -20, B[2]))]
                pl.flat(poly([(q[0][0] - 1, q[0][1]), (q[1][0] - 1, q[1][1]), (q[2][0] + 1, q[2][1]), (q[3][0] + 1, q[3][1])]), col)
            if False:
                tc = tuple(np.clip(np.array(col) * .8, 0, 1)); r_ = np.random.default_rng(seed)
                for j in range(0, len(pts) - 1, 2):
                    A = pts[j]
                    if cam.depth(A) < 5: continue
                    c = cam.pt(A); rr = cam.rad(A, r_.uniform(4, 9))
                    if rr < 1.2: continue
                    pl.flat(ellipse(c[0], c[1] - rr * .3, rr * 1.2, rr * .7), tc)

    # ---------------------------------------------------------------- shaded convex 3D bodies (hull of projected samples)
    def _blob(self, pl, cam, C, ax, col, shade=None, ink=3.0, rim=None, rot=0.0, rd=None, spec=None, n=10, light=None, upper=False):
        pts = []
        for a in np.linspace(0, 2 * math.pi, n * 2, endpoint=False):
            for b in np.linspace(0 if upper else -math.pi / 2, math.pi / 2, n):
                v = np.array([math.cos(b) * math.cos(a) * ax[0], math.sin(b) * ax[1], math.cos(b) * math.sin(a) * ax[2]])
                if rot: v = _ry(v, rot)
                P = np.asarray(C, float) + v
                if cam.depth(P) > .05: pts.append(cam.pt(P))
        if len(pts) < 4: return None
        shp = hull(pts)
        Lc = light or cam.light(self.S["sun"])
        k = float(np.clip(self.S["sun_k"], .2, 1))
        return form(pl, shp, col, light=Lc, shade=shade or _sh(col, .45), core=.08, grad=.7, rim=rim or mix(self.S["glow"], "#ffffff", .2),
                    rim_dir=rd or self._rd(cam, C), rim_px=max(1.5, cam.rad(C, min(ax) * .12)), ink=ink, R=cam.rad(C, max(ax)) * .9,
                    bounce=mix(PAL["grass_mid"], "#a8c0a0", .3), bounce_k=.25, spec=spec)

    def _rd(self, cam, C):
        s = cam.pt(np.asarray(C, float) + self.S["sun"] * 50); c = cam.pt(C)
        d = np.array(s) - np.array(c); n_ = np.linalg.norm(d)
        return (float(d[0] / n_), float(d[1] / n_)) if n_ > 1e-6 else (1, -.3)

    def _stone(self, pl, cam, P0):
        """THE ONE GREY STONE: a rounded field stone half-sunk in the path, lit top, cool face, a lichen spot, a crisp contact shadow"""
        C = (P0[0], P0[1] + .12, P0[2])
        g = cam.pt((P0[0], P0[1], P0[2])); rr = cam.rad(P0, .42)
        pl.flat(ellipse(g[0], g[1] + rr * .05, rr * 1.3, max(2, rr * .3 + rr * .25 * abs(cam.fwd[1]))), "#2a2a20", alpha=.55, blur=max(1, rr * .1))
        m = self._blob(pl, cam, C, (.42, .3, .34), mix(PAL["stone_grey"], "#5a5a5e", .3), shade=mix(PAL["stone_dark"], "#202028", .3), ink=max(2, cam.rad(C, .02)), rot=24, n=12,
                       rim=mix(self.S["glow"], PAL["stone_grey"], .5))
        if m is None: return
        mf = m.full(); r_ = np.random.default_rng(5)
        for i in range(5):   # pits and a crack, a lichen patch
            q = cam.pt((C[0] + r_.uniform(-.25, .25), C[1] + r_.uniform(-.05, .2), C[2] - .3))
            pl.multiply(ellipse(q[0], q[1], rr * .06, rr * .04), (.55, .52, .58), alpha=.8, clip=mf)
        a = cam.pt((C[0] - .2, C[1] + .1, C[2] - .3)); b = cam.pt((C[0] + .05, C[1] - .12, C[2] - .32))
        pl.stroke([a, b], max(1.5, rr * .025), 1, "#3a383c", alpha=.7, clip=mf, taper=(.2, .5))
        q = cam.pt((C[0] + .15, C[1] + .18, C[2] - .15))
        pl.flat(ellipse(q[0], q[1], rr * .14, rr * .07), "#a8aa78", alpha=.55, clip=mf, blur=1)

    def _pines(self, cam):
        r_ = np.random.default_rng(21); out = []
        spots = [(-11, 30), (-15, 44), (13, 38), (17, 52), (-9, 60), (10, 63), (-6, 74), (7, 76), (-19, 66), (21, 70), (-26, 50), (24, 30),
                 (-22, 22), (16, 16), (-13, 9), (28, 58), (-30, 72), (4, 82), (-3, 80), (14, 80)]
        for i, (x, z) in enumerate(spots):
            x = x + float(path_x(z))
            out.append(("pine%d" % i, (x, float(ground_h(x, z)), float(z)), lambda pl, cam, P0, s=i: self._pine(pl, cam, P0, s)))
        if self._village_on:
            out.append(("persimmon", (HOUSE["x"] - 3.6, float(ground_h(HOUSE["x"] - 3.6, HOUSE["z"] + 3.8)), HOUSE["z"] + 3.8), lambda pl, cam, P0: self._pine(pl, cam, P0, 99, persimmon=True)))
        return out

    def _pine(self, pl, cam, P0, seed, persimmon=False):
        """a low bent KOREAN RED PINE: a leaning, crooked red-brown trunk with flaky bark and flat layered needle pads (or the persimmon)"""
        r_ = np.random.default_rng(seed + 40)
        h = r_.uniform(5.5, 8.0) if not persimmon else 4.2
        lean = r_.uniform(-1.6, 1.6)
        base = np.array(P0, float)
        pts3 = [base, base + np.array([lean * .3, h * .35, 0]), base + np.array([lean * .9 + r_.uniform(-.5, .5), h * .7, 0]), base + np.array([lean * 1.1, h, 0])]
        if min(cam.depth(q) for q in pts3) < max(1.0, h * .35): return      # a tree over or behind the lens: leave it out
        sp = [cam.pt(q) for q in pts3]
        w0 = cam.rad(base, .3 if not persimmon else .18)
        if w0 < .5: return
        trunk = PAL["pine_trunk"] if not persimmon else "#5a4232"
        tp = D.taper_poly(sp, max(1.5, w0 * 2), max(1, w0 * .9), taper=(0, .2))
        Lc = cam.light(self.S["sun"]); rd = self._rd(cam, base)
        tm = form(pl, tp, trunk, light=Lc, shade=_sh(trunk, .5), core=.1, grad=.7, rim=mix(self.S["glow"], "#ffffff", .2), rim_dir=rd, rim_px=max(1.5, w0 * .3), ink=max(1.2, w0 * .25), R=w0)
        if w0 > 3:
            for j in range(int(min(30, 6 + w0))):   # flaky bark plates
                q = sp[1][0] + r_.uniform(-.5, .5) * w0, sp[0][1] + (sp[2][1] - sp[0][1]) * r_.uniform(.1, .9)
                pl.flat(ellipse(q[0], q[1], w0 * .3, w0 * .15), _sh(trunk, .35), alpha=.6, clip=tm.full())
        # branches + needle pads (flat, layered) or the persimmon's round crown with orange fruit
        green = mix(PAL["pine_needle"], self.S["haze"], .05)
        if getattr(self, "pine_green", False): green = mix(mix(PAL["pine_needle"], "#4f8a46", .45), self.S["haze"], .05)
        if persimmon: green = mix("#5a6a2a", "#8a5a2a", .5 if self.S.get("season") == "autumn" else .1)
        npads = 7 if not persimmon else 5
        for j in range(npads):     # an umbrella crown: a few broad needle clouds clustered high, the widest lowest, one on top
            t_ = .74 + .26 * j / max(1, npads - 1)
            sx = (2.4 - 1.6 * j / max(1, npads - 1)) * (1 if j % 2 else -1) * r_.uniform(.5, 1.0)
            bx = base + np.array([lean * 1.05 + sx, h * t_ + r_.uniform(-.2, .3), r_.uniform(-.8, .8)])
            pw, ph = r_.uniform(1.9, 3.0) * (1.1 - .35 * j / npads), r_.uniform(1.0, 1.45)
            if persimmon: ph = pw * .7
            c = cam.pt(bx); rx = cam.rad(bx, pw); ry = cam.rad(bx, ph)
            if rx < 1: continue
            br = [cam.pt(base + np.array([lean * t_, h * t_ * .92, 0])), c]
            pl.stroke(br, max(1, w0 * .55), max(1, w0 * .3), trunk, taper=(0, .3))
            q = []
            for a_ in np.linspace(0, 2 * math.pi, 14, endpoint=False):     # a lumpy cloud of needles, flatter underneath
                k_ = r_.uniform(.78, 1.08) if math.sin(a_) < .2 else .95
                q.append((c[0] + rx * k_ * math.cos(a_), c[1] - ry * k_ * max(-.55, math.sin(a_)) * (1 if math.sin(a_) > 0 else .9)))
            shp = spline(q, t=.8)
            pg = getattr(self, "pine_green", False)
            m = form(pl, shp, green, light=Lc, shade=_sh(green, .42 if pg else .6), core=.06, grad=.55, rim=mix(self.S["glow"], "#c8e078" if pg else "#b8c870", .4 if pg else .45), rim_dir=rd,
                     rim_px=max(1.2, ry * .1), ink=max(1, ry * .06), R=max(ry, 2))
            if rx > 8:
                mf = m.full()
                for q in range(int(min(40, rx / 3))):   # needle tufts
                    x0 = c[0] + r_.uniform(-.8, .8) * rx; y0 = c[1] + r_.uniform(-.4, .3) * ry
                    pl.stroke([(x0, y0), (x0 + r_.uniform(-.3, .3) * ry, y0 - ry * .35)], max(1, ry * .05), 1, mix(green, "#c8d8a0", .35), alpha=.55, clip=mf, taper=(.2, .6))
            if persimmon and rx > 4:
                for q in range(5):
                    fx = c[0] + r_.uniform(-.7, .7) * rx; fy = c[1] + r_.uniform(-.5, .4) * ry
                    pl.flat(ellipse(fx, fy, max(1.5, rx * .06), max(1.5, rx * .06)), "#e87a2a")
        pl.multiply(ellipse(sp[0][0], sp[0][1], w0 * 6, w0 * 1.5), (.5, .5, .55), alpha=.6, blur=max(1, w0))

    # ---------------------------------------------------------------- the shrine at the crest (drawn straight, with care)
    def _cairn(self, pl, cam, P0):
        """the SEONANGDANG cairn: a conical pile of field stones, small ones on top, laid with care"""
        r_ = np.random.default_rng(8); base = np.array(P0, float)
        stones = []
        for layer in range(7):
            R_ = 1.05 * (1 - layer / 7.5); y = layer * .2
            n = max(1, int(9 * (1 - layer / 7)))
            for k in range(n):
                a = (k + r_.uniform(0, .5)) * 2 * math.pi / n + layer
                stones.append(base + np.array([R_ * math.cos(a), y + .1, R_ * math.sin(a)]))
        stones.sort(key=lambda q: -cam.depth(q))
        for q in stones:
            s_ = r_.uniform(.16, .24)
            col = mix(PAL["cairn"], "#5a5650", r_.uniform(0, .4))
            self._blob(pl, cam, q, (s_ * 1.2, s_ * .7, s_), col, ink=max(1, cam.rad(q, .015)), rot=r_.uniform(0, 180), n=6)
        g = cam.pt(base); rr = cam.rad(base, 1.2)
        pl.multiply(ellipse(g[0], g[1], rr * 1.1, rr * .3), (.5, .48, .52), alpha=.5, blur=max(1, rr * .1))

    def _shrine_tree(self, pl, cam, P0):
        """the old tree beside the cairn with WHITE and coloured CLOTH STRIPS tied to its low branches (straight, never a gag)"""
        self._pine(pl, cam, P0, 77)
        r_ = np.random.default_rng(12); base = np.array(P0, float)
        cols = ["#f2ece0", "#f2ece0", "#f2ece0", "#c84a3a", "#3a6aa8", "#e8c04a", "#f2ece0"]
        rope = [cam.pt(base + np.array([-1.3, 2.3 + .2 * math.sin(a), 0])) for a in np.linspace(0, math.pi, 2)]
        for i in range(22):
            x = r_.uniform(-1.6, 1.4); y = 2.4 + r_.uniform(-.3, .8)
            A = base + np.array([x, y, r_.uniform(-.4, .4)]); B = A + np.array([r_.uniform(-.08, .08), -r_.uniform(.45, .8), 0])
            a, b = cam.pt(A), cam.pt(B); w_ = cam.rad(A, .07)
            if w_ < .6: continue
            pl.stroke([a, ((a[0] + b[0]) / 2 + w_ * .6, (a[1] + b[1]) / 2), b], w_ * 2, w_ * 1.6, cols[i % len(cols)], taper=(0, .1))
            pl.ink(D.taper_poly([a, ((a[0] + b[0]) / 2 + w_ * .6, (a[1] + b[1]) / 2), b], w_ * 2, w_ * 1.6, taper=(0, .1)), max(1, w_ * .2), INK_W, alpha=.6)
        # the straw rope (geumjul) round the trunk
        a, b = cam.pt(base + np.array([-.25, 1.2, -.2])), cam.pt(base + np.array([.25, 1.1, -.2]))
        pl.stroke([a, b], max(1.2, cam.rad(base, .06)), max(1.2, cam.rad(base, .06)), "#d8c08a", taper=(0, 0))

    # ---------------------------------------------------------------- the village at the foot
    _village_on = True
    def _village(self, cam):
        out = []
        houses = [(HOUSE["x"], HOUSE["z"], HOUSE["w"], HOUSE["d"], 1, True), (9.5, -13.0, 6.5, 4.0, -1, False), (-10.0, -26.0, 7.0, 4.2, 1, False),
                  (10.5, -27.0, 6.0, 4.0, -1, False), (-11.0, -38.0, 6.8, 4.0, 1, False), (11.0, -40.0, 6.4, 4.0, -1, False),
                  (-24.0, -20.0, 6.0, 4.0, 1, False), (25.0, -22.0, 6.5, 4.0, -1, False), (-22, -46, 6, 4, 1, False), (24, -50, 6, 4, -1, False)]
        for i, (x, z, w, d, face, his) in enumerate(houses):
            out.append(("house%d" % i, (x, float(ground_h(x, z)), z), lambda pl, cam, P0, w=w, d=d, face=face, his=his, s=i: self._house(pl, cam, P0, w, d, face, his, s)))
        lx = float(path_x(-9))
        for sg in (-1, 1):
            out.append(("jangseung%d" % sg, (lx + sg * 2.2, float(ground_h(lx + sg * 2.2, -9.0)), -9.0), lambda pl, cam, P0, sg=sg: self._jangseung(pl, cam, P0, sg)))
        out.append(("onggi", (HOUSE["x"] - .5, float(ground_h(HOUSE["x"] - .5, HOUSE["z"] + 3.6)), HOUSE["z"] + 3.6), self._onggi))
        out.append(("wall", (-4.2, 0.0, HOUSE["z"]), self._yard_wall))
        out.append(("washstones", (float(path_x(STREAM_Z)) + 6.0, float(ground_h(path_x(STREAM_Z) + 6, STREAM_Z)), STREAM_Z), self._washstones))
        out.append(("bridge", (float(path_x(STREAM_Z)), float(ground_h(path_x(STREAM_Z), STREAM_Z)), STREAM_Z), self._bridge))
        return out

    def _face(self, pl, cam, P, col, n, ink=2.0, alpha=1.0):
        P = [np.asarray(q, float) for q in P]
        if min(cam.depth(q) for q in P) < .05: return None
        c0 = np.mean(P, axis=0)
        if np.dot(np.asarray(n, float), cam.e - c0) <= 0: return None
        sun = max(0.0, float(np.dot(unit(n), self.S["sun"]))) * self.S["sun_k"]
        k = np.array(self.S["amb"], np.float32) * (.8 + .2 * max(0, n[1])) + np.array(self.S["sun_col"], np.float32) * sun * .9
        colv = tuple(np.clip(np.array(D.C(col), np.float32) * k * 1.1, 0, 1))
        shp = poly([cam.pt(q) for q in P])
        pl.flat(shp, colv, alpha=alpha)
        if ink: pl.ink(shp, ink, mix(col, "#1a1014", .8), alpha=.85 * alpha)
        return shp

    def _house(self, pl, cam, P0, w, d, face, his, seed):
        """a CHOGA: mud-and-stone walls on a stone footing, wooden posts, small hanji lattice doors, a raised maru porch along the front,
        and the ROUNDED RICE-STRAW THATCH tied down with a net of straw rope"""
        x, y0, z = P0; hw, hd = w / 2, d / 2; wh = 2.1
        r_ = np.random.default_rng(seed)
        ink = max(1.0, cam.rad(P0, .03))
        fx = x + face * hd    # the front wall's x
        faces = [([(x - hd, y0, z - hw), (x + hd, y0, z - hw), (x + hd, y0 + wh, z - hw), (x - hd, y0 + wh, z - hw)], (0, 0, -1)),
                 ([(x + hd, y0, z + hw), (x - hd, y0, z + hw), (x - hd, y0 + wh, z + hw), (x + hd, y0 + wh, z + hw)], (0, 0, 1)),
                 ([(x - hd, y0, z + hw), (x - hd, y0, z - hw), (x - hd, y0 + wh, z - hw), (x - hd, y0 + wh, z + hw)], (-1, 0, 0)),
                 ([(x + hd, y0, z - hw), (x + hd, y0, z + hw), (x + hd, y0 + wh, z + hw), (x + hd, y0 + wh, z - hw)], (1, 0, 0))]
        faces.sort(key=lambda f_: -cam.depth(np.mean(np.array(f_[0]), axis=0)))
        for Pf, n in faces:
            shp = self._face(pl, cam, Pf, PAL["mud_wall"], n, ink=ink)
            if shp is None: continue
            m = rast(shp).full()
            # posts, the stone footing, a paper door + window on the front
            for t_ in (0.0, .33, .66, 1.0):
                A = np.array(Pf[0]) + (np.array(Pf[1]) - np.array(Pf[0])) * t_
                pl.stroke([cam.pt(A), cam.pt(A + np.array([0, wh, 0]))], max(1, cam.rad(A, .09)), max(1, cam.rad(A, .09)), "#6a4a30", clip=m, taper=(0, 0))
            A, B = np.array(Pf[0]), np.array(Pf[1])
            pl.flat(poly([cam.pt(A), cam.pt(B), cam.pt(B + [0, .35, 0]), cam.pt(A + [0, .35, 0])]), mix(PAL["stone_wall"], "#000000", .15), clip=m)
            if n[0] == face and abs(n[2]) < .5:
                for dz in ((-hw * .55, -hw * .1), (hw * .15, hw * .55)):
                    Q = [(fx, y0 + .55, z + dz[0]), (fx, y0 + .55, z + dz[1]), (fx, y0 + 1.85, z + dz[1]), (fx, y0 + 1.85, z + dz[0])]
                    q = [cam.pt(np.array(v) + np.array([face * .02, 0, 0])) for v in Q]
                    lit = mix(PAL["hanji"], "#ffe8b0", .2) if self.S.get("night", 0) > .3 and his else PAL["hanji"]
                    pl.flat(poly(q), lit); pl.ink(poly(q), ink * 1.2, PAL["lattice"])
                    for k in range(1, 4):
                        a = np.array(Q[0]) + (np.array(Q[1]) - np.array(Q[0])) * k / 4
                        pl.stroke([cam.pt(a), cam.pt(a + [0, 1.3, 0])], max(1, ink * .6), max(1, ink * .6), PAL["lattice"], taper=(0, 0))
                    for k in range(1, 6):
                        a = np.array(Q[0]) + (np.array(Q[3]) - np.array(Q[0])) * k / 6
                        pl.stroke([cam.pt(a), cam.pt(a + (np.array(Q[1]) - np.array(Q[0])))], max(1, ink * .6), max(1, ink * .6), PAL["lattice"], taper=(0, 0))
        # the maru porch and the step stone (daetdol)
        if True:
            px0 = fx; px1 = fx + face * .9
            top = [(px0, y0 + .45, z - hw + .2), (px1, y0 + .45, z - hw + .2), (px1, y0 + .45, z + hw - .2), (px0, y0 + .45, z + hw - .2)]
            fr = [(px1, y0, z - hw + .2), (px1, y0, z + hw - .2), (px1, y0 + .45, z + hw - .2), (px1, y0 + .45, z - hw + .2)]
            self._face(pl, cam, fr, "#5a3e28", (face, 0, 0), ink=ink)
            s = self._face(pl, cam, top, "#a8805a", (0, 1, 0), ink=ink)
            if s is not None:
                for k in range(1, 9):
                    a = np.array(top[0]) + (np.array(top[3]) - np.array(top[0])) * k / 9
                    pl.stroke([cam.pt(a), cam.pt(a + (np.array(top[1]) - np.array(top[0])))], max(1, ink * .5), max(1, ink * .5), "#6a4a30", alpha=.7, taper=(0, 0))
            if his:
                sx = px1 + face * .35
                st = [(sx - .3, y0 + .22, z - .5), (sx + .3, y0 + .22, z - .5), (sx + .3, y0 + .22, z + .5), (sx - .3, y0 + .22, z + .5)]
                self._face(pl, cam, [(sx + face * .3, y0, z - .5), (sx + face * .3, y0, z + .5), (sx + face * .3, y0 + .22, z + .5), (sx + face * .3, y0 + .22, z - .5)], PAL["stone_wall"], (face, 0, 0), ink=ink)
                self._face(pl, cam, st, mix(PAL["stone_wall"], "#ffffff", .15), (0, 1, 0), ink=ink)
        # the rounded thatch
        C = (x, y0 + wh - .15, z)
        # the eave's shadow band under the thatch on every wall face
        for Pf, n in faces:
            if np.dot(np.asarray(n, float), cam.e - np.mean(np.array(Pf), axis=0)) <= 0: continue
            q = [np.array(Pf[3]), np.array(Pf[2]), np.array(Pf[2]) - [0, .55, 0], np.array(Pf[3]) - [0, .55, 0]]
            if min(cam.depth(v) for v in q) > .05:
                pl.multiply(poly([cam.pt(v) for v in q]), (.5, .45, .52), alpha=.6, blur=max(1, cam.rad(C, .08)))
        m = self._blob(pl, cam, C, (hd + .7, 1.35, hw + .7), PAL["thatch"], shade=_sh(PAL["thatch"], .45), ink=ink * 1.2, n=12, upper=True)
        if m is not None:
            mf = m.full()
            for k in range(-4, 5):   # the straw-rope net
                a = [cam.pt((C[0] + (hd + .7) * math.cos(b), C[1] + 1.35 * math.sin(b) + .02, C[2] + k * (hw + .6) / 4.5)) for b in np.linspace(0, math.pi, 9)]
                pl.stroke(a, max(1, ink * .5), max(1, ink * .5), _sh(PAL["thatch"], .35), alpha=.6, clip=mf, taper=(0, 0))
            for k in range(-3, 4):
                a = [cam.pt((C[0] + k * (hd + .6) / 3.5, C[1] + 1.35 * math.sqrt(max(0, 1 - (k / 3.6) ** 2)) * math.cos(b) * .98, C[2] + (hw + .7) * math.sin(b))) for b in np.linspace(-1.5, 1.5, 9)]
                pl.stroke(a, max(1, ink * .4), max(1, ink * .4), _sh(PAL["thatch"], .3), alpha=.5, clip=mf, taper=(0, 0))
            for k in range(int(min(160, cam.rad(C, 2) / 2))):   # straw strokes
                q = cam.pt((C[0] + r_.uniform(-hd, hd), C[1] + r_.uniform(.1, 1.2), C[2] + r_.uniform(-hw, hw)))
                pl.stroke([q, (q[0] + r_.uniform(-2, 2), q[1] + cam.rad(C, .25))], max(1, ink * .35), 1, mix(PAL["thatch"], "#fff0c0", .4), alpha=.5, clip=mf, taper=(.2, .6))

    def _jangseung(self, pl, cam, P0, sg):
        """one of the pair of carved wooden guardian posts at the village entrance: a tall weathered post, a carved hat, big round eyes and a
        broad grin carved in the wood. Drawn straight: no gag, no lettering."""
        base = np.array(P0, float); h = 2.6
        a, b = cam.pt(base), cam.pt(base + [0, h, 0]); w_ = cam.rad(base, .22)
        if w_ < .6: return
        sh = D.taper_poly([a, b], w_ * 2, w_ * 1.8, taper=(0, 0))
        Lc = cam.light(self.S["sun"]); rd = self._rd(cam, base)
        m = form(pl, sh, PAL["jangseung"], light=Lc, shade=_sh(PAL["jangseung"], .5), core=.1, grad=.7, rim=mix(self.S["glow"], "#ffffff", .2), rim_dir=rd,
                 rim_px=max(1.5, w_ * .2), ink=max(1, w_ * .1), R=w_)
        mf = m.full()
        hc = cam.pt(base + [0, h * .78, 0]); r0 = w_ * .9
        cap = spline([(b[0] - r0 * 1.15, b[1] + r0 * .55), (b[0] - r0 * .9, b[1] - r0 * .3), (b[0], b[1] - r0 * .6), (b[0] + r0 * .9, b[1] - r0 * .3), (b[0] + r0 * 1.15, b[1] + r0 * .55)], t=.6)
        form(pl, cap, "#3a2e28", light=Lc, shade="#1a1210", core=.1, rim=mix(self.S["glow"], "#ffffff", .2), rim_dir=rd, rim_px=max(1, w_ * .1), ink=max(1, w_ * .08), R=r0)
        for s2 in (-1, 1):
            e = (hc[0] + s2 * r0 * .42, hc[1])
            pl.flat(ellipse(e[0], e[1], r0 * .3, r0 * .3), "#f2ece0", clip=mf); pl.flat(ellipse(e[0], e[1], r0 * .15, r0 * .15), "#2a1e18", clip=mf)
            pl.ink(ellipse(e[0], e[1], r0 * .3, r0 * .3), max(1, w_ * .06), "#2a1e18", clip=mf)
        pl.flat(ellipse(hc[0], hc[1] + r0 * .4, r0 * .14, r0 * .22), _sh(PAL["jangseung"], .4), clip=mf)
        mo = spline([(hc[0] - r0 * .55, hc[1] + r0 * .85), (hc[0] + r0 * .55, hc[1] + r0 * .85), (hc[0], hc[1] + r0 * 1.2)], t=.6)
        pl.flat(mo, "#2a1e18", clip=mf)
        for k in (-1, 0, 1): pl.flat(ellipse(hc[0] + k * r0 * .2, hc[1] + r0 * .92, r0 * .08, r0 * .09), "#f2ece0", clip=mf)
        for k in range(3):   # the weathered grain below the face
            y = hc[1] + r0 * (1.8 + k * .9)
            pl.stroke([(a[0] - w_ * .6, y), (a[0] + w_ * .5, y + w_ * .1)], max(1, w_ * .06), 1, _sh(PAL["jangseung"], .4), alpha=.6, clip=mf)
        pl.multiply(ellipse(a[0], a[1], w_ * 2.4, w_ * .6), (.5, .48, .52), alpha=.6, blur=max(1, w_ * .3))

    def _onggi(self, pl, cam, P0):
        """a row of brown earthenware jars (onggi) on a low stone platform (jangdokdae)"""
        base = np.array(P0, float)
        top = [base + v for v in ((-.6, .3, -1.6), (.6, .3, -1.6), (.6, .3, 1.6), (-.6, .3, 1.6))]
        self._face(pl, cam, top, PAL["stone_wall"], (0, 1, 0), ink=max(1, cam.rad(base, .02)))
        for k, (dz, s) in enumerate(((-1.1, .45), (-.2, .55), (.75, .42), (1.35, .3))):
            C = base + np.array([0, .3 + s * .9, dz])
            m = self._blob(pl, cam, C, (s * .9, s * .95, s * .9), PAL["onggi"], shade="#2a1810", ink=max(1, cam.rad(C, .02)), spec=(.18, 16), n=10)
            lid = C + np.array([0, s * .95, 0]); c = cam.pt(lid); rr = cam.rad(lid, s * .45)
            pl.flat(ellipse(c[0], c[1], rr, rr * .35), "#3a2418")

    def _yard_wall(self, pl, cam, P0):
        """the low stone wall along his yard, with the gap of the yard gate"""
        x = -4.2; ink = max(1, cam.rad(P0, .02))
        for z0, z1 in ((HOUSE["z"] - 7.0, HOUSE["z"] - 1.6), (HOUSE["z"] + .2, HOUSE["z"] + 5.0)):
            y0 = float(ground_h(x, (z0 + z1) / 2))
            fr = [(x, y0, z0), (x, y0, z1), (x, y0 + .9, z1), (x, y0 + .9, z0)]
            s = self._face(pl, cam, fr, PAL["stone_wall"], (1, 0, 0), ink=ink)
            if s is None: continue
            m = rast(s).full(); r_ = np.random.default_rng(abs(int(z0 * 10)))
            for row in range(4):
                for k in range(int((z1 - z0) / .45)):
                    zz = z0 + k * .45 + (row % 2) * .2 + r_.uniform(-.05, .05); yy = y0 + .12 + row * .22
                    q = [cam.pt((x + .01, yy + .09 * math.sin(u), zz + .2 * math.cos(u))) for u in np.linspace(0, 2 * math.pi, 10, endpoint=False)]
                    sh_ = spline(q, t=.8)
                    pl.flat(sh_, mix(PAL["stone_wall"], "#ffffff" if r_.random() < .5 else "#3a3430", r_.uniform(.05, .2)), clip=m)
                    pl.ink(sh_, max(1, ink * .5), "#3a3430", alpha=.6, clip=m)
            top = [(x - .25, y0 + .9, z0), (x + .25, y0 + .9, z0), (x + .25, y0 + .9, z1), (x - .25, y0 + .9, z1)]
            self._face(pl, cam, top, mix(PAL["stone_wall"], "#ffffff", .1), (0, 1, 0), ink=ink)

    def _washstones(self, pl, cam, P0):
        base = np.array(P0, float); r_ = np.random.default_rng(3)
        for k in range(4):
            C = base + np.array([k * .9 - 1.4, .02, r_.uniform(-.3, .3)])
            self._blob(pl, cam, C, (.45, .08, .32), mix(PAL["stone_grey"], "#d8d4c8", .3), ink=max(1, cam.rad(C, .015)), rot=r_.uniform(0, 90), n=8)

    def _bridge(self, pl, cam, P0):
        base = np.array(P0, float)
        for k in (-1, 0, 1):
            C = base + np.array([k * .5, .05, 0])
            self._blob(pl, cam, C, (.32, .09, 1.2), mix(PAL["stone_grey"], "#c8c0b0", .25), ink=max(1, cam.rad(C, .015)), n=8)

    def render_cached(self, *a, **k): return self.render(*a, **k)


# ============================================================================================================================
# ====================================================================== HIS ROOM: one 3D layout (A)
# ============================================================================================================================
# The ondol room in metres: floor y = 0, ceiling 2.3; x -1.8 (west, the screen side) .. +1.8 (east: the SLIDING HANJI DOOR to the porch);
# z -1.2 (south) .. 2.6 (north wall, the byeongpung). The yo lies along z, the pillow end north: head (-.35, z 2.15), feet z .3.
ROOM = dict(x0=-1.8, x1=1.8, z0=-1.2, z1=2.6, h=2.3, door_z=(.2, 1.6), door_y=(.22, 1.95))
MAT = dict(x=-.35, z_head=2.15, z_chest=1.55, z_feet=.3, w=.95)
ROOM_LIGHT = {
    # door: hanji glow colour, strength; amb: ambient colour; lamp: oil-lamp strength; pool: sun through the open door; outside colour
    "day_grey":    dict(door=("#e6ecf2", 1.0), amb=("#8a93a8", .42), lamp=0.0, pool=0.0, out="#dfe6ee", floor_k=.95),
    "night_lamp":  dict(door=("#5a6a98", .35), amb=("#3a4260", .3), lamp=1.0, pool=0.0, out="#2a3458", floor_k=.9),
    "dim_grey":    dict(door=("#c8d0dc", .6), amb=("#6a7088", .34), lamp=0.0, pool=0.0, out="#b8c0cc", floor_k=.85),
    "cycle":       dict(door=("#e6ecf2", 1.0), amb=("#8a93a8", .42), lamp=0.0, pool=0.0, out="#dfe6ee", floor_k=.95),
    "boy_day":     dict(door=("#fff0d4", 1.15), amb=("#a09aa0", .46), lamp=0.0, pool=.0, out="#fff4e0", floor_k=1.0),
    "tier1":       dict(door=("#ffeacc", 1.1), amb=("#8e8c98", .42), lamp=0.0, pool=0.0, out="#fff0d8", floor_k=1.0),
    "tier2":       dict(door=("#ffdca8", 1.3), amb=("#968a8e", .44), lamp=0.0, pool=0.0, out="#ffe8c0", floor_k=1.0),
    "tier3":       dict(door=("#ffc878", 1.55), amb=("#9a8478", .46), lamp=0.0, pool=0.0, out="#ffdca0", floor_k=1.0),
    "tier4":       dict(door=("#ffb450", 2.0), amb=("#a07c62", .5), lamp=0.0, pool=0.0, out="#ffd080", floor_k=1.05),
    "dark_cool":   dict(door=("#7a88b0", .4), amb=("#323a58", .28), lamp=0.0, pool=0.0, out="#5a6890", floor_k=.85),
    "door_bright": dict(door=("#fff4dc", 1.3), amb=("#a8a4a8", .5), lamp=0.0, pool=1.0, out="#fff6e4", floor_k=1.0, door_open=1.0),
}

def _hash2(i, j, s=0):
    v = np.sin(i * 127.1 + j * 311.7 + s * 74.7) * 43758.5453
    return v - np.floor(v)

class Room:
    """HIS ROOM as ONE 3D layout: the yellow OILED-PAPER ondol floor (square sheets, glossy, the door's glow reflected), hanji walls between
    dark wooden posts, a papered ceiling with rafters, the SLIDING HANJI DOOR with its wooden lattice on the east wall (door=0 shut .. 1
    open: the porch and the bright yard beyond), the BYEONGPUNG (folding screen, six panels of plain plum branches) along the north wall,
    the oil-lamp stand (deungjan) in the north-west corner. The yo / ibul / begae / soban are cast props (mat(), quilt(), begae(),
    soban()) placed by the shot at pts['mat_*'] / pts['soban'].
    Room.cam(name) -> PCam for ROOM_CAMS (BED_TOPDOWN = TOPDOWN_LOCK); Room().render(cam, tod, door=None, door_glow=None, amb=None, lamp=None,
    pool=None, screen=True, lamp_stand=True) -> dict(img, occl, depth, pts, L, cam, door_mask, pool_mask). B's own light states (cycle, tiers)
    can pass door_glow=(col, k), amb=(col, k), lamp=k, pool=k to override the tod. pts: mat_head, mat_chest, mat_feet, mat_c, soban, door,
    door_top, lamp, screen, sill. Room.floor_pt(cam, x, z) / Room.pt(cam, (x, y, z)) project world points."""
    CAMS = {
        "FLOOR_SIDE":   ((-1.55, .3, 1.05), (1.8, .55, 1.75), 760.0),
        "DOORSILL_LOW": ((2.75, .12, .95), (-.6, .25, 1.55), 900.0),
        "SOBAN_LOW":    ((.95, .3, 1.35), (-.6, .25, 2.1), 880.0),
        "OTS_SON":      ((.55, .75, 1.8), (-.4, .18, 2.2), 900.0),
        "FAMILY_HIGH":  ((1.1, 2.15, .3), (-.35, 0.0, 1.55), 700.0),
        "MAT_LOW_FACE": ((-.4, .24, 2.28), (1.8, .55, .4), 860.0),
        "HANDS_HIGH":   ((-.35, 1.45, 1.15), (-.35, 0.0, 1.62), 900.0),
        "BED_TOPDOWN":  ((-.35, 2.25, .97), (-.35, -1.0, .97001), 1000.0, (0, 0, 1)),
        "FACE_HIGH":    ((-.1, 1.05, 1.85), (-.38, .1, 2.25), 900.0),
        "DOOR_IN":      ((-1.3, .9, 1.35), (1.8, .95, .9), 800.0),
        "BOY_CLOSE":    ((-.25, .8, .95), (1.8, .85, .9), 1000.0),
        "BOY_SIT_HIGH": ((-.9, 1.6, 1.85), (.7, .25, .8), 800.0),
        "TWO_SHOT":     ((-1.55, .6, -.6), (.5, .45, 1.9), 780.0),
        "BOY_TIER":     ((-1.1, .72, 1.3), (1.8, .95, .95), 900.0),
        "TIER4_LOW":    ((-1.2, .2, 1.25), (1.8, 1.25, 1.0), 780.0),
        "PILLOW_CLOSE": ((-.75, .3, 2.3), (.4, .32, 1.5), 1000.0),
        "UPRIGHT_LOW":  ((.85, .22, .55), (-.4, .85, 2.0), 800.0),
        "QUILT_THROW":  ((1.25, 1.05, -.2), (-.4, .4, 1.6), 750.0),
        "DOOR_HALF":    ((-1.1, .8, 2.25), (1.8, .9, .9), 800.0),
        "DOORWAY_OTS":  ((2.55, 1.45, .9), (-.5, .2, 1.75), 800.0),
    }
    CAM_TOD = {"DOORSILL_LOW": dict(door=1.0), "DOORWAY_OTS": dict(door=1.0), "DOOR_HALF": dict(door=.5)}

    @staticmethod
    def cam(name, cx=540.0, cy=960.0, zoom=1.0):
        c = Room.CAMS[name]
        return PCam(c[0], c[1], up=c[3] if len(c) > 3 else (0, 1, 0), f=c[2] * zoom, cx=cx, cy=cy)

    @staticmethod
    def cam_at(eye, target, f=900.0, cx=540.0, cy=960.0, roll=0.0, up=(0, 1, 0)):
        return PCam(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll)

    @staticmethod
    def pt(cam, P): return cam.pt(P) if cam.depth(P) > .02 else (-9999.0, -9999.0)
    @staticmethod
    def floor_pt(cam, x, z): return Room.pt(cam, (x, 0.0, z))

    def render(self, cam, tod="day_grey", door=None, door_glow=None, amb=None, lamp=None, pool=None, screen=None, lamp_stand=True):
        S = dict(ROOM_LIGHT[tod]); R = ROOM
        if door is None: door = S.get("door_open", 0.0)
        name = [k for k, v in Room.CAMS.items() if np.allclose(v[0], cam.e)]
        if door_glow is not None: S["door"] = door_glow
        if amb is not None: S["amb"] = amb
        if lamp is not None: S["lamp"] = lamp
        if pool is not None: S["pool"] = pool
        self.S = S
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        d = cam.fwd[None, None, :] + cam.r[None, None, :] * dx[..., None] + cam.u[None, None, :] * dy[..., None]
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e
        best = np.full((H, W), np.inf); mat = np.zeros((H, W), np.int8); nrm = np.zeros((H, W, 3))
        dz0, dz1 = R["door_z"]; dy0, dy1 = R["door_y"]; slide = (dz1 - dz0) * door
        def plane(axis, val, nvec, mid, bounds, hole=None):
            dd = d[..., axis]
            with np.errstate(divide="ignore", invalid="ignore"):
                t = (val - e[axis]) / dd
            P = e[None, None, :] + d * t[..., None]
            ok = (t > 1e-3) & np.isfinite(t)
            for ax, (lo, hi) in bounds.items(): ok &= (P[..., ax] >= lo) & (P[..., ax] <= hi)
            if hole is not None: ok &= ~hole(P)
            win = ok & (t < best)
            best[win] = t[win]; mat[win] = mid; nrm[win] = nvec
        X, Y, Z = 0, 1, 2
        inside_x = (R["x0"], R["x1"]); inside_z = (R["z0"], R["z1"])
        opening = lambda P: (P[..., Z] > dz0) & (P[..., Z] < dz1) & (P[..., Y] > dy0) & (P[..., Y] < dy1)
        plane(Y, 0.0, (0, 1, 0), 1, {X: inside_x, Z: inside_z})                                # floor
        plane(Y, R["h"], (0, -1, 0), 2, {X: inside_x, Z: inside_z})                            # ceiling
        plane(X, R["x0"], (1, 0, 0), 3, {Y: (0, R["h"]), Z: inside_z})                         # west wall
        plane(X, R["x1"], (-1, 0, 0) if e[0] < R["x1"] else (1, 0, 0), 3 if e[0] < R["x1"] else 8, {Y: (0 if e[0] < R["x1"] else -.6, R["h"]), Z: inside_z}, hole=opening)
        plane(Z, R["z1"], (0, 0, -1), 4, {Y: (0, R["h"]), X: inside_x})                        # north wall (the screen's)
        plane(Z, R["z0"], (0, 0, 1), 3, {Y: (0, R["h"]), X: inside_x})                         # south wall
        # the sliding door panel (just inside the east wall), slid north by `door`
        pz0, pz1 = dz0 + slide, dz1 + slide
        plane(X, R["x1"] - .03, (-1, 0, 0) if e[0] < R["x1"] else (1, 0, 0), 5, {Y: (dy0, dy1), Z: (pz0, min(pz1, R["z1"]))})
        # outside: the maru porch, the yard, the far yard wall (bright)
        plane(Y, -.05, (0, 1, 0), 6, {X: (R["x1"], R["x1"] + 1.1), Z: (-3, 5)})
        plane(Y, -.5, (0, 1, 0), 7, {X: (R["x1"] + 1.1, 12), Z: (-8, 10)})
        plane(X, 9.0, (-1, 0, 0), 9, {Y: (-1, 30), Z: (-30, 30)})
        P = e[None, None, :] + d * np.where(np.isfinite(best), best, 50)[..., None]
        Px, Py, Pz = P[..., 0], P[..., 1], P[..., 2]
        img = np.zeros((H, W, 3), np.float32)
        dcol = np.array(D.C(S["door"][0]), np.float32); dk = S["door"][1]
        acol = np.array(D.C(S["amb"][0]), np.float32); ak = S["amb"][1]
        # light: the door as an area light (5 samples), the ambient, the lamp
        Lsum = np.zeros((H, W), np.float64)
        for sz in np.linspace(dz0 + .15, dz1 - .15, 3):
            for sy in (dy0 + .4, dy1 - .45):
                Lp = np.array([R["x1"], sy, sz]); v = Lp[None, None, :] - P; dist2 = (v ** 2).sum(2); v /= np.sqrt(dist2)[..., None]
                Lsum += np.clip((nrm * v).sum(2), 0, 1) * np.clip(-v[..., 0], 0, 1) / (1 + dist2 * .55)
        Lsum = Lsum / 6 * 2.2
        lamp_pos = np.array([-1.5, .78, 2.3])
        v = lamp_pos[None, None, :] - P; dist2 = (v ** 2).sum(2); v /= np.sqrt(dist2)[..., None]
        Llamp = np.clip((nrm * v).sum(2), 0, 1) / (1 + dist2 * 1.6) * 1.6 * S["lamp"]
        # AO toward the room's edges
        ao = np.ones((H, W))
        for dist in (Px - R["x0"], R["x1"] - Px, Pz - R["z0"], R["z1"] - Pz, Py, R["h"] - Py):
            ao *= 1 - .35 * np.exp(-np.clip(dist, 0, 9) / .22)
        inroom = (mat >= 1) & (mat <= 4)
        # albedo per material
        alb = np.zeros((H, W, 3), np.float32)
        n1 = _vnoise(Px * 3 + Py * 2, Pz * 3 - Py, 4, 1.0)
        # 1 floor: oiled-paper sheets .55 m, brick-bonded, each its own tone; dark seams; worn sheen
        su, sv = Px / .55 + .5 * (np.floor(Pz / .55) % 2), Pz / .55
        iu, iv = np.floor(su), np.floor(sv)
        tone = _hash2(iu, iv, 3)
        fl = np.array(D.C(PAL["ondol_floor"]), np.float32) * (1.0 + .1 * tone[..., None]) * (1 + .05 * n1[..., None]) * 1.15
        seam = (np.minimum(su - iu, 1 - (su - iu)) < .01) | (np.minimum(sv - iv, 1 - (sv - iv)) < .01)
        fl = np.where(seam[..., None], fl * .84, fl) * S.get("floor_k", 1.0)
        alb = np.where((mat == 1)[..., None], fl, alb)
        # 2 ceiling: paper with rafters every .6 m
        ce = np.array(D.C(PAL["hanji"]), np.float32) * .8
        raft = (np.abs(((Pz + .3) / .6) % 1 - .5) > .47)
        alb = np.where((mat == 2)[..., None], np.where(raft[..., None], np.array(D.C("#8a6a50"), np.float32), ce * np.array([1.0, .97, .92], np.float32)), alb)
        # 3/4 walls: hanji between posts, baseboard, lintel
        wall = np.array(D.C(PAL["hanji"]), np.float32) * (.93 + .05 * n1[..., None])
        along = np.where(np.abs(nrm[..., 0]) > .5, Pz, Px)
        post = (np.abs(((along - R["z0"]) / 1.9) % 1 - .5) > .47) | (Py < .1) | (np.abs(Py - 1.98) < .05)
        wood = np.array(D.C("#5e4230"), np.float32) * (.9 + .1 * n1[..., None])
        alb = np.where(((mat == 3) | (mat == 4))[..., None], np.where(post[..., None], wood, wall), alb)
        # 5 the door: hanji over a wooden lattice
        lz = (Pz - pz0) / .19; ly = (Py - dy0) / .26
        bar = (np.abs(lz - np.round(lz)) < .07) | (np.abs(ly - np.round(ly)) < .055) | (Pz - pz0 < .035) | (pz1 - Pz < .035) | (Py - dy0 < .04) | (dy1 - Py < .04)
        # 8 the outside wall (from the porch): mud plaster with posts
        alb = np.where((mat == 8)[..., None], np.where((np.abs(((Pz - R["z0"]) / 1.9) % 1 - .5) > .46)[..., None], wood, np.array(D.C(PAL["mud_wall"]), np.float32)), alb)
        # 6 porch boards, 7 yard, 9 the far yard wall / light
        boards = np.array(D.C("#a8825a"), np.float32) * (.88 + .14 * _hash2(np.floor(Pz / .22), 1, 5)[..., None])
        alb = np.where((mat == 6)[..., None], np.where((np.abs((Pz / .22) % 1 - .5) > .46)[..., None], boards * .7, boards), alb)
        ocol = np.array(D.C(S["out"]), np.float32)
        alb = np.where((mat == 7)[..., None], ocol * np.array([1.0, .95, .85], np.float32) * (.9 + .06 * n1[..., None]), alb)
        alb = np.where((mat == 9)[..., None] | ~np.isfinite(best)[..., None], ocol, alb)
        # shade
        light = acol[None, None, :] * (ak * 1.6) * ao[..., None] + dcol[None, None, :] * (dk * Lsum)[..., None] * ao[..., None] \
            + np.array([1.0, .66, .32], np.float32) * Llamp[..., None]
        img = alb * light * 1.55 * np.where(mat == 1, 1.25, 1.0)[..., None]
        # the sun pool through an open door
        if S["pool"] > 0 and door > .05:
            sun = unit(np.array([-1.0, -.85, -.25]))
            with np.errstate(divide="ignore", invalid="ignore"):
                tq = (R["x1"] - Px) / (-sun[0])
            Q = P - sun[None, None, :] * tq[..., None]
            lit = (mat == 1) & (Q[..., 2] > dz0) & (Q[..., 2] < dz0 + slide) & (Q[..., 1] > dy0) & (Q[..., 1] < dy1)
            pm = cv2.GaussianBlur(lit.astype(np.float32), (0, 0), 3)
            img = img + (np.array([1.0, .86, .6], np.float32) * .55 * S["pool"]) * pm[..., None] * alb * 2
            self.pool_mask = pm
        else: self.pool_mask = np.zeros((H, W), np.float32)
        # emissive: the door paper and the outside
        door_m = (mat == 5)
        paper = dcol * (.55 + .45 * dk) * (.96 + .04 * n1[..., None])
        latt = np.array(D.C(PAL["lattice"]), np.float32) * (.5 + .25 * dk)
        if e[0] > R["x1"]: paper = np.array(D.C(PAL["hanji"]), np.float32) * (ocol * .9 + .1)
        img = np.where(door_m[..., None], np.where(bar[..., None], latt, paper), img)
        outm = (mat >= 6) & (mat != 8)
        img = np.where(((mat == 9) | ~np.isfinite(best))[..., None], ocol * 1.05, img)
        img = np.where((mat == 7)[..., None], alb * (.95 + .1 * dk), img)
        img = np.where((mat == 6)[..., None], alb * (.75 + .2 * dk), img)
        # glossy floor: the door's reflection (mirror the ray, see if it meets the door / opening)
        fm = mat == 1
        if fm.any():
            rd_ = d.copy(); rd_[..., 1] *= -1
            with np.errstate(divide="ignore", invalid="ignore"):
                tr = (R["x1"] - Px) / rd_[..., 0]
            Q = P + rd_ * tr[..., None]
            hitd = fm & (tr > 0) & (Q[..., 2] > dz0) & (Q[..., 2] < dz1) & (Q[..., 1] > dy0) & (Q[..., 1] < dy1)
            refl = cv2.GaussianBlur(hitd.astype(np.float32), (0, 0), 16) * fm * np.exp(-np.clip(tr, 0, 20) / 2.5)
            img = img + (dcol * .13 * dk)[None, None, :] * refl[..., None]
        # ink on the edges where materials meet (a drawn room, not a render)
        edge = cv2.Canny((mat * 30).astype(np.uint8), 10, 20) > 0
        edge = cv2.dilate(edge.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(np.float32)
        edge = cv2.GaussianBlur(edge, (0, 0), .7) * .55
        img = img * (1 - edge[..., None]) + np.array(INK_W, np.float32) * edge[..., None]
        img = img.astype(np.float32)
        self.depth = np.where(np.isfinite(best), (P - e) @ cam.fwd, np.inf).astype(np.float32)
        # objects: the folding screen, the lamp stand
        pl = Plane()
        if screen is None: screen = cam.fwd[1] > -.85            # a straight-down lens hides the screen (it would loom over the pillow)
        if screen: self._screen(pl, cam)
        if lamp_stand: self._lamp(pl, cam)
        img = D.compose([(pl, {})], base=img)
        door_mask = cv2.GaussianBlur(((mat == 5) | ((mat >= 6) & (mat != 8))).astype(np.float32), (0, 0), 1)
        def P_(q): return Room.pt(cam, q)
        pts = dict(mat_head=P_((MAT["x"], .12, MAT["z_head"])), mat_chest=P_((MAT["x"], .18, MAT["z_chest"])), mat_feet=P_((MAT["x"], .1, MAT["z_feet"])),
                   mat_c=P_((MAT["x"], .06, (MAT["z_head"] + MAT["z_feet"]) / 2)), soban=P_((.55, .3, 2.0)), door=P_((R["x1"], (dy0 + dy1) / 2, (dz0 + dz1) / 2)),
                   door_top=P_((R["x1"], dy1, (dz0 + dz1) / 2)), lamp=P_(tuple(lamp_pos)), screen=P_((-.5, .7, R["z1"] - .1)), sill=P_((R["x1"], dy0, (dz0 + dz1) / 2)))
        L = dict(core=[], glow=[], haze=[])
        dp = pts["door"]
        if -400 < dp[0] < W + 400 and -400 < dp[1] < H + 400 and e[0] < R["x1"]:
            L["glow"].append((dp[0], dp[1], 700, tuple(dcol), .22 * dk))
        if S["lamp"] > 0:
            lp = pts["lamp"]
            if -200 < lp[0] < W + 200: L["glow"].append((lp[0], lp[1] - 10, 360, (1, .7, .35), .45 * S["lamp"])); L["core"].append((lp[0], lp[1] - 10, 60, (1, .85, .55), .7 * S["lamp"]))
        return dict(img=np.clip(img, 0, 1.5), occl=np.ones((H, W), np.float32), depth=self.depth, pts=pts, L=L, cam=cam, door_mask=door_mask,
                    pool_mask=self.pool_mask, mat_id=mat)

    def _quad(self, pl, cam, Q, col, ink=1.5, alpha=1.0, clip=None):
        if min(cam.depth(q) for q in Q) < .03: return None
        shp = poly([cam.pt(q) for q in Q]); pl.flat(shp, col, alpha=alpha, clip=clip)
        if ink: pl.ink(shp, ink, INK_W, alpha=.8)
        return shp

    def _screen(self, pl, cam):
        """the BYEONGPUNG: six panels in a zigzag along the north wall, dark wooden frames, plain cream silk, PLUM BRANCHES (no text)"""
        R = ROOM; zb = R["z1"] - .12; x0, w, h, y0 = -1.65, .38, 1.25, .04
        S = self.S; k = S["amb"][1] * .9 + S["door"][1] * .35 + S["lamp"] * .3
        r_ = np.random.default_rng(14)
        for i in range(6):
            xa, xb = x0 + i * w, x0 + (i + 1) * w
            za, zb_ = zb - (.08 if i % 2 else 0), zb - (0 if i % 2 else .08)
            Q = [(xa, y0, za), (xb, y0, zb_), (xb, y0 + h, zb_), (xa, y0 + h, za)]
            if min(cam.depth(q) for q in Q) < .03: continue
            shade = .8 + .2 * (i % 2)
            fcol = tuple(np.clip(np.array(D.C("#4a3024"), np.float32) * k * 1.3, 0, 1))
            self._quad(pl, cam, Q, fcol, ink=1.2)
            inset = [(xa + .03, y0 + .08, za + (zb_ - za) * .08), (xb - .03, y0 + .08, zb_ - (zb_ - za) * .08), (xb - .03, y0 + h - .06, zb_ - (zb_ - za) * .08), (xa + .03, y0 + h - .06, za + (zb_ - za) * .08)]
            sc = tuple(np.clip(np.array(D.C(PAL["screen_plum"]), np.float32) * k * 1.25 * shade, 0, 1))
            shp = self._quad(pl, cam, inset, sc, ink=0)
            if shp is None: continue
            m = rast(shp).full()
            def U(u, v):   # panel coords 0..1
                a = np.array(inset[0]) + (np.array(inset[1]) - np.array(inset[0])) * u
                return cam.pt(a + (np.array(inset[3]) - np.array(inset[0])) * v)
            bc = tuple(np.clip(np.array(D.C("#3a2a24"), np.float32) * (k * .8 + .3), 0, 1))
            pk = tuple(np.clip(np.array(D.C("#e8a0a8"), np.float32) * (k * 1.1 + .1), 0, 1))
            wsc = cam.rad(inset[0], .012)
            # one branch per panel continuing across the screen: from low-left rising
            vb = .25 + .5 * ((i * .37) % 1)
            br = [U(0, vb), U(.35, vb + .12), U(.7, vb + .05 + .1 * math.sin(i)), U(1, vb + .2)]
            pl.stroke(br, max(1, wsc * 1.6), max(1, wsc * .6), bc, clip=m, taper=(0, .3))
            tw = [U(.45, vb + .1), U(.55, vb + .25), U(.6, vb + .35)]
            pl.stroke(tw, max(1, wsc), max(1, wsc * .4), bc, clip=m, taper=(0, .5))
            for q in range(9):
                u, v = r_.uniform(.1, .95), vb + r_.uniform(-.02, .3)
                c = U(u, v); rr = max(1.2, wsc * 1.3)
                pl.flat(ellipse(c[0], c[1], rr, rr), pk, clip=m); pl.flat(ellipse(c[0], c[1], rr * .35, rr * .35), "#f8e8a0", clip=m)
        return pl

    def _lamp(self, pl, cam):
        """the DEUNGJAN: a slim wooden lamp stand with a small oil dish; the flame only when lamp > 0"""
        base = np.array([-1.5, 0, 2.3]); top = base + [0, .74, 0]
        if cam.depth(base) < .05 or cam.depth(top) < .05: return
        a, b = cam.pt(base), cam.pt(top); w_ = cam.rad(base, .025)
        k = self.S["amb"][1] + self.S["lamp"] * .8 + self.S["door"][1] * .3
        col = tuple(np.clip(np.array(D.C("#5a3a26"), np.float32) * k * 1.2, 0, 1))
        pl.stroke([a, b], max(1.5, w_ * 2), max(1.2, w_ * 1.6), col, taper=(0, 0)); pl.ink(D.taper_poly([a, b], max(1.5, w_ * 2), max(1.2, w_ * 1.6), (0, 0)), 1.2, INK_W)
        c = cam.pt(base + [0, .02, 0]); r0 = cam.rad(base, .14)
        pl.flat(ellipse(c[0], c[1], r0, r0 * .35), col); pl.ink(ellipse(c[0], c[1], r0, r0 * .35), 1.2, INK_W)
        c = cam.pt(top); r1 = cam.rad(top, .08)
        pl.flat(ellipse(c[0], c[1], r1, r1 * .35), col); pl.ink(ellipse(c[0], c[1], r1, r1 * .35), 1.2, INK_W)
        if self.S["lamp"] > 0:
            f = cam.pt(top + [0, .05, 0]); rf = cam.rad(top, .022)
            pl.flat(spline([(f[0], f[1] - rf * 3), (f[0] + rf, f[1]), (f[0], f[1] + rf * .8), (f[0] - rf, f[1])], t=.8), "#ffd890")
            pl.flat(ellipse(f[0], f[1] + rf * .1, rf * .45, rf * .9), "#fff6e0")


def cast_hash():
    """the hash B and C put in their bake keys (Keeper already includes it)"""
    return _filehash(__file__, D.__file__)
