# -*- coding: utf-8 -*-
"""Dopisuje podstrony wiadomosci do sitemap.xml (bez duplikatow)."""
import io, json, os, re
KAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(io.open(os.path.join(KAT, 'news-strony.json'), encoding='utf-8'))
sp = os.path.join(KAT, 'sitemap.xml')
s = io.open(sp, encoding='utf-8', newline='').read()
dodane = 0
wpisy = []
for wid, plik in sorted(man.items(), reverse=True):
    loc = 'https://cosc.org.pl/' + plik
    if loc + '<' in s:
        continue
    lastmod = wid[:10] if re.match(r'^\d{4}-\d{2}-\d{2}$', wid[:10]) else '2026-12-14'
    wpisy.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (loc, lastmod))
    dodane += 1
if wpisy:
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace('</urlset>', nl.join(wpisy) + nl + '</urlset>')
    io.open(sp, 'w', encoding='utf-8', newline='').write(s)
print('dodano do sitemap:', dodane, '| razem url:', s.count('<url>'))
