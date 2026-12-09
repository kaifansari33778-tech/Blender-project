"""Mouse Jar, batch B (shots 20-43): the new drawings on top of the shared kit mousejar.py (imported, never edited).

What is here:
  poses      extra rat poses added to MJ.POSES at import (tails curled in so a big rat is not cut by the frame edge):
             sit_c, sit_up_c (sitting, head up), stand_c, stand_wob, stand_buckle, back_c (on his back), back_b (belly up a breath), jump_c,
             slide_c, heap_c, sleep_c (curled, head on a grain)
  exprs      drowsy, strained, stunned_up, sleep_smile, desperate, defeated, pleased, mouthfull
  sizes      fat_b (the fat rat breathing in)
  hud        hud(c, day=None, jump=None, p=1, jp=1) - the DAY plate and the JUMP tag (EASY green, NORMAL amber, HARD orange, IMPOSSIBLE grey-red)
  glass      glass_wall(c, ...) a jar wall seen close from outside, level_mark(c, x, y, txt, w), glass_front(c) highlights over everything
  places     calendar_pages(c, ...), tomorrow_calendar, year_calendar, page_falling, rice_bank (rice cut against the glass), jar_bottom_top (bare
             glass bottom from above), lid_dusty, paw_prints, cubicle_top, growth_pillar, alarm_clock, tomorrow_notes, room_in_jar, sunrise_circle
  animals    rat_top (a rat seen from straight above, sniffing or looking up), paws_top (two front paws on glass from above), paws_front
             (paws pressed on glass seen through it: grip / slip), rat_pressed (the rat's belly against the glass, front, sliding)
Animals as animals: four legs, real rat paws (four fingers and a thumb stub, small claws), never human hands."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia
import doodle as D
from doodle import C, fillp, strokep, poly, smooth, oval, rect, moved, turned, minus, union, ink_line, Group, INK
from places import vgrad, glow, beam, hand_line
import mousejar as MJ
from mousejar import hexmix, ell, taper, rice_grain, PINK, PINK_D, NOSE, RICE, RICE_D, FUR

W, H = 1080, 1920

# ============================================================ poses: the shared ones with the tail curled in close to the body
def _with(base, **kw): p = dict(MJ.POSES[base]); p.update(kw); return p
CURL_SIT = [(-60, -20), (-120, -8), (-150, 20), (-110, 44), (-30, 44), (40, 30)]
CURL_STAND = [(-118, -70), (-176, -40), (-196, 0), (-150, 26), (-60, 30), (10, 22)]
MJ.POSES.update({
    "sit_c": _with("sit", tail=CURL_SIT),
    "sit_up_c": _with("sit", head=(24, -258, -24), tail=CURL_SIT),                   # sitting, head tipped back: looking up
    "sit_eat_c": _with("sit_eat", tail=CURL_SIT),
    "stand_c": _with("stand", tail=CURL_STAND),
    "stand_wob": _with("stand", tail=CURL_STAND, front=([(78, -64), (100, -30), (108, -2)], [(100, -64), (122, -32), (130, -2)]),
                       hind=([(-70, -70), (-92, -30), (-90, -4), (-40, -2)], [(-50, -70), (-56, -30), (-48, -4), (0, -2)]), body=(0, -74, 1, 1, -2)),
    "stand_buckle": _with("stand", tail=CURL_STAND, body=(4, -62, 1.02, .98, 8), head=(150, -66, 22),
                          front=([(78, -52), (110, -26), (96, -2)], [(100, -54), (124, -26), (132, -2)])),       # the near front leg folds under him
    "back_c": _with("laugh_back", head=(152, -50, -20), tail=[(-118, -50), (-176, -20), (-200, 16), (-150, 34), (-60, 30)],
                    front=([(80, -90), (104, -132), (96, -160)], [(98, -90), (128, -134), (126, -166)]),
                    hind=([(-70, -90), (-86, -136), (-66, -170), (-40, -176)], [(-50, -90), (-44, -140), (-20, -172), (4, -176)])),
    "jump_c": _with("jump", tail=[(-126, -76), (-200, -40), (-250, 0), (-240, 50), (-200, 80)]),
    "slide_c": _with("slide", tail=[(-118, -76), (-170, -30), (-190, 20), (-160, 70), (-110, 90)]),
    "heap_c": _with("collapse", tail=[(-126, -30), (-180, -10), (-200, 20), (-150, 36), (-60, 34)]),
    "sleep_c": _with("sleep", head=(90, -56, 10)),
    "stand_tall": _with("stand", body=(0, -170, 1, 1, -4), head=(160, -186, 14), tail=[(-118, -170), (-180, -130), (-200, -80), (-160, -40), (-90, -30)],
                        front=([(78, -140), (90, -70), (98, -2)], [(100, -140), (114, -70), (124, -2)]),
                        hind=([(-70, -150), (-84, -80), (-80, -4), (-30, -2)], [(-50, -150), (-60, -80), (-56, -4), (-8, -2)])),
    "stand_tall_w": _with("stand", body=(-4, -166, 1, 1, -2), head=(156, -180, 18), tail=[(-118, -166), (-180, -126), (-200, -76), (-160, -36), (-90, -26)],
                          front=([(78, -136), (104, -70), (92, -2)], [(100, -136), (128, -70), (134, -2)]),
                          hind=([(-70, -146), (-100, -80), (-90, -4), (-40, -2)], [(-50, -146), (-40, -80), (-48, -4), (0, -2)])),
    "stand_tall_b": _with("stand", body=(8, -132, 1.02, .98, 14), head=(160, -112, 30), tail=[(-118, -150), (-180, -110), (-200, -60), (-160, -24), (-90, -16)],
                          front=([(80, -100), (124, -60), (100, -2)], [(100, -110), (130, -60), (150, -2)]),
                          hind=([(-70, -150), (-84, -80), (-80, -4), (-30, -2)], [(-50, -150), (-60, -80), (-56, -4), (-8, -2)])),
    "back_ball": _with("laugh_back", body=(0, -78, .96, 1.3, 0), head=(150, -40, -10), tail=[(-112, -40), (-170, -14), (-196, 20), (-150, 36), (-60, 32)],
                       front=([(40, -150), (52, -196), (44, -226)], [(64, -146), (84, -192), (82, -222)]),
                       hind=([(-74, -120), (-96, -170), (-84, -206), (-60, -214)], [(-52, -130), (-56, -180), (-36, -212), (-12, -216)])),
    "jump_b": _with("jump", rot=-34, head=(160, -96, -2), tail=[(-126, -76), (-200, -50), (-250, -10), (-240, 40), (-200, 70)]),
})
MJ.POSES.update({
    # 23 (Critic MF): the fat rat lying on his side, belly bulging toward us, the little legs sticking out of it; no legs in the air
    "side_lie": _with("lounge", body=(0, -80, 1.16, 1.1, -6), head=(172, -52, -4), front=([(92, -100), (142, -110), (178, -96)], [(100, -92), (136, -84), (158, -70)]),
                      hind=([(-56, -110), (-14, -134), (34, -144), (64, -134)], [(-36, -102), (6, -124), (46, -130), (76, -120)]),
                      tail=[(-118, -60), (-190, -30), (-250, -14), (-320, -24)]),
    # 28 / 31 wind-up: tucked, haunches up, head low, front paws under the chin - a spring, never lying flat
    "crouch_t": _with("stand", body=(0, -96, 1.0, .9, 16), head=(146, -52, 26), front=([(74, -56), (92, -26), (100, -2)], [(92, -56), (110, -26), (118, -2)]),
                      hind=([(-70, -112), (-104, -62), (-74, -8), (-32, -2)], [(-50, -112), (-80, -58), (-50, -8), (-10, -2)]),
                      tail=[(-118, -112), (-190, -126), (-250, -110), (-300, -80)]),
})
MJ.EXPRS.update({
    "drowsy": ("half", "flat", "m"), "strained": ("dot", "sad", "grit"), "stunned_up": ("up", "up", "o"), "sleep_smile": ("closed", "up", "smile"),
    "desperate": ("wide", "sad", "wobble"), "defeated": ("half", "sad", "frown"), "pleased": ("happy", "up", "smile"), "mouthfull": ("dot", "up", "chew_b"),
    "talkfull": ("dot", "up", "a"), "mouthfull_a": ("dot", "up", "chew"), "drowsy_shut": ("closed", "flat", "m"),
    "strained_shut": ("closed", "sad", "grit"),
})
MJ.SIZE["fat_b"] = dict(MJ.SIZE["fat"], ry=90, belly=48)

def head_pt(x, y, s, face, pose, size="fat", rot=0.0):
    """where the rat's head centre lands on screen for rat(c, x, y, s, face, pose, ...) (for cheeks, sweat, speech placement)"""
    P = MJ.POSES[pose]; hx, hy = P["head"][0], P["head"][1]; bx, by = P["body"][0], P["body"][1]
    R_ = math.radians(P.get("rot", 0.0) + rot); dx, dy = hx - bx, hy - by
    hx2, hy2 = bx + dx * math.cos(R_) - dy * math.sin(R_), by + dx * math.sin(R_) + dy * math.cos(R_)
    return x + face * hx2 * s, y + hy2 * s

