# HearBack salespagina — 3 moderne designvoorstellen (A/B/C), zelfde structuur & tekst als Niels' PDF (desktop + mobiel).
# Gefabriceerde ratings / arts / reviews staan als [placeholder].
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/hearback-pdp/assets/'
V = 29

def svg(p, w=26):
    return f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I = {
 'clock': svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'shield': svg('<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/>'),
 'badge': svg('<path d="M12 2l2.4 2 3.1-.3.9 3 2.6 1.8-1.2 2.9 1.2 2.9-2.6 1.8-.9 3-3.1-.3L12 22l-2.4-2-3.1.3-.9-3L3 15.5l1.2-2.9L3 9.7l2.6-1.8.9-3 3.1.3z"/><path d="M8.5 12l2.3 2.3 4.7-4.6"/>'),
 'heart': svg('<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/><path d="M12 10.5v4M10 12.5h4"/>'),
 'drop': svg('<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/><circle cx="10" cy="14" r="1"/><circle cx="14" cy="12" r="1"/><circle cx="12.5" cy="16.5" r="1"/>'),
 'leaf': svg('<path d="M5 19c8 0 14-5 14-14-8 0-14 5-14 14z"/><path d="M5 19l7-7"/>'),
 'flask': svg('<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3"/><path d="M7.5 15h9"/>'),
 'award': svg('<circle cx="12" cy="9" r="6"/><path d="M9 14.5L7.5 21 12 19l4.5 2-1.5-6.5"/><path d="M9.5 9l1.8 1.8L14.7 7.5"/>'),
 'sparkle': svg('<path d="M12 4l1.5 4.5L18 10l-4.5 1.5L12 16l-1.5-4.5L6 10l4.5-1.5z"/><path d="M4 20h16"/>'),
 'dropcheck': svg('<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/><path d="M9.5 14l2 2 3.5-3.5"/>'),
 'no': svg('<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>', 24),
 'check': svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 16),
 'chev': svg('<path d="M6 9l6 6 6-6"/>', 18),
}
def img(name, cls='', alt=''):
    return f'<div class="ed-img {cls}" role="img" aria-label="{alt}" style="background-image:url({A}{name}.webp?v={V})"></div>'
CHECKOUT = 'https://checkout.getjustjenny.com/en/earcare'
CTA = f'<a class="btn" href="{CHECKOUT}">GET 50% OFF TODAY</a>'
PAY = '<div class="pay"><span class="pp">PayPal</span><span class="vi">VISA</span><span class="mc"><i></i><i></i></span><span class="ax">AMEX</span></div>'

