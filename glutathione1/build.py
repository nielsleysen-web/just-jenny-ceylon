# Builds glutathione1/index.html (shop.getjustjenny.com/gluthathione-1) and the editor version.
# Layout follows the GLOV Astaxanthin Glow product page; colours from the Glutathione strips box (burgundy + gold).
# Product copy is ours; reviews, numbers, step images and lifestyle photos are placeholders.
import os, json, html
from trial_reviews import TRIAL
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/glutathione1/assets/'
NAME = 'Glutathione Strips'
BRAND = 'Just Jenny'
V = 42

def im(cls, name): return f'<div class="ed-img {cls}" style="background-image:url({A}{name}.webp)"></div>'
STAR = '<svg viewBox="0 0 16 16"><path d="M8 1l2.100 4.500 4.900.6-3.600 3.400.9 4.900L8 12l-4.300 2.400.9-4.900L1 6.100l4.900-.6z" fill="currentColor"/></svg>'
def stars(c=''): return f'<span class="stars {c}" aria-label="5 stars">' + STAR * 5 + '</span>'
CK = '<svg class="ck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8.600" fill="none" stroke="currentColor" stroke-width="1.300"/><path d="M6.300 10.200l2.500 2.500 5-5.300" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TRI = '<svg class="tri" viewBox="0 0 10 10" aria-hidden="true"><path d="M3 1.500l4.500 3.500L3 8.500z" fill="currentColor"/></svg>'
AL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H4m6-6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16m-6-6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PAY = ''.join(f'<img class="pay" src="{A}pay/{f}.svg" alt="{t}" width="38" height="24">' for f, t in [('american_express', 'American Express'), ('apple_pay', 'Apple Pay'), ('discover', 'Discover'), ('google_pay', 'Google Pay'), ('master', 'Mastercard'), ('paypal', 'PayPal'), ('visa', 'Visa')])

bullets = [('Made for daily use.', 'One thin strip a day, no capsules, no water, no complicated routine.'),
           ('Supports your liver from within.', "Glutathione is the antioxidant your liver uses every day to process what you eat, drink and breathe.†"),
           ('Most liver products stop at milk thistle.', 'Ours pairs it with liposomal glutathione and L-cysteine, the building block your body needs to make its own.†'),
           ("Tired, sluggish and dull skin aren't random.", 'Age, alcohol, stress and poor sleep all use up your glutathione. This helps you top it back up.†')]
bundles = [  # (data-b, per pack, label, total, compare) in the local currency; symbol set per country in gl.js
 (1, '29.95', 'Buy 1', '29.95', '59.95'),
 (2, '16.65', 'Buy 2 Get 1 Free', '49.95', '119.95'),
 (3, '15.99', 'Buy 3 Get 2 Free', '79.95', '159.95')]
faq = [('How does it work?', '<p>You place the strip against the inside of your cheek, where the ingredients are absorbed through the oral mucosa.</p><p>From there, the ingredients travel through your bloodstream directly to the collagen fibers in your face—reaching areas that a topical cream could never access.</p><p>The strip contains two key ingredients: vitamin C and glutathione.<br>Vitamin C supports the production of firm collagen fibers.</p><p>This helps reduce sagging along the jawline, restores firmness to your jowls, and stops your face from looking as though it is constantly "melting."</p><p>If you don’t take this step, your jawline will continue to sag, and your jowls will never regain their firmness.</p><p>Next, glutathione binds to sugar residues before they can attach themselves to your collagen.</p><p>It also reactivates your skin cells\' natural cleansing system.</p><p>As a result, it prevents glucose from re-attaching to your collagen fibers, ensuring they don’t become "glued" together.</p><p>This helps slow down the process that leads to sagging cheeks, loose jowls, or the appearance of a "melting" face.</p>'),
       ('How do I use it?', '<p>Take 1 strip per day, preferably in the morning. Place it on your tongue and let it dissolve completely. Do not exceed the recommended daily amount. One box holds 30 strips: a full month.</p>'),
       ('How fast will I see results?', '<p>Glutathione builds up with daily use. Give it at least 4 to 8 weeks of one strip a day. Results vary from person to person.</p>'),
       ('Is this safe for long-term use?', '<p>Yes. Glutathione and vitamin C are 100% natural ingredients with no synthetic hormones, no harsh chemicals, and no dependency risk.</p><p>These are ingredients your body was designed to work with. Women take them daily as part of their long-term skincare routine the same way nature intended, safely and sustainably.</p><p>Manufactured in an FDA-registered, GMP-certified facility in the USA to the highest standards of purity and safety.</p>'),
       ("What if it doesn't work for me?", '<p>We offer a 90-day money-back guarantee, no questions asked.</p><p>Results vary, because every person\'s biology is different.</p><p>If you don\'t see a noticeable difference after 90 days of consistent use, simply contact our team for a full refund.</p>'),
       ("What's actually inside this formula and why does it work?", '<p>Liposomal L-glutathione (yeast extract), milk thistle extract powder and L-cysteine monohydrochloride. Glutathione is your body\'s master antioxidant, milk thistle is a traditional herb for the liver, and L-cysteine is what your body uses to make its own glutathione.†</p>'),
       ('Shipping Information', '<p>Every order ships within 1 to 2 business days. You get a tracking number the moment your order ships. Most customers have their order in 5 to 12 business days.</p>')]