# ============================================================ the HUD (DAY plate + JUMP tag)
JUMP_COL = {"EASY": ("#4fc46a", "#1e5a2a"), "NORMAL": ("#f2b632", "#6a4a10"), "HARD": ("#f06a2a", "#6a2410"), "IMPOSSIBLE": ("#9a6a6e", "#3a2426")}
def _plate(c, x0, y0, x1, y1, fill, edge="#1d1418"):
    p = rect(x0, y0, x1, y1, 18); c.drawPath(moved(p, 6, 8), fillp(C("#000000", 90), 4)); c.drawPath(p, fillp(C(fill))); c.drawPath(p, strokep(C(edge), 7))
    c.drawPath(rect(x0 + 8, y0 + 6, x1 - 8, y0 + (y1 - y0) * .42, 12), fillp(C("#ffffff", 40)))
def _txt(c, s, x, y, size, col="#ffffff", edge="#1d1418", ew=None, align="c"):
    import gags
    gags.letter(c, s, x, y, size, fill=col, edge=edge, ew=size * .14 if ew is None else ew, fn=gags.F_BLACK, drop=True)
def hud_day(c, day, x=270, y=170, p=1.0):
    c.save(); c.translate(x, y); c.scale(p, p); _plate(c, -170, -62, 170, 62, "#2a2a3a"); _txt(c, day, 0, 24, 66, "#ffffff"); c.restore()
def hud_jump(c, jump, x=760, y=170, p=1.0, grey=False):
    fill, edge = JUMP_COL[jump]
    c.save(); c.translate(x, y); c.scale(p, p); c.rotate(-3)
    w = 150 + 26 * len(jump)
    _plate(c, -w / 2, -60, w / 2, 60, fill, edge); _txt(c, "JUMP: " + jump, 0, 20, 52 if len(jump) < 8 else 44, "#ffffff", edge)
    if grey: c.drawPath(rect(-w / 2, -60, w / 2, 60, 18), fillp(C("#40343a", 90)))
    c.restore()

# ============================================================ glass, marks, rice against the glass
def level_mark(c, x, y, txt, w=150, col="#f4f8f6"):
    """a printed level mark on the outside of the glass: a white tick line and its label"""
    c.drawLine(x - w / 2, y, x + w / 2, y, strokep(C("#3a5a5c", 120), 11)); c.drawLine(x - w / 2, y, x + w / 2, y, strokep(C(col, 230), 6))
    import gags; gags.letter(c, txt, x + w / 2 + 16 + 14 * len(txt), y + 16, 46, fill=col, edge="#3a5a5c", ew=6, fn=gags.F_BLACK, drop=False)