I['tvoff'] = svg('<rect x="3" y="5.5" width="18" height="11.5" rx="2"/><path d="M8.5 20.5h7M4 3.5l16 17"/>')
I['earshield'] = svg('<path d="M12 2.5l8 3v6c0 4.6-3.4 8.4-8 9.2-4.6-.8-8-4.6-8-9.2v-6z"/><path d="M9.7 10.3a2.6 2.6 0 1 1 4.8 1.4c-.5.7-1 1.1-1 2a1.5 1.5 0 0 1-2.7.8"/>')
I['chat'] = svg('<path d="M4 4.5h9.5A1.5 1.5 0 0 1 15 6v5a1.5 1.5 0 0 1-1.5 1.5H8.5l-3 2.5v-2.5H4A1.5 1.5 0 0 1 2.5 11V6A1.5 1.5 0 0 1 4 4.5z"/><path d="M18 9.5h2a1.5 1.5 0 0 1 1.5 1.5v4.500a1.5 1.5 0 0 1-1.5 1.5h-1v2.300L16.200 17H12"/>')
I['h24'] = svg('<path d="M20.5 12a8.500 8.500 0 1 1-2.600-6.100"/><path d="M18.600 2.600v3.500h-3.500"/><text x="12" y="15" font-size="7.5" font-weight="700" font-family="Arial,sans-serif" text-anchor="middle" fill="currentColor" stroke="none">24</text>')
bullets = [('tvoff','Never sleep with the TV on again'),('earshield','Protects the eardrum from worsening'),('chat','Feel present in conversations again'),('h24','Noticeable difference within 24 hours!')]
nos = ['No chemicals','No preservatives','Lanolin-free','Without petrochemicals','Without steroids','Fragrance-free/scent-free','Paraben-free','No Perfume']
_SL = '<circle cx="12" cy="12" r="10.2"/><path d="M4.8 4.8l14.4 14.4"/>'
NO_IC = {
 'No chemicals': '<path d="M10 6.5h4M10.6 6.5v3.4l-3.3 5.9a1.3 1.3 0 0 0 1.1 1.9h7.2a1.3 1.3 0 0 0 1.1-1.9l-3.3-5.9V6.5"/>',
 'No preservatives': '<rect x="8" y="9" width="8" height="8.5" rx="1.4"/><path d="M8.6 9V7.2h6.8V9M10.5 12.5h3"/>',
 'Lanolin-free': '<path d="M8.2 15.5a2.3 2.3 0 0 1-.6-4.4 2.6 2.6 0 0 1 4.4-2.6 2.6 2.6 0 0 1 4.4 2.6 2.3 2.3 0 0 1-.6 4.4z"/><path d="M10 15.5v2M14 15.5v2"/>',
 'Without petrochemicals': '<path d="M12 6.2s4 4.3 4 7.2a4 4 0 0 1-8 0c0-2.9 4-7.2 4-7.2z"/><path d="M10.4 14a1.7 1.7 0 0 0 1.6 1.4"/>',
 'Without steroids': '<path d="M15.6 7.2l1.6 1.6M16.4 8l-6.8 6.8-1.8.4.4-1.8L15 6.6M11 9.8l1.2 1.2M9.6 11.2l1.2 1.2M7.8 16.2l-1.2 1.2"/>',
 'Fragrance-free/scent-free': '<rect x="9" y="10.5" width="6" height="7" rx="1.3"/><path d="M10.5 10.5V9h3v1.5M12 9V7.4M14.3 7.2h1.4M14.6 5.9l1 .6M14.6 8.5l1-.6"/>',
 'Paraben-free': '<path d="M10.2 17V8h2.6a2.4 2.4 0 0 1 0 4.8h-2.6"/>',
 'No Perfume': '<rect x="9" y="11" width="6.5" height="6.5" rx="1.4"/><path d="M10.8 11V9.2h2.9V11M11.6 9.2V7.6h1.3M8.8 7.4h.01M7.6 8.6h.01M7.6 6.2h.01"/>',
}
def noicon(t):
    return f'<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{NO_IC[t]}{_SL}</svg>'
faq = ['Does it really work for tinnitus?','How quickly do I notice results?','Is it safe?','Are there any side effects?',"Does it work even if I've had tinnitus for several years?",'Can I use it in conjunction with my current treatment?','Can it come back if I stop using it?',"What if it doesn't work for me?"]
ings = [('ing1','Astragalus','Cellular repair in the ears'),('ing2','Glycerine','Sound transmission'),('ing3','Norwegian Angelica','Relaxation of the eardrum'),('ing4','Safflower','Blood circulation in the ears'),('ing5','Chamomile','Anti-inflammatory'),('ing6','Vitamin E','Antioxidant protection')]
# (key, label, title, total, was, save, per, badge, img)
bundles = [('5','DISCOUNT','5x Ear Care Drops™','€59.95','€300.00','€240.05','€11.99','b5'),
           ('3','BEST SELLER','3x Ear Care Drops™','€49.95','€180.00','€130.05','€16.65','b3'),
           ('2','DISCOUNT','2x Ear Care Drops™','€39.95','€120.00','€80.05','€19.97','b2'),
           ('1','DISCOUNT','1x Ear Care Drops™','€29.95','€60.00','€30.05','€29.95','b1')]
STARS = '<span class="tp">' + ''.join('<i>★</i>' for _ in range(5)) + '</span>'

