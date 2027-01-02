# Untitled Goose Game: Gameplay

Sources in short form; full addresses in `12-sources.md`. "Player N494" or "P255" is the number of a Steam review in our sample (no names kept).

## 1. What the player can do

The goose has six verbs. None is ever added or improved.

| Verb | What it does in play | Limits |
|---|---|---|
| Walk / run | Walking is quiet and turns tightly; running is faster, turns wide, slaps on the ground | People run faster in a straight line, the goose is faster round corners (PC Gamer preview) |
| Lower the neck | Goose sneaks half as high, reaches things on the ground, fits under tables, logs and hedges; also a "bow" | Moves slowly |
| Grab / drag / let go | The beak takes one thing. Small things are carried, big ones (rake, basket, pumpkin, sign, box) are dragged | One thing at a time. The beak must touch the object. No combining, no key in a lock: "too clever" for a goose (Vice, 2019-10-16) |
| Honk | Draws people to the place, frightens at the right moment, chases the boy, starts the clock in the timed challenges | Unlimited. Sound changes with what is in the beak |
| Spread wings | Pure show; twice needed to please the pub patrons | Goose can't fly |
| Pull / turn / push | Taps, bolts, ropes with a ring, a red switch, drawers, stools, shoelaces, buckets; rolling a cabbage or football with the body | Only simple switches |

The makers wanted movement itself to be a small task: "It's like 1 percent QWOP" (Game Developer, 2019-10-09). Reaching for something can be done well or badly, so stealing a key feels like an event.

**What the player sees and decides.** No health bar, map, points or marker. You see routines, thought bubbles, the direction people look and the goose's head, which turns towards usable things. You decide: which job, which lure, when to start, which way out, where to hide the loot.

## 2. Goals, winning, losing

- **List.** Each area has a handwritten list of six jobs (seven at the pub). **All but one** crossed out makes the last job (marked * in the task tables of 02) appear; doing it opens the way to the next area (GamesRadar). So one hated job may be skipped.
- **Order is free**, but the entry jobs (into the garden, into the pub) come first by nature. Extra jobs of the end can be done any time, even before they are written on a list (Polygon guide).
- **Win:** bring the golden bell home. **Complete:** cross out everything and get the crown.
- **Lose:** impossible. There is no game over, no health, no punishment except losing the thing in your beak and some time.
- **Reset** in the pause menu tidies the village; finished jobs and opened gates stay (goose.game/support).

## 3. How the villagers work

This is the engine of the game. It began with one single person, the later groundskeeper, who had a few things that could be stolen; the team added behaviour bit by bit: idle loops in which people use their things, reaction animations between states, vision cones, remembered positions, thought bubbles (Game Developer, 2019-10-09).

### Rules that hold for everybody

| Rule | Detail | Source |
|---|---|---|
| Sight | Limited cone to the front. Seeing behind themselves "felt inappropriate" at this small scale; from this came the sneaking | GamesRadar preview |
| Hearing | A honk or a playing radio draws them, even if they can't see the goose | PowerPyx, TV Tropes |
| Own list of things | Each person knows the place of every object of the area and wants it back there. This goes before almost everything else | TV Tropes, reviews |
| Short memory | They forget the goose soon after losing sight, and accept absurd things (a goose instead of the statue) | TV Tropes |
| Own ground | Nobody leaves their part of the village. Exceptions: the groundskeeper follows his trowel, and also his keys (`096-two-geese-markers-and-keys-on-the-high-street.jpg`), to the high street; in the bell run people patrol | TV Tropes, GamesRadar |
| Harmless | They wave, shoo, chase, take things back. Nobody ever hits or catches the goose | PC Gamer preview |
| Prediction is not perfect | Order of reactions varies: tidy first or chase first. Players and press call it hard to foresee | NWR review; N615 |

### The ladder of reactions