def glass_back(c, x0=-40, x1=W + 40, y0=-40, y1=H + 40, cold=0.0):
    """the glass wall seen close from outside: a pale teal tint over what is behind, two soft vertical reflections"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C(hexmix("#cfe4e2", "#a8c4e8", cold), 46)))
def glass_front(c, x0=-40, x1=W + 40, cold=0.0, strong=1.0):
    """over everything inside: the long highlights of the curved glass and its bottom ring"""
    col = hexmix("#ffffff", "#e0ecff", cold)
    for (x, w_, a) in ((150, 56, 70), (230, 16, 60), (880, 26, 70), (930, 8, 60)):
        c.drawRect(skia.Rect.MakeLTRB(x, -40, x + w_, H + 40), fillp(C(col, int(a * strong)), 6))
    c.drawRect(skia.Rect.MakeLTRB(x0, -40, x0 + 60, H + 40), fillp(C("#1e3a3c", 50), 30)); c.drawRect(skia.Rect.MakeLTRB(x1 - 60, -40, x1, H + 40), fillp(C("#1e3a3c", 50), 30))
def rice_bank(c, top, x0=-40, x1=W + 40, bottom=H + 40, seed=5, k=1.0, col=RICE):
    """the rice cut against the inside of the glass, seen close from outside: packed grains under a top surface line"""
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bottom), fillp(C(hexmix(col, "#b8a888", .35))))
    r_ = random.Random(seed)
    for _ in range(int((x1 - x0) * (bottom - top) / (900 / k))):
        gx = r_.uniform(x0, x1); gy = r_.uniform(top + 8, bottom); rice_grain(c, gx, gy, 1.6 * k, r_.uniform(0, 180), r_.random() < .6)
    for _ in range(int((x1 - x0) / (24 / k))):
        gx = r_.uniform(x0, x1); rice_grain(c, gx, top + r_.uniform(-8, 12), 1.7 * k, r_.uniform(-30, 30))
    c.drawRect(skia.Rect.MakeLTRB(x0, top + 40, x1, bottom), fillp(C("#4a3a30", 40), 30))
def bare_bottom(c, top, x0=-40, x1=W + 40, bottom=H + 40, cold=0.0):
    """the bare glass bottom seen from outside, low: a thick pale slab with a lit edge (no rice)"""
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bottom), fillp(C(hexmix("#a8c4c4", "#8aa4c8", cold), 200)))
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, top + 14), fillp(C("#ffffff", 160)))
    c.drawRect(skia.Rect.MakeLTRB(x0, top + 14, x1, top + 120), fillp(C("#e8f4f4", 70), 20))
    for k in range(6): c.drawLine(x0 + k * 210, top + 30, x0 + k * 210 + 120, bottom, strokep(C("#ffffff", 30), 18))

# ============================================================ calendars and paper
def calendar_tear(c, x, y, w, h, n, label="DAY"):
    """a tear-off wall calendar (centre x, top y): the hanger, a red header, the big number n on the top page, a stub of torn edges"""
    c.drawPath(rect(x - w / 2 + 12, y + 14, x + w / 2 + 12, y + h + 14, 10), fillp(C("#1a1018", 80), 10))
    c.drawPath(rect(x - w / 2, y, x + w / 2, y + h, 10), fillp(C("#f4efe4"))); c.drawPath(rect(x - w / 2, y, x + w / 2, y + h, 10), strokep(INK, 7))
    hd = rect(x - w / 2, y, x + w / 2, y + h * .26, 10); c.drawPath(hd, fillp(C("#d8443a"))); c.drawPath(hd, strokep(INK, 6))
    import gags
    gags.letter(c, label, x, y + h * .19, h * .14, fill="#ffffff", edge="#8a2420", ew=0, fn=gags.F_BLACK, drop=False)
    gags.letter(c, str(n), x, y + h * .78, h * .46, fill="#2a2a3a", edge="#f4efe4", ew=0, fn=gags.F_BLACK, drop=False)
    for k in range(6): c.drawLine(x - w / 2 + 14 + k * (w - 28) / 5, y + h * .26 + 6, x - w / 2 + 20 + k * (w - 28) / 5, y + h * .26 + 16, strokep(C("#c8beb0"), 4))
    c.drawCircle(x, y - 22, 12, fillp(C("#8a8a94"))); c.drawCircle(x, y - 22, 12, strokep(INK, 4)); ink_line(c, [(x - 40, y), (x, y - 22), (x + 40, y)], 4)
def page_falling(c, x, y, s, ang, n, flip=1.0):
    """one torn page in the air: curled paper (flip squashes it sideways as it turns), the number on it"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * flip, s)
    p = smooth([(-90, -70), (0, -82), (90, -66), (96, 60), (0, 74), (-94, 62)], k=.18)
    c.drawPath(moved(p, 8, 10), fillp(C("#1a1018", 60), 6)); c.drawPath(p, fillp(C("#f4efe4"))); c.drawPath(p, strokep(INK, 6))
    c.drawPath(rect(-88, -76, 88, -40, 6), fillp(C("#d8443a")))
    for k in range(6): c.drawLine(-80 + k * 32, -82, -72 + k * 32, -72, strokep(INK, 3))            # the torn top edge
    import gags; gags.letter(c, str(n), 0, 50, 84, fill="#2a2a3a", edge="#f4efe4", ew=0, fn=gags.F_BLACK, drop=False)
    c.restore()
def tomorrow_calendar(c, x0, y0, x1, y1):
    """a month calendar on the wall where every square reads TOMORROW"""
    c.drawPath(rect(x0 + 12, y0 + 14, x1 + 12, y1 + 14, 8), fillp(C("#1a1018", 80), 10))
    c.drawPath(rect(x0, y0, x1, y1, 8), fillp(C("#f4efe4"))); c.drawPath(rect(x0, y0, x1, y1, 8), strokep(INK, 7))
    hh = (y1 - y0) * .16; c.drawPath(rect(x0, y0, x1, y0 + hh, 8), fillp(C("#d8443a")))
    import gags; gags.letter(c, "THIS MONTH", (x0 + x1) / 2, y0 + hh * .74, hh * .56, fill="#ffffff", edge="#8a2420", ew=0, fn=gags.F_BLACK, drop=False)
    rows = 2 if y1 - y0 < 500 else 3; cw = x1 - x0 - 20; rh = (y1 - y0 - hh - 20) / rows                 # one big tile per row: the word readable at phone size
    for r in range(rows):
        cx = x0 + 10; cy = y0 + hh + 10 + r * rh
        c.drawPath(rect(cx + 3, cy + 3, cx + cw - 3, cy + rh - 3, 4), strokep(C("#b8aea0"), 3))
        gags.letter(c, "TOMORROW", cx + cw / 2, cy + rh * .7, 90, fill="#c8302a" if r == 0 else "#3a3a4a", edge="#f4efe4", ew=0, fn=gags.F_BLACK, drop=False, maxw=cw - 24)
