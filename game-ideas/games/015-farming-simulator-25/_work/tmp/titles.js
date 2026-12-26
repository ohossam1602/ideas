const fs=require('fs');
const rows=fs.readFileSync('tmp/sources.md','utf8').split('\n').filter(l=>l.startsWith('| http')).map(l=>{const c=l.split('|').map(s=>s.trim());return {url:c[1],date:c[2],ans:c[3]};});
const map={};for(const f of fs.readdirSync('pages')){const t=fs.readFileSync('pages/'+f,'utf8');const m=t.match(/^ADDRESS:\s*(\S+)/m);if(!m)continue;const lines=t.split('\n');let title='';for(const l of lines){const x=l.match(/^#{1,2} +(.+)/);if(x&&!/^News \|/.test(x[1])&&!/^(Menu|Navigation)/i.test(x[1])){title=x[1].trim();break;}}map[m[1]]=title;}
for(const r of rows)console.log(r.url+' || '+r.ans+' || '+(map[r.url]||'?'));
