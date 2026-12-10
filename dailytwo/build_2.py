# Builds dailytwo/2/index.html (shop.getjustjenny.com/2) from offer A, with its own content file 2/content.json.
import os, shutil
D = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(D + 'index.html').read()
for o, n in [('<meta name="pageid" content="offer-a">', '<meta name="pageid" content="v2">'),
             ('window.JJ_CONTENT_URL="/dailytwo/content.json"', 'window.JJ_CONTENT_URL="/dailytwo/2/content.json"')]:
    assert o in s, o; s = s.replace(o, n, 1)
if '<meta name="robots" content="noindex">' not in s:
    s = s.replace('</head>', '<meta name="robots" content="noindex"></head>', 1)
# extra bold line under the subheadline (<b>, not p/div, so content.json nth-of-type paths stay valid)
_i = s.index('<p class="ld">'); _j = s.index('</p>', _i) + 4
s = s[:_j] + '<b class="nb" style="display:block;margin:12px 0 22px;font-weight:700;color:var(--b);font-size:1.02em;line-height:1.4">No temporary disgusting creams or awkward doctor visits</b>' + s[_j:]
# benefit icons for the 4 new benefits (10 Dec)
_G = '<g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
_ICONS = [
 _G + '<ellipse cx="8" cy="9" rx="4" ry="5"/><path d="M8 4h9c2.2 0 4 2.2 4 5s-1.8 5-4 5h-3v6H8V14"/></g><ellipse cx="8" cy="9" rx="1.3" ry="1.7" fill="currentColor"/>',
 _G + '<path d="M7 4h10a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3h-2"/><path d="M7 4a3 3 0 0 0-3 3v9a3 3 0 0 0 3 3h1"/><path d="M8 8h8M8 8c-1.2 0-1.2 2.5 0 2.5h8c1.2 0 1.2 2.5 0 2.5H8c-1.2 0-1.2 2.5 0 2.5h4v4.5"/></g>',
 _G + '<path d="M10.2 13.8 6.7 17.3a3.5 3.5 0 0 1-5-5l3.5-3.5z" transform="translate(2.5 1)"/><path d="M13.8 10.2l3.5-3.5a3.5 3.5 0 0 1 5 5l-3.5 3.5z" transform="translate(-2.5 -1)"/><path d="M12 3v2M12 19v2"/></g>',
 _G + '<path d="M20.5 12A8.5 8.5 0 1 1 18 6"/><path d="M18.5 2.5V6.5h-4"/></g><text x="12" y="15.2" text-anchor="middle" font-size="8.5" font-weight="800" font-family="Arial,sans-serif" fill="currentColor">24</text>',
]
_i = s.index('<ul class="ben">'); _j = s.index('</ul>', _i)
import json as _json
_PK = _json.load(open(D + '2/ben_icons.json'))  # picked icons (full svg) for benefits 1-3
_u = s[_i:_j]; _parts = _u.split('<i class="bt">'); assert len(_parts) == 5
for _k in range(4):
    _e = _parts[_k + 1].index('</i>')
    _svg = _PK.get(str(_k + 1), '').replace('width="44" height="44"', 'width="26" height="26" aria-hidden="true"') or '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">' + _ICONS[_k] + '</svg>'
    _parts[_k + 1] = _svg + _parts[_k + 1][_e:]
s = s[:_i] + '<i class="bt">'.join(_parts) + s[_j:]
# guarantee text (10 Dec)
s = s.replace("If your hemorrhoids don't shrink, the pain doesn't go away, or your bathroom trips don't get shorter,", "If your bathroom visits aren't painless and the itching and burning aren't gone after 90 days,")
# "why" section: constipation angle (10 Dec)
for _o, _n in [
 ("Creams and softeners can't reach the cause. Your vein walls need to tighten and your fibers need their elasticity back.", "To get rid of your bulging hemorrhoids, you need to restore the production of healthy gut bacteria in your intestines."),
 ("Every bathroom visit hurts so badly, and the pain lasts for hours after.", "You see blood every time you wipe."),
 ("Using almost a quarter roll of toilet paper to get clean.", "You feel like you can never get completely clean down there."),
 ("Blood on the toilet paper and in the toilet bowl every time you wipe.", "You have to strain very hard, which hurts even more."),
]:
    assert _o in s, _o; s = s.replace(_o, _n)
# blue panel: two-stage angle (10 Dec)
for _o, _n in [
 ('<p class="ey">1,000mg Diosmin + Hesperidin Hemorrhoids Capsules</p>', '<p class="ey">Two-Stage Release Hemorrhoids Capsules</p>'),
 ("Our high-potency Diosmin + Hesperidin capsules tighten the vein walls so pooled blood flows back to your heart. They also restore the elasticity of the fibers around your hemorrhoids, pulling them back into place. No more pain, no more itching.",
  "The first two-stage mechanism that drains the pooled blood from your hemorrhoids by contracting the vein walls, and restores the healthy gut bacteria that soften and hydrate your stool. So you don't have to strain so hard and you stop developing hemorrhoids."),
 ('Drains Pooled Blood</div>', 'Supports Healthy<br>Gut Bacteria</div>'), ('Restores Tissue Elasticity</div>', 'Supports Painless<br>Bowel Movements</div>'),
 ('Clean In<br>Seconds</div>', 'Reduces Hemorrhoid<br>Swelling</div>'), ('No Creams<br>No Suppositories</div>', 'Reduces Itching<br>&amp; Burning</div>'),
]:
    assert s.count(_o) == 1, (_o, s.count(_o)); s = s.replace(_o, _n)
# blue panel icons (picked): 2/pan_icons.json maps position -> full svg
import json as _json2, re as _re2
_PP = _json2.load(open(D + '2/pan_icons.json'))
_i = s.index('<div class="f4">'); _j = s.index('<div class="tri', _i)
_f = s[_i:_j]; _m = list(_re2.finditer(r'<svg class="ic".*?</svg>', _f, _re2.S)); assert len(_m) == 4
for _k in (3, 2, 1, 0):
    _v = _PP.get(str(_k + 1))
    if _v: _f = _f[:_m[_k].start()] + _v.replace('width="44" height="44"', 'width="34" height="34" aria-hidden="true" style="display:block;margin:0 auto 12px;color:var(--y)"') + _f[_m[_k].end():]
s = s[:_i] + _f + s[_j:]
# stage cards on desktop: photo left, text right (like the reference), 10 Dec
s = s.replace('</head>', '<style>@media(min-width:900px){.sg{grid-template-columns:38fr 62fr!important;min-height:330px!important;align-content:stretch!important}.sg .scn.sg-ph{aspect-ratio:auto!important;height:100%!important;min-height:330px!important}.scn.sg-ph.has-img{background-position:center 15%!important}.sg:first-child .scn.sg-ph.has-img{background-position:78% 15%!important}.sg>div:last-child{align-self:center!important;padding:26px 24px}}</style></head>', 1)
os.makedirs(D + '2', exist_ok=True)
open(D + '2/index.html', 'w').write(s)
if not os.path.exists(D + '2/content.json'):
    shutil.copy(D + 'content.json', D + '2/content.json')
print('v2 ok')
