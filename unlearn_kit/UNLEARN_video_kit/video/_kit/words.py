"""python words.py   (run in video/<story>/dzine)
../narration_raw.mp3 -> ../voice.wav (gaps over 0.45 s cut to 0.35 s, -14 LUFS, stereo 48 k), ../words.json, ../audio_len.txt.
Then compare the printed text with the script and correct wrong words in words.json by hand.
Want a pause for a picture? Edit GAPS: {word index: extra seconds after it} and run again."""
import json, subprocess, sys
import numpy as np
GAPS = {}
SR = 48000


def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).copy()


def listen(a):
    from faster_whisper import WhisperModel
    b = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '16000', '-f', 'f32le', '-'],
                       input=a.tobytes(), capture_output=True, check=True).stdout
    m = WhisperModel('small.en', device='cpu', compute_type='int8')
    seg, _ = m.transcribe(np.frombuffer(b, np.float32).copy(), word_timestamps=True)
    return [dict(w=w.word.strip(), s=round(w.start, 3), e=round(w.end, 3)) for s in seg for w in s.words]


def tighten(a):
    """Silence = quiet 10 ms blocks; long ones are shortened, short ones stay, so pauses stay unequal."""
    n = SR // 100
    r = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1))
    q = r < max(1e-4, np.percentile(r, 90) * 0.04)
    out, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]:
            j += 1
        part = a[i * n:j * n].copy()
        if q[i] and (j - i) > 45 or q[i] and i == 0:
            keep = int(0.35 * SR) if i else int(0.03 * SR)
            part = np.concatenate([part[:keep // 2], part[len(part) - (keep - keep // 2):]]) if len(part) > keep else part
        out.append(part)
        i = j
    return np.concatenate(out)


a = tighten(load('../narration_raw.mp3'))
words = listen(a)
for i in sorted(GAPS, reverse=True):
    at = int((words[i]['e'] + words[min(i + 1, len(words) - 1)]['s']) / 2 * SR)
    a = np.concatenate([a[:at], np.zeros(int(GAPS[i] * SR), np.float32), a[at:]])
    for w in words[i + 1:]:
        w['s'] = round(w['s'] + GAPS[i], 3); w['e'] = round(w['e'] + GAPS[i], 3)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                'pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '../voice.wav'], input=a.tobytes(), check=True)
json.dump(words, open('../words.json', 'w'), indent=0)
open('../audio_len.txt', 'w').write(str(len(a) / SR + 0.5))                # half a second of end card after the last word
for i, w in enumerate(words):
    print(f"{i}:{w['w']}@{w['s']:.2f}", end='  ')
print('\nlength', round(len(a) / SR, 2))
