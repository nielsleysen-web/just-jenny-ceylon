# Builds hearback-en/index.html (shop.getjustjenny.com/Hearback/Adv/Eng) + editor.
# Design "A · Redactioneel magazine". Tekst = Niels' Engelse tekst uit de NeuroTone-editor (source_texts.json), woord voor woord.
import os, json, html
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/hearback-en/assets/'
V = 12
PDP = '/Hearback'  # relatief: funnel blijft op hetzelfde domein (shop.getjustjenny.com óf try.justjennybeauty.com)
T = json.load(open(D + 'source_texts.json'))
def t(path): return html.escape(T[path], quote=False)
def p(n): return T[f'div>main>p:nth-of-type({n})']
def P(*ns): return ''.join(f'<p>{html.escape(p(n), quote=False)}</p>' for n in ns)
def H2(n): return t(f'div>main>h2:nth-of-type({n})')
BR = 'Ear Care Drops™'
def link_brand(s, cls='lk'):
    return html.escape(s, quote=False).replace(BR, f'<a class="{cls}" href="{PDP}">{BR}</a>', 1)
def im(name, ratio, cls=''):
    return f'<div class="ed-img {cls}" style="background-image:url({A}{name}.webp);aspect-ratio:{ratio}"></div>'
CTA_TXT = t('div>main>div:nth-of-type(8)>a')
def CTA(): return f'<div class="cta"><a class="btn" href="{PDP}">{CTA_TXT} <span aria-hidden="true">→</span></a></div>'
CHECK = '<svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true"><circle cx="8" cy="8" r="8" fill="#1e8a4c"/><path d="M4.5 8.3l2.2 2.2 4.8-4.8" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

p59 = T['div>main>p:nth-of-type(59)'].split('\n')
buy1 = html.escape(p59[0], quote=False).replace(BR, f'<a class="lk2" href="{PDP}">{BR}</a>', 1).replace('HERE', f'<a class="lk2" href="{PDP}">HERE</a>', 1).replace('manufacturer’s official website', f'<a class="lk2" href="{PDP}">manufacturer’s official website</a>', 1)
buy2 = html.escape([x for x in p59[1:] if x.strip()][0], quote=False)
p49 = html.escape(p(49), quote=False).replace('the official website', f'<a class="lk2" href="{PDP}">the official website</a>', 1)

TREE = [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]
UP = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#3c3c3c" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M7 10v11H3V10h4zm0 0l4-8c1.7 0 3 1.3 3 3v3h5.2c1.3 0 2.2 1.2 1.9 2.4l-1.8 8A2 2 0 0 1 17.4 21H7"/></svg>'
DOWN = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#3c3c3c" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true" style="transform:rotate(180deg)"><path d="M7 10v11H3V10h4zm0 0l4-8c1.7 0 3 1.3 3 3v3h5.2c1.3 0 2.2 1.2 1.9 2.4l-1.8 8A2 2 0 0 1 17.4 21H7"/></svg>'
R_LIKE = '<i class="rx" style="background:#1877f2"><svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true"><path fill="#fff" d="M5 7v7H2.5V7H5zm0 0l2.6-5c1 0 1.8.8 1.8 1.8V6h3.2c.8 0 1.4.8 1.2 1.5l-1.1 5c-.1.6-.7 1-1.3 1H5"/></svg></i>'
R_LOVE = '<i class="rx" style="background:#f33e58"><svg viewBox="0 0 16 16" width="11" height="11" aria-hidden="true"><path fill="#fff" d="M8 14s-5.5-3.3-5.5-7A3 3 0 0 1 8 5.2 3 3 0 0 1 13.5 7c0 3.7-5.5 7-5.5 7z"/></svg></i>'
R_CARE = '<i class="rx" style="background:#f7b125;font-size:11px;line-height:18px">🤗</i>'
RX = [R_LIKE + R_LOVE + R_CARE, R_LIKE + R_LOVE, R_LIKE, R_LIKE + R_LOVE, R_LIKE]
def cm(i, reply, has_reply=False):
    rx = RX[i % len(RX)]
    return (f'<div class="cm{" rp" if reply else ""}">{im("av-ph", "1/1", "cm-av")}<div class="cm-b">'
            f'<div class="cm-h"><b class="cm-n">Name Surname</b><span class="cm-dot">·</span><span class="cm-time">3d</span></div>'
            f'<p class="cm-t">Comment text {i}</p>'
            f'<div class="cm-a">{UP}{DOWN}<span class="cm-r">Reply</span><span class="cm-rx">{rx}<span class="cm-c">0</span></span></div>'
            + ('<button class="cm-v" type="button" onclick="jjRep(this)"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3.5 6l4.5 4.5L12.5 6" fill="none" stroke="#4a4a4a" stroke-width="2" stroke-linecap="round"/></svg>View 1 reply</button>' if has_reply else '')
            + '</div></div>')
