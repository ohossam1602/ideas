const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("09-what-players-disliked.md",[
["Only 3 of the 46 reviews give less than 6/10 in words or score: this game is loved.","Only 2 of the 46 reviews give fewer than 6 points: this game is loved."],
["\"In stuck, no idea what to do, so frustrating, just going in circles.\" (forum, 2014)","\"[I'm] stuck, no idea what to do, so frustrating, just going in circles.\" (forum, 2014)"],
["- **How often:** 12 of 46 reviews are sad or angry about the cancelled game or the publisher; more than 15 posts in the threads of 2015.","- **How often:** about 12 of 46 reviews are sad or angry about the cancelled game or the publisher; more than 10 forum posts of 2015."],
["Den of Geek (2019) calls the ghost design \"derivative\" (long-haired or white-dressed ghosts are known from many films). AV Club finds parts of the story, above all the unborn child and the family murders, cheap and tasteless. Kill Screen sees the shocks as straight from the rule book.","Den of Geek (2019) admits that one could call the ghost design \"derivative\", because the scary female ghost is known from many films. The AV Club (2024) finds the radio report of the murders \"somewhat tasteless\" and the crying baby and the vengeful woman \"shlocky\". Kill Screen (2015): the shocks come \"straight out of the horror rulebook\"."],
["On the day of reading the issue list showed no open fault reports.","The issue list I could open on 2026-12-25 showed no open fault report."],
]);
fix("05-story-and-characters.md",[
["Critics: some found parts of it tasteless or cheap (AV Club, 2024-08-06), the ghost \"derivative\" (Den of Geek, 2019-08-20).","Critics: the AV Club (2024-08-06) finds the murder report \"somewhat tasteless\" and other parts \"shlocky\"; Den of Geek (2019-08-20) says one could call the ghost \"derivative\"."],
]);
