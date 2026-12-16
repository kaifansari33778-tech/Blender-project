"""The Critic's measuring tool.

    python fingerprint.py reference              measure the five reference Shorts, write reference_ranges.json
    python fingerprint.py check <video.mp4>      measure one video and compare it with the reference ranges
    python fingerprint.py sheet <video.mp4> <out.jpg> [n]   contact sheet of n evenly spaced frames (default 24)
    python fingerprint.py strip <video.mp4> <t0> <dur> <out.jpg> [fps]   frame strip of one move (default 30 per second)
    python fingerprint.py pair <ours.mp4> <t> <ref.mp4> <t> <out.jpg>     one frame of ours beside one of the reference
    python fingerprint.py calibrate              leave each reference out in turn: how many measures a real reference "fails"
    python fingerprint.py flash <video.mp4>      flashes per second (whole frame and 3x4 blocks), black frames, frozen runs
    python fingerprint.py cuts <video.mp4> <out.jpg>      last frame before and first frame after every hard cut, side by side
    python fingerprint.py views <video.mp4> <t> <out.jpg>  one frame five ways: as is, phone size, grey, blurred, flipped

It measures only what a number can show: file, pace of cuts, how much moves, colour, line, captions, loudness.
It cannot judge drawing quality, appeal, humour, clarity or truth, and it cannot hear.
"""
import subprocess, json, sys, os, re, numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(HERE, "..", "..", "..", "reference", "shorts")
IDS = ["IQSpWEA1BL4", "2IoM5KZNTvQ", "Rt6JZNOGlwU", "vEt2gMQmBJo", "gnhlnzT18s8"]
RANGES = os.path.join(HERE, "reference_ranges.json")
W, H = 180, 320


def probe(v):
    p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v], capture_output=True, text=True).stdout)
    vs = next(s for s in p["streams"] if s["codec_type"] == "video"); au = [s for s in p["streams"] if s["codec_type"] == "audio"]
    num, den = map(int, vs["r_frame_rate"].split("/"))
    return dict(width=vs["width"], height=vs["height"], fps=num / den, cfr=vs["r_frame_rate"] == vs.get("avg_frame_rate"), pix=vs.get("pix_fmt"),
                colour=f"{vs.get('color_space')}/{vs.get('color_range')}", codec=vs["codec_name"], duration=float(p["format"]["duration"]),
                audio=bool(au), a_rate=int(au[0]["sample_rate"]) if au else 0, a_ch=au[0]["channels"] if au else 0)


