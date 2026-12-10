# The Daily Two (Just Jenny) – productpagina + bewerkbare versie.
# Bron: dailytwo/source.html (pagina zoals aangeleverd). Draai: python3 dailytwo/build.py
# Maakt dailytwo/index.html (live) en dailytwo/editor/index.html (editor). Teksten uit de editor komen in dailytwo/content.json.
import os, json
D = os.path.dirname(os.path.abspath(__file__)) + '/'
src = open(D + 'source.html').read()
CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/dailytwo/content.json";window.JJ_ASSET_BASE="/dailytwo/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="dailytwo/";window.JJ_LIVE_URL=location.origin+"/dailytwo";window.JJ_READY_SEL=".buy";window.JJ_EDITOR=true;</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg4"></script>\n')
assert src.count('</head>') == 1
if not os.path.exists(D + 'content.json'):
    json.dump({'saved': '', 'texts': [], 'images': []}, open(D + 'content.json', 'w'), indent=1)
# Prijzen, timer, knoptekst en verzendregel worden door het script uit CFG gezet: niet bewerkbaar maken (class "countdown" = overslaan in de editor)
for _o, _n in [('<div class="tm" ', '<div class="tm countdown" '), ('<span class="bp">', '<span class="bp countdown">'), ('<button class="atc">', '<button class="atc countdown">'),
               ('<s data-gv=', '<s class="countdown" data-gv='), ('<p class="stk" id="ship">', '<p class="stk countdown" id="ship">'), ('<p id="ci" hidden>', '<p id="ci" class="countdown" hidden>'), ('<div class="ths">', '<div class="ths countdown">')]:
    assert _o in src, _o
    src = src.replace(_o, _n)
# Bewegende balk bovenaan (4 dec 2026). Trustpilot-cijfer = Just Jenny als merk, niet specifiek dit product.
_TK = ['4.8 on 928 reviews', 'Free gifts with your order', 'Discount auto-applied, no code needed', 'Discreet shipping', '90-day money-back guarantee']
_row = ''.join(f'<span class="tk-i">{t}</span><i class="tk-d" aria-hidden="true"></i>' for t in _TK)
_tick = ('<div class="tk" role="marquee" aria-label="Offers"><div class="tk-t"><div class="tk-g">' + _row + '</div><div class="tk-g" aria-hidden="true">' + _row + '</div></div></div>\n')
_css = ('<style>.tk{background:#E4D6F8;color:#3440CF;overflow:hidden;white-space:nowrap;font:700 14px/1 Figtree,Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase}'
        '.tk-t{display:flex;width:max-content;animation:tk 45s linear infinite}.tk:hover .tk-t{animation-play-state:paused}.tk-g{display:flex;align-items:center;padding:12px 0}'
        '.tk-i{padding:0 26px}.tk-d{width:7px;height:7px;border-radius:50%;background:#FF7A52;flex:none}@keyframes tk{to{transform:translateX(-50%)}}'
        '@media(max-width:767px){.tk{font-size:12px}.tk-i{padding:0 18px}.tk-g{padding:10px 0}}@media(prefers-reduced-motion:reduce){.tk-t{animation:none}.tk{overflow-x:auto}}</style>\n')
# Banner: "Opening offer" vervangen door "Save up to 60%" (4 dec 2026)
_ob = '<b>Opening offer</b><small><span class="tbd">Save up to 00%</span> + free Easy Habits guide</small>'
assert _ob in src
src = src.replace(_ob, '<b>Christmas Discount</b>', 1)
# Banner (met timer) bovenaan, bewegende balk eronder, alles op één regel (4 dec 2026)
_bs = src.index('<div class="ban">'); _be = src.index('</div></div></div>', _bs) + len('</div></div></div>')
_ban = src[_bs:_be]; src = src[:_bs] + src[_be:].lstrip('\n')
_css = _css.replace('</style>', '.ban b{white-space:nowrap}.ban>div{flex-wrap:nowrap}.ban .tm{flex-direction:row;align-items:baseline;gap:6px;padding:5px 12px;font-size:20px}.ban .tm small{display:inline;font-size:11px;margin-left:2px}@media(max-width:767px){.ban>div{justify-content:center;gap:12px}.ban b{font-size:17px}.ban .tm{font-size:16px;gap:4px;padding:4px 8px}.ban .tm small{font-size:9px}}</style>')

assert src.count('<header>') == 1
_hs = src.index('<header>'); _he = src.index('</header>', _hs) + len('</header>')
_hdr = src[_hs:_he]
# Menu- en winkelmandknop weg (4 dec 2026): alleen het logo blijft, gecentreerd
_hdr = _hdr[:_hdr.index('<button id="mn"')] + _hdr[_hdr.index('</button>') + len('</button>'):]
_hdr = _hdr[:_hdr.index('<button id="bg"')] + _hdr[_hdr.index('</button>', _hdr.index('<button id="bg"')) + len('</button>'):]
src = src[:_hs] + _ban + '\n' + _hdr + '\n' + _tick + src[_he:]
_css = _css.replace('</style>', 'header{display:flex;justify-content:center}</style>')
src = src.replace('</head>', _css + '</head>', 1)
# script verwijst naar de verwijderde knoppen
_js = "$('#mn').onclick=()=>$('#md').showModal();$('#bg').onclick=()=>$('#cd').showModal();"
assert _js in src
src = src.replace(_js, '', 1)
# Prijzen (4 dec 2026): Buy 1 $29.95 (was $60), Buy 2 $54.95 (was $120), Buy 3 $74.95 (was $180). Kortingspercentage wordt uitgerekend.
for _o, _n in [('prices:{1:39.95,2:null,3:null}', 'prices:{1:29.95,2:54.95,3:74.95}'), ('was:{1:null,2:null,3:null}', 'was:{1:60,2:120,3:180}')]:
    assert _o in src, _o
    src = src.replace(_o, _n, 1)
