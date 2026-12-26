// usage: node show.js MAXCHARS N34 P118 ...
const fs=require('fs');const [,,max,...ids]=process.argv;const want=new Set(ids);const m={};
for(const l of fs.readFileSync('D:/Omar Games/games/015-farming-simulator-25/_work/reviews/raw.jsonl','utf8').split('\n')){if(!l.trim())continue;const r=JSON.parse(l);if(want.has(r.n))m[r.n]=r;}
for(const i of ids){const r=m[i];if(!r){console.log(i+': NOT FOUND');continue;}console.log(`[${r.n}] ${r.date} ${r.hours_then}h (now ${r.hours_total}h) ${r.language} helpful ${r.helpful}: ${r.text.replace(/\s+/g,' ').slice(0,+max)}\n`);}
