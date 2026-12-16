/* Glutathione Strips: gallery, bundles, delivery dates, week tabs, sliders, sticky add to cart.
   In the editor (JJ_EDITOR) nothing is cloned, so every text and photo exists once. */
(function(){
  const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],ED=!!window.JJ_EDITOR;
  // gallery
  const th=$$('.th li'),main=$('#galMain');let cur=0;
  const sync=()=>{const b=th[cur].style.backgroundImage;if(main.style.backgroundImage!==b)main.style.backgroundImage=b};
  function show(i){cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));sync();th[cur].scrollIntoView({block:'nearest',inline:'nearest'})}
  th.forEach((t,i)=>t.addEventListener('click',()=>show(i)));setInterval(sync,500);
  $('.ga.l').onclick=()=>show(cur-1);$('.ga.r').onclick=()=>show(cur+1);
  // delivery dates: ships next business day, arrives 6 business days later
  const fmt=d=>d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'});
  const addBiz=(d,n)=>{d=new Date(d);while(n>0){d.setDate(d.getDate()+1);if(d.getDay()%6)n--}return d};
  const shipD=addBiz(new Date(),1);if($('#eta'))$('#eta').textContent=fmt(addBiz(shipD,5));if($('#eta2'))$('#eta2').textContent=fmt(shipD);
  // bundles (checkout link is set here once the glutathione checkout exists)
  const CHECKOUT=window.GL_CHECKOUT||'';
  function pick(v){$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));
    if(!ED&&CHECKOUT){const cu=new URL(CHECKOUT);cu.searchParams.set('b',{1:1,2:3,3:5}[v]);new URLSearchParams(location.search).forEach((x,k)=>{if(k!=='b')cu.searchParams.set(k,x)});$('#atc').href=cu.toString()}}
  $$('.bd input').forEach(i=>i.onchange=()=>pick(+i.value));pick(2);
  if(!CHECKOUT)$('#atc').addEventListener('click',e=>e.preventDefault());
  // week by week tabs
  $$('.wk-tb button').forEach(b=>b.onclick=()=>{const w=b.dataset.w;$$('.wk-tb button').forEach(x=>x.classList.toggle('on',x===b));$$('.wk-c').forEach(c=>c.classList.toggle('on',c.dataset.w===w))});
  // sliders
  function slider(track,item,dots){if(!track)return;const wrap=track.parentNode,d=$$('i',dots),step=()=>{const e=$(item,track);return e.offsetWidth+parseFloat(getComputedStyle(track).gap||0)};
    $('.p',dots).onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});$('.n',dots).onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
    track.addEventListener('scroll',()=>{const i=Math.min(d.length-1,Math.round(track.scrollLeft/step()));d.forEach((x,k)=>x.classList.toggle('on',k===i))},{passive:true})}
  slider($('.rv-t'),'.rc',$('.rv-d'));slider($('.ig-t'),'article',$('.ig-d'));
  // sticky add to cart
  const sk=$('#stk'),atc=$('#atc');
  if(sk&&!ED){const upd=()=>{const r=atc.getBoundingClientRect(),f=$('.ft').getBoundingClientRect(),on=r.bottom<0&&f.top>innerHeight;sk.classList.toggle('on',on);sk.setAttribute('aria-hidden',on?'false':'true')};
    addEventListener('scroll',upd,{passive:true});upd();$('.sk-b').addEventListener('click',e=>{e.preventDefault();CHECKOUT?atc.click():atc.scrollIntoView({behavior:'smooth',block:'center'})})}
  // live page: repeat the photo strip so it scrolls endlessly
  if(!ED)window.addEventListener('load',()=>{const go=()=>{const ut=$('.ug-t');$$('.ug-i',ut).forEach(e=>{const c=e.cloneNode(true);c.removeAttribute('data-jj-key');ut.appendChild(c)})};
    if(window.JJ_CONTENT&&JJ_CONTENT.ready)JJ_CONTENT.ready.then(()=>setTimeout(go,800));else go()});
})();
