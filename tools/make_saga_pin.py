"""Story-saga Pinterest pin, 1000x1500 (rendered at 2x = 2000x3000), same layout as the wedding saga:
navy header band, cream body with a left accent rule, episode badge + title, Previously line, scene,
story text, yellow 'Your call' question box, cliffhanger, navy footer with the MoneyViel logo.
usage: python3 tools/make_saga_pin.py state/pinterest_saga.json <story index> <pin id|all> <out dir>
Per-saga accent colour + motif emoji come from the saga JSON ('accent_hex', 'motif_emoji')."""
import sys, os, json, html, base64
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__))
e = html.escape
saga_file, idx, which, outdir = sys.argv[1:5]
S = json.load(open(saga_file))['stories'][int(idx)]
ACC = S.get('accent_hex', '#E9B949'); MOT = S.get('motif_emoji', '📒')
SERIES = S.get('series_name', S['story'])
f64 = lambda n: base64.b64encode(open(os.path.join(D, 'longform', n), 'rb').read()).decode()
logojs = open(os.path.join(D, 'logo.js')).read()
FONTS = f"""@font-face{{font-family:Q;src:url(data:font/ttf;base64,{f64('Quicksand.ttf')});font-weight:300 700}}
@font-face{{font-family:P;src:url(data:font/ttf;base64,{f64('Poppins-Bold.ttf')});font-weight:700}}"""

def page(p):
    prev = f'<div class=prev>{e(p["previously"])}</div>' if p.get('previously') else ''
    cliff = f'<div class=cl>{e(p["cliffhanger"])}</div>' if p.get('cliffhanger') else ''
    return f"""<!doctype html><meta charset=utf-8><style>{FONTS}
*{{box-sizing:border-box}}html,body{{margin:0;width:1000px;height:1500px;overflow:hidden}}
body{{background:#FFFCF3;font-family:Q,sans-serif;color:#1b1340;position:relative}}
#hd{{position:absolute;left:0;right:0;top:0;height:150px;background:#1b1340;display:flex;align-items:center;padding:0 56px;justify-content:space-between}}
#hd .s{{color:{ACC};font-family:P;font-size:25px;letter-spacing:5px}}
#hd .m{{width:104px;height:104px;border-radius:50%;background:{ACC};display:flex;align-items:center;justify-content:center;font-size:58px;box-shadow:0 0 0 6px rgba(255,255,255,.12)}}
#rule{{position:absolute;left:56px;top:190px;bottom:190px;width:6px;border-radius:3px;background:{ACC}}}
#c{{position:absolute;left:96px;right:60px;top:186px;bottom:186px;display:flex;flex-direction:column;justify-content:center;gap:var(--g)}}
.bd{{align-self:flex-start;background:{ACC};color:#1b1340;font-family:P;font-size:26px;letter-spacing:2px;padding:10px 26px;border-radius:999px}}
.sn{{font-family:Q;font-weight:700;font-size:24px;letter-spacing:3px;color:#5B3FD6;text-transform:uppercase}}
h1{{margin:0;font-family:P;font-size:var(--t);line-height:1.1;letter-spacing:-.5px;color:#1b1340;text-wrap:balance}}
.prev{{font-size:calc(var(--b)*.8);font-weight:600;font-style:italic;color:#6b6585;line-height:1.3}}
.sc{{font-size:calc(var(--b)*.86);font-weight:700;color:#5B3FD6;line-height:1.32}}
.tx{{font-size:var(--b);font-weight:600;line-height:1.38}}
.q{{background:#FFE08A;border-radius:22px;padding:26px 30px;border-left:10px solid {ACC}}}
.q .k{{font-family:P;font-size:22px;letter-spacing:3px;color:#8a5a00;margin-bottom:8px}}
.q .v{{font-family:P;font-size:calc(var(--b)*1.05);line-height:1.25;color:#1b1340}}
.cl{{font-family:P;font-size:calc(var(--b)*.9);line-height:1.28;color:#1b1340}}
#ft{{position:absolute;left:0;right:0;bottom:0;height:150px;background:#1b1340;display:flex;align-items:center;justify-content:space-between;padding:0 56px}}
#ft img{{height:62px}}#ft .u{{color:#fff;font-family:Q;font-weight:700;font-size:28px;text-align:right;line-height:1.3}}
#ft .u small{{display:block;color:#b9b3d6;font-size:19px;font-weight:600}}
</style><body>
<div id=hd><div class=s>MR. HOOT'S MONEY STORIES</div><div class=m>{MOT}</div></div><div id=rule></div>
<div id=c><div class=bd>{e(p['badge'])}</div><div class=sn>{e(SERIES)}</div><h1>{e(p['title'])}</h1>{prev}
<div class=sc>{MOT} {e(p['scene'])}</div><div class=tx>{e(p['text']).replace(chr(10),'<br>')}</div>
<div class=q><div class=k>YOUR CALL 🤔</div><div class=v>{e(p['question'])}</div></div>{cliff}</div>
<div id=ft><img id=li><div class=u>moneyviel.com<small>Characters are fictional · Education only</small></div></div>
<script>{logojs}
(async()=>{{await document.fonts.load('700 60px Q');await document.fonts.load('700 60px P');
const r=await mvDrawLogo('Q',true);document.getElementById('li').src=r.logo.toDataURL();
const c=document.getElementById('c');let t=72,b=33,g=24;
const set=()=>{{c.style.setProperty('--t',t+'px');c.style.setProperty('--b',b+'px');c.style.setProperty('--g',g+'px')}};set();
while(c.scrollHeight>c.clientHeight && b>22){{t-=2;b-=1;g=Math.max(14,g-1);set()}}
window.fit=(c.scrollHeight<=c.clientHeight);window.sizes=[t,b];window.done=1;}})();</script></body>"""

os.makedirs(outdir, exist_ok=True)
pins = S['pins'] if which == 'all' else [x for x in S['pins'] if x['id'] == which]
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for p in pins:
        pg = br.new_page(viewport={'width': 1000, 'height': 1500}, device_scale_factor=2)
        pg.set_content(page(p)); pg.wait_for_function('window.done===1'); pg.wait_for_timeout(300)
        fit, sizes = pg.evaluate('[window.fit, window.sizes]')
        out = os.path.join(outdir, f"{S.get('slug','saga')}-{p['id'].lower()}.jpg")
        pg.screenshot(path=out, type='jpeg', quality=90); pg.close()
        print(p['id'], 'fit' if fit else 'OVERFLOW', sizes, out)
    br.close()
