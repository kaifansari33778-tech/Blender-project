"""room(): background plate with a slow push. figure(): one drawing made alive (pop-in, breathing, head sway, nods on words)."""
import math, os
import numpy as np
from engine import *
import ui


def rgb(a):
    return np.ascontiguousarray(a[..., :3])


def room(name, f, n, z=1.15, px=0.5, py=0.5, blur=3, dark=(14, 18, 34), lite=(40, 44, 78)):
    """Room plate, or a plain dark wall while it is not generated yet."""
    if os.path.exists(f'v3/{name}.png'):
        return view(bgp(name, None, blur), z + 0.03 * f / max(1, n), px, py).copy()
    surf, c = ui._surface(dark, lite)
    return rgb(ui._out(surf))


def figure(img, name, f, s, cx, by, hits=(), bones=None, scales=None, sway=2.0, enter='up', pose=None, sc=None, tintc=None, rot=0.0, hit_amp=-4.0,
           shadow_w=0):
    """One drawing, alive: pops in, breathes, sways its head, nods on the stressed words."""
    b = dict(bones or {})
    R = rig(name, b, (), scales)
    ent = step(f, 11)
    ang = dict(pose or {})
    if 'head' in b:
        ang['head'] = ang.get('head', 0) + sway * math.sin(2 * math.pi * f / 56) + sum(bump(f - h, hit_amp, 13) for h in hits)
    lay = R.pose(ang, None, sc)
    if tintc is not None:
        lay = tint(lay, tintc)
    ox = {'left': -300, 'right': 300}.get(enter, 0) * (1 - ent)
    oy = (160 if enter == 'up' else 0) * (1 - ent) - sum(bump(f - h, 10, 12) for h in hits)
    if shadow_w:
        shadow(img, cx + ox, by + 4, shadow_w, 0.35)
    put(img, lay, cx + ox, by + oy, (s, s * breathe(f, 56, 0.014)), rot=rot)
    return cx + ox, by + oy


