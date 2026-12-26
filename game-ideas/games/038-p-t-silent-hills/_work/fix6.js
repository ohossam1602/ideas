const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("06-sound-and-music.md",[
["and two forum players took their headphones off because it was too much.","one forum player took his headset off after a few minutes and another had to pause the game only because of the sound."],
["| Too much for some: headphones off after a few minutes, one paused only because of the sound |","| Too much for some: one took the headset off, one paused only because of the sound (AVForums, 2014) |"],
]);
