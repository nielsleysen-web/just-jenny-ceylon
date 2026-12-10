# Builds dailytwo/2/index.html (shop.getjustjenny.com/2) from offer A, with its own content file 2/content.json.
import os, shutil
D = os.path.dirname(os.path.abspath(__file__)) + '/'
s = open(D + 'index.html').read()
for o, n in [('<meta name="pageid" content="offer-a">', '<meta name="pageid" content="v2">'),
             ('window.JJ_CONTENT_URL="/dailytwo/content.json"', 'window.JJ_CONTENT_URL="/dailytwo/2/content.json"')]:
    assert o in s, o; s = s.replace(o, n, 1)
if '<meta name="robots" content="noindex">' not in s:
    s = s.replace('</head>', '<meta name="robots" content="noindex"></head>', 1)
os.makedirs(D + '2', exist_ok=True)
open(D + '2/index.html', 'w').write(s)
if not os.path.exists(D + '2/content.json'):
    shutil.copy(D + 'content.json', D + '2/content.json')
print('v2 ok')
