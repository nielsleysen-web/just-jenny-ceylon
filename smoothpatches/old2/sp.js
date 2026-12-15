/* Smooth Patches page behaviour: gallery, bundles, countdown, sliders, sticky bar */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  // gallery
  const th=$$('.gal-tr button'),main=$('#galMain'),tr=$('.gal-tr');let cur=0,off=0;
  function show(i){cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));main.src=$('img',th[cur]).src;
    const step=th[0].offsetWidth+parseFloat(getComputedStyle(tr).gap),vis=Math.max(1,Math.floor(tr.parentNode.offsetWidth/step)-1);
    if(cur<off)off=cur;if(cur>off+vis)off=cur-vis;tr.style.transform='translateX('+(-off*step)+'px)'}
  th.forEach((t,i)=>t.onclick=()=>show(i));$('.gal-a.l').onclick=()=>show(cur-1);$('.gal-a.r').onclick=()=>show(cur+1);
  // bundles (placeholder prices)
  const B={1:{now:39,was:59},2:{now:49,was:118}};
  function pick(v){$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));const d=B[v];
    ['atc','st'].forEach(p=>{$('#'+p+'Now').textContent='$'+d.now;$('#'+p+'Was').textContent='$'+d.was})}
  $$('.bd input').forEach(i=>i.onchange=()=>pick(i.value));
  // countdown: to the end of the week
  const end=new Date();end.setDate(end.getDate()+((7-end.getDay())%7||7));end.setHours(23,59,59,0);
  function tick(){let d=Math.max(0,Math.floor((end-new Date())/1000));const p=n=>String(n).padStart(2,'0');
    $$('[data-cd]').forEach(e=>e.textContent=Math.floor(d/86400)+'d '+p(Math.floor(d%86400/3600))+':'+p(Math.floor(d%3600/60))+':'+p(d%60))}
  tick();setInterval(tick,1000);
  // horizontal sliders
  function slider(track,prev,next,step,prog){if(!track)return;const go=d=>track.scrollBy({left:d*step(),behavior:'smooth'});
    if(prev)prev.onclick=()=>go(-1);if(next)next.onclick=()=>go(1);
    if(prog)track.addEventListener('scroll',()=>{const m=track.scrollWidth-track.clientWidth;prog(m?track.scrollLeft/m:0)},{passive:true})}
  const w=sel=>()=>{const e=$(sel);return e.offsetWidth+parseFloat(getComputedStyle(e.parentNode).gap||0)};
  slider($('.ba-t'),$('.ba-n .p'),$('.ba-n .n'),w('.ba figure'),f=>{$('.prog i').style.left=(f*88)+'%';$('.ba-n .p').style.opacity=f>0.02?1:.4});
  slider($('.rev-t'),$('.rev-a.l'),$('.rev-a.r'),w('.rev article'));
  slider($('.ing-t'),$('.ing-n .p'),$('.ing-n .n'),w('.ing article'),f=>{const d=$$('.ing-n i');d.forEach((x,k)=>x.classList.toggle('on',k===Math.round(f*(d.length-1))))});
  // timeline nodes fill as you scroll past them
  const rows=$$('.tl-r');function tl(){const m=innerHeight*.55;rows.forEach(r=>r.classList.toggle('done',r.getBoundingClientRect().top<m))}
  // sticky bar after the buy button leaves the screen; side tab can be closed
  const atc=$('.atc'),st=$('.stick');function sb(){st.classList.toggle('on',atc.getBoundingClientRect().bottom<0)}
  addEventListener('scroll',()=>{tl();sb()},{passive:true});tl();sb();
  if(innerWidth<990)$$('.ft-c').forEach(d=>d.removeAttribute('open'));
  $('.side b').onclick=e=>{e.stopPropagation();$('.side').remove()};
  $$('a[href="#top"]').forEach(a=>a.onclick=e=>{e.preventDefault();scrollTo({top:0,behavior:'smooth'})});
})();