| State | What you see | What ends it |
|---|---|---|
| Routine | Plants, sweeps, reads, drinks tea, plays darts | Something missing, a noise, the goose |
| Puzzled | Stops, scratches head, bubble with the missing thing, or "?" | Finds it, or gives up and uses a substitute (sun hat instead of cap) |
| Curious | Walks to the honk and looks round | Sees nothing, goes back |
| Shooing | Hands on hips, waves arms or broom | Goose leaves the forbidden ground |
| Chasing | Runs after the thief, piano goes wild | Touches the goose: it drops the thing. Or loses sight |
| Tidying | Carries the thing back by hand to its exact place | Thing is in place. During this time the back is turned: your chance |
| Mishap | Falls, gets wet, spits tea, hammers a thumb, hops barefoot, crawls without glasses | A few seconds; often opens the next chance |

**When you are caught:** the wings fly up, the thing falls, and for a moment you can only run until the goose has calmed down (PC Gamer preview). The makers compare it to Mario on fire, running uncontrollably (GamesRadar preview). You can grab the thing again at once, even **out of the person's hand**.

### What each one does all day

| Person | Loop | Wants back / guards | Weak spot |
|---|---|---|---|
| Groundskeeper | Plants, waters, wipes his brow, walks between beds | Tools, vegetables, radio, keys, cap | Bent over; always follows the radio |
| Shopkeeper | Stands at the stall, sweeps | Every ware; the broom | Goes into the garage to mend the broom or fetch a thing |
| Boy ("the Wimp") | Plays with toy plane and ball, cleans his glasses | Plane, ball, glasses | Runs from honks; shoelaces |
| TV shop owner | Stays inside | The shop | Comes out for honks at the window or a call from the phone box |
| Tidy neighbour | Reads the paper several times, sips tea, looks at his rose, plays with cricket things | Hat, pipe, glasses, slippers, paper; throws strange things over the fence | Paper covers his eyes; the big bell behind him |
| Messy neighbour | Paints, hangs washing, spies over the fence | Statue, vase, washing; mends the fence; decorates the bust | Puts on the bust what lies in the bowl |
| Burly man | Leans at the pub gate | The gate; tomatoes | Honk under the stairs, shoelace, "no geese" sign |
| Publican (woman) | Wipes tables on the terrace, turns off the tap | Cutlery, glasses | Cannot follow under tables |
| Delivery person | Carries boxes in, rests at the van | Boxes | Carries a box with a goose in it every time |
| Old man | Darts, harmonica, ring toss in turns | Stool, harmonica, hat | Aims three times before each throw; sits without looking |
| Two patrons | Chat | Nothing | Enjoy a show |

People also react to each other: the neighbours quarrel, the shopkeeper makes others pay for their own things, the boy phones for help. From the third area on you mostly play **people against people**, "like in Yojimbo" (Game Developer, 2020-02-17).

## 4. Things and physics

- About 160 different objects, each movable one with its own sounds for grabbing, dropping and dragging on each ground (Game Developer, 2019-10-09).
- **Everything floats and nothing dissolves**, so no job can be lost in the lake. Things dropped in the well come out of the drain pipe nearby (TV Tropes).
- **Broken things come back:** the vase is mended, the publican fetches a new glass (TV Tropes).
- Weight decides carry or drag. Small things can be stacked on the basket and dragged together (PowerPyx).
- Round things roll: cabbage and football can only be pushed. Getting the football to its goal is one of the complaints about the extra list (see `09-what-players-disliked.md`, point 10).
- Tug of war: hold on to the broom or a thing in somebody's hand and pull.
- Small own reactions: a wet radio goes silent, soap leaves bubbles, the umbrella opens if you pull its handle, scales go "ding" with about three heavy toys, a drawer pulled out makes the desk collapse into a ramp, the sink fills slowly and lifts the toy boat.
- **Self-resetting puzzles.** Because people tidy up, every prank can be tried again after a failure. The makers name this as a fixed rule (Vice, 2019-10-16).
- Some things do nothing on purpose. The red lawn mower at the start is there "to calibrate expectations" (Game Developer, 2019-10-09).

## 5. Hiding and ways

| Element | Use |
|---|---|
| Hedges, beds with tall plants, tables, crates, behind walls | Break the line of sight; loot left there is not found |
| Under the pub terrace and stairs | Safe for the goose, people can't enter; honk there to fool the burly man |
| Holes in hedges and fences | Only the goose fits. Some must first be freed (crate before the garden hedge) or opened (yellow string at the fence) |
| Water | Goose swims freely; people wade in slowly and get wet |
| Box | Sit in it and you are cargo. Honking too much, or being seen getting in, makes the person force you out (TV Tropes) |
| One-way gates | Closed with bolts on the far side. Opened once, they stay open as short cuts; in the bell run all are locked |
| "?" mark | Appears in place of a usable thing that is hidden behind something (TV Tropes) |

