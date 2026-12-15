/* Smooth Patches: countdown, gallery, bundles and gifts, sliders */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  // countdown to midnight
  function tick(){const n=new Date(),e=new Date(n);e.setHours(24,0,0,0);let d=Math.floor((e-n)/1000);const p=x=>String(x).padStart(2,'0');
    $('[data-cd=h]').textContent=p(Math.floor(d/3600));$('[data-cd=m]').textContent=p(Math.floor(d%3600/60));$('[data-cd=s]').textContent=p(d%60)}
  tick();setInterval(tick,1000);
  // gallery
  const th=$$('.th-t li'),tr=$('.th-t'),main=$('#galMain');let cur=0,off=0;
  function show(i){cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));main.src=$('img',th[cur]).src;
    const step=th[0].offsetWidth+parseFloat(getComputedStyle(tr).gap),vis=Math.max(1,Math.floor((tr.parentNode.offsetWidth+10)/step));
    if(cur<off)off=cur;if(cur>off+vis-1)off=cur-vis+1;off=Math.max(0,Math.min(off,th.length-vis));tr.style.transform='translateX('+(-off*step)+'px)'}
  th.forEach((t,i)=>t.onclick=()=>show(i));
  $$('.ga.l,.ta.l').forEach(b=>b.onclick=()=>show(cur-1));$$('.ga.r,.ta.r').forEach(b=>b.onclick=()=>show(cur+1));
  // bundles unlock gifts
  function pick(v){$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));let n=0;
    $$('.gf').forEach((g,k)=>{const need=[2,2,3][k],lk=v<need;g.classList.toggle('lk',lk);const t=$('.gn',g);if(!t.dataset.n)t.dataset.n=t.textContent;if(!t.dataset.o)t.dataset.o=k==2?t.dataset.n:t.textContent;t.textContent=lk?'Locked':(k==2?t.dataset.n:t.dataset.o)})}
  $$('.gf .gn').forEach((t,k)=>{t.dataset.o=k==2?t.dataset.n:t.textContent});
  $$('.bd input').forEach(i=>i.onchange=()=>pick(+i.value));pick(2);
  // sliders
  function slider(track,item,prev,next,dots){if(!track)return;const step=()=>{const e=$(item,track);return e.offsetWidth+parseFloat(getComputedStyle(track).gap||0)};
    prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
    track.addEventListener('scroll',()=>{const i=Math.round(track.scrollLeft/step())%dots.length;dots.forEach((d,k)=>d.classList.toggle('on',k===i))},{passive:true})}
  slider($('.rv-t'),'.rc',$('.rv-n .p'),$('.rv-n .n'),$$('.rv-n i'));
  slider($('.ig-t'),'article',$('.ig-n .p'),$('.ig-n .n'),$$('.ig-n i'));
  const rt=$('.rv-t');rt.scrollLeft=($('.rc',rt).offsetWidth+16)*3;
})();
