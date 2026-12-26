// prints the full text of chosen reviews (without names) and writes a small source file for the quote check
const fs=require('fs');const base='D:/Omar Games/games/';
const want={ '043-visage':['N20','N362','N522','N529','N812','N938','N982','P4','P5','P46','P51','P102','P109','P119','P202','P373','P383','P702','P731','P863','P995'],
 '044-madison':['N208','P29','P718','P821','N440'], '036-amnesia-the-dark-descent':['N696'] };
for(const d in want){const L=fs.readFileSync(base+d+'/_work/reviews/raw.jsonl','utf8').split('\n').filter(Boolean).map(x=>JSON.parse(x));
 for(const n of want[d]){const r=L.find(x=>x.n===n);if(!r){console.log('?',d,n);continue}
  const t=r.text.replace(/\s+/g,' ');const re=/\bP\.?\s?T\b|Silent Hills|playable teaser/ig;let m,parts=[];let last=-1000;
  while((m=re.exec(t))){if(m.index-last<350)continue;last=m.index;parts.push(t.slice(Math.max(0,m.index-260),m.index+520));}
  console.log(`## ${d.slice(0,3)} ${n} ${r.kind} ${r.date} ${r.language} hours ${r.hours_total}: `+parts.join(' ... ').slice(0,1500)+'\n');}}
