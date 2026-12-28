"""Static COSC news portal. Run after editing news-data.json."""
import json,re,html,os,shutil,runpy
from pathlib import Path as P
from datetime import datetime
os.chdir(P(__file__).resolve().parents[1])
runpy.run_path('narzedzia/oznacz_si.py')['process']()
site='https://cosc.org.pl'
langs='pl en es uk ru fr'.split()
labels=[
'Aktualności|Wszystkie|Najnowsze|Wszystkie wiadomości|Szukaj w aktualnościach|Źródło|Powiązane artykuły|Poradniki|Brak wyników|Ilustracja redakcyjna|Wiadomości dla cudzoziemców w Polsce|Bezpieczeństwo|Legislacja|Rynek pracy|Urzędy|Wydarzenia|Orzecznictwo|Społeczeństwo',
'News|All|Latest|All news|Search news|Source|Related articles|Guides|No results|Editorial illustration|News for foreigners in Poland|Security|Legislation|Labour market|Public offices|Events|Case law|Society',
'Noticias|Todo|Lo último|Todas las noticias|Buscar noticias|Fuente|Artículos relacionados|Guías|Sin resultados|Ilustración editorial|Noticias para extranjeros en Polonia|Seguridad|Legislación|Empleo|Administración|Eventos|Jurisprudencia|Sociedad',
'Новини|Усі|Останні новини|Усі новини|Пошук новин|Джерело|Пов’язані статті|Порадники|Нічого не знайдено|Редакційна ілюстрація|Новини для іноземців у Польщі|Безпека|Законодавство|Ринок праці|Установи|Події|Судова практика|Суспільство',
'Новости|Все|Последние новости|Все новости|Поиск новостей|Источник|Похожие статьи|Руководства|Ничего не найдено|Редакционная иллюстрация|Новости для иностранцев в Польше|Безопасность|Законодательство|Рынок труда|Учреждения|События|Судебная практика|Общество',
'Actualités|Tout|À la une|Toutes les actualités|Rechercher une actualité|Source|Articles associés|Guides|Aucun résultat|Illustration éditoriale|Actualités pour les étrangers en Pologne|Sécurité|Législation|Emploi|Administration|Événements|Jurisprudence|Société']
labels=[s.split('|') for s in labels]
def read(name):return json.loads(P(name).read_text('utf8'))
def save(name,s):
    p=P(name)
    if p.exists():
        if p.read_text('utf8')==s:return
        backup=P(name+'.bak-portal-'+datetime.now().strftime('%Y%m%d-%H%M%S'))
        if not backup.exists():shutil.copyfile(p,backup)
    p.write_text(s,encoding='utf8',newline='\n')
def prefix(l):return '/' if l=='pl' else '/'+l+'/'
def esc(s):return html.escape(s.strip())
def clip(s,n):return s if len(s)<=n else s[:n-1].rsplit(' ',1)[0].rstrip('.,:;')+'…'
def content(i,l):return i if l=='pl' else i['t'][l]
def date(i):return '.'.join(i['added'].split('-')[::-1])
listing='aktualnosci.html'
news=sorted([i for i in read('news-data.json')['items'] if i['url'].startswith('http')],key=lambda i:i['added'],reverse=True)
orderfile='narzedzia/portal-order.json'
order=read(orderfile) if P(orderfile).exists() else []
rank={key:n for n,key in enumerate(order)}
news.sort(key=lambda i:(i['added'],-rank.get(i['id'],-1)),reverse=True)
save(orderfile,json.dumps([i['id'] for i in news],indent=1))
extended=read('news-rozszerzenia.json')
manifest=read('news-strony.json')
theme=runpy.run_path('narzedzia/przypisz-foto-wiadomosci.py')['motyw']
import unicodedata
translations=read('narzedzia/portal-i18n.json') if P('narzedzia/portal-i18n.json').exists() else {}
guides=read('narzedzia/poradniki.json')
def slug(s):
    letters=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюяіїєґł','a b v g d e yo zh z i y k l m n o p r s t u f kh ts ch sh shch - y - e yu ya i yi ye g l'.split()))
    s=''.join(letters.get(c,c) for c in s.lower())
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()
    return re.sub('[^a-z0-9]+','-',s).strip('-')[:72].rsplit('-',1)[0]
routes=read('narzedzia/portal-url.json') if P('narzedzia/portal-url.json').exists() else {}
def path(file,l):
    return prefix(l)+routes.get(file,{}).get(l,file)
