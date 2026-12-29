# Handover, Green Hell (089): after step A (reviews, 08, 09)

## Done
- All 1,988 reviews with text read in full in their own languages (1,000 negative, 987 positive, one that is only a name) and coded one by one; every point then tested with word lists in many languages against the reviews without its code, and mended (about 150 corrections).
- `08-what-players-liked.md` (24 points) and `09-what-players-disliked.md` (25 points, table of bugs with places, smaller complaints, why people stop), written by hand; figures compared with the counts by program, those inside the sentences too; quotes checked with `tools/gm quotes`.
- `_work/notes.md`: facts players state, sorted by the file they belong to, with review numbers and dates.

## Open
- `## The press` in 08 and in 09 waits for the writer.
- Files 00 to 07 and 10 to 12 are not begun. No web page was opened in this step; `_work/pages` doesn't exist yet.
- The facts in notes.md are players' words. Rules, numbers and names need a second source (the news, a wiki, a guide) or the mark "a player says".
- One reader coded everything; another would move a point by a few reviews. Turkish, Russian and Portuguese groups are small, and the group "1.0 alone" holds only 29 N and 54 P.
- "Why" lines marked (guess) in 08 and 09 are ours.
- "Mended?" in 09 rests on the studio's posts, not on a test in the game.

## Where things are
- `_work/counts.md`: every point and code with figures by hours, refund, early access, year and language, and the review numbers behind it.
- `_work/tmp/r2/scheme.md`: meaning of each code. `codes-neg.tsv`, `codes-pos.tsv`: the codes. `all.json`: the reviews.
- Run inside `_work/tmp/r2` with `python3 -I`: `count.py` (writes counts.md), `cmp.py` (compares 08 and 09 with the codes; uses `figures.py` and `inside.json`), `metacheck.py` (hours, date and votes beside each quote), `fixparts.py` (adds the main code to a part). `add1.py` changes codes (`N12 a -b` adds a, takes b away).
- When a code changes: count.py, then cmp.py, then mend the shown figures by hand in 08 and 09. If you reword a sentence that holds a figure, cmp.py says "sentence changed": look at it by hand and mend its line in inside.json.
- To search: `newsgrep.py "word" 200` for the news, `q.py` with lines like `N12 word` for reviews, or `tools/gm find 089`.
- The studio's posts with patch notes: `_work/steam/news.md` (198 posts from 2018 to December 2026). Sales and "survivors" stand there too.

## Where players contradict each other
1. Hard or easy: too hard on the first days, too easy once traps and a bow are there (09, points 4 and 19). Both are true at different hours.
2. Natives: raids again and again, or none in a whole game. The second is a known fault since about the end of 2023 (N694, N767, N781), P906 and P949 (2026) were never or rarely attacked and took it for the game's normal weakness. A new game helped only half the time (N767).
3. Food rotting while nobody plays (N862, N863, January 2026): one calls it a rule, no post of the studio names it.
4. Blur: the start command "-noblur" works (N487, 2022) or doesn't (N158, 2020; N952, 2026). N952 sees no options at all, though a switch for the swinging head and a slider for the view came by the news.
5. Leeches and sanity: the best idea of the game (08, points 7 and 16) or the worst (09, point 6).
6. Co-op: smooth for P739 and P908, broken for 257 N reviews.
7. The studio: praised for years of free updates, blamed for leaving old faults (P813, P817, N761).
8. Spirits of Amazonia: better than the main story (P455, P457, P564, P606) or plain grind (P290, P864, P918, N434, N624).
9. Number of maps: three in the story (P316), four in the story and five in Spirits (N611), eight in all (P962).
10. Length of a day: 24 minutes (P783, N596), 20 minutes of light and a long night (P242).
11. The sledge: 9 logs or 30 long sticks (N755), 18 or 40 (P680).
12. Height limit: three frames (N402), three floors (P360), four storeys (N742).
13. Length of the story: from 3 hours (N348) to 25 (P247).
14. Metal tools: no better than stone or shorter lived (N94, N105, N829), said to depend on the crafting skill (N829, P18).
15. Hardest level in the first region: hardly any animals (N987), fault or rule unknown.
16. P241 is put together from P233 and P231, and P367 repeats P331; all are counted, as Steam holds them.

## Questions a designer would still ask, which the reviews don't answer

**Play and rules**
1. How fast does each of the four values fall on each level, in points per game hour, and what does running add?
2. How do the values work on health and on the strength ring exactly, and how is lost health won back?
3. Which wound comes from what, how long does it stay, what cures it, and what happens untreated? A full table.
4. How do infection, fever and food poisoning rise step by step?
5. What are all gains and losses of sanity, at which values do the voices and the unreal warriors begin?
6. How long is a day in real minutes in daylight and at night, and can it be set?
7. How do the skills rise, what does each level give, and where is the ceiling reached in practice?
8. How strong and durable is each weapon and tool, stone against bone, obsidian and metal?
9. What does each armour take off, and what wears it out?
10. By which rule do big cats appear (timer, distance, region, noise)?
11. By which rule do natives appear: number of fires, size of the camp, days, region? What do patrols and waves of the Ritual of Flame hold?
12. What exactly is lost on death on each level, and how long does it lie there?
13. Which places save, and does the hardest level still limit the number of saves?
14. What vanishes from the ground, after how long, and does food rot while nobody plays?

**Content**
15. Full list of plants, mushrooms and fruits with their values, effects and real names.
16. Full list of animals with region, danger, sound and what they yield.
17. All crafting recipes and all buildings with their costs.
18. How many regions and maps are there, how large in metres, and how do they join?
19. All places of the story in order, with their coordinates, and the tool that opens each.
20. All legends, trials and tasks of the three parts of Spirits, with their trust points and rewards.
21. The seven challenges with their goals and time limits.
22. Rules of keeping and breeding animals: food per day, how long until young ones come, what each gives.

**Story**
23. The whole story in the order of play, and in the order of time; who caused what.
24. What decides between the two endings, and what does each show?
25. What does Spirits add to the main story, and who leads the player there?
26. Which real people, tribes, illnesses and medicines stood as models, and who advised the studio?
27. How did the makers defend their picture of the native people, and what did critics say?

**Look and sound**
28. Which engine and which version, how was the jungle built so densely, and what did photographs or scans give to it?
29. How is the notebook drawn, and how does it change as the player learns?
30. Which signs on the screen are there, and which can be switched off?
31. Who wrote the music, when does it play, and were sounds recorded in a real forest?
32. Who speaks Jake and Mia, in which languages?

**Controls, options, access**
33. All options of today with their ranges (view, blur, swinging, size of text, own mix), and all keys and pad buttons.
34. What helps players who can't see, hear or aim well, and what helps against fear of spiders?
35. What differs on PlayStation, Xbox, Switch and in the VR version (content, players, saving)?
36. Which computer is asked for, and how does it run on it today and on a Steam Deck?

**Making and money**
37. How many people made it, for how long, at what cost, and what did they earn by the studio's reports?
38. How many copies were sold by when, on which machines, and what do the 15 million "survivors" count?
39. What did the makers say they would do otherwise, above all on co-op and on the needs?
40. How did the players' wishes decide the updates (roadmaps, votes, test branch)?
41. How did the price and the deep sales develop, and what did each large update bring in players?
42. What did the press write in 2018, 2019 and on the consoles in 2020 and 2021, with scores?
43. What did the studio keep of all this for StarRupture and for its next game?
