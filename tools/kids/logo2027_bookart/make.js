const fs=require('fs');const C=JSON.parse(fs.readFileSync('cast.json'));
const img=(k,x,y,w)=>{const c=C[k];const h=w*c.h/c.w;return `<image href="data:image/png;base64,${c.b}" x="${x}" y="${y}" width="${w}" height="${h}"/>`};
const T=(ch,x,col,rot)=>`<g transform="rotate(${rot} ${x} 430)"><text x="${x}" y="525" text-anchor="middle" font-family="F" font-weight="700" font-size="270" fill="#2b1d3a" opacity=".16" transform="translate(6,9)">${ch}</text><text x="${x}" y="525" text-anchor="middle" font-family="F" font-weight="700" font-size="270" fill="${col}" stroke="#fff" stroke-width="12" paint-order="stroke">${ch}</text></g>`;
const iStem=`<g transform="rotate(4 400 440)"><rect x="372" y="352" width="62" height="176" rx="31" fill="#2b1d3a" opacity=".16" transform="translate(6,9)"/><rect x="368" y="350" width="64" height="178" rx="32" fill="#ffb020" stroke="#fff" stroke-width="12" paint-order="stroke"/></g>`;
const star=(cx,cy,r)=>{let p=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.45:r;p.push((cx+rr*Math.cos(a)).toFixed(1)+','+(cy+rr*Math.sin(a)).toFixed(1))}return `<polygon points="${p.join(' ')}" fill="#ffc533" stroke="#fff" stroke-width="10" paint-order="stroke" stroke-linejoin="round"/>`};
const pill=`<rect x="60" y="270" width="880" height="300" rx="80" fill="#2b1d3a" opacity=".12" transform="translate(0,16)"/><rect x="60" y="270" width="880" height="300" rx="80" fill="#fff"/>`;
const letters=T('K',225,'#ff5c8a',-6)+iStem+T('D',585,'#4cc3ff',-4)+T('S',790,'#7a5cff',6);
const word=(x,y,s=92)=>`<text x="${x}" y="${y}" text-anchor="middle" font-family="F" font-weight="600" font-size="${s}" fill="#3b1f8f" letter-spacing="2" stroke="#fff" stroke-width="10" paint-order="stroke">money<tspan fill="#e0408f">viel</tspan></text>`;
const spark=`<path d="M935 205 l14 34 34 14 -34 14 -14 34 -14 -34 -34 -14 34 -14z" fill="#ffc533"/>`;
const opt={
1: img('pip_head',40,85,250)+img('duggu_head',590,140,170)+img('chia_head',745,150,150)+pill+letters+star(400,300,46)+word(560,120,84),
2: word(500,95,84)+img('hoot_head',95,115,190)+img('duggu_head',305,120,175)+img('chia_head',500,128,160)+img('pip_head',690,135,210)+pill+letters+star(400,300,46),
3: img('duggu_head',380,150,160)+img('chia_head',540,158,140)+pill+letters+star(400,300,46)+img('hoot_full',-45,215,185)+img('pip_full',862,355,165)+word(500,110,84),
};
for(const k in opt){fs.writeFileSync(`opt${k}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 0 1040 640" width="1040" height="640"><style>@font-face{font-family:F;src:url(Fredoka.ttf)}</style>${opt[k]}</svg>`);
fs.writeFileSync(`opt${k}.html`,`<html><head><style>@font-face{font-family:F;src:url(Fredoka.ttf)}body{margin:0;background:linear-gradient(180deg,#8fdcff,#c9b6ff)}</style></head><body>${fs.readFileSync(`opt${k}.svg`,'utf8').replace('width="1040" height="640"','width="1040" height="640"')}</body></html>`);}
