# Bakery Simulator: counts of the reviews (second repair, 2026-12-26)

**Base.** All 2,520 Steam reviews we hold (list of 2026-12-25), each read in full: 786 bad ones with usable text (N1 to N786), 1,425 good ones with usable text (P1 to P1425) and 309 with only a word, a number or a sign. These 309 had no number; here they are called M1 to M309 in the order of the list (M1 to M75 bad, M76 to M309 good). They are counted apart and are not part of any figure in 08 and 09.

**How it was counted.** Each review got a code for every point it names, whether the mark is good or bad. A code is given only for what the review says, not for what can be guessed. "Bad game" without a reason gets no point. Joke-only reviews have a code of their own and belong to no point. One review can stand under many points, so the figures must not be added up. The figures come from the code lists by script.

**How sure.** One reader gave the codes. In the third check a second reader read 719 of the reviews in full and changed the codes of 69 (`checks/013-3.md`). A word search in many languages was laid over them for calm, driving, price, translation, dizziness, support, addiction, music and sounds, spices, speed, graphics, lost progress, repetition and bakers; every hit without a code was looked at again, and eight codes were changed (for example P1045 and N387, whose carts freeze the picture). A second reader would draw some borders differently, so a difference of a few reviews between two points means nothing.

**Texts that are no independent witnesses.** They are counted like all others, but should not carry a statement alone: P1190 repeats the text of P60 and that of N304; P401 repeats sentences of GameGrin and Indie Game Reviewer; P544, P778 and P1277 share one text; P1300 is nearly word for word a translation of P1249; P704 says that its text was made by a machine, and P72, P712, P1197 and P1395 read like that.

**Hours and dates** belong to the day the review was first written. Some texts were changed later (for example P26, P33, P54, P87, P146), so "after X hours" is the time of the first text.

Rules for all codes: `tmp/r2/scheme.md`. Codes of each review: `tmp/r2/codes-neg.tsv`, `tmp/r2/codes-pos.tsv`.

## All points in figures

Good reviews of the 1,425, bad reviews of the 786. "Short" is the number among the 309 short ones.

| Point | Bad | Share of bad | Good | Share of good | Short |
|---|---|---|---|---|---|
| 09-1 Faults | 519 | 66.0 % | 560 | 39.3 % | 44 |
| - things fly, stick or vanish | 156 | 19.8 % | 149 | 10.5 % | 1 |
| - crash, freeze, does not start | 111 | 14.1 % | 43 | 3.0 % | 6 |
| - with 09-2 (any fault or lost work) | 545 | 69.3 % | 569 | 39.9 % | 47 |
| 09-2 Thrown back, lost work | 123 | 15.6 % | 86 | 6.0 % | 4 |
| - thrown back to an older bakery | 87 | 11.1 % | 70 | 4.9 % | 0 |
| - lost save, level, orders or money | 53 | 6.7 % | 18 | 1.3 % | 4 |
| 09-3 Driving | 104 | 13.2 % | 188 | 13.2 % | 0 |
| 09-4 Tutorial or new game blocks | 93 | 11.8 % | 29 | 2.0 % | 0 |
| 09-5 Left alone by the studio | 122 | 15.5 % | 36 | 2.5 % | 0 |
| 09-6 Always the same, soon at the end | 98 | 12.5 % | 200 | 14.0 % | 4 |
| - always the same | 70 | 8.9 % | 104 | 7.3 % | 4 |
| - nothing left, too short, no aim | 40 | 5.1 % | 120 | 8.4 % | 0 |
| 09-7 Exact clicking, clumsy handling | 65 | 8.3 % | 52 | 3.6 % | 1 |
| - exact clicking | 31 | 3.9 % | 30 | 2.1 % | 0 |
| - handling clumsy in general | 37 | 4.7 % | 25 | 1.8 % | 1 |
| 09-8 Not explained | 64 | 8.1 % | 123 | 8.6 % | 2 |
| 09-9 Huge orders by hand | 12 | 1.5 % | 71 | 5.0 % | 0 |
| - orders too big for hand work | 10 | 1.3 % | 60 | 4.2 % | 0 |
| - miss a bagel or pretzel machine | 5 | 0.6 % | 25 | 1.8 % | 0 |
| 09-10 Blur, dizzy, narrow view | 35 | 4.5 % | 29 | 2.0 % | 1 |
| 09-11 No shop of your own | 18 | 2.3 % | 42 | 2.9 % | 0 |
| - say it without blame (not counted in the point) | 0 | 0.0 % | 13 | 0.9 % | 0 |
| 09-12 Translation | 39 | 5.0 % | 58 | 4.1 % | 4 |
| 09-13 Money | 7 | 0.9 % | 22 | 1.5 % | 0 |
| - stuck without money | 4 | 0.5 % | 5 | 0.4 % | 0 |
| - too much money, too fast | 3 | 0.4 % | 18 | 1.3 % | 0 |
| 09-14 Too simple for people who know bread | 33 | 4.2 % | 36 | 2.5 % | 0 |
| - steps missing or baking not real | 17 | 2.2 % | 16 | 1.1 % | 0 |
| - shaping puzzles weak | 19 | 2.4 % | 21 | 1.5 % | 0 |
| 09-15 Missing comfort | 69 | 8.8 % | 50 | 3.5 % | 0 |
| - no cloud save | 8 | 1.0 % | 4 | 0.3 % | 0 |
| - keys, mouse speed | 16 | 2.0 % | 4 | 0.3 % | 0 |
| - small text | 4 | 0.5 % | 3 | 0.2 % | 0 |
| - units | 6 | 0.8 % | 1 | 0.1 % | 0 |
| - gamepad | 2 | 0.3 % | 5 | 0.4 % | 0 |
| - play without the clock | 2 | 0.3 % | 3 | 0.2 % | 0 |
| - other comfort | 35 | 4.5 % | 33 | 2.3 % | 0 |
| 09-16 Not worth the full price | 105 | 13.4 % | 94 | 6.6 % | 0 |
| 09-17 Room badly laid out | 10 | 1.3 % | 16 | 1.1 % | 0 |
| 09-18 Slow and stuttering (new) | 71 | 9.0 % | 74 | 5.2 % | 3 |
| 09-19 Too easy, too few orders (new) | 30 | 3.8 % | 26 | 1.8 % | 0 |
| - too easy | 16 | 2.0 % | 13 | 0.9 % | 0 |
| - too few orders a day, slow start | 15 | 1.9 % | 14 | 1.0 % | 0 |
| 09-20 Feels unfinished (new) | 34 | 4.3 % | 15 | 1.1 % | 0 |
| **Complaints and wishes without a point of their own** | | | | | |
| - more content | 11 | 1.4 % | 86 | 6.0 % | 0 |
| - cakes, biscuits, icing | 3 | 0.4 % | 25 | 1.8 % | 0 |
| - playing together | 2 | 0.3 % | 14 | 1.0 % | 1 |
| - employees | 2 | 0.3 % | 10 | 0.7 % | 0 |
| - own recipes, more freedom | 8 | 1.0 % | 19 | 1.3 % | 0 |
| - people, weather, day and night outside | 1 | 0.1 % | 8 | 0.6 % | 0 |
| - photo mode, closer look | 0 | 0.0 % | 3 | 0.2 % | 0 |
| - time pressure too hard | 5 | 0.6 % | 8 | 0.6 % | 0 |
| - poor graphics | 6 | 0.8 % | 9 | 0.6 % | 0 |
| - music or sound bad | 5 | 0.6 % | 4 | 0.3 % | 0 |
| - automation takes the play away | 3 | 0.4 % | 10 | 0.7 % | 0 |
| - tutorial wordy or tedious | 10 | 1.3 % | 1 | 0.1 % | 0 |
| - achievement does not open | 10 | 1.3 % | 16 | 1.1 % | 0 |
| - no story, no people | 1 | 0.1 % | 9 | 0.6 % | 0 |
| - a patch made it worse | 8 | 1.0 % | 0 | 0.0 % | 0 |
| - too much waiting | 2 | 0.3 % | 0 | 0.0 % | 0 |
| - no fun, no reason given | 26 | 3.3 % | 5 | 0.4 % | 12 |
| 08-1 The work itself | 38 | 4.8 % | 132 | 9.3 % | 7 |
| 08-2 Calm | 20 | 2.5 % | 227 | 15.9 % | 6 |
| 08-3 From two hands to a factory | 14 | 1.8 % | 140 | 9.8 % | 0 |
| - machines take the play away (the "but") | 3 | 0.4 % | 10 | 0.7 % | 0 |
| 08-4 Watching dough become bread | 5 | 0.6 % | 74 | 5.2 % | 0 |
| - look of dough, bread, oven | 5 | 0.6 % | 57 | 4.0 % | 0 |
| - makes hungry, makes you want to bake | 0 | 0.0 % | 25 | 1.8 % | 0 |
| 08-5 Many recipes | 4 | 0.5 % | 54 | 3.8 % | 0 |
| 08-6 Several orders | 4 | 0.5 % | 26 | 1.8 % | 0 |
| 08-7 Secret spice | 3 | 0.4 % | 18 | 1.3 % | 0 |
| 08-8 Clients give something back | 0 | 0.0 % | 7 | 0.5 % | 0 |
| 08-9 Forgiving | 3 | 0.4 % | 23 | 1.6 % | 0 |
| 08-10 True to life | 3 | 0.4 % | 91 | 6.4 % | 0 |
| - writer works or worked in a bakery or pastry trade (any verdict) | 2 | 0.3 % | 17 | 1.2 % | 0 |
| 08-11 Easy to finish completely | 5 | 0.6 % | 65 | 4.6 % | 0 |
| 08-12 The price in a sale | 14 | 1.8 % | 160 | 11.2 % | 1 |
| - price found fair without speaking of a sale (not counted in the point) | 1 | 0.1 % | 37 | 2.6 % | 1 |
| 08-13 Small sounds and jokes | 3 | 0.4 % | 15 | 1.1 % | 1 |
| - music praised (not counted in the point) | 5 | 0.6 % | 21 | 1.5 % | 0 |
| 08-14 Silly driving | 14 | 1.8 % | 69 | 4.8 % | 0 |
| 08-15 A studio that listened | 3 | 0.4 % | 32 | 2.2 % | 0 |
| 08-16 Good to look at (new) | 20 | 2.5 % | 84 | 5.9 % | 0 |
| 08-17 Hours fly by (new) | 11 | 1.4 % | 95 | 6.7 % | 7 |
| 08-18 Easy to learn (new) | 4 | 0.5 % | 73 | 5.1 % | 2 |
| 08-19 The idea (new) | 82 | 10.4 % | 38 | 2.7 % | 0 |
| **Praise without a point of its own** | | | | | |
| - good or fun in general | 209 | 26.6 % | 1130 | 79.3 % | 141 |
| - faults are funny | 2 | 0.3 % | 8 | 0.6 % | 0 |
| - menus praised | 0 | 0.0 % | 7 | 0.5 % | 0 |
| **No point possible** | | | | | |
| - joke or groan only | 3 | 0.4 % | 61 | 4.3 % | 4 |
| - nothing that can be coded | 2 | 0.3 % | 20 | 1.4 % | 78 |

## By year of the first text

Number and, behind it, the share of all reviews of that column.

