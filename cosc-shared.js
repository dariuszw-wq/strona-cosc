/* Wspólna stopka bez usuwania oryginalnych danych, dat i zastrzeżeń. */
(() => {
  function mount() {
    if (!document.body.classList.contains('cosc-unified') || document.body.classList.contains('cosc-modern')) return;
    const lang = document.documentElement.lang.slice(0,2);
    const labels = {
      pl:['Kontakt','Poradniki','Kalkulator pobytu','Przejdź do treści'],
      en:['Contact','Guides','Stay calculator','Skip to content'],
      es:['Contacto','Guías','Calculadora de estancia','Ir al contenido'],
      uk:['Контакти','Посібники','Калькулятор перебування','Перейти до вмісту'],
      ru:['Контакты','Руководства','Калькулятор пребывания','Перейти к содержимому'],
      fr:['Contact','Guides','Calculateur de séjour','Aller au contenu']
    };
    const t=labels[lang]||labels.pl,home=lang==='pl'?'/':'/'+lang+'/';
    const contact=lang==='en'?'/en/contact.html':lang==='es'?'/es/contacto.html':home+'kontakt.html';
    let footer=document.querySelector('body>footer');
    if(!footer){footer=document.createElement('footer');document.body.appendChild(footer);}
    if(footer.querySelector('.cosc-footer-content')) return;
    const content=document.createElement('div');content.className='cosc-footer-content';
    while(footer.firstChild) content.appendChild(footer.firstChild);
    const brand=document.createElement('div');brand.className='cosc-footer-brand';
    brand.innerHTML='<a href="'+home+'" aria-label="COSC">COSC</a><nav aria-label="COSC"><a href="'+contact+'">'+t[0]+'</a><a href="'+home+'#poradniki">'+t[1]+'</a><a href="'+(lang==='es'?'/es/calculadora-90-180.html':'/kalkulator-90-180.html')+'">'+t[2]+'</a></nav>';
    content.prepend(brand);footer.appendChild(content);
    const target=document.querySelector('main,h1');
    if(target&&!document.querySelector('.cosc-skip-link')){
      if(!target.id)target.id='cosc-content';
      const skip=document.createElement('a');skip.className='cosc-skip-link';skip.href='#'+target.id;skip.textContent=t[3];document.body.prepend(skip);
    }
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();

/* ============================================================
   Dane wydawcy + linki prawne w stopce KAŻDEJ strony (6 języków)
   oraz MIEJSCE NA GOOGLE ADSENSE (dodane 2026-12-18).
   ------------------------------------------------------------
   COSC_ADSENSE_CLIENT — pusty = AdSense WYŁĄCZONY (nic się nie ładuje,
   żadne cookies reklamowe nie są zapisywane).
   Po zatwierdzeniu konta wpisz identyfikator klienta, np. 'ca-pub-1234567890123456'.
   Tag AdSense ładuje się WYŁĄCZNIE na stronach z COSC_ADS_ALLOWED
   (artykuły i aktualności) — nigdy na stronie głównej, cenniku, kontakcie,
   usługach, regulaminie, polityce, „O nas", formularzach i kalkulatorze.
   Okno zgód (Google Privacy & messaging, CMP certyfikowany przez Google,
   IAB TCF) dostarcza sam tag AdSense po opublikowaniu komunikatu w panelu
   AdSense — osobny skrypt CMP nie jest potrzebny.
   ============================================================ */
(() => {
  const COSC_ADSENSE_CLIENT = '';
  const COSC_ADS_ALLOWED = /(^|\/)(artykul-[a-z0-9-]+|aktualnosci)\.html$/i;
  const COSC_ADS_BLOCKED = /(^|\/)(WZOR-|podglad|index\.html$)/i;

  const path = location.pathname;
  const adsOn = !!COSC_ADSENSE_CLIENT && COSC_ADS_ALLOWED.test(path) && !COSC_ADS_BLOCKED.test(path);

  if (adsOn && !document.querySelector('script[src*="adsbygoogle.js"]')) {
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + encodeURIComponent(COSC_ADSENSE_CLIENT);
    s.crossOrigin = 'anonymous';
    document.head.appendChild(s);
  }

  function legalBar() {
    if (document.querySelector('.cosc-legal-bar')) return;
    const lang = (document.documentElement.lang || 'pl').slice(0, 2);
    const L = {
      pl: ['Wydawca', 'O nas', 'Polityka prywatności', 'Regulamin', 'Kontakt', 'Ustawienia cookies'],
      en: ['Publisher', 'About us', 'Privacy policy', 'Terms and conditions', 'Contact', 'Cookie settings'],
      es: ['Editor', 'Quiénes somos', 'Política de privacidad', 'Términos y condiciones', 'Contacto', 'Configuración de cookies'],
      uk: ['Видавець', 'Про нас', 'Політика конфіденційності', 'Правила', 'Контакти', 'Налаштування cookies'],
      ru: ['Издатель', 'О нас', 'Политика конфиденциальности', 'Правила', 'Контакты', 'Настройки cookies'],
      fr: ['Éditeur', 'À propos', 'Politique de confidentialité', 'Conditions générales', 'Contact', 'Paramètres des cookies']
    };
    const t = L[lang] || L.pl;
    const pre = lang === 'pl' ? '/' : '/' + lang + '/';
    const contact = lang === 'en' ? '/en/contact.html' : lang === 'es' ? '/es/contacto.html' : pre + 'kontakt.html';

    let footer = document.querySelector('body>footer') || document.querySelector('footer');
    if (!footer) { footer = document.createElement('footer'); document.body.appendChild(footer); }
    const host = footer.querySelector('.cosc-footer-content') || footer.querySelector(':scope>.container,:scope>.wrap') || footer;

    if (!document.getElementById('cosc-legal-bar-css')) {
      const st = document.createElement('style');
      st.id = 'cosc-legal-bar-css';
      st.textContent = '.cosc-legal-bar{clear:both;margin-top:14px;padding-top:12px;border-top:1px solid rgba(127,137,160,.35);font:400 12px/1.7 "IBM Plex Sans",sans-serif;opacity:.92;text-align:left}' +
        '.cosc-legal-bar p{margin:0 0 4px!important}.cosc-legal-bar nav{display:flex;flex-wrap:wrap;gap:4px 16px}' +
        '.cosc-legal-bar a{color:inherit!important;text-decoration:underline}.cosc-legal-bar button{font:inherit;color:inherit;background:none;border:0;padding:0;text-decoration:underline;cursor:pointer}';
      document.head.appendChild(st);
    }

    const bar = document.createElement('div');
    bar.className = 'cosc-legal-bar';
    bar.innerHTML =
      '<p>' + t[0] + ': Dariusz Włodarczyk Kancelaria TRC · NIP 1250476187 · REGON 011698970 · ' +
      '<a href="mailto:office@cosc.org.pl">office@cosc.org.pl</a> · <a href="tel:+48539999549">+48 539 999 549</a></p>' +
      '<nav aria-label="' + t[0] + '">' +
      '<a href="/o-nas.html">' + t[1] + '</a>' +
      '<a href="' + pre + 'polityka-prywatnosci.html">' + t[2] + '</a>' +
      '<a href="' + pre + 'regulamin.html">' + t[3] + '</a>' +
      '<a href="' + contact + '">' + t[4] + '</a>' +
      '<button type="button" id="cosc-cookie-settings" hidden>' + t[5] + '</button>' +
      '</nav>';
    host.appendChild(bar);

    /* Link „Ustawienia cookies" — wg dokumentacji Google Privacy & messaging
       (googlefc.showRevocationMessage przez callbackQueue). Pokazuje się dopiero,
       gdy API zgód Google jest gotowe, czyli tylko tam, gdzie działa AdSense. */
    if (adsOn) {
      const btn = bar.querySelector('#cosc-cookie-settings');
      window.googlefc = window.googlefc || {};
      window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
      window.googlefc.callbackQueue.push({ CONSENT_API_READY: () => { btn.hidden = false; } });
      btn.addEventListener('click', () => {
        window.googlefc.callbackQueue.push(() => window.googlefc.showRevocationMessage());
      });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => setTimeout(legalBar, 0)); else setTimeout(legalBar, 0);
})();
