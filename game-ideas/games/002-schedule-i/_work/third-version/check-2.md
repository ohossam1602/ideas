GAPS: 8

Round 2, checked 2026-12-28. The 14 gaps of round 1 are mended (table below); four of the mendings left a rest (gaps 1, 2, 5, 7). New gaps come from the files the repair touched and from the saved pages.

Not checked live: every fact that rests on a web page (Steam price, scores, player numbers and achievement shares; Raijin; Lawod; xbox.com; all guides, calculators and patch notes) could only be tested against the pages and Steam data saved on 25 December 2026.

## Gaps

1. `02-content.md`, "8a. How an ingredient changes effects", step 1: the rule for the second round is worded so that a designer builds it wrong. It says "All swaps look at the effects as they were before the step; then the rules are tried once more, in case a swap has freed an effect name." Read as it stands, the second round also swaps effects that were made a moment ago in the same step. Then cola turns Toxic into Euphoric and at once into Laxative, against the manual's own rule in section 8. I ran the table of 8a over all 59 mixes of 8b: with this reading only 35 come out; for example OG Kush + Gasoline, Cuke, Battery, Mega bean ends at 108 with Calorie-Dense, not at the printed 118 with Zombifying. With the right reading 56 of 59 come out (50 of the 53 with printed effects, just as the manual claims), and all 49 bold marks are right. **Right:** add after that sentence: "The second round only touches effects that were on the product before the step and have not been swapped yet; an effect made in this step is never swapped again in the same step." Where it stands: `_work/tmp/mix.py`, function `mix` (the condition `x in start and x in cur`), and the printed mixes themselves (https://www.pcgamer.com/games/sim/best-schedule-1-mixing-recipes-guide/).

2. The dealer Wei Long's fee is called "not found" in four places, although two saved pages give it: **4,000 dollars**. https://www.bisecthosting.com/blog/schedule-1-drug-dealers-unlock-regions-how-to-get ("Suburbia Shack, Buy-in: $4000") and https://www.schedule1wiki.org/dealers (table, "$4,000"). `12-sources.md` even names both pages as the source of the dealers' fees, and the repair note in `checks/002-1.md` says that it saw this and left it. It also fits the row 500, 1,000, 2,000, 3,000, 5,000. To mend:
   - `02-content.md`, section 19, row Wei Long: 4,000 (BisectHosting, schedule1wiki.org; the calculator site gives none).
   - `02-content.md`, section 32: take "Wei Long's fee" out.
   - `03-progression-and-economy.md`, section 4, row Dealers: "about 11,500 and one unknown ... Wei Long not found" becomes 15,500 (500, 1,000, 2,000, 3,000, 4,000, 5,000). The sum "about 580,000" in the same section and in `09-what-players-disliked.md`, point 4, becomes about 587,000.
   - `12-sources.md`, "Still not found anywhere": take "the fee of the dealer Wei Long" out.
   - `05-story-and-characters.md`, "The other dealers", last column: "not found" for all five is not true either. The same page of schedule1wiki.org has one line on each: Molly knows the local party scene; Brad is a former bouncer with ties to the nightclub crowd; Jane deals with dock workers and ships' crews; Wei with office professionals; Leo uses the church's community events as cover. Give these, marked "one fan site only, not confirmed".

3. The rival family's houses and ambush places are missing, and one sentence about them is false. `02-content.md`, section 5, says of "Crimson Canary" that it has no function "in any source we read". Two saved guides that `12-sources.md` lists name it as the base of the family's dealer in Uptown. Neither `01-gameplay.md`, section 13, nor `02` says where the family's dealers live, though knocking them out (-50) is one of the few ways to open a district and players wait at their doors at midnight (P333, P344, P303). **Right:** five houses: Westville, the boarded-up building beside the tattoo shop; Downtown, the apartment opposite the laundry (GamerBlurb: between the diner and the canal); Docks, Billy's house by the police checkpoint near the big warehouse; Suburbia, the building beside Jane's camper van; Uptown, the Crimson Canary. Ambushes come right after a deal **or at fixed points of the map** that can be walked into on purpose (alleys and side streets; near Jane's camper, by the diner and canal, by the tattoo shop); `01` section 13 names only "alleys or right after a deal". Sources: https://gameranx.com/features/id/550392/article/schedule-1-where-to-find-cartel-dealers/ , https://gamerblurb.com/articles/schedule-1-benzies-family-guide , https://gamerblurb.com/articles/schedule-1-cartel-ambush-locations-map-how-they-work

