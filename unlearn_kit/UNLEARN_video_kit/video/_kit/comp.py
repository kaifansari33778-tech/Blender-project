"""Composite Dzine layers into a moving 1080x1920 shot.

A shot = background plate + character layers (RGBA cut-outs). Each layer has
keyframed x, y (centre-bottom anchor, in output pixels), scale, rotation, and a
list of pose images that cycle (run cycles) or switch at given frames.
Camera: slow push / pan over the background, parallax by layer depth.

python comp.py test_chase   -> work/test_chase/*.png, test_chase.mp4, test_chase_strip.jpg
"""
import os, sys, math, subprocess
import numpy as np, cv2
from PIL import Image

W, H, FPS = 1080, 1920, 60
HERE = os.path.dirname(os.path.abspath(__file__))


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def lerp_keys(keys, f):
    """keys: [(frame, value), ...] eased between keys."""
    if f <= keys[0][0]:
        return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f <= f1:
            t = ease((f - f0) / max(1, f1 - f0))
            if isinstance(v0, tuple):
                return tuple(a + (b - a) * t for a, b in zip(v0, v1))
            return v0 + (v1 - v0) * t
    return keys[-1][1]


def load_rgba(p):
    return np.array(Image.open(p).convert('RGBA')).astype(np.float32) / 255.0


def place(canvas, img, cx, by, scale, rot=0.0):
    """Alpha-composite img onto canvas; (cx, by) = centre-bottom point."""
    h, w = img.shape[:2]
    sx, sy = scale if isinstance(scale, tuple) else (scale, scale)
    nw, nh = max(1, int(w * sx)), max(1, int(h * sy))
    im = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if sx < 1 else cv2.INTER_CUBIC)
    if abs(rot) > 0.01:
        M = cv2.getRotationMatrix2D((nw / 2, nh), rot, 1.0)
        im = cv2.warpAffine(im, M, (nw, nh), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    x0, y0 = int(round(cx - nw / 2)), int(round(by - nh))
    xa, ya = max(0, x0), max(0, y0)
    xb, yb = min(canvas.shape[1], x0 + nw), min(canvas.shape[0], y0 + nh)
    if xa >= xb or ya >= yb:
        return
    s = im[ya - y0:yb - y0, xa - x0:xb - x0]
    a = s[..., 3:4]
    canvas[ya:yb, xa:xb, :3] = canvas[ya:yb, xa:xb, :3] * (1 - a) + s[..., :3] * a


def shadow(canvas, cx, by, wdt, strength=0.35):
    """Soft contact shadow ellipse under a character."""
    m = np.zeros(canvas.shape[:2], np.float32)
    cv2.ellipse(m, (int(cx), int(by)), (int(wdt / 2), int(wdt / 9)), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), wdt / 14)
    canvas[..., :3] *= (1 - strength * m[..., None])


def camera_bg(bg, f, n, zoom0=1.0, zoom1=1.06, pan=(0, 0)):
    """Crop the plate for frame f: slow push-in plus pan (pan in plate pixels)."""
    t = ease(f / max(1, n - 1))
    z = zoom0 + (zoom1 - zoom0) * t
    bh, bw = bg.shape[:2]
    cw, ch = bw / z, bh / z
    cx = bw / 2 + pan[0] * t
    cy = bh / 2 + pan[1] * t
    x0 = min(max(0, cx - cw / 2), bw - cw)
    y0 = min(max(0, cy - ch / 2), bh - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(bg, M, (W, H), flags=cv2.INTER_AREA)


def grade(img):
    """Light finish like the reference: a touch of contrast and a soft vignette."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    v = 1 - 0.28 * np.clip(d - 0.35, 0, 1)
    out = img[..., :3] * v[..., None]
    out = np.clip((out - 0.5) * 1.06 + 0.5, 0, 1)
    return out


def render(name, n, frame_fn):
    out = os.path.join(HERE, 'work', name)
    os.makedirs(out, exist_ok=True)
    for f in range(n):
        img = frame_fn(f)
        cv2.imwrite(os.path.join(out, f'{f:04d}.png'), cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    mp4 = os.path.join(HERE, f'{name}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(out, '%04d.png'),
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', mp4], check=True)
    picks = np.linspace(0, n - 1, 8).astype(int)
    strip = np.concatenate([cv2.resize(cv2.imread(os.path.join(out, f'{p:04d}.png')), (270, 480)) for p in picks], axis=1)
    cv2.imwrite(os.path.join(HERE, f'{name}_strip.jpg'), strip, [cv2.IMWRITE_JPEG_QUALITY, 88])
    return mp4
