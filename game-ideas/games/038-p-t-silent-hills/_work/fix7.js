const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("08-what-players-liked.md",[
["In both forums the first reason named.","In both forums it is the reason named most."],
["- **How often:** 4 of 46 reviews praise it as an idea; the blog and many posts retell \"their\" changes.","- **How often:** 3 of 46 reviews praise it as an idea; the blog and many posts retell \"their\" changes."],
["- **How often:** 2 reviews, about 10 forum posts.","- **How often:** 1 review, about 10 forum posts."],
["- **How often:** 3 forum posts; no review complains","- **How often:** 2 forum posts; no review complains"],
]);
