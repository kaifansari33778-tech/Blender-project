"""lookdev/sheet.jpg: our four lookdev frames beside reference crops (pair_0, pair_2), then the same at phone size 270x480"""
import os, cv2, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); LD = os.path.join(ROOT, "lookdev")
FR = os.path.join(ROOT, "..", "..", "agents", "artist", "frames")
ours = [("a shot 1 forest", "a_shot01_forest.png"), ("b shot 8 rim", "b_shot08_rim_jeer.png"),
        ("c shot 17 pit", "c_shot17_pit_up.png"), ("d moral", "d_moral_person_pit.png")]
refs = []
for n in (0, 2):
    im = cv2.imread(os.path.join(FR, "pair_%d.jpg" % n)); h, w = im.shape[:2]
    refs += [("REF pair_%d L" % n, im[:, :w // 2]), ("REF pair_%d R" % n, im[:, w // 2:])]
refs.append(("REF crab frame2", cv2.imread(os.path.join(ROOT, "..", "crab_pulls", "lookdev", "frame2_climb.png"))))
panels = [(t, cv2.imread(os.path.join(LD, f))) for t, f in ours] + refs
def fit(im, W_, H_):
    h, w = im.shape[:2]; s = max(W_ / w, H_ / h); r = cv2.resize(im, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    y0 = (r.shape[0] - H_) // 2; x0 = (r.shape[1] - W_) // 2; return r[y0:y0 + H_, x0:x0 + W_]
PW, PH, G = 540, 960, 16
SW, SH = 270, 480
cols = len(panels)
Wt = cols * PW + (cols + 1) * G; Ht = 60 + PH + 60 + SH + 3 * G
sheet = np.full((Ht, Wt, 3), 245, np.uint8)
for i, (t, im) in enumerate(panels):
    x = G + i * (PW + G)
    sheet[60:60 + PH, x:x + PW] = fit(im, PW, PH)
    cv2.putText(sheet, t, (x + 4, 42), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (40, 30, 40), 2, cv2.LINE_AA)
    xs = x + (PW - SW) // 2; ys = 60 + PH + 60
    sheet[ys:ys + SH, xs:xs + SW] = fit(im, SW, SH)
cv2.putText(sheet, "phone size 270x480", (G, 60 + PH + 44), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (40, 30, 40), 2, cv2.LINE_AA)
cv2.imwrite(os.path.join(LD, "sheet.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90]); print("ok sheet", sheet.shape)
