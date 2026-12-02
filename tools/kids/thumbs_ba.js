// node thumbs_ba.js big/baNNN.js out_prefix  — makes 2 thumbnail options (2560x1440) for a Big Adventure, using the episode's world + cast.
// Each option: {world, words, sub, moods, prop} in spec.thumbs (2 entries).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [ep, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 4/3 });
  await p.goto('file://' + __dirname + '/big.html'); await p.addScriptTag({ path: path.resolve(ep) }); await p.evaluate(() => document.fonts.ready);
  const n = await p.evaluate(() => EP.spec.thumbs.length);
  for (let i = 0; i < n; i++) {
    await p.evaluate((i) => { const T = EP.spec.thumbs[i]; const S = document.getElementById('stage');
      const ch = (k, x, y, s, m) => svgc(CH[k].d(m), x, y, s);
      S.innerHTML = WORLD[T.world](3.3, 0) + `<div class="abs" style="inset:0;background:radial-gradient(circle at 30% 70%,rgba(255,255,255,0) 40%,rgba(30,20,60,.35))"></div>`
        + (T.prop ? `<div class="abs" style="left:${T.px||1180}px;top:${T.py||380}px;font-size:${T.ps||420}px;line-height:1;filter:drop-shadow(0 14px 10px rgba(0,0,0,.3))">${T.prop}</div>` : '')
        + ch('piggu', 60, 330, 3.6, T.moods.piggu) + ch('sikka', 700, 640, 2.0, T.moods.sikka)
        + `<div class="big" style="left:60px;right:auto;width:1240px;text-align:left;top:40px;font-size:150px;color:${T.col||'#ff3d7a'};-webkit-text-stroke:0;text-shadow:-8px -8px 0 #fff,8px -8px 0 #fff,-8px 8px 0 #fff,8px 8px 0 #fff,0 10px 0 #fff,0 -10px 0 #fff,10px 0 0 #fff,-10px 0 0 #fff,0 18px 18px rgba(0,0,0,.35)">${T.words}</div>`
        + `<div class="abs" style="right:40px;top:30px;width:420px;background:rgba(255,255,255,.92);border-radius:40px;padding:10px 20px">${kidsLogo({w:380})}</div>`;
    }, i);
    await p.screenshot({ path: `${out}-${i + 1}.png` });
  }
  await b.close();
})();