def motion(v):
    """One pass at 180x320: per-frame share of the picture that changed (caption band left out), cuts, colour."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={W}:{H}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    prev = None; e = []; sat = []; val = []; dark = []; flat = []; hue = []; n = 0
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.int16)
        if prev is not None:
            d = np.abs(g - prev); pic = np.concatenate([d[:int(H * .62)], d[int(H * .78):]]); e.append((pic > 12).mean())
        prev = g
        if n % 30 == 0:
            hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); sat.append(hsv[..., 1].mean() / 2.55); val.append(hsv[..., 2].mean() / 2.55)
            dark.append((g < 45).mean() * 100)                                   # outline and black share
            gx = np.abs(np.diff(g, axis=1)); flat.append((gx < 4).mean() * 100)    # flat-fill share (neighbour pixels equal)
            m = hsv[..., 1] > 60
            hue.append(float(np.median(hsv[..., 0][m]) * 2) if m.sum() > 500 else -1)
        n += 1
    e = np.array(e); fps = 60.0
    still = e < .0015; cut = np.where((e > .45))[0]
    cuts = [c for k, c in enumerate(cut) if c > 12 and (k == 0 or c - cut[k - 1] > 8)]
    shots = np.diff([0] + cuts + [len(e)]) / fps
    holds = []; k = 0
    for s in still:
        if s: k += 1
        else:
            if k > 6: holds.append(k / fps)
            k = 0
    hue = np.array([h for h in hue if h >= 0])
    huejump = float(np.mean(np.minimum(np.abs(np.diff(hue)), 360 - np.abs(np.diff(hue))) > 25) * 100) if len(hue) > 2 else 0
    return dict(frames=n, shots=len(shots), shots_per_min=len(shots) / (n / fps) * 60, shot_median_s=float(np.median(shots)), shot_longest_s=float(shots.max()),
                first_cut_s=float(shots[0]), still_frames_pct=float(still.mean() * 100), longest_still_s=float(max(holds) if holds else 0),
                moving_area_pct=float(e[~still & (e < .45)].mean() * 100), big_moves_per_min=float(((e > .08) & (e < .45)).sum() / (n / fps) * 60 / 6),
                saturation=float(np.mean(sat)), brightness=float(np.mean(val)), dark_line_pct=float(np.mean(dark)), flat_fill_pct=float(np.mean(flat)),
                hue_changes_pct=huejump)


def captions(v):
    """4 frames a second at full size: white or red letters with a dark edge in the band y 1150-1560."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", "fps=4,scale=1080:1920,crop=1080:410:0:1150", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    n = 0; hs = []; tops = []; lines = []; cx = []; red = 0; have = 0
    while True:
        b = p.stdout.read(1080 * 410 * 3)
        if len(b) < 1080 * 410 * 3: break
        f = np.frombuffer(b, np.uint8).reshape(410, 1080, 3); n += 1
        white = (f.min(2) > 235).astype(np.uint8); r = ((f[..., 2] > 220) & (f[..., 1] < 50) & (f[..., 0] < 50)).astype(np.uint8)
        dk = cv2.dilate((f.max(2) < 40).astype(np.uint8), np.ones((9, 9), np.uint8))
        m = cv2.morphologyEx((white | r) & dk, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        if m.sum() < 600: continue
        ys = np.where(m.sum(1) > 12)[0]; xs = np.where(m.sum(0) > 3)[0]
        if len(ys) < 20: continue
        ls = []; s = ys[0]; pv = ys[0]
        for y in ys[1:]:
            if y - pv > 6: ls.append((s, pv)); s = y
            pv = y
        ls.append((s, pv)); ls = [l for l in ls if l[1] - l[0] > 25]
        if not ls: continue
        have += 1; hs += [l[1] - l[0] for l in ls]; tops.append(ls[0][0] + 1150); lines.append(len(ls)); cx.append((xs[0] + xs[-1]) / 2)
        red += int((r & dk).sum() > 400)
    if not have: return dict(caption_frames_pct=0.0, cap_height_px=0.0, caption_top_y=0.0, two_line_pct=0.0, three_line_pct=0.0, big_caption_pct=0.0, red_word_pct=0.0)
    hs = np.array(hs); lines = np.array(lines)
    return dict(caption_frames_pct=have / n * 100, cap_height_px=float(np.median(hs)), caption_top_y=float(np.median(tops)), two_line_pct=float(np.mean(lines == 2) * 100),
                three_line_pct=float(np.mean(lines >= 3) * 100), big_caption_pct=float(np.mean(hs > 60) * 100), red_word_pct=red / have * 100)


def sound(v):
    lo = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = lo[lo.rfind("Summary:"):]; g = lambda k: float(re.search(k + r":\s*(-?[\d.]+)", s).group(1))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(float) / 32768
    rms = np.sqrt(np.convolve(a ** 2, np.ones(400) / 400, "same")[::160] + 1e-12); db = 20 * np.log10(rms)
    sp = np.percentile(db, 90); lead = int(np.argmax(db > sp - 20)) / 100
    quiet = db < sp - 25; runs = []; k = 0
    for q in quiet:
        if q: k += 1
        else:
            if k >= 15: runs.append(k / 100)
            k = 0
    # speech-like syllable rate: peaks of the 4 Hz envelope (rough stand-in for pace when no word list is given)
    return dict(loudness_lufs=g("I"), loudness_range_lu=g("LRA"), true_peak_db=g("Peak"), voice_starts_s=lead, floor_below_voice_db=float(sp - np.percentile(db, 5)),
                silent_gaps=len(runs), longest_silent_gap_s=float(max(runs) if runs else 0))


def measure(v):
    d = probe(v); d.update(motion(v)); d.update(captions(v))
    if d["audio"]: d.update(sound(v))
    return d


KEYS = [  # key, label, how to read a miss
    ("shots_per_min", "Cuts a minute", "pace of cuts"), ("shot_median_s", "Typical shot (s)", "pace of cuts"), ("shot_longest_s", "Longest shot (s)", "a shot may be overstaying"),
    ("first_cut_s", "First cut at (s)", "opening shot length"), ("still_frames_pct", "Frames fully still (%)", "too dead or too busy"),
    ("longest_still_s", "Longest full stillness (s)", "dead hold"), ("moving_area_pct", "Picture changing per moving frame (%)", "too little or too much moves at once"),
    ("saturation", "Colour strength (0-100)", "too grey or too loud"), ("brightness", "Brightness (0-100)", "too dark or washed"),
    ("dark_line_pct", "Dark line and black (%)", "outline weight"), ("flat_fill_pct", "Flat colour (%)", "too textured or too empty"),
    ("hue_changes_pct", "Colour changes between seconds (%)", "colour variety from shot to shot"),
    ("caption_frames_pct", "Frames with a caption (%)", "captions missing"), ("cap_height_px", "Caption capital height (px)", "caption size"),
    ("caption_top_y", "Caption top (y)", "caption place"), ("two_line_pct", "Two-line captions (%)", "caption chunking"), ("three_line_pct", "Three-line captions (%)", "too many lines"),
    ("big_caption_pct", "Enlarged caption words (%)", "emphasis use"), ("red_word_pct", "Red caption words (%)", "emphasis use"),
    ("loudness_lufs", "Loudness (LUFS)", "level"), ("loudness_range_lu", "Loudness range (LU)", "evenness"), ("true_peak_db", "True peak (dB)", "clipping risk"),
    ("voice_starts_s", "Voice starts at (s)", "dead air at the head"), ("floor_below_voice_db", "Quietest moments below voice (dB)", "the reference has a music bed; ours is voice only by rule"),
    ("longest_silent_gap_s", "Longest silent gap (s)", "dead air"),
]
FIXED = dict(width=1080, height=1920, fps=60.0)


def cmd_reference():
    rows = {}
    for i in IDS:
        print("measuring", i, flush=True); rows[i] = measure(os.path.join(REF, i, "video.mp4"))
    rng = {k: [min(r[k] for r in rows.values()), max(r[k] for r in rows.values())] for k, _, _ in KEYS}
    json.dump(dict(videos=rows, ranges=rng), open(RANGES, "w"), indent=1)
    print(f"\n{'':40s}" + "".join(f"{i[:6]:>9s}" for i in IDS) + "     low    high")
    for k, lab, _ in KEYS: print(f"{lab:40s}" + "".join(f"{rows[i][k]:9.1f}" for i in IDS) + f"  {rng[k][0]:6.1f}  {rng[k][1]:6.1f}")


def cmd_check(v):
    ref = json.load(open(RANGES))["ranges"]; d = measure(v); bad = 0
    print(f"FILE {d['width']}x{d['height']} {d['fps']:.2f} fps constant={d['cfr']} {d['codec']} {d['pix']} {d['colour']} {d['duration']:.2f} s audio={d['audio']} {d['a_rate']} Hz {d['a_ch']} ch")
    for k, want in FIXED.items():
        if abs(d[k] - want) > .01: print(f"  FAIL {k} is {d[k]}, must be {want}"); bad += 1
    if not d["cfr"]: print("  FAIL frame rate is not constant"); bad += 1
    print(f"\n{'measure':40s}{'ours':>8s}   reference range   verdict")
    for k, lab, why in KEYS:
        if k not in d: continue
        lo, hi = ref[k]; pad = max((hi - lo) * .25, abs(hi) * .08, .5); x = d[k]
        ok = lo - pad <= x <= hi + pad; near = lo <= x <= hi
        print(f"{lab:40s}{x:8.1f}   {lo:6.1f} to {hi:6.1f}   {'in range' if near else 'edge' if ok else 'OUT: ' + why}"); bad += (not ok)
    print(f"\n{bad} measures out of range. In range does not mean good: numbers cannot see drawing, appeal, humour, clarity or truth, and nothing here was heard.")


def frame(v, t, w=None):
    a = ["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", v, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"]
    im = cv2.imdecode(np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.uint8), 1)
    return cv2.resize(im, (w, int(im.shape[0] * w / im.shape[1]))) if w else im


def cmd_sheet(v, out, n=24):
    d = probe(v)["duration"]; ts = [(k + .5) * d / n for k in range(n)]; ims = []
    for t in ts:
        im = frame(v, t, 270); cv2.putText(im, f"{t:.1f}", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 4); cv2.putText(im, f"{t:.1f}", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 2); ims.append(im)
    cols = 8; rows = [np.hstack(ims[r:r + cols] + [np.zeros_like(ims[0])] * (cols - len(ims[r:r + cols]))) for r in range(0, n, cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


def cmd_strip(v, t0, dur, out, fps=30):
    n = int(round(dur * fps)); ims = []
    for k in range(n):
        t = t0 + k / fps; im = frame(v, t, 200); cv2.putText(im, f"{t:.2f}", (4, 20), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 0, 0), 4); cv2.putText(im, f"{t:.2f}", (4, 20), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 1); ims.append(im)
    cols = 12; rows = [np.hstack(ims[r:r + cols] + [np.zeros_like(ims[0])] * (cols - len(ims[r:r + cols]))) for r in range(0, n, cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


def cmd_pair(a, ta, b, tb, out):
    x = frame(a, ta, 540); y = frame(b, tb, 540); h = min(x.shape[0], y.shape[0])
    cv2.imwrite(out, np.hstack([x[:h], np.full((h, 12, 3), 255, np.uint8), y[:h]]), [cv2.IMWRITE_JPEG_QUALITY, 90])


def verdict(x, lo, hi):
    pad = max((hi - lo) * .25, abs(hi) * .08, .5)
    return "in" if lo <= x <= hi else "edge" if lo - pad <= x <= hi + pad else "out"


def cmd_calibrate():
    rows = json.load(open(RANGES))["videos"]; tot = []
    for i in IDS:
        rest = [rows[j] for j in IDS if j != i]; out = []; edge = []
        for k, lab, _ in KEYS:
            v = verdict(rows[i][k], min(r[k] for r in rest), max(r[k] for r in rest))
            if v == "out": out.append(lab)
            if v == "edge": edge.append(lab)
        tot.append(len(out)); print(f"{i}: {len(out)} out, {len(edge)} edge of {len(KEYS)}"); [print("    out:", o) for o in out]
    print(f"A real reference video, judged by the other four, is out on {min(tot)} to {max(tot)} measures (average {np.mean(tot):.1f}).")


def cmd_flash(v):
    """Whole-frame and block luminance swings of 10% or more (darker side under 0.8), counted in any one second (WCAG 2.3.1, luminance part only)."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", "scale=90:160", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    L = []; prev = None; same = 0; frozen = 0; black = []; n = 0
    while True:
        b = p.stdout.read(90 * 160 * 3)
        if len(b) < 90 * 160 * 3: break
        f = np.frombuffer(b, np.uint8).reshape(160, 90, 3).astype(np.float32) / 255
        lin = np.where(f <= .04045, f / 12.92, ((f + .055) / 1.055) ** 2.4); y = lin @ np.array([.2126, .7152, .0722], np.float32)
        L.append([y.mean()] + [y[r * 40:(r + 1) * 40, c * 30:(c + 1) * 30].mean() for r in range(4) for c in range(3)])
        if y.mean() < .002: black.append(n)
        if prev is not None and np.abs(f - prev).max() < .004: same += 1; frozen = max(frozen, same)
        else: same = 0
        prev = f; n += 1
    L = np.array(L); worst = 0; where = 0; blk = 0
    for col in range(L.shape[1]):
        x = L[:, col]; ev = []; ext = x[0]; lo = hi = x[0]; d = 0
        for k in range(1, len(x)):                       # transitions of >=0.10 between successive extremes, darker side under 0.80
            v = x[k]
            if d == 0:
                lo = min(lo, v); hi = max(hi, v)
                if hi - lo >= .10 and lo < .80: ev.append(k); d = 1 if v == hi else -1; ext = v
            elif d == 1:
                if v > ext: ext = v
                elif ext - v >= .10 and v < .80: ev.append(k); d = -1; ext = v
            else:
                if v < ext: ext = v
                elif v - ext >= .10 and ext < .80: ev.append(k); d = 1; ext = v
        ev = np.array(ev); m = max([int(((ev >= e) & (ev < e + 60)).sum()) for e in ev] or [0]); fl = m // 2
        if col == 0: worst, where = fl, (float(ev[np.argmax([((ev >= e) & (ev < e + 60)).sum() for e in ev])] / 60) if len(ev) else 0)
        else: blk = max(blk, fl)
    print(f"frames {n}; black frames {len(black)} {black[:8]}; longest run of identical frames {frozen} ({frozen / 60:.2f} s)")
    print(f"whole-frame flashes in the worst second: {worst} (at about {where:.1f} s); worst single block: {blk}; limit is 3")
    print("Luminance only. Red flashes, the area rule and patterns are not tested here.")


def cmd_cuts(v, out):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={W}:{H}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    prev = None; cs = []; n = 0
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        g = np.frombuffer(b, np.uint8).reshape(H, W).astype(np.int16)
        if prev is not None:
            d = np.abs(g - prev); e = (np.concatenate([d[:int(H * .62)], d[int(H * .78):]]) > 12).mean()
            if e > .45 and n > 12 and (not cs or n - cs[-1] > 8): cs.append(n)
        prev = g; n += 1
    ims = []
    for c in cs:
        a = frame(v, (c - 1) / 60, 160); b = frame(v, (c + 1) / 60, 160); im = np.hstack([a, b])
        cv2.putText(im, f"{c / 60:.2f}s f{c}", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 4); cv2.putText(im, f"{c / 60:.2f}s f{c}", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (255, 255, 255), 1)
        ims.append(cv2.copyMakeBorder(im, 0, 6, 0, 10, cv2.BORDER_CONSTANT, value=(255, 255, 255)))
    cols = 5; rows = [np.hstack(ims[r:r + cols] + [np.full_like(ims[0], 255)] * (cols - len(ims[r:r + cols]))) for r in range(0, len(ims), cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(len(cs), "hard cuts at", [round(c / 60, 2) for c in cs])


def cmd_views(v, t, out):
    im = frame(v, t, 432); h, w = im.shape[:2]; g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    small = np.full_like(im, 255); s = cv2.resize(im, (w // 3, h // 3), interpolation=cv2.INTER_AREA); small[:h // 3, :w // 3] = s
    gap = np.full((h, 8, 3), 255, np.uint8)
    cv2.imwrite(out, np.hstack([im, gap, small, gap, g, gap, cv2.GaussianBlur(im, (0, 0), 9), gap, im[:, ::-1]]), [cv2.IMWRITE_JPEG_QUALITY, 90])


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__)
    elif a[0] == "reference": cmd_reference()
    elif a[0] == "check": cmd_check(a[1])
    elif a[0] == "sheet": cmd_sheet(a[1], a[2], int(a[3]) if len(a) > 3 else 24)
    elif a[0] == "strip": cmd_strip(a[1], float(a[2]), float(a[3]), a[4], int(a[5]) if len(a) > 5 else 30)
    elif a[0] == "pair": cmd_pair(a[1], float(a[2]), a[3], float(a[4]), a[5])
    elif a[0] == "calibrate": cmd_calibrate()
    elif a[0] == "flash": cmd_flash(a[1])
    elif a[0] == "cuts": cmd_cuts(a[1], a[2])
    elif a[0] == "views": cmd_views(a[1], float(a[2]), a[3])