def year_calendar(c, x0, y0, x1, y1, year, circle=1.0, lift=0.0):
    """a wall calendar showing a YEAR in big letters with NEXT YEAR written below and a red circle round it (circle 0..1 drawn on)"""
    c.drawPath(rect(x0 + 12, y0 + 14, x1 + 12, y1 + 14, 8), fillp(C("#1a1018", 80), 10))
    import gags
    c.save()
    if lift > 0:                                                                     # the page flipping up over the top: squashed toward the hanger
        c.translate(0, y0); c.scale(1, max(.02, 1 - lift)); c.translate(0, -y0)
    c.drawPath(rect(x0, y0, x1, y1, 8), fillp(C("#efe6d4"))); c.drawPath(rect(x0, y0, x1, y1, 8), strokep(INK, 7))
    c.drawPath(rect(x0, y0, x1, y0 + 70, 8), fillp(C("#3a6a8a")))
    gags.letter(c, str(year), (x0 + x1) / 2, y0 + (y1 - y0) * .42, (y1 - y0) * .26, fill="#2a2a3a", edge="#efe6d4", ew=0, fn=gags.F_BLACK, drop=False)
    ty = y0 + (y1 - y0) * .76
    gags.letter(c, "NEXT YEAR:", (x0 + x1) / 2, ty, (y1 - y0) * .09, fill="#5a5060", edge="#efe6d4", ew=0, fn=gags.F_BLACK, drop=False)
    gags.letter(c, "START THE MUSIC", (x0 + x1) / 2, ty + (y1 - y0) * .11, (y1 - y0) * .075, fill="#5a5060", edge="#efe6d4", ew=0, fn=gags.F_BLACK, drop=False)
    if circle > 0:
        cx, cy, rx, ry = (x0 + x1) / 2, ty + (y1 - y0) * .045, (x1 - x0) * .44, (y1 - y0) * .13
        pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), -100, 370 * circle)
        c.drawPath(pth, strokep(C("#d8303a"), 9))
    c.restore()
    c.drawCircle((x0 + x1) / 2, y0 - 20, 12, fillp(C("#8a8a94"))); c.drawCircle((x0 + x1) / 2, y0 - 20, 12, strokep(INK, 4))

# ============================================================ the rat from above, paws on glass, pressed to the glass
def rat_top(c, x, y, s=1.0, look_up=False, ang=0.0, size="fat", who="hero", front_paws=True, face="calm"):
    """the rat seen from straight above: an egg of a body (wider when fat), a round head, two round ears, the tail curling, pink paws at the edges.
    look_up: the head tipped back so the face looks straight up at us (two eyes, nose, whiskers). face (look_up only): calm, scared (white eyes, tiny
    pupils, brows up, mouth open) or sad (half-shut eyes, brows down at the sides, a small frown). front_paws=False: the front paws drawn by the caller."""
    F = FUR[who]; fat = {"lean": .82, "plump": 1.0, "fat": 1.2}.get(size, 1.0)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    g = Group(out=5, inn=2.6)
    tail = taper([(0, 90), (30, 150), (90, 170), (130, 130), (120, 80)], 18, 4)
    paws = [oval(sx * 54 * fat, sy, 14, 11) for sx, sy in ((-1, -40), (1, -40), (-1, 60), (1, 60)) if front_paws or sy > 0]
    body = oval(0, 20, 64 * fat, 88)
    head = union(oval(0, -78, 46, 46), oval(0, -118, 26, 30)) if not look_up else oval(0, -74, 52, 50)
    ears = [oval(-36, -98, 22, 20), oval(36, -98, 22, 20)] if not look_up else [oval(-48, -110, 26, 24), oval(48, -110, 26, 24)]
    g.part(tail, C(PINK), C(PINK_D), 4, .6)
    for p in paws: g.part(p, C(PINK), C(PINK_D), 3, .6)
    g.part(body, C(F["fur"]), C(F["dark"]), 14, .8)
    for e in ears: g.part(e, C(F["fur"]), C(F["dark"]), 6, .7, after=lambda cc, e=e: cc.drawPath(oval(e.getBounds().centerX(), e.getBounds().centerY() + 2, 13, 12), fillp(C(MJ.EAR_IN))))
    g.part(head, C(F["fur"]), C(F["dark"]), 10, .8)
    g.draw(c)
    if look_up:
        c.drawPath(oval(0, -60, 30, 22), fillp(C(F["belly"])))
        if face == "scared":
            for ex in (-21, 21):
                c.drawPath(oval(ex, -84, 13, 16), fillp(C("#ffffff"))); c.drawPath(oval(ex, -84, 13, 16), strokep(INK, 3)); c.drawCircle(ex, -82, 4, fillp(INK))
                sg = 1 if ex < 0 else -1; c.drawLine(ex - 12 * sg, -102, ex + 10 * sg, -112, strokep(INK, 4))          # brows up in the middle
            c.drawPath(oval(0, -44, 9, 8), fillp(C("#5a2a30"))); c.drawPath(oval(0, -44, 9, 8), strokep(INK, 2.5))
        elif face == "sad":
            for ex in (-20, 20):
                c.drawPath(oval(ex, -82, 9, 10), fillp(INK)); c.drawCircle(ex - 2, -84, 2.4, fillp(C("#ffffff")))
                c.drawPath(rect(ex - 12, -96, ex + 12, -84, 0), fillp(C(F["fur"]))); c.drawLine(ex - 11, -84, ex + 11, -84, strokep(INK, 3))   # the heavy lids
                sg = 1 if ex < 0 else -1; c.drawLine(ex - 12 * sg, -96, ex + 10 * sg, -104, strokep(INK, 3.5))     # brows down at the outer ends
            c.drawPath(smooth([(-9, -42), (0, -47), (9, -42)], False), strokep(INK, 3))
        else:
            for ex in (-20, 20): c.drawPath(oval(ex, -84, 8, 11), fillp(INK)); c.drawCircle(ex - 2, -88, 2.6, fillp(C("#ffffff")))
        c.drawCircle(0, -60, 9, fillp(C(NOSE))); c.drawCircle(0, -60, 9, strokep(INK, 3))
        for sx in (-1, 1):
            for k in range(3): ink_line(c, [(sx * 8, -58 + k * 5), (sx * 50, -66 + k * 9)], 1.8, C("#4a3a40"))
    else:
        c.drawCircle(0, -146, 8, fillp(C(NOSE))); c.drawCircle(0, -146, 8, strokep(INK, 3))
        for sx in (-1, 1):
            for k in range(3): ink_line(c, [(sx * 6, -138 + k * 4), (sx * 46, -150 + k * 10)], 1.8, C("#4a3a40"))
    c.restore()