COMMENTS = ('<section class="cms"><h3 class="cms-h">Comments</h3><div class="cms-in">Add a comment...</div>'
            + ''.join(cm(i + 1, r, i + 1 < len(TREE) and TREE[i + 1] == 1 and not r) for i, r in enumerate(TREE)) + '</section>')

article = f'''
<div class="crumb">{t('div>main>div:nth-of-type(1)')}</div>
<h1>{t('div>main>h1')}</h1>
<div class="by"><div class="av ed-img" style="background-image:url({A}author.webp)"></div><div><div class="by-n">[Author name, title]</div><div class="by-d">Dec 11, 2026 · 4 min read</div></div></div>
{im('hero', '1176/688', 'art-img')}
<p class="lead">{html.escape(p(1), quote=False)}</p>
{P(2,3,4,5,6,7,8,9,10,11,12,13,14,15)}
<h2>{H2(1)}</h2>
{P(16,17,18,19)}
<blockquote class="pq"><p>{html.escape(p(20), quote=False)}</p></blockquote>
<figure class="fig">{im('cells', '1200/658', 'fig-img')}</figure>
<div class="mk"><h2>{H2(2)}</h2>{P(21,22,23,24)}</div>
<div class="mk"><h2>{H2(3)}</h2>{P(25,26,27,28,29)}</div>
{im('split', '1200/476', 'art-img')}
<h2>{H2(4)}</h2>
<p>{link_brand(p(30))}</p>
{P(31,32,33,34)}
<div class="pcard">
  {im('product', '1088/725', 'pc-img')}
  <div class="pc-b">
    <div class="pc-n">{BR}</div>
    <ul class="pc-l">
      <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(1)>span')}</span></li>
      <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(2)>span')}</span></li>
      <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(4)>span')}</span></li>
    </ul>
    <a class="btn full" href="{PDP}">{t('div>aside>div>a')} <span aria-hidden="true">→</span></a>
  </div>
</div>
<h2>{H2(5)}</h2>
{P(35,36)}
<p>{link_brand(p(37))}</p>
{P(38,39,40,41)}
<p>{link_brand(p(42), 'lk2')}</p>
{P(43,44,45,46,47,48)}
<p>{p49}</p>
{im('drop', '1200/503', 'art-img')}
<h2>{H2(6)}</h2>
{P(50,51,52,53,54,55)}
<p>{link_brand(p(56))}</p>
{P(57,58)}
<h2>{H2(7)}</h2>
<p>{buy1}</p>
<p>{buy2}</p>
{CTA()}
<div class="offer">
  <span class="tag">{t('div>main>div:nth-of-type(9)>h3')}</span>
  <p>Ever since <b>{BR}</b> was recommended by <span>[source of recommendation]</span>, it has become a real trend in both the USA and the UK, spreading rapidly across social media. Demand has surged, and stocks have sold out in record time.</p>
  <p class="off-big">{html.escape(T['div>main>div:nth-of-type(9)>p:nth-of-type(2)'], quote=False).replace('50% OFF + FREE SHIPPING', '<b>50% OFF + FREE SHIPPING</b>')}</p>
  {CTA()}
  <p class="off-ps">{html.escape(T['div>main>div:nth-of-type(9)>p:nth-of-type(3)'], quote=False).replace('NOT', '<b>NOT</b>', 1)}</p>
</div>
{COMMENTS}
{CTA()}
'''

