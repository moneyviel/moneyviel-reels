// Studio upload helper (pasted/eval'd in a studio.youtube.com upload page). __run(date,file,"Dec 18, 2026",sha,channelId,madeForKids,ytJsonUrl)
// Then pick the time item with a real click (find "7:30 PM"/"6:00 PM" option), then __done("Dec 18, 2026 7:30 PM").
window.__run = (date, file, dstr, sha, chan, kids, ytsrc, playlist) => { window.__S={st:'start'}; (async()=>{const S=window.__S; const sleep=ms=>new Promise(r=>setTimeout(r,ms)); try{
 if(ytcfg.get('CHANNEL_ID')!==chan){S.st='WRONG CHANNEL';return}
 const Y=await (await fetch(ytsrc)).json(); const it=Y.find(x=>x.date===date); if(!it){S.st='no item';return}
 S.st='fetching';
 const r=await fetch(`https://raw.githubusercontent.com/moneyviel/moneyviel-reels/${sha}/${file}`); const rd=r.body.getReader(); const parts=[]; S.got=0; for(;;){const {done,value}=await rd.read(); if(done)break; parts.push(value); S.got+=value.length}
 const inp=document.querySelector('input[type=file]'); const dt=new DataTransfer(); dt.items.add(new File([new Blob(parts)],file.split('/').pop(),{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
 S.st='attached';
 let t; for(let i=0;i<60&&!(t=document.querySelector('#title-textarea #textbox'));i++) await sleep(500);
 await sleep(1500);
 const set=(el,v)=>{el.focus();document.execCommand('selectAll');document.execCommand('insertText',false,v)};
 set(t,it.title); await sleep(400); set(document.querySelector('#description-textarea #textbox'),it.desc); await sleep(400);
 const d=document.querySelector('ytcp-uploads-dialog');
 if(playlist){ d.querySelector('ytcp-video-metadata-playlists ytcp-dropdown-trigger, #playlists-container ytcp-dropdown-trigger')?.click(); await sleep(1500);
   const lab=[...document.querySelectorAll('ytcp-checkbox-group #checkbox-label, ytcp-playlist-dialog span.label-text, ytcp-playlist-dialog #label')].find(x=>x.innerText.trim()===playlist);
   S.playlist=!!lab; if(lab){ (lab.closest('li')?.querySelector('ytcp-checkbox-lit,#checkbox')||lab).click(); await sleep(600);} 
   [...document.querySelectorAll('ytcp-playlist-dialog ytcp-button, ytcp-playlist-dialog button')].find(b=>/done/i.test(b.innerText))?.click(); await sleep(1000); }
 d.querySelector(`tp-yt-paper-radio-button[name="${kids?'VIDEO_MADE_FOR_KIDS_MFK':'VIDEO_MADE_FOR_KIDS_NOT_MFK'}"]`)?.click(); await sleep(400);
 d.querySelector('#toggle-button')?.click(); await sleep(1200);
 const tags=Array.isArray(it.tags)?it.tags.join(', '):it.tags;
 const ti=d.querySelector('#tags-container input'); ti.focus(); document.execCommand('insertText',false,tags+','); ti.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true})); await sleep(600);
 S.chips=d.querySelectorAll('#tags-container ytcp-chip').length;
 const opts=kids?['VIDEO_PAID_PRODUCT_PLACEMENT_NO','VIDEO_HAS_ALTERED_CONTENT_NO']:['REMIX_SOURCE_OPTION_VISUAL_OPT_OUT_AND_PERFORM_ACTIONS','VIDEO_PAID_PRODUCT_PLACEMENT_NO','VIDEO_HAS_ALTERED_CONTENT_NO'];
 for(const n of opts){d.querySelector(`tp-yt-paper-radio-button[name="${n}"]`)?.click(); await sleep(300);}
 S.checked=[...d.querySelectorAll('tp-yt-paper-radio-button')].filter(r=>r.hasAttribute('checked')).map(r=>r.getAttribute('name')).join(',');
 S.title=t.innerText;
 for(let i=0;i<3;i++){d.querySelector('#next-button').click(); await sleep(1600);}
 d.querySelector('#second-container-expand-button')?.click(); await sleep(1000);
 d.querySelector('#datepicker-trigger').click(); await sleep(1200);
 const di=[...document.querySelectorAll('input')].find(x=>x.offsetParent&&/\d{4}$/.test(x.value));
 di.focus(); di.select(); document.execCommand('insertText',false,dstr); di.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true})); await sleep(1200);
 document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',keyCode:27,bubbles:true}));
 S.url=[...d.querySelectorAll('a')].map(a=>a.href).find(h=>/youtu\.be|shorts\//.test(h));
 S.st='ready-for-time';
}catch(e){S.st='err '+e}})(); return 'kicked'};
window.__done=(want)=>{window.__D='wait';(async()=>{const sleep=ms=>new Promise(r=>setTimeout(r,ms));const d=document.querySelector('ytcp-uploads-dialog');const dt=d.querySelector('#datepicker-trigger').innerText.trim();const tm=d.querySelector('#time-of-day-container input').value;const got=(dt+' '+tm).replace(/\s+/g,' ');if(got!==want){window.__D='MISMATCH '+got;return}const b=d.querySelector('#done-button');const l=b.innerText.trim();b.click();await sleep(3500);window.__D=got+' btn:'+l+' | '+[...document.querySelectorAll('tp-yt-paper-dialog,ytcp-dialog')].filter(x=>x.offsetParent).map(x=>x.innerText.slice(0,90)).join(' || ')})();return 'clicked'};
