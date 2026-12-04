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
live = src.replace('</head>', '<meta name="robots" content="noindex">\n' + LIVE + '</head>', 1)
ed = src.replace('<title>The Daily Two | Just Jenny</title>', '<title>The Daily Two – Edit &amp; publish</title>').replace('</head>', '<meta name="robots" content="noindex,nofollow">\n' + ED + '</head>', 1)
open(D + 'index.html', 'w').write(live)
open(D + 'editor/index.html', 'w').write(ed)
print('ok')
