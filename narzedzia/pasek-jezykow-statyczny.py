# -*- coding: utf-8 -*-
"""Wstawia STATYCZNY, skanowalny pasek wersji jezykowych do kazdej strony.

Powod: dotad odnosniki do /en/ /es/ /uk/ /ru/ /fr/ istnialy wylacznie jako
<link rel="alternate" hreflang> oraz w przelaczniku budowanym przez JS.
Google traktuje takie strony jak sieroty - stad status "Strona wykryta,
obecnie niezindeksowana". Pasek daje kazdej wersji prawdziwy <a href>.

Zrodlem adresow sa WYLACZNIE wlasne znaczniki hreflang danego pliku.
Uruchomienie powtorne niczego nie dubluje (znacznik lang-static).
"""
import io, os, re, sys

NAZWY = {
    'pl': 'Polski', 'en': 'English', 'es': 'Espa\u00f1ol',
    'uk': '\u0423\u043a\u0440\u0430\u0457\u043d\u0441\u044c\u043a\u0430',
    'ru': '\u0420\u0443\u0441\u0441\u043a\u0438\u0439', 'fr': 'Fran\u00e7ais',
}
PODPIS = {
    'pl': 'Ta strona w innych j\u0119zykach', 'en': 'This page in other languages',
    'es': 'Esta p\u00e1gina en otros idiomas',
    'uk': '\u0426\u044f \u0441\u0442\u043e\u0440\u0456\u043d\u043a\u0430 \u0456\u043d\u0448\u0438\u043c\u0438 \u043c\u043e\u0432\u0430\u043c\u0438',
    'ru': '\u042d\u0442\u0430 \u0441\u0442\u0440\u0430\u043d\u0438\u0446\u0430 \u043d\u0430 \u0434\u0440\u0443\u0433\u0438\u0445 \u044f\u0437\u044b\u043a\u0430\u0445',
    'fr': 'Cette page dans d\u2019autres langues',
}
RE_ALT = re.compile(
    r'<link\s+rel="alternate"\s+hreflang="([a-z-]+)"\s+href="([^"]+)"', re.I)


def jezyk_pliku(sciezka):
    czesci = sciezka.replace('\\', '/').split('/')
    for c in czesci:
        if c in ('en', 'es', 'uk', 'ru', 'fr'):
            return c
    return 'pl'


def zbuduj(wersje, wlasny):
    pozycje = []
    for kod, url in wersje:
        if kod == 'x-default':
            continue
        etykieta = NAZWY.get(kod)
        if not etykieta:
            continue
        if kod == wlasny:
            pozycje.append(
                '<strong lang="%s">%s</strong>' % (kod, etykieta))
        else:
            pozycje.append(
                '<a href="%s" hreflang="%s" lang="%s">%s</a>'
                % (url, kod, kod, etykieta))
    if len(pozycje) < 2:
        return None
    return ('<nav class="lang-static" aria-label="%s"><span>%s:</span> %s</nav>'
            % (PODPIS.get(wlasny, PODPIS['pl']),
               PODPIS.get(wlasny, PODPIS['pl']),
               ' \u00b7 '.join(pozycje)))


def main(katalog):
    zmienione = pominiete = 0
    for korzen, katalogi, pliki in os.walk(katalog):
        if '.git' in korzen or 'node_modules' in korzen:
            continue
        for nazwa in pliki:
            if not nazwa.endswith('.html') or 'bak' in nazwa:
                continue
            sciezka = os.path.join(korzen, nazwa)
            tekst = io.open(sciezka, encoding='utf-8',
                            errors='replace', newline='').read()
            if 'lang-static' in tekst:
                pominiete += 1
                continue
            wersje = RE_ALT.findall(tekst)
            if not wersje:
                pominiete += 1
                continue
            blok = zbuduj(wersje, jezyk_pliku(sciezka))
            if not blok:
                pominiete += 1
                continue
            kotwica = tekst.rfind('</footer>')
            if kotwica < 0:
                kotwica = tekst.rfind('</body>')
            if kotwica < 0:
                pominiete += 1
                continue
            nowy = tekst[:kotwica] + blok + '\n' + tekst[kotwica:]
            io.open(sciezka, 'w', encoding='utf-8',
                    newline='').write(nowy)
            zmienione += 1
    print('wstawiono pasek: %d | pominieto: %d' % (zmienione, pominiete))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
