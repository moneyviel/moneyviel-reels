// render only frames in [a,b) of a Big Adventure (same spec, same timing) -> mp4 1080p60
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const path = require('path');
(async () => {
  const [ep, a, b, out] = process.argv.slice(2); const fps = 60;
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await p.goto('file:///home/claude/moneyviel-reels/tools/kids/big.html'); await p.addScriptTag({ path: path.resolve(ep) }); await p.evaluate(() => document.fonts.ready);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '60', '-c:v', 'png', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise(r => ff.on('close', r));
  const i0 = Math.round(+a * fps), i1 = Math.round(+b * fps);
  for (let i = i0; i < i1; i++) { await p.evaluate(t => render(t), i / fps); const buf = await p.screenshot({ type: 'png' }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await done; await br.close(); console.log('ok', i1 - i0);
})();
