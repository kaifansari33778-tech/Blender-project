"""Shots. EXAMPLE: replace with the story's own shots (split long videos into shots_a, shots_b, shots_c).

@shot(number, index of the first word, caption y) ; f = frame in the shot, n = its length, C.h(i) = frame when word i starts.
Return (picture, extra zoom). Joint maps: python grid.py <name> draws a pixel grid over v3/<name>_rgba.png.
A bone = name: ((pivot x, y), ((centre x, y), radius x, radius y)). More patterns: ../../god_love/dzine/shots_a.py, _b, _c."""
import math
from engine import *
from shotreg import make
from helpers import room, figure

SHOTS, shot = make()

HERO = dict(bones={'head': ((760, 1250), ((760, 900), 420, 420))})


@shot(1, 0, 1500)
def s01(f, n, C):
    img = room('bg_place', f, n)
    figure(img, 'hero', f, 0.75, 540, 1960, hits=(C.h(1),), shadow_w=500, **HERO)
    fxl = FX()
    for i in range(5):
        fxl.leaf(f + 40 - i * 17, 150 + i * 190, -40, 1, 8, size=28, life=150, seed=i * 2.1)
    return fx_over(img, fxl.done()), 1.0
