// node big_srt.js big/baNNN.js out.srt — caption file from the episode's on-screen text (RUNBOOK 0u item 6).
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [ep, out] = process.argv.slice(2); const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/big.html'); await p.addScriptTag({ path: path.resolve(ep) });
  const rows = await p.evaluate(() => EP.scenes.map((s, i) => [s.t0, s.t1, EP.spec.beats[i]]));
  const clean = t => String(t || '').replace(/<br>/g, ' ').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
  const cues = [];
  for (const [a, c, bt] of rows) {
    const add = (s, e, t) => { t = clean(t); if (t) cues.push([s, e, t]); };
    if (bt.k === 'theme') add(a, c, `Piggu & Sikka. Big Adventure ${bt.no}: ${bt.title}`);
    else if (['coldopen', 'say', 'win'].includes(bt.k)) add(a, c, bt.text);
    else if (bt.k === 'card') add(a, c, bt.text + ' ' + (bt.sub || ''));
    else if (bt.k === 'door' || bt.k === 'spot') { const m = a + (c - a) * 0.62; add(a, m, `${bt.k === 'door' ? 'Choose the door! ' : 'Spot the difference! '}${bt.q}`); add(m, c, bt.explain); }
    else if (bt.k === 'shop') { const m = a + (c - a) * 0.55; add(a, m, `${bt.label}: ${bt.q} Budget: ${bt.budget} coins.`); add(m, c, bt.explain); }
    else if (bt.k === 'quiz' || bt.k === 'memory') { const per = (c - a) / bt.qs.length; bt.qs.forEach((q, i) => { const s = a + i * per; add(s, s + per * .6, `${q.q} ${q.opts.map((o, j) => 'AB'[j] + ': ' + o).join(' or ')}`); add(s + per * .6, s + per, q.explain); }); }
    else if (bt.k === 'move') add(a, c, 'Move break! Stand up and jump every time you see the golden coin!');
    else if (bt.k === 'stars') add(a, c, `Count your stars! Did you get all ${bt.total}? You are a Money Star!`);
    else if (bt.k === 'lesson') add(a, c, `${bt.text} Next Big Adventure: ${bt.next}`);
  }
  const ts = x => { const ms = Math.round(x * 1000); const h = Math.floor(ms / 3600000), m = Math.floor(ms / 60000) % 60, s = Math.floor(ms / 1000) % 60; return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(ms % 1000).padStart(3, '0')}`; };
  fs.writeFileSync(out, cues.map(([s, e, t], i) => `${i + 1}\n${ts(s)} --> ${ts(e - .05)}\n${t}\n`).join('\n'));
  console.log(cues.length, 'cues'); await b.close();
})();
