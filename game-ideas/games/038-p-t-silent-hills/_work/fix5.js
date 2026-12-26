const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("04-art-and-look.md",[["- **Things:** lantern swings on its chain, fridge jerks","- **Things:** lantern swings on its chain and creaks (The Japan Times, 2014-09-26), fridge jerks"]]);
