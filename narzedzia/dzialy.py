"""Shared catalog for all six languages. Add new entries at the front of dzialy.json."""
from html import escape as e
files=['artykuly.html','analizy.html','gry.html','quizy.html']
def render(catalog,lang,base,page):
    labels=catalog['labels'][lang]
    for tab,file in enumerate(files):
        items=[x for x in catalog['items'] if x['section']==tab]
        menu=''.join(f'<a href="{base}{name}"'+(' aria-current="page"' if tab==idx else '')+f'>{labels[idx]}</a>' for idx,name in enumerate(files))
        search=filters=''
        if tab<2:
            search=f'<input type="search" aria-label="{labels[9]}" placeholder="{labels[9]}">'
            filters='<div class="guide-filters">'+''.join(f'<button type="button" value="{k}" aria-pressed="{str(k==10).lower()}">{labels[k]}</button>' for k in [10,*sorted(set(i["category"] for i in items))])+'</div>'
        def card(item):
            title=e(item['titles'][lang])
            picture=item['photo']
            tag=labels[item['category']] if tab<2 else labels[tab+10]
            loading='fetchpriority="high"' if item==items[0] else 'loading="lazy"'
            return f'''<a class="guide-item" href="/{item['urls'][lang]}" data-cat="{item['category']}">
<img src="/img/poradnik-{picture}.jpg" alt="" width="506" height="334" {loading}>
<div><span>{tag}</span><h2>{title}</h2><i aria-hidden="true">→</i></div></a>'''
        title=labels[tab]
        body=f'''<div class="mast"><h1>{title}</h1>{search}</div>
<nav class="guide-tabs">{menu}</nav>{filters}
<p hidden role="status">{labels[11]}</p>
<div class="shelf section-{tab}">{''.join(map(card,items))}</div>
<script src="/dzialy.js" defer></script>'''
        page(file,title,title+' · '+', '.join(x['titles'][lang] for x in items[:3])[:150],f'/img/poradnik-{items[0]["photo"]}.jpg',body,{'@type':'CollectionPage','name':title})