def _paw(c, x, y, s, ang, splay=1.0, press=False, slip=0.0):
    """one rat front paw (palm side if press): a palm pad, four long fingers with small claws, a thumb stub. pink, warm line."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    g = Group(out=4, inn=2.2)
    fingers = []
    for k, a in enumerate((-38, -13, 13, 38)):
        a2 = math.radians(a * splay - 90); L = (40 if k in (1, 2) else 32) * (1 + .5 * slip)
        p0 = (math.cos(a2) * 20, math.sin(a2) * 20 - 4); p1 = (math.cos(a2) * (20 + L), math.sin(a2) * (20 + L) - 4 + slip * 30)
        fingers.append((taper([p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), p1], 20, 13), p1, a2))
    for fp, p1, a2 in fingers: g.part(fp, C(PINK), C(PINK_D), 4, .6)
    palm = oval(0, 6, 34, 30); g.part(palm, C(PINK), C(PINK_D), 8, .7)
    thumb = oval(-30, 22, 11, 9); g.part(thumb, C(PINK), C(PINK_D), 3, .6)
    g.draw(c)
    for fp, p1, a2 in fingers:                                                       # small claws, and the flattened pads when pressed to the glass
        c.drawPath(ell(p1[0] + math.cos(a2) * 7, p1[1] + math.sin(a2) * 7, 5, 3, math.degrees(a2)), fillp(C("#efe6dc"))); c.drawPath(ell(p1[0] + math.cos(a2) * 7, p1[1] + math.sin(a2) * 7, 5, 3, math.degrees(a2)), strokep(INK, 2))
        if press: c.drawCircle(p1[0], p1[1], 8, fillp(C("#f8c8c4")))
    if press:
        for (px, py, r_) in ((0, 12, 13), (-16, -6, 8), (16, -6, 8)): c.drawCircle(px, py, r_, fillp(C("#f8c8c4")))
    c.restore()
def paws_top(c, x0, y0, x1, y1, s=1.6, fur=None):
    """two front paws on glass, seen from above: the forearms come in from the bottom of the frame (the rat is under the camera)"""
    F = fur or FUR["hero"]
    for (px, ang) in ((x0, 8), (x1, -8)):
        arm = taper([(px + (px - 540) * .3, H + 60), (px + (px - 540) * .12, y1 + 300), (px, y1 + 40)], 120, 80)
        g = Group(out=5, inn=2.6); g.part(arm, C(F["fur"]), C(F["dark"]), 18, .8); g.draw(c)
        for k in range(8): ink_line(c, [(px - 30 + k * 9, y1 + 120 + (k % 3) * 40), (px - 36 + k * 9, y1 + 150 + (k % 3) * 40)], 3, C(F["dark"]))
        _paw(c, px, (y0 + y1) / 2, s, ang)
def paws_front(c, x0, x1, y, s=2.0, slip=0.0):
    """the two front paws pressed flat on the glass, seen through it (palms toward us): grip (slip 0) or slipping (slip 1: fingers dragged)"""
    for (px, ang) in ((x0, -10), (x1, 10)):
        _paw(c, px, y, s, ang, splay=1.25 - .2 * slip, press=True, slip=slip)
def smear(c, x, y, h, w=60, a=1.0):
    """the squeaky smear a slipping paw leaves on glass: four greasy streaks fading downward"""
    for k in range(4):
        xx = x - w / 2 + k * w / 3
        c.drawRect(skia.Rect.MakeLTRB(xx - 5, y, xx + 5, y + h), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
            points=[(0, y), (0, y + h)], colors=[C("#ffffff", int(170 * a)), C("#e8f0f0", int(60 * a)), C("#ffffff", 0)])))
        c.drawCircle(xx, y, 7, fillp(C("#ffffff", int(160 * a)), 2))
def rat_pressed(c, x, y, s=1.0, expr="dismay", who="hero"):
    """the fat rat squashed belly-first against the glass, seen from outside through it: a wide cream belly pressed flat, the front paws
    up and splayed, the hind feet splayed low, the head tipped down looking at us, ears back, whiskers squashed against the glass"""
    F = FUR[who]
    c.save(); c.translate(x, y); c.scale(s, s)
    g = Group(out=5, inn=2.6)
    tail = taper([(30, 150), (90, 210), (120, 290), (90, 360)], 20, 5)
    body = smooth([(-120, -40), (-90, -120), (0, -150), (90, -120), (126, -40), (120, 90), (70, 170), (0, 186), (-70, 170), (-122, 90)], k=.2)
    head = union(oval(0, -170, 76, 66), oval(0, -122, 44, 40))
    ears = [oval(-70, -228, 34, 32), oval(70, -228, 34, 32)]
    g.part(tail, C(PINK), C(PINK_D), 4, .6)
    for sx in (-1, 1): g.part(taper([(sx * 80, 110), (sx * 120, 170), (sx * 150, 200)], 44, 26), C(F["fur"]), C(F["dark"]), 8, .7)
    for sx in (-1, 1): g.part(taper([(sx * 90, -60), (sx * 140, -150), (sx * 150, -220)], 40, 24), C(F["fur"]), C(F["dark"]), 8, .7)
    for e in ears: g.part(e, C(F["fur"]), C(F["dark"]), 6, .7, after=lambda cc, e=e: cc.drawPath(oval(e.getBounds().centerX(), e.getBounds().centerY() + 3, 20, 19), fillp(C(MJ.EAR_IN))))
    g.part(body, C(F["fur"]), C(F["dark"]), 22, .8, after=lambda cc: cc.drawPath(oval(0, 30, 92, 130), fillp(C(F["belly"]))))
    g.part(head, C(F["fur"]), C(F["dark"]), 12, .8, after=lambda cc: cc.drawPath(oval(0, -120, 34, 26), fillp(C(F["belly"]))))
    g.draw(c)
    c.drawPath(oval(0, 40, 80, 110), fillp(C("#ffffff", 60), 10))                    # the flattened belly catching the light on the glass
    for sx in (-1, 1): _paw(c, sx * 150, -236, .9, sx * 14, splay=1.3, press=True)
    for sx in (-1, 1): _paw(c, sx * 156, 214, .8, 180 - sx * 20, splay=1.2, press=True)
    for ex in (-30, 30):                                                             # dismayed eyes: wide, brows up in the middle
        c.drawPath(oval(ex, -182, 11, 15), fillp(INK)); c.drawCircle(ex - 3, -188, 3.2, fillp(C("#ffffff")))
        ink_line(c, [(ex - 14, -206 + (6 if ex < 0 else -2)), (ex + 14, -206 + (-2 if ex < 0 else 6))], 5)
    c.drawCircle(0, -136, 13, fillp(C(NOSE))); c.drawCircle(0, -136, 13, strokep(INK, 3.4))
    ink_line(c, [(-18, -110), (-6, -104), (6, -110), (18, -104)], 4)
    for sx in (-1, 1):
        for k in range(3): ink_line(c, [(sx * 14, -132 + k * 6), (sx * 70, -140 + k * 12), (sx * 96, -128 + k * 16)], 2, C("#4a3a40"))
    c.restore()

# ============================================================ the jar from above with no rice, the lid, the prints
def lid_dusty(c, x, y, w=260, dust=1.0):
    """the jar's round lid lying on the shelf (centre x, its bottom edge y): a flat disc seen a little from above, a knob, dust on top"""
    rx, ry = w / 2, w * .16
    c.drawPath(oval(x + 10, y + 8, rx + 10, ry * .6), fillp(C("#0a0810", 110), 8))
    side = union(rect(x - rx, y - 36, x + rx, y, 0), oval(x, y, rx, ry * .5))
    c.drawPath(side, fillp(C("#6a7a84"))); c.drawPath(side, strokep(INK, 6))
    top = oval(x, y - 36, rx, ry); c.drawPath(top, fillp(C("#9aaab4"))); c.drawPath(top, strokep(INK, 6))
    kn = oval(x, y - 50, rx * .22, ry * .3); c.drawPath(union(kn, rect(x - rx * .22, y - 50, x + rx * .22, y - 38, 0)), fillp(C("#7a8a94"))); c.drawPath(kn, fillp(C("#aab8c0"))); c.drawPath(kn, strokep(INK, 4))
    if dust > 0:
        r_ = random.Random(4); c.save(); c.clipPath(top, doAntiAlias=True)
        c.drawPath(top, fillp(C("#c8c0b4", int(150 * dust))))
        for _ in range(90): c.drawCircle(x + r_.uniform(-rx, rx), y - 36 + r_.uniform(-ry, ry), r_.uniform(1.5, 3.5), fillp(C("#e8e0d4", int(200 * dust))))
        c.restore()
