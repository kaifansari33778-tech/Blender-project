"""Artist A's sheet, made from the RENDERED parts (out/parts/pXXXXX_XXXXX.mp4): every A shot at first+3, middle, last-3 and at every
swap frame (work/choreo/swaps_full.txt). Each tile carries its frame, shot, the blacks numbers (luma p0.5, darkest 2 % per channel) and the
flat gate; the header carries the black-rows scan (every frame of every A part), the pop scan (timeline drawings, A -> B -> A within 3 f)
and the pass/fail counts. Writes sheets/sheet_A.jpg (+ sheet_A_small.jpg) and prints the table.
python3 build/work/A/sheet_A.py"""
import os, sys, re, glob, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, BUILD)
sys.path.insert(0, os.path.abspath(os.path.join(BUILD, '..', '..', '..', 'agents', 'artist', 'kit')))
import shotutil as U
import timeline as TLM
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(BUILD, ".."))
SHOTS = [1, 2, 3, 4, 5, 6, 9, 10, 11, 39, 40, 41, 59, 60]
PARTS = os.path.join(BUILD, "out", "parts")
OUT = os.path.join(ROOT, "sheets")
# the local timing overrides (shots_A.py header): where each fix lands, so the sheet shows it
EXTRA = {1: [50], 2: [100, 112], 6: [553, 559], 10: [952, 963], 60: [5852, 5864]}

def swaps():
    d = {}
    for ln in open(os.path.join(ROOT, "work", "choreo", "swaps_full.txt"), encoding="utf-8"):
        m = re.match(r"^(\d+):\s*(.*)$", ln.strip())
        if not m: continue
        d[int(m.group(1))] = sorted({int(x) for x in re.findall(r"(?:^|; )(\d+) \w", m.group(2))})
    return d

def part_for(f0, f1):
    p = os.path.join(PARTS, "p%05d_%05d.mp4" % (f0, f1))
    return p if os.path.exists(p) else None

def read_all(path):
    cap = cv2.VideoCapture(path); fr = []
    while True:
        ok, x = cap.read()
        if not ok: break
        fr.append(x)
    return fr

