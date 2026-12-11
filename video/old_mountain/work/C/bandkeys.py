"""band test on keys (heads, hands, jupan boxes) of every C state at the shot's largest camera scale from the beats:
python3 bandkeys.py 7:B7 8:B8 ... (shot:bake). Prints each key that lands in y 1290-1440 on screen."""
import sys, json
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build")
import render, shots_C as S
BJ = json.load(open("/home/user/Blender-project/video/old_mountain/beats_full.json"))["shots"]
for a in sys.argv[1:]:
    sid, bn = a.split(":"); B = getattr(S, bn)
    cams = BJ[sid]["camera"]; s = max(c.get("scale", 1) for c in cams); cx, cy = cams[0].get("cx", 540), cams[0].get("cy", 960)
    bad = []
    for stt, fn in B.b.items():
        try: d = fn()
        except Exception as e: print(sid, stt, "ERR", repr(e)[:100]); continue
        for k in d.get("keys", []):
            x, y, r = k[:3]
            y0, y1 = (k[3][1], k[3][3]) if len(k) > 3 else (y - r, y + r)
            t, b = cy + s * (y0 - cy), cy + s * (y1 - cy)
            if b > 1290 and t < 1440 and 0 < x < 1080: bad.append((stt, int(x), int(y), int(r), int(t), int(b)))
    print(sid, "scale %.3f" % s, "HITS" if bad else "clear", bad[:8], flush=True)
