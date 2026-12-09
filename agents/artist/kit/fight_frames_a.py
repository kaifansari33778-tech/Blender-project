"""Fight and hook sample frames, set A: C1-C5, M1-M2, A1-A6 (Artist A, 2026-12-05). Brief: video/musashi/fight_frames_brief.md.
Run: python fight_frames_a.py [C1 C2 ... sheet]  (no argument = all). Output: agents/artist/work/musashi/fights/ (1080x1920 JPGs, a sample caption on each)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from musashi_fights_a import *
import musashi_grade as GR
G = GR.G
G.SHOT.update({
    "hook": dict(G.GOLD, gamma=1.04, sat=1.06, rays=.08, ray_side=-1, ao=.03),
    "sun": dict(G.BASE, sat=1.08, con=.12, rays=0, ao=.03),
    "flat": dict(G.BASE, sat=1.0, con=.0, rays=0, ao=.0, vig=.0, bot=0),
    "ochre": dict(G.DUST, sat=.92, rays=.06, ray_side=-1, ao=.03),
    "dusk_blue": dict(G.MORNING, gamma=1.0, sat=.9, rays=0, ao=.03, mood=(-.02, .0, .04)),
    "lantern": dict(G.LAMP, sat=.96, gamma=1.0, rays=0, ao=.03),
    "cold": dict(G.MORNING, gamma=1.06, sat=.9, rays=.06, ray_side=1, ao=.03),
    "hot": dict(G.DUSK, sat=1.04, rays=0, ao=.03, mood=(.05, -.02, -.04)),
})
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "musashi", "fights"); os.makedirs(OUT, exist_ok=True)

def frame(draw, sid, cap, hot=(), big=False):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); draw(c)
    if sid: GR.apply(buf, sid)
    if cap: caption(c, cap, hot=hot, big=big)
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)


def boy_bare(view, d, **k):
    sp = dict(MS.CAST["musashi_boy"](view, d, **k)); sp["arm"] = dict(sp["arm"], bare=True, short=True); return sp
M.CAST["boy_bare"] = boy_bare
def cord(c, pts, col="#f6f2ea", w=16):
    p = smooth(pts, False, k=.2); c.drawPath(p, strokep(INKB, w + 12)); c.drawPath(p, strokep(C(col), w)); c.drawPath(p, strokep(C("#cfc6b8"), w * .3))
# ---------------------------------------------------------------- C1: the boy, close and low, lit like a hero, tying back his sleeves; Arima a dark wall at the right edge
def C1(c):
    """low camera on the road: the horizon behind his knees, the ground curving away, the boy towering"""
    HZ = 1560
    MS._light((-0.8, -0.6))
    sky_gold(c, HZ, "#d9704a", "#f4b46a", "#ffe8b4")
    for (x_, y_, s_, sd) in ((860, 200, 1.4, 3), (200, 640, 1.0, 5), (760, 900, .8, 2)): cloud(c, x_, y_, s_, "#fff2d8", "#f0b48a", sd)
    glow(c, 60, HZ - 300, 760, "#fff4cc", 230); glow(c, 60, HZ - 300, 260, "#ffffff", 200)
    mountains(c, HZ - 20, "#c48a6a", seed=4, hgt=120)
    for (x_, s_, sd) in ((20, .3, 1), (760, .28, 3)): minka(c, x_, HZ + 4, 320, 170, s_, sd)
    gr = smooth([(-60, HZ + 60), (300, HZ - 6), (540, HZ - 16), (800, HZ - 6), (1140, HZ + 60), (1140, H + 40), (-60, H + 40)], k=.2)
    c.drawPath(gr, fillp(C("#b07c48"))); c.drawPath(poly([(500, HZ - 14), (600, HZ - 14), (W + 700, H), (-500, H)]), fillp(C("#dcae72")))
    texture(c, -40, HZ, W + 40, H, ["#c99a62", "#eac48c", "#b8844e"], n=120, seed=3, sz=(4, 30))
    for px in (70, 230): box(c, rect(px - 14, 560, px + 14, HZ + 40, 4), "#5a4434", INKB, 8)
    board(c, 30, 130, 270, 360)
    hx, hy, s = 350, 620, 2.3
    ar = lambda cc: actor(cc, "arima", 1180, 130, 2.3, view="34", face=-1, pose="hilt_tuck", stance="proud", expr="smug", hold=hilt_hold(), ground=False)
    c.save(); c.translate(-12, -4); tinted(c, ar, 0.0, "#ffc860"); c.restore()
    tinted(c, ar, .16, "#1c0e0a")
    glow(c, hx, hy + 260, 640, "#fff2c8", 110)
    old = doodle.strokep
    doodle.strokep = lambda col, w, *a, **k: old(skia.Color(0, 0, 0, 0) if (w == 13 and col == skia.Color(255, 255, 255, 70)) else col, w, *a, **k)
    boy = lambda cc: actor(cc, "boy_bare", hx, hy, s, view="34", face=1, pose="stick", stance="stand", expr="fierce", hold=wield("stick", -58, 560))
    rimmed(c, boy, rim="#fff4c0", dx=-14, dy=-10)
    doodle.strokep = old
    for sx, sgn in ((hx - 140, -1), (hx + 190, 1)):                                    # the tasuki loops round each shoulder (the cord crosses on his back)
        cord(c, [(sx - sgn * 60, hy + 205), (sx + sgn * 10, hy + 196), (sx + sgn * 62, hy + 250), (sx + sgn * 40, hy + 330), (sx - sgn * 20, hy + 352)], w=15)
    cord(c, [(hx - 80, hy + 212), (hx + 20, hy + 250), (hx + 120, hy + 214)], w=12)    # the front strand over the collar
    key_glow(c, hx - 30, hy, 300, "#fff0c0", 60)
    c.drawPath(smooth([(-40, H + 20), (-40, 1720), (160, 1770), (300, 1820), (420, H + 20)], k=.2), fillp(C("#2a160c")))
    grass_band(c, H + 10, "#2a160c", hmin=100, hmax=240, seed=8, x0=-40, x1=360)
    tag(c, "AGE 13", 640, 250, 64, rot=5)

# ---------------------------------------------------------------- C2: extreme close on the boy's eye; Arima small and far, laughing
def C2(c):
    road_side(c)
    ax, af = 800, 1150
    actor(c, "arima", ax, af, .9, at="feet", view="34", face=-1, pose="point", stance="proud", expr="laugh")
    ground_shadow(c, ax + 40, af, 120)
    name_tag(c, "ARIMA KIHEI", "PRO SWORDSMAN", 800, 470)
    hx, hy, s = 170, 540, 4.2
    c.saveLayer(None, None)
    rimmed(c, lambda cc: actor(cc, "musashi_boy", hx, hy, s, view="34", face=1, pose="stand", stance="stand", expr="narrow"), rim="#fff0b0", dx=-10, dy=-8)
    p = skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Color=C("#3a1c0a", 95))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, hy - 90), p); c.drawRect(skia.Rect.MakeLTRB(0, hy + 120, W, H), p)
    c.restore()
    glow(c, hx + 180, hy + 10, 220, "#fff2c0", 60)

# ---------------------------------------------------------------- C3: the boy in the air against a giant sun, stick cocked; Arima below
LEAP = (dict(K=(.75, .05), A=(.3, .5)), dict(K=(.25, .45), A=(-.4, .3)))       # in the air: the front knee up high, the back foot kicked up behind
LEAP_HIT = (dict(K=(.6, .3), A=(.35, .75)), dict(K=(.0, .55), A=(-.5, .55)))
def C3_draw(c, hit=False):
    def boy(cc):
        cc.save(); cc.translate(400, 560); cc.rotate(26 if hit else -6); cc.translate(-400, -560)
        actor(cc, "musashi_boy", 400, 360, 1.05, view="side", face=1, pose="leap_hit" if hit else "leap_back", stance="stand", legs=LEAP_HIT if hit else LEAP, expr="fierce", hold=stick_hold(60 if hit else -128, 400), ground=False); cc.restore()
    ar = lambda cc: actor(cc, "arima", 720, 900, 1.25, view="side", face=-1, pose="head_back" if hit else "half_draw", stance="stand", expr="hit_x" if hit else "stunned", head_rot=0, ground=False)
    return boy, ar
def C3(c):
    sun_sky(c)
    boy, ar = C3_draw(c)
    sil(c, ar, "#12040a", rim="#ffb04a", w=6)
    sil(c, boy, "#12040a", rim="#fff0a0", w=7)
    for k in range(3): c.drawPath(capsule(160 - k * 40, 300 + k * 70, 20 - k * 40, 360 + k * 70, 10), fillp(C("#fff2c0", 160)))
def C4(c, inv=False):
    c.clear(C("#000000") if inv else C("#d8141e"))
    boy0, ar = C3_draw(c, hit=True)
    tx, ty = 720 + 10, 900 - 110                                                         # Arima's crown
    dx, dy = tip_target(boy0, tx, ty)
    boy = lambda cc: (cc.save(), cc.translate(dx, dy), boy0(cc), cc.restore())
    if inv:
        c.drawPath(smooth([(300 + dx, 260 + dy), (600, 380), (tx + 20, ty - 10)], False), strokep(C("#ffffff"), 46))
        inverted_lines(c, ar); inverted_lines(c, boy)
    else:
        c.drawPath(smooth([(-40, 1170), (300, 1140), (700, 1160), (1120, 1130), (1120, H), (-40, H)], k=.1), fillp(C("#120406")))
        sil(c, ar, "#120406"); sil(c, boy, "#120406")
        impact_star(c, tx, ty, 260, col="#ffffff", core="#ffffff", rim="#ffffff")
def C4i(c): C4(c, inv=True)

# ---------------------------------------------------------------- C5: the boy over the dead samurai; his shadow on the wall is the grown Musashi
def C5(c):
    road_wall(c)
    grown = lambda cc: actor(cc, "musashi", 790, 560, 1.0, view="front", face=1, pose="two_up", stance="stand", expr="cool", hold=wield("katana", -70, 520), hold_b=wield("katana", -112, 400))
    cast_shadow(c, grown, skia.Matrix().setSkew(-.12, 0, 760, 1100), col="#22263a", a=205)
    title(c, "MIYAMOTO", 470, 330, 110); title(c, "MUSASHI", 470, 500, 140)
    hx, hy, s = 380, 660, 1.4
    ground_shadow(c, hx + 40, hy + 590 * s * 1.0, 170)
    rimmed(c, lambda cc: actor(cc, "musashi_boy", hx, hy, s, view="34", face=1, pose="shoulder_stick", stance="stand", expr="deadpan", hold=stick_hold(-140, 420)), rim="#ffd890", dx=-10, dy=-6)
    key_glow(c, hx, hy, 220, "#ffe8b0", 60)
    c.drawPath(oval(120, 1230, 260, 56), fillp(C("#c4101a"))); c.drawPath(oval(120, 1230, 260, 56), strokep(C("#6a0810"), 6))
    c.save(); c.translate(110, 1150); c.rotate(96)
    actor(c, "arima_bald", 0, 0, 1.1, view="34", face=1, pose="limp", stance="stand", expr="hit_x", ground=False)
    c.restore()
    blood_splash(c, 200, 1070, .6, ang=-30, seed=5)

# ---------------------------------------------------------------- M1: through a challenger's legs, Musashi small in the arch
def hakama_back(c, sgn, cx=540):
    """one hakama leg seen from behind and below, filling a side of the frame: pleats, a hem, the white tabi and the sandal's heel and straps"""
    X = lambda x: cx + sgn * x
    outer = [(X(600), -60), (X(640), 700), (X(680), 1470)]
    inner = [(X(30), 200), (X(150), 420), (X(240), 820), (X(290), 1150), (X(330), 1470)]
    hem = [(X(680), 1470), (X(590), 1500), (X(500), 1490), (X(410), 1505), (X(330), 1470)]
    leg = smooth(outer + hem[1:] + inner[::-1] + [(X(0), 120), (X(0), -60)], k=.08)
    c.drawPath(moved(leg, -sgn * 14, -6), fillp(C("#ffb07a")))                           # dusk rim on the inside edge
    c.drawPath(leg, fillp(C("#3a3f4a")))
    c.save(); c.clipPath(leg, doAntiAlias=True)
    c.drawPath(smooth([(X(470), -60), (X(520), 700), (X(600), 1520), (X(760), 1520), (X(760), -60)], k=.1), fillp(C("#24272f")))   # the outer side in shadow
    for k, (x0, x1) in enumerate(((200, 400), (300, 480), (400, 560))):                  # pleats: a dark fold with a lit edge
        hand_line(c, X(x0 * .5 + 40), 160, X(x1), 1480, C("#141822"), 10); hand_line(c, X(x0 * .5 + 52), 170, X(x1 + 14), 1480, C("#5c6270"), 4)
    c.restore(); c.drawPath(leg, strokep(INKB, 10))
    ax = X(470)
    c.drawPath(rect(ax - 62, 1490, ax + 62, 1600, 26), fillp(C("#e8e2d6"))); c.drawPath(rect(ax - 62, 1490, ax + 62, 1600, 26), strokep(INKB, 8))   # tabi ankle
    sole = oval(ax, 1640, 130, 46); c.drawPath(sole, fillp(C("#6a4a2c"))); c.drawPath(sole, strokep(INKB, 8))
    c.drawPath(oval(ax, 1626, 96, 30), fillp(C("#e8e2d6"))); c.drawPath(oval(ax, 1626, 96, 30), strokep(INKB, 6))                                  # the heel
    for d_ in (-1, 1): c.drawPath(smooth([(ax + d_ * 110, 1636), (ax + d_ * 70, 1590), (ax + d_ * 20, 1560)], False), strokep(C("#2a1a12"), 14))     # straps
