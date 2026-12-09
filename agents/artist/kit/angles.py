"""angles.py - the character REDRAWN for every camera (user correction 2026-12-07).

The old way (doodle.person + pitch slides + keystone/persp warps of the finished layer) is one flat front drawing bent toward an
angle; the user called it "a cutout photo". This kit keeps the approved Historically look (round white head, flat face, ball hands,
pear body, dark purple-brown ink, flat colour + one crisp shadow shape, warm rim light) but BUILDS the figure each time as simple
volumes standing in a 3D place, and then draws the volumes as they look from that camera:

  * head   = a sphere. Its outline is always a circle (house rule), but the face is drawn ON the ball: eyes, brows and mouth are small
             shapes in the ball's tangent plane, projected, so from below they ride up under the brim, from above they slide down,
             in profile one eye sits at the edge, from behind there is no face. The form shadow is the sphere's real terminator.
  * body   = a lathe (a stack of rings, a pear). Its silhouette is the hull of the projected rings, so from below it flares wide at the
             hips/hem with tiny shoulders, from above it tapers to the feet. Every band (belt, trouser top, hem, webbing) is the
             VISIBLE arc of a ring, so it curves like a frown from below and like a smile from above, by itself, as in the reference.
             The form shadow is the real terminator of the lathe (n.L < 0), not an offset copy.
  * limbs  = tapered tubes between 3D joints (simple 2-bone IK); near parts are bigger because they are nearer (true perspective),
             overlap order comes from depth.
  * hands  = balls. Boots, hat (crown lathe + brim ring split into back/front halves round the head), rifle, kukri and grenade are
             built the same way.
  * place  = the trench is built in 3D too (walls, revetment logs, sandbags, floor), so the camera that sees the figure sees the
             place with the same perspective; the jungle beyond is billboards sized by distance.

Nothing is warped after drawing. To change the angle, move the camera and draw again.
Units: head radius = 1 (= 100 px in doodle at s = 1). A standing figure: ground Y = 0, head centre Y = 6 (doodle FOOT = 600).
"""
import math, random
import numpy as np
import skia
import doodle as D
from doodle import C, fillp, strokep, poly, smooth, oval, minus, union, inter, ink_line, shade_of, INK

W, H = 1080, 1920

# ------------------------------------------------------------ coloured light (night firelight / flare)
# The figure is drawn in flat local colours. Under a coloured light the lit side takes the key colour and the shadow side the fill
# colour: both are applied HERE, as the colours are made, so every flat shape stays flat (no filter over the finished picture).
#   LIGHTING = None                      -> plain daylight, local colours as they are
#   LIGHTING = dict(key=(r,g,b), fill=(r,g,b), keep=set_of_hex)   multipliers 0..1.3; `keep` colours are never tinted (rims, flames)
LIGHTING = None
_C0, _SH0 = C, shade_of
def _mul(rgb, m): return [max(0, min(255, int(v * k))) for v, k in zip(rgb, m)]
def _rgb_hex(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]
def _rgb_int(v): return [(v >> 16) & 255, (v >> 8) & 255, v & 255], (v >> 24) & 255
def C(h, a=255):
    if LIGHTING is None or not isinstance(h, str) or h.lower() in LIGHTING.get("keep", ()): return _C0(h, a)
    hl = h.lower()
    if hl == SKIN_SH: return _C0(LIGHTING.get("skin_sh", "#c4b19c"), a)     # faces and hands: shadow is a warm grey-tan, never blue
    if hl == "#ffffff": return _C0(LIGHTING.get("skin", "#fff4e2"), a)       # white skin stays white/cream under any light
    return skia.Color(*_mul(_rgb_hex(h), LIGHTING["key"]), a)
def shade_of(h, k=.68, toward=(70, 50, 110)):
    v = _SH0(h, k, toward)
    if LIGHTING is None: return v
    rgb, a = _rgb_int(v); return skia.Color(*_mul(rgb, LIGHTING["fill"]), a)


# ============================================================ vectors and rotations
def V(*a): return np.array(a, dtype=float)
def nrm(v):
    n = float(np.linalg.norm(v)); return v / n if n > 1e-9 else v
