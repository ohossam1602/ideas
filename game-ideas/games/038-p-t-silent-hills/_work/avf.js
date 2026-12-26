// strips forum member data from a saved AVForums page; prints only date and message
const fs=require("fs");
const drop=/^(#####|Joined|Messages|Reaction score|Points|Age|Location|Solutions|Click to expand|XBL|PSN|TCL|RIP|Youtube|DriveClub|iPhone|PS5:|Nintendo Switch|Currently own|- #\d+)/;
for(const f of process.argv.slice(2)){
 const t=fs.readFileSync(f,"utf8").split(/\n#### /).slice(1);
 console.log("=== "+f.split(/[\\/]/).pop());
 for(const p of t){
  const m=p.match(/- (\w{3} \d+, \d{4})\n- #(\d+)\n([\s\S]*)/); if(!m) continue;
  const body=m[3].split("\n").map(s=>s.trim()).filter(s=>s&&!drop.test(s)&&!/^\w$/.test(s)).join(" ");
  if(body.length>25) console.log("#"+m[2]+" ["+m[1]+"] "+body.slice(0,900));
 }
}
