from pathlib import Path as P
import json,os,xml.etree.ElementTree as ET
from lxml import html
os.chdir(P(__file__).resolve().parents[1])
site='https://cosc.org.pl/'
routes=json.loads(P('narzedzia/portal-url.json').read_text('utf8'))
langs=['pl','en','es','uk','ru','fr']
def url(f,l):
    return f if l=='pl' else l+'/'+routes.get(f,{}).get(l,f)
for l in langs:
    locs=[e.text for e in ET.parse('sitemap'+('' if l=='pl' else '-'+l)+'.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    sizes=[]
    for f in ['aktualnosci.html','artykuly.html',*routes]:
        file=url(f,l)
        doc=html.fromstring(P(file).read_text('utf8'))
        assert doc.get('lang')==l and len(doc.xpath('//h1'))==1,file
        assert doc.xpath('//link[@rel="canonical"]/@href')==[site+file] and locs.count(site+file)==1,file
        for lang in langs:
            assert doc.xpath('//link[@hreflang="'+lang+'"]/@href')==[site+url(f,lang)],file
        for src in doc.xpath('//img/@src')+doc.xpath('//a[not(@rel="external")]/@href'):
            assert P(src.lstrip('/') if src.startswith('/') else str(P(file).parent/src)).exists(),(file,src)
        data=json.loads(doc.xpath('//script[@type="application/ld+json"]/text()')[0])
        if f=='aktualnosci.html':
            assert set(doc.xpath('//a[@data-topic]/@href'))=={'/'+url(x,l) for x in routes},file
        if f in routes:
            assert doc.xpath('//article//a[@rel="external"]/@href')[0].startswith('https://'),file
            assert len(doc.xpath('//a[@data-topic]'))>=3 and doc.xpath('//article//img') and data['@type']=='NewsArticle',file
            sizes.append(len(' '.join(doc.xpath('//div[@class="prose"]//text()')).strip()))
            assert sizes[-1]>=500,(file,sizes[-1])
    print(l,len(sizes),min(sizes))