def M1(c):
    field_dusk(c)
    dust(c, -100, 700, W + 200, 1250, n=50, col="#c8c4c8", a=90, seed=3)
    rimmed(c, lambda cc: actor(cc, "musashi_f", 540, 1100, .82, at="feet", view="34", face=1, pose="_hilt", stance="stand", expr="cool", hold=hilt_hold()), rim="#ffb07a", dx=0, dy=-6)
    ground_shadow(c, 560, 1120, 140)
    for sgn in (-1, 1): hakama_back(c, sgn)
    c.drawPath(smooth([(-40, -60), (W + 40, -60), (W + 40, 60), (540, 120), (-40, 60)], k=.2), fillp(C("#1a1f2b")))
    c.drawPath(poly([(420, -20), (660, -20), (630, 150), (450, 150)]), fillp(C("#3a4458"))); c.drawPath(poly([(420, -20), (660, -20), (630, 150), (450, 150)]), strokep(INKB, 8))   # the koshi-ita back plate
    blade_draw(c, 860, -60, 98, 420, "katana")
    dust(c, -100, 1300, W + 200, 1700, n=24, col="#c8c4c8", a=70, seed=8)
    counter_plate(c, 540, 230, 37, sc=.75)

# ---------------------------------------------------------------- M2: the foreground smear; topknot and sword fly
def M2(c):
    field_dusk(c)
    actor(c, "challenger", 850, 560, 1.4, view="34", face=-1, pose="head_back", stance="stand", expr="hit_x", opt=dict(cut=True), rot=-14)
    blood_splash(c, 880, 440, 1.0, ang=-50, seed=7)
    impact_star(c, 760, 470, 150)
    dust_burst(c, 820, 1140, 1.2)
    rimmed(c, lambda cc: actor(cc, "musashi_f", 260, 640, 1.6, view="side", face=1, pose="follow_low", stance="stand", expr="cool", hold=wield("bokken", 40, 520)), rim="#ffb88a", dx=10, dy=-6)
    smear(c, [(140, 420), (380, 360), (620, 430), (820, 620), (920, 860), (900, 1040)], w0=10, w1=150, col="#f2e6cc", edge="#8a6444")
    katana_spin(c, 600, 260, -30, 320)
    c.save(); c.translate(930, 300); c.rotate(30); c.drawPath(oval(0, 0, 50, 24), fillp(C("#14121a"))); c.drawPath(rect(-60, -10, -30, 10, 4), fillp(C("#f4efe2"))); c.restore()
    counter_plate(c, 540, 150, 38, sc=.8, flash=.8)

