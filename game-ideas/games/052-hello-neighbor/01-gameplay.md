# Hello Neighbor: gameplay, rules and systems

Sources are named short: "wiki" = helloneighbor.wiki.gg, "GS" = GameSkinny guides (December 2017), "players" = Steam reviews. This file describes the released game (version 1.3 and later); test builds have their own section at the end. Patches moved some things, so single positions may differ.

## The core in one view

The player is a boy (later a man) in first person. He walks into a neighbour's cartoon house that works as one large physics toy. He looks for a way in, finds the item that opens the next barrier, and avoids the owner. There is no health bar, no map, no objective list, no dialogue and no game over.

| The player sees | The player decides |
|---|---|
| The house, its doors, windows, ledges, vents | Which way in: door, window, roof, hole |
| A small dot in the middle that becomes a ring over usable things | What to carry in only four slots |
| Four small squares (the inventory) at the lower left | When to make noise (break a window) and when to stay quiet |
| The neighbour, or the darkening screen that means he has seen you | Run, hide, throw something at him, or let him catch you and use the reset |

## Actions

| Action | How it works |
|---|---|
| Walk, run, crouch, jump | Run is faster but loud; crouch is slow; a jump cannot be steered in the air (players) |
| Pick up | Hold E while the dot is a ring (keys, boxes, furniture, TVs, toys, food) |
| Carry | Four slots, keys 1 to 4; with a full inventory the oldest item makes room (GS) |
| Throw | Hold the right mouse button; longer hold = farther and harder. A short click only puts the object down and does not break windows (GS) |
| Use an item | Left mouse button (magnet, umbrella, toy rifle, crowbar, watering can) |
| Interact | E: doors, levers, valves, wardrobes, paintings |
| Look through a keyhole | Use the keyhole of a door, then look left and right (GS). Not a safe spot: since patch 1.3 he can knock the door out while you look (Steam post, 30 November 2018) |
| Hide | E on a wardrobe opens both doors and climbs in; crawling under a bed also works (PC Gamer, bit-tech). Lying low in the bathroom or standing on a bed no longer protects: since patch 1.3 he can catch you there (Steam post, 30 November 2018) |
| Block a door | Put a chair under it |

## Goals, winning and losing

| Part | Goal | How it ends |
|---|---|---|
| Act 1, house | Take the red key and open the basement's red padlock | Go down |
| Act 1, basement | Restore power, reach the EXIT door, flee | Scripted capture at a door with three locks |
| Act 2 | Get out of the basement cell and over or through the yard wall | Cutscene: home |
| Act 3 | Win three powers, get keycard and crowbar, open the basement | Basement run |
| Finale | Bring down the giant neighbour, protect the child Nicky | Credits |

**How the chains of steps were made.** Backwards from the goal: the team began at the basement and asked what was needed to get there (open the door), then what that needed (the key, and the planks off), and so on back to the start (lead designer, Game Developer, 8 December 2017). Before that they fixed the physics of the house and built the puzzles out of them. Several solutions were meant, and the loose physics allows some that surprised the makers.

**Being caught.** The neighbour grabs you, the screen fades, and you stand again outside your own house (in Act 2 you stay inside his walls). The time of day may change (Wccftech). The house is not set back to its start: what you reached and what he set up both stay.

| What | After a capture |
|---|---|
| Your inventory | Stays (Game Informer, P286) |
| Your progress | Opened doors and solved steps stay (P24); PC Gamer: "the level state remains much as you left it" |
| Things you moved | They mostly lie where you left them, but he may carry them back while he walks about: see the two accounts below |
| His counters | The boards, cameras and bear traps he has already set stay, and new ones come on top where he met you (Plugged In; P37; P67 counted 18 cameras in one room) |
| Broken windows | Repaired (N335, N704) or, if you keep using them, boarded (bit-tech). Not always: Wccftech says "he doesn't even fix the damage you've done" in most cases |
| The man himself | May still be standing where he caught you (N782, Wccftech) |

**Do moved things stay where you put them? Two accounts.**

