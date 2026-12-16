# Builds glutathione1/index.html (shop.getjustjenny.com/gluthathione-1) and the editor version.
# Layout follows the Purelia product page; colours from the Glutathione strips box (burgundy + gold).
# Product copy is ours; reviews, survey numbers, customer photos and ingredient photos are placeholders.
import os, json
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/glutathione1/assets/'
NAME = 'Glutathione Strips'
BRAND = 'Just Jenny'

def im(cls, name): return f'<div class="ed-img {cls}" style="background-image:url({A}{name}.webp)"></div>'
STAR = '<svg viewBox="0 0 16 16"><path d="M8 1l2.100 4.500 4.900.6-3.600 3.400.9 4.900L8 12l-4.300 2.400.9-4.900L1 6.100l4.900-.6z" fill="currentColor"/></svg>'
def stars(c=''): return f'<span class="stars {c}" aria-label="5 stars">' + STAR * 5 + '</span>'
CHK = '<svg class="ck" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1l2.300 1.700 2.900-.2.9 2.700 2.500 1.500-.8 2.800.8 2.800-2.500 1.500-.9 2.700-2.900-.2L10 19l-2.300-1.700-2.900.2-.9-2.700-2.500-1.500.8-2.800-.8-2.800 2.500-1.500.9-2.700 2.900.2z" fill="currentColor"/><path d="M6.300 10.200l2.400 2.400 5-5.200" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICK = '<svg class="tk" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.500 8.500l3.500 3.500 7.500-8" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg class="pl" viewBox="0 0 12 12" aria-hidden="true"><path d="M6 1v10M1 6h10" stroke="currentColor" stroke-width="1.800" fill="none" stroke-linecap="round"/></svg>'
AL = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M8.500 3L4.500 7l4 4" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AR = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5.500 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></svg>'
X = '<svg class="x" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" stroke="currentColor" stroke-width="1.800" stroke-linecap="round"/></svg>'
CAL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.500" y="5" width="17" height="15.500" rx="2.500" fill="none" stroke="currentColor" stroke-width="1.800"/><path d="M3.500 10h17M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.800" stroke-linecap="round"/></svg>'
TRUCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 6h12v10H2zM14 9h4l3 3.500V16h-7z" fill="currentColor"/><circle cx="6" cy="17.500" r="2" fill="currentColor" stroke="#fff" stroke-width="1.200"/><circle cx="17.500" cy="17.500" r="2" fill="currentColor" stroke="#fff" stroke-width="1.200"/></svg>'
SHLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l8 3v6c0 5-3.500 9-8 11-4.500-2-8-6-8-11V5z" fill="currentColor"/><path d="M8.300 12l2.600 2.600L16 9.500" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICO = {  # simple line icons, all in currentColor
 'liver': '<path d="M3 9.500C3 6 6 4 10 4c3 0 5 1 7 1.500 2 .5 4 .2 4 2.500 0 4-5 8-10 9.500-1 .3-1.500 1.500-1.500 3V21h-2v-2c0-1.500-.5-2.500-1.500-3.500C4.500 14 3 12 3 9.500z" fill="currentColor"/>',
 'drop': '<path d="M12 2.500C9 7 5.500 10.500 5.500 14.500a6.500 6.500 0 0 0 13 0C18.500 10.500 15 7 12 2.500z" fill="currentColor"/>',
 'spark': '<path d="M12 2l1.900 6.100L20 10l-6.100 1.900L12 18l-1.900-6.100L4 10l6.100-1.900zM18.500 15l.8 2.200 2.200.8-2.200.8-.8 2.200-.8-2.200-2.200-.8 2.200-.8z" fill="currentColor"/>',
 'bolt': '<path d="M13.500 2L5 13.500h6L10 22l9-12h-6z" fill="currentColor"/>',
 'leaf': '<path d="M20 3C10 3 4 8 4 15c0 2 .5 3.500 1.200 4.800C6.500 14 10 10 15 8c-4 3-7 6.500-8.400 12.300C7.800 20.800 9 21 10.500 21 17 21 20 14 20 3z" fill="currentColor"/>',
 'tongue': '<path d="M6 5h12v6a6 6 0 0 1-12 0z" fill="currentColor"/><path d="M12 7v5" stroke="#fff" stroke-width="1.600" stroke-linecap="round"/><circle cx="8" cy="20" r="1" fill="currentColor"/><circle cx="12" cy="21" r="1" fill="currentColor"/><circle cx="16" cy="20" r="1" fill="currentColor"/>',
 'battery': '<rect x="7" y="4" width="10" height="17" rx="2" fill="currentColor"/><rect x="10" y="2" width="4" height="2" fill="currentColor"/><path d="M13 8l-3 5h3l-2 4" fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"/>',
 'clock': '<circle cx="12" cy="13" r="8" fill="currentColor"/><path d="M12 9v4.500l3 2" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round"/><path d="M4 5l3-2.500M20 5l-3-2.500" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'shield': '<path d="M12 2l8 3v6c0 5-3.500 9-8 11-4.500-2-8-6-8-11V5z" fill="currentColor"/>',
 'smile': '<circle cx="12" cy="12" r="9" fill="currentColor"/><path d="M8 14.500c2.200 2.200 5.800 2.200 8 0" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round"/><path d="M8.500 10h.01M15.500 10h.01" stroke="#fff" stroke-width="2.400" stroke-linecap="round"/>',
}
def ico(k, c='ic'): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{ICO[k]}</svg>'
PAY = ''.join(f'<img class="pay" src="{A}pay/{f}.svg" alt="{t}" width="38" height="24">' for f, t in [('american_express', 'American Express'), ('master', 'Mastercard'), ('visa', 'Visa'), ('paypal', 'PayPal'), ('google_pay', 'Google Pay'), ('apple_pay', 'Apple Pay'), ('discover', 'Discover')])
SEAL = '''<svg class="seal" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="gs" d="M60 60m-41 0a41 41 0 1 1 82 0a41 41 0 1 1-82 0"/></defs>
<path d="M60 2l8 6 10-1 4 9 9 5-2 10 5 9-5 9 2 10-9 5-4 9-10-1-8 6-8-6-10 1-4-9-9-5 2-10-5-9 5-9-2-10 9-5 4-9 10 1z" fill="var(--dk)"/>
<circle cx="60" cy="60" r="47" fill="none" stroke="var(--gd)" stroke-width="1.500"/>
<text font-size="9.500" font-weight="800" letter-spacing="1.600" fill="#fff"><textPath href="#gs">MONEY BACK · GUARANTEE · 100% ·</textPath></text>
<circle cx="60" cy="60" r="26" fill="var(--gd)"/><path d="M48 60l8 8 16-17" fill="none" stroke="var(--dk)" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

ticker = [('bolt', 'Steady Energy'), ('liver', 'Liver Support'), ('spark', 'Radiant Skin'), ('shield', 'Antioxidant'), ('leaf', 'Natural Detox'), ('drop', 'No Pills To Swallow')]
tiles = [('liver', 'Supports Liver Detox'), ('spark', 'Radiant Skin Support'), ('tongue', 'Dissolves On The Tongue')]
bullets = [('liver', 'Liver detox support', "Helps support your liver's natural detox.†"),
           ('shield', 'Antioxidant protection', "Glutathione is your body's master antioxidant.†"),
           ('spark', 'Radiant skin', 'Supports a brighter, more even-looking skin.†')]
bundles = [  # (data-b, badge, image, label, compare, per box)
 (3, 'Best Deal', 'offer-3', 'Buy 3 + Get 2 <em>FREE</em>', '$93.39', '$14.00'),
 (2, 'Most Popular', 'offer-2', 'Buy 2 + Get 1 <em>FREE</em>', '$62.26', '$15.56'),
 (1, '', 'offer-1', 'Buy 1', '$31.13', '$23.34')]
why = [('00', 'Result from your own customer survey'), ('00', 'Second result from your survey'), ('00', 'Third result from your survey'), ('00', 'Fourth result from your survey')]
acc = [
 ('Description', '<p>Just Jenny Glutathione Strips put liposomal glutathione, milk thistle and L-cysteine into one thin strip that melts on your tongue. No capsules, no water, no aftertaste of pills.</p>'
  '<p>Glutathione is the antioxidant your liver and skin use every day. Age, alcohol, stress and poor sleep all use it up. One strip each morning helps you top it back up.†</p>'),
 ('How To Use', '<p>Take <b>1 strip per day</b>, preferably in the morning. Place the strip on your tongue and let it dissolve completely. Do not exceed the recommended daily amount.</p>'
  '<p>One box holds 30 strips: a full month.</p>'),
 ('Shipping & Our Guarantee', '<p>Every order ships within 1 to 2 business days. You get a tracking number the moment your order ships. Most customers have their order in 5–12 business days.</p>'
  '<p><b>90-Day Money-Back Guarantee.</b> Not happy with your results? Email <b>hello@justjennybeauty.com</b> within 90 days of delivery and we refund you. No return needed.</p>')]
rv_ph = 'Customer review goes here. A real review from a verified buyer, in her own words, about what she noticed after a few weeks with the strips.'
ingr = [('ing-1', 'Liposomal L-Glutathione', "Your body's master antioxidant, wrapped in tiny fat bubbles (liposomes) that protect it on the way in.", ['Antioxidant support†', "Supports the liver's natural detox†"]),
        ('ing-2', 'Milk Thistle', 'A traditional herb for the liver. Its active compound, silymarin, has been studied for liver support for decades.', ['Supports healthy liver function†', 'Helps protect cells from stress†']),
        ('ing-3', 'L-Cysteine', 'The building block your body needs to make its own glutathione.', ['Helps replenish glutathione†', 'Supports skin, hair & nails†'])]
how = [('liver', "Works With Your Liver's Natural Process", 'Your liver uses glutathione every day to process what you eat, drink and breathe. Each strip adds to that supply.†'),
       ('battery', 'Refills What Daily Life Uses Up', 'Alcohol, stress, poor sleep and age all draw your glutathione down. L-cysteine gives your body what it needs to make more.†'),
       ('tongue', 'No Pills To Swallow', 'The strip melts on your tongue. No water, no big capsules, nothing to remember except one strip a day.'),
       ('clock', 'Builds Support Over Time', 'Daily use is what counts. Small, steady support adds up over the weeks.†')]
faq = [('Is this safe to take with medication?', 'If you take medication, are pregnant or nursing, or have a medical condition, check with your doctor before you start. Bring the box so they can see the ingredients.'),
       ('How is this different from capsules?', 'The strip dissolves on your tongue, so there is nothing to swallow. The glutathione is liposomal: wrapped in tiny fat bubbles that protect it.'),
       ('When will I start noticing changes?', 'Glutathione builds up with daily use. Give it at least 4 to 8 weeks of one strip a day. Results vary from person to person.'),
       ('Is this third-party tested?', 'The answer goes here.'),
       ('What happens if I stop taking it?', 'Nothing bad happens. Your body simply goes back to the glutathione it makes on its own.'),
       ("What if it doesn't work for me?", 'You are covered by our 90-day money-back guarantee. Email hello@justjennybeauty.com and we refund you. No return needed.')]
weeks = [('Week 1-2', 'One strip every morning. Your body starts topping up its glutathione supply.', ['Easy daily routine', 'No pills to swallow']),
         ('Week 2-6', 'Early changes your customers report go here.', ['Result reported by customers', 'Second reported result']),
         ('Week 6-12', 'What customers notice after two to three months goes here.', ['Result reported by customers', 'Second reported result']),
         ('Week 12+', 'What long-term customers report goes here.', ['Result reported by customers', 'Second reported result'])]
stats = ['Result from your own customer survey, with the time frame', 'Second survey result, with the time frame', 'Third survey result, with the time frame']
cmp_rows = [('tongue', 'Dissolves On The Tongue', 'Has To Pass Through Digestion First'), ('drop', 'Liposomal Glutathione', 'Plain Glutathione Powder'),
            ('leaf', 'Milk Thistle + L-Cysteine In One Strip', 'Glutathione Alone'), ('smile', 'No Pills To Swallow', 'Large Capsules'),
            ('shield', '90-Day Money-Back Guarantee', 'No Guarantee')]
rv_list = [('Name S., 00', '00.00.26'), ('Name S., 00', '00.00.26'), ('Name S., 00', '00.00.26')]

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
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&family=Montserrat:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/glutathione1/gl.css?v=1">
</head>
<body>
<div class="ann"><strong>HOLIDAY SALE IS LIVE ·</strong><span>BUY 2 GET 1 FREE</span></div>
<header class="hd"><span class="logo">just jenny</span></header>
<div class="tic"><div class="tic-t">''' + ''.join(f'<span>{ico(k)}{t}<sup>†</sup></span>' for k, t in ticker * 3) + f'''</div></div>

<main class="pdp"><div class="wrap pdp-g">
  <div class="gal">
    <div class="gal-r"><div class="gal-m"><div id="galMain" style="background-image:url({A}g-1.webp)"></div>
        <button class="ga l" aria-label="Previous">{AL}</button><button class="ga r" aria-label="Next">{AR}</button></div>
      <div class="tls">''' + ''.join(f'<div class="tl">{ico(k)}<p>{t}</p></div>' for k, t in tiles) + '''</div></div>
    <ul class="th">''' + ''.join(f'<li class="ed-img{" on" if i == 1 else ""}" style="background-image:url({A}g-{i}.webp)"></li>' for i in range(1, 9)) + f'''</ul>
  </div>
  <div class="inf">
    <div class="rat">{stars()}<span>Over 000K Sold</span><span class="avs">''' + ''.join(im('av', f'av-{i}') for i in range(1, 7)) + f'''</span></div>
    <p class="eb">Liposomal Oral Dissolving Strips</p>
    <h1>{BRAND} {NAME}</h1>
    <p class="sub">Support your liver's natural detox with 1 strip every morning.</p>
    <ul class="bl">''' + ''.join(f'<li>{ico(k)}<div><strong>{a}</strong><p>{b}</p></div></li>' for k, a, b in bullets) + f'''</ul>
    <div class="sold"><div class="bar"><i style="width:93%"></i></div><span>93% Sold</span></div>
    <div class="lto"><span>Limited Time Offer</span></div>
    <div class="bds">''' + ''.join(f'<label class="bd{" on" if b == 2 else ""}" data-b="{b}"><input type="radio" name="b" value="{b}"{" checked" if b == 2 else ""}>' + (f'<i class="bg">{bg}</i>' if bg else '') + f'{im("ed-pic bi", img)}<span class="bn">{lab}</span><s class="bw">{was}</s><span class="be"><b>{ea}</b>/ea</span></label>' for b, bg, img, lab, was, ea in bundles) + f'''</div>
    <p class="ship"><span class="dot"></span>In Stock, ready to ship - arrives by <b id="eta">Tue, Dec 22</b></p>
    <a class="atc" href="#" id="atc">ADD TO CART</a>
    <div class="trust"><p><span>{TRUCK}Fast Delivery</span><i>•</i><span>{SHLD}Secure Checkout</span></p><div class="pays">{PAY}</div></div>
    <ul class="sub-i"><li>{TICK}Refilled every month</li><li>{TICK}Skip, Pause, or Cancel Anytime</li></ul>
    <div class="gua">{SEAL}<div><h3>Real results or your money back.</h3><p>Try {BRAND} for 90 days. If you don't feel the difference in your energy, your skin or how you feel overall, we'll refund every cent. Just an email. That's it.</p></div></div>
  </div>
  <div class="acc">''' + ''.join(f'<details><summary>{a}{PLUS}</summary><div class="acc-c">{t}</div></details>' for a, t in acc) + f'''</div>
  <div class="why"><h2>Why Customers Are Taking {BRAND}</h2>
    ''' + ''.join(f'<div class="wb"><i style="width:{wd}%"></i><p><b>{p}%</b> • {t}</p></div>' for (p, t), wd in zip(why, [92, 89, 91, 84])) + '''
    <p class="note">000 customers were surveyed and these were the results*</p></div>
</div></main>

<div class="rb">''' + stars() + f'''<p>Rated <b>0.0</b> out of <b>5.0</b> | <b>00,000+</b> Reviews</p></div>
<section class="rv"><div class="wrap rv-g">
  <div class="rv-l"><h2>The Reviews From Customers Who Loved {BRAND}</h2>
    <div class="rv-t">''' + ''.join(f'<article class="rc"><div class="rc-s">{stars()}<span>Rated 5.0 / 5.0</span></div><p class="q">"{rv_ph}"</p><p class="nm">Name S. <span>• Verified</span></p><div class="rc-b"><i style="width:{wd}%"></i></div><p class="rs"><b>00%</b> Report a result from your survey</p></article>' for wd in [78, 78, 82, 74]) + f'''</div>
    <div class="dots rv-d"><button class="p" aria-label="Previous">{AL}</button><span><i class="on"></i><i></i><i></i><i></i></span><button class="n" aria-label="Next">{AR}</button></div></div>
  <div class="rv-p">{im('ed-pic trio', 'trio')}</div>
</div></section>

<section class="ig"><div class="wrap"><p class="ey">WHAT'S INSIDE</p><h2>The Ingredients That Make {BRAND} Work</h2><p class="lead">Three ingredients your liver and skin already know how to use.</p>
  <div class="ig-t">''' + ''.join(f'<article>{im("ig-i", img)}<h3>{a}</h3><p>{b}</p><ul>' + ''.join(f'<li>{CHK}{x}</li>' for x in li) + '</ul></article>' for img, a, b, li in ingr) + f'''</div>
  <div class="dots ig-d"><button class="p" aria-label="Previous">{AL}</button><span><i class="on"></i><i></i><i></i></span><button class="n" aria-label="Next">{AR}</button></div></div></section>

<section class="hw"><div class="wrap hw-g"><div class="hw-c"><p class="ey">HOW IT WORKS</p><h2>Four Functions. One Strip.</h2><p class="lead">Built around the glutathione your body already uses every day.</p>
  <div class="hw-l">''' + ''.join(f'<div class="hw-i"><span class="hw-o">{ico(k)}</span><h3>{a}</h3><p>{b}</p></div>' for k, a, b in how) + f'''</div></div>
  <div class="hw-p">{im('ed-pic', 'how')}</div></div></section>

<section class="fq"><div class="wrap"><p class="ey">FAQS</p><h2>Frequently Asked Questions</h2>
  <div class="fq-l">''' + ''.join(f'<details><summary>{q}{PLUS}</summary><div class="acc-c"><p>{a}</p></div></details>' for q, a in faq) + f'''</div></div></section>

<section class="ug"><div class="ug-t">''' + ''.join(im('ug-i', f'ugc-{k}') for k in range(1, 9)) + f'''</div></section>

<section class="dk"><div class="wrap">
  <div class="wk"><p class="ey">WEEK BY WEEK</p><h2>What 90 Days Of Glutathione Actually Feels Like</h2>
    <div class="wk-tb">''' + ''.join(f'<button type="button" class="{"on" if i == 1 else ""}" data-w="{i}">{CAL}{t}</button>' for i, (t, _, _) in enumerate(weeks)) + '''</div>
    <div class="wk-p">''' + ''.join(f'<div class="wk-c{" on" if i == 1 else ""}" data-w="{i}"><span class="wk-h">{CAL}{t}</span><p>{d}</p><ul>' + ''.join(f'<li>{CHK}{x}</li>' for x in li) + '</ul></div>' for i, (t, d, li) in enumerate(weeks)) + f'''{im('ed-pic wk-i', 'week')}</div></div>
  <div class="rs"><p class="ey">90 DAY RESULTS</p><h2>Results, Backed By Data From Our Customers</h2><p class="lead">Over 00,000 customers. 90 days of data. Here's what they reported.</p>
    <div class="rs-g">''' + ''.join(f'<div class="rs-c"><span>00%</span><p>{s}</p></div>' for s in stats) + f'''</div></div>
</div></section>
<div class="rb">{stars()}<p>Rated <b>0.0</b> out of <b>5.0</b> | <b>00,000+</b> Reviews</p></div>

<section class="cp"><div class="wrap"><p class="ey">HOW WE COMPARE</p><h2>{BRAND} vs Glutathione Capsules</h2>
  <div class="cp-g"><div class="cp-us"><div class="cp-im">{im('ed-pic', 'trio')}</div>''' + ''.join(f'<div class="cp-r">{ico(k)}<p>{a}</p></div>' for k, a, _ in cmp_rows) + f'''</div>
    <div class="cp-ot"><div class="cp-im">{im('ed-pic', 'other')}</div>''' + ''.join(f'<div class="cp-r">{X}<p>{b}</p></div>' for _, _, b in cmp_rows) + f'''</div></div></div></section>

<section class="cr"><div class="wrap"><p class="ey">VERIFIED</p><h2>Customer Reviews</h2><p class="cr-s">Rated <b>0.0</b> out of <b>5.0</b> | <b>00,000+</b> Reviews</p>
  <div class="cr-l">''' + ''.join(f'<article>{stars()}<p class="q">"{rv_ph}"</p><p class="by"><span>{n} • Verified Customer</span><span>{d}</span></p></article>' for n, d in rv_list) + f'''</div>
  <a class="more" href="#">Read More Reviews</a></div></section>

<div class="rb">{stars()}<p>Rated <b>0.0</b> out of <b>5.0</b> | <b>00,000+</b> Reviews</p></div>
<footer class="ft"><div class="wrap">
  <div class="ft-g"><span class="logo">just jenny</span>
    <div class="ft-m"><a href="https://www.getjustjenny.com/pages/privacy-policy">Privacy Policy</a><a href="https://www.getjustjenny.com/pages/refund-policy">Refund Policy</a><a href="https://www.getjustjenny.com/pages/terms-of-service">Terms of Service</a><a href="https://www.getjustjenny.com/pages/contact">Contact Us</a></div>
    <p class="ft-e">Questions? Email us: <b>hello@justjennybeauty.com</b></p></div>
  <div class="ft-b"><div class="pays">{PAY}</div><small>© 2026 {BRAND}. All Rights Reserved</small></div>
  <div class="disc"><p>† These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.</p>
    <p>* Individual results may vary. Testimonials and reviews reflect individual experiences and are not guaranteed outcomes.</p>
    <p>‡ Consult your healthcare provider before starting any supplement, especially if you are pregnant, nursing, taking medication, or have a medical condition.</p></div>
</div></footer>
<div class="sk" id="stk" aria-hidden="true"><div class="sk-in"><div class="sk-p"><img src="{A}offer-1.webp" alt=""><div><strong>{BRAND.upper()} GLUTATHIONE STRIPS</strong><p><span class="dot"></span>Ships by <b id="eta2">Thu, Dec 17</b></p></div></div><a class="sk-b" href="#atc">ADD TO CART</a></div></div>
<script src="/glutathione1/gl.js?v=1"></script>
<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>
</body></html>''')
src = '\n'.join(h)
CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/glutathione1/content.json";window.JJ_ASSET_BASE="/glutathione1/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="glutathione1/";window.JJ_LIVE_URL=location.origin+"/gluthathione-1";window.JJ_READY_SEL=".atc";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg4"></script>\n')
if not os.path.exists(D + 'content.json'):
    json.dump({'saved': '', 'texts': [], 'images': []}, open(D + 'content.json', 'w'), indent=1)
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'index.html', 'w').write(src.replace('</head>', LIVE + '</head>', 1))
open(D + 'editor/index.html', 'w').write(src.replace(f'<title>{NAME} | {BRAND}</title>', f'<title>{NAME} – Edit &amp; publish</title>').replace('<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n', '').replace('</head>', ED + '</head>', 1))
print('ok', len(src))