| Point | bad 2022 | bad 2023 | bad 2024 | bad 2025 | bad 2026 | good 2022 | good 2023 | good 2024 | good 2025 | good 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| **All reviews with usable text** | 141 | 131 | 214 | 156 | 144 | 397 | 220 | 379 | 243 | 186 |
| 09-1 Faults | 84 (60 %) | 89 (68 %) | 136 (64 %) | 110 (71 %) | 100 (69 %) | 134 (34 %) | 88 (40 %) | 150 (40 %) | 104 (43 %) | 84 (45 %) |
| - things fly, stick or vanish | 29 (21 %) | 25 (19 %) | 41 (19 %) | 30 (19 %) | 31 (22 %) | 34 (9 %) | 25 (11 %) | 50 (13 %) | 21 (9 %) | 19 (10 %) |
| - crash, freeze, does not start | 22 (16 %) | 17 (13 %) | 36 (17 %) | 15 (10 %) | 21 (15 %) | 22 (6 %) | 2 (1 %) | 12 (3 %) | 4 (2 %) | 3 (2 %) |
| 09-2 Thrown back, lost work | 18 (13 %) | 20 (15 %) | 29 (14 %) | 32 (21 %) | 24 (17 %) | 17 (4 %) | 13 (6 %) | 26 (7 %) | 16 (7 %) | 14 (8 %) |
| - thrown back to an older bakery | 10 (7 %) | 11 (8 %) | 25 (12 %) | 24 (15 %) | 17 (12 %) | 10 (3 %) | 9 (4 %) | 23 (6 %) | 14 (6 %) | 14 (8 %) |
| - lost save, level, orders or money | 9 (6 %) | 13 (10 %) | 9 (4 %) | 11 (7 %) | 11 (8 %) | 7 (2 %) | 4 (2 %) | 3 (1 %) | 4 (2 %) | 0 (0 %) |
| 09-3 Driving | 33 (23 %) | 14 (11 %) | 25 (12 %) | 17 (11 %) | 15 (10 %) | 72 (18 %) | 25 (11 %) | 41 (11 %) | 29 (12 %) | 21 (11 %) |
| 09-4 Tutorial or new game blocks | 12 (9 %) | 20 (15 %) | 34 (16 %) | 15 (10 %) | 12 (8 %) | 7 (2 %) | 4 (2 %) | 3 (1 %) | 6 (2 %) | 9 (5 %) |
| 09-5 Left alone by the studio | 34 (24 %) | 26 (20 %) | 25 (12 %) | 27 (17 %) | 10 (7 %) | 2 (1 %) | 5 (2 %) | 14 (4 %) | 8 (3 %) | 7 (4 %) |
| 09-6 Always the same, soon at the end | 26 (18 %) | 15 (11 %) | 22 (10 %) | 17 (11 %) | 18 (12 %) | 52 (13 %) | 36 (16 %) | 53 (14 %) | 33 (14 %) | 26 (14 %) |
| - always the same | 19 (13 %) | 9 (7 %) | 13 (6 %) | 14 (9 %) | 15 (10 %) | 19 (5 %) | 19 (9 %) | 28 (7 %) | 19 (8 %) | 19 (10 %) |
| - nothing left, too short, no aim | 11 (8 %) | 8 (6 %) | 10 (5 %) | 5 (3 %) | 6 (4 %) | 35 (9 %) | 21 (10 %) | 33 (9 %) | 19 (8 %) | 12 (6 %) |
| 09-7 Exact clicking, clumsy handling | 10 (7 %) | 12 (9 %) | 16 (7 %) | 10 (6 %) | 17 (12 %) | 11 (3 %) | 10 (5 %) | 10 (3 %) | 11 (5 %) | 10 (5 %) |
| 09-8 Not explained | 11 (8 %) | 9 (7 %) | 17 (8 %) | 13 (8 %) | 14 (10 %) | 26 (7 %) | 16 (7 %) | 28 (7 %) | 29 (12 %) | 24 (13 %) |
| 09-9 Huge orders by hand | 2 (1 %) | 1 (1 %) | 4 (2 %) | 4 (3 %) | 1 (1 %) | 21 (5 %) | 13 (6 %) | 17 (4 %) | 13 (5 %) | 7 (4 %) |
| - miss a bagel or pretzel machine | 1 (1 %) | 1 (1 %) | 3 (1 %) | 0 (0 %) | 0 (0 %) | 7 (2 %) | 6 (3 %) | 3 (1 %) | 5 (2 %) | 4 (2 %) |
| 09-10 Blur, dizzy, narrow view | 6 (4 %) | 4 (3 %) | 9 (4 %) | 7 (4 %) | 9 (6 %) | 2 (1 %) | 6 (3 %) | 8 (2 %) | 5 (2 %) | 8 (4 %) |
| 09-11 No shop of your own | 9 (6 %) | 0 (0 %) | 7 (3 %) | 1 (1 %) | 1 (1 %) | 19 (5 %) | 7 (3 %) | 10 (3 %) | 3 (1 %) | 3 (2 %) |
| 09-12 Translation | 6 (4 %) | 6 (5 %) | 8 (4 %) | 10 (6 %) | 9 (6 %) | 14 (4 %) | 9 (4 %) | 10 (3 %) | 12 (5 %) | 13 (7 %) |
| 09-13 Money | 1 (1 %) | 1 (1 %) | 2 (1 %) | 1 (1 %) | 2 (1 %) | 10 (3 %) | 3 (1 %) | 3 (1 %) | 5 (2 %) | 1 (1 %) |
| - stuck without money | 1 (1 %) | 1 (1 %) | 1 (0 %) | 0 (0 %) | 1 (1 %) | 4 (1 %) | 0 (0 %) | 0 (0 %) | 1 (0 %) | 0 (0 %) |
| - too much money, too fast | 0 (0 %) | 0 (0 %) | 1 (0 %) | 1 (1 %) | 1 (1 %) | 7 (2 %) | 3 (1 %) | 3 (1 %) | 4 (2 %) | 1 (1 %) |
| 09-14 Too simple for people who know bread | 12 (9 %) | 11 (8 %) | 6 (3 %) | 3 (2 %) | 1 (1 %) | 21 (5 %) | 6 (3 %) | 5 (1 %) | 2 (1 %) | 2 (1 %) |
| 09-15 Missing comfort | 12 (9 %) | 14 (11 %) | 18 (8 %) | 14 (9 %) | 11 (8 %) | 22 (6 %) | 9 (4 %) | 6 (2 %) | 8 (3 %) | 5 (3 %) |
| 09-16 Not worth the full price | 13 (9 %) | 24 (18 %) | 29 (14 %) | 16 (10 %) | 23 (16 %) | 8 (2 %) | 19 (9 %) | 32 (8 %) | 25 (10 %) | 10 (5 %) |
| 09-17 Room badly laid out | 3 (2 %) | 3 (2 %) | 0 (0 %) | 4 (3 %) | 0 (0 %) | 6 (2 %) | 0 (0 %) | 5 (1 %) | 2 (1 %) | 3 (2 %) |
| 09-18 Slow and stuttering (new) | 19 (13 %) | 12 (9 %) | 22 (10 %) | 7 (4 %) | 11 (8 %) | 25 (6 %) | 11 (5 %) | 18 (5 %) | 13 (5 %) | 7 (4 %) |
| 09-19 Too easy, too few orders (new) | 10 (7 %) | 4 (3 %) | 6 (3 %) | 5 (3 %) | 5 (3 %) | 14 (4 %) | 2 (1 %) | 5 (1 %) | 4 (2 %) | 1 (1 %) |
| 09-20 Feels unfinished (new) | 9 (6 %) | 11 (8 %) | 7 (3 %) | 3 (2 %) | 4 (3 %) | 5 (1 %) | 4 (2 %) | 3 (1 %) | 2 (1 %) | 1 (1 %) |
| 08-1 The work itself | 11 (8 %) | 5 (4 %) | 6 (3 %) | 10 (6 %) | 6 (4 %) | 41 (10 %) | 9 (4 %) | 25 (7 %) | 22 (9 %) | 35 (19 %) |
| 08-2 Calm | 4 (3 %) | 2 (2 %) | 6 (3 %) | 4 (3 %) | 4 (3 %) | 61 (15 %) | 28 (13 %) | 62 (16 %) | 36 (15 %) | 40 (22 %) |
| 08-3 From two hands to a factory | 3 (2 %) | 2 (2 %) | 4 (2 %) | 3 (2 %) | 2 (1 %) | 45 (11 %) | 19 (9 %) | 30 (8 %) | 25 (10 %) | 21 (11 %) |
| 08-4 Watching dough become bread | 4 (3 %) | 0 (0 %) | 0 (0 %) | 1 (1 %) | 0 (0 %) | 21 (5 %) | 11 (5 %) | 18 (5 %) | 10 (4 %) | 14 (8 %) |
| 08-5 Many recipes | 0 (0 %) | 2 (2 %) | 0 (0 %) | 1 (1 %) | 1 (1 %) | 19 (5 %) | 5 (2 %) | 16 (4 %) | 9 (4 %) | 5 (3 %) |
| 08-6 Several orders | 0 (0 %) | 1 (1 %) | 0 (0 %) | 2 (1 %) | 1 (1 %) | 8 (2 %) | 1 (0 %) | 6 (2 %) | 6 (2 %) | 5 (3 %) |
| 08-7 Secret spice | 1 (1 %) | 1 (1 %) | 1 (0 %) | 0 (0 %) | 0 (0 %) | 8 (2 %) | 1 (0 %) | 4 (1 %) | 4 (2 %) | 1 (1 %) |
| 08-8 Clients give something back | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 4 (1 %) | 1 (0 %) | 1 (0 %) | 0 (0 %) | 1 (1 %) |
| 08-9 Forgiving | 1 (1 %) | 0 (0 %) | 0 (0 %) | 2 (1 %) | 0 (0 %) | 8 (2 %) | 1 (0 %) | 4 (1 %) | 4 (2 %) | 6 (3 %) |
| 08-10 True to life | 1 (1 %) | 0 (0 %) | 1 (0 %) | 0 (0 %) | 1 (1 %) | 25 (6 %) | 15 (7 %) | 21 (6 %) | 13 (5 %) | 17 (9 %) |
| 08-11 Easy to finish completely | 0 (0 %) | 1 (1 %) | 2 (1 %) | 1 (1 %) | 1 (1 %) | 2 (1 %) | 11 (5 %) | 22 (6 %) | 17 (7 %) | 13 (7 %) |
| 08-12 The price in a sale | 0 (0 %) | 1 (1 %) | 6 (3 %) | 3 (2 %) | 4 (3 %) | 1 (0 %) | 15 (7 %) | 54 (14 %) | 49 (20 %) | 41 (22 %) |
| 08-13 Small sounds and jokes | 2 (1 %) | 0 (0 %) | 1 (0 %) | 0 (0 %) | 0 (0 %) | 8 (2 %) | 2 (1 %) | 2 (1 %) | 2 (1 %) | 1 (1 %) |
| 08-14 Silly driving | 7 (5 %) | 0 (0 %) | 4 (2 %) | 3 (2 %) | 0 (0 %) | 31 (8 %) | 8 (4 %) | 13 (3 %) | 9 (4 %) | 8 (4 %) |
| 08-15 A studio that listened | 3 (2 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 30 (8 %) | 0 (0 %) | 0 (0 %) | 2 (1 %) | 0 (0 %) |
| 08-16 Good to look at (new) | 9 (6 %) | 2 (2 %) | 4 (2 %) | 2 (1 %) | 3 (2 %) | 27 (7 %) | 12 (5 %) | 15 (4 %) | 16 (7 %) | 14 (8 %) |
| 08-17 Hours fly by (new) | 2 (1 %) | 1 (1 %) | 4 (2 %) | 2 (1 %) | 2 (1 %) | 26 (7 %) | 17 (8 %) | 29 (8 %) | 11 (5 %) | 12 (6 %) |
| 08-18 Easy to learn (new) | 2 (1 %) | 1 (1 %) | 1 (0 %) | 0 (0 %) | 0 (0 %) | 24 (6 %) | 12 (5 %) | 19 (5 %) | 12 (5 %) | 6 (3 %) |
| 08-19 The idea (new) | 21 (15 %) | 12 (9 %) | 15 (7 %) | 16 (10 %) | 18 (12 %) | 18 (5 %) | 4 (2 %) | 9 (2 %) | 7 (3 %) | 0 (0 %) |

## By hours played at the first text

Number and, behind it, the share of all reviews of that column.

| Point | bad under 2 h | bad 2 to under 10 h | bad 10 h and more | good under 2 h | good 2 to under 10 h | good 10 h and more |
|---|---|---|---|---|---|---|
| **All reviews with usable text** | 301 | 292 | 193 | 223 | 657 | 545 |
| 09-1 Faults | 138 (46 %) | 220 (75 %) | 161 (83 %) | 36 (16 %) | 243 (37 %) | 281 (52 %) |
| - things fly, stick or vanish | 16 (5 %) | 79 (27 %) | 61 (32 %) | 7 (3 %) | 64 (10 %) | 78 (14 %) |
| - crash, freeze, does not start | 65 (22 %) | 37 (13 %) | 9 (5 %) | 13 (6 %) | 18 (3 %) | 12 (2 %) |
| 09-2 Thrown back, lost work | 6 (2 %) | 65 (22 %) | 52 (27 %) | 4 (2 %) | 32 (5 %) | 50 (9 %) |
| - thrown back to an older bakery | 3 (1 %) | 40 (14 %) | 44 (23 %) | 1 (0 %) | 26 (4 %) | 43 (8 %) |
| - lost save, level, orders or money | 4 (1 %) | 30 (10 %) | 19 (10 %) | 3 (1 %) | 7 (1 %) | 8 (1 %) |
| 09-3 Driving | 52 (17 %) | 33 (11 %) | 19 (10 %) | 41 (18 %) | 85 (13 %) | 62 (11 %) |
| 09-4 Tutorial or new game blocks | 83 (28 %) | 7 (2 %) | 3 (2 %) | 16 (7 %) | 10 (2 %) | 3 (1 %) |
| 09-5 Left alone by the studio | 22 (7 %) | 50 (17 %) | 50 (26 %) | 1 (0 %) | 11 (2 %) | 24 (4 %) |
| 09-6 Always the same, soon at the end | 32 (11 %) | 32 (11 %) | 34 (18 %) | 17 (8 %) | 67 (10 %) | 116 (21 %) |
| - always the same | 29 (10 %) | 24 (8 %) | 17 (9 %) | 17 (8 %) | 37 (6 %) | 50 (9 %) |
| - nothing left, too short, no aim | 5 (2 %) | 11 (4 %) | 24 (12 %) | 0 (0 %) | 37 (6 %) | 83 (15 %) |
| 09-7 Exact clicking, clumsy handling | 23 (8 %) | 29 (10 %) | 13 (7 %) | 6 (3 %) | 22 (3 %) | 24 (4 %) |
| 09-8 Not explained | 18 (6 %) | 31 (11 %) | 15 (8 %) | 17 (8 %) | 60 (9 %) | 46 (8 %) |
| 09-9 Huge orders by hand | 0 (0 %) | 4 (1 %) | 8 (4 %) | 4 (2 %) | 28 (4 %) | 39 (7 %) |
| - miss a bagel or pretzel machine | 0 (0 %) | 3 (1 %) | 2 (1 %) | 1 (0 %) | 7 (1 %) | 17 (3 %) |
| 09-10 Blur, dizzy, narrow view | 26 (9 %) | 6 (2 %) | 3 (2 %) | 9 (4 %) | 7 (1 %) | 13 (2 %) |
| 09-11 No shop of your own | 6 (2 %) | 7 (2 %) | 5 (3 %) | 10 (4 %) | 14 (2 %) | 18 (3 %) |
| 09-12 Translation | 19 (6 %) | 12 (4 %) | 8 (4 %) | 19 (9 %) | 28 (4 %) | 11 (2 %) |
| 09-13 Money | 0 (0 %) | 6 (2 %) | 1 (1 %) | 3 (1 %) | 10 (2 %) | 9 (2 %) |
| - stuck without money | 0 (0 %) | 4 (1 %) | 0 (0 %) | 1 (0 %) | 2 (0 %) | 2 (0 %) |
| - too much money, too fast | 0 (0 %) | 2 (1 %) | 1 (1 %) | 2 (1 %) | 8 (1 %) | 8 (1 %) |
| 09-14 Too simple for people who know bread | 21 (7 %) | 5 (2 %) | 7 (4 %) | 12 (5 %) | 13 (2 %) | 11 (2 %) |
| 09-15 Missing comfort | 28 (9 %) | 29 (10 %) | 12 (6 %) | 7 (3 %) | 28 (4 %) | 15 (3 %) |
| 09-16 Not worth the full price | 31 (10 %) | 40 (14 %) | 34 (18 %) | 9 (4 %) | 38 (6 %) | 47 (9 %) |
| 09-17 Room badly laid out | 1 (0 %) | 3 (1 %) | 6 (3 %) | 1 (0 %) | 5 (1 %) | 10 (2 %) |
| 09-18 Slow and stuttering (new) | 32 (11 %) | 20 (7 %) | 19 (10 %) | 16 (7 %) | 25 (4 %) | 33 (6 %) |
| 09-19 Too easy, too few orders (new) | 13 (4 %) | 13 (4 %) | 4 (2 %) | 6 (3 %) | 15 (2 %) | 5 (1 %) |
| 09-20 Feels unfinished (new) | 7 (2 %) | 12 (4 %) | 15 (8 %) | 3 (1 %) | 5 (1 %) | 7 (1 %) |
| 08-1 The work itself | 6 (2 %) | 16 (5 %) | 16 (8 %) | 17 (8 %) | 66 (10 %) | 49 (9 %) |
| 08-2 Calm | 4 (1 %) | 7 (2 %) | 9 (5 %) | 27 (12 %) | 116 (18 %) | 84 (15 %) |
| 08-3 From two hands to a factory | 0 (0 %) | 7 (2 %) | 7 (4 %) | 5 (2 %) | 60 (9 %) | 75 (14 %) |
| 08-4 Watching dough become bread | 2 (1 %) | 0 (0 %) | 3 (2 %) | 8 (4 %) | 33 (5 %) | 33 (6 %) |
| 08-5 Many recipes | 0 (0 %) | 2 (1 %) | 2 (1 %) | 4 (2 %) | 27 (4 %) | 23 (4 %) |
| 08-6 Several orders | 0 (0 %) | 2 (1 %) | 2 (1 %) | 0 (0 %) | 9 (1 %) | 17 (3 %) |
| 08-7 Secret spice | 0 (0 %) | 1 (0 %) | 2 (1 %) | 0 (0 %) | 10 (2 %) | 8 (1 %) |
| 08-8 Clients give something back | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) | 3 (0 %) | 4 (1 %) |
| 08-9 Forgiving | 0 (0 %) | 2 (1 %) | 1 (1 %) | 5 (2 %) | 11 (2 %) | 7 (1 %) |
| 08-10 True to life | 3 (1 %) | 0 (0 %) | 0 (0 %) | 7 (3 %) | 40 (6 %) | 44 (8 %) |
| 08-11 Easy to finish completely | 0 (0 %) | 2 (1 %) | 3 (2 %) | 1 (0 %) | 27 (4 %) | 37 (7 %) |
| 08-12 The price in a sale | 1 (0 %) | 7 (2 %) | 6 (3 %) | 21 (9 %) | 67 (10 %) | 72 (13 %) |
| 08-13 Small sounds and jokes | 2 (1 %) | 1 (0 %) | 0 (0 %) | 2 (1 %) | 8 (1 %) | 5 (1 %) |
| 08-14 Silly driving | 1 (0 %) | 8 (3 %) | 5 (3 %) | 13 (6 %) | 30 (5 %) | 26 (5 %) |
| 08-15 A studio that listened | 2 (1 %) | 0 (0 %) | 1 (1 %) | 12 (5 %) | 11 (2 %) | 9 (2 %) |
| 08-16 Good to look at (new) | 7 (2 %) | 6 (2 %) | 7 (4 %) | 12 (5 %) | 34 (5 %) | 38 (7 %) |
| 08-17 Hours fly by (new) | 1 (0 %) | 4 (1 %) | 6 (3 %) | 4 (2 %) | 48 (7 %) | 43 (8 %) |
| 08-18 Easy to learn (new) | 1 (0 %) | 1 (0 %) | 2 (1 %) | 17 (8 %) | 35 (5 %) | 21 (4 %) |
| 08-19 The idea (new) | 21 (7 %) | 28 (10 %) | 33 (17 %) | 6 (3 %) | 18 (3 %) | 14 (3 %) |

