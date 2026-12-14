# -*- coding: utf-8 -*-
"""Generator podstron wiadomosci COSC.

Kazdy wpis z news-data.json wskazujacy na zrodlo zewnetrzne dostaje wlasna
podstrone wiadomosc-<id>.html. Tresc powstaje z:
  * faktow z wpisu (news-data.json),
  * rozszerzenia redakcyjnego (news-rozszerzenia.json) - lead, sekcje, wnioski,
  * ilustracji: og/wiadomosc-<id>.jpg|png jesli istnieje, inaczej karta wektorowa.

Uruchomienie:
    python narzedzia/generuj-strony-wiadomosci.py [--tylko ID] [--all]
"""
import io, json, os, re, sys, subprocess, hashlib

KAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SZABLON = os.path.join(KAT, 'artykul-oplata-skarbowa-cudzoziemiec-pelnomocnictwo.html')
BAZA = 'https://cosc.org.pl/'

MIES = ['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca',
        'sierpnia','wrzesnia','pazdziernika','listopada','grudnia']
MIESPL = ['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca',
          'sierpnia','września','października','listopada','grudnia']

def czytaj(p):
    return io.open(p, encoding='utf-8', newline='').read()

def esc(s):
    return (s.replace('&','&amp;').replace('<','&lt;')
             .replace('>','&gt;').replace('"','&quot;'))

def data_pl(d):
    try:
        r, m, dz = d.split('-')
        return '%d %s %s r.' % (int(dz), MIESPL[int(m)-1], r)
    except Exception:
        return d

def slowa(html):
    t = re.sub(r'<[^>]+>', ' ', html)
    return len([w for w in re.split(r'\s+', t) if w])

def ilustracja(wid):
    for ext in ('.jpg', '.jpeg', '.png', '.webp'):
        p = os.path.join(KAT, 'og', 'wiadomosc-' + wid + ext)
        if os.path.exists(p):
            return 'og/wiadomosc-' + wid + ext, False
    return 'og/wiadomosc-' + wid + '.png', True

def zrob_karte(wid, kategoria, tytul):
    """Karta wektorowa jako ilustracja zastepcza."""
    wy = os.path.join(KAT, 'og', 'wiadomosc-' + wid + '.png')
    if os.path.exists(wy):
        return
    skrypt = os.path.join(KAT, 'narzedzia', 'wiadomosci-grafika.py')
    subprocess.run([sys.executable, '-I', skrypt, kategoria, tytul, wy],
                   check=False, cwd=KAT)

# ---------------------------------------------------------------- szablon
def rozbierz_szablon():
    s = czytaj(SZABLON)
    i_head = s.index('</head>')
    glowa = s[:i_head]
    i_body = s.index('<!-- ===== HERO ===== -->')
    po_head = s[i_head:i_body]
    i_cta = s.index('<!-- ===== PANEL CTA')
    i_stopka = s.index('<footer>')
    ogon = s[i_stopka:]
    return glowa, po_head, ogon

def glowa_dla(glowa, tytul, opis, url, obraz, naglowek_h1):
    g = glowa
    g = re.sub(r'<title>.*?</title>', '<title>' + esc(tytul) + '</title>', g, flags=re.S)
    g = re.sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="' + url + '">', g)
    g = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="' + esc(opis) + '">', g)
    return g