## 6. Kinds of puzzles

| Kind | Example | Skill |
|---|---|---|
| Take one thing | Keys from the belt | Sneaking |
| Collect a set | Picnic (8 things), shopping (6), washing (5), table (5) | Planning, luring away |
| Frighten at the right moment | Honk as the hammer or dart arm goes back; ring the bell while he sips | Watching a rhythm |
| Swap | Wrong glasses in front of the blind boy; own toy among the shop toys | Understanding how people pick things up |
| Lure into a place | Boy into the phone box, shopkeeper into the garage | Herding |
| Pretend | Stand where the statue stood; sit in the box | Reading the wording |
| Take away the support | Stool, bucket on the edge | Timing |
| Chain through a person | Boy trapped, he phones, shop owner comes out, door is open | Cause and effect |
| Neighbour against neighbour | Man throws vase, woman cuts rose | Knowing both |

**How the makers build a joke** (Polygon, 2019-09-27): the player should already know the joke; give the parts, not the solution; the player pulls the trigger; leave a few ways for it to go wrong, because "if you have to try three times to make the joke work then it's all the funnier". Gags stay small: never more ambitious than "pulling a chair away from someone as they're sitting down" (Vice).

## 7. The bell run

From the moment the bell is taken all short cuts are locked, the well is boarded up and the whole village looks for you. The bell rings when picked up, when running and when turning fast; at a careful walk it stays silent (TV Tropes). If somebody takes it, it stays in that area and can be snatched back. Way: pub, back gardens, high street, garden, lake, woods. Usual tricks: honk under the stairs to send the burly man up; pull down the desk and the fence first, then fetch the bell; run through the shop; leave the garden by the hole in the hedge (GamesRadar). No timer, no fail.

## 8. Against the clock

After the end one page, "to do (quickly!!)", holds four timed challenges, one per area: all the jobs of that area's list, including the last one, **before the church bells ring, about 6 minutes** (GamesRadar, PowerPyx, Polygon; Knoef says about 7). Choose Reset first; the clock starts with the first honk; the list says "one minute left", then "less than a minute left!"; pausing does not stop it (PowerPyx). Players name the back gardens as the hardest because two people must do the right thing in time.

## 9. Two players

Choose one or two players at the start, each with an own device; the same saved progress works with either number (Steam news, 2020-09-23). Same areas and lists, no job made for two. The second goose has its own honk, a knob on the beak and redder beak and feet (Polygon, 2020-08-18). A small white triangle floats over the first goose and a dot over the second (`096-two-geese-markers-and-keys-on-the-high-street.jpg`, `099-castle-breaking-with-two-geese.jpg`). One shared picture that zooms out to a limit; at the limit white lines appear at the edge and both geese are stopped (`060-two-geese-at-the-screen-edges.jpg`). People can deal with only one goose at a time, so one distracts and the other steals; two can also swap things to keep a person running for ever (Game Rant, TV Tropes). Result: easier jobs, more laughter, more chaos, and quarrels about the camera.

## 10. Difficulty

No levels of difficulty and no hints. It rises by the number of people in one place (1 in the garden, 3 in the high street, 2 in the back gardens, 6 at the pub, so not in a straight line), by vaguer wording ("get dressed up with a ribbon"), more steps per joke and tighter ground. PowerPyx, a trophy guide, puts its "estimated trophy difficulty" at 3.5 of 10 (how hard the full set of trophies is, not the game itself); PC Gamer found "nothing that will have you stumped for hours". Players are split: many smooth evenings, but also people who gave up in the first garden. Steam achievement shares (2026-12-25): 44.6% completed the whole garden list, 38.4% the high street list, 27.4% the back gardens, 20.0% the pub, and 21.0% finished the game (more than the pub figure, because one job per list may stay open). So 55% of those Steam counts never completed the first list in full; how many of them got stuck there, these figures do not show.

## 11. The first 15 minutes (minutes are a guess)

