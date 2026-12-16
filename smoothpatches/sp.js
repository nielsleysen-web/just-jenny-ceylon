/* Smooth Patches: countdown, gallery, bundles and gifts, sliders.
   In the editor (JJ_EDITOR) nothing is cloned, so every text and photo exists once. */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)], ED=!!window.JJ_EDITOR;
  // countdown to midnight
  function tick(){const n=new Date(),e=new Date(n);e.setHours(24,0,0,0);let d=Math.floor((e-n)/1000);const p=x=>String(x).padStart(2,'0');
    $('[data-cd=h]').textContent=p(Math.floor(d/3600));$('[data-cd=m]').textContent=p(Math.floor(d%3600/60));$('[data-cd=s]').textContent=p(d%60)}
  tick();setInterval(tick,1000);
  // gallery: the big photo shows the selected thumbnail
  const th=$$('.th-t li'),tr=$('.th-t'),main=$('#galMain');let cur=0,off=0;
  const sync=()=>{const b=th[cur].style.backgroundImage;if(main.style.backgroundImage!==b)main.style.backgroundImage=b};
  function show(i){cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));sync();
    const step=th[0].offsetWidth+parseFloat(getComputedStyle(tr).gap),vis=Math.max(1,Math.floor((tr.parentNode.offsetWidth+10)/step));
    if(cur<off)off=cur;if(cur>off+vis-1)off=cur-vis+1;off=Math.max(0,Math.min(off,th.length-vis));tr.style.transform='translateX('+(-off*step)+'px)'}
  th.forEach((t,i)=>t.addEventListener('click',()=>show(i)));setInterval(sync,500);
  $$('.ga.l,.ta.l').forEach(b=>b.onclick=()=>show(cur-1));$$('.ga.r,.ta.r').forEach(b=>b.onclick=()=>show(cur+1));
  // bundles unlock gifts (gift 1 and 2 from the second bundle, gift 3 with the third)
  function pick(v){$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));const cu=new URL('https://checkout.getjustjenny.com/en/smoothpatches');cu.searchParams.set('b',{1:1,2:3,3:5}[v]||3);new URLSearchParams(location.search).forEach((x,k)=>{if(k!=='b')cu.searchParams.set(k,x)});if(!ED)$('#atc').href=cu.toString();const sel=$('.bd[data-b="'+v+'"]');$('#atcNow').textContent=$('.bp b',sel).textContent.trim();$('#atcWas').textContent=$('.bp s',sel).textContent.trim();$$('.gf').forEach((g,k)=>{const lk=!ED&&v<[1,2,3][k],was=g.classList.contains('lk');g.classList.toggle('lk',lk);if(was&&!lk){g.classList.remove('pop');void g.offsetWidth;g.classList.add('pop')}})}
  $$('.bd input').forEach(i=>i.onchange=()=>pick(+i.value));pick(2);
  // ingredients label
  const md=$('#lblModal'),close=()=>{md.hidden=true;document.documentElement.style.overflow=''};
  $('.lbl').addEventListener('click',()=>{md.hidden=false;document.documentElement.style.overflow='hidden'});
  $('.md-x').onclick=close;md.addEventListener('click',e=>{if(e.target===md)close()});addEventListener('keydown',e=>{if(e.key==='Escape')close()});
  $('.md-a').onclick=e=>{e.preventDefault();close();$('#atc').scrollIntoView({behavior:'smooth',block:'center'})};
  setTimeout(()=>pick(+($('.bd.on')||{dataset:{b:2}}).dataset.b),1200);$$('.bp').forEach(e=>e.addEventListener('input',()=>pick(+$('.bd.on').dataset.b)));
  document.addEventListener('click',e=>{const m=e.target.closest('.rc-m');if(!m)return;const t=m.previousElementSibling,op=t.classList.toggle('open');m.textContent=op?'Read less':'Read more'});
  // sticky add to cart: visible once the main button has scrolled out of view, same link as the main button
  const sk=$('#stk'),atcB=$('#atc');
  if(sk&&!ED){const upd=()=>{const r=atcB.getBoundingClientRect(),f=$('.ft').getBoundingClientRect();const on=r.bottom<0&&f.top>innerHeight;sk.classList.toggle('on',on);sk.setAttribute('aria-hidden',on?'false':'true')};
    addEventListener('scroll',upd,{passive:true});upd();$('.sk-b').addEventListener('click',e=>{e.preventDefault();atcB.click()})}
  // Meta pixel: InitiateCheckout on Add To Cart (main button and sticky bar), then go to the checkout
  $('#atc').addEventListener('click',e=>{if(ED||!window.JJ_PX||!window.fbq)return;e.preventDefault();const on=$('.bd.on'),v=on?+on.dataset.b:2,val=parseFloat(($('.bp b',on)||{textContent:'0'}).textContent.replace(/[^0-9.]/g,''))||0;
    try{fbq('track','InitiateCheckout',{content_ids:[window.JJ_PID],content_type:'product',num_items:v,value:val,currency:'USD'})}catch(x){}
    const go=$('#atc').href;setTimeout(()=>{location.href=$('#atc').href||go},250)});
  // sliders
  function slider(track,item,prev,next,dots){if(!track)return;const step=()=>{const e=$(item,track);return e.offsetWidth+parseFloat(getComputedStyle(track).gap||0)};
    prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
    track.addEventListener('scroll',()=>{const i=Math.round(track.scrollLeft/step())%dots.length;dots.forEach((d,k)=>d.classList.toggle('on',k===i))},{passive:true})}
  slider($('.rv-t'),'.rc',$('.rv-n .p'),$('.rv-n .n'),$$('.rv-n i'));
  slider($('.ig-t'),'article',$('.ig-n .p'),$('.ig-n .n'),$$('.ig-n i'));
  // live page only: endless review row (a copy of the set before and after, position jumps back unnoticed) and repeated photo strip
  function clones(){const rt=$('.rv-t'),rs=$$('.rc',rt),ut=$('.ug-t'),us=$$('.ug-i',ut);
    rs.forEach(card=>{const ps=$$('.rc-b>p',card);if(!ps.length)return;const box=document.createElement('div');box.className='rc-t';ps[0].before(box);ps.forEach(p=>box.appendChild(p));
      if(box.scrollHeight<=box.clientHeight+2){box.classList.add('short');return}
      const m=document.createElement('button');m.type='button';m.className='rc-m';m.textContent='Read more';box.after(m)});
    const cp=e=>{const c=e.cloneNode(true);c.classList.add('sp-clone');c.removeAttribute('data-jj-key');return c};
    rs.forEach(e=>rt.insertBefore(cp(e),rs[0]));rs.forEach(e=>rt.appendChild(cp(e)));
    const setW=()=>(rs[0].offsetWidth+16)*rs.length;rt.style.scrollBehavior='auto';rt.scrollLeft=setW();
    let t;rt.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(()=>{const w=setW(),x=rt.scrollLeft;if(x<w*.5||x>w*1.5){const sn=rt.style.scrollSnapType;rt.style.scrollSnapType='none';rt.scrollLeft=x<w*.5?x+w:x-w;rt.style.scrollSnapType=sn}},120)},{passive:true});
    for(let k=0;k<3;k++)us.forEach(e=>ut.appendChild(cp(e)))}
  if(!ED)window.addEventListener('load',()=>{const go=()=>setTimeout(clones,1000);if(window.JJ_CONTENT&&JJ_CONTENT.ready)JJ_CONTENT.ready.then(go);else go()});
})();