## Which reviews stand behind each figure

### 09-1 Faults

- **all** (519 bad, 560 good, 44 short): every review of the parts below, each once.
- **things fly, stick or vanish** (156 bad, 149 good, 1 short): N1 N5 N6 N9 N20 N21 N22 N52 N58 N59 N60 N63 N76 N77 N78 N81 N82 N87 N91 N96 N99 N102 N109 N111 N119 N121 N126 N129 N133 N142 N145 N149 N153 N164 N165 N179 N192 N193 N195 N197 N210 N211 N213 N218 N221 N223 N227 N231 N232 N236 N248 N250 N262 N267 N286 N287 N310 N313 N317 N318 N321 N341 N350 N357 N359 N373 N376 N377 N380 N382 N385 N386 N387 N389 N394 N395 N397 N407 N408 N410 N424 N428 N432 N437 N440 N441 N451 N455 N462 N463 N464 N469 N471 N479 N485 N510 N518 N529 N539 N542 N543 N555 N558 N562 N564 N565 N567 N573 N575 N583 N591 N592 N596 N598 N600 N602 N604 N614 N615 N617 N619 N627 N631 N634 N642 N645 N649 N653 N657 N660 N662 N665 N667 N676 N682 N690 N691 N694 N708 N709 N710 N717 N723 N728 N730 N732 N738 N739 N750 N754 N755 N760 N772 N773 N776 N782; P33 P34 P38 P47 P51 P84 P96 P99 P108 P120 P133 P147 P167 P175 P178 P181 P183 P218 P237 P257 P258 P267 P297 P308 P329 P332 P345 P352 P355 P357 P374 P389 P393 P394 P400 P405 P474 P480 P490 P499 P504 P507 P510 P511 P520 P522 P536 P542 P547 P557 P561 P566 P579 P581 P589 P592 P599 P607 P617 P619 P622 P626 P632 P645 P655 P656 P661 P667 P675 P676 P686 P702 P707 P720 P721 P740 P746 P750 P764 P767 P793 P795 P800 P802 P806 P827 P833 P840 P844 P847 P854 P855 P867 P873 P874 P897 P906 P920 P934 P936 P943 P946 P954 P959 P964 P966 P980 P988 P991 P1057 P1065 P1076 P1078 P1096 P1097 P1100 P1102 P1105 P1116 P1119 P1124 P1127 P1147 P1184 P1193 P1212 P1216 P1217 P1223 P1229 P1246 P1261 P1262 P1287 P1297 P1311 P1314 P1318 P1331 P1333 P1340 P1365 P1372 P1374 P1381 P1384 P1405 P1406 P1424; M59.
- **crash, freeze, does not start** (111 bad, 43 good, 6 short): N4 N7 N26 N27 N40 N44 N47 N51 N57 N59 N70 N71 N75 N85 N91 N95 N96 N113 N129 N133 N135 N141 N158 N170 N175 N184 N197 N217 N220 N224 N228 N235 N240 N242 N245 N247 N260 N268 N271 N273 N286 N296 N300 N305 N314 N319 N322 N324 N331 N336 N339 N343 N344 N353 N360 N364 N365 N368 N390 N393 N396 N397 N398 N409 N414 N426 N429 N438 N444 N455 N456 N460 N466 N478 N483 N505 N506 N512 N519 N522 N530 N531 N537 N545 N555 N567 N590 N597 N605 N624 N652 N663 N677 N685 N696 N697 N699 N700 N703 N717 N718 N729 N731 N737 N747 N758 N765 N777 N781 N783 N786; P9 P18 P24 P29 P31 P32 P41 P42 P52 P58 P70 P74 P78 P98 P112 P116 P128 P130 P135 P144 P233 P274 P533 P586 P622 P624 P648 P728 P729 P754 P762 P781 P834 P883 P906 P964 P1047 P1118 P1153 P1234 P1313 P1384 P1425; M2 M21 M49 M50 M58 M63.
- **with 09-2 (any fault or lost work)** (545 bad, 569 good, 47 short): this point and 09-2 together, each review once.