# ---------------------------------------------------------------- sklejanie
def naglowek_meta(tytul, h1, opis, url, obraz_url, data, kategoria):
    return (
 '<meta property="og:type" content="article">\n'
 '<meta property="og:title" content="' + esc(tytul) + '">\n'
 '<meta property="og:description" content="' + esc(opis) + '">\n'
 '<meta property="og:url" content="' + url + '">\n'
 '<meta property="og:image" content="' + obraz_url + '">\n'
 '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
 '<meta name="twitter:card" content="summary_large_image">\n'
 '<meta name="twitter:image" content="' + obraz_url + '">\n'
 '<script type="application/ld+json">\n' + json.dumps({
    '@context': 'https://schema.org',
    '@type': 'NewsArticle',
    'headline': h1[:110],
    'description': opis,
    'datePublished': data,
    'dateModified': data,
    'articleSection': kategoria,
    'inLanguage': 'pl-PL',
    'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
    'image': [obraz_url],
    'author': {'@type': 'Organization',
               'name': 'Centrum Obsługi Spraw Cudzoziemców',
               'url': 'https://cosc.org.pl/'},
    'publisher': {'@type': 'Organization',
                  'name': 'Centrum Obsługi Spraw Cudzoziemców',
                  'url': 'https://cosc.org.pl/',
                  'logo': {'@type': 'ImageObject',
                           'url': 'https://cosc.org.pl/favicon-96.png'}},
 }, ensure_ascii=False, indent=1) + '\n</script>\n</head>\n')


def powiazane(linki):
    li = '\n'.join('  <li><a href="%s">%s</a></li>' % (u, esc(t)) for u, t in linki)
    return ('<!-- POWIAZANE-ARTYKULY -->\n'
 '<style>.powiazane-artykuly{max-width:820px;margin:40px auto;padding:22px 26px;'
 'background:#f4f7fb;border:1px solid #d6e0ef;border-radius:12px;font-family:inherit}'
 '.powiazane-artykuly h2{font-size:1.15rem;margin:0 0 12px;color:#0b3a6f}'
 '.powiazane-artykuly ul{margin:0;padding-left:18px}.powiazane-artykuly li{margin:6px 0}'
 '.powiazane-artykuly a{color:#0b57d0;text-decoration:none}'
 '.powiazane-artykuly a:hover{text-decoration:underline}</style>\n'
 '<nav class="powiazane-artykuly" aria-label="Powiązane artykuły">'
 '<h2>Powiązane artykuły</h2><ul>\n' + li + '\n</ul></nav>\n'
 '<!-- /POWIAZANE-ARTYKULY -->\n')


def zbuduj(wpis, roz, szab):
    glowa_pel, po_head, ogon = szab
    wid = wpis['id']
    kat = wpis.get('category', 'Wydarzenia')
    plik = 'wiadomosc-' + wid + '.html'
    url = BAZA + plik
    obraz, zastepcza = ilustracja(wid)
    if zastepcza:
        zrob_karte(wid, kat, wpis['title'])
    obraz_url = BAZA + obraz

    tytul = roz['title_seo']
    opis = roz['description']
    h1 = roz.get('h1') or wpis['title']
    data = wpis['added']

    i_og = glowa_pel.index('<meta property="og:type"')
    glowa = glowa_pel[:i_og]
    glowa = re.sub(r'<title>.*?</title>', '<title>' + esc(tytul) + '</title>', glowa, flags=re.S)
    glowa = re.sub(r'<link rel="canonical" href="[^"]*">',
                   '<link rel="canonical" href="' + url + '">', glowa)
    glowa = re.sub(r'<meta name="description" content="[^"]*">',
                   '<meta name="description" content="' + esc(opis) + '">', glowa)
    glowa += naglowek_meta(tytul, h1, opis, url, obraz_url, data, kat)

    # --- hero
    hero = ('<!-- ===== HERO ===== -->\n<div class="hero cosc-page-intro"><div class="wrap">\n'
 '<span class="eyebrow">Aktualności · ' + esc(kat) + '</span>\n'
 '<h1>' + esc(h1) + '</h1>\n'
 '<div class="meta">Data publikacji: ' + data_pl(data) + ' · Źródło: '
 + esc(wpis.get('source_name', '')) + ' · Opracowanie redakcyjne: Dariusz Włodarczyk Kancelaria TRC · '
 '<a href="#jak-powstal">Asystent '
 'redakcyjny COSC (AI)</a></div>\n</div></div>\n\n')

    # --- tresc
    cz = ['<!-- ===== TRESC ===== -->\n<article><div class="wrap">\n']
    cz.append('<p><strong>' + roz['lead'] + '</strong></p>\n')
    podpis = roz.get('podpis_ilustracji') or ('Ilustracja redakcyjna COSC do wiadomości z '
            'kategorii „' + kat + '”. Nie jest fotografią z opisywanego zdarzenia.')
    cz.append('<figure style="margin:22px 0"><img src="' + obraz + '" alt="' + esc(roz['alt'])
              + '" width="1200" height="630" style="width:100%;height:auto;border-radius:12px">'
              '<figcaption style="font-size:13px;color:#5B6478;margin-top:8px">'
              + esc(podpis) + '</figcaption></figure>\n')

    sekcje = roz['sekcje']
    toc = ['<div class="toc"><strong>Spis treści</strong>\n<ol>']
    for n, s in enumerate(sekcje, 1):
        toc.append('<li><a href="#sek%d">%d. %s</a></li>' % (n, n, esc(s['h2'])))
    toc.append('<li><a href="#zrodlo">Źródło i stan informacji</a></li>')
    toc.append('</ol></div>\n')
    cz.append('\n'.join(toc))

    for n, s in enumerate(sekcje, 1):
        cz.append('<h2 id="sek%d">%d. %s</h2>\n' % (n, n, esc(s['h2'])))
        cz.append(s['html'] + '\n')
    cz.append('</div></article>\n')
    return glowa, hero, ''.join(cz), ogon, plik, url