for _q in '123':
    _o = f'<b data-price="{_q}"></b>'
    assert _o in src
    src = src.replace(_o, f'<em class="sv" data-save="{_q}"></em>' + _o, 1)
_fill = "$$('[data-price]').forEach(e=>e.textContent=m(P[e.dataset.price]));"
assert _fill in src
src = src.replace(_fill, _fill + "$$('[data-save]').forEach(e=>{const q=e.dataset.save,w=CFG.was[q],p=P[q];e.textContent=(w&&p)?'Save '+Math.floor((1-p/w)*100)+'%':''});", 1)
src = src.replace('</head>', '<style>.bp .sv{display:block;font-style:normal;font-weight:800;font-size:13px;color:#FF7A52;letter-spacing:.02em;margin-bottom:2px}</style>\n</head>', 1)
# Cadeaus, badges en verzendregel (4 dec 2026)
def _rep(o, n, cnt=1):
    global src
    assert src.count(o) >= cnt, o
    src = src.replace(o, n, cnt)
_rep('<span class="bdg">Most popular</span>', '<span class="bdg">+1 FREE GIFT</span>')
_rep('<span class="bn">Buy 2<em>+1 FREE GIFT</em></span>', '<span class="bn">Buy 2</span>')
_rep('<span class="bc"><span class="top"><span class="bots n3">', '<span class="bc"><span class="bdg">+2 FREE GIFTS</span><span class="top"><span class="bots n3">')
_rep('<span class="bn">Buy 3<em>+2 FREE GIFTS</em></span>', '<span class="bn">Buy 3</span>')
_rep('<b>FREE Travel Box</b>', '<b>FREE Habit Tracker</b>')
_rep('<b>FREE <span class="tbd">Gift 3</span></b>', '<b>FREE Secret Gift</b>')
_rep('giftValue:{1:null,2:null}', 'giftValue:{1:9.95,2:29.95}')
_rep("$$('[data-gv]').forEach(e=>e.textContent=m(CFG.giftValue[e.dataset.gv]));", "$$('[data-gv]').forEach(e=>e.textContent=CFG.giftValue[e.dataset.gv]==null?'':m(CFG.giftValue[e.dataset.gv]));")
# fotovakjes voor de 3 cadeaus: de tekening blijft staan tot er in de editor een foto in gesleept wordt
_ui = src.index('<div class="ui">'); _ue = src.index('<p class="stk', _ui)
_box = src[_ui:_ue]
import re as _re
_n = [0]
def _wrap(m_):
    _n[0] += 1
    return '<div class="u' + (m_.group(1) or '') + '" data-u="' + m_.group(2) + '"><div class="ed-img gimg">' + m_.group(3) + '</div>'
_box = _re.sub(r'<div class="u( on)?" data-u="(\d)">(<svg.*?</svg>)', _wrap, _box)
assert _n[0] == 3
src = src[:_ui] + _box + src[_ue:]
src = src.replace('</head>', '<style>.gimg{width:72px;height:60px;display:grid;place-items:center;background:center/contain no-repeat;border-radius:8px}.gimg.has-img>svg{display:none}@media(max-width:767px){.gimg{width:58px;height:50px}}</style>\n</head>', 1)
_rep("if(CFG.shipsBy)$('#ship').textContent='In stock, ready to ship by '+CFG.shipsBy;", "$('#ship').textContent='In stock, ready to ship by '+(CFG.shipsBy||new Date().toLocaleDateString('en-US',{month:'long',day:'numeric'}));")
# Galerij: sticky op desktop binnen de hero, en elke slide een fotovak (tekening blijft tot er een foto in staat) (4 dec 2026)

# remove gallery slide 5 ("It was never about willpower") + its thumb (7 Dec)
def _block(t,start,tag):
    d=0;k=start
    import re as _r
    for m in _r.finditer(r'<(/?)'+tag+r'\b',t[start:]):
        d+= -1 if m.group(1) else 1
        if d==0: return start+m.start()+t[start+m.start():].index('>')+1
_i=src.index('<h3>It was never about willpower</h3>'); _i=src.rfind('<div class="sld',0,_i)
src=src[:_i]+src[_block(src,_i,'div'):]
_i=src.index('<button aria-label="Image 5">'); src=src[:_i]+src[_block(src,_i,'button'):]
src=src.replace('<button aria-label="Image 6">','<button aria-label="Image 5">',1)

# add 6th gallery slide (supplement facts, 7 Dec): clone last slide + thumb
_i=src.index('<div class="sld">'); 
_last=None; _k=0
while True:
    _f=src.find('<div class="sld">',_k)
    if _f<0: break
    _last=_f; _k=_f+5
