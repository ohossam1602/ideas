# Brewmaster: Beer Brewing Simulator: own counts

Written by `_work/tmp/r2/count.py`; do not edit by hand. Source: 1,298 Steam reviews (`_work/reviews/raw.jsonl`), read 2026-12-25; every text read in full and coded by hand on 2026-12-26, then every code tested with word lists in many languages.

Base: 301 negative and 884 positive review texts (1185). Another 113 reviews hold only a word or a sign (18 negative M1-M18, 95 positive M19-M113); they are counted apart. One review can count for several points. The codes and their rules: `_work/tmp/r2/scheme.md`.

## Points of 09 (complaints)

| Point | Name | Code | Negative of 301 | Positive of 884 | Together | Short ones |
|---|---|---|---|---|---|---|
| 1 | Support stopped, bugs stay for ever | D1 | 102 | 20 | 122 | 3 |
| 2 | Bugs of all kinds | D2 | 140 | 97 | 237 | 4 |
| 3 | Too much waiting and repeating | D3 | 62 | 41 | 103 | 0 |
| 4 | No scales, coarse pouring | D4 | 31 | 41 | 72 | 1 |
| 5 | Clumsy controls and menus | D5 | 49 | 45 | 94 | 1 |
| 6 | Jobs feel unfair | D6 | 22 | 21 | 43 | 0 |
| 7 | The recipe is not where you need it | D7 | 10 | 6 | 16 | 0 |
| 8 | Equipment and methods not explained | D8 | 32 | 21 | 53 | 0 |
| 9 | "Not enough room" and dead ends | D9 | 21 | 18 | 39 | 0 |
| 10 | Nothing left to do, nothing at stake | D10 | 17 | 12 | 29 | 0 |
| 11 | Experts miss real methods | D11 | 29 | 32 | 61 | 0 |
| 12 | No customers, no selling | D12 | 5 | 21 | 26 | 0 |
| 13 | The end is a page of numbers, no taste | D13 | 8 | 38 | 46 | 0 |
| 14 | Hard to find the right ingredient | D14 | 7 | 11 | 18 | 0 |
| 15 | Narrow view, no wide screens | D15 | 12 | 4 | 16 | 0 |
| 16 | Official recipes miss their own goal | D16 | 9 | 12 | 21 | 0 |
| 17 | Too much at once for beginners | D17 | 17 | 13 | 30 | 1 |
| 18 | It runs slowly or stutters | D18 | 13 | 14 | 27 | 1 |
| 19 | Classics from home are missing | D19 | 8 | 9 | 17 | 0 |
| 20 | Small comforts are missing | D20 | 12 | 30 | 42 | 0 |
| 21 | Own language missing or badly set | DL | 7 | 26 | 33 | 3 |
| 22 | Only one kind of product | OTH | 1 | 20 | 21 | 0 |
| 23 | It feels unfinished | DU | 36 | 8 | 44 | 0 |

Rank by frequency (negative texts): 2 (140); 1 (102); 3 (62); 5 (49); 23 (36); 8 (32); 4 (31); 11 (29); 6 (22); 9 (21); 10 (17); 17 (17); 18 (13); 15 (12); 20 (12); 7 (10); 16 (9); 13 (8); 19 (8); 14 (7); 21 (7); 12 (5); 22 (1)

Rank by both together: 2 (237); 1 (122); 3 (103); 5 (94); 4 (72); 11 (61); 8 (53); 13 (46); 23 (44); 6 (43); 20 (42); 9 (39); 21 (33); 17 (30); 10 (29); 18 (27); 12 (26); 16 (21); 22 (21); 14 (18); 19 (17); 7 (16); 15 (16)

## Points of 08 (praise)

| Point | Name | Code | Negative of 301 | Positive of 884 | Together | Short ones |
|---|---|---|---|---|---|---|
| 1 | You learn how a real craft works | L1 | 15 | 164 | 179 | 3 |
| 2 | Calm, nothing hurries you | L2 | 8 | 128 | 136 | 1 |
| 3 | It feels true and detailed | L3 | 20 | 190 | 210 | 2 |
| 4 | Works for people who do not like the product | L4 | 1 | 17 | 18 | 0 |
| 5 | You may mix anything | L5 | 13 | 132 | 145 | 0 |
| 6 | Liquid, foam and glass look delicious | L6+TH | 1 | 40 | 41 | 0 |
| 7 | Hitting the target feels great | L7 | 1 | 35 | 36 | 0 |
| 8 | Own name, label, bottle and glass | L8 | 6 | 29 | 35 | 0 |
| 9 | Magazine, jobs and articles | L9 | 6 | 54 | 60 | 0 |
| 10 | The dull work is left out | L10 | 3 | 27 | 30 | 0 |
| 11 | You cannot really fail | L11 | 2 | 20 | 22 | 0 |
| 12 | A house to furnish | L12 | 0 | 16 | 16 | 0 |
| 13 | Time flies | L13 | 0 | 58 | 58 | 3 |
| 14 | It brings people to a real hobby | L14 | 2 | 39 | 41 | 0 |
| 15 | The price, above all in a sale | L15 | 2 | 32 | 34 | 0 |
| 16 | It runs well, on small machines too | L16 | 0 | 15 | 15 | 0 |
| 17 | The idea itself, a rare subject | POT | 50 | 19 | 69 | 0 |
| 18 | The look of the house and the game | G | 21 | 40 | 61 | 0 |
| 19 | An easy start, a good first lesson | TU | 1 | 41 | 42 | 1 |

Rank by frequency (positive texts): 3 (190); 1 (164); 5 (132); 2 (128); 13 (58); 9 (54); 19 (41); 6 (40); 18 (40); 14 (39); 7 (35); 15 (32); 8 (29); 10 (27); 11 (20); 17 (19); 4 (17); 12 (16); 16 (15)

Rank by both together: 3 (210); 1 (179); 5 (145); 2 (136); 17 (69); 18 (61); 9 (60); 13 (58); 19 (42); 6 (41); 14 (41); 7 (36); 8 (35); 15 (34); 10 (30); 11 (22); 4 (18); 12 (16); 16 (15)

## Parts and smaller things

