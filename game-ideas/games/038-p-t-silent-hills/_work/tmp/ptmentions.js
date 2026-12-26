const fs=require('fs');
const base='D:/Omar Games/games/';
const re=/\bP\s?\.\s?T\s?\.?(?![a-z])|Silent Hills\b|playable teaser|7780|(?:\bPT\b(?=.{0,60}(?:demo|kojima|silent|hallway|corridor|teaser|horror|game|konami|inspired|style|like)))|(?:(?:demo|kojima|silent|hallway|corridor|teaser|horror|like|by|of|to|than|from|the|since|as).{0,40}\bPT\b)/i;
const dirs=process.argv.slice(2);
let out=[];
for(const d of dirs){
  const f=base+d+'/_work/reviews/raw.jsonl';
  const L=fs.readFileSync(f,'utf8').split('\n').filter(Boolean);
  for(const l of L){let r;try{r=JSON.parse(l)}catch(e){continue}
    if(!re.test(r.text))continue;
    const t=r.text.replace(/\s+/g,' ');
    // keep sentences near the mention
    const S=t.split(/(?<=[.!?])\s+(?=[A-Z0-9"'(\[])/);
    let keep=[];S.forEach((s,i)=>{if(re.test(s)||/\bP\.?T\b/.test(s))keep.push(i)});
    let ix=new Set();keep.forEach(i=>{ix.add(i);});
    const x=[...ix].sort((a,b)=>a-b).map(i=>S[i]).join(' | ').slice(0,420);
    out.push(`${d.slice(0,3)} ${r.n} ${r.kind[0]} ${r.date} ${r.language}: ${x}`);
  }
}
console.log(out.length);
fs.writeFileSync('D:/Omar Games/games/038-p-t-silent-hills/_work/tmp/ptmentions.txt',out.join('\n'));