# ---------------------------------------------------------------- A1: the Yoshioka gate, Musashi from behind
def gate(c):
    MS._light((0.0, -1.0))
    vgrad(c, (0, 0, W, 900), "#3a3456", "#9a7a8a")
    c.drawRect(skia.Rect.MakeLTRB(330, 460, 750, 980), fillp(C("#ffb24a"))); glow(c, 540, 720, 380, "#ffcf7a", 160)
    for px in (230, 850): box(c, rect(px - 70, 160, px + 70, 1000, 6), "#4a2e24", INKB, 10); hand_line(c, px - 40, 200, px - 40, 980, C("#6a4232"), 8)
    box(c, poly([(-60, -20), (W + 60, -20), (W + 60, 120), (900, 170), (180, 170), (-60, 120)]), "#2a2430", INKB, 10)
    box(c, rect(100, 160, 980, 210, 4), "#3a2620", INKB, 8)
    box(c, rect(260, 240, 820, 420, 10), "#2a1a14", C("#c9a24a"), 10)
    f = font(F_JP, 120); w = f.measureText("吉岡"); c.drawString("吉岡", 540 - w / 2, 350, f, fillp(C("#f0d79a")))
    f = font(F_IMPACT, 40); w = f.measureText("YOSHIOKA SCHOOL"); c.drawString("YOSHIOKA SCHOOL", 540 - w / 2, 402, f, fillp(C("#f0d79a")))
    for k in range(4): box(c, rect(140 - k * 60, 980 + k * 60, 940 + k * 60, 1040 + k * 60, 4), "#6a5a52", INKB, 7)
    for lx in (120, 960):
        c.drawLine(lx, 210, lx, 520, strokep(INKB, 6)); glow(c, lx, 600, 200, "#ffb050", 170)
        c.drawPath(oval(lx, 600, 62, 86), fillp(C("#f8b04a"))); c.drawPath(oval(lx, 600, 62, 86), strokep(INKB, 8))
        for yy in (560, 600, 640): c.drawLine(lx - 56, yy, lx + 56, yy, strokep(C("#c86a2a"), 4))
        c.drawPath(rect(lx - 30, 506, lx + 30, 520, 4), fillp(INKB)); c.drawPath(rect(lx - 30, 682, lx + 30, 696, 4), fillp(INKB))
