"""Shared helpers for the god_love build (moved out of sample10.py)."""
import math, json
import numpy as np, cv2
from comp import *
from rig import Rig, PAD
from fx import FX, fx_over, ease_out_back

SW, SH = 1530, 2720                 # size of the v3 drawings


def damp(t, amp, per=14.0, decay=0.13):
    if t < 0:
        return 0.0
    return amp * math.exp(-decay * t) * math.sin(2 * math.pi * t / per)


def bump(t, amp, dur=14.0):
    if t < 0 or t > dur:
        return 0.0
    return amp * math.sin(math.pi * t / dur) ** 2


def step(t, dur=10.0, back=1.6):
    """0 -> 1 with a small overshoot, starting at t=0 (frames)."""
    return ease_out_back(t / dur, back) if t > 0 else 0.0


def blink(f, at, dur=7):
    for a in at:
        if a <= f <= a + dur:
            return 1 - 0.9 * math.sin(math.pi * (f - a) / dur)
    return 1.0


def talk(now, words, rate=5.2):
    for w, s, e in words:
        if s <= now <= e:
            edge = min(1.0, (now - s) / 0.05, (e - now) / 0.05)
            return max(0.0, edge) * (0.35 + 0.65 * abs(math.sin(math.pi * rate * (now - s) + 0.5)))
    return 0.0


def view(bg, z=1.0, px=0.5, py=0.5):
    bh, bw = bg.shape[:2]
    cw, ch = bw / z, bh / z
    x0 = min(max(0, px * bw - cw / 2), bw - cw)
    y0 = min(max(0, py * bh - ch / 2), bh - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(bg[..., :3], M, (W, H), flags=cv2.INTER_AREA if z < 1.5 else cv2.INTER_LINEAR)


def cam(img, z=1.0, dx=0.0, dy=0.0):
    if abs(z - 1) < 1e-4 and dx == 0 and dy == 0:
        return img
    M = np.float32([[z, 0, W / 2 * (1 - z) + dx], [0, z, H / 2 * (1 - z) + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def put(img, layer, cx, by, s, rot=0.0):
    sy = s[1] if isinstance(s, tuple) else s
    place(img, layer, cx, by + PAD * sy, s, rot)


def scr(cx, by, s, p, piv=None, ang=0.0):
    x, y = p
    if piv is not None and ang:
        a = math.radians(ang)
        dx, dy = x - piv[0], y - piv[1]
        x = piv[0] + dx * math.cos(a) - dy * math.sin(a)
        y = piv[1] + dx * math.sin(a) + dy * math.cos(a)
    return cx - SW * s / 2 + x * s, by - (SH - y) * s


def blurred(bg, sigma):
    return cv2.GaussianBlur(bg, (0, 0), sigma)


_YY, _XX = np.mgrid[0:H, 0:W].astype(np.float32)


def glow(img, x, y, r, color, alpha):
    if alpha <= 0:
        return img
    g = np.exp(-(((_XX - x) ** 2 + (_YY - y) ** 2) / (r * r)))[..., None] * alpha
    img[..., :3] = img[..., :3] * (1 - g) + np.array(color, np.float32) / 255.0 * g
    return img


def breathe(f, per=63.0, amt=0.02):
    return 1 + amt * 0.5 * (1 + math.sin(2 * math.pi * f / per))


def tint(layer, rgb):
    out = layer.copy()
    out[..., :3] *= np.array(rgb, np.float32)
    return out


def flip(layer):
    return np.ascontiguousarray(layer[:, ::-1])


def scroll(layer, x0):
    i = int(math.floor(x0))
    frac = x0 - i
    win = layer[:, i:i + W + 1]
    M = np.float32([[1, 0, -frac], [0, 1, 0]])
    return cv2.warpAffine(win, M, (W, H), flags=cv2.INTER_LINEAR)


_RIGS = {}


def rig(name, bones=None, waves=(), scales=None, blur=40):
    """Cached rig for v3/<name>_rgba.png. With no bones the drawing still gets waves/scales."""
    if name not in _RIGS:
        _RIGS[name] = Rig(load_rgba(f'v3/{name}_rgba.png'), bones or {}, waves, blur=blur, scales=scales)
    return _RIGS[name]


_IMGS = {}


def img_(path, blur=0):
    k = (path, blur)
    if k not in _IMGS:
        im = load_rgba(path)
        _IMGS[k] = blurred(im, blur) if blur else im
    return _IMGS[k]


import os


def bgp(name, fallback, blur=0):
    """Background plate v3/<name>.png, or the fallback while it is not generated yet."""
    p = f'v3/{name}.png'
    return img_(p if os.path.exists(p) else fallback, blur)
