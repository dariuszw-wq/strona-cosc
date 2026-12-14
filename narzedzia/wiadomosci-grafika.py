#!/usr/bin/env python3
# -*- coding: utf-8 -*-
u"""COSC — generator ilustracji do podstron wiadomosci (1200x630 PNG).

Celowo NIE generuje fotorealistycznych obrazow. Wiadomosci dotycza realnych
instytucji panstwowych i realnych postepowan; wygenerowane "zdjecie" budynku
z tablica urzedu albo munduru z naszywka czytelnik odebralby jako fotografie
z opisywanej sprawy. Zamiast tego rysujemy kartę z ikoną wektorową: zarys
budynku, dokumentu, pieczeci albo kalendarza w kolorze kategorii. Zadnych
godel, naszywek ani nazw instytucji na grafice.

Uzycie:
    python narzedzia/wiadomosci-grafika.py <kategoria> <tytul> <plik-wyjsciowy.png>

Wymaga modulu `cairosvg`. Na Windowsie prawdziwy cairosvg nie dziala (brak
natywnej biblioteki cairo), wiec podkladamy zastepnik renderujacy przez Chrome
w trybie headless — patrz PYTHONPATH w poleceniu wywolujacym.
"""
import sys, io, os, re, html as H

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_svg import svg_do_png

# ---------------------------------------------------------------- paleta ----
# Paleta COSC: indygo, navy, czerwien, jasne tlo. Zero zlota.
INDYGO = '#4636c9'
NAVY = '#16244c'
NAVY_D = '#111a3a'
CZERWIEN = '#d4213d'
JASNE = '#eef1f8'

# kolor akcentu i ikona per kategoria
KATEGORIE = {
    'Bezpieczeństwo': ('#d4213d', 'tarcza', 'BEZPIECZEŃSTWO'),
    'Rynek pracy':    ('#2E7D4F', 'teczka', 'RYNEK PRACY'),
    'Legislacja':     ('#4636c9', 'ustawa', 'LEGISLACJA'),
    'Urzędy':         ('#6d6ae0', 'urzad',  'URZĘDY'),
    'Orzecznictwo':   ('#0f766e', 'pieczec', 'ORZECZNICTWO'),
    'Wydarzenia':     ('#7c3aed', 'kalendarz', 'WYDARZENIA'),
    'Społeczeństwo':  ('#b45309', 'dom', 'SPOŁECZEŃSTWO'),
}
DOMYSLNA = ('#4636c9', 'ustawa', 'AKTUALNOŚCI')

# ------------------------------------------------------------------ ikony ----
# Kazda ikona rysowana w ukladzie 0..120 x 0..120, samymi liniami i prostymi
# ksztaltami. Bez tekstu, bez symboli instytucji.
IKONY = {
    # budynek urzedu: podstawa, kolumny, dach - bez tablicy i bez napisu
    'urzad': '''
<path d="M10 104 H110" stroke="%(a)s" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M18 96 V52 M38 96 V52 M60 96 V52 M82 96 V52 M102 96 V52"
      stroke="%(a)s" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M8 44 L60 16 L112 44 Z" fill="%(a)s"/>
<path d="M12 50 H108" stroke="%(a)s" stroke-width="7" stroke-linecap="round" fill="none"/>''',
    # dokument ustawy: kartka z zagieciem i liniami tekstu
    'ustawa': '''
<path d="M26 10 H74 L96 32 V110 H26 Z" fill="none" stroke="%(a)s" stroke-width="7"
      stroke-linejoin="round"/>
<path d="M74 10 V32 H96" fill="none" stroke="%(a)s" stroke-width="7" stroke-linejoin="round"/>
<path d="M42 54 H80 M42 70 H80 M42 86 H66" stroke="%(a)s" stroke-width="7" stroke-linecap="round"/>''',
    # tarcza: sam zarys, bez godla i bez naszywki
    'tarcza': '''
<path d="M60 10 L104 28 V62 C104 88 84 104 60 112 C36 104 16 88 16 62 V28 Z"
      fill="none" stroke="%(a)s" stroke-width="7" stroke-linejoin="round"/>
<path d="M60 36 V86" stroke="%(a)s" stroke-width="7" stroke-linecap="round"/>
<path d="M38 56 H82" stroke="%(a)s" stroke-width="7" stroke-linecap="round"/>''',
    # teczka: praca i zatrudnienie
    'teczka': '''
<rect x="12" y="38" width="96" height="66" rx="8" fill="none" stroke="%(a)s" stroke-width="7"/>
<path d="M46 38 V26 a6 6 0 0 1 6-6 h16 a6 6 0 0 1 6 6 v12" fill="none" stroke="%(a)s" stroke-width="7"/>
<path d="M12 66 H108" stroke="%(a)s" stroke-width="7"/>
<rect x="50" y="58" width="20" height="16" rx="4" fill="%(a)s"/>''',
    # pieczec urzedowa: okrag z wstega
    'pieczec': '''
<circle cx="60" cy="52" r="34" fill="none" stroke="%(a)s" stroke-width="7"/>
<circle cx="60" cy="52" r="18" fill="none" stroke="%(a)s" stroke-width="7"/>
<path d="M40 84 L34 114 L60 102 L86 114 L80 84" fill="none" stroke="%(a)s"
      stroke-width="7" stroke-linejoin="round"/>''',
    # kalendarz: terminy i wydarzenia
    'kalendarz': '''
<rect x="14" y="26" width="92" height="82" rx="8" fill="none" stroke="%(a)s" stroke-width="7"/>
<path d="M14 50 H106" stroke="%(a)s" stroke-width="7"/>
<path d="M38 14 V34 M82 14 V34" stroke="%(a)s" stroke-width="7" stroke-linecap="round"/>
<rect x="36" y="64" width="16" height="16" rx="3" fill="%(a)s"/>
<rect x="68" y="64" width="16" height="16" rx="3" fill="%(a)s"/>''',
    # dom: sprawy mieszkaniowe i spoleczne
    'dom': '''
<path d="M14 58 L60 18 L106 58" fill="none" stroke="%(a)s" stroke-width="7"
      stroke-linecap="round" stroke-linejoin="round"/>
<path d="M26 54 V106 H94 V54" fill="none" stroke="%(a)s" stroke-width="7" stroke-linejoin="round"/>
<rect x="50" y="74" width="20" height="32" rx="3" fill="%(a)s"/>''',
}


