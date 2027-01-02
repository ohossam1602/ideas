import sys,io
def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        c=t.count(a)
        if c!=1: print('!!',f,c,a[:80]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t); print(f,'ok')
ed('01-gameplay.md',[
("older rules are named where they matter.\n","older rules are named where they matter. Numbers such as N22 or P438 are single Steam reviews (N = not recommended, P = recommended).\n"),
("In January 2015 more helper forces and flashing lights were added to the climbing hall because so many people got stuck there (patch 1.2.13414).",
 "In January 2015 more helper forces and flashing lights were added to the climbing hall of the World of Kelp (patch 1.2.13414). The patch note gives no reason; that too many players got stuck there is our guess. One App Store review fits it: it blames \"the kelp grow and the jungle gym\" for a first run of six hours."),
("simple: pressing one button again and again pushes him forward (Stevivor, players); steering with the stick is our guess |",
 "simple on purpose: the makers wanted his controls in the water \"as simple as possible\" (post-mortem, part 3). Pressing one button again and again pushes him forward (Stevivor, players). One can lose here: a player who knew the level still \"couldn't find the pattern to flee from it on my first try\" (P781). Whether the stick steers him was not found (pages and reviews searched) |"),
("""It is set in the options and decides how fast people become suspicious (Wikipedia). On **Easy** watchers hardly see you: two trophy guides say you can simply walk or run past everyone. One critic found that too much: "Removing all challenge feels like overkill." (Kotaku). There was nothing between the annoying parts and no challenge at all. The names of all steps were not found in the pages we could open.""",
"""It is set in the options and decides how fast people become suspicious (Wikipedia). There are at least three steps. One player names Easy, Medium and Hard (P438, 46 hours played); the middle one is called "normal" by Kotaku and by another player (P674). How the menu itself words them was not found.

| Step | What it does | Source |
|---|---|---|
| Easy | The bar does not fill at all, apart from the cases that end the try at once (the chef and his knives). A shop can be wrecked and a naked octopus can walk among sailors without anybody minding. Biologists can be passed at a walk or a run | TV Tropes ("lowest difficulty level"); two trophy guides; Cheat Code Central |
| Medium, also called normal | The bar fills as described above; for one player "a good amount of challenge that won't get you ripping your hair out" | P438 |
| Hard | People catch on faster, so that a mess can end the try. For the same player "tedious and boring"; an Italian player on the contrary advises the highest step, because it gives some challenge | Wikipedia; P438, N188 |

How many seconds or points lie between the steps was not found. Our sources describe them only through suspicion; one Chinese player found even the climb in the World of Kelp really easy on Easy (P464), another still lost the last fight easily there (P389).

**What players think of Easy:** it is a way out when patience ends, but it takes the game's tension away: "Removing all challenge feels like overkill." (Kotaku); P438 says much the same. A third player learned of it only afterwards and was glad, because the challenge made it "much more interesting" (P585)."""),
("With four players each has one of the four limbs, the left arm included; other pairs share left side and right side (Steam reviews).",
 "With four players each has one of the four limbs, the left arm included (P299). Two players can also split the body down the middle: one works the left arm and left leg, the other the right arm and right leg (P471, P514)."),
("- Weak point: with two players one walks and the other has only the arm and waits; one player asked for more ways to share.",
 "- Weak point: in the usual split for two, one walks and the other has only the arm and waits. One player asks for a split into both arms and both legs (P674); three others report that one can choose who works which limb (P66, P622, P698), so that player may have missed the setting (our reading)."),
])
ed('02-content.md',[
("- **Orders:** win seven prizes and carry each to Scarlet;",
 "- **Layout:** one open hall. Air hockey stands in the middle, Chop Blocker to its left, the two lanes of Dolphin Dunks and a corner marked \"PRIZES\" to its right; at the back Scarlet waits by a bench, with the lever machine (Mighty River-Serpent) beside her and glass walls behind (`037-air-hockey-against-matt.jpg`). Pump It Up! is next to Scarlet, and Reel the Eels stands beside the Fish Toss, so that one can climb from one onto the other (walkthrough). Where the claw machine, Fruit Blaster and Drip Dropper stand was not found.\n- **Orders:** win seven prizes and carry each to Scarlet;"),
("- **Orders:** stay near Stacy, who is afraid;",
 "- **Layout:** one way through (walkthrough; Steam guide): a lift down to the dark hall with the swivelling lamp and the poster; the dance floor; stairs down to corridors with a side passage of jellyfish and the biologist with the torch; an escalator up behind him; an unlit hall with the dark statue and the maintenance room; two escalators against one's direction to the exit.\n- **Orders:** stay near Stacy, who is afraid;"),
("- **Orders:** seven stations with Tommy, section 6.",
 "- **Layout:** four parts one behind the other, each left by stairs for adults or a tunnel slide for children (walkthrough; TV Tropes): the entrance with the globe; a hall with Tilt-A-Quiz, Sun Wheel, growing kelp and spores; the otter room; the climbing hall, which leads up to Tommy and ends in a long slide out.\n- **Orders:** seven stations with Tommy, section 6."),
("- **Order:** swim away from the shark with one button until it is over.",
 "- **Layout:** no rooms and no side ways: he swims in the round tank, and the halls the player has just walked through are seen through its windows.\n- **Order:** swim away from the shark with one button until it is over. One can lose: a picture for the loss was added on 12 March 2014 (patch note)."),
("others dislike the single button: one complains of \"an entire level dedicated to slowly pushing\" one button \"repeatedly to escape a shark\" (Steam, Feb 2014).",
 "others dislike the single button: one complains of \"an entire level dedicated to slowly pushing\" one button \"repeatedly to escape a shark\" (Steam, Feb 2014). See `09`, point 13."),
("- **Orders (version since 12 March 2014):** find the gift shop key,",
 "- **Layout (walkthrough):** storeroom, corridor, gift shop with a locked gate; the front hall with trolley, ticket booth and crate; ladies' room; air vent; break room; air vent above the fridge; men's room; turnstile; the round hall about the shark tank with two ways up, on the left past the Amazon Arcade, on the right past the World of Kelp; at the top the cafeteria with its tray return.\n- **Orders (version since 12 March 2014):** find the gift shop key,"),
("- **Orders:** run over the tables;",
 "- **Layout (walkthrough and pictures):** one big burning hall on two levels: long tables as a path below, with a gap; rafters above, leading to Stacy and the fire alarm; then the far side with fish fountains, columns and a back table, where the chef stands.\n- **Orders:** run over the tables;"),
("The exact order of tasks was not found in text form (looked at Gamer Walkthroughs, Cheat Code Central, PlayStation LifeStyle, PC Gamer news, makers' blog).",
 "The exact order of tasks was not found in text form (looked at Gamer Walkthroughs, Cheat Code Central, PlayStation LifeStyle, PC Gamer news, makers' blog, and at all reviews that name the Shorts)."),
("| Dolphin Dunks | score six | hold the ball,",
 "| Dolphin Dunks | put the ball through the hoop again and again; how often was not found (the sign on the machine begins \"BASKET THE\", the rest is hidden in our picture) | hold the ball,"),
("| | Shark Attack Tie | in the sweets machine below the entrance |",
 "| | Shark Attack Tie | in the sweets machine below the entrance; pressing \"C\" on it brings the tie forward (Steam guide) |"),
("| | Coral Tie | staff locker room, third locker from the end on the left |",
 "| | Coral Tie | staff locker room, third locker from the end on the left. **Only in the story:** in Free Play the door stays shut (Steam guide) |"),
("| Silent but Dadly | White Tie | middle toilet of the ladies' room, pull with the plunger |",
 "| Silent but Dadly | White Tie (walkthrough) or Pi Tie (Steam guide) | the sources differ: White Tie in the middle toilet of the ladies' room, pulled out with the plunger; or Pi Tie under a toy snake in the gift shop. Which one today's game has was not found |"),
("| Secret level | Zebra Stripes, El Tigre, Pie Tie | names from the game's tie list (`101-menu-ties-list.jpg`) |",
 "| Secret level | Zebra Stripes, El Tigre, Pie Tie | all three at the exit (Steam guide); names from the game's tie list (`101-menu-ties-list.jpg`). Only in the story |"),
("| Au Naturel | story, after the shark | 9 |",
 "| Au Naturel | story, after the shark (PS4 guide; the Steam guide puts it already after the ship) | 9 |"),
("| Poor Workplace Etiquette | set off the alarm in all three ways | 10 |",
 "| Poor Workplace Etiquette | set off the alarm with all three kitchen things: stove, microwave, counter-top grill (trophy guides; breaking the fish tank also rings it, but does not count here) | 10 |"),
("\"The fishslap is the ultimate insult.\" (hit somebody with a fish; a player names the chef and a cod)",
 "\"The fishslap is the ultimate insult.\" Hit the chef with one of the fish at the front of the ship before talking to him (Steam guide)"),
("| Nothing | chapters 8, 9, 11 | everybody recognises an octopus |",
 "| Nothing | start of chapter 8, all of 9 and 11, and chapter 10 whenever no disguise is worn (`070-cut-outs-as-cover.jpg`) | everybody recognises an octopus |"),
("| Story | 11 chapters, difficulty can be chosen; on Easy one can walk past watchers almost unseen (trophy guides) |",
 "| Story | 11 chapters; at least three steps of difficulty (Easy, Medium or normal, Hard); on Easy the bar does not fill except in the cases that end the try at once (TV Tropes). See `01`, section 4 |"),
("| Free Play | every chapter from every save point, best time against the makers' time |",
 "| Free Play | every chapter from every save point, best time against the makers' time. Not reachable here: the secret level and the staff locker room with the Coral Tie |"),
("Free Play appears in the main menu after the story (trophy guide).",
 "Free Play stands in the main menu (trophy guide); for when it opens see `03`, section 2."),
])
ed('03-progression-and-economy.md',[
("| Free Play | after the end of the story (Cheat Code Central).",
 "| Free Play | after the end of the story (Cheat Code Central; reviews P106, P506); a PS4 guide says that each level opens here as soon as it has been completed."),
("Nothing can be missed for ever; all ties and achievements can be fetched later in Free Play (trophy guides).",
 """**What can only be had in the story.** Four of the 39 ties: the three of the secret level, which opens only in a story game (Cheat Code Central), and the Coral Tie in the staff locker room, whose door "will not open in free play" (Steam guide "All Octodad Achievements & Ties"). The achievement for all ties therefore needs a story game too. The three achievements for a whole run (finish it, finish it without losing, lose more than 100 times) belong to the story by their nature.

**What can be fetched later.** The other ties, either in Free Play or in the Shorts, and the single tasks: both PS4 guides say that a missed trophy can be earned in Free Play. None of the 20 PS4 trophies is for ties, so those guides say nothing about the four. Whoever missed one of the four starts a new story; ties once found are remembered (since October 2014 they stand as "ghost ties" in a level that is played again)."""),
("| ties are optional and always possible to fetch later |",
 "| ties are optional (only the very first hangs in the way), and 35 of the 39 can be fetched without a new story game |"),
("| Easy mode for people who only want the story | Easy takes away everything, normal is too hard at the end |",
 "| three steps of difficulty, with Easy for people who only want the story | Easy takes the challenge away (Kotaku, P438), Hard is \"tedious and boring\" (P438), and on the step between them the last third is a jump (section 4) |"),
])