CTA_KAT = {
 'Bezpieczeństwo': ('Kontrola, zatrzymanie albo decyzja o powrocie — nie czekaj z reakcją',
   'Sprawdzimy, na jakiej podstawie działa organ, jakie masz terminy i co można jeszcze '
   'zrobić w Twojej sprawie. Skuteczna pomoc albo zwrot kosztów.'),
 'Rynek pracy': ('Zatrudnienie cudzoziemca — sprawdźmy, czy wszystko się zgadza',
   'Zweryfikujemy podstawę pracy, zezwolenie i obowiązki zgłoszeniowe, zanim zrobi to '
   'urząd. Skuteczna pomoc albo zwrot kosztów.'),
 'Legislacja': ('Nie wiesz, czy zmiana przepisów dotyczy Twojej sprawy?',
   'Ustalimy, od kiedy nowe zasady obowiązują i co znaczą dla Twojego pobytu albo '
   'zatrudnienia. Skuteczna pomoc albo zwrot kosztów.'),
 'Urzędy': ('Sprawa stoi w urzędzie albo przyszło wezwanie?',
   'Sprawdzimy stan sprawy, terminy i braki formalne, a w razie zwłoki przygotujemy '
   'ponaglenie. Skuteczna pomoc albo zwrot kosztów.'),
 'Orzecznictwo': ('Czy to orzeczenie da się wykorzystać w Twojej sprawie?',
   'Ocenimy, czy stan faktyczny Twojej sprawy odpowiada temu rozstrzygnięciu i jak je '
   'powołać. Skuteczna pomoc albo zwrot kosztów.'),
}
CTA_DOM = ('Masz pytanie o swój pobyt albo pracę w Polsce?',
   'Wyjaśnimy, co ta informacja oznacza w Twojej sytuacji i jakie masz możliwości. '
   'Skuteczna pomoc albo zwrot kosztów.')


def blok_cta(kat):
    h, p = CTA_KAT.get(kat, CTA_DOM)
    return ('\n<div class="cta">\n<h2>' + h + '</h2>\n<p>' + p + '</p>\n'
            '<a class="btn" href="kontakt.html">Umów bezpłatną konsultację</a>\n</div>\n')