_e=_block(src,_last,'div'); src=src[:_e]+src[_last:_e]+src[_e:]
_i=src.index('<button aria-label="Image 5">'); _e=_block(src,_i,'button')
src=src[:_e]+src[_i:_e].replace('Image 5','Image 6',1)+src[_e:]
_n2 = src.count('<div class="sld">')
assert _n2 == 6
src = src.replace('<div class="sld">', '<div class="sld ed-img">')
src = src.replace('</head>', '<style>@media(min-width:768px){.gal{position:sticky;top:16px}}.sld.ed-img{background:center/cover no-repeat;border-radius:20px}.sld.has-img>*{visibility:hidden}.ths button.th-img>div{visibility:hidden}.ths button.th-img{background:center/cover no-repeat}</style>\n</head>', 1)
_rep('</script></body>', ";(function(){const s=()=>{$$('.sld').forEach((e,i)=>{const b=ths[i];if(b&&e.classList.contains('has-img')){b.classList.add('th-img');b.style.backgroundImage=e.style.backgroundImage}})};s();new MutationObserver(s).observe(document.querySelector('.trk'),{attributes:true,subtree:true,attributeFilter:['class','style']})})();</script></body>")
# Betaalbadges zoals op de cayenne-pagina, en de knop: "Add To Cart · prijs doorgestreept" + garantieregel (4 dec 2026)
_ps = src.index('<div class="pay">'); _pe = src.index('</div></div>', _ps) + len('</div></div>')
_PM = [('amex', 'American Express'), ('applepay', 'Apple Pay'), ('googlepay', 'Google Pay'), ('diners', 'Diners Club'), ('discover', 'Discover'), ('mastercard', 'Mastercard'), ('paypal', 'PayPal'), ('visa', 'Visa')]
src = src[:_ps] + '<ul class="pms" aria-label="Accepted payment methods">' + ''.join(f'<li class="pyc pyc-{k}"><img src="/cayenne/assets/pay/{k}.svg" alt="{n}" loading="lazy"></li>' for k, n in _PM) + '</ul>' + src[_pe:]
_rep("$('.atc').innerHTML='Add to cart • '+m(P[b])+' <s>'+m(CFG.was[b])+'</s>';",
     "$('.atc').innerHTML='<span class=\"a1\">Add To Cart <i>&middot;</i> '+m(P[b])+(CFG.was[b]?' <s>'+m(CFG.was[b])+'</s>':'')+'</span><span class=\"a2\"><svg viewBox=\"0 0 24 24\" width=\"16\" height=\"16\" aria-hidden=\"true\"><path d=\"M12 2.5 4 5.5v6c0 5 3.4 8.6 8 10 4.6-1.4 8-5 8-10v-6z\" fill=\"currentColor\"/><path d=\"m8.6 12 2.4 2.4 4.4-4.6\" fill=\"none\" stroke=\"#3440CF\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>90 Day Money-Back Guarantee</span>';")
src = src.replace('</head>', '<style>.pms{list-style:none;margin:14px 0 0!important;padding:0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:8px}.pyc{position:relative;aspect-ratio:1.5/1;background:#fff;border:1px solid #DCDCDC;border-radius:6px;display:grid;place-items:center;overflow:hidden}.pyc img{position:absolute;inset:19% 13%;width:74%;height:62%;object-fit:contain}.pyc-amex{border-color:#2557D6;background:#2557D6}@media(max-width:767px){.pms{gap:5px}.pyc{border-radius:5px}}'
                    '.atc{padding:16px 12px 14px;line-height:1.2}.atc .a1{display:block;font-size:22px;font-weight:700}.atc .a1 i{font-style:normal;opacity:.7;margin:0 4px}.atc .a1 s{font-weight:600;opacity:.6;margin-left:6px}.atc .a2{display:flex;align-items:center;justify-content:center;gap:7px;margin-top:6px;font-size:15px;font-weight:500;opacity:.9}@media(max-width:767px){.atc .a1{font-size:19px}.atc .a2{font-size:13.5px}}</style>\n</head>', 1)
# Bundelfoto's 1-2-3 als fotovak (tekening blijft tot er een foto in staat) (4 dec 2026)
for _q in '123':
    _rep(f'<span class="bots n{_q}">', f'<span class="bots n{_q} ed-img">')
src = src.replace('</head>', '<style>.bots.ed-img{background:center/contain no-repeat;min-height:64px}.bots.has-img>*{visibility:hidden}</style>\n</head>', 1)
# Garantiekaart optie B (donker blok) + nieuwe tekst; timer 10 uur per bezoeker (4 dec 2026)
_GO = '<div class="gua "><h3><svg class="ic" width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9.5C7.500 20 4 17 4 12V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/></svg>90‑Day Money‑Back Guarantee</h3><p>Take it for 90 days. If it isn’t for you, write to us and we refund the product price. You don’t have to explain why.</p></div>'
_GN = '<div class="gua gb"><span class="gb-t">Risk-free</span><h3>90-Day Money-Back Guarantee</h3><p>If your hemorrhoids don\'t shrink, the pain doesn\'t go away, or your bathroom trips don\'t get shorter, <b>we pay you back. No questions asked.</b></p></div>'
_rep(_GO, _GN, 2)
src = src.replace('</head>', '<style>.gua.gb,.exp .gua.gb{background:#15174A;color:#fff;border-radius:16px;padding:22px 24px;position:relative;overflow:hidden}.exp .gua.gb{box-shadow:0 0 0 2px #ffffff33}.gb .gb-t{display:inline-block;background:#FFDF6B;color:#15174A;font:800 12px/1 Figtree,Arial;letter-spacing:.1em;text-transform:uppercase;padding:6px 10px;border-radius:7px;margin-bottom:12px}.gb h3{color:#fff;font-size:23px;margin-bottom:8px;display:block}.gb p{color:#D5D8F5;font-size:16px;line-height:1.5;position:relative;z-index:1}.gb p b{color:#FFDF6B}.gb:after{content:"90";position:absolute;right:-6px;bottom:-38px;font:600 140px/1 Fraunces,Georgia;color:#ffffff10}@media(max-width:767px){.gb h3{font-size:21px}}</style>\n</head>', 1)
_rep("function tick(){if(!CFG.saleEnds)return;let s=Math.max(0,(new Date(CFG.saleEnds)-Date.now())/1000|0);",
     "function tick(){let E=CFG.saleEnds?new Date(CFG.saleEnds).getTime():null;if(!E){try{E=+localStorage.getItem('jj-dt-deadline');if(!E||E<Date.now()-36e5){E=Date.now()+36e6;localStorage.setItem('jj-dt-deadline',E)}}catch(x){E=Date.now()+36e6}}let s=Math.max(0,(E-Date.now())/1000|0);")