4. `01-gameplay.md`, section 16, "Smashing machines": "broken for days" is out of date and contradicts `02-content.md`, section 28 ("repaired after one sleep"). **Right:** broken until the next sleep, since patch 0.3.4f8 (2025-04-20): "Broken vending machines and ATMs will now repair after only a single sleep (previously it took 2 days)" (`_work/steam/news.md`). This also explains why section 25 calls it a hole that works "again and again".

5. Growing time, lower end (rest of gap 5 of round 1): "about 3.5 to 6.25 minutes" is not the whole range. The page named as its source says: "With a full-spectrum light and speed grow, that drops to about 2.20 in-game hours." The 3.45 hours are the best lamp with an air pot **without** the speed additive. **Right:** "about 2.2 minutes (best lamp and speed additive, one quality step lower) to 6.25 (tent); 3.45 with best lamp and air pot and no additive; 9 in the demo". To mend: `01-gameplay.md`, section 3 ("a plant about 3.5 to 6.25 minutes"), section 4, row "Wait" ("down to 3.5 in the best set-up"), and "What a pot gives" (add a row 2.20); `02-content.md`, section 9 ("ready after about 3.5 to 6.25 real minutes"); `03-progression-and-economy.md`, section 7. Source: https://gamerblurb.com/articles/schedule-1-yield-per-plant-guide , "Growth Speed and Light Effects" and "Yield per Hour Efficiency".

6. `02-content.md`, section 26, last line: "only one in eight gets rich. Most stop in the middle." The second sentence cannot be read from the shares. A fortune of 1,000,000 (12.8%) is not a point that everybody must pass: by `03`, section 1, a player finished the whole story with 150,000 earned (P746), and by `03`, section 4, all the large things together cost under 600,000. The achievement for the end of the story is hidden and its share "not shown". **Right:** "How many reach the end is not known: the share for the last mission is hidden, and nobody needs a million to finish (P746)."