| Code | Meaning | Negative | Positive | Short ones |
|---|---|---|---|---|
| D1d | says it is NOT abandoned (against 09-1) | 0 | 2 | 0 |
| MOD | closed or hostile to modders (part of 09-1) | 8 | 1 | 0 |
| MODN | other remark on mods | 1 | 0 | 0 |
| D2e | fault of pump, chiller or tube (part of 09-2) | 29 | 33 | 0 |
| PS | sound of a pump or tool never stops (part of 09-2) | 11 | 8 | 0 |
| TP | tap gives no water (part of 09-2) | 3 | 4 | 0 |
| DC | crash, freeze or game does not start (part of 09-2) | 14 | 6 | 0 |
| PATCH | a patch made it worse | 3 | 1 | 0 |
| D3t | the slow tap (part of 09-3) | 9 | 0 | 0 |
| T | asks for a timer or alarm (counted with 09-4 only where scales are named too) | 8 | 5 | 0 |
| D8s | stuck in the first lesson (part of 09-8) | 6 | 0 | 0 |
| D13j | only the joke that one cannot drink it (part of 09-13) | 3 | 31 | 0 |
| DB | calls it boring | 26 | 10 | 0 |
| DF | no fun or not for me, no other reason | 12 | 3 | 1 |
| DP | too dear | 6 | 3 | 0 |
| SALE | advises to buy only in a sale | 8 | 12 | 0 |
| DMP | wishes to play together | 0 | 5 | 0 |
| POL | dislikes the political posters | 2 | 2 | 0 |
| GN | finds it ugly | 1 | 2 | 0 |
| ND | says they do not drink, hardly drink or do not like beer | 5 | 20 | 0 |
| B | brews or has brewed, or has worked at a brewery | 17 | 70 | 0 |
| SUB | plays because they cannot brew at home (now) | 0 | 19 | 0 |
| TH | makes thirsty (part of 08-6) | 1 | 26 | 0 |
| L6 | praises the look of the drink (part of 08-6) | 0 | 21 | 0 |
| SD | names the Steam Deck (part of 08-16) | 0 | 4 | 0 |
| V | variety: many ingredients, styles, tools | 3 | 22 | 0 |
| SND | music or sound praised | 3 | 18 | 0 |
| DEV | the studio praised | 1 | 17 | 0 |
| STORY | likes the story, letters or friends | 1 | 15 | 0 |
| C | controls or menus praised | 0 | 12 | 0 |
| REC | recommends or likes it (also) without a reason | 33 | 272 | 42 |
| PN | "bad" without a reason | 2 | 0 | 3 |
| X | only a joke, groan or remark | 3 | 145 | 43 |

## By year

All texts of the year first, then the texts that name the point (negative / positive).

| Point | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| All texts | 77 / 444 | 54 / 127 | 67 / 141 | 54 / 94 | 49 / 78 |
| All reviews, short ones too | 82 / 480 (85.4% positive) | 57 / 144 (71.6% positive) | 71 / 153 (68.3% positive) | 58 / 113 (66.1% positive) | 51 / 89 (63.6% positive) |
| 09-1 Support stopped, bugs stay for ever | 14 / 0 | 23 / 4 | 41 / 4 | 15 / 7 | 9 / 5 |
| 09-2 Bugs of all kinds | 35 / 41 | 23 / 15 | 38 / 13 | 27 / 15 | 17 / 13 |
| 09-3 Too much waiting and repeating | 11 / 9 | 8 / 6 | 16 / 10 | 15 / 10 | 12 / 6 |
| 09-4 No scales, coarse pouring | 14 / 26 | 6 / 6 | 6 / 4 | 3 / 2 | 2 / 3 |
| 09-5 Clumsy controls and menus | 15 / 23 | 9 / 8 | 11 / 7 | 5 / 3 | 9 / 4 |
| 09-6 Jobs feel unfair | 10 / 8 | 1 / 5 | 6 / 8 | 2 / 0 | 3 / 0 |
| 09-7 The recipe is not where you need it | 5 / 3 | 2 / 1 | 2 / 1 | 1 / 0 | 0 / 1 |
| 09-8 Equipment and methods not explained | 15 / 11 | 3 / 5 | 4 / 4 | 1 / 0 | 9 / 1 |
| 09-9 "Not enough room" and dead ends | 7 / 8 | 3 / 2 | 5 / 1 | 3 / 5 | 3 / 2 |
| 09-10 Nothing left to do, nothing at stake | 5 / 6 | 2 / 2 | 2 / 1 | 5 / 3 | 3 / 0 |
| 09-11 Experts miss real methods | 10 / 22 | 7 / 3 | 3 / 1 | 6 / 5 | 3 / 1 |
| 09-12 No customers, no selling | 3 / 11 | 0 / 5 | 2 / 0 | 0 / 3 | 0 / 2 |
| 09-13 The end is a page of numbers, no taste | 4 / 21 | 0 / 7 | 0 / 4 | 1 / 4 | 3 / 2 |
| 09-14 Hard to find the right ingredient | 3 / 9 | 2 / 0 | 0 / 1 | 1 / 0 | 1 / 1 |
| 09-15 Narrow view, no wide screens | 2 / 2 | 4 / 1 | 4 / 0 | 1 / 1 | 1 / 0 |
| 09-16 Official recipes miss their own goal | 2 / 5 | 1 / 1 | 3 / 4 | 1 / 1 | 2 / 1 |
| 09-17 Too much at once for beginners | 5 / 6 | 2 / 2 | 4 / 1 | 2 / 0 | 4 / 4 |
| 09-18 It runs slowly or stutters | 2 / 2 | 0 / 3 | 4 / 2 | 1 / 2 | 6 / 5 |
| 09-19 Classics from home are missing | 1 / 4 | 3 / 2 | 2 / 0 | 1 / 2 | 1 / 1 |
| 09-20 Small comforts are missing | 6 / 17 | 1 / 3 | 4 / 5 | 1 / 2 | 0 / 3 |
| 09-21 Own language missing or badly set | 3 / 16 | 2 / 1 | 1 / 4 | 1 / 3 | 0 / 2 |
| 09-22 Only one kind of product | 1 / 10 | 0 / 2 | 0 / 2 | 0 / 4 | 0 / 2 |
| 09-23 It feels unfinished | 9 / 1 | 6 / 3 | 11 / 4 | 6 / 0 | 4 / 0 |
| 08-1 You learn how a real craft works | 4 / 86 | 0 / 23 | 6 / 28 | 0 / 17 | 5 / 10 |
| 08-2 Calm, nothing hurries you | 2 / 63 | 1 / 20 | 3 / 16 | 1 / 20 | 1 / 9 |
| 08-3 It feels true and detailed | 6 / 101 | 3 / 24 | 7 / 29 | 1 / 21 | 3 / 15 |
| 08-4 Works for people who do not like the product | 0 / 9 | 0 / 1 | 0 / 1 | 1 / 3 | 0 / 3 |
| 08-5 You may mix anything | 6 / 70 | 1 / 14 | 4 / 18 | 1 / 17 | 1 / 13 |
| 08-6 Liquid, foam and glass look delicious | 1 / 26 | 0 / 2 | 0 / 5 | 0 / 3 | 0 / 4 |
| 08-7 Hitting the target feels great | 0 / 23 | 0 / 2 | 1 / 4 | 0 / 2 | 0 / 4 |
| 08-8 Own name, label, bottle and glass | 3 / 17 | 0 / 0 | 2 / 2 | 1 / 6 | 0 / 4 |
| 08-9 Magazine, jobs and articles | 4 / 30 | 0 / 6 | 1 / 7 | 1 / 9 | 0 / 2 |
| 08-10 The dull work is left out | 0 / 16 | 1 / 5 | 1 / 4 | 0 / 1 | 1 / 1 |
| 08-11 You cannot really fail | 1 / 12 | 1 / 2 | 0 / 2 | 0 / 3 | 0 / 1 |
| 08-12 A house to furnish | 0 / 8 | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| 08-13 Time flies | 0 / 34 | 0 / 6 | 0 / 8 | 0 / 6 | 0 / 4 |
| 08-14 It brings people to a real hobby | 0 / 18 | 1 / 14 | 0 / 4 | 0 / 1 | 1 / 2 |
| 08-15 The price, above all in a sale | 1 / 15 | 0 / 1 | 0 / 5 | 1 / 7 | 0 / 4 |
| 08-16 It runs well, on small machines too | 0 / 8 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 2 |
| 08-17 The idea itself, a rare subject | 9 / 13 | 12 / 1 | 14 / 2 | 9 / 2 | 6 / 1 |
| 08-18 The look of the house and the game | 9 / 18 | 3 / 6 | 6 / 5 | 3 / 10 | 0 / 1 |
| 08-19 An easy start, a good first lesson | 1 / 22 | 0 / 3 | 0 / 7 | 0 / 8 | 0 / 1 |
| (D2e) | 6 / 9 | 4 / 8 | 8 / 3 | 6 / 7 | 5 / 6 |
| (PS) | 0 / 0 | 2 / 1 | 4 / 2 | 4 / 3 | 1 / 2 |
| (D18) | 2 / 2 | 0 / 3 | 4 / 2 | 1 / 2 | 6 / 5 |
| (DC) | 4 / 2 | 5 / 1 | 2 / 2 | 3 / 1 | 0 / 0 |
| (MOD) | 1 / 0 | 2 / 1 | 2 / 0 | 3 / 0 | 0 / 0 |
| (SALE) | 2 / 0 | 1 / 1 | 2 / 5 | 3 / 3 | 0 / 3 |

