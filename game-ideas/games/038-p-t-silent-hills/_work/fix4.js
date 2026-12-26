const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("05-story-and-characters.md",[
["The moment when the reader suddenly says \"look behind you\" is named again and again as one of the best of the game (for example AV Club, 2024-08-06).","The AV Club (2024-08-06) builds its whole look back on the game around the moment when the reader suddenly says \"look behind you\"."],
]);
