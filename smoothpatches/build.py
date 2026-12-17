# Builds smoothpatches/index.html (shop.getjustjenny.com/SmoothPatches).
# Layout measured at 1728px (desktop) and 390px (mobile). Product copy is ours; reviews,
# expert, numbers, ingredients and photos are placeholders until the real ones are supplied.
import os, json
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/smoothpatches/assets/'
NAME = 'MicroNeedle Smooth Patches'
BRAND = 'Just Jenny'

def im(cls, name): return f'<div class="ed-img {cls}" style="background-image:url({A}{name}.webp)"></div>'
STAR = '<svg viewBox="0 0 16 16"><path d="M8 1l2.100 4.500 4.900.6-3.600 3.400.9 4.900L8 12l-4.300 2.400.9-4.900L1 6.100l4.900-.6z" fill="#F5B301"/></svg>'
def stars(c=''): return f'<span class="stars {c}" aria-label="5 stars">' + STAR * 5 + '</span>'
CHK = '<svg class="ck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9.200" fill="currentColor"/><path d="M6.100 10.300l2.600 2.600 5.200-5.500" fill="none" stroke="#fff" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round"/></svg>'
VER = '<svg class="ver" viewBox="0 0 16 16" aria-hidden="true"><g fill="#5B93F0"><circle cx="8" cy="8" r="5.6"/><circle cx="13.10" cy="8.00" r="2.45"/><circle cx="11.61" cy="11.61" r="2.45"/><circle cx="8.00" cy="13.10" r="2.45"/><circle cx="4.39" cy="11.61" r="2.45"/><circle cx="2.90" cy="8.00" r="2.45"/><circle cx="4.39" cy="4.39" r="2.45"/><circle cx="8.00" cy="2.90" r="2.45"/><circle cx="11.61" cy="4.39" r="2.45"/></g><path d="M5.300 8.200l1.900 1.900 3.600-3.900" fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg class="pl" viewBox="0 0 10 10" aria-hidden="true"><path d="M5 .5v9M.5 5h9" stroke="currentColor" stroke-width="1.100" fill="none" stroke-linecap="round"/></svg>'
CHEV = '<svg class="pl" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.500 3.500L5 7l3.500-3.500" stroke="currentColor" stroke-width="1.200" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AL = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M8.500 3L4.500 7l4 4" fill="none" stroke="currentColor" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AR = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M5.500 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.300" stroke-linecap="round" stroke-linejoin="round"/></svg>'
YES = '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#22B573"/><path d="M8.500 15.500l4.300 4.300 8.700-9.300" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NO = '<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#FDECEC"/><path d="M10 10l10 10M20 10L10 20" stroke="#E5484D" stroke-width="2.600" stroke-linecap="round"/></svg>'
TICK = '<span class="tk"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 8.300l2.700 2.700L12 5.300" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
BOX = '<svg class="bx" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4.200v9.600L12 21l-8-4.200V7.200z M4 7.200l8 4.200 8-4.200 M12 11.400V21 M8 5.100l8 4.200" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round"/></svg>'
LOCK = '<svg viewBox="0 0 86 86" aria-hidden="true"><rect x="24" y="38" width="38" height="30" rx="5" fill="#8C8C8C"/><path d="M31 38v-8a12 12 0 0 1 24 0v8" fill="none" stroke="#8C8C8C" stroke-width="5"/><circle cx="43" cy="51" r="4" fill="#EDEDED"/><rect x="41.500" y="52" width="3" height="8" rx="1.500" fill="#EDEDED"/></svg>'
SHIELD = '<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M28 3l6.200 4.600 7.700-.6 2.600 7.300 6.800 3.700-2.200 7.400 2.200 7.400-6.800 3.700-2.600 7.300-7.700-.6L28 47.800l-6.200-4.600-7.700.6-2.600-7.300-6.800-3.700 2.200-7.400-2.200-7.400 6.800-3.700 2.600-7.300 7.700.6z" fill="var(--dk)"/><path d="M19 25.500l6.300 6.300L37.500 19" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PAY = ''.join(f'<img class="pay" src="{A}pay/{f}.svg" alt="{t}" width="38" height="24">' for f, t in [('visa', 'Visa'), ('master', 'Mastercard'), ('american_express', 'American Express'), ('discover', 'Discover'), ('apple_pay', 'Apple Pay'), ('google_pay', 'Google Pay'), ('paypal', 'PayPal')])
SEAL = '''<svg class="seal" viewBox="0 0 340 340" aria-hidden="true"><defs><path id="sc" d="M170 170m-128 0a128 128 0 1 1 256 0a128 128 0 1 1-256 0"/></defs>
<circle cx="170" cy="170" r="166" fill="none" stroke="#fff" stroke-width="2"/><circle cx="170" cy="170" r="150" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1"/>
<text font-size="17" font-weight="700" letter-spacing="5.200" fill="#fff"><textPath href="#sc">RISK-FREE · MONEY-BACK GUARANTEE · RISK-FREE · MONEY-BACK GUARANTEE ·</textPath></text>
<circle cx="170" cy="170" r="104" fill="#fff"/><text x="170" y="188" text-anchor="middle" font-size="84" font-weight="800" fill="var(--dk)">90</text><text x="170" y="222" text-anchor="middle" font-size="15" font-weight="700" letter-spacing="5" fill="var(--dk)">DAY</text></svg>'''
def wave(c1, c2): return f'<div class="wave" style="background:{c1}"><svg viewBox="0 0 1728 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 34C420 4 860 -6 1728 30V80H0z" fill="#B9C9C4"/><path d="M0 44C420 12 860 2 1728 40V80H0z" fill="{c2}"/></svg></div>'

