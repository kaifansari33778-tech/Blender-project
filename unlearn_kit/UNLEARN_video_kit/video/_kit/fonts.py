"""Fonts on any computer. Windows has the originals; elsewhere put a .ttf beside this file
(Archivo Black for 'big' is the closest free match) or the heaviest installed font is used."""
import os, skia
HERE = os.path.dirname(os.path.abspath(__file__))
W = 'C:/Windows/Fonts/'
WANT = {'big': ['ArchivoBlack-Regular.ttf', W + 'ariblk.ttf'], 'cap': ['ArchivoBlack-Regular.ttf', W + 'ARLRDBD.TTF'],
        'ui': ['Inter-SemiBold.ttf', W + 'seguisb.ttf'], 'uib': ['Inter-Bold.ttf', W + 'segoeuib.ttf']}


def face(kind):
    names = WANT[kind]
    for p in ([names[1], os.path.join(HERE, names[0])]):
        if os.path.exists(p):
            return skia.Typeface.MakeFromFile(p)
    style = skia.FontStyle(skia.FontStyle.kBlack_Weight if kind in ('big', 'cap') else skia.FontStyle.kBold_Weight,
                           skia.FontStyle.kNormal_Width, skia.FontStyle.kUpright_Slant)
    for fam in ('Archivo Black', 'Arial Black', 'Inter', 'Montserrat', 'Poppins', 'Noto Sans', 'DejaVu Sans', 'Liberation Sans', 'Arial'):
        t = skia.FontMgr().matchFamilyStyle(fam, style)
        if t:
            print('font:', kind, '->', fam, '(original not found)')
            return t
    raise SystemExit('No usable font: put ArchivoBlack-Regular.ttf beside fonts.py')