# Benefit-icoontjes in tegeltjes (6 dec 2026): 1D bloeddruppel met pijl, 2C klok met vinkje, 3C kussen met pijl, 4A 24h-klok
_CK = '<li><svg class="ic" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><path d="M8 12.5l3 3 5.5-7"/></svg>'
_bu = src.index('<ul class="ben"'); _bue = src.index('</ul>', _bu)
_ul = src[_bu:_bue]
assert _ul.count(_CK) == 4
_SS = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
_BI = ['<path fill="currentColor" d="M12 2.8s-6 6.4-6 10.6a6 6 0 0 0 12 0C18 9.2 12 2.8 12 2.8z"/><path d="M12 9v7M9.3 13.3 12 16l2.7-2.7" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
       f'<path {_SS} d="M4 12a8 8 0 1 0 2.4-5.7"/><path {_SS} d="M4 4v4h4"/><path {_SS} d="M9 12l2 2 4-4"/>',
       f'<ellipse fill="currentColor" cx="12" cy="13" rx="8" ry="6"/><path d="M8 11.2c1.2-1.3 2.6-1.8 4-1.8" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/><path {_SS} d="M12 2.5v3M9.8 4.5 12 6.5l2.2-2"/>',
       f'<path fill="currentColor" d="M3 19c0-6 2.5-11 6-11s6 5 6 11z" opacity=".35"/><path fill="currentColor" d="M13 19c0-3.6 1.6-6.4 4-6.4s4 2.8 4 6.4z"/><path {_SS} d="M2 19.5h20"/>']
for _ic in _BI:
    _ul = _ul.replace(_CK, '<li><i class="bt"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">' + _ic + '</svg></i>', 1)
src = src[:_bu] + _ul + src[_bue:]
src = src.replace('</head>', '<style>.ben .bt{flex:none;width:44px;height:44px;border-radius:12px;background:#fff;color:#3440CF;display:grid;place-items:center;box-shadow:0 0 0 1px #D9DEFB}.ben li{gap:14px}.ben .bt svg{width:30px;height:30px}@media(max-width:767px){.ben .bt{width:40px;height:40px}.ben .bt svg{width:23px;height:23px}}</style>\n</head>', 1)
# Rondjes op galerijslide 1 (7 dec 2026)
_rep('Two small<br>capsules', 'Made in<br>the USA')
_rep('Plain box<br>delivery', 'Discreet<br>bottle +<br>shipping')
src = src.replace('</head>', '<style>.sld .rnd.r2{font-size:10.5px;line-height:1.08}@media(max-width:767px){.sld .rnd.r2{font-size:8px}}</style>\n</head>', 1)
# Productnaam (7 dec 2026)
PNAME = 'Diosmin + Hesperidin Hemorrhoids Capsules'
_rep('<title>The Daily Two | Just Jenny</title>', '<title>' + PNAME + ' | Just Jenny</title>')
_rep('>The Daily Two</p><h2>Support that starts on', '>' + PNAME + '</p><h2>Support that starts on')
_rep('<blockquote>A cream is for the moment. A routine is for the other 23 hours.</blockquote>', "<blockquote>Creams and softeners can't reach the cause. Your vein walls need to tighten and your fibers need their elasticity back.</blockquote>")

for _o,_n in [('You pick the chair before you pick the restaurant','Every bathroom visit hurts so badly, and the pain lasts for hours after.'),('You know the bathroom at every rest stop','Using almost a quarter roll of toilet paper to get clean.'),('You own more tubes than lipsticks','Blood on the toilet paper and in the toilet bowl every time you wipe.'),('You do everything right and still think about it daily','Constant itching and burning that drives you crazy.')]:
    _rep(_o,_n)

# f4 strip icons (1A, 3A, 4A)
_i=src.index('<div class="f4">'); _j=src.index('<div class="tri">',_i)
_f=src[_i:_j]
for _o,_n in [('<path d="M3 8c3-3 6 3 9 0s6-3 9 0M3 16c3-3 6 3 9 0s6-3 9 0"/>','<path d="M12 3c3 4 5.5 6.8 5.5 9.6a5.5 5.5 0 0 1-11 0C6.5 9.8 9 7 12 3z"/><path d="M12 10v6M9.5 13.5 12 16l2.5-2.5"/>'),
 ('<path d="M12 6c-2-2-5-2.500-8-2v15c3-.5 6 0 8 2 2-2 5-2.500 8-2V4c-3-.5-6 0-8 2zM12 6v15"/>','<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M10 3h4"/>'),
 ('<path d="M12 3.5c3 4 6 7.4 6 10.5a6 6 0 0 1-12 0c0-3.1 3-6.5 6-10.5z"/>','<path d="M7 3h10l-1.5 11h-7z"/><path d="M10 14h4v3h-4z"/><path d="M4 4l16 16"/>')]:
    assert _o in _f,_o; _f=_f.replace(_o,_n,1)
src=src[:_i]+_f+src[_j:]

# blue panel texts + icon 2D (from editor, 7 Dec)
_rep('<p class="ey">' + PNAME + '</p><h2>Support that starts on the inside<sup>†</sup></h2><p>One bottle, two small capsules, one glass of water. Nutrients for healthy veins and normal circulation<sup>†</sup>, with every milligram printed on the label so you can show it to your doctor.</p>',
 '<p class="ey">1,000mg Diosmin + Hesperidin Hemorrhoids Capsules</p><h2>Drains the pooled blood from within</h2><p>Our high-potency Diosmin + Hesperidin capsules tighten the vein walls so pooled blood flows back to your heart. They also restore the elasticity of the fibers around your hemorrhoids, pulling them back into place. No more pain, no more itching.</p>')
for _o,_n in [('Supports<br>circulation<sup>†</sup>','Drains Pooled Blood'),('Supports<br>vein health<sup>†</sup>','Restores Tissue Elasticity'),('Free Easy<br>Habits guide','Clean In<br>Seconds'),('No messy<br>creams','No Creams<br>No Suppositories')]:
    _rep(_o,_n)
