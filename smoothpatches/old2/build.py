# Builds smoothpatches/index.html (shop.getjustjenny.com/SmoothPatches).
# Layout measured at 1728px (desktop) and 390px (mobile). Texts and images are placeholders.
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/smoothpatches/assets/'
NAME = 'MicroNeedle Smooth Patches'

def ic(p, s=18, sw=1.6):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I_SPARK = '<path d="M9 3l1.600 4.400L15 9l-4.400 1.600L9 15l-1.600-4.400L3 9l4.400-1.600zM18 13l.9 2.100 2.100.9-2.100.9-.9 2.100-.9-2.100-2.100-.9 2.100-.9z"/>'
I_DROP = '<path d="M12 3c3.500 4.200 6 7.200 6 10.500a6 6 0 0 1-12 0C6 10.200 8.500 7.200 12 3z"/>'
I_CLOCK = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
I_SHIELD = '<path d="M12 3l8 3v6c0 5-3.500 8-8 9.500C7.500 20 4 17 4 12V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>'
I_HEART = '<path d="M12 20s-7.500-4.600-7.500-10A4.300 4.300 0 0 1 12 7.300 4.300 4.300 0 0 1 19.500 10C19.500 15.400 12 20 12 20z"/>'
I_STAR = '<path d="M12 3.500l2.600 5.300 5.900.9-4.300 4.100 1 5.800L12 16.900 6.800 19.600l1-5.800L3.500 9.700l5.900-.9z"/>'
I_SEARCH = '<circle cx="11" cy="11" r="6.500"/><path d="M16 16l4.500 4.500"/>'
CHECK = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="var(--ac)"/><path d="M5.800 10.300l2.800 2.800 5.600-5.900" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NOPE = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="none" stroke="#CFCFCF" stroke-width="1.500"/><path d="M7 7l6 6M13 7l-6 6" stroke="#CFCFCF" stroke-width="1.500" stroke-linecap="round"/></svg>'
STARS = '<span class="stars" aria-label="5 stars">' + '<svg viewBox="0 0 16 16" width="16" height="16"><path d="M8 1l2.100 4.500 4.900.6-3.600 3.400.9 4.900L8 12l-4.300 2.400.9-4.900L1 6.100l4.900-.6z" fill="var(--ac)"/></svg>' * 5 + '</span>'
PLUS = '<svg class="pl" viewBox="0 0 16 16" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.300" stroke-linecap="round"><path d="M8 2.500v11M2.500 8h11"/></svg>'
ARR_L = '<svg viewBox="0 0 18 18" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4l-5 5 5 5"/></svg>'
ARR_R = '<svg viewBox="0 0 18 18" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4l5 5-5 5"/></svg>'
LOGO = '<span class="logo">JUST JENNY</span>'

chips = [(I_SPARK, 'Benefit one goes here'), (I_DROP, 'Benefit two here'), (I_CLOCK, 'Benefit three goes here'), (I_SHIELD, 'Benefit four')]
acc = ['What makes it different?', 'Does it work on my skin?', 'How do I use it?', 'How does the money-back guarantee work?', 'Ingredients', 'Shipping and returns']
reviews = [('Customer name, 00', 'rv1'), ('Customer name, 00', 'rv2'), ('Customer name, 00', 'rv3'), ('Customer name, 00', 'rv4'), ('Customer name, 00', 'rv1'), ('Customer name, 00', 'rv2')]
tl = [('First Use', I_DROP, 'Headline For The First Use', 'Two lines about what the customer notices the first time she uses the patches, written in plain words.', ['First point about the first use', 'Second point goes here', 'Third point about how the skin looks and feels after', 'Fourth point about how long the result lasts on skin', 'Fifth point goes here']),
      ('1 Month', I_HEART, 'Headline For Month One', 'Two lines about what changes after one month of regular use, written in plain words for the customer.', []),
      ('2 Months', I_SPARK, 'Headline For Month Two', 'One line about what changes after two months of using the patches regularly, in plain words.', []),
      ('3+ Months', I_SEARCH, 'Headline For Month Three', 'One line about the result after three months and beyond.', [])]
