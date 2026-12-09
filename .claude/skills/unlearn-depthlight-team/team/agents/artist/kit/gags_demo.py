"""The gag kit's sample sheet and four example gag frames (Mithridates cast, graded, caption band left free).
Run: python gags_demo.py [sheet frames]   (no argument = both). Output: agents/artist/work/gags/"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, skia
import doodle
import mithridates as M
from mithridates import *
import gags as G
import grade

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "gags"); os.makedirs(OUT, exist_ok=True)
out = lambda n: os.path.join(OUT, n)
def label(c, s, x, y, size=30): text(c, s, x, y, size, fill="#ffffff", sw=6, shadow=False)

def to_np(surf):
    return np.ascontiguousarray(surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))

# ------------------------------------------------------------ the sheet
def sheet():
    Wd = 1440
    # part 1: reaction faces
    s1, c = new_frame(Wd, 1360); c.clear(C("#7f93a8")); label(c, "REACTION FACES (gags.reaction_head / actor expr= + reaction_fx)", Wd / 2, 60, 34)
    doodle.LIGHT[0] = (-0.5, -1.0)
    names = list(G.REACTIONS); heads = [G.cast_head("mith_king"), G.cast_head("taster"), G.cast_head("guard"), G.cast_head("courtier")]
    for i, n in enumerate(names):
        col, row = i % 6, i // 6; x = 130 + col * 236; y = 250 + row * 400
        G.reaction_head(c, x, y, .82, n, yaw=(0 if n in ("deadpan", "dead_eyes") else (-14 if col % 2 else 14)), head=heads[i % 4], side=1)
        label(c, n.replace("_", " "), x, y + 150, 30)
    label(c, "same circle, same oval eye family; effects (drops, lines, sparkles, gloom) sit OFF the face", Wd / 2, 1330, 24)
    # part 2: overlays
    s2, c2 = new_frame(Wd, 5200); c2.clear(C("#6f7f8f"))
    L = lambda s, x, y: label(c2, s, x, y, 28)
    G.draw(c2, "chat_screen", 330, 640, .85, contact="SULLA", who="sulla", expr="stern", msgs=(("them", "Pay 2,000 talents."), ("me", "k"), ("them", "And the fleet.")), seen=True, typing=True, typing_phase=1); L("chat_screen", 330, 1170)
    G.draw(c2, "review_card", 1050, 300, .82, name="KING OF PONTUS", stars=1, text="Antidote worked. Too well.", who="mith_old", expr="tired", sub="Reviewed 63 BC"); L("review_card", 1050, 500)
    G.draw(c2, "receipt", 1050, 840, .8, title="RANSOM", items=(("Caesar, 1 pc", "20 T"), ("Caesar's idea", "+30 T")), total=("TOTAL", "50 T"), note="thank you, come again", circle=1); L("receipt", 1050, 1150)
    G.draw(c2, "progress_bar", 720, 1290, .9, frac=.97, label="BUILDING IMMUNITY"); L("progress_bar", 720, 1380)
    G.draw(c2, "scoreboard", 380, 1660, .78, left="ROME", right="PONTUS", a=2, b=1, sub="WARS WON"); L("scoreboard", 380, 1870)
    G.draw(c2, "health_bar", 1080, 1520, .75, frac=.12, name="MITHRIDATES"); L("health_bar", 1080, 1580)
    G.draw(c2, "hearts_bar", 1080, 1660, .9, full=1.5); L("hearts_bar", 1080, 1720)
    G.draw(c2, "plus_one", 950, 1820, .7, text="+1"); G.draw(c2, "plus_one", 1210, 1820, .7, text="-1 HP", col=G.RED); L("plus_one", 1100, 1890)
    G.draw(c2, "achievement", 720, 2030, .9, title="Survived breakfast"); L("achievement", 720, 2130)
    G.draw(c2, "quest_log", 360, 2420, .78, title="QUEST LOG", items=(("Become king", True), ("Escape mother", True), ("Beat Rome", "x"))); L("quest_log", 360, 2640)
    G.draw(c2, "stamp", 1070, 2300, .9, text="DENIED"); G.draw(c2, "stamp", 1070, 2520, .7, text="APPROVED", col="#2f8a4a", rot=8, sub="BY THE KING"); L("stamp", 1070, 2640)
    G.draw(c2, "label_arrow", 300, 2780, .9, text="THE TASTER", dx=230, dy=150); doodle.LIGHT[0] = (-0.5, -1.0)
    G.reaction_head(c2, 560, 2960, .5, "nervous_smile", head=G.cast_head("taster")); L("label_arrow", 300, 3060)
    G.draw(c2, "sign", 880, 2780, .5, text="NO REFUNDS", kind="post"); G.draw(c2, "sign", 1250, 2800, .5, text="ANTIDOTES|INSIDE", kind="hanging", rot=2)
    G.draw(c2, "sign", 860, 3110, .42, text="ROME GO HOME", kind="placard"); G.draw(c2, "sign", 1110, 3150, .45, text="WANTED", kind="parchment", rot=3)
    G.draw(c2, "sign", 1330, 3150, .42, text="POISON", kind="crate", rot=0); L("sign: post, hanging, placard, parchment, crate", 1060, 3330)
    G.draw(c2, "sign", 720, 3460, .7, text="WELCOME, ROMANS", kind="banner", rot=0); L("sign: banner", 720, 3560)
    def pic(c, x0, y0, x1, y1):
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C("#b9c6c9"))); c.save(); c.translate((x0 + x1) / 2, y0 + 150); c.scale(.62, .62)
        hd = G.cast_head("mith_king"); hd.update(G.REACTIONS["smug_sparkle"][0]); draw_head(c, yaw=12, **hd); c.restore()
    G.draw(c2, "newspaper", 330, 4060, .7, masthead="THE PONTIC POST", headline="KING DRINKS POISON. FEELS FINE.", picture=pic); L("newspaper", 330, 4460)
    G.draw(c2, "freeze_tag", 1060, 3760, .8, name="THE TASTER", job="Job: eats first", problem="Problem: everything"); L("freeze_tag", 1060, 3920)
    G.draw(c2, "notepad", 1060, 4230, .66, title="TO DO", items=(("Become immune", True), ("Trust no one", True), ("Die peacefully", "x"))); L("notepad", 1060, 4490)
    G.draw(c2, "search_bar", 760, 4560, .8, query="how to stop being immune", n=15, suggestions=("how to stop a Roman army", "how to stop being immune")); L("search_bar", 200, 4520)
    G.draw(c2, "trophy", 200, 5060, .5, plate="BEST TASTER"); G.draw(c2, "medal", 450, 5010, .45, text="1st"); G.draw(c2, "rosette", 700, 4990, .45, lines=("STILL", "ALIVE"))
    G.draw(c2, "certificate", 1150, 4980, .5, kind="OF IMMUNITY", name="Mithridates VI", line="drank poison, felt fine"); L("trophy, medal, rosette, certificate", 720, 5180)
    # part 3: added for the Director's requests
    s3, c3 = new_frame(Wd, 2900); c3.clear(C("#7a8a78")); L3 = lambda t, x, y: label(c3, t, x, y, 28)
    label(c3, "ADDED FOR THE DIRECTOR'S REQUEST LIST", Wd / 2, 60, 34)
    G.draw(c3, "slide", 380, 330, .7, title="THE PLAN", bullets=("Step 1: poison", "Step 2: ???", "Step 3: empire")); L3("slide", 380, 580)
    G.draw(c3, "tracking", 1060, 340, .62, title="FLEET STATUS", steps=(("Left Sinope", True), ("At sea", True), ("Arrived", "x"))); L3("tracking", 1060, 580)
    G.draw(c3, "price_tag", 280, 760, .8, text="70 SHIPS"); L3("price_tag", 260, 880)
    G.draw(c3, "status_line", 760, 730, .7, label="STATUS:", value="IMMUNE-ISH"); L3("status_line", 760, 880)
    G.draw(c3, "no_sign", 1250, 740, .8, inner=G.ICONS["bottle"]); L3("no_sign", 1250, 880)
    G.draw(c3, "button_prompt", 380, 1110, .72, question="SURRENDER?", cursor=2); L3("button_prompt", 380, 1300)
    G.draw(c3, "bubble", 1040, 1010, .75, kind="thought", icons=("bottle", "=", "crown")); L3("bubble: thought + icons", 1040, 1170)
    G.draw(c3, "bubble", 1040, 1260, .65, kind="speech", text="NOPE", icons=()); L3("bubble: speech", 1040, 1360)
    for i, ic in enumerate(G.ICONS): c3.save(); c3.translate(150 + i * 160, 1500); G.ICONS[ic](c3, 50); c3.restore()
    L3("ICONS: " + ", ".join(G.ICONS), Wd / 2, 1600)
    G.draw(c3, "puff", 170, 1760, .9); G.draw(c3, "speed_lines", 520, 1760, .8); G.draw(c3, "sound_word", 760, 1770, .8, text="thud"); G.draw(c3, "heat_lines", 1000, 1820, .8)
    G.draw(c3, "tally", 1180, 1720, .6, n=7); L3("puff, speed_lines, sound_word, heat_lines, tally", Wd / 2, 1880)
    G.draw(c3, "hang_tag", 200, 1950, .9, text="DO NOT EAT"); G.draw(c3, "carved", 640, 2040, .62, text="HERE LIES A TASTER")
    G.draw(c3, "wanted", 1220, 2300, .62, who="pompey", expr="smug", reward="REWARD: PONTUS"); L3("hang_tag, carved, wanted", 600, 2260)
    G.draw(c3, "big_word", 560, 2420, .8, text="WAR: OVER", col=G.GOLD); G.draw(c3, "notification", 560, 2700, .8, app="MESSENGER", text="Rome declared war", who="sulla"); L3("big_word, notification", 560, 2850)
    # join
    a = to_np(s1); b = to_np(s2); c_ = to_np(s3); full = np.vstack([a, b, c_])
    cv2.imwrite(out("gag_kit_sheet.jpg"), cv2.cvtColor(full, cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    cv2.imwrite(out("gag_kit_sheet_phone.jpg"), cv2.resize(cv2.cvtColor(full, cv2.COLOR_BGRA2BGR), (720, full.shape[0] // 2), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 85])

# ------------------------------------------------------------ four example frames (1080 x 1920, graded, caption band y 1290-1440 left free)
def finish_frame(surf, name):
    buf = to_np(surf); grade.apply(buf, "gag"); cv2.imwrite(out(name), cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92]); return buf

def frame_chat():
    """the peace of Dardanus (85 BC): Sulla's terms as a chat; the king's side-eye at the phone"""
    s, c = new_frame(); P = throne_hall(c)
    actor(c, "mith_king", 370, 880, 1.9, view="34", face=1, pose="hold", expr="side_eye", eyes=("side_r", "side_r"))
    G.reaction_fx(c, 370, 880, 1.9, "drop", side=-1)
    if P.get("front"): P["front"](c)
    M.finish(c)
    G.put(c, G.sprite("chat_screen", s=.78, contact="SULLA", who="sulla", expr="stern", msgs=(("them", "Pay 2,000 talents."), ("them", "And 70 ships."), ("me", "k")), seen=True, typing=True), 760, 640)
    return finish_frame(s, "frame_chat.jpg")

def frame_score():
    """the three Mithridatic wars as a scoreboard over the battlefield; the king sweats, a legionary smug"""
    s, c = new_frame(); P = battlefield(c)
    actor(c, "legionary", 820, 1000, 1.45, view="34", face=-1, pose="spear", hold="pilum", expr="smug_sparkle"); G.reaction_fx(c, 820, 1000, 1.45, "smug_sparkle", side=-1)
    actor(c, "mith_king", 300, 1010, 1.75, view="34", face=1, pose="cower", expr="sweat"); G.reaction_fx(c, 300, 1010, 1.75, "sweat", side=-1)
    if P.get("front"): P["front"](c)
    M.finish(c)
    G.put(c, G.sprite("scoreboard", s=.92, left="ROME", right="PONTUS", a=2, b=1, sub="WARS WON"), 540, 330)
    return finish_frame(s, "frame_score.jpg")

def frame_stamp():
    """the king's antidote recipe (Pliny: 54 ingredients) gets a stamp; the taster behind with a tiny tear"""
    s, c = new_frame(); P = poison_workshop(c)
    actor(c, "taster", 880, 880, 1.2, view="34", face=-1, pose="hold", hold="cup", expr="tiny_tear"); G.reaction_fx(c, 880, 880, 1.2, "tiny_tear", side=-1)
    actor(c, "mith_king", 250, 790, 1.7, view="34", face=1, pose="point", expr="smug")
    if P.get("front"): P["front"](c)
    M.finish(c)
    G.put(c, G.sprite("certificate", s=.8, rot=-3, title="RECIPE", kind="THE ANTIDOTE", name="54 ingredients", line="tested on: the taster"), 540, 360)
    G.put(c, G.sprite("stamp", s=.7, text="APPROVED", col="#c62a2a", rot=-10), 650, 548)
    return finish_frame(s, "frame_stamp.jpg")

def frame_deadpan():
    """the taster stares at us after 'and the king felt fine'"""
    s, c = new_frame(); P = poison_workshop(c)
    actor(c, "mith_king", 250, 700, .95, view="34", face=1, pose="drink", hold="poison_drink", expr="smug")
    actor(c, "taster", 600, 760, 2.15, view="front", face=-1, pose="hold", hold="cup", expr="deadpan")
    if P.get("front"): P["front"](c)
    M.finish(c)
    G.put(c, G.sprite("freeze_tag", s=.85, name="THE TASTER", job="Job: drinks first", problem="Problem: this"), 540, 250)
    return finish_frame(s, "frame_deadpan.jpg")

def frames():
    t = time.time(); bufs = [f() for f in (frame_chat, frame_score, frame_stamp, frame_deadpan)]
    row = np.hstack([cv2.resize(cv2.cvtColor(b, cv2.COLOR_BGRA2BGR), (540, 960), interpolation=cv2.INTER_AREA) for b in bufs])
    cv2.imwrite(out("gag_frames_4.jpg"), row, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("frames", round(time.time() - t, 1), "s")

if __name__ == "__main__":
    what = sys.argv[1:] or ["sheet", "frames"]
    if "sheet" in what: sheet()
    if "frames" in what: frames()
