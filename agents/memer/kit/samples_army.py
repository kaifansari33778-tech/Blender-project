"""Before/after meme samples on real frames of video/army/build/out/army_full_v2.mp4 (Memer, 2026-12-09).
usage: python samples_army.py            -> video/army/work/meme_samples/*.png + sheet.jpg
Frames are taken from the finished, graded, captioned file (before/f<frame>.png). In production the device is
drawn inside the shot, before the grade and the caption; here it is composited on the graded frame."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
import memekit as M

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "video", "army", "work", "meme_samples")
BEF = os.path.join(OUT, "before")

NOCAP = os.path.join(OUT, "nocap")
def load(fr): return np.array(Image.open(os.path.join(BEF, "f%d.png" % fr)).convert("RGB"))
def clean(fr):
    """the same frame rendered with build/render.py still F OUT --nocap (picture + grade, no caption)"""
    return np.array(Image.open(os.path.join(NOCAP, "f%d.png" % fr)).convert("RGB"))

_CAP = None
def caption_on(arr, fr):
    """the house caption drawn on top, as the renderer does after the picture"""
    global _CAP
    import skia
    if _CAP is None:
        b = os.path.join(ROOT, "video", "army", "build"); sys.path.insert(0, b)
        here = os.getcwd(); os.chdir(os.path.join(ROOT, "video", "army"))
        try:
            import captions as CAPM
            _CAP = CAPM.Captions(shotlist=os.path.join(ROOT, "video", "army", "shotlist_full.json"), end_card_from=5441)
        finally: os.chdir(here)
    return M.render(arr, lambda c, bg: _CAP.draw(c, fr))

# id, frame, time, line spoken, device, the local frame shown, draw function
def S():
    out = []
    a = clean(948); P = M.palette(a)
    out.append(("A", 948, "15.8 s", "300 SPARTANS (they combed their hair before the fight)", "aura_pop", a,
                lambda c, bg: M.aura_pop(c, 30, 760, 600, "+1000", "AURA", target=(250, 800), pal=P)))
    a = clean(4150); P = M.palette(a)
    out.append(("B", 4150, "69.2 s", "THE REST RAN", "freeze_label", a,
                lambda c, bg: M.freeze_label(c, 40, bg, "YEP. THAT'S ROBBER 37.", target=(590, 765), rx=130, ry=170, strip_y=330, from_side=1, pal=P)))
    a = clean(1258); P = M.palette(a)
    out.append(("C", 1258, "21.0 s", "THE WORLD HAD EVER SEEN", "verdict_stamp", a,
                lambda c, bg: M.verdict_stamp(c, 30, 650, 440, "CAP", size=104, claim=("2,600,000", 540, 280, 120, "HERODOTUS: THE PERSIAN ARMY"), pal=P)))
    a = clean(1990); P = M.palette(a)
    out.append(("D", 1990, "33.2 s", "KEPT BEATING THE OTTOMAN EMPIRE", "achievement", a,
                lambda c, bg: M.achievement(c, 40, "CASTLE STILL STANDING", "ACHIEVEMENT: 25 YEARS", y=200, icon="shield", pal=P)))
    a = clean(2470); P = M.palette(a)
    out.append(("E", 2470, "41.2 s", "...AND WENT HOME WITHOUT IT", "time_card", a,
                lambda c, bg: M.time_card(c, 40, bg, "FIVE MONTHS LATER...", y=720, pal=P)))
    a = clean(2400); P = M.palette(a)
    out.append(("F", 2400, "40.0 s", "TO CRUSH HIS CASTLE", "error_box", a,
                lambda c, bg: M.error_box(c, 40, "ERROR", "CASTLE NOT CRUSHED", ("RETRY", "GO HOME"), x=560, y=560, copies=2, hot=1, pal=P)))
    a = clean(2880); b = clean(3030); P = M.palette(b)
    ti, bi = M.to_image(a), M.to_image(b)
    out.append(("G", 2880, "47.8 s", "NO SCOPE, AND SNOW IN HIS MOUTH", "split_choice", a,
                lambda c, bg: M.split_choice(c, 40, ti, bi, "SCOPE", "SNOW", top_box=(20, 300, 1040, 603), bot_box=(0, 560, 1000, 1084), pal=P)))
    a = clean(4290); P = M.palette(a)
    out.append(("H", 4290, "71.5 s", "AND NUMBER ONE, LACHHIMAN GURUNG (stopwatch in overtime)", "stare_zoom", a,
                lambda c, bg: M.stare_zoom(c, 30, bg, focus=(560, 560), k=1.5, pal=P)))
    a = clean(1500); P = M.palette(a)
    out.append(("I", 1500, "25.0 s", "UNTIL A TRAITOR", "sarcastic_label", a,
                lambda c, bg: M.sarcastic_label(c, 40, "JUST A LOCAL / TOUR GUIDE", 330, 250, (690, 235), pal=P)))
    a = clean(3925); P = M.palette(a)
    out.append(("J", 3925, "65.4 s", "HIS KUKRI", "deep_fry", a,
                lambda c, bg: M.deep_fry(c, 1, bg, focus=(330, 420), pal=P)))
    return out

def main():
    rows = []
    for sid, fr, t, line, dev, arr, fn in S():
        after = caption_on(M.render(arr, fn), fr)
        arr = load(fr)
        Image.fromarray(arr).save(os.path.join(OUT, "%s_%s_before.png" % (sid, dev)))
        Image.fromarray(after).save(os.path.join(OUT, "%s_%s_after.png" % (sid, dev)))
        rows.append((sid, fr, t, line, dev, arr, after)); print(sid, dev, "ok")
    # contact sheet: pairs, 2 pairs per row, labelled
    w, h = 360, 640; lab = 64
    fb = ImageFont.truetype("arialbd.ttf", 22); fs = ImageFont.truetype("arial.ttf", 17)
    cols = 2; nr = (len(rows) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (2 * w + 30), nr * (h + lab) + 70), (18, 16, 20)); d = ImageDraw.Draw(sheet)
    d.text((14, 18), "MEME SAMPLES IN OUR STYLE - army_full_v2.mp4 - left BEFORE, right AFTER (proposals only)", fill=(255, 224, 138), font=fb)
    for k, (sid, fr, t, line, dev, arr, after) in enumerate(rows):
        x = (k % cols) * (2 * w + 30); y = 70 + (k // cols) * (h + lab)
        sheet.paste(Image.fromarray(arr).resize((w, h), Image.LANCZOS), (x, y + lab))
        sheet.paste(Image.fromarray(after).resize((w, h), Image.LANCZOS), (x + w, y + lab))
        d.text((x + 6, y + 6), "%s  %s   frame %d (%s)" % (sid, dev, fr, t), fill=(255, 224, 138), font=fb)
        d.text((x + 6, y + 36), '"%s"' % line, fill=(230, 230, 230), font=fs)
    sheet.save(os.path.join(OUT, "sheet.jpg"), quality=88)

if __name__ == "__main__":
    main()