def paw_print(c, x, y, s=1.0, ang=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    col = C("#5a4a48", int(200 * a)); c.drawPath(oval(0, 6, 9, 8), fillp(col))
    for k, (dx, dy) in enumerate(((-11, -6), (-4, -12), (4, -12), (11, -6))): c.drawPath(oval(dx, dy, 3.4, 4.4), fillp(col))
    c.restore()
def dust_rim(c, cx, cy, r, w, prints_from=None, seed=6):
    """dust lying on the top of a rim ring (centre, radius, ring width); prints_from = (angle0, angle1) degrees: small prints walking along it"""
    r_ = random.Random(seed)
    for _ in range(900):
        a = r_.uniform(0, 2 * math.pi); d = r + r_.uniform(-w * .4, w * .4)
        c.drawCircle(cx + math.cos(a) * d, cy + math.sin(a) * d, r_.uniform(1.2, 3.2), fillp(C("#d8d0c4", r_.randint(90, 190))))
    if prints_from:
        a0, a1 = prints_from; n = 9
        for k in range(n):
            a = math.radians(a0 + (a1 - a0) * k / (n - 1)); side = (1 if k % 2 else -1) * w * .14
            px, py = cx + math.cos(a) * (r + side), cy + math.sin(a) * (r + side)
            c.drawCircle(px, py, 22, fillp(C("#9aaab0", 120), 6))                    # the dust wiped away where each foot stood
            paw_print(c, px, py, 1.5, math.degrees(a) + (90 if a1 > a0 else -90), .9)

# ============================================================ office, bedroom things
def cubicle_top(c, cx=540, cy=980, iw=760, ih=900, depth=200):
    """an office cubicle seen from straight above: carpet tiles at the bottom of a box of grey-blue fabric walls (their tops are thick
    rails round the frame, their inner faces fall away in perspective), an L desk, a monitor, a keyboard, a mug, papers"""
    vgrad(c, (0, 0, W, H), "#5a6472", "#4a5262")
    for i in range(-6, 8):
        for j in range(-6, 10):
            x = cx - iw / 2 + i * 120; y = cy - ih / 2 + j * 120
            c.drawRect(skia.Rect.MakeLTRB(x + 2, y + 2, x + 118, y + 118), fillp(C("#6a7482" if (i + j) % 2 else "#646e7c")))
    ox0, oy0, ox1, oy1 = cx - iw / 2 - depth, cy - ih / 2 - depth, cx + iw / 2 + depth, cy + ih / 2 + depth
    ix0, iy0, ix1, iy1 = cx - iw / 2, cy - ih / 2, cx + iw / 2, cy + ih / 2
    faces = [([(ox0, oy0), (ox1, oy0), (ix1, iy0), (ix0, iy0)], "#8a98aa"), ([(ox1, oy0), (ox1, oy1), (ix1, iy1), (ix1, iy0)], "#7a889a"),
             ([(ox0, oy1), (ox1, oy1), (ix1, iy1), (ix0, iy1)], "#6c7a8c"), ([(ox0, oy0), (ox0, oy1), (ix0, iy1), (ix0, iy0)], "#94a2b4")]
    for pts, col in faces:
        p = poly(pts); c.drawPath(p, fillp(C(col))); c.save(); c.clipPath(p, doAntiAlias=True)
        for k in range(40): c.drawLine(pts[0][0] + k * 30, pts[0][1], pts[3][0] + k * 22, pts[3][1], strokep(C("#ffffff", 10), 2))
        c.restore(); c.drawPath(p, strokep(INK, 5))
    rail = minus(rect(ox0 - 60, oy0 - 60, ox1 + 60, oy1 + 60, 0), rect(ox0, oy0, ox1, oy1, 0))
    c.drawPath(rail, fillp(C("#4a5464"))); c.drawPath(rect(ox0, oy0, ox1, oy1, 0), strokep(INK, 8))
    c.drawPath(rect(ox0 - 60, oy0 - 60, ox1 + 60, oy0 - 44, 0), fillp(C("#7a8494")))
    for (x, y, rot) in ((ix0 + 60, iy0 + 120, -8), (ix1 - 120, iy0 + 170, 6)):        # sticky notes pinned to the walls
        c.save(); c.translate(x, y); c.rotate(rot); c.drawPath(rect(-34, -34, 34, 34, 3), fillp(C("#f4d65a"))); c.drawPath(rect(-34, -34, 34, 34, 3), strokep(INK, 3)); c.restore()
    return dict(inner=(ix0, iy0, ix1, iy1))
def desk_top(c, x0, y0, x1, y1):
    d = rect(x0, y0, x1, y1, 14); c.drawPath(moved(d, 14, 18), fillp(C("#1a1018", 90), 12)); c.drawPath(d, fillp(C("#b8916a"))); c.drawPath(d, strokep(INK, 7))
    c.drawPath(rect(x0, y1 - 26, x1, y1, 10), fillp(C("#8a6a4a")))
    for k in range(6): c.drawLine(x0 + 20, y0 + 30 + k * (y1 - y0 - 60) / 5, x1 - 20, y0 + 34 + k * (y1 - y0 - 60) / 5, strokep(C("#a8805a"), 3))
def monitor_back(c, x, y, w=360):
    m = rect(x - w / 2, y - 26, x + w / 2, y + 26, 10); c.drawPath(m, fillp(C("#2a2a34"))); c.drawPath(m, strokep(INK, 6))
    c.drawPath(rect(x - 30, y + 20, x + 30, y + 80, 6), fillp(C("#3a3a44"))); c.drawPath(rect(x - 30, y + 20, x + 30, y + 80, 6), strokep(INK, 4))
    glow(c, x, y + 70, w * .7, "#bfe0ff", 80)
def growth_pillar(c, x0, x1, y0=-40, y1=H + 40, years=(2021, 2022, 2023, 2024, 2025), mark_y=520, show=5):
    """a white office pillar with a pencil growth chart: every year's mark at the same height (show = how many are drawn)"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C("#e8e4dc"))); c.drawRect(skia.Rect.MakeLTRB(x1 - 40, y0, x1, y1), fillp(C("#c8c2b8")))
    c.drawLine(x0, y0, x0, y1, strokep(INK, 7)); c.drawLine(x1, y0, x1, y1, strokep(INK, 7))
    import gags
    for k in range(10): c.drawLine(x0 + 20, 300 + k * 90, x0 + 46 + (16 if k % 2 == 0 else 0), 300 + k * 90, strokep(C("#8a8a94"), 3))     # the ruler ticks
    for i, yr in enumerate(years[:show]):
        yy = mark_y + (i % 2) * 3 - 2
        c.drawLine(x0 + 30, yy, x1 - 60, yy + (1 if i % 2 else -1), strokep(C("#4a4a58", 210), 4))
        gags.letter(c, str(yr), (x0 + x1) / 2 - 10, mark_y - 16 - i * 46, 44, fill="#4a4a58", edge="#e8e4dc", ew=0, fn=gags.F_BLACK, drop=False)
def alarm_clock(c, x, y, s=1.0, txt="3:47"):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = rect(-130, -70, 130, 70, 26); c.drawPath(moved(b, 8, 10), fillp(C("#000000", 90), 8)); c.drawPath(b, fillp(C("#2a2a34"))); c.drawPath(b, strokep(INK, 6))
    sc = rect(-108, -50, 108, 50, 12); c.drawPath(sc, fillp(C("#1a0a0c")))
    import gags; gags.letter(c, txt, 0, 26, 76, fill="#ff4a3a", edge="#1a0a0c", ew=0, fn=gags.F_BLACK, drop=False)
    glow(c, 0, 0, 160, "#ff4a3a", 60)
    for sx in (-1, 1): c.drawPath(rect(sx * 90 - 14, 66, sx * 90 + 14, 90, 4), fillp(C("#1a1a22")))
    c.restore()
def crumpled_note(c, x, y, s=1.0, ang=0.0, seed=1):
    r_ = random.Random(seed)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    pts = [(math.cos(a) * (46 + r_.uniform(-8, 8)), math.sin(a) * (40 + r_.uniform(-8, 8))) for a in [k * math.pi / 5 for k in range(10)]]
    p = poly(pts); c.drawPath(moved(p, 5, 6), fillp(C("#000000", 80), 4)); c.drawPath(p, fillp(C("#f4d65a"))); c.drawPath(p, strokep(INK, 4))
    for _ in range(4): a = r_.uniform(0, 6.3); ink_line(c, [(0, 0), (math.cos(a) * 34, math.sin(a) * 30)], 2, C("#b89a30"))
    import gags; gags.letter(c, "TOMORROW", 0, 8, 20, fill="#3a2a2a", edge="#f4d65a", ew=0, fn=gags.F_BLACK, drop=False)
    c.restore()

# ============================================================ YOUR room in a jar
def room_in_jar(c, cx, floor, w, you=None, lamp=True, s=1.0):
    """the little furnished room standing inside YOUR jar: a floor slab (it is the 'rice' level), a back wall strip, a bed with YOU asleep under
    the blanket, a lamp glowing on a bedside table, the guitar case leaning in the corner. you = a callable drawing YOU at (x, y, scale)."""
    import deadlife as DL
    hw = w / 2
    c.drawPath(rect(cx - hw, floor, cx + hw, floor + 120, 6), fillp(C("#6a4a34"))); c.drawPath(rect(cx - hw, floor, cx + hw, floor + 22, 6), fillp(C("#8a6040")))
    c.drawPath(rect(cx - hw, floor - 330 * s, cx + hw, floor, 0), fillp(C("#c8b8a0")))
    for k in range(7): c.drawLine(cx - hw + k * w / 6, floor - 330 * s, cx - hw + k * w / 6, floor, strokep(C("#b0a088"), 4))
    wx = cx + hw * .45; c.drawPath(rect(wx - 60 * s, floor - 300 * s, wx + 60 * s, floor - 190 * s, 4), fillp(C("#3a4a6a"))); c.drawPath(rect(wx - 60 * s, floor - 300 * s, wx + 60 * s, floor - 190 * s, 4), strokep(INK, 4))
    DL.flyer(c, cx - hw * .5, floor - 250 * s, .45 * s, -4)
    DL.guitar_case(c, cx + hw - 44 * s, floor - 130 * s, .42 * s, dust=True)          # the dusty guitar case in the far corner
    if lamp:
        tx = cx + hw * .62
        c.drawPath(rect(tx - 40 * s, floor - 90 * s, tx + 40 * s, floor, 4), fillp(C("#7a5a40"))); c.drawPath(rect(tx - 40 * s, floor - 90 * s, tx + 40 * s, floor, 4), strokep(INK, 4))
        c.drawLine(tx, floor - 90 * s, tx, floor - 150 * s, strokep(INK, 5)); sh = poly([(tx - 36 * s, floor - 150 * s), (tx + 36 * s, floor - 150 * s), (tx + 22 * s, floor - 196 * s), (tx - 22 * s, floor - 196 * s)])
        c.drawPath(sh, fillp(C("#ffe2a0"))); c.drawPath(sh, strokep(INK, 4)); glow(c, tx, floor - 150 * s, 260 * s, "#ffc670", 170)
    bx0, bx1 = cx - hw * .55, cx + hw * .45; by = floor - 70 * s
    bed = rect(bx0, by - 40 * s, bx1, floor - 6, 10); c.drawPath(bed, fillp(C("#5a3a2a"))); c.drawPath(bed, strokep(INK, 5))
    c.drawPath(rect(bx0 - 10, by - 110 * s, bx0 + 24 * s, floor - 6, 6), fillp(C("#5a3a2a"))); c.drawPath(rect(bx0 - 10, by - 110 * s, bx0 + 24 * s, floor - 6, 6), strokep(INK, 4))
    pil = oval(bx0 + 70 * s, by - 52 * s, 52 * s, 24 * s); c.drawPath(pil, fillp(C("#f2ece0"))); c.drawPath(pil, strokep(INK, 4))
    if you: you(bx0 + 76 * s, by - 74 * s)
    bl = smooth([(bx0 + 96 * s, by - 70 * s), (bx0 + 200 * s, by - 86 * s), (bx1 + 6, by - 60 * s), (bx1 + 6, by + 10 * s), (bx0 + 90 * s, by + 10 * s)], k=.2)
    c.drawPath(bl, fillp(C("#c8603c"))); c.drawPath(bl, strokep(INK, 5))
    for k in range(3): ink_line(c, [(bx0 + (130 + k * 70) * s, by - 70 * s), (bx0 + (150 + k * 70) * s, by)], 3, C("#9a4628"))

def sunrise_circle(c, cx, cy, r):
    """the sky through the rim at sunrise: peach to pale gold, a huge low sun, two thin clouds"""
    c.save(); c.clipPath(oval(cx, cy, r, r), doAntiAlias=True)
    vgrad(c, (cx - r, cy - r, cx + r, cy + r), "#ffd6a0", "#ff9a6a")
    c.drawCircle(cx - r * .1, cy + r * .25, r * .42, fillp(C("#fff4d0"))); glow(c, cx - r * .1, cy + r * .25, r * 1.1, "#fff0c0", 220)
    for (y, w_) in ((cy - r * .3, r * .9), (cy - r * .5, r * .6)):
        c.drawPath(rect(cx - w_, y, cx + w_ * .6, y + 14, 7), fillp(C("#ffe8d0", 200)))
    c.restore()

# ============================================================ YOU (the dead_life cast, round ball hands): poses and faces for shots 36-42
import mithridates as M
import deadlife_b as _DB                                                          # its pose wrap first, ours on top
_PB2 = M._poses
def _poses_mj(o):
    return {
        "type_a": dict(a=((o + 30, 70), (o - 22, -18), "fist"), b=((-o + 10, 80), (91, -11), "fist"), head_rot=4),        # 37: typing, 3/4 right, two ball hands on the keys
        "type_b": dict(a=((o + 30, 70), (o - 18, -28), "fist"), b=((-o + 10, 80), (88, -2), "fist"), head_rot=4),
        "reach_up": dict(a=((80, 10), (116, -150), "open"), b=((-o - 20, 70), (-o - 70, 10), "open"), head_rot=-6, rot=-4),  # 42: one ball hand stretched up for the rim
        "desk_hands": dict(a=((o + 20, 90), (60, 150), "open"), b=((-o - 20, 90), (-60, 150), "open")),                   # 36: hands forward on the desk
        "tucked": dict(a=((o + 6, 84), (30, 140), None), b=((-o - 6, 84), (-30, 140), None)),                             # 40: hands under the blanket
    }
M._poses = lambda o: dict(_PB2(o), **_poses_mj(o))
M.EXPR.update({
    "tired_up": dict(eyes="up", brows="sad", mouth="flat"),          # 36: looks up at us like the rat did
    "flat_type": dict(eyes="right", brows="flat", mouth="line"),     # 37
    "wired": dict(eyes="drowsy", brows="sad", mouth="flat"),           # 38: 3:47 AM
    "content_sleep": dict(eyes="closed", brows="up", mouth="smile"),  # 40
    "leap_det": dict(eyes="up", brows=("angry", "flat"), mouth="smile"),   # 42
    "tired_blink": dict(eyes="closed", brows="sad", mouth="flat"),     # the blink drawings of 36, 37, 38 (beat sheet 'eyes': closed)
    "type_blink": dict(eyes="closed", brows="flat", mouth="line"),
    "wired_blink": dict(eyes="closed", brows="sad", mouth="flat"),
})
