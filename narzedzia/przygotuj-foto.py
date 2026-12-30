# -*- coding: utf-8 -*-
"""Pobiera obraz z URL, kadruje do 1200x630 i nanosi znak COSC na dole.

Uzycie: python narzedzia/przygotuj-foto.py <url> <plik-wyjsciowy.jpg>
"""
import io, os, sys, urllib.request
from PIL import Image

KAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
def kadruj(im):
    im = im.convert('RGB')
    sk = max(W / im.width, H / im.height)
    nowy = im.resize((max(W, int(im.width * sk)), max(H, int(im.height * sk))), Image.LANCZOS)
    x = (nowy.width - W) // 2
    y = (nowy.height - H) // 2
    return nowy.crop((x, y, x + W, y + H))

def main():
    url, wy = sys.argv[1], sys.argv[2]
    if url.startswith('http'):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r:
            dane = r.read()
        im = Image.open(io.BytesIO(dane))
    else:
        im = Image.open(url)
    from oznacz_si import mark, ROOT, process
    from pathlib import Path
    dest=Path(wy).resolve()
    si='--si' in sys.argv[3:]
    if dest.is_relative_to(ROOT) and dest.relative_to(ROOT).parts[0] in ('img','og','assets'):
        kadruj(im).save(wy,'JPEG',quality=98)
        process([dest],si)
    else:
        mark(kadruj(im),si).save(wy,'JPEG',quality=94,optimize=True)
    print('%s  (%d kB)' % (os.path.basename(wy), os.path.getsize(wy) // 1024))

if __name__ == '__main__':
    main()