def blok_zrodlo(wpis, roz):
    autor = wpis.get('author', '')
    aut = (' Materiał sygnowany: ' + esc(autor) + '.') if autor else ''
    nota = roz.get('nota_zrodlo', '')
    return ('\n<div class="disclaimer">\n'
 '<p id="zrodlo" class="src"><strong>Źródło i stan informacji:</strong> '
 'podstawą tego omówienia jest publikacja „' + esc(wpis.get('source_name', ''))
 + '” z ' + data_pl(wpis['added']) + '.' + aut + ' ' + nota + ' Omówienie, układ '
 'treści i wnioski praktyczne — Centrum Obsługi Spraw Cudzoziemców.</p>\n'
 '<p class="src"><strong>Czytaj u źródła:</strong> <a href="' + esc(wpis['url'])
 + '" target="_blank" rel="noopener noreferrer nofollow">' + esc(wpis.get('source_name') or 'strona źródłowa')
 + ' — pełna treść komunikatu</a></p>\n'
 '<p><strong>Nota prawna:</strong> tekst ma charakter informacyjny i nie stanowi porady '
 'prawnej. Stan informacji: ' + data_pl(wpis['added']) + '. Każda sprawa jest inna — '
 'przed podjęciem decyzji skonsultuj się z prawnikiem. Administrator danych: Dariusz '
 'Włodarczyk Kancelaria TRC.</p>\n'
 '<p id="jak-powstal" class="src"><strong>Jak powstał ten tekst:</strong> omówienie '
 'źródła przygotował asystent redakcyjny COSC — narzędzie sztucznej '
 'inteligencji — wyłącznie na podstawie faktów podanych w komunikacie '
 'źródłowym. Tekst przeszedł kontrolę redakcyjną, a '
 'odpowiedzialność redakcyjną za publikację ponosi Dariusz Włodarczyk '
 '(Dariusz Włodarczyk Kancelaria TRC).</p>\n</div>\n')


def main():
    arg = sys.argv[1:]
    tylko = None
    if '--tylko' in arg:
        tylko = arg[arg.index('--tylko') + 1]
    dane = json.loads(czytaj(os.path.join(KAT, 'news-data.json')))
    pr = os.path.join(KAT, 'news-rozszerzenia.json')
    roz_all = json.loads(czytaj(pr)) if os.path.exists(pr) else {}
    szab = rozbierz_szablon()

    zrobione, pominiete, krotkie = [], [], []
    for w in dane['items']:
        if not str(w.get('url', '')).startswith('http'):
            continue
        if tylko and w['id'] != tylko:
            continue
        roz = roz_all.get(w['id'])
        if not roz:
            pominiete.append(w['id'])
            continue
        glowa, hero, tresc, ogon, plik, url = zbuduj(w, roz, szab)
        tresc = tresc.replace('</div></article>\n', '')
        strona = (glowa + szab[1] + hero + tresc + blok_cta(w.get('category', ''))
                  + blok_zrodlo(w, roz) + '</div></article>\n'
                  + powiazane(roz['powiazane']) + ogon)
        bl = []
        if len(roz['title_seo']) > 60: bl.append('title=%d' % len(roz['title_seo']))
        if len((roz.get('h1') or w['title'])) > 90: bl.append('h1=%d' % len(roz.get('h1') or w['title']))
        if not (70 <= len(roz['description']) <= 155): bl.append('desc=%d' % len(roz['description']))
        if bl:
            print('  !! LIMITY SEO %s: %s' % (w['id'], ', '.join(bl)))
        n = slowa(tresc)
        if n < 300:
            krotkie.append((w['id'], n))
        io.open(os.path.join(KAT, plik), 'w', encoding='utf-8', newline='').write(strona)
        zrobione.append((plik, url, w['added'], n))

    man = os.path.join(KAT, 'news-strony.json')
    stare = json.loads(czytaj(man)) if os.path.exists(man) else {}
    for plik, url, added, n in zrobione:
        wid = plik[len('wiadomosc-'):-len('.html')]
        stare[wid] = plik
    io.open(man, 'w', encoding='utf-8', newline='').write(
        json.dumps(stare, ensure_ascii=False, indent=1, sort_keys=True))

    print('Wygenerowano: %d' % len(zrobione))
    for plik, url, added, n in zrobione:
        print('  %-70s %4d slow' % (plik, n))
    if krotkie:
        print('UWAGA, ponizej 300 slow:')
        for i, n in krotkie:
            print('  %s = %d' % (i, n))
    print('Bez rozszerzenia redakcyjnego (nie wygenerowano): %d' % len(pominiete))


if __name__ == '__main__':
    main()
