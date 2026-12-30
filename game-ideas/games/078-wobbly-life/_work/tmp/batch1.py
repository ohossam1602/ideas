import sys; sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from edit import run
G='01-gameplay.md'; C='02-content.md'; P='03-progression-and-economy.md'; S='05-story-and-characters.md'
E=[
# ---- 01
(G,"players still report jumps that fail and slippery landings in 2026 | news, 2024-07-24; N764, N790 |","in May 2026 N764 still reports that the jump key fails half the time and that one slides off clean pipes | news, 2024-07-24; N764 |"),
(G,"4. **Water deletes** most things that sink (N705, P463).","4. **Water deletes** most things that sink: it is enough when the water would reach over your head (N705, P463). N705 adds \"UNLESS you have certain late game items\"; which ones: not found."),
(G,"Planes and helicopters go where you look (P108, P109). Since 0.6.6 (September 2021) helicopters can hover.","In spring 2021 planes and helicopters simply flew where you looked (P108, P109). Since 0.6.6 (news, 2021-09-09) the helicopter steering is improved and helicopters can hover; how planes are steered today: not found."),
(G,"6. **Props** bought in shops are never kept.","6. **Museum pieces** glow yellow and must be carried like everything else. Only the rescue helicopter holds them safely in flight (N816); with a plane one needs a friend as holder or the propeller hat (P267); P235 brought one by hot-air balloon and truck.\n7. **Props** bought in shops are never kept."),
(G,"7. **Food cannot be eaten.**","8. **Food cannot be eaten.**"),
# ---- 02 places
(C,"jungle cave with three or more puzzles, cave maze with a ball. Each has gems or pieces for the museum","jungle cave with several puzzles (number not found), cave maze with a ball. They hold the gems and crystals of the museum's Cave Collection (news, 2022-04-14); which piece lies in which cave: not found"),
(C,"Test rooms, science machine job, shrinking machine with the giant hamster, rocket books, a sneaking part with robots (\"space sneaking robot level\", N407), a note on climate change (P26) |","Test rooms, science machine job, shrinking machine with the giant hamster, a rocket (P467), a note on climate change (P26). \"Everything Is Hard There And They Punish You For Taking To Long\", and you do not start again where you would like to (N837). A sneaking part with robots may lie here, too (guess: N407 says only \"space sneaking robot level\") |"),
(C,"The fourth is the hated one (N388, N422, N764) |","The fourth is the hated one (N388, N422, N764). One player writes that the sewers need a permit before one may enter, as space does (P892, translated); nobody else says so |"),
(C,"ghost pet belongs to another place. Content: not found |","at least one person with a mission star stands there (news, 2023-12-01). The ghost pet belongs to another place. Content: not found |"),
# ---- 02 jobs
(C,"At first every paper counted; later ten (P76) |","The rule changed: at first all papers of a long round counted, in February 2021 ten were enough (P76); newer reviews say that again every house on the round must get its paper, or there is no pay (P577, March 2024; N657, September 2025) |"),
(C,"| **Fishing** | Boats and piers, seven waters, fish book | 0.7.5; ice lake and book 0.7.6 | see section 7 |","| **Fishing** | Reel in fish from piers and boats in seven waters, carry the catch to the shop | 0.7.5; ice lake and book 0.7.6 | the longest grind of the game, see section 2b |"),
(C,"Announced as wishes only, not in the game: police work, prison, shop owner, bank robber as a job.\n","""Announced as wishes only, not in the game: police work, prison, shop owner, bank robber as a job.

### 2b. Fishing step by step

| Point | What is known | Source |
|---|---|---|
| Where to begin | At a fishing hut with its job giver; P350 did not find this figure at first and so never learnt how to fish. There is no tutorial (N443 asks for one) | P350, N443 |
| Waters | Seven: shallow, deep, tropical, ice and others. Different waters hold different fish. The ice lake on the mountain came in June 2022 | N674; news, 2022-04-14, 2022-06-24 |
| Way there | Long; P281 wishes for faster boats | P281 |
| Reeling in | Right stick follows the splash, both triggers pump in time with the fish; on the PC both mouse buttons are needed together, impossible on some touchpads. Signs on the screen warn before the line breaks | N674, P379 |
| Failing | A wild fish snaps the line when you look away for a second. P432 fought seven minutes with a tuna; for N328 the fish never gives time to reel in | N674, P432, N328 |
| Selling | The fish is a body: you carry or throw it into the shop yourself. N758 fell into the water while throwing and could not get back to the boat with the rest; P316 wishes for a quicker way to sell. The money can fall into the water as well (P432) | N758, P316, P432; picture `054-catch-of-the-day-on-the-pier.jpg` |
| Fishing Book | Lies in every fishing hut since 0.7.6: which kinds you have, how rare each is, what it is worth | news, 2022-06-24 |
| Rarity | Colours; named are rare, epic (purple) and legendary. The rarer, the wilder the fish swims | N674 |
| Kinds named | Haddock, clam shell (N674), tuna (P432), ice cube fish, crab fish (P337). The other 42 names: not found | as said |
| Work for all 47 | 2 to 3 hours for each water (N674); more than 15 hours (N577); about 500 fish (P797), 600 to 750 (N674). Doubles come without end, nothing raises the chance | as said |
| Museum | Pieces of the Ocean Collection are fished, too: "a whole boat of fish" for one piece (N816, translated) | news, 2022-04-14; N816 |
| Prize | Super Yacht for the full book | N674 |

**What players say** (all 39 hits for fishing words read): 17 negative and 7 positive writers complain about the steering, the grind or the luck; N446 calls it the worst fishing ever met. P281 finds the work itself "fun", P379 prefers it to most fishing games, P405 names it among the joys of the game.
"""),
# ---- 02 missions
(C,"Cases at the police station: lost sandwich, cat, cheese and others. One case a day | Praised by N560. Players hang in the third case, a cat that nobody finds under the trees (N661), and in the cheese case (P757) |","Cases at the police station; proven are a cat (the third task, N661) and a cheese (P757). Number and names of the others: not found. One case a day | Praised by N560. N661 looked under every tree and found no cat; P757 hung in the cheese case for a long time and misses hints |"),
(C,"| **Lost Sandwich, Desert Island** | Named in patch notes | - |","| **Lost Sandwich** and **Desert Island** | Two missions, each with an own giver and a scene (news, 2022-12-01). What they ask: not found. Whether the sandwich is one of Buck's cases: not told | Until 0.8.1 leaving the game in the middle of the scene locked the mission |"),
(C,"| **Observatory** | No mission proven: on a clear night one looks at the stars (news, 2021-11-18) | - |","| **Observatory** (Paradise Island) | There is a mission about the observatory's glasses (news, 2024-01-16: \"observatory glasses not showing after the mission is completed\"). Perhaps it is the \"Lost Glasses\" mission named in 1.0.0.3 (guess). Its steps: not found. On a clear night one looks at the stars (news, 2021-11-18) | - |"),
(C,"| **Lost Glasses, Coffee Robot, crash site** | Named in 1.0.0.3 |","| **Coffee Robot in the shipwreck, crash site** | Named in 1.0.0.3 |\n| **Lost Glasses** | Named in 1.0.0.3; the note does not say where. It may belong to the observatory on the island (guess, see section 4) |"),
(C,"| **Space crystal** | A children's game of stop and go: move only while nobody looks (P847) |","| **Space crystal** | It is beaten by the children's game of stop and go: move only while nobody looks (P847). Probably picture `059-giant-robot-head-in-the-sea.jpg` shows this scene (guess, see `05`) |"),
(C,"| **Mosquito piece** | Shrink yourself to get it (1.0.0.3) |\n",""),
# ---- 02 collecting
(C,"| **Museum** | Collections: Treasure, Paradise Island, Caves, Ocean, Ice Cave, Sewers (four pieces), Wizard (last, 0.9.5), and the first ones of 0.6.5. A piece glows yellow | Costumes for each; at the end the opening party, mayor's outfit and a surprise (N845: poor) |","| **Museum** | See the table \"How each collection is filled\" below. A piece glows yellow. Number of all pieces: not found | A costume for a collection (news, 2021-08-10, 2022-04-14, 2024-07-24); at the end an opening day with a special reward that the makers keep secret, probably the mayor's outfit (guess: it is new in the same update). N845 finds the reward poor |"),
(C,"| **Fish Book** | 47 kinds in 7 waters: shallow, deep, tropical, ice and others (N674). Colours tell rarity, violet is the rarest | **Super Yacht** |","| **Fish Book** | 47 kinds in 7 waters (N674), see section 2b | **Super Yacht** |"),
(C,"**Pieces that come only out of treasure maps** (by luck):","""### How each collection is filled

| Collection | Since | How its pieces are found |
|---|---|---|
| First exhibitions | 0.6.5, 2021-08-10 | Dug up with treasure maps; some lie free on the island and are met while roaming (P231) |
| Treasure Collection | 0.6.6, 2021-09-09 | not told |
| Paradise Island Collection | 0.7.0, 2021-11-18 | "While exploring Paradise Island" (news) |
| Cave Collection | 0.7.5, 2022-04-14 | Gems and crystals from "the deepest depths" of the caves (news) |
| Ocean Collection | 0.7.5 | Fished out of the sea (news); a boat full of fish for one piece (N816) |
| Ice Cave Collection | 0.8.1, 2022-12-01 | In the Ice Cave on the mountain |
| Sewer pieces | 0.9.4, 2024-03-25 | Four pieces (news). N608 speaks of a "sewer hunt" of the same kind as the treasure hunt |
| Wizard Collection | 0.9.5, 2024-07-24 | The Wizard's own clothes for his statue; the last collection. It gives a costume with "a few surprising tricks" (news) |

- **The museum gives one hint:** at an empty place it names the region, such as "I think this artifact can be found in the jungle" (P231). The spot itself is never told.
- **Share of luck:** "half" (N577) or "something like half" (N726) of all pieces come only out of treasure maps. P917 calls the others sure finds.
- **Treasure spots without a map** lie about the island as well; for these you buy a detector in a treasure shop (news, 2021-08-10).
- **Faults:** a chest can lie under the ground or between containers, or open so that its content falls under the ground (P518); others appear on steep slopes, beaches or in the sea (N814).
- **Named pieces beyond the maps:** snowflake (snow mountain; its way stayed blocked for N661), seashell (jungle, P281), flower (news, 2021-12-09), ring (rarer since 0.7.5, news, 2022-04-14), and a "mosquito artifact" that one can carry into the Shrinking Machine (news, 2025-10-03; whether it belongs to the island or to space: not told).

**Pieces that come only out of treasure maps** (by luck):"""),
(C,"Players count between 10 (P797) and 15 (N577) such pieces.","Players count between 10 (P797) and 15 (N577) such pieces; one alone takes about an hour of maps (N577), all together about 10 hours (N816), about 20 hours with cheats that speed everything up (N726)."),
# ---- 02 vehicles, pets, clothes, props
(C,"Jelly Car, sofa car, caveman car, tomato cannon,","Jelly Car, sofa car, caveman car, toxic car (N551), tomato cannon,"),
(C,"ghost, trash monster, \"Doktor Auge\"","ghost, trash monster, penguin (P374), \"Doktor Auge\""),
(C,"wispy moustache, Christmas jumpers, propeller hat |","wispy moustache, Christmas jumpers, propeller hat, and three hats for guests: Spycakes, OB, Camodo Gaming (N38 names these as YouTubers) |"),
(C,"| 1.0, 2025-09 | Space clothes; only the space captain's pants are named |","| 1.0, 2025-09 | Space captain's pants (news, 2025-10-03), space helmets that can be worn as hats (news, 2025-07-31); from space also jetpack suit, disco outfit, mining suit, space cadet outfit (N709) |"),
(C,"| Hair | long, bushy, afro, bowl cut, plaits, daisy chain |","| Hair | long, bushy, afro, bowl cut, plaits, daisy chain |\n| Named only by players | cactus (P869), banana (P668), devil's outfit with wings (P280) |"),
(C,"**Not for ours:** pipe (tobacco) and vampire;","**Not for ours:** pipe (tobacco), vampire and devil;"),
(C,"Prop shops since 0.5.5: food, fruit, coffee and cake, fast food, meat and others.","Prop shops since 0.5.5: food, fruit, coffee and cake, fast food, meat and others. In front of his tent the Present Wizard sells \"magical items, potions and spells\" (news, 2024-07-24; what they do: not found; not for ours)."),
# ---- 02 updates
(C,"| 0.5.0 | 2021-02-11 | Pets,","| 0.4.5.4 | 2021-01-05 | Office of RubberBandGames made new | faster on weak PCs; drone camera of others can be hidden |\n| 0.5.0 | 2021-02-11 | Pets,"),
(C,"| 0.9.2 | 2023-12-01 | Winter | less memory, faster loading |","| 0.9.2 | 2023-12-01 | Winter | less memory, faster loading; a delivered candy cane also counts for players nearby |\n| 0.9.3 | 2024-01-16 | - | winter taken away; observatory glasses, pet names and the pizza of the UFO mended |"),
(C,"| 0.9.6 | 2024-12-02 | Films,","| 0.9.5.1 | 2024-07-25 | - | reward for the last full collection is given; double jump of cloud pack and moon boots mended |\n| 0.9.6 | 2024-12-02 | Films,"),
(C,"own keyboard for each player when naming a pet |","own keyboard for each player when naming a pet; rocket bike in the sandbox; new measures against harmful Workshop uploads |"),
# ---- 03
(P,"| about 25 to 30 bags of $30 to $50 (our sum) |","| about 20 to 33 bags of $30 to $50 (our sum) |"),
(P,"| P90, P125 |","| P125 |"),
(P,"| opening party, mayor's outfit | news, 2024-07-24 |","| opening day with a special reward, probably the mayor's outfit (guess) | news, 2024-07-24 |"),
(P,"P919 asks for the obvious repair: the wizard shows missing presents, so somebody should show missing pieces. Nothing of the kind exists by 1.2.","P919 asks for the obvious repair: the wizard shows missing presents, so somebody should show missing pieces. By 1.2 the museum only names the region (\"I think this artifact can be found in the jungle\", P231), never the place, and P231 wants a dearer map with a sure find. How each collection is filled: `02`, section 7."),
(P,"| Presents | cash or clothes | P281 |","| Presents | cash or clothes | P281 |\n| Fish | worth stands in the Fishing Book; the sums: not found | news, 2022-06-24 |"),
(P,"| a waiting time before the next round (N657) |","| the cannon needs a pause between two papers (N657, translated) |"),
# ---- 05
(S,"A sneaking part leads past robots. You free or find three scientists (N42 did not reach the third; what they say: not found). A rocket test with fighter jets belongs to it (patch note 2021-07-04).","A sneaking part with robots may belong here (guess: N407 says only \"space sneaking robot level\"). There are at least three scientists; N42 never got to the third (what they want: not found). A \"Rocket Test\" with books and pizza on a table is named in a patch note (news, 2021-07-04). Slowness is punished there (N837)."),
(S,"one \"strange case\" a day: a lost sandwich, a cat, a cheese. How the single cases end: not found.","one of his \"strange cases\" a day. Proven are a cat (N661) and a cheese (P757). A mission \"Lost Sandwich\" exists, too, but no source says that it is his (news, 2022-12-01). How the single cases end: not found."),
(S,"In the bank somebody sends you in at night past guards and lasers.","In the bank you slip past guards and lasers (who sends you, and at what hour: not found)."),
(S,"the island holds an opening day; the mayor's outfit is yours.","the island holds an opening day with a special reward that the makers keep secret, probably the mayor's outfit (guess)."),
(S,"they cannot be lost any more after quitting (mended 0.8.1) |","in two missions, Lost Sandwich and Desert Island, quitting in the middle of a scene locked the mission until 0.8.1 (news, 2022-12-01) |"),
]
run(E)
