// MoneyViel Kids logo refresh (2027 cast). Same name, colours and shape as logo.js (white pill + toy-block K I D S + "moneyviel"),
// with the new cast: Pip (robot piggy bank, gold-star antenna), Duggu & Chia peeking over the box.
// kidsLogo2027(option 1|2|3, {w}) -> SVG string. Needs cast2027.js (MVK27) and the Fredoka font as family "F".
(function(root){
const C=()=>root.MVK27;
const T=(ch,x,col,rot)=>`<g transform="rotate(${rot} ${x} 430)"><text x="${x}" y="525" text-anchor="middle" font-family="F" font-weight="700" font-size="270" fill="#2b1d3a" opacity=".16" transform="translate(6,9)">${ch}</text><text x="${x}" y="525" text-anchor="middle" font-family="F" font-weight="700" font-size="270" fill="${col}" stroke="#fff" stroke-width="12" paint-order="stroke">${ch}</text></g>`;
const iStem=`<g transform="rotate(4 400 440)"><rect x="372" y="352" width="62" height="176" rx="31" fill="#2b1d3a" opacity=".16" transform="translate(6,9)"/><rect x="368" y="350" width="64" height="178" rx="32" fill="#ffb020" stroke="#fff" stroke-width="12" paint-order="stroke"/></g>`;
const starDot=(x,y,r)=>`<g transform="translate(6,8)" opacity=".16">${C().star(x,y,r,'#2b1d3a','#2b1d3a')}</g>${C().star(x,y,r,'#ffc533','#fff').replace('stroke-width="2"','stroke-width="9" paint-order="stroke"')}${C().star(x,y,r*.94)}<circle cx="${x-r*.25}" cy="${y-r*.3}" r="${r*.12}" fill="#fff6c8"/>`;
const word=(x=640)=>`<text x="${x}" y="235" text-anchor="middle" font-family="F" font-weight="600" font-size="92" fill="#3b1f8f" letter-spacing="2">money<tspan fill="#e0408f">viel</tspan></text>`;
const spark=(x,y,s,c)=>`<path d="M${x} ${y-s} l${s*.4} ${s*.6} ${s*.6} ${s*.4} -${s*.6} ${s*.4} -${s*.4} ${s*.6} -${s*.4} -${s*.6} -${s*.6} -${s*.4} ${s*.6} -${s*.4}z" fill="${c}"/>`;
// a kid peeking over the top edge of the box: body hidden behind the box, two hands gripping the edge
const peekBody=(fn,cx,sc,mood)=>`<g transform="translate(${cx-100*sc} ${276-100*sc}) scale(${sc})">${fn(mood,{ball:false})}</g>`;
const peekHands=(cx,sc)=>[-1,1].map(k=>`<g transform="translate(${cx+k*34*sc} 272)"><ellipse rx="${11*sc}" ry="${9*sc}" fill="#dfa577" stroke="#8a5534" stroke-width="${2.4*sc}"/><path d="M${-4*sc} ${-2*sc} v${6*sc} M${2*sc} ${-3*sc} v${7*sc}" stroke="#8a5534" stroke-width="${1.6*sc}"/></g>`).join('');
const box=`<rect x="60" y="270" width="880" height="300" rx="80" fill="#2b1d3a" opacity=".12" transform="translate(0,16)"/><rect x="60" y="270" width="880" height="300" rx="80" fill="#fff" stroke="#e9e2f2" stroke-width="5"/>`;
const letters=T('K',225,'#ff5c8a',-6)+iStem+T('D',585,'#4cc3ff',-4)+T('S',790,'#7a5cff',6);
function kidsLogo2027(opt=1,o={}){
  let g='';
  if(opt===1){ // Pip takes Piggu's seat, his gold star becomes the dot of the i
    g+=box+letters+starDot(402,282,44);
    g+=`<g transform="translate(40,80) scale(1)">${C().pip('happy')}</g>`;
    g+=word()+spark(930,215,38,'#ffc533')+spark(836,140,22,'#ff5c8a')+spark(880,600,18,'#4fd36b');
  } else if(opt===2){ // Duggu & Chia peek over the box, Pip's star dots the i
    g+=peekBody(C().chia,300,1.3,'happy')+peekBody(C().duggu,150,1.3,'wink');
    g+=box+peekHands(150,1.3)+peekHands(300,1.3)+letters+starDot(402,282,44);
    g+=word(660)+spark(930,215,38,'#ffc533')+spark(850,140,22,'#ff5c8a');
  } else { // the full new crew: Duggu peeks left, Chia peeks right, Pip sits on the i
    g+=peekBody(C().duggu,160,1.15,'happy')+peekBody(C().chia,860,1.1,'happy');
    g+=box+peekHands(160,1.15)+peekHands(860,1.1)+letters;
    g+=`<g transform="translate(338,238) scale(.62)">${C().pip('wow')}</g>`;
    g+=`<text x="560" y="225" text-anchor="middle" font-family="F" font-weight="600" font-size="84" fill="#3b1f8f" letter-spacing="2">money<tspan fill="#e0408f">viel</tspan></text>`;
    g+=spark(500,120,22,'#ff5c8a')+spark(770,130,18,'#4cc3ff');
  }
  const W=o.w||1000;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 40 1000 590" width="${W}" height="${W*0.59}">${g}</svg>`;
}
root.kidsLogo2027=kidsLogo2027;})(typeof window!=='undefined'?window:globalThis);
