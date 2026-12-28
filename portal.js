(()=>{
 const root=document.querySelector('.press'), search=root.querySelector('input'), buttons=[...root.querySelectorAll('.topics button')], cards=[...root.querySelectorAll('.tile')];
 const normalize=s=>s.toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('ł','l');
 const texts=cards.map(c=>normalize(c.textContent));
 let topic='1';
 root.querySelector('.tiles').classList.add('archive');
 function update(){
   const query=normalize(search.value.trim()), active=topic!=='1'||!!query;
   root.classList.toggle('filtered',active);
   root.querySelector('.spread').hidden=active;
   buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.value===topic)));
   cards.forEach((c,n)=>c.hidden=(topic!=='1'&&topic!==c.dataset.topic)||!texts[n].includes(query));
   root.querySelector('[role=status]').hidden=cards.some(c=>!c.hidden);
 }
 buttons.forEach(b=>b.onclick=()=>{topic=b.value;update()});
 search.oninput=update;
 update();
})();