side = f'''<aside class="side"><div class="sb">
  <div class="sb-t">{t('div>aside>div>div:nth-of-type(1)')}</div>
  {im('product', '1088/725', 'sb-img')}
  <div class="sb-n">{t('div>aside>div>div:nth-of-type(4)')}</div>
  <div class="sb-r"><span class="st">★★★★★</span> <span>0.0/5 | 0 reviews</span></div>
  <ul>
    <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(1)>span')}</span></li>
    <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(2)>span')}</span></li>
    <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(3)>span')}</span></li>
    <li>{CHECK}<span>{t('div>aside>div>ul>li:nth-of-type(4)>span')}</span></li>
  </ul>
  <a class="btn full" href="{PDP}">{t('div>aside>div>a')} <span aria-hidden="true">→</span></a>
</div></aside>'''

sticky = f'''<div class="stk" id="stk">{im('product', '1/1', 'stk-img')}<div class="stk-t"><b>{BR}</b><span>50% OFF + FREE SHIPPING</span></div><a class="btn" href="{PDP}">{t('div>aside>div>a')}</a></div>'''

src = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tinnitus | Health &amp; Wellness</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/hearback-en/hb.css?v={V}">
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');document.addEventListener('DOMContentLoaded',function(){{if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init',location.hostname.slice(-19)==='justjennybeauty.com'?'595625809809184':'2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{{content_type:'product',content_name:'Ear Care Drops',currency:'USD'}})}});</script>
</head><body>
<header class="mast"><div class="mast-in"><a class="logo" href="#" aria-label="Health Today"><span class="ed-img logo-img" style="background-image:url({A}logo2.webp)"></span></a></div><div class="prog"><i id="prog"></i></div></header>
<div class="wrap"><main class="art">{article}</main>{side}</div>
<script>document.addEventListener('click',function(e){{if(window.JJ_EDITOR)return;var t=e.target.closest('.art-img,.fig-img,.pc-img,.sb-img,.stk-img');if(!t)return;var a=document.querySelector('a.btn[href*="/Hearback"]');location.href=a?a.href:'{PDP}'}});function jjRep(e){{e.classList.toggle('on');var n=e.closest('.cm').nextElementSibling;if(n)n.classList.toggle('open')}}(function(){{var b=document.getElementById('prog'),s=document.getElementById('stk'),pc=document.querySelector('.pcard');function f(){{var h=document.documentElement,m=h.scrollHeight-h.clientHeight;b.style.width=(m>0?h.scrollTop/m*100:0)+'%';if(s&&pc){{var r=pc.getBoundingClientRect();s.classList.toggle('on',r.top<window.innerHeight*0.2)}}}}addEventListener('scroll',f,{{passive:true}});f()}})();</script>
<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>
</body></html>'''

CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/hearback-en/content.json";window.JJ_ASSET_BASE="/hearback-en/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="hearback-en/";window.JJ_LIVE_URL=location.origin+"/Hearback/Adv/Eng";window.JJ_READY_SEL=".offer";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg5"></script>\n')
if not os.path.exists(D + 'content.json'):
    open(D + 'content.json', 'w').write('{}')
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'index.html', 'w').write(src.replace('</head>', LIVE + '</head>', 1))
open(D + 'editor/index.html', 'w').write(src.replace('<title>Tinnitus | Health &amp; Wellness</title>', '<title>HearBack advertorial – Edit &amp; publish</title>').replace('<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n', '').replace('</head>', ED + '</head>', 1))
print('ok')
