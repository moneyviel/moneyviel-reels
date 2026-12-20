// MoneyViel Kids 2027 cast — vector versions of the owner's KDP picture-book characters
// ("Pip's Money Adventures": Duggu, Chia, Pip the robot piggy bank, Mr. Hoot the shop owl).
// Same API as characters2.js: each returns an SVG <g> string in a 200x200 box.
//   duggu(mood, opts) chia(mood, opts) pip(mood, opts) hoot(mood, opts)
//   mood: 'happy' | 'wow' | 'think' | 'wink'
//   opts.view: 'front' (default) | 'q' (3/4, facing right) | 'side' (profile, facing right)
//   opts.ball (duggu only): show his football (default true)
// Mirror for left-facing: wrap in <g transform="translate(200,0) scale(-1,1)">.
(function (root) {
  let UID = 0;
  const uid = p => `${p}${++UID}${Math.random().toString(36).slice(2, 6)}`;
  const T = { front: 0, q: 0.5, side: 1 };

  // ---------- palette ----------
  const C = {
    skin: '#dfa577', skinSh: '#c78a5c', skinOl: '#8a5534', blush: '#f08a7a',
    ink: '#2a1c18', eyeIris: '#6a3a1a', mouth: '#7a2630', tongue: '#e8737e',
    dHair: '#1d1a1c', dHairHi: '#3d383c', dBlue: '#8fcdf0', dBlueOl: '#4b8fb8', dWhite: '#ffffff', dShorts: '#262329', sock: '#f4f4f4', shoe: '#1f1c1e',
    cHair: '#4a2716', cHairHi: '#6e3d22', cYellow: '#f7c53c', cYellowSh: '#dca21e', cPurple: '#8e5cc4', cPurpleSh: '#6c3f9e', cBow: '#ffcf2e', cShoe: '#5a3424',
    pPink: '#f29aa6', pPinkSh: '#d97486', pPinkHi: '#ffc6cd', pOl: '#9a4458', pBrass: '#c99a4a', pBrassSh: '#8f6528', pGrille: '#a86a3a', pEye: '#59d2ff', pEyeCore: '#e9fbff', pStar: '#ffc533', pStarOl: '#d18a00',
    jar: ['#4fd36b', '#3fa3ff', '#ff8c2e', '#a35cff'],
    hBrown: '#8a5a33', hBrownDk: '#64401f', hCream: '#ecd4a8', hFace: '#f1dcb8', hAmber: '#f4a51c', hGold: '#d9a520', hBeak: '#f0a43a', hBow: '#d4362c', hApron: '#4f9045', hApronDk: '#3a7033', hFeet: '#e8962e',
  };
  const ol = (c, w = 2.2) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round"`;
  const shadow = (rx = 52) => `<ellipse class="sh" cx="100" cy="191" rx="${rx}" ry="6.5" fill="rgba(0,0,0,.13)"/>`;

  // ---------- shared kid face ----------
  // eyes: [{x,y,sx}] sx = horizontal squash (3/4 far eye, profile)
  function kidEyes(m, eyes, lookX = 0, brow = C.ink, part = 'eyes') {
    let s = '';
    eyes.forEach((e, i) => {
      const closed = m === 'wink' && i === eyes.length - 1;
      const big = m === 'wow' ? 1.12 : 1;
      const g = (inner) => `<g transform="translate(${e.x} ${e.y}) scale(${e.sx} 1)">${inner}</g>`;
      // brows
      const by = -15 * big - (m === 'wow' ? 3 : 0);
      let bd = `M-7 ${by + 1.5} Q0 ${by - 3} 7 ${by + 1}`;
      if (m === 'think' && i === 0) bd = `M-7 ${by - 3} Q0 ${by - 6} 7 ${by - 1}`;
      if (m === 'think' && i === 1) bd = `M-7 ${by + 2} Q0 ${by + 1} 7 ${by + 3}`;
      if (part === 'brows') { s += g(`<path d="${bd}" stroke="${brow}" stroke-width="3" fill="none" stroke-linecap="round"/>`); return; }
      if (closed) {
        s += g(`<path d="M-7.5 1 Q0 -6 7.5 1" stroke="${C.ink}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M6 -1 l4 -3" stroke="${C.ink}" stroke-width="2" stroke-linecap="round"/>`);
        return;
      }
      const lx = (m === 'think' ? 2.2 : 0) + lookX, ly = m === 'think' ? -2.6 : 0.6;
      s += g(`<ellipse cx="0" cy="0" rx="${8.3 * big}" ry="${10 * big}" fill="#fff" ${ol(C.ink, 1.8)}/>
        <circle cx="${lx}" cy="${ly}" r="${(m === 'wow' ? 5.8 : 6.8)}" fill="${C.eyeIris}"/>
        <circle cx="${lx}" cy="${ly}" r="${(m === 'wow' ? 2.8 : 3.4)}" fill="#160c06"/>
        <circle cx="${lx + 2.4}" cy="${ly - 3}" r="2.3" fill="#fff"/><circle cx="${lx - 2.2}" cy="${ly + 2.6}" r="1" fill="#fff" opacity=".8"/>
        <path d="M-8 -5 Q0 ${-11 * big - 2} 8.5 -5" stroke="${C.ink}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`);
    });
    return s;
  }
  function kidMouth(m, x, y, sx = 1) {
    const g = inner => `<g transform="translate(${x} ${y}) scale(${sx} 1)">${inner}</g>`;
    if (m === 'wow') return g(`<ellipse cx="0" cy="3" rx="5.2" ry="6.6" fill="${C.mouth}"/><ellipse cx="0" cy="6.4" rx="3.3" ry="2" fill="${C.tongue}"/>`);
    if (m === 'think') return g(`<path d="M-6 3 Q-1 0 3 2 T9 0" stroke="${C.mouth}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`);
    const w = m === 'wink' ? 11 : 12.5;
    return g(`<path d="M${-w} -1 Q0 ${w * 1.45} ${w} -1 Q0 2 ${-w} -1 Z" fill="${C.mouth}"/>
      <path d="M${-w + 1.5} -.4 Q0 2 ${w - 1.5} -.4 L${w - 2.6} 2.4 Q0 4.6 ${-w + 2.6} 2.4 Z" fill="#fff"/>
      <ellipse cx="${m === 'wink' ? 2 : 0}" cy="${w * .52 + 1}" rx="${w * .45}" ry="2.6" fill="${C.tongue}"/>`);
  }
  // arm as a bent stroke with sleeve cap, hand circle; pts = [shoulder, elbow, hand]
  function arm(pts, sleeve, sleeveOl, hand = 'open', skin = C.skin, stripe = null) {
    const [a, b, c] = pts;
    const d = `M${a[0]} ${a[1]} Q${b[0]} ${b[1]} ${c[0]} ${c[1]}`;
    let s = `<path d="${d}" stroke="${C.skinOl}" stroke-width="12.5" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${skin}" stroke-width="8.6" fill="none" stroke-linecap="round"/>`;
    // sleeve: short segment from shoulder toward elbow
    const sx = a[0] + (b[0] - a[0]) * .42, sy = a[1] + (b[1] - a[1]) * .42;
    const dx = b[0] - a[0], dy = b[1] - a[1], ln = Math.hypot(dx, dy) || 1, ux = dx / ln, uy = dy / ln;
    const ax0 = a[0] + (a[0] < 100 ? 7 : a[0] > 100 ? -7 : 0), ay0 = a[1] + 4;
    if (sleeve) s += `<path d="M${ax0} ${ay0} L${sx} ${sy}" stroke="${sleeveOl}" stroke-width="17" stroke-linecap="round"/><path d="M${ax0} ${ay0} L${sx} ${sy}" stroke="${sleeve}" stroke-width="13.4" stroke-linecap="round"/>` + (stripe ? `<path d="M${ax0} ${ay0} L${sx} ${sy}" stroke="${stripe}" stroke-width="4" stroke-linecap="round"/>` : '');
    s += `<circle cx="${c[0]}" cy="${c[1]}" r="6.6" fill="${skin}" ${ol(C.skinOl, 1.8)}/>`;
    if (hand === 'thumb') s += `<path d="M${c[0] - 1} ${c[1] - 5} q1 -8 5 -6 q2 2 -1 7" fill="${skin}" ${ol(C.skinOl, 1.6)}/>`;
    return s;
  }
  // split arm for front/3-4 views: [back (limb+sleeve, drawn before the torso), front (forearm+hand, drawn after)]
  function armSplit(pts, sleeve, sleeveOl, hand = 'open', stripe = null, skin = C.skin) {
    const [a, b, c] = pts;
    const q = (t) => [(1 - t) * (1 - t) * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0], (1 - t) * (1 - t) * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]];
    const sub = (t0) => { const p0 = q(t0), cc = [(1 - t0) * b[0] + t0 * c[0], (1 - t0) * b[1] + t0 * c[1]]; return `M${p0[0].toFixed(1)} ${p0[1].toFixed(1)} Q${cc[0].toFixed(1)} ${cc[1].toFixed(1)} ${c[0]} ${c[1]}`; };
    const d = `M${a[0]} ${a[1]} Q${b[0]} ${b[1]} ${c[0]} ${c[1]}`;
    let back = `<path d="${d}" stroke="${C.skinOl}" stroke-width="12.5" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${skin}" stroke-width="8.6" fill="none" stroke-linecap="round"/>`;
    const e = q(.38), ax0 = a[0] + (a[0] < 100 ? 6 : -6), ay0 = a[1] + 2;
    back += `<path d="M${ax0} ${ay0} L${e[0].toFixed(1)} ${e[1].toFixed(1)}" stroke="${sleeveOl}" stroke-width="17" stroke-linecap="round"/><path d="M${ax0} ${ay0} L${e[0].toFixed(1)} ${e[1].toFixed(1)}" stroke="${sleeve}" stroke-width="13.4" stroke-linecap="round"/>` + (stripe ? `<path d="M${ax0} ${ay0} L${e[0].toFixed(1)} ${e[1].toFixed(1)}" stroke="${stripe}" stroke-width="4" stroke-linecap="round"/>` : '');
    let front = `<path d="${sub(.52)}" stroke="${C.skinOl}" stroke-width="12.5" fill="none" stroke-linecap="round"/><path d="${sub(.44)}" stroke="${skin}" stroke-width="8.6" fill="none" stroke-linecap="butt"/><path d="${sub(.6)}" stroke="${skin}" stroke-width="8.6" fill="none" stroke-linecap="round"/>`;
    front += `<circle cx="${c[0]}" cy="${c[1]}" r="6.6" fill="${skin}" ${ol(C.skinOl, 1.8)}/>`;
    if (hand === 'thumb') front += `<path d="M${c[0] - 1} ${c[1] - 5} q1 -8 5 -6 q2 2 -1 7" fill="${skin}" ${ol(C.skinOl, 1.6)}/>`;
    return [back, front];
  }
  // arm poses per mood/view. side: shoulder near x=100
  function armPose(m, view, who) {
    const off = view === 'q' ? 3 : 0;
    const L = view === 'q' ? 76 : 71, R = view === 'q' ? 124 : 129;
    if (view === 'side') {
      if (m === 'wow') return { near: [[100, 112], [108, 92], [116, 76]] };
      if (m === 'think') return { near: [[100, 112], [112, 130], [126, 100]] };
      if (m === 'wink') return { near: [[100, 112], [118, 118], [124, 96]], thumb: true };
      return { near: [[100, 112], [94, 128], [102, 146]] };
    }
    const down = s => s < 0 ? [[L, 106], [L - 9, 126], [L - 8, 146]] : [[R, 106], [R + 9, 126], [R + 8, 146]];
    if (m === 'wow') {
      if (who === 'chia') return { l: [[L, 106], [L - 4, 132], [96 + off, 116]], r: [[R, 106], [R + 4, 132], [104 + off, 116]] };
      return { l: [[L, 106], [L - 18, 104], [L - 24, 80]], r: [[R, 106], [R + 18, 104], [R + 24, 80]] };
    }
    if (m === 'think') return { l: down(-1), r: [[R, 106], [R + 10, 134], [112 + off, 101]] };
    if (m === 'wink') {
      if (who === 'chia') return { l: down(-1), r: [[R, 106], [R + 20, 110], [R + 22, 82]] };
      return { l: down(-1), r: [[R, 106], [R + 14, 126], [R + 18, 102]], thumb: true };
    }
    return { l: down(-1), r: down(1) };
  }

  function kidHead(view, skin = C.skin) {
    if (view === 'side') return `<ellipse cx="99" cy="62" rx="35" ry="37" fill="${skin}" ${ol(C.skinOl)}/><path d="M131 62 q9 6 3 13 q-3 3 -6 1" fill="${skin}" ${ol(C.skinOl, 2)}/><path d="M128 64 q4 5 2 10" fill="${skin}"/>`;
    return `<ellipse cx="100" cy="62" rx="${view === 'q' ? 35.5 : 36.5}" ry="37" fill="${skin}" ${ol(C.skinOl)}/>`;
  }
  function ears(view, skin = C.skin) {
    const e = (x, r = 1) => `<ellipse cx="${x}" cy="66" rx="${6.5 * r}" ry="8.5" fill="${skin}" ${ol(C.skinOl, 2)}/><path d="M${x - 1} 62 q3 4 0 8" stroke="${C.skinSh}" stroke-width="2" fill="none"/>`;
    if (view === 'front') return e(63.5) + e(136.5);
    if (view === 'q') return e(66.5);
    return e(93, 1.05);
  }
  function browsFor(m, view, brow) {
    const e = view === 'front' ? [{ x: 85, y: 64, sx: 1 }, { x: 115, y: 64, sx: 1 }] : view === 'q' ? [{ x: 95, y: 64, sx: 1 }, { x: 121, y: 64, sx: .78 }] : [{ x: 115, y: 64, sx: .62 }];
    return kidEyes(m, e, 0, brow, 'brows');
  }
  function faceFor(m, view, brow) {
    if (view === 'front') return kidEyes(m, [{ x: 85, y: 64, sx: 1 }, { x: 115, y: 64, sx: 1 }], 0, brow)
      + `<path d="M98 76 q2.5 2.5 5 0" stroke="${C.skinOl}" stroke-width="2" fill="none" stroke-linecap="round"/>`
      + `<ellipse cx="74" cy="80" rx="6.5" ry="4" fill="${C.blush}" opacity=".35"/><ellipse cx="126" cy="80" rx="6.5" ry="4" fill="${C.blush}" opacity=".35"/>`
      + kidMouth(m, 100, 85);
    if (view === 'q') return kidEyes(m, [{ x: 95, y: 64, sx: 1 }, { x: 121, y: 64, sx: .78 }], 1.2, brow)
      + `<path d="M112 72 q4 4 1 6.5" stroke="${C.skinOl}" stroke-width="2" fill="none" stroke-linecap="round"/>`
      + `<ellipse cx="85" cy="80" rx="6" ry="4" fill="${C.blush}" opacity=".35"/>`
      + kidMouth(m, 110, 86, .88);
    return kidEyes(m, [{ x: 115, y: 64, sx: .62 }], 2.2, brow)
      + `<ellipse cx="106" cy="80" rx="5" ry="3.6" fill="${C.blush}" opacity=".35"/>`
      + kidMouth(m, 119, 86, .55);
  }

  // ---------- DUGGU ----------
  function dugguHair(view) {
    const c = C.dHair, o = '#0c0a0b', hi = C.dHairHi;
    if (view === 'side') return `<path d="M84 18 Q76 6 66 10 Q76 12 78 22 Z M102 14 Q106 2 116 4 Q108 8 110 18 Z M64 36 Q54 30 52 22 Q60 28 70 28 Z" fill="${c}" ${ol(o, 1.8)}/>
      <path d="M66 90 C48 54 60 18 96 13 C120 10 138 24 139 44 L133 42 L136 52 L127 46 L126 56 L119 48 L114 57 L108 49 L103 58 L98 52 Q96 64 92 66 Q84 70 84 80 Q80 90 72 94 Z" fill="${c}" ${ol(o, 2)}/>
      <path d="M74 34 q14 -14 34 -14 M68 56 q2 -14 12 -24 M76 74 q-4 -8 -2 -16" stroke="${hi}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
    const k = view === 'q' ? 4 : 0;
    const L = view === 'q' ? 63 : 59;
    return `<path d="M${88 + k} 16 Q${80 + k} 4 ${70 + k} 8 Q${80 + k} 10 ${82 + k} 20 Z M${104 + k} 14 Q${108 + k} 2 ${118 + k} 4 Q${110 + k} 8 ${112 + k} 18 Z M${66 + k * .5} 34 Q${60 + k * .5} 30 ${59 + k * .5} 25 Q${64 + k * .5} 28 ${72 + k * .5} 27 Z M${128 + k} 26 Q${135} 24 ${138} 19 Q${139} 27 ${134} 33 Z" fill="${c}" ${ol(o, 1.8)}/>
      <path d="M${L} 74 C${L - 8} 32 ${76 + k} 11 ${102 + k} 11 C${130 + k} 11 ${150} 32 ${141} 72 L${137} 58 L${132 + k * .3} 50 L${127 + k * .6} 55 L${121 + k} 45 L${114 + k} 54 L${107 + k} 45 L${100 + k} 54 L${93 + k} 45 L${86 + k} 54 L${79 + k} 46 L${73 + k * .6} 55 L${67 + k * .3} 49 L${L + 3} 62 Z" fill="${c}" ${ol(o, 2)}/>
      <path d="M${80 + k} 26 q16 -10 36 -6 M${70 + k * .5} 40 q4 -10 12 -14 M${122 + k} 30 q8 4 10 12" stroke="${hi}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
  }
  function stripedShirt(view, cx, tw) {
    const id = uid('dsh');
    const top = 98, bot = 140;
    const d = `M${cx - tw} ${top + 4} Q${cx - tw + 2} ${top - 2} ${cx - 10} ${top - 3} L${cx + 10} ${top - 3} Q${cx + tw - 2} ${top - 2} ${cx + tw} ${top + 4} L${cx + tw + 1} ${bot} Q${cx} ${bot + 4} ${cx - tw - 1} ${bot} Z`;
    let stripes = '';
    const step = view === 'side' ? 8 : view === 'q' ? 9.5 : 11;
    for (let x = cx - tw - 12; x < cx + tw + 12; x += step) stripes += `<rect x="${x}" y="${top - 6}" width="${step * .5}" height="${bot - top + 14}" fill="${C.dBlue}"/>`;
    const collar = view === 'side' ? `<path d="M${cx + 2} ${top - 3} q6 6 12 1" stroke="${C.dBlueOl}" stroke-width="3" fill="none"/>` : `<path d="M${cx - 10 + (view === 'q' ? 4 : 0)} ${top - 3} Q${cx + (view === 'q' ? 4 : 0)} ${top + 9} ${cx + 10 + (view === 'q' ? 4 : 0)} ${top - 3}" fill="${C.skin}" ${ol(C.dBlueOl, 2.4)}/>`;
    return `<defs><clipPath id="${id}"><path d="${d}"/></clipPath></defs><path d="${d}" fill="${C.dWhite}"/><g clip-path="url(#${id})">${stripes}<path d="M${cx + tw - 8} ${top} v${bot - top + 4} h10 v-${bot - top + 4}z" fill="rgba(60,90,120,.10)"/></g><path d="${d}" fill="none" ${ol(C.dBlueOl, 2.2)}/>${collar}`;
  }
  function football(x, y, r) {
    const p = (cx, cy, s, rot = 0) => { let d = ''; for (let i = 0; i < 5; i++) { const a = (rot + i * 72 - 90) * Math.PI / 180; d += (i ? 'L' : 'M') + (cx + s * Math.cos(a)).toFixed(1) + ' ' + (cy + s * Math.sin(a)).toFixed(1); } return d + 'Z'; };
    const id = uid('fb');
    let pats = p(x, y, r * .36);
    for (let i = 0; i < 5; i++) { const a = (i * 72 - 90 + 36) * Math.PI / 180; pats += p(x + r * .95 * Math.cos(a), y + r * .95 * Math.sin(a), r * .36, 36); }
    let lines = '';
    for (let i = 0; i < 5; i++) { const a = (i * 72 - 90) * Math.PI / 180; lines += `M${(x + r * .36 * Math.cos(a)).toFixed(1)} ${(y + r * .36 * Math.sin(a)).toFixed(1)} L${(x + r * .62 * Math.cos(a)).toFixed(1)} ${(y + r * .62 * Math.sin(a)).toFixed(1)} `; }
    return `<g><ellipse cx="${x}" cy="${y + r - 1}" rx="${r * .9}" ry="3" fill="rgba(0,0,0,.15)"/><defs><clipPath id="${id}"><circle cx="${x}" cy="${y}" r="${r}"/></clipPath></defs><circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/><g clip-path="url(#${id})"><path d="${pats}" fill="#1d1b1d"/><path d="${lines}" stroke="#555" stroke-width="1.2"/></g><circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#1d1b1d" stroke-width="2"/><ellipse cx="${x - r * .35}" cy="${y - r * .4}" rx="${r * .25}" ry="${r * .15}" fill="#fff" opacity=".6"/></g>`;
  }
  function kidLegs(view, shorts, shortsOl, sock, shoe, longPants) {
    let s = '';
    const legsX = view === 'side' ? [[92, .85], [100, 1]] : view === 'q' ? [[88, 1], [108, .95]] : [[84, 1], [104, 1]];
    legsX.forEach(([x, k], i) => {
      const dark = view === 'side' && i === 0;
      const skin = dark ? C.skinSh : C.skin;
      if (!longPants) {
        s += `<rect x="${x + 1}" y="150" width="11" height="16" fill="${skin}" ${ol(C.skinOl, 1.8)}/>`;
        s += `<rect x="${x}" y="160" width="13" height="22" rx="3" fill="${dark ? '#ddd' : sock}" ${ol('#9a9a9a', 1.6)}/><path d="M${x} 164 h13" stroke="#cfcfcf" stroke-width="2"/>`;
      }
      const toe = view === 'front' ? (i === 0 ? -5 : 5) : 8;
      s += `<path d="M${x - 1} 182 Q${x - 2} 178 ${x + 4} 178 L${x + 10} 178 Q${x + 15 + Math.max(0, toe)} 179 ${x + 15 + Math.max(0, toe)} 186 Q${x + 15 + toe} 191 ${x + 7} 191 L${x - 1 + Math.min(0, toe)} 191 Q${x - 3 + Math.min(0, toe)} 190 ${x - 1} 182 Z" fill="${dark ? '#000' : shoe}" ${ol('#000', 1.6)}/>`;
    });
    return s;
  }
  function duggu(m = 'happy', opts = {}) {
    const view = opts.view || 'front';
    const ball = opts.ball !== false;
    const cx = view === 'q' ? 101 : 100, tw = view === 'side' ? 19 : view === 'q' ? 26 : 29;
    const ap = armPose(m, view, 'duggu');
    let s = `<g class="duggu">` + shadow(view === 'side' ? 30 : 40);
    // shorts + legs
    s += kidLegs(view, C.dShorts, '#000', C.sock, C.shoe);
    const sw = view === 'side' ? 20 : view === 'q' ? 27 : 29;
    s += `<path d="M${cx - sw} 134 L${cx + sw} 134 L${cx + sw + 3} 156 L${cx + 2} 157 L${cx} 148 L${cx - 2} 157 L${cx - sw - 3} 156 Z" fill="${C.dShorts}" ${ol('#000', 2)}/><path d="M${cx + sw - 2} 140 v14" stroke="#fff" stroke-width="2.4" opacity=".85"/>`;
    // far arm (behind torso)
    if (view === 'q' && ap.r) s += arm(ap.r.map(([x, y], i) => [x - (i ? 4 : 2), y]), C.dWhite, C.dBlueOl, ap.thumb ? 'thumb' : 'open', C.skin, C.dBlue);
    let armFront = '';
    if (view !== 'side') { const A = armSplit(ap.l, C.dWhite, C.dBlueOl, 'open', C.dBlue); s += A[0]; armFront += A[1];
      if (view !== 'q') { const B = armSplit(ap.r, C.dWhite, C.dBlueOl, ap.thumb ? 'thumb' : 'open', C.dBlue); s += B[0]; armFront += B[1]; } }
    s += stripedShirt(view, cx, tw);
    // neck
    s += `<rect x="${(view === 'side' ? 96 : cx - 7)}" y="90" width="14" height="10" fill="${C.skinSh}"/>`;
    s += (view === 'side' ? '' : ears(view)) + kidHead(view) + faceFor(m, view) + dugguHair(view) + (view === 'side' ? ears(view) : '') + browsFor(m, view, '#1a1414');
    // arms in front
    if (view === 'side') s += arm(ap.near, C.dBlue, C.dBlueOl, ap.thumb ? 'thumb' : 'open', C.skin);
    else s += armFront;
    if (ball) s += football(view === 'side' ? 146 : 158, 176, 15);
    return s + `</g>`;
  }

  // ---------- CHIA ----------
  function braid(pts, bowAt) {
    let s = '';
    const pathD = 'M' + pts.map(p => p.join(' ')).join(' L');
    s += `<path d="${pathD}" stroke="#2a1409" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="${pathD}" stroke="${C.cHair}" stroke-width="16.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    // braid plaits: alternate lobes along the path
    for (let i = 0; i < pts.length - 1; i++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
      for (let k = 0; k < 2; k++) {
        const t = (k + .5) / 2, x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t, side = (i * 2 + k) % 2 ? 1 : -1;
        s += `<path d="M${x - 7 * side} ${y - 4} Q${x + 2 * side} ${y - 2} ${x + 6 * side} ${y + 5}" stroke="#2a1409" stroke-width="1.8" fill="none" stroke-linecap="round"/>`;
        s += `<path d="M${x - 4 * side} ${y - 4} q3 1 5 4" stroke="${C.cHairHi}" stroke-width="1.6" fill="none" stroke-linecap="round"/>`;
      }
    }
    const [bx, by] = bowAt;
    // tuft below the bow
    s += `<path d="M${bx - 5} ${by + 2} Q${bx - 9} ${by + 14} ${bx - 3} ${by + 20} Q${bx} ${by + 14} ${bx + 1} ${by + 21} Q${bx + 4} ${by + 14} ${bx + 6} ${by + 19} Q${bx + 9} ${by + 10} ${bx + 5} ${by + 2} Z" fill="${C.cHair}" ${ol('#2a1409', 1.8)}/>`;
    // yellow bow
    s += `<path d="M${bx} ${by} L${bx - 13} ${by - 8} Q${bx - 17} ${by} ${bx - 13} ${by + 8} Z M${bx} ${by} L${bx + 13} ${by - 8} Q${bx + 17} ${by} ${bx + 13} ${by + 8} Z" fill="${C.cBow}" ${ol('#c08a00', 1.8)}/>
      <path d="M${bx - 2} ${by + 2} l-5 11 l4 -1 M${bx + 2} ${by + 2} l5 11 l-4 -1" stroke="#c08a00" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M${bx - 2} ${by + 2} l-5 11 M${bx + 2} ${by + 2} l5 11" stroke="${C.cBow}" stroke-width="3" fill="none" stroke-linecap="round"/>
      <circle cx="${bx}" cy="${by}" r="4" fill="${C.cBow}" ${ol('#c08a00', 1.8)}/>`;
    return s;
  }
  function chiaHairBack(view) {
    if (view === 'side') return `<path d="M62 70 C58 40 76 22 98 22 C110 22 120 26 126 34 L100 60 L90 96 Q72 96 64 88 Z" fill="${C.cHair}" ${ol('#2a1409', 2)}/>`;
    return '';
  }
  function chiaHair(view) {
    const c = C.cHair, o = '#2a1409', hi = C.cHairHi;
    if (view === 'side') return `<path d="M62 80 C52 46 70 20 100 19 C120 19 134 30 135 46 C126 40 116 38 108 40 C102 44 98 52 96 60 Q92 66 90 74 Q84 84 74 90 Z" fill="${c}" ${ol(o)}/>
      <path d="M74 36 q14 -12 34 -10 M70 56 q4 -14 14 -20" stroke="${hi}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
    const sh = view === 'q' ? 5 : 0;
    // middle part, hair swept back to the sides, a few loose strands framing the face
    return `<path d="M${view === 'q' ? 64 : 61} 76 C${view === 'q' ? 56 : 52} 36 ${76 + sh} 15 ${100 + sh} 15 C${125 + sh} 15 ${146} 34 ${139} 76 C${136} 60 ${133} 48 ${122 + sh * .5} 40 C${112 + sh} 40 ${104 + sh} 38 ${98 + sh} 31 C${92 + sh} 38 ${84 + sh} 41 ${76 + sh * .5} 48 C${68} 50 ${64} 60 ${view === 'q' ? 64 : 61} 76 Z" fill="${c}" ${ol(o)}/>
      <path d="M${98 + sh} 31 Q${92 + sh} 20 ${82 + sh} 21 M${98 + sh} 31 Q${106 + sh} 20 ${118 + sh} 22" stroke="${hi}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
      <path d="M${76 + sh * .5} 30 q-8 10 -10 24 M${122 + sh} 30 q8 10 9 22" stroke="${hi}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
      <path d="M${73 + sh * .5} 46 q-4 10 -3 18" stroke="${o}" stroke-width="1.8" fill="none" stroke-linecap="round"/>`;
  }
  function chia(m = 'happy', opts = {}) {
    const view = opts.view || 'front';
    const cx = view === 'q' ? 101 : 100, tw = view === 'side' ? 19 : view === 'q' ? 25 : 27;
    const ap = armPose(m, view, 'chia');
    let s = `<g class="chia">` + shadow(view === 'side' ? 26 : 34);
    s += chiaHairBack(view);
    // legs: long purple dungaree legs with rolled cuffs + shoes
    s += kidLegs(view, null, null, null, C.cShoe, true);
    const legs = view === 'side' ? [[91, 1], [97, 0]] : view === 'q' ? [[87, 0], [106, 0]] : [[83, 0], [103, 0]];
    legs.forEach(([x, dk]) => { s += `<path d="M${x} 136 L${x + 15} 136 L${x + 15} 179 L${x} 179 Z" fill="${dk ? C.cPurpleSh : C.cPurple}" ${ol('#4a2672', 2)}/><rect x="${x - 1}" y="171" width="17" height="8" rx="2" fill="#a77bd6" ${ol('#4a2672', 1.6)}/>`; });
    // far arm
    if (view === 'q' && ap.r) s += arm(ap.r.map(([x, y], i) => [x - (i ? 4 : 2), y]), C.cYellow, C.cYellowSh);
    let armFront = '';
    if (view !== 'side') { const A = armSplit(ap.l, C.cYellow, C.cYellowSh); s += A[0]; armFront += A[1];
      if (view !== 'q') { const B = armSplit(ap.r, C.cYellow, C.cYellowSh); s += B[0]; armFront += B[1]; } }
    // t-shirt
    const top = 98, bot = 138;
    s += `<path d="M${cx - tw} ${top + 4} Q${cx - tw + 2} ${top - 2} ${cx - 10} ${top - 3} L${cx + 10} ${top - 3} Q${cx + tw - 2} ${top - 2} ${cx + tw} ${top + 4} L${cx + tw} ${bot} L${cx - tw} ${bot} Z" fill="${C.cYellow}" ${ol(C.cYellowSh, 2.2)}/>`;
    s += view === 'side' ? `<path d="M${cx + 2} ${top - 3} q6 6 12 1" stroke="${C.cYellowSh}" stroke-width="3" fill="none"/>` : `<path d="M${cx - 9 + (view === 'q' ? 4 : 0)} ${top - 3} Q${cx + (view === 'q' ? 4 : 0)} ${top + 8} ${cx + 9 + (view === 'q' ? 4 : 0)} ${top - 3}" fill="${C.skin}" ${ol(C.cYellowSh, 2.2)}/>`;
    // dungarees: hip section + bib + straps
    const bw = view === 'side' ? 11 : view === 'q' ? 15 : 16, bc = view === 'side' ? cx + 4 : view === 'q' ? cx + 3 : cx;
    s += `<path d="M${cx - tw - 1} 128 L${cx + tw + 1} 128 L${cx + tw + 2} 142 L${cx - tw - 2} 142 Z" fill="${C.cPurple}" ${ol('#4a2672', 2)}/>`;
    s += `<path d="M${bc - bw} 110 L${bc + bw} 110 L${bc + bw + 1} 130 L${bc - bw - 1} 130 Z" fill="${C.cPurple}" ${ol('#4a2672', 2)}/>`;
    s += `<path d="M${bc - bw * .55} 116 h${bw * 1.1} v8 q-${bw * .55} 3 -${bw * 1.1} 0 Z" fill="none" stroke="#5e3392" stroke-width="1.6"/>`;
    if (view === 'side') s += `<path d="M${bc - bw + 2} 111 L${cx - 6} ${top - 1}" stroke="#4a2672" stroke-width="7" stroke-linecap="round"/><path d="M${bc - bw + 2} 111 L${cx - 6} ${top - 1}" stroke="${C.cPurple}" stroke-width="4" stroke-linecap="round"/>`;
    else s += `<path d="M${bc - bw + 2} 111 L${cx - tw + 9} ${top - 1} M${bc + bw - 2} 111 L${cx + tw - 9} ${top - 1}" stroke="#4a2672" stroke-width="7.5" stroke-linecap="round"/><path d="M${bc - bw + 2} 111 L${cx - tw + 9} ${top - 1} M${bc + bw - 2} 111 L${cx + tw - 9} ${top - 1}" stroke="${C.cPurple}" stroke-width="4.5" stroke-linecap="round"/>
      <circle cx="${bc - bw + 3}" cy="113" r="2.4" fill="${C.cBow}" stroke="#a5781a"/><circle cx="${bc + bw - 3}" cy="113" r="2.4" fill="${C.cBow}" stroke="#a5781a"/>`;
    s += `<rect x="${view === 'side' ? 96 : cx - 7}" y="90" width="14" height="10" fill="${C.skinSh}"/>`;
    s += (view === 'side' ? '' : ears(view)) + kidHead(view);
    // freckles
    const fx = view === 'front' ? [[76, 76], [80, 79], [72, 79], [124, 76], [120, 79], [128, 79]] : view === 'q' ? [[86, 76], [90, 79], [82, 79], [124, 77], [127, 79]] : [[110, 76], [114, 79], [107, 79]];
    s += fx.map(([x, y]) => `<circle cx="${x}" cy="${y}" r=".9" fill="#a8643c" opacity=".7"/>`).join('');
    s += faceFor(m, view, '#3a1f10') + chiaHair(view) + (view === 'side' ? ears(view) : '') + browsFor(m, view, '#3a1f10');
    // the side braid lies over her right shoulder (viewer's left), in front of the shirt
    const br = view === 'front' ? braid([[64, 74], [68, 90], [72, 104], [75, 117]], [75, 127]) : view === 'q' ? braid([[67, 76], [72, 92], [76, 106], [79, 117]], [79, 127]) : braid([[82, 80], [86, 94], [89, 107], [91, 118]], [91, 128]);
    if (view === 'side') s += br + arm(ap.near, C.cYellow, C.cYellowSh, ap.thumb ? 'thumb' : 'open');
    else s += armFront + br;
    return s + `</g>`;
  }

  // ---------- PIP ----------
  function star(x, y, r, fill = C.pStar, o = C.pStarOl) {
    let d = '';
    for (let i = 0; i < 10; i++) { const a = (i * 36 - 90) * Math.PI / 180, rr = i % 2 ? r * .48 : r; d += (i ? 'L' : 'M') + (x + rr * Math.cos(a)).toFixed(1) + ' ' + (y + rr * Math.sin(a)).toFixed(1); }
    return `<path d="${d}Z" fill="${fill}" ${ol(o, 2)}/>`;
  }
  function pipEye(m, x, y, sx, isWinkEye) {
    const g = inner => `<g transform="translate(${x} ${y}) scale(${sx} 1)">${inner}</g>`;
    if (isWinkEye) return g(`<circle r="9.5" fill="#5b2a3a"/><path d="M-6 1 Q0 -5 6 1" stroke="${C.pEye}" stroke-width="3.4" fill="none" stroke-linecap="round"/>`);
    const r = m === 'wow' ? 7.6 : 6.4;
    let lid = '';
    if (m === 'think') lid = `<path d="M-9.5 -1 A9.5 9.5 0 0 1 9.5 -1 Z" fill="#5b2a3a"/><path d="M-8 -1 H8" stroke="${C.pOl}" stroke-width="1.5"/>`;
    return g(`<circle r="13" fill="${C.pEye}" opacity=".22"/><circle r="9.5" fill="#3a2230" ${ol('#8a3a50', 1.6)}/><circle r="${r}" fill="${C.pEye}"/><circle r="${r * .5}" fill="${C.pEyeCore}"/><circle cx="-2.6" cy="-2.6" r="1.6" fill="#fff"/>${lid}`);
  }
  function pip(m = 'happy', opts = {}) {
    const view = opts.view || 'front', t = T[view];
    const sx = 13 * t * 1.6;          // feature shift toward the right as Pip turns
    const rx = 58 - 8 * t, cy = 110;
    const cxB = 100;
    let s = `<g class="pip">` + shadow(44);
    // brass legs + boots
    const legX = view === 'side' ? [94, 104] : view === 'q' ? [84, 114] : [80, 120];
    legX.forEach((x, i) => {
      const dk = view === 'side' && i === 0;
      s += `<rect x="${x - 5}" y="160" width="10" height="20" rx="3" fill="${dk ? C.pBrassSh : C.pBrass}" ${ol('#6a4518', 1.8)}/><path d="M${x - 5} 166 h10 M${x - 5} 172 h10" stroke="#6a4518" stroke-width="1.2"/>`;
      s += `<path d="M${x - 10} 190 Q${x - 11} 179 ${x} 178 Q${x + 12} 179 ${x + 12 + (view === 'front' ? 0 : 4)} 190 Z" fill="${dk ? '#7a5422' : '#a87634'}" ${ol('#5a3812', 1.8)}/>`;
    });
    // arms per mood (behind body for far side)
    const armP = (a, b, c) => { const [ex, ey] = b.split(' ').map(Number); return `<path d="M${a} L${b} L${c}" stroke="${C.pOl}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M${a} L${b} L${c}" stroke="${C.pPink}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${ex}" cy="${ey}" r="5.5" fill="${C.pPinkSh}" ${ol(C.pOl, 1.6)}/><circle cx="${ex}" cy="${ey}" r="1.6" fill="${C.pOl}"/>`; };
    const hand = (x, y) => `<circle cx="${x}" cy="${y}" r="9" fill="${C.pPink}" ${ol(C.pOl, 2)}/><path d="M${x - 4} ${y - 3} q4 -3 8 0" stroke="${C.pPinkHi}" stroke-width="2" fill="none" stroke-linecap="round"/>`;
    const L = cxB - rx + 4, R = cxB + rx - 4;
    let la, ra; // [elbow, hand]
    if (m === 'happy') { la = [[L - 18, 112], [L - 14, 82]]; ra = [[R + 18, 112], [R + 14, 82]]; }
    else if (m === 'wow') { la = [[L - 22, 100], [L - 26, 74]]; ra = [[R + 22, 100], [R + 26, 74]]; }
    else if (m === 'think') { la = [[L - 12, 130], [L - 4, 150]]; ra = [[R + 18, 122], [R + 6, 90]]; }
    else { la = [[L - 12, 130], [L - 4, 150]]; ra = [[R + 22, 110], [R + 22, 82]]; }
    const drawArm = (sh, [e, h]) => armP(`${sh[0]} ${sh[1]}`, `${e[0]} ${e[1]}`, `${h[0]} ${h[1]}`) + hand(h[0], h[1]);
    
    // ears
    const ear = (x, flip, k = 1) => `<path d="M${x - 11 * k * flip} 68 Q${x - 8 * flip} 52 ${x - 1 * flip} 49 Q${x + 6 * flip} 50 ${x + 12 * flip} 62 Z" fill="${C.pPink}" ${ol(C.pOl, 2.2)}/><path d="M${x - 5 * k * flip} 63 Q${x - 3 * flip} 56 ${x} 55 Q${x + 3 * flip} 56 ${x + 6 * flip} 62 Z" fill="${C.pPinkSh}"/>`;
    if (view === 'front') s += ear(66, 1) + ear(134, -1);
    else if (view === 'q') s += ear(132, -1, .7);
    else s += `<g transform="translate(-4 -7)">${ear(104, -1, .9)}</g>`;
    // antenna
    const ax = 100 + sx * .6;
    s += `<path d="M${ax} 54 L${ax} 30" stroke="#6b6b78" stroke-width="3.4" stroke-linecap="round"/><ellipse cx="${ax}" cy="55" rx="6" ry="3" fill="#8a8a96" ${ol('#55555f', 1.4)}/>`;
    // body
    const id = uid('pip');
    s += `<defs><clipPath id="${id}"><ellipse cx="${cxB}" cy="${cy}" rx="${rx}" ry="56"/></clipPath></defs>`;
    s += `<ellipse cx="${cxB}" cy="${cy}" rx="${rx}" ry="56" fill="${C.pPink}"/>`;
    s += `<g clip-path="url(#${id})"><ellipse cx="${cxB + 30 - sx}" cy="${cy + 26}" rx="${rx}" ry="50" fill="${C.pPinkSh}" opacity=".55"/><ellipse cx="${cxB - 22 + sx * .3}" cy="${cy - 34}" rx="26" ry="12" fill="${C.pPinkHi}" opacity=".7"/>
      <path d="M${cxB - rx} ${cy + 40} Q${cxB + sx * .5} ${cy + 50} ${cxB + rx} ${cy + 40}" stroke="${C.pOl}" stroke-width="1.6" fill="none" opacity=".6"/>
      <path d="M${cxB - rx} ${cy - 40} Q${cxB + sx * .5} ${cy - 32} ${cxB + rx} ${cy - 40}" stroke="${C.pOl}" stroke-width="1.6" fill="none" opacity=".6"/></g>`;
    s += `<ellipse cx="${cxB}" cy="${cy}" rx="${rx}" ry="56" fill="none" ${ol(C.pOl, 2.6)}/>`;
    // rivets along the seams
    for (let i = -4; i <= 4; i++) {
      const u = i / 4.6, x = cxB + sx * .5 + u * (rx - 6) * (1 - .25 * t);
      if (Math.abs(x - cxB) > rx - 14) continue;
      const yy = cy - 40 + 8 * (1 - u * u) - 2.5, yb = cy + 40 + 10 * (1 - u * u) - 2.5;
      s += `<circle cx="${x.toFixed(1)}" cy="${yy.toFixed(1)}" r="1.9" fill="${C.pPinkHi}" stroke="${C.pOl}" stroke-width="1"/><circle cx="${x.toFixed(1)}" cy="${yb.toFixed(1)}" r="1.9" fill="${C.pPinkHi}" stroke="${C.pOl}" stroke-width="1"/>`;
    }
    // coin slot on top
    s += `<rect x="${88 + sx * .5}" y="58" width="24" height="6" rx="3" fill="#5b2434" ${ol(C.pOl, 1.4)}/>`;
    // star on antenna (after body so it's always on top)
    s += star(ax, 24, 12) + `<circle cx="${ax - 3}" cy="20" r="1.8" fill="#fff6c8"/>`;
    if (m === 'wow') s += `<path d="M${ax - 20} 14 l-5 -4 M${ax + 20} 14 l5 -4 M${ax} 4 v-5" stroke="${C.pStar}" stroke-width="2.6" stroke-linecap="round"/>`;
    // eyes + grille
    const ex = 100 + sx, eyY = 96;
    if (view === 'side') s += pipEye(m, ex + 18, eyY, .55, m === 'wink');
    else {
      const sp = view === 'q' ? 19 : 22;
      s += pipEye(m, ex - sp, eyY, 1, false) + pipEye(m, ex + sp, eyY, view === 'q' ? .75 : 1, m === 'wink');
    }
    const gx = view === 'side' ? ex + 30 : ex, gsx = view === 'side' ? .5 : view === 'q' ? .85 : 1;
    let holes = '';
    [[0, 0], [-5, -4], [5, -4], [-5, 4], [5, 4], [0, -8], [0, 8], [-9, 0], [9, 0]].forEach(([a, b]) => holes += `<circle cx="${a}" cy="${b}" r="1.8" fill="#4a2410"/>`);
    s += `<g transform="translate(${gx} 114) scale(${gsx} 1)"><circle r="14" fill="${C.pGrille}" ${ol('#6a3a18', 2)}/><circle r="10.5" fill="none" stroke="#c88a52" stroke-width="1.6"/>${holes}</g>`;
    // little mouth light under the grille (mood)
    const mx = view === 'side' ? gx - 2 : gx;
    if (m === 'wow') s += `<g transform="translate(${gx} 114) scale(${gsx} 1)"><circle r="17" fill="none" stroke="#ffd27a" stroke-width="2" opacity=".8"/></g>`;
    // cheeks
    if (view !== 'side') s += `<ellipse cx="${ex - 34 + (view === 'q' ? 4 : 0)}" cy="114" rx="6" ry="3.5" fill="#ff6f8e" opacity=".35"/>` + (view === 'front' ? `<ellipse cx="${ex + 34}" cy="114" rx="6" ry="3.5" fill="#ff6f8e" opacity=".35"/>` : '');
    // four jar-lights on the belly
    const jarW = view === 'side' ? 6 : view === 'q' ? 9 : 10, gap = view === 'side' ? 8 : view === 'q' ? 12.5 : 14;
    const j0 = view === 'side' ? ex + 22 : ex;
    C.jar.forEach((col, i) => {
      const jx = j0 + (i - 1.5) * gap;
      if (Math.abs(jx - cxB) > rx - 8) return;
      s += `<g><rect x="${jx - jarW / 2 - 2}" y="${cy + 22}" width="${jarW + 4}" height="18" rx="4" fill="${col}" opacity=".25"/><rect x="${jx - jarW / 2}" y="${cy + 26}" width="${jarW}" height="13" rx="3" fill="${col}" ${ol('#3a2a3a', 1.4)}/><rect x="${jx - jarW / 2 - .5}" y="${cy + 23}" width="${jarW + 1}" height="4" rx="1" fill="#5a5560" ${ol('#2a2530', 1)}/><rect x="${jx - jarW / 2 + 1.6}" y="${cy + 28.5}" width="2" height="7" rx="1" fill="#fff" opacity=".7"/></g>`;
    });
    // near arms in front
    if (view !== 'side') {
      s += drawArm([L + 2, 116], la);
      if (view === 'front') s += drawArm([R - 2, 116], ra);
      else s += drawArm([R - 6, 116], [[ra[0][0] - 6, ra[0][1]], [ra[1][0] - 6, ra[1][1]]]);
    } else {
      const sp = { happy: [[118, 156], [138, 162]], wow: [[96, 98], [100, 72]], think: [[118, 156], [136, 160]], wink: [[92, 100], [96, 74]] }[m];
      s += drawArm([104, 126], sp);
    }
    return s + `</g>`;
  }

  // ---------- MR. HOOT ----------
  function hoot(m = 'happy', opts = {}) {
    const view = opts.view || 'front', t = T[view];
    const sx = 22 * t;
    let s = `<g class="hoot">` + shadow(46);
    // feet
    const feet = view === 'side' ? [94, 106] : [84, 116];
    feet.forEach(x => s += `<path d="M${x - 9} 191 q2 -9 9 -12 q7 3 9 12 M${x} 179 v12" fill="${C.hFeet}" ${ol('#a5601a', 1.8)}/>`);
    // tail
    s += `<path d="M86 172 L100 188 L114 172 Z" fill="${C.hBrownDk}"/>`;
    // body
    const brx = 54 - 8 * t;
    s += `<ellipse cx="100" cy="128" rx="${brx}" ry="56" fill="${C.hBrown}" ${ol(C.hBrownDk, 2.4)}/>`;
    // speckled cream chest peeking above the apron
    s += `<ellipse cx="${100 + sx * .6}" cy="126" rx="${34 - 10 * t}" ry="40" fill="${C.hCream}"/>`;
    for (let i = 0; i < 9; i++) { const x = 100 + sx * .6 + ((i % 3) - 1) * 14 * (1 - .3 * t), y = 98 + Math.floor(i / 3) * 10; s += `<path d="M${x - 3} ${y} q3 3 6 0" stroke="${C.hBrown}" stroke-width="1.8" fill="none" stroke-linecap="round"/>`; }
    // green apron: bib + skirt, neck strap, waist ties, pocket
    const ax = 100 + sx * .7, aw = 30 - 9 * t, skw = 42 - 12 * t;
    s += `<path d="M${ax - aw} 122 L${ax - aw + 4} 108 L${ax + aw - 4} 108 L${ax + aw} 122 L${ax + skw} 176 Q${ax} 184 ${ax - skw} 176 Z" fill="${C.hApron}" ${ol('#2a5a24', 2.2)}/>`;
    s += `<path d="M${ax - aw - 4} 128 Q${ax} 134 ${ax + aw + 4} 128" stroke="${C.hApronDk}" stroke-width="5" fill="none" stroke-linecap="round"/>`;
    s += `<path d="M${ax - 14 * (1 - .3 * t)} 146 h${28 * (1 - .3 * t)} v14 q-${14 * (1 - .3 * t)} 4 -${28 * (1 - .3 * t)} 0 Z" fill="${C.hApronDk}" ${ol('#2a5a24', 1.6)}/>`;
    if (view !== 'side') s += `<path d="M${ax - aw - 4} 130 q-8 6 -4 14 M${ax - aw - 4} 130 q-12 2 -12 10" stroke="${C.hApronDk}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    // wings
    const wing = (x, flip, raised) => raised
      ? `<path d="M${x} 110 Q${x + 30 * flip} 120 ${x + 10 * flip} 150 Q${x + 34 * flip} 130 ${ax + 4} 94 Q${x + 20 * flip} 96 ${x} 110 Z" fill="${C.hBrownDk}" ${ol('#3e2610', 2)}/>`
      : `<path d="M${x} 104 Q${x - 18 * flip} 130 ${x - 6 * flip} 168 Q${x + 10 * flip} 150 ${x + 12 * flip} 120 Z" fill="${C.hBrownDk}" ${ol('#3e2610', 2)}/><path d="M${x - 4 * flip} 140 l${4 * flip} -4 M${x - 3 * flip} 152 l${4 * flip} -4" stroke="${C.hBrown}" stroke-width="2" stroke-linecap="round"/>`;
    const wingUp = (x, flip) => `<path d="M${x} 108 Q${x - 26 * flip} 92 ${x - 30 * flip} 70 Q${x - 14 * flip} 80 ${x + 6 * flip} 122 Z" fill="${C.hBrownDk}" ${ol('#3e2610', 2)}/>`;
    if (view === 'side') s += wing(96, -1);
    else {
      s += (m === 'wow' ? wingUp(52 + 4 * t, 1) : wing(52 + 4 * t, 1));
      if (m === 'think') s += '';
      else if (m === 'wow') s += wingUp(148 - 10 * t, -1);
      else s += wing(148 - 10 * t, -1);
    }
    // head
    const hx = 100 + sx * .3;
    const tuft = (x, f) => `<path d="M${x} 40 Q${x - 6 * f} 20 ${x - 2 * f} 4 Q${x + 6 * f} 12 ${x + 10 * f} 8 Q${x + 12 * f} 18 ${x + 28 * f} 26 Z" fill="${C.hBrown}" ${ol(C.hBrownDk, 2)}/><path d="M${x + 2 * f} 30 Q${x + 2 * f} 18 ${x + 4 * f} 12 M${x + 10 * f} 30 Q${x + 10 * f} 22 ${x + 12 * f} 16" stroke="${C.hBrownDk}" stroke-width="1.6" fill="none" stroke-linecap="round"/>`;
    s += tuft(hx - 50, 1);
    if (view !== 'side') s += tuft(hx + 50 - 10 * t, -1);
    s += `<ellipse cx="${hx}" cy="62" rx="${56 - 10 * t}" ry="44" fill="${C.hBrown}" ${ol(C.hBrownDk, 2.4)}/>`;
    // head speckles
    [[-30, 30], [-18, 24], [18, 24], [30, 30], [-40, 50], [40, 50]].forEach(([a, b]) => { if (view === 'side' && a > 0) return; s += `<path d="M${hx + a - 3} ${b} q3 3 6 0" stroke="${C.hBrownDk}" stroke-width="1.8" fill="none" stroke-linecap="round"/>`; });
    // facial disc + eyes + glasses
    const fx = 100 + sx;
    const eyesP = view === 'side' ? [[fx + 14, .6]] : view === 'q' ? [[fx - 18, 1], [fx + 18, .78]] : [[fx - 20, 1], [fx + 20, 1]];
    eyesP.forEach(([x, k]) => s += `<ellipse cx="${x}" cy="62" rx="${22 * k}" ry="22" fill="${C.hFace}"/>`);
    eyesP.forEach(([x, k], i) => {
      const closed = m === 'wink' && i === eyesP.length - 1;
      const g = inner => `<g transform="translate(${x} 62) scale(${k} 1)">${inner}</g>`;
      if (closed) { s += g(`<path d="M-10 2 Q0 -7 10 2" stroke="${C.ink}" stroke-width="3.2" fill="none" stroke-linecap="round"/>`); }
      else {
        const pr = m === 'wow' ? 7.5 : 5.6, ly = m === 'think' ? -3 : 0, lx = (m === 'think' ? 3 : 0) + (view === 'q' ? 2 : view === 'side' ? 4 : 0);
        s += g(`<circle r="14" fill="${C.hAmber}" ${ol('#a5601a', 1.8)}/><circle cx="${lx}" cy="${ly}" r="${pr}" fill="#1a0f08"/><circle cx="${lx + 3}" cy="${ly - 3.5}" r="2.6" fill="#fff"/>`);
        if (m === 'think') s += g(`<path d="M-14.5 -2 A14.5 14.5 0 0 1 14.5 -2 Z" fill="${C.hBrown}"/><path d="M-14 -2 H14" stroke="${C.hBrownDk}" stroke-width="1.8"/>`);
        if (m === 'happy' || m === 'wink') s += g(`<path d="M-11 13 Q0 8 11 13" stroke="${C.hFace}" stroke-width="5" fill="none"/>`);
      }
      // brows (feather tufts)
      const by = m === 'wow' ? -24 : -20;
      s += g(`<path d="M-14 ${by + 4} Q0 ${by - 4} 14 ${by + (m === 'think' && i === 0 ? -2 : 4)}" stroke="${C.hBrownDk}" stroke-width="3.4" fill="none" stroke-linecap="round"/>`);
      s += g(`<circle r="17.5" fill="none" stroke="${C.hGold}" stroke-width="3.4"/><circle r="17.5" fill="#fff" opacity=".1"/><path d="M-10 -10 q4 -4 9 -5" stroke="#fff" stroke-width="2" opacity=".6" fill="none" stroke-linecap="round"/>`);
    });
    if (view !== 'side') { const [a] = eyesP[0], [b, k] = eyesP[1]; s += `<path d="M${a + 17.5} 60 Q${(a + b) / 2 + 2 * (k - 1)} 54 ${b - 17.5 * k} 60" stroke="${C.hGold}" stroke-width="3" fill="none"/>`; }
    else s += `<path d="M${fx + 14 - 10.5} 60 L${fx - 18} 58" stroke="${C.hGold}" stroke-width="3" stroke-linecap="round"/>`;
    // beak
    const bx = view === 'side' ? fx + 30 : view === 'q' ? fx + 3 : fx;
    if (m === 'wow') s += `<ellipse cx="${bx + (view === 'side' ? 4 : 0)}" cy="90" rx="${view === 'side' ? 4 : 6}" ry="7" fill="#7a2630" ${ol('#4a1218', 1.4)}/>`;
    if (view === 'side') s += `<path d="M${bx - 6} 70 Q${bx + 10} 70 ${bx + 8} 88 Q${bx} 82 ${bx - 6} 84 Z" fill="${C.hBeak}" ${ol('#a5601a', 1.8)}/>`;
    else s += `<path d="M${bx - 8} 74 Q${bx} 70 ${bx + 8} 74 L${bx + 1} 94 Q${bx} 96 ${bx - 1} 94 Z" fill="${C.hBeak}" ${ol('#a5601a', 1.8)}/>`;
    // red bow tie
    const tx = 100 + sx * .65, tk = 1 - .45 * t;
    s += `<g transform="translate(${tx} 106) scale(${tk} 1)"><path d="M0 0 L-17 -9 Q-21 0 -17 9 Z M0 0 L17 -9 Q21 0 17 9 Z" fill="${C.hBow}" ${ol('#8a1a14', 1.8)}/><path d="M-12 -3 l-2 6 M12 -3 l2 6" stroke="#ff7a6a" stroke-width="1.6" stroke-linecap="round"/><rect x="-5" y="-5" width="10" height="10" rx="3" fill="${C.hBow}" ${ol('#8a1a14', 1.8)}/></g>`;
    // a raised wing in 'think' goes in front of the body/apron but behind beak area – redraw tip near the chin
    if (m === 'think' && view !== 'side') { const w = 148 - 10 * t, tipx = bx + 8; s += `<path d="M${w - 4} 104 Q${w + 16} 112 ${w + 8} 134 Q${w - 4} 130 ${tipx} 100 Q${tipx + 14} 92 ${w - 4} 104 Z" fill="${C.hBrownDk}" ${ol('#3e2610', 2)}/><path d="M${w + 4} 126 q-6 -6 -12 -8 M${w - 6} 116 q-8 -4 -14 -6" stroke="${C.hBrown}" stroke-width="2" fill="none" stroke-linecap="round"/>`; }
    return s + `</g>`;
  }

  const CAST = { duggu, chia, pip, hoot, football, star, palette: C };
  root.MVK27 = CAST;
  if (typeof module !== 'undefined') module.exports = CAST;
})(typeof window !== 'undefined' ? window : globalThis);
