"""sheet_A from the RENDERED parts: per shot first+3, middle, last-3 and every swap frame; the gates printed on the sheet and to stdout"""
import sys, os, re, json, glob, subprocess
sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import numpy as np, cv2
import shotutil as U
from PIL import Image, ImageDraw, ImageFont
ROOT = "/home/user/Blender-project/video/friends"
MINE = [1, 2, 3, 4, 24, 25, 26, 45, 46, 47, 48, 49, 50, 51, 52]
RED = {3: (229, 312), 24: (2133, 2236), 51: (4787, 4897)}
_d = json.load(open(ROOT + "/shotlist_full.json")); _d = _d["shots"] if isinstance(_d, dict) else _d
sh = {s["id"]: s for s in _d if isinstance(s.get("id"), int)}
swaps = {}
for ln in open(ROOT + "/work/choreo/swaps_full.txt"):
    m = re.match(r"(\d+):(.*)", ln.strip())
    if m: swaps[int(m.group(1))] = sorted(set(int(x) for x in re.findall(r"(?:^|;)\s*(\d+)\s", m.group(2))))
def field(img):
    """red_field on the FIELD behind the word: the caption's own red and white letters and the near-black outline left out"""
    reg = img[U.CAP[0]:U.CAP[1], 200:880].reshape(-1, 3).astype(np.float32)
    keep = ~(((reg[:, 0] - reg[:, 1]) > 120) | (reg.min(1) > 215) | (reg.max(1) < 28)); r = reg[keep]
    return round(float((r @ np.float32([.2126, .7152, .0722])).mean()), 1), round(float((r[:, 0] - r[:, 2]).mean()), 1)

def part_of(f0, f1):
    p = ROOT + "/build/out/parts/p%05d_%05d.mp4" % (f0, f1)
    return p if os.path.exists(p) else None
def read_all(p):
    cap = cv2.VideoCapture(p); out = []
    while True:
        ok, fr = cap.read()
        if not ok: break
        out.append(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
    return out
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
rows = []; report = []
for n in MINE:
    s = sh[n]; f0, f1 = s["f0"], s["f1"]; p = part_of(f0, f1)
    if not p: report.append("shot %d: NO PART %d-%d" % (n, f0, f1)); continue
    fr = read_all(p)
    if len(fr) != f1 - f0: report.append("shot %d: part has %d frames, want %d" % (n, len(fr), f1 - f0))
    pick = [f0 + 3, (f0 + f1) // 2, f1 - 4] + [f for f in swaps.get(n, []) if f0 <= f < f1]
    pick = sorted(set(min(max(f0, q), f0 + len(fr) - 1) for q in pick))
    small = [cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA) for a in fr]
    ghosts = U.ghost_scan(small, f0=f0)
    pops = []
    for i in range(1, len(small) - 1):
        a, b, c = [x.astype(np.int16) for x in small[i - 1:i + 2]]
        dab = (np.abs(a - b).max(axis=2) > 60).sum(); dac = (np.abs(a - c).max(axis=2) > 60).sum()
        if dab > 1500 and dac < dab * .2: pops.append(f0 + i)
    mid = fr[len(fr) // 2]
    bl = U.blacks(mid); fg = U.flat_gate(cv2.resize(mid, (540, 960)))
    brows = sorted(set(sum([U.black_rows(fr[q - f0]) for q in pick], [])))
    red = None
    if n in RED:
        r0, r1 = RED[n]; qs = range(max(r0, f0), min(r1, f0 + len(fr) - 1), 6)
        vals = [U.red_field(fr[q - f0]) for q in qs]; fv = [field(fr[q - f0]) for q in qs]
        red = ("with caption", max(v[0] for v in vals), max(v[1] for v in vals), "field only", max(v[0] for v in fv), max(v[1] for v in fv))
    line = "shot %d f%d-%d: blacks %s flat %.3f black_rows %s ghosts %s pops %s%s" % (n, f0, f1, bl, fg, brows[:6] or "[]", ghosts[:4] or "[]",
            pops[:6] or "[]", ("  red_field(max luma, max r-b) %s" % (red,)) if red else "")
    report.append(line); print(line, flush=True)
    tiles = []
    for q in pick:
        t = Image.fromarray(cv2.resize(fr[q - f0], (270, 480), interpolation=cv2.INTER_AREA)); d = ImageDraw.Draw(t)
        d.rectangle((0, 0, 270, 28), fill=(0, 0, 0)); d.text((6, 2), "%d f%d%s" % (n, q, " swap" if q in swaps.get(n, []) else ""), fill=(255, 220, 120), font=F)
        tiles.append(t)
    row = Image.new("RGB", (270 * 8, 480 * ((len(tiles) + 7) // 8) + 34), (20, 18, 22)); d = ImageDraw.Draw(row)
    d.text((6, 4), line[:190], fill=(230, 230, 230), font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16))
    for i, t in enumerate(tiles): row.paste(t, ((i % 8) * 270, 34 + (i // 8) * 480))
    rows.append(row)
H = sum(r.height for r in rows) + 60
S = Image.new("RGB", (2160, H), (16, 14, 18)); ImageDraw.Draw(S).text((10, 14), "friends sheet_A (from rendered parts): shots " + ", ".join(map(str, MINE)), fill=(255, 255, 255), font=F)
y = 60
for r in rows: S.paste(r, (0, y)); y += r.height
S.save(ROOT + "/sheets/sheet_A.jpg", quality=80)
print("\n".join(r for r in report if "NO PART" in r or "want" in r))
