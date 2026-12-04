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
_rep('giftValue:{1:null,2:null}', 'giftValue:{1:null,2:29.95}')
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
live = src.replace('</head>', '<meta name="robots" content="noindex">\n' + LIVE + '</head>', 1)
ed = src.replace('<title>The Daily Two | Just Jenny</title>', '<title>The Daily Two – Edit &amp; publish</title>').replace('</head>', '<meta name="robots" content="noindex,nofollow">\n' + ED + '</head>', 1)
open(D + 'index.html', 'w').write(live)
open(D + 'editor/index.html', 'w').write(ed)
print('ok')