steps = [('STEP 01', 'The Strip Melts Against Your Cheek'), ('STEP 02', 'Vitamin C Builds New Collagen'), ('STEP 03', 'Glutathione Shields Your Collagen')]
ingr = [('Liposomal Glutathione — The Master Antioxidant', "Your liver and your skin are under constant pressure from free radicals, alcohol, processed food and stress. Glutathione is the antioxidant your body uses to deal with that every single day. With age it runs lower, and that is when you start to feel it. Ours is liposomal: wrapped in tiny fat bubbles that protect it on the way in.†"),
        ('Milk Thistle — The Liver Protector', 'A traditional herb for the liver, used for centuries. Its active compound, silymarin, has been studied for decades for its role in supporting healthy liver function and protecting liver cells from everyday stress.†')]
side = ["Supports your liver's natural detox†", "Delivers your body's master antioxidant†", 'Helps replenish your own glutathione with L-cysteine†', 'Melts on the tongue, no pills to swallow']
VCK = '<svg class="vck" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.500" fill="currentColor"/><path d="M4.800 8.200l2.100 2.100 4.300-4.500" fill="none" stroke="#fff" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
RVQ = ['Customer review goes here.', 'A longer customer review goes here. What she noticed after a few weeks with the strips, in her own words.', 'Short review.', 'Customer review goes here. What she tried before, and why she keeps ordering.']
VBLUE = '<svg class="vb" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1l2.200 1.600 2.700-.1.9 2.600 2.200 1.600-.8 2.600.8 2.600-2.200 1.600-.9 2.600-2.700-.1L10 19l-2.200-1.600-2.700.1-.9-2.600-2.200-1.600.8-2.600-.8-2.600 2.200-1.600.9-2.600 2.700.1z" fill="#3B82F6"/><path d="M6.500 10.200l2.300 2.300 4.700-4.900" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
reviews = [('Customer review goes here. A real review from a verified buyer, in her own words: what she tried before, how she felt after a few weeks with the strips, and what someone close to her noticed.', 'Name S.')] * 6

