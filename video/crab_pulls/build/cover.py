"""crab_pulls Shorts cover, 1080x1920: the blue hero crab climbing over the rim (front right), the rust puller behind and
bigger, its claw clamped on his rear leg, flat stare. Title low, plain heavy text, PULL in one loud colour. Bottom-left clear."""
import os, sys, math
import numpy as np, cv2, skia
sys.path.insert(0, os.path.dirname(__file__))
import shots_A as S
import cast_A as A
from cast_A import K, D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit, INK, W, H

OUT = os.path.join(os.path.dirname(__file__), "..", "cover.png")
SUN = S.S1_SUN

def cover_base():
    sk, fa, se, pr = S.s1_world(dawn=False)
    img = D.compose([(sk, {}), (fa, dict(blur=2.4, haze=.45, haze_col="#f2c4a2", desat=.15)),
                     (se, dict(blur=1.6, haze=A.haze_ramp(S.S1_HOR), haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=2.2, haze=.15, haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

def picture():
    base, info = cover_base()
    cam = K.Cam((1.5, -2.2, 7.4), (0, .3, 0), f=1640, cx=650, cy=940)
    RR, HH, ang = 1.5, 2.55, math.radians(108)
    C = v3(-RR * math.cos(ang), -.42, -RR * math.sin(ang))
    bp = Plane(); bp.ink_k = 1.3
    top, bot = A.bucket_low(bp, cam, C, RR, HH, sun_side=-1)
    S.s38_bucket_detail(bp, cam, C, top)
    # the hero: stepping over the rim toward us, front legs down the outside, eyes determined (brows down, looking up-left: out)
    ey = unit((0, 1, .8)); ex = (1, 0, 0)
    legs = [(1.35, -1.6, 1.0), (1.75, -1.25, .45), (1.7, -.1, -.55), (1.1, .05, -1.05), (-1.35, -1.65, .95), (-2.0, -2.3, .35), (-1.85, -.1, -.6), (-1.2, .1, -1.15)]
    claws = dict(R=dict(hand=(.8, -.55, 1.0), dir=(-.1, -.7, .7), open=18, k=1.05), L=dict(hand=(-.8, -.5, 1.0), dir=(.1, -.7, .7), open=16, k=1.0))
    hero = A.CrabA((0, .12, .4), ex=ex, ey=ey, ez=None, s=1.0, look="hero", seed=3, legs=legs, claws=claws,
                   eyes=dict(look=(.25, -.65), lid=.16, tilt=26, size=1.5, stalk=(0, 1.1)))
    hp = Plane(); hp.ink_k = 1.3
    hero.paint(hp, cam, (-.35, -.2, .9), sun=(-30, 6, -40), ink=11, detail=1.0, shadow_plane=False)
    ch = hero.joints[5]; Tg = (np.asarray(ch[1]) + np.asarray(ch[2])) / 2
    Pt = cam.pt(Tg)
    # the puller: its own camera (behind him, upper left, bigger), rising out of the bucket; its claw reaches the hero's leg
    pc = K.Cam((0, -1.2, 7.0), (0, 0, 0), f=2200, cx=455, cy=790)
    O = v3(0, 0, 0); s = 1.0
    pex = unit((1, 0, -.15)); pey = unit((0, 1, .2)); pez = unit(np.cross(pex, pey))
    dray = unit(pc.fwd + (Pt[0] - pc.cx) / pc.f * pc.r - (Pt[1] - pc.cy) / pc.f * pc.u)
    T = pc.e + dray * (pc.depth(O) - .6)
    k = 1.25
    d = unit(T - (O + s * .6 * pex))
    H0 = T - d * .78 * s * k
    loc = lambda P: tuple(((np.asarray(P) - O) @ pex / s, (np.asarray(P) - O) @ pey / s, (np.asarray(P) - O) @ pez / s))
    plegs = [(x * .42, -.5, z * .7 - .2) for x, _, z in K.Crab.default_legs(spread=.6)]
    puller = A.CrabA(tuple(O), ex=tuple(pex), ey=tuple(pey), ez=None, s=s, look="puller", seed=8, legs=plegs,
                     claws=dict(R=dict(hand=loc(H0), dir=tuple(np.array([d @ pex, d @ pey, d @ pez])), open=4, k=k, stretch=True, bow=.5),
                                L=dict(hand=(-.75, .05, .95), dir=(.45, .25, .75), open=8, k=1.1)),
                     eyes=dict(look=(.6, .25), lid=.58, tilt=0, size=1.3, stalk=(0, .5)))
    pp = Plane(); pp.ink_k = 1.3
    puller.paint(pp, pc, (-.35, -.2, .9), sun=(-30, 6, -40), ink=11, detail=1.0, shadow_plane=False)
    cam_ = cam; cam = pc
    # the puller's grip goes OVER the hero's leg: a second copy of the puller, cut to the claw near the leg
    g = puller.claw_geo("R")
    Pf = cam.pt(g["fix"][4])
    cm = np.zeros((H, W), np.float32)
    cv2.circle(cm, (int(Pf[0]), int(Pf[1])), int(cam.rad(T, .34)), 1.0, -1, cv2.LINE_AA)
    cm = cv2.GaussianBlur(cm, (0, 0), 3)
    front = Plane(); front.rgb[:] = pp.rgb * cm[..., None]; front.a[:] = pp.a * cm
    # the pull: speed lines along the pull (down and left) beside the claw, strain ticks at the hero's hip
    gd = puller.claw_geo("R"); Pa = np.array(cam.pt(gd["H0"])); Pb = np.array(Pt)
    v = Pb - Pa; v = v / (np.linalg.norm(v) + 1e-9); n = np.array([-v[1], v[0]])
    ml = Plane()
    for k_, off in enumerate((-70, -25, 25, 70)):
        q0 = Pb + n * off + v * 40; q1 = q0 + v * (150 - 30 * abs(k_ - 1.5))
        ml.stroke([tuple(q0), tuple(q1)], 3, 11, "#fff4dc", alpha=.95, taper=(.1, 1.0))
        ml.stroke([tuple(q0 + 3), tuple(q1 + 3)], 3, 11, "#2a1420", alpha=.5, taper=(.1, 1.0))
    hb = np.array(cam_.pt(hero.W((-.9, .1, -.2))))
    for a_ in (-.6, 0, .6):
        d_ = np.array([math.cos(a_ + 3.6), math.sin(a_ + 3.6)])
        ml.stroke([tuple(hb + d_ * 40), tuple(hb + d_ * 85)], 7, 4, "#2a1420", taper=(0, .3))
    # pressure: the hero's leg dented, a strain mark
    D.silhouette_rim(hp, (-1, .1), "#fff0c8", width=9, k=.75)
    D.silhouette_rim(pp, (-1, .1), "#fff0c8", width=10, k=.75)
    D.silhouette_rim(bp, (-1, -.2), "#ffe4b0", width=7, k=.45)
    # the puller sits inside: the bucket's front wall covers it below the rim
    img = D.compose([(pp, {}), (bp, dict(blur=.3)), (hp, {}), (front, {}), (ml, {})], base=base)
    occ = np.clip(bp.a + hp.a + pp.a + info["fa"].a, 0, 1)
    img = A.finish(img, "cover", SUN, occ=occ, sky=info["sky"], hor=S.S1_HOR, haze_y=S.S1_HOR)
    global hero_pt, pull_pt
    hero_pt = cam_.pt(hero.O); pull_pt = pc.pt(puller.O)
    return img, Pt

def title(img):
    surf = skia.Surface(W, H)
    c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile("C:/Windows/Fonts/ariblk.ttf")
    lines = [("WHY THEY", 112, "#ffffff"), ("PULL", 236, "#ffd21a"), ("YOU DOWN", 112, "#ffffff")]
    y = 1380; right = 1030
    for txt, size, col in lines:
        f = skia.Font(tf, size); w = f.measureText(txt)
        x = right - w
        y += size * .82
        blob = skia.TextBlob.MakeFromString(txt, f)
        sh = skia.Paint(AntiAlias=True, Color=skia.Color(20, 8, 16, 150), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
        c.drawTextBlob(blob, x + 8, y + 12, sh)
        st = skia.Paint(AntiAlias=True, Color=skia.Color(30, 14, 24), Style=skia.Paint.kStroke_Style, StrokeWidth=size * .11, StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, x, y, st)
        c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
        y += size * .2
    t = surf.makeImageSnapshot().toarray().astype(np.float32) / 255.0   # BGRA premultiplied
    rgb = t[..., [2, 1, 0]]; a = t[..., 3:4]
    return img * (1 - a) + rgb

if __name__ == "__main__":
    img, Pt = picture()
    img = title(np.clip(img, 0, 1))
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    cv2.imwrite(OUT, out[..., ::-1])
    cv2.imwrite(os.path.join(os.path.dirname(OUT), "work", "A", "cover_thumb.png"), cv2.resize(out[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", Pt, "hero", hero_pt, "puller", pull_pt)