### 09-2 Thrown back, lost work

- **all** (123 bad, 86 good, 4 short): every review of the parts below, each once.
- **thrown back to an older bakery** (87 bad, 70 good, 0 short): N24 N87 N102 N103 N109 N115 N118 N126 N129 N139 N165 N166 N173 N179 N187 N201 N210 N240 N243 N262 N270 N278 N286 N304 N307 N310 N317 N321 N328 N329 N348 N376 N381 N385 N387 N406 N410 N416 N432 N439 N445 N463 N464 N475 N479 N485 N496 N508 N509 N510 N527 N532 N540 N542 N543 N550 N562 N563 N567 N573 N583 N594 N602 N604 N609 N617 N619 N620 N627 N634 N653 N657 N658 N661 N665 N667 N686 N698 N705 N723 N743 N754 N755 N756 N764 N771 N776; P33 P42 P74 P297 P308 P329 P355 P359 P384 P395 P435 P470 P496 P575 P581 P595 P599 P603 P607 P623 P626 P639 P645 P656 P702 P740 P757 P761 P767 P769 P775 P795 P810 P818 P833 P867 P870 P883 P919 P961 P964 P966 P1002 P1024 P1045 P1080 P1102 P1105 P1147 P1161 P1166 P1177 P1185 P1190 P1212 P1217 P1261 P1264 P1265 P1297 P1309 P1311 P1319 P1331 P1370 P1372 P1384 P1406 P1414 P1421.
- **lost save, level, orders or money** (53 bad, 18 good, 4 short): N7 N25 N58 N59 N101 N109 N119 N130 N137 N146 N152 N155 N165 N170 N179 N184 N187 N201 N213 N215 N225 N247 N304 N309 N348 N349 N416 N439 N447 N452 N485 N490 N496 N500 N532 N548 N572 N579 N599 N627 N633 N637 N644 N653 N668 N693 N697 N698 N705 N719 N723 N731 N763; P24 P26 P29 P41 P47 P98 P321 P421 P429 P483 P540 P754 P764 P874 P1021 P1159 P1185 P1190; M14 M36 M52 M189.

### 09-3 Driving

- **all** (104 bad, 188 good, 0 short): N3 N5 N8 N9 N11 N14 N15 N16 N18 N21 N24 N28 N30 N32 N35 N36 N37 N38 N39 N45 N56 N69 N80 N84 N86 N93 N94 N101 N102 N103 N106 N123 N137 N152 N153 N164 N171 N175 N211 N214 N218 N223 N232 N240 N266 N267 N271 N280 N288 N290 N303 N309 N316 N322 N330 N347 N350 N367 N389 N411 N418 N419 N421 N422 N450 N457 N459 N463 N471 N472 N473 N477 N493 N512 N524 N531 N535 N553 N554 N556 N572 N575 N582 N583 N586 N588 N603 N625 N629 N646 N659 N666 N667 N672 N693 N698 N704 N721 N724 N732 N741 N746 N747 N772; P3 P4 P6 P11 P22 P23 P26 P30 P35 P36 P40 P41 P47 P48 P52 P54 P55 P59 P60 P63 P67 P70 P73 P85 P86 P87 P88 P92 P93 P95 P99 P105 P108 P110 P111 P119 P122 P127 P128 P129 P130 P132 P133 P139 P144 P146 P149 P155 P157 P165 P166 P178 P194 P207 P216 P229 P272 P282 P299 P300 P304 P305 P306 P319 P325 P329 P365 P375 P378 P379 P384 P393 P401 P402 P407 P420 P424 P426 P430 P431 P440 P441 P470 P504 P507 P518 P519 P527 P528 P530 P542 P550 P561 P578 P589 P616 P617 P631 P637 P646 P648 P653 P658 P682 P699 P718 P741 P746 P757 P766 P769 P770 P777 P782 P786 P802 P805 P806 P811 P820 P839 P854 P869 P878 P887 P891 P898 P900 P903 P904 P906 P916 P922 P933 P936 P954 P981 P994 P1000 P1009 P1021 P1029 P1030 P1043 P1046 P1074 P1078 P1081 P1092 P1094 P1097 P1103 P1123 P1126 P1139 P1140 P1160 P1162 P1174 P1181 P1183 P1185 P1189 P1190 P1197 P1228 P1238 P1240 P1246 P1247 P1256 P1260 P1261 P1263 P1270 P1294 P1297 P1308 P1314 P1318 P1324 P1348 P1354 P1356 P1376 P1377 P1384 P1408.

### 09-4 Tutorial or new game blocks

- **all** (93 bad, 29 good, 0 short): N1 N13 N24 N29 N32 N53 N58 N67 N75 N85 N86 N135 N144 N150 N167 N181 N183 N186 N197 N207 N208 N209 N217 N219 N224 N226 N232 N241 N242 N245 N259 N269 N276 N277 N279 N281 N282 N288 N293 N296 N301 N312 N319 N327 N332 N342 N350 N353 N356 N362 N363 N380 N390 N391 N393 N402 N413 N414 N417 N422 N425 N436 N438 N451 N459 N484 N491 N503 N506 N514 N516 N559 N578 N590 N597 N598 N605 N615 N626 N628 N639 N643 N666 N674 N681 N694 N711 N722 N757 N759 N774 N775 N786; P30 P101 P125 P150 P197 P233 P353 P414 P503 P552 P554 P728 P772 P834 P1065 P1106 P1122 P1166 P1174 P1195 P1240 P1246 P1257 P1263 P1297 P1336 P1355 P1372 P1400.

### 09-5 Left alone by the studio

- **all** (122 bad, 36 good, 0 short): N12 N21 N23 N24 N30 N41 N42 N45 N55 N62 N64 N76 N87 N89 N98 N101 N104 N105 N107 N110 N111 N112 N114 N117 N124 N125 N127 N129 N130 N131 N134 N136 N137 N139 N142 N144 N151 N162 N173 N174 N180 N182 N184 N193 N199 N201 N209 N211 N214 N216 N218 N223 N238 N240 N251 N255 N257 N259 N264 N271 N277 N282 N286 N287 N292 N315 N325 N326 N328 N333 N340 N341 N345 N346 N349 N350 N380 N387 N389 N394 N403 N414 N420 N442 N479 N492 N496 N497 N506 N510 N513 N515 N531 N538 N539 N541 N542 N547 N559 N563 N576 N577 N578 N593 N594 N603 N608 N611 N619 N622 N636 N642 N661 N672 N686 N689 N708 N715 N732 N754 N764 N786; P237 P378 P472 P475 P496 P525 P617 P638 P639 P645 P698 P713 P726 P769 P789 P795 P874 P896 P901 P904 P992 P1025 P1031 P1061 P1072 P1080 P1101 P1149 P1231 P1257 P1259 P1302 P1327 P1401 P1402 P1422.

### 09-6 Always the same, soon at the end

- **all** (98 bad, 200 good, 4 short): every review of the parts below, each once.
- **always the same** (70 bad, 104 good, 4 short): N2 N3 N10 N15 N17 N19 N22 N32 N39 N49 N54 N56 N82 N90 N93 N98 N107 N115 N139 N143 N172 N182 N188 N196 N204 N230 N255 N266 N285 N308 N337 N388 N399 N419 N421 N430 N461 N467 N472 N473 N474 N494 N517 N535 N536 N544 N551 N554 N558 N561 N571 N574 N582 N610 N636 N655 N656 N659 N669 N671 N690 N704 N714 N720 N721 N750 N769 N772 N777 N784; P21 P122 P127 P155 P194 P196 P200 P207 P210 P225 P255 P285 P290 P295 P303 P315 P356 P363 P373 P411 P450 P454 P464 P470 P487 P490 P497 P498 P502 P528 P534 P551 P561 P562 P574 P579 P597 P617 P632 P635 P641 P648 P651 P671 P673 P697 P709 P712 P723 P725 P732 P737 P738 P747 P765 P767 P768 P782 P816 P884 P886 P900 P903 P918 P952 P964 P1007 P1008 P1009 P1034 P1038 P1051 P1065 P1091 P1097 P1103 P1104 P1134 P1140 P1144 P1158 P1175 P1181 P1197 P1205 P1243 P1249 P1277 P1278 P1300 P1310 P1317 P1320 P1324 P1328 P1351 P1354 P1356 P1372 P1402 P1403 P1413 P1415 P1422; M5 M10 M18 M20.
- **nothing left, too short, no aim** (40 bad, 120 good, 0 short): N12 N15 N28 N81 N92 N98 N102 N115 N116 N117 N139 N157 N163 N174 N188 N194 N196 N232 N261 N286 N308 N315 N320 N333 N350 N372 N410 N457 N468 N494 N539 N571 N572 N642 N656 N672 N689 N690 N715 N769; P29 P60 P65 P72 P87 P103 P105 P107 P120 P145 P173 P183 P184 P190 P195 P200 P206 P208 P219 P230 P253 P257 P293 P294 P297 P303 P312 P317 P333 P338 P349 P362 P366 P378 P394 P402 P427 P434 P438 P453 P465 P482 P487 P490 P495 P513 P514 P530 P542 P543 P545 P551 P555 P574 P601 P614 P629 P632 P639 P641 P650 P651 P664 P675 P690 P695 P719 P723 P737 P760 P798 P801 P805 P839 P853 P855 P858 P869 P875 P884 P890 P903 P914 P915 P916 P918 P975 P984 P992 P1015 P1025 P1034 P1050 P1062 P1082 P1102 P1104 P1110 P1121 P1134 P1139 P1157 P1175 P1190 P1197 P1218 P1226 P1235 P1249 P1259 P1268 P1278 P1300 P1341 P1342 P1351 P1389 P1407 P1422 P1423.

### 09-7 Exact clicking, clumsy handling

- **all** (65 bad, 52 good, 1 short): every review of the parts below, each once.
- **exact clicking** (31 bad, 30 good, 0 short): N18 N33 N63 N76 N102 N132 N145 N193 N202 N223 N239 N246 N267 N316 N330 N338 N370 N376 N381 N408 N463 N472 N503 N542 N631 N635 N649 N732 N755 N772 N782; P6 P14 P47 P87 P133 P178 P333 P375 P401 P499 P589 P592 P601 P622 P645 P656 P847 P854 P936 P1005 P1034 P1046 P1065 P1140 P1143 P1223 P1319 P1401 P1405 P1411.
- **handling clumsy in general** (37 bad, 25 good, 1 short): N2 N28 N63 N123 N138 N156 N212 N227 N240 N254 N288 N295 N308 N330 N354 N378 N388 N472 N482 N560 N564 N575 N584 N603 N632 N720 N724 N726 N727 N730 N734 N738 N739 N745 N766 N778 N779; P14 P73 P180 P203 P478 P485 P498 P538 P580 P664 P698 P887 P935 P1007 P1046 P1076 P1209 P1238 P1314 P1317 P1324 P1356 P1377 P1378 P1411; M181.

### 09-8 Not explained