def review(n):
    return (f'<article class="rv">{img("ph","rv-img","Customer photo")}<div class="rv-b"><h4>[Customer name]</h4>{STARS}'
            f'<p>[Real customer review {n}]</p><div class="rv-d"><b>Written on:</b> [date]</div></div></article>')

def bcard(k, lab, t, tot, was, save, per, im):
    gift = '<div class="gift">🎁 Surprise gift for the first 100 customers</div>' if k == '5' else ''
    return (f'<div class="bd b{k}{" best" if k=="3" else ""}"><div class="bd-l">{lab}</div><div class="bd-in">'
            f'{img(im,"bd-img",t)}<div class="bd-t"><h4>{t}</h4>'
            f'<div class="bd-p"><b>Total: {tot}</b><s>{was}</s></div>'
            f'<div class="bd-s">(Save {save})</div><div class="bd-per"><u>Only {per}</u> /piece.</div>'
            f'<a class="atc" href="#">ADD TO CART</a>{PAY}<div class="ref">90-day refund</div></div>{gift}</div></div>')

html = f'''
<div class="topbar">📦 STOCK CLEARANCE: 50% OFF + FREE SHIPPING</div>
<section class="sec hero"><div class="in g2">
  <div class="hero-t">
    <div class="rate">{STARS}<span>[rating] out of 5 | [number] reviews</span></div>
    <h1>Ear Care Drops™ stops constant noise in your ears without background music to mask it and restores hair cells in less than 4 days</h1>
    <p class="sub">Without expensive hearing aids or monotonous background noise!</p>
    <ul class="ib">{''.join(f'<li><span class="ic">{I[i]}</span>{t}</li>' for i,t in bullets)}</ul>
    <div class="ctaw">{CTA}<p class="guar">100% risk-free money back guarantee</p></div>
  </div>
  {img('hero','hero-img','Ear Care Drops')}
</div></section>

<section class="sec ent"><div class="in g2">
  <div>
    <h2>Recommended by ENT specialists. Tested by laboratory experts.</h2>
    <p>Ear Care Drops™ has been clinically tested and studied for over <b>20 years</b> and was developed with the help of some of the most recognized laboratory experts and ENT doctors in the world.</p>
    <p>Even today we continue to optimize the product in collaboration with dermatologists and laboratories.</p>
    <ul class="nos">{''.join(f'<li><span class="ic sm">{noicon(t)}</span>{t}</li>' for t in nos)}</ul>
  </div>
  <figure class="doc">{img('ph','doc-img','Photo of the specialist')}<figcaption><p>[Quote from a real ENT specialist]</p><b>– [Name, title]</b></figcaption></figure>
</div></section>

<section class="sec aid"><div class="in g2 rev">
  <div class="aid-pic">{img('eardrop','aid-img','Drops being applied')}<div class="aid-bdg"><span class="aid-av">{img('ph','aid-avi','Photo')}<span class="ck">{I['check']}</span></span><span>Clinically approved by otolaryngologists and laboratory experts to restore the hair cells in your ear canal.</span></div></div>
  <div>
    <h2>First aid for tinnitus</h2>
    <p class="sub2">Formulated to quickly treat tinnitus and relieve symptoms – such as difficulty sleeping and concentration problems.</p>
    <p>Our 5-star formula safely treats tinnitus at all stages. Not only does it immediately restore control of your hearing, but it also addresses the very cause of the problem.</p>
    <ul class="ir">
      <li><span class="ic">{I['drop']}</span><span>It penetrates deep into the ear canal and acts directly on damaged hair cells to repair them, while also strengthening the eardrum to dampen high-pitched sounds – delivering fast, visible results (unlike most other products on the market).</span></li>
      <li><span class="ic">{I['leaf']}</span><span>Fast and effective natural treatment to get rid of tinnitus.</span></li>
      <li><span class="ic">{I['heart']}</span><span>Hypoallergenic, non-irritating and with an extremely powerful formulation.</span></li>
    </ul>
    <div class="ctaw">{CTA}</div>
  </div>
</div></section>

<section class="sec how"><div class="in g2">
  <div>
    <h2>Here's how it works</h2>
    <p class="sub2">Natural, deep-acting treatment for tinnitus</p>
    <ol class="steps">
      <li><span class="n">1</span><div><h3>Wash your hands</h3><p>Wash your hands with mild soap and warm water before use.</p></div></li>
      <li><span class="n">2</span><div><h3>Treat tinnitus</h3><p>Tilt your head so that the affected ear is facing upward and place 2–3 drops in your ear. Make sure they penetrate the ear canal thoroughly. You may feel a sensation similar to having water in your ear.</p></div></li>
      <li><span class="n">3</span><div><h3>Watch your tinnitus disappear</h3><p>From the first use, you'll notice the annoying ringing in your ears subside. For faster results, use the drops daily for the first week. Afterward, ENT specialists recommend continuing with the drops twice a week for preventative purposes.</p></div></li>
    </ol>
    <div class="ctaw">{CTA}</div>
  </div>
  {img('bottle','how-img','Ear Care Drops in hand')}
</div></section>

<section class="sec eff"><div class="in">
  <h2 class="c">Effective against tinnitus in all stages</h2>
  <p class="c lead">Ear Care Drops™ contains a unique combination of natural, powerful ingredients with regenerating nutrients that not only quickly restore hair cells – but also protect the ear from high-pitched sounds.</p>
  <div class="eff-g">
    <div class="ft f1"><span class="ic ci">{I['flask']}</span><h3>It acts at the cellular level</h3><p>The powerful combination of active ingredients penetrates deep into the ear canal, reaches the hair cells and effectively repairs them.</p></div>
    <div class="ft f2"><span class="ic ci">{I['award']}</span><h3>No steroids or chemicals</h3><p>It contains no harmful chemicals, parabens, or steroids – so you don't have to worry about any negative side effects.</p></div>
    {img('effective','eff-img','Drops and the ear')}
    <div class="ctaw ec">{CTA}</div>
    <div class="ft f3"><span class="ic ci">{I['sparkle']}</span><h3>Soothing and regenerating</h3><p>High-quality natural ingredients treat tinnitus instantly and give you back control.</p></div>
    <div class="ft f4"><span class="ic ci">{I['dropcheck']}</span><h3>Safe for everyone</h3><p>Dermatologically tested and suitable for use by people of all ages.</p></div>
  </div>
</div></section>

<section class="sec ing"><div class="in">
  <h2>Inspired by nature. Clinically tested.</h2>
  <p class="lead">We searched the world over for ingredients with scientifically proven effects – backed by decades of research.</p>
  <div class="ing-g">{''.join(f'<div class="ingc">{img(k,"ing-img",n)}<h3>{n}</h3><p>{d}</p></div>' for k,n,d in ings)}</div>
  <details class="all"><summary>Show all ingredients {I['chev']}</summary><p>[Full ingredient list]</p></details>
</div></section>

<section class="sec rvs"><div class="in">
  <h2 class="c">You're not alone. Authentic reviews from people like you.</h2>
  <p class="c lead">An average rating of [rating]/5 from over [number] satisfied customers</p>
  <div class="rv-g">{review(1)}{review(2)}{review(3)}</div>
  <aside class="ctaw c">{CTA}</aside>
</div></section>

<section class="sec max"><div class="in">
  <h2 class="c">Maximum support against tinnitus</h2>
  <p class="c lead">The solution is here!</p>
  <div class="offer">
    {img('offer','of-img','Ear Care Drops')}
    <div class="of-t">
      <h3>Special offer ongoing!</h3>
      <p>Try Ear Care Drops™ now completely <u>risk-free</u> – at a truly affordable price!</p>
      <p class="buy"><u>Buy now and receive:</u></p>
      <ul class="chk"><li><span class="ck">{I['check']}</span><span><b>50% Off</b> – Ear Care Drops™</span></li><li><span class="ck">{I['check']}</span><b>90-day money back guarantee</b></li><li><span class="ck">{I['check']}</span><b>Free international shipping</b></li></ul>
      <div class="ctaw">{CTA}</div>
      <p class="end">The stock clearance sale ends today at 11:59 PM.</p>
    </div>
  </div>
</div></section>

<section class="sec gua"><div class="in c">
  {img('badge','badge-img','90 day money back guarantee')}
  <h2>90-day money back guarantee</h2>
  <p>Try it for 90 days, completely risk-free. If you don't see the results you want within 90 days or less, we don't want your money! Our 90-day money-back guarantee gives you the chance to try it without any worries.</p>
  <p>Please contact our 24/7 customer service team at hello@justjennybeauty.com to request your refund.</p>
  <p>Buying products online can seem risky, so we want you to know that ordering from us and trying them out is completely risk-free. If you're not satisfied, you get 100% of your money back.<br>We offer 24/7 email customer support. Contact us if you need assistance.</p>
  <aside class="ctaw c">{CTA}</aside>
</div></section>

<section class="sec faq"><div class="in nar">
  <h2 class="c">Frequently Asked Questions</h2>
  <p class="c">Contact us at hello@justjennybeauty.com</p>
  {''.join(f'<details class="q"><summary>{q}{I["chev"]}</summary><p>[Answer]</p></details>' for q in faq)}
  <aside class="ctaw c">{CTA}</aside>
</div></section>


'''

