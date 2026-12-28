"""Refresh the visible, crawlable Polish directory from canonical sitemap URLs.

Run from any directory after adding pages to sitemap.xml. Does not change news
entries, publication dates, translations or sitemap lastmod values.
"""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit
import datetime
import re
import shutil
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- COSC-STATIC-DIRECTORY -->'
END = '<!-- /COSC-STATIC-DIRECTORY -->'


class Heading(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.active = False
        self.parts = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        if tag == 'h1':
            self.active = True

    def handle_endtag(self, tag):
        if tag == 'h1':
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)


def main():
    groups = {'Poradniki i pomoc dla cudzoziemców': [], 'Artykuły i omówienia': []}
    for node in ET.parse(ROOT / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc'):
        url = urlsplit(node.text)
        path = url.path.lstrip('/')
        if path.startswith('wiadomosc-') or path == 'artykuly.html' or url.netloc != 'cosc.org.pl' or path in ('', 'aktualnosci.html', 'polityka-prywatnosci.html', 'regulamin.html'):
            continue
        target = ROOT / (path + 'index.html' if path.endswith('/') else path)
        source = target.read_text(encoding='utf-8-sig')
        title = ' '.join(''.join(Heading(source).parts).split())
        if not title:
            raise ValueError(f'Missing H1: {path}')
        group = 'Artykuły i omówienia' if path.startswith('artykul-') else 'Poradniki i pomoc dla cudzoziemców'
        groups[group].append((title, path))
    import json, runpy
    manifest = ROOT / 'narzedzia' / 'poradniki.json'
    data = json.loads(manifest.read_text(encoding='utf8'))
    for label, entries in groups.items():
        data['pl'][label].update({path:title for title,path in sorted(entries)})
    manifest.write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
    runpy.run_path(str(ROOT / 'narzedzia' / 'portal.py'),run_name='__main__')

if __name__ == '__main__':
    main()
