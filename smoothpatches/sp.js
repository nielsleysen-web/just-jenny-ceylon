/* Smooth Patches page behaviour: countdown, gallery, bundles, video row */
(function(){
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  // countdown to local midnight
  function tick(){const n=new Date(),e=new Date(n);e.setHours(24,0,0,0);let d=Math.max(0,Math.floor((e-n)/1000));
    const h=String(Math.floor(d/3600)).padStart(2,'0'),m=String(Math.floor(d%3600/60)).padStart(2,'0'),s=String(d%60).padStart(2,'0');
    $$('[data-cd]').forEach(c=>{$('[data-h]',c).textContent=h;$('[data-m]',c).textContent=m;$('[data-s]',c).textContent=s});
    $$('[data-cdt]').forEach(c=>c.textContent=h+':'+m+':'+s)}
  tick();setInterval(tick,1000);
  // delivery window: +5 to +7 days
  const f=d=>d.toLocaleDateString('en-US',{month:'short',day:'numeric'}),a=new Date(),b=new Date();a.setDate(a.getDate()+5);b.setDate(b.getDate()+7);
  $$('[data-dlv]').forEach(e=>e.textContent=f(a)+' - '+f(b));
  // gallery
  const th=$$('.gal-track button'),main=$('#galMain'),track=$('.gal-track');let cur=0,off=0;
  function show(i){cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));main.src=$('img',th[cur]).src;
    const desk=matchMedia('(min-width:1025px)').matches,step=desk?106.4:55,vis=desk?3:4;
    if(cur<off)off=cur;if(cur>off+vis)off=cur-vis;track.style.transform=desk?'translateY('+(-off*step)+'px)':'translateX('+(-off*step)+'px)'}
  th.forEach((t,i)=>t.onclick=()=>show(i));$('.gal-ar.up').onclick=()=>show(cur-1);$('.gal-ar.dn').onclick=()=>show(cur+1);
  // bundles (placeholder prices)
  const B={1:{qty:'×1',sub:'Buy 1 · 4 patches',now:30,was:60,img:'b1'},2:{qty:'×3',sub:'Buy 2 + Get 1 FREE · 12 patches',now:60,was:120,img:'b2'},3:{qty:'×6',sub:'Buy 3 + Get 3 FREE · 24 patches',now:90,was:180,img:'b3'}},GIFTS=41;
  function pick(v){const d=B[v];$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));
    $('#boxQty').textContent=d.qty;$('#boxSub').textContent=d.sub;$('#boxNow').textContent='$'+d.now;$('#boxWas').textContent='$'+d.was;$('#boxImg').src='/smoothpatches/assets/'+d.img+'.webp';
    $('#totNow').textContent='$'+d.now;$('#totWas').textContent='$'+(d.was+GIFTS);$('#totSave').textContent='You save $'+(d.was+GIFTS-d.now);
    $('#atcNow').textContent='$'+d.now;$('#atcWas').textContent='$'+d.was}
  $$('.bd input').forEach(i=>i.onchange=()=>pick(i.value));
  // video row arrows
  const vt=$('.vids-t');$('.vn.l').onclick=()=>vt.scrollBy({left:-238,behavior:'smooth'});$('.vn.r').onclick=()=>vt.scrollBy({left:238,behavior:'smooth'});
})();