stats = ['Short claim one from your own customer survey', 'Short claim two from your own customer survey', 'Short claim three from your own customer survey']
cmp_rows = ['Comparison point one', 'Comparison point two', 'Comparison point three', 'Comparison point four', 'Comparison point five here', 'Comparison point six']
ingr = [('Ingredient one', 'What it does, in one short line.'), ('Ingredient two', 'What this ingredient does, in one line.'), ('Ingredient three', 'What this ingredient does, in one line.'), ('Ingredient four', 'What this ingredient does, written over two lines so the card shows how longer text looks.'), ('Ingredient five', 'What this ingredient does, in one line.')]
faq = ['How to apply?', 'How long does it last?', "Question three goes here, a longer one over two lines?", 'Question four goes here, also a longer one?', 'How does the money back guarantee work?', 'Where do you ship to?', 'Can I return my order?', 'Do I have to pay import duties and taxes?']
why = [(I_SPARK, 'Reason one', 'Short line about reason one'), (I_STAR, 'Reason two', 'Short line about reason two'), (I_HEART, 'Reason three', 'Short line about reason three')]

h = []
w = h.append
w(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<meta name="pageid" content="smoothpatches">
<title>{NAME} | Just Jenny</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/smoothpatches/sp.css?v=3">
</head>
<body>
<div class="ann"><strong>🎄 Holiday Sale</strong><span>60% off + free mystery gift</span></div>
<header class="hd"><div class="wrap hd-in">
  <button class="hd-menu" aria-label="Menu"><svg viewBox="0 0 28 28" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linecap="round"><path d="M5 9h18M5 14h18M5 19h18"/></svg></button>
  <nav class="hd-nav"><a href="#">Shop all</a><a href="#">Bestsellers</a><a href="#">Accessories</a><a href="#">About</a></nav>
  <a class="hd-logo" href="#" aria-label="Just Jenny">{LOGO}</a>
  <div class="hd-r"><a class="hd-c" href="#">Contact</a>
    <svg class="hd-acc" viewBox="0 0 26 26" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.300"><circle cx="13" cy="13" r="9.500"/><circle cx="13" cy="10.500" r="3.200"/><path d="M6.800 19.800c1.400-2.600 3.600-3.800 6.200-3.800s4.800 1.200 6.200 3.800"/></svg>
    <svg class="hd-cart" viewBox="0 0 26 26" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.300" stroke-linejoin="round"><path d="M5 9h16l-1.200 12H6.200z"/><path d="M9.500 9V7.500a3.500 3.500 0 0 1 7 0V9" stroke-linecap="round"/></svg>
  </div>
</div></header>

<main>
<section class="pdp wrap">
  <div class="gal">
    <div class="gal-m"><img id="galMain" src="{A}g1.webp" alt="{NAME}">
      <button class="gal-a l" aria-label="Previous">{ARR_L}</button><button class="gal-a r" aria-label="Next">{ARR_R}</button></div>
    <div class="gal-t"><div class="gal-tr">''')
for i in range(1, 9):
    w(f'<button{" class=on" if i == 1 else ""}><img src="{A}g{i}.webp" alt=""></button>')
w(f'''</div></div>
  </div>
  <div class="inf">
    <div class="pill"><strong>🇺🇸 Short trust line goes here</strong></div>
    <div class="soc"><span class="avs"><i></i><i></i><i></i></span><strong>Name</strong><svg viewBox="0 0 14 14" width="14" height="14"><circle cx="7" cy="7" r="7" fill="#3B82F6"/><path d="M4 7.200l2 2 4-4.200" fill="none" stroke="#fff" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></svg><span>and 0M+ Others Love Just Jenny</span></div>
    <div class="rat">{STARS}<span>0.0/5 (000,000 reviews)</span></div>
    <h1>{NAME}</h1>
    <div class="prc"><s>$59</s><span>$39</span><strong>Bestseller</strong></div>
    <div class="pay">or 4 interest-free payments of <strong>$9.75</strong> with <i>pay later</i></div>
    <div class="chips">''')
for p, t in chips:
    w(f'<div>{ic(p)}<span>{t}</span></div>')
w(f'''</div>
    <p class="d1">First line of the description goes here, one sentence about who it is for.</p>
    <p class="d2">Second part of the description goes here. Two sentences about what the patches do and what the customer notices after using them.</p>
    <div class="hol">{ic(I_CLOCK, 15)}<span class="a">Holiday Sale <b>Live!</b></span><span class="dot">·</span><span class="b">Discover our holiday offer</span></div>
    <div class="stk"><div class="s1">Our biggest sale of the year · Selling out fast</div><div class="s2">Due to high demand, quantities are limited.</div><div class="bar"><i></i></div><div class="s3"><span>93% sold</span><span>Ends in <span data-cd>6d 11:33:06</span></span></div></div>
    <div class="bds">
      <label class="bd" data-b="1"><input type="radio" name="b" value="1"><i class="rd"></i>
        <span class="bd-m"><span class="bd-t">1 box <em>SAVE $20</em></span><span class="bd-u">Temporary deal</span></span>
        <span class="bd-p"><b>$39</b><s>$59</s></span></label>
      <label class="bd on" data-b="2"><span class="bd-tag">Best value</span><input type="radio" name="b" value="2" checked><i class="rd"></i>
        <span class="bd-m"><span class="bd-t">2 boxes <em>SAVE $69</em></span><span class="bd-u">Temporary deal</span></span>
        <span class="bd-p"><b>$49</b><s>$118</s></span>
        <span class="bd-g"><span><img src="{A}gift.webp" alt=""><b>+ FREE Gift One</b><s>$19</s></span><span><img src="{A}gift.webp" alt=""><b>+ FREE Mystery Gift</b><s>$15</s></span><span><img src="{A}gift.webp" alt=""><b>+ FREE Shipping</b></span></span></label>
    </div>
    <div class="dlv"><span class="g"><i></i>Shipped today</span><span class="f">🇺🇸 <em>|</em> <b>Free shipping to <u>US</u></b></span></div>
    <button class="atc" type="button"><span>Add to Cart</span><span class="pp"><s id="atcWas">$118</s><b id="atcNow">$49</b></span></button>
    <button class="once" type="button">Buy Once — $59  (No Savings)</button>
    <div class="sub"><span>{ic('<path d="M19 12a7 7 0 1 1-2.100-5M19 4.500v3.500h-3.500"/>', 19, 1.4)}Refills every 28 days</span><span>{ic(I_CLOCK, 19, 1.4)}Skip, pause, or cancel anytime</span></div>
    <div class="gua"><div class="gh"><img src="{A}seal.webp" alt=""><h5>30-day money-back guarantee</h5></div><p>Try it worry-free. If the patches don't do what you expected, send them back and you'll get your money back.*</p></div>

    <div class="ba"><button class="ba-h" type="button"><span>Before &amp; Afters</span><svg viewBox="0 0 16 16" width="16" height="16" stroke="currentColor" stroke-width="1.300" stroke-linecap="round"><path d="M2.500 8h11"/></svg></button>
      <div class="ba-t">''')
for i, n in enumerate(['Name A.', 'Name B.', 'Name C.', 'Name D.']):
    w(f'<figure><div><img src="{A}ba{i % 3 + 1}.webp" alt=""><span class="b">Before</span><span class="a">After</span></div><figcaption>{n}</figcaption></figure>')
w(f'''</div>
      <div class="ba-n"><button type="button" class="p" aria-label="Previous">←</button><div class="prog"><i></i></div><button type="button" class="n" aria-label="Next">→</button></div>
    </div>
    <div class="acc">''')
for q in acc:
    w(f'<details><summary><span>{q}</span>{PLUS}</summary><p>Answer goes here.</p></details>')
w('''</div>
  </div>
</section>

<section class="lov"><h2>Loved by <span>000,000+<svg viewBox="0 0 187 76" preserveAspectRatio="none" fill="none" stroke="var(--ac)" stroke-width="2" stroke-linecap="round"><path d="M96 6C52 4 8 16 5 38c-3 22 40 33 90 32 48-1 88-12 88-34C183 14 138 4 86 9"/></svg></span></h2></section>
<section class="rev"><div class="rev-t">''')
for n, img in reviews:
    w(f'<article><img src="{A}{img}.webp" alt=""><div class="rb"><div class="rn"><span>{n}</span>{STARS}</div><div class="rv"><svg viewBox="0 0 14 14" width="14" height="14"><circle cx="7" cy="7" r="7" fill="var(--ac)"/><path d="M4 7.200l2 2 4-4.200" fill="none" stroke="#fff" stroke-width="1.400" stroke-linecap="round" stroke-linejoin="round"/></svg>Verified purchase</div><p>"Customer review goes here. A real review of five lines from a verified buyer, in her own words, about what she tried before, what she noticed with the patches and how she feels about it now."</p><button type="button">Read More</button></div></article>')
w(f'''</div><button class="rev-a l" aria-label="Previous">{ARR_L}</button><button class="rev-a r" aria-label="Next">{ARR_R}</button></section>

<section class="sp5 wrap"><img src="{A}s5.webp" alt=""><div>
  <h2>Headline that <span>ends like this</span></h2>
  <p>A paragraph of four lines goes here. It introduces the patches and says what they do for the skin in plain words. It names the two or three things that make them different from what she has tried before, why that matters in her daily routine, and what she can expect to see. It ends with one short line that invites the reader to try them and see the difference for herself.</p>
  <div class="ft"><span>{ic(I_SPARK, 32, 1.3)}<b>Benefit one goes here</b></span><span>{ic(I_DROP, 32, 1.3)}<b>Benefit two here</b></span></div>
</div></section>
<section class="sp5 sp6 wrap"><div>
  <h2>How does it work?</h2>
  <p>One line that explains the idea behind the patches, in plain words for her.</p>
  <p>Two lines about what happens when you put the patch on: what the customer feels in the first minutes, what the patch does while she wears it, how long it stays on and what she does next.</p>
  <p>Two lines about the result: what the skin looks and feels like afterwards, how that changes with regular use, and why that makes her daily routine a little easier.</p>
  <div class="ft"><span>{ic(I_CLOCK, 32, 1.3)}<b>Benefit three goes here</b></span><span>{ic(I_SHIELD, 32, 1.3)}<b>Benefit four</b></span></div>
</div><img src="{A}s6.webp" alt=""></section>

<section class="tl"><div class="tl-in">
  <h2>What Should I Expect From Consistent Use of the Smooth Patches?</h2>
  <div class="tl-b"><span class="tl-l"></span>''')
for i, (lab, icn, hd, p, li) in enumerate(tl):
    lis = ''.join(f'<li>{x}</li>' for x in li)
    w(f'<div class="tl-r{" alt" if i % 2 else ""}"><span class="tl-n"></span><p class="tl-k">{lab}</p><div class="tl-c"><span class="tl-i">{ic(icn, 26, 1.3)}</span><h3>{hd}</h3><p>{p}</p>{"<ul>" + lis + "</ul>" if lis else ""}</div></div>')
w('''</div><p class="tl-f">Individual results may vary.</p>
</div></section>

<section class="sts wrap"><h2>Loved by customers. Backed by results.</h2><div class="sts-t">''')
for s in stats:
    w(f'<div><div class="n">00%</div><div class="t">{s}</div><div class="s">The source of this number goes here, over two lines</div></div>')
w(f'''</div></section>

<section class="cmp"><div class="wrap"><h2>Why Just Jenny?</h2>
<table><thead><tr><th></th><th>{LOGO}</th><th>Other patches</th></tr></thead><tbody>''')
for r in cmp_rows:
    w(f'<tr><td>{r}</td><td>{CHECK}</td><td>{NOPE}</td></tr>')
w('''</tbody></table></div></section>

<section class="ing"><h2>What's inside, and why your skin will love it</h2><p class="ing-p">Two lines that introduce the formula: what kind of patch it is and what the ingredients inside it are chosen for.</p>
<div class="ing-t">''')
for i, (n, t) in enumerate(ingr):
    w(f'<article><img src="{A}in{i + 1}.webp" alt=""><h3>{n}</h3><p>{t}</p></article>')
w(f'''</div><div class="ing-n"><button type="button" class="p" aria-label="Previous">{ARR_L}</button><i class="on"></i><i></i><button type="button" class="n" aria-label="Next">{ARR_R}</button></div></section>

<section class="faq wrap"><h2>Frequently asked questions</h2><ul>''')
for q in faq:
    w(f'<li><details><summary><span>{q}</span>{PLUS}</summary><p>Answer goes here.</p></details></li>')
w(f'''</ul></section>

<section class="why wrap"><div class="why-i" style="background-image:url({A}why.webp)"></div><div class="why-b">
  <h2>Why is Just Jenny the best choice?</h2>''')
for p, a, b in why:
    w(f'<div class="why-r"><span>{ic(p, 28, 1.4)}</span><div><div>{a}</div><p>{b}</p></div></div>')
w(f'''<a class="why-c" href="#top">Claim offer</a>
</div></section>
</main>

<footer class="ft-w">
  <div class="nl"><div class="wrap nl-in"><div><h2>A little more Just Jenny in your inbox.</h2><p>New arrivals, beauty tips, and little treats for your inbox.</p></div><form onsubmit="return false"><input type="email" placeholder="Your email" aria-label="Your email"><button type="submit">Sign up</button></form></div></div>
  <div class="wrap ft-m">
    <div class="ft-a">{LOGO}<p class="i"><strong>Just Jenny</strong> is a short brand line that goes here, over two lines.</p><p><strong>Company name</strong><br>Address line one<br>City, State and ZIP<br>Country</p><a class="m" href="#">hello@example.com</a>
      <div class="so"><svg viewBox="0 0 22 22" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.500"><rect x="3" y="3" width="16" height="16" rx="4.500"/><circle cx="11" cy="11" r="3.600"/><circle cx="15.600" cy="6.400" r=".7" fill="currentColor"/></svg><svg viewBox="0 0 22 22" width="22" height="22" fill="currentColor"><path d="M14.500 3c.3 2.300 1.600 3.700 3.800 3.900v2.700c-1.400.1-2.600-.3-3.800-1.100v5.300c0 6.300-7.300 7.300-9.300 3.300-1.500-3 .4-7.600 5.500-7v2.900c-.4-.1-.9-.1-1.400 0-1.500.4-2 1.500-1.700 2.700.5 1.800 3.900 2.300 3.900-1.600V3z"/></svg><svg viewBox="0 0 22 22" width="22" height="22" fill="currentColor"><path d="M12.500 20v-8h2.700l.4-3.100h-3.100V7c0-.9.300-1.500 1.600-1.500h1.700V2.700c-.3 0-1.300-.1-2.400-.1-2.400 0-4 1.400-4 4.100v2.200H6.700V12h2.700v8z"/></svg></div></div>
    <details class="ft-c" open><summary>Shop</summary><a href="#">Shop all</a><a href="#">Bestsellers</a><a href="#">Accessories</a><a href="#">Bundles</a><a href="#">Gift cards</a><a href="#">Sale</a></details>
    <details class="ft-c" open><summary>Customer care</summary><a href="#">Manage Your Subscription</a><a href="#">Track My Order</a><a href="#">Contact</a><a href="#">FAQs</a><a href="#">Shipping Policy</a><a href="#">Refund Policy</a></details>
  </div>
  <div class="wrap"><div class="ft-b"><button type="button" class="cty">United States (USD $) <svg viewBox="0 0 10 6" width="10" height="6" fill="none" stroke="currentColor" stroke-width="1.100"><path d="M1 1l4 4 4-4"/></svg></button><div class="lk"><a href="#">Privacy policy</a><a href="#">Terms of service</a><a href="#">Cookie policy</a></div><div class="cp"><span>© 2026 Just Jenny.</span><span class="pm"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></div></div></div>
</footer>

<button class="side" type="button"><span>Holiday sale up to 60% off</span><b>×</b></button>
<div class="stick"><img src="{A}g1.webp" alt=""><div><b>{NAME}</b><span><strong id="stNow">$49</strong> <s id="stWas">$118</s></span></div><a href="#top">Shop now</a></div>
<script src="/smoothpatches/sp.js?v=3" defer></script>
</body>
</html>''')
open(D + 'index.html', 'w').write('\n'.join(h))
print('ok', len('\n'.join(h)))
