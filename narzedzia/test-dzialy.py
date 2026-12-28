from pathlib import Path as P
import os,json,collections,xml.etree.ElementTree as ET
from lxml import html
from urllib.parse import urljoin,urlsplit,unquote
os.chdir(P(__file__).resolve().parents[1])
site='https://cosc.org.pl/'
catalog=json.loads(P('narzedzia/dzialy.json').read_text('utf8'))
tabs=['artykuly.html','analizy.html','gry.html','quizy.html']
langs=catalog['labels']
errors=collections.defaultdict(list)
routes=[i['urls'] for i in catalog['items']]+[{l:('' if l=='pl' else l+'/')+p for l in langs} for p in tabs]
for l in langs:
    locs=collections.Counter(x.text for x in ET.parse('sitemap'+('' if l=='pl' else '-'+l)+'.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc'))
    for i,urls in enumerate(routes):
        f=urls[l]
        doc=html.fromstring(P(f).read_text('utf8'))
        if doc.get('lang','')[:2]!=l:errors['lang'].append(f)
        if locs[site+f]!=1:errors['map'].append(f)
        if doc.xpath('//link[@rel="canonical"]/@href')!=[site+f]:errors['canonical'].append(f)
        if not doc.xpath('//h1'):errors['h1'].append(f)
        for k in langs:
            if doc.xpath('//link[@hreflang="'+k+'"]/@href')!=[site+urls[k]]:errors['alternate'].append(f)
        if i<len(catalog['items']):
            item=catalog['items'][i]
            title=item['titles'][l]
            if not title or not doc.xpath('string(//title)').strip():errors['title'].append(f)
            if l!='pl' and (title==item['titles']['pl'] or not doc.xpath('string(//title)').startswith(title)):errors['translation'].append(f)
            if doc.xpath('//meta[@property="og:title"]/@content')!=[title]:errors['preview'].append(f)
            if item['section']<2 and not doc.xpath('//img'):errors['picture'].append(f)
        if i>=len(catalog['items']):
            index=i-len(catalog['items'])
            assert doc.xpath('//a[@class="guide-item"]/@href')==['/'+item['urls'][l] for item in catalog['items'] if item['section']==index]
            assert len(doc.xpath('//a[@class="guide-item"]/img'))==len(doc.xpath('//a[@class="guide-item"]'))
        for link in doc.xpath('//a/@href|//script/@src|//img/@src|//link[@rel="stylesheet"]/@href'):
            u=urlsplit(urljoin(site+f,link))
            if u.netloc=='cosc.org.pl' and not P(unquote(u.path[1:])).exists():
                errors['missing'].append((f,link))
    print(l,len(routes))
for e,items in errors.items():print(e,len(items),items[:4])
assert not errors
