const fs=require('fs');const dir='D:/Omar Games/games/038-p-t-silent-hills/_work/';
const t=fs.readFileSync(dir+'pages/metacritic-com-game-pt-user-reviews-platform-playstation-4-55af9.txt','utf8').split('\n').map(s=>s.trim()).filter(Boolean);
const mon=/^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}, 20\d\d$/;let R=[];
for(let i=0;i<t.length;i++){if(mon.test(t[i])&&/^\d+$/.test(t[i+1])){let j=i+3,b=[];while(j<t.length&&!/^PlayStation 4 Report$/.test(t[j])&&!mon.test(t[j])){b.push(t[j]);j++}R.push({d:t[i],s:+t[i+1],x:b.join(' ')})}}
const h={};R.forEach(r=>h[r.s]=(h[r.s]||0)+1);console.log('all',R.length,h);
const W=R.filter(r=>!/^\[SPOILER ALERT/.test(r.x)&&r.x.length>0);const g={};W.forEach(r=>g[r.s]=(g[r.s]||0)+1);console.log('with text',W.length,g);
const y={};W.forEach(r=>{const k=r.d.slice(-4);y[k]=(y[k]||0)+1});console.log(y);
fs.writeFileSync(dir+'tmp/meta.txt',W.map((r,i)=>`M${i+1} | ${r.d} | ${r.s} | ${r.x}`).join('\n\n'));
console.log(fs.readFileSync(dir+'tmp/meta.txt','utf8').split('\n\n').slice(36).join('\n\n'));
