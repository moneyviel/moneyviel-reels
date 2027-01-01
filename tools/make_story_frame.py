"""Instagram/Facebook Story frame 1080x1920 with the real MoneyViel logo (same look as make_card.py).
usage: python3 make_story_frame.py out.jpg spec.json
spec: {"label":"QUICK QUESTION","q":"Question text (use | for line breaks)","opts":["A text","B text","C text"],
       "answer":1 or null, "why":"one line (| breaks)", "foot":"Full quiz: moneyviel.com"}
Text stays inside y 260-1600 (Story UI covers the top and bottom)."""
import sys, os, json, html, base64
from playwright.sync_api import sync_playwright
out, spec = sys.argv[1], json.load(open(sys.argv[2]))
D = os.path.dirname(os.path.abspath(__file__)); e = html.escape
f64 = lambda n: base64.b64encode(open(os.path.join(D, 'longform', n), 'rb').read()).decode()
logojs = open(os.path.join(D, 'logo.js')).read()
br = lambda s: '<br>'.join(e(x.strip()) for x in s.split('|'))
ans = spec.get('answer')
opts = ''.join(
    f'<div class="op {"ok" if ans == i else ("no" if ans is not None and i not in spec.get("also_ok", []) else "")}"><b>{"✓" if ans == i else "ABC"[i]}</b><span>{e(o)}</span></div>'
    for i, o in enumerate(spec.get('opts', [])))
why = f'<div class=why>{br(spec["why"])}</div>' if spec.get('why') else ''
h = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Q;src:url(data:font/ttf;base64,{f64('Quicksand.ttf')});font-weight:300 700}}
@font-face{{font-family:P;src:url(data:font/ttf;base64,{f64('Poppins-Bold.ttf')});font-weight:700}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden}}
body{{background:linear-gradient(165deg,#1B1640 0%,#2a1f6e 55%,#3B2A9A 100%);position:relative;font-family:P,sans-serif;color:#fff}}
.o{{position:absolute;border-radius:50%;background:rgba(255,255,255,.05)}}
#lg{{position:absolute;top:270px;left:0;right:0;text-align:center}}#lg img{{height:92px}}
#c{{position:absolute;left:80px;right:80px;top:430px}}
.l{{display:inline-block;background:#FFB020;color:#1B1640;border-radius:999px;padding:12px 30px;font-size:30px;letter-spacing:4px}}
.q{{font-size:60px;line-height:1.18;margin:30px 0 40px;text-shadow:0 4px 18px rgba(0,0,0,.3)}}
.op{{display:flex;align-items:center;gap:30px;background:#fff;color:#1B1640;border-radius:28px;padding:30px 36px;margin-bottom:26px;font-size:54px;border:6px solid #fff}}
.op b{{background:#5B3FD6;color:#fff;border-radius:50%;width:76px;height:76px;flex:none;display:flex;align-items:center;justify-content:center;font-size:42px}}
.op span{{flex:1}} .op i{{font-style:normal;font-size:60px}}
.op.ok{{border-color:#22c55e;background:#eafff1;transform:scale(1.03)}} .op.ok b{{background:#22c55e}}
.op.no{{opacity:.45}}
.why{{margin-top:30px;font-size:46px;line-height:1.25;color:#FFE08A}}
#f{{position:absolute;top:1545px;left:0;right:0;text-align:center}}
#f span{{background:#fff;color:#5B3FD6;font-family:Q;font-weight:700;font-size:42px;border-radius:999px;padding:16px 44px}}
.n{{position:absolute;top:1632px;left:0;right:0;text-align:center;font-family:Q;font-weight:700;font-size:30px;opacity:.9}}
</style><body><div class=o style="width:520px;height:520px;left:-200px;top:900px"></div><div class=o style="width:380px;height:380px;right:-140px;top:300px"></div>
<div id=lg><img id=li></div><div id=c><div class=l>{e(spec['label'])}</div><div class=q>{br(spec['q'])}</div>{opts}{why}</div>
<div id=f><span>{e(spec.get('foot','moneyviel.com'))}</span></div><div class=n>{e(spec.get('note','Assumed rates, for learning only. Not financial advice.'))}</div>
<script>{logojs}
(async()=>{{await document.fonts.load('700 104px Q');await document.fonts.load('700 80px P');const r=await mvDrawLogo('Q',true);document.getElementById('li').src=r.logo.toDataURL();window.done=1;}})();</script></body>"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(h)
    pg.wait_for_function('window.done===1'); pg.wait_for_timeout(400)
    pg.screenshot(path=out, type='jpeg', quality=92); b.close()