bullets = ['Shrinks and removes SKs (Barnacles) within 30 days', 'One patch per spot, not a $250 appointment for each',
           'Breaks down the keratin that form rough, raised skin texture', 'Stop looking ten years older than you feel']
acc = [
 ('How to Use?', "<p>Apply right before going to bed on clean, dry skin over the affected area(s). Make sure it sticks on very well and doesn't fall off when sleeping. Suitable for daily use, and won't irritate the skin.</p>"
  "<p>Targeted use</p><p><b>Seborrheic keratoses:</b> every other night on all affected areas - back, chest, neck, bra line. Consistency matters more than frequency. <b>Bumpy, textured skin (KP):</b> up to 2x a week to help smooth rough, bumpy areas. <b>After hair removal:</b> wait at least 8 hours before applying.</p>"
  "<p>Storage</p><p>Store cool and dry (15-25°C). Keep out of direct sunlight and away from eyes. External use only. Keep out of reach of children.</p>"),
 ('Safe to use on face / scalp?', "<p>Yes, our formula is designed to be <i>gentle enough for regular use on mature, sensitive skin, and SKs on your face & scalp.</i></p>"
  "<p>Thanks to the <b>Centella Asiatica, Niacinamide and Hydrocolloide</b>. Which has been tested by third-party laboratories and is approved to use on a sensitive skin.</p>"
  "<p>We <i>recommend starting every other day</i> regardless of skin type, then working up to daily only.</p><p>If irritation occurs, just reduce frequency.</p>"),
 ('Ingredients', "<p><b>Centella Asiatica -</b> Breaks down the keratine.</p><p><b>Niacinamide -</b> Increases the production of the natural skin pigment.</p><p><b>Hydrocolloide -</b> Slows down excessive cell renewal in the epidermis.</p>"),
 ('Shipping & Guarantee', "<p>Every order ships free within 1 to 2 business days. Most customers have their order in 5-12 business days.</p>"
  "<p><b>You get a tracking number the moment your order ships</b>, and every order is covered by our 90-day money-back guarantee.</p>"
  "<p><b>90-Day Money-Back Guarantee.</b> If you used the patches as directed and you are not satisfied, ask for a refund within 90 days of delivery — no return required.</p>"
  "<p>We only ask that you give it a fair try first (most people see a difference within 2–4 weeks).</p>"
  "<p>Contact us via <b>hello@justjennybeauty.com</b> or our <a href='https://www.getjustjenny.com/pages/contact'><b>Contact Us Page</b></a>.</p><p>Order not shipped yet? Contact us and we will cancel it and refund you in full, right away.</p>")]
