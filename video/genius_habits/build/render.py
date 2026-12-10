"""Editor: the renderer for the genius_habits build (copied from video/crab_pulls/build on 2026-12-09; only names changed: env GENIUS_SHOTLIST / GENIUS_BEATS, sample -> build/out/genius_sample.mp4). Before that: the crab_pulls renderer (copied from video/army/build on 2026-12-09). Was: the renderer for the Army build (five warriors against armies; copied from video/butterfly_cockroach/build/render.py on 2026-12-07, no shot modules). See CONTRACT.md.

python build/render.py sample [n]                          THE 15 s SAMPLE: run (n processes, default 4) + join for frames 0..SAMPLE_END
                                                           (timeline.SAMPLE_END) -> build/out/genius_sample.mp4

python build/render.py still <frame> <out.png>             one frame, with caption
python build/render.py sheet <out.jpg>                     middle frame of every shot, numbered
python build/render.py strip <f0> <f1> <step> <out.jpg>    frames of one move (f1 included when on the step)
python build/render.py part <f0> <f1> <out.mp4>            video part f0 .. f1-1, no sound
python build/render.py join <out.mp4>                      join the parts + narration.wav, final export settings, then the file checks
python build/render.py join <out.mp4> --range F0 F1        the same for a stretch: parts tiling F0..F1, the voice cut to the same frames
extra:
python build/render.py run <n> [--parts DIR] [--range F0 F1]   one part per shot (inside the range) into DIR, n processes at once, skips parts already up to date
python build/render.py capcheck <video.mp4>                caption frames in a rendered file against captions.json and words.json
options anywhere: --cards (part/run: allow placeholder cards for a missing or failing shot; such parts are refused by join)
                  --grey (grey numbered cards instead of shot pictures)  --nocap (no captions)  --force (re-render a part that is up to date)
                  --nograde (the picture before the colour grade of build/grade.py, byte for byte the old path)
                  --parts DIR (where join/run look for parts)
                  --range F0 F1 (run, join, sheet: a stretch; F1 is exclusive. The 15 s sample: --range 0 SAMPLE_END, or the sample command)
                  --shotlist PATH  --beats PATH (default: ../shotlist_full.json + ../beats_full.json, else ../shotlist_15s.json + beats_15s.json, else ../shotlist.json, else one grey
                  placeholder shot per sentence; ../beats_15s.json with the 15 s list if present, else ../beats.json). Every command prints which.

Parts are restartable (a part that is complete and newer than every input is skipped) and safe to run as several processes
at once (each part takes a lock file; a part is written to a temporary name and renamed only after its frame count checks).
Frames go raw (BGRA, from a skia surface that wraps a numpy array) to ffmpeg through a pipe; the ffmpeg log goes to a file.
"""
import importlib, json, math, os, subprocess, sys, time, traceback, glob, re
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROJ = os.path.dirname(os.path.dirname(ROOT))
KIT = os.path.join(PROJ, "agents", "artist", "kit")
for p in (KIT, HERE):                                   # HERE ends up first: build/grade.py, never the kit's old Mithridates grade.py
    if p in sys.path: sys.path.remove(p)
    sys.path.insert(0, p)
import importlib.util as _ilu                           # noqa: E402
_spec = _ilu.spec_from_file_location("grade", os.path.join(HERE, "grade.py"))
GR = _ilu.module_from_spec(_spec); sys.modules["grade"] = GR; _spec.loader.exec_module(GR)   # scenelib's "import grade" gets this one
import timeline as TLM                                  # noqa: E402
import captions as CAPM                                 # noqa: E402
import doodle as K                                      # noqa: E402

W, H, FPS = 1080, 1920, 60
OUT = os.path.join(HERE, "out")
LOGS = os.path.join(OUT, "logs")
AUDIO = os.path.join(ROOT, "narration.wav")
SHOT_MODULES = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(HERE, "shots*.py")))   # every build/shots*.py, in name order
# shot list and beats: timeline.default_shotlist() / default_beats() (../shotlist_15s.json, else ../shotlist.json); override with --shotlist / --beats
# or the GENIUS_SHOTLIST / GENIUS_BEATS env
LOG_EVERY = 300

VF = ("scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,"
      "setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709")
