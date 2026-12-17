"""python voice.py      narration_raw.mp3 -> narration.wav (gaps over 0.45 s cut to 0.35 s, -14 LUFS) + words.json
Read the printed text against the script and correct wrong words in words.json ("w") by hand. GAPS = {word number: extra seconds after it}."""
import json, os, re, subprocess
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
GAPS = {}
TAIL = 0.8                                  # seconds kept after the last word, for the end card
SR = 48000
PIPE = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]


def ff(args, data=None):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *args], input=data, capture_output=True)
    if r.returncode: raise SystemExit(r.stderr.decode("utf8", "replace")[-1500:])
    return r


def tighten(a):
    n = SR // 100; r = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); q = r < max(1e-4, np.percentile(r, 90) * .04)
    out, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        part = a[i * n:j * n]
        if q[i] and (j - i > 45 or i == 0):
            keep = int((.35 if i else .03) * SR)
            if len(part) > keep: part = np.concatenate([part[:keep // 2], part[len(part) - (keep - keep // 2):]])
        out.append(part); i = j
    return np.concatenate(out)


def listen(a):
    from faster_whisper import WhisperModel
    b = ff([*PIPE, "-ar", "16000", "-f", "f32le", "-"], a.tobytes()).stdout
    seg, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(np.frombuffer(b, np.float32).copy(), word_timestamps=True)
    return [[w.word.strip(), w.start, w.end] for s in seg for w in s.words]


a = tighten(np.frombuffer(ff(["-i", "narration_raw.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32))
ws = listen(a)
for i in sorted(GAPS, reverse=True):
    at = int((ws[i - 1][2] + ws[min(i, len(ws) - 1)][1]) / 2 * SR)
    a = np.concatenate([a[:at], np.zeros(int(GAPS[i] * SR), np.float32), a[at:]])
    for w in ws[i:]: w[1] += GAPS[i]; w[2] += GAPS[i]
end = int((ws[-1][2] + TAIL) * SR); a = np.concatenate([a[:end], np.zeros(max(0, end - len(a)), np.float32)])
a = np.concatenate([a, np.zeros(-len(a) % (SR // 60), np.float32)])      # a whole number of frames
m = json.loads(re.findall(r"\{[^{}]*\}", ff([*PIPE, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], a.tobytes()).stderr.decode("utf8", "replace"))[-1])
gain = -14 - float(m["input_i"])
for _ in range(3):                                                      # gain + limiter until it measures -14
    ff([*PIPE, "-af", f"volume={gain}dB,alimiter=limit=0.74:level=false,pan=stereo|c0=c0|c1=c0", "-ar", str(SR), "-c:a", "pcm_s16le", "narration.wav"], a.tobytes())
    e = ff(["-i", "narration.wav", "-af", "ebur128", "-f", "null", "-"]).stderr.decode("utf8", "replace"); i_ = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    if abs(i_ + 14) < .25: break
    gain += -14 - i_
out, sen, prev = [], 1, -1
for i, (w, s, e) in enumerate(ws, 1):
    f0 = max(prev + 1, int((s - .008) * 60), 0); prev = f0
    out.append(dict(i=i, w=w, t0=round(s, 3), t1=round(e, 3), f0=f0, f1=int(e * 60), sentence=sen))
    if w[-1] in ".?!": sen += 1
json.dump(out, open("words.json", "w", encoding="utf8"), indent=0, ensure_ascii=False)
json.dump(len(a) // (SR // 60), open("total_frames.json", "w"))
print(" ".join(f"{w['i']}:{w['w']}" for w in out)); print(f"{len(a) / SR:.2f} s, {len(a) // (SR // 60)} frames, {i_:.1f} LUFS")