- **all** (64 bad, 123 good, 2 short): N1 N3 N22 N24 N33 N35 N46 N63 N82 N102 N137 N149 N156 N158 N184 N191 N218 N239 N242 N269 N280 N294 N295 N298 N309 N342 N347 N350 N385 N388 N389 N404 N425 N458 N462 N470 N485 N487 N496 N498 N518 N525 N535 N561 N583 N588 N600 N602 N612 N615 N646 N647 N671 N673 N703 N709 N730 N734 N735 N739 N755 N756 N760 N766; P19 P26 P28 P30 P36 P59 P86 P107 P112 P122 P128 P133 P136 P164 P180 P187 P203 P217 P236 P251 P297 P304 P319 P322 P384 P389 P431 P463 P471 P490 P499 P538 P542 P549 P551 P560 P562 P570 P574 P597 P607 P617 P623 P629 P640 P645 P657 P665 P675 P696 P718 P726 P744 P746 P777 P803 P808 P820 P823 P840 P854 P867 P873 P877 P898 P919 P922 P981 P993 P996 P1001 P1002 P1005 P1014 P1017 P1027 P1034 P1051 P1065 P1077 P1078 P1084 P1106 P1130 P1139 P1140 P1141 P1150 P1156 P1158 P1175 P1176 P1177 P1181 P1185 P1213 P1218 P1222 P1223 P1240 P1241 P1243 P1247 P1257 P1260 P1263 P1287 P1288 P1297 P1309 P1314 P1316 P1344 P1354 P1363 P1372 P1377 P1381 P1394 P1398 P1401 P1413 P1418; M135 M137.

### 09-9 Huge orders by hand

- **all** (12 bad, 71 good, 0 short): every review of the parts below, each once.
- **orders too big for hand work** (10 bad, 60 good, 0 short): N35 N63 N387 N462 N468 N518 N567 N615 N634 N645; P33 P47 P49 P62 P70 P87 P107 P108 P127 P133 P136 P139 P178 P193 P280 P297 P333 P384 P405 P411 P490 P502 P504 P519 P525 P548 P561 P574 P580 P593 P667 P707 P727 P770 P800 P814 P818 P840 P854 P897 P930 P956 P966 P968 P996 P1078 P1081 P1102 P1123 P1160 P1181 P1183 P1205 P1222 P1223 P1229 P1251 P1331 P1415 P1419.
- **miss a bagel or pretzel machine** (5 bad, 25 good, 0 short): N63 N163 N350 N387 N462; P33 P87 P133 P184 P190 P256 P384 P490 P504 P520 P525 P574 P580 P626 P710 P996 P1001 P1081 P1121 P1222 P1223 P1287 P1331 P1375 P1405.

### 09-10 Blur, dizzy, narrow view

- **all** (35 bad, 29 good, 1 short): N68 N94 N100 N114 N137 N138 N176 N197 N254 N266 N312 N346 N347 N361 N371 N373 N378 N380 N470 N531 N533 N553 N577 N582 N584 N588 N667 N671 N681 N684 N704 N721 N738 N749 N772; P251 P333 P460 P470 P485 P528 P550 P584 P644 P657 P722 P782 P898 P911 P959 P984 P1055 P1102 P1111 P1140 P1158 P1263 P1270 P1274 P1341 P1353 P1362 P1384 P1414; M212.

### 09-11 No shop of your own

- **all** (18 bad, 42 good, 0 short): N8 N9 N15 N18 N22 N32 N35 N56 N111 N274 N388 N411 N412 N421 N459 N471 N567 N654; P30 P41 P52 P60 P63 P86 P149 P161 P173 P178 P184 P190 P210 P221 P255 P318 P362 P368 P378 P401 P408 P420 P432 P438 P505 P543 P622 P634 P641 P718 P757 P767 P782 P810 P830 P839 P1066 P1085 P1190 P1267 P1348 P1415.
- **say it without blame (not counted in the point)** (0 bad, 13 good, 0 short): P75 P279 P280 P333 P357 P579 P770 P874 P983 P1023 P1225 P1228 P1381.

### 09-12 Translation

- **all** (39 bad, 58 good, 4 short): N1 N3 N28 N32 N37 N72 N179 N184 N189 N205 N209 N272 N288 N309 N322 N350 N355 N389 N448 N470 N487 N516 N521 N561 N568 N602 N615 N623 N625 N634 N646 N650 N670 N683 N693 N695 N724 N734 N770; P31 P41 P57 P80 P98 P127 P133 P155 P188 P194 P198 P246 P247 P386 P402 P436 P449 P470 P471 P518 P554 P560 P570 P623 P656 P724 P778 P784 P851 P895 P898 P934 P964 P1010 P1027 P1050 P1065 P1074 P1077 P1102 P1122 P1124 P1141 P1174 P1195 P1263 P1270 P1288 P1331 P1350 P1355 P1372 P1383 P1384 P1385 P1386 P1394 P1417; M4 M23 M34 M66.

### 09-13 Money

- **all** (7 bad, 22 good, 0 short): every review of the parts below, each once.
- **stuck without money** (4 bad, 5 good, 0 short): N16 N152 N480 N698; P54 P56 P176 P257 P1084.
- **too much money, too fast** (3 bad, 18 good, 0 short): N333 N572 N769; P68 P173 P230 P248 P257 P297 P366 P487 P520 P550 P723 P774 P798 P1029 P1041 P1050 P1094 P1415.

### 09-14 Too simple for people who know bread

- **all** (33 bad, 36 good, 0 short): every review of the parts below, each once.
- **steps missing or baking not real** (17 bad, 16 good, 0 short): N2 N18 N40 N61 N65 N84 N159 N180 N203 N233 N267 N289 N405 N419 N461 N582 N646; P6 P8 P61 P86 P119 P127 P134 P217 P254 P318 P520 P543 P562 P767 P844 P1074.
- **shaping puzzles weak** (19 bad, 21 good, 0 short): N11 N17 N32 N35 N65 N84 N86 N94 N175 N178 N188 N211 N223 N232 N342 N347 N574 N582 N607; P33 P61 P129 P155 P178 P184 P241 P255 P289 P304 P315 P325 P406 P411 P417 P641 P696 P814 P1081 P1408 P1415.

### 09-15 Missing comfort

- **all** (69 bad, 50 good, 0 short): every review of the parts below, each once.
- **no cloud save** (8 bad, 4 good, 0 short): N137 N155 N447 N490 N637 N668 N670 N763; P264 P493 P512 P1125.
- **keys, mouse speed** (16 bad, 4 good, 0 short): N161 N165 N168 N184 N306 N347 N351 N367 N470 N503 N531 N601 N671 N713 N716 N750; P186 P1102 P1260 P1341.
- **small text** (4 bad, 3 good, 0 short): N24 N28 N373 N565; P470 P802 P1078.
- **units** (6 bad, 1 good, 0 short): N114 N218 N240 N369 N453 N574; P241.
- **gamepad** (2 bad, 5 good, 0 short): N160 N312; P82 P401 P439 P802 P1237.
- **play without the clock** (2 bad, 3 good, 0 short): N16 N636; P41 P271 P695.
- **other comfort** (35 bad, 33 good, 0 short): N13 N16 N18 N52 N63 N72 N82 N122 N145 N187 N193 N194 N211 N232 N280 N330 N347 N351 N363 N367 N381 N382 N415 N463 N480 N500 N518 N583 N606 N616 N638 N654 N683 N768 N777; P33 P43 P47 P61 P74 P84 P87 P123 P173 P241 P297 P318 P319 P321 P355 P386 P389 P483 P588 P597 P607 P854 P885 P893 P991 P1078 P1106 P1158 P1222 P1223 P1319 P1336 P1381.

### 09-16 Not worth the full price

- **all** (105 bad, 94 good, 0 short): N15 N18 N38 N45 N69 N78 N86 N97 N98 N117 N120 N129 N139 N142 N143 N144 N149 N152 N157 N193 N198 N201 N209 N211 N213 N214 N218 N230 N232 N237 N238 N241 N242 N255 N259 N261 N266 N299 N308 N309 N318 N333 N342 N347 N352 N363 N367 N375 N376 N381 N387 N389 N394 N401 N403 N410 N412 N418 N422 N423 N442 N445 N468 N471 N479 N486 N496 N497 N503 N528 N531 N535 N539 N553 N554 N567 N583 N584 N594 N615 N619 N638 N644 N646 N649 N654 N656 N669 N672 N677 N686 N701 N702 N704 N709 N714 N715 N736 N737 N752 N767 N772 N782 N783 N786; P3 P87 P165 P277 P284 P317 P356 P379 P402 P405 P410 P420 P465 P466 P472 P486 P491 P504 P524 P534 P557 P561 P592 P597 P601 P604 P615 P624 P632 P638 P639 P669 P689 P698 P707 P747 P774 P777 P789 P791 P800 P806 P833 P847 P848 P873 P877 P896 P908 P910 P916 P918 P919 P925 P933 P936 P941 P958 P967 P1006 P1009 P1025 P1034 P1045 P1046 P1062 P1101 P1120 P1121 P1131 P1144 P1145 P1147 P1158 P1161 P1166 P1170 P1177 P1183 P1194 P1205 P1206 P1214 P1220 P1249 P1277 P1300 P1310 P1314 P1348 P1354 P1370 P1372 P1381.

### 09-17 Room badly laid out

- **all** (10 bad, 16 good, 0 short): N18 N63 N82 N211 N240 N266 N518 N524 N564 N615; P61 P65 P128 P301 P355 P384 P675 P760 P795 P831 P854 P1127 P1140 P1285 P1288 P1356.

### 09-18 Slow and stuttering (new)

- **all** (71 bad, 74 good, 3 short): N6 N9 N15 N21 N26 N28 N30 N39 N43 N48 N61 N63 N66 N70 N88 N93 N94 N115 N139 N145 N164 N165 N166 N168 N193 N211 N224 N231 N248 N258 N267 N296 N308 N351 N355 N375 N376 N378 N387 N388 N389 N401 N411 N416 N418 N432 N440 N441 N444 N455 N459 N460 N465 N519 N561 N568 N587 N623 N632 N634 N649 N683 N692 N695 N725 N741 N760 N765 N766 N768 N773; P3 P4 P11 P24 P33 P43 P73 P74 P76 P87 P109 P110 P112 P113 P128 P132 P139 P142 P144 P178 P188 P264 P272 P297 P349 P398 P417 P456 P464 P480 P490 P504 P508 P528 P562 P597 P618 P624 P648 P674 P720 P769 P795 P823 P833 P854 P868 P873 P883 P917 P936 P959 P969 P988 P1025 P1045 P1097 P1120 P1124 P1140 P1175 P1181 P1184 P1197 P1225 P1226 P1238 P1276 P1311 P1314 P1370 P1384 P1413 P1414; M9 M39 M68.

### 09-19 Too easy, too few orders (new)

- **all** (30 bad, 26 good, 0 short): every review of the parts below, each once.
- **too easy** (16 bad, 13 good, 0 short): N14 N15 N32 N38 N93 N188 N225 N232 N233 N419 N421 N457 N493 N575 N655 N769; P41 P68 P143 P172 P173 P219 P230 P269 P295 P686 P697 P718 P1042.
- **too few orders a day, slow start** (15 bad, 14 good, 0 short): N10 N18 N22 N37 N49 N367 N421 N422 N472 N494 N553 N601 N696 N724 N777; P65 P90 P105 P255 P281 P295 P440 P453 P714 P900 P1120 P1146 P1232 P1348.

### 09-20 Feels unfinished (new)

- **all** (34 bad, 15 good, 0 short): N12 N30 N37 N44 N63 N73 N81 N98 N125 N142 N157 N162 N174 N180 N213 N227 N233 N246 N255 N267 N286 N309 N326 N373 N401 N468 N472 N496 N503 N633 N708 N715 N769 N782; P33 P47 P69 P87 P99 P402 P472 P496 P497 P723 P732 P796 P1005 P1034 P1366.

### Complaints and wishes without a point of their own