## By hours played (at the time of writing) and money given back

| Negative texts naming | Number | Median hours | under 1 h | under 2 h | 20 h or more | marked refunded |
|---|---|---|---|---|---|---|
| all negative texts | 301 | 3.3 | 84 | 119 | 47 | 40 |
| 09-1 Support stopped, bugs stay for ever | 102 | 13.1 | 11 | 17 | 34 | 8 |
| 09-2 Bugs of all kinds | 140 | 7.2 | 19 | 30 | 39 | 9 |
| 09-3 Too much waiting and repeating | 62 | 2.2 | 19 | 30 | 1 | 12 |
| 09-4 No scales, coarse pouring | 31 | 5.1 | 5 | 8 | 8 | 1 |
| 09-5 Clumsy controls and menus | 49 | 1.4 | 21 | 28 | 4 | 9 |
| 09-6 Jobs feel unfair | 22 | 21.6 | 0 | 2 | 11 | 1 |
| 09-7 The recipe is not where you need it | 10 | 4.4 | 3 | 3 | 0 | 0 |
| 09-8 Equipment and methods not explained | 32 | 3.5 | 7 | 13 | 7 | 4 |
| 09-9 "Not enough room" and dead ends | 21 | 3.6 | 2 | 8 | 2 | 1 |
| 09-10 Nothing left to do, nothing at stake | 17 | 3.1 | 1 | 4 | 1 | 3 |
| 09-11 Experts miss real methods | 29 | 2.9 | 11 | 13 | 1 | 3 |
| 09-12 No customers, no selling | 5 | 7.8 | 1 | 1 | 0 | 2 |
| 09-13 The end is a page of numbers, no taste | 8 | 0.6 | 5 | 5 | 0 | 3 |
| 09-14 Hard to find the right ingredient | 7 | 5.2 | 1 | 1 | 3 | 0 |
| 09-15 Narrow view, no wide screens | 12 | 0.6 | 8 | 9 | 1 | 3 |
| 09-16 Official recipes miss their own goal | 9 | 14.0 | 0 | 1 | 4 | 1 |
| 09-17 Too much at once for beginners | 17 | 1.0 | 8 | 9 | 1 | 5 |
| 09-18 It runs slowly or stutters | 13 | 3.0 | 3 | 3 | 3 | 2 |
| 09-19 Classics from home are missing | 8 | 4.0 | 2 | 3 | 2 | 2 |
| 09-20 Small comforts are missing | 12 | 4.8 | 2 | 5 | 2 | 3 |
| 09-21 Own language missing or badly set | 7 | 3.4 | 2 | 2 | 2 | 1 |
| 09-22 Only one kind of product | 1 | 14.0 | 0 | 0 | 0 | 0 |
| 09-23 It feels unfinished | 36 | 7.9 | 4 | 6 | 10 | 2 |
| (DC) crashes | 14 | 3.5 | 2 | 3 | 1 | 0 |
| (DB) boring | 26 | 1.6 | 6 | 15 | 0 | 7 |

