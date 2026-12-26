const fs=require("fs");
const dir="D:/Omar Games/games/038-p-t-silent-hills/";
function fix(file,pairs){let t=fs.readFileSync(dir+file,"utf8");for(const [a,b] of pairs){if(!t.includes(a)){console.log("MISSING in "+file+": "+a.slice(0,70));continue;}t=t.replace(a,b);}fs.writeFileSync(dir+file,t);}
fix("05-story-and-characters.md",[
["| Who is Lisa? | the wife; or the neighbour or lover; or the girl | only the wall sentence names her |","| Who is Lisa? | the murdered wife and mother (BFI, TV Tropes); one fan linked her to nurse Lisa of the first Silent Hill (Kotaku) | only the wall sentence names her; the blood on the dress fits the news |"],
["| Who are you? | the father; a second self; the grown son; an outsider who is made to feel it | first voice, bag speech |","| Who are you? | the husband, or some poor man who is taken for him (TV Tropes); one of several selves (Kotaku) | first voice, bag speech |"],
["| Whose child is it? | the husband's; the boss's (\"ten months\") | the child's own words |","| Whose child is it? | left open by the remark \"ten months back\" (own reading, guess) | the child's own words |"],
["| Who writes the letter signed \"J.\"? | \"Jarith\", \"Jack\", unknown | none |","| Who writes the letter signed \"J.\"? | \"Jarith\" was a popular fan name (Kotaku; GamesRadar); the voice file of the game knows only \"Jack\" (port) | none |"],
["| Who are \"they\"? | aliens, demons, the town itself | Swedish speech |","| Who are \"they\"? | aliens was one well-known guess (Kotaku, 2014-09-19) | Swedish speech |"],
["| Who speaks at the end? | the dead son | his light, bored tone |","| Who speaks at the end? | one of the dead children (guess from \"he goes and kills us all\") | the words |"],
["Sources for the guesses: Kotaku, 2014-08-14 and 2014-09-19; silenthillmemories.net; Polygon, 2014-10-03, which tells of two fans who spent over 60 hours on it. The same article gives the rule behind it:","Sources: BFI, 2024-08-12; TV Tropes; Kotaku, 2014-08-14 and 2014-09-19; silenthillmemories.net. Polygon (2014-10-03) tells of two fans who spent over 60 hours on such questions and gives the rule behind it:"],
["- **Habit:** heavy steps, light sway, no word, no scream except when he dies.","- **Habit:** audible steps, light sway, no word."],
["Starts as normal news, then turns to you, then preaches in Swedish. \"The radio knows I am here\" is one of the best moments of the game.","Starts as normal news, then turns to you, then preaches in Swedish. The moment when the reader suddenly says \"look behind you\" is named again and again as one of the best of the game (for example AV Club, 2024-08-06)."],
["| P.T. was no part of it: other story, other view | silenthillmemories.net; Wikipedia |","| P.T. was no part of it, but a separate idea made only for the teaser | silenthillmemories.net; Wikipedia |"],
["a spoiled son who calls being murdered unoriginal","a dead child who calls being murdered unoriginal"],
]);