h = []
w = h.append
w(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="pageid" content="glutathione-1">
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');document.addEventListener('DOMContentLoaded',function(){{if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init','2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{{content_type:'product',content_name:'Glutathione Strips',currency:'USD'}})}});</script>
<title>{NAME} | {BRAND}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/glutathione1/gl.css?v={V}">
</head>
<body>
<div class="ann">Christmas Sale: Buy 2, Get 1 Free</div>
<header class="hd"><span class="logo">just jenny</span></header>

<main class="pdp"><div class="wrap pdp-g">
  <div class="gal"><div class="gal-in">
    <div class="gal-m"><div id="galMain" style="background-image:url({A}g-1.webp)"></div>
      <button class="ga l" aria-label="Previous">{CL}</button><button class="ga r" aria-label="Next">{CR}</button></div>
    <ul class="th">''' + ''.join(f'<li class="ed-img{" on" if i == 1 else ""}" style="background-image:url({A}g-{i}.webp)"></li>' for i in range(1, 11)) + f'''</ul></div></div>
  <div class="inf">
    <p class="kb">🇰🇷 Based on Korean beauty innovation</p>
    <div class="sp"><div class="sp-l"><div class="sp-a">''' + ''.join(im("spa", f"av-{k}") for k in range(1, 4)) + f'''</div><span><b>Lisa</b> <svg class="vf" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1l2.200 1.600 2.700-.1.9 2.600 2.200 1.600-.8 2.600.8 2.600-2.200 1.600-.9 2.600-2.700-.1L10 19l-2.200-1.600-2.700.1-.9-2.600-2.200-1.600.8-2.600-.8-2.600 2.200-1.600.9-2.600 2.700.1z" fill="#3B82F6"/><path d="M6.500 10.200l2.300 2.300 4.700-4.900" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg> and 000K+ Others Love Just Jenny</span></div>
      <button type="button" class="sp-r" id="rvOpen" aria-haspopup="dialog">{stars("big")}<span>0.0/5 (00,000 reviews)</span></button></div>
    <h1>{BRAND} {NAME} - Liposomal Liver &amp; Antioxidant Support</h1>
    <p class="sub">Your liver isn't slowing down on its own. It's running low on the antioxidant it uses every single day.</p>
    <ul class="bl">''' + ''.join(f'<li>{CK}<p><b>{a}</b> {b}</p></li>' for a, b in bullets) + f'''</ul>
    <div class="bt"><p>We make our Glutathione Strips in small batches to keep every strip fresh.<br>Next batch ships:</p>
      <div class="bt-r done"><span class="bt-d" data-d="-14"></span><span class="pill"><i style="width:100%"></i><em>(900 units) SOLD OUT</em></span></div>
      <div class="bt-r now"><span class="bt-d" data-d="0"></span><span class="pill"><i style="width:65%"></i><em>(587 of 900) Reserved</em></span></div>
      <div class="bt-r"><span class="bt-d" data-d="11"></span><span class="pill"><em>Now Formulating</em></span></div></div>
    <div class="fs"><span>FINAL SUPERSAVINGS</span></div>
    <div class="bds">''' + ''.join(f'<label class="bd{" on" if b == 2 else ""}" data-b="{b}"><input type="radio" name="b" value="{b}"{" checked" if b == 2 else ""}><span class="pp"><i class="cur" data-p="{pp}">${pp}</i> Per Pack</span><span class="rd"></span><span class="bn">{lab}</span><b class="bp cur" data-p="{tot}">${tot}</b><s class="cur" data-p="{was}">${was}</s></label>' for b, pp, lab, tot, was in bundles) + f'''</div>
    <a class="atc" href="#" id="atc"><strong>ADD TO CART</strong><span class="ap"><s id="atcWas"></s><b id="atcNow"></b></span></a>
    <div class="stk"><span class="dot"></span><span>In stock, ready to ship</span><svg class="bx" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4.200v9.600L12 21l-8-4.200V7.200z M4 7.200l8 4.200 8-4.200 M12 11.400V21 M8 5.100l8 4.200" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round"/></svg><p>FREE Shipping</p></div>
    <div class="pays atc-p">{PAY}</div>
    <div class="gua"><svg viewBox="0 0 56 56" aria-hidden="true"><path d="M28 3l6.200 4.600 7.700-.6 2.600 7.300 6.800 3.700-2.200 7.400 2.200 7.400-6.800 3.700-2.600 7.300-7.700-.6L28 47.800l-6.200-4.600-7.700.6-2.600-7.300-6.800-3.700 2.200-7.400-2.200-7.400 6.800-3.700 2.600-7.300 7.700.6z" fill="var(--dk)"/><path d="M19 25.500l6.300 6.300L37.500 19" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg><div><strong>See results or it is free!</strong><p>If you do not see a visible difference, we refund you within 90 days of delivery to your door.</p></div></div>
    <div class="qr"><button class="qa l" aria-label="Previous">{CL}</button>
      <div class="qr-v"><div class="qr-tr">''' + ''.join(f'<div class="qr-s{" on" if k == 0 else ""}">{im("av", f"av-{k + 1}")}<div><p>{t}</p><p class="qr-n"><span>{n}</span>{stars()}</p></div></div>' for k, (t, n) in enumerate(reviews[:3])) + f'''</div></div>
      <button class="qa r" aria-label="Next">{CR}</button></div>
    <div class="faq">''' + ''.join(f'<details><summary><strong class="fq-q">{q}</strong>{TRI}</summary><div class="acc-c">{a}</div></details>' for q, a in faq) + f'''</div>
  </div>
</div></main>

<section class="hw"><h2>How Does It Work?</h2>
  <div class="hw-w"><button class="hn l" aria-label="Previous">{AL}</button>
    <div class="hw-t">''' + ''.join(f'<div class="hw-c"><div class="hw-h"><small>{a}</small><b>{b}</b></div>{im("hw-i", f"step-{k + 1}")}</div>' for k, (a, b) in enumerate(steps)) + f'''</div>
    <button class="hn r" aria-label="Next">{AR}</button></div></section>

<section class="th2"><div class="wrap th2-g">
  <div class="th2-c"><h2>This is what you feel like when your body finally gets the glutathione it has been missing.</h2>
    <p>Most liver products address the surface. A detox tea, a juice cleanse, a capsule of milk thistle on its own. They throw something at a problem that goes deeper.</p>
    <p>Our Glutathione Strips work at the source, giving your body <b>the antioxidant it has been running low on for years, so your liver can do the job it already knows how to do.†</b></p>
    <ul>''' + ''.join(f'<li>{CK}<p><b>{a}</b> {b}</p></li>' for a, b in ingr) + f'''</ul>
    <p class="ul"><b>What You'll Notice:</b> what your customers report after a few weeks goes here, in their own words, once you have real reviews.</p>
    <p class="ul">Where and how the strips are made goes here (only facts you can show).</p></div>
  <div class="th2-p"><div class="th2-im">{im('', 'side')}<span class="tag">Liposomal Formula</span></div></div>
</div></section>

<section class="rv"><div class="wrap"><h2>What do thousands of customers say?</h2>
  <p class="rv-x"><span>Excellent 0.0/5</span>{stars()}</p><p class="rv-b">Based on <u>0,000</u> Reviews</p>
  <div class="rv-w"><button class="hn l" aria-label="Previous">{AL}</button><div class="rv-t">''' + ''.join(f'<article>{im("rv-ph", f"rvp-{k + 1}")}{stars()}<p>{t}</p><span class="nm">{n}</span>{VBLUE}<em class="vtx">Verified Buyer</em></article>' for k, (t, n) in enumerate(reviews)) + f'''</div><button class="hn r" aria-label="Next">{AR}</button></div>
</div></section>

<section class="gu"><div class="wrap"><h2>we guarantee you'll <em>feel</em> it working<br>- or it's on us</h2>
  <p>If you don't feel more like yourself within the first few weeks... If your mornings aren't getting lighter and that heavy, sluggish feeling isn't starting to lift... If you don't notice your skin looking brighter and your energy finally holding up through the afternoon...</p>
  <p><b>We'll refund every penny.</b></p>
  <p>Because once you feel what happens when your body gets back the antioxidant it has been running low on, you will never go back to guessing why you feel tired, heavy and older than you should.</p></div></section>

<footer class="ft"><div class="wrap">
  <div class="ft-g"><div><span class="logo">just jenny</span></div><div><h3>Support</h3><a href="https://www.getjustjenny.com/pages/contact">Contact Us</a><a href="https://www.getjustjenny.com/pages/refund-policy">Refund Policy</a><a href="https://www.getjustjenny.com/pages/privacy-policy">Privacy Policy</a><a href="https://www.getjustjenny.com/pages/terms-of-service">Terms of Service</a></div>
    <div><h3>Need help?</h3><p>Email us at <a href="mailto:hello@justjennybeauty.com">hello@justjennybeauty.com</a>.</p><p>Every order is covered by our 90-day money-back guarantee.</p></div></div>
  <div class="ft-b"><div class="pays">{PAY}</div>
    <p class="ft-l">© 2026, {BRAND} · <a href="https://www.getjustjenny.com/pages/refund-policy">Refund policy</a> · <a href="https://www.getjustjenny.com/pages/privacy-policy">Privacy policy</a> · <a href="https://www.getjustjenny.com/pages/terms-of-service">Terms of service</a> · <a href="https://www.getjustjenny.com/pages/contact">Contact information</a></p>
    <div class="disc"><p>† These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.</p>
      <p>Individual results may vary. Consult your healthcare provider before starting any supplement, especially if you are pregnant, nursing, taking medication, or have a medical condition.</p></div></div>
</div></footer>
<div class="rm" id="rvModal" role="dialog" aria-modal="true" aria-label="Customer reviews"><div class="rm-bx">
  <div class="rm-hd"><button type="button" class="rm-x" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>
  <div class="rm-sc">
    <div class="rm-g">''' + ''.join(f'<article class="rm-c rm-tx">{im("rm-i", "rvt-ph")}<div class="rm-b"><div class="rm-n2"><b>{n.split()[0]} {n.split()[-1][0]}.</b>{VCK}<span>Verified review</span></div><p>{html.escape(t)}</p><div class="rm-p"><img class="rm-pi" src="{A}g-1.webp" alt=""><span>Used: Just Jenny Glutathione Strips</span></div></div></article>' for n, t in TRIAL) + f'''</div></div>
</div></div>
<div class="sk" id="stk" aria-hidden="true"><div class="sk-in"><div class="sk-p"><img src="{A}g-1.webp" alt=""><span>{BRAND} {NAME} - Liposomal Liver &amp; Antioxidant Support</span></div><a class="sk-b" href="#atc">Add To cart</a></div></div>
<script src="/glutathione1/gl.js?v={V}"></script>
<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>
</body></html>''')
src = '\n'.join(h)
CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/glutathione1/content.json";window.JJ_ASSET_BASE="/glutathione1/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="glutathione1/";window.JJ_LIVE_URL=location.origin+"/gluthathione-1";window.JJ_READY_SEL=".atc";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg5"></script>\n')
if not os.path.exists(D + 'content.json'):
    json.dump({'saved': '', 'texts': [], 'images': []}, open(D + 'content.json', 'w'), indent=1)
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'index.html', 'w').write(src.replace('</head>', LIVE + '</head>', 1))
open(D + 'editor/index.html', 'w').write(src.replace(f'<title>{NAME} | {BRAND}</title>', f'<title>{NAME} – Edit &amp; publish</title>').replace('<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n', '').replace('</head>', ED + '</head>', 1))
print('ok', len(src))
