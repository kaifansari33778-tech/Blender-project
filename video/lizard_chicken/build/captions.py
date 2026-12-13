"""Editor: word-by-word captions for the lizard_chicken build (copied unchanged from video/friends/build on 2026-12-13). Before: the friends build (copied unchanged from old_mountain). Before: the old_mountain build (copied unchanged from dog_farmer). Before: the dog_farmer build (copied unchanged from fish_market). Before that: the fish_market build (copied unchanged from video/crow_resentment/build). Before: the crow_resentment build (copied unchanged from video/genius_habits/build). Before: the genius_habits build (copied unchanged from video/crab_pulls/build). Before: the Army build (copied unchanged from video/butterfly_cockroach/build/captions.py on 2026-12-07, widened word gap space x 0.9 + 24 px included).

Source: ../captions.json (the Editor's phrases and word frames) + captions.overrides in the shot list timeline.py uses (Director), if any.
No caption word from the end card's first frame (timeline.END_CARD_FROM: "Follow Unlearn for more stories like this." is on the card).
Lettering: the Artist kit (agents/artist/kit/doodle.py): CAPTION_FONT, CAP_H, CAP_TOP, CAP_PITCH, _cap_size and the same three
paints as doodle.caption() (soft dark glow stroke 22 px blurred 7 and dropped 3 px; solid black edge, stroke 12 = about 6 px
outside the letter; white or red fill), so stills and video match.

Rules (agents/editor/EDITOR.md): white capitals 42 px high, first line top y 1321, line pitch 68, centred on x 540, two lines
at most; each word sits at its final place from the start and appears on its own frame; pop over 4 frames 80% 110% 103% 100%
from the word's own centre; the phrase clears in one frame as the next one's first word shows; red key words; an enlarged
line is the kit's 1.5x; captions never move with the picture; nothing on the end card.

Drawing order: all glows, then all edges, then all fills, so a neighbour's glow never dirties a letter.
Each word is pre-rendered once per pop size and layer; each caption state (phrase + pop stage of every visible word) is
composited once into a band image and reused for every frame that shows it.
"""
import json, os, sys
from collections import OrderedDict
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROJ = os.path.dirname(os.path.dirname(ROOT))
sys.path.insert(0, os.path.join(PROJ, "agents", "artist", "kit"))
import doodle as K                                    # noqa: E402
if HERE not in sys.path: sys.path.insert(0, HERE)
import timeline as TLM                                # noqa: E402  (which shot list, where the end card starts)

W = 1080
CAP_H, CAP_TOP, CAP_PITCH, CAP_FONT = K.CAP_H, K.CAP_TOP, K.CAP_PITCH, K.CAPTION_FONT
ENLARGE = 1.5                                         # the kit's enlarged size (doodle.caption big=True)
POP = (0.80, 1.10, 1.03, 1.0)                         # scale on the word's frames 0, 1, 2, 3+ (Emu War: the 1.25 peak made popped words touch)
MAX_LINE = 800
BAND_Y0, BAND_Y1 = 1200, 1600                         # the band the caption images cover (full width)
WHITE, RED = "#ffffff", "#f0262c"                     # the kit's caption red


def _paints(layer, k, red):
    if layer == 0: return K.strokep(K.C("#000000", 120), 22 * k, blur=7 * k)
    if layer == 1: return K.strokep(K.C("#0c090b"), 12 * k)
    return K.fillp(K.C(RED if red else WHITE))


class Word:
    def __init__(s, i, text, frame, red, line):
        s.i, s.text, s.frame, s.red, s.line = i, text, frame, red, line
        s.x = s.w = s.cx = s.cy = 0.0
        s.spr = {}                                    # (stage, layer) -> (image, left, top) in frame pixels


def _rebalance(lines):
    """never a single short word alone on a line (2026-12-05, 15 s test: "HOW HE PULLED / IT" while OFF had not yet popped): two lines of the
    same size are re-split so that neither holds one word, the second never opens on a word of two letters or fewer (it would stand alone
    in the word-by-word reveal), and the two lengths are as even as possible. Enlarged lines and one-line phrases are left as they are."""
    if len(lines) != 2 or lines[0]["scale"] != lines[1]["scale"]: return lines
    ws = lines[0]["words"] + lines[1]["words"]
    if len(ws) < 3: return lines
    ART = ("A", "AN", "THE", "OF")                    # a line never ENDS on one of these; a line may open on one (it leads into its noun: "A SINGLE ONE")
    if all(len(L["words"]) > 1 for L in lines) and (len(lines[1]["words"][0].text) > 2 or lines[1]["words"][0].text in ART) and lines[0]["words"][-1].text not in ART: return lines
    n = lambda a: sum(len(w.text) for w in a) + len(a) - 1
    k = min(range(1, len(ws)), key=lambda k: abs(n(ws[:k]) - n(ws[k:])) + (100 if k == 1 or k == len(ws) - 1 else 0) + (30 if len(ws[k].text) <= 2 and ws[k].text not in ART else 0)
            + (500 if ws[k - 1].text in ART else 0))
    for i, w in enumerate(ws): w.line = 0 if i < k else 1
    return [dict(lines[0], words=ws[:k]), dict(lines[1], words=ws[k:])]


