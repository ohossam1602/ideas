import re
src=open('/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp/edit1.py',encoding='utf-8').read()
exec(src.split("ed('00-overview.md'")[0])
ed('01-gameplay.md',[("money to spend; helpers;","money to spend; helpers at the table;"),
("Death costs nothing but the try: Bob lies there again, and what was opened stays open.","Death costs nothing but the try: the same operation can be started again (P490).")])
ed('02-content.md',[("| His way: tear the ribs off","| That player's way: tear the ribs off")])
ed('03-progression-and-economy.md',[
("| Space | After the last ambulance operation a black disk marked \"???????\" lies on the desk; putting it in means yes (P251) | Heart, kidneys and brain without weight |\n| End | Space done | A diploma (P251); credits (P901 mentions the end, not their form) |",
 "| Space | After the last ambulance operation a black disk marked \"???????\" lies on the desk; putting it in means yes (P251) | Heart, kidneys and brain without weight (with A&E also eyes and teeth). The first of them, the heart, brings a diploma (P251) |\n| End | Not described; probably all operations in space won (guess) | Credits: one player reached them (P901), their form is not told |"),
("| All achievements | 16, 25, 34, 43 and 72 hours for five players | P968, P996, N557, P915, P1007 |",
 "| All achievements | 16, 25, 34, 43 and 72 hours for five players; 14 hours for all there were in the first year | P968, P996, N557, P915, P1007; P26 |\n| Every operation won once | 10 hours, with 41 of 123 achievements | P952 |\n| After the hand is learned | \"After 5 hours\" one player adapted and then ran through 75% of the achievements | P1059 |"),
("| N318 (2017), N742, N971 (2026), P142 |","| N318 (2017), N742, N971 (2026), P142, P1039 (2026) |") if False else ("P142 |\n| Installing A&E","P142, P1039 (2026). One says the opposite: cloud saving exists (P373, 2018) |\n| An update of a Mac wiped everything for one player | N715 (2023) |\n| Installing A&E"),
])
ed('04-art-and-look.md',[
("space costs most, because so many things float (P39).","space costs most, because so many things float (P39). It \"runs terribly\" on one player's MacBook (N760). What the store asks for stands in `00-overview.md`."),
])
ed('05-story-and-characters.md',[
("A run-down hospital in the invented","A hospital in the invented"),
("(P441, P522)","(P441, P522)") if False else ("| Space | A secret government agency wants his skill (P441). Bob is here too, now an astronaut (P522). Passing brings a diploma (P251) | |",
 "| Space | A secret government agency wants his skill (P441); one player tells it as a flight from the FBI (P522). Bob is here too, now an astronaut (P522). Passing the heart operation brings a diploma (P251). Two players use the title \"Best Surgeon in the Universe\" (P522, P217) | |"),
("What isn't known from the sources: the full text of the notes and letters, and the words of the end credits.",
 "**The one note that can be read** (picture 012, enlarged; the word liver is blurred): \"Nigel, I've bought a lovely bit of liver for our tea tonight. Can you pick up some onions and gravy granules on your way back from work tonight. We'll eat at my house, I imagine you haven't cleaned your kitchen yet. Trisha\". An organ joke: the surgeon goes home to liver. A Russian review plays on the same onions (N291). On the same desk lies a video cassette labelled \"Nigel's Research\"; what is on it was not found.\n\nWhat isn't known from the sources: the text of the other notes and letters, the end of the story, and the words of the end credits."),
("players argue whether he is \"desperately trying his best or is a complete maniac\" (P750)","one player wonders whether he \"is either desperately trying his best or is a complete maniac\" (P750)"),
("| Friendly, practical, mocks Nigel's kitchen |","| Friendly, practical, cooks liver and onions, mocks Nigel's kitchen |"),
("| Cheerful patient, mad doctor | Guest act |","| The patient sleeps with open mouth and takes a sandwich (pictures 005, 010); the doctor is only your red-gloved hand | Guest act |"),
("| Dry understatement | Achievement texts such as \"It's Life Jim, But Not As We Know It\" (Steam, 2026-12-25) |",
 "| Dry understatement | Every won operation closes with \"Looks fine to me, I'm sure he'll live...\" (picture 040); the letter to Trump says \"Your heart has been replaced with one made of Stone. Good for you...\" (picture 056); achievement names such as \"It's Life Jim, But Not As We Know It\" (Steam, 2026-12-25) |"),
("| Note about a meal whose first word is hard to read in the picture and may be a pork dish (guess) | Any neutral meal |\n",""),
])
s=open(B+'05-story-and-characters.md',encoding='utf-8').read().rstrip('\n')
s+="\n\nLooked for and not found in the reviews, news, store text and pictures: gambling, dice and card games, paid random boxes, spells, astrology, loans with interest (\"A Small Loan From My Father\" is only the name of an achievement), pork, tobacco, revealing clothes. Whether Trisha is more than a friend is not told.\n"
open(B+'05-story-and-characters.md','w',encoding='utf-8',newline='\n').write(s)
ed('07-controls-and-interface.md',[
("Most players describe the left one as the start (P23, P126, P156, P909, P993), a few the right (P102, N448).","17 reviews describe the left one as the start (for example P23, P126, P156, P909, P993), three the right one (P102, P190, N448)."),
("on a French keyboard the row is A, Z, E, R (P210).","on a French keyboard the row is A, Z, E, R (P210). Players' own rows: A, S, D, F with space (P952); Shift, A, W, D with space (P789)."),
("| Middle finger up: hold the other keys | picture 014 |","| Middle finger up: hold the other keys | picture 014 |\n| Keep the hand at a height: press and let go of the left button quickly, again and again. It holds only roughly and tires the finger | N134 |"),
("| Tilt of the pad turns the hand: called more natural | P920, P922, N621 |","| Tilt of the pad turns the hand: called more natural; two hands (P928) | P920, P922, N621 |"),
("| Computer | Shows the controls in two moving pictures; plays the hint disks | N791, P490 |","| Computer | Shows the controls in two moving pictures, which come from a floppy disk in the slot: a button throws it out (P769). Plays the hint disks | N791, P490 |"),
("The Anniversary Edition made the menus larger, for touch, and clumsier for a mouse (P101).","The Anniversary Edition made the menus friendlier for touch and clumsier for a mouse, and brought a longer list of options (P101)."),
("although the store names Steam Cloud. See","although the store names Steam Cloud. Five reviews say that the cloud doesn't work (N318, N742, N971, P142, P1039), one that it does (P373). See"),
])
ed('09-what-players-disliked.md',[
("Hardly any before 2016 (N8 wishes for an Oculus Rift in 2013), 36 of","None of these before 2016, though one early review already names the Oculus Rift as something that might help (N8, 2013); 36 of"),
("two screens not handled, progress gone, no working cloud saves.","two screens not handled, progress gone, no working cloud saves. One player names a freeze after choosing an operation, about five times (P996). On a Mac it didn't start (N15), didn't fit the screen (N276) or didn't open with the add-on (P354); the Linux version was not kept up (N274)."),
("a million-dollar bill that hangs on screen settings.","a million-dollar bill that hangs on screen settings and luck (14 reviews name this one, see `02-content.md`)."),
("- **How often:** 21 of 995; 16 of 1,096.\n- **Why:** The most loyal","- **How often:** 21 of 995; 18 of 1,096.\n- **Why:** The most loyal"),
("| Playing together | 6 | 8 |","| Playing together | 6 | 9 |"),
("| Quieter or more varied music | 5 | 2 |","| Quieter or more varied music | 5 | 4 |"),
("## Why people stopped","### 22. Settings that fight back\n\n- **What exactly:** The list of settings is worked with the same clumsy hand, can't be opened during an operation, and some entries do little.\n- **How often:** 7 of 995 (N243, N430, N574, N731, N735, N876, N891); 2 of 1,096 (P101, P380).\n- **Why:** Those who need the settings most, with a slow computer or a wrong mouse speed, have the hardest time reaching them.\n- **Voices:** \"you cant change any of your options mid mission\" (N243). \"it took me a whole hour before I could move my mouse properly\" (P380)\n- **For a new game:** An ordinary list, open at any time; the joke hand stays out of it.\n\n## Why people stopped"),
("| 2019 to 2023 | 80 to 85% |","| 2019 to 2023 | 81 to 86% |"),
("| 79, 76, 74% |","| 80, 76, 74% |"),
])
ed('11-how-ours-could-be-better.md',[
("| Settings that only the clumsy hand can press | 09-12 |","| Settings that only the clumsy hand can press | 09-22 |"),
("| Settings | An ordinary list, reachable at any time, also during a job |","| Settings | An ordinary list, reachable at any time, also during a job (09-22) |"),
])
