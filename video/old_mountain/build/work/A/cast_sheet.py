"""old_mountain cast sheet (Artist A): every cast switch, the jupan readings, props, the Pass and the Room. -> sheets/cast_sheet.jpg"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2, mountain_cast as MC
from mountain_cast import D, Plane, HSPEC
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "sheets")
L = (-.35, -.45, .82); rd = (1, -.4)
BG = np.array([.34, .33, .4], np.float32)

def page(fn):
    p = Plane(); fn(p)
    return D.compose([(p, {})], base=np.ones((1920, 1080, 3), np.float32) * BG)

def label(img, items):
    im = (np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1].copy()
    for (x, y, s) in items:
        cv2.putText(im, s, (int(x), int(y)), cv2.FONT_HERSHEY_SIMPLEX, .8, (20, 20, 20), 4, cv2.LINE_AA)
        cv2.putText(im, s, (int(x), int(y)), cv2.FONT_HERSHEY_SIMPLEX, .8, (240, 240, 240), 2, cv2.LINE_AA)
    return im

def old_page(p):
    cells = [(270, 200), (810, 200), (270, 680), (810, 680), (270, 1160), (810, 1160), (270, 1640), (810, 1640)]
    S = [dict(cheeks="pink", health="well", clothes="outdoor", spec=HSPEC(eyes="closed", mouth="hum"), bundle=True, yaw=20),
         dict(cheeks="drained", health="shaken", clothes="outdoor", spec=HSPEC(eyes="open", mouth="flat", brows="sad"), yaw=-20),
         dict(cheeks="drained", health="weak", clothes="bed", spec=HSPEC(eyes="half", mouth="flat"), yaw=25),
         dict(cheeks="drained", health="frail", clothes="bed", spec=HSPEC(eyes="half", mouth="flat"), yaw=-25),
         dict(cheeks="returned", health="strong", clothes="bed", stains=3, spec=HSPEC(eyes="wide", mouth="grin"), yaw=15),
         dict(cheeks="returned", health="strong", age="later", clothes="later", spec=HSPEC(eyes="closed", mouth="smile"), yaw=-15),
         dict(cheeks="drained", health="weak", clothes="bed", spec=HSPEC(eyes="open", mouth="flat"), yaw=140),
         dict(cheeks="pink", health="well", clothes="bed", spec=HSPEC(eyes="open", mouth="flat"), yaw=0)]
    for (x, y), s in zip(cells, S):
        r = 95; s = dict(s)
        MC.old_man(p, x, y + 20, r, L=L, rd=rd, bottom=3.6, **s,
                   arms=[dict(sh="near", hand=(x + 1.2 * r, y + 3.4 * r), hr=32), dict(sh="far", hand=(x - 1.3 * r, y + 3.5 * r), hr=32, front=False)])

def folk_page(p):
    MC.boy(p, 200, 170, 90, yaw=-25, spec=HSPEC(brows="skeptic", mouth="smirk"), L=L, rd=rd, bottom=3.4, tilt=15,
           arms=[dict(sh="near", hand=(140, 470), hr=30), dict(sh="far", hand=(290, 480), hr=30, front=False)])
    MC.boy(p, 540, 200, 80, yaw=20, spec=HSPEC(eyes="wide", mouth="o"), L=L, rd=rd, legs="cross", tilt=-8)
    MC.boy(p, 880, 170, 90, yaw=-20, age="grown", spec=HSPEC(mouth="smile"), L=L, rd=rd, bottom=3.4)
    MC.son(p, 180, 700, 85, yaw=15, L=L, rd=rd, bottom=3.6, arms=[dict(sh="near", hand=(260, 980), hr=28), dict(sh="far", hand=(100, 990), hr=28, front=False)])
    MC.daughter_in_law(p, 450, 700, 82, yaw=-10, L=L, rd=rd, bottom=3.6, arms=[dict(sh="left", hand=(410, 970), hr=26), dict(sh="right", hand=(490, 970), hr=26)])
    MC.granddaughter(p, 690, 760, 66, yaw=-20, L=L, rd=rd, bottom=3.6)
    MC.villager("jige_farmer", p, 920, 700, 78, yaw=-20, spec=HSPEC(mouth="o", brows="raised"), L=L, rd=rd, bottom=3.6)
    MC.villager("grandma_a", p, 140, 1180, 72, yaw=20, L=L, rd=rd, bottom=3.4)
    MC.villager("grandma_b", p, 360, 1180, 72, yaw=-20, L=L, rd=rd, bottom=3.4)
    MC.villager("peddler", p, 590, 1180, 72, yaw=0, L=L, rd=rd, bottom=3.4)
    MC.villager("child_a", p, 790, 1220, 58, yaw=15, L=L, rd=rd, bottom=3.4)
    MC.villager("child_b", p, 960, 1220, 58, yaw=-15, L=L, rd=rd, bottom=3.4)
    MC.modern("diag_man", p, 140, 1600, 72, yaw=10, L=L, rd=rd, bottom=3.4, arms=[dict(sh="near", hand=(200, 1830), hr=24, wristband=True)])
    MC.modern("diag_woman", p, 380, 1600, 72, yaw=-10, L=L, rd=rd, bottom=3.4, arms=[dict(sh="near", hand=(330, 1830), hr=24, wristband=True)])
    MC.modern("layoff_woman", p, 620, 1560, 66, yaw=30, L=L, rd=rd, legs="sit_step", ground=1900, bottom=3.2)
    MC.modern("customer", p, 900, 1600, 72, yaw=115, L=L, rd=rd, bottom=3.4)

def jupan_page(p):
    R = [(0, 0), (3, 0), (2, 11), (2, 10), (6, 0), (9, 0), (12, 0), (12, 0, 12), (3, 10)]
    for i, rd_ in enumerate(R):
        x = 190 + (i % 3) * 350; y = 150 + (i // 3) * 270
        st = MC.jupan_state(*rd_[:2], second=rd_[2] if len(rd_) > 2 else 0)
        MC.jupan(p, x, y, 300, 0, L, rd, state=st, fallback=True)
    MC.jupan(p, 540, 980, 520, 0, L, rd, state=MC.jupan_state(3, 0), fallback=False)
    MC.quilt(p, 200, 1300, 320, 220, L=L, rd=rd)
    MC.mat(p, 540, 1300, 220, 380, L=L, rd=rd)
    MC.soban(p, 880, 1320, 260, L=L, rd=rd, steam=.8)
    MC.sandals_pair(p, 160, 1620, 160, L=L, rd=rd)
    MC.letter(p, 400, 1620, 180, 10, L=L, rd=rd)
    MC.box(p, 640, 1680, 220, L=L, rd=rd, stall=0.0)
    MC.box(p, 900, 1680, 220, L=L, rd=rd, stall=1.0)
    MC.quilt_lump(p, 540, 1880, 200, L=L, rd=rd, hand=(560, 1690))

def views():
    tiles = []
    P = MC.Pass()
    for n, tod in (("PATH_WALK", "afternoon_warm"), ("SLOPE_HIGH", "morning_gold"), ("STONE_REVERSE", "afternoon_shadow"),
                   ("FOOT_TOPDOWN", "afternoon_warm"), ("LANE_TRACK", "dusk_blue"), ("SUNRISE_PATH", "sunrise")):
        R = P.render(P.cam(n), tod); img = MC.light_pass(R["img"], R["L"], R["occl"])
        tiles.append((img, "%s %s" % (n, tod)))
    for n, tod in (("FLOOR_SIDE", "day_grey"), ("BED_TOPDOWN", "day_grey"), ("BOY_TIER", "tier3"), ("FAMILY_HIGH", "night_lamp"),
                   ("DOORSILL_LOW", "door_bright"), ("DOOR_HALF", "dark_cool")):
        Rm = MC.Room(); c = MC.Room.cam(n); R = Rm.render(c, tod, door=MC.Room.CAM_TOD.get(n, {}).get("door"))
        img = MC.light_pass(R["img"], R["L"], R["occl"]); tiles.append((img, "%s %s" % (n, tod)))
    pages = []
    for k in range(2):
        pg = np.zeros((1920, 1080, 3), np.uint8)
        for j in range(6):
            img, s = tiles[k * 6 + j]
            sm = cv2.resize((np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1], (360, 640), interpolation=cv2.INTER_AREA)
            x, y = (j % 3) * 360, (j // 3) * 640
            pg[y:y + 640, x:x + 360] = sm
            cv2.putText(pg, s, (x + 8, y + 26), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 2, cv2.LINE_AA)
        # third row: TOPDOWN_LOCK guide on the topdown tiles
        pages.append(pg)
    return pages

if __name__ == "__main__":
    a = label(page(old_page), [(30, 40, "well pink outdoor"), (570, 40, "shaken drained"), (30, 520, "weak bed"), (570, 520, "frail"),
                               (30, 1000, "strong returned st3"), (570, 1000, "later"), (30, 1480, "rear 3/4 yaw 140"), (570, 1480, "frontal yaw 0")])
    b = label(page(folk_page), [(20, 40, "boy"), (460, 40, "boy cross"), (800, 40, "grown"), (20, 560, "son / dil / girl / jige farmer"),
                                (20, 1050, "grandmas, peddler, children"), (20, 1470, "diag man / woman, layoff (sit_step), customer 115")])
    c = label(page(jupan_page), [(20, 40, "fallback: 0 | 3+0 | 2+11 / 2+10 | 6 | 9 | 12 | 12+12 | 3+10"), (20, 860, "two-rod (not used)"), (20, 1150, "props")])
    v = views()
    full = np.hstack([a, b, c] + v)
    cv2.imwrite(os.path.join(OUT, "cast_sheet.jpg"), full, [cv2.IMWRITE_JPEG_QUALITY, 88])
    small = cv2.resize(full, (full.shape[1] // 2, full.shape[0] // 2), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, "cast_sheet_small.jpg"), small, [cv2.IMWRITE_JPEG_QUALITY, 85])
    print("ok", full.shape)