_i=src.index('<div class="f4">'); _j=src.index('<div class="tri">',_i)
_f=src[_i:_j].replace('<path d="M12 3l8 3v6c0 5-3.5 8-8 9.5C7.500 20 4 17 4 12V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>','<path d="M7 12h1.2l1.3-3 2 6 2-6 2 6 1.3-3H17"/><path d="M2 12h3M19 12h3M4 10l-2 2 2 2M20 10l2 2-2 2"/>',1)
assert 'M7 12h1.2' in _f
src=src[:_i]+_f+src[_j:]

# promise tiles: texts + 3 new tiles (7 Dec)
for _o,_n in [('<span class="tbd">Third-party tested</span>','<span class="tbd">Medically Approved</span>'),('<span class="tbd">Non-GMO</span>','<span class="tbd">100% Natural Ingredients</span>'),('<b>No fillers or hidden blends</b>','<b>Discreet Shipping</b>')]:
    _rep(_o,_n)
_NEWPC=''.join('<div class="pc"><svg class="ic" width="34" height="34" viewBox="0 0 24 24" aria-hidden="true">'+_ic+'</svg><b>'+_t+'</b></div>' for _t,_ic in [
 ('Small Capsules','<rect x="3" y="8.5" width="18" height="7" rx="3.5" transform="rotate(-35 12 12)"/><path d="M9.9 9l4.2 6"/>'),
 ('Results in 24 Hours','<path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v4h-4"/><text x="11.5" y="15" text-anchor="middle" font-size="7.5" font-weight="700" font-family="system-ui" fill="currentColor" stroke="none">24</text>'),
 ('Made for Post-Labor Women','<circle cx="12" cy="6" r="3"/><path d="M6 21c0-5 2.5-8 6-8s6 3 6 8"/><path d="M12 15.5l-1.5-1.4a1 1 0 0 1 1.5-1.2 1 1 0 0 1 1.5 1.2z" fill="currentColor"/>')])
_k='<b>90-day guarantee</b></div>'
_rep(_k,_k+_NEWPC)
src=src.replace('</head>','<style>@media(min-width:900px){.pcs{display:flex!important;flex-wrap:wrap;justify-content:center}.pcs .pc{flex:0 0 calc((100% - 70px)/6)}}</style></head>',1)

_rep('<h2>Made to a standard you can check</h2>','<h2>Tested by third-party laboratories.<br>Recommended by gastroenterologists.</h2>')

# comparison table (7 Dec): his rows, all X on the cream side
_X='<div class="th"><svg class="ic" width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg><span class=vh>No</span></div>'
for _o,_n in [('Taken with water, nothing to apply','Works permanently'),('Nothing greasy on your clothes','No touching your hemorrhoids'),('A daily habit instead of a rescue','No burning or itching'),('No applicators, pads or wiping off','100% Natural'),('Plain, unmarked box</div><div class="th">Varies</div>','Delivered discreetly</div>'+_X),('90 days to get your money back</div><div class="th">Varies</div>','90-Day Money-Back Guarantee</div>'+_X)]:
    _rep(_o,_n)
# daily carousel: editable photos, duplicates mirror the originals
_i=src.index('<div class="mq">'); _j=src.index('</section>',_i)
_f=src[_i:_j]
_f=_f.replace('<figure class="mo"><div class="scn"','<figure class="mo"><div class="scn ed-img"').replace('<figure aria-hidden="true" class="mo"><div class="scn"','<figure aria-hidden="true" class="mo"><div class="scn mo-dup"')
assert _f.count('scn ed-img')==9 and _f.count('scn mo-dup')==9
src=src[:_i]+_f+src[_j:]
src=src.replace('</head>','<style>.scn.ed-img,.scn.mo-dup{background-size:cover!important;background-position:center!important}.scn.has-img>*{visibility:hidden}.mo:has(.scn.has-img) figcaption{color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.6)}</style></head>',1)
src=src.replace('</body>','<script>(function(){function sync(){var o=document.querySelectorAll(".mq .scn.ed-img"),d=document.querySelectorAll(".mq .scn.mo-dup");o.forEach(function(e,i){var t=d[i];if(!t)return;var h=e.classList.contains("has-img");if(t.dataset.b0===undefined)t.dataset.b0=t.style.backgroundImage;var b=h?e.style.backgroundImage:t.dataset.b0;if(t.style.backgroundImage!==b)t.style.backgroundImage=b;if(h!==t.classList.contains("has-img"))t.classList.toggle("has-img",h)})}var m=document.querySelector(".mq");if(m){new MutationObserver(sync).observe(m,{attributes:true,subtree:true,attributeFilter:["style","class"]});sync()}})()</script></body>',1)

# timeline "What to expect over time" (7 Dec, from editor)
_CK='<svg class="ic" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><path d="M8 12.5l3 3 5.5-7"/></svg>'
_TL=[('Week 1','Calming the itching &amp; burning','The blood is slowly being drained from the hemorrhoids. They stop leaking fluid, so no more itching and burning.','No more burning &amp; itching','Easier bathroom visits'),
 ('Week 2-3','The hemorrhoids pull back','The fibers around your hemorrhoids regain their elasticity and are pulled back into place.','No more bloody wipes','Clean in seconds'),
 ('Week 3-5','The vein walls get stronger','Hesperidin strengthens the vein walls so they no longer let blood through and can no longer swell. This prevents the hemorrhoids from coming back.','No more flare-ups','Stronger vein walls'),
 ('Week 6+','Lasting comfort','The pooled blood has been pushed out of the hemorrhoids and the surrounding fibers have healed. No more itching, pain or blood, and you can get fully clean again after every toilet visit.','Sit comfortably again','Confident in bed')]
_i=src.index('<ol class="tln">'); _j=src.index('</ol>',_i)
src=src[:_i]+'<ol class="tln">'+''.join(f'<li><span class="dot"></span><p class="wk">{w}</p><p class="wt"><span class="wm">{w}: </span>{t}</p><p>{b}</p><p class="wc">{_CK}{c1}</p><p class="wc">{_CK}{c2}</p></li>' for w,t,b,c1,c2 in _TL)+src[_j:]
_rep('What to expect over time<sup>†</sup></h2>','What to expect over time</h2>')