| Positive texts naming | Number | Median hours | under 1 h | under 2 h | 20 h or more | marked refunded |
|---|---|---|---|---|---|---|
| all positive texts | 884 | 5.0 | 90 | 203 | 118 | 11 |
| 09-1 Support stopped, bugs stay for ever | 20 | 15.9 | 0 | 0 | 9 | 0 |
| 09-2 Bugs of all kinds | 97 | 9.3 | 5 | 7 | 27 | 0 |
| 09-3 Too much waiting and repeating | 41 | 8.3 | 4 | 5 | 10 | 1 |
| 09-4 No scales, coarse pouring | 41 | 6.0 | 2 | 8 | 5 | 1 |
| 09-5 Clumsy controls and menus | 45 | 3.9 | 6 | 14 | 7 | 2 |
| 09-6 Jobs feel unfair | 21 | 40.2 | 1 | 1 | 13 | 0 |
| 09-7 The recipe is not where you need it | 6 | 6.2 | 0 | 0 | 1 | 0 |
| 09-8 Equipment and methods not explained | 21 | 7.5 | 0 | 1 | 5 | 0 |
| 09-9 "Not enough room" and dead ends | 18 | 6.8 | 1 | 1 | 4 | 0 |
| 09-10 Nothing left to do, nothing at stake | 12 | 26.1 | 0 | 1 | 6 | 0 |
| 09-11 Experts miss real methods | 32 | 3.9 | 3 | 7 | 4 | 1 |
| 09-12 No customers, no selling | 21 | 5.2 | 0 | 3 | 3 | 0 |
| 09-13 The end is a page of numbers, no taste | 38 | 5.5 | 6 | 9 | 3 | 0 |
| 09-14 Hard to find the right ingredient | 11 | 15.1 | 0 | 0 | 5 | 0 |
| 09-15 Narrow view, no wide screens | 4 | 0.7 | 3 | 3 | 0 | 0 |
| 09-16 Official recipes miss their own goal | 12 | 23.4 | 0 | 0 | 7 | 0 |
| 09-17 Too much at once for beginners | 13 | 3.2 | 4 | 6 | 2 | 1 |
| 09-18 It runs slowly or stutters | 14 | 13.6 | 1 | 1 | 5 | 0 |
| 09-19 Classics from home are missing | 9 | 9.2 | 0 | 0 | 1 | 0 |
| 09-20 Small comforts are missing | 30 | 6.3 | 1 | 5 | 4 | 1 |
| 09-21 Own language missing or badly set | 26 | 2.5 | 5 | 12 | 5 | 2 |
| 09-22 Only one kind of product | 20 | 9.1 | 1 | 1 | 5 | 1 |
| 09-23 It feels unfinished | 8 | 13.8 | 0 | 0 | 2 | 0 |
| 08-1 You learn how a real craft works | 164 | 4.2 | 15 | 31 | 25 | 2 |
| 08-2 Calm, nothing hurries you | 128 | 6.2 | 4 | 16 | 22 | 0 |
| 08-3 It feels true and detailed | 190 | 4.5 | 15 | 42 | 24 | 1 |
| 08-4 Works for people who do not like the product | 17 | 3.0 | 1 | 7 | 0 | 1 |
| 08-5 You may mix anything | 132 | 6.5 | 5 | 16 | 24 | 0 |
| 08-6 Liquid, foam and glass look delicious | 40 | 3.6 | 5 | 14 | 5 | 0 |
| 08-7 Hitting the target feels great | 35 | 8.2 | 3 | 7 | 12 | 0 |
| 08-8 Own name, label, bottle and glass | 29 | 6.3 | 3 | 8 | 8 | 0 |
| 08-9 Magazine, jobs and articles | 54 | 6.4 | 1 | 3 | 12 | 0 |
| 08-10 The dull work is left out | 27 | 5.0 | 2 | 4 | 4 | 0 |
| 08-11 You cannot really fail | 20 | 6.6 | 2 | 2 | 1 | 0 |
| 08-12 A house to furnish | 16 | 8.9 | 1 | 1 | 7 | 0 |
| 08-13 Time flies | 58 | 9.6 | 0 | 6 | 16 | 0 |
| 08-14 It brings people to a real hobby | 39 | 9.6 | 1 | 3 | 11 | 0 |
| 08-15 The price, above all in a sale | 32 | 5.1 | 2 | 5 | 8 | 0 |
| 08-16 It runs well, on small machines too | 15 | 4.1 | 2 | 6 | 0 | 0 |
| 08-17 The idea itself, a rare subject | 19 | 3.3 | 3 | 6 | 3 | 1 |
| 08-18 The look of the house and the game | 40 | 4.5 | 3 | 9 | 4 | 0 |
| 08-19 An easy start, a good first lesson | 41 | 3.9 | 4 | 8 | 3 | 0 |

Total hours, all 1,298 reviews: median 9.6 positive, 4.4 negative; under 2 hours: 118 of 319 negative; 50 hours or more: 81 of 979 positive.

## Review numbers

### 09-1 Support stopped, bugs stay for ever

- Negative (102): N3 N4 N8 N9 N13 N21 N25 N34 N40 N60 N64 N66 N67 N74 N86 N87 N92 N93 N94 N95 N99 N105 N109 N110 N112 N113 N114 N118 N122 N124 N125 N126 N127 N128 N129 N130 N131 N132 N133 N134 N135 N136 N138 N139 N140 N141 N142 N143 N145 N146 N147 N148 N150 N151 N153 N155 N158 N159 N160 N161 N162 N163 N164 N165 N166 N168 N170 N171 N172 N173 N176 N177 N180 N181 N183 N186 N187 N190 N200 N202 N203 N208 N220 N221 N223 N227 N231 N233 N236 N237 N242 N243 N247 N257 N259 N260 N265 N269 N271 N278 N282 N290
- Positive (20): P498 P513 P548 P549 P574 P628 P663 P689 P742 P743 P754 P756 P766 P784 P795 P816 P861 P869 P873 P882
- Short (3): M4 M7 M14

### 09-2 Bugs of all kinds

- Negative (140): N2 N3 N4 N6 N7 N8 N13 N15 N17 N19 N21 N23 N25 N27 N28 N29 N31 N32 N37 N41 N42 N43 N44 N49 N52 N55 N60 N66 N67 N70 N71 N72 N73 N74 N76 N78 N92 N93 N95 N96 N97 N98 N99 N102 N103 N104 N108 N109 N112 N113 N114 N115 N118 N119 N126 N128 N129 N130 N132 N133 N134 N136 N138 N139 N140 N142 N143 N144 N145 N146 N147 N149 N151 N153 N155 N157 N158 N159 N160 N161 N162 N163 N168 N169 N171 N172 N173 N175 N177 N178 N180 N183 N186 N192 N195 N196 N200 N201 N202 N203 N207 N208 N209 N210 N214 N221 N223 N224 N225 N228 N231 N233 N235 N236 N239 N240 N241 N242 N243 N244 N245 N247 N249 N255 N257 N259 N260 N262 N265 N266 N269 N271 N272 N273 N278 N279 N282 N284 N288 N290
- Positive (97): P17 P26 P30 P34 P43 P59 P61 P82 P83 P91 P103 P111 P126 P130 P134 P137 P156 P167 P168 P172 P173 P178 P179 P189 P204 P216 P219 P228 P234 P238 P244 P249 P251 P253 P255 P278 P287 P302 P316 P396 P438 P448 P460 P462 P472 P478 P481 P491 P503 P507 P509 P517 P539 P547 P549 P557 P576 P599 P617 P624 P633 P647 P656 P661 P676 P689 P703 P708 P710 P715 P723 P742 P743 P753 P756 P761 P765 P766 P779 P789 P790 P792 P793 P800 P819 P822 P834 P838 P842 P854 P859 P869 P874 P875 P880 P881 P882
- Short (4): M5 M6 M12 M27

