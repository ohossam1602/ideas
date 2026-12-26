const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("04-art-and-look.md",[
["In 28 of the 41 pictures measured more than half of the picture lies under one tenth of full brightness (corridor at first look 30 %, HELLO and maze loops 80 to 97 %).","In 27 of the 41 pictures measured more than half of the picture lies under one tenth of full brightness (pixel value under 26 of 255). The first corridor has 30 %, the red loops 64 to 97 %."],
["- **Corridor:** taller than wide, about one and a half arm spans across, with straight lines","- **Corridor:** taller than wide, about 1.5 to 2 metres across (guess, from the width of the doors), with straight lines"],
["In the ending fog, wet ground, leaves blowing over the road (`087-ending-empty-street.jpg`).","In the ending: fog lit by the lamps, wet road, fallen leaves and litter (`087-ending-empty-street.jpg`)."],
["Walk is slow with a drag; the rush has no wind-up.","The walk is slow; the rush gets faster until she reaches you (port)."],
["- **Things:** lantern swings and squeaks, fridge jerks","- **Things:** lantern swings on its chain, fridge jerks"],
]);