def A1(c):
    gate(c)
    for k, (x, n) in enumerate(((410, 0), (540, 1), (670, 2))):
        actor(c, "student", x, 980, .6, at="feet", view="front", face=1 if k else -1, pose="fold", stance="stand", expr="smug", opt=dict(n=n))
    for k, (x, n) in enumerate(((180, 3), (900, 4))):
        actor(c, "student", x, 1040, .66, at="feet", view="34", face=1 if x < 540 else -1, pose="fold", stance="stand", expr="smug", opt=dict(n=n))
    tag(c, "SWORD TEACHERS TO THE SHOGUN", 540, 466, 34, rot=0, fill="#2a1a14", ink="#f0d79a")
    rimmed(c, lambda cc: actor(cc, "musashi_f", 300, 980, 1.6, view="back", face=1, pose="_hilt", stance="stand", expr="cool", hold=hilt_hold()), rim="#ffb860", dx=0, dy=-10)

# ---------------------------------------------------------------- A2: straight down on the dojo; one long shadow from the door
def stud_top(c, x, y, s, look_up=False, seed=0):
    """a Yoshioka student seen from straight above: shoulders, folded arms in front, the shaved pate with its topknot, two hilts at the left hip; looking up toward the door"""
    r = random.Random(seed); c.save(); c.translate(x, y); c.rotate(r.uniform(-8, 8)); c.scale(s, s)
    for k, (L, a_) in enumerate(((150, 200), (110, 196))):                               # daisho hilts out past the left hip
        c.save(); c.translate(-70, 40 + k * 16); c.rotate(a_); c.drawPath(rect(0, -10, L, 10, 8), fillp(C("#1a1418"))); c.drawPath(rect(0, -10, L, 10, 8), strokep(INKB, 5))
        c.drawPath(oval(14, 0, 8, 20), fillp(C(GOLDY))); c.restore()
    sh = smooth([(-120, 20), (-100, -40), (0, -60), (100, -40), (120, 20), (90, 70), (0, 84), (-90, 70)], k=.18)
    c.drawPath(moved(sh, 6, 10), fillp(C("#000000", 70))); c.drawPath(sh, fillp(C(BROWN))); c.drawPath(sh, strokep(INKB, 8))
    c.drawPath(smooth([(-100, 10), (-60, -20), (60, -20), (100, 10)], False), strokep(C("#6a4c38"), 6))        # lit shoulder ridge
    arms = rect(-90, -96, 90, -40, 26); c.drawPath(arms, fillp(C(BROWN_H))); c.drawPath(arms, strokep(INKB, 7))   # folded arms in front
    for hx_ in (-40, 40): c.drawPath(oval(hx_, -60, 18, 13), fillp(C("#f2eee6"))); c.drawPath(oval(hx_, -60, 18, 13), strokep(INKB, 4))
    c.drawCircle(0, 0, 58, fillp(C("#e8e2d8") if look_up else C("#16121a"))); c.drawCircle(0, 0, 58, strokep(INKB, 8))
    if look_up:                                                                           # face tipped up to the door: the pate behind, the face toward the top
        c.drawPath(oval(0, 22, 54, 36), fillp(C("#cfc8bc"))); c.drawPath(smooth([(-56, 6), (0, 30), (56, 6), (50, 50), (0, 60), (-50, 50)], k=.2), fillp(C("#16121a")))
        c.drawCircle(-20, -22, 7, fillp(INKB)); c.drawCircle(20, -22, 7, fillp(INKB)); c.drawPath(oval(0, -6, 10, 6), fillp(INKB))
        c.drawPath(capsule(0, 40, 0, 84, 16), fillp(C("#16121a")))                      # the topknot lying back on the pate
    else:
        c.drawPath(oval(0, 0, 30, 40), fillp(C("#dcd6cc"))); c.drawPath(capsule(0, -10, 0, 40, 16), fillp(C("#16121a")))
    c.restore()
