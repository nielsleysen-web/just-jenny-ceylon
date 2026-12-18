#!/usr/bin/env python3
"""Bewerkpagina voor de Ear Care Drops checkout: shop.getjustjenny.com/earcare-checkout/editor/
Bron = public/checkout/ec.html in de repo jjb-profit-dashboard (zelfde opbouw, dus dezelfde tekstpaden en fotovakken).
De live checkout haalt content.json + foto's uit deze map."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/jjb-profit-dashboard/public/checkout/ec.html'
CO = 'https://checkout.getjustjenny.com'
s = open(SRC).read()
s = re.sub(r'<script src="https://js\.stripe\.com/v3/"></script>\n?', '', s)
s = re.sub(r'<script type="text/javascript">\(function\(c,l,a,r,i,t,y\).*?</script>\n?', '', s, flags=re.S)   # Clarity
body_end = s.index('<script src="/checkout/assets/checkout.js')
s = s[:body_end] + '</body>\n</html>\n'                                                                      # checkout.js + stappen + loader weg
s = s.replace('href="/checkout/assets/', f'href="{CO}/checkout/assets/').replace('src="/checkout/assets/', f'src="{CO}/checkout/assets/')
s = s.replace('<body class="ec" data-step="1">', '<body class="ec ec-edit">')
s = s.replace('<title>Checkout — Ear Care Drops — Just Jenny</title>', '<title>Ear Care Drops checkout – Edit &amp; publish</title>')
CFG = ('window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img,.ed-more";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/earcare-checkout/content.json";'
       'window.JJ_ASSET_BASE="/earcare-checkout/";window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="earcare-checkout/";'
       'window.JJ_LIVE_URL="https://checkout.getjustjenny.com/en/earcare";window.JJ_READY_SEL=".ec-why";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");')
HEAD = f'''<style>
/* alleen in de bewerker */
.ec-edit .ec-zone{{display:flex!important;align-items:center;justify-content:center;min-height:84px;border:2px dashed #8C949A;background:#F7F8F9 center/cover no-repeat;color:#5E676D;font-size:13px;font-weight:600;cursor:pointer}}
.ec-edit .ec-zone:not(.has-img):before{{content:"Nieuwe foto"}}
.ec-edit .ec-zone.has-img{{border-style:solid}}
.ec-edit .ed-more:not(.has-img):not(.show){{display:none!important}}
.ec-edit .ec-add{{display:block;margin:10px auto 0;border:1px solid #2C3A40;background:#fff;color:#2C3A40;border-radius:99px;padding:7px 16px;font:600 12.5px Montserrat,sans-serif;cursor:pointer}}
.ec-edit .ec-txt{{display:block!important;min-height:22px;border:1px dashed #C3C8CC;border-radius:8px;padding:8px}}
.ec-edit .ec-txt.ec-ph{{color:#9AA1A7;font-style:italic}}
.ec-edit .ec-stepsep{{margin:34px 0 6px;padding:8px 12px;background:#2C3A40;color:#fff;border-radius:8px;font-weight:700;font-size:13px;text-align:center}}
.ec-edit #jj-timer{{display:none!important}}
.ec-note{{max-width:500px;margin:0 auto 90px;padding:14px 16px;border:1px solid #D9DDE1;border-radius:10px;font:13px/1.6 Montserrat,sans-serif;color:#2C3A40}}
</style>
<script>{CFG}</script>
<script defer src="/apply-content.js?v=sg3"></script>
<link rel="stylesheet" href="/editor/editor.css">
<script>
/* Voorbeeldwaarden voor alles wat checkout.js live invult (prijzen, overzicht, voorwaarden): niet bewerkbaar */
document.addEventListener('DOMContentLoaded', function () {{
  var P = {{1: [60, 29.95], 2: [120, 39.95], 3: [180, 49.95]}}, f = function (n) {{ return '$' + n.toFixed(2); }};
  document.querySelectorAll('.offer').forEach(function (o) {{ var k = +o.dataset.k, p = P[k]; o.querySelector('.js-of-was').textContent = f(p[0]); o.querySelector('.js-of-price').textContent = f(p[1]);
    o.querySelector('.js-of-sub').textContent = (k > 1 ? 'Only ' + f(p[1] / k) + ' per bottle' : ''); o.querySelector('.js-of-save').textContent = 'Save ' + f(p[0] - p[1]); }});
  var slot = document.querySelector('.js-summary-slot'), tpl = document.getElementById('summary-template');
  slot.appendChild(tpl.content.cloneNode(true));
  slot.querySelector('.prod-thumb img').src = 'https://shop.getjustjenny.com/hearback-pdp/assets/ec-2.webp';
  slot.querySelector('.js-ec-qty').textContent = '2'; slot.querySelector('.js-pack-label').textContent = '2x Ear Care Drops';
  slot.querySelectorAll('.js-compare').forEach(function (e) {{ e.textContent = '$120.00'; }}); slot.querySelector('.js-price').textContent = '$39.95';
  slot.querySelector('.js-ec-save').textContent = '$80.05'; slot.querySelector('.js-total').textContent = '$39.95';
  slot.querySelectorAll('.js-renewal-amt').forEach(function (e) {{ e.textContent = '$39.95'; }});
  document.getElementById('pay-btn-text').textContent = 'Complete Order';
  document.querySelector('.sub-terms').textContent = 'By clicking “Complete Order”, you agree to our terms of service including arbitration agreement and class action waiver. You agree to charges at the listed price and frequency until canceled. Cancel anytime by emailing hello@justjennybeauty.com';
  ['.js-pack-label', '.js-price', '.qty-badge', '.cc-ph', '.ec-add', '.js-compare', '.js-ec-save', '.js-total', '.js-shipping', '.t-total .usd', '.of-p', '.js-of-sub', '.mobile-checkout-footer', '.summary-mobile', '#already-purchased', '.ec-note', '#jj-timer'].forEach(function (sel) {{
    document.querySelectorAll(sel).forEach(function (r) {{ r.classList.add('ed-fixed'); r.querySelectorAll('*').forEach(function (e) {{ e.classList.add('ed-fixed'); }}); }}); }});
  document.querySelectorAll('#country,#bill-country').forEach(function (e) {{ e.innerHTML = '<option>United States</option>'; }}); document.querySelector('#state').innerHTML = '<option>Select…</option>';
  document.getElementById('checkout-form').addEventListener('submit', function (e) {{ e.preventDefault(); }});
  // tekstvakken: voorbeeldtekst die verdwijnt zodra je typt; ongewijzigd = niet zichtbaar op de live pagina
  var PH = 'Extra tekst (klik om te typen)';
  document.querySelectorAll('.ec-txt').forEach(function (t) {{ t.textContent = PH;
    var mark = function () {{ t.classList.toggle('ec-ph', t.innerText.trim() === PH); }}; mark(); setTimeout(mark, 1500); setTimeout(mark, 4000); setTimeout(mark, 13000);
    t.addEventListener('focus', function () {{ if (t.innerText.trim() === PH) t.textContent = ''; mark(); }});
    t.addEventListener('blur', function () {{ if (!t.innerText.trim()) t.textContent = PH; mark(); }}); }});
  // meerdere foto's per vak: knop "+ Nog een foto" toont het volgende lege vak (max. 4 per plek)
  document.querySelectorAll('.ec-x').forEach(function (x) {{
    var more = [].slice.call(x.querySelectorAll('.ed-more')), btn = document.createElement('button'); btn.type = 'button'; btn.className = 'ec-add ed-fixed'; btn.textContent = '＋ Nog een foto';
    x.insertBefore(btn, x.querySelector('.ec-txt'));
    var free = function () {{ return more.filter(function (m) {{ return !m.classList.contains('show') && !m.classList.contains('has-img'); }}); }};
    var sync = function () {{ btn.style.display = free().length ? '' : 'none'; }};
    btn.addEventListener('click', function (e) {{ e.preventDefault(); var n = free()[0]; if (n) n.classList.add('show'); sync(); }});
    sync(); setInterval(sync, 1500);
  }});
  // gesleepte foto in zijn eigen verhouding tonen
  document.querySelectorAll('.ec-zone').forEach(function (z) {{ new MutationObserver(function () {{ var m = /url\\(["']?([^"')]+)/.exec(z.style.backgroundImage || ''); if (!m) return; var im = new Image(); im.onload = function () {{ z.style.aspectRatio = im.naturalWidth + '/' + im.naturalHeight; z.style.minHeight = '0'; }}; im.src = m[1]; }}).observe(z, {{ attributes: true, attributeFilter: ['style'] }}); }});
}});
</script>
<script defer src="/editor/editor.js?v=sg5"></script>
'''
s = s.replace('</head>', HEAD + '</head>', 1)
s = s.replace('      <div class="ec-s2">\n', '      <div class="ec-s2">\n', 1)
NOTE = ('<div class="ec-note"><b>Zo werkt deze bewerker</b><br>Klik op een tekst om hem te wijzigen. Sleep een foto op een gestippeld vak om hem toe te voegen: er staan 5 plekken, onder de aanbiedingen, onder de Continue-knop, bovenaan stap 2, onder de voorwaarden en helemaal onderaan. Met "＋ Nog een foto" zet je tot 4 foto’s onder elkaar op één plek. '
        'Onder elk fotovak staat een tekstvak voor extra tekst. Lege vakken zijn op de live checkout niet zichtbaar. Stap 1 en stap 2 staan hier onder elkaar; live zijn het twee aparte schermen. '
        'Bedragen (prijzen, besparing, totaal) en de kaartvelden komen uit de checkout zelf en kan je hier niet typen. De voorwaardentekst onderaan kan je wel wijzigen; de link “terms of service” blijft automatisch werken. Klik rechtsboven op Publiceren om je wijzigingen live te zetten.</div>')
s = s.replace('<footer class="ec-foot">', NOTE + '\n<footer class="ec-foot">', 1)
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'editor/index.html', 'w').write(s)
if not os.path.exists(D + 'content.json'):
    open(D + 'content.json', 'w').write('{\n "texts": [],\n "images": []\n}\n')
print('ok', len(s))
