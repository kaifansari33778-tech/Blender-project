"""band check for the moving montage sprites: every frame's hero / kid heads (and 46's roll) at the shot's camera scale"""
import sys, math
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build")
import shots_C as S
SC = {42: 1.053, 43: 1.044, 44: 1.082, 46: 1.089}
bad = []
for shot, (f0, f1) in {42: (4009, 4072), 43: (4072, 4125), 44: (4125, 4222)}.items():
    for f in range(f0, f1):
        for x, y, r in S.hero_head(shot, f):
            y2, r2 = 760 + (y - 760) * SC[shot], r * SC[shot]
            if y2 + r2 > 1290 and y2 - r2 < 1440 and -r2 < x < 1080 + r2: bad.append((shot, f, round(y2), round(r2)))
for f in range(4308, 4414):
    stt, x, y, rot = S.roll46(f); r = S.HERO_R[46]
    hy = y - 1.5 * r * math.cos(math.radians(rot))
    y2, r2 = 760 + (hy - 760) * SC[46], r * SC[46]
    if y2 + r2 > 1290 and y2 - r2 < 1440: bad.append((46, f, round(y2)))
print("hero heads in band:", bad[:20], len(bad))
# hands of the sprites (relative to the pivot, before the turn)
HANDS = {"star0": [(-2.2, -1.8), (2.2, -1.8)], "star1": [(-2.2, .2), (2.2, .2)], "tuck0": [(-.6, .7), (.6, .7)], "tuck1": [(-1.7, -2.0), (.6, .7)],
         "loud0": [(-.6, .7), (.6, .7)], "loud1": [(-1.7, -2.0), (.6, .7)], "kid0": [(-2.0, -1.7), (2.0, -1.7)], "kid1": [(-2.0, .1), (2.0, .1)]}
bad = []
for shot, (f0, f1) in {42: (4009, 4072), 43: (4072, 4125), 44: (4125, 4222)}.items():
    for f in range(f0, f1):
        for B, stt, x, y, sc, rot in S.hero_at(shot, f):
            r = S.HERO_R[shot] if stt[:3] != "kid" else 78
            ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            for hx, hy in HANDS[stt]:
                ox, oy = hx * r, hy * r; X = x + sc * (ca * ox - sa * oy); Y = y + sc * (sa * ox + ca * oy)
                y2, r2 = 760 + (Y - 760) * SC[shot], .3 * r * sc * SC[shot]
                if y2 + r2 > 1290 and y2 - r2 < 1440 and -r2 < X < 1080 + r2: bad.append((shot, f, stt, round(X), round(y2)))
print("hero hands in band:", bad[:12], len(bad))
