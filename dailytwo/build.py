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
live = src.replace('</head>', '<meta name="robots" content="noindex">\n' + LIVE + '</head>', 1)
ed = src.replace('<title>The Daily Two | Just Jenny</title>', '<title>The Daily Two – Edit &amp; publish</title>').replace('</head>', '<meta name="robots" content="noindex,nofollow">\n' + ED + '</head>', 1)
open(D + 'index.html', 'w').write(live)
open(D + 'editor/index.html', 'w').write(ed)
print('ok')
