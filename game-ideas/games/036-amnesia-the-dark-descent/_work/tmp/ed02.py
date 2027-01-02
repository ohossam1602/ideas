import pathlib,sys
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent")
def run(fn,reps):
    p=B/fn; t=p.read_text("utf-8")
    for x,y in reps:
        assert t.count(x)==1,(fn,t.count(x),x[:90])
        t=t.replace(x,y)
    p.write_text(t,"utf-8"); print(fn,len(t.split()))
S="A servant of the castle stands beside a round well and holds a body in both arms, his face with the hanging jaw and one big hand turned to us and plainly visible; one torch behind him, loose floor slabs, bones and blood (not for ours)"
L="The monster is busy with something and lit from behind: its outline is read first, the torn face only at the second look"
run("images/index.md",[
("A servant of the castle holds a body beside a round well, one torch behind him, loose floor slabs, bones and blood | The monster is busy with something, seen from behind and in little light: more frightening than an attack",S+" | "+L),
])
p=B/"images/index.md"; t=p.read_text("utf-8").rstrip("\n")
W="Alexander in the last room (upper part only, cut by us): a bald old man with a deeply lined face, white shining eyes, thin long hair at the back and grey-blue skin with the ribs showing floats with arms spread wide before a carved stone niche with two signs (not for ours)"
A="The great enemy is small, old and alone; the niche, the symmetry and the cold light give him his power, not his size"
t+="\n| 100-alexander-in-the-last-room.jpg | late | "+W+" | "+A+" | https://steamcommunity.com/sharedfiles/filedetails/?id=3847842022 |\n"
t+="\n**Not found among all saved pictures** (looked through again on 2027-01-02): the main menu, the journal with its lists of notes and mementos, a death screen, the Brute, the water monster in action, insects from a sanity event.\n"
p.write_text(t,"utf-8")
run("_work/keep.txt",[("A servant of the castle holds a body beside a round well, one torch behind him, loose floor slabs, bones and blood | The monster is busy with something, seen from behind and in little light: more frightening than an attack",S+" | "+L)])
p=B/"_work/keep.txt"; t=p.read_text("utf-8").rstrip("\n")
p.write_text(t+"\nc032 | late | alexander-in-the-last-room | "+W+" | "+A+"\n","utf-8")
run("00-overview.md",[
("| GameCritics 10/10, Game Informer 9.25, Destructoid 9, PC Gamer UK 88%, GameSpot 8.5, IGN 8.5, Eurogamer 8, Gamereactor 8, Joystiq 4/5, MeriStation 6 | | 2010-2011 |",
"| GameCritics | 10/10 (its own page; 100 at Metacritic) | January 2011 |\n| Game Informer | 9.25/10 (its own page) | 8 September 2010 |\n| Destructoid, PALGN | 9/10 each (Wikipedia) | 2010 |\n| PC Gamer UK | 88% (Wikipedia) | 2010 |\n| GameSpot, IGN | 8.5/10 each (Wikipedia) | 2010 |\n| Eurogamer; Gamereactor | 8/10 each (Wikipedia; its own page) | 2010 |\n| Joystiq | 4/5 (Wikipedia) | 2010 |\n| MeriStation (Spain) | 6/10, the lowest found (Wikipedia) | 7 September 2010 |"),
("- **It was made to be watched.** Reaction videos after 2010 made it famous without paid advertising (Frictional, Jan and Sep 2011).",
"- **It became famous by being watched.** Players filmed their own fright and put it on YouTube. The studio had not planned this, but wrote that these videos gave it a great deal of free publicity (Frictional, Jan and Sep 2011)."),
("| **Hard Mode** (28 September 2018, Xbox and PC) |","| **Hard Mode** (Xbox 28 September 2018 with the Collection, Windows 2 October, Linux and Mac 9 October; Steam news) |"),
("After the fourth hall comes the Inner Sanctum with one decision and four possible endings.","In the fourth hall the goal changes: a barrier closes the Inner Sanctum, and only an orb takes it down, so its six pieces have to be found and joined with tar. Then comes the Inner Sanctum with one decision and four possible endings."),
])
run("03-progression-and-economy.md",[
("counted by us (115 tinderboxes, 23 oil flasks and 7 barrels, 14 laudanum)","counted by us and counted again on 2027-01-02 (116 tinderboxes, 23 oil flasks and 7 barrels, 14 laudanum)"),
("cellar, refinery | 29 | 45","cellar, refinery | 30 | 45"),("Storage, Machine Room | 32 | 40","Storage, Machine Room | 33 | 40"),("Cells, Sanctum | 28 | 39","Cells, Sanctum | 27 | 39"),
("The route misses 36 of the 151, the number a player also gives for the achievement (P723). The totals per part come from the list's running count; two boxes in it have no stated place.","The route misses 35 of the 151, the number a player also gives for the achievement (P723). The totals per part come from the list's running count. It does not say where two of its boxes lie; they are in the chest of the Back Hall (guide G, and a player's own count under the Steam map guide)."),
("| a door is thrown in |","| a door bangs, nobody comes |"),
("It was removed during 2010, with level statistics and most items per map.","It was removed during 2010. Grip lists what else went in the same clean-up: the bar that showed how much of a level was done, and many of the things that lay about in each map (The Escapist, 2011)."),
("| missable | the tinderboxes of the first Nave visit cannot be taken later (GamePretty) |","| missable | what was not taken on the first visit to the Nave (11 tinderboxes) and the Chancel (3) cannot be taken later: these maps are replaced by broken ones (GamePretty) |"),
])
