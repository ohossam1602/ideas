// writes the parts of sister-game reviews that speak of P.T. into one text for the quote check (no reviewer names in the data)
const fs=require('fs');const base='D:/Omar Games/games/';const out=base+'038-p-t-silent-hills/_work/pages/steam-reviews-of-visage-and-madison-that-name-p-t.txt';
const G=[['043-visage','Visage','594330'],['044-madison','MADiSON','1670870'],['036-amnesia-the-dark-descent','Amnesia: The Dark Descent','57300']];
const re=/\bP\s?\.\s?T\b|\bPT\b(?!-)|Silent Hills\b|playable teaser/i, not=/PT-BR|PT-PT|em PT\b|tradução ser em PT/;
let o='ADDRESS: https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (Valve review interface, apps 594330, 1670870, 57300; collected for our manuals 043, 044, 036)\nREAD ON: 2026-12-25\n\nParts of Steam reviews of other games that speak of P.T. Numbers N = negative, P = positive, as in those manuals. No names.\n\n';
let sum=[];
for(const [d,name,id] of G){const L=fs.readFileSync(base+d+'/_work/reviews/raw.jsonl','utf8').split('\n').filter(Boolean).map(x=>JSON.parse(x));
 let n=0,p=0,N=0,P=0;const lang={};
 for(const r of L){const neg=r.kind[0]==='n';neg?N++:P++;const t=r.text.replace(/\s+/g,' ');if(!re.test(t.replace(new RegExp(not.source,'g'),'')))continue;
  neg?n++:p++;lang[r.language]=(lang[r.language]||0)+1;
  const rr=new RegExp(re.source,'ig');let m,parts=[],last=-9999;while((m=rr.exec(t))){if(m.index<last)continue;const a=Math.max(0,m.index-300),b=Math.min(t.length,m.index+600);parts.push(t.slice(a,b));last=b}
  o+=`## ${name} ${r.n} | ${r.kind} | ${r.date} | ${r.language} | ${r.hours_total} hours\n${parts.join('\n[...]\n')}\n\n`;}
 sum.push(`${name}: ${n} of ${N} negative and ${p} of ${P} positive name P.T. or Silent Hills`);}
o=o.replace('No names.\n','No names.\n'+sum.join('\n')+'\n');fs.writeFileSync(out,o);console.log(sum.join('\n'),fs.statSync(out).size);