# FAQ (7 Dec)
_FQ=[("Does this actually work for hemorrhoids after giving birth? How is it different?","Yes, it's made for exactly that. Pregnancy relaxes your vein walls, and pushing during labor stretches and tears the fibers that hold your cushions in place. Creams never reach that. These capsules tighten your vein walls with 1,000 mg of diosmin and hesperidin, and rebuild the stretched fibers with centella asiatica."),
 ("How can a capsule help with something I feel on the outside?","What you feel on the outside starts on the inside: swollen veins and stretched fibers under the skin. Just Jenny's Hemorrhoid Capsules work through your bloodstream to tighten those veins and firm up those fibers. Fix the cause, and the outside follows."),
 ("I've had this since my first baby. Is it too late for me?","Never. Whether your baby is 1 or 25, the cause is the same, and it can be strengthened at any age. 67% of our customers are 40+ and have recently started using these capsules to treat their hemorrhoids."),
 ("Are there any side effects?","Just Jenny's Hemorrhoid Capsules are made from plant-based ingredients, and most women take them without any issues. Some feel a little gassy at first. This means the product is being absorbed by the stomach lining."),
 ("Can I take it with my medication, HRT, or while breastfeeding?","The capsules are made from plant-based ingredients, but if you take medication or HRT, or you're breastfeeding, check with your doctor or pharmacist first. They know your situation best."),
 ("Do I have to take it forever?","No. After 2 full bottles, your hemorrhoids should be gone. Gastroenterologists recommend taking 1 capsule a week to keep them from coming back."),
 ("What if it doesn't work for me?","If your hemorrhoids don't shrink, the pain doesn't go away, or your bathroom trips don't get shorter, we pay you back. No questions asked.")]
def _dq(q,a): return f'<details><summary>{q}<span class="pl" aria-hidden="true"></span></summary><div class="an">{a}</div></details>'
_i=src.index('<div class="fq">'); _j=src.index('</section>',_i)
src=src[:_i]+'<div class="fq"><div>'+''.join(_dq(*x) for x in _FQ[:4])+'</div><div>'+''.join(_dq(*x) for x in _FQ[4:])+'</div></div></div>'+src[_j:]

# footer links (7 Dec): only links that exist
_rep('<p><span class="tbd">support email</span></p><p><span class="tbd">phone</span></p><p><span class="tbd">legal entity, postal address</span></p>','<p><a href="mailto:hello@justjennybeauty.com">hello@justjennybeauty.com</a></p>')
_G='https://www.getjustjenny.com/pages/'
_rep('<div class="fc"><a href="#">About Us</a><a href="#">Contact Us</a><a href="#">FAQ</a><a href="#">Track My Order</a><a href="#">Manage Subscription</a><a href="#">Your Privacy Choices</a></div><div><a href="#">Terms of Service</a><a href="#">Privacy Policy</a><a href="#">Return &amp; Refund Policy</a><a href="#">Shipping Policy</a><a href="#">Payment Policy</a><a href="#">Subscription &amp; Cancellation Policy</a></div>',
 '<div class="fc"><a href="'+_G+'contact" target="_blank" rel="noopener">Contact Us</a><a href="#faq">FAQ</a></div><div><a href="'+_G+'terms-of-service" target="_blank" rel="noopener">Terms of Service</a><a href="'+_G+'privacy-policy" target="_blank" rel="noopener">Privacy Policy</a><a href="'+_G+'refund-policy" target="_blank" rel="noopener">Return &amp; Refund Policy</a></div>')

# remove footer fine print (his call, 7 Dec)
_i=src.index('<div class="fine">'); _j=src.index('</div>',_i)+6
src=src[:_i]+src[_j:]
src=src.replace('</head>','<style>@media(max-width:767px){.sld.ed-img.has-img{background-size:contain!important;background-color:#FFFAEE}}</style></head>',1)
src=src.replace('</head>','<style>.bots.ed-img.has-img{background-size:contain!important;background-position:center!important;background-repeat:no-repeat!important}</style></head>',1)

# product photos in panel (3 bottles) + comparison (1 bottle), bigger gallery (7 Dec)
_i=src.index('<div class="tri">'); _j=src.index('</div>',_i)+6
src=src[:_i]+'<div class="tri tri-ph"><img src="/dailytwo/assets/bottles3.webp" alt="Three bottles of Diosmin + Hesperidin Hemorrhoids Capsules"></div>'+src[_j:]
_i=src.index('<div class="cmp"><div class="ch">'); _k=src.index('</svg>',_i)+6
_s=src.index('<svg class="bt',_i); src=src[:_s]+'<img class="bt-ph" src="/dailytwo/assets/bottle1.webp" alt="Bottle of Diosmin + Hesperidin Hemorrhoids Capsules">'+src[_k:]
src=src.replace('</head>','<style>.tri.tri-ph{top:-26px;width:50%;right:2%}.tri-ph img{width:100%;height:auto;display:block;filter:drop-shadow(0 18px 18px #0b0d3355)}@media(max-width:899px){.tri.tri-ph{width:100%;top:auto}}.ch .bt-ph{width:96px;height:auto;filter:drop-shadow(0 10px 10px #15174a33)}@media(min-width:900px){.w.pdp{max-width:1240px;grid-template-columns:minmax(0,550fr) minmax(0,480fr)}}</style></head>',1)
src=src.replace('</head>','<style>.gimg.has-img{width:96px!important;height:90px!important;background-size:contain!important}@media(max-width:600px){.gimg.has-img{width:70px!important;height:66px!important}}</style></head>',1)
src=src.replace('</head>','<style>.ui{align-items:start!important}.u .gimg{flex:none}.u s{display:block;min-height:1.4em}.u b{min-height:2.4em;display:flex;align-items:flex-start;justify-content:center}.sv{white-space:nowrap}</style></head>',1)