### 09-3 Too much waiting and repeating

- Negative (62): N11 N18 N19 N22 N28 N29 N39 N48 N51 N56 N69 N78 N80 N83 N91 N110 N115 N121 N123 N146 N151 N154 N155 N156 N158 N162 N166 N170 N174 N175 N176 N185 N194 N195 N197 N199 N204 N207 N208 N213 N214 N215 N218 N219 N223 N232 N244 N245 N247 N252 N254 N255 N256 N258 N261 N264 N269 N276 N277 N295 N299 N300
- Positive (41): P61 P111 P208 P219 P253 P263 P275 P299 P394 P451 P463 P517 P529 P559 P569 P576 P583 P591 P601 P619 P666 P676 P683 P694 P699 P715 P716 P737 P743 P745 P770 P777 P793 P797 P805 P833 P842 P860 P862 P863 P877

### 09-4 No scales, coarse pouring

- Negative (31): N4 N6 N15 N16 N18 N19 N21 N22 N32 N47 N48 N56 N59 N68 N78 N85 N88 N99 N104 N111 N137 N144 N145 N178 N179 N189 N214 N217 N249 N255 N259
- Positive (41): P58 P61 P67 P81 P101 P119 P123 P130 P139 P165 P173 P177 P208 P210 P223 P229 P233 P244 P257 P263 P316 P392 P422 P423 P436 P440 P461 P498 P509 P518 P529 P548 P623 P676 P709 P710 P759 P784 P828 P862 P869
- Short (1): M3

### 09-5 Clumsy controls and menus

- Negative (49): N1 N5 N15 N19 N22 N23 N26 N32 N33 N45 N46 N50 N55 N58 N72 N78 N85 N88 N96 N98 N101 N111 N119 N123 N144 N154 N156 N158 N162 N167 N170 N174 N178 N189 N195 N205 N216 N238 N245 N249 N255 N259 N263 N268 N274 N279 N289 N293 N296
- Positive (45): P21 P22 P30 P43 P58 P61 P74 P81 P122 P131 P139 P149 P165 P171 P189 P210 P244 P257 P263 P300 P318 P421 P436 P453 P461 P470 P498 P533 P537 P549 P569 P601 P607 P623 P647 P648 P666 P682 P731 P777 P793 P814 P862 P872 P878
- Short (1): M2

### 09-6 Jobs feel unfair

- Negative (22): N15 N21 N31 N32 N60 N63 N68 N72 N73 N77 N90 N145 N146 N166 N177 N179 N189 N210 N249 N255 N286 N292
- Positive (21): P112 P209 P212 P277 P278 P303 P305 P436 P460 P462 P478 P498 P508 P605 P609 P689 P693 P694 P699 P703 P708

### 09-7 The recipe is not where you need it

- Negative (10): N15 N19 N22 N23 N47 N85 N111 N166 N170 N217
- Positive (6): P61 P255 P283 P455 P607 P828

### 09-8 Equipment and methods not explained

- Negative (32): N1 N11 N16 N20 N21 N28 N29 N31 N35 N41 N43 N46 N60 N69 N72 N98 N104 N115 N146 N184 N192 N194 N217 N255 N256 N268 N287 N292 N297 N299 N300 N301
- Positive (21): P58 P81 P103 P119 P130 P173 P208 P216 P240 P308 P324 P461 P498 P508 P509 P557 P579 P619 P689 P693 P828

### 09-9 "Not enough room" and dead ends

- Negative (21): N15 N17 N19 N28 N37 N41 N71 N89 N98 N115 N146 N157 N158 N166 N192 N225 N241 N247 N256 N271 N278
- Positive (18): P83 P139 P167 P173 P189 P234 P238 P396 P481 P503 P599 P765 P779 P789 P792 P800 P874 P877

### 09-10 Nothing left to do, nothing at stake

- Negative (17): N19 N29 N51 N53 N54 N82 N110 N168 N195 N204 N208 N213 N230 N247 N284 N291 N295
- Positive (12): P34 P126 P255 P266 P357 P436 P517 P539 P693 P723 P742 P797

### 09-11 Experts miss real methods

- Negative (29): N10 N23 N33 N40 N52 N56 N58 N59 N62 N77 N78 N79 N85 N89 N91 N97 N99 N134 N149 N178 N205 N214 N222 N229 N234 N252 N270 N280 N286
- Positive (32): P22 P30 P61 P67 P84 P104 P122 P171 P176 P223 P263 P277 P278 P295 P297 P304 P316 P349 P362 P420 P423 P438 P500 P507 P564 P590 P715 P717 P759 P795 P797 P881

### 09-12 No customers, no selling

- Negative (5): N19 N53 N57 N144 N166
- Positive (21): P34 P95 P126 P156 P188 P255 P266 P275 P311 P357 P422 P452 P461 P462 P464 P507 P729 P761 P797 P845 P861

### 09-13 The end is a page of numbers, no taste

- Negative (8): N19 N36 N53 N69 N206 N267 N270 N291
- Positive (38): P89 P94 P98 P99 P105 P111 P121 P149 P207 P220 P232 P242 P284 P289 P298 P302 P327 P334 P364 P390 P437 P453 P455 P483 P489 P534 P541 P554 P648 P665 P683 P684 P739 P780 P782 P797 P813 P842

### 09-14 Hard to find the right ingredient

- Negative (7): N15 N21 N32 N111 N119 N217 N255
- Positive (11): P61 P67 P232 P244 P257 P278 P283 P302 P436 P607 P874

### 09-15 Narrow view, no wide screens

- Negative (12): N60 N75 N81 N84 N88 N100 N169 N187 N193 N198 N212 N294
- Positive (4): P229 P300 P502 P744

### 09-16 Official recipes miss their own goal

- Negative (9): N19 N20 N130 N145 N173 N189 N237 N255 N292
- Positive (12): P53 P189 P282 P283 P382 P484 P619 P689 P708 P709 P767 P842