| Time | What happens | What it teaches |
|---|---|---|
| 0:00 | A quiet bush. Text: "Press Y to honk" (Switch; X on an Xbox pad, Space on a keyboard). You press: the bush honks, rustles, a white head pops out, the goose waddles forward | Who you are, and the best button, before anything else |
| 0:20 | Path through the woods. Names of buttons (neck down, wings and so on) appear one after the other on the way and fade after some seconds (SUPERJUMP, entertainment.ie) | Verbs, without a test |
| 1:00 | A log to duck under (Knoef); at the side a pit with golden bells that nobody explains (TV Tropes) | Neck; a mystery for later |
| 2:00 | Gate with a bolt at the top and one at the bottom: grab and pull each | Grab and pull |
| 3:00 | Lake. Bench with two sandwich halves, apple, basket; nobody around (`001-lake-bench-with-picnic-lunch.jpg`). A red lawn mower that does nothing | Carry things in peace; not all works |
| 4:00 | The list opens for the first time, first line "get into the garden". The gate is locked, the groundskeeper is inside, sacks and a radio lie outside (`003-garden-gate-and-vegetable-beds.jpg`) | Lists give goals, not ways |
| 5:00 | You honk: he comes, shakes his head, goes. You drag a sack or take the radio: he opens the gate and comes out | People want their things back |
| 6:00 | You slip in, pull carrots, are seen, wings up, thing lost, you run | Being caught costs little |
| 8:00 | Behind his back you pull the keys from the belt; he looks for them, bubble with keys (`009-keys-behind-the-monument.jpg`) | Bubbles; hiding |
| 10:00 | Tap outside, sprinkler inside: he gets wet, runs to turn it off | Cause at one place, effect at another |
| 12:00 | Picnic things go to the blanket one by one; he finds them and carries some back | Lure him away first |
| 15:00 | Five of six lines crossed out, he brings a "no goose" sign and a hammer. Honk as he strikes: thumb, stumble, the old door behind him breaks (`011-hammered-thumb-and-no-goose-sign.jpg`) | A joke opens the next area |

**How the game teaches itself:** one verb at a time; no confirmation; a safe place before the first person; one person before three; every list says *what*, never *how*; the goose's look points at usable things; failure is cheap, so trying is the lesson. "Teaches, but never instructs" (SUPERJUMP, 2019-09-30).

## 12. Where feelings come from

| Feeling | How it is made | Example |
|---|---|---|
| Tension | You know more than the person: they may turn round any second | Head behind the barrel, beak on the stool while the old man sits down (`045-pulling-away-the-stool.jpg`) |
| Tension | Silence of the piano, then single notes as somebody notices | Crossing the pub terrace table by table |
| Laughter | Dignity against a stupid bird | He shrugs, she holds half a vase, you hold the other half |
| Laughter | Body comedy of the goose: big feet, serious face | Running off with a slipper |
| Laughter | Timing that nearly fails | Third try with the dart, finally the board falls |
| Satisfaction | A vague line suddenly makes sense | "Get on t.v.": the open door, the red switch, your own beak on every screen |
| Satisfaction | Paper strip, line crossed out | after every job |
| Power | Same goose, tiny houses | Model village |
| Closeness | The pit of bells; the groundskeeper gently puts on the crown | One player's telling: the goose carries the crown to him and bows its head, he puts it on and praises the goose (P180) |

## 13. Holes in the rules

- Endless loops: a person can be stuck putting a thing back that another object blocks (thermos and cool box; TV Tropes). Cure: distract or Reset.
- Goose stuck behind a fence: Reset (Polygon review). Patches 1.0.4 and 1.1.3 closed some cases.
- Speedrunners slip through closed gates: under 7 minutes in the first days, then 3:46 (Polygon, 2019-09-23).
- Doing things "wrongly" often works on purpose: the man wading into the pool in his slippers counts as washing a slipper (TV Tropes).

## 14. Design rules to remember

1. Few verbs, many reactions. 2. People want order, the player wants disorder: endless fuel. 3. Show what a person wants in one picture above the head. 4. Every joke can be repeated at once. 5. No escalation: a normal day, "anything out of the ordinary is the result of the goose" (Game Developer, 2019-10-09). 6. If something works once, it must work everywhere it seems to. 7. Never make the hero clever.