def zawin(t, maxc=26, maxl=4):
    u"""Dzieli tytul na wiersze. Nadmiar scala w ostatni wiersz i przycina."""
    slowa = t.split()
    linie, cur = [], ''
    for w in slowa:
        if len(cur) + len(w) + 1 <= maxc or not cur:
            cur = (cur + ' ' + w).strip()
        else:
            linie.append(cur); cur = w
    if cur:
        linie.append(cur)
    if len(linie) > maxl:
        linie = linie[:maxl]
        if len(linie[-1]) > maxc - 1:
            linie[-1] = linie[-1][:maxc - 1].rstrip()
        linie[-1] += '…'
    return linie


def esc(s):
    return H.escape(s, quote=False)


def zbuduj_svg(kategoria, tytul):
    akcent, ikona, plakietka = KATEGORIE.get(kategoria, DOMYSLNA)
    linie = zawin(tytul)
    fs = 44 if len(linie) <= 3 else 38
    lh = int(fs * 1.3)
    y0 = int(330 - (len(linie) * lh) / 2 + fs * 0.78)
    wiersze = '\n'.join(
        '<text x="80" y="%d" class="t">%s</text>' % (y0 + i * lh, esc(l))
        for i, l in enumerate(linie))
    rysunek = (IKONY.get(ikona) or IKONY['ustawa']) % {'a': akcent}

    return u'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs>
  <linearGradient id="tlo" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%%" stop-color="%(navy)s"/><stop offset="100%%" stop-color="%(navyd)s"/>
  </linearGradient>
</defs>
<style>
  .t{font-family:'IBM Plex Serif',Georgia,serif;font-weight:600;font-size:%(fs)dpx;fill:#ffffff}
  .pl{font-family:'IBM Plex Sans',Arial,sans-serif;font-weight:700;font-size:19px;
      letter-spacing:2.4px;fill:%(akcent)s}
  .mk{font-family:'IBM Plex Serif',Georgia,serif;font-weight:700;font-size:34px;fill:#ffffff}
  .op{font-family:'IBM Plex Sans',Arial,sans-serif;font-weight:500;font-size:17px;fill:#aab4c8}
  .st{font-family:'IBM Plex Sans',Arial,sans-serif;font-weight:600;font-size:17px;fill:#8e9ab2}
</style>
<rect width="1200" height="630" fill="url(#tlo)"/>
<rect x="0" y="0" width="1200" height="6" fill="%(akcent)s"/>

<!-- logo -->
<text x="80" y="92" class="mk">COSC</text>
<text x="190" y="84" class="op">Centrum Obsługi</text>
<text x="190" y="104" class="op">Spraw Cudzoziemców</text>

<!-- plakietka kategorii -->
<rect x="80" y="150" width="%(plw)d" height="40" rx="20" fill="none" stroke="%(akcent)s" stroke-width="2"/>
<text x="%(plx)d" y="177" class="pl">%(plakietka)s</text>

<!-- tytul -->
%(wiersze)s

<!-- ikona kategorii, bez godel i nazw instytucji -->
<g transform="translate(900,210) scale(2.1)" opacity="0.92">
%(rysunek)s
</g>

<text x="80" y="566" class="st">cosc.org.pl · aktualności dla cudzoziemców</text>
<rect x="0" y="606" width="1200" height="24" fill="%(akcent)s" opacity="0.9"/>
</svg>''' % {
        'navy': NAVY, 'navyd': NAVY_D, 'akcent': akcent, 'fs': fs,
        'plakietka': esc(plakietka), 'plw': 40 + int(len(plakietka) * 14.6),
        'plx': 80 + 20, 'wiersze': wiersze, 'rysunek': rysunek,
    }


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    kategoria, tytul, wyjscie = sys.argv[1], sys.argv[2], sys.argv[3]
    svg = zbuduj_svg(kategoria, tytul)
    katalog = os.path.dirname(os.path.abspath(wyjscie))
    if katalog:
        os.makedirs(katalog, exist_ok=True)
    silnik = svg_do_png(svg, wyjscie, 1200, 630)
    print('%s (%d kB, %s)' % (wyjscie, os.path.getsize(wyjscie) // 1024, silnik))
    return 0


if __name__ == '__main__':
    sys.exit(main())