def mus_shadow(c, x0, y0, L, col="#140806", a=215):
    """Musashi's long shadow thrown from the door: feet at the door (x0, y0), head at y0 + L; mane spikes, two hilts at the hip, hakama flare"""
    k = L / 560; P = lambda x, y: (x0 + x * k, y0 + y * k)
    c.saveLayer(None, skia.Paint(Alphaf=a / 255)); F = fillp(C(col))
    for sx in (-1, 1): c.drawPath(smooth([P(sx * 10, 0), P(sx * 50, 0), P(sx * 70, 150), P(sx * 40, 160)], k=.1), F)          # the two legs from the feet at the door
    c.drawPath(smooth([P(-60, 140), P(60, 140), P(130, 300), P(-130, 300)], k=.12), F)                                   # hakama flare
    c.drawPath(smooth([P(-120, 290), P(120, 290), P(80, 360), P(100, 470), P(60, 490), P(-60, 490), P(-100, 470), P(-80, 360)], k=.15), F)   # body and wide shoulders
    for sx in (-1, 1): c.drawPath(capsule(*P(sx * 100, 460), *P(sx * 135, 320), 34 * k), F)                             # arms hanging
    c.restore()
    hd = [P(0, 530)]; r = 56 * k; pts = []
    for i in range(18):
        ang = math.radians(i * 20); rr = r * (1.45 if i % 2 == 0 and 3 < i < 16 else 1.0)
        pts.append((hd[0][0] + math.cos(ang) * rr, hd[0][1] + math.sin(ang) * rr))
    c.drawPath(smooth(pts, k=.1), fillp(C(col, a)))
    for (dx, dl) in ((0, 230), (14, 170)): c.drawPath(capsule(*P(90, 300 + dx), *P(90 + dl, 300 + dx - dl * .55), 14 * k), fillp(C(col, a)))   # hilts at the hip
