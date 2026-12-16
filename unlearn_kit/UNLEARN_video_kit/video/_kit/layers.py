"""Layered build for Dzine images.

cut   : python layers.py cut <in.png> <out.png> [key=magenta|green]
        Removes a flat key-colour background -> RGBA with a clean edge (despill, 1px choke, soft alpha).
split : python layers.py split <in_rgba.png> <outdir>   -> one PNG per separate figure (connected parts), left-to-right
"""
import sys, os
import numpy as np, cv2
from PIL import Image

KEYS = {'magenta': (255, 0, 255), 'green': (0, 255, 0), 'blue': (0, 0, 255)}


def cut(src, dst, key='magenta'):
    im = np.array(Image.open(src).convert('RGB')).astype(np.float32)
    # estimate the real key colour from the border
    # real key colour = average of the pixels near the nominal key (works even when the
    # subject touches the image border, e.g. foreground plants)
    nom = np.array(KEYS[key], np.float32)
    near = np.linalg.norm(im - nom, axis=2) < 110
    kc = im[near].mean(axis=0) if near.sum() > 1000 else nom
    d = np.linalg.norm(im - kc, axis=2)
    # alpha ramp: < t0 fully key, > t1 fully opaque
    t0, t1 = 60.0, 120.0
    a = np.clip((d - t0) / (t1 - t0), 0, 1)
    # keep only regions connected to non-key content; drop specks
    m = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 1500:
            keep[lab == i] = 1
    # fill holes inside figures (e.g. magenta seen between arm and body stays transparent only if large)
    a = a * cv2.dilate(keep, np.ones((3, 3), np.uint8))
    # choke 1px and soften
    a8 = (a * 255).astype(np.uint8)
    a8 = cv2.erode(a8, np.ones((2, 2), np.uint8))
    a8 = cv2.GaussianBlur(a8, (3, 3), 0)
    # despill: pull key tint out of semi-transparent edge pixels
    rgb = im.copy()
    if key == 'magenta':
        g = rgb[..., 1]
        lim = g + 10
        rgb[..., 0] = np.minimum(rgb[..., 0], np.maximum(lim, rgb[..., 0] * (1 - (1 - a) )))
        rgb[..., 2] = np.minimum(rgb[..., 2], np.maximum(lim, rgb[..., 2] * (1 - (1 - a))))
    out = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a8])
    Image.fromarray(out, 'RGBA').save(dst)
    return dst


def split(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    im = np.array(Image.open(src).convert('RGBA'))
    m = (im[..., 3] > 20).astype(np.uint8)
    m2 = cv2.dilate(m, np.ones((25, 25), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m2, 8)
    parts = []
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if area < 20000:
            continue
        sel = (lab == i) & (m > 0)
        crop = im.copy()
        crop[..., 3] = np.where(sel, im[..., 3], 0)
        crop = crop[y:y + h, x:x + w]
        parts.append((y // 400, x, crop))
    parts.sort(key=lambda p: (p[0], p[1]))
    paths = []
    for k, (_, _, c) in enumerate(parts):
        p = os.path.join(outdir, f'part{k:02d}.png')
        Image.fromarray(c, 'RGBA').save(p)
        paths.append(p)
    return paths


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'cut':
        print(cut(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else 'magenta'))
    elif cmd == 'split':
        print('\n'.join(split(sys.argv[2], sys.argv[3])))