### 09-17 Too much at once for beginners

- Negative (17): N5 N20 N38 N61 N72 N98 N100 N144 N173 N194 N198 N205 N226 N266 N267 N283 N293
- Positive (13): P48 P131 P198 P217 P287 P372 P488 P522 P647 P824 P828 P846 P870
- Short (1): M103

### 09-18 It runs slowly or stutters

- Negative (13): N32 N72 N145 N173 N182 N195 N207 N259 N266 N289 N292 N293 N298
- Positive (14): P132 P269 P461 P498 P532 P676 P703 P805 P806 P819 P842 P854 P863 P880
- Short (1): M16

### 09-19 Classics from home are missing

- Negative (8): N52 N85 N87 N99 N134 N167 N229 N253
- Positive (9): P222 P278 P303 P316 P500 P564 P722 P770 P861

### 09-20 Small comforts are missing

- Negative (12): N19 N22 N42 N46 N68 N72 N130 N144 N166 N167 N170 N208
- Positive (30): P8 P13 P50 P55 P68 P82 P95 P111 P149 P171 P177 P183 P188 P223 P250 P299 P300 P509 P539 P541 P579 P612 P618 P655 P688 P773 P800 P822 P848 P880

### 09-21 Own language missing or badly set

- Negative (7): N12 N15 N31 N80 N117 N188 N249
- Positive (26): P9 P25 P35 P45 P47 P64 P67 P68 P78 P103 P111 P149 P197 P208 P277 P306 P518 P669 P680 P689 P698 P716 P725 P780 P837 P874
- Short (3): M28 M64 M93

### 09-22 Only one kind of product

- Negative (1): N19
- Positive (20): P66 P93 P125 P139 P222 P278 P301 P311 P436 P443 P497 P561 P648 P674 P716 P765 P773 P802 P835 P857

### 09-23 It feels unfinished

- Negative (36): N22 N23 N26 N27 N28 N40 N47 N51 N56 N106 N109 N114 N122 N125 N127 N134 N143 N148 N149 N153 N155 N158 N162 N163 N177 N181 N203 N220 N230 N242 N245 N250 N262 N265 N269 N291
- Positive (8): P255 P461 P498 P557 P628 P661 P663 P689

### 08-1 You learn how a real craft works

- Negative (15): N18 N33 N50 N72 N134 N145 N148 N166 N178 N195 N257 N264 N282 N296 N298
- Positive (164): P6 P8 P14 P18 P23 P28 P30 P33 P34 P47 P52 P57 P62 P65 P70 P76 P81 P92 P97 P98 P99 P100 P101 P103 P107 P110 P116 P117 P123 P124 P132 P134 P136 P138 P139 P143 P149 P158 P161 P162 P173 P175 P187 P188 P200 P204 P220 P222 P240 P245 P253 P255 P257 P258 P264 P270 P271 P274 P278 P280 P285 P286 P293 P297 P304 P320 P324 P347 P351 P357 P362 P367 P368 P375 P376 P386 P388 P396 P407 P416 P417 P423 P426 P431 P436 P438 P449 P453 P459 P461 P465 P466 P476 P485 P498 P508 P517 P518 P525 P527 P529 P537 P539 P547 P548 P556 P559 P561 P563 P572 P576 P578 P588 P590 P600 P601 P603 P610 P612 P614 P616 P627 P630 P631 P632 P634 P650 P653 P655 P679 P683 P685 P690 P693 P703 P704 P712 P713 P714 P730 P736 P743 P747 P757 P759 P769 P770 P772 P774 P777 P779 P786 P797 P800 P807 P808 P812 P820 P827 P849 P850 P852 P862 P874
- Short (3): M31 M53 M91

### 08-2 Calm, nothing hurries you

- Negative (8): N21 N70 N97 N132 N189 N195 N213 N255
- Positive (128): P8 P13 P18 P23 P27 P45 P60 P63 P64 P65 P79 P83 P91 P103 P110 P113 P117 P121 P123 P131 P134 P161 P162 P164 P173 P177 P185 P205 P213 P220 P231 P236 P253 P255 P264 P265 P267 P270 P274 P276 P280 P287 P289 P291 P302 P313 P315 P324 P330 P351 P353 P357 P377 P391 P398 P407 P409 P411 P416 P418 P425 P433 P438 P453 P455 P457 P459 P461 P464 P469 P470 P491 P492 P498 P510 P518 P519 P523 P539 P543 P552 P561 P564 P574 P591 P607 P612 P614 P624 P640 P644 P662 P666 P669 P678 P689 P694 P696 P704 P716 P720 P723 P726 P742 P743 P748 P750 P754 P769 P772 P774 P776 P780 P788 P793 P796 P797 P801 P805 P811 P814 P819 P823 P829 P830 P845 P870 P875
- Short (1): M47

### 08-3 It feels true and detailed

- Negative (20): N13 N21 N51 N65 N72 N77 N99 N101 N130 N145 N166 N178 N187 N194 N195 N198 N247 N268 N277 N281
- Positive (190): P4 P6 P8 P11 P14 P18 P22 P26 P28 P30 P33 P34 P35 P36 P37 P38 P50 P52 P55 P60 P61 P62 P63 P66 P70 P71 P74 P76 P77 P78 P81 P86 P88 P91 P103 P104 P108 P116 P122 P123 P125 P136 P138 P139 P142 P149 P150 P154 P158 P162 P163 P166 P170 P174 P187 P196 P199 P202 P203 P204 P205 P211 P213 P216 P218 P219 P220 P222 P231 P241 P245 P251 P255 P257 P258 P262 P263 P295 P297 P299 P300 P313 P315 P317 P318 P320 P324 P336 P344 P351 P362 P375 P376 P377 P405 P423 P427 P430 P434 P438 P441 P449 P455 P461 P462 P470 P472 P484 P485 P491 P500 P505 P507 P508 P509 P519 P531 P539 P541 P549 P551 P556 P558 P563 P564 P572 P574 P578 P598 P607 P611 P613 P614 P625 P627 P631 P635 P636 P653 P658 P663 P664 P665 P667 P671 P680 P683 P687 P690 P696 P703 P705 P707 P712 P716 P717 P719 P723 P730 P742 P743 P747 P748 P760 P763 P765 P769 P770 P772 P778 P780 P788 P797 P802 P804 P814 P819 P820 P823 P825 P840 P842 P843 P848 P849 P859 P874 P875 P882 P883
- Short (2): M56 M60

### 08-4 Works for people who do not like the product