7. `07-controls-and-interface.md`, section 14: "The slot list, import and export are in the main menu (since 0.3.5)" stands there as a fact, while section 3a of the same file calls it "our guess". The patch note says only "Added save export feature. Added save import feature." (2025-05-08), and a saved article by PC Gamer speaks of "exporting your save file from the in-game menu" (https://tech.yahoo.com/gaming/articles/schedule-1s-rival-cartel-solves-221613208.html, "How to swap the Schedule 1 beta build"). **Right:** in both places: "a save can be exported and imported since 0.3.5; PC Gamer finds the export in the in-game menu; whether the start menu has it too: not found". Add the export to the pause menu in section 3a.

8. `09-what-players-disliked.md`, "What critics faulted", first row, names a critic by first and last name ("PC Gamer, ..., August 2025") and writes "she"; `00-overview.md`, "Length", row "A press example", also writes "she". The rules keep no reviewer's name, and the article is in the first person and gives no pronoun. **Right:** "PC Gamer, August 2025 | after almost 50 hours the writer and friends "fell off hard": "there is no friction"", and in `00` "then the writer "fell off hard"". The row in `00` can keep its date.

## The 14 gaps of round 1

| No. | Mended? | How tested |
|---|---|---|
| 1 mixes | yes, but see gap 1 above | all 49 rows of the saved PC Gamer guide compared by program with 8b: 46 different mixes, same effects and prices, none missing; seven more from BisectHosting right; 108 swaps equal the saved Gamers Heroes list plus the two marked additions; the three marked rows are the only ones that do not come out; `02` 32 and `12` name what is missing |
| 2 saving | yes | `00`, `01` 21, `07` 14, `09` 3 and `11` agree; Gameranx, GamesFuze, N193, N578, N633, N798 say what is claimed |
| 3 Kingpin VI | yes | `01` 2, `02` 21, `03` 2 and 3 agree; GamerBlurb "Kingpin I-XXIV", Prima I to V |
| 4 fall of the mood | yes | weekly shares 96.3, 96.3, 95.7, 94.6, 92.6 |
| 5 growing time | same words everywhere, but see gap 5 | saved GamerBlurb page |
| 6 number of people | yes | 66 + 6 + 4 + about 12 + 31; `00`, `04`, `05`, index row 067 agree |
| 7 using own goods | yes | `01` 6 and `07`; patch notes and Gameranx (cola: hold left click) say it; the button for own goods is honestly "not found" |
| 8 dealers, Oscar, Igor | looks yes; see gap 2 for the rest | Brad and Fungal Phil seen in picture 052 |
| 9 menus | yes, but see gap 7 | each row of 3a found in the patch notes |
| 10 N968 | yes | "One player" |
| 11 unsupported statements | yes | cut or marked as a guess |
| 12 picture 041 | yes | seen: three packers, a cleaner, a cook |
| 13 long quotes | yes | a program found no quote over two sentences |
| 14 ranks of P51, P9, P58, P35 | yes | 4,616, 4,564, 4,052, 3,736 helpful votes; both top reviews say what `08` and `11` claim |

## Ten facts

| File | Fact | Source looked at | Right or wrong |
|---|---|---|---|
| 01 | Grabber 20 dollars; rich players still hand in rubbish (P378) | Prima Games and Backdash price lists; review P378 | right |
| 01 | Cutting: tent 8, pot 12, electric trimmers 50 | GamerBlurb yield guide; Dexerto | right |
| 02 | Mushroom mission is called "Vibin' on the 'Cybin" | in no saved text (patch note: "Added shroom introduction quest"); one web search: titles of a Destructoid and a Patch Crazy guide carry the name (weak proof, only titles seen) | right |
| 03 | Example barn: 1 cleaner, 2 growers, 2 cooks, 3 carriers, 1,700 a day, 12,500 to hire | PC Gamer barn guide; wages from PC Gamer's worker guide, summed again | right |
| 03 | Income 60 to 125 million USD gross, named trackers 80 to 125 | Lawod; Raijin (80.4 million) | right |
| 03 | Docks warehouse 50,000, 12 workers | Patch Crazy; patch 0.4.4 "Increased warehouse worker limit from 10 -> 12" | right |
| 04 | The mansion is "so empty and bland" (P333) | review P333 | right |
| 05 | Austin Steiner: community center until 10:30, lunch with Kyle, seven hours of arcade, home at 23:00 | PC Gamer on the residents' days | right |
| 07 | Journal: list left, one sentence and part goal right, green "Show on map" | picture 097 | right |
| 07 | Deliveries: reorder button and arrival notice since 0.4.5; N148 | patch notes 0.4.5; review N148 (Chinese) | right |

Further facts tested on the way: 0.4.7 laundering values, names and number of the 31 visitors, 22 new clothes, seven beards, four customers of 0.4.2, effect times, dealers' limits of 0.4.3, finale of the story, rank sums, first harvest, sum of the town's money: all right. Wrong ones stand under Gaps.

## Fifteen pictures

| File | Right game | Sharp | Described correctly |
|---|---|---|---|
| 003 | yes | yes | yes |
| 004 | yes | yes | yes |
| 009 | yes | yes | yes |
| 040 | yes | yes | yes |
| 044 | yes | yes | yes |
| 052 | yes | yes | yes |
| 053 | yes | yes | yes |
| 061 | yes | yes | yes |
| 064 | yes | yes (1,024 wide) | yes |
| 074 | yes | yes | yes, the quoted words stand there |
| 077 | yes | yes (800 wide) | yes |
| 080 | yes | yes | yes |
| 087 | yes | yes | yes |
| 095 | yes | yes | yes, both reasons stand there |
| 102 | yes | yes | yes |

Also seen and right: 016, 037, 041, 051, 054, 084, 086, 097, 100. All rows have a source address.

## Reviews

Five new cited reviews: N371 (stuck in the second district), N785 (stacks and restocking), P531 (worth 20 dollars), P9 (workshop), P933 (series jokes, relaxing management): all say what the manual claims. Also N591, P851, N48, N446: right.

Three "how often" figures: workers, "about 72 of 1,000": 104 bad reviews hold the words, five of the six I read mean it, so the order of size is right. Music, "about 20 of 991, no complaint": 21 good and 4 bad reviews hold the words, none complains about the music: right. Rival family, "about 50 of 1,000": 103 bad reviews hold the words (the manual says 105), about half blame the update: right.

## Small things

- `12-sources.md` names no source for the mission name "Vibin' on the 'Cybin" (`02`, section 24). Titles seen in one search: https://www.destructoid.com/how-to-complete-vibin-on-the-cybin-in-schedule-1-mushrooms-quest/ and https://patchcrazy.co.uk/vibin-on-the-cybin-full-quest-getting-shrooms-schedule-1/ (not opened).
- `02`, section 6: mushrooms "about 65 (our calculation ...)"; schedule1.tools, used in 8a, gives the base price 65 directly.
- `02`, section 14, "No fuel costs, no repairs": no source is named, and BisectHosting's vehicle page writes that all vehicles "consume the same amount of fuel". Mark it as our reading (no source mentions paying for fuel).
- `01`, section 15: N711 does not call cars pointless; it says that they are no fun to drive and so nothing to save for. N105 and N667 fit the sentence better.
- `02`, section 23, leaves out Sam of the builder's yard, who digs the tunnel. The yard is called Thompson Construction, so Sam is probably the customer Sam Thompson (guess).
- The woman in picture 095 sells the sewer key, so she is Jen Heard (`02`, section 2): her looks (red hair, light blue blouse, brown trousers) could go into `02`, section 21.
- `07`, section 2, "9 clipboard; 0 cash": before the first worker the clipboard is missing and cash is on 9 (picture 100).
- `09`, points 1, 8 and 11, calls anonymous players "he"; "the writer" would be safer.

## What was not done

- Live pages, `gm page` and `gm add`: not allowed on this computer. `gm changes` had no copy from before the repair, so the files named under "Repaired" were read whole instead (00 to 09, 11, 12 and `images/index.md`); 10 was not repaired and was not read again.
- One of three web searches was used.
- Real processes: no passage goes beyond the level of the game; the making is told as hand moves, 8a and 8b hold only the game's invented swaps and are marked "not for ours".
- `check 002`: form complete. `quotes 002`: 15 left over, all given as words from the game's screen or its characters; I saw four of them in the pictures (074, 054, 095, 052), the others were not opened, and none is given to a player or critic.

## Repaired

Second repair, 2026-12-28. Every gap was looked up again in the saved pages, the Steam news and the reviews before anything was changed.

1. Mixing rule: mended in `02` 8a, step 1. Tested again with a new program on the manual's own tables: 56 of 59 mixes come out (50 of the 53 with printed effects), with the wrong reading only 35. Both numbers now stand there.
2. Wei Long's fee: mended, 4,000 (both saved pages say it). `02` 19 and 32, `03` 4 (dealers 15,500; all large things 587,100, given as about 587,000; "two to three game weeks" still holds), `09` point 4, `12`. `05`: one line for each of the five dealers, marked with a star as "one fan site only".
3. The family's houses and ambush points: mended in `01` 13 (table of five houses, ambush points, how players use them); `02` 5 no longer calls the Crimson Canary useless. Gameranx names no districts, so that its "apartment opposite the Laundromat" is the Downtown house is marked as our reading. The guides call ambushes something to look for on purpose, two players call them rare (P344, N446): both given. `01` 25, `03` 7 and `09` point 8 said that the bar cannot fall once all buyers are won; now "hardly".
4. Smashed machines: mended in `01` 16 and 25; source added in `02` 28.
5. Growing time: mended in `01` 3, 4 and "What a pot gives", `02` 9, `03` 7: 2.2 to 6.25. The 2.2 is lamp and speed additive without the air pot; all three together would give about 1.7 by the guide's own rule, added as a guess.
6. "Most stop in the middle": taken out of `02` 26 and replaced as asked; P746 does say 150,000 earned in all.
7. Export and import of saves: mended, but not as asked. The checker overlooked a makers' post: "You can use the export/import buttons in the main menu to do this easily." (Steam news, 2025-05-22). So `07` 14 was right and "our guess" in 3a was wrong; both now name that post. PC Gamer's "in-game menu" stands beside it, with "not found" for the pause menu. That the list of save slots sits in the start menu stays marked as a guess.
8. Critic's name and "she": gone from `09` and `00`; also "almost 50 hours", and that the words are about the game before the rival family came.

Small things: all eight mended. Mission name: source row in `12`, one search, only titles and addresses seen, spelling not proven. Mushroom base price 65. Fuel, repairs and insurance marked as our reading (also in `03` 4). Cars: N105, N667, P551. Sam added in `02` 23, marked guess. Jen Heard's looks in `02` 21 and index row 095 (picture opened). Key 9 before the first worker in `07` 2 and 4 (picture 100 opened). "He" for anonymous players gone from `09` 1, 8, 11 and also from `06` (P195).

Not possible here (pages can't be opened): the full list of ambush points, a map picture on https://gamerblurb.com/articles/schedule-1-cartel-ambush-locations-map-how-they-work ; the exact spelling of the mushroom mission, https://www.destructoid.com/how-to-complete-vibin-on-the-cybin-in-schedule-1-mushrooms-quest/ .
`gm check 002`: form complete. `gm quotes 002`: 15 left, the same texts from the game's screen or its characters as before.