# timeline fills while scrolling (8 Dec)
src=src.replace('</head>','<style>.tln li:not(:last-child):after{background:linear-gradient(90deg,#fff calc(var(--p,0)*100%),#8f97ea 0)!important}.tln .dot{transition:background .25s,transform .25s}.tln li.on .dot{background:#fff;transform:scale(1.15)}@media(max-width:899px){.tln li:not(:last-child):after{background:linear-gradient(180deg,#fff calc(var(--p,0)*100%),#8f97ea 0)!important}}</style></head>',1)
src=src.replace('</body>','<script>(function(){var l=document.querySelector(".tln");if(!l)return;var li=[].slice.call(l.children),n=li.length-1;function u(){var r=l.getBoundingClientRect(),h=innerHeight;var t=Math.max(0,Math.min(1,(h*0.8-r.top)/(r.height*0.9+h*0.2)));var x=t*n;li.forEach(function(e,i){e.style.setProperty("--p",Math.max(0,Math.min(1,x-i)));e.classList.toggle("on",x>=i-0.001)})}addEventListener("scroll",u,{passive:true});addEventListener("resize",u);u()})()</script></body>',1)

# Trustpilot rating above title (8 Dec), same as cayenne pages
_TP='<a class="rate tp"><b class="tp-w">Excellent</b><span class="tp-stars" aria-label="5 out of 5"><i>★</i><i>★</i><i>★</i><i>★</i><i>★</i></span><span class="tp-n">928 reviews on</span><span class="tp-b"><svg class="tp-logo" viewBox="0 0 24 24" aria-hidden="true"><path fill="#00B67A" d="M12 1.5l2.9 7.6 8.1.4-6.3 5.1 2.1 7.9L12 18l-6.8 4.5 2.1-7.9L1 9.5l8.1-.4z"/></svg>Trustpilot</span></a>'
assert src.count('<h1>')==1
src=src.replace('<h1>',_TP+'<h1>',1)
src=src.replace('</head>','<style>.rate.tp{display:flex;align-items:center;gap:7px;flex-wrap:nowrap;white-space:nowrap;margin:0 0 10px;font-size:14px;color:var(--i);text-decoration:none}.tp-w{font-size:16px;font-weight:700}.tp-stars{display:inline-flex;gap:2px}.tp-stars i{font-style:normal;width:21px;height:21px;display:grid;place-items:center;background:#00B67A;color:#fff;font-size:14px;line-height:1}.tp-b{display:inline-flex;align-items:center;gap:3px;font-weight:700;font-size:15px}.tp-logo{width:18px;height:18px}@media(max-width:600px){.rate.tp{gap:5px;font-size:12.5px}.tp-w{font-size:14px}.tp-stars i{width:18px;height:18px;font-size:12px}.tp-b{font-size:13.5px}}</style></head>',1)
src=src.replace('</head>','<style>.mq{animation:mq 70s linear infinite!important}.stp:hover .mq{animation-play-state:running!important}.stp{overflow:hidden}</style></head>',1)
src=src.replace('<figcaption>Garden table</figcaption>','<figcaption>Two a day</figcaption>')

# Add To Cart -> checkout (8 Dec): radio 1/2/3 -> ?b=1/3/5, keep UTM/fbclid
src=src.replace("$('.atc').onclick=()=>{$('#ce').hidden=true;$('#ci').hidden=false;$('#cd').showModal()};","$('.atc').onclick=()=>{const v=$('[name=b]:checked').value,u=new URL('https://checkout.getjustjenny.com/en/hemorrhoids');u.searchParams.set('b',{1:1,2:3,3:5}[v]||3);new URLSearchParams(location.search).forEach((x,k)=>{if(k!=='b')u.searchParams.set(k,x)});const a=document.createElement('a');a.href=u.toString();a.style.display='none';document.body.appendChild(a);a.click()};",1)
assert "checkout.getjustjenny.com/en/hemorrhoids" in src

# gift badge under "Buy 2/3" (8 Dec) + Christmas gifts label
import re as _re3
for _q,_t in [('2','+1 FREE GIFT'),('3','+2 FREE GIFTS')]:
    _b='<span class="bdg">'+_t+'</span>'; assert _b in src
    src=src.replace(_b,'',1)
    _k='<span class="bn">Buy '+_q+'</span>'; assert _k in src
    src=src.replace(_k,_k+'<span class="bdg bdg-in">'+_t+'</span>',1)
src=src.replace('</head>','<style>.bdg.bdg-in{position:static;transform:none;display:inline-block;margin:4px 0 2px;font-size:11.5px;padding:3px 8px}.bt2{display:flex;flex-direction:column;align-items:flex-end}.bt2 .bp{margin-top:6px}@media(max-width:899px){.top{height:auto!important;align-content:start;gap:6px!important}.bt2{display:flex!important;flex-direction:column;align-items:center;gap:0}.bn{order:0!important;min-height:0!important;margin-top:2px}.bdg.bdg-in{margin:6px 0 0!important}.bt2 .bp{margin-top:6px!important}.bc{padding:10px 6px!important}.bots{height:72px!important}}</style></head>',1)
src=src.replace('Opening gifts unlocked','Christmas gifts unlocked')
src=src.replace('</head>','<style>main>section:nth-of-type(1) h2 b{color:var(--y);font-weight:inherit}</style></head>',1)

# stage photos (8 Dec) + bigger captionless daily cards + promise headline
_i=src.index('<div class="sgs">'); _j=src.index('</section>',_i)
_f=src[_i:_j]; assert _f.count('<div class="sg"><div class="scn"')==3
src=src[:_i]+_f.replace('<div class="sg"><div class="scn"','<div class="sg"><div class="scn ed-img sg-ph"')+src[_j:]
src=src.replace('</head>','<style>.scn.sg-ph.has-img{background-size:cover!important;background-position:center 20%!important}.scn.sg-ph.has-img>*{visibility:hidden}.mo figcaption{display:none!important}.mo{width:220px!important;height:290px!important}@media(max-width:600px){.mo{width:170px!important;height:225px!important}}.prm h2{font-size:clamp(19px,4.6vw,34px)!important;max-width:none!important}.prm h2 br{display:block}</style></head>',1)