- Negative (1): N223
- Positive (17): P42 P60 P64 P81 P92 P103 P271 P320 P412 P569 P657 P731 P750 P774 P829 P835 P853

### 08-5 You may mix anything

- Negative (13): N4 N13 N20 N21 N31 N72 N115 N166 N178 N189 N195 N233 N268
- Positive (132): P2 P4 P11 P18 P24 P27 P32 P47 P58 P65 P69 P74 P76 P78 P80 P103 P106 P123 P131 P138 P145 P147 P149 P164 P166 P173 P176 P177 P178 P179 P187 P189 P191 P194 P208 P210 P212 P218 P219 P232 P234 P244 P248 P249 P255 P261 P263 P265 P267 P272 P280 P286 P287 P288 P296 P297 P299 P304 P305 P309 P315 P334 P362 P391 P395 P403 P407 P430 P436 P441 P449 P457 P472 P498 P503 P510 P513 P516 P517 P518 P535 P541 P547 P571 P574 P579 P607 P611 P629 P637 P648 P650 P653 P664 P666 P674 P677 P678 P689 P701 P704 P712 P721 P723 P732 P739 P743 P748 P754 P756 P763 P769 P770 P788 P794 P797 P798 P801 P805 P807 P823 P824 P825 P826 P840 P843 P848 P853 P854 P861 P874 P875

### 08-6 Liquid, foam and glass look delicious

- Negative (1): N74
- Positive (40): P2 P8 P42 P50 P60 P64 P73 P74 P81 P86 P103 P110 P123 P127 P157 P165 P193 P220 P222 P263 P299 P311 P325 P327 P371 P436 P504 P533 P588 P592 P655 P666 P700 P724 P728 P788 P822 P854 P862 P871

### 08-7 Hitting the target feels great

- Negative (1): N146
- Positive (35): P55 P60 P79 P99 P108 P123 P164 P166 P184 P189 P198 P208 P224 P234 P255 P260 P278 P286 P317 P326 P348 P405 P436 P498 P513 P574 P598 P653 P680 P788 P797 P819 P823 P824 P883

### 08-8 Own name, label, bottle and glass

- Negative (6): N4 N11 N72 N146 N195 N219
- Positive (29): P8 P23 P55 P74 P78 P79 P103 P113 P117 P123 P131 P149 P177 P198 P234 P255 P438 P655 P697 P723 P732 P748 P769 P788 P797 P814 P823 P854 P874

### 08-9 Magazine, jobs and articles

- Negative (6): N15 N18 N21 N33 N166 N247
- Positive (54): P47 P73 P76 P92 P97 P103 P106 P117 P123 P149 P219 P220 P229 P234 P237 P253 P255 P264 P278 P280 P288 P304 P314 P318 P357 P405 P407 P431 P436 P438 P461 P498 P529 P537 P556 P559 P590 P610 P619 P653 P678 P693 P701 P713 P723 P744 P753 P761 P770 P793 P797 P805 P814 P848

### 08-10 The dull work is left out

- Negative (3): N130 N170 N256
- Positive (27): P22 P43 P58 P74 P99 P124 P149 P163 P170 P178 P203 P204 P205 P244 P257 P293 P455 P469 P518 P539 P547 P636 P655 P684 P705 P742 P823

### 08-11 You cannot really fail

- Negative (2): N60 N115
- Positive (20): P76 P99 P113 P145 P164 P189 P248 P249 P276 P288 P304 P353 P518 P553 P678 P685 P739 P774 P797 P823

### 08-12 A house to furnish

- Positive (16): P30 P103 P113 P117 P123 P234 P265 P438 P574 P614 P732 P770 P793 P814 P819 P848

### 08-13 Time flies

- Positive (58): P35 P44 P48 P63 P81 P90 P100 P104 P110 P133 P137 P141 P149 P166 P175 P183 P202 P219 P265 P266 P278 P295 P307 P308 P318 P334 P336 P394 P417 P427 P433 P434 P436 P438 P451 P464 P483 P521 P528 P553 P573 P576 P610 P650 P671 P693 P695 P711 P732 P738 P749 P750 P796 P805 P826 P834 P835 P874
- Short (3): M39 M73 M100

### 08-14 It brings people to a real hobby

- Negative (2): N99 N260
- Positive (39): P71 P73 P83 P152 P161 P177 P200 P205 P212 P244 P281 P293 P340 P341 P417 P433 P438 P444 P445 P446 P456 P467 P468 P497 P498 P517 P518 P519 P525 P542 P550 P551 P585 P589 P636 P649 P762 P819 P845

### 08-15 The price, above all in a sale

- Negative (2): N21 N213
- Positive (32): P22 P28 P30 P34 P99 P103 P149 P194 P233 P255 P278 P295 P317 P321 P427 P549 P575 P579 P614 P678 P693 P732 P736 P754 P770 P784 P793 P804 P829 P861 P874 P883

### 08-16 It runs well, on small machines too

- Positive (15): P21 P69 P137 P166 P187 P290 P315 P421 P451 P629 P745 P754 P797 P860 P877

### 08-17 The idea itself, a rare subject

- Negative (50): N11 N19 N22 N26 N29 N59 N60 N74 N76 N79 N81 N93 N94 N95 N104 N111 N113 N114 N122 N125 N128 N138 N145 N147 N156 N158 N161 N162 N163 N165 N171 N181 N186 N189 N195 N200 N202 N203 N208 N221 N225 N242 N245 N247 N254 N260 N265 N270 N291 N300
- Positive (19): P81 P95 P204 P219 P234 P263 P290 P305 P306 P373 P410 P423 P430 P523 P630 P710 P751 P792 P833

### 08-18 The look of the house and the game

- Negative (21): N6 N10 N19 N22 N24 N40 N51 N52 N69 N99 N101 N113 N161 N167 N189 N194 N195 N198 N213 N239 N247
- Positive (40): P1 P8 P23 P55 P60 P70 P103 P123 P125 P133 P160 P165 P231 P233 P289 P299 P338 P344 P451 P461 P465 P500 P517 P519 P579 P617 P655 P663 P667 P716 P743 P745 P748 P750 P754 P769 P788 P797 P805 P825

### 08-19 An easy start, a good first lesson

- Negative (1): N6
- Positive (41): P23 P32 P52 P55 P65 P103 P131 P149 P185 P186 P204 P235 P237 P257 P264 P270 P274 P297 P299 P315 P324 P357 P537 P544 P556 P579 P590 P617 P665 P685 P690 P693 P748 P769 P770 P772 P774 P780 P797 P805 P825
- Short (1): M59

