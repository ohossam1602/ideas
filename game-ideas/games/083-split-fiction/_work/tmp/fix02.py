import sys
p='/home/user/gmwork/games/083-split-fiction/02-content.md'
s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: print('!!',c,a[:90]); return
    s=s.replace(a,b)
r("whose tracks 02 to 33 run in the order of the story (Steam news, 2025-04-11)","whose tracks 02 to 33 follow the chapters in the order of the story (Steam news, 2025-04-11; inside a chapter this is not proven, see chapters 4 and 8)")
r("The order of the levels inside a chapter is given as far as the soundtrack list, the search titles and players show it. Where it is not proven, this is said.","The order of the levels inside a chapter is given as far as the soundtrack list, the search titles and players show it. Where it is not proven, this is said. The names come from two sets of guide pages (sportskeeda.com and deltiasgaming.com, titles only); for chapters 1 to 3 the second set was not found level by level, so a short level may still be missing there.")
r("| red gun, later jetpack | blue gun, later jetpack |","| red gun; later grenades and jetpack | blue gun; later grenades and jetpack |")
# ch2
r("one drives, one helps (N113) | first vehicle","one drives (N113); what the other does: not found | first vehicle")
r('N13° also tells of a "data scene" in which the two are bound to each other as in the game Chained Together (P912° names it too); the level is not known.','N13° also tells of a "data scene" (translated) at the end of the wall runs, which plays like the game Chained Together, where the figures hang on one chain (P912° names that game too); the level is not known.')
r("here and in later chapters (P497, N802°)","here and in later chapters (P497, N802°, P214, P278)")
# ch3
r("Zoe: a small flying fairy and a walking tree that can pull and grow plants (N10°, P64°).","Zoe: a small flying fairy and a walking tree that can pull and grow plants (N10°, P64°). The shapes also work as one weapon: Mio as a fish lifts a thing out of the water, Zoe holds it and shoots it off, at enemies or at something that must break (P355°).")
r("probably the ride on a big insect (\"riding an ant\", N672°, translated) that made a player sick who otherwise never gets sick (the place is a guess);","probably the ride on a big insect (\"riding an ant\", N672°, translated), which made a player sick who otherwise doesn't get sick in 3D games (that it is this level is a guess);")
# ch4
r("""The order of the levels below is not proven: in the track list Infiltration (13) stands before Toxic Shift (14). Three more levels are known by name only, from titles of guide pages: The Dropship, Gun Upgrade (probably the grenade launcher: guess) and Soaring Desperados (probably the jetpacks: guess).""","""The order of the levels below is not proven: in the track list Infiltration (13) stands before Toxic Shift (14), while the guides seem to begin with the poisoned ground.""")
r("| Run & Gun | side view,","| The Dropship; Gun Upgrade; Soaring Desperados; System Fail Safe Mode | four more levels, known only from titles of guide pages; their place in the order: not found. Probably Gun Upgrade brings the grenade launcher (N214) and Soaring Desperados the jetpacks (N537, N10°): guess from the names | not told for these names. From the science-fiction chapters, level not named: one stands on a jump pad, the other fires a cannon, and so the first gets up high (P355°) | grenades, flying | none |\n| Run & Gun | side view,")
# ch5
r("Level (order only partly proven; the track list and the numbers of the guide pages put Might of Dragons before Into the Storm and Megalith's Wrath last)","Level (order only partly proven; for the end see below)")
might="| Might of Dragons | both on their dragons against the evil dragon who destroys the land (N537); both swing a big sword from the saddle (Mio: P68°; Zoe: Steam news 2025-02-13) | section 5 | 047 |\n"
r(might,"")
r("| Into the Storm | long flight (one player counts seven minutes, N67) | dodge | 047 |\n","| Might of Dragons | both on their grown dragons (name); both swing a big sword from the saddle (Mio: P68°; Zoe: Steam news 2025-02-13; that it is here and not in the last fight is a guess) | section 5 | none |\n| Into the Storm | long flight (one player counts at most seven minutes, N67) | dodge | 047 |\n")
r("| Megalith's Wrath | boss, a giant of stone (name); probably the dark beast with violet crystals in picture 046 | section 5 | 046 |","| Megalith's Wrath | the last boss, a giant of stone (name); probably the dark beast with violet crystals in picture 046. The black dragon of picture 047 has the same crystals at the jaw, so both may be one and the same: the \"big scary 'evil' dragon\" that destroys the land (N537): guess | section 5; at the end \"a giant midair dragon battle\" (N53; that it is this fight is a guess) | 046, 047 |")
r("**What players say.** The most loved creatures and the most criticised difference:","**Order of the end:** the track list has 20 Might of Dragons, 21 Megalith's Wrath; the page numbers of the guides at deltiasgaming.com run the same way: Might of Dragons, Into the Storm, Megalith's Wrath.\n\n**What players say.** The most loved creatures and the most criticised difference:")
# ch6
r("a boat, a parachute, it hacks doors and guns and lights up hidden lasers (N735, N611°, P473°)","a boat, a parachute, a drone that lights up hidden lasers, and it hacks doors and guns (N735, N611°, P473°)")
r("| Prison Courtyard | arrival; guards;","| Prison Ship | known only from the title of a guide page; perhaps the arrival (guess) | details not found | none |\n| Prison Courtyard | guards;")
r("| Pinball | one player is the ball,","| Handy Drones | known only from the title of a guide page; perhaps the place where Mio's ball becomes a drone and lights up hidden lasers for Zoe (P473°; N6° also speaks of a \"drone ball\", translated): guess | one lights, one goes (guess) | none |\n| Pinball Lock | one player is the ball,")
# ch7
r("at last a shot of light into its heart (N314°)","where Zoe falls, hurt, and Mio runs to her in warm white light (P71°); at last Zoe shoots an arrow of light into its heart (N314°) while Mio calls \"Let go!\" (P68°)")
# ch8
i=s.index("**What is new.** The machine breaks down."); j=s.index("**What players say.** By far the most praised part")
new='''**What is new.** The machine breaks down, and the dividing line itself becomes the toy. The same place now has two forms, one in science fiction, one in fantasy, and a thing done in one changes the other (N10°, P71°).

**The steps** follow N558, the only review that tells them in order. Which level holds which step is our guess from the names; the names come from titles of guide pages and the track list (30 System Failure, 31 Worlds Apart, 32 Cross Section, 33 Final Showdown).

| Step | What happens | Rule | Level (guess) | Picture |
|---|---|---|---|---|
| 1 | The line becomes "a crossable divide between two different worlds"; things are thrown at the pair so that they must change sides (N558; P964° too). A war ship crosses the line and becomes a dragon (P504°, P529°) | the line is a door | A Warm Greeting (music: System Failure) | none |
| 2 | The line moves, tilts and turns (P529°, P473°); now the two have to move it on purpose to get out of danger (N558) | the line is a tool | Cross-Section | none |
| 3 | Rader parts the two again; for a while each only walks alone through quiet, empty streets, so that the meeting afterwards counts double (P647°) | the line is a wall | Split Up | none |
| 4 | Each stays in a world of her own, and the two worlds "mainly mirror each other": plants here, machines there, so that one player moves a barrier for both (N558). A plain post in science fiction is a springy mushroom in fantasy; empty space here is water to swim in there (P71°); one pushes a container in her world so that the other can step on the mushroom in hers (P504°) | each sees what the other needs | Worlds Apart | none |
| not known where | two views of one place at once, one along and one across (P964°) | attention | A New Perspective | none |
| not known where | four pictures turn around each other: a pond of biting fish, a pond with lily leaves, a grinder, space ships (N844°); rain drops that are each a door (P967°) | attention | no name | none |
| 5 | Rader enters the machine himself (P932°, P752°). The two move each other's world from outside the picture (P932°); he fights in many stages (section 5) | everything learned about the line | Face-to-Face, Outside the Box, Fight a God, Final Showdown | none |
| Epilogue | they walk out; later Zoe gives Mio the printed book at the grave of Mio's father (P496°) | | | 019, 024, 042 |

The track list sets Worlds Apart before Cross Section, so steps 2 and 4 may also carry the names the other way round.

'''
s=s[:i]+new+s[j:]
# side stories
r("a train robbery (N53, P56°) | together |","a train robbery (N53, P56°); the boss is probably \"The Conductor\" (track 38 Train Conductor and the title of a guide page; the place is a guess) | together |")
r("at last it is shot with a huge cannon until it falls in on itself, and the two drop into the black hole (N73, N527°, P511°, P158, P68°)","at last it is shot with a huge cannon until it falls in on itself (N527°, who says that this is to save the whole planet system), and the two drop into the black hole (N73, P511°, P158, P68°)")
r("in chapter 3, three side stories close together in the Dragon Realm (P71°). The makers","in chapter 3; three side stories close together in the Dragon Realm (P71°). The makers")
r("The others follow from the rule (opposite genre, three in each)","The others follow from the rule (from the other author, three in each)")
r("P752°, N305°) | |\n| Hydra","P752°, N305°) | in the column before |\n| Hydra")
r("light arrow into the heart; Zoe's sister says she must forgive herself | N442, N314° |","at the end Zoe's arrow of light into the heart, while Mio calls \"Let go!\"; then Zoe's sister says that it wasn't her fault and that she must forgive herself | N442, N314°, N686, P68° |")
r("he must be beaten three times (N902, N545°), in five","he must be beaten three times (N902, N545°, N314°), in five")
r("copies things from their stories (N902, P68°). Three weapons","copies things from their stories, calling himself a god: \"See your maker!\" (N902, P68°). One attack changes the ground, so that one hardly sees where one stands (P956). Three weapons")
r("say two players (N84°, N902) | |","say two players (N84°, N902) | in the column before |")
r("| Megalith, evil dragon | 5 | melt with acid, ram by rolling; air battle at the end | N214, N53 |","| Megalith, the evil dragon (perhaps one and the same: guess) | 5 | a block is melted with acid, then rolled against a boss of this chapter; air battle (which boss: not named) | N214, N53 |")
r("| Pinball boss, the Prisoner | 6 |","| The Conductor | 3, probably in Train Heist (guess) | details not found | track 38; search title |\n| Giant crab, duck, demon | probably in the Notebook, where the writer changes his mind (guess) | details not found | search title |\n| Pinball boss, the Prisoner | 6 |")
r("if both are dead one starts at the last mark of the life bar (N844°, P495°).","if both are dead one starts at the last mark of the life bar (N844°, P495°; not with Rader, see below).")
r("an elephant that looks like Cutie from It Takes Two (P204°, P362°)","an elephant in the city that looks like Cutie from It Takes Two (P204°, who ties an achievement to it, and P362°)")
r("one of them is probably the cake (P230°)","one says in sense \"the cake is not a lie\" (P230°, translated)")
r("Sailor Moon, the three little pigs (P44°,","Sailor Moon (Zoe dresses in a scene like a \"magical girl\", translated, and comes out in comfortable clothes, P77°), the three little pigs (P44°,")
r("Exact order of all levels in chapters 4, 5 and 6, the content of Freedom Fighters, The Dropship, Soaring Desperados, Lord Evergreen, Craft Temple, Treasure Temple and Dragon Souls,","Exact order of all levels in chapters 4, 5, 6 and 8, the content of Freedom Fighters, Lord Evergreen, The Dropship, Gun Upgrade, Soaring Desperados, System Fail Safe Mode, Craft Temple, Treasure Temple, Dragon Souls, Prison Ship, Handy Drones and Face-to-Face,")
open(p,'w',encoding='utf8').write(s)
