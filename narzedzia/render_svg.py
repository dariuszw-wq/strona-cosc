# -*- coding: utf-8 -*-
u"""Renderowanie SVG do PNG — niezaleznie od tego, czy dziala cairosvg.

Na maszynie roboczej (Windows) `import cairosvg` przechodzi, ale render wywala sie
na OSError: no library called "cairo-2" — brakuje natywnej biblioteki cairo, a pip
jej nie dociaga. Zadania zaplanowane maja dzialac bez ingerencji czlowieka, wiec
ten modul sam dobiera sposob renderowania:

  1. prawdziwy cairosvg, jesli faktycznie renderuje,
  2. Chrome w trybie headless (zawsze obecny na tej maszynie).

Chrome dodatkowo dociaga IBM Plex z Google Fonts — fontow nie ma w systemie, wiec
bez tego karty wychodzilyby domyslnym krojem i odstawaly od reszty serwisu.
"""
import io, os, re, shutil, subprocess, tempfile, time

CHROME_SCIEZKI = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
]

SZABLON = u'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=block" rel="stylesheet">
<style>html,body{margin:0;padding:0;width:%(w)dpx;height:%(h)dpx;overflow:hidden;background:#0b1226}
svg{display:block;width:%(w)dpx;height:%(h)dpx}</style></head><body>%(svg)s</body></html>'''


def _chrome():
    for p in CHROME_SCIEZKI:
        if os.path.exists(p):
            return p
    return shutil.which('chrome') or shutil.which('google-chrome') or shutil.which('chromium')


def _przez_cairosvg(svg, wyjscie, w, h):
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode('utf-8'), write_to=wyjscie,
                     output_width=w, output_height=h)
    return os.path.exists(wyjscie) and os.path.getsize(wyjscie) > 0


def _przez_chrome(svg, wyjscie, w, h):
    exe = _chrome()
    if not exe:
        raise RuntimeError(u'nie znalazlem Chrome do renderowania SVG')
    katalog = tempfile.mkdtemp(prefix='cosc-svg-')
    html = os.path.join(katalog, 'karta.html')
    io.open(html, 'w', encoding='utf-8').write(SZABLON % {'w': w, 'h': h, 'svg': svg})
    tmp_png = os.path.join(katalog, 'out.png')
    subprocess.run([exe, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=1',
                    '--window-size=%d,%d' % (w, h),
                    '--virtual-time-budget=8000',
                    '--screenshot=' + tmp_png,
                    'file:///' + html.replace('\\', '/')],
                   capture_output=True, timeout=120)
    for _ in range(20):
        if os.path.exists(tmp_png) and os.path.getsize(tmp_png) > 0:
            break
        time.sleep(0.5)
    if not os.path.exists(tmp_png):
        raise RuntimeError(u'Chrome nie wygenerowal zrzutu: %s' % tmp_png)
    docelowy = os.path.dirname(os.path.abspath(wyjscie))
    if docelowy:
        os.makedirs(docelowy, exist_ok=True)
    shutil.copyfile(tmp_png, wyjscie)
    shutil.rmtree(katalog, ignore_errors=True)
    return True


def svg_do_png(svg, wyjscie, szerokosc=1200, wysokosc=630):
    u"""Renderuje SVG do pliku PNG. Zwraca nazwe uzytego silnika."""
    try:
        if _przez_cairosvg(svg, wyjscie, szerokosc, wysokosc):
            return 'cairosvg'
    except Exception:
        pass
    _przez_chrome(svg, wyjscie, szerokosc, wysokosc)
    return 'chrome'