### Parts and smaller things

- D1d (says it is NOT abandoned (against 09-1); 2): P571 P723
- MOD (closed or hostile to modders (part of 09-1); 9): N9 N93 N130 N176 N183 N221 N223 N243 P548
- MODN (other remark on mods; 1): N200
- D2e (fault of pump, chiller or tube (part of 09-2); 62): N15 N21 N23 N43 N60 N72 N78 N104 N113 N130 N144 N145 N146 N149 N155 N161 N177 N178 N201 N214 N223 N224 N228 N249 N255 N260 N269 N273 N284 P61 P91 P103 P167 P172 P189 P234 P396 P438 P448 P491 P507 P509 P539 P547 P549 P557 P624 P689 P710 P715 P723 P761 P766 P790 P793 P800 P842 P854 P869 P874 P875 P880
- PS (sound of a pump or tool never stops (part of 09-2); 19): N104 N113 N132 N133 N155 N161 N201 N223 N224 N249 N284 P491 P624 P689 P723 P742 P793 P854 P869
- TP (tap gives no water (part of 09-2); 7): N29 N43 N244 P26 P59 P111 P234
- DC (crash, freeze or game does not start (part of 09-2); 20): N6 N49 N70 N76 N92 N102 N103 N108 N109 N144 N195 N223 N225 N235 P30 P61 P478 P633 P676 P742
- PATCH (a patch made it worse; 4): N119 N142 N183 P509
- D3t (the slow tap (part of 09-3); 9): N19 N22 N51 N56 N175 N176 N214 N247 N276
- T (asks for a timer or alarm (counted with 09-4 only where scales are named too); 13): N11 N16 N20 N21 N22 N29 N178 N249 P61 P165 P210 P263 P470
- D8s (stuck in the first lesson (part of 09-8); 6): N28 N41 N98 N115 N192 N256
- D13j (only the joke that one cannot drink it (part of 09-13); 34): N206 N267 N291 P89 P98 P99 P105 P111 P121 P149 P207 P220 P232 P242 P284 P289 P298 P302 P327 P334 P364 P390 P453 P455 P483 P489 P534 P541 P554 P648 P665 P684 P739 P813
- DB (calls it boring; 36): N11 N36 N39 N43 N46 N56 N69 N80 N83 N91 N116 N120 N121 N148 N152 N170 N195 N198 N205 N208 N215 N248 N256 N268 N279 N291 P136 P266 P439 P541 P572 P703 P730 P785 P842 P877
- DF (no fun or not for me, no other reason; 16): N5 N14 N24 N100 N103 N217 N238 N263 N275 N281 N285 N300 P77 P857 P872 M17
- DP (too dear; 9): N52 N103 N119 N148 N252 N287 P253 P745 P784
- SALE (advises to buy only in a sale; 20): N6 N32 N115 N145 N148 N213 N233 N239 P559 P575 P579 P617 P647 P663 P721 P745 P766 P809 P869 P877
- DMP (wishes to play together; 5): P436 P464 P507 P692 P860
- POL (dislikes the political posters; 4): N155 N299 P438 P880
- GN (finds it ugly; 3): N252 P300 P872
- ND (says they do not drink, hardly drink or do not like beer; 25): N60 N74 N167 N223 N256 P42 P60 P64 P81 P92 P103 P271 P320 P412 P569 P657 P683 P731 P750 P774 P829 P835 P853 P857 P877
- B (brews or has brewed, or has worked at a brewery; 87): N23 N40 N58 N59 N62 N77 N143 N145 N147 N170 N178 N181 N187 N252 N260 N270 N280 P10 P11 P22 P30 P37 P43 P58 P61 P74 P76 P84 P91 P114 P116 P122 P133 P137 P138 P139 P142 P158 P163 P170 P174 P176 P177 P196 P204 P205 P223 P249 P288 P298 P299 P307 P326 P362 P396 P423 P426 P438 P442 P455 P476 P500 P509 P539 P570 P607 P614 P625 P626 P636 P650 P657 P658 P684 P705 P707 P715 P716 P717 P736 P761 P770 P800 P815 P823 P840 P872
- SUB (plays because they cannot brew at home (now); 19): P10 P18 P29 P90 P99 P111 P149 P163 P170 P178 P231 P276 P289 P297 P509 P521 P655 P661 P840
- TH (makes thirsty (part of 08-6); 27): N74 P8 P42 P50 P73 P74 P81 P86 P110 P123 P127 P193 P222 P311 P327 P371 P504 P533 P588 P592 P666 P700 P724 P728 P822 P862 P871
- L6 (praises the look of the drink (part of 08-6); 21): P2 P60 P64 P73 P74 P81 P103 P110 P123 P157 P165 P220 P263 P299 P325 P436 P655 P666 P788 P854 P862
- SD (names the Steam Deck (part of 08-16); 4): P137 P166 P187 P421
- V (variety: many ingredients, styles, tools; 25): N21 N146 N166 P4 P9 P13 P78 P92 P103 P116 P218 P257 P263 P297 P323 P407 P436 P451 P498 P671 P678 P743 P754 P761 P792
- SND (music or sound praised; 21): N6 N51 N239 P8 P63 P74 P77 P97 P125 P157 P263 P436 P461 P616 P617 P653 P681 P748 P797 P805 P819
- DEV (the studio praised; 18): N51 P21 P35 P48 P82 P150 P159 P179 P248 P249 P251 P278 P287 P303 P427 P474 P508 P876
- STORY (likes the story, letters or friends; 16): N239 P123 P142 P231 P234 P299 P315 P465 P477 P498 P574 P745 P756 P761 P805 P848
- C (controls or menus praised; 12): P8 P69 P70 P71 P77 P231 P286 P315 P357 P405 P769 P797
- REC (recommends or likes it (also) without a reason): 347, not listed
- PN ("bad" without a reason; 5): N191 N246 M9 M13 M15
- X (only a joke, groan or remark): 191, not listed

## Reviews cited in a point without its code

Tested by `_work/tmp/r2/quotes.py`. Every review cited or quoted in a point of 08 or 09 carries the code of that point, except these, and each on purpose:

- 08-4: P222 and P436 are cited for their wish for clean products (code OTH, 09-22), not as people who do not drink.
- 08-19: none; the counter-voices there are given as a count of D8, not as cited reviews.
- 09-1: P425 is cited as the voice against the complaint (it thanks the studio for mod support; code MODP), P571 and P723 as the two who say that the game is finished and not abandoned (code D1d).

