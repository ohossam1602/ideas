import sys; sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
O='00-overview.md'; G='01-gameplay.md'; C='02-content.md'; P='03-progression-and-economy.md'; S='05-story-and-characters.md'; K='07-controls-and-interface.md'; L='08-what-players-liked.md'; D='09-what-players-disliked.md'; R='10-similar-games.md'; I='11-how-ours-could-be-better.md'; Q='12-sources.md'; X='images/index.md'
apply([
(P,'- Some recipes come at once with the thing, some with Brainpower, some with a chip in the shop, some from notes (boss lures), some with a level of coziness (P390 of 01, section 10).\n',
'''- Recipes come in six ways: at once with the analysed thing; with a level of Brainpower; in the shop, whose shelf grows with each BURG.L chip brought back (P151, P222); from notes (boss lures, P498); from finds such as Duper Discs and keycards; with a level of coziness (news, 2023-04-25).

**What opens what** (all links that the posts and reviews name; the full list of chips and goods was not found):

| Goods | Opened by | Source |
|---|---|---|
| Better shovel ("Acorn Shovel+"), pebblet foundation | the "Stained" BURG.L chip, prize of the riddle task "Cold Blooded" (September 2020); a chip called "Paint Can" gave the same two up to 0.10; how it is since 0.11 is not said | news, 2020-09-04, 2021-10-21 |
| Ladders | chip of the Hedge | news, 2021-04-27 |
| Curved grass and stem walls and floors, curved railings | chip of the Pond | news, 2021-04-27 |
| Mushroom brick, Grinder, Oven | chips in the Haze Lab | news, 2021-06-30 |
| Pebblet and Pollen Turret | a chip, which one is not said; since 0.13.1 an earlier one, with cheaper parts | news, 2022-05-18 |
| Cookery | "Cooking 101", one of the first goods, to be had as soon as the shop terminal is reached | news, 2022-08-25 |
| Zip line | shop, 7,500 Raw Science in 2021 | N190 |
| Super Duper | the first Duper Disc switches it on, further discs open the higher tiers | news, 2023-04-25 |
| ZIP.R | keycard of the Assistant Manager opens its room in the Oak Lab | news, 2022-12-08 |
| Up to five mutations at once | milk molars, spent at the shop terminal | news, 2023-04-05 |
| Mutation Daredevil | bought | news, 2020-10-09 |
| Decorations, emotes, mutation Hauling Hero | the five levels of coziness | news, 2023-04-25, 2023-05-10 |
| Holiday Tree, wreath; May signs; Scarecrow | shop, only in December, May, October; what is bought stays | news, 2022-12-08, 2023-05-03, 2024-10-28 |
| Yoking Station, teleporter, last weapons | shop in New Game+ (section 9) | news, 2024-04-05; P735, P706 |

- One player brought home the chip of the wood pile and got no recipe for it: a fault or a gap that nothing on the screen explains (N852, January 2026).
'''),
(P,'3. The best months on Steam follow large additions: November 2020 (Koi Pond, 95 %), November 2022 (after 1.0, 94 %), May 2023 (Super Duper and new boss, 92 %). The weak ones lie in dry times without news, as August and September 2021 or April 2022 (82 %), and at the release itself (October 2022, 83 %), when many new players met the login fault (link is a guess; Steam history).',
'3. The best months on Steam: November 2020 (96 %, Koi Pond), November 2022 (94 %, the month after 1.0), November 2023 (93 %, Playgrounds), and with 93 % also November 2024, June and July 2025, which had no large addition. So additions help, but they don\'t explain all; four times it is November, the month of the autumn sale (link is a guess; for 2022 the sale is proven: news, 2022-11-22). The weak ones: July 2020 (82 %, first days), August and September 2021 and April 2022 (83 %, long waits between updates), October 2022 (84 %, release, when many new players met the login fault: guess) and December 2026 (84 %). (Steam history, our rounding.)'),
(O,'| Best months on Steam | November 2020: 95 %; November 2022: 94 % | review history, Steam |','| Best months on Steam | November 2020: 96 %; November 2022: 94 %; four more months with 93 % (03, section 11) | review history, Steam |'),
(O,'| Worst months | 82 to 83 % in July 2020,','| Worst months | 82 to 84 % in July 2020,'),
(O,'| All achievements | 283 hours (P579), about 520 hours (P394) | players |','| All achievements (one round of New Game+ is needed: P710, P762, P930) | second playthrough alone about 70 hours (P710); in all 172 (P762), 283 (P579), about 520 (P394) | players |'),
(K,'| Bar at the bottom | 1 to 8 |','| Unknown | V, shown at the left end of the bar (perhaps "look" or "other bar": guess) | – | picture 013 |\n| Bar at the bottom | 1 to 8 |'),
(K,'| Walk, jump, run, crouch | WASD, space, shift, ctrl (guess) | sticks (guess) | – |','| Run | shift | – | P147 |\n| Walk, jump, crouch | W proven (N684), the rest A, S, D, space, ctrl (guess) | sticks (guess) | – |'),
(K,'| Map, bag, making | own keys, not proven | – | – |','| Bag, making, data and the other pages | Tab; it opens the page one had last, not always the bag | – | N208, N864 |\n| Map | own key, not proven | – | – |'),
(D,'**Repaired?** Partly: Super Duper, building from chests, cheaper armour in 1.4.7.','**Repaired?** Partly: Super Duper, building from chests; for New Game+ all armour up to level 15 since 1.4.7.'),
(D,'Three points can\'t be watched by one (N750, N858, N984).','Three points can\'t be watched by one (N750, N858, N984), and nothing built shoots by itself: a turret needs a player in its seat (N541; news, 2025-04-09), so a lone defender has only walls and traps (N941).'),
(D,'Weapons of loop 4 come after the fun is over (N628).','Weapons of loop 4 come after the fun is over (N628). Since 1.4.7 every armour can be raised to level 15 and infused attacks hurt buildings less; yet P762 (June 2025) still dies in three or four blows in heavy armour.'),
(D,'**Why:** two of four loops have new content, the rest is stretched.','**Why:** each of the first four loops opens something (trinkets, teleporter, last goods of the shop, infused weapons: 03, section 9), but always one piece for a whole new playthrough with the same errands (P706, N831); after loop 4 nothing new is named.'),
(D,'| 1.2 to 1.2.5, 2023 | every trick against the last boss closed (P579) |','| 1.2 to 1.2.5, 2023 | every trick against the Infected Broodmother closed (P579) |'),
(R,'| Ark | 25 | taming, large beasts | riding, more creatures | polish, goal |','| Ark | 25 | taming, large beasts | more creatures, tamed beasts that fight along | polish, goal |'),
(R,'- **Lesson:** people want to ride. The second Grounded answered that.','- **Lesson:** people want to ride and to have a strong animal beside them (wishes in 09: P9, P316, N745, P844). The second Grounded answered that.'),
(I,'What is broken stays as a ghost with half of its material beside it. Can be switched off without loss. (answers 09-11)','What is broken stays as a ghost with half of its material beside it. Traps, nets and throwers work by themselves once they are set and wound up; nobody has to sit in them, so one person can guard two doors. Can be switched off without loss. (answers 09-11, 09-12)'),
(I,'A thin coloured line shows from which foot each part hangs;','A thin coloured line shows from the first plank on, not only when the house is ready, from which foot each part hangs;'),
(Q,'| Teleporter | from loop 2: P735 | after loop 3: P844 | both, 03 |','| Teleporter | from loop 2, the third playthrough: P735; "after the third playthrough" (translated): P844 | from the second playthrough: N745, who had only read it on the web | loop 2, 01 and 03 |\n| "4" for the infused weapons | loop 4, the fifth playthrough: P600, P735, P781, N684 | "4", either count: N628 | loop 4, 01 and 03 |\n| Last loop that grows | the ninth playthrough: P680 | loop 20 seen: P677; levels past 10 shown: news, 2025-04-17 | open, 01 |\n| Does the game show what bears a house? | yes: P170, news 2023-12-14, 2024-04-29 | too late or on an odd part: N939, N883 | both, 01 and 09 |'),
])
