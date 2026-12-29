exec(open('_work/tmp/r2w/ed.py').read())
f=F('04-art-and-look.md')
f.r('"one of the coziest places" (TallyMan Gaming)','"one of the coziest places I have encountered." (TallyMan Gaming)')
f.r('look: 07, "What is on the screen".','look: 07, table of the things on the screen.')
f.save()
f=F('06-sound-and-music.md')
f.r(' P147 finds the first one tense and strange.','')
f.r('- **Chases.** The composer','- **Chases.** P147 finds the first one tense and strange. The composer')
f.save()

f=F('00-overview.md')
f.r('It left PlayStation Plus in July 2023 and came back as a monthly game in November 2025 (Wikipedia, VGC). Boxed versions exist for PS4, PS5, Xbox and both Switch consoles. The soundtrack is the one add-on on Steam (number 2086160): 70 pieces by Yann van der Cruyssen (SteamDB). No add-on with new play has come out.','The soundtrack is the one add-on on Steam (number 2086160, SteamDB); no add-on with new play has come out. Subscriptions, boxed versions and prices: 03.')
f.r("- **Not for ours, with a replacement in 02:** the mahjong table, the bars and the drink that wakes or bribes robots, the stick a robot on the kerb holds like a cigar (guess, `057-two-robots-on-the-kerb.jpg`).","- **Not for ours:** four things (a board game, bars, a drink, smoke); list and replacements in 02.")
f.save()

f=F('01-gameplay.md')
f.r("run in swarms, leap and cling. While they cling","run in swarms, leap and cling, and follow even where they cannot reach the cat (Gamer Guides). While they cling")
f.r("**What stops them.** Height, water (they cannot swim: TV Tropes), fences and light.","**What stops them.** Height, holes and water (they cannot swim: TV Tropes), fences and light.")
f.r("in chapter 7 a runaway cart rolls over some, and with the Defluxor they burst.","a barrel rolled into them crushes them, in chapter 7 a runaway cart rolls over some, and with the Defluxor they burst. Holes, water and barrel do not spoil the award \"Pacifist\" (Gamer Guides).")
f.cut("**The four chases.** (1)","## 7. The Defluxor","**The four chases** and the other places where they wait: 02, \"Where the danger is\".\n\n")
f.r("- **In the first hall of the prison** being seen does no harm (PowerPyx): the story needs the cat to run.\n- **Checkpoints.** In the factory there are two, the second at the way out (P741).\n","- Places and checkpoints: 02, \"Where the danger is\".\n")
f.r("Later only the chapter menu leads back; it starts the chapter anew and keeps what was collected.","The only way back is the chapter menu (07, Saving).")
f.r("The mahjong table (jump on it, the robots throw up their hands) and the bar scenes are described in 02 with clean replacements.","See 02, last section.")
f.save()