# fibers before/after illustration replaces surface/within visual (8 Dec)
_i=src.index('<div class="two">'); _e=_block(src,_i,'div')
src=src[:_i]+'<div class="two fib"><img src="/dailytwo/assets/fibers.webp?v=2" alt="Before: torn fibers around a swollen hemorrhoid. After: elastic fibers holding it in place." width="1024" height="1024"></div>'+src[_e:]
src=src.replace('</head>','<style>.two.fib{display:block!important;background:#fff;border-radius:22px;overflow:hidden;padding:0!important;aspect-ratio:1/1}.two.fib img{width:100%;height:100%;object-fit:cover;display:block}</style></head>',1)
src=src.replace('</head>','<style>@media(min-width:900px){.sg{grid-template-columns:1fr!important;min-height:0!important;align-content:start}.sg .scn.sg-ph{aspect-ratio:2/3;height:auto!important;min-height:0!important}.sg>div:last-child{align-self:start}}@media(max-width:899px){.sg .scn.sg-ph{aspect-ratio:2/3;height:auto!important;align-self:start}}.scn.sg-ph.has-img{background-size:cover!important;background-position:center!important}</style></head>',1)

# 8 Dec: shipping gift value $4.95, h1 smaller on mobile
assert '<s><span class="tbd">$0.00</span>' in src
src=src.replace('<s><span class="tbd">$0.00</span>','<s>$4.95',1)
src=src.replace('</head>','<style>@media(max-width:600px){h1{font-size:clamp(20px,7.6vw,34px)!important;line-height:1.12}}</style></head>',1)

# A/B-test offer (8 Dec): jjb-track (dashboard A/B Tests) + pageid; B-page overrides pageid in build_b.py
src=src.replace('</head>','<meta name="pageid" content="offer-a"><script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" async></script></head>',1)
# Meta pixel on the landing page (10 Dec): same pixel + product id scheme as the cayenne page and the checkout.
# PageView + ViewContent on load, InitiateCheckout on Add To Cart. Never in the editor (JJ_EDITOR).
_PIX = ("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
        "window.JJ_PID='10759731052810';document.addEventListener('DOMContentLoaded',function(){if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init','2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{content_ids:[JJ_PID],content_type:'product',currency:'USD'})});</script>")
src=src.replace('</head>',_PIX+'</head>',1)
_o="document.body.appendChild(a);a.click()};"
assert src.count(_o)==1
src=src.replace(_o,"document.body.appendChild(a);if(window.JJ_PX){try{fbq('track','InitiateCheckout',{content_ids:[JJ_PID],content_type:'product',num_items:(window.JJ_QTY||{1:1,2:2,3:3})[v]||1,value:CFG.prices[v]||0,currency:'USD'})}catch(e){}setTimeout(()=>a.click(),250)}else a.click()};",1)
# benefit 2 icon: soft cloud (painless), 8 Dec
_o='<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M4 12a8 8 0 1 0 2.4-5.7"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M4 4v4h4"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4"/>'
assert src.count(_o)==1
src=src.replace(_o,'<g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18h10a4 4 0 0 0 .6-8 5.5 5.5 0 0 0-10.6 1.5A3.3 3.3 0 0 0 7 18z"/></g>',1)

# remove placeholder texts from source (8 Dec)
import re as _re
src=_re.sub(r'<div class="rv"><span class="tbd">Verified review goes here</span><small>[^<]*</small></div>','',src)
src=src.replace(' <span class="tbd">Formula and full Supplement Facts go here.</span>','').replace(' <span class="tbd">Shipping time and costs to confirm.</span>','')
assert 'goes here' not in src and 'go here' not in src and 'to confirm' not in src

# promise tile icon picks (7 Dec)
import json as _js, re as _re
_pk=_js.load(open(__file__.rsplit('/',1)[0]+'/pc_icons.json'))
_i=src.index('<div class="pcs">'); _j=src.index('</section>',_i)
_f=src[_i:_j]; _n=[0]
def _sv(m):
    r='<svg class="ic" width="34" height="34" viewBox="0 0 24 24" aria-hidden="true">'+_pk[_n[0]]+'</svg>'; _n[0]+=1; return r
_f=_re.sub(r'<svg class="ic"[^>]*>.*?</svg>',_sv,_f,flags=_re.S)
assert _n[0]==9,_n
src=src[:_i]+_f+src[_j:]

# remove 3 promise tiles (7 Dec)
import re as _re2
for _t in ['FDA-registered facility','90-day guarantee','Small Capsules']:
    _n0=len(src); src=_re2.sub(r'<div class="pc"><svg class="ic"[^>]*>(?:(?!</svg>).)*</svg><b>(?:<span class="tbd">)?'+_re2.escape(_t)+r'(?:</span>)?</b></div>','',src,count=1,flags=_re2.S); assert len(src)<_n0,_t
live = src.replace('</head>', '<meta name="robots" content="noindex">\n' + LIVE + '</head>', 1)
ed = src.replace('<title>' + PNAME + ' | Just Jenny</title>', '<title>' + PNAME + ' – Edit &amp; publish</title>').replace('</head>', '<meta name="robots" content="noindex,nofollow">\n' + ED + '</head>', 1)
open(D + 'index.html', 'w').write(live)
open(D + 'editor/index.html', 'w').write(ed)
print('ok')

import subprocess as _sp, sys as _sys
_sp.run([_sys.executable, __file__.rsplit("/",1)[0]+"/build_b.py"], check=True)
_sp.run([_sys.executable, __file__.rsplit("/",1)[0]+"/build_2.py"], check=True)
