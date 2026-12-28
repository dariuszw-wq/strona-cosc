# -*- coding: utf-8 -*-
"""Pobiera obraz z URL, kadruje do 1200x630 i nanosi znak COSC na dole.

Uzycie: python narzedzia/przygotuj-foto.py <url> <plik-wyjsciowy.jpg>
"""
import io, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

KAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
ZNAK = 'cosc.org.pl'

def font(px, bold=True):
    for n in ('seguisb.ttf' if bold else 'segoeui.ttf', 'arialbd.ttf', 'arial.ttf'):
        p = os.path.join(r'C:\Windows\Fonts', n)
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, px)
            except Exception:
                pass
    return ImageFont.load_default()

def kadruj(im):
    im = im.convert('RGB')
    sk = max(W / im.width, H / im.height)
    nowy = im.resize((max(W, int(im.width * sk)), max(H, int(im.height * sk))), Image.LANCZOS)
    x = (nowy.width - W) // 2
    y = (nowy.height - H) // 2
    return nowy.crop((x, y, x + W, y + H))

def znakuj(im):
    pas = Image.new('RGBA', (W, 58), (22, 36, 76, 215))
    im = im.convert('RGBA')
    im.alpha_composite(pas, (0, H - 58))
    d = ImageDraw.Draw(im)
    f = font(23)
    fm = font(16, False)
    logo = os.path.join(KAT, 'favicon-96.png')
    x = 26
    if os.path.exists(logo):
        lg = Image.open(logo).convert('RGBA').resize((34, 34), Image.LANCZOS)
        im.alpha_composite(lg, (x, H - 58 + 12))
        x += 46
    d.text((x, H - 58 + 16), ZNAK, font=f, fill=(255, 255, 255, 255))
    opis = 'Ilustracja redakcyjna \u2014 nie jest fotografi\u0105 ze zdarzenia'
    sz = d.textlength(opis, font=fm)
    d.text((W - 26 - sz, H - 58 + 21), opis, font=fm, fill=(200, 208, 226, 255))
    return im.convert('RGB')

def main():
    url, wy = sys.argv[1], sys.argv[2]
    if url.startswith('http'):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r:
            dane = r.read()
        im = Image.open(io.BytesIO(dane))
    else:
        im = Image.open(url)
    if '--si' in sys.argv[3:]:
        from oznacz_si import mark
        gotowe = mark(kadruj(im))
    else:
        gotowe = znakuj(kadruj(im))
    gotowe.save(wy, 'JPEG', quality=88, optimize=True)
    print('%s  (%d kB)' % (os.path.basename(wy), os.path.getsize(wy) // 1024))

if __name__ == '__main__':
    main()
