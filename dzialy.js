(()=>{
 const shelf=document.querySelector('.shelf'), input=document.querySelector('.mast input');
 if(!shelf||!input)return;
 const items=[...shelf.children], buttons=[...document.querySelectorAll('.guide-filters button')];
 const lower=s=>s.toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('ł','l');
 let topic='10';
 function show(){
  const q=lower(input.value.trim());
  shelf.classList.toggle('filtered',!!q||topic!=='10');
  items.forEach(item=>item.hidden=(topic!=='10'&&item.dataset.cat!==topic)||!lower(item.textContent).includes(q));
  buttons.forEach(btn=>btn.setAttribute('aria-pressed',String(btn.value===topic)));
  document.querySelector('.press [role=status]').hidden=items.some(item=>!item.hidden);
 }
 buttons.forEach(btn=>btn.onclick=()=>{topic=btn.value;show()});
 input.oninput=show;show();
})();
