# -*- coding: utf-8 -*-
"""Przypisuje grafike z biblioteki og/biblioteka do kazdego wpisu wiadomosci.

Motyw wynika z kategorii i slow kluczowych wpisu, wariant z hasha id (stale).
Wynik: og/wiadomosc-<id>.jpg
"""
import hashlib, io, json, os, re, shutil, glob

KAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIB = os.path.join(KAT, 'og', 'biblioteka')

SLOWA_BEZP = [
    ('powrot', ['zobowiązani', 'powrot', 'powrót', 'powrocie', 'zakaz wjazdu',
                'doprowadz', 'deportac', 'wylot', 'lotnisk', 'granic', 'bezwizow',
                'schengen', 'wiza', 'wizy']),
    ('kontrola', ['kontrol', 'legalnoś', 'zatrudni', 'agencj', 'zezwoleni',
                  'pracowali', 'praca', 'pracy', 'inspekcj']),
    ('bezpieczenstwo', ['fałsz', 'oszust', 'handel lud', 'zarzut', 'przemyt',
                        'areszt', 'przestęp', 'podrobion', 'wyłudz']),
]
KAT_MOTYW = {
    'Legislacja': 'legislacja',
    'Orzecznictwo': 'orzecznictwo',
    'Rynek pracy': 'rynek',
    'Urzędy': 'urzedy',
    'Wydarzenia': 'urzedy',
    'Społeczeństwo': 'urzedy',
}

def motyw(w):
    kat = w.get('category', '')
    if kat in KAT_MOTYW:
        return KAT_MOTYW[kat]
    t = (w.get('title', '') + ' ' + w.get('summary', '')).lower()
    naj, pkt = 'kontrola', -1
    for nazwa, klucze in SLOWA_BEZP:
        n = sum(t.count(k) for k in klucze)
        if n > pkt:
            naj, pkt = nazwa, n
    return naj

def main():
    dane = json.load(io.open(os.path.join(KAT, 'news-data.json'), encoding='utf-8'))
    pule = {}
    for p in sorted(glob.glob(os.path.join(BIB, '*.jpg'))):
        n = os.path.basename(p).rsplit('-', 1)[0]
        pule.setdefault(n, []).append(p)
    licz = {}
    for w in dane['items']:
        if not str(w.get('url', '')).startswith('http'):
            continue
        m = motyw(w)
        pula = pule.get(m) or pule.get('kontrola')
        if not pula:
            continue
        idx = int(hashlib.md5(w['id'].encode('utf-8')).hexdigest(), 16) % len(pula)
        cel = os.path.join(KAT, 'og', 'wiadomosc-' + w['id'] + '.jpg')
        shutil.copyfile(pula[idx], cel)
        stary = cel[:-4] + '.png'
        if os.path.exists(stary):
            os.remove(stary)
        licz[m] = licz.get(m, 0) + 1
    print('Przypisano grafiki:', sum(licz.values()))
    for k, v in sorted(licz.items(), key=lambda x: -x[1]):
        print('  %-16s %3d' % (k, v))

if __name__ == '__main__':
    main()
