# Overcooked! 2: gameplay

Every rule and system. The signs (N12, P34, news, °) are explained in `00-overview.md`.

## What the player does, sees and decides

**Does.** Walks with one stick, picks up and puts down with one button (A on the pad, space on the keyboard), chops or throws with a second (X, Ctrl), dashes with a third (B, Left Alt; how sure each of these is stands in `07`). P69 and P151 count exactly these three buttons. Everything else in the game grows out of them.

**Sees.** The whole kitchen from above. Order tickets hang at the top left, the newest on the right. Coins and tip stand at the bottom left, the clock with an hourglass at the bottom right. Small bubbles over pots and plates show what is inside, white plus signs show how many places in a tool are still empty (a mixer has four, `034`); bars show how far the cooking is; a red warning sign means that it is about to burn (`018`, `026`, `027`).

**Decides.** Four questions come back every few seconds:

1. What is the next ticket on the left, and what takes longest in it?
2. Do I do it myself, or do I pass it on?
3. Do I walk, dash or throw?
4. Is anything about to burn, and are there still clean plates?

## The goal of a level

A level is one kitchen and one clock. Usual length: two and a half to five minutes. Full clocks in our pictures show 2:30 (an early sushi yard, `018`), 3:30 (`031`, `046`) and 4:00 (`045`, `051`); from the bar beside the clock we reckon 3:30 to 4:00 for most of the others, a little over two minutes for the log rafts (`023`) and about 5:00 for the longest, the space whirlpool (`035`). P141 says three to five minutes, P151 three to four. The final level has fifteen (N489, N779, N949).

**In an ordinary kitchen** the round runs until the clock reaches zero. Then a big banner says that the time is up (`033`) and the points are counted. No source tells of a way to lose earlier: even the worst round ends with a score, only without stars.

**Three kinds of kitchen follow other rules:**

| Where | How it is won | How it is lost |
|---|---|---|
| The final level, 6-6 | the very last dish must be served; then the level is over, even with minutes left on the clock (N80). The points still decide how many stars there are (N44 and N76 got three at the first try, N779 had enough for two). So it is first a race through a row of dishes and only then a hunt for points (that the row is fixed is our conclusion) | the fifteen minutes run out before the last dish: the level does not count, whatever the points (N489 with over 1,500, N779 with 1,377) |
| Horde | feed all waves; no stars to earn (P254) | the monsters break the castle (News 2019-06-13; that an empty castle bar ends the round is our reading of `049`) |
| Survival | no end to reach, only a longer time: each dish adds seconds (News 2019-02-05) | the clock runs out |

| Marks | How to get them |
|---|---|
| One to three stars | reach the three scores shown on the level card (`013`) |
| Fourth star | New Game+: in the story it opens when all story levels are finished (News 2018-08-24), in Surf 'n' Turf when all its kitchens have three stars (News 2018-10-03). Only a new round counts, not a score that was high enough before (N962, P254) |
| No star | the next levels may stay closed, because levels need a number of stars (P206, P223) |

Players say the number of stars needed for the next level is low (P19, P356).

## The life of an order

1. **A ticket comes in.** Up to five hang there at once (`026`, `027`; P461 says three at the start). Is the list always the same? P26 speaks of a "fixed order queue" (August 2018); N962 says order and make-up of the dishes differ every time (2026), and N147 calls some levels strongly dependent on foods handed out at random (2020, translated in our words). Not settled. A ticket shows the dish, below it the ingredients, and signs for the tool: pot, pan, fryer, steamer, mixer or oven. "nice: the ticket shows whether to fry or boil" (N245, translated in our words).
2. **Time runs on the ticket.** A bar in three parts goes from green over yellow to orange (`026`, `027`).
3. **The team cooks and serves.** The full plate goes to the hatch, marked by black arrows and two red heat lamps (`015`, `026`).
4. **Points.** The value of the dish plus a tip.
5. **The dirty plate comes back** a little later at a fixed place, and somebody has to wash it. In the first kitchens the plates come back clean (`015`, no sink in the picture; guess that this holds for the whole first world).
6. **Too late:** the ticket is lost, minus 30 points, and the tip chain breaks (`039`, `041`; P141, N196).