- **Players and press: yes.** Things remain where you last put them (P286, N300). COGconnected found the box still on the shelf, the trash bag in the yard and even the lawnmower still running. A chair you pulled away from a door is not put back (Wccftech).
- **The lead designer: no, he tidies up.** He "is programmed to fix the things around the house: if you misplace an object, he will find it and will put it back in place" (Game Developer, 8 December 2017, the day of release). Some players saw him react to moved things: one lost a box tower to him (P143), one likes that he checks moved things (P827), one finds that he notices the slightest shift, even of what he bumped himself (P501, translated).
- **How both can be true (my reading):** the capture itself puts nothing back that you moved. Tidying is something he does on his walks, and only to what he comes upon; in a large house that is little. Which objects he carries back, and how soon, is told nowhere in the saved pages; one case is known from the wiki's list of glitches: he picks up a television that was put in his yard.

One review says the opposite, that solved puzzles were reset as well (N704), and GameSkinny's Act 2 guide reckons with a boiler room that "has reset after getting caught". Loading a save also puts you back at the start point (N254). So being caught is often used on purpose, to get home fast or to turn day into night.

**Exceptions.** In the Act 1 basement chase a catch only puts you back at the start of that corridor. In the fear rooms a catch resets the room. A long fall kills (and returns you home); the train knocks you over or kills; the mechanical shark throws you back into the yard.

**Nightmares.** After several catches or long play, short dream scenes start in Acts 1 and 2 only (wiki): a car crash, a giant neighbour, a rollercoaster, a hospital room. They tell the family's story (see 05).

**Difficulty.** There is one setting: the neighbour normally, or **Friendly mode**, added by patch 1.1 on 9 December 2017, the day after release (the Steam post calls it an easy mode, available in settings); it can be switched during a running game (GameSkinny). The wiki patch notes say it makes him less fast and stops him placing cameras and traps; bit-tech says he is slower and his traps are limited to buckets. At first it did not work as described: GameSkinny (11 December 2017) saw no change in how he detects or chases, saw him still set bear traps and cameras, and once saw him stay out in the street doing jumping jacks. Patch 1.1.7 of 29 December lists "Friendly Neighbor behavior improvements". The toggle is probably under the settings page "The Neighbor" (guess from the menu names). Players say the game gets harder the worse you do, because traps pile up.

**A milder man at the start.** During development he was "acting 'too smart' in the beginning of the game", so that beginners hardly got on; "So we had to use different AI in the beginning to let people learn how to play against the Neighbor" (lead designer, Game Developer, 8 December 2017). What this first AI leaves out, and where it ends, he does not say. It fits what others saw: no cameras at the start of Act 1 and no bear traps in its house (wiki), and somewhere around the end of Act 1 "his intelligence skyrockets from relatively cunning to almost omniscient" (bit-tech). So there are three strengths: the gentle start, the full man, and Friendly mode by choice (my summary).

## The neighbour: what he notices and what he does

| He notices | He does | Source |
|---|---|---|
| You in sight | Runs at you; the screen edges darken and blur, the chase theme plays | wiki, GamesRadar preview, Pure Nintendo |
| You at a distance while chasing | Throws jars of glue (slow you) and tomatoes (smear your view) | wiki |
| Noise: breaking glass, a slammed trap, a thrown object, running | Goes to the spot and searches | wiki |
| A broken window | Comes to it, then repairs or boards it; a window broken again and again gets boards | wiki, bit-tech |
| A door you use often | Puts a bear trap beside it or a bucket of water above it (blurs your view) | wiki, bit-tech |
| Places where he saw or caught you | Puts security cameras and bear traps there | wiki |
| A security camera notices you | Comes running to that spot (see "Security cameras" below) | wiki, bit-tech |
| Fallen or moved objects | Sets traps and cameras near them (wiki). The makers add two things: "If the AI sees moved furniture – he will start to hunt for the player" (producer), and he puts things back in their place (lead designer) | wiki; GamingBolt, 12 December 2017; Game Developer, 8 December 2017 |
| You hide in a wardrobe he saw you enter | Opens it and pulls you out; hidden unseen, you are usually safe unless he stands close | wiki, GS |
| You climb out of his reach | Sucks you down with a vacuum cleaner (since patch 1.3, 30 November 2018) | wiki, news |
| You are in the bathroom or on a bed | Catches you there too (since patch 1.3) | news, wiki |
| You look through a keyhole | Can knock the door out in front of you (since patch 1.3) | news, wiki |
| A chair-propped door | Slams into it until the chair gives (four blows) | wiki |
| The power goes off at the fuse box | Is drawn to it | wiki |
| You leave his property | Gives up the chase at the boundary | Plugged In |

