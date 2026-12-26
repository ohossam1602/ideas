const fs=require('fs'),path=require('path');
const re=new RegExp(process.argv[2],'i');const max=+process.argv[3]||6;const w=+process.argv[4]||170;
const dirs=['pages','steam','reviews'];let out=[];
for(const d of dirs){for(const f of fs.readdirSync(d)){if(!/\.(txt|md)$/.test(f))continue;if(/press-giants|appdetails|appreviews/.test(f))continue;
const t=fs.readFileSync(path.join(d,f),'utf8');let m,g=new RegExp(process.argv[2],'ig'),c=0;
while((m=g.exec(t))&&c<2){const s=Math.max(0,m.index-w),e=Math.min(t.length,m.index+w);out.push(`[${d}/${f.slice(0,38)}] ${t.slice(s,e).replace(/\s+/g,' ')}`);c++;g.lastIndex=e;}}}
console.log(out.length+' places');console.log(out.slice(0,max).join('\n'));