PH_REV = ['Customer review goes here. A real review from a verified buyer, in her own words, about what she tried before and what she noticed after a few weeks with the patches.',
          'A second paragraph of the same review goes here. It tells where on the body she used them, how the spots looked week by week, and what surprised her the most about using the patches at home.',
          'A short closing line of the review goes here, about a small everyday moment.']
reviews = [('Name S., 00', 'NS', 'f-r1', PH_REV), ('Name S., 00', 'NS', 'f-r2', [PH_REV[0] + ' ' + PH_REV[2]]), ('Name S., 00', 'NS', 'f-r3', [PH_REV[0] + ' ' + PH_REV[1]])]
reviews += [(n, i, f'f-r{k + 4}', p) for k, (n, i, _, p) in enumerate(reviews)]
ingr = [('Ingredient One', 'What it does, in one line', 'Three or four lines about this ingredient go here: what the rough spot is made of, and what this ingredient <b>does to that top layer</b>, in plain words for the customer.'),
        ('Ingredient Two', 'What it does, in one line', 'Three or four lines about this ingredient go here: what sits underneath the part you can see, and how this ingredient <b>reaches that deeper layer through the microdarts</b> in the patch.'),
        ('Ingredient Three', 'What it does, in one line, a little longer over two', 'Three or four lines about this ingredient go here: why a cream wipes off within minutes, and how the patch keeps <b>the formula on every spot for hours</b> instead of seconds.')]
cmp_rows = ['Goes to work on the spot itself', 'Use on several areas at once', 'No freezing, burning or scabbing', 'Kind to mature skin',
            'Made for rough, raised age spots & barnacles', 'A fraction of clinic prices', '90-day risk free trial']
stats = ['Short result claim from your own customer survey goes here, first one', 'Would recommend <b>' + BRAND + ' ' + NAME + '</b> to a friend or family member, from your own survey',
         'Short result claim from your own customer survey goes here, third one']
faq = ["I'm in my 70s — is it too late for me?", 'Will this work for my skin type?', 'How long does one box last?', 'Does it leave marks?',
       'Can I use the patches on all my spots at once?', 'Can I use this alongside my other skincare products?', "What if I don't see results?"]

def review_card(n, ini, img, ps):
    return (f'<article class="rc">{im("rp", img)}<div class="rc-b">{stars()}' + ''.join(f'<p>{p}</p>' for p in ps) +
            f'<div class="rc-f"><span class="ini">{ini}</span><strong>{n}</strong>{VER}<span class="vb">Verified Buyer</span></div></div></article>')

