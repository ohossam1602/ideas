# Handover: The Long Dark (090), after the reading of the reviews

## Done
- All 1,995 review texts read in full, in every language (998 negative with a number, M1 with one word, 996 positive). Five of the 2,000 reviews had no text.
- Codes per review: `tmp/r2/codes-neg.tsv`, `tmp/r2/codes-pos.tsv`; what a code means: `tmp/r2/scheme.md`.
- Counts: `counts.md` (written by `tmp/r2/count.py`; every point, parts, hours, refunded, years, early access, languages, review numbers).
- `08-what-players-liked.md` (26 points) and `09-what-players-disliked.md` (28 points). The prose is in `tmp/r2/src/08.md` and `09.md`; `tmp/r2/build.py` puts in the figures, the head of each quote and the tables. **Change the text there, then run in `tmp/r2`: `python3 -I count.py; python3 -I build.py; python3 -I count.py; python3 -I cmp.py`**, or change the finished files by hand and never run build.py again.
- Checked: `cmp.py` (every figure of the tables and heads against counts.md, 0 wrong), `tools/gm quotes 090 08 09` (every quote found; translated ones are marked), shares inside the prose compared by eye with the tables.
- Facts and quotes sorted by file and review number: `notes.md` (start here for 01 to 07).

## Open in 08 and 09
- `## The press` in both: one line to be replaced by the writer.
- "Why" lines are from the reviews or marked "(guess)". Patch dates come from `steam/news.md`, whose long posts are shortened, so a fix missing there may still exist. "-" in the bug table means: not found in the news.

## What is weak
- One reader set the codes. Word lists in many languages checked the smaller points and brought in some 230 codes. **Not checked by lists, only by reading:** story, people, errands, too little to do, studio, add-ons, unfinished, waiting, wolves, too hard, Episode Five, ending, odd rules, unreal, updates, bugs, and the large points of 08. Their shares may be off by a few points in a hundred, more likely too low than too high.
- The date of a review is that of its first writing. Many were rewritten; 98 of the 162 negative reviews on Episode Five were first written before it came out. The hours are those Steam gives with the review and can belong to the later text (N1: 103 hours on the first day of sale).
- P963 is stitched together from sentences of P123, P219 and P337. It counts as one review and is quoted nowhere.
- `notes.md`: some lines in quotation marks are our own translation or shortening. Before you quote, look the text up: `python3 -I tmp/r2/q.py N946 "space got angry" 100`.
- Reproaches against the studio's head and about layoffs, traps against mods, Manor Lords, a film of 2017 (N992, N981, N913, N774) are players' claims. Check each before it goes into a file, or leave it out.

## Contradictions
- **Price at the start of 1.0:** the studio wrote 34.99 dollars on 5 May 2017, but on 7 September 2021 that it had been 29.99 and would now rise to 34.99. The store showed 19.99 on 25 December 2026.
- **Episode Five:** ruined (N954, N963, N958) or a worthy close (P955, P957, P973); bugs mended by the end of April (P962) or still there.
- **Number of episodes:** eight and a second season (N92) or five (every studio post found).
- **Too hard or too easy:** N116, N624 against N193, N214.
- **Lonely:** the heart (P664, P195) or the reason to stop (P437, P766); 68 satisfied players want company.
- **Redux:** better (P354, P325) or time lost (23 N); the old Grey Mother is missed by P363.
- **No building:** praised (P511, P892), missed (N38, N148).
- **Late game:** empty from day 20 to 100 (N193, P791) or endless (P347, P522, P470).
- **Weight:** 30 kg free is named by nearly all, the bonuses differ (45 kg with all in N595 and P899).
- **Cougar:** boss from another game (N826), or a lack of new beasts is the complaint (N864); multiplies after a kill (N826, N145).
- **Man or woman as hero:** P75 believes that their needs differ. No second voice for it.
- **Speed on weak machines:** a laptop of 2012 (P936) against stutter with an RX 5700 XT (P760).
- **AI notice:** disliked (N927, N943), liked (P450).

## Questions the reviews don't answer (for the web research)
**00, 03 Makers, money, sales**
1. How many copies were sold, and when (half a million by December 2015 in the news, 3.3 million by September 2019 in N466: from where)?
2. What did the Kickstarter of 2013 promise word for word: episodes, date, sum, rewards?
3. How large was the team in 2014, 2017, 2021, 2026? Was anybody laid off, and when?
4. Which price stood at which time, on Steam and on consoles, and what do story and survival cost apart today?
5. What came of the Canadian funds or other backers? Who owns the studio?
6. What does "Iron Road" hold at its start, and how was it received?
**01 Play**
7. How long is a day in real minutes, and how does time run while one walks, waits, works?
8. How many calories does each act cost, and how much is in each food?
9. How fast do warmth, rest, water and food sink on each level, and how much condition does each lack cost?
10. How is the chance to light a fire made up (skill, tinder, wind, fuel)?
11. How do smell, sight and hearing of wolves and bears work, in metres?
12. What decides the struggle with a wolf: weapon, clothes, tiredness, clicks?
13. How does wind chill work, and what counts as shelter from wind?
14. What starts each illness, how long does it last, what heals it (cabin fever, parasites, scurvy, sprains, frostbite)?
15. When exactly does the game save, and how does "Cheat Death" punish?
16. What do the levels change, number by number, and what are the settings of the own rules?
**02 Content**
17. Which regions exist, in what order did they come, how large are they, how are they joined?
18. Which animals, weapons, tools, clothes and foods are there, with weights and values?
19. What can be made, from what, where, in how many hours?
20. What are the three tales of the add-on, and what do they give?
21. How does the trader work: trust, prices, orders?
22. What are the challenges and yearly events, and what do they reward?
23. What are the numbers of skills and feats?
24. How are finds spread: fixed places, chance, by level?
**03 Progress**
25. When do players usually die, and on which day (studio's own figures)?
26. How many finish the episodes (Steam achievements, `steam/achievements.md`)?
27. What makes the late game last for those with thousands of hours?
**04, 06, 07 Picture, sound, handling**
28. Who made the style, from which painters or films, and how is the light built?
29. How were wind, snow and houses recorded? Who are all the voices, in both versions of the story?
30. When does music play, by what rule?
31. How did the screens change in 2014, 2017, 2023? Pictures of each.
32. Which keys and aids are there today (walking by itself, one press, text size)?
33. How does the drawn map work step by step?
34. How does it run on Steam Deck, Switch and the old consoles?
**05 Story**
35. What happens in each episode, from a walkthrough, with lengths?
36. What was changed in the Redux, scene by scene?
37. What is in the case, why did Astrid leave him at the crash, what is the aurora: what does the text itself say?
38. Did the writers change between the episodes (claimed in N921)?
**08, 09, 10, 11 Press and rivals**
39. What did the press write in 2014, 2017 and 2026, with scores?
40. Has the studio ever explained why there is no jumping, no play for several, and why wolves attack?
41. What did the studio say after Episode Five besides the posts of April and August 2026 (words quoted by N785)?
42. Which games took over its players or its ideas, and what do they do better: with company, with building, with an end?
43. What is known of "Blackfrost" from the film of play of 16 December 2026?
