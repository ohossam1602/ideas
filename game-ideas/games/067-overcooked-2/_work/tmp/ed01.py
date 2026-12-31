import sys; sys.path.insert(0,'/home/user/gmwork/games/067-overcooked-2/_work/tmp')
from edlib import run
g='00-overview.md'; f='01-gameplay.md'
run([
(g,'November 2018, June and July 2019 had two to eight times as many reviews as the months around them, so','November 2018, June and July 2019 had three to eight times as many reviews as October and December 2018, May and August 2019, so'),
(f,'A level is one kitchen and one clock. Usual length: three to five minutes (P141); the final level runs fifteen (N489, N779, N949). When the clock reaches zero, a big banner says that the time is up (`033`) and the points are counted. There is no other way to lose: even the worst round ends with a score, only without stars.',
 '''A level is one kitchen and one clock. Usual length: two and a half to five minutes. Full clocks in our pictures show 2:30 (the first sushi yard, `018`), 3:30 (`031`, `046`) and 4:00 (`045`, `051`); from the bar beside the clock we reckon about 4:00 for most of the others and about 5:00 for the longest, the space whirlpool (`035`). P141 says three to five minutes, P151 three to four. The final level has fifteen (N489, N779, N949).

**In an ordinary kitchen** the round always runs until the clock reaches zero. Then a big banner says that the time is up (`033`) and the points are counted. You cannot lose earlier: even the worst round ends with a score, only without stars.

**Three kinds of kitchen follow other rules:**

| Where | How it is won | How it is lost |
|---|---|---|
| The final level, 6-6 | the very last dish must be served; then the level is over, even with minutes left on the clock (N80). So it is a race through a row of dishes, not a hunt for points until zero (that the row is fixed is our conclusion) | the fifteen minutes run out before the last dish: the level does not count, whatever the points (N489 with over 1,500, N779 with 1,377) |
| Horde | feed all waves; no stars to earn (P254) | the monsters break the castle (News 2019-06-13; that an empty castle bar ends the round is our reading of `049`) |
| Survival | no end to reach, only a longer time: each dish adds seconds (News 2019-02-05) | the clock runs out |'''),
(f,'| Fourth star | New Game+: only after the whole story is finished, and only with a new round. A score that was high enough before does not count (N962, P254) |',
 '| Fourth star | New Game+: in the story it opens when all story levels are finished (News 2018-08-24), in Surf \'n\' Turf when all its kitchens have three stars (News 2018-10-03). Only a new round counts, not a score that was high enough before (N962, P254) |'),
(f,'P26 speaks of a "fixed order queue"; N962 says order and make-up of the dishes differ every time. Not settled.',
 'P26 speaks of a "fixed order queue" (August 2018); N962 says order and make-up of the dishes differ every time (2026), and N147 calls some levels strongly dependent on foods handed out at random (2020, translated in our words). Not settled.'),
(f,'| Value of a dish | by number of steps: 20 for the simplest dish in 1-1, 40 to 60 in worlds 1 and 2, 80 to 90 in the middle, 100 and more in world 6 | `016`, `017`, `040`, our reckoning from the result sheets |',
 '| Value of a dish | by the dish, not by the world: 20 for the simplest one in 1-1; on average 70 in 2-2, 60 in 2-3, 90 in 3-3, 60 in 5-6, 100 in 6-3; in two versus kitchens 40 and 80; 116 in an add-on kitchen. More steps most likely bring more (guess) | our reckoning from the result sheets: `016`, `017`, `038` to `042` and five sheets that were not kept (addresses in `12`) |'),
(f,'| Wrong dish | not paid; a dish with a double ingredient is not accepted | P338 |',
 '| Wrong dish | not paid; a dish with a double ingredient is not accepted. P29 says that points are even taken off for a wrong, missing or extra ingredient; no picture shows such a line on the result sheet | P338, P29 |'),
(f,'(P98, P223, P338, P574, N51). It is meant as time to learn.','(P98, P223, P338, P574, N51). P98 met it mainly in levels with an oven or a grill; `018` shows it in the first sushi yard too. It is meant as time to learn.'),
(f,'| **Bake** | Cake mix or a finished raw pizza into the oven | same |',
 '| **Bake** | Cake mix or a finished raw pizza into the oven | same. The oven does not take a mix that is no recipe: in world 6 a cake without honey is refused (N610, written as a joke) |'),
(f,'| Platform with a joystick | one cook steers, the others ride along and cook | `028`, `062`; 5-3',
 '| Platform with a joystick | one cook steers, the others ride along and cook; one kitchen has four joysticks (`036`) | `028`, `036`, `062`; 5-3'),
(f,'| Conveyor belts | carry food or people; some change direction | `013` (4-5, a ring of belts), `024`, `027`;',
 '| Conveyor belts | carry food or people; some change direction; some end in a bin, so whatever lies on them too long is lost (`024`, `037`) | `013` (4-5, a ring of belts), `024`, `027`, `037`;'),
(f,"| Who is the host | the host's computer holds the game; the others are connected to it directly (peer to peer), without a server of the makers | News 2018-08-20, the makers' answer to N90, P349 |",
 '''| Who is the host | the host's computer holds the game; the others are connected to it directly (peer to peer). \"The game hasn't got its own servers\", the makers wrote from February to July 2019, and in August 2019 that it all goes through Steam. It is still so in the main version (N714 in 2024, N867 in 2026) | News 2018-08-20, the makers' answers to N90, N99 to N120 and N123 |
| The way over servers | tried by the makers, and worse for the players. One update let everybody connect to Team17's servers instead of the host: \"the experience of all players\" got worse, and even guests with a good line began to drift (P349, translated); most likely June 2021 or May 2022, both taken back after days (guess). In the side branch for crossplay the sessions are hosted by GameLift, a service of Amazon, next to Team17's own system T17OS and direct connections (News 2022-01-19). N867 (January 2026) finds the play over Team17's server hopeless | P349, News 2022-01-19, N867 |'''),
(f,'| **New Game+** | a fourth star for every level | 24 August 2018 |',
 '| **New Game+** | a fourth star for every level; story, Surf \'n\' Turf (News 2018-10-03) and, by players, all the other add-ons (P141, N460). What opens it in the later add-ons is not in our sources | 24 August 2018 |'),
(f,'| **Practice** | the clock and the orders never end | 14 December 2018 |','| **Practice** | the clock and the orders never end; chosen on the story map (News; for the add-ons no source says it in words) | 14 December 2018 |'),
(f,'| **Survival** | each dish served adds seconds to the clock; you play until it runs out | 5 February 2019 |',
 '| **Survival** | each dish served adds seconds to the clock; you play until it runs out. For all kitchens of the main game, of Surf \'n\' Turf and of the first two seasons (News); whether for the later add-ons too is not said | 5 February 2019 |'),
(f,'Practice and Survival are chosen **on the world map** with one button (Y on the pad; `056`).',
 'Practice and Survival are chosen **on the world map** with one button (Y on the pad, Ctrl on the keyboard; `014`, `056`). The map of the Spring Festival of 2020 still shows that button (`056`), so at least one more mode most likely exists there (guess).'),
(f,'Six kitchens in the main game, two more in Surf \'n\' Turf, "two of the best levels" (P514). Online nearly nobody plays it (P132, P761).',
 'Six kitchens in the main game, two more in Surf \'n\' Turf, "two of the best levels" (P514); N625 finds that few, even with every add-on. What we know of three of them stands in `02`. Online nearly nobody plays it (P132, P761).'),
])