**Limits on the tricks.** No cameras at the start of Act 1 or in Friendly mode; no bear traps in the Act 1 house (the basement does get them); traps only when Friendly is off (wiki). bit-tech saw a trap at a front door without naming the act.

**His own life.** In the release he wanders through house and garden when calm, does exercises, watches television and sleeps on his bed (bit-tech, December 2017) or in a chair (patch 1.3 mends a fault of it; the designer names jogging, television and sleep; P311 warm-ups and sleep). In Act 1 his right leg twitches in his sleep (wiki). Players differ on how much of it is left: N70 (25 December 2017) saw him only switch on the television and sleep, N234 (April 2020) not even sleep, while P707 (July 2024) alone also names washing and the toilet. Baths, milk, mopping, watering flowers and repairing his car belong to the test builds (see the last section). The designer later admitted that this idling was random and that as soon as the player came near, "the Neighbor would run outside and chase the player" (Kolesnikov, GamingBolt, 4 March 2021). He limps slightly on the right leg; he carries a flashlight in the evening and at night.

**Speed.** By the wiki, he outran even a sprinting player in Alpha 2; after Alpha 2, and so in the release, he is almost exactly as fast as your run; in Friendly mode he is about as fast as in the Pre-Alpha, faster than you but one you can escape by running (Shift). TV Tropes says Act 1 lets you outrun him easily and later acts make him faster than you.

**How much he "learns".** The shop page promises an AI that learns from every move; the designer described position estimates from sounds and changed objects, then traps, and says that after a chase you escaped he thinks over what to do better next time (Game Developer, 8 December 2017, that is intention). What players report: more boards, cameras and traps where they keep coming, and a man who often seems to know where they are (see 09-3). No stealth meter or vision cone is shown.

**The best story about him** comes from a test before release. A tester took the radio out of the player's own house, switched it on and put it in the neighbour's house as bait. At the start of the next session the man walked to the player's house without any chase music, the player's radio in his hands, and threw it at the player. Nobody had planned this: he was only bringing a thing back to where it belongs, and nobody had taught him to tell his own things from the player's (lead designer, Game Developer, 8 December 2017). For a designer: one simple rule (things go home) can look like revenge.

### Security cameras

Cameras are, with bear traps, his main answer to a player who keeps coming, and no source names a hint in the game that explains them. What is known for the release:

| Question | Answer | Source |
|---|---|---|
| Where they hang | On the walls where he noticed you or last caught you; he puts them up himself while you play. They come in every act, but not at the beginning of Act 1 and, by the wiki, not in Friendly mode. The basement has a bunch of them from the start (the wiki does not say in which act) | wiki, Security Camera |
| What they look like | A grey, bent cartoon body with a pale lens, one metal rod to the wall, a big red light on top (`017-three-cameras-one-corridor.jpg`) | wiki; picture |
| What sets one off | Two accounts: the sounds you make (wiki), or seeing you, "if they spot you" (bit-tech). Crouching still with the supermarket power does **not** help: cameras notice you all the same (wiki) | wiki, bit-tech |
| What it then does | It calls him: he goes to the spot. One player explains it as a sound meant for him alone (N256, translated); others say he then knows at once where you are (N393) and homes in on you (N77). No source names any other effect | wiki, bit-tech, N256, N393, N77 |
| Way out 1: break it | Throw any object at it; it sparks blue and is dead. bit-tech calls the aiming "fiddly". The toy rifle of Act 3 does it from afar | wiki, bit-tech |
| Way out 2: take it | Pull it off the wall and carry it like any other thing. Then it is a missile: it breaks windows, springs bear traps and can be thrown at him (P1002, translated, smashes the neighbour's windows with the neighbour's own cameras). A magnet does not pull it | wiki, P1002, P416 |
| Way out 3: switch it off | Unsure. The wiki's camera page says cameras are dead while the power of his house is off; its fuse-box page says that since Beta 3 cutting the power no longer touches them, and the camera page names for Beta 3 a special switch in a camera room instead. One player of the release "found the control room and shut it down" and never met a camera (N297, August 2020). So a switch in a camera room probably exists in the release too; whether the fuse box still works on cameras is open (my reading) | wiki, N297 |
| His answer | He repairs broken ones or hangs new ones, without a limit: bit-tech broke them and he "would just rebuild them. Time after time"; "Break one and the neighbor will install ten more in response!" (N74); they come back too fast (N853, translated) | wiki, bit-tech, players |
| How many | Counted by players: 6 in one spot (N77), 18 (P67) and 20 (N767) in one room, 30 (P416) and about 50 (N441) on one wall. An early player saw none above the fourth floor (P28, December 2017) | reviews |
| Faults | If one is broken while the power is off, it may work again when the power returns (wiki). Some send him into the wrong room (P629, translated). One that lies on the floor can fling you away when you run over it (N254) | wiki, P629, N254 |