### The score

| Part | Rule | Source |
|---|---|---|
| Value of a dish | by the dish, not by the world: 20 for the simplest one in 1-1; on average 70 in 2-2, 60 in 2-3, 90 in 3-3, 60 in 5-6, 100 in 6-3; in two versus kitchens 40 and 80; 116 in an add-on kitchen. More steps most likely bring more (guess) | our reckoning from the result sheets: `016`, `017`, `038` to `042` and five sheets that were not kept (addresses in `12`) |
| Tip factor | serve strictly from left to right and the tip factor grows from 1 to 4; at 4 the coin in the corner burns. The number under the coin counts for the **next** dish | `026`, P25, P132, P338, P349, P445; next dish: our reckoning, see below |
| Size of the tip | at most **8 coins times the factor, whatever the dish is worth**: 8 for the first and for the second dish in a row, 16 for the third, 24 for the fourth, 32 for the fifth and every later one. A slow dish brings less; most likely the tip follows the three parts of the time bar on the ticket: 8, then 5, then still less (guess). Steps of 8 and 5 fit `060` (85 coins at factor 1: one dish at 80 and 5), `032` (173 at factor 2: 160 and 8 + 5), `035` (130 at factor 2: 120 and 5 + 5) and `019` (203 at factor 3: 180 and 8 + 5 + 2 x 5) | our reckoning, see below |
| Chain broken | serving out of order or losing a ticket sets the factor back | P132, P338 |
| Lost ticket | minus 30 | `038`, `039`, `041` |
| Wrong dish | not paid; a dish with a double ingredient is not accepted. P29 says that points are even taken off for a wrong, missing or extra ingredient; no picture shows such a line on the result sheet | P338, P29 |

How much the order matters: in level 1-1 two players served 44 orders for 880 points and got **1,336 points of tips** on top (`017`). Another pair with 25 orders and 500 points got 448 in tips. So the tip can be worth more than the food. One guide calls the tip "the key" to passing (P461, translated).

**How we found the size of the tip.** No source gives the rule in words, but the pictures fit it exactly. `017`, 44 dishes in order: 8 x (1 + 1 + 2 + 3 + 40 x 4) = 1,336, the very sum on the sheet. N64, 43 dishes in order: reckoned 2,164 points, told 2,165. `015` and ?id=3451862263, both at "Tip x 3" with 212 coins: three fish rolls at 60 are 180, and 8 + 8 + 16 are 32. ?id=3724269676, at "Tip x 1" with 108 coins: one pizza at 100 and a tip of 8. Slower dishes stay below: two dishes brought 10 of 16 (`035`, at "Tip x 2", so still in order), four dishes 41 of 56 (?id=3525613420, at "Tip x 4"). The same shows on whole sheets, where a broken row may also have cost something: 14 dishes 280 of at most 376 (`016`), 25 dishes 448 of 728 (?id=3469994154). None of our result sheets goes over the limit.

**What a designer learns from it.** A tip that does not grow with the dish weighs most where the food is cheap. At full factor it is 32 on a dish of 20 in 1-1, more than the food itself, but 32 on a dish of 100 in 6-3, only a third. So the order rules the first level, the number of dishes the last ones. In the result sheets of all other levels the tips came to only 6 to 20 points for every 100 points of food (`038` to `042` and the sheets that were not kept), so P461's "key" is true for good teams and high scores, not for a normal evening (our judgement).

An exception that good players use: in the last seconds the order no longer matters, serve whatever is ready (P132).

### The clock that waits

