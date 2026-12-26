const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("11-how-ours-could-be-better.md",[
["Answers 09, \"Why people stopped playing\", point 4. After the end:","Answers 09-7 and the list \"Why people stopped playing\" in 09 (nothing left after the end). After the end:"],
["Answers the gaps in `07-controls-and-interface.md`, section 7. Each important sound","Answers 09-2 and the gaps for deaf and colour-blind players in `07-controls-and-interface.md`, section 7. Each important sound"],
["Keeps 08-8 and 08-10. \"Pass it on\" mode:","Keeps 08-8 and 08-10, answers 09-1 (a shared riddle must never block the way). \"Pass it on\" mode:"],
]);