- **more content** (11 bad, 86 good, 0 short): N82 N145 N182 N196 N233 N350 N389 N494 N539 N571 N594; P46 P54 P66 P70 P126 P144 P175 P187 P190 P205 P206 P238 P245 P271 P290 P299 P313 P315 P318 P319 P355 P362 P364 P366 P384 P405 P432 P438 P458 P487 P495 P513 P514 P528 P543 P558 P565 P568 P574 P594 P627 P634 P641 P654 P675 P677 P690 P695 P707 P715 P732 P753 P767 P773 P779 P807 P816 P861 P909 P942 P954 P963 P964 P975 P1003 P1029 P1050 P1133 P1141 P1162 P1222 P1226 P1231 P1252 P1263 P1272 P1279 P1302 P1342 P1348 P1361 P1391 P1396 P1414 P1415 P1423.
- **cakes, biscuits, icing** (3 bad, 25 good, 0 short): N175 N240 N308; P29 P52 P122 P126 P134 P144 P205 P207 P221 P245 P271 P287 P319 P327 P362 P479 P514 P528 P543 P641 P709 P767 P873 P929 P963.
- **playing together** (2 bad, 14 good, 1 short): N557 N558; P712 P932 P940 P1007 P1030 P1072 P1110 P1162 P1191 P1242 P1280 P1304 P1308 P1327; M241.
- **employees** (2 bad, 10 good, 0 short): N145 N350; P61 P161 P178 P210 P401 P438 P641 P1146 P1162 P1241.
- **own recipes, more freedom** (8 bad, 19 good, 0 short): N74 N175 N227 N431 N544 N648 N654 N768; P63 P105 P122 P155 P255 P295 P299 P404 P432 P458 P571 P651 P695 P730 P782 P1111 P1284 P1322 P1348.
- **people, weather, day and night outside** (1 bad, 8 good, 0 short): N473; P130 P144 P362 P528 P952 P1066 P1162 P1233.
- **photo mode, closer look** (0 bad, 3 good, 0 short): P304 P319 P1263.
- **time pressure too hard** (5 bad, 8 good, 0 short): N37 N82 N501 N636 N770; P77 P123 P146 P271 P437 P712 P955 P1414.
- **poor graphics** (6 bad, 9 good, 0 short): N178 N308 N387 N389 N473 N560; P72 P86 P114 P127 P129 P309 P402 P768 P1025.
- **music or sound bad** (5 bad, 4 good, 0 short): N308 N419 N422 N610 N772; P35 P241 P648 P1197.
- **automation takes the play away** (3 bad, 10 good, 0 short): N54 N188 N308; P60 P639 P770 P1023 P1090 P1094 P1097 P1190 P1197 P1205.
- **tutorial wordy or tedious** (10 bad, 1 good, 0 short): N254 N316 N337 N486 N612 N647 N716 N734 N757 N767; P1139.
- **achievement does not open** (10 bad, 16 good, 0 short): N125 N240 N389 N432 N535 N572 N635 N679 N715 N772; P229 P545 P560 P614 P702 P765 P918 P999 P1057 P1181 P1209 P1212 P1263 P1273 P1338 P1371.
- **no story, no people** (1 bad, 9 good, 0 short): N769; P356 P357 P446 P528 P908 P1038 P1131 P1233 P1423.
- **a patch made it worse** (8 bad, 0 good, 0 short): N6 N45 N49 N56 N87 N98 N131 N540.
- **too much waiting** (2 bad, 0 good, 0 short): N38 N153.
- **no fun, no reason given** (26 bad, 5 good, 12 short): N190 N244 N291 N335 N352 N358 N384 N481 N502 N523 N568 N570 N575 N584 N607 N613 N659 N664 N687 N701 N712 N726 N751 N753 N767 N780; P692 P696 P706 P768 P886; M22 M25 M26 M29 M30 M33 M37 M43 M46 M54 M55 M56.

### 08-1 The work itself

- **all** (38 bad, 132 good, 7 short): N5 N18 N24 N37 N45 N76 N79 N82 N99 N102 N108 N176 N195 N211 N214 N224 N329 N333 N418 N463 N472 N480 N518 N535 N539 N541 N558 N561 N572 N603 N617 N642 N646 N649 N667 N682 N715 N755; P2 P3 P4 P26 P30 P33 P35 P41 P44 P48 P52 P60 P66 P70 P71 P78 P94 P99 P108 P111 P127 P130 P139 P146 P163 P165 P173 P181 P194 P214 P217 P224 P225 P229 P230 P231 P263 P276 P308 P322 P362 P401 P496 P507 P513 P516 P521 P528 P534 P578 P628 P650 P658 P675 P699 P749 P752 P755 P761 P769 P770 P806 P815 P853 P878 P906 P909 P929 P943 P953 P967 P976 P981 P989 P990 P1001 P1002 P1007 P1029 P1051 P1081 P1094 P1130 P1138 P1139 P1145 P1147 P1148 P1166 P1172 P1184 P1190 P1197 P1205 P1220 P1222 P1225 P1246 P1255 P1257 P1263 P1270 P1274 P1283 P1286 P1297 P1306 P1311 P1314 P1317 P1318 P1321 P1324 P1325 P1328 P1331 P1337 P1344 P1345 P1348 P1351 P1355 P1356 P1362 P1369 P1370 P1377 P1378 P1386 P1387 P1389 P1395; M115 M186 M221 M227 M238 M279 M294.

### 08-2 Calm

- **all** (20 bad, 227 good, 6 short): N23 N24 N65 N82 N151 N265 N315 N326 N329 N360 N473 N479 N541 N594 N617 N632 N654 N660 N667 N705; P2 P10 P12 P23 P26 P44 P45 P53 P87 P88 P92 P94 P99 P108 P116 P124 P127 P144 P153 P163 P164 P168 P169 P173 P179 P188 P200 P207 P209 P211 P217 P220 P228 P234 P235 P237 P240 P242 P245 P251 P252 P270 P278 P281 P295 P297 P306 P310 P314 P315 P320 P331 P354 P357 P363 P369 P370 P372 P374 P379 P394 P401 P405 P409 P428 P435 P438 P446 P452 P457 P469 P476 P478 P479 P483 P487 P489 P500 P510 P522 P536 P541 P546 P562 P566 P571 P583 P589 P617 P618 P633 P634 P635 P637 P645 P653 P660 P690 P709 P710 P712 P714 P722 P733 P751 P758 P763 P766 P769 P788 P789 P792 P801 P802 P811 P817 P818 P823 P826 P827 P828 P839 P850 P852 P860 P861 P863 P866 P868 P873 P876 P879 P880 P881 P890 P902 P910 P915 P919 P927 P929 P945 P946 P947 P949 P971 P974 P978 P981 P982 P990 P1007 P1019 P1022 P1034 P1040 P1058 P1059 P1061 P1067 P1069 P1072 P1075 P1094 P1097 P1098 P1101 P1104 P1105 P1120 P1124 P1128 P1136 P1138 P1143 P1144 P1163 P1175 P1184 P1191 P1197 P1199 P1201 P1215 P1220 P1233 P1238 P1246 P1250 P1254 P1255 P1263 P1275 P1278 P1281 P1283 P1286 P1293 P1294 P1301 P1303 P1312 P1314 P1317 P1321 P1324 P1328 P1332 P1344 P1345 P1349 P1351 P1354 P1356 P1363 P1374 P1379 P1386 P1387 P1392 P1395 P1396 P1399 P1403 P1404 P1413 P1425; M94 M178 M210 M216 M265 M294.

### 08-3 From two hands to a factory

- **all** (14 bad, 140 good, 0 short): N22 N45 N102 N164 N211 N338 N350 N389 N411 N515 N535 N541 N709 N715; P1 P2 P6 P20 P27 P33 P35 P39 P41 P48 P59 P65 P70 P74 P79 P87 P99 P103 P106 P107 P139 P171 P173 P194 P204 P211 P214 P223 P228 P230 P244 P269 P279 P280 P303 P312 P314 P319 P325 P329 P347 P357 P359 P379 P390 P398 P411 P420 P450 P452 P458 P473 P486 P497 P499 P504 P513 P521 P525 P534 P540 P562 P577 P617 P641 P648 P650 P659 P680 P707 P712 P718 P747 P766 P770 P791 P798 P806 P832 P833 P837 P847 P852 P853 P869 P874 P878 P904 P954 P968 P978 P980 P987 P996 P1001 P1016 P1029 P1059 P1071 P1078 P1080 P1081 P1097 P1103 P1117 P1126 P1127 P1139 P1147 P1169 P1176 P1178 P1197 P1217 P1220 P1222 P1223 P1225 P1238 P1244 P1261 P1273 P1277 P1287 P1300 P1320 P1322 P1345 P1354 P1356 P1375 P1385 P1389 P1395 P1396 P1404 P1408 P1411 P1422 P1423.
- **machines take the play away (the "but")** (3 bad, 10 good, 0 short): N54 N188 N308; P60 P639 P770 P1023 P1090 P1094 P1097 P1190 P1197 P1205.

### 08-4 Watching dough become bread

- **all** (5 bad, 74 good, 0 short): every review of the parts below, each once.
- **look of dough, bread, oven** (5 bad, 57 good, 0 short): N9 N15 N32 N54 N541; P6 P30 P49 P59 P63 P108 P127 P155 P168 P173 P214 P267 P279 P281 P304 P319 P322 P401 P403 P470 P516 P571 P579 P616 P625 P720 P730 P752 P755 P757 P776 P831 P874 P897 P922 P968 P997 P1023 P1065 P1140 P1141 P1152 P1191 P1208 P1222 P1263 P1297 P1301 P1322 P1324 P1328 P1331 P1355 P1370 P1385 P1395 P1413.
- **makes hungry, makes you want to bake** (0 bad, 25 good, 0 short): P27 P107 P173 P262 P322 P343 P516 P519 P562 P608 P611 P642 P709 P770 P966 P968 P971 P973 P997 P1023 P1123 P1152 P1322 P1350 P1357.

### 08-5 Many recipes

- **all** (4 bad, 54 good, 0 short): N195 N196 N558 N755; P2 P26 P33 P36 P39 P70 P74 P79 P83 P90 P99 P110 P173 P194 P223 P292 P312 P319 P384 P398 P470 P479 P504 P608 P641 P645 P651 P682 P695 P704 P711 P712 P766 P776 P798 P817 P861 P862 P878 P980 P1007 P1063 P1080 P1097 P1150 P1176 P1178 P1197 P1222 P1287 P1295 P1322 P1395 P1420.

### 08-6 Several orders

- **all** (4 bad, 26 good, 0 short): N211 N535 N572 N755; P2 P60 P65 P66 P75 P303 P306 P378 P423 P761 P805 P852 P854 P869 P881 P1041 P1045 P1065 P1080 P1190 P1231 P1288 P1318 P1324 P1404 P1405.

### 08-7 Secret spice

- **all** (3 bad, 18 good, 0 short): N102 N211 N445; P2 P26 P70 P106 P127 P181 P214 P281 P520 P766 P798 P840 P878 P1029 P1139 P1166 P1183 P1261.

### 08-8 Clients give something back

- **all** (0 bad, 7 good, 0 short): P27 P70 P106 P312 P617 P878 P1244.

### 08-9 Forgiving

- **all** (3 bad, 23 good, 0 short): N18 N518 N535; P30 P47 P173 P217 P295 P319 P333 P363 P516 P636 P840 P922 P964 P1078 P1094 P1172 P1220 P1241 P1270 P1303 P1344 P1395 P1399.

### 08-10 True to life

- **all** (3 bad, 91 good, 0 short): N46 N473 N727; P8 P12 P26 P39 P59 P61 P90 P94 P108 P112 P123 P129 P176 P211 P214 P245 P246 P258 P284 P285 P327 P333 P347 P349 P368 P415 P432 P438 P441 P448 P457 P469 P502 P509 P520 P551 P567 P575 P587 P590 P630 P674 P682 P691 P699 P721 P795 P806 P815 P817 P824 P837 P859 P875 P922 P927 P936 P954 P957 P959 P963 P1007 P1029 P1030 P1055 P1063 P1065 P1103 P1110 P1142 P1156 P1163 P1196 P1197 P1250 P1256 P1257 P1289 P1293 P1296 P1297 P1322 P1324 P1328 P1331 P1356 P1362 P1367 P1384 P1395 P1408.
- **writer works or worked in a bakery or pastry trade (any verdict)** (2 bad, 17 good, 0 short): N214 N267; P8 P31 P61 P84 P94 P246 P318 P327 P575 P690 P705 P880 P1056 P1095 P1348 P1367 P1408.