In levels that bring in a new recipe the clock **stands still until the first dish is served** (P98, P223, P338, P574, N51). P98 met it mainly in levels with an oven or a grill; `018` shows it in an early sushi yard too. It is meant as time to learn. In practice teams cover every table and the floor with half-made or finished food, then serve in one go. Pictures: `031` (pizzas on every counter, 0 coins, full clock), `045` (over a dozen pizzas, clock still at 4:00), `046` (3:30, 0 coins, the table full of half-made s'mores) and `051` (4:00, 0 coins, a mixer already at work). For the fourth star this is close to a duty, and many hate it: see `09`, point 7.

## Steps of cooking

| Step | How it works | Goes wrong when |
|---|---|---|
| **Fetch** | A crate gives one ingredient without end. One thing in the hand at a time | You bring the wrong one, or the crate is on the other side |
| **Chop** | Put it on a board, press the chop button and stay there. Five cuts with several players; alone it takes much longer (N105, P353, P995) | You walk away: the work done so far stays, but nobody goes on (guess from play pictures) |
| **Boil** | Rice, pasta: raw into the pot | It burns when left too long |
| **Fry in the pan** | Meat, chicken, mushroom, fish, pancake batter; mostly chopped first | same |
| **Deep-fry** | Chicken pieces, potato pieces in the basket | same |
| **Steam** | Dumpling dough, fish, carrot in the bamboo steamer | same |
| **Mix** | Flour, egg and more in the mixer; order does not matter, so flour and egg go in first and the chopped honey later (P30) | It burns too (P311). Two bags of flour spoil it (P173) |
| **Bake** | Cake mix or a finished raw pizza into the oven | same. The oven does not take a mix that is no recipe: in world 6 a cake without honey is refused (N610, written as a joke) |
| **Assemble** | On a plate; or on a tortilla, bun or pizza base, which act as a plate themselves (P98, P338) | Rice on one tortilla and meat on another cannot be joined any more (P353) |
| **Serve** | Carry it to the hatch | Somebody runs into you at the edge |
| **Wash** | Stand at the sink; several can wash together and it goes faster (P338, P699) | Nobody does it, so there are no plates |
| **Throw away** | Bin. The pot or plate stays in your hand | A finished dish lands in it by mistake (P141, P244) |

Cooking tools work alone. Chopping and washing hold a cook in one place. This is the whole art: **first fill everything that works by itself, then do what needs your hands** (P461).

Useful details that players found:

- Carry the **plate to the pot**, not the pot to the plate: it saves the way back (P30).
- Tools can be used from all four sides, even an oven from behind (P30).
- A plate can take food out of a pan that a partner is holding (P30).
- Food from the **floor** does not go onto a plate you hold: you have to pick it up and put it down first. From a table it works (N64).

## Fire

Food that is done starts to beep, a red warning sign blinks, then the pot burns. The fire jumps to the tables next to it and further if nobody comes (`018`, `019`; P214, P311). What burns cannot be used, and nobody can walk through it. Burnt food in a pot gets a black sign with a flame (`024`, `037`). Every single fire has its own small bar that shrinks while somebody sprays (`021`).

- **The extinguisher** stands somewhere as a single object. When something catches fire, an arrow with the button shows where it is (`018`).
- It must be carried and held; its jet reaches far, even across water or over stairs (`024`, `032`), and it pushes other cooks about (P227, P463).
- Burnt food is waste and goes into the bin: P251 tells how a mother soon learned to throw the burnt pot out (translated in our words). That the pot itself stays and can be used again is a guess, from general knowledge, not proven here.
- Some kitchens catch fire on their own: fire that falls from the sky (N180, P334), flames that shoot up at random (P30), fireworks (N219). With four players one should do nothing but put out fires (P30).
- Classic trap: fire closes you in and the extinguisher stands outside (`019`, N404).

## Throwing and catching

New in this part, and for many the best of it (59 of 996 positive reviews speak of throwing: word count).

| Rule | Source |
|---|---|
| Only single ingredients fly, raw or chopped. Things already joined cannot be thrown | P30 |
| Plates, dirty plates and cookware cannot be thrown | P30, P728 |
| A cook with empty hands catches without a button when the throw is on target | P30, P520 |
| Food lands in a pot, pan, mixer or on a board directly | P30, P543, P574 |
| It flies flat: hardly up, a little down | P30 |
| It can fly through portals, and from high ground to low | P294, P334 |
| Food hits and pushes other cooks, even over the edge | P66, P98, N214 |
| Holding the button shows an arrow for the aim; on keys there are eight directions, on the stick all | P349 (directions); arrow: guess |
| Missed food rolls on the floor, blows away in wind, or is lost in water | N64, News 2018-12-14 |

**Flying plates.** The players found a trick the makers did not plan: press grab and dash at the same moment and the thing in your hand slides forward, plates and pots included. It works for beginners, helps in the record runs, and an advanced form serves one dish twice (P349, P699, P294).

## Dashing and pushing

The dash is a short burst. It pushes others, and that is half of the comedy: a cook with a finished dish falls over the edge because a friend was in a hurry (P98, P338, P461). One player says it has no waiting time (P30), another says it has a short hidden one that is hard to feel (N64).

**Falling.** Whoever falls into water, lava or the sky comes back after a countdown of five seconds. The number stands on the floor in the player's colour (`020`, N339). What the cook carried is gone (N403); a pot or plate comes back to its place (guess). Online, a fall made the game stop for everybody for a moment (P166).

## Kitchens that fight back

| Hindrance | What it does | Seen in |
|---|---|---|
| Moving floor | rafts, balloon baskets, counters or half the kitchen drift apart and together | `020`, `022`, `023`, `035` |
| Platform with a joystick | one cook steers, the others ride along and cook; one kitchen has four joysticks (`036`) | `028`, `036`, `062`; 5-3 (N548), a burrito kitchen (N95), P2; "all levels with a joystick are hard" (P30, translated) |
| Conveyor belts | carry food or people; some change direction; some end in a bin, so whatever lies on them too long is lost (`024`, `037`) | `013` (4-5, a ring of belts), `024`, `027`, `037`; 6-3, 4-3 (News 2018-12-14, N175) |
| Portals | walk through or throw through | `029`, `051` |
| Moving stairs | the way up is open only for a while | `029`, `030`, P1 |
| Turntable | swings a counter with the stoves | `026` |
| Switches and buttons | turn a belt, open a gate, move a stair | P231, News 2018-12-14 |
| Wind | pushes cooks and loose food | N403, N943, P543, P535 (frying chicken in a storm) |
| Road | cars run you over, dish lost | N403, N492, N746, P404 |
| Passers-by | walk through the room, block or push | N746, `015` |
| Random fire | see above | P30, N180 |
| Swamp boards | narrow planks that sink and rise | N503, P919 |
| Picture distortion | world 5-6 bends the whole screen | N383, N638, P30 |
| Change of scene | the level tears apart and goes on elsewhere with other dishes | `021`, P334 |

Two things from the first game are gone, and some miss them: the rats that steal food and the kitchen in the dark (P231, N887). Ice to slide on, liked in the first game (N49), was not found here in the main story; ice blocks float in one winter kitchen (`051`).

## Difficulty

- **The numbers move with the team.** The star scores differ for one, two, three and four players (table in `03`). Several players notice it (P73, P311, P320, P356, P411). It does not always feel right: in one Christmas kitchen two players needed 760 for three stars but three players only 680 (N213), and one says the fourth star is the same for two, three and four players (N95, April 2019), while P17 says that the scores for three and for four stars both change with the number of players.
- **Which team size is easiest?** No agreement. Four is far better than three, three better than two, two far better than one (P30, as fun); four 9/10, three 7/10, two 8/10 (P433); one or four is best, two is hell (N168); two or three is right, four is chaos (P98).
- **The curve.** World 1 is gentle. From 3-4 or 3-6 on players speak of anger (N494, P391, P786); 4-6, 5-3, 5-5, 5-6 and 6-2 are named as walls (N134, N165, N179, N211, N243, N852, P669). In between come easy levels, so the curve jumps (N46, N180).
- **For people who know the first game** three stars are too easy: "3 starring almost all levels first try" (N5). For new pairs the second half is too hard. Both groups complain; see `09`.

## Playing alone

One player gets **two cooks**, the second a double of the first (P254), and switches between them (Shift, or RB on the pad; P98, P574). The other one stands still; whether a cook who was chopping goes on alone after the switch is not in our sources. Chopping and washing take longer alone (N105, P353, P995); the star scores are lower. There is no mode with a single cook (P353). A few play it this way on purpose, "sort of as a puzzler" (P26), or steer both cooks with both hands (P102, a way to four stars).

## Together

| Way | Rules | Source |
|---|---|---|
| One sofa | up to 4; pads, keyboard, or a keyboard and pads split in two halves | P76, P98, P223 |
| Online | up to 4; through an invitation on Steam or, in arcade and versus, with strangers | P22, P356 |
| Mixed | two players here with two there since 14 December 2018; three here and one there also works according to the makers | News 2018-12-14; answer to N86 |
| Who is the host | the host's computer holds the game; the others are connected to it directly (peer to peer). The makers wrote from February to July 2019 that "the game hasn't got its own servers", and in August 2019 that it all goes through Steam. It is still so in the main version (N714 in 2024, N867 in 2026) | News 2018-08-20, the makers' answers to N90, N99 to N120 and N123 |
| The way over servers | tried by the makers, and worse for the players. One update let everybody connect to Team17's servers instead of the host: the game got worse for all players, and even guests with a good line began to drift (P349, translated in our words); most likely June 2021 or May 2022, both taken back after days (guess). In the side branch for crossplay the sessions are hosted by GameLift, a service of Amazon, next to Team17's own system T17OS and direct connections (News 2022-01-19). N867 (January 2026) finds the play over Team17's server hopeless | P349, News 2022-01-19, N867 |
| Player colours | 1 blue (host), 2 red, 3 green, 4 yellow | P349 |
| Story online | only with friends you invite; stars and progress are saved for all since 17 September 2018 | P22, News 2018-09-17 |
| Talking | emotes (number not found), no voice and no text chat | N4, P68, P766 |
| Throwing somebody out | not possible at first (P132, 2019); later players report being thrown out for being slow (N312, N429), one names a mod as the tool (N860) | see left |

If a player drops out, the others can go on: a fix of February 2019 speaks of dishes after a disconnect, and N725 writes that a computer figure takes over the lost friend's cook (one voice only).

**Unwritten rules online** (P699, over 4,300 hours): your starting place is your job. Near the hatch: serve, in order. Near the sink: wash. Near board and stove: cook. Near the crates: bring food. Don't have two people at one job, except at the sink.

## The modes

| Mode | What it is | Since |
|---|---|---|
| **Story** | the map with six worlds, castle, hidden levels | start |
| **Arcade** | pick a theme, get random levels; alone, with friends (private) or strangers (public). Public groups vote or get a random level; the game waited for four players or a minute (N66, P22) | start |
| **Versus** | two teams of two in one kitchen or in two mirrored ones; one player can steer both cooks of a team, so 1 against 1 works | start |
| **New Game+** | a fourth star for every level; story, Surf 'n' Turf (News 2018-10-03) and, by players, all the other add-ons (P141, N460). What opens it in the later add-ons is not in our sources | 24 August 2018 |
| **Practice** | the clock and the orders never end; chosen on the story map (News; for the add-ons no source says it in words) | 14 December 2018 |
| **Survival** | each dish served adds seconds to the clock; you play until it runs out. For all kitchens of the main game, of Surf 'n' Turf and of the first two seasons (News); whether for the later add-ons too is not said | 5 February 2019 |
| **Horde** | feed waves of monsters at the hatches before they break the castle; only in Night of the Hangry Horde and its winter kitchens | 13 June 2019 |

Practice and Survival are chosen **on the world map** with one button (Y on the pad, Ctrl on the keyboard; `014`, `056`). The map of the Spring Festival of 2020 still shows that button (`056`), so at least one more mode most likely exists there (guess). The arcade mode can draw levels from add-ons, even ones you don't own if someone in the group does (P132).

### Versus in detail

Orders of the red team hang at the top left, of the blue team at the top right; one clock (`037`). Points and penalties work as in the story (`038`). What makes it fun is being mean: throw rubbish into the other team's pots, steal ingredients, plates and even a finished dish and serve it yourself (P433, P434, P649). Six kitchens in the main game, two more in Surf 'n' Turf, "two of the best levels" (P514); N625 finds that few, even with every add-on. What we know of three of them stands in `02`. Online nearly nobody plays it (P132, P761).

### Horde in detail

Each hatch has its own monster with its own order. A yellow arrow shows which plate goes where. While a monster is not fed, it beats at its gate: a red "-2" flies up and the castle bar at the bottom shrinks (`049`). Fed monsters leave coins. Coins mend the castle or open short ways (News 2019-06-13). "Wave 1/5" counts at the bottom right. No stars to earn, only to hold out, "a breath of fresh air" for P254 (translated). A tip for two players in the last horde level: the server throws potato, tomato and cheese from the left; feed the pepper monster first, then the biggest, which needs two meals (P574).

## The first 15 minutes, step by step

1. **0:00** The shutter of a food truck rattles up: the title screen is part of the truck (`001`). Press a button, choose Story.
2. **0:01** Night, a graveyard, green mist. The Onion King has read from an old book and raised the Unbread, hungry slices of toast with red eyes (`007`, `008`).
3. **0:03** The tutorial, one small kitchen. You learn to pick up, chop, plate and serve. Players call it short and good (P411). It counts as a level: friends have tried to get four stars even there (P675). 86.4% of all owners finished it (Steam).
4. **0:06** The king sends you off to learn better recipes. You drive a small bus over a map that looks like a board game; clouds hide the rest (`014`).
5. **0:07** Level 1-1: a quiet sushi place. Fish, later shrimp: chop, plate, serve. The clock waits until the first dish.
6. **0:12** Results: three stars drop in, the king and his dog cheer. If you served two dishes in a row in the right order, a hidden Kevin level opens (P24), and the game doesn't say why.
7. **0:13** Level 1-2 and on: rice pots, seaweed, cucumber, first dirty plates, first fire.
8. **Soon after** the balloon kitchen that crashes in the middle of the level: the first big surprise (P334).

The minute marks are our estimate; the order of events comes from P214, P334, the pictures and the news.

## How the game teaches

- A **recipe card** on a blackboard shows every new dish in pictures before the level. It vanishes by itself, and one player says too soon (N94).
- The **ticket** repeats the recipe the whole time.
- The **waiting clock** gives room for the first try.
- The **level card** shows a picture of the kitchen and the scores (since 24 August 2018).
- **Practice** lets you try without a clock.
- No text explains tips, combos, throwing tricks or the hidden levels. Players write guides for each other (P24, P30, P98, P132, P699).

## Where tension, laughter and satisfaction come from

- **Tension:** the beeping. Several pots call at once, the clock's last thirty seconds bring faster music (P214, P900). One player was scared off for a long time by the "beep beep beep" of the pots (P349, translated).
- **Laughter:** other people. Somebody dashes, and you fly into the river with the burger. Somebody throws the finished dish into the bin. A cook stands locked in by fire and keeps chopping.
- **Satisfaction:** the moment when nobody shouts any more. Food flies, plates arrive, the coin burns at four times. P334: throwing and catching "allows for that feeling of success".
- **Relief:** results come fast, trying again costs seconds. Before February 2019 you had to go back to the map; then a replay button came (News 2019-02-05).
- **The wrong kind of tension:** waiting for a platform, losing a plate to the wind, a cook who jumps about because of the line. See `09`.

## Not for ours

The game has no gambling, no paid random boxes, no alcohol. Three things to note: portals and floating stairs are explained by a **wizard school**, and the Unbread are raised by reading a spell book: **not for ours**; a clean replacement is machinery (pneumatic tubes, lifts, a kitchen built by a mad inventor). The hot dogs and sausages may be pork: name them beef or chicken. The guests of the Hangry Horde are plain horror comedy and fine.
