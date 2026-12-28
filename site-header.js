/* Nowa oprawa korzysta z tego samego pliku nagłówka i tego samego czatu. */
function coscModernHeader(host) {
  host.setAttribute('data-i18n-skip','');
  var lang = document.documentElement.lang.slice(0,2);
  var labels = {
    pl:['Jak pomagamy','O nas','Poradniki','Kontakt','Więcej','Wybierz język','Strona główna','Cennik','Kalkulator pobytu','Aktualności','Formularze','Centrum Obsługi<br>Spraw Cudzoziemców'],
    en:['How we help','About us','Guides','Contact','More','Choose language','Home','Prices','Stay calculator','News','Forms','Foreigners’<br>Assistance Centre'],
    es:['Cómo ayudamos','Quiénes somos','Guías','Contacto','Más','Elegir idioma','Inicio','Precios','Calculadora de estancia','Noticias','Formularios','Centro de Atención<br>a Extranjeros'],
    uk:['Наша допомога','Про нас','Посібники','Контакти','Ще','Вибрати мову','Головна','Ціни','Калькулятор перебування','Новини','Форми','Центр допомоги<br>іноземцям'],
    ru:['Наша помощь','О нас','Руководства','Контакты','Ещё','Выбрать язык','Главная','Цены','Калькулятор пребывания','Новости','Формы','Центр помощи<br>иностранцам'],
    fr:['Nos services','À propos','Guides','Contact','Plus','Choisir la langue','Accueil','Tarifs','Calculateur de séjour','Actualités','Formulaires','Centre d’assistance<br>aux étrangers']
  };
  if (!labels[lang]) lang='pl';
  var t=labels[lang], home=lang==='pl'?'/':'/'+lang+'/';
  var prices=lang==='en'?'/en/prices-and-services.html':lang==='es'?'/es/precios-y-servicios.html':home+'cennik.html';
  var calc=lang==='es'?'/es/calculadora-90-180.html':'/kalkulator-90-180.html';
  var eu='<svg viewBox="0 0 36 24" aria-hidden="true"><rect width="36" height="24" fill="#18388b"/>';
  for(var i=0;i<12;i++){var a=i*Math.PI/6;eu+='<text x="'+(18+7*Math.sin(a))+'" y="'+(13.5-7*Math.cos(a))+'" text-anchor="middle" fill="#F5C518" font-size="4">★</text>';}
  eu+='</svg>';
  var languages={pl:'Polski',en:'English',es:'Español',uk:'Українська',ru:'Русский',fr:'Français'};
  var choices=Object.keys(languages).map(function(code){
    var alt=document.querySelector('link[hreflang="'+code+'"]');
    var href=alt?alt.getAttribute('href'):(code==='pl'?'/':'/'+code+'/');
    return '<a href="'+href+'" lang="'+code+'"'+(code===lang?' aria-current="page"':'')+'>'+languages[code]+' <span>'+code.toUpperCase()+'</span></a>';
  }).join('');
  host.innerHTML='<div class="container header-inner"><a class="brand" href="'+home+'" aria-label="COSC — '+t[6]+'"><strong>COSC</strong><span>'+t[11]+'</span></a><div class="header-flags" aria-hidden="true">'+eu+'<span class="flag-pl"></span></div><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav"><span class="menu-lines" aria-hidden="true"></span><span>Menu</span></button><nav id="main-nav" class="main-nav" aria-label="Menu"><a href="'+home+'#pomoc">'+t[0]+'</a><a href="'+home+'#o-nas">'+t[1]+'</a><a href="'+home+'artykuly.html">'+t[2]+'</a><a href="'+home+'#kontakt">'+t[3]+'</a><details class="nav-more"><summary>'+t[4]+' ⌄</summary><div><a href="'+prices+'">'+t[7]+'</a><a href="'+calc+'">'+t[8]+'</a><a href="'+home+'aktualnosci.html">'+t[9]+'</a><a href="'+home+'formularz-pobyt-czasowy-praca-NOWA.html">'+t[10]+'</a>'+(lang==='pl'?'<a href="/pracodawcy/">Jestem pracodawcą</a>':'')+'</div></details></nav><details class="language"><summary aria-label="'+t[5]+'">'+lang.toUpperCase()+' <span aria-hidden="true">⌄</span></summary><div class="language-list">'+choices+'</div></details></div>';
  var contact=lang==='en'?'/en/contact.html':lang==='es'?'/es/contacto.html':home+'kontakt.html';
  host.querySelector('a[href="'+home+'#kontakt"]').href=contact;
  if (/^\/pracodawcy(?:\/|$)/.test(location.pathname)) host.querySelector('.language').hidden=true;
  var toggle=host.querySelector('.menu-toggle'),nav=host.querySelector('.main-nav'),language=host.querySelector('.language'),more=host.querySelector('.nav-more');
  function close(){toggle.setAttribute('aria-expanded','false');nav.classList.remove('is-open');more.open=false;}
  toggle.addEventListener('click',function(){var open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open);language.open=false;});
  nav.addEventListener('click',function(e){if(e.target.closest('a'))close();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(nav.classList.contains('is-open')){close();toggle.focus();}if(language.open){language.open=false;language.querySelector('summary').focus();}if(more.open){more.open=false;more.querySelector('summary').focus();}}});
  document.addEventListener('click',function(e){if(!host.contains(e.target))close();if(!language.contains(e.target))language.open=false;if(!more.contains(e.target))more.open=false;});
  matchMedia('(min-width:1001px)').addEventListener('change',close);
}
/*!
 * COSC — SILNIK WSPÓLNEGO NAGŁÓWKA (jedno źródło prawdy dla całej strony)
 * ---------------------------------------------------------------------------
 * Zamiast utrzymywać ten sam nagłówek/menu w ~80 plikach HTML, każdy plik
 * zawiera tylko: <header id="site-header"></header>, a TEN plik renderuje menu.
 * Zmiana menu lub jego tłumaczeń = edycja WYŁĄCZNIE tego pliku.
 *
 * Włączenie na stronie (robi skrypt migracyjny zastosuj-silnik-naglowka.py):
 *   1) w <body> (na górze):  <header id="site-header"></header>
 *   2) przed i18n.js:        <script src="{PREFIX}site-header.js"></script>
 *
 * TŁUMACZENIA: nagłówek ma atrybut data-i18n-skip, więc globalny silnik i18n go
 * pomija (unika kolizji z dynamiczną, zależną od ścieżki treścią). Nagłówek sam
 * tłumaczy swoje etykiety, nasłuchując zdarzenia 'cosc:langchange' emitowanego
 * przez i18n.js. Języki: pl (źródło) + en, es, uk, ru, fr. Przełącznik języka
 * (<div class="lang">) nadal buduje i18n.js + i18n.css.
 *
 * CSS jest samodzielny (namespace .csh-), kolory to literały — nie zależy od
 * stylów danej strony i z nimi nie koliduje.
 */
