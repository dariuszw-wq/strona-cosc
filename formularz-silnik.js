/* ============================================================
   COSC — SILNIK FORMULARZY (wspólny dla całej strony)
   Jedno miejsce z adresem Apps Script i funkcją wysyłki.
   Podpinany w <head> każdej strony z formularzem/ankietą:
   <script src="formularz-silnik.js"></script>
   Użycie w kodzie strony:
     const APPS_SCRIPT_URL = window.COSC_ANKIETY.URL;   // adres
     window.COSC_ANKIETY.wyslij(dane).then(out => ...)  // lub wysyłka
   Zmiana adresu wdrożenia = edycja TYLKO tego pliku.
   ============================================================ */
(function(){
  'use strict';
  var URL = 'https://script.google.com/macros/s/AKfycbwC7lGyiNjMGYV4ihMOXK4lfqRYeW7DSDA4673qWpANoIm26_30qNiRT0jODZpNbhWw/exec';

  /* Wysyła obiekt danych do arkusza Google.
     Wymagane pole: _formularz (nazwa zakładki w arkuszu).
     Zwraca Promise z odpowiedzią {ok:true/false, ...}. */
  /* Pole-pułapka (honeypot) przeciw spamowi — dodane 2026-12-18.
     Niewidoczne dla ludzi; boty wypełniają je automatycznie.
     Wypełnione = zgłoszenie NIE jest wysyłane (bot dostaje pozorny sukces).
     Bez cookies i bez przekazywania danych — nie wymaga zgody. */
  var HP = 'cosc_www_url';
  function dodajPulapki(){
    var fs = document.querySelectorAll('form');
    for (var i = 0; i < fs.length; i++){
      var f = fs[i];
      if (f.querySelector('input[name="' + HP + '"]')) continue;
      var w = document.createElement('div');
      w.setAttribute('aria-hidden', 'true');
      w.style.cssText = 'position:absolute!important;left:-9999px!important;top:auto!important;width:1px!important;height:1px!important;overflow:hidden!important';
      w.innerHTML = '<label>Nie wypełniaj tego pola <input type="text" name="' + HP + '" tabindex="-1" autocomplete="off" value=""></label>';
      f.appendChild(w);
    }
  }
  function toBot(){
    var p = document.querySelectorAll('input[name="' + HP + '"]');
    for (var i = 0; i < p.length; i++){ if (p[i].value) return true; }
    return false;
  }
  /* Strony, które wysyłają fetch() bezpośrednio na adres Apps Script
     (kontakt, cennik, FAQ, wnioski), też są objęte pułapką. */
  if (window.fetch && !window.fetch.__coscHp){
    var orgFetch = window.fetch;
    var f2 = function(u){
      try { if (String(u && u.url || u).indexOf('script.google.com/macros/') !== -1 && toBot()){
        return Promise.resolve(new Response('{"ok":true}', {status: 200, headers: {'Content-Type': 'application/json'}}));
      } } catch(e){}
      return orgFetch.apply(this, arguments);
    };
    f2.__coscHp = true;
    window.fetch = f2;
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', dodajPulapki); else dodajPulapki();
  window.addEventListener('load', dodajPulapki);

  function wyslij(dane){
    if(!dane || typeof dane !== 'object') return Promise.reject(new Error('COSC_ANKIETY.wyslij: brak danych'));
    if(toBot()) return Promise.resolve({ok: true});
    if(!dane._formularz) dane._formularz = 'Zgłoszenia';
    if(!dane._data_wyslania) dane._data_wyslania = new Date().toISOString();
    return fetch(URL, {
      method: 'POST',
      mode: 'cors',
      headers: {'Content-Type': 'text/plain;charset=utf-8'},
      body: JSON.stringify(dane)
    }).then(function(r){ return r.json().catch(function(){ return {ok: r.ok}; }); });
  }

  window.COSC_ANKIETY = { URL: URL, wyslij: wyslij, toBot: toBot, dodajPulapki: dodajPulapki };
})();
