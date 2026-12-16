"""Full video. Shots are anchored to WORD INDEXES in ../words.json, so a new voice
recording of the same script only needs new word timings.

python full.py still <frame> ...      -> v3/_f_<frame>.jpg
python full.py shot <n> [k]           -> k evenly spaced stills of shot n in v3/_shot<n>.jpg
python full.py part <f0> <f1> <out>   -> silent mp4 of frames f0..f1
python full.py sheet                  -> 2 stills per shot contact sheets
"""
import sys, json, os, subprocess
import numpy as np, cv2
from engine import *

WORDS = [(x['w'], x['s'], x['e']) for x in json.load(open('../words.json'))]
AUDIO_LEN = float(open('../audio_len.txt').read()) if os.path.exists('../audio_len.txt') else WORDS[-1][2] + 0.6
LEAD = 0.10


class Ctx:
    def __init__(self, t0, cap_y):
        self.t0 = t0
        self.f0 = int(round(t0 * FPS))
        self.cap_y = cap_y
        self.now = t0

    def h(self, i):
        """Local frame at which word i starts."""
        return int(round(WORDS[i][1] * FPS)) - self.f0

    def words(self, i0, i1):
        return WORDS[i0:i1]


def build_timeline():
    import glob, importlib                                      # every shots_*.py beside this file
    table = []                                                  # (first word index, fn, caption y)
    for p in sorted(glob.glob('shots_*.py')):
        table += importlib.import_module(p[:-3]).SHOTS
    table.sort(key=lambda r: r[0])
    out = []
    for k, (wi, fn, cy) in enumerate(table):
        t0 = 0.0 if k == 0 else WORDS[wi][1] - LEAD
        out.append([t0, fn, cy, wi])
    return out


TL = build_timeline()
N = int(round(AUDIO_LEN * FPS))

# caption groups: up to 3 words, broken at punctuation and at shot starts
_starts = {r[3] for r in TL}
GROUPS, cur = [], []
for i, w in enumerate(WORDS):
    if cur and i in _starts:
        GROUPS.append(cur)
        cur = []
    cur.append(w)
    if len(cur) == 3 or w[0][-1] in '.,!?':
        GROUPS.append(cur)
        cur = []
if cur:
    GROUPS.append(cur)


def captions(fxl, now, y, t_shot):
    import skia
    from fx import FONT_BIG, INK
    grp = None
    for g in GROUPS:
        if g[0][1] - 0.02 <= now < g[-1][2] + 0.25 and g[-1][2] > t_shot + 0.05:
            grp = g
    if grp is None:
        return
    font = skia.Font(FONT_BIG, 76)
    txt = [w[0].strip('.,!?').upper() for w in grp]
    wd = [font.measureText(t) for t in txt]
    gap = 24
    x = W / 2 - (sum(wd) + gap * (len(wd) - 1)) / 2
    cur_i = max([i for i, w in enumerate(grp) if w[1] <= now], default=0)
    for i, (t, w) in enumerate(zip(txt, wd)):
        if grp[i][1] <= now + 0.02:
            col = (255, 214, 64) if i == cur_i else (255, 255, 255)
            pop = 0.8 + 0.2 * ease_out_back(max(0.0, now - grp[i][1]) * FPS / 7.0, 2.4)
            fxl.c.save()
            fxl.c.translate(x + w / 2, y)
            fxl.c.scale(pop, pop)
            blob = skia.TextBlob.MakeFromString(t, font)
            fxl.c.drawTextBlob(blob, -w / 2, 26, fxl._paint(INK, 1, 18))
            fxl.c.drawTextBlob(blob, -w / 2, 26, fxl._paint(skia.Color(*col), 1))
            fxl.c.restore()
        x += w + gap


def shot_of(f):
    i = max(k for k, r in enumerate(TL) if int(round(r[0] * FPS)) <= f)
    f0 = int(round(TL[i][0] * FPS))
    f1 = int(round(TL[i + 1][0] * FPS)) if i + 1 < len(TL) else N
    return i, f0, f1 - f0


def frame(f, caps=True):
    i, f0, n = shot_of(f)
    t0, fn, cy, wi = TL[i]
    C = Ctx(t0, cy)
    C.now = f / FPS
    out = fn(f - f0, n, C)
    img, z = out if isinstance(out, tuple) else (out, 1.0)
    u = (f - f0) / max(1, n - 1)
    z *= 1 + 0.035 * (1 - (1 - u) ** 2)                        # camera always drifting in, quicker at the start
    img = cam(np.clip(img[..., :3], 0, 1), z)
    img = grade(img)
    if caps and C.cap_y:
        fxl = FX()
        captions(fxl, C.now, C.cap_y, t0)
        img = fx_over(img, fxl.done())
    return np.clip(img, 0, 1)


def save(img, path, q=90):
    cv2.imwrite(path, cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, q])


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'still':
        for f in map(int, sys.argv[2:]):
            save(frame(f), f'v3/_f_{f:04d}.jpg')
    elif cmd == 'shot':
        tiles = []
        for sn in sys.argv[2].split(','):
            k = int(sys.argv[3]) if len(sys.argv) > 3 else 4
            row = [r for r in TL if getattr(r[1], 'num', None) == int(sn)]
            f0 = int(round(row[0][0] * FPS))
            n = shot_of(f0)[2]
            tiles += [cv2.resize((frame(f0 + int(u * (n - 1)))[..., ::-1] * 255).astype(np.uint8), (270, 480)) for u in np.linspace(0.04, 0.96, k)]
        rows = [np.concatenate(tiles[i:i + 8] + [np.zeros_like(tiles[0])] * (8 - len(tiles[i:i + 8])), 1) for i in range(0, len(tiles), 8)]
        cv2.imwrite('v3/_shots.jpg', np.concatenate(rows, 0), [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif cmd == 'part':
        f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write((frame(f) * 255).astype(np.uint8).tobytes())
            if f % 60 == 0:
                print('frame', f, flush=True)
        p.stdin.close()
        p.wait()
        print('done', out, flush=True)
    elif cmd == 'info':
        for r in TL:
            print(getattr(r[1], 'num', '?'), round(r[0], 2), WORDS[r[3]][0])
        print('N', N)
