# Dummy variant B (offer test preview): /dailytwo/b/ — built from the live page
import re, os
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/index.html').read()
i=s.index('<label class="bd'); j=s.index('</label>',s.index('name="b" value="3"'))+8
old=s[i:j]
keep=re.findall(r'<span class="bots n\d ed-img">.*?</span>(?=<span class="bt2">)',old,flags=re.S)
assert len(keep)==3
IMG='<img src="/dailytwo/assets/bottle1.webp" alt="">'
def card(v,cls,name,free,n,pop):
    return (f'<label class="bd bb {cls}"><input type="radio" name="b" value="{v}"{" checked" if pop else ""}><span class="bc">'
      +('<span class="mp">Most Popular</span>' if pop else '')
      +f'<span class="in">{keep[v-1].replace("<span class=\"bots","<span style=\"display:none\" class=\"bots")}<span class="bb-b n{n}">'+IMG*n+'</span>'
      +f'<span class="bt">{"<span class=nm>"+name+"</span>"}{"<em class=fr>FREE</em>" if free else ""}<b data-price="{v}"></b><s data-was="{v}"></s></span></span></span></label>')
new=card(1,'','Buy One',False,1,False)+card(2,'pop','Buy 1 Get 1',True,2,True)+card(3,'val','Buy 2 Get 2',True,4,False)
s=s[:i]+new+s[j:]
s=s.replace("prices:{1:29.95,2:54.95,3:74.95}","prices:{1:39.95,2:39.95,3:79.95}").replace("was:{1:60,2:120,3:180}","was:{1:49.95,2:99.90,3:199.80}")
css='''<style>.bds{display:grid!important;grid-template-columns:repeat(3,1fr)!important;gap:8px!important;align-items:stretch!important;margin-top:22px}
.bd.bb .bc{padding:0!important;overflow:hidden;border-width:2px;border-radius:14px;height:auto!important}
.bd.bb .mp{display:block;background:var(--b);color:#fff;font-weight:800;font-size:15px;text-align:center;padding:6px}
.bd.bb .in{display:grid;grid-template-columns:46% 54%;align-items:center;padding:12px 4px 12px 2px;flex:1}.bd.bb .bc{display:flex!important;flex-direction:column}.bd.bb:not(.pop) .bc{margin-top:31px;height:calc(100% - 31px)!important}
.bb-b{display:flex;justify-content:center;align-items:flex-end}.bb-b img{height:74px;margin:0 -10px;filter:drop-shadow(0 3px 3px #0002)}
.bb-b.n4 img{height:56px;margin:0 -13px}.bb-b.n4 img:nth-child(2),.bb-b.n4 img:nth-child(3){height:66px;position:relative;z-index:1}
.bd.bb .bt{display:flex;flex-direction:column;align-items:center;text-align:center}
.bd.bb .nm{font-weight:800;font-size:16px;line-height:1.15}.bd.bb .fr{font-style:normal;font-weight:800;color:var(--b);font-size:18px;line-height:1.1}
.bd.bb b{font-size:20px;font-weight:800;margin-top:6px;color:var(--i)}.bd.bb s{color:#8a8ca8;font-size:14px}
.unl{display:none!important}.bd.bb .mp{font-size:13px;padding:6px 4px}
.bb-b.n4 img{height:48px;margin:0 -12px}.bb-b.n4 img:nth-child(2),.bb-b.n4 img:nth-child(3){height:56px}.bb-b img{height:66px}
.abtag{position:fixed;left:10px;bottom:10px;z-index:99;background:#15174A;color:#fff;font:700 12px Figtree;padding:6px 10px;border-radius:8px;opacity:.85}.bd.bb .nm{font-size:clamp(10px,2.9vw,16px)!important;white-space:nowrap}.bd.bb .fr{font-size:clamp(12px,3.6vw,18px)!important}.bd.bb b{font-size:clamp(13px,4vw,20px)!important;margin-top:4px}.bd.bb s{font-size:clamp(10px,3vw,14px)!important}@media(min-width:900px){.bd.bb .nm{font-size:15px!important}.bd.bb .fr{font-size:16px!important}.bd.bb b{font-size:18px!important}.bd.bb s{font-size:13px!important}}.bb-b img{height:clamp(46px,14vw,70px)!important;margin:0 -8px!important}.bb-b.n4 img{height:clamp(34px,10vw,50px)!important;margin:0 -10px!important}.bb-b.n4 img:nth-child(2),.bb-b.n4 img:nth-child(3){height:clamp(40px,12vw,58px)!important}</style>'''
s=s.replace('</head>',css+'</head>',1)
s=s.replace('<meta name="robots"','<meta name="x"') 
s=s.replace("new URL('https://checkout.getjustjenny.com/en/hemorrhoids')","new URL('https://checkout.getjustjenny.com/en/hemorrhoids-b')")
assert 'en/hemorrhoids-b' in s
assert '<meta name="pageid" content="offer-a">' in s
s=s.replace('<meta name="pageid" content="offer-a">','<meta name="pageid" content="offer-b">')
# Meta pixel: offer B bundles hold 1 / 2 / 4 bottles (num_items for InitiateCheckout)
assert "window.JJ_PID='10759731052810';" in s
s=s.replace("window.JJ_PID='10759731052810';","window.JJ_PID='10759731052810';window.JJ_QTY={1:1,2:2,3:4};",1)
os.makedirs(D+'/b',exist_ok=True); open(D+'/b/index.html','w').write(s); print('B ok')
