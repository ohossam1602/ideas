const fs=require('fs');
const R=fs.readFileSync('reviews/raw.jsonl','utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l));
const M=new Map(R.map(r=>[r.n,r]));
for(const spec of process.argv.slice(2)){const [id,kw,len]=spec.split('~');const r=M.get(id);if(!r){console.log(id,'-');continue}const t=(r.text||'').replace(/\s+/g,' ');let i=0;if(kw){const m=t.match(new RegExp(kw,'i'));if(m)i=m.index}const L=+(len||220);console.log(`${id} [${r.language} h${r.helpful}]: ${t.slice(Math.max(0,i-60),i+L)}`)}