f=F('02-content.md')
f.r("| Kinds of enemies | 2: Zurks and Sentinels | 01, points 6 and 8 |","| Kinds of enemies | 2: Zurks and Sentinels | places below, rules in 01, points 6 and 8 |")
f.r("The look of chapters 3, 5, 9 and 12 is told from texts; we have no picture that surely shows them, except the cat beside B-12 in chapter 12 (`015-cat-lying-beside-broken-b12.jpg`).","The look of each place in detail, and which of them we know from pictures: 04.")
f.r("### The Slums, place by place","""### Where the danger is

| Chapter | Enemies | What one has to know |
|---|---|---|
| 2 Dead City | Zurks, first chase | About one minute down an alley. The award for coming through untouched is among the worst hated (09, point 15) |
| 5 Rooftops | Zurks in three rooms and on the roof | To be lured and shut in; at the end run in circles until the lift comes |
| 7 Dead End | Zurks, second chase; later around Doc's house | Down a drain with a way left, middle and right, ending on a cart. It is the one that fails with mouse and keyboard (09, point 10). PowerPyx finds it easier than the first, many players the other way round |
| 8 The Sewers | Eggs, eyes, swarms; last chase | The last flight has B-12 asleep in the bag. After it no Zurk comes again |
| 10 Midtown | Sentinels in the factory, then in the Residence; Peacemakers at the gates | Nothing hunts in the streets. The factory has two checkpoints, the second at the way out (P741) |
| 11 Jail | Sentinels, up to two at a time; truck chase | In the first hall being seen does no harm (PowerPyx): the story needs the cat to run |

### The Slums, place by place""")
f.r("| 8 | Slums: plant in a toilet bowl, upstairs at Elliot's | Probably how people bred plants that grow without sun (guess) |","| 8 | Slums: plant in a toilet bowl, upstairs at Elliot's | People found ways \"to survive underground, like developing plants that can survive without sunlight.\" (TallyMan Gaming; that it belongs to this thing is our guess) |")
f.r("| In Stray | Replacement for our game |\n|---|---|","The robots cannot drink, but the rooms are bars and one of them sleeps off its evening (named in N80, N921, P81, P911).\n\n| In Stray | Replacement for our game |\n|---|---|")
f.r("a dance hall where a musician needs a new record |","a dance hall with juice where a musician needs a new record. What players love in these rooms is the musician, the lamp and the sleeping place, and all three move with ease |")
f.save()

f=F('03-progression-and-economy.md')
f.r("| Players | 4 to 6 h | 7 to 10 h | 10 to 12 h (09, point 2) |","| Players' reviews | 4 to 6 h | 7 to 10 h | 10 to 12 h |")
f.r("| Music | Soundtrack on Steam (70 pieces) and vinyl in May 2023 | SteamDB, Wikipedia |","| Music | Soundtrack on Steam (70 pieces, see 06) and vinyl in May 2023 | SteamDB, Wikipedia |")
f.r("| Film rights | Animated film announced in 2023 | PC Gamer |","| Film rights | An animated film, see 00 | PC Gamer |")
i=f.t.index("## What it means for our game"); f.t=f.t[:i]+"""## What it means for our game

One thing that 11 does not say: keep the four-can economy. A currency with exactly as many coins as wares needs no balancing and no grind. But show how many there are. Price, finds, saving, a skill that grows and an open city after the end: 11, numbers 22, 14, 16, 2 and 10.
"""
f.save()

f=F('05-story-and-characters.md')
f.r("\n4. If the first scene asks a question, the last one must answer it (09, point 16).\n5. Put the facts that everybody needs on the main road.\n","\n\nOn the ending and on hidden facts: 09, points 16 and 1.\n")
f.save()

f=F('07-controls-and-interface.md')
f.r("| Stands in the room beside the head.","| Stands in the room beside the head, a little tilted and glowing, as if B-12 projected it.")
f.r("1. **Mouse and keyboard in chases.** The view leads by itself, and in \"Dead End\" the mouse stops steering for some (15 N reviews; 09, point 10). The game itself advises a pad at the start (P631).","1. **Mouse and keyboard in chases** (09, points 10 and 12).")
i=f.t.index("## For our game"); f.t=f.t[:i]+"""## For our game

Beside what 11 says (numbers 7, 8, 16, 17, 23):

- Ask at the first start: *mouse or pad?*, and set camera and signs from the answer.
- Every hold and every hammering as a switch from the first day.
- A second sign besides colour for danger.
"""
f.save()

f=F('11-how-ours-could-be-better.md')
f.r("Nobody needs to know there was a second. (answers 09-8)","""Nobody needs to know there was a second.
Example: a baker's store behind a locked hatch, the baker asleep on a sack beside it, the key on a string round their neck. *Plain:* push the tin tray off the shelf; the baker wakes, scolds, opens the hatch to see what fell, and one slips in. *Clever:* the oven is still warm; close its flap with the tail, and the smell of burning bread brings the baker to open hatch and shutters wide. Both lead on, but only now is there a warm window sill over the canal to sleep on, with the baker humming below. (answers 09-8)""")
f.save()
