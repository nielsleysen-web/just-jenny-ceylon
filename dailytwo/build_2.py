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
# stage 2 photo focus on mobile too
s = s.replace('</head>', '<style>.sg:nth-child(2) .scn.sg-ph.has-img{background-position:38% 48%!important}.sg:nth-child(3) .scn.sg-ph.has-img{background-position:62% 20%!important}</style></head>', 1)
# stage cards on desktop: photo left, text right (like the reference), 10 Dec
s = s.replace('</head>', '<style>@media(min-width:900px){.sg{grid-template-columns:46fr 54fr!important;min-height:330px!important;align-content:stretch!important}.sg .scn.sg-ph{aspect-ratio:auto!important;height:100%!important;min-height:330px!important}.scn.sg-ph.has-img{background-position:center 15%!important}.sg:first-child .scn.sg-ph.has-img{background-position:48% 15%!important}.sg:nth-child(2) .scn.sg-ph.has-img{background-position:38% 48%!important}.sg:nth-child(3) .scn.sg-ph.has-img{background-position:62% 20%!important}.sg>div:last-child{align-self:center!important;padding:24px 20px}}</style></head>', 1)
# promise tile: sensitive skin (10 Dec)
_i = s.index('<b>Made for Post-Labor Women</b>'); _a = s.rindex('<svg class="ic"', 0, _i)
s = s[:_a] + '<svg class="ic" width="34" height="34" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4C13 4 7 9 6 16l-2 4"/><path d="M20 4c0 7-5 12-12 12M14 10l-6 6M10 8.5h5M16 13h-5"/></svg><b>Made for Sensitive Skin</b>' + s[_i + len('<b>Made for Post-Labor Women</b>'):]
# comparison: generic hemorrhoid cream tube (no brand)
_a = s.index('<svg class="tb"'); _b = s.index('</svg>', _a) + 6
s = s[:_a] + '<svg class="tb" viewBox="0 0 64 118" role="img" aria-label="A tube of hemorrhoid cream"><defs><linearGradient id="tbg" x1="0" x2="1"><stop offset="0" stop-color="#E2B400"/><stop offset=".3" stop-color="#FFE45C"/><stop offset=".7" stop-color="#FFD82E"/><stop offset="1" stop-color="#D9AB00"/></linearGradient></defs><path d="M5 3h54v7H5z" fill="#b9b9c2"/><path d="M9 3v7M15 3v7M21 3v7M27 3v7M33 3v7M39 3v7M45 3v7M51 3v7" stroke="#9a9aa5" stroke-width="1"/><path d="M5 10h54l-8 78H13z" fill="url(#tbg)" stroke="#C99F00" stroke-width=".8"/><path d="M7.6 36h48.8l-2.9 28H10.5z" fill="#6B3FA0"/><text x="32" y="47.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="6.2" font-weight="8" fill="#fff" letter-spacing=".2">HEMORRHOID</text><text x="32" y="58" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="8.5" font-weight="8" fill="#fff" letter-spacing=".6">CREAM</text><path d="M9.3 28h45.4" stroke="#6B3FA0" stroke-width="1.6"/><path d="M11.2 70h41.600M11.7 75h30" stroke="#B38D00" stroke-width="1.4" stroke-linecap="round"/><path d="M22 88h20v5H22z" fill="#d0d0d7"/><rect x="18" y="93" width="28" height="22" rx="3.5" fill="#f4f4f6" stroke="#b9b9c2" stroke-width=".8"/><path d="M23 95v18M28 95v18M32 95v18M36 95v18M41 95v18" stroke="#cfcfd6" stroke-width="1"/></svg>' + s[_b:]
# timeline: 3 weeks, gut angle (10 Dec)
import re as _re3
_a = s.index('<ol class="tln">'); _b = s.index('</ol>', _a) + 5
_chk = _re3.search(r'<p class="wc">(<svg.*?</svg>)', s[_a:_b], _re3.S).group(1)
_TL2 = [
 ('Week 1', 'The itching and burning ease', 'Your hemorrhoids shrink and stop leaking fluid. So the burning, itchy feeling fades.', ['Less burning and itching', 'More comfort every day']),
 ('Week 2', 'Painless bathroom visits', 'Your stool feels softer and more hydrated. You stop straining hard at every toilet visit, and the pressure on your hemorrhoids drops.', ['Less straining on the toilet', 'No more pressure on your hemorrhoids']),
 ('Week 3', 'The lumps are completely gone', "The flare-ups don't come back. You no longer feel anxious every time you have to go to the toilet. You see no more blood when you wipe, and you forget you ever had them.", ['The hemorrhoids are gone for good', 'You feel like yourself again']),
]
_ol = '<ol class="tln">' + ''.join('<li><span class="dot"></span><p class="wk">%s</p><p class="wt"><span class="wm">%s: </span>%s</p><p>%s</p>%s</li>' % (w, w, t, p, ''.join('<p class="wc">' + _chk + c + '</p>' for c in cs)) for w, t, p, cs in _TL2) + '</ol>'
s = s[:_a] + _ol + s[_b:]
s = s.replace('</head>', '<style>@media(min-width:768px){.tln{grid-template-columns:repeat(3,1fr)!important}}</style></head>', 1)
# FAQ: 7 objection questions + the 4 practical ones (10 Dec)
import re as _re4
_a = s.index('<div class="fq">'); _b = s.index('</section>', _a)
_old = _re4.findall(r'<details>.*?</details>', s[_a:_b], _re4.S); assert len(_old) == 7
_keep = _old[3:]
_NQ = [
 ("I've tried everything and it always comes back. Why would this be different?", "Creams, wipes and sitz baths only treat the skin on the outside. The swollen veins and the hard stools that cause them stay untouched, so it returns the moment you stop. The two-stage capsule works on both from within: it tightens the vein walls and restores the gut bacteria that keep your stool soft."),
 ("Creams only gave me relief for a few hours. How long does this last?", "A cream numbs the surface for 2 to 3 hours and then wears off. A capsule doesn't numb anything. It drains the pooled blood day after day, so the relief builds up instead of wearing off."),
 ("Fiber and laxatives left me bloated and crampy. Will this do the same?", "No. Fiber adds bulk and laxatives force your bowels to move, which is why they cause gas and cramps. Hesperidin feeds the bacteria you already have, so your stool softens naturally. No bloating, no cramps, no dependency."),
 ("I already took probiotics and they did nothing. Isn't this the same?", "Most probiotics are destroyed by stomach acid before they reach your gut. This formula doesn't add new bacteria. It feeds your own, right where they live, in your intestines."),
 ("Do I still need wipes, sitz baths and my cushion?", "That whole routine exists because nothing fixed the cause. Two capsules with a glass of water is the whole routine. Nothing to apply, nothing to carry in your handbag."),
 ("My doctor just told me to eat more fiber. Why did nobody explain this?", "Most advice stops at \"eat more fiber\" or \"wait until you need surgery\". Nobody explains that as you age, your gut bacteria decline, your stool hardens and you strain more. That pressure is what creates hemorrhoids. This capsule was made for exactly that cause."),
 ("I'm scared of banding or surgery. Is this an alternative?", "Many women try it first because they want to avoid one to two weeks of pain and time off work. There's no procedure and no recovery, and you have 90 days to see if it works for you, or your money back."),
]
_new = ['<details><summary>%s<span class="pl" aria-hidden="true"></span></summary><div class="an">%s</div></details>' % x for x in _NQ]  # old questions removed on request
s = s[:_a] + '<div class="fq"><div>' + ''.join(_new[:4]) + '</div><div>' + ''.join(_new[4:]) + '</div></div></div>' + s[_b:]
# why section image: gut before/after (10 Dec)
_a = s.index('<div class="two fib"><img'); _b = s.index('>', s.index('<img', _a)) + 1
s = s[:_a] + '<div class="two fib"><video src="/dailytwo/assets/gut-mechanism-2.mp4" poster="/dailytwo/assets/gut-mechanism-poster.webp" autoplay muted loop playsinline preload="metadata" width="720" height="720" aria-label="Animation: straining, dry stool in the intestine and a swollen hemorrhoid" style="display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:inherit"></video>' + s[_b:]  # video replaces the gut before/after image (10 Dec)
os.makedirs(D + '2', exist_ok=True)
open(D + '2/index.html', 'w').write(s)
if not os.path.exists(D + '2/content.json'):
    shutil.copy(D + 'content.json', D + '2/content.json')
print('v2 ok')