h = []
w = h.append
w(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="pageid" content="smoothpatches">
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');window.JJ_PID='10779037794570';document.addEventListener('DOMContentLoaded',function(){{if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init',location.hostname.slice(-19)==='justjennybeauty.com'?'595625809809184':'2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{{content_ids:[JJ_PID],content_type:'product',currency:'USD'}})}});</script>
<title>{NAME} | {BRAND}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/smoothpatches/sp.css?v=32">
</head>
<body>
<div class="ann"><div class="ann-t"><strong>HOLIDAY SALE</strong><p>Lowest Price Of The Year — Up To 50% Off</p></div>
  <div class="cd"><span><b class="countdown" data-cd="h">00</b><i>HRS</i></span><em>:</em><span><b class="countdown" data-cd="m">00</b><i>MIN</i></span><em>:</em><span><b class="countdown" data-cd="s">00</b><i>SEC</i></span></div></div>

<main class="pdp"><div class="wrap pdp-g">
  <div class="gal">
    <div class="gal-m"><div id="galMain" style="background-image:url({A}f-g1.webp)"></div>
      <button class="ga l" aria-label="Previous">{AL}</button><button class="ga r" aria-label="Next">{AR}</button></div>
    <div class="th"><button class="ta l" aria-label="Previous">{AL}</button><div class="th-v"><ul class="th-t">''')
for i in range(1, 11):
    w(f'<li class="ed-img{" on" if i == 1 else ""}" style="background-image:url({A}f-g{i}.webp)"></li>')
w(f'''</ul></div><button class="ta r" aria-label="Next">{AR}</button></div>
    <button class="lbl" type="button">View Ingredients Label</button>
  </div>
  <div class="inf">
    <div class="rat">{stars()}<p><strong>0.0/5</strong> based on 0,000 reviews</p></div>
    <h1>{NAME}</h1>
    <p class="sub">MicroNeedle SK Treatment that breaks down <strong>seborrheic Keratosis</strong></p>
    <ul class="bl">''' + ''.join(f'<li>{CHK}<p>{b}</p></li>' for b in bullets) + f'''</ul>
    <div class="low"><span>LOW STOCK - SELLING FAST</span></div>
    <div class="bds">
      <label class="bd" data-b="1"><input type="radio" name="b" value="1">{im('ed-pic bi', 'offer-1')}<span class="bn">Buy 1</span><span class="bp"><b>$29.95</b><s>$58.00</s></span></label>
      <label class="bd on" data-b="2"><input type="radio" name="b" value="2" checked><i class="bg">MOST POPULAR</i>{im('ed-pic bi', 'offer-2')}<span class="bn">Buy 2 + Free Secret Gift 🎁</span><span class="bp"><b>$39.95</b><s>$116.00</s></span></label>
      <label class="bd" data-b="3"><input type="radio" name="b" value="3"><i class="bg">BEST VALUE</i>{im('ed-pic bi', 'offer-3')}<span class="bn">Buy 3 + Free XL Patches</span><span class="bp"><b>$59.95</b><s>$174.00</s></span></label>
    </div>
    <div class="gf-h">Free Gifts Unlocked</div>
    <div class="gfs">
      <div class="gf" data-g="2"><span class="gt">FREE <s>$9.90</s></span>{LOCK}{im('ed-pic gi', 'gift-book')}<span class="gn">Principles of Skin Health E-Guide</span><span class="gl">Locked</span></div>
      <div class="gf" data-g="3"><span class="gt">FREE <s>$24.99</s></span>{LOCK}{im('ed-pic gi', 'gift-secret')}<span class="gn">Secret Gift</span><span class="gl">Locked</span></div>
      <div class="gf" data-g="3"><span class="gt">FREE <s>$29.95</s></span>{LOCK}{im('ed-pic gi', 'gift-xl')}<span class="gn">XL MicroNeedle Smooth Patches</span><span class="gl">Locked</span></div>
    </div>
    <a class="atc" href="#" id="atc"><strong>ADD TO CART</strong><span class="ap countdown"><s id="atcWas"></s><b id="atcNow"></b></span></a>
    <div class="stk"><span class="dot"></span><span>In stock, ready to ship</span>{BOX}<p>FREE Shipping</p></div>
    <div class="pays">{PAY}</div>
    <div class="gua">{SHIELD}<div><strong>See results or it is free!</strong><p>If you do not see a visible difference, we refund you within 90 days of delivery to your door.</p></div></div>
    <div class="fact"><span><strong>Key ingredient</strong> goes here with <em>one short proof line</em> about why this formula suits stubborn rough spots.</span></div>
    <div class="acc">''' + ''.join(f'<details><summary><strong>{a}</strong>{PLUS}</summary><div class="acc-c">{t}</div></details>' for a, t in acc) + f'''</div>
  </div>
  <div class="qr">{stars('s14')}<p>Customer review goes here. A real review of five lines from a verified buyer, in her own words: what she tried before, why she was sceptical, what she noticed after a few weeks with the patches, where on the body she used them and what someone close to her said about it.</p>
    <div class="qr-f">{im('av', 'f-av')}<strong>Customer name, 00. State, USA.</strong>{VER}<span class="vb">Verified Buyer</span></div></div>
</div></main>

<section class="rv"><h2><em>00,000+</em> <strong>Women Use {BRAND}</strong></h2>
  <div class="rv-t">''' + ''.join(review_card(*r) for r in reviews) + f'''</div>
  <div class="rv-n"><button class="p" aria-label="Previous">{AL}</button><i class="on"></i><i></i><i></i><button class="n" aria-label="Next">{AR}</button></div>
</section>

<section class="ig"><h2>3 Carefully Chosen Ingredients <span>Working Together</span></h2>
  <div class="ig-t">''' + ''.join(f'<article>{im("ig-i", f"f-i{k+1}")}<h3>{a}</h3><p class="k">{b}</p><p class="t">{c}</p></article>' for k, (a, b, c) in enumerate(ingr)) + f'''</div>
  <div class="ig-n"><button class="p" aria-label="Previous">{AL}</button><span><i class="on"></i><i></i><i></i></span><button class="n" aria-label="Next">{AR}</button></div>
</section>

<section class="ex"><div class="ex-in">{im('xp', 'f-exp')}
  <div class="ex-c"><div class="ex-b"><span>Expert name — Title | 00 Years Of Practice</span></div>
    <h2>What Women's Skin Specialists Are Saying</h2>
    <h4>A real quote from a real, named skin specialist goes here, in six lines. What she has told patients for years, why the usual answer never felt like enough, what she noticed when patients started using the patches, and why she is comfortable recommending them. Only use this block with a specialist who really said it and agreed to be shown with her name, her title and her photo on this page. It is the part of the page that readers trust the most.</h4></div></div>
</section>

<section class="cp"><div class="cp-in">
  <h2><span class="a">Why {BRAND}</span> <span class="b">is the</span> <span class="c">perfect choice.</span></h2>
  <div class="cp-tb"><div class="cp-hd"><span></span><span class="us">{im('ed-pic', 'f-prod')}</span><span class="ot">{im('ed-pic', 'f-oth')}</span></div>
    <div class="cp-rs">''' + ''.join(f'<div class="cp-r"><div class="l">{r}</div><div class="u">{YES}</div><div class="o">{NO}</div></div>' for r in cmp_rows) + f'''</div><div class="cp-ft"></div></div>
</div></section>

<section class="st"><div class="wrap"><h2>Real Results. Reported By Customers</h2><p class="st-s">From 0,000+ surveyed customers who decided enough was enough</p>
  <div class="st-g">''' + ''.join(f'<div><span>00%</span><p>{s}</p></div>' for s in stats) + f'''</div></div></section>

{wave('var(--bg2)', 'var(--dk)')}
<section class="gr"><div class="gr-in">{SEAL}
  <div class="gr-c"><p class="ey"><i></i>Zero Risk</p><h2>90-Day Money-Back Guarantee</h2>
    <p class="tx">We are confident the {NAME} work, so every order is covered for 90 days. If you are not completely happy with your results, email us at hello@justjennybeauty.com within 90 days and we will refund every single dollar you paid.</p>
    <ul><li>{TICK}<span>100% Satisfaction</span></li><li>{TICK}<span>Fast Shipping</span></li><li>{TICK}<span>Easy Refunds</span></li><li>{TICK}<span>Gentle to Mature Skin</span></li></ul></div>
</div></section>

<section class="ug"><h2>00,000+ Women Love {BRAND}!</h2>
  <div class="ug-v"><div class="ug-t">''' + ''.join(im('ug-i', f'f-u{k + 1}') for k in range(6)) + f'''</div></div></section>

<section class="fq"><h2>Frequently Asked Questions</h2>
  <div class="fq-l">''' + ''.join(f'<details open><summary><strong>{q}</strong>{CHEV}</summary><div class="acc-c"><p>The answer goes here.</p></div></details>' for q in faq) + f'''</div></section>

{wave('#fff', 'var(--dk)')}
<footer class="ft"><div class="ft-in">
  <div class="ft-g"><div class="ft-l"><span class="logo">just jenny</span></div>
    <div class="ft-a"><p>Made to smooth the <strong><em>Rough, Raised Spots That Keep Showing Up</em></strong></p><p><strong>Questions?</strong></p><p>Email us about your order, your subscription, or whether the patches are right for you: <strong>hello@justjennybeauty.com</strong></p></div>
    <div class="ft-m"><h2>Policies</h2><a href="https://www.getjustjenny.com/pages/terms-of-service">Terms of Service</a><a href="https://www.getjustjenny.com/pages/refund-policy">Refund Policy</a><a href="https://www.getjustjenny.com/pages/privacy-policy">Privacy Policy</a><a href="https://www.getjustjenny.com/pages/contact">Contact Information</a></div></div>
  <small>© 2026, {BRAND}</small>
  <div class="ft-p"><a href="https://www.getjustjenny.com/pages/terms-of-service">Terms of service</a><a href="https://www.getjustjenny.com/pages/refund-policy">Refund policy</a><a href="https://www.getjustjenny.com/pages/privacy-policy">Privacy policy</a><a href="https://www.getjustjenny.com/pages/contact">Contact information</a></div>
  <div class="pays">{PAY}</div>
</div></footer>
<div class="sk" id="stk" aria-hidden="true"><div class="sk-in"><div class="sk-p"><img src="{A}offer-1.webp" alt=""><span>{NAME.replace('Smooth', 'Skin')}</span></div><a class="sk-b" href="#atc">Add To Cart</a></div></div>
<div class="md" id="lblModal" hidden><div class="md-c" role="dialog" aria-modal="true" aria-label="Ingredients label">
  <button class="md-x" type="button" aria-label="Close"><svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 2l10 10M12 2L2 12" stroke="currentColor" stroke-width="1.600" fill="none" stroke-linecap="round"/></svg></button>
  <div class="md-b">
    <div class="md-s"><h3>ACTIVE INGREDIENTS:</h3><p class="up">Salicylic Acid, Centella Asiatica, Tea Tree Extract, Hyaluronic Acid, Hydrocolloid</p></div>
    <div class="md-s"><h3>DIRECTIONS:</h3><p>Clean and dry your body skin, apply gently to the body and make sure it sticks on well. Apply before going to bed.</p></div>
    <div class="md-s"><h3>WARNINGS:</h3><p>Please keep out of reach of children. Do not swallow. Please clean your hands before use to ensure the best results from the product. Discontinue use if signs of irritation or rash occur. Store in a cool and dry place.</p></div>
  </div>
  <div class="md-f"><span>SHELF LIFE: 3 Years</span></div>
  <a class="md-a" href="#atc"><strong>Try It Risk-Free</strong></a>
  <div class="md-k"><span>{CHK}90-Day Guarantee</span><span>{CHK}Free Shipping</span></div>
</div></div>
<script src="/smoothpatches/sp.js?v=34"></script>
<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>
</body></html>''')
src = '\n'.join(h)
CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/smoothpatches/content.json";window.JJ_ASSET_BASE="/smoothpatches/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="smoothpatches/";window.JJ_LIVE_URL=location.origin+"/SmoothPatches";window.JJ_READY_SEL=".atc";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg4"></script>\n')
if not os.path.exists(D + 'content.json'):
    json.dump({'saved': '', 'texts': [], 'images': []}, open(D + 'content.json', 'w'), indent=1)
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'index.html', 'w').write(src.replace('</head>', LIVE + '</head>', 1))
open(D + 'editor/index.html', 'w').write(src.replace(f'<title>{NAME} | {BRAND}</title>', f'<title>{NAME} – Edit &amp; publish</title>').replace('<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n', '').replace('</head>', ED + '</head>', 1))
print('ok', len(src))
