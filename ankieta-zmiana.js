/* Switch the questionnaire in place. Answers never leave the form during a switch. */
(()=>{
 const root=document.documentElement;
 const titleKey=document.querySelector('.hero h1 [data-ft]')?.dataset.ft;
 const variant=WNIOSEK_WARIANTY[new URLSearchParams(location.search).get('wniosek')?.toLowerCase()];
 const route=lang=>document.querySelector('link[hreflang="'+lang+'"]').href;
 function urls(){
   for(const a of document.querySelectorAll('#site-header .language a[lang]')){
     a.href=route(a.lang)+location.search+location.hash;
   }
 }
 function update(lang){
   const old=root.lang;
   if(!formWords[lang]||lang===old)return;
   const dest=route(lang);
   const fields=()=>Array.from(form.querySelectorAll('select,.fam-item input'));
   const state=fields().map(el=>el.tagName==='SELECT'?el.selectedIndex:el.value);
   history.replaceState(null,'',dest+location.search+location.hash);
   root.lang=lang;
   for(const el of document.querySelectorAll('[data-ft]'))el.textContent=formText(el.dataset.ft);
   for(const attr of ['placeholder','aria-label','title']){
     for(const el of document.querySelectorAll('[data-ft-'+attr+']'))el.setAttribute(attr,formText(el.getAttribute('data-ft-'+attr)));
   }
   const title=formText(variant?.h1||titleKey);
   if(variant){
     document.querySelector('.hero h1').textContent=title;
     document.querySelector('.hero .eyebrow').textContent=formText('Ankieta')+' · '+formText(variant.e);
   }
   document.title=title+' | COSC';
   document.querySelector('link[rel=canonical]').href=dest;
   for(const el of document.querySelectorAll('meta[property="og:title"],meta[name="twitter:title"],meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]'))el.content=title;
   const og=document.querySelector('meta[property="og:url"]'); if(og)og.content=dest;
   const prefix=lang==='pl'?'/':'/'+lang+'/';
   document.querySelector('.hero a.back').href=prefix;
   for(const a of document.querySelectorAll('a[href*="karta-pobytu-prawnik-czy-pracodawca.html"]'))a.href=prefix+'karta-pobytu-prawnik-czy-pracodawca.html';
   localizeDynamic();
   fields().forEach((el,i)=>{
     if(el.tagName==='SELECT')el.selectedIndex=state[i];
     else el.value=state[i];
   });
   recalcLastEntry();
   for(const el of form.querySelectorAll('input:invalid'))if(el.validity.customError)el.dispatchEvent(new Event('input',{bubbles:true}));
   renderProgress();
   if(current===panels.length-1)buildSummary();
   const status=document.getElementById('statusBox'),send=document.getElementById('submitBtn');
   if(status.classList.contains('err')){status.innerHTML=T().msgErr;send.textContent=T().retry}
   if(status.classList.contains('ok')){
      status.textContent=T().msgOk;
      form.querySelectorAll('input,select,textarea,button').forEach(el=>el.disabled=true);
      const pdf=status.nextElementSibling;
      if(pdf?.tagName==='BUTTON')pdf.textContent=formText('📄 Pobierz kopię ankiety (PDF)');
   }
   coscModernHeader(document.getElementById('site-header'));
   urls();
 }
 urls();
 document.addEventListener('click',e=>{
   const a=e.target.closest('#site-header .language a[lang]');
   if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button!==0)return;
   e.preventDefault();
   update(a.lang);
   document.querySelector('#site-header .language').open=false;
 });
})();