F = 'family=Inter:wght@400;500;600;700;800&family=Inter+Tight:wght@600;700;800'
FONTS = {'a': F, 'b': F, 'c': F}
NAMES = {'a': '1 · Editorial', 'b': '2 · Kaarten', 'c': '3 · Immersive'}
EXTRA = {'a': '', 'b': '<link rel="stylesheet" href="/hearback-pdp/d2.css?v={V}">', 'c': '<link rel="stylesheet" href="/hearback-pdp/d3.css?v={V}">'}
for t in 'abc':
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ear Care Drops™ | Design {NAMES[t]}</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS[t]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/hearback-pdp/pdp.css?v={V}">
{EXTRA[t].format(V=V)}
</head><body class="t-a d-{t}">{html}</body></html>'''
    os.makedirs(D + t, exist_ok=True)
    if t != 'a':
        open(D + t + '/index.html', 'w').write(page); continue
    # live versie (/Hearback) + editor (/Hearback/editor)
    page = page.replace('<title>Ear Care Drops™ | Design 1 · Editorial</title>', '<title>Ear Care Drops™</title>')
    PX = ("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
          "document.addEventListener('DOMContentLoaded',function(){if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init',location.hostname.slice(-19)==='justjennybeauty.com'?'595625809809184':'2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{content_type:'product',content_name:'Ear Care Drops'})});</script>\n")
    CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/hearback-pdp/a/content.json";window.JJ_ASSET_BASE="/hearback-pdp/a/";'
    LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n' + PX
    ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="hearback-pdp/a/";window.JJ_LIVE_URL=location.origin+"/Hearback";window.JJ_READY_SEL=".bun";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
          '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg5"></script>\n')
    TRACK = '<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n'
    TRACK += '<script>document.addEventListener("click",function(e){var i=e.target.closest&&e.target.closest(".ed-img");if(!i||e.target.closest("a"))return;var b=document.querySelector("a.btn");if(b)b.click()});</script>\n<style>.ed-img{cursor:pointer}</style>\n'
    if not os.path.exists(D + 'a/content.json'):
        open(D + 'a/content.json', 'w').write('{}')
    os.makedirs(D + 'a/editor', exist_ok=True)
    open(D + 'a/index.html', 'w').write(page.replace('</head>', LIVE + '</head>', 1).replace('</body>', TRACK + '</body>', 1))
    open(D + 'a/editor/index.html', 'w').write(page.replace('<title>Ear Care Drops™</title>', '<title>HearBack salespagina – Edit &amp; publish</title>').replace('</head>', ED + '</head>', 1))
print('ok')