What is not known: how far a camera hears or sees, and how it sounds in the release (the wiki describes the sound only for the first two test builds: a clean tone, then a buzz). That it can be broken or taken down is nowhere taught: N441 was sure that there is "literally no way to remove cameras".

## How to resist him

| Means | Effect | Note |
|---|---|---|
| Thrown object (a mug is enough) | Staggers him for a few seconds | Hold the throw for a stronger hit (GS) |
| Toy rifle (Act 3) | Endless pellets; slows him, breaks glass, hits levers, disarms traps and cameras | wiki |
| Bear trap you set or pick up | Holds him for a short time, only while he chases you | Not reliable: sometimes your trap closes and he runs on. His own traps: the wiki's Bear Trap page says they never hold him in a chase, its page on him says you can lure him into them |
| Glue jar | Slows him if he steps in it | |
| Chair under a door | Buys seconds | |
| Wardrobe, under a bed, locker | Hides you if unseen | On top of a bed he can catch you since patch 1.3 |
| Smashing a far window, cutting the power | Draws him away (wiki) | |
| Switching on a TV or the lawnmower | Meant as bait (the producer named the TV remote, Impulse Gamer, 28 October 2017) | One player found that he ignores both and reacts only to the power switch, and not always to that (N120) |
| Breaking, taking down or switching off a security camera | It no longer calls him, until he hangs the next one | See "Security cameras" above |
| Shove (Act 3, from the school) | Push him off when he grabs you: press jump repeatedly | "about 30 seconds" between uses (wiki, Fear School) or "once per break-in" (wiki, Act 3) |
| Crouch and stay still (Act 3, from the supermarket) | Invisible to him, to the mannequins and to The Thing | Moving ends it. Security cameras notice you all the same (wiki) |
| Bear trap on your foot | Tap the jump key repeatedly to get out | |

## Physics and object rules

- Almost every loose object can be lifted, stacked, thrown; boxes are the main building material (Act 3 alone holds at least 191 sealed boxes and 11 glue boxes, wiki).
- Weight and collision are loose: crates, trash bags and armchairs can fling the player (the best known bug). In Act 3 things that fall under the map are meant to turn up again in a box marked "Lost and Found", which stands near the box of the keycard terminal (wiki, Glitches and Bugs; Box). It does not always work (09-13).
- Windows break under a hard throw; he can jump through them.
- Magnets pull metal at a distance (keys, lockpick, crowbar, binoculars). The giant magnet also strips metal items out of your inventory until it is switched off.
- A valve drains or fills a pool; a boiler switch turns water into ice you can walk on, and so does the frozen globe of Act 3 (freeze it in a fridge, carry it to its stand before the ice melts: all steps in 02, "The globe").
- The train of Act 3 is started in its control room and then driven by the player with a lever in the cab (02, "The train").
- A green gramophone makes tomato plants grow, a red one shrinks them.
- A hot crowbar cannot be held until it is cooled: quickly under running water, slowly in a freezer (GS, wiki, P685).
- Dollhouse doors open the real doors (Act 2); a toy placed in the dollhouse appears life-size in the house.
- Throwing something into the windmill's gears stops it, and with it the giant magnet.
- Doors marked with a moon or a sun open only by night or by day; a chair keeps them open.

## Time and timing

- Day and night change; getting caught or dying is the quickest way to switch in Act 3.
- Supermarket: collect the right five things before the mannequin shoppers finish, or an alarm resets the room.
- School: move only during lessons; in breaks the mannequin pupils hunt, the white-faced teacher always.
- The golden apple tree takes about three hours of play to fruit.

## The first quarter hour, step by step

