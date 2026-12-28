# PASS for the joined manual

Checked all 28 gaps in the three check-2 reports and all 13 exact corrections in check-3 against the joined text. The working tree was clean at the start.

## Check-2 gaps in report order

- A1 to A4. Complaint recount and new order, second mixing pass, Wei Long's fee, first mixing station.
- A5 to A8. Growing times, plant mix prices and costs, university exams, five dealer descriptions and Neutral.
- B1 to B4. Second mixing pass, dealer fees and total, five rival houses and ambushes, smashed machines.
- B5 to B8. Growing times with the combined setup marked as a guess, achievement shares, save import and export, anonymous press attribution before the rival update.
- C1 to C4. Growing times, first station, qualified mix prices, Wei Long's fee and purchase total.
- C5 to C8. Achievement shares, fifth way to lower influence and unknown threshold, 80 mixes and the dealer buyer table, repair after one sleep.
- C9 to C12. Main menu buttons, 24 who like the look or 37 including those who do not mind it, what P171 says, anonymous press attribution.

## Check-3 exact corrections

- A1 to A3. All game sounds on loading, Jen Heard's trust, anonymous PC Gamer attribution.
- B1 to B4. Mission spelling and source point to picture 104. Both descriptions of picture 071 give the corner building.
- B5 and B6. Version A's later recount of about 155 takes the place of B's 145 total and 80 on its own. Reviews can count under crashes, lost saves and co-op where they apply.
- B7. The loading screen correction gives the patch date and covers all game sounds.
- C1 to C3. Mk II timing remains unknown with N709 as a player's account. The pawn shop cites N722. The 34 of 40 are places on the buyer lists.

## Changes in manual/

- 01-gameplay.md lines 230 to 254 put the houses and influence tables under steps 4 and 5. Line 316 aligns save export and backup timing. Line 359 gives the pickpocketing achievement's actual condition.
- 02-content.md line 182 restores examples of the second try. Lines 184 and 641 point to the marked mix differences without calling them all misprints or giving a conflicting summary.
- 03-progression-and-economy.md line 111 tidies the town budget table header. Line 196 names Magnate as the 10 million achievement.
- 04-art-and-look.md line 218 marks the cause of low speed as a guess, as in 09.
- 07-controls-and-interface.md lines 62 and 201 distinguish the confirmed main menu buttons from the guessed location of the slot list.
- 09-what-players-disliked.md line 50 explains that complaints can overlap. Line 130 clarifies the achievement. Line 213 dates the press account to play before the rival family arrived.

## Tests

`python3 -I work/mix.py manual` exited 0. Summary and last two output lines:
```
80 rows; new rule: effects ok, price ok, both: [77, 76, 74] | fresh effects swapped again: [51, 55, 51]
  | Mushrooms (plain 65, n | Viagor, Chili, Addy, Horse semen, Cuke, Mouth wash, Iodine | Balding, Spicy, Tropic Thunder, Electrifying, Jennerising, Long Faced [our run keeps Energizing as well and gives 247] | 233 | G | -> | Tropic Thunder, Spicy, Electrifying, Long Faced, Energizing, Balding, Jennerising | 247.0
  | Mushrooms (plain 65, n | Motor oil, Cuke, Paracetamol, Gasoline, Cuke, Battery, Horse semen, Mega bean | Anti-Gravity, Glowing, Tropic Thunder, Zombifying, Cyclopean, Bright-Eyed, Long Faced, Foggy (our run) | 300 or more | S | -> | Anti-Gravity, Glowing, Tropic Thunder, Zombifying, Cyclopean, Bright-Eyed, Long Faced, Foggy | 318.5
```
The six printed rows are known. Two treat a minimum price as an exact one.
Checked all 111 tables in 14 Markdown files, the seven steps in 01 chapter 13, references to the reordered complaints, and the 13 achievement entries. The recount reads 155 / 140 / 135 / 105 / 70 / 50. Fees add up to 15,500. Known large purchases add up to 587,100, rounded to about 590,000. Found no reviewer's or press writer's name and no personal folder path. `git diff --check` passed with no output.

## Open in the sources

- The raw reviews and picture files are absent. I checked the counts and picture wording against the supplied reports and index. No browser or game test was run.
- The first station's capacity and time have one source. The Mk II time, the influence threshold, the points for stopping sprayers and the full ambush map are still unknown. The Downtown house identification remains a guess.
- Molly's fee has a conflicting source. The total follows the 1,000 figure used in 02. The exact cost of everything is still unknown where prices are missing.
- The start menu slot list, pause menu export, and daily autosave remain uncertain. The main menu export and backup are supported by patch notes. The hidden ending achievement has no published share.
- The 777 mix has no published ingredients in the local sources. The untested swaps and second results still rely on the community list.
- No network use, installs, paid credits, commit or push.
