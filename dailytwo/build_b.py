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
css='''<style>.bds{display:grid!important;grid-template-columns:1fr!important;gap:10px!important}
.bd.bb .bc{padding:0!important;overflow:hidden;border-width:2px;border-radius:14px;height:auto!important}
.bd.bb .mp{display:block;background:var(--b);color:#fff;font-weight:800;font-size:15px;text-align:center;padding:6px}
.bd.bb .in{display:grid;grid-template-columns:40% 60%;align-items:center;padding:10px 10px;min-height:0}
.bb-b{display:flex;justify-content:center;align-items:flex-end}.bb-b img{height:74px;margin:0 -10px;filter:drop-shadow(0 3px 3px #0002)}
.bb-b.n4 img{height:56px;margin:0 -13px}.bb-b.n4 img:nth-child(2),.bb-b.n4 img:nth-child(3){height:66px;position:relative;z-index:1}
.bd.bb .bt{display:flex;flex-direction:column;align-items:center;text-align:center}
.bd.bb .nm{font-weight:800;font-size:17px;line-height:1.1}.bd.bb .fr{font-style:normal;font-weight:800;color:var(--b);font-size:18px;line-height:1.1}
.bd.bb b{font-size:20px;font-weight:800;margin-top:6px;color:var(--i)}.bd.bb s{color:#8a8ca8;font-size:14px}
.u[data-u="1"],.u[data-u="2"],.pl2{display:none!important}.ui{grid-template-columns:1fr!important;justify-items:center}
@media(max-width:899px){.bds{grid-template-columns:1fr!important}.bd.bb .in{grid-template-columns:40% 60%;min-height:0;padding:12px 10px}.bb-b img{height:70px}.bb-b.n4 img{height:54px}.bb-b.n4 img:nth-child(2),.bb-b.n4 img:nth-child(3){height:62px}}
.abtag{position:fixed;left:10px;bottom:10px;z-index:99;background:#15174A;color:#fff;font:700 12px Figtree;padding:6px 10px;border-radius:8px;opacity:.85}</style>'''
s=s.replace('</head>',css+'</head>',1).replace('</body>','<div class="abtag">Preview: offer B</div></body>',1)
s=s.replace('<meta name="robots"','<meta name="x"') 
s=s.replace('<head>','<head><meta name="robots" content="noindex">',1)
os.makedirs(D+'/b',exist_ok=True); open(D+'/b/index.html','w').write(s); print('B ok')