1. New game. You play Nicky kicking and chasing a ball down a sunny street; missing-child posters hang on the trees.
2. At the ball, a scream comes from the house opposite.
3. Look through its window: the man holds a yellow door shut and locks it with a red padlock.
4. He sees you, leaps out through the window and catches you.
5. A short scene shows him putting the red key away upstairs. The goal is set without one word.
6. You wake outside your own house. In the cupboard under your stairs wait free cardboard boxes.
7. Try his doors (locked). The dot becomes a ring over things you can use; hold E to pick them up.
8. Carry boxes up the leaning yellow shelves to the left of his porch, stack two, jump to the roof.
9. Smash an upper window with a hard throw and climb in. Behind a flower painting is a hole.
10. Beyond it: the yellow key and the car key. The car's trunk holds the electromagnet.

The rest of Act 1: at the back of the house the magnet lifts a lockpick through a small high window; the lockpick opens the shed; the wrench unbolts a ladder; a plank leads to a hole in the roof; below lies the red key. Without a guide this can take hours: one player needed 6 hours for Act 1 and 10 minutes the next time (P47).

## How the game teaches itself

- No tutorial and no objective text; TheXboxHub found the controls listed only on the pause screen. One player says the phone version does have a control tutorial (P209).
- It teaches by showing: the opening lock and key, the ring on the dot, the noise of glass that brings him, pictures on walls (in Act 3 a painting shows how to furnish a child's room), a hanging sign in the supermarket with two eyes and two figures that explains crouching.
- A bear trap shows a hint to hammer the jump key.
- What it does not teach: that you must hold E, that a longer hold throws harder, what is a puzzle and what is decoration (players, GameSkinny).

## Where tension, laughter and satisfaction come from

| Feeling | Concrete moments |
|---|---|
| Tension | Footsteps behind the wall while you search a drawer (P17); the screen edges turning black; hands rising into view; crouching still while mannequins roll past |
| Laughter | He throws tomatoes and jumps through his own windows; you fly off a trash bag; he kicks your box tower down the street (P9); you empty his house of furniture |
| Satisfaction | The first time a stack of boxes reaches a window; a magnet fishing a key through a gap; water turned to ice to make a bridge; a shoe thrown through a grate to hold a lever |

## Multiplayer and sharing

Single player only. Mods: a mods menu (patch 1.1.8) and Steam Workshop (1.1.9, February 2018). A "Mixer" page is among the settings (what it controls was not found in the pages read; probably a link to Mixer, a streaming service that has since closed, guess). Multiplayer is a separate game, Secret Neighbor.

## Test builds differ (do not mix them with the release)

| Build | Date | What was different (wiki) |
|---|---|---|
| Pre-Alpha | 29 September 2016 (open 21 October) | Basement door open and he grabs you from behind; combination lock; four states of the neighbour: offline (setting traps), idle, hunt, attack; he throws bear traps. Habits: television, exercises, toast, later mopping, watering flowers, working on his car. Cameras cannot be picked up |
| Alpha 1 | 26 October 2016 | Two floors, train, lift, cameras that can be taken down or shut off (power, or a button in a camera room), maths lesson with a mannequin teacher, toy rifle; he sees through walls while chasing |
| Alpha 2 | 22 November 2016 | First cartoon look; many ways to the key on his belt, including sleeping pills in his milk (**not for ours**: a drugging trick; use a noisy alarm clock or a spilled bucket instead); wardrobes work; he puts a moved television back; he drinks milk (only in this build), takes baths, naps, watches television |
| Alpha 3 | 22 December 2016 | First draft of the big house; he throws glue; first parkour |
| Alpha 4 | 4 May 2017 | Fear sequences and new powers, the family, super jump, day and night |
| Beta 3 | 14 August 2017 | 8 floors and 20 rooms (the release's Act 3 has 24), giant boss, new birthday puzzle, a camera room with a switch for all cameras; about 40 % of the final game (tinyBuild) |

Changes after release that matter for play: Friendly mode (1.1), physics changes (1.1.2), act selection (1.1.5), puzzles "with more intuitive hints" and a new Act 3 cutscene (1.1.6), manual saves and better navigation for the neighbour (1.2, June 2018), the vacuum cleaner and hit sounds (1.3, 30 November 2018). The same patch 1.3 took away three safe spots: he can now catch you in the bathroom and on beds, and he can knock a door out while you look through its keyhole (developers' Steam post; the wiki patch notes agree).