(function () {
  'use strict';

  /* ---- prefiks ścieżek: root vs podkatalog (cudzoziemcy/, pracodawcy/) ---- */
  /* Katalog jezykowy: '' = polski (root), 'en' = /en/, 'es' = /es/.
   * W katalogu jezykowym menu jest budowane z wlasnej mapy (MENU_EN), a odnosniki
   * do stron polskich musza dostac '../'. Jedno zrodlo prawdy dla calego serwisu. */
  var LOCDIR = (function () {
    var m = /^\/(en|es|uk|ru|fr)(\/|$)/.exec(location.pathname);
    return m ? m[1] : '';
  })();
  var P = LOCDIR ? '../' : (/\/(cudzoziemcy|pracodawcy)\//.test(location.pathname) ? '../' : '');
  function url(href) {
    if (!href) return P || './';
    if (/^(https?:|mailto:|tel:|#|\/)/.test(href)) return href;
    if (/^~/.test(href)) return href.slice(1);   // '~plik.html' = plik w TYM katalogu jezykowym
    return P + href;
  }

  /* ---- słownik etykiet (JEDNO miejsce edycji tłumaczeń menu) ---- */
  var L = {
    /* UWAGA: w językach obcych NIE tłumaczymy dosłownie "Jestem cudzoziemcem".
     * Powód: hub "Jestem pracodawcą" istnieje wyłącznie w wersji polskiej, więc poza
     * polskim nie ma z czym się rozróżniać — każdy odbiorca obcojęzyczny JEST
     * cudzoziemcem. Zamiast tego etykieta mówi, co jest w środku. */
    'Jestem cudzoziemcem': { en: 'Legalisation step by step – residence and work', es: 'Legalización paso a paso: residencia y trabajo', uk: 'Легалізація крок за кроком — перебування та робота', ru: 'Легализация шаг за шагом — пребывание и работа', fr: 'Légalisation étape par étape – séjour et travail' },
    /* wersja skrócona — używana na wąskich ekranach (poniżej 900 px) */
    'Cudzoziemiec': { en: 'Step by step', es: 'Paso a paso', uk: 'Крок за кроком', ru: 'Шаг за шагом', fr: 'Étape par étape' },
    'Pracodawca': { en: 'Employer', es: 'Empleador', uk: 'Роботодавець', ru: 'Работодатель', fr: 'Employeur' },
    'Jestem pracodawcą': { en: "I'm an employer", es: 'Soy empleador', uk: 'Я роботодавець', ru: 'Я работодатель', fr: 'Je suis employeur' },
    'Strona sekcji': { en: 'Section page', es: 'Página de la sección', uk: 'Сторінка розділу', ru: 'Страница раздела', fr: 'Page de la section' },
    'Problemy z legalnym pobytem': { en: 'Problems with legal residence', es: 'Problemas con la residencia legal', uk: 'Проблеми з легальним перебуванням', ru: 'Проблемы с легальным пребыванием', fr: 'Problèmes de séjour légal' },
    'Wniosek karta pobytu tymczasowego': { en: 'Temporary residence card application', es: 'Solicitud de tarjeta de residencia temporal', uk: 'Заява на карту тимчасового перебування', ru: 'Заявление на карту временного пребывания', fr: 'Demande de carte de séjour temporaire' },
    'Wniosek karta pobytu stałego': { en: 'Permanent residence card application', es: 'Solicitud de tarjeta de residencia permanente', uk: 'Заява на карту постійного перебування', ru: 'Заявление на карту постоянного пребывания', fr: 'Demande de carte de séjour permanent' },
    'Wniosek karta pobytu dla członków rodzin': { en: 'Residence card application for family members', es: 'Solicitud de tarjeta de residencia para familiares', uk: 'Заява на карту перебування для членів родини', ru: 'Заявление на карту пребывания для членов семьи', fr: 'Demande de carte de séjour pour les membres de la famille' },
    'Zasiłek dla cudzoziemca': { en: 'Benefits for foreigners', es: 'Subsidio para extranjeros', uk: 'Допомога для іноземця', ru: 'Пособие для иностранца', fr: 'Allocation pour étrangers' },
    'Cennik dla cudzoziemców': { en: 'Pricing for foreigners', es: 'Precios para extranjeros', uk: 'Ціни для іноземців', ru: 'Цены для иностранцев', fr: 'Tarifs pour étrangers' },
    'Gry i quizy': { en: 'Games and quizzes', es: 'Juegos y cuestionarios', uk: 'Ігри та вікторини', ru: 'Игры и викторины', fr: 'Jeux et quiz' },
    'FAQ': { en: 'FAQ', es: 'FAQ', uk: 'FAQ', ru: 'FAQ', fr: 'FAQ' },
    'Baza noclegowa': { en: 'Accommodation', es: 'Alojamiento', uk: 'База житла', ru: 'База жилья', fr: 'Hébergement' },
    'Przewodnik po Polsce': { en: 'Guide to Poland', es: 'Guía de Polonia', uk: 'Путівник по Польщі', ru: 'Путеводитель по Польше', fr: 'Guide de la Pologne' },
    'Aktualności': { en: 'News', es: 'Noticias', uk: 'Новини', ru: 'Новости', fr: 'Actualités' },
    'Legalne zatrudnienie': { en: 'Legal employment', es: 'Empleo legal', uk: 'Легальне працевлаштування', ru: 'Легальное трудоустройство', fr: 'Emploi légal' },
    'ZUS i rozliczenia': { en: 'Social security (ZUS) and settlements', es: 'Seguridad social (ZUS) y liquidaciones', uk: 'ZUS та розрахунки', ru: 'ZUS и расчёты', fr: 'Sécurité sociale (ZUS) et déclarations' },
    'Obsługa firm': { en: 'Business services', es: 'Servicios para empresas', uk: 'Обслуговування компаній', ru: 'Обслуживание компаний', fr: 'Services aux entreprises' },
    'Kontrola i sankcje': { en: 'Inspections and sanctions', es: 'Inspecciones y sanciones', uk: 'Контроль та санкції', ru: 'Контроль и санкции', fr: 'Contrôles et sanctions' },
    'To musisz wiedzieć': { en: 'What you need to know', es: 'Lo que debes saber', uk: 'Це потрібно знати', ru: 'Это нужно знать', fr: 'Ce que vous devez savoir' },
    'Kalkulator pobytu': { en: 'Stay calculator', es: 'Calculadora de estancia', uk: 'Калькулятор перебування', ru: 'Калькулятор пребывания', fr: 'Calculateur de séjour' },
    'Kalkulator 90/180': { en: '90/180 calculator', es: 'Calculadora 90/180', uk: 'Калькулятор 90/180', ru: 'Калькулятор 90/180', fr: 'Calculateur 90/180' },
    'Kto powinien robić Twoją kartę?': { en: 'Who should handle your card?', es: '¿Quién debe tramitar tu tarjeta?', uk: 'Хто має робити твою карту?', ru: 'Кто должен делать твою карту?', fr: 'Qui doit gérer votre carte ?' },
    'Darmowa konsultacja': { en: 'Free consultation', es: 'Consulta gratuita', uk: 'Безкоштовна консультація', ru: 'Бесплатная консультация', fr: 'Consultation gratuite' }
  };

  /* ---- struktura menu ---- */
  var MENU = {
    hubs: [
      { id: 'cudzoziemiec', label: 'Jestem cudzoziemcem', short: 'Cudzoziemiec', items: [
        { t: 'Strona sekcji', href: 'cudzoziemcy/' },
        { t: 'Problemy z legalnym pobytem', href: 'uslugi.html' },
        { t: 'Kto powinien robić Twoją kartę?', href: 'karta-pobytu-prawnik-czy-pracodawca.html' },
        { t: 'Wniosek karta pobytu tymczasowego', href: 'formularz-pobyt-czasowy-praca-NOWA.html' },
        { t: 'Wniosek karta pobytu stałego', href: 'wniosek-karta-pobytu-stalego.html' },
        { t: 'Wniosek karta pobytu dla członków rodzin', href: 'wniosek-karta-pobytu-dla-czlonkow-rodziny.html' },
        { t: 'Zasiłek dla cudzoziemca', href: 'zasilek-dla-cudzoziemca.html' },
        { t: 'Cennik dla cudzoziemców', href: 'cennik.html' },
        { t: 'Gry i quizy', href: 'narzedzia.html' },
        { t: 'FAQ', href: 'faq.html' },
        { t: 'Baza noclegowa', href: 'baza-noclegowa.html' },
        { t: 'Przewodnik po Polsce', href: 'przewodnik-po-polsce.html' },
        { t: 'Aktualności', href: 'aktualnosci.html' }
      ] },
      { id: 'pracodawca', label: 'Jestem pracodawcą', short: 'Pracodawca', items: [
        { t: 'Strona sekcji', href: 'pracodawcy/' },
        { t: 'Legalne zatrudnienie', href: 'pracodawcy/#legalne-zatrudnienie' },
        { t: 'ZUS i rozliczenia', href: 'pracodawcy/#zus-rozliczenia' },
        { t: 'Obsługa firm', href: 'pracodawcy/#obsluga-firm' },
        { t: 'Kontrola i sankcje', href: 'pracodawcy/#kontrola-sankcje' },
        { t: 'Aktualności', href: 'aktualnosci.html' }
      ] }
    ],
    links: [
      { t: 'To musisz wiedzieć', href: 'aktualnosci.html' },
      { t: 'Kalkulator pobytu', href: (LOCDIR ? '/' + LOCDIR + '/' : '/') + '#kalkulator' }
    ],
    cta: { t: 'Darmowa konsultacja', href: 'kontakt.html' }
  };

  /* ---- MENU wersji angielskiej (/en/) ----
   * Osobna mapa, bo w /en/ prowadzimy wylacznie do stron napisanych po angielsku;
   * nie wysylamy odbiorcy anglojezycznego na strone polska. Etykiety sa juz po
   * angielsku, wiec nie przechodza przez slownik L (span() dostaje gotowy tekst). */
  var MENU_EN = {
    hubs: [
      { id: 'en', label: 'Residence and work in Poland', short: 'Residence and work', items: [
        { t: 'Overview', href: '~./' },
        { t: 'Temporary residence permit', href: '~temporary-residence-permit-poland.html' },
        { t: 'Permanent residence and EU long-term resident', href: '~permanent-residence-permit-poland.html' },
        { t: 'Family reunification', href: '~family-reunification-poland.html' },
        { t: 'Work permits', href: '~work-permit-poland.html' },
        { t: 'Filing in MOS', href: '~mos-online-application.html' },
        { t: 'Prices and services', href: '~prices-and-services.html' }
      ] }
    ],
    links: [ { t: 'Stay calculator', href: '/en/#kalkulator' } ],
    cta: { t: 'Book a free consultation', href: '~contact.html' }
  };

  /* ---- CSS (samodzielny, namespace .csh-) ---- */
  var CSS = ''
    + '.csh-header{background:#16244c;position:sticky;top:0;z-index:50;box-shadow:0 2px 12px rgba(19,32,58,.25);display:block}'
    + '.csh-wrap{max-width:1120px;margin:0 auto;padding:0 16px;display:flex;align-items:center;gap:6px;min-height:66px;flex-wrap:nowrap}'
    + '.csh-logo{display:flex;align-items:center;gap:9px;text-decoration:none;flex:none}'
    + '.csh-flag{flex-shrink:0;width:32px;height:32px;border-radius:6px;box-shadow:0 0 0 1px rgba(255,255,255,.4);overflow:hidden;display:flex;flex-direction:column}'
    + '.csh-flag .csh-fw{flex:1;width:100%;background:#f5f5f5}.csh-flag .csh-fr{flex:1;width:100%;background:#d4213d}'
    + '.csh-name{color:#fff;font-family:"IBM Plex Serif",Georgia,serif;font-weight:700;font-size:13.5px;line-height:1.15;white-space:nowrap}'
    + '.csh-menu{display:flex;flex-wrap:nowrap;gap:4px;align-items:center;justify-content:flex-end;flex:1 1 auto;min-width:0;white-space:nowrap}'
    + '.csh-menu>a{color:#E9ECF3;text-decoration:none;font-size:13px;font-weight:600;padding:8px 6px;border-radius:8px;transition:background .18s,color .18s}'
    + '.csh-menu>a:hover{background:rgba(255,255,255,.12);color:#ffffff}'
    + '.csh-cta{background:#d4213d !important;color:#fff !important;font-weight:700;padding:8px 14px;border-radius:8px;box-shadow:0 2px 8px rgba(212,33,61,.35);margin-left:4px}.csh-cta:hover{background:#b81a32 !important;color:#fff !important}'
    + '.csh-more{position:relative;display:flex;align-items:center}'
    + '.csh-more-btn{display:inline-flex;align-items:center;gap:5px;font-family:inherit;font-size:13.5px;font-weight:600;color:#E9ECF3;background:none;border:none;border-radius:8px;padding:8px 10px;cursor:pointer;line-height:1;white-space:nowrap;transition:background .18s,color .18s}'
    + '.csh-more-btn:hover{background:rgba(255,255,255,.12);color:#ffffff}'
    + '.csh-more-btn .chev{font-size:10px;opacity:.75;transition:transform .2s}'
    + '.csh-more.open .csh-more-btn{background:rgba(255,255,255,.16);color:#ffffff}.csh-more.open .csh-more-btn .chev{transform:rotate(180deg)}'
    + '.csh-more-menu{position:absolute;top:calc(100% + 12px);left:0;min-width:264px;background:#241C86;border:1px solid rgba(201,169,97,.35);border-radius:14px;padding:8px;box-shadow:0 18px 40px rgba(10,16,40,.45);display:flex;flex-direction:column;gap:2px;opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .18s,transform .18s,visibility .18s;z-index:60}'
    + '.csh-more.open .csh-more-menu{opacity:1;visibility:visible;transform:translateY(0)}'
    + '.csh-more-menu a{color:#E9ECF3;text-decoration:none;font-size:14px;font-weight:500;padding:11px 14px;border-radius:9px;white-space:nowrap;transition:background .15s,color .15s}'
    + '.csh-more-menu a:hover{background:rgba(201,169,97,.16);color:#6d6ae0}'
    + '.csh-header .lang{flex:none;position:relative !important;top:auto !important;right:auto !important;transform:none !important;margin-left:auto}'
    + '.csh-burger{display:none;background:none;border:none;color:#fff;font-size:26px;cursor:pointer;flex:none}'
    + '.csh-l-short{display:none}.csh-mob-x{display:none}'
    + '#kalkulator{scroll-margin-top:86px}'
    + '@media(min-width:901px) and (max-width:1150px){.csh-wrap{gap:4px;padding:0 10px}.csh-l-full{display:none}.csh-l-short{display:inline}.csh-more-btn{padding:8px 6px}.csh-menu{gap:2px}}'
    + '@media(max-width:900px){'
    /* JEDEN wiersz: małe logo + przyciski Cudzoziemiec/Pracodawca + języki; bez burgera */
    + '.csh-wrap{flex-wrap:nowrap;gap:8px;padding:0 10px;min-height:54px}'
    + '.csh-logo{gap:4px}'
    + '.csh-flag{width:17px;height:17px;border-radius:4px}'
    + '.csh-name{font-size:8.5px;line-height:1.2}'
    + '.csh-logo svg{width:14px;height:14px}'
    + '.csh-burger{display:none}'
    + '.csh-menu{display:flex;flex:1 1 auto;flex-wrap:nowrap;gap:6px;white-space:nowrap;min-width:0;margin:0 2px}'
    + '.csh-more{min-width:0;position:relative}'
    /* Cudzoziemiec = główny (większy), Pracodawca = mniejszy */
    /* PRIORYTET: Cudzoziemiec ZAWSZE w całości (nigdy nie ucinany); skracać wolno tylko Pracodawcę */
    + '.csh-more:first-child{flex:0 0 auto}'
    + '.csh-more:last-child{flex:1 1 0;min-width:0}'
    + '.csh-l-full{display:none}.csh-l-short{display:inline}'
    /* display:block + text-align:center — Safari nie obcina początku napisu (flex center + overflow ucina "CU") */
    + '.csh-more-btn{display:block;width:100%;text-align:center;font-weight:700;font-size:12px;padding:9px 8px;border:1px solid rgba(255,255,255,.45);border-radius:10px;background:rgba(255,255,255,.08)}'
    /* tylko Pracodawca może być skracany wielokropkiem */
    + '.csh-more:last-child .csh-more-btn{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
    + '.csh-more-btn .chev{display:none}'
    + '.csh-more:last-child .csh-more-btn{font-size:10px;font-weight:600;padding:8px 3px}'
    + '.csh-more.open .csh-more-btn{background:rgba(255,255,255,.18)}'
    + '.csh-more-menu{display:none;position:absolute;top:calc(100% + 8px);left:0;min-width:250px;max-width:92vw;opacity:1;visibility:visible;transform:none}'
    + '.csh-more.open .csh-more-menu{display:flex}'
    + '.csh-more:last-of-type .csh-more-menu{left:auto;right:0}'
    /* Kalkulator + CTA z paska chowamy; są na dole każdej rozwijanej listy */
    + '.csh-menu>a{display:none}'
    + '.csh-mob-x{display:block;border-top:1px solid rgba(255,255,255,.14);margin-top:4px;padding-top:11px}'
    + '.csh-mob-x~.csh-mob-x{border-top:none;margin-top:0;padding-top:11px}'
    + '.csh-mob-cta{background:#d4213d;color:#fff !important;text-align:center;font-weight:700;border-radius:9px;margin-top:6px}'
    /* kompaktowy przełącznik języka */
    + '.csh-header .lang{margin-left:2px}'
    + '.csh-header .lang .lang-btn{padding:5px 7px;font-size:11px;gap:4px;border-radius:9px}'
    + '.csh-header .lang .lang-btn .lang-fl svg{width:17px;height:12px}'
    + '.csh-header .lang .lang-caret{font-size:9px}'
    + '}'
    /* bardzo wąskie ekrany: chowamy godło UE, jeszcze ciaśniej */
    + '@media(max-width:390px){'
    + '.csh-logo svg{display:none}'
    + '.csh-name{font-size:8px}'
    + '.csh-more-btn{font-size:11px;padding:8px 3px}'
    + '.csh-more:last-child .csh-more-btn{font-size:9px;padding:7px 2px}'
    + '.csh-header .lang .lang-btn .lang-cur{display:none}'
    + '}';

  /* ---- render ---- */
  function span(pl) { return '<span data-csh-k="' + pl.replace(/"/g, '&quot;') + '">' + pl + '</span>'; }
  function moreHtml(hub) {
    var lis = hub.items.map(function (it) {
      return '<a href="' + url(it.href) + '">' + span(it.t) + '</a>';
    }).join('');
    /* Na telefonie dodatkowe zakładki i CTA są na dole każdej listy. */
    var AM = (LOCDIR === 'en') ? MENU_EN : MENU;   /* CTA z menu wlasciwego dla katalogu */
    var mob = AM.links.map(function (it) {
      return '<a class="csh-mob-x" href="' + url(it.href) + '">' + span(it.t) + '</a>';
    }).join('');
    mob += '<a class="csh-mob-x csh-mob-cta" href="' + url(AM.cta.href) + '">' + span(AM.cta.t) + '</a>';
    return '<div class="csh-more" data-csh-hub="' + (hub.id || '') + '"><button class="csh-more-btn" type="button" aria-haspopup="true" aria-expanded="false">'
      + '<span class="csh-l-full">' + span(hub.label) + '</span>'
      + '<span class="csh-l-short">' + span(hub.short || hub.label) + '</span>'
      + '<span class="chev">▾</span></button>'
      + '<div class="csh-more-menu">' + lis + mob + '</div></div>';
  }
  var euSvg = '<span aria-label="Godło Unii Europejskiej" style="display:inline-flex;align-items:center">'
    + '<svg width="30" height="30" viewBox="0 0 36 36" xmlns="http://www.w3.org/2000/svg" role="img"><rect width="36" height="36" rx="7" fill="#0A2A8C"/>'
    + '<g fill="#F5C518"><path id="cshEuStar" d="M18,4.6 l0.85,1.75 l1.95,0.2 l-1.45,1.32 l0.42,1.9 l-1.77,-1.0 l-1.77,1.0 l0.42,-1.9 l-1.45,-1.32 l1.95,-0.2 Z"/>'
    + '<use href="#cshEuStar" transform="rotate(30 18 18)"/><use href="#cshEuStar" transform="rotate(60 18 18)"/><use href="#cshEuStar" transform="rotate(90 18 18)"/>'
    + '<use href="#cshEuStar" transform="rotate(120 18 18)"/><use href="#cshEuStar" transform="rotate(150 18 18)"/><use href="#cshEuStar" transform="rotate(180 18 18)"/>'
    + '<use href="#cshEuStar" transform="rotate(210 18 18)"/><use href="#cshEuStar" transform="rotate(240 18 18)"/><use href="#cshEuStar" transform="rotate(270 18 18)"/>'
    + '<use href="#cshEuStar" transform="rotate(300 18 18)"/><use href="#cshEuStar" transform="rotate(330 18 18)"/></g></svg></span>';

  /* Przelacznik jezyka w katalogu jezykowym (/en/, /es/) — statyczny, bo te strony
   * NIE laduja i18n.js: uzytkownik ma byc przeniesiony na odpowiednik strony w innym
   * katalogu, a nie dostac tlumaczenie w locie. Pokazujemy wylacznie te wersje, ktore
   * dla TEJ strony faktycznie istnieja. */
  /* Zrodlem prawdy sa znaczniki <link rel="alternate" hreflang> tej strony —
   * te same, ktore widzi Google. Dzieki temu przelacznik nigdy nie rozjedzie sie
   * z mapa wersji jezykowych i nie trzeba go aktualizowac przy nowej podstronie. */
  function altLinks() {
    var out = {};
    var ls = document.querySelectorAll('link[rel="alternate"][hreflang]');
    for (var i = 0; i < ls.length; i++) {
      var c = ls[i].getAttribute('hreflang');
      if (c && c !== 'x-default') out[c] = ls[i].getAttribute('href');
    }
    return out;
  }
  var LANG_ORDER = ['pl', 'en', 'es', 'uk', 'ru', 'fr'];
  function localeChip() {
    if (!LOCDIR) return '<div class="lang"><!-- przelacznik generuje i18n.js --></div>';
    var alts = altLinks();
    var out = [];
    LANG_ORDER.forEach(function (code) {
      if (code === LOCDIR) { out.push('<a href="#" class="on" aria-current="true">' + code.toUpperCase() + '</a>'); return; }
      var href = alts[code];
      if (!href && code === 'pl') href = plPathOfCurrent() || '/';
      if (href) out.push('<a href="' + href + '" hreflang="' + code + '" lang="' + code + '">' + code.toUpperCase() + '</a>');
    });
    return '<div class="csh-lang">' + out.join('') + '</div>';
  }

  function render() {
    var M = (LOCDIR === 'en') ? MENU_EN : MENU;
    var hubs = M.hubs.map(moreHtml).join('');
    var links = M.links.map(function (l) { return '<a href="' + url(l.href) + '">' + span(l.t) + '</a>'; }).join('');
    var cta = '<a href="' + url(M.cta.href) + '" class="csh-cta">' + span(M.cta.t) + '</a>';
    var home = LOCDIR ? './' : url('');
    return '<div class="csh-wrap"><a class="csh-logo" href="' + home + '" aria-label="Strona główna">'
      + '<span class="csh-flag" aria-label="Polska"><span class="csh-fw"></span><span class="csh-fr"></span></span>'
      + '<span class="csh-name">Centrum Obsługi<br>Spraw Cudzoziemców</span>' + euSvg + '</a>'
      + '<nav class="csh-menu">' + hubs + links + cta + '</nav>'
      + localeChip()
      + '<button class="csh-burger" type="button" aria-label="Menu">☰</button></div>';
  }

  /* ---- pary stron PL <-> hiszpańska wersja /es/ (JEDNO źródło prawdy) ----
   * Klucz = ścieżka strony polskiej, wartość = plik w katalogu /es/.
   * Czyta to i18n.js: kliknięcie ES w przełączniku prowadzi na pełną stronę
   * hiszpańską zamiast tłumaczyć polską w locie. Ścieżka zapasowa — pierwszeństwo
   * ma <link rel="alternate" hreflang="es"> w nagłówku strony.
   * Dodając nową stronę ES, dopisz ją TUTAJ. */
  var ES_PAIRS = {
    '/': 'es/',
    '/index.html': 'es/',
    '/artykul-karta-pobytu-czasowego.html': 'es/tarjeta-de-residencia-polonia.html',
    '/artykul-praca-na-wizie-ruch-bezwizowy.html': 'es/trabajo-legal-polonia-colombianos.html',
    '/artykul-mos-jak-zlozyc-wniosek.html': 'es/mos-solicitud-en-linea.html',
    '/kalkulator-90-180.html': 'es/calculadora-90-180.html',
    '/kontakt.html': 'es/contacto.html',
    '/wniosek-karta-pobytu-stalego.html': 'es/residencia-permanente-polonia.html',
    '/wniosek-karta-pobytu-dla-czlonkow-rodziny.html': 'es/reagrupacion-familiar-polonia.html',
    '/cennik.html': 'es/precios-y-servicios.html',
    '/pierwsze-kroki-po-przyjezdzie.html': 'es/primeros-pasos-en-polonia.html',
    '/artykul-zmiana-pracodawcy-a-karta-pobytu-terminy.html': 'es/cambiar-de-empleador-polonia.html',
    '/faq.html': 'es/preguntas-frecuentes.html'
  };

  /* ---- pary stron PL <-> wersja angielska /en/ (JEDNO zrodlo prawdy) ----
   * Klucz = sciezka strony polskiej, wartosc = plik w katalogu /en/.
   * Uzywane w trzech miejscach: (a) pasek "This page in English" pod naglowkiem,
   * (b) i18n.js — klikniecie EN prowadzi na pelna strone angielska zamiast
   * tlumaczyc polska w locie, (c) przelacznik jezyka wewnatrz /en/ i /es/.
   * Dodajac nowa strone EN, dopisz ja TUTAJ. */
  var EN_PAIRS = {
    '/': 'en/',
    '/index.html': 'en/',
    '/artykul-karta-pobytu-czasowego.html': 'en/temporary-residence-permit-poland.html',
    '/wniosek-karta-pobytu-stalego.html': 'en/permanent-residence-permit-poland.html',
    '/wniosek-karta-pobytu-dla-czlonkow-rodziny.html': 'en/family-reunification-poland.html',
    '/artykul-mos-jak-zlozyc-wniosek.html': 'en/mos-online-application.html',
    '/artykul-rodzaje-zezwolen-na-prace-2026.html': 'en/work-permit-poland.html',
    '/cennik.html': 'en/prices-and-services.html',
    '/kontakt.html': 'en/contact.html'
  };
  /* odwrotnosc: z pliku w katalogu jezykowym na sciezke polska */
  function invert(map, dir) {
    var out = {};
    Object.keys(map).forEach(function (pl) {
      if (pl === '/index.html') return;
      out['/' + map[pl]] = pl;
    });
    return out;
  }
  var EN_TO_PL = invert(EN_PAIRS, 'en');
  var ES_TO_PL = invert(ES_PAIRS, 'es');
  /* sciezka polska dla biezacej strony w katalogu jezykowym */
  function plPathOfCurrent() {
    var path = location.pathname;
    if (/^\/en\/?$/.test(path)) return '/';
    if (/^\/es\/?$/.test(path)) return '/';
    var map = (LOCDIR === 'en') ? EN_TO_PL : (LOCDIR === 'es') ? ES_TO_PL : null;
    return map ? (map[path] || null) : path.replace(/^\/(en|es|uk|ru|fr)\//, '/');
  }
  function esAlt() {
    var path = location.pathname.replace(/\/+$/, '/') || '/';
    var hit = ES_PAIRS[path];
    if (!hit && /\/$/.test(path) === false && ES_PAIRS[path + '/']) hit = ES_PAIRS[path + '/'];
    return hit ? (location.origin + '/' + hit) : null;
  }
  function enAlt() {
    var path = location.pathname.replace(/\/+$/, '/') || '/';
    var hit = EN_PAIRS[path];
    if (!hit && /\/$/.test(path) === false && EN_PAIRS[path + '/']) hit = EN_PAIRS[path + '/'];
    return hit ? (location.origin + '/' + hit) : null;
  }
  window.COSC_ES_ALT = esAlt;   // odczytywane przez i18n/i18n.js
  window.COSC_EN_ALT = enAlt;   // odczytywane przez i18n/i18n.js

  /* ---- sekcja PRACODAWCY: wyłącznie wersja polska ----
   * Powód (decyzja Dariusza, 08.2026): pracodawcy powierzający pracę w Polsce to
   * podmioty polskie; cudzoziemca nie interesują obowiązki pracodawcy. Dlatego hub
   * "Jestem pracodawcą" pokazujemy tylko przy języku polskim, a same strony
   * pracodawców nie są tłumaczone (patrz i18n/i18n.js — blokada onlyPL). */
  var IS_PRACODAWCA_PAGE = /\/pracodawcy(\/|$)/.test(location.pathname);

  /* ---- tłumaczenie etykiet nagłówka ---- */
  function applyLang(lang) {
    var host = document.getElementById('site-header');
    if (!host) return;
    host.querySelectorAll('[data-csh-k]').forEach(function (el) {
      var pl = el.getAttribute('data-csh-k');
      el.textContent = (lang && lang !== 'pl' && L[pl] && L[pl][lang]) ? L[pl][lang] : pl;
    });
    /* hub "Jestem pracodawcą" — tylko w wersji polskiej */
    var emp = host.querySelector('.csh-more[data-csh-hub="pracodawca"]');
    if (emp) {
      var onlyPl = (!lang || lang === 'pl');
      emp.style.display = onlyPl ? '' : 'none';
      if (!onlyPl) {
        emp.classList.remove('open');
        var eb = emp.querySelector('.csh-more-btn');
        if (eb) eb.setAttribute('aria-expanded', 'false');
      }
    }
  }

  /* ---- dźwięk kliknięcia (Web Audio, bez pliku) ----
   * Odtwarzany WYŁĄCZNIE dla: głównych przycisków menu (Jestem cudzoziemcem /
   * Jestem pracodawcą, Kalkulator, Darmowa konsultacja) oraz pozycji wybieranych
   * z rozwijanych list obu hubów. Nigdzie indziej (logo, języki — bez dźwięku). */
  var audioCtx = null;
  function playClick() {
    try {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      if (!audioCtx) audioCtx = new AC();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      var t = audioCtx.currentTime;
      var osc = audioCtx.createOscillator();
      var gain = audioCtx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(880, t);
      osc.frequency.exponentialRampToValueAtTime(1320, t + 0.04);
      gain.gain.setValueAtTime(0.0001, t);
      gain.gain.exponentialRampToValueAtTime(0.12, t + 0.008);
      gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.09);
      osc.connect(gain); gain.connect(audioCtx.destination);
      osc.start(t); osc.stop(t + 0.1);
    } catch (e) { /* dźwięk jest ozdobą — nigdy nie blokuje nawigacji */ }
  }
  /* linki nawigacyjne: krótka pauza, by dźwięk wybrzmiał przed przejściem */
  function navigateWithSound(a, e) {
    playClick();
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#') return;                       // kotwica na tej samej stronie
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.button === 1) return; // nowa karta — nie przechwytuj
    if (a.target && a.target !== '_self') return;
    e.preventDefault();
    setTimeout(function () { location.href = a.href; }, 120);
  }

  /* ---- montaż + interakcje ---- */
  function mount() {
    var host = document.getElementById('site-header');
    if (!host) return;
    // Również nowe artykuły dodawane przez automaty dziedziczą wspólną oprawę.
    if (!document.body.classList.contains('cosc-modern') && !document.body.classList.contains('cosc-unified')) {
      document.body.classList.add('cosc-unified');
      var kind=document.querySelector('.calc')?'calculator':document.querySelector('.k-grid')?'contact':document.querySelector('#ankieta')?'form':document.querySelector('article')?'document':'reading';
      document.body.classList.add('cosc-'+kind);
    }
    if (!document.querySelector('link[href*="cosc-shared.css"]')) {
      var theme=document.createElement('link');theme.rel='stylesheet';theme.href='/cosc-shared.css?v=all-20261106-1';document.head.appendChild(theme);
    }
    if (!document.querySelector('script[src*="cosc-shared.js"]')) {
      var shared=document.createElement('script');shared.src='/cosc-shared.js?v=all-20261106-1';document.head.appendChild(shared);
    }
    if (document.body.classList.contains('cosc-modern') || document.body.classList.contains('cosc-unified')) {
      coscModernHeader(host);
      return;
    }
    if (!document.getElementById('csh-style')) {
      var st = document.createElement('style'); st.id = 'csh-style'; st.textContent = CSS; document.head.appendChild(st);
    }
    host.className = 'csh-header';
    host.setAttribute('data-i18n-skip', ''); // globalny i18n pomija nagłówek — tłumaczymy sami
    host.innerHTML = render();

    host.addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('.csh-more-btn') : null;
      if (btn) {
        e.preventDefault();
        playClick(); // główny przycisk hubu (Jestem cudzoziemcem / Jestem pracodawcą)
        var more = btn.parentNode, open = more.classList.contains('open');
        host.querySelectorAll('.csh-more.open').forEach(function (m) {
          m.classList.remove('open'); var b = m.querySelector('.csh-more-btn'); if (b) b.setAttribute('aria-expanded', 'false');
        });
        if (!open) { more.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); }
        return;
      }
      if (e.target.closest && e.target.closest('.csh-burger')) { host.classList.toggle('csh-open'); return; }
      /* dźwięk: pozycje z rozwijanych list hubów + linki paska (Kalkulator, CTA) */
      var a = e.target.closest ? e.target.closest('.csh-more-menu a, .csh-menu > a') : null;
      if (a) navigateWithSound(a, e);
    });
    document.addEventListener('click', function (e) {
      if (host.contains(e.target)) return;
      host.querySelectorAll('.csh-more.open').forEach(function (m) {
        m.classList.remove('open'); var b = m.querySelector('.csh-more-btn'); if (b) b.setAttribute('aria-expanded', 'false');
      });
    });

    // język: reaguj na przełącznik i18n; ustaw stan początkowy z localStorage/URL
    document.addEventListener('cosc:langchange', function (e) { applyLang(e && e.detail && e.detail.lang); });
    var init = LOCDIR || 'pl';
    if (!IS_PRACODAWCA_PAGE && !LOCDIR) {
      try {
        var q = new URLSearchParams(location.search).get('lang');
        init = q || localStorage.getItem('cosc_lang') || 'pl';
      } catch (e2) {}
    } else {
      /* strona pracodawców = zawsze polski: chowamy przełącznik języków */
      var ls = document.createElement('style');
      ls.textContent = '.csh-header .lang{display:none !important}';
      document.head.appendChild(ls);
    }
    applyLang(init);
  }

  if (document.getElementById('site-header')) mount();
  else document.addEventListener('DOMContentLoaded', mount);
})();

/* =============================================================
   CZAT — wstępne rozpoznanie sprawy (widget w Shadow DOM)
   Ładowany stąd, bo ten plik jest już na każdej stronie serwisu —
   dzięki temu nowa podstrona dostaje czat automatycznie.
   Kod widgetu: czat-widget.js, teksty: czat-jezyki.js (nie edytować tutaj).
   ============================================================= */
(function () {
  'use strict';
  if (window.__coscCzatWczytany) return;
  window.__coscCzatWczytany = true;

  var KONF = {
    endpoint: 'https://script.google.com/macros/s/AKfycbyOqUYYIvW4OCwY79AFqp2j5BXUTdef43tK42FrsEBVSmFH4hB3lxzr3Oslg9OkO24/exec',
    whatsapp: '48539999549',
    akcent: '#D4213D',
    tlo: '#16244C',
    kroj: "'IBM Plex Sans', sans-serif"
  };

  /* Pływający przycisk WhatsApp (.wa-float) stoi dokładnie tam, gdzie zaczepka
     czatu, i przykrywa ją zielonym kółkiem. Czat jest kanałem pierwszego wyboru,
     więc WhatsApp przesuwamy nad niego i wyciszamy — zostaje dostępny, ale
     przestaje konkurować o to samo miejsce i tę samą uwagę. */
  (function () {
    var st = document.createElement('style');
    st.textContent =
      '.wa-float{bottom:96px !important;right:26px !important;width:46px !important;height:46px !important;' +
      'font-size:21px !important;opacity:.72;box-shadow:0 4px 12px rgba(0,0,0,.2) !important;transition:opacity .2s}' +
      '.wa-float:hover{opacity:1}' +
      '@media(max-width:599px){.wa-float{bottom:84px !important;right:18px !important}}';
    (document.head || document.documentElement).appendChild(st);
  })();

  function wczytaj(sciezka, dataset, potem) {
    var s = document.createElement('script');
    s.src = sciezka;
    if (dataset) Object.keys(dataset).forEach(function (k) { s.dataset[k] = dataset[k]; });
    if (potem) s.onload = potem;
    document.body.appendChild(s);
  }

  function start() {
    /* Kolejność jest istotna: teksty muszą być przed logiką widgetu. */
    wczytaj('/czat-jezyki.js', null, function () {
      wczytaj('/czat-widget.js', KONF, function () {
        /* Katalog /es/ to statyczna wersja hiszpańska bez silnika i18n —
           atrybut lang jest tam poprawny, ale wymuszamy jawnie na wypadek
           nadpisania go przez inny skrypt. */
        if (/^\/es\//.test(location.pathname) && window.PRC_CZAT_jezyk) window.PRC_CZAT_jezyk('es');
      });
    });
    /* Przełącznik języka i18n zmienia atrybut lang na <html> — widget to
       wyłapuje sam. Zdarzenie obsługujemy dodatkowo, dla pewności. */
    document.addEventListener('cosc:langchange', function (e) {
      var kod = e && e.detail && e.detail.lang;
      if (kod && window.PRC_CZAT_jezyk) window.PRC_CZAT_jezyk(kod);
    });
  }

  if (document.body) start();
  else document.addEventListener('DOMContentLoaded', start);
})();

// Udostępnianie artykułów i porad w języku otwartej strony.
(function () {
  function addFacebookShare() {
    const title = document.querySelector('h1');
    const page = location.pathname.split('/').pop().replace(/\.html$/, '');
    if (!title || !page || document.getElementById('cosc-share-fb')) return;
    if (/^(gra-|formularz-|wniosek-karta-pobytu-|narzedzia$|regulamin$|polityka-prywatnosci$)/.test(page)) return;
    // Starsze poradniki bez og:type=article.
    const guides = [
      '90-dias-schengen-polonia',
      'family-reunification-poland',
      'me-negaron-la-tarjeta-de-residencia',
      'permanent-residence-permit-poland',
      'punkty-potwierdzajace-profil-zaufany',
      'reagrupacion-familiar-polonia',
      'residencia-permanente-polonia',
      'visa-nacional-polonia-desde-colombia',
      'cambiar-de-empleador-polonia',
      'jaki-wniosek-o-pobyt-zlozyc',
      'karta-pobytu-prawnik-czy-pracodawca',
      'mos-online-application',
      'mos-solicitud-en-linea',
      'preguntas-frecuentes',
      'primeros-pasos-en-polonia',
      'tarjeta-de-residencia-polonia',
      'temporary-residence-permit-poland',
      'trabajo-legal-polonia-colombianos',
      'work-permit-poland'
    ];
    if (!document.querySelector('meta[property="og:type"][content="article"], article.story') &&
        !page.startsWith('artykul-') && !guides.includes(page)) return;

    const labels = {
      pl: 'Udostępnij na Facebooku', en: 'Share on Facebook',
      es: 'Compartir en Facebook', fr: 'Partager sur Facebook',
      uk: 'Поділитися у Facebook', ru: 'Поделиться на Facebook'
    };
    const link = document.createElement('a');
    link.id = 'cosc-share-fb';
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.href = 'https://www.facebook.com/sharer/sharer.php?u=' +
      encodeURIComponent('https://cosc.org.pl' + location.pathname);
    link.innerHTML = '<svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="currentColor"><path d="M22 12a10 10 0 1 0-11.56 9.88v-7H7.9V12h2.54V9.8c0-2.51 1.49-3.9 3.78-3.9 1.1 0 2.24.2 2.24.2v2.46H15.2c-1.24 0-1.64.77-1.64 1.56V12h2.78l-.45 2.88h-2.33v7A10 10 0 0 0 22 12Z"/></svg>';
    link.append(labels[document.documentElement.lang.slice(0,2)] || labels.pl);
    const style = document.createElement('style');
    style.textContent = '#cosc-share-fb{display:flex;width:fit-content;max-width:100%;box-sizing:border-box;align-items:center;gap:8px;margin:14px 0 18px;padding:10px 15px;min-height:44px;background:#4636c9;color:white;border:1px solid white;border-radius:9px;font:600 15px/1.35 "IBM Plex Sans",sans-serif;text-decoration:none;letter-spacing:normal;text-transform:none}#cosc-share-fb:hover{background:#16244c}#cosc-share-fb:focus-visible{outline:3px solid #d4213d;outline-offset:3px}@media print{#cosc-share-fb{display:none}}';
    document.head.append(style);
    title.after(link);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addFacebookShare);
  else addFacebookShare();
})();
