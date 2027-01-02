# Bendy and the Ink Machine: gameplay

Sources: "wiki" is bendy.wiki.gg (numbers there come from the game's code), "Steam news" are the patch notes. Review numbers (N = negative, P = positive) refer to our own reading in `_work/reviews`. All read 2026-12-25.

## What the player does

You are Henry, seen only through his eyes. You walk, look, press one "use" button, swing one weapon. There is no inventory screen, no skill tree, no map, no crafting menu, no dialogue choice. Five activities fill the game:

1. **Search rooms** for shining or lit objects and switches.
2. **Listen** to tapes and read wall writing. Some tapes hide the next hint.
3. **Solve small puzzles** (order of sounds, valves, levers, moving a crate).
4. **Fight** slow ink creatures with one melee weapon.
5. **Run and hide** from the few enemies that cannot be beaten.

## Goals, winning, losing

- The current task slides in as a yellow paper note at the lower left (picture `081-objective-note.jpg`) and can be read again in the pause menu (GameCritics, 2018; review P1051).
- A chapter is won when its last scene plays. The game is won when Henry puts the film reel "The End" into a projector (chapter 5).
- **You cannot lose for good.** At zero health the picture sinks into ink; Henry walks or swims through a black tunnel towards a light and climbs out at the nearest Bendy statue. Finished tasks stay finished; only the walk back is lost (GamingTrend 2018; TV Tropes; reviews N434, N800). Players name this as one of the reasons why the fear fades (N284, N534; see 09-3).
- Real loss comes only from quitting: in the first versions leaving a chapter threw you back to its start, even after saving (TV Tropes), and in November 2018 a critic on PS4 and a player on PC still met the same (GamingTrend; P159). Today you can go on from the middle of a chapter (Steam achievement guide), if the save does not break (see 09-1).

## Rules and numbers

| System | Rule | Source |
|---|---|---|
| Health | 6 points, never shown as a number or bar | wiki |
| Healing | Comes back after a while without being hit; soup cans heal; resting in a hiding box heals | wiki, Wikipedia |
| Death by the Ink Demon | 100 damage, always deadly | wiki |
| Coming back | At the nearest Bendy statue. Before chapter 3 came out it was an ink circle on the floor, and at first there was nothing at all | wiki, TV Tropes |
| Saving | Automatic at chapter points, plus by hand at a time clock (punch clock). Six clocks in the whole game | wiki |
| Sprint | Yes, "seems to be infinite" (N1097), but slow; not possible sideways or backwards (review N846). Toggle for it since version 1.5.1 | Steam news 2024 |
| Jump | Yes, small, hardly ever needed (one player: only for fun) | review P980 |
| Crouch, lean, block, dodge | None | reviews N485, N560, P1058 |
| Carrying | One weapon at a time; quest parts are simply counted | wiki |
| Light | A flashlight in two scenes (chapters 3 and 4), taken away afterwards | wiki |
| Money, points, levels | None | |
| Difficulty choice | None. The programmer's rule: "If it's hard for me, then it's too hard" (Gamereactor interview, 8 Dec 2018) | |
| Multiplayer | None | Steam store |

## Weapons

| Weapon | Damage | Where | Remarks |
|---|---|---|---|
| Axe | 3 | Chapters 1, 2; again in 4 (Bertrum) and 5 | Also cuts boards. Breaks or is taken by the story each time |
| Gent pipe | 1 | Chapters 3, 4, 5 | Bent pipe, the standard weapon of the second half |
| Pipe wrench | 2 | Chapter 3, gear errand | Handed back after the errand |
| Syringe | 1 | Chapter 3, thick ink errand | Must hit a fleeing creature; range made longer in version 2.1.0 |
| Plunger | 1 | Chapter 3, valve errand; in chapter 4 the Ink Maker can turn out plungers for the last boss | Joke weapon with its own achievement; for chapter 4 you must first find a hidden dial (Steam achievement guide) |
| Tommy gun | 2 per bullet | Chapter 3, secret | Only gun; needs the Demon path, no death and a special toy set in the machine |
| Empty soup can | 1 | Chapter 4 | Thrown; also lures enemies |
| Scythe | 10 | Chapter 5, hidden, in an Administration room on a heap of rocks beside a damaged wall | Only if the hidden visions of chapters 2, 3 and 4 were all set off; with it you kill the Sammy Searcher, and that brings the fourth vision (wiki, "Scythe", "Internecion") |

After each swing there was a dead time of 0.2 to 0.5 seconds in which further presses were lost, as one player estimated in April 2022 (review N510, translated); since version 2.1.0 (Aug 2026) holding the button keeps attacking, so the lost presses matter less. The small ring in the middle of the screen must lie on the body of the enemy, otherwise the swing goes through him. The good method is always the same: wait, step back, hit when he has finished his swing, circle round him (reviews P1051, N243).

## Hiding

A **Little Miracle Station** is an old soup machine with a door, a seat and a slot to look out. Press "use" to step in; you see only a narrow strip of the room. Enemies stop, look about and leave, even if they saw you step in (GameCritics; VGChartz 2025; reviews N648, N800). Exceptions (wiki): Searcher Minibosses wait outside; in chapter 4 the Projectionist stands in front of the box and is about to open it when the Ink Demon tears his head off; most boxes of chapters 4 and 5 are only scenery. The lift in chapter 3 is safe as well.

## The Ink Demon

He is the threat over the whole game, but he plays by different rules in every chapter.

| Chapter | What he does | What you do |
|---|---|---|
| 1 | One fixed scare behind a boarded door | Run to the exit, fall |
| 2 | Kills Sammy behind a door, then rises from a pool and chases you | Run a fixed maze: right, left, right, left, left, right; shut the door |
| 3 | Roams. Appears near you about every three minutes, sooner if you sprint a lot or break certain cutouts (wiki; one player who ran and jumped all the time found that it made no difference, P236, translated). Faster than your sprint. Warning signs: heartbeat, whispers, ink veins creeping over walls and floor | Walk instead of run, hide in a box or the lift, wait until the ink fades |
| 4 | Passes in scripted scenes; kills the Projectionist while you hide | Watch |
| 5 | Turns into the beast; cannot be hurt | Lead him into four ink pipes, then start the last film |

His ink aura also kills common enemies, so he can clear a fight for you (wiki). In version 2.1.0 he was made to appear **more** often in chapter 3, and he no longer catches you while you step into a box.

## Enemies: what they notice and how they act

Health and damage are points; Henry has 6. The number of axe hits follows from damage 3.

| Enemy | Health | Damage | Behaviour | How to beat |
|---|---|---|---|---|
| Searcher | 2 | 1 | Upper body of ink, crawls out of puddles, follows in a straight line, sinks away when it loses you | One axe hit downwards; step back |
| Miner Searcher | 12 | 2 | Slow, wears a helmet, loses you early, then stands still | Four hits; outrun it |
| Swollen Searcher | 1 | 0 | Fat and shy, flees by sinking into the floor | Creep up, use the syringe |
| Swollen Jack | 1 (only the crate) | 0 | Wears a bowler hat and holds the valve wheel you need in his left hand; sinks into the ink when you come near; the axe never reaches him (wiki) | Drop a crate on him with a winch |
| Searcher Miniboss | 6 | 2 | Faster, does not give up at the hiding box | Only in a secret fight |
| Searcher Boss | 60 | 4 | Very slow, two hits kill | Only in a secret fight |
| Piper | 6, later 3 and 2 | 1 to 3 | Walks a short route, runs at you when he sees you, wrench swing | Hit after his swing |
| Fisher | 5, later 2 and 3 | 3 | Slowest of the gang | Keep distance |
| Striker | 2 to 4 | 1 to 3 | Fastest of the three; punches from a distance with his long mechanical arm (wiki) | When all three come together, beat him before the Piper (wiki, "Piper"); in chapter 4 you have no weapon against the gang: run, or lure them away with cans |
| The Projectionist | 22, in chapter 4: 5 | 3 | Wanders a dark maze in knee-deep ink; you see his light cone and hear his roar. He runs to the place where a heart was just taken | Stay out of the cone, move behind him; can be killed for an achievement |
| Lost One | 4 | 1 to 2 | Peaceful in chapter 4; attacks in groups in chapter 5 | With two allies |
| Giant hand | cannot be hurt | deadly | Rises from the river when the boat stops | Clear the paddle wheel fast, drive on |

**Bosses.** *Bertrum Piedmont* (chapter 4) is a carousel with four arms: watch the spin, duck away, break four bolts on each arm when it rests on the ground, 16 in all; he gets faster with every arm. *Brute Boris* (chapter 4) has three phases: charge, jump, throwing carts (a thrown cart kills at once); each phase ends with one hit by a pipe that you must first make from collected thick ink. *Sammy* (chapter 5) has 15 health, the fight ends when his mask falls. *Beast Bendy* (chapter 5) is a maze with four levers, then a hall where he must charge into four pipes (wiki).

**The harbour fight** (chapter 5) is the only mass battle. Waves of ten Searchers and Lost Ones come without end, every fifth wave is three Miner Searchers. It stops only when the player himself has beaten 25 of them and the last wave is gone; blows of the helpers do not count. Before version 1.5.1 it was 45 (Steam achievement guide, updated Jul 2025). The game never tells this: one player writes that it goes on "until the game arbitrarily decides to cease" (P604), others remember about 50 (N386) or 100 enemies (N442).

**Safe spots that players found:** the barrels under the stairs on level 9, the oil drum in the harbour, the outer ring of the carousel hall. Standing there nothing can hit you (same guide). A new game should close such holes or turn them into a tactic.

**Cardboard cutouts** are the cleverest "enemies". They do nothing at all, but they change place or lean round a corner while you look away. You can smash them; in chapter 2 some of them, those in front of a drawn ink sign, stand again as soon as you look away (TV Tropes).

## Friends

- **Boris** walks behind you in chapter 3. He opens doors, gives you a pipe, covers his eyes when an enemy is near (a living alarm), stops when you go too far away with the lamp. He cannot be hurt in play and does not fight. The team called his behaviour the hardest part of the chapter (wiki).
- **Allison and Tom** fight beside you in chapter 5 for a few minutes. An achievement (Goldbricking) rewards standing back and letting them work.

## Puzzles

| Type | Example | Hint |
|---|---|---|
| Collect and place | Six objects onto six pedestals (chapter 1) | A lamp above each pedestal lights up when its object stands there |
| Sound order | Play four notes in the right order while the film runs (chapter 2). Each note is drawn by chance from five instruments (banjo, bass fiddle, drum, piano, violin), so one can come twice and at least one is not needed. The order differs in each game (wiki, "My Favorite Song"; TV Tropes) | A tape by the music director: one line for each note |
| Valve panel | Turn three wheels until ink stands exactly at three marks (chapter 3) | Gauge beside it |
| Timing | Lift a crate with one winch, wait until Swollen Jack is below it, drop it with the other | He clutches the valve wheel you need |
| Books | Push five marked books in a library (chapter 4) | The spines stick out |
| Make a tool | Put thick ink into the Ink Maker, set its dial to the thing you need (gear, pipe), pull the lever (chapters 4 and 5) | The dial on the machine |
| Fairground | Win two of the booths, then ring the bell of the strength tester; each success opens a room (chapter 4) | Wally tells on tape that the warehouse games open the doors |
| Pipes | Fit pipe pieces to drain a passage (chapter 5) | |
| Hidden writing | Look through the framed glass for arrows and codes (chapter 5) | |

Players call nearly all of them easy (N116; N1095 and P203, translated). The one that gives trouble is the music puzzle: in our sample 15 reviews name it as hard, confusing, badly translated or annoying (N116, N214, N349, N506, N778, N823, N934, N941, N1014, P203, P268, P295, P489, P901, P990; own word search, every hit read). Three did not get past it (P901 and N941, translated; N349, who gave the game up there), one could not have done it without a guide (P990), for three more it did not react at all, a fault (N399, N527, N1039); in Chinese a wrong instrument name adds to it (see 06). Trouble with Wally's keys, which lie in a random waste bin, is hardly named, and then as a fault: they did not appear in any bin (N674).

**What the achievements can and cannot show:** 64.8% of all Steam owners finished chapter 1 and 38.7% solved the music puzzle (Steam, 2026-12-25). The loss lies somewhere between these two points. It includes everybody who never opened chapter 2, so it does not prove that the puzzle stops people (the causes cannot be told apart; guess in 03).

## Chance

By the wiki and TV Tropes only chapter 2 still draws by chance: the bin with the keys and the notes of the music puzzle change from game to game (wiki; P264, translated). In the early versions the six objects of chapter 1 and the three switches at the start of chapter 2 also changed places; since the remaster of April 2018 they have fixed ones (wiki, "Remastered Edition 3"). In chapter 3 quest items lay on changing floors at first. After complaints a patch of 5 October 2017 put each errand on one floor with five items (Player.One; review P75, who likes it), and since the April 2018 remaster the floors are fixed and the tasks easier: three gears, three valve cores (wiki). That the floors are fixed is also said by P193 (February 2019, translated). But four later reviews report that on these floors the places of the things are still drawn by chance: N434 (July 2021, 61 votes, translated), N532 (2022), N948 (December 2025, translated) and N1025 (March 2026: the five hearts lie "among a set of spawn points"). The wiki says otherwise, so the sources disagree: take the floor as fixed, the spot on the floor as open.

## Physics and small touches

In version 1.3 (Sept 2017) chairs and barrels could be pushed about and smashed; version 1.4 (April 2018) took that out again, today only barrels, boards and cardboard figures break (wiki). Billiard balls roll and can be pushed (chapter 2), darts can be thrown (chapter 1), plush dolls can be pressed, an organ can be played. A player spent half an hour at the billiard table and was sad that nothing came of it (P467).

## The first 15 minutes, step by step

Times are a guess from the walkthroughs; reviews say chapter 1 lasts 20 to 30 minutes.

1. **0:00** Black screen, yellow letters: Joey's letter invites Henry back. A door opens, a corridor with posters. Henry says "Alright Joey, I'm here." (the same line ends the game). No enemy, no weapon, no sprint tip.
2. **0:30** Lobby: an empty film projector hums. The player learns to press "use" on it. First cutout. First sight of side rooms, all open, no order given.
3. **2:00** Following the sign "Ink Machine" leads to a pit with chains. Note: find two dry cells (one on a shelf, one in a chest in the same room). First tiny collecting task, 20 seconds of walking.
4. **3:30** Put the cells in, pull the lever: chains rattle, the machine rises out of the dark. First big picture.
5. **5:00** The power room has six empty pedestals and a big lever. The player now searches the whole floor for a gear, a doll, a book, an inkwell, a record and a wrench. On the way: Wally's tape, a playable dartboard, and, after two or more finds, a cutout that suddenly leans out of a cupboard room.
6. **7:00** A room with Boris, strapped up and cut open, a wrench in his chest. You must take it out. Wall writing: "Who's laughing now?"
7. **9:00** Sixth object placed. Note: restore ink pressure. In the small theatre a cartoon starts by itself with whistling music; when you pull the switch a pipe bursts and ink floods the floor.
8. **11:00** Main lever. Deep humming. Back at the machine the door is boarded up. When you step close, the Ink Demon shoots up behind the boards with a shriek.
9. **11:30** Everything drips, music races, you run back to the exit. One step before the door the floor breaks.
10. **12:30** Flooded cellar: turn three valves, go down with the ink. A tape by the engineer.
11. **14:00** An axe on a bench. Boards block the way: first use of the weapon, against wood, not against a creature.
12. **15:00** Room with a circle of candles and three coffins. Quick visions, Henry faints. End of chapter 1.

## How the game teaches itself

- **One new thing at a time:** use, collect, axe on wood, axe on Searcher (chapter 2), hiding (chapter 3).
- **Light as signpost:** the next goal is nearly always the brightest spot; quest parts glow since the chapter 3 update.
- **Short tips** on the screen and in the pause menu; they can be switched off.
- **Tapes as hints:** the music director's tape tells how his door opens; Wally tells that he lost his keys in a bin.
- **What is not taught:** how saving works, that the projector must run during the music puzzle (N823), that hiding always works, that objects can be dead until another event has happened (N498, N566).

## What creates tension, laughter and satisfaction

**Tension**
- The cutout at the end of a corridor that was not there before. One player fears it more than the demon himself (P539); for three others it is the only or the strongest scare of the game (P1036, N485, N893). Not everybody: "No, a cardboard cut out does not scare me" (N46), "goofy" (N982).
- Creeping ink on the walls before the demon arrives, in the middle of an errand (P75: "always checking behind me").
- The Projectionist's maze: slow walking in black liquid, his light sweeping over walls, a loud roar when he sees you.
- The no-death goal for the Tommy gun: only then does death cost something (N302).

**Laughter**
- Boris with a bone in his mouth, fed with soup; the plunger as a weapon; litter barrels with the mascot's face.
- Wally ends every tape with "I'm outta here!"
- The gun that turns up and is taken away again after minutes, meant as a joke. Two players are annoyed that it is taken away (N720; P237, translated, who had played the chapter three times for it). Others simply enjoy the gun: "so much fun to use" (P718); P198 (63 votes) and P794, both translated, praise it too.

**Satisfaction**
- The machine that rises from the pit; the four notes that, played in the right order, open a hidden room.
- The first blow back after being hunted (P192).
- Knocking off Bertrum's arms one after the other: a boss that visibly falls apart.
- The last scene that repeats the first: the story closes like a ring.

## Weak spots of the rules

Fights have only one good pattern; fear fades as soon as a weapon is in the hand; walking takes much of the time in chapter 3; the hiding box is too strong; death costs nothing while quitting may cost everything. Details with numbers of reviews are in `09-what-players-disliked.md`.