### 08-11 Easy to finish completely

- **all** (5 bad, 65 good, 0 short): N211 N317 N410 N535 N672; P325 P387 P434 P446 P453 P464 P472 P530 P536 P555 P562 P585 P615 P650 P663 P676 P690 P707 P710 P747 P761 P789 P791 P806 P808 P812 P822 P823 P825 P832 P877 P937 P968 P980 P989 P998 P1024 P1034 P1057 P1078 P1083 P1093 P1101 P1123 P1126 P1140 P1144 P1166 P1208 P1219 P1221 P1222 P1243 P1261 P1271 P1314 P1351 P1352 P1360 P1362 P1365 P1378 P1383 P1389 P1396.

### 08-12 The price in a sale

- **all** (14 bad, 160 good, 1 short): N211 N376 N381 N387 N389 N412 N486 N535 N566 N638 N682 N688 N737 N772; P390 P405 P450 P472 P506 P544 P549 P554 P555 P557 P558 P560 P561 P587 P596 P602 P626 P629 P632 P637 P639 P640 P645 P647 P651 P653 P657 P669 P689 P690 P692 P695 P696 P697 P706 P707 P720 P730 P737 P738 P757 P767 P769 P774 P777 P778 P794 P802 P805 P806 P808 P811 P817 P832 P843 P850 P873 P920 P925 P933 P948 P951 P953 P959 P960 P962 P964 P981 P990 P994 P999 P1001 P1004 P1005 P1009 P1012 P1021 P1041 P1044 P1048 P1051 P1060 P1061 P1062 P1065 P1086 P1101 P1106 P1110 P1115 P1120 P1122 P1126 P1127 P1129 P1140 P1149 P1151 P1152 P1156 P1165 P1166 P1168 P1171 P1173 P1174 P1176 P1181 P1183 P1189 P1203 P1214 P1215 P1216 P1219 P1222 P1227 P1228 P1231 P1250 P1257 P1260 P1261 P1263 P1273 P1274 P1277 P1284 P1285 P1288 P1291 P1294 P1301 P1303 P1307 P1310 P1314 P1317 P1334 P1339 P1341 P1346 P1347 P1351 P1354 P1355 P1363 P1366 P1368 P1370 P1376 P1378 P1381 P1384 P1385 P1391 P1394 P1409 P1424 P1425; M220.
- **price found fair without speaking of a sale (not counted in the point)** (1 bad, 37 good, 1 short): N102; P4 P6 P15 P30 P41 P47 P86 P90 P95 P101 P121 P154 P157 P162 P223 P225 P237 P285 P300 P303 P304 P313 P348 P380 P401 P675 P798 P812 P817 P1038 P1175 P1197 P1232 P1235 P1243 P1276 P1396; M200.

### 08-13 Small sounds and jokes

- **all** (3 bad, 15 good, 1 short): N15 N24 N387; P35 P63 P65 P96 P127 P276 P279 P375 P473 P489 P712 P897 P1002 P1197 P1395; M227.
- **music praised (not counted in the point)** (5 bad, 21 good, 0 short): N108 N126 N329 N387 N558; P10 P66 P79 P215 P228 P251 P281 P310 P333 P409 P424 P499 P504 P536 P562 P579 P910 P1097 P1194 P1276 P1395.

### 08-14 Silly driving

- **all** (14 bad, 69 good, 0 short): N50 N54 N56 N63 N77 N80 N101 N326 N382 N427 N461 N494 N535 N558; P49 P65 P90 P106 P154 P156 P170 P173 P176 P181 P186 P190 P201 P214 P224 P228 P241 P244 P257 P258 P259 P263 P269 P276 P281 P333 P341 P347 P367 P377 P392 P413 P461 P463 P473 P499 P562 P564 P567 P636 P659 P679 P717 P767 P796 P798 P854 P868 P881 P889 P928 P967 P1007 P1019 P1113 P1130 P1145 P1150 P1220 P1233 P1234 P1287 P1322 P1325 P1363 P1395 P1415 P1416 P1420.

### 08-15 A studio that listened

- **all** (3 bad, 32 good, 0 short): N30 N31 N45; P24 P25 P26 P36 P40 P41 P54 P57 P70 P73 P87 P89 P93 P95 P98 P106 P117 P118 P128 P146 P147 P151 P154 P155 P156 P157 P194 P235 P266 P379 P1022 P1118.

### 08-16 Good to look at (new)

- **all** (20 bad, 84 good, 0 short): N24 N32 N39 N54 N65 N69 N78 N108 N126 N183 N242 N329 N373 N480 N482 N558 N584 N673 N686 N738; P2 P6 P12 P35 P39 P41 P49 P58 P59 P79 P104 P105 P173 P185 P194 P214 P228 P245 P251 P284 P285 P300 P304 P333 P356 P375 P384 P401 P424 P458 P470 P485 P503 P516 P530 P536 P562 P579 P616 P645 P674 P704 P712 P747 P752 P776 P787 P794 P798 P824 P879 P881 P908 P936 P997 P1063 P1071 P1081 P1097 P1101 P1105 P1124 P1127 P1131 P1135 P1184 P1202 P1220 P1223 P1232 P1245 P1250 P1276 P1277 P1278 P1282 P1283 P1328 P1331 P1353 P1356 P1384 P1395 P1415.

### 08-17 Hours fly by (new)

- **all** (11 bad, 95 good, 7 short): N45 N52 N145 N350 N365 N389 N447 N558 N627 N750 N760; P39 P59 P75 P107 P166 P172 P181 P199 P200 P207 P214 P222 P223 P235 P243 P250 P329 P332 P333 P340 P344 P349 P350 P351 P364 P394 P434 P463 P473 P494 P499 P516 P523 P532 P548 P554 P563 P570 P585 P592 P594 P598 P607 P627 P628 P629 P631 P642 P652 P661 P668 P688 P697 P725 P730 P739 P753 P755 P760 P771 P786 P807 P835 P838 P848 P853 P863 P882 P906 P949 P969 P987 P1009 P1024 P1046 P1105 P1142 P1167 P1168 P1194 P1200 P1203 P1221 P1244 P1290 P1297 P1312 P1318 P1319 P1324 P1344 P1352 P1384 P1386 P1405; M83 M90 M156 M238 M240 M290 M297.

### 08-18 Easy to learn (new)

- **all** (4 bad, 73 good, 2 short): N45 N76 N144 N333; P6 P10 P12 P23 P55 P95 P105 P127 P152 P173 P197 P204 P205 P225 P240 P249 P251 P256 P287 P329 P331 P350 P375 P387 P402 P409 P424 P446 P463 P480 P503 P504 P513 P562 P571 P616 P633 P635 P638 P648 P663 P669 P704 P767 P776 P789 P791 P794 P798 P857 P868 P914 P922 P937 P948 P1007 P1025 P1078 P1098 P1120 P1131 P1144 P1172 P1191 P1197 P1233 P1235 P1270 P1277 P1286 P1309 P1387 P1395; M205 M259.

### 08-19 The idea (new)

- **all** (82 bad, 38 good, 0 short): N5 N12 N21 N24 N30 N35 N38 N51 N52 N56 N76 N81 N84 N89 N98 N104 N105 N107 N109 N127 N129 N144 N147 N162 N180 N191 N198 N210 N227 N233 N240 N246 N257 N310 N321 N329 N330 N344 N356 N373 N376 N380 N382 N389 N420 N421 N476 N480 N510 N515 N531 N544 N555 N556 N575 N576 N583 N593 N594 N603 N610 N617 N636 N639 N647 N648 N654 N686 N689 N691 N701 N707 N708 N715 N725 N732 N733 N764 N769 N771 N772 N781; P20 P23 P44 P47 P51 P68 P95 P125 P173 P179 P221 P257 P271 P295 P304 P318 P391 P397 P472 P491 P496 P570 P622 P638 P673 P675 P683 P698 P715 P719 P855 P1025 P1046 P1097 P1100 P1103 P1184 P1197.

### Praise without a point of its own