photos=read('narzedzia/portal-images.json') if P('narzedzia/portal-images.json').exists() else {}
used={}
for i in news:
    key=i['id']
    if key in extended and key not in translations:raise ValueError((key,'missing full translations'))
    assert re.fullmatch('[a-z0-9-]+',key) and re.match('https?://',i['url'])
    for l in langs:
        t=content(i,l)
        if not t['title'].strip() or len(t['summary'].strip())<500:raise ValueError((key,l))
    manifest[key]='wiadomosc-'+key+'.html'
    urls=routes.setdefault(manifest[key],{})
    for l in langs[1:]:
        urls.setdefault(l,i['added']+'-'+slug(content(i,l)['title'])+'.html')
    pool=sorted(P('og/biblioteka').glob(theme(i)+'-*.jpg'))
    photo=min(pool,key=lambda p:(list(photos.values()).count('/'+p.as_posix()),used.get(p,-1)))
    used[photo]=max(used.values(),default=0)+1
    photos.setdefault(key,'/'+photo.as_posix())
for l in langs[1:]:
    assert len(set(m[l] for m in routes.values()))==len(routes)
save('narzedzia/portal-url.json',json.dumps(routes,indent=1,sort_keys=True))
for key,img in [('wsa-lodz','urzad-punkt-obslugi-cudzoziemca'),('sg-grajewo','kontrola-pip-lead')]:
    for k in photos:
        if key in k:photos[k]='/img/'+img+'.jpg'
