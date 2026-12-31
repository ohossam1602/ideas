import sys; sys.path.insert(0,'/home/user/gmwork/games/067-overcooked-2/_work/tmp')
from edlib import run
g='01-gameplay.md'; f='02-content.md'
run([
(g,'"The game hasn\'t got its own servers", the makers wrote from February to July 2019, and in August 2019 that it all goes through Steam.',
   'The makers wrote from February to July 2019 that "the game hasn\'t got its own servers", and in August 2019 that it all goes through Steam.'),
(g,'from the bar beside the clock we reckon about 4:00 for most of the others and about 5:00 for the longest, the space whirlpool (`035`).',
   'from the bar beside the clock we reckon 3:30 to 4:00 for most of the others, a little over two minutes for the log rafts (`023`) and about 5:00 for the longest, the space whirlpool (`035`).'),
(f,'Names of single kitchens are not in our sources (the level list of a wiki exists, title only), so kitchens are called by number or by a name of our own with the mark °.',
   'Of all kitchens our sources name only two, both for versus and both in Chinese (see "Versus, add-ons and seasons" below); the level list of a wiki exists, title only. So kitchens are called by number or by a name of our own with the mark °.'),
(f,'| Kitchens with all add-ons and seasons up to spring 2020 | 130 | News 2020-04-16 |',
   '| Kitchens with all add-ons and seasons up to spring 2020 | 130, **without** the versus kitchens: 45 main game + 13 Surf \'n\' Turf + 15 Campfire + 20 Horde + 15 Carnival + 22 in four seasons (our sum; it fits exactly) | News 2020-04-16 and the posts of the add-ons |'),
(f,'so the full game has about 140 kitchens (our sum).','so the full game has 140 kitchens, and 148 with the eight for versus (our sum).'),
(f,'- **The bus.** An orange and white food truck, driven','- **The bus.** A small food truck in orange and cream, driven'),
(f,'in an order that our sources don\'t show. P349 calls the alien swamp the last stop.',
   '''in an order that our sources don't show. They stand round the room as sushi, balloon, hat on the left and cart, rocket, raft on the right.

**World 6 is the alien swamp.** Three players who finished it agree: P919 names the "swamp poison pool" as the ground of the cake level and of the levels before it, all at the end of the story (translated); P548 remembers "at the end the swamp with the cakes" (translated); N503 calls the swamp with the narrow sinking boards and the cakes the later part. N610 puts the honey cakes into the sixth world by number. (P349 lists the place last too.) Which world belongs to the wizard school, the mine and the raft stays open.

**Levels that change their place** are few: "about 3 of them the entire game" (N44). N36 counts levels that change two or three times in one round. P406 loves them and wishes for more; P141 calls the final level one long chain of scenes (translated in our words).'''),
(f,'| 1-1 | still sushi kitchen;','| 1-1 | still sushi kitchen, clock of 2:30 if it is the yard in `018` (guess);'),
(f,'for many the first wall; some online groups never got past it |','the first wall for one group (P349); another was stuck there online because of the loading fault, until one of them passed it alone (N63) |'),
(f,'| 3-5, 3-6 | first real quarrels; one player could not open 3-6 though 3-5 had two stars | not found | P391, N494, N954 |',
   '| 3-4 | from here on friends turn into enemies, says P786 as a joke | not found | P786 |\n| 3-5, 3-6 | first real quarrels; one player could not open 3-6 though 3-5 had two stars (perhaps only for want of stars, see `09`, point 15) | not found | P391, N494, N954 |'),
(f,'most likely the burrito kitchen in the mine (`028`) | not found | N134, N243, N548 |',
   'most likely the burrito kitchen in the mine (`028`); very hard on teamwork (P368), tiring to steer (N404); in September 2018 it could not be loaded online (N66) | not found | N134, N243, N548, N66, N404, P368 |'),
(f,'| 5-6 | the picture bends and swims in the middle of the level; nausea | 320/400/500 (3) | N383, N638, N918, P30 |',
   '| 5-6 | the picture bends and swims in the middle of the level; nausea. Perhaps the space whirlpool (`035`) is its second half: a swimming purple picture, and 130 coins there fit two dishes at 60 each, the value of the dishes in 5-6 (guess) | 320/400/500 (3), dishes at 60 | N383, N638, N918, P30; ?id=3514756827 |'),
(f,'| **6-6** | the last level, see below | 1,377 points were two stars (2 players) | N779 |',
   '| **6-6** | the last level, see below: only the last dish counts | 1,377 points would have been two stars (number of players not named), but the level did not count | N779 |'),
(f,'| **Swamp rafts with belts** | two dark rafts with lanterns; belts bring plates over the water | chips, chicken and chips, salad | `024` |',
   '| **Swamp rafts with belts** | two dark rafts that never touch in the picture, with lanterns; above lettuce, tomatoes, sink and fryers, below chicken, potatoes, plates and the hatch. On each raft a belt runs along the edge and **ends in a bin**: what lies on it is thrown away unless somebody takes it off | chips, chicken and chips, salad | `024` |'),
(f,'| **Wizard school, pizza hall** | two floors joined by one stair, two ovens in the middle | pizza | `031`, `032` |',
   '''| **Wizard school, pizza hall** | two floors joined by one stair, two ovens in the middle | pizza | `031`, `032` |
| **Wizard school, pasta hall** | rooms on both sides of a deep channel of coloured mist: at the top right the pots, at the bottom right pasta, mushrooms, dirty plates and bin, the sink between them; on the left pans, tomatoes and meat (half hidden by a bug in our picture). In the channel a strip of wood one tile wide, a bridge or a row of tables, and on each side of it a square platform; **four green joysticks**, one in each corner, most likely move the platforms (guess) | pasta with mushroom, tomato or meat | `036` |'''),
(f,'| **Town road** | cars run through the kitchen, no lamp warns; tables move, wind blows | not found | N403, N492, N746 |',
   '| **Town road** | cars run through the kitchen, no lamp warns; tables move, wind blows; a run-over cook loses the dish (P676) | not found; P214 jokes about sushi on the road | N403, N492, N746, P676 |'),
(f,'| **Alien swamp** | red islands','| **Alien swamp (world 6)** | red islands'),
(f,'| **Space whirlpool** | pieces of black floor and counters drift apart and together in a purple vortex | pasta | `035` |',
   '| **Space whirlpool** | four or five pieces of black floor drift apart and together in a purple vortex: a row of crates with two hobs, a block with pans and boards, the hatch with bin and extinguisher, the sink alone. In two pictures the same tables stand in other groups | pasta with tomato, mushroom or meat | `035`, ?id=3525613420 |'),
(f,'| not found (N95 may speak of an add-on) | N95, P334, P607 |',
   '| not found (N95 wrote in April 2019 and P607 after 5.8 hours of play, so most likely both mean the main game: guess) | N95, P334, P607, P786 |'),
(f,'## The final level, 6-6\n\n- One clock of **fifteen minutes** (N489, N779, N949) and several kitchens after each other (N44, N368). That the space whirlpool (`035`) belongs to it is a guess.\n- The very last dish must be served. If it is not, there are **no stars at all**, even with 1,377 or 1,500 points (N489, N779).',
   '''### Versus, add-ons and seasons

Read from the pictures; no source describes these kitchens in words. The two Chinese names stand on the result pages of versus rounds.

| Place ° | Belongs to | Layout and trouble | Dishes seen | Picture |
|---|---|---|---|---|
| **Alien planet, two halves** | versus | the upper half for red, the lower for blue, one the mirror of the other: hatch on the left, pans and pots on the right. Between them one shared belt comes out of a box with raw meat and pasta on it and **ends in a bin**; both teams reach it over their boards | pasta with tomato, meat or mushroom | `037` |
| \"吃不停矿井\" (about: Non-stop Eating Mine°) | versus | only the result page is known: 11 and 4 orders | dishes at 80 points | `038` |
| \"吞咽激流\" (about: Gulping Rapids°) | versus | only the result page is known: 5 and 3 orders, four lost on each side | dishes mostly at 40 points | ?id=3781700952 |
| **Tree house** | Campfire Cook Off | one large wooden floor; in the middle a core with four ovens and tables all round, a chopping board in each of the four corners, sink far left, hatch far right; olives and tomatoes in crates, cooks with backpacks | pizza, with and without olives | `045`, ?id=3724269676 |
| **Forest clearing at night** | Campfire Cook Off | cut in two by a long table: on the left the hatch, chocolate, logs and the axe; on the right four campfires, marshmallows, sink and dirty plates. So everything is handed over the table | s'mores, with and without chocolate | `046` |
| **Snowy castle yard** | horde kitchen of Winter Wonderland | four monster hatches: two at the back, one at each side; ovens at the back, five crates along the left wall, boards along the right; in the middle a small court with plates behind two spiked gates, most likely a short way to buy open (guess) | roast beef or roast chicken with vegetables | `049` |
| **Fair with an ice channel** | Winter Wonderland, circus | two snowfields with drifting ice blocks between them: on the left crates, boards, three mixers and the cannon, on the right pans, ovens, sink and hatch; a portal on each side | strawberry and chocolate pancakes | `051` |
| **Camp on two floors** | Winter Wonderland, camp | wooden floor above with the hatch, snow below with crates, boards and sink; between them a wall of four mixers and three ovens; stairs at both ends; oranges in backpacks | mince pies, Christmas pudding | `052` |
| **Snowy circus yard** | Winter Wonderland, circus | one open yard between straw bales: three hobs at the back, milk and chocolate on the left, marshmallows on the right, a long table with a green button in the middle, cream machine, hatch in front | hot chocolate: plain, with marshmallow, with cream, with both | `053` |
| **Dragon courtyard** | Spring Festival | red yard, everything in long rows; between the row of pots and the row of boards **the dragon runs**, so the way across is closed for a while | sushi, two fruit platters | `057` |
| **Garden with a ditch** | Spring Festival | a ring way round a fenced ditch; a floor fire in each of four corners, two or three huge pots that are carried round it; hatch at the back, sink in front | hot pots with prawn or meat | `058` |
| **Bridge between two shores** | Spring Festival | the tools stand on the bridge (boards, four mixers, steamers), crates in front of it; hatch on the left shore, sink on the right one; a green button on each shore (what they move does not show) | dumplings with meat or carrot, steamed fish | `060` |
| **Swimming pool** | Suns Out Buns Out | crates, boards, sink and hatch stand on the edge, where nobody can walk; all cooks stand on **one platform with a joystick** that swims from side to side; fireworks at two edges | summer salad: corn, cucumber, lettuce, tomato, onion | `062`, `063` |
| **Parade street** | Suns Out Buns Out | wooden floats on a road, with gaps between them; boards and the sauce machine on one, pans on the next; fireworks beside the tables | hot dogs, summer salad, ice cream float | `064`, `065` (close views only) |

## The final level, 6-6

- **A race, not a hunt for points.** One clock of **fifteen minutes** (N489, N779, N949) and several kitchens after each other (N44, N368, P141). The very last dish must be served, and then the level is over: N80 finished \"with several minutes left on the clock\". So the clock is a limit for a row of dishes; that this row is fixed is our conclusion.
- **Without the last dish the level does not count**, whatever the points. N489 had over 1,500 and not even one star, twice; N779 had 1,377, enough for two stars, and still did not pass. The game does not say so: N489 had to look it up.
- The space whirlpool (`035`) most likely does not belong to it: its clock shows 3:45 with about three quarters of the bar left, so that level lasts about five minutes (our reckoning; ?id=3525613420 with 3:04 gives the same).'''),
(f,'- Dishes seen by players: steamed carrots that would not go into the steamer (N949).',
   '- Dishes named by players: something steamed with chopped carrots, which would not go into the steamer (N949); most likely honey cake: \"to pass the last small level\" one must know that the oven of the sixth world refuses every cake without honey (N610, translated in our words, written as a joke).'),
(f,'The Unbread are not in it. Eight early reviews call it a let-down:','The Unbread are not in it. Eight reviews, seven of them from 2018, call it a let-down:'),
(f,'| **Cakes** | honey; chocolate; carrot | mix flour, egg, honey (+ chopped chocolate or carrot), bake |',
   '| **Cakes** | honey; chocolate; carrot | mix flour, egg, honey (+ chopped chocolate or carrot), bake; without honey the oven does not take it (N610) |'),
(f,'a chopped potato can go on a plate with tomato or cheese (P30);','a chopped potato can be joined with tomato or cheese without any plate (P30);'),
(f,'| Belt | carries things, or cooks | changes direction | `024` |','| Belt | carries things, or cooks | changes direction; may end in a bin | `024`, `037` |'),
(f,'| Too Many Cooks (order bonus, later for sale; price not found) |','| Too Many Cooks (pre-order gift, later for sale; price not found) |'),
(f,'Seen or named: "OK!" (`012`), hello (P30), an angry face','Seen or named: "OK!" (`012`, P377), "We did it!" and "Well played" (`017`, translated), hello (P30, P31, P377), an angry face'),
(f,'### 1. Too Many Cooks (order bonus, August 2018)','### 1. Too Many Cooks (pre-order gift, August 2018)'),
(f,'1 Kevin level, 3 chefs, own achievements.','1 Kevin level, 3 chefs, own achievements.\n- A New Game+ of its own: the fourth star opens when all its kitchens have three stars (News). The later add-ons have fourth stars too (P141 reached them all by October 2019; N460), but what opens them is not in our sources.'),
(f,'| Online | none | yes, peer to peer | yes, for both games\' levels |','| Online | none | yes, peer to peer; over servers of Team17 and Amazon only in trials and on the side branch (see `09`, point 1) | yes, for both games\' levels |'),
(f,'| Levels | not in our sources | about 140 | 200 and more |','| Levels | fewer than this one (N64); number not in our sources | 140 | 200 and more |'),
(f,'Names of the kitchens; layouts and scores of about half of the levels;','Names of the kitchens, except two for versus; layouts and scores of about half of the levels; five of the eight versus kitchens; kitchens of Surf \'n\' Turf, Carnival and Moon Harvest in pictures;'),
])
