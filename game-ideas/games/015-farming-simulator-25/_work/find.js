// usage: node find.js "regex" [kind] [context chars] [max]
const fs=require('fs');const [,,re,kind,ctx=160,max=60]=process.argv;
const R=new RegExp(re,'i');let n=0,c={positive:0,negative:0},tot={positive:0,negative:0};const out=[];
for(const l of fs.readFileSync('D:/Omar Games/games/015-farming-simulator-25/_work/reviews/raw.jsonl','utf8').split('\n')){if(!l.trim())continue;const r=JSON.parse(l);tot[r.kind]++;const m=R.exec(r.text);if(!m)continue;c[r.kind]++;if(kind&&kind!=='all'&&r.kind!==kind)continue;
const a=Math.max(0,m.index-ctx),b=Math.min(r.text.length,m.index+m[0].length+ +ctx);out.push(`${r.n}|${r.date.slice(0,7)}|${r.hours_then}h|${r.language}: ${a?'...':''}${r.text.slice(a,b).replace(/\s+/g,' ')}${b<r.text.length?'...':''}`);}
console.log('totals',JSON.stringify(tot),'hits',JSON.stringify(c));out.slice(0,max).forEach(x=>console.log(x));
