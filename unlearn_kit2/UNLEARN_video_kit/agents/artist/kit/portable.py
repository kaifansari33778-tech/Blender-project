"""Fonts on any computer: a Windows font that is missing is replaced by a heavy free one.
Best match: put ArchivoBlack-Regular.ttf (Google Fonts) in this folder. Imported by doodle.py and depthlight.py."""
import os, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if not getattr(skia, "_unlearn_fonts", False):
    skia._unlearn_fonts = True
    _real = skia.Typeface.MakeFromFile
    _said = set()

    def _load(path, *a):
        if os.path.exists(path): return _real(path, *a)
        own = os.path.join(HERE, "ArchivoBlack-Regular.ttf")
        if os.path.exists(own): return _real(own)
        st = skia.FontStyle(skia.FontStyle.kBlack_Weight, skia.FontStyle.kNormal_Width, skia.FontStyle.kUpright_Slant)
        for fam in ("Archivo Black", "Arial Black", "Montserrat", "Poppins", "Noto Sans", "DejaVu Sans", "Liberation Sans", "Arial"):
            t = skia.FontMgr().matchFamilyStyle(fam, st)
            if t:
                if path not in _said: _said.add(path); print("font:", os.path.basename(path), "not here, using", fam)
                return t
        raise SystemExit("No usable font: put ArchivoBlack-Regular.ttf in agents/artist/kit/")
    skia.Typeface.MakeFromFile = staticmethod(_load)