def main():
    tl = TLM.Timeline(); sw = swaps()
    import doodle                                         # the ghost scan (lead): run every A shot function on every frame with frame() replaced by a recorder; a frame that draws one layer in
    # two states, or any pose layer at 30-70 % opacity, is a dissolve between poses
    import skia, shots_A as SA
    rec = []
    real = SA.frame
    SA.frame = lambda c, st, S, items, after=None, pan=None: rec.append(list(items))
    cv = skia.Surface(SA.W, SA.H).getCanvas()
    ghosts = []
    try:
        for s in tl.shots:
            try: sid = int(s.id)
            except (TypeError, ValueError): continue
            if sid not in SHOTS: continue
            for f in range(s.f0, s.f1):
                rec.clear(); SA.SHOTS[sid](cv, f, tl.state(f))
                for items in rec:
                    seen = {}
                    for it in items:
                        nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
                        if nm in ("fg", "blades", "clack", "bank", "grass"): continue
                        a = float(kw.get("alpha", 1.0))
                        if .3 <= a <= .7: ghosts.append((sid, f, nm, round(a, 2)))
                        seen.setdefault(nm, set()).add(repr(stt))
                    for nm, ss in seen.items():
                        if len(ss) > 1 and nm in ("old",): ghosts.append((sid, f, nm, "two states"))
    finally:
        SA.frame = real
    # the sheet's labels use the kit's font folder (doodle.FONTS), as the frames do
    font = ImageFont.truetype(os.path.join(doodle.FONTS, "arialbd.ttf"), 22)
    tiles, rows, blackrows, missing = [], [], [], []
    for s in tl.shots:
        try: sid = int(s.id)
        except (TypeError, ValueError): continue
        if sid not in SHOTS: continue
        path = part_for(s.f0, s.f1)
        if not path: missing.append(sid); continue
        fr = read_all(path)
        for i, x in enumerate(fr):                       # black-rows scan: any full row or column near-black at the frame edge
            g = x.max(axis=2)
            if (g[:4].max(axis=1) < 10).any() or (g[-4:].max(axis=1) < 10).any() or (g[:, :4].max(axis=0) < 10).any() or (g[:, -4:].max(axis=0) < 10).any():
                blackrows.append(s.f0 + i)
        want = sorted({s.f0 + 3, (s.f0 + s.f1) // 2, s.f1 - 4} | {f for f in sw.get(sid, []) + EXTRA.get(sid, []) if s.f0 <= f < s.f1})
        for f in want:
            x = fr[min(len(fr) - 1, f - s.f0)]; rgb = cv2.cvtColor(x, cv2.COLOR_BGR2RGB)
            bl = U.blacks(rgb); fg = U.flat_gate(rgb)
            ok = bl[0] <= 13 and max(bl[1]) < 20 and bl[2] <= 6 and fg < .04
            rows.append((sid, f, bl, fg, ok)); tiles.append((sid, f, rgb, bl, fg, ok))
    def drawing_at(f):
        st = tl.state(f); return {a: (v or {}).get("drawing") for a, v in (st.get("actors") or {}).items()}
    pops = []
    for s in tl.shots:
        try: sid = int(s.id)
        except (TypeError, ValueError): continue
        if sid in SHOTS:
            acts = list((tl.state(s.f0).get("actors") or {}).keys())
            pops += [(sid,) + p for p in U.pop_scan(drawing_at, s.f0, s.f1, acts)]
    # the sheet
    tw, th = 360, 640; cols = 8; n = len(tiles); rws = (n + cols - 1) // cols; head = 230
    sheet = Image.new("RGB", (cols * tw, head + rws * (th + 70)), (24, 24, 28)); d = ImageDraw.Draw(sheet)
    npass = sum(1 for r in rows if r[4])
    lines = ["old_mountain - Artist A - shots %s - from the rendered parts in build/out/parts" % ", ".join(map(str, SHOTS)),
             "tiles: first+3, middle, last-3 and every swap frame.  PASS %d / %d  (luma p0.5 <= 13, darkest 2%% each < 20, tint <= 6, flat gate < 4%%)" % (npass, len(rows)),
             "black-rows scan (every frame, edge rows/cols max < 10): %s" % ("CLEAN" if not blackrows else "%d frames: %s" % (len(blackrows), blackrows[:20])),
             "pop scan (A->B->A within 3 f): %s" % ("CLEAN" if not pops else pops[:12]),
             "ghost scan (every frame: a pose layer at 30-70 %% opacity or drawn in two states): %s" % ("CLEAN" if not ghosts else "%d: %s" % (len(ghosts), ghosts[:8])),
             "missing parts: %s" % (missing or "none")]
    for i, t in enumerate(lines): d.text((20, 20 + i * 40), t, fill=(235, 235, 235), font=font)
    for k, (sid, f, rgb, bl, fg, ok) in enumerate(tiles):
        x0, y0 = (k % cols) * tw, head + (k // cols) * (th + 70)
        sheet.paste(Image.fromarray(rgb).resize((tw - 8, th - 8), Image.LANCZOS), (x0 + 4, y0 + 4))
        col = (150, 230, 150) if ok else (255, 120, 110)
        d.text((x0 + 8, y0 + th), "shot %d  f%d" % (sid, f), fill=(235, 235, 235), font=font)
        d.text((x0 + 8, y0 + th + 30), "p0.5 %.0f  2%% %s  flat %.1f%%" % (bl[0], "/".join("%.0f" % v for v in bl[1]), fg * 100), fill=col, font=font)
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, "sheet_A.jpg"), quality=88)
    sm = sheet.resize((sheet.width // 3, sheet.height // 3), Image.LANCZOS); sm.save(os.path.join(OUT, "sheet_A_small.jpg"), quality=85)
    for t in lines: print(t)
    for r in rows: print("shot %2d f%5d  blacks %s  flat %.4f  %s" % (r[0], r[1], r[2], r[3], "ok" if r[4] else "FAIL"))

if __name__ == "__main__":
    main()