- **good or fun in general** (209 bad, 1130 good, 141 short): N1 N8 N16 N20 N22 N23 N24 N25 N31 N35 N42 N45 N50 N52 N54 N56 N58 N59 N60 N63 N69 N70 N76 N79 N82 N83 N86 N88 N91 N96 N97 N102 N103 N104 N109 N110 N116 N122 N126 N129 N130 N131 N132 N133 N136 N139 N141 N144 N145 N160 N165 N182 N187 N192 N193 N196 N200 N201 N202 N210 N211 N213 N214 N221 N233 N235 N238 N242 N248 N255 N264 N271 N273 N275 N278 N284 N285 N287 N293 N294 N300 N303 N313 N315 N320 N321 N322 N323 N326 N329 N333 N338 N349 N350 N360 N362 N367 N368 N373 N377 N381 N382 N385 N386 N387 N389 N392 N393 N394 N395 N399 N401 N406 N410 N414 N416 N426 N427 N432 N434 N441 N445 N453 N463 N464 N466 N469 N471 N475 N480 N486 N488 N490 N504 N510 N515 N517 N532 N534 N535 N539 N540 N541 N543 N547 N551 N553 N554 N555 N556 N557 N558 N565 N566 N569 N572 N576 N583 N587 N593 N594 N602 N608 N609 N611 N617 N619 N622 N627 N631 N633 N638 N642 N645 N649 N657 N658 N661 N662 N667 N672 N673 N679 N689 N690 N691 N697 N699 N706 N708 N709 N710 N714 N715 N723 N725 N731 N732 N733 N737 N739 N748 N755 N756 N760 N764 N766 N776 N781; P1 P2 P4 P5 P6 P9 P10 P11 P12 P14 P15 P16 P18 P19 P20 P21 P22 P23 P24 P27 P29 P30 P33 P35 P36 P39 P41 P43 P44 P45 P46 P47 P49 P51 P52 P53 P54 P55 P57 P59 P60 P61 P64 P65 P66 P67 P68 P69 P70 P71 P72 P73 P74 P75 P76 P77 P78 P79 P81 P83 P84 P85 P86 P87 P88 P90 P91 P92 P94 P95 P96 P97 P99 P100 P101 P102 P105 P106 P107 P108 P110 P111 P112 P113 P114 P115 P116 P117 P118 P119 P120 P121 P122 P123 P124 P126 P128 P129 P130 P131 P132 P133 P134 P136 P138 P139 P140 P143 P144 P145 P147 P148 P149 P151 P152 P153 P154 P155 P157 P158 P159 P160 P161 P162 P163 P164 P165 P166 P167 P168 P169 P170 P171 P172 P173 P175 P176 P177 P178 P179 P180 P181 P182 P183 P184 P185 P186 P187 P188 P189 P190 P191 P192 P193 P194 P195 P197 P199 P200 P201 P202 P203 P204 P205 P206 P207 P209 P210 P211 P212 P213 P214 P215 P216 P217 P219 P220 P222 P223 P224 P225 P226 P227 P228 P229 P230 P231 P232 P233 P234 P235 P236 P237 P238 P239 P240 P241 P242 P243 P244 P245 P248 P249 P250 P251 P252 P253 P256 P257 P258 P259 P260 P262 P264 P265 P266 P267 P269 P270 P271 P272 P273 P275 P276 P277 P278 P279 P281 P282 P283 P284 P285 P286 P287 P289 P290 P291 P292 P293 P294 P295 P296 P297 P298 P299 P300 P302 P303 P305 P306 P307 P308 P309 P310 P311 P312 P313 P314 P315 P316 P317 P318 P319 P320 P322 P323 P324 P325 P326 P327 P328 P329 P330 P331 P332 P333 P334 P335 P338 P339 P340 P341 P342 P343 P344 P345 P346 P347 P348 P349 P350 P351 P354 P355 P357 P358 P359 P360 P361 P362 P363 P364 P366 P367 P368 P369 P370 P372 P373 P374 P375 P376 P377 P378 P379 P380 P382 P383 P384 P385 P386 P387 P388 P389 P390 P392 P393 P394 P395 P396 P397 P398 P399 P400 P401 P402 P403 P404 P405 P406 P407 P408 P409 P410 P411 P413 P414 P416 P417 P418 P420 P421 P422 P424 P425 P426 P427 P428 P429 P430 P432 P433 P434 P435 P437 P438 P439 P440 P441 P443 P444 P445 P446 P448 P449 P450 P451 P452 P453 P454 P455 P456 P457 P458 P459 P460 P461 P463 P464 P465 P466 P467 P468 P470 P472 P473 P475 P476 P478 P479 P480 P482 P483 P486 P487 P488 P489 P490 P491 P493 P495 P496 P497 P498 P499 P500 P501 P502 P503 P504 P505 P506 P507 P509 P510 P511 P513 P514 P516 P517 P518 P520 P521 P522 P523 P525 P526 P527 P528 P529 P530 P535 P536 P537 P538 P540 P541 P542 P543 P544 P545 P547 P548 P549 P550 P551 P553 P554 P555 P557 P558 P561 P562 P564 P565 P566 P567 P568 P569 P570 P571 P573 P574 P575 P576 P577 P578 P579 P580 P581 P582 P583 P584 P585 P586 P587 P588 P589 P590 P591 P592 P593 P594 P595 P596 P597 P598 P599 P600 P601 P602 P603 P604 P606 P607 P608 P611 P614 P615 P616 P617 P618 P619 P620 P623 P624 P625 P626 P627 P628 P629 P631 P632 P633 P634 P635 P637 P638 P639 P641 P642 P643 P645 P646 P647 P648 P649 P650 P651 P652 P653 P654 P655 P656 P657 P659 P660 P661 P662 P663 P664 P666 P667 P668 P669 P670 P671 P672 P674 P675 P676 P677 P678 P679 P680 P681 P682 P683 P684 P685 P686 P689 P690 P691 P694 P695 P697 P698 P700 P702 P703 P704 P709 P710 P711 P712 P713 P714 P715 P717 P718 P720 P721 P722 P723 P726 P727 P730 P731 P732 P733 P734 P737 P738 P739 P740 P741 P742 P743 P744 P746 P747 P748 P749 P750 P751 P752 P753 P756 P757 P758 P760 P761 P763 P764 P765 P766 P767 P769 P770 P771 P773 P775 P776 P777 P778 P779 P780 P782 P783 P785 P786 P787 P788 P790 P791 P792 P794 P795 P796 P797 P798 P799 P800 P801 P802 P804 P805 P806 P807 P808 P809 P811 P812 P813 P814 P815 P816 P817 P818 P819 P821 P822 P823 P824 P825 P826 P827 P828 P830 P832 P833 P836 P837 P838 P839 P840 P841 P842 P843 P844 P847 P848 P849 P850 P852 P853 P854 P855 P856 P857 P858 P861 P862 P863 P865 P866 P867 P868 P869 P873 P874 P875 P876 P878 P879 P880 P881 P883 P884 P887 P888 P890 P891 P893 P895 P896 P897 P898 P901 P902 P903 P904 P909 P910 P911 P912 P913 P914 P915 P916 P917 P918 P919 P920 P922 P923 P926 P927 P928 P929 P933 P935 P936 P937 P938 P940 P941 P942 P943 P945 P946 P947 P948 P949 P951 P952 P953 P954 P955 P956 P957 P958 P960 P961 P962 P964 P966 P967 P968 P969 P971 P972 P973 P974 P975 P976 P977 P978 P979 P980 P982 P983 P984 P986 P987 P988 P989 P991 P992 P993 P994 P995 P996 P997 P998 P999 P1000 P1001 P1002 P1003 P1004 P1006 P1007 P1008 P1010 P1011 P1013 P1014 P1015 P1016 P1017 P1018 P1019 P1021 P1022 P1024 P1025 P1026 P1027 P1029 P1030 P1031 P1032 P1033 P1034 P1035 P1036 P1037 P1039 P1040 P1041 P1042 P1043 P1044 P1045 P1046 P1047 P1048 P1049 P1050 P1052 P1053 P1055 P1056 P1057 P1058 P1059 P1060 P1061 P1062 P1063 P1065 P1068 P1069 P1070 P1071 P1072 P1076 P1077 P1078 P1080 P1081 P1082 P1083 P1085 P1086 P1087 P1088 P1090 P1091 P1092 P1093 P1094 P1095 P1096 P1097 P1098 P1100 P1101 P1102 P1104 P1105 P1108 P1110 P1112 P1115 P1116 P1117 P1118 P1120 P1122 P1123 P1124 P1126 P1127 P1128 P1130 P1132 P1133 P1134 P1135 P1136 P1137 P1138 P1141 P1142 P1144 P1145 P1147 P1148 P1149 P1150 P1151 P1153 P1154 P1155 P1157 P1160 P1161 P1162 P1163 P1164 P1165 P1168 P1169 P1170 P1172 P1173 P1174 P1175 P1176 P1177 P1178 P1179 P1182 P1184 P1185 P1186 P1187 P1188 P1190 P1191 P1192 P1193 P1194 P1196 P1197 P1199 P1200 P1201 P1202 P1203 P1206 P1207 P1208 P1209 P1210 P1211 P1217 P1219 P1220 P1221 P1222 P1223 P1224 P1225 P1226 P1227 P1231 P1232 P1234 P1235 P1236 P1238 P1239 P1240 P1241 P1243 P1244 P1245 P1248 P1249 P1250 P1251 P1252 P1254 P1255 P1256 P1257 P1258 P1259 P1260 P1262 P1264 P1265 P1266 P1267 P1268 P1270 P1271 P1272 P1273 P1274 P1275 P1276 P1277 P1279 P1280 P1281 P1282 P1283 P1284 P1285 P1286 P1287 P1288 P1289 P1290 P1291 P1292 P1296 P1297 P1298 P1299 P1303 P1304 P1305 P1306 P1307 P1308 P1311 P1312 P1313 P1314 P1316 P1318 P1319 P1320 P1322 P1324 P1325 P1326 P1327 P1332 P1333 P1334 P1335 P1336 P1337 P1338 P1340 P1341 P1342 P1343 P1344 P1345 P1346 P1347 P1348 P1350 P1352 P1354 P1355 P1357 P1359 P1360 P1362 P1363 P1365 P1366 P1367 P1368 P1369 P1370 P1371 P1372 P1373 P1374 P1376 P1378 P1379 P1382 P1383 P1384 P1385 P1386 P1389 P1390 P1391 P1393 P1394 P1395 P1396 P1397 P1398 P1399 P1400 P1401 P1403 P1404 P1405 P1406 P1407 P1408 P1409 P1410 P1411 P1412 P1413 P1414 P1415 P1416 P1417 P1418 P1421 P1422 P1423 P1424 P1425; M76 M77 M78 M79 M80 M82 M87 M88 M89 M90 M93 M96 M97 M98 M99 M100 M101 M102 M104 M106 M108 M109 M110 M114 M117 M119 M120 M122 M123 M124 M125 M127 M128 M129 M130 M131 M132 M133 M134 M139 M140 M141 M142 M144 M145 M148 M149 M150 M152 M153 M154 M155 M156 M158 M159 M160 M161 M163 M164 M166 M168 M169 M170 M174 M176 M177 M179 M180 M183 M187 M190 M192 M193 M196 M197 M199 M200 M201 M202 M207 M209 M211 M213 M214 M215 M216 M218 M219 M222 M223 M227 M228 M230 M231 M232 M233 M234 M239 M242 M247 M248 M249 M252 M253 M257 M259 M260 M261 M262 M263 M264 M266 M267 M268 M269 M270 M271 M273 M274 M276 M277 M279 M281 M282 M283 M284 M285 M286 M287 M289 M292 M293 M295 M296 M298 M302 M303 M306 M307 M308 M309.
- **faults are funny** (2 bad, 8 good, 0 short): N18 N145; P271 P506 P536 P561 P652 P743 P764 P881.
- **menus praised** (0 bad, 7 good, 0 short): P6 P251 P319 P1063 P1097 P1370 P1395.

### No point possible

- **joke or groan only** (3 bad, 61 good, 4 short): N177 N379 N618; P7 P50 P142 P218 P261 P337 P371 P381 P419 P442 P447 P477 P481 P484 P492 P515 P539 P556 P559 P572 P605 P609 P610 P612 P613 P621 P687 P693 P716 P735 P736 P745 P759 P829 P845 P846 P871 P892 P894 P905 P907 P931 P939 P944 P970 P985 P1028 P1064 P1079 P1099 P1107 P1114 P1180 P1198 P1204 P1230 P1253 P1323 P1329 P1358 P1388; M15 M27 M112 M167.
- **nothing that can be coded** (2 bad, 20 good, 78 short): N148 N446; P13 P17 P37 P137 P174 P268 P288 P701 P864 P872 P899 P924 P950 P965 P1073 P1089 P1109 P1269 P1315 P1380; M1 M6 M8 M13 M19 M31 M38 M41 M44 M47 M65 M69 M71 M81 M84 M85 M86 M91 M92 M103 M105 M107 M111 M113 M116 M118 M121 M126 M136 M138 M143 M146 M147 M151 M157 M162 M165 M171 M173 M175 M182 M184 M188 M191 M194 M195 M198 M203 M204 M206 M208 M224 M225 M226 M229 M235 M236 M237 M243 M244 M245 M246 M250 M251 M254 M255 M256 M272 M275 M278 M280 M288 M291 M299 M300 M301 M304 M305.

## Smaller counts used in the manual

| What | Reviews |
|---|---|
| Wish for an own shop said outright (part of 09-11) | good: P30 P52 P60 P149 P161 P173 P184 P190 P210 P221 P362 P368 P378 P408 P420 P432 P505 P543 P622 P634 P641 P757 P767 P810 P830 P839 P1190 P1267 P1348 P1415 (30; P1190 repeats the text of P60); bad: N22 N35 N56 N111 N274 N459 (6) |
| View from above named as a fault (part of 09-3) | N101 N171 N211 N472 P272 P282 P365 P424 P441 P470 P589 P904 P1228 P1348 P1384 (15) |
| Tutorial blocked and money given back (part of 09-4) | 24 of 93 bad, 1 of 29 good |
| Bad reviews about the left studio that also call the game good or fun | 52 of 122 |
| Bad reviews that call the game good or fun | 209 of 786; 186 of these name a fault, lost work or the left studio |
| Writers from the trade who find it true to life | P8 P61 P94 P246 P327 P575 P1367 P1408 (8 of 19); who miss a step or find something wrong: N267 P8 P61 P318 |
| Cooking Simulator named, or "cooking sims" (word search) | 14 bad, 23 good |
| GTA named (word search) | 6 bad, 25 good |
| Music praised or blamed | 9 bad, 25 good |
| "Studio that listened" by month | 30 of 35 first written in May 2022 |

## Reviews that are cited in a point without carrying its code

They stand there for another reason, and this is all of them (tested by script):

- the publisher's answer under the review is meant: N116, N319, N93 (09-5), N5 (09-8), P266 (09-3), P698 (09-20), P134 (08-10);
- the other side or the "But" of a point: N636 (08-2), P1385 (08-5), P497, P1314, N223 (08-7), N389, N646, P1263 (08-11), N473, P86, P114 (08-16), P96, P1059 (09-3), P1118 (09-5), P1286 (09-8), P251, P1222 (09-18), P1094 (09-19);
- a plain fact: N308 (09-14, cuts only on the baguette), P1102, N223 (09-17, what can be pushed).