def A2(c):
    MS._light((0.0, 1.0))
    boards(c, 0, 0, W, H, "#9a6a3e", "#6a4428", n=14, vertical=True, seed=4)
    texture(c, 0, 230, W, H, ["#a27246", "#8e603a", "#b07e4e"], n=160, seed=5, sz=(10, 40), flat=.2)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 220), fillp(C("#2a1a12")))
    for k in range(10): blade_draw(c, 60 + k * 100, 120, -90, 160, "bokken")
    c.drawRect(skia.Rect.MakeLTRB(380, 160, 700, 330), fillp(C("#fff2c8"))); glow(c, 540, 300, 380, "#ffe0a0", 170)
    c.drawPath(poly([(380, 330), (700, 330), (900, 1300), (180, 1300)]), fillp(C("#ffcf8a", 60)))
    mus_shadow(c, 540, 330, 620)
    sd = 0
    for row in range(7):
        for x in (95, 280, 800, 985):
            y = 470 + row * 215 + (40 if x in (280, 985) else 0)
            stud_top(c, x, y, .72, look_up=True, seed=sd); sd += 1

# ---------------------------------------------------------------- A3: ECU: steel against wood
def wrap_grip(c, x, y, ang, s=1.0, glove="#f4f1ea", flip=False):
    """a glove wrapped round a hilt (centre x, y; ang = the hilt's axis toward the blade): four curled fingers as rolls across the far side, the thumb over the top, one contour"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, -s if flip else s)
    G = C(glove); D = C("#c9c3d2")
    palm = smooth([(-70, -40), (60, -46), (74, -10), (70, 40), (-60, 46), (-80, 6)], k=.18)
    rolls = [rect(-64 + k * 34, 4, -64 + k * 34 + 36, 62, 16) for k in range(4)]
    thumb = smooth([(30, -40), (96, -36), (118, -14), (100, 2), (40, -6)], k=.2)
    sh = skia.Path(palm)
    for r_ in rolls: sh = skia.Op(sh, r_, skia.PathOp.kUnion_PathOp)
    sh = skia.Op(sh, thumb, skia.PathOp.kUnion_PathOp)
    c.drawPath(moved(sh, 4, 8), fillp(C("#000000", 70))); c.drawPath(sh, fillp(G))
    c.drawPath(smooth([(-70, 20), (60, 20), (70, 40), (-60, 46)], k=.2), fillp(D))      # one shadow shape under the knuckles
    for k in range(1, 4): c.drawLine(-64 + k * 34, 18, -64 + k * 34, 58, strokep(INKB, 5))
    c.drawPath(smooth([(36, -10), (96, -16)], False), strokep(INKB, 5))
    c.drawPath(sh, strokep(INKB, 9)); c.restore()
def A3(c):
    MS._light((-0.6, -0.8))
    vgrad(c, (0, 0, W, 1000), "#b8cad8", "#e6ece6"); vgrad(c, (0, 1000, W, H), "#b4b08a", "#8a8a64")
    B = 22
    c.drawPath(smooth([(-60, 1010), (200, 960), (420, 990), (700, 950), (1140, 990), (1140, 1060), (-60, 1060)], k=.2), fillp(C("#8ea0b2"), blur=B))      # far hills
    roof = poly([(560, 880), (640, 820), (900, 820), (980, 880), (940, 870), (910, 900), (630, 900), (600, 870)]); c.drawPath(roof, fillp(C("#3a4658"), blur=B))   # the far temple
    c.drawRect(skia.Rect.MakeLTRB(640, 900, 900, 990), fillp(C("#7a8696"), blur=B)); c.drawPath(poly([(700, 820), (770, 770), (840, 820)]), fillp(C("#4c5a6c"), blur=B))
    for k in range(6): c.drawRect(skia.Rect.MakeLTRB(660 + k * 44, 905, 672 + k * 44, 990), fillp(C("#5a6676"), blur=B))
    r = random.Random(4)
    for k in range(120):
        x = r.uniform(-40, W + 40); y = r.uniform(1000, H); c.drawPath(capsule(x, y, x + r.uniform(-40, 40), y - r.uniform(100, 360), r.uniform(8, 18)), fillp(C(r.choice(["#b8ac80", "#9c9870", "#d4c89a", "#8a8458"]), 200), blur=12))
    glow(c, 260, 300, 520, "#ffffff", 130)
    def hilt(ang, tip, L, kind, sleeve, sleeve_col, flip):
        d = (math.cos(math.radians(ang)), math.sin(math.radians(ang))); g = (tip[0] - d[0] * L * 2.0, tip[1] - d[1] * L * 2.0)
        q = lambda t, n: (g[0] - d[0] * t - d[1] * n, g[1] - d[1] * t + d[0] * n)
        sl = poly([q(150, -90), q(150, 100), q(800, 200), q(800, -200)]); c.drawPath(sl, fillp(C(sleeve_col))); c.drawPath(sl, strokep(INKB, 10))
        c.drawPath(poly([q(150, 20), q(800, 60), q(800, 200), q(150, 100)]), fillp(C(shade_of(sleeve_col, .6) if False else "#000000", 60)))
        blade_draw(c, g[0], g[1], ang, L, kind, s=2.0, grip=170)
        wrap_grip(c, *q(65, 0), ang, 1.4, flip=flip)
    hilt(100, (566, 684), 280, "katana", None, "#14121a", False)                          # Seijuro: black sleeve, gold guard, silk-wrapped grip
    hilt(-55, (522, 712), 250, "bokken", None, INDIGO, True)                              # Musashi: indigo sleeve, plain oak
    glow(c, 545, 700, 120, "#ffffff", 220); impact_star(c, 545, 700, 60, n=8)

# ---------------------------------------------------------------- A4: the frozen moment after the strike
def A4(c):
    field_morning(c)
    actor(c, "seijuro", 300, 560, 1.2, view="34", face=1, pose="empty_up", stance="stand", expr="stunned")
    katana_spin(c, 480, 300, -60, 300)
    rimmed(c, lambda cc: actor(cc, "musashi_f", 760, 640, 1.7, view="back", face=1, pose="strike", stance="stand", expr="cool", hold=wield("bokken", 30, 520)), rim="#ffffff", dx=-10, dy=-6)
    c.drawPath(smooth([(360, 700), (520, 560), (760, 560), (980, 720)], False), strokep(C("#ffffff", 230), 26))
    grass_band(c, 1220, "#b8a070", hmin=120, hmax=260, seed=5)
    grass_band(c, 1260, "#9a8458", hmin=90, hmax=200, seed=9)

# ---------------------------------------------------------------- A5: the brother, huge; the long hall
def long_hall(c, sky=True):
    MS._light((0.6, -0.8))
    vgrad(c, (0, 0, W, 1100), "#5a0e10", "#e0602a")
    vp = (980, 1060)
    c.drawPath(poly([(-40, 1100), (W + 40, 1060), (W + 40, H), (-40, H)]), fillp(C("#6a3a22")))
    for k in range(16): hand_line(c, vp[0], vp[1], -40 + k * 160 - 600, H, C("#4a2414"), 5)
    c.drawPath(poly([(-40, -40), (W + 40, -40), (W + 40, 860), (vp[0], 900), (-40, 120)]), fillp(C("#2a0a08")))
    for k, x in enumerate((60, 330, 520, 660, 760, 830, 880)):
        t = (x - 60) / 920; w = 120 * (1 - t * .85); y0 = 120 + (900 - 120) * t; y1 = H + 100 - (H + 100 - 1080) * t
        box(c, rect(x - w / 2, y0, x + w / 2, y1, 4), "#d0301e", INKB, 8 * (1 - t * .6))
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y0, x - w / 6, y1), fillp(C("#7a1410", 140)))
def A5(c):
    long_hall(c)
    actor(c, "denshichiro", 620, 520, 2.2, view="34", face=-1, pose="swing_top", stance="stand", expr="roar", hold=wield("bokken", -96, 1500))
    rimmed(c, lambda cc: actor(cc, "musashi_f", 230, 1020, 1.2, view="back", face=1, pose="sword_low", stance="stand", expr="cool", hold=wield("bokken", 40, 420)), rim="#ffa060", dx=8, dy=-8)

# ---------------------------------------------------------------- A6: tilted, inside his reach
def A6(c):
    c.save(); c.translate(540, 760); c.rotate(-8); c.scale(1.08, 1.08); c.translate(-540, -760)
    long_hall(c)
    speed_lines(c, 640, 600, r0=300, n=40, col="#ffe0b0", a=150)
    actor(c, "denshichiro", 720, 470, 2.0, view="34", face=-1, pose="head_back", stance="stand", expr="hit_x", rot=-10)
    blade_draw(c, 560, 640, 196, 1100, "bokken", blur=True)
    rimmed(c, lambda cc: actor(cc, "musashi_f", 330, 780, 2.0, view="side", face=1, pose="uppercut", stance="stand", expr="grit", hold=wield("bokken", -60, 460)), rim="#ffc070", dx=-8, dy=-8)
    impact_star(c, 600, 380, 170); blood_splash(c, 820, 300, 1.3, ang=-40, seed=3)
    c.restore()

FR = {"C1": (C1, "hook", ["HE", "WAS", "13", "YEARS", "OLD"], ["13"]),
      "C2": (C2, "hook", ["WHEN", "HE", "KILLED", "A", "GROWN", "SAMURAI"], ["KILLED"]),
      "C3": (C3, "sun", ["WITH", "A", "STICK"], ["STICK"]),
      "C4": (C4, None, ["STICK"], ["STICK"]),
      "C4i": (C4i, None, ["STICK"], ["STICK"]),
      "C5": (C5, "ochre", ["MIYAMOTO", "MUSASHI"], []),
      "M1": (M1, "dusk_blue", ["OVER", "60", "DUELS"], ["60"]),
      "M2": (M2, "dusk_blue", ["TO", "THE", "DEATH"], ["DEATH"]),
      "A1": (A1, "lantern", ["NEXT,", "HE", "WENT", "AFTER", "THE", "BIGGEST"], ["BIGGEST"]),
      "A2": (A2, "lantern", ["SWORD", "SCHOOL", "IN", "KYOTO"], ["KYOTO"]),
      "A3": (A3, "cold", ["HE", "BEAT", "THEIR"], []),
      "A4": (A4, "cold", ["HE", "BEAT", "THEIR", "MASTER"], ["MASTER"]),
      "A5": (A5, "hot", ["THEN", "THE", "MASTER'S"], []),
      "A6": (A6, "hot", ["THEN", "THE", "MASTER'S", "BROTHER"], ["BROTHER"])}
def sheet(names):
    ims = [cv2.imread(os.path.join(OUT, n + ".jpg")) for n in names]; ims = [i for i in ims if i is not None]
    tw, th = 360, 640; cols = 7; rows = (len(ims) + cols - 1) // cols
    S_ = np.full((rows * (th + 50) + 20, cols * (tw + 16) + 16, 3), 24, np.uint8)
    for k, (n, im) in enumerate(zip(names, ims)):
        x = 16 + (k % cols) * (tw + 16); y = 20 + (k // cols) * (th + 50); S_[y + 30:y + 30 + th, x:x + tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.putText(S_, n, (x, y + 22), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, "sheet_hook_kyoto.jpg"), S_, [cv2.IMWRITE_JPEG_QUALITY, 92])
if __name__ == "__main__":
    args = sys.argv[1:] or list(FR) + ["sheet"]
    for a in args:
        if a == "sheet": sheet([n for n in FR]); print("sheet"); continue
        fn, sid, cap, hot = FR[a][:4]; big = FR[a][4] if len(FR[a]) > 4 else False
        cv2.imwrite(os.path.join(OUT, a + ".jpg"), frame(fn, sid, cap, hot, big), [cv2.IMWRITE_JPEG_QUALITY, 93]); print(a)
