import sys;m=__import__(sys.argv[1]);p_=sys.argv[2]
from playwright.sync_api import sync_playwright
F=m.F;z=[n for n in m.__dict__ if n.startswith(p_)]
h=f'<meta charset=utf-8><style>@font-face{{font-family:YS;src:url(file://{F}young-serif-latin-400-normal.woff2)}}@font-face{{font-family:IS;font-weight:500 700;src:url(file://{F}instrument-sans-latin-600-normal.woff2)}}body{{margin:0;background:{m.LL};display:grid;grid-template-columns:repeat(6,330px);gap:30px 10px}}svg{{overflow:visible}}</style>'
h+=''.join(f'<div style="padding:8px"><svg width=310 height=207 viewBox="0 0 960 640">{getattr(m,n)()}</svg><br><small>{n}</small></div>' for n in z)
if len(sys.argv)>3:h+=''.join(f'<div style="padding:8px"><svg width=150 height=130 viewBox="0 0 270 234">{m.I[n]()}</svg><small>{n}</small></div>' for n in sys.argv[3].split(','))
open('/tmp/z.html','w').write(h);print(len(z))
with sync_playwright() as p:
    g=p.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport=dict(width=2040,height=1000));g.goto('file:///tmp/z.html');g.evaluate('document.fonts.ready');g.screenshot(path='/tmp/z.png',full_page=True)