save('narzedzia/portal-images.json',json.dumps(photos,indent=1,sort_keys=True))
assert len(photos)==len(news) and set(manifest)==set(photos)
save('news-strony.json',json.dumps(manifest,ensure_ascii=False,indent=1,sort_keys=True))
def page(file,title,desc,img,body,data):
    social='/og/'+P(img).stem+'-si.jpg'
    if P(social[1:]).is_file():img=social
    img+='?v=si1'
    url=site+path(file,lang)
    links=''.join(f'<link rel="alternate" hreflang="{k}" href="{site}{path(file,k)}">\n' for k in langs)
    links+=f'<link rel="alternate" hreflang="x-default" href="{site}/{file}">'
    save(path(file,lang)[1:],f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | COSC</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{links}
<meta property="og:url" content="{url}"><meta property="og:type" content="{'website' if file in (listing,'artykuly.html') else 'article'}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{site}{img}"><meta name="robots" content="max-image-preview:large">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&amp;family=IBM+Plex+Serif:wght@600;700&amp;display=swap">
<link rel="stylesheet" href="/cosc-v2.css"><link rel="stylesheet" href="/portal.css">
<script defer src="/site-header.js?v=portal1"></script><script defer src="/cosc-shared.js?v=all-20261106-1"></script>
<script type="application/ld+json">{json.dumps(dict(data,**{'@context':'https://schema.org','url':url,'inLanguage':lang}),ensure_ascii=False).replace('<','&lt;')}</script>
</head><body class="cosc-modern cosc-unified cosc-document"><header id="site-header"></header>
<main class="press" id="main">{body}</main>
<footer class="press end"><a href="{base}">COSC</a><a href="{base}{listing}">{a[0]}</a><a href="{base}artykuly.html">{a[7]}</a></footer>
</body></html>''')
def cat(i):return labels[0].index(i['category'])
def meta(i):return f'<div class="stamp"><b>{a[cat(i)]}</b><time datetime="{i["added"]}">{date(i)}</time></div>'
def card(i,kind='tile'):
    t=content(i,lang)
    title=esc(t['title'])
    key=i['id']
    tag='h3' if kind!='lead' else 'h2'
    load='fetchpriority="high"' if kind=='lead' else 'loading="lazy"'
    return f'''<a href="{path(manifest[key],lang)}" class="{kind}" data-topic="{cat(i)}"><img {load} src="{photos[key]}" width="1200" height="630" alt=""><div>{meta(i)}<{tag}>{title}</{tag}></div></a>\n'''
def grid(items):return '<div class="tiles">'+''.join(map(card,items))+'</div>'
def portal():
    buttons=''.join(f'<button type="button" aria-pressed="{str(k==1).lower()}" value="{k}">{a[k]}</button>' for k in [1,16,13,12,14,11,15,17])
    body=f'''<div class="mast"><h1>{a[0]}</h1><input type="search" aria-label="{a[4]}" placeholder="{a[4]}"></div>
<div class="topics">{buttons}<a href="{base}artykuly.html">{a[7]} ↗</a></div>
<div class="spread">{card(news[0],'lead')}<aside><h2>{a[2]}</h2>{''.join(card(i,'brief') for i in news[1:4])}</aside></div>
<h2 class="rule">{a[3]}</h2><p hidden role="status">{a[8]}</p>{grid(news)}
<script src="/portal.js" defer></script>'''
    page(listing,a[10],a[10]+'. '+', '.join(a[11:])+'.',photos[news[0]['id']],body,{'@type':'CollectionPage','name':a[0]})
def article(i):
    key=i['id']
    file=manifest[key]
    t=content(i,lang)
    title=t['title']
    text=t['summary'].strip()
    r=extended.get(key) if lang=='pl' else None
    if key in translations and lang!='pl':
        rows=translations[key][lang]
        prose=''.join('<h2>'+esc(x)+'</h2>' if tag=='h2' else '<p>'+esc(x)+'</p>' for tag,x in rows)
        desc=clip(text,160)
    elif r:
        title=r['h1']
        prose='<p>'+esc(r['lead'])+'</p>'+''.join('<h2>'+esc(x['h2'])+'</h2>'+x['html'] for x in r['sekcje'])
        desc=r['description']
    else:
        parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ŽА-ЯІЇЄ„«])',text)
        paras=['']
        for part in parts:
            if len(paras[-1])>240:paras.append('')
            paras[-1]+=' '+part
        prose=''.join('<p>'+esc(p)+'</p>' for p in paras)
        desc=clip(text,160)
    related=sorted([j for j in news if j!=i],key=lambda j:(cat(i)!=cat(j),-len(set(key.split('-')[3:])&set(j['id'].split('-')[3:]))))[:3]
    more=''
    if r:
        more='<ul class="reading">'+''.join(f'<li><a href="{esc(href)}">{esc(label)}</a></li>' for href,label in r['powiazane'])+'</ul>'
    picture=photos[key]
    body=f'''<nav class="crumb"><a href="{base}{listing}">← {a[0]}</a></nav>
<article class="story">{meta(i)}<h1>{esc(title)}</h1>
<figure><img src="{picture}" width="1200" height="630" alt="{a[9]} — {a[cat(i)]}"><figcaption>{a[9]} · COSC</figcaption></figure>
<div class="prose">{prose}</div>
<p class="source">{a[5]} · <a href="{esc(i['url'])}" rel="external">{esc(i['source_name'])} ↗</a></p></article>
<h2 class="rule">{a[6]}</h2>{grid(related)}{more}'''
    if len(re.sub('<[^>]+>', '',html.unescape(prose)).strip())<500:raise ValueError((key,lang,'short'))
    page(file,title,desc,picture,body,{'@type':'NewsArticle','headline':title,'datePublished':i['added'],'image':[site+picture],'articleSection':a[cat(i)],'author':{'@type':'Organization','name':'COSC','url':site+'/'},'mainEntityOfPage':site+path(file,lang)})
def directory():
    sections=''
    for heading,links in guides[lang].items():
        entries=''.join(f'<li><a href="{esc(href)}">{esc(name)}</a></li>' for href,name in links.items())
        sections+=f'<h2 class="rule">{esc(heading)}</h2><ul class="directory">{entries}</ul>'
    title=a[7]+' · '+list(guides[lang])[1]
    body=f'<div class="mast"><h1>{a[7]}</h1><a href="{base}{listing}">← {a[0]}</a></div>'+sections
    page('artykuly.html',title,', '.join(guides[lang]),'/img/urzad-punkt-obslugi-cudzoziemca.jpg',body,{'@type':'CollectionPage','name':a[7]})
for lang,a in zip(langs,labels):
    base=prefix(lang)
    portal()
    directory()
    for i in news:article(i)
    sitemap='sitemap'+('' if lang=='pl' else '-'+lang)+'.xml'
    xml=P(sitemap).read_text('utf8')
    extra=''.join(f'  <url><loc>{site}{path(file,lang)}</loc></url>\n' for file in [listing,"artykuly.html",*manifest.values()] if site+path(file,lang)+'<' not in xml)
    save(sitemap,xml.replace('</urlset>',extra+'</urlset>'))
    print(lang,len(news))
