# Builds dailytwo/2/index.html (shop.getjustjenny.com/2) from offer A, with its own content file 2/content.json.
import os, shutil
D = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(D + 'index.html').read()
for o, n in [('<meta name="pageid" content="offer-a">', '<meta name="pageid" content="v2">'),
             ('window.JJ_CONTENT_URL="/dailytwo/content.json"', 'window.JJ_CONTENT_URL="/dailytwo/2/content.json"')]:
    assert o in s, o; s = s.replace(o, n, 1)
if '<meta name="robots" content="noindex">' not in s:
    s = s.replace('</head>', '<meta name="robots" content="noindex"></head>', 1)
# extra bold line under the subheadline (div, not p, so content.json p:nth-of-type paths stay valid)
_i = s.index('<p class="ld">'); _j = s.index('</p>', _i) + 4
s = s[:_j] + '<div class="nb" style="margin:12px 0 22px;font-weight:700;color:var(--b);font-size:1.02em;line-height:1.4">No temporary disgusting creams or awkward doctor visits</div>' + s[_j:]
# benefit icons for the 4 new benefits (10 Dec)
_G = '<g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
_ICONS = [
 _G + '<path d="M6 3h5v7H6zM4 10h13a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM8 15l-1 6h7l-1-6"/><path d="M15.5 5.5l1.7 1.7 3.3-3.3"/></g>',
 _G + '<rect x="5" y="7" width="14" height="10" rx="5"/><path d="M5 12H2.5M19 12h2.5M8 7V4.5M16 17v2.5M12 7V5M12 17v2"/></g><circle cx="9.5" cy="12" r="1.2" fill="currentColor"/><circle cx="14.5" cy="11" r="1" fill="currentColor"/>',
 _G + '<path d="M10.2 13.8 6.7 17.3a3.5 3.5 0 0 1-5-5l3.5-3.5z" transform="translate(2.5 1)"/><path d="M13.8 10.2l3.5-3.5a3.5 3.5 0 0 1 5 5l-3.5 3.5z" transform="translate(-2.5 -1)"/><path d="M12 3v2M12 19v2"/></g>',
 _G + '<path d="M12 21c-3.9 0-6.5-2.6-6.5-6 0-4 3.3-6 4.5-11 2.6 2.300 3.4 4.500 3.400 6.300 1-.900 1.500-2.100 1.600-3.300 2 1.800 3.500 4.600 3.500 8 0 3.400-2.600 6-6.500 6z"/><path d="M3 3l18 18"/></g>',
]
_i = s.index('<ul class="ben">'); _j = s.index('</ul>', _i)
_u = s[_i:_j]; _parts = _u.split('<i class="bt">'); assert len(_parts) == 5
for _k in range(4):
    _e = _parts[_k + 1].index('</i>')
    _parts[_k + 1] = '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">' + _ICONS[_k] + '</svg>' + _parts[_k + 1][_e:]
s = s[:_i] + '<i class="bt">'.join(_parts) + s[_j:]
os.makedirs(D + '2', exist_ok=True)
open(D + '2/index.html', 'w').write(s)
if not os.path.exists(D + '2/content.json'):
    shutil.copy(D + 'content.json', D + '2/content.json')
print('v2 ok')