X264 = ["-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
        "-profile:v", "high", "-level:v", "4.2", "-g", "30", "-bf", "2",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-fps_mode", "cfr"]


def log(msg, also=None):
    os.makedirs(LOGS, exist_ok=True)
    line = time.strftime("%H:%M:%S ") + msg
    print(line, flush=True)
    with open(os.path.join(LOGS, also or "render.log"), "a", encoding="utf-8") as fh: fh.write(line + "\n")


def inputs_mtime():
    fs = glob.glob(os.path.join(HERE, "*.py")) + glob.glob(os.path.join(KIT, "*.py")) + \
         [os.path.join(ROOT, n) for n in ("beats.json", "beats_15s.json", "beats_full.json", "shotlist.json", "shotlist_15s.json", "shotlist_full.json", "captions.json", "words.json", "narration.wav")] + \
         [p for p in (os.environ.get("GENIUS_SHOTLIST"), os.environ.get("GENIUS_BEATS")) if p]
    return max(os.path.getmtime(f) for f in fs if os.path.exists(f))


# ------------------------------------------------------------------ shot functions
def load_shots(grey=False, end_id="end"):
    """{str(shot id): draw_fn} from every build/shots*.py (each defines SHOTS = {id: fn}); ids are matched as strings, so 7 and "7" are one shot."""
    shots, notes = {}, []
    if grey: return shots, ["--grey: every shot is a grey card"]
    for m in SHOT_MODULES:
        try:
            mod = importlib.import_module(m)
            got = getattr(mod, "SHOTS", {})
            for k, fn in got.items():
                if str(k) in shots: notes.append(f"{m}: WARNING shot {k} also defined in an earlier file; {m} wins")
                shots[str(k)] = fn
            notes.append(f"{m}: {len(got)} shots {sorted(got, key=str)}")
        except Exception:
            notes.append(f"{m}: IMPORT FAILED\n" + traceback.format_exc())
    if str(end_id) not in shots:
        shots[str(end_id)] = default_end_card; notes.append(f"shot {end_id} (end card, from frame {TLM.END_CARD_FROM}): no shot function, using the standard end card (scenelib.end_card)")
    return shots, notes


_EC = {}
def default_end_card(c, f, st):
    """The standard UNLEARN card (scenelib.end_card, host photo assets/unlearn_host_suit.jpg) over its dark teal ground, from timeline.END_CARD_FROM to the end.
    Used until the Artist writes a shot function for the end-card id (e.g. the card over the last story picture, dimmed)."""
    if "L" not in _EC:
        import scenelib as L                            # imported only here, so a broken scenelib never stops grey cards
        _EC["L"] = L
    _EC["L"].end_card(c, 1.0, bg=None, f=st.get("lf", 0))


class ShotFailed(RuntimeError):
    """a shot could not be drawn in an export part (strict mode)"""


class Renderer:
    def __init__(self, grey=False, nocap=False, grade=True, strict=False):
        self.strict = strict                              # 2026-12-05 (Critic FILE-01): a part for export never draws a placeholder card; it stops
        self.grade = grade; GR.ON = grade                 # set before the shot modules draw anything (scenelib.finish reads it)
        self.tl = TLM.Timeline()
        GR.register(self.tl.shot_dicts); GR.NO_GRADE.add(str(self.tl.end_id))   # moods from the shot list's fields; the end card is never graded
        self.cap = None if nocap else CAPM.Captions(shotlist=self.tl.shotlist_path, end_card_from=self.tl.end_from)
        self.shots, self.notes = load_shots(grey, self.tl.end_id)
        self.notes.insert(0, f"shot list: {self.tl.shotlist_path or 'NONE (placeholder: one grey shot per sentence)'}; beats: {self.tl.beats_path}"
                             f"{'' if os.path.exists(self.tl.beats_path) else ' (missing: shot-list defaults)'}; end card {self.tl.end_id} from {self.tl.end_from}")
        self.buf = np.zeros((H, W, 4), np.uint8)
        # premultiplied BGRA: the default for a numpy-backed surface is unpremultiplied, which sends every draw down a
        # slow path (a full-frame drawImage costs 236 ms instead of 2 ms). Frames are opaque, so the bytes are the same.
        self.surf = skia.Surface(self.buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)
        self.fmt = "bgra"
        self.c = self.surf.getCanvas()
        self.failed = {}                                 # shot id -> first traceback
        self.cards = {}
        self.t_draw = self.t_cap = self.t_grade = 0.0
        self.font_big = skia.Font(K.face(K.CAPTION_FONT), 220); self.font_small = skia.Font(K.face(K.CAPTION_FONT), 44)

    def card(self, sid, f0, f1, why):
        key = (sid, why)
        if key not in self.cards:
            s = skia.Surface(W, H); c = s.getCanvas()
            c.clear(skia.Color(112, 112, 116) if why == "missing" else skia.Color(92, 92, 120) if why == "gap" else skia.Color(128, 96, 96))
            p = skia.Paint(AntiAlias=True, Color=skia.Color(245, 245, 245))
            t = str(sid); c.drawString(t, W / 2 - self.font_big.measureText(t) / 2, 820, self.font_big, p)
            for i, line in enumerate([f"SHOT {sid}   f{f0}-{f1 - 1}", {"missing": "NO PICTURE YET", "gap": "NOT IN THE SHOT LIST"}.get(why, "SHOT FUNCTION FAILED")]):
                c.drawString(line, W / 2 - self.font_small.measureText(line) / 2, 960 + 70 * i, self.font_small, p)
            self.cards[key] = s.makeImageSnapshot()
        return self.cards[key]

    def draw(self, f):
        st = self.tl.state(f); sid = st["id"]; c = self.c
        t0 = time.perf_counter()
        c.clear(skia.Color(0, 0, 0)); n = c.save()
        fn = None if st["shot"].get("gap") else self.shots.get(str(sid))
        why = ("gap" if st["shot"].get("gap") else "missing") if fn is None else None
        GR.begin(sid)
        if fn is not None and sid not in self.failed:
            try:
                fn(c, f, st)
            except Exception:
                self.failed[sid] = traceback.format_exc(); why = "error"
                log(f"shot {sid} failed at frame {f}; grey card from now on in this process\n{self.failed[sid]}")
        elif sid in self.failed: why = "error"
        c.restoreToCount(n)
        if why and self.strict:
            msg = (f"SHOT {sid} FUNCTION FAILED at frame {f}:\n{self.failed.get(sid, '')}" if why == "error" else
                   f"SHOT {sid} HAS NO SHOT FUNCTION (frame {f})" if why == "missing" else f"FRAME {f} IS IN NO SHOT")
            raise ShotFailed(msg + "\nA placeholder card is never exported. Fix the shot, or render with --cards to allow cards in a test part.")
        if why:
            c.resetMatrix(); c.drawImage(self.card(sid, st["f0"], st["f1"], why), 0, 0)
            p = skia.Paint(AntiAlias=True, Color=skia.Color(245, 245, 245))
            c.drawString(f"frame {f}", 60, 200, self.font_small, p)          # above the caption band
        tg = time.perf_counter()
        if self.grade and not why: GR.apply(self.buf, sid)   # the grade: on the picture only, before the caption
        t1 = time.perf_counter()
        if self.cap is not None: self.cap.draw(c, f)
        t2 = time.perf_counter()
        self.t_draw += tg - t0; self.t_grade += t1 - tg; self.t_cap += t2 - t1
        return self.buf

    def image(self, f):
        self.draw(f); return self.surf.makeImageSnapshot()


# ------------------------------------------------------------------ stills, sheets, strips
def save_img(img, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fmt = skia.kJPEG if path.lower().endswith((".jpg", ".jpeg")) else skia.kPNG
    img.save(path, fmt, 90) if fmt == skia.kJPEG else img.save(path, fmt)


def grid(R, frames, labels, out, cols, tw=270):
    th = int(tw * H / W); lab = 34
    rows = math.ceil(len(frames) / cols)
    s = skia.Surface(cols * tw, rows * (th + lab)); c = s.getCanvas(); c.clear(skia.Color(20, 20, 24))
    font = skia.Font(K.face(K.CAPTION_FONT), 22); p = skia.Paint(AntiAlias=True, Color=skia.Color(240, 240, 240))
    so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    for i, (f, l) in enumerate(zip(frames, labels)):
        img = R.image(f); x = (i % cols) * tw; y = (i // cols) * (th + lab)
        c.drawImageRect(img, skia.Rect(x, y, x + tw, y + th), so)
        c.drawString(l, x + 8, y + th + 25, font, p)
    save_img(s.makeImageSnapshot(), out)


def cmd_still(R, f, out):
    save_img(R.image(f), out); print("wrote", out)

def cmd_sheet(R, out, rng=None):
    r0, r1 = rng or (0, R.tl.total)                     # --range F0 F1: only the shots inside the stretch (middle of the part inside it)
    sh = [(s, (max(s.f0, r0) + min(s.f1, r1)) // 2) for s in R.tl.shots if s.f1 > r0 and s.f0 < r1]
    grid(R, [m for _, m in sh], [f"{s.id}  f{m}  {GR.mood_of(s.id)[0] or 'ungraded'}" for s, m in sh], out, 8); print("wrote", out)

def cmd_strip(R, f0, f1, step, out):
    fr = list(range(f0, f1 + 1, step))
    grid(R, fr, [f"f{f}" for f in fr], out, min(10, len(fr))); print("wrote", out)


# ------------------------------------------------------------------ parts
def ffprobe_json(path, *args):
    r = subprocess.run(["ffprobe", "-v", "error", *args, "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout or "{}")

def nb_frames(path, decode=False):
    if decode:
        j = ffprobe_json(path, "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames")
        return int(j["streams"][0]["nb_read_frames"])
    j = ffprobe_json(path, "-select_streams", "v:0", "-show_entries", "stream=nb_frames")
    return int(j["streams"][0]["nb_frames"])


def part_is_current(out, f0, f1, flags):
    side = out + ".json"
    if not (os.path.exists(out) and os.path.exists(side)): return False
    try: d = json.load(open(side))
    except Exception: return False
    return d.get("ok") and d["f0"] == f0 and d["f1"] == f1 and d.get("flags") == flags and d.get("inputs_mtime", 0) >= inputs_mtime()


def cmd_part(f0, f1, out, grey=False, nocap=False, force=False, grade=True, cards=False):
    out = os.path.abspath(out); os.makedirs(os.path.dirname(out), exist_ok=True)
    flags = dict(grey=grey, nocap=nocap, grade=grade)
    total = TLM.Timeline().total
    if not (0 <= f0 < f1 <= total): sys.exit(f"part {f0}-{f1}: frames must satisfy 0 <= f0 < f1 <= {total}")
    tag = f"part {f0}-{f1}"
    if not force and part_is_current(out, f0, f1, flags):
        log(f"{tag}: up to date, skipped ({os.path.basename(out)})"); return 0
    lock = out + ".lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd)
    except FileExistsError:
        age = time.time() - os.path.getmtime(lock)
        if age < 600 and not force:
            log(f"{tag}: locked by another process ({age:.0f} s ago), skipped"); return 0
        log(f"{tag}: taking over a stale lock ({age:.0f} s old)")
        open(lock, "w").write(str(os.getpid()))
    tmp = out[:-4] + f".tmp{os.getpid()}.mp4"           # one temporary name per process
    try:
        R = Renderer(grey=grey, nocap=nocap, grade=grade, strict=not (grey or cards))
        for n in R.notes: log(f"{tag}: {n}")
        stamp = inputs_mtime()
        cmd = ["ffmpeg", "-hide_banner", "-y", "-f", "rawvideo", "-pixel_format", R.fmt, "-video_size", f"{W}x{H}",
               "-framerate", str(FPS), "-i", "-", "-vf", VF, *X264, "-movflags", "+negative_cts_offsets", "-an", tmp]
        flog = os.path.join(LOGS, f"ffmpeg_{os.path.basename(out)}.log"); os.makedirs(LOGS, exist_ok=True)
        t_start = time.perf_counter(); t_pipe = 0.0; last = t_start; d0 = c0 = p0 = g0 = 0.0
        with open(flog, "wb") as fl:
            p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=fl, stderr=fl)
            try:
                for i, f in enumerate(range(f0, f1), 1):
                    buf = R.draw(f)
                    tp = time.perf_counter(); p.stdin.write(buf.data); t_pipe += time.perf_counter() - tp
                    if i % LOG_EVERY == 0 or f == f1 - 1:
                        now = time.perf_counter(); k = (i - 1) % LOG_EVERY + 1
                        log(f"{tag}: {i}/{f1 - f0} frames, {(now - last) / k * 1000:.1f} ms/frame "
                            f"(shot {(R.t_draw - d0) / k * 1000:.1f}, grade {(R.t_grade - g0) / k * 1000:.1f}, caption {(R.t_cap - c0) / k * 1000:.1f}, pipe+encode wait {(t_pipe - p0) / k * 1000:.1f}), "
                            f"eta {(now - t_start) / i * (f1 - f - 1):.0f} s")
                        last = now; d0, c0, p0, g0 = R.t_draw, R.t_cap, t_pipe, R.t_grade
                        try: os.utime(lock, None)
                        except OSError: pass
                p.stdin.close()
            except ShotFailed as e:
                p.kill(); p.wait(); log(f"{tag}: FAIL {e}", also="FAILED.log"); log(f"{tag}: FAIL, no part written"); return 3
            except BaseException:
                p.kill(); raise
            rc = p.wait()
        if rc != 0: raise RuntimeError(f"ffmpeg exit {rc}: see {flog}")
        got = nb_frames(tmp)
        if got != f1 - f0: raise RuntimeError(f"{tag}: wrote {got} frames, expected {f1 - f0}")
        os.replace(tmp, out)
        el = time.perf_counter() - t_start
        json.dump(dict(f0=f0, f1=f1, frames=got, ok=True, flags=flags, inputs_mtime=stamp, seconds=round(el, 1),
                       ms_per_frame=round(el / (f1 - f0) * 1000, 2), failed_shots=sorted(R.failed, key=str), cards=bool(cards and not grey),
                       shots=sorted({R.tl.shot_at(f).id for f in range(f0, f1)}, key=str)), open(out + ".json", "w"), indent=1)
        log(f"{tag}: done, {got} frames in {el:.1f} s ({el / got * 1000:.1f} ms/frame) -> {out}" + (f"; FAILED SHOTS {sorted(R.failed, key=str)}" if R.failed else ""))
        return 0
    finally:
        try:                                             # remove the lock only if it is still ours
            if open(lock).read().strip() == str(os.getpid()): os.remove(lock)
        except OSError: pass
        if os.path.exists(tmp):
            try: os.remove(tmp)
            except OSError: pass


def parts_dir(opts):
    return os.path.abspath(opts.get("parts") or os.path.join(OUT, "parts_grey" if opts.get("grey") else "parts"))


def cmd_run(n, opts):
    """one part per shot, n processes at once."""
    tl = TLM.Timeline(); d = parts_dir(opts); os.makedirs(d, exist_ok=True)
    r0, r1 = opts.get("range") or (0, tl.total)
    jobs = [(max(s.f0, r0), min(s.f1, r1)) for s in tl.shots if s.f1 > r0 and s.f0 < r1]
    jobs = [(a, b, os.path.join(d, f"p{a:05d}_{b:05d}.mp4")) for a, b in jobs]
    extra = [x for x in ("--grey", "--nocap", "--force", "--nograde", "--cards") if opts.get(x.strip("-"))]
    running = []; t0 = time.time(); failed = []
    while jobs or running:
        while jobs and len(running) < n:
            f0, f1, out = jobs.pop(0)
            running.append(subprocess.Popen([sys.executable, os.path.abspath(__file__), "part", str(f0), str(f1), out, *extra]))
        time.sleep(0.5)
        bad = [p for p in running if p.poll() not in (None, 0)]
        for p in bad: log(f"run: a part process exited {p.returncode}: {p.args}"); failed.append(p.args[3:5])
        running = [p for p in running if p.poll() is None]
    log(f"run: all parts finished in {time.time() - t0:.0f} s -> {d}")
    if failed:
        log("run: " + "!" * 60 + f"\nrun: FAIL: {len(failed)} part(s) did not render: " + ", ".join(f"{a}-{b}" for a, b in failed)
            + f"\nrun: see {os.path.join(LOGS, 'FAILED.log')}; join will refuse until every part exists\nrun: " + "!" * 60)
        return 1
    log("run: PASS: every part rendered")


# ------------------------------------------------------------------ join and the file checks
def audio_frames():
    j = ffprobe_json(AUDIO, "-show_entries", "stream=sample_rate,channels,duration_ts,codec_name")
    s = j["streams"][0]; sr = int(s["sample_rate"]); n = int(s["duration_ts"])
    return -(-n * FPS // sr), s, n / sr                  # ceil(samples * 60 / rate), exact in integers


def pick_parts(d, total, flags, start=0):
    parts = []
    for side in glob.glob(os.path.join(d, "*.mp4.json")):
        try: j = json.load(open(side))
        except Exception: continue
        mp4 = side[:-5]
        if j.get("ok") and os.path.exists(mp4) and dict(dict(grade=False), **(j.get("flags") or {})) == flags:   # parts from before the grade count as grade=False
            parts.append((j["f0"], j["f1"], os.path.getmtime(mp4), mp4, j))
    chain, cur = [], start
    while cur < total:
        c = [p for p in parts if p[0] == cur and p[1] <= total]
        if not c: raise SystemExit(f"join: no finished part starts at frame {cur} (and ends by {total}) in {d}")
        p = max(c, key=lambda p: (p[2]))                 # the newest part that starts here
        chain.append(p); cur = p[1]
    if cur != total: raise SystemExit(f"join: parts end at {cur}, not {total}")
    return chain


def run(cmd, **kw): return subprocess.run(cmd, capture_output=True, text=True, **kw)


def file_checks(path, N, expect_freeze_ok=False):
    rows = []; ok = True
    def row(name, good, got, want):
        nonlocal ok; ok &= bool(good); rows.append(("PASS" if good else "FAIL", name, str(got), str(want)))
    j = ffprobe_json(path, "-show_entries", "stream=index,codec_type,codec_name,profile,level,pix_fmt,color_range,color_space,color_transfer,"
                     "color_primaries,r_frame_rate,avg_frame_rate,sample_rate,channels,start_time,duration,nb_frames,width,height:format=duration")
    v = next(s for s in j["streams"] if s["codec_type"] == "video"); a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    row("size", (v["width"], v["height"]) == (W, H), f"{v['width']}x{v['height']}", "1080x1920")
    row("frame rate both fields", v["r_frame_rate"] == "60/1" and v["avg_frame_rate"] == "60/1", f"{v['r_frame_rate']} {v['avg_frame_rate']}", "60/1 60/1")
    row("codec / profile / level", (v["codec_name"], v.get("profile"), v.get("level")) == ("h264", "High", 42), f"{v['codec_name']} {v.get('profile')} {v.get('level')}", "h264 High 42")
    row("pixel format", v["pix_fmt"] == "yuv420p", v["pix_fmt"], "yuv420p")
    tags = (v.get("color_range"), v.get("color_space"), v.get("color_transfer"), v.get("color_primaries"))
    row("colour tags", tags == ("tv", "bt709", "bt709", "bt709"), " ".join(map(str, tags)), "tv bt709 bt709 bt709")
    if a:
        row("audio", (a["codec_name"], a.get("profile", "LC"), a["sample_rate"], a["channels"]) == ("aac", "LC", "48000", 2), f"{a['codec_name']} {a.get('profile')} {a['sample_rate']} {a['channels']} ch", "aac LC 48000 2 ch")
        row("start times", abs(float(v["start_time"])) < 1e-6 and abs(float(a["start_time"])) < 1e-6, f"v {v['start_time']} a {a['start_time']}", "0 0")
        dv, da = float(v["duration"]), float(a["duration"])
        row("stream lengths within one frame", abs(dv - da) < 1 / FPS, f"v {dv:.4f} a {da:.4f}", "< 0.0167 apart")
    else:
        row("audio", False, "none", "aac")
    nf = nb_frames(path, decode=True)
    row("decoded frame count", nf == N, nf, N)
    dec = run(["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"])
    row("full decode silent", not dec.stderr.strip(), (dec.stderr.strip()[:120] or "nothing printed"), "nothing printed")
    bf = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "blackdetect=d=0.1:pic_th=0.98:pix_th=0.10,freezedetect=n=-60dB:d=1.5", "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bf.stderr)
    row("blackdetect d=0.1", not blacks, blacks or "none", "none")
    fs = re.findall(r"freeze_start: ([\d.]+)", bf.stderr); fe = re.findall(r"freeze_end: ([\d.]+)", bf.stderr)
    holds = [(round(float(s) * FPS), round(float(e) * FPS)) for s, e in zip(fs, fe + ["%f" % (N / FPS)] * (len(fs) - len(fe)))]
    rows.append(("LIST", "freezedetect over 1.5 s (frames)", str(holds) if holds else "none", "only planned holds"))
    if a:
        lo = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"]).stderr
        s = lo[lo.rfind("Summary:"):]; g = lambda k: float(re.search(k + r":\s*(-?[\d.]+)", s).group(1))
        I, LRA, TP = g(r"I"), g("LRA"), g("Peak")
        row("loudness (inside the mp4)", abs(I + 14) <= 0.5, f"{I:.1f} LUFS", "-14 +-0.5")
        row("true peak", TP <= -1.5, f"{TP:.1f} dBTP", "<= -1.5")
        row("loudness range", LRA < 3, f"{LRA:.1f} LU", "< 3")
    return ok, rows


def cmd_join(out, opts):
    out = os.path.abspath(out); os.makedirs(os.path.dirname(out), exist_ok=True)
    flags = dict(grey=bool(opts.get("grey")), nocap=bool(opts.get("nocap")), grade=not opts.get("nograde"))
    N, astream, asec = audio_frames()
    total = TLM.Timeline().total
    if N != total: raise SystemExit(f"join: the voice is {N} frames ({asec:.6f} s), the timeline is {total}")
    r0, r1 = opts.get("range") or (0, total)            # --range f0 f1: a test stretch; the voice is cut to the same frames
    if not (0 <= r0 < r1 <= total): raise SystemExit(f"join: range must satisfy 0 <= f0 < f1 <= {total}")
    chain = pick_parts(parts_dir(opts), r1, flags, start=r0)
    bad = [(p[0], p[1], p[4].get("failed_shots"), p[4].get("cards")) for p in chain if p[4].get("failed_shots") or p[4].get("cards")]
    if bad and not flags["grey"]: raise SystemExit(f"join: FAIL: parts with failed shots or placeholder cards: {bad}. Never exported.")
    N = r1 - r0
    log(f"join: {len(chain)} parts, frames {r0}-{r1}, voice {asec:.6f} s total, {N} frames used; shot list {TLM.default_shotlist() or 'placeholder'}")
    # Join by copy with the concat demuxer. Parts are written with negative CTS offsets (no B-frame edit list), so each part
    # is exactly n/60 s and the join is exactly N/60 s (with edit lists every part came out about 5 ticks short and the
    # joined video 6 ms short, so avg_frame_rate was not 60/1).
    lst = out[:-4] + ".concat.txt"
    with open(lst, "w", encoding="utf-8") as fh:
        fh.write("ffconcat version 1.0\n")
        for p in chain: fh.write("file '%s'\n" % p[3].replace("\\", "/").replace("'", "'\\''"))
    vo = out[:-4] + ".video_only.mp4"; tmp = out[:-4] + ".tmp.mp4"
    r = run(["ffmpeg", "-hide_banner", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+negative_cts_offsets", vo])
    if r.returncode: raise SystemExit("concat failed: " + r.stderr[-2000:])
    got = nb_frames(vo, decode=True)
    if got != N: raise SystemExit(f"join: joined video has {got} frames, expected {N}")
    ass = ["-ss", f"{r0 / FPS:.6f}"] if r0 else []       # PCM WAV input: the seek is sample-exact
    r = run(["ffmpeg", "-hide_banner", "-y", "-i", vo, *ass, "-i", AUDIO, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
             "-af", "apad", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-t", f"{N / FPS:.6f}",
             "-movflags", "+faststart+negative_cts_offsets", tmp])
    if r.returncode: raise SystemExit("mux failed: " + r.stderr[-2000:])
    os.replace(tmp, out); os.remove(vo); os.remove(lst)
    if (r0, r1) == (0, total): CAPM.Captions().srt(out[:-4] + ".srt")
    ok, rows = file_checks(out, N)
    rep = [f"{out}", f"parts: {len(chain)}  flags: {flags}  frames {r0}-{r1}" + ("  (TEST RANGE: loudness rows measure only this stretch)" if (r0, r1) != (0, total) else "")] + [f"{a:5s} {b:36s} {c:40s} want {d}" for a, b, c, d in rows]
    rep.append("I cannot hear: the sound is measured, not listened to. Listen once on a phone speaker and once on earbuds.")
    open(out[:-4] + ".check.txt", "w", encoding="utf-8").write("\n".join(rep) + "\n")
    print("\n".join(rep)); log(f"join: {'ALL CHECKS PASS' if ok else 'SOME CHECKS FAILED'} -> {out}")
    return 0 if ok else 1


# ------------------------------------------------------------------ caption check on a rendered file
def cmd_capcheck(video):
    cp = CAPM.Captions(); words = {w["i"]: w for w in json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))}
    exp, keys = cp.change_frames(); exp = set(exp)
    y0, h = CAPM.BAND_Y0, CAPM.BAND_Y1 - CAPM.BAND_Y0
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", f"crop={W}:{h}:0:{y0}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    prev = None; det = set(); n = 0; on = []
    while True:
        b = p.stdout.read(W * h)
        if len(b) < W * h: break
        a = np.frombuffer(b, np.uint8).astype(np.int16)
        if prev is not None and (np.abs(a - prev) > 24).sum() > 40: det.add(n)
        on.append(int((a > 235).sum() > 300)); prev = a; n += 1
    p.wait()
    out = []
    # 1. data: every caption word against words.json
    late = [(w.i, w.text, w.frame, words[w.i]["f0"]) for ph in cp.phrases for w in ph.words if w.frame - words[w.i]["f0"] > 0]
    early = [(w.i, w.text, w.frame, words[w.i]["f0"]) for ph in cp.phrases for w in ph.words if w.frame - words[w.i]["f0"] < -2]
    offs = [w.frame - words[w.i]["f0"] for ph in cp.phrases for w in ph.words]
    out.append(f"caption words: {len(offs)} (script words {len(words)}); frame - words.json f0: "
               + ", ".join(f"{k:+d}: {offs.count(k)}" for k in sorted(set(offs))) + f"; late: {late or 'none'}; more than 2 early: {early or 'none'}")
    # 2. the file: every shown word arrives on its own frame
    arrivals = [(w.i, w.text, w.frame) for ph in cp.shown for w in ph.words if w.frame < cp.end_card_from]
    miss = [a for a in arrivals if a[2] not in det]
    out.append(f"shown words: {len(arrivals)}; arrival seen on its exact frame in the file: {len(arrivals) - len(miss)}; missing: {miss or 'none'}")
    extra = sorted(det - exp); lost = sorted(exp - det)
    out.append(f"caption-band changes in the file: {len(det)}; expected {len(exp)}; unexpected: {extra[:30] or 'none'}; expected but not seen: {lost[:30] or 'none'}")
    # 3. caption on screen
    want_on = [k is not None for k in keys]
    agree = sum(1 for a, b in zip(on, want_on) if bool(a) == b)
    out.append(f"frames with a caption: {sum(on)} of {n} ({sum(on) / max(1, n) * 100:.1f}%); expected {sum(want_on)} ({sum(want_on) / len(want_on) * 100:.1f}%); frames agreeing {agree}/{n}")
    out.append(f"captions from frame {cp.end_card_from} (end card): {sum(on[cp.end_card_from:])} frames with white text in the band (want 0)")
    print("\n".join(out)); return out


# ------------------------------------------------------------------ main
def main(argv):
    opts = {}; args = []; it = iter(argv)
    for a in it:
        if a in ("--grey", "--nocap", "--force", "--nograde", "--cards"): opts[a[2:]] = True
        elif a == "--parts": opts["parts"] = next(it)
        elif a == "--range": opts["range"] = (int(next(it)), int(next(it)))
        elif a == "--shotlist": os.environ["GENIUS_SHOTLIST"] = os.path.abspath(next(it))     # env: the part processes of run inherit it
        elif a == "--beats": os.environ["GENIUS_BEATS"] = os.path.abspath(next(it))
        else: args.append(a)
    if not args: print(__doc__); return 2
    cmd = args[0]
    if cmd == "part": return cmd_part(int(args[1]), int(args[2]), args[3], grey=bool(opts.get("grey")), nocap=bool(opts.get("nocap")), force=bool(opts.get("force")), grade=not opts.get("nograde"), cards=bool(opts.get("cards")))
    if cmd == "join": return cmd_join(args[1], opts)
    if cmd == "run": return cmd_run(int(args[1]) if len(args) > 1 else 4, opts)
    if cmd == "capcheck": cmd_capcheck(args[1]); return 0
    if cmd == "sample":                                  # the 15 s sample: frames 0..SAMPLE_END (end exclusive), final export settings
        opts["range"] = opts.get("range") or (0, TLM.SAMPLE_END)
        rc = cmd_run(int(args[1]) if len(args) > 1 else 4, opts)
        if rc: return rc
        return cmd_join(os.path.join(OUT, "genius_sample" + ("_grey" if opts.get("grey") else "") + ".mp4"), opts)
    R = Renderer(grey=bool(opts.get("grey")), nocap=bool(opts.get("nocap")), grade=not opts.get("nograde"))
    for n in R.notes: print(n)
    for w in R.tl.warn + (R.cap.warn if R.cap else []): print("WARN", w)
    if cmd == "still": cmd_still(R, int(args[1]), args[2])
    elif cmd == "sheet": cmd_sheet(R, args[1], opts.get("range"))
    elif cmd == "strip": cmd_strip(R, int(args[1]), int(args[2]), int(args[3]), args[4])
    else: print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
