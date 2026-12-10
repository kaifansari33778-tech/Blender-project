"""Hand sheet for the Musashi kit: every hand pose on a sleeved forearm, drawn at 2x, from a given kit file (so a backup can be drawn the same way).
Run: python musashi_hands_sheet.py <kit .py path> <out.png>   (one process per kit: each kit patches doodle in place)"""
import os, sys, importlib.util, math
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT)
import importlib.machinery; K = importlib.machinery.SourceFileLoader("ms_kit", sys.argv[1]).load_module()
import skia, numpy as np, cv2, doodle
POSES = [("open", None), ("fist", None), ("point", None), ("thumb", None), ("pinch", None), ("flat", None),
         ("grip", ("katana", -60, 300)), ("grip", ("stick", -80, 300)), ("grip", ("oar", 30, 300)), ("brush", ("brush", -70, 150)), ("grip", ("bokken", 112, 300))]
PW, PH, Z = 330, 400, 2
def main(out):
    n = len(POSES); W = PW * Z * 4; H = PH * Z * math.ceil(n / 4)
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.Color(222, 214, 196))
    font = skia.Font(skia.Typeface.MakeFromFile("C:/Windows/Fonts/arialbd.ttf"), 40)
    for k, (kind, prop) in enumerate(POSES):
        ox, oy = (k % 4) * PW * Z, (k // 4) * PH * Z
        c.save(); c.translate(ox, oy); c.scale(Z, Z)
        hold = None
        if prop: hold = (lambda c_, x, y, a, p=prop: K.blade_draw(c_, x, y, p[1], p[2], p[0]))
        doodle.draw_arm(c, [(40, 60), (120, 150), (190, 230)], sleeve=K.INDIGO, hand=kind, w=70, hand_scale=.9, tint="#c4bfd9", reach=1.0, hold=hold)
        c.restore()
        c.drawString(kind + (" + " + prop[0] if prop else ""), ox + 20, oy + PH * Z - 24, font, skia.Paint(Color=skia.Color(40, 30, 40)))
    a = np.ascontiguousarray(sf.makeImageSnapshot().toarray()[:, :, :3]); cv2.imwrite(out, a)
main(sys.argv[2])
