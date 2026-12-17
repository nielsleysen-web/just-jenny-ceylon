/* Glutathione Strips (GLOV layout): gallery, batch dates, bundles, review rotator, sliders, sticky add to cart. */
(function(){
  const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],ED=!!window.JJ_EDITOR;
  // gallery
  // hide hero slots that still hold a placeholder (only on the live page)
  if(!ED){const hide=()=>$$('.th li').forEach((t,k)=>t.classList.toggle('ph-hide',k>0&&/\/assets\/g-\d+\.webp/.test(t.style.backgroundImage)));
    hide();let hn=0;const hi=setInterval(()=>{hide();if(++hn>16)clearInterval(hi)},300)}
  let th=$$('.th li'),main=$('#galMain');let cur=0;
  const sync=()=>{const b=th[cur].style.backgroundImage;if(main.style.backgroundImage!==b)main.style.backgroundImage=b};
  function show(i){const vis=th.filter(t=>!t.classList.contains('ph-hide'));if(vis.length&&th[(i+th.length)%th.length].classList.contains('ph-hide')){const d=i>cur?1:-1;let k=i;for(let n=0;n<th.length;n++){k=(k+d+th.length)%th.length;if(!th[k].classList.contains('ph-hide'))break}i=k}cur=(i+th.length)%th.length;th.forEach((t,k)=>t.classList.toggle('on',k===cur));sync();const ul=$('.th'),t0=th[cur];if(ul&&t0)ul.scrollTo({left:t0.offsetLeft-ul.offsetLeft-(ul.clientWidth-t0.offsetWidth)/2,behavior:'smooth'})}
  th.forEach((t,i)=>t.addEventListener('click',()=>show(i)));setInterval(sync,500);
  $('.ga.l').onclick=()=>show(cur-1);$('.ga.r').onclick=()=>show(cur+1);
  // batch dates relative to today ("December 17th")
  const ord=n=>n+(n%10==1&&n!=11?'st':n%10==2&&n!=12?'nd':n%10==3&&n!=13?'rd':'th');
  // batch dates: 2 weeks ago, today, 11 days from now (set again after saved texts load, so they always stay current)
  const dates=()=>$$('.bt-d').forEach(e=>{const d=new Date();d.setDate(d.getDate()+(+e.dataset.d));e.textContent=d.toLocaleDateString('en-US',{month:'long'})+' '+ord(d.getDate())});
  dates();if(window.JJ_CONTENT&&JJ_CONTENT.ready)JJ_CONTENT.ready.then(()=>setTimeout(dates,50));
  // currency per country: ?cc=GB to test, otherwise the jj_cc cookie the server sets from the visitor's country
  const CUR={US:'$',GB:'£',UK:'£',AU:'A$',NZ:'NZ$',CA:'C$'};
  const cc=((new URLSearchParams(location.search).get('cc'))||(document.cookie.match(/(?:^|; )jj_cc=([A-Z]{2})/)||[])[1]||'US').toUpperCase();
  const sym=CUR[cc]||'$';window.JJ_CC=CUR[cc]?(cc==='UK'?'GB':cc):'US';
  const money=()=>$$('.cur[data-p]').forEach(e=>{e.textContent=sym+e.dataset.p});
  money();if(window.JJ_CONTENT&&JJ_CONTENT.ready)JJ_CONTENT.ready.then(()=>setTimeout(()=>{money();const o=$('.bd.on');if(o)pick(+o.dataset.b)},50));
  // bundles (checkout link is set here once the glutathione checkout exists)
  const CHECKOUT=window.GL_CHECKOUT||'';
  function pick(v){$$('.bd').forEach(l=>l.classList.toggle('on',l.dataset.b==v));
    const sel=$('.bd[data-b="'+v+'"]');if(sel){$('#atcNow').textContent=$('.bp',sel).textContent;$('#atcWas').textContent=$('s',sel).textContent}
    if(!ED&&CHECKOUT){const cu=new URL(CHECKOUT);cu.searchParams.set('b',{1:1,2:3,3:5}[v]);new URLSearchParams(location.search).forEach((x,k)=>{if(k!=='b')cu.searchParams.set(k,x)});const cm={GB:'gbp',AU:'aud',NZ:'nzd',CA:'cad'}[window.JJ_CC];if(cm)cu.searchParams.set('cur',cm);cu.searchParams.delete('cc');$('#atc').href=cu.toString()}}
  $$('.bd input').forEach(i=>i.onchange=()=>pick(+i.value));pick(2);
  if(!CHECKOUT)$('#atc').addEventListener('click',e=>e.preventDefault());
  // quote rotator under the button
  // quote slider under the button: 3 reviews, slides one by one, moves on by itself every 5 s (pauses on hover)
  const qs=$$('.qr-s'),qt=$('.qr-tr');let q=0;const qg=i=>{q=(i+qs.length)%qs.length;qt.style.transform='translateX('+(-100*q)+'%)'};
  $('.qa.l').onclick=()=>{qg(q-1);qr0()};$('.qa.r').onclick=()=>{qg(q+1);qr0()};
  let qti=null,qh=false;const qr0=()=>{if(ED)return;clearInterval(qti);qti=setInterval(()=>{if(!qh)qg(q+1)},5000)};qr0();
  $('.qr').addEventListener('mouseenter',()=>qh=true);$('.qr').addEventListener('mouseleave',()=>qh=false);
  let qx=null;qt.addEventListener('touchstart',e=>qx=e.touches[0].clientX,{passive:true});qt.addEventListener('touchend',e=>{if(qx==null)return;const d=e.changedTouches[0].clientX-qx;if(Math.abs(d)>40){qg(q+(d<0?1:-1));qr0()}qx=null});
  // sliders with arrows
  function slider(track,item,p,n){if(!track)return;const step=()=>{const e=$(item,track);return e.offsetWidth+parseFloat(getComputedStyle(track).gap||0)};
    p.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});n.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'})}
  slider($('.hw-t'),'.hw-c',$('.hw .hn.l'),$('.hw .hn.r'));slider($('.rv-t'),'article',$('.rv .hn.l'),$('.rv .hn.r'));
  // reviews popup (opens from the rating line under the headline)
  const rm=$('#rvModal');
  if(rm){const heroSrc=()=>{const t=$('.th li');const m=t&&/url\(["']?([^"')]+)/.exec(t.style.backgroundImage);return m?m[1]:''};
    const prep=()=>{const src=heroSrc();if(src)$$('.rm-pi',rm).forEach(i=>{if(i.getAttribute('src')!==src)i.src=src});
      if(!ED)$$('.rm-i',rm).forEach(e=>e.classList.toggle('ph-hide',/rvt-ph\.webp/.test(e.style.backgroundImage)))};
    const open=()=>{prep();rm.classList.add('on');document.body.classList.add('rm-lock');$('.rm-x',rm).focus()},close=()=>{rm.classList.remove('on');document.body.classList.remove('rm-lock')};
    $('.rm-x',rm).addEventListener('click',close);rm.addEventListener('click',e=>{if(e.target===rm)close()});addEventListener('keydown',e=>{if(e.key==='Escape'&&rm.classList.contains('on'))close()});
    if(!ED)$('#rvOpen').addEventListener('click',open);
    else{const btn=document.createElement('button');btn.type='button';btn.className='rm-edb';btn.textContent='★ Reviews-popup bewerken';btn.onclick=()=>rm.classList.contains('on')?close():open();document.body.appendChild(btn)}}
  // sticky bar thumbnail = first hero photo
  setTimeout(()=>{const t=$('.th li'),m=t&&/url\(["']?([^"')]+)/.exec(t.style.backgroundImage),si=$('.sk-p img');if(m&&si)si.src=m[1]},1500);
  // sticky add to cart
  const sk=$('#stk'),atc=$('#atc');
  if(sk&&!ED){const upd=()=>{const r=atc.getBoundingClientRect(),f=$('.ft').getBoundingClientRect(),on=r.bottom<0&&f.top>innerHeight;sk.classList.toggle('on',on);sk.setAttribute('aria-hidden',on?'false':'true')};
    addEventListener('scroll',upd,{passive:true});upd();$('.sk-b').addEventListener('click',e=>{e.preventDefault();CHECKOUT?atc.click():atc.scrollIntoView({behavior:'smooth',block:'center'})})}
})();