class Phrase:
    def __init__(s, p):
        s.n, s.inf, s.outf, s.text = p["n"], p["in"], p["out"], p["text"]
        s.hidden = False
        s.lines = []
        for li, L in enumerate(p["lines"]):
            s.lines.append(dict(scale=ENLARGE if L.get("scale", 1.0) > 1.0 else 1.0,
                                words=[Word(w["i"], w["text"], w["frame"], bool(w.get("red")), li) for w in L["words"]]))
        s.lines = _rebalance(s.lines)
    @property
    def words(s): return [w for L in s.lines for w in L["words"]]


class Captions:
    def __init__(s, path=None, shotlist=None, end_card_from=None):
        path = path or os.path.join(ROOT, "captions.json"); shotlist = shotlist or TLM.default_shotlist()
        cj = json.load(open(path, encoding="utf-8"))
        sl = json.load(open(shotlist, encoding="utf-8")) if shotlist and os.path.exists(shotlist) else {}
        s.total = cj["total_frames"]
        s.phrases = [Phrase(p) for p in cj["phrases"]]
        s.by_n = {p.n: p for p in s.phrases}
        s.warn = []
        ov = sl.get("captions") if isinstance(sl.get("captions"), dict) else {}
        for o in ov.get("overrides", []):
            p = s.by_n.get(o["phrase"])
            if p is None: s.warn.append(f"override for missing phrase {o['phrase']}"); continue
            if "text" in o and o["text"] != p.text: s.warn.append(f"phrase {p.n}: override text '{o['text']}' differs from captions.json '{p.text}'")
            if o.get("hide"): p.hidden = True
            if "set_emphasis" in o:
                for w in p.words: w.red = False
                for L in p.lines: L["scale"] = 1.0
                for e in o["set_emphasis"]:
                    word, _, kind = e.partition(" ")
                    for L in p.lines:
                        for w in L["words"]:
                            if w.text == word.upper():
                                if kind.startswith("red"): w.red = True
                                if kind.startswith("enlarged"): L["scale"] = ENLARGE
            for word in o.get("add_red", []):
                hit = [w for w in p.words if w.text == word.upper()]
                if not hit: s.warn.append(f"phrase {p.n}: add_red word '{word}' not found")
                for w in hit: w.red = True
        # the end card carries its own words: no caption word from the card's first frame
        if end_card_from is None: end_card_from = int(sl.get("end_card_from", TLM.END_CARD_FROM))
        s.end_card_from = end_card_from
        for p in s.phrases:
            if p.inf >= end_card_from: p.hidden = True
        s.shown = [p for p in s.phrases if not p.hidden]
        # cross-check against the Director's lists
        reds = [dict(phrase=p.n, word=w.text) for p in s.shown for w in p.words if w.red]
        big = [p.n for p in s.shown if any(L["scale"] > 1 for L in p.lines)]
        if "red_words_after_overrides" in ov and reds != ov["red_words_after_overrides"]:
            s.warn.append(f"red words {reds} differ from the shot list's {ov['red_words_after_overrides']}")
        if "enlarged_after_overrides" in ov and big != ov["enlarged_after_overrides"]:
            s.warn.append(f"enlarged phrases {big} differ from the shot list's {ov['enlarged_after_overrides']}")
        if "hidden_phrases" in ov and sorted(p.n for p in s.phrases if p.hidden) != sorted(ov["hidden_phrases"]):
            s.warn.append(f"hidden phrases {[p.n for p in s.phrases if p.hidden]} differ from the shot list's {ov['hidden_phrases']}")
        s.reds, s.big = reds, big
        s._layout()
        s._starts = [p.inf for p in s.phrases]
        s._cache = OrderedDict()
        s.cache_hits = s.cache_miss = 0

    # ---------------------------------------------------------------- layout (never changes while a phrase is up)
    def _font(s, scale):
        return skia.Font(K.face(CAP_FONT), K._cap_size(CAP_H * scale))

    def _layout(s):
        s.widths = []
        for p in s.phrases:
            top = CAP_TOP; prev = None
            for L in p.lines:
                k = L["scale"]
                if prev is not None: top = prev_base + (CAP_PITCH - CAP_H) * max(k, prev)
                f = s._font(k); sp = f.measureText(" ") * .9 + 24 * k    # +24: the thick outline and the 110 % pop of a long word ate the gap ("WEREVETERANS", "ACOCKROACH")
                ws = L["words"]; tw = sum(f.measureText(w.text) for w in ws) + sp * (len(ws) - 1)
                x = W / 2 - tw / 2; base = top + CAP_H * k
                for w in ws:
                    w.w = f.measureText(w.text); w.x = x; w.base = base; w.size = f.getSize(); w.k = k
                    w.cx = x + w.w / 2; w.cy = base - CAP_H * k / 2
                    x += w.w + sp
                L["width"] = tw; L["top"] = top; L["base"] = base
                s.widths.append((p.n, " ".join(w.text for w in ws), round(tw), k))
                if tw > MAX_LINE and not p.hidden: s.warn.append(f"phrase {p.n} line '{' '.join(w.text for w in ws)}' is {tw:.0f} px wide (limit {MAX_LINE})")
                prev_base = base; prev = k

    # ---------------------------------------------------------------- one word, one pop size, one layer, rendered once
    def _sprite(s, w, stage, layer):
        key = (stage, layer)
        if key not in w.spr:
            k = POP[stage]
            f = skia.Font(K.face(CAP_FONT), w.size * k)
            ww = f.measureText(w.text)
            pad = int(40 * w.k * k) + 4
            sw = int(ww + 2 * pad); sh = int(CAP_H * w.k * k + 2 * pad + 20 * w.k * k)
            surf = skia.Surface(sw, sh); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
            # word centre (cx, cy) maps to the sprite point (sw/2, pad + cap*k/2)
            bx = sw / 2 - ww / 2; by = pad + CAP_H * w.k * k
            dy = 3 * k if layer == 0 else 0
            c.drawString(w.text, bx, by + dy, f, _paints(layer, k, w.red))     # edge widths as the kit: not scaled by the 1.5x
            img = surf.makeImageSnapshot()
            w.spr[key] = (img, w.cx - sw / 2, w.cy - (pad + CAP_H * w.k * k / 2))
        return w.spr[key]

    # ---------------------------------------------------------------- what is on screen at frame f
    def phrase_at(s, f):
        import bisect
        i = bisect.bisect_right(s._starts, f) - 1
        if i < 0: return None
        p = s.phrases[i]
        if p.hidden or not (p.inf <= f < p.outf) or f >= s.end_card_from: return None
        return p

    def visible(s, f):
        """(phrase, [(word, stage)]) or (None, [])."""
        p = s.phrase_at(f)
        if p is None: return None, []
        return p, [(w, min(f - w.frame, 3)) for w in p.words if w.frame <= f]

    def state_key(s, f):
        p, vis = s.visible(f)
        return None if p is None else (p.n, tuple(st for _, st in vis))

    def band(s, f):
        """skia.Image of the caption band (W x BAND_Y1-BAND_Y0) for frame f, or None."""
        key = s.state_key(f)
        if key is None: return None
        img = s._cache.get(key)
        if img is not None:
            s._cache.move_to_end(key); s.cache_hits += 1; return img
        s.cache_miss += 1
        p, vis = s.visible(f)
        surf = skia.Surface(W, BAND_Y1 - BAND_Y0); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        paint = skia.Paint(AntiAlias=True)
        for layer in (0, 1, 2):
            for w, stage in vis:
                img, x, y = s._sprite(w, stage, layer)
                c.drawImage(img, x, y - BAND_Y0, skia.SamplingOptions(), paint)
        img = surf.makeImageSnapshot()
        s._cache[key] = img
        while len(s._cache) > 12: s._cache.popitem(last=False)
        return img

    def draw(s, c, f):
        img = s.band(f)
        if img is not None: c.drawImage(img, 0, BAND_Y0)

    # ---------------------------------------------------------------- for checks
    def change_frames(s):
        """every frame on which the caption picture differs from the frame before (word arrivals, pop stages, clears)."""
        keys = [s.state_key(f) for f in range(s.total)]
        return [f for f in range(1, s.total) if keys[f] != keys[f - 1]], keys

    def srt(s, path, include_hidden=True, fps=60):
        def ts(fr):
            ms = int(round(fr * 1000 / fps)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
            return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"
        out = []; k = 0
        for p in s.phrases:
            if p.hidden and not include_hidden: continue
            k += 1
            out.append(f"{k}\n{ts(p.inf)} --> {ts(p.outf)}\n" + "\n".join(" ".join(w.text for w in L["words"]) for L in p.lines) + "\n")
        open(path, "w", encoding="utf-8").write("\n".join(out))


if __name__ == "__main__":
    cp = Captions()
    for w in cp.warn: print("WARN", w)
    print("phrases", len(cp.phrases), "shown", len(cp.shown), "hidden", [p.n for p in cp.phrases if p.hidden])
    print("red", cp.reds); print("enlarged", cp.big)
    print("widest lines:"); [print("  ", x) for x in sorted(cp.widths, key=lambda x: -x[2])[:6]]
