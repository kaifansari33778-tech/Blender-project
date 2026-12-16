"""Smooth motion from ONE generated drawing: a soft bone warp (like a puppet warp).

Each bone = a pivot (joint) + a rough polygon of the part it moves (arm, leg, head).
The polygon is blurred into a soft weight map, so the part bends smoothly into the body
with no seams. Every frame the bones are turned a few degrees (small, eased, sine-based
motion) and the picture is re-sampled with cv2.remap. Hair/cloth can also wave.

Small angles only (about +-15 deg): this is for 'a bit of motion' on a held drawing,
not for big pose changes (those are new drawings, per the project rules).
"""
import math
import numpy as np, cv2

PAD = 120


class Rig:
    def __init__(self, img, bones, waves=(), blur=22, scales=None):
        """img: float RGBA 0..1. bones: {name: (pivot(x,y), [poly pts])} in image pixels.
        waves: [(name, [poly], root_x_or_y, axis)] regions that ripple."""
        self.img = cv2.copyMakeBorder(img, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        h, w = self.img.shape[:2]
        self.h, self.w = h, w
        self.gx, self.gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        self.bones = {}
        for name, (piv, poly) in bones.items():
            m = np.zeros((h, w), np.float32)
            if len(poly) == 3 and not isinstance(poly[1], (tuple, list)):
                (ex, ey), rx, ry = poly                      # quick ellipse region: ((cx, cy), rx, ry)
                cv2.ellipse(m, (int(ex + PAD), int(ey + PAD)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
            else:
                cv2.fillPoly(m, [np.int32(np.array(poly) + PAD)], 1.0)
            m = cv2.GaussianBlur(m, (0, 0), blur)
            self.bones[name] = (np.float32(piv) + PAD, m)
        tot = sum(m for _, m in self.bones.values())
        scale = np.maximum(1.0, tot)                       # overlapping parts share weight
        for k in self.bones:
            p, m = self.bones[k]
            self.bones[k] = (p, m / scale)
        self.waves = []
        for wv in waves:
            name, poly, root, axis = wv[:4]
            fall = wv[4] if len(wv) > 4 else 260.0     # px over which the ripple grows from the root
            m = np.zeros((h, w), np.float32)
            cv2.fillPoly(m, [np.int32(np.array(poly) + PAD)], 1.0)
            self.waves.append((name, cv2.GaussianBlur(m, (0, 0), blur), root + PAD, axis, fall))
        # scale regions: small soft ellipses that squash/stretch about their centre
        # (blink = eyes squashed flat, talking = drawn mouth opened/closed, heartbeat = hearts pulsing)
        self.scales = {}
        for name, (cen, rx, ry) in (scales or {}).items():
            m = np.zeros((h, w), np.float32)
            cv2.ellipse(m, (int(cen[0] + PAD), int(cen[1] + PAD)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
            m = cv2.GaussianBlur(m, (0, 0), max(3.0, min(rx, ry) * 0.22))
            self.scales[name] = (np.float32(cen) + PAD, m)
        # premultiply so edges stay clean when resampled
        self.pm = self.img.copy()
        self.pm[..., :3] *= self.pm[..., 3:4]

    def pose(self, angles, waves=None, scales=None):
        """angles: {bone: degrees, clockwise on screen}. waves: {name: (amp_px, phase, wavelength_px)}.
        Returns the warped RGBA (padded by PAD on each side)."""
        sx = self.gx.copy()
        sy = self.gy.copy()
        for name, (piv, m) in self.bones.items():
            a = math.radians(angles.get(name, 0.0))
            if a == 0:
                continue
            # inverse-rotate output point about the pivot to find where it came from
            c, s = math.cos(-a), math.sin(-a)
            dx, dy = self.gx - piv[0], self.gy - piv[1]
            qx = piv[0] + c * dx - s * dy
            qy = piv[1] + s * dx + c * dy
            sx += m * (qx - self.gx)
            sy += m * (qy - self.gy)
        for name, m, root, axis, fall in self.waves:
            if not waves or name not in waves:
                continue
            amp, ph, wl = waves[name]
            if axis in ('x', 'x-'):   # strands running along x (hair streaming sideways): ripple in y
                d = (self.gx - root) if axis == 'x' else (root - self.gx)
                k = np.clip(d / fall, 0, 1)
                sy -= m * k * amp * np.sin(ph - 2 * math.pi * d / wl)
            else:                     # strands along y ('y' hanging down, 'y-' standing up): ripple in x
                d = (self.gy - root) if axis == 'y' else (root - self.gy)
                k = np.clip(d / fall, 0, 1)
                sx -= m * k * amp * np.sin(ph - 2 * math.pi * d / wl)
        for name, (cen, m) in self.scales.items():
            if not scales or name not in scales:
                continue
            kx, ky = scales[name]
            if kx != 1.0:
                sx += m * ((cen[0] + (self.gx - cen[0]) / kx) - self.gx)
            if ky != 1.0:
                sy += m * ((cen[1] + (self.gy - cen[1]) / ky) - self.gy)
        out = cv2.remap(self.pm, sx, sy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        out = np.clip(out, 0, 1)
        a = out[..., 3:4]
        out[..., :3] = np.where(a > 1e-4, out[..., :3] / np.maximum(a, 1e-4), 0)
        return out


def debug_sheet(rig, path):
    """Show the weight maps in colour over the drawing, to check the regions."""
    base = rig.img[..., :3] * rig.img[..., 3:4] + (1 - rig.img[..., 3:4]) * 1.0
    cols = [(1, 0, 0), (0, 0.7, 0), (0, 0, 1), (1, 0.6, 0), (0.7, 0, 0.9), (0, 0.8, 0.8)]
    out = base.copy()
    for i, (name, (piv, m)) in enumerate(rig.bones.items()):
        c = np.array(cols[i % len(cols)], np.float32)
        out = out * (1 - 0.45 * m[..., None]) + c * 0.45 * m[..., None]
        cv2.circle(out, (int(piv[0]), int(piv[1])), 10, c.tolist(), -1)
    for name, m, root, axis, _fall in rig.waves:
        out = out * (1 - 0.35 * m[..., None]) + np.array([0.9, 0.9, 0], np.float32) * 0.35 * m[..., None]
    cv2.imwrite(path, cv2.cvtColor((out * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