def Ry(a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def Rx(a):                                   # positive = the +y axis tips toward +z (lean forward / look down)
    a = math.radians(a); c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def Rz(a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def mix(a, b, t): return a + (b - a) * t
def hexmix(h1, h2, t):
    a = [int(h1.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]; b = [int(h2.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))
def colint(h, a=255): return C(h, a) if isinstance(h, str) else h


# ============================================================ camera
class Cam:
    """a pinhole camera. pos/look in world units, f in px (small f = wide lens = strong perspective). up: world up hint (use (0,0,1)
    or (1,0,0) for a straight-down camera). roll in degrees (Dutch tilt)."""
    def __init__(s, pos, look, f=1300, cx=W / 2, cy=H / 2, roll=0.0, up=(0, 1, 0), near=0.25):
        s.pos = V(*pos); s.look = V(*look); s.f = f; s.cx = cx; s.cy = cy; s.near = near
        fwd = nrm(s.look - s.pos); upv = V(*up)
        if abs(float(fwd @ nrm(upv))) > .995: upv = V(0, 0, 1)
        right = nrm(np.cross(fwd, upv)); up2 = np.cross(right, fwd)
        if roll:
            r = math.radians(roll); right, up2 = right * math.cos(r) + up2 * math.sin(r), -right * math.sin(r) + up2 * math.cos(r)
        s.right, s.up, s.fwd = right, up2, fwd
        s.R = np.stack([right, up2, fwd])
    def cc(s, p): return s.R @ (np.asarray(p, float) - s.pos)          # camera coords: x right, y up, z depth
    def depth(s, p): return float(s.cc(p)[2])
    def pt(s, p):
        q = s.cc(p); z = max(q[2], s.near); return (s.cx + s.f * q[0] / z, s.cy - s.f * q[1] / z)
    def sc(s, p): return s.f / max(s.depth(p), s.near)                 # px per world unit at p
    def d2(s, v):
        """screen direction (unit, y down) of a world direction"""
        q = s.R @ np.asarray(v, float); n = math.hypot(q[0], q[1]) or 1; return (q[0] / n, -q[1] / n)
    def tocam(s, p): return nrm(s.pos - np.asarray(p, float))
    def poly3(s, pts):
        """project a 3D polygon, clipped at the near plane (so floors and walls running past the lens are right)"""
        q = [s.cc(p) for p in pts]; out = []; n = len(q); zn = s.near + .02
        for i in range(n):
            a, b = q[i], q[(i + 1) % n]; ina, inb = a[2] >= zn, b[2] >= zn
            if ina: out.append(a)
            if ina != inb:
                t = (zn - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
        return [(s.cx + s.f * p[0] / p[2], s.cy - s.f * p[1] / p[2]) for p in out]


# ============================================================ look constants (the house look, from doodle)
LW = .135            # outline stroke width as a fraction of the local px-per-unit (head radius 100 px -> 13.5 px stroke, ~7 px outside, like doodle)
LW_MAX = 26.0        # big close-ups: the reference's line does not grow without limit
SKIN_SH = "#cbc4d6"  # the head's crisp shadow (lavender-grey, 81)
RIM = "#ffd29a"      # warm rim from the back light (the team's lighting; never a cold rim)

def lw_at(scale):
    w = LW * scale
    return w if w < 14 else 14 + (w - 14) * .45 if w < 40 else min(LW_MAX, 14 + 26 * .45 + (w - 40) * .2)


class Light:
    """key = world direction TOWARD the key light (one strong light). rim = world direction toward the back light (or None)."""
    def __init__(s, key=(-.55, .7, -.45), rim=(.6, .45, .65), rim_w=.09, rim_col=RIM, rim_a=210):
        s.key = nrm(V(*key)); s.rim = nrm(V(*rim)) if rim is not None else None; s.rim_w = rim_w; s.rim_col = rim_col; s.rim_a = rim_a


# ============================================================ 2D helpers
def hull(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    if len(pts) < 3: return pts
    def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def circle_pts(x, y, r, n=20): return [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

def taper(pts, ws, closed_caps=True):
    """a tube through 2D points with a width per point: the union of hulls of consecutive end circles (round joints, no kinks)"""
    out = None
    for i in range(len(pts) - 1):
        h = poly(hull(circle_pts(*pts[i], ws[i] / 2) + circle_pts(*pts[i + 1], ws[i + 1] / 2)))
        out = h if out is None else union(out, h)
    return out

def paint(c, path, fill, lw, light2=None, shade=None, shade_k=.0, rim2=None, rim_w=0, rim_col=RIM, rim_a=200, line=True, extra=None, hi=None):
    """the house finish for one form: dark outline under the fill (thicker on the side away from the light), flat fill, one crisp shadow
    shape on the side away from the light (an offset copy), an optional warm rim strip on the back-light side, an extra painter."""
    if path is None or path.isEmpty(): return
    if line:
        c.drawPath(path, strokep(INK, lw))
        if light2:
            for k in (.5, 1.0): c.drawPath(D.moved(path, -light2[0] * lw * .42 * k, -light2[1] * lw * .42 * k), strokep(INK, lw))
    c.drawPath(path, fillp(colint(fill) if isinstance(fill, str) else fill))
    c.save(); c.clipPath(path, doAntiAlias=True)
    if shade is not None and light2 and shade_k:
        c.drawPath(minus(path, D.moved(path, light2[0] * shade_k, light2[1] * shade_k)), fillp(colint(shade) if isinstance(shade, str) else shade))
    if hi is not None and light2: c.drawPath(minus(path, D.moved(path, -light2[0] * hi[1], -light2[1] * hi[1])), fillp(colint(hi[0], 110)))
    if extra: extra(c)
    if rim2 and rim_w:
        c.drawPath(minus(path, D.moved(path, -rim2[0] * rim_w, -rim2[1] * rim_w)), fillp(C(rim_col, rim_a)))
    c.restore()


# ============================================================ the lathe (body, hat crown, helmet, grenade)
class Lathe:
    """rings along an axis. frame: origin O, unit axes ex (side), ey (axis), ez (front). prof: list of (h, rx, rz) along ey.
    twist: degrees the rings turn about the axis per unit of t (chest twist). bend: forward bow of the axis (units at the top)."""
    def __init__(s, O, ex, ey, ez, prof, na=72, twist=0.0, bend=0.0, sag=None):
        s.O, s.ex, s.ey, s.ez = V(*O), nrm(V(*ex)), nrm(V(*ey)), nrm(V(*ez)); s.prof = prof; s.na = na; s.twist = twist; s.bend = bend
        s.h0, s.h1 = prof[0][0], prof[-1][0]; s.sag = sag
    def radii(s, h):
        """smooth (Catmull-Rom) through the profile, so the slope and the normals have no facets and the terminator runs smooth"""
        p = s.prof; n = len(p)
        if h <= p[0][0]: return p[0][1], p[0][2]
        if h >= p[-1][0]: return p[-1][1], p[-1][2]
        i = max(0, min(n - 2, next(j for j in range(n - 1) if h <= p[j + 1][0])))
        t = (h - p[i][0]) / max(1e-9, p[i + 1][0] - p[i][0])
        q0 = p[max(0, i - 1)]; q1 = p[i]; q2 = p[i + 1]; q3 = p[min(n - 1, i + 2)]
        def cr(a, b, c_, d):
            return .5 * ((2 * b) + (-a + c_) * t + (2 * a - 5 * b + 4 * c_ - d) * t * t + (-a + 3 * b - 3 * c_ + d) * t * t * t)
        rx = cr(q0[1], q1[1], q2[1], q3[1]); rz = cr(q0[2], q1[2], q2[2], q3[2])
        lo_x, hi_x = min(q1[1], q2[1]), max(q1[1], q2[1]); lo_z, hi_z = min(q1[2], q2[2]), max(q1[2], q2[2])
        pad = .08 * max(hi_x, 1e-3)
        return max(1e-3, min(max(rx, lo_x - pad), hi_x + pad)), max(1e-3, min(max(rz, lo_z - pad), hi_z + pad))
    def centre(s, h):
        t = (h - s.h0) / max(1e-6, s.h1 - s.h0); return s.O + s.ey * h + s.ez * s.bend * t * t
    def point(s, h, a, out=0.0):
        """a: degrees round the axis, 0 = front (+ez), 90 = +ex side. The normal includes the profile's slope (so tops and
        bottoms of round forms face up/down and a camera above or below sees them)"""
        rx, rz = s.radii(h); a2 = math.radians(a + s.twist * (h - s.h0) / max(1e-6, s.h1 - s.h0))
        sa, ca = math.sin(a2), math.cos(a2)
        dy = s.sag(a2) if s.sag else 0.0
        e = (s.h1 - s.h0) * .004; r1x, r1z = s.radii(h + e); r0x, r0z = s.radii(h - e)
        dr = ((r1x - r0x) * sa * sa + (r1z - r0z) * ca * ca) / (2 * e)
        rad = nrm(s.ex * sa / max(rx, 1e-3) + s.ez * ca / max(rz, 1e-3))
        n = nrm(rad - s.ey * dr)
        return s.centre(h) + s.ex * rx * sa + s.ez * rz * ca + s.ey * dy + n * out, n
    def ring(s, h, cam, n=None):
        n = n or s.na; return [s.point(h, 360.0 * i / n) for i in range(n)]
    def hs(s, k=26):
        return [s.h0 + (s.h1 - s.h0) * i / k for i in range(k + 1)]
    def silhouette(s, cam, k=26):
        out = None; rings = [[cam.pt(p) for p, _ in s.ring(h, cam, 48)] for h in s.hs(k)]
        for a, b in zip(rings, rings[1:]):
            hp = poly(hull(a + b)); out = hp if out is None else union(out, hp)
        return out
    def ring_arr(s, h, A):
        """vectorised point(): A = angles in degrees (array). Returns P (n,3), N (n,3)"""
        rx, rz = s.radii(h); a2 = np.radians(A + s.twist * (h - s.h0) / max(1e-6, s.h1 - s.h0)); sa, ca = np.sin(a2), np.cos(a2)
        e = (s.h1 - s.h0) * .004; r1x, r1z = s.radii(h + e); r0x, r0z = s.radii(h - e)
        dr = ((r1x - r0x) * sa * sa + (r1z - r0z) * ca * ca) / (2 * e)
        rad = np.outer(sa / max(rx, 1e-3), s.ex) + np.outer(ca / max(rz, 1e-3), s.ez)
        rad /= np.linalg.norm(rad, axis=1, keepdims=True)
        N = rad - np.outer(dr, s.ey); N /= np.linalg.norm(N, axis=1, keepdims=True)
        P = s.centre(h)[None, :] + np.outer(rx * sa, s.ex) + np.outer(rz * ca, s.ez)
        if s.sag: P = P + np.outer(np.array([s.sag(x) for x in a2]), s.ey)
        return P, N
    def _runs(s, h, cam, margin, n=180):
        """runs of ring angles where margin(P, N) > 0 (vectorised); run ends found by linear interpolation of the margin"""
        A = np.arange(n) * 360.0 / n; P, N = s.ring_arr(h, A); m = margin(P, N)
        inside = m > 0
        if inside.all(): return [list(A) + [360.0]]
        if not inside.any(): return []
        runs = []
        for i0 in [i for i in range(n) if inside[i] and not inside[i - 1]]:
            j = i0 - 1; t = m[j] / (m[j] - m[i0]); a_s = A[j] - (360.0 if j < 0 else 0) + (360.0 / n) * t
            run = [a_s]; i = i0
            while inside[i % n] and len(run) <= n: run.append(A[i % n] + 360.0 * (i // n)); i += 1
            jo = i % n; jp = (i - 1) % n; t = m[jp] / (m[jp] - m[jo]); run.append(A[jp] + 360.0 * ((i - 1) // n) + (360.0 / n) * t)
            runs.append(run)
        return runs
    def _interval(s, h, cam, margin, n=180):
        r = s._runs(h, cam, margin, n); return max(r, key=len) if r else []
    def vis_margin(s, cam):
        cp = cam.pos
        def f(P, N):
            d = cp[None, :] - P; return np.einsum("ij,ij->i", N, d) / np.linalg.norm(d, axis=1)
        return f
    def region(s, cam, h0, h1, margin=None, k=None):
        """the projected region of the surface between heights h0 and h1 that faces the camera (and where margin > 0)"""
        vm = s.vis_margin(cam)
        full = (lambda P, N: np.minimum(vm(P, N), margin(P, N))) if margin else vm
        k = k or max(3, int(abs(h1 - h0) / (s.h1 - s.h0) * 40) + 2)
        hs = [h0 + (h1 - h0) * i / k for i in range(k + 1)]
        runs = [s._runs(h, cam, full) for h in hs]
        # follow each run up the rings as a chain; one outline polygon per chain (no path ops on many strips: skia stalls)
        def mid(r): return math.atan2(sum(math.sin(math.radians(x)) for x in r[::max(1, len(r) // 12)]), sum(math.cos(math.radians(x)) for x in r[::max(1, len(r) // 12)]))
        chains, active = [], []
        for h, rr in zip(hs, runs):
            rr = [r for r in rr if len(r) >= 2]; used = set(); nxt = []
            for ch in active:
                m0 = ch["m"]; best = None
                for j, r in enumerate(rr):
                    if j in used: continue
                    d = abs(math.remainder(mid(r) - m0, 2 * math.pi))
                    if d < 1.2 and (best is None or d < best[0]): best = (d, j)
                if best is None: chains.append(ch); continue
                used.add(best[1]); r = rr[best[1]]; ch["rings"].append((h, r)); ch["m"] = mid(r); nxt.append(ch)
            for j, r in enumerate(rr):
                if j not in used: nxt.append(dict(m=mid(r), rings=[(h, r)]))
            active = nxt
        chains += active
        out = None
        for ch in chains:
            R = ch["rings"]
            if len(R) < 2: continue
            first = [cam.pt(p) for p in s.ring_arr(R[0][0], np.array(R[0][1]))[0]]
            last = [cam.pt(p) for p in s.ring_arr(R[-1][0], np.array(R[-1][1]))[0]]
            right = [cam.pt(s.ring_arr(h, np.array([r[-1]]))[0][0]) for h, r in R[1:-1]]
            left = [cam.pt(s.ring_arr(h, np.array([r[0]]))[0][0]) for h, r in R[1:-1]]
            q = poly(first + right + last[::-1] + left[::-1])
            out = q if out is None else union(out, q)
        return out
    def arc(s, cam, h, margin=None):
        vm = s.vis_margin(cam); full = (lambda P, N: np.minimum(vm(P, N), margin(P, N))) if margin else vm
        r = s._interval(h, cam, full)
        if not r: return []
        P, _ = s.ring_arr(h, np.array(r)); return [cam.pt(p) for p in P]
    def faces_cam_bottom(s, cam): return float((-s.ey) @ (cam.pos - s.centre(s.h0))) > 0
    def faces_cam_top(s, cam): return float(s.ey @ (cam.pos - s.centre(s.h1))) > 0


def draw_lathe(c, cam, L, lt, fill, bands=(), shade=None, lines=(), deco=None, cap_bottom=None, cap_top=None, lw_scale=1.0, rim=True, inner_w=.55, sil=None, term=0.0):
    """paint a lathe: silhouette fill, colour bands (visible arcs), the real form shadow (terminator), band edge lines, rim, outline"""
    sil = sil or L.silhouette(cam)
    mid = L.centre((L.h0 + L.h1) / 2); scl = cam.sc(mid); lw = lw_at(scl) * lw_scale
    k2 = cam.d2(lt.key)
    c.drawPath(sil, strokep(INK, lw))
    for k in (.5, 1.0): c.drawPath(D.moved(sil, -k2[0] * lw * .42 * k, -k2[1] * lw * .42 * k), strokep(INK, lw))
    c.drawPath(sil, fillp(colint(fill)))
    c.save(); c.clipPath(sil, doAntiAlias=True)
    for (h0, h1, col) in bands:
        r = L.region(cam, h0, h1)
        if r is not None: c.drawPath(r, fillp(colint(col)))
    if cap_bottom and L.faces_cam_bottom(cam):
        c.drawPath(poly([cam.pt(p) for p, _ in L.ring(L.h0, cam, 48)]), fillp(colint(cap_bottom)))
    # the real form shadow: the visible part of the surface turned away from the key light
    Lk = lt.key; shm = lambda P, N: term - N @ Lk
    shp = L.region(cam, L.h0, L.h1, margin=shm)
    if shp is not None:
        if isinstance(shade, dict):        # per band shadow colours: shade each band's own colour
            for (h0, h1, col) in [(L.h0, L.h1, fill)] + list(bands):
                r = L.region(cam, h0, h1, margin=shm)
                if r is not None: c.drawPath(r, fillp(shade.get(col, shade_of(col, .66))))
        else:
            c.drawPath(shp, fillp(shade if shade is not None else shade_of(fill, .66)))
    if deco: deco(c, lw)
    for (h, w_k) in lines:
        a = L.arc(cam, h)
        if len(a) > 1: c.drawPath(poly(a, False), strokep(INK, lw * inner_w * w_k))
    if rim and lt.rim is not None:
        r2 = cam.d2(lt.rim); rw = lw * 1.1
        c.drawPath(minus(sil, D.moved(sil, -r2[0] * rw, -r2[1] * rw)), fillp(C(lt.rim_col, lt.rim_a)))
    c.restore()
    return sil


# ============================================================ the sphere head
def sphere_pt(Ce, F, lon, lat, r=1.0):
    """F = (ex, ey, ez) head frame; lon 0 = face front (+ez), +lon toward +ex; lat + up"""
    ex, ey, ez = F; lo, la = math.radians(lon), math.radians(lat)
    n = ez * math.cos(la) * math.cos(lo) + ex * math.cos(la) * math.sin(lo) + ey * math.sin(la)
    return Ce + n * r, n

def sphere_region(cam, Ce, rad, F, curve):
    """the visible part of a spherical cap bounded by a closed (lon, lat) curve that encloses the cap's pole.
    Hidden points are pulled onto the head's outline circle (horizon clamp), so the shape is right from any camera."""
    cx, cy = cam.pt(Ce); rp = rad * cam.sc(Ce); pts = []
    for lon, lat in curve:
        p, n = sphere_pt(Ce, F, lon, lat, rad); x, y = cam.pt(p)
        if float(n @ (cam.pos - p)) < 0:
            a = math.atan2(y - cy, x - cx); x, y = cx + rp * 1.02 * math.cos(a), cy + rp * 1.02 * math.sin(a)
        pts.append((x, y))
    return pts

def ball(Ce, F, rad=1.0):
    prof = [(rad * math.sin(math.radians(la)), rad * math.cos(math.radians(la)) + 1e-3, rad * math.cos(math.radians(la)) + 1e-3) for la in range(-90, 91, 2)]
    return Lathe(Ce, F[0], F[1], F[2], prof, na=72)

def ball_region(cam, Ce, F, rad, margin_lonlat):
    """the visible part of the ball where margin_lonlat(lon, lat) > 0 (head-frame degrees, numpy arrays in, array out)"""
    ex, ey, ez = F; L = ball(Ce, F, rad)
    def mg(P, N):
        Q = (P - Ce[None, :]); Q = Q / np.linalg.norm(Q, axis=1, keepdims=True)        # the true direction on the ball (the lathe's normal is faceted)
        lat = np.degrees(np.arcsin(np.clip(Q @ ey, -1, 1))); lon = np.degrees(np.arctan2(Q @ ex, Q @ ez))
        return margin_lonlat(lon, lat)
    rp_ = rad * cam.sc(Ce); r = L.region(cam, -rad * .999, rad * .999, margin=mg, k=int(min(300, max(40, rp_ / 2.2))))
    if r is None: return None
    cx, cy = cam.pt(Ce)
    return inter(r, oval(cx, cy, rp_ * 1.02, rp_))

def cap_path(cam, Ce, rad, F, curve, inside=((0, 90),)):
    """the visible cap (as a path) bounded by `curve`, on the side that holds the `inside` (lon, lat) points"""
    cx, cy = cam.pt(Ce); rp = rad * cam.sc(Ce); disk = oval(cx, cy, rp * 1.02, rp)
    pts = sphere_region(cam, Ce, rad, F, curve)
    if len(pts) < 3: return None
    P = poly(pts)
    tests = list(inside) + [(lon, la) for lon in range(-180, 180, 30) for la in (89, 80, 70)]
    for lon, lat in tests:
        p, n = sphere_pt(Ce, F, lon, lat, rad)
        if float(n @ (cam.pos - p)) > .05 * rad:
            x, y = cam.pt(p)
            return inter(P, disk) if P.contains(x, y) else minus(disk, P)
    return None                        # the whole cap is out of sight

def tangent_ellipse(cam, Ce, F, lon, lat, w, h, rad=1.0, minw=.5, rot=0.0):
    """a small upright ellipse painted on the ball at (lon, lat), seen from the camera; the cartoon cheat keeps it at least minw wide"""
    ex, ey, ez = F; p, n = sphere_pt(Ce, F, lon, lat, rad)
    lo, la = math.radians(lon), math.radians(lat)
    e_lon = nrm(-ez * math.sin(lo) + ex * math.cos(lo)); e_lat = nrm(np.cross(n, e_lon))
    if rot: r = math.radians(rot); e_lon, e_lat = e_lon * math.cos(r) + e_lat * math.sin(r), -e_lon * math.sin(r) + e_lat * math.cos(r)
    P = np.array(cam.pt(p)); U = np.array(cam.pt(p + e_lon * w * rad)) - P; Vv = np.array(cam.pt(p + e_lat * h * rad)) - P
    sc = cam.sc(p); nu = math.hypot(*U)
    if nu < minw * w * rad * sc:
        d = U / nu if nu > 1e-6 else np.array([1.0, 0.0]); U = d * minw * w * rad * sc
    nv = math.hypot(*Vv)
    if nv < minw * h * rad * sc:
        d = Vv / nv if nv > 1e-6 else np.array([0.0, -1.0]); Vv = d * minw * h * rad * sc
    return [tuple(P + U * math.cos(t) + Vv * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)], float(n @ cam.tocam(p))

def surf_pts(cam, Ce, F, pts, rad=1.0):
    out = []
    for lon, lat in pts:
        p, n = sphere_pt(Ce, F, lon, lat, rad); out.append((cam.pt(p), float(n @ cam.tocam(p))))
    return out


class Head:
    """face: dict(eyes=("open"|"squint"|"shut"|"wide"|"up"|"aim_l"|"aim_r"), brows="angry"|"flat"|"up"|"sad", mouth="flat"|"grit"|"shout"|"frown")"""
    def __init__(s, Ce, F, eyes="open", brows="angry", mouth="flat", hair="#2a2327", gaze=(0, 0)):
        s.Ce, s.F = V(*Ce), F; s.eyes, s.brows, s.mouth, s.hair = eyes, brows, mouth, hair; s.gaze = gaze

    def disk(s, cam):
        x, y = cam.pt(s.Ce); return x, y, cam.sc(s.Ce)

    def shadow_path(s, cam, lt):
        """the sphere's real terminator: the dark side of the visible disk"""
        x, y, rp = s.disk(cam); Lc = cam.R @ lt.key; Lc = Lc / np.linalg.norm(Lc)
        # camera coords: x right, y up, z away. Visible hemisphere: normals with n_z < 0 (toward the camera)
        lxy = math.hypot(Lc[0], Lc[1])
        if lxy < 1e-4:
            return None if Lc[2] < 0 else oval(x, y, rp, rp)
        u = V(-Lc[1], Lc[0], 0) / lxy                               # on the terminator and on the outline
        w = np.cross(Lc, u); w = w / np.linalg.norm(w)
        sgn = -1.0 if w[2] > 0 else 1.0
        arc = []
        for t in np.linspace(0, math.pi, 40):
            p = u * math.cos(t) + w * sgn * math.sin(t); arc.append((x + rp * p[0], y - rp * p[1]))
        # boundary from -u back to +u through the dark side (direction -Lxy)
        a_u = math.atan2(-u[1], u[0]); a_mu = math.atan2(u[1], -u[0]); dark = math.atan2(Lc[1], -Lc[0])   # screen angles (y down)
        def between(a0, a1, am):
            d = (a1 - a0) % (2 * math.pi); return ((am - a0) % (2 * math.pi)) < d
        if between(a_mu, a_u, dark): a0, a1 = a_mu, a_u
        else: a0, a1 = a_u, a_mu
        d = (a1 - a0) % (2 * math.pi)
        bnd = [(x + rp * math.cos(a0 + d * i / 40), y + rp * math.sin(a0 + d * i / 40)) for i in range(41)]
        # arc runs from +u to -u; boundary must run from -u to +u
        if math.hypot(bnd[0][0] - arc[-1][0], bnd[0][1] - arc[-1][1]) > math.hypot(bnd[-1][0] - arc[-1][0], bnd[-1][1] - arc[-1][1]): bnd = bnd[::-1]
        return inter(poly(arc + bnd), oval(x, y, rp, rp))

    def draw(s, c, cam, lt, clip_out=None, hat_shadow=None, hair=True, rim=True):
        x, y, rp = s.disk(cam); lw = lw_at(rp); disk = oval(x, y, rp * 1.02, rp)
        vis = disk if clip_out is None else minus(disk, clip_out)
        k2 = cam.d2(lt.key)
        c.drawPath(vis, strokep(INK, lw))
        for k in (.5, 1.0): c.drawPath(D.moved(vis, -k2[0] * lw * .42 * k, -k2[1] * lw * .42 * k), strokep(INK, lw))
        if clip_out is not None:                                   # no outline along the hat edge: repaint the hat over it later
            pass
        c.drawPath(vis, fillp(C("#ffffff")))
        c.save(); c.clipPath(vis, doAntiAlias=True)
        sp = s.shadow_path(cam, lt)
        if sp is not None: c.drawPath(sp, fillp(C(SKIN_SH)))
        if hat_shadow is not None: c.drawPath(hat_shadow, fillp(C(SKIN_SH)))
        if hair and s.hair:                                        # short hair: from the temples it drops to the nape (the hat hides the top)
            def hairline(lon, lat):
                # front: hidden by the brim (lat 36); temples drop to 12; over the ear ~4; behind the ear the
                # hairline falls to the nape at lat -52, so a back view reads as a full head of hair, not a patch
                a = np.abs(lon); u = np.clip((a - 105) / 75, 0, 1)
                lim = np.where(a < 45, 36, np.where(a < 85, 36 - (a - 45) / 40 * 24, np.where(a < 105, 12 - (a - 85) / 20 * 8, 4 - 56 * np.sin(u * np.pi / 2) ** .8)))
                return lat - lim
            hpath = ball_region(cam, s.Ce, s.F, 1.0, hairline)
            if hpath is not None and not hpath.isEmpty():
                c.drawPath(hpath, fillp(colint(s.hair)))
                c.drawPath(minus(hpath, D.moved(hpath, k2[0] * rp * .25, k2[1] * rp * .25)), fillp(shade_of(s.hair, .6)))
                c.drawPath(hpath, strokep(INK, lw * .45))
        s.face(c, cam, lw, rp)
        if rim and lt.rim is not None:
            r2 = cam.d2(lt.rim); rw = lw * 1.1
            c.drawPath(minus(disk, D.moved(disk, -r2[0] * rw, -r2[1] * rw)), fillp(C(lt.rim_col, lt.rim_a)))
        c.restore()
        return vis

    def detailed_eye(s, c, cam, lon, lat, fw, iris, big=False, lid=(0, .1)):
        """close-up and medium-shot eye (user correction 2026-12-07): coloured iris, a darker ring, a pupil, a highlight and an
        upper lid line, all painted on the ball so they turn with the head"""
        k = 1.15 if big else 1.0
        pts, fac = tangent_ellipse(cam, s.Ce, s.F, lon, lat, .118 * k, .168 * k)
        q = poly(pts)
        tilt, drop = lid
        # the upper lid: a straight edge across the top of the eye, tilted by the mood (angry = inner end down); it hides the top
        a_, _ = surf_pts(cam, s.Ce, s.F, [(lon - 14, lat + 9.5 * k * (1 - 2 * drop) - tilt * .35)])[0]
        b_, _ = surf_pts(cam, s.Ce, s.F, [(lon + 14, lat + 9.5 * k * (1 - 2 * drop) + tilt * .35)])[0]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]; L_ = math.hypot(dx, dy) or 1; ux, uy = dx / L_, dy / L_
        nx, ny = uy, -ux                                                    # normal pointing up the face (screen)
        up_pt = surf_pts(cam, s.Ce, s.F, [(lon, lat + 20)])[0][0]
        if (up_pt[0] - a_[0]) * nx + (up_pt[1] - a_[1]) * ny < 0: nx, ny = -nx, -ny
        R_ = L_ * 4; A0 = (a_[0] - ux * R_, a_[1] - uy * R_); B0 = (b_[0] + ux * R_, b_[1] + uy * R_)
        below = poly([A0, B0, (B0[0] - nx * R_, B0[1] - ny * R_), (A0[0] - nx * R_, A0[1] - ny * R_)])
        if drop > 0.03: q = inter(q, below)
        c.drawPath(q, fillp(colint(iris)))
        c.save(); c.clipPath(q, doAntiAlias=True)
        c.drawPath(q, strokep(shade_of(iris, .55), fw * 2.2))                                   # the darker ring round the iris
        pp, _ = tangent_ellipse(cam, s.Ce, s.F, lon, lat - 1, .06 * k, .088 * k); c.drawPath(poly(pp), fillp(INK))   # pupil
        lo_, _ = tangent_ellipse(cam, s.Ce, s.F, lon, lat - 9, .08 * k, .05 * k)                  # lower iris glow
        c.drawPath(poly(lo_), fillp(C("#ffffff", 60)))
        c.restore()
        c.drawPath(q, strokep(INK, fw * .8))
        hp_, _ = tangent_ellipse(cam, s.Ce, s.F, lon - 4, lat + 6, .045 * k, .055 * k); c.drawPath(poly(hp_), fillp(C("#ffffff")))
        h2, _ = tangent_ellipse(cam, s.Ce, s.F, lon + 4, lat - 6, .015 * k, .018 * k); c.drawPath(poly(h2), fillp(C("#ffffff", 220)))
        if drop > 0.03:
            full = poly(pts); cut = inter(full, below); bb = cut.getBounds()
            ca = (a_[0] - ux * L_ * .15, a_[1] - uy * L_ * .15); cb = (b_[0] + ux * L_ * .15, b_[1] + uy * L_ * .15)
            ink_line(c, [ca, cb], fw * 2.0)
        else:
            lidp, _ = tangent_ellipse(cam, s.Ce, s.F, lon, lat + 1, .14 * k, .19 * k)
            n_ = len(lidp); top = [lidp[i] for i in range(int(n_ * .06), int(n_ * .47))]
            if len(top) >= 2: ink_line(c, top, fw * 1.7)

    def face(s, c, cam, lw, rp):
        fw = max(2.5, lw * .42)                                     # face lines: about a third of the outline (70)
        gx, gy = s.gaze
        for side in (-1, 1):
            lon, lat = side * 30, -6
            e = s.eyes[0 if side < 0 else 1] if isinstance(s.eyes, (tuple, list)) else s.eyes
            pts, fac = tangent_ellipse(cam, s.Ce, s.F, lon + gx, lat + gy, .105, .16)
            if fac < .06: continue
            iris = getattr(s, "iris", None)
            if e in ("open", "up", "wide") and iris and rp >= getattr(s, "iris_min", 70):
                mood = {"angry": (side * 20, .18), "sad": (-side * 14, .18), "flat": (0, .0), "up": (0, .0)}.get(s.brows or "", (0, .1))
                if e == "wide": mood = (0, 0.0)
                s.detailed_eye(c, cam, lon + gx, lat + gy + (2 if e == "wide" else 0), fw, iris, big=(e == "wide"), lid=mood)
            elif e in ("open", "up", "wide"):
                if e == "wide": pts, _ = tangent_ellipse(cam, s.Ce, s.F, lon + gx, lat + gy + 2, .12, .2)
                c.drawPath(poly(pts), fillp(INK))
                if e == "wide":
                    gp, _ = tangent_ellipse(cam, s.Ce, s.F, lon + gx - 3, lat + gy + 8, .03, .035); c.drawPath(poly(gp), fillp(C("#ffffff")))
            elif e == "squint":                                     # narrowed: the oval cut by a straight lid
                q = poly(pts); top = surf_pts(cam, s.Ce, s.F, [(lon - 12, lat + 1), (lon + 12, lat + 3 * -side)])
                c.save(); (x0, y0), _ = top[0]; (x1, y1), _ = top[1]
                c.clipPath(poly([(x0 - 2 * rp, y0), (x1 + 2 * rp, y1), (x1 + 2 * rp, y1 + 3 * rp), (x0 - 2 * rp, y0 + 3 * rp)]), doAntiAlias=True)
                c.drawPath(q, fillp(INK)); c.restore()
                c.drawLine(x0, y0, x1, y1, strokep(INK, fw * 1.1))
            elif e == "half":                                       # half shut (wounded): the lid comes down to the middle
                q = poly(pts); (x0, y0), _ = surf_pts(cam, s.Ce, s.F, [(lon - 14, lat)])[0]; (x1, y1), _ = surf_pts(cam, s.Ce, s.F, [(lon + 14, lat)])[0]
                c.save(); c.clipPath(poly([(x0 - 2 * rp, y0), (x1 + 2 * rp, y1), (x1 + 2 * rp, y1 + 3 * rp), (x0 - 2 * rp, y0 + 3 * rp)]), doAntiAlias=True)
                c.drawPath(q, fillp(INK)); c.restore(); c.drawLine(x0, y0, x1, y1, strokep(INK, fw * 1.3))
            elif e in ("shut", "aim"):                              # an aiming eye shut tight: a tapered stroke with a crease
                pp = [p for p, f in surf_pts(cam, s.Ce, s.F, [(lon - 11, lat + 2), (lon, lat - 3), (lon + 11, lat + 2)])]
                ink_line(c, pp, fw * 1.9)
            # brows (inner end low = angry)
            if s.brows:
                inner = side * 14; outer = side * 46
                b = s.brows
                la_i, la_o = {"angry": (6, 18), "flat": (15, 16), "up": (22, 24), "sad": (22, 12)}[b]
                pp = [p for p, f in surf_pts(cam, s.Ce, s.F, [(inner + gx * .3, la_i), ((inner + outer) / 2 + gx * .3, (la_i + la_o) / 2 + 2), (outer + gx * .3, la_o)]) if f > -.05]
                if len(pp) >= 2: ink_line(c, pp, fw * 2.1)
        # marks that give the face a history, still flat: stubble dots on the jaw, a scar through the left brow onto the cheek
        marks = getattr(s, "marks", ())
        if "stubble" in marks:
            rnd = random.Random(3)
            for i in range(46):
                lo = rnd.uniform(-44, 44); la = rnd.uniform(-58, -26) + abs(lo) * .12
                if abs(lo) < 12 and la > -44: continue                    # leave the lip clear
                (px, py), f = surf_pts(cam, s.Ce, s.F, [(lo, la)])[0]
                if f > .12: c.drawCircle(px, py, max(1.2, fw * .32), fillp(C("#8e8698")))
        if "moustache" in marks:
            for sd in (-1, 1):
                pp = surf_pts(cam, s.Ce, s.F, [(sd * 2, -26), (sd * 14, -27), (sd * 26, -33), (sd * 30, -40)])
                if all(f > .05 for _, f in pp): ink_line(c, [q for q, _ in pp], fw * 3.2)
        if "beard" in marks:
            bp = ball_region(cam, s.Ce, s.F, 1.0, lambda lon, lat: (-24 - np.abs(lon) * .35) - lat - (np.abs(lon) > 95) * 400)
            if bp is not None and not bp.isEmpty():
                c.drawPath(bp, fillp(C(getattr(s, "beard_col", "#3a2a24")))); c.drawPath(bp, strokep(INK, fw))
        if "cuts" in marks:
            for (lo, la, L_) in ((-30, 14, 10), (22, -22, 8), (40, 4, 7)):
                pp = surf_pts(cam, s.Ce, s.F, [(lo - L_ / 2, la + 2), (lo + L_ / 2, la - 2)])
                if all(f > .1 for _, f in pp):
                    ink_line(c, [q for q, _ in pp], fw * 1.5); (qx, qy), _ = pp[1]
                    c.drawPath(smooth([(qx - fw, qy), (qx, qy + fw * 7), (qx + fw, qy)]), fillp(C("#b3182a")))
                    c.drawLine(*pp[0][0], *pp[1][0], strokep(C("#c8202f"), fw * 1.1))
        if "scar" in marks:
            pp = surf_pts(cam, s.Ce, s.F, [(-40, 22), (-37, 4), (-33, -16)])
            if all(f > .1 for _, f in pp):
                ink_line(c, [p for p, _ in pp], fw * .9)
                for (lo, la) in ((-41, 12), (-37, -2), (-34, -12)):
                    a_, _ = surf_pts(cam, s.Ce, s.F, [(lo - 4, la)])[0]; b_, _ = surf_pts(cam, s.Ce, s.F, [(lo + 4, la + 1)])[0]
                    c.drawLine(*a_, *b_, strokep(INK, fw * .5))
        # mouth
        m = s.mouth
        mp = surf_pts(cam, s.Ce, s.F, [(-14, -36), (0, -38 if m == "frown" else -34), (14, -36)])
        if all(f > .02 for _, f in mp) or m in ("shout",):
            if m in ("flat", "frown", "set"):
                ink_line(c, [p for p, f in mp if f > 0.0] or [p for p, f in mp], fw * 1.5)
            elif m == "grit":
                pts = [p for p, f in surf_pts(cam, s.Ce, s.F, [(-18, -30), (0, -29), (18, -30), (16, -42), (0, -43), (-16, -42)])]
                q = smooth(pts); c.drawPath(q, fillp(C("#ffffff"))); c.drawPath(q, strokep(INK, fw))
                a, _ = surf_pts(cam, s.Ce, s.F, [(-17, -36)])[0]; b, _ = surf_pts(cam, s.Ce, s.F, [(17, -36)])[0]
                c.drawLine(*a, *b, strokep(INK, fw * .8))
                for lo in (-8, 0, 8):
                    a, _ = surf_pts(cam, s.Ce, s.F, [(lo, -30)])[0]; b, _ = surf_pts(cam, s.Ce, s.F, [(lo, -42)])[0]; c.drawLine(*a, *b, strokep(INK, fw * .7))
            elif m == "shout":
                pv = surf_pts(cam, s.Ce, s.F, [(-20, -27), (0, -26), (20, -27), (14, -48), (0, -52), (-14, -48)])
                pts = [p for p, f in pv]
                q = smooth(pts); c.drawPath(q, fillp(C("#6e2f3a")))
                c.save(); c.clipPath(q, doAntiAlias=True); tp, _ = tangent_ellipse(cam, s.Ce, s.F, 0, -50, .16, .08); c.drawPath(poly(tp), fillp(C("#e3878f"))); c.restore()
                c.drawPath(q, strokep(INK, fw))


# ============================================================ limbs, IK
def ik(S, T, a, b, pole):
    """2-bone IK: shoulder S, target T, bone lengths a, b, pole = direction the elbow should bend toward"""
    d = T - S; L = float(np.linalg.norm(d))
    if L < 1e-6: return S + nrm(pole) * a, T
    L2 = min(L, a + b - 1e-3); dn = d / L; T2 = S + dn * L2
    x = (a * a - b * b + L2 * L2) / (2 * L2); hgt = math.sqrt(max(0.0, a * a - x * x))
    pv = nrm(pole - dn * float(pole @ dn)); return S + dn * x + pv * hgt, T2


# ============================================================ costume / figure
GURKHA = dict(shirt="#5f6845", trousers="#555c3e", web="#b3a479", web_dk="#857552", hat="#6f6446", hat_band="#8f8462", hat_under="#4a412f",
              boot="#3a2c27", puttee="#6c6849", hair="#231d21", wood="#8a5836", metal="#4a4a53", kukri="#2c2426", kukri_hilt="#6a4530",
              grenade="#566040", marks=("stubble", "scar"))
ENEMY = dict(shirt="#8b7b55", trousers="#7f714e", web="#6a5a3e", web_dk="#4f4330", hat="#7d7350", hat_band="#5c5338", hat_under="#4a432e",
             boot="#3a2f27", puttee="#8a7d5a", hair="#2a2224", wood="#7a4f30", metal="#45454c", kukri=None, kukri_hilt=None, grenade="#566040")

BODY_PROF = [(-.30, .62, .55), (-.12, 1.02, .92), (0.0, 1.14, 1.00), (.55, 1.24, 1.08), (1.15, 1.22, 1.06), (1.75, 1.10, .98),
             (2.35, .92, .82), (2.85, .70, .64), (3.15, .50, .48), (3.30, .30, .30)]
HT = 3.3            # hips (h = 0) to the top of the body under the head
BELT = (.70, 1.00)  # the webbing belt (heights on the body axis)


class Figure:
    """A pose is a dict:
      hip      world point of the hip centre (h = 0 on the body axis)
      yaw      body facing, degrees about world up (0 = facing +z, 90 = facing +x)
      lean     forward lean of the body (deg), roll = sideways tilt, twist = chest turn relative to hips (deg), bend = forward bow (units)
      head     dict(yaw, pitch(+ = look down), roll, eyes, brows, mouth, gaze=(dlon, dlat))
      arms     {"L"/"R": dict(T=world wrist target | t=chest-local wrist offset from the shoulder, pole=chest-local elbow direction, hand="ball", hr=.36)}
      legs     {"L"/"R": dict(T=world ankle | t=hip-local ankle, pole=hip-local knee direction, toe=hip-local foot direction)}
      hat      "slouch" | "helmet" | None ; hat_tilt (deg, + = brim down at the front)
      rifle    dict(butt=world, dir=world unit, up=world unit, bayonet=bool) or None
      kukri    True ; grenade = world point (in a hand) ; over = names drawn after the head ; under = names before the torso
    """
    def __init__(s, pose, kit=GURKHA, scale=1.0):
        s.p = pose; s.k = kit; s.s = scale
        p = pose; sc = scale
        s.B = Ry(p.get("yaw", 0)) @ Rx(p.get("lean", 0)) @ Rz(p.get("roll", 0))
        s.ex, s.ey, s.ez = s.B[:, 0], s.B[:, 1], s.B[:, 2]
        s.hip = V(*p["hip"])
        tw = p.get("twist", 0); s.Bc = s.B @ Ry(tw); s.cx_, s.cy_, s.cz_ = s.Bc[:, 0], s.Bc[:, 1], s.Bc[:, 2]
        prof = [(h * sc, a * sc, b * sc) for h, a, b in BODY_PROF]
        s.body = Lathe(s.hip, s.ex, s.ey, s.ez, prof, twist=tw, bend=p.get("bend", 0) * sc)
        hp = p.get("head", {})
        top = s.body.centre(HT * sc)
        s.head_c = top + s.cy_ * (.62 * sc) + s.cz_ * (.10 * sc) + s.cx_ * (hp.get("dx", 0) * sc)
        Fh = s.Bc @ Ry(hp.get("yaw", 0)) @ Rx(hp.get("pitch", 0)) @ Rz(hp.get("roll", 0))
        s.F = (Fh[:, 0], Fh[:, 1], Fh[:, 2])
        s.head = Head(s.head_c, s.F, hp.get("eyes", "open"), hp.get("brows", "angry"), hp.get("mouth", "flat"), kit["hair"], hp.get("gaze", (0, 0)))
        s.head.marks = hp.get("marks", kit.get("marks", ()))
        s.head.iris = hp.get("iris", kit.get("iris", "#6a4630"))          # detailed eyes in close and medium shots (2026-12-07)
        # shoulders sit inside the top of the body, at the sides of the chest
        s.sh = {}
        for side, sg in (("L", -1), ("R", 1)):
            hgt = 2.62 * sc; rx, rz = s.body.radii(hgt)
            s.sh[side] = s.body.centre(hgt) + s.cx_ * (sg * rx * .78)
        s.arms = {}
        for side, sg in (("L", -1), ("R", 1)):
            a = p.get("arms", {}).get(side, {})
            S = s.sh[side]
            T = V(*a["T"]) if "T" in a else S + s.Bc @ (V(*a.get("t", (sg * .25, -1.85, .25))) * sc)
            pole = s.Bc @ V(*a.get("pole", (sg * .6, -.2, -1.0)))
            E, T2 = ik(S, T, 1.08 * sc, 1.0 * sc, pole)
            hd = nrm(T2 - E); Hc = T2 + hd * (a.get("hr", .36) * .55 * sc)
            s.arms[side] = dict(S=S, E=E, Wr=T2, Hc=Hc, hr=a.get("hr", .32) * sc, show=a.get("show", True), hurt=a.get("hurt", False))
        s.legs = {}
        for side, sg in (("L", -1), ("R", 1)):
            l = p.get("legs", {}).get(side, {})
            Hj = s.hip + s.ex * (sg * .48 * sc) + s.ey * (.05 * sc)
            T = V(*l["T"]) if "T" in l else Hj + s.B @ (V(*l.get("t", (sg * .08, -1.32, .0))) * sc)
            pole = s.B @ V(*l.get("pole", (0, 0, 1)))
            K, A = ik(Hj, T, .76 * sc, .74 * sc, pole)
            toe = nrm(s.B @ V(*l.get("toe", (sg * .15, 0, 1))))
            s.legs[side] = dict(Hj=Hj, K=K, A=A, toe=toe, show=l.get("show", True))

    # ---------------------------------------------------------------- parts
    def _tube(s, cam, pts, ws):
        return taper([cam.pt(q) for q in pts], [w * cam.sc(q) for q, w in zip(pts, ws)])

    def draw_arm(s, c, cam, lt, side, sil_body):
        a = s.arms[side]; k = s.k; sc = s.s
        Rl = s.skin_from(side)                                   # where the sleeve ends: rolled (mid-forearm), long (wrist), short (upper arm)
        sl = k.get("sleeve", "rolled")
        pts, ws = ([a["S"], Rl], [.50 * sc, .47 * sc]) if sl == "short" else ([a["S"], a["E"], Rl], [.50 * sc, .46 * sc, .44 * sc])
        path = s._tube(cam, pts, ws); lw = lw_at(cam.sc(a["E"])); k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        # no line where the sleeve leaves the body (house rule): outline clipped away inside the body near the shoulder
        c.save()
        if sil_body is not None:
            sx, sy = cam.pt(a["S"]); rr = .62 * sc * cam.sc(a["S"]); c.clipPath(inter(sil_body, oval(sx, sy, rr, rr)), skia.ClipOp.kDifference, True)
        c.drawPath(path, strokep(INK, lw))
        for kk in (.5, 1.0): c.drawPath(D.moved(path, -k2[0] * lw * .42 * kk, -k2[1] * lw * .42 * kk), strokep(INK, lw))
        c.restore()
        slc = k.get("sleeve_col", k["shirt"])
        c.drawPath(path, fillp(colint(slc)))
        c.save(); c.clipPath(path, doAntiAlias=True)
        size = .5 * sc * cam.sc(a["E"])
        c.drawPath(minus(path, D.moved(path, k2[0] * size * .5, k2[1] * size * .5)), fillp(shade_of(slc, .66)))
        if r2: c.drawPath(minus(path, D.moved(path, -r2[0] * lw * 1.1, -r2[1] * lw * 1.1)), fillp(C(lt.rim_col, lt.rim_a)))
        c.restore()
        # a crease in the elbow bend
        ex, ey = cam.pt(a["E"]); sx, sy = cam.pt(a["S"]); wx, wy = cam.pt(a["Wr"])
        v1 = (sx - ex, sy - ey); v2 = (wx - ex, wy - ey); n1 = math.hypot(*v1) or 1; n2 = math.hypot(*v2) or 1
        cosang = (v1[0] * v2[0] + v1[1] * v2[1]) / n1 / n2
        if cosang > -.75:
            bx, by = (v1[0] / n1 + v2[0] / n2), (v1[1] / n1 + v2[1] / n2); bn = math.hypot(bx, by) or 1
            r = .2 * sc * cam.sc(a["E"]); ink_line(c, [(ex + bx / bn * r * .3, ey + by / bn * r * .3), (ex + bx / bn * r * 1.2, ey + by / bn * r * 1.2)], lw * .5)

    def skin_from(s, side):
        a = s.arms[side]; sl = s.k.get("sleeve", "rolled")
        if sl == "long": return a["Wr"] + (a["E"] - a["Wr"]) * .12
        if sl == "short": return a["S"] + (a["E"] - a["S"]) * .5
        return a["E"] + (a["Wr"] - a["E"]) * .38

    def draw_hand(s, c, cam, lt, side):
        """bare forearm from the sleeve roll, the roll itself, then the ball hand. A hand that holds something (pose arms[side]
        grip=True, or any hand on a rifle) gets a thumb ball wrapped over the object and a crease, so it grips instead of floating."""
        a = s.arms[side]; sc = s.s; k = s.k; Hc = a["Hc"]; k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        Rl = s.skin_from(side); sl = k.get("sleeve", "rolled")
        skin = k.get("skin", "#ffffff")
        fa = s._tube(cam, [Rl, a["E"], a["Wr"]] if sl == "short" else [Rl, a["Wr"]], [.34 * sc, .32 * sc, .25 * sc] if sl == "short" else [.30 * sc, .25 * sc])
        lwf = lw_at(cam.sc(a["Wr"]))
        gl = k.get("glove")                                       # mittens (Simo) cover the hand and wrist
        if not gl: paint(c, fa, skin, lwf, k2, SKIN_SH, .16 * sc * cam.sc(a["Wr"]), r2, lwf, lt.rim_col, lt.rim_a)
        ax = nrm(a["Wr"] - a["E"])
        if sl == "rolled":
            roll = s._tube(cam, [Rl - ax * .1 * sc, Rl + ax * .1 * sc], [.54 * sc, .52 * sc])      # the rolled cuff: a fat ring of cloth
            paint(c, roll, hexmix(k["shirt"], "#d8cfa8", .25), lw_at(cam.sc(Rl)) * .8, k2, shade_of(k["shirt"], .7), .14 * sc * cam.sc(Rl))
        # size: a hand is ~0.4 of the head's width; near the lens perspective may push it, but never past ~0.45 of the head radius (else it reads as a head)
        _, _, rph = s.head.disk(cam); r = min(a["hr"] * cam.sc(Hc), .44 * rph)
        wx_, wy_ = cam.pt(a["Wr"]); hx_, hy_ = cam.pt(Hc); dd = math.hypot(hx_ - wx_, hy_ - wy_) or 1
        x, y = wx_ + (hx_ - wx_) / dd * r * .55, wy_ + (hy_ - wy_) / dd * r * .55     # the ball sits on the wrist, whatever its size
        lw = lw_at(cam.sc(Hc)) * .9
        p = oval(x, y, r, r * .96)
        if a.get("hurt"): s.hurt_hand(c, cam, lt, x, y, r, lw); return
        paint(c, p, gl or skin, lw, k2, SKIN_SH if not gl else shade_of(gl, .72), r * .55, r2, lw * 1.0, lt.rim_col, lt.rim_a)
        pa = s.p.get("arms", {}).get(side, {})
        if pa.get("grip", bool(s.p.get("rifle"))):
            # fingerless grip (house rule: ball hands): the object goes INTO the ball, and two short knuckle creases on the side
            # away from the wrist say the hand is closed round it
            ang = math.degrees(math.atan2(*(lambda w: (y - w[1], x - w[0]))(cam.pt(a["Wr"]))))
            for k_, sp in ((.62, 34), (.42, 22)):
                c.drawArc(skia.Rect.MakeXYWH(x - r * k_, y - r * k_, r * 2 * k_, r * 2 * k_), ang - sp, 2 * sp, False, strokep(INK, lw * .4))

    def hurt_hand(s, c, cam, lt, x, y, r, lw):
        """a shattered hand (not a stump): a torn, misshapen ball, red and wet, bone-white chips, drops"""
        rnd = random.Random(11); pts = []
        for i in range(14):
            a_ = 2 * math.pi * i / 14; rr = r * (1.0 if i % 2 else rnd.uniform(.55, .8)) * 1.1
            pts.append((x + rr * math.cos(a_), y + rr * math.sin(a_)))
        q = poly(pts); c.drawPath(q, strokep(INK, lw)); c.drawPath(q, fillp(C("#b3182a", 255)))
        c.drawPath(oval(x - r * .15, y - r * .1, r * .55, r * .5), fillp(C("#7a0f1e")))
        for dx_, dy_ in ((-.4, -.5), (.35, -.3), (.1, .45)): c.drawPath(oval(x + dx_ * r, y + dy_ * r, r * .13, r * .09), fillp(C("#f4ead8")))
        blood_drops(c, x, y, r * 2.4, n=12, seed=4)

    def draw_leg(s, c, cam, lt, side):
        l = s.legs[side]; k = s.k; sc = s.s
        pts = [l["Hj"], l["K"], l["A"]]; ws = [.62 * sc, .54 * sc, .44 * sc]
        path = s._tube(cam, pts, ws); lw = lw_at(cam.sc(l["K"])); k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        def extra(c):
            if not k.get("puttee"): return
            pu = s._tube(cam, [l["K"] + (l["A"] - l["K"]) * .38, l["A"]], [.50 * sc, .46 * sc])  # puttees on the shin
            c.drawPath(pu, fillp(colint(k["puttee"])))
            sz = .45 * sc * cam.sc(l["K"])
            c.drawPath(minus(pu, D.moved(pu, k2[0] * sz * .5, k2[1] * sz * .5)), fillp(shade_of(k["puttee"], .66)))
            for i in (range(1, 4) if k.get("puttee_lines", True) else ()):   # the puttee's spiral wraps, as short diagonal lines across the tube
                t = .38 + .62 * i / 4.2; P = l["K"] + (l["A"] - l["K"]) * t; ax = nrm(l["A"] - l["K"])
                side_v = nrm(np.cross(ax, cam.tocam(P))) * (.26 * sc)
                a_ = cam.pt(P - side_v + ax * .06 * sc); b_ = cam.pt(P + side_v - ax * .06 * sc); c.drawLine(*a_, *b_, strokep(INK, lw * .4))
            c.drawPath(pu, strokep(INK, lw * .5))
        lc = k.get("legs", k["trousers"])
        paint(c, path, lc, lw, k2, SKIN_SH if lc == "#ffffff" else shade_of(lc, .66), .55 * sc * cam.sc(l["K"]) * .5, r2, lw * 1.1, lt.rim_col, lt.rim_a, extra=extra)

    def draw_boot(s, c, cam, lt, side):
        l = s.legs[side]; k = s.k; sc = s.s; A = l["A"]; toe = l["toe"]
        up = s.ey
        heel = A - toe * .18 * sc - up * .12 * sc; tip = A + toe * .62 * sc - up * .18 * sc
        path = s._tube(cam, [heel, A + toe * .2 * sc - up * .1 * sc, tip], [.42 * sc, .46 * sc, .40 * sc])
        lw = lw_at(cam.sc(A)); k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        def extra(c):
            sole = s._tube(cam, [heel - up * .17 * sc, tip - up * .16 * sc], [.14 * sc, .12 * sc]); c.drawPath(sole, fillp(C("#22191a")))
        paint(c, path, k["boot"], lw, k2, shade_of(k["boot"], .6), .3 * sc * cam.sc(A), r2, lw * .9, lt.rim_col, lt.rim_a, extra=extra, hi=("#8a7064", .12 * sc * cam.sc(A)))

    def draw_body(s, c, cam, lt):
        k = s.k; L = s.body; sc = s.s; s._lt = lt
        bands = [(L.h0, BELT[0] * sc, k["trousers"]), (BELT[0] * sc, BELT[1] * sc, k["web"])]
        shade = {k["shirt"]: shade_of(k["shirt"], .66), k["trousers"]: shade_of(k["trousers"], .66), k["web"]: shade_of(k["web"], .7)}
        def deco(c, lw):
            for a0, h0, a1, h1 in ((-62, 1.08, -44, 1.42), (58, 1.06, 40, 1.36), (-8, 1.06, -2, 1.30), (150, 1.1, 165, 1.5)):
                P0, n0 = L.point(h0 * sc, a0, .02); P1, n1 = L.point(h1 * sc, a1, .02)
                if float(n0 @ (cam.pos - P0)) > 0 and float(n1 @ (cam.pos - P1)) > 0:
                    ink_line(c, [cam.pt(P0), cam.pt((P0 + P1) / 2 + n0 * .03), cam.pt(P1)], lw * .4)
            if k.get("webbing", True): s._webbing(c, cam, lt, lw)
        sil = draw_lathe(c, cam, L, lt, k["shirt"], bands=bands, shade=shade, lines=[(BELT[0] * sc, 1.0), (BELT[1] * sc, 1.0)],
                         deco=deco, cap_bottom=shade_of(k["trousers"], .8), inner_w=.55)
        if k.get("pouches", True): s._pockets(c, cam, lt)
        return sil

    def _strip(s, c, cam, pts3, w, col, lw, vis_n=None):
        """a strap lying on the body: drawn piece by piece where it faces the camera"""
        L = s.body
        for (h0, a0), (h1, a1) in zip(pts3, pts3[1:]):
            m = L.point((h0 + h1) / 2, (a0 + a1) / 2, .03)
            if float(m[1] @ (cam.pos - m[0])) <= 0: continue
            P0, n0 = L.point(h0, a0, .03); P1, n1 = L.point(h1, a1, .03)
            d = nrm(P1 - P0); sv0 = nrm(np.cross(n0, d)) * w / 2; sv1 = nrm(np.cross(n1, d)) * w / 2
            q = poly([cam.pt(P0 - sv0), cam.pt(P1 - sv1), cam.pt(P1 + sv1), cam.pt(P0 + sv0)])
            cc = colint(col) if float(m[1] @ s._lt.key) >= 0 else shade_of(col, .68)
            c.drawPath(q, fillp(cc)); c.drawPath(q, strokep(cc, 1.2))

    def _webbing(s, c, cam, lt, lw):
        """'37 pattern braces: from the front pouches over the shoulders, crossing on the back"""
        k = s.k; sc = s.s
        for sg in (-1, 1):
            front = [(BELT[1] * sc + i * .2 * sc, sg * (34 - i * 0.0)) for i in range(0, 10)]
            front = [(h, sg * (34 + (h / sc - 1.0) * 2)) for h, _ in front if h < 3.05 * sc]
            over = [(3.05 * sc, sg * 50), (3.15 * sc, sg * 90), (3.05 * sc, sg * 130)]
            back = [(3.0 * sc - i * .22 * sc, sg * (140 + i * 4.5)) for i in range(0, 10)]
            pts = front + over + back
            s._strip(c, cam, pts, .26 * sc, k["web"], lw)
        # the brace shadow and edges are left to the body's terminator pass (drawn after this)

    def _pockets(s, c, cam, lt):
        """two basic pouches on the chest and the kukri on the right hip at the back: small solids on the body surface"""
        k = s.k; sc = s.s; L = s.body; k2 = cam.d2(lt.key)
        for sg in (-1, 1):
            h0, h1 = 1.05 * sc, 1.75 * sc; a0, a1 = sg * 18, sg * 52
            P, n = L.point((h0 + h1) / 2, (a0 + a1) / 2, .12 * sc)
            if float(n @ (cam.pos - P)) <= 0: continue
            pts = [L.point(h0, a0, .14 * sc)[0], L.point(h0, a1, .14 * sc)[0], L.point(h1, a1, .14 * sc)[0], L.point(h1, a0, .14 * sc)[0]]
            q = smooth([cam.pt(x) for x in pts], k=.08)
            lw = lw_at(cam.sc(P)) * .7
            def flap(c, pts=pts):
                f = [L.point(1.75 * sc, pts and a0, .16 * sc)[0]]
            paint(c, q, k["web"], lw, k2, shade_of(k["web"], .68), .18 * sc * cam.sc(P))
            fl = [L.point(h1 - .22 * sc, a0, .16 * sc)[0], L.point(h1 - .22 * sc, a1, .16 * sc)[0]]
            c.drawLine(*cam.pt(fl[0]), *cam.pt(fl[1]), strokep(INK, lw * .6))
            bt = L.point(h1 - .32 * sc, (a0 + a1) / 2, .17 * sc)[0]; bx, by = cam.pt(bt); c.drawCircle(bx, by, .04 * sc * cam.sc(bt), fillp(C("#c9b98a")))

    def draw_kukri(s, c, cam, lt):
        k = s.k
        if not k.get("kukri"): return
        sc = s.s; L = s.body
        base, n = L.point(BELT[1] * sc - .05 * sc, 128, .12 * sc)
        down = -s.ey; back = nrm(n - s.ey * float(n @ s.ey))
        sv = nrm(np.cross(s.ey, back))
        pts = [base + s.ey * .55 * sc, base, base + down * .7 * sc + back * .25 * sc - sv * .05 * sc, base + down * 1.35 * sc + back * .55 * sc + sv * .15 * sc]
        ws = [.16 * sc, .24 * sc, .28 * sc, .1 * sc]
        hilt = s._tube(cam, pts[:2], ws[:2]); sca = s._tube(cam, pts[1:], ws[1:])
        lw = lw_at(cam.sc(base)) * .75; k2 = cam.d2(lt.key)
        paint(c, sca, k["kukri"], lw, k2, "#1a1416", .1 * sc * cam.sc(base), hi=("#7a6a70", .05 * sc * cam.sc(base)))
        paint(c, hilt, k["kukri_hilt"], lw, k2, shade_of(k["kukri_hilt"], .6), .06 * sc * cam.sc(base))
        tip = s._tube(cam, [pts[3] - (pts[3] - pts[2]) * .18, pts[3]], [.14 * sc, .09 * sc]); paint(c, tip, "#b9a36a", lw * .8, k2)

    # ---------------------------------------------------------------- hat
    def hat_parts(s):
        sc = s.s; ex, ey, ez = s.F; t = math.radians(s.p.get("hat_tilt", 6))
        ey2 = nrm(ey * math.cos(t) - ez * math.sin(t)); ez2 = nrm(np.cross(ex, ey2))
        if s.p.get("hat") == "helmet":
            O = s.head_c + ey2 * .18 * sc
            crown = Lathe(O, ex, ey2, ez2, [(0, 1.18 * sc, 1.22 * sc), (.35 * sc, 1.12 * sc, 1.14 * sc), (.7 * sc, .9 * sc, .92 * sc), (.95 * sc, .5 * sc, .52 * sc), (1.04 * sc, .05 * sc, .05 * sc)], na=60)
            brim = None
        else:   # the slouch hat (Gurkha hat terai): a dented crown and a wide brim that droops at front and back
            O = s.head_c + ey2 * .34 * sc
            # felt crown: near-straight sides, flat shoulders, a pinched crease down the middle of the top (not a dome = not a pith helmet)
            crown = Lathe(O, ex, ey2, ez2, [(0, 1.04 * sc, 1.12 * sc), (.40 * sc, .98 * sc, 1.06 * sc), (.78 * sc, .86 * sc, .96 * sc),
                                            (1.0 * sc, .66 * sc, .78 * sc), (1.10 * sc, .36 * sc, .46 * sc), (1.04 * sc, .05 * sc, .05 * sc)], na=60)
            brim = (O, ex, ey2, ez2, 1.06 * sc, 1.72 * sc)
        return crown, brim

    def brim_ring(s, r, n=72):
        O, ex, ey2, ez2, r0, r1 = s.hat_parts()[1]; out = []
        for i in range(n):
            a = 2 * math.pi * i / n; ca, sa = math.cos(a), math.sin(a)
            u = (r - r0) / (r1 - r0)
            dro = -.10 * s.s * u * (ca * ca * .8 + .2)                         # felt brim: nearly flat, a little soft at the front
            pin = max(0.0, -sa) ** 3 if s.p.get("hat_pin", True) else 0.0     # the LEFT side of the brim is pinned up against the crown
            rr = r0 + (r - r0) * (1 - pin * .82)
            out.append(O + ez2 * ca * rr + ex * sa * rr + ey2 * (dro * (1 - pin) + (r - r0) * pin * 1.05))
        return out

    def draw_hat(s, c, cam, lt, stage):
        """stage: 'back' (before the head) or 'front' (after it). Returns the region the hat covers on the head (to clip the face)."""
        crown, brim = s.hat_parts(); k = s.k; sc = s.s
        k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        if brim is None:     # helmet: one dome, drawn after the head
            if stage == "front":
                draw_lathe(c, cam, crown, lt, k["hat"], bands=[(0, .16 * sc, k["hat_band"])], lines=[(.16 * sc, 1)], cap_bottom=k["hat_under"])
            return crown.silhouette(cam)
        O, ex, ey2, ez2, r0, r1 = brim
        above = float(ey2 @ (cam.pos - O)) > 0
        outer = s.brim_ring(r1); inner = s.brim_ring(r0)
        dO = cam.depth(O)
        def half(front):
            idx = [i for i in range(len(outer)) if (cam.depth(outer[i]) < dO) == front]
            if not idx: return None
            # contiguous run (wrap)
            n = len(outer); st = next((i for i in idx if ((i - 1) % n) not in idx), idx[0]); run = []; i = st
            while i % n in idx and len(run) < n: run.append(i % n); i += 1
            a = [cam.pt(outer[j]) for j in run]; b = [cam.pt(inner[j]) for j in run][::-1]
            return poly(a + b)
        full = minus(poly([cam.pt(p) for p in outer]), poly([cam.pt(p) for p in inner]))
        lw = lw_at(cam.sc(O))
        brim_col = k["hat"] if above else k["hat_under"]
        def brim_paint(path):
            if path is None: return
            paint(c, path, brim_col, lw, k2, shade_of(brim_col, .62), .35 * sc * cam.sc(O), r2, lw * 1.1, lt.rim_col, lt.rim_a)
        def crown_paint():
            # the puggaree: a pleated cloth band round the crown (three folds)
            draw_lathe(c, cam, crown, lt, k["hat"], bands=[(0, .30 * sc, k["hat_band"])], lines=[(.30 * sc, 1), (.15 * sc, .35)], cap_top=None)
            # the crease along the top of the crown, front to back
            if crown.faces_cam_top(cam):
                p0 = crown.point(1.0 * sc, 0)[0]; p1 = crown.point(1.0 * sc, 180)[0]; m = O + ey2 * .9 * sc
                q0, q1, qm = cam.pt(p0), cam.pt(p1), cam.pt(m)
                off = (-k2[0] * lw * .9, -k2[1] * lw * .9)                      # the lit lip of the crease, then the crease line
                lip = [(q0[0] + off[0], q0[1] + off[1]), (qm[0] + off[0], qm[1] + off[1]), (q1[0] + off[0], q1[1] + off[1]), q1, qm, q0]
                c.drawPath(poly(lip), fillp(C(RIM, 170)))
                ink_line(c, [q0, qm, q1], lw * .55)
        cover = union(poly([cam.pt(p) for p in inner]), crown.silhouette(cam))
        if stage == "back":
            if above: return cover
            crown_paint(); brim_paint(half(False)); return cover
        else:
            if above:
                brim_paint(full); crown_paint()
            else:
                brim_paint(half(True))
            return cover

    def hat_frame(s):
        ex, ey, ez = s.F; t = math.radians(s.p.get("hat_tilt", 6))
        ey2 = nrm(ey * math.cos(t) - ez * math.sin(t)); ez2 = nrm(np.cross(ex, ey2)); return (ex, ey2, ez2)

    def hat_cap(s, cam):
        """the part of the ball inside the hat (above the brim / helmet rim plane), as seen: cut from the head"""
        lat0 = math.degrees(math.asin(.18 if s.p.get("hat") == "helmet" else .34))
        return ball_region(cam, s.head_c, s.hat_frame(), 1.0 * s.s, lambda lon, lat: lat - (lat0 - 2))

    def hat_shadow(s, cam, lt):
        """the crisp shadow the brim throws down the face (84): the cap of the ball above a latitude under the brim"""
        if not s.p.get("hat"): return None
        drop = s.p.get("hat_shade", 2)
        return ball_region(cam, s.head_c, s.F, 1.0 * s.s, lambda lon, lat: lat - (drop + 8 * np.cos(np.radians(lon))))

    # ---------------------------------------------------------------- rifle (SMLE)
    def rifle_paths(s, cam):
        r = s.p.get("rifle")
        if not r: return []
        sc = s.s; B = V(*r["butt"]); d = nrm(V(*r["dir"])); u = nrm(V(*r["up"])); u = nrm(u - d * float(u @ d))
        P = lambda t, h: B + d * t * sc + u * h * sc
        parts = []
        stock = [P(0, .26), P(.95, .16), P(1.3, .08), P(1.5, .09), P(4.0, .09), P(4.0, -.06), P(1.75, -.08), P(1.5, -.12), P(1.25, -.14), P(.9, -.17), P(0, -.30)]
        parts.append(("wood", stock, None))
        parts.append(("metal", [P(1.48, -.08), P(1.78, -.08), P(1.74, -.42), P(1.52, -.40)], None))        # magazine
        parts.append(("metal", [P(3.98, .1), P(4.16, .07), P(4.16, -.07), P(3.98, -.07)], None))         # nose cap
        L = 4.75 if not r.get("bayonet") else 4.6
        parts.append(("metal", [P(4.1, .045), P(L, .04), P(L, -.03), P(4.1, -.035)], None))           # barrel
        parts.append(("metal", [P(1.3, .14), P(1.72, .14), P(1.72, .08), P(1.3, .08)], None))          # receiver / bolt
        if r.get("bayonet"):
            parts.append(("blade", [P(4.45, .03), P(6.0, .015), P(6.12, -.005), P(6.0, -.03), P(4.45, -.03)], None))
        return parts

    def draw_rifle(s, c, cam, lt):
        r = s.p.get("rifle")
        if not r: return
        sc = s.s; B = V(*r["butt"]); d = nrm(V(*r["dir"])); k = s.k
        k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        mid = B + d * 2 * sc; lw = lw_at(cam.sc(mid)) * .8
        cols = dict(wood=k["wood"], metal=k["metal"], blade="#c9ccd4")
        for kind, pts, _ in s.rifle_paths(cam):
            q = poly([cam.pt(p) for p in pts])
            paint(c, q, cols[kind], lw * (.8 if kind != "wood" else 1), k2, shade_of(cols[kind], .62), .07 * sc * cam.sc(mid), r2, lw * .7, lt.rim_col, lt.rim_a,
                  hi=("#ffffff", .03 * sc * cam.sc(mid)) if kind != "wood" else ("#c89060", .03 * sc * cam.sc(mid)))
        # bolt handle knob
        kb = B + d * 1.55 * sc + nrm(np.cross(d, V(*r["up"]))) * -.16 * sc; x, y = cam.pt(kb); rr = .07 * sc * cam.sc(kb)
        paint(c, oval(x, y, rr, rr), k["metal"], lw * .7)

    def draw_grenade(s, c, cam, lt, at, sc_=1.0):
        sc = s.s * sc_; P = V(*at); x, y = cam.pt(P); r = .3 * sc * cam.sc(P); lw = lw_at(cam.sc(P)) * .8
        k2 = cam.d2(lt.key); r2 = cam.d2(lt.rim) if lt.rim is not None else None
        body = oval(x, y, r * .86, r)
        def grooves(c):
            for i in (-1, 0, 1): c.drawLine(x - r, y + i * r * .38, x + r, y + i * r * .38, strokep(INK, lw * .35))
            c.drawLine(x, y - r, x, y + r, strokep(INK, lw * .35))
        paint(c, body, s.k["grenade"], lw, k2, shade_of(s.k["grenade"], .6), r * .5, r2, lw, lt.rim_col, lt.rim_a, extra=grooves)
        top = D.rect(x - r * .3, y - r * 1.25, x + r * .3, y - r * .85, r * .1); paint(c, top, "#8f8a72", lw * .6)

    # ---------------------------------------------------------------- the whole figure, in depth order
    def draw(s, c, cam, lt, shadow=True, ground_y=0.0, extra_items=()):
        p = s.p; over = set(p.get("over", ())); under = set(p.get("under", ()))
        # which limbs are on the far side of the body
        def far(pt, h):
            axis = s.body.centre(h); return cam.depth(pt) > cam.depth(axis) + .05
        items = []                     # (name, depth, fn)
        for side in ("L", "R"):
            a = s.arms[side]
            if a["show"]:
                nm = "arm" + side
                items.append((nm, min(cam.depth(a["E"]), cam.depth(a["Wr"])), (lambda c, side=side: s.draw_arm(c, cam, lt, side, s._sil)), far(a["S"], 2.62 * s.s)))
                items.append(("hand" + side, cam.depth(a["Hc"]) - .01, (lambda c, side=side: s.draw_hand(c, cam, lt, side)), far(a["S"], 2.62 * s.s) and far(a["Hc"], 2.0 * s.s)))
            l = s.legs[side]
            if l["show"]:
                items.append(("leg" + side, cam.depth(l["K"]), (lambda c, side=side: s.draw_leg(c, cam, lt, side)), "leg" + side not in over))
                items.append(("boot" + side, cam.depth(l["A"]) - .02, (lambda c, side=side: s.draw_boot(c, cam, lt, side)), "boot" + side not in over))
        if p.get("rifle"):
            r = p["rifle"]; mid = V(*r["butt"]) + nrm(V(*r["dir"])) * 1.8 * s.s
            items.append(("rifle", cam.depth(mid) + p.get("rifle_bias", 0), (lambda c: s.draw_rifle(c, cam, lt)), "rifle" in under))
        if p.get("kukri", True) and s.k.get("kukri"):
            base, n = s.body.point(BELT[1] * s.s, 128, .1)
            items.append(("kukri", cam.depth(base), (lambda c: s.draw_kukri(c, cam, lt)), float(n @ (cam.pos - base)) < 0))
        for pr in p.get("props", ()):                     # extra solids (shield, spear, sword, cloak...): dict(name, at, fn, far)
            items.append((pr["name"], cam.depth(V(*pr["at"])) + pr.get("bias", 0), (lambda c, f=pr["fn"]: f(c, s, cam, lt)), pr.get("far", False)))
        if p.get("grenade") is not None:
            g = V(*p["grenade"]); items.append(("grenade", cam.depth(g) - .03, (lambda c: s.draw_grenade(c, cam, lt, g)), False))
        for nm, d_, fn, _ in list(items):
            pass
        bias = p.get("bias", {})
        items = [(nm, d_ + bias.get(nm, 0), fn, fl) for nm, d_, fn, fl in items]
        # ground shadow first
        if shadow: s.ground_shadow(c, cam, lt, ground_y)
        s._sil = s.body.silhouette(cam)
        back = sorted([it for it in items if it[3] and it[0] not in over], key=lambda t: -t[1])
        front = sorted([it for it in items if (not it[3]) or it[0] in over], key=lambda t: -t[1])
        for it in back: it[2](c)
        s.draw_body(c, cam, lt)
        # head and hat sit in the front list by depth
        hd = cam.depth(s.head_c) + bias.get("head", 0)
        head_done = False
        def do_head():
            clip = None
            for f_ in p.get("behind_head", ()): f_(c, s, cam, lt)
            if p.get("hat") in SHELLS:
                s.head.draw(c, cam, lt, hat_shadow=s.hat_shadow(cam, lt) if p.get("hat_shade") is not None else None, hair=False)
                SHELLS[p["hat"]](c, s, cam, lt); return
            if p.get("hat"):
                s.draw_hat(c, cam, lt, "back"); clip = s.hat_cap(cam)
            s.head.draw(c, cam, lt, clip_out=clip, hat_shadow=s.hat_shadow(cam, lt), hair=s.k.get("hair") is not None)
            if p.get("hat"): s.draw_hat(c, cam, lt, "front")
        for it in front:
            if not head_done and it[1] < hd and it[0] not in ("legL", "legR", "bootL", "bootR"):
                do_head(); head_done = True
            it[2](c)
        if not head_done: do_head()
        for extra in extra_items: extra(c)

    def ground_shadow(s, c, cam, lt, gy=0.0):
        L = lt.key; Lh = V(L[0], 0, L[2]); off = -Lh / max(.2, L[1]) * .5
        feet = [s.legs[k]["A"] for k in ("L", "R")]; cen = (feet[0] + feet[1]) / 2
        if cen[1] - gy > 1.2: return
        cen = V(cen[0], gy, cen[2]) + off * .6
        pts = [cam.pt(cen + V(math.cos(a) * 1.5 * s.s + off[0] * (1 + math.cos(a)) * .4, 0, math.sin(a) * 1.15 * s.s + off[2] * (1 + math.cos(a)) * .4)) for a in np.linspace(0, 2 * math.pi, 40)]
        c.drawPath(smooth(pts), fillp(C("#1c1018", 120), 6))


# ============================================================ blood (cartoon gore: red, readable)
def blood_drops(c, x, y, spread, n=10, seed=1, ang=None, col="#c21d2e"):
    rnd = random.Random(seed)
    for i in range(n):
        a_ = rnd.uniform(0, 2 * math.pi) if ang is None else ang + rnd.uniform(-.6, .6)
        d_ = rnd.uniform(.35, 1.0) * spread; rr = rnd.uniform(.03, .08) * spread
        px, py = x + math.cos(a_) * d_, y + math.sin(a_) * d_
        c.drawPath(oval(px, py, rr, rr * 1.1), fillp(C(col))); c.drawPath(oval(px, py, rr, rr * 1.1), strokep(INK, max(1.5, rr * .25)))

def wound(c, x, y, w, h, ang=0.0):
    """an open cartoon wound: a dark-red slash with a bright edge and a run of blood"""
    c.save(); c.translate(x, y); c.rotate(ang)
    q = smooth([(-w, 0), (-w * .3, -h), (w * .4, -h * .8), (w, 0), (w * .3, h * .7), (-w * .4, h * .6)])
    c.drawPath(q, fillp(C("#c21d2e"))); c.drawPath(q, strokep(INK, max(2, h * .25)))
    c.drawPath(smooth([(-w * .6, 0), (0, -h * .35), (w * .6, 0), (0, h * .3)]), fillp(C("#6e0c18")))
    c.restore()


# hats drawn as a shell over the head ball (helmets that enclose the face, hoods): name -> fn(c, figure, cam, lt)
SHELLS = {}


# ============================================================ the place: a Burma trench in 3D
TR = dict(xw=2.5, rim_front=4.35, rim_back=5.3, z0=-60, z1=60)   # front (+x) wall faces the enemy

def quad(c, cam, pts, col, line=None, lw=0):
    pp = cam.poly3(pts)
    if len(pp) < 3: return None
    q = poly(pp); c.drawPath(q, fillp(colint(col) if isinstance(col, str) else col))
    if line is not None and lw: c.drawPath(q, strokep(line, lw))
    return q

def bg_lw(cam, p): return max(1.6, lw_at(cam.sc(p)) * .55)

def sky(c, cam, top="#6f93b8", mid="#e9c58f", bot="#f5d7a0"):
    # where the horizon (camera-height plane at infinity) crosses the frame
    f = cam.fwd; hf = nrm(V(f[0], 0, f[2])) if abs(f[1]) < .999 else V(0, 0, 1)
    far_ = cam.pos + hf * 1e5; hx, hy = cam.pt(far_)
    if cam.depth(far_) <= 0: hy = -4000 if f[1] < 0 else 6000
    hy = max(-3000, min(5000, hy))
    y0 = min(hy, 0) - 1400; y1 = hy; p1 = (hy - 250 - y0) / max(1, (y1 - y0))
    sh = skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [colint(top), colint(mid), colint(bot)], [0, max(0.01, min(.99, p1)), 1])
    c.drawPaint(skia.Paint(Shader=sh))
    return hy

def sun_glow(c, cam, sun, r=520, col="#fff0c8", a=200):
    P = cam.pos + nrm(V(*sun)) * 1e4
    if cam.depth(P) <= 0: return
    x, y = cam.pt(P)
    sh = skia.GradientShader.MakeRadial((x, y), r, [C(col, a), C(col, int(a * .35)), C(col, 0)], [0, .3, 1])
    c.drawPaint(skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kScreen))
    c.drawCircle(x, y, r * .09, fillp(C("#fffbe8", 240)))

def jungle(c, cam, seed=4, rim_y=5.3, side_x=(6, 70), haze="#cfd6b4", dist_cut=150):
    """trees beyond the trench: broadleaf crowns and bamboo, sized by distance, hazier far away"""
    rnd = random.Random(seed); trees = []
    for i in range(70):
        sx = rnd.choice((-1, 1)); x = sx * rnd.uniform(*side_x); z = rnd.uniform(-60, 60)
        if sx < 0: x = -rnd.uniform(5, 50)
        trees.append((x, z, rnd.random(), rnd.uniform(.8, 1.4), rnd.random() < .35))
    trees.sort(key=lambda t: -cam.depth(V(t[0], rim_y, t[1])))
    for x, z, r_, s_, bamboo in trees:
        base = V(x, rim_y, z); d = cam.depth(base)
        if d < 1 or d > dist_cut: continue
        hz = min(1, d / 90.0)
        trunk_c = hexmix("#4a3a2c", haze, hz * .8); leaf = hexmix(["#3f5a2e", "#4d6a34", "#36502a"][int(r_ * 3)], haze, hz * .85)
        leaf_dk = hexmix("#25361d", haze, hz * .8); lw = bg_lw(cam, base) * .8
        if bamboo:
            for j in range(5):
                bx = x + (j - 2) * .35 * s_; top = V(bx + (j - 2) * .6, rim_y + 16 * s_, z)
                a = cam.pt(V(bx, rim_y, z)); b = cam.pt(top); w = .22 * cam.sc(base)
                c.drawLine(*a, *b, strokep(colint(hexmix("#6f7a3e", haze, hz * .8)), max(1.5, w)))
                for k in range(3, 9):
                    p = V(bx + (j - 2) * .6 * k / 9, rim_y + 16 * s_ * k / 9, z); px, py = cam.pt(p); L = 1.6 * cam.sc(base)
                    for sg in (-1, 1):
                        leafp = smooth([(px, py), (px + sg * L * .5, py - L * .12), (px + sg * L, py + L * .1), (px + sg * L * .45, py + L * .05)])
                        c.drawPath(leafp, fillp(colint(leaf)))
        else:
            ht = 14 * s_; top = V(x, rim_y + ht, z)
            a = cam.pt(V(x, rim_y, z)); b = cam.pt(top); w = .7 * s_ * cam.sc(base)
            c.drawLine(*a, *b, strokep(colint(trunk_c), max(2, w)))
            cx, cy = b; R = 6.5 * s_ * cam.sc(top)
            if R < 3: continue
            blobs = [(cx + R * math.cos(t) * .9, cy + R * .55 * math.sin(t), R * .55) for t in np.linspace(0, 2 * math.pi, 9, endpoint=False)] + [(cx, cy, R * .75)]
            crown = None
            for bx, by, br in blobs:
                o = oval(bx, by, br, br * .8); crown = o if crown is None else union(crown, o)
            c.drawPath(crown, strokep(colint(leaf_dk), lw * 1.4)); c.drawPath(crown, fillp(colint(leaf)))
            c.save(); c.clipPath(crown, doAntiAlias=True); c.drawPath(D.moved(crown, R * .18, R * .22), fillp(colint(leaf_dk))); c.restore()

def ground(c, cam, top_g="#6a7340"):
    """the jungle floor beyond both rims (draw before jungle(), so trees stand on it)"""
    xw, rf, rb, z0, z1 = TR["xw"], TR["rim_front"], TR["rim_back"], TR["z0"], TR["z1"]
    quad(c, cam, [V(xw, rf, -300), V(300, rf, -300), V(300, rf, 300), V(xw, rf, 300)], hexmix(top_g, "#c9b98a", .15))
    quad(c, cam, [V(-300, rb, -300), V(-xw, rb, -300), V(-xw, rb, 300), V(-300, rb, 300)], top_g)
    rnd = random.Random(3)
    for i in range(260):                                      # grass tufts on the near ground
        sg = rnd.choice((-1, 1)); x = sg * rnd.uniform(xw + .8, 40); z = rnd.uniform(-40, 40); y = rf if sg > 0 else rb
        P = V(x, y, z); d = cam.depth(P)
        if d < 1 or d > 60: continue
        px, py = cam.pt(P); h = .7 * cam.sc(P); col = colint(hexmix("#3f5a2a", "#c9c39a", min(1, d / 70)))
        for k in (-1, 0, 1): c.drawLine(px + k * h * .25, py, px + k * h * .55, py - h * (1 - abs(k) * .3), strokep(col, max(1.2, h * .12)))

def trench(c, cam, lt, seed=7, shade_floor=True):
    """walls with log revetment and posts, sandbag parapets, a muddy floor; drawn back to front"""
    xw, rf, rb, z0, z1 = TR["xw"], TR["rim_front"], TR["rim_back"], TR["z0"], TR["z1"]
    earth = "#7d5b3d"; earth_dk = "#5a3f2c"; log = "#8c6744"; log_dk = "#5f4430"; floor = "#6a4c35"; top_g = "#6a7340"
    # floor
    quad(c, cam, [V(-xw, 0, z0), V(xw, 0, z0), V(xw, 0, z1), V(-xw, 0, z1)], floor)
    rnd = random.Random(seed)
    for i in range(70):        # stones and puddles on the floor
        x = rnd.uniform(-xw + .3, xw - .3); z = rnd.uniform(-25, 25); r = rnd.uniform(.12, .32)
        if cam.depth(V(x, 0, z)) < .5: continue
        pts = [cam.pt(V(x + math.cos(a) * r, 0, z + math.sin(a) * r * .8)) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
        col = "#8a7a66" if rnd.random() < .6 else "#4d3a2c"; c.drawPath(smooth(pts), fillp(colint(col)))
        c.drawPath(smooth(pts), strokep(colint("#3b2a20"), bg_lw(cam, V(x, 0, z)) * .5))
    # walls: drawn as strips of logs so each strip carries its own perspective
    for wall_x, rim, sgn in ((xw, rf, 1), (-xw, rb, -1)):
        quad(c, cam, [V(wall_x, 0, z0), V(wall_x, rim, z0), V(wall_x, rim, z1), V(wall_x, 0, z1)], earth)
        nlog = int(rim / .62)
        for i in range(nlog):
            y0 = .1 + i * .62; y1 = y0 + .54
            q = quad(c, cam, [V(wall_x, y0, z0), V(wall_x, y1, z0), V(wall_x, y1, z1), V(wall_x, y0, z1)], log)
            # the log's lower shade and the dark gap
            quad(c, cam, [V(wall_x, y0, z0), V(wall_x, y0 + .16, z0), V(wall_x, y0 + .16, z1), V(wall_x, y0, z1)], log_dk)
        for zz in range(int(z0), int(z1) + 1, 3):                       # posts
            p0 = V(wall_x - sgn * .05, 0, zz);
            if cam.depth(p0) < .3 and cam.depth(V(wall_x, rim, zz)) < .3: continue
            quad(c, cam, [V(wall_x - sgn * .02, 0, zz - .22), V(wall_x - sgn * .02, rim + .25, zz - .22), V(wall_x - sgn * .02, rim + .25, zz + .22), V(wall_x - sgn * .02, 0, zz + .22)], "#4f392a",
                 C("#2e2019"), bg_lw(cam, V(wall_x, rim / 2, zz)) * .6)
    # sandbags on both parapets
    def bag(P, ax, L=1.05, Hh=.46, Dd=.62, col="#a9935f"):
        up = V(0, 1, 0); ax = nrm(ax); dp = nrm(np.cross(ax, up))
        if cam.depth(P) < .6: return
        pts = []
        for a in np.linspace(0, 2 * math.pi, 22, endpoint=False):
            pts.append(cam.pt(P + ax * math.cos(a) * L / 2 + up * math.sin(a) * Hh / 2 + dp * .0))
        top = [cam.pt(P + ax * math.cos(a) * L * .46 + dp * math.sin(a) * Dd / 2 + up * Hh * .42) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)]
        q = union(poly(hull(pts + top)), poly(hull(top)))
        lwb = bg_lw(cam, P)
        k2 = cam.d2(lt.key)
        paint(c, q, col, lwb, k2, shade_of(col, .62), .25 * cam.sc(P), None, 0)
        tx, ty = cam.pt(P + ax * L * .32 + up * Hh * .15); ux, uy = cam.pt(P + ax * L * .32 - up * Hh * .3)
        c.drawLine(tx, ty, ux, uy, strokep(INK, lwb * .4))
    bags = []
    for row, (wx, rim, sgn) in enumerate(((xw, rf, 1), (-xw, rb, -1))):
        for layer in range(2):
            for zz in np.arange(z0, z1, 1.1):
                zc = zz + (.55 if layer else 0); y = rim + .23 + layer * .42
                for dx_ in (0.0, .62):
                    P = V(wx + sgn * (.35 + dx_), y, zc); bags.append((cam.depth(P), P))
    bags.sort(key=lambda t: -t[0])
    for d_, P in bags:
        if d_ > 70: continue
        bag(P, V(0, 0, 1))

def fx_light(c, cam, lt, warm="#ffcf8a", a=70, vig=150):
    """the light layer over the place: a warm wash from the sun side and a vignette (smooth, no grain)"""
    k2 = cam.d2(lt.rim if lt.rim is not None else lt.key)
    x = W / 2 + k2[0] * W * .7; y = H / 2 + k2[1] * H * .55
    sh = skia.GradientShader.MakeRadial((x, y), H * .9, [C(warm, a), C(warm, 0)], [0, 1])
    c.drawPaint(skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kScreen))
    sh = skia.GradientShader.MakeRadial((W / 2, H * .46), H * .78, [C("#140a1c", 0), C("#140a1c", 0), C("#140a1c", vig)], [0, .55, 1])
    c.drawPaint(skia.Paint(Shader=sh))


def standing(hip=(0, 1.62, 0), yaw=90, **kw):
    p = dict(hip=hip, yaw=yaw, hat="slouch", hat_tilt=6, kukri=True)
    p.update(kw); return p
